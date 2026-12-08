# The Welsh longhouse, tŷ hir: people and cattle under one roof. A long read at /en/long-reads/welsh-longhouse and
# /cy/erthyglau/y-ty-hir (CY_NAMES in src/routes.py), with its pictures, sources and reading list.
# Asked for by Ifan, 17 November 2026: "Add a page about the Welsh Longhouse and link it to me". The first page of the
# historic buildings of Wales (Ifan, the same evening: "Also other historic buildings and architecture in Wales").
# The words are in src/longhouse_en.py and src/longhouse_cy.py (paragraph for paragraph).
# features.py adds STORY; cites.py adds CITES; build.py adds REFS; pictures.py adds TOP; places3.py links St Fagans.
#
# Read in full on GitHub (tools/text_research.py), November 2026: the St Fagans pages for Cilewent and Hendre'r-ywydd
# Uchaf (English and Welsh) and the museum's sheet on Hendre'r-ywydd, the Coflein records (NPRN 81107 Cilewent, 27306
# Hendre'r-ywydd, 301421 Hafodygarreg, 25784 Llannerch-y-cawr), Cadw's listings (13859, 13852, 6715), the Royal
# Commission's account of Nannerth-ganol (People's Collection Wales), the Clwyd-Powys Archaeological Trust's historic
# landscape reports for the Elan valley and the middle Wye, the Elan Valley Trust's pages for Hen Dy and Y Beudy, the
# Dictionary of Welsh Biography on Iorwerth Peate, and Country Life on the making of St Fagans.
# Where they differ: the museum says Cilewent was built in 1470 and Coflein's tree-ring date is about 1476 (both given);
# Cadw says Cilewent's old site is under the Claerwen reservoir, but the museum says that dam was never built and a
# bungalow replaced the house (the museum is followed). Nannerth-ganol's builder's sons were indicted for cattle theft
# in 1557 (RCAHMW); that is left out under the house rules (nothing negative about the people of Welsh history).
from refs import P as _O, B as _B, W as _W
from epynt import FIGS as _EPF
from longhouse_en import P as _EN
from longhouse_cy import P as _CY

_C = "https://creativecommons.org/licenses/"
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# The picture at the top of the page (EXTRA and PAGE in src/pictures.py): Cilewent at St Fagans
TOP = "Cilewent Farmhouse.jpg"
TOP_CREDIT = ("WelshDave", _SA4[0], _SA4[1],
              "Cilewent, the longhouse from the Claerwen valley, at St Fagans: the house and the cow-house under one stone roof",
              "Cilewent, y tŷ hir o Gwm Claerwen, yn Sain Ffagan: y tŷ a’r beudy dan yr un to carreg")

FIGS = {
    "cilewent-air": _f("Ffermdy Cilwent, Sain Ffagan, Caerdydd - 15c Cilwent longhouse at St Fagans, Caerdydd, Wales 09.jpg", "Llywelyn2000", _SA4,
                       "Cilewent from the air at St Fagans: the home and the cow-house in one long range under one roof, with the dairy behind and smoke rising from the hearth",
                       "Cilewent o’r awyr yn Sain Ffagan: y cartref a’r beudy mewn un rhes hir dan yr un to, y llaethdy y tu ôl a mwg yn codi o’r aelwyd", 2365, 1428),
    "cilewent-loft": _f("Old farmhouse Cil Ewent in its new home in the National Museum of Welsh life at St. Fagans (1503111).jpg", "Geoff Charles, National Library of Wales", _SA4,
                        "A bed under the roof at Cilewent, photographed by Geoff Charles after the house was rebuilt at the Welsh Folk Museum",
                        "Gwely dan y to yng Nghilewent, llun gan Geoff Charles wedi i’r tŷ gael ei ailgodi yn Amgueddfa Werin Cymru", 1653, 1250),
    "hendre-hearth": _f("Hendre'r ywydd open hearth.jpg", "Sionk", _SA4,
                        "The open hall of Hendre’r-ywydd Uchaf at St Fagans, with its hearth in the middle of the floor: the house has no chimney",
                        "Neuadd agored Hendre’r-ywydd Uchaf yn Sain Ffagan, a’i haelwyd yng nghanol y llawr: does dim simnai yn y tŷ", 1200, 800),
    "hendre": _f("Hendre'r-ywydd Uchaf Farmhouse (2).jpg", "Sionk", _SA4,
                 "Hendre’r-ywydd Uchaf from Llangynhafal, rebuilt at St Fagans: limewashed timber walls and a roof of wheat straw thatch over the house and the cow-house",
                 "Hendre’r-ywydd Uchaf o Langynhafal, wedi’i ailgodi yn Sain Ffagan: waliau pren wedi’u gwyngalchu a tho gwellt gwenith dros y tŷ a’r beudy", 1200, 800),
    "llannerch": _f("Llanerch Y Cawr - geograph.org.uk - 562733.jpg", "Philip Halling", _SA2,
                    "Llannerch-y-cawr in the Elan valley, a longhouse of the 1400s, restored in 1999",
                    "Llannerch-y-cawr yng Nghwm Elan, tŷ hir o’r 1400au, a adferwyd yn 1999", 640, 426),
    "ep-peate": _EPF["ep-peate"],
}

