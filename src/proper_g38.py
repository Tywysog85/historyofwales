"""Proper sources replacing the old Wikipedia chips (Ifan, 17 Nov 2026), group g38: src/event_long_saints.py and src/event_long_today_a.py."""
CITES = {}

_LLOYD = ("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales")
_LLOYD_BY = ("John Edward Lloyd (London, 1911)", "John Edward Lloyd (Llundain, 1911)")
_LLOYD1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"

# ---------- Rome lets go ----------
CITES["g38-zosimus6"] = dict(short=("Zosimus, New History", "Zosimus, New History"),
    t="Zosimus, New History, book 6 (London: Green and Chaplin, 1814)",
    by=("Zosimus, translated 1814 (tertullian.org)", "Zosimus, cyfieithiad 1814 (tertullian.org)"),
    note=("The troops in Britain raised up Marcus, then Gratian, and after them Constantine, who ‘crossed over from Britain’ to Gaul; then the Britons, ‘living no longer under the Roman laws but as they themselves pleased’, ‘took up arms’ for their own protection and freed their cities from the barbarians who besieged them; and Honorius sent ‘letters to the cities of Britain, counselling them to be watchful of their own security’.",
          "Cododd y milwyr ym Mhrydain Marcus, yna Gratian, ac ar eu hôl Gystennin, a groesodd o Brydain i Âl; yna, gan fyw ‘nid mwyach dan gyfreithiau Rhufain ond fel y mynnent eu hunain’, cododd y Brythoniaid arfau i’w hamddiffyn eu hunain a rhyddhau eu dinasoedd rhag y barbariaid a oedd yn gwarchae arnynt; ac anfonodd Honorius lythyrau at ddinasoedd Prydain yn eu cynghori i wylio dros eu diogelwch eu hunain."),
    url="https://www.tertullian.org/fathers/zosimus06_book6.htm", lang="en")
CITES["g38-lloyd-410"] = dict(short=_LLOYD,
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter IV, §1, ‘Britain lost to the Empire’, pp. 91–95",
    by=_LLOYD_BY,
    note=("In 406 the garrison of Britain found itself cut off from Rome; Marcus, Gratian and Constantine were made emperor within a few months, and Constantine ‘led his troops across the Channel’ and held a position in Gaul until 411; his was ‘the last’ army ‘which held the province for Rome’; the Britons made their own military arrangements and dismissed the Roman officers, and with the letter in which Honorius ‘in 410 exhorted them to strenuous self-defence’ Roman rule in Britain was ‘for all practical purposes’ at an end.",
          "Yn 406 cafodd garsiwn Prydain ei dorri i ffwrdd oddi wrth Rufain; gwnaed Marcus, Gratian a Chystennin yn ymerawdwyr o fewn ychydig fisoedd, ac arweiniodd Cystennin ei filwyr dros y Sianel a dal ei afael yng Ngâl hyd 411; ei fyddin ef oedd yr olaf i ddal y dalaith dros Rufain; trefnodd y Brythoniaid eu hamddiffyn eu hunain a diswyddo swyddogion Rhufain, a chyda’r llythyr y bu i Honorius yn 410 eu hannog ynddo i’w hamddiffyn eu hunain yn egnïol, roedd rheolaeth Rhufain ym Mhrydain ar ben i bob pwrpas."),
    url=_LLOYD1, lang="en")
CITES["g38-gildas-18"] = dict(short=("Gildas, On the Ruin of Britain", "Gildas, De Excidio Britanniae"),
    t="Gildas, The Ruin of Britain, section 18, translated by Hugh Williams (Cymmrodorion Record Series, 1899)",
    by=("Gildas, translated by Hugh Williams (tertullian.org)", "Gildas, cyfieithiad Hugh Williams (tertullian.org)"),
    note=("‘The Romans, therefore, declare to our country that they could not be troubled too frequently by arduous expeditions of that kind’; ‘they urge the Britons, rather, to accustom themselves to arms, and fight bravely, so as to save with all their might their land, property, wives, children, and, what is greater than these, their liberty and life’.",
          "Mae’r Rhufeiniaid yn datgan i’n gwlad na ellid eu poeni’n rhy aml gan ymgyrchoedd mor llafurus; maent yn annog y Brythoniaid yn hytrach i ymgyfarwyddo ag arfau ac ymladd yn ddewr, er mwyn achub â’u holl nerth eu tir, eu heiddo, eu gwragedd, eu plant, ac, yn fwy na’r rhain, eu rhyddid a’u bywyd."),
    url="https://www.tertullian.org/fathers/gildas_02_ruin_of_britain.htm", lang="en")

# ---------- Pelagius ----------
CITES["g38-ce-pelagius"] = dict(short=("Catholic Encyclopedia", "Catholic Encyclopedia"),
    t="Pelagius and Pelagianism",
    by=("Joseph Pohle, The Catholic Encyclopedia, vol. 11 (New York, 1911), New Advent", "Joseph Pohle, The Catholic Encyclopedia, cyf. 11 (Efrog Newydd, 1911), New Advent"),
    note=("Augustine, Orosius, Prosper and Marius Mercator give Britain as his country, and he was called Brito or Britannicus; Jerome mocked him as a ‘Scot’ (the Scots of those days were the Irish) ‘stuffed with Scottish porridge’; in Rome he had a name for austerity and Augustine called him ‘a saintly man’; in December 415 a synod of fourteen bishops at Diospolis, the ancient Lydda, heard him and discharged him, when he said he needed the help of God, meaning the grace of creation; in 418 the African bishops pressed Pope Zosimus, the Council of Carthage of 1 May 418 condemned Pelagianism, the emperor Honorius banished the Pelagians from the cities of Italy, and Zosimus condemned the two leaders in his Tractoria; about 429 a Gaulish synod sent Germanus of Auxerre and Lupus of Troyes to Britain against the heresy.",
          "Mae Awstin, Orosius, Prosper a Marius Mercator yn rhoi Prydain yn wlad iddo, a gelwid ef yn Brito neu Britannicus; gwawdiodd Jerôm ef fel ‘Scot’ (Gwyddyl oedd Scotiaid y dyddiau hynny) ‘yn llawn uwd Scotaidd’; yn Rhufain roedd ganddo enw am lymder buchedd a galwodd Awstin ef yn ‘ŵr sanctaidd’; ym mis Rhagfyr 415 gwrandawodd synod o bedwar ar ddeg o esgobion yn Diospolis, yr hen Lydda, arno a’i ryddhau, pan ddywedodd fod angen cymorth Duw arno, gan olygu gras y creu; yn 418 pwysodd esgobion Affrica ar y Pab Zosimus, condemniodd Cyngor Carthago 1 Mai 418 Belagiaeth, alltudiodd yr ymerawdwr Honorius y Pelagiaid o ddinasoedd yr Eidal, a chondemniodd Zosimus y ddau arweinydd yn ei Tractoria; tua 429 anfonodd synod yng Ngâl Garmon o Auxerre a Lupus o Troyes i Brydain yn erbyn yr heresi."),
    url="https://www.newadvent.org/cathen/11604a.htm", lang="en")
CITES["g38-bbc-pelagius"] = dict(short=("BBC Radio 4, In Our Time", "BBC Radio 4, In Our Time"),
    t="In Our Time: The Pelagian Controversy (21 April 2011)",
    by=("BBC Radio 4, Melvyn Bragg with Martin Palmer, Caroline Humfress and John Milbank", "BBC Radio 4, Melvyn Bragg gyda Martin Palmer, Caroline Humfress a John Milbank"),
    note=("In the late fourth century a British monk, Pelagius, travelled to Rome, where he became a theologian and teacher, ‘revered for his learning and ascetic lifestyle’; he believed that mankind was not inherently depraved and disputed the necessity of original sin; his most prominent opponent was Augustine of Hippo, and the dispute ended in his condemnation.",
          "Ar ddiwedd y bedwaredd ganrif teithiodd mynach o Frython, Pelagius, i Rufain, lle daeth yn ddiwinydd ac athro a berchid am ei ddysg a’i fuchedd lem; credai nad oedd dynolryw yn llygredig o’i hanfod a gwadai fod pechod gwreiddiol yn anghenraid; Awstin o Hippo oedd ei wrthwynebydd amlycaf, a daeth y ddadl i ben â’i gondemnio."),
    url="https://www.bbc.co.uk/programmes/b010dstl", lang="en")

