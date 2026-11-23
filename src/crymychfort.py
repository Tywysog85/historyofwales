# The Roman fort near Crymych and the camp of Macsen Wledig: the long read on the Roman auxiliary fort that Dr Mark
# Merrony (University of Oxford) found beside Crymych in 2024, about 3.5 km south-west of Frenni Fawr, and its link with
# the camp of Macsen on Frenni Fawr in Breuddwyd Macsen Wledig (story-crymych-fort.html, at /en/long-reads/crymych-fort
# and /cy/erthyglau/y-gaer-rufeinig-ger-crymych: CY_NAMES in src/routes.py), its pictures, sources and reading list.
# Asked for by Ifan on 19 November 2026 (with Merrony's article in The Conversation and a summary written by an AI);
# written the same night.
#
# Fact check of the pasted summary (sources in CITES below):
#  - Size: about 185 by 155 metres (Irish Times, 2 August 2024), not 180 by 150; that is nearly three hectares.
#  - Garrison: about 500 (Countryfile, 2024). Some later reports (October 2026) say up to 1,000; the page keeps 500.
#  - Found on satellite pictures in 2024 (Wolfson College news, September 2024). Trial digs March and July 2025, a
#    geophysical survey in autumn 2025, then five trenches "in early September" (Merrony). The page gives no year for
#    the five trenches, as the reports differ on it.
#  - Structures: the three central trenches were placed where the headquarters, commander's house and granaries should
#    be; finds were clay floors with stone slabs, a granary-type clay floor, the rampart base, much pottery, a kiln with
#    Roman tile, a track with wheel ruts; a leat enters the fort in a masonry channel (still to be dug).
#  - Small finds: lead spindle whorl, iron stylus, woodworking axe, gaming counter, one third-century coin and two
#    later fourth-century coins. "Ceramic roof tiles" = the tile in the kiln. All confirmed.
#  - The Dream: Lady Charlotte Guest printed the hill as "Brevi Vawr" and the camp as "Cadeir Maxen" (our library copy);
#    the hill is read today as Y Frenni Fawr, as Merrony does. The Dream does not say "during a hunt from Rome": the
#    emperor goes to hunt at Carmarthen.
#  - Frontinus AD 74–78 is Merrony's dating ("probably"), given as his view. The Maximus link is given as his reading;
#    the page says plainly that two coins cannot prove Macsen himself was there, but tells it proudly.
#  - The Conversation itself could not be fetched from the cloud (blocked); its facts were checked through the
#    Nation.Cymru republication already cited on the site and other reports found by web search.

from crymychfort_en import P as _EN
from crymychfort_cy import P as _CY
from refs import P as _O, B as _B, W as _W

