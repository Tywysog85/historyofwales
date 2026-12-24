# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 24 December 2026 (batch t1224a): Ysbyty Ifan, Bethesda and
Monmouth. Each photo was checked on Geograph for its place (title, description and grid square) and looked at before
use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "ysbyty-ifan-church": fig("ysbyty-ifan", "209648", "Terry Hughes", 640, 427,
                              "St John’s Church, Ysbyty Ifan, the slate church of 1861 among the gravestones of its churchyard",
                              "Eglwys Sant Ioan, Ysbyty Ifan, eglwys lechfaen 1861 ymysg cerrig beddau’r fynwent"),
    "ysbyty-ifan-bridge": fig("ysbyty-ifan", "1170462", "Eirian Evans", 640, 480,
                              "Pont Ysbyty Ifan, the old two-arched stone bridge over the young river Conwy in the middle of the village",
                              "Pont Ysbyty Ifan, yr hen bont garreg ddwy fwa dros afon Conwy ifanc yng nghanol y pentref"),
    "ysbyty-ifan-uplands": fig("ysbyty-ifan", "131824", "David Medcalf", 640, 480,
                               "Upland fields and moorland seen from above Ysbyty Ifan, with snow on the high hills beyond",
                               "Caeau’r ucheldir a’r rhostir o’r bryn uwchben Ysbyty Ifan, ag eira ar y bryniau uchel draw"),
    "bethesda-capel-bethesda": fig("bethesda", "7525791", "Richard Law", 640, 572,
                                   "Capel Bethesda on the High Street, the chapel that gave the town its name, with its ornate front of 1872–5",
                                   "Capel Bethesda ar y Stryd Fawr, y capel a roddodd ei enw i’r dref, a’i ffrynt addurnedig o 1872–5"),
    "bethesda-capel-jerusalem": fig("bethesda", "771433", "Eirian Evans", 640, 480,
                                    "Capel Jerusalem, Bethesda, the great Calvinistic Methodist chapel, seen across the gardens in front of it",
                                    "Capel Jerwsalem, Bethesda, capel mawr y Methodistiaid Calfinaidd, dros yr ardd o’i flaen"),
    "bethesda-penrhyn-quarry": fig("bethesda", "432373", "Eric Jones", 640, 380,
                                   "The galleries and tips of the Penrhyn quarry high above the houses of Bethesda, seen from Cilfodan",
                                   "Ponciau a thomenni chwarel y Penrhyn yn uchel uwchben tai Bethesda, o Gilfodan"),
    "monmouth-priory-oriel": fig("monmouth", "648841", "Eirian Evans", 640, 480,
                                 "The Priory on Priory Street, Monmouth, with the oriel known as Geoffrey of Monmouth’s window on the left and the spire of St Mary’s behind",
                                 "Y Priordy yn Priory Street, Trefynwy, gyda’r ffenestr grog a elwir yn ffenestr Sieffre o Fynwy ar y chwith a meindwr y Santes Fair y tu ôl"),
    "monmouth-rolls-henry": fig("monmouth", "3665411", "Philip Halling", 425, 640,
                                "The statue of Charles Rolls holding a model aeroplane, with King Henry V in his niche on the Shire Hall behind",
                                "Cerflun Charles Rolls yn dal model o awyren, a’r Brenin Harri V yn ei gilfach ar Neuadd y Sir y tu ôl"),
    "monmouth-kymin-round-house": fig("monmouth", "606059", "Philip Halling", 426, 640,
                                      "The Round House on the Kymin, the white castellated tower of 1794 on the hill above Monmouth",
                                      "Y Tŷ Crwn ar y Cymin, y tŵr gwyn â bylchfuriau o 1794 ar y bryn uwchben Trefynwy"),
})
