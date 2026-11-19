# The dust veil and the Yellow Plague: the dark years of AD 536 to 547: the long read on the volcanic "dust veil" of
# AD 536 and about AD 540, the cold and hunger that followed, the Yellow Plague (the Plague of Justinian) in which
# Maelgwn Gwynedd died about AD 547, and whether it made the Britons leave the towns (story-dust-veil.html, at
# /en/long-reads/dust-veil and /cy/erthyglau/y-llen-lwch-a-r-fad-felen: CY_NAMES in src/routes.py), its pictures,
# sources and reading list. Asked for by Ifan on 19 November 2026; written the same night.
#
# Every claim was checked against the sources listed below (CITES). Notes:
#  - Ifan asked "Would it have made them leave the towns?" The page answers from the evidence: mostly not, because
#    Caerwent's forum-basilica was taken down from AD 395 on (Britannia) and the kings were already living in hill
#    forts (Dinas Powys, Dinas Emrys, Degannwy) in the late 400s and early 500s. What changed about AD 550 was the end
#    of the Mediterranean imports (Campbell 2007); the page does not say Campbell blamed the plague, only that the two
#    fall in the same years.
#  - The DNA site in Britain is Edix Hill, Cambridgeshire (Keller et al. 2019), not "Edington".
#  - Ilopango was once put forward for the eruption of about 540; Smith et al. (2020) date it to about 431, so the
#    page says the volcano of 540 is still unknown.
#  - The Welsh words on Maelgwn ("hir hun Maelgwn en llis Ros ... y Fad Felen") are in the B text of the Annals of
#    Wales (about 1300, probably Neath), not in the Harleian A text (Gough-Cooper 2012).
#  - Comet theories (Baillie 1999; Wilson and Blackett, a comet in AD 562) are given briefly, as theories.
#  - Maelgwn's going to the church at Rhos is told as Welsh tradition; nothing negative is said of him or of Gildas's
#    other kings.
#  - No audio until every page is a 5-minute read (Ifan, 19 November 2026).

from dustveil_en import P as _EN
from dustveil_cy import P as _CY
from refs import P as _O, B as _B, W as _W

