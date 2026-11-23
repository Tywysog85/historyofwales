"""The old Welsh texts (src/welshtexts.py): the shorter prose pieces of the Red Book of Hergest that no edition before
about 1925 printed in full. Ifan chose (18 November 2026) to give each one a page of its own, saying what it is, with
its first and last words as J. Gwenogvryn Evans printed them in the Report on Manuscripts in the Welsh Language,
vol. II part I (1902). The Welsh quotations follow that Report (its u and v kept, the w-sign written w); the English
is the site's own. Aristotle's rules of health are not here: they end the Physicians of Myddfai, printed in full in
the library (library-meddygon-myddfai-red-book-2.html).
"""
from person_long_common import src
from refs import P, W

_REPORT_URL = "https://archive.org/details/repmanuscwelsh02greauoft"
_PROSE_URL = "http://www.rhyddiaithganoloesol.caerdydd.ac.uk/en/ms-home.php?ms=Jesus111"

CITES = {
    "wt-rep-red": src("Report on Welsh Manuscripts, 1902", "Adroddiad ar Lawysgrifau Cymraeg, 1902",
                      "Report on Manuscripts in the Welsh Language, vol. II, part I",
                      "J. Gwenogvryn Evans, for the Historical Manuscripts Commission, 1902",
                      "J. Gwenogvryn Evans, ar ran y Comisiwn Llawysgrifau Hanesyddol, 1902",
                      "The Red Book of Hergest column by column, with the first and last words of every piece.",
                      "Llyfr Coch Hergest golofn wrth golofn, gyda geiriau cyntaf ac olaf pob darn.",
                      _REPORT_URL),
}

FIGS = {}

_KEPT = "Jesus College, Oxford, MS 111, the Red Book of Hergest, "
_KEPT_CY = "Coleg Iesu, Rhydychen, Llsgr. 111, Llyfr Coch Hergest, "
_DATE = ("Copied in the Red Book of Hergest, about 1382–1410", "Wedi’i gopïo yn Llyfr Coch Hergest, tua 1382–1410")


def _t(i, en, cy, sum_en, sum_cy, cols_en, cols_cy, pic="book-red.html"):
    return dict(id=i, en=en, cy=cy, date=_DATE[0], dateCy=_DATE[1], era="medieval", sumEn=sum_en, sumCy=sum_cy,
                kept=(_KEPT + cols_en, _KEPT_CY + cols_cy), pic=pic)


TEXTS = [
    _t("red-gildas", "The words of Gildas, the old prophet of the Britons", "Geiriau Gildas, hen broffwyd y Brytaniaid",
       "A short Welsh lesson from the Red Book: the four things Gildas named for which the Britons lost their honour over the Island of Britain.",
       "Gwers Gymraeg fer o’r Llyfr Coch: y pedwar peth a enwodd Gildas y collodd y Brytaniaid eu hanrhydedd ar Ynys Prydain o’u hachos.",
       "columns 376–377", "colofnau 376–377", pic="person-gildas.html"),
    _t("red-delw", "The Image of the World", "Delw y Byd",
       "The Red Book’s Welsh Imago Mundi: the shape of the earth, the heavens, the elements, the winds and the dew, put into Welsh from the Latin of Honorius.",
       "Imago Mundi Cymraeg y Llyfr Coch: llun y ddaear, y nefoedd, yr elfennau, y gwyntoedd a’r gwlith, wedi’u troi i’r Gymraeg o Ladin Honorius.",
       "columns 502–516 and 975–997", "colofnau 502–516 a 975–997"),
    _t("red-cronicl", "A short chronicle, from Adam to 1318", "Cronicl byr, o Adda hyd 1318",
       "Two columns that count the ages from Adam and Brutus down to the risings of Madog ap Llywelyn and Llywelyn Bren.",
       "Dwy golofn sy’n cyfrif yr oesoedd o Adda a Brutus hyd at wrthryfeloedd Madog ap Llywelyn a Llywelyn Bren.",
       "columns 516–518", "colofnau 516–518"),
    _t("red-hwsmonaeth", "The wise man’s counsel to his son, on husbandry", "Cyngor y doeth i’w fab, ar hwsmonaeth",
       "A father’s advice on living well, keeping land and stock, buying and selling, and watching over servants: a farming book in Welsh.",
       "Cyngor tad ar fyw yn dda, cadw tir a da, prynu a gwerthu, a gwylio’r gweision: llyfr ffermio yn Gymraeg.",
       "columns 520–527", "colofnau 520–527"),
    _t("red-awstin", "Saint Augustine on the thickness of the earth", "Sant Awstin am dewder y ddaear",
       "A few lines giving the thickness of the earth in miles, on the word of Saint Augustine.",
       "Ychydig linellau sy’n rhoi tewder y ddaear mewn milltiroedd, ar air Sant Awstin.",
       "column 585", "colofn 585"),
    _t("red-tri-dyn", "The three men who had the gifts of Adam", "Tri dyn a gawsant gampau Adda",
       "Triads of the gifts of Adam and Eve: the three men who had Adam’s strength, and the three women who shared the beauty of Eve.",
       "Trioedd doniau Adda ac Efa: y tri dyn a gafodd gadernid Adda, a’r tair gwraig a rannodd bryd Efa.",
       "column 588", "colofn 588"),
    _t("red-llychlyn", "When the host went to Llychlyn", "Pan aeth llu i Lychlyn",
       "A short history of the hosts that went out of the Island of Britain, from Yrp Lluyddog to the battle of Camlan and Arthur’s grave in Ynys Afallach.",
       "Hanes byr y lluoedd a aeth allan o Ynys Prydain, o Yrp Lluyddog hyd at waith Camlan a bedd Arthur yn Ynys Afallach.",
       "columns 588–590", "colofnau 588–590", pic="person-arthur.html"),
    _t("red-diarhebion", "The Welsh proverbs of the Red Book", "Diarhebion Cymraeg y Llyfr Coch",
       "Two long lists of old Welsh proverbs, set in order of the alphabet and named after Hen Gyrys of Iâl and the wise men of old.",
       "Dwy restr hir o hen ddiarhebion Cymraeg, yn nhrefn yr wyddor ac wedi’u henwi ar ôl Hen Gyrys o Iâl a doethion yr hen oes.",
       "columns 960–975 and 1057–1083", "colofnau 960–975 a 1057–1083"),
    _t("red-nef", "The distance from the earth to the heavens", "O’r ddaear hyd at y nef",
       "A short piece on the stars of the zodiac and the planets, which gives the miles from the earth up to the heavens.",
       "Darn byr ar sêr y sidydd a’r planedau, sy’n rhoi’r milltiroedd o’r ddaear hyd at y nef.",
       "column 998", "colofn 998"),
    _t("red-gramadeg", "The grammar of the master poets", "Gramadeg y Penceirddiaid",
       "The Welsh grammar of the court poets: the letters, the parts of speech, the metres of poetry and the duties of a poet.",
       "Gramadeg Cymraeg beirdd y llys: y llythrennau, rhannau ymadrodd, mesurau cerdd a dyletswyddau bardd.",
       "columns 1117 onwards", "colofn 1117 ymlaen"),
]

