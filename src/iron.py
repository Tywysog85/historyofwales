# Iron and tinplate: how Welsh furnaces and rolling mills built the industrial world: the long read on the Welsh iron and
# tinplate trades (story-iron-and-tinplate.html, at /en/long-reads/iron-and-tinplate and /cy/erthyglau/haearn-a-thunplat:
# CY_NAMES in src/routes.py), its pictures, sources and reading list, two new person pages (Richard Crawshay, John
# Hanbury), three new places on the map (Cyfarthfa Castle, the Dowlais ironworks, the Kidwelly tinplate works) and two
# new timeline events (tinplate at Pontypool in the 1720s, the McKinley tariff of 1890). Dic Penderyn, Lady Charlotte
# Guest, William Crawshay II, Blaenavon, Merthyr, Trevithick's locomotive (1804), Dowlais (1759, 1845), Cyfarthfa (1765),
# the Merthyr Rising (1831) and Tinopolis already had their pages and timeline events; they are linked, not repeated.
# Fuller pages: person_long_industrial_k.py, place_long_industrial_f.py, event_long_industrial_g.py.
# Ifan's draft (written with another AI tool) of 19 November 2026.
#
# Checked against the sources, 19 November 2026, and corrected where the record differs (Ifan was told each one):
#  - Tinplate at Pontypool: the sources differ on the year (Grace's Guide 1720; others 1725), so "the 1720s" is used.
#    Hanbury did not "perfect" the rolling mill himself: the Dictionary of Welsh Biography credits his agent Thomas Cooke
#    of Stourbridge with the mill, and Amgueddfa Cymru says Hanbury and Edward Allgood added a tinplating works in the
#    1720s. "Major" is kept off the page (it is a courtesy title in the museum's records only).
#  - The ironmasters were not "from England and Scotland": Bacon (Cumberland), Crawshay (Yorkshire), Homfray
#    (Staffordshire) and Guest (Shropshire) were all from England.
#  - Merthyr "bigger than Cardiff, Swansea and Newport combined" in the 1830s is not said: the sources give "the largest
#    town in Wales" (GGAT). The draft's "40 per cent of Britain's pig iron" is replaced by Cadw's figures (39,600 tons in
#    1796 to 666,000 tons in 1852).
#  - Dic Penderyn was not "from Penderyn": the Dictionary of Welsh Biography makes him a native of the Aberavon district,
#    named after a cottage called Penderyn in the parish of Pyle; he was buried at Aberavon. "Said to be 23" (DWB).
#  - Lady Charlotte Guest: she ran the works as sole active trustee after Sir John's death in 1852 (DWB), and the
#    Mabinogion is "the earliest prose literature of Britain", never "tales".
#  - Henry Cort's puddling: Crawshay "adopted Cort's methods" (DWB); the draft's dates for the licence (Wikipedia only)
#    are not used. "Welsh iron rails for Russia, India and North America" is replaced by Cadw's "five continents" and the
#    Stockton and Darlington rails of 1821 (GGAT).
#  - Tinplate in 1891: "over half a million tons, virtually the entire world supply" could not be found in any source.
#    Used instead: over 80 per cent of the world's tinplate in the early 1890s (People's Collection Wales) and, before the
#    tariff, three-quarters of the tinplate sent abroad from south Wales went to the United States (The Spectator, 1903).
#  - The McKinley tariff was passed in 1890 (the Act of 1 October 1890), not 1891; its effects were felt from 1891, and by
#    the autumn of 1892 some 10,000 tinplate workers were out of work (Llanelli Community Heritage). The timeline event is
#    dated 1890.
#  - Steel: "Spanish ore through Cardiff, Newport and Port Talbot" is not in the sources used; the Dowlais Company's new
#    coastal steelworks at East Moors, Cardiff, 1891 (GGAT) and the Gilchrist Thomas experiments at Blaenavon (DWB) are.
#  - Kidwelly Industrial Museum closed in 2017 and has not reopened (Carmarthenshire backed a plan to restore it in
#    November 2024), so it is listed as closed. Cyfarthfa Castle is open, with restoration work going on (2026).
#  - Map: the Kidwelly tinplate works is at 51.7467 N, 4.2887 W (the draft's 4.303 W is about a kilometre to the west);
#    the Dowlais Blast Engine House at 51.7606 N, 3.3502 W (Cadw listing 11491; the draft's 51.762, -3.356 is some 450 m
#    off); Cyfarthfa Castle at 51.7567 N, 3.3901 W (the draft's 51.758, -3.391 is close). Blaenavon already had its pin.
#  - The draft's "debate" section is not used: the long read tells what happened.
#  - Welsh address: Welsh long reads live under /cy/erthyglau/, and "a" takes the aspirate mutation, so the page is
#    /cy/erthyglau/haearn-a-thunplat, not /cy/darlleniadau-hir/haearn-a-tunplat.
#  - No audio until every page is a five-minute read (Ifan, 19 November 2026).
#  - "The First Industrial Nation carousel" in the draft does not exist on the site; the long read is linked from the
#    industry, Merthyr, coal, copper and protest long reads, from Blaenavon and Merthyr, and from the Industrial age.
# Sources: the cloud could not open biography.wales, museum.wales or gracesguide.co.uk, so they were read through web
# search (EDITORIAL.md allows this); the site's own chips (mr-*, g09-*, g12-*, pi-*, ib-*) were checked earlier.