# ---------- The Alleluia victory ----------
_LBS = ("Lives of the British Saints", "Lives of the British Saints")
_LBS_BY = ("S. Baring-Gould and J. Fisher (London, Honourable Society of Cymmrodorion, 1907–1913)", "S. Baring-Gould a J. Fisher (Llundain, Anrhydeddus Gymdeithas y Cymmrodorion, 1907–1913)")
CITES["g38-bg-germanus"] = dict(short=_LBS,
    t="The Lives of the British Saints, vol. III, pp. 52–68: S. Germanus of Auxerre, and S. Germanus, Bishop of Man",
    by=_LBS_BY,
    note=("Constantius, who wrote the Life of Germanus, was a friend of Sidonius Apollinaris and is last named in a letter of 480; his Life was dedicated to Censurius, bishop of Auxerre from 472 to 502. ‘The site of this bloodless victory is supposed to have been Maes Garmon, near Mold in Flintshire.’ The authors hold that the Welsh Garmon was a second Germanus, ‘an Armorican by birth, who died as first Bishop of the Isle of Man’, and that the churches of Llanarmon and Bettws Garmon in Caernarfonshire, the Llanarmons of Denbighshire and Capel Garmon belong to him.",
          "Roedd Constantius, a ysgrifennodd Fuchedd Garmon, yn gyfaill i Sidonius Apollinaris ac fe’i henwir am y tro olaf mewn llythyr o 480; cyflwynwyd ei Fuchedd i Censurius, esgob Auxerre o 472 hyd 502. ‘Tybir mai Maes Garmon, ger yr Wyddgrug yn Sir y Fflint, oedd safle’r fuddugoliaeth ddi-waed hon.’ Mae’r awduron yn dal mai ail Germanus oedd Garmon y Cymry, ‘Llydawr o’i enedigaeth, a fu farw’n esgob cyntaf Ynys Manaw’, ac mai iddo ef y perthyn eglwysi Llanarmon a Betws Garmon yn Sir Gaernarfon, Llanarmoniaid Sir Ddinbych a Chapel Garmon."),
    url="https://archive.org/stream/livesofbritishsa03bariuoft/livesofbritishsa03bariuoft_djvu.txt", lang="en")
CITES["g38-constantius"] = dict(short=("Constantius, Life of Germanus", "Constantius, Buchedd Garmon"),
    t="Constantius of Lyon, The Life of St Germanus of Auxerre, chapters 12–18 and 24 (excerpts, translated in T. Noble and T. Head, Soldiers of Christ, 1994)",
    by=("Constantius of Lyon, on Vortigern Studies", "Constantius o Lyon, ar Vortigern Studies"),
    note=("A synod of bishops in Gaul chose Germanus and Lupus to go to Britain against the Pelagian heresy; when the heresy had been stamped out, ‘the bishops visited the shrine of the blessed martyr Alban, to give thanks to God through him’; then ‘the Saxons and the Picts had joined forces to make war upon the Britons’, and ‘the bishops three times chanted the Alleluia’, the army repeated it, and the enemy fled; ‘the intercession of Alban the Martyr’ gave them a calm voyage home.",
          "Dewisodd synod o esgobion yng Ngâl Garmon a Lupus i fynd i Brydain yn erbyn heresi Pelagius; wedi diddymu’r heresi, ymwelodd yr esgobion â chysegrfa’r merthyr bendigaid Alban i ddiolch i Dduw drwyddo; yna ymunodd y Saeson a’r Pictiaid i ryfela yn erbyn y Brythoniaid, a llafarganodd yr esgobion yr Haleliwia dair gwaith, ailadroddodd y fyddin hi, a ffodd y gelyn; rhoddodd eiriolaeth Alban y Merthyr fordaith dawel adref iddynt."),
    url="https://www.vortigernstudies.org.uk/artsou/constex.htm", lang="en")

# ---------- Patrick goes to Ireland ----------
CITES["g38-bbc-banwen"] = dict(short=("BBC News, 2015", "BBC News, 2015"),
    t="Was St Patrick, patron saint of Ireland, a Welshman? (17 March 2015)",
    by=("Lucy Ballinger, BBC Wales News", "Lucy Ballinger, BBC Wales News"),
    note=("Patrick is believed to have come from Bannavem Taburniae, ‘which could be Banwen in Neath Port Talbot’, where a service is held in his honour every year beside a stone set up in 2004; his father Calpurnius was a decurion and a church deacon, his grandfather Potitus a priest, and he lived in a villa with servants; some say he trained at Llantwit Major, founded about 500 by Illtud and ‘believed to be Britain’s earliest centre of learning’.",
          "Credir i Badrig ddod o Bannavem Taburniae, a allai fod yn Fanwen yng Nghastell-nedd Port Talbot, lle cynhelir gwasanaeth er cof amdano bob blwyddyn wrth garreg a osodwyd yn 2004; roedd ei dad Calpurnius yn ddecurion ac yn ddiacon yn yr eglwys, ei daid Potitus yn offeiriad, a bu’n byw mewn fila gyda gweision; dywed rhai iddo gael ei hyfforddi yn Llanilltud Fawr, a sefydlwyd tua 500 gan Illtud ac y credir mai hi oedd canolfan ddysg gynharaf Prydain."),
    url="https://www.bbc.co.uk/news/uk-wales-31912199", lang="en")
CITES["g38-coroticus"] = dict(short=("Patrick, Letter to Coroticus", "Padrig, Llythyr at Coroticus"),
    t="Letter to the soldiers of Coroticus, sections 1–3 (English translation, Royal Irish Academy)",
    by=("Saint Patrick’s Confessio, Royal Irish Academy (confessio.ie)", "Saint Patrick’s Confessio, Academi Frenhinol Iwerddon (confessio.ie)"),
    note=("‘I declare that I, Patrick, – an unlearned sinner indeed – have been established a bishop in Ireland’; ‘the newly baptised and anointed were dressed in white robes’ when the soldiers of Coroticus slew them, and the next day he sent a letter ‘by a holy priest (whom I had taught from infancy), with clerics’.",
          "‘Datganaf i mi, Padrig – pechadur annysgedig yn wir – gael fy sefydlu’n esgob yn Iwerddon’; roedd y rhai newydd eu bedyddio a’u heneinio wedi’u gwisgo mewn gwyn pan laddodd milwyr Coroticus hwy, a thrannoeth anfonodd lythyr gydag offeiriad sanctaidd (a ddysgodd ef o’i fabandod), ynghyd â chlerigwyr."),
    url="https://www.confessio.ie/etexts/epistola_english", lang="en")
CITES["g38-ce-patrick"] = dict(short=("Catholic Encyclopedia", "Catholic Encyclopedia"),
    t="St. Patrick",
    by=("Patrick Francis Cardinal Moran, The Catholic Encyclopedia, vol. 11 (New York, 1911), New Advent", "Y Cardinal Patrick Francis Moran, The Catholic Encyclopedia, cyf. 11 (Efrog Newydd, 1911), New Advent"),
    note=("Palladius had received the Irish mission before Patrick; Patrick came to Ireland, the article reckons, in 433; ‘in 444 a site for a church was granted at Armagh’, and Patrick chose the hill on which the old cathedral of Armagh stands; he founded churches and ‘ordained persons of every grade’; at Tara he ‘is said to have plucked a shamrock from the sward’ to explain the Trinity; he died at Saul on 17 March, 493, ‘some sources say 460 or 461’.",
          "Roedd Palladius wedi derbyn y genhadaeth i Iwerddon cyn Padrig; daeth Padrig i Iwerddon, yn ôl yr erthygl, yn 433; ‘yn 444 rhoddwyd safle i eglwys yn Armagh’, a dewisodd Padrig y bryn y saif hen eglwys gadeiriol Armagh arno; sefydlodd eglwysi ac urddo pobl o bob gradd; yn Tara dywedir iddo dynnu meillionen o’r glaswellt i egluro’r Drindod; bu farw yn Saul ar 17 Mawrth 493, ‘dywed rhai ffynonellau 460 neu 461’."),
    url="https://www.newadvent.org/cathen/11554a.htm", lang="en")

# ---------- Brychan; Riothamus ----------
CITES["g38-bg-brychan"] = dict(short=_LBS,
    t="The Lives of the British Saints, vol. I, pp. 303–321: S. Brychan",
    by=_LBS_BY,
    note=("A legend of Saint Nectan found at Hartland in north Devon lists twenty-four children of Brychan, all of whom, it says, became saints and lived as hermits in Devon and Cornwall; the authors take Merewenna and Morwenna to be one saint, ‘patroness of Marhamchurch and of Morwenstow’.",
          "Mae chwedl am Sant Nectan a gafwyd yn Hartland yng ngogledd Dyfnaint yn rhestru pedwar ar hugain o blant Brychan, a ddaeth i gyd, meddai, yn seintiau a fu’n byw fel meudwyaid yn Nyfnaint a Chernyw; mae’r awduron yn cymryd mai’r un sant oedd Merewenna a Morwenna, ‘nawddsant Marhamchurch a Morwenstow’."),
    url="https://archive.org/stream/livesofbritishsa01bariuoft/livesofbritishsa01bariuoft_djvu.txt", lang="en")
