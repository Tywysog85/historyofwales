# Long read: the ironworkers' terraces (Stack Square, Blaenavon, and Rhyd-y-car, Merthyr, now at St Fagans) and the
# first homes of industrial Wales. Batch 3 of the historic buildings section Ifan asked for on 17 November 2026.
# Read for it (through tools/text_research_in.json, 17 Nov): Museum Wales's Rhyd-y-car teachers' sheet and its
# "Living at Rhyd-y-car" page, Coflein 20853 and Cadw listing 15299 (Stack Square), Cadw's booklet on the Blaenavon
# cottages and company shop (Charles Kightly), and Cadw's Industrial Workers' Housing in Wales (2005).
# Coflein dates the stack in Stack Square 1853, Cadw 1860: both kept. Porth y Nant was a granite quarry village
# (Cadw's caption), so it is named as such in the slate paragraph. Left out: Archibald Hood's houses at Llwynypia
# (the booklet's sentence is cut off in the PDF text).
from refs import B as _B, W as _W

_C = "https://creativecommons.org/licenses/"
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


TOP = "Gardens, Rhyd-y-car Terrace, St Fagans National History Museum (geograph 5492681).jpg"
TOP_CREDIT = ("M J Roscoe", _SA2[0], _SA2[1],
              "The Rhyd-y-car terrace from Merthyr Tydfil, built about 1795–1800 for Richard Crawshay’s workers, with its gardens at St Fagans",
              "Teras Rhyd-y-car o Ferthyr Tudful, a godwyd tua 1795–1800 i weithwyr Richard Crawshay, a’i erddi yn Sain Ffagan")

FIGS = {
    "stack": _f("Stack Square, Blaenavon Ironworks - geograph.org.uk - 5099632.jpg", "M J Roscoe", _SA2,
                "Stack Square at Blaenavon Ironworks, built in 1789–92 for the key workers of the ironworks",
                "Stack Square yng Ngwaith Haearn Blaenafon, a godwyd yn 1789–92 i weithwyr allweddol y gwaith", 5179, 3451),
    "engine": _f("Engine Row, Stack Square, Blaenavon Ironworks - geograph.org.uk - 5130032.jpg", "M J Roscoe", _SA2,
                 "Engine Row, the south side of Stack Square, where two houses are furnished as in 1790 and 1841",
                 "Engine Row, ochr ddeheuol Stack Square, lle mae dau dŷ wedi’u dodrefnu fel yn 1790 ac 1841", 5184, 3456),
    "rhyd": _f("Bythynnod Rhyd-y-car (Gorff. 2009).JPG", "Cymrodor", ("CC BY-SA 3.0", _C + "by-sa/3.0"),
               "The Rhyd-y-car cottages at St Fagans: six houses, each furnished for a different year from 1805 to 1985",
               "Bythynnod Rhyd-y-car yn Sain Ffagan: chwe thŷ, pob un wedi’i ddodrefnu ar gyfer blwyddyn wahanol o 1805 i 1985", 3648, 2736),
    "rhydfront": _f("Rhyd-y-Car Terrace Houses, St Fagans National History Museum (geograph 5692436).jpg", "Robin Drayton", _SA2,
                    "Smoke rises from the chimneys of Rhyd-y-car, with the gardens the families worked in front",
                    "Mwg yn codi o simneiau Rhyd-y-car, a’r gerddi a weithiai’r teuluoedd o’u blaen", 1024, 683),
}

from terraces_en import P as _EN  # noqa: E402
from terraces_cy import P as _CY  # noqa: E402

