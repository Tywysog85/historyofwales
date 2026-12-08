# Welsh people who changed the world: a long read (story-changed-the-world.html, /en/long-reads/changed-the-world,
# /cy/erthyglau/cymry-a-newidiodd-y-byd: CY_NAMES in src/routes.py). Part of the "Wales and the world" plan.
# Written 19 November 2026 (Ifan said yes to the coordinator's offer). Every claim sits beside a source the site
# already has in src/cites.py (the Dictionary of Welsh Biography first; no Wikipedia), so no new CITES here.
# Checked against the sources while writing:
#  - David Edward Hughes: the DWB gives his birth as 1829 in London, "some hold" at Corwen; both are given.
#  - Price: the DWB names Franklin, Jefferson and Washington among his friends (not Adams). "Almost certainly
#    influenced the Constitution" is the DWB's own wording.
#  - The Thomas splint: the RCS figure (deaths from compound fracture from 80% to 20%) is used, not the BBC's 8%.
#  - Bevan: the 1946 Act gave free care to every member of the National Insurance scheme (the DWB's words).
#  - Sir Martin Evans (born at Stroud) is left out: he worked in Wales but was not born there.
# The words are in src/worldchangers_en.py and src/worldchangers_cy.py.

from worldchangers_en import P as _EN
from worldchangers_cy import P as _CY
from refs import B as _B, W as _W, P as _P

