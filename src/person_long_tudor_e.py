"""The fuller person pages of Tudor and Stuart Wales, part five: the two new people of the silver and lead long read
(src/silver.py, which adds them to the people of the site), 17 November 2026: Thomas Bushell, master of the King's Mint at
Aberystwyth, and Sir Carbery Pryse of Gogerddan, who broke the Crown's hold on the mines of Wales.
See src/person_long.py for the format. Sources read November 2026: Wikipedia on Thomas Bushell, Westminster Abbey on his
burial, the Welsh Journals article on Bushell and the Cardiganshire mines, Coincraft and the Oxford Numismatic Society on
the mints, the Dictionary of Welsh Biography on the Pryse family, and the Northern Mine Research Society on Esgair Hir.
The sv-* chips are in src/silver.py.
"""
from silver import FIGS as _SF, LEWIS, BOON, WALLER, PETTUS

CITES = {
    "sv-remonstrance": dict(short=("Thomas Bushell, 1641", "Thomas Bushell, 1641"), t="A just and true remonstrance of His Majesties mines-royall",
                            by=("Thomas Bushell (1641), on Wikimedia Commons", "Thomas Bushell (1641), ar Wikimedia Commons"),
                            note=("Bushell’s own account of his work in the royal mines of Wales, printed in 1641.",
                                  "Hanes Bushell ei hun o’i waith ym mwynfeydd brenhinol Cymru, a argraffwyd yn 1641."),
                            url="https://commons.wikimedia.org/wiki/File:A_just_and_true_re-_monstrance_of_His_majesties_mines-royall._1641_(IA_bim_early-english-books-1641-1700_a-just-and-true-re-mons_bushell-thomas_1641).pdf", lang="en"),
    "sv-abbey": dict(short=("Westminster Abbey", "Abaty Westminster"), t="Thomas Bushell",
                     by=("Westminster Abbey", "Abaty Westminster"),
                     note=("Born at Cleeve Prior in Worcestershire; buried on 24 April 1674 in the Little Cloister of Westminster Abbey, with no gravestone or monument.",
                           "Ganed yn Cleeve Prior yn Swydd Gaerwrangon; claddwyd ar 24 Ebrill 1674 yn y Clwysty Bach yn Abaty Westminster, heb garreg fedd na chofeb."),
                     url="https://www.westminster-abbey.org/abbey-commemorations/commemorations/thomas-bushell", lang="en"),
}
LONG = {}

