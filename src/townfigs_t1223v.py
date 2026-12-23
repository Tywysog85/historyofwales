# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 23 December 2026 (batch t1223v): Crymych, Llangernyw and
Newcastle Emlyn. Each photo was checked on Geograph for its place (title, grid square and position) and looked at
before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "crymych-from-frenni": fig("crymych", "3876571", "Shaun Butler", 640, 480,
                               "Crymych and its fields seen from Frenni Fawr, with the livestock market and industrial estate in front",
                               "Crymych a’i gaeau o Frenni Fawr, gyda’r mart a’r ystad ddiwydiannol o’u blaen"),
    "crymych-seion": fig("crymych", "6876528", "Dylan Moore", 640, 427,
                         "Seion Baptist Chapel, Crymych, with its date of 1900 and tall round-headed windows",
                         "Capel y Bedyddwyr Seion, Crymych, gyda’r dyddiad 1900 a’i ffenestri tal â phennau crwn"),
    "crymych-arms": fig("crymych", "6876540", "Dylan Moore", 640, 396,
                        "The Crymych Arms in the village centre, with the Welsh flag flying outside",
                        "Tafarn y Crymych Arms yng nghanol y pentref, a baner Cymru’n chwifio y tu allan"),
    "llangernyw-stones": fig("llangernyw", "1160384", "Eirian Evans", 480, 640,
                             "The two early pillar stones cut with crosses beside the south side of St Digain’s Church, Llangernyw",
                             "Y ddwy garreg biler gynnar â chroesau arnynt ar ochr ddeheuol Eglwys Sant Digain, Llangernyw"),
    "llangernyw-church": fig("llangernyw", "6167625", "Meirion", 640, 480,
                             "St Digain’s Church, Llangernyw, whitewashed, with its bellcote over the west end",
                             "Eglwys Sant Digain, Llangernyw, wedi’i gwyngalchu, a’i chlochdy uwchben y pen gorllewinol"),
    "llangernyw-lychgate": fig("llangernyw", "6167763", "Meirion", 640, 480,
                               "The lychgate of St Digain’s Church, Llangernyw, dated 1745, with its iron gates and weathervane",
                               "Porth mynwent Eglwys Sant Digain, Llangernyw, a’r dyddiad 1745 arno, gyda’i giatiau haearn a’i geiliog gwynt"),
    "newcastle-emlyn-gatehouse": fig("newcastle-emlyn", "7368241", "Sandy Gerrard", 640, 480,
                                     "The ruined gatehouse of Newcastle Emlyn Castle on its ridge above the Teifi",
                                     "Porth adfeiliedig Castell Castellnewydd Emlyn ar ei grib uwchben y Teifi"),
    "newcastle-emlyn-bridge": fig("newcastle-emlyn", "8222631", "Alan Richards", 640, 480,
                                  "The stone bridge over the Teifi between Newcastle Emlyn and Adpar",
                                  "Y bont garreg dros y Teifi rhwng Castellnewydd Emlyn ac Adpar"),
    "newcastle-emlyn-market-hall": fig("newcastle-emlyn", "2029213", "Chris Downer", 640, 480,
                                       "The Town Hall and market hall of 1892, with its clock lantern, at the meeting of Sycamore Street and Bridge Street",
                                       "Neuadd y Dref a’r neuadd farchnad o 1892, gyda’i llusern cloc, lle mae Sycamore Street a Bridge Street yn cwrdd"),
})
