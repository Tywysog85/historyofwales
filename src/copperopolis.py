# Copperopolis: wealth, smoke and the wider world: the companion long read to The Copper Kingdom (src/copper.py), at
# /en/long-reads/copperopolis and /cy/erthyglau/copperopolis (CY_NAMES in src/routes.py), with its pictures, sources and
# reading list. Written by Ifan himself and sent in full with ten numbered sources, 17 November 2026; his words are in
# src/copperopolis_en.py, with the Welsh translation in src/copperopolis_cy.py (paragraph for paragraph).
# features.py adds STORY; cites.py adds CITES; build.py adds REFS; pictures.py adds TOP.
#
# Checked against his ten sources, 17 November 2026 (each was read in full on GitHub, tools/text_research.py), and every
# fact he gives stands: the 1848 ores at the Hafod (Evans and Saunders), the 1787 penny (Amgueddfa Cymru 58.132/22),
# Great Marlow 1790 (Dictionary of Welsh Biography), the furnace and the fuel (Evans and Saunders, Journal of Global
# History), manillas, sugar and rum (Everywhere in Chains), the petition of 7 July 1788 against regulating the trade, the
# £70,000 and the Swansea and Neath society of 1822 (West Glamorgan Archive Service), the canal, Trevivian from about
# 1837 and the farmers' evidence of 1833 (Cadw), Henry Hussey Vivian 1845, 1855 and 1864 (Dictionary of Welsh Biography),
# LAC/126/D/1 and the Lower Swansea Valley Project of 1961 and 1967 (Richard Burton Archives). Nothing was changed but
# the house codes; his source list became chips beside the claims and the reading list below.
# The Copper Kingdom agrees with it: the petition is described as against regulation, and the Copperopolis event page
# now says 1961 (it said 1971). The jury's verdict in 1833 is on the Copper Kingdom's pages only, with its source (the
# Richard Burton Archives' own account of the case); this page, like Ifan's text, makes no claim about it.
from copper import FIGS as _CF, _f, _SA2, _src
from copperopolis_en import P as _EN
from copperopolis_cy import P as _CY
from refs import P as _O, B as _B, W as _W

# The picture at the top of the page: the Hafod works on the Tawe, painted by James Harris
TOP = _CF["hafod"][0]
TOP_CREDIT = ("James Harris, Glynn Vivian Art Gallery", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
              "The Hafod copper works of the Vivians on the River Tawe, painted by James Harris (Glynn Vivian Art Gallery)",
              "Gwaith copr yr Hafod, eiddo’r Vivianiaid, ar afon Tawe, wedi’i baentio gan James Harris (Oriel Gelf Glynn Vivian)")

FIGS = {k: _CF[k] for k in ("token", "williams", "hafod", "engine")}
FIGS["trevivian"] = _f("Aberdyberthi Street houses, Swansea - geograph.org.uk - 5953239.jpg", "Jaggery", _SA2,
                       "Aberdyberthi Street in the Hafod, one of the streets of Trevivian that the Vivians laid out from the late 1830s",
                       "Stryd Aberdyberthi yn yr Hafod, un o strydoedd Trevivian a osododd y Vivianiaid o ddiwedd y 1830au", 1024, 920)
FIGS["decay"] = _f("Swansea Scene of industrial decay in Landore Valley geograph-2183426-by-Ben-Brooksbank.jpg", "Ben Brooksbank", _SA2,
                   "The lower Swansea valley at Landore on 13 April 1962, a year after the Lower Swansea Valley Project began: old works and waste ground beside the Tawe",
                   "Cwm Tawe isaf yng Nglandŵr ar 13 Ebrill 1962, flwyddyn wedi i Brosiect Cwm Tawe Isaf ddechrau: hen weithfeydd a thir diffaith wrth y Tawe", 1024, 582)

