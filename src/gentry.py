# Long read: the houses of the Welsh gentry under the Tudors and Stuarts (Plas Mawr, Gwydir, Llancaiach Fawr, Plas Teg).
# Batch 4 of the historic buildings section Ifan asked for on 17 November 2026 ("Also other historic buildings and
# architecture in Wales"); the coordinator asked for gentry houses and old parish churches on 18 November.
# Read for it (through tools/text_research_in.json, 18 Nov): Cadw listings 3634 (Plas Mawr), 3161 (Gwydir), 13562
# (Llancaiach Fawr) and 7 (Plas Teg), Coflein 16754 (Plas Mawr) and 36160 (Plas Teg), and Gwydir Castle's own history
# page. Left out: the ghosts of Gwydir and Llancaiach, and the Babington and Gunpowder Plot links (no detail given).
# Gwydir's own page dates the rebuilding "around 1490", Cadw "the turn of the century": both kept. Coflein says Plas
# Teg's architect "is thought to be" Robert Smythson: kept with those words.
from refs import B as _B, W as _W

_C = "https://creativecommons.org/licenses/"
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


TOP = "Conwy, Plas Mawr, 'A Worthy Plentiful House' - geograph.org.uk - 6426269.jpg"
TOP_CREDIT = ("Michael Garlick", _SA2[0], _SA2[1],
              "Plas Mawr on High Street, Conwy: the gatehouse Robert Wynn added in 1585, with its crow-stepped gables",
              "Plas Mawr ar y Stryd Fawr, Conwy: y porthdy a ychwanegodd Robert Wynn yn 1585, â’i dalcenni grisiog")

FIGS = {
    "pmside": _f("Gatehouse of Plas Mawr, High Street, Conwy - geograph.org.uk - 7695295.jpg", "Bill Harrison", _SA2,
                 "The gatehouse of Plas Mawr from the street: limewashed walls, mullioned windows and stepped gables",
                 "Porthdy Plas Mawr o’r stryd: waliau wedi’u gwyngalchu, ffenestri myliwn a thalcenni grisiog", 3285, 4581),
    "pmparlour": _f("Conwy, Plas Mawr, The parlour - geograph.org.uk - 6426352.jpg", "Michael Garlick", _SA2,
                    "Plasterwork in the parlour at Plas Mawr, part of the work of the 1570s and 1580s",
                    "Gwaith plastr yn y parlwr ym Mhlas Mawr, rhan o waith y 1570au a’r 1580au", 7639, 5092),
    "pmkitchen": _f("Plas Mawr, Conwy – the kitchen - geograph.org.uk - 7805648.jpg", "Alan Murray-Rust", _SA2,
                    "The kitchen at Plas Mawr, laid out as it may have looked in the 1600s",
                    "Y gegin ym Mhlas Mawr, wedi’i threfnu fel y gallai fod wedi edrych yn y 1600au", 1280, 1024),
    "gwydir": _f("Castell Gwydir Castle, Llanrwst, Cymru (Wales) 10.jpg", "Llywelyn2000", _SA4,
                 "Gwydir Castle near Llanrwst, home of the Wynns for nearly two hundred years",
                 "Castell Gwydir ger Llanrwst, cartref y Wyniaid am bron i ddau gan mlynedd", 4896, 3672),
    "llanc": _f("Llancaiach Fawr.jpg", "Ashley0690", _SA3,
                "Llancaiach Fawr near Nelson, with its formal garden made again in front of the house",
                "Llancaiach Fawr ger Nelson, a’r ardd ffurfiol a ail-grëwyd o flaen y tŷ", 2048, 1536),
    "llancstair": _f("Staircase tower, Llancaiach Fawr - geograph.org.uk - 4670527.jpg", "M J Roscoe", _SA2,
                     "The back of Llancaiach Fawr and the staircase wing added in 1628",
                     "Cefn Llancaiach Fawr a’r adain grisiau a ychwanegwyd yn 1628", 5083, 3387),
}

from gentry_en import P as _EN  # noqa: E402
from gentry_cy import P as _CY  # noqa: E402