# ---------------------------------------------------------------- Thomas Bushell
LONG["thomas-bushell"] = dict(
    en=[
        "Thomas Bushell was the man who brought a royal mint to Wales. He drained the drowned silver mines of Cardiganshire, set up the King’s Mint in Aberystwyth Castle in 1637, and when the Civil War came he carried Welsh silver to the King and coined it for his cause.[[cite:sv-bushell-wiki,sv-journal]]",
        "|| Born | About 1594, Cleeve Prior, Worcestershire",
        "|| Master | Sir Francis Bacon, the philosopher, in his youth",
        "|| The mines | Lessee of the royal mines of Cardiganshire from 1636",
        "|| The mint | Aberystwyth Castle, from 30 July 1637",
        "|| His mark | A little open book",
        "|| Died | 1674; buried in the cloisters of Westminster Abbey",
        "## Bacon’s servant",
        "Bushell was born about 1594 at Cleeve Prior in Worcestershire. As a boy of fifteen he entered the service of Sir Francis Bacon, the philosopher and Lord Chancellor, and it was from Bacon that he learnt to think about the hidden riches of the earth and how to reach them.[[cite:sv-abbey,sv-bushell-wiki]] After Bacon’s fall from office he lived on his small estate at Enstone in Oxfordshire, where he made a famous grotto of waterworks that Charles I came to see.[[cite:sv-bushell-wiki]]",
        "## The drowned mines",
        "Sir Hugh Myddelton had made a fortune from the silver-lead mines of north Cardiganshire, but after his death in 1631 the workings were said to be ‘drowned by water’. On 14 October 1636 Bushell bought the lease from Myddelton’s widow, Dame Elizabeth, and in January 1637 he was granted the royal mines in Wales.[[cite:sv-journal,sv-bushell-wiki]]",
        "His answer to the water was Bacon’s old idea. Instead of pumping it up from the top, he drove long levels, or adits, into the hillsides at the Darren, Goginan and Cwmsymlog, so that the water ran out by itself and the miners could follow the veins deeper.[[cite:sv-journal]] In 1641 he told the story of this work himself, in a little book called A Just and True Remonstrance of His Majesty’s Mines-Royal.[[cite:sv-remonstrance]]",
        "!! cwmsymlog",
        "## The mint at Aberystwyth",
        "The silver still had to be carried across the mountains and all the way to the Tower of London to be coined. Bushell asked the King to let him coin it where it was dug, and on 30 July 1637 his petition was granted: a royal mint in Aberystwyth Castle, with Bushell as its warden and master-worker.[[cite:sv-journal,sv-bushell-wiki]]",
        "From 1638 the mint struck every coin from the broad half-crown down to the tiny halfpenny. Each one carried the three feathers of the Prince of Wales, for Welsh silver, and Bushell’s own mark, a little open book.[[cite:sv-coincraft]]",
        "!! threepence",
        "## Silver for the King",
        "When the Civil War began in August 1642, Bushell stood by Charles I. In September the King summoned him to Shrewsbury, and the mint went with him; within three months it moved again to Oxford, the King’s wartime capital, where Bushell set it up in New Inn Hall in the first days of 1643.[[cite:sv-coincraft,sv-oxford,sv-bushell-wiki]] He is remembered for clothing the King’s army at Oxford, and later he held the island of Lundy for the King, giving it up only with the King’s leave on 24 February 1647.[[cite:sv-oxford,sv-bushell-wiki]]",
        "## His last years",
        "Bushell spent his last years trying to raise money to work the old mines again, and in his pamphlets he still dreamed of the riches of the Welsh hills. He died in 1674 and was buried on 24 April in the Little Cloister of Westminster Abbey.[[cite:sv-abbey]]",
        "His coins are his monument. Aberystwyth shillings and threepences with the feathers and the open book still turn up in the fields of England and Wales, the silver of Ceredigion struck in a castle by the sea.[[cite:sv-coincraft]]",
    ],
    cy=[
        "Thomas Bushell oedd y gŵr a ddaeth â bathdy brenhinol i Gymru. Sychodd fwynfeydd arian boddedig Sir Aberteifi, sefydlodd Fathdy’r Brenin yng Nghastell Aberystwyth yn 1637, a phan ddaeth y Rhyfel Cartref cariodd arian Cymru at y Brenin a’i fathu at ei achos.[[cite:sv-bushell-wiki,sv-journal]]",
        "|| Ganed | Tua 1594, Cleeve Prior, Swydd Gaerwrangon",
        "|| Ei feistr | Syr Francis Bacon, yr athronydd, yn ei ieuenctid",
        "|| Y mwynfeydd | Deiliad prydles mwynfeydd brenhinol Sir Aberteifi o 1636",
        "|| Y bathdy | Castell Aberystwyth, o 30 Gorffennaf 1637",
        "|| Ei nod | Llyfr bach agored",
        "|| Bu farw | 1674; claddwyd yng nghlwysty Abaty Westminster",
        "## Gwas Bacon",
        "Ganed Bushell tua 1594 yn Cleeve Prior yn Swydd Gaerwrangon. Yn fachgen pymtheg oed aeth i wasanaeth Syr Francis Bacon, yr athronydd a’r Arglwydd Ganghellor, a chan Bacon y dysgodd feddwl am gyfoeth cudd y ddaear a sut i’w gyrraedd.[[cite:sv-abbey,sv-bushell-wiki]] Wedi cwymp Bacon bu’n byw ar ei ystad fach yn Enstone yn Swydd Rydychen, lle gwnaeth groto enwog o ddyfeisiau dŵr y daeth Siarl I i’w weld.[[cite:sv-bushell-wiki]]",
        "## Y mwynfeydd boddedig",
        "Roedd Syr Hugh Myddelton wedi gwneud ffortiwn o fwynfeydd arian a phlwm gogledd Sir Aberteifi, ond wedi ei farw yn 1631 dywedid bod y gweithfeydd ‘wedi’u boddi gan ddŵr’. Ar 14 Hydref 1636 prynodd Bushell y brydles gan weddw Myddelton, y Fonesig Elizabeth, ac ym mis Ionawr 1637 cafodd fwynfeydd brenhinol Cymru.[[cite:sv-journal,sv-bushell-wiki]]",
        "Hen syniad Bacon oedd ei ateb i’r dŵr. Yn lle ei bwmpio i fyny o’r brig, gyrrodd lefelau hir i ochrau’r bryniau yn y Darren, Goginan a Chwmsymlog, fel bod y dŵr yn rhedeg allan ohono’i hun a’r mwynwyr yn gallu dilyn y gwythiennau’n ddyfnach.[[cite:sv-journal]] Yn 1641 adroddodd hanes y gwaith hwn ei hun, mewn llyfr bach o’r enw A Just and True Remonstrance of His Majesty’s Mines-Royal.[[cite:sv-remonstrance]]",
        "!! cwmsymlog",
        "## Y bathdy yn Aberystwyth",
        "Roedd rhaid cario’r arian dros y mynyddoedd a’r holl ffordd i Dŵr Llundain i’w fathu o hyd. Gofynnodd Bushell i’r Brenin adael iddo ei fathu lle y’i cloddiwyd, ac ar 30 Gorffennaf 1637 caniatawyd ei ddeiseb: bathdy brenhinol yng Nghastell Aberystwyth, gyda Bushell yn warden ac yn feistr arno.[[cite:sv-journal,sv-bushell-wiki]]",
        "O 1638 bathodd y bathdy bob darn o’r hanner coron llydan i lawr at y ddimai fach. Dygai pob un dair pluen Tywysog Cymru, am arian Cymru, a nod Bushell ei hun, llyfr bach agored.[[cite:sv-coincraft]]",
        "!! threepence",
        "## Arian i’r Brenin",
        "Pan ddechreuodd y Rhyfel Cartref ym mis Awst 1642, safodd Bushell gyda Siarl I. Ym mis Medi galwodd y Brenin ef i’r Amwythig, ac aeth y bathdy gydag ef; o fewn tri mis symudodd eto i Rydychen, prifddinas y Brenin yn y rhyfel, lle gosododd Bushell ef yn New Inn Hall yn nyddiau cyntaf 1643.[[cite:sv-coincraft,sv-oxford,sv-bushell-wiki]] Fe’i cofir am ddilladu byddin y Brenin yn Rhydychen, ac yn ddiweddarach daliodd Ynys Wair dros y Brenin, gan ei hildio dim ond â chaniatâd y Brenin ar 24 Chwefror 1647.[[cite:sv-oxford,sv-bushell-wiki]]",
        "## Ei flynyddoedd olaf",
        "Treuliodd Bushell ei flynyddoedd olaf yn ceisio codi arian i weithio’r hen fwynfeydd eto, ac yn ei bamffledi breuddwydiai o hyd am gyfoeth bryniau Cymru. Bu farw yn 1674 a’i gladdu ar 24 Ebrill yn y Clwysty Bach yn Abaty Westminster.[[cite:sv-abbey]]",
        "Ei ddarnau arian yw ei gofeb. Mae sylltau a darnau tair ceiniog Aberystwyth â’r plu a’r llyfr agored yn dal i ddod i’r golwg ym meysydd Lloegr a Chymru, arian Ceredigion wedi’i fathu mewn castell ger y môr.[[cite:sv-coincraft]]",
    ],
    figs={"cwmsymlog": _SF["cwmsymlog"], "threepence": _SF["threepence"]},
    refs=[BOON, PETTUS, LEWIS],
)

