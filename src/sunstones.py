# Built to the sun: the stones and tombs of Wales that face the solstice (story-sun-stones.html,
# /en/long-reads/sun-stones, /cy/erthyglau/meini-a-r-haul: CY_NAMES in src/routes.py).
# Ifan asked, 19 November 2026: "Write about the stones and tombs lining up with the sun" and "Make sure to add
# pictures". Evidence first: Bryn Celli Ddu (proven), Stonehenge and the Preseli bluestones; Waun Mawn, Bedd Arthur
# and Gors Fawr given clearly as theories; Lockyer, Thom and the star-and-planet readings given as theories.
#
# Checked 19 November 2026 (Cadw, Coflein, Gutenberg and the Park's pages are blocked from the cloud computer, so the
# facts were checked by web search and against the sources already on the site):
#  - Burrow's Proceedings of the Prehistoric Society paper: tomb built 3074–2956 cal BC; Lockyer first proposed the
#    midsummer alignment. Coflein: Burrow proved it in 2005.
#  - Waun Mawn: Antiquity 2021 says the entrance faced the midsummer sunrise; Darvill, Antiquity 96 (2022), 1515–1529,
#    reads it as smaller settings typical of south-west Wales; Parker Pearson's team replied in the same issue.
#  - Gors Fawr: the Park gives the sun-and-moon line of the two outlying stones as one of several theories.
#  - Primrose Hill: first Gorsedd 21 June 1792; second 22 September 1792, the autumn equinox (Amgueddfa Cymru).
#  - Maeshowe left out (no source on the site); Barclodiad y Gawres not claimed as aligned.
# House rules (EDITORIAL.md): proud; Britons and the Cymry, never "Celts"; Arthur as Welsh tradition holds; Iolo proud.

from sunstones_en import P as _EN
from sunstones_cy import P as _CY
from refs import B as _B, W as _W

