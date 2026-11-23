# Long read: the chapels of Wales (Maesyronnen, Pen-rhiw and the Tabernacl, Morriston). Batch 3 of the historic
# buildings section Ifan asked for on 17 November 2026 ("Also other historic buildings and architecture in Wales").
# Read for it (through tools/text_research_in.json, 17 Nov): Cadw listings 8756 (Maesyronnen), 17385 (Pen-rhiw) and
# 11744 (Tabernacl), Coflein 8238 and 8993, the Landmark Trust's Maesyronnen history sheet, Museum Wales's page on
# Pen-rhiw, the Tabernacl's own page, and Cadw's booklet Chapels in Wales by John B. Hilling (1999, reprinted 2003).
# Left out: the old saying that Oliver Cromwell came to a service at Maesyronnen (Cadw: "is said to"); Soar-y-mynydd
# (no source read yet). Cadw dates Maesyronnen's registration 1696, the Landmark Trust 1697: both kept. The museum
# dates Pen-rhiw's gallery 1870, Cadw "early C19": both kept. The booklet spells the architect John Humphrey, Cadw's
# listing John Humphreys: the booklet's spelling is used.
from refs import B as _B, W as _W

_C = "https://creativecommons.org/licenses/"
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


TOP = "Maesyronnen Chapel - geograph.org.uk - 2608658.jpg"
TOP_CREDIT = ("Philip Pankhurst", _SA2[0], _SA2[1],
              "Maesyronnen above Glasbury: the whitewashed chapel of 1696–97, made from an older farmhouse, with the caretaker’s cottage at its end",
              "Maesyronnen uwchben y Clas-ar-Wy: y capel gwyngalchog o 1696–97, a wnaed o hen ffermdy, a bwthyn y gofalwr yn ei ben")

FIGS = {
    "maesint": _f("Maesyronnen Congregational Chapel.jpg", "GeraintTudur2", _SA3,
                  "Inside Maesyronnen: the box pews, the pulpit on the long wall and the posts that hold the tie-beams",
                  "Y tu mewn i Faesyronnen: y seddau bocs, y pulpud ar y wal hir a’r pyst sy’n dal y trawstiau", 6000, 4000),
    "penrhiw": _f("Pen Rhiw chapel, St Fagans.jpg", "Dave Snowden", _SA2,
                  "Pen-rhiw, the Unitarian chapel of 1777 from Dre-fach Felindre, now at St Fagans",
                  "Pen-rhiw, capel Undodaidd 1777 o Dre-fach Felindre, sydd bellach yn Sain Ffagan", 4928, 3264),
    "penrhiwint": _f("Interior of the Pen Rhiw Unitarian Chapel.jpg", "Ethan Doyle White", _SA3,
                     "Inside Pen-rhiw: the family pews, the pulpit and the gallery on three sides",
                     "Y tu mewn i Ben-rhiw: seddau’r teuluoedd, y pulpud a’r oriel ar dair ochr", 1280, 768),
    "opening": _f("Opening Capel Penrhiw in St. Fagans (1460989).jpg", "Geoff Charles, National Library of Wales", _SA4,
                  "The opening of Pen-rhiw at St Fagans on 21 June 1956, photographed by Geoff Charles",
                  "Agor Pen-rhiw yn Sain Ffagan ar 21 Mehefin 1956, yn llun Geoff Charles", 1250, 1272),
    "tab": _f("Grade I Listed Capel y Tabernacl, Morriston, Swansea - geograph.org.uk - 6194311.jpg", "Jaggery", _SA2,
              "The Tabernacl, Morriston (1870–72): a temple front of Corinthian columns and a tower with an eight-sided spire",
              "Y Tabernacl, Treforys (1870–72): blaen teml o golofnau Corinthaidd a thŵr â meindwr wythochrog", 1091, 1600),
    "tabint": _f("Morriston Tabernacl Treforus - Interior 2.jpg", "Matthew Jenkins", _SA4,
                 "Inside the Tabernacl: the gallery sweeping round, the ribbed ceiling and the organ behind the pulpit",
                 "Y tu mewn i’r Tabernacl: yr oriel yn ysgubo o gwmpas, y nenfwd asennog a’r organ y tu ôl i’r pulpud", 3088, 2056),
}

from chapels_en import P as _EN  # noqa: E402
from chapels_cy import P as _CY  # noqa: E402