_PRINTED = ("|| Printed | the opening and closing words only, in Gwenogvryn Evans’s Report on Welsh Manuscripts, 1902",
            "|| Argraffwyd | y geiriau agoriadol a chloi yn unig, yn Adroddiad Gwenogvryn Evans ar Lawysgrifau Cymraeg, 1902")
_READ = ("Every column of the Red Book can be read today in the photographs and transcriptions of the Welsh Prose 1300–1425 project at Cardiff University, linked below.",
         "Gellir darllen pob colofn o’r Llyfr Coch heddiw yn lluniau a thrawsgrifiadau prosiect Rhyddiaith Gymraeg 1300–1425 ym Mhrifysgol Caerdydd, a nodir isod.")
_HOPCYN = ("The Red Book was written for Hopcyn ap Tomos of Ynysforgan near Swansea, a great lover of Welsh books, by his scribe Hywel Fychan and others, in the years around 1400.",
           "Ysgrifennwyd y Llyfr Coch i Hopcyn ap Tomos o Ynysforgan ger Abertawe, carwr mawr llyfrau Cymraeg, gan ei gopïydd Hywel Fychan ac eraill, yn y blynyddoedd tua 1400.")

_LINKS = [("book-red.html", "The Red Book of Hergest", "Llyfr Coch Hergest"),
          ("texts.html#poems-red-prose", "Everything else in the Red Book", "Popeth arall yn y Llyfr Coch")]


def _page(en, cy, people=(), links=()):
    assert len(en) == len(cy)
    return dict(pEn=list(en), pCy=list(cy), people=list(people), links=list(links) + _LINKS)


PAGES = {}

PAGES["red-gildas"] = _page([
    "|| Kept in | the Red Book of Hergest, column 376 line 10 to column 377 line 18",
    "|| Opens | ‘Gyldas hen broffwyt y Brytanyeit a dyweit yn hen ystoryaeu y Brytanyeit…’",
    "|| Ends | with Ecclesiasticus 10: ‘Regnum a gente in gentem transfertur’",
    _PRINTED[0],
    "Gildas, the monk who wrote of the Britons in the 500s, was remembered in medieval Wales as ‘the old prophet of the Britons’. Straight after Brut y Tywysogion the Red Book gives a short lesson in his name.[[cite:wt-rep-red]]",
    "## What it says",
    "‘Gildas, the old prophet of the Britons, says in the old histories of the Britons that there were four things that made the Britons lose their honour over the great fruitful island called the Island of Britain.’ The writer names the four, the first of them the pride of the great men, and sets them beside the four things that God names in the book called Ecclesiasticus, for which ‘a kingdom is taken from its own people and given to a people not its own’.[[cite:wt-rep-red]]",
    "It ends with the Latin of Ecclesiasticus, chapter 10: ‘Regnum a gente in gentem transfertur’, a kingdom passes from nation to nation. Set after the chronicle of the princes, it reads as a lesson for the Cymry of the writer’s own day: keep faith, and the honour of the island can be won back.",
    _READ[0],
], [
    "|| Cedwir yn | Llyfr Coch Hergest, colofn 376 llinell 10 hyd golofn 377 llinell 18",
    "|| Agor | ‘Gyldas hen broffwyt y Brytanyeit a dyweit yn hen ystoryaeu y Brytanyeit…’",
    "|| Gorffen | gydag Ecclesiasticus 10: ‘Regnum a gente in gentem transfertur’",
    _PRINTED[1],
    "Cofid Gildas, y mynach a ysgrifennodd am y Brytaniaid yn y 500au, yng Nghymru’r Oesoedd Canol fel ‘hen broffwyd y Brytaniaid’. Yn union ar ôl Brut y Tywysogion mae’r Llyfr Coch yn rhoi gwers fer yn ei enw.[[cite:wt-rep-red]]",
    "## Beth y mae’n ei ddweud",
    "‘Gildas hen broffwyd y Brytaniaid a ddywed yn hen ystorïau y Brytaniaid mai pedwar peth a wnaeth i’r Brytaniaid golli eu hanrhydedd ar ynys fawr ffrwythlon a elwir Ynys Prydain.’ Mae’r awdur yn enwi’r pedwar, y cyntaf ohonynt yn falchder y gwŷr mawr, ac yn eu gosod wrth ochr y pedwar peth a enwa Duw yn y llyfr a elwir Ecclesiasticus, y ‘dygir teyrnas rhag y werin briod, ac y rhoddir i werin amherthynol’ o’u hachos.[[cite:wt-rep-red]]",
    "Mae’n gorffen gyda Lladin Ecclesiasticus, pennod 10: ‘Regnum a gente in gentem transfertur’, mae teyrnas yn symud o genedl i genedl. Wedi’i gosod ar ôl cronicl y tywysogion, mae’n darllen fel gwers i Gymry oes yr awdur: cadwch y ffydd, a gellir ennill anrhydedd yr ynys yn ôl.",
    _READ[1],
], people=["gildas", "hopcyn-ap-tomos"], links=[("book-brut-tywysogion.html", "Brut y Tywysogion", "Brut y Tywysogion")])

