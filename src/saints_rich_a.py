"""More for the saints' region pages still under a three-minute read (Ifan, 18 November 2026). See src/saints_rich.py."""
CITES = {}
ADD = {}

_LLOYD1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_LLOYD2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LLOYD_BY = ("J. E. Lloyd, Longmans, Green and Co., 1911", "J. E. Lloyd, Longmans, Green and Co., 1911")

CITES["s3-lloyd1-brycheiniog"] = dict(
    short=("Lloyd, History of Wales I", "Lloyd, History of Wales I"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, ch. VIII, pp. 270–273",
    by=_LLOYD_BY,
    note=("Brychan, Irish on his father’s side, founded Brycheiniog and the later kings traced their line to him through "
          "his son Rhain Dremrudd; the earliest account of his family is the tract De Situ Brecheniauc, written about 1200 "
          "from an older source; Talgarth was the chief royal seat, where Brychan was said to have held court; Cynog was "
          "buried at Merthyr Cynog, a century after Gerald the best-endowed church in the deanery of Brecon; Cynidr held "
          "Y Clas ar Wy (Glasbury), where Ffynnon Gynidr is still found; Llangors, which kept the memory of Paulinus, was a clas held by "
          "the bishops of Llandaff; the White Bard names Dewi’s churches of Garth Bryngi, Trallwng Cynfyn, Llanfaes and Llywel; Gerald "
          "lived at Llanddew as Archdeacon of Brecon and praised its vales, rivers and pastures.",
          "Roedd Brychan yn Wyddel o ochr ei dad, sefydlodd Frycheiniog, ac olrheiniodd y brenhinoedd diweddarach eu llinach "
          "iddo trwy ei fab Rhain Dremrudd; yr hanes cynharaf am ei deulu yw De Situ Brecheniauc, a ysgrifennwyd tua 1200 "
          "o ffynhonnell hŷn; Talgarth oedd y prif lys, lle dywedid i Frychan gadw ei lys; claddwyd Cynog ym Merthyr Cynog, "
          "ganrif wedi Gerallt yr eglwys gyfoethocaf yn neoniaeth Aberhonddu; Cynidr oedd biau’r Clas ar Wy, lle mae "
          "Ffynnon Gynidr o hyd; clas oedd Llan-gors, yn eiddo i esgobion Llandaf; mae’r Gwynfardd yn enwi eglwysi Dewi yng "
          "Ngarth Bryngi, Trallwng Cynfyn, Llan-faes a Llywel; bu Gerallt yn byw yn Llan-ddew yn Archddiacon Aberhonddu a "
          "chanmolodd ei dyffrynnoedd, ei hafonydd a’i phorfeydd."),
    url=_LLOYD1, lang="en")

CITES["s3-lloyd1-crosses"] = dict(
    short=("Lloyd, History of Wales I", "Lloyd, History of Wales I"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, ch. VII, pp. 222–223",
    by=_LLOYD_BY,
    note=("Over thirty carved stones have been found in Glamorgan, twelve of the crosses at Margam and Llantwit Major; "
          "Lloyd translates the Latin of a stone at Llantwit Major: ‘In the name of the Supreme God begins the cross of the "
          "Saviour which Abbot Samson prepared for his soul and for the soul of King Ithel and Arthfael and Tecan.’",
          "Cafwyd dros ddeg ar hugain o feini cerfiedig ym Morgannwg, deuddeg o’r croesau ym Margam a Llanilltud Fawr; mae "
          "Lloyd yn cyfieithu Lladin maen yn Llanilltud: ‘Yn enw’r Duw Goruchaf y dechreua croes y Gwaredwr a baratôdd yr "
          "Abad Samson er lles ei enaid ac enaid y Brenin Ithel ac Arthfael a Thecan.’"),
    url=_LLOYD1, lang="en")

CITES["s3-lloyd2-sulien"] = dict(
    short=("Lloyd, History of Wales II", "Lloyd, History of Wales II"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, note to ch. XII, pp. 459–460",
    by=_LLOYD_BY,
    note=("Sulien, a native of Llanbadarn Fawr, was driven by winds to Scotland on his way to Ireland, studied there five "
          "years and in Ireland some thirteen more, then taught in Ceredigion; his sons were Rhygyfarch, Arthen, Daniel and "
          "Ieuan; he was twice Bishop of St Davids and died on 1 January 1091 aged eighty. Ieuan wrote a Latin poem on his "
          "father’s life on the fly-leaves of Augustine’s De Trinitate, now Corpus Christi College, Cambridge, MS 199; a "
          "Psalter of the same school, illuminated by Ieuan with verses by Rhygyfarch, is at Trinity College, Dublin. "
          "Rhygyfarch died in 1099 aged forty-two.",
          "Gyrrwyd Sulien, brodor o Lanbadarn Fawr, gan y gwynt i’r Alban ar ei ffordd i Iwerddon; bu’n astudio yno bum "
          "mlynedd ac yn Iwerddon tua thair blynedd ar ddeg, ac yna’n dysgu yng Ngheredigion; ei feibion oedd Rhygyfarch, "
          "Arthen, Daniel ac Ieuan; bu’n Esgob Tyddewi ddwywaith a bu farw ar 1 Ionawr 1091 yn wyth deg oed. Ysgrifennodd "
          "Ieuan gerdd Ladin am fywyd ei dad ar ddalennau rhydd De Trinitate Awstin, sydd bellach yn Llsgr. 199 Coleg Corpus "
          "Christi, Caergrawnt; mae Sallwyr o’r un ysgol, a addurnwyd gan Ieuan gyda phenillion gan Rygyfarch, yng Ngholeg y "
          "Drindod, Dulyn. Bu farw Rhygyfarch yn 1099 yn ddeugain a dwy."),
    url=_LLOYD2 + "#from=250000", lang="en")

CITES["s3-lloyd2-dedications"] = dict(
    short=("Lloyd, History of Wales II", "Lloyd, History of Wales II"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, ch. XII, pp. 458–459 and notes",
    by=_LLOYD_BY,
    note=("Under the Normans many old Welsh dedications gave way to new saints: at Rockfield Cynfal made way for St Kenelm, "
          "and at Foy, the lann tiuoi of the Book of Llandaff, Tyfoe became St Faith.",
          "Dan y Normaniaid ildiodd llawer o hen gysegriadau Cymreig i seintiau newydd: yn Rockfield daeth Kenelm yn lle "
          "Cynfal, ac yn Foy, lann tiuoi Llyfr Llandaf, daeth Ffydd yn lle Tyfoe."),
    url=_LLOYD2 + "#from=250000", lang="en")

CITES["s3-lloyd2-talley"] = dict(
    short=("Lloyd, History of Wales II", "Lloyd, History of Wales II"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, ch. XV, pp. 603–604",
    by=_LLOYD_BY,
    note=("Rhys ap Gruffudd brought the Premonstratensian canons into his lands and founded their house at Talyllychau "
          "(Talley), near his royal seat of Dinefwr; its brothers were Welshmen, and in 1215 its abbot Iorwerth was chosen "
          "for the see of St Davids.",
          "Daeth Rhys ap Gruffudd â’r canoniaid Premonstratensaidd i’w diroedd a sefydlu eu tŷ yn Nhalyllychau, ger ei lys "
          "yn Ninefwr; Cymry oedd y brodyr, ac yn 1215 dewiswyd yr abad Iorwerth i esgobaeth Tyddewi."),
    url=_LLOYD2 + "#from=500000", lang="en")

CITES["s3-gerald-ceredigion"] = dict(
    short=("Gerald, Itinerary II.4", "Gerallt, Hanes y Daith II.4"),
    t="The Itinerary through Wales, book II, ch. 4: Stratflur, Landewi Brevi and Lhanpadarn Vawr (Everyman, pp. 109–112)",
    by=("Gerald of Wales, trans. Sir Richard Colt Hoare, Everyman’s Library, J. M. Dent", "Gerallt Gymro, cyf. Syr Richard Colt Hoare, Everyman’s Library, J. M. Dent"),
    note=("In 1188 the archbishop and Gerald preached at Lampeter with the Cistercian abbots John of Whitland and Seisyll of "
          "Strata Florida, spent the night at Strata Florida, passed through Llanddewi Brefi, ‘situated on the summit of "
          "that hill which had formerly risen up under his feet whilst preaching’ at the synod of all the bishops, abbots "
          "and clergy of Wales, where David was raised to the archbishopric, and rested at Llanbadarn Fawr, which ‘formerly "
          "was a cathedral’.",
          "Yn 1188 pregethodd yr archesgob a Gerallt yn Llanbedr Pont Steffan gyda’r abadau Sistersaidd Ioan o’r Hendy-gwyn "
          "a Seisyll o Ystrad Fflur, treulio’r nos yn Ystrad Fflur, mynd trwy Landdewi Brefi, ‘ar ben y bryn a gododd dan ei "
          "draed wrth bregethu’ yn y synod o holl esgobion, abadau a chlerigwyr Cymru, lle codwyd Dewi’n archesgob, a gorffwys "
          "yn Llanbadarn Fawr, a fu ‘gynt yn eglwys gadeiriol’."),
    url="https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt", lang="en")

CITES["s3-coflein-llanbadarn"] = dict(
    short=("Coflein, St Padarn’s Church", "Coflein, Eglwys Sant Padarn"),
    t="St Padarn’s Church, Llanbadarn Fawr (NPRN 271)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales", "Comisiwn Brenhinol Henebion Cymru"),
    note=("A fine, large thirteenth-century church with transepts and a central tower, extended around 1475; two medieval "
          "crosses are kept inside it.",
          "Eglwys fawr, gain o’r drydedd ganrif ar ddeg gyda thransept a thŵr canol, a estynnwyd tua 1475; cedwir dwy groes "
          "ganoloesol ynddi."),
    url="https://coflein.gov.uk/en/site/271", lang="en")

CITES["s3-llandeilo-gospels"] = dict(
    short=("The Llandeilo Fawr Gospels", "Efengylau Llandeilo Fawr"),
    t="The Llandeilo Fawr Gospels",
    by=("St Teilo’s Church, Llandeilo", "Eglwys Sant Teilo, Llandeilo"),
    note=("An eighth-century gospel book, dated by Peter Lord to about 730, held for perhaps two hundred years from the early "
          "ninth century by Teilo’s community at Llandeilo Fawr; it was given to the church by Gelli, who bought it for the "
          "price of a good horse, a gift recorded in the book by a Llandeilo scribe in the mid ninth century; it has been "
          "at Lichfield since the late tenth century; a digital copy was made with the British Library in a project launched "
          "at Llandeilo on St Teilo’s Day, 9 February 2004.",
          "Llyfr efengylau o’r wythfed ganrif, a ddyddiwyd gan Peter Lord i tua 730, a fu am ryw ddau can mlynedd o ddechrau’r "
          "nawfed ganrif yn eiddo i gymuned Teilo yn Llandeilo Fawr; fe’i rhoddwyd i’r eglwys gan Gelli, a’i prynodd am bris "
          "ceffyl da, rhodd a gofnodwyd yn y llyfr gan ysgrifydd o Landeilo ganol y nawfed ganrif; bu yn Lichfield ers diwedd "
          "y ddegfed ganrif; gwnaed copi digidol gyda’r Llyfrgell Brydeinig mewn prosiect a lansiwyd yn Llandeilo ar Ddydd "
          "Gŵyl Teilo, 9 Chwefror 2004."),
    url="https://www.llandeilofawr.org.uk/gospels.htm", lang="en")

CITES["s3-llandeilo-ca"] = dict(
    short=("Llandeilo Conservation Area Appraisal", "Arfarniad Ardal Gadwraeth Llandeilo"),
    t="Llandeilo Conservation Area Appraisal",
    by=("Carmarthenshire County Council", "Cyngor Sir Gâr"),
    note=("Teilo set up a small monastic settlement on the site of the present church; St Teilo’s Fair, first authorised by "
          "Edward I in 1290, was held every year in the churchyard until the middle of the twentieth century.",
          "Sefydlodd Teilo gymuned fynachaidd fechan ar safle’r eglwys bresennol; cynhaliwyd Ffair Teilo, a ganiatawyd gyntaf "
          "gan Edward I yn 1290, bob blwyddyn yn y fynwent hyd ganol yr ugeinfed ganrif."),
    url="https://www.carmarthenshire.gov.wales/media/1229141/llandeilo-ca-appraisal.pdf", lang="en")

CITES["s3-llandav-text"] = dict(
    short=("Evans, The Text of the Book of Llan Dâv", "Evans, The Text of the Book of Llan Dâv"),
    t="The Text of the Book of Llan Dâv, preface, pp. xv–xx",
    by=("J. Gwenogvryn Evans and John Rhys, Oxford, 1893", "J. Gwenogvryn Evans a John Rhys, Rhydychen, 1893"),
    note=("The antiquary Robert Vaughan wrote that the book ‘contayneth many ancient charters and donations of lands "
          "bestowed upon the see’, their bounds written ‘in the ancient British tongue’; Bishop Urban gathered old charters "
          "to make his case; Gwenogvryn Evans dates the main hand to about 1150.",
          "Ysgrifennodd yr hynafiaethydd Robert Vaughan fod y llyfr yn cynnwys llawer o hen siarteri a rhoddion tir i’r "
          "esgobaeth, a’u terfynau ‘in the ancient British tongue’; casglodd yr Esgob Urban hen siarteri i ddadlau ei achos; "
          "mae Gwenogvryn Evans yn dyddio’r brif law i tua 1150."),
    url="https://archive.org/stream/cu31924028051559/cu31924028051559_djvu.txt", lang="en")

CITES["s3-wcd-hywel"] = dict(
    short=("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary"),
    t="A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, s.v. Hywel ap Rhys (p. 424)",
    by=("Peter C. Bartrum, National Library of Wales, 1993", "Peter C. Bartrum, Llyfrgell Genedlaethol Cymru, 1993"),
    note=("Hywel ap Rhys, king of Glywysing, named by Asser and in charters of the Book of Llandaff, died about 886; a cross "
          "at Llanilltud carries the epitaph set up by Houelt for the soul of his father Res.",
          "Bu farw Hywel ap Rhys, brenin Glywysing, a enwir gan Asser ac yn siarteri Llyfr Llandaf, tua 886; ar groes yn "
          "Llanilltud mae’r arysgrif a osododd Houelt er lles enaid ei dad Res."),
    url="https://archive.org/download/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000/A%20Welsh%20Classical%20Dictionary%3B%20People%20in%20History%20and%20Legend%20up%20to%20about%20A.D.%201000_djvu.txt",
    lang="en")

CITES["s3-vale-illtud"] = dict(
    short=("Vale of Glamorgan, Explore Saint Illtud’s Church", "Bro Morgannwg, Archwilio Eglwys Sant Illtud"),
    t="Explore Saint Illtud’s Church (Heritage Coast activity sheet)",
    by=("Vale of Glamorgan Council", "Cyngor Bro Morgannwg"),
    note=("The Galilee Chapel at the west end of St Illtud’s Church holds five ancient stones, among them the Houelt Cross, "
          "the Samson Cross and the Samson Pillar, some of the finest crosses in Wales, around 1,100 to 1,200 years old.",
          "Yng Nghapel y Galilea ym mhen gorllewinol Eglwys Sant Illtud mae pum maen hynafol, yn eu plith Croes Houelt, Croes "
          "Samson a Philer Samson, rhai o groesau gorau Cymru, tua 1,100 i 1,200 oed."),
    url="https://www.valeofglamorgan.gov.uk/Documents/Enjoying/Heritage-Coast/Activity-Sheet-St-Illtuds.pdf", lang="en")


ADD["brycheiniog"] = dict(
    en=[
        "## The mother churches of Brycheiniog",
        "The chief saint of the kingdom was Cynog, and Merthyr Cynog, where he was buried, stayed a great church: a century after Gerald it was the best endowed in the deanery of Brecon. Cynidr, Brychan’s grandson, had his clas on the Wye, Y Clas ar Wy, which the English called Glasbury, and Ffynnon Gynidr, his well, is still found in the parish. Llangors on the shore of Llyn Syfaddan was a clas too, one of the few churches to keep the memory of Paulinus, and it was held by the bishops of Llandaff, who came to stay on its reedy banks.[[cite:s3-lloyd1-brycheiniog]]",
        "Dewi had his churches here as well. The White Bard, a poet of Brycheiniog, named them with pride: Garth Bryngi, Dewi’s honourable hill, Trallwng Cynfyn above the meadows, lofty Llanfaes, and Llywel, whose churchmen no host would disturb.[[cite:s3-lloyd1-brycheiniog]]",
        "## Brychan’s line and Gerald’s Brecon",
        "The oldest account of Brychan’s family is a short Latin work, De Situ Brecheniauc, written about 1200 and copied from an older book. It tells that his father came from Ireland. The kings of Brycheiniog traced their line back to him through his son Rhain Dremrudd, the Red-eyed, and their chief court was at Talgarth, where Brychan himself was said to have held his court.[[cite:s3-lloyd1-brycheiniog]]",
        "Gerald of Wales lived at Llanddew as Archdeacon of Brecon. He would let no land rival his own Dyfed, yet he praised Brycheiniog warmly for its sheltered valleys, its rivers full of fish and its rich pastures.[[cite:s3-lloyd1-brycheiniog]]",
    ],
    cy=[
        "## Mam-eglwysi Brycheiniog",
        "Prif sant y deyrnas oedd Cynog, a pharhaodd Merthyr Cynog, lle’i claddwyd, yn eglwys fawr: ganrif ar ôl Gerallt hi oedd yr eglwys gyfoethocaf yn neoniaeth Aberhonddu. Roedd clas Cynidr, ŵyr Brychan, ar lan Gwy, Y Clas ar Wy, a alwai’r Saeson yn Glasbury, ac mae Ffynnon Gynidr i’w gweld yn y plwyf o hyd. Clas hefyd oedd Llan-gors ar lan Llyn Syfaddan, un o’r ychydig eglwysi a gadwodd gof am Beulin, ac roedd yn eiddo i esgobion Llandaf, a fyddai’n dod i aros ar ei glannau brwynog.[[cite:s3-lloyd1-brycheiniog]]",
        "Roedd gan Ddewi ei eglwysi yma hefyd. Enwodd y Gwynfardd, bardd o Frycheiniog, hwy’n falch: Garth Bryngi, bryn anrhydeddus Dewi, Trallwng Cynfyn uwch y dolydd, Llan-faes uchel, a Llywel, na fyddai unrhyw lu yn tarfu ar ei gwŷr eglwysig.[[cite:s3-lloyd1-brycheiniog]]",
        "## Llinach Brychan ac Aberhonddu Gerallt",
        "Yr hanes hynaf am deulu Brychan yw gwaith Lladin byr, De Situ Brecheniauc, a ysgrifennwyd tua 1200 ac a gopïwyd o lyfr hŷn. Mae’n dweud mai o Iwerddon y daeth ei dad. Olrheiniodd brenhinoedd Brycheiniog eu llinach yn ôl ato trwy ei fab Rhain Dremrudd, a’u prif lys oedd Talgarth, lle dywedid i Frychan ei hun gadw ei lys.[[cite:s3-lloyd1-brycheiniog]]",
        "Bu Gerallt Gymro yn byw yn Llan-ddew yn Archddiacon Aberhonddu. Ni adawai i unrhyw wlad gystadlu â’i Ddyfed ei hun, ac eto canmolodd Frycheiniog yn gynnes am ei dyffrynnoedd cysgodol, ei hafonydd llawn pysgod a’i phorfeydd breision.[[cite:s3-lloyd1-brycheiniog]]",
    ])

ADD["ceredigion"] = dict(
    en=[
        "## The school of Sulien",
        "Llanbadarn’s learning came above all from Sulien, a native of the place. As a young man he sailed for Ireland, but the winds drove him to Scotland, where he studied for five years, and then he spent some thirteen more in Ireland before coming home to teach in Ceredigion. His four sons, Rhygyfarch, Arthen, Daniel and Ieuan, were his special care. He was twice Bishop of St Davids and died on 1 January 1091, aged eighty.[[cite:s3-lloyd2-sulien]]",
        "Two books from his school still survive. Ieuan wrote a Latin poem on his father’s life in a copy of Saint Augustine’s De Trinitate, now at Corpus Christi College, Cambridge. A Psalter at Trinity College, Dublin, was decorated by Ieuan and carries verses by Rhygyfarch.[[cite:s3-lloyd2-sulien]]",
        "## Gerald’s road through Ceredigion",
        "In 1188 Gerald of Wales crossed Ceredigion with the Archbishop of Canterbury. At Lampeter they preached with two Cistercian abbots, one of them Seisyll of Strata Florida, and spent the night at his abbey. Next they came to Llanddewi Brefi, which Gerald says stands ‘on the summit of that hill which had formerly risen up under his feet whilst preaching’, at the great synod of all the bishops, abbots and clergy of Wales, where Dewi was raised to archbishop. They rested at Llanbadarn Fawr, which, Gerald notes, ‘formerly was a cathedral’.[[cite:s3-gerald-ceredigion]]",
        "The church that stands there today is a large thirteenth-century building with a central tower, and two medieval crosses are kept inside it.[[cite:s3-coflein-llanbadarn]]",
    ],
    cy=[
        "## Ysgol Sulien",
        "O Sulien, brodor o’r lle, y daeth dysg Llanbadarn yn anad neb. Yn ŵr ifanc hwyliodd am Iwerddon, ond gyrrodd y gwynt ef i’r Alban, lle bu’n astudio am bum mlynedd, ac yna treuliodd ryw dair blynedd ar ddeg yn Iwerddon cyn dod adref i ddysgu yng Ngheredigion. Ei bedwar mab, Rhygyfarch, Arthen, Daniel ac Ieuan, oedd ei ofal pennaf. Bu’n Esgob Tyddewi ddwywaith a bu farw ar 1 Ionawr 1091, yn wyth deg oed.[[cite:s3-lloyd2-sulien]]",
        "Mae dau lyfr o’i ysgol wedi goroesi. Ysgrifennodd Ieuan gerdd Ladin am fywyd ei dad mewn copi o De Trinitate Awstin Sant, sydd bellach yng Ngholeg Corpus Christi, Caergrawnt. Addurnwyd Sallwyr yng Ngholeg y Drindod, Dulyn, gan Ieuan, ac ynddo mae penillion gan Rygyfarch.[[cite:s3-lloyd2-sulien]]",
        "## Taith Gerallt trwy Geredigion",
        "Yn 1188 croesodd Gerallt Gymro Geredigion gydag Archesgob Caergaint. Yn Llanbedr Pont Steffan buont yn pregethu gyda dau abad Sistersaidd, un ohonynt Seisyll o Ystrad Fflur, a threulio’r nos yn ei abaty. Wedyn daethant i Landdewi Brefi, sydd, medd Gerallt, ‘ar ben y bryn a gododd dan ei draed wrth bregethu’, yn y synod fawr o holl esgobion, abadau a chlerigwyr Cymru, lle codwyd Dewi’n archesgob. Buont yn gorffwys yn Llanbadarn Fawr, a fu, medd Gerallt, ‘gynt yn eglwys gadeiriol’.[[cite:s3-gerald-ceredigion]]",
        "Mae’r eglwys sydd yno heddiw yn adeilad mawr o’r drydedd ganrif ar ddeg gyda thŵr canol, a chedwir dwy groes ganoloesol ynddi.[[cite:s3-coflein-llanbadarn]]",
    ])

ADD["ystrad-tywi"] = dict(
    en=[
        "## A gospel book bought for a horse",
        "The Gospels of Saint Teilo are an eighth-century book, dated by the art historian Peter Lord to about 730. A Welshman called Gelli bought it for the price of a good horse and gave it to Teilo’s church, and in the ninth century a Llandeilo scribe wrote the gift into the book itself. It stayed at Llandeilo Fawr for perhaps two hundred years and has been at Lichfield since the late tenth century. On Saint Teilo’s Day 2004 a project was launched at Llandeilo to make a digital copy that visitors can turn page by page.[[cite:s3-llandeilo-gospels]]",
        "## Fair and abbey",
        "Teilo’s churchyard was the heart of the town. Saint Teilo’s Fair, first granted in 1290, was held there every year until the middle of the twentieth century.[[cite:s3-llandeilo-ca]]",
        "Near his court at Dinefwr, the Lord Rhys founded a house of canons at Talyllychau, Talley. Its brothers were Welshmen, and in 1215 its abbot, Iorwerth, was chosen Bishop of St Davids.[[cite:s3-lloyd2-talley]]",
    ],
    cy=[
        "## Llyfr efengylau a brynwyd am geffyl",
        "Llyfr o’r wythfed ganrif yw Efengylau Teilo, a ddyddiwyd gan yr hanesydd celf Peter Lord i tua 730. Prynodd Cymro o’r enw Gelli ef am bris ceffyl da a’i roi i eglwys Teilo, ac yn y nawfed ganrif ysgrifennodd ysgrifydd o Landeilo hanes y rhodd yn y llyfr ei hun. Arhosodd yn Llandeilo Fawr am ryw ddau can mlynedd, a bu yn Lichfield ers diwedd y ddegfed ganrif. Ar Ddydd Gŵyl Teilo 2004 lansiwyd prosiect yn Llandeilo i greu copi digidol y gall ymwelwyr droi ei dudalennau.[[cite:s3-llandeilo-gospels]]",
        "## Ffair ac abaty",
        "Mynwent Teilo oedd calon y dref. Cynhaliwyd Ffair Teilo, a ganiatawyd gyntaf yn 1290, yno bob blwyddyn hyd ganol yr ugeinfed ganrif.[[cite:s3-llandeilo-ca]]",
        "Ger ei lys yn Ninefwr, sefydlodd yr Arglwydd Rhys dŷ canoniaid yn Nhalyllychau. Cymry oedd y brodyr, ac yn 1215 dewiswyd eu habad, Iorwerth, yn Esgob Tyddewi.[[cite:s3-lloyd2-talley]]",
    ])

ADD["gwent"] = dict(
    en=[
        "## The charters of the Book of Llandaff",
        "Much of what we know of the early churches of Gwent and Ergyng comes from the Book of Llandaff. The antiquary Robert Vaughan wrote that it held ‘many ancient charters and donations of lands bestowed upon the see’, their bounds written in Welsh. Bishop Urban gathered the old charters, and the book was written out in a fine hand about 1150.[[cite:s3-llandav-text]]",
        "Its names still guide us to the old saints. Rockfield near Monmouth was Cynfal’s church, and Foy on the Wye, the book’s lann tiuoi, was the church of Tyfoe.[[cite:s3-lloyd2-dedications]]",
    ],
    cy=[
        "## Siarteri Llyfr Llandaf",
        "O Lyfr Llandaf y daw llawer o’r hyn a wyddom am eglwysi cynnar Gwent ac Erging. Ysgrifennodd yr hynafiaethydd Robert Vaughan ei fod yn cynnwys llawer o hen siarteri a rhoddion tir i’r esgobaeth, a’u terfynau wedi’u hysgrifennu yn Gymraeg. Casglodd yr Esgob Urban yr hen siarteri, ac ysgrifennwyd y llyfr mewn llaw gain tua 1150.[[cite:s3-llandav-text]]",
        "Mae ei enwau yn dal i’n harwain at yr hen seintiau. Eglwys Cynfal oedd Rockfield ger Trefynwy, a Foy ar lan Gwy, lann tiuoi y llyfr, oedd eglwys Tyfoe.[[cite:s3-lloyd2-dedications]]",
    ])

ADD["morgannwg"] = dict(
    en=[
        "## The stones of Llanilltud",
        "In the Galilee Chapel at the west end of Saint Illtud’s church stand some of the finest carved crosses in Wales, around 1,100 to 1,200 years old.[[cite:s3-vale-illtud]] One was set up by Houelt, Hywel ap Rhys, king of Glywysing, for the soul of his father.[[cite:s3-wcd-hywel]] The Samson Pillar reads, in Latin: ‘In the name of the Supreme God begins the cross of the Saviour which Abbot Samson prepared for his soul and for the soul of King Ithel and Arthfael and Tecan.’[[cite:s3-lloyd1-crosses,s3-vale-illtud]]",
    ],
    cy=[
        "## Meini Llanilltud",
        "Yng Nghapel y Galilea ym mhen gorllewinol eglwys Sant Illtud saif rhai o’r croesau cerfiedig gorau yng Nghymru, tua 1,100 i 1,200 oed.[[cite:s3-vale-illtud]] Codwyd un gan Houelt, Hywel ap Rhys, brenin Glywysing, er lles enaid ei dad.[[cite:s3-wcd-hywel]] Mae Piler Samson yn dweud, mewn Lladin: ‘Yn enw’r Duw Goruchaf y dechreua croes y Gwaredwr a baratôdd yr Abad Samson er lles ei enaid ac enaid y Brenin Ithel ac Arthfael a Thecan.’[[cite:s3-lloyd1-crosses,s3-vale-illtud]]",
    ])