_C = "https://creativecommons.org/"
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_CC0 = ("CC0", _C + "publicdomain/zero/1.0/")
_BY2 = ("CC BY 2.0", _C + "licenses/by/2.0/")
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA3 = ("CC BY-SA 3.0", _C + "licenses/by-sa/3.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "door": _f("Bryn Ceilli Ddu.jpg", "Jensketch", _SA4,
               "The entrance of Bryn Celli Ddu on Ynys Môn. At dawn on the longest day the rising sun shines straight down this passage into the chamber.",
               "Mynedfa Bryn Celli Ddu ar Ynys Môn. Ar wawr y dydd hiraf mae’r haul yn codi’n tywynnu’n syth i lawr y cyntedd hwn i’r siambr.", 1280, 853),
    "pattern": _f("Bryn Celli Ddu Burial Chamber 20171019 west side with replica of pattern stone.jpg", "Otter", _SA4,
                  "Bryn Celli Ddu from the west, with the copy of the Pattern Stone standing behind the mound",
                  "Bryn Celli Ddu o’r gorllewin, gyda chopi o’r Maen Patrwm yn sefyll y tu ôl i’r twmpath", 1280, 850),
    "barclodiad": _f("Barclodiad y Gawres , interior - geograph.org.uk - 437519.jpg", "Chris Gunns", _SA2,
                     "Inside Barclodiad y Gawres on Ynys Môn, whose carved stones share the style of the great tombs of Ireland",
                     "Y tu mewn i Farclodiad y Gawres ar Ynys Môn, y mae ei meini cerfiedig yn rhannu arddull beddrodau mawr Iwerddon", 640, 480),
    "stonehenge": _f("Stonehenge2007 07 30.jpg", "garethwiscombe", _BY2,
                     "Stonehenge, built on the line of the midsummer sunrise and the midwinter sunset. The smaller stones inside are the bluestones, brought from Mynydd Preseli and elsewhere in Pembrokeshire.",
                     "Côr y Cewri, a godwyd ar linell codiad haul canol haf a machlud haul canol gaeaf. Y meini llai y tu mewn yw’r cerrig gleision, a ddaeth o Fynydd Preseli a mannau eraill yn Sir Benfro.", 1280, 960),
    "goedog": _f("Carn Goedog - geograph.org.uk - 1448585.jpg", "ceridwen", _SA2,
                 "Carn Goedog on Mynydd Preseli, one of the outcrops where bluestones for Stonehenge were quarried",
                 "Carn Goedog ar Fynydd Preseli, un o’r creigiau lle chwarelwyd cerrig gleision i Gôr y Cewri", 640, 480),
    "beddarthur": _f("Bedd Arthur in the Preseli Hills - geograph.org.uk - 3448320.jpg", "Jeremy Bolwell", _SA2,
                     "Bedd Arthur, Arthur’s Grave, the oval of stones on the Preseli ridge",
                     "Bedd Arthur, yr hirgrwn o feini ar grib y Preseli", 640, 480),
    "gorsfawr": _f("Gors Fawr Stone Circle H1a.jpg", "Helge Klaus Rieder", _CC0,
                   "Gors Fawr stone circle at Mynachlog-ddu, with the Preseli hills behind",
                   "Cylch cerrig Gors Fawr ym Mynachlog-ddu, gyda bryniau’r Preseli y tu ôl", 1280, 937),
    "garnfechan": _f("Garn Fechan - geograph.org.uk - 2107041.jpg", "John Duckfield", _SA2,
                     "Garn Fechan on Pencaer, where a row of tombs and cairns runs almost due east, towards the equinox sunrise",
                     "Garn Fechan ar Bencaer, lle mae rhes o feddrodau a charneddau’n rhedeg bron yn union i’r dwyrain, tua chodiad haul y cyhydnos", 1264, 1000),
    "pentreifan": _f("Pentre Ifan cromlech NLW3363841.jpg", "John Thomas; National Library of Wales", _PD,
                     "Pentre Ifan, photographed by John Thomas in the 1800s. Its tomb is set out north and south, not to the sun.",
                     "Pentre Ifan, wedi’i dynnu gan John Thomas yn y 1800au. Mae’r beddrod wedi’i osod o’r gogledd i’r de, nid at yr haul.", 591, 404),
    "iolo": _f("Iolo Morgannwg (Edward Williams) (5236507).jpg", "Elijah Waring; National Library of Wales", _PD,
               "Iolo Morganwg, who held the first Gorsedd of the Bards on midsummer day 1792",
               "Iolo Morganwg, a gynhaliodd Orsedd gyntaf y Beirdd ar ddydd canol haf 1792", 638, 1000),
    "tinkinswood": _f("Tinkinswood burial chamber (geograph 2426675).jpg", "Jeremy Bolwell", _SA2,
                      "Tinkinswood in the Vale of Glamorgan, one of the eleven tombs of the south that Martin Powell measured against the sky",
                      "Tinkinswood ym Mro Morgannwg, un o’r un ar ddeg o feddrodau’r de a fesurodd Martin Powell yn erbyn yr awyr", 640, 480),
    "maenceti": _f("Arthur's Stone - 17747598226.jpg", "Richard Whitaker", _BY2,
                   "Maen Ceti, Arthur’s Stone, on Cefn Bryn in Gower, where Powell found no target in the sky",
                   "Maen Ceti, Carreg Arthur, ar Gefn Bryn yng Ngŵyr, lle na chafodd Powell unrhyw nod yn yr awyr", 1400, 928),
}
TOP = "BrynCelliDdu3.jpg"
TOP_CREDIT = ("Rhion Pritchard", "Public domain", _PD[1],
              "Bryn Celli Ddu on Ynys Môn: a henge of about 3000 BC, then a passage tomb facing the midsummer sunrise",
              "Bryn Celli Ddu ar Ynys Môn, y beddrod a godwyd tua 3000 CC i wynebu codiad haul canol haf")

