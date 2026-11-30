# Among the first churches in the world: the books that tell of the British church (story-first-church.html,
# /en/long-reads/first-church, /cy/erthyglau/yr-eglwys-gyntaf: CY_NAMES in src/routes.py).
# Ifan asked, 19 November 2026: "Where is it mentioned (books etc) that The Cymry/British/Britons church was one of
# the first?", then "Yes write it. What books will be added?" The story itself is told in the 16-minute long read
# story-christianity (src/christianity.py), so this page follows the WITNESSES, book by book, and where to read them.
#
# Checked 20 November 2026 against the Latin and Greek in Haddan and Stubbs, Councils and Ecclesiastical Documents,
# vol. I (1869), pp. 3-14 (scan councilsandeccl03unkngoog, read through the PC): Origen, Hom. IV in Ezech. (c. 239) and
# Hom. VI in Luc.; Eusebius, Dem. Evang. III.5 (c. 315); Hilary, De Synodis, address (358) and Tract. in Ps. 14;
# Jerome, Ep. 46 (old no. 44) and Ep. 58 (old 49, "de Hierosolymis et de Britannia aequaliter patet aula caelestis");
# Chrysostom, Serm. de utilitate lectionis Scripturae; Theodoret, Graec. Affect. Curatio IX (c. 423).
# In Giles, Historical Documents (1847, in the site library): Tertullian, Adv. Iud. 7 (L); Arles 314 (LXVIII);
# Athanasius, Apol. c. Ar. (LXXIV, "Britains" among the 300+ at Serdica); Sulpicius Severus II.41 (XCVI, Ariminum 359,
# "laudique attribuo episcopis, tam pauperes fuisse"); Historia Brittonum (Lucius, "Lever-maur", AD 164); Bede I.4.
# Book of Llandaf (library liber-landavensis, ch. 2): Lucius, 156, Elfan and Medwy.
# Constance 1417 (Thomas Polton) and Basel 1434: as on story-joseph; Loomis, American Historical Review 44 (1939).
# NOT used: the Council of Pisa (1409) precedence claim could not be confirmed in any source read, so it is left out.
#
# Library check for "Celt" (20 Nov 2026, every scan's text searched through the PC, _research/church/summary.json):
#   Added as scans (SCANS in src/library.py): Ussher 1639 (0 hits), Parker 1572 (hits are only "Celtria"/
#   "Celtrensis" = Chester), Spelman 1639 (no real hits), Fuller (Nichols ed. 1868, vol. I: 0), Evans, Drych 1716 (0).
#   Left out because they call the Britons or their church Celtic (Ifan's rule, library-no-celts): R. W. Morgan,
#   St Paul in Britain ("this great Celtic Church"); Burgess, Tracts 1815 ("the Celtick nations, of which Britain was
#   one"); Rice Rees, Welsh Saints 1836 ("the Celtic nations"); Stillingfleet 1685 (the first people here "the Celtae").
#   They are named on this page as sources, with links to their scans, but are not in the library.
# House rules (EDITORIAL.md): Britons and the Cymry, never "Celts"; traditions told as "Welsh tradition holds", one
# line allowed that others differ; "AD" only before 1000; "I" voice.

from firstchurch_en import P as _EN
from firstchurch_cy import P as _CY
from refs import P as _P, B as _B