STORY = dict(id="welsh-longhouse", era="tudor", art="terrace", mins=11, figs=FIGS,
  people=["iorwerth-peate"],
  places=["stfagans"],
  events=[],
  links=[("place-stfagans.html", "St Fagans, where Cilewent and Hendre’r-ywydd Uchaf stand", "Sain Ffagan, lle saif Cilewent a Hendre’r-ywydd Uchaf"),
         ("person-iorwerth-peate.html", "Iorwerth Peate, founder of the Folk Museum", "Iorwerth Peate, sylfaenydd yr Amgueddfa Werin"),
         ("battle-bryn-glas-pilleth.html", "Bryn Glas, the summer of 1402", "Bryn Glas, haf 1402"),
         ("story-builth-longhouses.html", "Under One Roof: the longhouses of the Builth hills", "Dan yr Un To: tai hir bryniau Buallt"),
         ("story-epynt.html", "Cofiwch Epynt: the farms cleared in 1940", "Cofiwch Epynt: y ffermydd a gliriwyd yn 1940"),
         ("topic-buildings.html", "Houses and buildings of Wales: all the pages", "Tai ac adeiladau Cymru: yr holl dudalennau")],
  en="The Welsh longhouse: people and cattle under one roof",
  cy="Y tŷ hir: pobl a gwartheg dan yr un to",
  sumEn="The tŷ hir was the home of many farming families in upland Wales: the family at the top end, the cattle at the bottom, one door for both. Walk through Cilewent and Hendre’r-ywydd Uchaf, find Hafodygarreg, the earliest dated house in Wales (1402), and stay in Llannerch-y-cawr in the Elan valley.",
  sumCy="Y tŷ hir oedd cartref llawer o deuluoedd ffermio ucheldir Cymru: y teulu yn y pen uchaf, y gwartheg yn y pen isaf, un drws i’r ddau. Cerddwch drwy Gilewent a Hendre’r-ywydd Uchaf, dewch o hyd i Hafodygarreg, y tŷ cynharaf â dyddiad yng Nghymru (1402), ac arhoswch yn Llannerch-y-cawr yng Nghwm Elan.",
  pEn=_EN, pCy=_CY)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, url_cy=None, lang="en"):
    d = dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)
    if url_cy:
        d["url_cy"] = url_cy
    return key, d


_RC = ("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein")
_CADW = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_MW = ("Amgueddfa Cymru – Museum Wales, St Fagans", "Amgueddfa Cymru, Sain Ffagan")
_CPAT = ("Clwyd-Powys Archaeological Trust, historic landscape characterisation", "Ymddiriedolaeth Archaeolegol Clwyd-Powys, nodweddu tirwedd hanesyddol")
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id="