CITES["g38-gregory-2-18"] = dict(short=("Gregory of Tours, II.18", "Gregory o Tours, II.18"),
    t="History of the Franks, book II, chapter 18 (translated by Ernest Brehaut, 1916)",
    by=("Gregory of Tours, Internet Medieval Sourcebook, Fordham University", "Gregory o Tours, Internet Medieval Sourcebook, Prifysgol Fordham"),
    note=("‘The Britanni were driven from Bourges by the Goths, and many were slain at the village of Déols.’",
          "Gyrrwyd y Brythoniaid o Bourges gan y Gothiaid, a lladdwyd llawer ym mhentref Déols."),
    url="https://sourcebooks.fordham.edu/basis/gregory-hist.asp", lang="en")

# ---------- Saint Dyfrig ----------
CITES["g38-life-dubricius"] = dict(short=("Book of Llandaf, Life of Dubricius", "Llyfr Llandaf, Buchedd Dyfrig"),
    t="The Life of St. Dubricius, from the Book of Llandaf (Liber Landavensis), chapters I–III, in the translation of W. J. Rees (1840)",
    by=("Book of Llandaf, on Mary Jones’s Celtic Literature Collective", "Llyfr Llandaf, ar Celtic Literature Collective Mary Jones"),
    note=("Pebiau, king of Ergyng, tried to drown and then to burn his daughter Eurddil when he found her with child, but she was found holding her son at Madle; the king embraced the infant, and at his touch was healed of ‘the incurable disease’ that made him foam at the mouth, and ‘he who at first was as a roaring lion, was now turned to a lamb’; Dubricius grew famous for learning, and scholars came to him, ‘particularly St. Teilo, Samson his disciple’ and many more; he kept two thousand clergy for seven years at Henllan on the Wye, and then founded his house at Mochros.",
          "Ceisiodd Pebiau, brenin Ergyng, foddi ac yna losgi ei ferch Eurddil pan gafodd hi’n feichiog, ond fe’i cafwyd yn dal ei mab ym Madle; cofleidiodd y brenin y baban, ac wrth ei gyffyrddiad fe’i hiachawyd o’r clefyd anwelladwy a wnâi iddo ewynnu o’i enau, a throdd ‘yr hwn a fu fel llew rhuadwy yn oen’; daeth Dyfrig yn enwog am ei ddysg, a deuai ysgolheigion ato, ‘yn enwedig Teilo Sant, Samson ei ddisgybl’ a llawer eraill; cadwodd ddwy fil o glerigwyr am saith mlynedd yn Henllan ar lan Gwy, ac yna sefydlodd ei dŷ ym Mochros."),
    url="https://www.maryjones.us/ctexts/dubricius.html", lang="en")
CITES["g38-geoffrey-9-1"] = dict(short=("Geoffrey of Monmouth", "Sieffre o Fynwy"),
    t="Histories of the Kings of Britain, book IX, chapter 1 (translated by Sebastian Evans, 1904)",
    by=("Geoffrey of Monmouth, Everyman edition", "Sieffre o Fynwy, argraffiad Everyman"),
    note=("After the death of Uther Pendragon the barons of Britain came to Silchester and urged ‘Dubricius, Archbishop of the City of Legions, that he should crown as king Arthur, the late King’s son’; ‘Dubricius therefore … assembled the other prelates, and did invest Arthur with the crown of the realm’, when Arthur ‘was a youth of fifteen years’.",
          "Wedi marw Uthr Bendragon daeth barwniaid Prydain i Silchester a phwyso ar Ddyfrig, archesgob Dinas y Llengoedd, i goroni Arthur, mab y diweddar frenin, yn frenin; felly casglodd Dyfrig y prelatiaid eraill a gosod coron y deyrnas ar Arthur, pan oedd Arthur yn llanc pymtheg oed."),
    url="https://archive.org/stream/geoffreyofmonmou00geofuoft/geoffreyofmonmou00geofuoft_djvu.txt", lang="en")
CITES["g38-ce-dubricius"] = dict(short=("Catholic Encyclopedia", "Catholic Encyclopedia"),
    t="St. Dubric (Dyfrig, Dubricius)",
    by=("Leslie Toke, The Catholic Encyclopedia, vol. 5 (New York, 1909), New Advent", "Leslie Toke, The Catholic Encyclopedia, cyf. 5 (Efrog Newydd, 1909), New Advent"),
    note=("‘He is usually represented holding two crosiers, which signify his jurisdiction over the Sees of Caerleon and Llandaff’; he is first named in a tenth-century manuscript of the Annales Cambriae; he retired to Bardsey and was buried there, and his body was translated by Urban, bishop of Llandaff, to a tomb in the cathedral.",
          "‘Fe’i dangosir fel arfer yn dal dwy ffon fagl, sy’n arwyddo ei awdurdod dros esgobaethau Caerllion a Llandaf’; fe’i henwir gyntaf mewn llawysgrif o’r ddegfed ganrif o’r Annales Cambriae; ymneilltuodd i Enlli a’i gladdu yno, a symudwyd ei gorff gan Urban, esgob Llandaf, i feddrod yn yr eglwys gadeiriol."),
    url="https://www.newadvent.org/cathen/05179a.htm", lang="en")
CITES["g38-geoffrey-9-3"] = dict(short=("Geoffrey of Monmouth", "Sieffre o Fynwy"),
    t="Histories of the Kings of Britain, book IX, chapters 3–4 (translated by Sebastian Evans, 1904)",
    by=("Geoffrey of Monmouth, Everyman edition", "Sieffre o Fynwy, argraffiad Everyman"),
    note=("The Saxons broke their covenant, landed at Totnes, ‘made for the country about Bath and besieged that city’; Arthur hurried south to raise the siege, and before the battle in Somerset ‘the holy Dubric, Archbishop of the City of Legions’ blessed the army from the top of a hill, and Arthur armed himself with his shield Priwen and his sword Caliburn.",
          "Torrodd y Saeson eu cyfamod, glanio yn Totnes, a mynd am gyffiniau Caerfaddon a gwarchae ar y ddinas honno; brysiodd Arthur tua’r de i godi’r gwarchae, a chyn y frwydr yng Ngwlad yr Haf bendithiodd Dyfrig sanctaidd, archesgob Dinas y Llengoedd, y fyddin o ben bryn, ac arfogodd Arthur ei hun â’i darian Prydwen a’i gleddyf Caledfwlch."),
    url="https://archive.org/stream/geoffreyofmonmou00geofuoft/geoffreyofmonmou00geofuoft_djvu.txt", lang="en")

# ---------- The school of Illtud ----------
CITES["g38-bg-illtud"] = dict(short=_LBS, t="The Lives of the British Saints, vol. III, pp. 303–317: S. Illtyd, Abbot, Confessor",
    by=_LBS_BY,
    note=("The only Life of Illtud, written after 1107 and before Geoffrey of Monmouth, makes him a soldier and the cousin of King Arthur, and ‘Illtyd is frequently called in Welsh Illtyd Farchog, i.e. the Knight’; he had as scholars Samson, Paul of Léon, Gildas and David; the cross at Llantwit raised by Samson for his soul names ILTUTI, and belongs to a century or two after him; ‘the day on which Illtyd died was November 6’.",
          "Mae’r unig Fuchedd i Illtud, a ysgrifennwyd ar ôl 1107 a chyn Sieffre o Fynwy, yn ei wneud yn filwr ac yn gefnder i’r Brenin Arthur, a ‘gelwir Illtud yn aml yn Gymraeg yn Illtud Farchog’; roedd Samson, Pol o Léon, Gildas a Dewi yn ddisgyblion iddo; mae’r groes yn Llanilltud a gododd Samson er mwyn ei enaid yn enwi ILTUTI, ac mae’n perthyn i ganrif neu ddwy ar ei ôl; 6 Tachwedd oedd dydd ei farw."),
    url="https://archive.org/stream/livesofbritishsa03bariuoft/livesofbritishsa03bariuoft_djvu.txt", lang="en")

# ---------- Gildas writes ----------
CITES["g38-bg-gildas"] = dict(short=_LBS, t="The Lives of the British Saints, vol. III, pp. 81–130: S. Gildas, Abbot, Confessor",
    by=_LBS_BY,
    note=("Gildas was born in Arecluta, ‘the country on the Clyde’, the son of Caw; besides the Life by Caradog there is a Life by a monk of Rhuys; he was a pupil of Illtud with Samson and Paul, and the Rhuys Life says he went to other schools besides; he settled at Rhuys in Brittany and was its abbot; the authors date his death to 570.",
          "Ganed Gildas yn Arecluta, ‘y wlad ar afon Clud’, yn fab i Gaw; yn ogystal â’r Fuchedd gan Garadog mae Buchedd gan fynach o Rhuys; roedd yn ddisgybl i Illtud gyda Samson a Pol, a dywed Buchedd Rhuys iddo fynd i ysgolion eraill hefyd; ymsefydlodd yn Rhuys yn Llydaw a bu’n abad yno; mae’r awduron yn dyddio ei farw i 570."),
    url="https://archive.org/stream/livesofbritishsa03bariuoft/livesofbritishsa03bariuoft_djvu.txt", lang="en")
