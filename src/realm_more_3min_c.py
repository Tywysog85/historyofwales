"""A five-minute read for the kingdom of Gododdin (Ifan, 20 November 2026: Google sends readers to this page). Added
after realm_more_3min.py by src/realm_rich.py. Cite prefix: r5-."""
CITES = {}
ADD = {}

_SKENE = "https://historyofwales.cymru/en/library/four-ancient-books-3"
_SKENE_CY = "https://historyofwales.cymru/cy/llyfrgell/four-ancient-books-3"
_SKENE_BY = ("W. F. Skene, The Four Ancient Books of Wales (Edinburgh, 1868), in this site’s library",
             "W. F. Skene, The Four Ancient Books of Wales (Caeredin, 1868), yn llyfrgell y wefan hon")

CITES["r5-skene-catraeth"] = dict(short=("Y Gododdin, 1868", "Y Gododdin, 1868"),
    t="The Book of Aneirin: Y Gododin, Welsh text and translation",
    by=_SKENE_BY,
    note=("‘The men went to Catraeth, loquacious was their host; / Fresh mead was their feast’; ‘Three hundred were contending with weapons’; the Welsh lines ‘O osgord vynydawc … O drychant namen vn gwr ny dyuu’, of the retinue of Mynyddog, of three hundred but one man did not return.",
          "‘Gwyr a aeth gatraeth oed fraeth eu llu. Glasved eu hancwyn’; ‘O osgord vynydawc … O drychant namen vn gwr ny dyuu’, o osgordd Mynyddog, o dri chant ond un gŵr ni ddaeth yn ôl."),
    url=_SKENE, url_cy=_SKENE_CY)
CITES["r5-skene-arthur"] = dict(short=("Y Gododdin, 1868", "Y Gododdin, 1868"),
    t="The Book of Aneirin: Y Gododin, the stanza of Gwawrddur",
    by=_SKENE_BY,
    note=("Of a warrior who pierced upwards of three hundred of the foe and fed his horses on barley in winter: ‘Black ravens croaked on the wall / Of the beautiful Caer. He was an Arthur / In the midst of the exhausting conflict.’",
          "Am ryfelwr a drywanodd dros dri chant o’r gelyn ac a borthai ei feirch ar haidd yn y gaeaf: ‘Gochore brein du ar uur / Caer cein bei ef arthur’."),
    url=_SKENE, url_cy=_SKENE_CY, lang="en")
CITES["r5-skene-dyfnwal"] = dict(short=("Y Gododdin, 1868", "Y Gododdin, 1868"),
    t="The Book of Aneirin: Y Gododin, the stanza of Dyfnwal",
    by=_SKENE_BY,
    note=("The Welsh text keeps the lines ‘Gweleis gwyr dullyawr gan awr adevyn / A phenn dyvynwal a breych brein ae cnoyn’, I saw the men in array who came with the dawn, and the head of Dyfnwal, ravens gnawed it.",
          "Mae’r testun Cymraeg yn cadw’r llinellau ‘Gweleis gwyr dullyawr gan awr adevyn / A phenn dyvynwal a breych brein ae cnoyn’, gwelais y gwŷr mewn rhes a ddaeth gyda’r wawr, a phen Dyfnwal, brain a’i cnoai."),
    url=_SKENE, url_cy=_SKENE_CY)
CITES["r5-hb-cunedda"] = dict(short=("Historia Brittonum", "Historia Brittonum"),
    t="Historia Brittonum, chapters 62–63",
    by=("the Historia Brittonum (c. 829), Latin text in J. A. Giles, Historical Documents concerning the Ancient Britons, in this site’s library", "yr Historia Brittonum (tua 829), testun Lladin yn J. A. Giles, Historical Documents concerning the Ancient Britons, yn llyfrgell y wefan hon"),
    note=("Cunedag, with his eight sons, came from the north, from the country called Manau Guotodin, Manaw Gododdin, a hundred and forty-six years before Maelgwn reigned, and drove the Irish out of those lands with great slaughter, so that they never returned; in the same passage Talhaearn Tad Awen, Neirin, Taliesin, Bluchbard and Cian are named as famed together in British verse.",
          "Daeth Cunedda, gyda’i wyth mab, o’r gogledd, o’r wlad a elwir Manaw Gododdin, gant a phedwar deg a chwech o flynyddoedd cyn i Faelgwn deyrnasu, a gyrrodd y Gwyddyl allan o’r tiroedd hynny â lladdfa fawr, fel na ddaethant yn ôl byth; yn yr un darn enwir Talhaearn Tad Awen, Neirin, Taliesin, Bluchbard a Chian yn enwog gyda’i gilydd ym marddoniaeth y Brythoniaid."),
    url="https://historyofwales.cymru/en/library/giles-documents-nennius-2", url_cy="https://historyofwales.cymru/cy/llyfrgell/giles-documents-nennius-2", lang="en")
CITES["r5-lloyd-cunedda"] = dict(short=("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter IV",
    by=("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive"),
    note=("The coming of Cunedda from Manaw Gododdin, and the tradition that his sons and grandson gave their names to Ceredigion, Meirionnydd, Edeirnion, Dunoding and other districts of Wales.",
          "Dyfodiad Cunedda o Fanaw Gododdin, a’r traddodiad i’w feibion a’i ŵyr roi eu henwau i Geredigion, Meirionnydd, Edeirnion, Dunoding a rhanbarthau eraill yng Nghymru."),
    url="https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt", lang="en")
CITES["r5-nlw-aneirin"] = dict(short=("National Library of Wales", "Llyfrgell Genedlaethol Cymru"),
    t="The Book of Aneirin (Cardiff MS 2.81)",
    by=("National Library of Wales, digital gallery", "Llyfrgell Genedlaethol Cymru, oriel ddigidol"),
    note=("Thirty-eight pages, written about 1250–1300 by two scribes; owned by the poets Dafydd Nanmor and Gwilym Tew; later at Hengwrt; bought by Cardiff Free Library in 1896.",
          "Tri deg wyth tudalen, a ysgrifennwyd tua 1250–1300 gan ddau gopïydd; bu’n eiddo i’r beirdd Dafydd Nanmor a Gwilym Tew; yn ddiweddarach yn yr Hengwrt; prynwyd gan Lyfrgell Rydd Caerdydd yn 1896."),
    url="https://www.library.wales/discover/digital-gallery/manuscripts/the-middle-ages/book-of-aneirin", lang="en")
