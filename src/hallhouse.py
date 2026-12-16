# Long read: the medieval hall-houses of Wales (Llwyn Celyn, Bryndraenog, Tretower Court). Batch 2 of the historic
# buildings section Ifan asked for on 17 November 2026 ("Also other historic buildings and architecture in Wales").
# Read for it (through tools/text_research_in.json, 17 Nov): Coflein 45109 and Cadw listing 1937 (Llwyn Celyn), the
# Landmark Trust history sheet, McCarroll et al. 2019 (Dendrochronologia 58, CC BY), The Art Newspaper 2018;
# Coflein 81056, Cadw 8792 and the RCAHMW blog (Bryndraenog); Coflein 16305, the Gatehouse record and Cadw
# (Tretower). Dates differ: Cadw and Coflein's older note give Llwyn Celyn c.1480-1500, the isotope dating (2019)
# gives shortly after 1420, which the page follows and explains. Gatehouse quotes an older felling date of 1470 for a
# Tretower hall beam; the page follows the 2010 dating in Coflein (winters 1454/5 and 1455/6).
# The RCAHMW blog prints the Bryndraenog line as "o galch a gŵydd"; its English "lime and timber" shows the word is
# gwŷdd (timber), which the page prints.
from refs import B as _B, W as _W
from longhouse import FIGS as _LHF

_C = "https://creativecommons.org/licenses/"
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


TOP = "Llwyn Celyn - geograph.org.uk - 8343472.jpg"
TOP_CREDIT = ("A J Paxton", _SA2[0], _SA2[1],
              "Llwyn Celyn below the Black Mountains, a hall-house built soon after 1420 and restored by the Landmark Trust",
              "Llwyn Celyn wrth droed y Mynyddoedd Duon, neuadd-dŷ a godwyd yn fuan wedi 1420 ac a adferwyd gan Ymddiriedolaeth Landmark")

FIGS = {
    "hendre-hearth": _LHF["hendre-hearth"],
    "llwyn-hall": _f("Llwyn Celyn, Great hall looking towards the high end and solar - geograph.org.uk - 8419739.jpg", "A J Paxton", _SA2,
                     "The hall at Llwyn Celyn, looking to the high end, where the master’s table stood, and the door to the solar",
                     "Neuadd Llwyn Celyn, yn edrych tua’r pen uchaf, lle safai bwrdd y meistr, a’r drws i’r ystafell olau", 4000, 3000),
    "llwyn-roof": _f("Roof trusses of the great hall, Llwyn Celyn - geograph.org.uk - 8419792.jpg", "A J Paxton", _SA2,
                     "The arch-braced roof of the hall at Llwyn Celyn, its oak felled about 1420",
                     "To bwaog neuadd Llwyn Celyn, a’i dderw wedi’i gwympo tua 1420", 4000, 3000),
    "tret-court": _f("The courtyard at Tretower Court - geograph.org.uk - 3837873.jpg", "David Smith", _SA2,
                     "The courtyard at Tretower Court, with the timber gallery of the north range",
                     "Cwrt Llys Tretŵr, ag oriel bren y rhes ogleddol", 1600, 1081),
    "tret-hall": _f("Tretower Court, The Great Hall - geograph.org.uk - 6129295.jpg", "Michael Garlick", _SA2,
                    "The great hall of Tretower Court, laid for a feast of the 1460s, with the painted cloth of the Vaughans behind the high table",
                    "Neuadd fawr Llys Tretŵr, wedi’i gosod ar gyfer gwledd o’r 1460au, â lliain paentiedig y Fychaniaid y tu ôl i’r bwrdd uchel", 7509, 5007),
    "tret-roof": _f("Tretower Court, The Great Hall, original c15th roof - geograph.org.uk - 6129298.jpg", "Michael Garlick", _SA2,
                    "The roof of the great hall at Tretower, its timber felled in the winters of 1454–55 and 1455–56",
                    "To neuadd fawr Tretŵr, a’i goed wedi’u cwympo yng ngaeafau 1454–55 a 1455–56", 7555, 5036),
}