_C = "https://creativecommons.org/"
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_CC0 = ("CC0", _C + "publicdomain/zero/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "tertullian": _f("Tertullian.jpg", "André Thevet, Les vrais pourtraits et vies des hommes illustres (1584)", _PD,
                     "Tertullian of Carthage, who wrote about the year 200 that places of the Britons beyond Rome’s reach were subject to Christ",
                     "Tertullian o Carthago, a ysgrifennodd tua’r flwyddyn 200 fod lleoedd y Brythoniaid y tu hwnt i gyrraedd Rhufain yn ddarostyngedig i Grist", 1181, 1424),
    "origen": _f("Origen.jpg", "André Thevet, Les vrais pourtraits et vies des hommes illustres (1584)", _PD,
                 "Origen of Alexandria, who asked when the land of Britain had ever agreed in the worship of one God before Christ came",
                 "Origen o Alecsandria, a ofynnodd pryd y cytunodd gwlad Prydain erioed i addoli un Duw cyn dyfod Crist", 1452, 1723),
    "caerleon": _f("Caerleon Amphitheatre (3536172266).jpg", "Alun Salt", _SA2,
                   "The amphitheatre at Caerleon, the City of the Legions, where Julius and Aaron died for the faith",
                   "Yr amffitheatr yng Nghaerllion, Dinas y Llengoedd, lle bu farw Iŵl ac Aaron dros y ffydd", 2848, 2136),
    "jerome": _f("Albrecht Dürer, Saint Jerome in His Study, 1514, NGA 6642.jpg", "Albrecht Dürer, 1514; National Gallery of Art, Washington", _CC0,
                 "Jerome in his study, by Albrecht Dürer: Jerome wrote that heaven is as open from Britain as from Jerusalem",
                 "Jerôm yn ei stydi, gan Albrecht Dürer: ysgrifennodd Jerôm fod y nef mor agored o Brydain ag o Jerwsalem", 3062, 4000),
    "bede": _f("Nuremberg chronicles - Bede (CLVIIIv).jpg", "The Nuremberg Chronicle (1493)", _PD,
               "Bede, who told how Lucius, king of the Britons, asked Rome to make him a Christian, from the Nuremberg Chronicle of 1493",
               "Beda, a adroddodd sut y gofynnodd Lleurwg, brenin y Brythoniaid, i Rufain ei wneud yn Gristion, o Gronicl Nuremberg 1493", 1480, 1916),
    "glastonbury": _f("Glastonbury Thorn and Tor.jpg", "Ken Grainger", _SA2,
                      "The Holy Thorn on Wearyall Hill, with Glastonbury Tor beyond: Ynys Wydrin, where Joseph of Arimathea came",
                      "Y Ddraenen Sanctaidd ar Wearyall Hill, a Thor Glastonbury y tu hwnt: Ynys Wydrin, lle daeth Joseff o Arimathea", 640, 480),
    "parker": _f("Archbishop Matthew Parker.jpg", "Unknown painter", _PD,
                 "Archbishop Matthew Parker, who printed On the Antiquity of the British Church in 1572",
                 "Yr Archesgob Matthew Parker, a argraffodd Am Hynafiaeth yr Eglwys Frythonig yn 1572", 931, 1200),
    "ussher": _f("James Ussher by Sir Peter Lely.jpg", "After Sir Peter Lely", _PD,
                 "Archbishop James Ussher, whose Antiquities of the British Churches (1639) gathered every witness",
                 "Yr Archesgob James Ussher, y casglodd ei Hynafiaethau’r Eglwysi Brythonig (1639) bob tyst", 2400, 2871),
    "stillingfleet": _f("Portrait of The Right Reverend Father in God Edward Stillingfleet D.D (4672032).jpg", "Robert White; National Library of Wales", _PD,
                        "Edward Stillingfleet, whose Origines Britannicae (1685) argued that St Paul preached in Britain",
                        "Edward Stillingfleet, y dadleuodd ei Origines Britannicae (1685) i Sant Paul bregethu ym Mhrydain", 1200, 2090),
}
TOP = "Caerleon Amphitheatre (3536172266).jpg"
TOP_CREDIT = ("Alun Salt", "CC BY-SA 2.0", _SA2[1],
              "The amphitheatre at Caerleon, the City of the Legions, where Julius and Aaron died for the faith",
              "Yr amffitheatr yng Nghaerllion, Dinas y Llengoedd, lle bu farw Iŵl ac Aaron dros y ffydd")