# ---------------------------------------------------------------- Sir Carbery Pryse
LONG["carbery-pryse"] = dict(
    en=[
        "Sir Carbery Pryse of Gogerddan was the squire who set the mines of Wales free. When a great vein of lead was found on his land in 1690, the Crown’s mining company claimed it, and he fought them until Parliament ended their hold on the lead mines of Wales.[[cite:sv-pryse-dwb,sv-esgairhir]]",
        "|| Home | Gogerddan, near Aberystwyth",
        "|| Title | Fourth baronet, from 1682",
        "|| In Parliament | Member for Cardiganshire[[cite:sv-pryse-wiki]]",
        "|| The find | Esgair Hir, March 1690",
        "|| The law | The Mines Royal Act, 1693",
        "|| Died | 1694 (some sources say 1695), the last of the Pryse baronets[[cite:sv-pryse-wiki,sv-pryse-dwb]]",
        "## The house of Gogerddan",
        "The Pryse family of Gogerddan, in the parish of Llanbadarn Fawr, were among the leading families of Cardiganshire for centuries, and sat for the county in Parliament again and again. Carbery Pryse succeeded his uncle as the fourth baronet in 1682 and sat for Cardiganshire himself.[[cite:sv-pryse-dwb,sv-pryse-wiki]]",
        "## The vein on Esgair Hir",
        "On or about 10 March 1690 a vein of lead rich in silver was found on the common called Esgair Hir, in the parish of Llanfihangel Genau’r Glyn, high on the moors east of Aberystwyth. Pryse formed a company to work it.[[cite:sv-esgairhir,sv-pryse-dwb]]",
        "Since 1568 any ore that held silver in Wales had belonged to the Crown, and the Society of Mines Royal had the right to work it. The Society claimed the Esgair Hir mine. Pryse would not give it up, and fought them at law.[[cite:sv-minesroyal,sv-esgairhir]]",
        "## Freeing the mines",
        "His fight helped to end the old monopoly. An Act of 1688, given the royal assent in 1689, had already said that mines of copper, tin, iron and lead were not royal mines, and in 1693 a second Act, passed to settle quarrels like his, confirmed that the owners of the land could work them, the Crown keeping only the right to buy the ore at a fixed price.[[cite:sv-minesroyal]] The historian Marilyn Palmer judged that Pryse’s determination to work his silver-lead broke the monopoly of the Mines Royal, which had held back mining in Wales for most of the seventeenth century.[[cite:sv-esgairhir]]",
        "## The Welsh Potosi",
        "The mines of Esgair Hir came to be called the Welsh Potosi, after the silver mountain of Potosí in Spanish South America, and in 1698 William Waller wrote them up in a pamphlet to win investors in London.[[cite:sv-pryse-dwb]] Pryse did not live to see it. His company had not done as well as he hoped and was in debt when he died in 1694, the last of the Pryse baronets, and the mines passed to Sir Humphrey Mackworth’s Company of Mine Adventurers.[[cite:sv-pryse-dwb]]",
        "## After Sir Carbery",
        "Sir Carbery never married, so the baronetcy ended with him. Gogerddan passed to his kinsman Edward Pryse and then to Lewis Pryse, who sat for Cardiganshire in Parliament like so many of the family before him.[[cite:sv-pryse-dwb]]",
        "Sir Humphrey Mackworth bought up his shares in the mines.[[cite:sv-pryse-wiki]] In 1698 he formed the Company of Mine Adventurers to work them, carrying the ore by sea to his smelting works at Neath. The quarrel over a vein on a lonely moor had opened the way for a whole new industry.",
        "What he won lasted. After 1693 the landowners of Wales could open their own lead and copper mines, and the great mining age of the eighteenth and nineteenth centuries in Cardiganshire and Montgomeryshire followed.",
    ],
    cy=[
        "Syr Carbery Pryse o Ogerddan oedd y sgweier a ryddhaodd fwynfeydd Cymru. Pan gafwyd gwythïen fawr o blwm ar ei dir yn 1690, hawliodd cwmni mwyngloddio’r Goron hi, ac ymladdodd yn eu herbyn nes i’r Senedd roi diwedd ar eu gafael ar fwynfeydd plwm Cymru.[[cite:sv-pryse-dwb,sv-esgairhir]]",
        "|| Cartref | Gogerddan, ger Aberystwyth",
        "|| Teitl | Y pedwerydd barwnig, o 1682",
        "|| Yn y Senedd | Aelod dros Sir Aberteifi[[cite:sv-pryse-wiki]]",
        "|| Y darganfyddiad | Esgair Hir, Mawrth 1690",
        "|| Y gyfraith | Deddf y Mwynfeydd Brenhinol, 1693",
        "|| Bu farw | 1694 (dywed rhai ffynonellau 1695), yr olaf o farwnigion Pryse[[cite:sv-pryse-wiki,sv-pryse-dwb]]",
        "## Tŷ Gogerddan",
        "Roedd teulu Pryse o Ogerddan, ym mhlwyf Llanbadarn Fawr, ymhlith teuluoedd blaenaf Sir Aberteifi am ganrifoedd, ac eisteddent dros y sir yn y Senedd dro ar ôl tro. Olynodd Carbery Pryse ei ewythr yn bedwerydd barwnig yn 1682 ac eisteddodd dros Sir Aberteifi ei hun.[[cite:sv-pryse-dwb,sv-pryse-wiki]]",
        "## Y wythïen ar Esgair Hir",
        "Ar neu tua 10 Mawrth 1690 cafwyd gwythïen o blwm cyfoethog mewn arian ar y comin a elwir Esgair Hir, ym mhlwyf Llanfihangel Genau’r Glyn, yn uchel ar y gweundir i’r dwyrain o Aberystwyth. Ffurfiodd Pryse gwmni i’w gweithio.[[cite:sv-esgairhir,sv-pryse-dwb]]",
        "Er 1568 roedd pob mwyn a gynhwysai arian yng Nghymru yn eiddo i’r Goron, a chan Gymdeithas y Mwynfeydd Brenhinol roedd yr hawl i’w weithio. Hawliodd y Gymdeithas fwynfa Esgair Hir. Gwrthododd Pryse ei hildio, ac ymladdodd yn eu herbyn yn y llys.[[cite:sv-minesroyal,sv-esgairhir]]",
        "## Rhyddhau’r mwynfeydd",
        "Helpodd ei frwydr i roi diwedd ar yr hen fonopoli. Roedd Deddf 1688, a gafodd gydsyniad brenhinol yn 1689, eisoes wedi datgan nad mwynfeydd brenhinol oedd mwynfeydd copr, tun, haearn a phlwm, ac yn 1693 cadarnhaodd ail Ddeddf, a basiwyd i setlo cwerylon fel ei un ef, y câi perchnogion y tir eu gweithio, gyda’r Goron yn cadw dim ond yr hawl i brynu’r mwyn am bris penodol.[[cite:sv-minesroyal]] Barnodd yr hanesydd Marilyn Palmer mai penderfyniad Pryse i weithio’i blwm a’i arian a dorrodd fonopoli’r Mwynfeydd Brenhinol, a fu’n dal mwyngloddio’n ôl yng Nghymru am y rhan fwyaf o’r ail ganrif ar bymtheg.[[cite:sv-esgairhir]]",
        "## Potosí Cymru",
        "Daeth mwynfeydd Esgair Hir i’w galw’n Botosí Cymru, ar ôl mynydd arian Potosí yn Ne America Sbaen, ac yn 1698 ysgrifennodd William Waller amdanynt mewn pamffled i ddenu buddsoddwyr yn Llundain.[[cite:sv-pryse-dwb]] Ni fu Pryse fyw i weld hynny. Nid oedd ei gwmni wedi gwneud cystal ag y gobeithiai ac roedd mewn dyled pan fu farw yn 1694, yr olaf o farwnigion Pryse, ac aeth y mwynfeydd i Gwmni’r Mentrwyr Mwyn Syr Humphrey Mackworth.[[cite:sv-pryse-dwb]]",
        "## Wedi Syr Carbery",
        "Ni phriododd Syr Carbery erioed, felly daeth y farwnigiaeth i ben gydag ef. Aeth Gogerddan i’w berthynas Edward Pryse ac yna i Lewis Pryse, a eisteddodd dros Sir Aberteifi yn y Senedd fel cynifer o’r teulu o’i flaen.[[cite:sv-pryse-dwb]]",
        "Prynodd Syr Humphrey Mackworth ei gyfranddaliadau yn y mwynfeydd.[[cite:sv-pryse-wiki]] Yn 1698 ffurfiodd Gwmni’r Mentrwyr Mwyn i’w gweithio, gan gludo’r mwyn dros y môr i’w waith toddi yng Nghastell-nedd. Roedd y cweryl dros wythïen ar weundir unig wedi agor y ffordd i ddiwydiant cyfan newydd.",
        "Parhaodd yr hyn a enillodd. Wedi 1693 gallai tirfeddianwyr Cymru agor eu mwynfeydd plwm a chopr eu hunain, a dilynodd oes fawr mwyngloddio’r ddeunawfed a’r bedwaredd ganrif ar bymtheg yn Sir Aberteifi a Sir Drefaldwyn.",
    ],
    refs=[WALLER, LEWIS, PETTUS],
)
