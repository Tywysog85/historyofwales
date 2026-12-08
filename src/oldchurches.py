# Long read: the old churches of Wales (St Teilo's at St Fagans, Partrishow, Llangar, Rug Chapel, Pennant Melangell).
# Batch 4 of the historic buildings section Ifan asked for on 17 November 2026 ("Also other historic buildings and
# architecture in Wales"); the coordinator asked for gentry houses and old parish churches on 18 November.
# Read for it (through tools/text_research_in.json, 18 Nov): Museum Wales's page and article on St Teilo's church,
# Coflein 94698 and 163422, Cadw listings 6687 (Partrishow), 704 (Llangar), 671 (Rug) and 7634 (Pennant Melangell),
# Cadw's visit pages for Llangar and Rug, and the shrine church's own page at stmelangell.org.
# Left out: the white stag story of Llangar (no source read), and the church's own naming of the male effigy at
# Pennant Melangell (Commons calls it only a "possible" effigy). Cadw calls Brochwel "a Prince of Powys"; the site
# calls him king of Powys (people2e.py), so "king" is used. The museum dates St Teilo's aisle "late 14th or early
# 15th century", its article "late 15th century": the text says only "later". Cadw dates the figure of Death at
# Partrishow pre-Reformation, Coflein 17th to 18th century: the text gives no date. Rug's William Salesbury is
# "Hen Hosanau Gleision", not the translator of the New Testament (person william-salesbury), so no person link.
from refs import B as _B, W as _W