STORY = dict(id="copperopolis", era="industrial", art="pit", mins=11, figs=FIGS,
  people=["thomas-williams-llanidan", "john-henry-vivian", "edward-hughes-kinmel"],
  places=["hafod", "parys", "waterfront-museum", "greenfield"],
  events=["The first copper works at Swansea", "The Parys Druid pennies", "Copperopolis", "The great copper smoke trial"],
  links=[("story-copper-kingdom.html", "The Copper Kingdom: Anglesey’s red mountain and the furnaces of Swansea", "Teyrnas y Copr: mynydd coch Môn a ffwrneisi Abertawe"),
         ("event-copperopolis.html", "Copperopolis on the timeline", "Copperopolis ar y llinell amser"),
         ("person-thomas-williams-llanidan.html", "Thomas Williams of Llanidan", "Thomas Williams o Lanidan"),
         ("place-hafod.html", "The Hafod copperworks", "Gwaith copr yr Hafod"),
         ("town-swansea.html", "Swansea", "Abertawe"),
         ("town-amlwch.html", "Amlwch", "Amlwch"),
         ("place-parys.html", "Mynydd Parys", "Mynydd Parys"),
         ("story-industry.html", "How Wales moved the world: the industrial revolution", "Sut y symudodd Cymru’r byd: y chwyldro diwydiannol")],
  en="Copperopolis: wealth, smoke and the wider world",
  cy="Copperopolis: cyfoeth, mwg a’r byd ehangach",
  sumEn="Ore crossed oceans to reach Swansea. Follow the copper, the people and the smoke that changed a Welsh valley: the Parys penny, Thomas Williams’s petition of 1788, the ores of four continents in the Hafod furnaces, the farmers’ smoke case of 1833 and the recovery of the lower Swansea valley from 1961.",
  sumCy="Croesai’r mwyn gefnforoedd i gyrraedd Abertawe. Dilynwch y copr, y bobl a’r mwg a newidiodd gwm yng Nghymru: ceiniog Parys, deiseb Thomas Williams yn 1788, mwynau pedwar cyfandir yn ffwrneisi’r Hafod, achos mwg y ffermwyr yn 1833 ac adfer cwm isaf Tawe o 1961.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- the sources beside the claims (Ifan's ten; cites.py adds them)
CITES = dict([
    _src("op-commodities", "Commodities of Empire", "Commodities of Empire", "Copper Ore: An Unlikely Global Commodity",
         "Chris Evans and Olivia Saunders, Commodities of Empire", "Chris Evans ac Olivia Saunders, Commodities of Empire",
         "In 1848 the Hafod, the world’s largest copper works, smelted ores from Fowey Consols in Cornwall and Wheal Friendship in Devon, from Cuba, and from the Burra Burra ‘Monster Mine’ in South Australia; Le Play wrote in 1848 that Swansea received ore from Cuba, Mexico, Colombia, Peru, Chile, Australia and New Zealand; the Swansea industry had always burnt mineral coal and depended on seaborne ore from Cornwall, which had ore but no fuel; changes to Britain’s tariffs in the late 1820s let ships fetch ore from any port; in the 1830s and 1840s Swansea’s furnaces made over 40 per cent of the world’s smelted copper.",
         "Yn 1848 toddai’r Hafod, gwaith copr mwyaf y byd, fwynau o Fowey Consols yng Nghernyw a Wheal Friendship yn Nyfnaint, o Giwba, ac o ‘Fwynfa Anghenfil’ Burra Burra yn Ne Awstralia; ysgrifennodd Le Play yn 1848 fod Abertawe’n cael mwyn o Giwba, Mecsico, Colombia, Periw, Chile, Awstralia a Seland Newydd; llosgai diwydiant Abertawe lo erioed, a dibynnai ar fwyn ar y môr o Gernyw, a oedd â mwyn ond dim tanwydd; gadawodd newidiadau i dollau Prydain ddiwedd y 1820au i longau gyrchu mwyn o unrhyw borthladd; yn y 1830au a’r 1840au gwnâi ffwrneisi Abertawe dros 40 y cant o gopr tawdd y byd.",
         url="https://commoditiesofempire.org.uk/research/research-journeys/copper-ore-an-unlikely-global-commodity/"),
    _src("op-token", "Amgueddfa Cymru", "Amgueddfa Cymru", "18th century token: Parys Mine Company penny (58.132/22)",
         "Amgueddfa Cymru – Museum Wales, collections online", "Amgueddfa Cymru, casgliadau ar-lein",
         "A copper penny token issued by the Parys Mine Company in 1787 by Thomas Williams, to pay his workmen and for local circulation, in answer to a great shortage of state coins; the tokens were widely used across Britain.",
         "Tocyn ceiniog copr a gyhoeddwyd gan Gwmni Mwynfa Parys yn 1787 gan Thomas Williams, i dalu ei weithwyr ac i’w ddefnyddio’n lleol, mewn ateb i brinder mawr o arian y wladwriaeth; defnyddid y tocynnau’n eang drwy Brydain.",
         url="https://museum.wales/collections/online/object/9d3a9a72-5d76-3914-b672-13522c1ff8f6/18th-century-token-Parys-Mine-Company-penny/"),
    _src("op-worldcopper", "Journal of Global History", "Journal of Global History", "A World of Copper: Globalizing the Industrial Revolution, 1830–1870",
         "Chris Evans and Olivia Saunders, Journal of Global History (2015), author’s manuscript", "Chris Evans ac Olivia Saunders, Journal of Global History (2015), llawysgrif yr awduron",
         "Swansea became the hub of a globally integrated heavy industry, which drew on skilled migrants, Chinese indentured servants and African slaves; a reverberatory furnace burnt several tons of coal to smelt one ton of ore, so the ore came to the coal; in the reverberatory furnace of the Welsh process coal burnt in a separate fire grate and the flames passed across the hearth, and the furnacemen watched and worked the charge through the furnace door, in a sequence of ten operations of roasting, smelting and refining.",
         "Daeth Abertawe’n ganolbwynt diwydiant trwm wedi’i gyd-blethu’n fyd-eang, a ddibynnai ar ymfudwyr medrus, gweision cytundeb o Tsieina a chaethweision o Affrica; llosgai ffwrnais adlewyrchol sawl tunnell o lo i doddi tunnell o fwyn, felly deuai’r mwyn at y glo; yn ffwrnais adlewyrchol y broses Gymreig llosgai glo mewn grât ar wahân ac âi’r fflamau ar draws yr aelwyd, a gwyliai’r ffwrneiswyr y llwyth a’i weithio drwy ddrws y ffwrnais, mewn cyfres o ddeg gweithred o rostio, toddi a phuro.",
         url="https://researchonline.ljmu.ac.uk/id/eprint/9526/1/World%20of%20Copper%20REVISION%202.pdf"),
    _src("op-chains", "Amgueddfa Cymru", "Amgueddfa Cymru", "Everywhere in Chains: Wales and Slavery",
         "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "Copper mines in Anglesey and copperworks in Swansea, Penclawdd and Holywell gained from the trade; copper and brass goods included manillas, used to buy enslaved people on the West African coast (10 to 60 manillas for a person, depending on the period); in the 1790s the West Indies took 24% of Britain’s copper exports, 90% of it from Wales, for the pans and stills of sugar and rum.",
         "Elwodd mwyngloddiau copr Môn a gweithfeydd copr Abertawe, Pen-clawdd a Threffynnon o’r fasnach; ymhlith y nwyddau copr a phres roedd manillas, a ddefnyddid i brynu pobl gaeth ar arfordir Gorllewin Affrica (10 i 60 manilla am berson, yn ôl y cyfnod); yn y 1790au âi 24% o allforion copr Prydain i India’r Gorllewin, 90% ohono o Gymru, i badelli a distyllfeydd siwgr a rym.",
         url="https://museum.wales/media/61131/Everywhere-in-Chains--Wales-and-Slavery--eBook--English.pdf"),
    _src("op-archives", "Archives Wales", "Archifau Cymru", "The events leading up to the emancipation of an American slave at Swansea",
         "David Morris, West Glamorgan Archive Service, 23 August 2020", "David Morris, Gwasanaeth Archifau Gorllewin Morgannwg, 23 Awst 2020",
         "In 1788 Thomas Williams petitioned the House of Lords against a proposed new law to regulate the slave trade; he and his partners had invested over £70,000 in plant to make goods for the African trade, and the law, he claimed, would ‘entirely ruin the British trade to Africa’ (Petition of Thomas Williams and partners, 7 July 1788, Parliamentary Archives HL/PO/JO/10/7/788); a joint anti-slavery society for Swansea and Neath was founded in 1822, led by the Quaker Joseph Tregelles Price of the Neath Abbey Iron Works.",
         "Yn 1788 deisebodd Thomas Williams Dŷ’r Arglwyddi yn erbyn deddf newydd arfaethedig i reoleiddio’r fasnach gaethweision; roedd ef a’i bartneriaid wedi buddsoddi dros £70,000 mewn offer i wneud nwyddau i fasnach Affrica, a byddai’r ddeddf, meddai, yn ‘entirely ruin the British trade to Africa’ (Deiseb Thomas Williams a’i bartneriaid, 7 Gorffennaf 1788, Archifau’r Senedd HL/PO/JO/10/7/788); sefydlwyd cymdeithas wrth-gaethwasiaeth ar y cyd i Abertawe a Chastell-nedd yn 1822, dan arweiniad y Crynwr Joseph Tregelles Price o Waith Haearn Abaty Nedd.",
         url="https://archives.wales/2020/08/23/1585/"),
    _src("op-cadw", "Cadw", "Cadw", "Hafod and the Lower Swansea Valley: Understanding Urban Character",
         "Cadw (2016)", "Cadw (2016)",
         "The first Swansea Valley works was at Landore in 1717 (the region’s copper began in the Neath valley in 1584), then the Cambrian 1720, White Rock 1737, Middle Bank and Upper Bank 1755–57, Landore 1793, Hafod 1808–09 and Morfa (a rolling mill from 1828, smelting from 1835); copper smelting was banned within the borough of Swansea; the Hafod lay between the Swansea Canal and the river; Trevivian was begun about 1837; at the Great Copper Trial of 1833 the farmers told how grass failed, crops were destroyed and cattle went lame, lost their teeth and fed lying down.",
         "Roedd gwaith cyntaf Cwm Tawe yng Nglandŵr yn 1717 (dechreuodd copr y fro yng nghwm Nedd yn 1584), yna’r Cambrian 1720, White Rock 1737, Middle Bank ac Upper Bank 1755–57, Glandŵr 1793, yr Hafod 1808–09 a’r Morfa (melin rolio o 1828, toddi o 1835); gwaharddwyd toddi copr o fewn bwrdeistref Abertawe; gorweddai’r Hafod rhwng Camlas Abertawe a’r afon; dechreuwyd Trevivian tua 1837; yn Achos Mawr y Copr yn 1833 dywedodd y ffermwyr sut y methodd y glaswellt, y difethwyd cnydau ac yr aeth gwartheg yn gloff, colli eu dannedd a bwyta ar eu gorwedd.",
         url="https://cadw.gov.wales/sites/default/files/2019-05/Hafod%20and%20the%20Lower%20Swansea%20Valley-%20Understanding%20Urban%20Character_0.pdf"),
    ("op-hhv", dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="Vivian, Henry Hussey (1821–1894), first Baron Swansea, industrialist",
                    by=("William Llewelyn Davies, Dictionary of Welsh Biography, National Library of Wales", "William Llewelyn Davies, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
                    note=("Born 6 July 1821 at Singleton, eldest son of John Henry Vivian; managed the Hafod works for his father from 1845 to 1855 and took full control on his father’s death in 1855; drew many by-products from copper and took out patents for spelter, gold, silver, nickel and cobalt; in 1864 began to obtain sulphuric acid from copper smoke; under his influence Swansea became ‘the metallurgical centre of the world’; MP for Truro, Glamorgan and Swansea; first Baron Swansea, 1893; died 28 November 1894.",
                          "Ganed 6 Gorffennaf 1821 yn Singleton, mab hynaf John Henry Vivian; rheolodd waith yr Hafod i’w dad o 1845 hyd 1855 a chymryd rheolaeth lawn pan fu farw ei dad yn 1855; tynnodd lawer o sgil-gynhyrchion o gopr a chael patentau ar sbelter, aur, arian, nicel a chobalt; yn 1864 dechreuodd gael asid sylffwrig o fwg copr; dan ei ddylanwad daeth Abertawe’n ‘ganolfan fetelegol y byd’; AS dros Truro, Morgannwg ac Abertawe; Barwn Abertawe cyntaf, 1893; bu farw 28 Tachwedd 1894."),
                    url="https://biography.wales/article/s-VIVI-HUS-1821", url_cy="https://bywgraffiadur.cymru/article/s-VIVI-HUS-1821", lang="en")),
    _src("op-burton", "Richard Burton Archives", "Archifau Richard Burton", "Richard Burton Archives: Environmental History",
         "Swansea University, Richard Burton Archives", "Prifysgol Abertawe, Archifau Richard Burton",
         "In 1961 the Lower Swansea Valley Project was launched, sponsored mainly by the Nuffield Foundation, the Welsh Office, Swansea Council and the Department of Scientific and Industrial Research; researchers at the university surveyed the valley’s physical environment, social environment and economy, a final report was produced in 1967, and regeneration has gone on since (records LAC/69); the archives also keep the brief for the defendants J. H. and Sir R. H. Vivian in the indictment for copper smoke nuisance brought by Thomas David, 1833 (LAC/126/D/1).",
         "Yn 1961 lansiwyd Prosiect Cwm Tawe Isaf, a noddwyd yn bennaf gan Sefydliad Nuffield, y Swyddfa Gymreig, Cyngor Abertawe a’r Adran Ymchwil Wyddonol a Diwydiannol; arolygodd ymchwilwyr y brifysgol amgylchedd ffisegol, amgylchedd cymdeithasol ac economi’r cwm, cynhyrchwyd adroddiad terfynol yn 1967, ac mae’r adfywio wedi parhau byth oddi ar hynny (cofnodion LAC/69); mae’r archifau hefyd yn cadw’r briff i’r diffynyddion J. H. a Syr R. H. Vivian yn y cyhuddiad o niwsans mwg copr a ddygwyd gan Thomas David, 1833 (LAC/126/D/1).",
         url="https://libguides.swansea.ac.uk/RichardBurtonArchives/Environment"),
    _src("op-swanuni", "Swansea University", "Prifysgol Abertawe", "A World of Welsh Copper",
         "Swansea University, research highlights", "Prifysgol Abertawe, uchafbwyntiau ymchwil",
         "The Lower Swansea Valley was at the heart of the global copper trade for over 200 years; when the industry declined much of the valley was left polluted and the works largely demolished, and only a few buildings of the Hafod-Morfa copperworks survive; Swansea University entered a partnership with Swansea Council in 2012 for the heritage-led regeneration of the Hafod-Morfa site.",
         "Bu Cwm Tawe Isaf yng nghanol masnach gopr y byd am dros 200 mlynedd; pan ddirywiodd y diwydiant gadawyd llawer o’r cwm yn llygredig a dymchwelwyd y rhan fwyaf o’r gweithfeydd, a dim ond ychydig o adeiladau gwaith copr yr Hafod-Morfa sydd ar ôl; aeth Prifysgol Abertawe i bartneriaeth â Chyngor Abertawe yn 2012 i adfywio safle’r Hafod-Morfa drwy ei dreftadaeth.",
         url="https://www.swansea.ac.uk/research/research-highlights/culture-communication-heritage/welsh-copper/"),
])

# ---------------------------------------------------------------- reading list (Ifan's ten sources, and the books behind them)
REFS = {
 "copperopolis": dict(items=[
   (_O, "Parliamentary Archives", "Petition of Thomas Williams Esquire and partners, 7 July 1788", "HL/PO/JO/10/7/788",
    "The petition against the proposed regulation of the slave trade, as cited by the West Glamorgan Archive Service.",
    "Y ddeiseb yn erbyn y bwriad i reoleiddio’r fasnach gaethweision, fel y’i dyfynnir gan Wasanaeth Archifau Gorllewin Morgannwg."),
   (_O, "Richard Burton Archives, Swansea University", "Brief for the defendants in an indictment for a nuisance [copper smoke], 1833", "LAC/126/D/1",
    "The defence brief for J. H. and Sir R. H. Vivian, on the prosecution of Thomas David.",
    "Y briff amddiffyn i J. H. a Syr R. H. Vivian, ar erlyniad Thomas David."),
   (_O, "Richard Burton Archives, Swansea University", "Lower Swansea Valley Project records, 1936–1967", "LAC/69",
    "Surveys, reports and papers of the project begun in 1961.", "Arolygon, adroddiadau a phapurau’r prosiect a ddechreuwyd yn 1961."),
   (_B, "Chris Evans and Louise Miskell", "Swansea Copper: A Global History", "Johns Hopkins University Press, 2020",
    "The history of Copperopolis by the historians of Swansea’s copper.", "Hanes Copperopolis gan haneswyr copr Abertawe."),
   (_B, "Chris Evans", "Slave Wales: The Welsh and Atlantic Slavery, 1660–1850", "University of Wales Press, 2010",
    "Welsh copper, brass and iron in the Atlantic trade.", "Copr, pres a haearn Cymru ym masnach yr Iwerydd."),
   (_W, "Chris Evans and Olivia Saunders", "Copper Ore: An Unlikely Global Commodity", "Commodities of Empire",
    "The ores of four continents at the Hafod in 1848.", "Mwynau pedwar cyfandir yn yr Hafod yn 1848.",
    "https://commoditiesofempire.org.uk/research/research-journeys/copper-ore-an-unlikely-global-commodity/"),
   (_W, "Amgueddfa Cymru", "Everywhere in Chains: Wales and Slavery", "museum.wales",
    "The museum’s account of Wales and the slave trade.", "Hanes yr amgueddfa am Gymru a’r fasnach gaethweision.",
    "https://museum.wales/media/61131/Everywhere-in-Chains--Wales-and-Slavery--eBook--English.pdf"),
   (_W, "Cadw", "Hafod and the Lower Swansea Valley: Understanding Urban Character", "cadw.gov.wales, 2016",
    "The works, the canal, Trevivian and the farmers of 1833.", "Y gweithfeydd, y gamlas, Trevivian a ffermwyr 1833.",
    "https://cadw.gov.wales/sites/default/files/2019-05/Hafod%20and%20the%20Lower%20Swansea%20Valley-%20Understanding%20Urban%20Character_0.pdf"),
   (_W, "Swansea University", "A World of Welsh Copper", "swansea.ac.uk",
    "The research and regeneration at Hafod-Morfa.", "Yr ymchwil a’r adfywio yn yr Hafod-Morfa.",
    "https://www.swansea.ac.uk/research/research-highlights/culture-communication-heritage/welsh-copper/"),
   (_W, "Amgueddfa Cymru", "National Waterfront Museum", "museum.wales",
    "The museum of industry in Swansea; free entry.", "Amgueddfa diwydiant yn Abertawe; mynediad am ddim.",
    "https://museum.wales/swansea/"),
 ]),
}
