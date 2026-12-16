"""Five-minute top-ups, batch b16c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LLOYD1 = ("John Edward Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, Longmans, Green, 1911",
           "John Edward Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. I, Longmans, Green, 1911")
_LLOYD2 = ("John Edward Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, Longmans, Green, 1911",
           "John Edward Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. II, Longmans, Green, 1911")
_L1URL = "https://archive.org/details/historyofwalesfr01lloyuoft"
_L2URL = "https://archive.org/details/historyofwalesfr02lloyuoft"
_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)",
          "Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)")


# ================================================================ towns/colwyn-bay
_c("f16c-cpat-llandrillo", ("CPAT", "CPAT"), "Historic Settlement Survey – eastern Conwy: Llandrillo-yn-Rhos (2014)",
   ("Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys"),
   ("The church is Lantreullo in the Taxation of 1254 and Llandrillo first in 1538; a secular name, Dinerth or Dineirth "
    "(Dynardh 1270, Dynerth’ 1291), was used for the parish until Henry VIII; Llandrillo was the mother church of one of the "
    "most ancient and extensive parochiae in North Wales; a tradition, reported by Archdeacon Thomas and doubted by him, put "
    "the first church in part of Dinerth later drowned by the sea; the tithe survey of 1847 shows a tiny settlement; St "
    "Trillo’s is double-naved with a west tower, the south aisle added in the sixteenth century, a thirteenth-century font, "
    "an early fourteenth-century slab in the porch and a lychgate dated 1677; the Ship Inn stood by the churchyard from 1736 "
    "to 1874 and the vicarage was built in 1762.",
    "Lantreullo yw’r eglwys yn Nhrethiad 1254 a Llandrillo gyntaf yn 1538; defnyddid enw seciwlar, Dinerth neu Dineirth "
    "(Dynardh 1270, Dynerth’ 1291), am y plwyf hyd Harri VIII; Llandrillo oedd mam-eglwys un o blwyfi hynaf ac ehangaf "
    "Gogledd Cymru; rhoddai traddodiad, a gofnodwyd ac a amheuwyd gan yr Archddiacon Thomas, yr eglwys gyntaf mewn rhan o "
    "Ddinerth a foddwyd wedyn gan y môr; mae arolwg degwm 1847 yn dangos anheddiad bychan iawn; mae gan eglwys Sant Trillo "
    "ddau gorff a thŵr gorllewinol, ychwanegwyd yr ystlys ddeheuol yn yr unfed ganrif ar bymtheg, ac mae ynddi fedyddfaen "
    "o’r drydedd ganrif ar ddeg, carreg o ddechrau’r bedwaredd ganrif ar ddeg yn y porth a phorth mynwent dyddiedig 1677; "
    "safai’r Ship Inn wrth y fynwent o 1736 hyd 1874 a chodwyd y ficerdy yn 1762."),
   "https://heneb.org.uk/archive/cpat/ycom/conwy/llandrilloynrhos.pdf")
_c("f16c-cbh-estate", ("Colwyn Bay Heritage Group", "Grŵp Treftadaeth Bae Colwyn"),
   "The Colwyn Bay and Pwllycrochan Estate Company",
   ("Colwyn Bay Heritage Group", "Grŵp Treftadaeth Bae Colwyn"),
   ("Sir Thomas Erskine sold the Pwllycrochan estate in 1865; the sale brochure is quoted; John Pender, a Manchester "
    "businessman in transatlantic cables, bought the mansion, farm, gardens and 700 acres for £26,000, meaning to build a "
    "resort, and sold in 1875, when a Manchester consortium including Abraham Lloyd and the architect Lawrence Booth bought "
    "most of it for £87,500 and formed the estate company; it laid out plots under covenants, spent much on roads and "
    "sewers, and had its office run by architects, notably John Merry Porter, son of Pender’s agent John Porter; the town "
    "grew to 8,576 people in 1901, 12,630 in 1911 and 21,566 in 1921.",
    "Gwerthodd Syr Thomas Erskine stad Pwllycrochan yn 1865; dyfynnir llyfryn yr arwerthiant; prynodd John Pender, dyn "
    "busnes o Fanceinion a fu’n ymwneud â cheblau ar draws yr Iwerydd, y plasty, y fferm, y gerddi a 700 erw am £26,000 "
    "gan fwriadu codi tref wyliau, a gwerthodd yn 1875, pan brynodd consortiwm o Fanceinion, gan gynnwys Abraham Lloyd a’r "
    "pensaer Lawrence Booth, y rhan fwyaf ohoni am £87,500 a ffurfio cwmni’r stad; gosododd y cwmni leiniau dan amodau, "
    "gwariodd yn helaeth ar ffyrdd a charthffosydd, a phenseiri oedd yn rhedeg ei swyddfa, yn enwedig John Merry Porter, mab "
    "John Porter, asiant Pender; tyfodd y dref i 8,576 o bobl yn 1901, 12,630 yn 1911 a 21,566 yn 1921."),
   "https://colwynbayheritage.org.uk/the-colwyn-bay-and-pwllycrochan-estate-company/")
_c("f16c-cbh-timeline", ("Colwyn Bay Heritage Group", "Grŵp Treftadaeth Bae Colwyn"), "Timeline 1800s",
   ("Colwyn Bay Heritage Group", "Grŵp Treftadaeth Bae Colwyn"),
   ("Year-by-year list: Ebenezer Chapel 1815; Bethesda (old) 1832; parish of Colwyn created mostly out of Llandrillo 1844; "
    "record catch of 35,000 herrings at Rhos Weir 1850; Hebron 1861; Calfaria 1862; Pwllycrochan estate sold 1865; "
    "Pwllycrochan opened as a hotel 1866; Mr Parry Evans’s title to Rhos Weir established at Conway 1866; Shiloh, "
    "Greenfield Road, built by the Welsh Wesleyan Methodists 1876; Engedi opened by the Welsh Presbyterians 1879; Local Board "
    "of 12 members 1887; Colwyn Bay a separate parish 1893; Urban District of Colwyn Bay and Colwyn January 1895; Rhos Pier "
    "opened April 1895; promenade to Marine Path opened 22 June 1897.",
    "Rhestr flwyddyn wrth flwyddyn: Capel Ebenezer 1815; yr hen Fethesda 1832; creu plwyf Colwyn o Landrillo gan mwyaf "
    "1844; dalfa o 35,000 o benwaig yng Nghored Rhos 1850; Hebron 1861; Calfaria 1862; gwerthu stad Pwllycrochan 1865; "
    "agor Pwllycrochan yn westy 1866; profi hawl Mr Parry Evans i Gored Rhos yng Nghonwy 1866; codi Shiloh, Ffordd "
    "Greenfield, gan y Wesleaid Cymraeg 1876; agor Engedi gan y Presbyteriaid Cymraeg 1879; Bwrdd Lleol o 12 aelod 1887; Bae "
    "Colwyn yn blwyf ar wahân 1893; Dosbarth Trefol Bae Colwyn a Cholwyn Ionawr 1895; agor Pier Rhos Ebrill 1895; agor y "
    "promenâd i Marine Path 22 Mehefin 1897."),
   "https://colwynbayheritage.org.uk/timeline-1800s/")

ADD["town:town-colwyn-bay"] = dict(
    en=[
        "## The Old Name of Dinerth",
        "Long before there was a school among the crags, or a town on the bay, the parish had another name. The church is "
        "first written as Lantreullo in the taxation of 1254, and the form Llandrillo appears in 1538. Beside it ran a secular "
        "name, Dinerth or Dineirth, found as Dynardh in 1270 and Dynerth’ in 1291, and the parish went by that name until the "
        "reign of Henry VIII. Llandrillo was the mother church of one of the most ancient and widest parishes in North "
        "Wales.[[cite:f16c-cpat-llandrillo]]",
        "An old tradition held that the first church stood in a part of the township of Dinerth that the sea later swallowed. "
        "Archdeacon Thomas set it down at the end of the nineteenth century, though he doubted it, and only digging could ever "
        "settle the question.[[cite:f16c-cpat-llandrillo]]",
        "St Trillo’s itself is a church of two naves side by side, with a west tower against the northern one. The north aisle "
        "is the older; the south aisle was added in the sixteenth century. Inside are a font of the thirteenth century and a "
        "carved grave slab of the early fourteenth in the porch, and the stone lychgate at the churchyard entrance is dated "
        "1677. Beside the churchyard stood the Ship Inn, built in 1736 and pulled down in 1874, and the old vicarage to the west "
        "was built in 1762. When the tithe surveyors came in 1847 they found little more than the church, a couple of "
        "buildings beside it and a few farms or houses along Tan-y-bryn Road at the foot of Bryn Euryn.[[cite:f16c-cpat-llandrillo]]",
        "## The Pwllycrochan Sale",
        "That quiet country changed within a single lifetime. In 1865 Sir Thomas Erskine sold the Pwllycrochan estate, and the "
        "sale brochure praised a property that ‘commands one of the finest marine prospects in this most popular "
        "neighbourhood, with a splendid sea bathing beach 1¼ mile in length forming a perfect amphitheatre’. The mansion, its "
        "farm buildings and gardens and 700 acres of land were bought for £26,000 by John Pender, a Manchester businessman "
        "whose chief interest was in transatlantic cables. He meant to build a seaside resort for the well-to-do of Manchester "
        "and Liverpool, and Pwllycrochan itself opened as a hotel in 1866.[[cite:f16c-cbh-estate,f16c-cbh-timeline]]",
        "Pender sold in 1875. The auctioneer had expected the land to go in small lots, but most of it was bought for £87,500 "
        "by a group of Manchester businessmen, among them Abraham Lloyd, later Mayor of Manchester, and the architect Lawrence "
        "Booth. They formed the Colwyn Bay and Pwllycrochan Estate Company, divided the land into building plots and bound "
        "each buyer with covenants on what might be built, so that the company kept its hand on the character of the town. It "
        "spent heavily on roads and sewers and waited many years for its money back.[[cite:f16c-cbh-estate]]",
        "Its office in the town was run by architects, above all John Merry Porter, son of Pender’s agent John Porter, who had "
        "grown up in Colwyn Bay and came home to work with Booth and Thomas Chadwick. In the company’s great years, from 1875 "
        "to the 1920s, green fields became a town of 8,576 people in 1901, 12,630 in 1911 and 21,566 in 1921.[[cite:f16c-cbh-estate]]",
        "## Chapels and a New Parish",
        "The people of the parish built places of worship as fast as they built houses. Ebenezer Chapel went up in 1815 and "
        "the first Bethesda in 1832; Hebron followed in 1861 and Calfaria in 1862. The Welsh Wesleyan Methodists built Shiloh "
        "on Greenfield Road in 1876, and the Welsh Presbyterians opened Engedi on Woodland Road West in 1879.[[cite:f16c-cbh-timeline]]",
        "The old parish was divided as the town grew. A parish of Colwyn was made, mostly out of Llandrillo, in 1844, and in "
        "1893 Colwyn Bay became a parish of its own. A Local Board of twelve members was set up in 1887, and in 1895 it became "
        "the Urban District of Colwyn Bay and Colwyn. The same years brought Rhos Pier, opened in April 1895, and the promenade "
        "from Colwyn Bay to Marine Path, formally opened on 22 June 1897.[[cite:f16c-cbh-timeline]]",
        "Even then the sea still fed the parish, as it had in the days of the monks’ weir. In 1850 Rhos Weir took a record "
        "catch of 35,000 herrings, and in 1866 the right of Mr Parry Evans to the weir was proved at Conwy. Between the old "
        "weir and the new pier, the long story of Llandrillo ran on into the story of Colwyn Bay.[[cite:f16c-cbh-timeline]]",
    ],
    cy=[
        "## Hen enw Dinerth",
        "Ymhell cyn bod ysgol ymhlith y creigiau, na thref ar y bae, roedd gan y plwyf enw arall. Mae’r eglwys i’w gweld "
        "gyntaf fel Lantreullo yn nhrethiad 1254, a daw’r ffurf Llandrillo i’r golwg yn 1538. Wrth ei ochr roedd enw seciwlar, "
        "Dinerth neu Dineirth, a geir fel Dynardh yn 1270 a Dynerth’ yn 1291, a than deyrnasiad Harri VIII wrth yr enw hwnnw yr "
        "adwaenid y plwyf. Llandrillo oedd mam-eglwys un o blwyfi hynaf ac ehangaf Gogledd Cymru.[[cite:f16c-cpat-llandrillo]]",
        "Yn ôl hen draddodiad safai’r eglwys gyntaf mewn rhan o dreflan Dinerth a lyncwyd wedyn gan y môr. Cofnododd yr "
        "Archddiacon Thomas y traddodiad ar ddiwedd y bedwaredd ganrif ar bymtheg, er ei fod yn ei amau, a dim ond cloddio a "
        "allai fyth setlo’r cwestiwn.[[cite:f16c-cpat-llandrillo]]",
        "Eglwys â dau gorff ochr yn ochr yw eglwys Sant Trillo ei hun, gyda thŵr gorllewinol yn erbyn yr un gogleddol. Yr "
        "ystlys ogleddol yw’r hynaf; ychwanegwyd yr ystlys ddeheuol yn yr unfed ganrif ar bymtheg. Y tu mewn mae bedyddfaen "
        "o’r drydedd ganrif ar ddeg a charreg fedd gerfiedig o ddechrau’r bedwaredd ganrif ar ddeg yn y porth, ac mae’r porth "
        "mynwent o garreg wrth y fynedfa wedi’i ddyddio 1677. Wrth y fynwent safai’r Ship Inn, a godwyd yn 1736 ac a dynnwyd i "
        "lawr yn 1874, a chodwyd yr hen ficerdy i’r gorllewin yn 1762. Pan ddaeth syrfewyr y degwm yn 1847, ychydig mwy na’r "
        "eglwys, cwpl o adeiladau wrth ei hymyl ac ambell fferm neu dŷ ar hyd Ffordd Tan-y-bryn wrth droed Bryn Euryn a "
        "welsant.[[cite:f16c-cpat-llandrillo]]",
        "## Gwerthu Pwllycrochan",
        "Newidiodd y wlad dawel honno o fewn un oes. Yn 1865 gwerthodd Syr Thomas Erskine stad Pwllycrochan, ac roedd llyfryn "
        "yr arwerthiant yn canmol eiddo a oedd yn cynnig ‘one of the finest marine prospects in this most popular "
        "neighbourhood’, gyda thraeth ymdrochi ysblennydd milltir a chwarter o hyd ar ffurf amffitheatr perffaith. Prynwyd y "
        "plasty, adeiladau’r fferm a’r gerddi a 700 erw o dir am £26,000 gan John Pender, dyn busnes o Fanceinion a’i brif "
        "ddiddordeb mewn ceblau ar draws yr Iwerydd. Ei fwriad oedd codi tref glan môr i bobl gefnog Manceinion a Lerpwl, ac "
        "agorodd Pwllycrochan ei hun yn westy yn 1866.[[cite:f16c-cbh-estate,f16c-cbh-timeline]]",
        "Gwerthodd Pender yn 1875. Roedd yr arwerthwr wedi disgwyl i’r tir fynd yn lotiau bach, ond prynwyd y rhan fwyaf ohono "
        "am £87,500 gan griw o ddynion busnes o Fanceinion, yn eu plith Abraham Lloyd, a ddaeth wedyn yn Faer Manceinion, a’r "
        "pensaer Lawrence Booth. Ffurfiasant y Colwyn Bay and Pwllycrochan Estate Company, rhannu’r tir yn lleiniau adeiladu a "
        "rhwymo pob prynwr ag amodau ar yr hyn y câi ei godi, fel bod y cwmni’n cadw gafael ar gymeriad y dref. Gwariodd yn "
        "drwm ar ffyrdd a charthffosydd, a bu’n rhaid aros blynyddoedd lawer i gael ei arian yn ôl.[[cite:f16c-cbh-estate]]",
        "Penseiri oedd yn rhedeg ei swyddfa yn y dref, yn anad neb John Merry Porter, mab John Porter, asiant Pender, a fagwyd "
        "ym Mae Colwyn ac a ddaeth adref i weithio gyda Booth a Thomas Chadwick. Ym mlynyddoedd mawr y cwmni, o 1875 hyd y "
        "1920au, trodd caeau gleision yn dref o 8,576 o bobl yn 1901, 12,630 yn 1911 a 21,566 yn 1921.[[cite:f16c-cbh-estate]]",
        "## Capeli a phlwyf newydd",
        "Codai pobl y plwyf addoldai mor gyflym ag y codent dai. Codwyd Capel Ebenezer yn 1815 a’r Bethesda cyntaf yn 1832; "
        "dilynodd Hebron yn 1861 a Chalfaria yn 1862. Cododd y Wesleaid Cymraeg Shiloh ar Ffordd Greenfield yn 1876, ac agorodd "
        "y Presbyteriaid Cymraeg Engedi ar Woodland Road West yn 1879.[[cite:f16c-cbh-timeline]]",
        "Rhannwyd yr hen blwyf wrth i’r dref dyfu. Crëwyd plwyf Colwyn, o Landrillo gan mwyaf, yn 1844, ac yn 1893 daeth Bae "
        "Colwyn yn blwyf ar ei ben ei hun. Sefydlwyd Bwrdd Lleol o ddeuddeg aelod yn 1887, ac yn 1895 daeth yn Ddosbarth "
        "Trefol Bae Colwyn a Cholwyn. Daeth yr un blynyddoedd â Phier Rhos, a agorwyd ym mis Ebrill 1895, a’r promenâd o Fae "
        "Colwyn i Marine Path, a agorwyd yn ffurfiol ar 22 Mehefin 1897.[[cite:f16c-cbh-timeline]]",
        "Hyd yn oed bryd hynny roedd y môr yn dal i fwydo’r plwyf, fel yn nyddiau cored y mynaich. Yn 1850 daliodd Cored Rhos "
        "35,000 o benwaig, y ddalfa fwyaf erioed, ac yn 1866 profwyd hawl Mr Parry Evans i’r gored yng Nghonwy. Rhwng yr hen "
        "gored a’r pier newydd, rhedodd stori hir Llandrillo ymlaen i stori Bae Colwyn.[[cite:f16c-cbh-timeline]]",
    ],
)


# ================================================================ people/michael-moritz
_c("f16c-ox-crankstart", ("University of Oxford", "Prifysgol Rhydychen"),
   "Crankstart expands to support students from disadvantaged and under-represented backgrounds at every step of their Oxford journey (22 July 2024)",
   ("University of Oxford, Oxford Thinking campaign news", "Prifysgol Rhydychen, newyddion ymgyrch Oxford Thinking"),
   ("The Crankstart Scholarship, founded in 2012 by a gift from Sir Michael Moritz and Harriet Heyman, is one of the most "
    "generous undergraduate bursary schemes in the UK, supporting students from lower-income households, including "
    "care-experienced and estranged students, with bursaries, funded internships and volunteering; it supports about 17% of "
    "Oxford’s UK undergraduates from lower-income households; the donors say it has supported 3,177 undergraduates over 12 "
    "years; from 2024 it also funds BeUNIQ for 14–16-year-olds in state schools (starting in Birmingham, Bradford and "
    "Oldham), Opportunity Oxford, Academic Futures and Crankstart graduate scholarships, and UNIQ+ for about 130 interns.",
    "Sefydlwyd Ysgoloriaeth Crankstart yn 2012 drwy rodd gan Syr Michael Moritz a Harriet Heyman; mae’n un o gynlluniau "
    "bwrsari israddedig mwyaf hael y DU, yn cefnogi myfyrwyr o gartrefi incwm is, gan gynnwys rhai a fu mewn gofal neu sydd "
    "wedi ymddieithrio, â bwrsarïau, interniaethau cyflogedig a gwirfoddoli; mae’n cefnogi tua 17% o israddedigion Prydeinig "
    "Rhydychen o gartrefi incwm is; dywed y rhoddwyr iddi gefnogi 3,177 o israddedigion mewn 12 mlynedd; o 2024 mae hefyd yn "
    "ariannu BeUNIQ i bobl ifanc 14–16 oed mewn ysgolion y wladwriaeth (gan ddechrau yn Birmingham, Bradford ac Oldham), "
    "Opportunity Oxford, Academic Futures ac ysgoloriaethau graddedig Crankstart, ac UNIQ+ i tua 130 o interniaid."),
   "https://www.campaign.ox.ac.uk/news/crankstart-expands-to-support-students-from-disadvantaged-and-under-represented-backgrounds-at-every-step-of-their-oxford-journey")
_c("f16c-uchicago-moritz", ("UChicago News", "UChicago News"),
   "$100 million initiative enhances UChicago’s commitment to lower-income students (17 February 2016)",  # pounds-ok: the source’s own title
   ("University of Chicago News", "University of Chicago News"),
   ("A gift and challenge of about £37 million (50 million dollars) from Harriet Heyman and Sir Michael Moritz launched an enhancement of about £74 million (100 million dollars) of the "
    "Odyssey Scholarship Program, part of a university commitment of about £260 million (350 million dollars); Odyssey removes loans and term-time work "
    "for lower-income students, many the first in their families at college; the gift funds study abroad, enrichment and "
    "paid internships and raises Collegiate Scholars Program admissions by nearly 40%; Odyssey began in 2007 with a gift of about £50 million (100 million dollars) "
    "gift from a donor known as Homer, and over 3,500 students had been Odyssey Scholars; Heyman grew up in South "
    "Shore, went to Chicago public schools, worked at The New York Times and Life and wrote Between Two Rains and Private "
    "Acts: The Acrobat Sublime; Moritz co-wrote the best-seller Leading with Sir Alex Ferguson; his quotation on "
    "scholarships.",
    "Lansiodd rhodd a her o dua £37 miliwn (50 miliwn o ddoleri) gan Harriet Heyman a Syr Michael Moritz hwb o dua £74 miliwn (100 miliwn o ddoleri) i Raglen Ysgoloriaethau "
    "Odyssey, rhan o ymrwymiad o dua £260 miliwn (350 miliwn o ddoleri) gan y brifysgol; mae Odyssey yn dileu benthyciadau a gwaith yn ystod y tymor i "
    "fyfyrwyr incwm is, llawer ohonynt y cyntaf o’u teulu yn y coleg; mae’r rhodd yn talu am astudio dramor, cyfoethogi "
    "academaidd ac interniaethau cyflogedig ac yn codi derbyniadau’r Collegiate Scholars Program bron 40%; dechreuodd "
    "Odyssey yn 2007 â rhodd o dua £50 miliwn (100 miliwn o ddoleri) gan roddwr a elwid yn Homer, ac roedd dros 3,500 o fyfyrwyr wedi bod yn "
    "Ysgolheigion Odyssey; magwyd Heyman yn South Shore, aeth i ysgolion cyhoeddus Chicago, bu’n gweithio i’r New York Times "
    "a Life ac ysgrifennodd Between Two Rains a Private Acts: The Acrobat Sublime; cyd-ysgrifennodd Moritz y llyfr poblogaidd "
    "Leading gyda Syr Alex Ferguson; ei eiriau am ysgoloriaethau."),
   "https://news.uchicago.edu/story/100-million-initiative-enhances-uchicagos-commitment-lower-income-students")

ADD["person:michael-moritz"] = dict(
    en=[
        "## Crankstart",
        "The Oxford scholarships that began in 2012 grew far beyond their first form. Today they are called Crankstart, and the "
        "University of Oxford counts the Crankstart Scholarship among the most generous undergraduate bursary schemes in the "
        "United Kingdom. It helps students from lower-income homes, among them young people who have been in care or are "
        "estranged from their families, with bursaries, paid internships and a volunteering scheme that prepares them for work "
        "after their degrees. About seventeen in every hundred of Oxford’s British undergraduates from lower-income households "
        "are supported by it.[[cite:f16c-ox-crankstart]]",
        "In July 2024 Michael Moritz and Harriet Heyman said that Crankstart had given financial support to 3,177 undergraduates "
        "at Oxford over twelve years, and they widened it to help students at every step of the way. A programme called BeUNIQ "
        "reaches pupils of fourteen to sixteen in British state schools from groups seldom seen at Oxford, beginning in "
        "Birmingham, Bradford and Oldham. Opportunity Oxford helps those offered places to make the move to university, "
        "Academic Futures scholarships and Crankstart graduate scholarships carry students on into postgraduate study, and "
        "UNIQ+ gives about 130 interns a taste of research. The couple said that education should open the way for every child "
        "and adult, whatever their circumstances.[[cite:f16c-ox-crankstart]]",
        "## The Odyssey Scholars of Chicago",
        "The same belief carried their giving across the Atlantic. In February 2016 the University of Chicago announced a "
        "push of about £74 million (100 million dollars) to help lower-income students of outstanding promise, built on a gift and challenge of about £37 million (50 million dollars) from "
        "Harriet Heyman and Michael Moritz. It was part of a commitment of about £260 million (350 million dollars) by the university to its Odyssey "
        "Scholarship Program, which supports undergraduates in the greatest need, many of them the first in their families to "
        "go to college, and frees them from loans and from work in term time. The programme had begun in 2007 with a "
        "gift of about £50 million (100 million dollars) from a donor known only as Homer, and more than 3,500 students had already been Odyssey "
        "Scholars.[[cite:f16c-uchicago-moritz,money-mw]]",
        "The new gift paid for study abroad, academic enrichment and paid internships for every Odyssey Scholar, and it raised "
        "by nearly forty per cent the number of pupils from Chicago’s public schools taken into the Collegiate Scholars "
        "Program, which prepares them for the country’s leading universities. Michael and Harriet gave half the sum and "
        "challenged the university’s alumni, parents and friends to raise the other £37 million.[[cite:f16c-uchicago-moritz,money-mw]]",
        "Michael spoke of it in the same spirit in which he had spoken of Oxford. ‘My parents were both given scholarships, and "
        "the only way I could afford to come to the United States was on a student scholarship program,’ he said. He called "
        "the gift a belated way of thanking people he had never known, and he added that students in great need want more "
        "than their fees: they need a network of support, internships and the chance to see the world.[[cite:f16c-uchicago-moritz]]",
        "## Harriet Heyman",
        "His partner in all this giving is a writer. Harriet Heyman grew up in the South Shore neighbourhood on the South Side "
        "of Chicago and went to the city’s public schools; her parents, who came of age in the Depression, had not been to "
        "college. She took a master’s degree in the humanities at the University of Chicago, worked at The New York Times and "
        "at Life magazine, and wrote a novel, Between Two Rains, and Private Acts: The Acrobat Sublime, a book of essays and "
        "photographs on the art of the acrobat.[[cite:f16c-uchicago-moritz]]",
        "## Leading",
        "Michael never stopped writing either. The reporter who had told the first story of Apple went on to write the "
        "best-seller Leading with Sir Alex Ferguson, the long-serving manager of Manchester United. His own road, from a school "
        "in Cardiff to Oxford, Wharton and Sequoia, was opened by scholarships, and the scholarships that he and Harriet have "
        "given now open the same road for thousands of others.[[cite:f16c-uchicago-moritz]]",
    ],
    cy=[
        "## Crankstart",
        "Tyfodd ysgoloriaethau Rhydychen a ddechreuodd yn 2012 ymhell y tu hwnt i’w ffurf gyntaf. Crankstart yw eu henw heddiw, "
        "ac mae Prifysgol Rhydychen yn cyfrif Ysgoloriaeth Crankstart ymhlith cynlluniau bwrsari israddedig mwyaf hael y Deyrnas "
        "Unedig. Mae’n helpu myfyrwyr o gartrefi incwm is, yn eu plith bobl ifanc a fu mewn gofal neu sydd wedi ymddieithrio "
        "oddi wrth eu teuluoedd, â bwrsarïau, interniaethau cyflogedig a chynllun gwirfoddoli sy’n eu paratoi am waith ar ôl "
        "eu graddau. Mae tua dau ar bymtheg o bob cant o israddedigion Prydeinig Rhydychen o gartrefi incwm is yn cael ei "
        "chymorth.[[cite:f16c-ox-crankstart]]",
        "Ym mis Gorffennaf 2024 dywedodd Michael Moritz a Harriet Heyman fod Crankstart wedi rhoi cymorth ariannol i 3,177 o "
        "israddedigion yn Rhydychen mewn deuddeng mlynedd, ac fe’i hehangwyd ganddynt i helpu myfyrwyr ar bob cam o’r daith. "
        "Mae rhaglen o’r enw BeUNIQ yn cyrraedd disgyblion pedair ar ddeg i un ar bymtheg oed mewn ysgolion y wladwriaeth ym "
        "Mhrydain o grwpiau a welir yn anaml yn Rhydychen, gan ddechrau yn Birmingham, Bradford ac Oldham. Mae Opportunity "
        "Oxford yn helpu’r rhai a gafodd gynnig lle i symud i’r brifysgol, mae ysgoloriaethau Academic Futures ac "
        "ysgoloriaethau graddedig Crankstart yn cario myfyrwyr ymlaen i astudiaethau ôl-radd, ac mae UNIQ+ yn rhoi blas ar "
        "ymchwil i tua 130 o interniaid. Dywedodd y ddau y dylai addysg agor y ffordd i bob plentyn ac oedolyn, beth bynnag fo’u "
        "hamgylchiadau.[[cite:f16c-ox-crankstart]]",
        "## Ysgolheigion Odyssey yn Chicago",
        "Cariodd yr un gred eu rhoi dros yr Iwerydd. Ym mis Chwefror 2016 cyhoeddodd Prifysgol Chicago ymgyrch o dua £74 miliwn (100 miliwn o ddoleri) i "
        "helpu myfyrwyr incwm is o addewid eithriadol, wedi’i seilio ar rodd a her o dua £37 miliwn (50 miliwn o ddoleri) gan Harriet Heyman a Michael "
        "Moritz. Roedd yn rhan o ymrwymiad o dua £260 miliwn (350 miliwn o ddoleri) gan y brifysgol i’w Rhaglen Ysgoloriaethau Odyssey, sy’n cefnogi "
        "israddedigion yn yr angen mwyaf, llawer ohonynt y cyntaf o’u teuluoedd i fynd i’r coleg, ac sy’n eu rhyddhau rhag "
        "benthyciadau a rhag gweithio yn ystod y tymor. Roedd y rhaglen wedi dechrau yn 2007 â rhodd o dua £50 miliwn (100 miliwn o ddoleri) gan roddwr a "
        "elwid yn Homer yn unig, ac roedd dros 3,500 o fyfyrwyr eisoes wedi bod yn Ysgolheigion Odyssey.[[cite:f16c-uchicago-moritz,money-mw]]",
        "Talodd y rhodd newydd am astudio dramor, cyfoethogi academaidd ac interniaethau cyflogedig i bob un o Ysgolheigion "
        "Odyssey, a chododd bron ddeugain y cant ar nifer y disgyblion o ysgolion cyhoeddus Chicago a dderbynnir i’r Collegiate "
        "Scholars Program, sy’n eu paratoi am brifysgolion blaenaf y wlad. Rhoddodd Michael a Harriet hanner y swm a herio "
        "cyn-fyfyrwyr, rhieni a chyfeillion y brifysgol i godi’r £37 miliwn arall.[[cite:f16c-uchicago-moritz,money-mw]]",
        "Siaradodd Michael amdano yn yr un ysbryd ag y siaradodd am Rydychen. ‘My parents were both given scholarships, and "
        "the only way I could afford to come to the United States was on a student scholarship program,’ meddai. Galwodd y "
        "rhodd yn ffordd hwyr o ddiolch i bobl nad oedd erioed wedi eu hadnabod, ac ychwanegodd fod myfyrwyr mewn angen mawr "
        "yn gofyn am fwy na’u ffioedd: mae arnynt angen rhwydwaith o gefnogaeth, interniaethau a’r cyfle i weld y "
        "byd.[[cite:f16c-uchicago-moritz]]",
        "## Harriet Heyman",
        "Awdur yw ei bartner yn yr holl roi hwn. Magwyd Harriet Heyman yng nghymdogaeth South Shore ar Ochr Ddeheuol Chicago, "
        "ac aeth i ysgolion cyhoeddus y ddinas; nid oedd ei rhieni, a ddaeth i oed yn y Dirwasgiad, wedi bod yn y coleg. "
        "Enillodd radd meistr yn y dyniaethau ym Mhrifysgol Chicago, bu’n gweithio i’r New York Times ac i gylchgrawn Life, ac "
        "ysgrifennodd nofel, Between Two Rains, a Private Acts: The Acrobat Sublime, llyfr o ysgrifau a ffotograffau am gelfyddyd "
        "yr acrobat.[[cite:f16c-uchicago-moritz]]",
        "## Leading",
        "Ni roddodd Michael y gorau i ysgrifennu chwaith. Aeth y gohebydd a adroddodd stori gyntaf Apple ymlaen i ysgrifennu’r "
        "llyfr poblogaidd Leading gyda Syr Alex Ferguson, rheolwr hirhoedlog Manchester United. Ysgoloriaethau a agorodd ei "
        "ffordd ei hun, o ysgol yng Nghaerdydd i Rydychen, Wharton a Sequoia, ac mae’r ysgoloriaethau a roddodd ef a Harriet yn "
        "agor yr un ffordd i filoedd o bobl eraill heddiw.[[cite:f16c-uchicago-moritz]]",
    ],
)


# ================================================================ people/stanley-baker
_c("f16c-dwb-baker", ("DWB", "Y Bywgraffiadur"), "BAKER, Sir WILLIAM STANLEY (1928–1976), actor and producer",
   ("Daryl Leeworthy, Dictionary of Welsh Biography, National Library of Wales, 2021",
    "Daryl Leeworthy, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 2021"),
   ("After The Druid’s Rest he joined Birmingham Repertory Theatre (She Stoops to Conquer, The Seagull, 1066 and All That); "
    "national service 1946–48 in the Royal Army Service Corps; in 1949 Adventure Story, All Over Town and an uncredited part "
    "in Dmytryk’s Obsession, and Middlesex Repertory; the 1951 Festival of Britain tour of A Sleep of Prisoners; Lt James "
    "Bennett in Charles Frend’s The Cruel Sea; Cy Endfield cast him in Child in the House (1956) and as Tom Yately in Hell "
    "Drivers (1957), and they founded Diamond Films; he was considered for James Bond; Pinter wrote Accident; he produced "
    "The Italian Job uncredited; How Green Was My Valley ran on BBC Two 29 December 1975–2 February 1976; last screen "
    "appearance in Orzowei (1977); married Ellen Martin, met at the London Apollo, October 1950; their four children; Harold "
    "Wilson nominated him for his knighthood; a ‘gentle person’; one of the ‘American Welshmen’; his words on Ferndale.",
    "Wedi The Druid’s Rest ymunodd â Theatr Repertori Birmingham (She Stoops to Conquer, The Seagull, 1066 and All That); "
    "gwasanaeth cenedlaethol 1946–48 yn y Royal Army Service Corps; yn 1949 Adventure Story, All Over Town a rhan heb ei "
    "henwi yn Obsession Dmytryk, a Repertori Middlesex; taith Gŵyl Prydain 1951 gydag A Sleep of Prisoners; yr Is-gapten "
    "James Bennett yn The Cruel Sea Charles Frend; castiodd Cy Endfield ef yn Child in the House (1956) ac fel Tom Yately "
    "yn Hell Drivers (1957), a sefydlodd y ddau Diamond Films; ystyriwyd ef ar gyfer James Bond; Pinter a ysgrifennodd "
    "Accident; cynhyrchodd The Italian Job heb gael ei enwi; darlledwyd How Green Was My Valley ar BBC Two 29 Rhagfyr "
    "1975–2 Chwefror 1976; ei ymddangosiad olaf ar sgrin oedd Orzowei (1977); priododd Ellen Martin, a gyfarfu yn yr "
    "Apollo, Llundain, Hydref 1950; eu pedwar plentyn; enwebodd Harold Wilson ef am ei urdd marchog; ‘gentle person’; un o’r "
    "‘Cymry Americanaidd’; ei eiriau am Ferndale."),
   "https://biography.wales/article/s12-BAKE-STA-1928")

ADD["person:stanley-baker"] = dict(
    en=[
        "## Learning the Trade",
        "The knighthood of 1976 crowned a career built on years of hard work. After The Druid’s Rest, Stanley learned his "
        "craft at the Birmingham Repertory Theatre, in plays such as She Stoops to Conquer, The Seagull and 1066 and All That. "
        "In 1946 he was called up, and he spent two years of national service in the Royal Army Service Corps.[[cite:f16c-dwb-baker]]",
        "Back in London in 1948, aged twenty, he found work hard to come by at first. Then, in 1949, it picked up: he was cast "
        "in Terence Rattigan’s play Adventure Story, in Derek Twist’s comedy film All Over Town, and in a small uncredited part "
        "in the crime film Obsession, directed by Edward Dmytryk, and he joined the Middlesex Repertory Theatre. In the early "
        "1950s he worked across film, theatre and television, and A Sleep of Prisoners toured as part of the Festival of "
        "Britain in 1951 before it went to the United States. The part he won in The Cruel Sea was Lieutenant James Bennett, in "
        "Charles Frend’s film of Nicholas Monsarrat’s novel.[[cite:f16c-dwb-baker]]",
        "## Cy Endfield and Diamond Films",
        "The partnership that made Zulu began some years before it. The director Cy Endfield first cast Stanley in his drama "
        "Child in the House in 1956, and then gave him his first lead, as Tom Yately in Hell Drivers, opposite Patrick McGoohan "
        "and William Hartnell. The two men worked so well together that they set up Diamond Films.[[cite:f16c-dwb-baker]]",
        "By then he was in demand on both sides of the camera. There was even talk of him playing James Bond, though the part "
        "went to his friend Sean Connery. Accident, the film that won the Grand Prix at Cannes, was written by Harold Pinter, "
        "and Stanley was a producer of The Italian Job, though his name was not in its credits.[[cite:f16c-dwb-baker]]",
        "## The Last Season",
        "Welsh television audiences saw him only now and then until the last ten years of his life, and then he gave them his "
        "best. How Green Was My Valley ran on BBC Two from 29 December 1975 to 2 February 1976, ending a few weeks before his "
        "forty-eighth birthday. Gwilym might have been an unloved part, a father out of step with the radical spirit of his "
        "sons and the resolve of his wife Beth, played by Siân Phillips, but Stanley sparkled in it. His last appearance on "
        "screen came in Orzowei, a German and Italian television series shown in 1977.[[cite:f16c-dwb-baker]]",
        "He had met Ellen Martin at the London Apollo, and they married in October 1950. Their children were the twins Martin "
        "and Sally, born in 1953, Glyn, born in 1957, who became an actor himself, and Adam, born in 1961. A socialist all his "
        "life, he was a close friend of the Labour Prime Minister Harold Wilson, who put him forward for his knighthood in his "
        "resignation honours of 1976, and he took part in Labour Party broadcasts.[[cite:f16c-dwb-baker]]",
        "## A Gentle Person",
        "For all the hard men he played, Stanley called himself a ‘gentle person’ who shunned violence. The Dictionary of Welsh "
        "Biography counts him among the ‘American Welshmen’, like Richard Burton and Gwyn Thomas, who seized the restless "
        "chances of the modern world without losing their sense of who they were and of what their upbringing had given them. "
        "He always remembered the small house in Ferndale. ‘Whenever I go there,’ he said, ‘I look at the two down and three up and "
        "I think, that’s me … that’s what I am.’[[cite:f16c-dwb-baker]]",
    ],
    cy=[
        "## Dysgu’r grefft",
        "Coron ar yrfa a adeiladwyd ar flynyddoedd o waith caled oedd urdd marchog 1976. Wedi The Druid’s Rest, dysgodd Stanley "
        "ei grefft yn Theatr Repertori Birmingham, mewn dramâu fel She Stoops to Conquer, The Seagull ac 1066 and All That. Yn "
        "1946 cafodd ei alw i’r lluoedd, a threuliodd ddwy flynedd o wasanaeth cenedlaethol yn y Royal Army Service "
        "Corps.[[cite:f16c-dwb-baker]]",
        "Yn ôl yn Llundain yn 1948, yn ugain oed, roedd gwaith yn anodd ei gael ar y dechrau. Yna, yn 1949, daeth tro ar fyd: "
        "cafodd ran yn nrama Terence Rattigan, Adventure Story, yn ffilm gomedi Derek Twist, All Over Town, ac mewn rhan fach "
        "heb ei enw yn y ffilm drosedd Obsession, dan gyfarwyddyd Edward Dmytryk, ac ymunodd â Theatr Repertori Middlesex. Ar "
        "ddechrau’r 1950au gweithiai ym myd ffilm, theatr a theledu, ac aeth A Sleep of Prisoners ar daith yn rhan o Ŵyl "
        "Prydain yn 1951 cyn croesi i’r Unol Daleithiau. Y rhan a enillodd yn The Cruel Sea oedd yr Is-gapten James Bennett, "
        "yn ffilm Charles Frend o nofel Nicholas Monsarrat.[[cite:f16c-dwb-baker]]",
        "## Cy Endfield a Diamond Films",
        "Dechreuodd y bartneriaeth a wnaeth Zulu rai blynyddoedd cyn hynny. Castiodd y cyfarwyddwr Cy Endfield Stanley gyntaf "
        "yn ei ddrama Child in the House yn 1956, ac yna rhoi iddo’i brif ran gyntaf, fel Tom Yately yn Hell Drivers, gyferbyn "
        "â Patrick McGoohan a William Hartnell. Gweithiodd y ddau mor dda gyda’i gilydd nes iddynt sefydlu Diamond "
        "Films.[[cite:f16c-dwb-baker]]",
        "Erbyn hynny roedd galw amdano ar ddwy ochr y camera. Bu sôn hyd yn oed am iddo chwarae James Bond, er mai i’w gyfaill "
        "Sean Connery yr aeth y rhan. Harold Pinter a ysgrifennodd Accident, y ffilm a enillodd y Grand Prix yn Cannes, ac "
        "roedd Stanley yn un o gynhyrchwyr The Italian Job, er nad oedd ei enw yn y credydau.[[cite:f16c-dwb-baker]]",
        "## Y tymor olaf",
        "Anaml y gwelai gwylwyr teledu Cymru ef tan ddeng mlynedd olaf ei oes, ac yna rhoddodd iddynt ei orau. Darlledwyd How "
        "Green Was My Valley ar BBC Two o 29 Rhagfyr 1975 hyd 2 Chwefror 1976, gan orffen ychydig wythnosau cyn ei ben-blwydd "
        "yn wyth a deugain. Gallai Gwilym fod wedi bod yn rhan ddiddiolch, tad allan o gam ag ysbryd radical ei feibion a "
        "phenderfyniad ei wraig Beth, a chwaraewyd gan Siân Phillips, ond disgleiriodd Stanley ynddi. Daeth ei ymddangosiad "
        "olaf ar y sgrin yn Orzowei, cyfres deledu Almaenig ac Eidalaidd a ddangoswyd yn 1977.[[cite:f16c-dwb-baker]]",
        "Roedd wedi cyfarfod ag Ellen Martin yn yr Apollo yn Llundain, a phriodasant ym mis Hydref 1950. Eu plant oedd yr "
        "efeilliaid Martin a Sally, a anwyd yn 1953, Glyn, a anwyd yn 1957 ac a ddaeth yn actor ei hun, ac Adam, a anwyd yn "
        "1961. Yn sosialydd ar hyd ei oes, roedd yn gyfaill agos i’r Prif Weinidog Llafur Harold Wilson, a’i enwebodd am urdd "
        "marchog yn ei anrhydeddau ymddiswyddo yn 1976, a chymerodd ran yn narllediadau’r Blaid Lafur.[[cite:f16c-dwb-baker]]",
        "## Dyn addfwyn",
        "Er yr holl ddynion caled a chwaraeodd, galwai Stanley ei hun yn ‘gentle person’ a ymwrthodai â thrais. Mae’r "
        "Bywgraffiadur yn ei gyfrif ymhlith y ‘Cymry Americanaidd’, fel Richard Burton a Gwyn Thomas, a gydiodd yng nghyfleoedd "
        "aflonydd y byd modern heb golli’r ymdeimlad o bwy oeddent ac o’r hyn a roddodd eu magwraeth iddynt. Nid anghofiodd "
        "byth y tŷ bach yn Ferndale. ‘Whenever I go there,’ meddai, ‘I look at the two down and three up and I think, that’s "
        "me … that’s what I am.’[[cite:f16c-dwb-baker]]",
    ],
)


# ================================================================ people/ciwa
_c("f16c-cadw-llangua", ("Cadw", "Cadw"), "Church of St James, Llangua (listed building 1958, Grade II*)",
   ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
   ("On the south bank of the Monnow about 0.6 miles south-west of Llangua Bridge; the original dedication to the Welsh saint Ciwa "
    "implies pre-Norman origins; after William fitz Osbern’s conquest of Gwent the church was given to the Benedictine "
    "abbey of Lire in Normandy, which set up a cell, said to have stood near the Great House; the church is late medieval, "
    "nave roof and Perpendicular windows late fifteenth century, the chancel built separately and perhaps earlier; timber "
    "bell-turret; wagon roofs with moulded ribs, painted octagonal bosses and battlemented wall-plate; two aumbries; "
    "eighteenth-century pulpit and reading desk; carved figure of St James; restored 1889 by Thomas Nicholson of Hereford and "
    "in 1954–5 by E. A. Roiser for Ivor Bulmer-Thomas as a memorial to his wife Dilys; the painted screen said to come from "
    "Whitford, Devon; designated 9 January 1956.",
    "Ar lan ddeheuol Mynwy tua 0.6 milltir i’r de-orllewin o Bont Llangiwa; mae’r cysegriad gwreiddiol i’r santes Gymreig Ciwa yn "
    "awgrymu tarddiad cyn y Normaniaid; wedi i William fitz Osbern oresgyn Gwent rhoddwyd yr eglwys i abaty Benedictaidd "
    "Lire yn Normandi, a sefydlodd gell, a safai, meddir, ger y Great House; eglwys o ddiwedd yr Oesoedd Canol yw hi, to’r "
    "corff a’r ffenestri Perpendicwlar o ddiwedd y bymthegfed ganrif, y gangell wedi’i chodi ar wahân ac efallai’n hŷn; "
    "clochdy pren; toeau talcen crwn ag asennau mowldiog, bosiau wythochrog wedi’u paentio a phlât wal â bylchfur; dwy "
    "gwpwrdd; pulpud a desg ddarllen o’r ddeunawfed ganrif; delw gerfiedig o Sant Iago; adferwyd yn 1889 gan Thomas "
    "Nicholson o Henffordd ac yn 1954–5 gan E. A. Roiser i Ivor Bulmer-Thomas er cof am ei wraig Dilys; dywedir i’r sgrin "
    "baentiedig ddod o Whitford, Dyfnaint; dynodwyd 9 Ionawr 1956."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1958")
_c("f16c-mw-llangua", ("Monastic Wales", "Cymru Fynachaidd"), "Llangua (Priory)",
   ("Monastic Wales, site database", "Monastic Wales, cronfa ddata’r safleoedd"),
   ("An alien priory of Lyre Abbey in Normandy, later granted to Sheen; founded before 1183 when the manor and church were "
    "granted to Lyre; c. 1268–70 Edmund Crouchback, Earl of Lancaster, held an enquiry into his rights as patron; in the "
    "Taxatio of 1291 the church was held by the procurator of Lyre for 10s.; c. 1337 the Crown took Lyre’s properties; "
    "granted to the Carthusians of Sheen in 1414; the manor worth £2 in the Valor Ecclesiasticus c. 1535; Sheen held it until "
    "its suppression in 1539; the fourteenth-century priory church survives as St James’s parish church; base and shaft of "
    "a medieval cross in the churchyard; possible traces of other buildings in the fields.",
    "Priordy estron dan Abaty Lyre yn Normandi, a roddwyd wedyn i Sheen; fe’i sefydlwyd cyn 1183 pan roddwyd y faenor a’r "
    "eglwys i Lyre; tua 1268–70 cynhaliodd Edmund Crouchback, Iarll Caerhirfryn, ymholiad i’w hawliau fel noddwr; yn Nhaxatio "
    "1291 daliai procuradur Lyre yr eglwys am 10s.; tua 1337 cymerodd y Goron eiddo Lyre; rhoddwyd i Garthwsiaid Sheen yn "
    "1414; gwerth y faenor £2 yn y Valor Ecclesiasticus tua 1535; daliodd Sheen hi hyd ei diddymu yn 1539; mae eglwys y "
    "priordy o’r bedwaredd ganrif ar ddeg yn goroesi fel eglwys blwyf Sant Iago; bôn a choes croes ganoloesol yn y fynwent; "
    "olion posibl adeiladau eraill yn y caeau."),
   "https://monasticwales.org/site/8")

ADD["person:ciwa"] = dict(
    en=[
        "## The Priory by the Monnow",
        "Whatever her journeys across the sea, it is in Gwent that her name has lasted longest, at the church of Llangiwa on "
        "the south bank of the Monnow. Cadw holds that its first dedication, to the Welsh saint Ciwa, shows that the church "
        "was there before the Normans came.[[cite:f16c-cadw-llangua]]",
        "After William fitz Osbern conquered the Welsh kingdom of Gwent, the church of Llangiwa was given to the Benedictine "
        "abbey of Lire in Normandy, which set up a small monastic cell beside it. Nothing of that house is left; it was said to "
        "have stood near the Great House at Llangiwa.[[cite:f16c-cadw-llangua]] The record of Monastic Wales traces its story. "
        "The manor and church were granted to Lire before 1183, making Llangiwa an alien priory, a house that answered to a "
        "mother abbey overseas. About 1268 to 1270 Edmund Crouchback, Earl of Lancaster and son of Henry III, held an inquiry "
        "into his rights over it as patron, and in 1291 the Taxatio of Pope Nicholas IV records the church held by the agent of "
        "Lire for ten shillings.[[cite:f16c-mw-llangua]]",
        "When war came between England and France, the Crown took Lire’s lands into its own hands, and in 1414 Llangiwa was "
        "granted to the Carthusian house at Sheen. In the Valor Ecclesiasticus of about 1535 the manor was worth £2, and Sheen "
        "kept Llangiwa and its other Welsh lands until it was suppressed in 1539.[[cite:f16c-mw-llangua]]",
        "## The Church Today",
        "The church that stands there now is late medieval. It is small, of rubble stone, with a stone-tiled roof and a timber "
        "bell-turret at the west end, panelled with tall studs below and a row of small turned balusters above. The roof of "
        "the nave and the Perpendicular windows belong to the later fifteenth century; the chancel was built separately and "
        "may be older. Inside, the wagon roofs of nave and chancel still have their moulded ribs, painted eight-sided bosses "
        "and battlemented wall-plate, all of the late fifteenth century. There are two aumbries in the chancel, a panelled "
        "pulpit and reading desk of the eighteenth century, and a carved wooden figure of St James on the south wall of the "
        "nave.[[cite:f16c-cadw-llangua]]",
        "In the small churchyard stand the base and shaft of a medieval cross, and faint traces of other monastic buildings may "
        "still lie in the fields around.[[cite:f16c-mw-llangua]]",
        "## Kept for Those to Come",
        "The church owes its survival to care given in two centuries. In 1889 Thomas Nicholson of Hereford restored it, adding "
        "new windows and a vestry on the north side. In 1954 and 1955 E. A. Roiser carried out major repairs for Ivor "
        "Bulmer-Thomas, who chaired the Redundant Churches Fund, and who restored the church in memory of his wife, Dilys "
        "Thomas. The screen at the west end, with painted panels of the Virgin and Child, Christ, a king and a bishop, is said "
        "to have come at that time from a chapel at Whitford in Devon. Cadw listed the church at Grade II* in 1956, as a "
        "well-preserved and well-restored church of the fifteenth century with important medieval work.[[cite:f16c-cadw-llangua]]",
        "So the saint whom the calendars remember on 8 February, whose name passed to a parish in Cornwall and who may have "
        "nursed a saint in Ireland, is remembered still in the name of a quiet church in Gwent. Its dedication changed to St "
        "James, but whenever Llangiwa is spoken, Ciwa’s name is spoken too.[[cite:sp-ciwa-lbs]]",
    ],
    cy=[
        "## Y priordy ar lan Mynwy",
        "Beth bynnag am ei theithiau dros y môr, yng Ngwent y parhaodd ei henw hiraf, yn eglwys Llangiwa ar lan ddeheuol afon "
        "Mynwy. Yn ôl Cadw, mae’r cysegriad cyntaf, i’r santes Gymreig Ciwa, yn dangos bod yr eglwys yno cyn dyfod y "
        "Normaniaid.[[cite:f16c-cadw-llangua]]",
        "Wedi i William fitz Osbern oresgyn teyrnas Gymreig Gwent, rhoddwyd eglwys Llangiwa i abaty Benedictaidd Lire yn "
        "Normandi, a sefydlodd gell fynachaidd fechan wrth ei hymyl. Nid oes dim o’r tŷ hwnnw ar ôl; dywedid iddo sefyll ger y "
        "Great House yn Llangiwa.[[cite:f16c-cadw-llangua]] Mae cofnod Monastic Wales yn olrhain ei hanes. Rhoddwyd y faenor a’r "
        "eglwys i Lire cyn 1183, gan wneud Llangiwa yn briordy estron, tŷ a atebai i fam-abaty dros y môr. Tua 1268 i 1270 "
        "cynhaliodd Edmund Crouchback, Iarll Caerhirfryn a mab Harri III, ymholiad i’w hawliau drosto fel noddwr, ac yn 1291 "
        "mae Taxatio y Pab Nicholas IV yn cofnodi bod asiant Lire yn dal yr eglwys am ddeg swllt.[[cite:f16c-mw-llangua]]",
        "Pan ddaeth rhyfel rhwng Lloegr a Ffrainc, cymerodd y Goron diroedd Lire i’w dwylo ei hun, ac yn 1414 rhoddwyd Llangiwa "
        "i dŷ’r Carthwsiaid yn Sheen. Yn y Valor Ecclesiasticus tua 1535 roedd y faenor yn werth £2, a chadwodd Sheen Langiwa "
        "a’i diroedd Cymreig eraill nes ei diddymu yn 1539.[[cite:f16c-mw-llangua]]",
        "## Yr eglwys heddiw",
        "O ddiwedd yr Oesoedd Canol y daw’r eglwys sy’n sefyll yno heddiw. Mae’n fach, o gerrig rwbel, gyda tho o deils carreg "
        "a chlochdy pren yn y pen gorllewinol, a hwnnw’n banelau o styds tal oddi tano a rhes o falwstrau bach wedi’u turnio "
        "uwchben. Perthyn to’r corff a’r ffenestri Perpendicwlar i ddiwedd y bymthegfed ganrif; codwyd y gangell ar wahân ac "
        "efallai ei bod yn hŷn. Y tu mewn, mae gan doeau talcen crwn y corff a’r gangell eu hasennau mowldiog o hyd, bosiau "
        "wythochrog wedi’u paentio a phlât wal â bylchfur, i gyd o ddiwedd y bymthegfed ganrif. Mae dau gwpwrdd yn y gangell, "
        "pulpud a desg ddarllen baneliog o’r ddeunawfed ganrif, a delw bren gerfiedig o Sant Iago ar fur deheuol y "
        "corff.[[cite:f16c-cadw-llangua]]",
        "Yn y fynwent fechan saif bôn a choes croes ganoloesol, ac efallai fod olion gwan adeiladau mynachaidd eraill yn dal yn "
        "y caeau o gwmpas.[[cite:f16c-mw-llangua]]",
        "## Ei chadw i’r oesoedd a ddaw",
        "Mae’r eglwys yn ddyledus am ei pharhad i ofal mewn dwy ganrif. Yn 1889 adferwyd hi gan Thomas Nicholson o Henffordd, "
        "a ychwanegodd ffenestri newydd a festri ar yr ochr ogleddol. Yn 1954 ac 1955 gwnaeth E. A. Roiser waith atgyweirio "
        "mawr i Ivor Bulmer-Thomas, cadeirydd y Redundant Churches Fund, a adferodd yr eglwys er cof am ei wraig, Dilys Thomas. "
        "Dywedir mai bryd hynny y daeth y sgrin yn y pen gorllewinol, a’i phaneli paentiedig o’r Forwyn a’r Plentyn, Crist, "
        "brenin ac esgob, o gapel yn Whitford yn Nyfnaint. Rhestrodd Cadw yr eglwys yn Radd II* yn 1956, fel eglwys o’r "
        "bymthegfed ganrif wedi’i chadw a’i hadfer yn dda, gyda gwaith canoloesol pwysig.[[cite:f16c-cadw-llangua]]",
        "Felly mae’r santes a gofir yn y calendrau ar 8 Chwefror, yr aeth ei henw i blwyf yng Nghernyw ac a fu efallai’n magu "
        "sant yn Iwerddon, yn dal i gael ei chofio yn enw eglwys dawel yng Ngwent. Newidiodd y cysegriad i Sant Iago, ond bob "
        "tro y dywedir Llangiwa, dywedir enw Ciwa hefyd.[[cite:sp-ciwa-lbs]]",
    ],
)


# ================================================================ people/william-edwards
_c("f16c-dwb-wedwards", ("DWB", "Y Bywgraffiadur"), "EDWARDS, WILLIAM (1719–1789), Independent minister, and architect",
   ("Edward Ivor Williams, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Edward Ivor Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959"),
   ("He began preaching at about 22 under the influence of Edmund Jones and of Harri Smith, his labourer at Bryn-tail, whose "
    "eloquence astonished the ‘Old Prophet’; the meeting-house of 1743 stood beside a field named Waen-fach; the "
    "congregation, first a Methodist society, became an Independent church in 1745 and ordained Edwards and Thomas William "
    "(1717–1765) joint pastors; his name appears as William Edward on a letter of 30 March 1745 from Eglwysilan to the Caeo "
    "Association; sole pastor after Thomas William’s death; Thomas Morgan (1720–1799) wrote the account of the bridge, "
    "amplified by Edwards; four attempts; the bridges cost £1,153 18s. 2d., a loss of about £600; its unique design and rare "
    "beauty brought lasting fame; Pont-y-ty-pridd was named long before; bridges also at Betws and Wychtree; much work in "
    "Monmouthshire; contracted to rebuild Chepstow bridge but did not; son William killed at Gibraltar; further reading H. "
    "P. Richards (2006).",
    "Dechreuodd bregethu tua 22 oed dan ddylanwad Edmund Jones a Harri Smith, ei was ym Mryn-tail, y synnodd ei huodledd yr "
    "‘Hen Broffwyd’; safai tŷ cwrdd 1743 wrth gae o’r enw Waen-fach; daeth y gynulleidfa, cymdeithas Fethodistaidd i "
    "ddechrau, yn eglwys Annibynnol yn 1745 gan ordeinio Edwards a Thomas William (1717–1765) yn gyd-fugeiliaid; mae ei enw "
    "fel William Edward ar lythyr 30 Mawrth 1745 o Eglwysilan at Gymdeithasfa Caeo; bu’n unig fugail wedi marw Thomas "
    "William; ysgrifennodd Thomas Morgan (1720–1799) hanes y bont, a helaethwyd gan Edwards; pedwar cynnig; costiodd y "
    "pontydd £1,153 18s. 2c., colled o dua £600; daeth ei chynllun unigryw a’i harddwch prin ag enwogrwydd parhaol; roedd "
    "Pont-y-tŷ-pridd wedi cael ei henw ymhell cynt; pontydd hefyd yn y Betws a Wychtree; llawer o waith yn Sir Fynwy; "
    "contract i ailgodi pont Cas-gwent ond ni wnaeth; lladdwyd ei fab William yn Gibraltar; darllen pellach H. P. Richards "
    "(2006)."),
   "https://biography.wales/article/s-EDWA-WIL-1719")
_c("f16c-cadw-dolauhirion", ("Cadw", "Cadw"), "Dolauhirion Bridge (partly in Llandovery community) (listed building 16996, Grade I)",
   ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
   ("Road bridge across the Tywi about 0.9 miles from Llandovery, built in 1773 by Thomas Edwards, one of the outstanding works "
    "of the Edwards family of Pontypridd, with the weight-reducing pierced spandrels his father William introduced at "
    "Pontypridd in 1756, one of the very few post-Roman advances in masonry bridge building; perhaps the most elegant of the "
    "Edwards bridges, a broad elliptical arch of some 25 m span from natural rock abutments; a slate coping stone marked "
    "‘Thomas Edward 1773’; attributed to William by Thomas Rees (1815) and Samuel Lewis (1833); Grade I and Scheduled Ancient "
    "Monument CM005.",
    "Pont ffordd dros Dywi tua 0.9 milltir o Lanymddyfri, a godwyd yn 1773 gan Thomas Edwards, un o weithiau gorau teulu Edwards "
    "o Bontypridd, â’r tyllau yn y bwâu ysgwydd a gyflwynodd ei dad William ym Mhontypridd yn 1756 i ysgafnhau’r pwysau, un "
    "o’r ychydig iawn o ddatblygiadau ym maes codi pontydd carreg ers oes y Rhufeiniaid; efallai’r fwyaf gosgeiddig o "
    "bontydd Edwards, bwa eliptig llydan o tua 25 m o rychwant o ategion o graig naturiol; carreg gopa o lechen â’r geiriau "
    "‘Thomas Edward 1773’; priodolwyd hi i William gan Thomas Rees (1815) a Samuel Lewis (1833); Gradd I a Heneb Gofrestredig "
    "CM005."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=16996")

ADD["person:william-edwards"] = dict(
    en=[
        "## Harri Smith and the Old Prophet",
        "The bridge made his name, but the chapel at Groes-wen was his life’s work, and its story begins on his own farm. When "
        "he began to preach at about twenty-two, two men had stirred him: Edmund Jones, the ‘Old Prophet’, and Harri Smith, his "
        "labourer at Bryn-tail, whose eloquence had astonished the Old Prophet himself.[[cite:f16c-dwb-wedwards]]",
        "The meeting-house of 1743 stood beside a field called Waen-fach, near where the Independent chapel at Groes-wen stands "
        "today. The congregation had begun as a Methodist society. When it made itself an Independent church in 1745, it "
        "ordained two joint pastors, William Edwards and Thomas William. A letter of 30 March 1745, sent from Eglwysilan to the "
        "Methodist association at Caeo in support of the ordaining of exhorters, carries his name as William Edward. Thomas "
        "William died twenty years later, and from then until his own death William was the church’s only "
        "pastor.[[cite:f16c-dwb-wedwards]]",
        "## The Price of a Promise",
        "The hamlet of Pont-y-tŷ-pridd had its name long before William was born, and long before its bridge became famous. "
        "For the story of his work there, later writers have relied above all on his friend and former neighbour Thomas "
        "Morgan, whose account William himself enlarged and corrected. The Dictionary of Welsh Biography counts four attempts "
        "in all before he finished the bridge he had promised for £500. The bridges cost £1,153 18s. 2d. altogether, and with "
        "the other expenses he lost about £600 on the work. He had kept his word at his own cost, and the bridge’s unique "
        "design, rare beauty and technical secrets, in the Dictionary’s words, brought its designer lasting "
        "fame.[[cite:f16c-dwb-wedwards]]",
        "## Dolauhirion",
        "The idea of the holes lived on in his sons. Across the Tywi, about a mile from Llandovery, stands "
        "Dolauhirion Bridge, built in 1773 by Thomas Edwards. It has the round holes through the spandrels that his father had "
        "first used at Pontypridd in 1756 to lighten the load, which Cadw counts among the very few advances in masonry bridge "
        "building since Roman times.[[cite:f16c-cadw-dolauhirion]]",
        "It is perhaps the most elegant of all the Edwards bridges: one broad, flattened arch of some 25 metres springs from "
        "the natural rock on either bank to a thin crown high above the river, its spandrels laid in very thin courses and "
        "pierced with large round holes. In the middle of the south parapet a slate coping stone is cut with the words "
        "‘Thomas Edward 1773’. Even so, Thomas Rees in 1815 and Samuel Lewis in 1833 both gave the bridge to William himself. "
        "Cadw has listed it at Grade I as an outstanding example of the bold bridge designs of William Edwards and his sons, "
        "and it is also a scheduled ancient monument.[[cite:f16c-cadw-dolauhirion]]",
        "## A Family of Builders",
        "The Dictionary lists bridges of his at Betws in Glamorgan and at Wychtree as well as at Usk, Pontardawe, Dolau-hirion, "
        "Aberafan and Glasbury, some of them single arches less steep than Pontypridd. He did much bridge work in "
        "Monmouthshire, and he took a contract to rebuild the bridge at Chepstow, though in the end he did not build it. Three "
        "of his sons carried on the trade; the fourth, William, was killed at Gibraltar in time of war.[[cite:f16c-dwb-wedwards]]",
        "His story is told in full in H. P. Richards’s book of 2006, William Edwards, Architect, Builder, Minister: A Builder "
        "for Both Worlds, published by Pontypridd Museum. The title says it well. On the hill at Groes-wen and over the Taff "
        "below, the farmer’s son of Eglwysilan built for both worlds.[[cite:f16c-dwb-wedwards]]",
    ],
    cy=[
        "## Harri Smith a’r Hen Broffwyd",
        "Y bont a wnaeth ei enw, ond capel y Groes-wen oedd gwaith ei fywyd, ac ar ei fferm ei hun y mae ei stori’n dechrau. "
        "Pan ddechreuodd bregethu tua dwy ar hugain oed, roedd dau ddyn wedi ei gyffroi: Edmund Jones, yr ‘Hen Broffwyd’, a "
        "Harri Smith, ei was ym Mryn-tail, y synnodd ei huodledd yr Hen Broffwyd ei hun.[[cite:f16c-dwb-wedwards]]",
        "Safai tŷ cwrdd 1743 wrth gae o’r enw Waen-fach, yn agos at y fan lle mae capel Annibynnol y Groes-wen heddiw. "
        "Cymdeithas Fethodistaidd oedd y gynulleidfa ar y dechrau. Pan wnaeth ei hun yn eglwys Annibynnol yn 1745, ordeiniodd "
        "ddau gyd-fugail, William Edwards a Thomas William. Mae llythyr o 30 Mawrth 1745, a anfonwyd o Eglwysilan at "
        "Gymdeithasfa’r Methodistiaid yng Nghaeo o blaid ordeinio cynghorwyr, yn dwyn ei enw fel William Edward. Bu farw "
        "Thomas William ugain mlynedd yn ddiweddarach, ac o hynny hyd ei farw ei hun William oedd unig fugail yr "
        "eglwys.[[cite:f16c-dwb-wedwards]]",
        "## Pris addewid",
        "Roedd gan bentrefan Pont-y-tŷ-pridd ei enw ymhell cyn geni William, ac ymhell cyn i’w bont ddod yn enwog. Am hanes ei "
        "waith yno, ar ei gyfaill a’i gyn-gymydog Thomas Morgan y dibynnodd awduron diweddarach yn bennaf, a helaethodd a "
        "chywirodd William ei hun ei adroddiad. Mae’r Bywgraffiadur yn cyfrif pedwar cynnig i gyd cyn iddo orffen y bont a "
        "addawodd am £500. Costiodd y pontydd £1,153 18s. 2c. i gyd, a chyda’r costau eraill collodd tua £600 ar y gwaith. "
        "Cadwodd ei air ar ei gost ei hun, ac yng ngeiriau’r Bywgraffiadur daeth cynllun unigryw’r bont, ei harddwch prin a’i "
        "chyfrinachau technegol ag enwogrwydd parhaol i’w chynllunydd.[[cite:f16c-dwb-wedwards]]",
        "## Dolauhirion",
        "Bu syniad y tyllau fyw ar ôl yn ei feibion. Dros afon Tywi, tua chilomedr a hanner o Lanymddyfri, saif Pont "
        "Dolauhirion, a godwyd yn 1773 gan Thomas Edwards. Mae ganddi’r tyllau crwn drwy’r ysgwyddau a ddefnyddiodd ei dad "
        "gyntaf ym Mhontypridd yn 1756 i ysgafnhau’r pwysau, ac mae Cadw yn eu cyfrif ymhlith yr ychydig iawn o ddatblygiadau "
        "ym maes codi pontydd carreg ers oes y Rhufeiniaid.[[cite:f16c-cadw-dolauhirion]]",
        "Efallai mai hon yw’r fwyaf gosgeiddig o holl bontydd Edwards: un bwa llydan, gwastad o tua 25 metr yn codi o’r graig "
        "naturiol ar y ddwy lan i grib fain yn uchel uwchben yr afon, a’i hysgwyddau wedi’u gosod mewn cyrsiau tenau iawn a’u "
        "tyllu â thyllau crwn mawr. Yng nghanol y canllaw deheuol mae carreg gopa o lechen wedi’i naddu â’r geiriau ‘Thomas "
        "Edward 1773’. Er hynny, rhoddodd Thomas Rees yn 1815 a Samuel Lewis yn 1833 y bont i William ei hun. Mae Cadw wedi ei "
        "rhestru yn Radd I fel enghraifft ragorol o gynlluniau pontydd beiddgar William Edwards a’i feibion, ac mae hefyd yn "
        "heneb gofrestredig.[[cite:f16c-cadw-dolauhirion]]",
        "## Teulu o adeiladwyr",
        "Mae’r Bywgraffiadur yn rhestru pontydd o’i waith yn y Betws ym Morgannwg ac yn Wychtree yn ogystal ag ym Mrynbuga, "
        "Pontardawe, Dolau-hirion, Aberafan a’r Clas-ar-Wy, rhai ohonynt yn fwâu sengl llai serth na Phontypridd. Gwnaeth "
        "lawer o waith ar bontydd yn Sir Fynwy, a chymerodd gontract i ailgodi’r bont yng Nghas-gwent, er na chododd hi yn y "
        "diwedd. Aeth tri o’i feibion ymlaen â’r grefft; lladdwyd y pedwerydd, William, yn Gibraltar adeg "
        "rhyfel.[[cite:f16c-dwb-wedwards]]",
        "Adroddir ei stori yn llawn yn llyfr H. P. Richards o 2006, William Edwards, Architect, Builder, Minister: A Builder "
        "for Both Worlds, a gyhoeddwyd gan Amgueddfa Pontypridd. Mae’r teitl yn ei dweud hi’n dda. Ar y bryn yn y Groes-wen a "
        "thros Daf islaw, adeiladodd mab fferm Eglwysilan i’r ddau fyd.[[cite:f16c-dwb-wedwards]]",
    ],
)


# ================================================================ towns/ruthin
_c("f16c-lewis-ruthin", ("Lewis 1849", "Lewis 1849"), "Ruthin (Rhudd-Ddin or Rhuthyn), in A Topographical Dictionary of Wales",
   _LEWIS,
   ("Castle garrisoned for the king, attacked in 1644 by Sir Thomas Myddelton and Colonel Mytton and held; besieged again in "
    "February 1646 by Mytton and surrendered on honourable terms in April, then demolished; bought by Sir Richard Myddelton "
    "at the Restoration; a castellated mansion added by the Hon. Frederick West; Moel Famau pillar for the Jubilee of George "
    "III; labourers hired daily in the market place at harvest; the Free Grammar School founded by Dr Gabriel Goodman and "
    "endowed by Elizabeth with half the tithes of Llanelidan; its pupils included Dr John Davies, John Williams, John Wynne "
    "and Lord Kenyon; Christ’s Hospital founded by Goodman for a priest and twelve poor persons over fifty, endowed with the "
    "tithes of Ruthin and Llanrhudd, the Bishop of Bangor president; almspeople’s allowances; Godfrey Goodman’s bequest of "
    "1655; natives: Gabriel Goodman, translator of Parker’s Bible and promoter of Bishop Morgan’s Welsh translation, Sir "
    "Eubule Thelwall, Godfrey Goodman and Sir Thomas Exmewe.",
    "Daliwyd y castell dros y brenin, ymosododd Syr Thomas Myddelton a’r Cyrnol Mytton arno yn 1644 ac fe’i cadwyd; "
    "gwarchaewyd eto ym mis Chwefror 1646 gan Mytton ac ildiodd ar delerau anrhydeddus ym mis Ebrill, ac yna fe’i dymchwelwyd; "
    "prynwyd gan Syr Richard Myddelton adeg yr Adferiad; ychwanegodd yr Anrh. Frederick West blasty castellog; colofn Moel "
    "Famau i Jiwbilî Siôr III; cyflogi gweithwyr bob dydd ar y sgwâr adeg y cynhaeaf; sefydlwyd yr Ysgol Ramadeg Rydd gan y "
    "Dr Gabriel Goodman a’i gwaddoli gan Elisabeth â hanner degwm Llanelidan; ymhlith ei disgyblion roedd y Dr John Davies, "
    "John Williams, John Wynne a’r Arglwydd Kenyon; sefydlodd Goodman Ysbyty Crist i offeiriad a deuddeg o dlodion dros eu "
    "hanner cant, a’i waddoli â degwm Rhuthun a Llanrhudd, gydag Esgob Bangor yn llywydd; lwfansau’r elusenwyr; cymynrodd "
    "Godfrey Goodman 1655; brodorion: Gabriel Goodman, cyfieithydd Beibl Parker a hyrwyddwr cyfieithiad Cymraeg yr Esgob "
    "Morgan, Syr Eubule Thelwall, Godfrey Goodman a Syr Thomas Exmewe."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp356-368")
_c("f16c-cpat-ruthin", ("CPAT", "CPAT"), "Historic Settlement Survey – Denbighshire: Ruthin (2014)",
   ("Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys"),
   ("Christ’s Hospital almshouses were built in the college precinct in 1590 by the Dean of Westminster, a native of the "
    "town, and reconstructed in the nineteenth century; Ruthin School was refounded in 1574 with an endowment twenty years "
    "later, its buildings dating from 1700; the castle mill, thought to date from the late thirteenth century, is a rare "
    "medieval survival in Wales, of grey stone with red sandstone quoins and a cross in the east gable, its leat still below "
    "the castle; the castle site is now a hotel largely of the nineteenth century, with building phases in 1826 and 1849–52; "
    "the castle, church and market place were the three hearts of the town.",
    "Codwyd elusendai Ysbyty Crist yng nghlos y coleg yn 1590 gan Ddeon Westminster, brodor o’r dref, a’u hailgodi yn y "
    "bedwaredd ganrif ar bymtheg; ailsefydlwyd Ysgol Rhuthun yn 1574 a’i gwaddoli ugain mlynedd wedyn, a’i hadeiladau’n "
    "dyddio o 1700; credir bod melin y castell yn dyddio o ddiwedd y drydedd ganrif ar ddeg, ac mae’n oroesiad canoloesol "
    "prin yng Nghymru, o garreg lwyd â chonglfeini o dywodfaen coch a chroes yn y talcen dwyreiniol, a’i ffrwd yn dal islaw’r "
    "castell; gwesty o’r bedwaredd ganrif ar bymtheg yn bennaf sydd ar safle’r castell bellach, gyda chyfnodau adeiladu yn "
    "1826 ac 1849–52; y castell, yr eglwys a’r farchnad oedd tair calon y dref."),
   "https://heneb.org.uk/archive/cpat/ycom/denbigh/ruthin.pdf")

ADD["town:town-ruthin"] = dict(
    en=[
        "## Dean Goodman’s Gifts",
        "Among the people of the town in those years, none gave more to Ruthin than Gabriel Goodman. Born here, he became Dean "
        "of Westminster, was one of the translators of Archbishop Parker’s Bible, and was the chief promoter of Bishop Morgan’s "
        "translation of the Bible into Cymraeg.[[cite:f16c-lewis-ruthin]]",
        "In 1590 he built almshouses in the old college precinct beside St Peter’s.[[cite:f16c-cpat-ruthin]] By letters patent "
        "of Queen Elizabeth he made them Christ’s Hospital, for a priest and twelve poor people, ten men and two women to care "
        "for them, all unmarried when chosen and over fifty years of age. He endowed it with the tithes of Ruthin and "
        "Llanrhudd, and made the Bishop of Bangor its president and the priest its warden. In Lewis’s day each of the "
        "almspeople received three shillings a week and a pound every quarter, with coal, and gowns and shoes every year. The "
        "dean’s nephew, Godfrey Goodman, Bishop of Gloucester, left lands in Iâl in 1655 so that bread might be given every "
        "week to the poor of Ruthin.[[cite:f16c-lewis-ruthin]]",
        "## The Grammar School",
        "The Goodmans gave the town its school as well. The Clwyd-Powys Archaeological Trust records that Ruthin School was "
        "refounded in 1574 and given its endowment twenty years later, in buildings north-east of the church that date from "
        "1700.[[cite:f16c-cpat-ruthin]] Lewis tells how Queen Elizabeth endowed it with half the tithes of Llanelidan, so that "
        "boys born in Ruthin and Llanelidan were taught free.[[cite:f16c-lewis-ruthin]]",
        "Its pupils went far. Lewis names among them Dr John Davies, author of a grammar and a dictionary of Cymraeg; John "
        "Williams, Lord Keeper and Archbishop of York; John Wynne, principal of Jesus College, Oxford, and later Bishop of St "
        "Asaph and then of Bath and Wells; and Lloyd Kenyon, who became Lord Kenyon. Among the natives of the town he lists Sir "
        "Eubule Thelwall, principal and second founder of Jesus College, Oxford, and Sir Thomas Exmewe, Lord Mayor of London in "
        "1517.[[cite:f16c-lewis-ruthin]]",
        "## The Mill and the Market Place",
        "Down by the Clwyd, the castle mill is thought to date from the late thirteenth century. Built of grey stone, with red "
        "sandstone at its corners and around some of its windows and a cross in its east gable, it is a rare medieval survival "
        "in Wales, and its leat still runs below the castle.[[cite:f16c-cpat-ruthin]]",
        "The market place kept old ways alive. In Lewis’s time, during the hay and corn harvests, the farmers of the Vale of "
        "Clwyd came every morning to the market place to hire labourers for the day, who gathered there with their scythes and "
        "reaping-hooks. Above the town, on Moel Famau, the highest of the hills around, stood a pillar of freestone raised for "
        "the Jubilee of George III.[[cite:f16c-lewis-ruthin]]",
        "## The Red Castle Rebuilt",
        "The castle itself had one last hard war. Held for the king, it beat off Sir Thomas Myddelton and Colonel Mytton in "
        "1644. In February 1646 Mytton came again with a strong force, and after a stubborn defence the garrison gave up on "
        "honourable terms in April; Parliament then ordered the walls pulled down. At the Restoration Sir Richard Myddelton "
        "bought the castle.[[cite:f16c-lewis-ruthin]]",
        "Out of its ruins rose a new house. The Hon. Frederick West added a castellated mansion, the home of his son in Lewis’s "
        "day, and the building that stands there now, today a hotel, grew in stages in 1826 and from 1849 to "
        "1852.[[cite:f16c-lewis-ruthin,f16c-cpat-ruthin]] The red castle that gave Ruthin its name still stands at its heart, "
        "and the town that grew up around the castle, the church and the market place still keeps all "
        "three.[[cite:f16c-cpat-ruthin]]",
    ],
    cy=[
        "## Rhoddion y Deon Goodman",
        "O blith pobl y dref yn y blynyddoedd hynny, ni roddodd neb fwy i Ruthun na Gabriel Goodman. Fe’i ganed yma, daeth yn "
        "Ddeon Westminster, roedd yn un o gyfieithwyr Beibl yr Archesgob Parker, ac ef oedd prif hyrwyddwr cyfieithiad yr Esgob "
        "Morgan o’r Beibl i’r Gymraeg.[[cite:f16c-lewis-ruthin]]",
        "Yn 1590 cododd elusendai yn hen glos y coleg wrth ymyl eglwys Sant Pedr.[[cite:f16c-cpat-ruthin]] Drwy lythyrau "
        "breinio’r Frenhines Elisabeth gwnaeth hwy’n Ysbyty Crist, i offeiriad a deuddeg o dlodion, deg o ddynion a dwy o "
        "fenywod i ofalu amdanynt, pob un yn ddibriod pan ddewiswyd hwy a thros hanner cant oed. Gwaddolodd yr ysbyty â degwm "
        "Rhuthun a Llanrhudd, a gwneud Esgob Bangor yn llywydd a’r offeiriad yn warden. Yn nyddiau Lewis câi pob un o’r "
        "elusenwyr dri swllt yr wythnos a phunt bob chwarter, gyda glo, a gynau ac esgidiau bob blwyddyn. Gadawodd nai’r deon, "
        "Godfrey Goodman, Esgob Caerloyw, diroedd yn Iâl yn 1655 er mwyn rhoi bara bob wythnos i dlodion "
        "Rhuthun.[[cite:f16c-lewis-ruthin]]",
        "## Yr ysgol ramadeg",
        "Rhoddodd teulu Goodman ei hysgol i’r dref hefyd. Mae Ymddiriedolaeth Archaeolegol Clwyd-Powys yn cofnodi i Ysgol "
        "Rhuthun gael ei hailsefydlu yn 1574 a chael ei gwaddol ugain mlynedd yn ddiweddarach, mewn adeiladau i’r gogledd-ddwyrain "
        "o’r eglwys sy’n dyddio o 1700.[[cite:f16c-cpat-ruthin]] Mae Lewis yn adrodd sut y gwaddolodd y Frenhines Elisabeth hi â "
        "hanner degwm Llanelidan, fel y câi bechgyn a anwyd yn Rhuthun a Llanelidan eu dysgu’n rhad ac am "
        "ddim.[[cite:f16c-lewis-ruthin]]",
        "Aeth ei disgyblion ymhell. Mae Lewis yn enwi yn eu plith y Dr John Davies, awdur gramadeg a geiriadur Cymraeg; John "
        "Williams, yr Arglwydd Geidwad ac Archesgob Efrog; John Wynne, pennaeth Coleg Iesu, Rhydychen, ac wedyn Esgob Llanelwy "
        "ac yna Caerfaddon a Wells; a Lloyd Kenyon, a ddaeth yn Arglwydd Kenyon. Ymhlith brodorion y dref mae’n rhestru Syr "
        "Eubule Thelwall, pennaeth ac ail sylfaenydd Coleg Iesu, Rhydychen, a Syr Thomas Exmewe, Arglwydd Faer Llundain yn "
        "1517.[[cite:f16c-lewis-ruthin]]",
        "## Y felin a’r sgwâr",
        "I lawr wrth afon Clwyd, credir bod melin y castell yn dyddio o ddiwedd y drydedd ganrif ar ddeg. Wedi’i chodi o "
        "garreg lwyd, gyda thywodfaen coch ar ei chorneli ac o amgylch rhai o’i ffenestri a chroes yn ei thalcen dwyreiniol, "
        "mae’n oroesiad canoloesol prin yng Nghymru, ac mae ei ffrwd yn dal i redeg islaw’r castell.[[cite:f16c-cpat-ruthin]]",
        "Cadwai’r sgwâr hen arferion yn fyw. Yn amser Lewis, yn ystod cynaeafau’r gwair a’r ŷd, deuai ffermwyr Dyffryn Clwyd "
        "bob bore i’r sgwâr i gyflogi gweithwyr am y dydd, a ymgasglai yno gyda’u pladuriau a’u crymanau. Uwchben y dref, ar "
        "Foel Famau, yr uchaf o’r bryniau o gwmpas, safai colofn o garreg nadd a godwyd i Jiwbilî Siôr III.[[cite:f16c-lewis-ruthin]]",
        "## Ailgodi’r castell coch",
        "Cafodd y castell ei hun un rhyfel caled olaf. Wedi’i ddal dros y brenin, gyrrodd Syr Thomas Myddelton a’r Cyrnol "
        "Mytton yn ôl yn 1644. Ym mis Chwefror 1646 daeth Mytton eto gyda llu cryf, ac wedi amddiffyn styfnig ildiodd y "
        "garsiwn ar delerau anrhydeddus ym mis Ebrill; yna gorchmynnodd y Senedd dynnu’r muriau i lawr. Adeg yr Adferiad "
        "prynodd Syr Richard Myddelton y castell.[[cite:f16c-lewis-ruthin]]",
        "O’i adfeilion cododd tŷ newydd. Ychwanegodd yr Anrhydeddus Frederick West blasty castellog, cartref ei fab yn nyddiau "
        "Lewis, a thyfodd yr adeilad sy’n sefyll yno heddiw, gwesty bellach, fesul cam yn 1826 ac o 1849 hyd "
        "1852.[[cite:f16c-lewis-ruthin,f16c-cpat-ruthin]] Mae’r castell coch a roddodd ei enw i Ruthun yn dal yn ei chalon, ac "
        "mae’r dref a dyfodd o gwmpas y castell, yr eglwys a’r sgwâr yn dal i gadw’r tri.[[cite:f16c-cpat-ruthin]]",
    ],
)


# ================================================================ battles/pwlldyfach
_c("f16c-lloyd1-searovers", ("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
   "Chapter X, ‘The Age of the Sea-Rovers’, pp. 350–352 and notes",
   _LLOYD1,
   ("In 983 Ælfhere of Mercia, with Hywel ab Ieuaf of Gwynedd, attacked Einion ab Owain of Deheubarth, who repelled it with "
    "much slaughter; in 1012 Eadric Streona led an English attack on Mynyw, perhaps by sea, and in 1022 Eilaf, a Dane in "
    "Cnut’s service, repeated the raid; the life of St Cadog tells how he invaded Morgannwg with English and Danes and the "
    "clergy of Llancarfan carried their saint’s shrine to Mamheilad; between 950 and 1000 it was unusual for five years to "
    "pass without a recorded Danish attack; Anglesey, Llŷn, Dyfed and the Severn shores suffered most; the raiders sought "
    "the monasteries: Holyhead 961, Tywyn 963, Penmon 971, Clynnog 978, Mynyw 982, 988 and 999, and in 988 Llanbadarn Fawr, "
    "Llandudoch, Llanilltud and Llancarfan; captives were sold as slaves; Godfrey son of Harold carried off 2,000 from "
    "Anglesey in 987, and in 989 Maredudd redeemed many of his subjects at a penny a head; Anlaf Cuaran at Dublin (c. "
    "945–980) and his sons Gluniarainn and Sitric; the Limerick dynasty, masters of the Hebrides and Man; Magnus son of "
    "Harold at Penmon 971; Godfrey’s raids of 972, 980, 982 (Dyfed) and 987; in 999 St Davids was pillaged and Bishop "
    "Morgeneu slain.",
    "Yn 983 ymosododd Ælfhere o Fersia, gyda Hywel ab Ieuaf o Wynedd, ar Einion ab Owain o Ddeheubarth, a’u gyrrodd yn ôl "
    "gyda lladdfa fawr; yn 1012 arweiniodd Eadric Streona ymosodiad Seisnig ar Fynyw, efallai o’r môr, ac yn 1022 "
    "ailadroddodd Eilaf, Daniad yng ngwasanaeth Cnut, y cyrch; mae buchedd Sant Cadog yn adrodd iddo oresgyn Morgannwg gyda "
    "Saeson a Daniaid ac i glerigwyr Llancarfan gludo creirfa eu sant i Famheilad; rhwng 950 a 1000 anarferol oedd i bum "
    "mlynedd fynd heibio heb ymosodiad Danaidd a gofnodwyd; Môn, Llŷn, Dyfed a glannau Hafren a ddioddefodd fwyaf; ceisiai’r "
    "ysbeilwyr y mynachlogydd: Caergybi 961, Tywyn 963, Penmon 971, Clynnog 978, Mynyw 982, 988 a 999, ac yn 988 Llanbadarn "
    "Fawr, Llandudoch, Llanilltud a Llancarfan; gwerthid caethion; cipiodd Godfrey fab Harold 2,000 o Fôn yn 987, ac yn 989 "
    "prynodd Maredudd lawer o’i ddeiliaid yn ôl am geiniog y pen; Anlaf Cuaran yn Nulyn (tua 945–980) a’i feibion "
    "Gluniarainn a Sitric; llinach Limerick, meistri Ynysoedd Heledd a Manaw; Magnus fab Harold ym Mhenmon 971; cyrchoedd "
    "Godfrey yn 972, 980, 982 (Dyfed) a 987; yn 999 ysbeiliwyd Tyddewi a lladdwyd yr Esgob Morgeneu."),
   _L1URL)

ADD["battle:pwlldyfach"] = dict(
    en=[
        "## A Grandson of Einion",
        "Hywel’s readiness to defend his land ran in the family. His grandfather Einion ab Owain had stood for Deheubarth "
        "before him: in AD 983, when Ælfhere, the great ealdorman of Mercia, joined Hywel ab Ieuaf of Gwynedd to attack Einion, "
        "Einion drove them back with much slaughter.[[cite:f16c-lloyd1-searovers]]",
        "## The Age of the Sea-Rovers",
        "The raiders Hywel beat at Pwlldyfach were the heirs of a long and cruel trade. Lloyd found that in the half-century "
        "between AD 950 and 1000 it was unusual for more than five years to pass without a Danish attack on some part of Wales "
        "great enough to be written down in a chronicle. Môn, Llŷn, Dyfed and the shores of the Severn suffered most, but no "
        "part of the coast was safe.[[cite:f16c-lloyd1-searovers]]",
        "The raiders came above all for the wealth of the churches. Holyhead was plundered in AD 961, Tywyn in AD 963, Penmon "
        "in AD 971 and Clynnog in AD 978, and in AD 988 a whole line of holy places, among them Llanbadarn Fawr, Llandudoch, "
        "Llanilltud and Llancarfan. Much of the plunder was people, for the Danes were traders as well as pirates, and the "
        "slave trade was one of the richest branches of their business. Godfrey son of Harold is said to have carried two "
        "thousand captives from Môn in AD 987, and in AD 989 Maredudd ab Owain, uncle of Hywel’s father Edwin, bought back very "
        "many of his people from slavery at a penny a head.[[cite:f16c-lloyd1-searovers]]",
        "## Dublin and Limerick",
        "The sea-kings came from the Norse towns of Ireland. At Dublin Anlaf Cuaran ruled from about AD 945 until AD 980, and "
        "after him his sons Gluniarainn, ‘Iron-knee’, and Sitric of the Silken Beard. Yet the house of Limerick, which had "
        "also made itself master of the Hebrides and the Isle of Man, did Wales more harm. Magnus son of Harold, of that line, "
        "fell on Penmon in AD 971, and his brother Godfrey, who followed him, led fleets to Wales again and again: he harried "
        "Môn in AD 972, attacked it again in AD 980, invaded Dyfed in AD 982 and in AD 987 won a battle in Môn whose fame "
        "reached the annals of Ireland. To Lloyd, the Welsh of Maredudd’s age had no more persistent or pitiless enemy than "
        "Godfrey Haroldson.[[cite:f16c-lloyd1-searovers]]",
        "## Raids on Mynyw",
        "The danger did not end with the century. In AD 999 St Davids was plundered again and its bishop, Morgeneu, was "
        "killed. In 1012 Eadric, the Mercian earl, led an English attack on Mynyw, perhaps by sea with Danish ships, and in "
        "1022 Eilaf, a Dane in the service of King Cnut, raided the seat of St David once more. The life of St Cadog writes that "
        "Eilaf invaded Morgannwg with a force of English and Danes, and that the clergy of Llancarfan carried the shrine of "
        "their saint away to Mamheilad in the hills for safety.[[cite:f16c-lloyd1-searovers]]",
        "That was the world into which Hywel ab Edwin was born, and it shows what his victory meant. For three generations the "
        "people of Dyfed and of the coasts of Wales had watched the raiders come, the churches plundered and their neighbours "
        "carried off over the sea. In 1042, on the field of Pwlldyfach, a king of the old line of Hywel Dda met them and "
        "overthrew them.[[cite:b3d-lloyd2-rise]]",
    ],
    cy=[
        "## Ŵyr i Einion",
        "Roedd parodrwydd Hywel i amddiffyn ei wlad yn rhedeg yn y teulu. Roedd ei daid Einion ab Owain wedi sefyll dros "
        "Ddeheubarth o’i flaen: yn 983 OC, pan ymunodd Ælfhere, ealdorman mawr Mersia, â Hywel ab Ieuaf o Wynedd i ymosod ar "
        "Einion, gyrrodd Einion hwy’n ôl gyda lladdfa fawr.[[cite:f16c-lloyd1-searovers]]",
        "## Oes y môr-ladron",
        "Etifeddion masnach hir a chreulon oedd yr ysbeilwyr a drechodd Hywel ym Mhwlldyfach. Gwelodd Lloyd ei bod yn "
        "anarferol yn yr hanner canrif rhwng 950 OC a 1000 i fwy na phum mlynedd fynd heibio heb ymosodiad Danaidd ar ryw ran o "
        "Gymru a oedd yn ddigon mawr i’w gofnodi mewn cronicl. Môn, Llŷn, Dyfed a glannau Hafren a ddioddefodd fwyaf, ond nid "
        "oedd unrhyw ran o’r arfordir yn ddiogel.[[cite:f16c-lloyd1-searovers]]",
        "Am gyfoeth yr eglwysi y deuai’r ysbeilwyr yn anad dim. Ysbeiliwyd Caergybi yn 961 OC, Tywyn yn 963 OC, Penmon yn 971 "
        "OC a Chlynnog yn 978 OC, ac yn 988 OC res gyfan o leoedd sanctaidd, yn eu plith Llanbadarn Fawr, Llandudoch, Llanilltud "
        "a Llancarfan. Pobl oedd llawer o’r ysbail, oherwydd masnachwyr yn ogystal â môr-ladron oedd y Daniaid, a’r fasnach "
        "gaethweision oedd un o ganghennau cyfoethocaf eu busnes. Dywedir i Godfrey fab Harold gludo dwy fil o gaethion o Fôn "
        "yn 987 OC, ac yn 989 OC prynodd Maredudd ab Owain, ewythr Edwin tad Hywel, lawer iawn o’i bobl yn ôl o gaethiwed am "
        "geiniog y pen.[[cite:f16c-lloyd1-searovers]]",
        "## Dulyn a Limerick",
        "O drefi Llychlynnaidd Iwerddon y daeth brenhinoedd y môr. Yn Nulyn teyrnasodd Anlaf Cuaran o tua 945 OC hyd 980 OC, "
        "ac ar ei ôl ei feibion Gluniarainn, ‘Penglin Haearn’, a Sitric Farf Sidan. Eto i gyd, tŷ Limerick, a oedd hefyd wedi "
        "gwneud ei hun yn feistr ar Ynysoedd Heledd ac Ynys Manaw, a wnaeth fwy o niwed i Gymru. Syrthiodd Magnus fab Harold, "
        "o’r llinach honno, ar Benmon yn 971 OC, ac arweiniodd ei frawd Godfrey, a’i dilynodd, lyngesau i Gymru dro ar ôl tro: "
        "anrheithiodd Fôn yn 972 OC, ymosododd arni eto yn 980 OC, goresgynnodd Ddyfed yn 982 OC ac yn 987 OC enillodd frwydr "
        "ym Môn y cyrhaeddodd ei henw gronicl Iwerddon. I Lloyd, nid oedd gan Gymry oes Maredudd elyn mwy dyfal na didostur "
        "na Godfrey fab Harold.[[cite:f16c-lloyd1-searovers]]",
        "## Cyrchoedd ar Fynyw",
        "Ni ddaeth y perygl i ben gyda’r ganrif. Yn 999 OC ysbeiliwyd Tyddewi eto a lladdwyd ei hesgob, Morgeneu. Yn 1012 "
        "arweiniodd Eadric, iarll Mersia, ymosodiad Seisnig ar Fynyw, efallai o’r môr gyda llongau Danaidd, ac yn 1022 "
        "ysbeiliodd Eilaf, Daniad yng ngwasanaeth y Brenin Cnut, sedd Dewi unwaith eto. Mae buchedd Sant Cadog yn adrodd i "
        "Eilaf oresgyn Morgannwg gyda llu o Saeson a Daniaid, ac i glerigwyr Llancarfan gludo creirfa eu sant i Famheilad yn y "
        "bryniau er diogelwch.[[cite:f16c-lloyd1-searovers]]",
        "I’r byd hwnnw y ganed Hywel ab Edwin, ac mae’n dangos beth oedd ystyr ei fuddugoliaeth. Am dair cenhedlaeth roedd "
        "pobl Dyfed a glannau Cymru wedi gwylio’r ysbeilwyr yn dod, yr eglwysi’n cael eu hysbeilio a’u cymdogion yn cael eu "
        "cludo dros y môr. Yn 1042, ar faes Pwlldyfach, cyfarfu brenin o hen linach Hywel Dda â hwy a’u trechu’n "
        "llwyr.[[cite:b3d-lloyd2-rise]]",
    ],
)


# ================================================================ towns/monmouth
_c("f16c-ggat-monmouth", ("GGAT", "GGAT"), "Lower Wye Valley Historic Landscape Characterisation: HLCA 011 Monmouth",
   ("Glamorgan-Gwent Archaeological Trust for Cadw", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent ar ran Cadw"),
   ("The Roman fort of Blestium is largely accepted to have been at Monmouth; GGAT excavations on Monnow Street found more "
    "Roman evidence; second- to fourth-century settlement mainly civilian with much ironworking; Forest of Dean ore and the "
    "Wye; medieval mills and a bloomery; St Cadoc’s church incorporated into the Benedictine priory from c. 1075, Speed’s "
    "‘Monks Church’; Monnow Street burgages flourishing by 1086; St Thomas’s, Overmonnow, by 1186; castle held by Norman "
    "lords until 1267, then granted with the Three Castles to Edmund Crouchback; refurbished by the Lancasters; Great Tower "
    "of the early twelfth century and thirteenth-century hall; fell to Parliament in 1645 and slighted on Cromwell’s order "
    "in 1646; until then curtain wall, gatehouse and round keep; sixteenth-century rebuilding in stone, fireplaces and "
    "chimneys; Speed’s map of 1610; Monmouth School 1614–15, enlarged 1864–5; county families and the Beauforts; "
    "Picturesque tourists and inns; Shire Hall renovated 1829 by Edward Haycock; 286 listed buildings, four at Grade I.",
    "Derbynnir yn gyffredinol mai yn Nhrefynwy yr oedd caer Rufeinig Blestium; cafodd cloddiadau GGAT ar Monnow Street ragor "
    "o dystiolaeth Rufeinig; anheddiad sifil yn bennaf o’r ail i’r bedwaredd ganrif gyda llawer o waith haearn; mwyn Fforest "
    "y Ddena ac afon Gwy; melinau a ffwrnais haearn ganoloesol; ymgorfforwyd eglwys Cadog yn y priordy Benedictaidd o tua "
    "1075, ‘Monks Church’ Speed; bwrdeisiaethau Monnow Street yn ffynnu erbyn 1086; eglwys Sant Tomos, Trefynwy dros Fynwy, "
    "erbyn 1186; daliwyd y castell gan arglwyddi Normanaidd hyd 1267, ac yna’i roi gyda’r Tri Chastell i Edmund Crouchback; "
    "adnewyddwyd gan deulu Caerhirfryn; y Tŵr Mawr o ddechrau’r ddeuddegfed ganrif a neuadd o’r drydedd ganrif ar ddeg; "
    "syrthiodd i’r Senedd yn 1645 a’i ddifrodi ar orchymyn Cromwell yn 1646; hyd hynny llenfur, porthdy a gorthwr crwn; "
    "ailgodi mewn carreg, lleoedd tân a simneiau yn yr unfed ganrif ar bymtheg; map Speed 1610; Ysgol Trefynwy 1614–15, "
    "ehangwyd 1864–5; teuluoedd y sir a’r Beaufortiaid; ymwelwyr y mudiad Pictiwrésg a’r tafarnau; adnewyddu Neuadd y Sir "
    "yn 1829 gan Edward Haycock; 286 o adeiladau rhestredig, pedwar yn Radd I."),
   "https://www.ggat.org.uk/cadw/historic_landscape/wye_valley/english/wyevalley_011.htm")
_c("f16c-mw-monmouth", ("Monastic Wales", "Cymru Fynachaidd"), "Monmouth (Priory)",
   ("Monastic Wales, site database", "Monastic Wales, cronfa ddata’r safleoedd"),
   ("Wihenoc, lord of Monmouth, granted the church of St Cadoc and other endowments to the abbey of St Florent de Saumur in "
    "Anjou to found an alien priory; William the Conqueror confirmed the endowment before his death in 1086; the church was "
    "dedicated by Bishop Hervey of Bangor in 1101; the nave served as the parish church, divided from the monks’ choir by a "
    "screen; in 1398 Boniface IX granted an indulgence to pilgrims on great festivals and the feasts of the dedication and "
    "relics; independent as a denizen priory in 1415; still functioning in June 1536; its remains preserved in St Mary’s, "
    "rebuilt in the eighteenth century.",
    "Rhoddodd Wihenoc, arglwydd Trefynwy, eglwys Cadog a gwaddolion eraill i abaty St Florent de Saumur yn Anjou i sefydlu "
    "priordy estron; cadarnhaodd Gwilym y Gorchfygwr y gwaddol cyn ei farw yn 1086; cysegrwyd yr eglwys gan yr Esgob Hervey "
    "o Fangor yn 1101; gwasanaethai’r corff fel eglwys y plwyf, wedi’i wahanu oddi wrth gôr y mynaich gan sgrin; yn 1398 "
    "rhoddodd Boniffas IX faddeuant i bererinion ar y prif wyliau ac ar wyliau’r cysegru a’r creiriau; annibynnol fel priordy "
    "brodorol yn 1415; yn dal i weithio ym mis Mehefin 1536; cedwir ei olion yn eglwys y Santes Fair, a ailgodwyd yn y "
    "ddeunawfed ganrif."),
   "https://monasticwales.org/site/9")

ADD["town:town-monmouth"] = dict(
    en=[
        "## Iron at Blestium",
        "The town’s story is far older than its borough charter. The Roman fort of Blestium, named in the Antonine Itinerary, "
        "is generally accepted to have stood at Monmouth, and digging by the Glamorgan-Gwent Archaeological Trust along Monnow "
        "Street has found more signs of Roman life. The first settlement was probably military, but from the second to the "
        "fourth century AD it seems to have been mainly a civilian place, and a wealth of evidence for ironworking shows a "
        "living based on industry. The iron ore of the Forest of Dean close by, and the Wye to carry goods, gave the place its "
        "chance, and a medieval bloomery and several mills have been found in the town.[[cite:f16c-ggat-monmouth]]",
        "## The Monks of St Florent",
        "The old church of St Cadog became the heart of a priory. Wihenoc, lord of Monmouth, gave it with other lands to the "
        "abbey of St Florent at Saumur in Anjou, to found a priory, and William the Conqueror confirmed the gift before his "
        "death in 1086. In 1101 the church was dedicated by Hervey, Bishop of Bangor. While the monks were there, the nave of "
        "their church served as the parish church, divided from the monks’ choir by a screen.[[cite:f16c-mw-monmouth]]",
        "Pilgrims came too. In 1398 Pope Boniface IX granted an indulgence to those who visited the priory on the great feasts "
        "and on the feasts of its dedication and of its relics. In 1415 the priory won its independence from St Florent, and "
        "it was still at work in June 1536. Its church lives on in St Mary’s, rebuilt in the eighteenth century, which John "
        "Speed marked on his map as the ‘Monks Church’.[[cite:f16c-mw-monmouth,f16c-ggat-monmouth]]",
        "Below the castle the town grew along Monnow Street, where burgage plots were flourishing by the time of Domesday in "
        "1086, and across the river the suburb of Overmonnow had its own church of St Thomas by 1186.[[cite:f16c-ggat-monmouth]]",
        "## The Lords of Lancaster",
        "Norman lords held the castle as the head of an independent lordship until 1267, when it was granted, with the Three "
        "Castles of White Castle, Grosmont and Skenfrith, to Edmund Crouchback, son of Henry III, as Earl of Lancaster. The "
        "house of Lancaster rebuilt it in the thirteenth and fourteenth centuries. What is left are two linked buildings of "
        "local Old Red Sandstone: the Great Tower, of the first half of the twelfth century, and the great hall of the "
        "thirteenth.[[cite:f16c-ggat-monmouth]]",
        "Until the Civil War a curtain wall, a gatehouse and a round keep still stood. The castle was held for each side in "
        "turn and fell to Parliament in 1645, and when Cromwell came in 1646 he ordered it slighted, which is why only a "
        "fragment of it stands today.[[cite:f16c-ggat-monmouth]]",
        "## Stone, Schools and Visitors",
        "The sixteenth century, when Monmouth became a shire town, was a time of rebuilding. Many of the old timber houses were "
        "rebuilt in stone, and open hearths gave way to fireplaces and chimneys; by the time of Speed’s map of 1610 the town "
        "was flourishing. Monmouth School, set around a central courtyard, was first built in 1614–15 and much enlarged in "
        "1864–5, and it now commands the view of the town from the Wye Bridge.[[cite:f16c-ggat-monmouth]]",
        "Leading county families built town houses here, many drawn by the Beaufort family, and in the later eighteenth "
        "century the growing numbers of visitors brought by the Picturesque movement may have hastened the building of inns and "
        "hotels. The Shire Hall was renovated in 1829 under the architect Edward Haycock of Shrewsbury. Today the town holds "
        "286 listed buildings, four of them at Grade I, Great Castle House, the castle, the Monnow Bridge and Gateway and the "
        "Shire Hall, and it still keeps its medieval street plan.[[cite:f16c-ggat-monmouth]]",
    ],
    cy=[
        "## Haearn yn Blestium",
        "Mae stori’r dref yn llawer hŷn na’i siarter bwrdeistref. Derbynnir yn gyffredinol mai yn Nhrefynwy y safai caer "
        "Rufeinig Blestium, a enwir yn Itinerari Antoninus, ac mae cloddio gan Ymddiriedolaeth Archaeolegol Morgannwg-Gwent ar "
        "hyd Monnow Street wedi dod o hyd i ragor o arwyddion o fywyd Rhufeinig. Milwrol oedd yr anheddiad cyntaf yn ôl pob "
        "tebyg, ond o’r ail i’r bedwaredd ganrif OC ymddengys mai lle sifil oedd yn bennaf, ac mae digonedd o dystiolaeth am "
        "weithio haearn yn dangos bywoliaeth wedi’i seilio ar ddiwydiant. Mwyn haearn Fforest y Ddena gerllaw, ac afon Gwy i "
        "gludo nwyddau, a roddodd ei chyfle i’r lle, a chafwyd hyd i ffwrnais haearn ganoloesol a sawl melin yn y "
        "dref.[[cite:f16c-ggat-monmouth]]",
        "## Mynaich St Florent",
        "Daeth hen eglwys Cadog yn galon priordy. Rhoddodd Wihenoc, arglwydd Trefynwy, hi gyda thiroedd eraill i abaty St "
        "Florent yn Saumur yn Anjou, i sefydlu priordy, a chadarnhaodd Gwilym y Gorchfygwr y rhodd cyn ei farw yn 1086. Yn "
        "1101 cysegrwyd yr eglwys gan Hervey, Esgob Bangor. Tra bu’r mynaich yno, gwasanaethai corff eu heglwys fel eglwys y "
        "plwyf, wedi’i wahanu oddi wrth gôr y mynaich gan sgrin.[[cite:f16c-mw-monmouth]]",
        "Deuai pererinion hefyd. Yn 1398 rhoddodd y Pab Boniffas IX faddeuant i’r rhai a ymwelai â’r priordy ar y prif wyliau "
        "ac ar wyliau ei gysegru a’i greiriau. Yn 1415 enillodd y priordy ei annibyniaeth oddi ar St Florent, ac roedd yn dal "
        "wrth ei waith ym mis Mehefin 1536. Mae ei eglwys yn byw ymlaen yn eglwys y Santes Fair, a ailgodwyd yn y ddeunawfed "
        "ganrif, ac a nododd John Speed ar ei fap fel y ‘Monks Church’.[[cite:f16c-mw-monmouth,f16c-ggat-monmouth]]",
        "Islaw’r castell tyfodd y dref ar hyd Monnow Street, lle roedd lleiniau bwrdais yn ffynnu erbyn Domesday yn 1086, a "
        "thros yr afon roedd gan faestref Trefynwy dros Fynwy ei heglwys ei hun, Sant Tomos, erbyn 1186.[[cite:f16c-ggat-monmouth]]",
        "## Arglwyddi Caerhirfryn",
        "Daliodd arglwyddi Normanaidd y castell yn ben ar arglwyddiaeth annibynnol hyd 1267, pan roddwyd ef, gyda’r Tri "
        "Chastell, y Castell Gwyn, y Grysmwnt ac Ynysgynwraidd, i Edmund Crouchback, mab Harri III, fel Iarll Caerhirfryn. "
        "Ailgododd tŷ Caerhirfryn ef yn y drydedd a’r bedwaredd ganrif ar ddeg. Yr hyn sydd ar ôl yw dau adeilad cysylltiedig o "
        "Hen Dywodfaen Coch lleol: y Tŵr Mawr, o hanner cyntaf y ddeuddegfed ganrif, a’r neuadd fawr o’r drydedd ganrif ar "
        "ddeg.[[cite:f16c-ggat-monmouth]]",
        "Hyd at y Rhyfel Cartref roedd llenfur, porthdy a gorthwr crwn yn dal i sefyll. Daliwyd y castell dros y naill ochr a’r "
        "llall bob yn ail a syrthiodd i’r Senedd yn 1645, a phan ddaeth Cromwell yn 1646 gorchmynnodd ei ddifrodi, a dyna pam "
        "mai dim ond darn ohono sy’n sefyll heddiw.[[cite:f16c-ggat-monmouth]]",
        "## Carreg, ysgolion ac ymwelwyr",
        "Roedd yr unfed ganrif ar bymtheg, pan ddaeth Trefynwy yn dref sirol, yn gyfnod o ailadeiladu. Ailgodwyd llawer o’r hen "
        "dai pren mewn carreg, ac ildiodd yr aelwydydd agored i leoedd tân a simneiau; erbyn map Speed yn 1610 roedd y dref yn "
        "ffynnu. Codwyd Ysgol Trefynwy, o amgylch cwrt canolog, gyntaf yn 1614–15 a’i hehangu’n fawr yn 1864–5, ac mae’n "
        "teyrnasu dros yr olygfa o’r dref o Bont Gwy heddiw.[[cite:f16c-ggat-monmouth]]",
        "Cododd teuluoedd blaenllaw’r sir dai tref yma, llawer wedi’u denu gan deulu Beaufort, ac yn niwedd y ddeunawfed ganrif "
        "efallai i’r nifer cynyddol o ymwelwyr a ddaeth yn sgil y mudiad Pictiwrésg brysuro’r gwaith o godi tafarnau a "
        "gwestai. Adnewyddwyd Neuadd y Sir yn 1829 dan y pensaer Edward Haycock o’r Amwythig. Heddiw mae 286 o adeiladau "
        "rhestredig yn y dref, a phedwar ohonynt yn Radd I, Great Castle House, y castell, Pont a Phorth Mynwy a Neuadd y Sir, "
        "ac mae’n dal i gadw cynllun ei strydoedd canoloesol.[[cite:f16c-ggat-monmouth]]",
    ],
)


# ================================================================ battles/bannguolou
_c("f16c-lloyd1-rhodri", ("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
   "Chapter X, ‘The Age of the Sea-Rovers’, pp. 325–327 and notes 17–27",
   _LLOYD1,
   ("Rhodri took Powys, being through his mother Nest the old king’s nephew; Seisyllwg, formed by the union of Ceredigion and "
    "Ystrad Tywi, came to him soon after 872, when Gwgon, the last king of Ceredigion, was drowned; his marriage to "
    "Angharad, Gwgon’s sister, gave no legal claim but made intervention easy and gave his sons rights there; at his death he "
    "held all North Wales and the South except Dyfed, Brycheiniog, Gwent and Glywysing; Anglesey was ravaged in 853 (or 854) "
    "by the Dubhgaill or ‘black’ Danes, and in 856 Rhodri killed their leader Horm; the ‘Sunday’s fight’ in Anglesey in 877 "
    "must have been against a heathen foe, and the Irish chronicles say Rhodri sought safety in Ireland that year; he fell "
    "to the English the next year with Gwriad, his son or brother; a later rout of the English was hailed as ‘God’s vengeance "
    "for the slaughter of Rhodri’; six sons, Anarawd, the eldest, taking Anglesey and Cadell most probably a domain in the "
    "South; note 17: from about 850 the Harleian chronicle is one year behind the true reckoning (the fall of York under 866 "
    "for 867; Aed Finnliath’s death under 878 for 879).",
    "Cymerodd Rhodri Bowys, ac yntau drwy ei fam Nest yn nai i’r hen frenin; daeth Seisyllwg, a ffurfiwyd drwy uno Ceredigion "
    "ac Ystrad Tywi, iddo yn fuan wedi 872, pan foddwyd Gwgon, brenin olaf Ceredigion; ni roddodd ei briodas ag Angharad, "
    "chwaer Gwgon, hawl gyfreithiol iddo ond gwnaeth ymyrryd yn hawdd a rhoi hawliau yno i’w feibion; adeg ei farw daliai "
    "holl Ogledd Cymru a’r De ac eithrio Dyfed, Brycheiniog, Gwent a Glywysing; anrheithiwyd Môn yn 853 (neu 854) gan y "
    "Dubhgaill neu’r Daniaid ‘duon’, ac yn 856 lladdodd Rhodri eu harweinydd Horm; rhaid mai yn erbyn gelyn paganaidd yr "
    "ymladdwyd ‘Gwaith Dydd Sul’ ym Môn yn 877, ac mae croniclau Iwerddon yn dweud i Rodri geisio lloches yn Iwerddon y "
    "flwyddyn honno; syrthiodd i’r Saeson y flwyddyn wedyn gyda Gwriad, ei fab neu ei frawd; croesawyd trechu’r Saeson "
    "rai blynyddoedd wedyn fel ‘dial Duw am ladd Rhodri’; chwe mab, gydag Anarawd, yr hynaf, yn cymryd Môn a Chadell yn ôl "
    "pob tebyg diriogaeth yn y De; nodyn 17: o tua 850 mae cronicl Harley flwyddyn ar ei hôl hi (cwymp Efrog dan 866 yn lle "
    "867; marw Aed Finnliath dan 878 yn lle 879)."),
   _L1URL)
_c("f16c-lloyd1-asser", ("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
   "Chapter VII, ‘The Age of Isolation’, pp. 226–227 and notes 158–160",
   _LLOYD1,
   ("Bishop Asser of St David’s, a relative of Bishop Nobis, was brought up in the famous monastery of Dewi and promoted from "
    "scholar through priest to the highest dignity the place could give; he was in every respect a child of the Welsh "
    "monastic system, and it is to the credit of St David’s that, when King Alfred was trying to revive learning in Wessex, "
    "Asser was there to be found; he coupled himself with Nobis as one of the bishops of the parochia of St David.",
    "Magwyd yr Esgob Asser o Dyddewi, perthynas i’r Esgob Nobis, ym mynachlog enwog Dewi a’i ddyrchafu o ysgolhaig drwy "
    "offeiriad i’r urddas uchaf y gallai’r lle ei roi; roedd ym mhob ffordd yn blentyn i gyfundrefn fynachaidd Cymru, ac mae’n "
    "glod i Dyddewi fod Asser yno i’w gael pan oedd y Brenin Alfred yn ceisio adfywio dysg yn Wessex; cysylltodd ei hun â "
    "Nobis fel un o esgobion plwyf Dewi."),
   _L1URL)

ADD["battle:bannguolou873"] = dict(
    en=[
        "## Rhodri’s Wide Realm",
        "All these years belong to the reign of Rhodri, the king of Gwynedd who came to be called the Great. He had won "
        "Powys, for through his mother Nest he was the nephew of its old king, and Lloyd thought that defeat at the hands of "
        "Mercia had readied the men of Powys to accept a deliverer from the fastnesses of Snowdon.[[cite:f16c-lloyd1-rhodri]]",
        "His second great gain was Seisyllwg, the land made more than a century before by joining Ceredigion and Ystrad Tywi. "
        "It came to him soon after AD 872, when Gwgon, the last king of Ceredigion, was drowned. Lloyd explains that Rhodri’s "
        "marriage to Angharad, Gwgon’s sister, gave him no legal claim to the land, but made it easy for him to step in and "
        "gave his sons rights there that were more widely recognised. At his death Rhodri held the whole of North Wales and "
        "every part of the South except the kingdoms of Dyfed, Brycheiniog, Gwent and Glywysing.[[cite:f16c-lloyd1-rhodri]]",
        "## The Black Gentiles",
        "Yet in all his long reign Rhodri was never free of the Danes. In AD 853 or 854 Môn was ravaged by the Dubhgaill, the "
        "‘black’ Danes newly come into the Irish Sea, and in AD 856 Rhodri struck back and killed their leader, Horm. He was "
        "still fighting the ‘black gentiles’ at the end of his life. Lloyd judged that the ‘Sunday’s fight’ in Môn must have "
        "been against a heathen enemy, and the Irish chronicles say that in that year Rhodri, king of the Welsh, went to "
        "Ireland for safety from them.[[cite:f16c-lloyd1-rhodri]]",
        "The next year he was back in Wales, and he fell to the English, with his son, or his brother, Gwriad. How he died is "
        "not known, but the Cymry long remembered it: a rout of the English some years later was hailed as ‘God’s vengeance for "
        "the slaughter of Rhodri’. He left six sons to carry on his line. Anarawd, the eldest, took Môn and the nearby parts "
        "of Gwynedd, and Cadell most probably a large share of the South, where his descendants ruled for many "
        "generations.[[cite:f16c-lloyd1-rhodri]]",
        "## Asser of Mynyw",
        "The bishop whose death opens the annal of Bannguolou had a famous kinsman. Asser, a relative of Bishop Nobis, was "
        "brought up in the great monastery of Dewi, and rose there from scholar to priest and at last to the highest office "
        "the place could give him. To Lloyd he was in every way a child of the Welsh monastic system, and Lloyd counted it to "
        "the credit of St Davids that, when King Alfred was trying to revive learning in Wessex, a scholar such as Asser was "
        "there to be found.[[cite:f16c-lloyd1-asser]]",
        "## Counting the Years",
        "One more thing makes the years of Bannguolou hard to fix. Lloyd found reason to think that from about AD 850 the "
        "Welsh Annals run one year behind the true reckoning. He pointed to the fall of York, entered under AD 866 instead of "
        "AD 867, and to the death of the Irish king Aed Finnliath, entered under AD 878, though the Irish records show that it "
        "came in AD 879. That is why Lloyd puts the Sunday battle in Môn in AD 877, a year after the annal’s "
        "entry.[[cite:f16c-lloyd1-rhodri]]",
        "So the short line of Bannguolou sits in a crowded and dangerous time: a king of Gwynedd drawing the lands of Wales "
        "together, Danes on the sea, a scholar of St Davids on his way to fame, and a battle whose place and foe no record "
        "names. I have set down what the chronicles say, and leave the rest unguessed.[[cite:f16c-lloyd1-rhodri]]",
    ],
    cy=[
        "## Teyrnas eang Rhodri",
        "I deyrnasiad Rhodri, brenin Gwynedd a ddaeth i’w alw’n Rhodri Mawr, y perthyn yr holl flynyddoedd hyn. Roedd wedi "
        "ennill Powys, oherwydd drwy ei fam Nest roedd yn nai i’w hen frenin, a chredai Lloyd fod colli yn erbyn Mersia wedi "
        "paratoi gwŷr Powys i dderbyn gwaredwr o gadarnleoedd Eryri.[[cite:f16c-lloyd1-rhodri]]",
        "Ei ail enilliad mawr oedd Seisyllwg, y wlad a wnaed fwy na chanrif ynghynt drwy uno Ceredigion ac Ystrad Tywi. Daeth "
        "iddo yn fuan wedi 872 OC, pan foddwyd Gwgon, brenin olaf Ceredigion. Mae Lloyd yn egluro na roddodd priodas Rhodri ag "
        "Angharad, chwaer Gwgon, hawl gyfreithiol iddo ar y wlad, ond iddi ei gwneud yn hawdd iddo gamu i mewn a rhoi hawliau "
        "yno i’w feibion a gâi eu cydnabod yn ehangach. Adeg ei farw daliai Rhodri holl Ogledd Cymru a phob rhan o’r De ac "
        "eithrio teyrnasoedd Dyfed, Brycheiniog, Gwent a Glywysing.[[cite:f16c-lloyd1-rhodri]]",
        "## Y paganiaid duon",
        "Eto i gyd, ni fu Rhodri yn rhydd o’r Daniaid drwy gydol ei deyrnasiad hir. Yn 853 neu 854 OC anrheithiwyd Môn gan y "
        "Dubhgaill, y Daniaid ‘duon’ a oedd newydd ddod i Fôr Iwerddon, ac yn 856 OC tarodd Rhodri’n ôl a lladd eu harweinydd, "
        "Horm. Roedd yn dal i ymladd y ‘paganiaid duon’ ar ddiwedd ei oes. Barnai Lloyd mai yn erbyn gelyn paganaidd yr "
        "ymladdwyd ‘Gwaith Dydd Sul’ ym Môn, ac mae croniclau Iwerddon yn dweud i Rodri, brenin y Cymry, fynd i Iwerddon y "
        "flwyddyn honno er diogelwch rhagddynt.[[cite:f16c-lloyd1-rhodri]]",
        "Y flwyddyn wedyn roedd yn ôl yng Nghymru, a syrthiodd i’r Saeson, gyda’i fab, neu ei frawd, Gwriad. Nid yw’n hysbys sut "
        "y bu farw, ond nid anghofiodd y Cymry: rai blynyddoedd wedyn croesawyd trechu’r Saeson fel ‘dial Duw am ladd Rhodri’. "
        "Gadawodd chwe mab i barhau ei linach. Cymerodd Anarawd, yr hynaf, Fôn a’r rhannau cyfagos o Wynedd, a Chadell yn ôl "
        "pob tebyg gyfran fawr o’r De, lle bu ei ddisgynyddion yn teyrnasu am genedlaethau lawer.[[cite:f16c-lloyd1-rhodri]]",
        "## Asser o Fynyw",
        "Roedd gan yr esgob y mae ei farw yn agor cofnod Bannguolou berthynas enwog. Magwyd Asser, perthynas i’r Esgob Nobis, "
        "ym mynachlog fawr Dewi, a chododd yno o ysgolhaig i offeiriad ac yn y diwedd i’r swydd uchaf y gallai’r lle ei rhoi "
        "iddo. I Lloyd roedd ym mhob ffordd yn blentyn i gyfundrefn fynachaidd Cymru, a chyfrifai Lloyd yn glod i Dyddewi fod "
        "ysgolhaig fel Asser yno i’w gael pan oedd y Brenin Alfred yn ceisio adfywio dysg yn Wessex.[[cite:f16c-lloyd1-asser]]",
        "## Cyfrif y blynyddoedd",
        "Mae un peth arall yn gwneud blynyddoedd Bannguolou yn anodd eu pennu. Cafodd Lloyd reswm dros gredu bod Annales "
        "Cambriae, o tua 850 OC ymlaen, flwyddyn ar ei hôl hi o’i gymharu â’r gwir gyfrif. Cyfeiriodd at gwymp Efrog, a "
        "gofnodwyd dan 866 OC yn lle 867 OC, ac at farw’r brenin Gwyddelig Aed Finnliath, a gofnodwyd dan 878 OC, er bod "
        "cofnodion Iwerddon yn dangos iddo ddigwydd yn 879 OC. Dyna pam y mae Lloyd yn rhoi brwydr y Sul ym Môn yn 877 OC, "
        "flwyddyn ar ôl cofnod y cronicl.[[cite:f16c-lloyd1-rhodri]]",
        "Felly mae llinell fer Bannguolou yn eistedd mewn cyfnod prysur a pheryglus: brenin Gwynedd yn tynnu tiroedd Cymru "
        "ynghyd, Daniaid ar y môr, ysgolhaig o Dyddewi ar ei ffordd i enwogrwydd, a brwydr nad yw unrhyw gofnod yn enwi ei "
        "lle na’i gelyn. Rwyf wedi cofnodi’r hyn a ddywed y croniclau, a gadael y gweddill heb ei ddyfalu.[[cite:f16c-lloyd1-rhodri]]",
    ],
)


# ================================================================ towns/prestatyn
_c("f16c-lloyd2-prestatyn", ("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
   "Chapter XI, ‘The Norman Conquest: first stage’, pp. 366 and 387",
   _LLOYD2,
   ("In 1063 Rhuddlan on the Clwyd was a royal seat of Gruffudd ap Llywelyn, where his ships lay in the river mouth; he had "
    "cleared the country from there to Maelor of its English settlers, who no longer tilled the fields of Preston "
    "(Prestatyn), Merton (Mertyn), Whitford, Bruncot (Broncoed) and Hope; after the Norman advance, under the Earl of "
    "Chester and Robert of Rhuddlan, the plough was at work at Prestatyn, Halkin, Whitford, Bodfari and Caerwys, and a servile "
    "population paid dues to Norman superiors.",
    "Yn 1063 roedd Rhuddlan ar afon Clwyd yn llys brenhinol i Ruffudd ap Llywelyn, lle gorweddai ei longau yn aber yr afon; "
    "roedd wedi clirio’r wlad oddi yno hyd Faelor o’i gwladfawyr Seisnig, nad oeddent mwyach yn trin caeau Preston "
    "(Prestatyn), Merton (Mertyn), Chwitffordd, Bruncot (Broncoed) a’r Hob; wedi’r ymosodiad Normanaidd, dan Iarll Caer a "
    "Robert o Ruddlan, roedd yr aradr wrth ei gwaith ym Mhrestatyn, Helygain, Chwitffordd, Bodfari a Chaerwys, a phoblogaeth "
    "gaeth yn talu ei dyledion i arglwyddi Normanaidd."),
   _L2URL)
_c("f16c-lloyd2-owain1167", ("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
   "Chapter XIV, ‘Owain Gwynedd’, pp. 519–520 and notes",
   _LLOYD2,
   ("Owain set out to destroy the royal castles in Tegeingl built in 1157, which barred his way to the Dee; he took "
    "Basingwerk in 1166, and the king’s troops sent to rebuild it were scattered, so that no fortress was raised there "
    "again and the site was left to the Cistercian monks; in 1167 Rhys ap Gruffudd was called from the south to help Owain "
    "and Cadwaladr against Rhuddlan; the siege lasted three months while Henry was abroad; at the end of the year Owain won "
    "the castle and destroyed it with Prestatyn, gaining undisputed possession of Tegeingl, a victory that worthily closed "
    "his military career and carried the bounds of Gwynedd to the Dyfi and the Dee.",
    "Aeth Owain ati i ddinistrio’r cestyll brenhinol yn Nhegeingl a godwyd yn 1157, a oedd yn cau ei ffordd i afon Dyfrdwy; "
    "cipiodd Ddinas Basing yn 1166, a gwasgarwyd milwyr y brenin a anfonwyd i’w ailgodi, fel na chodwyd caer yno byth eto a "
    "gadael y safle i’r mynaich Sistersaidd; yn 1167 galwyd Rhys ap Gruffudd o’r de i helpu Owain a Chadwaladr yn erbyn "
    "Rhuddlan; parhaodd y gwarchae dri mis tra oedd Harri dramor; ar ddiwedd y flwyddyn enillodd Owain y castell a’i "
    "ddinistrio gyda Phrestatyn, gan ennill meddiant diamheuol o Degeingl, buddugoliaeth a gloes ei yrfa filwrol yn deilwng "
    "ac a estynnodd derfynau Gwynedd hyd Ddyfi a Dyfrdwy."),
   _L2URL)
_c("f16c-lloyd2-diserth", ("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
   "Chapters XIX–XX, ‘Between Two Tides’ and ‘Llywelyn ap Gruffydd’, pp. 699, 701–703, 722 and 732–733",
   _LLOYD2,
   ("In 1241 a new castle to take the place of Rhuddlan was built by the king’s orders on the rock of Maelan above the "
    "church of Diserth; in Dafydd ap Llywelyn’s war Diserth was almost cut off from its base at Chester, and its danger led "
    "Henry III to march to Degannwy in 1245; in 1257 the Welsh moved women, children and cattle into Snowdon, and Henry set "
    "out from Chester with a great host and ships of the Cinque Ports and raised the siege of Diserth; in 1263 Llywelyn, "
    "with Gruffudd ap Madog and with the goodwill of the barons, laid siege to Diserth about 1 July, took it by storm on 4 "
    "August and utterly destroyed it, closing its brief history of twenty-two years; the Brut calls it ‘Caer Faelan’.",
    "Yn 1241 codwyd castell newydd yn lle Rhuddlan ar orchymyn y brenin ar graig Maelan uwchben eglwys Diserth; yn rhyfel "
    "Dafydd ap Llywelyn bu Diserth bron â chael ei thorri i ffwrdd oddi wrth ei sylfaen yng Nghaer, ac arweiniodd y perygl "
    "iddi Harri III i orymdeithio i Ddegannwy yn 1245; yn 1257 symudodd y Cymry wragedd, plant a gwartheg i Eryri, a "
    "chychwynnodd Harri o Gaer gyda llu mawr a llongau’r Cinque Ports a chodi’r gwarchae ar Ddiserth; yn 1263 gwarchaeodd "
    "Llywelyn, gyda Gruffudd ap Madog a chydag ewyllys da’r barwniaid, ar Ddiserth tua 1 Gorffennaf, ei chipio drwy ruthr ar "
    "4 Awst a’i dinistrio’n llwyr, gan gau ei hanes byr o ddwy flynedd ar hugain; ‘Caer Faelan’ yw ei henw yn y Brut."),
   _L2URL)

ADD["town:town-prestatyn"] = dict(
    en=[
        "## Preston of the Ploughmen",
        "The dyke marked a border, and for centuries the fields of Prestatyn lay where the Cymry and the English met. By 1063 "
        "Rhuddlan on the Clwyd was a royal seat of Gruffudd ap Llywelyn, where his ships could lie safe in the mouth of the "
        "river. He had cleared the whole country from there to the vale of Maelor of its English settlers, and they no longer "
        "tilled the fields of Preston, which is Prestatyn, or of Mertyn, Whitford, Broncoed and Hope.[[cite:f16c-lloyd2-prestatyn]]",
        "After his fall the Normans came. Under the Earl of Chester and Robert of Rhuddlan, Lloyd writes, the plough was at "
        "work again at Prestatyn, Halkin, Whitford, Bodfari and Caerwys, and a population of bondmen paid its dues to Norman "
        "lords.[[cite:f16c-lloyd2-prestatyn]]",
        "## Three Months Before Rhuddlan",
        "Henry II built royal castles in Tegeingl in 1157, and they stood in the way of Owain Gwynedd’s lands reaching the "
        "Dee. Owain set out to destroy them. He took Basingwerk in 1166, and when the king’s men came that autumn to rebuild "
        "it a sudden Welsh attack scattered them; no fortress was ever raised there again, and the place was left to the "
        "monks of the abbey. In 1167 he turned to Rhuddlan, and because the forces of Gwynedd alone were thought hardly equal "
        "to the task, Rhys ap Gruffudd was called from the south to help Owain and Cadwaladr.[[cite:f16c-lloyd2-owain1167]]",
        "For three months the siege went on, and the garrison looked in vain for help, for Henry was abroad and deep in his "
        "troubles on the Continent. At the end of the year the defence broke down. Owain destroyed Rhuddlan and Prestatyn with "
        "it, and so won undisputed possession of Tegeingl. In Lloyd’s words it was a victory that worthily closed his life as "
        "a soldier, the crowning triumph of a long run of successes by him and by his father that had carried the bounds of "
        "Gwynedd to the Dyfi and the Dee.[[cite:f16c-lloyd2-owain1167]]",
        "## The Castle on the Rock of Maelan",
        "Under Henry III the English built again, this time on the hill above Prestatyn. In 1241, when royal power was firmly "
        "set in Wales, the king ordered a new castle to take the place of Rhuddlan, on the rock of Maelan above the church of "
        "Dyserth.[[cite:f16c-lloyd2-diserth]]",
        "It was never safe. In the war that Dafydd ap Llywelyn raised, the castle was almost cut off from its base at Chester, "
        "and the danger to it led the king to march on Degannwy in 1245. In 1257, as the men of Gwynedd moved their women, "
        "children and cattle into the safety of Snowdon, Henry had to come from Chester with a great host, helped by ships of "
        "the Cinque Ports, to raise the siege of Dyserth.[[cite:f16c-lloyd2-diserth]]",
        "The end came in 1263. With the goodwill of the barons who stood against the king, Llywelyn ap Gruffudd, Prince of "
        "Wales, aided by Gruffudd ap Madog, laid siege to Dyserth about 1 July. He took it by storm on 4 August and destroyed "
        "it utterly, closing its brief history of twenty-two years. The Brut calls it Caer Faelan.[[cite:f16c-lloyd2-diserth]]",
        "From Gruffudd ap Llywelyn’s ships at Rhuddlan to Owain Gwynedd’s siege and Llywelyn’s storming of Dyserth, the princes "
        "of Gwynedd fought again and again for this shore, and again and again they won it back for the "
        "Cymry.[[cite:f16c-lloyd2-prestatyn,f16c-lloyd2-owain1167,f16c-lloyd2-diserth]]",
    ],
    cy=[
        "## Preston yr arddwyr",
        "Ffin oedd y clawdd, ac am ganrifoedd gorweddai caeau Prestatyn lle cyfarfyddai’r Cymry a’r Saeson. Erbyn 1063 roedd "
        "Rhuddlan ar afon Clwyd yn llys brenhinol i Ruffudd ap Llywelyn, lle gallai ei longau orwedd yn ddiogel yn aber yr afon. "
        "Roedd wedi clirio’r holl wlad oddi yno hyd ddyffryn Maelor o’i gwladfawyr Seisnig, ac nid oeddent mwyach yn trin caeau "
        "Preston, sef Prestatyn, na Mertyn, Chwitffordd, Broncoed a’r Hob.[[cite:f16c-lloyd2-prestatyn]]",
        "Wedi ei gwymp daeth y Normaniaid. Dan Iarll Caer a Robert o Ruddlan, medd Lloyd, roedd yr aradr wrth ei gwaith eto ym "
        "Mhrestatyn, Helygain, Chwitffordd, Bodfari a Chaerwys, a phoblogaeth o daeogion yn talu ei dyledion i arglwyddi "
        "Normanaidd.[[cite:f16c-lloyd2-prestatyn]]",
        "## Tri mis o flaen Rhuddlan",
        "Cododd Harri II gestyll brenhinol yn Nhegeingl yn 1157, a safent yn ffordd tiroedd Owain Gwynedd rhag cyrraedd afon "
        "Dyfrdwy. Aeth Owain ati i’w dinistrio. Cipiodd Ddinas Basing yn 1166, a phan ddaeth gwŷr y brenin yr hydref hwnnw i’w "
        "ailgodi, gwasgarwyd hwy gan ymosodiad Cymreig sydyn; ni chodwyd caer yno byth eto, a gadawyd y lle i fynaich yr abaty. "
        "Yn 1167 trodd at Ruddlan, ac am y tybid nad oedd lluoedd Gwynedd ar eu pennau eu hunain yn ddigon i’r gwaith, galwyd "
        "Rhys ap Gruffudd o’r de i helpu Owain a Chadwaladr.[[cite:f16c-lloyd2-owain1167]]",
        "Am dri mis parhaodd y gwarchae, a disgwyliodd y garsiwn yn ofer am help, oherwydd roedd Harri dramor ac yn ddwfn yn ei "
        "helyntion ar y Cyfandir. Ar ddiwedd y flwyddyn torrodd yr amddiffyn. Dinistriodd Owain Ruddlan a Phrestatyn gydag "
        "ef, a thrwy hynny ennill meddiant diamheuol o Degeingl. Yng ngeiriau Lloyd roedd yn fuddugoliaeth a gloes ei fywyd fel "
        "milwr yn deilwng, coron cyfres hir o lwyddiannau ganddo ef a’i dad a oedd wedi estyn terfynau Gwynedd hyd Ddyfi a "
        "Dyfrdwy.[[cite:f16c-lloyd2-owain1167]]",
        "## Y castell ar graig Maelan",
        "Dan Harri III adeiladodd y Saeson eto, y tro hwn ar y bryn uwchben Prestatyn. Yn 1241, pan oedd grym y brenin wedi’i "
        "sefydlu’n gadarn yng Nghymru, gorchmynnodd y brenin godi castell newydd yn lle Rhuddlan, ar graig Maelan uwchben "
        "eglwys Dyserth.[[cite:f16c-lloyd2-diserth]]",
        "Ni fu byth yn ddiogel. Yn y rhyfel a gododd Dafydd ap Llywelyn, bu’r castell bron â chael ei dorri i ffwrdd oddi wrth "
        "ei sylfaen yng Nghaer, ac arweiniodd y perygl iddo’r brenin i orymdeithio ar Ddegannwy yn 1245. Yn 1257, wrth i wŷr "
        "Gwynedd symud eu gwragedd, eu plant a’u gwartheg i ddiogelwch Eryri, bu’n rhaid i Harri ddod o Gaer gyda llu mawr, a "
        "llongau’r Cinque Ports yn ei helpu, i godi’r gwarchae ar Ddyserth.[[cite:f16c-lloyd2-diserth]]",
        "Daeth y diwedd yn 1263. Gydag ewyllys da’r barwniaid a safai yn erbyn y brenin, gwarchaeodd Llywelyn ap Gruffudd, "
        "Tywysog Cymru, gyda chymorth Gruffudd ap Madog, ar Ddyserth tua 1 Gorffennaf. Cipiodd hi drwy ruthr ar 4 Awst a’i "
        "dinistrio’n llwyr, gan gau ei hanes byr o ddwy flynedd ar hugain. Caer Faelan yw ei henw yn y "
        "Brut.[[cite:f16c-lloyd2-diserth]]",
        "O longau Gruffudd ap Llywelyn yn Rhuddlan i warchae Owain Gwynedd a rhuthr Llywelyn ar Ddyserth, ymladdodd tywysogion "
        "Gwynedd dro ar ôl tro am y glan hon, a thro ar ôl tro enillasant hi’n ôl i’r "
        "Cymry.[[cite:f16c-lloyd2-prestatyn,f16c-lloyd2-owain1167,f16c-lloyd2-diserth]]",
    ],
)


# ================================================================ towns/barmouth
_c("f16c-btc-lifeboat", ("Barmouth Town Council", "Cyngor Tref y Bermo"), "Lifeboat History: Timeline",
   ("Barmouth Town Council, history collated by Mrs Norma Stockford", "Cyngor Tref y Bermo, hanes a gasglwyd gan Mrs Norma Stockford"),
   ("1828 station established, stone boathouse 30 ft by 9 ft for £95, a 26 ft Palmer six-oared boat of 18 cwt costing £56, "
    "serving until the early 1850s; 1852 a new 27 ft elm self-righter by Forrestt of Limehouse to Peake’s design, eight "
    "oars, drainage tubes, £135 mostly raised locally, carried free from London to Caernarfon in October 1853; 1854 the "
    "Stornaway of Boston stranded near Aber Dysynni after wrecking on Sarn y Bwch, five men drowned including coxswain John "
    "Jones, 22, with the quoted tribute, and over £28 raised; 1859 lengthened and new boathouse; 1867 the Ellen by Woolfe of "
    "Shadwell, 34 ft, ten oars, gift of an anonymous lady, launched 25 times, 29 lives saved; Humphrey Jones coxswain "
    "1866–1892, his illuminated address, binoculars and purse of £26; 1885 Jones-Gibb and slipway; 1928 centenary vellum; "
    "1939 first motor lifeboat Laurence Ardern Stockport, named by Lady Harlech; 1957 William Morris’s Maud Smith Award; 1968 "
    "John Stockford’s wedding-day launch; 1971 the first Silver Medals ever to an inshore lifeboat crew, to Stockford, Colin "
    "Pugh and Dr Robert Airdrie Haworth; 1978 150th vellum and visit of the Duke of Kent; 1979 Bronze Medal to Coxswain Evan "
    "Jones; station honours: 8 vellums, 1 bronze and 4 silver medals.",
    "1828 sefydlu’r orsaf, cwt cerrig 30 tr wrth 9 tr am £95, cwch Palmer 26 tr chwe rhwyf o 18 cant a gostiodd £56, a fu’n "
    "gwasanaethu hyd ddechrau’r 1850au; 1852 cwch hunan-unioni newydd 27 tr o lwyfen gan Forrestt o Limehouse i gynllun "
    "Peake, wyth rhwyf, tiwbiau draenio, £135 a godwyd yn lleol gan mwyaf, a gludwyd am ddim o Lundain i Gaernarfon ym mis "
    "Hydref 1853; 1854 aeth y Stornaway o Boston yn sownd ger Aber Dysynni wedi taro Sarn y Bwch, boddodd pump gan gynnwys y "
    "llywiwr John Jones, 22 oed, gyda’r deyrnged a ddyfynnir, a chodwyd dros £28; 1859 ei estyn a chwt newydd; 1867 yr Ellen "
    "gan Woolfe o Shadwell, 34 tr, deg rhwyf, rhodd gan wraig ddienw, a lansiwyd 25 gwaith gan achub 29 o fywydau; Humphrey "
    "Jones yn llywiwr 1866–1892, ei anerchiad goliwiedig, ysbienddrych a phwrs o £26; 1885 Jones-Gibb a llithrfa; 1928 "
    "memrwn canmlwyddiant; 1939 y bad modur cyntaf, Laurence Ardern Stockport, a enwyd gan Arglwyddes Harlech; 1957 Gwobr "
    "Maud Smith i William Morris; 1968 lansio ar ddiwrnod priodas John Stockford; 1971 y Medalau Arian cyntaf erioed i griw "
    "bad glannau, i Stockford, Colin Pugh a’r Dr Robert Airdrie Haworth; 1978 memrwn 150 mlynedd ac ymweliad Dug Caint; 1979 "
    "Medal Efydd i’r Llywiwr Evan Jones; anrhydeddau’r orsaf: 8 memrwn, 1 fedal efydd a 4 medal arian."),
   "https://www.barmouthtowncouncil.gov.uk/lifeboattimeline")

ADD["town:town-barmouth"] = dict(
    en=[
        "## The Lifeboat of 1828",
        "Ships that passed the bridge still had to face the bar of the Mawddach and the reefs of the bay, and for nearly two "
        "hundred years Abermaw has kept a lifeboat to help them. A station was set up in 1828, with a stone boathouse 30 feet "
        "long and 9 feet wide that cost £95. The first boat was a 26-foot Palmer, not self-righting, pulled by six oars; it "
        "weighed 18 hundredweight, cost £56 and served until the early 1850s.[[cite:f16c-btc-lifeboat]]",
        "In 1852 a committee of the town’s people raised the money for a new boat. Forrestt of Limehouse built it to a design "
        "by Mr Peake: a self-righter 27 feet long, clinker-built of elm, rowing eight oars, with six-inch tubes to drain away "
        "any water she shipped. She cost £135, most of it given locally, and in October 1853 the railway companies carried her "
        "free of charge from London to Caernarfon. In 1867 came the Ellen, built by Woolfe of Shadwell, 34 feet long and rowing "
        "ten oars, the gift of a lady who asked to stay unnamed; she was launched twenty-five times and saved twenty-nine "
        "lives.[[cite:f16c-btc-lifeboat]]",
        "## The Coxswains",
        "The town remembers the men who took the boats out. In 1854 the Stornaway of Boston, wrecked on Sarn y Bwch, stranded "
        "near Aber Dysynni. Her crew were all saved, but five men drowned when their boat overturned in the breakers as they "
        "brought ashore her rigging. One of them was John Jones, twenty-two years old, appointed the year before as captain of "
        "the new lifeboat. He was, it was written, ‘so deservedly and so highly respected’, and ‘never was a vessel seen in "
        "distress off the coast but he was among the foremost to render assistance’. A fund of over £28 was raised for the "
        "families of the drowned men.[[cite:f16c-btc-lifeboat]]",
        "Humphrey Jones was coxswain for twenty-six years, from 1866 to 1892, and when he retired the Institution gave him an "
        "illuminated address, a pair of binoculars and a purse of £26; the binoculars are still on show in the town. In 1885 "
        "a 37-foot self-righter, the Jones-Gibb, came to the station, with a new slipway to make launching "
        "easier.[[cite:f16c-btc-lifeboat]]",
        "## Medals on the Mawddach",
        "The courage went on into the age of engines. The station won its centenary vellum in 1928, and in 1939 its first motor "
        "lifeboat, the Laurence Ardern Stockport, was named by Lady Harlech. In 1957 William Morris received the Maud Smith "
        "Award for the bravest act of lifesaving by a lifeboatman that year, and in 1978 the Duke of Kent came to mark a "
        "hundred and fifty years of the station.[[cite:f16c-btc-lifeboat]]",
        "On 22 June 1968, John Stockford’s wedding day, the maroons went up. He left his reception with the coxswain, the "
        "mechanic and other crewmen among the guests, and went out in his morning suit under his oilskins to tow in a fishing "
        "boat with five men aboard. In 1971 he, Colin Pugh and Dr Robert Airdrie Haworth won Silver Medals for rescuing a woman "
        "who had fallen over a cliff, the first Silver Medals in the history of the Institution given to the crew of an inshore "
        "lifeboat. In 1979 Coxswain Evan Jones won a Bronze Medal for saving two men from a liferaft.[[cite:f16c-btc-lifeboat]]",
        "In all, the station has won four Silver Medals, a Bronze Medal and eight thanks of the Institution on vellum. From the "
        "merchants who sailed from its quay to the crews who still put out from its harbour, Abermaw has always lived by the "
        "sea.[[cite:f16c-btc-lifeboat]]",
    ],
    cy=[
        "## Bad achub 1828",
        "Roedd yn rhaid i longau a âi heibio’r bont wynebu bar y Fawddach a riffiau’r bae o hyd, ac ers bron i ddau gan mlynedd "
        "mae Abermaw wedi cadw bad achub i’w helpu. Sefydlwyd gorsaf yn 1828, gyda chwt cerrig 30 troedfedd o hyd a 9 "
        "troedfedd o led a gostiodd £95. Y cwch cyntaf oedd Palmer 26 troedfedd, nad oedd yn hunan-unioni, a chwe rhwyf i’w "
        "yrru; pwysai 18 cant, costiodd £56 a bu’n gwasanaethu hyd ddechrau’r 1850au.[[cite:f16c-btc-lifeboat]]",
        "Yn 1852 cododd pwyllgor o bobl y dref yr arian am gwch newydd. Fe’i hadeiladwyd gan Forrestt o Limehouse i gynllun Mr "
        "Peake: cwch hunan-unioni 27 troedfedd o hyd, o lwyfen â’r estyll yn gorgyffwrdd, wyth rhwyf, a thiwbiau chwe modfedd i "
        "ddraenio unrhyw ddŵr a gymerai. Costiodd £135, y rhan fwyaf wedi’i roi’n lleol, ac ym mis Hydref 1853 cludodd y cwmnïau "
        "rheilffordd hi am ddim o Lundain i Gaernarfon. Yn 1867 daeth yr Ellen, a adeiladwyd gan Woolfe o Shadwell, 34 "
        "troedfedd o hyd a deg rhwyf, rhodd gan wraig a ofynnodd am aros yn ddienw; lansiwyd hi bum gwaith ar hugain ac achubodd "
        "naw bywyd ar hugain.[[cite:f16c-btc-lifeboat]]",
        "## Y llywwyr",
        "Mae’r dref yn cofio’r dynion a aeth â’r badau allan. Yn 1854 aeth y Stornaway o Boston, a ddrylliwyd ar Sarn y Bwch, "
        "yn sownd ger Aber Dysynni. Achubwyd ei chriw i gyd, ond boddodd pum dyn pan droes eu cwch drosodd yn y tonnau wrth "
        "iddynt ddod â’i rigin i’r lan. Un ohonynt oedd John Jones, dwy ar hugain oed, a benodwyd y flwyddyn cynt yn gapten ar y "
        "bad achub newydd. Roedd, meddid, ‘so deservedly and so highly respected’, a ‘never was a vessel seen in distress off "
        "the coast but he was among the foremost to render assistance’. Codwyd cronfa o dros £28 i deuluoedd y dynion a "
        "foddwyd.[[cite:f16c-btc-lifeboat]]",
        "Bu Humphrey Jones yn llywiwr am chwe blynedd ar hugain, o 1866 hyd 1892, a phan ymddeolodd rhoddodd y Sefydliad iddo "
        "anerchiad goliwiedig, ysbienddrych a phwrs o £26; mae’r ysbienddrych yn dal i’w weld yn y dref. Yn 1885 daeth cwch "
        "hunan-unioni 37 troedfedd, y Jones-Gibb, i’r orsaf, gyda llithrfa newydd i hwyluso’r lansio.[[cite:f16c-btc-lifeboat]]",
        "## Medalau ar y Fawddach",
        "Parhaodd y dewrder i oes y peiriannau. Enillodd yr orsaf ei memrwn canmlwyddiant yn 1928, ac yn 1939 enwyd ei bad modur "
        "cyntaf, y Laurence Ardern Stockport, gan Arglwyddes Harlech. Yn 1957 cafodd William Morris Wobr Maud Smith am weithred "
        "ddewraf y flwyddyn gan aelod o griw bad achub, ac yn 1978 daeth Dug Caint i nodi cant a hanner o flynyddoedd yr "
        "orsaf.[[cite:f16c-btc-lifeboat]]",
        "Ar 22 Mehefin 1968, diwrnod priodas John Stockford, taniwyd y rhybudd. Gadawodd ei wledd gyda’r llywiwr, y peiriannydd "
        "ac aelodau eraill o’r criw a oedd ymhlith y gwesteion, ac aeth allan yn ei siwt briodas dan ei ddillad olew i dynnu "
        "cwch pysgota â phump o ddynion arno i’r harbwr. Yn 1971 enillodd ef, Colin Pugh a’r Dr Robert Airdrie Haworth Fedalau "
        "Arian am achub gwraig a oedd wedi syrthio dros glogwyn, y Medalau Arian cyntaf yn hanes y Sefydliad i griw bad "
        "glannau. Yn 1979 enillodd y Llywiwr Evan Jones Fedal Efydd am achub dau ddyn o rafft achub.[[cite:f16c-btc-lifeboat]]",
        "At ei gilydd, mae’r orsaf wedi ennill pedair Medal Arian, Medal Efydd ac wyth diolch y Sefydliad ar femrwn. O’r "
        "masnachwyr a hwyliai o’i chei i’r criwiau sy’n dal i fentro allan o’i harbwr, ar y môr y bu Abermaw fyw erioed.[[cite:f16c-btc-lifeboat]]",
    ],
)


# ================================================================ people/ioan-gruffudd
_c("f16c-ou-oscars", ("OpenLearn", "OpenLearn"), "Contemporary Wales, section 9.1.1: Wales at the Oscars",
   ("The Open University, OpenLearn", "Y Brifysgol Agored, OpenLearn"),
   ("Two Welsh-language films were nominated for the Academy Award for Best Foreign Language Film in the 1990s, Hedd Wyn "
    "(dir. Paul Turner) and Solomon and Gaenor (dir. Paul Morrison); the nominations were a significant moment for the "
    "representation of Wales internationally, showing the language not only alive but thriving in contemporary art; Hedd "
    "Wyn follows the poet Elis Evans (Huw Garmon), conscripted in the First World War; Solomon and Gaenor was made "
    "back-to-back in versions mainly in English and mainly in Welsh, both with Yiddish, set during anti-Semitic "
    "disturbances in the South Wales Valleys, and resonates with a bilingual Wales and a UK of many languages.",
    "Enwebwyd dwy ffilm Gymraeg ar gyfer Gwobr yr Academi am y Ffilm Orau mewn Iaith Dramor yn y 1990au, Hedd Wyn (cyf. "
    "Paul Turner) a Solomon a Gaenor (cyf. Paul Morrison); roedd yr enwebiadau yn foment arwyddocaol i bortread Cymru yn "
    "rhyngwladol, gan ddangos yr iaith nid yn unig yn fyw ond yn ffynnu yng nghelfyddyd heddiw; mae Hedd Wyn yn dilyn y "
    "bardd Elis Evans (Huw Garmon), a orfodwyd i’r fyddin yn y Rhyfel Byd Cyntaf; gwnaed Solomon a Gaenor gefn wrth gefn "
    "mewn fersiwn Saesneg yn bennaf ac un Gymraeg yn bennaf, y ddwy ag Iddew-Almaeneg, wedi’i gosod adeg terfysgoedd "
    "gwrth-Iddewig yng Nghymoedd y De, ac mae’n atseinio â Chymru ddwyieithog a DU o lawer iaith."),
   "https://www.open.edu/openlearn/society-politics-law/sociology/contemporary-wales/content-section-9.1.1")
_c("f16c-herald-ioan", ("The Herald", "The Herald"), "Ioan Gruffudd: From Llwydcoed to Hollywood (15 July 2021)",
   ("The Herald (herald.wales)", "The Herald (herald.wales)"),
   ("At RADA from 1992, in his final year (1995) he played George Tesman in Hedda Gabler; John Gray in Wilde (1997); "
    "Hornblower (1998–2003), a Meridian production shown on ITV1 and A&E, with his words on the part; Lt John Feeley in "
    "BBC One’s Warriors (1999); Philip Bosinney in ITV’s The Forsyte Saga (2002); 102 Dalmatians (2000), Black Hawk Down "
    "(2001); William Wilberforce in Amazing Grace (2007) to critical acclaim; Mister Fantastic in Fantastic Four (2005) "
    "and Rise of the Silver Surfer (2007); the voice of Mister Miracle in Justice League Unlimited; Fireflies in the Garden "
    "and The Secret of Moonacre (2008); Sanctum (2011); a presenter at the UK leg of Live Earth, Wembley, 7 July 2007; Dr "
    "Andrew Earlham in ITV’s Liar from 11 September 2017.",
    "Yn RADA o 1992, yn ei flwyddyn olaf (1995) chwaraeodd George Tesman yn Hedda Gabler; John Gray yn Wilde (1997); "
    "Hornblower (1998–2003), cynhyrchiad Meridian a ddangoswyd ar ITV1 ac A&E, a’i eiriau am y rhan; yr Is-gapten John "
    "Feeley yn Warriors ar BBC One (1999); Philip Bosinney yn The Forsyte Saga ar ITV (2002); 102 Dalmatians (2000), Black "
    "Hawk Down (2001); William Wilberforce yn Amazing Grace (2007) gyda chanmoliaeth y beirniaid; Mister Fantastic yn "
    "Fantastic Four (2005) a Rise of the Silver Surfer (2007); llais Mister Miracle yn Justice League Unlimited; Fireflies in "
    "the Garden a The Secret of Moonacre (2008); Sanctum (2011); un o gyflwynwyr rhan Prydain o Live Earth, Wembley, 7 "
    "Gorffennaf 2007; y Dr Andrew Earlham yn Liar ar ITV o 11 Medi 2017."),
   "https://herald.wales/?p=72607")

ADD["person:ioan-gruffudd"] = dict(
    en=[
        "## Solomon a Gaenor at the Oscars",
        "Of all his films in Cymraeg, one carried the language to the Academy Awards. Solomon a Gaenor, written and directed by "
        "Paul Morrison, was one of two films in Cymraeg nominated in the 1990s for the Oscar for Best Foreign Language Film; "
        "the other was Hedd Wyn, directed by Paul Turner, the story of the poet Elis Evans, played by Huw Garmon, called up "
        "to fight in the First World War. The Open University calls the two nominations a significant moment for the way Wales "
        "was seen across the world, for they showed the language not only alive but thriving in the art of today.[[cite:f16c-ou-oscars]]",
        "Solomon a Gaenor was made twice over, back to back, one version mainly in English and one mainly in Cymraeg, and "
        "both have scenes in Yiddish. It is set in the valleys of the south at a time of disturbances against the Jewish people "
        "there, and the Open University finds in it a mirror of a bilingual Wales in a Britain of many peoples and "
        "languages.[[cite:f16c-ou-oscars]]",
        "## From Wilde to the Forsyte Saga",
        "Between Pobol y Cwm and Hollywood he built a long list of parts. At RADA, in his final year, his part in Hedda Gabler "
        "was George Tesman, Hedda’s husband. In 1997 he played John Gray, the lover of Oscar Wilde, in Wilde. On BBC One he "
        "was Lieutenant John Feeley in Warriors in 1999, and on ITV he was the architect Philip Bosinney in The Forsyte Saga in "
        "2002. On the big screen he was in 102 Dalmatians in 2000 and Black Hawk Down in 2001, and in 2008 he appeared in "
        "Fireflies in the Garden and The Secret of Moonacre.[[cite:f16c-herald-ioan]]",
        "## Hornblower",
        "Hornblower, made by Meridian from the novels of C. S. Forester and shown on ITV1 and A&E from 1998 to 2003, was the "
        "part that made his name, and he has always remembered it. ‘It was quite something for an unknown actor to get the lead,’ he "
        "said. ‘So I will always be grateful to Hornblower.’ He hoped to play Horatio through every stage of his life, from "
        "his first days as a midshipman all the way to admiral.[[cite:f16c-herald-ioan]]",
        "## Wilberforce, Marvel and Live Earth",
        "His William Wilberforce, the great campaigner against the slave trade, in Amazing Grace in 2007 won him the praise of "
        "the critics. He has played heroes of both Marvel and DC: Mister Fantastic in Fantastic Four in 2005 and in Rise of "
        "the Silver Surfer in 2007, and the voice of Mister Miracle in Justice League Unlimited. In 2001 he starred with Claudia Schiffer in the music video of Westlife’s “Uptown Girl”, and in 2008 he appeared both in Fireflies in the Garden, with Julia Roberts and Ryan Reynolds, and in The Secret of Moonacre. In 2011 he played the backer "
        "of a cave dive in Sanctum, and on 7 July 2007 he was one of the presenters of the British part of Live Earth at "
        "Wembley Stadium.[[cite:f16c-herald-ioan]]",
        "On 11 September 2017 he first appeared as Dr Andrew Earlham, a respected surgeon and a widowed father, in Liar on "
        "ITV. From the eisteddfod stage at home to the films of Hollywood, the boy from Llwydcoed has carried his country’s "
        "love of song and performance with him, the very gift that he says gave him his confidence as an "
        "actor.[[cite:f16c-herald-ioan]]",
    ],
    cy=[
        "## Solomon a Gaenor yn yr Oscars",
        "O’i holl ffilmiau Cymraeg, un a gariodd yr iaith i Wobrau’r Academi. Roedd Solomon a Gaenor, a ysgrifennwyd ac a "
        "gyfarwyddwyd gan Paul Morrison, yn un o ddwy ffilm Gymraeg a enwebwyd yn y 1990au am yr Oscar am y Ffilm Orau mewn "
        "Iaith Dramor; y llall oedd Hedd Wyn, dan gyfarwyddyd Paul Turner, stori’r bardd Elis Evans, a chwaraewyd gan Huw "
        "Garmon, a alwyd i ymladd yn y Rhyfel Byd Cyntaf. Mae’r Brifysgol Agored yn galw’r ddau enwebiad yn foment arwyddocaol "
        "i’r ffordd y gwelid Cymru ar draws y byd, oherwydd iddynt ddangos yr iaith nid yn unig yn fyw ond yn ffynnu yng "
        "nghelfyddyd heddiw.[[cite:f16c-ou-oscars]]",
        "Gwnaed Solomon a Gaenor ddwywaith, gefn wrth gefn, un fersiwn yn Saesneg yn bennaf ac un yn Gymraeg yn bennaf, ac mae "
        "golygfeydd yn Iddew-Almaeneg yn y ddwy. Mae wedi’i gosod yng nghymoedd y de adeg terfysgoedd yn erbyn yr Iddewon yno, "
        "ac mae’r Brifysgol Agored yn gweld ynddi ddrych o Gymru ddwyieithog mewn Prydain o lawer o bobloedd ac "
        "ieithoedd.[[cite:f16c-ou-oscars]]",
        "## O Wilde i’r Forsyte Saga",
        "Rhwng Pobol y Cwm a Hollywood adeiladodd restr hir o rannau. Yn RADA, yn ei flwyddyn olaf, George Tesman, gŵr Hedda, "
        "oedd ei ran yn Hedda Gabler. Yn 1997 chwaraeodd John Gray, cariad Oscar Wilde, yn Wilde. Ar BBC One ef oedd yr "
        "Is-gapten John Feeley yn Warriors yn 1999, ac ar ITV ef oedd y pensaer Philip Bosinney yn The Forsyte Saga yn 2002. Ar "
        "y sgrin fawr bu yn 102 Dalmatians yn 2000 a Black Hawk Down yn 2001, ac yn 2008 ymddangosodd yn Fireflies in the Garden "
        "a The Secret of Moonacre.[[cite:f16c-herald-ioan]]",
        "## Hornblower",
        "Hornblower, a wnaed gan Meridian o nofelau C. S. Forester ac a ddangoswyd ar ITV1 ac A&E o 1998 hyd 2003, oedd y rhan "
        "a wnaeth ei enw, ac nid anghofiodd hynny byth. ‘It was quite something for an unknown actor to get the lead,’ meddai. "
        "‘So I will always be grateful to Hornblower.’ Gobeithiai chwarae Horatio drwy bob cam o’i fywyd, o’i ddyddiau cyntaf "
        "yn llongwr ifanc yr holl ffordd i fod yn llyngesydd.[[cite:f16c-herald-ioan]]",
        "## Wilberforce, Marvel a Live Earth",
        "Enillodd ei William Wilberforce, yr ymgyrchydd mawr yn erbyn y fasnach gaethweision, yn Amazing Grace yn 2007 "
        "ganmoliaeth y beirniaid iddo. Mae wedi chwarae arwyr Marvel a DC: Mister Fantastic yn Fantastic Four yn 2005 ac yn "
        "Rise of the Silver Surfer yn 2007, a llais Mister Miracle yn Justice League Unlimited. Yn 2001 bu’n serennu gyda Claudia Schiffer yn fideo cerddoriaeth “Uptown Girl” Westlife, ac yn 2008 ymddangosodd yn Fireflies in the Garden, gyda Julia Roberts a Ryan Reynolds, ac yn The Secret of Moonacre. Yn 2011 chwaraeodd noddwr "
        "plymio i ogof yn Sanctum, ac ar 7 Gorffennaf 2007 roedd yn un o gyflwynwyr rhan Prydain o Live Earth yn Stadiwm "
        "Wembley.[[cite:f16c-herald-ioan]]",
        "Ar 11 Medi 2017 ymddangosodd gyntaf fel y Dr Andrew Earlham, llawfeddyg uchel ei barch a thad gweddw, yn Liar ar ITV. "
        "O lwyfan yr eisteddfod gartref i ffilmiau Hollywood, mae’r bachgen o Lwydcoed wedi cario cariad ei wlad at gân a "
        "pherfformio gydag ef, yr union ddawn a roddodd iddo, meddai, ei hyder fel actor.[[cite:f16c-herald-ioan]]",
    ],
)


# ================================================================ people/julien-macdonald
_c("f16c-newsmakers-macdonald", ("Newsmakers", "Newsmakers"), "Macdonald, Julien (Newsmakers 2005 Cumulation)",
   ("Carol Brennan, Newsmakers, Gale, 2005 (Encyclopedia.com)", "Carol Brennan, Newsmakers, Gale, 2005 (Encyclopedia.com)"),
   ("From his mother, a former swimsuit model, he inherited a love of sequins; Boy George an early inspiration; asked for a "
    "sewing machine at sixteen; took ballet and acting classes and was accepted at RADA but chose a textiles degree at "
    "Brighton; interned with Koji Tatsuno in Paris and designed fabrics for a 1993 Tatsuno collection; launched Brother "
    "Julien’s Ghetto Couture in 1994; noticed by Karl Lagerfeld in a student competition, mentored by him and made head "
    "knitwear designer at Chanel, where his sweaters won rave reviews and sold well; launched his own label in 1997 and "
    "designed the Spice Girls’ first world tour outfits; dresses worn by Elizabeth Hurley, Nicole Kidman and Madonna; "
    "partnership with Gruppo Lineapiu in autumn 2000; spotted by an LVMH executive; ‘It was all very James Bond’; named in "
    "March 2001 women’s artistic director of Givenchy Haute Couture, after Galliano and McQueen; Hubert de Givenchy retired "
    "in 1995, Audrey Hepburn his muse; asked to make it ‘sexy and fun’; his first ready-to-wear collection sold well; a Barbie "
    "for Mattel; returned to his own label in 2004; ‘I’m not bruised by the experience, and I am glad I did it.’",
    "Gan ei fam, cyn-fodel dillad nofio, etifeddodd gariad at secwinau; Boy George yn ysbrydoliaeth gynnar; gofynnodd am "
    "beiriant gwnïo yn un ar bymtheg; aeth i ddosbarthiadau bale ac actio a chael ei dderbyn i RADA ond dewisodd radd "
    "tecstilau yn Brighton; bu’n intern gyda Koji Tatsuno ym Mharis a chynllunio ffabrigau i gasgliad Tatsuno 1993; lansiodd "
    "Brother Julien’s Ghetto Couture yn 1994; sylwodd Karl Lagerfeld arno mewn cystadleuaeth myfyrwyr, a’i fentora a’i wneud "
    "yn brif gynllunydd gwau Chanel, lle cafodd ei siwmperi ganmoliaeth fawr a gwerthu’n dda; lansiodd ei label ei hun yn "
    "1997 a chynllunio gwisgoedd taith fyd gyntaf y Spice Girls; gwisgwyd ei ffrogiau gan Elizabeth Hurley, Nicole Kidman a "
    "Madonna; partneriaeth â Gruppo Lineapiu yn hydref 2000; sylwodd un o swyddogion LVMH arno; ‘It was all very James "
    "Bond’; ym mis Mawrth 2001 fe’i henwyd yn gyfarwyddwr artistig merched Givenchy Haute Couture, ar ôl Galliano a McQueen; "
    "ymddeolodd Hubert de Givenchy yn 1995, ac Audrey Hepburn oedd ei awen; gofynnwyd iddo wneud y tŷ yn ‘sexy and fun’; "
    "gwerthodd ei gasgliad parod-i’w-wisgo cyntaf yn dda; Barbie i Mattel; dychwelodd at ei label ei hun yn 2004; ‘I’m not "
    "bruised by the experience, and I am glad I did it.’"),  # feelings-ok (quotation)
   "https://www.encyclopedia.com/books/culture-magazines/macdonald-julien")
_c("f16c-hello-macdonald", ("HELLO!", "HELLO!"), "Julien Macdonald – Biography",
   ("HELLO! magazine profiles", "Proffiliau cylchgrawn HELLO!"),
   ("Raised in a family with a talent for knitting, where even his father Glyn was good with the needles; at 13 he made "
    "cardigans for his family; joined Sky One’s Project Catwalk in 2006 as a fashion expert, was a judge on Britain’s Next "
    "Top Model in 2010, and danced on Strictly Come Dancing in 2013.",
    "Fe’i magwyd mewn teulu â dawn gwau, lle roedd hyd yn oed ei dad Glyn yn dda â’r gweill; yn 13 oed gwnâi gardiganau i’w "
    "deulu; ymunodd â Project Catwalk ar Sky One yn 2006 fel arbenigwr ffasiwn, roedd yn feirniad ar Britain’s Next Top "
    "Model yn 2010, a dawnsiodd ar Strictly Come Dancing yn 2013."),
   "https://www.hellomagazine.com/profiles/julienmacdonald")

ADD["person:julien-macdonald"] = dict(
    en=[
        "## Sequins and a Sewing Machine",
        "Julien’s eye for glamour began at home in Merthyr. He grew up in a family with a talent for knitting, where even his "
        "father, Glyn, was good with the needles, and at thirteen he was making cardigans for the family.[[cite:f16c-hello-macdonald]] "
        "From his mother, a former swimsuit model who made an art of dressing up for an evening out, he took his love of "
        "sequins and sparkle. In his teens in the mid-1980s pop culture shaped him too; he named Boy George as an early "
        "inspiration, and found that making his own clothes was the best way to express himself. For his sixteenth birthday "
        "he asked for a sewing machine. He took ballet and acting classes and won a place at the Royal Academy of Dramatic "
        "Art, but chose instead to study textiles at Brighton.[[cite:f16c-newsmakers-macdonald]]",
        "While he studied, he went to Paris as an intern with the designer Koji Tatsuno and designed the fabrics for one of "
        "Tatsuno’s collections of 1993. In 1994 he launched a first line of his own, Brother Julien’s Ghetto Couture. Back at "
        "college in London he entered a student design competition, and his work caught the eye of Karl Lagerfeld, who became "
        "his mentor. The daring sweaters he designed for Chanel in the mid-1990s won rave reviews and sold extremely "
        "well.[[cite:f16c-newsmakers-macdonald]]",
        "## The Spice Girls and the Red Carpet",
        "In 1997 he left Chanel to launch the Julien Macdonald label. His first great coup came when the Spice Girls, at the "
        "height of their fame, asked him to design the outfits for their first world tour. Stars chose his dresses for the red "
        "carpet, among them Elizabeth Hurley, Nicole Kidman and Madonna, and a ticket to one of his London shows, with their "
        "bold themes and pop stars in the front row, became one of the most sought-after in fashion.[[cite:f16c-newsmakers-macdonald]]",
        "In the autumn of 2000 he went into partnership with Gruppo Lineapiu, an Italian maker of yarn and clothing, and it was "
        "in an Italian showroom that an executive of the luxury group LVMH came upon his work. He was quietly brought to Paris "
        "for interviews, not even knowing which job he was being considered for. ‘It was all very James Bond,’ he "
        "remembered.[[cite:f16c-newsmakers-macdonald]]",
        "## The House of Givenchy",
        "In March 2001 he was named women’s artistic director of the House of Givenchy Haute Couture. The house had a proud "
        "history. Hubert de Givenchy had retired in 1995, and the elegant designs he had made with his friend and muse, the "
        "film star Audrey Hepburn, had long been its trademark. John Galliano and then Alexander McQueen had led it before "
        "Julien, and he was barely thirty when he took the post, with a mission to make the house ‘sexy and fun’.[[cite:f16c-newsmakers-macdonald]]",
        "His first ready-to-wear collection for Givenchy did well and sold well, and all the while he went on producing his "
        "own line in London, to which he returned full-time when his years in Paris ended in 2004. He also made a "
        "limited-edition Barbie for Mattel. Looking back, he had no regrets. ‘I’m not bruised by the experience, and I am glad "  # feelings-ok (quotation)
        "I did it,’ he said.[[cite:f16c-newsmakers-macdonald]]",
        "## On Television",
        "Television brought his eye for fashion into homes across Britain. He joined Sky One’s Project Catwalk as a fashion "
        "expert in 2006 and was a judge on Britain’s Next Top Model in 2010, before he took to the dance floor himself on "
        "Strictly Come Dancing in 2013.[[cite:f16c-hello-macdonald]] The boy who knitted cardigans in Merthyr had led one of "
        "the great houses of Paris, and came home to build his own.[[cite:f16c-newsmakers-macdonald]]",
    ],
    cy=[
        "## Secwinau a pheiriant gwnïo",
        "Dechreuodd llygad Julien am hudoliaeth gartref ym Merthyr. Fe’i magwyd mewn teulu â dawn gwau, lle roedd hyd yn oed "
        "ei dad, Glyn, yn dda â’r gweill, ac yn dair ar ddeg oed roedd yn gwau cardiganau i’r teulu.[[cite:f16c-hello-macdonald]] "
        "Gan ei fam, cyn-fodel dillad nofio a wnâi gelfyddyd o wisgo’n grand am noson allan, cafodd ei gariad at secwinau a "
        "disgleirdeb. Yn ei arddegau yng nghanol y 1980au cafodd diwylliant pop ddylanwad arno hefyd; enwodd Boy George fel "
        "ysbrydoliaeth gynnar, a gwelodd mai gwneud ei ddillad ei hun oedd y ffordd orau o fynegi ei hun. Am ei ben-blwydd yn "
        "un ar bymtheg gofynnodd am beiriant gwnïo. Aeth i ddosbarthiadau bale ac actio ac ennill lle yn yr Academi Frenhinol "
        "Celf Ddramatig, ond dewisodd yn hytrach astudio tecstilau yn Brighton.[[cite:f16c-newsmakers-macdonald]]",
        "Tra oedd yn astudio, aeth i Baris yn intern gyda’r cynllunydd Koji Tatsuno a chynllunio’r ffabrigau ar gyfer un o "
        "gasgliadau Tatsuno yn 1993. Yn 1994 lansiodd ei linell gyntaf ei hun, Brother Julien’s Ghetto Couture. Yn ôl yn y "
        "coleg yn Llundain cystadlodd mewn cystadleuaeth gynllunio i fyfyrwyr, a daliodd ei waith lygad Karl Lagerfeld, a ddaeth "
        "yn fentor iddo. Cafodd y siwmperi beiddgar a gynlluniodd i Chanel yng nghanol y 1990au ganmoliaeth fawr a gwerthu’n "
        "eithriadol o dda.[[cite:f16c-newsmakers-macdonald]]",
        "## Y Spice Girls a’r carped coch",
        "Yn 1997 gadawodd Chanel i lansio label Julien Macdonald. Daeth ei gamp fawr gyntaf pan ofynnodd y Spice Girls, ar "
        "anterth eu henwogrwydd, iddo gynllunio’r gwisgoedd ar gyfer eu taith fyd gyntaf. Dewisai sêr ei ffrogiau ar gyfer y "
        "carped coch, yn eu plith Elizabeth Hurley, Nicole Kidman a Madonna, a daeth tocyn i un o’i sioeau yn Llundain, gyda’u "
        "themâu beiddgar a sêr pop yn y rhes flaen, yn un o’r rhai mwyaf chwenychedig ym myd ffasiwn.[[cite:f16c-newsmakers-macdonald]]",
        "Yn hydref 2000 aeth i bartneriaeth â Gruppo Lineapiu, gwneuthurwr edafedd a dillad o’r Eidal, a than mewn ystafell "
        "arddangos yn yr Eidal y daeth un o swyddogion y grŵp moethus LVMH ar draws ei waith. Fe’i dygwyd yn dawel i Baris am "
        "gyfweliadau, heb wybod hyd yn oed am ba swydd yr oeddent yn ei ystyried. ‘It was all very James Bond,’ meddai wrth "
        "gofio.[[cite:f16c-newsmakers-macdonald]]",
        "## Tŷ Givenchy",
        "Ym mis Mawrth 2001 fe’i henwyd yn gyfarwyddwr artistig merched Tŷ Givenchy Haute Couture. Roedd gan y tŷ hanes balch. "
        "Roedd Hubert de Givenchy wedi ymddeol yn 1995, ac roedd y cynlluniau cain a wnaeth gyda’i gyfaill a’i awen, y seren "
        "ffilm Audrey Hepburn, wedi bod yn nod masnach iddo ers tro. John Galliano ac yna Alexander McQueen a fu’n ei arwain cyn "
        "Julien, ac roedd prin yn ddeg ar hugain pan gymerodd y swydd, gyda chenhadaeth i wneud y tŷ yn ‘sexy and "
        "fun’.[[cite:f16c-newsmakers-macdonald]]",
        "Gwnaeth ei gasgliad parod-i’w-wisgo cyntaf i Givenchy yn dda a gwerthu’n dda, a thrwy’r amser daliodd ati i gynhyrchu "
        "ei linell ei hun yn Llundain, a dychwelodd ati’n llawn amser pan ddaeth ei flynyddoedd ym Mharis i ben yn 2004. Gwnaeth "
        "Barbie argraffiad cyfyngedig i Mattel hefyd. Wrth edrych yn ôl, nid oedd ganddo ddim i’w ddifaru. ‘I’m not bruised by "
        "the experience, and I am glad I did it,’ meddai.[[cite:f16c-newsmakers-macdonald]]",  # feelings-ok (quotation)
        "## Ar y teledu",
        "Daeth y teledu â’i lygad am ffasiwn i gartrefi ledled Prydain. Ymunodd â Project Catwalk ar Sky One fel arbenigwr "
        "ffasiwn yn 2006 ac roedd yn feirniad ar Britain’s Next Top Model yn 2010, cyn mynd ar y llawr dawnsio ei hun ar "
        "Strictly Come Dancing yn 2013.[[cite:f16c-hello-macdonald]] Roedd y bachgen a wauai gardiganau ym Merthyr wedi arwain "
        "un o dai mawr Paris, a daeth adref i adeiladu ei dŷ ei hun.[[cite:f16c-newsmakers-macdonald]]",
    ],
)


# ================================================================ people/elizabeth-andrews
_c("f16c-nation-andrews", ("Nation.Cymru", "Nation.Cymru"),
   "Final Monumental Welsh Women statue unveiled in tribute to campaigner Elizabeth Andrews (25 June 2026)",
   ("Nation.Cymru staff", "Staff Nation.Cymru"),
   ("The 6.5 ft bronze by Billie Bond at Rhondda Heritage Park, Trehafod, is the fifth and final Monumental Welsh Women "
    "statue; before the first was unveiled in Cardiff in 2021 Wales had no public statue of a named, real Welsh woman; the "
    "five are Betty Campbell, Elaine Morgan, Cranogwen (Sarah Jane Rees), Lady Rhondda and Elizabeth Andrews; the young girl "
    "at the base represents the children helped in the 1926 lockout and is based on Rhona Allen, aunt of Carolyn Hitt, a "
    "founder of the campaign; the motto ‘Educate, Agitate, Organise’ is stitched on the tin bath in lettering based on work "
    "by a Hirwaun community sewing group; Heledd Fychan’s words; great-niece Maura High attended from the United States.",
    "Cerflun efydd 6.5 troedfedd gan Billie Bond ym Mharc Treftadaeth y Rhondda, Trehafod, yw’r pumed a’r olaf o gerfluniau "
    "Monumental Welsh Women; cyn dadorchuddio’r cyntaf yng Nghaerdydd yn 2021 nid oedd gan Gymru gerflun cyhoeddus o fenyw "
    "Gymreig go iawn wedi’i henwi; y pump yw Betty Campbell, Elaine Morgan, Cranogwen (Sarah Jane Rees), Arglwyddes Rhondda "
    "ac Elizabeth Andrews; mae’r ferch fach wrth y gwaelod yn cynrychioli’r plant a helpwyd yng nghload allan 1926 ac wedi’i "
    "seilio ar Rhona Allen, modryb Carolyn Hitt, un o sylfaenwyr yr ymgyrch; mae’r arwyddair ‘Educate, Agitate, Organise’ "
    "wedi’i bwytho ar y bath tun mewn llythrennau wedi’u seilio ar waith grŵp gwnïo cymunedol o Hirwaun; geiriau Heledd "
    "Fychan; daeth ei gor-nith Maura High o’r Unol Daleithiau."),
   "https://nation.cymru/news/final-monumental-welsh-women-statue-unveiled-in-tribute-to-campaigner-elizabeth-andrews/")
_c("f16c-swansea-andrews", ("Swansea University", "Prifysgol Abertawe"), "Breakthrough Welsh Women: Work",
   ("Swansea University Digital Collections (South Wales Miners’ Library)", "Casgliadau Digidol Prifysgol Abertawe (Llyfrgell Glowyr De Cymru)"),
   ("Before pithead baths women did a huge amount of housework to remove the dirt from the colliery and to prepare and carry "
    "tin baths after each shift; in some mining districts of South Wales the mortality rates of women who worked in the home "
    "were higher than those of men in the mines; baths made compulsory in 1924; before the NHS she worked to improve "
    "maternity and childcare services and helped establish one of the first nursery schools in Wales, in the Rhondda in the "
    "1930s, pressing for one in each education area; the page holds oral history interviews and her book.",
    "Cyn baddonau pen pwll gwnâi menywod lawer iawn o waith tŷ i gael gwared ar faw’r lofa ac i baratoi a chario baddonau "
    "tun wedi pob shifft; mewn rhai ardaloedd glofaol yn ne Cymru roedd cyfradd marwolaethau menywod a weithiai yn y cartref "
    "yn uwch na dynion yn y pyllau; gwnaed y baddonau’n orfodol yn 1924; cyn y Gwasanaeth Iechyd gweithiodd i wella "
    "gwasanaethau mamolaeth a gofal plant a helpu sefydlu un o’r ysgolion meithrin cyntaf yng Nghymru, yn y Rhondda yn y "
    "1930au, gan bwyso am un ym mhob ardal addysg; mae’r dudalen yn cynnwys cyfweliadau hanes llafar a’i llyfr."),
   "https://collections.swansea.ac.uk/s/breakthrough-welsh-women/page/work")
_c("f16c-legalwales-andrews", ("Legal Wales", "Cymru’r Gyfraith"), "Elizabeth Andrews JP (1882–1960)",
   ("Legal Wales, Notable Welsh Lawyers", "Legal Wales, Cyfreithwyr Cymreig Nodedig"),
   ("A magistrate from 1920, one of the earliest women magistrates in Wales, the first being Dame Margaret Lloyd George, "
    "appointed on Christmas Eve 1919; a respected authority on juvenile delinquency, OBE in 1948 for her services as a "
    "magistrate; first woman organiser of the Labour Party in Wales; opened the first nursery school in Wales, in the "
    "Rhondda, in 1938.",
    "Ynad o 1920, un o’r ynadon benywaidd cynharaf yng Nghymru, a’r gyntaf oedd y Fonesig Margaret Lloyd George, a benodwyd "
    "ar Noswyl Nadolig 1919; awdurdod uchel ei pharch ar droseddu gan bobl ifanc, OBE yn 1948 am ei gwasanaeth fel ynad; "
    "trefnydd benywaidd cyntaf y Blaid Lafur yng Nghymru; agorodd yr ysgol feithrin gyntaf yng Nghymru, yn y Rhondda, yn "
    "1938."),
   "https://legalwales.org/en/notable-welsh-lawyers/elizabeth-andrews-1882-1960-2023-11-15")
_c("f16c-honno-andrews", ("Honno", "Honno"), "A Woman’s Work Is Never Done: Autobiographical and Political Writings by Elizabeth Andrews",
   ("Honno Welsh Women’s Press, 2006, ed. Ursula Masson (publisher’s listing, Turnaround)",
    "Gwasg Menywod Cymru Honno, 2006, gol. Ursula Masson (rhestr y cyhoeddwr, Turnaround)"),
   ("A volume collecting her key writings; appointed Labour Party Woman Organiser for Wales in 1919, a post she held for 29 "
    "years; includes political writings from her campaigns on votes for women, living conditions and the plight of miners; "
    "foreword by Baroness Kinnock; published 31 March 2006.",
    "Cyfrol yn casglu ei phrif ysgrifau; fe’i penodwyd yn Drefnydd Menywod y Blaid Lafur yng Nghymru yn 1919, swydd a ddaliodd "
    "am 29 mlynedd; mae’n cynnwys ysgrifau gwleidyddol o’i hymgyrchoedd ar bleidlais i fenywod, amodau byw a chyflwr y "
    "glowyr; rhagair gan y Farwnes Kinnock; cyhoeddwyd 31 Mawrth 2006."),
   "https://books.turnaround-uk.com/a-woman-s-work-is-never-done")

ADD["person:elizabeth-andrews"] = dict(
    en=[
        "## Five Women in Five Years",
        "The statue at Trehafod completed a campaign. Before the first statue of Monumental Welsh Women was unveiled in Cardiff "
        "in 2021, Wales had no public statue of a named, real Welsh woman. Five years later it had five: Betty Campbell, the "
        "first Black headteacher in Wales; the writer and evolutionary theorist Elaine Morgan; Cranogwen, the poet, preacher "
        "and mariner Sarah Jane Rees; the suffragette and businesswoman Lady Rhondda; and, last of all, Elizabeth "
        "Andrews.[[cite:f16c-nation-andrews]]",
        "Her bronze stands six and a half feet tall. The little girl at its base stands for the children she helped in the "
        "lockout of 1926, and she was modelled on Rhona Allen, who was sent from the Rhondda to live with a family in England "
        "during the dispute and was the aunt of the broadcaster Carolyn Hitt, one of the founders of the campaign. Her motto, "
        "‘Educate, Agitate, Organise’, is stitched on to the tin bath, in lettering based on the work of a community sewing "
        "group from Hirwaun, a nod to her first trade as a dressmaker. Her great-niece Maura High came from the United States "
        "to see it unveiled.[[cite:f16c-nation-andrews]]",
        "## The Price Women Paid",
        "The tin bath at her feet stands for the struggle that made her name. Before pithead baths, the women of the mining "
        "valleys faced endless housework to clear away the dirt the men brought home and to fill and carry the tin baths after "
        "every shift. The toil of childbirth and of the home was so hard that in some mining districts of South Wales more of "
        "the women who worked in the home died than of the men who worked in the pits. Swansea University’s South Wales "
        "Miners’ Library keeps her memoir beside recorded interviews with the people of the coalfield who lived that "
        "life.[[cite:f16c-swansea-andrews]]",
        "## A Nursery School in Every Area, and the Bench",
        "In the years before the National Health Service she worked just as hard for mothers and young children. Her work "
        "helped to bring about one of the first nursery schools in Wales, in the Rhondda in the 1930s, and she went on pressing "
        "for a nursery school to be opened in every education area.[[cite:f16c-swansea-andrews]] Legal Wales records that she "
        "opened the first nursery school in Wales, in the Rhondda, in 1938.[[cite:f16c-legalwales-andrews]]",
        "When she became a magistrate in 1920 she was one of the first women on the bench in Wales; the very first, Dame "
        "Margaret Lloyd George, had been appointed on Christmas Eve 1919. Elizabeth became a respected authority on young "
        "offenders, and her OBE of 1948 was given for her service as a magistrate.[[cite:f16c-legalwales-andrews]]",
        "## Her Writings Gathered",
        "Her own words have not been lost. In 2006 Honno, the Welsh Women’s Press, published A Woman’s Work Is Never Done "
        "together with her political writings, edited by Ursula Masson with a foreword by Baroness Kinnock. The book gathers "
        "articles from her many campaigns, on votes for women, on living conditions and on the hardships of the miners, from "
        "the twenty-nine years in which she was the Labour Party’s Woman Organiser for Wales.[[cite:f16c-honno-andrews]]",
        "At the unveiling, the Culture and Sport Minister, Heledd Fychan, said that she ‘did not accept inequality as "
        "inevitable: she challenged it and she changed things in very real, practical ways for the women, children and "
        "families of the coalfields.’ From a dressmaker’s workshop in Hirwaun to a bronze in the Rhondda, that is the story "
        "of Elizabeth Andrews.[[cite:f16c-nation-andrews]]",
    ],
    cy=[
        "## Pum menyw mewn pum mlynedd",
        "Cwblhaodd y cerflun yn Nhrehafod ymgyrch. Cyn dadorchuddio cerflun cyntaf Monumental Welsh Women yng Nghaerdydd yn "
        "2021, nid oedd gan Gymru gerflun cyhoeddus o fenyw Gymreig go iawn wedi’i henwi. Bum mlynedd yn ddiweddarach roedd "
        "ganddi bump: Betty Campbell, y brifathrawes Ddu gyntaf yng Nghymru; yr awdur a’r ddamcaniaethwraig esblygiad Elaine "
        "Morgan; Cranogwen, y bardd, y bregethwraig a’r forwraig Sarah Jane Rees; y swffragét a’r wraig fusnes Arglwyddes "
        "Rhondda; ac, yn olaf oll, Elizabeth Andrews.[[cite:f16c-nation-andrews]]",
        "Mae ei cherflun efydd chwe throedfedd a hanner o uchder. Mae’r ferch fach wrth ei waelod yn cynrychioli’r plant a "
        "helpodd yng nghload allan 1926, ac fe’i seiliwyd ar Rhona Allen, a anfonwyd o’r Rhondda i fyw gyda theulu yn Lloegr "
        "yn ystod yr anghydfod ac a oedd yn fodryb i’r ddarlledwraig Carolyn Hitt, un o sylfaenwyr yr ymgyrch. Mae ei "
        "harwyddair, ‘Educate, Agitate, Organise’, wedi’i bwytho ar y bath tun, mewn llythrennau wedi’u seilio ar waith grŵp "
        "gwnïo cymunedol o Hirwaun, i gofio’i chrefft gyntaf fel gwniadwraig. Daeth ei gor-nith Maura High o’r Unol Daleithiau "
        "i’w weld yn cael ei ddadorchuddio.[[cite:f16c-nation-andrews]]",
        "## Y pris a dalodd menywod",
        "Mae’r bath tun wrth ei thraed yn cynrychioli’r frwydr a wnaeth ei henw. Cyn baddonau pen pwll, wynebai menywod y "
        "cymoedd glo waith tŷ diddiwedd i glirio’r baw a ddôi’r dynion adref ac i lenwi a chario’r baddonau tun wedi pob "
        "shifft. Roedd llafur geni plant a’r cartref mor galed nes bod mwy o’r menywod a weithiai yn y cartref yn marw nag o’r "
        "dynion a weithiai yn y pyllau mewn rhai ardaloedd glofaol yn ne Cymru. Mae Llyfrgell Glowyr De Cymru ym Mhrifysgol "
        "Abertawe yn cadw ei hatgofion ochr yn ochr â chyfweliadau wedi’u recordio â phobl y maes glo a fu’n byw’r bywyd "
        "hwnnw.[[cite:f16c-swansea-andrews]]",
        "## Ysgol feithrin ym mhob ardal, a’r fainc",
        "Yn y blynyddoedd cyn y Gwasanaeth Iechyd Gwladol gweithiodd yr un mor galed dros famau a phlant ifanc. Helpodd ei "
        "gwaith i sefydlu un o’r ysgolion meithrin cyntaf yng Nghymru, yn y Rhondda yn y 1930au, ac aeth ymlaen i bwyso am "
        "agor ysgol feithrin ym mhob ardal addysg.[[cite:f16c-swansea-andrews]] Mae Legal Wales yn cofnodi iddi agor yr ysgol "
        "feithrin gyntaf yng Nghymru, yn y Rhondda, yn 1938.[[cite:f16c-legalwales-andrews]]",
        "Pan ddaeth yn ynad yn 1920 roedd yn un o’r menywod cyntaf ar y fainc yng Nghymru; roedd y gyntaf un, y Fonesig "
        "Margaret Lloyd George, wedi’i phenodi ar Noswyl Nadolig 1919. Daeth Elizabeth yn awdurdod uchel ei pharch ar "
        "droseddwyr ifanc, a rhoddwyd ei OBE yn 1948 am ei gwasanaeth fel ynad.[[cite:f16c-legalwales-andrews]]",
        "## Casglu ei hysgrifau",
        "Nid aeth ei geiriau ei hun ar goll. Yn 2006 cyhoeddodd Honno, Gwasg Menywod Cymru, A Woman’s Work Is Never Done ynghyd "
        "â’i hysgrifau gwleidyddol, dan olygyddiaeth Ursula Masson gyda rhagair gan y Farwnes Kinnock. Mae’r llyfr yn casglu "
        "erthyglau o’i hymgyrchoedd niferus, ar bleidlais i fenywod, ar amodau byw ac ar galedi’r glowyr, o’r naw mlynedd ar "
        "hugain y bu’n Drefnydd Menywod y Blaid Lafur yng Nghymru.[[cite:f16c-honno-andrews]]",
        "Yn y dadorchuddio, dywedodd y Gweinidog Diwylliant a Chwaraeon, Heledd Fychan, ‘she did not accept inequality as "
        "inevitable: she challenged it and she changed things in very real, practical ways for the women, children and "
        "families of the coalfields.’ O weithdy gwniadwraig yn Hirwaun i gerflun efydd yn y Rhondda, dyna stori Elizabeth "
        "Andrews.[[cite:f16c-nation-andrews]]",
    ],
)


# ================================================================ people/william-price
_c("f16c-iolo-pontypridd", ("Iolo Morganwg project", "Prosiect Iolo Morganwg"), "Iolo’s Places: Pontypridd",
   ("Iolo Morganwg and the Romantic Tradition in Wales, 1740–1918, University of Wales Centre for Advanced Welsh and Celtic Studies",
    "Iolo Morganwg a’r Traddodiad Rhamantaidd yng Nghymru, 1740–1918, Canolfan Uwchefrydiau Cymreig a Cheltaidd Prifysgol Cymru"),
   ("Iolo held no Gorsedd between 1799 and 1814; with peace after Napoleon’s retreat to Elba he chose ‘Adferiad Heddwch’ as "
    "the theme of the Gorsedd at Pontypridd on 1 August 1814, reflecting a new generation of poets such as Thomas Williams "
    "(Gwilym Morganwg) and Evan Cule; meetings were held in Williams’s New Inn; he advertised Gorsedd meetings on the "
    "Rocking-stone (y Maen Chwŷf), and the eisteddfodau became known as ‘Cymdeithas y Maen Chwŷf’; Taliesin Williams was "
    "fully initiated in 1814; young poets published in Seren Gomer and anthologies such as Llais Awen Gwent a Morganwg "
    "(1824); Iolo’s influence continued throughout the nineteenth century.",
    "Ni chynhaliodd Iolo Orsedd rhwng 1799 ac 1814; gyda heddwch wedi encilio Napoleon i Elba dewisodd ‘Adferiad Heddwch’ yn "
    "thema Gorsedd Pontypridd ar 1 Awst 1814, gan adlewyrchu cenhedlaeth newydd o feirdd fel Thomas Williams (Gwilym "
    "Morganwg) ac Evan Cule; cynhelid y cyfarfodydd yn y New Inn, tafarn Williams; hysbysebai gyfarfodydd y Gorsedd ar y "
    "Maen Chwŷf, a daeth yr eisteddfodau i’w hadnabod fel ‘Cymdeithas y Maen Chwŷf’; derbyniwyd Taliesin Williams yn llawn "
    "yn 1814; cyhoeddai beirdd ifanc yn Seren Gomer ac mewn blodeugerddi fel Llais Awen Gwent a Morganwg (1824); parhaodd "
    "dylanwad Iolo drwy’r bedwaredd ganrif ar bymtheg."),
   "https://iolomorganwg.cymru.ac.uk/bro-pontypridd.php?lang=en")
_c("f16c-rct-price", ("RCT Heritage Trail", "Llwybr Treftadaeth RhCT"), "Doctor William Price",
   ("Rhondda Cynon Taf Libraries, Heritage Trail", "Llyfrgelloedd Rhondda Cynon Taf, Llwybr Treftadaeth"),
   ("At the Brown Lenox chainworks he allegedly performed one of the first skin-graft operations on an injured worker; he "
    "would refuse to treat smokers; he conducted his own defence, draped in a shawl of royal tartan, before a crowded "
    "gallery; the trial over his son’s cremation aroused interest throughout the world; his words at the Cardiff trial "
    "quoted; Justice Stephen acquitted him; he died at 9 pm on Monday 23 January 1893 after a fall, his last words ‘Give me "
    "champagne’; 20,000 people watched his cremation and the twenty or more pubs of Llantrisant ran dry.",
    "Yng ngwaith cadwyni Brown Lenox dywedir iddo gyflawni un o’r llawdriniaethau impio croen cyntaf ar weithiwr a anafwyd; "
    "gwrthodai drin ysmygwyr; amddiffynnai ei hun, mewn siôl o dartan brenhinol, o flaen oriel lawn; denodd yr achos am "
    "amlosgi ei fab sylw drwy’r byd; dyfynnir ei eiriau yn achos Caerdydd; rhyddhawyd ef gan yr Ustus Stephen; bu farw am 9 "
    "yr hwyr ddydd Llun 23 Ionawr 1893 wedi codwm, a’i eiriau olaf ‘Give me champagne’; gwyliodd 20,000 ei amlosgi a "
    "sychodd yr ugain tafarn neu fwy yn Llantrisant."),
   "https://webapps.rctcbc.gov.uk/heritagetrail/english/taf/drwilliamprice.html")
_c("f16c-cadw-pricestatue", ("Cadw", "Cadw"), "Statue of Dr William Price, Bullring, Llantrisant (listed building 87767)",
   ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
   ("At the Newbridge chainworks he set up a service in which workers paid a subscription for health care, predating the "
    "Medical Aid Societies; his defence was that cremation, though not legal, was not illegal either, and he was acquitted; "
    "awareness of cremation had grown since the Cremation Society was founded in 1874; it was legalised first by the Cardiff "
    "Corporation Act of 1894 and then by the Cremation Act of 1902; the statue is by Peter Nicholas (1934–2015), who studied "
    "at Cardiff Art School and the Royal College of Art and also made the statue of Ivor Novello in Cardiff; erected 1982.",
    "Yng ngwaith cadwyni Newbridge sefydlodd wasanaeth lle talai’r gweithwyr danysgrifiad am ofal iechyd, cyn y Cymdeithasau "
    "Cymorth Meddygol; ei amddiffyniad oedd nad oedd amlosgi, er nad oedd yn gyfreithlon, yn anghyfreithlon chwaith, a "
    "rhyddhawyd ef; roedd ymwybyddiaeth o amlosgi wedi tyfu ers sefydlu’r Gymdeithas Amlosgi yn 1874; fe’i cyfreithlonwyd yn "
    "gyntaf gan Ddeddf Corfforaeth Caerdydd 1894 ac yna gan Ddeddf Amlosgi 1902; Peter Nicholas (1934–2015) a wnaeth y "
    "cerflun, ac astudiodd yn Ysgol Gelf Caerdydd a’r Coleg Celf Brenhinol a gwnaeth gerflun Ivor Novello yng Nghaerdydd "
    "hefyd; codwyd 1982."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=87767")
_c("f16c-dwb-wprice", ("DWB", "Y Bywgraffiadur"), "PRICE, WILLIAM (1800–1893)",
   ("Islwyn ap Nicholas, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Islwyn ap Nicholas, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959"),
   ("He claimed to be an arch-druid and performed ancient rites on the Pontypridd rocking-stone; he advocated cremation, was "
    "a vegetarian and opposed vivisection; in court he would refer to his young daughter, whom he styled ‘Iarlles "
    "Morganwg’, as ‘my learned counsel’; the 1884 trial before Justice Stephen established the legality of cremation.",
    "Honnai ei fod yn archdderwydd a chyflawnai hen ddefodau ar Faen Chwŷf Pontypridd; dadleuai dros amlosgi, roedd yn "
    "llysieuwr ac yn gwrthwynebu bywddyrannu; yn y llys cyfeiriai at ei ferch ifanc, a alwai’n ‘Iarlles Morganwg’, fel ‘my "
    "learned counsel’; sefydlodd achos 1884 gerbron yr Ustus Stephen fod amlosgi’n gyfreithlon."),
   "https://biography.wales/article/s-PRIC-WIL-1800")

ADD["person:william-price"] = dict(
    en=[
        "## The Rocking Stone Before Price",
        "Long before Dr Price stood on the rocking stone above Pontypridd, it had been a gathering place of the bards. After "
        "years without a single Gorsedd, Iolo Morganwg chose the restoring of peace, ‘Adferiad Heddwch’, as the theme of the "
        "Gorsedd meetings held at Pontypridd on 1 August 1814, when Napoleon had been sent to Elba. The move to Pontypridd "
        "showed the rise of a new generation of poets, among them Thomas Williams, Gwilym Morganwg, and Evan "
        "Cule.[[cite:f16c-iolo-pontypridd]]",
        "Gwilym Morganwg kept the New Inn and advertised the Gorsedd meetings on the rocking stone, Y Maen Chwŷf, and the "
        "eisteddfodau held in his inn became known as Cymdeithas y Maen Chwŷf, the Society of the Rocking Stone. In 1814, too, "
        "Iolo’s son Taliesin Williams was fully received into the Gorsedd there. These meetings gave young poets a place to "
        "proclaim their verse, and as their confidence grew they published it in journals such as Seren Gomer and in "
        "collections such as Llais Awen Gwent a Morganwg of 1824. Iolo’s influence ran on through the whole nineteenth "
        "century.[[cite:f16c-iolo-pontypridd]] Dr Price inherited that stage, and made it his own.[[cite:f16c-dwb-wprice]]",
        "## A Doctor Ahead of His Time",
        "The heritage trail of Rhondda Cynon Taf records that at the Brown Lenox chainworks he is said to have carried out one "
        "of the first skin-graft operations, on an injured worker, and that he would refuse to treat "
        "smokers.[[cite:f16c-rct-price]] Cadw notes that the service he set up there, in which the workers paid a subscription "
        "for their health care, came before the Medical Aid Societies.[[cite:f16c-cadw-pricestatue]] He was a vegetarian, and "
        "he spoke out against vivisection.[[cite:f16c-dwb-wprice]]",
        "## His Own Counsel",
        "He knew the law well and liked to plead his own cases, wrapped in a shawl of royal tartan, before a crowded "
        "gallery.[[cite:f16c-rct-price]] In court he would speak of his young daughter, whom he called Iarlles Morganwg, the "
        "Countess of Glamorgan, as ‘my learned counsel’.[[cite:f16c-dwb-wprice]] The trial over his son’s cremation drew "
        "interest from all over the world, and at Cardiff in 1884 he argued for cremation in words that still sound modern: "
        "‘It is not right that a carcass should be allowed to rot and decompose in this way. It results in a wastage of good "
        "land, pollution of the earth, water and air, and is a constant danger to all living creatures.’[[cite:f16c-rct-price]]",
        "His case, as Cadw puts it, was that although cremation was not legal, it was not illegal either, and he was "
        "acquitted. People had grown more aware of cremation since the Cremation Society was founded in 1874, and Price’s "
        "stand helped to raise its profile further. The court ruled that cremating a body was lawful provided it did not "
        "cause a public nuisance. An 1894 local Act authorised a crematorium in Cardiff, and the Cremation Act 1902 "
        "established a wider framework for regulating crematoria.[[cite:f16c-cadw-pricestatue,g47-cremsoc-history]]",
        "## The Statue and Its Maker",
        "His statue in the Bull Ring at Llantrisant is the work of Peter Nicholas, who lived from 1934 to 2015. He studied at "
        "Cardiff Art School and the Royal College of Art, and he also made the statue of Ivor Novello in Cardiff. Cadw has "
        "listed the statue of Dr Price as a building of special interest.[[cite:f16c-cadw-pricestatue]]",
        "He died, as he had lived, in his own way. After a fall he took to his settee, and he died at nine in the evening on "
        "Monday 23 January 1893, his last words, it is said, ‘Give me champagne.’ The crowds who came to his cremation on the "
        "hill filled the town, and the twenty or more inns of Llantrisant ran dry before the day was out. Surgeon, Chartist and "
        "druid, Dr Price of Llantrisant remains one of the most remarkable figures Wales has known.[[cite:f16c-rct-price]]",
    ],
    cy=[
        "## Y Maen Chwŷf cyn Price",
        "Ymhell cyn i’r Dr Price sefyll ar y maen chwŷf uwchben Pontypridd, bu’n fan ymgynnull i’r beirdd. Wedi blynyddoedd heb "
        "un Orsedd, dewisodd Iolo Morganwg ‘Adferiad Heddwch’ yn thema cyfarfodydd yr Orsedd a gynhaliwyd ym Mhontypridd ar 1 "
        "Awst 1814, pan oedd Napoleon wedi’i yrru i Elba. Dangosai’r symud i Bontypridd dwf cenhedlaeth newydd o feirdd, yn eu "
        "plith Thomas Williams, Gwilym Morganwg, ac Evan Cule.[[cite:f16c-iolo-pontypridd]]",
        "Cadwai Gwilym Morganwg y New Inn a hysbysebai gyfarfodydd yr Orsedd ar y Maen Chwŷf, a daeth yr eisteddfodau a "
        "gynhelid yn ei dafarn i’w hadnabod fel Cymdeithas y Maen Chwŷf. Yn 1814 hefyd derbyniwyd mab Iolo, Taliesin Williams, "
        "yn llawn i’r Orsedd yno. Rhoddodd y cyfarfodydd hyn le i feirdd ifanc gyhoeddi eu cerddi, ac wrth i’w hyder dyfu "
        "cyhoeddasant hwy mewn cylchgronau fel Seren Gomer ac mewn casgliadau fel Llais Awen Gwent a Morganwg yn 1824. Parhaodd "
        "dylanwad Iolo drwy’r bedwaredd ganrif ar bymtheg gyfan.[[cite:f16c-iolo-pontypridd]] Etifeddodd y Dr Price y llwyfan "
        "hwnnw, a’i wneud yn eiddo iddo’i hun.[[cite:f16c-dwb-wprice]]",
        "## Meddyg o flaen ei oes",
        "Mae llwybr treftadaeth Rhondda Cynon Taf yn cofnodi y dywedir iddo gyflawni, yng ngwaith cadwyni Brown Lenox, un o’r "
        "llawdriniaethau impio croen cyntaf, ar weithiwr a anafwyd, ac y gwrthodai drin ysmygwyr.[[cite:f16c-rct-price]] Mae "
        "Cadw yn nodi i’r gwasanaeth a sefydlodd yno, lle talai’r gweithwyr danysgrifiad am eu gofal iechyd, ddod cyn y "
        "Cymdeithasau Cymorth Meddygol.[[cite:f16c-cadw-pricestatue]] Roedd yn llysieuwr, a siaradai yn erbyn "
        "bywddyrannu.[[cite:f16c-dwb-wprice]]",
        "## Ei gwnsler ei hun",
        "Roedd yn adnabod y gyfraith yn dda a hoffai ddadlau ei achosion ei hun, wedi’i lapio mewn siôl o dartan brenhinol, o "
        "flaen oriel lawn.[[cite:f16c-rct-price]] Yn y llys soniai am ei ferch ifanc, a alwai’n Iarlles Morganwg, fel ‘my "
        "learned counsel’.[[cite:f16c-dwb-wprice]] Denodd yr achos am amlosgi ei fab sylw o bob cwr o’r byd, ac yng Nghaerdydd "
        "yn 1884 dadleuodd dros amlosgi mewn geiriau sy’n swnio’n fodern o hyd: ‘It is not right that a carcass should be "
        "allowed to rot and decompose in this way. It results in a wastage of good land, pollution of the earth, water and air, "
        "and is a constant danger to all living creatures.’[[cite:f16c-rct-price]]",
        "Ei ddadl, fel y dywed Cadw, oedd nad oedd amlosgi, er nad oedd yn gyfreithlon, yn anghyfreithlon chwaith, a "
        "rhyddhawyd ef. Roedd pobl wedi dod yn fwy ymwybodol o amlosgi ers sefydlu’r Gymdeithas Amlosgi yn 1874, a helpodd "
        "safiad Price i godi ei broffil ymhellach. Dyfarnodd y llys fod amlosgi corff yn gyfreithlon cyn belled nad oedd yn "
        "achosi niwsans cyhoeddus. Awdurdododd Deddf leol yn 1894 amlosgfa yng Nghaerdydd, a sefydlodd Deddf Amlosgi 1902 "
        "fframwaith ehangach i reoleiddio amlosgfeydd.[[cite:f16c-cadw-pricestatue,g47-cremsoc-history]]",
        "## Y cerflun a’i wneuthurwr",
        "Gwaith Peter Nicholas, a fu fyw o 1934 hyd 2015, yw ei gerflun yn y Bull Ring yn Llantrisant. Astudiodd yn Ysgol Gelf "
        "Caerdydd a’r Coleg Celf Brenhinol, a gwnaeth gerflun Ivor Novello yng Nghaerdydd hefyd. Mae Cadw wedi rhestru cerflun "
        "y Dr Price fel adeilad o ddiddordeb arbennig.[[cite:f16c-cadw-pricestatue]]",
        "Bu farw, fel y bu fyw, yn ei ffordd ei hun. Wedi codwm aeth i orwedd ar ei soffa, a bu farw am naw o’r gloch y nos "
        "ddydd Llun 23 Ionawr 1893, a’i eiriau olaf, meddir, oedd ‘Give me champagne.’ Llanwodd y tyrfaoedd a ddaeth i’w amlosgi "
        "ar y bryn y dref, a sychodd yr ugain tafarn neu fwy yn Llantrisant cyn diwedd y dydd. Llawfeddyg, Siartydd a "
        "derwydd, mae’r Dr Price o Lantrisant yn dal yn un o’r ffigurau mwyaf rhyfeddol a welodd Cymru.[[cite:f16c-rct-price]]",
    ],
)
