# The Black Friars of Cardiff (story-black-friars-of-cardiff.html, /en/long-reads/black-friars-of-cardiff,
# /cy/erthyglau/brodyr-duon-caerdydd). A ten-minute long read, 23 December 2026: the Archaeologia Cambrensis series
# (day 9, more-topics item 44). The site had no page on the Dominican friary of Cardiff; the Cardiff Castle set
# (place_long_castle_cardiff.py, battle_long_castle_cardiff.py) tells Owain Glyndwr's taking of Cardiff in 1404 and
# the sparing of the Grey Friars, and this page keeps to the same facts and links back.
# Read for it (no Wikipedia):
#   The Rev. John Placid Conway, "The Black Friars of Cardiff: Recent Excavations and Discoveries", Archaeologia
#     Cambrensis, 5th series, vol. 6, no. 22 (April 1889), pp. 97-105, read at the Cowbridge meeting, August 1888;
#     archive.org archaeologiacamb1889camb, djvu text. Pre-1900, so short passages are quoted. Used: Lord Bute's dig of
#     1887; William Frame's plans; the porch, the cloister-garth (about 80 by 85 feet, the friars' burying place), the
#     cloister on three sides; the choir 80 by 28 feet; the church 107 by 60 feet, longer before 1404; the fire of 1404
#     and the sparing of Crockerstone Street; the motto; the tiles; the bulla of Innocent IV (1243-54); Bishop John of
#     Eaglescliffe (Llandaff 1323/4-1347) buried there; the slab with the cross and two circles; the slab of the wife of
#     Michael Rofim; the bell and the pair of organs; the kitchen, the refectory (45 by 18 feet), the well and drain.
#   John Hobson Matthews (ed.), Cardiff Records, vols I (1898), II (1900), III (1901), V (1905), archive.org
#     cu31924091779144, cu31924091779151, cu31924091779219, cardiffrecordsbe05card: the charter of 19 April 1340 (the
#     cross nigh the Friars Preachers); the lord's account of 1492 (the road to the Friars Preachers and the hermitage);
#     the grant of 1546 to James Gunter, the leases to Thomas Lichefeld and John White; the Augmentation proceedings
#     (Robert Miles, Lewis Johns, Lewis Blethyn, the £10 sale); the wills of 1504; the Herberts; the glossary entries
#     for Blackfriars and Greyfriars (founded 1280); William Luke Evans's memories (the Lucas family, about 1830).
#   Dugdale, Monasticon Anglicanum, new edition (1846), the friaries volume, archive.org b30455832_0008: Leland's
#     notes on the Black Friars without Meskin gate and the Grey Friars in Crockerton.
#   Global cites reused (grepped): cf-wylie-1404 and cf-cc-despensers (place_long_castle_cardiff), b3h-usk-will and
#     b3h-brad-friars (battle_long_3min_h), wi-canolfan-pennal2 (glyndwrwar), crc-ts (place_long_cathedral_cardiff_rc).
# Notes: the founding year is not given in any source read; the page says the friars were in Cardiff in the 13th
#   century (Conway: Early English church; the bulla of 1243-54) and leaves out a year. Conway's guesses (the slab of
#   Bishop Eaglescliffe, the altars) are told as his. The year of the suppression is not given (Cardiff Records is loose
#   on it); the page says "under Henry VIII".
from person_long_common import src as _src

_B, _W = "b", "w"  # same as refs.B, W
_BY2 = ("CC BY 2.0", "https://creativecommons.org/licenses/by/2.0")
_SA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_AC = "https://archive.org/details/archaeologiacamb1889camb"
_CR1 = "https://archive.org/details/cu31924091779144"
_CR2 = "https://archive.org/details/cu31924091779151"
_CR3 = "https://archive.org/details/cu31924091779219"
_CR5 = "https://archive.org/details/cardiffrecordsbe05card"
_DUG = "https://archive.org/details/b30455832_0008"


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "bfc-castle": _f("Aerial view of Cardiff Castle.jpg", "Clint Budd", _BY2,
        "Cardiff Castle from the air, with the trees of Bute Park along its western wall: the Black Friars stood outside that wall, between the castle and the Taff",
        "Castell Caerdydd o’r awyr, gyda choed Parc Bute ar hyd ei fur gorllewinol: y tu allan i’r mur hwnnw, rhwng y castell ac afon Taf, y safai’r Brodyr Duon", 2574, 1605),
    "bfc-owain": _f("Owain Glyndŵr at Cardiff City Hall.jpg", "Seth Whales", _PD,
        "The marble statue of Owain Glyndŵr in Cardiff City Hall: his men took and burnt the town in 1404, and the church of the Black Friars burnt with it",
        "Cerflun marmor Owain Glyndŵr yn Neuadd y Ddinas, Caerdydd: cipiodd ei wŷr y dref a’i llosgi yn 1404, a llosgodd eglwys y Brodyr Duon gyda hi", 1966, 2816),
    "bfc-llandaff": _f("Llandaff Cathedral, Llandaff, Cardiff - geograph.org.uk - 4139423.jpg", "Ruth Sharville", _SA2,
        "Llandaff Cathedral: John of Eaglescliffe, Dominican friar and Bishop of Llandaff, chose to be buried not here but among his brethren at the Black Friars",
        "Eglwys Gadeiriol Llandaf: dewisodd John o Eaglescliffe, brawd Dominicaidd ac Esgob Llandaf, gael ei gladdu nid yma ond ymhlith ei frodyr yn y Brodyr Duon", 1280, 960),
}