STORY = dict(id="terraces", era="industrial", art="terrace", mins=10, figs=FIGS,
  people=["joseph-parry", "william-crawshay-ii", "lloyd-george"],
  places=["blaenavon", "merthyr", "stfagans"],
  events=["Cyfarthfa", "Iron at Merthyr"],
  links=[("place-blaenavon.html", "Blaenavon, the ironworks and Stack Square", "Blaenafon, y gwaith haearn a Stack Square"),
         ("place-merthyr.html", "Merthyr Tydfil, where Rhyd-y-car was built", "Merthyr Tudful, lle codwyd Rhyd-y-car"),
         ("place-stfagans.html", "St Fagans, where Rhyd-y-car stands today", "Sain Ffagan, lle saif Rhyd-y-car heddiw"),
         ("story-merthyr-rising.html", "Iron, Power and Protest: the Merthyr Rising", "Haearn, Grym a Phrotest: Gwrthryfel Merthyr"),
         ("story-industry.html", "The story of industrial Wales", "Hanes y Gymru ddiwydiannol"),
         ("story-cottages.html", "Cottages of Wales: the croglofft and the tŷ unnos", "Bythynnod Cymru: y groglofft a’r tŷ unnos"),
         ("topic-buildings.html", "Houses and buildings of Wales: all the pages", "Tai ac adeiladau Cymru: yr holl dudalennau")],
  en="Ironworkers’ terraces: the first homes of industrial Wales",
  cy="Tai teras y gweithwyr haearn: cartrefi cyntaf y Gymru ddiwydiannol",
  sumEn="The houses built for the workers of the ironworks, from Stack Square at Blaenavon (1789–92) to the Rhyd-y-car terrace from Merthyr, where six homes at St Fagans show a working family’s life from 1805 to 1985.",
  sumCy="Y tai a godwyd i weithwyr y gweithfeydd haearn, o Stack Square ym Mlaenafon (1789–92) i deras Rhyd-y-car o Ferthyr, lle mae chwe chartref yn Sain Ffagan yn dangos bywyd teulu o weithwyr o 1805 i 1985.",
  pEn=_EN, pCy=_CY)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, url_cy=None, lang="en"):
    d = dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)
    if url_cy:
        d["url_cy"] = url_cy
    return key, d


_RC = ("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein")
_MW = ("Amgueddfa Cymru – Museum Wales, St Fagans", "Amgueddfa Cymru, Sain Ffagan")

