# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 23 December 2026 (batch t1223s): Caerwent, Coedpoeth and
Caergwrle. Each photo was checked on Geograph for its place (title, grid square and position) and looked at before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "caerwent-roman-foundations": fig("caerwent", "6700155", "Colin Smith", 640, 480,
                                      "Foundations of buildings of the Roman town, Venta Silurum, laid open within Caerwent village",
                                      "Sylfeini adeiladau’r dref Rufeinig, Venta Silurum, yn y golwg ym mhentref Caer-went"),
    "caerwent-south-wall": fig("caerwent", "6700183", "Colin Smith", 640, 337,
                               "The south wall of the Roman town at Caerwent, with one of its towers",
                               "Mur deheuol y dref Rufeinig yng Nghaer-went, gydag un o’i thyrau"),
    "caerwent-church": fig("caerwent", "4512865", "Andy Stott", 640, 480,
                           "The Church of St Stephen and St Tathan, Caerwent, with its tower and porch",
                           "Eglwys Sant Steffan a Sant Tathan, Caer-went, â’i thŵr a’i phorth"),
    "coedpoeth-bathafarn-chapel": fig("coedpoeth", "662683", "Eirian Evans", 640, 480,
                                      "Bathafarn Methodist Chapel on Talwrn Road, on the north side of Coedpoeth",
                                      "Capel Methodistaidd Bathafarn ar Ffordd Talwrn, ar ochr ogleddol Coedpoeth"),
    "coedpoeth-st-tudfil": fig("coedpoeth", "959789", "Eirian Evans", 640, 480,
                               "St Tudfil’s Church beside the High Street, Coedpoeth",
                               "Eglwys Santes Tudful ger y Stryd Fawr, Coedpoeth"),
    "coedpoeth-war-memorial": fig("coedpoeth", "606236", "Eirian Evans", 480, 640,
                                  "The war memorial in the Memorial Park, Coedpoeth, with Minera Mountain behind",
                                  "Y gofeb ryfel ym Mharc y Cofio, Coedpoeth, â Mynydd Mwynglawdd y tu ôl iddi"),
    "caergwrle-castle-hill": fig("caergwrle", "4104308", "Mike Searle", 640, 427,
                                 "The ruins of Caergwrle Castle on its hilltop, above willowherb and heather",
                                 "Adfeilion Castell Caergwrle ar gopa’r bryn, uwchben helyglys a grug"),
    "caergwrle-castle-ward": fig("caergwrle", "3646018", "Chris McAuley", 640, 480,
                                 "Inside Caergwrle Castle: the broken curtain wall and the ruined tower",
                                 "Y tu mewn i Gastell Caergwrle: y llenfur drylliedig a’r tŵr adfeiliedig"),
    "caergwrle-packhorse-bridge": fig("caergwrle", "1609959", "John S Turner", 640, 480,
                                      "The packhorse bridge over the River Alyn at Caergwrle",
                                      "Y bont bynfeirch dros afon Alun yng Nghaergwrle"),
})
