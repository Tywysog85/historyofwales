# -*- coding: utf-8 -*-
"""In Brief boxes for three town pages grown to ten minutes on 24 December 2026 (batch t1224h): Colwyn Bay, Conwy and
Caerleon. Every fact agrees with the woven text in src/woven_t1224h.py. (Caerleon's box replaces the shorter one in
src/inbrief_vp1219.py, which loads later and is skipped by setdefault.)"""

BRIEF = {
    "town-colwyn-bay.html": dict(
        en="Colwyn Bay, Bae Colwyn, grew in the old parish of Llandrillo-yn-Rhos, once called Dinerth, the fort of the bear, after the hillfort on Bryn Euryn. Ednyfed Fychan, chief minister of Llywelyn the Great, is said to have had his court at Llys Euryn. After the Pwllycrochan estate was sold in 1865, the estate company of 1875 built a town of 21,566 people by 1921. The National Eisteddfod came in 1910 and 1947, and the town became a borough in 1934.",
        cy="Tyfodd Bae Colwyn yn hen blwyf Llandrillo-yn-Rhos, a elwid gynt yn Dinerth, caer yr arth, ar ôl y fryngaer ar Fryn Euryn. Dywedir bod gan Ednyfed Fychan, prif weinidog Llywelyn Fawr, ei lys yn Llys Euryn. Wedi gwerthu stad Pwllycrochan yn 1865, cododd cwmni’r stad o 1875 dref o 21,566 o bobl erbyn 1921. Daeth yr Eisteddfod Genedlaethol yn 1910 ac 1947, a daeth y dref yn fwrdeistref yn 1934.",
        about=dict(jobTitle=None, events=[("Pwllycrochan estate sold", "1865", "Colwyn Bay"), ("National Eisteddfod at Colwyn Bay", "1910", "Colwyn Bay"), ("Charter of Incorporation of the Borough of Colwyn Bay", "1934-09-20", "Colwyn Bay"), ("National Eisteddfod at Colwyn Bay", "1947", "Colwyn Bay")],
                   alternateName=["Bae Colwyn"], homeLocation=None)),
    "town-conwy.html": dict(
        en="Conwy, of old Caer Gyffin, takes its name from its river. Aberconwy Abbey, founded in 1186, was the abbey of the princes: Llywelyn the Great was buried there in 1240, and its church is still the parish church. Edward I built the castle and the walls in 1283–7, the most complete medieval town wall in Wales. Owain Glyndŵr’s men took the castle on Good Friday 1401, Robert Wynn built Plas Mawr in 1576–85, and Telford’s bridge opened in 1826.",
        cy="Mae Conwy, Caer Gyffin gynt, yn cael ei henw o’i hafon. Abaty Aberconwy, a sefydlwyd yn 1186, oedd abaty’r tywysogion: claddwyd Llywelyn Fawr yno yn 1240, a’i eglwys yw eglwys y plwyf o hyd. Cododd Edward I y castell a’r muriau yn 1283–7, y mur tref canoloesol mwyaf cyflawn yng Nghymru. Cipiodd gwŷr Owain Glyndŵr y castell ddydd Gwener y Groglith 1401, cododd Robert Wynn Blas Mawr yn 1576–85, ac agorodd pont Telford yn 1826.",
        about=dict(jobTitle=None, events=[("Foundation of Aberconwy Abbey", "1186-07-24", "Conwy"), ("Borough of Conwy founded", "1284", "Conwy"), ("Conwy Castle taken for Owain Glyndŵr", "1401-04-01", "Conwy"), ("Telford’s suspension bridge opened", "1826-07-01", "Conwy")],
                   alternateName=["Aberconwy", "Caer Gyffin"], homeLocation=None)),
    "town-caerleon.html": dict(
        en="Caerleon, Caerllion, the fort of the legions, was Isca, the fortress of the Second Augustan Legion, built in AD 75 below the Iron Age hillfort of Lodge Wood. Its amphitheatre of about AD 90 is the most complete in Britain. Gildas places here the martyrs Julius and Aaron, and Welsh tradition holds that Arthur kept his court here. Welsh lords held Caerleon from 1154 until William Marshal took it in 1217, and its museum, opened in 1850, keeps the story of Isca.",
        cy="Caerllion, caer y llengoedd, oedd Isca, caer yr Ail Leng Awgwstaidd, a godwyd yn 75 OC islaw bryngaer Oes yr Haearn Lodge Wood. Ei hamffitheatr o tua 90 OC yw’r fwyaf cyflawn ym Mhrydain. Mae Gildas yn gosod y merthyron Julius ac Aaron yma, ac yn ôl traddodiad Cymru yma y cadwai Arthur ei lys. Daliodd arglwyddi Cymreig Gaerllion o 1154 nes i William Marshal ei chipio yn 1217, ac mae ei hamgueddfa, a agorodd yn 1850, yn cadw stori Isca.",
        about=dict(jobTitle=None, events=[("Isca legionary fortress built", "0075", "Caerleon"), ("Iorwerth ab Owain wins back Caerleon", "1173-07-21", "Caerleon"), ("William Marshal takes Caerleon", "1217", "Caerleon"), ("Caerleon museum opens", "1850", "Caerleon")],
                   alternateName=["Caerllion", "Isca"], homeLocation=None)),
}
