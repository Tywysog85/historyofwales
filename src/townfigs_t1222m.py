# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222m): Tenby, Llanuwchllyn and
Beddgelert. Each photo was checked on Geograph for its place (title, grid square and position) and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "tenby-fivearches": fig("tenby", "5124251", "Alan Hunt", 640, 427,
                            "The Five Arches, the surviving gate in the medieval town walls of Tenby",
                            "Y Pum Bwa, y porth sydd wedi goroesi ym muriau canoloesol Dinbych-y-pysgod"),
    "tenby-stmary": fig("tenby", "5135518", "Alan Hunt", 427, 640,
                        "St Mary’s Church, Tenby, with its tower and spire, on the High Street",
                        "Eglwys y Santes Fair, Dinbych-y-pysgod, a’i thŵr a’i meindwr, ar y Stryd Fawr"),
    "tenby-tudormerchant": fig("tenby", "5224176", "Jaggery", 480, 640,
                               "The Tudor Merchant’s House on Quay Hill, Tenby, seen from Bridge Street",
                               "Y Tŷ Masnachwr Tuduraidd ar Quay Hill, Dinbych-y-pysgod, o Bridge Street"),
    "llanuwchllyn-church": fig("llanuwchllyn", "1581678", "Eirian Evans", 640, 480,
                               "St Deiniol’s Church, Llanuwchllyn, built in 1873, with its lychgate",
                               "Eglwys Sant Deiniol, Llanuwchllyn, a godwyd yn 1873, a’i phorth mynwent"),
    "llanuwchllyn-hengapel": fig("llanuwchllyn", "139615", "Eirian Evans", 480, 640,
                                 "Yr Hen Gapel, the Old Chapel of the Independents, near Llanuwchllyn",
                                 "Yr Hen Gapel, capel yr Annibynwyr, ger Llanuwchllyn"),
    "llanuwchllyn-station": fig("llanuwchllyn", "4815418", "John Lucas", 640, 480,
                                "Llanuwchllyn station on the Bala Lake Railway, with the Great Western signal box of 1896",
                                "Gorsaf Llanuwchllyn ar Reilffordd Llyn Tegid, gyda chaban signalau’r Great Western o 1896"),
    "beddgelert-church": fig("beddgelert", "2886293", "Jeff Buck", 640, 427,
                             "St Mary’s Church, Beddgelert, once the church of the priory",
                             "Eglwys y Santes Fair, Beddgelert, eglwys y priordy gynt"),
    "beddgelert-grave": fig("beddgelert", "5802367", "Philip Halling", 640, 425,
                            "Gelert’s Grave in its field, with the path back to Beddgelert and the mountains beyond",
                            "Bedd Gelert yn ei gae, gyda’r llwybr yn ôl i Feddgelert a’r mynyddoedd y tu hwnt"),
    "beddgelert-bridge": fig("beddgelert", "2886264", "Jeff Buck", 640, 427,
                             "The bridge over the River Colwyn in the centre of Beddgelert",
                             "Y bont dros afon Colwyn yng nghanol Beddgelert"),
})