STORY = dict(id="gentry-houses", era="tudor", art="castle", mins=11, figs=FIGS,
  people=["catrin-o-ferain"],
  places=["plasmawr", "conwy"],
  events=["The Laws in Wales Acts", "Battle of St Fagans"],
  links=[("place-plasmawr.html", "Plas Mawr, Conwy: visiting the house", "Plas Mawr, Conwy: ymweld â’r tŷ"),
         ("place-conwy.html", "Conwy, the walled town around Plas Mawr", "Conwy, y dref gaerog o gwmpas Plas Mawr"),
         ("person-catrin-o-ferain.html", "Catrin of Berain, who lived at Gwydir in the 1570s", "Catrin o Ferain, a fu’n byw yng Ngwydir yn y 1570au"),
         ("story-hall-houses.html", "Halls of the uchelwyr: the houses that came before", "Neuaddau’r uchelwyr: y tai a ddaeth o’u blaen"),
         ("topic-buildings.html", "Houses and buildings of Wales: all the pages", "Tai ac adeiladau Cymru: yr holl dudalennau")],
  en="Plas and manor: the great houses of the Welsh gentry",
  cy="Plastai’r uchelwyr: tai mawr bonedd Cymru",
  sumEn="How the Welsh gentry built under the Tudors and Stuarts: Plas Mawr in Conwy, the most complete Elizabethan town house in Wales; Gwydir, home of the Wynns; Llancaiach Fawr with its hidden stairs; and Plas Teg, one of the finest Jacobean houses in Wales.",
  sumCy="Sut y cododd bonedd Cymru eu tai dan y Tuduriaid a’r Stiwartiaid: Plas Mawr yng Nghonwy, y tŷ tref Elisabethaidd mwyaf cyflawn yng Nghymru; Gwydir, cartref y Wyniaid; Llancaiach Fawr a’i grisiau cudd; a Phlas Teg, un o dai Jacobeaidd gorau Cymru.",
  pEn=_EN, pCy=_CY)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, url_cy=None, lang="en"):
    d = dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)
    if url_cy:
        d["url_cy"] = url_cy
    return key, d


_RC = ("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein")
_CADW = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_CR = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id="