_C = "https://creativecommons.org/licenses/"
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")
_BY4 = ("CC BY 4.0", _C + "by/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


TOP = "Inside St Teilo's Church at the National History Museum, St Fagans (geograph 4417887).jpg"
TOP_CREDIT = ("David Hillas", _SA2[0], _SA2[1],
              "Inside St Teilo’s church at St Fagans: the rood loft and the wall paintings, made again as they were around 1530",
              "Y tu mewn i eglwys Sant Teilo yn Sain Ffagan: y groglofft a’r murluniau, wedi’u gwneud eto fel yr oeddent tua 1530")

FIGS = {
    "teilowall": _f("Interior of St. Teilo's church at St Fagans Museum, with wall paintings - geograph.org.uk - 7311588.jpg", "David Smith", _SA2,
                    "Wall paintings in St Teilo’s church, painted again from the ones found under the limewash",
                    "Murluniau yn eglwys Sant Teilo, wedi’u peintio eto o’r rhai a gafwyd dan y gwyngalch", 3200, 2400),
    "part": _f("Partrishow church and cross (geograph 3755882).jpg", "Philip Halling", _SA2,
               "Partrishow church on its hillside above the Grwyne Fawr, with the old preaching cross in the churchyard",
               "Eglwys Partrisio ar ei llethr uwchben y Grwyne Fawr, a’r hen groes bregethu yn y fynwent", 1024, 680),
    "partscreen": _f("Rood screen - Partrishow church - geograph.org.uk - 3757076.jpg", "Philip Halling", _SA2,
                     "The rood screen of about 1500 at Partrishow, carved in Welsh oak with vine trails and dragons",
                     "Croglen Partrisio o tua 1500, wedi’i cherfio o dderw â gwinwydd a dreigiau", 1024, 680),
    "llangar": _f("All Saints' Church, Llangar.jpg", "M J Richardson", _SA2,
                  "Llangar old church by the River Dee: whitewashed walls and old table tombs",
                  "Hen eglwys Llangar ger afon Dyfrdwy: waliau gwyngalchog a hen feddau bwrdd", 3264, 2448),
    "rug": _f("Capel y Rug Chapel, Corwen, Sir Ddinbych Cymru Wales 13.JPG", "Llywelyn2000", _SA3,
              "Inside Rug Chapel near Corwen: the carved benches, the screen and the painted roof",
              "Y tu mewn i Gapel y Rug ger Corwen: y meinciau cerfiedig, y sgrin a’r to wedi’i beintio", 4272, 2848),
    "rugangel": _f("An Angel at Rhug - geograph.org.uk - 4612943.jpg", "Jeff Buck", _SA2,
                   "One of the wooden angels at the foot of the roof trusses in Rug Chapel",
                   "Un o’r angylion pren wrth droed cyplau’r to yng Nghapel y Rug", 4074, 2996),
    "mel": _f("Eglwys Sant Melangell, Pennant Melangell - geograph.org.uk - 6188277.jpg", "John H Darch", _SA2,
              "St Melangell’s church at Pennant Melangell, under the Berwyn mountains",
              "Eglwys Santes Melangell ym Mhennant Melangell, dan fynyddoedd y Berwyn", 5184, 3888),
    "melshrine": _f("The Shrine of St Melangell, St Melangell's Church, Pennant Melangell, Wales.jpg", "Rosser1954", _BY4,
                    "The shrine of Melangell, made around 1160–70 and rebuilt from its own stones in 1989",
                    "Creirfa Melangell, a wnaed tua 1160–70 ac a ailgodwyd o’i cherrig ei hun yn 1989", 3701, 3510),
}

from oldchurches_en import P as _EN  # noqa: E402
from oldchurches_cy import P as _CY  # noqa: E402

STORY = dict(id="old-churches", era="medieval", art="cross", mins=11, figs=FIGS,
  people=["teilo", "melangell", "brochwel-ysgithrog"],
  places=["stfagans", "pennantmelangell"],
  events=["Melangell at Pennant"],
  links=[("place-pennantmelangell.html", "Pennant Melangell: visiting the shrine church", "Pennant Melangell: ymweld ag eglwys y greirfa"),
         ("place-stfagans.html", "St Fagans, where St Teilo’s church stands", "Sain Ffagan, lle saif eglwys Sant Teilo"),
         ("person-teilo.html", "Saint Teilo", "Teilo Sant"),
         ("person-melangell.html", "Saint Melangell, protector of hares", "Santes Melangell, nawddsantes yr ysgyfarnogod"),
         ("story-chapels.html", "Chapels of Wales: the plain houses of prayer that came after", "Capeli Cymru: y tai cwrdd plaen a ddaeth wedyn"),
         ("topic-buildings.html", "Houses and buildings of Wales: all the pages", "Tai ac adeiladau Cymru: yr holl dudalennau")],
  en="Painted walls and carved screens: the old churches of Wales",
  cy="Muriau wedi’u peintio a chroglenni cerfiedig: hen eglwysi Cymru",
  sumEn="Seven old churches that kept their treasures: St Teilo’s, rebuilt at St Fagans with its wall paintings; the rood screens of Partrishow and Llaneilian; Llangar by the Dee; the painted roof of Rug Chapel; Llanrhychwyn, Llywelyn’s church; and the shrine of Melangell, the oldest of its kind in northern Europe.",
  sumCy="Saith hen eglwys a gadwodd eu trysorau: eglwys Sant Teilo, a ailgodwyd yn Sain Ffagan â’i murluniau; croglenni Partrisio a Llaneilian; Llangar ger Dyfrdwy; to wedi’i beintio Capel y Rug; Llanrhychwyn, eglwys Llywelyn; a chreirfa Melangell, yr hynaf o’i bath yng ngogledd Ewrop.",
  pEn=_EN, pCy=_CY)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, url_cy=None, lang="en"):
    d = dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)
    if url_cy:
        d["url_cy"] = url_cy
    return key, d


_RC = ("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein")
_CADW = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_CR = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id="
_MW = ("Amgueddfa Cymru – Museum Wales, St Fagans", "Amgueddfa Cymru, Sain Ffagan")

