# Wool, flannel and the looms of Wales: from the border markets to mail order: the long read on the Welsh woollen trade
# (story-wool-and-the-looms.html, at /en/long-reads/wool-and-the-looms and, with a Welsh name of its own,
# /cy/erthyglau/gwlan-gwlanen-a-r-gwyddiau: CY_NAMES in src/routes.py), its pictures, sources and reading list, a new
# person page (J. Geraint Jenkins), two new places on the map (the National Wool Museum at Dre-fach Felindre and the
# Newtown Textile Museum) and three new timeline events (the Llanidloes rising 1839, the mills of the west in the 1890s,
# the National Wool Museum 1976). Pryce Pryce-Jones already had a full page, and his mail order already had its
# timeline event ("Mail order is born", 1861); both are linked, not repeated. Fuller pages: person_long_industrial_j.py,
# place_long_industrial_e.py, event_long_industrial_f.py.
# Ifan's draft (written with another AI tool) of 19 November 2026.
#
# Checked against the sources, 19 November 2026, and corrected where the record differs (Ifan was told each one):
#  - Pryce Jones was born at Newtown (Llanllwchaiarn), not Welshpool (Dictionary of Welsh Biography; Newtown Town
#    Council). He opened his own shop in Broad Street in 1859 and posted his first flannel patterns on 3 October 1859;
#    his first catalogue was 1861. The Royal Welsh Warehouse opened in 1879 (3 October), not 1859.
#  - Parcel post: the Post Office Parcels Act was 1882 (Pryce Jones advised the government) and the service began on
#    1 August 1883 (National Archives).
#  - The National Wool Museum: founded in 1976 (Meic Stephens's obituary of J. Geraint Jenkins); its present name and
#    home in the Cambrian Mills are from Amgueddfa Cymru. The draft's "former Cambrian Mill opens in 1976" is not said.
#  - Llanidloes, 30 April 1839: men arrested by London policemen were freed from the Trewythen Arms (The Spectator,
#    4 May 1839); the town was held for about a week (Hwb). Added: the first Chartist meeting in Wales, Newtown 1838.
#  - The border trade: the Shrewsbury Drapers bought Welsh cloth at Oswestry, where the staple was until 1620. The
#    draft's "laws and guild rules ... sparking friction" is left out (no source in hand).
#  - The 1890s: "over 250 woollen factories in west Wales, 23 in and around Dre-fach Felindre" (Amgueddfa Cymru), not
#    "hundreds of mills across West and Mid Wales". The First World War orders and the closures after it are added.
#  - The draft's "debate" section (Newtown as 'the Leeds of Wales' or not; continuity or break) is not used as a debate:
#    the long read tells what happened. The nickname is recorded (Cadw); Coflein's note that Newtown competed with
#    factory towns such as Rochdale is used.
#  - Map: the National Wool Museum is at 52.0283 N, 4.3929 W (as on the site's visit planner), not 52.033 N, 4.357 W;
#    the Newtown Textile Museum at 52.5182 N, 3.3166 W (Visit Wales). Llanidloes already has its town page.
#  - Welsh address: the draft's /cy/darlleniadau-hir/gwlan-flwannel-a-r-gwyddau is not good Welsh and Welsh long reads
#    live under /cy/erthyglau/, so the page is /cy/erthyglau/gwlan-gwlanen-a-r-gwyddiau.
#  - J. Geraint Jenkins has no Dictionary of Welsh Biography entry yet, so his page has no DWB link.
#  - No audio until the weekly recording; the "Read by Ada" line comes with it.
# Sources read through the PC (Remote Control round, 19 November 2026, _work\wool\): The Independent's obituary of
# J. Geraint Jenkins, the DWB on Pryce-Jones, Amgueddfa Cymru's pages on Dre-fach Felindre, the woollen industry, the
# National Wool Museum and Esgair Moel, Coflein on Newtown, The Spectator of 4 May 1839, Visit Wales on the Newtown
# Textile Museum, Newtown Town Council's heritage trail. Pictures: Wikimedia Commons, November 2026.

