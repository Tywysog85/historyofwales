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
        "Thomas Bushell was the man who brought a royal mint to Wales. He found how to drain the drowned silver mines of Cardiganshire, set up a Royal Mint in Aberystwyth Castle in 1637, and when the Civil War came he carried the mint to the King at Shrewsbury and Oxford.[[cite:sv-journal,g39-coflein-abercastle,sv-oxford]]",
        "|| Born | About 1594, Cleeve Prior, Worcestershire",
        "|| Master | Sir Francis Bacon, the philosopher, in his youth",
        "|| The mines | Lessee of the royal mines of Cardiganshire from 1636",
        "|| The mint | Aberystwyth Castle, from 30 July 1637",
        "|| His mark | A little open book",
        "|| Died | 1674; buried in the cloisters of Westminster Abbey",
        "## Bacon’s servant",
        "Bushell was born about 1594 at Cleeve Prior in Worcestershire. As a boy of fifteen he entered the service of Sir Francis Bacon, the philosopher and Lord Chancellor, and it was from Bacon that he learnt to think about the hidden riches of the earth and how to reach them.[[cite:sv-abbey,sv-bushell-wiki]] After Bacon’s fall from office he lived on his small estate at Enstone in Oxfordshire, where he made a famous grotto of waterworks that Charles I came to see.[[cite:sv-bushell-wiki]]",
        "## The drowned mines",
        "Sir Hugh Myddelton had worked the silver-lead mines of north Cardiganshire, and Bushell later said that his profits had come to at least two thousand pounds a month, but the workings came to be ‘drowned by water’. On 14 October 1636 Bushell bought the lease from Myddelton’s widow, Dame Elizabeth.[[cite:sv-smiles,sv-journal]]",
        "His answer to the water was Bacon’s old idea. Instead of pumping it up from the top, he drove long levels, or adits, into the hillsides at the Darren, Goginan and Cwmsymlog, so that the water ran out by itself and the miners could follow the veins deeper.[[cite:sv-journal]] In 1641 he told the story of this work himself, in a little book called A Just and True Remonstrance of His Majesty’s Mines-Royal.[[cite:sv-remonstrance]]",
        "!! cwmsymlog",
        "## The mint at Aberystwyth",
        "Bushell asked the King to let him coin the silver near where it was dug, and after some correspondence and argument his petition was granted on 30 July 1637: a royal mint in Aberystwyth Castle, which was by then largely ruinous, set up in the castle hall.[[cite:sv-journal,g39-coflein-abercastle]]",
        "From 1638 the mint struck every coin from the broad half-crown down to the tiny halfpenny. Each one carried the three feathers of the Prince of Wales, for Welsh silver, and Bushell’s own mark, a little open book.[[cite:sv-coincraft]]",
        "!! threepence",
        "## Silver for the King",
        "When the Civil War began in August 1642, Bushell stood by Charles I. In September the King summoned the mint to Shrewsbury; in December Bushell was summoned to bring it on to Oxford, where he set it up in New Inn Hall in the first days of January 1643.[[cite:sv-coincraft,sv-oxford]] He is recorded as having clothed the King’s army at Oxford.[[cite:sv-oxford]] Later he held the island of Lundy for the King, giving it up only with the King’s leave on 24 February 1647.[[cite:sv-bushell-wiki]]",
        "## His last years",
        "Bushell spent his last years trying to raise money to work the old mines again, and in his pamphlets he still dreamed of the riches of the Welsh hills. He died in 1674 and was buried on 24 April in the Little Cloister of Westminster Abbey.[[cite:sv-abbey]]",
        "His coins are his monument. Aberystwyth shillings and threepences with the feathers and the open book still turn up in the fields of England and Wales, the silver of Ceredigion struck in a castle by the sea.[[cite:sv-coincraft]]",
    ],
    cy=[
        "Thomas Bushell oedd y gŵr a ddaeth â bathdy brenhinol i Gymru. Darganfu sut i sychu mwynfeydd arian boddedig Sir Aberteifi, sefydlodd Fathdy Brenhinol yng Nghastell Aberystwyth yn 1637, a phan ddaeth y Rhyfel Cartref cariodd y bathdy at y Brenin i’r Amwythig ac i Rydychen.[[cite:sv-journal,g39-coflein-abercastle,sv-oxford]]",
        "|| Ganed | Tua 1594, Cleeve Prior, Swydd Gaerwrangon",
        "|| Ei feistr | Syr Francis Bacon, yr athronydd, yn ei ieuenctid",
        "|| Y mwynfeydd | Deiliad prydles mwynfeydd brenhinol Sir Aberteifi o 1636",
        "|| Y bathdy | Castell Aberystwyth, o 30 Gorffennaf 1637",
        "|| Ei nod | Llyfr bach agored",
        "|| Bu farw | 1674; claddwyd yng nghlwysty Abaty Westminster",
        "## Gwas Bacon",
        "Ganed Bushell tua 1594 yn Cleeve Prior yn Swydd Gaerwrangon. Yn fachgen pymtheg oed aeth i wasanaeth Syr Francis Bacon, yr athronydd a’r Arglwydd Ganghellor, a chan Bacon y dysgodd feddwl am gyfoeth cudd y ddaear a sut i’w gyrraedd.[[cite:sv-abbey,sv-bushell-wiki]] Wedi cwymp Bacon bu’n byw ar ei ystad fach yn Enstone yn Swydd Rydychen, lle gwnaeth groto enwog o ddyfeisiau dŵr y daeth Siarl I i’w weld.[[cite:sv-bushell-wiki]]",
        "## Y mwynfeydd boddedig",
        "Roedd Syr Hugh Myddelton wedi gweithio mwynfeydd arian a phlwm gogledd Sir Aberteifi, a dywedodd Bushell yn ddiweddarach fod ei elw’n o leiaf dwy fil o bunnau’r mis, ond daeth y gweithfeydd i fod ‘wedi’u boddi gan ddŵr’. Ar 14 Hydref 1636 prynodd Bushell y brydles gan weddw Myddelton, y Fonesig Elizabeth.[[cite:sv-smiles,sv-journal]]",
        "Hen syniad Bacon oedd ei ateb i’r dŵr. Yn lle ei bwmpio i fyny o’r brig, gyrrodd lefelau hir i ochrau’r bryniau yn y Darren, Goginan a Chwmsymlog, fel bod y dŵr yn rhedeg allan ohono’i hun a’r mwynwyr yn gallu dilyn y gwythiennau’n ddyfnach.[[cite:sv-journal]] Yn 1641 adroddodd hanes y gwaith hwn ei hun, mewn llyfr bach o’r enw A Just and True Remonstrance of His Majesty’s Mines-Royal.[[cite:sv-remonstrance]]",
        "!! cwmsymlog",
        "## Y bathdy yn Aberystwyth",
        "Gofynnodd Bushell i’r Brenin adael iddo fathu’r arian yn ymyl y man lle y’i cloddiwyd, ac wedi peth gohebu a dadlau caniatawyd ei ddeiseb ar 30 Gorffennaf 1637: bathdy brenhinol yng Nghastell Aberystwyth, a oedd erbyn hynny’n adfail gan mwyaf, wedi ei osod yn neuadd y castell.[[cite:sv-journal,g39-coflein-abercastle]]",
        "O 1638 bathodd y bathdy bob darn o’r hanner coron llydan i lawr at y ddimai fach. Dygai pob un dair pluen Tywysog Cymru, am arian Cymru, a nod Bushell ei hun, llyfr bach agored.[[cite:sv-coincraft]]",
        "!! threepence",
        "## Arian i’r Brenin",
        "Pan ddechreuodd y Rhyfel Cartref ym mis Awst 1642, safodd Bushell gyda Siarl I. Ym mis Medi galwodd y Brenin y bathdy i’r Amwythig; ym mis Rhagfyr galwyd Bushell i ddod ag ef ymlaen i Rydychen, lle gosododd ef yn New Inn Hall yn nyddiau cyntaf Ionawr 1643.[[cite:sv-coincraft,sv-oxford]] Cofnodir iddo ddilladu byddin y Brenin yn Rhydychen.[[cite:sv-oxford]] Yn ddiweddarach daliodd Ynys Wair dros y Brenin, gan ei hildio dim ond â chaniatâd y Brenin ar 24 Chwefror 1647.[[cite:sv-bushell-wiki]]",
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
        "|| Died | 1694, the last of the Pryse baronets[[cite:sv-pryse-dwb,g39-dwb-mackworth]]",
        "## The house of Gogerddan",
        "Carbery Pryse of Gogerddan succeeded his uncle as the fourth baronet in 1682.[[cite:sv-pryse-dwb]] Like many of his family, he sat in Parliament for Cardiganshire.[[cite:sv-pryse-wiki]]",
        "## The vein on Esgair Hir",
        "On or about 10 March 1690 a vein of lead rich in silver was found on the common called Esgair Hir, in the parish of Llanfihangel Genau’r Glyn, high on the moors east of Aberystwyth. Pryse formed a company to work it.[[cite:sv-esgairhir,sv-pryse-dwb]]",
        "But the Society of Mines Royal held a monopoly over such mines, one that had held back mining in Wales through the seventeenth century, and Pryse set himself to fight for the right to work his own.[[cite:sv-esgairhir,g39-dwb-mackworth]]",
        "## Freeing the mines",
        "His fight helped to end the old monopoly, and in 1693 the monopoly of the Society of Mines Royal was ended, so that his company grew in importance.[[cite:g39-dwb-mackworth]] The historian Marilyn Palmer judged that Pryse’s determination to work his silver-lead broke the monopoly of the Mines Royal, which had held back mining in Wales for most of the seventeenth century.[[cite:sv-esgairhir]]",
        "## The Welsh Potosi",
        "The mines of Esgair Hir came to be called the Welsh Potosi, after the silver mountain of Potosí in Spanish South America, and in 1698 William Waller wrote them up in a pamphlet to win investors in London.[[cite:sv-pryse-dwb]] Pryse did not live to see it. His company had not done as well as he hoped and was in debt when he died in 1694, the last of the Pryse baronets, and the mines passed to Sir Humphrey Mackworth’s Company of Mine Adventurers.[[cite:sv-pryse-dwb]]",
        "## After Sir Carbery",
        "Sir Carbery never married, so the baronetcy ended with him. Gogerddan passed to his kinsman Edward Pryse and then to Lewis Pryse, who sat for Cardiganshire in Parliament like so many of the family before him.[[cite:sv-pryse-dwb]]",
        "In 1698 Sir Humphrey Mackworth bought his interests for £16,440 and made the enterprise into the Company of Mine Adventurers, chartered in 1704, and smelting then grew fast at Neath, between the ores of Cardiganshire and of Cornwall. The quarrel over a vein on a lonely moor had opened the way for a whole new industry.[[cite:g39-dwb-mackworth]]",
        "What he won lasted. After 1693 the landowners of Wales could open their own lead and copper mines, and the great mining age of the eighteenth and nineteenth centuries in Cardiganshire and Montgomeryshire followed.",
    ],
    cy=[
        "Syr Carbery Pryse o Ogerddan oedd y sgweier a ryddhaodd fwynfeydd Cymru. Pan gafwyd gwythïen fawr o blwm ar ei dir yn 1690, hawliodd cwmni mwyngloddio’r Goron hi, ac ymladdodd yn eu herbyn nes i’r Senedd roi diwedd ar eu gafael ar fwynfeydd plwm Cymru.[[cite:sv-pryse-dwb,sv-esgairhir]]",
        "|| Cartref | Gogerddan, ger Aberystwyth",
        "|| Teitl | Y pedwerydd barwnig, o 1682",
        "|| Yn y Senedd | Aelod dros Sir Aberteifi[[cite:sv-pryse-wiki]]",
        "|| Y darganfyddiad | Esgair Hir, Mawrth 1690",
        "|| Y gyfraith | Deddf y Mwynfeydd Brenhinol, 1693",
        "|| Bu farw | 1694, yr olaf o farwnigion Pryse[[cite:sv-pryse-dwb,g39-dwb-mackworth]]",
        "## Tŷ Gogerddan",
        "Olynodd Carbery Pryse o Ogerddan ei ewythr yn bedwerydd barwnig yn 1682.[[cite:sv-pryse-dwb]] Fel llawer o’i deulu, eisteddodd dros Sir Aberteifi yn y Senedd.[[cite:sv-pryse-wiki]]",
        "## Y wythïen ar Esgair Hir",
        "Ar neu tua 10 Mawrth 1690 cafwyd gwythïen o blwm cyfoethog mewn arian ar y comin a elwir Esgair Hir, ym mhlwyf Llanfihangel Genau’r Glyn, yn uchel ar y gweundir i’r dwyrain o Aberystwyth. Ffurfiodd Pryse gwmni i’w gweithio.[[cite:sv-esgairhir,sv-pryse-dwb]]",
        "Ond roedd gan Gymdeithas y Mwynfeydd Brenhinol fonopoli ar fwynfeydd o’r fath, un a fu’n dal mwyngloddio’n ôl yng Nghymru drwy’r ail ganrif ar bymtheg, a rhoddodd Pryse ei fryd ar ymladd am yr hawl i weithio’i fwynfa ei hun.[[cite:sv-esgairhir,g39-dwb-mackworth]]",
        "## Rhyddhau’r mwynfeydd",
        "Helpodd ei frwydr i roi diwedd ar yr hen fonopoli, ac yn 1693 daeth monopoli Cymdeithas y Mwynfeydd Brenhinol i ben, fel y tyfodd ei gwmni mewn pwysigrwydd.[[cite:g39-dwb-mackworth]] Barnodd yr hanesydd Marilyn Palmer mai penderfyniad Pryse i weithio’i blwm a’i arian a dorrodd fonopoli’r Mwynfeydd Brenhinol, a fu’n dal mwyngloddio’n ôl yng Nghymru am y rhan fwyaf o’r ail ganrif ar bymtheg.[[cite:sv-esgairhir]]",
        "## Potosí Cymru",
        "Daeth mwynfeydd Esgair Hir i’w galw’n Botosí Cymru, ar ôl mynydd arian Potosí yn Ne America Sbaen, ac yn 1698 ysgrifennodd William Waller amdanynt mewn pamffled i ddenu buddsoddwyr yn Llundain.[[cite:sv-pryse-dwb]] Ni fu Pryse fyw i weld hynny. Nid oedd ei gwmni wedi gwneud cystal ag y gobeithiai ac roedd mewn dyled pan fu farw yn 1694, yr olaf o farwnigion Pryse, ac aeth y mwynfeydd i Gwmni’r Mentrwyr Mwyn Syr Humphrey Mackworth.[[cite:sv-pryse-dwb]]",
        "## Wedi Syr Carbery",
        "Ni phriododd Syr Carbery erioed, felly daeth y farwnigiaeth i ben gydag ef. Aeth Gogerddan i’w berthynas Edward Pryse ac yna i Lewis Pryse, a eisteddodd dros Sir Aberteifi yn y Senedd fel cynifer o’r teulu o’i flaen.[[cite:sv-pryse-dwb]]",
        "Yn 1698 prynodd Syr Humphrey Mackworth ei fuddiannau am £16,440 a gwneud y fenter yn Gwmni’r Mentrwyr Mwyn, a gafodd siarter yn 1704, a thyfodd y gwaith toddi’n gyflym wedyn yng Nghastell-nedd, rhwng mwynau Sir Aberteifi a Chernyw. Roedd y cweryl dros wythïen ar weundir unig wedi agor y ffordd i ddiwydiant cyfan newydd.[[cite:g39-dwb-mackworth]]",
        "Parhaodd yr hyn a enillodd. Wedi 1693 gallai tirfeddianwyr Cymru agor eu mwynfeydd plwm a chopr eu hunain, a dilynodd oes fawr mwyngloddio’r ddeunawfed a’r bedwaredd ganrif ar bymtheg yn Sir Aberteifi a Sir Drefaldwyn.",
    ],
    refs=[WALLER, LEWIS, PETTUS],
)