_C = "https://creativecommons.org/"
_CC0 = ("CC0", _C + "publicdomain/zero/1.0/")
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "white": _f("Llyfr Gwyn Rhydderch f. 45 r. Beginning of Macsen Wledig.png", "The scribes of the White Book", _CC0,
                "The opening of the Dream of Macsen Wledig in the White Book of Rhydderch, folio 45r: “Maxen Wledic oed amherawdyr yn Rufein...”",
                "Dechrau Breuddwyd Macsen Wledig yn Llyfr Gwyn Rhydderch, ffolio 45r: “Maxen Wledic oed amherawdyr yn Rufein...”", 867, 762),
    "solidus": _f("Gold Solidus of Magnus Maximus.jpg", "American Numismatic Society", _CC0,
                  "A gold solidus of Magnus Maximus, Macsen Wledig, emperor of the West from 383 to 388",
                  "Solidus aur Magnus Maximus, Macsen Wledig, ymerawdwr y Gorllewin o 383 hyd 388", 2681, 2574),
    "gaer": _f("Y Gaer Brecon HenSne 10 west gate.JPG", "PicturePrince", _SA4,
               "The west gate of Y Gaer near Brecon, a Roman fort of the same years as Crymych: the forts of Wales shared one plan, the shape of a playing card",
               "Porth gorllewinol Y Gaer ger Aberhonddu, caer Rufeinig o’r un cyfnod â Chrymych: rhannai caerau Cymru un cynllun, ffurf cerdyn chwarae", 2160, 1620),
    "granary": _f("Granary ruins at Housesteads Roman Fort - geograph.org.uk - 3100442.jpg", "Neil Theasby", _SA2,
                  "The granaries of the Roman fort at Housesteads on Hadrian’s Wall: the Crymych granary had a clay floor of the same kind of building",
                  "Ysguboriau’r gaer Rufeinig yn Housesteads ar Fur Hadrian: roedd gan ysgubor Crymych lawr clai o’r un math o adeilad", 4608, 3072),
    "stylus": _f("Bronze stylus MET DP20678.jpg", "Metropolitan Museum of Art", _CC0,
                 "A Roman stylus, in the Metropolitan Museum of Art: one end wrote on wax, the other smoothed it out. The one from Crymych is of iron",
                 "Pin ysgrifennu Rhufeinig, yn Amgueddfa Gelf Metropolitan: ysgrifennai un pen ar gŵyr, a llyfnhâi’r llall ef. Un haearn yw’r un o Grymych", 1968, 1632),
    "frontinus": _f("Sextus Iulius Frontinus 1788 (cropped).jpg", "Unknown artist, 1788", _PD,
                    "Sextus Julius Frontinus, governor of Britain about AD 74–78, in a picture of 1788",
                    "Sextus Julius Frontinus, llywodraethwr Prydain tua 74–78 OC, mewn llun o 1788", 341, 336),
    "frenni": _f("Frenni Fawr from the southeast - geograph.org.uk - 191718.jpg", "Nigel Davies", _SA2,
                 "Frenni Fawr from the south-east: the Dream of Macsen Wledig places the emperor’s camp, Cadair Facsen, on its top",
                 "Frenni Fawr o’r de-ddwyrain: mae Breuddwyd Macsen Wledig yn gosod gwersyll yr ymerawdwr, Cadair Facsen, ar ei chopa", 640, 480),
    "segontium": _f("Segontium Roman Fort - geograph.org.uk - 1287434.jpg", "JThomas", _SA2,
                    "Segontium above Caernarfon, the stronghold in Arfon where the Dream has Macsen find Elen",
                    "Segontium uwchben Caernarfon, y gaer yn Arfon lle mae’r Breuddwyd yn rhoi i Facsen gael hyd i Elen", 640, 480),
}
# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): the Preseli hills.
TOP = "Preseli Hills H2a.jpg"
TOP_CREDIT = ("Helge Klaus Rieder", "CC0", _CC0[1],
              "The Preseli hills in the north of Pembrokeshire: Frenni Fawr stands at their eastern end, above Crymych",
              "Bryniau’r Preseli yng ngogledd Sir Benfro: saif Frenni Fawr yn eu pen dwyreiniol, uwchben Crymych")

