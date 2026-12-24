# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 23 December 2026 (batch t1223y): Trehafod, Llangefni and
Newtown. Each photo was checked on Geograph for its place (title, grid square, position and the photographer's note)
and looked at before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "trehafod-trefor-engine": fig("trehafod", "680213", "Chris Allen", 640, 423,
                                  "The Trefor winding engine house at the Lewis Merthyr Colliery, with a headframe behind it",
                                  "Tŷ peiriant weindio Trefor yng Nglofa Lewis Merthyr, gyda ffrâm weindio y tu ôl iddo"),
    "trehafod-lower-eirw": fig("trehafod", "2428814", "Jaggery", 640, 527,
                               "Lower Eirw bridge, rebuilt in 1927, carrying Trehafod Road over the River Rhondda",
                               "Pont Eirw Isaf, a ailgodwyd yn 1927, yn cludo Heol Trehafod dros afon Rhondda"),
    "trehafod-headframes": fig("trehafod", "2867747", "Anthony Gostling", 640, 480,
                               "The two headframes of the old Lewis Merthyr Colliery at the Rhondda Heritage Park",
                               "Dwy ffrâm weindio hen Lofa Lewis Merthyr ym Mharc Treftadaeth y Rhondda"),
    "llangefni-cildwrn": fig("llangefni", "887403", "Eric Jones", 640, 524,
                             "Capel Cildwrn and its chapel house, where Christmas Evans lived, on the western edge of Llangefni",
                             "Capel Cildwrn a thŷ’r capel, lle bu Christmas Evans yn byw, ar gwr gorllewinol Llangefni"),
    "llangefni-moriah": fig("llangefni", "1735088", "Eirian Evans", 640, 480,
                            "Moriah, the John Elias memorial chapel of 1897, behind its railings in Llangefni",
                            "Moriah, capel coffa John Elias o 1897, y tu ôl i’w reiliau yn Llangefni"),
    "llangefni-clock": fig("llangefni", "351744", "Alan Fryer", 640, 428,
                           "The town clock of 1902 in Bulkeley Square, Llangefni, seen past the sign of the Bull Hotel",
                           "Cloc y dref o 1902 yn Sgwâr Bulkeley, Llangefni, heibio i arwydd Gwesty’r Bull"),
    "newtown-textile-museum": fig("newtown", "1386690", "Eirian Evans", 640, 480,
                                  "Weavers’ houses with the long windows of a flannel workshop above them, now the Textile Museum, Commercial Street, Newtown",
                                  "Tai gwehyddion gyda ffenestri hir gweithdy gwlanen uwch eu pennau, yr Amgueddfa Decstilau heddiw, Commercial Street, y Drenewydd"),
    "newtown-owen-tomb": fig("newtown", "661997", "Penny Mayes", 640, 481,
                             "The tomb of Robert Owen behind its ironwork railings, against the ruined church of St Mary, Newtown",
                             "Bedd Robert Owen y tu ôl i’w reiliau haearn, wrth adfeilion eglwys y Santes Fair, y Drenewydd"),
    "newtown-warehouse": fig("newtown", "2810148", "Jeremy Bolwell", 640, 480,
                             "The red-brick Pryce-Jones warehouse buildings beside Newtown railway station",
                             "Adeiladau warws brics coch Pryce-Jones ger gorsaf reilffordd y Drenewydd"),
})
