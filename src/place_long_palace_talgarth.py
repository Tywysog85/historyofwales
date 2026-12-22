"""Talgarth and Llys Brychan, Brycheiniog: the chief royal seat of Brychan and the kings of Brycheiniog; the ten-minute
page (Ifan, 6 December 2026: "All the homes and palaces of the Kings and princes need pages", then "Write 1 royal homes
page, such as Llys Nefyn"). Same format as src/place_long_palace_llys_nefyn.py; the place id is "talgarth", so the page is
place-talgarth.html.

New sources, prefix tlg-, each opened and read on 7 December 2026: J. E. Lloyd, A History of Wales (1911), vols. I and II,
the Internet Archive text (vol. I pp. 270–272, 327, 331; vol. II pp. 396–397, 437–438); A. W. Wade-Evans, "The Brychan
Documents", Y Cymmrodor XIX (1906), the Internet Archive text (De Situ Brecheniauc and Cognacio Brychan, Latin and
translations, pp. 31–37); W. J. Rees, Lives of the Cambro British Saints (1853), Internet Archive (Life of St Cadoc,
pp. 311–313, and Bonedd y Saint); Theophilus Jones, The History of Brecknockshire, vol. I (Glanusk edition, 1909),
Internet Archive (pp. 1–2, 29–31, 37, 43); Gerald of Wales, Itinerary, Book I ch. 2 (Colt Hoare, Project Gutenberg);
Samuel Lewis, A Topographical Dictionary of Wales (1834), vol. II, "Talgarth" (Internet Archive).
Older keys reused, notes read: g02-cadw-talgarthchurch (Cadw listing of St Gwendoline's), f13b-cpat-talgarth (CPAT
historic settlement survey), g02-dwb-brychan (DWB).
Llangorse crannog is only touched on, with a link to place-llangorse-crannog.html.
Left out for want of a source that could be opened here: Coflein and the CPAT HER record for a "Llys Brychan" site (no
earthwork of Brychan's court is known to the sources read; the page says so).
House rules (EDITORIAL.md): proud of Brychan and the kings of Brycheiniog; King Arthur is a king, never a legend; the
Cymry, Cymraeg; English place names on English pages (Brecon, Llangorse; Bannau Brycheiniog kept); miles, not km.
"""
from person_long_common import src

LONG, CITES = {}, {}

_LLOYD_T = "A History of Wales from the Earliest Times to the Edwardian Conquest"
_LLOYD_BY = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_V1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_V2 = "https://archive.org/details/historyofwalesfr02lloyuoft"
_WADE = ("A. W. Wade-Evans, Y Cymmrodor XIX (1906); Internet Archive", "A. W. Wade-Evans, Y Cymmrodor XIX (1906); Internet Archive")
_WADE_URL = "https://archive.org/details/ycymmrodor19cymmuoft"
_REES = ("W. J. Rees, Lives of the Cambro British Saints (Llandovery, 1853); Internet Archive",
         "W. J. Rees, Lives of the Cambro British Saints (Llanymddyfri, 1853); Internet Archive")
_REES_URL = "https://archive.org/details/livesofcambrobri00rees"
_JONES = ("Theophilus Jones, The History of Brecknockshire, vol. I (Glanusk edition, Brecknock, 1909); Internet Archive",
          "Theophilus Jones, The History of Brecknockshire, cyf. I (argraffiad Glanusk, Aberhonddu, 1909); Internet Archive")
_JONES_URL = "https://archive.org/details/historyofcountyo01jone"


def _l(key, vol, pages, url, note_en, note_cy):
    CITES[key] = src("Lloyd, History of Wales", "Lloyd, History of Wales", f"{_LLOYD_T}, vol. {vol}, {pages}", _LLOYD_BY[0], _LLOYD_BY[1],
                     note_en, note_cy, url=url)


_l("tlg-lloyd-brycheiniog", "I", "pp. 270–272", _V1,
   "Between the Epynt range, the Black Mountains of Talgarth and the Brecknock Beacons lie the fertile valleys of the Usk and "
   "the Llynfi: the land of Brycheiniog, an independent realm from the earliest time of which Welsh tradition speaks, named "
   "from Brychan, whose father was of Irish origin; the ancient lists give him twelve sons and twenty-four daughters, most "
   "of them said to have taken the religious life; the storytellers of Brecknock told of his marvellous ride to meet the "
   "hosts of Deheubarth with the fetter hanging from his horse’s foot, and of his crushing defeat of the invaders, whose "
   "bodies made three great cairns; the later kings traced their descent to him through his son Rhain Dremrudd, and he may "
   "be regarded as the real founder of the dynasty; in the 7th century Awst seems to have ruled, later Tewdwr ap Rhain and "
   "Elwystl ab Awst shared the rule, and in the age of Alfred Elise ap Tewdwr held it; Brycheiniog kept its independence "
   "until the 10th century was well advanced; three cantrefs, Einon having the cantref of Talgarth in one account; before "
   "the Norman invasion ‘the chief royal residence of the country was Talgarth, where Brychan himself is said to have held "
   "kingly state’; commanding the vale of Llynfi, it guarded the likeliest approach of an English host; Trecastell and "
   "Ystrad Yw were other strongholds; Talgarth ‘is, perhaps, the Garth Matrun’ of the Brychan story; Cynog was the chief "
   "saint and Merthyr Cynog his burial place; Llangors was an old monastery held by the bishops of Llandaff.",
   "Rhwng Mynydd Epynt, y Mynyddoedd Duon a Bannau Brycheiniog gorwedd dyffrynnoedd ffrwythlon Wysg a Llynfi: gwlad "
   "Brycheiniog, teyrnas annibynnol o’r amser cynharaf y sonia traddodiad Cymru amdano, a enwyd ar ôl Brychan, yr oedd ei "
   "dad o dras Wyddelig; rhydd yr hen restrau iddo ddeuddeg mab a phedair merch ar hugain, y rhan fwyaf, meddir, wedi "
   "dilyn y bywyd crefyddol; adroddai cyfarwyddiaid Brycheiniog am ei daith ryfeddol i gyfarfod â lluoedd Deheubarth a’r "
   "llyffethair yn hongian o droed ei geffyl, ac am ei fuddugoliaeth lethol ar y goresgynwyr, y gwnaed tair carnedd fawr "
   "o’u cyrff; olrheiniai’r brenhinoedd diweddarach eu tras iddo drwy ei fab Rhain Dremrudd, a gellir ei ystyried yn wir "
   "sylfaenydd y llinach; yn y seithfed ganrif ymddengys mai Awst a deyrnasai, wedyn rhannodd Tewdwr ap Rhain ac Elwystl ab "
   "Awst y deyrnas, ac yn oes Alfred Elise ap Tewdwr a’i daliai; cadwodd Brycheiniog ei hannibyniaeth hyd ymhell i’r "
   "ddegfed ganrif; tri chantref, ac mewn un hanes cafodd Einon gantref Talgarth; cyn dyfod y Normaniaid Talgarth oedd prif "
   "breswylfa frenhinol y wlad, lle dywedir i Frychan ei hun gadw ei lys; gan reoli dyffryn Llynfi, gwarchodai’r ffordd y "
   "byddai byddin Seisnig debycaf o’i chymryd; roedd Trecastell ac Ystrad Yw yn gadarnleoedd eraill; efallai mai Talgarth "
   "yw Garth Matrun hanes Brychan; Cynog oedd y prif sant a Merthyr Cynog ei fan claddu; roedd Llan-gors yn hen fynachlog "
   "yn nwylo esgobion Llandaf.")
_l("tlg-lloyd-elise", "I", "p. 327", _V1,
   "In Brycheiniog Elise ap Tewdwr, ‘of the line of old Brychan’, feared for his crown when the sons of Rhodri were "
   "pressing on the south; with Hyfaidd of Dyfed, Hywel ap Rhys of Glywysing and the kings of Gwent he placed himself under "
   "the patronage of Alfred, as Asser describes in 893.",
   "Ym Mrycheiniog ofnai Elise ap Tewdwr, ‘o linach yr hen Frychan’, am ei goron pan oedd meibion Rhodri’n pwyso ar y De; "
   "gyda Hyfaidd o Ddyfed, Hywel ap Rhys o Lywysing a brenhinoedd Gwent rhoddodd ei hun dan nawdd Alfred, fel y disgrifia "
   "Asser yn 893.")
_l("tlg-lloyd-916", "I", "p. 331", _V1,
   "In the early summer of 916 Æthelflæd invaded the realm of Brycheiniog, stormed a royal stronghold near Llyn Safaddon "
   "and captured the queen and a number of followers of the court; the reigning king was probably Tewdwr ab Elise, son of "
   "the contemporary of Asser.",
   "Ddechrau haf 916 ymosododd Æthelflæd ar deyrnas Brycheiniog, cipiodd gadarnle brenhinol ger Llyn Syfaddan a dal y "
   "frenhines a nifer o wŷr y llys; Tewdwr ab Elise, mab cyfoeswr Asser, oedd y brenin, mae’n debyg.")
_l("tlg-lloyd-1088", "II", "pp. 396–397", _V2,
   "By 1088 Bernard of Neufmarché had begun the conquest of Brycheiniog, giving Glasbury to St Peter’s, Gloucester; "
   "entering where a passage lies open between the Black Mountains and the Wye to the Llynfi valley and the vale of Usk, "
   "he had probably occupied ‘Talgarth, the Welsh capital of the district’ when the death of Rhys ap Tewdwr in 1093 gave "
   "him a completer triumph.",
   "Erbyn 1088 roedd Bernard de Neufmarché wedi dechrau goresgyn Brycheiniog, gan roi’r Clas-ar-Wy i abaty Sant Pedr, "
   "Caerloyw; gan ddod i mewn lle mae bwlch yn agored rhwng y Mynyddoedd Duon a Gwy i ddyffryn Llynfi a dyffryn Wysg, roedd "
   "wedi meddiannu Talgarth, ‘prifddinas Gymreig yr ardal’, mae’n debyg, pan roddodd marwolaeth Rhys ap Tewdwr yn 1093 "
   "fuddugoliaeth lwyrach iddo.")
