"""Eglwys Gadeiriol Sant Joseff, Abertawe, St Joseph's Cathedral, Swansea: a new ten-minute page, the third of the
Catholic cathedrals (Ifan, 27 and 28 November 2026: "add all the cathedrals, abbeys, and churches in Wales"; 28 Nov "Do
them all"). Same format as src/place_long.py; the place id is "swansea-rc-cathedral".

New sources, prefix src-: Cadw's full listed-building report 11571 and the Taking Stock report (both read 30 Nov 2026).
Lady Eyre's gift is from crc-ts (Cardiff). House rules (EDITORIAL.md): Cadw's "Celtic Cross War Memorial" is given as a
tall stone cross; the voice is "I"."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["sjc-cadw"] = src(
    "Cadw listed building 11571", "Adeilad rhestredig Cadw 11571", "R C Church of St Joseph, Greenhill, Swansea (listed building 11571), full report",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "A tall church overlooking the valley, with St John’s Church, Hafod, opposite, its long side to the street; built in "
    "1886–8 to designs of Pugin and Pugin, architects of London, at a cost of £10,000; an apsidal chancel with side chapels, "
    "a seven-bay aisled nave with a west chapel and baptistery, a north-west polygonal tower with a spire, and twin west "
    "porches; Decorated style; coursed bull-nosed masonry with Bath stone dressings and red Dumfries stone to the nave "
    "piers; a four-light west window with Geometric tracery, an openwork timber bellcote and spirelet on the north-west "
    "turret, twin pointed doorways and a figure of St Joseph in a tabernacle; a wheel window at the south-east chapel; an "
    "enclosed churchyard with a tall stone cross war memorial of 1919 at the west end; the presbytery is joined to the east end.",
    "Eglwys uchel yn edrych dros y cwm, gydag Eglwys Sant Ioan, yr Hafod, gyferbyn, a’i hochr hir at y stryd; fe’i codwyd yn "
    "1886–8 ar gynlluniau Pugin a Pugin, penseiri o Lundain, am £10,000; cangell gromennog gyda chapeli ochr, corff ag eiliau o "
    "saith cilfach gyda chapel gorllewinol a bedyddfa, tŵr amlochrog gogledd-orllewinol gyda meindwr, a dau borth gorllewinol; "
    "arddull Addurnedig; gwaith maen trwyn-tarw mewn cyrsiau gyda chonglfeini o garreg Caerfaddon a charreg goch Dumfries i "
    "bileri’r corff; ffenestr orllewinol o bedwar cwarel gyda thresi Geometrig, clochdy pren agored a meindwr bach ar y tyred "
    "gogledd-orllewinol, dau ddrws pigfain a ffigwr o Sant Joseff mewn tabernacl; ffenestr olwyn yn y capel de-ddwyreiniol; "
    "mynwent gaeedig gyda chroes garreg uchel yn gofeb ryfel o 1919 yn y pen gorllewinol; mae tŷ’r offeiriad ynghlwm wrth y pen dwyreiniol.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11571")

CITES["sjc-ts"] = src(
    "Taking Stock", "Taking Stock", "Swansea: Co-Cathedral Church of St Joseph, Convent Street, Greenhill",
    "Taking Stock: Catholic Churches of England and Wales (Catholic Bishops’ Conference and Architectural History Practice)",
    "Taking Stock: Eglwysi Catholig Cymru a Lloegr (Cynhadledd yr Esgobion Catholig ac Architectural History Practice)",
    "Greenhill was first part of the mission of St David’s in the centre of Swansea; Fr Charles Kavanagh, builder of St "
    "David’s, began work in Greenhill, and his successor Fr Lewis raised money for a school, a convent (finished in 1863 and "
    "occupied from the start by the Ursuline sisters) and a plain church opened in 1866; in 1873 the Swansea mission was "
    "given to the Benedictines and St Joseph’s became a separate mission under Canon W. J. Richards OSB, who wrote of the "
    "‘bleak and bare hillside’ of a new working men’s district; he raised money for a new church by Peter Paul Pugin of "
    "Pugin & Pugin, then also working for the Benedictines at Belmont; begun in 1886 and opened by Bishop Hedley on 25 "
    "November 1888, on the site of a former pond, needing deep foundations; Lord Petre gave the organ, and the Stations of "
    "the Cross were made in Antwerp; consecrated on 7 December 1919, when a memorial cross to the parishioners who died in "
    "the First World War was unveiled, the gift of the Sisters of St Mary’s Convent; the Benedictines served until 1932; "
    "when the dioceses were redrawn and the diocese of Wrexham created, St Joseph’s became the cathedral of the diocese of "
    "Menevia, and the sanctuary was reordered in the 1980s; in April 2022 Cardiff and Menevia came under one "
    "bishop, and on 12 September 2024 they were united as the Archdiocese of Cardiff-Menevia, with St Joseph’s as co-cathedral; inside are a six-bay arcade on "
    "piers of red Dumfries sandstone, a scissor-braced timber roof resting on carved corbels of music-playing angels, "
    "mosaic dados in the aisles, a sanctuary arch with figures of the Virgin and St Joseph, a sanctuary ceiling painted in "
    "1907 by Hardman & Pippet, a reredos with St Michael and St Gabriel, alabaster altars in the side chapels, a stone and "
    "marble pulpit of 1907, late nineteenth-century glass said to be by Hardman, and a Last Supper window of 1988 by Catrin Jones.",
    "Roedd Greenhill yn rhan o genhadaeth Dewi Sant yng nghanol Abertawe ar y dechrau; dechreuodd y Tad Charles Kavanagh, "
    "adeiladydd Dewi Sant, weithio yn Greenhill, a chododd ei olynydd y Tad Lewis arian at ysgol, cwfaint (a orffennwyd yn 1863 "
    "ac y bu’r chwiorydd Wrswlaidd yn byw ynddo o’r dechrau) ac eglwys blaen a agorwyd yn 1866; yn 1873 rhoddwyd cenhadaeth "
    "Abertawe i’r Benedictiaid a daeth Sant Joseff yn genhadaeth ar wahân dan y Canon W. J. Richards OSB, a ysgrifennodd am "
    "‘lethr llwm a moel’ ardal newydd i weithwyr; cododd arian at eglwys newydd gan Peter Paul Pugin o Pugin & Pugin, a oedd "
    "hefyd yn gweithio i’r Benedictiaid ym Melmont; fe’i dechreuwyd yn 1886 a’i hagor gan yr Esgob Hedley ar 25 Tachwedd 1888, "
    "ar safle hen bwll, gan fynnu sylfeini dwfn; rhoddodd yr Arglwydd Petre yr organ, a gwnaed Gorsafoedd y Groes yn Antwerp; "
    "fe’i cysegrwyd ar 7 Rhagfyr 1919, pan ddadorchuddiwyd croes goffa i’r plwyfolion a fu farw yn y Rhyfel Byd Cyntaf, rhodd "
    "Chwiorydd Cwfaint y Santes Fair; bu’r Benedictiaid yn gwasanaethu hyd 1932; pan dynnwyd ffiniau’r esgobaethau eto a chreu "
    "esgobaeth Wrecsam, daeth Sant Joseff yn eglwys gadeiriol esgobaeth Mynyw, ac ad-drefnwyd y cysegr yn y 1980au; ym mis "
    "Ebrill 2022 daeth Caerdydd a Mynyw dan un esgob, ac ar 12 Medi 2024 fe’u hunwyd yn Archesgobaeth Caerdydd-Mynyw, gyda Sant Joseff yn gyd-eglwys "
    "gadeiriol; y tu mewn mae arcêd o chwe chilfach ar bileri o dywodfaen coch Dumfries, to pren siswrn-brês yn gorffwys ar "
    "gorbelau cerfiedig o angylion yn canu offerynnau, dados mosaig yn yr eiliau, bwa cysegr gyda ffigurau o’r Forwyn a Sant "
    "Joseff, nenfwd cysegr a baentiwyd yn 1907 gan Hardman & Pippet, reredos gyda Sant Mihangel a Sant Gabriel, allorau alabastr "
    "yn y capeli ochr, pulpud carreg a marmor o 1907, gwydr o ddiwedd y bedwaredd ganrif ar bymtheg y dywedir ei fod gan "
    "Hardman, a ffenestr y Swper Olaf o 1988 gan Catrin Jones.",
    url="https://taking-stock.org.uk/building/swansea-cathedral-church-of-st-joseph/")

CITES["sjc-ts-stdavid"] = src(
    "Taking Stock: St David", "Taking Stock: Dewi Sant", "Swansea: St David’s Priory, Rutland Street",
    "Taking Stock: Catholic Churches of England and Wales (Catholic Bishops’ Conference and Architectural History Practice)",
    "Taking Stock: Eglwysi Catholig Cymru a Lloegr (Cynhadledd yr Esgobion Catholig ac Architectural History Practice)",
    "The first Catholic chapel of modern Swansea opened in 1810 in an adapted stable in Nelson Street, partly paid for by "
    "Mrs Fitzherbert and served by the French émigré Abbé Albert Sejan, said to have been a chaplain of Louis XVI; Fr Charles "
    "Kavanagh came from Newport in 1839, his mission also taking in Aberavon, Neath and Llanelli; Irish families came after "
    "the Famine of 1846 and Kavanagh nursed the sick in the cholera of 1849; St David’s opened on 8 September 1847, costing "
    "£1,300, designed by Charles Hansom, with Dr Ullathorne preaching, and George Grant Francis gave a medieval window of the "
    "Resurrection; Kavanagh died in October 1856; Rev. Peter Lewis served seventeen years and built the school, convent and "
    "church at Greenhill; Benjamin Bucknall enlarged St David’s in 1864; in 1873 the Benedictines took over and St David’s "
    "became a missionary priory.",
    "Agorodd capel Catholig cyntaf Abertawe fodern yn 1810 mewn stabl wedi’i haddasu yn Stryd Nelson, a dalwyd yn rhannol gan "
    "Mrs Fitzherbert ac a wasanaethwyd gan yr Abbé Albert Sejan, ffoadur o Ffrainc y dywedir iddo fod yn gaplan i Louis XVI; "
    "daeth y Tad Charles Kavanagh o Gasnewydd yn 1839, a’i genhadaeth yn cynnwys Aberafan, Castell-nedd a Llanelli hefyd; daeth "
    "teuluoedd o Iwerddon wedi Newyn 1846 a gofalodd Kavanagh am y cleifion yng ngholera 1849; agorwyd Dewi Sant ar 8 Medi 1847, "
    "am £1,300, wedi’i chynllunio gan Charles Hansom, gyda Dr Ullathorne yn pregethu, a rhoddodd George Grant Francis ffenestr "
    "ganoloesol o’r Atgyfodiad; bu farw Kavanagh ym mis Hydref 1856; gwasanaethodd y Parch. Peter Lewis am ddwy flynedd ar "
    "bymtheg ac adeiladu’r ysgol, y cwfaint a’r eglwys yn Greenhill; helaethodd Benjamin Bucknall Ddewi Sant yn 1864; yn 1873 "
    "daeth y Benedictiaid a daeth Dewi Sant yn briordy cenhadol.",
    url="https://taking-stock.org.uk/building/swansea-st-david/")

CITES["vat-cm"] = src(
    "Holy See Press Office", "Swyddfa’r Wasg y Sanctaidd", "Bulletins of 27 April 2022 and 12 September 2024 on Cardiff and Menevia",
    "Holy See Press Office, Vatican", "Swyddfa’r Wasg y Sanctaidd, y Fatican",
    "On 27 April 2022 Pope Francis appointed Mark O’Toole, Bishop of Plymouth, as Archbishop of Cardiff and at the same time "
    "Bishop of Menevia, so that the two sees came under one bishop; on 12 September 2024 the Archdiocese of Cardiff and the "
    "Diocese of Menevia were formally united as the Archdiocese of Cardiff-Menevia, with Mark O’Toole as its first archbishop, "
    "St David’s in Cardiff as its metropolitan cathedral and St Joseph’s in Swansea as its co-cathedral.",
    "Ar 27 Ebrill 2022 penododd y Pab Ffransis Mark O’Toole, Esgob Plymouth, yn Archesgob Caerdydd ac ar yr un pryd yn Esgob "
    "Mynyw, fel y daeth y ddwy esgobaeth dan un esgob; ar 12 Medi 2024 unwyd Archesgobaeth Caerdydd ac Esgobaeth Mynyw yn "
    "ffurfiol yn Archesgobaeth Caerdydd-Mynyw, gyda Mark O’Toole yn archesgob cyntaf iddi, Dewi Sant yng Nghaerdydd yn eglwys "
    "gadeiriol fetropolitan a Sant Joseff yn Abertawe yn gyd-eglwys gadeiriol.",
    url="https://press.vatican.va/content/salastampa/en/bollettino/pubblico/2024/09/12/240912d.html")

LONG["swansea-rc-cathedral"] = dict(
    en=[
        "High on the hillside of Greenhill in Swansea, its long side to the street and its spire looking across the valley "
        "to the Hafod, stands the Cathedral of St Joseph, Eglwys Gadeiriol Sant Joseff. It was built by Benedictine monks for "
        "a new district of working people, and today it is the co-cathedral of the Catholics of south and west Wales. Its "
        "story is the story of how the Catholic faith came back among the Cymry (the Welsh) of the industrial towns.[[cite:sjc-cadw,sjc-ts]]",
        "|| Built | 1886–1888, by Pugin and Pugin[[cite:sjc-cadw,sjc-ts]]",
        "|| Opened | 25 November 1888, by Bishop Hedley[[cite:sjc-ts]]",
        "|| Consecrated | 7 December 1919[[cite:sjc-ts]]",
        "|| Cathedral | Of the diocese of Menevia; co-cathedral of Cardiff-Menevia since 12 September 2024[[cite:vat-cm]]",
        "## Swansea and St David’s",
        "The first Catholic church of modern Swansea was named for the patron saint of Wales. Lady Catherine Eyre of Bath gave "
        "£3,000 towards churches in Swansea and Cardiff, on one condition, that both should be dedicated to St David.[[cite:crc-ts]] "
        "St David’s in the centre of Swansea was built by Father Charles Kavanagh, and the whole hillside of Greenhill was at "
        "first part of its mission.[[cite:sjc-ts]]",
        "Swansea was then the great centre of copper smelting, known as Copperopolis.[[cite:ref-copperopolis,g13-swansea-hafod]] "
        "New streets of workers’ houses climbed the hillsides above its works, and Greenhill was one of those new districts, looking across the valley "
        "to the Hafod, where the church of St John stands opposite St Joseph’s to this day.[[cite:sjc-cadw,sjc-ts]]",
        "## Copperopolis",
        "Swansea grew great on copper. The estuary of the Tawe gave it a natural harbour a short voyage from the mines of Cornwall, and the coal that smelting needed in huge amounts lay close at hand.[[cite:k8-copper-geo]] Swansea copper went into pots and pans, cables and wires, and the sheathing of ships’ hulls, the ships of the Royal Navy among them, and the town worked zinc, tin, gold and silver too.[[cite:k8-copper-geo]] The Hafod works, across the valley from Greenhill, was the heart of it all.[[cite:g13-swansea-hafod]] The men who worked those furnaces, and their families, were the people for whom the Catholic churches of Swansea were built.",
        "## A Chapel in a Stable",
        "Before there was any church at all, there was a stable. The first Catholic chapel of modern Swansea opened in 1810 in a stable in Nelson Street, adapted for worship, and part of the cost was met by Mrs Fitzherbert.[[cite:sjc-ts-stdavid]] Its priest was a Frenchman, the Abbé Albert Sejan, one of the many priests who had fled the Revolution in France, and he was said to have been a chaplain to King Louis XVI.[[cite:sjc-ts-stdavid]] I like to think of him, a man who had served at the court of Versailles, saying Mass for a handful of people among the smoke of the copper works.",
        "## Father Kavanagh’s Long Road",
        "In 1839 Father Charles Kavanagh came to Swansea from Newport.[[cite:sjc-ts-stdavid]] His mission was not one town but a whole stretch of the coast: as well as Swansea it took in Aberavon, Neath and Llanelli, and he travelled between them to reach the scattered Catholic families of the works and the docks.[[cite:sjc-ts-stdavid]]",
        "After the great Famine in Ireland in 1846, many Irish families came to Swansea looking for work, and the little congregation grew fast.[[cite:sjc-ts-stdavid]] When cholera struck the town in 1849, Father Kavanagh went among the sick and the dying, caring for them whatever their faith.[[cite:sjc-ts-stdavid]] He is remembered as a brave and tireless priest.",
        "## St David’s Opens in 1847",
        "With Lady Eyre’s gift, Father Kavanagh built the church of St David. It was opened on 8 September 1847, and it cost £1,300.[[cite:sjc-ts-stdavid,crc-ts]] The architect was Charles Hansom, and the sermon at the opening was preached by Dr Ullathorne, the Benedictine who was then the leading Catholic bishop of the west of England and Wales.[[cite:sjc-ts-stdavid]]",
        "One gift to the new church was very old indeed. George Grant Francis, the Swansea historian and antiquary, gave it a window of medieval glass showing the Resurrection.[[cite:sjc-ts-stdavid]] So the first Catholic church of the industrial town already held a piece of the Catholic Wales of the Middle Ages.",
        "Father Kavanagh died in October 1856, worn out by his years of work. He was followed by the Reverend Peter Lewis, who served Swansea for seventeen years, and it was Father Lewis who built the school, the convent and the first church at Greenhill.[[cite:sjc-ts-stdavid,sjc-ts]] St David’s itself was made larger in 1864 by the architect Benjamin Bucknall, and when the Benedictines came in 1873 it became their missionary priory, the mother church from which St Joseph’s grew.[[cite:sjc-ts-stdavid]]",
        "## Father Kavanagh and Father Lewis",
        "Father Kavanagh began working among the people of Greenhill, and his successor, Father Lewis, raised money for a "
        "school, a convent and a simple church.[[cite:sjc-ts]] The convent was finished in 1863, and from the very first it "
        "was the home of the Ursuline sisters, beside the school. The little church was opened in 1866, "
        "on the ground where the parish and cathedral hall stands now.[[cite:sjc-ts]]",
        "## The Benedictines Come",
        "In 1873 the Catholic mission of Swansea was given to the Benedictine order, and St Joseph’s became a mission of its own, "
        "with Canon W. J. Richards, a Benedictine monk, as its priest.[[cite:sjc-ts]] He was not impressed by what he found. "
        "Years later he remembered it: ‘I found Greenhill a new working men’s district, still in the process of formation, on "
        "whose bleak and bare hillside, where roads and streets had yet to be made, had been dumped down by Fr Lewis, Catholic "
        "buildings consisting of church, convent and schools’.[[cite:sjc-ts]]",
        "The church, he went on, was plain, with rubble walls, with no sanctuary or sacristy, ‘and with nothing distinctive of a "
        "church but the cross that crowned it’.[[cite:sjc-ts]] I think he was a little hard on Father Lewis, who had done so "
        "much with so little. But Canon Richards wanted something greater for his people, and he set out to raise the money "
        "for it.",
        "## Peter Paul Pugin",
        "For his architect he chose Peter Paul Pugin, of the London firm of Pugin and Pugin, who was then also working for the "
        "Benedictines at Belmont Abbey, across the border near Hereford.[[cite:sjc-ts]] The firm had been founded by the "
        "family of Augustus Welby Pugin, the great master of the Gothic revival, and in the same years it was building St "
        "David’s new church in Cardiff.[[cite:crc-ts]]",
        "The church was begun in 1886. It was built on the site of an old pond, and so it needed deep foundations.[[cite:sjc-ts]] "
        "Cadw records that it cost £10,000.[[cite:sjc-cadw]] It was built in the Decorated style, of coursed stone with "
        "dressings of pale Bath stone, and the piers of its nave are of red Dumfries sandstone from the south of Scotland.[[cite:sjc-cadw,sjc-ts]] "
        "A house for the priests was built at the same time, linked to the sanctuary by a short cloister.[[cite:sjc-ts]]",
        "## Opened in 1888",
        "Bishop Hedley opened the new church on 25 November 1888.[[cite:sjc-ts]] Lord Petre gave the organ, and the Stations of "
        "the Cross were made in Antwerp.[[cite:sjc-ts]] Year by year the church was made richer, with furnishings by Boulton of "
        "Cheltenham and by Hardman and Pippet of Birmingham.[[cite:sjc-ts]] In 1899 the underside of the organ gallery was "
        "closed in with a timber screen.[[cite:sjc-ts]]",
        "In 1907 Hardman and Pippet painted an elaborate scheme of decoration, and the stone and marble pulpit was put in the "
        "same year.[[cite:sjc-ts]] Most of the painting has gone now, but the ceiling of the sanctuary still keeps its rich "
        "colours.[[cite:sjc-ts]]",
        "## One Bishop, Two Churches",
        "St Joseph’s has a twin in Cardiff. The same architects, Pugin and Pugin, designed the new church of St David in Charles Street, and the same bishop, John Cuthbert Hedley, opened it on 24 May 1887, eighteen months before he came to Greenhill.[[cite:crc-ts,sjc-ts]] Cardiff’s church cost a little over £11,000, and St Joseph’s about £10,000.[[cite:crc-ts,sjc-cadw]] Peter Paul Pugin was working at the same time for the Benedictines at Belmont, near Hereford, so the monks of Swansea already knew his work.[[cite:sjc-ts]]",
        "Today the two churches are partners once more. They have shared one bishop since April 2022, and since 12 September 2024 St David’s in Cardiff and St Joseph’s in Swansea have been the two cathedrals of one united archdiocese, Cardiff-Menevia, built by the same hands within a year and a half of each other.[[cite:vat-cm,sjc-ts]] I find that a happy ending to the story that Lady Eyre began with her gift to both towns.",
        "## Consecrated in 1919",
        "On 7 December 1919 the church was consecrated. On the same day a memorial cross was unveiled to the men of the parish "
        "who had died in the First World War, the gift of the sisters of St Mary’s Convent in Greenhill.[[cite:sjc-ts]] It "
        "still stands, tall and grey, at the west end of the churchyard.[[cite:sjc-cadw]] The baptistery was finished at about "
        "the same time.[[cite:sjc-ts]]",
        "The Benedictines served St Joseph’s until 1932, nearly sixty years after Canon Richards first came, and then the parish "
        "passed to the diocese of Cardiff.[[cite:sjc-ts]]",
        "## A Cathedral for Menevia",
        "When the Catholic dioceses of Wales were redrawn and the diocese of Wrexham was made for the north, St Joseph’s became "
        "the cathedral of the diocese of Menevia, which takes its name from the old Latin name of St Davids.[[cite:sjc-ts,wrc-ts]] "
        "So the church on Greenhill became the mother church of the Catholics of west Wales.[[cite:sjc-ts]]",
        "In the 1980s the sanctuary was reordered. The high altar was taken away from its reredos and brought forward, the "
        "tabernacle was moved to a new chapel of the Blessed Sacrament in the old Lady Chapel, and the bishop’s chair was set in "
        "the centre where the high altar had stood.[[cite:sjc-ts]] On 27 April 2022 Pope Francis named Mark O’Toole "
        "Archbishop of Cardiff and Bishop of Menevia together, so that the two came under one bishop. On 12 September 2024 they "
        "were formally united as the Archdiocese of Cardiff-Menevia, and St Joseph’s became its co-cathedral, alongside St "
        "David’s in Cardiff.[[cite:vat-cm,sjc-ts]] The two churches that Lady Eyre’s gift helped to begin, in Swansea and in Cardiff, "
        "are now joined in one archdiocese.",
        "## The Outside",
        "The church is not turned to the east. Its altar end lies to the south, and its west front faces up the street.[[cite:sjc-ts]] "
        "That front has a four-light window with Geometric tracery under a gable topped with a finial, and twin pointed "
        "doorways with carved tracery over the doors, with a figure of St Joseph standing in a canopied niche.[[cite:sjc-cadw]] "
        "Beside it a many-sided turret carries an openwork timber bellcote and a little spire.[[cite:sjc-cadw]]",
        "Along the street side the clerestory has three-light windows between buttresses, and the aisles have triple lancets. At "
        "the far end, the side chapel has a round wheel window, and the presbytery is joined on to the east end.[[cite:sjc-cadw]]",
        "## The Inside",
        "Inside, the church is tall and bright. The nave has an arcade of six bays, with pointed arches resting on short, thick "
        "eight-sided piers of red Dumfries stone, set on tall bases of Bath stone.[[cite:sjc-ts]] At the west end a timber organ "
        "gallery runs right across the church.[[cite:sjc-ts]]",
        "Look up and you will see the timber roof. Its main beams come down the clerestory walls as posts, then as shafts of "
        "stone, and they rest on carved stone angels playing music, set between the arches.[[cite:sjc-ts]] The aisles have "
        "patterned mosaic dados along their walls.[[cite:sjc-ts]]",
        "The tall sanctuary arch rests on canopied niches with figures of the Virgin Mary and St Joseph. Beyond it, under the "
        "painted ceiling, the old reredos still stands, with its tracery and statues of St Michael and St Gabriel under "
        "canopies.[[cite:sjc-ts]] The side chapels keep their alabaster altar rails, altars and reredoses, and the small "
        "eight-sided font now stands in the south-east side chapel.[[cite:sjc-ts]]",
        "## The Glass",
        "Most of the windows are of clear glass, which is why the church is so full of light. But the windows of the sanctuary "
        "have figures in stained glass of the late nineteenth century, said to be by Hardman of Birmingham.[[cite:sjc-ts]] In "
        "the south aisle is a newer treasure, a window of three lights showing the Last Supper, made in 1988 by Catrin Jones.[[cite:sjc-ts]] It is good to find glass of our own time among the Victorian work of the old masters.",
        "## Visiting the Cathedral",
        "The cathedral stands in Convent Street, Greenhill, with its walled churchyard and its war memorial cross at the west "
        "end.[[cite:sjc-cadw]] Stand first in the street and look across the valley to the Hafod, as Canon Richards must have "
        "done when he first climbed the bare hillside.[[cite:sjc-cadw,sjc-ts]] Then go in by one of the twin west doors, under "
        "the statue of St Joseph.",
        "Walk up the nave between the red piers, look up at the angels under the roof, and come to the sanctuary arch with its "
        "figures of Mary and Joseph. Then find the side chapels with their alabaster altars, and Catrin Jones’s Last Supper in "
        "the south aisle.[[cite:sjc-ts]]",
        "From a plain church on a bare hillside to the cathedral of west Wales, St Joseph’s has grown with the people of "
        "Greenhill. Monks built it, sisters taught beside it and the families of the copper town filled it, and it still looks "
        "out over the valley where they worked.",
        "-> place-cardiff-rc-cathedral.html | St David’s Cathedral, Cardiff, its partner cathedral",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Yn uchel ar lethr Greenhill yn Abertawe, a’i hochr hir at y stryd a’i meindwr yn edrych dros y cwm at yr Hafod, saif "
        "Eglwys Gadeiriol Sant Joseff. Fe’i codwyd gan fynaich Benedictaidd i ardal newydd o bobl weithgar, a heddiw hi yw "
        "cyd-eglwys gadeiriol Catholigion de a gorllewin Cymru. Ei hanes hi yw hanes sut y daeth y ffydd Gatholig yn ôl ymhlith "
        "Cymry’r trefi diwydiannol.[[cite:sjc-cadw,sjc-ts]]",
        "|| Codwyd | 1886–1888, gan Pugin a Pugin[[cite:sjc-cadw,sjc-ts]]",
        "|| Agorwyd | 25 Tachwedd 1888, gan yr Esgob Hedley[[cite:sjc-ts]]",
        "|| Cysegrwyd | 7 Rhagfyr 1919[[cite:sjc-ts]]",
        "|| Eglwys gadeiriol | Esgobaeth Mynyw; cyd-eglwys gadeiriol Caerdydd-Mynyw ers 12 Medi 2024[[cite:vat-cm]]",
        "## Abertawe a Dewi Sant",
        "Enwyd eglwys Gatholig gyntaf Abertawe fodern ar ôl nawddsant Cymru. Rhoddodd y Fonesig Catherine Eyre o Gaerfaddon £3,000 "
        "at eglwysi yn Abertawe a Chaerdydd, ar un amod, bod y ddwy’n cael eu cysegru i Ddewi Sant.[[cite:crc-ts]] Codwyd Dewi Sant "
        "yng nghanol Abertawe gan y Tad Charles Kavanagh, ac roedd llethr cyfan Greenhill ar y dechrau’n rhan o’i chenhadaeth.[[cite:sjc-ts]]",
        "Abertawe bryd hynny oedd canolfan fawr toddi copr, a elwid yn Copperopolis.[[cite:ref-copperopolis,g13-swansea-hafod]] "
        "Dringai strydoedd newydd o dai gweithwyr y llethrau uwchben ei gweithfeydd, ac roedd Greenhill yn un o’r ardaloedd newydd hynny, yn edrych dros y cwm at yr Hafod, lle "
        "saif eglwys Sant Ioan gyferbyn â Sant Joseff hyd heddiw.[[cite:sjc-cadw,sjc-ts]]",
        "## Copperopolis",
        "Tyfodd Abertawe’n fawr ar gopr. Rhoddai aber afon Tawe harbwr naturiol iddi, mordaith fer o fwyngloddiau Cernyw, ac roedd y glo yr oedd ei angen mewn symiau enfawr i fwyndoddi wrth law.[[cite:k8-copper-geo]] Âi copr Abertawe i botiau a sosbenni, ceblau a gwifrau, ac i orchuddio cyrff llongau, llongau’r Llynges Frenhinol yn eu plith, a thrinai’r dref sinc, tun, aur ac arian hefyd.[[cite:k8-copper-geo]] Gwaith yr Hafod, ar draws y cwm o Greenhill, oedd calon y cyfan.[[cite:g13-swansea-hafod]] Y dynion a weithiai’r ffwrneisi hynny, a’u teuluoedd, oedd y bobl y codwyd eglwysi Catholig Abertawe ar eu cyfer.",
        "## Capel Mewn Stabl",
        "Cyn bod eglwys o gwbl, roedd stabl. Agorodd capel Catholig cyntaf Abertawe fodern yn 1810 mewn stabl yn Stryd Nelson, wedi’i haddasu ar gyfer addoli, a thalwyd rhan o’r gost gan Mrs Fitzherbert.[[cite:sjc-ts-stdavid]] Ei offeiriad oedd Ffrancwr, yr Abbé Albert Sejan, un o’r offeiriaid niferus a ffodd rhag y Chwyldro yn Ffrainc, a dywedid iddo fod yn gaplan i’r Brenin Louis XVI.[[cite:sjc-ts-stdavid]] Rwy’n hoffi meddwl amdano, dyn a fu’n gwasanaethu yn llys Versailles, yn dweud yr Offeren i lond llaw o bobl ymysg mwg y gweithfeydd copr.",
        "## Taith Hir y Tad Kavanagh",
        "Yn 1839 daeth y Tad Charles Kavanagh i Abertawe o Gasnewydd.[[cite:sjc-ts-stdavid]] Nid un dref oedd ei genhadaeth ond darn cyfan o’r arfordir: yn ogystal ag Abertawe roedd yn cynnwys Aberafan, Castell-nedd a Llanelli, a theithiai rhyngddynt i gyrraedd teuluoedd Catholig gwasgaredig y gweithfeydd a’r dociau.[[cite:sjc-ts-stdavid]]",
        "Wedi’r Newyn mawr yn Iwerddon yn 1846, daeth llawer o deuluoedd o Iwerddon i Abertawe i chwilio am waith, a thyfodd y gynulleidfa fach yn gyflym.[[cite:sjc-ts-stdavid]] Pan drawodd y colera’r dref yn 1849, aeth y Tad Kavanagh ymhlith y cleifion a’r rhai oedd yn marw, gan ofalu amdanynt beth bynnag eu ffydd.[[cite:sjc-ts-stdavid]] Fe’i cofir fel offeiriad dewr a diflino.",
        "## Agor Dewi Sant yn 1847",
        "Gyda rhodd y Fonesig Eyre, adeiladodd y Tad Kavanagh eglwys Dewi Sant. Fe’i hagorwyd ar 8 Medi 1847, a chostiodd £1,300.[[cite:sjc-ts-stdavid,crc-ts]] Y pensaer oedd Charles Hansom, a phregethwyd y bregeth yn yr agoriad gan Dr Ullathorne, y Benedictiad a oedd bryd hynny’n brif esgob Catholig gorllewin Lloegr a Chymru.[[cite:sjc-ts-stdavid]]",
        "Roedd un rhodd i’r eglwys newydd yn hen iawn. Rhoddodd George Grant Francis, hanesydd a hynafiaethydd Abertawe, ffenestr o wydr canoloesol yn dangos yr Atgyfodiad.[[cite:sjc-ts-stdavid]] Felly roedd eglwys Gatholig gyntaf y dref ddiwydiannol eisoes yn dal darn o Gymru Gatholig yr Oesoedd Canol.",
        "Bu farw’r Tad Kavanagh ym mis Hydref 1856, wedi blino’n lân ar ôl ei flynyddoedd o waith. Fe’i dilynwyd gan y Parchedig Peter Lewis, a wasanaethodd Abertawe am ddwy flynedd ar bymtheg, a’r Tad Lewis a adeiladodd yr ysgol, y cwfaint a’r eglwys gyntaf yn Greenhill.[[cite:sjc-ts-stdavid,sjc-ts]] Helaethwyd Dewi Sant ei hun yn 1864 gan y pensaer Benjamin Bucknall, a phan ddaeth y Benedictiaid yn 1873 daeth yn briordy cenhadol iddynt, y fam-eglwys y tyfodd Sant Joseff ohoni.[[cite:sjc-ts-stdavid]]",
        "## Y Tad Kavanagh a’r Tad Lewis",
        "Dechreuodd y Tad Kavanagh weithio ymhlith pobl Greenhill, a chododd ei olynydd, y Tad Lewis, arian at ysgol, cwfaint ac "
        "eglwys syml.[[cite:sjc-ts]] Gorffennwyd y cwfaint yn 1863, ac o’r dechrau un bu’n gartref i’r chwiorydd Wrswlaidd, wrth ymyl yr ysgol. Agorwyd yr eglwys fach yn 1866, ar y tir lle saif neuadd y plwyf a’r eglwys gadeiriol yn awr.[[cite:sjc-ts]]",
        "## Y Benedictiaid yn Dod",
        "Yn 1873 rhoddwyd cenhadaeth Gatholig Abertawe i urdd y Benedictiaid, a daeth Sant Joseff yn genhadaeth ar ei phen ei hun, "
        "gyda’r Canon W. J. Richards, mynach Benedictaidd, yn offeiriad.[[cite:sjc-ts]] Nid oedd yr hyn a gafodd yn creu argraff "
        "arno. Flynyddoedd wedyn cofiodd: ‘Cefais Greenhill yn ardal newydd i weithwyr, yn dal i gael ei ffurfio, ac ar ei llethr "
        "llwm a moel, lle nad oedd ffyrdd a strydoedd wedi’u gwneud eto, roedd y Tad Lewis wedi gollwng adeiladau Catholig, sef "
        "eglwys, cwfaint ac ysgolion’.[[cite:sjc-ts]]",
        "Roedd yr eglwys, meddai, yn blaen, gyda muriau rwbel, heb gysegr na festri, ‘a heb ddim i ddangos ei bod yn eglwys ond y "
        "groes a’i coronai’.[[cite:sjc-ts]] Credaf ei fod braidd yn llym ar y Tad Lewis, a wnaeth gymaint â chyn lleied. Ond roedd y "
        "Canon Richards am gael rhywbeth mwy i’w bobl, ac aeth ati i godi’r arian.",
        "## Peter Paul Pugin",
        "Yn bensaer dewisodd Peter Paul Pugin, o gwmni Pugin a Pugin yn Llundain, a oedd hefyd yn gweithio bryd hynny i’r Benedictiaid "
        "yn Abaty Belmont, dros y ffin ger Henffordd.[[cite:sjc-ts]] Sefydlwyd y cwmni gan deulu Augustus Welby Pugin, meistr mawr yr "
        "adfywiad Gothig, ac yn yr un blynyddoedd roedd yn codi eglwys newydd Dewi Sant yng Nghaerdydd.[[cite:crc-ts]]",
        "Dechreuwyd yr eglwys yn 1886. Fe’i codwyd ar safle hen bwll, ac felly roedd angen sylfeini dwfn arni.[[cite:sjc-ts]] Cofnoda "
        "Cadw iddi gostio £10,000.[[cite:sjc-cadw]] Fe’i codwyd yn yr arddull Addurnedig, o garreg mewn cyrsiau gyda chonglfeini o "
        "garreg olau Caerfaddon, ac mae pileri ei chorff o dywodfaen coch Dumfries o dde’r Alban.[[cite:sjc-cadw,sjc-ts]] Codwyd tŷ i’r "
        "offeiriaid yr un pryd, wedi’i gysylltu â’r cysegr gan glwystr byr.[[cite:sjc-ts]]",
        "## Ei Hagor yn 1888",
        "Agorodd yr Esgob Hedley yr eglwys newydd ar 25 Tachwedd 1888.[[cite:sjc-ts]] Rhoddodd yr Arglwydd Petre yr organ, a gwnaed "
        "Gorsafoedd y Groes yn Antwerp.[[cite:sjc-ts]] Flwyddyn ar ôl blwyddyn cyfoethogwyd yr eglwys, gyda chelfi gan Boulton o "
        "Cheltenham a chan Hardman a Pippet o Birmingham.[[cite:sjc-ts]] Yn 1899 caewyd ochr isaf oriel yr organ â sgrin bren.[[cite:sjc-ts]]",
        "Yn 1907 paentiodd Hardman a Pippet gynllun addurno cywrain, a gosodwyd y pulpud carreg a marmor yr un flwyddyn.[[cite:sjc-ts]] "
        "Mae’r rhan fwyaf o’r paentio wedi mynd erbyn hyn, ond mae nenfwd y cysegr yn dal i gadw’i liwiau cyfoethog.[[cite:sjc-ts]]",
        "## Un Esgob, Dwy Eglwys",
        "Mae gan Sant Joseff efaill yng Nghaerdydd. Yr un penseiri, Pugin a Pugin, a gynlluniodd eglwys newydd Dewi Sant yn Stryd Charles, a’r un esgob, John Cuthbert Hedley, a’i hagorodd ar 24 Mai 1887, ddeunaw mis cyn iddo ddod i Greenhill.[[cite:crc-ts,sjc-ts]] Costiodd eglwys Caerdydd ychydig dros £11,000, a Sant Joseff tua £10,000.[[cite:crc-ts,sjc-cadw]] Roedd Peter Paul Pugin yn gweithio ar yr un pryd i’r Benedictiaid ym Melmont, ger Henffordd, felly roedd mynaich Abertawe eisoes yn adnabod ei waith.[[cite:sjc-ts]]",
        "Heddiw mae’r ddwy eglwys yn bartneriaid unwaith eto. Maen nhw wedi rhannu un esgob ers Ebrill 2022, ac ers 12 Medi 2024 Dewi Sant yng Nghaerdydd a Sant Joseff yn Abertawe yw dwy eglwys gadeiriol un archesgobaeth unedig, Caerdydd-Mynyw, wedi’u codi gan yr un dwylo o fewn blwyddyn a hanner i’w gilydd.[[cite:vat-cm,sjc-ts]] Rwy’n gweld hynny’n ddiweddglo hapus i’r stori a ddechreuodd y Fonesig Eyre gyda’i rhodd i’r ddwy dref.",
        "## Ei Chysegru yn 1919",
        "Ar 7 Rhagfyr 1919 cysegrwyd yr eglwys. Ar yr un dydd dadorchuddiwyd croes goffa i ddynion y plwyf a fu farw yn y Rhyfel Byd "
        "Cyntaf, rhodd chwiorydd Cwfaint y Santes Fair yn Greenhill.[[cite:sjc-ts]] Mae’n dal i sefyll, yn uchel a llwyd, ym mhen "
        "gorllewinol y fynwent.[[cite:sjc-cadw]] Gorffennwyd y fedyddfa tua’r un pryd.[[cite:sjc-ts]]",
        "Bu’r Benedictiaid yn gwasanaethu Sant Joseff hyd 1932, bron i drigain mlynedd wedi i’r Canon Richards ddod gyntaf, ac yna "
        "aeth y plwyf i esgobaeth Caerdydd.[[cite:sjc-ts]]",
        "## Eglwys Gadeiriol i Fynyw",
        "Pan dynnwyd ffiniau esgobaethau Catholig Cymru eto a chreu esgobaeth Wrecsam i’r gogledd, daeth Sant Joseff yn eglwys "
        "gadeiriol esgobaeth Mynyw, sy’n cymryd ei henw o hen enw Lladin Tyddewi.[[cite:sjc-ts,wrc-ts]] Felly daeth yr eglwys ar "
        "Greenhill yn fam eglwys Catholigion gorllewin Cymru.[[cite:sjc-ts]]",
        "Yn y 1980au ad-drefnwyd y cysegr. Tynnwyd yr allor fawr oddi wrth ei reredos a’i dwyn ymlaen, symudwyd y tabernacl i gapel "
        "newydd y Sacrament Bendigaid yn yr hen Gapel Mair, a gosodwyd cadair yr esgob yn y canol lle safai’r allor fawr.[[cite:sjc-ts]] "
        "Ar 27 Ebrill 2022 enwodd y Pab Ffransis Mark O’Toole yn Archesgob Caerdydd ac yn Esgob Mynyw ar yr un pryd, fel y daeth y ddwy "
        "dan un esgob. Ar 12 Medi 2024 fe’u hunwyd yn ffurfiol yn Archesgobaeth Caerdydd-Mynyw, a daeth Sant Joseff yn "
        "gyd-eglwys gadeiriol iddi, ochr yn ochr â Dewi Sant yng Nghaerdydd.[[cite:vat-cm,sjc-ts]] Mae’r ddwy eglwys y bu rhodd y Fonesig "
        "Eyre yn help i’w dechrau, yn Abertawe ac yng Nghaerdydd, yn awr ynghyd mewn un archesgobaeth.",
        "## Y Tu Allan",
        "Nid yw’r eglwys wedi’i throi tua’r dwyrain. Mae pen yr allor tua’r de, a’i ffrynt gorllewinol yn wynebu i fyny’r stryd.[[cite:sjc-ts]] "
        "Mae gan y ffrynt hwnnw ffenestr o bedwar cwarel gyda thresi Geometrig dan dalcen â fflurben, a dau ddrws pigfain gyda thresi "
        "cerfiedig dros y drysau, gyda ffigwr o Sant Joseff yn sefyll mewn cilfach dan ganopi.[[cite:sjc-cadw]] Wrth ei ymyl mae tyred "
        "amlochrog yn cario clochdy pren agored a meindwr bach.[[cite:sjc-cadw]]",
        "Ar hyd ochr y stryd mae gan y llofft olau ffenestri tri chwarel rhwng bwtresi, ac mae gan yr eiliau ffenestri meinion "
        "triphlyg. Yn y pen pellaf, mae gan y capel ochr ffenestr olwyn gron, ac mae tŷ’r offeiriad ynghlwm wrth y pen dwyreiniol.[[cite:sjc-cadw]]",
        "## Y Tu Mewn",
        "Y tu mewn, mae’r eglwys yn uchel ac yn olau. Mae gan y corff arcêd o chwe chilfach, gyda bwâu pigfain yn gorffwys ar bileri "
        "byr, trwchus, wythochrog o garreg goch Dumfries, ar sylfeini uchel o garreg Caerfaddon.[[cite:sjc-ts]] Yn y pen gorllewinol "
        "mae oriel organ bren yn rhedeg ar draws yr eglwys gyfan.[[cite:sjc-ts]]",
        "Edrychwch i fyny a gwelwch y to pren. Mae ei brif drawstiau’n dod i lawr muriau’r llofft olau fel pyst, yna fel siafftiau "
        "carreg, ac yn gorffwys ar angylion carreg cerfiedig yn canu offerynnau, wedi’u gosod rhwng y bwâu.[[cite:sjc-ts]] Mae gan yr "
        "eiliau ddados mosaig patrymog ar hyd eu muriau.[[cite:sjc-ts]]",
        "Mae bwa uchel y cysegr yn gorffwys ar gilfachau dan ganopi gyda ffigurau o’r Forwyn Fair a Sant Joseff. Y tu hwnt iddo, dan y "
        "nenfwd paentiedig, mae’r hen reredos yn dal i sefyll, gyda’i thresi a cherfluniau o Sant Mihangel a Sant Gabriel dan "
        "ganopïau.[[cite:sjc-ts]] Mae’r capeli ochr yn cadw’u rheiliau allor alabastr, eu hallorau a’u reredosau, ac mae’r bedyddfaen "
        "bach wythochrog yn sefyll yn awr yn y capel ochr de-ddwyreiniol.[[cite:sjc-ts]]",
        "## Y Gwydr",
        "Gwydr clir sydd yn y rhan fwyaf o’r ffenestri, a dyna pam mae’r eglwys mor llawn o oleuni. Ond mae gan ffenestri’r cysegr "
        "ffigurau mewn gwydr lliw o ddiwedd y bedwaredd ganrif ar bymtheg, y dywedir eu bod gan Hardman o Birmingham.[[cite:sjc-ts]] "
        "Yn yr eil ddeheuol mae trysor mwy newydd, ffenestr o dri chwarel yn dangos y Swper Olaf, a wnaed yn 1988 gan Catrin Jones.[[cite:sjc-ts]] "
        "Mae’n dda cael gwydr o’n hoes ni ymhlith gwaith Fictoraidd yr hen feistri.",
        "## Ymweld â’r Eglwys Gadeiriol",
        "Saif yr eglwys gadeiriol yn Convent Street, Greenhill, gyda’i mynwent gaerog a’i chroes goffa ryfel yn y pen gorllewinol.[[cite:sjc-cadw]] "
        "Safwch yn gyntaf yn y stryd ac edrych dros y cwm at yr Hafod, fel y mae’n rhaid bod y Canon Richards wedi’i wneud pan "
        "ddringodd y llethr moel gyntaf.[[cite:sjc-cadw,sjc-ts]] Yna ewch i mewn drwy un o’r ddau ddrws gorllewinol, dan gerflun Sant Joseff.",
        "Cerddwch i fyny corff yr eglwys rhwng y pileri coch, edrychwch i fyny ar yr angylion dan y to, a dewch at fwa’r cysegr gyda’i "
        "ffigurau o Fair a Joseff. Yna chwiliwch am y capeli ochr gyda’u hallorau alabastr, a Swper Olaf Catrin Jones yn yr eil ddeheuol.[[cite:sjc-ts]]",
        "O eglwys blaen ar lethr moel i eglwys gadeiriol gorllewin Cymru, mae Sant Joseff wedi tyfu gyda phobl Greenhill. Mynaich a’i "
        "cododd, chwiorydd a fu’n dysgu wrth ei hymyl a theuluoedd y dref gopr a’i llenwodd, ac mae’n dal i edrych allan dros y cwm "
        "lle buont yn gweithio.",
        "-> place-cardiff-rc-cathedral.html | Eglwys Gadeiriol Dewi Sant, Caerdydd, ei chymar",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
