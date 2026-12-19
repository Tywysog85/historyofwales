"""Pictures in the text for Saint Cybi of Holyhead and Saint Tudno of the Great Orme (19 December 2026).
Same shape and placing as src/person_pics_sport.py (each picture beside the paragraph about its subject).
Every file is already on the site (src/photo_files.json).
"""
from person_pics_sport import fig, place as _place, C, PD, SA2, SA3  # noqa: F401

PICS = {
    "cybi": [
        fig('The north wall of Caer Gybi (Roman Fort) - geograph.org.uk - 5165623.jpg', 'Jeff Buck', SA2,
            'The north wall of Caer Gybi at Holyhead, the late Roman fort built against raiders from Ireland, inside which Cybi founded his monastery',
            'Mur gogleddol Caer Gybi yng Nghaergybi, y gaer Rufeinig ddiweddar a godwyd rhag ysbeilwyr o Iwerddon, ac y sefydlodd Cybi ei fynachlog o’i mewn', 1280, 853),
        fig("St Cybi's Church, Holyhead - geograph.org.uk - 5165576.jpg", 'Jeff Buck', SA2,
            'St Cybi’s Church, Holyhead, rebuilt about 1480 to 1520 inside the Roman walls, with its seventeenth-century tower',
            'Eglwys Sant Cybi, Caergybi, a ailgodwyd tua 1480 hyd 1520 o fewn y muriau Rhufeinig, gyda’i thŵr o’r ail ganrif ar bymtheg', 1280, 853),
        fig('Eglwys y Bedd, Holyhead (geograph 5165600).jpg', 'Jeff Buck', SA2,
            'Eglwys y Bedd, the chapel of the grave, in St Cybi’s churchyard at Holyhead, the nave of a fourteenth-century church that became a school in 1748',
            'Eglwys y Bedd, capel y bedd, ym mynwent Sant Cybi yng Nghaergybi, corff eglwys o’r bedwaredd ganrif ar ddeg a aeth yn ysgol yn 1748', 1280, 853),
    ],
    "tudno": [
        fig('Great Orme Copper Mines - geograph.org.uk - 2427624.jpg', 'David Dixon', SA2,
            'The opencast Bronze Age copper workings of the Great Orme mines, dug about four thousand years ago on Tudno’s headland',
            'Gweithfeydd copr agored Oes yr Efydd ym mwyngloddiau’r Gogarth, a gloddiwyd tua phedair mil o flynyddoedd yn ôl ar bentir Tudno', 1280, 960),
        fig('GreatOrmePanorama.jpg', 'Velela', PD,
            'The Great Orme, Y Gogarth, the limestone headland above Llandudno where Tudno lived as a hermit in Ogof Llech',
            'Y Gogarth, y pentir calchfaen uwchben Llandudno lle bu Tudno fyw fel meudwy yn Ogof Llech', 1280, 413),
        fig('Llandudno1-P7230365T.jpg', 'Noel Walley', SA3,
            'Llandudno and its bay below the Great Orme, the Victorian resort that grew from 1849 and still bears the name of Tudno',
            'Llandudno a’i bae islaw’r Gogarth, y dref wyliau Fictoraidd a dyfodd o 1849 ac sy’n dal i ddwyn enw Tudno', 1280, 615),
    ],
}

AT = {  # (person id, Commons file) -> a phrase from the English text the picture belongs beside (see place())
    ('cybi', 'The north wall of Caer Gybi (Roman Fort) - geograph.org.uk - 5165623.jpg'):
        'It was built about AD 300 to guard the coast',
    ('cybi', "St Cybi's Church, Holyhead - geograph.org.uk - 5165576.jpg"):
        'The church that stands inside the Roman walls today',
    ('cybi', 'Eglwys y Bedd, Holyhead (geograph 5165600).jpg'):
        'The chapel of the grave that stands today',
    ('tudno', 'Great Orme Copper Mines - geograph.org.uk - 2427624.jpg'):
        'Tudno’s headland was famous long before him',
    ('tudno', 'GreatOrmePanorama.jpg'):
        'Ogof Llech is one of several caves',
    ('tudno', 'Llandudno1-P7230365T.jpg'):
        'The small fishing and copper-mining town became a great Victorian resort',
}


def place(long):
    _place(long, PICS, "src/person_pics_ct19.py", "ct19", AT)