_l("tlg-lloyd-bernard", "II", "pp. 437–438", _V2,
   "Talgarth, ‘the ancient capital of Brycheiniog’, was retained by Bernard in his own hands; between Brecon and Talgarth "
   "Roger of Baskerville held land; about the middle of the 12th century Walter son of Richard fitz Pons ruled Cantref "
   "Selyf from his castle of Bronllys overhanging the Llynfi.",
   "Cadwodd Bernard Dalgarth, ‘hen brifddinas Brycheiniog’, yn ei law ei hun; rhwng Aberhonddu a Thalgarth daliai Roger o "
   "Baskerville dir; tua chanol y ddeuddegfed ganrif rheolai Walter fab Richard fitz Pons Gantref Selyf o’i gastell ym "
   "Mronllys uwchben Llynfi.")

CITES["tlg-wade-desitu"] = src(
    "Wade-Evans, De Situ Brecheniauc", "Wade-Evans, De Situ Brecheniauc",
    "The Brychan Documents: De Situ Brecheniauc, translation (pp. 31–34)", _WADE[0], _WADE[1],
    "Written early in the 13th century by a scribe who knew no Welsh, from a manuscript at least as old as the 11th century; "
    "the Cognacio Brychan is a 17th-century copy of a 13th-century document, independent of it; ‘Brecheniauc received its "
    "name first from Brachan. In the beginning, Teuderic was king of that district. He formerly came to Garthmatrun’; "
    "Marchell sent to Ireland with three hundred men, a hundred dying at Lan Semin, a hundred at Methrum, then from Port "
    "Maur to Anlac son of Coronac, who married her and vowed to return to Britain if she bore a son; Brachan born in Benni, "
    "fostered by Drichan; the boar, the stag and the fish at the river Ischir foretold his wealth, and the beech full of bees "
    "and honey; given as hostage to the king of Powys; father of Kynauc, to whom he gave a torque still kept as a relic; "
    "the sons and daughters, including Gladus mother of Cadoc, Meleri grandmother of David, Tutglid mother of Brochuail, "
    "Nyuein, Guaur mother of Llywarch Hen, ‘Guen daughter of Brachan in Talgarth’; Brachan’s tomb in Enysbrachan near "
    "Mannia; Anlauch’s tomb before the door of the church of Lanespetit; three wives.",
    "Ysgrifennwyd ddechrau’r drydedd ganrif ar ddeg gan gopïwr heb Gymraeg, o lawysgrif o leiaf mor hen â’r unfed ganrif ar "
    "ddeg; copi o’r ail ganrif ar bymtheg o ddogfen o’r drydedd ganrif ar ddeg yw’r Cognacio Brychan, yn annibynnol arno; "
    "‘Cafodd Brycheiniog ei henw gyntaf gan Frychan. Yn y dechrau Tewdrig oedd brenin y wlad. Daeth gynt i Garthmadrun’; "
    "anfonwyd Marchell i Iwerddon gyda thri chant o wŷr, cant yn marw yn Llansemin, cant ym Methrwm, yna o Borth Mawr at "
    "Anlach fab Coronac, a’i priododd ac addo dychwelyd i Brydain pe rhoddai fab iddo; ganed Brychan ym Menni, a’i fagu gan "
    "Drichan; rhagfynegodd y baedd, y carw a’r pysgodyn wrth afon Ysgir ei gyfoeth, a’r ffawydden yn llawn gwenyn a mêl; "
    "rhoddwyd ef yn wystl i frenin Powys; tad Cynog, y rhoddodd iddo dorch a gedwid yn grair; y meibion a’r merched, gan "
    "gynnwys Gwladus mam Cadog, Meleri nain Dewi, Tudglid mam Brochwel, Nyfain, Gwawr mam Llywarch Hen, ‘Gwen ferch Brychan "
    "yn Nhalgarth’; bedd Brychan yn Ynys Brychan ger Manaw; bedd Anlach o flaen drws eglwys Llansbyddyd; tair gwraig.",
    url=_WADE_URL)
CITES["tlg-wade-cognacio"] = src(
    "Wade-Evans, Cognacio Brychan", "Wade-Evans, Cognacio Brychan",
    "The Brychan Documents: Cognacio Brychan, translation (pp. 35–37)", _WADE[0], _WADE[1],
    "Brachan brought to Britain at two years old and fostered by Drichan for seven years; given as hostage to the king of "
    "Powys, Banadyl; his son Kynauc baptized by saint Gastayn, ‘whose church is now situated by Mara’; when his father "
    "Anlach died ‘he assembled the nobles of his kingdom to discuss concerning his succession. They, beholding so much "
    "diligence, grace and nobleness shining in [Brachan], raised him to be king’; ‘Whilst he was reigning with lustre’ he "
    "married three wives in succession; thirteen sons, among them Kynauc, and ‘Rein Vrem Rud, who reigned after his "
    "father’, and Clytwyn, conqueror of the Deheubarth; twenty-four daughters, among them Gluadis wife of Gwenlluc and "
    "mother of St Cadoc, Meleri, Gwawr mother of Llywarch Hen, ‘Gwen in Talgarth’, Cledei in Emlyn.",
    "Daethpwyd â Brychan i Brydain yn ddwyflwydd a’i fagu gan Drichan am saith mlynedd; rhoddwyd ef yn wystl i frenin Powys, "
    "Banadyl; bedyddiwyd ei fab Cynog gan Sant Gastayn, ‘y mae ei eglwys yn awr wrth Mara’; pan fu farw ei dad Anlach, "
    "casglwyd pendefigion ei deyrnas i drafod yr olyniaeth, a hwythau, o weld cymaint o ddiwydrwydd, gras a bonedd yn "
    "disgleirio ynddo, a’i codasant yn frenin; tra teyrnasai’n ddisglair priododd dair gwraig yn olynol; tri mab ar ddeg, "
    "yn eu plith Cynog, a ‘Rhain Dremrudd, a deyrnasodd ar ôl ei dad’, a Chlydwyn, gorchfygwr y Deheubarth; pedair merch ar "
    "hugain, yn eu plith Gwladus gwraig Gwynllyw a mam Sant Cadog, Meleri, Gwawr mam Llywarch Hen, ‘Gwen yn Nhalgarth’, "
    "Clydai yn Emlyn.",
    url=_WADE_URL)
CITES["tlg-rees-cadoc"] = src(
    "Rees, Life of St Cadoc", "Rees, Buchedd Sant Cadog",
    "The Life of Saint Cadoc, prologue, English translation (pp. 311–313)", _REES[0], _REES[1],
    "King Gwynlliw wished to marry Gwladys, daughter of ‘a certain regulus called Brychan’, and sent many messengers, but "
    "her father refused; Gwynlliw sent three hundred men, who ‘came to the court of the aforesaid regulus, which is called "
    "Talgarth, and found the young lady before the door of her residence, sitting with her sisters’, and took her away; "
    "Brychan called his friends and neighbours, pursued, slew two hundred and followed to the hill on the border called "
    "Bochriwcarn; there ‘three brave heroes, Arthur, with his two knights, namely, Kai and Bedwir’ were playing dice; asked "
    "whose land it was, Gwynlliw answered that he owned it, and Arthur and his companions drove Brychan’s men back to their "
    "own country; Gwynlliw took Gwladys to his palace on the hill afterwards called Alltwynlliw; ‘from Gwynlliw, Gwynllwg, "
    "and from Brychan, Brycheiniog are called’; Rees’s note: Talgarth, a place in Brecknockshire about 9 miles east of "
    "Brecknock.",
    "Dymunai’r Brenin Gwynllyw briodi Gwladys, merch ‘rhyw frenin bach o’r enw Brychan’, ac anfonodd lawer o negeswyr, ond "
    "gwrthododd ei thad; anfonodd Gwynllyw dri chant o wŷr, a ddaeth ‘i lys y brenin hwnnw, a elwir Talgarth, a chael y "
    "ferch o flaen drws ei thŷ, yn eistedd gyda’i chwiorydd’, a’i chymryd; galwodd Brychan ei gyfeillion a’i gymdogion, "
    "ymlidiodd, lladdodd ddau gant a dilyn hyd y bryn ar y ffin a elwir Bochriw Carn; yno roedd ‘tri arwr dewr, Arthur a’i "
    "ddau farchog, sef Cai a Bedwyr’ yn chwarae dis; o ofyn tir pwy ydoedd, atebodd Gwynllyw mai ei dir ef ydoedd, a gyrrodd "
    "Arthur a’i gymdeithion wŷr Brychan yn ôl i’w gwlad eu hunain; aeth Gwynllyw â Gwladys i’w lys ar y bryn a elwid wedyn "
    "yn Allt Wynllyw; ‘o Wynllyw y gelwir Gwynllŵg, ac o Frychan Brycheiniog’; nodyn Rees: Talgarth, lle yn sir Frycheiniog "
    "tua 9 milltir i’r dwyrain o Aberhonddu.",
    url=_REES_URL)
