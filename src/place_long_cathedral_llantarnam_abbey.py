"""Abaty Llantarnam, Llantarnam Abbey (the abbey of Caerleon): the ten-minute page, one of the abbeys (Ifan, 27 and 28
November 2026: "add all the cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id
is "llantarnam-abbey" (a new place, its line in src/places2.py). Cwmbran has its own page (town-cwmbran.html), and the
abbey's grange and shrine at Penrhys a long read (story-penrhys.html, src/lr_penrhys.py).

New sources, prefix ltm- (read 16 Dec 2026): the Monastic Wales site record for Llantarnam (site 29) and its event
records 127 (foundation), 129 (fire before 1398), 131 (the Glyndŵr rising) and 740 (the abbot killed, 1405); Cadw's
listed-building report for Llantarnam Abbey (85246). Keys already in the repo are reused: g09-monwales-llantarnam,
v14c7-mw-llantarnam, v14c7-mw-dissolution, v14c7-dwb-david-lewis, f21a-lloyd2-llantarnam, f21a-lloyd2-iorwerth,
f22b-lloyd2-caerleon, f28a-lloyd-uskcastle, bt-pwll-usk, pr-latimer, pr-dwb-gwilym, pr-cyfrinach, pr-rct,
g15-bbc-cwmbran2009, d3a-herbert-dwb, bk-cambria-triumphans-reader, bk-cambria-triumphans-morgans, f7b-lewis-llantarnam.
Middle way: founded 22 July 1179 (Monastic Wales); closed 27 August 1536. Not used (not found in a source the cloud
could read): granges at Mynydd Islwyn, Aberdare and Miskin, a first site called Pant-glas, and sheep numbers."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")

CITES["ltm-mw-site"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Llantarnam (Abbey), also known as Caerleon", _MW_BY[0], _MW_BY[1],
    "Cistercian, daughter of Strata Florida, dedicated to the Virgin Mary, in the medieval diocese of Llandaff; founded "
    "on 22 July 1179 by Hywel ab Iorwerth, lord of Caerleon (died about 1215); other names Llanterna, Caerleon, Dewma, "
    "Vallium; about 1273 the Cistercian General Chapter ordered that the name ‘Lanterna’ be used in official documents; "
    "from about 1179 it held Pendar grange in east Glamorgan, formerly a dependency of Margam, and later the grange of "
    "Penrhys, which seems to have had a hostelry and a chapel; the Taxatio of 1291 names its granges of Kynemot and "
    "Crip; 1504, David Matthew left £10 to glaze the west window of the church; 1532, Morgan Jones left ten marks for a "
    "vestment for the Lady Chapel and £10 towards arches of the church; books from the abbey include St Gregory’s "
    "Homilies and a late copy of a set of Chester annals.",
    "Sistersaidd, merch i Ystrad Fflur, wedi’i gysegru i’r Forwyn Fair, yn esgobaeth ganoloesol Llandaf; sefydlwyd ar 22 "
    "Gorffennaf 1179 gan Hywel ab Iorwerth, arglwydd Caerllion (bu farw tua 1215); enwau eraill Llanterna, Caerllion, "
    "Dewma, Vallium; tua 1273 gorchmynnodd Cabidwl Cyffredinol y Sistersiaid ddefnyddio’r enw ‘Lanterna’ mewn dogfennau "
    "swyddogol; o tua 1179 daliai faenor Pendar yn nwyrain Morgannwg, a fu gynt yn eiddo i Fargam, ac wedyn faenor "
    "Penrhys, a oedd, mae’n ymddangos, â llety a chapel; mae Taxatio 1291 yn enwi ei maenorau Kynemot a Crip; 1504, "
    "gadawodd David Matthew £10 i wydro ffenestr orllewinol yr eglwys; 1532, gadawodd Morgan Jones ddeg marc am wisg i "
    "Gapel Mair a £10 at fwâu’r eglwys; ymhlith llyfrau’r abaty mae Homilïau Sant Gregori a chopi diweddar o gyfres o "
    "gronicl Caer.",
    url="https://www.monasticwales.org/site/29")

CITES["ltm-mw-found"] = src(
    "Monastic Wales", "Monastic Wales", "Llantarnam, 1179: Foundation (event record)", _MW_BY[0], _MW_BY[1],
    "Founded on 22 July 1179; the community first settled at a temporary site whose place is not now known, perhaps at "
    "the abbey’s grange of Cefn-mynach; the house was mostly called Caerleon until 1239, and Llantarnam from about 1266 "
    "(D. M. Smith, Heads of Religious Houses III, 2008, p. 306; Brut y Tywysogyon; D. M. Robinson, The Cistercians in "
    "Wales, 2006, pp. 248–249).",
    "Sefydlwyd ar 22 Gorffennaf 1179; ymsefydlodd y gymuned gyntaf mewn safle dros dro nad yw ei le’n hysbys bellach, "
    "efallai ym maenor Cefn-mynach yr abaty; Caerllion oedd enw’r tŷ gan amlaf hyd 1239, a Llantarnam o tua 1266 (D. M. "
    "Smith, Heads of Religious Houses III, 2008, t. 306; Brut y Tywysogyon; D. M. Robinson, The Cistercians in Wales, "
    "2006, tt. 248–249).",
    url="https://monasticwales.org/event/127")

CITES["ltm-mw-fire"] = src(
    "Monastic Wales", "Monastic Wales", "Llantarnam, before 1398: fire (event record)", _MW_BY[0], _MW_BY[1],
    "Books, buildings and church ornaments were badly damaged by an accidental fire; a papal indulgence was granted to "
    "all who gave alms to restore the house; according to Adam of Usk, Abbot John ap Gruffudd was responsible for the "
    "restoration (Adam of Usk, Chronicle, ed. Given-Wilson, 1997, pp. 94–95; D. M. Robinson, The Cistercians in Wales, "
    "2006, p. 249).",
    "Difrodwyd llyfrau, adeiladau ac addurniadau eglwys yn ddrwg gan dân damweiniol; rhoddwyd maddeueb y pab i bawb a "
    "roddai elusen i adfer y tŷ; yn ôl Adda o Frynbuga, yr Abad John ap Gruffudd a fu’n gyfrifol am yr adfer (Adda o "
    "Frynbuga, Cronicl, gol. Given-Wilson, 1997, tt. 94–95; D. M. Robinson, The Cistercians in Wales, 2006, t. 249).",
    url="https://monasticwales.org/event/129")

CITES["ltm-mw-glyndwr"] = src(
    "Monastic Wales", "Monastic Wales", "Llantarnam, c. 1400: the Glyndŵr rising (event record)", _MW_BY[0], _MW_BY[1],
    "The Llantarnam community supported Owain Glyndŵr’s rising; in 1405 Abbot John ap Hywel joined the Welsh when they "
    "attacked Usk Castle, heard the confessions of Owain’s men before the battle, and was killed in the fighting (Adam "
    "of Usk; D. H. Williams, The Welsh Cistercians, 2001, p. 53); a second record dates his death to early May 1405, at "
    "the battle of Pwll Melyn (event 740).",
    "Cefnogodd cymuned Llantarnam wrthryfel Owain Glyndŵr; yn 1405 ymunodd yr Abad John ap Hywel â’r Cymry pan "
    "ymosodasant ar Gastell Brynbuga, gwrandawodd ar gyffes gwŷr Owain cyn y frwydr, a’i ladd yn yr ymladd (Adda o "
    "Frynbuga; D. H. Williams, The Welsh Cistercians, 2001, t. 53); mae ail gofnod yn dyddio’i farw i ddechrau Mai 1405, "
    "ym mrwydr Pwll Melyn (digwyddiad 740).",
    url="https://monasticwales.org/event/131")

CITES["ltm-adam-latin"] = src(
    "Adam of Usk", "Adda o Frynbuga", "Chronicon Adae de Usk, A.D. 1377–1421, Latin text, pp. 45 and 103",
    "ed. E. Maunde Thompson, Henry Frowde, 1904", "gol. E. Maunde Thompson, Henry Frowde, 1904",
    "P. 45: John ap Gruffudd, abbot ‘de Lanternane’, who restored his monastery after it was burned by accident, died and was succeeded by ‘Johannes ap Hoel, ejusdem monasterii prior’; p. 103: in the attack on Usk castle many of Gruffudd’s men fell, ‘et presertim abbas de Lanterna’, and above all the abbot of Llantarnam.",
    "T. 45: bu farw John ap Gruffudd, abad ‘de Lanternane’, a adferodd ei fynachlog wedi iddi gael ei llosgi trwy ddamwain, a’i olynu gan ‘Johannes ap Hoel, ejusdem monasterii prior’; t. 103: yn yr ymosodiad ar gastell Brynbuga syrthiodd llawer o wŷr Gruffudd, ‘et presertim abbas de Lanterna’, ac yn bennaf abad Llantarnam.",
    url="https://archive.org/details/chroniconadaedeu00adamuoft", lang="la")

CITES["ltm-ssj-2023"] = src(
    "Sisters of St Joseph of Annecy", "Chwiorydd Sant Joseff o Annecy",
    "Trustees’ report and accounts for the year to 31 December 2023 (charity 232835)",
    "The English Province of the Congregation of the Sisters of St Joseph of Annecy Charitable Trust",
    "Ymddiriedolaeth Elusennol Talaith Lloegr Cynulleidfa Chwiorydd Sant Joseff o Annecy",
    "Llantarnam Abbey was sold on 22 October 2021; the sisters needing care moved to a new home in June 2023; ‘After 77 "
    "years of residing at Llantarnam Abbey … In October 2023 we finally moved out of the Abbey.’",
    "Gwerthwyd Abaty Llantarnam ar 22 Hydref 2021; symudodd y chwiorydd yr oedd angen gofal arnynt i gartref newydd ym "
    "mis Mehefin 2023; ar ôl 77 mlynedd yn Llantarnam, symudodd y chwiorydd allan o’r abaty o’r diwedd ym mis Hydref 2023.",
    url="https://opencharities.uk/ew/232835/files/2023-12-31-accounts.md")

CITES["ltm-cadw-house"] = src(
    "Cadw, listed building 85246", "Cadw, adeilad rhestredig 85246", "Llantarnam Abbey, Llantarnam (Grade II*)",
    "Cadw, the Welsh Government’s historic environment service: full report for listed buildings",
    "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru: adroddiad llawn adeiladau rhestredig",
    "The Cistercian abbey was founded in 1179 by Hywel ab Iorwerth of Caerleon and dissolved in 1536; its exact site is "
    "presumed to lie under the house; William Morgan of Pentre-bach bought the abbey lands in 1554 and died in 1582; his "
    "son Edward Morgan (1548–1633), a Catholic fined many times for his faith, may have built the house, on which a date "
    "of 1588 was seen in 1799; Sir Edward Morgan, first baronet, a Royalist, died in 1653, and his son Sir Edward, second "
    "baronet (died 1682), sheltered St David Lewis; Reginald John Blewitt (1790–1878) rebuilt the mansion in Bath stone "
    "in 1834–6 to the design of T. H. Wyatt (1807–1880); the Sisters of St Joseph bought the house in 1946 as their "
    "British headquarters, and built a chapel in 1957; listed Grade II* as an early and very elaborate Tudor-revival "
    "country house.",
    "Sefydlwyd yr abaty Sistersaidd yn 1179 gan Hywel ab Iorwerth o Gaerllion a’i ddiddymu yn 1536; tybir bod ei union "
    "safle dan y tŷ; prynodd William Morgan o Bentre-bach diroedd yr abaty yn 1554 a bu farw yn 1582; efallai mai ei fab "
    "Edward Morgan (1548–1633), Catholig a ddirwywyd droeon am ei ffydd, a gododd y tŷ, y gwelwyd y dyddiad 1588 arno yn "
    "1799; bu farw Syr Edward Morgan, y barwnig cyntaf, Brenhinwr, yn 1653, a rhoddodd ei fab Syr Edward, yr ail farwnig "
    "(bu farw 1682), loches i Sant David Lewis; ailgododd Reginald John Blewitt (1790–1878) y plasty o garreg Caerfaddon "
    "yn 1834–6 i gynllun T. H. Wyatt (1807–1880); prynodd Chwiorydd Sant Joseff y tŷ yn 1946 yn bencadlys Prydeinig "
    "iddynt, a chodi capel yn 1957; rhestredig Gradd II* fel plasty adfywiad Tuduraidd cynnar a chywrain iawn.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=85246")


LONG["llantarnam-abbey"] = dict(
    en=[
        "Abaty Llantarnam, Llantarnam Abbey, was the Welsh abbey of Gwent. It was founded in 1179 by a Welsh lord of "
        "Caerleon, Hywel ab Iorwerth, with white monks from Strata Florida, and for its first years it was known simply "
        "as the abbey of Caerleon. Its monks farmed the hills of Gwent and Glamorgan, kept the shrine of Our Lady at "
        "Penrhys, and stood by Owain Glyndŵr, and their abbot gave his life beside Owain’s men at Usk. Today the house of "
        "Llantarnam stands on the site, near Cwmbran, home to the Sisters of St Joseph from 1946 to "
        "2023.[[cite:g09-monwales-llantarnam,ltm-mw-site,ltm-mw-glyndwr,ltm-ssj-2023]]",
        "|| Founded | 22 July 1179[[cite:g09-monwales-llantarnam,ltm-mw-found]]",
        "|| Founder | Hywel ab Iorwerth, lord of Caerleon[[cite:g09-monwales-llantarnam,ltm-cadw-house]]",
        "|| Mother house | Strata Florida[[cite:g09-monwales-llantarnam,f21a-lloyd2-llantarnam]]",
        "|| Dedicated | To St Mary[[cite:ltm-mw-site,v14c7-mw-llantarnam]]",
        "|| Diocese | Llandaff[[cite:ltm-mw-site]]",
        "|| Closed | 27 August 1536[[cite:g09-monwales-llantarnam]]",
        "## The City of the Legions",
        "The abbey took its first name from Caerleon, one of the most famous places in Wales. When Gerald of Wales came "
        "there in 1188 he explained the name: caer in the British tongue means a city or camp, and the Roman legions "
        "used to winter there. He saw immense palaces that had once had gilded roofs, a great tower, hot baths, the "
        "remains of temples and theatres, and fine walls still partly standing.[[cite:f21a-gerald-caerleon]]",
        "Caerleon was holy ground as well. Gerald records that the martyrs Julius and Aaron were buried there, each with "
        "his own church, that the Roman ambassadors were received there at the court of the great king Arthur, and that "
        "there the archbishop Dubricius gave up his honours to David of Menevia.[[cite:f21a-gerald-caerleon]] The white "
        "monks came to a land with a long Christian memory.",
        "## The Welsh Lords of Caerleon",
        "In the twelfth century the old Roman town of Caerleon on the Usk was held by a Welsh family. In the rising after "
        "the death of Henry I, Morgan ab Owain seized the castle of Usk and made himself lord of Caerleon.[[cite:f28a-lloyd-uskcastle,f22b-lloyd2-caerleon]] "
        "When Morgan was killed in 1158, together with his chief bard, Gwrgant ap Rhys, his brother Iorwerth ab Owain "
        "followed him as lord of Gwynllwg and Caerleon.[[cite:f22b-lloyd2-caerleon]]",
        "In 1171 Henry II took Caerleon from Iorwerth. Iorwerth fought back without rest. With his sons Owain and Hywel he "
        "raided the town, and on 21 July 1173 he won back the keep of Caerleon; on 16 August a great raid on Gwent Is Coed "
        "brought his son Hywel to the walls of Chepstow.[[cite:f22b-lloyd2-caerleon,f21a-lloyd2-iorwerth]] In 1174 Hywel "
        "ab Iorwerth held the castle of Usk.[[cite:f28a-lloyd-uskcastle]] These were hard years for the family, but they "
        "kept their place among the lords of Gwent, and Hywel lived on as lord of Caerleon until about 1215.[[cite:ltm-mw-site]]",
        "The Welsh of Gwent paid dearly in those years. In 1175 Seisyll ap Dyfnwal of Upper Gwent, whose son Morgan had "
        "ridden with Iorwerth and Hywel against Caerleon, was lured to Abergavenny with his son Geoffrey and other leading "
        "Welshmen of Gwent, to hear a royal ordinance, and they were slain without warning. William de Braose’s men then "
        "carried off Seisyll’s wife and killed his seven-year-old son Cadwaladr. Lloyd wrote that border war seldom saw "
        "‘perfidy and barbarity of this deep dye’.[[cite:f22b-lloyd2-caerleon]] Four years later Hywel gave land for an "
        "abbey.",
        "## Hywel ab Iorwerth and the White Monks",
        "Hywel chose to give part of his land to God. On 22 July 1179 he founded a Cistercian abbey near Caerleon, and the "
        "monks came from Strata Florida, the abbey of the Lord Rhys in Ceredigion.[[cite:g09-monwales-llantarnam,ltm-mw-found]] "
        "J. E. Lloyd calls it Strata Florida’s first colony, and a further witness to how popular the Cistercians were "
        "among the Cymry (the Welsh).[[cite:f21a-lloyd2-llantarnam]]",
        "The monks settled at Nant Teyrnon, a couple of miles from Caerleon. Lloyd links the name with Teyrnon "
        "Twrf Liant, lord of Gwent Is Coed in the Mabinogion, the ruler who found and raised the infant Pryderi.[[cite:f21a-lloyd2-llantarnam]] "
        "Monastic Wales records that the first community lived for a time at a temporary site, which it links with the "
        "abbey’s later grange of Cefn-mynach.[[cite:ltm-mw-found]]",
        "## A House with Many Names",
        "For its first sixty years the abbey was usually called Caerleon, after the lordship of its founder, and from about "
        "1266 Llantarnam. Its other names in the records include Dewma and Vallium. About 1273 the Cistercian General "
        "Chapter ordered that the name Lanterna should be used in official documents.[[cite:ltm-mw-found,ltm-mw-site]] "
        "The abbey was dedicated, like every Cistercian house, to the Virgin Mary, and it lay in the diocese of Llandaff.[[cite:ltm-mw-site,v14c7-mw-llantarnam]]",
        "Lloyd also linked the full chronicles of the house of Caerleon, which tell the story of Morgan, Iorwerth "
        "and Hywel in unusual detail, with the monks of this abbey.[[cite:f22b-lloyd2-caerleon]] So "
        "the white monks repaid their founders by keeping their memory.",
        "## Granges in the Hills",
        "The Cistercians lived by farming, and Llantarnam farmed far beyond its walls through granges, outlying farms "
        "worked by lay brothers and servants. From about 1179 the abbey held Pendar grange in east Glamorgan, which had "
        "once belonged to Margam, and later it gained the grange of Penrhys, high on the ridge between the two Rhondda "
        "valleys.[[cite:ltm-mw-site,g09-monwales-llantarnam]] The Taxatio of 1291 names two more of its granges, Kynemot "
        "and Crip.[[cite:ltm-mw-site]]",
        "Closer to home, the remains of the chapel of Llanderfel grange still look down on Cwmbran, and a medieval "
        "pilgrims’ road, now part of the Cistercian Way, ran from the abbey over the hills to Risca.[[cite:g15-bbc-cwmbran2009]] "
        "In 2009 the people of Cwmbran set out with archaeologists, helped by a grant of £48,000 from the Heritage "
        "Lottery Fund, to search the forgotten sites of Thornhill and Greenmeadow and to mark the old pilgrim road of the "
        "monks.[[cite:g15-bbc-cwmbran2009]] "
        "About 1291 the abbey’s net income was £44 15s a year; by about 1535 it had grown to £71 3s 2d.[[cite:v14c7-mw-llantarnam,f7b-lewis-llantarnam]]",
        "## Our Lady of Penrhys",
        "The most famous of the abbey’s granges was Penrhys. There the monks kept a chapel, a hostelry for travellers and a "
        "famous image of the Virgin, with the holy well of Ffynnon Fair below it.[[cite:g09-monwales-llantarnam,pr-cadw]] "
        "Pilgrims came from all over Wales, and the poets of Glamorgan sang to Mair of Penrhys. Gwilym Tew, of the great "
        "bardic family of Tir Iarll, wrote an awdl to her.[[cite:pr-dwb-gwilym,pr-cyfrinach]]",
        "The people of the valleys told how the image had appeared in an oak tree, and that eight oxen could not have "
        "drawn it from its place. Pilgrims left gold, jewels and tapers at the shrine, and the water of Ffynnon Fair was "
        "used for cures and for baptisms. The monks kept a ‘taverne house’ for the travellers, and the abbey took the "
        "pilgrims’ offerings.[[cite:pr-rct,pr-bpt,pr-cadw]] From Llantarnam the old road ran west over Twmbarlwm, above "
        "Risca, and the people of Risca still climb Twmbarlwm on Good Friday along part of the Cistercian pilgrims’ "
        "route.[[cite:tbl-cts-walk]]",
        "The shrine outlived the abbey by two years. On 13 June 1538 Hugh Latimer, bishop of Worcester, wrote to Thomas "
        "Cromwell hoping to see the image of Our Lady of Worcester burned with her ‘sisters’ of Walsingham, Ipswich, "
        "Doncaster and ‘Penryesse’.[[cite:pr-latimer]] That year the image of Penrhys was taken to London and burned.[[cite:pr-rct]] "
        "The well still flows, and the pilgrims have come back to the hill.[[cite:pr-cadw,pr-rct]]",
        "In 1912 a carved beam 30 feet long was found in the barn at Penrhys. On 2 July 1953 Archbishop McGrath blessed a "
        "new statue of Our Lady, in Portland stone, on the site of the monks’ chapel, and between 20,000 and 25,000 people "
        "came to the first pilgrimage. Today the Penrhys Pilgrimage Way follows public paths for 21 miles from Llandaff "
        "Cathedral to the hilltop.[[cite:pr-rct,pr-bpt]]",
        "## Fire, War and Patrons",
        "Llantarnam lay in the March, and its patrons changed with the lords of Glamorgan and Gwent. About 1300 its patron "
        "was Hugh Despenser the Younger. In 1316 came the rising of Llywelyn Bren, and the next year the abbot wrote to "
        "the king that his house had been left poor in its wake.[[cite:v14c7-mw-llantarnam]]",
        "Llywelyn Bren was a lord of Senghennydd and Miskin, a great-grandson of Ifor Bach, and a man of culture and "
        "letters. When he lost his office under the king’s keeper of Glamorgan and was given no fair hearing, he raised "
        "the hillsmen of Glamorgan early in 1316. When the marcher lords joined against him he gave himself up, asking "
        "that he alone should suffer and not his men, and Hugh Despenser the Younger, the abbey’s own patron, "
        "took him to Cardiff Castle and put him to death there.[[cite:g19-dwb-bren,g31-ogs-bren,v14c7-mw-llantarnam]] "
        "Llantarnam lay close to the hills where he had raised his men, and Monastic Wales lists him among the people "
        "of the abbey’s story.[[cite:v14c7-mw-llantarnam]]",
        "Some time before 1398 an accidental fire badly damaged the abbey’s books, buildings and church ornaments. The "
        "pope granted an indulgence to all who gave alms to restore the house, and Adam of Usk records that Abbot John ap "
        "Gruffudd saw to the work.[[cite:ltm-mw-fire,g09-monwales-llantarnam]] Books from Llantarnam survive to this day, "
        "among them St Gregory’s Homilies and a late copy of a set of Chester annals.[[cite:ltm-mw-site]]",
        "## The Abbot Who Fell at Usk",
        "When Owain Glyndŵr rose for Wales, the monks of Llantarnam stood with him.[[cite:g09-monwales-llantarnam,ltm-mw-glyndwr]] "
        "In the spring of 1405 Owain’s eldest son, Gruffudd, led an attack on the castle of Usk, which was held for the "
        "king by Lord Grey of Codnor and Sir John Greyndour.[[cite:bt-pwll-usk]]",
        "The abbot of Llantarnam, John ap Hywel, went with them. Before the fighting he heard the confessions of Owain’s "
        "men, and in the battle he was killed.[[cite:ltm-mw-glyndwr,ltm-adam-latin]] He fell in May 1405, at "
        "the battle of Pwll Melyn, the fight on the high ground above Usk.[[cite:ltm-mw-glyndwr,bt-wylie2-usk]] "
        "Adam of Usk tells how the Welsh were driven back through the river and the Monkswood, where Gruffudd was taken.[[cite:bt-pwll-usk]]",
        "The men of Gwent fought with great courage and with real skill with the pike and the bow. Owain’s younger "
        "brother Tudur fell on the field, so like Owain that for a while the English believed they had killed the prince "
        "himself, and Gruffudd was taken prisoner and later died in the Tower of London.[[cite:bt-wylie2-usk,bt-pwll-usk]]",
        "An abbot who shrived his countrymen and then stood with them on the field is rare in any history. The white monks "
        "of Gwent gave the rising their prayers, and in the end they gave it their abbot.[[cite:ltm-mw-glyndwr,g09-monwales-llantarnam]]",
        "## The Last Years of the Monks",
        "The abbey went on after the war, and its neighbours remembered it in their wills. In 1504 David Matthew left £10 "
        "to glaze the west window of the abbey church, and in 1532 Morgan Jones left ten marks for a vestment for the Lady "
        "Chapel and £10 towards new arches.[[cite:ltm-mw-site,g09-monwales-llantarnam]] The church was still being cared "
        "for and made beautiful only four years before the end.",
        "Llantarnam was closed by the king on 27 August 1536, in the first wave of suppressions. There were four monks "
        "and seventeen servants in the house at the end.[[cite:g09-monwales-llantarnam,v14c7-mw-dissolution]]",
        "## The Morgans of Llantarnam",
        "After the closing the site was leased to John Parker.[[cite:v14c7-mw-dissolution]] William Herbert, earl of "
        "Pembroke, bought lands of the old abbey and leased many of them to William Morgan.[[cite:d3a-herbert-dwb]] In "
        "1554 William Morgan of Pentre-bach bought the abbey lands, and he built a house over part of the old cloister. "
        "He died in 1582.[[cite:ltm-cadw-house,v14c7-mw-dissolution]]",
        "His son Edward Morgan (1548–1633) held to the old faith and was fined many times for it, and in his day the "
        "house bore the date 1588 on its porch. Sir Edward Morgan, the first baronet, a Royalist, died in "
        "1653.[[cite:ltm-cadw-house]] In 1661 Percy Enderbie, who had married into the Cymry, wrote his history of the "
        "Britons, Cambria Triumphans, at Llantarnam, using the library of Sir Edward Morgan, and set out the Morgans’ "
        "descent from Cydifor Fawr, lord of Cilsant, ‘one of the Peers of Wales, of the Royal bloud of the Brittains’. He "
        "noted too that the Morgans still quartered the arms of Merfyn and Cadell, sons of Rhodri Mawr, from whom they "
        "were ‘rightly descended’.[[cite:bk-cambria-triumphans-reader,bk-cambria-triumphans-morgans]]",
        "The second baronet, another Sir Edward (died 1682), sheltered the Jesuit David Lewis of Abergavenny, a kinsman of "
        "the family, who lived for many years with the Morgans of Llantarnam.[[cite:ltm-cadw-house,v14c7-dwb-david-lewis]] "
        "He preached in English and in Cymraeg, and the people called him ‘tad y tlodion’, the father of the poor. He was "
        "arrested on his way to mass on 17 November 1678, tried at Usk on 28 March 1679 and put to death there on 27 August "
        "1679. The Roman Church beatified him on 15 December 1929.[[cite:v14c7-dwb-david-lewis]]",
        "## Llantarnam Abbey Today",
        "The house that stands today was rebuilt in Bath stone in 1834–6 for Reginald John Blewitt, to the design of the "
        "architect T. H. Wyatt, in a rich Tudor style. Cadw lists it at Grade II*.[[cite:ltm-cadw-house]] The abbey "
        "church lay beneath it, and excavations between 1977 and 1982 found "
        "the east end of its presbytery.[[cite:ltm-cadw-house,v14c7-mw-dissolution]] To the north stands a great barn of "
        "eleven bays from the early thirteenth century, from the monks’ own "
        "day.[[cite:g09-monwales-llantarnam,v14c7-mw-dissolution]]",
        "In 1946 the Sisters of St Joseph of Annecy bought the house as their British headquarters, and in 1957 they built "
        "a chapel there. They moved out in October 2023, and the house is private.[[cite:ltm-cadw-house,ltm-ssj-2023]] "
        "Nearby stands St Michael’s, the parish church of Llanfihangel Llantarnam.[[cite:f7b-lewis-llantarnam]]",
        "Llantarnam was a Welsh gift from first to last. A Welsh lord of Caerleon gave the land, monks of Strata Florida "
        "came to pray on it, and their granges reached across the hills to the shrine of Our Lady at Penrhys. When Owain "
        "Glyndŵr rose, their abbot went out with his men and fell beside them at Usk. The abbey church has gone, but the "
        "great barn of the monks still stands, the well at Penrhys still flows, and the house of Llantarnam still stands on the "
        "ground that Hywel ab Iorwerth gave in 1179.",
        "-> place-caerleon.html | Caerleon, the founder’s lordship",
        "-> town-caerleon.html | The town of Caerleon",
        "-> town-cwmbran.html | Cwmbran and Llantarnam",
        "-> story-penrhys.html | Penrhys, the abbey’s grange and shrine",
        "-> battle-pwll-melyn.html | Pwll Melyn, 1405, where the abbot fell",
        "-> place-usk-castle.html | Usk Castle",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> person-llywelyn-bren.html | Llywelyn Bren",
        "-> place-strataflorida.html | Strata Florida, the mother abbey",
        "-> place-margam.html | Margam Abbey, first owner of Pendar grange",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Abaty Llantarnam oedd abaty Cymreig Gwent. Fe’i sefydlwyd yn 1179 gan arglwydd Cymreig Caerllion, Hywel ab "
        "Iorwerth, gyda mynaich gwyn o Ystrad Fflur, ac yn ei flynyddoedd cyntaf fe’i gelwid yn syml yn abaty Caerllion. "
        "Ffermiai ei fynaich fryniau Gwent a Morgannwg, cadwent gysegrfa Mair ym Mhenrhys, a safent gydag Owain Glyndŵr, a "
        "rhoddodd eu habad ei fywyd wrth ochr gwŷr Owain ym Mrynbuga. Heddiw saif plasty Llantarnam ar y safle, ger "
        "Cwmbrân, cartref Chwiorydd Sant Joseff o 1946 hyd 2023.[[cite:g09-monwales-llantarnam,ltm-mw-site,ltm-mw-glyndwr,ltm-ssj-2023]]",
        "|| Sefydlu | 22 Gorffennaf 1179[[cite:g09-monwales-llantarnam,ltm-mw-found]]",
        "|| Sylfaenydd | Hywel ab Iorwerth, arglwydd Caerllion[[cite:g09-monwales-llantarnam,ltm-cadw-house]]",
        "|| Mam-dŷ | Ystrad Fflur[[cite:g09-monwales-llantarnam,f21a-lloyd2-llantarnam]]",
        "|| Cysegriad | I’r Santes Fair[[cite:ltm-mw-site,v14c7-mw-llantarnam]]",
        "|| Esgobaeth | Llandaf[[cite:ltm-mw-site]]",
        "|| Cau | 27 Awst 1536[[cite:g09-monwales-llantarnam]]",
        "## Dinas y Llengoedd",
        "Cymerodd yr abaty ei enw cyntaf oddi wrth Gaerllion, un o leoedd enwocaf Cymru. Pan ddaeth Gerallt Gymro yno yn "
        "1188 esboniodd yr enw: ystyr caer yn yr iaith Frythoneg yw dinas neu wersyll, a byddai’r llengoedd Rhufeinig yn "
        "gaeafu yno. Gwelodd balasau anferth a fu unwaith â thoeau euraid, tŵr mawr, baddonau poeth, olion temlau a "
        "theatrau, a muriau cain a oedd yn rhannol yn dal i sefyll.[[cite:f21a-gerald-caerleon]]",
        "Roedd Caerllion yn dir sanctaidd hefyd. Cofnoda Gerallt i’r merthyron Julius ac Aaron gael eu claddu yno, pob un "
        "â’i eglwys ei hun, i genhadon Rhufain gael eu derbyn yno yn llys y brenin mawr Arthur, ac mai yno yr ildiodd yr "
        "archesgob Dyfrig ei anrhydedd i Ddewi Mynyw.[[cite:f21a-gerald-caerleon]] Daeth y mynaich gwyn i wlad â chof "
        "Cristnogol hir.",
        "## Arglwyddi Cymreig Caerllion",
        "Yn y ddeuddegfed ganrif daliai teulu Cymreig hen dref Rufeinig Caerllion ar Wysg. Yn y gwrthryfel wedi marw Harri "
        "I, cipiodd Morgan ab Owain gastell Brynbuga a’i wneud ei hun yn arglwydd Caerllion.[[cite:f28a-lloyd-uskcastle,f22b-lloyd2-caerleon]] "
        "Pan laddwyd Morgan yn 1158, gyda’i brif fardd, Gwrgant ap Rhys, dilynodd ei frawd Iorwerth ab Owain ef yn arglwydd "
        "Gwynllŵg a Chaerllion.[[cite:f22b-lloyd2-caerleon]]",
        "Yn 1171 cymerodd Harri II Gaerllion oddi ar Iorwerth. Ymladdodd Iorwerth yn ôl yn ddi-baid. Gyda’i feibion Owain a "
        "Hywel ymosododd ar y dref, ac ar 21 Gorffennaf 1173 adfeddiannodd orthwr Caerllion; ar 16 Awst dygodd cyrch mawr "
        "ar Went Is Coed ei fab Hywel at furiau Cas-gwent.[[cite:f22b-lloyd2-caerleon,f21a-lloyd2-iorwerth]] Yn 1174 daliai "
        "Hywel ab Iorwerth gastell Brynbuga.[[cite:f28a-lloyd-uskcastle]] Blynyddoedd caled oedd y rhain i’r teulu, ond "
        "cadwasant eu lle ymhlith arglwyddi Gwent, a bu Hywel fyw yn arglwydd Caerllion hyd tua 1215.[[cite:ltm-mw-site]]",
        "Talodd Cymry Gwent yn ddrud yn y blynyddoedd hynny. Yn 1175 denwyd Seisyll ap Dyfnwal o Went Uwch Coed, y bu ei "
        "fab Morgan yn marchogaeth gydag Iorwerth a Hywel yn erbyn Caerllion, i’r Fenni gyda’i fab Geoffrey a gwŷr "
        "blaenllaw eraill Gwent, i glywed ordinhad brenhinol, a’u lladd heb rybudd. Yna cipiodd gwŷr William de Braose "
        "wraig Seisyll a lladd ei fab saith mlwydd oed, Cadwaladr. Ysgrifennodd Lloyd mai anaml y gwelodd rhyfel y gororau "
        "frad a barbareiddiwch mor ddu.[[cite:f22b-lloyd2-caerleon]] Bedair blynedd yn ddiweddarach rhoddodd Hywel dir i "
        "abaty.",
        "## Hywel ab Iorwerth a’r Mynaich Gwyn",
        "Dewisodd Hywel roi rhan o’i dir i Dduw. Ar 22 Gorffennaf 1179 sefydlodd abaty Sistersaidd ger Caerllion, a daeth y "
        "mynaich o Ystrad Fflur, abaty’r Arglwydd Rhys yng Ngheredigion.[[cite:g09-monwales-llantarnam,ltm-mw-found]] Geilw "
        "J. E. Lloyd ef yn drefedigaeth gyntaf Ystrad Fflur, ac yn dystiolaeth bellach i boblogrwydd y Sistersiaid ymysg y "
        "Cymry.[[cite:f21a-lloyd2-llantarnam]]",
        "Ymsefydlodd y mynaich yn Nant Teyrnon, ryw ddwy filltir o Gaerllion. Cysyllta Lloyd yr enw â Teyrnon Twrf "
        "Liant, arglwydd Gwent Is Coed yn y Mabinogion, y llywodraethwr a gafodd hyd i Bryderi’n faban a’i fagu.[[cite:f21a-lloyd2-llantarnam]] "
        "Mae Monastic Wales yn cofnodi i’r gymuned gyntaf fyw am gyfnod mewn safle dros dro, a gysyllta â maenor Cefn-mynach "
        "yr abaty yn ddiweddarach.[[cite:ltm-mw-found]]",
        "## Tŷ â Llawer Enw",
        "Am ei drigain mlynedd cyntaf gelwid yr abaty fel arfer yn Gaerllion, ar ôl arglwyddiaeth ei sylfaenydd, ac o tua "
        "1266 yn Llantarnam. Ymhlith ei enwau eraill yn y cofnodion mae Dewma a Vallium. Tua 1273 gorchmynnodd Cabidwl "
        "Cyffredinol y Sistersiaid ddefnyddio’r enw Lanterna mewn dogfennau swyddogol.[[cite:ltm-mw-found,ltm-mw-site]] "
        "Cysegrwyd yr abaty, fel pob tŷ Sistersaidd, i’r Forwyn Fair, ac roedd yn esgobaeth Llandaf.[[cite:ltm-mw-site,v14c7-mw-llantarnam]]",
        "Cysylltai Lloyd hefyd â mynaich yr abaty hwn groniclau llawn tŷ Caerllion, sy’n adrodd hanes Morgan, "
        "Iorwerth a Hywel mewn manylder anarferol.[[cite:f22b-lloyd2-caerleon]] Felly talodd y mynaich gwyn i’w "
        "sylfaenwyr drwy gadw’u coffadwriaeth.",
        "## Maenorau yn y Bryniau",
        "Byw drwy ffermio a wnâi’r Sistersiaid, a ffermiai Llantarnam ymhell y tu hwnt i’w furiau drwy faenorau, ffermydd "
        "pell a weithid gan frodyr lleyg a gweision. O tua 1179 daliai’r abaty faenor Pendar yn nwyrain Morgannwg, a fu gynt "
        "yn eiddo i Fargam, ac yn ddiweddarach cafodd faenor Penrhys, yn uchel ar y grib rhwng dau gwm y Rhondda.[[cite:ltm-mw-site,g09-monwales-llantarnam]] "
        "Mae Taxatio 1291 yn enwi dwy faenor arall, Kynemot a Crip.[[cite:ltm-mw-site]]",
        "Yn nes at adref, mae olion capel maenor Llanderfel yn dal i edrych i lawr ar Gwmbrân, ac roedd llwybr pererinion "
        "canoloesol, rhan o Ffordd y Sistersiaid heddiw, yn rhedeg o’r abaty dros y bryniau i Risga.[[cite:g15-bbc-cwmbran2009]] "
        "Yn 2009 aeth pobl Cwmbrân ati gydag archaeolegwyr, gyda grant o £48,000 gan Gronfa Dreftadaeth y Loteri, i chwilio "
        "safleoedd anghofiedig Thornhill a Greenmeadow ac i nodi hen ffordd bererinion y mynaich.[[cite:g15-bbc-cwmbran2009]] "
        "Tua 1291 roedd incwm clir yr abaty yn £44 15s y flwyddyn; erbyn tua 1535 roedd wedi codi i £71 3s 2c.[[cite:v14c7-mw-llantarnam,f7b-lewis-llantarnam]]",
        "## Mair o Benrhys",
        "Enwocaf o faenorau’r abaty oedd Penrhys. Yno cadwai’r mynaich gapel, llety i deithwyr a delw enwog o’r Forwyn, a "
        "ffynnon sanctaidd Ffynnon Fair islaw.[[cite:g09-monwales-llantarnam,pr-cadw]] Deuai pererinion o bob rhan o Gymru, "
        "a chanai beirdd Morgannwg i Fair o Benrhys. Canodd Gwilym Tew, o deulu barddol mawr Tir Iarll, awdl iddi.[[cite:pr-dwb-gwilym,pr-cyfrinach]]",
        "Adroddai pobl y cymoedd i’r ddelw ymddangos mewn derwen, ac na allai wyth ych fod wedi’i thynnu o’i lle. Gadawai "
        "pererinion aur, tlysau a chanhwyllau yn y gysegrfa, a defnyddid dŵr Ffynnon Fair i wella cleifion ac i fedyddio. "
        "Cadwai’r mynaich ‘dafarn’ i’r teithwyr, a chymerai’r abaty offrymau’r pererinion.[[cite:pr-rct,pr-bpt,pr-cadw]] O "
        "Lantarnam rhedai’r hen ffordd tua’r gorllewin dros Dwmbarlwm, uwchben Rhisga, ac mae pobl Rhisga’n dal i ddringo "
        "Twmbarlwm ar Ddydd Gwener y Groglith ar hyd rhan o lwybr pererinion y Sistersiaid.[[cite:tbl-cts-walk]]",
        "Goroesodd y gysegrfa’r abaty o ddwy flynedd. Ar 13 Mehefin 1538 ysgrifennodd Hugh Latimer, esgob Caerwrangon, at "
        "Thomas Cromwell yn gobeithio gweld delw Mair o Gaerwrangon yn cael ei llosgi gyda’i ‘chwiorydd’ o Walsingham, "
        "Ipswich, Doncaster a ‘Penryesse’.[[cite:pr-latimer]] Y flwyddyn honno aed â delw Penrhys i Lundain a’i llosgi.[[cite:pr-rct]] "
        "Mae’r ffynnon yn dal i lifo, ac mae’r pererinion wedi dod yn ôl i’r bryn.[[cite:pr-cadw,pr-rct]]",
        "Yn 1912 cafwyd trawst cerfiedig 30 troedfedd o hyd yn yr ysgubor ym Mhenrhys. Ar 2 Gorffennaf 1953 bendithiodd yr "
        "Archesgob McGrath gerflun newydd o Fair, o garreg Portland, ar safle capel y mynaich, a daeth rhwng 20,000 a 25,000 "
        "o bobl i’r bererindod gyntaf. Heddiw mae Ffordd Bererin Penrhys yn dilyn llwybrau cyhoeddus am 21 milltir o Eglwys "
        "Gadeiriol Llandaf i ben y bryn.[[cite:pr-rct,pr-bpt]]",
        "## Tân, Rhyfel a Noddwyr",
        "Roedd Llantarnam yn y Mers, a newidiai ei noddwyr gydag arglwyddi Morgannwg a Gwent. Tua 1300 ei noddwr oedd Hugh "
        "Despenser yr Ieuengaf. Yn 1316 daeth gwrthryfel Llywelyn Bren, a’r flwyddyn wedyn ysgrifennodd yr abad at y brenin "
        "fod ei dŷ wedi’i adael yn dlawd yn ei sgil.[[cite:v14c7-mw-llantarnam]]",
        "Arglwydd yn Senghennydd a Meisgyn oedd Llywelyn Bren, gor-ŵyr i Ifor Bach, a gŵr diwylliedig a llengar. Pan "
        "gollodd ei swydd dan geidwad Morgannwg y brenin ac na chafodd wrandawiad teg, cododd wŷr y Blaenau yn gynnar yn "
        "1316. Pan unodd arglwyddi’r Mers yn ei erbyn ildiodd ei hun, gan ofyn mai ef yn unig a gâi ddioddef ac nid ei "
        "wŷr, ac aeth Hugh Despenser yr Ieuengaf, noddwr yr abaty ei hun, "
        "ag ef i gastell Caerdydd a’i ddienyddio yno.[[cite:g19-dwb-bren,g31-ogs-bren,v14c7-mw-llantarnam]] Roedd Llantarnam yn agos at y "
        "bryniau lle cododd ei wŷr, ac mae Monastic Wales yn ei restru ymhlith pobl hanes yr abaty.[[cite:v14c7-mw-llantarnam]]",
        "Beth amser cyn 1398 difrododd tân damweiniol lyfrau, adeiladau ac addurniadau eglwys yr abaty yn ddrwg. Rhoddodd y "
        "pab faddeueb i bawb a roddai elusen i adfer y tŷ, ac mae Adda o Frynbuga yn cofnodi mai’r Abad John ap Gruffudd a "
        "ofalodd am y gwaith.[[cite:ltm-mw-fire,g09-monwales-llantarnam]] Mae llyfrau o Lantarnam wedi goroesi hyd heddiw, yn "
        "eu plith Homilïau Sant Gregori a chopi diweddar o gyfres o gronicl Caer.[[cite:ltm-mw-site]]",
        "## Yr Abad a Syrthiodd ym Mrynbuga",
        "Pan gododd Owain Glyndŵr dros Gymru, safodd mynaich Llantarnam gydag ef.[[cite:g09-monwales-llantarnam,ltm-mw-glyndwr]] "
        "Yng ngwanwyn 1405 arweiniodd mab hynaf Owain, Gruffudd, ymosodiad ar gastell Brynbuga, a ddelid dros y brenin gan "
        "yr Arglwydd Grey o Codnor a Syr John Greyndour.[[cite:bt-pwll-usk]]",
        "Aeth abad Llantarnam, John ap Hywel, gyda hwy. Cyn yr ymladd gwrandawodd ar gyffes gwŷr Owain, ac yn y frwydr fe’i "
        "lladdwyd.[[cite:ltm-mw-glyndwr,ltm-adam-latin]] Syrthiodd ym mis Mai 1405, ym mrwydr Pwll Melyn, yr "
        "ymladd ar y tir uchel uwchben Brynbuga.[[cite:ltm-mw-glyndwr,bt-wylie2-usk]] Mae Adda o Frynbuga yn adrodd "
        "fel y gyrrwyd y Cymry yn ôl drwy’r afon a thrwy Goed y Mynach, lle daliwyd Gruffudd.[[cite:bt-pwll-usk]]",
        "Ymladdodd gwŷr Gwent yn ddewr iawn ac â medr mawr â’r waywffon a’r bwa. Syrthiodd Tudur, brawd iau Owain, ar y "
        "maes, mor debyg i Owain nes i’r Saeson gredu am ysbaid iddynt ladd y tywysog ei hun, a daliwyd Gruffudd a bu farw "
        "wedyn yn Nhŵr Llundain.[[cite:bt-wylie2-usk,bt-pwll-usk]]",
        "Prin yw’r abad mewn unrhyw hanes a wrandawodd ar gyffes ei gydwladwyr ac yna sefyll gyda hwy ar faes y gad. Rhoddodd "
        "mynaich gwyn Gwent eu gweddïau i’r gwrthryfel, ac yn y diwedd rhoesant iddo eu habad.[[cite:ltm-mw-glyndwr,g09-monwales-llantarnam]]",
        "## Blynyddoedd Olaf y Mynaich",
        "Parhaodd yr abaty wedi’r rhyfel, a chofiai ei gymdogion amdano yn eu hewyllysiau. Yn 1504 gadawodd David Matthew "
        "£10 i wydro ffenestr orllewinol eglwys yr abaty, ac yn 1532 gadawodd Morgan Jones ddeg marc am wisg i Gapel Mair a "
        "£10 at fwâu newydd.[[cite:ltm-mw-site,g09-monwales-llantarnam]] Roedd yr eglwys yn dal i gael ei chynnal a’i "
        "harddu bedair blynedd yn unig cyn y diwedd.",
        "Caewyd Llantarnam gan y brenin ar 27 Awst 1536, yn y don gyntaf o ddiddymiadau. Roedd pedwar mynach a dau was ar "
        "bymtheg yn y tŷ ar y diwedd.[[cite:g09-monwales-llantarnam,v14c7-mw-dissolution]]",
        "## Morganiaid Llantarnam",
        "Wedi’r cau prydleswyd y safle i John Parker.[[cite:v14c7-mw-dissolution]] Prynodd William Herbert, iarll Penfro, "
        "diroedd yr hen abaty a rhoi llawer ohonynt ar brydles i William Morgan.[[cite:d3a-herbert-dwb]] Yn 1554 prynodd "
        "William Morgan o Bentre-bach diroedd yr abaty, a chododd dŷ dros ran o’r hen glwysty. "
        "Bu farw yn 1582.[[cite:ltm-cadw-house,v14c7-mw-dissolution]]",
        "Glynodd ei fab Edward Morgan (1548–1633) wrth yr hen ffydd a’i ddirwyo droeon am hynny, ac yn ei ddydd "
        "roedd y dyddiad 1588 ar gyntedd y tŷ. Bu farw Syr Edward Morgan, y barwnig cyntaf, Brenhinwr, yn 1653.[[cite:ltm-cadw-house]] "
        "Yn 1661 ysgrifennodd Percy Enderbie, a briododd i blith y Cymry, ei hanes y Brythoniaid, Cambria Triumphans, yn "
        "Llantarnam, gan ddefnyddio llyfrgell Syr Edward Morgan, a gosod ach y Morganiaid o Gydifor Fawr, arglwydd Cilsant, ‘un o Bendefigion Cymru, o waed brenhinol y Brythoniaid’. "
        "Nododd hefyd fod y Morganiaid yn dal i chwarteru arfau Merfyn a Chadell, meibion Rhodri Mawr, gan eu bod yn disgyn "
        "ohonynt ‘yn gywir’.[[cite:bk-cambria-triumphans-reader,bk-cambria-triumphans-morgans]]",
        "Rhoddodd yr ail farwnig, Syr Edward arall (bu farw 1682), loches i’r Iesuwr David Lewis o’r Fenni, perthynas i’r "
        "teulu, a fu’n byw am flynyddoedd lawer gyda Morganiaid Llantarnam.[[cite:ltm-cadw-house,v14c7-dwb-david-lewis]] "
        "Pregethai yn Saesneg ac yn Gymraeg, a galwai’r bobl ef yn ‘tad y tlodion’. Fe’i daliwyd ar ei ffordd i’r offeren ar 17 "
        "Tachwedd 1678, fe’i profwyd ym Mrynbuga ar 28 Mawrth 1679 a’i ddienyddio yno ar 27 Awst 1679. Fe’i gwynfydwyd gan "
        "yr Eglwys Gatholig ar 15 Rhagfyr 1929.[[cite:v14c7-dwb-david-lewis]]",
        "## Abaty Llantarnam Heddiw",
        "Ailgodwyd y tŷ sy’n sefyll heddiw o garreg Caerfaddon yn 1834–6 i Reginald John Blewitt, i gynllun y pensaer T. H. "
        "Wyatt, mewn arddull Duduraidd gyfoethog. Mae Cadw yn ei restru’n Radd II*.[[cite:ltm-cadw-house]] Saif "
        "safle eglwys yr abaty oddi tano, a daeth cloddio rhwng 1977 a 1982 o hyd i ben dwyreiniol ei "
        "phresbyteri.[[cite:ltm-cadw-house,v14c7-mw-dissolution]] I’r gogledd saif ysgubor fawr un ar ddeg bae "
        "o ddechrau’r drydedd ganrif ar ddeg, o oes y mynaich eu hunain.[[cite:g09-monwales-llantarnam,v14c7-mw-dissolution]]",
        "Yn 1946 prynodd Chwiorydd Sant Joseff o Annecy y tŷ yn bencadlys Prydeinig iddynt, ac yn 1957 codasant gapel yno. "
        "Symudasant allan ym mis Hydref 2023, ac mae’r tŷ yn breifat.[[cite:ltm-cadw-house,ltm-ssj-2023]] Gerllaw "
        "saif Sant Mihangel, eglwys blwyf Llanfihangel Llantarnam.[[cite:f7b-lewis-llantarnam]]",
        "Rhodd Gymreig oedd Llantarnam o’r dechrau i’r diwedd. Rhoddodd arglwydd Cymreig Caerllion y tir, daeth mynaich "
        "Ystrad Fflur i weddïo arno, ac estynnai eu maenorau dros y bryniau hyd gysegrfa Mair ym Mhenrhys. Pan gododd Owain "
        "Glyndŵr, aeth eu habad allan gyda’i wŷr a syrthio wrth eu hochr ym Mrynbuga. Mae eglwys yr abaty wedi mynd, ond "
        "mae ysgubor fawr y mynaich yn dal i sefyll, mae’r ffynnon ym Mhenrhys yn dal i lifo, ac mae plasty Llantarnam yn dal i "
        "sefyll ar y tir a roddodd Hywel ab Iorwerth yn 1179.",
        "-> place-caerleon.html | Caerllion, arglwyddiaeth y sylfaenydd",
        "-> town-caerleon.html | Tref Caerllion",
        "-> town-cwmbran.html | Cwmbrân a Llantarnam",
        "-> story-penrhys.html | Penrhys, maenor a chysegrfa’r abaty",
        "-> battle-pwll-melyn.html | Pwll Melyn, 1405, lle syrthiodd yr abad",
        "-> place-usk-castle.html | Castell Brynbuga",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> person-llywelyn-bren.html | Llywelyn Bren",
        "-> place-strataflorida.html | Ystrad Fflur, y fam abaty",
        "-> place-margam.html | Abaty Margam, perchennog cyntaf maenor Pendar",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