from iron_en import P as _EN
from iron_cy import P as _CY
from refs import P as _O, B as _B, W as _W, JOHN_DAVIES

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "treforest": _f("Trefforrest tin works, Glamorganshire.jpeg", "G. F. Bragg, National Library of Wales", _PD,
                    "Men, women and boys at work in the Treforest tinplate works, Glamorgan, about 1840",
                    "Dynion, menywod a bechgyn wrth eu gwaith yng ngwaith tunplat Trefforest, Morgannwg, tua 1840", 1000, 783),
    "kidwelly": _f("Cydweli Industrial Museum - geograph.org.uk - 162350.jpg", "Chris Allen", _SA2,
                   "The old tinplate works at Kidwelly, founded in 1737, the oldest tinplate works left standing in Britain",
                   "Hen waith tunplat Cydweli, a sefydlwyd yn 1737, y gwaith tunplat hynaf sy’n sefyll ym Mhrydain", 640, 416),
    "cyfarthfa": _f("Penry Williams (1802-1885) - Crawshay's Cyfarthfa Ironworks - 73.23I - National Museum Wales, Department of Industry.jpg",
                    "Penry Williams", _PD,
                    "Crawshay’s Cyfarthfa Ironworks, painted by Penry Williams of Merthyr in 1817 (Amgueddfa Cymru)",
                    "Gwaith Haearn Cyfarthfa Crawshay, a beintiwyd gan Penry Williams o Ferthyr yn 1817 (Amgueddfa Cymru)", 1200, 869),
    "dowlais": _f("George Childs Dowlais Ironworks 1840.jpg", "George Childs", _PD,
                  "The Dowlais ironworks in 1840, painted by George Childs, when it was the largest ironworks in the world",
                  "Gwaith haearn Dowlais yn 1840, wedi’i beintio gan George Childs, pan oedd yn waith haearn mwyaf y byd", 1070, 732),
    "loco": _f("Replica of Trevithick's Penydarren locomotive - 2022-08-22.jpg", "The wub", _SA4,
               "A working copy of Trevithick’s Penydarren locomotive at the National Waterfront Museum, Swansea",
               "Copi gweithredol o locomotif Penydarren Trevithick yn Amgueddfa Genedlaethol y Glannau, Abertawe", 1280, 960),
    "blaenavon": _f("Blast furnaces at Blaenavon Ironworks - geograph.org.uk - 1976906.jpg", "Steve Daniels", _SA2,
                    "The stone blast furnaces of Blaenavon Ironworks, in production from 1789 to 1902",
                    "Ffwrneisi chwyth carreg Gwaith Haearn Blaenafon, a fu’n cynhyrchu o 1789 hyd 1902", 1400, 933),
    "engine": _f("Dowlais Works Blast Engine House - Wide.jpg", "Varitek", _SA3,
                 "The Blast Engine House of the Dowlais works, built in 1905–7",
                 "Tŷ’r Injan Chwyth yng ngwaith Dowlais, a godwyd yn 1905–7", 4288, 2848),
    "castle": _f("Cyfarthfa Castle, from the south-east - geograph.org.uk - 5494045.jpg", "John Lord", _SA2,
                 "Cyfarthfa Castle, built for William Crawshay II in 1824–5, now Merthyr’s museum and art gallery",
                 "Castell Cyfarthfa, a godwyd i William Crawshay II yn 1824–5, bellach yn amgueddfa ac oriel gelf Merthyr", 1400, 1050),
    "crawshay": _f("Richard Crawshay (1739–1810).jpg", "Unknown artist, Cyfarthfa Castle Museum and Art Gallery", _PD,
                   "Richard Crawshay of Cyfarthfa (1739–1810), in an eighteenth-century portrait at Cyfarthfa Castle",
                   "Richard Crawshay o Gyfarthfa (1739–1810), mewn portread o’r ddeunawfed ganrif yng Nghastell Cyfarthfa", 839, 1200),
    "hanbury": _f("Portrait of John Hanbury (4672552).jpg", "National Library of Wales", _PD,
                  "John Hanbury of Pontypool (1664–1734), the father of the British tinplate industry",
                  "John Hanbury o Bont-y-pŵl (1664–1734), tad diwydiant tunplat Prydain", 800, 1000),
}
# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): the Treforest tinplate works, about 1840.
TOP = FIGS["treforest"][0]
TOP_CREDIT = FIGS["treforest"][1:6]