STORY = dict(id="first-church", era="roman", art="cross", mins=12, figs=FIGS,
  people=["julius-and-aaron", "gildas", "bran-fendigaid", "lleurwg", "nennius", "theophilus-evans"],
  places=["caerleon"],
  events=["The faith of Christ reaches Britain", "Tertullian: Britons subject to Christ", "British bishops at Arles",
          "Brân Fendigaid brings the faith from Rome", "Joseph of Arimathea comes to Ynys Wydrin", "King Lleurwg sends to Rome"],
  links=[("story-christianity.html", "The first Christians of Britain", "Cristnogion cyntaf Prydain"),
         ("story-first-home.html", "The first home of the faith: south-east Wales", "Cartref cyntaf y ffydd: de-ddwyrain Cymru"),
         ("story-joseph.html", "Joseph of Arimathea comes to Britain", "Joseff o Arimathea yn dod i Brydain"),
         ("story-lucius.html", "King Lleurwg and the letter to Rome", "Y Brenin Lleurwg a’r llythyr at Rufain"),
         ("story-bran.html", "Brân Fendigaid, the Blessed", "Bendigeidfran"),
         ("library-giles-documents-writers-xxx-liv.html", "Read Tertullian’s words in the library", "Darllen geiriau Tertullian yn y llyfrgell"),
         ("library-giles-documents-writers-lix-lxxxiii.html", "Read the bishops at Arles and Athanasius in the library", "Darllen esgobion Arles ac Athanasius yn y llyfrgell"),
         ("library-liber-landavensis-2.html", "Read the Book of Llandaf on Lucius", "Darllen Llyfr Llandaf am Leurwg"),
         ("library.html#scans", "The old books on the library shelf", "Yr hen lyfrau ar silff y llyfrgell")],
  en="Among the first churches in the world: the books that tell of the British church",
  cy="Ymhlith eglwysi cyntaf y byd: y llyfrau sy’n sôn am eglwys y Brythoniaid",
  sumEn="Where is it written that the church of the Britons was one of the first? In Tertullian, Origen and Eusebius, in the acts of Arles, in Gildas, Bede and the Book of Llandaf, in the speeches at Constance and Basel, and in the great books of Ussher and the Welsh scholars. The witnesses, book by book, and where to read them.",
  sumCy="Ble mae’n ysgrifenedig fod eglwys y Brythoniaid yn un o’r rhai cyntaf? Yn Tertullian, Origen ac Eusebius, yng nghofnodion Arles, yn Gildas, Beda a Llyfr Llandaf, yn yr areithiau yn Konstanz a Basel, ac yn llyfrau mawr Ussher ac ysgolheigion Cymru. Y tystion, fesul llyfr, a ble i’w darllen.",
  pEn=_EN, pCy=_CY)

_HS = "https://archive.org/details/councilsandeccl03unkngoog"
_GD = "https://archive.org/details/historicaldocume00gile"

# ---------------------------------------------------------------- reading list
REFS = {
 "first-church": dict(items=[
   (_P, "J. A. Giles (ed.)", "Historical Documents concerning the Ancient Britons", "1847",
    "The old Latin and Greek writers on Britain, Tertullian, Athanasius, Sulpicius and Theodoret among them, the bishops at Arles, Gildas and the History of the Britons. In the library of this site.",
    "Yr hen awduron Lladin a Groeg ar Brydain, gan gynnwys Tertullian, Athanasius, Sulpicius a Theodoret, esgobion Arles, Gildas a Hanes y Brythoniaid. Yn llyfrgell y wefan hon.", _GD),
   (_P, "Arthur West Haddan and William Stubbs (eds)", "Councils and Ecclesiastical Documents relating to Great Britain and Ireland, volume I", "Oxford, 1869",
    "Every early witness to the British church in its own Latin or Greek, with the councils and the church of Wales to 1295.",
    "Pob tyst cynnar i’r eglwys Frythonig yn ei Ladin neu ei Roeg ei hun, gyda’r cynghorau ac eglwys Cymru hyd 1295.", _HS),
   (_P, "Matthew Parker", "De Antiquitate Britannicae Ecclesiae", "London, 1572",
    "On the Antiquity of the British Church, by the archbishop of Canterbury, in Latin.",
    "Am Hynafiaeth yr Eglwys Frythonig, gan archesgob Caergaint, yn Lladin.",
    "https://archive.org/details/bim_early-english-books-1475-1640_de-antiquitate-britannic_parker-matthew-abp_1572"),
   (_P, "James Ussher", "Britannicarum Ecclesiarum Antiquitates", "Dublin, 1639",
    "The Antiquities of the British Churches: every witness from the first preaching to the 600s, in Latin.",
    "Hynafiaethau’r Eglwysi Brythonig: pob tyst o’r pregethu cyntaf hyd y 600au, yn Lladin.",
    "https://archive.org/details/bub_gb_VwEVG8kIXzcC"),
   (_P, "Henry Spelman", "Concilia, Decreta, Leges, Constitutiones in re Ecclesiarum Orbis Britannici, volume I", "London, 1639",
    "The councils of the British churches, beginning with the British church before the English came, in Latin.",
    "Cynghorau’r eglwysi Brythonig, gan ddechrau gyda’r eglwys Frythonig cyn i’r Saeson ddod, yn Lladin.",
    "https://archive.org/details/bim_early-english-books-1475-1640_concilia-decreta-leges_spelman-sir-henry_1639"),
   (_P, "Thomas Fuller", "The Church-History of Britain, volume I", "1655; edited by James Nichols, 1868",
    "Book I tells of the first preaching of the faith among the Britons.",
    "Mae Llyfr I yn sôn am bregethu cyntaf y ffydd ymhlith y Brythoniaid.",
    "https://archive.org/details/churchhistoryofb01fulluoft"),
   (_P, "Edward Stillingfleet", "Origines Britannicae, or the Antiquities of the British Churches", "London, 1685",
    "The bishop who argued that St Paul preached in Britain.",
    "Yr esgob a ddadleuodd i Sant Paul bregethu ym Mhrydain.",
    "https://archive.org/details/originesbritanni00stil"),
   (_P, "Theophilus Evans", "Drych y Prif Oesoedd", "Shrewsbury, 1716",
    "The first edition; its second part tells of the preaching of the gospel in Britain.",
    "Yr argraffiad cyntaf; mae’r ail ran yn sôn am bregethu’r efengyl ym Mhrydain.",
    "https://archive.org/details/bim_eighteenth-century_drych-y-prif-oesoedd-yn-_evans-theophilus_1716"),
   (_P, "Thomas Burgess", "Tracts on the Origin and Independence of the Ancient British Church", "London, 1815",
    "The bishop of St Davids on St Paul and the British church.",
    "Esgob Tyddewi ar Sant Paul a’r eglwys Frythonig.",
    "https://archive.org/details/tractsonorigina00burggoog"),
   (_P, "Rice Rees", "An Essay on the Welsh Saints", "London, 1836",
    "The saints of Wales and the churches they founded.",
    "Seintiau Cymru a’r eglwysi a sefydlwyd ganddynt.",
    "https://archive.org/details/essayonwelshsain00reesrich"),
   (_P, "Richard Williams Morgan", "St Paul in Britain", "Oxford and London, 1861",
    "The Welsh priest’s gathering of all the witnesses, from Brân to Arles.",
    "Casgliad yr offeiriad o Gymro o’r holl dystion, o Frân hyd Arles.",
    "https://archive.org/details/stpaulinbritain01morggoog"),
 ]),
}


