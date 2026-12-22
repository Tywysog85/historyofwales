"""Pictures in the text for Richey Edwards, a page shared on Facebook on his birthday (22 Dec 2026).
Same shape and placing as src/person_pics_sport.py (each picture beside the paragraph about its subject).
"""
from person_pics_sport import fig, place as _place, C, PD, SA2, SA3  # noqa: F401

PICS = {
    "richey-edwards": [
        fig('Blackwood from the air.jpg', 'cwpritchard', SA2,
            'Blackwood in the Sirhowy valley from the air, the mining town where Richey Edwards was born and grew up',
            'Y Coed-duon yng nghwm Sirhywi o’r awyr, y dref lofaol lle ganed ac y magwyd Richey Edwards', 640, 480),
        fig('Building_in_Swansea_University_-_geograph.org.uk_-_893505.jpg', 'Nigel Davies', SA2,
            'Singleton Abbey, the first home of the university college at Swansea, where Richey Edwards studied political science',
            'Abaty Singleton, cartref cyntaf y coleg prifysgol yn Abertawe, lle bu Richey Edwards yn astudio gwyddor gwleidyddiaeth', 640, 480),
        fig('Manic_Street_Preachers_-_Cardiff_June_2010.jpg', 'Andrew King', SA2,
            'The Manic Street Preachers playing in Cardiff in June 2010, the year after Journal for Plague Lovers set Richey’s last lyrics to music',
            'Y Manic Street Preachers yn chwarae yng Nghaerdydd ym mis Mehefin 2010, y flwyddyn wedi i Journal for Plague Lovers roi geiriau olaf Richey ar gân', 1280, 881),
    ],
}

AT = {  # (person id, Commons file) -> a phrase from the English text the picture belongs beside (see place())
    ('richey-edwards', 'Blackwood from the air.jpg'):
        'Blackwood was a mining town in the Sirhowy valley',
    ('richey-edwards', 'Building_in_Swansea_University_-_geograph.org.uk_-_893505.jpg'):
        'Richey was at Swansea with his books',
    ('richey-edwards', 'Manic_Street_Preachers_-_Cardiff_June_2010.jpg'):
        'The album came out on 18 May 2009',
}


def place(long):
    _place(long, PICS, "src/person_pics_fb22.py", "fb22", AT)