PAGES["red-delw"] = _page([
    "|| Kept in | the Red Book of Hergest, column 502 line 19 to column 516 line 26, and again from column 975",
    "|| Opens | ‘Y llyvyr hwnn a elwir Ymago Mundi. Sef yw hynny, Delw y Byt…’",
    "|| Ends | ‘Y mwc hwnnw a esgyn or dwfyr.’",
    _PRINTED[0],
    "Imago Mundi, the Image of the World, was the book in which Honorius Augustodunensis set out, about 1110, everything a learned Christian knew of the shape of the world: the earth, the seas, the lands and peoples, the heavens and the reckoning of time. Welsh scholars put it into their own language, and the Red Book keeps it twice.[[cite:wt-rep-red]]",
    "## The first copy",
    "It opens: ‘This book is called Imago Mundi, that is, the Image of the World, for a companion made it, at the bidding of another, of the shaping of the world, which is in the form of a round ball, and divided by its elements like an egg. As the shell is about the white, and the white about the yolk, and the yolk about the drop in its heart, so is the heaven like a shell about the world.’[[cite:wt-rep-red]]",
    "It ends among the waters of the air: ‘Dew falls from the air when the air is weighed down by the waters in the brightness of the night… That smoke rises from the water.’",
    "## The second copy",
    "Later in the book a fuller Welsh Imago Mundi begins with the letter that Honorius’s friend sent him: ‘A great master of knowledge and wisdom sends greeting to another master, learned in the faith of the Trinity and in the streams of wisdom.’ It ends with the circles of the planets, which all complete their courses after 532 years, ‘and here is the end of this book’.[[cite:wt-rep-red]]",
    _HOPCYN[0],
    _READ[0],
], [
    "|| Cedwir yn | Llyfr Coch Hergest, colofn 502 llinell 19 hyd golofn 516 llinell 26, ac eto o golofn 975",
    "|| Agor | ‘Y llyvyr hwnn a elwir Ymago Mundi. Sef yw hynny, Delw y Byt…’",
    "|| Gorffen | ‘Y mwc hwnnw a esgyn or dwfyr.’",
    _PRINTED[1],
    "Imago Mundi, Delw y Byd, oedd y llyfr y gosododd Honorius Augustodunensis ynddo, tua 1110, bopeth a wyddai Cristion dysgedig am lun y byd: y ddaear, y moroedd, y gwledydd a’r bobloedd, y nefoedd a chyfrif amser. Rhoddodd ysgolheigion Cymru ef yn eu hiaith eu hunain, ac mae’r Llyfr Coch yn ei gadw ddwywaith.[[cite:wt-rep-red]]",
    "## Y copi cyntaf",
    "Mae’n agor: ‘Y llyfr hwn a elwir Ymago Mundi, sef yw hynny, Delw y Byd, canys cydymaith a’i gwnaeth, o arch y llall, o ffurfiad y byd, yr hwn sydd ar waith pêl gron, ac wedi’i wahanu o’i ddefnyddiau megis wy. Megis y bydd y cibyn yng nghylch y gwyn, a’r gwyn yng nghylch y melyn, a’r melyn yng nghylch y diferyn yn ei galon, felly y mae’r nef megis cibyn yng nghylch y byd.’[[cite:wt-rep-red]]",
    "Mae’n gorffen ymhlith dyfroedd yr awyr: ‘Gwlith a syrth o’r awyr pan orthrymir yr awyr gan y dyfroedd yng ngoleuni’r nos… Y mwg hwnnw a esgyn o’r dŵr.’",
    "## Yr ail gopi",
    "Yn ddiweddarach yn y llyfr mae Imago Mundi Cymraeg llawnach yn dechrau gyda’r llythyr a anfonodd cyfaill Honorius ato: ‘Athro mawr ei wybod a’i ddoethineb yn anfon annerch i athro arall cyfarwydd yn ffydd y Drindod, ac yn ffrydiau’r doethineb.’ Mae’n gorffen gyda chylchoedd y planedau, sydd oll yn cwblhau eu cylch wedi 532 o flynyddoedd, ‘a llyma ddiwedd y llyfr hwn’.[[cite:wt-rep-red]]",
    _HOPCYN[1],
    _READ[1],
], people=["hopcyn-ap-tomos"])

