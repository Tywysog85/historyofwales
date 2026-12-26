# -*- coding: utf-8 -*-
"""In Brief boxes for four town pages rewoven to ten minutes on 24 December 2026 (batch t1224l): Burry Port,
Morriston, Blaenau Ffestiniog and Brymbo. Every fact is from the page's own woven text (src/woven_t1224l.py).
Note: inbrief_d22m.py already holds boxes for Burry Port and Brymbo and sorts first, so its boxes win there."""

BRIEF = {'town-morriston.html': {'en': 'Morriston, Treforys, Morris’s town, is the copper town on the Tawe above Swansea, '
                               'named after Sir John Morris, who built it for the workers of his family’s copper '
                               'works and collieries. William Edwards drew its plan about 1768, and its grid of '
                               'streets was laid out in the 1780s. Its Tabernacl of 1870–72 is called the Cathedral '
                               'of Welsh Nonconformity, Daniel James, Gwyrosydd, who wrote ‘Calon Lân’, worked in '
                               'its ironworks, and the Morriston Orpheus Choir was founded here in 1935.',
                         'cy': 'Treforys, tref Morris, yw’r dref gopr ar Dawe uwchben Abertawe, a enwyd ar ôl Syr '
                               'John Morris, a’i cododd i weithwyr gweithfeydd copr a glofeydd ei deulu. Lluniodd '
                               'William Edwards ei chynllun tua 1768, a gosodwyd grid ei strydoedd allan yn yr '
                               '1780au. Gelwir ei Thabernacl o 1870–72 yn Gadeirlan Anghydffurfiaeth Gymreig, '
                               'gweithiodd Daniel James, Gwyrosydd, awdur ‘Calon Lân’, yn ei gwaith haearn, a '
                               'sefydlwyd Côr Orffews Treforys yma yn 1935.',
                         'about': {'jobTitle': None,
                                   'events': [('William Edwards draws the plan of Morriston', '1768', 'Morriston'),
                                              ('Tabernacl chapel built', '1872', 'Morriston'),
                                              ('Morriston Orpheus Choir founded', '1935-04', 'Morriston')],
                                   'alternateName': ['Treforys'],
                                   'homeLocation': None}},
 'town-blaenau-ffestiniog.html': {'en': 'Blaenau Ffestiniog, the uplands of Ffestiniog, is the town that slate '
                                        'built, high among the mountains of Meirionnydd. Its quarries sent slate '
                                        'down to Porthmadog on the Ffestiniog Railway, authorised in 1832, and by '
                                        '1901 it was the largest town in Merioneth, with more than forty chapels. In '
                                        'the Second World War the National Gallery’s paintings were kept safe in the '
                                        'Manod slate mine, and in 2021 nearly three in four people in Bro Ffestiniog '
                                        'spoke Cymraeg.',
                                  'cy': 'Blaenau Ffestiniog, blaenau plwyf Ffestiniog, yw’r dref a gododd y llechi, '
                                        'yn uchel ymhlith mynyddoedd Meirionnydd. Anfonai ei chwareli lechi i lawr i '
                                        'Borthmadog ar Reilffordd Ffestiniog, a awdurdodwyd yn 1832, ac erbyn 1901 '
                                        'hi oedd tref fwyaf Meirionnydd, gyda dros ddeugain o gapeli. Yn yr Ail '
                                        'Ryfel Byd cadwyd lluniau’r Oriel Genedlaethol yn ddiogel yng nghloddfa '
                                        'lechi Manod, ac yn 2021 roedd bron i dri o bob pedwar ym Mro Ffestiniog yn '
                                        'siarad Cymraeg.',
                                  'about': {'jobTitle': None,
                                            'events': [('Ffestiniog Railway authorised',
                                                        '1832-05-23',
                                                        'Blaenau Ffestiniog'),
                                                       ('National Eisteddfod at Blaenau Ffestiniog',
                                                        '1898',
                                                        'Blaenau Ffestiniog'),
                                                       ('National Gallery paintings kept at Manod', '1941', 'Manod')],
                                            'alternateName': None,
                                            'homeLocation': None}}}
