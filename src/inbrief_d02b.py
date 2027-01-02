# -*- coding: utf-8 -*-
"""In Brief boxes for five pages grown to ten minutes by helper d02b (2 January 2027): Thomas Button in Hudson Bay,
the slate landscape World Heritage Site, Thomas Charles’s schools, the Society for Utilising the Welsh Language,
and Huw Morys (Eos Ceiriog). Every fact is from the page text (src/woven_d02b.py)."""

BRIEF = {
    "event-thomas-button-in-hudson-bay.html": dict(
        en="Thomas Button of Glamorgan, captain to Henry, Prince of Wales, sailed in the spring of 1612 with the Resolution and the Discovery to find Henry Hudson and the North West Passage. He was the first to cross Hudson Bay from east to west, entered Port Nelson on 15 August 1612 and wintered there, raised a cross and named the land New Wales. In 1613 he sailed north to 65 degrees before coming home. He later served as admiral on the Irish coast, and in 1631 Luke Foxe found his fallen cross at Port Nelson and raised it again.",
        cy="Hwyliodd Thomas Button o Forgannwg, capten i Harri, Tywysog Cymru, yng ngwanwyn 1612 gyda’r Resolution a’r Discovery i chwilio am Henry Hudson a Bwlch y Gogledd-orllewin. Ef oedd y cyntaf i groesi Bae Hudson o’r dwyrain i’r gorllewin; aeth i mewn i Port Nelson ar 15 Awst 1612 a gaeafu yno, cododd groes ac enwi’r wlad yn Gymru Newydd. Yn 1613 hwyliodd i’r gogledd hyd 65 gradd cyn dod adref. Wedyn bu’n llyngesydd ar arfordir Iwerddon, ac yn 1631 cafodd Luke Foxe ei groes wedi syrthio ym Mhort Nelson a’i chodi eto.",
        about=dict(jobTitle=None, events=[("Button enters Port Nelson and winters there", "1612-08-15", "Port Nelson"),
                                          ("Button reaches 65 degrees north", "1613-07-29", "Hudson Bay"),
                                          ("Luke Foxe re-raises Button’s cross", "1631-08-15", "Port Nelson")],
                   alternateName=["Sir Thomas Button", "New Wales"], homeLocation=None)),
    "event-the-slate-landscape-world-heritage.html": dict(
        en="The Slate Landscape of Northwest Wales became a UNESCO World Heritage Site on 28 July 2021. It takes in the quarries, inclines, railways, mills, ports, villages and chapels of the Ogwen valley, Dinorwig and Llanberis, the Nantlle valley, Ffestiniog and Porthmadog, and Gorseddau and Bryneglwys. Slate from Gwynedd roofed the Industrial Revolution and went all over the world from Port Penrhyn and Porthmadog. The quarrymen kept Cymraeg, the caban and the chapel at the heart of their lives, and stood together in the Great Strike at Penrhyn from 1900 to 1903.",
        cy="Daeth Tirwedd Llechi Gogledd-orllewin Cymru yn Safle Treftadaeth y Byd UNESCO ar 28 Gorffennaf 2021. Mae’n cynnwys chwareli, incleins, rheilffyrdd, melinau, porthladdoedd, pentrefi a chapeli Dyffryn Ogwen, Dinorwig a Llanberis, Dyffryn Nantlle, Ffestiniog a Phorthmadog, a Gorseddau a Bryneglwys. Llechi Gwynedd a doeodd y Chwyldro Diwydiannol, a’u hanfon dros y byd o Borth Penrhyn a Phorthmadog. Cadwodd y chwarelwyr y Gymraeg, y caban a’r capel yn ganolog i’w bywyd, a safasant gyda’i gilydd yn Streic Fawr y Penrhyn o 1900 hyd 1903.",
        about=dict(jobTitle=None, events=[("Great Strike at the Penrhyn quarry begins", "1900-11", "Bethesda"),
                                          ("Inscribed as a UNESCO World Heritage Site", "2021-07-28", "Gwynedd")],
                   alternateName=["The Slate Landscape of Northwest Wales", "Tirwedd Llechi Gogledd-orllewin Cymru"], homeLocation=None)),
    "event-thomas-charless-schools.html": dict(
        en="Thomas Charles, born in 1755 in Llanfihangel Abercywyn, Carmarthenshire, settled at Bala after marrying Sally Jones at Llanycil in 1783. From the 1780s he sent out travelling teachers on the pattern of Griffith Jones’s circulating schools, and from them grew the Sunday schools that taught a nation, young and old, to read the Bible in Cymraeg. His plea for Welsh Bibles led to the British and Foreign Bible Society in 1804, and Mary Jones’s walk to Bala for a Bible became its best known story. He led the Methodists of north Wales and died in 1814.",
        cy="Ymsefydlodd Thomas Charles, a aned yn 1755 yn Llanfihangel Abercywyn, Sir Gaerfyrddin, yn y Bala wedi priodi Sally Jones yn Llanycil yn 1783. O’r 1780au anfonodd athrawon teithiol allan ar batrwm ysgolion cylchynol Griffith Jones, ac ohonynt tyfodd yr ysgolion Sul a ddysgodd genedl gyfan, hen ac ifanc, i ddarllen y Beibl yn Gymraeg. Arweiniodd ei ble am Feiblau Cymraeg at y Feibl Gymdeithas Frutanaidd a Thramor yn 1804, a daeth taith Mary Jones i’r Bala am Feibl yn stori enwocaf iddi. Arweiniodd Fethodistiaid y gogledd a bu farw yn 1814.",
        about=dict(jobTitle=None, events=[("Thomas Charles marries Sally Jones at Llanycil", "1783-08", "Llanycil"),
                                          ("British and Foreign Bible Society founded", "1804", "London"),
                                          ("The Methodists ordain their own ministers", "1811", "Wales")],
                   alternateName=["Ysgolion Thomas Charles", "Thomas Charles of Bala"], homeLocation=None)),
    "event-a-society-for-welsh-in-the-schools.html": dict(
        en="The Society for Utilising the Welsh Language in Education, Cymdeithas yr Iaith Gymraeg, was founded at the National Eisteddfod in Aberdare in 1885 by Dan Isaac Davies and his friends, after the Cymmrodorion questions of 1884. It argued that the children of Wales should learn through Cymraeg as well as English. Its work won Cymraeg a place in the school code, a specific subject in 1890, teaching through Cymraeg in 1893, and in 1907 a Welsh Department of the Board of Education. Beriah Gwynfe Evans was its first secretary.",
        cy="Sefydlwyd Cymdeithas yr Iaith Gymraeg, y Society for Utilising the Welsh Language in Education, yn Eisteddfod Genedlaethol Aberdâr yn 1885 gan Dan Isaac Davies a’i gyfeillion, wedi holiadau’r Cymmrodorion yn 1884. Dadleuai y dylai plant Cymru ddysgu drwy’r Gymraeg yn ogystal â’r Saesneg. Enillodd ei gwaith le i’r Gymraeg yng nghod yr ysgolion, yn bwnc penodol yn 1890, yn iaith dysgu yn 1893, ac yn 1907 Adran Gymreig y Bwrdd Addysg. Beriah Gwynfe Evans oedd ei hysgrifennydd cyntaf.",
        about=dict(jobTitle=None, events=[("Society founded at the National Eisteddfod", "1885", "Aberdare"),
                                          ("Cymraeg made a specific subject of the code", "1890", "Wales"),
                                          ("Welsh Department of the Board of Education set up", "1907", "London")],
                   alternateName=["Society for Utilising the Welsh Language in Education", "Cymdeithas yr Iaith Gymraeg (1885)"], homeLocation=None)),
    "person-huw-morys.html": dict(
        en="Huw Morys, Eos Ceiriog (1622–1709), was the best-loved Welsh poet of the seventeenth century. He lived from about 1647 at Pontymeibion in the Ceiriog valley, in the parish of Llansilin, where he was churchwarden and a staunch royalist. He filled the free accented metres with cynghanedd and wrote them to be sung to popular tunes, so that his carols, elegies and love poems were sung all over Wales. His patrons included Sir William Williams of Glasgoed and the Myddeltons of Chirk Castle. He was buried at Llansilin on 31 August 1709.",
        cy="Huw Morys, Eos Ceiriog (1622–1709), oedd bardd Cymraeg mwyaf poblogaidd yr ail ganrif ar bymtheg. Bu’n byw o tua 1647 ym Mhontymeibion yn Nyffryn Ceiriog, ym mhlwyf Llansilin, lle’r oedd yn warden eglwys ac yn Frenhinwr selog. Llanwodd y mesurau rhydd acennog â chynghanedd a’u llunio i’w canu ar donau poblogaidd, fel y cenid ei garolau, ei farwnadau a’i gerddi serch drwy Gymru gyfan. Ymhlith ei noddwyr roedd Syr William Williams o Lasgoed a Myddeltoniaid Castell y Waun. Fe’i claddwyd yn Llansilin ar 31 Awst 1709.",
        about=dict(jobTitle="Poet", events=[("Moves to Pontymeibion with his family", "1647", "Llansilin"),
                                            ("Ymddiddan rhwng y gwir Brotestant a’r Eglwys printed", "1707", "Shrewsbury"),
                                            ("Buried at Llansilin", "1709-08-31", "Llansilin")],
                   alternateName=["Eos Ceiriog", "Huw Morus"], homeLocation=["Pontymeibion"])),
}
