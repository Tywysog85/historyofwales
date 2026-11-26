"""Ten-minute top-up, batch d2611h (26 November 2026): St Clears (town page, ADD below) and the sources for the Stone Age
age page (era-ancient.html), whose new text is in src/ages_gsd.py (ANCIENT10_EN / ANCIENT10_CY), which age pages read
instead of five.py."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_STC = ("St Clears Town Council, St Clears Town Heritage Trail", "Cyngor Tref Sanclêr, Llwybr Treftadaeth Tref Sanclêr")

# ---------- St Clears ----------
_c("td2611h-stc-mermaid", ("St Clears Heritage Trail", "Llwybr Treftadaeth Sanclêr"), "Mermaid Gate", _STC,
   ("On 18 November 1842 the turnpike trust put a new tollgate near the Mermaid Tavern, placed so that traffic could not pass "
    "without paying; Rebecca and her followers pulled it down within hours. At midnight on 12 December 1842 seventy to a "
    "hundred men in women’s clothes, armed with scythes and guns, smashed it again; the rebuilt gate was torn down on "
    "20 December and a fourth gate destroyed in April 1843. Farmers paid tolls taking cattle to market or fetching lime; "
    "police and troops guarded the gates but Rebecca was usually one step ahead; a Commission of Inquiry in 1844 led to "
    "reform of the trusts.",
    "Ar 18 Tachwedd 1842 gosododd yr ymddiriedolaeth dyrpeg dollborth newydd ger tafarn y Mermaid, fel na allai neb basio heb "
    "dalu; tynnodd Beca a’i dilynwyr hi i lawr o fewn oriau. Am hanner nos ar 12 Rhagfyr 1842 chwalodd rhwng saith deg a chant "
    "o ddynion mewn dillad merched, ag arfau o bladuriau a drylliau, hi eto; tynnwyd y glwyd newydd i lawr ar 20 Rhagfyr a "
    "dinistriwyd pedwaredd glwyd yn Ebrill 1843. Talai ffermwyr dollau wrth fynd â gwartheg i’r farchnad neu gyrchu calch; "
    "gwarchodai’r heddlu a milwyr y clwydi ond roedd Beca gam ar y blaen fel arfer; arweiniodd Comisiwn Ymchwil yn 1844 at "
    "ddiwygio’r ymddiriedolaethau."),
   "https://www.stclearstowncouncil.co.uk/st-clears-town-heritage-trail/mermaid-gate/")

_c("td2611h-pcw-rebecca", ("People’s Collection Wales", "Casgliad y Werin Cymru"), "Rebecca Riots",
   ("People’s Collection Wales", "Casgliad y Werin Cymru"),
   ("The attacks began at Efailwen on 13 May 1839 and lasted until 1844; the rioters returned in June 1842, and by 1844 there "
    "had been almost 300 attacks; the riots ended largely because an amendment to the turnpike trust laws in Wales lessened "
    "the burden of the tollgates.",
    "Dechreuodd yr ymosodiadau yn Efailwen ar 13 Mai 1839 a pharhau tan 1844; daeth y terfysgwyr yn ôl ym Mehefin 1842, ac erbyn "
    "1844 bu bron i 300 o ymosodiadau; daeth y terfysgoedd i ben yn bennaf am i ddiwygiad i gyfreithiau’r ymddiriedolaethau "
    "tyrpeg yng Nghymru ysgafnhau baich y tollbyrth."),
   "https://www.peoplescollection.wales/content/rebecca-riots")

_c("td2611h-dwb-gjones", ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"),
   "Jones, Griffith (1683 – 1761), cleric, educational reformer",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Born at Pant-yr-efel, Cwmhiraeth, Penboyr, christened 1 May 1684; given the rectory of Llanddowror by his patron Sir John "
    "Philipps on 27 July 1716; when the circulating schools began is not known, but in 1737 there were 37 schools with 2,400 "
    "scholars; Welch Piety for 1761 recorded 3,495 schools set up with over 158,000 scholars in twenty-five years; Bridget "
    "Bevan carried on the schools until her death in 1779; he died at her home in Laugharne on 8 April 1761, aged 77, and was "
    "buried in Llanddowror church.",
    "Ganed ym Mhant-yr-efel, Cwmhiraeth, Penboyr, a’i fedyddio 1 Mai 1684; cafodd reithoriaeth Llanddowror gan ei noddwr Syr "
    "John Philipps ar 27 Gorffennaf 1716; ni wyddys pryd y dechreuodd yr ysgolion cylchynol, ond yn 1737 roedd 37 ysgol a "
    "2,400 o ddisgyblion; cofnododd Welch Piety 1761 fod 3,495 o ysgolion wedi’u sefydlu a thros 158,000 o ddisgyblion mewn "
    "pum mlynedd ar hugain; cadwodd Bridget Bevan yr ysgolion i fynd hyd ei marw yn 1779; bu ef farw yn ei chartref yn "
    "Nhalacharn ar 8 Ebrill 1761 yn 77 oed, a’i gladdu yn eglwys Llanddowror."),
   "https://biography.wales/article/s-JONE-GRI-1683")

_c("td2611h-stc-ira", ("St Clears Heritage Trail", "Llwybr Treftadaeth Sanclêr"), "Ira Jones Memorial", _STC,
   ("James Ira Thomas ‘Taffy’ Jones was born on 18 April 1896 at Woolstone Farm, Llanddowror; working in London when the war "
    "began, he joined the 4th Welsh Territorials, then the Royal Flying Corps as a wireless operator, air gunner and observer, "
    "and trained as a pilot; in 74 (Tiger) Squadron he became one of the highest-scoring fighter pilots of the war and its "
    "leading Welsh ace, and later commanded the squadron; DSO, MC, DFC and Bar and MM, the Military Medal won in September 1916 "
    "for rescuing five wounded gunners when his airfield was attacked; he unveiled the St Clears war memorial; died 1960, "
    "buried at Cana Chapel near Bancyfelin.",
    "Ganed James Ira Thomas ‘Taffy’ Jones ar 18 Ebrill 1896 ar fferm Woolstone, Llanddowror; roedd yn gweithio yn Llundain pan "
    "ddechreuodd y rhyfel, ymunodd â 4ydd Tiriogaethwyr Cymreig, yna â’r Royal Flying Corps yn weithredwr diwifr, yn saethwr "
    "awyr ac yn arsyllwr, a’i hyfforddi’n beilot; yn Sgwadron 74 (y Teigrod) daeth yn un o beilotiaid ymladd mwyaf llwyddiannus "
    "y rhyfel a’i brif ace Cymreig, a’r sgwadron dan ei orchymyn yn nes ymlaen; DSO, MC, DFC a Bar ac MM, y Fedal Filwrol am "
    "achub pum gynnwr clwyfedig ym Medi 1916; dadorchuddiodd gofeb ryfel Sanclêr; bu farw yn 1960, a’i gladdu yng Nghapel Cana "
    "ger Bancyfelin."),
   "https://www.stclearstowncouncil.co.uk/st-clears-town-heritage-trail/ira-jones-memorial/")

_c("td2611h-stc-memorial", ("St Clears Heritage Trail", "Llwybr Treftadaeth Sanclêr"), "The War Memorial St Clears", _STC,
   ("A marble obelisk first put up in 1921 for the fallen of the Great War; the memorial committee raised £400 (The Welshman) "
    "and meant to invite Llangynin, Bancyfelin and Llanddowror to join; the base names those who fell in the Second World War; "
    "in 1940 about 10,000 London children were evacuated to the old counties of Carmarthen, Pembroke, Brecknock and Radnor, and "
    "on Sunday 23 June a large crowd near Glasfryn Council School welcomed 168 evacuee children, mainly from Albion Street "
    "School, Rotherhithe.",
    "Obelisg marmor a godwyd gyntaf yn 1921 i feirw’r Rhyfel Mawr; casglodd y pwyllgor £400 (The Welshman) a bwriadai wahodd "
    "Llangynin, Bancyfelin a Llanddowror i ymuno; ar y gwaelod mae enwau’r rhai a gwympodd yn yr Ail Ryfel Byd; yn 1940 "
    "symudwyd tua 10,000 o blant Llundain i hen siroedd Caerfyrddin, Penfro, Brycheiniog a Maesyfed, ac ar ddydd Sul 23 "
    "Mehefin croesawodd tyrfa fawr ger Ysgol y Cyngor Glasfryn 168 o faciwîs, o Ysgol Albion Street, Rotherhithe gan mwyaf."),
   "https://www.stclearstowncouncil.co.uk/st-clears-town-heritage-trail/the-war-memorial-st-clears/")

_c("td2611h-stc-defences", ("St Clears Heritage Trail", "Llwybr Treftadaeth Sanclêr"), "The Town’s Defences", _STC,
   ("A settlement grew outside the castle gates into the town of St Clears in the 12th century; never very large, it was the "
    "centre of a lordship and later a borough with its own charter; it was guarded by a massive earthen bank and ditch topped "
    "by a stout log fence, entered by gateways that may have been of stone; a short stretch survives; Dyfed Archaeological "
    "Trust excavated the defences in 1990; later people settled outside the gates and the plots were densely built up; most "
    "farmed the open fields beyond, with some manufacture and trade; wharves and the town mill lay below the castle.",
    "Tyfodd anheddiad y tu allan i byrth y castell yn dref Sanclêr yn y 12fed ganrif; nid oedd erioed yn fawr, ond roedd yn "
    "ganolfan arglwyddiaeth ac wedyn yn fwrdeistref â’i siarter ei hun; fe’i gwarchodid gan glawdd pridd anferth a ffos a "
    "ffens gref o goed ar ei ben, a phyrth a allai fod o garreg; mae darn byr wedi goroesi; cloddiodd Ymddiriedolaeth "
    "Archaeolegol Dyfed yr amddiffynfeydd yn 1990; ymsefydlodd pobl ddiweddarach y tu allan i’r pyrth a llenwi’r lleiniau; "
    "ffermio’r caeau agored y tu hwnt a wnâi’r rhan fwyaf, gyda pheth crefft a masnach; roedd y ceiau a melin y dref islaw’r "
    "castell."),
   "https://www.stclearstowncouncil.co.uk/st-clears-town-heritage-trail/the-towns-defences/")

# ---------- The Stone Age (text in src/ages_gsd.py) ----------
_c("td2611h-foxhole", ("Antiquaries Journal, 2013", "Antiquaries Journal, 2013"),
   "Mesolithic and Neolithic Human Remains from Foxhole Cave, Gower, South Wales",
   ("Rick Schulting, Linda Fibiger, Richard Macphail, Rowan McLaughlin, Emily Murray, Catherine Price and Elizabeth A. Walker, "
    "The Antiquaries Journal 93 (2013), pp. 1–23",
    "Rick Schulting, Linda Fibiger, Richard Macphail, Rowan McLaughlin, Emily Murray, Catherine Price ac Elizabeth A. Walker, "
    "The Antiquaries Journal 93 (2013), tt. 1–23"),
   ("Digs in 2008 and 2010 found at least six people; two of the Late Mesolithic and two of the earlier Neolithic; isotopes "
    "show the Mesolithic people took about half their protein from the sea, the Neolithic people little or none, matching "
    "Caldey Island about 19 miles to the west; a gap of some two thousand years between Mesolithic and Neolithic burial in caves.",
    "Cafwyd o leiaf chwech o bobl yng nghloddiadau 2008 a 2010; dau o ddiwedd Oes Ganol y Cerrig a dau o ddechrau Oes Newydd y "
    "Cerrig; dengys isotopau i bobl Oes Ganol y Cerrig gael tua hanner eu protein o’r môr, a phobl Oes Newydd y Cerrig fawr "
    "ddim, fel ar Ynys Bŷr tua 19 milltir i’r gorllewin; bwlch o ryw ddwy fil o flynyddoedd rhwng claddu’r ddwy oes mewn ogofâu."),
   "https://www.cambridge.org/core/journals/antiquaries-journal/article/mesolithic-and-neolithic-human-remains-from-foxhole-cave-gower-south-wales/09665CACEF2DC8CB662942B3E397852B")

_c("td2611h-caldey", ("Antiquity, 2002", "Antiquity, 2002"),
   "Finding the coastal Mesolithic in southwest Britain: AMS dates and stable isotope results on human remains from Caldey Island, South Wales",
   ("Rick Schulting and Michael Richards, Antiquity 76 (2002), pp. 1011–25",
    "Rick Schulting a Michael Richards, Antiquity 76 (2002), tt. 1011–25"),
   ("Twenty-seven human bone samples from five sites on the north-east of Caldey, among them Nanna’s Cave, were dated and "
    "tested; the results contrast with the land-based diet of early Neolithic people on the nearby mainland.",
    "Dyddiwyd a phrofwyd saith ar hugain o samplau o esgyrn dynol o bum safle yng ngogledd-ddwyrain Ynys Bŷr, yn eu plith Ogof "
    "Nanna; mae’r canlyniadau’n wahanol i ddeiet tir ffermwyr cynnar y tir mawr gerllaw."),
   "https://www.cambridge.org/core/journals/antiquity/article/finding-the-coastal-mesolithic-in-southwest-britain-ams-dates-and-stable-isotope-results-on-human-remains-from-caldey-island-south-wales/38D3E1E4F194C2B33B327BDBF9B5BC3E")

_c("td2611h-firststones", ("Current Archaeology 395", "Current Archaeology 395"),
   "Pondering Penywyrlod: in search of the early origins of the Cotswold-Severn long cairn and barrow group",
   ("Chris Catling, review of W. Britnell and A. Whittle (eds), The First Stones: Penywyrlod, Gwernvale and the Black Mountains "
    "Neolithic Long Cairns of South-east Wales (Oxbow Books), The Past, January 2023",
    "Chris Catling, adolygiad o W. Britnell ac A. Whittle (gol.), The First Stones: Penywyrlod, Gwernvale and the Black Mountains "
    "Neolithic Long Cairns of South-east Wales (Oxbow Books), The Past, Ionawr 2023"),
   ("Penywyrlod is 53 m long, 22 m wide at the broad end narrowing to 11 m, up to 3 m high; four certain chambers and at least "
    "three more suggested by geophysics; bone of adults of both sexes, young people, children and infants; fifty new radiocarbon "
    "dates put its building in the 38th century BC (3775–3720 cal BC); one chamber was used over seven to perhaps twenty "
    "generations; fourteen long cairns round the Black Mountains; Penywyrlod may be among the earliest such monuments in "
    "southern Britain, so the group might better be called ‘Severn-Cotswold’.",
    "Mae Penywyrlod yn 53 m o hyd, 22 m o led yn y pen llydan gan gulhau i 11 m, hyd at 3 m o uchder; pedair siambr sicr ac o "
    "leiaf dair arall yn ôl geoffiseg; esgyrn oedolion o’r ddau ryw, pobl ifanc, plant a babanod; mae hanner cant o ddyddiadau "
    "radiocarbon newydd yn rhoi ei chodi yn y 38ain ganrif CC (3775–3720 CC); defnyddiwyd un siambr dros saith i ugain "
    "cenhedlaeth efallai; pedair carnedd hir ar ddeg o amgylch y Mynydd Du; efallai fod Penywyrlod ymhlith y cynharaf o’i bath "
    "yn ne Prydain, fel y gellid galw’r grŵp yn ‘Hafren-Cotswold’."),
   "https://the-past.com/feature/pondering-penywyrlod-in-search-of-the-early-origins-of-the-cotswold-severn-long-cairn-and-barrow-group/")

_c("td2611h-coflein-penywyrlod", ("Coflein", "Coflein"), "Penywyrlod long cairn, Talgarth (NPRN 92191)",
   ("Royal Commission on the Ancient and Historical Monuments of Wales", "Comisiwn Brenhinol Henebion Cymru"),
   ("The largest surviving Neolithic long cairn in the Black Mountains and among the largest in Wales, about 52 by 22.5 m and "
    "up to 3 m high.",
    "Y garnedd hir Neolithig fwyaf sydd wedi goroesi yn y Mynydd Du ac ymhlith y mwyaf yng Nghymru, tua 52 wrth 22.5 m a hyd at "
    "3 m o uchder."),
   "https://coflein.gov.uk/en/site/92191")

_c("td2611h-quarries", ("University of Southampton, 2019", "Prifysgol Southampton, 2019"),
   "Stonehenge bluestones: megalith quarries in the Preseli hills",
   ("University of Southampton news, on M. Parker Pearson and others, ‘Megalith quarries for Stonehenge’s bluestones’, "
    "Antiquity 93 (2019), pp. 45–62",
    "Newyddion Prifysgol Southampton, ar M. Parker Pearson ac eraill, ‘Megalith quarries for Stonehenge’s bluestones’, "
    "Antiquity 93 (2019), tt. 45–62"),
   ("42 of the smaller bluestones came from the Preseli hills; Carn Goedog, the main source of spotted dolerite, gave at least "
    "five, and Craig Rhos-y-felin in the valley below gave one kind of rhyolite (identified by Richard Bevins of National "
    "Museum Wales and Rob Ixer); charcoal at both dates to about 3000 BC; man-made platforms with a drop of about a metre, a "
    "loading bay and hollowed track at Rhos-y-felin; hammer stones and stone wedges; the natural pillars were freed by opening "
    "the joints with wedges, lowered onto the platform and onto wooden sledges; Carn Goedog is almost 180 miles from "
    "Stonehenge; the stones could have gone overland; moved by people, not ice.",
    "Daeth 42 o’r cerrig gleision llai o’r Preseli; rhoddodd Carn Goedog, prif ffynhonnell y dolerit brych, o leiaf bump, a "
    "Chraig Rhos-y-felin yn y cwm islaw un math o ryolit (adnabuwyd gan Richard Bevins o Amgueddfa Cymru a Rob Ixer); mae "
    "siarcol yn y ddau le o tua 3000 CC; llwyfannau o waith dyn â chwymp o ryw fetr, bae llwytho a llwybr pant yn Rhos-y-felin; "
    "cerrig morthwyl a lletemau carreg; rhyddhawyd y pileri naturiol drwy agor yr uniadau â lletemau, a’u gostwng i’r llwyfan "
    "ac ar slediau pren; mae Carn Goedog bron 180 milltir o Gôr y Cewri; gallai’r cerrig fod wedi teithio dros y tir; pobl, "
    "nid iâ, a’u symudodd."),
   "https://www.southampton.ac.uk/news/2019/03/stonehenge-bluestones.page")

_c("td2611h-coflein-hindwell", ("Coflein", "Coflein"), "Hindwell palisaded enclosure, Walton Basin (NPRN 309366)",
   ("Royal Commission on the Ancient and Historical Monuments of Wales", "Comisiwn Brenhinol Henebion Cymru"),
   ("A 4,700-year-old enclosure in the heart of the Walton Basin, a fertile plain ringed by hills; a circuit of pits 2 m "
    "across and 2 m deep that held great posts 0.8 m across; one narrow entrance known, at the west; nothing visible on the "
    "ground today.",
    "Clostir 4,700 oed yng nghanol Basn Walton, gwastatir ffrwythlon a bryniau o’i amgylch; cylch o byllau 2 m ar draws a 2 m "
    "o ddyfnder a ddaliai byst mawr 0.8 m ar draws; un fynedfa gul hysbys, yn y gorllewin; dim i’w weld ar y ddaear heddiw."),
   "https://coflein.gov.uk/en/site/309366")

_c("td2611h-gibson-walton", ("Gibson, 1999", "Gibson, 1999"),
   "The Walton Basin Project: Excavation and Survey in a Prehistoric Landscape 1993–7",
   ("Alex Gibson, Council for British Archaeology Research Report 118 (London, 1999)",
    "Alex Gibson, Adroddiad Ymchwil 118 Cyngor Archaeoleg Prydain (Llundain, 1999)"),
   ("The Hindwell enclosure, found from the air in the 1990s and tested by excavation, enclosed about 34 hectares within a "
    "palisade of some 1,400 oak posts, one of a group of great Late Neolithic monuments in the Walton Basin.",
    "Amgaeai clostir Hindwell, a welwyd o’r awyr yn y 1990au ac a brofwyd drwy gloddio, tua 34 hectar o fewn palis o ryw 1,400 "
    "o byst derw, un o grŵp o henebion mawr diwedd Oes Newydd y Cerrig ym Masn Walton."),
   "https://zenon.dainst.org/Record/000898649")


ADD["town:town-st-clears"] = dict(
    en=["## Rebecca at the Mermaid Gate",
        "Lewis was right to set the start of the rising near this town, and St Clears still remembers just how the second "
        "Rebecca rising began. On 18 November 1842 the turnpike trust put up a new gate near the Mermaid Tavern, placed so "
        "that no one could pass through without paying. For farmers who drove their cattle to market and hauled lime along "
        "these roads to sweeten their fields, it was one toll too many, and within hours Rebecca and her daughters had pulled "
        "it down.[[cite:td2611h-stc-mermaid]]",
        "The trust put the gate back, and the town would not give way. At midnight on 12 December between seventy and a "
        "hundred men came into St Clears, dressed in women’s clothes and carrying scythes and guns, and smashed it a second "
        "time. The rebuilt gate was torn down again on 20 December, and in April 1843 a fourth gate went the same way. Police "
        "and soldiers were sent to guard the gates, but Rebecca and her daughters were nearly always one step ahead of the "
        "law.[[cite:td2611h-stc-mermaid]]",
        "What began at the Mermaid spread far beyond it. Rebecca had first ridden at Efailwen in May 1839, and from the "
        "summer of 1842 the gates fell again across the south-west, until by 1844 there had been almost three hundred "
        "attacks. A commission of inquiry came to hear the farmers, and a change in the turnpike laws of Wales then lifted "
        "much of the weight of the tolls. The men who broke the Mermaid gate on those winter nights had helped to win it for "
        "the whole country.[[cite:td2611h-pcw-rebecca,td2611h-stc-mermaid]]",
        "## Griffith Jones and the Schools of Llanddowror",
        "Rebecca’s daughters were not the first in these parishes to change Wales. A century before them, two miles to the "
        "west at Llanddowror, a rector had set out to teach the whole nation to read. Griffith Jones, born in 1683 at "
        "Pant-yr-efel in the parish of Penboyr, was given the living of Llanddowror by his patron, Sir John Philipps, on 27 "
        "July 1716, and he stayed there for the rest of his life.[[cite:td2611h-dwb-gjones]]",
        "No one knows the exact year his circulating schools began, but by 1737 there were thirty-seven of them, with 2,400 "
        "scholars. The idea was simple and bold: a teacher came to a parish for the winter months, when farm work was light, "
        "taught children and grown men and women alike to read the Bible in Cymraeg, and then moved on to the next parish. "
        "The yearly report, Welch Piety, followed their growth, and the report for 1761 counted 3,495 schools set up, with "
        "over 158,000 scholars, in twenty-five years.[[cite:td2611h-dwb-gjones]]",
        "Griffith Jones died on 8 April 1761, aged seventy-seven, at the Laugharne home of his friend Bridget Bevan, a few "
        "miles down the Taf, and he was buried in his own church at Llanddowror. Madam Bevan carried the schools on with "
        "great success until her death in 1779. Through those schools tens of thousands of the Cymry, young and old, learned "
        "to read in their own language.[[cite:td2611h-dwb-gjones]]",
        "!! person-griffith-jones",
        "## Taffy Jones of Woolstone",
        "The same parish of Llanddowror gave the twentieth century a hero of a very different kind. James Ira Thomas Jones, "
        "known all his life as ‘Taffy’, was born on 18 April 1896 at Woolstone Farm, Llanddowror, and grew up by St Clears. "
        "He was working in London when the Great War broke out, and he joined the 4th Welsh Territorials before moving to the "
        "Royal Flying Corps, first as a wireless operator and then as an air gunner and observer.[[cite:td2611h-stc-ira]]",
        "His courage showed early. In September 1916, when his airfield came under attack, he rescued five wounded gunners, "
        "and for that he won the Military Medal. He then trained as a pilot and was posted to 74 Squadron, the Tigers, where "
        "he became one of the highest-scoring fighter pilots of the whole war and the leading Welsh ace of all, and in time "
        "he commanded the squadron himself. To the Military Medal he added the Distinguished Service Order, the Military "
        "Cross and the Distinguished Flying Cross with Bar.[[cite:td2611h-stc-ira]]",
        "He never forgot where he came from. It was Captain Ira Jones who unveiled the war memorial in St Clears, and when he "
        "died in 1960 he was brought home to be buried in the graveyard of Cana Chapel near Bancyfelin, a few miles from the "
        "farm where he was born.[[cite:td2611h-stc-ira]]",
        "## The Memorial and the Evacuees",
        "The memorial he unveiled still stands at the heart of the town. It is a marble obelisk, first raised in 1921 for the "
        "men of St Clears who fell in the Great War. The Welshman reported that the town’s memorial committee had gathered "
        "£400 for it, and that it planned to ask the neighbouring villages of Llangynin, Bancyfelin and Llanddowror to join "
        "in. More names were added in time: three on one side, six on the other, and on the base the names of those who fell "
        "in the Second World War.[[cite:td2611h-stc-memorial]]",
        "That second war also brought new faces to the town. In 1940 about ten thousand London children were sent for "
        "safety to the old counties of Carmarthen, Pembroke, Brecknock and Radnor. On Sunday 23 June a large crowd gathered "
        "near Glasfryn Council School in St Clears to welcome 168 of them, most from Albion Street School in Rotherhithe. The "
        "little borough of portreeves and quays, of Rebecca and the circulating schools, opened its doors to them as it had "
        "opened its heart to so many causes before.[[cite:td2611h-stc-memorial]]",
        "## The Line of the Old Defences",
        "Those London children walked streets whose shape had been set more than seven hundred years before them. In the "
        "twelfth century a settlement grew up outside the gates of the castle, and it became the town of St Clears. It was "
        "never large, but it was the centre of a whole lordship, and in time a borough with a charter of its own.[[cite:td2611h-stc-defences]]",
        "The young town was guarded by a massive bank of earth and a ditch, with a stout fence of logs along the top, and it "
        "was entered through gateways that may have been built of stone. When Dyfed Archaeological Trust dug into the "
        "defences in 1990, they were digging into the work of those first townsfolk, and a short stretch of it survives today. "
        "In later years people settled outside the gates too, and the plots within were closely built up.[[cite:td2611h-stc-defences]]",
        "Most of the townsfolk farmed the open fields beyond the bank, while others made goods and traded, and below the "
        "castle stood the wharves and the town mill on the river. Rebecca’s gates, Griffith Jones’s schools, Taffy Jones’s "
        "memorial and the welcome of 1940 all belong to the long life of that small banked town on the Taf, and its oldest "
        "lines can still be traced beneath the streets of St Clears today.[[cite:td2611h-stc-defences]]",
        ],
    cy=["## Beca wrth glwyd y Mermaid",
        "Roedd Lewis yn llygad ei le wrth osod dechrau’r gwrthryfel ger y dref hon, ac mae Sanclêr yn cofio o hyd sut yn union "
        "y dechreuodd ail godiad Beca. Ar 18 Tachwedd 1842 cododd yr ymddiriedolaeth dyrpeg glwyd newydd ger tafarn y "
        "Mermaid, wedi’i gosod fel na allai neb fynd heibio heb dalu. I ffermwyr a yrrai eu gwartheg i’r farchnad ac a "
        "gludai galch ar hyd y ffyrdd hyn i felysu eu caeau, roedd yn un doll yn ormod, ac o fewn oriau roedd Beca a’i "
        "merched wedi’i thynnu i lawr.[[cite:td2611h-stc-mermaid]]",
        "Rhoddodd yr ymddiriedolaeth y glwyd yn ôl, ac ni fynnai’r dref ildio. Am hanner nos ar 12 Rhagfyr daeth rhwng saith "
        "deg a chant o ddynion i Sanclêr, mewn dillad merched a chyda phladuriau a drylliau, a’i chwalu am yr eildro. "
        "Tynnwyd y glwyd newydd i lawr eto ar 20 Rhagfyr, ac yn Ebrill 1843 aeth pedwaredd glwyd yr un ffordd. Anfonwyd yr "
        "heddlu a milwyr i warchod y clwydi, ond roedd Beca a’i merched bron bob amser gam ar y blaen i’r "
        "gyfraith.[[cite:td2611h-stc-mermaid]]",
        "Lledodd yr hyn a ddechreuodd wrth y Mermaid ymhell y tu hwnt iddi. Roedd Beca wedi marchogaeth gyntaf yn Efailwen ym "
        "Mai 1839, ac o haf 1842 syrthiodd y clwydi eto ar draws y de-orllewin, nes bod bron i dri chant o ymosodiadau erbyn "
        "1844. Daeth comisiwn ymchwil i wrando ar y ffermwyr, ac yna ysgafnhaodd newid yng nghyfreithiau tyrpeg Cymru lawer "
        "ar bwysau’r tollau. Roedd y dynion a dorrodd glwyd y Mermaid ar y nosweithiau gaeaf hynny wedi helpu i’w ennill i’r "
        "wlad gyfan.[[cite:td2611h-pcw-rebecca,td2611h-stc-mermaid]]",
        "## Griffith Jones ac ysgolion Llanddowror",
        "Nid merched Beca oedd y cyntaf yn y plwyfi hyn i newid Cymru. Ganrif o’u blaen, ddwy filltir i’r gorllewin yn "
        "Llanddowror, roedd rheithor wedi mynd ati i ddysgu’r genedl gyfan i ddarllen. Ganed Griffith Jones yn 1683 ym "
        "Mhant-yr-efel ym mhlwyf Penboyr, a chafodd fywoliaeth Llanddowror gan ei noddwr, Syr John Philipps, ar 27 "
        "Gorffennaf 1716, ac yno y bu weddill ei oes.[[cite:td2611h-dwb-gjones]]",
        "Ni ŵyr neb ym mha flwyddyn yn union y dechreuodd ei ysgolion cylchynol, ond erbyn 1737 roedd 37 ohonynt, gyda 2,400 o ddisgyblion. Roedd y syniad yn syml ac yn feiddgar: deuai athro i blwyf dros fisoedd y "
        "gaeaf, pan oedd gwaith y fferm yn ysgafn, dysgai blant a dynion a merched mewn oed fel ei gilydd i ddarllen y Beibl "
        "yn Gymraeg, ac yna symud ymlaen i’r plwyf nesaf. Dilynodd yr adroddiad blynyddol, Welch Piety, eu twf, a chyfrifodd "
        "adroddiad 1761 fod 3,495 o ysgolion wedi’u sefydlu, gyda thros 158,000 o ddisgyblion, mewn pum mlynedd ar "
        "hugain.[[cite:td2611h-dwb-gjones]]",
        "Bu farw Griffith Jones ar 8 Ebrill 1761, yn saith deg saith oed, yng nghartref ei gyfeilles Bridget Bevan yn "
        "Nhalacharn, ychydig filltiroedd i lawr afon Taf, a’i gladdu yn ei eglwys ei hun yn Llanddowror. Cadwodd Madam "
        "Bevan yr ysgolion i fynd yn llwyddiannus iawn hyd ei marw yn 1779. Drwy’r ysgolion hynny dysgodd degau o "
        "filoedd o’r Cymry, yn hen ac yn ifanc, ddarllen yn eu hiaith eu hunain.[[cite:td2611h-dwb-gjones]]",
        "!! person-griffith-jones",
        "## Taffy Jones o Woolstone",
        "Rhoddodd yr un plwyf, Llanddowror, arwr o fath gwahanol iawn i’r ugeinfed ganrif. Ganed James Ira Thomas Jones, a "
        "elwid yn ‘Taffy’ ar hyd ei oes, ar 18 Ebrill 1896 ar fferm Woolstone, Llanddowror, a’i fagu ger Sanclêr. Roedd yn "
        "gweithio yn Llundain pan dorrodd y Rhyfel Mawr, ac ymunodd â 4ydd Tiriogaethwyr Cymreig cyn symud i’r Royal Flying "
        "Corps, yn weithredwr diwifr yn gyntaf ac yna’n saethwr awyr ac yn arsyllwr.[[cite:td2611h-stc-ira]]",
        "Dangosodd ei ddewrder yn gynnar. Ym Medi 1916, pan ymosodwyd ar ei faes awyr, achubodd bum gynnwr clwyfedig, ac am "
        "hynny enillodd y Fedal Filwrol. Yna fe’i hyfforddwyd yn beilot a’i anfon i Sgwadron 74, y Teigrod, lle daeth yn un o "
        "beilotiaid ymladd mwyaf llwyddiannus y rhyfel cyfan a’r prif ace Cymreig oll, ac ymhen amser bu’n bennaeth ar y "
        "sgwadron ei hun. At y Fedal Filwrol ychwanegodd y Distinguished Service Order, y Groes Filwrol a’r Distinguished "
        "Flying Cross gyda Bar.[[cite:td2611h-stc-ira]]",
        "Nid anghofiodd o ble y daeth. Y Capten Ira Jones a ddadorchuddiodd y gofeb ryfel yn Sanclêr, a phan fu farw yn 1960 "
        "fe’i dygwyd adref i’w gladdu ym mynwent Capel Cana ger Bancyfelin, ychydig filltiroedd o’r fferm lle’i "
        "ganed.[[cite:td2611h-stc-ira]]",
        "## Y gofeb a’r faciwîs",
        "Saif y gofeb a ddadorchuddiodd o hyd yng nghanol y dref. Obelisg marmor ydyw, a godwyd gyntaf yn 1921 i ddynion "
        "Sanclêr a gwympodd yn y Rhyfel Mawr. Adroddodd The Welshman fod pwyllgor coffa’r dref wedi casglu £400 tuag ati, a’i "
        "fod yn bwriadu gofyn i bentrefi cyfagos Llangynin, Bancyfelin a Llanddowror ymuno. Ychwanegwyd rhagor o enwau ymhen "
        "amser: tri ar un ochr, chwech ar y llall, ac ar y gwaelod enwau’r rhai a gwympodd yn yr Ail Ryfel "
        "Byd.[[cite:td2611h-stc-memorial]]",
        "Daeth yr ail ryfel hwnnw ag wynebau newydd i’r dref hefyd. Yn 1940 anfonwyd tua deng mil o blant Llundain i ddiogelwch "
        "hen siroedd Caerfyrddin, Penfro, Brycheiniog a Maesyfed. Ar ddydd Sul 23 Mehefin daeth tyrfa fawr ynghyd ger Ysgol y "
        "Cyngor Glasfryn yn Sanclêr i groesawu 168 ohonynt, y rhan fwyaf o Ysgol Albion Street yn Rotherhithe. Agorodd y "
        "fwrdeistref fach hon o bortrifiaid a chei, o Beca a’r ysgolion cylchynol, ei drysau iddynt fel yr agorodd ei chalon i "
        "gynifer o achosion o’r blaen.[[cite:td2611h-stc-memorial]]",
        "## Llinell yr hen amddiffynfeydd",
        "Cerddai’r plant hynny o Lundain strydoedd y gosodwyd eu siâp fwy na saith can mlynedd o’u blaen. Yn y ddeuddegfed "
        "ganrif tyfodd anheddiad y tu allan i byrth y castell, a daeth yn dref Sanclêr. Ni fu erioed yn fawr, ond roedd yn "
        "ganolfan arglwyddiaeth gyfan, ac ymhen amser yn fwrdeistref â’i siarter ei hun.[[cite:td2611h-stc-defences]]",
        "Gwarchodid y dref ifanc gan glawdd pridd anferth a ffos, gyda ffens gref o goed ar hyd ei ben, a deuid i mewn "
        "iddi drwy byrth a allai fod wedi’u codi o garreg. Pan gloddiodd Ymddiriedolaeth Archaeolegol Dyfed i’r "
        "amddiffynfeydd yn 1990, roeddent yn cloddio i waith y trefwyr cyntaf hynny, ac mae darn byr ohono wedi goroesi heddiw. "
        "Yn ddiweddarach ymsefydlodd pobl y tu allan i’r pyrth hefyd, a llanwyd y lleiniau oddi mewn yn dynn ag "
        "adeiladau.[[cite:td2611h-stc-defences]]",
        "Ffermio’r caeau agored y tu hwnt i’r clawdd a wnâi’r rhan fwyaf o’r trigolion, tra gwnâi eraill nwyddau a masnachu, "
        "ac islaw’r castell safai’r ceiau a melin y dref ar yr afon. Mae clwydi Beca, ysgolion Griffith Jones, cofeb Taffy "
        "Jones a chroeso 1940 i gyd yn perthyn i oes hir y dref fach honno o fewn ei chlawdd ar lan Taf, a gellir olrhain ei llinellau "
        "hynaf o hyd o dan strydoedd Sanclêr heddiw.[[cite:td2611h-stc-defences]]",
        ],
)