CITES["tlg-rees-bonedd"] = src(
    "Rees, Bonedd y Saint", "Rees, Bonedd y Saint",
    "Achau y Saint / genealogies of the saints, Welsh text and English translation, no. 48", _REES[0], _REES[1],
    "‘Gwen, verch Vrychan yn Talgarth’: ‘Gwen was daughter of Brychan, in Talgarth’; the same list gives Brychan as son of "
    "Corinawg, king of Ireland, and of Marchell daughter of Tewdrig.",
    "‘Gwen, verch Vrychan yn Talgarth’; mae’r un rhestr yn rhoi Brychan yn fab i Gorinawg, brenin Iwerddon, ac i Farchell "
    "ferch Tewdrig.",
    url=_REES_URL)
CITES["tlg-jones-garth"] = src(
    "Jones, History of Brecknockshire", "Jones, History of Brecknockshire",
    "Vol. I, chapter I, ‘Ancient and present name of the county’ (pp. 1–2)", _JONES[0], _JONES[1],
    "Brecknockshire was anciently known as Garthmarthrin or Garthmadrin; ‘Brychan inherited from his mother the territory of "
    "Garthmarthrin, which he called after his own name Brycheiniog’; Theophilus Jones noted that the name remained until "
    "the fall of the Stafford dukes of Buckingham, for the Augmentation Office rolls of Queen Mary’s reign record rents of "
    "assize ‘from tenants at will in Garthmadryn’ within the lordship of Brecknock; he read the name as garth, ‘a cliff or "
    "abrupt eminence’, and madrin, an old word for a fox.",
    "Gelwid sir Frycheiniog gynt yn Garthmarthrin neu Garthmadrin; etifeddodd Brychan diriogaeth Garthmadrin gan ei fam, a’i "
    "galw ar ei enw ei hun yn Frycheiniog; nododd Theophilus Jones i’r enw barhau hyd gwymp dugiaid Stafford o Buckingham, "
    "oherwydd mae rholiau Swyddfa’r Ychwanegiadau yn nheyrnasiad y Frenhines Mari yn cofnodi rhenti ‘gan denantiaid wrth "
    "ewyllys yng Ngarthmadryn’ yn arglwyddiaeth Brycheiniog; darllenai’r enw fel garth, ‘clogwyn neu godiad serth’, a madrin, "
    "hen air am lwynog.",
    url=_JONES_URL)
CITES["tlg-jones-brychan"] = src(
    "Jones, History of Brecknockshire", "Jones, History of Brecknockshire",
    "Vol. I, chapters II–III, Brychan and his family (pp. 29–31, 37, 43)", _JONES[0], _JONES[1],
    "Jones printed the Cognacio from the Cottonian library as ‘The Birth of Brychan’, and its English version: Brychan born at "
    "Benni and brought to Brecheiniog at four; his father Aulach is said to have died in Breconshire and been buried at "
    "Llanspyddid, where an uninscribed stone is thought to mark him; Brychan succeeded in the government of Breconshire, and "
    "a manuscript in Jesus College says he began his reign in the year 400 and died in 450; the arms of Marchell and Brychan, "
    "quartered, became the arms of the county of Brecon; Gwen or Gwenllian married Llyr Merini and was mother of Caradog "
    "Freichfras, ‘whom we shall soon see possessing Breconshire’, and ‘Llewelyn Offeriad says she was buried in Talgarth’.",
    "Argraffodd Jones y Cognacio o lyfrgell Cotton fel ‘Genedigaeth Brychan’, a’i fersiwn Saesneg: ganed Brychan ym Menni a "
    "daethpwyd ag ef i Frycheiniog yn bedair oed; dywedir i’w dad Aulach farw ym Mrycheiniog a’i gladdu yn Llansbyddyd, lle "
    "credir bod carreg heb arysgrif yn ei goffáu; olynodd Brychan i lywodraeth Brycheiniog, a dywed llawysgrif yng Ngholeg "
    "yr Iesu iddo ddechrau teyrnasu yn y flwyddyn 400 a marw yn 450; daeth arfau Marchell a Brychan, wedi’u chwarteru, yn "
    "arfau sir Frycheiniog; priododd Gwen neu Wenllian â Llŷr Merini a bu’n fam i Garadog Freichfras, a ‘dywed Llywelyn "
    "Offeiriad iddi gael ei chladdu yn Nhalgarth’.",
    url=_JONES_URL)
CITES["tlg-gerald"] = src(
    "Gerald, Itinerary", "Gerallt, Hynt",
    "The Itinerary of Archbishop Baldwin through Wales, Book I, chapter 2",
    "Gerald of Wales, translated by Sir Richard Colt Hoare (1806); Project Gutenberg",
    "Gerallt Gymro, cyfieithiad Syr Richard Colt Hoare (1806); Project Gutenberg",
    "‘A powerful and noble personage, by name Brachanus, was in ancient times the ruler of the province of Brecheinoc, and "
    "from him it derived this name. The British histories testify that he had four-and-twenty daughters, all of whom, "
    "dedicated from their youth to religious observances, happily ended their lives in sanctity’; many churches in Wales "
    "bear their names; Brecheinoc abounds in grain, pasture, woods, salmon and trout; at the lake Gruffudd ap Rhys "
    "commanded the birds to sing, and they proclaimed him; ‘Towards the east are the mountains of Talgarth and Ewyas’.",
    "Gŵr nerthol a bonheddig o’r enw Brychan oedd gynt yn llywodraethu talaith Brycheiniog, ac ohono ef y cafodd ei henw; "
    "tystia hanesion y Brytaniaid fod ganddo bedair merch ar hugain, a phob un, wedi’i chysegru o’i hieuenctid i "
    "ddefosiwn, a orffennodd ei bywyd mewn sancteiddrwydd; mae llawer o eglwysi yng Nghymru’n dwyn eu henwau; mae "
    "Brycheiniog yn llawn ŷd, porfa, coed, eogiaid a brithyll; wrth y llyn gorchmynnodd Gruffudd ap Rhys i’r adar ganu, "
    "a chyhoeddasant ef; ‘Tua’r dwyrain mae mynyddoedd Talgarth ac Euas’.",
    url="https://www.gutenberg.org/ebooks/1148")
CITES["tlg-lewis"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "A Topographical Dictionary of Wales, vol. II, ‘Talgarth’",
    "Samuel Lewis (London: S. Lewis and Co., 1834); Internet Archive", "Samuel Lewis (Llundain: S. Lewis and Co., 1834); Internet Archive",
    "A parish 9 miles east-north-east of Brecknock, with 1,473 inhabitants, 741 in the borough; named from its place in "
    "front of the Black Mountains; it once comprised three lordships marcher, English Talgarth, Welsh Talgarth and Dinas, "
    "and was anciently a borough and market town with many fairs, the fairs alone remaining; on an eminence above the river "
    "Ennig, crossed by a one-arched stone bridge; Pont y Twr, ‘the Tower bridge’, over the Llynfi, named from a square tower, "
    "now part of a small farmhouse, which Leland supposed the old borough gaol; seven fairs a year for horses and cattle; the "
    "church of St Gwendeline or Gwenvrewi, spacious and ancient, with a square embattled tower with turrets, nave and south "
    "aisle on five arches, and a churchyard of yews with a prospect over Hereford and Radnor; Trevecca House built by Howel "
    "Harris, born there in 1714, seat of his religious community, which made some of the finest flannel in Wales.",
    "Plwyf 9 milltir i’r dwyrain-gogledd-ddwyrain o Aberhonddu, â 1,473 o drigolion, 741 yn y fwrdeistref; wedi’i enwi o’i "
    "le o flaen y Mynyddoedd Duon; bu unwaith yn dair arglwyddiaeth y mers, Talgarth Saesneg, Talgarth Gymreig a Dinas, ac "
    "yn fwrdeistref a thref farchnad gynt â llawer o ffeiriau, a’r ffeiriau’n unig sy’n aros; ar godiad uwchlaw afon Enig, "
    "a phont garreg un bwa drosti; Pont y Tŵr dros Lynfi, a enwyd ar ôl tŵr sgwâr, rhan o ffermdy bach erbyn hyn, a dybiai "
    "Leland mai hen garchar y fwrdeistref ydoedd; saith ffair y flwyddyn i geffylau a gwartheg; eglwys y Santes Gwen, "
    "helaeth a hynafol, â thŵr sgwâr bylchog â thyredau, corff ac ystlys ddeheuol ar bum bwa, a mynwent o ywennod â golwg "
    "dros Henffordd a Maesyfed; codwyd Tŷ Trefeca gan Hywel Harris, a aned yno yn 1714, cartref ei gymuned grefyddol, a "
    "wnâi beth o’r wlanen orau yng Nghymru.",
    url="https://archive.org/details/topographicaldic12lewi")


