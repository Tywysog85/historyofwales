"""The fuller event pages of Tudor and Stuart Wales, part two: the two milestones added with the long read Silver in the
hills (src/silver.py, which adds the events themselves to the timeline), 17 November 2026. See src/event_long.py for the
format. The sv-* chips are in src/silver.py.
"""
from silver import FIGS as _SF, TOP, TOP_CREDIT, LEWIS, BOON, WALLER, PETTUS

CITES = {}
LONG = {}

_SHILLING = (TOP, TOP_CREDIT[0], TOP_CREDIT[1], TOP_CREDIT[2], TOP_CREDIT[3], TOP_CREDIT[4], 5705, 2761)

LONG["The King’s Mint at Aberystwyth"] = dict(
    top="castle",
    figs={"castle": _SF["castle"], "shilling": _SHILLING, "threepence": _SF["threepence"]},
    en=[
        "On 30 July 1637 King Charles I granted Thomas Bushell leave to set up a royal mint in Aberystwyth Castle, so that the silver of the Cardiganshire mines could be coined in Wales, where it was dug, instead of being carried over the mountains to the Tower of London.[[cite:sv-journal,sv-bushell-wiki]]",
        "|| Granted | 30 July 1637",
        "|| Where | Aberystwyth Castle",
        "|| Master | Thomas Bushell, warden and master-worker",
        "|| Coins | From the half-crown down to the halfpenny",
        "|| Marks | The Prince of Wales’s feathers, and Bushell’s open book",
        "## Silver from the hills",
        "For twenty years the mines of north Cardiganshire had been the richest silver mines in Britain. Sir Hugh Myddelton leased Cwmsymlog and the Darren in 1617, and after his death Bushell bought the lease and drained the drowned workings with long levels driven into the hillsides.[[cite:sv-darren,sv-journal]]",
        "!! threepence",
        "## A mint in a castle",
        "Bushell’s petition asked that the silver be coined beside the mines. After some argument it was granted, and the mint was set up inside the walls of the old castle by the sea. Its coins, from the broad half-crown to the tiny halfpenny, carried the three feathers of the Prince of Wales to show that their silver was Welsh, and Bushell’s own mark, a little open book.[[cite:sv-journal,sv-coincraft]]",
        "!! shilling",
        "## To Shrewsbury and Oxford",
        "When the Civil War came the mint followed the King. In September 1642 Bushell was summoned to Shrewsbury and took the mint there, and at the turn of the year on to Oxford, where it was set up in New Inn Hall.[[cite:sv-coincraft,sv-oxford]] The castle held out for the King until April 1646 and was blown up in 1649; its ruins still stand on the headland.[[cite:sv-castle]]",
    ],
    cy=[
        "Ar 30 Gorffennaf 1637 rhoddodd y Brenin Siarl I ganiatâd i Thomas Bushell sefydlu bathdy brenhinol yng Nghastell Aberystwyth, er mwyn i arian mwynfeydd Sir Aberteifi gael ei fathu yng Nghymru, lle y’i cloddiwyd, yn lle ei gario dros y mynyddoedd i Dŵr Llundain.[[cite:sv-journal,sv-bushell-wiki]]",
        "|| Caniatawyd | 30 Gorffennaf 1637",
        "|| Ble | Castell Aberystwyth",
        "|| Meistr | Thomas Bushell, warden a meistr",
        "|| Darnau arian | O’r hanner coron i lawr at y ddimai",
        "|| Nodau | Plu Tywysog Cymru, a llyfr agored Bushell",
        "## Arian o’r bryniau",
        "Am ugain mlynedd mwynfeydd gogledd Sir Aberteifi oedd mwynfeydd arian cyfoethocaf Prydain. Cymerodd Syr Hugh Myddelton Gwmsymlog a’r Darren ar brydles yn 1617, ac wedi ei farw prynodd Bushell y brydles a sychu’r gweithfeydd boddedig â lefelau hir wedi’u gyrru i ochrau’r bryniau.[[cite:sv-darren,sv-journal]]",
        "!! threepence",
        "## Bathdy mewn castell",
        "Gofynnodd deiseb Bushell i’r arian gael ei fathu wrth ymyl y mwynfeydd. Wedi peth dadlau fe’i caniatawyd, a gosodwyd y bathdy o fewn muriau’r hen gastell ger y môr. Dygai ei ddarnau arian, o’r hanner coron llydan i’r ddimai fach, dair pluen Tywysog Cymru i ddangos mai Cymreig oedd eu harian, a nod Bushell ei hun, llyfr bach agored.[[cite:sv-journal,sv-coincraft]]",
        "!! shilling",
        "## I’r Amwythig a Rhydychen",
        "Pan ddaeth y Rhyfel Cartref dilynodd y bathdy’r Brenin. Ym mis Medi 1642 galwyd Bushell i’r Amwythig ac aeth â’r bathdy yno, ac ar droad y flwyddyn ymlaen i Rydychen, lle y’i gosodwyd yn New Inn Hall.[[cite:sv-coincraft,sv-oxford]] Daliodd y castell dros y Brenin hyd fis Ebrill 1646 a chwythwyd ef i fyny yn 1649; mae ei adfeilion yn dal i sefyll ar y pentir.[[cite:sv-castle]]",
    ],
    refs=[BOON, LEWIS, PETTUS],
)

