"""In-text Geograph photos for Llanbadarn Fawr, Rhuddlan and Abergavenny (batch t1224f, 24 December 2026)."""
FIGS = {}
from townfigs import fig  # noqa: E402

FIGS.update({
    "llanbadarn-fawr-church": fig("llanbadarn-fawr", "791247", "Dylan Moore", 640, 472,
        "St Padarn’s Church, Llanbadarn Fawr, from the north-west, with its massive crossing tower and short spire",
        "Eglwys Sant Padarn, Llanbadarn Fawr, o’r gogledd-orllewin, â’i thŵr canol anferth a’i meindwr byr"),
    "llanbadarn-fawr-nave": fig("llanbadarn-fawr", "791250", "Dylan Moore", 477, 640,
        "The nave of St Padarn’s Church, looking east through the crossing to the chancel",
        "Corff Eglwys Sant Padarn, yn edrych tua’r dwyrain drwy’r groesfan at y gangell"),
    "llanbadarn-fawr-cross": fig("llanbadarn-fawr", "2104419", "Eirian Evans", 480, 640,
        "One of the two old stone crosses, carved between the 800s and the 1000s, now in the south transept of St Padarn’s Church",
        "Un o’r ddwy hen groes garreg, a gerfiwyd rhwng y 800au a’r 1000au, bellach yn y groes ddeheuol yn Eglwys Sant Padarn"),
    "rhuddlan-twthill": fig("rhuddlan", "608358", "Eirian Evans", 640, 480,
        "Twthill, the great mound of the first Norman castle at Rhuddlan",
        "Twthill, tomen fawr y castell Normanaidd cyntaf yn Rhuddlan"),
    "rhuddlan-castle": fig("rhuddlan", "2566408", "Jeff Buck", 640, 427,
        "Rhuddlan Castle above the river Clwyd, with the twin towers of its gatehouse",
        "Castell Rhuddlan uwchben afon Clwyd, a dau dŵr ei borthdy"),
    "rhuddlan-church": fig("rhuddlan", "455498", "Chris Downer", 640, 327,
        "St Mary’s Church, Rhuddlan (left), and the castle (right), seen along the river Clwyd, with the old bridge between them",
        "Eglwys y Santes Fair, Rhuddlan (chwith), a’r castell (de), o lan afon Clwyd, a’r hen bont rhyngddynt"),
    "abergavenny-castle": fig("abergavenny", "6620067", "Colin Smith", 640, 480,
        "The ruined towers of Abergavenny Castle, near the river Usk",
        "Tyrau adfeiliedig Castell y Fenni, ger afon Wysg"),
    "abergavenny-priory-tower": fig("abergavenny", "1328201", "Philip Halling", 426, 640,
        "The tower of St Mary’s Priory Church, Abergavenny, from the north-east",
        "Tŵr Eglwys Priordy’r Santes Fair, y Fenni, o’r gogledd-ddwyrain"),
    "abergavenny-clocktower": fig("abergavenny", "6620558", "Colin Smith", 446, 640,
        "The clock tower of the Town Hall and Market Hall, Abergavenny, built in 1869–71",
        "Tŵr cloc Neuadd y Dref a Neuadd y Farchnad, y Fenni, a godwyd yn 1869–71"),
})