PAGES["red-cronicl"] = _page([
    "|| Kept in | the Red Book of Hergest, column 516 line 28 to column 518 line 14",
    "|| Opens | ‘Blwydyn eisseu o deucant a phum mil a uu or amser y gwnaethpwyt Adaf yny doeth Crist yg cnawt dyn…’",
    "|| Ends | with the year 1318",
    _PRINTED[0],
    "Between the Image of the World and the wise man’s counsel the Red Book keeps a chronicle of two columns. It counts the whole of history in Welsh milestones, and it runs on into the lifetime of the people who first read it.[[cite:wt-rep-red]]",
    "## The ages counted",
    "‘Five thousand two hundred years less one there were from the time Adam was made until Christ came in the flesh of man. A thousand, a hundred and thirty years before the birth of Christ, Brutus came to this island.’[[cite:wt-rep-red]] From Brutus it counts down the years to the kings and princes of the Cymry.",
    "## The last years",
    "|| 1296 | ‘Madog ap Llywelyn made war’",
    "|| 1298 | the great slaughter of the Scots",
    "|| 1307 | old Edward died, and his son was crowned",
    "|| 1312 | Piers Gaveston was slain",
    "|| 1314 | a slaughter of the English at Stirling in the north, and the Earl of Clare was slain",
    "|| 1315 | ‘Llywelyn Bren made war in Morgannwg’",
    "|| 1318 | the king gave the Cantref Mawr to the young Despenser",
    "The writer marks the risings of Madog ap Llywelyn and of Llywelyn Bren among the great happenings of the age, beside the wars of the kings of England and Scotland. Eleven lines at the foot of column 517 are torn away, so a little of the chronicle is lost.[[cite:wt-rep-red]]",
    _READ[0],
], [
    "|| Cedwir yn | Llyfr Coch Hergest, colofn 516 llinell 28 hyd golofn 518 llinell 14",
    "|| Agor | ‘Blwydyn eisseu o deucant a phum mil a uu or amser y gwnaethpwyt Adaf yny doeth Crist yg cnawt dyn…’",
    "|| Gorffen | gyda’r flwyddyn 1318",
    _PRINTED[1],
    "Rhwng Delw y Byd a chyngor y doeth mae’r Llyfr Coch yn cadw cronicl o ddwy golofn. Mae’n cyfrif yr holl hanes wrth gerrig milltir Cymreig, ac mae’n rhedeg ymlaen i oes y bobl a’i darllenodd gyntaf.[[cite:wt-rep-red]]",
    "## Cyfrif yr oesoedd",
    "‘Blwyddyn eisiau o ddeucant a phum mil a fu o’r amser y gwnaethpwyd Adda hyd y daeth Crist yng nghnawd dyn. Deg mlynedd ar hugain a chant a mil cyn geni Crist y daeth Brutus i’r ynys hon.’[[cite:wt-rep-red]] O Frutus mae’n cyfrif y blynyddoedd i lawr at frenhinoedd a thywysogion y Cymry.",
    "## Y blynyddoedd olaf",
    "|| 1296 | ‘y rhyfelodd Madog fab Llywelyn’",
    "|| 1298 | y lladdfa fawr ar yr Ysgotiaid",
    "|| 1307 | bu farw’r hen Edward, a choronwyd ei fab",
    "|| 1312 | lladdwyd Piers Gaveston",
    "|| 1314 | lladdfa ar y Saeson yn Ystrifelin yn y gogledd, a lladdwyd iarll Clare",
    "|| 1315 | ‘y rhyfelodd Llywelyn Bren ym Morgannwg’",
    "|| 1318 | rhoddodd y brenin y Cantref Mawr i’r Despenser ieuanc",
    "Mae’r awdur yn nodi gwrthryfeloedd Madog ap Llywelyn a Llywelyn Bren ymhlith digwyddiadau mawr yr oes, wrth ochr rhyfeloedd brenhinoedd Lloegr a’r Alban. Mae un llinell ar ddeg ar waelod colofn 517 wedi’u rhwygo i ffwrdd, felly collwyd ychydig o’r cronicl.[[cite:wt-rep-red]]",
    _READ[1],
], people=["madog-ap-llywelyn", "llywelyn-bren"], links=[("book-brut-tywysogion.html", "Brut y Tywysogion", "Brut y Tywysogion")])