STORY = dict(id="chapels", era="revival", art="book", mins=10, figs=FIGS,
  people=["william-wroth", "iorwerth-peate", "howell-harris", "evan-roberts"],
  places=["llanfaches", "stfagans"],
  events=["The first chapel at Llanfaches", "The Methodist revival", "The great revival"],
  links=[("place-llanfaches.html", "Llanfaches, where Welsh Nonconformity began in 1639", "Llanfaches, lle dechreuodd Anghydffurfiaeth Gymreig yn 1639"),
         ("place-stfagans.html", "St Fagans, where Pen-rhiw stands", "Sain Ffagan, lle saif Pen-rhiw"),
         ("story-welsh-longhouse.html", "The Welsh longhouse, like the house Maesyronnen was made from", "Y tŷ hir, fel y tŷ y gwnaed Maesyronnen ohono"),
         ("story-welsh-revival.html", "The great revival of 1904–05", "Diwygiad mawr 1904–05"),
         ("story-welsh-not.html", "The Welsh Not, like the one found under Pen-rhiw’s floor", "Y Welsh Not, fel yr un a gafwyd dan lawr Pen-rhiw"),
         ("topic-buildings.html", "Houses and buildings of Wales: all the pages", "Tai ac adeiladau Cymru: yr holl dudalennau")],
  en="Chapels of Wales: from Maesyronnen to the Tabernacl",
  cy="Capeli Cymru: o Faesyronnen i’r Tabernacl",
  sumEn="How the Welsh built their chapels, from a farmhouse turned meeting house at Maesyronnen (1696–97) and the barn chapel of Pen-rhiw (1777) to the Tabernacl in Morriston, the Cathedral of Welsh Nonconformity, which seats 1,480.",
  sumCy="Sut y cododd y Cymry eu capeli, o ffermdy a drowyd yn dŷ cwrdd ym Maesyronnen (1696–97) a chapel ysgubor Pen-rhiw (1777) i’r Tabernacl yn Nhreforys, Cadeirlan Anghydffurfiaeth Gymraeg, sy’n dal 1,480.",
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
    _src("ch-cadw-booklet", "Cadw", "Cadw", "Chapels in Wales: Conservation and Conversion / Capeli yng Nghymru: Cadwraeth a Thrawsnewid",
         "John B. Hilling, Cadw (1999, reprinted 2003)", "John B. Hilling, Cadw (1999, ailargraffwyd 2003)",
         "Chapel-goers once formed the major part of Welsh society, informing much of the social, political and cultural thinking of the age; a new chapel opened every week through most of the 1800s; Nonconformity began at Llanfaches in 1639 when William Wroth (d. 1641) organised his followers into a Puritan church; ten years later the first Baptist chapel at Ilston; twenty years on, 300–600 people in secret conventicles around Merthyr; Llanwenarth, Govilon (1695) and Maesyronnen (1696–97) the oldest Nonconformist chapels; Capel Groes Wen (1742) the first Calvinistic Methodist chapel; Pen-rhiw and Capel Nanhoron converted from barns; more than a hundred chapels by 1800, simple barn-like buildings with earth floors and the pulpit between twin entrances; the 1851 census: 2,784 chapels and 1,176 Anglican churches, about 87 per cent of worshippers Nonconformist; over 150 chapels in the two Rhondda valleys, mostly 1870–1900; another two thousand by 1905; about five thousand by the First World War; preaching theatres with galleries on three sides; the long-wall façade, then the gable front with name and date plaque and tall round-headed windows; Classical pediments, columns and stair towers; architects John Humphrey (d. 1888) of Swansea, George Morgan (d. 1915) of Carmarthen, Richard Owen (d. 1891) of Liverpool, Beddoe Rees (d. 1931) of Cardiff; the Revd Thomas Thomas, Landore; the Revd William Jones (d. 1907), Ton Pentre, said to have designed over two hundred.",
         "Ar un adeg mynychwyr capeli oedd y rhan helaethaf o’r gymdeithas Gymreig; agorai capel newydd bob wythnos drwy’r rhan fwyaf o’r 1800au; dechreuodd Anghydffurfiaeth yn Llanfaches yn 1639 dan William Wroth; capel cyntaf y Bedyddwyr yn Llanilltud Gŵyr; Llanwenarth (1695) a Maesyronnen (1696–97) yw’r hynaf; Groes-wen (1742) y capel Methodistaidd Calfinaidd cyntaf; Pen-rhiw a Nanhoron yn hen ysguboriau; cyfrifiad 1851: 2,784 o gapeli ac 1,176 o eglwysi, tua 87 y cant yn Anghydffurfwyr; dros 150 o gapeli yn y Rhondda; tua phum mil erbyn y Rhyfel Byd Cyntaf; theatrau pregethu ag orielau ar dair ochr; y ffasâd wal hir, yna’r talcen â phlac; penseiri John Humphrey, George Morgan, Richard Owen, Beddoe Rees; y Parch. Thomas Thomas, Glandŵr; y Parch. William Jones, Ton Pentre, dros ddau gant o gapeli.",
         url="https://cadw.gov.wales/sites/default/files/2019-05/Chapels_in_Wales_EN_CY.pdf"),
    _src("ch-maes-cadw", "Cadw", "Cadw", "Maesyronnen United Reformed Chapel, Glasbury (listed building 8756, grade I)", *_CADW,
         "At the end of a lane near the top of a steep bank overlooking the Cilcenni Dingle; Henry Maurice (1672–1682) probably used ‘The Beudy’, a sub-medieval longhouse-derived farmhouse, for unauthorised meetings on the land of Charles Lewis Lloyd of Maesllwch; adapted for worship by dissenters and registered at Presteigne in 1696; leased for all time to the chapel elders by indenture of April 1720; a sundial, renewed in the C20, inscribed ‘Redeem thy misspent time that’s past’; one large room divided by slender C18 roof trusses into six bays, a segmental plaster vault, stone-flagged floor; an encapsulated cruck couple with traces of smoke blackening of the medieval house; a raised pulpit in the centre of the north side with boxed pews either side and a late C17–early C18 pew; listed grade I as the most important surviving building associated with the early Nonconformist movement in Wales.",
         "Ar ben lôn uwchben Cwm Cilcenni; mae’n debyg i Henry Maurice (1672–1682) ddefnyddio ‘Y Beudy’, ffermdy o dras tŷ hir, i gyfarfodydd anghyfreithlon ar dir Lloyd o Faesllwch; cofrestrwyd yn Llanandras yn 1696; les i’r blaenoriaid am byth, Ebrill 1720; deial haul ‘Redeem thy misspent time that’s past’; chwe chowlas, nenfwd bwaog o blastr, llawr llechfeini; nenfforch wedi’i duo gan fwg y tŷ canoloesol; pulpud ar y wal ogleddol a seddau bocs; Gradd I fel yr adeilad pwysicaf sydd wedi goroesi o’r mudiad Anghydffurfiol cynnar yng Nghymru.",
         url=_CR + "8756"),
    _src("ch-maes-coflein", "Coflein", "Coflein", "Maes-yr-Onnen Congregational Chapel (NPRN 8238)", *_RC,
         "Formed in 1692, with important associations with the history of Nonconformity in Wales; between 1672 and 1682 Henry Maurice probably used this sub-medieval longhouse-derived farmhouse for unauthorised meetings; registered at Presteigne in 1696; leased to the chapel elders in April 1720; refurbished around 1985; built in the vernacular style with its entrance in the long wall.",
         "Ffurfiwyd yn 1692, â chysylltiadau pwysig â hanes Anghydffurfiaeth yng Nghymru; rhwng 1672 a 1682 mae’n debyg i Henry Maurice ddefnyddio’r ffermdy hwn o dras tŷ hir i gyfarfodydd anghyfreithlon; cofrestrwyd yn Llanandras yn 1696; mynedfa yn y wal hir.",
         url="https://coflein.gov.uk/en/site/8238/", url_cy="https://coflein.gov.uk/cy/safle/8238/"),
    _src("ch-maes-landmark", "Landmark Trust", "Ymddiriedolaeth Landmark", "Maesyronnen Chapel, nr. Hay-on-Wye, Powys: history sheet",
         "The Landmark Trust", "Ymddiriedolaeth Landmark",
         "Registered at the Easter Quarter Session at Presteigne in 1697, ‘the earliest purpose-built Nonconformist chapel surviving unaltered in Wales’; the roof renewed in the 18th century; the earth floor covered in flagstones in the early 19th century; the simple furniture added bit by bit as the congregation could afford it; chapel and cottage adapted from an older building probably used for clandestine meetings of Dissenters after 1660; a cruck truss in the wall between chapel and cottage, the earlier timber-framed building perhaps a longhouse; the cottage housed the caretaker; the last caretaker Mrs Annie Lewis looked after the chapel for 52 years, gave birth to 15 children there, carried water from a well in the wood, kept the chapel clean, lit the black stove and opened the door; work on the cottage began in 1985; it can be rented for holidays.",
         "Cofrestrwyd yn Sesiwn Chwarter y Pasg yn Llanandras yn 1697, y capel Anghydffurfiol cynharaf yng Nghymru sydd wedi goroesi heb ei newid; llawr llechfeini ar ddechrau’r 1800au; dodrefn fesul tipyn fel y gallai’r gynulleidfa eu fforddio; wedi’i addasu o adeilad hŷn, tŷ hir efallai, â nenfforch yn y wal; y gofalwr olaf Mrs Annie Lewis, 52 o flynyddoedd, 15 o blant; dechreuodd y gwaith ar y bwthyn yn 1985; gellir ei logi ar wyliau.",
         url="https://cms.landmarktrust.org.uk/globalassets/3.-images-and-documents-to-keep/history-sheets/maesyronnen-chapel-history-sheet.pdf"),
    _src("ch-penrhiw-museum", "St Fagans", "Sain Ffagan", "Pen-rhiw Chapel", "Amgueddfa Cymru – Museum Wales, St Fagans", "Amgueddfa Cymru, Sain Ffagan",
         "First built in Drefach Felindre, Carmarthenshire, an area known as ‘Y Smotyn Du’, the black spot, by other Christian groups; by 1851 twenty-seven Unitarian chapels in Wales, seventeen in this area; Unitarians active in movements for factory reform, public health, prison reform and the rights of women; probably built as a barn and acquired by the Unitarians in 1777, ‘blwyddyn y tair caib’, the year of the three pickaxes; unadorned, as Unitarians believe colour and decoration are not necessary; each family maintained its own pew; a gallery added in 1870; a Welsh Not, quills and inkpots found under the floor, as the building was once a school; Dr Iorwerth Peate, the first curator, buried in its grounds; used for carol services at Christmas, Easter and harvest and for marriage blessings; moved to St Fagans 1956.",
         "O Dre-fach Felindre, ardal ‘Y Smotyn Du’; 27 o gapeli Undodaidd yng Nghymru yn 1851, 17 yn yr ardal hon; yr Undodiaid yn weithgar dros ddiwygio ffatrïoedd, iechyd y cyhoedd, carchardai a hawliau menywod; ysgubor a gafodd yr Undodiaid yn 1777, ‘blwyddyn y tair caib’; plaen a syml; pob teulu’n gofalu am ei sedd; oriel yn 1870; Welsh Not, cwils a photiau inc dan y llawr; Iorwerth Peate wedi’i gladdu yno; gwasanaethau’r Nadolig, y Pasg a’r cynhaeaf; symudwyd 1956.",
         url="https://museum.wales/stfagans/buildings/penrhiw_chapel/"),
    _src("ch-penrhiw-cadw", "Cadw", "Cadw", "Capel Pen-rhiw, Museum of Welsh Life, St Fagans (listed building 17385, grade II)", *_CADW,
         "A Unitarian chapel, complete with fittings, brought from Dre-fach Velindre; opened as a chapel in 1777 but may date from before then, thought to have been an outbuilding; re-erected at the museum in 1956; whitewashed rubble walls and a stone-slate roof; a single-cell chapel with a stone stair to an early C19 gallery (replacing a loft) on three sides; pews of differing design, possibly each family responsible for its own; an arcaded pew by the pulpit probably for elders, with one for deacons in front; listed as one of the first complete buildings re-erected at the museum.",
         "Capel Undodaidd o Dre-fach Felindre, ynghyd â’i gelfi; agorwyd yn gapel yn 1777, adeilad allan cyn hynny; ailgodwyd 1956; oriel o ddechrau’r 1800au ar dair ochr yn lle taflod; seddau gwahanol i bob teulu; sedd i’r blaenoriaid ac i’r diaconiaid; un o’r adeiladau cyflawn cyntaf a ailgodwyd yn yr amgueddfa.",
         url=_CR + "17385"),
    _src("ch-tab-cadw", "Cadw", "Cadw", "Capel Tabernacle, Morriston (listed building 11744, grade I)", *_CADW,
         "A grand chapel of 1870–72, known as ‘The Cathedral of Welsh Nonconformity’; by John Humphreys, architect, of Morriston; builder Daniel Edwards, builder and tinplate manufacturer, of Morriston; originally New Libanus Chapel; on a prominent sloping site visible from a large area to the east; a pedimented temple front with four pairs of Corinthian columns, surmounted by a tabernacle as pinnacle; a square tower with an octagonal steeple and clocks; a continuous gallery on iron columns sweeping down behind the pulpit; a shallow elliptical ribbed ceiling; the organ in a Gothic case with detached banks of pipes; a convex balustrade to the set fawr; pitch-pine benches arranged concentrically; a basement schoolroom; graded I as perhaps the most ambitious grand chapel in Wales, with a virtually unaltered interior and fittings. Source given: T. L. Evans, Y Cathedral Anghydffurfiol Cymraeg (1972).",
         "Capel mawreddog 1870–72, ‘Cadeirlan Anghydffurfiaeth Gymraeg’; gan John Humphreys o Dreforys; yr adeiladydd Daniel Edwards, gwneuthurwr alcam; Libanus Newydd yn wreiddiol; blaen teml â cholofnau Corinthaidd; tŵr â meindwr wythochrog; oriel ar golofnau haearn; organ mewn cas Gothig; y sêt fawr; ystafell ysgol; Gradd I fel y capel mawreddog mwyaf uchelgeisiol yng Nghymru efallai.",
         url=_CR + "11744"),
    _src("ch-tab-coflein", "Coflein", "Coflein", "Tabernacle Welsh Independent Chapel, Woodfield Street, Morriston (NPRN 8993)", *_RC,
         "Perhaps the most ambitious grand chapel in Wales, able to seat 1,480 people; built 1870–72 to the design of John Humphreys of Morriston, in the Classical style with a gable-entry plan; called ‘The Cathedral of Welsh Nonconformity’, originally the New Libanus Chapel; a continuous gallery, and an organ in a Gothic case with banks of pipes reaching to the ceiling.",
         "Y capel mawreddog mwyaf uchelgeisiol yng Nghymru efallai, yn dal 1,480 o bobl; codwyd 1870–72 i gynllun John Humphreys o Dreforys; ‘Cadeirlan Anghydffurfiaeth Gymraeg’, Libanus Newydd yn wreiddiol; oriel ddi-dor ac organ mewn cas Gothig.",
         url="https://coflein.gov.uk/en/site/8993/", url_cy="https://coflein.gov.uk/cy/safle/8993/"),
    _src("ch-tab-chapel", "Tabernacl", "Y Tabernacl", "Capel y Tabernacl, Treforys / Tabernacle Chapel, Morriston", "Capel y Tabernacl", "Capel y Tabernacl",
         "While essential building works continue to address ongoing dry rot, the chapel is currently open only for limited events (checked November 2026).",
         "Tra bo gwaith adeiladu hanfodol yn parhau i drin pydredd sych, dim ond ar gyfer digwyddiadau cyfyngedig y mae’r capel ar agor (gwiriwyd Tachwedd 2026).",
         url="https://www.morristontabernacl.org/history.php"),
])