CITES = dict([
    _src("lh-cilewent-museum", "St Fagans", "Sain Ffagan", "Cilewent Farmhouse", *_MW,
         "Cilewent is a ‘tŷ hir’, a long house, where people and animals lived under the same roof, a type once common in mid and south Wales; built in Llansanffraid Cwmteuddwr near Rhayader in 1470 of timber, replaced by stone when enlarged in 1734 (the date carved above the entrance); cattle and horses in stalls on one side, the living room and the dairy on the other; people and animals came in by the same door and central passage; a male servant slept in the warm hay loft above the animals; the big fireplace heated and cooked, with a small pit at the back where a sick chicken was kept (‘Y cyw a fegir yn uffern yn uffern y myn fod’); the last people to live there, in the 1950s, kept their coats on inside in winter; rushlights; a cheese press made to look like furniture; a diet of milk and oats; offered to the museum in 1955 because it was on the site of a proposed dam in the Claerwen valley, which was never built; rebuilt at the museum in 1959; furnished to 1750.",
         "Tŷ hir yw Cilewent, lle byddai pobl ac anifeiliaid yn byw dan yr un to, math a oedd yn gyffredin yng nghanolbarth a de Cymru; codwyd yn Llansanffraid Cwmteuddwr ger Rhaeadr Gwy yn 1470 o bren, a’i ailgodi mewn carreg wrth ei helaethu yn 1734 (y dyddiad wedi’i gerfio uwchben y drws); gwartheg a cheffylau mewn corau ar un ochr, yr ystafell fyw a’r llaethdy ar y llall; un drws canolog i bobl ac anifeiliaid; gwas fferm yn cysgu yn y daflod uwchben yr anifeiliaid; y lle tân mawr, a’r ‘uffern’ yn ei gefn lle cedwid iâr sâl; y teulu olaf, yn y 1950au, yn gwisgo’u cotiau yn y tŷ; canhwyllau brwyn; gwasg gaws fel dodrefnyn; llaeth a cheirch; cynigiwyd i’r amgueddfa yn 1955 am ei fod ar safle argae arfaethedig yng Nghwm Claerwen, na chodwyd; ailgodwyd yn 1959; wedi’i ddodrefnu fel 1750.",
         url="https://museum.wales/stfagans/buildings/cilewent/", url_cy="https://amgueddfa.cymru/sainffagan/adeiladau/cilewent/"),
    _src("lh-cilewent-coflein", "Coflein", "Coflein", "Cil-Oerwynt Farmhouse; Cilewent Farmhouse (NPRN 81107)", *_RC,
         "House and cowhouse units; fireplace stone stairs, cruck trusses in the cowhouse, oven under the stairs, dated 1734 on the door frame; a cruck-framed hall dated by dendrochronology to AD 1476 (Suggett 1996); formerly had opposite doors, one now blocked; the usual loft above, lit by a dormer window; rebuilt at St Fagans.",
         "Unedau tŷ a beudy; grisiau carreg wrth y lle tân, cyplau yn y beudy, ffwrn dan y grisiau, 1734 ar ffrâm y drws; neuadd ar ffrâm gyplau a ddyddiwyd drwy gylchoedd coed i 1476 (Suggett 1996); dau ddrws gyferbyn gynt, un wedi’i gau; y daflod arferol uwchben; ailgodwyd yn Sain Ffagan.",
         url="https://coflein.gov.uk/en/site/81107/", url_cy="https://coflein.gov.uk/cy/safle/81107/"),
    _src("lh-cilewent-cadw", "Cadw", "Cadw", "Cilewent Farmhouse, Museum of Welsh Life, St Fagans (listed building 13859, grade II)", *_CADW,
         "Long-house brought from Dyffryn Claerwen and re-erected in the museum in 1959; crucks dendro-dated to about 1470 but largely rebuilt in the early or mid 18th century, probably 1734 (date carved on the main doorway), with only the two cruck trusses in the cowhouse remaining from the earlier period; one main entrance for both house and cow-house; a peat house and sheep pens in the yard; the Museum Council in 1943 hoped for ‘a Wales in miniature where in the confined area of one hundred acres the visitor will be able to wander through time and space’; listed as one of the first complete buildings re-erected at the museum, ‘of considerable historic interest as one of the early exhibits’.",
         "Tŷ hir o Ddyffryn Claerwen a ailgodwyd yn yr amgueddfa yn 1959; cyplau tua 1470 ond ailgodwyd y rhan fwyaf yn gynnar neu ganol y ddeunawfed ganrif, 1734 yn ôl pob tebyg (y dyddiad ar y prif ddrws), a dim ond y ddau gwpl yn y beudy’n aros; un brif fynedfa i’r tŷ a’r beudy; tŷ mawn a chorlannau defaid yn y buarth; breuddwyd Cyngor yr Amgueddfa yn 1943 am ‘Gymru fechan’ o gan erw; rhestrwyd fel un o’r adeiladau cyflawn cyntaf i’w hailgodi.",
         url=_LB + "13859"),
    _src("lh-hendre-museum", "St Fagans", "Sain Ffagan", "Hendre’r-ywydd Uchaf Farmhouse", *_MW,
         "A late-medieval cruck-framed hall-house built in 1508, typical of the better class of Welsh farmhouse in the late Middle Ages; five bays, the lower two for cattle and horses, the centre a work-room, the upper two the open hall and a bedroom; timber-framed walls in-filled with wattle and daubed with clay, limewashed; the open hearth in the centre of the hall, smoke escaping through the roof and the unglazed windows; from Llangynhafal, Denbighshire; moved to St Fagans 1956, opened to the public 1962.",
         "Neuadd-dŷ ar ffrâm gyplau o ddiwedd yr Oesoedd Canol, a godwyd yn 1508; pum gofod, y ddau isaf i wartheg a cheffylau, y canol yn weithdy, y ddau uchaf yn neuadd agored ac ystafell wely; waliau ffrâm bren â phleth a chlai, wedi’u gwyngalchu; aelwyd agored yng nghanol y neuadd; o Langynhafal, Sir Ddinbych; symudwyd 1956, agorwyd 1962.",
         url="https://museum.wales/stfagans/buildings/hendrerywydd/"),
    _src("lh-hendre-sheet", "Amgueddfa Cymru", "Amgueddfa Cymru", "Hendre’r-ywydd Uchaf Farmhouse (visitor sheet)", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "First built in 1508 in Llangynhafal; a dividing wall, the family on one side and the cows on the other; Robet Foulks and his family lived here and the house stayed with his family for two generations; what a yeoman farmer’s home looked like when Henry VII was king; four sets of oak crucks, curved timbers from the ground to the top of the roof like a giant ‘A’; probably an open fire in the middle of the hall, smoke leaving through the open windows; wattle and daub walls, limewashed.",
         "Codwyd yn 1508 yn Llangynhafal; wal yn rhannu’r teulu a’r gwartheg; Robet Foulks a’i deulu’n byw yma am ddwy genhedlaeth; cartref iwmon pan oedd Harri VII yn frenin; pedwar pâr o gyplau derw fel ‘A’ anferth; tân agored yng nghanol y neuadd; waliau plethwaith a chlai, wedi’u gwyngalchu.",
         url="https://museum.wales/media/9673/Hendrer_ywydd_Uchaf.en.pdf"),
    _src("lh-hendre-blog", "Amgueddfa Cymru blog", "Blog Amgueddfa Cymru", "Finding Hendre’r Ywydd", "Amgueddfa Cymru – Museum Wales, blog", "Amgueddfa Cymru, blog",
         "A timber-framed building with no chimney, moved to St Fagans from Denbighshire, and lived in, quite comfortably it seems, until 1954.",
         "Adeilad ffrâm bren heb simnai, a symudwyd i Sain Ffagan o Sir Ddinbych; bu pobl yn byw ynddo hyd 1954.",
         url="https://museum.wales/blog/496/Finding-Hendrer-Ywydd/"),
    _src("lh-hendre-coflein", "Coflein", "Coflein", "Hendre’r-Ywydd Uchaf, Llangynhafal (NPRN 27306)", *_RC,
         "A single-storey timber-framed medieval house with four cruck trusses, dating from around 1470–1500; wheat straw thatch on oak rods; wattle-and-daub panels; earth floors; living quarters at one end and a cowhouse at the other; the cowhouse divided into two by a cruck truss, each section with its own entrance; a hall, bed-chamber and service room; dismantled and re-erected at the Welsh Folk Museum.",
         "Tŷ canoloesol unllawr ar ffrâm bren â phedwar cwpl, tua 1470–1500; to gwellt gwenith ar wiail derw; paneli plethwaith a chlai; lloriau pridd; y cartref yn un pen a beudy yn y llall, y beudy wedi’i rannu’n ddau gan gwpl, a mynedfa i bob rhan; ailgodwyd yn yr Amgueddfa Werin.",
         url="https://coflein.gov.uk/en/site/27306/", url_cy="https://coflein.gov.uk/cy/safle/27306/"),
    _src("lh-hendre-cadw", "Cadw", "Cadw", "Hendre’r-ywydd Uchaf Farmhouse, St Fagans (listed building 13852, grade II)", *_CADW,
         "Brought from Llangynhafal, late medieval, said to have been built in 1508; re-erected to resemble its original form, four cruck trusses, the three-roomed house completely partitioned off from the two-unit outbuilding by an internal timber-framed wall; timber-framed walling with wattle-and-daub panels, limewashed; wheat straw thatch on an underthatch of oak rods; earth floors; re-erected at the museum in 1962.",
         "O Langynhafal, o ddiwedd yr Oesoedd Canol, 1508 yn ôl y sôn; pedwar cwpl, y tŷ tair ystafell wedi’i bared yn llwyr oddi wrth yr adeilad allan dwy uned; waliau plethwaith a chlai wedi’u gwyngalchu; to gwellt gwenith; ailgodwyd yn 1962.",
         url=_LB + "13852"),
    _src("lh-hafod-coflein", "Coflein", "Coflein", "Hafodygarreg, Erwood (NPRN 301421)", *_RC,
         "A stone-built two-storey farmhouse with a surviving medieval cruck truss of a former hall-house; the cruck spere-truss partition has elaborate cusped braces; tree-ring dating commissioned by RCAHMW gave a felling date of summer 1402 for the surviving cruck (Vernacular Architecture 35, 2004): ‘Hafodygarreg is the earliest precisely-dated house in Wales’; the open-hall house developed into a stone-walled storeyed house of hearth-passage type, with a fireplace inserted against the cruck truss and a fireplace stair; the hall ceiling and fireplace were inserted in the mid-1570s, felling date winter 1574/5 (Vernacular Architecture 41, 2010).",
         "Ffermdy carreg deulawr â chwpl canoloesol wedi goroesi o hen neuadd-dŷ; breichiau bwaog cywrain i’r cwpl pared; rhoddodd dyddio cylchoedd coed y Comisiwn haf 1402 fel dyddiad torri’r pren: ‘Hafodygarreg yw’r tŷ cynharaf yng Nghymru â dyddiad manwl’; datblygodd yn dŷ carreg deulawr o fath lle-tân-a-llwybr; gosodwyd nenfwd a lle tân yn y neuadd yng nghanol y 1570au (gaeaf 1574/5).",
         url="https://coflein.gov.uk/en/site/301421/", url_cy="https://coflein.gov.uk/cy/safle/301421/"),
    _src("lh-llannerch-cadw", "Cadw", "Cadw", "Llannerch-y-Cawr, Elan Valley (listed building 6715, grade II*)", *_CADW,
         "Probably built in the second half of the 15th century, possibly by Ieuan Gwrgan, whose descendant Howell Hir ap David ap Llewelyn ap Ieuan Gwrgan sold it in 1548; a stone-built, cruck-framed hall house open to the roof, with passage and lower house; in the first half of the 17th century converted to a storeyed longhouse in two phases, first a large fireplace with integral stone winding stair inserted in the hall, then the lower end rebuilt as a cow house reusing former cruck trusses; owned by the Lewis family, styled ‘gentlemen’, from 1548 to the early 19th century, then sold to the Corporation of Birmingham for the Elan Valley reservoirs; uninhabited from the mid 1950s, restored in the late 1990s; ‘built into a slope with the house at the upper end’; the hall keeps two pairs of crucks and a late 15th-century post-and-panel screen; the cow house keeps an axially aligned cobbled floor; listed grade II* as it ‘clearly illustrates the process of converting a late medieval hall house to a sub-medieval storeyed longhouse’.",
         "Codwyd yn ail hanner y bymthegfed ganrif, efallai gan Ieuan Gwrgan, a’i ddisgynnydd Hywel Hir ap Dafydd ap Llywelyn ap Ieuan Gwrgan a’i gwerthodd yn 1548; neuadd-dŷ carreg ar ffrâm gyplau; troswyd yn dŷ hir deulawr mewn dau gam yn hanner cyntaf yr ail ganrif ar bymtheg; eiddo i deulu Lewis, ‘gentlemen’, o 1548; gwerthwyd i Gorfforaeth Birmingham ar gyfer cronfeydd Cwm Elan; gwag o ganol y 1950au, adferwyd ddiwedd y 1990au; y tŷ yn y pen uchaf; dau bâr o gyplau a phared o ddiwedd y 1400au; llawr cerrig crynion yn y beudy; gradd II*.",
         url=_LB + "6715"),
    _src("lh-llannerch-coflein", "Coflein", "Coflein", "Llanerch-y-Cawr; Llannerch-y-Cawr (NPRN 25784)", *_RC,
         "Welsh longhouse, stone on rock, stone slate roof; panelling, chamfered beams, stone spiral stairs, open fire, communicating cattle bower; past Baptist meeting place; a classic stone-built longhouse with cruck-framed hall-house origins; the crucks failed to date, but the inserted fireplace was dated 1588/9 (Vernacular Architecture 30, 1999).",
         "Tŷ hir Cymreig, carreg ar graig, to llechi carreg; paneli, trawstiau, grisiau tro carreg, tân agored, beudy cysylltiedig; man cyfarfod y Bedyddwyr gynt; dyddiwyd y lle tân a osodwyd i 1588/9.",
         url="https://coflein.gov.uk/en/site/25784/", url_cy="https://coflein.gov.uk/cy/safle/25784/"),
    _src("lh-elan-trust", "Elan Valley Trust", "Ymddiriedolaeth Cwm Elan", "Hen Dy and Y Beudy, Llannerch y Cawr Longhouse", "Elan Valley Trust", "Ymddiriedolaeth Cwm Elan",
         "Hen Dy, the upper part of Llannerch y Cawr Longhouse, was the residential section; Y Beudy, the lower part, was the livestock section and keeps its cobbled and flagstone floors; a grade II* listed building restored in 1999 and let as two self-catering homes; near the Dôl y Mynach reservoir in the Claerwen valley, 7 miles from Rhayader and about 4.5 miles from the Elan Valley Visitor Centre; off-grid, with no phone signal or wifi.",
         "Hen Dy, rhan uchaf tŷ hir Llannerch y Cawr, oedd y rhan fyw; Y Beudy, y rhan isaf, oedd lle’r anifeiliaid, â’i loriau cerrig crynion a llechi; gradd II*, adferwyd 1999, dau dŷ gwyliau; ger cronfa Dôl y Mynach yng Nghwm Claerwen, 7 milltir o Raeadr Gwy.",
         url="https://elanvalley.org.uk/stay/y-beudy"),
    _src("lh-nannerth-rcahmw", "Royal Commission", "Comisiwn Brenhinol", "A Welsh Longhouse: Nannerth-ganol",
         "Royal Commission on the Ancient and Historical Monuments of Wales, People’s Collection Wales", "Comisiwn Brenhinol Henebion Cymru, Casgliad y Werin Cymru",
         "Nannerth-ganol was a substantial stone-built range with thick walls and an intercommunicating house and cowhouse that could be secured from the inside; cruck-framed, with a fireplace later inserted against the cruck; ‘the unusually tall and slender chimney expressed the pride of the owner of Nannerth-ganol in his new, heated house’; the cruck timber was felled in the mid-16th century and building was well under way in spring 1556; ‘This homestead was not a poor man’s house. The builder of Nannerth-ganol could probably have afforded to build a house of a different type if he had wanted to’; longhouses ‘offered additional security for over-wintered stock in areas prone to livestock theft’.",
         "Rhes garreg sylweddol â waliau trwchus, tŷ a beudy a agorai i’w gilydd ac y gellid eu cloi o’r tu mewn; ffrâm gyplau, a lle tân yn erbyn y cwpl yn ddiweddarach; y simnai dal a main yn dangos balchder y perchennog; torrwyd y pren yng nghanol yr unfed ganrif ar bymtheg, a’r gwaith ar droed yng ngwanwyn 1556; nid tŷ dyn tlawd; rhoddai tai hir ddiogelwch ychwanegol i anifeiliaid dros y gaeaf.",
         url="https://www.peoplescollection.wales/story/378146", url_cy="https://www.casgliadywerin.cymru/story/378146"),
    _src("lh-cpat-elan", "Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys", "Elan Valley historic landscape: the medieval period", *_CPAT,
         "Ciloerwynt (Cilewent) lay in an encroachment in the Claerwen valley first recorded in a document of 1568 in which the owner is styled ‘yeoman’ farmer; moved to St Fagans and replaced by a new bungalow; a cruck-built hall tree-ring dated to about 1476; its later form, with a lintel dated 1734, a single-storey longhouse with a living-room and fireplace at one end and accommodation for cattle, calves and horses at the other, ‘perhaps mirroring the form of the 15th-century building’; stone upland longhouses built in the later 16th to earlier 18th centuries; Llannerch-y-cawr, now owned by the Elan Valley Trust, remodelled from a late 15th- to early 16th-century cruck-built two-bay hall; ‘One of the most distinctive features of the longhouse was the juxtaposition of living rooms at the upper end and cattle byre or cow-house at the lower end’.",
         "Roedd Ciloerwynt (Cilewent) ar dir a gaewyd yng Nghwm Claerwen, a enwir gyntaf mewn dogfen o 1568 lle gelwir y perchennog yn iwmon; byngalo yn ei le; neuadd ar gyplau tua 1476; ei ffurf ddiweddarach, â 1734 ar y capan drws, yn dŷ hir unllawr; codwyd tai hir carreg o ddiwedd yr unfed ganrif ar bymtheg hyd ddechrau’r ddeunawfed; Llannerch-y-cawr yn eiddo i Ymddiriedolaeth Cwm Elan; ystafelloedd byw yn y pen uchaf a’r beudy yn y pen isaf yw nodwedd amlycaf y tŷ hir.",
         url="https://cpat.org.uk/projects/longer/histland/elan/evmedi.htm"),
    _src("lh-cpat-midwye", "Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys", "Middle Wye Valley historic landscape: buildings", *_CPAT,
         "Many early farmhouses began life as multipurpose buildings of longhouse type, with a central hall and accommodation for animals at one end and for the family at the other; ‘a noticeable concentration in the former welshries of the lordships of Talgarth and Hay, in the foothills of the Black Mountains, where there had evidently been an emphasis upon cattle rearing from medieval times’; a chimney inserted into the open hall in the late 16th or early 17th century and the walls rebuilt in stone; stone came to be more commonly used in the 17th century, perhaps because of the quarries and the growing scarcity of timber.",
         "Dechreuodd llawer o ffermdai cynnar fel adeiladau amlbwrpas o fath y tŷ hir, â neuadd yn y canol, anifeiliaid yn un pen a’r teulu yn y llall; crynhoad amlwg yn hen ardaloedd Cymreig arglwyddiaethau Talgarth a’r Gelli, yng ngodre’r Mynyddoedd Duon, lle magwyd gwartheg ers yr Oesoedd Canol; simneiau yn y neuaddau agored ddiwedd yr unfed ganrif ar bymtheg a waliau’n cael eu hailgodi mewn carreg; carreg yn fwy cyffredin yn yr ail ganrif ar bymtheg wrth i bren brinhau.",
         url="https://www.cpat.org.uk/projects/longer/histland/midwye/mwarchit.htm"),
    ("lh-peate-dwb", dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="Peate, Iorwerth Cyfeiliog (1901–1982), Curator of the Welsh Folk Museum, 1948–1971, scholar and poet",
                          by=("Trefor M. Owen, Dictionary of Welsh Biography, National Library of Wales", "Trefor M. Owen, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
                          note=("Born 27 February 1901 at Glan-llyn, Llanbryn-Mair; his father and grandfather were carpenters in the old tradition; ‘his pioneering volume, The Welsh House’, inspired by Åke Campbell’s work on Irish houses, appeared in 1940 and earned him a D.Sc.; in 1948 he was appointed Keeper-in-Charge (later Curator) of the new Folk Museum at St Fagans and devoted his attention to the selection of buildings for re-erection there, as had been done at Skansen; he was a pioneer of the historical study of houses.",
                                "Ganed 27 Chwefror 1901 yng Nglan-llyn, Llanbryn-mair; seiri yn yr hen draddodiad oedd ei dad a’i daid; cyhoeddodd ei gyfrol arloesol The Welsh House yn 1940 ac ennill D.Sc. amdani; yn 1948 penodwyd ef yn Geidwad (wedyn Curadur) yr Amgueddfa Werin newydd yn Sain Ffagan, a rhoddodd ei sylw i ddewis adeiladau i’w hailgodi yno; arloeswr astudio hanes tai."),
                          url="https://biography.wales/article/s6-PEAT-CYF-1901", url_cy="https://bywgraffiadur.cymru/article/s6-PEAT-CYF-1901", lang="en")),
    _src("lh-countrylife", "Country Life", "Country Life", "How St Fagans Castle and its gardens were gifted to the nation of Wales to host a ‘truly national folk collection’",
         "Country Life (architecture)", "Country Life (pensaernïaeth)",
         "Three early acquisitions at St Fagans had been identified as under threat by Peate during fieldwork for his important volume, The Welsh House (1940): Abernodwydd farmhouse from Montgomeryshire, ‘Cilewent, from Radnorshire, … a longhouse initially built in the late 15th century’, and Llainfadyn, a quarryman’s cottage of 1762; Peate wanted ‘a “Wales in miniature” where the visitor can wander … from the sixteenth century to the twentieth, from Anglesey to Monmouthshire’.",
         "Roedd Peate wedi gweld tri o adeiladau cynnar Sain Ffagan mewn perygl wrth wneud gwaith maes i The Welsh House (1940): Abernodwydd, Cilewent, tŷ hir o ddiwedd y bymthegfed ganrif, a Llainfadyn, bwthyn chwarelwr o 1762.",
         url="https://www.countrylife.co.uk/architecture/how-st-fagans-castle-and-its-gardens-was-gifted-to-the-nation-of-wales-to-host-a-truly-national-folk-collection-234525"),
    _src("lh-smith-coflein", "Coflein", "Coflein", "Peter Smith Collection: drawings for Houses of the Welsh Countryside", *_RC,
         "The Royal Commission keeps Peter Smith’s drawings for Houses of the Welsh Countryside (2nd edition, 1988), among them sheets of longhouse plans published as the book’s figures 110 and 111, and a distribution map of Welsh buildings with full crucks adapted from the first edition (London, 1975).",
         "Mae’r Comisiwn Brenhinol yn cadw lluniadau Peter Smith ar gyfer Houses of the Welsh Countryside (ail argraffiad, 1988), gan gynnwys cynlluniau tai hir (ffigurau 110 a 111) a map o adeiladau â chyplau llawn o’r argraffiad cyntaf (Llundain, 1975).",
         url="https://coflein.gov.uk/en/archive/6183449/"),
])