CITES["g38-lloyd-gildasmss"] = dict(short=_LLOYD, t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, note to chapter V § ii: MSS. and Editions of Gildas (pp. 160–161)",
    by=_LLOYD_BY,
    note=("Of the surviving manuscripts of Gildas ‘the most important is Cottonian MS. Vitellius A. vi.’, from St Augustine’s abbey, Canterbury, ‘written in the eleventh century’; ‘the first editor of Gildas was the Italian Polydore Vergil’, whose edition ‘appeared in 1525’.",
          "O lawysgrifau Gildas sydd wedi goroesi, y bwysicaf yw llawysgrif Cotton Vitellius A. vi., o abaty Awstin Sant, Caergaint, a ysgrifennwyd yn yr unfed ganrif ar ddeg; yr Eidalwr Polydore Vergil oedd golygydd cyntaf Gildas, a daeth ei argraffiad allan yn 1525."),
    url=_LLOYD1, lang="en")
CITES["g38-gildas-kings"] = dict(short=("Gildas, On the Ruin of Britain", "Gildas, Ar Ddinistr Prydain"),
    t="Gildas, The Ruin of Britain, sections 28–36, translated by Hugh Williams (Cymmrodorion Record Series, 1899)",
    by=("Gildas, on tertullian.org", "Gildas, ar tertullian.org"),
    note=("Gildas speaks in turn to five kings of his day: Constantine, Aurelius Caninus, Vortipor of the Demetae (Dyfed), Cuneglasus and Maglocunus, ‘the island dragon’, and then calls them together ‘the above-named … five’.",
          "Mae Gildas yn annerch pum brenin ei ddydd yn eu tro: Cystennin, Aurelius Caninus, Gwrthefyr o’r Demetae (Dyfed), Cynlas a Maelgwn, ‘draig yr ynys’, ac yna’n eu galw ynghyd ‘y pump a enwyd uchod’."),
    url="https://www.tertullian.org/fathers/gildas_02_ruin_of_britain.htm", lang="en")

# ---------- Samson sails to Brittany ----------
CITES["g38-bg-samson"] = dict(short=_LBS, t="The Lives of the British Saints, vol. IV, pp. 130–170: S. Samson, Bishop, Confessor",
    by=_LBS_BY,
    note=("Samson crossed from Cornwall and made his headquarters at Dol, ‘so named from its meadows’, about 544, and Teilo visited him there in 547; from Dol he ruled over the Channel Islands and preached in Guernsey; he signed the decrees of a council at Paris, which Maassen dates between 556 and 573; he died about 565, on 28 July; the cathedral at Dol keeps his well and windows showing him sailing to Armorica and presiding at the council; a legend makes him one of the Seven Saints of Brittany; Athelstan in 933 dedicated the abbey of Milton Abbas in Dorset to SS. Mary, Michael, Samson and Branwaladr, having acquired their relics.",
          "Croesodd Samson o Gernyw a gwneud ei bencadlys yn Dol, a enwyd felly oherwydd ei dolydd, tua 544, ac ymwelodd Teilo ag ef yno yn 547; o Dol bu ganddo awdurdod dros Ynysoedd y Sianel a phregethodd yn Ynys y Garn; llofnododd ddeddfau cyngor ym Mharis, a ddyddir gan Maassen rhwng 556 a 573; bu farw tua 565, ar 28 Gorffennaf; mae’r eglwys gadeiriol yn Dol yn cadw ei ffynnon a ffenestri sy’n ei ddangos yn hwylio i Lydaw ac yn llywyddu’r cyngor; mae chwedl yn ei wneud yn un o Saith Sant Llydaw; yn 933 cysegrodd Athelstan abaty Milton Abbas yn Dorset i Fair, Mihangel, Samson a Branwaladr, wedi iddo gael eu creiriau."),
    url="https://archive.org/stream/livesofbritishsa04bariuoft/livesofbritishsa04bariuoft_djvu.txt", lang="en")

# ---------- Cadog at Llancarfan ----------
CITES["g38-bg-cadog"] = dict(short=_LBS, t="The Lives of the British Saints, vol. II, pp. 14–42: S. Cadoc or Catwg, Abbot, Bishop, Martyr",
    by=_LBS_BY,
    note=("The one full Life of Cadog was written by Lifris, son of Bishop Herwald and ‘Archdeacon of Glamorgan and Master of S. Cadoc of Llancarfan’; as a boy Cadog was taught by Tathan at Caerwent ‘in Donatus and Priscian, and other arts’ for twelve years; he studied three years in Ireland; in Brittany he settled on an island in the lagoon entered by the Passage of Etel; the authors’ tentative reckoning has him born about 497 and founding Llancarfan about 518, and the Council of Llanddewi Brefi about 545–546.",
          "Ysgrifennwyd yr unig Fuchedd lawn i Gadog gan Lifris, mab yr Esgob Herwald, ‘Archddiacon Morgannwg a Meistr Cadog Sant yn Llancarfan’; yn fachgen dysgwyd Cadog gan Dathan yng Nghaerwent ‘yn Donatus a Priscian, a chelfyddydau eraill’ am ddeuddeng mlynedd; astudiodd dair blynedd yn Iwerddon; yn Llydaw ymsefydlodd ar ynys yn y morlyn y deuir iddo drwy Fwlch Etel; yn ôl cyfrif petrus yr awduron fe’i ganed tua 497 a sefydlodd Lancarfan tua 518, a Chyngor Llanddewi Brefi tua 545–546."),
    url="https://archive.org/stream/livesofbritishsa02bariuoft/livesofbritishsa02bariuoft_djvu.txt", lang="en")
CITES["g38-bbc-llancarfan"] = dict(short=("BBC News, 2013", "BBC News, 2013"),
    t="15th Century paintings unveiled to public in Llancarfan (13 December 2013)",
    by=("Carwyn Jones, BBC News Wales", "Carwyn Jones, BBC News Wales"),
    note=("Rare fifteenth-century paintings at St Cadoc’s, Llancarfan, found by experts brought in to look into a thin red line of paint on the wall, were being unveiled to the public; they include a huge wall painting of St George and the Dragon and a fresco of the Seven Deadly Sins.",
          "Roedd paentiadau prin o’r bymthegfed ganrif yn Eglwys Cadog, Llancarfan, a gafwyd gan arbenigwyr a ddaeth i ymchwilio i linell denau goch o baent ar y wal, yn cael eu dadorchuddio i’r cyhoedd; yn eu plith mae paentiad mawr o Sain Siôr a’r Ddraig a ffresgo o’r Saith Pechod Marwol."),
    url="https://www.bbc.co.uk/news/av/uk-wales-25374914", lang="en")

# ---------- Camlann ----------
CITES["g38-bg-cynwyl"] = dict(short=_LBS, t="The Lives of the British Saints, vol. II, pp. 275–277: S. Cynwyl",
    by=_LBS_BY,
    note=("Cynwyl Sant is named in the text of Culhwch and Olwen as ‘the third man that escaped from the Battle of Camlan, and he was the last who parted from Arthur, on Hengroen his horse’, the other two being Morfran ab Tegid and Sandde Bryd Angel; Cad Gamlan is ‘so often alluded to in the mediaeval Welsh bards’.",
          "Enwir Cynwyl Sant yn chwedl Culhwch ac Olwen fel y trydydd gŵr a ddihangodd o frwydr Camlan, a’r olaf a ymadawodd ag Arthur, ar Hengroen ei farch, a’r ddau arall oedd Morfran ab Tegid a Sandde Bryd Angel; cyfeirir yn fynych at Gad Gamlan gan feirdd Cymru’r Oesoedd Canol."),
    url="https://archive.org/stream/livesofbritishsa02bariuoft/livesofbritishsa02bariuoft_djvu.txt", lang="en")

# ---------- The synod at Llanddewi Brefi ----------
CITES["g38-bg-david"] = dict(short=_LBS, t="The Lives of the British Saints, vol. II, pp. 285–322: S. David, Bishop, Confessor",
    by=_LBS_BY,
    note=("‘David is represented in art as a bishop, with a dove whispering in his ear’; his Life says his fellow-pupils often saw such a bird, with a golden beak, playing about him, and it sat on his shoulder at the Brefi synod; the leek is also his emblem.",
          "Dangosir Dewi mewn celfyddyd fel esgob, gyda cholomen yn sibrwd yn ei glust; dywed ei Fuchedd i’w gyd-ddisgyblion weld aderyn felly, â phig aur, yn chwarae o’i gwmpas yn aml, ac eisteddodd ar ei ysgwydd yn synod Brefi; mae’r genhinen hefyd yn arwydd iddo."),
    url="https://archive.org/stream/livesofbritishsa02bariuoft/livesofbritishsa02bariuoft_djvu.txt", lang="en")