CITES = dict([
    _src("gh-pm-cadw", "Cadw", "Cadw", "Plas Mawr, Conwy (listed building 3634, grade I)", *_CADW,
         "Built in stages between 1576 and c1585; Robert Wynn bought a ‘mansion house’ from Hugh Merche in 1570 and in 1576–77 added the wing that is now the north wing; in 1580 an entrance range and south wing replaced the old house, making a U-shaped house round a rear courtyard; in 1585 he got the corner plot and built a gatehouse to High Street; among the earliest examples of the fashion for crow-stepped gables; lavishly decorated with plasterwork, a relatively recent innovation in Wales, by plasterers who also worked at Plas Maenan and Gwydir; a tablet with the Garter arms held by a lion and a dragon; Wynn’s motto ‘bear: forbear’ in Greek and Latin; ‘RWdG’ for Robert Wynn and Dorothy Griffith; a lesser family house after 1683; the gatehouse partly a courthouse in the C18, the house divided into tenements, a school 1839–1886; the Royal Cambrian Academy of Art from 1887; in state guardianship from 1993; the great chamber with an overmantel bearing the Garter arms and the monogram of Elizabeth I, a frieze of caryatids and a roundel ‘RW 1580’; listed grade I as the most complete large Elizabethan town house in Wales, with interior plasterwork of national importance.",
         "Codwyd fesul cam rhwng 1576 a tua 1585; prynodd Robert Wynn ‘dŷ plas’ gan Hugh Merche yn 1570 ac ychwanegu adain yn 1576–77; yn 1580 adain fynedfa ac adain ddeheuol yn lle’r hen dŷ; yn 1585 porthdy i’r Stryd Fawr; ymhlith yr enghreifftiau cynharaf o dalcenni grisiog; gwaith plastr, peth gweddol newydd yng Nghymru, gan blastrwyr a weithiodd hefyd ym Mhlas Maenan a Gwydir; arfau’r Gardas, llew a draig; arwyddair ‘bear: forbear’; ‘RWdG’; llys yn y porthdy yn y 18fed ganrif, tenementau, ysgol 1839–1886; Academi Frenhinol Gymreig y Celfyddydau o 1887; yng ngofal y wladwriaeth o 1993; Gradd I fel y tŷ tref Elisabethaidd mawr mwyaf cyflawn yng Nghymru.",
         url=_CR + "3634"),
    _src("gh-pm-coflein", "Coflein", "Coflein", "Plas Mawr, High Street, Conwy (NPRN 16754)", *_RC,
         "Described as the ‘finest Elizabethan townhouse in Britain’; built by Robert Wynn, third son of a local landowner, who had travelled widely in Europe in the service of Tudor diplomats and married Dorothy Griffith at the age of 50; decoration with the heraldic emblems of both their families, keeping his Welsh ancestry in the design; Dorothy died in 1586; later tenants included a dairyman, a saddler, a joiner and a washerwoman; the Royal Cambrian Academy of Art from 1887 for almost a hundred years; in state care from 1993, when Cadw began four years of repair, re-slating, rendering the walls and conserving the plaster; the rooms furnished as they may have looked in 1665.",
         "Disgrifiwyd fel ‘tŷ tref Elisabethaidd gorau Prydain’; codwyd gan Robert Wynn, trydydd mab tirfeddiannwr lleol, a deithiodd Ewrop yng ngwasanaeth llysgenhadon y Tuduriaid ac a briododd Dorothy Griffith yn 50 oed; arfau teuluoedd y ddau yn yr addurn, gan gadw ei dras Gymreig; bu farw Dorothy yn 1586; tenantiaid diweddarach yn cynnwys llaethwr, cyfrwywr, saer a golchwraig; yr Academi o 1887; yng ngofal y wladwriaeth o 1993; yr ystafelloedd wedi’u dodrefnu fel yn 1665.",
         url="https://coflein.gov.uk/en/site/16754/", url_cy="https://coflein.gov.uk/cy/safle/16754/"),
    _src("gh-gw-cadw", "Cadw", "Cadw", "Gwydir Castle, Llanrwst (listed building 3161, grade I)", *_CADW,
         "A gentry residence by the C14; bought at the end of the C15 by Meredith ap Ieuan ap Robert, who rebuilt it, the hall range and solar tower belonging to this phase; his son John took the surname Wynn, founding a family that dominated Caernarfonshire until the close of the C17; Sir John Wynn, the first Baronet, wrote the History of the Gwydir Family at Gwydir about 1600; stone from the Cistercian abbey of Maenan re-used after the Dissolution, c.1540; Maurice Wynn (d. 1580) married Katherine of Berain, ‘Mam Cymru’, who lived at Gwydir in the 1570s and 80s; the first Baronet (1553–1626) enlarged the house in the style of his uncle’s Plas Mawr; the gateway dated 1555; passed by marriage in 1674 to the first Duke of Ancaster; fires in 1912 and 1922; tall chimneys with carved slate crenellations; heraldic plasterwork like that at Plas Mawr; listed grade I as a nationally important Tudor mansion and the seat of the Wynns c.1500–c.1674.",
         "Cartref bonedd erbyn y 14eg ganrif; prynwyd ar ddiwedd y 15fed gan Meredith ap Ieuan ap Robert, a’i hailgododd; cymerodd ei fab John y cyfenw Wynn; ysgrifennodd Syr John Wynn Hanes Teulu Gwydir yno tua 1600; cerrig o abaty Maenan tua 1540; priododd Maurice Wynn (m. 1580) â Chatrin o Ferain, ‘Mam Cymru’, a fu’n byw yng Ngwydir yn y 1570au a’r 80au; y porth â’r dyddiad 1555; i Ddug Ancaster drwy briodas yn 1674; tanau 1912 a 1922; Gradd I fel plasty Tuduraidd o bwys cenedlaethol.",
         url=_CR + "3161"),
    _src("gh-gw-castle", "Gwydir Castle", "Castell Gwydir", "Gwydir Castle: History", "Gwydir Castle", "Castell Gwydir",
         "The first recorded owners were the Coetmores, who built the hall range and fought at Poitiers, Shrewsbury and Agincourt as commanders of longbowmen; rebuilt around 1490 by Meredith ap Ieuan ap Robert, founder of the Wynn dynasty and a leading supporter of King Henry VII; additions in the 1540s with material from Maenan Abbey, an Elizabethan porch and gardens in the 1590s, more c.1828 to designs by Sir Charles Barry; home of Katheryn of Berain in the 1570s; Sir John Wynn created Wales’s joint first Baronet in 1611; the last Wynn baronet died in 1674; a fire in 1922; restoration by Arthur Clegg from 1944; bought in 1994 by Peter Welford and Judy Corbett; the 1640s Dining Room, bought by William Randolph Hearst, recovered from the Metropolitan Museum in New York in 1996 and opened in July 1998; the Oak Parlour still sought; famous for its peacocks; open Wednesdays, Fridays and Sundays from April to September (checked November 2026).",
         "Y perchnogion cyntaf a gofnodwyd oedd y Coetmoriaid, a gododd y neuadd ac a ymladdodd yn Poitiers, Amwythig ac Agincourt; ailgodwyd tua 1490 gan Meredith ap Ieuan ap Robert, sylfaenydd teulu’r Wynn a chefnogwr blaenllaw i Harri VII; ychwanegiadau o abaty Maenan yn y 1540au, porth a gerddi yn y 1590au; cartref Catrin o Ferain yn y 1570au; Syr John Wynn yn farwnig cyntaf Cymru ar y cyd yn 1611; tân yn 1922; adferwyd gan Peter Welford a Judy Corbett o 1994; yr Ystafell Fwyta o’r 1640au yn ôl o Efrog Newydd yn 1996; ar agor dydd Mercher, Gwener a Sul, Ebrill i Fedi (gwiriwyd Tachwedd 2026).",
         url="https://www.gwydircastle.co.uk/history"),
    _src("gh-ll-cadw", "Cadw", "Cadw", "Llancaiach Fawr, Gelligaer (listed building 13562, grade I)", *_CADW,
         "Built early C16 for the Prichard (ap Richard) family and mentioned in Leland’s Itinerary of 1537; David ap Richard Lord of the Manor and Under Sheriff in 1549; altered in 1628 by his grandson David Prichard, who added the rear staircase wing and the panelling; Colonel Edward Prichard (d. 1655) at first a Royalist (Charles I is reputed to have lunched at Llancaiach in 1645), later a supporter of Parliament, Governor of Cardiff Castle and important at the Battle of St Fagans; later a farmhouse; bought by Rhymney Valley District Council in 1979 and restored as a visitor attraction on the Civil War; a semi-fortified gentry house of three storeys and attic with a first-floor hall; staircases built into the walls as escape routes, traditionally as many as the rooms, fourteen, of which nine remain; double-thickness doors with iron bolts and barricade holes; only one window opens, in Colonel Prichard’s study; dove nesting holes; the hall fireplace painted blue with woad; listed grade I as an outstanding manor house, especially interesting for its internal defensive arrangements.",
         "Codwyd yn gynnar yn yr 16eg ganrif i deulu’r Prichard (ap Richard); fe’i crybwyllir yn nheithlyfr Leland yn 1537; David ap Richard yn arglwydd y faenor yn 1549; newidiwyd yn 1628 gan ei ŵyr David Prichard; y Cyrnol Edward Prichard (m. 1655), brenhinwr ar y dechrau (dywedir i Siarl I gael cinio yno yn 1645), yna o blaid y Senedd, llywodraethwr Castell Caerdydd a phwysig ym Mrwydr Sain Ffagan; prynwyd gan Gyngor Cwm Rhymni yn 1979; grisiau yn y waliau, pedwar ar ddeg yn ôl traddodiad, naw ar ôl; drysau dwbl â bolltau haearn; Gradd I.",
         url=_CR + "13562"),
    _src("gh-pt-cadw", "Cadw", "Cadw", "Plas Teg, Hope (listed building 7, grade I)", *_CADW,
         "A medieval manorial site already praised in C15 Welsh bardic poetry; bought by Sir John Trevor in the late 1590s and rebuilt by him c1610; a second son who made a career as a court administrator, knighted in 1603, steward of the royal palaces of Windsor and Oatlands and Surveyor of the Navy; a lodge-scale house for lavish entertaining, showing an understanding of Serlio’s ideas; Sir John died in 1629; twice sacked in 1645 by Parliamentarian troops in General Brereton’s invasion of Flintshire, although Sir John Trevor II was a Parliamentarian; restored c1823–24 by Charles Blayney Trevor-Roper; neglected after the Second World War, restored in the late 1950s and the late 1980s; square, of three storeys over a basement, with corner towers under lead ogee roofs and wooden cupolas; decorative lights in the shapes of I (for Iohannes) and T (for Trevor); an exceptionally fine Jacobean stair with strapwork carving; listed grade I as one of Wales’s finest Jacobean houses.",
         "Safle maenor ganoloesol a ganmolwyd eisoes ym marddoniaeth y 15fed ganrif; prynwyd gan Syr John Trevor ddiwedd y 1590au a’i ailgodi tua 1610; ail fab a wnaeth yrfa yn y llys, marchog 1603, stiward palasau Windsor ac Oatlands ac arolygydd y Llynges; tŷ i groesawu’n hael, ar syniadau Serlio; ysbeiliwyd ddwywaith yn 1645 gan filwyr y Senedd; adferwyd yn y 1820au, y 1950au a’r 1980au; tyrau cornel â thoeau plwm a chiwpolâu; ffenestri bach ar ffurf I a T; grisiau Jacobeaidd gwych; Gradd I fel un o dai Jacobeaidd gorau Cymru.",
         url=_CR + "7"),
    _src("gh-pt-coflein", "Coflein", "Coflein", "Plas Teg, Mansion (NPRN 36160)", *_RC,
         "Commissioned in 1610 by Sir John Trevor MP, surveyor of the Queen’s ships; three storeys of local grey sandstone with attics and basements, a central block with corner towers; ornamental gables, a doorcase with a scrolled pediment, mullioned windows and wooden cupolas; the architect is thought to be Robert Smythson; outside the house remains close to its original appearance.",
         "Fe’i comisiynwyd yn 1610 gan Syr John Trevor AS; tri llawr o dywodfaen llwyd lleol, bloc canol a thyrau cornel; talcenni addurnol a chiwpolâu pren; credir mai Robert Smythson oedd y pensaer; o’r tu allan mae’n agos i’w olwg wreiddiol.",
         url="https://coflein.gov.uk/en/site/36160/", url_cy="https://coflein.gov.uk/cy/safle/36160/"),
])

