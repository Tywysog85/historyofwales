"""In-text Geograph photos for Llanrwst, Knighton and Dolgellau (batch t1226b, 26 December 2026)."""
FIGS = {}
from townfigs import fig  # noqa: E402

FIGS.update({
    "llanrwst-church": fig("llanrwst", "614314", "Eirian Evans", 640, 482,
        "St Grwst’s Church, Llanrwst, from the churchyard, with its battlemented west tower and porch",
        "Eglwys Sant Grwst, Llanrwst, o’r fynwent, â’i thŵr gorllewinol castellog a’i chyntedd"),
    "llanrwst-gwydir-chapel": fig("llanrwst", "614321", "Eirian Evans", 640, 480,
        "The Gwydir Chapel at St Grwst’s Church, Llanrwst, with its battlemented parapet and tall traceried window",
        "Capel Gwydir yn Eglwys Sant Grwst, Llanrwst, â’i ganllaw castellog a’i ffenestr dal rwyllog"),
    "llanrwst-pont-fawr": fig("llanrwst", "614307", "Eirian Evans", 640, 480,
        "Pont Fawr, the bridge of 1636, rising steeply over the Conwy at Llanrwst",
        "Y Bont Fawr, pont 1636, yn codi’n serth dros afon Conwy yn Llanrwst"),
    "knighton-church-tower": fig("knighton", "4024378", "Jaggery", 601, 640,
        "The medieval west tower of St Edward’s Church, Knighton, beside the Victorian nave",
        "Tŵr gorllewinol canoloesol Eglwys Sant Edward, Tref-y-Clawdd, wrth ymyl corff Fictoraidd yr eglwys"),
    "knighton-clock-tower": fig("knighton", "343006", "Philip Halling", 447, 640,
        "The Town Clock of 1872, the Gothic tower in the middle of Knighton",
        "Cloc y Dref, 1872, y tŵr Gothig yng nghanol Tref-y-Clawdd"),
    "knighton-dyke-stone": fig("knighton", "6046545", "Martin Richard Phelan", 640, 412,
        "The memorial stone in Offa’s Dyke Park, Knighton, marking the opening of the Offa’s Dyke Path in 1971",
        "Y garreg goffa ym Mharc Clawdd Offa, Tref-y-Clawdd, sy’n nodi agor Llwybr Clawdd Offa yn 1971"),
    "dolgellau-cymer": fig("dolgellau", "3795195", "Jeff Buck", 640, 427,
        "The arches of the ruined church of Cymer Abbey, near Dolgellau",
        "Bwâu eglwys adfeiliedig Abaty Cymer, ger Dolgellau"),
    "dolgellau-bridge": fig("dolgellau", "6092030", "Eirian Evans", 640, 480,
        "Y Bont Fawr, the stone bridge over the Wnion at Dolgellau, dating in part from 1638",
        "Y Bont Fawr, y bont gerrig dros yr Wnion yn Nolgellau, sy’n dyddio’n rhannol o 1638"),
    "dolgellau-church": fig("dolgellau", "4449632", "Jeff Buck", 640, 427,
        "St Mary’s Church, Dolgellau, rebuilt in 1716 beside its older west tower",
        "Eglwys y Santes Fair, Dolgellau, a ailgodwyd yn 1716 wrth ymyl ei thŵr gorllewinol hŷn"),
})