from hallhouse_en import P as _EN  # noqa: E402
from hallhouse_cy import P as _CY  # noqa: E402

STORY = dict(id="hall-houses", era="medieval", art="castle", mins=12, figs=FIGS,
  people=["william-herbert", "lewys-glyn-cothi"],
  places=["tretower", "llanthony", "stfagans"],
  events=[],
  links=[("place-tretower.html", "Tretower Court and Castle", "Llys a Chastell Tretŵr"),
         ("place-llanthony.html", "Llanthony Priory, whose lands Llwyn Celyn stood on", "Priordy Llanddewi Nant Hodni, y safai Llwyn Celyn ar ei dir"),
         ("story-welsh-longhouse.html", "The Welsh longhouse", "Y tŷ hir"),
         ("topic-buildings.html", "Houses and buildings of Wales: all the pages", "Tai ac adeiladau Cymru: yr holl dudalennau")],
  en="Halls of the uchelwyr: the great medieval houses of Wales",
  cy="Neuaddau’r uchelwyr: tai mawr canoloesol Cymru",
  sumEn="After Glyndŵr’s rising the Welsh gentry built great open halls, where the household feasted and the poets sang. Walk into Llwyn Celyn (about 1420), Bryndraenog, ‘a proud maiden of lime and timber’ (1436), and Sir Roger Vaughan’s Tretower Court.",
  sumCy="Wedi gwrthryfel Glyndŵr cododd uchelwyr Cymru neuaddau agored mawr, lle gwleddai’r aelwyd a chanai’r beirdd. Camwch i mewn i Lwyn Celyn (tua 1420), Bryndraenog, ‘morwyn falch o galch a gwŷdd’ (1436), a Llys Tretŵr Syr Roger Vaughan.",
  pEn=_EN, pCy=_CY)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, url_cy=None, lang="en"):
    d = dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)
    if url_cy:
        d["url_cy"] = url_cy
    return key, d


_RC = ("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein")
_CADW = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id="