CITES = dict([
    _src("oc-teilo-museum", "St Fagans", "Sain Ffagan", "St Teilo’s Church", *_MW,
         "Believed to have been built in the late 12th or 13th century on the site of an earlier church; the nave and chancel the oldest parts; small chapels added in the 14th century and a south aisle later; roof timbers of early 15th-century design; the west wall altered (datestone 1736) and box pews and a three-decker pulpit put in in 1810; the stone font believed to date from the 13th century or earlier; refurbished as it may have appeared about 1530, with a rood screen and loft, altars, carvings and brightly coloured paintings on all the walls; from Llandeilo Tal-y-bont near Pontarddulais; moved to St Fagans 1984–5 and opened to the public in 2007.",
         "Credir iddi gael ei chodi ddiwedd y 12fed neu yn y 13eg ganrif ar safle eglwys gynharach; corff a changell yw’r rhannau hynaf; capeli bach yn y 14eg ganrif ac eil yn ddiweddarach; carreg ddyddiad 1736; seddau bocs a phulpud tri llawr yn 1810; bedyddfaen o’r 13eg ganrif neu’n gynharach; wedi’i hadnewyddu fel yr oedd tua 1530, â chroglen a chroglofft, allorau a murluniau lliwgar; o Landeilo Tal-y-bont ger Pontarddulais; symudwyd 1984–5 ac agorwyd 2007.",
         url="https://museum.wales/stfagans/buildings/st_teilos_church/"),
    _src("oc-teilo-article", "Amgueddfa Cymru", "Amgueddfa Cymru", "A medieval church moves to the Museum", *_MW,
         "The first church of its kind ever moved to and re-erected at a British open-air museum; abandoned in the 1960s, scheduled as an Ancient Monument in the 1980s, offered to the Museum in 1984; two wall paintings of the 15th and 16th centuries found under the limewash during dismantling, with texts and patterns; themes from the life of Christ and many saints, including St Catherine and St Christopher; corbel stones showed there had been a rood screen and loft; rebuilt as it could have appeared around 1510–30; wall paintings described as ‘the poor man’s Bible’, showing Bible scenes to people who could not read, when the Bible and preaching were in Latin; published 22 February 2007.",
         "Yr eglwys gyntaf o’i bath i’w symud i amgueddfa awyr agored ym Mhrydain; segur yn y 1960au; cynigiwyd i’r Amgueddfa yn 1984; dau furlun o’r 15fed a’r 16eg ganrif dan y gwyngalch; bywyd Crist a seintiau, gan gynnwys Catrin a Christoffer; olion croglen a chroglofft; ailgodwyd fel y gallai fod tua 1510–30; ‘Beibl y tlawd’; cyhoeddwyd 22 Chwefror 2007.",
         url="https://museum.wales/articles/1399/A-medieval-church-moves-to-the-Museum/"),
    _src("oc-teilo-coflein", "Coflein", "Coflein", "St Teilo’s Church, Llandeilo Talybont (NPRN 94698)", *_RC,
         "A thirteenth-century church which stood on the bend of a river near Pontarddulais; its exceptionally important wall paintings recorded by the Royal Commission before the church was taken down and re-erected at St Fagans; two phases of figure painting, a Tudor royal arms and blackletter texts, Welsh in the nave and English in the chancel.",
         "Eglwys o’r drydedd ganrif ar ddeg a safai ar dro mewn afon ger Pontarddulais; cofnodwyd ei murluniau pwysig gan y Comisiwn Brenhinol cyn ei symud i Sain Ffagan; dwy haen o ffigurau, arfau brenhinol y Tuduriaid a thestunau llythrennau du, Cymraeg yn y corff a Saesneg yn y gangell.",
         url="https://coflein.gov.uk/en/site/94698/", url_cy="https://coflein.gov.uk/cy/safle/94698/"),
    _src("oc-part-cadw", "Cadw", "Cadw", "Church of St Issui, Partrishow (listed building 6687, grade I)", *_CADW,
         "An isolated hillside church on the west side of the Afon Grwyne Fawr; a church consecrated here c1060; the rest of the fabric C14 and C15, with a rood screen added c1500; well restored by W. D. Caröe in 1908–9; a west chapel, Eglwys y Bedd; pre-Reformation stone altars with consecration crosses either side of the chancel arch; the fine rood screen of c1500, of Welsh Marches style, with three tiers of foliage trails, the upper a vine trail with wyverns at the ends biting the leaves, and a loft with delicate pierced tracery; a skeleton holding an hourglass, a spade and a knife in red ochre on the west wall; a C17 royal arms, Creed and Ten Commandments; a font of c1055 inscribed MENHIR ME FECIT I[N] TE[M]PORE GENILLIN, ‘made in the time of Cynhillin’, lord of Ystrad Yw; altar rails of the 1630s; listed grade I for pre-Reformation and C17 features of national importance.",
         "Eglwys unig ar fryn ar lan orllewinol afon Grwyne Fawr; cysegrwyd eglwys yma tua 1060; gweddill yr adeilad o’r 14eg a’r 15fed ganrif, a chroglen tua 1500; adferwyd gan W. D. Caröe yn 1908–9; capel gorllewinol, Eglwys y Bedd; allorau carreg cyn y Diwygiad; croglen tua 1500 â gwinwydd a dreigiau’n cnoi’r dail; ysgerbwd ag awrwydr, rhaw a chyllell; arfau brenhinol, Credo a Deg Gorchymyn o’r 17eg ganrif; bedyddfaen tua 1055 ag arysgrif ‘yn amser Cynhillin’, arglwydd Ystrad Yw; Gradd I.",
         url=_CR + "6687"),
    _src("oc-part-coflein", "Coflein", "Coflein", "St Ishow’s Church, Partrishow (NPRN 163422)", *_RC,
         "Fragments of an eleventh-century church may survive in the chapel, which contains St Issui’s shrine and six consecration crosses; most of the fabric of the fourteenth and fifteenth centuries; restored in 1908–9; fittings over a long time span that show radical changes in worship; the most spectacular painting a depiction of Death on the west wall of the nave, a skeleton with a spade, an hourglass and a long knife.",
         "Efallai fod darnau o eglwys yr unfed ganrif ar ddeg yn y capel, sy’n cynnwys creirfa Issui a chwe chroes gysegru; y rhan fwyaf o’r 14eg a’r 15fed ganrif; adferwyd 1908–9; y llun mwyaf trawiadol yw Angau ar wal orllewinol y corff, ysgerbwd â rhaw, awrwydr a chyllell hir.",
         url="https://coflein.gov.uk/en/site/163422/", url_cy="https://coflein.gov.uk/cy/safle/163422/"),
    _src("oc-llangar-cadw", "Cadw", "Cadw", "Church of All Saints, Llangar (listed building 704, grade I)", *_CADW,
         "On the east bank of the River Dee, in a large churchyard with many table tombs; a church first recorded in 1291, the surviving fabric no earlier than the C14; outer walls largely rebuilt c1615–20, the porch dated 1617; replaced by a new church at Cynwyd in 1856 and restored in 1974; a C15 arch-braced roof; C18 box pews, one reading ‘I. H. 1711’ for the Hughes family of Gwerclas, a pulpit with reading desk and clerk’s desk, and a west gallery for the choir with a pyramidal music stand; a fine series of wall paintings in at least eight overlapping phases, including a C14 bishop, a figure thought to be St Christopher, a beast for one of the Seven Deadly Sins and a C18 figure of Death; Welsh Commandment boards; listed grade I as a church untouched by Victorian restoration, with exceptional medieval wall paintings and a rare and complete set of C18 furnishings.",
         "Ar lan ddwyreiniol afon Dyfrdwy, mewn mynwent fawr â llawer o feddau bwrdd; cofnodwyd eglwys gyntaf yn 1291; waliau wedi’u hailgodi tua 1615–20, y porth yn 1617; daeth eglwys newydd Cynwyd yn ei lle yn 1856; adferwyd 1974; to o’r 15fed ganrif; seddau bocs y 18fed ganrif, un ag ‘I. H. 1711’ am deulu Hughes, Gwerclas; oriel i’r côr; murluniau mewn wyth haen o leiaf, esgob, Sant Christoffer, un o’r Saith Pechod Marwol ac Angau; byrddau’r Deg Gorchymyn yn Gymraeg; Gradd I fel eglwys na chyffyrddwyd â hi yn oes Victoria.",
         url=_CR + "704"),
    _src("oc-llangar-visit", "Cadw", "Cadw", "Llangar Old Parish Church: visit", "Cadw", "Cadw",
         "One of Wales’s hidden gems, in splendid isolation overlooking the River Dee; wall paintings of the 14th and 15th centuries, from a spear-carrying skeleton to the Seven Deadly Sins; old beams, a minstrels’ gallery, box pews and a stone font; open on selected dates for guided tours from May to August; a walk of 300 metres from the B4401 near Cynwyd, about 1 mile south-west of Corwen (checked November 2026).",
         "Un o drysorau cudd Cymru uwchben afon Dyfrdwy; murluniau’r 14eg a’r 15fed ganrif, o ysgerbwd â gwaywffon i’r Saith Pechod Marwol; ar agor ar ddyddiadau dethol i deithiau tywys rhwng Mai ac Awst; 300 metr o’r B4401 ger Cynwyd (gwiriwyd Tachwedd 2026).",
         url="https://cadw.gov.wales/visit/places-to-visit/llangar-old-parish-church"),
    _src("oc-rug-cadw", "Cadw", "Cadw", "Rug Chapel, Corwen (listed building 671, grade I)", *_CADW,
         "Built in 1637 as a private chapel by Colonel William Salesbury of Rug; never formally consecrated, nor used only as a private chapel; restored by Sir Robert Vaughan in 1854–55; in state guardianship from 1974; the original interior of 1637 survives almost intact; hammerbeam trusses with carved and coloured bosses, the rafters painted with vines and roses, cut-out coloured wooden angels at the bases of the hammerbeams, and panels painted with cloud-like forms, with stars and angels over the chancel; a low-relief frieze of fruit, flowers and beasts; an original wooden chandelier; a coloured west gallery; benches joined at their bases by a plinth carved with beasts and birds; a C17 wall painting with the emblems of death and inscriptions in Latin and Welsh; a very rare example of a rich C17 high church interior of outstanding quality.",
         "Codwyd yn 1637 yn gapel preifat gan y Cyrnol William Salesbury o’r Rug; adferwyd gan Syr Robert Vaughan yn 1854–55; yng ngofal y wladwriaeth o 1974; tu mewn 1637 bron yn gyfan; cyplau trawst gordd, bosau lliw, gwinwydd a rhosynnau wedi’u peintio, angylion pren; ffris o ffrwythau, blodau ac anifeiliaid; canhwyllyr pren gwreiddiol; meinciau ag anifeiliaid ac adar cerfiedig; murlun ag arwyddion angau ac arysgrifau Lladin a Chymraeg; enghraifft brin iawn o du mewn eglwysig cyfoethog o’r 17eg ganrif.",
         url=_CR + "671"),
    _src("oc-rug-visit", "Cadw", "Cadw", "Rug Chapel: visit", "Cadw", "Cadw",
         "Carved animals on the walls and benches, scaly dragons, serpents and whimsical monsters; a carved roof painted in a flowing floral design, guarded by four cut-out wooden angels; one of very few 17th-century churches to escape the Victorian restorers; the private chapel of Colonel William Salesbury, known as ‘Hen Hosanau Gleision’, Old Blue Stockings, a staunch Royalist who held Denbigh Castle for six months in the Civil War and lived to see the monarchy restored in 1660, dying at 80; open on selected dates for guided tours from May to August (checked November 2026).",
         "Anifeiliaid cerfiedig, dreigiau a seirff; to wedi’i beintio â blodau a phedwar angel pren; un o’r ychydig eglwysi o’r 17eg ganrif a ddihangodd rhag adferwyr oes Victoria; capel preifat y Cyrnol William Salesbury, ‘Hen Hosanau Gleision’, brenhinwr a ddaliodd Gastell Dinbych am chwe mis ac a welodd adfer y frenhiniaeth yn 1660; ar agor ar ddyddiadau dethol rhwng Mai ac Awst (gwiriwyd Tachwedd 2026).",
         url="https://cadw.gov.wales/visit/places-to-visit/rug-chapel"),
    _src("oc-mel-cadw", "Cadw", "Cadw", "Church of St Melangell, Pennant Melangell (listed building 7634, grade I)", *_CADW,
         "The origins traced to the C7/C8, when Melangell (Monacella) saved a hare hunted by Brochwel of Powys, the story shown on the frieze of the C15 screen; the round churchyard and the setting point to early origins; a stone church probably built by Rhirid Flaidd (d. 1189), perhaps with the shrine; first recorded in 1254 with a nave, chancel and an apse over a prominent grave; pilgrimage to the shrine, a fine Norman monument of 1160–70, well established by the C15, and the shrine probably broken up at the Reformation; the font late C12; the cell-y-bedd built in 1751, later a schoolroom; restored in 1876–7; the shrine rebuilt from fragments in the walls and lychgate; major research and restoration in 1989–92, when an apse like the Norman one was rebuilt and the shrine set up again in the chancel, about 3 m tall on six short Romanesque columns; Welsh Creed, Commandments and Lord’s Prayer dated 1791; listed grade I with the earliest surviving Romanesque shrine in northern Europe.",
         "Olrheinir y dechreuad i’r 7fed neu’r 8fed ganrif, pan achubodd Melangell ysgyfarnog rhag helfa Brochwel o Bowys, a’r stori ar ffris y groglen o’r 15fed ganrif; mynwent gron; eglwys garreg gan Rhirid Flaidd (m. 1189) mae’n debyg; cofnodwyd yn 1254; pererindod i’r greirfa Normanaidd o 1160–70; chwalwyd adeg y Diwygiad; cell y bedd 1751; adferwyd 1876–7 ac 1989–92, pan ailgodwyd y greirfa yn y gangell, tua 3 m o uchder ar chwe cholofn Romanésg; y Credo, y Deg Gorchymyn a Gweddi’r Arglwydd yn Gymraeg, 1791; Gradd I, â’r greirfa Romanésg hynaf sydd ar ôl yng ngogledd Ewrop.",
         url=_CR + "7634"),
    _src("oc-mel-church", "St Melangell’s", "Eglwys Melangell", "The Shrine Church of Saint Melangell", "St Melangell’s Church, Pennant Melangell", "Eglwys Santes Melangell, Pennant Melangell",
         "One of the loveliest small churches in Britain and one of the most remote, deep in the Berwyn mountains; a Christian church here for over 1,200 years; a round churchyard, with Bronze Age burial pits dated to 1000–1500 BC, ringed by four yew trees certified to be around two thousand years old; Pennant means ‘head of the stream’; a fifteenth-century oak screen carved with oak and vine leaves, roses, a green man and the story of Melangell; the shrine of about 1160–70 ordered to be demolished in 1561, its stones built into the lychgate and walls and rebuilt in the chancel in 1989; bones of a woman about five feet tall, found under the cell y bedd in 1958, placed in the shrine; a fourteenth-century figure of Melangell with two hares; open daily for prayer and worship.",
         "Un o eglwysi bach harddaf Prydain, yn ddwfn ym mynyddoedd y Berwyn; eglwys Gristnogol yma ers dros 1,200 o flynyddoedd; mynwent gron â phyllau claddu o’r Oes Efydd a phedair ywen tua dwy fil oed; croglen dderw o’r 15fed ganrif â stori Melangell; gorchmynnwyd chwalu’r greirfa yn 1561, a’i hailgodi yn 1989; esgyrn gwraig tua phum troedfedd yn y greirfa; delw o Felangell â dwy ysgyfarnog; ar agor bob dydd.",
         url="https://stmelangell.org/the-shrine-church-of-saint-melangell/"),
])