# ---------------------------------------------------------------- new sources beside the claims (added to cites.py)
def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_HSBY = ("in Haddan and Stubbs, Councils and Ecclesiastical Documents, vol. I (1869)", "yn Haddan a Stubbs, Councils and Ecclesiastical Documents, cyf. I (1869)")
CITES = dict([
    _src("fc-origen", "Origen, Homily IV on Ezekiel", "Origen, Homili IV ar Eseciel", "Homilies on Ezekiel, IV; Homilies on Luke, VI",
         "Origen, about 239, " + _HSBY[0], "Origen, tua 239, " + _HSBY[1],
         "“When did the land of Britain, before the coming of Christ, agree in the religion of one God? … Now, because of the churches which hold the ends of the world, the whole earth cries out with gladness to the Lord of Israel.” And on Luke: the power of the Saviour is with those who are cut off from our world in Britain.",
         "“Pryd y cytunodd gwlad Prydain, cyn dyfod Crist, yng nghrefydd un Duw? … Yn awr, oherwydd yr eglwysi sy’n dal terfynau’r byd, mae’r holl ddaear yn llefain mewn llawenydd ar Arglwydd Israel.” Ac ar Luc: mae grym y Gwaredwr gyda’r rhai a dorrwyd ymaith oddi wrth ein byd ni ym Mhrydain.", _HS),
    _src("fc-eusebius", "Eusebius, Proof of the Gospel III.5", "Eusebius, Prawf yr Efengyl III.5", "Demonstratio Evangelica, book III, chapter 5",
         "Eusebius of Caesarea, about 315, " + _HSBY[0], "Eusebius o Gesarea, tua 315, " + _HSBY[1],
         "Some of the disciples went to the very ends of the inhabited world, and others crossed the Ocean to the islands called British.",
         "Aeth rhai o’r disgyblion i eithafoedd y byd, a chroesodd eraill yr Eigion i’r ynysoedd a elwir yn Brydeinig.", _HS),
    _src("fc-arles", "Council of Arles, 314", "Cyngor Arles, 314", "The names of the bishops who came from Britain to the synod of Arles",
         "Acts of the Council of Arles, 314, in Giles, Historical Documents (1847), no. LXVIII", "Cofnodion Cyngor Arles, 314, yn Giles, Historical Documents (1847), rhif LXVIII",
         "Eborius, bishop of the city of York; Restitutus, bishop of the city of London; Adelfius, bishop of a third city (the copies read “Colonia Londinensium”, read by scholars as Caerleon or Lincoln); with Sacerdos the priest and Arminius the deacon.",
         "Eborius, esgob dinas Efrog; Restitutus, esgob dinas Llundain; Adelfius, esgob trydedd ddinas (mae’r copïau’n darllen “Colonia Londinensium”, a ddarllenir gan ysgolheigion fel Caerllion neu Lincoln); gyda Sacerdos yr offeiriad ac Arminius y diacon.", _GD),
    _src("fc-athanasius", "Athanasius, Defence against the Arians", "Athanasius, Amddiffyniad yn erbyn yr Ariaid", "Apologia contra Arianos, chapter 1",
         "Athanasius, about 350, in Giles, Historical Documents (1847), no. LXXIV", "Athanasius, tua 350, yn Giles, Historical Documents (1847), rhif LXXIV",
         "At the great council of Serdica more than three hundred bishops voted in his favour, from the provinces of Egypt and Libya to the Gauls and the Britains.",
         "Yng nghyngor mawr Serdica pleidleisiodd mwy na thri chant o esgobion o’i blaid, o daleithiau’r Aifft a Libya hyd at y Galiau a’r Prydeinau.", _GD),
    _src("fc-hilary", "Hilary of Poitiers, On the Councils", "Hilari o Poitiers, Am y Cynghorau", "De Synodis, the opening address; Tract on Psalm 14",
         "Hilary of Poitiers, 358 and about 365, " + _HSBY[0], "Hilari o Poitiers, 358 a thua 365, " + _HSBY[1],
         "To his beloved brothers and fellow bishops of the province of Germania Prima, … and the bishops of the provinces of Britain: he rejoiced that they had stayed untouched by any stain of the hated heresy. And on the Psalm: the apostles prepared many dwellings for God in every part of the world, even in the islands of the Ocean.",
         "At ei frodyr annwyl a’i gyd-esgobion yn nhalaith Germania Prima, … ac esgobion taleithiau Prydain: llawenhaodd iddynt aros yn ddilychwin gan unrhyw staen o’r heresi atgas. Ac ar y Salm: paratôdd yr apostolion lawer o drigfannau i Dduw ym mhob rhan o’r byd, hyd yn oed yn ynysoedd yr Eigion.", _HS),
    _src("fc-sulpicius", "Sulpicius Severus, Chronicle II.41", "Sulpicius Severus, Cronicl II.41", "Chronicle, book II, chapter 41",
         "Sulpicius Severus, about 400, in Giles, Historical Documents (1847), no. XCVI", "Sulpicius Severus, tua 400, yn Giles, Historical Documents (1847), rhif XCVI",
         "More than four hundred bishops of the West met at Ariminum in 359; those of Aquitaine, Gaul and Britain refused the emperor’s provisions and lived at their own cost; three from Britain, having nothing of their own, used the public allowance rather than burden others, and Sulpicius counted it to their praise that they were so poor.",
         "Daeth mwy na phedwar cant o esgobion y Gorllewin ynghyd yn Ariminum yn 359; gwrthododd rhai Aquitania, Gâl a Phrydain fwyd yr ymerawdwr a byw ar eu traul eu hunain; defnyddiodd tri o Brydain, heb ddim o’u heiddo eu hunain, y lwfans cyhoeddus yn hytrach na bod yn faich ar eraill, a chyfrifai Sulpicius hynny’n glod iddynt.", _GD),
    _src("fc-jerome", "Jerome, Letters 46 and 58", "Jerôm, Llythyrau 46 a 58", "Letters 46 (Paula and Eustochium to Marcella) and 58 (to Paulinus)",
         "Jerome, about 386 and 395, " + _HSBY[0], "Jerôm, tua 386 a 395, " + _HSBY[1],
         "“The Briton, divided from our world, if he has made progress in religion, leaves the setting sun and seeks a place known to him only by fame and the account of the Scriptures.” And: “the court of heaven is as open from Britain as from Jerusalem.”",
         "“Y Brython, wedi’i rannu oddi wrth ein byd ni, os cynyddodd mewn crefydd, a adawa’r haul yn machlud ac a gais le nad yw’n ei adnabod ond drwy glod a hanes yr Ysgrythurau.” A: “mae llys y nef mor agored o Brydain ag o Jerwsalem.”", _HS),
    _src("fc-chrysostom", "John Chrysostom, On reading the Scriptures", "Ioan Chrysostom, Ar ddarllen yr Ysgrythurau", "Sermon on the usefulness of reading the Scriptures",
         "John Chrysostom, between 386 and 398, " + _HSBY[0], "Ioan Chrysostom, rhwng 386 a 398, " + _HSBY[1],
         "Go to the Ocean and to the British Isles, … and everywhere you will hear all men talking of the Scriptures, with another voice but not another faith, with a different tongue but the same mind.",
         "Ewch i’r Eigion ac i’r Ynysoedd Prydeinig, … ac ym mhob man fe glywch bawb yn trafod yr Ysgrythurau, â llais arall ond nid ffydd arall, â thafod gwahanol ond yr un meddwl.", _HS),
    _src("fc-theodoret", "Theodoret, The Cure of Greek Maladies IX", "Theodoret, Iachâd Clefydau’r Groegiaid IX", "Graecarum Affectionum Curatio, book IX",
         "Theodoret of Cyrrhus, about 423, in Giles, Historical Documents (1847), no. CIV", "Theodoret o Cyrrhus, tua 423, yn Giles, Historical Documents (1847), rhif CIV",
         "The fishermen and tax-gatherers and the tent-maker persuaded not only the Romans and those under them, but the Scythians, the Sarmatians, the Britons and every nation and race of men to receive the laws of the Crucified.",
         "Perswadiodd y pysgotwyr a’r casglwyr trethi a’r gwneuthurwr pebyll nid yn unig y Rhufeiniaid a’r rhai danynt, ond y Scythiaid, y Sarmatiaid, y Brythoniaid a phob cenedl a llwyth o ddynion i dderbyn cyfreithiau’r Croeshoeliedig.", _GD),
    _src("fc-hb", "History of the Britons, §18", "Hanes y Brythoniaid, §18", "Historia Brittonum, the coming of the faith under Lucius",
         "about 829, in Giles, Historical Documents (1847)", "tua 829, yn Giles, Historical Documents (1847)",
         "In the year of the Lord’s Incarnation 164 Lucius, king of Britain, with all the lesser kings of the whole of Britain, received baptism; Lucius was called Lever-maur, that is “of great splendour”, because of the faith that came in his time.",
         "Ym mlwyddyn Ymgnawdoliad yr Arglwydd 164 derbyniodd Lucius, brenin Prydain, gyda holl fân frenhinoedd Prydain gyfan, fedydd; gelwid Lucius yn Lleufer Mawr, sef “o ysblander mawr”, oherwydd y ffydd a ddaeth yn ei amser.", _GD),
    _src("fc-llandaf", "Book of Llandaf, chapter 2", "Llyfr Llandaf, pennod 2", "Of the first state of the Church of Llandaff",
         "Liber Landavensis, early 1100s, translated by W. J. Rees, 1840", "Liber Landavensis, dechrau’r 1100au, cyfieithiad W. J. Rees, 1840",
         "In the year 156 Lucius, king of the Britons, sent his ambassadors Elfan and Medwy to Eleutherius, the twelfth pope; they were made bishop and teacher and returned to Britain, and through their preaching Lucius and the chief men of all Britain received baptism.",
         "Yn y flwyddyn 156 anfonodd Lucius, brenin y Brythoniaid, ei negeswyr Elfan a Medwy at Eleutherius, y deuddegfed pab; fe’u gwnaed yn esgob ac yn athro a dychwelasant i Brydain, a thrwy eu pregethu derbyniodd Lucius a phenaethiaid Prydain gyfan fedydd.",
         "https://archive.org/details/liberlandavensi00reesgoog"),
    _src("fc-triads", "The Triads, Myvyrian Archaiology", "Y Trioedd, Myvyrian Archaiology", "Triads of the Island of Britain, third series, triad 35",
         "Myvyrian Archaiology of Wales, vol. II (1801; reprinted in one volume, 1870); repeated by Lady Charlotte Guest in her notes to Branwen (1849)", "Myvyrian Archaiology of Wales, cyf. II (1801; ailargraffwyd mewn un gyfrol, 1870); a ailadroddwyd gan Arglwyddes Charlotte Guest yn ei nodiadau i Franwen (1849)",
         "The three blessed kings of the Island of Britain: the first, Brân the Blessed, son of Llŷr Llediaith, who first brought the faith of Christ to the nation of the Cymry from Rome, where he was seven years a hostage for his son Caradog.",
         "Tri bendigaid deyrn Ynys Prydain: y cyntaf, Brân Fendigaid fab Llŷr Llediaith, a ddug ffydd Crist gyntaf i genedl y Cymry o Rufain, lle bu saith mlynedd yn wystl dros ei fab Caradog.",
         "https://archive.org/details/myvyrianarchaiol00joneuoft"),
    _src("fc-malmesbury", "William of Malmesbury, about 1130", "Gwilym o Malmesbury, tua 1130", "De Antiquitate Glastonie Ecclesie (On the Antiquity of the Church of Glastonbury)",
         "William of Malmesbury, about 1130; edited by John Scott, Boydell, 1981", "Gwilym o Malmesbury, tua 1130; golygwyd gan John Scott, Boydell, 1981",
         "The old church of Glastonbury, of wattle, is called the oldest church in the land; the Joseph of Arimathea story was added to the book by the monks of the abbey in the 1200s.",
         "Gelwir hen eglwys Glastonbury, o blethwaith, yr eglwys hynaf yn y wlad; ychwanegwyd stori Joseff o Arimathea at y llyfr gan fynachod yr abaty yn y 1200au."),
    _src("fc-loomis", "Loomis, Nationality at the Council of Constance", "Loomis, Cenedligrwydd yng Nghyngor Konstanz", "Nationality at the Council of Constance: an Anglo-French dispute",
         "Louise R. Loomis, American Historical Review 44 (1939), pp. 508–527", "Louise R. Loomis, American Historical Review 44 (1939), tt. 508–527",
         "The speech of Thomas Polton for the English nation at Constance, 1417, answering the French: among its proofs, that the island received the faith immediately after the Passion of Christ, through Joseph of Arimathea.",
         "Araith Thomas Polton dros genedl Lloegr yn Konstanz, 1417, yn ateb y Ffrancod: ymhlith ei brofion, i’r ynys dderbyn y ffydd yn union wedi Dioddefaint Crist, drwy Joseff o Arimathea.",
         "https://doi.org/10.2307/1870528"),
    _src("fc-basel", "Alfonso de Cartagena at Basel, 1434", "Alfonso de Cartagena yn Basel, 1434", "Propositio super altercatione praeminentiae sedium",
         "Alfonso de Cartagena, bishop of Burgos, for Castile against England at the Council of Basel, 1434", "Alfonso de Cartagena, esgob Burgos, dros Castîl yn erbyn Lloegr yng Nghyngor Basel, 1434",
         "The dispute over precedence between the envoys of Castile and of England at Basel; the English case rested on the age of the faith in Britain, the Castilian answer on the coming of St James to Spain.",
         "Y ddadl dros flaenoriaeth rhwng cenhadon Castîl a Lloegr yn Basel; seiliwyd achos y Saeson ar oed y ffydd ym Mhrydain, ac ateb Castîl ar ddyfodiad Sant Iago i Sbaen.",
         "https://www.cervantesvirtual.com/obra/proposicion-que-hizo-contra-los-ingleses-siendo-embajador-en-el-concilio-de-basilea-sobre-la-preemimencia-que-el-rey-nuestro-senor-ha-sobre-el-rey-de-inglaterra-"),
    _src("fc-parker", "Parker, De Antiquitate Britannicae Ecclesiae, 1572", "Parker, De Antiquitate Britannicae Ecclesiae, 1572", "De Antiquitate Britannicae Ecclesiae",
         "Matthew Parker, archbishop of Canterbury, London, John Day, 1572", "Matthew Parker, archesgob Caergaint, Llundain, John Day, 1572",
         "On the Antiquity of the British Church, which begins with the British church before the coming of Augustine.",
         "Am Hynafiaeth yr Eglwys Frythonig, sy’n dechrau gyda’r eglwys Frythonig cyn dyfodiad Awstin.",
         "https://archive.org/details/bim_early-english-books-1475-1640_de-antiquitate-britannic_parker-matthew-abp_1572", lang="la"),
    _src("fc-ussher", "Ussher, Britannicarum Ecclesiarum Antiquitates, 1639", "Ussher, Britannicarum Ecclesiarum Antiquitates, 1639", "Britannicarum Ecclesiarum Antiquitates",
         "James Ussher, archbishop of Armagh, Dublin, 1639", "James Ussher, archesgob Armagh, Dulyn, 1639",
         "The Antiquities of the British Churches: the witnesses to the first preaching in Britain, Lucius and Eleutherius, Joseph and Glastonbury, Pelagius and Garmon, in Latin.",
         "Hynafiaethau’r Eglwysi Brythonig: tystion y pregethu cyntaf ym Mhrydain, Lleurwg ac Eleutherius, Joseff a Glastonbury, Pelagius a Garmon, yn Lladin.",
         "https://archive.org/details/bub_gb_VwEVG8kIXzcC", lang="la"),
    _src("fc-spelman", "Spelman, Concilia, 1639", "Spelman, Concilia, 1639", "Concilia, Decreta, Leges, Constitutiones in re Ecclesiarum Orbis Britannici, vol. I",
         "Sir Henry Spelman, London, 1639", "Syr Henry Spelman, Llundain, 1639",
         "The councils of the British churches, opening with the British church and the letter of Eleutherius to Lucius.",
         "Cynghorau’r eglwysi Brythonig, yn agor gyda’r eglwys Frythonig a llythyr Eleutherius at Leurwg.",
         "https://archive.org/details/bim_early-english-books-1475-1640_concilia-decreta-leges_spelman-sir-henry_1639", lang="la"),
    _src("fc-fuller", "Fuller, Church-History of Britain, 1655", "Fuller, Church-History of Britain, 1655", "The Church-History of Britain, book I",
         "Thomas Fuller, 1655; edited by James Nichols, 1868", "Thomas Fuller, 1655; golygwyd gan James Nichols, 1868",
         "Book I runs from the birth of Christ to the coming of Augustine: the first preaching among the Britons, Lucius, the martyrs and the British bishops.",
         "Mae Llyfr I yn rhedeg o eni Crist hyd ddyfodiad Awstin: y pregethu cyntaf ymhlith y Brythoniaid, Lleurwg, y merthyron a’r esgobion Brythonig.",
         "https://archive.org/details/churchhistoryofb01fulluoft"),
    _src("fc-stillingfleet", "Stillingfleet, Origines Britannicae, 1685", "Stillingfleet, Origines Britannicae, 1685", "Origines Britannicae, or the Antiquities of the British Churches",
         "Edward Stillingfleet, London, 1685", "Edward Stillingfleet, Llundain, 1685",
         "Chapter I argues that the faith was planted in Britain in the days of the apostles, and that St Paul was the most likely to have preached it here.",
         "Mae pennod I yn dadlau i’r ffydd gael ei phlannu ym Mhrydain yn nyddiau’r apostolion, ac mai Sant Paul oedd y mwyaf tebygol o’i phregethu yma.",
         "https://archive.org/details/originesbritanni00stil"),
    _src("fc-edwards", "Charles Edwards, Y Ffydd Ddi-ffuant, 1667", "Charles Edwards, Y Ffydd Ddi-ffuant, 1667", "Y Ffydd Ddi-ffuant",
         "Charles Edwards, 1667; enlarged 1677", "Charles Edwards, 1667; helaethwyd 1677",
         "A history of the faith told for the Cymry, with the British church and its first coming.",
         "Hanes y ffydd wedi’i adrodd i’r Cymry, gyda’r eglwys Frythonig a’i dyfodiad cyntaf."),
    _src("fc-burgess", "Burgess, Tracts, 1815", "Burgess, Tracts, 1815", "Tracts on the Origin and Independence of the Ancient British Church",
         "Thomas Burgess, bishop of St Davids, London, 1815", "Thomas Burgess, esgob Tyddewi, Llundain, 1815",
         "The bishop’s case that the British church was founded by St Paul and stood free of Rome.",
         "Achos yr esgob mai Sant Paul a sefydlodd yr eglwys Frythonig ac iddi sefyll yn rhydd o Rufain.",
         "https://archive.org/details/tractsonorigina00burggoog"),
    _src("fc-rees", "Rees, Essay on the Welsh Saints, 1836", "Rees, Essay on the Welsh Saints, 1836", "An Essay on the Welsh Saints, or the Primitive Christians usually considered to have been the founders of the churches in Wales",
         "Rice Rees, London and Llandovery, 1836", "Rice Rees, Llundain a Llanymddyfri, 1836",
         "The saints of Wales, from the first Christians of the island to the age of Dewi, and the churches that bear their names.",
         "Seintiau Cymru, o Gristnogion cyntaf yr ynys hyd oes Dewi, a’r eglwysi sy’n dwyn eu henwau.",
         "https://archive.org/details/essayonwelshsain00reesrich"),
    _src("fc-morgan", "Morgan, St Paul in Britain, 1861", "Morgan, St Paul in Britain, 1861", "St Paul in Britain; or, the Origin of British as opposed to Papal Christianity",
         "Richard Williams Morgan, 1861", "Richard Williams Morgan, 1861",
         "The Welsh priest gathers the witnesses: Brân and the family of Caradog in Rome, Claudia and Pudens, St Paul, Lucius, the martyrs and the bishops at Arles.",
         "Mae’r offeiriad o Gymro yn casglu’r tystion: Brân a theulu Caradog yn Rhufain, Claudia a Pudens, Sant Paul, Lleurwg, y merthyron ac esgobion Arles.",
         "https://archive.org/details/stpaulinbritain01morggoog"),
])