REFS = {
 "gentry-houses": dict(dwb=["catrin-o-ferain"], items=[
   (_B, "Sir John Wynn", "The History of the Gwydir Family", "written about 1600; reprinted 1990",
    "The Wynns’ own story, told by the first Baronet at Gwydir.", "Stori’r Wyniaid, gan y barwnig cyntaf yng Ngwydir."),
   (_B, "Rick Turner", "Plas Mawr, Conwy", "Cadw guidebook, 2nd edition 2000",
    "Cadw’s guide to the house, room by room.", "Llawlyfr Cadw i’r tŷ, ystafell wrth ystafell."),
   (_B, "Peter Smith", "Houses of the Welsh Countryside", "HMSO, 2nd edition 1988",
    "The great survey of Welsh houses, with Plas Teg among them.", "Yr arolwg mawr o dai Cymru, gan gynnwys Plas Teg."),
   (_B, "Judy Corbett", "Castles in the Air", "Ebury Press",
    "How Gwydir was rescued and its lost dining room brought home.", "Sut yr achubwyd Gwydir ac y daeth ei hystafell fwyta goll adref."),
   (_W, "Gwydir Castle", "History", "gwydircastle.co.uk",
    "The story of Gwydir and its families, and when to visit.", "Hanes Gwydir a’i theuluoedd, a phryd i ymweld.",
    "https://www.gwydircastle.co.uk/history"),
 ]),
}