STORY = dict(id="black-friars-of-cardiff", era="medieval", art="cross", mins=12, figs=FIGS,
  people=["owain-glyndwr", "llywelyn-bren"],
  places=[],
  links=[("place-cardiff-castle.html", "Cardiff Castle", "Castell Caerdydd"),
         ("battle-cardiff.html", "The Battle of Cardiff, 1404", "Brwydr Caerdydd, 1404"),
         ("person-owain-glyndwr.html", "Owain Glyndŵr", "Owain Glyndŵr"),
         ("story-glyndwr-war.html", "Owain Glyndŵr’s War of Independence, 1400–1415", "Rhyfel Annibyniaeth Owain Glyndŵr, 1400–1415"),
         ("event-llywelyn-bren-rises.html", "Llywelyn Bren Rises, 1316", "Gwrthryfel Llywelyn Bren, 1316"),
         ("town-cardiff.html", "Cardiff", "Caerdydd"),
         ("town-llandaff.html", "Llandaff", "Llandaf"),
         ("story-newton-nottage.html", "Newton Nottage", "Drenewydd yn Notais"),
         ("person-llywelyn-bren.html", "Llywelyn Bren", "Llywelyn Bren"),
         ("story-penrhys.html", "Penrhys", "Penrhys")],
  en="The Black Friars of Cardiff",
  cy="Brodyr Duon Caerdydd",
  sumEn="Outside the west gate of Cardiff, between the castle and the Taff, the Dominican friars kept a church and cloister for three hundred years. Owain Glyndŵr’s men burnt it with the town in 1404, the friars raised it again, and Henry VIII’s men sold its stones. Then it vanished under cottages, until the Marquess of Bute dug it out of the ground in 1887. This is the story of the Black Friars of Cardiff, from Father Conway’s account of the dig in 1889.",
  sumCy="Y tu allan i borth gorllewinol Caerdydd, rhwng y castell ac afon Taf, cadwodd y brodyr Dominicaidd eglwys a chlas am dri chan mlynedd. Llosgodd gwŷr Owain Glyndŵr hi gyda’r dref yn 1404, cododd y brodyr hi eto, a gwerthodd gwŷr Harri VIII ei cherrig. Yna diflannodd dan fythynnod, nes i Ardalydd Bute ei chloddio o’r ddaear yn 1887. Dyma hanes Brodyr Duon Caerdydd, o adroddiad y Tad Conway ar y cloddio yn 1889.",
  pEn=[
   "In the year 1887 the Marquess of Bute set his men to dig in the castle grounds at Cardiff, on the low land between the west wall of the castle and the River Taff. Nothing could be seen there. Old people remembered cottages on the spot, and before the cottages some ruins, but of the house that had once stood there ‘all traces had disappeared’. The diggers found the walls of a whole friary: a church, a cloister, a kitchen, a well, and the graves of the friars and the people who had chosen to lie among them.[[cite:bfc-conway1]]",
   "These were the Black Friars of Cardiff, the Dominicans, who had preached in the town for three centuries. Their story was told to the Cambrian Archaeological Association at Cowbridge in August 1888 by the Rev. John Placid Conway, and printed in Archaeologia Cambrensis in April 1889 as ‘The Black Friars of Cardiff: Recent Excavations and Discoveries’.[[cite:bfc-conway1]] His paper, with the old records of the town, tells the life and death of a house that stood through Owain Glyndŵr’s war, lost its stones to Henry VIII’s sale, and came out of the ground again in Victorian Cardiff.",
   "|| Order | The Friars Preachers, or Dominicans, called the Black Friars[[cite:bfc-cr2]]",
   "|| Place | West of Cardiff Castle, near the east bank of the Taff, outside the west gate[[cite:bfc-cr1-1546,bfc-leland]]",
   "|| Burnt | 1404, with the town, in Owain Glyndŵr’s war (recorded)[[cite:bfc-conway1]]",
   "|| Dug | 1887–88, by the Marquess of Bute; plans by William Frame (archaeology)[[cite:bfc-conway1]]",
   "|| Finds | Floor tiles, a lead papal seal of Innocent IV, grave slabs[[cite:bfc-conway2]]",
   "|| Now | Bute Park, Cardiff[[cite:bfc-cr5,crc-ts]]",
   "## The Friars Who Preached",
   "The friars were a new kind of religious order in the thirteenth century. Monks lived apart in the countryside, on great estates; friars lived in the towns, among the people, and went out to preach. The Order of Friars Preachers was founded by St Dominic, and its men wore a black cloak over a white habit, which is why the people called them the Black Friars. In Cymraeg (Welsh) they were the Brodyr Duon. Their motto, Conway wrote, was ‘Laudare, Benedicere, Praedicare’, to praise, to bless and to preach, and their way of life joined the prayer of the choir to the work of the pulpit.[[cite:bfc-conway1]]",
   "In Wales the Friars Preachers had houses at Bangor, Rhuddlan, Haverfordwest and Cardiff, among others.[[cite:bfc-leland]] The Cardiff house was begun in 1242, Cadw records.[[cite:bfc-cadw]] Its church, Conway judged, was built in the Early English style of the first Dominican churches, with a nave, two aisles and a three-light window to the east.[[cite:bfc-conway1]] The lands of the friars, the town records say, had been given to them ‘by the Lords of Glamorgan in ancient times’.[[cite:bfc-cr1-1546]]",
   "The friary was not inside the walls of the town. John Leland, the king’s antiquary, who rode through Cardiff in the reign of Henry VIII, wrote that ‘the Blake Freres House was without Meskin gate’, the west gate of the town, named for the road to Miskin.[[cite:bfc-leland]] It stood close to the left bank of the Taff, between the river and the castle.[[cite:bfc-cr5]] Conway believed that a bridge over the river led to it, and that a visitor came in by a porch on the western side into the cloister.[[cite:bfc-conway1]]",
   "!! bfc-castle",
   "## A Landmark on the Edge of Town",
   "Within a few generations the friary had become one of the fixed points of Cardiff. When Hugh le Despenser, lord of Glamorgan, gave the burgesses their charter on 19 April 1340, it set the bounds of the town’s liberties ‘from Paynescros on the east, as far as the cross nigh the Friars Preachers on the west’.[[cite:bfc-cr1-1340]] The friars’ cross marked where the rights of the burgesses ended.",
   "A century and a half later the lord’s account of 1492 still used the friary to find its way. It recorded rents for parcels of waste land on each side of the head of the bridge of Taff, beside the ‘hermytage’, along the highway ‘leading from Cardyf towards the house of the Friars Preachers’.[[cite:bfc-cr1-1492]] The road out of the west gate, the bridge, the hermit’s cell and the friary all stood together on the edge of town.",
   "Cardiff had a second house of friars on the other side of the castle. The Grey Friars, the Franciscans or Friars Minors, were founded in 1280 on the north side of Crockherbtown, the street that ran east from the castle.[[cite:bfc-cr5]] Leland wrote that ‘the biggest suburb of the town is caullid Crokerton, and ther was a House of Gray Freres’.[[cite:bfc-leland]] Between them the two orders served the town from both sides of its walls.",
   "## A Bishop Among His Brethren",
   "The church of the Black Friars was a place of burial for people of rank, and the first of them on record was a bishop. John of Eaglescliffe was a Dominican friar who took his name from Eaglescliffe, near Yarm in County Durham. He served for a time with the Black Friars of London, went to Rome and became the Pope’s Penitentiary. In 1318 Edward II put him forward for the bishopric of Glasgow, but the opposition in that city was so strong that he was given the title of Bishop of Bethlehem instead, and later the Irish see of Connor.[[cite:bfc-conway2]]",
   "By a bull of 20 June 1323 he was moved to Llandaff. He came to his diocese on 9 June 1324 and ruled it for nearly twenty-three years. He died on 2 January 1347 at Bishton, then called Llangadwaladr, and, in the words Conway quoted from the Dominican historian Raymond Palmer, ‘found his last resting-place amongst his brethren of Cardiff, three miles distant from his episcopal city’.[[cite:bfc-conway2]] A friar to the end, the bishop chose the friars’ choir over his own cathedral.",
   "!! bfc-llandaff",
   "In the middle of the choir the diggers of 1887 found a tomb that had been disturbed, with parts of several bodies laid in it without order. Conway believed it was the bishop’s grave.[[cite:bfc-conway2]] North of the church, leaning against the wall as if it had been thrown there, they found a great flat stone of common limestone, six feet six inches long, two feet five inches wide at the head and one foot seven inches at the foot. Down its whole length runs a slender cross with a bold circle at each end. It bears no inscription, and Conway thought it might be the very slab that once covered Bishop John.[[cite:bfc-conway2]]",
   "## The Fire of 1404",
   "Then came the greatest war in the history of medieval Wales. Owain Glyndŵr was proclaimed Prince of Wales in 1400, and by 1403 the rising had spread to the south. In the autumn of that year Owain’s men pressed hard on Cardiff, and a relief force from Devon failed to save it. In 1404 the town was taken and burnt, and the garrison of the castle gave in.[[cite:cf-wylie-1404]] The castle’s own history says that Owain broke through the west gate, the very gate outside which the Black Friars stood, and set fire to castle and town.[[cite:cf-cc-despensers]]",
   "!! bfc-owain",
   "Owain spared one house in Cardiff: the house of the Grey Friars in Crockerstone Street. The friars lost their books and chalices, but their house was left standing.[[cite:cf-wylie-1404]] The castle’s own history gives the reason: it was the Grey Friars who had given Christian burial to Llywelyn Bren, the lord of Senghenydd put to death at Cardiff in 1317.[[cite:cf-cc-despensers]] The Franciscans had been friends of Owain from the start; in 1400 the king had driven the Franciscans out of Llan-faes in Anglesey for that very reason.[[cite:b3h-brad-friars]]",
   "The Black Friars outside the west gate were not spared. ‘The church suffered in the general conflagration,’ Conway wrote, ‘when, in 1404, Owen Glyndwr set fire to the entire town, excepting only Crockerstone Street.’[[cite:bfc-conway1]] When the walls were laid bare in 1887 the signs of that fire could still be read. The church had once been longer: Conway found traces that the nave had run to about 120 feet before 1404, while the masonry at the north-west corner showed that the rebuilt church was shorter.[[cite:bfc-conway1]]",
   "The friars rebuilt. Bound as they were to sing the daily office together, Conway reasoned that the choir ‘must have been the first to rise from its ashes’. How the money was found is not recorded; he noted that royal gifts had rebuilt the Dominican houses of Bangor and Beverley.[[cite:bfc-conway2]]",
   "Nor did the Dominicans stand apart from Owain’s cause. Early in 1406 two of Owain’s envoys, the Dominican friar Hugh Eddowyer and Morris Kery, brought him the message of the King of France, reaching him on 8 March.[[cite:wi-canolfan-pennal2]] A Dominican carried the business of the Prince of Wales between the courts of Europe in the very years when the church of his brothers at Cardiff was rising again from the fire.",
   "## Gifts From the People of Glamorgan",
   "In the century after the war the friary lived on the gifts of the people of the town and the shire. Adam of Usk, the chronicler of Owain’s war, remembered the friars of Cardiff in his will, leaving money for thirty masses for his soul to the confraternities of both the Friars Minors and the Friars Preachers of the town.[[cite:b3h-usk-will]]",
   "The wills of 1504 show the same care. David Mathew of Totworth in Gloucestershire left legacies to the church of Radyr, the church of St Fagans, the abbeys of Neath and Llantarnam, and both the Grey Friars and the Friars Preachers of Cardiff. On 16 February that year Sir David William, rector of Newton Nottage, left five shillings to ‘the Friars Preachers of the Town of Kerdiff’ and five shillings to the Friars Minors.[[cite:bfc-cr3-wills]] These were the friars of their own country, and the gentry and clergy of Glamorgan remembered them at the end of their lives.",
   "The church inside was handsome. About a dozen whole floor tiles and many broken ones were dug up in 1887, of well-burnt clay, once highly glazed, deep green with yellow designs. One shows a fleur-de-lys with birds inside a circular band; another, a quarter of a larger pattern of quatrefoils, circles and fleurs-de-lys; a third, a shield with three heraldic lions; a fourth, a horse and rider with a raised sword. There was one border tile with a vine-leaf pattern. Conway thought they had once paved the sanctuary.[[cite:bfc-conway2]]",
   "The friars had music too. Among the furnishings of their vestry was ‘a peyer of orgaynys’, a pair of organs, and their bell, the bell of the ‘black Frears of Kardiff’, ended up in London with a grocer named John Coore after it had been sent as far as Bristol.[[cite:bfc-conway2]]",
   "## The End of the Friary",
   "The end came under Henry VIII, when every religious house in England and Wales was suppressed and its goods taken by the Crown. The last head of the Cardiff house named in the records was Robert Miles, ‘late Master and Provincial of the Black Friars of Cardiff’. Before the end he leased to Lewis Johns, clerk, for life, the house the friars called their Frater, with its garden; the town records judge it a vain attempt to keep the property in friendly hands.[[cite:bfc-cr3-aug]]",
   "It did not work. The king’s commissioners appointed Lewis Blethyn to sell, for the king’s use, ‘all the timber, stone, glass, iron and tile upon the church, dortor and cloister’ of the Black Friars, keeping back only a house for the tenant to live in. The whole lot went for £10 to Thomas Lychefeld of Cardiff, who sold half of it on. John Lambert, capper, and Jane Lycheffelde, widow, then pulled down the walls, windows and timber of the Frater, and Lewis Johns took them to the Court of Augmentations.[[cite:bfc-cr3-aug]]",
   "The site itself was leased to Thomas Lichefeld, one of the chief merchants of Cardiff and more than once its bailiff, for twenty-one years. In 1546 the king sold the possessions of both the Black and the Grey Friars to James Gunter, subject to the leases.[[cite:bfc-cr1-1546]] Later the Black Friars passed to Sir William Herbert, grandson of Sir George Herbert, who sold the site again between 1570 and 1586.[[cite:bfc-cr2]] The Grey Friars fared better as a building: the Herberts made a mansion on that site and called it ‘The Friars’.[[cite:bfc-cr2,bfc-cr5]]",
   "## Cottages by the Taff",
   "What was left of the Black Friars became homes. The Herberts let the old house out in separate tenements to fishermen and others.[[cite:bfc-cr5]] William Luke Evans, who served the borough for many years as Inspector of Weights and Measures and was eighty-four when his memories were printed in 1905, remembered that ‘the Black Friars buildings were in existence about the year 1830, in the Cooper’s Fields, and were inhabited by the Lucas family’.[[cite:bfc-cr5-evans]]",
   "The Lucases were an old Cardiff family of fishermen. Evans remembered old James Lucas drowned trying to land his coracle ‘opposite the Black Friars’ in a great flood of the Taff, and a later Mr J. Lucas drawing salmon from his coracle where the Royal Hotel later stood.[[cite:bfc-cr5-evans]] The coracle, the little round boat of the rivers of Wales, was still at work under the walls where the friars had once kept their fisheries.",
   "The old buildings were pulled down early in the nineteenth century.[[cite:bfc-cr5]] By the time Lord Bute’s men began to dig, only the tale of ruins and cottages was left.[[cite:bfc-conway1]]",
   "## Lord Bute’s Dig",
   "Once the site was found, Conway wrote, Lord Bute ‘pursued assiduously his explorations until the whole design of the buildings lay exposed’. William Frame, Lord Bute’s architect, drew exact plans of everything found.[[cite:bfc-conway1]] Conway compared them with Dominican houses elsewhere, at Canterbury, Norwich, Lancaster and Gloucester, since the Black Friars built to a common plan.[[cite:bfc-conway1]]",
   "The heart of the friary was the cloister-garth, a square of about 80 by 85 feet, which was ‘invariably the burying-place of the friars’. The cloister walks ran round its east, north and west sides, and the church closed the south side, its north aisle serving as the fourth walk for processions.[[cite:bfc-conway1]] The church measured 107 feet by 60 inside, and its choir alone 80 feet by 28. Few stones of the choir were left, for the building had ‘suffered severely from marauding hands’ and its stone had been carried off for other building, but beds of concrete, lime and mortar showed its lines.[[cite:bfc-conway1]]",
   "North of the choir lay the vestry. The library and chapter house, Conway judged, would have been upstairs over the east cloister, and the friars’ small cells over the north and north-west ranges. The kitchen fireplace was found, and next to it the refectory, about 45 by 18 feet. At the far north-east corner the diggers uncovered a well and an open drain.[[cite:bfc-conway2]]",
   "## A Pope’s Seal and Two Grave Slabs",
   "Among the rubble the diggers found a lead bulla, the seal that hung from a papal letter, two inches across. One side shows the heads of the apostles Peter and Paul with the letters S. PE. and S. PA.; the other reads, in bold Roman letters, INNOCENTIUS IIII. Pope Innocent IV reigned from 1243 to 1254, so the seal is of that time.[[cite:bfc-conway2]] Conway knew of seven bulls of this pope to the English Black Friars, none of them for Cardiff, and believed this one had hung from a grant of indulgence to some person of rank buried in the church, as a similar seal had been found on the neck of a body buried at Ipswich.[[cite:bfc-conway2]]",
   "Beyond the west door of the church lay a second grave slab, smaller than the first, with a more ornate cross and something like a face near the head. Along its left edge runs an inscription in Norman French: ‘… FEME MICHEL ROFIM GIT ICI’, here lies the wife of Michael Rofim.[[cite:bfc-conway2]] Her own name is lost with the broken part of the stone. Near the east end of the south aisle another tomb was found with bodies showing in it; these, Conway reported, ‘have been since respectfully enclosed in brick’.[[cite:bfc-conway2]]",
   "## The Walls in the Park",
   "Lord Bute did not cover the friary up again. By 1905 the town’s historian could write that its foundations were ‘accurately marked out in the Castle Grounds’, and that the remains of the Grey Friars could still be seen in Lord Bute’s garden by Cathays Park.[[cite:bfc-cr5]] In 1947 the fifth Marquess of Bute gave Cardiff Castle and its park to the people of Cardiff, and the castle grounds became Bute Park, open to everyone.[[cite:crc-ts]] The plan of the church and the friary buildings is laid out there still in low walls and paths, among the trees between the castle and the Taff.[[cite:bfc-cadw]]",
   "The story they mark is a long one. Friars came to Cardiff in the thirteenth century to preach to the people of the town. Their cross marked the bounds of the burgesses’ liberties in 1340. A Dominican bishop of Llandaff chose to lie among them. Their church burnt in Owain Glyndŵr’s war and rose again, while a Dominican friar carried Owain’s business to the King of France. The gentry and clergy of Glamorgan left them money in their wills, and at the end the Crown sold their glass, iron and stone for £10.",
   "The low walls in Bute Park keep the plan of that house as Lord Bute’s men found it in 1887 and Father Conway described it in 1889: the cloister where the friars were buried, the long church with its green and yellow tiles, the choir where the bishop lay. The paths of the park run beside them on the way into the city. They are the foundations of one of the oldest houses of prayer in Cardiff, and they belong to the history of Wales as surely as the castle beside them.",
  ],
  pCy=[
   "Yn 1887 gosododd Ardalydd Bute ei ddynion i gloddio yn nhir y castell yng Nghaerdydd, ar y tir isel rhwng mur gorllewinol y castell ac afon Taf. Ni welid dim yno. Cofiai hen bobl fythynnod ar y fan, a chyn y bythynnod rai adfeilion, ond o’r tŷ a safai yno unwaith ‘all traces had disappeared’, roedd pob ôl wedi diflannu. Cafodd y cloddwyr furiau brodordy cyfan: eglwys, cloestr, cegin, ffynnon, a beddau’r brodyr a’r bobl a ddewisodd orwedd yn eu plith.[[cite:bfc-conway1]]",
   "Dyma Frodyr Duon Caerdydd, y Dominiciaid, a fu’n pregethu yn y dref am dair canrif. Adroddwyd eu hanes wrth Gymdeithas Hynafiaethau Cymru yn y Bont-faen ym mis Awst 1888 gan y Parchedig John Placid Conway, a’i argraffu yn Archaeologia Cambrensis ym mis Ebrill 1889 dan y teitl ‘The Black Friars of Cardiff: Recent Excavations and Discoveries’.[[cite:bfc-conway1]] Mae ei bapur, gyda hen gofnodion y dref, yn adrodd bywyd a marwolaeth tŷ a safodd trwy ryfel Owain Glyndŵr, a gollodd ei gerrig yn arwerthiant Harri VIII, ac a ddaeth o’r ddaear eto yng Nghaerdydd oes Victoria.",
   "|| Urdd | Y Brodyr Pregethwyr, neu’r Dominiciaid, a elwid y Brodyr Duon[[cite:bfc-cr2]]",
   "|| Lle | I’r gorllewin o Gastell Caerdydd, ger glan ddwyreiniol afon Taf, y tu allan i’r porth gorllewinol[[cite:bfc-cr1-1546,bfc-leland]]",
   "|| Llosgwyd | 1404, gyda’r dref, yn rhyfel Owain Glyndŵr (cofnodwyd)[[cite:bfc-conway1]]",
   "|| Cloddiwyd | 1887–88, gan Ardalydd Bute; cynlluniau gan William Frame (archaeoleg)[[cite:bfc-conway1]]",
   "|| Darganfyddiadau | Teils llawr, sêl blwm y Pab Innocent IV, slabiau beddau[[cite:bfc-conway2]]",
   "|| Heddiw | Parc Bute, Caerdydd[[cite:bfc-cr5,crc-ts]]",
   "## Y Brodyr a Bregethai",
   "Math newydd o urdd grefyddol oedd y brodyr yn y drydedd ganrif ar ddeg. Byw ar wahân yng nghefn gwlad a wnâi’r mynachod, ar ystadau mawr; byw yn y trefi a wnâi’r brodyr, ymhlith y bobl, a mynd allan i bregethu. Sant Dominic a sefydlodd Urdd y Brodyr Pregethwyr, a gwisgai ei gwŷr glogyn du dros abid wen, a dyna pam y galwai’r bobl hwy’n Frodyr Duon. Eu harwyddair, ysgrifennodd Conway, oedd ‘Laudare, Benedicere, Praedicare’, moli, bendithio a phregethu, ac roedd eu ffordd o fyw yn uno gweddi’r côr â gwaith y pulpud.[[cite:bfc-conway1]]",
   "Yng Nghymru roedd gan y Brodyr Pregethwyr dai ym Mangor, Rhuddlan, Hwlffordd a Chaerdydd, ymhlith eraill.[[cite:bfc-leland]] Dechreuwyd tŷ Caerdydd yn 1242, yn ôl Cadw.[[cite:bfc-cadw]] Codwyd ei eglwys, ym marn Conway, yn null Seisnig Cynnar yr eglwysi Dominicaidd cyntaf, gyda chorff, dwy eil a ffenestr dri golau tua’r dwyrain.[[cite:bfc-conway1]] Rhoddwyd tiroedd y brodyr iddynt, medd cofnodion y dref, ‘by the Lords of Glamorgan in ancient times’, gan arglwyddi Morgannwg yn yr hen amser.[[cite:bfc-cr1-1546]]",
   "Nid oedd y brodordy o fewn muriau’r dref. Ysgrifennodd John Leland, hynafiaethydd y brenin, a farchogodd trwy Gaerdydd yn nheyrnasiad Harri VIII, fod ‘the Blake Freres House was without Meskin gate’, y tu allan i borth gorllewinol y dref, a enwyd ar ôl y ffordd i Feisgyn.[[cite:bfc-leland]] Safai’n agos at lan chwith afon Taf, rhwng yr afon a’r castell.[[cite:bfc-cr5]] Credai Conway fod pont dros yr afon yn arwain ato, a bod ymwelydd yn dod i mewn trwy gyntedd ar yr ochr orllewinol i’r cloestr.[[cite:bfc-conway1]]",
   "!! bfc-castle",
   "## Nod Tir ar Gyrion y Dref",
   "O fewn ychydig genedlaethau roedd y brodordy wedi dod yn un o fannau sefydlog Caerdydd. Pan roddodd Hugh le Despenser, arglwydd Morgannwg, eu siarter i’r bwrdeiswyr ar 19 Ebrill 1340, gosododd derfynau rhyddfreiniau’r dref ‘from Paynescros on the east, as far as the cross nigh the Friars Preachers on the west’, o Groes Payn yn y dwyrain hyd y groes ger y Brodyr Pregethwyr yn y gorllewin.[[cite:bfc-cr1-1340]] Croes y brodyr a nodai ble y daeth hawliau’r bwrdeiswyr i ben.",
   "Ganrif a hanner yn ddiweddarach roedd cyfrif yr arglwydd yn 1492 yn dal i ddefnyddio’r brodordy i ganfod ei ffordd. Cofnododd renti am ddarnau o dir diffaith bob ochr i ben pont Taf, wrth y ‘hermytage’, ar hyd y briffordd ‘leading from Cardyf towards the house of the Friars Preachers’.[[cite:bfc-cr1-1492]] Safai’r ffordd allan o’r porth gorllewinol, y bont, cell y meudwy a’r brodordy gyda’i gilydd ar gyrion y dref.",
   "Roedd gan Gaerdydd ail dŷ brodyr ar ochr arall y castell. Sefydlwyd y Brodyr Llwyd, y Ffransisgiaid neu’r Brodyr Minor, yn 1280 ar ochr ogleddol Crockherbtown, y stryd a redai tua’r dwyrain o’r castell.[[cite:bfc-cr5]] Ysgrifennodd Leland fod ‘the biggest suburb of the town is caullid Crokerton, and ther was a House of Gray Freres’.[[cite:bfc-leland]] Rhyngddynt, gwasanaethai’r ddwy urdd y dref o ddwy ochr ei muriau.",
   "## Esgob Ymhlith ei Frodyr",
   "Roedd eglwys y Brodyr Duon yn fan claddu i bobl o fri, a’r cyntaf ohonynt ar gof a chadw oedd esgob. Brawd Dominicaidd oedd John o Eaglescliffe a gymerodd ei enw o Eaglescliffe, ger Yarm yn Swydd Durham. Gwasanaethodd am gyfnod gyda Brodyr Duon Llundain, aeth i Rufain a dod yn Benydiwr y Pab. Yn 1318 cynigiodd Edward II ef i esgobaeth Glasgow, ond roedd y gwrthwynebiad yn y ddinas honno mor gryf nes iddo gael teitl Esgob Bethlehem yn lle hynny, ac yn ddiweddarach esgobaeth Connor yn Iwerddon.[[cite:bfc-conway2]]",
   "Trwy fwl ar 20 Mehefin 1323 symudwyd ef i Landaf. Daeth i’w esgobaeth ar 9 Mehefin 1324 a’i llywodraethu am bron i dair blynedd ar hugain. Bu farw ar 2 Ionawr 1347 yn Bishton, a elwid bryd hynny yn Llangadwaladr, ac, yn y geiriau a ddyfynnodd Conway gan yr hanesydd Dominicaidd Raymond Palmer, ‘found his last resting-place amongst his brethren of Cardiff, three miles distant from his episcopal city’, cafodd ei orffwysfa olaf ymhlith ei frodyr yng Nghaerdydd, dair milltir o’i ddinas esgobol.[[cite:bfc-conway2]] Yn frawd hyd y diwedd, dewisodd yr esgob gôr y brodyr yn hytrach na’i eglwys gadeiriol ei hun.",
   "!! bfc-llandaff",
   "Yng nghanol y côr cafodd cloddwyr 1887 fedd a aflonyddwyd, gyda rhannau o sawl corff wedi’u gosod ynddo blith draphlith. Credai Conway mai bedd yr esgob ydoedd.[[cite:bfc-conway2]] I’r gogledd o’r eglwys, yn pwyso yn erbyn y mur fel pe bai wedi’i daflu yno, cawsant garreg fflat fawr o galchfaen cyffredin, chwe throedfedd a chwe modfedd o hyd, dwy droedfedd a phum modfedd o led wrth y pen ac un droedfedd a saith modfedd wrth y troed. Ar hyd ei holl hyd rhed croes fain gyda chylch hy ar bob pen. Nid oes arysgrif arni, a thybiai Conway mai hon efallai oedd yr union slab a orchuddiai’r Esgob John.[[cite:bfc-conway2]]",
   "## Tân 1404",
   "Yna daeth y rhyfel mwyaf yn hanes Cymru’r Oesoedd Canol. Cyhoeddwyd Owain Glyndŵr yn Dywysog Cymru yn 1400, ac erbyn 1403 roedd y gwrthryfel wedi lledu i’r de. Yn hydref y flwyddyn honno pwysodd gwŷr Owain yn galed ar Gaerdydd, a methodd llu o Ddyfnaint â’i hachub. Yn 1404 cipiwyd y dref a’i llosgi, ac ildiodd garsiwn y castell.[[cite:cf-wylie-1404]] Dywed hanes y castell ei hun i Owain dorri trwy’r porth gorllewinol, yr union borth y safai’r Brodyr Duon y tu allan iddo, a rhoi’r castell a’r dref ar dân.[[cite:cf-cc-despensers]]",
   "!! bfc-owain",
   "Arbedodd Owain un tŷ yng Nghaerdydd: tŷ’r Brodyr Llwyd yn Stryd Crockerstone. Collodd y brodyr eu llyfrau a’u cwpanau cymun, ond gadawyd eu tŷ ar ei draed.[[cite:cf-wylie-1404]] Mae hanes y castell ei hun yn rhoi’r rheswm: y Brodyr Llwyd a roddodd gladdedigaeth Gristnogol i Llywelyn Bren, arglwydd Senghennydd a roddwyd i farwolaeth yng Nghaerdydd yn 1317.[[cite:cf-cc-despensers]] Bu’r Ffransisgiaid yn gyfeillion i Owain o’r dechrau; yn 1400 roedd y brenin wedi gyrru’r Ffransisgiaid o Lan-faes ym Môn am yr union reswm hwnnw.[[cite:b3h-brad-friars]]",
   "Nid arbedwyd y Brodyr Duon y tu allan i’r porth gorllewinol. ‘The church suffered in the general conflagration,’ ysgrifennodd Conway, ‘when, in 1404, Owen Glyndwr set fire to the entire town, excepting only Crockerstone Street.’ Dioddefodd yr eglwys yn y tân mawr pan roddodd Owain y dref gyfan ar dân ac eithrio Stryd Crockerstone.[[cite:bfc-conway1]] Pan ddatguddiwyd y muriau yn 1887 gellid darllen arwyddion y tân hwnnw o hyd. Bu’r eglwys yn hwy unwaith: cafodd Conway olion fod corff yr eglwys wedi ymestyn i tua 120 troedfedd cyn 1404, tra dangosai’r gwaith maen yn y gornel ogledd-orllewinol fod yr eglwys a ailgodwyd yn fyrrach.[[cite:bfc-conway1]]",
   "Ailgododd y brodyr. Gan eu bod yn rhwym i ganu’r gwasanaeth dyddiol gyda’i gilydd, rhesymodd Conway fod y côr ‘must have been the first to rise from its ashes’, mai hwnnw oedd y cyntaf i godi o’r lludw. Ni chofnodwyd sut y cafwyd yr arian; nododd fod rhoddion brenhinol wedi ailgodi tai Dominicaidd Bangor a Beverley.[[cite:bfc-conway2]]",
   "Ac nid oedd y Dominiciaid yn sefyll ar wahân i achos Owain. Yn gynnar yn 1406 daeth dau o genhadon Owain, y brawd Dominicaidd Hugh Eddowyer a Morris Kery, â neges Brenin Ffrainc iddo, gan ei gyrraedd ar 8 Mawrth.[[cite:wi-canolfan-pennal2]] Cariai Dominiciad fusnes Tywysog Cymru rhwng llysoedd Ewrop yn yr union flynyddoedd pan oedd eglwys ei frodyr yng Nghaerdydd yn codi eto o’r tân.",
   "## Rhoddion Pobl Morgannwg",
   "Yn y ganrif wedi’r rhyfel bu’r brodordy fyw ar roddion pobl y dref a’r sir. Cofiodd Adda o Frynbuga, croniclydd rhyfel Owain, frodyr Caerdydd yn ei ewyllys, gan adael arian at ddeg ar hugain o offerennau dros ei enaid i gymdeithasau’r Brodyr Minor a’r Brodyr Pregethwyr yn y dref.[[cite:b3h-usk-will]]",
   "Dengys ewyllysiau 1504 yr un gofal. Gadawodd David Mathew o Totworth yn Swydd Gaerloyw roddion i eglwys Radur, eglwys Sain Ffagan, abatai Castell-nedd a Llantarnam, a’r Brodyr Llwyd a’r Brodyr Pregethwyr yng Nghaerdydd. Ar 16 Chwefror y flwyddyn honno gadawodd Syr David William, rheithor Drenewydd yn Notais, bum swllt i ‘the Friars Preachers of the Town of Kerdiff’ a phum swllt i’r Brodyr Minor.[[cite:bfc-cr3-wills]] Brodyr eu gwlad eu hunain oedd y rhain, a chofiai bonedd a chlerigwyr Morgannwg hwy ar ddiwedd eu hoes.",
   "Roedd yr eglwys yn hardd oddi mewn. Codwyd tua dwsin o deils llawr cyfan a llawer o rai toredig yn 1887, o glai wedi’i grasu’n dda, a fu unwaith â gwydredd llachar, yn wyrdd tywyll gyda phatrymau melyn. Dengys un fleur-de-lys gydag adar o fewn band crwn; un arall, chwarter patrwm mwy o bedairdail, cylchoedd a fleurs-de-lys; trydedd, darian â thri llew herodrol; pedwaredd, geffyl a marchog â chleddyf wedi’i godi. Roedd un deilsen ymyl â phatrwm dail gwinwydd. Tybiai Conway mai palmant y cysegr oeddent unwaith.[[cite:bfc-conway2]]",
   "Roedd gan y brodyr gerddoriaeth hefyd. Ymhlith dodrefn eu festri roedd ‘a peyer of orgaynys’, pâr o organau, a daeth eu cloch, cloch y ‘black Frears of Kardiff’, i ben yn Llundain gyda groser o’r enw John Coore wedi iddi gael ei hanfon cyn belled â Bryste.[[cite:bfc-conway2]]",
   "## Diwedd y Brodordy",
   "Daeth y diwedd dan Harri VIII, pan ddiddymwyd pob tŷ crefyddol yng Nghymru a Lloegr a chymryd ei eiddo gan y Goron. Pennaeth olaf tŷ Caerdydd a enwir yn y cofnodion oedd Robert Miles, ‘late Master and Provincial of the Black Friars of Cardiff’. Cyn y diwedd prydlesodd i Lewis Johns, clerc, am ei oes, y tŷ a alwai’r brodyr yn Ffreutur, gyda’i ardd; barn cofnodion y dref yw mai ymgais ofer oedd hon i gadw’r eiddo mewn dwylo cyfeillgar.[[cite:bfc-cr3-aug]]",
   "Ni lwyddodd. Penododd comisiynwyr y brenin Lewis Blethyn i werthu, at ddefnydd y brenin, ‘all the timber, stone, glass, iron and tile upon the church, dortor and cloister’ y Brodyr Duon, pob pren, carreg, gwydr, haearn a theilsen ar yr eglwys, yr hundy a’r cloestr, gan gadw’n ôl dŷ yn unig i’r tenant fyw ynddo. Aeth y cyfan am £10 i Thomas Lychefeld o Gaerdydd, a werthodd hanner ymlaen. Yna tynnodd John Lambert, capiwr, a Jane Lycheffelde, gweddw, furiau, ffenestri a choed y Ffreutur i lawr, a dygodd Lewis Johns hwy gerbron Llys yr Ychwanegiadau.[[cite:bfc-cr3-aug]]",
   "Prydleswyd y safle ei hun i Thomas Lichefeld, un o brif fasnachwyr Caerdydd a’i beili fwy nag unwaith, am un mlynedd ar hugain. Yn 1546 gwerthodd y brenin eiddo’r Brodyr Duon a’r Brodyr Llwyd i James Gunter, yn amodol ar y prydlesau.[[cite:bfc-cr1-1546]] Yn ddiweddarach aeth y Brodyr Duon i Syr William Herbert, ŵyr Syr George Herbert, a werthodd y safle eto rhwng 1570 a 1586.[[cite:bfc-cr2]] Gwell fu hanes adeilad y Brodyr Llwyd: gwnaeth yr Herbertiaid blasty ar y safle hwnnw a’i alw’n ‘The Friars’.[[cite:bfc-cr2,bfc-cr5]]",
   "## Bythynnod ar Lan Taf",
   "Aeth yr hyn a adawyd o’r Brodyr Duon yn gartrefi. Gosododd yr Herbertiaid yr hen dŷ yn dai ar wahân i bysgotwyr ac eraill.[[cite:bfc-cr5]] Cofiai William Luke Evans, a wasanaethodd y fwrdeistref am flynyddoedd lawer fel Arolygydd Pwysau a Mesurau ac a oedd yn bedwar a phedwar ugain pan argraffwyd ei atgofion yn 1905, fod ‘the Black Friars buildings were in existence about the year 1830, in the Cooper’s Fields, and were inhabited by the Lucas family’, fod adeiladau’r Brodyr Duon yn sefyll tua 1830 yng Nghaeau Cooper a theulu Lucas yn byw ynddynt.[[cite:bfc-cr5-evans]]",
   "Hen deulu o bysgotwyr Caerdydd oedd y Lucasiaid. Cofiai Evans yr hen James Lucas yn boddi wrth geisio glanio ei gorwgl ‘opposite the Black Friars’, gyferbyn â’r Brodyr Duon, mewn llif mawr ar afon Taf, a Mr J. Lucas diweddarach yn tynnu eog o’i gorwgl lle safodd y Royal Hotel wedyn.[[cite:bfc-cr5-evans]] Roedd y corwgl, cwch bach crwn afonydd Cymru, yn dal wrth ei waith dan y muriau lle cadwai’r brodyr eu pysgodfeydd gynt.",
   "Tynnwyd yr hen adeiladau i lawr yn gynnar yn y bedwaredd ganrif ar bymtheg.[[cite:bfc-cr5]] Erbyn i ddynion Bute ddechrau cloddio, dim ond hanes adfeilion a bythynnod oedd ar ôl.[[cite:bfc-conway1]]",
   "## Cloddio Bute",
   "Unwaith y cafwyd y safle, ysgrifennodd Conway, ‘pursued assiduously his explorations until the whole design of the buildings lay exposed’: daliodd Bute ati’n ddyfal nes bod cynllun cyfan yr adeiladau yn y golwg. Lluniodd William Frame, pensaer Bute, gynlluniau manwl o bopeth a gafwyd.[[cite:bfc-conway1]] Cymharodd Conway hwy â thai Dominicaidd mewn mannau eraill, yng Nghaergaint, Norwich, Lancaster a Chaerloyw, gan fod y Brodyr Duon yn adeiladu ar gynllun cyffredin.[[cite:bfc-conway1]]",
   "Calon y brodordy oedd cwrt y cloestr, sgwâr o tua 80 wrth 85 troedfedd, a oedd ‘invariably the burying-place of the friars’, man claddu’r brodyr bob amser. Rhedai rhodfeydd y cloestr o amgylch ei ochrau dwyreiniol, gogleddol a gorllewinol, a chaeai’r eglwys yr ochr ddeheuol, ei heil ogleddol yn gwasanaethu fel y bedwaredd rodfa i orymdeithiau.[[cite:bfc-conway1]] Mesurai’r eglwys 107 troedfedd wrth 60 y tu mewn, a’i chôr ar ei ben ei hun 80 troedfedd wrth 28. Ychydig o gerrig y côr oedd ar ôl, oherwydd, yng ngeiriau Conway, ‘suffered severely from marauding hands’: dioddefodd yr adeilad yn drwm dan ddwylo ysbeilwyr, a chariwyd ei gerrig ymaith i adeiladau eraill, ond dangosai gwelyau o goncrit, calch a morter ei linellau.[[cite:bfc-conway1]]",
   "I’r gogledd o’r côr gorweddai’r festri. Byddai’r llyfrgell a’r cabidyldy, ym marn Conway, wedi bod i fyny’r grisiau uwchben y cloestr dwyreiniol, a chelloedd bach y brodyr uwchben y rhesi gogleddol a gogledd-orllewinol. Cafwyd lle tân y gegin, ac wrth ei hymyl y ffreutur, tua 45 wrth 18 troedfedd. Yn y gornel ogledd-ddwyreiniol bellaf datguddiodd y cloddwyr ffynnon a draen agored.[[cite:bfc-conway2]]",
   "## Sêl y Pab a Dwy Slab Bedd",
   "Ymhlith y rwbel cafodd y cloddwyr fwla plwm, y sêl a grogai wrth lythyr pab, dwy fodfedd ar draws. Dengys un ochr bennau’r apostolion Pedr a Paul gyda’r llythrennau S. PE. ac S. PA.; ar yr ochr arall darllenir, mewn llythrennau Rhufeinig hy, INNOCENTIUS IIII. Teyrnasodd y Pab Innocent IV o 1243 hyd 1254, felly o’r cyfnod hwnnw y daw’r sêl.[[cite:bfc-conway2]] Gwyddai Conway am saith bwl gan y pab hwn i Frodyr Duon Lloegr, dim un ohonynt i Gaerdydd, a chredai i hon grogi wrth roddiad maddeuant i ryw berson o fri a gladdwyd yn yr eglwys, gan i sêl debyg gael ei chanfod ar wddf corff a gladdwyd yn Ipswich.[[cite:bfc-conway2]]",
   "Y tu hwnt i ddrws gorllewinol yr eglwys gorweddai ail slab bedd, llai na’r cyntaf, gyda chroes fwy addurnedig a rhywbeth tebyg i wyneb wrth y pen. Ar hyd ei hymyl chwith rhed arysgrif mewn Ffrangeg Normanaidd: ‘… FEME MICHEL ROFIM GIT ICI’, yma y gorwedd gwraig Michael Rofim.[[cite:bfc-conway2]] Collwyd ei henw ei hun gyda’r darn toredig o’r garreg. Ger pen dwyreiniol yr eil ddeheuol cafwyd bedd arall â chyrff yn y golwg ynddo; adroddodd Conway fod y rhain ‘have been since respectfully enclosed in brick’, wedi’u hamgáu’n barchus mewn brics.[[cite:bfc-conway2]]",
   "## Y Muriau yn y Parc",
   "Ni chuddiodd Bute y brodordy eto. Erbyn 1905 gallai hanesydd y dref ysgrifennu bod ei sylfeini ‘accurately marked out in the Castle Grounds’, wedi’u nodi’n fanwl yn nhir y castell, a bod olion y Brodyr Llwyd i’w gweld o hyd yng ngardd Bute ger Parc Cathays.[[cite:bfc-cr5]] Yn 1947 rhoddodd pumed Ardalydd Bute Gastell Caerdydd a’i barc i bobl Caerdydd, a daeth tir y castell yn Barc Bute, yn agored i bawb.[[cite:crc-ts]] Mae cynllun yr eglwys ac adeiladau’r brodordy wedi’i osod allan yno o hyd mewn muriau isel a llwybrau, ymhlith y coed rhwng y castell ac afon Taf.[[cite:bfc-cadw]]",
   "Hanes hir yw’r hanes y maent yn ei nodi. Daeth brodyr i Gaerdydd yn y drydedd ganrif ar ddeg i bregethu i bobl y dref. Nododd eu croes derfynau rhyddfreiniau’r bwrdeiswyr yn 1340. Dewisodd esgob Dominicaidd Llandaf orwedd yn eu plith. Llosgodd eu heglwys yn rhyfel Owain Glyndŵr a chododd eto, tra cariai brawd Dominicaidd fusnes Owain at Frenin Ffrainc. Gadawodd bonedd a chlerigwyr Morgannwg arian iddynt yn eu hewyllysiau, ac ar y diwedd gwerthodd y Goron eu gwydr, eu haearn a’u cerrig am £10.",
   "Ceidw’r muriau isel ym Mharc Bute gynllun y tŷ hwnnw fel y cafodd dynion Bute ef yn 1887 ac fel y disgrifiodd y Tad Conway ef yn 1889: y cloestr lle claddwyd y brodyr, yr eglwys hir gyda’i theils gwyrdd a melyn, y côr lle gorweddai’r esgob. Mae llwybrau’r parc yn rhedeg wrth eu hymyl ar y ffordd i’r ddinas. Sylfeini un o dai gweddi hynaf Caerdydd ydynt, ac maent yn perthyn i hanes Cymru mor sicr â’r castell wrth eu hymyl.",
  ],
)