_C = "https://creativecommons.org/"
_CC0 = ("CC0", _C + "publicdomain/zero/1.0/")
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA3 = ("CC BY-SA 3.0", _C + "licenses/by-sa/3.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "annals": _f("Catgualart fili' catguolaum obiit.png", "Scribe of British Library Harley MS 3859", _PD,
                 "A line of the Annals of Wales in the oldest copy, British Library Harley MS 3859, written about 1100: the death of King Cadwaladr in the great plague of AD 682",
                 "Llinell o Flwyddnodau Cymru yn y copi hynaf, Llawysgrif Harley 3859 yn y Llyfrgell Brydeinig, a ysgrifennwyd tua 1100: marwolaeth y Brenin Cadwaladr yn y pla mawr yn 682 OC", 914, 640),
    "rings": _f("Oak-soling-400a hg.jpg", "Hgrobe", _SA3,
                "A slice of oak about 400 years old, taken for tree-ring dating: each ring is one year, wide in a good summer, narrow in a cold one",
                "Tafell o dderwen tua 400 oed, a gymerwyd i ddyddio cylchoedd coed: mae pob cylch yn flwyddyn, yn llydan mewn haf da, yn gul mewn un oer", 3081, 2649),
    "ice": _f("Ice core extracted at Talos Dome showing an ash layer corresponding to the Toba eruption.jpg", "Dargaud", _SA4,
              "A core of Antarctic ice with a dark layer of ash from a great eruption: the ice keeps a yearly record of every volcano that filled the sky",
              "Craidd o iâ’r Antarctig â haen dywyll o ludw o ffrwydrad mawr: mae’r iâ’n cadw cofnod blynyddol o bob llosgfynydd a lanwodd yr awyr", 1638, 1080),
    "window": _f("Llandaf, yr eglwys gadeiriol Llandaf Cathedral De Cymru South Wales 96.JPG", "Llywelyn2000", _SA4,
                 "Saint Teilo in a window of Llandaff Cathedral. His Life in the Book of Llandaf tells of the Yellow Plague",
                 "Teilo Sant mewn ffenestr yn Eglwys Gadeiriol Llandaf. Mae ei Fuchedd yn Llyfr Llandaf yn sôn am y Fad Felen", 2570, 3855),
    "llanrhos": _f("St Hilary's Parish Church, Llanrhos - geograph.org.uk - 1720142.jpg", "David Dixon", _SA2,
                   "St Hilary’s Church, Llanrhos, near Degannwy: tradition places Maelgwn’s long sleep at Rhos",
                   "Eglwys Sant Hilari, Llan-rhos, ger Degannwy: mae traddodiad yn gosod hir hun Maelgwn yn Rhos", 2816, 2112),
    "deganwy": _f("Castell Degannwy Deganwy Castle Sir Ddinbych Wales 78.JPG", "Llywelyn2000", _SA4,
                  "The hills of Degannwy over the mouth of the Conwy, where tradition places the court of Maelgwn and where Mediterranean pottery of his time was found",
                  "Bryniau Degannwy uwch aber afon Conwy, lle rhydd traddodiad lys Maelgwn ac y cafwyd crochenwaith Môr y Canoldir o’i gyfnod", 4272, 2848),
    "caerwent": _f("Roman Walls, Caerwent - geograph.org.uk - 2955840.jpg", "Chris Andrews", _SA2,
                   "The Roman walls of Caerwent, Venta Silurum: by the 500s the old town of the Silures was a place of a church and its people",
                   "Muriau Rhufeinig Caer-went, Venta Silurum: erbyn y 500au lle eglwys a’i phobl oedd hen dref y Silwriaid", 1052, 732),
    "emrys": _f("Dinas Emrys Spring 2016.jpg", "Martinvl", _SA4,
                "Dinas Emrys above the Gwynant valley near Beddgelert, where people lived in the 400s and 500s",
                "Dinas Emrys uwch dyffryn Gwynant ger Beddgelert, lle bu pobl yn byw yn y 400au a’r 500au", 5184, 3456),
    "amphora": _f("Late Roman Amphora 2.jpg", "archeosteko", _SA2,
                  "A Late Roman amphora from the eastern Mediterranean, in the Byzantine and Christian Museum, Athens: jars like this carried wine and oil to the courts of the Britons",
                  "Amffora Rufeinig ddiweddar o ddwyrain Môr y Canoldir, yn yr Amgueddfa Fysantaidd a Christnogol, Athen: cariai jariau fel hyn win ac olew i lysoedd y Brythoniaid", 1500, 1070),
    "tintagel": _f("View from Tintagel Castle - Cornwall - England.jpg", "Terragio67", _SA4,
                   "Tintagel in Cornwall, where more Mediterranean pottery of the 400s and 500s has been found than anywhere else in Britain",
                   "Tintagel yng Nghernyw, lle cafwyd mwy o grochenwaith Môr y Canoldir o’r 400au a’r 500au nag yn unman arall ym Mhrydain", 4532, 2542),
    "ilopango": _f("Lake Ilopango Caldera.jpg", "KMTRAGER", _SA4,
                   "Lake Ilopango in El Salvador fills the crater of a great eruption once thought to be the eruption of about AD 540; it is now dated to about AD 431",
                   "Mae Llyn Ilopango yn El Salvador yn llenwi crater ffrwydrad mawr y credid unwaith mai ffrwydrad tua 540 OC ydoedd; fe’i dyddir bellach i tua 431 OC", 1445, 960),
}
# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): Dinas Emrys from the Sygun mine.
TOP = "Dinas Emrys (1133450).jpg"
TOP_CREDIT = ("Moses Griffiths, about 1795", "CC0", _CC0[1],
              "Dinas Emrys near Beddgelert, drawn by Moses Griffiths about 1795: one of the hill forts where the Britons lived in the 400s and 500s",
              "Dinas Emrys ger Beddgelert, wedi’i dynnu gan Moses Griffiths tua 1795: un o’r bryngaerau lle bu’r Brythoniaid yn byw yn y 400au a’r 500au")

