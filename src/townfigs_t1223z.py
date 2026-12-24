# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 23 December 2026 (batch t1223z): Dinas Powys,
Llanymynech and Bodelwyddan. Each photo was checked on Geograph for its place (title, grid square and position)
and looked at before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "dinas-powys-cwm-george": fig("dinas-powys", "4911927", "Alan Hughes", 480, 640,
                                  "The path into Cwm George and Casehill Woods at Dinas Powys, where the hillfort stands on its wooded spur",
                                  "Y llwybr i Goed Cwm George a Casehill yn Ninas Powys, lle saif y fryngaer ar ei hesgair goediog"),
    "dinas-powys-st-andrew": fig("dinas-powys", "1822907", "John Lord", 640, 480,
                                 "St Andrew’s Church, St Andrews Major, the old parish church of Dinas Powys, with its tall west tower among the gravestones",
                                 "Eglwys Sant Andras, Saint Andras, hen eglwys plwyf Dinas Powys, a’i thŵr gorllewinol tal ymysg y cerrig beddau"),
    "dinas-powys-st-peter": fig("dinas-powys", "5080745", "Jaggery", 640, 478,
                                "St Peter’s Church, Dinas Powys, built in 1929–30 to the design of J. Coates Carter",
                                "Eglwys Sant Pedr, Dinas Powys, a godwyd yn 1929–30 i gynllun J. Coates Carter"),
    "llanymynech-st-agatha": fig("llanymynech", "5538520", "Eirian Evans", 640, 480,
                                 "St Agatha’s Church, Llanymynech, rebuilt in 1844–45 by Thomas Penson, with its round-arched tower and spire",
                                 "Eglwys Santes Agatha, Llanymynech, a ailgodwyd yn 1844–45 gan Thomas Penson, a’i thŵr bwaog crwn a’i meindwr"),
    "llanymynech-incline": fig("llanymynech", "4481032", "David Smith", 640, 480,
                               "Old rails of a limestone incline below the quarry cliffs on Llanymynech Hill, with the restored winding drum beyond",
                               "Hen gledrau inclein calchfaen o dan glogwyni’r chwarel ar Fryn Llanymynech, a’r drwm weindio wedi’i adfer y tu hwnt"),
    "llanymynech-wharf": fig("llanymynech", "6294445", "Eirian Evans", 640, 480,
                             "The canal at Llanymynech Wharf, with the stone wharf building now used as a visitor centre",
                             "Y gamlas yng Nglanfa Llanymynech, a’r adeilad carreg ar y lanfa sydd bellach yn ganolfan ymwelwyr"),
    "bodelwyddan-marble-interior": fig("bodelwyddan", "5159628", "Gary Rogers", 640, 480,
                                       "Inside the Marble Church, Bodelwyddan: the marble columns of the nave, the carved oak pews and the east window",
                                       "Y tu mewn i’r Eglwys Farmor, Bodelwyddan: colofnau marmor corff yr eglwys, y seddau derw cerfiedig a ffenestr y dwyrain"),
    "bodelwyddan-war-graves": fig("bodelwyddan", "6036381", "David Dixon", 640, 427,
                                  "The rows of war graves in the churchyard of St Margaret’s, Bodelwyddan, with small Canadian flags beside the headstones",
                                  "Rhesi beddau rhyfel ym mynwent y Santes Marged, Bodelwyddan, a baneri bach Canada wrth y cerrig beddau"),
    "bodelwyddan-castle-front": fig("bodelwyddan", "3641174", "Jeff Buck", 640, 427,
                                    "Bodelwyddan Castle, with the battlemented towers added for Sir John Hay Williams in about 1830–42",
                                    "Castell Bodelwyddan, a’r tyrau bylchog a ychwanegwyd i Syr John Hay Williams tua 1830–42"),
})