from wool_en import P as _EN
from wool_cy import P as _CY
from refs import P as _O, B as _B, W as _W

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "sewing": _f("Pryce Jones, Newtown (1496788).jpg", "Geoff Charles, National Library of Wales", _SA4,
                 "Women at work at their sewing machines in the Pryce Jones factory, Newtown, photographed by Geoff Charles",
                 "Menywod wrth eu peiriannau gwnïo yn ffatri Pryce Jones, y Drenewydd, ffotograff gan Geoff Charles", 1280, 954),
    "newtown": _f("Newtown, Wales.jpg", "artq55", _SA2,
                  "The heart of Newtown, Y Drenewydd, the flannel town that was called ‘the Leeds of Wales’",
                  "Calon y Drenewydd, y dref wlanen a elwid yn ‘Leeds Cymru’", 1024, 682),
    "station": _f("Royal Welsh Warehouse from Newtown station - geograph.org.uk - 4448749.jpg", "N Chadwick", _SA2,
                  "The Royal Welsh Warehouse seen from Newtown station: Pryce Jones built it beside the railway that carried his parcels",
                  "Warws Brenhinol Cymru o orsaf y Drenewydd: fe’i cododd Pryce Jones ger y rheilffordd a gludai ei barseli", 640, 426),
    "warehouse": _f("Royal Welsh Warehouse, Newtown - geograph.org.uk - 661990.jpg", "Penny Mayes", _SA2,
                    "The Royal Welsh Warehouse, opened in 1879 and added to in stages, still the tallest building in Newtown",
                    "Warws Brenhinol Cymru, a agorwyd yn 1879 ac a helaethwyd fesul cam, adeilad talaf y Drenewydd o hyd", 640, 480),
    "cambrian-mills": _f("National Wool Museum, Drefach - geograph.org.uk - 6282231.jpg", "M J Roscoe", _SA2,
                         "Amgueddfa Wlân Cymru, the National Wool Museum, in the old Cambrian Mills at Dre-fach Felindre",
                         "Amgueddfa Wlân Cymru yn hen Felinau Cambrian, Dre-fach Felindre", 5184, 3456),
}
# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): Geoff Charles's machinists at Pryce Jones.
TOP = FIGS["sewing"][0]
TOP_CREDIT = FIGS["sewing"][1:6]