STORY = dict(id="dust-veil", era="saints", art="book", mins=12, figs=FIGS,
  people=["maelgwn-gwynedd", "teilo", "rhun-ap-maelgwn", "malo", "samson"],
  places=[],
  events=["Maelgwn and the yellow plague"],
  links=[("person-maelgwn-gwynedd.html", "Maelgwn Gwynedd", "Maelgwn Gwynedd"),
         ("person-teilo.html", "Saint Teilo", "Teilo Sant"),
         ("story-brittany.html", "Llydaw: how the Britons crossed the sea", "Llydaw: sut y croesodd y Brythoniaid y môr"),
         ("story-arthur.html", "Arthur, King of the Britons", "Arthur, Brenin y Brythoniaid"),
         ("story-wilson-blackett.html", "Alan Wilson and Baram Blackett", "Alan Wilson a Baram Blackett")],
  en="The dust veil and the Yellow Plague: the dark years of AD 536 to 547",
  cy="Y llen lwch a’r Fad Felen: blynyddoedd tywyll 536 i 547 OC",
  sumEn="In AD 536 the sun went dim and the harvests failed; then the Yellow Plague took Maelgwn Gwynedd. What the tree rings and the ice cores show, how it hit the Britons, and whether it made them leave the towns.",
  sumCy="Yn 536 OC pylodd yr haul a methodd y cynaeafau; yna aeth y Fad Felen â Maelgwn Gwynedd. Yr hyn y mae cylchoedd y coed a chreiddiau’r iâ yn ei ddangos, sut y trawodd y Brythoniaid, ac a wnaeth iddynt adael y trefi.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
REFS = {
 "dust-veil": dict(dwb=["maelgwn-gwynedd", "teilo"], items=[
   (_O, "Henry Gough-Cooper (ed. and trans.)", "Annales Cambriae, from Saint Patrick to AD 682: Texts A, B and C in Parallel", "The Heroic Age 15, 2012",
    "The Annals of Wales in their three versions side by side, with the Welsh words on Maelgwn’s long sleep.",
    "Blwyddnodau Cymru yn eu tair fersiwn ochr yn ochr, gyda’r geiriau Cymraeg am hir hun Maelgwn.",
    "https://www.heroicage.org/issues/15/gough-cooper.php"),
   (_O, "W. J. Rees (ed. and trans.)", "The Liber Landavensis, Llyfr Teilo", "Llandovery, 1840",
    "The Book of Llandaf with an English translation, including the Life of Teilo and the Yellow Plague.",
    "Llyfr Llandaf gyda chyfieithiad Saesneg, gan gynnwys Buchedd Teilo a’r Fad Felen.",
    "https://archive.org/details/liberlandavensi00reesgoog"),
   (_O, "Procopius", "History of the Wars", "translated by H. B. Dewing, Loeb Classical Library, 1914–1916",
    "The sun without brightness in AD 536, and the plague at Constantinople in AD 542.",
    "Yr haul heb ddisgleirdeb yn 536 OC, a’r pla yng Nghaergystennin yn 542 OC.",
    "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Procopius/Wars/home.html"),
   (_B, "M. G. L. Baillie", "Exodus to Arthur: Catastrophic Encounters with Comets", "B. T. Batsford, London, 1999",
    "The tree-ring scientist’s own account of the downturn of AD 536 to 545, and his comet theory.",
    "Hanes y gwyddonydd cylchoedd coed ei hun am gwymp 536 i 545 OC, a’i ddamcaniaeth am gomed."),
   (_W, "M. Sigl and others", "Timing and climate forcing of volcanic eruptions for the past 2,500 years", "Nature 523, 2015",
    "The ice cores that dated the eruptions of AD 536 and 539/540.",
    "Y creiddiau iâ a ddyddiodd ffrwydradau 536 a 539/540 OC.",
    "https://www.nature.com/articles/nature14565"),
   (_W, "U. Büntgen and others", "Cooling and societal change during the Late Antique Little Ice Age from 536 to around 660 AD", "Nature Geoscience 9, 2016",
    "The tree rings that measured the cold that followed.",
    "Y cylchoedd coed a fesurodd yr oerfel a ddilynodd.",
    "https://www.nature.com/articles/ngeo2652"),
   (_B, "Ewan Campbell", "Continental and Mediterranean Imports to Atlantic Britain and Ireland, AD 400–800", "Council for British Archaeology, Research Report 157, 2007",
    "The wine jars, red tableware and glass that reached the courts of the Britons, and when they stopped.",
    "Y jariau gwin, y llestri coch a’r gwydr a gyrhaeddodd lysoedd y Brythoniaid, a phryd y peidiasant.",
    "https://archaeologydataservice.ac.uk/archives/view/campbell_cba_2007/"),
   (_B, "Leslie Alcock", "Dinas Powys: an Iron Age, Dark Age and Early Medieval Settlement in Glamorgan", "University of Wales Press, Cardiff, 1963",
    "The dig at Dinas Powys, the court of a king of the Britons.",
    "Y cloddio yn Ninas Powys, llys un o frenhinoedd y Brythoniaid."),
 ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("dv-procopius", "Procopius, Wars IV", "Procopius, Rhyfeloedd IV", "History of the Wars, book IV, chapter 14",
         "Procopius, translated by H. B. Dewing (Loeb, 1916), at LacusCurtius", "Procopius, cyfieithiad H. B. Dewing (Loeb, 1916), ar LacusCurtius",
         "In the tenth year of Justinian (AD 536): ‘the sun gave forth its light without brightness, like the moon, during this whole year, and it seemed exceedingly like the sun in eclipse, for the beams it shed were not clear’.",
         "Yn negfed flwyddyn Justinian (536 OC): rhoddodd yr haul ei olau heb ddisgleirdeb, fel y lleuad, drwy’r flwyddyn gyfan, ac roedd yn debyg iawn i’r haul mewn diffyg, am nad oedd ei belydrau’n glir.",
         url="https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Procopius/Wars/4D*.html"),
    _src("dv-procopius-plague", "Procopius, Wars II", "Procopius, Rhyfeloedd II", "History of the Wars, books I and II (book II, chapters 22–23)",
         "Procopius, translated by H. B. Dewing (Loeb, 1914), Project Gutenberg", "Procopius, cyfieithiad H. B. Dewing (Loeb, 1914), Project Gutenberg",
         "The pestilence began among the Egyptians at Pelusium and spread over the whole world; it came to Byzantium in the middle of spring of the second year (AD 542), and the dead reached five thousand a day and then ten thousand and more.",
         "Dechreuodd y pla ymhlith yr Eifftiaid yn Pelusium a lledu dros y byd i gyd; daeth i Gaergystennin ganol gwanwyn yr ail flwyddyn (542 OC), a chododd y meirw i bum mil y dydd ac yna i ddeng mil a mwy.",
         url="https://www.gutenberg.org/ebooks/16764"),
    _src("dv-cassiodorus", "Cassiodorus, Variae XII.25", "Cassiodorus, Variae XII.25", "The Letters of Cassiodorus, book XII, letter 25",
         "Thomas Hodgkin (trans.), London, 1886, Project Gutenberg", "Thomas Hodgkin (cyf.), Llundain, 1886, Project Gutenberg",
         "Cassiodorus, praetorian prefect in Italy, writing in AD 536 or 537: the sun had lost its usual light and seemed bluish; no shadows at noon; a winter without storms, a spring without mildness, a summer without heat; he ordered stores laid up against want.",
         "Cassiodorus, swyddog uchaf yr Eidal, yn ysgrifennu yn 536 neu 537 OC: roedd yr haul wedi colli ei olau arferol ac yn ymddangos yn lasaidd; dim cysgodion ganol dydd; gaeaf heb stormydd, gwanwyn heb dynerwch, haf heb wres; gorchmynnodd gadw stôr rhag prinder.",
         url="https://www.gutenberg.org/files/18590/18590-h/18590-h.htm"),
    _src("dv-au", "Annals of Ulster", "Blwyddnodau Ulster", "The Annals of Ulster, AD 431–1201",
         "ed. and trans. W. M. Hennessy and B. Mac Carthy, CELT, University College Cork", "gol. a chyf. W. M. Hennessy a B. Mac Carthy, CELT, Coleg Prifysgol Corc",
         "U536 and U539: ‘Perditio panis’, ‘failure of bread’. U545: ‘Mortalitas prima’, the first mortality, in which Mo Bí Clárainech died. U549: ‘Mortalitas magna’, the great mortality, in which Finnian of Clonard and Colum of Terryglass died.",
         "U536 ac U539: ‘Perditio panis’, ‘methiant bara’. U545: ‘Mortalitas prima’, y farwolaeth gyntaf, y bu farw Mo Bí Clárainech ynddi. U549: ‘Mortalitas magna’, y farwolaeth fawr, y bu farw Finnian o Clonard a Colum o Terryglass ynddi.",
         url="https://celt.ucc.ie/published/T100001A/text106.html"),
    _src("dv-gough", "Gough-Cooper, 2012", "Gough-Cooper, 2012", "Annales Cambriae, from Saint Patrick to AD 682: Texts A, B and C in Parallel",
         "Henry Gough-Cooper, The Heroic Age 15 (2012)", "Henry Gough-Cooper, The Heroic Age 15 (2012)",
         "Text A (Harley 3859), year 93 (AD 537): ‘Gueith camlann in qua arthur et medraut corruerunt. et mortalitas in brittannia et in hibernia fuit’; year 103 (AD 547): ‘Mortalitas magna in qua pausat mailcun rex genedotae’. Text B (the Breviate chronicle, about 1300, probably Neath) adds in Welsh: ‘hir hun wailgun en llis Ros’ and ‘tunc fuit lallwelen’, the long sleep of Maelgwn in the court of Rhos; then was the yellow plague.",
         "Testun A (Harley 3859), blwyddyn 93 (537 OC): ‘Gueith camlann in qua arthur et medraut corruerunt. et mortalitas in brittannia et in hibernia fuit’; blwyddyn 103 (547 OC): ‘Mortalitas magna in qua pausat mailcun rex genedotae’. Mae testun B (cronicl y Breviate, tua 1300, Castell-nedd yn ôl pob tebyg) yn ychwanegu yn Gymraeg: ‘hir hun wailgun en llis Ros’ a ‘tunc fuit lallwelen’, hir hun Maelgwn yn llys Rhos; yna bu’r Fad Felen.",
         url="https://www.heroicage.org/issues/15/gough-cooper.php"),
    _src("dv-rees", "Rees, 1840", "Rees, 1840", "The Liber Landavensis, Llyfr Teilo: the Life of Saint Teilo",
         "W. J. Rees (ed. and trans.), Llandovery, 1840", "W. J. Rees (gol. a chyf.), Llanymddyfri, 1840",
         "‘It was called the Yellow Pestilence, because it occasioned all persons who were seized by it, to be yellow and without blood, and it appeared to men a column of a watery cloud, having one end trailing along the ground, and the other above.’",
         "Fe’i gelwid y Fad Felen am ei bod yn gwneud pawb a gâi eu taro ganddi yn felyn a heb waed, ac ymddangosai i ddynion fel colofn o gwmwl dyfrllyd, ag un pen yn llusgo ar hyd y ddaear a’r llall uwchben.",
         url="https://archive.org/details/liberlandavensi00reesgoog"),
    _src("dv-baillie94", "Baillie, 1994", "Baillie, 1994", "Dendrochronology raises questions about the nature of the AD 536 dust-veil event",
         "M. G. L. Baillie, The Holocene 4 (1994), pp. 212–217", "M. G. L. Baillie, The Holocene 4 (1994), tt. 212–217",
         "The Irish and European oak chronologies show a sharp growth downturn in AD 536 and a second, deeper one around AD 540, the lowest growth in the 540s; the event was felt across the northern hemisphere.",
         "Mae cronolegau derw Iwerddon ac Ewrop yn dangos cwymp sydyn mewn tyfiant yn 536 OC ac un arall, dyfnach, tua 540 OC, a’r tyfiant isaf yn y 540au; teimlwyd y digwyddiad drwy hemisffer y gogledd.",
         url="https://journals.sagepub.com/doi/10.1177/095968369400400211"),
    _src("dv-baillie99", "Baillie, 1999", "Baillie, 1999", "Exodus to Arthur: Catastrophic Encounters with Comets",
         "M. G. L. Baillie, B. T. Batsford, London, 1999 (WorldCat record)", "M. G. L. Baillie, B. T. Batsford, Llundain, 1999 (cofnod WorldCat)",
         "Argues that the great tree-ring downturns, AD 540 among them, may have been caused by comet debris or impacts, remembered in old stories, Arthur’s time included.",
         "Mae’n dadlau y gall cwympiadau mawr cylchoedd y coed, 540 OC yn eu plith, fod wedi’u hachosi gan falurion neu drawiadau comed, a gofiwyd mewn hen hanesion, gan gynnwys oes Arthur.",
         url="https://search.worldcat.org/title/41312154"),
    _src("dv-sigl", "Sigl and others, 2015", "Sigl ac eraill, 2015", "Timing and climate forcing of volcanic eruptions for the past 2,500 years",
         "M. Sigl and others, Nature 523 (2015), pp. 543–549", "M. Sigl ac eraill, Nature 523 (2015), tt. 543–549",
         "More than twenty ice cores from Greenland and Antarctica, matched to the tree rings: a large eruption in AD 536 in the northern hemisphere and a larger, probably tropical, eruption in AD 539/540 seen at both poles; most of the coldest summers of the last 2,500 years followed great eruptions.",
         "Mwy nag ugain craidd iâ o’r Ynys Las a’r Antarctig, wedi’u cysoni â chylchoedd y coed: ffrwydrad mawr yn 536 OC yn hemisffer y gogledd ac un mwy, trofannol yn ôl pob tebyg, yn 539/540 OC a welir wrth y ddau begwn; dilynodd y rhan fwyaf o hafau oeraf y 2,500 mlynedd diwethaf ffrwydradau mawr.",
         url="https://www.nature.com/articles/nature14565"),
    _src("dv-buntgen", "Büntgen and others, 2016", "Büntgen ac eraill, 2016", "Cooling and societal change during the Late Antique Little Ice Age from 536 to around 660 AD",
         "U. Büntgen and others, Nature Geoscience 9 (2016), pp. 231–236", "U. Büntgen ac eraill, Nature Geoscience 9 (2016), tt. 231–236",
         "Tree-ring summer temperatures from the Alps and the Russian Altai: an unprecedented cooling after the eruptions of AD 536, 540 and 547, lasting to about AD 660, named the Late Antique Little Ice Age.",
         "Tymereddau haf o gylchoedd coed yr Alpau ac Altai Rwsia: oeri digyffelyb ar ôl ffrwydradau 536, 540 a 547 OC, yn para hyd tua 660 OC, a enwyd yn Oes Iâ Fach yr Hen Fyd Diweddar.",
         url="https://www.nature.com/articles/ngeo2652"),
    _src("dv-toohey", "Toohey and others, 2016", "Toohey ac eraill, 2016", "Climatic and societal impacts of a volcanic double event at the dawn of the Middle Ages",
         "M. Toohey and others, Climatic Change 136 (2016)", "M. Toohey ac eraill, Climatic Change 136 (2016)",
         "Northern hemisphere tree-ring reconstructions suggest AD 536 was the coldest single year of at least the past 2,000 years, and AD 536–545 the coldest decade.",
         "Mae ail-greadau cylchoedd coed hemisffer y gogledd yn awgrymu mai 536 OC oedd y flwyddyn unigol oeraf ers o leiaf 2,000 o flynyddoedd, a 536–545 OC y degawd oeraf.",
         url="https://link.springer.com/10.1007/s10584-016-1648-7"),
    _src("dv-gibbons", "Science, 2018", "Science, 2018", "Why 536 was ‘the worst year to be alive’",
         "Ann Gibbons, Science, 15 November 2018", "Ann Gibbons, Science, 15 Tachwedd 2018",
         "Michael McCormick and Paul Mayewski’s team found two particles of volcanic glass in the Colle Gnifetti ice core in the Swiss Alps, in ice of spring AD 536, close in make-up to the rocks of Iceland.",
         "Cafodd tîm Michael McCormick a Paul Mayewski ddau ronyn o wydr folcanig yng nghraidd iâ Colle Gnifetti yn Alpau’r Swistir, mewn iâ o wanwyn 536 OC, yn debyg o ran cyfansoddiad i greigiau Gwlad yr Iâ.",
         url="https://www.science.org/content/article/why-536-was-worst-year-be-alive"),
    _src("dv-smith", "Smith and others, 2020", "Smith ac eraill, 2020", "The magnitude and impact of the 431 CE Tierra Blanca Joven eruption of Ilopango, El Salvador",
         "V. C. Smith and others, Proceedings of the National Academy of Sciences 117 (2020)", "V. C. Smith ac eraill, Proceedings of the National Academy of Sciences 117 (2020)",
         "Ash of the great Ilopango eruption, once put forward as the eruption of AD 539/540, matched in a Greenland ice core and dated to AD 431.",
         "Lludw ffrwydrad mawr Ilopango, a gynigiwyd unwaith fel ffrwydrad 539/540 OC, wedi’i gysoni mewn craidd iâ o’r Ynys Las a’i ddyddio i 431 OC.",
         url="https://www.pnas.org/doi/10.1073/pnas.2003008117"),
    _src("dv-keller", "Keller and others, 2019", "Keller ac eraill, 2019", "Ancient Yersinia pestis genomes from across Western Europe reveal early diversification during the First Pandemic (541–750)",
         "M. Keller and others, Proceedings of the National Academy of Sciences 116 (2019), pp. 12363–12372", "M. Keller ac eraill, Proceedings of the National Academy of Sciences 116 (2019), tt. 12363–12372",
         "Yersinia pestis read from burials of the First Pandemic in Germany, France, Spain and Britain; in Britain at the cemetery of Edix Hill, Barrington, Cambridgeshire, used about AD 500 to 650.",
         "Darllenwyd Yersinia pestis o gladdedigaethau’r Pandemig Cyntaf yn yr Almaen, Ffrainc, Sbaen a Phrydain; ym Mhrydain ym mynwent Edix Hill, Barrington, swydd Caergrawnt, a ddefnyddiwyd tua 500 i 650 OC.",
         url="https://pmc.ncbi.nlm.nih.gov/articles/PMC6589673"),
    _src("dv-caerwent-graves", "Seaman, 2006", "Seaman, 2006", "Excavations at Caerwent: the early medieval cemetery",
         "Andy Seaman, Archaeologia Cambrensis 155 (2006), pp. 135–142", "Andy Seaman, Archaeologia Cambrensis 155 (2006), tt. 135–142",
         "Some 150 Christian graves, laid east to west and some lined with stone, found by the East Gate and near the church at Caerwent, dated from the 300s to the 800s.",
         "Tua 150 o feddau Cristnogol, wedi’u gosod o’r dwyrain i’r gorllewin a rhai wedi’u leinio â cherrig, a gafwyd wrth y Porth Dwyreiniol a ger yr eglwys yng Nghaer-went, wedi’u dyddio o’r 300au hyd yr 800au.",
         url="https://archaeologydataservice.ac.uk/catalogue/adsdata/arch-3493-1/dissemination/155-2006/06-ArchCamb155_Seaman_135-142.pdf"),
    _src("dv-dinaspowys", "Antiquity, 2023", "Antiquity, 2023", "A new chronology for the Welsh hillfort of Dinas Powys",
         "Ewan Campbell, Andy Seaman and others, Antiquity 97 (2023), pp. 1548–1563", "Ewan Campbell, Andy Seaman ac eraill, Antiquity 97 (2023), tt. 1548–1563",
         "Alcock’s digs of 1954–58 gave the largest collection of things of the 400s to 600s from Wales; new radiocarbon dates show a fort with several ramparts, begun in the earlier 500s and occupied into the 600s; Mediterranean amphorae and red-slip tableware belong to the earlier phase, pottery and glass from western Gaul to the later.",
         "Rhoddodd cloddio Alcock yn 1954–58 y casgliad mwyaf o bethau o’r 400au hyd y 600au yng Nghymru; mae dyddiadau radiocarbon newydd yn dangos caer â sawl rhagfur, a ddechreuwyd yn gynnar yn y 500au ac y bu pobl ynddi hyd y 600au; mae amfforâu a llestri coch Môr y Canoldir yn perthyn i’r cyfnod cynharaf, a chrochenwaith a gwydr o orllewin Gâl i’r diweddarach.",
         url="https://www.cambridge.org/core/journals/antiquity/article/new-chronology-for-the-welsh-hillfort-of-dinas-powys/A2CF4608F2872218DBA2836C0138DD1B"),
    _src("dv-campbell", "Campbell, 2007", "Campbell, 2007", "Continental and Mediterranean Imports to Atlantic Britain and Ireland, AD 400–800",
         "Ewan Campbell, Council for British Archaeology Research Report 157 (2007), Archaeology Data Service", "Ewan Campbell, Adroddiad Ymchwil 157 Cyngor Archaeoleg Prydain (2007), Archaeology Data Service",
         "Wine and oil amphorae and Phocaean red-slip tableware from the eastern Mediterranean reached Tintagel, Dinas Powys and other western sites in the late 400s and early 500s, ending around the middle of the 500s; later imports, the hard pale E ware and glass, came from western Gaul.",
         "Cyrhaeddodd amfforâu gwin ac olew a llestri coch Phocaea o ddwyrain Môr y Canoldir Dintagel, Dinas Powys a mannau gorllewinol eraill yn niwedd y 400au a dechrau’r 500au, gan ddod i ben tua chanol y 500au; daeth mewnforion diweddarach, crochenwaith caled golau E a gwydr, o orllewin Gâl.",
         url="https://archaeologydataservice.ac.uk/archives/view/campbell_cba_2007/"),
    _src("dv-emrys", "Amgueddfa Cymru", "Amgueddfa Cymru", "Amphora sherd from Dinas Emrys",
         "Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein",
         "A sherd of an eastern Mediterranean amphora (Bi(v)) from H. N. Savory’s excavations at Dinas Emrys, 1954–56, which found occupation of the 400s and 500s.",
         "Darn o amffora o ddwyrain Môr y Canoldir (Bi(v)) o gloddio H. N. Savory yn Ninas Emrys, 1954–56, a gafodd fod pobl yno yn y 400au a’r 500au.",
         url="https://museum.wales/collections/online/object/868cb340-6101-3314-85d0-6becbb53f8a1"),
    _src("dv-alcock-deg", "Alcock, 1967", "Alcock, 1967", "Excavations at Degannwy Castle, Caernarvonshire, 1961–6",
         "Leslie Alcock, Archaeological Journal 124 (1967), pp. 190–201", "Leslie Alcock, Archaeological Journal 124 (1967), tt. 190–201",
         "About a dozen sherds of imported Mediterranean pottery of the 400s and 500s, found on the western summit, the site tradition gives to the court of Maelgwn.",
         "Tua dwsin o ddarnau o grochenwaith a fewnforiwyd o Fôr y Canoldir o’r 400au a’r 500au, a gafwyd ar y copa gorllewinol, y man y mae traddodiad yn ei roi i lys Maelgwn.",
         url="https://www.tandfonline.com/doi/abs/10.1080/00665983.1967.11078309"),
    _src("dv-wb", "Wilson and Blackett", "Wilson a Blackett", "King Arthur: the true story (Artorius Rex Discovered, 1986)",
         "Alan Wilson and Baram Blackett, their own website", "Alan Wilson a Baram Blackett, eu gwefan eu hunain",
         "Their view that a comet struck Britain in AD 562, leaving parts of the land laid waste for years, in the time of the second Arthur, and that many Britons crossed to Brittany.",
         "Eu barn i gomed daro Prydain yn 562 OC, gan adael rhannau o’r wlad yn ddiffaith am flynyddoedd, yn oes yr ail Arthur, ac i lawer o Frythoniaid groesi i Lydaw.",
         url="https://www.black-shuck.co.uk/arthur/index.html"),
])