# ---------------------------------------------------------------- reading list
REFS = {
 "welsh-longhouse": dict(dwb=["iorwerth-peate"], items=[
   (_B, "Iorwerth C. Peate", "The Welsh House: A Study in Folk Culture", "Y Cymmrodor 47, Honourable Society of Cymmrodorion, 1940",
    "The pioneering study of the homes of the Welsh countryside, the longhouse among them.", "Yr astudiaeth arloesol o gartrefi cefn gwlad Cymru, gan gynnwys y tŷ hir."),
   (_B, "Peter Smith", "Houses of the Welsh Countryside", "Royal Commission on the Ancient and Historical Monuments of Wales, HMSO, 1975; 2nd edition 1988",
    "The great survey of the old houses of Wales, with maps and plans of the longhouses.", "Yr arolwg mawr o hen dai Cymru, â mapiau a chynlluniau o’r tai hir."),
   (_B, "Richard Suggett", "Houses and History in the March of Wales: Radnorshire 1400–1800", "Royal Commission on the Ancient and Historical Monuments of Wales, 2005",
    "Radnorshire’s houses, longhouses and Nannerth-ganol, dated by their tree rings.", "Tai Maesyfed, y tai hir a Nannerth-ganol, wedi’u dyddio drwy gylchoedd coed."),
   (_B, "Eurwyn Wiliam", "Man, Myth and Museum: Iorwerth C. Peate and the Making of the Welsh Folk Museum", "University of Wales Press, 2023",
    "How Peate searched for the Welsh house and built St Fagans.", "Sut y chwiliodd Peate am y tŷ Cymreig ac y creodd Sain Ffagan."),
   (_W, "Amgueddfa Cymru", "Cilewent Farmhouse", "museum.wales",
    "The longhouse from the Claerwen valley at St Fagans.", "Y tŷ hir o Gwm Claerwen yn Sain Ffagan.",
    "https://museum.wales/stfagans/buildings/cilewent/"),
   (_W, "Amgueddfa Cymru", "Hendre’r-ywydd Uchaf Farmhouse", "museum.wales",
    "The cruck-framed farmhouse of 1508 from Llangynhafal.", "Y ffermdy ar gyplau o 1508 o Langynhafal.",
    "https://museum.wales/stfagans/buildings/hendrerywydd/"),
   (_W, "Royal Commission on the Ancient and Historical Monuments of Wales", "Hafodygarreg, Erwood", "Coflein",
    "The earliest precisely dated house in Wales.", "Y tŷ cynharaf yng Nghymru â dyddiad manwl.",
    "https://coflein.gov.uk/en/site/301421/"),
   (_W, "Royal Commission on the Ancient and Historical Monuments of Wales", "A Welsh Longhouse: Nannerth-ganol", "People’s Collection Wales",
    "The Commission’s account of a longhouse of 1556 near Rhayader.", "Hanes y Comisiwn am dŷ hir o 1556 ger Rhaeadr Gwy.",
    "https://www.peoplescollection.wales/story/378146"),
   (_W, "Elan Valley Trust", "Hen Dy and Y Beudy, Llannerch y Cawr", "elanvalley.org.uk",
    "Stay in the house or the cow-house of a longhouse of the 1400s.", "Arhoswch yn nhŷ neu feudy tŷ hir o’r 1400au.",
    "https://elanvalley.org.uk/stay/y-beudy"),
 ]),
}