CITES = {
    "bfc-conway1": _src("J. P. Conway, Archaeologia Cambrensis, 1889", "J. P. Conway, Archaeologia Cambrensis, 1889",
        "The Black Friars of Cardiff: Recent Excavations and Discoveries (pp. 97–99)",
        "The Rev. John Placid Conway, Archaeologia Cambrensis, 5th series, volume 6, no. 22 (April 1889), pages 97–105, read at Cowbridge, August 1888; Internet Archive",
        "Y Parch. John Placid Conway, Archaeologia Cambrensis, 5ed gyfres, cyfrol 6, rhif 22 (Ebrill 1889), tudalennau 97–105, a ddarllenwyd yn y Bont-faen, Awst 1888; Internet Archive",
        "In 1887 the Marquess of Bute brought to light the priory and church of the Black Friars, ‘of which all traces had disappeared’; ruins west of the castle had given place to cottages; plans by William Frame, architect to Lord Bute; approached by a bridge over the Taff beyond the Meskin or western gate; porch on the west; cloister-garth about 80 by 85 feet, the burying place of the friars; cloister on east, north and west; the north aisle served as the south cloister; a common Dominican plan (Canterbury, Norwich, Lancaster, Gloucester); choir 80 by 28 feet; stones used for other buildings; ‘The church suffered in the general conflagration, when, in 1404, Owen Glyndwr set fire to the entire town, excepting only Crockerstone Street’; motto Laudare, Benedicere, Praedicare; the choir first to rise after 1404; church 107 by 60 feet, nave about 120 feet before 1404, the later church shorter; Early English, nave and two aisles, triple-light east window.",
        "Yn 1887 datguddiodd Ardalydd Bute frodordy ac eglwys y Brodyr Duon; cynlluniau William Frame; y tu hwnt i borth Meskin; cyntedd gorllewinol; llain y clas tua 80 wrth 85 troedfedd, man claddu’r brodyr; côr 80 wrth 28 troedfedd; tân 1404, ac eithrio Stryd Crockerstone; yr arwyddair; eglwys 107 wrth 60 troedfedd, yn hwy cyn 1404; dull Seisnig Cynnar.",
        _AC, lang="en"),
    "bfc-conway2": _src("J. P. Conway, Archaeologia Cambrensis, 1889", "J. P. Conway, Archaeologia Cambrensis, 1889",
        "The Black Friars of Cardiff: Recent Excavations and Discoveries (pp. 100–105)",
        "The Rev. John Placid Conway, Archaeologia Cambrensis, 5th series, volume 6, no. 22 (April 1889), pages 97–105, with figures of the tiles, the bulla and the slabs; Internet Archive",
        "Y Parch. John Placid Conway, Archaeologia Cambrensis, 5ed gyfres, cyfrol 6, rhif 22 (Ebrill 1889), tudalennau 97–105, gyda lluniau o’r teils, y bwla a’r slabiau; Internet Archive",
        "About a dozen whole tiles, 5 to 5¾ inches square, deep green with yellow designs: fleur-de-lys with birds in a circular band; quatrefoils, circles and fleur-de-lys; a shield with three lions; a horse and rider with a sword; a vine-leaf border tile; probably the sanctuary floor. A lead bulla of Innocent IV, 2 inches across, 1243–54, heads of Peter and Paul, S. PE., S. PA., INNOCENTIUS IIII; seven bulls of this pope to the English Black Friars, none for Cardiff; probably from an indulgence for a person buried in the church, as at Ipswich. John de Egglescliffe, Dominican, of Eaglescliffe near Yarm, Black Friars of London, Pope’s Penitentiary; recommended for Glasgow 1318, titular Bishop of Bethlehem 1319, Connor 1322; translated to Llandaff by bull of 20 June 1323, arrived 9 June 1324; died 2 January 1346–7 at Bishton (Llancadwaladr), buried ‘amongst his brethren of Cardiff, three miles distant from his episcopal city’ (Palmer); the disturbed tomb in the choir; the limestone slab 6 ft 6 in long, 2 ft 5 in and 1 ft 7 in wide, cross with a circle at each end, perhaps Egglescliffe’s; the slab beyond the west door, ‘… feme michel rofim git ici’; bodies at the east end of the south aisle enclosed in brick; the vestry north of the choir, ‘a peyer of orgaynys’ and the bell of the ‘black Frears of Kardiff’ that went to John Coore, grocer, of London, by way of Bristol; library and chapter house upstairs, cells on the north; kitchen fireplace, refectory 45 by 18 feet; well and open drain at the north-east corner; royal gifts rebuilt Bangor and Beverley.",
        "Teils gwyrdd a melyn (fleur-de-lys ac adar, tri llew, marchog); bwla Innocent IV (1243–54); John o Eaglescliffe, esgob Llandaf 1323–1347, a gladdwyd ymhlith ei frodyr yng Nghaerdydd; y slab â chroes a dau gylch; slab gwraig Michael Rofim; yr organau a’r gloch; y gegin, y ffreutur, y ffynnon.",
        _AC, lang="en"),
    "bfc-leland": _src("Dugdale, Monasticon, 1846", "Dugdale, Monasticon, 1846",
        "Monasticon Anglicanum, new edition (1846), the friaries: Friars Preachers and Friars Minors in Wales",
        "Sir William Dugdale, enlarged by J. Caley, H. Ellis and B. Bandinel; Internet Archive",
        "Syr William Dugdale, wedi’i helaethu gan J. Caley, H. Ellis a B. Bandinel; Internet Archive",
        "Houses of the Friars Preachers listed at Bangor, Rhuddlan, Cardiff and Haverford; of Cardiff, Leland says ‘The Blake Freres House was without Meskin gate’; of the Grey Friars, Leland, Itinerary vol. iv, p. 55: ‘The biggest suburb of the town is caullid Crokerton, and ther was a House of Gray Freres.’",
        "Tai’r Brodyr Pregethwyr ym Mangor, Rhuddlan, Caerdydd a Hwlffordd; geiriau Leland am y Brodyr Duon y tu allan i borth Meskin ac am y Brodyr Llwyd yn Crokerton.",
        _DUG, lang="en"),
    "bfc-cr1-1340": _src("Cardiff Records, vol. I", "Cardiff Records, cyf. I",
        "Charter of Hugh le Despenser, 19 April 1340 (pp. 20–26)",
        "John Hobson Matthews (ed.), Cardiff Records, volume I (1898); Internet Archive",
        "John Hobson Matthews (gol.), Cardiff Records, cyfrol I (1898); Internet Archive",
        "The bounds of the burgesses’ liberties: ‘from Paynescros on the east, as far as the cross nigh the Friars Preachers on the west’.",
        "Terfynau’r rhyddfreiniau: o Groes Payn yn y dwyrain hyd y groes ger y Brodyr Pregethwyr yn y gorllewin.",
        _CR1, lang="en"),
    "bfc-cr1-1492": _src("Cardiff Records, vol. I", "Cardiff Records, cyf. I",
        "Ministers’ Accounts, 1492 (p. 176)",
        "John Hobson Matthews (ed.), Cardiff Records, volume I (1898); Internet Archive",
        "John Hobson Matthews (gol.), Cardiff Records, cyfrol I (1898); Internet Archive",
        "New rent for parcels of waste land lying by the ‘hermytage’ on each side of the head of the bridge of Taff, extending from the highway leading from Cardyf towards the house of the Friars Preachers and the ‘heremytage’.",
        "Rhent am dir diffaith wrth y ‘hermytage’ bob ochr i ben pont Taf, ar hyd y briffordd o Gaerdydd tua thŷ’r Brodyr Pregethwyr.",
        _CR1, lang="en"),
    "bfc-cr1-1546": _src("Cardiff Records, vol. I", "Cardiff Records, cyf. I",
        "Patent Rolls: the grant to James Gunter, 1546 (pp. 444–453)",
        "John Hobson Matthews (ed.), Cardiff Records, volume I (1898); Internet Archive",
        "John Hobson Matthews (gol.), Cardiff Records, cyfrol I (1898); Internet Archive",
        "The grant to James Gunter in 1546 of the confiscated possessions of the Dominican and Franciscan convents at Cardiff; the house of the Dominicans west of the castle, near the eastern bank of the Taff; the lands given to them ‘by the Lords of Glamorgan in ancient times’; on their suppression the Black Friars’ premises leased to Thomas Lichefeld for 21 years and those of the Grey Friars to John White; Lichefeld one of the principal merchants of Cardiff, chosen bailiff more than once; the Particulars: ‘The late house or priory of the Friars Preachers of Cardyf’, with the site, demesne and other lands.",
        "Rhoi eiddo’r Dominiciaid a’r Ffransisgiaid i James Gunter yn 1546; tŷ’r Dominiciaid i’r gorllewin o’r castell ger glan ddwyreiniol Taf; tiroedd a roddwyd gan arglwyddi Morgannwg; prydles i Thomas Lichefeld am 21 mlynedd.",
        _CR1, lang="en"),
    "bfc-cr2": _src("Cardiff Records, vol. II", "Cardiff Records, cyf. II",
        "The Cardiff Friars (pp. 15–16)",
        "John Hobson Matthews (ed.), Cardiff Records, volume II (1900); Internet Archive",
        "John Hobson Matthews (gol.), Cardiff Records, cyfrol II (1900); Internet Archive",
        "The house of the Black Friars, Dominicans, or Friars Preachers, was between the castle and the river Taff; acquired by Sir William Herbert, grandson of Sir George Herbert, and sold again by him between 1570 and 1586; the site now belongs to the Marquess of Bute; the Grey Friars at Crockherbtown; Sir William built the mansion known as the Friars on their site.",
        "Tŷ’r Brodyr Duon rhwng y castell ac afon Taf; Syr William Herbert, ŵyr Syr George, a’i gwerthodd rhwng 1570 a 1586; plasty’r Friars ar safle’r Brodyr Llwyd.",
        _CR2, lang="en"),
    "bfc-cr3-aug": _src("Cardiff Records, vol. III", "Cardiff Records, cyf. III",
        "Augmentation Proceedings, 1540–1553 (pp. 27–29)",
        "John Hobson Matthews (ed.), Cardiff Records, volume III (1901); Internet Archive",
        "John Hobson Matthews (gol.), Cardiff Records, cyfrol III (1901); Internet Archive",
        "Lewis Johns, clerk: Robert Miles, late Master and Provincial of the Black Friars of Cardiff, demised to him for life the house the friars called their Frater, with a garden; John Lambert, capper, and Jane Lycheffelde, widow, pulled down its walls, windows and timber; the King’s Commissioners appointed Lewis Blethyn to sell all the timber, stone, glass, iron and tile upon the church, dortor and cloister, reserving a house for the farmer; sold for £10 to Thomas Lychefeld, who parted with a moiety to the defendants. The editor: ‘a futile attempt by the Dominicans to retain control of their property through the medium of a trustee’.",
        "Robert Miles, Meistr olaf y Brodyr Duon; y Ffreutur a roddwyd i Lewis Johns; Lewis Blethyn yn gwerthu pren, carreg, gwydr, haearn a theils yr eglwys, yr hundy a’r clas am £10 i Thomas Lychefeld.",
        _CR3, lang="en"),
    "bfc-cr3-wills": _src("Cardiff Records, vol. III", "Cardiff Records, cyf. III",
        "Wills of 1504 (pp. 103–104)",
        "John Hobson Matthews (ed.), Cardiff Records, volume III (1901); Internet Archive",
        "John Hobson Matthews (gol.), Cardiff Records, cyfrol III (1901); Internet Archive",
        "David Mathew of Totworth, co. Glouc., will dated 2 April 1504: legacies to the church of Radyr, St Fagans, Neath and Llantarnam abbeys, the Grey Friars of Cardiff and the Friars Preachers of Cardiff. Sir David William, rector of Newton Nottage, 16 February 1504: to the Friars Preachers of the Town of Kerdiff 5s., to the Friars Minors of the said town 5s.",
        "Ewyllys David Mathew o Totworth, 1504, a Syr David William, rheithor Drenewydd yn Notais, 1504: rhoddion i Frodyr Pregethwyr a Brodyr Minor Caerdydd.",
        _CR3, lang="en"),
    "bfc-cr5": _src("Cardiff Records, vol. V", "Cardiff Records, cyf. V",
        "Glossary of place-names: Blackfriars and Greyfriars",
        "John Hobson Matthews (ed.), Cardiff Records, volume V (1905); Internet Archive",
        "John Hobson Matthews (gol.), Cardiff Records, cyfrol V (1905); Internet Archive",
        "BLACKFRIARS: the convent of Dominicans, situate close to the left bank of the Taff, between that river and Cardiff Castle; at the Suppression granted to the Herbert family, who let out the house in separate tenements to fishermen and others; demolished early in the 19th century, but its foundations are accurately marked out in the Castle Grounds. GREYFRIARS: on the north side of Crockherbtown, its remains still seen in Lord Bute’s garden, adjoining Cathays Park; founded 1280; granted to the Herberts, who rebuilt the house for their residence and called it ‘The Friars’.",
        "Y Brodyr Duon ger glan chwith Taf rhwng yr afon a’r castell; tai i bysgotwyr; dymchwelwyd yn gynnar yn y 19eg ganrif; sylfeini wedi’u nodi yn nhir y castell. Y Brodyr Llwyd, sefydlwyd 1280; plasty’r Friars.",
        _CR5, lang="en"),
    "bfc-cr5-evans": _src("Cardiff Records, vol. V", "Cardiff Records, cyf. V",
        "Reminiscences of Old Inhabitants: William Luke Evans (pp. 317–323)",
        "John Hobson Matthews (ed.), Cardiff Records, volume V (1905); Internet Archive",
        "John Hobson Matthews (gol.), Cardiff Records, cyfrol V (1905); Internet Archive",
        "Mr William Luke Evans, eighty-four, for many years Inspector of Weights and Measures: ‘The Black Friars buildings were in existence about the year 1830, in the Cooper’s Fields, and were inhabited by the Lucas family’; old Mr James Lucas, fisherman, drowned landing his coracle opposite the Black Friars in a great flood of the Taff; Mr J. Lucas drawing salmon from his coracle at the site of the present Royal Hotel.",
        "Atgofion William Luke Evans: adeiladau’r Brodyr Duon yn sefyll tua 1830 yng Nghaeau Cooper, teulu Lucas yn byw ynddynt; y corwgl a’r eog.",
        _CR5, lang="en"),
    "bfc-cadw": _src("Cadw, Remains of Black Friars", "Cadw, Olion y Brodyr Duon",
        "Remains of Black Friars, Bute Park (listed building 13663; scheduled monument GM173)",
        "Cadw, Full Report for Listed Buildings, reference 13663",
        "Cadw, Adroddiad Llawn Adeiladau Rhestredig, cyfeirnod 13663",
        "Begun 1242 by the Dominican Friars; mouldings from the site suggest an early fourteenth-century date for the church; confiscated in 1538; excavated for the third Marquess of Bute in 1887, and later the plan of the church and domestic buildings marked out by low brick walls and paths; church to the south with a four-bay nave and narrow chancel, cloister to the north with refectory and infirmary beyond; a nineteenth-century grave slab commemorating John de Ecclescliffe in the area of the church; scheduled ancient monument GM173.",
        "Dechreuwyd 1242 gan y Brodyr Dominicaidd; cloddiwyd i drydydd Ardalydd Bute yn 1887, ac wedyn nodwyd cynllun yr eglwys a’r adeiladau domestig â muriau brics isel a llwybrau; heneb gofrestredig GM173.",
        "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13663", lang="en"),
}