_C = "https://creativecommons.org/"
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_BY4 = ("CC BY 4.0", _C + "licenses/by/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# Pictures: Commons copies the site already keeps (src/photo_files.json), credits from src/commons_credits.json.
FIGS = {
    "pi": _f("William_Jones_by_William_Hogarth.jpg", "William Hogarth", _PD,
             "William Jones of Anglesey, the first to use π for the ratio of a circle’s circumference to its diameter, painted by William Hogarth",
             "William Jones o Fôn, y cyntaf i ddefnyddio π am gymhareb cylchedd cylch i’w ddiamedr, wedi’i baentio gan William Hogarth", 790, 1000),
    "wjo": _f("Sir_William_Jones_(1746–1794).jpg", "Joshua Reynolds", _PD,
              "Sir William Jones, founder of the Asiatic Society, who showed that the languages of Europe and India are one family",
              "Syr William Jones, sylfaenydd y Gymdeithas Asiatig, a ddangosodd fod ieithoedd Ewrop ac India yn un teulu", 858, 1000),
    "price": _f("Richard_Price_West.jpg", "Benjamin West; National Library of Wales", _PD,
                "Richard Price of Llangeinor, the Apostle of Freedom, painted by Benjamin West",
                "Richard Price o Langeinwyr, Apostol Rhyddid, wedi’i baentio gan Benjamin West", 721, 944),
    "charles": _f("Thomas_Charles,_Bala.jpg", "William Roos; National Library of Wales", _PD,
                  "Thomas Charles of Bala, whose plea for Welsh Bibles gave birth to the British and Foreign Bible Society",
                  "Thomas Charles o’r Bala, y rhoddodd ei ble am Feiblau Cymraeg fod i’r Feibl Gymdeithas Frutanaidd a Thramor", 832, 1000),
    "owen": _f("Robert_Owen_by_William_Henry_Brooke.jpg", "William Henry Brooke", _PD,
               "Robert Owen of Newtown, the father of co-operation and founder of nursery schools",
               "Robert Owen o’r Drenewydd, tad cydweithrediad a sylfaenydd ysgolion meithrin", 791, 1000),
    "grove": _f("William_Robert_Grove_2.jpg", "Lock & Whitfield", _PD,
                "Sir William Grove of Swansea, who made the first fuel cell in 1839 and his gas battery in 1842",
                "Syr William Grove o Abertawe, a wnaeth y gell danwydd gyntaf yn 1839 a’i fatri nwy yn 1842", 579, 756),
    "wallace": _f("Alfred-Russel-Wallace-c1895.jpg", "London Stereoscopic and Photographic Company", _PD,
                  "Alfred Russel Wallace of Usk, who developed the theory of natural selection independently of Charles Darwin",
                  "Alfred Russel Wallace o Frynbuga, a ddatblygodd ddamcaniaeth detholiad naturiol yn annibynnol ar Charles Darwin", 683, 1000),
    "hot": _f("Portrait_of_Hugh_Owen_Thomas_(4671476).jpg", "Henry Keet; National Library of Wales", _PD,
              "Hugh Owen Thomas of Bodedern, the father of modern orthopaedics",
              "Hugh Owen Thomas o Fodedern, tad orthopedeg fodern", 935, 1000),
    "bevan": _f("Aneurin_Bevan_(1943).jpg", "Howard Coster", _PD,
                "Aneurin Bevan of Tredegar in 1943, five years before the National Health Service began",
                "Aneurin Bevan o Dredegar yn 1943, bum mlynedd cyn i’r Gwasanaeth Iechyd Gwladol ddechrau", 580, 800),
    "bowen": _f("Edward_George_Bowen_at_Parkes_Observatory,_c._1961.jpg", "CSIRO Radio Astronomy Image Archive", _BY4,
                "Edward ‘Taffy’ Bowen of Swansea at the Parkes radio telescope in Australia, about 1961",
                "Edward ‘Taffy’ Bowen o Abertawe wrth y telesgop radio yn Parkes, Awstralia, tua 1961", 615, 616),
}
TOP = "Equals sign in Robert Recorde, The Whetstone of Witte, London 1557, p.238.png"
TOP_CREDIT = ("Robert Recorde", "Public domain", _PD[1],
              "The first equals sign, in Robert Recorde’s The Whetstone of Witte, London, 1557",
              "Yr arwydd hafal cyntaf, yn The Whetstone of Witte gan Robert Recorde, Llundain, 1557")

STORY = dict(id="changed-the-world", era="industrial", art="book", mins=13, figs=FIGS,
  people=["robert-recorde", "william-jones", "william-jones-orientalist", "richard-price", "thomas-charles", "mary-jones",
          "robert-owen", "william-grove", "alfred-russel-wallace", "david-edward-hughes", "william-preece",
          "hugh-owen-thomas", "robert-jones-surgeon", "frances-hoggan", "aneurin-bevan", "edward-bowen",
          "donald-davies", "brian-josephson"],
  places=[],
  events=["The equals sign", "Richard Price and liberty", "Mary Jones’s walk", "Robert Owen at New Lanark", "The fuel cell",
          "Natural selection", "The microphone", "Radio across the sea", "The NHS"],
  links=[("person-robert-recorde.html", "Robert Recorde", "Robert Recorde"),
         ("person-william-jones.html", "William Jones, who first used π", "William Jones, a ddefnyddiodd π gyntaf"),
         ("person-william-jones-orientalist.html", "Sir William Jones", "Syr William Jones"),
         ("person-richard-price.html", "Richard Price", "Richard Price"),
         ("person-thomas-charles.html", "Thomas Charles", "Thomas Charles"),
         ("person-mary-jones.html", "Mary Jones", "Mary Jones"),
         ("person-robert-owen.html", "Robert Owen", "Robert Owen"),
         ("person-william-grove.html", "Sir William Grove", "Syr William Grove"),
         ("person-alfred-russel-wallace.html", "Alfred Russel Wallace", "Alfred Russel Wallace"),
         ("person-david-edward-hughes.html", "David Edward Hughes", "David Edward Hughes"),
         ("person-william-preece.html", "Sir William Preece", "Syr William Preece"),
         ("person-hugh-owen-thomas.html", "Hugh Owen Thomas", "Hugh Owen Thomas"),
         ("person-robert-jones-surgeon.html", "Sir Robert Jones", "Syr Robert Jones"),
         ("person-frances-hoggan.html", "Frances Hoggan", "Frances Hoggan"),
         ("person-henry-richard.html", "Henry Richard", "Henry Richard"),
         ("person-aneurin-bevan.html", "Aneurin Bevan", "Aneurin Bevan"),
         ("person-edward-bowen.html", "Edward ‘Taffy’ Bowen", "Edward ‘Taffy’ Bowen"),
         ("person-donald-davies.html", "Donald Davies", "Donald Davies"),
         ("person-brian-josephson.html", "Brian Josephson", "Brian Josephson"),
         ("topic-science.html", "Science and invention", "Gwyddoniaeth a dyfeisio"),
         ("story-firsts.html", "Wales did it first", "Cymru oedd y cyntaf"),
         ("story-voice-for-peace.html", "The voice of Wales for peace", "Llais Cymru dros heddwch"),
         ("story-world.html", "Wales and the wider world", "Cymru a’r byd mawr")],
  en="Welsh people who changed the world",
  cy="Cymry a newidiodd y byd",
  sumEn="The equals sign, π, the family of languages, the first fuel cell, natural selection, the NHS and the packets that carry the internet: the people of Wales who gave the whole world something it cannot now do without.",
  sumCy="Yr arwydd hafal, π, teulu’r ieithoedd, y gell danwydd gyntaf, detholiad naturiol, y Gwasanaeth Iechyd a’r pecynnau sy’n cario’r rhyngrwyd: pobl Cymru a roddodd i’r byd i gyd rywbeth na all wneud hebddo bellach.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
REFS = {
 "changed-the-world": dict(dwb=["robert-recorde", "richard-price", "robert-owen", "aneurin-bevan"], items=[
   (_B, "Gareth Roberts and Fenny Smith (eds)", "Robert Recorde: The Life and Times of a Tudor Mathematician", "University of Wales Press, 2012",
    "The man from Tenby who gave the world the equals sign.",
    "Y gŵr o Ddinbych-y-pysgod a roddodd yr arwydd hafal i’r byd."),
   (_P, "Sir William Jones", "The Works of Sir William Jones, volume 1", "London (Internet Archive)",
    "With the Third Anniversary Discourse of 1786, where he showed that Sanskrit, Greek and Latin spring from one source.",
    "Gyda’r Drydedd Ddarlith Flynyddol yn 1786, lle dangosodd fod Sansgrit, Groeg a Lladin yn tarddu o un ffynhonnell.",
    "https://archive.org/details/worksofsirwillia01jone"),
   (_P, "Robert Owen", "The Life of Robert Owen, written by himself", "London, 1857 (Internet Archive)",
    "Owen’s own story, from the saddler’s shop in Newtown to New Lanark.",
    "Stori Owen ei hun, o siop y cyfrwywr yn y Drenewydd i New Lanark.",
    "https://archive.org/details/lifeofrobertowen00owenuoft"),
   (_W, "MacTutor History of Mathematics, University of St Andrews", "William Jones (1675–1749)", "mathshistory.st-andrews.ac.uk",
    "The life of the Anglesey mathematician who first used π.",
    "Hanes bywyd mathemategydd Môn a ddefnyddiodd π gyntaf.",
    "https://mathshistory.st-andrews.ac.uk/Biographies/Jones/"),
   (_W, "Internet Hall of Fame", "Donald Davies, 2012 inductee", "internethalloffame.org",
    "Why the man from Treorchy is counted among the makers of the internet.",
    "Pam y mae’r gŵr o Dreorci yn cael ei gyfrif ymhlith gwneuthurwyr y rhyngrwyd.",
    "https://www.internethalloffame.org/inductee/donald-davies/"),
   (_W, "Natural History Museum, London", "Who was Alfred Russel Wallace?", "nhm.ac.uk",
    "The journeys and the discovery of the naturalist from Usk.",
    "Teithiau a darganfyddiad y naturiaethwr o Frynbuga.",
    "https://www.nhm.ac.uk/discover/who-was-alfred-russel-wallace.html"),
 ]),
}