# ---------- Deiniol at Bangor ----------
CITES["g38-lloyd-bangor"] = dict(short=_LLOYD, t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, note to chapter VI § ii: Bangor (pp. 192–193)",
    by=_LLOYD_BY,
    note=("The first and most famous Bangor was ‘that on the Menai Straits, known to this day among Welshmen as Bangor Fawr yn Arfon’, the ‘Bennchor moer in Britannia’ whose burning the Annals of Ulster record under 631, ‘really 634’; it is commonly said to have been founded early in the sixth century.",
          "Y Bangor cyntaf a’r enwocaf oedd yr un ar lan y Fenai, a elwir gan y Cymry hyd heddiw yn Fangor Fawr yn Arfon, y ‘Bennchor moer in Britannia’ y cofnodir ei llosgi gan Flwyddnodau Ulster dan 631, sef 634 mewn gwirionedd; dywedir yn gyffredin iddi gael ei sefydlu’n gynnar yn y chweched ganrif."),
    url=_LLOYD1, lang="en")

# ---------- Teilo of Llandeilo ----------
CITES["g38-teilo-ll"] = dict(short=("Life of Teilo", "Buchedd Teilo"), t="Vita Sancti Teliaui (Liber Landavensis), §§1–18: edited text and translation",
    by=("ed. and trans. Ben Guy, The Cult of Saints in Wales project (saints.wales)", "gol. a chyf. Ben Guy, prosiect Cwlt y Seintiau yng Nghymru (saints.wales)"),
    note=("In his youth Teilo was taught by ‘holy Dyfrig the archbishop, whose immediate successor he was’; on the night of his burial the clergy of three of his churches, Penally for his ancestors, Llandeilo Fawr where he had lived and ended his life on the bank of the Tywi, and Llandaff for the see, each claimed his body; after fasting and prayer they found in the morning ‘three bodies, which had the same size physically, and the same beauty in the face’, and each buried one, though the Life holds that the true body was brought to Llandaff, where the sick are cured at his tomb.",
          "Yn ei ieuenctid dysgwyd Teilo gan ‘Ddyfrig sanctaidd yr archesgob, a’i dilynodd yn union ar ei ôl’; ar noson ei gladdu hawliodd clerigwyr tair o’i eglwysi ei gorff, Penalun oherwydd ei hynafiaid, Llandeilo Fawr lle bu’n byw ac y gorffennodd ei oes ar lan Tywi, a Llandaf oherwydd yr esgobaeth; wedi ympryd a gweddi cawsant yn y bore dri chorff o’r un maint a’r un harddwch wyneb, a chladdodd pob un un ohonynt, er bod y Fuchedd yn dal mai i Landaf y daethpwyd â’r gwir gorff, lle iacheir y cleifion wrth ei fedd."),
    url="https://saints.wales/wp-content/uploads/2023/01/TeliauiLL.pdf", lang="en")

# ---------- Llanelwy ----------
CITES["g38-jocelyn-kentigern"] = dict(short=("Jocelyn, Life of Kentigern", "Jocelyn, Buchedd Cyndeyrn"),
    t="Jocelyn of Furness, The Life of Saint Kentigern, chapters i, xxiii and xxvii (translated by Cynthia Whiddon Green)",
    by=("Jocelyn of Furness, Internet Medieval Sourcebook, Fordham University", "Jocelyn o Furness, Internet Medieval Sourcebook, Prifysgol Fordham"),
    note=("Kentigern came of a royal line, for ‘his mother was a daughter of a certain king’ in the North land of the Britons; when men of the kindred of King Morken plotted to kill him he left his own country and came to Saint David in Wales; from his monastery he ‘went to Rome seven times’, and he was called home by King Rederech.",
          "Roedd Cyndeyrn o linach frenhinol, oherwydd roedd ei fam yn ferch i frenin yng ngogledd tir y Brythoniaid; pan gynllwyniodd gwŷr o dylwyth y Brenin Morken i’w ladd gadawodd ei wlad ei hun a dod at Ddewi Sant yng Nghymru; o’i fynachlog aeth i Rufain saith gwaith, a galwyd ef adref gan y Brenin Rhydderch."),
    url="https://sourcebooks.fordham.edu/basis/Jocelyn-LifeofKentigern.asp", lang="en")

# ---------- Taliesin sings for Urien ----------
CITES["g38-taliesin-refrain"] = dict(short=("Book of Taliesin", "Llyfr Taliesin"),
    t="The Book of Taliesin XXXV, The Affair of Argoed Llwyfain (with XXXI, The Battle of Gwenystrad, and XXXII, Song for Urien Rheged)",
    by=("Taliesin, English text on Mary Jones’s Celtic Literature Collective", "Taliesin, testun Saesneg ar Celtic Literature Collective Mary Jones"),
    note=("These songs to Urien end with the same closing lines: ‘And until I fail in old age, In the sore necessity of death, May I not be smiling, If I praise not Urien.’",
          "Mae’r caneuon hyn i Urien yn diweddu â’r un llinellau: ‘A hyd nes y methaf mewn henaint, yn angen dygn angau, na fyddaf lawen, oni molaf Urien.’"),
    url="https://www.maryjones.us/ctexts/t35.html", lang="en")
CITES["g38-hanes-taliesin"] = dict(short=("Hanes Taliesin", "Hanes Taliesin"), t="The History of Taliesin (Hanes Taliesin), the opening of the text",
    by=("Hanes Taliesin, English text on maryjones.us", "Hanes Taliesin, testun Saesneg ar maryjones.us"),
    note=("Caridwen set ‘Gwion Bach the son of Gwreang of Llanfair in Caereinion’ to stir her cauldron; later a leathern bag was found on a pole of the weir of Gwyddno, between Dyfi and Aberystwyth, and when it was opened the man who saw the boy’s forehead said, ‘Behold a radiant brow!’ ‘Taliesin be he called,’ said Elphin, son of Gwyddno, who took him home, where his wife nursed him.",
          "Gosododd Ceridwen ‘Gwion Bach fab Gwreang o Lanfair yng Nghaereinion’ i droi ei pheiriant; yn ddiweddarach cafwyd cwd lledr ar bolyn yng nghored Gwyddno, rhwng Dyfi ac Aberystwyth, a phan agorwyd ef dywedodd y gŵr a welodd dalcen y bachgen, ‘Wele dalcen disglair!’ ‘Taliesin y gelwir ef,’ meddai Elffin fab Gwyddno, a aeth ag ef adref, lle magwyd ef gan ei wraig."),
    url="https://maryjones.us/ctexts/taliesin.html", lang="en")

# ---------- The battle of Arfderydd ----------
CITES["g38-lloyd-arfderydd"] = dict(short=_LLOYD, t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 166–167, with notes 20–22",
    by=_LLOYD_BY,
    note=("The battle of Arderydd is said to have given Rhydderch his commanding position, ‘a triumph won by Rhydderch over Gwenddoleu’; Skene placed it ‘in the neighbourhood of Arthuret, a little north of Carlisle’, following a passage in the fifteenth-century chronicle of Fordun on a battle ‘between Lidel and Carwanolow’; the name of Gwenddoleu lives on in Carwhinelow, near Arthuret.",
          "Dywedir i frwydr Arfderydd roi i Rydderch ei safle uchel, ‘buddugoliaeth a enillodd Rhydderch ar Wenddolau’; gosododd Skene hi yng nghyffiniau Arthuret, ychydig i’r gogledd o Gaerliwelydd, gan ddilyn darn mewn argraffiad o’r bymthegfed ganrif o gronicl Fordun am frwydr rhwng Lidel a Carwanolow; mae enw Gwenddolau yn fyw o hyd yn Carwhinelow, ger Arthuret."),
    url=_LLOYD1, lang="en")
CITES["g38-triads-faithful"] = dict(short=("The Welsh Triads, Red Book", "Trioedd Ynys Prydain, y Llyfr Coch"),
    t="The Hergest Triads: the Three Faithful War-Bands of the Island of Britain",
    by=("The Red Book of Hergest, on Mary Jones’s Celtic Literature Collective", "Llyfr Coch Hergest, ar Celtic Literature Collective Mary Jones"),
    note=("Among the Three Faithful War-Bands of the Island of Britain is ‘the War-Band of Gwenddolau son of Ceidiaw at Ar(f)derydd, who continued the battle for a fortnight and a month after their lord was slain’.",
          "Ymhlith Tair Gosgordd Ffyddlon Ynys Prydain mae gosgordd Gwenddolau fab Ceidio yn Arfderydd, a ddaliodd ati i ymladd am bythefnos a mis wedi lladd eu harglwydd."),
    url="https://www.maryjones.us/ctexts/triads1.html", lang="en")
