"""Eglwys Gadeiriol Mair Ofidus, Wrecsam, the Cathedral of Our Lady of Sorrows, Wrexham: a new ten-minute page, the
second of the Catholic cathedrals (Ifan, 27 and 28 November 2026: "add all the cathedrals, abbeys, and churches in
Wales"; 28 Nov "Do them all"). Same format as src/place_long.py; the place id is "wrexham-rc-cathedral".

New sources, prefix wrc-: Cadw's full listed-building reports 1801 (the cathedral) and 1802 (its wall and gates), and the
Taking Stock report (all read 30 Nov 2026). Richard Gwyn from the Dictionary of Welsh Biography (pt-gwyn-dwb). House
rules (EDITORIAL.md): Richard Gwyn told proudly, the voice is "I", never "Celts"."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["wrc-cadw"] = src(
    "Cadw listed building 1801", "Adeilad rhestredig Cadw 1801", "Roman Catholic Cathedral of St Mary, Wrexham (listed building 1801), full report",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "Built in 1857 at the expense of Richard Thompson, ironmaster and colliery owner, to designs of E. W. Pugin; made the "
    "pro-cathedral of the diocese of Menevia in 1907; coursed and squared stone with slate roofs; a south-west tower and "
    "broach spire with lucarnes and projecting bands, a nave with two lean-to aisles, rose windows as clerestory lights and "
    "a lower chancel; late thirteenth-century style; a five-light west window above a doorway flanked by pinnacled niches; "
    "a massive trefoiled east window made of a rose window above a band of quatrefoil lights; inside, an Early English "
    "arcade of four bays, a western gallery, a wagon roof, painted figures of angels on a gilded ground over the chancel "
    "arch, memorial windows in the aisles and the effigy of Ellen Thompson (died 1854) on an arched tomb-chest.",
    "Fe’i codwyd yn 1857 ar gost Richard Thompson, meistr haearn a pherchennog glofeydd, ar gynlluniau E. W. Pugin; fe’i "
    "gwnaed yn eglwys gadeiriol dros dro esgobaeth Mynyw yn 1907; carreg sgwâr mewn cyrsiau gyda thoeau llechi; tŵr de-orllewinol "
    "a meindwr gyda ffenestri bach a bandiau ymwthiol, corff gyda dwy eil ar ogwydd, ffenestri rhosod yn olau’r llofft a "
    "changell is; arddull diwedd y drydedd ganrif ar ddeg; ffenestr orllewinol o bum cwarel uwchben drws rhwng cilfachau "
    "pinaclog; ffenestr ddwyreiniol enfawr dair-deilen o ffenestr rosod uwchben rhes o gwarelau pedair-deilen; y tu mewn, arcêd "
    "Seisnig Gynnar o bedair cilfach, oriel orllewinol, to casgen, ffigurau o angylion wedi’u paentio ar gefndir aur dros fwa’r "
    "gangell, ffenestri coffa yn yr eiliau a delw Ellen Thompson (bu farw 1854) ar gist fedd fwaog.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1801")

CITES["wrc-cadw-wall"] = src(
    "Cadw listed building 1802", "Adeilad rhestredig Cadw 1802", "Boundary wall and gates to the Roman Catholic Cathedral, Wrexham (listed building 1802)",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "Probably part of the first plans for the church site, and so probably by E. W. Pugin in 1857; a rubble wall with steep "
    "copings and gate piers bearing cast-iron lamp standards; a rare survivor of Victorian Gothic street furniture.",
    "Rhan o gynlluniau cyntaf safle’r eglwys mae’n debyg, ac felly gan E. W. Pugin yn 1857 mae’n debyg; mur rwbel gyda "
    "chopinau serth a philerau giât yn dal pyst lampau haearn bwrw; goroeswr prin o gelfi stryd Gothig Fictoraidd.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1802")

CITES["wrc-ts"] = src(
    "Taking Stock", "Taking Stock", "Wrexham: Cathedral Church of Our Lady of Sorrows, Regent Street",
    "Taking Stock: Catholic Churches of England and Wales (Catholic Bishops’ Conference and Architectural History Practice)",
    "Taking Stock: Eglwysi Catholig Cymru a Lloegr (Cynhadledd yr Esgobion Catholig ac Architectural History Practice)",
    "From 1898 the pro-cathedral of the diocese of Menevia and since 1987 the cathedral of the diocese of Wrexham; built in "
    "1857, an early work of E. W. Pugin, then 23, in the late thirteenth-century style favoured by his father A. W. N. "
    "Pugin; its tower and broach spire has been rebuilt twice, in the early twentieth century and in 2007, because of mining "
    "subsidence; the shrine of St Richard Gwyn, executed on 15 October 1584 and canonised by Pope Paul VI in 1970 among the "
    "Forty Martyrs of England and Wales, is in the Lady Chapel, with a pilgrimage each year on the Sunday nearest his death; "
    "Mass was said in Wrexham from 1824 by the Rev. John Briggs of Chester, first in a house in Market Street and then in "
    "Cutler’s Entry; in 1828 Richard Thompson, of a family of ironmasters from Wigan, built a chapel in King Street, and later "
    "paid for the present church, with £100 a year and £100 for Stations of the Cross; the church is of stone from Minera; "
    "Bishop Francis Mostyn consecrated it as pro-cathedral on 7 March 1907; in 1957 and 1966 Frederick Roberts of Mold added "
    "a porch, sacristies and the north cloister and reordered the sanctuary; the high altar of 1959 holds relics of St Sixtus "
    "and St Lucy; four painted and gilded panels of angels playing music survive from Pugin’s sanctuary; the stone ambo by "
    "Peter Paul Pugin came from Great Malvern in 2007; the east window, in memory of Sir Thomas Ffrench (died 1892), has a "
    "Pietà among Welsh saints, apostles and archangels; the nave glass is by Hardman; the Stations of 1906 are painted on "
    "linen on copper; in the cloister is the tomb of Ellen Thompson, who died of cholera in 1854, with an effigy in medieval "
    "dress, and the arms of the bishops of Menevia from 1898 to 1987.",
    "O 1898 eglwys gadeiriol dros dro esgobaeth Mynyw ac ers 1987 eglwys gadeiriol esgobaeth Wrecsam; fe’i codwyd yn 1857, un o "
    "weithiau cynnar E. W. Pugin, yn 23 oed, yn arddull diwedd y drydedd ganrif ar ddeg a hoffai ei dad A. W. N. Pugin; "
    "ailgodwyd ei thŵr a’i meindwr ddwywaith, ddechrau’r ugeinfed ganrif ac yn 2007, oherwydd ymsuddiant y pyllau glo; mae "
    "cysegrfa Sant Richard Gwyn, a ddienyddiwyd ar 15 Hydref 1584 ac a ganoneiddiwyd gan y Pab Pawl VI yn 1970 ymhlith Deugain "
    "Merthyr Cymru a Lloegr, yng Nghapel Mair, gyda phererindod bob blwyddyn ar y Sul agosaf at ei farw; dywedwyd yr Offeren yn "
    "Wrecsam o 1824 gan y Parch. John Briggs o Gaer, yn gyntaf mewn tŷ yn Market Street ac yna yn Cutler’s Entry; yn 1828 "
    "cododd Richard Thompson, o deulu o feistri haearn o Wigan, gapel yn King Street, ac yn ddiweddarach talodd am yr eglwys "
    "bresennol, gyda £100 y flwyddyn a £100 at Orsafoedd y Groes; mae’r eglwys o garreg o Fwynglawdd; cysegrodd yr Esgob Francis "
    "Mostyn hi’n eglwys gadeiriol dros dro ar 7 Mawrth 1907; yn 1957 a 1966 ychwanegodd Frederick Roberts o’r Wyddgrug borth, "
    "festrïoedd a’r clwystr gogleddol ac ad-drefnu’r cysegr; mae allor fawr 1959 yn dal creiriau Sant Sixtus a Santes Lucy; mae "
    "pedwar panel o angylion yn canu offerynnau, wedi’u paentio a’u goreuro, yn goroesi o gysegr Pugin; daeth yr ambo garreg gan "
    "Peter Paul Pugin o Great Malvern yn 2007; mae gan y ffenestr ddwyreiniol, er cof am Syr Thomas Ffrench (bu farw 1892), "
    "Bietà ymhlith saint Cymru, apostolion ac archangylion; Hardman a wnaeth wydr corff yr eglwys; mae Gorsafoedd 1906 wedi’u "
    "paentio ar liain ar gopr; yn y clwystr mae bedd Ellen Thompson, a fu farw o’r colera yn 1854, gyda delw mewn gwisg "
    "ganoloesol, ac arfau esgobion Mynyw o 1898 hyd 1987.",
    url="https://taking-stock.org.uk/?p=23360")

LONG["wrexham-rc-cathedral"] = dict(
    en=[
        "On Regent Street in Wrexham, behind an old Gothic wall with iron lamps on its gate piers, a stone spire rises over the "
        "town. It belongs to the Cathedral of Our Lady of Sorrows, Eglwys Gadeiriol Mair Ofidus, the mother church of the "
        "Catholics of north Wales. It was built by an ironmaster for the working people of the coalfield, and it keeps the "
        "shrine of Richard Gwyn, the Llanidloes schoolmaster executed at Wrexham in 1584 and later canonised among the Forty "
        "Martyrs of England and Wales.[[cite:wrc-cadw,wrc-cadw-wall,wrc-ts,pt-gwyn-dwb]]",
        "|| Built | 1857, by E. W. Pugin[[cite:wrc-cadw,wrc-ts]]",
        "|| Paid for by | Richard Thompson, ironmaster[[cite:wrc-cadw]]",
        "|| Cathedral | Pro-cathedral of Menevia from 1898; cathedral of Wrexham from 1987[[cite:wrc-ts]]",
        "|| Shrine | St Richard Gwyn, martyred at Wrexham in 1584[[cite:wrc-ts,pt-gwyn-dwb]]",
        "## Richard Gwyn of Llanidloes",
        "The story of this cathedral begins three hundred years before it was built, with a Welsh schoolmaster. Richard Gwyn was "
        "born at Llanidloes about 1537 and brought up a Protestant. He went first to Oxford and then to St John’s College, "
        "Cambridge, and in 1562 he left Cambridge and came home to Wales.[[cite:pt-gwyn-dwb]]",
        "He kept school in one place after another around Wrexham, and while he was at Overton he became a Catholic. From then "
        "on he had to move from place to place to keep out of the hands of the authorities. He was taken at Wrexham in 1579 "
        "but escaped, and was arrested a second time in July 1580.[[cite:pt-gwyn-dwb]]",
        "## The School in the Barn",
        "Gwyn came of a family that traced its line to Bleddyn, who ruled Powys in the eleventh century, and in English he was known as Richard White. At Cambridge he was kept chiefly by the Master of his college, Dr Bullock.[[cite:pt-gwyn-dwb,g27-nce-gwyn]] Back in Wales he won a name as a scholar of Cymraeg. He married Catherine, and they had six children.[[cite:pt-gwyn-dwb,g27-cathenc-gwyn]]",
        "Hard pressed for his faith, he later opened a school at Erbistock, on the Dee, while his family lived in an old barn. In 1579 he was recognised in Wrexham market place, but he escaped the next day and stayed free for a year and a half.[[cite:g27-nce-gwyn,pt-gwyn-dwb,g27-wrexhamhist-gwyn]]",
        "## Four Years in Prison",
        "For four years he was kept in prison. In those years he wrote poems in Cymraeg (Welsh), which he called carols, in "
        "defence of the Catholic faith, so that the schoolmaster of Llanidloes became one of the poets of his people too.[[cite:pt-gwyn-dwb]] "
        "He was convicted on 9 October 1584 and put to death at Wrexham on 15 October.[[cite:pt-gwyn-dwb,wrc-ts]] The Church of "
        "Rome regards him as its first martyr in Wales.[[cite:pt-gwyn-dwb]]",
        "## Four Years in Chains",
        "After he was taken again in July 1580, he was held in irons in Ruthin gaol and at Wrexham. For four years he was brought from one assize to the next and offered his life if he would take the queen as head of the Church, and each time he refused.[[cite:pt-gwyn-dwb,g24-rlhb-gwyn,g27-nce-gwyn,g27-cathenc-gwyn]] When he was carried in shackles into the church at Wrexham, he rattled his chains so that the minister could not be heard.[[cite:g24-rlhb-gwyn,g27-nce-gwyn]] Five of his carols and a funeral ode were found and printed in the years before 1912.[[cite:pt-gwyn-dwb,g27-cathenc-gwyn]]",
        "He was put to death in the Beast Market at Wrexham. He met his death bravely, telling the crowd, ‘Weep not for me, I do but pay the rent before the rent-day’, and his last words were in his own language: ‘Iesu, trugarha wrthyf!’, Jesus, have mercy on me.[[cite:pt-gwyn-dwb,g27-wrexhamhist-gwyn,g27-nce-gwyn]]",
        "He was declared Blessed on 15 December 1929. Each year Catholics walk in procession to the Beast Market in his memory, and the Catholic church of his home town, Llanidloes, bears his name.[[cite:g24-rlhb-gwyn,g27-wrexhamhist-gwyn,g27-llanidloes-church]]",
        "On 25 October 1970 Pope Paul VI made him a saint, among the Forty Martyrs of England and Wales.[[cite:wrc-ts]] His shrine is in the "
        "Lady Chapel of this cathedral, and each year, on the Sunday nearest the day of his death, a pilgrimage and a great "
        "celebration are held here in his honour.[[cite:wrc-ts]]",
        "## The Town of St Giles",
        "Wrexham was already an old town in Gwyn’s day. It appears in writing as Wristlesham in 1161, and it grew up before 1220, when the church of St Giles is known to have been built.[[cite:g24-cpat-wrexham]] The historian Derrick Pratt called it ‘a rare bird’, a town that grew up of itself among the Cymry rather than one planted beside a castle. By the early fourteenth century it was the market town at the heart of the lordship of Bromfield and Yale, and most of its people were Welsh.[[cite:g24-cpat-wrexham]]",
        "The great church of St Giles that Gwyn knew is mostly of the fifteenth and sixteenth centuries, and its splendid west tower was finished some time after 1520, only a lifetime before his death.[[cite:g24-cpat-wrexham]] Leland called Wrexham the only market town in Welsh Maelor.[[cite:g24-cpat-wrexham]] It was to this busy market town, with its fine church and its crowds, that the schoolmaster came, and in its market place that he was recognised and taken.",
        "## Mass Comes Back to Wrexham",
        "Long after Gwyn’s death, from 1824, the Reverend John "
        "Briggs came over from Chester to say Mass for the Catholics of the town. They met first in a house in Market Street "
        "and later in Cutler’s Entry.[[cite:wrc-ts]]",
        "Wrexham was by then a town of coal and iron, and among those who came to build its industry was the family of Richard "
        "Thompson, ironmasters from Wigan. In 1828 Thompson paid for a chapel in King Street.[[cite:wrc-ts]] When the "
        "congregation grew too big for it, he gave the money for a new church, with £100 a year to keep it and another £100 for a "
        "set of the Stations of the Cross.[[cite:wrc-ts,wrc-cadw]]",
        "## E. W. Pugin at Twenty-Three",
        "The architect was Edward Welby Pugin, son of Augustus Welby Pugin, the great master of the Gothic revival. He was "
        "appointed in 1857, at the age of twenty-three, to design the church and the priest’s house, and it was one of his "
        "earliest works.[[cite:wrc-ts]] He built it in the style of the late thirteenth century that his father loved best, "
        "of stone quarried at Minera in the hills above the town, with roofs of slate.[[cite:wrc-ts,wrc-cadw]]",
        "Pugin’s church had a nave with two aisles, a tower and spire at the south-west, a sanctuary, a Lady Chapel and a "
        "sacristy.[[cite:wrc-ts]] Cadw singles out the broach spire with its little gabled lucarnes, the row of round rose "
        "windows that light the clerestory, and the massive trefoil-shaped east window, made of a great rose above a band of "
        "smaller lights.[[cite:wrc-cadw]] Compared with his later churches, Taking Stock says, it is quiet in design, but its "
        "tower and spire make it a landmark of the whole town.[[cite:wrc-ts]]",
        "Even the wall around the churchyard is Pugin’s, most likely. Its gate piers still carry their cast-iron lamp standards, "
        "and Cadw counts it a rare survivor of Victorian Gothic street furniture.[[cite:wrc-cadw-wall]] The priest’s house "
        "beside the church, of brick with stone dressings, is his too, joined to the church by a covered way of stone.[[cite:wrc-ts]]",
        "## Ellen Thompson",
        "Three years before the church was built, Richard Thompson’s wife Ellen died of cholera, in 1854.[[cite:wrc-ts]] Her "
        "tomb stands in the church he built. It is an arched tomb-chest carved with reliefs, and on it lies her effigy in "
        "medieval dress.[[cite:wrc-cadw,wrc-ts]] It stood at first at the west end of the north aisle, and now lies in the north "
        "cloister.[[cite:wrc-ts]] I think there is something very tender in it: a church raised in grief as well as in faith.",
        "Her daughter, Lady Ffrench, later gave the great east window in memory of her own husband, Sir Thomas Ffrench, who died "
        "in 1892. At its centre is a Pietà, Mary holding her dead son, and around it are the saints of Wales, the apostles and "
        "the archangels.[[cite:wrc-ts]] So Our Lady of Sorrows looks down over the altar of the church that bears her name.",
        "## A Cathedral for Wales",
        "In 1898 Pope Leo XIII made a new diocese for Wales, the diocese of Menevia, the old Latin name of St Davids, and chose "
        "Wrexham for the bishop’s seat.[[cite:wrc-ts]] Bishop Francis Mostyn consecrated Our Lady of Sorrows as its "
        "pro-cathedral on 7 March 1907.[[cite:wrc-ts,wrc-cadw]] In the north cloister today hang the arms of all the bishops "
        "of Menevia from 1898 to 1987.[[cite:wrc-ts]]",
        "In 1987 the dioceses were drawn again. Wrexham became a diocese of its own for north Wales, and Our Lady of Sorrows "
        "became its cathedral.[[cite:wrc-ts]] So for nearly ninety years this one church in a coal town was the seat of "
        "the bishops of Menevia.",
        "## The Spire and the Mines",
        "Wrexham stands over old coal workings, and the ground beneath the cathedral has sunk with them. Its spire has had to be "
        "rebuilt twice because of mining subsidence, once early in the twentieth century and again in 2007.[[cite:wrc-ts]] The "
        "coal that brought Richard Thompson to the town and paid for the church has more than once threatened to bring its "
        "spire down.",
        "The stone of the cathedral came from the same hills. Minera, in the west of the old parish of Wrexham, was known in Cymraeg as Mwynglawdd, ‘the mine upon the dyke’, from Offa’s Dyke, and in the 1840s most of its people worked in the mines of iron, lead and coal.[[cite:g24-lewis-minera,wrc-ts]]",
        "Coal brought sorrow to the town as well as wealth. At 2.08 in the morning of 22 September 1934 an explosion tore through the Dennis section of Gresford Colliery, a few miles to the north. Only six of the men below came back, and after forty hours the shafts were sealed.[[cite:g24-wxm-gresford]] Two hundred and sixty-six men and boys died. Almost every village around Wrexham lost someone, two hundred women were widowed and eight hundred children left without a father.[[cite:g24-wxm-gresford]] I remember them here, because the coal that built this church also took them.",
        "## Frederick Roberts of Mold",
        "In 1957 the Mold architect Frederick Roberts added a north-west porch and new sacristies, and reordered the sanctuary "
        "to take the bishop’s throne, the cathedra, and the canons’ stalls. He moved Pugin’s old high altar into what became "
        "the Blessed Sacrament Chapel, and turned the old sacristy into the Lady Chapel, opening it to the sanctuary with an "
        "ironwork screen.[[cite:wrc-ts]] Nine years later, in 1966, the Blessed Sacrament Chapel was made larger and the space "
        "beside it closed in as the north cloister.[[cite:wrc-ts]]",
        "The present high altar dates from 1959 and holds relics of St Sixtus and St Lucy. It, the cathedra and the choir stalls "
        "were all designed by Roberts.[[cite:wrc-ts]]",
        "## Pugin’s Angels",
        "Pugin’s painted sanctuary has almost all gone. Its ceiling was once like his work that still survives at Shrewsbury "
        "Cathedral, but now only four panels remain, painted and gilded, over the sanctuary arch: angels playing musical "
        "instruments.[[cite:wrc-ts,wrc-cadw]] On the north wall of the sanctuary is the old aumbry, the cupboard for the holy "
        "oils, and on the south the piscina, the basin for washing the sacred vessels.[[cite:wrc-ts]]",
        "The carved stone ambo, from which the readings are given, was designed by Peter Paul Pugin, of the same family. It "
        "was brought here in 2007 from the church of Our Lady and St Edmund in Great Malvern.[[cite:wrc-ts]] So the work of two "
        "Pugins stands together in the sanctuary today. Pugin’s font, on its first floor of Victorian tiles, now stands at the "
        "east end of the south aisle.[[cite:wrc-ts]]",
        "## Glass and Stations",
        "The windows of the nave are of the late nineteenth century, by Hardman and Company, each one in memory of a member or "
        "friend of the church.[[cite:wrc-ts]] Cadw notes an older-looking window at the north-west, made of a mosaic of "
        "fragments in the medieval manner.[[cite:wrc-cadw]] The Stations of the Cross, painted on linen laid on copper, date "
        "from 1906. They were framed at first, and were set into the walls when the church was reordered in 1957.[[cite:wrc-ts]]",
        "## Visiting the Cathedral",
        "The cathedral stands on Regent Street, opposite the end of Grosvenor Road.[[cite:wrc-cadw]] "
        "Go in through the gates in Pugin’s wall, under the iron lamps, and look up at the west front: a five-light window over "
        "a steep doorway with pinnacled niches on either side, and the spire rising beside it.[[cite:wrc-cadw,wrc-cadw-wall]]",
        "Inside, the arcade of four bays on clustered shafts leads to the chancel arch and Pugin’s angels above it, and the "
        "rose windows of the clerestory let in the light high above. Find the shrine of St Richard Gwyn in the Lady Chapel, "
        "Ellen Thompson’s effigy in the cloister, and the great east window with its Welsh saints.[[cite:wrc-cadw,wrc-ts]]",
        "Before you leave the town, walk to St Giles, whose great west tower was finished in Gwyn’s own century, and to the market place where he was taken. Then the whole story of this cathedral, from the martyr to the miners, lies within a short walk.[[cite:g24-cpat-wrexham,g27-wrexhamhist-gwyn]]",
        "From a schoolmaster’s carols in a Wrexham prison to an ironmaster’s church and a cathedral for the north, Our Lady of "
        "Sorrows has gathered the long story of the Catholics of Wales into one place. Its spire has been brought down by the "
        "mines and raised again, and it still keeps the memory of the man of Llanidloes who would not give up his faith.",
        "-> person-richard-gwyn.html | Saint Richard Gwyn of Llanidloes",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Ar Regent Street yn Wrecsam, y tu ôl i hen fur Gothig gyda lampau haearn ar bileri ei giât, mae meindwr carreg yn codi "
        "dros y dref. Mae’n perthyn i Eglwys Gadeiriol Mair Ofidus, mam eglwys Catholigion gogledd Cymru. Fe’i codwyd gan feistr "
        "haearn i bobl weithgar y maes glo, ac mae’n cadw cysegrfa Richard Gwyn, yr ysgolfeistr o Lanidloes a ddienyddiwyd yn "
        "Wrecsam yn 1584 ac a ganoneiddiwyd yn ddiweddarach yn un o Ddeugain Merthyr Cymru a Lloegr.[[cite:wrc-cadw,wrc-cadw-wall,wrc-ts,pt-gwyn-dwb]]",
        "|| Codwyd | 1857, gan E. W. Pugin[[cite:wrc-cadw,wrc-ts]]",
        "|| Talwyd gan | Richard Thompson, meistr haearn[[cite:wrc-cadw]]",
        "|| Eglwys gadeiriol | Eglwys gadeiriol dros dro Mynyw o 1898; eglwys gadeiriol Wrecsam o 1987[[cite:wrc-ts]]",
        "|| Cysegrfa | Sant Richard Gwyn, a ferthyrwyd yn Wrecsam yn 1584[[cite:wrc-ts,pt-gwyn-dwb]]",
        "## Richard Gwyn o Lanidloes",
        "Mae hanes yr eglwys gadeiriol hon yn dechrau dri chan mlynedd cyn ei chodi, gydag ysgolfeistr o Gymro. Ganed Richard Gwyn "
        "yn Llanidloes tua 1537 a’i fagu’n Brotestant. Aeth yn gyntaf i Rydychen ac yna i Goleg St John, Caergrawnt, ac yn 1562 "
        "gadawodd Gaergrawnt a dod adref i Gymru.[[cite:pt-gwyn-dwb]]",
        "Cadwodd ysgol mewn un lle ar ôl y llall o gwmpas Wrecsam, a thra oedd yn Owrtyn daeth yn Gatholig. O hynny ymlaen bu’n "
        "rhaid iddo symud o le i le i gadw o afael yr awdurdodau. Fe’i daliwyd yn Wrecsam yn 1579 ond dihangodd, ac fe’i "
        "harestiwyd eilwaith ym mis Gorffennaf 1580.[[cite:pt-gwyn-dwb]]",
        "## Yr Ysgol yn yr Ysgubor",
        "Deuai Gwyn o deulu a olrheiniai ei linach i Fleddyn, a fu’n rheoli Powys yn yr unfed ganrif ar ddeg, ac yn Saesneg fe’i gelwid yn Richard White. Yng Nghaergrawnt fe’i cynhaliwyd yn bennaf gan Feistr ei goleg, Dr Bullock.[[cite:pt-gwyn-dwb,g27-nce-gwyn]] Yn ôl yng Nghymru enillodd enw fel ysgolhaig Cymraeg. Priododd Catherine, a bu iddynt chwech o blant.[[cite:pt-gwyn-dwb,g27-cathenc-gwyn]]",
        "Dan bwysau oherwydd ei ffydd, agorodd ysgol yn ddiweddarach yn Erbistog, ar lan Dyfrdwy, a’i deulu’n byw mewn hen ysgubor. Yn 1579 fe’i hadnabuwyd ym marchnad Wrecsam, ond dihangodd drannoeth a bu’n rhydd am flwyddyn a hanner.[[cite:g27-nce-gwyn,pt-gwyn-dwb,g27-wrexhamhist-gwyn]]",
        "## Pedair Blynedd yn y Carchar",
        "Am bedair blynedd fe’i cadwyd yn y carchar. Yn y blynyddoedd hynny ysgrifennodd gerddi yn Gymraeg, a alwai’n garolau, i "
        "amddiffyn y ffydd Gatholig, fel y daeth ysgolfeistr Llanidloes yn un o feirdd ei bobl hefyd.[[cite:pt-gwyn-dwb]] Fe’i "
        "cafwyd yn euog ar 9 Hydref 1584 a’i roi i farwolaeth yn Wrecsam ar 15 Hydref.[[cite:pt-gwyn-dwb,wrc-ts]] Mae Eglwys Rufain "
        "yn ei gyfrif yn ferthyr cyntaf iddi yng Nghymru.[[cite:pt-gwyn-dwb]]",
        "## Pedair Blynedd mewn Cadwyni",
        "Wedi ei ddal eto ym mis Gorffennaf 1580, fe’i cadwyd mewn heyrn yng ngharchar Rhuthun ac yn Wrecsam. Am bedair blynedd fe’i dygwyd o un brawdlys i’r nesaf a chynnig ei fywyd iddo pe bai’n derbyn y frenhines yn ben ar yr Eglwys, a bob tro gwrthododd.[[cite:pt-gwyn-dwb,g24-rlhb-gwyn,g27-nce-gwyn,g27-cathenc-gwyn]] Pan gariwyd ef mewn hualau i’r eglwys yn Wrecsam, ysgydwodd ei gadwyni fel na ellid clywed y gweinidog.[[cite:g24-rlhb-gwyn,g27-nce-gwyn]] Cafwyd ac argraffwyd pump o’i garolau ac awdl farwnad yn y blynyddoedd cyn 1912.[[cite:pt-gwyn-dwb,g27-cathenc-gwyn]]",
        "Fe’i rhoddwyd i farwolaeth yn y Farchnad Anifeiliaid yn Wrecsam. Wynebodd ei farw’n ddewr, gan ddweud wrth y dyrfa, ‘Peidiwch ag wylo drosof, nid wyf ond yn talu’r rhent cyn dydd y rhent’, ac yn ei iaith ei hun y bu ei eiriau olaf: ‘Iesu, trugarha wrthyf!’[[cite:pt-gwyn-dwb,g27-wrexhamhist-gwyn,g27-nce-gwyn]]",
        "Fe’i cyhoeddwyd yn Wynfydedig ar 15 Rhagfyr 1929. Bob blwyddyn mae Catholigion yn gorymdeithio i’r Farchnad Anifeiliaid er cof amdano, ac mae eglwys Gatholig ei dref enedigol, Llanidloes, yn dwyn ei enw.[[cite:g24-rlhb-gwyn,g27-wrexhamhist-gwyn,g27-llanidloes-church]]",
        "Ar 25 Hydref 1970 gwnaeth y Pab Pawl VI ef yn sant, ymhlith Deugain Merthyr Cymru a Lloegr.[[cite:wrc-ts]] Mae ei gysegrfa yng "
        "Nghapel Mair yr eglwys gadeiriol hon, a bob blwyddyn, ar y Sul agosaf at ddydd ei farw, cynhelir pererindod a dathliad "
        "mawr yma er anrhydedd iddo.[[cite:wrc-ts]]",
        "## Tref San Silyn",
        "Roedd Wrecsam eisoes yn hen dref yn nyddiau Gwyn. Ymddengys mewn ysgrifen fel Wristlesham yn 1161, a thyfodd cyn 1220, pan wyddys i eglwys San Silyn gael ei chodi.[[cite:g24-cpat-wrexham]] Galwodd yr hanesydd Derrick Pratt hi’n ‘aderyn prin’, tref a dyfodd ohoni ei hun ymhlith y Cymry yn hytrach nag un a blannwyd wrth ymyl castell. Erbyn dechrau’r bedwaredd ganrif ar ddeg hi oedd y dref farchnad yng nghanol arglwyddiaeth Brwmffild ac Iâl, a Chymry oedd y rhan fwyaf o’i phobl.[[cite:g24-cpat-wrexham]]",
        "O’r bymthegfed a’r unfed ganrif ar bymtheg yn bennaf y mae eglwys fawr San Silyn a adwaenai Gwyn, a gorffennwyd ei thŵr gorllewinol gwych rywbryd ar ôl 1520, oes yn unig cyn ei farw.[[cite:g24-cpat-wrexham]] Galwodd Leland Wrecsam yn unig dref farchnad Maelor Gymraeg.[[cite:g24-cpat-wrexham]] I’r dref farchnad brysur hon, gyda’i heglwys hardd a’i thorfeydd, y daeth yr ysgolfeistr, ac yn ei marchnad y’i hadnabuwyd a’i ddal.",
        "## Yr Offeren yn Dychwelyd i Wrecsam",
        "Ymhell wedi marw Gwyn, o 1824, daeth y Parchedig John Briggs drosodd "
        "o Gaer i ddweud yr Offeren i Gatholigion y dref. Cyfarfyddent yn gyntaf mewn tŷ yn Market Street ac yn ddiweddarach yn "
        "Cutler’s Entry.[[cite:wrc-ts]]",
        "Roedd Wrecsam erbyn hynny yn dref glo a haearn, ac ymhlith y rhai a ddaeth i godi ei diwydiant roedd teulu Richard Thompson, "
        "meistri haearn o Wigan. Yn 1828 talodd Thompson am gapel yn King Street.[[cite:wrc-ts]] Pan aeth y gynulleidfa’n rhy fawr "
        "iddo, rhoddodd yr arian at eglwys newydd, gyda £100 y flwyddyn i’w chynnal a £100 arall at gyfres o Orsafoedd y Groes.[[cite:wrc-ts,wrc-cadw]]",
        "## E. W. Pugin yn Dair ar Hugain",
        "Y pensaer oedd Edward Welby Pugin, mab Augustus Welby Pugin, meistr mawr yr adfywiad Gothig. Fe’i penodwyd yn 1857, yn dair "
        "ar hugain oed, i gynllunio’r eglwys a thŷ’r offeiriad, ac roedd yn un o’i weithiau cynharaf.[[cite:wrc-ts]] Fe’i cododd yn "
        "arddull diwedd y drydedd ganrif ar ddeg a hoffai ei dad orau, o garreg a gloddiwyd ym Mwynglawdd yn y bryniau uwchben y dref, "
        "gyda thoeau llechi.[[cite:wrc-ts,wrc-cadw]]",
        "Roedd gan eglwys Pugin gorff gyda dwy eil, tŵr a meindwr yn y de-orllewin, cysegr, Capel Mair a festri.[[cite:wrc-ts]] Mae "
        "Cadw yn nodi’r meindwr gyda’i ffenestri bach talcennog, y rhes o ffenestri rhosod crwn sy’n goleuo’r llofft olau, a’r "
        "ffenestr ddwyreiniol enfawr ar ffurf tair deilen, o rosyn mawr uwchben rhes o gwarelau llai.[[cite:wrc-cadw]] O’i chymharu "
        "â’i eglwysi diweddarach, medd Taking Stock, mae’n dawel ei chynllun, ond mae ei thŵr a’i meindwr yn nod tir i’r dref gyfan.[[cite:wrc-ts]]",
        "Gwaith Pugin yw hyd yn oed y mur o gwmpas y fynwent, mae’n debyg. Mae pileri ei giât yn dal i gario’u pyst lampau haearn "
        "bwrw, ac mae Cadw yn ei gyfrif yn oroeswr prin o gelfi stryd Gothig Fictoraidd.[[cite:wrc-cadw-wall]] Ei waith ef hefyd yw "
        "tŷ’r offeiriad wrth ymyl yr eglwys, o frics gyda chonglfeini carreg, wedi’i gysylltu â’r eglwys gan rodfa garreg dan do.[[cite:wrc-ts]]",
        "## Ellen Thompson",
        "Dair blynedd cyn codi’r eglwys, bu farw Ellen, gwraig Richard Thompson, o’r colera, yn 1854.[[cite:wrc-ts]] Saif ei bedd yn "
        "yr eglwys a gododd ef. Cist fedd fwaog wedi’i cherfio â cherfwedd ydyw, ac arni gorwedd ei delw mewn gwisg ganoloesol.[[cite:wrc-cadw,wrc-ts]] "
        "Safai ar y dechrau ym mhen gorllewinol yr eil ogleddol, ac mae’n awr yn y clwystr gogleddol.[[cite:wrc-ts]] Credaf fod rhywbeth "
        "tyner iawn ynddi: eglwys a godwyd mewn galar yn ogystal â mewn ffydd.",
        "Rhoddodd ei merch, y Fonesig Ffrench, y ffenestr ddwyreiniol fawr yn ddiweddarach er cof am ei gŵr ei hun, Syr Thomas Ffrench, "
        "a fu farw yn 1892. Yn ei chanol mae Pietà, Mair yn dal ei mab marw, ac o’i chwmpas mae saint Cymru, yr apostolion a’r "
        "archangylion.[[cite:wrc-ts]] Felly mae Mair Ofidus yn edrych i lawr dros allor yr eglwys sy’n dwyn ei henw.",
        "## Eglwys Gadeiriol i Gymru",
        "Yn 1898 gwnaeth y Pab Leo XIII esgobaeth newydd i Gymru, esgobaeth Mynyw, hen enw Lladin Tyddewi, a dewis Wrecsam yn sedd "
        "yr esgob.[[cite:wrc-ts]] Cysegrodd yr Esgob Francis Mostyn Fair Ofidus yn eglwys gadeiriol dros dro iddi ar 7 Mawrth 1907.[[cite:wrc-ts,wrc-cadw]] "
        "Yn y clwystr gogleddol heddiw crog arfau holl esgobion Mynyw o 1898 hyd 1987.[[cite:wrc-ts]]",
        "Yn 1987 tynnwyd ffiniau’r esgobaethau eto. Daeth Wrecsam yn esgobaeth ar ei phen ei hun i ogledd Cymru, a daeth Mair Ofidus "
        "yn eglwys gadeiriol iddi.[[cite:wrc-ts]] Felly am bron i naw deg mlynedd bu’r un eglwys hon mewn tref lo yn sedd esgobion "
        "Mynyw.",
        "## Y Meindwr a’r Pyllau",
        "Saif Wrecsam dros hen weithfeydd glo, ac mae’r tir dan yr eglwys gadeiriol wedi suddo gyda hwy. Bu’n rhaid ailgodi ei "
        "meindwr ddwywaith oherwydd ymsuddiant y pyllau, unwaith yn gynnar yn yr ugeinfed ganrif ac eto yn 2007.[[cite:wrc-ts]] Mae’r "
        "glo a ddaeth â Richard Thompson i’r dref ac a dalodd am yr eglwys wedi bygwth dwyn ei meindwr i lawr fwy nag unwaith.",
        "Daeth carreg yr eglwys gadeiriol o’r un bryniau. Roedd Mwynglawdd, yng ngorllewin hen blwyf Wrecsam, yn cael ei enw, ‘y mwyn ar y clawdd’, o Glawdd Offa, ac yn y 1840au roedd y rhan fwyaf o’i bobl yn gweithio ym mwyngloddiau haearn, plwm a glo.[[cite:g24-lewis-minera,wrc-ts]]",
        "Daeth y glo â thristwch i’r dref yn ogystal â chyfoeth. Am 2.08 fore 22 Medi 1934 rhwygodd ffrwydrad drwy adran Dennis Glofa Gresffordd, ychydig filltiroedd i’r gogledd. Dim ond chwech o’r dynion dan ddaear a ddaeth yn ôl, ac ar ôl deugain awr seliwyd y siafftiau.[[cite:g24-wxm-gresford]] Bu farw dau gant chwe deg a chwech o ddynion a bechgyn. Collodd bron bob pentref o gwmpas Wrecsam rywun, gadawyd dau gant o wragedd yn weddw ac wyth gant o blant heb dad.[[cite:g24-wxm-gresford]] Rwy’n eu cofio yma, oherwydd y glo a gododd yr eglwys hon a’u cymerodd hwythau hefyd.",
        "## Frederick Roberts o’r Wyddgrug",
        "Yn 1957 ychwanegodd y pensaer Frederick Roberts o’r Wyddgrug borth gogledd-orllewinol a festrïoedd newydd, ac ad-drefnu’r "
        "cysegr i dderbyn gorsedd yr esgob, y gadair, a seddau’r canoniaid. Symudodd hen allor fawr Pugin i’r hyn a ddaeth yn Gapel y "
        "Sacrament Bendigaid, a throi’r hen festri yn Gapel Mair, gan ei agor i’r cysegr â sgrin haearn.[[cite:wrc-ts]] Naw mlynedd "
        "wedyn, yn 1966, ehangwyd Capel y Sacrament Bendigaid a chaewyd y gofod wrth ei ymyl yn glwystr gogleddol.[[cite:wrc-ts]]",
        "Mae’r allor fawr bresennol o 1959 ac yn dal creiriau Sant Sixtus a Santes Lucy. Roberts a gynlluniodd hi, y gadair a seddau’r "
        "côr i gyd.[[cite:wrc-ts]]",
        "## Angylion Pugin",
        "Mae cysegr paentiedig Pugin bron i gyd wedi mynd. Roedd ei nenfwd unwaith fel ei waith sy’n goroesi o hyd yn Eglwys "
        "Gadeiriol Amwythig, ond yn awr dim ond pedwar panel sy’n aros, wedi’u paentio a’u goreuro, dros fwa’r cysegr: angylion yn "
        "canu offerynnau.[[cite:wrc-ts,wrc-cadw]] Ar fur gogleddol y cysegr mae’r hen gwpwrdd i’r olew sanctaidd, ac ar y de y "
        "piscina, y basn i olchi’r llestri cysegredig.[[cite:wrc-ts]]",
        "Cynlluniwyd yr ambo garreg gerfiedig, y rhoddir y darlleniadau ohoni, gan Peter Paul Pugin, o’r un teulu. Fe’i "
        "dygwyd yma yn 2007 o eglwys Mair a Sant Edmwnd yn Great Malvern.[[cite:wrc-ts]] Felly mae gwaith dau Pugin yn sefyll ynghyd "
        "yn y cysegr heddiw. Mae bedyddfaen Pugin, ar ei lawr cyntaf o deils Fictoraidd, yn sefyll yn awr ym mhen dwyreiniol yr eil "
        "ddeheuol.[[cite:wrc-ts]]",
        "## Gwydr a Gorsafoedd",
        "Mae ffenestri corff yr eglwys o ddiwedd y bedwaredd ganrif ar bymtheg, gan Hardman a’i Gwmni, pob un er cof am aelod neu "
        "gyfaill i’r eglwys.[[cite:wrc-ts]] Mae Cadw yn nodi ffenestr sy’n edrych yn hŷn yn y gogledd-orllewin, wedi’i gwneud o "
        "fosaig o ddarnau yn y dull canoloesol.[[cite:wrc-cadw]] Mae Gorsafoedd y Groes, wedi’u paentio ar liain wedi’i osod ar gopr, "
        "o 1906. Roeddent mewn fframiau ar y dechrau, ac fe’u gosodwyd yn y muriau pan ad-drefnwyd yr eglwys yn 1957.[[cite:wrc-ts]]",
        "## Ymweld â’r Eglwys Gadeiriol",
        "Saif yr eglwys gadeiriol ar Regent Street, gyferbyn â phen Grosvenor Road.[[cite:wrc-cadw]] "
        "Ewch i mewn drwy’r gatiau ym mur Pugin, dan y lampau haearn, ac edrychwch i fyny ar y ffrynt gorllewinol: ffenestr o bum "
        "cwarel dros ddrws serth gyda chilfachau pinaclog o boptu, a’r meindwr yn codi wrth ei ymyl.[[cite:wrc-cadw,wrc-cadw-wall]]",
        "Y tu mewn, mae’r arcêd o bedair cilfach ar siafftiau clwstwr yn arwain at fwa’r gangell ac angylion Pugin uwch ei ben, ac "
        "mae ffenestri rhosod y llofft olau’n gadael y golau i mewn yn uchel uwchben. Chwiliwch am gysegrfa Sant Richard Gwyn yng "
        "Nghapel Mair, delw Ellen Thompson yn y clwystr, a’r ffenestr ddwyreiniol fawr gyda’i saint Cymreig.[[cite:wrc-cadw,wrc-ts]]",
        "Cyn gadael y dref, cerddwch at San Silyn, y gorffennwyd ei thŵr gorllewinol mawr yng nghanrif Gwyn ei hun, ac at y farchnad lle y’i daliwyd. Yna mae holl stori’r eglwys gadeiriol hon, o’r merthyr i’r glowyr, o fewn tro byr.[[cite:g24-cpat-wrexham,g27-wrexhamhist-gwyn]]",
        "O garolau ysgolfeistr mewn carchar yn Wrecsam i eglwys meistr haearn ac eglwys gadeiriol i’r gogledd, mae Mair Ofidus wedi "
        "casglu hanes hir Catholigion Cymru i un lle. Fe ddygwyd ei meindwr i lawr gan y pyllau a’i godi eto, ac mae’n dal i gadw cof "
        "y gŵr o Lanidloes na fynnai ildio’i ffydd.",
        "-> person-richard-gwyn.html | Sant Richard Gwyn o Lanidloes",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