STORY = dict(id="crymych-fort", era="roman", art="roman", mins=10, figs=FIGS,
  people=["macsen-wledig", "elen-luyddog"],
  places=["segontium"],
  events=["Macsen Wledig", "Sarn Helen"],
  links=[("story-macsen.html", "Macsen Wledig: the emperor from Britain and the birth of Wales", "Macsen Wledig: yr ymerawdwr o Brydain a geni Cymru"),
         ("legend-macsen.html", "The Dream of Macsen Wledig, the text itself", "Breuddwyd Macsen Wledig, y testun ei hun"),
         ("mabinogi-macsen.html", "A guide to the Dream of Macsen Wledig", "Canllaw i Freuddwyd Macsen Wledig"),
         ("story-wales-against-rome.html", "How Wales stood against Rome", "Sut y safodd Cymru yn erbyn Rhufain"),
         ("person-macsen-wledig.html", "Macsen Wledig", "Macsen Wledig"),
         ("town-crymych.html", "Crymych", "Crymych"),
         ("place-segontium.html", "Segontium, the fort above Caernarfon", "Segontium, y gaer uwchben Caernarfon")],
  en="The Roman fort near Crymych and the camp of Macsen Wledig",
  cy="Y gaer Rufeinig ger Crymych a gwersyll Macsen Wledig",
  sumEn="In 2024 an Oxford archaeologist found a Roman fort beside Crymych, a short ride from Frenni Fawr, where the Dream of Macsen Wledig places the emperor’s camp. Granaries, a stylus, a kiln, a leat, and coins from Macsen’s own years.",
  sumCy="Yn 2024 cafodd archaeolegydd o Rydychen gaer Rufeinig ger Crymych, daith fer o Frenni Fawr, lle mae Breuddwyd Macsen Wledig yn gosod gwersyll yr ymerawdwr. Ysguboriau, pin ysgrifennu, odyn, ffrwd, a darnau arian o flynyddoedd Macsen ei hun.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
REFS = {
 "crymych-fort": dict(dwb=["macsen-wledig"], items=[
   (_W, "Mark Merrony", "I discovered a Roman fort in Wales – it may hold the key to the ancient Welsh legend of Macsen Wledig", "The Conversation, October 2026",
    "The archaeologist who found the fort tells the story of the find, the digs and the Dream in his own words.",
    "Yr archaeolegydd a ddaeth o hyd i’r gaer yn adrodd hanes y darganfod, y cloddio a’r Breuddwyd yn ei eiriau ei hun.",
    "https://theconversation.com/i-discovered-a-roman-fort-in-wales-it-may-hold-the-key-to-the-ancient-welsh-legend-of-macsen-wledig-294506"),
   (_O, "Lady Charlotte Guest (trans.)", "The Dream of Maxen Wledig, in The Mabinogion", "London, 1849; text at maryjones.us",
    "The Dream in Lady Charlotte’s English, with the hunt from Carmarthen and Cadeir Maxen.",
    "Y Breuddwyd yn Saesneg y Fonesig Charlotte, gyda’r hela o Gaerfyrddin a Chadair Facsen.",
    "https://maryjones.us/ctexts/macsen.html"),
   (_B, "Sioned Davies (trans.)", "The Mabinogion", "Oxford World’s Classics, 2007",
    "The modern English translation of the eleven texts, with notes.",
    "Y cyfieithiad Saesneg modern o’r un testun ar ddeg, gyda nodiadau."),
   (_O, "Tacitus", "The Life of Agricola", "translated by A. J. Church and W. J. Brodribb, 1877",
    "Chapter 17: Frontinus and the conquest of the Silures.",
    "Pennod 17: Frontinus a goresgyn y Silwriaid.",
    "https://sourcebooks.web.fordham.edu/ancient/tacitus-agricola.asp"),
   (_O, "Sextus Julius Frontinus", "The Aqueducts of Rome", "translated by C. E. Bennett, Loeb Classical Library, 1925",
    "The book of the governor who built the first forts of south-west Wales (Dyfed), written when he ran the waterworks of Rome.",
    "Llyfr y llywodraethwr a gododd gaerau cyntaf de-orllewin Cymru (Dyfed), a ysgrifennwyd pan oedd yn gyfrifol am ddŵr Rhufain.",
    "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Frontinus/De_Aquis/text*.html"),
   (_B, "Barry C. Burnham and Jeffrey L. Davies (eds)", "Roman Frontiers in Wales and the Marches", "Royal Commission on the Ancient and Historical Monuments of Wales, 2010",
    "The standard guide to every Roman fort and road in Wales known before Crymych.",
    "Y canllaw safonol i bob caer a ffordd Rufeinig yng Nghymru a oedd yn hysbys cyn Crymych."),
   (_B, "John Edward Lloyd", "A History of Wales from the Earliest Times to the Edwardian Conquest", "Longmans, Green, London, 1911",
    "Volume I, chapter IV: Maximus and the soldiers of Britain.",
    "Cyfrol I, pennod IV: Maximus a milwyr Prydain.",
    "https://archive.org/details/historyofwalesfr01lloyuoft"),
 ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("cf-merrony", "Merrony, The Conversation, 2026", "Merrony, The Conversation, 2026",
         "I discovered a Roman fort in Wales – it may hold the key to the ancient Welsh legend of Macsen Wledig",
         "Mark Merrony, Supernumerary Fellow, University of Oxford; The Conversation, October 2026 (also in Nation.Cymru)",
         "Mark Merrony, Cymrawd Uwchrifol, Prifysgol Rhydychen; The Conversation, Hydref 2026 (hefyd yn Nation.Cymru)",
         "Found in 2024 on satellite imagery while tracing the Roman roads, beside an almost certain Roman road near Crymych, a little over three kilometres from Frenni Fawr; trial digs in March and July 2025 (coins, a gaming counter, pottery, a spindle whorl); a geophysical survey in the autumn of 2025 placed two rectangular buildings in the centre; in early September five trenches: three across the principal buildings, one where a perimeter road should be, one on a track found by the survey; clay floors packed with thin stone slabs, a granary-type clay floor, the rampart base, many sherds, a kiln full of Roman tile, the track with wheel ruts; a lead spindle whorl, an iron stylus, a woodworking axe, a gaming counter, a third-century coin and two later fourth-century coins; a leat enters the south of the fort through a masonry channel; ‘a typical timber fort’, probably founded in the campaign of Frontinus, AD 74–78; he believes Magnus Maximus and his troops used it, and links it with the camp on Frenni Fawr in the Dream of Macsen Wledig.",
         "Fe’i cafwyd yn 2024 ar luniau lloeren wrth olrhain y ffyrdd Rhufeinig, ger ffordd Rufeinig bron yn sicr ger Crymych, ychydig dros dri chilometr o Frenni Fawr; cloddio prawf ym Mawrth a Gorffennaf 2025 (darnau arian, cownter chwarae, crochenwaith, troellen werthyd); gosododd arolwg geoffisegol yn hydref 2025 ddau adeilad petryal yn y canol; ddechrau Medi pum ffos: tair ar draws y prif adeiladau, un lle dylai ffordd berimedr fod, un ar lwybr a gafwyd gan yr arolwg; lloriau clai â llechi tenau, llawr clai fel mewn ysgubor, sail y rhagfur, llawer o ddarnau crochenwaith, odyn yn llawn teils Rhufeinig, y llwybr â rhychau olwynion; troellen werthyd blwm, pin ysgrifennu haearn, bwyell saer, cownter chwarae, darn arian o’r drydedd ganrif a dau o ddiwedd y bedwaredd; daw ffrwd i dde’r gaer drwy sianel o waith maen; ‘caer bren nodweddiadol’, a sefydlwyd yn ôl pob tebyg yn ymgyrch Frontinus, 74–78 OC; cred ef fod Magnus Maximus a’i filwyr wedi ei defnyddio, a’i chysylltu â’r gwersyll ar Frenni Fawr ym Mreuddwyd Macsen Wledig.",
         url="https://theconversation.com/i-discovered-a-roman-fort-in-wales-it-may-hold-the-key-to-the-ancient-welsh-legend-of-macsen-wledig-294506"),
    _src("cf-irishtimes", "Irish Times, 2024", "Irish Times, 2024",
         "‘Humongous’ fort found in Wales",
         "The Irish Times, 2 August 2024", "The Irish Times, 2 Awst 2024",
         "Merrony spotted the field on satellite imagery; the fort measures about 185 by 155 metres; it suggests this part of Wales was considerably more militarised than thought; in form and scale it is like the only other Roman fort known in Pembrokeshire, excavated at Wiston near Haverfordwest in 2013; Merrony: ‘I now don’t think they were pro-Roman at all, but that the Romans were hitting the area with an iron fist.’",
         "Gwelodd Merrony y cae ar luniau lloeren; mae’r gaer tua 185 wrth 155 metr; awgryma fod y rhan hon o Gymru yn llawer mwy milwrol nag a dybid; o ran ffurf a maint mae fel yr unig gaer Rufeinig arall sy’n hysbys yn Sir Benfro, a gloddiwyd yn Cas-wis ger Hwlffordd yn 2013; Merrony: nid yw’n credu bellach eu bod o blaid Rhufain o gwbl, ond bod y Rhufeiniaid yn taro’r ardal â dwrn haearn.",
         url="https://www.irishtimes.com/history/2024/08/02/humongous-fort-found-in-wales-may-disprove-theory-of-celtic-roman-peace"),
    _src("cf-countryfile", "Countryfile, 2024", "Countryfile, 2024",
         "Giant Roman fort found beneath overgrown field in Wales",
         "BBC Countryfile Magazine, 2024", "Cylchgrawn BBC Countryfile, 2024",
         "Merrony estimates that the fort could have housed around 500 soldiers.",
         "Amcangyfrifa Merrony y gallai’r gaer fod wedi dal tua 500 o filwyr.",
         url="https://www.countryfile.com/news/giant-roman-fort-found"),
    _src("cf-wolfson", "Wolfson College, 2024", "Coleg Wolfson, 2024",
         "Wolfson Fellow discovers mega Roman fort in Wales",
         "Wolfson College, University of Oxford, news, 9 September 2024", "Coleg Wolfson, Prifysgol Rhydychen, newyddion, 9 Medi 2024",
         "The college’s own announcement of Dr Mark Merrony’s discovery of a large Roman fort in Pembrokeshire.",
         "Cyhoeddiad y coleg ei hun am ddarganfyddiad Dr Mark Merrony o gaer Rufeinig fawr yn Sir Benfro.",
         url="https://www.wolfson.ox.ac.uk/news/wolfson-fellow-discovers-mega-roman-fort-in-wales/"),
    _src("cf-currentarch", "Current Archaeology 419", "Current Archaeology 419",
         "Roman fort revealed in Pembrokeshire?",
         "Current Archaeology, issue 419, news", "Current Archaeology, rhifyn 419, newyddion",
         "Merrony was examining satellite imagery of the country around a straight road near Crymych, which he takes to be Roman, when he saw the outline of an auxiliary fort beside it.",
         "Roedd Merrony yn archwilio lluniau lloeren o’r wlad o gwmpas ffordd syth ger Crymych, a gymer ef yn Rhufeinig, pan welodd amlinell caer gynorthwyol wrth ei hochr.",
         url="https://the-past.com/current-archaeology/419/news/roman-fort-revealed-in-pembrokeshire/"),
    _src("cf-guest", "Guest, The Mabinogion", "Guest, Y Mabinogion",
         "The Dream of Maxen Wledig",
         "Lady Charlotte Guest (trans.), The Mabinogion, 1849; in the library of this site", "Y Fonesig Charlotte Guest (cyf.), The Mabinogion, 1849; yn llyfrgell y wefan hon",
         "Elen chose the highest castle at Arvon, then Caerlleon and Caermarthen; ‘And one day the emperor went to hunt at Caermarthen, and he came so far as the top of Brevi Vawr, and there the emperor pitched his tent. And that encamping place is called Cadeir Maxen, even to this day.’ Then Helen made high roads from one castle to another throughout the Island of Britain.",
         "Dewisodd Elen y gaer uchaf yn Arfon, yna Caerllion a Chaerfyrddin; ac un diwrnod aeth yr ymerawdwr i hela yng Nghaerfyrddin, a daeth hyd ben Brevi Vawr (Frenni Fawr), a chododd ei babell yno, a gelwir y gwersyll hwnnw yn Gadair Facsen hyd heddiw. Yna gwnaeth Elen briffyrdd o un gaer i’r llall drwy Ynys Prydain.",
         url="https://maryjones.us/ctexts/macsen.html"),
    _src("cf-frontinus-aqua", "Frontinus, Aqueducts 1", "Frontinus, Traphontydd 1",
         "The Aqueducts of Rome, book I, chapter 1",
         "Sextus Julius Frontinus, translated by C. E. Bennett (Loeb, 1925), at LacusCurtius", "Sextus Julius Frontinus, cyfieithiad C. E. Bennett (Loeb, 1925), ar LacusCurtius",
         "Frontinus writes that the emperor Nerva has entrusted to him the office of water commissioner (curator aquarum) of Rome, AD 97, and that he wrote the book to learn the business he had taken on.",
         "Ysgrifenna Frontinus fod yr ymerawdwr Nerva wedi ymddiried iddo swydd comisiynydd dŵr Rhufain (curator aquarum), 97 OC, ac iddo ysgrifennu’r llyfr i ddysgu’r gwaith a gymerodd arno.",
         url="https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Frontinus/De_Aquis/text*.html"),
])
