# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 24 December 2026 (batch t1224b): Moelfre, Llanfyllin
and Llanfaches. Each photo was checked on Geograph for its place (title, grid square and position) and looked at
before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "moelfre-st-gallgo": fig("moelfre", "1191572", "Eric Jones", 640, 480,
                             "St Gallgo’s Church, Llanallgo, the old parish church of Moelfre, with its cross-shaped plan and bellcote among the gravestones",
                             "Eglwys Sant Gallgo, Llanallgo, hen eglwys plwyf Moelfre, ar ffurf croes a’i chlochdy ymysg y cerrig beddau"),
    "moelfre-roose-hughes-grave": fig("moelfre", "1191586", "Eric Jones", 640, 480,
                                      "The railed grave of the Rev. Stephen Roose Hughes, rector of Llanallgo at the wreck of the Royal Charter, in Llanallgo churchyard",
                                      "Bedd y Parch. Stephen Roose Hughes, rheithor Llanallgo adeg llongddrylliad y Royal Charter, a’i ganllawiau haearn, ym mynwent Llanallgo"),
    "moelfre-dic-evans": fig("moelfre", "7884626", "Robin Drayton", 640, 465,
                             "The statue of coxswain Richard (Dic) Evans on the headland above the Moelfre lifeboat station",
                             "Cerflun y llywiwr Richard (Dic) Evans ar y pentir uwchben gorsaf bad achub Moelfre"),
    "llanfyllin-st-myllin": fig("llanfyllin", "21495", "J M Briscoe", 640, 480,
                                "St Myllin’s Church, Llanfyllin, built of brick with its pinnacled tower, seen across the valley among the houses of the town",
                                "Eglwys Sant Myllin, Llanfyllin, o frics a’i thŵr pinaclog, i’w gweld ar draws y dyffryn ymysg tai’r dref"),
    "llanfyllin-pendref": fig("llanfyllin", "7876809", "John H Darch", 640, 480,
                              "Pendref Chapel, Llanfyllin, the red-brick Independent chapel of 1829 behind its burial ground",
                              "Capel Pendref, Llanfyllin, capel brics coch yr Annibynwyr o 1829 y tu ôl i’w fynwent"),
    "llanfyllin-y-dolydd": fig("llanfyllin", "6259148", "John H Darch", 640, 480,
                               "The Master’s House of Y Dolydd, the Llanfyllin Union Workhouse of 1838, seen from the boys’ courtyard",
                               "Tŷ’r Meistr yn Y Dolydd, Tloty Undeb Llanfyllin o 1838, o iard y bechgyn"),
    "llanfaches-st-dubritius": fig("llanfaches", "118612", "Colin Bates", 640, 481,
                                   "St Dubritius Church, Llanfaches, with its low saddleback-roofed tower behind the churchyard wall",
                                   "Eglwys Sant Dyfrig, Llanfaches, a’i thŵr isel â tho cyfrwy y tu ôl i fur y fynwent"),
    "llanfaches-tabernacle": fig("llanfaches", "3360389", "Jaggery", 640, 480,
                                 "The Tabernacle chapel and chapelyard, Llanfaches, with the Wroth Memorial Hall of 1924 at its west end",
                                 "Capel y Tabernacl a’i fynwent, Llanfaches, a Neuadd Goffa Wroth o 1924 ar ei ben gorllewinol"),
    "llanfaches-turnpike": fig("llanfaches", "3782406", "Jaggery", 640, 432,
                               "The old turnpike cottage at the junction of Pike Road, near Llanfaches, with its pointed Gothic windows and doorway",
                               "Yr hen dollty ar gyffordd Pike Road, ger Llanfaches, a’i ffenestri a’i ddrws Gothig pigfain"),
})