REFS = {
 "chapels": dict(dwb=["william-wroth", "iorwerth-peate"], items=[
   (_B, "Anthony Jones", "Welsh Chapels", "National Museum of Wales, 1984",
    "The classic illustrated book on the chapels of Wales and how they were built.", "Y llyfr darluniadol clasurol am gapeli Cymru a sut y’u codwyd."),
   (_B, "T. L. Evans", "Y Cathedral Anghydffurfiol Cymraeg", "1972",
    "The history of the Tabernacl, Morriston, in Welsh.", "Hanes y Tabernacl, Treforys."),
   (_W, "John B. Hilling, Cadw", "Chapels in Wales: Conservation and Conversion", "cadw.gov.wales",
    "Cadw’s bilingual booklet on the story and architecture of the Welsh chapel.", "Llyfryn dwyieithog Cadw am hanes a phensaernïaeth y capel Cymreig.",
    "https://cadw.gov.wales/sites/default/files/2019-05/Chapels_in_Wales_EN_CY.pdf"),
   (_W, "The Landmark Trust", "Maesyronnen Chapel: history sheet", "landmarktrust.org.uk",
    "The farmhouse that became a chapel, and its caretakers.", "Y ffermdy a ddaeth yn gapel, a’i ofalwyr.",
    "https://cms.landmarktrust.org.uk/globalassets/3.-images-and-documents-to-keep/history-sheets/maesyronnen-chapel-history-sheet.pdf"),
   (_W, "Amgueddfa Cymru", "Pen-rhiw Chapel", "museum.wales",
    "The Unitarian chapel of 1777 at St Fagans.", "Capel Undodaidd 1777 yn Sain Ffagan.",
    "https://museum.wales/stfagans/buildings/penrhiw_chapel/"),
 ]),
}
