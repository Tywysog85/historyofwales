# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222k): Llanwddyn, Penclawdd and
St Davids. Each photo was checked on Geograph for its place (title, grid square and position) and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "llanwddyn-obelisk": fig("llanwddyn", "2121288", "Row17", 640, 480,
                             "The slate obelisk among the trees above the Vyrnwy dam, put up by their fellow workmen to the men who died during the dam and reservoir works",
                             "Yr obelisg llechfaen ymysg y coed uwchben argae Efyrnwy, a godwyd gan eu cyd-weithwyr i’r dynion a fu farw yn ystod y gwaith o godi’r argae a chreu’r gronfa"),
    "llanwddyn-st-wddyn": fig("llanwddyn", "2471169", "David Purchase", 640, 480,
                              "St Wddyn’s Church, Llanwddyn, built for the new village in 1887–8, with its bellcote and eight-sided apse",
                              "Eglwys Sant Wddyn, Llanwddyn, a godwyd i’r pentref newydd yn 1887–8, â’i chlochdy bach a’i chromgafell wythochrog"),
    "llanwddyn-old-village": fig("llanwddyn", "7274462", "Gareth James", 640, 480,
                                 "Low stone walls of old Llanwddyn on the dry bed of Lake Vyrnwy in September 2022, when the water fell",
                                 "Muriau carreg isel hen Lanwddyn ar wely sych Llyn Efyrnwy ym mis Medi 2022, pan ostyngodd y dŵr"),
    "penclawdd-saltings": fig("penclawdd", "3437162", "john bristow", 640, 432,
                              "Low tide on the saltings at Penclawdd, with the village on the left and the Loughor estuary beyond",
                              "Trai ar y morfa heli ym Mhen-clawdd, a’r pentref ar y chwith ac aber Llwchwr y tu hwnt"),
    "penclawdd-st-gwynour": fig("penclawdd", "257469", "Nigel Davies", 640, 480,
                                "The Church of St Gwynour at Llanyrnewydd, on the hill above Penclawdd, with its tower and spire",
                                "Eglwys Sant Gwynour yn Llanyrnewydd, ar y bryn uwchben Pen-clawdd, â’i thŵr a’i phigdwr"),
    "penclawdd-tabernacle": fig("penclawdd", "7409796", "Eirian Evans", 640, 480,
                                "Tabernacle, Penclawdd, rebuilt in 1911–12, its corner tower and spire a landmark of the village",
                                "Y Tabernacl, Pen-clawdd, a ailgodwyd yn 1911–12, a’i dŵr a’i bigdwr ar y gornel yn nod tir yn y pentref"),
    "st-davids-shrine": fig("st-davids", "6999728", "Colin Smith", 640, 480,
                            "The shrine of St David in the cathedral, its medieval arches now holding painted icons of saints",
                            "Cysegrfa Dewi Sant yn yr eglwys gadeiriol, a’i bwâu canoloesol bellach yn dal eiconau wedi’u paentio o seintiau"),
    "st-davids-palace": fig("st-davids", "2599851", "David Dixon", 640, 480,
                            "The roofless Bishop’s Palace at St Davids, largely the work of Bishop Henry de Gower, with its arcaded parapets",
                            "Llys yr Esgob heb do yn Nhyddewi, gwaith yr Esgob Henry de Gower gan mwyaf, â’i ganllawiau bwaog"),
    "st-davids-tower-gate": fig("st-davids", "7000559", "Colin Smith", 640, 435,
                                "Porth y Tŵr, the gatehouse of the cathedral close, with its eight-sided 14th-century bell tower on the right",
                                "Porth y Tŵr, porthdy clos yr eglwys gadeiriol, a’i glochdy wythochrog o’r 14eg ganrif ar y dde"),
})
