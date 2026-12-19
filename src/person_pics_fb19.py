"""Pictures in the text for pages shared on Facebook (19 Dec 2026): Desmond Llewelyn and John Dee.
Same shape and placing as src/person_pics_sport.py (each picture beside the paragraph about its subject).
"""
from person_pics_sport import fig, place as _place, C, PD, SA2, SA3  # noqa: F401

BY3 = ("CC BY 3.0", C + "by/3.0/")

PICS = {
    "desmond-llewelyn": [
        fig('Radley Hall, Radley College, 22-05-2007.jpg', 'Andrew Gray', SA3,
            'Radley Hall, finished in 1727 and the main building of Radley College since 1847, the school where Desmond Llewelyn first acted, photographed 2007',
            'Neuadd Radley, a orffennwyd yn 1727 ac sy’n brif adeilad Coleg Radley ers 1847, yr ysgol lle dechreuodd Desmond Llewelyn actio, tynnwyd 2007', 3648, 2736),
        fig('SCHLOSS COLDITZ1.jpg', 'SKOMP46866', BY3,
            'Colditz Castle above the river Mulde in Saxony, where Desmond Llewelyn was held as a prisoner of war until 1945, photographed 2011',
            'Castell Colditz uwchben afon Mulde yn Sacsoni, lle bu Desmond Llewelyn yn garcharor rhyfel hyd 1945, tynnwyd 2011', 4288, 2848),
        fig('Aston Martin DB5 (Goldfinger) front gadgets National Motor Museum, Beaulieu.jpg', 'Morio', SA3,
            'A James Bond Aston Martin DB5 with the gadgets of Goldfinger (1964), the car Q showed Bond in the workshop, at the National Motor Museum, Beaulieu, photographed 2013',
            'Aston Martin DB5 James Bond â theclynnau Goldfinger (1964), y car a ddangosodd Q i Bond yn y gweithdy, yn yr Amgueddfa Foduron Genedlaethol, Beaulieu, tynnwyd 2013', 2560, 1707),
    ],
    "john-dee": [
        fig('Pilleth church (geograph 6621118).jpg', 'Philip Halling', SA2,
            'St Mary’s church at Pilleth in Radnorshire, near Nant-y-groes, the home of John Dee’s grandfather Bedo Ddu, photographed 2020',
            'Eglwys y Santes Fair, Pilale, yn Sir Faesyfed, ger Nant-y-groes, cartref Bedo Ddu, taid John Dee, tynnwyd 2020', 1024, 768),
        fig('Great Gate, Trinity College, Cambridge - geograph.org.uk - 5834963.jpg', 'Christopher Hilton', SA2,
            'The Great Gate of Trinity College, Cambridge, the college founded in 1546, where John Dee was one of the first fellows, photographed 2017',
            'Porth Mawr Coleg y Drindod, Caergrawnt, y coleg a sefydlwyd yn 1546, lle bu John Dee yn un o’r cymrodyr cyntaf, tynnwyd 2017', 1064, 1600),
        fig('Elizabeth I in coronation robes.jpg', 'Unknown artist, after a lost original of about 1559', PD,
            'Elizabeth I in her coronation robes, a copy of about 1600 of a lost portrait of 1559; John Dee chose the date of her coronation (National Portrait Gallery, London)',
            'Elisabeth I yn ei gwisg coroni, copi o tua 1600 o bortread coll o 1559; John Dee a ddewisodd ddyddiad ei choroni (Oriel Bortreadau Genedlaethol, Llundain)', 2863, 3845),
    ],
}

AT = {  # (person id, Commons file) -> a phrase from the English text the picture belongs beside (see place())
    ('desmond-llewelyn', 'Radley Hall, Radley College, 22-05-2007.jpg'):
        'At Radley College he worked behind the scenes',
    ('desmond-llewelyn', 'SCHLOSS COLDITZ1.jpg'):
        'he was sent to Colditz Castle',
    ('desmond-llewelyn', 'Aston Martin DB5 (Goldfinger) front gadgets National Motor Museum, Beaulieu.jpg'):
        'showed him the Aston Martin DB5',
    ('john-dee', 'Pilleth church (geograph 6621118).jpg'):
        'Bedo Ddu of Nant-y-groes near Pilleth',
    ('john-dee', 'Great Gate, Trinity College, Cambridge - geograph.org.uk - 5834963.jpg'):
        'one of the first fellows of the new Trinity College',
    ('john-dee', 'Elizabeth I in coronation robes.jpg'):
        'suggested the date of her coronation',
}


def place(long):
    _place(long, PICS, "src/person_pics_fb19.py", "fb19", AT)