LONG["talgarth"] = dict(
    en=[
        "At the foot of the Black Mountains, where the little river Ennig tumbles down through the town to meet the Llynfi, "
        "stands Talgarth. Today it is a quiet market town of grey stone houses round a church on the hill. Before the "
        "Normans came it was the chief royal seat of Brycheiniog, the kingdom that gave Brecknockshire its name, and the "
        "place where, the old books say, Brychan himself held his court.[[cite:tlg-lloyd-brycheiniog,g02-cadw-talgarthchurch]] "
        "Here his daughters sat at the door of the royal house, here the kings of his line ruled the valley of the Llynfi, "
        "and here one of his daughters, Gwen, was laid to rest.",
        "|| The court | The chief royal seat of Brycheiniog before the Normans[[cite:tlg-lloyd-brycheiniog]]",
        "|| King | Brychan, founder of Brycheiniog, and the kings of his line[[cite:tlg-lloyd-brycheiniog,tlg-wade-cognacio]]",
        "|| Name | Talgart in 1121: the end of the ridge[[cite:f13b-cpat-talgarth]]",
        "|| Royal saint | Gwen, daughter of Brychan, ‘in Talgarth’[[cite:tlg-wade-desitu,tlg-rees-bonedd]]",
        "## The Land of Brychan",
        "Brycheiniog was a kingdom of rich valleys ringed by mountains. J. E. Lloyd drew it in a single sentence: between "
        "the long ridge of Epynt, ‘the towering mass of the Black Mountains of Talgarth’ and the peaks of Bannau "
        "Brycheiniog lie the fertile valleys of the Usk and the Llynfi, ‘here contracting in narrow woodland passes and "
        "there broadening out in luxuriant meadows’.[[cite:tlg-lloyd-brycheiniog]] Gerald of Wales, who lived here as "
        "Archdeacon of Brecon in the twelfth century, praised its grain, its pastures and woods, and its rivers full of "
        "salmon and trout.[[cite:tlg-gerald]]",
        "From the earliest times that Welsh tradition remembers, Brycheiniog was its own kingdom. Its founder, in every "
        "account, was Brychan, and the land took his name.[[cite:tlg-lloyd-brycheiniog]] Gerald put it plainly: ‘A powerful "
        "and noble personage, by name Brachanus, was in ancient times the ruler of the province of Brecheinoc, and from him "
        "it derived this name.’[[cite:tlg-gerald]] The oldest Brecon text says the same in its first line: ‘Brecheniauc "
        "received its name first from Brachan.’[[cite:tlg-wade-desitu]]",
        "Before the Normans came, Lloyd wrote, ‘the chief royal residence of the country was Talgarth, where Brychan "
        "himself is said to have held kingly state’. It stood where it could command the vale of the Llynfi, the road an "
        "English army was most likely to take into the kingdom.[[cite:tlg-lloyd-brycheiniog]] Cadw’s record of the church "
        "says the same: Talgarth was the chief royal home of the royal house of Brycheiniog.[[cite:g02-cadw-talgarthchurch]]",
        "-> person-brychan.html | Brychan Brycheiniog",
        "-> kings-brycheiniog.html | The kings of Brycheiniog",
        "## Garth Madryn",
        "Before it was Brycheiniog, the old books say, the land was called Garth Madryn. The De Situ Brecheniauc, ‘On the "
        "Situation of Brycheiniog’, begins with Teuderic, Tewdrig, king of the district, who ‘formerly came to "
        "Garthmatrun’.[[cite:tlg-wade-desitu]] Brychan, in the account Theophilus Jones printed, ‘inherited from his mother "
        "the territory of Garthmarthrin, which he called after his own name Brycheiniog’.[[cite:tlg-jones-garth]]",
        "The old name lasted a very long time. Theophilus Jones, the great historian of the county, found it still in use "
        "in the reign of Queen Mary, in the rolls that listed the rents paid ‘from tenants at will in Garthmadryn’ within "
        "the lordship of Brecon. He read it as garth, a steep hill or cliff, and madrin, an old word for a fox: the hill "
        "of the foxes.[[cite:tlg-jones-garth]]",
        "Where was Garth Madryn itself? Lloyd thought that Talgarth ‘is, perhaps, the Garth Matrun’ of the Brychan "
        "story.[[cite:tlg-lloyd-brycheiniog]] The name Talgarth itself means ‘the end of the ridge’, and it is first "
        "written down as Talgart in 1121.[[cite:f13b-cpat-talgarth]] The ridge is the long spur of the Black Mountains "
        "that rises above the town, and the royal seat stood at its foot.",
        "## The Birth of Brychan",
        "The story of Brychan’s birth comes down to us in two short Latin texts from Brecon, the De Situ Brecheniauc and "
        "the Cognacio Brychan. The first was written early in the thirteenth century by a scribe who knew no Welsh, copying "
        "a book at least as old as the eleventh century. The second is a later copy of another thirteenth-century text, and "
        "the two are independent of each other.[[cite:tlg-wade-desitu]] A. W. Wade-Evans printed both in 1906, with "
        "English translations.",
        "King Tewdrig had a daughter, Marchell. One bitter winter he sent her across the sea to Ireland, with three "
        "hundred men, to marry Anlach, son of the king of that country. On the first night, at Llansemin, a hundred of her "
        "men died of the cold, and on the second night at Methrum another hundred. On the third night they came down to "
        "Porth Mawr, where it was warmer, and with the hundred who were left Marchell sailed to Ireland. "
        "Anlach welcomed her with dancing and joy and made her his wife, and he swore that if she bore him a son he would "
        "return with her to Britain, so that the boy should not lose the kingdom of his mother’s fathers.[[cite:tlg-wade-desitu]]",
        "She bore a son, and they named him Brychan. Anlach kept his word and brought mother and child home. Brychan was "
        "born, or raised, at Benni, near Brecon, and given to a foster-father named Drichan.[[cite:tlg-wade-desitu,g02-dwb-brychan]] "
        "When the boy was seven, the old man, by then blind, lay awake by the river Ysgir. A boar came out of the wood and "
        "stood on the bank; behind it in the river was a stag, and under the stag’s belly a fish. The three, the text says, "
        "foretold that Brychan would be rich in all good things. By the river stood a beech tree in which bees were making "
        "honey, and Drichan said: ‘Behold, I give thee this tree full of bees and honey, and also of silver and gold, and "
        "may the grace of God and his love abide with thee always, here and hereafter.’[[cite:tlg-wade-desitu]]",
        "As a young man Brychan was sent as a hostage to the king of Powys, a common pledge between kings. There he had a "
        "son, Cynog, and gave the child the torque from his own arm. Cynog became the chief saint of Brycheiniog, and his "
        "torque was kept as one of the most precious relics of the land.[[cite:tlg-wade-desitu,tlg-lloyd-brycheiniog]]",
        "-> person-cynog.html | Cynog, son of Brychan",
        "## Brychan Made King",
        "When Anlach died, the Cognacio says, the nobles of the kingdom met to decide who should follow him. ‘They, "
        "beholding so much diligence, grace and nobleness shining in [Brychan], raised him to be king.’ He reigned ‘with "
        "lustre’, ordering the kingdom with the greatest care.[[cite:tlg-wade-cognacio]] A manuscript at Jesus College, "
        "Oxford, quoted by Theophilus Jones, gives his reign as running from the year 400 to 450.[[cite:tlg-jones-brychan]] "
        "His father Anlach was buried before the door of the church of Llanspyddid, near Brecon.[[cite:tlg-wade-desitu,tlg-jones-brychan]]",
        "The storytellers of Brecknock had much to tell of their king. Lloyd recorded their account of his marvellous ride to "
        "meet the hosts of Deheubarth, with the fetter still hanging from his horse’s foot, and of the crushing defeat he "
        "gave the invaders, whose fallen made three great cairns on the field.[[cite:tlg-lloyd-brycheiniog]] To the men of "
        "Brycheiniog he was the founder and defender of their land. The arms of Marchell and Brychan, quartered together, "
        "became the arms of the county of Brecon.[[cite:tlg-jones-brychan]]",
        "No earthwork or ruin in Talgarth has been shown to be Brychan’s own hall. His court, like the courts of all the "
        "early kings of Wales, would have been built of timber, and the town has grown over it. What remains is the "
        "tradition of the place, written down in the Lives of the saints and kept in the name of the church.",
        "## The Children of Brychan",
        "Brychan is remembered above all as a father. The old lists give him eleven or twelve or thirteen sons and "
        "twenty-four daughters, and most of them, it is said, took up the religious life.[[cite:tlg-lloyd-brycheiniog,tlg-wade-cognacio]] "
        "Gerald wrote that ‘he had four-and-twenty daughters, all of whom, dedicated from their youth to religious "
        "observances, happily ended their lives in sanctity’, and that many churches in Wales were named after them.[[cite:tlg-gerald]]",
        "The Brecon lists read like a map of Wales. Gwladys was the mother of St Cadog. Meleri was the wife of Ceredig and "
        "grandmother of Dewi Sant. Tudglid was the mother of Brochwel Ysgithrog of Powys. Gwawr was the mother of the poet "
        "Llywarch Hen. Ceingair was the mother of St Cynidr of Glasbury, Tybïe is remembered in Ystrad Tywi, Clydai lies in "
        "Emlyn, and Gwen lies in Talgarth.[[cite:tlg-wade-desitu,tlg-wade-cognacio]] Through these daughters the blood of "
        "Brychan ran into the royal houses and the churches of half of Wales.",
        "One son mattered most to the kingdom. The Cognacio names Rhain Dremrudd, Rhain of the Red Eye, as the son ‘who "
        "reigned after his father’.[[cite:tlg-wade-cognacio]] Through Rhain the later kings of Brycheiniog traced their "
        "line, and Lloyd judged that Brychan ‘may perhaps be regarded as the real founder of the dynasty’.[[cite:tlg-lloyd-brycheiniog]]",
        "-> person-gwladys.html | Gwladys, daughter of Brychan",
        "-> person-dingad-ab-brychan.html | Dingad ab Brychan",
        "## Gwladys at the Door of the Court",
        "The one scene of Brychan’s court that has come down to us takes place at Talgarth. It is told in the Life of St "
        "Cadog. Gwynllyw, the king who gave his name to Gwynllwg, wished "
        "to marry Gwladys, the daughter of Brychan, for she was famed for her beauty. He sent messengers to ask for her, "
        "but Brychan refused and sent them home.[[cite:tlg-rees-cadoc]]",
        "Gwynllyw would not take no for an answer. He sent three hundred men, and they came, the Life says, ‘to the court "
        "of the aforesaid regulus, which is called Talgarth, and found the young lady before the door of her residence, "
        "sitting with her sisters, and passing the time in modest conversation’.[[cite:tlg-rees-cadoc]] It is a rare "
        "picture of a Welsh royal household of the early age: the king’s daughters sitting together in the sun before the "
        "door of their hall.",
        "Gwynllyw’s men took Gwladys away with them, and Brychan called out all his friends and neighbours and rode after "
        "them. His men fought hard, killed two hundred of the raiders, and chased them to the hill of Bochriw Carn on the "
        "border of Gwynllyw’s country. There, the Life says, sat King Arthur with his two companions, Cai and Bedwyr, "
        "playing at dice on the hilltop. Arthur asked whose land it was, and when Gwynllyw answered that it was his, Arthur "
        "and his men came down and drove Brychan’s war-band home to their own country.[[cite:tlg-rees-cadoc]]",
        "So Gwladys went to Gwynllyw’s hall, and in time she became the mother of St Cadog, the great teacher of "
        "Llancarfan. The Life ends the account with the names of the two kingdoms: ‘from Gwynlliw, Gwynllwg, and from Brychan, "
        "Brycheiniog are called’.[[cite:tlg-rees-cadoc]]",
        "-> person-gwynllyw.html | Gwynllyw, king of Gwynllwg",
        "-> person-cadog.html | Cadog, grandson of Brychan",
        "-> person-arthur.html | King Arthur",
        "## Gwen of Talgarth",
        "Of all Brychan’s children, Gwen belongs to Talgarth. Both of the Brecon texts list her simply as ‘Gwen daughter of "
        "Brachan in Talgarth’, and the Welsh genealogy of the saints, Bonedd y Saint, says the same: ‘Gwen, verch Vrychan yn "
        "Talgarth’.[[cite:tlg-wade-desitu,tlg-wade-cognacio,tlg-rees-bonedd]]",
        "Later writers knew more of her. Theophilus Jones followed the genealogists in making her the wife of Llŷr Merini "
        "and the mother of Caradog Freichfras, the hero who would later hold Brycheiniog, and he quoted Llywelyn Offeiriad "
        "that ‘she was buried in Talgarth’.[[cite:tlg-jones-brychan]] The parish church of Talgarth is dedicated to her, as "
        "St Gwendoline, and Cadw records it as the traditional burial place of Gwen, daughter of Brychan.[[cite:g02-cadw-talgarthchurch,tlg-lewis]] "
        "So the princess of the royal house still keeps the hill above the town where her father held his court.",
        "## The Kings After Brychan",
        "The kingdom Brychan founded lasted for five hundred years. The line of its kings has come down in a broken form, "
        "but a few of them stand out. In the seventh century a king named Awst seems to have ruled. Later Tewdwr ap Rhain "
        "and Elwystl ab Awst shared the kingdom between them.[[cite:tlg-lloyd-brycheiniog]] The land was divided into three "
        "cantrefs, and in one old account, when the sons of a king named Einon ap Gruffudd shared Brycheiniog between them, "
        "Einon took the cantref of Talgarth.[[cite:tlg-lloyd-brycheiniog]]",
        "In the days of Alfred the Great the king of Brycheiniog was Elise ap Tewdwr, ‘of the line of old Brychan’. Pressed "
        "by the rising power of the sons of Rhodri Mawr, he and the other kings of the south placed themselves under "
        "Alfred’s protection, as Asser, the scholar of St Davids, recorded in 893.[[cite:tlg-lloyd-elise]] Brycheiniog kept "
        "its own kings until well into the tenth century.[[cite:tlg-lloyd-brycheiniog]]",
        "Talgarth was not the kingdom’s only stronghold. Lloyd thought that Trecastell, near Llywel, and Ystrad Yw in the "
        "valley of the Rhiangoll were also old royal centres.[[cite:tlg-lloyd-brycheiniog]] But it was Talgarth, at the "
        "eastern gate of the kingdom, that stood first.",
        "## The Court on the Lake",
        "A few miles west of Talgarth lies Llangorse Lake, Llyn Syfaddan. Its "
        "church, Llangors, was an ancient monastery, and the Cognacio says that Brychan’s son Cynog was baptised by St "
        "Gastayn, ‘whose church is now situated by Mara’, the lake.[[cite:tlg-lloyd-brycheiniog,tlg-wade-cognacio]]",
        "In the lake the later kings of Brycheiniog built a royal home on an island of their own making, the crannog. In "
        "the early summer of 916 Æthelflæd, Lady of the Mercians, invaded Brycheiniog, stormed ‘a royal stronghold near "
        "Llyn Safaddon’ and carried off the queen and many of her household. The king was probably Tewdwr ab Elise.[[cite:tlg-lloyd-916]] "
        "The story of the crannog has its own page on this site.",
        "Two centuries later the lake had its own word to say about who were the true princes of the land. Gerald of Wales "
        "tells how Gruffudd ap Rhys, riding past with two Norman lords, knelt and prayed, and at his command the birds of "
        "the lake rose crying and beating the water with their wings, proclaiming him the rightful prince of Wales.[[cite:tlg-gerald]]",
        "-> place-llangorse-crannog.html | Llangorse crannog, the royal island in the lake",
        "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys, the prince the birds obeyed",
        "## The Normans Come",
        "Talgarth’s place at the eastern gate of Brycheiniog made it the first target when the Normans came. By 1088 Bernard "
        "of Neufmarché had begun his attack, coming in where the road lies open between the Black Mountains and the Wye "
        "towards the valley of the Llynfi. He had probably taken ‘Talgarth, the Welsh capital of the district’ by the "
        "time Rhys ap Tewdwr, king of Deheubarth, was killed in 1093.[[cite:tlg-lloyd-1088]]",
        "Bernard knew the worth of the old royal seat. He kept ‘Talgarth, the ancient capital of Brycheiniog’, in his own "
        "hands, and gave its church, with that of Llangors, to his new priory at Brecon.[[cite:tlg-lloyd-bernard,g02-cadw-talgarthchurch]] "
        "One of his knights built the castle of Bronllys on its mound above the Llynfi.[[cite:tlg-lloyd-bernard]] "
        "But the people of the valley stayed Cymry. Long afterwards the land was still divided into English Talgarth and "
        "Welsh Talgarth, the Welshry, where the old ways went on.[[cite:tlg-lewis]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, the last king of Deheubarth",
        "-> place-bronllys-castle.html | Bronllys Castle",
        "-> place-castell-dinas-talgarth.html | Castell Dinas above Talgarth",
        "## The Town of Talgarth",
        "In the Middle Ages Talgarth grew into a small town. It was the centre of a commote and then of a hundred of the "
        "same name. It was a borough by 1286 and was granted a market and fair in 1291 or 1292, and in 1309 it had "
        "seventy-three house plots.[[cite:f13b-cpat-talgarth]] Its plan of three streets and a market place outside the "
        "west gate of the churchyard can still be traced.[[cite:f13b-cpat-talgarth]]",
        "By the bridge over the Ennig stands the Tower House, a stone tower perhaps of the fourteenth century that guarded "
        "the crossing and later served as the borough prison. It may have been built by a rising Welsh family such as that "
        "of Rhys ap Hywel.[[cite:f13b-cpat-talgarth]] Samuel Lewis in 1834 described the bridge named after it, Pont y Tŵr, "
        "and the town’s seven fairs, ‘numerously attended by dealers from all parts of the country’, where great numbers of "
        "horses and cattle were sold.[[cite:tlg-lewis]]",
        "## The Church of St Gwendoline",
        "The church of Gwen stands in the higher part of the town. It was a mother church, probably of a clas, a community "
        "of clergy of the old Welsh kind.[[cite:f13b-cpat-talgarth]] The building that stands today is of the thirteenth and "
        "fourteenth centuries, with a fifteenth-century west tower and porch, a carved cross-slab of the late thirteenth "
        "century and fragments of the old rood screen. It was restored in 1873.[[cite:f13b-cpat-talgarth,g02-cadw-talgarthchurch]] "
        "Lewis admired its ‘handsome square embattled tower surmounted with turrets’ and the view from its churchyard of "
        "yews, out over the fields of Hereford and Radnor.[[cite:tlg-lewis]]",
        "The church has a second great story. In 1735 Howell Harris of Trefeca found his faith here, in the church of his own "
        "parish. He went on to lead the Methodist revival in Wales, and a large slate tablet in the church remembers him "
        "as the ‘first itinerant preacher of Redemption’.[[cite:g02-cadw-talgarthchurch]] At Trefeca, in the parish of Talgarth, he built "
        "the house where his community lived and worked, making some of the finest flannel in Wales.[[cite:tlg-lewis]] So "
        "the town of Brychan became the cradle of the revival that would fill the chapels of Wales.",
        "-> person-howell-harris.html | Howell Harris",
        "-> place-trefeca.html | Trefeca",
        "## Talgarth Today",
        "Talgarth lies about 9 miles north-east of Brecon, on the edge of Bannau Brycheiniog National Park.[[cite:tlg-lewis]] "
        "From the churchyard of St Gwendoline you can look up at the great wall of the Black Mountains, which Gerald named "
        "‘the mountains of Talgarth and Ewyas’, and down over the valley of the Llynfi that the kings of Brycheiniog "
        "guarded.[[cite:tlg-gerald]]",
        "No sign marks the site of Brychan’s hall, and no one can point to the stones of it. But the story of the place is "
        "all around. The kingdom he ruled still carries his name, the church on the hill still carries his daughter’s, and "
        "the valley below is the road that Bernard’s knights took, and that the kings of Brycheiniog held against all "
        "comers for five hundred years before them. Stand at the church door and you stand where, the old Life says, the "
        "daughters of Brychan sat talking in the sun before the door of their father’s house.",
        "## Read More",
        "-> royal-palaces.html | The royal palaces and courts of Wales",
        "-> place-brecon-cathedral.html | Brecon Cathedral",
        "-> place-tretower.html | Tretower",
        "-> person-brychan.html | Brychan Brycheiniog",
    ],
    cy=[
        "Wrth droed y Mynyddoedd Duon, lle mae afon fach Enig yn byrlymu drwy’r dref i gyfarfod â Llynfi, saif Talgarth. "
        "Heddiw tref farchnad dawel yw hi, a’i thai o gerrig llwyd o gwmpas eglwys ar y bryn. Cyn dyfod y Normaniaid hi "
        "oedd prif lys brenhinol Brycheiniog, y deyrnas a roddodd ei henw i’r sir, a’r lle, yn ôl yr hen lyfrau, y cadwai "
        "Brychan ei hun ei lys.[[cite:tlg-lloyd-brycheiniog,g02-cadw-talgarthchurch]] Yma yr eisteddai ei ferched wrth ddrws "
        "y tŷ brenhinol, yma y rheolai brenhinoedd ei linach ddyffryn Llynfi, ac yma y rhoddwyd un o’i ferched, Gwen, i "
        "orwedd.",
        "|| Y llys | Prif lys brenhinol Brycheiniog cyn y Normaniaid[[cite:tlg-lloyd-brycheiniog]]",
        "|| Brenin | Brychan, sylfaenydd Brycheiniog, a brenhinoedd ei linach[[cite:tlg-lloyd-brycheiniog,tlg-wade-cognacio]]",
        "|| Enw | Talgart yn 1121: pen y garth[[cite:f13b-cpat-talgarth]]",
        "|| Santes frenhinol | Gwen, merch Brychan, ‘yn Nhalgarth’[[cite:tlg-wade-desitu,tlg-rees-bonedd]]",
        "## Gwlad Brychan",
        "Teyrnas o ddyffrynnoedd cyfoethog a mynyddoedd o’u cwmpas oedd Brycheiniog. Lluniodd J. E. Lloyd hi mewn un frawddeg: "
        "rhwng crib hir Epynt, ‘clamp anferth Mynyddoedd Duon Talgarth’ a chopaon Bannau Brycheiniog gorwedd dyffrynnoedd "
        "ffrwythlon Wysg a Llynfi, ‘yma’n culhau’n fylchau coediog cul, acw’n ehangu’n weirgloddiau toreithiog’.[[cite:tlg-lloyd-brycheiniog]] "
        "Canmolodd Gerallt Gymro, a fu’n byw yma’n Archddiacon Aberhonddu yn y ddeuddegfed ganrif, ei hŷd, ei phorfeydd a’i "
        "choedydd, a’i hafonydd yn llawn eogiaid a brithyll.[[cite:tlg-gerald]]",
        "O’r amser cynharaf y mae traddodiad Cymru’n ei gofio, roedd Brycheiniog yn deyrnas ar ei phen ei hun. Ei sylfaenydd, "
        "ym mhob hanes, oedd Brychan, a chymerodd y wlad ei enw ef.[[cite:tlg-lloyd-brycheiniog]] Dywedodd Gerallt yn blaen: "
        "‘Gŵr nerthol a bonheddig o’r enw Brychan oedd gynt yn llywodraethu talaith Brycheiniog, ac ohono ef y cafodd ei "
        "henw.’[[cite:tlg-gerald]] Mae’r testun hynaf o Aberhonddu’n dweud yr un peth yn ei linell gyntaf: ‘Cafodd Brycheiniog "
        "ei henw gyntaf gan Frychan.’[[cite:tlg-wade-desitu]]",
        "Cyn dyfod y Normaniaid, ysgrifennodd Lloyd, Talgarth oedd prif breswylfa frenhinol y wlad, ‘lle dywedir i Frychan ei "
        "hun gadw llys brenin’. Safai lle gallai reoli dyffryn Llynfi, y ffordd y byddai byddin Seisnig debycaf o’i chymryd i "
        "mewn i’r deyrnas.[[cite:tlg-lloyd-brycheiniog]] Mae cofnod Cadw o’r eglwys yn dweud yr un peth: Talgarth oedd prif "
        "gartref brenhinol tŷ brenhinol Brycheiniog.[[cite:g02-cadw-talgarthchurch]]",
        "-> person-brychan.html | Brychan Brycheiniog",
        "-> kings-brycheiniog.html | Brenhinoedd Brycheiniog",
        "## Garth Madryn",
        "Cyn ei bod yn Frycheiniog, medd yr hen lyfrau, Garth Madryn oedd enw’r wlad. Mae’r De Situ Brecheniauc, ‘Am Sefyllfa "
        "Brycheiniog’, yn dechrau â Theuderic, Tewdrig, brenin y fro, a ‘ddaeth gynt i Garthmatrun’.[[cite:tlg-wade-desitu]] "
        "Etifeddodd Brychan, yn yr hanes a argraffodd Theophilus Jones, ‘diriogaeth Garthmadrin gan ei fam, a’i galw ar ei enw "
        "ei hun yn Frycheiniog’.[[cite:tlg-jones-garth]]",
        "Parhaodd yr hen enw am amser maith. Cafodd Theophilus Jones, hanesydd mawr y sir, ef yn dal mewn defnydd yn "
        "nheyrnasiad y Frenhines Mari, yn y rholiau a restrai’r rhenti a delid ‘gan denantiaid wrth ewyllys yng "
        "Ngarthmadryn’ yn arglwyddiaeth Aberhonddu. Darllenai ef fel garth, bryn serth neu glogwyn, a madrin, hen air am "
        "lwynog: bryn y llwynogod.[[cite:tlg-jones-garth]]",
        "Ble roedd Garth Madryn ei hun? Credai Lloyd mai Talgarth, efallai, yw Garth Matrun hanes Brychan.[[cite:tlg-lloyd-brycheiniog]] "
        "Ystyr yr enw Talgarth ei hun yw ‘pen y garth’, ac fe’i hysgrifennwyd gyntaf fel Talgart yn 1121.[[cite:f13b-cpat-talgarth]] "
        "Y garth yw’r grib hir o’r Mynyddoedd Duon sy’n codi uwchben y dref, a safai’r llys brenhinol wrth ei throed.",
        "## Geni Brychan",
        "Daw hanes geni Brychan atom mewn dau destun Lladin byr o Aberhonddu, y De Situ Brecheniauc a’r Cognacio Brychan. "
        "Ysgrifennwyd y cyntaf ddechrau’r drydedd ganrif ar ddeg gan gopïwr heb Gymraeg, yn copïo llyfr o leiaf mor hen â’r "
        "unfed ganrif ar ddeg. Copi diweddarach o destun arall o’r drydedd ganrif ar ddeg yw’r ail, ac mae’r ddau’n "
        "annibynnol ar ei gilydd.[[cite:tlg-wade-desitu]] Argraffodd A. W. Wade-Evans y ddau yn 1906, gyda chyfieithiadau "
        "Saesneg.",
        "Roedd gan y Brenin Tewdrig ferch, Marchell. Un gaeaf chwerw anfonodd hi dros y môr i Iwerddon, gyda thri chant o "
        "wŷr, i briodi Anlach, mab brenin y wlad honno. Ar y noson gyntaf, yn Llansemin, bu farw cant o’i gwŷr o’r oerfel, "
        "ac ar yr ail noson ym Methrwm gant arall. Ar y drydedd noson daethant i lawr i Borth Mawr, lle roedd "
        "yn gynhesach, a chyda’r cant a oedd ar ôl hwyliodd Marchell i Iwerddon. Croesawodd Anlach hi â dawns a llawenydd "
        "a’i gwneud yn wraig iddo, a thyngodd, pe rhoddai fab iddo, y dychwelai gyda hi i Brydain, rhag i’r bachgen golli "
        "teyrnas tadau ei fam.[[cite:tlg-wade-desitu]]",
        "Ganed mab iddi, a’i enwi’n Brychan. Cadwodd Anlach ei air a dod â’r fam a’r plentyn adref. Ganed neu magwyd Brychan "
        "ym Menni, ger Aberhonddu, a’i roi i dad maeth o’r enw Drichan.[[cite:tlg-wade-desitu,g02-dwb-brychan]] Pan oedd y "
        "bachgen yn saith oed, gorweddai’r hen ŵr, a oedd erbyn hynny’n ddall, yn effro wrth afon Ysgir. Daeth baedd o’r coed "
        "a sefyll ar y lan; y tu ôl iddo yn yr afon roedd carw, a than fol y carw bysgodyn. Rhagfynegai’r tri, medd y testun, "
        "y byddai Brychan yn gyfoethog o bob peth da. Wrth yr afon safai ffawydden lle roedd gwenyn yn gwneud mêl, a "
        "dywedodd Drichan: ‘Wele, rhoddaf i ti’r pren hwn yn llawn gwenyn a mêl, ac o arian ac aur hefyd, a bydded gras Duw "
        "a’i gariad gyda thi bob amser, yma ac yn y byd a ddaw.’[[cite:tlg-wade-desitu]]",
        "Yn ŵr ifanc anfonwyd Brychan yn wystl at frenin Powys, addewid cyffredin rhwng brenhinoedd. Yno cafodd fab, Cynog, a "
        "rhoi i’r plentyn y dorch oddi ar ei fraich ei hun. Daeth Cynog yn brif sant Brycheiniog, a chedwid ei dorch yn un o "
        "greiriau mwyaf gwerthfawr y wlad.[[cite:tlg-wade-desitu,tlg-lloyd-brycheiniog]]",
        "-> person-cynog.html | Cynog, mab Brychan",
        "## Gwneud Brychan yn Frenin",
        "Pan fu farw Anlach, medd y Cognacio, cyfarfu pendefigion y deyrnas i benderfynu pwy a’i dilynai. A hwythau’n gweld "
        "‘cymaint o ddiwydrwydd, gras a bonedd yn disgleirio ynddo’, codasant Frychan yn frenin. Teyrnasodd ‘yn ddisglair’, "
        "gan drefnu’r deyrnas â’r gofal mwyaf.[[cite:tlg-wade-cognacio]] Mae llawysgrif yng Ngholeg yr Iesu, Rhydychen, a "
        "ddyfynnir gan Theophilus Jones, yn rhoi ei deyrnasiad o’r flwyddyn 400 hyd 450.[[cite:tlg-jones-brychan]] Claddwyd "
        "ei dad Anlach o flaen drws eglwys Llansbyddyd, ger Aberhonddu.[[cite:tlg-wade-desitu,tlg-jones-brychan]]",
        "Roedd gan gyfarwyddiaid Brycheiniog lawer i’w ddweud am eu brenin. Cofnododd Lloyd eu stori am ei daith ryfeddol i "
        "gyfarfod â lluoedd Deheubarth, a’r llyffethair yn dal i hongian o droed ei geffyl, ac am y trechu llwyr a roddodd ar "
        "y goresgynwyr, y gwnaed tair carnedd fawr o’u meirw ar y maes.[[cite:tlg-lloyd-brycheiniog]] I wŷr Brycheiniog ef "
        "oedd sylfaenydd ac amddiffynnydd eu gwlad. Daeth arfau Marchell a Brychan, wedi’u chwarteru ynghyd, yn arfau sir "
        "Frycheiniog.[[cite:tlg-jones-brychan]]",
        "Ni ddangoswyd bod yr un clawdd na murddun yn Nhalgarth yn neuadd Brychan ei hun. Byddai ei lys, fel llysoedd holl "
        "frenhinoedd cynnar Cymru, wedi’i godi o bren, ac mae’r dref wedi tyfu drosto. Yr hyn sy’n aros yw traddodiad y lle, "
        "a ysgrifennwyd ym Mucheddau’r saint ac a gadwyd yn enw’r eglwys.",
        "## Plant Brychan",
        "Cofir Brychan yn fwy na dim fel tad. Rhydd yr hen restrau iddo un mab ar ddeg, neu ddeuddeg neu dri ar ddeg, a "
        "phedair merch ar hugain, a’r rhan fwyaf, meddir, wedi dilyn y bywyd crefyddol.[[cite:tlg-lloyd-brycheiniog,tlg-wade-cognacio]] "
        "Ysgrifennodd Gerallt fod ganddo ‘bedair merch ar hugain, a phob un, wedi’i chysegru o’i hieuenctid i ddefosiwn, a "
        "orffennodd ei bywyd mewn sancteiddrwydd’, a bod llawer o eglwysi yng Nghymru wedi’u henwi ar eu hôl.[[cite:tlg-gerald]]",
        "Mae rhestrau Aberhonddu fel map o Gymru. Gwladys oedd mam Sant Cadog. Meleri oedd gwraig Ceredig a nain Dewi Sant. "
        "Tudglid oedd mam Brochwel Ysgithrog o Bowys. Gwawr oedd mam y bardd Llywarch Hen. Ceingair oedd mam Sant Cynidr o’r "
        "Clas-ar-Wy, cofir Tybïe yn Ystrad Tywi, gorwedd Clydai yn Emlyn, a Gwen yn Nhalgarth.[[cite:tlg-wade-desitu,tlg-wade-cognacio]] "
        "Drwy’r merched hyn llifodd gwaed Brychan i dai brenhinol ac eglwysi hanner Cymru.",
        "Roedd un mab yn bwysicach na’r lleill i’r deyrnas. Mae’r Cognacio’n enwi Rhain Dremrudd fel y mab ‘a deyrnasodd ar "
        "ôl ei dad’.[[cite:tlg-wade-cognacio]] Drwy Rain yr olrheiniai brenhinoedd diweddarach Brycheiniog eu llinach, a "
        "barnodd Lloyd y gellir ystyried Brychan, efallai, ‘yn wir sylfaenydd y llinach’.[[cite:tlg-lloyd-brycheiniog]]",
        "-> person-gwladys.html | Gwladys, merch Brychan",
        "-> person-dingad-ab-brychan.html | Dingad ab Brychan",
        "## Gwladys wrth Ddrws y Llys",
        "Mae’r unig olygfa o lys Brychan a ddaeth i lawr atom yn digwydd yn Nhalgarth. Fe’i hadroddir ym Muchedd Sant Cadog. "
        "Dymunai Gwynllyw, y brenin a roddodd ei enw i Wynllŵg, briodi Gwladys, merch "
        "Brychan, gan fod sôn am ei harddwch. Anfonodd negeswyr i ofyn amdani, ond gwrthododd Brychan a’u hanfon adref.[[cite:tlg-rees-cadoc]]",
        "Ni fynnai Gwynllyw dderbyn hynny. Anfonodd dri chant o wŷr, a daethant, medd y Fuchedd, ‘i lys y brenin hwnnw, a "
        "elwir Talgarth, a chael y ferch o flaen drws ei thŷ, yn eistedd gyda’i chwiorydd, yn treulio’r amser mewn sgwrs "
        "weddus’.[[cite:tlg-rees-cadoc]] Dyma ddarlun prin o aelwyd frenhinol Gymreig yn yr oes gynnar: merched y brenin yn "
        "eistedd gyda’i gilydd yn yr haul o flaen drws eu neuadd.",
        "Aeth gwŷr Gwynllyw â Gwladys gyda hwy, a galwodd Brychan ei holl gyfeillion a’i gymdogion a marchogaeth ar eu hôl. "
        "Ymladdodd ei wŷr yn galed, lladd dau gant o’r cyrchwyr, a’u hymlid hyd fryn Bochriw Carn ar ffin gwlad Gwynllyw. "
        "Yno, medd y Fuchedd, eisteddai’r Brenin Arthur gyda’i ddau gydymaith, Cai a Bedwyr, yn chwarae dis ar ben y bryn. "
        "Gofynnodd Arthur tir pwy ydoedd, a phan atebodd Gwynllyw mai ei dir ef ydoedd, daeth Arthur a’i wŷr i lawr a gyrru "
        "gosgordd Brychan adref i’w gwlad eu hunain.[[cite:tlg-rees-cadoc]]",
        "Felly aeth Gwladys i neuadd Gwynllyw, ac ymhen amser daeth yn fam i Sant Cadog, athro mawr Llancarfan. Mae’r Fuchedd "
        "yn cloi’r stori ag enwau’r ddwy deyrnas: ‘o Wynllyw y gelwir Gwynllŵg, ac o Frychan Brycheiniog’.[[cite:tlg-rees-cadoc]]",
        "-> person-gwynllyw.html | Gwynllyw, brenin Gwynllŵg",
        "-> person-cadog.html | Cadog, ŵyr Brychan",
        "-> person-arthur.html | Y Brenin Arthur",
        "## Gwen o Dalgarth",
        "O holl blant Brychan, i Dalgarth y perthyn Gwen. Mae dau destun Aberhonddu’n ei rhestru’n syml fel ‘Gwen ferch "
        "Brychan yn Nhalgarth’, ac mae achau Cymraeg y saint, Bonedd y Saint, yn dweud yr un peth: ‘Gwen, verch Vrychan yn "
        "Talgarth’.[[cite:tlg-wade-desitu,tlg-wade-cognacio,tlg-rees-bonedd]]",
        "Gwyddai awduron diweddarach fwy amdani. Dilynodd Theophilus Jones yr achyddion yn ei gwneud yn wraig i Lŷr Merini ac "
        "yn fam i Garadog Freichfras, yr arwr a fyddai’n dal Brycheiniog yn ddiweddarach, a dyfynnodd Lywelyn Offeiriad iddi "
        "‘gael ei chladdu yn Nhalgarth’.[[cite:tlg-jones-brychan]] Cysegrwyd eglwys blwyf Talgarth iddi, fel y Santes Gwen "
        "(St Gwendoline), ac mae Cadw’n ei chofnodi’n fan claddu traddodiadol Gwen, merch Brychan.[[cite:g02-cadw-talgarthchurch,tlg-lewis]] "
        "Felly mae tywysoges y tŷ brenhinol yn dal i warchod y bryn uwchben y dref lle cadwai ei thad ei lys.",
        "## Y Brenhinoedd ar ôl Brychan",
        "Parhaodd y deyrnas a sefydlodd Brychan am bum can mlynedd. Daeth llinach ei brenhinoedd i lawr ar ffurf doredig, ond "
        "mae ambell un yn sefyll allan. Yn y seithfed ganrif ymddengys mai brenin o’r enw Awst a deyrnasai. Yn ddiweddarach "
        "rhannodd Tewdwr ap Rhain ac Elwystl ab Awst y deyrnas rhyngddynt.[[cite:tlg-lloyd-brycheiniog]] Rhannwyd y wlad yn "
        "dri chantref, ac mewn un hen hanes, pan rannodd meibion brenin o’r enw Einon ap Gruffudd Frycheiniog rhyngddynt, "
        "cymerodd Einon gantref Talgarth.[[cite:tlg-lloyd-brycheiniog]]",
        "Yn nyddiau Alfred Fawr brenin Brycheiniog oedd Elise ap Tewdwr, ‘o linach yr hen Frychan’. Dan bwysau grym cynyddol "
        "meibion Rhodri Mawr, rhoddodd ef a brenhinoedd eraill y De eu hunain dan nawdd Alfred, fel y cofnododd Asser, "
        "ysgolhaig Tyddewi, yn 893.[[cite:tlg-lloyd-elise]] Cadwodd Brycheiniog ei brenhinoedd ei hun hyd ymhell i’r ddegfed "
        "ganrif.[[cite:tlg-lloyd-brycheiniog]]",
        "Nid Talgarth oedd unig gadarnle’r deyrnas. Credai Lloyd fod Trecastell, ger Llywel, ac Ystrad Yw yn nyffryn "
        "Rhiangoll hefyd yn hen ganolfannau brenhinol.[[cite:tlg-lloyd-brycheiniog]] Ond Talgarth, wrth borth dwyreiniol y "
        "deyrnas, a safai gyntaf.",
        "## Y Llys ar y Llyn",
        "Ychydig filltiroedd i’r gorllewin o Dalgarth mae Llyn Syfaddan. Roedd ei eglwys, "
        "Llan-gors, yn hen fynachlog, a dywed y Cognacio i Gynog fab Brychan gael ei fedyddio gan Sant Gastayn, ‘y mae ei "
        "eglwys yn awr wrth Mara’, y llyn.[[cite:tlg-lloyd-brycheiniog,tlg-wade-cognacio]]",
        "Yn y llyn cododd brenhinoedd diweddarach Brycheiniog gartref brenhinol ar ynys o’u gwneuthuriad eu hunain, y "
        "crannog. Ddechrau haf 916 ymosododd Æthelflæd, Arglwyddes y Mersiaid, ar Frycheiniog, cipiodd ‘gadarnle brenhinol "
        "ger Llyn Syfaddan’ a chario ymaith y frenhines a llawer o’i theulu. Tewdwr ab Elise oedd y brenin, mae’n debyg.[[cite:tlg-lloyd-916]] "
        "Mae gan hanes y crannog ei dudalen ei hun ar y wefan hon.",
        "Ddwy ganrif yn ddiweddarach roedd gan y llyn ei air ei hun i’w ddweud am bwy oedd gwir dywysogion y wlad. Adrodda "
        "Gerallt Gymro sut y penliniodd Gruffudd ap Rhys, wrth farchogaeth heibio gyda dau arglwydd Normanaidd, a gweddïo, ac "
        "ar ei orchymyn cododd adar y llyn dan grio a churo’r dŵr â’u hadenydd, gan ei gyhoeddi’n wir dywysog Cymru.[[cite:tlg-gerald]]",
        "-> place-llangorse-crannog.html | Crannog Llan-gors, yr ynys frenhinol yn y llyn",
        "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys, y tywysog a ufuddhaodd yr adar iddo",
        "## Dyfod y Normaniaid",
        "Oherwydd ei lle wrth borth dwyreiniol Brycheiniog, Talgarth oedd y targed cyntaf pan ddaeth y Normaniaid. Erbyn 1088 "
        "roedd Bernard de Neufmarché wedi dechrau ei ymosodiad, gan ddod i mewn lle mae’r ffordd yn agored rhwng y Mynyddoedd "
        "Duon a Gwy tua dyffryn Llynfi. Roedd wedi cipio ‘Talgarth, prifddinas Gymreig yr ardal’, mae’n debyg, erbyn i Rys ap "
        "Tewdwr, brenin Deheubarth, gael ei ladd yn 1093.[[cite:tlg-lloyd-1088]]",
        "Gwyddai Bernard werth yr hen lys brenhinol. Cadwodd ‘Dalgarth, hen brifddinas Brycheiniog’, yn ei law ei hun, a "
        "rhoddodd ei heglwys, gydag eglwys Llan-gors, i’w briordy newydd yn Aberhonddu.[[cite:tlg-lloyd-bernard,g02-cadw-talgarthchurch]] "
        "Cododd un o’i farchogion gastell Bronllys ar ei domen uwchben Llynfi.[[cite:tlg-lloyd-bernard]] "
        "Ond arhosodd pobl y dyffryn yn Gymry. Ymhell wedyn roedd y wlad yn dal wedi’i rhannu’n Dalgarth Saesneg a Thalgarth "
        "Gymreig, y Gymraeg, lle parhaodd yr hen ffyrdd.[[cite:tlg-lewis]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, brenin olaf Deheubarth",
        "-> place-bronllys-castle.html | Castell Bronllys",
        "-> place-castell-dinas-talgarth.html | Castell Dinas uwchben Talgarth",
        "## Tref Talgarth",
        "Yn yr Oesoedd Canol tyfodd Talgarth yn dref fach. Roedd yn ganolfan cwmwd ac yna cantref o’r un enw. Roedd yn "
        "fwrdeistref erbyn 1286 a chafodd farchnad a ffair yn 1291 neu 1292, ac yn 1309 roedd ganddi saith deg a thri o "
        "leiniau tai.[[cite:f13b-cpat-talgarth]] Gellir olrhain o hyd ei chynllun o dair stryd a marchnadfa y tu allan i borth "
        "gorllewinol y fynwent.[[cite:f13b-cpat-talgarth]]",
        "Wrth y bont dros Enig saif y Tŵr, tŵr carreg o’r bedwaredd ganrif ar ddeg efallai a warchodai’r groesfan ac a fu’n "
        "garchar y fwrdeistref wedyn. Efallai iddo gael ei godi gan deulu Cymreig a oedd yn codi yn y byd, fel teulu Rhys ap "
        "Hywel.[[cite:f13b-cpat-talgarth]] Disgrifiodd Samuel Lewis yn 1834 y bont a enwyd ar ei ôl, Pont y Tŵr, a saith "
        "ffair y dref, a gâi eu mynychu gan werthwyr o bob rhan o’r wlad, lle gwerthid niferoedd mawr o geffylau a "
        "gwartheg.[[cite:tlg-lewis]]",
        "## Eglwys y Santes Gwen",
        "Saif eglwys Gwen yn rhan uchaf y dref. Mam-eglwys oedd hi, eglwys clas yn ôl pob tebyg, cymuned o glerigwyr o’r hen "
        "fath Cymreig.[[cite:f13b-cpat-talgarth]] O’r drydedd a’r bedwaredd ganrif ar ddeg y mae’r adeilad sy’n sefyll heddiw, gyda thŵr "
        "gorllewinol a chyntedd o’r bymthegfed ganrif, slab croes gerfiedig o ddiwedd y drydedd ganrif ar ddeg a darnau o’r "
        "hen groglen. Fe’i hadferwyd yn 1873.[[cite:f13b-cpat-talgarth,g02-cadw-talgarthchurch]] Edmygai Lewis ei ‘thŵr "
        "sgwâr bylchog hardd â thyredau ar ei ben’ a’r olygfa o’i mynwent ywennod, allan dros feysydd Henffordd a "
        "Maesyfed.[[cite:tlg-lewis]]",
        "Mae gan yr eglwys ail stori fawr. Yn 1735 cafodd Hywel Harris o Drefeca dröedigaeth yma, yn eglwys ei blwyf ei hun. "
        "Aeth ymlaen i arwain y diwygiad Methodistaidd yng Nghymru, ac mae llechen fawr yn yr eglwys yn ei gofio fel "
        "‘pregethwr teithiol cyntaf y Prynedigaeth’.[[cite:g02-cadw-talgarthchurch]] Yn Nhrefeca, ym mhlwyf Talgarth, cododd y tŷ lle bu ei gymuned yn byw ac yn "
        "gweithio, gan wneud peth o’r gwlanen orau yng Nghymru.[[cite:tlg-lewis]] Felly daeth tref Brychan yn grud y diwygiad "
        "a fyddai’n llenwi capeli Cymru.",
        "-> person-howell-harris.html | Hywel Harris",
        "-> place-trefeca.html | Trefeca",
        "## Talgarth Heddiw",
        "Mae Talgarth tua 9 milltir i’r gogledd-ddwyrain o Aberhonddu, ar ymyl Parc Cenedlaethol Bannau Brycheiniog.[[cite:tlg-lewis]] "
        "O fynwent y Santes Gwen gallwch edrych i fyny at fur mawr y Mynyddoedd Duon, a alwodd Gerallt yn ‘fynyddoedd Talgarth "
        "ac Euas’, ac i lawr dros ddyffryn Llynfi a warchodai brenhinoedd Brycheiniog.[[cite:tlg-gerald]]",
        "Nid oes arwydd yn nodi safle neuadd Brychan, ac ni all neb ddangos ei cherrig. Ond mae hanes y lle o’n cwmpas "
        "ymhobman. Mae’r deyrnas a reolai’n dal i ddwyn ei enw, mae’r eglwys ar y bryn yn dal i ddwyn enw ei ferch, ac mae’r "
        "dyffryn islaw yn ffordd a gymerodd marchogion Bernard, ac a ddaliodd brenhinoedd Brycheiniog yn erbyn pawb am bum "
        "can mlynedd o’u blaen. Safwch wrth ddrws yr eglwys ac rydych yn sefyll lle, medd yr hen Fuchedd, yr eisteddai "
        "merched Brychan yn sgwrsio yn yr haul o flaen drws tŷ eu tad.",
        "## Rhagor i’w Ddarllen",
        "-> royal-palaces.html | Palasau a llysoedd brenhinol Cymru",
        "-> place-brecon-cathedral.html | Eglwys Gadeiriol Aberhonddu",
        "-> place-tretower.html | Tretŵr",
        "-> person-brychan.html | Brychan Brycheiniog",
    ],
)