LONG["The Mines Royal Act frees the mines of Wales"] = dict(
    top="furnace",
    figs={"furnace": _SF["furnace"], "llywernog": _SF["llywernog"]},
    en=[
        "In 1693 Parliament passed an Act ‘to prevent disputes and controversies concerning royal mines’. It settled that the owners of the land could work their own mines of lead and copper, even where the ore held silver, and so ended the Crown’s long hold on the mines of Wales.[[cite:sv-minesroyal]]",
        "|| Year | 1693",
        "|| What it did | Let landowners work their own lead and copper mines",
        "|| The quarrel behind it | Sir Carbery Pryse’s mine at Esgair Hir, 1690",
        "|| What followed | ‘The Welsh Potosi’ and the great mining age of mid Wales",
        "## The Crown’s monopoly",
        "Since 1568 the Society of Mines Royal had held the right to all ore in Wales that held gold, silver or copper. Because the lead of Cardiganshire was rich in silver, the landowners could not dig it without the Crown’s leave.[[cite:sv-minesroyal]]",
        "## The fight over Esgair Hir",
        "In March 1690 a rich vein of silver-lead was found on Esgair Hir, on the land of Sir Carbery Pryse of Gogerddan. The Society claimed it, and Pryse fought them at law. The historian Marilyn Palmer judged that his determination broke the monopoly of the Mines Royal, which had held back mining through the seventeenth century.[[cite:sv-esgairhir,sv-pryse-dwb]]",
        "## The Welsh Potosi",
        "With the mines free, money came. Promoters in London called the Pryse mines ‘the Welsh Potosi’, and Sir Humphrey Mackworth’s Company of Mine Adventurers took them on after Pryse’s death in 1694.[[cite:sv-pryse-dwb]] It was the beginning of two hundred years of mining in the hills of Cardiganshire and Montgomeryshire.",
        "!! llywernog",
    ],
    cy=[
        "Yn 1693 pasiodd y Senedd Ddeddf ‘i atal anghydfod a dadleuon ynghylch mwynfeydd brenhinol’. Setlodd y câi perchnogion y tir weithio eu mwynfeydd plwm a chopr eu hunain, hyd yn oed lle cynhwysai’r mwyn arian, a rhoddodd felly ddiwedd ar afael hir y Goron ar fwynfeydd Cymru.[[cite:sv-minesroyal]]",
        "|| Blwyddyn | 1693",
        "|| Beth a wnaeth | Caniatáu i dirfeddianwyr weithio eu mwynfeydd plwm a chopr eu hunain",
        "|| Y cweryl y tu ôl iddi | Mwynfa Syr Carbery Pryse yn Esgair Hir, 1690",
        "|| Beth a ddilynodd | ‘Potosí Cymru’ ac oes fawr mwyngloddio canolbarth Cymru",
        "## Monopoli’r Goron",
        "Er 1568 roedd gan Gymdeithas y Mwynfeydd Brenhinol yr hawl i bob mwyn yng Nghymru a gynhwysai aur, arian neu gopr. Gan fod plwm Sir Aberteifi yn gyfoethog mewn arian, ni allai’r tirfeddianwyr ei gloddio heb ganiatâd y Goron.[[cite:sv-minesroyal]]",
        "## Y frwydr dros Esgair Hir",
        "Ym mis Mawrth 1690 cafwyd gwythïen gyfoethog o blwm ac arian ar Esgair Hir, ar dir Syr Carbery Pryse o Ogerddan. Hawliodd y Gymdeithas hi, ac ymladdodd Pryse yn eu herbyn yn y llys. Barnodd yr hanesydd Marilyn Palmer mai ei benderfyniad ef a dorrodd fonopoli’r Mwynfeydd Brenhinol, a fu’n dal mwyngloddio’n ôl drwy’r ail ganrif ar bymtheg.[[cite:sv-esgairhir,sv-pryse-dwb]]",
        "## Potosí Cymru",
        "Gyda’r mwynfeydd yn rhydd, daeth arian. Galwodd hyrwyddwyr yn Llundain fwynfeydd Pryse yn ‘Botosí Cymru’, a chymerodd Cwmni’r Mentrwyr Mwyn Syr Humphrey Mackworth hwy wedi marw Pryse yn 1694.[[cite:sv-pryse-dwb]] Dyna ddechrau dau gan mlynedd o fwyngloddio ym mryniau Sir Aberteifi a Sir Drefaldwyn.",
        "!! llywernog",
    ],
    refs=[WALLER, LEWIS, PETTUS],
)
