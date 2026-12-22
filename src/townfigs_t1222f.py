"""In-text Geograph photos for Greenfield, Briton Ferry and Ferndale (batch t1222f, 22 December 2026)."""
FIGS = {}
from townfigs import fig  # noqa: E402

FIGS.update({
    "greenfield-refectory": fig("greenfield", "7765521", "Michael Garlick", 640, 427,
        "The walls of the monks’ refectory at Basingwerk Abbey, from the south",
        "Muriau ffreutur y mynachod yn Abaty Dinas Basing, o’r de"),
    "greenfield-lowermill": fig("greenfield", "2271762", "John S Turner", 640, 480,
        "The brick walls of the Lower Cotton Mill in Greenfield Valley, with its stone warehouse behind",
        "Muriau brics y Felin Gotwm Isaf yn Nyffryn Maes-glas, a’i warws garreg y tu ôl iddi"),
    "greenfield-dock": fig("greenfield", "4746853", "Jeff Buck", 640, 427,
        "Boats at Greenfield Dock on the Dee estuary",
        "Cychod yn Noc Maes-glas ar aber afon Dyfrdwy"),
    "briton-ferry-stmary": fig("briton-ferry", "127625", "Steve Rigg", 640, 480,
        "St Mary’s Church, Briton Ferry, with its old battlemented tower",
        "Eglwys y Santes Fair, Llansawel, a’i hen dŵr â bylchfuriau"),
    "briton-ferry-incline": fig("briton-ferry", "207112", "Cedwyn Davies", 640, 430,
        "The old railway incline at Briton Ferry, on Brunel’s line from the Afan valley collieries down to the docks",
        "Yr hen inclein rheilffordd yn Llansawel, ar lein Brunel o lofeydd cwm Afan i lawr i’r dociau"),
    "briton-ferry-river": fig("briton-ferry", "4068318", "Kevin Corcoran", 640, 342,
        "The River Neath from the Briton Ferry Bridge, with an old works building below",
        "Afon Nedd o Bont Llansawel, a hen adeilad gwaith islaw"),
    "ferndale-trerhondda": fig("ferndale", "2404894", "Jaggery", 640, 508,
        "Trerhondda Welsh Independent Chapel of 1867, on the corner of The Strand and High Street, Ferndale",
        "Capel Annibynwyr Cymraeg Trerhondda (1867), ar gornel The Strand a’r Stryd Fawr, Glynrhedynog"),
    "ferndale-blaenllechau": fig("ferndale", "4413545", "Gareth James", 640, 365,
        "The terraces of Blaenllechau on the hillside across the valley from Ferndale",
        "Terasau Blaenllechau ar lethr y cwm gyferbyn â Glynrhedynog"),
    "ferndale-terraces": fig("ferndale", "6743833", "Alan Hughes", 640, 480,
        "The terraced streets of Ferndale seen across the Rhondda Fach on a misty day",
        "Strydoedd teras Glynrhedynog dros y Rhondda Fach ar ddiwrnod niwlog"),
})