WIRE = {
 "black-friars-of-cardiff": dict(cy_slug="brodyr-duon-caerdydd", picture="c:Aerial view of Cardiff Castle.jpg",
   related=["newton-nottage", "first-welsh-town-charters", "penrhys"], subjects=["faith", "buildings"], dwb=[],
   refs=[
   (_W, "John Placid Conway", "The Black Friars of Cardiff: Recent Excavations and Discoveries", "Archaeologia Cambrensis, 5th series, volume 6, 1889, pages 97–105 (Internet Archive)",
    "The account of Lord Bute’s dig, read at Cowbridge in 1888, with the plan, the tiles, the papal seal and the grave slabs.",
    "Hanes cloddio Bute, a ddarllenwyd yn y Bont-faen yn 1888, gyda’r cynllun, y teils, sêl y pab a’r slabiau beddau.",
    _AC),
   (_W, "John Hobson Matthews (ed.)", "Cardiff Records, volumes I–V", "Cardiff Corporation, 1898–1905 (Internet Archive)",
    "The town’s charters, accounts, wills and Dissolution papers, with the editor’s notes on the friars.",
    "Siarteri, cyfrifon, ewyllysiau a phapurau Diddymu’r dref, gyda nodiadau’r golygydd ar y brodyr.",
    _CR1),
   (_W, "Sir William Dugdale", "Monasticon Anglicanum, new edition", "1846 (Internet Archive)",
    "The great survey of the religious houses, with Leland’s notes on the friars of Cardiff.",
    "Yr arolwg mawr o’r tai crefyddol, gyda nodiadau Leland ar frodyr Caerdydd.",
    _DUG),
 ]),
}
