"""Five-minute top-ups, batch b3b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_LEWE = ("Samuel Lewis, A Topographical Dictionary of England (1848), British History Online",
         "Samuel Lewis, A Topographical Dictionary of England (1848), British History Online")
_LLOYD = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (1911)",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (1911)")
_LL1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_LL2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_GER = ("Gerald of Wales, The Itinerary through Wales, translated by Sir Richard Colt Hoare (Everyman edition)",
        "Gerallt Gymro, The Itinerary through Wales, cyfieithiad Syr Richard Colt Hoare (argraffiad Everyman)")
_GERU = "https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt"
_COXE = ("William Coxe, An Historical Tour in Monmouthshire (London, 1801)",
         "William Coxe, An Historical Tour in Monmouthshire (Llundain, 1801)")
_COXEU = "https://archive.org/stream/historicaltourin00coxe/historicaltourin00coxe_djvu.txt"

# ---------------------------------------------------------------- sources

_c("f3b-lewis-stclears", ("Lewis, 1849", "Lewis, 1849"), "Clear’s, St. (St. Clare’s), in A Topographical Dictionary of Wales", _LEWIS,
   ("A parish of 1,167 people on the road from Carmarthen to Haverfordwest; some held that the name came from an assembly of the "
    "Welsh bards called Clair, pointing to a lofty mound; a small Cluniac priory for a prior and two monks was founded before 1291 "
    "as a cell of St Martin-des-Champs in Paris, dissolved with the alien priories under Henry V, its possessions given by Henry VI "
    "to All Souls College, Oxford, which still held them with two-thirds of the tithes; the town at the meeting of the Cynin and the "
    "Taf, one straggling street nearly a mile long with many good houses, new shops and renovated old houses; corn and butter shipped "
    "to Bristol, Cardiff, Bridgwater and Southampton, two vessels of 55 tons kept busy and eight craft of about 25 tons in the coal, "
    "culm and limestone trade with Milford Haven, some cheese and bark sent out; a new quay 150 yards long; the South Wales Railway "
    "to pass a little north of the town; no provisions market, but Tuesdays and Fridays called market days when the merchants’ stores "
    "opened for produce; a borough by prescription under three portreeves, a recorder, a town clerk, two common attorneys, a crier "
    "and burgesses, with courts leet on the first Monday in May and the first Monday after Michaelmas, the jury choosing the officers; "
    "the attorneys had care of the corporation wharf on the Taf; the corporation once had its courts of session and its gaol stood "
    "about seventy years before; the church on the bank of the Cynin, two chapels of Independents and one of Wesleyans, each with a "
    "Sunday school; Lady Mary Osburne of Pencoed gave £8 a year to a schoolmaster and by deed in 1719 land for the poor, with 10s. "
    "for a sermon on the Sunday before the distribution on the first Tuesday in March; the mound Banc-y-Baily probably the mount of "
    "the castle keep; ‘it was near St. Clear’s’ that the Rebecca rising first began.",
    "Plwyf o 1,167 o bobl ar y ffordd o Gaerfyrddin i Hwlffordd; daliai rhai i’r enw ddod o gynulliad y beirdd o’r enw Clair, gan "
    "bwyntio at domen uchel; sefydlwyd priordy Clwniaidd bychan i brior a dau fynach cyn 1291 yn gell i St Martin-des-Champs ym "
    "Mharis, fe’i diddymwyd gyda’r priordai estron dan Harri V, a rhoddodd Harri VI ei eiddo i Goleg All Souls, Rhydychen, a’u "
    "daliai o hyd gyda dwy ran o dair o’r degwm; y dref lle cyfarfydd Cynin a Thaf, un stryd hir bron filltir o hyd gyda llawer o "
    "dai da, siopau newydd a hen dai wedi’u hadnewyddu; ŷd a menyn yn cael eu cludo i Fryste, Caerdydd, Bridgwater a Southampton, "
    "dwy long 55 tunnell yn brysur ac wyth llestr tua 25 tunnell yn cludo glo, cwlm a chalchfaen i Aberdaugleddau, ychydig o gaws a "
    "rhisgl yn mynd allan; cei newydd 150 llath o hyd; Rheilffordd De Cymru i basio ychydig i’r gogledd o’r dref; dim marchnad "
    "fwyd, ond dydd Mawrth a dydd Gwener yn cael eu galw’n ddyddiau marchnad pan agorai’r masnachwyr eu stordai i’r cynnyrch; "
    "bwrdeistref drwy arfer dan dri phorthfaer, cofiadur, clerc y dref, dau atwrnai cyffredin, crïwr a bwrdeisiaid, gyda llysoedd "
    "lît ar ddydd Llun cyntaf Mai a’r dydd Llun cyntaf wedi Gŵyl Fihangel, y rheithgor yn dewis y swyddogion; gofalai’r atwrneiod "
    "am gei’r gorfforaeth ar afon Taf; bu gan y gorfforaeth ei llysoedd sesiwn gynt a safai ei charchar tua deng mlynedd a thrigain "
    "ynghynt; yr eglwys ar lan Cynin, dau gapel yr Annibynwyr ac un y Wesleaid, pob un ag ysgol Sul; rhoddodd y Fonesig Mary "
    "Osburne o Bencoed £8 y flwyddyn i ysgolfeistr ac, drwy weithred yn 1719, dir i’r tlodion, gyda 10s. am bregeth ar y Sul cyn "
    "rhannu’r arian ar ddydd Mawrth cyntaf Mawrth; y domen Banc-y-Beili yn fwnt gorthwr y castell yn ôl pob tebyg; ‘ger Sanclêr’ y "
    "dechreuodd helynt Beca gyntaf."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp241-248")

_c("f3b-lewis-margam", ("Lewis, 1849", "Lewis, 1849"), "Margam, in A Topographical Dictionary of Wales", _LEWIS,
   ("The original name Pen-dâr, ‘the oak summit’, from the oak wood on the mountain; the abbey endowed by Caradog ab Iestyn, lord of "
    "Afan, his grants confirmed by his sons Morgan, Cadwallon and Maredudd, whose descendants were benefactors for generations; the "
    "charter of Thomas de Avene of 1349 confirming gifts of Morgan ap Caradog, of Lleision and Owain his sons, and of Morgan Cam and "
    "his heirs; King John exempted the abbey from a levy on the Cistercians for the hospitality he had found there on his way to "
    "Ireland; at the Dissolution the site and lands, with the royalty of the Afan, bought by Sir Rice Mansel, who about 1552 built a "
    "mansion partly on the abbey site with stone from the ruins, the family’s chief seat until 1750, taken down about 1782; the "
    "chapter house roof, carried on one clustered column, fell in 1799; Mr Talbot built a new orangery 327 feet long with a Palladian "
    "front in 1787, for orange, lemon and citron trees; C. R. M. Talbot had lately built a new mansion in the Tudor style; the first "
    "works an iron forge of Nathaniel Myers, then the Tai-bach copper works of the English Copper Company, the oldest such company in "
    "the kingdom, chartered 1691; in 1800 the first steam engine used for copper in Wales set up there; about 400 people employed and "
    "1,400 tons of copper sent out a year; tin works near Aberavon, or Port Talbot; a chapel of ease built at Tai-bach in 1827.",
    "Yr enw gwreiddiol oedd Pen-dâr, o’r goedwig dderw ar y mynydd; gwaddolwyd yr abaty gan Garadog ab Iestyn, arglwydd Afan, a "
    "chadarnhawyd ei roddion gan ei feibion Morgan, Cadwallon a Maredudd, a bu eu disgynyddion yn hael i’r mynaich am genedlaethau; "
    "cadarnhaodd siarter Thomas de Avene yn 1349 roddion Morgan ap Caradog, ei feibion Lleision ac Owain, a Morgan Cam a’i "
    "etifeddion; rhyddhaodd y Brenin John yr abaty o dreth ar y Sistersiaid am y croeso a gafodd yno ar ei ffordd i Iwerddon; wedi’r "
    "Diddymu prynwyd y safle a’r tiroedd, gyda breiniau afon Afan, gan Syr Rice Mansel, a gododd blasty tua 1552 yn rhannol ar safle’r "
    "abaty o gerrig yr adfeilion, prif gartref y teulu hyd 1750, a dynnwyd i lawr tua 1782; syrthiodd to’r cabidyldy, a ddaliwyd gan "
    "un golofn glwstwr, yn 1799; cododd Mr Talbot orendy newydd 327 troedfedd o hyd â ffryntiad Paladaidd yn 1787, i goed oren, "
    "lemwn a sitron; roedd C. R. M. Talbot newydd godi plasty newydd yn null y Tuduriaid; y gwaith cyntaf oedd gefail haearn Nathaniel "
    "Myers, yna gwaith copr Tai-bach y English Copper Company, y cwmni hynaf o’i fath yn y deyrnas, a gafodd siarter yn 1691; yn 1800 "
    "codwyd yno’r injan stêm gyntaf a ddefnyddiwyd i wneud copr yng Nghymru; tua 400 o bobl yn gweithio a 1,400 tunnell o gopr yn "
    "mynd allan bob blwyddyn; gwaith tun ger Aberafan, neu Port Talbot; codwyd capel anwes yn Nhai-bach yn 1827."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp186-196")

_c("f3b-gerald-margam", ("Gerald of Wales", "Gerallt Gymro"), "The Itinerary through Wales, book I, chapter VII: the monastery of Margam", _GER,
   ("The Cistercian monastery of Margam, under Conan, a learned and prudent abbot, was then more celebrated for its charitable deeds "
    "than any other of that order in Wales; in a time of scarcity, when great multitudes of poor crowded daily before its gates, the "
    "brothers sent a ship to Bristol to buy corn for charity; delayed by contrary winds, it did not return, and on the very day the "
    "corn would have run out a field near the monastery was found ripe more than a month before harvest, and fed the brothers and the "
    "poor until autumn.",
    "Roedd mynachlog Sistersaidd Margam, dan Cynan, abad dysgedig a doeth, yn fwy enwog am ei gweithredoedd elusennol nag unrhyw dŷ "
    "arall o’r urdd yng Nghymru; mewn cyfnod o brinder, pan dyrrai tyrfaoedd o dlodion bob dydd at ei phyrth, anfonodd y brodyr long i "
    "Fryste i brynu ŷd at elusen; fe’i daliwyd yn ôl gan wyntoedd croes, ac ar yr union ddydd y byddai’r ŷd wedi darfod cafwyd cae ger "
    "y fynachlog yn aeddfed fis a mwy cyn y cynhaeaf, a bwydodd y brodyr a’r tlodion hyd yr hydref."),
   _GERU)

_c("f3b-gerald-radnor", ("Gerald of Wales", "Gerallt Gymro"), "The Itinerary through Wales, book I, chapter I: Radnor, Ash Wednesday 1188", _GER,
   ("At Radnor on Ash Wednesday the archbishop, with Ranulf de Glanvill, justiciar of the kingdom, met Rhys son of Gruffudd, prince "
    "of South Wales, and many nobles; his sermon on the Crusade was explained to the Welsh by an interpreter; the author, urged by the "
    "king’s promises and the persuasion of the archbishop and justiciar, rose first and took the sign of the cross at Baldwin’s feet; "
    "he was followed by Peter, bishop of St Davids, and by Einion son of Einion Clud, prince of Elfael, who said to Rhys, whose "
    "daughter he had married, ‘My father and lord! with your permission I hasten to revenge the injury offered to the great father "
    "of all’; the same evening Maelgwn son of Cadwallon, prince of Maelienydd, took the cross, not without the tears of his friends.",
    "Ym Maesyfed ar Ddydd Mercher y Lludw cyfarfu’r archesgob, gyda Ranulf de Glanvill, ustus y deyrnas, â "
    "Rhys ap Gruffudd, tywysog Deheubarth, a llawer o uchelwyr; esboniwyd ei bregeth ar y Groesgad i’r Cymry gan gyfieithydd; "
    "cododd yr awdur yn gyntaf, ar anogaeth addewidion y brenin a pherswâd yr archesgob a’r ustus, a chymryd arwydd y groes wrth "
    "draed Baldwin; dilynwyd ef gan Pedr, esgob Tyddewi, a chan Einion ab Einion Clud, tywysog Elfael, a ddywedodd wrth Rys, yr "
    "oedd wedi priodi ei ferch, ‘Fy nhad a’m harglwydd! gyda’th ganiatâd brysiaf i ddial y cam a wnaed i dad mawr pawb’; yr un "
    "noson cymerodd Maelgwn ap Cadwallon, tywysog Maelienydd, y groes, nid heb ddagrau ei gyfeillion."),
   _GERU)

_c("f3b-gerald-ceredigion", ("Gerald of Wales", "Gerallt Gymro"), "The Itinerary through Wales, book II, chapters I–II: St Davids, Cardigan, Strata Florida and Llanddewi Brefi", _GER,
   ("The archbishop celebrated mass early in the morning before the high altar of St Davids, left the archdeacon (Gerald) to preach "
    "to the people, and hastened through Cemais to meet Prince Rhys at Cardigan; after a night at Strata Florida they were met near a "
    "wood by Cynwrig son of Rhys with a band of light-armed youths, a young man of fair complexion with curled hair, tall and "
    "handsome, clothed by the custom of his country only in a thin cloak and inner garment, his legs and feet bare, ‘a man, not "
    "adorned by art, but nature’; they passed through Llanddewi Brefi, the church of David on the hill which had risen under his feet "
    "while he preached at the synod.",
    "Dywedodd yr archesgob offeren yn gynnar yn y bore o flaen allor fawr Tyddewi, gadael yr archddiacon (Gerallt) i bregethu i’r "
    "bobl, a brysio drwy Gemais i gyfarfod â’r Tywysog Rhys yn Aberteifi; wedi noson yn Ystrad Fflur fe’u cyfarfuwyd ger coedwig gan "
    "Gynwrig ap Rhys gyda mintai o lanciau ysgafn eu harfau, gŵr ifanc pryd golau a gwallt cyrliog, tal a golygus, wedi’i wisgo yn "
    "ôl arfer ei wlad mewn mantell denau a chrys yn unig, ei goesau a’i draed yn noeth, ‘gŵr wedi’i harddu nid gan gelfyddyd ond gan "
    "natur’; aethant drwy Landdewi Brefi, eglwys Dewi ar y bryn a gododd dan ei draed wrth iddo bregethu yn y synod."),
   _GERU)

_c("f3b-gerald-circle", ("Gerald of Wales", "Gerallt Gymro"), "The Itinerary through Wales, book II, chapter XIII: Ludlow and Leominster to Hereford", _GER,
   ("From Shrewsbury to Wenlock, past the castle of Ludlow, through Leominster to Hereford, leaving Maelienydd and Elfael on the "
    "right hand: ‘thus (describing as it were a circle) we came to the same point from which we had commenced this laborious journey "
    "through Wales’; during the legation about three thousand men were signed with the cross, ‘well skilled in the use of arrows and "
    "lances, and versed in military matters’.",
    "O’r Amwythig i Wenlock, heibio castell Llwydlo, drwy Lanllieni i Henffordd, gan adael Maelienydd ac Elfael ar y llaw dde: ‘felly "
    "(fel petaem yn tynnu cylch) daethom i’r un man ag y dechreuasom y daith lafurus hon drwy Gymru’; yn ystod y daith arwyddwyd tua "
    "thair mil o wŷr â’r groes, ‘yn fedrus yn nefnydd saethau a gwaywffyn, ac yn gyfarwydd â materion milwrol’."),
   _GERU)

_c("f3b-lewis-tenby", ("Lewis, 1849", "Lewis, 1849"), "Tenby (Dynbych-y-Pyscod), in A Topographical Dictionary of Wales", _LEWIS,
   ("Jasper, earl of Pembroke, widened the wall-walk and deepened the moat in 1458; Henry, earl of Richmond, brought from Pembroke by "
    "David ab Thomas, a brother of Sir Rhys, ‘received due attention from the mayor of the town’ and embarked for Brittany; under "
    "Elizabeth the bishop of St Davids and the chief men of the county asked for the defences to be inspected against the Armada, and "
    "the walls were restored by the queen’s order, her initials and the date 1588 still visible; St Mary’s church built about 1250 by "
    "Warren de Mountchensy, earl of Pembroke, with a square embattled tower and spire 152 feet high, a landmark from the sea, richer in "
    "monuments than any other church in South Wales except the two cathedrals; the monuments of the brothers John and Thomas White, "
    "eminent merchants, with effigies and figures of their family, of whom was Griffith White, mayor when Henry embarked, to whom the "
    "king afterwards granted a lease of all the crown lands near the town; over the west door the inscription ‘Benedictus Dominus in "
    "Domis Suis’ in letters of the 13th or 14th century.",
    "Lledodd Siasbar, iarll Penfro, y rhodfa ar ben y muriau a dyfnhau’r ffos yn 1458; cafodd Harri, iarll Richmond, a ddygwyd o "
    "Benfro gan Ddafydd ap Tomas, brawd Syr Rhys, ‘sylw dyladwy gan faer y dref’ cyn hwylio i Lydaw; dan Elisabeth gofynnodd esgob "
    "Tyddewi a phrif wŷr y sir am archwilio’r amddiffynfeydd rhag yr Armada, ac adferwyd y muriau ar orchymyn y frenhines, a’i "
    "llythrennau a’r dyddiad 1588 i’w gweld o hyd; codwyd eglwys y Santes Fair tua 1250 gan Warren de Mountchensy, iarll Penfro, gyda "
    "thŵr sgwâr bylchog a meindwr 152 troedfedd, nod i’w weld o’r môr, yn gyfoethocach mewn cofebau nag unrhyw eglwys arall yn Ne "
    "Cymru ond y ddwy eglwys gadeiriol; cofebau’r brodyr John a Thomas White, masnachwyr amlwg, gyda delwau a ffigurau o’u teulu, "
    "ac yn eu plith Griffith White, maer pan hwyliodd Harri, a gafodd gan y brenin wedyn brydles ar holl diroedd y goron ger y dref; "
    "uwchben y drws gorllewinol yr arysgrif ‘Benedictus Dominus in Domis Suis’ mewn llythrennau o’r 13eg neu’r 14eg ganrif."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp384-396")

_c("f3b-lloyd2-tenby", ("Lloyd, 1911", "Lloyd, 1911"), "A History of Wales, vol. II, chapter XIII, pp. 502–503: Tenby taken, 1153", _LLOYD,
   ("Cadell ap Gruffudd was set upon in 1151 by a party from Tenby and left for dead, but lived and was cured of his wounds; in 1153 "
    "his young brothers Maredudd and Rhys, now the sole leaders of the men of South Wales, took Tenby, its gates seized in a night "
    "surprise, a deed of daring that alarmed the men of Penfro; Giraldus as a boy at Manorbier, five miles away, remembered the sudden "
    "night alarm and the rush to arms.",
    "Ymosodwyd ar Gadell ap Gruffudd yn 1151 gan fintai o Ddinbych-y-pysgod a’i adael yn farw, ond bu fyw a gwella o’i glwyfau; yn "
    "1153 cipiodd ei frodyr ifanc Maredudd a Rhys, unig arweinwyr gwŷr y De bellach, Ddinbych-y-pysgod, gan feddiannu’r pyrth "
    "mewn cyrch nos, gweithred feiddgar a ddychrynodd wŷr Penfro; cofiai Gerallt, yn fachgen ym Maenorbŷr bum milltir i ffwrdd, y "
    "braw sydyn yn y nos a’r rhuthr i’r arfau."),
   _LL2)

_c("f3b-lloyd2-builth", ("Lloyd, 1911", "Lloyd, 1911"), "A History of Wales, vol. II, chapter XIX, pp. 726–727: Builth won, 1260", _LLOYD,
   ("On 10 January 1260 the prince of Wales appeared with an army in Builth, restored the balance in favour of the Welsh and took the "
    "lordship into his own hands; leaving troops to besiege the castle, he rode west to Dyfed and burnt the town of Tenby; on 17 July "
    "the garrison of Builth gave way, and Rhys Fychan and his followers razed the castle to its foundations.",
    "Ar 10 Ionawr 1260 daeth tywysog Cymru i Fuellt gyda byddin, adfer y fantol o blaid y Cymry a chymryd yr arglwyddiaeth i’w "
    "ddwylo ei hun; gan adael milwyr i warchae ar y castell, marchogodd i’r gorllewin i Ddyfed a llosgi tref Dinbych-y-pysgod; ar 17 "
    "Gorffennaf ildiodd y garsiwn yn Llanfair-ym-Muallt, a chwalodd Rhys Fychan a’i ddilynwyr y castell i’w sylfeini."),
   _LL2)

_c("f3b-lloyd2-cefnllys", ("Lloyd, 1911", "Lloyd, 1911"), "A History of Wales, vol. II, chapter XIX, p. 730: Maelienydd won, 1262", _LLOYD,
   ("On 29 November 1262 the men of Maelienydd took Roger Mortimer’s new castle at Cefnllys and dismantled it; when Mortimer and "
    "Humphrey de Bohun came to repair it, Llywelyn beset them in the ruined fortress and let them pass back across the border; before "
    "Christmas he had taken the castles of Bleddfa, Knucklas, Knighton, Norton and Presteigne, and added an extensive region to his "
    "rule.",
    "Ar 29 Tachwedd 1262 cipiodd gwŷr Maelienydd gastell newydd Roger Mortimer yng Nghefn-llys a’i ddatgymalu; pan ddaeth Mortimer "
    "a Humphrey de Bohun i’w drwsio, amgylchynodd Llywelyn hwy yn y gaer adfeiliedig a’u gadael i fynd yn ôl dros y ffin; cyn y "
    "Nadolig roedd wedi cipio cestyll Bleddfa, Cnwclas, Trefyclo, Norton a Llanandras, ac ychwanegu tir eang at ei deyrnas."),
   _LL2)

_c("f3b-lloyd1-gwy", ("Lloyd, 1911", "Lloyd, 1911"), "A History of Wales, vol. I, chapter VIII, pp. 252–255: Rhwng Gwy a Hafren", _LLOYD,
   ("In Buellt the broad valley of the Irfon held the chief sites of the cantref: the courts of its four commotes, Treflys, Penbuellt, "
    "Dinan and Is Irfon (probably at Llanfair, where Builth Castle was afterwards raised), Llanafan Fawr with the tomb of Afan Buellt, "
    "chief of the saints of the region, and St David’s church of Maes Mynis, mother church of Llanfair ym Muellt, the modern Builth; "
    "Gwrtheyrnion lay between the Wye and the Ithon, with its church of Germanus, St Harmon’s, where there was a clas; Elfael, in "
    "south Radnorshire, a region of grassy highlands, divided by the hills south of Aberedw into Uwch Mynydd and Is Mynydd; its most "
    "notable church Glascwm, one of the greater churches of David, believed founded by the saint, where his portable bell Bangu was "
    "kept, called by Gwynfardd Brycheiniog ‘the church by the green hillside’; Maelienydd stretched from the Teme to Radnor Forest and "
    "Llandrindod, the Ithon its chief river through gorse-clad moor and upland pasture, with three commotes named from royal "
    "residences; the district formed no part of the patrimony of the princes of Powys descended from Bleddyn ap Cynfyn, but tradition "
    "made Rhyd Helyg on the Wye near Hay the southern limit of Powys, and in 1176 Bishop Adam of St Asaph sought to claim the whole "
    "of Rhwng Gwy a Hafren for his diocese.",
    "Ym Muellt roedd dyffryn llydan Irfon yn dal prif fannau’r cantref: llysoedd ei bedwar cwmwd, Treflys, Penbuellt, Dinan ac Is "
    "Irfon (yn Llanfair yn ôl pob tebyg, lle codwyd castell Llanfair-ym-Muallt wedyn), Llanafan Fawr gyda bedd Afan Buellt, pennaf "
    "saint y fro, ac eglwys Dewi ym Maesmynys, mam-eglwys Llanfair-ym-Muallt; gorweddai Gwrtheyrnion rhwng Gwy ac Ieithon, gyda’i "
    "heglwys i Garmon, Llanarmon (St Harmon), lle bu clas; roedd Elfael, yn ne Sir Faesyfed, yn fro o ucheldir glaswelltog, wedi’i "
    "rhannu gan y bryniau i’r de o Aberedw yn Uwch Mynydd ac Is Mynydd; ei heglwys enwocaf oedd Glasgwm, un o eglwysi mawr Dewi, a "
    "sefydlwyd gan y sant yn ôl y gred, lle cedwid ei gloch gludadwy Bangu, a alwyd gan Wynfardd Brycheiniog yn ‘eglwys wrth ochr y "
    "bryn gwyrdd’; ymestynnai Maelienydd o afon Tefeidiad i Fforest Clud a Llandrindod, ac Ieithon ei phrif afon drwy rostir eithin "
    "a phorfa’r ucheldir, gyda thri chwmwd wedi’u henwi ar ôl llysoedd brenhinol; nid oedd y fro’n rhan o etifeddiaeth tywysogion "
    "Powys o linach Bleddyn ap Cynfyn, ond yn ôl traddodiad Rhyd Helyg ar afon Gwy ger y Gelli oedd ffin ddeheuol Powys, ac yn 1176 "
    "ceisiodd yr Esgob Adda o Lanelwy hawlio Rhwng Gwy a Hafren i gyd i’w esgobaeth."),
   _LL1)

_c("f3b-lloyd2-sulien", ("Lloyd, 1911", "Lloyd, 1911"), "A History of Wales, vol. II, chapter XII, pp. 452–453 and 459–461: Bishop Sulien and his family", _LLOYD,
   ("Sulien, the last but one of the independent bishops of St Davids, whose fame as a teacher in the Brut is confirmed by the manuscripts written under his guidance; native of Llanbadarn Fawr, he carried on at St Davids the tradition of learning represented earlier by Asser; after study "
    "in Welsh schools he sailed for Ireland but was driven by contrary winds to Scotland, where he studied five years, then stayed in "
    "Ireland for many years; he returned to Ceredigion and won great renown as a teacher; four sons, Rhygyfarch the Wise, Arthen, "
    "Daniel and John (Ieuan), whose education was his special care; bishop of St Davids 1072 or 1073 to 1078 and again 1080 to 1085; "
    "died 1 January 1091 aged eighty, with the highest repute for wisdom; Rhygyfarch died in 1099 aged forty-two, taught only by his "
    "father yet widely famed for learning; the Life of St David under the name Ricemarchus a product of Sulien’s school; his poem in "
    "Cotton MS Faustina C. i records the tribulations of the Welsh of Deheubarth after the Norman irruption of 1093; his son Sulien, "
    "orphaned young and brought up by the clergy of Llanbadarn, much sought as peacemaker and judge, died 22 September 1147; Daniel, "
    "archdeacon of Powys, mediator between Gwynedd and Powys, one of the men of learning and character whom the clas of St Davids "
    "deemed fit to be bishop, died at the end of 1127; Henry ab Arthen, ‘foremost scholar in Wales in "
    "his time’, died 1163; Cydifor ap Daniel died archdeacon of Cardigan in 1163; the family known in Central Wales for nearly a "
    "century.",
    "Sulien oedd yr olaf ond un o esgobion annibynnol Tyddewi, a chadarnheir ei fri fel athro yn y Brut gan y llawysgrifau a ysgrifennwyd dan ei arweiniad; yn frodor o Lanbadarn Fawr, cariodd draddodiad dysg Asser ymlaen yn Nhyddewi; wedi astudio yn ysgolion Cymru hwyliodd am "
    "Iwerddon ond gyrrwyd ef gan wyntoedd croes i’r Alban, lle bu’n astudio am bum mlynedd, ac yna arhosodd yn Iwerddon am lawer "
    "blwyddyn; dychwelodd i Geredigion ac ennill bri mawr fel athro; pedwar mab, Rhygyfarch Ddoeth, Arthen, Daniel ac Ieuan, a’u "
    "haddysg yn ofal arbennig iddo; esgob Tyddewi 1072 neu 1073 hyd 1078 ac eto 1080 hyd 1085; bu farw 1 Ionawr 1091 yn wyth deg "
    "oed, â’r enw uchaf am ddoethineb; bu farw Rhygyfarch yn 1099 yn ddwy a deugain oed, heb athro ond ei dad ac eto’n enwog am ei "
    "ddysg; Buchedd Dewi dan yr enw Ricemarchus yn ffrwyth ysgol Sulien; mae ei gerdd yn llawysgrif Cotton Faustina C. i yn cofnodi "
    "gofidiau Cymry Deheubarth wedi rhuthr y Normaniaid yn 1093; bu farw ei fab Sulien, a fagwyd yn amddifad gan glerigwyr "
    "Llanbadarn ac a fu’n gymodwr a barnwr mawr ei alw, ar 22 Medi 1147; bu farw Daniel, archddiacon Powys a chyfryngwr rhwng "
    "Gwynedd a Phowys, ac un o’r gwŷr dysgedig a chymeriadol a gyfrifai clas Tyddewi’n deilwng o fod yn esgob, ddiwedd 1127; bu farw Henry ab Arthen, ‘ysgolhaig pennaf Cymru yn ei ddydd’, yn 1163; bu farw Cydifor ap "
    "Daniel yn archddiacon Ceredigion yn 1163; y teulu’n adnabyddus yng nghanolbarth Cymru am bron ganrif."),
   _LL2)

_c("f3b-lloyd1-court", ("Lloyd, 1911", "Lloyd, 1911"), "A History of Wales, vol. I, chapter IX, pp. 314–316: the king’s court in the laws", _LLOYD,
   ("Each officer had his seat in the hall for the evening, his lodging, his horse from the royal stable and clothing from the royal "
    "store; the judge of the court decided its disputes, was the king’s perpetual counsellor and had to be always sober; he swore to "
    "do justice in the court chapel and received a throw-board from the king and a gold ring from the queen; in Gwynedd he examined "
    "candidates for the minor judicial posts; the great gate was opened to receive him and he slept in the king’s chamber or with his "
    "head on the king’s cushion, giving expression to the idea, to the credit of a warlike people, that ‘judgeship is the greatest of "
    "all temporal things’; the court priest was the king’s secretary, the steward controlled the castle and its stores, the "
    "chamberlain kept the chamber and treasure and was the king’s messenger; a chief falconer, chief huntsman and chief groom; the "
    "bardd teulu led the minstrelsy unless the pencerdd was present; a physician, mead-brewer, cook, doorkeeper, candle-bearer, smith, "
    "woodman and cupbearer; the footholder held the king’s feet in his lap through the evening; the silentiary struck the pillar "
    "opposite the king to call for silence.",
    "Roedd gan bob swyddog ei sedd yn y neuadd gyda’r nos, ei lety, ei farch o’r stabl frenhinol a’i ddillad o’r stôr frenhinol; "
    "barnai ynad y llys ei ddadleuon, ef oedd cynghorydd parhaol y brenin a rhaid iddo fod yn sobr bob amser; tyngai i wneud "
    "cyfiawnder yng nghapel y llys a derbyn tawlbwrdd gan y brenin a modrwy aur gan y frenhines; yng Ngwynedd ef a holai’r ymgeiswyr "
    "am y swyddi barnwrol llai; agorid y porth mawr i’w dderbyn a chysgai yn ystafell y brenin neu â’i ben ar glustog y brenin, gan "
    "fynegi’r syniad, er clod i genedl ryfelgar, mai ‘ynadaeth yw’r mwyaf o’r holl bethau bydol’; ysgrifennydd y brenin oedd yr "
    "offeiriad teulu, rheolai’r distain y castell a’i stôr, cadwai’r gwas ystafell yr ystafell a’r trysor a bod yn negesydd y brenin; "
    "pen-hebogydd, pen-cynydd a phen-gwastrawd; arweiniai’r bardd teulu’r gerdd oni bai fod y pencerdd yno; meddyg, meddydd, cog, "
    "drysor, canhwyllydd, gof, cynutai a thrulliad; daliai’r troediog draed y brenin yn ei arffed drwy’r nos; trawai’r gostegwr y "
    "golofn gyferbyn â’r brenin i alw am dawelwch."),
   _LL1)

_c("f3b-lloyd1-galanas", ("Lloyd, 1911", "Lloyd, 1911"), "A History of Wales, vol. I, chapter IX, pp. 287–288: galanas", _LLOYD,
   ("Galanas, from gal, gelyn, a foe, came to mean both the deed of slaughter and the blood-money; the law provided a formal charge, "
    "publicly made, and time for the reply, either a denial supported by the oaths of compurgators or an undertaking to pay the "
    "galanas, fixed on a scale graduated by rank for every member of the community; every member of the slayer’s kindred paid a share "
    "fixed by his degree of kinship and every member of the slain man’s kindred received a share on the same principle, kin on the "
    "female side included; when the last penny was paid ‘everlasting concord’ was established between the two kindreds.",
    "Daeth galanas, o gal, gelyn, i olygu’r lladd a’r iawn amdano; darparai’r gyfraith gyhuddiad ffurfiol, wedi’i wneud yn gyhoeddus, "
    "ac amser i ateb, naill ai gwadu â llwon rhaith neu ymrwymo i dalu’r alanas, a bennwyd ar raddfa yn ôl braint i bob aelod o’r "
    "gymdeithas; talai pob aelod o genedl y llofrudd gyfran yn ôl agosrwydd ei berthynas, a derbyniai pob aelod o genedl y lladdedig "
    "gyfran yr un modd, gan gynnwys tylwyth y fam; pan delid y geiniog olaf sefydlid ‘tangnefedd tragwyddol’ rhwng y ddwy genedl."),
   _LL1)

_c("f3b-lloyd1-rhun", ("Lloyd, 1911", "Lloyd, 1911"), "A History of Wales, vol. I, chapter VI, pp. 168–169: Rhun ap Maelgwn and the privileges of Arfon", _LLOYD,
   ("By the story preserved in the oldest copy of the Gwynedd version of the Welsh laws, Peniarth MS 29, the Black Book of Chirk, "
    "Elidir the Bounteous was slain on a visit to North Wales at Aber Meweddus, near Clynnog; Rhydderch Hael, Clydno Eiddin and other "
    "princes of the North came against Arfon; afterwards Rhun organised a great counter-expedition which carried the arms of Gwynedd "
    "as far as the Forth; the story was put on record to give grounds for the claim of Arfon to lead the van of the host of Gwynedd, "
    "and tells how the battle stood still on the banks of the northern river until a message from Gwynedd decided for the men of "
    "Arfon; the tradition probably rests on a basis of fact.",
    "Yn ôl yr hanes a gadwyd yn y copi hynaf o fersiwn Gwynedd o gyfraith Cymru, Peniarth 29, Llyfr Du y Waun, lladdwyd Elidir "
    "Mwynfawr ar ymweliad â’r Gogledd yn Aber Meweddus, ger Clynnog; daeth Rhydderch Hael, Clydno Eiddin a thywysogion eraill y "
    "Gogledd yn erbyn Arfon; wedyn trefnodd Rhun ymgyrch fawr yn ateb a gariodd arfau Gwynedd hyd at afon Forth; cofnodwyd yr hanes "
    "i roi sail i hawl Arfon i flaen y gad yn llu Gwynedd, ac adroddir sut y safodd y frwydr ar lannau’r afon ogleddol nes i neges o "
    "Wynedd ddyfarnu o blaid gwŷr Arfon; mae’r traddodiad, yn ôl pob tebyg, yn seiliedig ar ffaith."),
   _LL1)

_c("f3b-lewis-pembroke", ("Lewis, 1849", "Lewis, 1849"), "Pembroke: Pembroke Dock, in A Topographical Dictionary of Wales", _LEWIS,
   ("Pembroke Dock, ‘sometimes called Pater, or Paterchurch’, a flourishing and populous place of neat, well-built houses, good shops "
    "and a handsome enclosed market; the dockyard of eighty acres within a lofty stone wall, with offices, officers’ houses and a fort "
    "mounting twenty-three long 24-pounders; thirteen building slips, some for first-rates, and a dock for the largest ships; a "
    "smithery, a pond for soaking elm timber, and a steam engine that pumped the dock and drove a saw-mill; ‘some of the finest ships "
    "in the navy have been launched here’; large barracks built under Captain Farris, R.E., an imperfect octagon of more than 6,000 "
    "square yards with bastions, a wide deep ditch and loops for small arms; the Irish packet moved from Milford, a fine jetty at Hobbs "
    "Point, new roads to the Carmarthen road and a large hotel built by government; steamers to Haverfordwest, Milford, Tenby and "
    "Bristol; the South Wales Railway to bring a branch of nineteen and a half miles.",
    "Doc Penfro, ‘a elwir weithiau’n Pater, neu Paterchurch’, lle llewyrchus a phoblog o dai taclus wedi’u hadeiladu’n dda, siopau da "
    "a marchnad gaeedig hardd; yr iard longau o bedwar ugain erw o fewn mur cerrig uchel, gyda swyddfeydd, tai’r swyddogion a chaer â "
    "thri gwn ar hugain 24-pwys hir; tair llithrfa ar ddeg, rhai i longau’r radd flaenaf, a doc i’r llongau mwyaf; gefail, pwll i "
    "drochi coed llwyfen, ac injan stêm a bwmpiai’r doc a gyrru melin lifio; ‘lansiwyd rhai o longau gorau’r llynges yma’; barics "
    "mawr a godwyd dan Gapten Farris, R.E., wythochr anghyflawn o dros 6,000 llathen sgwâr gyda bastiynau, ffos lydan ddofn a "
    "thyllau i ynnau bach; symudwyd y paced i Iwerddon o Aberdaugleddau, glanfa wych ym Mhwynt Hobbs, ffyrdd newydd at ffordd "
    "Caerfyrddin a gwesty mawr a godwyd gan y llywodraeth; agerlongau i Hwlffordd, Aberdaugleddau, Dinbych-y-pysgod a Bryste; "
    "Rheilffordd De Cymru i ddod â changen o bedair milltir ar bymtheg a hanner."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp274-299")

_c("f3b-lewis-crucorney", ("Lewis, 1848", "Lewis, 1848"), "Llanvihangel-Crucorney, in A Topographical Dictionary of England", _LEWE,
   ("A parish of 400 people with the hamlet of Penbiddle, in a valley between the Holy Mountain and part of the Black Mountain, about "
    "2,603 acres; stone quarried for roads and building; a tramway and the Hereford and Abergavenny road ran through it; the living in "
    "the patronage of the Queen; the church, except the tower, chancel and porch, rebuilt in 1835; a Baptist place of worship.",
    "Plwyf o 400 o bobl gyda phentref Penbiddle, mewn dyffryn rhwng y Mynydd Sanctaidd a rhan o’r Mynydd Du, tua 2,603 erw; cloddid "
    "cerrig at ffyrdd ac adeiladu; rhedai tramffordd a ffordd Henffordd i’r Fenni drwyddo; y fywoliaeth yn rhodd y Frenhines; "
    "ailgodwyd yr eglwys, ac eithrio’r tŵr, y gangell a’r porth, yn 1835; man addoli i’r Bedyddwyr."),
   "https://www.british-history.ac.uk/topographical-dict/england/pp124-126")

_c("f3b-coxe-skirrid", ("Coxe, 1801", "Coxe, 1801"), "An Historical Tour in Monmouthshire, chapter XI, pp. 165–166, and chapter XX, pp. 197–199: the Great Skyrrid and Llanvihangel House", _COXE,
   ("The Great Skyrrid, or St Michael’s Mount, the most singular and interesting mountain near Abergavenny, an isolated mount rising "
    "abruptly from the plain, a steep brown ridge on the north-east, sloping into cultivation to the south; to the north a craggy "
    "precipice divided into two points by a fissure, from which some derive its name, others from Ysgyryd, rough; from near "
    "Llanvihangel on the Hereford road it seems two detached mountains; its summit 1,498 feet by General Roy’s barometer; the Gavenny "
    "rises near Llanvihangel and flows between the Skyrrid and the Hereford road to Abergavenny; at the north-eastern summit a small "
    "circular cavity, supposed the site of a Roman Catholic chapel of St Michael, its entrance marked by two upright stones, one carved "
    "‘TURNER 1671’; Catholics of the district said to go there yearly on Michaelmas eve for their devotions; its earth held sacred and "
    "formerly carried away to cure diseases and to sprinkle the coffins of the dead; through groves of oaks and Spanish chestnuts to "
    "Llanvihangel House, an old mansion of the earl of Oxford, ancient seat of the Arnold family, sold in 1722 to Auditor Harley; "
    "the ridge about a mile long, mostly thirty or forty feet broad and in places only ten or twelve, with scant russet herbage and a stunted thorn; Llanvihangel House inhabited by a farmer, with old furniture, family pictures and good Hogarth prints; avenues of Scots firs, the largest and "
    "finest; from the front of the house the Skyrrid’s fissure like an enormous chasm; a collation with friends returning from "
    "Llanthony on the banks of the Honddu, the wine cooled in the stream.",
    "Yr Ysgyryd Fawr, neu Fynydd Sant Mihangel, y mynydd mwyaf hynod a diddorol ger y Fenni, bryn unig yn codi’n sydyn o’r gwastad, "
    "crib serth frown i’r gogledd-ddwyrain, yn goleddu at dir âr i’r de; i’r gogledd clogwyn creigiog wedi’i rannu’n ddau bigyn gan "
    "hollt, y daw’r enw ohono yn ôl rhai, neu o ‘ysgyryd’, garw, yn ôl eraill; o ymyl Llanfihangel ar ffordd Henffordd mae’n edrych "
    "fel dau fynydd ar wahân; ei gopa 1,498 troedfedd yn ôl baromedr y Cadfridog Roy; mae afon Gafenni’n codi ger Llanfihangel ac yn "
    "llifo rhwng yr Ysgyryd a ffordd Henffordd i’r Fenni; ar y copa gogledd-ddwyreiniol pant bach crwn, safle capel Catholig i Sant "
    "Mihangel yn ôl y gred, a’i fynedfa wedi’i nodi gan ddwy garreg unionsyth, un wedi’i cherfio ‘TURNER 1671’; dywedid bod "
    "Catholigion y fro’n mynd yno bob blwyddyn ar noswyl Gŵyl Fihangel i addoli; cyfrifid ei bridd yn gysegredig, a chludid ef "
    "ymaith gynt i wella clefydau ac i’w daenu ar eirch y meirw; drwy lwyni o dderw a chastanwydd Sbaen i Dŷ Llanfihangel, hen blasty "
    "iarll Rhydychen, hen gartref teulu Arnold, a werthwyd yn 1722 i’r Archwiliwr Harley; y grib tua milltir o hyd, deg troedfedd ar hugain neu ddeugain o led gan amlaf ac mewn mannau ddeg neu ddeuddeg yn unig, gyda glaswellt prin coch a draenen grebachlyd; ffermwr yn byw yn Nhŷ Llanfihangel, gyda hen ddodrefn, "
    "lluniau teulu a phrintiau da gan Hogarth; rhodfeydd o binwydd yr Alban, y mwyaf a’r gorau; o flaen y tŷ hollt yr Ysgyryd fel "
    "agendor enfawr; swper gyda chyfeillion yn dychwelyd o Lanthony ar lan Honddu, a’r gwin wedi’i oeri yn y nant."),
   _COXEU)

# ---------------------------------------------------------------- pages

_SC = "[[cite:f3b-lewis-stclears]]"
ADD["town:town-st-clears"] = dict(
    en=["## The priory and All Souls",
        "Teilo’s church at the mouth of the Cywyn was the old Welsh foundation of the parish; the priory in the town belonged to the "
        "newcomers. When Samuel Lewis described St Clears in 1849, he called it a small Cluniac priory, for a prior and two monks, "
        "founded before 1291 as a cell of St Martin-des-Champs in Paris." + _SC,
        "Because it belonged to a house abroad, it was closed with the other alien priories under Henry V, and Henry VI gave its lands "
        "to the Warden and Fellows of All Souls College, Oxford. Four hundred years later the college still held them, together with "
        "two-thirds of the tithes of the parish." + _SC,
        "Some, Lewis wrote, held that the name of the place came from a gathering of the Welsh bards once held here, called Clair, and "
        "they pointed to a tall mound as its meeting place. That mound, called Banc-y-Baily, was also said to be the site of the "
        "castle, but Lewis thought it too small for the whole fortress, and most likely the mount on which its keep had stood." + _SC,
        "## Portreeves and burgesses",
        "The castle has gone, but the borough that grew beside it lived on. St Clears was a borough by prescription, by long custom "
        "rather than by charter, and in Lewis’s day it was governed by three portreeves, a recorder, a town clerk, two common "
        "attorneys, a crier and any number of burgesses." + _SC,
        "Two courts leet were held each year, on the first Monday in May and on the first Monday after Michaelmas, and at the second "
        "the jury chose the portreeves and attorneys from among the burgesses. The portreeves held the courts, cared for the "
        "burgesses’ property and kept their money; the attorneys looked after the corporation’s wharf on the Taf; and the crier "
        "called out at the courts. The corporation had once held its own courts of session, and its gaol had still been standing "
        "about seventy years before Lewis wrote." + _SC,
        "## A little port on the Taf",
        "That wharf mattered, for St Clears was a port. The town stands where the Cynin meets the Taf, whose waters run down past "
        "Laugharne to Carmarthen Bay, and in 1849 the corn and butter of the rich farms around were shipped from here to Bristol, "
        "Cardiff, Bridgwater, Southampton and other ports." + _SC,
        "Two vessels of fifty-five tons were kept busy in that trade, and eight small craft of about twenty-five tons carried coal, "
        "culm and limestone between St Clears and Milford Haven; cheese and bark went out too. A new quay, 150 yards long, had just "
        "been built, and the great South Wales Railway was planned to pass a little north of the town." + _SC,
        "There was no market for food, and yet Tuesday and Friday were called the market days, for on those days the merchants "
        "opened their stores to take in the butter, corn and other goods of the country round." + _SC,
        "## The town in 1849",
        "The town itself was one long street, nearly a mile from end to end, with many good houses; new shops had lately been built "
        "and old houses made fresh. There were 1,167 people in the parish, and beside the old church on the bank of the Cynin stood "
        "two chapels of the Independents and one of the Wesleyan Methodists, each with its Sunday school." + _SC,
        "Lady Mary Osburne of Pencoed, in the parish, gave £8 a year to a schoolmaster to teach a number of children, and by a deed of "
        "1719 she left land for the poor, with ten shillings to the minister for a sermon, preached every year on the Sunday before "
        "the money was shared out on the first Tuesday in March." + _SC,
        "And it was near St Clears, Lewis wrote, that the Rebecca rising first began. Only a few years before his book appeared, the "
        "farmers of this quiet borough of portreeves, quays and Sunday schools had stood at the start of the protest that the town’s "
        "wooden sculpture remembers today." + _SC],
    cy=["## Y priordy ac All Souls",
        "Eglwys Teilo yn aber Cywyn oedd hen sefydliad Cymreig y plwyf; i’r newydd-ddyfodiaid y perthynai’r priordy yn y dref. Pan "
        "ddisgrifiodd Samuel Lewis Sanclêr yn 1849, galwodd ef yn briordy Clwniaidd bychan, i brior a dau fynach, a sefydlwyd cyn "
        "1291 yn gell i St Martin-des-Champs ym Mharis." + _SC,
        "Am ei fod yn perthyn i dŷ dros y môr, fe’i caewyd gyda’r priordai estron eraill dan Harri V, a rhoddodd Harri VI ei diroedd "
        "i Warden a Chymrodyr Coleg All Souls, Rhydychen. Bedwar can mlynedd yn ddiweddarach roedd y coleg yn eu dal o hyd, ynghyd â "
        "dwy ran o dair o ddegwm y plwyf." + _SC,
        "Daliai rhai, meddai Lewis, fod enw’r lle wedi dod o gynulliad o feirdd Cymru a gynhelid yma gynt, o’r enw Clair, a "
        "phwyntient at domen uchel fel man eu cyfarfod. Dywedid hefyd mai’r domen honno, Banc-y-Beili, oedd safle’r castell, ond "
        "credai Lewis ei bod yn rhy fach i’r gaer gyfan, ac mai’r mwnt y safai’r gorthwr arno oedd hi yn ôl pob tebyg." + _SC,
        "## Porthfeiri a bwrdeisiaid",
        "Mae’r castell wedi mynd, ond parhaodd y fwrdeistref a dyfodd wrth ei ymyl. Bwrdeistref drwy arfer oedd Sanclêr, drwy hen "
        "draddodiad yn hytrach na siarter, ac yn nyddiau Lewis fe’i llywodraethid gan dri phorthfaer, cofiadur, clerc y dref, dau "
        "atwrnai cyffredin, crïwr a bwrdeisiaid dirifedi." + _SC,
        "Cynhelid dau lys lît bob blwyddyn, ar ddydd Llun cyntaf Mai ac ar y dydd Llun cyntaf wedi Gŵyl Fihangel, ac yn yr ail "
        "dewisai’r rheithgor y porthfeiri a’r atwrneiod o blith y bwrdeisiaid. Y porthfeiri a gynhaliai’r llysoedd, gan ofalu am "
        "eiddo’r bwrdeisiaid a chadw eu harian; yr atwrneiod a ofalai am gei’r gorfforaeth ar afon Taf; a’r crïwr a gyhoeddai yn y "
        "llysoedd. Bu gan y gorfforaeth ei llysoedd sesiwn ei hun gynt, ac roedd ei charchar yn sefyll o hyd ryw ddeng mlynedd a "
        "thrigain cyn i Lewis ysgrifennu." + _SC,
        "## Porthladd bach ar afon Taf",
        "Roedd y cei hwnnw’n bwysig, oherwydd porthladd oedd Sanclêr. Saif y dref lle cyfarfydd Cynin a Thaf, y mae ei dyfroedd yn "
        "rhedeg heibio Talacharn i Fae Caerfyrddin, ac yn 1849 câi ŷd a menyn y ffermydd bras o amgylch eu cludo oddi yma i Fryste, "
        "Caerdydd, Bridgwater, Southampton a phorthladdoedd eraill." + _SC,
        "Roedd dwy long hanner cant a phum tunnell yn brysur yn y fasnach honno, a chariai wyth llestr bychan o ryw bum tunnell ar "
        "hugain lo, cwlm a chalchfaen rhwng Sanclêr ac Aberdaugleddau; âi caws a rhisgl allan hefyd. Roedd cei newydd, 150 llath o "
        "hyd, newydd ei godi, a’r bwriad oedd i Reilffordd fawr De Cymru basio ychydig i’r gogledd o’r dref." + _SC,
        "Nid oedd marchnad fwyd, ac eto gelwid dydd Mawrth a dydd Gwener yn ddyddiau marchnad, oherwydd ar y dyddiau hynny agorai’r "
        "masnachwyr eu stordai i dderbyn menyn, ŷd a nwyddau eraill y wlad o gwmpas." + _SC,
        "## Y dref yn 1849",
        "Un stryd hir oedd y dref ei hun, bron filltir o un pen i’r llall, gyda llawer o dai da; codwyd siopau newydd yn ddiweddar a "
        "rhoi gwedd newydd ar hen dai. Roedd 1,167 o bobl yn y plwyf, ac wrth ymyl yr hen eglwys ar lan Cynin safai dau gapel yr "
        "Annibynwyr ac un y Methodistiaid Wesleaidd, pob un â’i ysgol Sul." + _SC,
        "Rhoddodd y Fonesig Mary Osburne o Bencoed, yn y plwyf, £8 y flwyddyn i ysgolfeistr i ddysgu nifer o blant, a thrwy weithred "
        "yn 1719 gadawodd dir i’r tlodion, gyda deg swllt i’r gweinidog am bregeth, a draddodid bob blwyddyn ar y Sul cyn rhannu’r "
        "arian ar ddydd Mawrth cyntaf Mawrth." + _SC,
        "Ac ger Sanclêr, meddai Lewis, y dechreuodd helynt Beca gyntaf. Ychydig flynyddoedd yn unig cyn i’w lyfr ymddangos, roedd "
        "ffermwyr y fwrdeistref dawel hon o borthfeiri, ceiau ac ysgolion Sul wedi sefyll ar gychwyn y protest y mae cerflun pren y "
        "dref yn ei gofio heddiw." + _SC],
)

_MG = "[[cite:f3b-lewis-margam]]"
_GM = "[[cite:f3b-gerald-margam]]"
ADD["event:The Abbey Works"] = dict(
    en=["## The monks’ charity",
        "The works today look to a greener future, but the name on its gate looks back more than eight hundred years, to the monks of "
        "Margam. When Gerald of Wales came this way in 1188, he found the abbey, under Conan, its learned and prudent abbot, more "
        "famous for its charity than any other house of its order in Wales." + _GM,
        "In a time of scarcity, when crowds of poor people came every day to its gates, the brothers agreed to send a ship to Bristol "
        "to buy corn for them. Contrary winds held the ship back, and Gerald tells how, on the very day the corn would have run out, a "
        "field near the abbey was found ripe more than a month before harvest, and it fed the monks and the poor until autumn." + _GM,
        "## Gifts of the Welsh lords",
        "The abbey’s lands did not come only from its Norman founder. Samuel Lewis, writing in 1849, found that it was richly endowed "
        "by Caradog ab Iestyn, lord of Afan, and that his grants were confirmed by his sons Morgan, Cadwallon and Maredudd, whose "
        "descendants gave to the monks for generations." + _MG,
        "A charter of Thomas de Avene in 1349 confirmed all that the monks held by the gift of Morgan ap Caradog, of his sons Lleision "
        "and Owain, and of Morgan Cam and his heirs. The old name of the place, Lewis wrote, was Pen-dâr, ‘the oak summit’, from the "
        "great oak wood on the mountain above it, and King John spared the abbey a levy on the Cistercians because of the welcome he "
        "had found there on his way to Ireland." + _MG,
        "## The Mansels and the orangery",
        "When the abbey was closed, its site and lands, with the rights to the river Afan, were bought by Sir Rice Mansel. About 1552 he "
        "built a house partly on the abbey site, with stone taken from the ruins, and it was the chief seat of his family until 1750; "
        "it was pulled down about 1782." + _MG,
        "The chapter house kept its vaulted roof, carried on a single clustered column, until 1799, when the roof fell. In 1787 the "
        "Talbots built a new orangery, 327 feet long, with a Palladian front, for a famous collection of orange, lemon and citron "
        "trees, and in Lewis’s time Christopher Rice Mansel Talbot had lately raised a new mansion at Margam in the Tudor style." + _MG,
        "## Copper before steel",
        "Long before the Abbey Works, the coal of Margam had drawn industry to the shore. Lewis lists first an iron forge set up by "
        "Nathaniel Myers, and then the Tai-bach copper works of the English Copper Company, the oldest company of its kind in the "
        "kingdom, which had been granted its charter in 1691." + _MG,
        "In 1800 the first steam engine used for making copper in Wales was set to work at Tai-bach. By 1849 the copper works gave "
        "work to about 400 people and sent out 1,400 tons of copper a year, tinplate works stood near Aberavon, or Port Talbot, and a "
        "new chapel had been built at Tai-bach in 1827 for the growing families of the works." + _MG,
        "So the steel of the twentieth century grew from older roots on the same shore: monks who fed the poor, Welsh lords who gave "
        "them land, and copper men whose furnaces burned beside the sea where the Abbey Works stands today." + _MG],
    cy=["## Elusen y mynaich",
        "Mae’r gwaith heddiw’n edrych at ddyfodol gwyrddach, ond mae’r enw ar ei glwyd yn edrych yn ôl dros wyth can mlynedd, at "
        "fynaich Margam. Pan ddaeth Gerallt Gymro heibio yn 1188, cafodd yr abaty, dan Cynan, ei abad dysgedig a doeth, yn fwy "
        "enwog am ei elusen nag unrhyw dŷ arall o’i urdd yng Nghymru." + _GM,
        "Mewn cyfnod o brinder, pan ddeuai tyrfaoedd o dlodion bob dydd at ei byrth, cytunodd y brodyr i anfon llong i Fryste i "
        "brynu ŷd iddynt. Daliodd gwyntoedd croes y llong yn ôl, ac mae Gerallt yn adrodd sut, ar yr union ddydd y byddai’r ŷd wedi "
        "darfod, y cafwyd cae ger yr abaty yn aeddfed fis a mwy cyn y cynhaeaf, a bwydodd hwnnw’r mynaich a’r tlodion hyd yr hydref." + _GM,
        "## Rhoddion arglwyddi Cymru",
        "Nid gan ei sylfaenydd Normanaidd yn unig y daeth tiroedd yr abaty. Canfu Samuel Lewis, yn ysgrifennu yn 1849, iddo gael ei "
        "waddoli’n hael gan Garadog ab Iestyn, arglwydd Afan, ac i’w roddion gael eu cadarnhau gan ei feibion Morgan, Cadwallon a "
        "Maredudd, y bu eu disgynyddion yn rhoi i’r mynaich am genedlaethau." + _MG,
        "Cadarnhaodd siarter Thomas de Avene yn 1349 y cyfan a ddaliai’r mynaich drwy rodd Morgan ap Caradog, ei feibion Lleision ac "
        "Owain, a Morgan Cam a’i etifeddion. Hen enw’r lle, meddai Lewis, oedd Pen-dâr, o’r goedwig dderw fawr ar y mynydd uwch ei "
        "ben, ac arbedodd y Brenin John yr abaty rhag treth ar y Sistersiaid oherwydd y croeso a gawsai yno ar ei ffordd i Iwerddon." + _MG,
        "## Y Manseliaid a’r orendy",
        "Pan gaewyd yr abaty, prynwyd ei safle a’i diroedd, gyda’r hawliau ar afon Afan, gan Syr Rice Mansel. Tua 1552 cododd dŷ yn "
        "rhannol ar safle’r abaty, o gerrig a gymerwyd o’r adfeilion, a hwnnw fu prif gartref ei deulu hyd 1750; fe’i tynnwyd i lawr "
        "tua 1782." + _MG,
        "Cadwodd y cabidyldy ei do cromennog, a ddaliwyd gan un golofn glwstwr, hyd 1799, pan syrthiodd y to. Yn 1787 cododd y "
        "Talbotiaid orendy newydd, 327 troedfedd o hyd, â ffryntiad Paladaidd, i gasgliad enwog o goed oren, lemwn a sitron, ac yn "
        "nyddiau Lewis roedd Christopher Rice Mansel Talbot newydd godi plasty newydd ym Margam yn null y Tuduriaid." + _MG,
        "## Copr cyn dur",
        "Ymhell cyn Gwaith yr Abaty, roedd glo Margam wedi denu diwydiant i’r glannau. Mae Lewis yn enwi’n gyntaf efail haearn a "
        "sefydlwyd gan Nathaniel Myers, ac yna waith copr Tai-bach y English Copper Company, y cwmni hynaf o’i fath yn y deyrnas, a "
        "gafodd ei siarter yn 1691." + _MG,
        "Yn 1800 rhoddwyd yr injan stêm gyntaf a ddefnyddiwyd i wneud copr yng Nghymru ar waith yn Nhai-bach. Erbyn 1849 rhoddai’r "
        "gwaith copr waith i ryw 400 o bobl ac anfon 1,400 tunnell o gopr allan bob blwyddyn, safai gwaith tun ger Aberafan, neu "
        "Port Talbot, ac roedd capel newydd wedi’i godi yn Nhai-bach yn 1827 i deuluoedd cynyddol y gwaith." + _MG,
        "Felly tyfodd dur yr ugeinfed ganrif o wreiddiau hŷn ar yr un glannau: mynaich a fwydai’r tlodion, arglwyddi Cymreig a "
        "roddodd dir iddynt, a gweithwyr copr y llosgai eu ffwrneisi ger y môr lle saif Gwaith yr Abaty heddiw." + _MG],
)

_c("f3b-tcd-commons", ("Trinity College Dublin", "Coleg y Drindod Dulyn"), "IE TCD MS 50 f.78v and f.123r, the Ricemarch Psalter",
   ("Trinity College Dublin Library, Digital Collections Department (Wikimedia Commons)", "Llyfrgell Coleg y Drindod Dulyn, Adran Casgliadau Digidol (Wikimedia Commons)"),
   ("High-resolution photographs of leaves of the Ricemarch Psalter (MS 50, made about 1079), taken in 2025 and shared by Trinity College Dublin’s Digital Collections Department on 19–20 November 2026 under CC BY 4.0; doi 10.48495/2801pk516.",
    "Lluniau manwl o ddalennau Sallwyr Rhygyfarch (MS 50, a wnaed tua 1079), a dynnwyd yn 2025 ac a rannwyd gan Adran Casgliadau Digidol Coleg y Drindod Dulyn ar 19–20 Tachwedd 2026 dan CC BY 4.0; doi 10.48495/2801pk516."),
   "https://commons.wikimedia.org/wiki/File:IE_TCD_MS_50_f.78v.jpg")
_c("nlw-normans-2026", ("National Library of Wales", "Llyfrgell Genedlaethol Cymru"), "Normans: The Welsh Perspective, exhibition, 21 November 2026 – 20 March 2027",
   ("National Library of Wales, Aberystwyth", "Llyfrgell Genedlaethol Cymru, Aberystwyth"),
   ("Three manuscripts made in the Llanbadarn Fawr scriptorium, reunited for the first time in almost a thousand years: the Ricemarch Psalter (Trinity College Dublin), Augustine’s De Trinitate (Corpus Christi College, Cambridge) and Macrobius’s Commentarii in Somnium Scipionis (British Library); shown with Vitae Sanctorum Wallensium, holding Rhygyfarch ap Sulien’s Life of St David (British Library), and the Book of Taliesin.",
    "Tair llawysgrif a wnaed yn ysgriptoriwm Llanbadarn Fawr, ynghyd eto am y tro cyntaf ers bron i fil o flynyddoedd: Sallwyr Rhygyfarch (Coleg y Drindod Dulyn), De Trinitate Awstin (Coleg Corpus Christi, Caergrawnt) a Commentarii in Somnium Scipionis Macrobius (y Llyfrgell Brydeinig); gyda Vitae Sanctorum Wallensium, sy’n cynnwys Buchedd Dewi gan Rygyfarch ap Sulien (y Llyfrgell Brydeinig), a Llyfr Taliesin."),
   "https://www.library.wales/visit/things-to-do/exhibitions/normans-the-welsh-perspective")
_SU = "[[cite:f3b-lloyd2-sulien]]"
ADD["event:The Ricemarch Psalter"] = dict(
    en=["## Sulien, the teacher",
        "Lawlor’s edition brought the book before scholars, but the book itself was the fruit of one man’s teaching: Sulien, the "
        "father of its makers. J. E. Lloyd saw in him the man who carried on at St Davids the tradition of learning that Asser had "
        "stood for in an earlier age. He was the last but one of the independent bishops of St Davids, and the books written under his "
        "guidance bear out all that the chronicle says of his fame as a teacher." + _SU,
        "Sulien was born at Llanbadarn Fawr. After study in the schools of Wales he set sail for Ireland, but contrary winds drove him "
        "to Scotland, where he studied for five years, before he reached Ireland at last and stayed there for many more." + _SU,
        "He came home to Ceredigion and won great renown as a teacher. Four sons were born to him, Rhygyfarch the Wise, Arthen, "
        "Daniel and Ieuan, and their education was his special care. Twice he was called to be bishop of St Davids, from 1072 or 1073 "
        "to 1078 and again from 1080 to 1085, and he died on 1 January 1091, aged eighty, with the highest name for wisdom." + _SU,
        "## Rhygyfarch the Wise",
        "Of the four sons, Rhygyfarch, whose verses close the psalter, became the most famous. He had no teacher but his father, and "
        "yet he won wide renown as a man of learning, and he died in 1099, aged only forty-two." + _SU,
        "The Life of St David that bears his name, Ricemarchus, came from the same school at Llanbadarn. Another poem of his, kept in "
        "a manuscript now in the British Library, mourns the troubles that came upon the Welsh of Deheubarth after the Normans broke "
        "into the south in 1093: it is the Lament that Lawlor printed beside the psalter." + _SU,
        "## The family after them",
        "The learning of Sulien’s house lasted long after the psalter was made. Daniel became archdeacon of Powys and for many years, "
        "held in honour by all, he was the peacemaker between Gwynedd and Powys. The clergy of St Davids counted him among the men of "
        "learning and character fit to be their bishop, and he died at the end of 1127." + _SU,
        "Rhygyfarch’s son, named Sulien after his grandfather, was left an orphan when young and brought up by the clergy of "
        "Llanbadarn. He too loved learning, and he was much sought after as a peacemaker and a judge; he died on 22 September 1147." + _SU,
        "Henry ab Arthen, ‘the foremost scholar in Wales in his time’, who died in 1163, was surely Arthen’s son, and in the same year "
        "Daniel’s son Cydifor died archdeacon of Cardigan, so that the family kept its tie with Ceredigion to the end." + _SU,
        "For nearly a century, then, one family carried the name of Llanbadarn through Wales, and the little book in Dublin is the "
        "finest thing it left: a psalter made by a great teacher’s pupils, his own sons, in the church of Padarn." + _SU,
        "## Home to Wales Again",
        "That little book has now come home. On 21 November 2026 the National Library of Wales in Aberystwyth, a short walk from Llanbadarn Fawr, opened the exhibition ‘Normans: The Welsh Perspective’, and Trinity College Dublin lent the psalter for it. For the first time in almost a thousand years, three books from the Llanbadarn school lie side by side: the psalter itself, Ieuan’s copy of Augustine’s De Trinitate, lent by Corpus Christi College, Cambridge, and a copy of Macrobius’s commentary on the Dream of Scipio, lent by the British Library.[[cite:te2711t-tcd]]",
        "Together they show how wide the learning of Padarn’s church was in the years after 1066: the psalms that were sung there every day, the deep thought of Augustine on the Trinity, and the old learning of Rome, read and copied on the coast of Ceredigion while the Normans were pressing on the borders. Beside them lies the British Library’s book of the Lives of the Welsh saints, which holds Rhygyfarch’s own Life of Saint David, and the Book of Taliesin from the Library’s own treasures. The exhibition is open until 20 March 2027.[[cite:nlw-normans-2026]]",
        "!! leaf78",
        "In the same week Trinity’s Digital Collections team shared new photographs of the psalter, taken in 2025, under a free licence, so that anyone can now look closely at Ieuan’s painted beasts and the even hand of Ithael, leaf by leaf, wherever they are.[[cite:f3b-tcd-commons]]"],
    cy=["## Sulien, yr athro",
        "Daeth argraffiad Lawlor â’r llyfr gerbron ysgolheigion, ond ffrwyth dysgeidiaeth un gŵr oedd y llyfr ei hun: Sulien, tad "
        "ei wneuthurwyr. Gwelai J. E. Lloyd ynddo’r gŵr a gariodd ymlaen yn Nhyddewi y traddodiad dysg a gynrychiolwyd gan Asser "
        "mewn oes gynharach. Ef oedd yr olaf ond un o esgobion annibynnol Tyddewi, ac mae’r llyfrau a ysgrifennwyd dan ei arweiniad "
        "yn cadarnhau’r cyfan a ddywed y cronicl am ei fri fel athro." + _SU,
        "Ganed Sulien yn Llanbadarn Fawr. Wedi astudio yn ysgolion Cymru hwyliodd am Iwerddon, ond gyrrodd gwyntoedd croes ef i’r "
        "Alban, lle bu’n astudio am bum mlynedd, cyn iddo gyrraedd Iwerddon o’r diwedd ac aros yno am lawer blwyddyn eto." + _SU,
        "Daeth adref i Geredigion ac ennill bri mawr fel athro. Ganed iddo bedwar mab, Rhygyfarch Ddoeth, Arthen, Daniel ac Ieuan, "
        "a’u haddysg oedd ei ofal arbennig. Ddwywaith y galwyd ef yn esgob Tyddewi, o 1072 neu 1073 hyd 1078 ac eto o 1080 hyd 1085, "
        "a bu farw ar 1 Ionawr 1091, yn wyth deg oed, â’r enw uchaf am ddoethineb." + _SU,
        "## Rhygyfarch Ddoeth",
        "O’r pedwar mab, Rhygyfarch, y mae ei benillion yn cloi’r sallwyr, a ddaeth yn enwocaf. Nid oedd ganddo athro ond ei dad, ac "
        "eto enillodd fri eang fel gŵr dysgedig, a bu farw yn 1099, yn ddim ond dwy a deugain oed." + _SU,
        "O’r un ysgol yn Llanbadarn y daeth Buchedd Dewi sy’n dwyn ei enw, Ricemarchus. Mae cerdd arall o’i eiddo, a gedwir mewn "
        "llawysgrif sydd bellach yn y Llyfrgell Brydeinig, yn galaru am y gofidiau a ddaeth ar Gymry Deheubarth wedi i’r Normaniaid "
        "dorri i mewn i’r de yn 1093: dyma’r Alarnad a argraffodd Lawlor wrth ochr y sallwyr." + _SU,
        "## Y teulu ar eu hôl",
        "Parhaodd dysg tŷ Sulien ymhell wedi gwneud y sallwyr. Daeth Daniel yn archddiacon Powys ac am flynyddoedd lawer, yn uchel ei "
        "barch gan bawb, ef oedd y cymodwr rhwng Gwynedd a Phowys. Cyfrifai clerigwyr Tyddewi ef ymhlith y gwŷr dysgedig a "
        "chymeriadol a oedd yn deilwng o fod yn esgob iddynt, a bu farw ddiwedd 1127." + _SU,
        "Gadawyd mab Rhygyfarch, a enwyd yn Sulien ar ôl ei daid, yn amddifad yn ifanc, a’i fagu gan glerigwyr Llanbadarn. Carai yntau "
        "ddysg, a mawr oedd y galw amdano fel cymodwr a barnwr; bu farw ar 22 Medi 1147." + _SU,
        "Mab Arthen, yn sicr, oedd Henry ab Arthen, ‘ysgolhaig pennaf Cymru yn ei ddydd’, a fu farw yn 1163, ac yn yr un flwyddyn bu "
        "farw Cydifor ap Daniel yn archddiacon Ceredigion, fel y cadwodd y teulu ei gysylltiad â Cheredigion hyd y diwedd." + _SU,
        "Am bron ganrif, felly, cariodd un teulu enw Llanbadarn drwy Gymru, a’r llyfr bach yn Nulyn yw’r peth gorau a adawodd: "
        "sallwyr a wnaed gan ddisgyblion athro mawr, ei feibion ei hun, yn eglwys Padarn." + _SU,
        "## Adref i Gymru Eto",
        "Mae’r llyfr bach hwnnw bellach wedi dod adref. Ar 21 Tachwedd 2026 agorodd Llyfrgell Genedlaethol Cymru yn Aberystwyth, dafliad carreg o Lanbadarn Fawr, yr arddangosfa ‘Normaniaid: Safbwynt y Cymry’, a benthycodd Coleg y Drindod, Dulyn, y sallwyr iddi. Am y tro cyntaf ers bron i fil o flynyddoedd mae tri llyfr o ysgol Llanbadarn ochr yn ochr: y sallwyr ei hun, copi Ieuan o De Trinitate Awstin, a fenthycwyd gan Goleg Corpus Christi, Caergrawnt, a chopi o sylwebaeth Macrobius ar Freuddwyd Scipio, a fenthycwyd gan y Llyfrgell Brydeinig.[[cite:te2711t-tcd]]",
        "Gyda’i gilydd maent yn dangos mor eang oedd dysg eglwys Padarn yn y blynyddoedd wedi 1066: y salmau a genid yno bob dydd, meddwl dwfn Awstin am y Drindod, a hen ddysg Rhufain, wedi’u darllen a’u copïo ar arfordir Ceredigion tra oedd y Normaniaid yn pwyso ar y gororau. Wrth eu hochr mae llyfr Bucheddau’r saint Cymreig o’r Llyfrgell Brydeinig, sy’n cynnwys Buchedd Dewi gan Rygyfarch ei hun, a Llyfr Taliesin o drysorau’r Llyfrgell ei hun. Mae’r arddangosfa ar agor hyd 20 Mawrth 2027.[[cite:nlw-normans-2026]]",
        "!! leaf78",
        "Yn yr un wythnos rhannodd tîm Casgliadau Digidol y Drindod luniau newydd o’r sallwyr, a dynnwyd yn 2025, dan drwydded rydd, fel y gall unrhyw un bellach edrych yn fanwl ar fwystfilod paentiedig Ieuan a llaw wastad Ithael, ddalen wrth ddalen, ble bynnag y bônt.[[cite:f3b-tcd-commons]]"],
)

_TN = "[[cite:f3b-lewis-tenby]]"
ADD["event:Escape from Tenby"] = dict(
    en=["## The mayor of 1471",
        "Of all the people of Tenby who made its name, few did the town a greater service than the mayor who sheltered the young "
        "Harri. Samuel Lewis, writing in 1849, says that Harri and his uncle, brought from Pembroke by Dafydd ap Thomas, a brother of "
        "Sir Rhys ap Thomas, ‘received due attention from the mayor of the town’ before they took ship for Brittany." + _TN,
        "The mayor was Griffith White, of a family of Tenby merchants. When Harri had become king, Lewis wrote, he did not forget him: "
        "in reward for his service he granted White a lease of all the crown lands round the town." + _TN,
        "## The Whites in St Mary’s",
        "The family is remembered in stone in St Mary’s church. The tombs of the brothers John and Thomas White, eminent merchants of "
        "the town, are richly carved, each with the figure of the dead man in the dress of his day, and with figures of others of the "
        "family, Griffith White among them, set around him." + _TN,
        "St Mary’s itself was a church Harri would have known. It was rebuilt about 1250 by Warren de Mountchensy, earl of Pembroke, "
        "with a square embattled tower and a spire 152 feet high that can be seen far out at sea, and Lewis judged it richer in "
        "monuments than any other church in South Wales except the two cathedrals. Over its west door, in letters of the 13th or 14th "
        "century, are the words Benedictus Dominus in Domis Suis, ‘Blessed be the Lord in his houses’." + _TN,
        "## The princes at Tenby",
        "The town Harri hid in had been fought over long before his day by the princes of Deheubarth. In 1151 Cadell ap Gruffudd was "
        "set upon by a party from Tenby and left for dead, but he lived and was healed of his wounds." + "[[cite:f3b-lloyd2-tenby]]",
        "Two years later his young brothers Maredudd and Rhys, by then the leaders of all the men of the south, took Tenby, seizing its "
        "gates in a night attack. J. E. Lloyd called it a deed of daring, and he thought it may have been the night alarm that Gerald "
        "of Wales, then a boy at Manorbier five miles away, never forgot." + "[[cite:f3b-lloyd2-tenby]]",
        "In 1260 Llywelyn ap Gruffudd, prince of Wales, rode west with his horsemen while his army lay before Builth, and burnt the "
        "town of Tenby." + "[[cite:f3b-lloyd2-builth]]",
        "## Walls for a queen",
        "The walls that Jasper had strengthened in 1457 were called on again a century after Harri’s escape. When Spain’s Armada "
        "threatened in the reign of Elizabeth I, the bishop of St Davids and the chief men of the county asked for Tenby’s defences "
        "to be inspected, and the walls were restored by order of the queen. Her initials, with the date 1588, could still be seen "
        "in Lewis’s day." + _TN,
        "So the town that hid a hunted boy in 1471 stood guard, a hundred years later, for a Tudor queen on the throne that boy had "
        "won." + _TN],
    cy=["## Maer 1471",
        "O holl bobl Dinbych-y-pysgod a wnaeth enw i’r dref, ychydig a wnaeth gymwynas fwy iddi na’r maer a lochesodd y Harri ifanc. "
        "Mae Samuel Lewis, yn ysgrifennu yn 1849, yn adrodd i Harri a’i ewythr, a ddygwyd o Benfro gan Ddafydd ap Tomas, brawd Syr "
        "Rhys ap Tomas, gael ‘sylw dyladwy gan faer y dref’ cyn mynd ar long am Lydaw." + _TN,
        "Y maer oedd Griffith White, o deulu o fasnachwyr Dinbych-y-pysgod. Wedi i Harri ddod yn frenin, meddai Lewis, ni anghofiodd "
        "ef: yn wobr am ei wasanaeth rhoddodd i White brydles ar holl diroedd y goron o gwmpas y dref." + _TN,
        "## Y Whites yn eglwys y Santes Fair",
        "Cofir y teulu mewn carreg yn eglwys y Santes Fair. Mae beddau’r brodyr John a Thomas White, masnachwyr amlwg yn y dref, "
        "wedi’u cerfio’n gyfoethog, pob un â delw’r ymadawedig yng ngwisg ei oes, a ffigurau o’r teulu, Griffith White yn eu plith, "
        "o’i amgylch." + _TN,
        "Roedd y Santes Fair ei hun yn eglwys y byddai Harri’n ei hadnabod. Fe’i hailgodwyd tua 1250 gan Warren de Mountchensy, iarll "
        "Penfro, gyda thŵr sgwâr bylchog a meindwr 152 troedfedd o uchder sydd i’w weld ymhell allan ar y môr, a barnai Lewis ei bod "
        "yn gyfoethocach mewn cofebau nag unrhyw eglwys arall yn Ne Cymru ac eithrio’r ddwy eglwys gadeiriol. Uwchben ei drws "
        "gorllewinol, mewn llythrennau o’r 13eg neu’r 14eg ganrif, mae’r geiriau Benedictus Dominus in Domis Suis, ‘Bendigedig "
        "fyddo’r Arglwydd yn ei dai’." + _TN,
        "## Y tywysogion yn Ninbych-y-pysgod",
        "Bu ymladd am y dref y cuddiodd Harri ynddi ymhell cyn ei ddyddiau ef, gan dywysogion Deheubarth. Yn 1151 ymosodwyd ar Gadell "
        "ap Gruffudd gan fintai o Ddinbych-y-pysgod a’i adael yn farw, ond bu fyw a gwella o’i glwyfau." + "[[cite:f3b-lloyd2-tenby]]",
        "Ddwy flynedd yn ddiweddarach cipiodd ei frodyr ifanc Maredudd a Rhys, arweinwyr holl wŷr y de erbyn hynny, Ddinbych-y-pysgod, "
        "gan feddiannu ei phyrth mewn cyrch nos. Gweithred feiddgar oedd hi yn ôl J. E. Lloyd, a thybiai efallai mai dyma’r braw yn y "
        "nos na anghofiodd Gerallt Gymro byth, ac yntau’n fachgen ym Maenorbŷr bum milltir i ffwrdd." + "[[cite:f3b-lloyd2-tenby]]",
        "Yn 1260 marchogodd Llywelyn ap Gruffudd, tywysog Cymru, tua’r gorllewin gyda’i farchogion tra oedd ei fyddin yn gwarchae ar "
        "Lanfair-ym-Muallt, a llosgi tref Dinbych-y-pysgod." + "[[cite:f3b-lloyd2-builth]]",
        "## Muriau i frenhines",
        "Galwyd ar y muriau a gryfhaodd Siasbar yn 1457 unwaith eto ganrif wedi dihangfa Harri. Pan fygythiai Armada Sbaen yn nheyrnasiad "
        "Elisabeth I, gofynnodd esgob Tyddewi a phrif wŷr y sir am archwilio amddiffynfeydd Dinbych-y-pysgod, ac adferwyd y muriau ar "
        "orchymyn y frenhines. Roedd ei llythrennau, gyda’r dyddiad 1588, i’w gweld o hyd yn nyddiau Lewis." + _TN,
        "Felly safodd y dref a guddiodd fachgen ar ffo yn 1471 yn wyliadwrus, ganrif yn ddiweddarach, dros frenhines o Duduriaid ar yr "
        "orsedd a enillodd y bachgen hwnnw." + _TN],
)

ADD["event:Gerald’s journey"] = dict(
    en=["## Radnor, Ash Wednesday",
        "Gerald’s long life ended at St Davids, but the book of 1188 begins at Radnor, on Ash Wednesday. There Archbishop Baldwin, "
        "with Ranulf de Glanvill, the king’s justiciar, met the Lord Rhys and many nobles of those parts, and his sermon on the "
        "Crusade was explained to the Welsh by an interpreter." + "[[cite:f3b-gerald-radnor]]",
        "Gerald, pressed by the king’s promises and by the urging of the archbishop and the justiciar, rose first, fell at Baldwin’s "
        "feet and took the sign of the cross. Peter, bishop of St Davids, followed him, and then Einion, son of Einion Clud, prince of "
        "Elfael, who rose and said to Rhys, whose daughter he had married: ‘My father and lord! with your permission I hasten to "
        "revenge the injury offered to the great father of all.’ That same evening Maelgwn, son of Cadwallon, prince of Maelienydd, "
        "took the cross too, though his friends wept to see it." + "[[cite:f3b-gerald-radnor]]",
        "## With Rhys and his sons",
        "From Radnor the road led south and west to the far end of Wales. At St Davids the archbishop said Mass early one morning "
        "before the high altar, left Gerald to preach to the people, and hurried on through Cemais to meet the Lord Rhys at "
        "Cardigan." + "[[cite:f3b-gerald-ceredigion]]",
        "Riding on from Strata Florida, they were met at the edge of a wood by Rhys’s son Cynwrig and a band of light-armed young men. "
        "Gerald drew him with care: fair, with curling hair, tall and handsome, dressed in the way of his country in only a thin cloak "
        "and shirt, his legs and feet bare to the thorns and thistles, ‘a man, not adorned by art, but nature’. From there they passed "
        "Llanddewi Brefi, the church of David on the hill that had risen beneath his feet as he preached." + "[[cite:f3b-gerald-ceredigion]]",
        "## A circle through Wales",
        "After the north and the crossing of the Dee, the travellers turned south through Shrewsbury, Wenlock, Ludlow and Leominster, "
        "leaving the lands of Maelienydd and Elfael on their right hand, and came back to Hereford: ‘thus (describing as it were a "
        "circle) we came to the same point from which we had commenced this laborious journey through Wales’." + "[[cite:f3b-gerald-circle]]",
        "On that long road, Gerald reckoned, about three thousand men took the cross, ‘well skilled in the use of arrows and lances, "
        "and versed in military matters’. The Crusade was slow to set out, but the journey gave Wales something more lasting than an "
        "army: a book in which a proud son of Manorbier set down his country and its people as he saw them in the spring of 1188." + "[[cite:f3b-gerald-circle]]"],
    cy=["## Maesyfed, Dydd Mercher y Lludw",
        "Yn Nhyddewi y daeth bywyd hir Gerallt i ben, ond ym Maesyfed, ar Ddydd Mercher y Lludw, y mae llyfr 1188 yn dechrau. Yno "
        "cyfarfu’r Archesgob Baldwin, gyda Ranulf de Glanvill, ustus y brenin, â’r Arglwydd Rhys a llawer o uchelwyr y parthau hynny, "
        "ac esboniwyd ei bregeth ar y Groesgad i’r Cymry gan gyfieithydd." + "[[cite:f3b-gerald-radnor]]",
        "Cododd Gerallt yn gyntaf, ar anogaeth addewidion y brenin a’r archesgob a’r ustus, syrthio wrth draed Baldwin a chymryd "
        "arwydd y groes. Dilynwyd ef gan Pedr, esgob Tyddewi, ac yna gan Einion ab Einion Clud, tywysog Elfael, a gododd a dweud "
        "wrth Rys, yr oedd wedi priodi ei ferch: ‘Fy nhad a’m harglwydd! gyda’th ganiatâd brysiaf i ddial y cam a wnaed i dad mawr "
        "pawb.’ Yr un noson cymerodd Maelgwn ap Cadwallon, tywysog Maelienydd, y groes hefyd, er i’w gyfeillion wylo o’i weld." + "[[cite:f3b-gerald-radnor]]",
        "## Gyda Rhys a’i feibion",
        "O Faesyfed arweiniai’r ffordd tua’r de a’r gorllewin i ben pellaf Cymru. Yn Nhyddewi dywedodd yr archesgob offeren yn gynnar "
        "un bore o flaen yr allor fawr, gadael Gerallt i bregethu i’r bobl, a brysio ymlaen drwy Gemais i gyfarfod â’r Arglwydd Rhys "
        "yn Aberteifi." + "[[cite:f3b-gerald-ceredigion]]",
        "Wrth farchogaeth ymlaen o Ystrad Fflur, fe’u cyfarfuwyd ar gwr coedwig gan Gynwrig ap Rhys a mintai o lanciau ysgafn eu "
        "harfau. Darluniodd Gerallt ef yn ofalus: pryd golau, gwallt cyrliog, tal a golygus, wedi’i wisgo yn ôl arfer ei wlad mewn "
        "mantell denau a chrys yn unig, ei goesau a’i draed yn noeth i’r drain a’r ysgall, ‘gŵr wedi’i harddu nid gan gelfyddyd ond "
        "gan natur’. Oddi yno aethant heibio Llanddewi Brefi, eglwys Dewi ar y bryn a gododd dan ei draed wrth iddo bregethu." + "[[cite:f3b-gerald-ceredigion]]",
        "## Cylch drwy Gymru",
        "Wedi’r gogledd a chroesi afon Dyfrdwy, trodd y teithwyr tua’r de drwy’r Amwythig, Wenlock, Llwydlo a Llanllieni, gan adael "
        "tiroedd Maelienydd ac Elfael ar eu llaw dde, a dod yn ôl i Henffordd: ‘felly (fel petaem yn tynnu cylch) daethom i’r un man "
        "ag y dechreuasom y daith lafurus hon drwy Gymru’." + "[[cite:f3b-gerald-circle]]",
        "Ar y ffordd hir honno, yn ôl cyfrif Gerallt, cymerodd tua thair mil o wŷr y groes, ‘yn fedrus yn nefnydd saethau a "
        "gwaywffyn, ac yn gyfarwydd â materion milwrol’. Bu’r Groesgad yn araf yn cychwyn, ond rhoddodd y daith i Gymru rywbeth mwy "
        "parhaol na byddin: llyfr lle cofnododd mab balch o Faenorbŷr ei wlad a’i phobl fel y gwelodd hwy yng ngwanwyn 1188." + "[[cite:f3b-gerald-circle]]"],
)

_PD = "[[cite:f3b-lewis-pembroke]]"
ADD["event:Pembroke Dock"] = dict(
    en=["## The yard in 1849",
        "From the bridge above the Haven the old yard can still be traced by its walls, and in 1849 Samuel Lewis described it in full "
        "work. The dockyard covered eighty acres inside a lofty stone wall, with offices, houses for its chief officers, and a fort "
        "mounting twenty-three long 24-pounder guns." + _PD,
        "It had thirteen slips for building ships, some of them large enough for first-rates, the greatest ships of the line, and a "
        "dock that could take the largest class of vessel. There was a smithery, a great pond where elm timber lay soaking, and a "
        "steam engine that pumped out the dock and drove a saw-mill. ‘Some of the finest ships in the navy’, Lewis wrote, ‘have been "
        "launched here.’" + _PD,
        "## Pater, the new town",
        "Around the yard a new town had grown up. Lewis called it Pembroke Dock, ‘sometimes called Pater, or Paterchurch’, a "
        "flourishing and busy place of several streets of neat, well-built houses, with good shops and a handsome covered market." + _PD,
        "The new barracks, built under Captain Farris of the Royal Engineers, formed an eight-sided ring round more than 6,000 square "
        "yards, guarded by bastions, a wide, deep ditch and loopholes for muskets." + _PD,
        "## The packet for Ireland",
        "The yard also made Pembroke Dock a gateway to Ireland. The Irish packet boats had been moved there from Milford, and a fine "
        "jetty was built for them at Hobbs Point, a few hundred yards east of the yard, with new roads to the Carmarthen road and a "
        "large hotel built by the government." + _PD,
        "Steamers ran to Haverfordwest, Milford, Tenby and Bristol, and the great South Wales Railway was to bring a branch line of "
        "nineteen and a half miles to the town. The fishing hamlet of Paterchurch had become, in a single lifetime, a naval town with "
        "a road, a railway and a sea-lane to the wider world." + _PD,
        "Lewis believed it might one day be one of the greatest naval arsenals in the kingdom, and its slips went on launching ships "
        "for the Navy until 1922, four years before the yard closed." + "[[cite:t10t4-lewis-pembroke,g03-rmg-pdock]]"],
    cy=["## Yr iard yn 1849",
        "O’r bont uwchben yr Aber gellir olrhain yr hen iard wrth ei muriau o hyd, ac yn 1849 disgrifiodd Samuel Lewis hi yn ei "
        "llawn waith. Roedd yr iard longau’n cwmpasu pedwar ugain erw o fewn mur cerrig uchel, gyda swyddfeydd, tai i’w phrif "
        "swyddogion, a chaer â thri gwn hir ar hugain 24-pwys." + _PD,
        "Roedd ganddi dair llithrfa ar ddeg i adeiladu llongau, rhai’n ddigon mawr i longau’r radd flaenaf, llongau mwyaf y llinell, "
        "a doc a allai dderbyn y dosbarth mwyaf o long. Roedd yno efail, pwll mawr lle gorweddai coed llwyfen yn mwydo, ac injan stêm "
        "a bwmpiai’r doc yn wag a gyrru melin lifio. ‘Lansiwyd rhai o longau gorau’r llynges’, meddai Lewis, ‘yma.’" + _PD,
        "## Pater, y dref newydd",
        "O gwmpas yr iard roedd tref newydd wedi tyfu. Galwodd Lewis hi’n Ddoc Penfro, ‘a elwir weithiau’n Pater, neu Paterchurch’, "
        "lle llewyrchus a phrysur o sawl stryd o dai taclus wedi’u hadeiladu’n dda, gyda siopau da a marchnad dan do hardd." + _PD,
        "Ffurfiai’r barics newydd, a godwyd dan Gapten Farris o’r Peirianwyr Brenhinol, gylch wythochrog o gwmpas dros 6,000 llathen "
        "sgwâr, wedi’i warchod gan fastiynau, ffos lydan ddofn a thyllau i fysgedi." + _PD,
        "## Y paced i Iwerddon",
        "Gwnaeth yr iard Ddoc Penfro hefyd yn borth i Iwerddon. Symudwyd cychod y paced i Iwerddon yno o Aberdaugleddau, a chodwyd "
        "glanfa wych iddynt ym Mhwynt Hobbs, ychydig gannoedd o lathenni i’r dwyrain o’r iard, gyda ffyrdd newydd at ffordd "
        "Caerfyrddin a gwesty mawr a godwyd gan y llywodraeth." + _PD,
        "Rhedai agerlongau i Hwlffordd, Aberdaugleddau, Dinbych-y-pysgod a Bryste, a byddai Rheilffordd fawr De Cymru yn dod â "
        "changen o bedair milltir ar bymtheg a hanner i’r dref. Roedd pentref pysgota Paterchurch wedi dod, o fewn un oes, yn dref y "
        "llynges gyda ffordd, rheilffordd a llwybr môr i’r byd mawr." + _PD,
        "Credai Lewis y gallai fod un dydd ymhlith arsenalau llyngesol mwyaf y deyrnas, a pharhaodd ei llithrfeydd i lansio llongau i’r "
        "Llynges hyd 1922, bedair blynedd cyn i’r iard gau." + "[[cite:t10t4-lewis-pembroke,g03-rmg-pdock]]"],
)

ADD["event:Newport and Rebecca"] = dict(
    en=["## Zephaniah Williams of Blaina",
        "Of the three leaders, Zephaniah Williams was the man of the hills. Born at Argoed in Bedwellty, he became a master collier at "
        "Blaina and kept the Royal Oak Inn there, and the local Working Men’s Association met at his house." + "[[cite:g76-dwb-zephaniah]]",
        "On the night of 3 November 1839 he led the men who gathered near Nant-y-glo. Like Frost and Jones he was sent across the "
        "world, and in Tasmania he found coal and in time made a considerable fortune. His wife Joan and daughter Rhoda joined him in "
        "1854, and he died at Launceston on 8 May 1874." + "[[cite:b3i-dwb-zephaniah]]",
        "## Frost of the Royal Oak",
        "John Frost had begun life at another Royal Oak, his parents’ inn at Newport, where he was born on 25 May 1784. He was "
        "apprenticed to his grandfather as a bootmaker, opened his own business in the town about 1806, and rose through the life of "
        "Newport to be a councillor, a magistrate and its mayor." + "[[cite:pi-frost-dwb]]",
        "He reached Van Diemen’s Land on 30 June 1840. After his full pardon he came home in July 1856 and settled at Stapleton, near "
        "Bristol, where he wrote of what he had seen. The innkeeper’s son and the collier of Blaina had both paid dearly for asking "
        "that every man should have the vote, a right that Wales and Britain would one day win." + "[[cite:pi-frost-dwb]]"],
    cy=["## Zephaniah Williams o’r Blaenau",
        "O’r tri arweinydd, Zephaniah Williams oedd gŵr y bryniau. Wedi’i eni yn Argoed ym Medwellte, daeth yn feistr-löwr yn y "
        "Blaenau a chadw tafarn y Royal Oak yno, a chyfarfu Cymdeithas y Gweithwyr leol yn ei dŷ." + "[[cite:g76-dwb-zephaniah]]",
        "Ar noson 3 Tachwedd 1839 arweiniodd y dynion a ymgasglodd ger Nant-y-glo. Fel Frost a Jones fe’i hanfonwyd i ben draw’r "
        "byd, ac yn Tasmania darganfu lo a gwneud ffortiwn sylweddol ymhen amser. Ymunodd ei wraig Joan a’i ferch Rhoda ag ef yn "
        "1854, a bu farw yn Launceston ar 8 Mai 1874." + "[[cite:b3i-dwb-zephaniah]]",
        "## Frost o’r Royal Oak",
        "Mewn Royal Oak arall y dechreuodd John Frost ei fywyd, tafarn ei rieni yng Nghasnewydd, lle ganed ef ar 25 Mai 1784. "
        "Prentisiwyd ef i’w daid yn grydd, agorodd ei fusnes ei hun yn y dref tua 1806, a chododd drwy fywyd Casnewydd i fod yn "
        "gynghorydd, yn ynad ac yn faer." + "[[cite:pi-frost-dwb]]",
        "Cyrhaeddodd Van Diemen’s Land ar 30 Mehefin 1840. Wedi ei bardwn llawn daeth adref ym mis Gorffennaf 1856 ac ymgartrefu yn "
        "Stapleton, ger Bryste, lle’r ysgrifennodd am yr hyn a welsai. Talodd mab y dafarn a glöwr y Blaenau yn ddrud am ofyn am "
        "bleidlais i bob dyn, hawl y byddai Cymru a Phrydain yn ei hennill un dydd." + "[[cite:pi-frost-dwb]]"],
)

_GW = "[[cite:f3b-lloyd1-gwy]]"
ADD["realm:gwy-a-hafren"] = dict(
    en=["## Buellt and its saints",
        "Rhaeadr stood in Gwrtheyrnion, the country between the Wye and the Ithon, and across the Wye to the south lay Buellt. There "
        "the broad valley of the Irfon divides the mountains of the north from those of the south, and there, J. E. Lloyd wrote, were "
        "the chief places of the cantref: the courts of its four commotes, Treflys, Penbuellt, Dinan and Is Irfon." + _GW,
        "Here too stood Llanafan Fawr, where the tomb of Afan Buellt, chief of the saints of the region, was shown, and St David’s "
        "church of Maes Mynis, the mother church of Llanfair ym Muellt, St Mary’s in Buellt, which is the town of Builth today. The "
        "court of Is Irfon was probably at Llanfair, where Builth Castle was later raised." + _GW,
        "## Elfael and Maelienydd",
        "East of the Wye lay the two cantrefi that the line of Elystan held longest. Elfael, in the south of today’s Radnorshire, was "
        "a land of grassy highlands, divided by the hills south of Aberedw into two commotes, Uwch Mynydd and Is Mynydd, Above and "
        "Below the Mountain." + _GW,
        "Its most famous church was Glascwm, one of the great churches of David, believed to have been founded by the saint himself. "
        "There his portable bell, Bangu, was kept, and the poet Gwynfardd Brycheiniog, in his list of the churches of David, called "
        "Glascwm ‘the church by the green hillside’." + _GW,
        "Maelienydd, to the north, stretched from the Teme to Radnor Forest and the country round Llandrindod. Its chief river was the "
        "Ithon, winding south through miles of gorse-covered moor and upland pasture, and its three commotes took their names from the "
        "royal courts that stood in them." + _GW,
        "These lands had once, it seems, been part of Powys, though not of the inheritance of the line of Bleddyn ap Cynfyn. Old "
        "tradition set the southern bound of Powys at Rhyd Helyg, on the Wye near Hay, and in 1176 Bishop Adam of St Asaph tried to "
        "claim the whole land between the Wye and the Severn for his diocese." + _GW,
        "## Princes who took the cross",
        "The princes of these two cantrefi were among the first in Wales to answer the call of 1188. At Radnor, on Ash Wednesday, the "
        "Lord Rhys and many nobles of the borderland came to meet Archbishop Baldwin, who had come to preach the Crusade." + "[[cite:f3b-gerald-radnor]]",
        "Straight after Gerald of Wales and the bishop of St Davids, Einion, son of Einion Clud, prince of Elfael and son-in-law of the "
        "Lord Rhys, rose and took the cross, and that evening Maelgwn ap Cadwallon, prince of Maelienydd, did the same, while his "
        "friends wept to see him go." + "[[cite:f3b-gerald-radnor]]",
        "## Llywelyn wins back the land",
        "In the century that followed, the lands between the rivers were fought over by the princes and the lords of the March, until "
        "Llywelyn ap Gruffudd made them his own. On 10 January 1260 he came into Buellt with an army and took the lordship into his own "
        "hands, and on 17 July the castle of Builth fell to his men, and Rhys Fychan razed it to its foundations." + "[[cite:f3b-lloyd2-builth]]",
        "On 29 November 1262 the men of Maelienydd took Roger Mortimer’s new castle at Cefnllys. When Mortimer came to repair it, "
        "Llywelyn closed round him in the broken fortress and then let him go back across the border; before Christmas the prince had "
        "taken the castles of Bleddfa, Knucklas, Knighton, Norton and Presteigne, and added a wide country to his rule." + "[[cite:f3b-lloyd2-cefnllys]]",
        "So the old land of Ffernfael and of Elystan’s line came under the prince of Wales, and it was in this same Buellt, as told "
        "above, that Llywelyn fell twenty years later." + "[[cite:f3b-lloyd2-builth]]"],
    cy=["## Buellt a’i saint",
        "Safai Rhaeadr yng Ngwrtheyrnion, y wlad rhwng Gwy ac Ieithon, a thros afon Gwy i’r de gorweddai Buellt. Yno mae dyffryn "
        "llydan Irfon yn rhannu mynyddoedd y gogledd oddi wrth rai’r de, ac yno, meddai J. E. Lloyd, yr oedd prif fannau’r cantref: "
        "llysoedd ei bedwar cwmwd, Treflys, Penbuellt, Dinan ac Is Irfon." + _GW,
        "Yma hefyd safai Llanafan Fawr, lle dangosid bedd Afan Buellt, pennaf saint y fro, ac eglwys Dewi ym Maesmynys, mam-eglwys "
        "Llanfair-ym-Muallt, sef tref Llanfair-ym-Muallt heddiw. Yn Llanfair, yn ôl pob tebyg, yr oedd llys Is Irfon, lle codwyd "
        "castell Llanfair-ym-Muallt wedyn." + _GW,
        "## Elfael a Maelienydd",
        "I’r dwyrain o afon Gwy gorweddai’r ddau gantref a ddaliodd llinach Elystan hiraf. Roedd Elfael, yn ne Sir Faesyfed heddiw, "
        "yn wlad o ucheldir glaswelltog, wedi’i rhannu gan y bryniau i’r de o Aberedw yn ddau gwmwd, Uwch Mynydd ac Is Mynydd." + _GW,
        "Ei heglwys enwocaf oedd Glasgwm, un o eglwysi mawr Dewi, a sefydlwyd gan y sant ei hun yn ôl y gred. Yno cedwid ei gloch "
        "gludadwy, Bangu, a galwodd y bardd Gwynfardd Brycheiniog, yn ei restr o eglwysi Dewi, Glasgwm yn ‘eglwys wrth ochr y bryn "
        "gwyrdd’." + _GW,
        "Ymestynnai Maelienydd, i’r gogledd, o afon Tefeidiad i Fforest Clud a’r wlad o gwmpas Llandrindod. Ieithon oedd ei phrif "
        "afon, yn ymdroelli tua’r de drwy filltiroedd o rostir eithinog a phorfa’r ucheldir, a chymerai ei thri chwmwd eu henwau o’r "
        "llysoedd brenhinol a safai ynddynt." + _GW,
        "Mae’n ymddangos i’r tiroedd hyn fod yn rhan o Bowys gynt, er nad o etifeddiaeth llinach Bleddyn ap Cynfyn. Gosodai hen "
        "draddodiad ffin ddeheuol Powys yn Rhyd Helyg, ar afon Gwy ger y Gelli, ac yn 1176 ceisiodd yr Esgob Adda o Lanelwy hawlio’r "
        "holl dir rhwng Gwy a Hafren i’w esgobaeth." + _GW,
        "## Tywysogion a gymerodd y groes",
        "Roedd tywysogion y ddau gantref hyn ymhlith y cyntaf yng Nghymru i ateb galwad 1188. Ym Maesyfed, ar Ddydd Mercher y Lludw, "
        "daeth yr Arglwydd Rhys a llawer o uchelwyr y gororau i gyfarfod â’r Archesgob Baldwin, a ddaethai i bregethu’r Groesgad." + "[[cite:f3b-gerald-radnor]]",
        "Yn syth ar ôl Gerallt Gymro ac esgob Tyddewi, cododd Einion ab Einion Clud, tywysog Elfael a mab-yng-nghyfraith yr Arglwydd "
        "Rhys, a chymryd y groes, a’r noson honno gwnaeth Maelgwn ap Cadwallon, tywysog Maelienydd, yr un modd, a’i gyfeillion yn "
        "wylo o’i weld yn mynd." + "[[cite:f3b-gerald-radnor]]",
        "## Llywelyn yn ennill y tir yn ôl",
        "Yn y ganrif a ddilynodd bu ymladd am y tiroedd rhwng yr afonydd rhwng y tywysogion ac arglwyddi’r Mers, nes i Lywelyn ap "
        "Gruffudd eu gwneud yn eiddo iddo’i hun. Ar 10 Ionawr 1260 daeth i Fuellt gyda byddin a chymryd yr arglwyddiaeth i’w ddwylo ei "
        "hun, ac ar 17 Gorffennaf syrthiodd castell Llanfair-ym-Muallt i’w wŷr, a chwalodd Rhys Fychan ef i’w sylfeini." + "[[cite:f3b-lloyd2-builth]]",
        "Ar 29 Tachwedd 1262 cipiodd gwŷr Maelienydd gastell newydd Roger Mortimer yng Nghefn-llys. Pan ddaeth Mortimer i’w drwsio, "
        "caeodd Llywelyn amdano yn y gaer ddrylliedig ac yna ei adael i fynd yn ôl dros y ffin; cyn y Nadolig roedd y tywysog wedi "
        "cipio cestyll Bleddfa, Cnwclas, Trefyclo, Norton a Llanandras, ac ychwanegu gwlad eang at ei deyrnas." + "[[cite:f3b-lloyd2-cefnllys]]",
        "Felly daeth hen wlad Ffernfael a llinach Elystan dan dywysog Cymru, ac yn yr un Buellt hwn, fel y dywedwyd uchod, y syrthiodd "
        "Llywelyn ugain mlynedd yn ddiweddarach." + "[[cite:f3b-lloyd2-builth]]"],
)

_CX = "[[cite:f3b-coxe-skirrid]]"
_LC = "[[cite:f3b-lewis-crucorney]]"
ADD["town:town-llanfihangel-crucorney"] = dict(
    en=["## The Holy Mountain",
        "David Jones and Eric Gill came up the valley past a mountain that had drawn pilgrims long before them. When William Coxe "
        "toured Monmouthshire for his book of 1801, he called the Great Skirrid, or St Michael’s Mount, the most singular and "
        "interesting mountain of the district: a lone hill rising sharply from the plain, steep and brown on its north-east side, "
        "and sloping gently down to cornfields and pasture on the south." + _CX,
        "Its northern end breaks into a bold crag, split into two points by a great rent, so that from a little way out of "
        "Llanfihangel, on the Hereford road, the rock looks like two separate mountains. Some took its name from that rent, Coxe "
        "noted, and others from ysgyryd, ‘rough’." + _CX,
        "General Roy, measuring by barometer, made its top 1,498 feet above the mouth of the Gavenny, the river that rises near "
        "Llanfihangel and runs between the Skirrid and the Hereford road down to Abergavenny. The ridge on top, Coxe found, was about a "
        "mile long and mostly only thirty or forty feet wide, in places no more than ten or twelve, with thin russet grass and a single "
        "stunted thorn." + _CX,
        "## St Michael’s on the summit",
        "On a second climb Coxe reached the highest point, at the north-eastern end, where a small round hollow near the edge of the "
        "cliff was held to be the site of the chapel of St Michael that gave the mountain one of its names." + _CX,
        "He found no walls, but the entrance on the south-west was marked by two upright stones, and on one of them he could read "
        "the carved words ‘TURNER 1671’. Catholics of the district were said to climb there every year on Michaelmas Eve for their "
        "prayers, and the earth of the place was held to be holy: it had long been carried away to heal the sick and to sprinkle on "
        "the coffins of the dead." + _CX,
        "## Llanvihangel House",
        "From the summit Coxe came down across the meadows, through fine groves of oak and Spanish chestnut, to Llanvihangel House, the "
        "old mansion that is Llanvihangel Court today. It had been the seat of the Arnold family and was sold in 1722 to Auditor "
        "Harley, ancestor of the earl of Oxford who owned it in Coxe’s day." + _CX,
        "In 1801 only a farmer lived there, among old furniture, a few family portraits and some good prints by Hogarth, and the "
        "house was known for its avenues of Scots firs, the finest Coxe had seen. From the front of the house the Skirrid looked its "
        "grandest, its rent like a vast chasm between two mountains." + _CX,
        "That evening Coxe joined friends coming back from the ruins of Llanthony for supper on the bank of the Honddu, with the wine "
        "cooled in the clear stream." + _CX,
        "## The parish in 1849",
        "By 1849, Samuel Lewis wrote, the parish held about 400 people (from the census of 1841), with the hamlet of Penbiddle, in a valley between the Holy "
        "Mountain and the Black Mountain. Stone was quarried for roads and building, and a tramway and the Hereford road ran through "
        "it. It covered about 2,603 acres, and the living of its church was in the gift of the Queen." + _LC,
        "St Michael’s church had been rebuilt in 1835, all but its tower, chancel and porch, and the Baptists had a chapel in the "
        "parish. Through the same valley, past church, Court and inn, the road still leads up to Llanthony and Capel-y-ffin, the way "
        "that pilgrims, poets and painters have taken for centuries under the Holy Mountain." + _LC],
    cy=["## Y Mynydd Sanctaidd",
        "Daeth David Jones ac Eric Gill i fyny’r dyffryn heibio mynydd a fu’n denu pererinion ymhell o’u blaen. Pan deithiodd William "
        "Coxe drwy Sir Fynwy ar gyfer ei lyfr yn 1801, galwodd yr Ysgyryd Fawr, neu Fynydd Sant Mihangel, y mynydd mwyaf hynod a "
        "diddorol yn y fro: bryn unig yn codi’n sydyn o’r gwastad, yn serth a brown ar ei ochr ogledd-ddwyreiniol, ac yn goleddu’n "
        "dyner at gaeau ŷd a phorfa ar y de." + _CX,
        "Mae ei ben gogleddol yn torri’n glogwyn beiddgar, wedi’i hollti’n ddau bigyn gan rwyg mawr, fel bod y graig, o ychydig y tu "
        "allan i Lanfihangel ar ffordd Henffordd, yn edrych fel dau fynydd ar wahân. Cymerai rhai ei enw o’r rhwyg hwnnw, nododd "
        "Coxe, ac eraill o ‘ysgyryd’, garw." + _CX,
        "Mesurodd y Cadfridog Roy, â baromedr, ei gopa yn 1,498 troedfedd uwchlaw aber Gafenni, yr afon sy’n codi ger Llanfihangel ac "
        "yn rhedeg rhwng yr Ysgyryd a ffordd Henffordd i lawr i’r Fenni. Roedd y grib ar y copa, canfu Coxe, tua milltir o hyd a’r rhan "
        "fwyaf ohoni ddim ond deg troedfedd ar hugain neu ddeugain o led, mewn mannau ddim mwy na deg neu ddeuddeg, gyda glaswellt "
        "tenau coch ac un ddraenen grebachlyd." + _CX,
        "## Mihangel ar y copa",
        "Ar ail ddringfa cyrhaeddodd Coxe y man uchaf, yn y pen gogledd-ddwyreiniol, lle credid mai pant bach crwn ger ymyl y clogwyn "
        "oedd safle capel Sant Mihangel a roddodd un o’i enwau i’r mynydd." + _CX,
        "Ni chafodd furiau, ond roedd y fynedfa ar y de-orllewin wedi’i nodi gan ddwy garreg unionsyth, ac ar un ohonynt gallai ddarllen "
        "y geiriau cerfiedig ‘TURNER 1671’. Dywedid bod Catholigion y fro’n dringo yno bob blwyddyn ar noswyl Gŵyl Fihangel i "
        "weddïo, a chyfrifid pridd y lle yn sanctaidd: buwyd yn ei gludo ymaith ers amser maith i wella cleifion ac i’w daenu ar eirch y "
        "meirw." + _CX,
        "## Tŷ Llanfihangel",
        "O’r copa daeth Coxe i lawr ar draws y dolydd, drwy lwyni gwych o dderw a chastanwydd Sbaen, i Dŷ Llanfihangel, yr hen blasty "
        "sy’n Llys Llanfihangel heddiw. Bu’n gartref i deulu Arnold ac fe’i gwerthwyd yn 1722 i’r Archwiliwr Harley, cyndad iarll "
        "Rhydychen a’i piau yn nyddiau Coxe." + _CX,
        "Yn 1801 dim ond ffermwr oedd yn byw yno, ymhlith hen ddodrefn, ychydig o bortreadau teulu a rhai printiau da gan Hogarth, ac "
        "roedd y tŷ’n enwog am ei rodfeydd o binwydd yr Alban, y gorau a welsai Coxe. O flaen y tŷ edrychai’r Ysgyryd ar ei fwyaf "
        "mawreddog, a’i rwyg fel agendor enfawr rhwng dau fynydd." + _CX,
        "Y noson honno ymunodd Coxe â chyfeillion yn dychwelyd o adfeilion Llanthony am swper ar lan Honddu, a’r gwin wedi’i oeri yn y "
        "nant loyw." + _CX,
        "## Y plwyf yn 1849",
        "Erbyn 1849, meddai Samuel Lewis, roedd tua 400 o bobl (yn ôl cyfrifiad 1841) yn y plwyf, gyda phentref Penbiddle, mewn dyffryn rhwng y Mynydd "
        "Sanctaidd a’r Mynydd Du. Cloddid cerrig at ffyrdd ac adeiladu, a rhedai tramffordd a ffordd Henffordd drwyddo. Roedd yn cwmpasu tua 2,603 erw, ac roedd bywoliaeth ei eglwys yn rhodd y Frenhines." + _LC,
        "Roedd eglwys Sant Mihangel wedi’i hailgodi yn 1835, ar wahân i’w thŵr, ei changell a’i phorth, ac roedd gan y Bedyddwyr gapel "
        "yn y plwyf. Drwy’r un dyffryn, heibio’r eglwys, y Llys a’r dafarn, mae’r ffordd yn dal i arwain i fyny i Lanthony a "
        "Chapel-y-ffin, y ffordd a gerddodd pererinion, beirdd ac arlunwyr ers canrifoedd dan y Mynydd Sanctaidd." + _LC],
)

_CT = "[[cite:f3b-lloyd1-court]]"
_GL = "[[cite:f3b-lloyd1-galanas]]"
_RH = "[[cite:f3b-lloyd1-rhun]]"
ADD["book:chirk"] = dict(
    en=["## Inside the prince’s hall",
        "The book that came to Aberystwyth carries its reader into the hall of a prince of Gwynedd. The laws, J. E. Lloyd wrote, set "
        "down the duties and privileges of every officer of the king’s court: each had his seat in the hall when the court gathered "
        "in the evening, his lodging for the night, his horse from the royal stable and his clothes from the royal store." + _CT,
        "The most trusted was the judge of the court, the king’s constant counsellor, who had to be sober at all times. He swore to do "
        "justice in the court chapel and received the signs of his office, a throw-board from the king and a gold ring from the queen." + _CT,
        "In Gwynedd he examined every man who sought one of the lesser posts of judge. The great gate was opened to receive him, and he "
        "slept in the king’s chamber or with his head on the cushion where the king had sat. Lloyd saw in this an idea much to the "
        "credit of a warlike people, that ‘judgeship is the greatest of all temporal things’." + _CT,
        "## The household of the court",
        "Beside the judge stood the court priest, who was the king’s secretary; the steward, master of the castle and its stores of "
        "food and drink; and the chamberlain, who kept the king’s chamber and treasure and carried his messages. A chief falconer, a "
        "chief huntsman and a chief groom had charge of the hawks, the hounds and the horses." + _CT,
        "The court poet, the bardd teulu, led the music of the hall, unless the pencerdd, the chief poet of the land, was there to "
        "take the lead. There were also a physician, a mead-brewer, a cook, a doorkeeper, a candle-bearer, a smith, a woodman for the "
        "fire and a cupbearer; the footholder, who held the king’s feet in his lap through the evening; and the silentiary, who struck "
        "the pillar before the king to call for quiet." + _CT,
        "## Galanas: peace between kindreds",
        "The law did not only order the court. It also set out how peace could be made when one family had lost a man at the hands of "
        "another. Such a case was galanas, from gal, a foe, a word that came to mean both the killing and the price paid for it." + _GL,
        "The charge had to be made openly and time left for the answer: either a denial, backed by the oaths of others, or a promise to "
        "pay the galanas, a sum fixed for every member of the community on a scale by rank." + _GL,
        "Every kinsman of the slayer paid his share by his nearness of kin, and every kinsman of the dead man received a share in the "
        "same way, on the mother’s side as well as the father’s. When the last penny was paid, ‘everlasting concord’ was made between "
        "the two kindreds." + _GL,
        "## The men of Arfon march north",
        "Alongside the law the book keeps a story from the oldest days of Gwynedd, the privileges of the men of Arfon, and Lloyd used "
        "it in telling the life of Rhun son of Maelgwn. Elidir the Bounteous, a prince of the North, was killed on a visit to Gwynedd, "
        "at Aber Meweddus near Clynnog, and Rhydderch Hael, Clydno Eiddin and other princes of the North came south against Arfon." + _RH,
        "When they had gone, Rhun gathered a great host in answer and carried the arms of Gwynedd as far as the Forth. The story was "
        "written down to show why the men of Arfon had the right to lead the van of the host of Gwynedd: the battle stood still on the "
        "bank of the northern river until word came from Gwynedd deciding the matter in favour of Arfon." + _RH,
        "Lloyd judged that the story probably rests on fact, and the Black Book of Chirk is the oldest book that keeps it: a law of "
        "Gwynedd that holds, in the same small pages, the hall of its princes, the peace of its families and the march of its men to "
        "the far North." + _RH],
    cy=["## Yn neuadd y tywysog",
        "Mae’r llyfr a ddaeth i Aberystwyth yn cludo’i ddarllenydd i neuadd tywysog o Wynedd. Mae’r cyfreithiau, meddai J. E. Lloyd, yn "
        "gosod dyletswyddau a breintiau pob un o swyddogion llys y brenin: roedd gan bob un ei sedd yn y neuadd pan ymgasglai’r llys "
        "gyda’r nos, ei lety dros nos, ei farch o’r stabl frenhinol a’i ddillad o’r stôr frenhinol." + _CT,
        "Y mwyaf ymddiriedol oedd ynad y llys, cynghorydd parhaol y brenin, a rhaid iddo fod yn sobr bob amser. Tyngai i wneud "
        "cyfiawnder yng nghapel y llys a derbyn arwyddion ei swydd, tawlbwrdd gan y brenin a modrwy aur gan y frenhines." + _CT,
        "Yng Ngwynedd ef a holai bob dyn a geisiai un o’r swyddi ynad llai. Agorid y porth mawr i’w dderbyn, a chysgai yn ystafell y "
        "brenin neu â’i ben ar y glustog lle buasai’r brenin yn eistedd. Gwelai Lloyd yn hyn syniad sy’n glod mawr i genedl "
        "ryfelgar, mai ‘ynadaeth yw’r mwyaf o’r holl bethau bydol’." + _CT,
        "## Teulu’r llys",
        "Wrth ochr yr ynad safai’r offeiriad teulu, ysgrifennydd y brenin; y distain, meistr y castell a’i stôr o fwyd a diod; a’r "
        "gwas ystafell, a gadwai ystafell a thrysor y brenin a chario ei negeseuon. Roedd pen-hebogydd, pen-cynydd a phen-gwastrawd "
        "yn gofalu am yr hebogau, y cŵn hela a’r meirch." + _CT,
        "Y bardd teulu a arweiniai gerdd y neuadd, oni bai fod y pencerdd, prifardd y wlad, yno i gymryd y blaen. Roedd yno hefyd "
        "feddyg, meddydd, cog, drysor, canhwyllydd, gof, cynutai i’r tân a thrulliad; y troediog, a ddaliai draed y brenin yn ei "
        "arffed drwy’r nos; a’r gostegwr, a drawai’r golofn o flaen y brenin i alw am dawelwch." + _CT,
        "## Galanas: heddwch rhwng cenhedloedd",
        "Nid trefnu’r llys yn unig a wnâi’r gyfraith. Gosodai hefyd sut y gellid gwneud heddwch pan gollasai un teulu ŵr drwy law teulu "
        "arall. Achos o’r fath oedd galanas, o gal, gelyn, gair a ddaeth i olygu’r lladd a’r pris a delid amdano." + _GL,
        "Rhaid oedd gwneud y cyhuddiad yn agored a gadael amser i ateb: naill ai gwadu, â llwon eraill yn gefn, neu addo talu’r "
        "alanas, swm a bennwyd i bob aelod o’r gymdeithas ar raddfa yn ôl braint." + _GL,
        "Talai pob perthynas i’r llofrudd ei gyfran yn ôl agosrwydd ei waed, a derbyniai pob perthynas i’r lladdedig gyfran yr un "
        "modd, o du’r fam yn ogystal ag o du’r tad. Pan delid y geiniog olaf, gwneid ‘tangnefedd tragwyddol’ rhwng y ddwy genedl." + _GL,
        "## Gwŷr Arfon yn ymdeithio i’r gogledd",
        "Ochr yn ochr â’r gyfraith mae’r llyfr yn cadw hanes o ddyddiau cynharaf Gwynedd, breiniau gwŷr Arfon, a defnyddiodd Lloyd ef "
        "wrth adrodd bywyd Rhun ap Maelgwn. Lladdwyd Elidir Mwynfawr, tywysog o’r Gogledd, ar ymweliad â Gwynedd, yn Aber Meweddus ger "
        "Clynnog, a daeth Rhydderch Hael, Clydno Eiddin a thywysogion eraill y Gogledd tua’r de yn erbyn Arfon." + _RH,
        "Wedi iddynt fynd, casglodd Rhun lu mawr yn ateb a chario arfau Gwynedd hyd at afon Forth. Cofnodwyd yr hanes i ddangos pam "
        "yr oedd gan wŷr Arfon hawl i flaen y gad yn llu Gwynedd: safodd y frwydr ar lan yr afon ogleddol nes i air ddod o Wynedd yn "
        "dyfarnu o blaid Arfon." + _RH,
        "Barnai Lloyd fod yr hanes, yn ôl pob tebyg, yn seiliedig ar ffaith, a Llyfr Du y Waun yw’r llyfr hynaf sy’n ei gadw: cyfraith "
        "Gwynedd sy’n dal, yn yr un dalennau bychain, neuadd ei thywysogion, heddwch ei theuluoedd ac ymdaith ei gwŷr i’r Gogledd "
        "pell." + _RH],
)
