"""Pictures through the story of Elizabeth Phillips Hughes (ten-minute job, 19 Dec 2026). Same shape and placing as
src/person_pics_sport.py: Cheltenham Ladies' College, Newnham College and the Hughes Hall building of 1895, each beside
the paragraph about it. Files listed in tools/photos_wanted.txt for tools/fetch_photos.py.
"""
from person_pics_sport import fig, place as _place, SA2, SA3  # noqa: F401

PICS = {
    "elizabeth-phillips-hughes": [
        fig("Cheltenham Ladies' College, Bayshill Road, Cheltenham - geograph.org.uk - 6919612.jpg", 'Chris Allen', SA2,
            'Cheltenham Ladies’ College on Bayshill Road, Cheltenham, where Elizabeth Phillips Hughes studied and from 1877 taught under Dorothea Beale, photographed 2021',
            'Coleg y Merched, Cheltenham, ar Bayshill Road, lle bu Elizabeth Phillips Hughes yn astudio ac o 1877 yn dysgu dan Dorothea Beale, tynnwyd 2021', 640, 480),
        fig('Newnham College - geograph.org.uk - 4055311.jpg', 'N Chadwick', SA2,
            'The Principal’s Lodge on Newnham Walk, Newnham College, Cambridge, where Elizabeth Phillips Hughes went up in 1881, photographed 2014',
            'Llety’r Brifathrawes ar Newnham Walk, Coleg Newnham, Caergrawnt, lle aeth Elizabeth Phillips Hughes yn 1881, tynnwyd 2014', 640, 430),
        fig('Margaret Wileman Building, Hughes Hall.jpg', 'Hughesstudent at English Wikipedia', SA3,
            'The Margaret Wileman Building of Hughes Hall on Wollaston Road, Cambridge, the college building opened in 1895 beside Fenner’s cricket ground',
            'Adeilad Margaret Wileman, Neuadd Hughes, yn Wollaston Road, Caergrawnt, adeilad y coleg a agorwyd yn 1895 ger maes criced Fenner’s', 3072, 2304),
    ],
}

AT = {  # (person id, Commons file) -> a phrase from the English text the picture belongs beside (see place())
    ('elizabeth-phillips-hughes', "Cheltenham Ladies' College, Bayshill Road, Cheltenham - geograph.org.uk - 6919612.jpg"):
        'she joined its staff as an assistant mistress',
    ('elizabeth-phillips-hughes', 'Newnham College - geograph.org.uk - 4055311.jpg'):
        'In 1881 she went up to Newnham College',
    ('elizabeth-phillips-hughes', 'Margaret Wileman Building, Hughes Hall.jpg'):
        'Today it is called the Margaret Wileman Building',
}


def place(long):
    _place(long, PICS, "src/person_pics_eph.py", "pic", AT)