STORY = dict(id="sun-stones", era="ancient", art="dolmen", mins=13, figs=FIGS,
  people=["iolo-morganwg"],
  places=["brynceliddu", "barclodiad", "pentreifan", "tinkinswood", "maenceti"],
  events=["Bryn Celli Ddu", "The bluestones of Preseli"],
  links=[("story-stones.html", "The standing stones of Wales", "Meini hirion Cymru"),
         ("story-leys.html", "Lines across the land: the ley lines and cairns of Wales", "Llinellau ar draws y tir: llinellau ley a charneddau Cymru"),
         ("person-iolo-morganwg.html", "Iolo Morganwg", "Iolo Morganwg")],
  en="Built to the sun: the stones and tombs of Wales that face the solstice",
  cy="Wedi’u codi at yr haul: meini a beddrodau Cymru sy’n wynebu’r heuldro",
  sumEn="Five thousand years ago the first farmers of Môn built Bryn Celli Ddu so that the midsummer sunrise would shine into its heart. From there to the Preseli bluestones of Stonehenge, Gors Fawr, the tombs of Glamorgan and the stars over the south, and Iolo’s midsummer Gorsedd: what is proven, and what is still a theory.",
  sumCy="Bum mil o flynyddoedd yn ôl cododd ffermwyr cyntaf Môn Fryn Celli Ddu fel y byddai codiad haul canol haf yn tywynnu i’w galon. Oddi yno at gerrig gleision y Preseli yng Nghôr y Cewri, Gors Fawr, beddrodau Morgannwg a’r sêr dros y de, a Gorsedd ganol haf Iolo: beth a brofwyd, a beth sy’n dal yn ddamcaniaeth.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
REFS = {
 "sun-stones": dict(items=[
   (_B, "Clive Ruggles", "Astronomy in Prehistoric Britain and Ireland", "Yale University Press, New Haven and London, 1999",
    "The careful, evidence-first study of which monuments really were set to the sun and moon.",
    "Yr astudiaeth ofalus, sy’n rhoi’r dystiolaeth yn gyntaf, o ba henebion a osodwyd go iawn at yr haul a’r lleuad."),
   (_B, "Norman Lockyer", "Stonehenge and Other British Stone Monuments Astronomically Considered", "Macmillan, London, 1906; second edition 1909",
    "The first great attempt to read the stones by the sun, free to read online.",
    "Yr ymgais fawr gyntaf i ddarllen y meini wrth yr haul, am ddim i’w ddarllen ar-lein.", "https://www.gutenberg.org/ebooks/62342"),
   (_B, "Alexander Thom", "Megalithic Sites in Britain", "Clarendon Press, Oxford, 1967",
    "Thom’s surveys of the stone circles, with his theories of the megalithic yard and the moon.",
    "Arolygon Thom o’r cylchoedd cerrig, gyda’i ddamcaniaethau am yr iard fegalithig a’r lleuad."),
   (_B, "Frances Lynch", "Prehistoric Anglesey", "Anglesey Antiquarian Society, second edition 1991",
    "The standard guide to Bryn Celli Ddu, Barclodiad y Gawres and the other monuments of Môn.",
    "Y prif arweinlyfr i Fryn Celli Ddu, Barclodiad y Gawres a henebion eraill Môn."),
   (_W, "Cadw", "Bryn Celli Ddu Burial Chamber", "cadw.gov.wales",
    "Visiting the tomb, and its events around midsummer.", "Ymweld â’r beddrod, a’i ddigwyddiadau tua chanol haf.",
    "https://cadw.gov.wales/visit/places-to-visit/bryn-celli-ddu-burial-chamber"),
   (_W, "English Heritage", "Celestial Stonehenge", "english-heritage.org.uk",
    "How Stonehenge is set to the midsummer sunrise and the midwinter sunset.",
    "Sut mae Côr y Cewri wedi’i osod at godiad haul canol haf a machlud haul canol gaeaf.",
    "https://www.english-heritage.org.uk/visit/places/stonehenge/things-to-do/stone-circle/celestial-stonehenge/"),
 ]),
}

# ---------------------------------------------------------------- new sources beside the claims (added to cites.py)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("sn-burrow-pps", "Burrow, Proceedings of the Prehistoric Society", "Burrow, Proceedings of the Prehistoric Society",
         "Bryn Celli Ddu passage tomb, Anglesey: alignment, construction, date and ritual",
         "Steve Burrow, Proceedings of the Prehistoric Society", "Steve Burrow, Proceedings of the Prehistoric Society",
         "The tomb is aligned on the midsummer sunrise, an idea first put forward over a century ago by the astronomer Sir Norman Lockyer; from the alignment, Hemp’s archive and radiocarbon dating, a two-phase model shows the tomb to have been built between 3074 and 2956 cal BC.",
         "Mae’r beddrod wedi’i osod at godiad haul canol haf, syniad a gynigiwyd gyntaf dros ganrif yn ôl gan y seryddwr Syr Norman Lockyer; o’r aliniad, archif Hemp a dyddio radiocarbon, mae model dau gyfnod yn dangos i’r beddrod gael ei godi rhwng 3074 a 2956 CC.",
         url="https://www.cambridge.org/core/journals/proceedings-of-the-prehistoric-society/article/bryn-celli-ddu-passage-tomb-anglesey-alignment-construction-date-and-ritual/6A95DFB4ED16F57FFCC6501466424DF1"),
    _src("sn-lockyer", "Lockyer, 1906", "Lockyer, 1906", "Stonehenge and Other British Stone Monuments Astronomically Considered",
         "Sir Norman Lockyer, Macmillan, 1906 (second edition 1909)", "Syr Norman Lockyer, Macmillan, 1906 (ail argraffiad 1909)",
         "The astronomer’s study of Stonehenge, the stone circles of Cornwall and other monuments, read as set out to the sunrise at midsummer and on the May and November feast days.",
         "Astudiaeth y seryddwr o Gôr y Cewri, cylchoedd cerrig Cernyw a henebion eraill, wedi’u darllen fel rhai a osodwyd at godiad yr haul ganol haf ac ar wyliau Calan Mai a Chalan Gaeaf.",
         url="https://www.gutenberg.org/ebooks/62342"),
    _src("sn-thom", "Thom, 1967", "Thom, 1967", "Megalithic Sites in Britain", "Alexander Thom, Clarendon Press, Oxford, 1967",
         "Alexander Thom, Clarendon Press, Rhydychen, 1967",
         "Surveys of hundreds of stone circles and rows across Britain, with Thom’s theories of a standard “megalithic yard” and of lines to the sun and the moon.",
         "Arolygon o gannoedd o gylchoedd a rhesi cerrig ar draws Prydain, gyda damcaniaethau Thom am “iard fegalithig” safonol ac am linellau at yr haul a’r lleuad."),
    _src("sn-ruggles", "Ruggles, 1997 and 1999", "Ruggles, 1997 a 1999", "“Whose equinox?”, and Astronomy in Prehistoric Britain and Ireland",
         "Clive Ruggles, Archaeoastronomy (1997); Yale University Press (1999)", "Clive Ruggles, Archaeoastronomy (1997); Yale University Press (1999)",
         "Ruggles asks whether anything like our idea of the equinox mattered to the people of prehistory, and is cautious about every alignment except those to the summer and winter solstices.",
         "Mae Ruggles yn gofyn a oedd unrhyw beth tebyg i’n syniad ni o’r cyhydnos yn bwysig i bobl cynhanes, ac mae’n ofalus am bob aliniad ac eithrio’r rhai at heuldro’r haf a’r gaeaf."),
    _src("sn-eh-celestial", "English Heritage", "English Heritage", "Celestial Stonehenge", "English Heritage", "English Heritage",
         "Standing in the circle on midsummer morning you would see the sun rise just to the left of the Heel Stone; the axis also points the other way to the midwinter sunset; it is thought that midwinter, rather than midsummer, may have been the more important time for the builders, who feasted at Durrington Walls at midwinter.",
         "O sefyll yn y cylch ar fore canol haf byddech yn gweld yr haul yn codi ychydig i’r chwith o’r Maen Sawdl; mae’r echel hefyd yn pwyntio’r ffordd arall at fachlud haul canol gaeaf; credir efallai mai canol gaeaf, yn hytrach na chanol haf, oedd yr adeg bwysicaf i’r adeiladwyr, a fu’n gwledda yn Durrington Walls ganol gaeaf.",
         url="https://www.english-heritage.org.uk/visit/places/stonehenge/things-to-do/stone-circle/celestial-stonehenge/"),
    _src("sn-he-astro", "Historic England", "Historic England", "Astronomical research at Stonehenge", "Historic England", "Historic England",
         "From a fixed point the solstice suns always rise or set at the same points in the landscape, and the architecture of Stonehenge was designed to show them; in 1720 the antiquary William Stukeley first noticed that the monument related to the sun.",
         "O fan sefydlog mae haul yr heuldro bob amser yn codi neu’n machlud yn yr un mannau yn y tirlun, a chynlluniwyd pensaernïaeth Côr y Cewri i’w dangos; yn 1720 sylwodd yr hynafiaethydd William Stukeley gyntaf fod yr heneb yn perthyn i’r haul.",
         url="https://historicengland.org.uk/whats-new/research/astronomical-research-at-stonehenge/"),
    _src("sn-darvill", "Darvill, Antiquity, 2022", "Darvill, Antiquity, 2022", "Mythical rings? Waun Mawn and Stonehenge Stage 1",
         "Timothy Darvill, Antiquity 96 (390), 2022, pp. 1515–1529", "Timothy Darvill, Antiquity 96 (390), 2022, tt. 1515–1529",
         "Darvill argues that Waun Mawn is a series of smaller stone settings, typical of the ceremonial sites of south-west Wales (Dyfed), and that a Welsh ‘source circle’ for Stonehenge cannot be ruled out but is not supported by the present evidence; Parker Pearson’s team replied in the same issue.",
         "Dadleua Darvill fod Waun Mawn yn gyfres o drefniadau cerrig llai, nodweddiadol o safleoedd seremonïol de-orllewin Cymru (Dyfed), ac na ellir diystyru ‘cylch tarddiad’ Cymreig i Gôr y Cewri ond nad yw’r dystiolaeth bresennol yn ei gefnogi; atebodd tîm Parker Pearson yn yr un rhifyn.",
         url="https://staffprofiles.bournemouth.ac.uk/display/journal-article/363552"),
    _src("sn-pcnp-gorsfawr", "Pembrokeshire Coast National Park", "Parc Cenedlaethol Arfordir Penfro", "Gors Fawr",
         "Pembrokeshire Coast National Park Authority", "Awdurdod Parc Cenedlaethol Arfordir Penfro",
         "A ring of sixteen stones, about 22 metres across, on the common at Mynachlog-ddu, with two taller stones standing apart to the north-east; one theory is that these two stones pointed to the rising of the sun and the moon over the Preseli ridge on key days of the year, such as the midwinter and summer solstices.",
         "Cylch o un ar bymtheg o feini, tua 22 metr ar draws, ar y comin ym Mynachlog-ddu, gyda dau faen talach yn sefyll ar wahân i’r gogledd-ddwyrain; un ddamcaniaeth yw bod y ddau faen hyn yn pwyntio at godiad yr haul a’r lleuad dros grib y Preseli ar ddyddiau allweddol y flwyddyn, megis heuldro’r gaeaf a’r haf.",
         url="https://www.pembrokeshirecoast.wales/about-the-national-park/archaeology/gors-fawr/"),
    _src("sn-museum-gorsedd", "Amgueddfa Cymru", "Amgueddfa Cymru", "‘Our own pageantry and peacockry’: the Gorsedd of the Bards",
         "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "The first Gorsedd was held on midsummer’s day, 21 June 1792, on Primrose Hill, London; a second Gorsedd was held on 22 September, which the Morning Chronicle called the autumnal equinox and “a Solemn Bardic Day”.",
         "Cynhaliwyd yr Orsedd gyntaf ar ddydd canol haf, 21 Mehefin 1792, ar Fryn y Briallu, Llundain; cynhaliwyd ail Orsedd ar 22 Medi, a alwyd gan y Morning Chronicle yn gyhydnos yr hydref ac yn “a Solemn Bardic Day”.",
         url="https://museum.wales/blog/1139/Our-own-pageantry-and-peacockry-the-Gorsedd-of-the-Bards/"),
    _src("sn-iolo-ode", "Iolo Morganwg and the Romantic Tradition in Wales", "Iolo Morganwg a’r Traddodiad Rhamantaidd yng Nghymru",
         "Ode on the Mythology of the Ancient British Bards", "University of Wales", "Prifysgol Cymru",
         "Iolo’s ode, recited on Primrose Hill at a meeting of British Bards on the summer solstice of 1792, and ratified at the autumnal equinox and the winter solstice that followed.",
         "Awdl Iolo, a adroddwyd ar Fryn y Briallu mewn cyfarfod o Feirdd Ynys Prydain ar heuldro’r haf 1792, ac a gadarnhawyd yng nghyhydnos yr hydref a heuldro’r gaeaf a ddilynodd.",
         url="https://iolomorganwg.cymru.ac.uk/cerdd-odeonmythology.php?lang=en"),
    _src("sn-powell", "Powell, 1993", "Powell, 1993", "Orientations of Neolithic Chambered Tombs in Glamorgan and Gwent, South Wales",
         "Martin J. Powell, 1993 (with later notes)", "Martin J. Powell, 1993 (gyda nodiadau diweddarach)",
         "A survey of eleven chambered tombs, with compass bearings, horizon heights from the Ordnance Survey and the parts of the sky they faced in the fourth millennium BC: six face sunrise points, most near the spring and autumn; Parc Cwm may face the moon; the western half of the horizon was avoided; star matches at Tinkinswood (Altair), Maes y Felin (Antares) and Nicholaston (Deneb) are judged unlikely targets, and four tombs, Maen Ceti among them, have no target found.",
         "Arolwg o un ar ddeg o siambrau claddu, gyda chyfeiriadau cwmpawd, uchder y gorwel o’r Arolwg Ordnans a’r rhannau o’r awyr yr oeddent yn eu hwynebu yn y pedwerydd mileniwm CC: mae chwech yn wynebu mannau codiad haul, y rhan fwyaf yn agos at y gwanwyn a’r hydref; efallai fod Parc Cwm yn wynebu’r lleuad; osgowyd hanner gorllewinol y gorwel; barnwyd bod y sêr sy’n cyfateb yn Tinkinswood (Altair), Maes y Felin (Antares) a Nicholaston (Deneb) yn annhebygol, ac ni chafwyd nod i bedwar beddrod, Maen Ceti yn eu plith.",
         url="https://www.aenigmatis.com/archaeoastronomy/neolithic-tombs/south-wales.htm"),
    _src("sn-manorbier", "The Cygnus Enigma at Manorbier", "The Cygnus Enigma at Manorbier",
         "The Cygnus Enigma at Manorbier: an investigation of a monument complex in coastal south Wales",
         "BA dissertation, shared on Academia.edu", "Traethawd BA, a rannwyd ar Academia.edu",
         "Links two groups of Early Bronze Age round mounds near Manorbier to the midwinter transit of the star Deneb, in the Swan, and offers it as a question for further study.",
         "Mae’n cysylltu dau grŵp o dwmpathau crwn o’r Oes Efydd Gynnar ger Maenorbŷr â thaith ganol gaeaf y seren Deneb, yn yr Alarch, ac yn ei gynnig fel cwestiwn i’w astudio ymhellach.",
         url="https://www.academia.edu/10830622/First_BA_Dissertation_The_Cygnus_Enigma_at_Manorbier_an_investigation_of_a_monument_complex_in_coastal_south_Wales"),
    # The Tripod page (treasure1.tripod.com/starmounds.html) is gone (no such website, audit 21 Dec 2026): the same theory
    # in the proponents' own book-length PDF, section 15 (Ifan, 21 Dec 2026). Cited as their theory only.
    _src("sn-starmounds", "Wilson and Blackett: the Star Map Mounds", "Wilson a Blackett: Twmpathau Map y Sêr", "Exposing the Falsification of British and Welsh History, section 15: The Star Map Mounds",
         "Alan Wilson and Baram Blackett, putting forward their theory (PDF, rts.earth)", "Alan Wilson a Baram Blackett, yn cynnig eu damcaniaeth (PDF, rts.earth)",
         "The authors put forward the theory that the great earth mounds of south-east Wales (Gwent and Morgannwg), over about fifty miles east to west and thirty-five north to south, match the major stars, with three mounds on Garth Mountain standing for Orion’s Belt; no survey figures are given.",
         "Mae’r awduron yn cynnig y ddamcaniaeth fod twmpathau pridd mawr de-ddwyrain Cymru (Gwent a Morgannwg), dros tua hanner can milltir o’r dwyrain i’r gorllewin a thri deg pump o’r gogledd i’r de, yn cyfateb i’r prif sêr, gyda thri thwmpath ar Fynydd y Garth yn sefyll dros Wregys Orion; ni roddir ffigurau arolwg.",
         url="https://www.rts.earth/wp-content/uploads/2020/02/Exposing-Falsification-British-Welsh-History.pdf#page=41"),
    _src("sn-ruggles-ba", "Ruggles, British Academy, 1997", "Ruggles, Yr Academi Brydeinig, 1997", "Astronomy and Stonehenge",
         "Clive Ruggles, Proceedings of the British Academy 92, pp. 203–229", "Clive Ruggles, Proceedings of the British Academy 92, tt. 203–229",
         "Meaningful results about the alignments of ancient monuments come only from studying a large group of monuments of similar design together and testing them with statistics, since among so many possible targets some lines will be found by chance.",
         "Dim ond drwy astudio grŵp mawr o henebion o’r un cynllun gyda’i gilydd a’u profi ag ystadegau y ceir canlyniadau ystyrlon am aliniadau henebion hynafol, gan y ceir rhai llinellau drwy hap ymhlith cymaint o nodau posibl.",
         url="https://www.thebritishacademy.ac.uk/documents/3920/92p203.pdf"),
    _src("sn-ruggles-1999", "Ruggles, 1999", "Ruggles, 1999", "Astronomy in Prehistoric Britain and Ireland",
         "Clive Ruggles, Yale University Press, 1999", "Clive Ruggles, Yale University Press, 1999",
         "Explains how the rising and setting places of the stars drift slowly along the horizon over the centuries, so that any star line must be tested against the date a monument was built.",
         "Mae’n egluro sut mae mannau codi a machlud y sêr yn symud yn araf ar hyd y gorwel dros y canrifoedd, fel bod rhaid profi unrhyw linell at seren yn erbyn y dyddiad y codwyd heneb."),
])