CITES["g38-bbc-dialogue"] = dict(short=("Black Book of Carmarthen", "Llyfr Du Caerfyrddin"),
    t="The Dialogue of Myrddin and Taliesin (The Black Book of Carmarthen I)",
    by=("English text on Mary Jones’s Celtic Literature Collective", "Testun Saesneg ar Celtic Literature Collective Mary Jones"),
    note=("Myrddin and Taliesin speak in turn of the fallen, Cedfyl and Cadfan, Dyel son of Erbin and others, of Maelgwn’s men who made ‘a lifetime of preparation’ for ‘this battle, Arderydd’, of the seven sons of Eliffer, and of ‘seven score heroes, maddened by battle’ who fled ‘to the forest of Celyddon’.",
          "Mae Myrddin a Thaliesin yn sôn yn eu tro am y rhai a syrthiodd, Cedfyl a Chadfan, Dyel fab Erbin ac eraill, am wŷr Maelgwn a fu’n paratoi oes gyfan ar gyfer brwydr Arfderydd, am saith mab Eliffer, ac am saith ugain o arwyr, wedi gwallgofi yn y frwydr, a ffodd i Goed Celyddon."),
    url="https://www.maryjones.us/ctexts/bbc01.html", lang="en")

# ---------- Y Gododdin ----------
CITES["g38-gododdin-w"] = dict(short=("Y Gododdin", "Y Gododdin"), t="Y Gododdin, from the Book of Aneirin, stanzas VIII, XXXI and XXXII (Welsh text)",
    by=("Aneirin, Welsh text on Mary Jones’s Celtic Literature Collective", "Aneirin, testun Cymraeg ar Celtic Literature Collective Mary Jones"),
    note=("‘Gwyr a aeth gatraeth … Trychant trwy beiryant en cattau’, the men who went to Catraeth, three hundred in battle; ‘Gosgord mynydawc enwawc en reit, Gwerth eu gwled e ved vu eu heneit’, the war band of Mynyddawg, whose lives were the price of their feast of mead; ‘Blwydyn od uch med mawr eu haruaeth’, a year over mead, great their purpose.",
          "‘Gwyr a aeth gatraeth … Trychant trwy beiryant en cattau’, y gwŷr a aeth i Gatraeth, trichant mewn brwydr; ‘Gosgord mynydawc enwawc en reit, Gwerth eu gwled e ved vu eu heneit’, gosgordd Mynyddog, a’u heinioes oedd pris eu gwledd o fedd; ‘Blwydyn od uch med mawr eu haruaeth’, blwyddyn uwch medd, mawr eu harfaeth."),
    url="https://www.maryjones.us/ctexts/a01w.html")

# ---------- Urien besieges Lindisfarne ----------
CITES["g38-lloyd-urien"] = dict(short=_LLOYD, t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, p. 165, with note 13",
    by=_LLOYD_BY,
    note=("The Saxon Genealogies describe Urien as ‘the most brilliant war-leader on the British side’; ‘he besieged the English for three days and three nights in the island of Lindisfarne’, the Insula Metcaud, but fell a victim to the jealousy of Morgan, who contrived his death in the course of the expedition; he lived on for many centuries as Urien of Rheged, a figure of importance in Welsh story.",
          "Mae’r Achau Saesneg yn disgrifio Urien fel arweinydd rhyfel disgleiriaf y Brythoniaid; gwarchaeodd ar y Saeson am dri diwrnod a thair noson yn ynys Lindisfarne, yr Insula Metcaud, ond syrthiodd yn ysglyfaeth i genfigen Morgan, a drefnodd ei farw yn ystod y cyrch; parhaodd am ganrifoedd lawer fel Urien Rheged, ffigur pwysig yn chwedlau Cymru."),
    url=_LLOYD1, lang="en")

# ---------- The wisest of kings ----------
CITES["g38-geoffrey-12-1"] = dict(short=("Geoffrey of Monmouth", "Sieffre o Fynwy"),
    t="Histories of the Kings of Britain, book XII, chapter 1 (translated by Sebastian Evans, 1904)",
    by=("Geoffrey of Monmouth, Everyman edition", "Sieffre o Fynwy, argraffiad Everyman"),
    note=("All the princes of the Britons met in the city of Leicester and made Cadvan their king; Ethelfrid’s banished wife, with child, took refuge in Cadvan’s household, where she bore a son, and the two boys, Cadwallo and Edwin, ‘were nurtured together as became princes of the blood royal’, and were later sent to Solomon, king of the Armorican Britons.",
          "Daeth holl dywysogion y Brythoniaid ynghyd yn ninas Caerlŷr a gwneud Cadfan yn frenin arnynt; cafodd gwraig alltud Ethelfrid, a hithau’n feichiog, nodded yn llys Cadfan, lle ganwyd mab iddi, a magwyd y ddau fachgen, Cadwallon ac Edwin, gyda’i gilydd fel gweddai i dywysogion o waed brenhinol, ac yn ddiweddarach anfonwyd hwy at Selyf, brenin Brythoniaid Llydaw."),
    url="https://archive.org/stream/geoffreyofmonmou00geofuoft/geoffreyofmonmou00geofuoft_djvu.txt", lang="en")

# ---------- Tewdrig at Tintern ----------
CITES["g38-bg-tewdrig"] = dict(short=_LBS, t="The Lives of the British Saints, vol. IV, pp. 252–254: S. Tewdrig, King, Martyr",
    by=_LBS_BY,
    note=("Tewdrig was the son of Teithfall and the father of Meurig, king of Morganwg; in his old age he gave up the rule of Morganwg to Meurig and lived as a hermit in a cell in the rock at Tintern on the Wye; when the Saxons burst in on Gwent he took up arms again; an angel foretold that the foe would flee, that ‘thenceforth for thirty years, during the reign of thy son, they will not venture into the land’, and that he would be wounded at the ford of Tintern; he stood fully armed at the head of the troops to defend the ford over the Wye, the Saxons fled, but a lance thrown across the water wounded him; he wished his body to rest on the Isle of Echni, the Flat Holm; a wagon drawn by two stags carried him to the bank of the Severn, where a sparkling spring began to flow, and there he died; Meurig built an oratory on the spot, blessed by Oudoceus, at Mathern below Chepstow, and he was laid there; Bishop Godwin (1601–18) set up a tablet to him in the chancel and, digging, found a stone coffin holding the almost perfect skeleton, with a fracture of the skull that showed the cause of death; at the restoration of the chancel in 1881 the coffin and bones were found again beneath the tablet; Mathern church is still dedicated to him and was formerly Merthyr Tewdrig, his martyrium.",
          "Mab Teithfall oedd Tewdrig a thad Meurig, brenin Morgannwg; yn ei henaint rhoddodd lywodraeth Morgannwg i Feurig a byw’n feudwy mewn cell yn y graig yn Nhyndyrn ar afon Gwy; pan ruthrodd y Saeson i Went cododd arfau eto; proffwydodd angel y ffoai’r gelyn, na fentrent i’r wlad am ddeng mlynedd ar hugain, yn ystod teyrnasiad ei fab, ac y câi ef ei glwyfo yn rhyd Tyndyrn; safodd yn arfog ar ben y fyddin i amddiffyn y rhyd dros afon Gwy, ffodd y Saeson, ond clwyfwyd ef gan waywffon a daflwyd dros y dŵr; dymunai i’w gorff orffwys ar Ynys Echni; cludodd gwagen a dynnid gan ddau garw ef i lan Hafren, lle dechreuodd ffynnon loyw darddu, ac yno bu farw; cododd Meurig areithfa yn y fan, a fendithiwyd gan Euddogwy, ym Mathern islaw Cas-gwent, a chladdwyd ef yno; gosododd yr Esgob Godwin (1601–18) lechen er cof amdano yn y gangell a, thrwy gloddio, cafodd arch garreg yn dal y sgerbwd bron yn gyfan, gyda thoriad yn y benglog a ddangosai achos ei farw; wrth adfer y gangell yn 1881 cafwyd yr arch a’r esgyrn eto o dan y llechen; mae eglwys Mathern wedi’i chysegru iddo o hyd, a’i henw gynt oedd Merthyr Tewdrig, ei ferthyrfa."),
    url="https://archive.org/stream/livesofbritishsa04bariuoft/livesofbritishsa04bariuoft_djvu.txt", lang="en")