STORY = dict(id="wool-and-the-looms", era="industrial", art="terrace", mins=11, figs=FIGS,
  people=["pryce-pryce-jones", "j-geraint-jenkins", "robert-owen"],
  places=["wool-museum", "newtown-textile-museum"],
  events=["The Llanidloes rising", "Mail order is born", "The mills of the west", "The National Wool Museum is founded"],
  links=[("person-pryce-pryce-jones.html", "Sir Pryce Pryce-Jones, who invented mail order", "Syr Pryce Pryce-Jones, a ddyfeisiodd archebu drwy’r post"),
         ("person-j-geraint-jenkins.html", "J. Geraint Jenkins, historian of the woollen mills", "J. Geraint Jenkins, hanesydd y melinau gwlân"),
         ("place-wool-museum.html", "The National Wool Museum, Dre-fach Felindre", "Amgueddfa Wlân Cymru, Dre-fach Felindre"),
         ("place-newtown-textile-museum.html", "The Newtown Textile Museum", "Amgueddfa Decstilau’r Drenewydd"),
         ("town-newtown.html", "Newtown", "Y Drenewydd"),
         ("town-llanidloes.html", "Llanidloes", "Llanidloes"),
         ("event-the-llanidloes-rising.html", "The Llanidloes rising, 1839", "Gwrthryfel Llanidloes, 1839"),
         ("story-merthyr-rising.html", "Iron, Power and Protest: Merthyr and the Rising of 1831", "Haearn, Grym a Phrotest: Merthyr a Gwrthryfel 1831"),
         ("story-rebecca-riots.html", "Rebecca’s Roads: Land, Tolls and Rural Revolt", "Ffyrdd Beca: Tir, Tollau a Gwrthryfel Cefn Gwlad"),
         ("story-industry.html", "How Wales moved the world: the industrial revolution", "Sut y symudodd Cymru’r byd: y chwyldro diwydiannol")],
  en="Wool, flannel and the looms of Wales: from the border markets to mail order",
  cy="Gwlân, gwlanen a gwyddiau Cymru: o farchnadoedd y ffin i archebu drwy’r post",
  sumEn="For centuries the wool of the Welsh hills was spun and woven at the fireside; then Newtown became ‘the Leeds of Wales’, Pryce Jones sent its flannel round the world by post, and the mills of the Teifi clothed the coalfield.",
  sumCy="Am ganrifoedd cafodd gwlân bryniau Cymru ei nyddu a’i wehyddu wrth y tân; yna daeth y Drenewydd yn ‘Leeds Cymru’, anfonodd Pryce Jones ei gwlanen o amgylch y byd drwy’r post, a dilladodd melinau Teifi’r maes glo.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- the person (people2.py adds PEOPLE; the fuller page is
# in src/person_long_industrial_j.py)
from people2a import P as _P
PEOPLE = [
 _P("j-geraint-jenkins", "modern", "1929–2009", "J. Geraint Jenkins", "J. Geraint Jenkins", "Historian of the woollen mills and the sea", "Hanesydd y melinau gwlân a’r môr", "", "learning",
    "Curator, folk-life scholar and maritime historian from Llangrannog, whose book The Welsh Woollen Industry (1969) is still the first word on the subject, and whose work led to the National Wool Museum.",
    "Curadur, ysgolhaig bywyd gwerin a hanesydd morwrol o Langrannog, y mae ei lyfr The Welsh Woollen Industry (1969) yn air cyntaf ar y pwnc o hyd, ac a arweiniodd ei waith at Amgueddfa Wlân Cymru.",
    ["J. Geraint Jenkins was born into a seafaring family at Llangrannog in 1929. He came to the Welsh Folk Museum at St Fagans in 1960, set craftsmen to work in its grounds, and studied the woollen mills of west Wales, publishing The Welsh Woollen Industry in 1969.",
     "His work led to the founding of the National Wool Museum at Dre-fach Felindre in 1976. He was curator of the Welsh Industrial and Maritime Museum and then of the Welsh Folk Museum, wrote more than fifty books, and died in 2009."],
    ["Ganed J. Geraint Jenkins i deulu morwrol yn Llangrannog yn 1929. Daeth i Amgueddfa Werin Cymru yn Sain Ffagan yn 1960, rhoddodd grefftwyr i weithio ar ei thir, ac astudiodd felinau gwlân gorllewin Cymru, gan gyhoeddi The Welsh Woollen Industry yn 1969.",
     "Arweiniodd ei waith at sefydlu Amgueddfa Wlân Cymru yn Nre-fach Felindre yn 1976. Bu’n guradur Amgueddfa Diwydiant a Môr Cymru ac yna Amgueddfa Werin Cymru, ysgrifennodd fwy na hanner cant o lyfrau, a bu farw yn 2009."]),
]

# ---------------------------------------------------------------- the map (places3.py adds these with its P())
# (id, en, cy, era, lat, lon, year, ill, wiki, dEn, dCy)
PLACES = [
 ("wool-museum", "The National Wool Museum, Dre-fach Felindre", "Amgueddfa Wlân Cymru, Dre-fach Felindre", "industrial", 52.0283, -4.3929, "1976", "wheel", "",
  "Amgueddfa Wlân Cymru, in the old Cambrian Mills in the Teifi valley, at the heart of ‘the Huddersfield of Wales’, where 23 woollen mills worked in the 1890s; historic machines, weavers at work and the national collection of Welsh blankets.",
  "Amgueddfa Wlân Cymru, yn hen Felinau Cambrian yn nyffryn Teifi, yng nghanol ‘Huddersfield Cymru’, lle gweithiai 23 o felinau gwlân yn y 1890au; peiriannau hanesyddol, gwehyddion wrth eu gwaith a chasgliad cenedlaethol blancedi Cymru."),
 ("newtown-textile-museum", "The Newtown Textile Museum", "Amgueddfa Decstilau’r Drenewydd", "industrial", 52.5182, -3.3166, "1830s", "wheel", "",
  "An early nineteenth-century weaving shop on Commercial Street, Newtown, with six family homes below and two loom floors above: the story of ‘the Leeds of Wales’, of flannel and of Pryce Jones.",
  "Gweithdy gwehyddu o ddechrau’r bedwaredd ganrif ar bymtheg ar Commercial Street, y Drenewydd, â chwe chartref teulu islaw a dau lawr gwŷdd uwchben: hanes ‘Leeds Cymru’, y wlanen a Pryce Jones."),
]

# ---------------------------------------------------------------- the timeline (data.py adds EVENTS; the fuller pages are
# in src/event_long_industrial_f.py). (age, year, circa, end year, "MM-DD", title EN, title CY, short EN, short CY, key,
# place, Wikipedia title)
EVENTS = [
 ("industrial", 1839, 0, 0, "04-30", "The Llanidloes rising", "Gwrthryfel Llanidloes",
  "In the flannel town of Llanidloes a Chartist crowd frees men arrested by London policemen from the Trewythen Arms, and holds the town for about a week.",
  "Yn nhref wlanen Llanidloes mae tyrfa o Siartwyr yn rhyddhau dynion a arestiwyd gan blismyn o Lundain o’r Trewythen Arms, ac yn dal y dref am ryw wythnos.",
  0, "", ""),
 ("industrial", 1895, 1, 0, "", "The mills of the west", "Melinau’r gorllewin",
  "Over 250 woollen factories work in west Wales, 23 of them in and around Dre-fach Felindre, ‘the Huddersfield of Wales’, making flannel for the coalfield.",
  "Mae dros 250 o ffatrïoedd gwlân yn gweithio yng ngorllewin Cymru, 23 ohonynt yn Nre-fach Felindre a’r cylch, ‘Huddersfield Cymru’, yn gwneud gwlanen i’r maes glo.",
  0, "wool-museum", ""),
 ("modern", 1976, 0, 0, "", "The National Wool Museum is founded", "Sefydlu Amgueddfa Wlân Cymru",
  "A museum of the Welsh woollen industry is founded at Dre-fach Felindre in the Teifi valley, after the research of J. Geraint Jenkins of St Fagans.",
  "Sefydlir amgueddfa i ddiwydiant gwlân Cymru yn Nre-fach Felindre yn nyffryn Teifi, wedi ymchwil J. Geraint Jenkins o Sain Ffagan.",
  0, "wool-museum", ""),
]

# ---------------------------------------------------------------- reading list
JENKINS_WOOL = (_B, "J. Geraint Jenkins", "The Welsh Woollen Industry", "National Museum of Wales, Welsh Folk Museum, Cardiff, 1969",
                "The great study of the Welsh woollen mills, their machines, their people and their markets: still the first book to read.",
                "Yr astudiaeth fawr o felinau gwlân Cymru, eu peiriannau, eu pobl a’u marchnadoedd: y llyfr cyntaf i’w ddarllen o hyd.")
REFS = {
 "wool-and-the-looms": dict(dwb=["pryce-pryce-jones", "robert-owen"], items=[
   (_O, "The Spectator", "At Llanidloes, in Montgomeryshire", "The Spectator, 4 May 1839, page 7",
    "The report of the week: the arrests, the rescue at the Trewythen Arms and the yeomanry sent from Shrewsbury.",
    "Adroddiad yr wythnos: yr arestio, yr achub yn y Trewythen Arms a’r iwmyn a anfonwyd o’r Amwythig.",
    "https://archive.spectator.co.uk/article/4th-may-1839/7/at-llanidloes-in-montgomeryshire-several-persons-c"),
   (_O, "National Library of Wales", "Pryce Jones of Newtown (NLW ex 1794)", "Aberystwyth",
    "A file of papers on Pryce Jones and his Newtown business.", "Ffeil o bapurau am Pryce Jones a’i fusnes yn y Drenewydd."),
   JENKINS_WOOL,
   (_B, "J. Geraint Jenkins", "Life and Tradition in Rural Wales", "J. M. Dent, London, 1976",
    "The crafts and ways of the Welsh countryside, from the fulling mill to the coracle.",
    "Crefftau a ffyrdd cefn gwlad Cymru, o’r pandy i’r cwrwgl."),
   (_W, "Amgueddfa Cymru – Museum Wales", "Dre-fach Felindre and the Woollen Industry", "museum.wales",
    "The mill village of the Teifi: its 23 mills, its choirs and bands, the strike of 1889 and the First World War.",
    "Pentref melinau Teifi: ei 23 melin, ei gorau a’i fandiau, streic 1889 a’r Rhyfel Byd Cyntaf.",
    "https://museum.wales/blog/2126/Dre-fach-Felindre-and-the-Woollen-Industry-/"),
   (_W, "Amgueddfa Cymru – Museum Wales", "Researching the Welsh woollen industry", "museum.wales",
    "Where to begin: the National Wool Museum’s guide to the books, archives and working mills of Wales.",
    "Ble i ddechrau: canllaw Amgueddfa Wlân Cymru i lyfrau, archifau a melinau gweithio Cymru.",
    "https://museum.wales/curatorial/industry/resources/woollen-industry/"),
   (_W, "Coflein", "Newtown (NPRN 33188)", "Royal Commission on the Ancient and Historical Monuments of Wales",
    "The town of the handloom weavers, the Flannel Exchange, the first Chartist meeting in Wales and Pryce Jones.",
    "Tref y gwehyddion llaw, y Gyfnewidfa Wlanen, y cyfarfod Siartaidd cyntaf yng Nghymru a Pryce Jones.",
    "https://coflein.gov.uk/en/site/33188"),
 ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_MW = ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru")
CITES = dict([
    _src("wl-mw-drefach", "Amgueddfa Cymru", "Amgueddfa Cymru", "Dre-fach Felindre and the Woollen Industry", *_MW,
         "The mills made shirts, underwear and blankets, which were particularly popular with the workers of the south Wales coalfield; by the 1890s there were over 250 woollen factories in west Wales, with 23 in Dre-fach Felindre and the surrounding area; the Bargoed Teifi choir took first prize at the Carmarthen National Eisteddfod in 1911; in the First World War soldiers’ uniforms were made of flannel and the mills worked twenty-four hours a day on War Office orders; their decline after the war left many unemployed and forced families to leave.",
         "Gwnâi’r melinau grysau, dillad isaf a blancedi, a oedd yn boblogaidd iawn gyda gweithwyr maes glo’r de; erbyn y 1890au roedd dros 250 o ffatrïoedd gwlân yng ngorllewin Cymru, gyda 23 yn Nre-fach Felindre a’r cylch; enillodd côr Bargod Teifi’r wobr gyntaf yn Eisteddfod Genedlaethol Caerfyrddin yn 1911; yn y Rhyfel Byd Cyntaf gwnaed lifrai milwyr o wlanen a gweithiai’r melinau bedair awr ar hugain y dydd ar archebion y Swyddfa Ryfel; gadawodd eu dirywiad wedi’r rhyfel lawer yn ddi-waith a gorfodi teuluoedd i adael.",
         url="https://museum.wales/blog/2126/Dre-fach-Felindre-and-the-Woollen-Industry-/"),
    _src("wl-mw-wool", "Amgueddfa Cymru", "Amgueddfa Cymru", "National Wool Museum: What’s Here", *_MW,
         "Wool was historically the most important and widespread of Wales’s industries; Dre-fach Felindre in the Teifi valley was once the centre of a thriving woollen industry, nicknamed ‘the Huddersfield of Wales’; the museum is in the former Cambrian Mills, where shirts, shawls, blankets, bedcovers, stockings and socks were made; historic machinery and demonstrations from fleece to fabric.",
         "Gwlân oedd y pwysicaf a’r mwyaf eang o ddiwydiannau Cymru; bu Dre-fach Felindre yn nyffryn Teifi yn ganolfan diwydiant gwlân ffyniannus, a’i llysenw oedd ‘Huddersfield Cymru’; mae’r amgueddfa yn hen Felinau Cambrian, lle gwnaed crysau, siolau, blancedi, cwrlidau, hosanau a sanau; peiriannau hanesyddol ac arddangosiadau o’r cnu i’r brethyn.",
         url="https://museum.wales/wool/about/"),
    _src("wl-mw-research", "Amgueddfa Cymru", "Amgueddfa Cymru", "Researching the Welsh woollen industry", *_MW,
         "The National Wool Museum is housed in the former Cambrian Mills: four Grade II listed mill buildings, historic textile machinery, a textile collection and an archive; the main source of information on the Welsh woollen industry is The Welsh Woollen Industry by J. Geraint Jenkins (Cardiff, 1969).",
         "Mae Amgueddfa Wlân Cymru yn hen Felinau Cambrian: pedwar adeilad melin rhestredig Gradd II, peiriannau tecstilau hanesyddol, casgliad tecstilau ac archif; prif ffynhonnell gwybodaeth am ddiwydiant gwlân Cymru yw The Welsh Woollen Industry gan J. Geraint Jenkins (Caerdydd, 1969).",
         url="https://museum.wales/curatorial/industry/resources/woollen-industry/"),
    _src("wl-mw-esgair", "Amgueddfa Cymru", "Amgueddfa Cymru", "Esgair Moel Woollen Mill", *_MW,
         "Built in 1760 near Llanwrtyd, moved to St Fagans in 1949 and opened to the public in 1952; still a working mill, where the museum’s weaver washes, dyes, combs, spins and weaves the wool; Isaac Williams was its weaver from 1880 to 1932, making carthenni, shawls and flannel; the word flannel most likely comes from the Welsh gwlanen, and the miners of south Wales wore flannel shirts because they did not turn clammy and cold in the wet.",
         "Fe’i codwyd yn 1760 ger Llanwrtyd, fe’i symudwyd i Sain Ffagan yn 1949 a’i hagor i’r cyhoedd yn 1952; mae’n felin weithio o hyd, lle mae gwehydd yr amgueddfa yn golchi, lliwio, cribo, nyddu a gwehyddu’r gwlân; Isaac Williams oedd ei gwehydd o 1880 hyd 1932, yn gwneud carthenni, siolau a gwlanen; daw’r gair flannel, yn fwyaf tebyg, o’r Gymraeg gwlanen, a gwisgai glowyr y de grysau gwlanen am nad aent yn llaith ac oer yn y gwlybaniaeth.",
         url="https://museum.wales/stfagans/buildings/woollen_mill/"),
    _src("wl-indep-jenkins", "The Independent, 2009", "The Independent, 2009", "J. Geraint Jenkins: Maritime historian and authority on rural crafts",
         "Meic Stephens, The Independent, 24 September 2009", "Meic Stephens, The Independent, 24 Medi 2009",
         "Born at Llangrannog, Cardiganshire, on 4 January 1929, into a seafaring family; graduated at Aberystwyth in 1950; assistant keeper at the Museum of English Rural Life, Reading, from 1953; assistant keeper at the Welsh Folk Museum, St Fagans, from 1960, Keeper of Material Culture from 1969; his interest in the woollen mills of west Wales resulted in The Welsh Woollen Industry (1969) and led in 1976 to the establishment of the National Wool Museum at Drefach Felindre; curator of the Welsh Industrial and Maritime Museum and then of the Welsh Folk Museum (1987–91); more than fifty books; High Sheriff in 1994 and chairman of Ceredigion County Council 2002–03; died at Carmarthen on 15 August 2009.",
         "Ganed yn Llangrannog, Sir Aberteifi, ar 4 Ionawr 1929, i deulu morwrol; graddiodd yn Aberystwyth yn 1950; ceidwad cynorthwyol yn Amgueddfa Bywyd Gwledig Lloegr, Reading, o 1953; ceidwad cynorthwyol yn Amgueddfa Werin Cymru, Sain Ffagan, o 1960, Ceidwad Diwylliant Materol o 1969; arweiniodd ei ddiddordeb ym melinau gwlân gorllewin Cymru at The Welsh Woollen Industry (1969) ac yn 1976 at sefydlu Amgueddfa Wlân Cymru yn Nre-fach Felindre; curadur Amgueddfa Diwydiant a Môr Cymru ac yna Amgueddfa Werin Cymru (1987–91); mwy na hanner cant o lyfrau; Uchel Siryf yn 1994 a chadeirydd Cyngor Sir Ceredigion 2002–03; bu farw yng Nghaerfyrddin ar 15 Awst 2009.",
         url="https://www.independent.co.uk/news/obituaries/j-geraint-jenkins-maritime-historian-and-authority-on-rural-crafts-1792723.html"),
    _src("wl-ntc-ppj", "Newtown Town Council", "Cyngor Tref y Drenewydd", "Sir Pryce-Jones (1834–1920)",
         "Newtown and Llanllwchaiarn Town Council, Newtown heritage trail", "Cyngor Tref y Drenewydd a Llanllwchaearn, llwybr treftadaeth y Drenewydd",
         "Born at Llanllwchaiarn, Newtown, in 1834; apprenticed at Mr Davies’s draper’s shop in Broad Street; opened his own draper’s shop in Broad Street in 1859; on 3 October 1859 he posted his first flannel swatches to customers by penny post; on 3 October 1879 he opened the Royal Welsh Warehouse next to Newtown railway station; knighted in 1887.",
         "Ganed yn Llanllwchaearn, y Drenewydd, yn 1834; prentis yn siop ddillad Mr Davies yn Broad Street; agorodd ei siop ddillad ei hun yn Broad Street yn 1859; ar 3 Hydref 1859 postiodd ei samplau gwlanen cyntaf at gwsmeriaid drwy’r post ceiniog; ar 3 Hydref 1879 agorodd Warws Brenhinol Cymru ger gorsaf reilffordd y Drenewydd; fe’i hurddwyd yn farchog yn 1887.",
         url="https://newtown.org.uk/discover-newtown/newtown-heritage-trail/sir-pryce-jones"),
    _src("wl-ntm", "Visit Wales", "Croeso Cymru", "Newtown Textile Museum", "Visit Wales", "Croeso Cymru",
         "At 5–7 Commercial Street, Newtown, SY16 2BL: a typical early nineteenth-century weaving shop, originally six back-to-back cottages on the two lower floors, each housing a family, with two loom floors running the length of the building above; it shows the process from fleece to flannel, the history of the woollen industry in Newtown, and local businesses including Pryce Jones; closed in winter.",
         "Yn 5–7 Commercial Street, y Drenewydd, SY16 2BL: gweithdy gwehyddu nodweddiadol o ddechrau’r bedwaredd ganrif ar bymtheg, chwe bwthyn cefn-wrth-gefn yn wreiddiol ar y ddau lawr isaf, pob un yn gartref i deulu, a dau lawr gwŷdd yn rhedeg ar hyd yr adeilad uwchben; mae’n dangos y broses o’r cnu i’r wlanen, hanes diwydiant gwlân y Drenewydd, a busnesau lleol gan gynnwys Pryce Jones; ar gau yn y gaeaf.",
         url="https://www.visitwales.com/attraction/museum/newtown-textile-museum-551661"),
    _src("wl-spectator-1839", "The Spectator, 1839", "The Spectator, 1839", "At Llanidloes, in Montgomeryshire",
         "The Spectator, 4 May 1839, page 7", "The Spectator, 4 Mai 1839, tudalen 7",
         "Several men of Llanidloes were arrested by policemen sent from London at the magistrates’ request; a large body armed with pikes and guns went to the Trewythen Arms, where the prisoners had been taken, broke open the doors and windows, beat the policemen and rescued the prisoners; Lord Clive sent the South Shropshire Yeomanry to the town.",
         "Arestiwyd sawl dyn o Lanidloes gan blismyn a anfonwyd o Lundain ar gais yr ynadon; aeth tyrfa fawr â phicellau a gynnau at y Trewythen Arms, lle cedwid y carcharorion, torri’r drysau a’r ffenestri, curo’r plismyn ac achub y carcharorion; anfonodd yr Arglwydd Clive Iwmyn De Swydd Amwythig i’r dref.",
         url="https://archive.spectator.co.uk/article/4th-may-1839/7/at-llanidloes-in-montgomeryshire-several-persons-c"),
    _src("wl-hwb-chartism", "Hwb", "Hwb", "Chartism: the Newport Rising", "Hwb, Welsh Government", "Hwb, Llywodraeth Cymru",
         "When Parliament rejected the Chartist petition there was rioting across Britain; at Llanidloes the local Chartists took control of the town for about a week.",
         "Pan wrthododd y Senedd ddeiseb y Siartwyr bu terfysg ar draws Prydain; yn Llanidloes cymerodd y Siartwyr lleol reolaeth ar y dref am ryw wythnos.",
         url="https://web.archive.org/web/20251207001047/https://resources.hwb.gov.wales/VTC/chartism/eng/NewportRising/default.htm"),
    _src("wl-drapers", "Shrewsbury Drapers", "Drapers yr Amwythig", "Our History", "The Shrewsbury Drapers Company", "Cwmni Drapers yr Amwythig",
         "The staple, the official trading centre for woollen cloth, was at Oswestry, sixteen miles north-west of Shrewsbury, until it was moved to Shrewsbury in 1620; the Drapers bought cloth at the weekly market in Oswestry and, back in Shrewsbury, put it out to shearmen to be finished.",
         "Roedd y stapl, man masnachu swyddogol brethyn gwlân, yng Nghroesoswallt, un filltir ar bymtheg i’r gogledd-orllewin o’r Amwythig, nes ei symud i’r Amwythig yn 1620; prynai’r Drapers frethyn ym marchnad wythnosol Croesoswallt ac, yn ôl yn yr Amwythig, ei roi i gneifwyr i’w orffen.",
         url="https://www.shrewsburydrapers.org.uk/about-us/our-history/"),
    _src("wl-drapers-day", "Shropshire Council, 2011", "Cyngor Swydd Amwythig, 2011", "Discovering the history of Shrewsbury’s drapers",
         "Shropshire Council newsroom, 14 September 2011", "Ystafell newyddion Cyngor Swydd Amwythig, 14 Medi 2011",
         "The Shrewsbury Drapers, founded as a guild by royal charter in 1462, and the importance of the cloth trade to the town; tea with the Master of the Drapers Company in Drapers Hall.",
         "Drapers yr Amwythig, a sefydlwyd yn urdd drwy siarter frenhinol yn 1462, a phwysigrwydd y fasnach frethyn i’r dref; te gyda Meistr Cwmni’r Drapers yn Neuadd y Drapers.",
         url="https://newsroom.shropshire.gov.uk/2011/09/discovering-the-history-of-shrewsbury%E2%80%99s-drapers"),
    _src("wl-tna-parcels", "The National Archives", "Yr Archifau Gwladol", "Post Office: Inland Parcel Post",
         "The National Archives, catalogue", "Yr Archifau Gwladol, catalog",
         "The Inland Parcel Post came into operation on 1 August 1883, under the Act of 1882; from 12 August 1884 the service was known as the Parcels Post.",
         "Daeth y Post Parseli mewndirol i rym ar 1 Awst 1883, dan Ddeddf 1882; o 12 Awst 1884 galwyd y gwasanaeth yn Parcels Post.",
         url="https://beta.nationalarchives.gov.uk/catalogue/id/C11755"),
])
