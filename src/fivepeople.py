"""Four new people (Ifan, 23 November 2026: "yes have a page on him", and yes to the other three), with William Morgan's
page made fuller at the same time: Lord Davies of Llandinam, Gwilym Davies, Thomas Jones of the Khasi Hills and the
historian Geraint H. Jenkins. The person entries (people2.py adds PEOPLE) and the pictures on their pages (FIGS: Commons
file, maker, licence, licence link, caption EN, caption CY, width, height; TOP: the picture at the top of each page).
The fuller pages are in src/person_long_five.py. Pictures found on Wikimedia Commons by the PC, 23 November 2026.
Geraint H. Jenkins's books are named on his own page only (Ifan, 20 November 2026), never in the Library.
"""
from people2a import P as _P

PEOPLE = [
    _P("lord-davies-llandinam", "modern", "1880–1944", "Lord Davies of Llandinam", "Yr Arglwydd Davies o Landinam", "Founder of the Temple of Peace", "Sylfaenydd y Deml Heddwch", "", "politics",
       "David Davies of Llandinam, grandson of the Top Sawyer, MP for Montgomeryshire, who fought tuberculosis, founded the first chair of International Politics and gave Wales the Temple of Peace and Health in Cardiff (1938).",
       "David Davies o Landinam, ŵyr y Top Sawyer, AS Maldwyn, a ymladdodd y ddarfodedigaeth, a sefydlodd y gadair gyntaf mewn Gwleidyddiaeth Ryngwladol ac a roddodd i Gymru’r Deml Heddwch ac Iechyd yng Nghaerdydd (1938).",
       ["David Davies was born at Llandinam in 1880, grandson of the industrialist David Davies, and sat for Montgomeryshire from 1906 to 1929. With his sisters he founded the King Edward VII Welsh National Memorial Association against tuberculosis in 1911, and he commanded the 14th Royal Welch Fusiliers in France.",
        "After the war he gave his life to peace: the Wilson chair of International Politics at Aberystwyth (1919), the Welsh League of Nations Union, the New Commonwealth (1932) and the Temple of Peace and Health in Cathays Park, opened in 1938. He died in 1944."],
       ["Ganed David Davies yn Llandinam yn 1880, ŵyr y diwydiannwr David Davies, a bu’n aelod dros Sir Drefaldwyn o 1906 hyd 1929. Gyda’i chwiorydd sefydlodd Gymdeithas Goffa Genedlaethol y Brenin Edward VII yn erbyn y ddarfodedigaeth yn 1911, a chadlywyddodd 14eg Bataliwn y Ffiwsilwyr Cymreig yn Ffrainc.",
        "Wedi’r rhyfel rhoddodd ei fywyd i heddwch: cadair Wilson mewn Gwleidyddiaeth Ryngwladol yn Aberystwyth (1919), Undeb Cynghrair y Cenhedloedd Cymru, y New Commonwealth (1932) a’r Deml Heddwch ac Iechyd ym Mharc Cathays, a agorwyd yn 1938. Bu farw yn 1944."]),
    _P("gwilym-davies", "modern", "1879–1955", "Gwilym Davies", "Gwilym Davies", "Founder of the Peace Message", "Sylfaenydd y Neges Heddwch", "", "politics",
       "Baptist minister from Bedlinog who sent the first Message of Peace and Goodwill from the children of Wales in 1922, led the Welsh League of Nations Union and made the first broadcast in Welsh in 1923.",
       "Gweinidog gyda’r Bedyddwyr o Fedlinog a anfonodd y Neges Heddwch ac Ewyllys Da gyntaf oddi wrth blant Cymru yn 1922, a arweiniodd Undeb Cynghrair y Cenhedloedd Cymru ac a wnaeth y darllediad cyntaf yn Gymraeg yn 1923.",
       ["Gwilym Davies was born at Bedlinog in 1879, a Baptist minister’s son, and was himself a minister at Broadhaven, Carmarthen, Abergavenny and Llandrindod Wells before he gave up his pulpit in 1922 for the cause of peace.",
        "He sent out the first Message of Peace and Goodwill from the children of Wales in 1922, directed the Welsh League of Nations Union until 1945, made the first broadcast in Welsh on St David’s Day 1923, and helped shape UNESCO. He died in 1955."],
       ["Ganed Gwilym Davies ym Medlinog yn 1879, yn fab i weinidog gyda’r Bedyddwyr, a bu ef ei hun yn weinidog yn Broadhaven, Caerfyrddin, y Fenni a Llandrindod cyn rhoi’r gorau i’w bulpud yn 1922 dros achos heddwch.",
        "Anfonodd y Neges Heddwch ac Ewyllys Da gyntaf oddi wrth blant Cymru yn 1922, cyfarwyddodd Undeb Cynghrair y Cenhedloedd Cymru hyd 1945, gwnaeth y darllediad cyntaf yn Gymraeg ar Ŵyl Dewi 1923, a helpodd i lunio UNESCO. Bu farw yn 1955."]),
    _P("thomas-jones-khasi", "industrial", "1810–1849", "Thomas Jones of the Khasi Hills", "Thomas Jones, Bryniau Khasia", "Father of the Khasi alphabet", "Tad yr wyddor Khasi", "", "faith",
       "Miller from Montgomeryshire and the first Welsh Calvinistic Methodist missionary, who reached Sohra in 1841 and gave the Khasi people of India their written alphabet. Meghalaya keeps Thomas Jones Day every 22 June.",
       "Melinydd o Sir Drefaldwyn a chenhadwr cyntaf y Methodistiaid Calfinaidd Cymreig, a gyrhaeddodd Sohra yn 1841 ac a roddodd i bobl Khasi yn India eu gwyddor ysgrifenedig. Mae Meghalaya yn cadw Dydd Thomas Jones bob 22 Mehefin.",
       ["Thomas Jones was born at Llangynyw in Montgomeryshire in 1810 and worked as a wheelwright and a miller at Berriew before he trained at Bala. Rather than lose him, the Welsh Calvinistic Methodists founded their own foreign mission in 1840 and sent him to the Khasi Hills of north-east India.",
        "He reached Sohra on 22 June 1841, learned Khasi and wrote it down for the first time in the Roman letters, the alphabet the Khasi people still use. He died at Calcutta in 1849, and the Khasi people honour him as the father of their alphabet."],
       ["Ganed Thomas Jones yn Llangynyw, Sir Drefaldwyn, yn 1810 a bu’n saer troliau ac yn felinydd yn Aberriw cyn hyfforddi yn y Bala. Yn hytrach na’i golli, sefydlodd y Methodistiaid Calfinaidd Cymreig eu cenhadaeth dramor eu hunain yn 1840 a’i anfon i Fryniau Khasia yng ngogledd-ddwyrain India.",
        "Cyrhaeddodd Sohra ar 22 Mehefin 1841, dysgodd yr iaith Khasi a’i hysgrifennu am y tro cyntaf yn y llythrennau Rhufeinig, yr wyddor y mae pobl Khasi yn ei defnyddio o hyd. Bu farw yn Calcutta yn 1849, ac mae pobl Khasi yn ei anrhydeddu’n dad eu gwyddor."]),
    _P("geraint-h-jenkins", "today", "1946–2025", "Geraint H. Jenkins", "Geraint H. Jenkins", "Historian of early modern Wales", "Hanesydd Cymru’r cyfnod modern cynnar", "", "learning",
       "Aberystwyth historian of early modern Wales, author of The Foundations of Modern Wales (1987), founder-editor of Cof Cenedl and leader of the great studies of the Welsh language and of Iolo Morganwg.",
       "Hanesydd Cymru’r cyfnod modern cynnar o Aberystwyth, awdur The Foundations of Modern Wales (1987), sylfaenydd a golygydd Cof Cenedl ac arweinydd yr astudiaethau mawr o’r Gymraeg ac o Iolo Morganwg.",
       ["Geraint H. Jenkins taught Welsh history at Aberystwyth from 1968 to 1993 and led the University of Wales Centre there from 1993 to 2008. He wrote the history of the Welsh people between the Tudors and the Industrial Revolution, in Welsh and in English.",
        "He began Cof Cenedl in 1986, led the social history of the Welsh language and the study of Iolo Morganwg, and wrote with equal love about Swansea City. He was a Fellow of the British Academy and died in January 2025."],
       ["Bu Geraint H. Jenkins yn dysgu hanes Cymru yn Aberystwyth o 1968 hyd 1993 ac arweiniodd Ganolfan Prifysgol Cymru yno o 1993 hyd 2008. Ysgrifennodd hanes pobl Cymru rhwng y Tuduriaid a’r Chwyldro Diwydiannol, yn Gymraeg ac yn Saesneg.",
        "Dechreuodd Cof Cenedl yn 1986, arweiniodd hanes cymdeithasol y Gymraeg a’r astudiaeth o Iolo Morganwg, ac ysgrifennodd gyda’r un cariad am Ddinas Abertawe. Roedd yn Gymrawd yr Academi Brydeinig a bu farw ym mis Ionawr 2025."]),
]

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "temple": _f("Temple of Peace and Health, Cardiff.JPG", "Ham", _SA3,
                 "The Temple of Peace and Health in Cathays Park, Cardiff, Lord Davies’s gift to Wales, opened in November 1938",
                 "Y Deml Heddwch ac Iechyd ym Mharc Cathays, Caerdydd, rhodd yr Arglwydd Davies i Gymru, a agorwyd fis Tachwedd 1938", 4288, 3216),
    "hall": _f("Interior of the Cardiff Temple of Peace.jpg", "BristolIcarus", _SA4,
               "Inside the Temple of Peace, Cardiff, home of the Welsh League of Nations Union from 1938",
               "Y tu mewn i’r Deml Heddwch, Caerdydd, cartref Undeb Cynghrair y Cenhedloedd Cymru o 1938", 4608, 3072),
    "gregynog": _f("Gregynog Hall, Tregynon, near Newtown, Powys, Wales, UK.jpg", "Broneirion", _SA3,
                   "Gregynog Hall near Tregynon, home of Gwendoline and Margaret Davies, where the conferences on international education met every year from 1922",
                   "Neuadd Gregynog ger Tregynon, cartref Gwendoline a Margaret Davies, lle cyfarfu’r cynadleddau ar addysg ryngwladol bob blwyddyn o 1922", 2464, 1476),
    "cwmfelin": _f("Bedlinog Inn, Cwmfelin, Bedlinog - geograph.org.uk - 6071105.jpg", "Jaggery", _SA2,
                   "Cwmfelin, the old hill-farming heart of Bedlinog, where Gwilym Davies was born in 1879",
                   "Cwmfelin, hen galon ffermio Bedlinog, lle ganed Gwilym Davies yn 1879", 1024, 793),
    "lavernock": _f("Lavernock Point, Vale of Glamorgan, Wales.jpg", "Nadezna1971", _SA4,
                    "Lavernock Point near Penarth, where the first wireless messages crossed the water and where Gwilym Davies’s ashes were scattered in 1955",
                    "Trwyn Larnog ger Penarth, lle croesodd y negeseuon radio cyntaf y dŵr ac y gwasgarwyd llwch Gwilym Davies yn 1955", 3840, 2592),
    "sohra": _f("Traditional Khasi Monument to Honour Ancestors in Cherrapunji, India.jpg", "Sujan Bandyopadhyay", _SA4,
                "Standing stones raised to honour the ancestors at Sohra (Cherrapunji) in the Khasi Hills, where Thomas Jones arrived on 22 June 1841",
                "Meini hirion a godwyd i anrhydeddu’r hynafiaid yn Sohra (Cherrapunji) ym Mryniau Khasi, lle cyrhaeddodd Thomas Jones ar 22 Mehefin 1841", 6000, 4000),
    "shadsuk": _f("Shad Suk Mynsiem festival.jpg", "Polestar Rani", _SA4,
                  "Khasi dancers at Shad Suk Mynsiem, the spring festival of thanksgiving of the Khasi people",
                  "Dawnswyr Khasi yn Shad Suk Mynsiem, gŵyl ddiolchgarwch y gwanwyn pobl Khasi", 4160, 3120),
    "oldcollege": _f("Aberystwyth University Old College 02.jpg", "Jopparn", _SA4,
                     "The Old College, Aberystwyth, first home of the university where Geraint H. Jenkins taught Welsh history from 1968",
                     "Yr Hen Goleg, Aberystwyth, cartref cyntaf y brifysgol lle bu Geraint H. Jenkins yn dysgu hanes Cymru o 1968", 6000, 4000),
    "nlw": _f("Aberystwyth, National Library of Wales - geograph.org.uk - 3332885.jpg", "Christopher Hilton", _SA2,
              "The National Library of Wales above Aberystwyth, which keeps the manuscripts of Iolo Morganwg; the Centre that Jenkins led stands beside it",
              "Llyfrgell Genedlaethol Cymru uwchben Aberystwyth, sy’n cadw llawysgrifau Iolo Morganwg; saif y Ganolfan a arweiniai Jenkins wrth ei hochr", 1600, 1200),
}
TOP = {
    "lord-davies-llandinam": "Temple of Peace and Health, Cardiff.JPG",
    "gwilym-davies": "Interior of the Cardiff Temple of Peace.jpg",
    "thomas-jones-khasi": "Traditional Khasi Monument to Honour Ancestors in Cherrapunji, India.jpg",
    "geraint-h-jenkins": "Aberystwyth University Old College 02.jpg",
}