# ---------- Gwenfrewi's well ----------
CITES["g38-bg-gwenfrewi"] = dict(short=_LBS, t="The Lives of the British Saints, vol. III, pp. 185–196: S. Gwenfrewi, or Winefred, Virgin, Martyr",
    by=_LBS_BY,
    note=("By her Lives, Gwenfrewi was the only child of Teuyth and Gwenlo, sister of Beuno, who built a cell and chapel at Sychnant; one Sunday Caradog, a youth of royal blood, came to the house while her parents were at Mass and pressed himself on her; she fled down the valley to Beuno’s chapel, and he overtook her at the chapel door and cut off her head with his sword; where the head fell the rock opened and a spring bubbled up; Beuno set her head back on and she recovered, keeping always a scar; she went later by Deifer at Bodfari and Sadwrn at Henllan to Eleri at Gwytherin, where she became superior over the virgins, died and was buried; her relics were carried with great pomp to Shrewsbury Abbey in 1138; the well is the most copious natural spring in Britain, counted one of the Seven Wonders of Wales, and the chapel over it was built by Margaret, Countess of Richmond, mother of Henry VII; her feasts are 22 June and 3 November.",
          "Yn ôl ei Bucheddau, unig blentyn Teuyth a Gwenlo, chwaer Beuno, oedd Gwenfrewi; cododd Beuno gell a chapel yn Sychnant; un Sul daeth Caradog, llanc o waed brenhinol, i’r tŷ tra oedd ei rhieni yn yr offeren a cheisio’i threisio; ffodd hi i lawr y cwm i gapel Beuno, a daliodd ef hi wrth ddrws y capel a thorri ei phen â’i gleddyf; lle syrthiodd y pen agorodd y graig a tharddodd ffynnon; gosododd Beuno ei phen yn ôl a daeth hi ati ei hun, gan gadw craith am byth; aeth wedyn heibio Deifer ym Modfari a Sadwrn yn Henllan at Eleri yng Ngwytherin, lle daeth yn ben ar y gwyryfon, a bu farw a’i chladdu; cludwyd ei chreiriau mewn rhwysg mawr i Abaty Amwythig yn 1138; y ffynnon yw’r tarddiad naturiol helaethaf ym Mhrydain, un o Saith Rhyfeddod Cymru, a chodwyd y capel drosti gan Margaret, Iarlles Richmond, mam Harri VII; ei gwyliau yw 22 Mehefin a 3 Tachwedd."),
    url="https://archive.org/stream/livesofbritishsa03bariuoft/livesofbritishsa03bariuoft_djvu.txt", lang="en")

# ---------- Patrick (fetched pages) ----------
CITES["g38-confessio"] = dict(short=("Patrick, Confessio", "Padrig, Confessio"),
    t="Confession, sections 1, 14 and 32, with the notes on the translation (English translation, Royal Irish Academy)",
    by=("Saint Patrick’s Confessio, Royal Irish Academy (confessio.ie)", "Saint Patrick’s Confessio, Academi Frenhinol Iwerddon (confessio.ie)"),
    note=("‘My father was Calpornius. He was a deacon; his father was Potitus, a priest, who lived at Bannavem Taburniae … that is where I was taken prisoner. I was about sixteen at the time … I was taken into captivity in Ireland, along with thousands of others’; he writes of ‘the many thousands of my brothers and sisters – the children whom I baptised in the Lord’, and of being told ‘you are being given the rank of bishop’; the notes say that exact dates for Patrick are uncertain, that ‘his arrival in Ireland is often dated as 432, and his death occurring in 461’, and that of the eight manuscripts of his writings the oldest, of 807, is in the Book of Armagh.",
          "‘Fy nhad oedd Calpornius. Diacon ydoedd; ei dad yntau oedd Potitus, offeiriad, a oedd yn byw yn Bannavem Taburniae … dyna lle y’m cymerwyd yn garcharor. Roeddwn tua un ar bymtheg oed’; ‘cymerwyd fi’n gaeth i Iwerddon, gyda miloedd o rai eraill’; mae’n sôn am ‘y miloedd lawer o’m brodyr a’m chwiorydd – y plant a fedyddiais yn yr Arglwydd’, ac am gael gwybod ‘rhoddir iti radd esgob’; dywed y nodiadau fod union ddyddiadau Padrig yn ansicr, mai ‘432 yw’r dyddiad a roddir amlaf i’w ddyfodiad i Iwerddon, a 461 i’w farw’, ac mai’r hynaf o wyth llawysgrif ei weithiau, o 807, yw’r un yn Llyfr Armagh."),
    url="https://www.confessio.ie/etexts/confessio_english", lang="en")

# ---------- A bishop of the Britons in Gaul ----------
CITES["g38-wiseman-tours"] = dict(short=("Wiseman, JAEMA 2011", "Wiseman, JAEMA 2011"),
    t="A British legion stationed near Orléans c. 530? Evidence for Brittonic military activity in late antique Gaul, section 2.1",
    by=("Howard M. Wiseman, Journal of the Australian Early Medieval Association 7 (2011), pp. 9–31", "Howard M. Wiseman, Journal of the Australian Early Medieval Association 7 (2011), tt. 9–31"),
    note=("In legend, first recorded in the Historia Brittonum, the crossing of the Britons to Gaul began with Magnus Maximus in 383; the true course of the migration is uncertain, ‘but the attendance of Mansuetus, episcopus Britannorum, at the 461 Synod of Tours is generally taken as evidence that it was well underway by the mid-fifth century’; the settlement was densest in the peninsula to which they gave their name, but ‘Bret-’ place-names and dedications to Brittonic saints are found throughout Armorica; Litavia was the name the Britons gave to Brittany.",
          "Yn ôl y chwedl, a gofnodwyd gyntaf yn yr Historia Brittonum, dechreuodd y Brythoniaid groesi i Âl gyda Macsen Wledig yn 383; mae gwir hynt yr ymfudo yn ansicr, ‘ond cymerir presenoldeb Mansuetus, episcopus Britannorum, yn Synod Tours 461 yn gyffredinol yn dystiolaeth ei fod ar droed ers canol y bumed ganrif’; roedd yr ymsefydlu ddwysaf yn y penrhyn a gafodd ei enw ganddynt, ond ceir enwau lleoedd ‘Bret-’ a chysegriadau i saint Brythonig drwy Armorica; Litavia (Llydaw) oedd enw’r Brythoniaid ar Lydaw."),
    url="https://howardwiseman.me/DECB/papers/Wiseman-Dalmas-JAEMA-2011.pdf", lang="en")

# ---------- Riothamus ----------
CITES["g38-sidonius-3-9"] = dict(short=("Sidonius Apollinaris, Letters", "Sidonius Apollinaris, Llythyrau"),
    t="Letters, book III, letter 9: ‘To his friend Riothamus’, about A.D. 472",
    by=("Sidonius Apollinaris, translated by O. M. Dalton (Oxford, 1915), tertullian.org", "Sidonius Apollinaris, cyfieithiad O. M. Dalton (Rhydychen, 1915), tertullian.org"),
    note=("Sidonius writes to Riothamus as a friend, ‘mingling compliment with grievance’, remembering ‘the burdensome and delicate sense of honour which makes you so ready to blush for others’ faults’, and asks him to hear fairly the case of the humble bearer of the letter, who complains that the Bretons are enticing his slaves away.",
          "Mae Sidonius yn ysgrifennu at Riothamus fel cyfaill, ‘gan gymysgu canmoliaeth a chwyn’, gan gofio ‘yr ymdeimlad trwm a thyner o anrhydedd sy’n eich gwneud mor barod i gochi am feiau pobl eraill’, a gofyn iddo wrando’n deg ar achos dygiedydd distadl y llythyr, sy’n cwyno bod y Llydawiaid yn denu ei gaethweision ymaith."),
    url="https://www.tertullian.org/fathers/sidonius_letters_03book3.htm", lang="en")

# ---------- Camlann ----------
CITES["g38-breeze-camlan"] = dict(short=("Breeze, British Battles 493–937", "Breeze, British Battles 493–937"),
    t="British Battles 493–937: Mount Badon to Brunanburh, chapter 2, ‘537: Arthur’s Death at Camlan or Castlesteads, Cumbria’, pp. 11–24 (summary)",
    by=("Andrew Breeze, Anthem Press, 2020; Cambridge Core", "Andrew Breeze, Anthem Press, 2020; Cambridge Core"),
    note=("‘Arthur is as historical as Oliver Cromwell or Abraham Lincoln, and we have plenty of hard information on him, including the place and date of his death: in 537 at Camlan or Castlesteads, on Hadrian’s Wall, north-east of Carlisle’; the Annales Cambriae entry reads ‘Gueith Camlann, in qua Arthur et Medraut corruere; et mortalitas in Britannia et Hibernia fuit’; gueith is Old Welsh for ‘battle’, and the archaeologist O. G. S. Crawford identified Camlann as the fort of Camboglanna on Hadrian’s Wall; mortalitas should be taken as ‘famine’, part of a worldwide one during the volcanic winter of 536–37.",
          "‘Mae Arthur mor hanesyddol ag Oliver Cromwell neu Abraham Lincoln, ac mae gennym ddigon o wybodaeth gadarn amdano, gan gynnwys lle a dyddiad ei farw: yn 537 yng Nghamlan neu Castlesteads, ar Fur Hadrian, i’r gogledd-ddwyrain o Gaerliwelydd’; darllen cofnod Annales Cambriae ‘Gueith Camlann, in qua Arthur et Medraut corruere; et mortalitas in Britannia et Hibernia fuit’; gueith yw ‘brwydr’ yn Hen Gymraeg, a nododd yr archaeolegydd O. G. S. Crawford mai caer Camboglanna ar Fur Hadrian oedd Camlann; dylid deall mortalitas fel ‘newyn’, rhan o newyn byd-eang yn ystod gaeaf folcanig 536–37."),
    url="https://www.cambridge.org/core/books/british-battles-493937/537-arthurs-death-at-camlan-or-castlesteads-cumbria/452DF9448553C3904F2CC05773F5175A", lang="en")

