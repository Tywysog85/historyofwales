"""Ten-minute top-up, batch d2611e (26 November 2026): sources only. The new text for Roman Wales (the age page) is in
src/ages_gsd.py (ROMAN_EN / ROMAN_CY), which age pages read instead of five.py."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_TAC = ("Tacitus, trans. A. J. Church and W. J. Brodribb (Perseus Digital Library)",
        "Tacitus, cyf. A. J. Church a W. J. Brodribb (Llyfrgell Ddigidol Perseus)")
_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")

_c("td2611e-tac-ann32", ("Tacitus, Annals", "Tacitus, Annales"), "Annals, Book 12, chapter 32", _TAC,
   ("The Silures were the most stubborn of the tribes: neither severity nor clemency changed them, and they could be held "
    "only by legions encamped in their territory.",
    "Y Silwriaid oedd y mwyaf ystyfnig o’r llwythau: ni newidiodd llymder na thrugaredd hwy, a dim ond llengoedd yn "
    "gwersylla yn eu tiriogaeth a allai eu dal."),
   "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.02.0078:book=12:chapter=32")

_c("td2611e-tac-ann39", ("Tacitus, Annals", "Tacitus, Annales"), "Annals, Book 12, chapter 39", _TAC,
   ("Fighting turned to raids in forests and marshes; the Silures, angered by a reported saying of Ostorius that their name "
    "should be blotted out, cut off two auxiliary cohorts plundering carelessly and drew other tribes into revolt with gifts "
    "of spoil and captives; Ostorius, worn out with care, died, and the enemy rejoiced that a campaign had overcome a general "
    "who had lost no battle.",
    "Trodd yr ymladd yn gyrchoedd mewn coedwigoedd a chorsydd; torrodd y Silwriaid, wedi’u cythruddo gan ddywediad honedig "
    "Ostorius y dylid dileu eu henw, ddwy fintai gynorthwyol a ysbeiliai’n ddiofal i ffwrdd a denu llwythau eraill i "
    "wrthryfel â rhoddion o ysbail a charcharorion; bu farw Ostorius wedi’i dreulio gan ofid, a llawenhaodd y gelyn."),
   "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.02.0078:book=12:chapter=39")

_c("td2611e-tac-agr18", ("Tacitus, Agricola", "Tacitus, Agricola"), "Agricola, chapter 18", _TAC,
   ("Agricola reached Britain in midsummer; the Ordovices had almost destroyed a squadron of cavalry quartered in their "
    "territory; he marched against them and cut down almost the whole tribe, then, without a fleet, sent picked auxiliaries "
    "who knew the fords to swim across to Mona, and the islanders sued for peace.",
    "Cyrhaeddodd Agricola Brydain ganol haf; bu bron i’r Ordofigiaid ddinistrio mintai o farchogion yn eu tiriogaeth; "
    "gorymdeithiodd yn eu herbyn a lladd bron yr holl lwyth, ac yna, heb lynges, anfonodd filwyr cynorthwyol dethol a "
    "adwaenai’r rhydau i nofio i Fôn, a gofynnodd yr ynyswyr am heddwch."),
   "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.02.0081:chapter=18")

_c("td2611e-mw-caerleon", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Caerleon: City of the Legion",
   ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru"),
   ("Founded AD 74 or 75 for the Second Augustan Legion, the only permanent Roman legionary base in Wales; 490 by 418 m, "
    "20.5 ha; barracks for more than 5,000 soldiers, rebuilt in stone from the 2nd century; defences rebuilt in stone about "
    "AD 100; amphitheatre and parade ground to the south-west; baths now cared for by Cadw; the legion helped build "
    "Hadrian’s Wall and left for good about AD 300 (Carausius and Allectus); a ruin when Gerald of Wales came in 1188.",
    "Sefydlwyd yn 74 neu 75 OC i’r Ail Leng Awgwstaidd, yr unig ganolfan barhaol i leng Rufeinig yng Nghymru; 490 wrth "
    "418 m, 20.5 ha; barics i fwy na 5,000 o filwyr, wedi’u hailgodi mewn carreg o’r 2il ganrif; amddiffynfeydd carreg tua "
    "100 OC; amffitheatr a maes parêd i’r de-orllewin; baddonau dan ofal Cadw; helpodd y lleng i godi Mur Hadrian a "
    "gadawodd am byth tua 300 OC; adfail pan ddaeth Gerallt Gymro yn 1188."),
   "https://museum.wales/blog/1326/Caerleon---City-of-the-Legion/")

_c("td2611e-cadw-caerwent", ("Cadw", "Cadw"), "Caerwent Roman Town", _CADW,
   ("Venta Silurum, established about AD 75–80 as the town of the Silures; public baths on a well-ordered Roman grid; "
    "walls still standing up to 17 ft (5 m) high; excavated houses, market-place and Romano-British temple.",
    "Venta Silurum, a sefydlwyd tua 75–80 OC yn dref y Silwriaid; baddonau cyhoeddus ar grid Rhufeinig trefnus; muriau’n "
    "sefyll hyd at 5 m o uchder; tai, marchnadfa a theml Rufeinig-Brydeinig wedi’u cloddio."),
   "https://cadw.gov.wales/visit/places-to-visit/caerwent-roman-town")

_c("td2611e-rib311", ("RIB 311", "RIB 311"), "RIB 311: Honorific inscription for Tiberius Claudius Paulinus",
   ("Roman Inscriptions of Britain online", "Arysgrifau Rhufeinig Prydain ar-lein"),
   ("Bath-stone pedestal found at Caerwent in 1903, reused in a Roman platform on the village green, now in St Stephen and "
    "St Tathan’s Church; honours Ti. Claudius Paulinus, legate of the Second Legion Augusta, proconsul of Narbonensis and "
    "legate of Lugdunensis; set up ‘ex decreto ordinis respublica civitatis Silurum’, by decree of the council of the "
    "civitas of the Silures; shortly before AD 220.",
    "Pedestal o garreg Caerfaddon a gafwyd yng Nghaer-went yn 1903, yn awr yn eglwys Sant Steffan a Sant Tathan; mae’n "
    "anrhydeddu Ti. Claudius Paulinus, pennaeth yr Ail Leng; wedi’i godi trwy ddyfarniad cyngor civitas y Silwriaid; "
    "ychydig cyn 220 OC."),
   "https://romaninscriptionsofbritain.org/inscriptions/311")

_c("td2611e-cadw-dinlligwy", ("Cadw", "Cadw"), "Din Lligwy Hut Group", _CADW,
   ("A Romano-British village of more than a quarter of a football pitch: two round huts and several rectangular buildings, "
    "perhaps barns and workshops, inside a stone wall; coins, pottery and glass date it to the 3rd and 4th centuries, though "
    "it may have been used since the Iron Age; a farming community, the walls probably for livestock rather than defence.",
    "Pentref Rhufeinig-Brydeinig dros fwy na chwarter cae pêl-droed: dau gwt crwn a sawl adeilad petryal, ysguboriau a "
    "gweithdai efallai, o fewn mur carreg; dyddir ef i’r 3edd a’r 4edd ganrif, er y gallai fod mewn defnydd ers Oes yr "
    "Haearn; cymuned ffermio, a’r muriau i ddal da byw yn hytrach nag i amddiffyn."),
   "https://cadw.gov.wales/visit/places-to-visit/din-lligwy-hut-group")

_c("td2611e-cadw-segontium", ("Cadw", "Cadw"), "Segontium Roman Fort", _CADW,
   ("Founded by Agricola in AD 77 after suppressing the Ordovices; built for a 1,000-strong regiment of auxiliary infantry; "
    "linked by road to Chester and Caerleon; controlled the way to Anglesey and later helped defend the coast against Irish "
    "raiders; coins show the Romans stayed until about AD 394, longer than at any other fort in Wales; remembered as Caer "
    "Aber Seint in the Dream of Macsen Wledig in the Mabinogion.",
    "Sefydlwyd gan Agricola yn 77 OC; i gatrawd o 1,000 o wŷr traed cynorthwyol; ffyrdd i Gaer a Chaerllion; rheolai’r "
    "ffordd i Fôn ac amddiffynnai’r arfordir rhag ysbeilwyr o Iwerddon; arhosodd y Rhufeiniaid hyd tua 394 OC, yn hwy nag "
    "mewn unrhyw gaer arall yng Nghymru; Caer Aber Seint ym Mreuddwyd Macsen Wledig."),
   "https://cadw.gov.wales/visit/places-to-visit/segontium-roman-fort")