STORY = dict(id="iron-and-tinplate", era="industrial", art="pit", mins=10, figs=FIGS,
  people=["richard-crawshay", "john-hanbury", "lady-charlotte-guest", "dic-penderyn", "william-crawshay-ii"],
  places=["blaenavon", "merthyr", "cyfarthfa-castle", "dowlais-ironworks", "kidwelly-tinplate"],
  events=["Tinplate at Pontypool", "Iron at Merthyr", "Cyfarthfa", "The first railway locomotive", "The Merthyr Rising",
          "Dowlais, biggest in the world", "Tinopolis", "The McKinley tariff"],
  links=[("person-richard-crawshay.html", "Richard Crawshay of Cyfarthfa", "Richard Crawshay o Gyfarthfa"),
         ("person-john-hanbury.html", "John Hanbury of Pontypool, father of British tinplate", "John Hanbury o Bont-y-pŵl, tad tunplat Prydain"),
         ("person-lady-charlotte-guest.html", "Lady Charlotte Guest of Dowlais", "Yr Arglwyddes Charlotte Guest o Ddowlais"),
         ("person-dic-penderyn.html", "Dic Penderyn", "Dic Penderyn"),
         ("place-cyfarthfa-castle.html", "Cyfarthfa Castle", "Castell Cyfarthfa"),
         ("place-dowlais-ironworks.html", "The Dowlais ironworks", "Gwaith haearn Dowlais"),
         ("place-kidwelly-tinplate.html", "The Kidwelly tinplate works", "Gwaith tunplat Cydweli"),
         ("place-blaenavon.html", "Blaenavon", "Blaenafon"),
         ("story-merthyr-rising.html", "Iron, Power and Protest: Merthyr and the Rising of 1831", "Haearn, Grym a Phrotest: Merthyr a Gwrthryfel 1831"),
         ("story-industry.html", "How Wales moved the world: the industrial revolution", "Sut y symudodd Cymru’r byd: y chwyldro diwydiannol"),
         ("story-copper-kingdom.html", "The Copper Kingdom: Anglesey’s red mountain and the furnaces of Swansea", "Teyrnas y Copr: mynydd coch Môn a ffwrneisi Abertawe")],
  en="Iron and tinplate: how Welsh furnaces and rolling mills built the industrial world",
  cy="Haearn a thunplat: sut yr adeiladodd ffwrneisi a melinau rholio Cymru’r byd diwydiannol",
  sumEn="From Hanbury’s rolling mill at Pontypool to the four great works of Merthyr, Trevithick’s first locomotive, the Rising of 1831 and Tinopolis: how Welsh iron laid the railways of the world and Welsh tinplate crossed the oceans.",
  sumCy="O felin rolio Hanbury ym Mhont-y-pŵl i bedwar gwaith mawr Merthyr, locomotif cyntaf Trevithick, Gwrthryfel 1831 a Thre’r Sosban: sut y gosododd haearn Cymru reilffyrdd y byd ac y croesodd tunplat Cymru’r moroedd.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- the people (people2.py adds PEOPLE; the fuller pages
# are in src/person_long_industrial_k.py)
from people2a import P as _P
PEOPLE = [
 _P("richard-crawshay", "industrial", "1739–1810", "Richard Crawshay", "Richard Crawshay", "Ironmaster of Cyfarthfa", "Meistr haearn Cyfarthfa", "", "industry",
    "Yorkshire-born ironmaster who made Cyfarthfa at Merthyr Tydfil one of the great ironworks of the world, adopting Henry Cort’s puddling and rolling, and founded the Crawshay dynasty of Merthyr.",
    "Meistr haearn o swydd Efrog a wnaeth Gyfarthfa ym Merthyr Tudful yn un o weithfeydd haearn mawr y byd, gan fabwysiadu pwdlo a rholio Henry Cort, ac a sefydlodd linach y Crawshays ym Merthyr.",
    ["Richard Crawshay was born near Leeds in 1739, left home at sixteen and rose in the London iron trade. He came to Merthyr, took the Cyfarthfa works after Anthony Bacon’s death in 1786 and became its sole owner in 1794.",
     "He adopted Henry Cort’s puddling and rolling, and Cyfarthfa grew into one of the largest ironworks in the world. He died at Llandaff in 1810; his grandson William Crawshay II, the ‘Iron King’, built Cyfarthfa Castle."],
    ["Ganed Richard Crawshay ger Leeds yn 1739, gadawodd ei gartref yn un ar bymtheg oed a chodi ym masnach haearn Llundain. Daeth i Ferthyr, cymerodd waith Cyfarthfa wedi marw Anthony Bacon yn 1786 a daeth yn unig berchennog yn 1794.",
     "Mabwysiadodd bwdlo a rholio Henry Cort, a thyfodd Cyfarthfa’n un o weithfeydd haearn mwyaf y byd. Bu farw yn Llandaf yn 1810; cododd ei ŵyr William Crawshay II, ‘Brenin yr Haearn’, Gastell Cyfarthfa."]),
 _P("john-hanbury", "industrial", "1664–1734", "John Hanbury", "John Hanbury", "Father of British tinplate", "Tad tunplat Prydain", "", "industry",
    "Ironmaster of Pontypool and Member of Parliament, whose rolling mill and tinplating works of the 1720s began the tinplate industry of Britain, the trade that made south Wales the tinplate workshop of the world.",
    "Meistr haearn Pont-y-pŵl ac Aelod Seneddol, y dechreuodd ei felin rolio a’i waith tunplatio yn y 1720au ddiwydiant tunplat Prydain, y fasnach a wnaeth dde Cymru’n weithdy tunplat y byd.",
    ["John Hanbury was christened at Gloucester in 1664 and inherited the ironworks his family held at Pontypool. Under him a rolling mill was set up there, pressing hot iron into thin, even plate.",
     "In the 1720s he and his agent Edward Allgood added a large tinplating works, and Amgueddfa Cymru calls him the father of the British tinplate industry. He sat in Parliament for Gloucester and then for Monmouthshire, and died in 1734."],
    ["Bedyddiwyd John Hanbury yng Nghaerloyw yn 1664 ac etifeddodd y gwaith haearn a ddaliai ei deulu ym Mhont-y-pŵl. Dano ef codwyd melin rolio yno, a wasgai haearn poeth yn blât tenau, gwastad.",
     "Yn y 1720au ychwanegodd ef a’i asiant Edward Allgood waith tunplatio mawr, ac mae Amgueddfa Cymru yn ei alw’n dad diwydiant tunplat Prydain. Eisteddodd yn y Senedd dros Gaerloyw ac yna dros Sir Fynwy, a bu farw yn 1734."]),
]

# ---------------------------------------------------------------- the map (places3.py adds these with its P())
# (id, en, cy, era, lat, lon, year, ill, wiki, dEn, dCy)
PLACES = [
 ("cyfarthfa-castle", "Cyfarthfa Castle, Merthyr Tydfil", "Castell Cyfarthfa, Merthyr Tudful", "industrial", 51.7567, -3.3901, "1825", "wheel", "",
  "The castle William Crawshay II built in 1824–5 above his Cyfarthfa ironworks, now Merthyr’s museum and art gallery, with the remains of the Cyfarthfa blast furnaces below.",
  "Y castell a gododd William Crawshay II yn 1824–5 uwchben ei waith haearn yng Nghyfarthfa, bellach yn amgueddfa ac oriel gelf Merthyr, ag olion ffwrneisi chwyth Cyfarthfa islaw."),
 ("dowlais-ironworks", "The Dowlais ironworks", "Gwaith haearn Dowlais", "industrial", 51.7606, -3.3502, "1759", "wheel", "",
  "Founded in 1759 and by 1840 the largest ironworks in the world, home of the Guests and Lady Charlotte; its Blast Engine House and old stables still stand.",
  "A sefydlwyd yn 1759 ac erbyn 1840 yn waith haearn mwyaf y byd, cartref y Guests a’r Arglwyddes Charlotte; mae Tŷ’r Injan Chwyth a’r hen stablau’n dal i sefyll."),
 ("kidwelly-tinplate", "The Kidwelly tinplate works", "Gwaith tunplat Cydweli", "industrial", 51.7467, -4.2887, "1737", "wheel", "",
  "Founded in 1737, the oldest tinplate works left standing in Britain, with its engine house, chimney and rolling mill buildings; a museum until 2017, it is closed while plans to restore it go ahead.",
  "A sefydlwyd yn 1737, y gwaith tunplat hynaf sy’n sefyll ym Mhrydain, â’i dŷ injan, ei simnai ac adeiladau’r felin rolio; bu’n amgueddfa hyd 2017, ac mae ar gau tra bo cynlluniau i’w adfer yn mynd rhagddynt."),
]

# ---------------------------------------------------------------- the timeline (data.py adds EVENTS; the fuller pages
# are in src/event_long_industrial_g.py). (age, year, circa, end year, "MM-DD", title EN, title CY, short EN, short CY,
# key, place, Wikipedia title)
EVENTS = [
 ("revival", 1720, 1, 0, "", "Tinplate at Pontypool", "Tunplat ym Mhont-y-pŵl",
  "John Hanbury and his agent Edward Allgood add a tinplating works to the Pontypool rolling mill, and the tinplate industry of Britain begins.",
  "Mae John Hanbury a’i asiant Edward Allgood yn ychwanegu gwaith tunplatio at felin rolio Pont-y-pŵl, ac mae diwydiant tunplat Prydain yn dechrau.",
  0, "", ""),
 ("industrial", 1890, 0, 0, "10-01", "The McKinley tariff", "Tariff McKinley",
  "The United States puts a heavy duty on foreign tinplate. South Wales, which made over 80 per cent of the world’s tinplate, loses its best market, and thousands of tinplate workers emigrate to America.",
  "Mae’r Unol Daleithiau yn gosod toll drom ar dunplat tramor. Mae de Cymru, a wnâi dros 80 y cant o dunplat y byd, yn colli ei marchnad orau, ac mae miloedd o weithwyr tunplat yn ymfudo i America.",
  0, "kidwelly-tinplate", ""),
]

# ---------------------------------------------------------------- reading list
MINCHINTON = (_B, "W. E. Minchinton", "The British Tinplate Industry: A History", "Clarendon Press, Oxford, 1957",
              "The standard history of tinplate, from Pontypool to the strip mills.",
              "Hanes safonol tunplat, o Bont-y-pŵl i’r melinau stribed.")
REFS = {
 "iron-and-tinplate": dict(dwb=["lady-charlotte-guest", "dic-penderyn", "william-crawshay-ii"], items=[
   (_O, "Richard Trevithick", "Letters to Davies Giddy, February 1804", "Printed in Francis Trevithick, Life of Richard Trevithick, 1872",
    "Trevithick’s own account of the Penydarren run: ten tons of iron, five wagons and seventy men.",
    "Hanes Trevithick ei hun am daith Penydarren: deg tunnell o haearn, pum wagen a saith deg o ddynion."),
   (_O, "The Spectator", "The Tinplate Industry", "The Spectator, 18 July 1903, page 13",
    "Looking back on the McKinley tariff and what it did to the mills of south Wales.",
    "Edrych yn ôl ar dariff McKinley a’r hyn a wnaeth i felinau de Cymru.",
    "https://archive.spectator.co.uk/article/18th-july-1903/13/the-tinplate-industry"),
   MINCHINTON,
   (_B, "Gwyn A. Williams", "The Merthyr Rising", "Croom Helm, London, 1978; University of Wales Press, 1988",
    "The great history of the Rising of 1831 and of the town that made it.",
    "Hanes mawr Gwrthryfel 1831 a’r dref a’i gwnaeth."),
   (_B, "Ronald L. Lewis", "Iron Artisans: Welsh Immigrants and the American Age of Steel", "University of Pittsburgh Press, 2023",
    "The Welsh ironworkers and tinplate men of America, with a chapter on Welsh tinplate and the McKinley tariff.",
    "Gweithwyr haearn a dynion tunplat Cymreig America, â phennod ar dunplat Cymru a thariff McKinley."),
   JOHN_DAVIES,
   (_W, "Cadw", "Blaenavon Industrial Landscape World Heritage Site", "cadw.gov.wales",
    "The ironworks, Big Pit and the town of Blaenavon, and what Welsh iron did for the world.",
    "Y gwaith haearn, y Pwll Mawr a thref Blaenafon, a’r hyn a wnaeth haearn Cymru i’r byd.",
    "https://web.archive.org/web/20160424062429/http://cadw.gov.wales/historicenvironment/protection/worldheritage/blaenavon/?lang=en"),
   (_W, "Llanelli Community Heritage", "Women in the Tinplate Industry", "llanellich.org.uk",
    "Tinopolis, the women of the mills and the march of 1890.", "Tre’r Sosban, menywod y melinau a gorymdaith 1890.",
    "https://llanellich.org.uk/files/488-women-in-the-tinplate-industry"),
 ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_MW = ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru")
_NC = ("Nation.Cymru", "Nation.Cymru")
CITES = dict([
    _src("it-dwb-hanbury", "Dictionary of Welsh Biography", "Y Bywgraffiadur", "HANBURY family, of Pontypool, industrialists",
         "National Library of Wales", "Llyfrgell Genedlaethol Cymru",
         "John Hanbury (1664–1734) was christened at St Nicholas, Gloucester, in 1664, the son of Capel Hanbury (1625–1704); he is credited with founding the rolling mill and the tinplate industry at Pontypool, though the Dictionary also credits his agent Thomas Cooke of Stourbridge with the rolling mill and William Payne with improvements; he sat for Gloucester in three successive Parliaments from 1701, was defeated in 1715 and sat for Monmouthshire from March 1720 until his death; he died on 14 June 1734 and was buried at Trevethin church, Pontypool; the works passed to his third son Capel Hanbury (1707–1765).",
         "Bedyddiwyd John Hanbury (1664–1734) yn Eglwys San Nicolas, Caerloyw, yn 1664, yn fab i Capel Hanbury (1625–1704); fe’i cydnabyddir am sefydlu’r felin rolio a’r diwydiant tunplat ym Mhont-y-pŵl, er bod y Bywgraffiadur hefyd yn rhoi’r clod am y felin rolio i’w asiant Thomas Cooke o Stourbridge ac am welliannau i William Payne; eisteddodd dros Gaerloyw mewn tair Senedd yn olynol o 1701, fe’i trechwyd yn 1715 ac eisteddodd dros Sir Fynwy o Fawrth 1720 hyd ei farw; bu farw ar 14 Mehefin 1734 a’i gladdu yn eglwys Trefddyn, Pont-y-pŵl; aeth y gwaith i’w drydydd mab Capel Hanbury (1707–1765).",
         url="https://biography.wales/article/s-HANB-URY-1664"),
    _src("it-mw-hanbury", "Amgueddfa Cymru", "Amgueddfa Cymru", "Portrait of Major John Hanbury (print on tinplate)", *_MW,
         "A portrait of John Hanbury printed on tinplate, about 1720, in the museum’s collection; the museum calls him the father of the British tinplate industry, and says that in the 1720s he and his innovative agent Edward Allgood (1681–1763) added a large tin-plating works at Pontypool.",
         "Portread o John Hanbury wedi’i argraffu ar dunplat, tua 1720, yng nghasgliad yr amgueddfa; mae’r amgueddfa yn ei alw’n dad diwydiant tunplat Prydain, ac yn dweud iddo ef a’i asiant dyfeisgar Edward Allgood (1681–1763) ychwanegu gwaith tunplatio mawr ym Mhont-y-pŵl yn y 1720au.",
         url="https://museum.wales/collections/online/object/25bc3645-8265-3a91-8aa8-8757575399ea"),
    _src("it-graces-pontypool", "Grace’s Guide", "Grace’s Guide", "Pontypool Ironworks", "Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History",
         "1720: John Hanbury established tinplate making at the Pontypool Ironworks, the first making of tinplate on a commercial scale in Britain, in the early 1720s; Edward Allgood became the principal agent for John Hanbury in the ironworks.",
         "1720: sefydlodd John Hanbury wneud tunplat yng Ngwaith Haearn Pont-y-pŵl, y tunplat cyntaf ar raddfa fasnachol ym Mhrydain, ar ddechrau’r 1720au; daeth Edward Allgood yn brif asiant John Hanbury yn y gwaith haearn.",
         url="https://www.gracesguide.co.uk/Pontypool_Ironworks"),
    _src("it-dwb-allgood", "Dictionary of Welsh Biography", "Y Bywgraffiadur", "ALLGOOD family, of Pontypool and Usk, japanners",
         "National Library of Wales", "Llyfrgell Genedlaethol Cymru",
         "The Allgood family was identified with the japanning industry at Pontypool and Usk for more than 150 years; Thomas Allgood, a Northampton Quaker, came to Pontypool about 1660, and Edward Allgood was principal agent to John Hanbury at the ironworks.",
         "Bu teulu Allgood ynghlwm wrth y diwydiant japanio ym Mhont-y-pŵl a Brynbuga am fwy na 150 o flynyddoedd; daeth Thomas Allgood, Crynwr o Northampton, i Bont-y-pŵl tua 1660, a bu Edward Allgood yn brif asiant John Hanbury yn y gwaith haearn.",
         url="https://biography.wales/article/s-ALLG-OOD-1640"),
    _src("it-archiveshub-kidwelly", "Archives Hub", "Archives Hub", "Kidwelly Tinplate Works Records", "Archives Hub (Carmarthenshire Archives)", "Archives Hub (Archifau Sir Gâr)",
         "In 1737 what came to be known as the Lower Works at Kidwelly was founded by Charles Gwynn; the works passed through several companies, was acquired in 1939 by the Llanelly Associated Tinplate Companies Limited and closed in 1941.",
         "Yn 1737 sefydlwyd yr hyn a ddaeth i’w alw’r Gwaith Isaf yng Nghydweli gan Charles Gwynn; aeth y gwaith drwy sawl cwmni, fe’i prynwyd yn 1939 gan Llanelly Associated Tinplate Companies Limited a chaeodd yn 1941.",
         url="https://archiveshub.ac.uk/search/archives/3bffa815-e9eb-3062-b94d-b1299a718413"),
    _src("it-cadw-kidwelly", "Cadw", "Cadw", "Cold roll engine house at former Kidwelly Tinplate Works (listed building 20197, grade II*)",
         "Cadw, listed buildings", "Cadw, adeiladau rhestredig",
         "Kidwelly is the second oldest site in Britain for the production of tinplate, begun in 1737; the cold roll engine house was built in 1919 to house the large horizontal engine that drove the cold rolls, and is listed grade II*; the chimney (1912), the boxing room and the assorting room are listed too.",
         "Cydweli yw’r ail safle hynaf ym Mhrydain i gynhyrchu tunplat, a ddechreuodd yn 1737; codwyd tŷ’r injan rholio oer yn 1919 i gartrefu’r injan lorweddol fawr a yrrai’r rholeri oer, ac mae’n rhestredig gradd II*; mae’r simnai (1912), yr ystafell bacio a’r ystafell ddidoli’n rhestredig hefyd.",
         url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=20197"),
    _src("it-nation-kidwelly-2022", "Nation.Cymru, 2022", "Nation.Cymru, 2022", "Future of UK’s only surviving tinplate works in Carmarthenshire in the balance five years after museum closure", *_NC,
         "The UK’s oldest and only surviving tinplate works, at Kidwelly; the Kidwelly Industrial Museum Trust, run by volunteers with help from the county and town councils, took the difficult decision to close the museum in 2017, and the 13-acre site is now managed by Carmarthenshire County Council’s museums service, which commissioned survey work to decide its future.",
         "Gwaith tunplat hynaf ac unig waith tunplat sydd wedi goroesi yn y Deyrnas Unedig, yng Nghydweli; penderfynodd Ymddiriedolaeth Amgueddfa Ddiwydiannol Cydweli, a redid gan wirfoddolwyr â chymorth y cynghorau sir a thref, gau’r amgueddfa yn 2017, ac mae’r safle 13 erw bellach dan ofal gwasanaeth amgueddfeydd Cyngor Sir Caerfyrddin, a gomisiynodd waith arolygu i benderfynu ar ei ddyfodol.",
         url="https://nation.cymru/news/future-of-uks-only-surviving-tinplate-works-in-carmarthenshire-in-the-balance-five-years-after-museum-closure"),
    _src("it-nation-kidwelly-2024", "Nation.Cymru, 2024", "Nation.Cymru, 2024", "Plans backed to reopen industrial museum", *_NC,
         "Richard Youle, 4 November 2024: long-term plans to modernise and reopen the Kidwelly industrial museum, closed since 2017, were approved by Carmarthenshire’s cabinet, which had been given four options: disposal, mothballing, reopening as it was, or restoring, modernising and reopening.",
         "Richard Youle, 4 Tachwedd 2024: cymeradwyodd cabinet Sir Gaerfyrddin gynlluniau tymor hir i foderneiddio ac ailagor amgueddfa ddiwydiannol Cydweli, ar gau ers 2017; rhoddwyd pedwar dewis iddo: gwaredu, cadw’n segur, ailagor fel yr oedd, neu adfer, moderneiddio ac ailagor.",
         url="https://nation.cymru/news/plans-backed-to-reopen-industrial-museum"),
    _src("it-coflein-dowlais-stables", "Coflein", "Coflein", "Dowlais Iron Company Stables, Dowlais (NPRN 34085)",
         "Royal Commission on the Ancient and Historical Monuments of Wales", "Comisiwn Brenhinol Henebion Cymru",
         "The ironworks stables were built for Sir Josiah John Guest in 1820, ranges round a central yard served by a railway; only the south-east range and Stables House survive; the upper rooms were a boys’ school until the Dowlais Schools were built in 1854–5; listed grade II.",
         "Codwyd stablau’r gwaith haearn i Syr Josiah John Guest yn 1820, rhesi o gwmpas iard ganolog a wasanaethid gan reilffordd; dim ond y rhes dde-ddwyreiniol a Stables House sydd wedi goroesi; bu’r ystafelloedd uchaf yn ysgol i fechgyn nes codi Ysgolion Dowlais yn 1854–5; rhestredig gradd II.",
         url="https://coflein.gov.uk/en/site/34085"),
    _src("it-spectator-1903", "The Spectator, 1903", "The Spectator, 1903", "The Tinplate Industry", "The Spectator, 18 July 1903, page 13", "The Spectator, 18 Gorffennaf 1903, tudalen 13",
         "Before the McKinley tariff three-fourths of the export of tinplates from South Wales went to the United States; in the early months of 1891 the South Wales makers strained every nerve to get plates into the United States before the duty.",
         "Cyn tariff McKinley âi tri chwarter allforion tunplat De Cymru i’r Unol Daleithiau; ym misoedd cyntaf 1891 gwnaeth gwneuthurwyr De Cymru eu gorau glas i gael platiau i’r Unol Daleithiau cyn y doll.",
         url="https://archive.spectator.co.uk/article/18th-july-1903/13/the-tinplate-industry"),
    _src("it-pcw-emigration", "People’s Collection Wales", "Casgliad y Werin Cymru", "Working abroad: Welsh emigration", "People’s Collection Wales", "Casgliad y Werin Cymru",
         "Wales held a near-monopoly of tinplate: in the early 1890s South Wales made over 80 per cent of the world’s tinplate, before the American tariff brought crisis and emigration.",
         "Roedd gan Gymru fonopoli bron ar dunplat: ar ddechrau’r 1890au gwnâi De Cymru dros 80 y cant o dunplat y byd, cyn i’r tariff Americanaidd ddod ag argyfwng ac ymfudo.",
         url="https://www.peoplescollection.wales/content/working-abroad-welsh-emigration"),
    _src("it-mw-emigration", "Amgueddfa Cymru", "Amgueddfa Cymru", "Working Abroad: Welsh Emigration (Tinplate)", *_MW,
         "The greatest single phase of emigration of Welsh tinplate workers came in the 1890s, with a recession in Wales caused by the protective tariffs of the United States; most went to the United States, and many settled there for good; other countries often recruited Welsh workers to open new works and train their people.",
         "Daeth y cyfnod mwyaf o ymfudo gan weithwyr tunplat Cymru yn y 1890au, gyda dirwasgiad yng Nghymru a achoswyd gan dariffau amddiffynnol yr Unol Daleithiau; aeth y rhan fwyaf i’r Unol Daleithiau, ac ymgartrefodd llawer yno am byth; byddai gwledydd eraill yn aml yn recriwtio gweithwyr o Gymru i agor gweithfeydd newydd a hyfforddi eu pobl.",
         url="https://museum.wales/articles/1568/Working-Abroad---Welsh-Emigration-Tinplate/"),
    _src("it-jones-lewis", "Labor History, 2007", "Labor History, 2007", "Gender and transnationality among Welsh tinplate workers in Pittsburgh: the Hattie Williams affair, 1895",
         "Bill Jones and Ronald L. Lewis, Labor History 48:2 (2007), 175–194", "Bill Jones a Ronald L. Lewis, Labor History 48:2 (2007), 175–194",
         "Before 1890 Wales was the world’s leading maker of tinplate, and the United States its main market; the McKinley tariff of 1890 brought rapid growth of the American industry and a steep decline in Wales, and unemployed Welsh tinplate workers moved to the United States, where their skills were in demand, building occupational networks and a transnational community.",
         "Cyn 1890 Cymru oedd prif wneuthurwr tunplat y byd, a’r Unol Daleithiau ei phrif farchnad; daeth tariff McKinley 1890 â thwf cyflym i’r diwydiant Americanaidd a dirywiad serth yng Nghymru, a symudodd gweithwyr tunplat di-waith o Gymru i’r Unol Daleithiau, lle roedd galw am eu medr, gan godi rhwydweithiau galwedigaethol a chymuned drawswladol.",
         url="https://orca.cardiff.ac.uk/id/eprint/47140/"),
    _src("it-lewis-artisans", "University of Pittsburgh Press", "University of Pittsburgh Press", "Iron Artisans: Welsh Immigrants and the American Age of Steel",
         "Ronald L. Lewis, University of Pittsburgh Press, 2023", "Ronald L. Lewis, University of Pittsburgh Press, 2023",
         "How Welsh immigrants shaped the American iron and steel industry and built transnational communities in the mill towns around Pittsburgh, such as Homestead and Braddock; it has a chapter on Welsh tinplate and the McKinley tariff.",
         "Sut y lluniodd ymfudwyr o Gymru ddiwydiant haearn a dur America a chodi cymunedau trawswladol yn nhrefi’r melinau o gwmpas Pittsburgh, megis Homestead a Braddock; mae ganddo bennod ar dunplat Cymru a thariff McKinley.",
         url="https://upittpress.org/?p=88974"),
    _src("it-irwin-nber", "NBER, 1998", "NBER, 1998", "Did Late Nineteenth Century U.S. Tariffs Promote Infant Industries? Evidence from the Tinplate Industry",
         "Douglas A. Irwin, National Bureau of Economic Research working paper 6835", "Douglas A. Irwin, papur gwaith 6835 y National Bureau of Economic Research",
         "The McKinley tariff of 1890 put a duty on imported tinplate, and the American tinplate industry grew up behind it in the 1890s.",
         "Gosododd tariff McKinley 1890 doll ar dunplat a fewnforid, a thyfodd diwydiant tunplat America y tu ôl iddi yn y 1890au.",
         url="https://www.nber.org/papers/w6835"),
])