CITES = dict([
    _src("te-rhyd-museum", "St Fagans", "Sain Ffagan", "Rhyd-y-car (41): teachers’ information sheet", *_MW,
         "In 1801 Merthyr was the largest town in Wales, with 7,000 people; moved from Merthyr in 1982 and re-erected 1984–87; two terraces at Rhyd-y-car, of 16 and 13 houses; built around 1795–1800 by Richard Crawshay, ironmaster, for his workers; the six cottages show 1805, 1855, 1895, 1925, 1955 and 1985; 1805: a young family from west Wales working in the iron ore mine, with oak furniture from west Wales given as wedding presents, the iron ore miners belonging to the upper working class; 1855: Margaret Rosser, a 48-year-old widow from Carmarthenshire, her son John (19), a daughter (14) and a son (12), selling milk, John a miner, her husband William an iron ore miner who had died by 1851; 1895: William Richards from St Ishmaels, Pembrokeshire, a railway signalman, his Merthyr-born wife and daughter; the last three representative families; one bedroom upstairs, the parents usually sleeping downstairs in the first four; no toilet in 1805 and 1855, shared in 1895; a bread oven at the end of each terrace around 1851; water from the stream, the Taff or the canal, then a pump after the cholera of 1849 and 1853; running water by 1925, and the ‘best side’ used only on Sunday. Further reading: Eurwyn Wiliam, Rhyd-y-car (1987).",
         "Merthyr oedd tref fwyaf Cymru yn 1801, â 7,000 o bobl; symudwyd 1982 a’u hailgodi 1984–87; dau deras, o 16 ac 13 o dai; codwyd tua 1795–1800 gan Richard Crawshay i’w weithwyr; y chwe bwthyn yn dangos 1805, 1855, 1895, 1925, 1955 a 1985; teulu o’r gorllewin yn 1805; Margaret Rosser yn 1855; William Richards o Lanismel yn 1895; un ystafell wely i fyny’r grisiau; popty bara tua 1851; pwmp wedi colera 1849 a 1853; dŵr tap erbyn 1925.",
         url="https://museum.wales/media/9677/Rhyd_y_car.en.pdf"),
    _src("te-rhyd-learn", "Museum Wales", "Amgueddfa Cymru", "Living at Rhyd-y-car", "Amgueddfa Cymru – Museum Wales, learning resources", "Amgueddfa Cymru, adnoddau dysgu",
         "From the early 1800s the Rhyd-y-car cottages housed industrial workers at Merthyr Tydfil; they were damaged in a flood in 1979 and six were rebuilt at St Fagans; Janet Davies, born in 1902 at 16 Rhyd-y-car, was interviewed when the cottages opened at St Fagans.",
         "O ddechrau’r 1800au bu bythynnod Rhyd-y-car yn gartrefi i weithwyr diwydiannol Merthyr; difrodwyd gan lifogydd yn 1979 ac ailgodwyd chwech yn Sain Ffagan; holwyd Janet Davies, a aned yn 1902 yn 16 Rhyd-y-car, pan agorodd y bythynnod.",
         url="https://museum.wales/learn/activity/753/Living-at-Rhyd-y-car/"),
    _src("te-stack-coflein", "Coflein", "Coflein", "Stack Square, Blaenavon (NPRN 20853)", *_RC,
         "Blaenavon Ironworks began production in 1789 and Stack Square was built 1789–92 to house part of its workforce; a U-shaped block, the south row known as Engine Row, with a truck shop at the south-west corner; originally Shop Square, renamed when a boiler stack was built in the middle of the square in 1853; houses of different sizes and status; photographed from the air on 10 October 2008 during the filming of the BBC Wales documentary Coal House, set-dressed as it might have appeared in the Second World War.",
         "Dechreuodd Gwaith Haearn Blaenafon gynhyrchu yn 1789 a chodwyd Stack Square yn 1789–92 i gartrefu rhan o’i weithlu; Engine Row yw’r rhes ddeheuol, a siop y cwmni yn y gornel; Shop Square yn wreiddiol, ailenwyd pan godwyd corn simnai yn 1853; tai o wahanol faint a statws; tynnwyd lluniau o’r awyr yn 2008 yn ystod ffilmio Coal House.",
         url="https://coflein.gov.uk/en/site/20853/", url_cy="https://coflein.gov.uk/cy/safle/20853/"),
    _src("te-stack-cadw", "Cadw", "Cadw", "Stack Square, Blaenavon Ironworks (listed building 15299, grade II)",
         "Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig",
         "Built between 1789 and 1792, housing key workers, the company store, the counting house and possibly the manager’s house; door and window heads characteristic of the industrial West Midlands; ‘a very rare example of the first phase of Welsh industrial workers’ housing’; three sides of a square around the ruined base of the 1860 engine house chimney stack; the north range and Engine Row each a terrace of four houses, the east range five narrower houses and the company shop; each house two rooms to each floor and a larder, a corner staircase to two bedrooms; a small bread oven in the house nearest the ironworks yard.",
         "Codwyd rhwng 1789 a 1792, yn gartref i weithwyr allweddol, siop y cwmni, y swyddfa gyfrif ac efallai dŷ’r rheolwr; pennau drysau a ffenestri yn null Canolbarth Lloegr; enghraifft brin iawn o gyfnod cyntaf tai gweithwyr diwydiannol Cymru; o gwmpas sylfaen corn simnai 1860; dwy ystafell ar bob llawr a phantri.",
         url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=15299"),
    _src("te-blaen-cadw", "Cadw", "Cadw", "Blaenavon Ironworks: the cottages and the company shop",
         "Cadw, with descriptions by the project designer Charles Kightly", "Cadw, gyda disgrifiadau gan gynllunydd y prosiect Charles Kightly",
         "Some cottages in Stack Square furnished for the BBC Wales programme Coal House, first shown in October 2007; two cottages in Engine Row furnished as the homes of working families, and the company shop recreated as it might have looked in 1840; No 1 as in 1790, the home of an experienced ironworker from Ironbridge, Shropshire, attracted by housing that was comparatively good for the period, with his wife and small baby; walls in red raddle colourwash; a meal of boiled leg of Welsh mutton with caper sauce and samphire; No 2 as about 1841, when the census found the Macarthy family, emigrants from County Cork, in a cottage in the row: four adults, four children and a baby, Timothy Macarthy a filler, as were his sons Timothy and Thomas; Irish newspapers on the walls as wallpaper; a Welsh carthen blanket, probably from the Tregaron area.",
         "Dodrefnwyd rhai bythynnod ar gyfer Coal House (BBC Cymru, Hydref 2007); dau fwthyn yn Engine Row a siop y cwmni fel yn 1840; Rhif 1 fel yn 1790, cartref gweithiwr haearn o Ironbridge; Rhif 2 fel tua 1841, teulu Macarthy o Swydd Cork; papurau newydd Gwyddelig ar y waliau; carthen o ardal Tregaron.",
         url="https://cadw.gov.wales/sites/default/files/2019-05/Blaenavon%20cottages_EN.pdf"),
    _src("te-cadw-housing", "Cadw", "Cadw", "Industrial Workers’ Housing in Wales: Care and Conservation / Tai Gweithwyr Diwydiannol yng Nghymru",
         "Cadw (2005)", "Cadw (2005)",
         "Early workers’ dwellings in the rural tradition, on unproductive land or commons; 18th-century colliers’ houses in the Swansea valley of one storey with a croglofft reached by a ladder; Hopkins, Hill and Pratt at Blaenavon building workers’ houses from 1788; Lower Row, Gellideg, built from about 1765 onto a farmhouse, the last houses by 1794; Chapel Row, Georgetown, about 1825 for skilled Cyfarthfa workers, facing the canal, the childhood home of Joseph Parry, furnished as the 1840s; Glamorgan 71,000 (1801), 232,000 (1851), over 1.1 million (1911); the Rhondda transformed in the 25 years from 1861; John Davies’s words on housing the population; Rhyd-y-car with catslide roofs, curving stone stairs in the hearth wall and an extra bedroom and larder under the catslide; Llanberis houses commissioned or bought by quarrymen; quarry barracks; Lloyd George’s 1903 speech against leases; Porth y Nant built in 1878 for granite quarry workers; Newtown ‘the Leeds of Wales’ by 1835, 1,665 to 6,555 people in thirty years to 1831, back-to-back brick blocks with factory rooms above, the Newtown Textile Museum in a block of 1836; Butetown with four-room houses, barrack accommodation and a schoolroom; Improvement Acts for Bethesda (1854) and Rhondda (1879); the spacious Scotch Houses at Llwynypia; industrial terraces at an end by the First World War.",
         "Tai cynnar yn nhraddodiad cefn gwlad; tai glowyr cwm Tawe â chroglofft; Hopkins, Hill a Pratt yn codi tai o 1788; Gellideg o tua 1765; Chapel Row, tua 1825, cartref plentyndod Joseph Parry; poblogaeth Morgannwg; geiriau John Davies; to ‘catslide’ Rhyd-y-car; tai chwarelwyr Llanberis a’r barics; araith Lloyd George yn 1903; Porth y Nant 1878; y Drenewydd, ‘Leeds Cymru’, a’i hystafelloedd ffatri; Butetown; deddfau gwella Bethesda (1854) a’r Rhondda (1879); Scotch Houses Llwynypia.",
         url="https://cadw.gov.wales/sites/default/files/2019-05/Industrial_Housing_EN_CY_0.pdf"),
])

REFS = {
 "terraces": dict(dwb=["joseph-parry"], items=[
   (_B, "Eurwyn Wiliam", "Rhyd-y-car: a Welsh mining community", "National Museum of Wales, 1987",
    "The story of the Rhyd-y-car terrace and the families who lived in it.", "Hanes teras Rhyd-y-car a’r teuluoedd a fu’n byw ynddo."),
   (_B, "Jeremy Lowe", "Welsh Industrial Workers’ Housing 1775–1875", "Welsh School of Architecture, 1989",
    "The standard survey of the first homes built for the workers of industrial Wales.", "Yr arolwg safonol o’r cartrefi cyntaf a godwyd i weithwyr y Gymru ddiwydiannol."),
   (_B, "J. K. Knight", "Blaenavon Ironworks: A Bicentennial Guide", "Cadw, 1989",
    "The ironworks and Stack Square.", "Y gwaith haearn a Stack Square."),
   (_W, "Cadw", "Industrial Workers’ Housing in Wales", "cadw.gov.wales",
    "Cadw’s bilingual booklet on the terraces, the quarrymen’s cottages and the weavers’ houses of Wales.", "Llyfryn dwyieithog Cadw am derasau, bythynnod chwarelwyr a thai gwehyddion Cymru.",
    "https://cadw.gov.wales/sites/default/files/2019-05/Industrial_Housing_EN_CY_0.pdf"),
   (_W, "Amgueddfa Cymru", "Rhyd-y-car: teachers’ information sheet", "museum.wales",
    "The six Rhyd-y-car houses and the families shown in them.", "Chwe thŷ Rhyd-y-car a’r teuluoedd a ddangosir ynddynt.",
    "https://museum.wales/media/9677/Rhyd_y_car.en.pdf"),
 ]),
}