PAGES["red-hwsmonaeth"] = _page([
    "|| Kept in | the Red Book of Hergest, column 520 to column 527 line 39",
    "|| Opens | ‘O gynghor y doeth y keueis megys yd oed ynteu yn kynghori y vab…’",
    "|| Ends | ‘Mynych edrych dy da a’th wassanaethwyr…’",
    _PRINTED[0],
    "Farming was the life of medieval Wales, and the Red Book keeps a whole book of it in Welsh: a father’s counsel to his son on how to live, how to keep his land and his stock, and how to buy and sell. It is close kin to the book of husbandry that Walter of Henley wrote in French in England in the 1200s, the most famous farming book of the Middle Ages.[[cite:wt-rep-red]]",
    "## What it says",
    "It opens: ‘Of the counsel of the wise man I received, as he was counselling his son, thus: My son, lead your life wisely before God, and for the world, think how the firmament turns, so that what is highest at one hour is lowest in its place at the next.’[[cite:wt-rep-red]]",
    "Its counsel runs through the care of land and beasts and fair dealing at market. ‘If you give of your goods, give with a good will, and then you will be thanked twice over.’ It ends: ‘Often look over your goods and your servants, and so you will keep them from doing wrong, and they will serve you truly.’[[cite:wt-rep-red]]",
    _HOPCYN[0],
    _READ[0],
], [
    "|| Cedwir yn | Llyfr Coch Hergest, colofn 520 hyd golofn 527 llinell 39",
    "|| Agor | ‘O gynghor y doeth y keueis megys yd oed ynteu yn kynghori y vab…’",
    "|| Gorffen | ‘Mynych edrych dy da a’th wassanaethwyr…’",
    _PRINTED[1],
    "Ffermio oedd bywyd Cymru’r Oesoedd Canol, ac mae’r Llyfr Coch yn cadw llyfr cyfan amdano yn Gymraeg: cyngor tad i’w fab ar sut i fyw, sut i gadw ei dir a’i dda, a sut i brynu a gwerthu. Mae’n perthyn yn agos i’r llyfr hwsmonaeth a ysgrifennodd Walter o Henley yn Ffrangeg yn Lloegr yn y 1200au, llyfr ffermio enwocaf yr Oesoedd Canol.[[cite:wt-rep-red]]",
    "## Beth y mae’n ei ddweud",
    "Mae’n agor: ‘O gyngor y doeth y cefais, megis yr oedd yntau yn cynghori ei fab, fel hyn: Fy mab, dwg dy fuchedd yn gall oblegid Duw, ac am y byd, meddylia am y ffurfafen megis y try, fel y bydd yr hwn sydd uchaf yr awr hon yn isaf yn ei le yr awr nesaf.’[[cite:wt-rep-red]]",
    "Mae ei gyngor yn rhedeg drwy ofal y tir a’r anifeiliaid a delio’n deg yn y farchnad. ‘O rhoddi dy dda, dyro drwy ewyllys da, ac yna y diolchir it yn ddeuddyblyg.’ Mae’n gorffen: ‘Mynych edrych dy dda a’th wasanaethwyr, ac o hynny y gochelir gwneuthur anniwydrwydd, namyn gwasanaethu yn gywir.’[[cite:wt-rep-red]]",
    _HOPCYN[1],
    _READ[1],
], people=["hopcyn-ap-tomos"])

PAGES["red-awstin"] = _page([
    "|| Kept in | the Red Book of Hergest, column 585, from line 24",
    "|| Opens | ‘Hynn a dywawt seint Awstin am dewder y dayar…’",
    _PRINTED[0],
    "Between the poems of Myrddin and the Prophecy of the Eagle a scribe of the Red Book wrote down a few lines of learning about the earth itself, on the word of Saint Augustine, the great teacher of the Church.[[cite:wt-rep-red]]",
    "## What it says",
    "‘This is what Saint Augustine said of the thickness of the earth. As Saint Augustine says, the thickness of the earth is eleven thousand miles, and the eleventh part of a mile.’[[cite:wt-rep-red]] The figure is close to the true width of the earth, which is a little under eight thousand miles.",
    "Lines like these were the science of the Red Book’s readers. Beside them in the book stand the Image of the World and the measure of the miles from the earth to the heavens, so that a reader at Ynysforgan had a whole picture of creation in Welsh.",
    _READ[0],
], [
    "|| Cedwir yn | Llyfr Coch Hergest, colofn 585, o linell 24",
    "|| Agor | ‘Hynn a dywawt seint Awstin am dewder y dayar…’",
    _PRINTED[1],
    "Rhwng cerddi Myrddin a Phroffwydoliaeth yr Eryr ysgrifennodd un o gopïwyr y Llyfr Coch ychydig linellau o ddysg am y ddaear ei hun, ar air Sant Awstin, athro mawr yr Eglwys.[[cite:wt-rep-red]]",
    "## Beth y mae’n ei ddweud",
    "‘Hyn a ddywedodd Sant Awstin am dewder y ddaear. Megis y dywed Sant Awstin, tewder y ddaear yw un fil ar ddeg o filltiroedd, ac unfed ran ar ddeg y filltir.’[[cite:wt-rep-red]] Mae’r ffigur yn agos at led gwir y ddaear, sydd ychydig dan wyth mil o filltiroedd.",
    "Llinellau fel hyn oedd gwyddoniaeth darllenwyr y Llyfr Coch. Wrth eu hochr yn y llyfr saif Delw y Byd a mesur y milltiroedd o’r ddaear hyd y nef, fel bod gan ddarllenydd yn Ynysforgan lun cyfan o’r greadigaeth yn Gymraeg.",
    _READ[1],
], links=[("text-red-delw.html", "The Image of the World", "Delw y Byd"), ("text-red-nef.html", "The distance from the earth to the heavens", "O’r ddaear hyd at y nef")])