REFS = {
 "old-churches": dict(dwb=["teilo", "melangell"], items=[
   (_B, "Richard Suggett", "Painted Temples: Wallpaintings and Rood-screens in Welsh Churches, 1200–1800 / Temlau Peintiedig", "Royal Commission on the Ancient and Historical Monuments of Wales, 2021",
    "The great bilingual book on the painted walls and screens of Welsh churches, St Teilo’s among them.", "Y llyfr dwyieithog mawr am furiau a chroglenni wedi’u peintio yn eglwysi Cymru, gan gynnwys eglwys Sant Teilo."),
   (_W, "Amgueddfa Cymru", "St Teilo’s Church", "museum.wales",
    "The medieval church rebuilt at St Fagans.", "Yr eglwys ganoloesol a ailgodwyd yn Sain Ffagan.",
    "https://museum.wales/stfagans/buildings/st_teilos_church/"),
   (_W, "Cadw", "Rug Chapel", "cadw.gov.wales",
    "When to visit Rug Chapel, and its story.", "Pryd i ymweld â Chapel y Rug, a’i hanes.",
    "https://cadw.gov.wales/visit/places-to-visit/rug-chapel"),
   (_W, "Cadw", "Llangar Old Parish Church", "cadw.gov.wales",
    "When to visit Llangar, and what is inside.", "Pryd i ymweld â Llangar, a beth sydd y tu mewn.",
    "https://cadw.gov.wales/visit/places-to-visit/llangar-old-parish-church"),
   (_W, "St Melangell’s Church", "The Shrine Church of Saint Melangell", "stmelangell.org",
    "The shrine church’s own guide to its yews, screen and shrine.", "Canllaw’r eglwys ei hun i’w hywennod, ei chroglen a’i chreirfa.",
    "https://stmelangell.org/the-shrine-church-of-saint-melangell/"),
 ]),
}
