# -*- coding: utf-8 -*-
"""In-text Geograph photos for four town pages grown on 15 December 2026 (batch t1215a): Newport, Clydach, Mumbles
and Aberfan. Each photo was checked on Geograph for its place (title, grid square and position)."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "newport-castle-usk": fig("newport", "3467110", "Philip Halling", 640, 425,
                              "Newport Castle on the bank of the River Usk at low tide",
                              "Castell Casnewydd ar lan afon Wysg ar drai"),
    "newport-stwoolos-cath": fig("newport", "5773340", "Jaggery", 640, 517,
                                 "St Woolos Cathedral on Stow Hill, Newport, from the south",
                                 "Eglwys Gadeiriol Gwynllyw ar Stow Hill, Casnewydd, o’r de"),
    "newport-transporter-east": fig("newport", "2984634", "Robin Drayton", 640, 480,
                                    "The eastern end of the Newport Transporter Bridge, with its gondola",
                                    "Pen dwyreiniol Pont Gludo Casnewydd, gyda’i gondola"),
    "clydach-lock-canal": fig("clydach", "4206803", "Kevin Corcoran", 640, 302,
                              "Clydach Lock on the Swansea Canal",
                              "Loc Clydach ar Gamlas Abertawe"),
    "clydach-mond-works": fig("clydach", "4206810", "Kevin Corcoran", 640, 494,
                              "The Mond nickel works beside the Swansea Canal at Clydach",
                              "Gwaith nicel y Mond wrth Gamlas Abertawe yng Nghlydach"),
    "clydach-church-chimney": fig("clydach", "177128", "Nigel Davies", 640, 480,
                                  "A church in Clydach, with the tall chimney of the nickel refinery beyond",
                                  "Eglwys yng Nghlydach, a simnai dal y burfa nicel y tu hwnt iddi"),
    "mumbles-oystermouth-castle": fig("mumbles", "3845692", "Alan Richards", 640, 419,
                                      "Oystermouth Castle, Castell Ystumllwynarth, above Mumbles",
                                      "Castell Ystumllwynarth uwchben y Mwmbwls"),
    "mumbles-lighthouse-head": fig("mumbles", "2142650", "Len Williams", 640, 242,
                                   "The Mumbles lighthouse on the outer island off Mumbles Head",
                                   "Goleudy’r Mwmbwls ar yr ynys allanol ger Pen y Mwmbwls"),
    "mumbles-pier-lifeboat": fig("mumbles", "4393023", "Jo and Steve Turner", 640, 427,
                                 "Mumbles Pier and its lifeboat station in 2008",
                                 "Pier y Mwmbwls a’i orsaf bad achub yn 2008"),
    "aberfan-memorial-garden": fig("aberfan", "3380467", "Stephen McKay", 640, 428,
                                   "The Aberfan Memorial Garden, on the site of Pantglas Junior School",
                                   "Gardd Goffa Aberfan, ar safle Ysgol Iau Pantglas"),
    "aberfan-cemetery-arches": fig("aberfan", "3563157", "Jaggery", 640, 480,
                                   "The white arches of the disaster memorials in Aberfan Cemetery",
                                   "Bwâu gwyn cofebion y trychineb ym Mynwent Aberfan"),
})