PAGES["red-tri-dyn"] = _page([
    "|| Kept in | the Red Book of Hergest, column 588, from line 27",
    "|| Opens | ‘Tri dyn a gauas kedernit Adaf: Ercwlf gadarn, ac Ector gadarn, a Sompson gadarn…’",
    "|| Ends | ‘Teir gwraged a gauas pryt Eua yn dri thraean: Diadema…’",
    _PRINTED[0],
    "The Welsh loved to remember things in threes. Just before the Triads of the Island of Britain, the Red Book keeps a set of triads about the gifts God gave to Adam and Eve, and the men and women of old who shared them.[[cite:wt-rep-red]]",
    "## What it says",
    "‘Three men had the strength of Adam: Hercules the strong, and Hector the strong, and Samson the strong.’ Other triads follow for Adam’s other gifts, his wisdom and his beauty, each shared among three famous men of the old world.[[cite:wt-rep-red]]",
    "The last triad turns to Eve: ‘Three women had the beauty of Eve in three thirds’, the first of them Diadema. Heroes of Troy, Greece and the Bible stand together here, as they do in the Welsh histories of Dares and the Brut.",
    _READ[0],
], [
    "|| Cedwir yn | Llyfr Coch Hergest, colofn 588, o linell 27",
    "|| Agor | ‘Tri dyn a gauas kedernit Adaf: Ercwlf gadarn, ac Ector gadarn, a Sompson gadarn…’",
    "|| Gorffen | ‘Teir gwraged a gauas pryt Eua yn dri thraean: Diadema…’",
    _PRINTED[1],
    "Roedd y Cymry wrth eu bodd yn cofio pethau fesul tri. Ychydig cyn Trioedd Ynys Prydain mae’r Llyfr Coch yn cadw cyfres o drioedd am y doniau a roddodd Duw i Adda ac Efa, a’r gwŷr a’r gwragedd gynt a’u rhannodd.[[cite:wt-rep-red]]",
    "## Beth y mae’n ei ddweud",
    "‘Tri dyn a gafas gadernid Adda: Ercwlff gadarn, ac Ector gadarn, a Samson gadarn.’ Mae trioedd eraill yn dilyn am ddoniau eraill Adda, ei ddoethineb a’i bryd, pob un wedi’i rhannu rhwng tri gŵr enwog o’r hen fyd.[[cite:wt-rep-red]]",
    "Mae’r triawd olaf yn troi at Efa: ‘Tair gwraig a gafas bryd Efa yn dri thraean’, y gyntaf ohonynt Diadema. Saif arwyr Troea, Groeg a’r Beibl gyda’i gilydd yma, fel y gwnânt yn hanesion Cymraeg Dares a’r Brut.",
    _READ[1],
], links=[("triads.html", "The Triads", "Y Trioedd"), ("library-red-book-histories-dares-1.html", "The History of Dares", "Ystorya Dared")])

PAGES["red-llychlyn"] = _page([
    "|| Kept in | the Red Book of Hergest, column 588 line 41 to column 590",
    "|| Opens | ‘Pann aeth llu y Lychlyn…’",
    "|| Ends | ‘Ac y mywn plas yn Ynys Auallach y cladwyt.’",
    _PRINTED[0],
    "Beside the Triads the Red Book keeps a short history of the hosts that went out from the Island of Britain to fight far away, and of the battles of the Britons at home, down to the last battle of Arthur.[[cite:wt-rep-red]]",
    "## What it says",
    "It begins with the host of Yrp Lluyddog, Yrp of the Hosts, who went to Llychlyn, the land of the Norsemen: ‘that man came here in the age of Cadial to ask for a muster from this island’. The Triads of the Island of Britain also remember Yrp, who took the men of Britain over the sea and never brought them back.[[cite:wt-rep-red]]",
    "It ends with Camlan: ‘And then was the battle of Camlan, between Arthur and Medrawd. And Arthur slew Medrawd, and Arthur was wounded unto death, and of that he died. And in a palace in Ynys Afallach he was buried.’[[cite:wt-rep-red]]",
    "So the Red Book keeps, in its own words, the Welsh account of Arthur’s end: a great king who fell in battle against Medrawd and was laid to rest in the Isle of Avalon.",
    _READ[0],
], [
    "|| Cedwir yn | Llyfr Coch Hergest, colofn 588 llinell 41 hyd golofn 590",
    "|| Agor | ‘Pann aeth llu y Lychlyn…’",
    "|| Gorffen | ‘Ac y mywn plas yn Ynys Auallach y cladwyt.’",
    _PRINTED[1],
    "Wrth ochr y Trioedd mae’r Llyfr Coch yn cadw hanes byr y lluoedd a aeth allan o Ynys Prydain i ymladd ymhell, ac am frwydrau’r Brytaniaid gartref, hyd at frwydr olaf Arthur.[[cite:wt-rep-red]]",
    "## Beth y mae’n ei ddweud",
    "Mae’n dechrau gyda llu Yrp Lluyddog, a aeth i Lychlyn, gwlad y Llychlynwyr: ‘a’r gŵr hwnnw a ddaeth yma yn oes Gadial i erchi dygyfor o’r ynys hon’. Mae Trioedd Ynys Prydain hefyd yn cofio Yrp, a aeth â gwŷr Prydain dros y môr ac na ddaeth â hwy byth yn ôl.[[cite:wt-rep-red]]",
    "Mae’n gorffen gyda Chamlan: ‘Ac yna y bu waith Camlan rhwng Arthur a Medrawd. Ac y lladdodd Arthur Fedrawd, ac y brathwyd Arthur yn angheuol, ac o hynny y bu farw. Ac y mewn plas yn Ynys Afallach y claddwyd.’[[cite:wt-rep-red]]",
    "Felly mae’r Llyfr Coch yn cadw, yn ei eiriau ei hun, hanes Cymraeg diwedd Arthur: brenin mawr a gwympodd mewn brwydr yn erbyn Medrawd ac a roddwyd i orffwys yn Ynys Afallach.",
    _READ[1],
], people=["arthur"], links=[("triads.html", "The Triads", "Y Trioedd"), ("text-burial.html", "The grave of Arthur", "Bedd Arthur")])