# ---------- Aberfan's money returned ----------
CITES["g38-hansard-sodavies"] = dict(short=("Hansard, 1968", "Hansard, 1968"), t="Mines and Quarries (Tips) Bill, second reading: speech of S. O. Davies, MP for Merthyr Tydfil",
    by=("UK Parliament, Historic Hansard, House of Commons, 7 November 1968, cols 1148–1151", "Senedd y DU, Hansard Hanesyddol, Tŷ’r Cyffredin, 7 Tachwedd 1968, colofnau 1148–1151"),
    note=("S. O. Davies said the disaster ‘occurred in my constituency, and I live in the shadow of its consequences every time I am at home’; he asked whether the Government were ‘still determined to take from Aberfan £250,000’, calling it ‘a cruel thing to take that money from that village after that appalling disaster’ while ‘that nightmarish, ghastly tip still overhangs Aberfan’, and asked whether they had abandoned the idea of taking it ‘wholly illegally, wholly by sheer blackmail’, money wanted ‘so that we can make a new environment for those stricken people in Aberfan’.",
          "Dywedodd S. O. Davies i’r trychineb ddigwydd yn ei etholaeth, a’i fod yn byw yng nghysgod ei ganlyniadau bob tro y byddai gartref; gofynnodd a oedd y Llywodraeth ‘yn dal yn benderfynol o gymryd £250,000 oddi ar Aberfan’, gan ei alw’n ‘beth creulon cymryd yr arian hwnnw oddi ar y pentref hwnnw wedi’r trychineb erchyll hwnnw’ tra bo’r domen hunllefus yn dal i grogi uwchben Aberfan, a gofynnodd a oeddent wedi rhoi’r gorau i’r syniad o’i gymryd ‘yn gwbl anghyfreithlon, drwy flacmel noeth’, arian yr oedd ei angen ‘er mwyn creu amgylchedd newydd i’r bobl drallodus hynny yn Aberfan’."),
    url="https://api.parliament.uk/historic-hansard/commons/1968/nov/07/mines-and-quarries-tips-bill", lang="en")

# ---------- The Wales Millennium Centre ----------
CITES["g38-wmc-residents"] = dict(short=("Wales Millennium Centre", "Canolfan Mileniwm Cymru"), t="Resident Organisations (2009, archived)",
    by=("Wales Millennium Centre website, 2009 (Internet Archive)", "Gwefan Canolfan Mileniwm Cymru, 2009 (Internet Archive)"),
    note=("‘Since opening its doors in 2004 the Centre has already become an internationally significant cultural icon for Wales’; ‘With eight resident companies Wales Millennium Centre is a true furnace of creativity’; the resident organisations listed are Academi, the Welsh National Literature Promotion Agency; Diversions, ‘a contemporary icon for Wales’; Hijinx Theatre; Touch Trust; Tŷ Cerdd, ‘the music of Wales to the world’; Urdd Gobaith Cymru, ‘Wales’ leading youth organisation’; Welsh National Opera; and the BBC National Orchestra of Wales.",
          "‘Ers agor ei drysau yn 2004 mae’r Ganolfan eisoes wedi dod yn eicon diwylliannol o bwys rhyngwladol i Gymru’; mae wyth cwmni preswyl yn ei gwneud ‘yn ffwrnais greadigrwydd go iawn’; y sefydliadau preswyl a restrir yw’r Academi, asiantaeth hyrwyddo llenyddiaeth genedlaethol Cymru; Diversions; Theatr Hijinx; Touch Trust; Tŷ Cerdd; Urdd Gobaith Cymru, prif fudiad ieuenctid Cymru; Opera Cenedlaethol Cymru; a Cherddorfa Genedlaethol Gymreig y BBC."),
    url="https://web.archive.org/web/20090216112313/http://wmc.org.uk/index.cfm?UUID=D1A492FF-65B8-F208-5711DE6C8A2D1DAA", lang="en")

# ---------- Last fetched pages: Canu Urien, Heronbridge ----------
CITES["g38-codecs-canuurien"] = dict(short=("CODECS", "CODECS"), t="Canu Urien",
    by=("CODECS: Online Database and e-Resources for Celtic Studies, A. G. van Hamel Foundation", "CODECS: Online Database and e-Resources for Celtic Studies, Sefydliad A. G. van Hamel"),
    note=("‘A collection of englynion mourning the death of Urien, ruler of Rheged, which is attested in the Red Book of Hergest’; 59 englynion, in some eight to ten poems, which after Jenny Rowland (1990) include Pen Urien, beginning ‘Penn a borthaf ar [uyn] tu’, Celain Urien, Marwnad Rhun and Aelwyd Rheged; edited by Ifor Williams in Canu Llywarch Hen (1935).",
          "‘Casgliad o englynion yn galaru am farw Urien, rheolwr Rheged, a gedwir yn Llyfr Coch Hergest’; 59 englyn, mewn rhyw wyth i ddeg o gerddi, sydd, yn ôl Jenny Rowland (1990), yn cynnwys Pen Urien, yn dechrau ‘Penn a borthaf ar [uyn] tu’, Celain Urien, Marwnad Rhun ac Aelwyd Rheged; golygwyd gan Ifor Williams yn Canu Llywarch Hen (1935)."),
    url="https://codecs.vanhamel.nl/Canu_Urien", lang="en")
CITES["g38-echard-rheged"] = dict(short=("Diffaith Aelwyd Rheged", "Diffaith Aelwyd Rheged"), t="Diffaith Aelwyd Rheged (The Ruin of the Hall of Rheged), Welsh text and translation",
    by=("Siân Echard, University of British Columbia, after Ifor Williams, Canu Llywarch Hen (1935)", "Siân Echard, Prifysgol British Columbia, ar sail Ifor Williams, Canu Llywarch Hen (1935)"),
    note=("One of the englynion of Canu Urien, which ‘memorialize his death’, using the desolate hall of the war-leader as elegy: ‘Yr aelwyt honn, neus clad kywen. / Nys eidigauei anghen / Ym myw Owein ac Vryen’, ‘This hearth, a hen roots in it. / It did not suffer need / In the lifetime of Owein and Urien’; ‘Gordyfnassei Reget rodi’, ‘Rheged was accustomed to giving’.",
          "Un o englynion Canu Urien, sy’n coffáu ei farw, gan ddefnyddio neuadd anghyfannedd y rhyfelwr yn farwnad: ‘Yr aelwyt honn, neus clad kywen. / Nys eidigauei anghen / Ym myw Owein ac Vryen’; ‘Gordyfnassei Reget rodi’."),
    url="https://faculty.arts.ubc.ca/sechard/492llyw2.htm", lang="cy")
CITES["g38-tolley-chester"] = dict(short=("Tolley, JCAS 2017", "Tolley, JCAS 2017"), t="Æthelfrith and the Battle of Chester (abstract)",
    by=("Clive Tolley, Chester Archaeological Society Journal 86 (2017), pp. 51–95; UTU Research Portal", "Clive Tolley, Chester Archaeological Society Journal 86 (2017), tt. 51–95; UTU Research Portal"),
    note=("Bede tells of Æthelfrith’s victorious foray to Chester; the battle ‘is unusual for the period in the detail with which it is described, and unique in having left us archaeological remains in the form of a “battle cemetery” at Heronbridge, just to the south of Chester’.",
          "Mae Beda’n adrodd am gyrch buddugol Æthelfrith i Gaer; mae’r frwydr yn anarferol yn ei chyfnod am y manylder a geir amdani, ac yn unigryw am iddi adael olion archaeolegol, ‘mynwent brwydr’ yn Heronbridge, ychydig i’r de o Gaer."),
    url="https://research.utu.fi/converis/portal/detail/Publication/20691196", lang="en")
