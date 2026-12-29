"""Six shorter castle pages (Ifan, 7 December 2026: one five-minute page for each "group C" castle). File b29:
Halkyn Castle (new place "halkyn-castle", the castellated house of 1824–1827), Hay Tump (new place "hay-tump", the
castle mound by St Mary's church; Hay Castle keeps its own page "hay-castle"), Hen Domen at Montgomery (new place
"hen-domen"; the stone castle keeps its page "montgomery-castle"), Hendy Castle (new place "hendy-castle", the Hendy
Earthwork by the Loughor in Llanedi), Lampeter Castle (new place "lampeter-castle", the mound in the old college grounds)
and Llandough Castle near Cowbridge (new place "llandough-castle"). Llancaiach Fawr was skipped: it already has the
place page "llancaiach-fawr" with a 1,500-word LONG in place_long_ancient_i.py. Same format as
src/place_long_castle_b01.py, written as (English, Cymraeg) pairs. None of the six had a place, LONG, GROW or ADD
entry before, so nothing old was taken out.

New sources, prefix cb29-, each opened and read on 9 December 2026: Cadw's full reports on scheduled monuments 726
(Hen Domen, MG013), 489 (Hen Domen Pre-Conquest Fields, MG170), 174 (Castle Mound near Swan Hotel, Hay, BR077), 3580
(Lampeter Castle Mound, CD110), 432 (Hendy Earthwork, CM097), 171 (Llandough Castle, Remains of Hall, GM337) and 328
(Moel y Gaer Camp, FL011); Cadw listed-building reports 17792 and 26200 (Halkyn Castle and its gates), 13408, 13421,
15764 and 13152 (Llandough Castle, its gatehouse, walls and church) and 10431 (St David's College, Lampeter); RCAHMW,
Inventory of the County of Montgomery (1911); J. E. Lloyd, A History of Wales (1911), vols. I and II; Brut y
Tywysogion, ed. Williams ab Ithel (1860); Samuel Lewis, A Topographical Dictionary of Wales (1849, British History
Online: Halkin, Hay, Lampeter, Llandough, Llanedy); Thomas Pennant, Tours in Wales, vol. I (1883 edition); John Leland,
Itinerary in Wales, ed. Toulmin Smith (1906); Theophilus Jones, History of Brecknockshire, vol. II (1909 edition);
Alfred Watkins, Early British Trackways (1922); Gerald of Wales, The Itinerary through Wales (Everyman edition); Nixon
Oliver's "Hendomen" pages on history.powys.org.uk. Older keys reused for what their notes say (g02-, g05-, cb09-,
cb14-, w3a-, uni-lam-, pr-, wd-, rr-, ley-).
Left out for want of a source that could be opened here: the Royal Commission's Glamorgan inventory and H. M. Thomas's
1989 Morgannwg paper on Llandough; the Barker and Higham reports on Hen Domen; anything on who raised the Hendy
earthwork or Hay Tump. Hendy is known from one Cadw record, so its page tells the story of its commote around it.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="
_PWY = "https://history.powys.org.uk/history/montgom/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_BRUT = ("Brut y Tywysogion, ed. John Williams ab Ithel (London: Longman, 1860); Internet Archive",
         "Brut y Tywysogion, gol. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive")
_PEN = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
        "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive")
_LEL = ("John Leland, ed. Lucy Toulmin Smith (London: George Bell, 1906); Internet Archive",
        "John Leland, gol. Lucy Toulmin Smith (Llundain: George Bell, 1906); Internet Archive")
_OLIVER = ("Nixon Oliver, history.powys.org.uk (Powys County Council)", "Nixon Oliver, history.powys.org.uk (Cyngor Sir Powys)")

# ---------- Hen Domen ----------
_s("cb29-cadw-hendomen", "Cadw", "Cadw", "Hen Domen Mound & Bailey Castle: Scheduled Monument Full Report (MG013)", *_CADW,
   "A motte and bailey castle in the community of Montgomery, Powys: a large mound of soil (the motte) with one or more "
   "embanked enclosures (the bailey), which could be strengthened with palisades and a tower on the motte; of national "
   "importance, well preserved, and expected to hold evidence of its date, building and use.",
   "Castell mwnt a beili yng nghymuned Trefaldwyn, Powys: twmpath mawr o bridd (y mwnt) gydag un neu ragor o glostiroedd "
   "â chloddiau (y beili), y gellid eu cryfhau â phalisadau a thŵr ar y mwnt; o bwys cenedlaethol, wedi’i gadw’n dda, a "
   "disgwylir iddo gadw tystiolaeth o’i ddyddiad, ei adeiladu a’i ddefnydd.",
   _SAM + "726")
_s("cb29-cadw-hdfields", "Cadw", "Cadw", "Hen Domen Pre-Conquest Fields: Scheduled Monument Full Report (MG170)", *_CADW,
   "The remains of a field system beside Hen Domen, in the community of Montgomery, listed under the early medieval "
   "period; some ridge and furrow is visible; scheduled for its potential to tell of early farming and settlement.",
   "Olion system caeau ger Hen Domen, yng nghymuned Trefaldwyn, a restrir o dan y cyfnod canoloesol cynnar; mae peth "
   "cefnen a rhych i’w gweld; fe’i cofrestrwyd am yr hyn a all ei ddweud am ffermio ac anheddu cynnar.",
   _SAM + "489")
_s("cb29-rcahmw-hendomen", "RCAHMW, Montgomery (1911)", "RCAHMW, Trefaldwyn (1911)",
   "An Inventory of the Ancient Monuments in Wales and Monmouthshire, I: County of Montgomery, p. 157, no. 803: Hen Domen",
   "Royal Commission on Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1911); Internet Archive",
   "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1911); Internet Archive",
   "An earthen mound-and-bailey castle about one mile north-north-west of Montgomery, with a wide prospect of the vales of "
   "the Severn to the north and west and of Chirbury to the east; the mound rises about 30 feet, its flat summit 22 feet "
   "across; the inner court is about one-third of an acre, with a rampart and ditch; a second deep fosse and rampart "
   "encircle the whole; G. T. Clark’s plan in Montgomeryshire Collections, 1887; visited 24 June 1909.",
   "Castell mwnt a beili pridd tua milltir i’r gogledd-gogledd-orllewin o Drefaldwyn, gyda golwg eang dros ddyffrynnoedd "
   "Hafren i’r gogledd a’r gorllewin a Chirbury i’r dwyrain; mae’r twmpath yn codi tua 30 troedfedd, a’i gopa gwastad yn 22 "
   "troedfedd ar draws; mae’r cwrt mewnol tua thraean erw, gyda rhagfur a ffos; mae ail ffos ddofn a rhagfur yn amgylchynu’r "
   "cyfan; cynllun G. T. Clark yn Montgomeryshire Collections, 1887; ymwelwyd 24 Mehefin 1909.",
   _AO + "inventoryofancie00roya")
_s("cb29-powys-hendomen1", "history.powys.org.uk", "history.powys.org.uk", "Hendomen 1: the Motte and Bailey Castle at Montgomery", *_OLIVER,
   "The site stands beside the narrow lane linking the B4385 and B4388 out of Montgomery; Offa’s Dyke runs a little to the "
   "east, here the boundary between Shropshire and Montgomeryshire and between England and Wales; Domesday describes the "
   "area as ‘a hunting ground in the wilderness’ held by three thanes, Sennar, Oslac and Azor; Roger de Montgomery, made "
   "Earl of Shrewsbury (and of Arundel) by William the Conqueror, built his timber castle here some time after 1070 as a "
   "forward outpost from Shrewsbury; some dozen smaller mottes remain between Shrewsbury and Montgomery.",
   "Saif y safle wrth y lôn gul rhwng y B4385 a’r B4388 allan o Drefaldwyn; mae Clawdd Offa ychydig i’r dwyrain, yma’n ffin "
   "rhwng Swydd Amwythig a Sir Drefaldwyn a rhwng Lloegr a Chymru; disgrifia Domesday y fro fel ‘tir hela yn y diffeithwch’ "
   "a ddelid gan dri thegn, Sennar, Oslac ac Azor; cododd Roger de Montgomery, a wnaed yn Iarll Amwythig (ac Arundel) gan "
   "Wilym Goncwerwr, ei gastell pren yma rywbryd wedi 1070 yn allbost blaen o Amwythig; erys rhyw ddwsin o fwntiau llai "
   "rhwng Amwythig a Threfaldwyn.",
   _PWY + "domen1.html")
_s("cb29-powys-hendomen3", "history.powys.org.uk", "history.powys.org.uk", "Hendomen 3: the occupation of Hendomen", *_OLIVER,
   "Excavations began in 1960 and went on for some 30 years, the longest on-going dig in the country, led by Philip Barker "
   "and Robert Higham, mostly in the summers, ending in the early 1990s for lack of funding; Roger died in July 1094 and was "
   "buried in his abbey at Shrewsbury; in 1095, with his son Hugh holding the motte, the Welsh attacked and the garrison "
   "was massacred; another son (printed ‘Roger of Belleme’) revolted against Henry I, lost his lands and, the page says, was kept prisoner in France from "
   "1102 until his death; the de Boulers then held the motte until 1207, after which the land reverted to the crown.",
   "Dechreuodd y cloddio yn 1960 a pharhau am ryw 30 mlynedd, y cloddio hwyaf yn y wlad, dan Philip Barker a Robert "
   "Higham, yn yr hafau gan amlaf, gan ddod i ben yn gynnar yn y 1990au am nad oedd arian; bu farw Roger ym mis Gorffennaf "
   "1094 a’i gladdu yn ei abaty yn Amwythig; yn 1095, a’i fab Hugh yn dal y mwnt, ymosododd y Cymry a lladdwyd y gwarchodlu; "
   "gwrthryfelodd mab arall (a argraffwyd ‘Roger of Belleme’) yn erbyn Harri I, collodd ei diroedd ac, medd y dudalen, fe’i cadwyd yn garcharor yn Ffrainc o 1102 hyd "
   "ei farw; daliodd teulu de Boulers y mwnt wedyn hyd 1207, ac yna aeth y tir yn ôl i’r goron.",
   _PWY + "domen3.html")
_s("cb29-powys-hendomen4", "history.powys.org.uk", "history.powys.org.uk", "Hendomen 4: aftermath and archaeology", *_OLIVER,
   "Baldwin de Boulers gave his name, in Welsh Maldwyn, to the new town of Montgomery and to the county; in 1215 the area "
   "was again in Welsh hands; in 1223 Henry III built a new castle of stone on a ‘craggy promontory’, slighted after the "
   "civil war in 1649; the old motte may have been held at the same time, for there was no view of Rhydwyman from new "
   "Montgomery; the church of St Nicholas was built 1223–1227; Barker and Higham’s reports were published by the Royal "
   "Archaeological Institute (1982) and as a summary report (1988).",
   "Rhoddodd Baldwin de Boulers ei enw, Maldwyn yn Gymraeg, i dref newydd Trefaldwyn ac i’r sir; yn 1215 roedd y fro yn "
   "nwylo’r Cymry eto; yn 1223 cododd Harri III gastell carreg newydd ar ‘bentir creigiog’, a’i ddymchwel wedi’r rhyfel "
   "cartref yn 1649; efallai y daliwyd yr hen fwnt yr un pryd, gan nad oedd golwg ar Rydwyman o’r Drefaldwyn newydd; "
   "codwyd eglwys Sant Nicolas 1223–1227; cyhoeddwyd adroddiadau Barker a Higham gan y Royal Archaeological Institute (1982) "
   "ac fel adroddiad cryno (1988).",
   _PWY + "domen4.html")
_s("cb29-lloyd-montgomery", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 389, 404–6, 415 (note), 494 (note 32) and 662: the castle of Montgomery", *_LLOYD,
   "Earl Roger restored Chirbury, the ecclesiastical centre of a wide region, and, not far off, in the border forest which three English thegns had used as a great "
   "chase, built a castle to which he gave the name of the family seat in Normandy (p. 389); in 1094 the men of South Wales fell upon the castles lately planted in Dyfed and Ceredigion and destroyed all save Pembroke and Rhydygors (pp. 404–5); in 1095 the capture of the "
   "border castle of Montgomery was the deed of daring which convinced Rufus that he must throw the power of the crown into "
   "the balance; his army entered North Wales in October, woodcutters clearing the thickets that gave cover to the Welsh, "
   "and the campaign did not close as planned (pp. 405–6); Earl Robert of Bellême fell in 1102, and was captured in 1112 (p. 415, note); Henry I gave Montgomery to Baldwin de Boilers before 1121, so "
   "that it took its Welsh name Castell Baldwyn; Tre Faldwyn, properly the vill, came into use later; in 1152 (Brut 1151) "
   "Llywelyn son of Madog slew Stephen son of Baldwin, lord of Montgomery (p. 494, n. 32); in September 1223, after "
   "Llywelyn’s siege of Builth was lifted, the royal host went north to Montgomery; it was resolved that this strategic "
   "point be taken by the crown and made a border stronghold of the first rank, and the walls of New Montgomery rose on "
   "the narrow ridge above the vale of Camlad; the stress in the rolls on ‘New’ Montgomery shows that the former castle "
   "and town stood elsewhere, probably at Hen Domen (p. 662 and n. 43).",
   "Adferodd yr Iarll Roger Chirbury, canolfan eglwysig bro eang, ac, nid nepell, yn y fforest ffin a ddefnyddiasai tri thegn o Saeson yn helfa fawr, "
   "cododd gastell a roes iddo enw sedd y teulu yn Normandi (t. 389); yn 1094 ymosododd gwŷr y De ar y cestyll a blannwyd yn ddiweddar yn Nyfed a Cheredigion a’u dinistrio i gyd ond Penfro a Rhyd-y-gors (tt. 404–5); yn 1095 cipio castell ffin Trefaldwyn oedd y weithred "
   "feiddgar a argyhoeddodd Gwilym Goch fod rhaid iddo daflu grym y goron i’r glorian; aeth ei fyddin i ogledd Cymru ym mis "
   "Hydref, a’r torwyr coed yn clirio’r drysni a roddai gysgod i’r Cymry, ac ni ddaeth yr ymgyrch i ben fel y bwriadwyd "
   "(tt. 405–6); syrthiodd yr Iarll Robert de Bellême yn 1102, a’i ddal yn 1112 (t. 415, nodyn); rhoddodd Harri I Drefaldwyn i Baldwin de Boilers cyn 1121, ac felly y cafodd ei enw Cymraeg, Castell "
   "Baldwyn; daeth Tre Faldwyn, sef y dref yn briodol, i arfer yn ddiweddarach; yn 1152 (Brut 1151) lladdodd Llywelyn fab "
   "Madog Stephen fab Baldwin, arglwydd Trefaldwyn (t. 494, n. 32); ym Medi 1223, wedi codi gwarchae Llywelyn ar "
   "Lanfair-ym-Muallt, aeth llu’r brenin i’r gogledd i Drefaldwyn; penderfynwyd y câi’r goron y lle strategol hwn a’i wneud "
   "yn amddiffynfa ffin o’r radd flaenaf, a chododd muriau’r Drefaldwyn Newydd ar y grib gul uwchben dyffryn Camlad; mae’r "
   "pwyslais yn y rholiau ar y Drefaldwyn ‘Newydd’ yn dangos bod yr hen gastell a’r dref yn rhywle arall, yn Hen Domen yn "
   "ôl pob tebyg (t. 662 a n. 43).",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb29-lloyd-rhydchwima", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 726 and 739–740: Rhyd Chwima, the ford of Montgomery", *_LLOYD,
   "On 25 June 1259 royal commissioners renewed the truce with Llywelyn ap Gruffudd at Rhyd Chwima, ‘the ford of "
   "Montgomery’, which witnessed so many compacts of the kind (p. 726); on 25 September 1267 Henry III and the legate "
   "Ottobon agreed terms at Shrewsbury, and on the 29th the prince of Wales did homage and swore fealty at Rhyd Chwima; "
   "the Treaty of Montgomery was a remarkable triumph for Llywelyn in the completeness with which it recognised his "
   "claims (pp. 739–740).",
   "Ar 25 Mehefin 1259 adnewyddodd comisiynwyr y brenin y cadoediad â Llywelyn ap Gruffudd yn Rhyd Chwima, ‘rhyd "
   "Trefaldwyn’, a welodd gynifer o gytundebau o’r fath (t. 726); ar 25 Medi 1267 cytunodd Harri III a’r llegad Ottobon "
   "ar delerau yn Amwythig, ac ar y 29ain gwnaeth tywysog Cymru wrogaeth a thyngu llw yn Rhyd Chwima; bu Cytundeb "
   "Trefaldwyn yn fuddugoliaeth ryfeddol i Lywelyn yn y modd cyflawn y cydnabu ei hawliau (tt. 739–740).",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb29-brut-1151", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 181: the year 1151", *_BRUT,
   "In the year 1151 Llywelyn, son of Madog, son of Maredudd, killed Stephen, son of Baldwin.",
   "Yn y flwyddyn 1151 lladdodd Llywelyn fab Madog fab Maredudd Stephen fab Baldwin.",
   _AO + "brutytywysogiono00cara")
_s("cb29-brut-1231", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 319: the year 1231", *_BRUT,
   "In 1231, after a dispute between Llywelyn son of Iorwerth and the king, Llywelyn burned the town and castle of Baldwin "
   "(Montgomery), Maes Hyfaidd (Radnor), the Gelli (Hay) and Aberhonddu (Brecon), and razed the castles to the ground; "
   "then he went into Gwent and burned Caerleon, and cast down the castles of Neath and Kidwelly.",
   "Yn 1231, wedi anghydfod rhwng Llywelyn fab Iorwerth a’r brenin, llosgodd Llywelyn dref a chastell Baldwin "
   "(Trefaldwyn), Maesyfed, y Gelli ac Aberhonddu, a bwrw’r cestyll i’r llawr; yna aeth i Went a llosgi Caerllion, a bwrw "
   "i lawr gestyll Castell-nedd a Chydweli.",
   _AO + "brutytywysogiono00cara")

# ---------- Hay Tump ----------
_s("cb29-cadw-haytump", "Cadw", "Cadw", "Castle Mound near Swan Hotel: Scheduled Monument Full Report (BR077)", *_CADW,
   "A motte and surrounding ditch of the medieval period, in the community of Hay, Powys; small, about 21 m across the "
   "summit and 4.5 m high, with steep sides and traces of a ditch on the west; probably the precursor to Hay Castle "
   "(BR076), and it may be the Castle of Hay mentioned in sources from the reign of Henry I (1100 to 1135); on level ground "
   "north-east of a small steep valley above the meeting of the Cogin Brook and the river Wye; a Second World War "
   "observation tower was built on the west side of the summit, leaving a depression 3 m wide and 1 m deep and a square "
   "concrete pad with an iron pole.",
   "Mwnt a ffos o’i amgylch o’r Oesoedd Canol, yng nghymuned y Gelli, Powys; bychan, tua 21 m ar draws y copa a 4.5 m o "
   "uchder, gydag ochrau serth ac olion ffos ar y gorllewin; rhagflaenydd Castell y Gelli (BR076) yn ôl pob tebyg, ac efallai "
   "mai hwn yw Castell y Gelli a enwir mewn ffynonellau o deyrnasiad Harri I (1100 hyd 1135); ar dir gwastad i’r "
   "gogledd-ddwyrain o gwm bach serth uwchben cymer nant Cogin ac afon Gwy; codwyd tŵr gwylio yn yr Ail Ryfel Byd ar ochr "
   "orllewinol y copa, gan adael pant 3 m o led ac 1 m o ddyfnder a llawr concrit sgwâr gyda pholyn haearn.",
   _SAM + "174")
_s("cb29-lloyd-haie", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 437–438 and notes 133–134: La Haie Taillée", *_LLOYD,
   "Among the knights of Bernard of Neufmarché in Brycheiniog: Picard at Tretower, Robert of Turbeville at Crickhowell; "
   "‘La Haie Taillée, the “clipped hedge”, a name which the Welsh rendered “Y Gelli Gandryll”, was the seat of another "
   "castle, which was held for Bernard by William Revel; in this case the fief reverted ere long to the chief lord and "
   "became a part of his demesne’; Round’s Ancient Charters name the ‘feodum … Willelmi reuelli’ in 1121, and the Brecon "
   "cartulary of about the same date shows it was Hay.",
   "Ymhlith marchogion Bernard de Neufmarché ym Mrycheiniog: Picard yn Nhretŵr, Robert de Turbeville yng Nghrucywel; "
   "‘La Haie Taillée, y “gwrych tociedig”, enw a drodd y Cymry yn “Y Gelli Gandryll”, oedd sedd castell arall, a ddelid "
   "dros Bernard gan William Revel; yn yr achos hwn dychwelodd y ffi cyn hir i’r prif arglwydd a dod yn rhan o’i dir ei "
   "hun’; mae Ancient Charters Round yn enwi ‘feodum … Willelmi reuelli’ yn 1121, ac mae cartwlari Aberhonddu o tua’r un "
   "adeg yn dangos mai’r Gelli oedd hwnnw.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb29-lloyd-1216", "Lloyd, History of Wales", "Lloyd, Hanes Cymru", "A History of Wales, vol. II, p. 650: King John on the border, 1216", *_LLOYD,
   "In July and August 1216 King John was on the Welsh border, where, failing to secure the submission of Reginald de "
   "Breos, he burnt his castles of Hay and Radnor and also the Fitz Alan castle of Oswestry; his itinerary has him at Hay "
   "(‘y Gelli’ of the Brut) on 27–28 July.",
   "Ym mis Gorffennaf ac Awst 1216 roedd y Brenin John ar y ffin, a chan fethu â chael Reginald de Breos i ymostwng, "
   "llosgodd ei gestyll yn y Gelli a Maesyfed a chastell Fitz Alan yng Nghroesoswallt; mae ei daith yn ei roi yn y Gelli "
   "(‘y Gelli’ y Brut) ar 27–28 Gorffennaf.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb29-jones-hay", "Jones, Brecknockshire", "Jones, Brycheiniog",
   "A History of the County of Brecknock, vol. II (enlarged edition), pp. 107–108: grants to the priory",
   "Theophilus Jones, enlarged by Sir Joseph Bailey, Lord Glanusk (Brecknock: Blissett, Davies, 1909); Internet Archive",
   "Theophilus Jones, helaethwyd gan Syr Joseph Bailey, Arglwydd Glanusk (Aberhonddu: Blissett, Davies, 1909); Internet Archive",
   "Bernard, bishop of St Davids from 1116 to 1149, confirmed the grant by William Revell, with the consent of his lord "
   "Bernard Newmarch, of the church of the Blessed Virgin Mary at Hay to the priory of Brecon, and recites that the "
   "conqueror was present at the dedication; Revell also gave the church the tithes of corn, hay, chickens, calves, lambs, "
   "wool, cheese, flax and underwood, with the rents due from the Welshmen, pannage and cognizance of pleas.",
   "Cadarnhaodd Bernard, esgob Tyddewi o 1116 hyd 1149, rodd William Revell, â chaniatâd ei arglwydd Bernard Newmarch, o "
   "eglwys y Fendigaid Fair yn y Gelli i briordy Aberhonddu, gan nodi bod y concwerwr yn bresennol yn y cysegru; rhoddodd "
   "Revell hefyd i’r eglwys ddegwm yr ŷd, y gwair, y cywion, y lloi, yr ŵyn, y gwlân, y caws, y llin a’r prysgwydd, gyda’r "
   "rhenti oedd yn ddyledus gan y Cymry, tâl mesobr a hawl ar achosion llys.",
   _AO + "historyofcountyo02jone")
_s("cb29-leland-hay", "Leland, Itinerary in Wales", "Leland, Itinerary in Wales",
   "The Itinerary in Wales of John Leland in or about the Years 1536–1539, Brecknockshire, pp. 110–111: the Hay", *_LEL,
   "Leland crossed the Wye with trouble for lack of knowledge of the ford and came to the Hay at dusk (‘in crepusculo’); "
   "the town showed the token of a strong wall with three gates and a postern, and a castle that had once been right "
   "stately; ‘Not far from the paroche chirch in the suburbe is a great rounde hille of yerth cast up by mennes hondes "
   "other for a wynd mille to stond apon, or rather for sum fortres of bataille’; the town within the walls was "
   "wonderfully decayed, ‘The ruine is adscribid to Oene Glindour’; the Dulas, rising about three miles from Hay, runs "
   "through the town into the Wye outside the east gate; Roman coins found in ploughing were commonly called ‘the Jewis "
   "mony’; ‘Artures Hille’ and other banks appear plainly to a man looking out of the west gate of Hay; within the town "
   "is but one poor parish, and in the suburb by the Wye a parish church ‘meately fair’ and a chapel where Leland heard "
   "Mass on a Sunday; the town still has a market; it belonged to the Duke of Buckingham and now to Lord Stafford, his son.",
   "Croesodd Leland afon Gwy yn drafferthus am nad adwaenai’r rhyd, a daeth i’r Gelli gyda’r cyfnos (‘in crepusculo’); "
   "dangosai’r dref ôl mur cryf â thri phorth a dôr gefn, a chastell a fu unwaith yn urddasol iawn; ‘nid nepell o eglwys y "
   "plwyf yn y faestref mae bryn crwn mawr o bridd a godwyd gan ddwylo dynion naill ai i felin wynt sefyll arno, neu’n "
   "hytrach i ryw amddiffynfa ryfel’; roedd y dref o fewn y muriau wedi dadfeilio’n rhyfeddol, ‘priodolir yr adfail i Owain "
   "Glyndŵr’; mae’r Dulas, sy’n tarddu ryw dair milltir o’r Gelli, yn rhedeg drwy’r dref i Wy y tu allan i’r porth "
   "dwyreiniol; gelwid darnau arian Rhufeinig a gafwyd wrth aredig yn ‘arian yr Iddewon’; mae ‘Bryn Arthur’ a chloddiau "
   "eraill i’w gweld yn amlwg i ddyn sy’n edrych allan o borth gorllewinol y Gelli; nid oes yn y dref ond un plwyf tlawd, "
   "ac yn y faestref ger Gwy eglwys blwyf ‘go deg’ a chapel lle clywodd Leland yr offeren ar y Sul; mae marchnad yn y dref "
   "o hyd; perthynai i Ddug Buckingham a bellach i’r Arglwydd Stafford, ei fab.",
   _AO + "itineraryinwales00lelauoft")
_s("cb29-lewis-hay", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Hay", *_LEWIS,
   "Hay, in the hundred of Talgarth, on the south bank of the Wye, which here separates Brecknock and Radnor, with the "
   "Dulas dividing it from Herefordshire on the east; all accounts agree that the castle was re-erected by William de "
   "Breos, and the tradition of the place held that his wife Maud de St Valery, known to the Welsh as ‘Moll Walbee’, "
   "built it in one night; the legal name Hay was supposed to come from the Norman word haier, to enclose, anciently written Haia; Bernard Newmarch granted the "
   "manor to Sir Philip Walwyn, who some writers held built a castle here, but Walwyn did not long remain in possession, for William Revel’s grant of the church of St Mary ‘at the Hay’ to Brecon priory was made "
   "with the consent of his lord Bernard, who was present at the dedication; in 1233 the castle was taken by Llywelyn ab "
   "Iorwerth with all the other English castles in Brycheiniog except Brecon; in 1263 it was taken by Prince Edward, and "
   "after his capture the next year the forces of Llywelyn ap Gruffudd and the barons under Simon de Montfort regained it "
   "and set it on fire; an instrument dated at Devynock in September 1403 shows that many of the people of the lordship "
   "were suspected of favouring the Welsh cause; near the church is a mound noticed by Leland as probably thrown up for "
   "some ‘fortres of bataille’, and once perhaps the site of a prison for the lordship.",
   "Y Gelli, yng nghantref Talgarth, ar lan ddeheuol Gwy, sy’n gwahanu Brycheiniog a Maesyfed yma, gyda’r Dulas yn ei "
   "gwahanu oddi wrth Swydd Henffordd ar y dwyrain; cytuna pob hanes i’r castell gael ei ailgodi gan William de Breos, a "
   "daliai traddodiad y lle i’w wraig Maud de St Valery, ‘Moll Walbee’ i’r Cymry, ei godi mewn un noson; tybid bod yr enw Hay yn dod o’r gair Normanaidd haier, amgáu, a ysgrifennid gynt yn Haia; rhoddodd Bernard Newmarch y faenor i Syr Philip "
   "Walwyn, a gododd gastell yma ym marn rhai awduron, ond nid arhosodd Walwyn yn hir, oherwydd rhoddwyd eglwys y Santes Fair ‘yn y Gelli’ gan William Revel i briordy Aberhonddu â chaniatâd ei arglwydd "
   "Bernard, a oedd yn bresennol yn y cysegru; yn 1233 cipiwyd y castell gan Lywelyn ab Iorwerth gyda holl gestyll eraill y "
   "Saeson ym Mrycheiniog ac eithrio Aberhonddu; yn 1263 cipiwyd ef gan y Tywysog Edward, ac wedi ei ddal ef y flwyddyn "
   "ganlynol adenillodd lluoedd Llywelyn ap Gruffudd a’r barwniaid dan Simon de Montfort y castell a’i roi ar dân; mae "
   "dogfen a ddyddiwyd yn Nefynnog ym Medi 1403 yn dangos bod llawer o bobl yr arglwyddiaeth dan amheuaeth o gefnogi achos "
   "y Cymry; ger yr eglwys mae twmpath a nododd Leland fel un a godwyd at ryw ‘fortres of bataille’, ac efallai safle "
   "carchar yr arglwyddiaeth unwaith.",
   _BHO + "pp411-418")
_s("cb29-watkins-hay", "Watkins, Early British Trackways, 1922", "Watkins, Early British Trackways, 1922",
   "Early British Trackways, Moats, Mounds, Camps and Sites, plate XX: leys through Capel-y-tair-ywen",
   "Alfred Watkins (Hereford: Watkins Meter Co., 1922); Internet Archive", "Alfred Watkins (Henffordd: Watkins Meter Co., 1922); Internet Archive",
   "Plate XX maps portions of eight leys passing through Capel-y-tair-ywen (‘Chapel of the three yew trees’), a chapel "
   "site, originally a mound, on the high plateau below the northern escarpment of the Black Mountains; ley a runs from "
   "‘Hay Tump (near church ford) to Pen-y-Beacon, on to Castle Tump, Rhos-goch’.",
   "Mae plât XX yn mapio rhannau o wyth ley sy’n mynd drwy Gapel-y-tair-ywen, safle capel, twmpath yn wreiddiol, ar y "
   "llwyfandir uchel islaw llethr gogleddol y Mynydd Du; mae ley a yn rhedeg o ‘Hay Tump (ger rhyd yr eglwys) i "
   "Ben-y-Beacon, ac ymlaen i Castle Tump, Rhos-goch’.",
   _AO + "earlybritishtrac00watkuoft")
_s("cb29-brut-1091", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 55: the year 1091 (1093)", *_BRUT,
   "In the year one thousand and ninety, Rhys son of Tewdwr, king of South Wales, was killed by the French who inhabited "
   "Brycheiniog, ‘and then fell the kingdom of the Britons’; about the calends of July the French came into Dyfed and "
   "Ceredigion and fortified castles there.",
   "Yn y flwyddyn mil a deg a phedwar ugain lladdwyd Rhys ap Tewdwr, brenin Deheubarth, gan y Ffrancwyr a drigai ym "
   "Mrycheiniog, ‘ac yna y syrthiodd teyrnas y Brytaniaid’; tua chalan Gorffennaf daeth y Ffrancwyr i Ddyfed a Cheredigion "
   "a chadarnhau cestyll yno.",
   _AO + "brutytywysogiono00cara")

# ---------- Lampeter ----------
_s("cb29-cadw-lampeter", "Cadw", "Cadw", "Lampeter Castle Mound: Scheduled Monument Full Report (CD110)", *_CADW,
   "Scheduled 23 September 1949; a medieval motte, also known as Stephen’s Castle, on a rise at the edge of the floodplain "
   "of the Afon Dulais, not far from a route focus around a crossing of the Teifi; a large motte about 30 m in overall "
   "diameter and about 7 m high, with little trace of a ditch; truncated by the building of the adjacent college and the "
   "landscaping of its grounds, and once given ornamental paths; Ordnance Survey sketches of about 1819 seem to show a small "
   "work to the north-west and two successive enclosures to the south, perhaps part of the castle or of an earlier garden.",
   "Cofrestrwyd 23 Medi 1949; mwnt canoloesol, a elwir hefyd yn Gastell Stephan, ar godiad tir ar ymyl gorlifdir afon "
   "Dulais, nid nepell o fan cyfarfod ffyrdd wrth groesfan dros Deifi; mwnt mawr tua 30 m ar ei draws i gyd a thua 7 m o "
   "uchder, heb fawr o ôl ffos; fe’i torrwyd gan adeiladu’r coleg gerllaw a thirlunio’r tiroedd, a rhoddwyd llwybrau addurnol "
   "arno unwaith; mae brasluniau’r Arolwg Ordnans tua 1819 fel petaent yn dangos gwaith bach i’r gogledd-orllewin a dau "
   "glostir y naill ar ôl y llall i’r de, rhan o’r castell efallai neu o ardd gynharach.",
   _SAM + "3580")
_s("cb29-cadw-college", "Cadw", "Cadw", "St Davids University College (Original Buildings), Lampeter: Listed Building Full Report (10431, Grade II*)", *_CADW,
   "Built 1822–7 by John Foster of Bristol, using designs of 1819–21 by C. R. Cockerell; Lampeter was the first university "
   "college founded in England and Wales since Oxford and Cambridge, established by Bishop Burgess of St Davids and J. S. "
   "Harford of the Peterwell estate for future clergymen unable to afford the English universities; the plan follows "
   "17th-century Oxford colleges, with an entrance tower, rooms on three sides and chapel and hall on the fourth; the "
   "Anglo-Norman motte adjoins to the north-west; the Principal’s lodging stands at the north-west angle, a first-floor library lies at right angles to hall and chapel; the style is a simplified Tudor Gothic; the chapel was remodelled in 1879–80 by T. G. Jackson.",
   "Codwyd 1822–7 gan John Foster o Fryste, ar sail cynlluniau 1819–21 gan C. R. Cockerell; Llanbedr oedd y coleg prifysgol "
   "cyntaf a sefydlwyd yng Nghymru a Lloegr er Rhydychen a Chaergrawnt, gan yr Esgob Burgess o Dyddewi a J. S. Harford o "
   "stad Peterwell, i ddarpar glerigwyr na allent fforddio prifysgolion Lloegr; dilyn colegau Rhydychen yr 17eg ganrif a "
   "wna’r cynllun, gyda thŵr mynediad, ystafelloedd ar dair ochr a chapel a neuadd ar y bedwaredd; mae’r mwnt "
   "Eingl-Normanaidd gerllaw i’r gogledd-orllewin; saif llety’r Prifathro yn y gongl ogledd-orllewinol, ac mae llyfrgell ar y llawr cyntaf ar ongl sgwâr i’r neuadd a’r capel; Gothig Tuduraidd syml yw’r arddull; ailwampiwyd y capel yn 1879–80 gan T. G. Jackson.",
   _LB + "10431")
_s("cb29-lewis-lampeter", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Lampeter (Llan-bedr) Pont-Stephen", *_LEWIS,
   "The name means the church of St Peter, with Pont-Stephen added from a bridge over the Teifi about half a mile away; "
   "some guessed it was built by King Stephen, said to have camped in ‘The King’s Meadow’, but old Welsh pedigrees show it "
   "was the work of a local lord named Stephen; ‘the men of Llan-Bedr’ are repeatedly named in terms of distinction in the Welsh Chronicle; south-west of the town a plot called Mynwent Twmas, ‘St Thomas’ churchyard’, where fragments of lead coffins have often been dug up, with St Thomas’ Street leading to it; the old lords of the place were men of wealth, and remains of a causeway were said to lead from their mansion to the west door of the church; the castle of "
   "Lampeter is said to have been demolished towards the middle of the 12th century by Owain Gwynedd, its site marked by a "
   "lofty artificial mound with an entrenchment; in 1188 Archbishop Baldwin, Giraldus, John abbot of Whitland and Sisillus "
   "abbot of Strata Florida preached the crusade here; the foundation stone of St David’s College was laid by the bishop "
   "on 12 August 1822 and the college opened for students in 1827 at a cost of about £20,000, of which £6,000 came from the "
   "government and £1,000 from the king. Lewis gives the charter date as 6 February 1829. The Christ College of Brecknock Act 1853 records the charter as 6 February 1828.",
   "Ystyr yr enw yw eglwys Sant Pedr, gyda Phont Steffan wedi’i ychwanegu o bont dros Deifi ryw hanner milltir i ffwrdd; "
   "tybiai rhai mai’r Brenin Stephen a’i cododd, y dywedid iddo wersylla yn ‘Nôl y Brenin’, ond dengys hen achau Cymraeg mai "
   "gwaith arglwydd lleol o’r enw Steffan ydoedd; enwir ‘gwŷr Llanbedr’ dro ar ôl tro gydag anrhydedd yn y Cronicl Cymraeg; i’r de-orllewin o’r dref mae llain o’r enw Mynwent Twmas, lle cloddiwyd darnau o eirch plwm yn aml, a Heol Sant Tomos yn arwain ati; gwŷr cyfoethog oedd hen arglwyddi’r lle, a dywedid bod olion sarn yn arwain o’u plasty at ddrws gorllewinol yr eglwys; dywedir i gastell Llanbedr gael "
   "ei ddymchwel tua chanol y 12fed ganrif gan Owain Gwynedd, a nodir ei safle gan dwmpath uchel o waith dyn gyda ffos; yn "
   "1188 pregethodd yr Archesgob Baldwin, Gerallt, Ioan abad Hendy-gwyn a Seisyll abad Ystrad Fflur y groesgad yma; gosodwyd "
   "carreg sylfaen Coleg Dewi Sant gan yr esgob ar 12 Awst 1822 ac agorodd y coleg i fyfyrwyr yn 1827 am tua £20,000, gyda "
   "£6,000 gan y llywodraeth a £1,000 gan y brenin. Mae Lewis yn rhoi 6 Chwefror 1829 fel dyddiad y siarter. Mae Deddf Coleg Crist Aberhonddu 1853 yn cofnodi dyddiad y siarter fel 6 Chwefror 1828.",
   _BHO + "pp459-473")
_s("cb29-lloyd-stephen", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 427 (notes 87–89) and 476: Stephen’s castle", *_LLOYD,
   "After Gilbert’s conquest of Ceredigion Walter de Bec had a castle in Geneu’r Glyn near the church of Llanfihangel, Richard de la Mare another in the centre of the county, a certain Humphrey was established in the valley of the Cletwr, and ‘a certain Stephen had a fortress which "
   "may perhaps be connected with the bridge over the Teifi at Lampeter known as Pont Stephan’, and to no quarter of Wales "
   "did the title ‘a land of castles’ more truly belong than to Ceredigion in the quarter of a century after its conquest by Gilbert; ‘Castellum Stephani’ of the Latin annals is not likely to have "
   "been Llanstephan, always named so in the chronicles, and the link with King Stephen is imaginary (vol. II, p. 427 and "
   "n. 89); in 1137 Owain and Cadwaladr came for the third time into Ceredigion and, taking the eastern route, destroyed "
   "in turn the castles of Ystrad Meurig, Lampeter (if this was ‘Stephen’s Castle’) and Castell Hywel, then called "
   "Humphrey’s Castle, and crossed the Teifi to take Carmarthen, which placed the whole valley of the Tywi in their power; Ceredigion was then divided, Cadwaladr ruling the north "
   "from the Aeron to the Dyfi from Aberystwyth, and Owain’s son Hywel the southern half (vol. II, p. 476).",
   "Wedi concwest Gilbert ar Geredigion roedd gan Walter de Bec gastell yng Ngeneu’r Glyn ger eglwys Llanfihangel, Richard de la Mare un arall yng nghanol y sir, sefydlwyd rhyw Humphrey yn nyffryn Cletwr, a ‘roedd gan ryw Stephen amddiffynfa y gellir efallai ei chysylltu "
   "â’r bont dros Deifi yn Llanbedr a elwir Pont Steffan’, ac nid oedd rhan o Gymru a haeddai’n well yr enw ‘gwlad y "
   "cestyll’ na Cheredigion yn y chwarter canrif wedi i Gilbert ei goresgyn; nid yw ‘Castellum Stephani’ yr anale Lladin yn debyg o fod yn Llansteffan, a enwir felly bob amser yn y "
   "croniclau, ac mae’r cysylltiad â’r Brenin Stephen yn ddychmygol (cyf. II, t. 427 a n. 89); yn 1137 daeth Owain a "
   "Chadwaladr am y drydedd waith i Geredigion ac, ar hyd y ffordd ddwyreiniol, dinistrio yn eu tro gestyll Ystrad Meurig, "
   "Llanbedr (os hwn oedd ‘Castell Stephan’) a Chastell Hywel, a elwid bryd hynny yn Gastell Humphrey, a chroesi Teifi i "
   "gipio Caerfyrddin, a roes holl ddyffryn Tywi yn eu gafael; rhannwyd Ceredigion wedyn, Cadwaladr yn rheoli’r gogledd o Aeron i Ddyfi o Aberystwyth, a Hywel fab "
   "Owain yr hanner deheuol (cyf. II, t. 476).",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb29-lloyd-mabwnion", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. I, p. 259: Is Aeron and Mabwnion", *_LLOYD,
   "Is Aeron, or Ceredigion below Aeron, had four commotes; Mabwnion spread its length from the neighbourhood of Aberaeron "
   "to that of Lampeter, and part of the rich vale of Aeron, praised by the White Bard for its meadows of clover and the "
   "wealth of acorns in its woods, fell within it.",
   "Roedd gan Is Aeron, neu Geredigion islaw Aeron, bedwar cwmwd; ymestynnai Mabwnion o gyffiniau Aberaeron i gyffiniau "
   "Llanbedr, ac roedd rhan o ddyffryn bras Aeron, a ganmolwyd gan y Bardd Gwyn am ei ddolydd meillion a’i gyfoeth o fes "
   "yn ei goedydd, o fewn ei ffiniau.",
   _AO + "historyofwalesfr01lloyuoft")
_s("cb29-brut-1136", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, pp. 162–163: the third coming into Ceredigion", *_BRUT,
   "In that year the sons of Gruffudd ap Cynan came the third time into Ceredigion and burned the castle of Ystrad Meurig, "
   "the castle printed by the translator as ‘Llanstephan’ (Welsh text ‘chastell Llan Ystyffan’; manuscript D reads "
   "‘Ystevyn’), the castle of Humfrey and Carmarthen.",
   "Yn y flwyddyn honno daeth meibion Gruffudd ap Cynan y drydedd waith i Geredigion a llosgi castell Ystrad Meurig, y "
   "castell a argraffodd y cyfieithydd fel ‘Llanstephan’ (y testun Cymraeg ‘chastell Llan Ystyffan’; darlleniad llawysgrif "
   "D yw ‘Ystevyn’), castell Humfre a Chaerfyrddin.",
   _AO + "brutytywysogiono00cara")
_s("cb29-gerald-ponts", "Gerald of Wales, Itinerary", "Gerallt Gymro, Itinerary",
   "The Itinerary through Wales, book II, chapters III–IV (Everyman edition, pp. 109–110): Pont Stephen",
   "Giraldus Cambrensis, trans. Sir Richard Colt Hoare (London: J. M. Dent, Everyman’s Library); Internet Archive",
   "Giraldus Cambrensis, cyf. Syr Richard Colt Hoare (Llundain: J. M. Dent, Everyman’s Library); Internet Archive",
   "From Cilgerran the company went towards Pont Stephen, leaving Crug Mawr near Cardigan on the left, where Gruffudd ap "
   "Rhys ‘by a furious onset gained a signal victory’ soon after Henry I’s death; next morning a sermon was preached at "
   "Pont Stephen by the archbishop and the archdeacon and by two Cistercian abbots, John of Albadomus (Whitland) and "
   "Sisillus of Strata Florida, and many took the cross; they went on to Strata Florida for the night; Hoare’s note: "
   "‘Lampeter, or Llanbedr, a small town near the river Teivi, still retains the name of Pont-Stephen’.",
   "O Gilgerran aeth y fintai tua Phont Steffan, gan adael Crug Mawr ger Aberteifi ar y chwith, lle enillodd Gruffudd ap "
   "Rhys ‘trwy ymosodiad ffyrnig fuddugoliaeth nodedig’ yn fuan wedi marw Harri I; fore trannoeth pregethwyd ym Mhont "
   "Steffan gan yr archesgob a’r archddiacon a chan ddau abad Sistersaidd, Ioan o Albadomus (Hendy-gwyn) a Seisyll o "
   "Ystrad Fflur, a chymerodd llawer y groes; aethant ymlaen i Ystrad Fflur dros nos; nodyn Hoare: ‘Llanbedr, tref fechan "
   "ger afon Teifi, sy’n dal i gadw’r enw Pont Steffan’.",
   _AO + "itinerarythroug00girauoft")
_s("cb29-brut-1227", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 317: the year 1227", *_BRUT,
   "In 1227 Maredudd, son of the Lord Rhys, archdeacon of Ceredigion, died at Llanbedr Tal Pont Stephan, and his body was "
   "carried to St Davids, where Iorwerth, bishop of St Davids, buried him with honour near the grave of the Lord Rhys, his "
   "father.",
   "Yn 1227 bu farw Maredudd, mab yr Arglwydd Rhys, archddiacon Ceredigion, yn Llanbedr Tal Pont Steffan, a dygwyd ei gorff "
   "i Fynyw, lle’i claddwyd yn anrhydeddus gan Iorwerth, esgob Mynyw, ger bedd yr Arglwydd Rhys, ei dad.",
   _AO + "brutytywysogiono00cara")

# ---------- Halkyn ----------
_s("cb29-cadw-halkyn", "Cadw", "Cadw", "Halkyn Castle and attached Stable Block: Listed Building Full Report (17792, Grade II*)", *_CADW,
   "Listed 26 November 1996; in extensive grounds about 300 m south of Halkyn church; built 1824–1827 by the architect John "
   "Buckler for the second Earl Grosvenor, whose family held important mineral resources and a large estate in the region; "
   "additions of 1886 by Douglas and Fordham of Chester for the first Duke of Westminster; used as occasional lodgings and "
   "a sporting lodge; a castellated mansion of two and three storeys with turrets, towers and many stacks, of buff ashlar "
   "with mullioned and transomed windows under hood moulds; a porch with four-centred arch, pinnacled turrets, pierced "
   "parapet and carvings of a lion and lioness; on the south a three-storey octagonal tower with crenellations and "
   "machicolations; a stable yard entered through a four-centred arch with a heraldic shield; the west front of rubble stone with a central bay between castellated turrets and sash windows; prominent groups of diagonal chimneys seen from the south; listed as an early and "
   "exceptionally well-preserved castellated mansion by an important practitioner of the style.",
   "Rhestrwyd 26 Tachwedd 1996; mewn tiroedd helaeth tua 300 m i’r de o eglwys Helygain; codwyd 1824–1827 gan y pensaer John "
   "Buckler i’r ail Iarll Grosvenor, y daliai ei deulu fwynau pwysig a stad fawr yn y fro; ychwanegiadau 1886 gan Douglas a "
   "Fordham o Gaer i Ddug cyntaf Westminster; fe’i defnyddid yn llety achlysurol ac yn borthdy hela; plasty castellog o ddau "
   "a thri llawr gyda thyredau, tyrau a llawer o gyrn simnai, o gerrig nadd llwydfelyn gyda ffenestri myliwn a thrawslath "
   "dan labelau; porth gyda bwa pedwar-canol, tyredau pigfain, canllaw tyllog a cherfiadau o lew a llewes; ar y de tŵr "
   "wythochrog tri llawr gyda bylchfuriau a pheiriannau taflu; iard stablau drwy fwa pedwar-canol gydag arfbais; ffrynt gorllewinol o rwbel gyda bae canol rhwng tyredau bylchog a ffenestri codi; clystyrau amlwg o gyrn simnai croeslin i’w gweld o’r de; rhestrwyd "
   "fel plasty castellog cynnar a gadwyd yn eithriadol o dda gan un o feistri pwysig yr arddull.",
   _LB + "17792")
_s("cb29-cadw-halkyngates", "Cadw", "Cadw", "Gate Piers and attached Walls at entrance to Halkyn Castle: Listed Building Full Report (26200)", *_CADW,
   "On the north side of Halkyn Castle at the main entrance, opposite the parish church; Halkyn Castle was built 1824–7 by "
   "John Buckler for the second Earl Grosvenor; two driveways, with their entrance lodges, were an integral part of the "
   "original layout of the park.",
   "Ar ochr ogleddol Castell Helygain wrth y brif fynedfa, gyferbyn ag eglwys y plwyf; codwyd Castell Helygain 1824–7 gan "
   "John Buckler i’r ail Iarll Grosvenor; roedd dau ddreif, gyda’u porthdai, yn rhan annatod o gynllun gwreiddiol y parc.",
   _LB + "26200")
_s("cb29-lewis-halkin", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Halkin (Helygen)", *_LEWIS,
   "Halkin (Helygen), in the Northop division of the hundred of Coleshill, three miles from Holywell on the road from "
   "Chester to Holyhead; called Alchene at the Conquest; 1,813 people; 3,140 acres, of which 1,010 were common or waste; the village arose within the present century and grew with the "
   "mines; the view takes in the Dee estuary and Chester, Flint Castle, the Wirral, the Mersey, the Lancashire hills and the mountains of "
   "Derbyshire, Yorkshire and even Cumberland; Halkin mountain, rich in lead, reaches into Northop, Ysceifiog and Holywell; "
   "the Deep-Level and Halkin Mining Company had very considerable works; fossils of almost every kind are found in the lead mines; Sir George Wynne is said to have cleared £300,000 by a mine in the township of Lygan; the great Grosvenor mine is said "
   "to have been found by a peasant cutting a ditch fence; white clay was sent to Liverpool and chert to Staffordshire for "
   "earthenware; the mineral property belongs to the Marquess of Westminster, whose father, the late marquess, in 1827 "
   "erected near the village a castellated mansion, Halkin Castle, occasionally the family’s residence; the Chester and Holyhead railway passes close by; the church of St "
   "Mary was built in 1745; Wesleyan Methodists worshipped in the village and at Pentre, and Independents and Wesleyans at Rhesycae; a National school founded in 1829, mainly at the late marquess’s expense, had nearly 200 boys "
   "and girls; the Rev. P. Roberts, author of the History of the Cymry, was rector and died here in May 1819.",
   "Helygain (Helygen), yn rhan Llaneurgain o gantref Cwnsyllt, dair milltir o Dreffynnon ar y ffordd o Gaer i Gaergybi; "
   "Alchene oedd ei enw adeg y Goncwest; 1,813 o bobl; 3,140 erw, gyda 1,010 yn gomin neu dir diffaith; tyfodd y pentref yn y ganrif hon gyda’r mwyngloddiau; mae’r olygfa’n cynnwys aber "
   "Dyfrdwy a Chaer, Castell y Fflint, Cilgwri, Merswy, bryniau Swydd Gaerhirfryn a mynyddoedd Swydd Derby, Swydd Efrog a hyd yn oed "
   "Cumberland; mae mynydd Helygain, sy’n gyfoethog o blwm, yn ymestyn i Laneurgain, Ysgeifiog a Threffynnon; roedd gan Gwmni Deep-Level a Halkin weithfeydd mawr iawn; ceir ffosilau o bron bob math yn y gweithfeydd plwm; dywedir i Syr "
   "George Wynne glirio £300,000 o waith yn nhrefgordd Lygan; dywedir i waith mawr Grosvenor gael ei ddarganfod gan werinwr "
   "yn torri ffos derfyn; anfonid clai gwyn i Lerpwl a chert i Swydd Stafford ar gyfer llestri; perthyn y mwynau i Ardalydd "
   "Westminster, a’i dad, y diweddar ardalydd, a gododd yn 1827 ger y pentref blasty castellog, Castell Helygain, cartref "
   "achlysurol i’r teulu; mae rheilffordd Caer a Chaergybi yn mynd heibio gerllaw; codwyd eglwys y Santes Fair yn 1745; addolai’r Wesleaid yn y pentref ac ym Mhentre, a’r Annibynwyr a’r Wesleaid yn Rhes-y-cae; roedd gan ysgol Genedlaethol a sefydlwyd yn 1829, ar gost y "
   "diweddar ardalydd gan mwyaf, bron 200 o fechgyn a merched; bu’r Parch. P. Roberts, awdur History of the Cymry, yn "
   "rheithor a bu farw yma ym Mai 1819.",
   _BHO + "pp396-411")
_s("cb29-pennant-halkin", "Pennant, Tours in Wales", "Pennant, Teithiau yng Nghymru",
   "Tours in Wales, vol. I, pp. 95–97 and 106–107: Halkin", *_PEN,
   "From Flint the road climbs to Halkin, with a view over the Dee estuary to Chester, the Wirral and the Mersey, rich in "
   "the commerce of Leverpool (Liverpool), and to the mountains of Yorkshire and Derbyshire; Pentre Halkin grew in the present century "
   "from the concourse of miners on the finding of a rich vein; the minerals of Halkin mountain were the property of lord "
   "Grosvenor by a grant made in 1634 by Charles I to Sir Richard Grosvenor of all the mines of lead within the hundreds "
   "of Coleshill and Rhuddlan, which Pennant took to be among the first grants of the kind away from the crown; earlier, James I leased them to Richard Gwynne, and in 1629 a lease went to Richard "
   "Grosvenor, Roger Grosvenor and Thomas Gamul; the church of St Mary, lately rebuilt, stands on the site of a church in "
   "Domesday, when the place was called Alchene: a church and priest, three boors, a mill worth five shillings a year, and a "
   "wood half a league long and forty perches broad, the whole worth ten shillings; the editor notes that the Welsh name "
   "implied would be Helygen, willow; two or three miles on, Llys Edwin, seat of Edwin, lord, ‘or king, as he was styled’, "
   "of Tegeingl, great-grandson of Hywel Dda, about 1041; numbers of families in the county sprang from him; it stayed in his line until Howel Gwynedd lost his life in the "
   "cause of Glyndŵr, when Henry IV gave the lands to Bryan Saxton.",
   "O’r Fflint mae’r ffordd yn dringo i Helygain, gyda golygfa dros aber Dyfrdwy i Gaer, Cilgwri a Merswy, sy’n gyfoethog o "
   "fasnach Lerpwl, ac i fynyddoedd Swydd Efrog a Swydd Derby; tyfodd Pentre Helygain yn y ganrif hon wrth i fwynwyr heidio "
   "yno ar ddarganfod gwythïen gyfoethog; eiddo’r Arglwydd Grosvenor oedd mwynau mynydd Helygain trwy rodd a wnaed yn 1634 "
   "gan Siarl I i Syr Richard Grosvenor o holl weithfeydd plwm cantrefi Cwnsyllt a Rhuddlan, a gredai Pennant oedd ymhlith y rhoddion cyntaf o’r fath gan y goron; cyn hynny rhoddodd Iago I hwy "
   "ar brydles i Richard Gwynne, ac yn 1629 aeth prydles i Richard Grosvenor, Roger Grosvenor a Thomas Gamul; saif eglwys y "
   "Santes Fair, a ailgodwyd yn ddiweddar, ar safle eglwys yn Domesday, pan elwid y lle yn Alchene: eglwys ac offeiriad, tri "
   "thaeog, melin werth pum swllt y flwyddyn, a choedwig hanner lîg o hyd a deugain perc o led, y cyfan werth deg swllt; "
   "noda’r golygydd mai Helygen fyddai’r enw Cymraeg; ddwy neu dair milltir ymlaen mae Llys Edwin, sedd Edwin, arglwydd, ‘neu "
   "frenin, fel y’i gelwid’, Tegeingl, gorŵyr Hywel Dda, tua 1041; deilliodd llawer o deuluoedd y sir ohono; arhosodd yn ei linach nes i Hywel Gwynedd golli ei "
   "fywyd yn achos Glyndŵr, a rhoddodd Harri IV y tiroedd i Bryan Saxton.",
   _AO + "toursinwales01penn")
_s("cb29-lloyd-tegeingl", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 387 and 494: Halkin in Domesday; Owain Gwynedd in Tegeingl", *_LLOYD,
   "In Domesday the lands about Rhuddlan were held by the Earl and by Robert, and everywhere, at Prestatyn, Halkin, "
   "Whitford, Bodfari and Caerwys, the plough was at work and a servile population paid its dues to Norman lords (p. 387); "
   "about 1150 Owain Gwynedd seems to have taken Rhuddlan Castle and made himself master of Tegeingl; he met Madog ap "
   "Maredudd, who had troops lent by Earl Ranulf of Chester, at Coleshill, ‘as the star of Wales rose to the zenith’, and "
   "Owain won the day and made sure of his hold upon Iâl and Tegeingl (p. 494).",
   "Yn Domesday delid y tiroedd o gwmpas Rhuddlan gan yr Iarll a chan Robert, ac ym mhob man, ym Mhrestatyn, Helygain, "
   "Chwitffordd, Bodfari a Chaerwys, roedd yr aradr ar waith a gwerin gaeth yn talu ei dyledion i arglwyddi Normanaidd "
   "(t. 387); tua 1150 mae’n debyg i Owain Gwynedd gipio Castell Rhuddlan a dod yn feistr ar Degeingl; cyfarfu â Madog ap "
   "Maredudd, a gawsai filwyr gan yr Iarll Ranulf o Gaer, yng Nghwnsyllt, ‘wrth i seren Cymru godi i’w hanterth’, ac Owain "
   "a orfu a sicrhau ei afael ar Iâl a Thegeingl (t. 494).",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb29-cadw-moelygaer", "Cadw", "Cadw", "Moel y Gaer Camp: Scheduled Monument Full Report (FL011)", *_CADW,
   "A hillfort in the community of Halkyn, Flintshire; a sub-oval hilltop enclosure about 190 m north–south by 130–170 m, "
   "with bank, ditch and counterscarp and an east-facing entrance; excavations in 1972–3, ahead of the building of the "
   "reservoir, revealed a complex sequence of late Bronze Age and early Iron Age building and occupation; a burial mound "
   "on the summit.",
   "Bryngaer yng nghymuned Helygain, Sir y Fflint; clostir hirgrwn ar gopa’r bryn tua 190 m o’r gogledd i’r de wrth "
   "130–170 m, gyda chlawdd, ffos a gwrthglawdd a mynedfa tua’r dwyrain; datgelodd cloddio yn 1972–3, cyn codi’r gronfa "
   "ddŵr, gyfres gymhleth o adeiladu a byw o ddiwedd yr Oes Efydd a dechrau’r Oes Haearn; tomen gladdu ar y copa.",
   _SAM + "328")

# ---------- Llandough ----------
_s("cb29-cadw-llandough", "Cadw", "Cadw", "Llandough Castle: Listed Building Full Report (13408, Grade II*)", *_CADW,
   "Listed 13 May 1981; north-west of St Dochdwy’s church, Llandough; a 16th-century gentry house with remains of a "
   "15th-century tower house and hall at its south-west end; part of the Herbert estate in the 15th century; Dr Edward "
   "Carne, younger son of Nash, bought the Llandough and St Mary Church estate in 1536; in 1677 it passed into the Penrice "
   "and Margam estate when Sir Edward Mansel married the youngest Carne daughter; leased in the 18th century to the "
   "Cottrells (1706) and Edmondes (1775), falling into disrepair; John Price rented it in 1803 and added a new east wing; "
   "in 1869 Francis Edmonde Stacey, barrister and sheriff, added crenellated bays; a bay window is dated 1881; sold by the "
   "Mansel Talbot family in 1929; still a private home; a 15th-century south-west turret, once joined to the gatehouse by "
   "a wall whose footings remain; the south-east front of three storeys and attic, three bays wide, with sash windows, three gabled dormers, a late 16th- to early 17th-century stopped and chamfered doorway and a large 19th-century conservatory; the north-west wing has a bowed end, and its second-floor room, once the music room, has a barrel-vaulted ceiling and a large mahogany fireplace; a cellar with wine shelves and a vaulted bowed end; listed as a notable example of a late medieval fortified dwelling within a later gentry "
   "house.",
   "Rhestrwyd 13 Mai 1981; i’r gogledd-orllewin o eglwys Sant Dochdwy, Llandochau; tŷ bonedd o’r 16eg ganrif gydag olion "
   "tŵr-dŷ a neuadd o’r 15fed ganrif yn ei ben de-orllewinol; rhan o stad y Herbertiaid yn y 15fed ganrif; prynodd Dr "
   "Edward Carne, mab iau’r Nash, stad Llandochau a Llan-fair yn 1536; yn 1677 aeth i stad Pen-rhys a Margam pan briododd "
   "Syr Edward Mansel ferch ieuengaf y Carniaid; fe’i prydleswyd yn y 18fed ganrif i’r Cottrelliaid (1706) a’r Edmondes "
   "(1775), a dadfeiliodd; rhentiodd John Price ef yn 1803 ac ychwanegu adain ddwyreiniol newydd; yn 1869 ychwanegodd Francis "
   "Edmonde Stacey, bargyfreithiwr a siryf, ffenestri crwm bylchog; mae ffenestr grom wedi’i dyddio 1881; gwerthwyd gan "
   "deulu Mansel Talbot yn 1929; cartref preifat o hyd; tyred de-orllewinol o’r 15fed ganrif, a gysylltid unwaith â’r "
   "porthdy gan fur y mae ei sylfeini’n aros; ffrynt de-ddwyreiniol tri llawr ac atig, tri bae o led, gyda ffenestri codi, tair ffenestr gromen dalcennog, drws o ddiwedd yr 16eg ganrif neu ddechrau’r 17eg ac ystafell wydr fawr o’r 19eg ganrif; mae gan yr adain ogledd-orllewinol ben crwn, ac mae gan ei hystafell ar yr ail lawr, yr ystafell gerdd gynt, nenfwd casgen a lle tân mawr o fahogani; seler gyda silffoedd gwin a phen crwn bwaog; rhestrwyd fel enghraifft nodedig o annedd gaerog o ddiwedd yr Oesoedd Canol o "
   "fewn tŷ bonedd diweddarach.",
   _LB + "13408")
_s("cb29-cadw-llgate", "Cadw", "Cadw", "The Gatehouse, Llandough Castle: Listed Building Full Report (13421, Grade II*)", *_CADW,
   "Listed 16 December 1952; probably later 15th century, built as the south-west angle of the square, fortified courtyard "
   "of the rebuilt castle of the Herberts of Raglan; adapted in the late 16th century as a gatehouse when the Carnes held "
   "the castle; a small three-storey stone tower with a battered base, stone-slate roofs and a jettied south gable with a timber-mullioned window; ball-finial gate piers beside it; the 16th-century ground floor keeps a cross-wall beside the entrance passage; a very steep stone stair; a first-floor room with re-used chamfered beams and an arched fireplace; the roof space above the "
   "stair fitted out as a dovecote.",
   "Rhestrwyd 16 Rhagfyr 1952; diwedd y 15fed ganrif yn ôl pob tebyg, wedi’i godi’n gongl dde-orllewinol i gwrt sgwâr "
   "caerog castell ailgodedig Herbertiaid Rhaglan; addaswyd ef ddiwedd yr 16eg ganrif yn borthdy pan ddaliai’r Carniaid y "
   "castell; tŵr carreg bach tri llawr gyda gwaelod goleddol, toeon llechi carreg a thalcen deheuol yn bargodi gyda ffenestr fyliwn bren; pyst gât â pheli ar eu pennau wrth ei ymyl; mae’r llawr isaf o’r 16eg ganrif yn cadw croesfur wrth y dramwyfa; grisiau carreg serth iawn; ystafell ar y llawr cyntaf gyda thrawstiau siamffrog ail-law a lle tân bwaog; trowyd y gofod yn y to uwchben y "
   "grisiau yn golomendy.",
   _LB + "13421")
_s("cb29-cadw-llhall", "Cadw", "Cadw", "Llandough Castle, Remains of Hall: Scheduled Monument Full Report (GM337)", *_CADW,
   "The remains of a medieval hall in the community of Llanfair, Vale of Glamorgan; the surviving wall may date to the late "
   "13th century, but the first substantial period of building is of the 15th; about 4 m high, running NNW–SSE, 1–1.2 m "
   "thick; a large fireplace at the north end, another midway, and a blocked fireplace about 2.2 m high at the south end "
   "with a small oven in the wall; of national importance for its potential to add to knowledge of medieval secular architecture.",
   "Olion neuadd ganoloesol yng nghymuned Llan-fair, Bro Morgannwg; gall y mur sydd ar ôl ddyddio o ddiwedd y 13eg ganrif, "
   "ond o’r 15fed y daw’r cyfnod sylweddol cyntaf o adeiladu; tua 4 m o uchder, yn rhedeg o’r gogledd-gogledd-orllewin i’r "
   "de-de-ddwyrain, 1–1.2 m o drwch; lle tân mawr yn y pen gogleddol, un arall hanner ffordd, a lle tân wedi’i gau tua "
   "2.2 m o uchder yn y pen deheuol gyda ffwrn fach yn y mur; o bwys cenedlaethol am y gall ychwanegu at ein gwybodaeth am bensaernïaeth seciwlar ganoloesol.",
   _SAM + "171")
_s("cb29-cadw-llchurch", "Cadw", "Cadw", "Parish Church of St Dochdwy, Llandough: Listed Building Full Report (13152)", *_CADW,
   "A church of 14th-century origins within the precincts of Llandough castle, home of the Walsche family in the medieval "
   "period; restored in 1869 by Charles Buckeridge; the nave keeps its 14th-century cradle roof and the octagonal font is "
   "of the 14th century; the south porch has an early 16th-century roof with a wall plate carved with stylised roses and bosses of foliage, with the face of Christ at the centre; south of the church an inner and outer wall with a carriageway to Llandough Castle; north of the sanctuary a brass of a woman in medieval dress dated 1426, the wife of Walter "
   "Moreton, constable of Cardiff.",
   "Eglwys o’r 14eg ganrif yn wreiddiol o fewn clos castell Llandochau, cartref teulu Walsche yn yr Oesoedd Canol; "
   "adferwyd yn 1869 gan Charles Buckeridge; mae to cafn y corff o’r 14eg ganrif a’r bedyddfaen wythochrog o’r 14eg ganrif; "
   "mae gan y porth deheuol do o ddechrau’r 16eg ganrif gyda wal-blat wedi’i cherfio â rhosynnau a bosiau dail, ac wyneb Crist yn y canol; i’r de o’r eglwys mae mur mewnol ac allanol gyda ffordd gerbydau at Gastell Llandochau; i’r gogledd o’r cysegr mae pres o wraig mewn gwisg ganoloesol, dyddiedig 1426, gwraig Walter Moreton, cwnstabl "
   "Caerdydd.",
   _LB + "13152")
_s("cb29-cadw-llwalls", "Cadw", "Cadw", "Walls, Gatepiers and Railings enclosing Llandough Castle and Gatehouse: Listed Building Full Report (15764)", *_CADW,
   "Walls of the 15th to the later 19th century; the thick north-east wall, once the north-east wall of the courtyard, keeps "
   "a fireplace and blocked openings; footings of the 15th-century south-east courtyard wall survive; a castellated wall "
   "runs south-west of the gatehouse; a pair of 19th-century iron gates came from Cardiff Docks.",
   "Muriau o’r 15fed ganrif hyd ddiwedd y 19eg; mae’r mur trwchus gogledd-ddwyreiniol, mur y cwrt gynt, yn cadw lle tân ac "
   "agoriadau wedi’u cau; erys sylfeini mur de-ddwyreiniol y cwrt o’r 15fed ganrif; mae mur bylchog yn rhedeg i’r "
   "de-orllewin o’r porthdy; daeth pâr o gatiau haearn o’r 19eg ganrif o Ddociau Caerdydd.",
   _LB + "15764")
_s("cb29-lewis-llandough", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llandough (Llan-Dôch), near Cowbridge", *_LEWIS,
   "A parish in the hundred of Cowbridge, 1¼ miles south of Cowbridge, separated from St Hilary by the river Ddaw, which "
   "winds along a beautiful little valley, richly wooded; on an eminence above the river, a little west of the village, are "
   "the remains of Llandough Castle, the castellated mansion successively the seat of the Welsh families of Vychan and "
   "Walche, incorporated with a modern residence; the church of St Dochdwy has a monument to the Walches with recumbent "
   "effigies of a man and his lady; south-east of the church are the remains of a small British camp, and within 400 yards "
   "many human bones have been found, thought to be of men killed in a battle between the natives and the early Norman "
   "settlers; the Rev. John Walters, an eminent Welsh divine and critic and author of an English and Welsh Dictionary, was "
   "for some time rector.",
   "Plwyf yng nghantref y Bont-faen, 1¼ milltir i’r de o’r Bont-faen, wedi’i wahanu oddi wrth Sain Hilari gan afon Ddawan, "
   "sy’n troelli ar hyd dyffryn bach hardd, coediog; ar ael uwchben yr afon, ychydig i’r gorllewin o’r pentref, mae olion "
   "Castell Llandochau, y plasty castellog a fu’n gartref i deuluoedd Cymreig Vychan a Walche yn eu tro, wedi’u cynnwys "
   "mewn tŷ modern; yn eglwys Sant Dochdwy mae cofeb i’r Walchiaid gyda delwau gorweddol o ŵr a’i wraig; i’r de-ddwyrain "
   "o’r eglwys mae olion gwersyll Brythonig bach, ac o fewn 400 llath cafwyd llawer o esgyrn dynol, y tybir eu bod o wŷr a "
   "laddwyd mewn brwydr rhwng y brodorion a’r Normaniaid cynnar; bu’r Parch. John Walters, diwinydd a beirniad Cymreig "
   "amlwg ac awdur Geiriadur Saesneg a Chymraeg, yn rheithor am gyfnod.",
   _BHO + "pp524-536")
_s("cb29-leland-carne", "Leland, Itinerary in Wales", "Leland, Itinerary in Wales",
   "The Itinerary in Wales of John Leland in or about the Years 1536–1539, Glamorgan, pp. 32–33 and 36", *_LEL,
   "Among the ‘Gentilmen dwelling in Weste Thawan bytwixt Thawan and Akin’: the heir of the Carnes (Richard) at a place "
   "called the Assche, with a park of fallow deer, and ‘Syr Edward Carne at Landoughe’; the same list names John Thomas, James Turberville and Edward Stradling dwelling in Llanilltud (‘Laniltute’) (pp. 32–33); among the notable bridges "
   "on the Thaw, below Cowbridge and Llanblethian, ‘Pont Landoughe of stone 3. quarters of a mile lower’ (p. 36).",
   "Ymhlith y ‘bonheddwyr yn byw yng Ngorllewin Ddawan rhwng Ddawan ac Ogwr’: etifedd y Carniaid (Richard) mewn lle a "
   "elwir yr Assche, gyda pharc o geirw brith, a ‘Syr Edward Carne yn Llandochau’; mae’r un rhestr yn enwi John Thomas, James Turberville ac Edward Stradling yn byw yn Llanilltud (tt. 32–33); ymhlith y pontydd nodedig ar "
   "afon Ddawan, islaw’r Bont-faen a Llanfleiddan, ‘Pont Llandochau o gerrig dri chwarter milltir yn is’ (t. 36).",
   _AO + "itineraryinwales00lelauoft")

# ---------- Hendy ----------
_s("cb29-cadw-hendy", "Cadw", "Cadw", "Hendy Earthwork: Scheduled Monument Full Report (CM097)", *_CADW,
   "Scheduled 9 November 1950; in the community of Llanedi, Carmarthenshire; the remains of an earthwork and stone-built "
   "enclosure whose date and exact nature are unknown, likely later prehistoric or medieval; about 25 yards square, with a "
   "bank on three sides and the river on the fourth; the bank rises about 12 feet above the ground outside but only about "
   "3 feet above the inside; of national importance, well preserved, with a strong chance of evidence for its date and use.",
   "Cofrestrwyd 9 Tachwedd 1950; yng nghymuned Llanedi, Sir Gaerfyrddin; olion clostir o bridd a cherrig nad yw ei ddyddiad "
   "na’i union natur yn hysbys, o’r cyfnod cynhanesyddol diweddar neu’r Oesoedd Canol yn ôl pob tebyg; tua 25 llath "
   "sgwâr, gyda chlawdd ar dair ochr a’r afon ar y bedwaredd; mae’r clawdd yn codi tua 12 troedfedd uwchben y tir y tu allan "
   "ond dim ond tua 3 troedfedd uwchben y tu mewn; o bwys cenedlaethol, wedi’i gadw’n dda, gyda phob siawns o dystiolaeth "
   "am ei ddyddiad a’i ddefnydd.",
   _SAM + "432")
_s("cb29-lewis-llanedy", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llanedy (Llan-Edi)", *_LEWIS,
   "A parish in the hundred of Carnawllon, Carmarthenshire, with 1,098 people; bounded by Llandeilo-Talybont and Llangennech on the south-west, Llandybie and Llannon on the north-west, and Bettws and Llangyfelach on the north-east; of its 5,200 acres about 1,800 arable, 2,000 pasture, 700 wood and 600–700 common; on the river Loughor, which separates it from Glamorgan; "
   "crossed by the road from Swansea to Llandeilo; nearly eight miles long and 1¼ broad, 5,200 acres; the Loughor winds "
   "along a rich, narrow vale on the south, and the Gwilly, a smaller stream, passes to the north; the surface high and hilly, the soil dry and light, very fertile in the tillage lands, with good crops of wheat, barley, oats and potatoes; mines of excellent anthracite coal, lately worked on a larger scale and "
   "exported; iron-ore and a good stone quarry; the Llanelly railway on the other side of the Loughor; a fair on 8 "
   "November; places of worship for Calvinistic Methodists, Particular Baptists and Independents, a National school and four Sunday schools; the living given by George IV to St David’s College, Lampeter; the church on a high hill overlooking the "
   "Loughor; in the hamlet of Gwilly a rock with a natural recess called Gwely Edi, the saint’s bed; the Rev. John Walters, "
   "author of Dissertations on the Welsh Language and a Welsh and English Dictionary, was born in 1721 at a cottage near "
   "Forest Hall in the parish.",
   "Plwyf yng nghantref Carnwyllion, Sir Gaerfyrddin, gyda 1,098 o bobl; yn ffinio â Llandeilo Tal-y-bont a Llangennech ar y de-orllewin, Llandybïe a Llan-non ar y gogledd-orllewin, a Betws a Llangyfelach ar y gogledd-ddwyrain; o’i 5,200 erw tua 1,800 yn dir âr, 2,000 yn borfa, 700 yn goed a 600–700 yn gomin; ar afon Llwchwr, sy’n ei wahanu oddi wrth Forgannwg; mae’r ffordd o "
   "Abertawe i Landeilo yn ei groesi; bron wyth milltir o hyd ac 1¼ o led, 5,200 erw; mae Llwchwr yn troelli ar hyd dyffryn "
   "bras, cul ar y de, a Gwili, nant lai, yn mynd heibio i’r gogledd; tir uchel a bryniog, pridd sych ac ysgafn, ffrwythlon iawn yn y tir âr, gyda chnydau da o wenith, haidd, ceirch a thatws; gweithfeydd glo carreg rhagorol, a weithid yn ddiweddar ar raddfa fwy a’u hallforio; mwyn haearn a "
   "chwarel gerrig dda; rheilffordd Llanelli ar ochr arall Llwchwr; ffair ar 8 Tachwedd; addoldai i’r Methodistiaid Calfinaidd, y Bedyddwyr Neilltuol a’r Annibynwyr, ysgol Genedlaethol a phedair ysgol Sul; rhoddwyd y fywoliaeth gan Siôr IV "
   "i Goleg Dewi Sant, Llanbedr; saif yr eglwys ar fryn uchel uwchben Llwchwr; yn nhreflan Gwili mae craig â chilfach naturiol "
   "o’r enw Gwely Edi; ganed y Parch. John Walters, awdur Dissertations on the Welsh Language a Geiriadur Cymraeg a "
   "Saesneg, yn 1721 mewn bwthyn ger Forest Hall yn y plwyf.",
   _BHO + "pp1-14")
_s("cb29-lloyd-carnwyllion", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 470, 618, 649, 659 and 719: Carnwyllion", *_LLOYD,
   "Between Loughor and Swansea a battle was fought on 1 January 1136 in which the Welsh had their first taste of victory, killing over 500 of their enemies, the signal for a general rising in South Wales; Gruffudd ap Rhys went to Gwynedd to seek the help of the sons of Gruffudd ap Cynan, and his wife Gwenllian, daughter of the king of Gwynedd, marched against the castle and town of Kidwelly, where Maurice of London met her a little north of the town; she was slain with her young son Morgan, and the battlefield still bears the name Maes Gwenllian (p. 470); on 2 July 1201 Maredudd ap Rhys, lord of Cantref "
   "Bychan and its castle of Llandovery, was killed in the commote of Carnwyllion by the followers of William of London, "
   "lord of Kidwelly (p. 618); at Aberdyfi in 1216 Rhys Gryg was given Cantref Mawr and Cantref Bychan, and with "
   "them Cydweli and Carnwyllion (p. 649); in August 1220 Llywelyn marched south and, arriving in the valley of the Tywi on the 29th, after a skirmish at Carmarthen persuaded Rhys Gryg to give up Kidwelly, Carnwyllion, Widigada and Gower (p. 659); in February and March 1257 Llywelyn ap Gruffudd’s army was busy between the "
   "Tywi and the Tawe, winning the Welsh of Gower, Kidwelly and Carnwyllion to his obedience (p. 719).",
   "Rhwng Casllwchwr ac Abertawe ymladdwyd brwydr ar 1 Ionawr 1136 lle cafodd y Cymry flas cyntaf ar fuddugoliaeth, gan ladd dros 500 o’u gelynion, yr arwydd i wrthryfel cyffredinol yn y De; aeth Gruffudd ap Rhys i Wynedd i geisio help meibion Gruffudd ap Cynan, a gorymdeithiodd ei wraig Gwenllian, merch brenin Gwynedd, yn erbyn castell a thref Cydweli, lle cyfarfu Maurice de Londres â hi ychydig i’r gogledd o’r dref; lladdwyd hi gyda’i mab ifanc Morgan, ac mae maes y frwydr yn dwyn yr enw Maes Gwenllian o hyd (t. 470); ar 2 Gorffennaf 1201 lladdwyd Maredudd ap Rhys, arglwydd y Cantref "
   "Bychan a’i gastell yn Llanymddyfri, yng nghwmwd Carnwyllion gan ddilynwyr William de Londres, arglwydd Cydweli "
   "(t. 618); yn Aberdyfi yn 1216 cafodd Rhys Gryg y Cantref Mawr a’r Cantref Bychan, a chyda hwy Gydweli a Charnwyllion "
   "(t. 649); ym mis Awst 1220 gorymdeithiodd Llywelyn tua’r de ac, wedi cyrraedd dyffryn Tywi ar y 29ain, ac wedi ysgarmes yng Nghaerfyrddin, perswadio Rhys Gryg i ildio Cydweli, Carnwyllion, Widigada a Gŵyr (t. 659); yn Chwefror a Mawrth 1257 roedd byddin Llywelyn ap Gruffudd yn brysur rhwng Tywi a Thawe, yn ennill Cymry "
   "Gŵyr, Cydweli a Charnwyllion i’w ufudd-dod (t. 719).",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb29-lloyd-carnwyll1", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. I, p. 269: Cantref Eginog and Carnwyllion", *_LLOYD,
   "The third cantref of Ystrad Tywi, Cantref Eginog, was known only by its three commotes, Cydweli, Carnwyllion and Gŵyr; "
   "Carnwyllion seems to have been carved out of Cydweli, and ‘the land of Carnwyll’ lay along the Llwchwr, ‘rising in "
   "mountainous masses which confronted the eastern sun’.",
   "Adwaenid trydydd cantref Ystrad Tywi, Cantref Eginog, wrth ei dri chwmwd yn unig, Cydweli, Carnwyllion a Gŵyr; mae’n "
   "debyg i Garnwyllion gael ei naddu o Gydweli, a gorweddai ‘tir Carnwyll’ ar hyd Llwchwr, ‘yn codi’n gruglwythi "
   "mynyddig yn wynebu haul y bore’.",
   _AO + "historyofwalesfr01lloyuoft")
_s("cb29-brut-carnwyllion", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, pp. 257, 285, 291 and 315: Carnwyllion in the years 1201, 1215, 1216 and 1223", *_BRUT,
   "1201: Maredudd son of Rhys, ‘the terror of his enemies, the love of his friends, being like a lightning of fire between "
   "armed hosts, the hope of the South Wales men’, was slain at Carnwyllion (p. 257); 1215: young Rhys gathered a great "
   "army and took Cydweli and Carnwyllion and burned the castle, then went into Gower and took the castle of Llwchwr "
   "(p. 285); 1216: at the sharing of the South, Rhys the Hoarse (Rhys Gryg) was given, with Cantref Mawr and Cantref "
   "Bychan, Cydweli and Carnwyllion (p. 291); 1223: Llywelyn son of Iorwerth sent his son Gruffudd with a large army, and "
   "Rhys the Hoarse and his men, to Carnwyllion to stop Earl William Marshal on his way (p. 315).",
   "1201: lladdwyd Maredudd ap Rhys, ‘dychryn ei elynion, cariad ei gyfeillion, fel mellten o dân rhwng lluoedd arfog, "
   "gobaith gwŷr y Deheubarth’, yng Ngharnwyllion (t. 257); 1215: casglodd Rhys Ieuanc fyddin fawr a chael Cydweli a "
   "Charnwyllion a llosgi’r castell, ac yna mynd i Ŵyr a chipio castell Llwchwr (t. 285); 1216: wrth rannu’r Deheubarth "
   "cafodd Rhys Gryg, gyda’r Cantref Mawr a’r Cantref Bychan, Gydweli a Charnwyllion (t. 291); 1223: anfonodd Llywelyn ab "
   "Iorwerth ei fab Gruffudd gyda byddin fawr, a Rhys Gryg a’i wŷr, i Garnwyllion i rwystro’r Iarll William Marshal ar ei "
   "ffordd (t. 315).",
   _AO + "brutytywysogiono00cara")


# ======================= Hen Domen =======================
LONG["hen-domen"] = _page([
    ("Hen Domen is a great earthen mound with its banks and ditches, standing in the fields about a mile north-north-west of the town of Montgomery, close to the border with England.[[cite:cb29-rcahmw-hendomen]] It was the first castle of Montgomery: the timber stronghold of Roger of Montgomery, which gave its name to a town, a stone castle and in the end a whole county.[[cite:g02-powys-hendomen,g05-coflein-hendomen]] Its Welsh name came from a later lord, Baldwin, and lives on in Trefaldwyn and in Maldwyn.[[cite:cb29-lloyd-montgomery,cb29-powys-hendomen4]]",
     "Twmpath pridd mawr gyda’i gloddiau a’i ffosydd yw Hen Domen, yn y caeau tua milltir i’r gogledd-gogledd-orllewin o dref Trefaldwyn, yn agos at y ffin â Lloegr.[[cite:cb29-rcahmw-hendomen]] Hwn oedd castell cyntaf Trefaldwyn: amddiffynfa bren Roger de Montgomery, a roes ei enw i dref, i gastell carreg ac yn y diwedd i sir gyfan.[[cite:g02-powys-hendomen,g05-coflein-hendomen]] Daeth ei enw Cymraeg oddi wrth arglwydd diweddarach, Baldwin, ac mae’n fyw o hyd yn Nhrefaldwyn ac ym Maldwyn.[[cite:cb29-lloyd-montgomery,cb29-powys-hendomen4]]"),
    ("|| Stands | About a mile north-north-west of Montgomery, Powys[[cite:cb29-rcahmw-hendomen]]",
     "|| Saif | Tua milltir i’r gogledd-gogledd-orllewin o Drefaldwyn, Powys[[cite:cb29-rcahmw-hendomen]]"),
    ("|| Built | Some time after 1070, by Roger of Montgomery, Earl of Shrewsbury[[cite:cb29-powys-hendomen1]]",
     "|| Codwyd | Rywbryd wedi 1070, gan Roger de Montgomery, Iarll Amwythig[[cite:cb29-powys-hendomen1]]"),
    ("|| Kind | A motte and bailey of earth and timber[[cite:cb29-cadw-hendomen]]",
     "|| Math | Mwnt a beili o bridd a phren[[cite:cb29-cadw-hendomen]]"),
    ("|| Mound | About 8 metres high and 40 metres across[[cite:g05-coflein-hendomen]]",
     "|| Twmpath | Tua 8 metr o uchder a 40 metr ar draws[[cite:g05-coflein-hendomen]]"),
    ("|| Followed by | The stone castle of Montgomery, begun in 1223[[cite:cb29-lloyd-montgomery,g05-coflein-hendomen]]",
     "|| Daeth ar ei ôl | Castell carreg Trefaldwyn, a ddechreuwyd yn 1223[[cite:cb29-lloyd-montgomery,g05-coflein-hendomen]]"),
    ("## A Hunting Ground on the Border",
     "## Tir Hela ar y Ffin"),
    ("Before the castle came, this was quiet border country. Domesday Book describes it as ‘a hunting ground in the wilderness’, held before the Normans by three thegns named Sennar, Oslac and Azor.[[cite:cb29-powys-hendomen1]] J. E. Lloyd called it the border forest which three English thegns had used as a great chase, not far from Chirbury, the church centre of a wide region.[[cite:cb29-lloyd-montgomery]]",
     "Cyn i’r castell ddod, gwlad dawel ar y ffin oedd hon. Disgrifia Llyfr Domesday hi fel ‘tir hela yn y diffeithwch’, a ddelid cyn y Normaniaid gan dri thegn o’r enw Sennar, Oslac ac Azor.[[cite:cb29-powys-hendomen1]] Galwodd J. E. Lloyd hi’n fforest y ffin a ddefnyddiasai tri thegn o Saeson yn helfa fawr, nid nepell o Chirbury, canolfan eglwysig bro eang.[[cite:cb29-lloyd-montgomery]]"),
    ("A little to the east runs Offa’s Dyke, which here still marks the line between Montgomeryshire and Shropshire, and between Wales and England.[[cite:cb29-powys-hendomen1]] Beside the mound lie fields older than the castle. Cadw protects them as the Hen Domen Pre-Conquest Fields, a field system of the early Middle Ages, and some of its ridge and furrow can still be seen.[[cite:cb29-cadw-hdfields]]",
     "Ychydig i’r dwyrain mae Clawdd Offa yn rhedeg, ac yma mae’n dal i nodi’r llinell rhwng Sir Drefaldwyn a Swydd Amwythig, a rhwng Cymru a Lloegr.[[cite:cb29-powys-hendomen1]] Wrth ymyl y twmpath mae caeau sy’n hŷn na’r castell. Mae Cadw yn eu gwarchod fel Caeau Hen Domen cyn y Goncwest, system gaeau o’r Oesoedd Canol cynnar, ac mae peth o’i chefnen a rhych i’w gweld o hyd.[[cite:cb29-cadw-hdfields]]"),
    ("-> place-offasdyke.html | Offa’s Dyke",
     "-> place-offasdyke.html | Clawdd Offa"),
    ("## Roger of Montgomery",
     "## Roger de Montgomery"),
    ("Roger came from Montgommery in Calvados, in Normandy. He did not cross to England until December 1067, a year after William the Conqueror was crowned.[[cite:g02-powys-hendomen]] William made him Earl of Shrewsbury, and some time after 1070 Roger raised this timber castle as a forward post from Shrewsbury, pushing towards Powys.[[cite:cb29-powys-hendomen1]] Coflein records that he was given wide lands here in 1071.[[cite:g05-coflein-hendomen]]",
     "O Montgommery yn Calvados, Normandi, y daeth Roger. Ni chroesodd i Loegr tan fis Rhagfyr 1067, flwyddyn wedi coroni Gwilym Goncwerwr.[[cite:g02-powys-hendomen]] Gwnaeth Gwilym ef yn Iarll Amwythig, a rywbryd wedi 1070 cododd Roger y castell pren hwn yn allbost blaen o Amwythig, yn gwthio tua Phowys.[[cite:cb29-powys-hendomen1]] Mae Coflein yn cofnodi iddo gael tiroedd eang yma yn 1071.[[cite:g05-coflein-hendomen]]"),
    ("He gave the new castle the name of his family’s seat in Normandy, and so a Norman name came to stand on Welsh soil.[[cite:cb29-lloyd-montgomery]] Between Shrewsbury and Montgomery the remains of some dozen smaller mottes still stand in the vale, earth and timber posts thrown up quickly along the road west.[[cite:cb29-powys-hendomen1]]",
     "Rhoddodd i’r castell newydd enw sedd ei deulu yn Normandi, ac felly daeth enw Normanaidd i sefyll ar dir Cymru.[[cite:cb29-lloyd-montgomery]] Rhwng Amwythig a Threfaldwyn mae olion rhyw ddwsin o fwntiau llai yn sefyll o hyd yn y dyffryn, pyst pridd a phren a godwyd ar frys ar hyd y ffordd tua’r gorllewin.[[cite:cb29-powys-hendomen1]]"),
    ("The place was well chosen. The Royal Commission wrote in 1911 that it enjoys a wide prospect of the vales of the Severn to the north and west, and of Chirbury to the east.[[cite:cb29-rcahmw-hendomen]] From the top of the wooden tower a watchman could see the shallow crossing of the Severn at Rhydwyman, Rhyd Chwima, a ford that played a great part in the history of this border for centuries.[[cite:g02-powys-hendomen]]",
     "Dewiswyd y lle’n dda. Ysgrifennodd y Comisiwn Brenhinol yn 1911 fod ganddo olwg eang dros ddyffrynnoedd Hafren i’r gogledd a’r gorllewin, a thros Chirbury i’r dwyrain.[[cite:cb29-rcahmw-hendomen]] O ben y tŵr pren gallai gwyliwr weld y groesfan fas dros Hafren yn Rhydwyman, Rhyd Chwima, rhyd a fu’n bwysig yn hanes y ffin hon am ganrifoedd.[[cite:g02-powys-hendomen]]"),
    ("## The Cymry Take the Castle, 1095",
     "## Y Cymry’n Cipio’r Castell, 1095"),
    ("Roger died in July 1094 and was buried in the abbey he had founded at Shrewsbury.[[cite:cb29-powys-hendomen3]] That year the Cymry rose across Wales, and the Norman castles of the west fell one after another.[[cite:cb29-lloyd-montgomery]] In 1095, with Roger’s son Hugh holding the motte, they came to Montgomery itself, took the castle and put its garrison to the sword.[[cite:cb29-powys-hendomen3]]",
     "Bu farw Roger ym mis Gorffennaf 1094 a’i gladdu yn yr abaty a sefydlodd yn Amwythig.[[cite:cb29-powys-hendomen3]] Y flwyddyn honno cododd y Cymry ar draws Cymru, a syrthiodd cestyll y Normaniaid yn y gorllewin y naill ar ôl y llall.[[cite:cb29-lloyd-montgomery]] Yn 1095, a Hugh fab Roger yn dal y mwnt, daethant i Drefaldwyn ei hun, cipio’r castell a lladd ei wŷr.[[cite:cb29-powys-hendomen3]]"),
    ("Lloyd called the capture of the border castle of Montgomery the deed of daring that convinced King William Rufus he must throw the power of the crown into the balance. The king’s army entered North Wales in October, with woodcutters clearing the thickets that gave the Cymry their cover, but the campaign did not close as the king had planned.[[cite:cb29-lloyd-montgomery]]",
     "Galwodd Lloyd gipio castell ffin Trefaldwyn yn weithred feiddgar a argyhoeddodd y Brenin Gwilym Goch fod rhaid iddo daflu grym y goron i’r glorian. Aeth byddin y brenin i ogledd Cymru ym mis Hydref, gyda thorwyr coed yn clirio’r drysni a roddai gysgod i’r Cymry, ond ni ddaeth yr ymgyrch i ben fel y bwriadodd y brenin.[[cite:cb29-lloyd-montgomery]]"),
    ("## Castell Baldwyn",
     "## Castell Baldwyn"),
    ("Roger’s family did not keep Montgomery long. His son Robert of Bellême rose against Henry I and in 1102 lost his lands in England and the March. Ten years later he was taken prisoner, and he was kept a prisoner until his death.[[cite:cb29-powys-hendomen3,cb29-lloyd-montgomery]] Henry I then gave Montgomery to Baldwin de Boilers, before 1121.[[cite:cb29-lloyd-montgomery]]",
     "Ni chadwodd teulu Roger Drefaldwyn yn hir. Cododd ei fab Robert de Bellême yn erbyn Harri I ac yn 1102 collodd ei diroedd yn Lloegr a’r Mers. Ddeng mlynedd yn ddiweddarach fe’i daliwyd, a’i gadw’n garcharor hyd ei farw.[[cite:cb29-powys-hendomen3,cb29-lloyd-montgomery]] Rhoddodd Harri I Drefaldwyn wedyn i Baldwin de Boilers, cyn 1121.[[cite:cb29-lloyd-montgomery]]"),
    ("From Baldwin the Cymry named the castle Castell Baldwyn. Lloyd explained that Tre Faldwyn, the town of Baldwin, properly meant the township and came into use later, and Baldwin’s name also gave Maldwyn to the county.[[cite:cb29-lloyd-montgomery,cb29-powys-hendomen4]] The de Boulers held the motte until 1207, with only a fraction of Roger’s old lands, and after them it went back to the crown.[[cite:cb29-powys-hendomen3]] In the later 12th century a small borough grew up outside the castle gate.[[cite:g05-coflein-hendomen]]",
     "Ar ôl Baldwin enwodd y Cymry’r castell yn Gastell Baldwyn. Esboniodd Lloyd mai’r drefgordd oedd ystyr briodol Tre Faldwyn, tref Baldwin, ac iddo ddod i arfer yn ddiweddarach, a rhoddodd enw Baldwin Faldwyn i’r sir hefyd.[[cite:cb29-lloyd-montgomery,cb29-powys-hendomen4]] Daliodd teulu de Boulers y mwnt hyd 1207, gyda dim ond cyfran o hen diroedd Roger, ac wedyn aeth yn ôl i’r goron.[[cite:cb29-powys-hendomen3]] Yn ail hanner y 12fed ganrif tyfodd bwrdeistref fechan y tu allan i borth y castell.[[cite:g05-coflein-hendomen]]"),
    ("Powys pressed hard on this border. Brut y Tywysogion records that in 1151 Llywelyn, son of Madog ap Maredudd of Powys, killed Stephen, son of Baldwin.[[cite:cb29-brut-1151]] Lloyd identified Stephen as the lord of Montgomery, and dated the deed to 1152.[[cite:cb29-lloyd-montgomery]] By 1215 the land around the castle was in Welsh hands again.[[cite:cb29-powys-hendomen4]]",
     "Pwysai Powys yn drwm ar y ffin hon. Cofnoda Brut y Tywysogion i Lywelyn, mab Madog ap Maredudd o Bowys, ladd Stephen fab Baldwin yn 1151.[[cite:cb29-brut-1151]] Adnabu Lloyd Stephen fel arglwydd Trefaldwyn, a dyddio’r weithred i 1152.[[cite:cb29-lloyd-montgomery]] Erbyn 1215 roedd y tir o gwmpas y castell yn nwylo’r Cymry eto.[[cite:cb29-powys-hendomen4]]"),
    ("-> person-madog-ap-maredudd.html | Madog ap Maredudd of Powys",
     "-> person-madog-ap-maredudd.html | Madog ap Maredudd o Bowys"),
    ("## New Montgomery, 1223",
     "## Trefaldwyn Newydd, 1223"),
    ("In September 1223 Llywelyn ap Iorwerth laid siege to the castle of Builth. A royal army relieved it and then marched north to Montgomery. There it was resolved that this key place should be taken over by the crown and made a border stronghold of the first rank, and the walls and towers of New Montgomery began to rise on the narrow, steep ridge above the vale of the Camlad.[[cite:cb29-lloyd-montgomery]]",
     "Ym Medi 1223 gwarchaeodd Llywelyn ab Iorwerth ar gastell Llanfair-ym-Muallt. Daeth byddin y brenin i’w achub ac yna gorymdeithio tua’r gogledd i Drefaldwyn. Yno penderfynwyd y byddai’r goron yn cymryd y lle allweddol hwn a’i wneud yn amddiffynfa ffin o’r radd flaenaf, a dechreuodd muriau a thyrau’r Drefaldwyn Newydd godi ar y grib gul, serth uwchben dyffryn Camlad.[[cite:cb29-lloyd-montgomery]]"),
    ("The new castle was built about a mile to the south.[[cite:g02-powys-hendomen]] The royal rolls of those months speak of ‘New’ Montgomery, and Lloyd saw that this leaves no doubt that the former castle and town stood elsewhere, most likely at Hen Domen.[[cite:cb29-lloyd-montgomery]] The old motte may still have been held for a time, because the ford of Rhydwyman cannot be seen from the new castle. The parish church of St Nicholas was built in the new town between 1223 and 1227.[[cite:cb29-powys-hendomen4]]",
     "Codwyd y castell newydd tua milltir i’r de.[[cite:g02-powys-hendomen]] Mae rholiau’r brenin o’r misoedd hynny yn sôn am Drefaldwyn ‘Newydd’, a gwelodd Lloyd nad oes amheuaeth felly fod yr hen gastell a’r dref yn rhywle arall, yn Hen Domen yn ôl pob tebyg.[[cite:cb29-lloyd-montgomery]] Efallai y daliwyd yr hen fwnt am gyfnod o hyd, gan na ellir gweld rhyd Rhydwyman o’r castell newydd. Codwyd eglwys blwyf Sant Nicolas yn y dref newydd rhwng 1223 a 1227.[[cite:cb29-powys-hendomen4]]"),
    ("Llywelyn did not leave Montgomery in peace. In 1231, the Brut says, he burned the town and castle of Baldwin, with Radnor, Hay and Brecon, and razed the castles to the ground.[[cite:cb29-brut-1231]] Cadw records that the new castle stood against attacks by Llywelyn in 1228 and 1231, and by his son Dafydd in 1245.[[cite:g02-cadw-montgomery]]",
     "Ni adawodd Llywelyn Drefaldwyn mewn heddwch. Yn 1231, medd y Brut, llosgodd dref a chastell Baldwin, gyda Maesyfed, y Gelli ac Aberhonddu, a bwrw’r cestyll i’r llawr.[[cite:cb29-brut-1231]] Cofnoda Cadw i’r castell newydd sefyll yn erbyn ymosodiadau gan Lywelyn yn 1228 a 1231, a chan ei fab Dafydd yn 1245.[[cite:g02-cadw-montgomery]]"),
    ("-> place-montgomery-castle.html | Montgomery Castle, which took its place",
     "-> place-montgomery-castle.html | Castell Trefaldwyn, a ddaeth yn ei le"),
    ("-> person-llywelyn-fawr.html | Llywelyn ap Iorwerth",
     "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth"),
    ("## The Ford of Rhyd Chwima",
     "## Rhyd Chwima"),
    ("The ford below Hen Domen became a meeting place between Welsh princes and English kings. On 25 June 1259 royal commissioners renewed the truce with Llywelyn ap Gruffudd at Rhyd Chwima, ‘the ford of Montgomery’, which, Lloyd wrote, witnessed so many agreements of the kind.[[cite:cb29-lloyd-rhydchwima]]",
     "Daeth y rhyd islaw Hen Domen yn fan cyfarfod rhwng tywysogion Cymru a brenhinoedd Lloegr. Ar 25 Mehefin 1259 adnewyddodd comisiynwyr y brenin y cadoediad â Llywelyn ap Gruffudd yn Rhyd Chwima, ‘rhyd Trefaldwyn’, a welodd, meddai Lloyd, gynifer o gytundebau o’r fath.[[cite:cb29-lloyd-rhydchwima]]"),
    ("Its greatest day came in 1267. On 29 September the prince of Wales did homage and swore fealty at Rhyd Chwima, and so sealed the Treaty of Montgomery. Lloyd called the treaty a remarkable triumph for Llywelyn, in the completeness with which it recognised his claims.[[cite:cb29-lloyd-rhydchwima]]",
     "Daeth ei ddydd mwyaf yn 1267. Ar 29 Medi gwnaeth tywysog Cymru wrogaeth a thyngu llw yn Rhyd Chwima, a selio felly Gytundeb Trefaldwyn. Galwodd Lloyd y cytundeb yn fuddugoliaeth ryfeddol i Lywelyn, yn y modd cyflawn y cydnabu ei hawliau.[[cite:cb29-lloyd-rhydchwima]]"),
    ("-> event-treaty-of-montgomery.html | The Treaty of Montgomery, 1267",
     "-> event-treaty-of-montgomery.html | Cytundeb Trefaldwyn, 1267"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru"),
    ("## Thirty Summers of Digging",
     "## Deg Haf ar Hugain o Gloddio"),
    ("When the Royal Commission visited on 24 June 1909, it found a mound about 30 feet high with a flat top 22 feet across, cut off from its inner court by a deep moat. The court covered about a third of an acre inside a rampart and ditch, and a second deep ditch and rampart ringed the whole castle.[[cite:cb29-rcahmw-hendomen]]",
     "Pan ymwelodd y Comisiwn Brenhinol ar 24 Mehefin 1909, cafodd dwmpath tua 30 troedfedd o uchder gyda chopa gwastad 22 troedfedd ar draws, wedi’i dorri oddi wrth ei gwrt mewnol gan ffos ddofn. Roedd y cwrt yn ymestyn dros ryw draean erw o fewn rhagfur a ffos, ac amgylchynai ail ffos ddofn a rhagfur y castell cyfan.[[cite:cb29-rcahmw-hendomen]]"),
    ("In 1960 Philip Barker and Robert Higham began to dig here with their team, mostly in the summer months. The work went on for some thirty years, the longest dig of its kind in the country, until it stopped in the early 1990s for want of funding.[[cite:cb29-powys-hendomen3]] Coflein calls Hen Domen the most fully excavated timber castle in Britain.[[cite:g05-coflein-hendomen]] The results were published by the Royal Archaeological Institute in 1982, with a summary report in 1988.[[cite:cb29-powys-hendomen4]]",
     "Yn 1960 dechreuodd Philip Barker a Robert Higham gloddio yma gyda’u tîm, yn yr hafau gan amlaf. Parhaodd y gwaith am ryw ddeng mlynedd ar hugain, y cloddio hwyaf o’i fath yn y wlad, nes iddo ddod i ben yn gynnar yn y 1990au am nad oedd arian.[[cite:cb29-powys-hendomen3]] Mae Coflein yn galw Hen Domen y castell pren a gloddiwyd fwyaf helaeth ym Mhrydain.[[cite:g05-coflein-hendomen]] Cyhoeddwyd y canlyniadau gan y Royal Archaeological Institute yn 1982, gydag adroddiad cryno yn 1988.[[cite:cb29-powys-hendomen4]]"),
    ("Cadw explains what such a castle was: a tall mound of soil, the motte, with one or more banked yards, the bailey, beside it, all strengthened with ditches, palisades and a tower on the mound. It schedules Hen Domen as a monument of national importance, well preserved, with evidence still in the ground of how and when it was built and used.[[cite:cb29-cadw-hendomen]]",
     "Mae Cadw yn esbonio beth oedd castell o’r fath: twmpath uchel o bridd, y mwnt, gydag un neu ragor o iardiau â chloddiau, y beili, wrth ei ymyl, y cyfan wedi’i gryfhau â ffosydd, palisadau a thŵr ar y twmpath. Mae’n cofrestru Hen Domen yn heneb o bwys cenedlaethol, wedi’i chadw’n dda, gyda thystiolaeth o hyd yn y ddaear o sut a phryd y’i codwyd ac y’i defnyddiwyd.[[cite:cb29-cadw-hendomen]]"),
    ("The mound stands beside the narrow lane that links the B4385 and the B4388 roads out of Montgomery. You can see the mound from the lane. It stands on private land, so ask the owner’s permission before entering the field.[[cite:cb29-powys-hendomen1]] From the castle on the crag in the town, the walk north leads back to the place where Montgomery began.",
     "Saif y twmpath wrth y lôn gul sy’n cysylltu ffyrdd y B4385 a’r B4388 allan o Drefaldwyn. Gallwch weld y twmpath o’r lôn. Mae ar dir preifat, felly gofynnwch am ganiatâd y perchennog cyn mynd i’r cae.[[cite:cb29-powys-hendomen1]] O’r castell ar y graig yn y dref, mae’r daith tua’r gogledd yn arwain yn ôl i’r man lle dechreuodd Trefaldwyn."),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> town-montgomery.html | The town of Montgomery",
     "-> town-montgomery.html | Tref Trefaldwyn"),
])


# ======================= Hay Tump =======================
LONG["hay-tump"] = _page([
    ("Hay Tump is a small, steep castle mound on the western edge of Hay-on-Wye, near the Swan Hotel and close to St Mary’s church, above the place where the Cogin Brook runs into the Wye.[[cite:cb29-cadw-haytump]] It is probably the first castle of Hay, older than the stone castle in the middle of the town, and Cadw notes that it may be the castle of Hay written of in the reign of Henry I, between 1100 and 1135.[[cite:cb29-cadw-haytump]]",
     "Twmpath castell bach, serth ar ymyl orllewinol y Gelli Gandryll yw Hay Tump, ger Gwesty’r Swan ac yn agos at eglwys y Santes Fair, uwchben y man lle mae nant Cogin yn llifo i afon Gwy.[[cite:cb29-cadw-haytump]] Hwn yn ôl pob tebyg oedd castell cyntaf y Gelli, yn hŷn na’r castell carreg yng nghanol y dref, ac mae Cadw yn nodi efallai mai hwn yw castell y Gelli a enwir yn nheyrnasiad Harri I, rhwng 1100 a 1135.[[cite:cb29-cadw-haytump]]"),
    ("|| Stands | Near the Swan Hotel and St Mary’s church, Hay-on-Wye, Powys[[cite:cb29-cadw-haytump,cb29-leland-hay]]",
     "|| Saif | Ger Gwesty’r Swan ac eglwys y Santes Fair, y Gelli Gandryll, Powys[[cite:cb29-cadw-haytump,cb29-leland-hay]]"),
    ("|| Kind | A motte, with traces of its ditch[[cite:cb29-cadw-haytump]]",
     "|| Math | Mwnt, gydag olion ei ffos[[cite:cb29-cadw-haytump]]"),
    ("|| Size | About 21 metres across the top and 4.5 metres high[[cite:cb29-cadw-haytump]]",
     "|| Maint | Tua 21 metr ar draws y copa a 4.5 metr o uchder[[cite:cb29-cadw-haytump]]"),
    ("|| Held for | Bernard de Neufmarché, by William Revel[[cite:cb29-lloyd-haie]]",
     "|| Daliwyd dros | Bernard de Neufmarché, gan William Revel[[cite:cb29-lloyd-haie]]"),
    ("|| Protected | A scheduled monument (BR077)[[cite:cb29-cadw-haytump]]",
     "|| Gwarchodir | Heneb gofrestredig (BR077)[[cite:cb29-cadw-haytump]]"),
    ("## Brycheiniog and the Normans",
     "## Brycheiniog a’r Normaniaid"),
    ("Hay stands at the eastern edge of the old kingdom of Brycheiniog, where the Wye leaves Wales for Herefordshire.[[cite:cb29-lewis-hay]] The Norman lord who took that kingdom was Bernard de Neufmarché. In the year 1093, which Brut y Tywysogion counts as 1091, Rhys ap Tewdwr, king of South Wales, was killed by the French who had settled in Brycheiniog, ‘and then fell the kingdom of the Britons’.[[cite:cb29-brut-1091]]",
     "Saif y Gelli ar ymyl ddwyreiniol hen deyrnas Brycheiniog, lle mae Gwy yn gadael Cymru am Swydd Henffordd.[[cite:cb29-lewis-hay]] Yr arglwydd Normanaidd a gipiodd y deyrnas honno oedd Bernard de Neufmarché. Yn y flwyddyn 1093, a gyfrif Brut y Tywysogion yn 1091, lladdwyd Rhys ap Tewdwr, brenin Deheubarth, gan y Ffrancwyr a ymsefydlasai ym Mrycheiniog, ‘ac yna y syrthiodd teyrnas y Brytaniaid’.[[cite:cb29-brut-1091]]"),
    ("Bernard shared the conquered land among his knights. Picard held Tretower and Robert of Turbeville held Crickhowell. Lloyd wrote that La Haie Taillée, ‘the clipped hedge’, a name the Cymry rendered Y Gelli Gandryll, was the seat of another castle, held for Bernard by William Revel. Before long the fief came back to the chief lord and became part of his own land.[[cite:cb29-lloyd-haie]] The ‘fee of William Revel’ is named in a record of 1121.[[cite:cb29-lloyd-haie]] The English name, Hay, echoes the same hedge: Samuel Lewis took it to come from the Norman word haier, to enclose, and it was once written Haia.[[cite:cb29-lewis-hay]]",
     "Rhannodd Bernard y tir a gipiwyd rhwng ei farchogion. Daliai Picard Dretŵr a daliai Robert de Turbeville Grucywel. Ysgrifennodd Lloyd mai La Haie Taillée, ‘y gwrych tociedig’, enw a drodd y Cymry yn Y Gelli Gandryll, oedd sedd castell arall, a ddelid dros Bernard gan William Revel. Cyn hir aeth y ffi yn ôl i’r prif arglwydd a dod yn rhan o’i dir ei hun.[[cite:cb29-lloyd-haie]] Enwir ‘ffi William Revel’ mewn cofnod o 1121.[[cite:cb29-lloyd-haie]] Mae’r enw Saesneg, Hay, yn adleisio’r un gwrych: tybiai Samuel Lewis ei fod yn dod o’r gair Normanaidd haier, amgáu, ac fe’i hysgrifennid gynt yn Haia.[[cite:cb29-lewis-hay]]"),
    ("-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, king of South Wales",
     "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, brenin Deheubarth"),
    ("## William Revel and St Mary’s",
     "## William Revel ac Eglwys y Santes Fair"),
    ("The church beside the mound belongs to the same beginning. William Revel gave the church of St Mary ‘at the Hay’ to the Benedictine priory at Brecon, with the consent of his lord Bernard, who was present at its dedication.[[cite:cb29-lewis-hay]] Bernard, bishop of St Davids from 1116 to 1149, confirmed the gift.[[cite:cb29-jones-hay]]",
     "Mae’r eglwys wrth ymyl y twmpath yn perthyn i’r un dechreuad. Rhoddodd William Revel eglwys y Santes Fair ‘yn y Gelli’ i briordy’r Benedictiaid yn Aberhonddu, â chaniatâd ei arglwydd Bernard, a oedd yn bresennol yn ei chysegru.[[cite:cb29-lewis-hay]] Cadarnhaodd Bernard, esgob Tyddewi o 1116 hyd 1149, y rhodd.[[cite:cb29-jones-hay]]"),
    ("Theophilus Jones printed the list of what Revel gave with it: the tithes of corn, hay, chickens, calves, lambs, wool, cheese, flax and underwood, with the rents owed by the Welshmen of the lordship.[[cite:cb29-jones-hay]] So the Cymry were there from the first, farming the land around the new castle and paying their rents to its church.[[cite:cb29-jones-hay]] Lewis wrote that Bernard first granted the manor of Hay to Sir Philip Walwyn, but that Walwyn did not hold it long: the church grant shows Bernard as lord of the whole domain.[[cite:cb29-lewis-hay]]",
     "Argraffodd Theophilus Jones y rhestr o’r hyn a roes Revel gyda hi: degwm yr ŷd, y gwair, y cywion, y lloi, yr ŵyn, y gwlân, y caws, y llin a’r prysgwydd, gyda’r rhenti oedd yn ddyledus gan Gymry’r arglwyddiaeth.[[cite:cb29-jones-hay]] Felly roedd y Cymry yno o’r dechrau, yn ffermio’r tir o gwmpas y castell newydd ac yn talu eu rhenti i’w eglwys.[[cite:cb29-jones-hay]] Ysgrifennodd Lewis i Bernard roi maenor y Gelli gyntaf i Syr Philip Walwyn, ond na fu Walwyn yn ei dal yn hir: mae rhodd yr eglwys yn dangos Bernard yn arglwydd ar yr holl dir.[[cite:cb29-lewis-hay]]"),
    ("## Leland’s Round Hill",
     "## Bryn Crwn Leland"),
    ("John Leland, the king’s antiquary, rode to Hay in the reign of Henry VIII. He had trouble with his horse at the ford of the Wye, because he did not know the crossing, and came into the town at dusk.[[cite:cb29-leland-hay]] He found the mark of a strong wall with three gates and a postern, and a castle that had once been right stately.[[cite:cb29-leland-hay]]",
     "Marchogodd John Leland, hynafiaethydd y brenin, i’r Gelli yn nheyrnasiad Harri VIII. Cafodd drafferth gyda’i geffyl yn rhyd Gwy, am nad adwaenai’r groesfan, a daeth i’r dref gyda’r cyfnos.[[cite:cb29-leland-hay]] Cafodd ôl mur cryf â thri phorth a dôr gefn, a chastell a fu unwaith yn urddasol iawn.[[cite:cb29-leland-hay]]"),
    ("Inside the walls there was only one poor parish. Out in the suburb beside the Wye stood a fair parish church, and a chapel where Leland heard Mass on the Sunday. The town still kept its market. It had belonged to the Duke of Buckingham, and in Leland’s day it belonged to the duke’s son, Lord Stafford.[[cite:cb29-leland-hay]]",
     "O fewn y muriau nid oedd ond un plwyf tlawd. Allan yn y faestref wrth ymyl Gwy safai eglwys blwyf deg, a chapel lle clywodd Leland yr offeren ar y Sul. Cadwai’r dref ei marchnad o hyd. Bu’n eiddo i Ddug Buckingham, ac yn amser Leland roedd yn eiddo i fab y dug, yr Arglwydd Stafford.[[cite:cb29-leland-hay]]"),
    ("Then he described the Tump: ‘Not far from the paroche chirch in the suburbe is a great rounde hille of yerth cast up by mennes hondes other for a wynd mille to stond apon, or rather for sum fortres of bataille.’[[cite:cb29-leland-hay]] Leland had read the mound rightly. Samuel Lewis repeated his words in 1849, and added that the mound was once perhaps the site of a prison for the lordship of Hay.[[cite:cb29-lewis-hay]]",
     "Yna disgrifiodd y Tump: ‘nid nepell o eglwys y plwyf yn y faestref mae bryn crwn mawr o bridd a godwyd gan ddwylo dynion naill ai i felin wynt sefyll arno, neu’n hytrach i ryw amddiffynfa ryfel.’[[cite:cb29-leland-hay]] Darllenodd Leland y twmpath yn gywir. Ailadroddodd Samuel Lewis ei eiriau yn 1849, gan ychwanegu efallai mai yno y bu carchar arglwyddiaeth y Gelli unwaith.[[cite:cb29-lewis-hay]]"),
    ("Leland also wrote that the walled town was ‘wonderfully decaied’, and ‘The ruine is adscribid to Oene Glindour’.[[cite:cb29-leland-hay]] A document dated at Devynock in September 1403 shows that many people of the lordship of Hay were suspected of favouring the cause of the Cymry in Glyndŵr’s rising.[[cite:cb29-lewis-hay]]",
     "Ysgrifennodd Leland hefyd fod y dref furiog wedi ‘dadfeilio’n rhyfeddol’, a ‘priodolir yr adfail i Owain Glyndŵr’.[[cite:cb29-leland-hay]] Mae dogfen a ddyddiwyd yn Nefynnog ym Medi 1403 yn dangos bod llawer o bobl arglwyddiaeth y Gelli dan amheuaeth o gefnogi achos y Cymry yng ngwrthryfel Glyndŵr.[[cite:cb29-lewis-hay]]"),
    ("-> person-owain-glyndwr.html | Owain Glyndŵr",
     "-> person-owain-glyndwr.html | Owain Glyndŵr"),
    ("## A Town Between Three Counties",
     "## Tref Rhwng Tair Sir"),
    ("Hay grew up where three lands meet. The town stands on the south bank of the Wye, which here divides Breconshire from Radnorshire, and the little river Dulas marks its eastern side, dividing it from Herefordshire.[[cite:cb29-lewis-hay]] Leland saw the Dulas run straight through the town and into the Wye outside the east gate.[[cite:cb29-leland-hay]]",
     "Tyfodd y Gelli lle mae tair gwlad yn cyfarfod. Saif y dref ar lan ddeheuol Gwy, sydd yma’n gwahanu Sir Frycheiniog a Sir Faesyfed, ac mae afon fach Dulas yn nodi ei hochr ddwyreiniol, gan ei gwahanu oddi wrth Swydd Henffordd.[[cite:cb29-lewis-hay]] Gwelodd Leland y Dulas yn rhedeg yn syth drwy’r dref ac i Wy y tu allan i’r porth dwyreiniol.[[cite:cb29-leland-hay]]"),
    ("The ground here was old before any castle. Leland was told that Roman coins were often turned up by the plough in the fields nearby, and that the country people called them ‘the Jewis mony’. Looking out of the west gate, he could plainly see ‘Artures Hille’ and the other banks beyond.[[cite:cb29-leland-hay]] The name of King Arthur was already set on the hills around Hay when Leland passed.[[cite:cb29-leland-hay]]",
     "Roedd y tir yma’n hen cyn unrhyw gastell. Dywedwyd wrth Leland fod yr aradr yn aml yn troi darnau arian Rhufeinig i fyny yn y caeau gerllaw, a bod pobl y wlad yn eu galw’n ‘arian yr Iddewon’. Wrth edrych allan o’r porth gorllewinol, gallai weld yn amlwg ‘Bryn Arthur’ a’r cloddiau eraill y tu hwnt.[[cite:cb29-leland-hay]] Roedd enw’r Brenin Arthur eisoes ar y bryniau o gwmpas y Gelli pan aeth Leland heibio.[[cite:cb29-leland-hay]]"),
    ("The stone castle that followed the Tump was the work of the de Breos lords. All the old accounts agreed that William de Breos raised it, and the people of the place held that his wife, Maud de St Valery, whom the Cymry called Moll Walbee, built it in a single night by her own great strength.[[cite:cb29-lewis-hay]]",
     "Gwaith arglwyddi de Breos oedd y castell carreg a ddaeth ar ôl y Tump. Cytunai’r holl hen hanesion mai William de Breos a’i cododd, a daliai pobl y lle i’w wraig, Maud de St Valery, a alwai’r Cymry yn Moll Walbee, ei godi mewn un noson trwy ei nerth mawr ei hun.[[cite:cb29-lewis-hay]]"),
    ("## The Wars for Hay",
     "## Y Rhyfeloedd am y Gelli"),
    ("When the stone castle rose in the town, the Tump was left behind, but the town around it was fought over again and again. In July and August 1216 King John, failing to make Reginald de Breos submit, burned his castles of Hay and Radnor.[[cite:cb29-lloyd-1216]] In 1231 Llywelyn ap Iorwerth burned the Gelli together with Radnor, Brecon and Montgomery, and razed the castles.[[cite:cb29-brut-1231]]",
     "Pan gododd y castell carreg yn y dref, gadawyd y Tump ar ôl, ond bu ymladd dro ar ôl tro am y dref o’i gwmpas. Ym mis Gorffennaf ac Awst 1216, a’r Brenin John yn methu â chael Reginald de Breos i ymostwng, llosgodd ei gestyll yn y Gelli a Maesyfed.[[cite:cb29-lloyd-1216]] Yn 1231 llosgodd Llywelyn ab Iorwerth y Gelli ynghyd â Maesyfed, Aberhonddu a Threfaldwyn, a bwrw’r cestyll i lawr.[[cite:cb29-brut-1231]]"),
    ("Lewis wrote that in 1233 Llywelyn took the castle of Hay with all the other English castles of Brycheiniog except Brecon itself.[[cite:cb29-lewis-hay]] In February 1264 the Lord Edward and the Marcher lords captured the Bohun castles of Huntington and Hay.[[cite:cb14-lloyd-1264]] Lewis adds that after Edward was taken prisoner, the forces of Llywelyn ap Gruffudd and the barons under Simon de Montfort won Hay back and set it on fire.[[cite:cb29-lewis-hay]]",
     "Ysgrifennodd Lewis i Lywelyn gipio castell y Gelli yn 1233 gyda holl gestyll eraill y Saeson ym Mrycheiniog ac eithrio Aberhonddu ei hun.[[cite:cb29-lewis-hay]] Yn Chwefror 1264 cipiodd yr Arglwydd Edward ac arglwyddi’r Mers gestyll y Bohuniaid yn Huntington a’r Gelli.[[cite:cb14-lloyd-1264]] Ychwanega Lewis, wedi i Edward gael ei ddal, i luoedd Llywelyn ap Gruffudd a’r barwniaid dan Simon de Montfort ennill y Gelli’n ôl a’i rhoi ar dân.[[cite:cb29-lewis-hay]]"),
    ("-> place-hay-castle.html | Hay Castle, the stone castle in the town",
     "-> place-hay-castle.html | Castell y Gelli, y castell carreg yn y dref"),
    ("-> person-llywelyn-fawr.html | Llywelyn ap Iorwerth",
     "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth"),
    ("## The Mound Today",
     "## Y Twmpath Heddiw"),
    ("Cadw describes a small motte, about 21 metres across the summit and 4.5 metres high, with steep sides and traces of a ditch on the west. It stands on level ground north-east of a small, steep valley, above the meeting of the Cogin Brook and the Wye.[[cite:cb29-cadw-haytump]]",
     "Mae Cadw yn disgrifio mwnt bach, tua 21 metr ar draws y copa a 4.5 metr o uchder, gydag ochrau serth ac olion ffos ar y gorllewin. Saif ar dir gwastad i’r gogledd-ddwyrain o gwm bach serth, uwchben cymer nant Cogin a Gwy.[[cite:cb29-cadw-haytump]]"),
    ("The old watch post was used once more in the Second World War. An observation tower was built on the west side of the summit, and its traces remain: a hollow about 3 metres wide and 1 metre deep, and a square concrete pad with an iron pole set in it.[[cite:cb29-cadw-haytump]] Cadw schedules the Tump as a monument of national importance, well preserved and likely to hold the remains of its timber buildings and the layers of its use.[[cite:cb29-cadw-haytump]]",
     "Defnyddiwyd yr hen bost gwylio unwaith eto yn yr Ail Ryfel Byd. Codwyd tŵr gwylio ar ochr orllewinol y copa, ac erys ei olion: pant tua 3 metr o led ac 1 metr o ddyfnder, a llawr concrit sgwâr gyda pholyn haearn ynddo.[[cite:cb29-cadw-haytump]] Mae Cadw yn cofrestru’r Tump yn heneb o bwys cenedlaethol, wedi’i chadw’n dda ac yn debyg o gadw olion ei hadeiladau pren a haenau ei defnydd.[[cite:cb29-cadw-haytump]]"),
    ("## A Mark Point for Watkins",
     "## Marcbwynt i Watkins"),
    ("Hay Tump has a place in another story too. Alfred Watkins of Hereford, who set out his idea of old straight tracks in Early British Trackways (1922), counted mounds called tump, twt, tomen and the like among his mark points.[[cite:ley-ebt]] On one of his plates he drew a line from ‘Hay Tump (near church ford) to Pen-y-Beacon, on to Castle Tump, Rhos-goch’, one of eight lines he traced through the old chapel site of Capel-y-tair-ywen below the northern edge of the Black Mountains.[[cite:cb29-watkins-hay]]",
     "Mae gan Hay Tump le mewn stori arall hefyd. Cyfrifai Alfred Watkins o Henffordd, a osododd ei syniad am hen lwybrau syth yn Early British Trackways (1922), dwmpathau o’r enw tump, twt, tomen a’u tebyg ymhlith ei farcbwyntiau.[[cite:ley-ebt]] Ar un o’i blatiau tynnodd linell o ‘Hay Tump (ger rhyd yr eglwys) i Ben-y-Beacon, ac ymlaen i Castle Tump, Rhos-goch’, un o wyth llinell a olrheiniodd drwy hen safle capel Capel-y-tair-ywen islaw ymyl ogleddol y Mynydd Du.[[cite:cb29-watkins-hay]]"),
    ("-> story-leys.html | Alfred Watkins and the leys",
     "-> story-leys.html | Alfred Watkins a’r leys"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> town-hay-on-wye.html | The town of Hay-on-Wye",
     "-> town-hay-on-wye.html | Tref y Gelli Gandryll"),
])


# ======================= Lampeter Castle =======================
LONG["lampeter-castle"] = _page([
    ("Lampeter Castle is a large earthen mound, also called Stephen’s Castle, in the grounds of the old college at Lampeter, Llanbedr Pont Steffan. It stands on a rise at the edge of the floodplain of the Afon Dulais, not far from the place where the roads meet at a crossing of the Teifi.[[cite:cb29-cadw-lampeter]] Beside it rose, in 1822–1827, the first university college founded in England and Wales since Oxford and Cambridge.[[cite:cb29-cadw-college]]",
     "Twmpath pridd mawr yw Castell Llanbedr, a elwir hefyd yn Gastell Stephan, yn nhiroedd yr hen goleg yn Llanbedr Pont Steffan. Saif ar godiad tir ar ymyl gorlifdir afon Dulais, nid nepell o’r man lle mae’r ffyrdd yn cyfarfod wrth groesfan dros Deifi.[[cite:cb29-cadw-lampeter]] Wrth ei ymyl codwyd, yn 1822–1827, y coleg prifysgol cyntaf a sefydlwyd yng Nghymru a Lloegr er Rhydychen a Chaergrawnt.[[cite:cb29-cadw-college]]"),
    ("|| Stands | In the grounds of the old St David’s College, Lampeter, Ceredigion[[cite:cb29-cadw-lampeter,cb29-cadw-college]]",
     "|| Saif | Yn nhiroedd hen Goleg Dewi Sant, Llanbedr Pont Steffan, Ceredigion[[cite:cb29-cadw-lampeter,cb29-cadw-college]]"),
    ("|| Other name | Stephen’s Castle[[cite:cb29-cadw-lampeter]]",
     "|| Enw arall | Castell Stephan[[cite:cb29-cadw-lampeter]]"),
    ("|| Size | About 30 metres across and 7 metres high[[cite:cb29-cadw-lampeter]]",
     "|| Maint | Tua 30 metr ar draws a 7 metr o uchder[[cite:cb29-cadw-lampeter]]"),
    ("|| Destroyed | 1137, by Owain and Cadwaladr, sons of Gruffudd ap Cynan[[cite:cb29-lloyd-stephen]]",
     "|| Dinistriwyd | 1137, gan Owain a Chadwaladr, meibion Gruffudd ap Cynan[[cite:cb29-lloyd-stephen]]"),
    ("|| Protected | A scheduled monument since 23 September 1949[[cite:cb29-cadw-lampeter]]",
     "|| Gwarchodir | Heneb gofrestredig er 23 Medi 1949[[cite:cb29-cadw-lampeter]]"),
    ("## Pont Steffan",
     "## Pont Steffan"),
    ("The town’s name tells its story. Llanbedr is the church of St Peter, and Pont Steffan was added from a bridge over the Teifi about half a mile away.[[cite:cb29-lewis-lampeter]] Some people once said King Stephen built the bridge, and that he camped in a meadow by the river called ‘The King’s Meadow’. Old Welsh pedigrees tell a plainer story: the bridge was the work of a local landholder named Stephen, whose name was joined to the town.[[cite:cb29-lewis-lampeter]]",
     "Mae enw’r dref yn adrodd ei hanes. Eglwys Sant Pedr yw Llanbedr, ac ychwanegwyd Pont Steffan o bont dros Deifi ryw hanner milltir i ffwrdd.[[cite:cb29-lewis-lampeter]] Dywedai rhai unwaith mai’r Brenin Stephen a gododd y bont, ac iddo wersylla mewn dôl ger yr afon o’r enw ‘Dôl y Brenin’. Mae hen achau Cymraeg yn adrodd stori blaenach: gwaith tirfeddiannwr lleol o’r enw Steffan oedd y bont, ac unwyd ei enw â’r dref.[[cite:cb29-lewis-lampeter]]"),
    ("Lampeter was once a larger and busier place. South-west of the town is a plot still called Mynwent Twmas, St Thomas’ churchyard, where pieces of lead coffins have often been dug up, and the street leading to it is St Thomas’ Street. The old lords of Llanbedr were men of wealth, and the remains of a causeway were said to run from their house to the west door of the church.[[cite:cb29-lewis-lampeter]]",
     "Bu Llanbedr unwaith yn lle mwy a phrysurach. I’r de-orllewin o’r dref mae llain a elwir o hyd yn Fynwent Twmas, lle cloddiwyd darnau o eirch plwm yn aml, a Heol Sant Tomos yw’r stryd sy’n arwain ati. Gwŷr cyfoethog oedd hen arglwyddi Llanbedr, a dywedid bod olion sarn yn rhedeg o’u tŷ at ddrws gorllewinol yr eglwys.[[cite:cb29-lewis-lampeter]]"),
    ("J. E. Lloyd agreed that the link with King Stephen is imaginary. After the Norman lord Gilbert fitz Richard took Ceredigion, Lloyd wrote, ‘a certain Stephen had a fortress which may perhaps be connected with the bridge over the Teifi at Lampeter known as Pont Stephan’.[[cite:cb29-lloyd-stephen]] The mound in the college grounds is that fortress, which Cadw still calls Stephen’s Castle.[[cite:cb29-cadw-lampeter]]",
     "Cytunai J. E. Lloyd fod y cysylltiad â’r Brenin Stephen yn ddychmygol. Wedi i’r arglwydd Normanaidd Gilbert fitz Richard gipio Ceredigion, ysgrifennodd Lloyd, ‘roedd gan ryw Stephen amddiffynfa y gellir efallai ei chysylltu â’r bont dros Deifi yn Llanbedr a elwir Pont Steffan’.[[cite:cb29-lloyd-stephen]] Y twmpath yn nhiroedd y coleg yw’r amddiffynfa honno, a elwir gan Cadw o hyd yn Gastell Stephan.[[cite:cb29-cadw-lampeter]]"),
    ("The land around Lampeter belonged to Is Aeron, Ceredigion below the Aeron. Its commote of Mabwnion stretched from near Aberaeron to near Lampeter and took in part of the rich vale of Aeron, which the poets praised for its clover meadows and its acorn woods.[[cite:cb29-lloyd-mabwnion]]",
     "Perthynai’r tir o gwmpas Llanbedr i Is Aeron, Ceredigion islaw Aeron. Ymestynnai ei chwmwd, Mabwnion, o gyffiniau Aberaeron i gyffiniau Llanbedr gan gynnwys rhan o ddyffryn bras Aeron, a ganmolwyd gan y beirdd am ei ddolydd meillion a’i goedydd mes.[[cite:cb29-lloyd-mabwnion]]"),
    ("## A Land of Castles",
     "## Gwlad y Cestyll"),
    ("Gilbert gave lordships to the men who came with him, and they ringed Ceredigion with castles. Walter de Bec held one at Llanfihangel Geneu’r Glyn, Richard de la Mare another in the middle of the county, a Humphrey held the valley of the Cletwr, and Stephen held the crossing at Lampeter.[[cite:cb29-lloyd-stephen]] Lloyd wrote that no part of Wales more truly earned the title ‘a land of castles’ than Ceredigion in the quarter of a century after Gilbert came.[[cite:cb29-lloyd-stephen]]",
     "Rhoddodd Gilbert arglwyddiaethau i’r gwŷr a ddaeth gydag ef, a rhoesant gylch o gestyll am Geredigion. Daliai Walter de Bec un yn Llanfihangel Genau’r Glyn, Richard de la Mare un arall yng nghanol y sir, daliai rhyw Humphrey ddyffryn Cletwr, a daliai Stephen y groesfan yn Llanbedr.[[cite:cb29-lloyd-stephen]] Ysgrifennodd Lloyd nad oedd rhan o Gymru a haeddai’n well yr enw ‘gwlad y cestyll’ na Cheredigion yn y chwarter canrif wedi i Gilbert ddod.[[cite:cb29-lloyd-stephen]]"),
    ("## The Sons of Gruffudd ap Cynan",
     "## Meibion Gruffudd ap Cynan"),
    ("When Henry I died at the end of 1135, the Cymry rose across the South. In 1136 Owain and Cadwaladr, the sons of Gruffudd ap Cynan of Gwynedd, came into Ceredigion and took the castles of Llanfihangel and Aberystwyth. About Michaelmas they came again with Gruffudd ap Rhys, and at Crug Mawr, two miles from Cardigan, they drove the Norman lords back to the Teifi, where the bridge broke under the fleeing men.[[cite:w3a-lloyd-1136]] Gerald of Wales passed the hill half a century later and wrote that there Gruffudd ap Rhys ‘by a furious onset gained a signal victory’.[[cite:cb29-gerald-ponts]]",
     "Pan fu farw Harri I ddiwedd 1135, cododd y Cymry ar draws y De. Yn 1136 daeth Owain a Chadwaladr, meibion Gruffudd ap Cynan o Wynedd, i Geredigion a chipio cestyll Llanfihangel ac Aberystwyth. Tua Gŵyl Fihangel daethant eto gyda Gruffudd ap Rhys, ac yng Nghrug Mawr, ddwy filltir o Aberteifi, gyrasant arglwyddi’r Normaniaid yn ôl i Deifi, lle torrodd y bont dan y ffoaduriaid.[[cite:w3a-lloyd-1136]] Aeth Gerallt Gymro heibio i’r bryn hanner canrif yn ddiweddarach ac ysgrifennu i Ruffudd ap Rhys yno ‘trwy ymosodiad ffyrnig ennill buddugoliaeth nodedig’.[[cite:cb29-gerald-ponts]]"),
    ("In 1137 the brothers came into Ceredigion for the third time. This time they took the eastern road, up the Teifi, and destroyed in turn the castles of Ystrad Meurig, Lampeter and Castell Hywel, then called Humphrey’s Castle. They crossed the Teifi and took Carmarthen, which put the whole valley of the Tywi in their power.[[cite:cb29-lloyd-stephen]]",
     "Yn 1137 daeth y brodyr i Geredigion am y drydedd waith. Y tro hwn cymerasant y ffordd ddwyreiniol, i fyny Teifi, a dinistrio yn eu tro gestyll Ystrad Meurig, Llanbedr a Chastell Hywel, a elwid bryd hynny yn Gastell Humphrey. Croesasant Deifi a chipio Caerfyrddin, a roes holl ddyffryn Tywi yn eu gafael.[[cite:cb29-lloyd-stephen]]"),
    ("The chronicle names the castle in its own way. Brut y Tywysogion says the sons of Gruffudd ap Cynan burned the castle of Ystrad Meurig, ‘chastell Llan Ystyffan’, the castle of Humphrey and Carmarthen, and one manuscript reads ‘Ystevyn’, Stephen.[[cite:cb29-brut-1136]] The translator printed it as Llanstephan, but Lloyd pointed out that the chronicles always call Llanstephan by that name, and he placed the ‘Castellum Stephani’ of the Latin annals at Lampeter, on the eastern road the princes took.[[cite:cb29-lloyd-stephen]] Samuel Lewis also recorded that the castle of Lampeter was destroyed by Owain Gwynedd in the middle of the 12th century, and described its site as marked by a lofty mound raised by hand, with an entrenchment around it.[[cite:cb29-lewis-lampeter]]",
     "Mae’r cronicl yn enwi’r castell yn ei ffordd ei hun. Dywed Brut y Tywysogion i feibion Gruffudd ap Cynan losgi castell Ystrad Meurig, ‘chastell Llan Ystyffan’, castell Humfre a Chaerfyrddin, ac mae un llawysgrif yn darllen ‘Ystevyn’, Stephan.[[cite:cb29-brut-1136]] Argraffodd y cyfieithydd ef yn Llansteffan, ond nododd Lloyd fod y croniclau bob amser yn galw Llansteffan wrth yr enw hwnnw, a gosododd ‘Castellum Stephani’ yr anale Lladin yn Llanbedr, ar y ffordd ddwyreiniol a gymerodd y tywysogion.[[cite:cb29-lloyd-stephen]] Cofnododd Samuel Lewis hefyd i gastell Llanbedr gael ei ddinistrio gan Owain Gwynedd yng nghanol y 12fed ganrif, a disgrifio ei safle fel un a nodir gan dwmpath uchel o waith dyn, gyda ffos o’i gwmpas.[[cite:cb29-lewis-lampeter]]"),
    ("After the victory Ceredigion was shared between the princes of Gwynedd. Cadwaladr ruled the north, from the Aeron to the Dyfi, from Aberystwyth, and Owain’s son Hywel received the southern half, below the Aeron, where Lampeter lies.[[cite:cb29-lloyd-stephen]]",
     "Wedi’r fuddugoliaeth rhannwyd Ceredigion rhwng tywysogion Gwynedd. Rheolai Cadwaladr y gogledd, o Aeron i Ddyfi, o Aberystwyth, a chafodd Hywel fab Owain yr hanner deheuol, islaw Aeron, lle mae Llanbedr.[[cite:cb29-lloyd-stephen]]"),
    ("-> person-owain-gwynedd.html | Owain Gwynedd",
     "-> person-owain-gwynedd.html | Owain Gwynedd"),
    ("-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, their father",
     "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, eu tad"),
    ("-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd",
     "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd"),
    ("-> battle-crug-mawr.html | The battle of Crug Mawr, 1136",
     "-> battle-crug-mawr.html | Brwydr Crug Mawr, 1136"),
    ("## The Cross Preached at Pont Steffan",
     "## Pregethu’r Groes ym Mhont Steffan"),
    ("In 1188 Archbishop Baldwin of Canterbury and Gerald of Wales came through Lampeter on their journey round Wales. They rode from Cilgerran towards Pont Steffan, passing the hill of Crug Mawr on their left.[[cite:cb29-gerald-ponts]] The next morning sermons were preached at Pont Steffan by the archbishop and by Gerald, the archdeacon, and by two Cistercian abbots, John of Whitland and Seisyll of Strata Florida, and many people took the cross. That night the company slept at Strata Florida.[[cite:cb29-gerald-ponts]]",
     "Yn 1188 daeth yr Archesgob Baldwin o Gaergaint a Gerallt Gymro drwy Lanbedr ar eu taith o gwmpas Cymru. Marchogasant o Gilgerran tua Phont Steffan, gan basio bryn Crug Mawr ar eu chwith.[[cite:cb29-gerald-ponts]] Fore trannoeth pregethwyd ym Mhont Steffan gan yr archesgob a chan Gerallt, yr archddiacon, a chan ddau abad Sistersaidd, Ioan o Hendy-gwyn a Seisyll o Ystrad Fflur, a chymerodd llawer y groes. Y noson honno cysgodd y fintai yn Ystrad Fflur.[[cite:cb29-gerald-ponts]]"),
    ("The house of the Lord Rhys was close to Lampeter too. In 1227 his son Maredudd, archdeacon of Ceredigion, died at Llanbedr Pont Steffan. His body was carried to St Davids, where Bishop Iorwerth buried him with honour near the grave of the Lord Rhys, his father.[[cite:cb29-brut-1227]] Lewis noted that ‘the men of Llanbedr’ are named with honour in the Welsh chronicle.[[cite:cb29-lewis-lampeter]]",
     "Roedd tylwyth yr Arglwydd Rhys yn agos at Lanbedr hefyd. Yn 1227 bu farw ei fab Maredudd, archddiacon Ceredigion, yn Llanbedr Pont Steffan. Dygwyd ei gorff i Fynyw, lle’i claddwyd yn anrhydeddus gan yr Esgob Iorwerth ger bedd yr Arglwydd Rhys, ei dad.[[cite:cb29-brut-1227]] Nododd Lewis fod ‘gwŷr Llanbedr’ yn cael eu henwi gydag anrhydedd yn y cronicl Cymraeg.[[cite:cb29-lewis-lampeter]]"),
    ("-> person-gerallt-gymro.html | Gerald of Wales",
     "-> person-gerallt-gymro.html | Gerallt Gymro"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys",
     "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("## The College Beside the Mound",
     "## Y Coleg wrth y Twmpath"),
    ("Seven centuries after the princes burned Stephen’s castle, a college rose beside its mound. Thomas Burgess, bishop of St Davids from 1803, gathered subscriptions for many years for a college in Wales to train men for the church, and laid its foundation stone in 1822.[[cite:uni-lam-dwb-burgess]] Lewis gives the date as 12 August 1822, and says the college opened to students in 1827, at a cost of about £20,000: £6,000 came from the government and £1,000 from King George IV.[[cite:cb29-lewis-lampeter]] The royal charter is dated 6 February 1829.[[cite:cb29-lewis-lampeter]]",
     "Saith canrif wedi i’r tywysogion losgi castell Steffan, cododd coleg wrth ymyl ei dwmpath. Casglodd Thomas Burgess, esgob Tyddewi o 1803, danysgrifiadau am flynyddoedd at goleg yng Nghymru i hyfforddi dynion i’r eglwys, a gosododd ei garreg sylfaen yn 1822.[[cite:uni-lam-dwb-burgess]] Rhydd Lewis y dyddiad fel 12 Awst 1822, a dywed i’r coleg agor i fyfyrwyr yn 1827, am tua £20,000: daeth £6,000 gan y llywodraeth a £1,000 gan y Brenin Siôr IV.[[cite:cb29-lewis-lampeter]] Dyddiad y siarter frenhinol yw 6 Chwefror 1829.[[cite:cb29-lewis-lampeter]]"),
    ("Cadw records that the college was founded by Bishop Burgess and J. S. Harford of the Peterwell estate, for young men bound for the ministry who could not afford the English universities. John Foster of Bristol built it in 1822–1827, using designs of 1819–1821 by C. R. Cockerell, and its plan follows the 17th-century colleges of Oxford, with an entrance tower, rooms on three sides and the chapel and hall on the fourth.[[cite:cb29-cadw-college]]",
     "Cofnoda Cadw i’r coleg gael ei sefydlu gan yr Esgob Burgess a J. S. Harford o stad Peterwell, i ddynion ifanc ar eu ffordd i’r weinidogaeth na allent fforddio prifysgolion Lloegr. Fe’i codwyd gan John Foster o Fryste yn 1822–1827, ar sail cynlluniau 1819–1821 gan C. R. Cockerell, ac mae ei gynllun yn dilyn colegau Rhydychen yr 17eg ganrif, gyda thŵr mynediad, ystafelloedd ar dair ochr a’r capel a’r neuadd ar y bedwaredd.[[cite:cb29-cadw-college]]"),
    ("The style is a simple Tudor Gothic. The Principal’s lodging stands at the north-west corner of the quadrangle, nearest the old mound, and a library on the first floor runs out at right angles from the hall and chapel. The chapel was remodelled in 1879–1880 by T. G. Jackson.[[cite:cb29-cadw-college]]",
     "Gothig Tuduraidd syml yw’r arddull. Saif llety’r Prifathro yng nghornel ogledd-orllewinol y cwad, agosaf at yr hen dwmpath, ac mae llyfrgell ar y llawr cyntaf yn ymestyn ar ongl sgwâr o’r neuadd a’r capel. Ailwampiwyd y capel yn 1879–1880 gan T. G. Jackson.[[cite:cb29-cadw-college]]"),
    ("The building took a slice of the old castle. Cadw describes the motte as about 30 metres across and 7 metres high, cut back by the college and by the landscaping of its grounds, and once given ornamental paths. There is little trace of a ditch. Ordnance Survey sketches of about 1819 seem to show a small outwork to the north-west and two enclosures to the south, though whether these belonged to the castle or to an earlier garden is not known.[[cite:cb29-cadw-lampeter]]",
     "Cymerodd yr adeilad dafell o’r hen gastell. Disgrifia Cadw y mwnt fel tua 30 metr ar draws a 7 metr o uchder, wedi’i dorri’n ôl gan y coleg a chan dirlunio’r tiroedd, a rhoddwyd llwybrau addurnol arno unwaith. Prin fod ôl ffos. Mae brasluniau’r Arolwg Ordnans tua 1819 fel petaent yn dangos gwaith allanol bach i’r gogledd-orllewin a dau glostir i’r de, er nad yw’n hysbys ai i’r castell neu i ardd gynharach y perthynent.[[cite:cb29-cadw-lampeter]]"),
    ("-> place-st-davids-college-lampeter.html | St David’s College, Lampeter",
     "-> place-st-davids-college-lampeter.html | Coleg Dewi Sant, Llanbedr Pont Steffan"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> town-lampeter.html | The town of Lampeter",
     "-> town-lampeter.html | Tref Llanbedr Pont Steffan"),
])


# ======================= Halkyn Castle =======================
LONG["halkyn-castle"] = _page([
    ("Halkyn Castle is a castle of the 1820s: a mansion of buff stone with turrets, towers and battlements, standing in wide grounds about 300 metres south of the church at Halkyn in Flintshire. The architect John Buckler built it in 1824–1827 for the second Earl Grosvenor, whose family held the minerals and a great estate in the district.[[cite:cb29-cadw-halkyn]] Its story is the story of Halkyn Mountain behind it, and of the lead that lay beneath.[[cite:cb29-lewis-halkin,cb29-pennant-halkin]]",
     "Castell o’r 1820au yw Castell Helygain: plasty o gerrig llwydfelyn gyda thyredau, tyrau a bylchfuriau, mewn tiroedd eang tua 300 metr i’r de o’r eglwys yn Helygain, Sir y Fflint. Fe’i codwyd gan y pensaer John Buckler yn 1824–1827 i’r ail Iarll Grosvenor, y daliai ei deulu’r mwynau a stad fawr yn y fro.[[cite:cb29-cadw-halkyn]] Hanes Mynydd Helygain y tu ôl iddo yw ei hanes, a hanes y plwm a orweddai oddi tano.[[cite:cb29-lewis-halkin,cb29-pennant-halkin]]"),
    ("|| Stands | About 300 metres south of Halkyn church, Flintshire[[cite:cb29-cadw-halkyn]]",
     "|| Saif | Tua 300 metr i’r de o eglwys Helygain, Sir y Fflint[[cite:cb29-cadw-halkyn]]"),
    ("|| Built | 1824–1827, by the architect John Buckler[[cite:cb29-cadw-halkyn]]",
     "|| Codwyd | 1824–1827, gan y pensaer John Buckler[[cite:cb29-cadw-halkyn]]"),
    ("|| Built for | The second Earl Grosvenor[[cite:cb29-cadw-halkyn]]",
     "|| Codwyd i | Yr ail Iarll Grosvenor[[cite:cb29-cadw-halkyn]]"),
    ("|| Enlarged | 1886, by Douglas and Fordham of Chester[[cite:cb29-cadw-halkyn]]",
     "|| Helaethwyd | 1886, gan Douglas a Fordham o Gaer[[cite:cb29-cadw-halkyn]]"),
    ("|| Listed | Grade II*, since 26 November 1996[[cite:cb29-cadw-halkyn]]",
     "|| Rhestredig | Gradd II*, er 26 Tachwedd 1996[[cite:cb29-cadw-halkyn]]"),
    ("## Alchene and Helygen",
     "## Alchene a Helygen"),
    ("Halkyn is an old place. When Domesday Book was written in 1086 it was called Alchene, and Brynford and a place called Inglecroft were joined to it. Domesday found a church and a priest here, three bondmen, a mill worth five shillings a year, and a wood half a league long and forty perches broad, the whole valued at ten shillings.[[cite:cb29-pennant-halkin]] Lloyd wrote that at Halkyn, as at Prestatyn, Whitford, Bodfari and Caerwys, the plough was at work, and the people paid their dues to Norman lords.[[cite:cb29-lloyd-tegeingl]]",
     "Mae Helygain yn lle hen. Pan ysgrifennwyd Llyfr Domesday yn 1086 Alchene oedd ei enw, ac roedd Brynffordd a lle o’r enw Inglecroft ynghlwm wrtho. Cafodd Domesday eglwys ac offeiriad yma, tri thaeog, melin werth pum swllt y flwyddyn, a choedwig hanner lîg o hyd a deugain perc o led, y cyfan werth deg swllt.[[cite:cb29-pennant-halkin]] Ysgrifennodd Lloyd fod yr aradr ar waith yn Helygain, fel ym Mhrestatyn, Chwitffordd, Bodfari a Chaerwys, a’r bobl yn talu eu dyledion i arglwyddi Normanaidd.[[cite:cb29-lloyd-tegeingl]]"),
    ("Samuel Lewis gave the parish its Cymraeg name, Helygen, and Thomas Pennant’s editor explained that the name points to helygen, the willow.[[cite:cb29-lewis-halkin,cb29-pennant-halkin]] The parish lay in the hundred of Coleshill, Cwnsyllt, three miles from Holywell on the road from Chester to Holyhead.[[cite:cb29-lewis-halkin]]",
     "Rhoddodd Samuel Lewis i’r plwyf ei enw Cymraeg, Helygen, ac esboniodd golygydd Thomas Pennant fod yr enw’n cyfeirio at yr helygen.[[cite:cb29-lewis-halkin,cb29-pennant-halkin]] Gorweddai’r plwyf yng nghantref Cwnsyllt, dair milltir o Dreffynnon ar y ffordd o Gaer i Gaergybi.[[cite:cb29-lewis-halkin]]"),
    ("## Owain Gwynedd in Tegeingl",
     "## Owain Gwynedd yn Nhegeingl"),
    ("The Norman hold did not last. About 1150 Owain Gwynedd seems to have taken Rhuddlan Castle and made himself master of Tegeingl. Madog ap Maredudd of Powys came against him with troops lent by Earl Ranulf of Chester, and they met at Coleshill, once a manor of the earl and far from the old Welsh border, ‘as the star of Wales rose to the zenith’. Owain won the day and made sure of his hold on Iâl and Tegeingl.[[cite:cb29-lloyd-tegeingl]]",
     "Ni pharhaodd gafael y Normaniaid. Tua 1150 mae’n debyg i Owain Gwynedd gipio Castell Rhuddlan a dod yn feistr ar Degeingl. Daeth Madog ap Maredudd o Bowys yn ei erbyn gyda milwyr a gawsai gan yr Iarll Ranulf o Gaer, a chyfarfuant yng Nghwnsyllt, un o faenorau’r iarll gynt ac ymhell o’r hen ffin Gymreig, ‘wrth i seren Cymru godi i’w hanterth’. Owain a orfu, a sicrhau ei afael ar Iâl a Thegeingl.[[cite:cb29-lloyd-tegeingl]]"),
    ("A few miles along the old Chester road stood Llys Edwin, the seat of Edwin, lord of Tegeingl, ‘or king, as he was styled’, a great-grandson of Hywel Dda, who flourished about 1041. Many Flintshire families sprang from him, and his line held Llys Edwin until Howel Gwynedd lost his life in the cause of Owain Glyndŵr.[[cite:cb29-pennant-halkin]]",
     "Ychydig filltiroedd ar hyd hen ffordd Caer safai Llys Edwin, sedd Edwin, arglwydd Tegeingl, ‘neu frenin, fel y’i gelwid’, gorŵyr i Hywel Dda, a flodeuai tua 1041. Deilliodd llawer o deuluoedd Sir y Fflint ohono, a daliodd ei linach Lys Edwin nes i Hywel Gwynedd golli ei fywyd yn achos Owain Glyndŵr.[[cite:cb29-pennant-halkin]]"),
    ("G. T. Clark counted a castle of Halkyn among the strongholds that once stood beyond the estuary of the Dee in advance of Chester, with Hawarden, Ewloe, Flint, Dyserth, Rhuddlan and Deganwy.[[cite:cb09-clark-hawarden]] Older still is Moel y Gaer on the mountain above the village, a hillfort about 190 metres long, where digging in 1972–1973, before a reservoir was built, found a long story of building and living from the late Bronze Age and early Iron Age. It is ringed by a bank, a ditch and an outer bank, with its entrance facing east, and a burial mound stands on the summit.[[cite:cb29-cadw-moelygaer]]",
     "Cyfrifodd G. T. Clark gastell Helygain ymhlith yr amddiffynfeydd a safai gynt y tu hwnt i aber Dyfrdwy o flaen Caer, gyda Phenarlâg, Ewlo, y Fflint, Dyserth, Rhuddlan a Degannwy.[[cite:cb09-clark-hawarden]] Hŷn eto yw Moel y Gaer ar y mynydd uwchben y pentref, bryngaer tua 190 metr o hyd, lle cafodd cloddio yn 1972–1973, cyn codi cronfa ddŵr, hanes hir o adeiladu a byw o ddiwedd yr Oes Efydd a dechrau’r Oes Haearn. Mae clawdd, ffos a gwrthglawdd o’i chwmpas, gyda’i mynedfa’n wynebu’r dwyrain, ac mae tomen gladdu ar y copa.[[cite:cb29-cadw-moelygaer]]"),
    ("-> person-owain-gwynedd.html | Owain Gwynedd",
     "-> person-owain-gwynedd.html | Owain Gwynedd"),
    ("-> person-hywel-dda.html | Hywel Dda",
     "-> person-hywel-dda.html | Hywel Dda"),
    ("## The Lead of Halkyn Mountain",
     "## Plwm Mynydd Helygain"),
    ("Halkyn Mountain is a wide common stretching into the parishes of Northop, Ysceifiog and Holywell, and it is rich in lead.[[cite:cb29-pennant-halkin,cb29-lewis-halkin]] For centuries the crown claimed all mines. James I leased these to Richard Gwynne, and in 1629 a new lease went to Richard Grosvenor, his son Roger Grosvenor and Thomas Gamul. Then in 1634 Charles I granted Sir Richard Grosvenor all the mines of lead within the hundreds of Coleshill and Rhuddlan.[[cite:cb29-pennant-halkin]] Pennant thought this grant was among the first times the crown gave away such rights.[[cite:cb29-pennant-halkin]]",
     "Comin eang yw Mynydd Helygain sy’n ymestyn i blwyfi Llaneurgain, Ysgeifiog a Threffynnon, ac mae’n gyfoethog o blwm.[[cite:cb29-pennant-halkin,cb29-lewis-halkin]] Am ganrifoedd hawliai’r goron bob mwynglawdd. Rhoddodd Iago I y rhain ar brydles i Richard Gwynne, ac yn 1629 aeth prydles newydd i Richard Grosvenor, ei fab Roger Grosvenor a Thomas Gamul. Yna yn 1634 rhoddodd Siarl I i Syr Richard Grosvenor holl weithfeydd plwm cantrefi Cwnsyllt a Rhuddlan.[[cite:cb29-pennant-halkin]] Tybiai Pennant fod y rhodd hon ymhlith y troeon cyntaf i’r goron roi hawliau o’r fath i ffwrdd.[[cite:cb29-pennant-halkin]]"),
    ("The mines made the village. Pennant saw that Pentre Halkyn had grown up in his own century, as miners crowded in after a rich vein was found in the fields nearby.[[cite:cb29-pennant-halkin]] Lewis wrote that Sir George Wynne was said to have cleared £300,000 from a mine in the township of Lygan, and that the great Grosvenor mine was said to have been found by a countryman cutting a ditch. The white clay of the mountain went to Liverpool, and its white chert to Staffordshire for the potteries.[[cite:cb29-lewis-halkin]]",
     "Y mwyngloddiau a wnaeth y pentref. Gwelodd Pennant fod Pentre Helygain wedi tyfu yn ei ganrif ei hun, wrth i fwynwyr heidio yno wedi darganfod gwythïen gyfoethog yn y caeau gerllaw.[[cite:cb29-pennant-halkin]] Ysgrifennodd Lewis y dywedid i Syr George Wynne glirio £300,000 o waith yn nhrefgordd Lygan, ac i waith mawr Grosvenor gael ei ddarganfod gan werinwr yn torri ffos. Âi clai gwyn y mynydd i Lerpwl, a’i gert gwyn i Swydd Stafford ar gyfer y crochendai.[[cite:cb29-lewis-halkin]]"),
    ("The view from the road above was famous. Pennant looked over the estuary of the Dee to Chester, across the Wirral to the Mersey, ‘rich in the commerce of Leverpool’, and on to the mountains of Yorkshire and Derbyshire.[[cite:cb29-pennant-halkin]] Lewis added the ruins of Flint Castle on the shore below, the Lancashire hills and, far off, even the mountains of Cumberland.[[cite:cb29-lewis-halkin]]",
     "Roedd yr olygfa o’r ffordd uwchlaw yn enwog. Edrychodd Pennant dros aber Dyfrdwy i Gaer, ar draws Cilgwri i Ferswy, ‘yn gyfoethog o fasnach Lerpwl’, ac ymlaen i fynyddoedd Swydd Efrog a Swydd Derby.[[cite:cb29-pennant-halkin]] Ychwanegodd Lewis adfeilion Castell y Fflint ar y lan islaw, bryniau Swydd Gaerhirfryn a hyd yn oed fynyddoedd Cumberland yn y pellter.[[cite:cb29-lewis-halkin]]"),
    ("By 1841 the parish had 1,813 people on 3,140 acres, of which 1,010 acres were still common or waste. The Deep-Level and Halkin Mining Company had very large works on the mountain, with several smaller ones along the range, and the miners found fossils of almost every kind bedded in the white clay. The Chester and Holyhead railway passed close by, and there were chapels of the Wesleyan Methodists in the village and at Pentre, and of the Independents and Wesleyans at Rhes-y-cae.[[cite:cb29-lewis-halkin]]",
     "Erbyn 1841 roedd gan y plwyf 1,813 o bobl ar 3,140 erw, a 1,010 erw ohonynt yn gomin neu dir diffaith o hyd. Roedd gan Gwmni Deep-Level a Halkin weithfeydd mawr iawn ar y mynydd, gyda sawl un llai ar hyd y grib, a châi’r mwynwyr ffosilau o bron bob math yn y clai gwyn. Âi rheilffordd Caer a Chaergybi heibio gerllaw, ac roedd capeli gan y Methodistiaid Wesleaidd yn y pentref ac ym Mhentre, a chan yr Annibynwyr a’r Wesleaid yn Rhes-y-cae.[[cite:cb29-lewis-halkin]]"),
    ("-> place-flint-castle.html | Flint Castle",
     "-> place-flint-castle.html | Castell y Fflint"),
    ("## Buckler’s Castle",
     "## Castell Buckler"),
    ("Out of this wealth came the castle. Lewis wrote that the late Marquess of Westminster, father of the marquess of his own day, raised near the village a splendid castellated mansion ‘in the ancient English style’, commanding some of the finest views in the district, and that the family lived there from time to time.[[cite:cb29-lewis-halkin]] Cadw records that it served as occasional lodgings and a sporting lodge.[[cite:cb29-cadw-halkyn]]",
     "O’r cyfoeth hwn y daeth y castell. Ysgrifennodd Lewis i’r diweddar Ardalydd Westminster, tad ardalydd ei ddydd ei hun, godi ger y pentref blasty castellog gwych ‘yn hen arddull Lloegr’, gyda rhai o olygfeydd gorau’r fro, ac i’r teulu fyw yno o dro i dro.[[cite:cb29-lewis-halkin]] Cofnoda Cadw iddo fod yn llety achlysurol ac yn borthdy hela.[[cite:cb29-cadw-halkyn]]"),
    ("Buckler gave the house every mark of a castle. It rises in two and three storeys of buff stone, with turrets, towers and many chimneys. The porch has a four-centred arch, pinnacled turrets, a pierced parapet and carvings of a lion and a lioness. On the south side stands a three-storey eight-sided tower with battlements and machicolations, and the stable yard is entered through an arch beneath a carved coat of arms. The west front is of rubble stone with sash windows between castellated turrets, and from the south the groups of diagonal chimneys stand out against the sky.[[cite:cb29-cadw-halkyn]]",
     "Rhoddodd Buckler bob nod castell i’r tŷ. Mae’n codi’n ddau a thri llawr o gerrig llwydfelyn, gyda thyredau, tyrau a llawer o gyrn simnai. Mae gan y porth fwa pedwar-canol, tyredau pigfain, canllaw tyllog a cherfiadau o lew a llewes. Ar yr ochr ddeheuol saif tŵr wythochrog tri llawr gyda bylchfuriau a pheiriannau taflu, ac eir i iard y stablau drwy fwa o dan arfbais gerfiedig. Mae’r ffrynt gorllewinol o rwbel gyda ffenestri codi rhwng tyredau bylchog, ac o’r de mae’r clystyrau o gyrn simnai croeslin yn sefyll allan yn erbyn yr awyr.[[cite:cb29-cadw-halkyn]]"),
    ("In 1886 the Chester architects Douglas and Fordham enlarged the house for the first Duke of Westminster, adding a gabled block, a new drawing room, a staircase and a panelled chimneypiece in the dining room.[[cite:cb29-cadw-halkyn]] Two drives with their lodges were part of the park from the start, and the main gates stand opposite the parish church.[[cite:cb29-cadw-halkyngates]] Cadw lists the house at Grade II* as an early and exceptionally well-preserved castellated mansion by an important master of the style.[[cite:cb29-cadw-halkyn]]",
     "Yn 1886 helaethodd y penseiri o Gaer, Douglas a Fordham, y tŷ i Ddug cyntaf Westminster, gan ychwanegu bloc talcennog, ystafell groeso newydd, grisiau a simnai baneliog yn yr ystafell fwyta.[[cite:cb29-cadw-halkyn]] Roedd dau ddreif gyda’u porthdai yn rhan o’r parc o’r dechrau, ac mae’r prif gatiau gyferbyn ag eglwys y plwyf.[[cite:cb29-cadw-halkyngates]] Mae Cadw yn rhestru’r tŷ yn Radd II* fel plasty castellog cynnar a gadwyd yn eithriadol o dda gan un o feistri pwysig yr arddull.[[cite:cb29-cadw-halkyn]]"),
    ("## Church, School and Scholar",
     "## Eglwys, Ysgol ac Ysgolhaig"),
    ("The church of St Mary across the road stands on the site of the church in Domesday. It was rebuilt in 1745, partly by a brief and partly by subscription.[[cite:cb29-lewis-halkin,cb29-pennant-halkin]] A National school was founded in 1829, mainly at the cost of the marquess who built the castle, and by Lewis’s day it had nearly 200 boys and girls.[[cite:cb29-lewis-halkin]]",
     "Saif eglwys y Santes Fair ar draws y ffordd ar safle eglwys Domesday. Fe’i hailgodwyd yn 1745, yn rhannol drwy frîff ac yn rhannol drwy danysgrifiad.[[cite:cb29-lewis-halkin,cb29-pennant-halkin]] Sefydlwyd ysgol Genedlaethol yn 1829, ar gost yr ardalydd a gododd y castell gan mwyaf, ac erbyn dydd Lewis roedd ynddi bron 200 o fechgyn a merched.[[cite:cb29-lewis-halkin]]"),
    ("One rector of Halkyn wrote for the honour of the Cymry. Peter Roberts, born at Ruabon in 1760, became rector of Halkyn in 1818. He was the author of A Sketch of the Early History of the Cymry (1803) and The Chronicles of the Kings of Britain (1811), and he died on 30 May 1819.[[cite:pr-dwb]] He was buried in the church, where a small monument to him stands on the north wall.[[cite:cb29-lewis-halkin]]",
     "Ysgrifennodd un o reithoriaid Helygain er anrhydedd i’r Cymry. Daeth Peter Roberts, a aned yn Rhiwabon yn 1760, yn rheithor Helygain yn 1818. Ef oedd awdur A Sketch of the Early History of the Cymry (1803) a The Chronicles of the Kings of Britain (1811), a bu farw ar 30 Mai 1819.[[cite:pr-dwb]] Fe’i claddwyd yn yr eglwys, lle mae cofeb fach iddo ar y mur gogleddol.[[cite:cb29-lewis-halkin]]"),
    ("-> story-peter-roberts-chronicle.html | Peter Roberts and the Chronicles of the Kings of Britain",
     "-> story-peter-roberts-chronicle.html | Peter Roberts a Chroniclau Brenhinoedd Prydain"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> town-holywell.html | The town of Holywell",
     "-> town-holywell.html | Tref Treffynnon"),
    ("-> town-flint.html | The town of Flint",
     "-> town-flint.html | Tref y Fflint"),
])


# ======================= Llandough Castle =======================
LONG["llandough-castle"] = _page([
    ("Llandough Castle stands in the small village of Llandough, about a mile and a quarter south of Cowbridge in the Vale of Glamorgan, on rising ground above the river Thaw.[[cite:cb29-lewis-llandough]] It is a castle that became a home: a gentry house of the 16th century and later, built around a tower and hall of the 15th century, with an old gatehouse and courtyard walls beside it.[[cite:cb29-cadw-llandough,cb29-cadw-llgate]]",
     "Saif Castell Llandochau ym mhentref bach Llandochau, tua milltir a chwarter i’r de o’r Bont-faen ym Mro Morgannwg, ar dir uchel uwchben afon Ddawan.[[cite:cb29-lewis-llandough]] Castell a ddaeth yn gartref ydyw: tŷ bonedd o’r 16eg ganrif ac wedyn, wedi’i godi o gwmpas tŵr a neuadd o’r 15fed ganrif, gyda hen borthdy a muriau cwrt wrth ei ymyl.[[cite:cb29-cadw-llandough,cb29-cadw-llgate]]"),
    ("|| Stands | Llandough, near Cowbridge, Vale of Glamorgan[[cite:cb29-cadw-llandough]]",
     "|| Saif | Llandochau, ger y Bont-faen, Bro Morgannwg[[cite:cb29-cadw-llandough]]"),
    ("|| Oldest parts | A hall wall perhaps of the late 13th century; a tower and hall of the 15th[[cite:cb29-cadw-llhall,cb29-cadw-llandough]]",
     "|| Rhannau hynaf | Mur neuadd o ddiwedd y 13eg ganrif efallai; tŵr a neuadd o’r 15fed[[cite:cb29-cadw-llhall,cb29-cadw-llandough]]"),
    ("|| Families | Vaughan and Walsh; the Herberts; from 1536 the Carnes[[cite:cb29-lewis-llandough,cb29-cadw-llandough]]",
     "|| Teuluoedd | Vychan a Walsh; yr Herbertiaid; o 1536 y Carniaid[[cite:cb29-lewis-llandough,cb29-cadw-llandough]]"),
    ("|| Listed | Grade II* (house and gatehouse); the hall is a scheduled monument[[cite:cb29-cadw-llandough,cb29-cadw-llgate,cb29-cadw-llhall]]",
     "|| Rhestredig | Gradd II* (tŷ a phorthdy); mae’r neuadd yn heneb gofrestredig[[cite:cb29-cadw-llandough,cb29-cadw-llgate,cb29-cadw-llhall]]"),
    ("## Above the Thaw",
     "## Uwchben Ddawan"),
    ("Samuel Lewis described the parish in 1849. It was divided from St Hilary by the river Thaw, which winds along a beautiful little valley, richly wooded. On an eminence above the river, a little west of the village, stood the remains of Llandough Castle, a castellated mansion that had been the seat in turn of the Welsh families of Vaughan (Vychan) and Walsh (Walche), now taken into a modern house.[[cite:cb29-lewis-llandough]]",
     "Disgrifiodd Samuel Lewis y plwyf yn 1849. Fe’i gwahanwyd oddi wrth Sain Hilari gan afon Ddawan, sy’n troelli ar hyd dyffryn bach hardd, coediog. Ar ael uwchben yr afon, ychydig i’r gorllewin o’r pentref, safai olion Castell Llandochau, plasty castellog a fu’n gartref yn eu tro i deuluoedd Cymreig Vychan a Walche, wedi’u cynnwys bellach mewn tŷ modern.[[cite:cb29-lewis-llandough]]"),
    ("The crossing of the river was old and well made. John Leland, listing the notable bridges on the Thaw in the reign of Henry VIII, noted below Cowbridge and Llanblethian ‘Pont Landoughe of stone’, three quarters of a mile lower down.[[cite:cb29-leland-carne]] Lewis also recorded a small ancient camp south-east of the church, and many human bones found within 400 yards of it, thought to be of men killed in a battle between the people of the land and the first Norman settlers.[[cite:cb29-lewis-llandough]]",
     "Roedd y groesfan dros yr afon yn hen ac wedi’i gwneud yn dda. Nododd John Leland, wrth restru pontydd nodedig Ddawan yn nheyrnasiad Harri VIII, ‘Pont Llandochau o gerrig’ islaw’r Bont-faen a Llanfleiddan, dri chwarter milltir yn is.[[cite:cb29-leland-carne]] Cofnododd Lewis hefyd wersyll hynafol bach i’r de-ddwyrain o’r eglwys, a llawer o esgyrn dynol a gafwyd o fewn 400 llath iddo, y tybid eu bod o wŷr a laddwyd mewn brwydr rhwng pobl y wlad a’r ymsefydlwyr Normanaidd cyntaf.[[cite:cb29-lewis-llandough]]"),
    ("## The Walsh Family and St Dochdwy’s",
     "## Teulu Walsh ac Eglwys Sant Dochdwy"),
    ("The castle and the church grew up together. The parish church of St Dochdwy, of the 14th century, stands within the precincts of the castle, the home of the Walsh family in the Middle Ages. Its nave keeps its 14th-century cradle roof, and its eight-sided font is of the same century.[[cite:cb29-cadw-llchurch]]",
     "Tyfodd y castell a’r eglwys gyda’i gilydd. Saif eglwys blwyf Sant Dochdwy, o’r 14eg ganrif, o fewn clos y castell, cartref teulu Walsh yn yr Oesoedd Canol. Mae corff yr eglwys yn cadw ei do cafn o’r 14eg ganrif, ac mae ei bedyddfaen wythochrog o’r un ganrif.[[cite:cb29-cadw-llchurch]]"),
    ("The south porch is older than the restoration. Its roof is of the early 16th century, with a wall plate carved with stylised roses, bosses of leaves, and the face of Christ carved at its centre.[[cite:cb29-cadw-llchurch]]",
     "Mae’r porth deheuol yn hŷn na’r adferiad. Mae ei do o ddechrau’r 16eg ganrif, gyda wal-blat wedi’i cherfio â rhosynnau, bosiau o ddail, ac wyneb Crist wedi’i gerfio yn ei ganol.[[cite:cb29-cadw-llchurch]]"),
    ("Inside, Lewis saw a monument to the Walsh family with the carved figures of a man and his lady lying side by side.[[cite:cb29-lewis-llandough]] North of the altar is a brass of a woman in medieval dress, dated 1426: the wife of Walter Moreton, constable of Cardiff.[[cite:cb29-cadw-llchurch]] The church was restored in 1869 by Charles Buckeridge, and a carriageway runs between its walls to the castle.[[cite:cb29-cadw-llchurch]]",
     "Y tu mewn gwelodd Lewis gofeb i deulu Walsh gyda delwau cerfiedig o ŵr a’i wraig yn gorwedd ochr yn ochr.[[cite:cb29-lewis-llandough]] I’r gogledd o’r allor mae pres o wraig mewn gwisg ganoloesol, dyddiedig 1426: gwraig Walter Moreton, cwnstabl Caerdydd.[[cite:cb29-cadw-llchurch]] Adferwyd yr eglwys yn 1869 gan Charles Buckeridge, ac mae ffordd gerbydau yn rhedeg rhwng ei muriau at y castell.[[cite:cb29-cadw-llchurch]]"),
    ("## The Hall and the Tower",
     "## Y Neuadd a’r Tŵr"),
    ("The oldest part is the hall. One great wall of it still stands, about 4 metres high and more than a metre thick. Cadw dates it perhaps to the late 13th century, though its first main building is of the 15th. In it are three fireplaces: a large one at the north end, another midway, and at the south end a blocked fireplace about 2.2 metres high with a small oven built into the wall. Cadw protects the hall as a monument of national importance for what it can still tell of how the people of the Middle Ages built and lived.[[cite:cb29-cadw-llhall]]",
     "Y neuadd yw’r rhan hynaf. Mae un mur mawr ohoni yn sefyll o hyd, tua 4 metr o uchder a mwy na metr o drwch. Mae Cadw yn ei ddyddio efallai i ddiwedd y 13eg ganrif, er mai o’r 15fed y daw ei phrif adeilad cyntaf. Ynddo mae tri lle tân: un mawr yn y pen gogleddol, un arall hanner ffordd, ac yn y pen deheuol le tân wedi’i gau tua 2.2 metr o uchder gyda ffwrn fach wedi’i chodi yn y mur. Mae Cadw yn gwarchod y neuadd yn heneb o bwys cenedlaethol am yr hyn y gall ei ddweud o hyd am sut yr adeiladai ac y bywiai pobl yr Oesoedd Canol.[[cite:cb29-cadw-llhall]]"),
    ("In the 15th century Llandough was part of the estate of the Herberts.[[cite:cb29-cadw-llandough]] The castle was rebuilt then around a square, fortified courtyard. Its south-west corner was a small three-storey stone tower with a sloping base, which the Herberts of Raglan built in the later 15th century.[[cite:cb29-cadw-llgate]] A 15th-century turret survives at the south-west end of the house, and the footings of the wall that joined it to the gatehouse can still be traced.[[cite:cb29-cadw-llandough]]",
     "Yn y 15fed ganrif roedd Llandochau yn rhan o stad yr Herbertiaid.[[cite:cb29-cadw-llandough]] Ailgodwyd y castell bryd hynny o gwmpas cwrt sgwâr, caerog. Ei gongl dde-orllewinol oedd tŵr carreg bach tri llawr gyda gwaelod goleddol, a godwyd gan Herbertiaid Rhaglan yn niwedd y 15fed ganrif.[[cite:cb29-cadw-llgate]] Erys tyred o’r 15fed ganrif ym mhen de-orllewinol y tŷ, a gellir olrhain sylfeini’r mur a’i cysylltai â’r porthdy o hyd.[[cite:cb29-cadw-llandough]]"),
    ("The thick north-east wall of the old courtyard still stands, with a fireplace and blocked openings in its face, and the footings of the south-east wall survive beside the later railings.[[cite:cb29-cadw-llwalls]]",
     "Mae mur trwchus gogledd-ddwyreiniol yr hen gwrt yn sefyll o hyd, gyda lle tân ac agoriadau wedi’u cau yn ei wyneb, ac erys sylfeini’r mur de-ddwyreiniol wrth ymyl y rheiliau diweddarach.[[cite:cb29-cadw-llwalls]]"),
    ("## Sir Edward Carne",
     "## Syr Edward Carne"),
    ("In 1536 Dr Edward Carne, a younger son of the Carnes of Nash, bought the Llandough and St Mary Church estate.[[cite:cb29-cadw-llandough]] When Leland listed the gentlemen dwelling in the land west of the Thaw, he wrote ‘Syr Edward Carne at Landoughe’, beside the heir of the Carnes, Richard, at the Ash with its park of fallow deer.[[cite:cb29-leland-carne]] In the same list John Thomas, James Turberville and Edward Stradling dwell at Llanilltud Fawr nearby.[[cite:cb29-leland-carne]]",
     "Yn 1536 prynodd Dr Edward Carne, mab iau i Garniaid y Nash, stad Llandochau a Llan-fair.[[cite:cb29-cadw-llandough]] Pan restrodd Leland y bonheddwyr a drigai yn y wlad i’r gorllewin o Ddawan, ysgrifennodd ‘Syr Edward Carne yn Llandochau’, wrth ymyl etifedd y Carniaid, Richard, yn yr Ash gyda’i barc o geirw brith.[[cite:cb29-leland-carne]] Yn yr un rhestr mae John Thomas, James Turberville ac Edward Stradling yn byw yn Llanilltud Fawr gerllaw.[[cite:cb29-leland-carne]]"),
    ("Under the Carnes the old corner tower was turned into a gatehouse in the late 16th century. It keeps its 16th-century ground floor, with a passage through it, a very steep stone stair, and a room above with an arched fireplace. The roof space over the stair was fitted out as a dovecote.[[cite:cb29-cadw-llgate]] The house itself grew into a gentry home, with a doorway of the late 16th or early 17th century still in its south-east front.[[cite:cb29-cadw-llandough]]",
     "Dan y Carniaid trowyd yr hen dŵr cornel yn borthdy ddiwedd yr 16eg ganrif. Mae’n cadw ei lawr isaf o’r 16eg ganrif, gyda thramwyfa drwyddo, grisiau carreg serth iawn, ac ystafell uwchben gyda lle tân bwaog. Trowyd y gofod yn y to uwchben y grisiau yn golomendy.[[cite:cb29-cadw-llgate]] Tyfodd y tŷ ei hun yn gartref bonedd, gyda drws o ddiwedd yr 16eg ganrif neu ddechrau’r 17eg o hyd yn ei ffrynt de-ddwyreiniol.[[cite:cb29-cadw-llandough]]"),
    ("The gatehouse is a small, homely tower. Its walls lean inward at the base, its roofs are of stone slates, and its south gable juts out over the eaves with a window of wooden mullions. Beside it, tall gate piers topped with stone balls lead to the house.[[cite:cb29-cadw-llgate]]",
     "Tŵr bach, cartrefol yw’r porthdy. Mae ei furiau’n gogwyddo i mewn wrth y gwaelod, mae ei doeon o lechi carreg, ac mae ei dalcen deheuol yn bargodi dros y bondo gyda ffenestr o fyliynau pren. Wrth ei ymyl mae pyst gât uchel gyda pheli carreg ar eu pennau yn arwain at y tŷ.[[cite:cb29-cadw-llgate]]"),
    ("In 1677 Llandough passed into the great Penrice and Margam estate, when Sir Edward Mansel married the youngest daughter of the Carnes.[[cite:cb29-cadw-llandough]]",
     "Yn 1677 aeth Llandochau i stad fawr Pen-rhys a Margam, pan briododd Syr Edward Mansel ferch ieuengaf y Carniaid.[[cite:cb29-cadw-llandough]]"),
    ("## John Walters, Rector of Llandough",
     "## John Walters, Rheithor Llandochau"),
    ("The parish has a place in the story of the Cymraeg language. John Walters, born in 1721 near Forest Hall in the parish of Llanedi in Carmarthenshire, became rector of Llandough.[[cite:cb29-lewis-llanedy,wd-dwb-walters]] The first part of his English–Welsh dictionary came from the press at Cowbridge on 5 April 1770. Fourteen parts appeared between 1770 and 1783, and the rest was printed in London in 1794 with the help of Owain Myfyr.[[cite:wd-dwb-walters]]",
     "Mae gan y plwyf le yn hanes yr iaith Gymraeg. Daeth John Walters, a aned yn 1721 ger Forest Hall ym mhlwyf Llanedi yn Sir Gaerfyrddin, yn rheithor Llandochau.[[cite:cb29-lewis-llanedy,wd-dwb-walters]] Daeth rhan gyntaf ei eiriadur Saesneg–Cymraeg o’r wasg yn y Bont-faen ar 5 Ebrill 1770. Ymddangosodd pedair rhan ar ddeg rhwng 1770 a 1783, ac argraffwyd y gweddill yn Llundain yn 1794 gyda chymorth Owain Myfyr.[[cite:wd-dwb-walters]]"),
    ("Walters showed how English turns of phrase could be put into good Cymraeg, and he made a great many new words that have since become part of the language. Daniel Silvan Evans kept the dictionary at his elbow as he wrote his own.[[cite:wd-dwb-walters]] Lewis called Walters ‘an eminent Welsh divine and critic’.[[cite:cb29-lewis-llandough]]",
     "Dangosodd Walters sut y gellid troi ymadroddion Saesneg yn Gymraeg da, a bathodd nifer fawr o eiriau newydd sydd wedi ennill eu lle yn yr iaith. Cadwai Daniel Silvan Evans y geiriadur wrth ei benelin wrth ysgrifennu ei eiriadur ei hun.[[cite:wd-dwb-walters]] Galwodd Lewis Walters yn ‘ddiwinydd a beirniad Cymreig amlwg’.[[cite:cb29-lewis-llandough]]"),
    ("-> place-hendy-castle.html | Hendy Castle, in Walters’s home parish of Llanedi",
     "-> place-hendy-castle.html | Castell yr Hendy, ym mhlwyf genedigol Walters, Llanedi"),
    ("## A Home Again",
     "## Cartref Unwaith Eto"),
    ("Through the 18th century the house was let to local families, the Cottrells in 1706 and the Edmondes in 1775, and it slowly fell into disrepair. In 1803 John Price rented it, made large changes and built a new east wing. In 1869 Francis Edmonde Stacey, a barrister and sheriff, added battlemented bays to the west corner, and one bay window carries the date 1881.[[cite:cb29-cadw-llandough]]",
     "Drwy’r 18fed ganrif gosodwyd y tŷ i deuluoedd lleol, y Cottrelliaid yn 1706 a’r Edmondes yn 1775, a dadfeiliodd yn araf. Yn 1803 rhentiodd John Price ef, gwnaeth newidiadau mawr a chodi adain ddwyreiniol newydd. Yn 1869 ychwanegodd Francis Edmonde Stacey, bargyfreithiwr a siryf, ffenestri crwm bylchog at y gornel orllewinol, ac mae un ffenestr grom yn dwyn y dyddiad 1881.[[cite:cb29-cadw-llandough]]"),
    ("Inside and out the house shows all its ages. The south-east front rises three storeys and an attic, with sash windows, three gabled dormers and a large 19th-century conservatory. The north-west wing ends in a graceful bow, and on its second floor the old music room has a barrel-vaulted ceiling and a large mahogany fireplace. Below lies a cellar still fitted with wine shelves.[[cite:cb29-cadw-llandough]]",
     "Y tu mewn a’r tu allan mae’r tŷ yn dangos ei holl oesoedd. Mae’r ffrynt de-ddwyreiniol yn codi’n dri llawr ac atig, gyda ffenestri codi, tair ffenestr gromen dalcennog ac ystafell wydr fawr o’r 19eg ganrif. Mae’r adain ogledd-orllewinol yn gorffen mewn bwa gosgeiddig, ac ar ei hail lawr mae gan yr hen ystafell gerdd nenfwd casgen a lle tân mawr o fahogani. Oddi tano mae seler â silffoedd gwin ynddi o hyd.[[cite:cb29-cadw-llandough]]"),
    ("The Mansel Talbot family sold the estate in 1929, and Llandough Castle is still a private home.[[cite:cb29-cadw-llandough]] A battlemented wall runs from the gatehouse, and one pair of 19th-century iron gates in the grounds once stood at Cardiff Docks.[[cite:cb29-cadw-llwalls]] Cadw lists the house at Grade II* as a notable example of a late medieval fortified dwelling within a later gentry house, and the gatehouse at Grade II* too.[[cite:cb29-cadw-llandough,cb29-cadw-llgate]]",
     "Gwerthodd teulu Mansel Talbot y stad yn 1929, ac mae Castell Llandochau yn gartref preifat o hyd.[[cite:cb29-cadw-llandough]] Mae mur bylchog yn rhedeg o’r porthdy, a bu un pâr o gatiau haearn o’r 19eg ganrif yn y tiroedd unwaith yn Nociau Caerdydd.[[cite:cb29-cadw-llwalls]] Mae Cadw yn rhestru’r tŷ yn Radd II* fel enghraifft nodedig o annedd gaerog o ddiwedd yr Oesoedd Canol o fewn tŷ bonedd diweddarach, a’r porthdy yn Radd II* hefyd.[[cite:cb29-cadw-llandough,cb29-cadw-llgate]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> town-cowbridge.html | The town of Cowbridge",
     "-> town-cowbridge.html | Tref y Bont-faen"),
])


# ======================= Hendy Castle =======================
LONG["hendy-castle"] = _page([
    ("Hendy Castle is the name given to the Hendy Earthwork, a small square stronghold of earth and stone on the bank of the river Loughor at Hendy, in the parish of Llanedi in Carmarthenshire.[[cite:cb29-cadw-hendy]] Here the Loughor divides Carmarthenshire from Glamorgan, and the land around was the old Welsh commote of Carnwyllion.[[cite:cb29-lewis-llanedy,cb29-lloyd-carnwyll1]] No record names its builder, but the princes of Deheubarth and Gwynedd fought for this commote again and again.[[cite:cb29-cadw-hendy,cb29-brut-carnwyllion]]",
     "Castell yr Hendy yw’r enw a roddir ar Wrthglawdd yr Hendy, amddiffynfa fach sgwâr o bridd a cherrig ar lan afon Llwchwr yn yr Hendy, ym mhlwyf Llanedi yn Sir Gaerfyrddin.[[cite:cb29-cadw-hendy]] Yma mae Llwchwr yn gwahanu Sir Gaerfyrddin a Morgannwg, a’r tir o gwmpas oedd hen gwmwd Cymreig Carnwyllion.[[cite:cb29-lewis-llanedy,cb29-lloyd-carnwyll1]] Nid oes cofnod yn enwi ei adeiladydd, ond ymladdodd tywysogion Deheubarth a Gwynedd am y cwmwd hwn dro ar ôl tro.[[cite:cb29-cadw-hendy,cb29-brut-carnwyllion]]"),
    ("|| Stands | Beside the river Loughor at Hendy, community of Llanedi, Carmarthenshire[[cite:cb29-cadw-hendy]]",
     "|| Saif | Ger afon Llwchwr yn yr Hendy, cymuned Llanedi, Sir Gaerfyrddin[[cite:cb29-cadw-hendy]]"),
    ("|| Kind | A square enclosure, banked on three sides with the river on the fourth[[cite:cb29-cadw-hendy]]",
     "|| Math | Clostir sgwâr, gyda chlawdd ar dair ochr a’r afon ar y bedwaredd[[cite:cb29-cadw-hendy]]"),
    ("|| Size | About 25 yards square[[cite:cb29-cadw-hendy]]",
     "|| Maint | Tua 25 llath sgwâr[[cite:cb29-cadw-hendy]]"),
    ("|| Commote | Carnwyllion, in Cantref Eginog[[cite:cb29-lloyd-carnwyll1]]",
     "|| Cwmwd | Carnwyllion, yng Nghantref Eginog[[cite:cb29-lloyd-carnwyll1]]"),
    ("|| Protected | A scheduled monument since 9 November 1950[[cite:cb29-cadw-hendy]]",
     "|| Gwarchodir | Heneb gofrestredig er 9 Tachwedd 1950[[cite:cb29-cadw-hendy]]"),
    ("## The Earthwork by the River",
     "## Y Gwrthglawdd wrth yr Afon"),
    ("Cadw describes an enclosure about 25 yards square, built of earth and stone. A bank guards three sides, and the river itself guards the fourth. From outside, the bank rises about 12 feet above the ground, but from inside it stands only about 3 feet above the level of the yard, so the whole platform was raised well above the land around it.[[cite:cb29-cadw-hendy]]",
     "Mae Cadw yn disgrifio clostir tua 25 llath sgwâr, wedi’i godi o bridd a cherrig. Mae clawdd yn gwarchod tair ochr, a’r afon ei hun yn gwarchod y bedwaredd. O’r tu allan mae’r clawdd yn codi tua 12 troedfedd uwchben y tir, ond o’r tu mewn dim ond tua 3 troedfedd uwchben lefel yr iard y saif, felly codwyd yr holl lwyfan yn uchel uwchben y tir o’i gwmpas.[[cite:cb29-cadw-hendy]]"),
    ("Its exact date and purpose are not known. Cadw places it in the later prehistoric period or the Middle Ages, and it was scheduled on 9 November 1950 as a monument of national importance, well preserved, with a strong chance that evidence of its date, its building and its use still lies in the ground.[[cite:cb29-cadw-hendy]] It stands among the castle sites of Wales as Hendy Castle.",
     "Nid yw ei union ddyddiad na’i bwrpas yn hysbys. Mae Cadw yn ei osod yn y cyfnod cynhanesyddol diweddar neu yn yr Oesoedd Canol, ac fe’i cofrestrwyd ar 9 Tachwedd 1950 yn heneb o bwys cenedlaethol, wedi’i chadw’n dda, gyda phob siawns fod tystiolaeth o’i dyddiad, ei hadeiladu a’i defnydd yn y ddaear o hyd.[[cite:cb29-cadw-hendy]] Saif ymhlith safleoedd cestyll Cymru fel Castell yr Hendy."),
    ("## The Land of Carnwyll",
     "## Tir Carnwyll"),
    ("In the old order of Wales this was part of Ystrad Tywi. Its third cantref, Cantref Eginog, was known only by the names of its three commotes, Cydweli, Carnwyllion and Gŵyr. J. E. Lloyd thought Carnwyllion had been carved out of Cydweli, and he described ‘the land of Carnwyll’ lying along the Llwchwr, ‘rising in mountainous masses which confronted the eastern sun’.[[cite:cb29-lloyd-carnwyll1]]",
     "Yn hen drefn Cymru roedd hwn yn rhan o Ystrad Tywi. Adwaenid ei thrydydd cantref, Cantref Eginog, wrth enwau ei dri chwmwd yn unig, Cydweli, Carnwyllion a Gŵyr. Credai J. E. Lloyd i Garnwyllion gael ei naddu o Gydweli, a disgrifiodd ‘dir Carnwyll’ yn gorwedd ar hyd Llwchwr, ‘yn codi’n gruglwythi mynyddig yn wynebu haul y bore’.[[cite:cb29-lloyd-carnwyll1]]"),
    ("Llanedi was still counted in the hundred of Carnwyllion in 1849. Samuel Lewis described a parish nearly eight miles long and a mile and a quarter broad, along the river Loughor, which winds through a rich and narrow vale on its south side. The road from Swansea to Llandeilo crossed it, and its church stood on a high hill looking down on the Loughor. The land was high and hilly, with a light, dry soil that gave good crops of wheat, barley, oats and potatoes, and the smaller river Gwili ran along its northern side.[[cite:cb29-lewis-llanedy]] In the hamlet of Gwili was a rock with a natural hollow called Gwely Edi, the bed of the parish saint.[[cite:cb29-lewis-llanedy]]",
     "Roedd Llanedi yn dal i gael ei gyfrif yng nghantref Carnwyllion yn 1849. Disgrifiodd Samuel Lewis blwyf bron wyth milltir o hyd a milltir a chwarter o led, ar hyd afon Llwchwr, sy’n troelli drwy ddyffryn bras a chul ar ei ochr ddeheuol. Croesai’r ffordd o Abertawe i Landeilo ef, a safai ei eglwys ar fryn uchel yn edrych i lawr ar Lwchwr. Roedd y tir yn uchel a bryniog, gyda phridd ysgafn, sych a roddai gnydau da o wenith, haidd, ceirch a thatws, ac afon lai Gwili yn rhedeg ar hyd ei ochr ogleddol.[[cite:cb29-lewis-llanedy]] Yn nhreflan Gwili roedd craig â phant naturiol ynddi o’r enw Gwely Edi, gwely sant y plwyf.[[cite:cb29-lewis-llanedy]]"),
    ("## The Rising of 1136",
     "## Gwrthryfel 1136"),
    ("The great Welsh rising of 1136 began on this river. Between Loughor and Swansea, on 1 January 1136, a battle was fought in which the Cymry had their first taste of victory, killing more than 500 of their enemies. It was the signal for a general rising across South Wales.[[cite:cb29-lloyd-carnwyllion]]",
     "Dechreuodd gwrthryfel mawr y Cymry yn 1136 ar yr afon hon. Rhwng Casllwchwr ac Abertawe, ar 1 Ionawr 1136, ymladdwyd brwydr lle cafodd y Cymry flas cyntaf ar fuddugoliaeth, gan ladd mwy na 500 o’u gelynion. Hwn oedd yr arwydd i wrthryfel cyffredinol ar draws y De.[[cite:cb29-lloyd-carnwyllion]]"),
    ("Gruffudd ap Rhys rode at once to Gwynedd to ask the sons of Gruffudd ap Cynan for help. Meanwhile his wife Gwenllian, daughter of the king of Gwynedd, took the field herself and marched against the castle and town of Kidwelly. A little north of the town she met Maurice of London, lord of the district, and she fell there with her young son Morgan. The field still bears her name, Maes Gwenllian.[[cite:cb29-lloyd-carnwyllion]]",
     "Marchogodd Gruffudd ap Rhys ar unwaith i Wynedd i ofyn help gan feibion Gruffudd ap Cynan. Yn y cyfamser aeth ei wraig Gwenllian, merch brenin Gwynedd, i’r maes ei hun a gorymdeithio yn erbyn castell a thref Cydweli. Ychydig i’r gogledd o’r dref cyfarfu â Maurice de Londres, arglwydd y fro, a syrthiodd yno gyda’i mab ifanc Morgan. Mae’r maes yn dwyn ei henw o hyd, Maes Gwenllian.[[cite:cb29-lloyd-carnwyllion]]"),
    ("-> battle-maes-gwenllian.html | The battle of Maes Gwenllian, 1136",
     "-> battle-maes-gwenllian.html | Brwydr Maes Gwenllian, 1136"),
    ("## The Sons of the Lord Rhys",
     "## Meibion yr Arglwydd Rhys"),
    ("Carnwyllion lay between the Welsh lands of the Tywi valley and the Norman lordships of Kidwelly and Gower, and its fields saw hard fighting. On 2 July 1201 Maredudd ap Rhys, son of the Lord Rhys and lord of Cantref Bychan with its castle of Llandovery, was killed in the commote of Carnwyllion by the men of William of London, lord of Kidwelly.[[cite:cb29-lloyd-carnwyllion]]",
     "Gorweddai Carnwyllion rhwng tiroedd Cymreig dyffryn Tywi ac arglwyddiaethau Normanaidd Cydweli a Gŵyr, a gwelodd ei gaeau ymladd caled. Ar 2 Gorffennaf 1201 lladdwyd Maredudd ap Rhys, mab yr Arglwydd Rhys ac arglwydd y Cantref Bychan a’i gastell yn Llanymddyfri, yng nghwmwd Carnwyllion gan wŷr William de Londres, arglwydd Cydweli.[[cite:cb29-lloyd-carnwyllion]]"),
    ("The chronicler of Brut y Tywysogion mourned him in these words: ‘the terror of his enemies, the love of his friends, being like a lightning of fire between armed hosts, the hope of the South Wales men’.[[cite:cb29-brut-carnwyllion]]",
     "Galarodd croniclydd Brut y Tywysogion amdano yn y geiriau hyn: ‘dychryn ei elynion, cariad ei gyfeillion, fel mellten o dân rhwng lluoedd arfog, gobaith gwŷr y Deheubarth’.[[cite:cb29-brut-carnwyllion]]"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys",
     "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("## Carnwyllion Won Back",
     "## Ennill Carnwyllion yn Ôl"),
    ("Fourteen years later the Welsh came back in strength. In 1215, the Brut records, the young Rhys, Rhys Ieuanc, gathered a great army, took Cydweli and Carnwyllion and burned the castle, and then went on into Gower and took the castle of Llwchwr.[[cite:cb29-brut-carnwyllion]]",
     "Bedair blynedd ar ddeg yn ddiweddarach daeth y Cymry yn ôl yn gryf. Yn 1215, medd y Brut, casglodd Rhys Ieuanc fyddin fawr, cael Cydweli a Charnwyllion a llosgi’r castell, ac yna mynd ymlaen i Ŵyr a chipio castell Llwchwr.[[cite:cb29-brut-carnwyllion]]"),
    ("In 1216 Llywelyn ap Iorwerth gathered the princes of the South at Aberdyfi and shared out the lands they had won. Rhys Gryg was given Cantref Mawr and Cantref Bychan, and with them Cydweli and Carnwyllion.[[cite:cb29-lloyd-carnwyllion,cb29-brut-carnwyllion]]",
     "Yn 1216 casglodd Llywelyn ab Iorwerth dywysogion y De yn Aberdyfi a rhannu’r tiroedd a enillasant. Cafodd Rhys Gryg y Cantref Mawr a’r Cantref Bychan, a chyda hwy Gydweli a Charnwyllion.[[cite:cb29-lloyd-carnwyllion,cb29-brut-carnwyllion]]"),
    ("The commote stood in the way of war again in 1223. When the Earl William Marshal tried to march home to his lands in the West, Llywelyn sent his son Gruffudd with a large army, and Rhys Gryg with his men, to Carnwyllion to bar his road.[[cite:cb29-brut-carnwyllion]] In February and March 1257 the army of Llywelyn ap Gruffudd was busy between the Tywi and the Tawe, winning the Cymry of Gower, Kidwelly and Carnwyllion to his side.[[cite:cb29-lloyd-carnwyllion]]",
     "Safai’r cwmwd yn ffordd rhyfel eto yn 1223. Pan geisiodd yr Iarll William Marshal ymdeithio adref i’w diroedd yn y Gorllewin, anfonodd Llywelyn ei fab Gruffudd gyda byddin fawr, a Rhys Gryg gyda’i wŷr, i Garnwyllion i gau’r ffordd iddo.[[cite:cb29-brut-carnwyllion]] Yn Chwefror a Mawrth 1257 roedd byddin Llywelyn ap Gruffudd yn brysur rhwng Tywi a Thawe, yn ennill Cymry Gŵyr, Cydweli a Charnwyllion i’w hochr.[[cite:cb29-lloyd-carnwyllion]]"),
    ("Lordship of the commote changed hands quickly in those years. In August 1220 Llywelyn marched south once more. He reached the valley of the Tywi on the 29th, and after a skirmish at Carmarthen he persuaded Rhys Gryg to give up Kidwelly, Carnwyllion, Widigada and Gower.[[cite:cb29-lloyd-carnwyllion]]",
     "Newidiai arglwyddiaeth y cwmwd ddwylo’n gyflym yn y blynyddoedd hynny. Ym mis Awst 1220 gorymdeithiodd Llywelyn tua’r de unwaith eto. Cyrhaeddodd ddyffryn Tywi ar y 29ain, ac wedi ysgarmes yng Nghaerfyrddin perswadiodd Rhys Gryg i ildio Cydweli, Carnwyllion, Widigada a Gŵyr.[[cite:cb29-lloyd-carnwyllion]]"),
    ("-> person-rhys-gryg.html | Rhys Gryg",
     "-> person-rhys-gryg.html | Rhys Gryg"),
    ("-> person-llywelyn-fawr.html | Llywelyn ap Iorwerth",
     "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth"),
    ("-> place-kidwelly.html | Kidwelly Castle",
     "-> place-kidwelly.html | Castell Cydweli"),
    ("## Coal, College and Dictionary",
     "## Glo, Coleg a Geiriadur"),
    ("By the 19th century the wealth of Llanedi lay underground. Lewis wrote of mines of excellent anthracite coal, once worked only for the neighbourhood but by 1849 worked on a larger scale and shipped away. There was iron ore too, and a quarry of fine building stone, and the Llanelly railway ran along the far side of the Loughor. An annual fair was held on 8 November.[[cite:cb29-lewis-llanedy]]",
     "Erbyn y 19eg ganrif roedd cyfoeth Llanedi dan y ddaear. Ysgrifennodd Lewis am weithfeydd glo carreg rhagorol, a weithid unwaith ar gyfer y gymdogaeth yn unig ond erbyn 1849 ar raddfa fwy a’u hallforio. Roedd mwyn haearn hefyd, a chwarel o gerrig adeiladu da, a rhedai rheilffordd Llanelli ar hyd ochr arall Llwchwr. Cynhelid ffair flynyddol ar 8 Tachwedd.[[cite:cb29-lewis-llanedy]]"),
    ("In 1841 the parish had 1,098 people. Of its 5,200 acres, about 1,800 were ploughland, 2,000 pasture and 700 woodland, with 600 to 700 acres of common. It had chapels of the Calvinistic Methodists, the Particular Baptists and the Independents, a National school and four Sunday schools.[[cite:cb29-lewis-llanedy]]",
     "Yn 1841 roedd gan y plwyf 1,098 o bobl. O’i 5,200 erw, roedd tua 1,800 yn dir âr, 2,000 yn borfa a 700 yn goetir, gyda 600 i 700 erw o gomin. Roedd ganddo gapeli’r Methodistiaid Calfinaidd, y Bedyddwyr Neilltuol a’r Annibynwyr, ysgol Genedlaethol a phedair ysgol Sul.[[cite:cb29-lewis-llanedy]]"),
    ("King George IV gave the living of Llanedi to the new college of St David at Lampeter, which stands beside another old castle mound.[[cite:cb29-lewis-llanedy,cb29-cadw-college]] And the parish gave Wales a scholar. John Walters was born in 1721 at a cottage near Forest Hall in Llanedi. He became rector of Llandough near Cowbridge, and his English–Welsh dictionary, begun at Cowbridge in 1770, added a great many words to the Cymraeg language.[[cite:cb29-lewis-llanedy,wd-dwb-walters]]",
     "Rhoddodd y Brenin Siôr IV fywoliaeth Llanedi i goleg newydd Dewi Sant yn Llanbedr Pont Steffan, sy’n sefyll wrth ymyl hen dwmpath castell arall.[[cite:cb29-lewis-llanedy,cb29-cadw-college]] A rhoddodd y plwyf ysgolhaig i Gymru. Ganed John Walters yn 1721 mewn bwthyn ger Forest Hall yn Llanedi. Daeth yn rheithor Llandochau ger y Bont-faen, ac ychwanegodd ei eiriadur Saesneg–Cymraeg, a ddechreuwyd yn y Bont-faen yn 1770, nifer fawr o eiriau at y Gymraeg.[[cite:cb29-lewis-llanedy,wd-dwb-walters]]"),
    ("-> place-lampeter-castle.html | Lampeter Castle",
     "-> place-lampeter-castle.html | Castell Llanbedr Pont Steffan"),
    ("-> place-llandough-castle.html | Llandough Castle, where Walters was rector",
     "-> place-llandough-castle.html | Castell Llandochau, lle bu Walters yn rheithor"),
    ("## Rebecca at the Hendy Gate",
     "## Beca wrth Glwyd yr Hendy"),
    ("The road that crossed the Loughor at Hendy brought the Rebecca Riots here in 1843. Jack Hughes of Tŷ Isha near Tumble planned an attack on the Hendy and Pontarddulais toll gates for the night of 6 September. Captain Charles Napier, chief constable of Glamorgan, lay in wait with eight police officers and three magistrates, and there followed the first and only pitched battle between the Rebeccaites and the civil forces. Jack Hughes, his arm shattered by a pistol shot, was taken with David Jones and John Hugh.[[cite:rr-pont]]",
     "Daeth y ffordd a groesai Lwchwr yn yr Hendy â Helynt Beca yma yn 1843. Cynlluniodd Jac Hughes o Dŷ Isha ger y Tymbl ymosodiad ar glwydi tollau’r Hendy a Phontarddulais ar gyfer noson 6 Medi. Gorweddai’r Capten Charles Napier, prif gwnstabl Morgannwg, yn disgwyl gydag wyth heddwas a thri ynad, a bu’r frwydr agored gyntaf a’r unig un rhwng y Becaiaid a’r awdurdodau. Daliwyd Jac Hughes, a’i fraich wedi’i chwalu gan ergyd pistol, gyda David Jones a John Hugh.[[cite:rr-pont]]"),
    ("A few nights later the tollhouse at the Hendy gate was set on fire. Sarah Williams went at midnight to wake her neighbours, and she was killed that night. The inquest was held on Monday 11 September 1843 at the Black Horse in Pontarddulais, in the parish of Llanedi.[[cite:rr-hendy]]",
     "Ychydig nosweithiau’n ddiweddarach rhoddwyd tollty clwyd yr Hendy ar dân. Aeth Sarah Williams ganol nos i ddeffro ei chymdogion, a chafodd ei lladd y noson honno. Cynhaliwyd y cwest ddydd Llun 11 Medi 1843 yn y Black Horse ym Mhontarddulais, ym mhlwyf Llanedi.[[cite:rr-hendy]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> story-rebecca-riots.html | The Rebecca Riots",
     "-> story-rebecca-riots.html | Helynt Beca"),
    ("-> town-kidwelly.html | The town of Kidwelly",
     "-> town-kidwelly.html | Tref Cydweli"),
])


PLACES = [
    ("halkyn-castle", "Halkyn Castle", "Castell Helygain", "industrial", 53.2294, -3.18572, "1824–1827", "castle", "",
     "The castellated house of the Grosvenors below Halkyn Mountain, built by John Buckler in 1824–1827 on the wealth of the Flintshire lead mines.",
     "Plasty castellog y Grosvenoriaid islaw Mynydd Helygain, a godwyd gan John Buckler yn 1824–1827 ar gyfoeth gweithfeydd plwm Sir y Fflint."),
    ("hay-tump", "Hay Tump", "Tomen y Gelli", "medieval", 52.07265, -3.12995, "1100s", "castle", "",
     "The first castle of Hay: a small, steep motte by St Mary’s church, held for Bernard de Neufmarché by William Revel and seen by Leland as a ‘fortres of bataille’.",
     "Castell cyntaf y Gelli: mwnt bach, serth ger eglwys y Santes Fair, a ddelid dros Bernard de Neufmarché gan William Revel ac a welodd Leland fel ‘amddiffynfa ryfel’."),
    ("hen-domen", "Hen Domen", "Hen Domen", "medieval", 52.57429, -3.16169, "after 1070", "castle", "",
     "Roger of Montgomery’s timber castle above the Severn ford of Rhyd Chwima, taken by the Cymry in 1095 and the first Montgomery, Castell Baldwyn.",
     "Castell pren Roger de Montgomery uwchben rhyd Rhyd Chwima ar Hafren, a gipiwyd gan y Cymry yn 1095, y Drefaldwyn gyntaf, Castell Baldwyn."),
    ("hendy-castle", "Hendy Castle", "Castell yr Hendy", "medieval", 51.7107, -4.04918, "unknown", "castle", "",
     "A small square earthwork on the bank of the Loughor at Hendy, in the old commote of Carnwyllion fought over by the princes of Deheubarth.",
     "Gwrthglawdd bach sgwâr ar lan Llwchwr yn yr Hendy, yn hen gwmwd Carnwyllion y bu tywysogion Deheubarth yn ymladd amdano."),
    ("lampeter-castle", "Lampeter Castle", "Castell Llanbedr Pont Steffan", "medieval", 52.11445, -4.07623, "1100s", "castle", "",
     "Stephen’s Castle, the motte by the Teifi crossing at Lampeter, burned by Owain and Cadwaladr in 1137 and now in the grounds of St David’s College.",
     "Castell Stephan, y mwnt wrth groesfan Teifi yn Llanbedr Pont Steffan, a losgwyd gan Owain a Chadwaladr yn 1137 ac sydd bellach yn nhiroedd Coleg Dewi Sant."),
    ("llandough-castle", "Llandough Castle", "Castell Llandochau", "medieval", 51.44686, -3.44771, "1400s", "castle", "",
     "A late medieval tower, hall and gatehouse above the Thaw near Cowbridge, home of the Walsh family, the Herberts and Sir Edward Carne.",
     "Tŵr, neuadd a phorthdy o ddiwedd yr Oesoedd Canol uwchben Ddawan ger y Bont-faen, cartref teulu Walsh, yr Herbertiaid a Syr Edward Carne."),
]

PHOTOS = {
    "halkyn-castle": ("Halkin Castle, Flintshire.jpeg", "Halkyn Castle in a lithograph of 1826 by William Westall after John Buckler",
                      "Castell Helygain mewn lithograff o 1826 gan William Westall ar ôl John Buckler", "William Westall after John Buckler, National Library of Wales, public domain"),
    "hay-tump": ("Mound of Motte and Bailey Castle, Hay-on-Wye - geograph.org.uk - 583726.jpg", "Hay Tump, the castle mound near St Mary’s church",
                 "Tomen y Gelli, twmpath y castell ger eglwys y Santes Fair", "Pauline Eccles, CC BY-SA 2.0"),
    "hen-domen": ("Hen Domen castle mound - geograph.org.uk - 1088002.jpg", "The castle mound of Hen Domen, north of Montgomery",
                  "Twmpath castell Hen Domen, i’r gogledd o Drefaldwyn", "Richard Law, CC BY-SA 2.0"),
    "hendy-castle": ("Crossing the River Loughor at Hendy - geograph.org.uk - 7311164.jpg", "The river Loughor at Hendy, beside which the earthwork stands",
                     "Afon Llwchwr yn yr Hendy, y saif y gwrthglawdd ar ei glan", "Eirian Evans, CC BY-SA 2.0"),
    "lampeter-castle": ("Lampeter University Buildings, Old and New.jpg", "The old college buildings at Lampeter, beside the castle mound",
                        "Hen adeiladau’r coleg yn Llanbedr Pont Steffan, wrth ymyl twmpath y castell", "WelshDave, CC BY-SA 4.0"),
    "llandough-castle": ("Llandough Castle, Vale of Glamorgan 02.JPG", "Llandough Castle above the Thaw near Cowbridge",
                         "Castell Llandochau uwchben Ddawan ger y Bont-faen", "FruitMonkey, CC BY-SA 3.0"),
}
