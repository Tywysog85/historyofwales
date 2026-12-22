# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222j): Guilsfield, Myddfai and
Chirk. Each photo was checked on Geograph for its place (title, grid square and position) and looked at before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "guilsfield-church-yews": fig("guilsfield", "2239279", "John Firth", 640, 427,
                                  "St Aelhaearn’s church, Guilsfield, its tower and spire among the churchyard yews",
                                  "Eglwys Aelhaearn, Cegidfa, a’i thŵr a’i meindwr ymhlith ywennod y fynwent"),
    "guilsfield-font": fig("guilsfield", "3561960", "John Firth", 480, 640,
                           "The old font in St Aelhaearn’s church, Guilsfield, with a carved face on its bowl",
                           "Yr hen fedyddfaen yn eglwys Aelhaearn, Cegidfa, ag wyneb wedi’i gerfio ar ei fowlen"),
    "guilsfield-canal-arm": fig("guilsfield", "570826", "Penny Mayes", 640, 480,
                                "The old line of the Guilsfield branch of the Montgomeryshire Canal, now grassed over, at Bridge",
                                "Hen lwybr cangen Cegidfa o Gamlas Trefaldwyn, dan laswellt bellach, yn Bridge"),
    "myddfai-esgair-llaethdy": fig("myddfai", "4107626", "Alan Richards", 640, 480,
                                   "Walkers on the lane near Esgair Llaethdy, with the slopes of Mynydd Myddfai beyond",
                                   "Cerddwyr ar y lôn ger Esgair Llaethdy, â llethrau Mynydd Myddfai y tu hwnt"),
    "myddfai-st-michael": fig("myddfai", "2950222", "Philip Halling", 640, 425,
                              "St Michael’s church, Myddfai, and its porch, from the churchyard path",
                              "Eglwys Sant Mihangel, Myddfai, a’i phorth, o lwybr y fynwent"),
    "myddfai-barrel-roof": fig("myddfai", "7674746", "Alan Hughes", 480, 640,
                               "The late medieval barrel roof and arcade of St Michael’s church, Myddfai",
                               "To casgen canoloesol diweddar ac arcêd eglwys Sant Mihangel, Myddfai"),
    "chirk-davies-gates": fig("chirk", "6885237", "Oliver Dixon", 640, 480,
                              "The Davies brothers’ gates to Chirk Castle park, painted white, beside the lodge at the lower entrance",
                              "Gatiau’r brodyr Davies i barc Castell y Waun, wedi’u paentio’n wyn, wrth y porthordy ger y fynedfa isaf"),
    "chirk-aqueduct-viaduct": fig("chirk", "7591267", "Philip Halling", 640, 428,
                                  "Chirk Aqueduct, with the railway viaduct beyond",
                                  "Traphont ddŵr y Waun, a’r draphont reilffordd y tu hwnt"),
    "chirk-st-mary": fig("chirk", "7570562", "Richard Hoare", 480, 640,
                         "St Mary’s church, Chirk, and its tower, from the churchyard",
                         "Eglwys y Santes Fair, y Waun, a’i thŵr, o’r fynwent"),
})