PAGES["red-diarhebion"] = _page([
    "|| Kept in | the Red Book of Hergest, columns 960–975 and 1057–1083",
    "|| Opens | ‘A vo da gan Duw, ys dir. Adaw maen ac adaw mab…’",
    "|| Named after | Hen Gyrys of Iâl, called Bach Budugre, Cato the wise and Gwydfarch the wise",
    _PRINTED[0],
    "The Red Book keeps two long collections of old Welsh proverbs, the wisdom of the Cymry in a few words each, set in order of the alphabet. A later hand of about 1600 added more in the margins.[[cite:wt-rep-red]]",
    "## The first collection",
    "It opens with ‘A vo da gan Duw, ys dir’, what God wills is sure, and runs through the letters to its last sayings and an ‘et cetera’. After it comes a note on where the proverbs came from: they are ‘the sayings of Hen Gyrys of Iâl, who was called Bach Budugre, and of Cato the wise, and Gwydfarch the wise’.[[cite:wt-rep-red]]",
    "‘And the old nobles spoke these proverbs from wisdom, so that they would be kept after them, to give teaching to whoever wished for it; for the gathering of many words, the sense of wise counsel, is shown in brief to whoever understands it in the proverbs.’",
    "## The second collection",
    "A second, longer list fills columns 1057 to 1083, again in order of the alphabet and with the same words about Hen Gyrys of Iâl. Hen Gyrys was remembered as the father of Welsh proverbs, a wise man of Iâl in north-east Wales (Clwyd).[[cite:wt-rep-red]]",
    _READ[0],
], [
    "|| Cedwir yn | Llyfr Coch Hergest, colofnau 960–975 a 1057–1083",
    "|| Agor | ‘A vo da gan Duw, ys dir. Adaw maen ac adaw mab…’",
    "|| Enwir ar ôl | Hen Gyrys o Iâl, a elwid Bach Budugre, Cato gyfarwydd a Gwydfarch gyfarwydd",
    _PRINTED[1],
    "Mae’r Llyfr Coch yn cadw dau gasgliad hir o hen ddiarhebion Cymraeg, doethineb y Cymry mewn ychydig eiriau bob un, yn nhrefn yr wyddor. Ychwanegodd llaw ddiweddarach o tua 1600 ragor ar yr ymylon.[[cite:wt-rep-red]]",
    "## Y casgliad cyntaf",
    "Mae’n agor gydag ‘A fo da gan Dduw, ys dir’, ac yn rhedeg drwy’r llythrennau hyd ei ddywediadau olaf ac ‘et cetera’. Ar ei ôl daw nodyn am o ble y daeth y diarhebion: maent yn ‘fabiaith Hen Gyrys o Iâl, yr hwn a elwid Bach Budugre, a Chado gyfarwydd, a Gwydfarch gyfarwydd’.[[cite:wt-rep-red]]",
    "‘A’r hen wyrda a ddywedodd y diarhebion o ddoethineb, hyd pan fyddent gadwedig wedi hwynt, i roi dysg i’r neb a fynnai arnynt; canys crynodeb parablau llawer, synhwyrau’r cynghorau doethwrdd, a ddangosir ar fyrder i’r neb a’i dyallo yn y diarhebion.’",
    "## Yr ail gasgliad",
    "Mae ail restr, hwy, yn llenwi colofnau 1057 hyd 1083, eto yn nhrefn yr wyddor a chyda’r un geiriau am Hen Gyrys o Iâl. Cofid Hen Gyrys fel tad y diarhebion Cymraeg, gŵr doeth o Iâl yng ngogledd-ddwyrain Cymru.[[cite:wt-rep-red]]",
    _READ[1],
])

PAGES["red-nef"] = _page([
    "|| Kept in | the Red Book of Hergest, column 998",
    "|| Opens | ‘A chyt traetho athrawon kerd or llygeu yssyd yn Zodiacus…’",
    "|| Ends | ‘Or dayar hyt att y nef y maent…’",
    _PRINTED[0],
    "Straight after the second Image of the World, a single column of the Red Book measures the heavens. It speaks of the stars of the zodiac above the planets, of the firmament, and of the stars set in it.[[cite:wt-rep-red]]",
    "## What it says",
    "It opens: ‘And though the masters of the art treat of the lights that are in the Zodiac, above the planets, and of the firmament, and of the stars that are set in it…’[[cite:wt-rep-red]]",
    "It ends with a number: ‘From the earth to the heavens they are a hundred thousand thousand, and nine thousand thousand, and three hundred and thirty-five miles.’ That is 109 million miles and more, a great height for a world that many people pictured as small.",
    _READ[0],
], [
    "|| Cedwir yn | Llyfr Coch Hergest, colofn 998",
    "|| Agor | ‘A chyt traetho athrawon kerd or llygeu yssyd yn Zodiacus…’",
    "|| Gorffen | ‘Or dayar hyt att y nef y maent…’",
    _PRINTED[1],
    "Yn union ar ôl yr ail Ddelw y Byd, mae un golofn o’r Llyfr Coch yn mesur y nefoedd. Mae’n sôn am sêr y sidydd uwch y planedau, am y ffurfafen, ac am y sêr a osodwyd ynddi.[[cite:wt-rep-red]]",
    "## Beth y mae’n ei ddweud",
    "Mae’n agor: ‘A chyd traetho athrawon cerdd o’r llygaid sydd yn Zodiacus, uwch y planedau, ac o’r ffurfafen, ac o’r sêr sydd osodedig ynddi…’[[cite:wt-rep-red]]",
    "Mae’n gorffen gyda rhif: ‘O’r ddaear hyd at y nef y maent can mil o filoedd, a naw mil o filoedd, a thrychant a phymtheg milltir ar hugain.’ Dyna dros 109 miliwn o filltiroedd, uchder mawr i fyd yr oedd llawer yn ei ddychmygu’n fach.",
    _READ[1],
], links=[("text-red-delw.html", "The Image of the World", "Delw y Byd"), ("text-red-awstin.html", "Saint Augustine on the thickness of the earth", "Sant Awstin am dewder y ddaear")])