CITES = dict([
    _src("hh-llwyn-coflein", "Coflein", "Coflein", "Llwyn-Celyn (NPRN 45109)", *_RC,
         "A late medieval open hall, once dated 1480–1500, ‘one of the most remarkable surviving stone houses in Monmouthshire’, with a storeyed end and a solar block, smoke-blackened roofs, floors and chimneys put in in the 1600s; a high table dated 1690, recorded in 1906, now in Llanthony Abbey House; derelict when the Landmark Trust acquired it in 2014 and restored it for £4.2m (including £2.5m from the Heritage Lottery Fund); leather shoes found hidden inside a wall; isotope-assisted dendrochronology, used for the first time, dated the building to 1420.",
         "Neuadd agored o ddiwedd yr Oesoedd Canol, a ddyddiwyd gynt i 1480–1500, un o dai carreg mwyaf rhyfeddol Sir Fynwy; pen deulawr ac adain olau, toeau’n ddu gan fwg, lloriau a simneiau o’r 1600au; bwrdd uchel â’r dyddiad 1690 yn Abaty Llanddewi Nant Hodni heddiw; yn adfail pan gafodd Ymddiriedolaeth Landmark ef yn 2014 a’i adfer am £4.2m; esgidiau lledr wedi’u cuddio mewn wal; dyddiwyd i 1420 drwy isotopau.",
         url="https://coflein.gov.uk/en/site/45109/", url_cy="https://coflein.gov.uk/cy/safle/45109/"),
    _src("hh-llwyn-cadw", "Cadw", "Cadw", "Llwyn-celyn Farmhouse, Crucorney (listed building 1937, grade I)", *_CADW,
         "On a knoll on the west side of Stanton, about 0.9 miles north-west of Llanvihangel Crucorney; red sandstone rubble with stone tile roofs; a late medieval open hall with a storeyed end and a solar block at right angles, with smoke-blackened roofs; floors and a main stack put in in the 1600s; the bench for the high table still attached to the dais partition; original doors to the service rooms, one ‘with a remarkable double ogee head with relief decoration in the spandrels’; an aisle truss, ‘the only one so far known in Monmouthshire’; the oak high table, 13 feet long and dated 1690, recorded in 1906 and now in Llanthony Abbey House; Peter Smith regards it as the most remarkable medieval stone house in Monmouthshire: ‘this very fine medieval hall-house survives complete’; listed grade I ‘as an exceptionally rare and important surviving medieval house’.",
         "Ar fryncyn ger Stanton, tua 0.9 milltir i’r gogledd-orllewin o Lanfihangel Crucornau; tywodfaen coch a tho teils carreg; neuadd agored ganoloesol â phen deulawr ac adain olau, toeau’n ddu gan fwg; lloriau a simnai o’r 1600au; mainc y bwrdd uchel ynghlwm wrth y pared o hyd; drws â phen ogee dwbl a cherfio boglynnog; cwpl ystlys, yr unig un y gwyddys amdano yn Sir Fynwy; bwrdd uchel derw 13 troedfedd â’r dyddiad 1690, yn Abaty Llanddewi Nant Hodni heddiw; i Peter Smith hwn yw’r mwyaf rhyfeddol o dai carreg canoloesol Sir Fynwy; gradd I.",
         url=_LB + "1937"),
    _src("hh-llwyn-landmark", "Landmark Trust", "Ymddiriedolaeth Landmark", "Llwyn Celyn, Lower Cwmyoy (history sheet)", "The Landmark Trust", "Ymddiriedolaeth Landmark",
         "Dated by timber analysis to 1420, built just as Wales emerged from Owain Glyn Dŵr’s rising; on the Llanthony Priory estate; very few vernacular Welsh houses survive from before 1400; a three-bay central hall open to fine roof timbers, the fire in the middle of the floor; the lord’s table at the high end, where the fixed bench is a rare survival; a cross-passage beyond a screen, then the buttery and pantry; a two-storey solar wing; carved doorheads with blank shields, the two in the cross-passage ‘exceptional in a Welsh domestic context’; a spere truss giving a view of the doorheads from the high table; perhaps built for the prior of Llanthony; the priory estates bought in 1546 by Nicholas Arnold; tenant farmers grew rich on long copyhold leases; about 1690 William Watkin, or his brother Thomas, ceiled the hall and put in a stair, chimney and bread oven; two old shoes, one of the 1600s, found hidden, possibly against witchcraft, and left in place under the eaves; the threshing barn now a space for the community and the beast house an interpretation room open in daylight hours.",
         "Wedi’i ddyddio i 1420, ar ddiwedd gwrthryfel Owain Glyndŵr; ar ystâd Priordy Llanddewi Nant Hodni; ychydig iawn o dai cyffredin Cymru sydd wedi goroesi o’r cyfnod cyn 1400; neuadd dri gofod agored a thân yng nghanol y llawr; mainc y bwrdd uchel wedi goroesi; llwybr croes, bwtri a phantri; adain olau ddeulawr; pennau drws cerfiedig eithriadol; cwpl pared; efallai i brior Llanddewi Nant Hodni; prynwyd yr ystâd yn 1546 gan Nicholas Arnold; tua 1690 rhoddodd William Watkin, neu ei frawd Thomas, nenfwd yn y neuadd, grisiau, simnai a ffwrn fara; dwy hen esgid wedi’u cuddio dan y bondo; yr ysgubor i’r gymuned a’r tŷ anifeiliaid yn ystafell ddehongli.",
         url="https://cms.landmarktrust.org.uk/globalassets/3.-images-and-documents-to-keep/history-sheets/llwyn-celyn.pdf"),
    _src("hh-llwyn-dendro", "Dendrochronologia", "Dendrochronologia", "Oxygen isotope dendrochronology of Llwyn Celyn; one of the oldest houses in Wales",
         "D. McCarroll, N. Loader, D. Miles, C. Stanford, R. Suggett, C. Bronk Ramsey, R. Cook, D. Davies and G. Young, Dendrochronologia 58 (2019), 125653",
         "D. McCarroll, N. Loader, D. Miles, C. Stanford, R. Suggett ac eraill, Dendrochronologia 58 (2019), 125653",
         "None of the oak timbers was suitable for ring-width dating, so stable oxygen isotopes from the latewood were used to cross-match and date all 14 samples; ‘The hall and solar cross-wing were constructed shortly after 1420CE, which is remarkably early’; the house was upgraded with timbers felled in the winter of 1695/6 by ceiling over the hall and putting in a chimney; ‘A substantial beast house was added a few years before the house was refurbished, emphasising the importance of cattle as the main source of wealth’; a small barn of 1843; ‘one of the most important domestic buildings in Wales’.",
         "Nid oedd yr un o’r trawstiau derw’n addas i’w dyddio drwy led y cylchoedd, felly defnyddiwyd isotopau ocsigen i ddyddio’r 14 sampl; codwyd y neuadd a’r adain olau yn fuan wedi 1420, ‘sy’n rhyfeddol o gynnar’; rhoddwyd nenfwd a simnai yn y neuadd â choed a gwympwyd yng ngaeaf 1695/6; codwyd tŷ anifeiliaid mawr ychydig ynghynt, gan ddangos pwysigrwydd gwartheg fel prif ffynhonnell cyfoeth; ysgubor fach o 1843; un o adeiladau domestig pwysicaf Cymru.",
         url="https://doi.org/10.1016/j.dendro.2019.125653"),
    _src("hh-llwyn-artnews", "The Art Newspaper", "The Art Newspaper", "How pioneering climate-change science dated one of Britain’s oldest houses",
         "Maev Kennedy, The Art Newspaper, 17 December 2018", "Maev Kennedy, The Art Newspaper, 17 Rhagfyr 2018",
         "The oak was felled in the winters of 1418–19 and 1420–21; the first time the stable-isotope method was used successfully to date an ancient building, more than half a century earlier than had been thought; restored from near-collapse by the Landmark Trust at a cost of £4.2m, its 200th and most complex building restoration; the last residents, the farming brothers Trevor and Lyndon Powell, were born and brought up there and moved out in 2014.",
         "Cwympwyd y derw yng ngaeafau 1418–19 a 1420–21; y tro cyntaf i’r dull isotopau ddyddio hen adeilad; adferwyd gan Ymddiriedolaeth Landmark am £4.2m, ei dau ganfed adferiad a’r mwyaf cymhleth; y brodyr Trevor a Lyndon Powell, a aned yno, a’i gadawodd yn 2014.",
         url="https://www.theartnewspaper.com/2018/12/17/how-pioneering-climate-change-science-dated-one-of-britains-oldest-houses"),
    _src("hh-bryn-cadw", "Cadw", "Cadw", "Bryndraenog, Beguildy (listed building 8792, grade I)", *_CADW,
         "Built from timber felled in 1436, probably by a rhyngyll, or reeve, responsible for judicial administration in the lordship of Maelienydd; praised by Ieuan ap Hywel Swrdal of Newtown in a poem to Llywelyn Fychan ab Ieuan of Bryndraenog, which calls it ‘a proud maiden of lime and timber’; a U-shaped plan, a three-bay great hall with base crucks, ‘one of seven C15 examples known in Wales’, with storeyed gabled wings; a storeyed porch, ‘an exceptional feature for the period’, its upper chamber perhaps a chapel or oratory; a gallery put in the hall in 1636; hidden above a plaster ceiling, three tiers of cusped windbraces and arcades of trefoiled ogee tracery; listed grade I ‘as an almost complete medieval house of lordship status’.",
         "Wedi’i godi o goed a gwympwyd yn 1436, gan ringyll arglwyddiaeth Maelienydd yn ôl pob tebyg; molwyd gan Ieuan ap Hywel Swrdwal o’r Drenewydd mewn cerdd i Lywelyn Fychan ab Ieuan, ‘morwyn falch o galch a gwŷdd’; cynllun U, neuadd dri gofod ar gyplau bôn, un o saith o’r 1400au yng Nghymru; cyntedd deulawr eithriadol, efallai’n gapel; oriel o 1636; to cain wedi’i guddio uwchben nenfwd plastr; gradd I fel tŷ canoloesol bron yn gyflawn o statws arglwydd.",
         url=_LB + "8792"),
    _src("hh-bryn-coflein", "Coflein", "Coflein", "Bryndraenog (NPRN 81056)", *_RC,
         "An early fifteenth-century timber-framed great house of remarkable craftsmanship, with a substantially complete plan and important literary associations; tree-ring dated to 1436.",
         "Tŷ mawr ffrâm bren o ddechrau’r bymthegfed ganrif, o grefftwaith rhyfeddol, â chynllun bron yn gyflawn a chysylltiadau llenyddol pwysig; wedi’i ddyddio drwy gylchoedd coed i 1436.",
         url="https://coflein.gov.uk/en/site/81056/", url_cy="https://coflein.gov.uk/cy/safle/81056/"),
    _src("hh-bryn-rcahmw", "Royal Commission", "Comisiwn Brenhinol", "Bryndraenog Welsh gentry medieval hall house",
         "Royal Commission on the Ancient and Historical Monuments of Wales, Heritage of Wales News, November 2010", "Comisiwn Brenhinol Henebion Cymru, Heritage of Wales News, Tachwedd 2010",
         "Under the modern carpets and plaster ceilings lies the evidence that this farmhouse began as a medieval hall of lordship status; timber felled in 1436, and an inscription records that the gallery round the hall was put in exactly two centuries later, in 1636; probably built by the rhingyll of the lordship of Maelienydd; the poem by Ieuan ap Hywel Swrdwal of Newtown to Llywelyn Fychan ab Ieuan ‘is testament to the former strength of the Welsh language’ there; a U-shaped plan with a three-bay hall and wings; ‘one of the best-preserved medieval homes in Wales’.",
         "Dan y carpedi modern a’r nenfydau plastr mae tystiolaeth mai neuadd uchelwr oedd y ffermdy hwn i gychwyn; coed a gwympwyd yn 1436, ac oriel a osodwyd union ddwy ganrif yn ddiweddarach, yn 1636; rhingyll Maelienydd a’i cododd yn ôl pob tebyg; cywydd Ieuan ap Hywel Swrdwal yn tystio i gryfder y Gymraeg yno; un o’r cartrefi canoloesol sydd wedi’u diogelu orau yng Nghymru.",
         url="https://heritageofwalesnews.blogspot.com/2010/11/bryndraenog-welsh-gentry-medieval-hall.html"),
    _src("hh-tret-coflein", "Coflein", "Coflein", "Tretower Court (NPRN 16305)", *_RC,
         "A mansion that took over from Tretower Castle as a residence; the north range of about 1300 with major alterations in the 1400s, the west range added in the 1400s, the gatehouse about 1480; tree-ring dating commissioned by Cadw with the Royal Commission (Vernacular Architecture 41, 2010): hall roof felling dates winter 1454/5 and winter 1455/6; ‘the hall and associated ranges at Tretower Court belong essentially to one building programme of the mid-fifteenth century’.",
         "Plasty a gymerodd le Castell Tretŵr fel cartref; y rhes ogleddol o tua 1300 wedi’i newid yn y 1400au, y rhes orllewinol o’r 1400au, y porthdy tua 1480; dyddio cylchoedd coed (2010): cwympwyd coed to’r neuadd yng ngaeafau 1454/5 a 1455/6; roedd y neuadd a’r rhesi’n un cynllun adeiladu o ganol y bymthegfed ganrif.",
         url="https://coflein.gov.uk/en/site/16305/", url_cy="https://coflein.gov.uk/cy/safle/16305/"),
    _src("hh-tret-gatehouse", "Gatehouse", "Gatehouse", "Tretower Court (The Gatehouse record)", "Philip Davis, The Gatehouse gazetteer", "Philip Davis, The Gatehouse gazetteer",
         "About 1450 Sir William Herbert gave Tretower to his elder half-brother Sir Roger Vaughan, who probably built the court: a west range with a great hall, solar, cross-passage, service rooms and kitchen, and a north range with a first-floor hall, solar, bed chamber and large guest room; Sir Thomas added the embattled gatehouse about 1480; sold in 1783 and used as a farm; the great hall has arched-brace trusses and wind braces; beech leaves pressed into the plaster between the roof trusses of the first-floor northern hall, and traces of red paint on the roof timbers.",
         "Tua 1450 rhoddodd Syr William Herbert Dretŵr i’w hanner brawd hŷn Syr Roger Vaughan, a gododd y llys yn ôl pob tebyg: rhes orllewinol â neuadd fawr, ystafell olau, llwybr croes a chegin, a rhes ogleddol â neuadd ar y llawr cyntaf; porthdy Syr Thomas tua 1480; gwerthwyd yn 1783 a’i droi’n fferm; dail ffawydd wedi’u gwasgu i’r plastr ac olion paent coch ar y trawstiau.",
         url="https://gatehouse-gazetteer.info/Welshsites/83.html"),
    _src("hh-tret-cadw", "Cadw", "Cadw", "More about Tretower Court", "Cadw", "Cadw",
         "The Vaughans abandoned Tretower Court shortly after 1700, and under tenant farmers its rooms became a home for pigs; bought for the nation in 1934; four decades of conservation, and a major restoration in 2010; the west range furnished as in the 1460s with modern replicas based on 15th-century evidence; a cupboard painted with the Vaughan device of a boy with a snake around his neck; a painted cloth behind the high table showing four scenes from the Vaughans’ lives, from Agincourt in 1415 to the siege of Harlech in 1468.",
         "Gadawodd y Fychaniaid y llys yn fuan wedi 1700, ac aeth ei ystafelloedd yn gartref i foch; prynwyd i’r genedl yn 1934; adferiad mawr yn 2010; y rhes orllewinol wedi’i dodrefnu fel yn y 1460au â chopïau; bathodyn bachgen â neidr am ei wddf; lliain paentiedig o Agincourt (1415) hyd at warchae Harlech (1468).",
         url="https://cadw.gov.wales/more-about-tretower-court"),
])

