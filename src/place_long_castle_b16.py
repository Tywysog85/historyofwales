"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b16:
Haverfordwest Castle (new place "haverfordwest-castle"; the town is town-haverfordwest), Narberth Castle (new place
"narberth-castle"), Tenby Castle (new place "tenby-castle"; the town is town-tenby) and Old Beaupre Castle (new place
"old-beaupre-castle", the id src/visitplan.py already uses). None of the four had a LONG, GROW or five-minute ADD of its
own, so nothing was taken out of the shared files.

New sources, prefix cb16-, each opened and read on 4 December 2026: Cadw's scheduled-monument reports PE366 (Haverfordwest
Castle), PE040 (Narberth), PE163 (Tenby) and GM001 (Old Beaupre), Cadw listed building 6473 (Narberth) and Cadw's visitor
page for Old Beaupre; Samuel Lewis, A Topographical Dictionary of Wales (1849, British History Online: Haverfordwest,
Narberth, Tenby, St Hilary); John Brown, The History of Haverfordwest (1914); Richard Fenton, A Historical Tour through
Pembrokeshire (1811); Edward Laws, The History of Little England beyond Wales (1888); J. E. Lloyd, A History of Wales
(1911), vol. II; J. R. Phillips, Memoirs of the Civil War in Wales and the Marches (1874), vols I and II; Gerald of Wales,
The Itinerary through Wales (Everyman edition), book I ch. 11; A. Morris, Glamorgan (1907); C. J. Evans, The Story of
Glamorgan (1908); Archaeologia Cambrensis 1878 ('Manorial particulars of the county of Glamorgan') and 1887 ('Llandaff
Cathedral: church goods'); Haverfordwest Town Council's 'About Haverfordwest' timeline. Older keys (g03-, b3f-, b3g-,
f11b-, f15a-, mu1- ...) are reused for what their notes say.
Old Beaupre has fewer sources than the other three; its page is shorter (see the lead's report).
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


def _page(pid, pairs):
    LONG[pid] = dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


_SAMBY = ("Cadw, Scheduled Monuments, Full Report", "Cadw, Henebion Cofrestredig, Adroddiad Llawn")
_LBBY = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_FEN = ("Richard Fenton (London: Longman, Hurst, Rees, Orme, 1811); Internet Archive",
        "Richard Fenton (Llundain: Longman, Hurst, Rees, Orme, 1811); Internet Archive")
_PHIL = ("John Roland Phillips (London: Longmans, Green, 1874); Internet Archive",
         "John Roland Phillips (Llundain: Longmans, Green, 1874); Internet Archive")
_BROWN = ("John Brown, with J. W. Phillips and F. J. Warren (Haverfordwest: L. Brigstocke, 1914); Internet Archive",
          "John Brown, gyda J. W. Phillips ac F. J. Warren (Hwlffordd: L. Brigstocke, 1914); Internet Archive")
_LAWS = ("Edward Laws (London: George Bell and Sons, 1888); Internet Archive",
         "Edward Laws (Llundain: George Bell and Sons, 1888); Internet Archive")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_MORRIS = ("A. Morris (Newport: J. E. Southall, 1907); Internet Archive", "A. Morris (Casnewydd: J. E. Southall, 1907); Internet Archive")
_AC = ("Cambrian Archaeological Association; Internet Archive", "Cymdeithas Hynafiaethau Cymru; Internet Archive")

# ---------- Haverfordwest ----------
_s("cb16-cadw-hwest", "Cadw", "Cadw", "Haverfordwest Castle (scheduled monument PE366)", *_SAMBY,
   "The castle stands at the end of a ridge falling steeply on all but the west, over the Western Cleddau at its lowest "
   "fordable point; founded between 1108 and 1124 by Tancred, a Fleming, in the settlement of Rhos, and first recorded under "
   "his son Richard fitz Tancred at the time of Gerald’s visit with Archbishop Baldwin; then mostly earth and timber with a "
   "stone keep, part of which survives; Robert, Richard’s heir, was removed by King John in 1210, who granted the castle to "
   "William Marshal; Llywelyn the Great burnt the town in 1220 but did not breach the castle; it passed to the de Bohuns and in "
   "1289 was exchanged with Queen Eleanor, who spent large sums on it before her death in 1290, and much of the existing "
   "masonry is ascribed to her; held by Edward the Black Prince 1359–67 and repaired by the Crown 1381–5; it repulsed an attack "
   "in the Glyndŵr rising in 1405; derelict by the 16th century, refortified in the Civil War, lost to Parliament in 1644, "
   "retaken and held for a year until surrendered after Colby Moor in 1645, and ordered slighted in 1648. Two wards: round "
   "towers at the north-west and south-west of the inner ward, a square south-east tower with a projecting turret, and the "
   "rectangular keep at the north-east, now footings with early arrow loops; a west gatehouse, its site now an 18th-century "
   "prison building; a spacious hall with large windows on the south, private rooms in the east range; the south-west and "
   "south-east towers of three storeys, the latter probably with the chapel and a postern at its base; a wall-walk on corbels "
   "on the north-west tower; a new prison built in the outer ward in 1820.",
   "Saif y castell ar ben crib sy’n disgyn yn serth ar bob ochr ond y gorllewin, uwchben Cleddau Wen yn y man isaf y gellid ei "
   "rhydio; fe’i sefydlwyd rhwng 1108 a 1124 gan Tancred, Ffleming, wrth wladychu Rhos, a’i gofnodi gyntaf dan ei fab Richard "
   "fitz Tancred adeg ymweliad Gerallt gyda’r Archesgob Baldwin; pridd a phren gan mwyaf bryd hynny, gyda gorthwr carreg y mae "
   "rhan ohono’n aros; symudwyd Robert, etifedd Richard, gan y Brenin John yn 1210, a roddodd y castell i William Marshal; "
   "llosgodd Llywelyn Fawr y dref yn 1220 ond ni thorrodd i’r castell; aeth i deulu de Bohun ac yn 1289 fe’i cyfnewidiwyd â’r "
   "Frenhines Eleanor, a wariodd yn helaeth arno cyn ei marw yn 1290, a phriodolir llawer o’r gwaith maen presennol iddi; yn "
   "nwylo’r Tywysog Du 1359–67 a’i drwsio gan y Goron 1381–5; gwrthsafodd ymosodiad yng ngwrthryfel Glyndŵr yn 1405; yn adfail "
   "erbyn yr 16eg ganrif, ei gadarnhau eto yn y Rhyfel Cartref, ei golli i’r Senedd yn 1644, ei ailgipio a’i ddal am flwyddyn "
   "nes ei ildio wedi Rhos Colby yn 1645, a gorchmynnwyd ei ddymchwel yn 1648. Dwy ward: tyrau crwn i’r gogledd-orllewin a’r "
   "de-orllewin yn y ward fewnol, tŵr sgwâr i’r de-ddwyrain gyda thyred yn ymwthio, a’r gorthwr petryal i’r gogledd-ddwyrain, "
   "bellach yn sylfeini gyda saethdyllau cynnar; porthdy i’r gorllewin, lle saif adeilad carchar o’r 18fed ganrif; neuadd "
   "eang â ffenestri mawr i’r de, ystafelloedd preifat yn y rhes ddwyreiniol; tyrau’r de-orllewin a’r de-ddwyrain yn dri "
   "llawr, a’r olaf yn dal y capel, mae’n debyg, gyda dôr gefn wrth ei droed; rhodfa fur ar gorbelau ar y tŵr gogledd-orllewinol; "
   "codwyd carchar newydd yn y ward allanol yn 1820.",
   _SAM + "2714")
_s("cb16-lloyd-1172", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 542–543",
   "J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
   "Henry II returned to England by way of St Davids and Cardiff in the spring of 1172: he landed at Porth Stinan on the morning of Easter Monday, 17 April, heard mass in the cathedral, and made off with all speed for Haverfordwest, seeing Rhys at Laugharne on the way.",
   "Dychwelodd Harri II i Loegr drwy Dyddewi a Chaerdydd yng ngwanwyn 1172: glaniodd ym Mhorth Stinan fore Llun y Pasg, 17 Ebrill, clywodd yr offeren yn yr eglwys gadeiriol, a brysiodd i Hwlffordd, gan weld Rhys yn Nhalacharn ar y ffordd.",
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")
_s("cb16-hwtc-timeline", "Haverfordwest Town Council", "Cyngor Tref Hwlffordd", "About Haverfordwest: Haverford Castle timeline",
   "Haverfordwest Town Council", "Cyngor Tref Hwlffordd",
   "The name comes from the Old English haefer, a buck or he-goat, and the ford where they crossed the Cleddau; the first "
   "castle, by Tancred about 1110, was probably a timber motte and bailey or ringwork, raised in haste; it seems to have "
   "resisted Welsh attempts to storm it in the fighting with Gruffydd ap Rhys, Prince of Deheubarth (1135–1136). Timeline: "
   "1171 Henry II visited on his way home from Ireland; 1188 Gerald visited; 1200 the rectangular north-east tower rebuilt in "
   "stone as the keep; 1210 King John took the castle from Robert fitz Richard; 1213 granted to William Marshal, who was then "
   "rebuilding Pembroke in stone and probably did the same here; 1217 Llywelyn the Great threatened the town; 1220 Llywelyn "
   "burned the town but failed to storm the castle; 1248 acquired by Humphrey de Bohun; 1257 Llywelyn ap Gruffydd attacked "
   "Haverfordwest but was resisted; 1265 William de Valence captured the castle in the Barons’ War; 1284 Edward I and Queen "
   "Eleanor visited on pilgrimage to St Davids; 1289 Queen Eleanor acquired the castle and spent £407 on stone buildings south "
   "and east of the inner ward, the ruins of today dating from this period; 1394–1399 three visits from Richard II; 1405 "
   "Glyndŵr and his Franco-Welsh forces burned the town but failed to take the castle, which then gained a new tower; 1485 "
   "Henry, Earl of Richmond, visited the town; 1532 Henry VIII granted the castle to Anne Boleyn, who kept it until her death in "
   "1536; 1577 the castle described as a ruin; 1779 a prison built on the castle site; 1797 415 French soldiers captured at "
   "Fishguard held in the prison; 1820 a new prison replaced the old; 1878 the prison closed and became the headquarters of the "
   "Pembrokeshire Constabulary; 1967 the Pembrokeshire Record Office and museum took over the site; the castle, gaol building "
   "and Governor’s House are to become a new visitor attraction telling the story of Pembrokeshire.",
   "Daw’r enw o’r Hen Saesneg haefer, bwch gafr, a’r rhyd lle croesent afon Cleddau; mae’n debyg mai mwnt a beili pren neu "
   "gylchfur oedd y castell cyntaf, gan Tancred tua 1110, wedi’i godi ar frys; ymddengys iddo wrthsefyll ymdrechion y Cymry "
   "i’w gipio yn y brwydro gyda Gruffudd ap Rhys, Tywysog Deheubarth (1135–1136). Llinell amser: 1171 ymwelodd Harri II ar ei "
   "ffordd adref o Iwerddon; 1188 ymwelodd Gerallt; 1200 ailgodwyd y tŵr petryal gogledd-ddwyreiniol mewn carreg yn orthwr; "
   "1210 cymerodd y Brenin John y castell oddi ar Robert fitz Richard; 1213 ei roi i William Marshal, a oedd yn ailgodi Penfro "
   "mewn carreg ac a wnaeth yr un peth yma, mae’n debyg; 1217 bygythiodd Llywelyn Fawr y dref; 1220 llosgodd Llywelyn y dref "
   "ond methodd gipio’r castell; 1248 aeth i Humphrey de Bohun; 1257 ymosododd Llywelyn ap Gruffudd ar Hwlffordd ond fe’i "
   "gwrthsafwyd; 1265 cipiodd William de Valence y castell yn Rhyfel y Barwniaid; 1284 ymwelodd Edward I a’r Frenhines Eleanor "
   "ar bererindod i Dyddewi; 1289 cafodd y Frenhines Eleanor y castell a gwario £407 ar adeiladau carreg i’r de a’r dwyrain o’r "
   "ward fewnol, ac o’r cyfnod hwn y daw’r adfeilion presennol; 1394–1399 tri ymweliad gan Risiart II; 1405 llosgodd Glyndŵr "
   "a’i luoedd Ffrengig-Gymreig y dref ond methu cipio’r castell, a gafodd dŵr newydd wedyn; 1485 ymwelodd Harri, Iarll "
   "Richmond, â’r dref; 1532 rhoddodd Harri VIII y castell i Anne Boleyn, a’i cadwodd hyd ei marw yn 1536; 1577 disgrifio’r "
   "castell yn adfail; 1779 codi carchar ar safle’r castell; 1797 cadw 415 o filwyr Ffrengig a ddaliwyd yn Abergwaun yn y "
   "carchar; 1820 carchar newydd yn lle’r hen; 1878 cau’r carchar a’i wneud yn bencadlys Heddlu Sir Benfro; 1967 Archifdy Sir "
   "Benfro ac amgueddfa’n cymryd y safle; mae’r castell, adeilad y carchar a Thŷ’r Llywodraethwr i ddod yn atyniad newydd i "
   "ymwelwyr yn adrodd stori Sir Benfro.",
   "https://www.haverfordwest-tc.gov.uk/about-haverfordwest/")
_s("cb16-lewis-hwest", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Haverford-West", *_LEWIS,
   "Called by the Welsh Hwlfordd; built by the Flemings whom Henry I settled in Rhos, where a strong castle was raised; the "
   "town walled with four gates; the castle on a commanding height above the Western Cleddau, attributed by most writers to "
   "Gilbert de Clare, first Earl of Pembroke, who made Richard fitz Tancred his castellan and lord of Haverfordwest; Richard’s "
   "son Robert founded a priory of Black canons by the river; King John granted the lordship to the Marshals; in 1220 Llywelyn "
   "ab Iorwerth, the earl being in Ireland, laid waste his lands as far as this place but could make no impression on the "
   "castle; Richard II stayed in the town and confirmed a grant to the Friars Preachers, the last public act of his reign; "
   "under Henry IV the Earl of Arundel valiantly defended the castle against the French who had come to aid Owain Glyndŵr, "
   "who burned the town and suburbs and abandoned the attempt; in the Civil War the castle was garrisoned for the King by Sir "
   "John Stepney but never regularly besieged; a public walk along the top of the castle hill looks over the river and the "
   "priory ruins; the remains of the ancient castle were given over to the common gaol of Pembrokeshire, with eight wards, "
   "workrooms, dayrooms and airing-yards.",
   "Galwyd gan y Cymry yn Hwlffordd; fe’i codwyd gan y Ffleminiaid a osododd Harri I yn Rhos, lle codwyd castell cryf; "
   "muriau a phedwar porth o amgylch y dref; y castell ar uchelfan uwchben Cleddau Wen, a briodolir gan y rhan fwyaf o’r "
   "awduron i Gilbert de Clare, Iarll cyntaf Penfro, a wnaeth Richard fitz Tancred yn gwnstabl ac yn arglwydd Hwlffordd; "
   "sefydlodd Robert, mab Richard, briordy o ganoniaid duon ger yr afon; rhoddodd y Brenin John yr arglwyddiaeth i deulu "
   "Marshal; yn 1220 anrheithiodd Llywelyn ab Iorwerth, a’r iarll yn Iwerddon, ei diroedd hyd at y lle hwn ond ni allai wneud "
   "argraff ar y castell; arhosodd Rhisiart II yn y dref a chadarnhau rhodd i’r Brodyr Pregethwyr, gweithred gyhoeddus olaf "
   "ei deyrnasiad; dan Harri IV amddiffynnodd Iarll Arundel y castell yn ddewr rhag y Ffrancwyr a ddaeth i gynorthwyo Owain "
   "Glyndŵr, a losgodd y dref a’r maestrefi a rhoi’r gorau i’r ymgais; yn y Rhyfel Cartref gosododd Syr John Stepney garsiwn "
   "yn y castell dros y brenin, ond ni fu gwarchae rheolaidd; rhodfa gyhoeddus ar hyd pen bryn y castell yn edrych dros yr "
   "afon ac adfeilion y priordy; rhoddwyd gweddillion yr hen gastell i garchar cyffredin Sir Benfro, gydag wyth ward, "
   "gweithdai, ystafelloedd dydd ac iardiau awyr.",
   _BHO + "pp396-411")
_s("cb16-brown-castle", "Brown, History of Haverfordwest", "Brown, History of Haverfordwest",
   "The History of Haverfordwest, pp. 25–29: Haverfordwest Castle", *_BROWN,
   "Said to have been built by Gilbert de Clare about 1100 and among the strongest Welsh castles of the Middle Ages; the town "
   "walls had four gates; after the battle of Cardigan in October 1136 Gruffudd ap Rhys besieged Haverford Castle, captured "
   "it and laid waste the district of Rhos; Giraldus tells of the robber in the tower; King John was at Haverford on 31 May "
   "and 27 August 1210; in 1220 Llywelyn burnt the town up to the castle walls but could not take the castle; Edward I was at "
   "Haverford on 28 and 29 November 1284; Richard II at Haverford Castle on 28 September 1394 on his way to Ireland; the French "
   "allies of Glyndŵr besieged the castle, held by the Earl of Arundel, but did not take it, though the gate near St Martin’s "
   "Church was badly damaged, and the reeve’s account for Trefgarn says the meadows were destroyed by the Welsh rebels; in "
   "1387–8 timber came from Carmarthen to the quay, a new stable 92 feet long was built and an old tower rebuilt in stone; an "
   "inventory of September 1388 lists 18 bascinets, 18 doublets, 12 pairs of plate gauntlets, 2 great guns, 6 iron hand guns, "
   "a barrel of gunpowder, 140 stone balls, 6 crossbows and 400 arrows; in 1407–8 a new tower near the outer gate, a new "
   "drawbridge near the inner gate and a covered well under the castle; in 1472–3 a new outer gate.",
   "Dywedir i Gilbert de Clare ei godi tua 1100, ac roedd ymhlith cestyll cryfaf Cymru yn yr Oesoedd Canol; roedd pedwar "
   "porth ym muriau’r dref; wedi brwydr Aberteifi yn Hydref 1136 gosododd Gruffudd ap Rhys warchae ar gastell Hwlffordd, ei "
   "gipio ac anrheithio cantref Rhos; mae Gerallt yn adrodd am y lleidr yn y tŵr; roedd y Brenin John yn Hwlffordd ar 31 Mai a "
   "27 Awst 1210; yn 1220 llosgodd Llywelyn y dref hyd at furiau’r castell ond ni allai gipio’r castell; roedd Edward I yno ar "
   "28 a 29 Tachwedd 1284; Rhisiart II yng nghastell Hwlffordd ar 28 Medi 1394 ar ei ffordd i Iwerddon; gosododd cynghreiriaid "
   "Ffrengig Glyndŵr warchae ar y castell, dan Iarll Arundel, ond ni’i cipiwyd, er i’r porth ger Eglwys Sant Martin gael ei "
   "ddifrodi’n ddrwg, ac mae cyfrif y maer yn Nhrefgarn yn dweud i’r dolydd gael eu dinistrio gan y gwrthryfelwyr Cymreig; yn "
   "1387–8 daeth coed o Gaerfyrddin i’r cei, codwyd stabl newydd 92 troedfedd o hyd ac ailgodwyd hen dŵr mewn carreg; mae "
   "rhestr Medi 1388 yn nodi 18 helm, 18 dwbled, 12 pâr o fenig plât, 2 wn mawr, 6 dryll llaw haearn, casgen o bowdr gwn, 140 o "
   "beli carreg, 6 bwa croes a 400 o saethau; yn 1407–8 tŵr newydd ger y porth allanol, pont godi newydd ger y porth mewnol a "
   "ffynnon wedi’i gorchuddio dan y castell; yn 1472–3 porth allanol newydd.",
   _AO + "historyofhaverfo00brow")
_s("cb16-brown-survey", "Brown, History of Haverfordwest", "Brown, History of Haverfordwest",
   "The History of Haverfordwest, pp. 29–33: the survey of 1577", *_BROWN,
   "In 1479 Edward, Prince of Wales, ordered the issues of the lordship spent on repairing the castle, but it had decayed by "
   "Elizabeth’s reign; the survey of 11 May 1577 calls it ‘a verie proper pyle buylt uppon a Rocke’ with the town once on its "
   "north side and now nearly all on the south; a west gatehouse with porter’s lodge, outer and inner gates and two "
   "portcullises, ‘all now utterlie decayed’; over the inner gate the exchequer, fourteen feet square, with a prison house "
   "under it; walls with a watch tower and turrets; a castle green of half an acre; in the main building a round tower over a "
   "strong prison called Brenhinock; a hall 45 feet by 20 with a chimney, and under it a large room called the Coining House, "
   "from which a stair led to a walk called the Queen’s Arbour with a round turret at its east corner; a tower at each end of "
   "the hall; a chapel 24 feet by 16; a great chamber 34 feet by 14; another chamber, a pantry and a kitchen with three "
   "chimneys; an inner court seventy feet square with a well; in the castle green or outer court the justices of the Great "
   "Sessions for Pembrokeshire opened their sessions, and judgements on life and death were given there.",
   "Yn 1479 gorchmynnodd Edward, Tywysog Cymru, wario elw’r arglwyddiaeth ar drwsio’r castell, ond roedd wedi dadfeilio "
   "erbyn teyrnasiad Elisabeth; mae arolwg 11 Mai 1577 yn ei alw’n ‘a verie proper pyle buylt uppon a Rocke’, a’r dref unwaith "
   "i’r gogledd iddo ac yn awr bron i gyd i’r de; porthdy gorllewinol gyda chaban porthor, porth allanol a mewnol a dau "
   "borthcwlis, ‘all now utterlie decayed’; uwchben y porth mewnol y siecr, pedair troedfedd ar ddeg yn sgwâr, gyda charchar "
   "oddi tano; muriau gyda thŵr gwylio a thyredau; lawnt castell o hanner erw; yn y prif adeilad tŵr crwn uwchben carchar "
   "cryf o’r enw Brenhinock; neuadd 45 troedfedd wrth 20 gyda simnai, ac oddi tani ystafell fawr o’r enw’r Coining House, ac "
   "ohoni grisiau i rodfa o’r enw’r Queen’s Arbour gyda thyred crwn yn ei chornel ddwyreiniol; tŵr ar bob pen i’r neuadd; capel "
   "24 troedfedd wrth 16; siambr fawr 34 troedfedd wrth 14; siambr arall, pantri a chegin â thair simnai; cwrt mewnol saith "
   "deg troedfedd yn sgwâr gyda ffynnon; ar lawnt y castell neu’r cwrt allanol yr agorai ustusiaid y Sesiwn Fawr dros Sir "
   "Benfro eu sesiynau, a rhoddid barn bywyd a marwolaeth yno.",
   _AO + "historyofhaverfo00brow")
_s("cb16-brown-civilwar", "Brown, History of Haverfordwest", "Brown, History of Haverfordwest",
   "The History of Haverfordwest, pp. 33–35: the Civil War and the order to demolish", *_BROWN,
   "The castle was held for the King; after Pill Fort fell in February 1644 the Royalists fled and the town fell to Laugharne "
   "without a shot; on 13 July 1644 Gerard retook the castle; on 1 August 1645 Laugharne overthrew the King’s forces near "
   "Haverfordwest (Colby Moor); the town was taken the next day, a Saturday, but a small garrison stayed in the castle; on "
   "Monday the attack began, ‘but much ammunition was spent to little purpose’, and on Tuesday the castle was stormed; the "
   "order of 12 July 1648, kept by the Corporation, told the mayor and aldermen to summon the hundred of Rhos and the townsmen "
   "to ‘demolish the works, walls and towers of the said castle’, with Cromwell’s postscript ‘If a speedy course bee not taken "
   "to fulfill the com’ands of this Warrant, I shall be necessitated to consider of settling a garrison’; on 14 July Cromwell "
   "called in the hundreds of Dungleddy, Dewisland, Kemes, Roose and Kilgerran; the greater part of the keep remains; a "
   "Parliamentary survey of 1653 calls it a ruinous castle of about two acres with the ditch, the site occupied by a shoemaker, "
   "the old walls valued at ten pounds because good stone could be quarried near the town as cheaply.",
   "Daliwyd y castell dros y brenin; wedi cwymp caer Pill yn Chwefror 1644 ffodd y Brenhinwyr a syrthiodd y dref i Laugharne "
   "heb ergyd; ar 13 Gorffennaf 1644 ailgipiodd Gerard y castell; ar 1 Awst 1645 gorchfygodd Laugharne luoedd y brenin ger "
   "Hwlffordd (Rhos Colby); cymerwyd y dref drannoeth, dydd Sadwrn, ond arhosodd garsiwn bach yn y castell; ddydd Llun "
   "dechreuodd yr ymosodiad, ‘but much ammunition was spent to little purpose’, a dydd Mawrth rhuthrwyd y castell; gorchmynnodd "
   "y warant ar 12 Gorffennaf 1648, a gedwir gan y Gorfforaeth, i’r maer a’r henaduriaid alw cantref Rhos a phobl y dref i "
   "ddymchwel ‘the works, walls and towers of the said castle’, gydag ôl-nodyn Cromwell, ‘If a speedy course bee not taken to "
   "fulfill the com’ands of this Warrant, I shall be necessitated to consider of settling a garrison’; ar 14 Gorffennaf galwodd "
   "Cromwell gantrefi Daugleddau, Pebidiog, Cemais, Rhos a Chilgerran i helpu; mae’r rhan fwyaf o’r gorthwr yn aros; mae "
   "arolwg y Senedd yn 1653 yn ei alw’n gastell adfeiliedig o tua dwy erw gyda’r ffos, a chrydd yn byw ar y safle, a’r hen "
   "furiau’n werth deg punt am fod cerrig da i’w cloddio ger y dref yr un mor rhad.",
   _AO + "historyofhaverfo00brow")
_s("cb16-brown-1914", "Brown, History of Haverfordwest", "Brown, History of Haverfordwest",
   "The History of Haverfordwest, notes: the excavation of April 1914", *_BROWN,
   "In April 1914 the Pembrokeshire Association for the Preservation of Ancient Monuments dug the courtyard of Haverfordwest "
   "Castle to a depth of 13 feet looking for the supposed passage, but found none; the dungeon under the Brehinock Tower was "
   "found and explored, 16 feet below the lowest floor of the tower; a shoulder-headed doorway in the tower was opened and a "
   "well-built stair leading straight up into the castle was cleared, passing through a wall 7 feet thick.",
   "Yn Ebrill 1914 cloddiodd Cymdeithas Sir Benfro er Diogelu Henebion gwrt castell Hwlffordd i ddyfnder o 13 troedfedd i "
   "chwilio am y twnnel tybiedig, ond ni chafwyd dim; cafwyd ac archwiliwyd y daeargell dan Dŵr Brehinock, 16 troedfedd dan "
   "lawr isaf y tŵr; agorwyd drws pen-ysgwydd yn y tŵr a chlirio grisiau wedi’u hadeiladu’n dda yn arwain yn syth i fyny i’r "
   "castell, trwy fur 7 troedfedd o drwch.",
   _AO + "historyofhaverfo00brow")
_s("cb16-gerald-robber", "Gerald, Itinerary", "Gerallt, Itinerary",
   "The Itinerary through Wales, book I, chapter 11, p. 77: the robber in the castle of Haverford",
   "Giraldus Cambrensis, trans. Sir Richard Colt Hoare (Everyman’s Library, London: J. M. Dent); Internet Archive",
   "Giraldus Cambrensis, cyf. Syr Richard Colt Hoare (Everyman’s Library, Llundain: J. M. Dent); Internet Archive",
   "‘A circumstance happened in the castle of Haverford during our time’: a famous robber, fettered in one of its towers, was "
   "often visited by three boys, the son of the earl of Clare and two others, one the son of the lord of the castle and the "
   "other his grandson, sent there for their education, for whom he made arrows; brought out of his dungeon at their request, "
   "he waited until the gaoler was away, closed the door and shut himself in with the boys, and with an uplifted axe "
   "threatened their lives ‘until indemnity and security were assured to him in the most ample manner’.",
   "‘Digwyddodd peth yng nghastell Hwlffordd yn ein hamser ni’: byddai tri bachgen yn ymweld yn aml â lleidr enwog a oedd "
   "mewn gefynnau yn un o’i dyrau, sef mab iarll Clare a dau arall, un yn fab i arglwydd y castell a’r llall yn ŵyr iddo, a "
   "anfonwyd yno i’w haddysg, a gwnâi yntau saethau iddynt; wedi’i ddwyn o’i ddaeargell ar eu cais, arhosodd nes bod y ceidwad "
   "i ffwrdd, caeodd y drws a’i gloi ei hun i mewn gyda’r bechgyn, a chyda bwyell wedi’i chodi bygythiodd eu bywydau ‘nes "
   "sicrhau iddo bardwn a diogelwch yn y modd llawnaf’.",
   "https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt")
_s("cb16-fenton-hwest", "Fenton, Historical Tour", "Fenton, Historical Tour",
   "A Historical Tour through Pembrokeshire, pp. 204–206: Haverfordwest", *_FEN,
   "Haverfordwest, once the capital of the Flemings’ lands, was on the frontier of their territory, on a navigable river, "
   "commanding the hill country from which alone they feared attack; fortified by a very strong castle on a rocky height "
   "over the town and the river, with an embattled wall and four gates, three of which Fenton remembered standing; he ascribes "
   "the castle to Gilbert, Earl of Clare, about 1113, and says Giraldus’s story of the earl’s son as a boy in the castle shows "
   "that the earl sometimes lived there; Richard fitz Tancred was made castellan; little more than the keep remained, with "
   "elegant pointed windows on the east side towards the estuary, which seemed to have held the chapel and the state rooms; "
   "the castle once took in the whole ridge from St Martin’s eastward to the river, with a deep ravine on either side; the "
   "keep was now the county gaol, and Fenton wished every castle in a county town were put to the same use rather than "
   "building a new prison.",
   "Roedd Hwlffordd, a fu’n brifddinas tiroedd y Ffleminiaid, ar ffin eu tiriogaeth, ar afon fordwyol, yn gwylio’r "
   "ucheldir, yr unig fan yr ofnent ymosodiad ohono; fe’i cadarnhawyd gan gastell cryf iawn ar uchelfan greigiog uwchben y "
   "dref a’r afon, gyda mur castellog a phedwar porth, a chofiai Fenton dri ohonynt yn sefyll; mae’n priodoli’r castell i "
   "Gilbert, Iarll Clare, tua 1113, ac yn dweud bod stori Gerallt am fab yr iarll yn fachgen yn y castell yn dangos bod yr "
   "iarll yn byw yno weithiau; gwnaed Richard fitz Tancred yn gwnstabl; nid oedd fawr mwy na’r gorthwr ar ôl, gyda ffenestri "
   "pigfain cain ar yr ochr ddwyreiniol tua’r aber, a ddaliai’r capel a’r ystafelloedd crand, mae’n debyg; bu’r castell unwaith "
   "yn cwmpasu’r holl grib o Sant Martin tua’r afon, gyda cheunant dwfn bob ochr; carchar y sir oedd y gorthwr bellach, a "
   "dymunai Fenton weld pob castell mewn tref sirol yn cael yr un defnydd yn hytrach na chodi carchar newydd.",
   _AO + "b22013179")
_s("cb16-phil-hwest-1644", "Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 209–211: Pill and Haverfordwest, 1644", *_PHIL,
   "The fort at Pill was attacked from the water by seamen under Captain Willoughby and surrendered under a flag of truce, with "
   "eighteen great guns and the Bristol ships; the news struck consternation into the Royalists at Haverfordwest, among them "
   "Major-General Sir Henry Vaughan, the governor Sir John Stepney and the High Sheriff; ‘a story is related of them’ that a "
   "herd of cattle seen on a hill above the town in the twilight was taken for soldiers, and they left in haste; Haverfordwest "
   "fell to Colonel Laugharne the next morning ‘without a shot being fired’, and within two days Roch Castle surrendered.",
   "Ymosodwyd ar gaer Pill o’r dŵr gan forwyr dan y Capten Willoughby, ac ildiodd dan faner cadoediad, gyda deunaw gwn mawr "
   "a llongau Bryste; trawodd y newydd fraw ar y Brenhinwyr yn Hwlffordd, yn eu plith yr Uwchfrigadydd Syr Henry Vaughan, y "
   "llywodraethwr Syr John Stepney a’r Uchel Siryf; ‘adroddir stori amdanynt’ i yr o wartheg a welwyd ar fryn uwchben y dref yn "
   "y cyfnos gael ei chymryd am filwyr, ac iddynt adael ar frys; syrthiodd Hwlffordd i’r Cyrnol Laugharne fore trannoeth ‘heb "
   "danio ergyd’, ac o fewn deuddydd ildiodd Castell Roch.",
   _AO + "memoirsofcivilwa01philiala")
_s("cb16-phil-hwest-1648", "Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, p. 416: Haverfordwest Castle to be demolished, 1648", *_PHIL,
   "Cromwell did not want the castle of Haverfordwest to be held by ill-affected persons, so he had the county commissioners "
   "order its demolition the day after Pembroke fell, adding in his own hand that if a speedy course were not taken he would "
   "consider settling a garrison; the mayor and corporation set workmen to it, but without powder to blow it up the work would "
   "cost a huge sum and take a long time, so they asked for powder and for the whole county to share the work; on the 14th "
   "Cromwell authorised them to call in the people of all the hundreds of the county.",
   "Nid oedd Cromwell am i gastell Hwlffordd fod yn nwylo pobl elyniaethus, felly parodd i gomisiynwyr y sir orchymyn ei "
   "ddymchwel y diwrnod wedi cwymp Penfro, gan ychwanegu yn ei law ei hun y byddai’n ystyried gosod garsiwn os na weithredid yn "
   "gyflym; rhoddodd y maer a’r gorfforaeth weithwyr ar y gwaith, ond heb bowdr i’w chwythu byddai’n costio swm enfawr ac yn "
   "cymryd amser hir, felly gofynasant am bowdr ac i’r holl sir rannu’r gwaith; ar y 14eg rhoddodd Cromwell hawl iddynt alw ar "
   "bobl holl gantrefi’r sir.",
   _AO + "memoirsofcivilwa01philiala")
_s("cb16-lloyd-caradog", "Lloyd, History of Wales, ii", "Lloyd, Hanes Cymru, ii",
   "A History of Wales, vol. II, p. 592: Caradog the hermit and Tancard of Haverford", *_LLOYD,
   "Caradog suffered much from the hostility of Tancard, the castellan of Haverford, but held his ground until his death on "
   "13 April 1124; his learning was renowned through Wales, and so great was the repute of his sanctity that Tancard, for all "
   "his enmity, would not let the body be taken to St Davids for burial, lest such relics be lost to the neighbourhood, and "
   "portents were needed to make him give way; Caradog was buried in the north transept of the cathedral; Lloyd places his "
   "hermitage at Haroldston, close to the town, where ‘Caradog’s Well’ long had an annual fair.",
   "Dioddefodd Caradog lawer gan elyniaeth Tancard, cwnstabl Hwlffordd, ond daliodd ei dir hyd ei farw ar 13 Ebrill 1124; "
   "roedd ei ddysg yn enwog drwy Gymru, a chymaint oedd bri ei sancteiddrwydd fel na adawai Tancard, er ei holl elyniaeth, i’r "
   "corff gael ei gludo i Dyddewi i’w gladdu, rhag colli’r fath greiriau o’r ardal, a bu raid wrth arwyddion cyn iddo ildio; "
   "claddwyd Caradog yng nghroes ogleddol yr eglwys gadeiriol; mae Lloyd yn gosod ei feudwyfa yn Haroldston, yn ymyl y dref, "
   "lle bu ffair flynyddol o gwmpas ‘Ffynnon Garadog’.",
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")
_s("cb16-lloyd-robert", "Lloyd, History of Wales, ii", "Lloyd, Hanes Cymru, ii",
   "A History of Wales, vol. II, p. 633: Robert fitz Richard of Haverford", *_LLOYD,
   "Robert fitz Richard of Haverford was the chief magnate of Rhos, having inherited a proud position from his father, Richard "
   "fitz Tancard; he founded under the shadow of his castle a priory of Austin canons, and King John had lately given him the "
   "keeping of Cardigan castle; in 1210, for some unknown offence, he was deprived of all he had, and in 1211 he died an exile "
   "in a foreign land; in 1207 John had granted him his port of Milford at Haverford, a Sunday market and a yearly fair in May.",
   "Robert fitz Richard o Hwlffordd oedd prif ŵr Rhos, wedi etifeddu safle balch gan ei dad, Richard fitz Tancard; sefydlodd "
   "briordy o ganoniaid Awstin yng nghysgod ei gastell, ac yn ddiweddar roedd y Brenin John wedi rhoi gofal castell Aberteifi "
   "iddo; yn 1210, am ryw drosedd anhysbys, collodd y cyfan oedd ganddo, ac yn 1211 bu farw’n alltud mewn gwlad estron; yn 1207 "
   "roedd John wedi rhoi iddo borthladd Aberdaugleddau yn Hwlffordd, marchnad ar y Sul a ffair flynyddol ym mis Mai.",
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")
_s("cb16-lloyd-gerald-tenby", "Lloyd, History of Wales, ii", "Lloyd, Hanes Cymru, ii",
   "A History of Wales, vol. II, p. 557: Gerald of Wales and his churches", *_LLOYD,
   "Gerald became archdeacon of Brecon in 1175, with a residence at Llanddew and the golden prebend of Mathry in Pebidiog; other "
   "churches he is known to have held are Llanwnda, Angle and Tenby.",
   "Daeth Gerallt yn archddiacon Aberhonddu yn 1175, gyda thrigfan yn Llanddew a phrebend euraid Mathri ym Mhebidiog; eglwysi "
   "eraill y gwyddys iddo eu dal yw Llanwnda, Angl a Dinbych-y-pysgod.",
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")
_s("cb16-lloyd-1217", "Lloyd, History of Wales, ii", "Lloyd, Hanes Cymru, ii",
   "A History of Wales, vol. II, p. 653: Llywelyn before Haverford, 1217", *_LLOYD,
   "Having forded the Western Cleddau at Wolfsdale, Llywelyn was preparing to assault Haverford when Iorwerth, the canon of "
   "Talley who had been made bishop of St Davids, intervened for peace and persuaded him to retire on receiving twenty-four "
   "hostages from the burgesses, as a pledge that they would submit to his rule or else pay him a fine of 1,000 marks before "
   "Michaelmas.",
   "Wedi rhydio Cleddau Wen yn Wolfsdale, roedd Llywelyn yn paratoi i ymosod ar Hwlffordd pan ymyrrodd Iorwerth, canon "
   "Talyllychau a wnaed yn esgob Tyddewi, er mwyn heddwch, a’i berswadio i encilio wedi derbyn pedwar gwystl ar hugain gan y "
   "bwrdeisiaid, yn addewid y byddent yn ymostwng i’w lywodraeth neu’n talu dirwy o 1,000 o farciau iddo cyn Gŵyl Fihangel.",
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")
_s("cb16-lloyd-1257", "Lloyd, History of Wales, ii", "Lloyd, Hanes Cymru, ii",
   "A History of Wales, vol. II, p. 720: after the victory of 1257", *_LLOYD,
   "After their victory the Welsh made haste to reap its fruits: the castles of Laugharne, Llansteffan and Narberth were "
   "carried by storm, and at midsummer the northern leader came south again; with the Maredudds and Rhys Fychan he ravaged "
   "Cemais and took its castle of Newport, raided Rhos and threatened Haverford, and in the middle of July attacked Glamorgan "
   "and destroyed Earl Richard’s castle of Llangynwyd.",
   "Wedi eu buddugoliaeth brysiodd y Cymry i fedi ei ffrwyth: cipiwyd cestyll Talacharn, Llansteffan ac Arberth trwy ruthr, "
   "ac erbyn canol haf daeth arweinydd y gogledd i’r de eto; gyda’r ddau Faredudd a Rhys Fychan anrheithiodd Gemais a chipio ei "
   "chastell, Trefdraeth, ysbeilio Rhos a bygwth Hwlffordd, ac yng nghanol Gorffennaf ymosod ar Forgannwg a dinistrio castell "
   "Llangynwyd yr Iarll Richard.",
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

# ---------- Narberth ----------
_s("cb16-cadw-sam-narberth", "Cadw", "Cadw", "Narberth Castle (scheduled monument PE040)", *_SAMBY,
   "A castle on a steep-sided spur over the fording point of Narberth Brook: a sub-rectangular enclosure about 50 metres "
   "north to south, with fragmentary limestone curtain walls and a round drum tower at each corner, of which only the two "
   "southern, each of three storeys, stand high; a small D-shaped turret midway along the west side and a larger D-shaped "
   "tower on the east; against the south curtain a large two-storey great hall, making an L with a two-storey vaulted building "
   "on the east; entered from the north over a ditch, beyond which there may have been an outer ward; the defences mid to late "
   "13th century, the domestic buildings from about 1300; earthworks may belong to a first castle of about 1100, first "
   "recorded in 1116 when burnt and taken by the Welsh; perhaps attacked again in 1159, partly destroyed twice by Llywelyn ab "
   "Iorwerth in 1215 and 1220; held by Roger Mortimer from 1247 and completely destroyed in 1257 in the rising of the Welsh "
   "under Llywelyn ap Gruffudd; probably timber until then, and rebuilt in stone, probably by Mortimer, with repairs after a "
   "minor attack in 1299; an inventory survives from 1330; in decay by 1424; a detailed survey of 1539 shows it fully "
   "occupied, manorial courts were held there well into the 16th century, and it was abandoned some time after 1677.",
   "Castell ar sbardun serth uwchben rhyd Nant Arberth: lloc tua 50 metr o’r gogledd i’r de, gyda darnau o lenfuriau calchfaen "
   "a thŵr drwm crwn ar bob cornel, a dim ond y ddau ddeheuol, tri llawr yr un, sy’n sefyll yn uchel; tyred bach siâp D hanner "
   "ffordd ar hyd yr ochr orllewinol a thŵr mwy siâp D ar y dwyrain; yn erbyn y llenfur deheuol neuadd fawr ddeulawr, yn "
   "ffurfio L gydag adeilad deulawr â chromen ar y dwyrain; mynedfa o’r gogledd dros ffos, ac efallai ward allanol y tu hwnt "
   "iddi; yr amddiffynfeydd o ganol i ddiwedd y 13eg ganrif, yr adeiladau domestig o tua 1300 ymlaen; efallai fod y "
   "gwrthgloddiau’n perthyn i gastell cyntaf o tua 1100, a gofnodwyd gyntaf yn 1116 pan losgwyd a chipiwyd ef gan y Cymry; "
   "efallai iddo gael ei ymosod eto yn 1159, a’i ddinistrio’n rhannol ddwywaith gan Lywelyn ab Iorwerth yn 1215 a 1220; yn "
   "nwylo Roger Mortimer o 1247 a’i ddinistrio’n llwyr yn 1257 yng ngwrthryfel y Cymry dan Lywelyn ap Gruffudd; pren, mae’n "
   "debyg, tan hynny, a’i ailgodi mewn carreg, gan Mortimer yn ôl pob tebyg, gyda thrwsio wedi ymosodiad bach yn 1299; mae "
   "rhestr o 1330 wedi goroesi; yn dadfeilio erbyn 1424; mae arolwg manwl o 1539 yn dangos ei fod yn llawn, cynhaliwyd llysoedd "
   "maenor yno ymhell i’r 16eg ganrif, ac fe’i gadawyd rywbryd wedi 1677.",
   _SAM + "478")
_s("cb16-cadw-lb-narberth", "Cadw", "Cadw", "Narberth Castle (listed building 6473, Grade I)", *_LBBY,
   "Grade I, listed 25 September 1951, on a scarped rise over the valley and river crossing south of the town; a single-ward "
   "stone castle built soon after 1257, following the destruction of Sentence Castle by Llywelyn ap Gruffudd; burnt in 1299 "
   "and rebuilt; granted to Sir Rhys ap Thomas in 1516; back to the Crown in 1531 on the attainder of Sir Rhys ap Gruffudd, "
   "when said to be in decay, yet inhabited as late as 1657; a half-moon outwork covers the south front; the south-east tower "
   "held the bakehouse and chapel, the south-west tower the larder with two chambers over; to the north the kitchens with a "
   "hall over; on the east a vaulted cellar with traces of the window of the great chamber above, and a tower with two "
   "garderobes, the buttery with two chambers over; the site of the great tower with its forebuilding and the gatehouse lies "
   "hidden at the north end; sources include the survey of 1531 in the Public Record Office.",
   "Gradd I, a restrwyd 25 Medi 1951, ar godiad serth uwchben y dyffryn a’r groesfan afon i’r de o’r dref; castell carreg un "
   "ward a godwyd yn fuan wedi 1257, wedi i Lywelyn ap Gruffudd ddinistrio Castell Sentence; llosgwyd yn 1299 a’i ailgodi; "
   "rhoddwyd i Syr Rhys ap Thomas yn 1516; yn ôl i’r Goron yn 1531 pan ddifreiniwyd Syr Rhys ap Gruffudd, pan ddywedid ei fod "
   "yn dadfeilio, ond roedd pobl yn byw ynddo mor ddiweddar â 1657; gwaith allanol hanner lleuad yn gwarchod y ffrynt deheuol; "
   "yn y tŵr de-ddwyreiniol roedd y popty a’r capel, yn y tŵr de-orllewinol y pantri a dwy siambr uwchben; i’r gogledd y "
   "ceginau gyda neuadd uwchben; ar y dwyrain seler â chromen ac olion ffenestr y siambr fawr uwchben, a thŵr gyda dau "
   "dŷ bach, y bwtri a dwy siambr uwchben; mae safle’r tŵr mawr gyda’i flaenadeilad a’r porthdy ynghudd ym mhen gogleddol y "
   "safle; ymhlith y ffynonellau mae arolwg 1531 yn yr Archifdy Gwladol.",
   _LB + "6473")
_s("cb16-fenton-narberth", "Fenton, Historical Tour", "Fenton, Historical Tour",
   "A Historical Tour through Pembrokeshire, pp. 306–309: Narberth", *_FEN,
   "The ruins small but very picturesque; from the outline of the walls it was once a large pile stretching along its ridge "
   "towards the town, stopping one of the most frequented passes of the county, ‘well calculated for defence, though on that "
   "account more exposed to attack. No wonder then that it frequently felt the fury of the Welsh princes’; Arnulph de "
   "Montgomery gave the place to a knight named Stephen Perrott, who raised slighter defences on the ridge between Narberth "
   "and Templeton, perhaps the works ‘over-against Arberth’ levelled by Gruffudd ap Rhys; his son Sir Andrew Perrott founded "
   "the town and its church of St Andrew and built a castle garrisoned with Flemings; in the Mabinogion Pwyll, Prince of Dyfed, "
   "sets out from his palace at Arberth to hunt in the vale of Cych, so there was a princely seat here before, and the Normans "
   "chose the spots the princes of the country had used; the castle passed to Roger, Earl of March, in Edward III’s time, to "
   "the Crown on his attainder, back to his grandson and on to Richard, Duke of York, who granted it to the Bishop of St Davids "
   "and Gruffudd ap Nicholas, grandfather of Sir Rhys ap Thomas; with the Crown from 1 Edward IV until 7 Henry VIII, when it was "
   "granted to Sir Rhys ap Thomas ‘in recompense for his good services in the wars, as well in England and Wales as beyond seas "
   "done’; forfeited on the attainder of Rhys ap Gruffudd; Leland called it ‘a praty pile of old Sir Rees’s’; inhabited as late "
   "as 1657, and a bond of 1677 to ‘Richard Castle, of Narberth Castle’, probably a tenant of Slebech; in 4 James II Sir John "
   "Barlow obtained a patent for a market and fairs.",
   "Mae’r adfeilion yn fach ond yn hardd iawn; o amlinell y muriau bu unwaith yn adeilad mawr yn ymestyn ar hyd ei grib tua’r "
   "dref, yn cau un o fylchau prysuraf y sir, ‘wedi’i gynllunio’n dda i’w amddiffyn, er yn fwy agored i ymosodiad oherwydd "
   "hynny. Nid rhyfedd felly iddo deimlo cynddaredd tywysogion Cymru mor aml’; rhoddodd Arnulph de Montgomery y lle i farchog "
   "o’r enw Stephen Perrott, a gododd amddiffynfeydd ysgafnach ar y grib rhwng Arberth a Templeton, efallai’r gwaith ‘gyferbyn "
   "ag Arberth’ a fwriwyd i lawr gan Ruffudd ap Rhys; sefydlodd ei fab Syr Andrew Perrott y dref a’i heglwys i Sant Andreas a "
   "chodi castell gyda garsiwn o Ffleminiaid; yn y Mabinogion mae Pwyll, Pendefig Dyfed, yn cychwyn o’i lys yn Arberth i hela "
   "yng Nglyn Cuch, felly roedd llys tywysogaidd yma o’r blaen, a dewisodd y Normaniaid y mannau a ddefnyddiai tywysogion y "
   "wlad; aeth y castell i Roger, Iarll y Mers, yn amser Edward III, i’r Goron pan ddifreiniwyd ef, yn ôl i’w ŵyr ac ymlaen i "
   "Risiart, Dug Efrog, a’i rhoddodd i Esgob Tyddewi ac i Ruffudd ap Nicolas, taid Syr Rhys ap Thomas; gyda’r Goron o "
   "flwyddyn gyntaf Edward IV hyd seithfed Harri VIII, pan roddwyd ef i Syr Rhys ap Thomas ‘yn dâl am ei wasanaeth da yn y "
   "rhyfeloedd, yn Lloegr a Chymru a thros y môr’; fforffedwyd pan ddifreiniwyd Rhys ap Gruffudd; galwodd Leland ef ‘a praty "
   "pile of old Sir Rees’s’; roedd pobl yn byw ynddo mor ddiweddar â 1657, a cheir bond o 1677 i ‘Richard Castle, of Narberth "
   "Castle’, tenant i Slebets, mae’n debyg; ym mhedwaredd flwyddyn Iago II cafodd Syr John Barlow hawl i farchnad a ffeiriau.",
   _AO + "b22013179")
_s("cb16-lewis-narberth", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Narberth", *_LEWIS,
   "In ancient records Arberth, and still so called by the Welsh; Pwyll Pendefig of the royal house of Dyfed set out from "
   "his palace here to hunt in the vale of Cych; Stephen Perrot’s first fortress on Camp Hill, destroyed by Gruffudd ap Rhys; "
   "Sir Andrew Perrot’s castle commanding the pass of the valley, garrisoned with Flemings; ‘In 1256 it was taken, and the "
   "fortifications destroyed, by Llewelyn ab Grufydd, Prince of North Wales; but it seems to have recovered’; generally held "
   "by the Crown or great peers until Henry VIII gave it to Sir Rhys ap Thomas, when it was in good repair, Leland calling it "
   "‘a praty pile of old Sir Rees’; habitable until 1657; seen from the heights with its church and the ivy-mantled remains of "
   "its castle the town makes ‘a prominent and highly interesting object’.",
   "Arberth yn yr hen gofnodion, a dyna’i enw gan y Cymry o hyd; cychwynnodd Pwyll Pendefig o dŷ brenhinol Dyfed o’i lys yma "
   "i hela yng Nglyn Cuch; caer gyntaf Stephen Perrot ar Camp Hill, a ddinistriwyd gan Ruffudd ap Rhys; castell Syr Andrew "
   "Perrot yn gwylio bwlch y dyffryn, gyda garsiwn o Ffleminiaid; ‘Yn 1256 fe’i cipiwyd, a’r amddiffynfeydd eu dinistrio, gan "
   "Lewelyn ap Gruffudd, Tywysog Gogledd Cymru; ond ymddengys iddo adfer’; yn nwylo’r Goron neu arglwyddi mawr gan amlaf nes "
   "i Harri VIII ei roi i Syr Rhys ap Thomas, pan oedd mewn cyflwr da, a Leland yn ei alw’n ‘a praty pile of old Sir Rees’; "
   "modd byw ynddo hyd 1657; o’r bryniau, gyda’i eglwys a gweddillion ei gastell dan eiddew, mae’r dref yn ‘wrthrych amlwg a "
   "diddorol iawn’.",
   _BHO + "pp242-255")
_s("cb16-laws-1257", "Laws, Little England beyond Wales", "Laws, Little England beyond Wales",
   "The History of Little England beyond Wales, pp. 165–166: the raids of 1253 and 1257", *_LAWS,
   "After the English defeat at ‘Kemereu in Strathtewy’ (Cymerau), where Stephen Bauzan and many of his men fell, Maredudd with "
   "his victorious Welshmen marched into Pembrokeshire and destroyed the castles of Llansteffan, Laugharne, Arberth and Maen "
   "(Maenclochog?); in this raid the Welsh seem to have plundered the Pembrokeshire salt-works, valuable because King Henry had "
   "earlier destroyed the Welsh brine-works; in March 1253 a force from Pembroke and Rhos sent into Cemais was driven off by the "
   "Welsh with the loss of many men and all its plunder, and Henry Wygan (Wogan), constable of Arberth, was among the slain.",
   "Wedi gorchfygiad y Saeson yn ‘Kemereu in Strathtewy’ (Cymerau), lle syrthiodd Stephen Bauzan a llawer o’i wŷr, "
   "gorymdeithiodd Maredudd a’i Gymry buddugol i Sir Benfro a dinistrio cestyll Llansteffan, Talacharn, Arberth a Maen "
   "(Maenclochog?); yn y cyrch hwn ymddengys i’r Cymry ysbeilio gweithfeydd halen Sir Benfro, a oedd yn werthfawr am fod y "
   "Brenin Harri wedi dinistrio gweithfeydd heli’r Cymry ynghynt; ym Mawrth 1253 gyrrwyd llu o Benfro a Rhos a anfonwyd i "
   "Gemais ymaith gan y Cymry gan golli llawer o wŷr a’r holl ysbail, a lladdwyd Henry Wygan (Wogan), cwnstabl Arberth.",
   _AO + "b21781023")
_s("cb16-laws-rhys", "Laws, Little England beyond Wales", "Laws, Little England beyond Wales",
   "The History of Little England beyond Wales, pp. 228, 232 and 238–239: Sir Rhys ap Thomas and Rhys ap Gruffudd", *_LAWS,
   "The lordship of Narberth was granted to Rhys ap Thomas; in 1507 he held a tournament at Carew castle with almost regal "
   "pomp in honour of the patron saint of the Order of the Garter; his work at Narberth has nearly disappeared, and from what "
   "remains it seems to have been only restoration; among the charges against his grandson Rice Griffith (Rhys ap Gruffudd) "
   "was that he had mortgaged his lordships of Carew and Narberth to Robert White, citizen and clothier of London, for two "
   "thousand pounds, so as to go secretly into Scotland, and that he had taken the name Rice ap Griffith Fitz Urien; Rhys "
   "pleaded not guilty, denied the mortgage, having no need of such a sum, and said the name Fitz Urien was his by right as a "
   "lineal descendant of Urien.",
   "Rhoddwyd arglwyddiaeth Arberth i Rys ap Thomas; yn 1507 cynhaliodd dwrnamaint yng nghastell Caeriw gyda rhwysg bron yn "
   "frenhinol er anrhydedd i nawddsant Urdd y Gardas; mae ei waith yn Arberth bron wedi diflannu, ac o’r hyn sydd ar ôl "
   "ymddengys mai adfer yn unig ydoedd; ymhlith y cyhuddiadau yn erbyn ei ŵyr Rhys ap Gruffudd roedd iddo forgeisio "
   "arglwyddiaethau Caeriw ac Arberth i Robert White, dinesydd a dilledydd o Lundain, am ddwy fil o bunnoedd, er mwyn mynd yn "
   "ddirgel i’r Alban, ac iddo gymryd yr enw Rhys ap Gruffudd Fitz Urien; plediodd Rhys yn ddieuog, gwadu’r morgais, gan nad "
   "oedd angen y fath swm arno, a dweud mai ei eiddo ef o hawl oedd yr enw Fitz Urien, yn ddisgynnydd uniongyrchol i Urien.",
   _AO + "b21781023")

# ---------- Tenby ----------
_s("cb16-cadw-sam-tenby", "Cadw", "Cadw", "Tenby Castle (scheduled monument PE163)", *_SAMBY,
   "The castle occupies a large steep-sided promontory on the coast dividing the north and south beaches of Tenby, joined at "
   "its narrow neck to the medieval town walls; first mentioned in the twelfth century, and in the 13th century part of the "
   "lordship of Pembroke; ruinous, with a gate tower and D-shaped barbican at the south-west entrance, on the summit a round "
   "central watch tower about 5.8 metres across with a square stair turret, defensive walls and parts of domestic buildings; "
   "short lengths of embattled curtain wall are exposed at low tide.",
   "Mae’r castell ar bentir mawr serth ar yr arfordir sy’n rhannu traethau gogleddol a deheuol Dinbych-y-pysgod, wedi’i "
   "gysylltu wrth ei wddf cul â muriau canoloesol y dref; fe’i crybwyllir gyntaf yn y ddeuddegfed ganrif, ac yn y 13eg ganrif "
   "roedd yn rhan o arglwyddiaeth Penfro; adfail, gyda thŵr porth a barbican siâp D wrth y fynedfa dde-orllewinol, ar y copa "
   "dŵr gwylio crwn canolog tua 5.8 metr ar draws gyda thyred grisiau sgwâr, muriau amddiffyn a rhannau o adeiladau domestig; "
   "gwelir darnau byr o lenfur castellog ar drai.",
   _SAM + "2037")
_s("cb16-lewis-tenby", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Tenby (Dynbych-y-Pyscod), the history", *_LEWIS,
   "A fishing town of the ancient Britons from a very remote period; by George Owen, Henry I placed the Flemings under Gerald "
   "de Windsor, governor of Pembroke Castle, and to protect themselves they built Tenby, Pembroke and Haverfordwest and "
   "fortified them with strong walls; in 1150 Cadell, hunting nearby, was ambushed by men of Tenby but defended himself, "
   "killed several and escaped, badly wounded; two years later his brothers Maredudd and Rhys scaled the walls, surprised the "
   "castle and put most of the garrison to the sword; during the minority of Isabel, Countess of Pembroke, the castle was "
   "attacked by Maelgwn and Hywel, who destroyed the fortress and burned the town; William Marshal repaired the castle; "
   "Walter Marshal planned to restore the town and build a church and almshouse, and Warren de Munchensy finished his plans "
   "after his death in 1246; in 1458 Jasper, Earl of Pembroke, had the wall-walk widened and the moat deepened and broadened; "
   "Henry, Earl of Richmond, and his mother sought shelter in the castle, brought by David ab Thomas from Pembroke, were cared "
   "for by the mayor and sailed for Brittany with Jasper; against the Armada the walls were restored and the queen’s initials "
   "with the date 1588 are still visible; in 1644 Colonel Laugharne besieged the town, defended three days by Colonel Gwyn, "
   "until a breach was made and it was stormed, with the governor, the high sheriff and three hundred men taken; in 1648 a "
   "garrison of three hundred with twenty-five guns held out five days against Colonels Read and Constable.",
   "Tref bysgota’r hen Frythoniaid o gyfnod pell iawn; yn ôl George Owen, rhoddodd Harri I y Ffleminiaid dan Gerallt de "
   "Windsor, ceidwad castell Penfro, ac i’w diogelu eu hunain codasant Ddinbych-y-pysgod, Penfro a Hwlffordd a’u cadarnhau â "
   "muriau cryf; yn 1150 rhuthrodd gwŷr Dinbych-y-pysgod ar Gadell pan oedd yn hela gerllaw, ond amddiffynnodd ei hun, lladd "
   "amryw a dianc wedi’i glwyfo’n ddrwg; ddwy flynedd wedyn dringodd ei frodyr Maredudd a Rhys y muriau, synnu’r castell a "
   "lladd y rhan fwyaf o’r garsiwn; yn ystod maboed Isabel, Iarlles Penfro, ymosodwyd ar y castell gan Faelgwn a Hywel, a "
   "ddinistriodd y gaer a llosgi’r dref; trwsiodd William Marshal y castell; bwriadai Walter Marshal adfer y dref a chodi "
   "eglwys ac elusendy, a chwblhaodd Warren de Munchensy ei gynlluniau wedi ei farw yn 1246; yn 1458 parodd Siasbar, Iarll "
   "Penfro, ledu’r rhodfa ar y mur a dyfnhau ac ehangu’r ffos; ceisiodd Harri, Iarll Richmond, a’i fam loches yn y castell, "
   "wedi i Ddafydd ap Thomas eu dwyn o Benfro, a gofalodd y maer amdanynt cyn iddynt hwylio i Lydaw gyda Siasbar; rhag yr "
   "Armada adferwyd y muriau, ac mae llythrennau’r frenhines a’r dyddiad 1588 i’w gweld o hyd; yn 1644 gosododd y Cyrnol "
   "Laugharne warchae ar y dref, a amddiffynnwyd am dridiau gan y Cyrnol Gwyn, nes torri bwlch a’i rhuthro, a chymryd y "
   "llywodraethwr, yr uchel siryf a thri chant o wŷr; yn 1648 daliodd garsiwn o dri chant gyda phump ar hugain o ynnau allan "
   "am bum niwrnod yn erbyn y Cyrnoliaid Read a Constable.",
   _BHO + "pp384-396")
_s("cb16-fenton-tenby", "Fenton, Historical Tour", "Fenton, Historical Tour",
   "A Historical Tour through Pembrokeshire, pp. 445–447: Tenby, the walls and the castle", *_FEN,
   "The town occupies a lofty promontory; the southern range of walls runs straight to the great gate at the south-east "
   "angle, then follows the edge of the cliff until it joins the curtain that connected it with the castle, ‘a curtain that "
   "appears to have at one time enclosed the almost insulated point on which the castle stood’; Henry VI is said to have built "
   "or rebuilt the walls, and Queen Elizabeth’s initials are still on them; of the castle very little of the embattled part "
   "exists besides one bastion and a square tower at the eastern end; the ruins towards the south seem to be houses, perhaps "
   "later barracks, but foundations can be traced everywhere, ‘and this fortress, from its situation, must have been very "
   "strong’; Fenton believed the castle was never restored to its former size and strength after its thorough demolition by "
   "Maelgwn, son of the Lord Rhys.",
   "Saif y dref ar bentir uchel; mae rhes ddeheuol y muriau’n rhedeg yn syth at y porth mawr yn y gornel dde-ddwyreiniol, yna’n "
   "dilyn ymyl y clogwyn nes cyrraedd y llenfur a’i cysylltai â’r castell, ‘llenfur yr ymddengys iddo ar un adeg amgáu’r trwyn "
   "bron yn ynys y safai’r castell arno’; dywedir i Harri VI godi neu ailgodi’r muriau, ac mae llythrennau’r Frenhines Elisabeth "
   "arnynt o hyd; o’r castell ychydig iawn o’r rhan gastellog sydd ar ôl heblaw un bastiwn a thŵr sgwâr yn y pen dwyreiniol; "
   "ymddengys mai tai, barics diweddarach efallai, yw’r adfeilion tua’r de, ond gellir olrhain sylfeini ym mhobman, ‘a rhaid "
   "bod y gaer hon, o’i safle, yn gryf iawn’; credai Fenton na adferwyd y castell i’w faint a’i nerth blaenorol wedi i Faelgwn, "
   "mab yr Arglwydd Rhys, ei ddymchwel yn llwyr.",
   _AO + "b22013179")
_s("cb16-phil-tenby-1644", "Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 211–212: Tenby stormed, 1644", *_PHIL,
   "Tenby was strongly garrisoned for the King, and some who fled Haverfordwest went there; it was first assaulted from the sea "
   "by Parliament’s ships under the Vice-Admiral in the Swallow, sent from Pembroke; the land forces placed their guns on the "
   "rising ground above the town and fired from Thursday to Saturday; the wall suffered little, though several houses were "
   "damaged, but the great gate was battered in and the town stormed; the Royalists fought very bravely, contesting every inch, "
   "and fought on in the streets long after the gateway was entered; the governor, Commissary Gwyn, who showed even by his "
   "opponents’ admission ‘the metal and experience of a soldier’, was wounded; many prisoners and much arms were taken.",
   "Roedd garsiwn cryf yn Ninbych-y-pysgod dros y brenin, ac aeth rhai a ffodd o Hwlffordd yno; ymosodwyd arni gyntaf o’r môr "
   "gan longau’r Senedd dan yr Is-lyngesydd yn y Swallow, a anfonwyd o Benfro; gosododd y llu tir eu gynnau ar y tir uchel "
   "uwchben y dref a thanio o ddydd Iau hyd ddydd Sadwrn; ychydig a ddioddefodd y mur, er i amryw dai gael eu difrodi, ond "
   "curwyd y porth mawr i mewn a rhuthro’r dref; ymladdodd y Brenhinwyr yn ddewr iawn, gan ymryson am bob modfedd, ac ymladd "
   "ymlaen yn y strydoedd ymhell wedi i’r porth gael ei gipio; clwyfwyd y llywodraethwr, y Comisari Gwyn, a ddangosodd, yn ôl "
   "ei elynion hyd yn oed, ‘the metal and experience of a soldier’; cymerwyd llawer o garcharorion ac arfau.",
   _AO + "memoirsofcivilwa01philiala")
_s("cb16-phil-tenby-1648", "Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 407–408: Tenby reduced, 1648", *_PHIL,
   "After St Fagans the officers and gentry sought shelter in Tenby and Pembroke; Colonel Rice Powell held Tenby with between "
   "500 and 600 men; Cromwell left Tenby to Colonel Horton, who had settled before it by 14 May and that day tried to storm "
   "the town but was repulsed; an attack on an outwork took about thirty prisoners; on 31 May Powell, unable to hold out "
   "longer, sent an ‘humble suit’ to Horton and agreed to surrender the castle, with all arms and ammunition, to "
   "Lieutenant-General Cromwell for the Parliament, he and nearly forty officers yielding ‘prisoners at mercy’.",
   "Wedi Sain Ffagan ceisiodd y swyddogion a’r boneddigion loches yn Ninbych-y-pysgod a Phenfro; daliai’r Cyrnol Rhys Powell "
   "Ddinbych-y-pysgod gyda rhwng 500 a 600 o wŷr; gadawodd Cromwell y dref i’r Cyrnol Horton, a oedd wedi gwersyllu o’i blaen "
   "erbyn 14 Mai ac a geisiodd ei rhuthro’r diwrnod hwnnw ond fe’i gyrrwyd yn ôl; cymerodd ymosodiad ar waith allanol tua "
   "deg ar hugain o garcharorion; ar 31 Mai anfonodd Powell, heb allu dal allan yn hwy, ‘humble suit’ at Horton a chytuno i "
   "ildio’r castell, gyda’r holl arfau a’r arfogaeth, i’r Is-gadfridog Cromwell dros y Senedd, ac ildiodd ef a bron i ddeugain "
   "o swyddogion ‘yn garcharorion ar drugaredd’.",
   _AO + "memoirsofcivilwa01philiala")

# ---------- Old Beaupre ----------
_s("cb16-cadw-sam-beaupre", "Cadw", "Cadw", "Old Beaupre Castle (scheduled monument GM001)", *_SAMBY,
   "A medieval and then Tudor manor house around two courts; the medieval part, of about AD 1300, around the southern or inner "
   "court; in the 16th century a great rebuilding begun by Sir Rice Mansel, continued by William Bassett and finished by his "
   "son Richard added the buildings round the Middle Court, the outer gatehouse and the storeyed porch, remarkably well "
   "preserved, showing the Bassetts’ wealth and grandeur, ‘as was doubtless their intention’; from outside the house is tall "
   "with few windows and faces inward; the three-storey outer gatehouse with embattled curtain, its arch with a classical "
   "surround and over the columns R B (Richard Bassett), C B (Catherine Bassett, his first wife), 1586 and R B, and above a "
   "heraldic panel with the motto translated ‘better death than dishonour’; the Middle Court closed by a high curtain with a "
   "wall-walk, carried between two parallel walls on the east; a raised terrace, probably a garden; the south range and the "
   "gabled block to its north-east the oldest parts; the first gatehouse seen to the left of the porch as a blocked arch with a "
   "Tudor window; the 14th-century hall, now roofless, with its heraldic 14th-century fireplace, perhaps moved from the west "
   "wall, and a 16th-century six-light window; a garden terrace at the west end over the valley; the west block of about 1540, "
   "probably by Sir Rice Mansel, three storeys of luxurious rooms with innovative stone stairs round a central pillar still "
   "standing full height, and many privies at the north end with a running-water drain; the porch of smooth yellow ashlar, "
   "though once all the walls were rendered to look like ashlar, with Tudor arch, classical columns and strapwork, three stages "
   "with paired Doric, Ionic and Corinthian columns, a heraldic panel and an inscription that Richard Bassett built it in 1600 "
   "aged 65; the earliest known use of brick in Glamorgan in its inner facing, grooved to look like rustication; graffiti "
   "from the 17th century on; after the Civil War the family declined, and by the sale early in the 18th century only part was "
   "habitable.",
   "Maenordy canoloesol ac yna Tuduraidd o amgylch dau gwrt; y rhan ganoloesol, o tua 1300 OC, o amgylch y cwrt deheuol neu "
   "fewnol; yn yr 16eg ganrif ychwanegodd ailadeiladu mawr, a ddechreuwyd gan Syr Rhys Mansel, a barhawyd gan William "
   "Bassett ac a orffennwyd gan ei fab Richard, yr adeiladau o amgylch y Cwrt Canol, y porthdy allanol a’r porth uchel, sydd "
   "wedi goroesi’n rhyfeddol, gan ddangos cyfoeth a mawredd teulu Bassett, ‘fel y bwriadwyd, yn ddiau’; o’r tu allan mae’r tŷ’n "
   "dal heb lawer o ffenestri ac yn wynebu i mewn; y porthdy allanol tri llawr gyda llenfur castellog, ei fwa ag ymyl clasurol "
   "a thros y colofnau R B (Richard Bassett), C B (Catherine Bassett, ei wraig gyntaf), 1586 ac R B, ac uwchben panel herodrol "
   "gyda’r arwyddair a gyfieithir ‘gwell angau na chywilydd’; y Cwrt Canol wedi’i gau gan lenfur uchel gyda rhodfa, a gariwyd "
   "rhwng dau fur cyfochrog ar y dwyrain; teras uchel, gardd mae’n debyg; y rhes ddeheuol a’r bloc talcennog i’w gogledd-ddwyrain "
   "yw’r rhannau hynaf; gwelir y porthdy cyntaf i’r chwith o’r porth fel bwa wedi’i gau gyda ffenestr Duduraidd; y neuadd o’r "
   "14eg ganrif, heb do bellach, gyda’i lle tân herodrol o’r 14eg ganrif, wedi’i symud o’r mur gorllewinol efallai, a ffenestr "
   "chwe chwarel o’r 16eg ganrif; teras gardd yn y pen gorllewinol uwchben y dyffryn; y bloc gorllewinol o tua 1540, gan Syr "
   "Rhys Mansel mae’n debyg, tri llawr o ystafelloedd moethus gyda grisiau carreg arloesol o amgylch piler canolog sy’n dal i "
   "sefyll i’w lawn uchder, a llawer o dai bach yn y pen gogleddol gyda draen dŵr rhedegog; y porth o gerrig nadd melyn llyfn, "
   "er bod yr holl furiau unwaith wedi’u rendro i edrych fel cerrig nadd, gyda bwa Tuduraidd, colofnau clasurol a gwaith "
   "strap, tair rhan gyda pharau o golofnau Dorig, Ïonig a Chorinthaidd, panel herodrol ac arysgrif yn dweud i Richard Bassett "
   "ei godi yn 1600 yn 65 oed; y defnydd cynharaf o frics y gwyddys amdano ym Morgannwg yn ei wyneb mewnol, wedi’u rhychu i "
   "edrych fel carreg arw; graffiti o’r 17eg ganrif ymlaen; wedi’r Rhyfel Cartref dirywiodd y teulu, ac erbyn y gwerthu ar "
   "ddechrau’r 18fed ganrif dim ond rhan oedd yn gyfannedd.",
   _SAM + "177")
_s("cb16-cadw-visit-beaupre", "Cadw", "Cadw", "Old Beaupre Castle: visitor page", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
   "‘Medieval manor with extravagant Tudor additions and status symbols’: despite its name more manor house than castle, built "
   "in two stages, the older part around 1300 and a major renovation in the 16th century by the Bassett family, with the "
   "well-preserved three-storeyed gatehouse and the porch with columns inspired by ancient Greece, bearing the family’s crest "
   "carved in stone; open daily; unstaffed, within the grounds of a working farm, with no public access by the farm lane.",
   "‘Maenor ganoloesol gydag ychwanegiadau Tuduraidd moethus a symbolau statws’: er ei enw, mwy o faenordy na chastell, a "
   "godwyd mewn dau gyfnod, y rhan hynaf tua 1300 ac adnewyddu mawr yn yr 16eg ganrif gan deulu Bassett, gyda’r porthdy tri "
   "llawr sydd wedi goroesi’n dda a’r porth â cholofnau wedi’u hysbrydoli gan Wlad Groeg gynt, yn dwyn arfbais y teulu wedi’i "
   "cherfio mewn carreg; ar agor bob dydd; heb staff, o fewn tir fferm weithiol, heb fynediad cyhoeddus ar hyd lôn y fferm.",
   "https://cadw.gov.wales/visit/places-to-visit/old-beaupre-castle")
_s("cb16-lewis-sthilary", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Hilary (St.)", *_LEWIS,
   "A parish 1½ miles south-east of Cowbridge; ‘the ruinous house of Bewper, originally Beau Prè’, built about 1600, stands on "
   "the site of a palace of the royal house of Sitsyllt, progenitors of the Cecils, Marquesses of Salisbury and Exeter, in a "
   "fine meadow about a mile from the village, partly occupied by a farmer; its ornamental porch, built at the expense of "
   "Richard Bassett, is thought one of the earliest examples of the Grecian style in this country, three stages of Doric, "
   "Tuscan and Corinthian columns, with the family arms and an inscription; ‘there is a tradition’ that it was designed by a "
   "stone-mason named Twrch, whose family had owned the nearby freestone quarries for generations, who left home after a "
   "quarrel, improved himself in Italy and elsewhere, and on his return won the notice of the gentry; New Beau Prè, half a mile "
   "north, built by Daniel Jones; St Hilary, part of which was the home of the Bassetts before they had Beau Prè; Daniel Jones "
   "bought the estate in 1797 of C. Traherne and Miss Edmondes, and left it by will to his distant relation Captain Richard "
   "Bassett.",
   "Plwyf 1½ milltir i’r de-ddwyrain o’r Bont-faen; ‘tŷ adfeiliedig Bewper, Beau Prè yn wreiddiol’, a godwyd tua 1600, ar "
   "safle llys tŷ brenhinol Seisyllt, hynafiaid y Cecil, Ardalyddion Salisbury ac Exeter, mewn dôl hardd tua milltir o’r "
   "pentref, a ffermwr yn byw mewn rhan ohono; ystyrir ei borth addurnedig, a godwyd ar draul Richard Bassett, yn un o’r "
   "enghreifftiau cynharaf o’r arddull Roegaidd yn y wlad hon, tair rhan o golofnau Dorig, Tysganaidd a Chorinthaidd, gydag "
   "arfau’r teulu ac arysgrif; ‘mae traddodiad’ mai saer maen o’r enw Twrch a’i cynlluniodd, a’i deulu wedi bod yn berchen ar "
   "chwareli carreg nadd gerllaw ers cenedlaethau, a adawodd ei gartref wedi ffrae, a ymberffeithiodd yn yr Eidal ac mewn "
   "mannau eraill, ac a enillodd sylw’r boneddigion wedi dychwelyd; y Bewpyr Newydd, hanner milltir i’r gogledd, a godwyd gan "
   "Daniel Jones; Sain Hilari, y bu rhan ohono’n gartref i deulu Bassett cyn iddynt gael y Bewpyr; prynodd Daniel Jones yr ystad "
   "yn 1797 gan C. Traherne a Miss Edmondes, a’i gadael yn ei ewyllys i’w berthynas pell, y Capten Richard Bassett.",
   _BHO + "pp418-430")
_s("cb16-morris-beaupre", "Morris, Glamorgan", "Morris, Glamorgan",
   "Glamorgan: being an outline of its geography, history and antiquities, pp. 370–371: Beaupre Castle", *_MORRIS,
   "About a mile south of Cowbridge on the east bank of the Daw or Ddawen; Beau-pre, fair meadow, thought to be named for its "
   "delightful prospect in the Vale; its Welsh name is Maes Essyllt; one of the reputed homes of the Sitsyllt family, Welsh "
   "princes before the Normans, from whom the Cecils are thought to descend; Llewelyn ab Sitsyllt married the granddaughter of "
   "Hywel Dda and became king of Deheubarth by right of his marriage in 1016, and is said to have held his court often at "
   "Beaupre; the lordship of Maes Essyllt stayed in this princely line until Henry II’s reign, when it was bought by Sir Philip "
   "Bassett of St Hilary; the castle was partly destroyed in 1316 by Llewelyn Bren of Senghenydd, but seems to have been "
   "rebuilt; its Doric, Ionic and Corinthian work is said to have been done by a skilful Welsh craftsman named Richard Twrch, "
   "who knew Paris, Florence and Rome, for the Bassett owner of Elizabeth’s day, as the date 1600 over the portal records; the "
   "porch is said to commemorate the healing of an old feud between two families by a marriage.",
   "Tua milltir i’r de o’r Bont-faen ar lan ddwyreiniol afon Ddawen; Beau-pre, dôl deg, a enwyd, credir, oherwydd ei olygfa "
   "hyfryd dros y Fro; ei enw Cymraeg yw Maes Essyllt; un o gartrefi tybiedig teulu Seisyll, tywysogion Cymreig cyn y "
   "Normaniaid, y credir bod y Cecil yn disgyn ohonynt; priododd Llywelyn ap Seisyll wyres Hywel Dda a daeth yn frenin "
   "Deheubarth trwy hawl ei briodas yn 1016, a dywedir iddo gynnal ei lys yn aml yn y Bewpyr; arhosodd arglwyddiaeth Maes "
   "Essyllt yn y llinach dywysogaidd hon hyd deyrnasiad Harri II, pan brynwyd hi gan Syr Philip Bassett o Sain Hilari; "
   "dinistriwyd y castell yn rhannol yn 1316 gan Lywelyn Bren o Senghennydd, ond ymddengys iddo gael ei ailgodi; dywedir mai "
   "crefftwr Cymreig medrus o’r enw Richard Twrch, a adwaenai Baris, Fflorens a Rhufain, a wnaeth y gwaith Dorig, Ïonig a "
   "Chorinthaidd i berchennog Bassett oes Elisabeth, fel y tystia’r dyddiad 1600 uwchben y porth; dywedir i’r porth gael ei "
   "godi i gofio cymodi hen gynnen rhwng dau deulu trwy briodas.",
   _AO + "glamorgan00unkngoog")
_s("cb16-morris-thaw", "Morris, Glamorgan", "Morris, Glamorgan",
   "Glamorgan: being an outline of its geography, history and antiquities, p. 23: the Daw", *_MORRIS,
   "The Daw, or Ddawen, rises near Llanharry and winds through Cowbridge, past Llandough and the ruins of Beaupre Castle, "
   "across Flemingston Moor, to enter the sea at Aberthaw.",
   "Mae’r Ddawen yn tarddu ger Llanhari ac yn dolennu trwy’r Bont-faen, heibio i Landochau ac adfeilion castell y Bewpyr, ar "
   "draws Rhos Trefflemin, i gyrraedd y môr yn Aberddawan.",
   _AO + "glamorgan00unkngoog")
_s("cb16-morris-1645", "Morris, Glamorgan", "Morris, Glamorgan",
   "Glamorgan: being an outline of its geography, history and antiquities, pp. 351 and 363–364: Cardiff, 1645", *_MORRIS,
   "Sir Timothy Tyrrel was removed from the governorship of Cardiff town and castle and the English garrison relieved; ‘Sir "
   "Richard Bassett, of Beaupre Castle, a Welshman, was appointed Governor in Tyrrel’s place’; after the King left, the "
   "Glamorgan men declared for Parliament and took the town and castle under their Royalist governor Sir Richard Bassett, who "
   "with his Welsh garrison of 200 was allowed to march out; Colonel Herbert found sixteen guns, ten barrels of powder and "
   "four hundred arms; Colonel Pritchard of Llancaiach became governor in his place.",
   "Symudwyd Syr Timothy Tyrrel o fod yn llywodraethwr tref a chastell Caerdydd, a rhyddhau’r garsiwn Seisnig; ‘penodwyd Syr "
   "Richard Bassett o Gastell y Bewpyr, Cymro, yn Llywodraethwr yn lle Tyrrel’; wedi i’r brenin adael, ochrodd gwŷr "
   "Morgannwg â’r Senedd a chipio’r dref a’r castell dan eu llywodraethwr Brenhinol Syr Richard Bassett, a gafodd ymadael "
   "gyda’i garsiwn Cymreig o 200; cafodd y Cyrnol Herbert un gwn ar bymtheg, deg casgen o bowdr a phedwar cant o arfau; daeth "
   "y Cyrnol Pritchard o Lancaeach yn llywodraethwr yn ei le.",
   _AO + "glamorgan00unkngoog")
_s("cb16-phil-basset", "Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 307–308, 316–319 and 388–389: Sir Richard Basset", *_PHIL,
   "In August 1645 the Glamorgan men agreed to give the King 1,000 men and £800 to arm them; Tyrrel was removed from the "
   "governorship of Cardiff and the English garrison taken out, ‘and Sir Richard Basset of Beaupre had the place conferred upon "
   "him, having been nominated by the people’; early in September Colonel Herbert with his regiment and the Glamorgan club-men "
   "came before Cardiff, the town and castle were soon given up, ‘Sir Richard Basset being allowed to march out with his 200 "
   "men’, and Herbert found 16 guns, 10 barrels of gunpowder and about 400 arms; in June 1647 ‘the ringleaders were Sir "
   "Richard Bassett, Sir Edward Thomas, Sir Thomas Not, Sir Charles Kemeys, the Stradlings, and others’, who summoned all "
   "able-bodied men to meet at Cowbridge by warrants dated 13 June, and by the 15th had over 1,000 men with headquarters at "
   "Llandaff.",
   "Yn Awst 1645 cytunodd gwŷr Morgannwg i roi 1,000 o wŷr i’r brenin a £800 i’w harfogi; symudwyd Tyrrel o fod yn "
   "llywodraethwr Caerdydd a’r garsiwn Seisnig ei dynnu allan, ‘a rhoddwyd y swydd i Syr Richard Basset o’r Bewpyr, wedi’i "
   "enwebu gan y bobl’; ddechrau Medi daeth y Cyrnol Herbert gyda’i gatrawd a phastynwyr Morgannwg o flaen Caerdydd, ildiwyd y "
   "dref a’r castell yn fuan, ‘a chafodd Syr Richard Basset ymadael gyda’i 200 o wŷr’, a chafodd Herbert 16 gwn, 10 casgen o "
   "bowdr a thua 400 o arfau; ym Mehefin 1647 ‘y blaenwyr oedd Syr Richard Bassett, Syr Edward Thomas, Syr Thomas Not, Syr "
   "Charles Kemeys, teulu Stradling, ac eraill’, a alwodd bob dyn abl i gyfarfod yn y Bont-faen trwy warantau dyddiedig 13 "
   "Mehefin, ac erbyn y 15fed roedd ganddynt dros 1,000 o wŷr a’u pencadlys yn Llandaf.",
   _AO + "memoirsofcivilwa01philiala")
_s("cb16-phil-1645-list", "Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
   "Memoirs of the Civil War in Wales and the Marches, vol. II, pp. 261–262: the Glamorgan gentry, 1645", *_PHIL,
   "A list of the gentry of Glamorgan made in 1645, printed among Phillips’s documents, with their seats and yearly incomes: "
   "‘Sir Richard Basset, of the Beaupre, Kt. £1,000 p. a.’, beside the Mansels of Margam, Sir Edward Stradling of St Donat’s "
   "and others.",
   "Rhestr o foneddigion Morgannwg a wnaed yn 1645, a argraffwyd ymhlith dogfennau Phillips, gyda’u plastai a’u hincwm "
   "blynyddol: ‘Sir Richard Basset, of the Beaupre, Kt. £1,000 p. a.’, ochr yn ochr â’r Manseliaid o Fargam, Syr Edward "
   "Stradling o Sain Dunwyd ac eraill.",
   _AO + "memoirsofcivilwa02philiala")
_s("cb16-ac-manorial", "Archaeologia Cambrensis, 1878", "Archaeologia Cambrensis, 1878",
   "‘Manorial particulars of the county of Glamorgan’, Archaeologia Cambrensis, fourth series, vol. IX (1878), pp. 17–18", *_AC,
   "In 1262 Elias Basset held half a knight’s fee in St Hilary, worth £10, and Thomas Basset held it in 1320; Beaupre was the "
   "estate and seat of the Basset family; over the porch, below the Basset shield, the inscription ‘Say, couldst thou ever "
   "find, or ever hear or see, A coward prove a faithful friend to be. Richard Basset — Catherine, daughter of Sir Thos. Johns, "
   "Knt. Built 1600’; in St Hilary church the effigy of Thomas Basset, who died 14 December 1423, about 7 feet long, in plate "
   "armour with the Basset arms; the estate later sold to Edmunds, who left it to Llewelyn Traherne, who sold it to Daniel "
   "Jones, who left it to Captain Bassett, representative of the old family; the Bassets claimed, probably with truth, "
   "descent from Thurstan Basset, married the heiress of De Cardiff, and their seat ‘must have been among the grandest in "
   "that county’, with branches at Llantrithyd, Bonvilston, Miskin, Treguff, Llanfeithin and Llanelay.",
   "Yn 1262 daliai Elias Basset hanner ffi marchog yn Sain Hilari, gwerth £10, a Thomas Basset yn 1320; y Bewpyr oedd ystad a "
   "phlasty teulu Basset; uwchben y porth, dan darian Basset, yr arysgrif ‘Say, couldst thou ever find, or ever hear or see, A "
   "coward prove a faithful friend to be. Richard Basset — Catherine, daughter of Sir Thos. Johns, Knt. Built 1600’; yn eglwys "
   "Sain Hilari delw Thomas Basset, a fu farw 14 Rhagfyr 1423, tua 7 troedfedd o hyd, mewn arfwisg blât gydag arfau Basset; "
   "gwerthwyd yr ystad wedyn i Edmunds, a’i gadawodd i Lewelyn Traherne, a’i gwerthodd i Daniel Jones, a’i gadawodd i’r Capten "
   "Bassett, cynrychiolydd yr hen deulu; hawliai teulu Basset, yn gywir mae’n debyg, eu bod yn disgyn o Thurstan Basset, "
   "priodasant aeres De Cardiff, a ‘rhaid bod’ eu plasty ‘ymhlith y mwyaf crand yn y sir’, gyda changhennau yn Llantriddid, "
   "Tresimwn, Meisgyn, Tre-guff, Llanfeithin a Llaneli.",
   _AO + "archaeologiacamb1878unse")
_s("cb16-ac-churchgoods", "Archaeologia Cambrensis, 1887", "Archaeologia Cambrensis, 1887",
   "‘Llandaff Cathedral: church goods’, Archaeologia Cambrensis, fifth series, vol. IV (1887), pp. 225–226", *_AC,
   "William Bassett of Beaupre, one of the commissioners for the sale of church goods in Glamorgan, was son-in-law of Sir Rice "
   "Mansell, whose daughter Catherine he married, and was Sheriff of Glamorgan in 1558; Sir Rice Mansell, son of Jenkin "
   "Mansell of Oxwich, bought Margam Abbey from the Crown and was Sheriff of Glamorgan in 1541 and 1553.",
   "Roedd William Bassett o’r Bewpyr, un o’r comisiynwyr i werthu nwyddau eglwysi Morgannwg, yn fab-yng-nghyfraith i Syr Rhys "
   "Mansel, a phriododd ei ferch Catherine, ac roedd yn Siryf Morgannwg yn 1558; prynodd Syr Rhys Mansel, mab Siencyn Mansel "
   "o Oxwich, Abaty Margam gan y Goron, ac roedd yn Siryf Morgannwg yn 1541 a 1553.",
   _AO + "archaeologiacamb1887camb")
_s("cb16-evans-beaupre", "Evans, Story of Glamorgan", "Evans, Story of Glamorgan",
   "The Story of Glamorgan, p. 295", "C. J. Evans (Cardiff: The Educational Publishing Company, 1908); Internet Archive",
   "C. J. Evans (Caerdydd: The Educational Publishing Company, 1908); Internet Archive",
   "Gilbert de Clare was one of the barons who made King John sign Magna Carta; ‘It is said that the barons who were against "
   "the king met on several occasions at the castle of Beaupre’, and the terms of the Great Charter were drawn up, ‘so it is "
   "said, in this castle’; the book has a drawing of the Beaupre porch.",
   "Roedd Gilbert de Clare yn un o’r barwniaid a orfododd y Brenin John i arwyddo’r Magna Carta; ‘dywedir i’r barwniaid a oedd "
   "yn erbyn y brenin gyfarfod sawl gwaith yng nghastell y Bewpyr’, a lluniwyd telerau’r Siarter Fawr, ‘felly y dywedir, yn y "
   "castell hwn’; mae yn y llyfr lun o borth y Bewpyr.",
   _AO + "storyofglamorgan00evaniala")


# ======================================================================
_page("haverfordwest-castle", [
    ("Haverfordwest Castle stands on a ridge of rock high above the Western Cleddau, at the lowest place where the river could be forded before it opens into the tidal reaches that run down towards Milford Haven.[[cite:cb16-cadw-hwest]] For nine hundred years it has looked down on the county town of Pembrokeshire. Welsh princes burned the town beneath it, a French army came to its gates, a queen of England rebuilt it, and in later centuries it was a gaol, a police station and a record office.[[cite:cb16-hwtc-timeline]] Its great walls still stand over the river, and the story of the town can be read in them.",
     "Saif Castell Hwlffordd ar grib o graig yn uchel uwchben Cleddau Wen, yn y man isaf y gellid rhydio’r afon cyn iddi agor yn llanw tua Aberdaugleddau.[[cite:cb16-cadw-hwest]] Am naw can mlynedd bu’n edrych i lawr ar dref sirol Sir Benfro. Llosgodd tywysogion Cymru y dref oddi tano, daeth byddin Ffrengig at ei byrth, ailgododd brenhines Lloegr ef, ac mewn canrifoedd diweddarach bu’n garchar, yn orsaf heddlu ac yn archifdy.[[cite:cb16-hwtc-timeline]] Mae ei furiau mawr yn dal i sefyll uwchben yr afon, a gellir darllen hanes y dref ynddynt."),
    ("|| Stands | On a rocky ridge over the Western Cleddau, in the centre of Haverfordwest[[cite:cb16-cadw-hwest]]",
     "|| Saif | Ar grib greigiog uwchben Cleddau Wen, yng nghanol Hwlffordd[[cite:cb16-cadw-hwest]]"),
    ("|| Founded | Between 1108 and 1124, by Tancard (Tancred), a Fleming[[cite:cb16-cadw-hwest,f23b-lloyd2-rhos]]",
     "|| Sefydlwyd | Rhwng 1108 a 1124, gan Tancard (Tancred), Ffleming[[cite:cb16-cadw-hwest,f23b-lloyd2-rhos]]"),
    ("|| Rebuilt | Mostly in 1289–90, for Queen Eleanor of Castile[[cite:cb16-cadw-hwest,cb16-hwtc-timeline]]",
     "|| Ailgodwyd | Yn bennaf yn 1289–90, i’r Frenhines Eleanor o Gastîl[[cite:cb16-cadw-hwest,cb16-hwtc-timeline]]"),
    ("|| Welsh name | Hwlffordd[[cite:t3b-morgan-hwest]]",
     "|| Enw Cymraeg | Hwlffordd[[cite:t3b-morgan-hwest]]"),
    ("|| Protected | A scheduled monument (PE366)[[cite:cb16-cadw-hwest]]",
     "|| Gwarchodaeth | Heneb gofrestredig (PE366)[[cite:cb16-cadw-hwest]]"),
    ("## The Ford and the Name", "## Y Rhyd a’r Enw"),
    ("The town took its name from the crossing below the castle. The town council explains the English name as the ford of the he-goats, from the Old English haefer, a buck, and the place where they crossed the Cleddau.[[cite:cb16-hwtc-timeline]] Thomas Morgan, who wrote on the place-names of Wales in 1912, offered another idea: Haver might come from the Norse hofn, a haven, or from the Cymraeg aber, and ford from the Norse fjord.[[cite:t3b-morgan-hwest]] On Welsh lips the name changed again and again. J. E. Lloyd traced it from Hawrffordd to Hawlffordd and at last to Hwlffordd, the name the Cymry use today for Haverfordwest.[[cite:f23b-lloyd2-rhos]] Morgan took Hwlffordd, the Cymraeg name for Haverfordwest, to come from hwyl, a sail, and ffordd, a way, a fine name for a place where the sea makes its way inland.[[cite:t3b-morgan-hwest]] The word west was added in 1409, the town council says, to tell Haverford from Hereford.[[cite:g03-hwtc-about]]",
     "Cafodd y dref ei henw o’r groesfan islaw’r castell. Mae cyngor y dref yn esbonio’r enw Saesneg fel rhyd y bychod geifr, o’r Hen Saesneg haefer, bwch, a’r man lle croesent afon Cleddau.[[cite:cb16-hwtc-timeline]] Cynigiodd Thomas Morgan, a ysgrifennodd ar enwau lleoedd Cymru yn 1912, syniad arall: efallai fod Haver yn dod o’r Norseg hofn, hafan, neu o’r Gymraeg aber, a ford o’r Norseg fjord.[[cite:t3b-morgan-hwest]] Ar wefusau Cymry newidiodd yr enw dro ar ôl tro. Olrheiniodd J. E. Lloyd ef o Hawrffordd i Hawlffordd ac o’r diwedd i Hwlffordd, yr enw a ddefnyddia’r Cymry heddiw.[[cite:f23b-lloyd2-rhos]] Credai Morgan fod Hwlffordd yn dod o hwyl a ffordd, enw da ar le lle mae’r môr yn gwneud ei ffordd i mewn i’r tir.[[cite:t3b-morgan-hwest]] Ychwanegwyd y gair west yn 1409, medd cyngor y dref, i wahaniaethu rhwng Haverford a Hereford.[[cite:g03-hwtc-about]]"),
    ("## Rhos and the Flemings", "## Rhos a’r Ffleminiaid"),
    ("Haverford lies in Rhos, the cantref between the two rivers Cleddau. Early in the twelfth century King Henry I settled Flemings here, men who had lost their own coast, Edward Laws wrote, when the sea broke over part of Flanders in about 1107.[[cite:g03-laws-flemings]] Gerald of Wales, whose own family held Manorbier, called them a people well versed in trade and in making woollen cloth, as fit for the plough as for the sword.[[cite:b3e-gerald-flemings]] The castle at Haverford was the chief castle of Rhos. In Henry’s reign it was held by a Fleming named Tancard, who was powerful through the whole cantref and died not long before 1130.[[cite:f23b-lloyd2-rhos,cb16-cadw-hwest]]",
     "Saif Hwlffordd yn Rhos, y cantref rhwng y ddwy afon Cleddau. Ar ddechrau’r ddeuddegfed ganrif gosododd y Brenin Harri I Ffleminiaid yma, gwŷr a gollodd eu glannau eu hunain, ysgrifennodd Edward Laws, pan dorrodd y môr dros ran o Fflandrys tua 1107.[[cite:g03-laws-flemings]] Galwodd Gerallt Gymro, a’i deulu ei hun yn dal Maenorbŷr, hwy’n bobl hyddysg mewn masnach ac mewn gwneud brethyn gwlân, mor gymwys i’r aradr ag i’r cleddyf.[[cite:b3e-gerald-flemings]] Castell Hwlffordd oedd prif gastell Rhos. Yn nheyrnasiad Harri fe’i daliwyd gan Ffleming o’r enw Tancard, a oedd yn rymus drwy’r cantref i gyd ac a fu farw ychydig cyn 1130.[[cite:f23b-lloyd2-rhos,cb16-cadw-hwest]]"),
    ("Writers have long argued over who first raised the castle. Samuel Lewis and Richard Fenton gave the work to Gilbert de Clare, Earl of Pembroke, who made Richard fitz Tancard his castellan, while Cadw and the town council give it to Tancard himself, about 1110.[[cite:cb16-lewis-hwest,cb16-fenton-hwest,cb16-cadw-hwest,g03-hwtc-about]] At first it was a castle of earth and timber, probably a motte or a ringwork, put up in haste.[[cite:cb16-hwtc-timeline]] Part of a stone keep was built early, and its footings, with some early arrow loops, still survive at the north-east corner of the inner ward.[[cite:cb16-cadw-hwest]] Fenton saw why the site was chosen. It stood on a rock over the town and the river, at the head of a navigable estuary, facing the hill country of the north, the only quarter from which the settlers feared attack.[[cite:cb16-fenton-hwest]]",
     "Bu awduron yn dadlau ers tro pwy gododd y castell gyntaf. Rhoddodd Samuel Lewis a Richard Fenton y gwaith i Gilbert de Clare, Iarll Penfro, a wnaeth Richard fitz Tancard yn gwnstabl iddo, tra bod Cadw a chyngor y dref yn ei roi i Tancard ei hun, tua 1110.[[cite:cb16-lewis-hwest,cb16-fenton-hwest,cb16-cadw-hwest,g03-hwtc-about]] Castell pridd a phren oedd ar y dechrau, mwnt neu gylchfur mae’n debyg, wedi’i godi ar frys.[[cite:cb16-hwtc-timeline]] Codwyd rhan o orthwr carreg yn gynnar, ac mae ei sylfeini, gyda rhai saethdyllau cynnar, yn dal yng nghornel ogledd-ddwyreiniol y ward fewnol.[[cite:cb16-cadw-hwest]] Gwelodd Fenton pam y dewiswyd y safle. Safai ar graig uwchben y dref a’r afon, ar ben aber fordwyol, yn wynebu ucheldir y gogledd, yr unig fan yr ofnai’r gwladychwyr ymosodiad ohono.[[cite:cb16-fenton-hwest]]"),
    ("## Caradog and the Castellan", "## Caradog a’r Cwnstabl"),
    ("Not every story from these years is of war. Caradog, a Cymro of good family from Brycheiniog, had served Rhys, the king of South Wales, before he gave his life to God. He made his last home as a hermit at St Ismael in Rhos, near Haverford, close to a well that long kept his name and a fair with cakes and games.[[cite:t3b-gerald-hwest]] Lloyd wrote that Caradog suffered much from the hostility of Tancard, the castellan of Haverford, but held his ground until his death on 13 April 1124. So great was his name for holiness that Tancard would not let the body be taken away to St Davids, for fear of losing such relics, and gave way only after signs and wonders. Caradog was buried in the north transept of the cathedral at St Davids.[[cite:cb16-lloyd-caradog]]",
     "Nid rhyfel yw pob stori o’r blynyddoedd hyn. Roedd Caradog, Cymro o deulu da o Frycheiniog, wedi gwasanaethu Rhys, brenin De Cymru, cyn rhoi ei fywyd i Dduw. Gwnaeth ei gartref olaf yn feudwy yn Llanismel yn Rhos, ger Hwlffordd, yn ymyl ffynnon a gadwodd ei enw’n hir a ffair gyda theisennau a chwaraeon.[[cite:t3b-gerald-hwest]] Ysgrifennodd Lloyd i Garadog ddioddef llawer gan elyniaeth Tancard, cwnstabl Hwlffordd, ond iddo ddal ei dir hyd ei farw ar 13 Ebrill 1124. Cymaint oedd ei enw am sancteiddrwydd fel na adawai Tancard i’r corff gael ei gludo i Dyddewi, rhag colli’r fath greiriau, ac ildiodd ar ôl arwyddion a rhyfeddodau’n unig. Claddwyd Caradog yng nghroes ogleddol eglwys gadeiriol Tyddewi.[[cite:cb16-lloyd-caradog]]"),
    ("## The Princes Strike at Haverford", "## Y Tywysogion yn Taro Hwlffordd"),
    ("In 1136 the Cymry won a great victory near Cardigan, and all the south rose. John Brown, the historian of the town, wrote that soon afterwards Gruffudd ap Rhys laid siege to Haverford Castle, took it and swept through the whole of Rhos.[[cite:cb16-brown-castle]] The town council’s own history says rather that the castle seems to have held out against the attacks of Gruffudd ap Rhys, prince of Deheubarth, in 1135 and 1136.[[cite:cb16-hwtc-timeline]] The two accounts differ, but both remember Gruffudd’s fight for the lands of his fathers.",
     "Yn 1136 enillodd y Cymry fuddugoliaeth fawr ger Aberteifi, a chododd y de i gyd. Ysgrifennodd John Brown, hanesydd y dref, i Ruffudd ap Rhys yn fuan wedyn osod gwarchae ar gastell Hwlffordd, ei gipio ac ysgubo drwy Ros i gyd.[[cite:cb16-brown-castle]] Mae hanes cyngor y dref ei hun yn dweud yn hytrach i’r castell, mae’n ymddangos, ddal allan yn erbyn ymosodiadau Gruffudd ap Rhys, tywysog Deheubarth, yn 1135 a 1136.[[cite:cb16-hwtc-timeline]] Mae’r ddau hanes yn wahanol, ond mae’r ddau’n cofio brwydr Gruffudd dros diroedd ei dadau."),
    ("-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys, prince of Deheubarth",
     "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys, tywysog Deheubarth"),
    ("Kings came this way too, on the road to Ireland. Henry II stayed on his way home from Ireland in April 1172, and King John passed through Haverford on 31 May and again on 27 August 1210.[[cite:cb16-lloyd-1172,cb16-hwtc-timeline,cb16-brown-castle]] In 1188 Gerald of Wales came with Archbishop Baldwin to preach the Crusade. At Haverford, he wrote, the archbishop gave a sermon and he himself preached, in Latin and French, and many soldiers and common people took the cross. It seemed wonderful to him that even those who understood neither tongue were moved, and flocked to the cross.[[cite:t3b-gerald-hwest]]",
     "Daeth brenhinoedd y ffordd hon hefyd, ar y ffordd i Iwerddon. Arhosodd Harri II ar ei ffordd adref o Iwerddon ym mis Ebrill 1172, ac aeth y Brenin John drwy Hwlffordd ar 31 Mai ac eto ar 27 Awst 1210.[[cite:cb16-lloyd-1172,cb16-hwtc-timeline,cb16-brown-castle]] Yn 1188 daeth Gerallt Gymro gyda’r Archesgob Baldwin i bregethu’r Groesgad. Yn Hwlffordd, ysgrifennodd, rhoddodd yr archesgob bregeth a phregethodd yntau, yn Lladin a Ffrangeg, a chymerodd llawer o filwyr a gwerin y groes. Roedd yn rhyfeddod iddo fod hyd yn oed y rhai na ddeallent yr un o’r ddwy iaith wedi’u cyffwrdd, ac wedi heidio at y groes.[[cite:t3b-gerald-hwest]]"),
    ("-> person-gerallt-gymro.html | Gerallt Gymro (Gerald of Wales)",
     "-> person-gerallt-gymro.html | Gerallt Gymro"),
    ("## The Robber in the Tower", "## Y Lleidr yn y Tŵr"),
    ("Gerald also told a story from inside the castle. A famous robber was kept in fetters in one of its towers. Three boys used to visit him: the son of the Earl of Clare and two others, one the son of the lord of the castle and the other his grandson, who were being brought up there. The robber made arrows for them. One day the boys asked for him to be brought out of his dungeon. He waited until the gaoler was away, shut the door and locked himself in with the children. A great cry went up from the boys inside and the people outside, and he stood over the children with an axe raised until he was promised pardon and safety in the fullest terms.[[cite:cb16-gerald-robber]] Fenton took the story as proof that the earl himself lived at times at Haverford.[[cite:cb16-fenton-hwest]]",
     "Adroddodd Gerallt hefyd stori o’r tu mewn i’r castell. Cedwid lleidr enwog mewn gefynnau yn un o’i dyrau. Arferai tri bachgen ymweld ag ef: mab Iarll Clare a dau arall, un yn fab i arglwydd y castell a’r llall yn ŵyr iddo, a oedd yn cael eu magu yno. Gwnâi’r lleidr saethau iddynt. Un diwrnod gofynnodd y bechgyn iddo gael ei ddwyn o’i ddaeargell. Arhosodd nes bod y ceidwad i ffwrdd, caeodd y drws a’i gloi ei hun i mewn gyda’r plant. Codwyd gwaedd fawr gan y bechgyn y tu mewn a’r bobl y tu allan, a safodd dros y plant â bwyell wedi’i chodi nes iddo gael addewid o bardwn a diogelwch yn y modd llawnaf.[[cite:cb16-gerald-robber]] Cymerodd Fenton y stori’n brawf fod yr iarll ei hun yn byw weithiau yn Hwlffordd.[[cite:cb16-fenton-hwest]]"),
    ("## From the Fitz Tancards to the Marshals", "## O Deulu Fitz Tancard i Deulu Marshal"),
    ("The family of Tancard held Haverford for three generations. Richard fitz Tancard was castellan when Gerald came, and his son Robert, the chief man of Rhos, founded a priory of Austin canons on the bank of the Cleddau, under the shadow of his castle.[[cite:cb16-cadw-hwest,cb16-lloyd-robert,cb16-lewis-hwest]] King John gave Robert a market on Sundays and a fair each May, but in 1210, for some offence that is not recorded, he took everything from him, and Robert died in exile the next year.[[cite:cb16-lloyd-robert]] In 1213 the castle was granted to William Marshal, Earl of Pembroke. Marshal was rebuilding Pembroke in stone at the time, and the town council thinks he did the same at Haverford.[[cite:cb16-hwtc-timeline,g03-hwtc-about]]",
     "Daliodd teulu Tancard Hwlffordd am dair cenhedlaeth. Richard fitz Tancard oedd y cwnstabl pan ddaeth Gerallt, a sefydlodd ei fab Robert, prif ŵr Rhos, briordy o ganoniaid Awstin ar lan Cleddau, yng nghysgod ei gastell.[[cite:cb16-cadw-hwest,cb16-lloyd-robert,cb16-lewis-hwest]] Rhoddodd y Brenin John farchnad ar y Sul a ffair bob Mai i Robert, ond yn 1210, am ryw drosedd nas cofnodwyd, cymerodd y cyfan oddi arno, a bu Robert farw’n alltud y flwyddyn ganlynol.[[cite:cb16-lloyd-robert]] Yn 1213 rhoddwyd y castell i William Marshal, Iarll Penfro. Roedd Marshal yn ailgodi Penfro mewn carreg ar y pryd, a chred cyngor y dref iddo wneud yr un peth yn Hwlffordd.[[cite:cb16-hwtc-timeline,g03-hwtc-about]]"),
    ("## Llywelyn Fawr at the Gates", "## Llywelyn Fawr wrth y Pyrth"),
    ("The Marshals’ hold on Pembrokeshire did not go unchallenged. In 1217 Llywelyn ab Iorwerth came south with his army, forded the Western Cleddau at Wolfsdale and made ready to storm Haverford. Iorwerth, the canon of Talley who had become bishop of St Davids, made peace between them. The burgesses gave the prince twenty-four hostages, as a pledge that they would accept his rule or pay him a thousand marks by Michaelmas.[[cite:cb16-lloyd-1217]]",
     "Ni chafodd gafael teulu Marshal ar Sir Benfro fynd heb ei herio. Yn 1217 daeth Llywelyn ab Iorwerth i’r de gyda’i fyddin, rhydiodd Gleddau Wen yn Wolfsdale a pharatoi i ruthro Hwlffordd. Gwnaeth Iorwerth, canon Talyllychau a ddaethai’n esgob Tyddewi, heddwch rhyngddynt. Rhoddodd y bwrdeisiaid bedwar gwystl ar hugain i’r tywysog, yn addewid y byddent yn derbyn ei lywodraeth neu’n talu mil o farciau iddo erbyn Gŵyl Fihangel.[[cite:cb16-lloyd-1217]]"),
    ("Three years later the earl’s tenants broke the truce, raiding the Cymry of Dyfed, driving off their cattle and burning their churches. In the first days of September 1220 Llywelyn marched again. On the first day he took Narberth, on the second he destroyed Wiston, and on the third he burned Haverford to the castle gate.[[cite:b3g-lloyd-1220,b3g-brut-1220]] The castle itself was not taken; Lewis wrote that the prince could make no impression on it.[[cite:cb16-lewis-hwest,b3g-lloyd-1220]] Llywelyn went round Rhos and Daugleddau in five days, and the men of Pembroke bought him off with a promise of a hundred pounds.[[cite:b3g-brut-1220,g05-lloyd-1220]]",
     "Dair blynedd yn ddiweddarach torrodd tenantiaid yr iarll y cadoediad, gan ysbeilio Cymry Dyfed, gyrru eu gwartheg a llosgi eu heglwysi. Ddyddiau cyntaf Medi 1220 gorymdeithiodd Llywelyn eto. Ar y diwrnod cyntaf cipiodd Arberth, ar yr ail dinistriodd Gas-wis, ac ar y trydydd llosgodd Hwlffordd hyd at borth y castell.[[cite:b3g-lloyd-1220,b3g-brut-1220]] Ni chipiwyd y castell ei hun; ysgrifennodd Lewis na allai’r tywysog wneud argraff arno.[[cite:cb16-lewis-hwest,b3g-lloyd-1220]] Aeth Llywelyn o amgylch Rhos a Daugleddau mewn pum niwrnod, a phrynodd gwŷr Penfro ef ymaith ag addewid o gan punt.[[cite:b3g-brut-1220,g05-lloyd-1220]]"),
    ("-> person-llywelyn-fawr.html | Llywelyn Fawr (Llywelyn ab Iorwerth)",
     "-> person-llywelyn-fawr.html | Llywelyn Fawr (Llywelyn ab Iorwerth)"),
    ("-> battle-narberth-and-wiston.html | Narberth and Wiston, 1220",
     "-> battle-narberth-and-wiston.html | Arberth a Chas-wis, 1220"),
    ("In 1257, after the great victory of the Cymry at Cymerau in the Tywi valley, Llywelyn ap Gruffudd came south. Narberth, Laugharne and Llansteffan were carried by storm, and with his allies the prince raided Rhos and threatened Haverford.[[cite:cb16-lloyd-1257]] The town, the council records, held firm.[[cite:cb16-hwtc-timeline]]",
     "Yn 1257, wedi buddugoliaeth fawr y Cymry yng Nghymerau yn nyffryn Tywi, daeth Llywelyn ap Gruffudd i’r de. Cipiwyd Arberth, Talacharn a Llansteffan trwy ruthr, a chyda’i gynghreiriaid ysbeiliodd y tywysog Ros a bygwth Hwlffordd.[[cite:cb16-lloyd-1257]] Safodd y dref, medd cofnodion y cyngor.[[cite:cb16-hwtc-timeline]]"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru"),
    ("## A Queen’s Castle", "## Castell Brenhines"),
    ("By 1248 the castle belonged to Humphrey de Bohun, and in 1265, in the Barons’ War, William de Valence, Earl of Pembroke, captured it.[[cite:cb16-hwtc-timeline]] In 1284 Edward I and Queen Eleanor of Castile came on pilgrimage to St Davids, and the king stayed at Haverford on 28 and 29 November.[[cite:cb16-hwtc-timeline,cb16-brown-castle]] Five years later, in 1289, the queen took the castle from Humphrey de Bohun in an exchange. In the short time before her death in 1290 she spent large sums on it, £407 by the town council’s reckoning, on stone buildings to the south and east of the inner ward. Cadw gives most of the masonry standing today to her work.[[cite:cb16-cadw-hwest,cb16-hwtc-timeline]]",
     "Erbyn 1248 roedd y castell yn eiddo i Humphrey de Bohun, ac yn 1265, yn Rhyfel y Barwniaid, cipiodd William de Valence, Iarll Penfro, ef.[[cite:cb16-hwtc-timeline]] Yn 1284 daeth Edward I a’r Frenhines Eleanor o Gastîl ar bererindod i Dyddewi, ac arhosodd y brenin yn Hwlffordd ar 28 a 29 Tachwedd.[[cite:cb16-hwtc-timeline,cb16-brown-castle]] Bum mlynedd wedyn, yn 1289, cymerodd y frenhines y castell gan Humphrey de Bohun yn gyfnewid. Yn yr amser byr cyn ei marw yn 1290 gwariodd symiau mawr arno, £407 yn ôl cyfrif cyngor y dref, ar adeiladau carreg i’r de a’r dwyrain o’r ward fewnol. Mae Cadw yn priodoli’r rhan fwyaf o’r gwaith maen sy’n sefyll heddiw i’w gwaith hi.[[cite:cb16-cadw-hwest,cb16-hwtc-timeline]]"),
    ("## Inside the Walls", "## Y Tu Mewn i’r Muriau"),
    ("Cadw describes the castle as two wards. The inner ward has round towers at its north-west and south-west corners, a square tower with a projecting turret at the south-east, and the rectangular keep at the north-east, now only footings. It was entered from the west through a gatehouse, where a building of the eighteenth century, from the castle’s years as a prison, now stands.[[cite:cb16-cadw-hwest]] Along the south side lay a spacious hall with large windows, and the private rooms were in an east range. The south-west and south-east towers rose three storeys. The south-east tower probably held the chapel, with a postern gate at its foot, and the north-west tower still keeps a wall-walk carried on a row of corbels.[[cite:cb16-cadw-hwest]]",
     "Mae Cadw yn disgrifio’r castell fel dwy ward. Mae gan y ward fewnol dyrau crwn yn ei chorneli gogledd-orllewinol a de-orllewinol, tŵr sgwâr gyda thyred yn ymwthio yn y de-ddwyrain, a’r gorthwr petryal yn y gogledd-ddwyrain, bellach yn sylfeini’n unig. Deuid i mewn o’r gorllewin trwy borthdy, lle saif heddiw adeilad o’r ddeunawfed ganrif o flynyddoedd y castell yn garchar.[[cite:cb16-cadw-hwest]] Ar hyd yr ochr ddeheuol roedd neuadd eang gyda ffenestri mawr, a’r ystafelloedd preifat mewn rhes ddwyreiniol. Codai tyrau’r de-orllewin a’r de-ddwyrain dri llawr. Daliai’r tŵr de-ddwyreiniol y capel, mae’n debyg, gyda dôr gefn wrth ei droed, ac mae’r tŵr gogledd-orllewinol yn dal i gadw rhodfa fur ar res o gorbelau.[[cite:cb16-cadw-hwest]]"),
    ("A survey made in 1577 lets us walk through the rooms. There was a hall forty-five feet long and twenty feet wide, with a fireplace, and beneath it a large room called the Coining House, from which a stair climbed to a walk called the Queen’s Arbour, with a round turret at its east corner. There was a chapel twenty-four feet long, a great chamber with a fireplace, a pantry, a kitchen with three chimneys and an inner court seventy feet square with a well. Under a round tower lay a strong prison called Brenhinock, and over the inner gate was the exchequer, with another prison beneath it.[[cite:cb16-brown-survey]] Beyond lay the castle green, half an acre in size, where the justices of the Great Sessions for Pembrokeshire opened their sessions and gave their judgements of life and death.[[cite:cb16-brown-survey]]",
     "Mae arolwg a wnaed yn 1577 yn ein galluogi i gerdded drwy’r ystafelloedd. Roedd neuadd bedair troedfedd a deugain o hyd ac ugain troedfedd o led, gyda lle tân, ac oddi tani ystafell fawr o’r enw’r Coining House, ac ohoni grisiau’n dringo i rodfa o’r enw’r Queen’s Arbour, gyda thyred crwn yn ei chornel ddwyreiniol. Roedd capel pedair troedfedd ar hugain o hyd, siambr fawr gyda lle tân, pantri, cegin â thair simnai a chwrt mewnol saith deg troedfedd yn sgwâr gyda ffynnon. Dan dŵr crwn roedd carchar cryf o’r enw Brenhinock, ac uwchben y porth mewnol roedd y siecr, gyda charchar arall oddi tano.[[cite:cb16-brown-survey]] Y tu hwnt roedd lawnt y castell, hanner erw o faint, lle’r agorai ustusiaid y Sesiwn Fawr dros Sir Benfro eu sesiynau a rhoi eu barn ar fywyd a marwolaeth.[[cite:cb16-brown-survey]]"),
    ("## Armour, Kings and the French", "## Arfau, Brenhinoedd a’r Ffrancwyr"),
    ("In the fourteenth century the castle had a line of great lords, among them Edward the Black Prince from 1359 to 1367, and the Crown repaired it between 1381 and 1385.[[cite:cb16-cadw-hwest]] In 1387–8 timber came by water from Carmarthen to the quay, a new stable ninety-two feet long was built and an old tower was rebuilt in stone. An inventory of September 1388 lists eighteen helmets and eighteen doublets, gauntlets of plate, two great guns and six iron hand guns, a barrel of gunpowder, a hundred and forty stone balls, six crossbows and four hundred arrows.[[cite:cb16-brown-castle]] Richard II came three times between 1394 and 1399, and Lewis wrote that a grant he confirmed during a stay here was the last public act of his reign.[[cite:cb16-hwtc-timeline,cb16-lewis-hwest]]",
     "Yn y bedwaredd ganrif ar ddeg roedd gan y castell gyfres o arglwyddi mawr, yn eu plith Edward y Tywysog Du o 1359 i 1367, a thrwsiodd y Goron ef rhwng 1381 a 1385.[[cite:cb16-cadw-hwest]] Yn 1387–8 daeth coed ar ddŵr o Gaerfyrddin i’r cei, codwyd stabl newydd deuddeg troedfedd a phedwar ugain o hyd ac ailgodwyd hen dŵr mewn carreg. Mae rhestr o Fedi 1388 yn nodi deunaw helm a deunaw dwbled, menig plât, dau wn mawr a chwe dryll llaw haearn, casgen o bowdr gwn, cant a deugain o beli carreg, chwe bwa croes a phedwar cant o saethau.[[cite:cb16-brown-castle]] Daeth Rhisiart II deirgwaith rhwng 1394 a 1399, ac ysgrifennodd Lewis mai rhodd a gadarnhaodd yn ystod arhosiad yma oedd gweithred gyhoeddus olaf ei deyrnasiad.[[cite:cb16-hwtc-timeline,cb16-lewis-hwest]]"),
    ("Then came the rising of Owain Glyndŵr. In August 1405 a large French army landed at Milford Haven to join him, and the Franco-Welsh host attacked Haverfordwest.[[cite:g03-ogs-1405]] They burned the town and the suburbs below the castle, but the garrison under the Earl of Arundel held out, and the army moved on to Tenby.[[cite:g20-ogs-pembs,cb16-lewis-hwest]] Brown found in the records that the gate near St Martin’s Church was badly damaged, and that the meadows of Trefgarn were laid waste by the men of the rising.[[cite:cb16-brown-castle]] In 1407–8 a new tower was built near the outer gate, with a new drawbridge and a covered well under the castle.[[cite:cb16-brown-castle]]",
     "Yna daeth gwrthryfel Owain Glyndŵr. Yn Awst 1405 glaniodd byddin Ffrengig fawr yn Aberdaugleddau i ymuno ag ef, ac ymosododd y llu Ffrengig-Gymreig ar Hwlffordd.[[cite:g03-ogs-1405]] Llosgasant y dref a’r maestrefi islaw’r castell, ond daliodd y garsiwn dan Iarll Arundel allan, ac aeth y fyddin ymlaen i Ddinbych-y-pysgod.[[cite:g20-ogs-pembs,cb16-lewis-hwest]] Cafodd Brown yn y cofnodion i’r porth ger Eglwys Sant Martin gael ei ddifrodi’n ddrwg, ac i ddolydd Trefgarn gael eu difetha gan wŷr y gwrthryfel.[[cite:cb16-brown-castle]] Yn 1407–8 codwyd tŵr newydd ger y porth allanol, gyda phont godi newydd a ffynnon wedi’i gorchuddio dan y castell.[[cite:cb16-brown-castle]]"),
    ("-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
     "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru"),
    ("-> event-glyndwrs-rising.html | The rising of Owain Glyndŵr",
     "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr"),
    ("## Tudor Years", "## Blynyddoedd y Tuduriaid"),
    ("Harri Tudur came this way in August 1485. After landing at Mill Bay he marched towards Haverfordwest, gathering support on the road.[[cite:t3b-pcnp-millbay,cb16-hwtc-timeline]] In 1532 Henry VIII granted the castle to Anne Boleyn, who held it until her death in 1536.[[cite:cb16-hwtc-timeline]] But the old fortress was already failing. In 1479 the young Edward, Prince of Wales, had ordered money from the lordship spent on its repair, yet the survey of 1577 found the gates, the portcullises and the rooms ‘all now utterlie decayed’. The town, which had once stood on the north side of the castle, now lay almost wholly on the south.[[cite:cb16-brown-survey]]",
     "Daeth Harri Tudur y ffordd hon yn Awst 1485. Wedi glanio ym Mae’r Felin gorymdeithiodd tua Hwlffordd, gan ennill cefnogaeth ar y ffordd.[[cite:t3b-pcnp-millbay,cb16-hwtc-timeline]] Yn 1532 rhoddodd Harri VIII y castell i Anne Boleyn, a’i daliodd hyd ei marw yn 1536.[[cite:cb16-hwtc-timeline]] Ond roedd yr hen gaer eisoes yn dadfeilio. Yn 1479 roedd Edward ifanc, Tywysog Cymru, wedi gorchymyn gwario arian o’r arglwyddiaeth ar ei drwsio, ond cafodd arolwg 1577 y pyrth, y porthcwlisau a’r ystafelloedd ‘all now utterlie decayed’. Roedd y dref, a safai unwaith i’r gogledd o’r castell, bellach bron i gyd i’r de.[[cite:cb16-brown-survey]]"),
    ("-> person-harri-tudur.html | Harri Tudur", "-> person-harri-tudur.html | Harri Tudur"),
    ("## The Civil War", "## Y Rhyfel Cartref"),
    ("In 1643 the Royalists repaired the castle as a stronghold, and over the next two years castle and town changed hands at least five times.[[cite:b3i-hwest]] In February 1644 Parliament’s men under Rowland Laugharne took the fort at Pill on Milford Haven. The news threw the Royalist leaders at Haverfordwest into such alarm that, it was told, a herd of cattle on a hill above the town at dusk was taken for soldiers, and they rode away in haste. Haverfordwest fell to Laugharne the next morning without a shot being fired.[[cite:cb16-phil-hwest-1644]] In July 1644 Colonel Gerard took the castle back for the King.[[cite:cb16-brown-civilwar,b3i-laws]]",
     "Yn 1643 trwsiodd y Brenhinwyr y castell yn gadarnle, a thros y ddwy flynedd nesaf newidiodd y castell a’r dref ddwylo o leiaf bum gwaith.[[cite:b3i-hwest]] Yn Chwefror 1644 cipiodd gwŷr y Senedd dan Rowland Laugharne y gaer ym Mhill ar Aberdaugleddau. Taflodd y newydd arweinwyr y Brenhinwyr yn Hwlffordd i’r fath fraw fel, meddid, i yr o wartheg ar fryn uwchben y dref yn y cyfnos gael ei chymryd am filwyr, ac iddynt farchogaeth ymaith ar frys. Syrthiodd Hwlffordd i Laugharne fore trannoeth heb danio ergyd.[[cite:cb16-phil-hwest-1644]] Yng Ngorffennaf 1644 cipiodd y Cyrnol Gerard y castell yn ôl dros y brenin.[[cite:cb16-brown-civilwar,b3i-laws]]"),
    ("The end came in the summer of 1645. On 1 August Laugharne routed the Royalist army on Colby Moor, three miles from the town, taking about seven hundred prisoners.[[cite:f22c-laws-colby,cb15-phil-colby]] The town was entered the next day, but a small garrison held on in the castle. The attack began on the Monday, with much powder spent to little purpose, and on the Tuesday the castle was stormed.[[cite:cb16-brown-civilwar,f22c-laws-colby]]",
     "Daeth y diwedd yn haf 1645. Ar 1 Awst gyrrodd Laugharne fyddin y Brenhinwyr ar ffo ar Ros Colby, dair milltir o’r dref, gan gymryd tua saith gant o garcharorion.[[cite:f22c-laws-colby,cb15-phil-colby]] Aed i mewn i’r dref drannoeth, ond daliodd garsiwn bach ati yn y castell. Dechreuodd yr ymosodiad ddydd Llun, gyda llawer o bowdr yn cael ei wario’n ofer, a dydd Mawrth rhuthrwyd y castell.[[cite:cb16-brown-civilwar,f22c-laws-colby]]"),
    ("-> battle-colby-moor.html | The battle of Colby Moor, 1645",
     "-> battle-colby-moor.html | Brwydr Rhos Colby, 1645"),
    ("-> person-rowland-laugharne.html | Rowland Laugharne",
     "-> person-rowland-laugharne.html | Rowland Laugharne"),
    ("## Cromwell’s Order", "## Gorchymyn Cromwell"),
    ("After the siege of Pembroke in 1648, Oliver Cromwell did not want Haverfordwest Castle to fall into hostile hands. On 12 July the county commissioners ordered the mayor and aldermen to call out the people of Rhos and the town and pull down ‘the works, walls and towers of the said castle’. Cromwell added in his own hand: ‘If a speedy course bee not taken to fulfill the com’ands of this Warrant, I shall be necessitated to consider of settling a garrison.’[[cite:cb16-brown-civilwar,cb16-phil-hwest-1648]] The town set to work, but without powder the walls were so hard to bring down that it asked for help, and on 14 July Cromwell called in the people of the hundreds of Dungleddy, Dewisland, Cemaes, Rhos and Cilgerran.[[cite:cb16-brown-civilwar,cb16-phil-hwest-1648]]",
     "Wedi gwarchae Penfro yn 1648, nid oedd Oliver Cromwell am i gastell Hwlffordd syrthio i ddwylo gelynion. Ar 12 Gorffennaf gorchmynnodd comisiynwyr y sir i’r maer a’r henaduriaid alw pobl Rhos a’r dref allan i dynnu i lawr ‘the works, walls and towers of the said castle’. Ychwanegodd Cromwell yn ei law ei hun: ‘If a speedy course bee not taken to fulfill the com’ands of this Warrant, I shall be necessitated to consider of settling a garrison.’[[cite:cb16-brown-civilwar,cb16-phil-hwest-1648]] Aeth y dref ati, ond heb bowdr roedd y muriau mor anodd eu dymchwel fel y gofynnodd am help, ac ar 14 Gorffennaf galwodd Cromwell bobl cantrefi Daugleddau, Pebidiog, Cemais, Rhos a Chilgerran i mewn.[[cite:cb16-brown-civilwar,cb16-phil-hwest-1648]]"),
    ("Even so, much of the castle survived, and Brown found the greater part of the keep still standing in 1914. A Parliamentary survey of 1653 described a ruinous castle covering about two acres with its ditch, the site let to a shoemaker, and valued the old walls at only ten pounds, since good stone could be quarried near the town just as cheaply.[[cite:cb16-brown-civilwar]] That same year, the town council records, people used stones from the broken castle to rebuild their own houses.[[cite:b3i-hwest]]",
     "Er hynny goroesodd llawer o’r castell, a chafodd Brown y rhan fwyaf o’r gorthwr yn dal i sefyll yn 1914. Disgrifiodd arolwg y Senedd yn 1653 gastell adfeiliedig yn cwmpasu tua dwy erw gyda’i ffos, a’r safle ar osod i grydd, a phrisio’r hen furiau ar ddeg punt yn unig, gan y gellid cloddio cerrig da ger y dref yr un mor rhad.[[cite:cb16-brown-civilwar]] Yr un flwyddyn, medd cofnodion cyngor y dref, defnyddiodd pobl gerrig o’r castell drylliedig i ailgodi eu tai eu hunain.[[cite:b3i-hwest]]"),
    ("-> battle-the-siege-of-pembroke-1648.html | The siege of Pembroke, 1648",
     "-> battle-the-siege-of-pembroke-1648.html | Gwarchae Penfro, 1648"),
    ("## Gaol, Police Station and Record Office", "## Carchar, Gorsaf Heddlu ac Archifdy"),
    ("The castle found a new use. A prison was built on its site in 1779, and when the French landed at Fishguard in 1797, 415 of their captured soldiers were held there.[[cite:cb16-hwtc-timeline]] A new prison, built in the outer ward, replaced the older ones in 1820.[[cite:cb16-hwtc-timeline,cb16-cadw-hwest]] Fenton had hoped for just such a use: better, he thought, to make an old castle into a gaol than to build a new prison.[[cite:cb16-fenton-hwest]] Lewis, writing in 1849, found the remains of the castle given over to the common gaol of Pembrokeshire, with eight wards, workrooms and airing-yards, and a public walk along the top of the castle hill with views over the river and the ruins of the priory.[[cite:cb16-lewis-hwest]] The prison closed in 1878 and became the headquarters of the county police, and in 1967 the Pembrokeshire Record Office and a museum moved in.[[cite:cb16-hwtc-timeline]]",
     "Cafodd y castell ddefnydd newydd. Codwyd carchar ar ei safle yn 1779, a phan laniodd y Ffrancwyr yn Abergwaun yn 1797 cadwyd 415 o’u milwyr a ddaliwyd yno.[[cite:cb16-hwtc-timeline]] Daeth carchar newydd, a godwyd yn y ward allanol, yn lle’r rhai hŷn yn 1820.[[cite:cb16-hwtc-timeline,cb16-cadw-hwest]] Roedd Fenton wedi gobeithio am union ddefnydd o’r fath: gwell, yn ei farn ef, oedd gwneud hen gastell yn garchar na chodi carchar newydd.[[cite:cb16-fenton-hwest]] Cafodd Lewis, yn ysgrifennu yn 1849, weddillion y castell wedi’u rhoi i garchar cyffredin Sir Benfro, gydag wyth ward, gweithdai ac iardiau awyr, a rhodfa gyhoeddus ar hyd pen bryn y castell gyda golygfeydd dros yr afon ac adfeilion y priordy.[[cite:cb16-lewis-hwest]] Caeodd y carchar yn 1878 a dod yn bencadlys heddlu’r sir, ac yn 1967 symudodd Archifdy Sir Benfro ac amgueddfa i mewn.[[cite:cb16-hwtc-timeline]]"),
    ("-> event-the-french-land.html | The French land at Fishguard, 1797",
     "-> event-the-french-land.html | Glaniad y Ffrancwyr yn Abergwaun, 1797"),
    ("## Haverfordwest Castle Today", "## Castell Hwlffordd Heddiw"),
    ("In April 1914 the Pembrokeshire Association for the Preservation of Ancient Monuments dug the courtyard to a depth of thirteen feet, looking for a fabled secret passage to the town. They found none, but they explored the dungeon under the Brehinock Tower, sixteen feet below the tower’s lowest floor, and cleared a well-built stair that led straight up into the castle through a wall seven feet thick.[[cite:cb16-brown-1914]] Today the castle, the gaol building and the Governor’s House are being made into a new place for visitors that will tell the story of Pembrokeshire.[[cite:cb16-hwtc-timeline]] From the castle hill the view still runs over the river and the priory, as Lewis saw it in 1849.[[cite:cb16-lewis-hwest]]",
     "Yn Ebrill 1914 cloddiodd Cymdeithas Sir Benfro er Diogelu Henebion y cwrt i ddyfnder o dair troedfedd ar ddeg, yn chwilio am dwnnel cudd chwedlonol i’r dref. Ni chawsant un, ond archwiliasant y ddaeargell dan Dŵr Brehinock, un droedfedd ar bymtheg dan lawr isaf y tŵr, a chlirio grisiau wedi’u hadeiladu’n dda a arweiniai’n syth i fyny i’r castell trwy fur saith troedfedd o drwch.[[cite:cb16-brown-1914]] Heddiw mae’r castell, adeilad y carchar a Thŷ’r Llywodraethwr yn cael eu gwneud yn lle newydd i ymwelwyr a fydd yn adrodd stori Sir Benfro.[[cite:cb16-hwtc-timeline]] O fryn y castell mae’r olygfa’n dal i ymestyn dros yr afon a’r priordy, fel y gwelodd Lewis hi yn 1849.[[cite:cb16-lewis-hwest]]"),
    ("-> town-haverfordwest.html | Haverfordwest", "-> town-haverfordwest.html | Hwlffordd"),
    ("-> place-wiston-castle.html | Wiston Castle, burned by Llywelyn in 1220",
     "-> place-wiston-castle.html | Castell Cas-wis, a losgwyd gan Lywelyn yn 1220"),
    ("-> place-picton-castle.html | Picton Castle", "-> place-picton-castle.html | Castell Pictwn"),
    ("-> place-narberth-castle.html | Narberth Castle", "-> place-narberth-castle.html | Castell Arberth"),
])

# ======================================================================
_page("narberth-castle", [
    ("Narberth Castle stands on a steep spur above the place where Narberth Brook was forded, at the southern edge of the town.[[cite:cb16-cadw-sam-narberth]] Two round towers still rise from its ruins. But the story of the place reaches back far beyond its stones, to the court of Pwyll, Prince of Dyfed, in the First Branch of the Mabinogi, and through it runs the long struggle of the princes of Wales to win back the land of Dyfed.[[cite:g44-guest-pwyll,cb16-fenton-narberth]]",
     "Saif Castell Arberth ar sbardun serth uwchben y man lle rhydid Nant Arberth, ar gwr deheuol y dref.[[cite:cb16-cadw-sam-narberth]] Mae dau dŵr crwn yn dal i godi o’i adfeilion. Ond mae stori’r lle’n ymestyn ymhell y tu hwnt i’w gerrig, i lys Pwyll, Pendefig Dyfed, yng Nghainc Gyntaf y Mabinogi, a thrwyddi rhed brwydr hir tywysogion Cymru i ennill tir Dyfed yn ôl.[[cite:g44-guest-pwyll,cb16-fenton-narberth]]"),
    ("|| Stands | On a spur over the crossing of Narberth Brook, south of the town[[cite:cb16-cadw-sam-narberth]]",
     "|| Saif | Ar sbardun uwchben croesfan Nant Arberth, i’r de o’r dref[[cite:cb16-cadw-sam-narberth]]"),
    ("|| First recorded | 1116, when Gruffudd ap Rhys burned it[[cite:cb16-cadw-sam-narberth,g07-brut-1113]]",
     "|| Cofnod cyntaf | 1116, pan losgodd Gruffudd ap Rhys ef[[cite:cb16-cadw-sam-narberth,g07-brut-1113]]"),
    ("|| Stone castle | Built soon after 1257[[cite:cb16-cadw-lb-narberth,cb16-cadw-sam-narberth]]",
     "|| Castell carreg | Fe’i codwyd yn fuan wedi 1257[[cite:cb16-cadw-lb-narberth,cb16-cadw-sam-narberth]]"),
    ("|| Welsh name | Arberth[[cite:t3b-morgan-narberth]]", "|| Enw Cymraeg | Arberth[[cite:t3b-morgan-narberth]]"),
    ("|| Protected | Grade I listed (6473) and a scheduled monument (PE040)[[cite:cb16-cadw-lb-narberth,cb16-cadw-sam-narberth]]",
     "|| Gwarchodaeth | Rhestredig Gradd I (6473) a heneb gofrestredig (PE040)[[cite:cb16-cadw-lb-narberth,cb16-cadw-sam-narberth]]"),
    ("## Arberth of the Mabinogi", "## Arberth y Mabinogi"),
    ("Long before any Norman came to Dyfed, Arberth was a royal place. In the First Branch of the Mabinogi, Pwyll, Prince of Dyfed, has his chief court at Arberth, and above it rises the mound of Gorsedd Arberth.[[cite:g44-guest-pwyll]] Whoever sat on that mound, one of his court told him, could not leave it without receiving wounds or blows, or else seeing a wonder. Pwyll sat there, and they saw a lady on a great white horse, in a garment of shining gold, coming slowly along the highway from the mound. She was Rhiannon.[[cite:f13a-guest-pwyll,g44-guest-pwyll]] In the Third Branch, Pryderi, Manawydan, Rhiannon and Cigfa feast at Arberth and climb the Gorsedd, and after a peal of thunder and a fall of mist they see neither house, nor beast, nor smoke, nor fire in all the land.[[cite:g11-guest-manawyddan]]",
     "Ymhell cyn i unrhyw Norman ddod i Ddyfed, roedd Arberth yn lle brenhinol. Yng Nghainc Gyntaf y Mabinogi mae prif lys Pwyll, Pendefig Dyfed, yn Arberth, ac uwch ei ben mae twmpath Gorsedd Arberth.[[cite:g44-guest-pwyll]] Pwy bynnag a eisteddai ar y twmpath hwnnw, meddai un o’i lys wrtho, ni allai fynd oddi yno heb gael clwyfau neu ergydion, neu ynteu weld rhyfeddod. Eisteddodd Pwyll yno, a gwelsant wraig ar farch mawr gwyn, mewn gwisg o aur disglair, yn dod yn araf ar hyd y briffordd o’r twmpath. Rhiannon oedd hi.[[cite:f13a-guest-pwyll,g44-guest-pwyll]] Yn y Drydedd Gainc mae Pryderi, Manawydan, Rhiannon a Chigfa yn gwledda yn Arberth ac yn dringo’r Orsedd, ac wedi taran a chawod o niwl ni welant na thŷ, na bwystfil, na mwg, na thân yn yr holl wlad.[[cite:g11-guest-manawyddan]]"),
    ('The Third Branch goes on to tell how the spell was lifted. The friends went to England and lived by their crafts, though Cigfa told Manawydan that shoemaking did not become a man so nobly born.[[cite:pxb-man-guest]] Back in Dyfed, a wild boar of pure white led Pryderi’s dogs to a fortress where his hands stuck to a bowl and his feet to the slab beneath it.[[cite:pxb-man-guest]] In the end Manawydan caught a mouse, and Llwyd son of Cil Coed came to bargain for its life, confessing: ‘I am Llwyd the son of Kilcoed, and I cast the charm over the seven Cantrevs of Dyved,’ to avenge Gwawl. So Manawydan won the release of Rhiannon and Pryderi.[[cite:pxb-man-guest,g11-guest-manawyddan]]',
     'Mae’r Drydedd Gainc yn mynd ymlaen i ddweud sut y codwyd yr hud. Aeth y cyfeillion i Loegr a byw ar eu crefftau, er i Gigfa ddweud wrth Fanawydan nad oedd cryddiaeth yn gweddu i ŵr mor fonheddig.[[cite:pxb-man-guest]] Yn ôl yn Nyfed, arweiniodd baedd gwyn disglair gŵn Pryderi at gaer lle glynodd ei ddwylo wrth ffiol a’i draed wrth y llech oddi tani.[[cite:pxb-man-guest]] Yn y diwedd daliodd Manawydan lygoden, a daeth Llwyd fab Cil Coed i fargeinio am ei bywyd, gan gyfaddef: ‘Myfi yw Llwyd fab Cil Coed, a myfi a fwriodd yr hud ar seith cantref Dyfed,’ i ddial am Wawl. Felly yr enillodd Manawydan ryddid Rhiannon a Phryderi.[[cite:pxb-man-guest,g11-guest-manawyddan]]'),
    ("-> person-manawydan.html | Manawydan son of Llŷr", "-> person-manawydan.html | Manawydan fab Llŷr"),
    ("-> person-pwyll.html | Pwyll, Prince of Dyfed", "-> person-pwyll.html | Pwyll, Pendefig Dyfed"),
    ("-> person-rhiannon.html | Rhiannon", "-> person-rhiannon.html | Rhiannon"),
    ("Samuel Lewis, in 1849, noted that the place appears early as the home of the rulers of the country, Pwyll setting out from his palace at Narberth to hunt in the vale of Cych.[[cite:f15a-lewis-narberth]] Richard Fenton went further. He believed there had been a princely seat here long before the Normans, and that the Norman lords, by building on the same spots, only showed how well the old princes had chosen.[[cite:cb16-fenton-narberth]] Visit Pembrokeshire notes the belief that the castle hill itself may once have held Pwyll’s palace.[[cite:g44-vp-narberth]] The name, Thomas Morgan explained, was Arberth, and because people said yn Arberth, in Arberth, the n stuck to the front of the word, giving Narberth.[[cite:t3b-morgan-narberth]]",
     "Nododd Samuel Lewis, yn 1849, fod y lle’n ymddangos yn gynnar yn gartref i reolwyr y wlad, gyda Phwyll yn cychwyn o’i lys yn Arberth i hela yng Nglyn Cuch.[[cite:f15a-lewis-narberth]] Aeth Richard Fenton ymhellach. Credai fod llys tywysogaidd yma ymhell cyn y Normaniaid, a bod yr arglwyddi Normanaidd, trwy godi ar yr un mannau, ond yn dangos mor dda y dewisodd yr hen dywysogion.[[cite:cb16-fenton-narberth]] Mae Croeso Sir Benfro yn nodi’r gred y bu llys Pwyll unwaith ar fryn y castell ei hun.[[cite:g44-vp-narberth]] Arberth oedd yr enw, esboniodd Thomas Morgan, a chan fod pobl yn dweud yn Arberth, glynodd yr n wrth flaen y gair, gan roi Narberth yn Saesneg.[[cite:t3b-morgan-narberth]]"),
    ("## The Perrots and the First Castle", "## Teulu Perrot a’r Castell Cyntaf"),
    ("After Arnulf de Montgomery seized Pembroke in the reign of William Rufus, Narberth became the head of a lordship. Fenton and Lewis both wrote that it fell to a knight named Stephen Perrot, who raised his first defences not here but on the top of a forested ridge between Narberth and Templeton, still called Camp Hill.[[cite:cb16-fenton-narberth,f15a-lewis-narberth]] Cadw’s listing calls that earlier fort Sentence Castle.[[cite:cb16-cadw-lb-narberth]] Then Sir Andrew Perrot built a castle on the present site, commanding the pass of the valley along which the high road ran. He garrisoned it with Flemings and built houses for them under its walls, and so the town began.[[cite:f15a-lewis-narberth,cb16-fenton-narberth]] Fenton believed Sir Andrew also founded the church, which is dedicated to St Andrew.[[cite:cb16-fenton-narberth]]",
     "Wedi i Arnulf de Montgomery gipio Penfro yn nheyrnasiad Gwilym Goch, daeth Arberth yn ben ar arglwyddiaeth. Ysgrifennodd Fenton a Lewis ill dau iddi syrthio i farchog o’r enw Stephen Perrot, a gododd ei amddiffynfeydd cyntaf nid yma ond ar ben crib goediog rhwng Arberth a Templeton, a elwir Camp Hill o hyd.[[cite:cb16-fenton-narberth,f15a-lewis-narberth]] Mae rhestriad Cadw yn galw’r gaer gynharach honno yn Gastell Sentence.[[cite:cb16-cadw-lb-narberth]] Yna cododd Syr Andrew Perrot gastell ar y safle presennol, yn gwylio bwlch y dyffryn lle rhedai’r briffordd. Rhoddodd garsiwn o Ffleminiaid ynddo a chodi tai iddynt dan ei furiau, ac felly y dechreuodd y dref.[[cite:f15a-lewis-narberth,cb16-fenton-narberth]] Credai Fenton mai Syr Andrew hefyd a sefydlodd yr eglwys, a gysegrwyd i Sant Andreas.[[cite:cb16-fenton-narberth]]"),
    ("Cadw is more careful about dates. Earthworks under the ruin may belong to a first castle of about 1100, but that castle was probably of timber for well over a century.[[cite:cb16-cadw-sam-narberth]]",
     "Mae Cadw yn fwy gofalus ynghylch dyddiadau. Efallai fod gwrthgloddiau dan yr adfail yn perthyn i gastell cyntaf o tua 1100, ond pren oedd y castell hwnnw, mae’n debyg, am ymhell dros ganrif.[[cite:cb16-cadw-sam-narberth]]"),
    ("## Burned by the Princes", "## Llosgwyd gan y Tywysogion"),
    ("The first time the castle appears in the record, it is in flames. In the spring of 1116 Gruffudd ap Rhys, heir of Deheubarth, attacked ‘the castle that was near Arberth, and burned it’, then struck at Llandovery, Swansea and Carmarthen.[[cite:g07-brut-1113,tg3011a-ll2-1116]] Crowds of young men of the Cymry gathered to him, and he led a great force into Ceredigion.[[cite:tg3011a-ll2-1116]] Fenton thought the works Gruffudd levelled may have been Stephen Perrot’s fort on the ridge.[[cite:cb16-fenton-narberth]]",
     "Y tro cyntaf yr ymddengys y castell yn y cofnodion, mae ar dân. Yng ngwanwyn 1116 ymosododd Gruffudd ap Rhys, etifedd Deheubarth, ar ‘y castell a oedd ger Arberth, a’i losgi’, ac yna taro Llanymddyfri, Abertawe a Chaerfyrddin.[[cite:g07-brut-1113,tg3011a-ll2-1116]] Heidiodd tyrfaoedd o wŷr ifanc y Cymry ato, ac arweiniodd lu mawr i Geredigion.[[cite:tg3011a-ll2-1116]] Credai Fenton mai caer Stephen Perrot ar y grib oedd y gwaith a fwriodd Gruffudd i’r llawr, efallai.[[cite:cb16-fenton-narberth]]"),
    ("-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys", "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys"),
    ("Cadw notes that the castle may have been attacked again in 1159.[[cite:cb16-cadw-sam-narberth]] In December 1215 Llywelyn ab Iorwerth led the princes of Wales into the south, Rhys Gryg and Maelgwn ap Rhys among them. Carmarthen fell in five days, then Kidwelly, Llansteffan, St Clears, Laugharne, Narberth and Newport, and at the end of the month Cardigan and Cilgerran.[[cite:g50-lloyd2-maelgwn]] At Aberdyfi early in 1216, before an assembly that Lloyd called virtually a Welsh parliament, the won lands were shared out among the princes.[[cite:g50-lloyd2-maelgwn]]",
     "Mae Cadw yn nodi y gallai’r castell fod wedi’i ymosod eto yn 1159.[[cite:cb16-cadw-sam-narberth]] Yn Rhagfyr 1215 arweiniodd Llywelyn ab Iorwerth dywysogion Cymru i’r de, Rhys Gryg a Maelgwn ap Rhys yn eu plith. Syrthiodd Caerfyrddin mewn pum niwrnod, yna Cydweli, Llansteffan, Sanclêr, Talacharn, Arberth a Threfdraeth, ac ar ddiwedd y mis Aberteifi a Chilgerran.[[cite:g50-lloyd2-maelgwn]] Yn Aberdyfi ar ddechrau 1216, gerbron cynulliad a alwodd Lloyd bron yn senedd Gymreig, rhannwyd y tiroedd a enillwyd rhwng y tywysogion.[[cite:g50-lloyd2-maelgwn]]"),
    ("-> person-llywelyn-fawr.html | Llywelyn Fawr", "-> person-llywelyn-fawr.html | Llywelyn Fawr"),
    ("The Flemings rebuilt Narberth, but in 1220, after they had broken the peace with raids on the Cymry, Llywelyn came again. On the first day of his campaign he took Narberth by force and threw it down; the next day he destroyed Wiston and burned its town.[[cite:b3g-brut-1220,ch1-brut-wiston]] The king afterwards wrote to the knights and tenants of Pembroke, telling them to help their earl rebuild ‘the castles of Narberth and Wiston which had been destroyed’.[[cite:cb15-laws-wiston]]",
     "Ailgododd y Ffleminiaid Arberth, ond yn 1220, wedi iddynt dorri’r heddwch trwy ysbeilio’r Cymry, daeth Llywelyn eto. Ar ddiwrnod cyntaf ei ymgyrch cipiodd Arberth trwy rym a’i fwrw i lawr; drannoeth dinistriodd Gas-wis a llosgi ei thref.[[cite:b3g-brut-1220,ch1-brut-wiston]] Ysgrifennodd y brenin wedyn at farchogion a thenantiaid Penfro, yn dweud wrthynt am helpu eu hiarll i ailgodi ‘cestyll Arberth a Chas-wis a ddinistriwyd’.[[cite:cb15-laws-wiston]]"),
    ("-> battle-narberth-and-wiston.html | Narberth and Wiston, 1220",
     "-> battle-narberth-and-wiston.html | Arberth a Chas-wis, 1220"),
    ("## The Mortimers and the Rising of 1257", "## Teulu Mortimer a Gwrthryfel 1257"),
    ("Narberth came to the Mortimers through Maud de Braose, wife of Roger Mortimer, and from 1247 Roger, Lord of Wigmore, held it.[[cite:g03-mortimer-narberth,cb16-cadw-sam-narberth]] These were hard years for the lords of Narberth. In March 1253 a force from Pembroke and Rhos was sent into Cemaes, but the Cymry rose and drove it off with the loss of many men, horses and all its plunder, and Henry Wogan, constable of Arberth, was among the slain.[[cite:cb16-laws-1257]]",
     "Daeth Arberth i deulu Mortimer trwy Maud de Braose, gwraig Roger Mortimer, ac o 1247 daliai Roger, Arglwydd Wigmore, ef.[[cite:g03-mortimer-narberth,cb16-cadw-sam-narberth]] Roedd y rhain yn flynyddoedd caled i arglwyddi Arberth. Ym Mawrth 1253 anfonwyd llu o Benfro a Rhos i Gemais, ond cododd y Cymry a’i yrru ymaith gan golli llawer o wŷr, ceffylau a’i holl ysbail, a lladdwyd Henry Wogan, cwnstabl Arberth.[[cite:cb16-laws-1257]]"),
    ("Then, in June 1257, the Cymry won a great victory at Cymerau in the Tywi valley. Maredudd ap Rhys Gryg marched into Pembrokeshire with his victorious men and destroyed the castles of Llansteffan, Laugharne, Arberth and Maen.[[cite:cb16-laws-1257]] Lloyd wrote that Laugharne, Llansteffan and Narberth were carried by storm, and Cadw that the castle was completely destroyed in the rising of the Cymry under Llywelyn ap Gruffudd.[[cite:cb16-lloyd-1257,cb16-cadw-sam-narberth]] Lewis, too, gave the fall of the castle to Llywelyn ap Gruffudd, though he dated it to 1256.[[cite:cb16-lewis-narberth]] Laws added that in that raid the Cymry plundered the Pembrokeshire salt-works, a rich prize, since the king had destroyed the Welsh brine-works some time before.[[cite:cb16-laws-1257]]",
     "Yna, ym Mehefin 1257, enillodd y Cymry fuddugoliaeth fawr yng Nghymerau yn nyffryn Tywi. Gorymdeithiodd Maredudd ap Rhys Gryg i Sir Benfro gyda’i wŷr buddugol a dinistrio cestyll Llansteffan, Talacharn, Arberth a Maen.[[cite:cb16-laws-1257]] Ysgrifennodd Lloyd i Dalacharn, Llansteffan ac Arberth gael eu cipio trwy ruthr, a Cadw i’r castell gael ei ddinistrio’n llwyr yng ngwrthryfel y Cymry dan Lywelyn ap Gruffudd.[[cite:cb16-lloyd-1257,cb16-cadw-sam-narberth]] Rhoddodd Lewis hefyd gwymp y castell i Lywelyn ap Gruffudd, er iddo ei ddyddio i 1256.[[cite:cb16-lewis-narberth]] Ychwanegodd Laws i’r Cymry ysbeilio gweithfeydd halen Sir Benfro yn y cyrch hwnnw, gwobr gyfoethog, gan fod y brenin wedi dinistrio gweithfeydd heli’r Cymry beth amser ynghynt.[[cite:cb16-laws-1257]]"),
    ("-> person-maredudd-ap-rhys-gryg.html | Maredudd ap Rhys Gryg", "-> person-maredudd-ap-rhys-gryg.html | Maredudd ap Rhys Gryg"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru"),
    ("## The Stone Castle", "## Y Castell Carreg"),
    ("It was after 1257, most likely under Mortimer, that the castle was rebuilt in stone.[[cite:cb16-cadw-sam-narberth,cb16-cadw-lb-narberth]] Cadw describes a roughly rectangular enclosure about fifty metres from north to south, walled in limestone rubble, with a round drum tower at each corner. Only the two southern towers, each of three storeys, still stand high. Midway along the west side was a small D-shaped turret, and on the east a larger D-shaped tower.[[cite:cb16-cadw-sam-narberth]] The castle was entered from the north across a ditch, beyond which there may have been an outer ward, and a half-moon outwork covered the south front.[[cite:cb16-cadw-sam-narberth,cb16-cadw-lb-narberth]]",
     "Wedi 1257, dan Mortimer yn ôl pob tebyg, yr ailgodwyd y castell mewn carreg.[[cite:cb16-cadw-sam-narberth,cb16-cadw-lb-narberth]] Mae Cadw yn disgrifio lloc bras-betryal tua hanner can metr o’r gogledd i’r de, gyda muriau o rwbel calchfaen, a thŵr drwm crwn ar bob cornel. Dim ond y ddau dŵr deheuol, tri llawr yr un, sy’n dal i sefyll yn uchel. Hanner ffordd ar hyd yr ochr orllewinol roedd tyred bach siâp D, ac ar y dwyrain dŵr mwy siâp D.[[cite:cb16-cadw-sam-narberth]] Deuid i mewn i’r castell o’r gogledd dros ffos, ac efallai fod ward allanol y tu hwnt iddi, a gwarchodai gwaith allanol hanner lleuad y ffrynt deheuol.[[cite:cb16-cadw-sam-narberth,cb16-cadw-lb-narberth]]"),
    ("Inside, against the south wall, stood a great hall of two storeys, making an L with a vaulted building of two storeys against the east wall; its window details belong to the late thirteenth or early fourteenth century.[[cite:cb16-cadw-sam-narberth]] The listing names the rooms. The south-east tower held the bakehouse and the chapel, and the south-west tower the larder with two chambers above it; to the north were the kitchens with a hall over them. On the east a vaulted cellar survives, with traces of the window of the great chamber above it, and a tower with two garderobes that held the buttery. The great tower, with its forebuilding and the gatehouse, lies hidden at the north end of the site.[[cite:cb16-cadw-lb-narberth,t3b-cadw-narberth-castle]]",
     "Y tu mewn, yn erbyn y mur deheuol, safai neuadd fawr ddeulawr, yn ffurfio L gydag adeilad deulawr â chromen yn erbyn y mur dwyreiniol; perthyn manylion ei ffenestri i ddiwedd y drydedd ganrif ar ddeg neu ddechrau’r bedwaredd ar ddeg.[[cite:cb16-cadw-sam-narberth]] Mae’r rhestriad yn enwi’r ystafelloedd. Yn y tŵr de-ddwyreiniol roedd y popty a’r capel, ac yn y tŵr de-orllewinol y pantri gyda dwy siambr uwch ei ben; i’r gogledd roedd y ceginau gyda neuadd uwchben. Ar y dwyrain mae seler â chromen wedi goroesi, gydag olion ffenestr y siambr fawr uwch ei phen, a thŵr gyda dau dŷ bach lle’r oedd y bwtri. Mae’r tŵr mawr, gyda’i flaenadeilad a’r porthdy, ynghudd ym mhen gogleddol y safle.[[cite:cb16-cadw-lb-narberth,t3b-cadw-narberth-castle]]"),
    ("In 1299 the castle was burned in a minor attack, but it was repaired, and Cadw thinks this work explains the domestic buildings that survive.[[cite:cb16-cadw-sam-narberth,cb16-cadw-lb-narberth]] An inventory of the castle survives from 1330.[[cite:cb16-cadw-sam-narberth]]",
     "Yn 1299 llosgwyd y castell mewn ymosodiad bach, ond fe’i trwsiwyd, a chred Cadw mai’r gwaith hwn sy’n esbonio’r adeiladau domestig sydd wedi goroesi.[[cite:cb16-cadw-sam-narberth,cb16-cadw-lb-narberth]] Mae rhestr o eiddo’r castell wedi goroesi o 1330.[[cite:cb16-cadw-sam-narberth]]"),
    ("## Mortimer, Glyndŵr and York", "## Mortimer, Glyndŵr ac Efrog"),
    ("Fenton traced the castle from the Mortimers to Roger, Earl of March, in the time of Edward III, then to the Crown when Roger fell, back to his restored grandson, and on to Richard, Duke of York, heir of the last Roger Mortimer.[[cite:cb16-fenton-narberth]] In 1402 Narberth was taken out of Mortimer hands, when Edmund Mortimer joined Owain Glyndŵr.[[cite:g03-mortimer-narberth]] By 1424 the castle was recorded as in decay.[[cite:cb16-cadw-sam-narberth]]",
     "Olrheiniodd Fenton y castell o deulu Mortimer i Roger, Iarll y Mers, yn amser Edward III, yna i’r Goron pan gwympodd Roger, yn ôl i’w ŵyr a adferwyd, ac ymlaen i Risiart, Dug Efrog, etifedd y Roger Mortimer olaf.[[cite:cb16-fenton-narberth]] Yn 1402 cymerwyd Arberth o ddwylo teulu Mortimer, pan ymunodd Edmund Mortimer ag Owain Glyndŵr.[[cite:g03-mortimer-narberth]] Erbyn 1424 cofnodwyd bod y castell yn dadfeilio.[[cite:cb16-cadw-sam-narberth]]"),
    ("-> person-owain-glyndwr.html | Owain Glyndŵr", "-> person-owain-glyndwr.html | Owain Glyndŵr"),
    ("The Duke of York granted Narberth to the Bishop of St Davids and to Gruffudd ap Nicholas, grandfather of Sir Rhys ap Thomas, and from 1461 it lay with the Crown.[[cite:cb16-fenton-narberth]] In 1485, as Richard III readied Pembroke Castle against Henry Tudor’s coming, the woods around Narberth were cut down to provide its fuel.[[cite:pb-evans-1485]]",
     "Rhoddodd Dug Efrog Arberth i Esgob Tyddewi ac i Ruffudd ap Nicolas, taid Syr Rhys ap Thomas, ac o 1461 bu yn nwylo’r Goron.[[cite:cb16-fenton-narberth]] Yn 1485, wrth i Risiart III baratoi castell Penfro rhag dyfodiad Harri Tudur, torrwyd y coedydd o amgylch Arberth i roi tanwydd iddo.[[cite:pb-evans-1485]]"),
    ("## Sir Rhys ap Thomas", "## Syr Rhys ap Thomas"),
    ("In 1516 Henry VIII granted the lordship and castle to Sir Rhys ap Thomas, ‘in recompense for his good services in the wars, as well in England and Wales as beyond seas done’.[[cite:cb16-fenton-narberth,cb16-cadw-lb-narberth]] Rhys was the greatest man in south-west Wales. He had brought Henry Tudor an army of well-trained men in 1485 and was knighted on the field of Bosworth.[[cite:t3b-pcnp-millbay]] In 1507 he held a great tournament at Carew, with almost royal splendour, in honour of the patron saint of the Order of the Garter.[[cite:cb16-laws-rhys]] John Leland, the king’s antiquary, called Narberth ‘a praty pile of old Sir Rees’s’.[[cite:cb16-fenton-narberth,f15a-lewis-narberth]] Laws thought Rhys’s work there was repair rather than new building.[[cite:cb16-laws-rhys]]",
     "Yn 1516 rhoddodd Harri VIII yr arglwyddiaeth a’r castell i Syr Rhys ap Thomas, ‘yn dâl am ei wasanaeth da yn y rhyfeloedd, yn Lloegr a Chymru a thros y môr’.[[cite:cb16-fenton-narberth,cb16-cadw-lb-narberth]] Rhys oedd gŵr mwyaf de-orllewin Cymru. Roedd wedi dod â byddin o wŷr wedi’u hyfforddi’n dda i Harri Tudur yn 1485 a’i urddo’n farchog ar faes Bosworth.[[cite:t3b-pcnp-millbay]] Yn 1507 cynhaliodd dwrnamaint mawr yng Nghaeriw, gyda rhwysg bron yn frenhinol, er anrhydedd i nawddsant Urdd y Gardas.[[cite:cb16-laws-rhys]] Galwodd John Leland, hynafiaethydd y brenin, Arberth yn ‘a praty pile of old Sir Rees’s’.[[cite:cb16-fenton-narberth,f15a-lewis-narberth]] Credai Laws mai trwsio yn hytrach na chodi o’r newydd oedd gwaith Rhys yno.[[cite:cb16-laws-rhys]]"),
    ("-> person-rhys-ap-thomas.html | Sir Rhys ap Thomas", "-> person-rhys-ap-thomas.html | Syr Rhys ap Thomas"),
    ("-> event-the-tournament-at-carew.html | The tournament at Carew, 1507",
     "-> event-the-tournament-at-carew.html | Twrnamaint Caeriw, 1507"),
    ("His grandson Rhys ap Gruffudd fell from favour. In 1531 he was charged with plotting with the King of Scots, and one charge was that he had mortgaged his lordships of Carew and Narberth to a London clothier for two thousand pounds to pay for his flight. Rhys denied it, saying he had no need of such a sum, and he held that the name Fitz Urien was his by right, as a descendant of Urien.[[cite:cb16-laws-rhys]] He was condemned, and Narberth went back to the Crown. It was then said to be in decay, yet a detailed survey of 1539 shows the castle fully occupied, and manorial courts were held there well into the sixteenth century.[[cite:cb16-cadw-lb-narberth,cb16-cadw-sam-narberth]]",
     "Collodd ei ŵyr Rhys ap Gruffudd ffafr. Yn 1531 fe’i cyhuddwyd o gynllwynio gyda Brenin yr Alban, ac un cyhuddiad oedd iddo forgeisio ei arglwyddiaethau, Caeriw ac Arberth, i ddilledydd o Lundain am ddwy fil o bunnoedd i dalu am ei ffoi. Gwadodd Rhys hynny, gan ddweud nad oedd angen y fath swm arno, a daliodd mai ei eiddo ef o hawl oedd yr enw Fitz Urien, yn ddisgynnydd i Urien.[[cite:cb16-laws-rhys]] Fe’i condemniwyd, ac aeth Arberth yn ôl i’r Goron. Dywedid bryd hynny ei fod yn dadfeilio, ond mae arolwg manwl o 1539 yn dangos y castell yn llawn, a chynhaliwyd llysoedd maenor yno ymhell i’r unfed ganrif ar bymtheg.[[cite:cb16-cadw-lb-narberth,cb16-cadw-sam-narberth]]"),
    ("## The Last Years", "## Y Blynyddoedd Olaf"),
    ("Lewis wrote that the castle suffered in the Civil War but stayed habitable until 1657, when it was part of the great estates of the Barlows of Slebech.[[cite:f15a-lewis-narberth]] Fenton saw a bond of 1677 made to ‘Richard Castle, of Narberth Castle’, who he thought lived there as a tenant of Slebech, and in the fourth year of James II Sir John Barlow won leave to hold a market and fairs in Narberth.[[cite:cb16-fenton-narberth]] Cadw says the castle was finally abandoned some time after 1677.[[cite:cb16-cadw-sam-narberth]]",
     "Ysgrifennodd Lewis i’r castell ddioddef yn y Rhyfel Cartref ond aros yn gyfannedd hyd 1657, pan oedd yn rhan o ystadau mawr teulu Barlow o Slebets.[[cite:f15a-lewis-narberth]] Gwelodd Fenton fond o 1677 i ‘Richard Castle, of Narberth Castle’, a oedd yn byw yno, yn ei farn ef, yn denant i Slebets, ac ym mhedwaredd flwyddyn Iago II cafodd Syr John Barlow hawl i gynnal marchnad a ffeiriau yn Arberth.[[cite:cb16-fenton-narberth]] Dywed Cadw i’r castell gael ei adael o’r diwedd rywbryd wedi 1677.[[cite:cb16-cadw-sam-narberth]]"),
    ("When Fenton came in 1811 the ruins were small but very picturesque. From the outline of the walls, he wrote, the castle had once been a large pile stretching far along its ridge towards the town. It stood across one of the busiest passes of the county, ‘well calculated for defence, though on that account more exposed to attack. No wonder then that it frequently felt the fury of the Welsh princes.’[[cite:cb16-fenton-narberth]] Lewis saw the castle mantled with ivy beside the church, and thought the town, seen from the heights, ‘a prominent and highly interesting object’.[[cite:cb16-lewis-narberth]]",
     "Pan ddaeth Fenton yn 1811 roedd yr adfeilion yn fach ond yn hardd iawn. O amlinell y muriau, ysgrifennodd, bu’r castell unwaith yn adeilad mawr yn ymestyn ymhell ar hyd ei grib tua’r dref. Safai ar draws un o fylchau prysuraf y sir, ‘wedi’i gynllunio’n dda i’w amddiffyn, er yn fwy agored i ymosodiad oherwydd hynny. Nid rhyfedd felly iddo deimlo cynddaredd tywysogion Cymru mor aml.’[[cite:cb16-fenton-narberth]] Gwelodd Lewis y castell dan eiddew wrth ymyl yr eglwys, a thybiai fod y dref, o’i gweld o’r bryniau, yn ‘wrthrych amlwg a diddorol iawn’.[[cite:cb16-lewis-narberth]]"),
    ("## On the Landsker", "## Ar y Landsker"),
    ("Narberth stands on the Landsker, the old line that runs across Pembrokeshire. For centuries the land north of it was largely Cymraeg-speaking, while to the south lay what was called ‘Little England beyond Wales’.[[cite:g03-mortimer-narberth]] The castle was one of a chain that girdled the south of the county: Dale, Benton, Haverfordwest, Picton, Wiston, Llawhaden, Narberth, St Clears, Llansteffan and Laugharne.[[cite:cb15-laws-wiston]] Because it stood on that frontier, Narberth felt every rising of the Cymry from 1116 to 1257.[[cite:cb16-cadw-sam-narberth]]",
     "Saif Arberth ar y Landsker, yr hen linell sy’n rhedeg ar draws Sir Benfro. Am ganrifoedd roedd y tir i’r gogledd ohoni’n Gymraeg ei iaith gan mwyaf, tra bod i’r de yr hyn a elwid yn ‘Lloegr Fach tu hwnt i Gymru’.[[cite:g03-mortimer-narberth]] Roedd y castell yn un o gadwyn a amgylchynai dde’r sir: Dale, Benton, Hwlffordd, Pictwn, Cas-wis, Llawhaden, Arberth, Sanclêr, Llansteffan a Thalacharn.[[cite:cb15-laws-wiston]] Am ei fod yn sefyll ar y ffin honno, teimlodd Arberth bob gwrthryfel gan y Cymry o 1116 hyd 1257.[[cite:cb16-cadw-sam-narberth]]"),
    ('The town that grew under the castle kept its old shape. Lewis described three narrow streets running out from the market-place on a rise above a narrow valley, and a church of St Andrew which, it was supposed, Sir Andrew Perrot first built.[[cite:f15a-lewis-narberth]] In his day Narberth held a Thursday market, in a new market-house built by the Baron de Rutzen of Slebech Hall, and eight cattle fairs a year, much visited by graziers and drovers from England.[[cite:f15a-lewis-narberth]] Hats and shoes were made in the town, and under the Act of 1832 Narberth, with Fishguard, became part of the parliamentary borough of Haverfordwest.[[cite:f15a-lewis-narberth]] Limestone from the south of the parish was burnt for lime or quarried for building, and some of it took so fine a polish that it was made into mantelpieces of great beauty.[[cite:f15a-lewis-narberth]]',
     'Cadwodd y dref a dyfodd dan y castell ei hen siâp. Disgrifiodd Lewis dair stryd gul yn rhedeg o’r farchnadfa ar godiad tir uwchben dyffryn cul, ac eglwys Sant Andreas y tybid mai Syr Andrew Perrot a’i cododd gyntaf.[[cite:f15a-lewis-narberth]] Yn ei ddydd ef cynhaliai Arberth farchnad ar ddydd Iau, mewn neuadd farchnad newydd a godwyd gan y Barwn de Rutzen o Neuadd Slebets, ac wyth ffair wartheg y flwyddyn, a ddenai lawer o borwyr a phorthmyn o Loegr.[[cite:f15a-lewis-narberth]] Gwneid hetiau ac esgidiau yn y dref, a than Ddeddf 1832 daeth Arberth, gydag Abergwaun, yn rhan o fwrdeistref seneddol Hwlffordd.[[cite:f15a-lewis-narberth]] Llosgid calchfaen o dde’r plwyf yn galch neu ei chwarelu i adeiladu, ac roedd peth ohono’n cymryd sglein mor gain nes y’i gwnaed yn silffoedd ben tân hardd iawn.[[cite:f15a-lewis-narberth]]'),
    ("-> place-llawhaden-castle.html | Llawhaden Castle", "-> place-llawhaden-castle.html | Castell Llawhaden"),
    ("-> place-wiston-castle.html | Wiston Castle", "-> place-wiston-castle.html | Castell Cas-wis"),
    ("## Narberth Castle Today", "## Castell Arberth Heddiw"),
    ("The ruins were repaired and opened to the public in 2006.[[cite:g44-vp-narberth]] In May 2025 work began, under Cadw’s guidance, to make the stone walls safe, and the site was closed for twelve weeks. The local councillor said the castle was really important to the town, and a place bound up with the Mabinogion.[[cite:g44-pcc-narberth]] Cadw counts it a monument of national importance, with a strong chance that buried walls and deposits still lie beneath the grass.[[cite:cb16-cadw-sam-narberth]]",
     "Trwsiwyd yr adfeilion a’u hagor i’r cyhoedd yn 2006.[[cite:g44-vp-narberth]] Ym Mai 2025 dechreuodd gwaith, dan arweiniad Cadw, i ddiogelu’r muriau carreg, a chaewyd y safle am ddeuddeg wythnos. Dywedodd y cynghorydd lleol fod y castell yn bwysig iawn i’r dref, ac yn lle sy’n rhan o stori’r Mabinogion.[[cite:g44-pcc-narberth]] Mae Cadw yn ei gyfrif yn heneb o bwysigrwydd cenedlaethol, gyda phob tebygrwydd bod muriau a gwaddodion yn dal ynghudd dan y glaswellt.[[cite:cb16-cadw-sam-narberth]]"),
    ("-> place-carew-castle.html | Carew Castle", "-> place-carew-castle.html | Castell Caeriw"),
    ("-> place-haverfordwest-castle.html | Haverfordwest Castle", "-> place-haverfordwest-castle.html | Castell Hwlffordd"),
])

# ======================================================================
_page("tenby-castle", [
    ("Tenby Castle crowns the rocky headland that divides the town’s North Beach from its South Beach, at the seaward point of one of the finest walled towns in Wales.[[cite:cb16-cadw-sam-tenby]] Little of it stands today: a gate tower, a barbican, a small round watch tower on the summit, and stretches of wall that show on the shore at low tide. But this hill was a fortress of the kings of Dyfed before ever the Normans came, and the castle on it was won by the sons of Gruffudd ap Rhys, struck by the Lord Rhys’s son Maelgwn and by Llywelyn ap Gruffudd, and fought over in the Civil War.[[cite:g03-dark-etmic,b3f-brut-1153]]",
     "Mae Castell Dinbych-y-pysgod yn coroni’r pentir creigiog sy’n rhannu Traeth y Gogledd a Thraeth y De, ar bwynt môr un o drefi caerog gorau Cymru.[[cite:cb16-cadw-sam-tenby]] Ychydig ohono sy’n sefyll heddiw: tŵr porth, barbican, tŵr gwylio bach crwn ar y copa, a darnau o fur sy’n dangos ar y traeth ar drai. Ond bu’r bryn hwn yn gaer i frenhinoedd Dyfed cyn i’r Normaniaid erioed ddod, ac enillwyd y castell arno gan feibion Gruffudd ap Rhys, fe’i trawyd gan Faelgwn fab yr Arglwydd Rhys a chan Lywelyn ap Gruffudd, ac ymladdwyd drosto yn y Rhyfel Cartref.[[cite:g03-dark-etmic,b3f-brut-1153]]"),
    ("|| Stands | On Castle Hill, the headland between Tenby’s North and South Beaches[[cite:cb16-cadw-sam-tenby]]",
     "|| Saif | Ar Fryn y Castell, y pentir rhwng Traeth y Gogledd a Thraeth y De[[cite:cb16-cadw-sam-tenby]]"),
    ("|| First recorded | In the 12th century[[cite:cb16-cadw-sam-tenby]]",
     "|| Cofnod cyntaf | Yn y 12fed ganrif[[cite:cb16-cadw-sam-tenby]]"),
    ("|| Before the castle | A fortress of the kings of Dyfed, praised in the 9th-century poem Etmic Dinbych[[cite:g03-dark-etmic]]",
     "|| Cyn y castell | Caer brenhinoedd Dyfed, a folir yn y gerdd Etmic Dinbych o’r 9fed ganrif[[cite:g03-dark-etmic]]"),
    ("|| Welsh name | Dinbych-y-pysgod, the little fortress of the fish[[cite:tm-tenby]]",
     "|| Enw Cymraeg | Dinbych-y-pysgod, y gaer fach a’r pysgod[[cite:tm-tenby]]"),
    ("|| Protected | A scheduled monument (PE163)[[cite:cb16-cadw-sam-tenby]]",
     "|| Gwarchodaeth | Heneb gofrestredig (PE163)[[cite:cb16-cadw-sam-tenby]]"),
    ("## The Little Fortress of the Fish", "## Y Gaer Fach a’r Pysgod"),
    ("Tenby’s Welsh name is Dinbych-y-pysgod. Thomas Morgan explained that dinbych means the little fortification, and pysgod, fish, was added to tell it from Denbigh in the north.[[cite:tm-tenby]] Lewis believed the place had been a fishing town of the Britons from very early times, and that the English name Tenby came from the first part of the Welsh name.[[cite:cb16-lewis-tenby]]",
     "Dinbych-y-pysgod yw enw Cymraeg y dref. Esboniodd Thomas Morgan mai’r gaer fach yw ystyr dinbych, ac yr ychwanegwyd pysgod i’w gwahaniaethu oddi wrth Ddinbych yn y gogledd.[[cite:tm-tenby]] Credai Lewis fod y lle’n dref bysgota i’r Brythoniaid o’r dyddiau cynharaf, ac mai o ran gyntaf yr enw Cymraeg y daeth yr enw Saesneg, Tenby.[[cite:cb16-lewis-tenby]]"),
    ("The headland was a seat of power long before the castle. A Welsh poem, probably of the ninth century, Etmic Dinbych, ‘In Praise of Tenby’, describes the fortress of the kings of Dyfed here, with a feast at the New Year. It is the only description of a ninth-century Welsh court set in a hillfort.[[cite:g03-dark-etmic]] The poem is kept in the Book of Taliesin, and a version of its last verse is in the Black Book of Carmarthen.[[cite:g03-russell-etmic]] The records of the borough of Tenby speak of a Welsh fortress here which the Normans took in the late eleventh century.[[cite:g03-archives-tenby]]",
     "Bu’r pentir yn ganolfan grym ymhell cyn y castell. Mae cerdd Gymraeg, o’r nawfed ganrif mae’n debyg, Etmic Dinbych, ‘Edmyg Dinbych’, yn disgrifio caer brenhinoedd Dyfed yma, gyda gwledd y Calan. Dyma’r unig ddisgrifiad o lys Cymreig o’r nawfed ganrif mewn bryngaer.[[cite:g03-dark-etmic]] Cedwir y gerdd yn Llyfr Taliesin, ac mae fersiwn o’i phennill olaf yn Llyfr Du Caerfyrddin.[[cite:g03-russell-etmic]] Mae cofnodion bwrdeistref Dinbych-y-pysgod yn sôn am gaer Gymreig yma a gipiwyd gan y Normaniaid ar ddiwedd yr unfed ganrif ar ddeg.[[cite:g03-archives-tenby]]"),
    ("-> text-edmyg-dinbych.html | In Praise of Tenby, the poem in the Book of Taliesin",
     "-> text-edmyg-dinbych.html | Edmyg Dinbych, y gerdd yn Llyfr Taliesin"),
    ("## Flemings and the Earls of Pembroke", "## Y Ffleminiaid ac Ieirll Penfro"),
    ("Under Henry I, Flemish settlers came to the south of Pembrokeshire. George Owen, the Elizabethan historian of the county, wrote that the king placed them under Gerald of Windsor, keeper of Pembroke Castle, and that to defend themselves they built and walled the towns of Tenby, Pembroke and Haverfordwest.[[cite:cb16-lewis-tenby]] Lewis added that the harbour was much improved and that for many years many of the people worked in the woollen trade the settlers brought.[[cite:f11b-lewis-tenby]] Through the thirteenth century castle and town were part of the lordship of Pembroke.[[cite:cb16-cadw-sam-tenby]]",
     "Dan Harri I daeth gwladychwyr Ffleminaidd i dde Sir Benfro. Ysgrifennodd George Owen, hanesydd Elisabethaidd y sir, i’r brenin eu gosod dan Gerallt o Windsor, ceidwad castell Penfro, ac iddynt, i’w hamddiffyn eu hunain, godi trefi Dinbych-y-pysgod, Penfro a Hwlffordd a rhoi muriau amdanynt.[[cite:cb16-lewis-tenby]] Ychwanegodd Lewis i’r harbwr gael ei wella’n fawr, ac i lawer o’r bobl weithio am flynyddoedd yn y fasnach wlân a ddaeth gyda’r gwladychwyr.[[cite:f11b-lewis-tenby]] Drwy’r drydedd ganrif ar ddeg roedd y castell a’r dref yn rhan o arglwyddiaeth Penfro.[[cite:cb16-cadw-sam-tenby]]"),
    ("## The Night Attack of 1153", "## Ymosodiad y Nos, 1153"),
    ("The castle’s first great moment in the chronicles is a Welsh victory. In 1151 Cadell ap Gruffudd, eldest of the sons of Gruffudd ap Rhys, was hunting, probably in the great forest that then ran along Saundersfoot Bay, when knights and longbowmen from Tenby fell on him and left him for dead.[[cite:b3f-lloyd-1153,b3f-brut-1151]] Lewis says Cadell defended himself bravely, killed several of his attackers and escaped, badly wounded.[[cite:cb16-lewis-tenby]] He lived, but never recovered his old strength, and in 1153 he went on pilgrimage to Rome.[[cite:b3f-lloyd-1153]]",
     "Buddugoliaeth Gymreig yw awr fawr gyntaf y castell yn y croniclau. Yn 1151 roedd Cadell ap Gruffudd, hynaf meibion Gruffudd ap Rhys, yn hela, yn y goedwig fawr a redai bryd hynny ar hyd Bae Saundersfoot mae’n debyg, pan ruthrodd marchogion a saethwyr bwa hir o Ddinbych-y-pysgod arno a’i adael yn hanner marw.[[cite:b3f-lloyd-1153,b3f-brut-1151]] Dywed Lewis i Gadell ei amddiffyn ei hun yn ddewr, lladd amryw o’r ymosodwyr a dianc wedi’i glwyfo’n ddrwg.[[cite:cb16-lewis-tenby]] Bu fyw, ond ni chafodd ei hen nerth yn ôl, ac yn 1153 aeth ar bererindod i Rufain.[[cite:b3f-lloyd-1153]]"),
    ("His young brothers Maredudd and Rhys took up the fight. In 1153, the Brut says, ‘the sons of Rhys attacked the castle of Tenby, and by a night plot, after breaking the gate, they got possession of the castle’, and gave it into the keeping of William fitz Gerald.[[cite:b3f-brut-1153]] Lewis says they scaled the walls and surprised the castle.[[cite:cb16-lewis-tenby]] Lloyd called it ‘a deed of daring’ that struck alarm into the men of Pembroke. Maredudd, who won a name ‘not only for valour but also for wisdom, justice, and clemency’, died two years later, aged twenty-five, leaving Rhys sole ruler of Deheubarth. He would be remembered as the Lord Rhys.[[cite:b3f-lloyd-1153]]",
     "Cododd ei frodyr ifanc Maredudd a Rhys y frwydr. Yn 1153, medd y Brut, ‘ymosododd meibion Rhys ar gastell Dinbych, a thrwy frad nos, wedi torri’r porth, y goresgynasant y castell’, a’i roi yng ngofal William fitz Gerald.[[cite:b3f-brut-1153]] Dywed Lewis iddynt ddringo’r muriau a synnu’r castell.[[cite:cb16-lewis-tenby]] Galwodd Lloyd ef yn ‘weithred feiddgar’ a drawodd fraw ar wŷr Penfro. Bu farw Maredudd, a enillodd enw ‘nid yn unig am wroldeb ond hefyd am ddoethineb, cyfiawnder a thrugaredd’, ddwy flynedd wedyn, yn bump ar hugain oed, gan adael Rhys yn unig reolwr Deheubarth. Fe’i cofir fel yr Arglwydd Rhys.[[cite:b3f-lloyd-1153]]"),
    ("-> battle-tenby-taken-by-night.html | Tenby taken by night, 1153", "-> battle-tenby-taken-by-night.html | Cipio Dinbych-y-pysgod liw nos, 1153"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys", "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("Lloyd thought the alarm of that night may have been the one Gerald of Wales remembered from his boyhood at Manorbier, five miles away: the cry in the dark, the rush to the castle, and the small boy’s wish to shelter in the church instead.[[cite:b3f-lloyd-1153]]",
     "Credai Lloyd efallai mai braw’r noson honno oedd yr un a gofiai Gerallt Gymro o’i blentyndod ym Maenorbŷr, bum milltir i ffwrdd: y waedd yn y tywyllwch, y rhuthr i’r castell, a dymuniad y bachgen bach i gysgodi yn yr eglwys yn hytrach.[[cite:b3f-lloyd-1153]]"),
    ('That boy was Gerald of Wales, and in time the church of Tenby became one of his own. Lloyd names it, with Llanwnda and Angle, among the churches Gerald is known to have held, besides the golden prebend of Mathry and the archdeaconry of Brecon, which he gained in 1175.[[cite:cb16-lloyd-gerald-tenby]]',
     'Gerallt Gymro oedd y bachgen hwnnw, a chyda’r blynyddoedd daeth eglwys Dinbych-y-pysgod yn un o’i eglwysi ef. Mae Lloyd yn ei henwi, gyda Llanwnda ac Angl, ymhlith yr eglwysi y gwyddys i Gerallt eu dal, heblaw prebend euraid Mathri ac archddiaconiaeth Aberhonddu, a gafodd yn 1175.[[cite:cb16-lloyd-gerald-tenby]]'),
    ("-> person-gerallt-gymro.html | Gerallt Gymro (Gerald of Wales)", "-> person-gerallt-gymro.html | Gerallt Gymro"),
    ("-> place-manorbier-castle.html | Manorbier Castle, Gerald’s birthplace", "-> place-manorbier-castle.html | Castell Maenorbŷr, man geni Gerallt"),
    ("## Maelgwn’s Raid", "## Cyrch Maelgwn"),
    ("Thirty-four years later another son of Deheubarth came to Tenby. Maelgwn ap Rhys, son of the Lord Rhys, was ‘a man of courage and enterprise’, Lloyd wrote, who made his name as early as 1187 by a successful raid on Tenby.[[cite:g50-lloyd2-maelgwn,dwb-maelgwn]] Lewis writes that while Isabel, heiress of Pembroke, was a child, the castles of the earldom were neglected and Tenby lacked a proper garrison, so that Maelgwn and Hywel came against it in force, destroyed the fortress and burned the town.[[cite:cb16-lewis-tenby]] Fenton believed the castle was never again as large or as strong as before Maelgwn’s attack.[[cite:cb16-fenton-tenby]]",
     "Bedair blynedd ar ddeg ar hugain wedyn daeth mab arall o Ddeheubarth i Ddinbych-y-pysgod. Roedd Maelgwn ap Rhys, mab yr Arglwydd Rhys, yn ‘ŵr dewr a mentrus’, ysgrifennodd Lloyd, a wnaeth ei enw mor gynnar â 1187 trwy gyrch llwyddiannus ar Ddinbych-y-pysgod.[[cite:g50-lloyd2-maelgwn,dwb-maelgwn]] Adrodda Lewis fod cestyll yr iarllaeth wedi’u hesgeuluso tra oedd Isabel, aeres Penfro, yn blentyn, a bod Dinbych-y-pysgod heb garsiwn digonol, fel y daeth Maelgwn a Hywel yn ei erbyn yn eu nerth, dinistrio’r gaer a llosgi’r dref.[[cite:cb16-lewis-tenby]] Credai Fenton na fu’r castell byth wedyn mor fawr nac mor gryf ag yr oedd cyn ymosodiad Maelgwn.[[cite:cb16-fenton-tenby]]"),
    ("-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys", "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys"),
    ("William Marshal, who married Isabel and became Earl of Pembroke, repaired the castle and strengthened it.[[cite:cb16-lewis-tenby,f11b-lewis-tenby]] His son Walter planned to restore the town and build a new church and an almshouse. He died in 1245 before the work was done, and his sister’s husband, Warren de Munchensy, finished it and gave the church plate and jewels.[[cite:cb16-lewis-tenby]]",
     "Trwsiodd William Marshal, a briododd Isabel a dod yn Iarll Penfro, y castell a’i gryfhau.[[cite:cb16-lewis-tenby,f11b-lewis-tenby]] Bwriadai ei fab Walter adfer y dref a chodi eglwys newydd ac elusendy. Bu farw yn 1245 cyn i’r gwaith gael ei wneud, a gorffennodd gŵr ei chwaer, Warren de Munchensy, ef, gan roi plât a gemau i’r eglwys.[[cite:cb16-lewis-tenby]]"),
    ("## Llywelyn ap Gruffudd Burns the Town", "## Llywelyn ap Gruffudd yn Llosgi’r Dref"),
    ("In January 1260 Llywelyn ap Gruffudd, prince of Wales, took the lordship of Builth into his own hands and left troops to besiege its castle. Then he rode west into Dyfed and burned the town of Tenby.[[cite:f3b-lloyd2-builth]] That blow led to the town walls. Cadw’s listing says the walls may have been begun under the Marshals, and were finished after Llywelyn sacked Tenby in 1260, the later work being done for William de Valence.[[cite:g03-cadw-tenby-walls]] William de Valence gave the town its first charter in 1290.[[cite:g03-archives-tenby]]",
     "Yn Ionawr 1260 cymerodd Llywelyn ap Gruffudd, tywysog Cymru, arglwyddiaeth Buellt i’w ddwylo ei hun a gadael milwyr i warchae ar ei chastell. Yna marchogodd i’r gorllewin i Ddyfed a llosgi tref Dinbych-y-pysgod.[[cite:f3b-lloyd2-builth]] Arweiniodd yr ergyd honno at furiau’r dref. Dywed rhestriad Cadw y gallai’r muriau fod wedi’u dechrau dan deulu Marshal, a’u gorffen wedi i Lywelyn anrheithio’r dref yn 1260, gyda’r gwaith diweddarach yn cael ei wneud i William de Valence.[[cite:g03-cadw-tenby-walls]] Rhoddodd William de Valence ei siarter gyntaf i’r dref yn 1290.[[cite:g03-archives-tenby]]"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales", "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru"),
    ("## The Castle on the Hill", "## Y Castell ar y Bryn"),
    ("Castle and walls made one system of defence. Cadw describes the castle as covering a large, steep-sided promontory, joined at its narrow neck to the medieval town walls.[[cite:cb16-cadw-sam-tenby]] What remains is a gate tower and a D-shaped barbican at the south-west entrance, a round watch tower about 5.8 metres across on the summit, with a square stair turret, and parts of defensive walls and domestic buildings. Short lengths of embattled curtain wall can be seen on the shore at low tide.[[cite:cb16-cadw-sam-tenby]]",
     "Roedd y castell a’r muriau’n un gyfundrefn amddiffyn. Mae Cadw yn disgrifio’r castell yn cwmpasu pentir mawr serth, wedi’i gysylltu wrth ei wddf cul â muriau canoloesol y dref.[[cite:cb16-cadw-sam-tenby]] Yr hyn sydd ar ôl yw tŵr porth a barbican siâp D wrth y fynedfa dde-orllewinol, tŵr gwylio crwn tua 5.8 metr ar draws ar y copa, gyda thyred grisiau sgwâr, a rhannau o furiau amddiffyn ac adeiladau domestig. Gellir gweld darnau byr o lenfur castellog ar y traeth ar drai.[[cite:cb16-cadw-sam-tenby]]"),
    ("Fenton walked the walls in about 1810. The southern range ran straight to the great gate at the south-east corner, then followed the edge of the cliff until it met the curtain that joined it to the castle, a curtain that seemed once to have closed off the whole of the almost island-like point.[[cite:cb16-fenton-tenby]] Of the castle itself, he wrote, little of the embattled part was left beyond one bastion and a square tower at the eastern end. The ruins to the south looked like houses, perhaps later barracks, but foundations could be traced everywhere, ‘and this fortress, from its situation, must have been very strong’.[[cite:cb16-fenton-tenby]]",
     "Cerddodd Fenton y muriau tua 1810. Rhedai’r rhes ddeheuol yn syth at y porth mawr yn y gornel dde-ddwyreiniol, yna dilynai ymyl y clogwyn nes cyrraedd y llenfur a’i cysylltai â’r castell, llenfur yr ymddangosai iddo unwaith gau’r trwyn cyfan, a oedd bron yn ynys.[[cite:cb16-fenton-tenby]] O’r castell ei hun, ysgrifennodd, ychydig o’r rhan gastellog oedd ar ôl heblaw un bastiwn a thŵr sgwâr yn y pen dwyreiniol. Edrychai’r adfeilion i’r de fel tai, barics diweddarach efallai, ond gellid olrhain sylfeini ym mhobman, ‘a rhaid bod y gaer hon, o’i safle, yn gryf iawn’.[[cite:cb16-fenton-tenby]]"),
    ("One medieval building on the south side of Castle Hill, perhaps a hall, still stands inside the later Tenby Museum, which grew out of a National School built into it in 1832.[[cite:mu1-cadw-tenby]]",
     "Mae un adeilad canoloesol ar ochr ddeheuol Bryn y Castell, neuadd efallai, yn dal i sefyll o fewn Amgueddfa Dinbych-y-pysgod ddiweddarach, a dyfodd o Ysgol Genedlaethol a godwyd o’i fewn yn 1832.[[cite:mu1-cadw-tenby]]"),
    ("## Glyndŵr and the French", "## Glyndŵr a’r Ffrancwyr"),
    ("In August 1405 the French army that had landed at Milford Haven to join Owain Glyndŵr turned from Haverfordwest to Tenby.[[cite:g03-ogs-1405]] The Franco-Welsh host laid siege to the walled town but could not take the castle. When an English squadron was seen offshore, the French burned many of their own ships, left their siege engines behind and marched away to Carmarthen by St Clears.[[cite:b3h-ogs-woodbury]] Monstrelet wrote that they met Glyndŵr with ten thousand men at Tenby.[[cite:g20-ogs-pembs]] From there the allies went on through Glamorgan to Woodbury Hill, within sight of Worcester, where they faced the king’s army for eight days.[[cite:b3h-ogs-woodbury]]",
     "Yn Awst 1405 trodd y fyddin Ffrengig a laniodd yn Aberdaugleddau i ymuno ag Owain Glyndŵr o Hwlffordd i Ddinbych-y-pysgod.[[cite:g03-ogs-1405]] Gosododd y llu Ffrengig-Gymreig warchae ar y dref gaerog ond ni allent gipio’r castell. Pan welwyd llynges Seisnig oddi ar y lan, llosgodd y Ffrancwyr lawer o’u llongau eu hunain, gadael eu peiriannau gwarchae a gorymdeithio i Gaerfyrddin trwy Sanclêr.[[cite:b3h-ogs-woodbury]] Ysgrifennodd Monstrelet iddynt gyfarfod â Glyndŵr a deng mil o wŷr yn Ninbych-y-pysgod.[[cite:g20-ogs-pembs]] Oddi yno aeth y cynghreiriaid ymlaen trwy Forgannwg i Woodbury Hill, yng ngolwg Caerwrangon, lle wynebasant fyddin y brenin am wyth niwrnod.[[cite:b3h-ogs-woodbury]]"),
    ("-> person-owain-glyndwr.html | Owain Glyndŵr", "-> person-owain-glyndwr.html | Owain Glyndŵr"),
    ("## The Tudors’ Town", "## Tref y Tuduriaid"),
    ("The Tudors made Tenby their own. Edmund Tudor, Earl of Richmond, came to Wales early in 1456 and made Pembroke and Tenby his headquarters, and after his death his brother Jasper took his place.[[cite:mf-evans-edmund]] In 1457 Jasper had the town walls rebuilt, raised and widened for a wall-walk; Lewis gives the year as 1458 and adds that the moat was made much deeper and broader.[[cite:g03-cadw-tenby-walls,cb16-lewis-tenby]] After the defeat at Mortimer’s Cross in 1461, Jasper wrote from Tenby to his men at Denbigh, vowing to avenge the death of his father, Owain Tudur.[[cite:b3h-evans-tenby]]",
     "Gwnaeth y Tuduriaid Ddinbych-y-pysgod yn eiddo iddynt. Daeth Edmwnd Tudur, Iarll Richmond, i Gymru ddechrau 1456 a gwneud Penfro a Dinbych-y-pysgod yn bencadlys iddo, ac wedi ei farw cymerodd ei frawd Siasbar ei le.[[cite:mf-evans-edmund]] Yn 1457 parodd Siasbar ailgodi muriau’r dref, eu codi’n uwch a’u lledu i gario rhodfa; mae Lewis yn rhoi’r flwyddyn 1458 ac yn ychwanegu i’r ffos gael ei gwneud yn llawer dyfnach a lletach.[[cite:g03-cadw-tenby-walls,cb16-lewis-tenby]] Wedi’r gorchfygiad ym Mortimer’s Cross yn 1461, ysgrifennodd Siasbar o Ddinbych-y-pysgod at ei wŷr yn Ninbych, gan addunedu dial marwolaeth ei dad, Owain Tudur.[[cite:b3h-evans-tenby]]"),
    ("-> person-jasper-tudor.html | Jasper Tudor (Siasbar Tudur)", "-> person-jasper-tudor.html | Siasbar Tudur"),
    ("Ten years later Tenby saved a future king. In May 1471, with Edward IV’s men around Pembroke Castle, Dafydd ap Thomas fell on the besiegers from behind, lifted the siege and brought Jasper and the fourteen-year-old Harri Tudur to Tenby. They hid in the town for some days until a ship could carry them away.[[cite:gl-tudortimes,pb-evans-1471]] Lewis wrote that they sheltered in the castle and were looked after by the mayor, and that Griffith White, of the town’s great merchant family, was mayor when Harri sailed.[[cite:cb16-lewis-tenby,f11b-lewis-tenby]] Blown off course, the ship came to Brittany, where Duke Francis II kept them safe.[[cite:gl-tudortimes,pb-evans-1471]] Fourteen years later Harri came back through Milford Haven to win the crown at Bosworth.[[cite:t3b-pcnp-millbay]]",
     "Ddeng mlynedd wedyn achubodd Dinbych-y-pysgod ddarpar frenin. Ym Mai 1471, a gwŷr Edward IV o amgylch castell Penfro, ymosododd Dafydd ap Thomas ar y gwarchaewyr o’r tu ôl, codi’r gwarchae a dod â Siasbar a Harri Tudur, pedair ar ddeg oed, i Ddinbych-y-pysgod. Buont yn cuddio yn y dref am rai dyddiau nes y gallai llong eu cludo ymaith.[[cite:gl-tudortimes,pb-evans-1471]] Ysgrifennodd Lewis iddynt gysgodi yn y castell a chael gofal gan y maer, ac mai Griffith White, o deulu mawr masnachwyr y dref, oedd y maer pan hwyliodd Harri.[[cite:cb16-lewis-tenby,f11b-lewis-tenby]] Wedi’i chwythu oddi ar ei llwybr, daeth y llong i Lydaw, lle cadwodd y Dug Ffransis II hwy’n ddiogel.[[cite:gl-tudortimes,pb-evans-1471]] Bedair blynedd ar ddeg wedyn daeth Harri yn ôl trwy Aberdaugleddau i ennill y goron ym Mosworth.[[cite:t3b-pcnp-millbay]]"),
    ('Edward Laws, the historian of south Pembrokeshire, adds more. He wrote that Jasper had the walls of Tenby made six feet broad, with a moat thirty feet wide, under a grant dated 1 December 1457.[[cite:pb-laws-jasper]] In his telling it was the mayor, Thomas White, who put Jasper and Harri on a ship of his own and landed them in Brittany.[[cite:pb-laws-jasper]] The Whites were the town’s great merchant family. Lewis wrote that Griffith White was later given a lease of the crown lands near Tenby, and the tombs of the merchants John and Thomas White are among the many monuments in St Mary’s Church.[[cite:f11b-lewis-tenby]]',
     'Mae Edward Laws, hanesydd de Sir Benfro, yn ychwanegu rhagor. Ysgrifennodd i Siasbar wneud muriau Dinbych-y-pysgod yn chwe throedfedd o led, gyda ffos ddeg troedfedd ar hugain o led, dan freinlen ddyddiedig 1 Rhagfyr 1457.[[cite:pb-laws-jasper]] Yn ei hanes ef, y maer, Thomas White, a roddodd Siasbar a Harri ar long o’i eiddo ei hun a’u glanio yn Llydaw.[[cite:pb-laws-jasper]] Y Whitiaid oedd teulu masnach mawr y dref. Ysgrifennodd Lewis i Griffith White gael prydles ar diroedd y Goron ger Dinbych-y-pysgod yn ddiweddarach, ac mae beddau’r masnachwyr John a Thomas White ymhlith y cofebau niferus yn Eglwys y Santes Fair.[[cite:f11b-lewis-tenby]]'),
    ("-> event-escape-from-tenby.html | Harri Tudur’s escape from Tenby, 1471", "-> event-escape-from-tenby.html | Dihangfa Harri Tudur o Ddinbych-y-pysgod, 1471"),
    ("-> person-harri-tudur.html | Harri Tudur", "-> person-harri-tudur.html | Harri Tudur"),
    ("## The Armada and the Civil War", "## Yr Armada a’r Rhyfel Cartref"),
    ("In the reign of Elizabeth I, the Bishop of St Davids and the leading men of the county asked for Tenby’s castle and walls to be inspected against the coming of the Spanish Armada. The walls were restored, and the queen’s initials with the date 1588 can still be seen on them.[[cite:cb16-lewis-tenby,f11b-lewis-tenby]]",
     "Yn nheyrnasiad Elisabeth I gofynnodd Esgob Tyddewi a gwŷr blaenllaw’r sir am archwilio castell a muriau Dinbych-y-pysgod rhag dyfodiad Armada Sbaen. Adferwyd y muriau, ac mae llythrennau’r frenhines a’r dyddiad 1588 i’w gweld arnynt o hyd.[[cite:cb16-lewis-tenby,f11b-lewis-tenby]]"),
    ("In 1643 the Earl of Carbery occupied Tenby for the King.[[cite:b3i-laws]] Early in 1644, after Rowland Laugharne had taken Haverfordwest, Parliament’s ships under the Vice-Admiral in the Swallow opened fire from the sea, and Laugharne’s guns joined them from the rising ground above the town. From Thursday to Saturday they bombarded it. The walls stood, but the great gate was battered in and the town was stormed. The Royalists fought on in the streets, and their governor, Commissary Gwyn, a man who showed ‘the metal and experience of a soldier’, was wounded.[[cite:cb16-phil-tenby-1644]] Lewis counted the governor, the High Sheriff and three hundred men among the prisoners.[[cite:cb16-lewis-tenby]]",
     "Yn 1643 meddiannodd Iarll Carbery Ddinbych-y-pysgod dros y brenin.[[cite:b3i-laws]] Yn gynnar yn 1644, wedi i Rowland Laugharne gipio Hwlffordd, agorodd llongau’r Senedd dan yr Is-lyngesydd yn y Swallow dân o’r môr, ac ymunodd gynnau Laugharne â hwy o’r tir uchel uwchben y dref. O ddydd Iau hyd ddydd Sadwrn buont yn ei pheledu. Safodd y muriau, ond curwyd y porth mawr i mewn a rhuthrwyd y dref. Ymladdodd y Brenhinwyr ymlaen yn y strydoedd, a chlwyfwyd eu llywodraethwr, y Comisari Gwyn, gŵr a ddangosodd ‘the metal and experience of a soldier’.[[cite:cb16-phil-tenby-1644]] Cyfrifodd Lewis y llywodraethwr, yr Uchel Siryf a thri chant o wŷr ymhlith y carcharorion.[[cite:cb16-lewis-tenby]]"),
    ("Four years later Tenby held out again, this time against Parliament itself. In April 1646 Colonel Rice Powell became its governor, and in 1648 he joined John Poyer in declaring for the King.[[cite:cw-dwb-powell]] After the defeat at St Fagans, Powell held Tenby with between five and six hundred men. Colonel Horton came before it by 14 May and was beaten back from the walls, and Cromwell joined him there the next day before going on to Pembroke.[[cite:cb16-phil-tenby-1648,g27-bcw-1648]] Powell held out until 31 May, when he gave up the castle with its arms and ammunition, and nearly forty officers yielded at mercy.[[cite:cb16-phil-tenby-1648,cw-dwb-powell]] Laws wrote that the Civil Wars left Pembroke and Tenby ruined.[[cite:b3i-laws]]",
     "Bedair blynedd wedyn daliodd Dinbych-y-pysgod allan eto, y tro hwn yn erbyn y Senedd ei hun. Yn Ebrill 1646 daeth y Cyrnol Rhys Powell yn llywodraethwr arni, ac yn 1648 ymunodd â John Poyer i ddatgan dros y brenin.[[cite:cw-dwb-powell]] Wedi’r gorchfygiad yn Sain Ffagan daliai Powell Ddinbych-y-pysgod gyda rhwng pump a chwe chant o wŷr. Daeth y Cyrnol Horton o’i blaen erbyn 14 Mai a’i yrru’n ôl o’r muriau, ac ymunodd Cromwell ag ef yno drannoeth cyn mynd ymlaen i Benfro.[[cite:cb16-phil-tenby-1648,g27-bcw-1648]] Daliodd Powell allan hyd 31 Mai, pan ildiodd y castell gyda’i arfau a’i arfogaeth, ac ildiodd bron i ddeugain o swyddogion ar drugaredd.[[cite:cb16-phil-tenby-1648,cw-dwb-powell]] Ysgrifennodd Laws i’r Rhyfeloedd Cartref adael Penfro a Dinbych-y-pysgod yn adfeilion.[[cite:b3i-laws]]"),
    ('Lewis gave a different count for 1648: a garrison of three hundred men with twenty-five guns, which held out for five days against Colonels Read and Constable.[[cite:cb16-lewis-tenby]] Laws judged that famine alone opened the gates of Pembroke that summer, for Cromwell’s shot glanced off the old limestone walls like hailstones.[[cite:pb-laws-after]] Many iron cannon balls, and stone shot made when ammunition ran short, have since been found at Pembroke, Tenby, Carew and Lamphey, and some are kept in the Tenby museum on Castle Hill.[[cite:pb-laws-after]] After the surrender a committee was named to pull down castles.[[cite:pb-laws-after]]',
     'Rhoddodd Lewis gyfrif gwahanol am 1648: garsiwn o dri chant o wŷr gyda phump ar hugain o ynnau, a ddaliodd allan am bum diwrnod yn erbyn y Cyrnoliaid Read a Constable.[[cite:cb16-lewis-tenby]] Barnai Laws mai newyn yn unig a agorodd byrth Penfro’r haf hwnnw, gan i ergydion Cromwell neidio oddi ar yr hen furiau calchfaen fel cenllysg.[[cite:pb-laws-after]] Ers hynny cafwyd llawer o beli canon haearn, a pheli carreg a wnaed pan aeth y bwledi’n brin, ym Mhenfro, Dinbych-y-pysgod, Caeriw a Llandyfái, ac mae rhai yn amgueddfa Dinbych-y-pysgod ar Fryn y Castell.[[cite:pb-laws-after]] Wedi’r ildio enwyd pwyllgor i dynnu cestyll i lawr.[[cite:pb-laws-after]]'),
    ("-> person-rowland-laugharne.html | Rowland Laugharne", "-> person-rowland-laugharne.html | Rowland Laugharne"),
    ("-> person-john-poyer.html | John Poyer", "-> person-john-poyer.html | John Poyer"),
    ("-> battle-st-fagans.html | The battle of St Fagans, 1648", "-> battle-st-fagans.html | Brwydr Sain Ffagan, 1648"),
    ("## Castle Hill Today", "## Bryn y Castell Heddiw"),
    ("Castle Hill became a place for walking and for looking out to sea. Lewis described the harbour below, sheltered by the castle hill and an old curving pier, with a daily fish market.[[cite:f11b-lewis-tenby]] In 1878 Tenby Museum, now the oldest independent museum in Wales, opened beside the castle gates in the old school on Castle Hill, looking over Castle Sands to St Catherine’s Island.[[cite:mu1-cadw-tenby,mu1-bx-tenby]] Its Story of Tenby gallery holds a Tudor breech-loading gun about nine feet long, like those found on the Mary Rose, and the town’s own borough records go back to the fifteenth century.[[cite:mu1-bx-tenby,mu1-md-tenby]] The castle where the princes of Deheubarth broke the gate by night is now a quiet green hilltop, kept as a monument of national importance.[[cite:cb16-cadw-sam-tenby]]",
     "Daeth Bryn y Castell yn lle i gerdded ac i edrych allan i’r môr. Disgrifiodd Lewis yr harbwr islaw, dan gysgod bryn y castell a hen bier crwm, gyda marchnad bysgod bob dydd.[[cite:f11b-lewis-tenby]] Yn 1878 agorodd Amgueddfa Dinbych-y-pysgod, bellach yr amgueddfa annibynnol hynaf yng Nghymru, wrth byrth y castell yn yr hen ysgol ar Fryn y Castell, yn edrych dros Draeth y Castell i Ynys Catrin.[[cite:mu1-cadw-tenby,mu1-bx-tenby]] Yn oriel Stori Dinbych-y-pysgod mae gwn Tuduraidd a lwythid o’r cefn, tua naw troedfedd o hyd, fel y rhai a gafwyd ar y Mary Rose, ac mae cofnodion bwrdeistref y dref ei hun yn mynd yn ôl i’r bymthegfed ganrif.[[cite:mu1-bx-tenby,mu1-md-tenby]] Mae’r castell lle torrodd tywysogion Deheubarth y porth liw nos bellach yn gopa gwyrdd tawel, a gedwir yn heneb o bwysigrwydd cenedlaethol.[[cite:cb16-cadw-sam-tenby]]"),
    ('Below the hill the town grew into a place of sea air and sand. Lewis wrote of two miles of sands, of the shells along the shore, and of poultry and fish sent by steamer to Bristol.[[cite:f11b-lewis-tenby]] Above the streets rose St Mary’s Church, its tower and spire 152 feet high, richer in monuments, he thought, than any church in south Wales but the two cathedrals.[[cite:f11b-lewis-tenby]]',
     'Islaw’r bryn tyfodd y dref yn lle awyr y môr a thywod. Ysgrifennodd Lewis am ddwy filltir o draethau, am gregyn y glannau, ac am ddofednod a physgod a anfonid ar agerlong i Fryste.[[cite:f11b-lewis-tenby]] Uwchben y strydoedd codai Eglwys y Santes Fair, gyda thŵr a meindwr 152 troedfedd o uchder, yn gyfoethocach mewn cofebau, yn ei farn ef, nag unrhyw eglwys yn ne Cymru ond y ddwy eglwys gadeiriol.[[cite:f11b-lewis-tenby]]'),
    ("-> place-tenby-museum.html | Tenby Museum and Art Gallery", "-> place-tenby-museum.html | Amgueddfa ac Oriel Gelf Dinbych-y-pysgod"),
    ("-> town-tenby.html | Tenby", "-> town-tenby.html | Dinbych-y-pysgod"),
    ("-> place-carew-castle.html | Carew Castle", "-> place-carew-castle.html | Castell Caeriw"),
    ("-> place-narberth-castle.html | Narberth Castle", "-> place-narberth-castle.html | Castell Arberth"),
])

# ======================================================================
_page("old-beaupre-castle", [
    ("Old Beaupre stands in a meadow by the river Thaw, about a mile south of Cowbridge in the Vale of Glamorgan.[[cite:cb16-morris-beaupre,cb16-lewis-sthilary]] It is called a castle, but Cadw calls it more manor house than castle: a medieval house of about 1300, rebuilt in the sixteenth century by the Bassett family, whose gatehouse and porch are among the finest Tudor carving in Wales.[[cite:cb16-cadw-visit-beaupre,cb16-cadw-sam-beaupre]] Its story runs from a Welsh king said to have held court here, through the rising of Llywelyn Bren, to a Civil War governor of Cardiff.",
     "Saif Hen Gastell y Bewpyr mewn dôl ger afon Ddawen, tua milltir i’r de o’r Bont-faen ym Mro Morgannwg.[[cite:cb16-morris-beaupre,cb16-lewis-sthilary]] Fe’i gelwir yn gastell, ond mae Cadw yn ei alw’n fwy o faenordy na chastell: tŷ canoloesol o tua 1300, a ailgodwyd yn yr unfed ganrif ar bymtheg gan deulu Bassett, ac mae ei borthdy a’i borth ymhlith y gwaith cerfio Tuduraidd gorau yng Nghymru.[[cite:cb16-cadw-visit-beaupre,cb16-cadw-sam-beaupre]] Mae ei stori’n rhedeg o frenin Cymreig y dywedir iddo gynnal llys yma, trwy wrthryfel Llywelyn Bren, hyd at lywodraethwr Caerdydd yn y Rhyfel Cartref."),
    ("|| Stands | In a meadow by the river Thaw, about a mile south of Cowbridge[[cite:cb16-morris-beaupre,cb16-lewis-sthilary]]",
     "|| Saif | Mewn dôl ger afon Ddawen, tua milltir i’r de o’r Bont-faen[[cite:cb16-morris-beaupre,cb16-lewis-sthilary]]"),
    ("|| Built | About 1300, rebuilt in the 16th century[[cite:cb16-cadw-sam-beaupre]]",
     "|| Codwyd | Tua 1300, a’i ailgodi yn yr 16eg ganrif[[cite:cb16-cadw-sam-beaupre]]"),
    ("|| Tudor builders | Sir Rice Mansel, William Bassett and Richard Bassett[[cite:cb16-cadw-sam-beaupre]]",
     "|| Adeiladwyr Tuduraidd | Syr Rhys Mansel, William Bassett a Richard Bassett[[cite:cb16-cadw-sam-beaupre]]"),
    ("|| The porch | 1600, built by Richard Bassett at the age of 65[[cite:cb16-cadw-sam-beaupre]]",
     "|| Y porth | 1600, a godwyd gan Richard Bassett yn 65 oed[[cite:cb16-cadw-sam-beaupre]]"),
    ("|| Welsh names | Hen Gastell y Bewpyr; the old name of the land is Maes Essyllt[[cite:cb16-morris-beaupre]]",
     "|| Enwau Cymraeg | Hen Gastell y Bewpyr; hen enw’r tir yw Maes Essyllt[[cite:cb16-morris-beaupre]]"),
    ("|| Care | Cadw; a scheduled monument (GM001)[[cite:cb16-cadw-visit-beaupre,cb16-cadw-sam-beaupre]]",
     "|| Gofal | Cadw; heneb gofrestredig (GM001)[[cite:cb16-cadw-visit-beaupre,cb16-cadw-sam-beaupre]]"),
    ("## A Fair Meadow", "## Dôl Deg"),
    ("The name Beaupre comes from the French beau pré, a fair meadow, and A. Morris thought it was given for the lovely view over the Vale.[[cite:cb16-morris-beaupre]] Samuel Lewis wrote it Bewper, ‘originally Beau Prè’, and in Cymraeg the house is Y Bewpyr.[[cite:cb16-lewis-sthilary]] It lies in the parish of St Hilary, on the east bank of the Thaw, which rises near Llanharry, winds through Cowbridge, passes the ruins and runs across Flemingston Moor to the sea at Aberthaw.[[cite:cb16-morris-thaw,cb16-lewis-sthilary]]",
     "Daw’r enw Beaupre o’r Ffrangeg beau pré, dôl deg, a chredai A. Morris iddo gael ei roi oherwydd yr olygfa hyfryd dros y Fro.[[cite:cb16-morris-beaupre]] Ysgrifennodd Samuel Lewis ef yn Bewper, ‘Beau Prè yn wreiddiol’, ac yn Gymraeg y Bewpyr yw’r tŷ.[[cite:cb16-lewis-sthilary]] Saif ym mhlwyf Sain Hilari, ar lan ddwyreiniol afon Ddawen, sy’n tarddu ger Llanhari, yn dolennu trwy’r Bont-faen, yn mynd heibio i’r adfeilion ac yn rhedeg ar draws Rhos Trefflemin i’r môr yn Aberddawan.[[cite:cb16-morris-thaw,cb16-lewis-sthilary]]"),
    ("## The House of Seisyll", "## Tŷ Seisyll"),
    ("The older Welsh name of the land, Morris wrote, is Maes Essyllt. Glamorgan held that this was one of the homes of the family of Seisyll, and that Llywelyn ap Seisyll, who married Angharad, a great-granddaughter of Hywel Dda, and became king of Gwynedd and Deheubarth, often held his court here.[[cite:cb16-morris-beaupre]] Lewis likewise wrote that the house stood on the site of a palace of the royal house of Seisyll, from whom the Cecils, Marquesses of Salisbury and Exeter, were held to descend.[[cite:cb16-lewis-sthilary]]",
     "Hen enw Cymraeg y tir, ysgrifennodd Morris, yw Maes Essyllt. Daliai Morgannwg mai dyma un o gartrefi teulu Seisyll, ac y cynhaliai Llywelyn ap Seisyll, a briododd Angharad, gor-wyres i Hywel Dda, ac a ddaeth yn frenin Gwynedd a Deheubarth, ei lys yma’n aml.[[cite:cb16-morris-beaupre]] Ysgrifennodd Lewis yn yr un modd fod y tŷ ar safle llys tŷ brenhinol Seisyll, y daliwyd bod y Cecil, Ardalyddion Salisbury ac Exeter, yn disgyn ohono.[[cite:cb16-lewis-sthilary]]"),
    ("-> person-llywelyn-ap-seisyll.html | Llywelyn ap Seisyll, king of Gwynedd and Deheubarth",
     "-> person-llywelyn-ap-seisyll.html | Llywelyn ap Seisyll, brenin Gwynedd a Deheubarth"),
    ("By Morris’s account the lordship of Maes Essyllt stayed in this princely line until the reign of Henry II, when it was bought by Sir Philip Bassett of St Hilary.[[cite:cb16-morris-beaupre]] A writer in Archaeologia Cambrensis in 1878 found the family holding land at St Hilary in the records: in 1262 Elias Basset held half a knight’s fee there, worth ten pounds, and Thomas Basset held it in 1320.[[cite:cb16-ac-manorial]]",
     "Yn ôl hanes Morris arhosodd arglwyddiaeth Maes Essyllt yn y llinach dywysogaidd hon hyd deyrnasiad Harri II, pan brynwyd hi gan Syr Philip Bassett o Sain Hilari.[[cite:cb16-morris-beaupre]] Cafodd awdur yn Archaeologia Cambrensis yn 1878 y teulu’n dal tir yn Sain Hilari yn y cofnodion: yn 1262 daliai Elias Basset hanner ffi marchog yno, gwerth deg punt, a daliai Thomas Basset ef yn 1320.[[cite:cb16-ac-manorial]]"),
    ("## The Bassetts", "## Teulu Bassett"),
    ("Before they lived at Beaupre, Lewis wrote, the Bassetts had their home at St Hilary.[[cite:cb16-lewis-sthilary]] They claimed descent from Thurstan Basset, probably with truth, the writer in Archaeologia Cambrensis thought, and they married the heiress of the de Cardiff family, gaining lands in Glamorgan and Gloucestershire. Their seat in Glamorgan, he wrote, ‘must have been among the grandest in that county’, and their branches spread to Llantrithyd, Bonvilston, Miskin, Llanfeithin and beyond.[[cite:cb16-ac-manorial]] In St Hilary church lies the effigy of Thomas Basset, who died on 14 December 1423: a figure about seven feet long, in plate armour, with the Basset arms on his coat.[[cite:cb16-ac-manorial]]",
     "Cyn byw yn y Bewpyr, ysgrifennodd Lewis, roedd cartref teulu Bassett yn Sain Hilari.[[cite:cb16-lewis-sthilary]] Hawlient eu bod yn disgyn o Thurstan Basset, yn gywir mae’n debyg, yn ôl yr awdur yn Archaeologia Cambrensis, a phriodasant aeres teulu de Cardiff, gan ennill tiroedd ym Morgannwg a Swydd Gaerloyw. Mae’n rhaid, ysgrifennodd, fod eu plasty ym Morgannwg ‘ymhlith y mwyaf crand yn y sir’, ac ymledodd eu canghennau i Lantriddid, Tresimwn, Meisgyn, Llanfeithin a thu hwnt.[[cite:cb16-ac-manorial]] Yn eglwys Sain Hilari gorwedd delw Thomas Basset, a fu farw ar 14 Rhagfyr 1423: ffigur tua saith troedfedd o hyd, mewn arfwisg blât, gydag arfau Basset ar ei fantell.[[cite:cb16-ac-manorial]]"),
    ("## The Medieval Manor", "## Y Faenor Ganoloesol"),
    ("The oldest parts of Old Beaupre date from about 1300. Cadw describes a group of buildings set loosely around a southern, or inner, court. The south range and a tall gabled block to its north-east are the oldest work, and they once formed the north side of a court that is now a private garden.[[cite:cb16-cadw-sam-beaupre]] The first gatehouse can still be made out to the left of the porch, where a blocked arch has a Tudor window set into it.[[cite:cb16-cadw-sam-beaupre]]",
     "Mae rhannau hynaf Hen Gastell y Bewpyr yn dyddio o tua 1300. Mae Cadw yn disgrifio grŵp o adeiladau wedi’u gosod yn llac o amgylch cwrt deheuol, neu fewnol. Y rhes ddeheuol a bloc talcennog uchel i’w gogledd-ddwyrain yw’r gwaith hynaf, a buont unwaith yn ochr ogleddol cwrt sydd bellach yn ardd breifat.[[cite:cb16-cadw-sam-beaupre]] Gellir gweld y porthdy cyntaf o hyd i’r chwith o’r porth, lle mae ffenestr Duduraidd wedi’i gosod mewn bwa wedi’i gau.[[cite:cb16-cadw-sam-beaupre]]"),
    ("The porch leads straight into the fourteenth-century hall, now open to the sky. It was much altered in the sixteenth century, when bigger windows were put in, but it keeps its magnificent heraldic fireplace of the fourteenth century, which may have been moved from the west wall in the Tudor rebuilding. A fine six-light window of the sixteenth century looks from the hall on to the Inner Court.[[cite:cb16-cadw-sam-beaupre]]",
     "Mae’r porth yn arwain yn syth i’r neuadd o’r bedwaredd ganrif ar ddeg, sydd bellach yn agored i’r awyr. Fe’i newidiwyd yn fawr yn yr unfed ganrif ar bymtheg, pan osodwyd ffenestri mwy, ond mae’n cadw ei lle tân herodrol godidog o’r bedwaredd ganrif ar ddeg, a symudwyd efallai o’r mur gorllewinol wrth ailadeiladu yn oes y Tuduriaid. Mae ffenestr chwe chwarel hardd o’r unfed ganrif ar bymtheg yn edrych o’r neuadd dros y Cwrt Mewnol.[[cite:cb16-cadw-sam-beaupre]]"),
    ("## Llywelyn Bren and the Rising of 1316", "## Llywelyn Bren a Gwrthryfel 1316"),
    ("Morris wrote that the house was partly destroyed in 1316 by Llywelyn Bren of Senghenydd, and rebuilt afterwards.[[cite:cb16-morris-beaupre]] Llywelyn Bren was a great-grandson of Ifor Bach, a man of culture and learning and ‘a great man and powerful in his own country’. Early in 1316, fearing treachery, he raised the men of the Glamorgan hills; the rising swept through the Vale and struck at Caerphilly and other strongholds.[[cite:g19-dwb-bren]] When the fight was lost he gave himself up at Ystradfellte and asked that only he be punished, and not his followers.[[cite:g31-ogs-bren]] His surrender won the admiration even of a chronicler who was not Welsh.[[cite:g19-dwb-bren]]",
     "Ysgrifennodd Morris i’r tŷ gael ei ddinistrio’n rhannol yn 1316 gan Lywelyn Bren o Senghennydd, a’i ailgodi wedyn.[[cite:cb16-morris-beaupre]] Roedd Llywelyn Bren yn or-ŵyr i Ifor Bach, yn ŵr diwylliedig a dysgedig ac yn ‘ŵr mawr a grymus yn ei wlad ei hun’. Yn gynnar yn 1316, gan ofni brad, cododd wŷr bryniau Morgannwg; ysgubodd y gwrthryfel drwy’r Fro a tharo Caerffili a chadarnleoedd eraill.[[cite:g19-dwb-bren]] Pan gollwyd y frwydr ildiodd ym Mhontneddfechan, Ystradfellte, a gofyn mai ef yn unig a gosbid, ac nid ei ddilynwyr.[[cite:g31-ogs-bren]] Enillodd ei ildio edmygedd hyd yn oed croniclwr nad oedd yn Gymro.[[cite:g19-dwb-bren]]"),
    ("-> person-llywelyn-bren.html | Llywelyn Bren", "-> person-llywelyn-bren.html | Llywelyn Bren"),
    ("-> event-llywelyn-bren-rises.html | The rising of Llywelyn Bren, 1316", "-> event-llywelyn-bren-rises.html | Gwrthryfel Llywelyn Bren, 1316"),
    ("## The Tudor Rebuilding", "## Yr Ailadeiladu Tuduraidd"),
    ("Old Beaupre’s great age came in the sixteenth century. Cadw describes a long programme of rebuilding, begun by Sir Rice Mansel, carried on by William Bassett and finished by his son Richard.[[cite:cb16-cadw-sam-beaupre]] The links were family ones. William Bassett of Beaupre married Catherine, daughter of Sir Rice Mansel, and was Sheriff of Glamorgan in 1558; Sir Rice, son of Jenkin Mansel of Oxwich, had bought Margam Abbey from the Crown.[[cite:cb16-ac-churchgoods]]",
     "Daeth oes fawr y Bewpyr yn yr unfed ganrif ar bymtheg. Mae Cadw yn disgrifio rhaglen hir o ailadeiladu, a ddechreuwyd gan Syr Rhys Mansel, a barhawyd gan William Bassett ac a orffennwyd gan ei fab Richard.[[cite:cb16-cadw-sam-beaupre]] Cysylltiadau teulu oeddent. Priododd William Bassett o’r Bewpyr Catherine, merch Syr Rhys Mansel, ac roedd yn Siryf Morgannwg yn 1558; roedd Syr Rhys, mab Siencyn Mansel o Oxwich, wedi prynu Abaty Margam gan y Goron.[[cite:cb16-ac-churchgoods]]"),
    ("The earliest of the Tudor work is the large block along the west side of the Middle Court, probably built by Sir Rice Mansel in about 1540. It rose three storeys, and its large windows, fireplaces, stairs and privies show that it was a place of luxury. The stairs were new for their time: their lower stone treads survive in a great square stairwell around a central pillar, which still stands to its full height. The privies were gathered at the north end, with a running-water drain that still survives.[[cite:cb16-cadw-sam-beaupre]]",
     "Y cynharaf o’r gwaith Tuduraidd yw’r bloc mawr ar hyd ochr orllewinol y Cwrt Canol, a godwyd gan Syr Rhys Mansel tua 1540 mae’n debyg. Codai dri llawr, ac mae ei ffenestri mawr, ei leoedd tân, ei risiau a’i dai bach yn dangos ei fod yn lle moethus. Roedd y grisiau’n newydd yn eu dydd: mae eu gwadnau carreg isaf wedi goroesi mewn grisiau sgwâr mawr o amgylch piler canolog, sy’n dal i sefyll i’w lawn uchder. Casglwyd y tai bach yn y pen gogleddol, gyda draen dŵr rhedegog sy’n dal yno.[[cite:cb16-cadw-sam-beaupre]]"),
    ("The new buildings made a second court to the north, the Middle Court, closed in by a high curtain wall with a wall-walk round the top; on the east side the walk ran between two parallel walls. Below it a raised terrace was probably part of a garden, and at the west end of the inner court another terrace, probably of the sixteenth century, looks out over the valley.[[cite:cb16-cadw-sam-beaupre]] From the outside, Cadw notes, the house looked tall and almost without windows. It faced inwards, all except the outer gatehouse.[[cite:cb16-cadw-sam-beaupre]]",
     "Gwnaeth yr adeiladau newydd ail gwrt i’r gogledd, y Cwrt Canol, wedi’i gau gan lenfur uchel gyda rhodfa o amgylch ei ben; ar yr ochr ddwyreiniol rhedai’r rhodfa rhwng dau fur cyfochrog. Islaw roedd teras uchel a oedd yn rhan o ardd, mae’n debyg, ac ym mhen gorllewinol y cwrt mewnol mae teras arall, o’r unfed ganrif ar bymtheg mae’n debyg, yn edrych dros y dyffryn.[[cite:cb16-cadw-sam-beaupre]] O’r tu allan, medd Cadw, edrychai’r tŷ’n dal a bron heb ffenestri. Wynebai i mewn, y cyfan ond y porthdy allanol.[[cite:cb16-cadw-sam-beaupre]]"),
    ("## The Gatehouse of 1586", "## Porthdy 1586"),
    ("A visitor today comes over a stile into the walled Outer Court and meets the three-storeyed gatehouse with its embattled curtain wall. Its arched entrance has a classical surround, and over the columns can still just be read the letters R B for Richard Bassett, C B for Catherine Bassett, his first wife, the date 1586, and R B again. Above the door is a heraldic panel with the family motto, which in English means ‘better death than dishonour’.[[cite:cb16-cadw-sam-beaupre]]",
     "Daw ymwelydd heddiw dros gamfa i’r Cwrt Allanol caerog a chwrdd â’r porthdy tri llawr gyda’i lenfur castellog. Mae ymyl clasurol i’w fynedfa fwaog, a thros y colofnau gellir dal i ddarllen, prin, y llythrennau R B am Richard Bassett, C B am Catherine Bassett, ei wraig gyntaf, y dyddiad 1586, ac R B eto. Uwchben y drws mae panel herodrol gydag arwyddair y teulu, sy’n golygu ‘gwell angau na chywilydd’.[[cite:cb16-cadw-sam-beaupre]]"),
    ("## The Porch of 1600", "## Porth 1600"),
    ("The finest thing at Old Beaupre is the great storeyed porch. Its smooth yellow ashlar stands out against the rough local stone around it, but Cadw warns that the contrast misleads: once all the walls were rendered to look like the same dressed stone.[[cite:cb16-cadw-sam-beaupre]] The porch is built to a very high standard, and in true Tudor fashion it mixes styles, with a Tudor arch, classical columns and strapwork. Its north face rises in three stages, with pairs of columns in the correct ascending order of Doric, Ionic and Corinthian, and above them a heraldic panel and a blocked window.[[cite:cb16-cadw-sam-beaupre]] Lewis, in 1849, read the orders as Doric, Tuscan and Corinthian, and called the porch one of the earliest examples of the Grecian style brought into this country.[[cite:cb16-lewis-sthilary]]",
     "Y peth gorau yn y Bewpyr yw’r porth mawr aml-lawr. Mae ei gerrig nadd melyn llyfn yn sefyll allan yn erbyn y garreg leol arw o’i amgylch, ond mae Cadw yn rhybuddio bod y cyferbyniad yn camarwain: unwaith roedd yr holl furiau wedi’u rendro i edrych fel yr un garreg nadd.[[cite:cb16-cadw-sam-beaupre]] Mae’r porth wedi’i adeiladu i safon uchel iawn, ac yn null y Tuduriaid mae’n cymysgu arddulliau, gyda bwa Tuduraidd, colofnau clasurol a gwaith strap. Mae ei wyneb gogleddol yn codi mewn tair rhan, gyda pharau o golofnau yn y drefn esgynnol gywir, Dorig, Ïonig a Chorinthaidd, ac uwch eu pennau panel herodrol a ffenestr wedi’i chau.[[cite:cb16-cadw-sam-beaupre]] Darllenodd Lewis, yn 1849, yr urddau fel Dorig, Tysganaidd a Chorinthaidd, a galw’r porth yn un o’r enghreifftiau cynharaf o’r arddull Roegaidd a ddaeth i’r wlad hon.[[cite:cb16-lewis-sthilary]]"),
    ("The panel is another celebration of the Bassetts, and under it an inscription in three small panels says that Richard Bassett built the porch in 1600, at the age of sixty-five.[[cite:cb16-cadw-sam-beaupre]] The writer in Archaeologia Cambrensis copied the verse there: ‘Say, couldst thou ever find, or ever hear or see, A coward prove a faithful friend to be.’[[cite:cb16-ac-manorial]] Inside, the porch hides the earliest known use of brick in Glamorgan, its surface grooved to look like rough-hewn stone. The soft stone of the porch has tempted carvers for centuries, and it bears graffiti going back to the seventeenth century. The chimney to the right of the porch, now half its height, was probably built at the same time.[[cite:cb16-cadw-sam-beaupre]]",
     "Mae’r panel yn ddathliad arall o deulu Bassett, ac oddi tano mae arysgrif mewn tri phanel bach yn dweud i Richard Bassett godi’r porth yn 1600, yn bump a thrigain oed.[[cite:cb16-cadw-sam-beaupre]] Copïodd yr awdur yn Archaeologia Cambrensis y pennill yno: ‘Say, couldst thou ever find, or ever hear or see, A coward prove a faithful friend to be.’[[cite:cb16-ac-manorial]] Y tu mewn, mae’r porth yn cuddio’r defnydd cynharaf o frics y gwyddys amdano ym Morgannwg, a’u hwyneb wedi’i rychu i edrych fel carreg arw. Mae carreg feddal y porth wedi denu cerfwyr ers canrifoedd, ac mae arni graffiti sy’n mynd yn ôl i’r ail ganrif ar bymtheg. Mae’r simnai i’r dde o’r porth, bellach hanner ei huchder, wedi’i chodi tua’r un pryd, mae’n debyg.[[cite:cb16-cadw-sam-beaupre]]"),
    ("## Twrch the Mason", "## Twrch y Saer Maen"),
    ("Glamorgan remembered the craftsman behind the porch. Lewis recorded the tradition that it was built from a design by a stone-mason named Twrch, whose family had owned the freestone quarries nearby for generations. He left home after a family quarrel, travelled in Italy and other lands, and came back so skilled that his work won him the notice of the gentry of the county.[[cite:cb16-lewis-sthilary]] Morris names him Richard Twrch, a skilful Welsh craftsman who knew Paris, Florence and Rome, and says the porch was raised to mark the healing of an old feud between two families by a marriage.[[cite:cb16-morris-beaupre]]",
     "Cofiai Morgannwg y crefftwr y tu ôl i’r porth. Cofnododd Lewis y traddodiad iddo gael ei godi o gynllun saer maen o’r enw Twrch, a’i deulu wedi bod yn berchen ar y chwareli carreg nadd gerllaw ers cenedlaethau. Gadawodd ei gartref wedi ffrae deuluol, teithiodd yn yr Eidal a gwledydd eraill, a dychwelyd mor fedrus nes i’w waith ennill iddo sylw boneddigion y sir.[[cite:cb16-lewis-sthilary]] Mae Morris yn ei enwi’n Richard Twrch, crefftwr Cymreig medrus a adwaenai Baris, Fflorens a Rhufain, ac yn dweud i’r porth gael ei godi i nodi cymodi hen gynnen rhwng dau deulu trwy briodas.[[cite:cb16-morris-beaupre]]"),
    ("It was said in Glamorgan, too, that the barons who stood against King John met more than once at Beaupre, and that the terms of Magna Carta were drawn up there, as C. J. Evans set down in The Story of Glamorgan in 1908.[[cite:cb16-evans-beaupre]]",
     "Dywedid ym Morgannwg hefyd i’r barwniaid a safodd yn erbyn y Brenin John gyfarfod fwy nag unwaith yn y Bewpyr, ac i delerau’r Magna Carta gael eu llunio yno, fel y cofnododd C. J. Evans yn The Story of Glamorgan yn 1908.[[cite:cb16-evans-beaupre]]"),
    ("## Sir Richard Basset and the Civil War", "## Syr Richard Basset a’r Rhyfel Cartref"),
    ("In the Civil War the head of the family, Sir Richard Basset of Beaupre, stood for the King. A list of the Glamorgan gentry made in 1645 gives him an income of a thousand pounds a year.[[cite:cb16-phil-1645-list]] That summer Charles I came to Cardiff to raise men. The county agreed to give him a thousand men and £800 to arm them, but asked for the English garrison to be taken out of Cardiff. The governor, Sir Timothy Tyrrel, was removed, and Sir Richard Basset of Beaupre was given the governorship, ‘having been nominated by the people’.[[cite:cb16-phil-basset]] Morris called him a Welshman put in Tyrrel’s place.[[cite:cb16-morris-1645]]",
     "Yn y Rhyfel Cartref safodd pen y teulu, Syr Richard Basset o’r Bewpyr, dros y brenin. Mae rhestr o foneddigion Morgannwg a wnaed yn 1645 yn rhoi incwm o fil o bunnoedd y flwyddyn iddo.[[cite:cb16-phil-1645-list]] Yr haf hwnnw daeth Siarl I i Gaerdydd i godi gwŷr. Cytunodd y sir i roi mil o wŷr iddo a £800 i’w harfogi, ond gofynnodd am dynnu’r garsiwn Seisnig allan o Gaerdydd. Symudwyd y llywodraethwr, Syr Timothy Tyrrel, a rhoddwyd y swydd i Syr Richard Basset o’r Bewpyr, ‘wedi’i enwebu gan y bobl’.[[cite:cb16-phil-basset]] Galwodd Morris ef yn Gymro a osodwyd yn lle Tyrrel.[[cite:cb16-morris-1645]]"),
    ("His command did not last. Early in September 1645 Colonel Herbert and the Glamorgan club-men came before Cardiff. Town and castle were soon given up, and Sir Richard was allowed to march out with his two hundred men; the castle held sixteen guns, ten barrels of powder and about four hundred arms.[[cite:cb16-phil-basset,cb16-morris-1645]] In June 1647 he was among the leaders of a fresh rising for the King, with Sir Edward Thomas, Sir Thomas Nott, Sir Charles Kemeys and the Stradlings. They summoned every able-bodied man to meet at Cowbridge, and by 15 June more than a thousand had gathered and made their headquarters at Llandaff.[[cite:cb16-phil-basset]]",
     "Ni pharhaodd ei awdurdod. Ddechrau Medi 1645 daeth y Cyrnol Herbert a phastynwyr Morgannwg o flaen Caerdydd. Ildiwyd y dref a’r castell yn fuan, a chafodd Syr Richard ymadael gyda’i ddau gant o wŷr; roedd yn y castell un gwn ar bymtheg, deg casgen o bowdr a thua phedwar cant o arfau.[[cite:cb16-phil-basset,cb16-morris-1645]] Ym Mehefin 1647 roedd ymhlith arweinwyr gwrthryfel newydd dros y brenin, gyda Syr Edward Thomas, Syr Thomas Nott, Syr Charles Kemeys a theulu Stradling. Galwasant bob dyn abl i gyfarfod yn y Bont-faen, ac erbyn 15 Mehefin roedd dros fil wedi ymgynnull a gwneud eu pencadlys yn Llandaf.[[cite:cb16-phil-basset]]"),
    ("-> place-cardiff-castle.html | Cardiff Castle", "-> place-cardiff-castle.html | Castell Caerdydd"),
    ("-> battle-st-fagans.html | The battle of St Fagans, 1648", "-> battle-st-fagans.html | Brwydr Sain Ffagan, 1648"),
    ("## Decline and Care", "## Dirywiad a Gofal"),
    ("After the Civil War the family’s fortunes fell, and by the time the house was sold early in the eighteenth century only part of it could still be lived in.[[cite:cb16-cadw-sam-beaupre]] The estate passed to the Edmondes family and the Trahernes of St Hilary, and in 1797 Daniel Jones bought it. Jones built a new house, New Beaupre, half a mile to the north, and left the estate by will to Captain Richard Bassett, a distant relation and the heir of the old family.[[cite:cb16-lewis-sthilary,cb16-ac-manorial]] When Lewis wrote in 1849, the old house was in ruins and partly lived in by a farmer.[[cite:cb16-lewis-sthilary]]",
     "Wedi’r Rhyfel Cartref syrthiodd ffawd y teulu, ac erbyn i’r tŷ gael ei werthu ddechrau’r ddeunawfed ganrif dim ond rhan ohono oedd yn gyfannedd.[[cite:cb16-cadw-sam-beaupre]] Aeth yr ystad i deulu Edmondes a’r Traherniaid o Sain Hilari, ac yn 1797 prynodd Daniel Jones hi. Cododd Jones dŷ newydd, y Bewpyr Newydd, hanner milltir i’r gogledd, a gadael yr ystad yn ei ewyllys i’r Capten Richard Bassett, perthynas pell ac etifedd yr hen deulu.[[cite:cb16-lewis-sthilary,cb16-ac-manorial]] Pan ysgrifennodd Lewis yn 1849, roedd yr hen dŷ’n adfail a ffermwr yn byw mewn rhan ohono.[[cite:cb16-lewis-sthilary]]"),
    ("Today Old Beaupre is in the care of Cadw and stands within the grounds of a working farm.[[cite:cb16-cadw-visit-beaupre]] Cadw calls the gatehouse and porch remarkably well preserved, though the buildings around them are ruins, and holds the monument to be of national importance for what it can teach about medieval and Tudor houses. The carvings, Cadw says, show the Bassetts’ wealth and their wish for grandeur, ‘as was doubtless their intention’.[[cite:cb16-cadw-sam-beaupre]]",
     "Heddiw mae Hen Gastell y Bewpyr yng ngofal Cadw ac yn sefyll o fewn tir fferm weithiol.[[cite:cb16-cadw-visit-beaupre]] Mae Cadw yn galw’r porthdy a’r porth wedi’u cadw’n rhyfeddol, er bod yr adeiladau o’u hamgylch yn adfeilion, ac yn barnu bod yr heneb o bwysigrwydd cenedlaethol am yr hyn y gall ei ddysgu am dai canoloesol a Thuduraidd. Mae’r cerfiadau, medd Cadw, yn dangos cyfoeth teulu Bassett a’u dyhead am fawredd, ‘fel y bwriadwyd, yn ddiau’.[[cite:cb16-cadw-sam-beaupre]]"),
    ("-> place-st-donats-castle.html | St Donat’s Castle, home of the Stradlings", "-> place-st-donats-castle.html | Castell Sain Dunwyd, cartref teulu Stradling"),
    ("-> place-st-fagans-castle.html | St Fagans Castle", "-> place-st-fagans-castle.html | Castell Sain Ffagan"),
])

PLACES = [
    ("haverfordwest-castle", "Haverfordwest Castle", "Castell Hwlffordd", "medieval", 51.80275, -4.97025, "c. 1110", "castle", "",
     "The castle of Rhos on its rock above the Western Cleddau: founded by the Fleming Tancard, burned to its gates by Llywelyn Fawr in 1220, rebuilt by Queen Eleanor, held against Glyndŵr’s French allies in 1405, and later the county gaol.",
     "Castell Rhos ar ei graig uwchben Cleddau Wen: a sefydlwyd gan y Ffleming Tancard, a losgwyd hyd at ei byrth gan Lywelyn Fawr yn 1220, a ailgodwyd gan y Frenhines Eleanor, a ddaliwyd rhag cynghreiriaid Ffrengig Glyndŵr yn 1405, ac a fu wedyn yn garchar y sir."),
    ("narberth-castle", "Narberth Castle", "Castell Arberth", "medieval", 51.79613, -4.74238, "c. 1257", "castle", "",
     "The castle at Arberth, where Pwyll held court in the First Branch of the Mabinogi: burned by Gruffudd ap Rhys in 1116, by Llywelyn Fawr in 1215 and 1220 and by the Cymry in 1257, then rebuilt in stone and given to Sir Rhys ap Thomas in 1516.",
     "Y castell yn Arberth, lle cynhaliai Pwyll ei lys yng Nghainc Gyntaf y Mabinogi: a losgwyd gan Ruffudd ap Rhys yn 1116, gan Lywelyn Fawr yn 1215 a 1220 a chan y Cymry yn 1257, yna’i ailgodi mewn carreg a’i roi i Syr Rhys ap Thomas yn 1516."),
    ("tenby-castle", "Tenby Castle", "Castell Dinbych-y-pysgod", "medieval", 51.67246, -4.6948, "1100s", "castle", "",
     "The castle on the headland of Dinbych-y-pysgod, the fortress of the kings of Dyfed in the ninth-century poem: taken by night by Maredudd and the young Rhys ap Gruffudd in 1153, where Harri Tudur hid before sailing to Brittany in 1471.",
     "Y castell ar bentir Dinbych-y-pysgod, caer brenhinoedd Dyfed yn y gerdd o’r nawfed ganrif: a gipiwyd liw nos gan Faredudd a Rhys ap Gruffudd ifanc yn 1153, lle cuddiodd Harri Tudur cyn hwylio i Lydaw yn 1471."),
    ("old-beaupre-castle", "Old Beaupre Castle", "Hen Gastell y Bewpyr", "medieval", 51.43922, -3.42856, "c. 1300", "castle", "",
     "The Bassetts’ manor house in a meadow by the river Thaw near Cowbridge: medieval hall of about 1300, Tudor gatehouse of 1586 and the storeyed porch of 1600, with Doric, Ionic and Corinthian columns, one of the earliest of its kind in Wales.",
     "Maenordy teulu Bassett mewn dôl ger afon Ddawen ger y Bont-faen: neuadd ganoloesol o tua 1300, porthdy Tuduraidd 1586 a’r porth aml-lawr o 1600, gyda cholofnau Dorig, Ïonig a Chorinthaidd, un o’r cynharaf o’i fath yng Nghymru."),
]

PHOTOS = {
    "haverfordwest-castle": ("Haverfordwest Castle - geograph.org.uk - 7013874.jpg", "Haverfordwest Castle on its rock above the town",
                             "Castell Hwlffordd ar ei graig uwchben y dref", "Colin Smith, CC BY-SA 2.0"),
    "narberth-castle": ("Narberth castle pembrokeshire.jpg", "The ruined towers of Narberth Castle", "Tyrau adfeiliedig Castell Arberth",
                        "WestWalesP, CC BY-SA 3.0"),
    # Not yet in photo_files.json: the lead fetches these two from Commons.
    "tenby-castle": ("Tenby Castle (6410).jpg", "The ruins of Tenby Castle on Castle Hill", "Adfeilion Castell Dinbych-y-pysgod ar Fryn y Castell",
                     "Nilfanion, CC BY-SA 4.0"),
    "old-beaupre-castle": ("Old Beaupre Castle courtyard and porch - geograph.org.uk - 8398935.jpg",
                           "The courtyard and the porch of 1600 at Old Beaupre", "Y cwrt a phorth 1600 yn Hen Gastell y Bewpyr",
                           "Joseph French, CC BY-SA 2.0"),
}