PAGES["red-gramadeg"] = _page([
    "|| Kept in | the Red Book of Hergest, from column 1117",
    "|| Opens | ‘Pedeir llythyren ar hugeint Kymraec yssyd…’",
    "|| Ends | ‘Tripheth a beir kassau kerdawr…’",
    _PRINTED[0],
    "The court poets of Wales were trained men, and their craft had its own book: a grammar of the Welsh language and of Welsh poetry. The poets linked it with Einion Offeiriad, a priest and poet of the early 1300s, and with Dafydd Ddu Athro of Hiraddug. The Red Book keeps a copy near its end, among the poems.[[cite:wt-rep-red]]",
    "## What it says",
    "It opens with the letters: ‘There are twenty-four letters in Welsh, namely a, b, c, d, e, f, g, h, i, k, l, m, n, o, p, q, r, s, t, v, x, y, w… And of those some are vowels, others are consonants. Seven vowels, namely a, e, i, o, v, y, w. The other letters are all consonants, for they sound together with the vowels. Some of the consonants are melting letters, others are mute letters.’[[cite:wt-rep-red]]",
    "From the letters it goes on to the parts of speech, then to the metres of Welsh poetry and to how a poet should praise each rank of people. Its last words are a triad on the poet’s own conduct: ‘Three things make a poet hated…’, the first of them meanness and the last the mocking of good people.[[cite:wt-rep-red]]",
    "This grammar was the textbook of the strict metres. The twenty-four measures it sets out are the measures the poets of the princes and the gentry sang in for centuries, and the poets of the eisteddfod still sing in them.",
    _READ[0],
], [
    "|| Cedwir yn | Llyfr Coch Hergest, o golofn 1117",
    "|| Agor | ‘Pedeir llythyren ar hugeint Kymraec yssyd…’",
    "|| Gorffen | ‘Tripheth a beir kassau kerdawr…’",
    _PRINTED[1],
    "Gwŷr wedi’u hyfforddi oedd beirdd llys Cymru, ac roedd gan eu crefft ei llyfr ei hun: gramadeg o’r iaith Gymraeg ac o farddoniaeth Gymraeg. Cysylltai’r beirdd ef ag Einion Offeiriad, offeiriad a bardd o ddechrau’r 1300au, ac â Dafydd Ddu Athro o Hiraddug. Mae’r Llyfr Coch yn cadw copi ger ei ddiwedd, ymhlith y cerddi.[[cite:wt-rep-red]]",
    "## Beth y mae’n ei ddweud",
    "Mae’n agor gyda’r llythrennau: ‘Pedair llythyren ar hugain Cymraeg sydd, nid amgen a, b, c, d, e, f, g, h, i, k, l, m, n, o, p, q, r, s, t, v, x, y, w… Ac o’r rhai hynny rhai sydd fogeiliaid, eraill sydd gytseiniaid. Saith bogail, nid amgen a, e, i, o, v, y, w. Y llythrennau eraill oll sydd gytseiniaid, canys cytseinio â’r bogeiliaid a wnânt. Rhai o’r cytseiniaid sydd lythrennau tawdd, eraill sydd lythrennau mud.’[[cite:wt-rep-red]]",
    "O’r llythrennau mae’n mynd ymlaen at rannau ymadrodd, yna at fesurau cerdd Gymraeg ac at sut y dylai bardd foli pob gradd o bobl. Triawd ar ymddygiad y bardd ei hun yw ei eiriau olaf: ‘Tripheth a bair gasáu cerddor…’, y cyntaf ohonynt cybydd-dod a’r olaf goganu dynion da.[[cite:wt-rep-red]]",
    "Y gramadeg hwn oedd gwerslyfr y mesurau caeth. Y pedwar mesur ar hugain a osodir ynddo yw’r mesurau y canodd beirdd y tywysogion a’r uchelwyr ynddynt am ganrifoedd, ac mae beirdd yr eisteddfod yn dal i ganu ynddynt.",
    _READ[1],
], links=[("texts.html#princes", "The Poets of the Princes", "Beirdd y Tywysogion")])

_REP = (P, "J. Gwenogvryn Evans", "Report on Manuscripts in the Welsh Language, vol. II, part I", "Historical Manuscripts Commission, London, 1902",
        "The Red Book of Hergest described column by column, with the first and last words of each piece.",
        "Llyfr Coch Hergest wedi’i ddisgrifio golofn wrth golofn, gyda geiriau cyntaf ac olaf pob darn.", _REPORT_URL)
_PROSE = (W, "Cardiff University", "Welsh Prose 1300–1425", "rhyddiaithganoloesol.caerdydd.ac.uk",
          "Photographs and transcriptions of every page of the Red Book’s prose.", "Lluniau a thrawsgrifiadau o bob tudalen o ryddiaith y Llyfr Coch.",
          _PROSE_URL)

REFS = {f"text-{t['id']}": dict(items=[_REP, _PROSE]) for t in TEXTS}