REFS = {
 "hall-houses": dict(items=[
   (_B, "Peter Smith", "Houses of the Welsh Countryside", "Royal Commission on the Ancient and Historical Monuments of Wales, HMSO, 1975; 2nd edition 1988",
    "The great survey of the old houses of Wales, with Llwyn Celyn and Bryndraenog among them.", "Yr arolwg mawr o hen dai Cymru, gan gynnwys Llwyn Celyn a Bryndraenog."),
   (_B, "Richard Suggett", "Houses and History in the March of Wales: Radnorshire 1400–1800", "Royal Commission on the Ancient and Historical Monuments of Wales, 2005",
    "Bryndraenog and the halls of Radnorshire, dated by their tree rings.", "Bryndraenog a neuaddau Maesyfed, wedi’u dyddio drwy gylchoedd coed."),
   (_B, "Sir Cyril Fox and Lord Raglan", "Monmouthshire Houses", "National Museum of Wales, 1951–54; 2nd edition 1994",
    "The classic study of the houses of Gwent, Llwyn Celyn among them.", "Yr astudiaeth glasurol o dai Gwent, gan gynnwys Llwyn Celyn."),
   (_W, "D. McCarroll and others", "Oxygen isotope dendrochronology of Llwyn Celyn", "Dendrochronologia 58, 2019 (free to read)",
    "How Llwyn Celyn was dated to 1420.", "Sut y dyddiwyd Llwyn Celyn i 1420.",
    "https://doi.org/10.1016/j.dendro.2019.125653"),
   (_W, "Cadw", "Tretower Court and Castle", "cadw.gov.wales",
    "Opening times and the story of the court.", "Oriau agor a hanes y llys.",
    "https://cadw.gov.wales/visit/places-to-visit/tretower-court-and-castle"),
   (_W, "Royal Commission on the Ancient and Historical Monuments of Wales", "Bryndraenog", "Coflein",
    "The Commission’s record of the hall of 1436.", "Cofnod y Comisiwn am neuadd 1436.",
    "https://coflein.gov.uk/en/site/81056/"),
 ]),
}
