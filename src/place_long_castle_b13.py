"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b13:
Caergwrle Castle (new place "caergwrle-castle"), Cefnllys Castle (new place "cefnllys-castle"), Ewloe Castle (place id
"ewloe", place-ewloe.html) and Gwrych Castle (new place "gwrych-castle"). Same format as src/place_long_castle_b01.py.
Ewloe's old LONG/GROW/ADD text was rewritten whole here and taken out of place_long_medieval_b.py, place_grow_medieval_b.py,
five_tenp3b.py and five_b2a.py (their CITES stay). The battle pages (battle-ewloe-coed-eulo, battle-cefnllys-taken) are
linked, not repeated in full.

New sources, prefix cb13-, each opened and read on 3 December 2026: Thomas Pennant, Tours in Wales, vols I and II (1883
edition); John Leland, The Itinerary in Wales (ed. Lucy Toulmin Smith, 1906); J. E. Lloyd, A History of Wales (1911),
vols I and II; John E. Morris, The Welsh Wars of Edward I (1901); Jonathan Williams, The History of Radnorshire (1859);
Samuel Lewis, A Topographical Dictionary of Wales (1849, British History Online: Kevenlleece); J. O. Halliwell, Notes of
Family Excursions in North Wales (1860); Cadw's full listed-building reports 231 (Gwrych Castle), 232 (Tan-yr-Ogof Lodge)
and 233 (King's Lodge). Older keys (g24-, g04-, g07-, g77-, b3g-, t3pb-, f2a-, g1b-, f3b- ...) are reused for what their
notes say. Left out for want of a source that could be opened: Gwrych's later owners after 1941, its sale in 2018 and
its years of decay (only Wikipedia and blocked sites have them); the Cadw scheduled-monument reports would not open.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_PEN = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
        "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_MOR = ("John E. Morris (Oxford: Clarendon Press, 1901); Internet Archive", "John E. Morris (Rhydychen: Clarendon Press, 1901); Internet Archive")
_LEL = ("John Leland, ed. Lucy Toulmin Smith (London: George Bell and Sons, 1906); Internet Archive",
        "John Leland, gol. Lucy Toulmin Smith (Llundain: George Bell and Sons, 1906); Internet Archive")
_WIL = ("Jonathan Williams (Tenby: R. Mason, 1859; reprinted from Archaeologia Cambrensis); Internet Archive",
        "Jonathan Williams (Dinbych-y-pysgod: R. Mason, 1859; ailargraffiad o Archaeologia Cambrensis); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_HAL = ("J. O. Halliwell (London: printed for the author, 1860); Internet Archive", "J. O. Halliwell (Llundain: argraffwyd i’r awdur, 1860); Internet Archive")
_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")

# ---------- Caergwrle ----------
_s("cb13-pennant-caergwrle", "Pennant, Tours", "Pennant, Tours",
   "Tours in Wales, vol. II, pp. 46–51: Caergwrle and Hope", *_PEN,
   "Caergwrle, a village on the Alyn in the parish of Hope or Estyn; in Camden’s time (1606) a hypocaust was found near the "
   "place, cut out of the living rock, with a brick floor, brick pillars and polished tiles, some inscribed LEGIO XX; beds of "
   "iron cinders near Caer Estyn and a Roman road from the village towards Mold; the district was part of the Cantref y Rhiw, "
   "later in the English hundred of Exestan (‘Uxestan’) and the county of Chester; in Domesday Hope was held by Gislebert, "
   "before by Edwin, a free man; in the reign of Owain Gwynedd it was part of the estates of Gruffudd Maelor; Richard II granted "
   "Hope and Hopedale to John Holland, Earl of Huntingdon, in 1388; Henry IV granted the manor to Sir John Stanley on 1 January "
   "1401, and Richard III gave Hope to the second Lord Stanley in 1484; the castle stood on the summit of a great rock, "
   "precipitous on one side and steep on the others, with some walls and part of a round tower left, ‘sufficient to shew that "
   "its size was never great’, and very deep fosses cut through the rock; on the north-east a wide area with a rampart of earth "
   "and stones and a foss, which he took for a British post working with Caer Estyn across the dale to guard the pass, where "
   "the vale almost closes and the Alyn flows through its dingles to Gresford; he could not trace the founder but, from its "
   "oblong form, few towers and likeness to others, took it for ‘one of the few Welsh fortresses that we have to boast of’; "
   "Dafydd, brother of Llywelyn, held it from Edward I and complained that the justiciary of Chester cut down his woods about "
   "Hope; Dafydd left a garrison, but in June 1282 it surrendered; Edward gave it to Queen Eleanor, from whom it was called "
   "Queen Hope; the queen lodged here on her way to Caernarfon; then or soon after it was burnt by a casual fire; in 1307 it was "
   "granted to John de Cromwell on condition he repaired the ruinous castle, and in 1317 he was to raise fifty foot soldiers "
   "from his lands here for Scotland.",
   "Caergwrle, pentref ar afon Alun ym mhlwyf yr Hob neu Estyn; yn amser Camden (1606) cafwyd hypocawst ger y lle, wedi’i naddu "
   "o’r graig fyw, â llawr o frics, pileri brics a theils llyfn, rhai’n dwyn y geiriau LEGIO XX; gwelyau o golsion haearn ger "
   "Caer Estyn a ffordd Rufeinig o’r pentref tua’r Wyddgrug; roedd y fro yn rhan o Gantref y Rhiw, yn ddiweddarach yng nghantref "
   "Seisnig Exestan a sir Gaer; yn Llyfr Domesday daliai Gislebert yr Hob, ac Edwin, gŵr rhydd, o’i flaen; yn nheyrnasiad Owain "
   "Gwynedd roedd yn rhan o diroedd Gruffudd Maelor; rhoddodd Rhisiart II yr Hob a Hopedale i John Holland, Iarll Huntingdon, yn "
   "1388; rhoddodd Harri IV y faenor i Syr John Stanley ar 1 Ionawr 1401, a rhoddodd Rhisiart III yr Hob i’r ail Arglwydd Stanley "
   "yn 1484; safai’r castell ar ben craig fawr, yn serth ar un ochr ac yn llethrog ar y lleill, â rhai muriau a rhan o dŵr crwn ar "
   "ôl, ‘digon i ddangos na fu’n fawr erioed’, a ffosydd dwfn iawn wedi’u torri drwy’r graig; i’r gogledd-ddwyrain llecyn eang â "
   "rhagfur o bridd a cherrig a ffos, a dybiai’n wersyll Brythonig a weithiai gyda Chaer Estyn dros y cwm i warchod y bwlch, lle mae’r "
   "dyffryn bron â chau ac Alun yn llifo drwy ei phantiau hyd Gresffordd; ni allai olrhain y sylfaenydd ond, o’i ffurf hirgul, ei "
   "ychydig dyrau a’i debygrwydd i eraill, tybiai mai ‘un o’r ychydig gaerau Cymreig y gallwn ymffrostio ynddynt’ ydoedd; daliai "
   "Dafydd, brawd Llywelyn, ef dan Edward I a chwynai fod ustus Caer yn torri ei goed o gwmpas yr Hob; gadawodd Dafydd osgordd yno, "
   "ond ym Mehefin 1282 ildiodd; rhoddodd Edward ef i’r Frenhines Eleanor, ac o’i herwydd hi y’i galwyd yn Queen Hope; lletyodd y "
   "frenhines yno ar ei ffordd i Gaernarfon; bryd hynny neu’n fuan wedyn llosgwyd ef gan dân damweiniol; yn 1307 fe’i rhoddwyd i "
   "John de Cromwell ar yr amod ei fod yn trwsio’r castell adfeiliedig, ac yn 1317 roedd i godi hanner cant o filwyr traed o’i "
   "diroedd yma i’r Alban.",
   _AO + "toursinwales02penn")
_s("cb13-leland-hope", "Leland, Itinerary in Wales", "Leland, Itinerary in Wales",
   "The Itinerary in Wales, p. 73: Hope", *_LEL,
   "‘Hope, alias Quene Hope lordship, longging chefely to the King. It conteynith but one paroche’; the Alyn runs through it; "
   "‘The toune of Hope now decayid was sumtime burgesid and privilegid, and is caullid yn Walsch Cairgorles. Ther stonde yet "
   "greate walles of a castel set on hylle, wher be diggid good mille stonis of a blew girthe.’",
   "‘Hope, alias Quene Hope lordship, longging chefely to the King’, ag un plwyf yn unig; mae Alun yn rhedeg drwyddi; roedd tref yr "
   "Hob, a oedd wedi dirywio, unwaith yn fwrdeistref freintiedig, ‘and is caullid yn Walsch Cairgorles’; safai muriau mawr castell "
   "ar fryn o hyd, lle cloddid meini melin da.",
   _AO + "itineraryinwales00lelauoft")
_s("cb13-lloyd-caergwrle-roman", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. I, pp. 70–71: the Roman forts of the Ordovices", *_LLOYD,
   "Four forts in the country of the Ordovices, which became the Powys of a later age, bear witness to the Roman conquest: "
   "Caergwrle, Y Gaer near Montgomery, Caersws and Castell Collen; Caergwrle, on the banks of the Alun, was an outpost of Deva, "
   "and the tiles found there show it was built by a detachment of the Twentieth Legion; ore was apparently smelted there, and "
   "remains dug up at Bryn Iorcyn, a little to the south, suggest a fairly flourishing settlement.",
   "Mae pedair caer yng ngwlad yr Ordoficiaid, a aeth yn Bowys yn ddiweddarach, yn dyst i’r goncwest Rufeinig: Caergwrle, Y Gaer "
   "ger Trefaldwyn, Caersŵs a Chastell Collen; roedd Caergwrle, ar lan Alun, yn allbost i Deva, a dengys y teils a gafwyd yno mai "
   "mintai o’r Ugeinfed Leng a’i cododd; mae’n debyg y toddid mwyn yno, ac mae olion a gloddiwyd ym Mryn Iorcyn, ychydig i’r de, yn "
   "awgrymu anheddiad go lewyrchus.",
   _AO + "historyofwalesfr01lloyuoft")
_s("cb13-lloyd-1277", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, p. 760: Dafydd’s share in 1277", *_LLOYD,
   "By the settlement of 1277 Dafydd was given two of the Four Cantrefs, Rhufoniog and Dyffryn Clwyd, with the lordship of Hope, "
   "and the hand of his kinswoman Elizabeth, daughter of the Earl of Derby; Llywelyn was reduced to the position he had held in "
   "early life, though he still held a position many an English earl might envy.",
   "Drwy setliad 1277 rhoddwyd i Ddafydd ddau o’r Pedwar Cantref, Rhufoniog a Dyffryn Clwyd, ynghyd ag arglwyddiaeth yr Hob, a "
   "llaw ei garennydd Elizabeth, merch Iarll Derby; darostyngwyd Llywelyn i’r safle a ddaliai yn ei ieuenctid, er ei fod yn dal "
   "safle y byddai llawer iarll o Sais yn ei chwennych.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb13-morris-dafydd", "Morris, Welsh Wars", "Morris, Welsh Wars",
   "The Welsh Wars of Edward I, pp. 144 and 160–162: Dafydd’s castles, and Grey’s advance on Hope", *_MOR,
   "P. 144: after 1277 Dafydd held only the two Cantrefs of Rhufoniog and Dyffryn Clwyd, ‘and Denbigh and Hope were his "
   "castles’. Pp. 160–162: in 1282 the king’s advance was along the coast to Flint and Rhuddlan, but first Dafydd’s forces, ‘whose "
   "base was at Denbigh and outposts at Dinas Bran and Hope and Hawarden’, had to be contained; Reginald de Grey was ordered to "
   "work westwards up the Dee; ‘David, true to his tactics and refusing to let himself be caught in a castle as in a trap, fell "
   "back at once from Hope, but not before he had partially dismantled the fortress and stopped up the wells’; on 16 June Grey "
   "was in possession and made Hugh de Pulford constable of Hope, with thirty-six horse, thirty crossbows and 2,600 archers, an "
   "unmixed bow-armed corps, to beat off David’s Welsh from the hills while the castle was repaired; workmen were brought in "
   "gangs of twenty from the northern and midland counties, and the work went on through July and August; Hawarden was probably "
   "evacuated by David in July, and Hope was made a forward base for a further advance inland.",
   "T. 144: wedi 1277 daliai Dafydd ddau gantref Rhufoniog a Dyffryn Clwyd yn unig, a Dinbych a’r Hob oedd ei gestyll. Tt. 160–162: "
   "yn 1282 roedd y brenin i symud ar hyd yr arfordir i’r Fflint a Rhuddlan, ond yn gyntaf rhaid oedd atal lluoedd Dafydd, a’u "
   "canolfan yn Ninbych a’u hallbyst yn Ninas Brân, yr Hob a Phenarlâg; gorchmynnwyd Reginald de Grey i weithio tua’r gorllewin i "
   "fyny Dyfrdwy; ‘yn driw i’w dactegau, a heb adael ei ddal mewn castell fel mewn magl’, ciliodd Dafydd ar unwaith o’r Hob, ond "
   "nid cyn datgymalu’r gaer yn rhannol a chau’r ffynhonnau; ar 16 Mehefin roedd Grey yn ei meddiant a gwnaeth Hugh de Pulford yn "
   "gwnstabl yr Hob, â 36 o feirch, deg ar hugain o fwasau croes a 2,600 o saethwyr bwa, i guro’n ôl ymosodiadau "
   "Cymry Dafydd o’r bryniau tra trwsid y castell; dygwyd gweithwyr yn gangiau o ugain o siroedd y gogledd a’r canolbarth, a "
   "pharhaodd y gwaith drwy Orffennaf ac Awst; mae’n debyg i Ddafydd adael Penarlâg ym mis Gorffennaf, a gwnaed yr Hob yn ganolfan "
   "flaen ar gyfer symud ymhellach i’r tir.",
   _AO + "welshwarsofedwar00morr")
_s("cb13-morris-eleanor", "Morris, Welsh Wars", "Morris, Welsh Wars",
   "The Welsh Wars of Edward I, p. 198: the peace settlement", *_MOR,
   "After the war, when the king awarded the Cantrefs to his nobles, ‘Hope was granted to Queen Eleanor; Denbigh belonged to the "
   "Earl of Lincoln, Ruthin to Grey, Dinas Bran to the Earl of Surrey’.",
   "Wedi’r rhyfel, pan rannodd y brenin y Cantrefi rhwng ei uchelwyr, rhoddwyd yr Hob i’r Frenhines Eleanor; aeth Dinbych i Iarll "
   "Lincoln, Rhuthun i Grey, a Dinas Brân i Iarll Surrey.",
   _AO + "welshwarsofedwar00morr")

# ---------- Cefnllys ----------
_s("cb13-williams-castle", "Williams, History of Radnorshire", "Williams, History of Radnorshire",
   "The History of Radnorshire, pp. 65–66: Cefn-y-llys Castle", *_WIL,
   "Cefn-y-llys Castle stood on a bank of the Ithon, almost surrounded by the river except for one narrow isthmus; ‘Strong by "
   "nature, and fortified by art’, it must have been impregnable before gunpowder, reachable only from the north by a narrow "
   "defile ‘which a hundred men might defend against a thousand’; here the Lords Marchers’ court was held; Mr Malkin thought from "
   "the name that there had never been a castle there, but Williams answers that tradition and printed authorities agree there "
   "was, and that the Lords Marcher held their courts in castles; built by a Mortimer, lord of Maelienydd, in 1243, and held by the "
   "family, apart from interruptions by the Welsh princes, until the last Mortimer Earl of March died under Henry VI, after which "
   "it passed to the house of York and, with Edward IV, to the Crown; a silver thumb ring dug up in the Castle Garden, which many "
   "supposed the signet of a prince of South Wales who lived at Cefn-y-llys, though the author ascribes it to a much earlier age.",
   "Safai Castell Cefn-y-llys ar lan Ieithon, a’r afon bron â’i amgylchynu ond am un gwddf cul o dir; ‘cryf o natur, a chadarn o "
   "gelfyddyd’, rhaid ei fod yn anorchfygol cyn dyfod powdr gwn, a dim ond o’r gogledd y gellid ei gyrraedd, drwy fwlch cul y "
   "gallai cant o wŷr ei amddiffyn rhag mil; yma y cynhelid llys Arglwyddi’r Mers; tybiai Mr Malkin o’r enw na fu castell yno "
   "erioed, ond etyb Williams fod traddodiad a’r llyfrau’n cytuno bod, a bod Arglwyddi’r Mers yn cynnal eu llysoedd mewn cestyll; "
   "fe’i codwyd gan un o’r Mortimeriaid, arglwydd Maelienydd, yn 1243, a’i ddal gan y teulu, ar wahân i ymyriadau gan dywysogion "
   "Cymru, nes marw’r olaf o Fortimeriaid Ieirll y Mers dan Harri VI; wedyn aeth i dŷ York a, gydag Edward IV, i’r Goron; modrwy "
   "fawd arian a gloddiwyd yng Ngardd y Castell, a dybiai llawer yn sêl un o dywysogion y De a drigai yng Nghefn-y-llys, er bod yr "
   "awdur yn ei rhoi i oes lawer cynharach.",
   _AO + "historyradnorsh00willgoog")
_s("cb13-williams-parish", "Williams, History of Radnorshire", "Williams, History of Radnorshire",
   "The History of Radnorshire, pp. 264–267: Cefn-y-llys, the castle, the borough and the parish", *_WIL,
   "The castle was sometimes called Castell Glyn Ieithon, from its place on a ridge over the vale of the Ithon; Camden found it "
   "in ruins; a silver thumb ring dug up in the Castle Garden was thought by many to be the signet of a prince of South Wales, "
   "probably Rhys, who at times lived in the castle; Cefn-y-llys was a borough by prescription and under Henry VIII a "
   "contributory borough with New Radnor; its burgesses were chosen at the court leet, where a jury of burgesses presented fit "
   "persons, living in the borough or not, whom the steward swore in; the lordship had been sold from the Crown to the "
   "Hartstonge family, and Sir Henry Hartstonge sold it to Benjamin Walsh, whose heir Sir John Walsh held it; court leets had "
   "been held at Noyadd (Neuadd) and were still held there; 320 people lived in the parish in 1811, and the number was probably falling because farms were being joined together; near the old castle a stone "
   "bridge over the Ithon joined the roads to Radnor, Kington, Knighton, Builth, Rhayader and Penybont.",
   "Gelwid y castell weithiau’n Gastell Glyn Ieithon, o’i le ar gefnen uwchben dyffryn Ieithon; cafodd Camden ef yn adfail; tybiai "
   "llawer mai sêl un o dywysogion y De, Rhys yn ôl pob tebyg, a drigai weithiau yn y castell, oedd modrwy fawd arian a gloddiwyd "
   "yng Ngardd y Castell; roedd Cefn-y-llys yn fwrdeistref drwy arfer ac, o dan Harri VIII, yn fwrdeistref gyfrannol â Maesyfed "
   "Newydd; dewisid ei bwrdeisiaid yn y llys lît, lle cyflwynai rheithgor o fwrdeisiaid wŷr addas, yn byw yn y fwrdeistref neu "
   "beidio, a’r stiward yn eu tyngu i mewn; gwerthwyd yr arglwyddiaeth gan y Goron i deulu Hartstonge, a gwerthodd Syr Henry "
   "Hartstonge hi i Benjamin Walsh, a’i etifedd Syr John Walsh a’i daliai; cynhelid llysoedd lît yn Neuadd ac fe’u cynhelid yno o "
   "hyd; roedd 320 yn byw yn y plwyf yn 1811, a’r nifer yn gostwng yn ôl pob tebyg am fod ffermydd yn cael eu huno; ger yr hen gastell cysylltai pont garreg dros Ieithon y ffyrdd i Faesyfed, Ceintun, "
   "Trefyclo, Llanfair-ym-Muallt, Rhaeadr a Phen-y-bont.",
   _AO + "historyradnorsh00willgoog")
_s("cb13-williams-mortimer", "Williams, History of Radnorshire", "Williams, History of Radnorshire",
   "The History of Radnorshire, pp. 75–76: the lords of Maelienydd", *_WIL,
   "Roger Mortimer, lord of Wigmore, who married Maud de Breos, built the castles of Cnwclas (Knucklas) and Cefn-y-llys in 1242, "
   "and also the church of Presteigne; he confirmed to Abbey Cwmhir the lands with which Cadwallon, lord of Maelienydd, its "
   "founder, had endowed it.",
   "Cododd Roger Mortimer, arglwydd Wigmore, a briododd Maud de Breos, gestyll Cnwclas a Chefn-y-llys yn 1242, ac eglwys Llanandras "
   "hefyd; cadarnhaodd i Abaty Cwm-hir y tiroedd a roesai Cadwallon, arglwydd Maelienydd, ei sylfaenydd, iddo.",
   _AO + "historyradnorsh00willgoog")
_s("cb13-lewis-cefnllys", "Lewis, 1849", "Lewis, 1849",
   "A Topographical Dictionary of Wales: Kevenlleece (Cefn-llŷs)", *_LEWIS,
   "The name signifies the ‘palace ridge’ or hill; a castle of great strength was built here early, sometimes called ‘Castell "
   "Glyn Ithon’ from its place on an eminence in a glen of the Ithon, which nearly encircled it, and its ruins are an interesting "
   "object in the scenery; it is named in a list of border castles of the early reign of Henry III; a borough by prescription, "
   "probably because of its castle, with a bailiff, constable and burgesses presented at the court leet; it shared in electing a "
   "Member with Radnor, Rhayader, Knucklas, Knighton and Presteigne, but the Reform Act took the vote from the burgesses at large, "
   "nearly 200, and only three houses in the borough were worth £10 a year; the church of St Michael is romantically situated on "
   "the right bank of the Ithon among high hills, hard to reach in winter, with nave, chancel and a low tower; the parish had 379 "
   "inhabitants and 4,003 acres, extremely hilly and mostly bare of wood, of dreary aspect, though some hilltops command "
   "prospects of striking interest; lead ore and coal were thought to exist, but every attempt to find them had failed; Thomas "
   "Palmer in 1712 left lands for the poor, Hugh Powell gave £32 in 1714, and William Lewis left £60 in 1831, half the interest "
   "for decayed farmers and half for a schoolmaster.",
   "Ystyr yr enw yw ‘cefnen y llys’; codwyd castell cryf iawn yma’n gynnar, a elwid weithiau’n ‘Gastell Glyn Ieithon’ o’i le ar "
   "godiad tir mewn glyn a ddyfrheid gan Ieithon, a oedd bron â’i amgylchynu, ac mae ei adfeilion yn wrthrych diddorol yn y "
   "golygfeydd; fe’i henwir mewn rhestr o gestyll y gororau o ddechrau teyrnasiad Harri III; bwrdeistref drwy arfer, oherwydd ei "
   "chastell yn ôl pob tebyg, â beili, cwnstabl a bwrdeisiaid a gyflwynid yn y llys lît; rhannai’r hawl i ethol Aelod â Maesyfed, "
   "Rhaeadr, Cnwclas, Trefyclo a Llanandras, ond tynnodd Deddf Diwygio’r bleidlais oddi ar y bwrdeisiaid yn gyffredinol, bron 200 "
   "ohonynt, a dim ond tri thŷ yn y fwrdeistref oedd werth £10 y flwyddyn; mae eglwys Sant Mihangel ar lan dde Ieithon yn rhamantus "
   "ymysg bryniau uchel, yn anodd ei chyrraedd yn y gaeaf, â chorff, cangell a thŵr isel; roedd 379 yn byw yn y plwyf a’i "
   "4,003 erw, yn fryniog iawn a heb goed gan mwyaf, yn llwm yr olwg, er bod golygfeydd trawiadol o rai copaon; credid bod mwyn "
   "plwm a glo yno, ond methodd pob ymgais i’w cael; gadawodd Thomas Palmer diroedd i’r tlodion yn 1712, rhoddodd Hugh Powell £32 "
   "yn 1714, a gadawodd William Lewis £60 yn 1831, hanner y llog i ffermwyr mewn cyni a hanner i ysgolfeistr.",
   _BHO + "pp445-456")
_s("cb13-morris-builth", "Morris, Welsh Wars", "Morris, Welsh Wars",
   "The Welsh Wars of Edward I, p. 148: the new castle at Builth", *_MOR,
   "While the king’s new castle at Builth was being built after 1277, a body of 120 axemen were engaged in cutting four "
   "‘trenches’, that is forest roads, for the security of travellers in the direction of Mortimer’s castle of Cefnllys, ‘a wise "
   "policy, because Builth was the most advanced English outpost in a wild part of Wales’.",
   "Tra codid castell newydd y brenin yn Llanfair-ym-Muallt wedi 1277, cyflogwyd 120 o wŷr bwyell i dorri pedair ‘ffos’, sef "
   "ffyrdd drwy’r goedwig, er diogelwch teithwyr i gyfeiriad castell Mortimer yng Nghefnllys.",
   _AO + "welshwarsofedwar00morr")
_s("cb13-lloyd-1246", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, p. 712: the Mortimers in 1246", *_LLOYD,
   "Matilda de Breos brought Radnor to her husband Roger Mortimer; in 1246 Roger came by his father’s death into the border "
   "manors which, with Maelienydd, Gwerthrynion and Radnor, were gradually raising the family into a position of high importance "
   "and qualifying its head for the title of Earl of March.",
   "Daeth Matilda de Breos â Maesyfed i’w gŵr Roger Mortimer; yn 1246, drwy farwolaeth ei dad, cafodd Roger y maenorau ar y ffin a "
   "oedd, gyda Maelienydd, Gwrtheyrnion a Maesyfed, yn codi’r teulu’n raddol i safle o bwys mawr ac yn cymhwyso’i ben i deitl Iarll "
   "y Mers.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb13-lloyd-maelienydd", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 545 and 594–595: Maelienydd and Cwm Hir", *_LLOYD,
   "P. 545: among the princes of the land between Wye and Severn who stood by the Lord Rhys, Cadwallon ap Madog of Maelienydd was "
   "his first cousin. Pp. 594–595: Cwm Hir abbey in Maelienydd, a colony of Whitland, was truly founded in 1176 (an earlier "
   "foundation of 1143 was abortive); it lay ‘hidden in a mountain glen in Maelienydd’.",
   "T. 545: ymhlith tywysogion y wlad rhwng Gwy a Hafren a safai gyda’r Arglwydd Rhys, roedd Cadwallon ap Madog o Faelienydd yn "
   "gefnder iddo. Tt. 594–595: sefydlwyd abaty Cwm-hir ym Maelienydd, merch-dŷ i’r Hendy-gwyn, o ddifrif yn 1176 (methodd sefydliad "
   "cynharach yn 1143); safai ‘ynghudd mewn glyn mynyddig ym Maelienydd’.",
   _AO + "historyofwalesfr02lloyuoft")

# ---------- Ewloe ----------
_s("cb13-pennant-ewloe", "Pennant, Tours", "Pennant, Tours",
   "Tours in Wales, vol. I, pp. 111–114: Eulo castle and the battle of 1157", *_PEN,
   "Between the eighth and ninth milestone, a quarter of a mile off the Chester road, the ruins of Eulo castle stand on the edge "
   "of a deep wooded dingle: a small fortress of two parts, an oblong tower rounded at one side, guarded by a strong wall some "
   "distance from it, and an oblong yard with the remains of a circular tower at its end; the towers, overgrown with ivy, command "
   "three wooded glens, ‘deep and darksome, forming a most gloomy solitude’; in the woods still called Coed Eulo, part of Henry "
   "II’s army was surprised and defeated in 1157 by David and Conan, the sons of Owain Gwynedd, who let the enemy march into the "
   "narrow wooded valleys before a sudden, fierce attack; the king’s second defeat near Coleshill, where Eustace Fitz John and "
   "Robert de Courci fell and Henry of Essex threw down the standard; when Henry tried to cut off Owain’s retreat along the shore, the prince drew back to a plain near St Asaph still called Cil Owain, Owain’s Retreat, and then to a strong camp called Pen y Parc on a rock above the church of St George; Gerald’s story "
   "of the faithful dog that guarded a young Welshman’s body for eight days; there is no tradition of the castle’s founder; "
   "Leland calls it ‘a ruinous castle or pile’ belonging to Hoele, who by ancient custom gave the silver harp to the best harper "
   "of North Wales, and Pennant thinks this was Thomas ap Richard ap Howel, lord of Mostyn; the manor of Eulo was reckoned part of "
   "the manor of Mold, and Henry VIII granted it to Peter Stanley, a gentleman of his household.",
   "Rhwng yr wythfed a’r nawfed garreg filltir, chwarter milltir oddi ar ffordd Caer, saif adfeilion castell Ewlo ar ymyl pant "
   "coediog dwfn: caer fechan o ddwy ran, tŵr hirgul a’i un ochr yn grwn, wedi’i warchod gan fur cryf beth pellter oddi wrtho, a "
   "buarth hirgul ag olion tŵr crwn yn ei ben; mae’r tyrau, dan eiddew, yn edrych dros dri glyn coediog, ‘dwfn a thywyll, yn "
   "unigedd prudd iawn’; yn y coed a elwir hyd heddiw yn Goed Ewlo, synnwyd a gorchfygwyd rhan o fyddin Harri II yn 1157 gan Ddafydd "
   "a Chynan, meibion Owain Gwynedd, a adawodd i’r gelyn gerdded i’r cymoedd cul coediog cyn ymosod yn sydyn a ffyrnig; ail "
   "orchfygiad y brenin ger Cwnsyllt, lle syrthiodd Eustace Fitz John a Robert de Courci ac y taflodd Henry o Essex y faner i lawr; "
   "pan geisiodd Harri dorri ffordd Owain yn ôl ar hyd y glannau, ciliodd y tywysog i wastadedd ger Llanelwy a elwir o hyd yn Gil Owain, ac yna i wersyll cadarn o’r enw Pen y Parc ar graig uwchben eglwys Llan Sain Siôr; stori Gerallt am y ci ffyddlon a warchododd gorff Cymro ifanc am wyth niwrnod; nid "
   "oes traddodiad am sylfaenydd y castell; geilw Leland ef yn ‘a ruinous castle or pile’ a berthynai i Hoele, a roddai yn ôl hen "
   "arfer y delyn arian i delynor gorau Gogledd Cymru, a thybia Pennant mai Thomas ap Rhisiart ap Hywel, arglwydd Mostyn, oedd hwnnw; "
   "cyfrifid maenor Ewlo yn rhan o faenor yr Wyddgrug, a rhoddodd Harri VIII hi i Peter Stanley, gŵr bonheddig o’i lys.",
   _AO + "toursinwales01penn")
_s("cb13-leland-ewloe", "Leland, Itinerary in Wales", "Leland, Itinerary in Wales",
   "The Itinerary in Wales, pp. 92–93: Flintshire", *_LEL,
   "‘Hoele was a gentilman of Flyntshir that by auncient accustume was wont to gyve the bagge of the sylver harpe to the beste "
   "harper of North Walys, as by a privilege of his auncetors’; ‘He hath also a minus castelet, or pile, at a place caullid "
   "Castel Yollo’ (the editor notes: Ewloe Castle), ‘2. miles from Northob village a litle on the lift hand yn the highe [way] to "
   "Chester’.",
   "Roedd Hoele yn ŵr bonheddig o Sir y Fflint a roddai, yn ôl hen arfer, fag y delyn arian i delynor gorau Gogledd Cymru, fel braint "
   "a ddaeth iddo gan ei hynafiaid; roedd ganddo hefyd ‘a minus castelet, or pile, at a place caullid Castel Yollo’ (Castell "
   "Ewloe, medd y golygydd), ddwy filltir o Laneurgain ar y chwith ar y briffordd i Gaer.",
   _AO + "itineraryinwales00lelauoft")

# ---------- Gwrych ----------
_s("cb13-cadw-gwrych", "Cadw, listed building 231", "Cadw, adeilad rhestredig 231",
   "Gwrych Castle including attached walls and towers and Stable Block (full report)", *_CADW,
   "Grade I, listed 27 October 1950; about 1¼ miles west of Abergele, set dramatically against a wooded hill slope; C. A. Busby "
   "drew a castellated scheme in 1814, abandoned by the owner Lloyd Bamford Hesketh for his own designs; Thomas Rickman was "
   "consulted from 1816 and made a full scheme in 1817; the foundation stone was laid in 1819; cast-iron Perpendicular windows from "
   "John Cragg’s Mersey Iron Foundry, where Rickman had worked on his iron churches at Liverpool; part of the east front and upper "
   "courtyard by Henry Kennedy (1840s and 1850s); alterations by C. E. Elcock about 1914 for Lord and Lady Dundonald (Hesketh’s "
   "granddaughter married the 12th Earl of Dundonald); stained glass, nearly all lost, by George Lyon (about 1837), J. Alexander "
   "Forrest (about 1846), Ward & Nixon and Ward & Hughes; local grey limestone and slate, most windows of cast iron; the 30-metre "
   "Hesketh tower; towers set at random for pictorial effect, many of them shells, eighteen in all; the frontage with its terraces "
   "said to be over 1,300 metres long; a U-plan main block set into the hillside, three storeys over a basement in front and one "
   "behind, round a small courtyard; a stable yard round a quadrangle; an entrance-hall chimneypiece of 1914 imitating early "
   "seventeenth-century work; a grand staircase of 52 steps in three flights, which has lost its marble dado and wrought-iron "
   "balustrade; a dining room in heavy late seventeenth-century style (1914) with a splayed bay window and a coved ceiling with "
   "plaster garlands; the interior has suffered much from neglect and vandalism; graded I as a magnificent large-scale Romantic "
   "castellated mansion, important for its relationship with its site, one of the finest Picturesque compositions of its date in Britain.",
   "Gradd I, rhestrwyd 27 Hydref 1950; tua milltir a chwarter i’r gorllewin o Abergele, yn erbyn llethr coediog mewn modd dramatig; "
   "lluniodd C. A. Busby gynllun castellog yn 1814, ond rhoddodd y perchennog Lloyd Bamford Hesketh ef heibio er mwyn ei gynlluniau "
   "ei hun; ymgynghorwyd â Thomas Rickman o 1816 a lluniodd gynllun llawn yn 1817; gosodwyd y garreg sylfaen yn 1819; ffenestri "
   "Perpendicwlar haearn bwrw o ffowndri John Cragg ar Lannau Merswy, lle bu Rickman yn gweithio ar ei eglwysi haearn yn Lerpwl; "
   "rhan o’r wyneb dwyreiniol a’r cwrt uchaf gan Henry Kennedy (1840au a 1850au); newidiadau gan C. E. Elcock tua 1914 i’r Arglwydd "
   "a’r Arglwyddes Dundonald (priododd wyres Hesketh â 12fed Iarll Dundonald); gwydr lliw, bron y cyfan wedi’i golli, gan George Lyon "
   "(tua 1837), J. Alexander Forrest (tua 1846), Ward & Nixon a Ward & Hughes; calchfaen llwyd lleol a llechi, a’r rhan fwyaf o’r "
   "ffenestri o haearn bwrw; Tŵr Hesketh 30 metr; tyrau wedi’u gosod ar hap er mwyn yr olygfa, llawer ohonynt yn gregyn, deunaw i "
   "gyd; dywedir bod y blaen gyda’i derasau dros 1,300 metr o hyd; prif floc ar ffurf U wedi’i osod yn y llethr, tri llawr uwchben "
   "islawr yn y blaen ac un yn y cefn, o gwmpas cwrt bychan; iard stablau o gwmpas pedrongl; simnai yn y neuadd fynediad o 1914 yn "
   "dynwared gwaith dechrau’r ail ganrif ar bymtheg; grisiau mawr o 52 gris mewn tair rhes, sydd wedi colli eu dado marmor a’u "
   "canllaw haearn gyr; ystafell fwyta yn null trwm diwedd yr ail ganrif ar bymtheg (1914) â ffenestr fae a nenfwd crwm â garlantau "
   "plastr; dioddefodd y tu mewn yn fawr gan esgeulustod a fandaliaeth; Gradd I fel plasty castellog Rhamantaidd godidog ar raddfa "
   "fawr, pwysig am ei berthynas â’i safle, un o gyfansoddiadau Darluniaidd gorau ei gyfnod ym Mhrydain.",
   _LB + "231")
_s("cb13-cadw-tanyrogof", "Cadw, listed building 232", "Cadw, adeilad rhestredig 232",
   "Tan-yr-Ogof Lodge including adjoining walls and towers (full report)", *_CADW,
   "Grade II*; a castellated gate lodge, one of a series for Gwrych Castle, begun for Lloyd Bamford Hesketh about 1819; Gwrych "
   "‘ranks as one of the most important castellated houses of the Picturesque in Britain’, designed together by the client and "
   "Thomas Rickman; Hesketh was still producing designs in the 1850s, though the main work was complete by 1822; the walls belong "
   "to three or more campaigns, and many lesser turrets were still being added well into the second half of the nineteenth "
   "century; a medieval-style gateway with flanking drum towers; in the embrasures of the battlements are recessed sandstone "
   "tablets commemorating events at this strategic site: the battle between Harold II and Gruffudd ap Llywelyn; the routing of "
   "Hugh Lupus on his way to invade Anglesey; the repulse of Henry II by Owain Gwynedd; and the betrayal of Richard II by Henry "
   "Percy, Earl of Northumberland.",
   "Gradd II*; porthordy castellog, un o gyfres i Gastell Gwrych, a ddechreuwyd i Lloyd Bamford Hesketh tua 1819; mae Gwrych ‘ymhlith "
   "tai castellog pwysicaf y mudiad Darluniaidd ym Mhrydain’, a gynlluniwyd ar y cyd gan y perchennog a Thomas Rickman; roedd Hesketh "
   "yn dal i lunio cynlluniau yn yr 1850au, er bod y prif waith wedi’i orffen erbyn 1822; perthyn y muriau i dair ymgyrch neu fwy, ac "
   "ychwanegid tyredau llai ymhell i ail hanner y bedwaredd ganrif ar bymtheg; porth ar ddull canoloesol â thyrau crwn bob ochr; ym "
   "mylchau’r murfylchau mae llechau tywodfaen yn coffáu digwyddiadau ar y safle strategol hwn: y frwydr rhwng Harold II a Gruffudd "
   "ap Llywelyn; chwalu Hugh Lupus ar ei ffordd i oresgyn Môn; gyrru Harri II yn ôl gan Owain Gwynedd; a bradychu Rhisiart II gan "
   "Henry Percy, Iarll Northumberland.",
   _LB + "232")
_s("cb13-cadw-kingslodge", "Cadw, listed building 233", "Cadw, adeilad rhestredig 233",
   "King’s Lodge, also known as Abergele Lodge (full report)", *_CADW,
   "Grade II*; Gwrych Castle was created from 1816 by Lloyd Bamford Hesketh with Thomas Rickman, ‘best known for his writings on "
   "Gothic architecture’; the boundary wall with its lodges and gates probably followed the main building’s completion about 1822, "
   "with work continuing until about 1850; twin drum towers ‘in the manner of the Edwardian castles of North Wales’, with the "
   "family arms over the outer gate; a conspicuous landmark and the main entrance to the park.",
   "Gradd II*; crëwyd Castell Gwrych o 1816 gan Lloyd Bamford Hesketh gyda Thomas Rickman, sy’n fwyaf adnabyddus am ei ysgrifau ar "
   "bensaernïaeth Gothig; dilynodd y mur terfyn a’i borthordai a’i byrth gwblhau’r prif adeilad tua 1822, a pharhaodd y gwaith hyd "
   "tua 1850; tyrau crwn deuol ‘yn null cestyll Edwardaidd Gogledd Cymru’, ac arfau’r teulu uwchben y porth allanol; tirnod amlwg a "
   "phrif fynedfa’r parc.",
   _LB + "233")
_s("cb13-halliwell", "Halliwell, Family Excursions", "Halliwell, Family Excursions",
   "Notes of Family Excursions in North Wales, pp. 57–60: west of Abergele", *_HAL,
   "West of Abergele, high above the road past ‘the large modern castellated mansion called Gwrych Castle’, is the cavern of Cefn "
   "Ogo, its entrance compared to ‘the portal of a noble cathedral’; Thomas Johnson the botanist visited in 1639 and called the "
   "hill Garth Gogo; the hills had been much changed in fifty years by plantations of trees, though a handbook of 1793 said Gwrych’s "
   "‘bleak situation calls aloud for plantations’; the ridge of Penmaen Rhos, about a mile from Llysfaen, where Halliwell thought "
   "the contemporary Anglo-Norman narrative shows Richard II was taken after leaving Conwy, Northumberland having drawn up his men "
   "‘under the rough and lofty cliffs of a rock’.",
   "I’r gorllewin o Abergele, yn uchel uwchben y ffordd heibio i ‘blasty castellog mawr diweddar o’r enw Castell Gwrych’, mae ogof "
   "Cefn Ogo, a’i mynedfa wedi’i chymharu â ‘phorth eglwys gadeiriol urddasol’; ymwelodd Thomas Johnson y botanegydd yn 1639 a galw’r "
   "bryn yn Garth Gogo; newidiwyd y bryniau’n fawr mewn hanner canrif gan blanhigfeydd coed, er i lawlyfr o 1793 ddweud bod ‘safle "
   "llwm’ Gwrych yn galw am goed; cefnen Penmaen Rhos, tua milltir o Lysfaen, lle tybiai Halliwell fod yr hanes Eingl-Normanaidd "
   "cyfoes yn dangos i Risiart II gael ei ddal wedi gadael Conwy, a Northumberland wedi gosod ei wŷr ‘dan glogwyni garw ac uchel "
   "craig’.",
   _AO + "notesoffamilyexc00halliala")

LONG["caergwrle-castle"] = dict(
    en=[
        "Caergwrle Castle stands on a rock above the River Alyn, where the hills of Flintshire open out towards Cheshire. Its walls are broken now, but it holds a proud place in the story of Wales. It was built between 1278 and 1282 by Dafydd ap Gruffudd, brother of Llywelyn ap Gruffudd, and it was the last castle raised by a native Welsh prince.[[cite:g24-cadw-caergwrle,f20b-gatehouse-caergwrle]] From here, on the eve of Palm Sunday 1282, Dafydd struck the first blow of the last war for the freedom of Gwynedd.[[cite:g24-cadw-caergwrle,t3pb-lloyd2-hawarden]]",
        "|| Stands | On a rock above the River Alyn at Caergwrle, in the parish of Hope, Flintshire[[cite:t3a-lewis-hope,cb13-pennant-caergwrle]]",
        "|| Built | Between 1278 and 1282, by Dafydd ap Gruffudd[[cite:g24-cadw-caergwrle]]",
        "|| Plan | An irregular inner ward with long D-shaped towers to the north and south-east[[cite:f20b-gatehouse-caergwrle]]",
        "|| In ruins | By 1335[[cite:g24-cadw-caergwrle,g24-bbc-caergwrle]]",
        "|| In the care of | Cadw, open all year[[cite:g24-cadw-caergwrle]]",
        "## A Rock Above the Alyn",
        "Thomas Pennant came here in the 1770s and found the castle on the summit of a great rock, sheer on one side and steep on the others. Some of the walls and part of a round tower still stood, and very deep ditches had been cut through the rock wherever an enemy could come close.[[cite:cb13-pennant-caergwrle]] Beside the castle, on the north-east, he saw a wide level space ringed by a bank of earth and stones and a ditch, and he thought the Britons had held the hill long before any castle stood there. Across the valley was Caer Estyn, an old camp with a single bank and ditch, and Pennant believed that the two had guarded the way into Wales together.[[cite:cb13-pennant-caergwrle,t3a-lewis-hope]]",
        "It is easy to see why. Below the rock the valley almost closes, leaving room only for the Alyn to wind through its wooded dingles until it reaches the open country by Gresford church.[[cite:cb13-pennant-caergwrle]] The village of Hope lies less than a mile away across the river, and Wat’s Dyke runs along its eastern edge.[[cite:t3a-cpat-hope]] Whoever held this gap held one of the doors between England and the hills of north-east Wales.",
        "## The Bowl From the Field Below",
        "The oldest treasure of Caergwrle came out of the ground beneath the castle. In 1823 a workman digging a drain in a boggy field near the Alyn turned up a broken bowl of shale, tin and gold.[[cite:g24-museum-caergwrle-bowl,g24-museum-caergwrle-reconserve]] It is a rare picture of a ship from the Bronze Age. The gold shows shields, or perhaps sun-discs, with oars and waves, and there are watchful eyes on the prow and the stern.[[cite:g24-museum-caergwrle-bowl]]",
        "The bowl was given to the National Museum in 1912. Staff of the British Museum first restored it, mostly in wax, and when that repair grew unstable it was taken apart and mended again for the ‘Origins’ gallery in Cardiff.[[cite:g24-museum-caergwrle-reconserve,g24-museum-caergwrle-bowl]] About half of the bowl survives. It is thought to have been an offering, and nothing quite like it has been found anywhere else.[[cite:g24-museum-caergwrle-bowl,g24-museum-caergwrle-reconserve]]",
        "## The Romans at Caergwrle",
        "The Romans came here too. J. E. Lloyd counted Caergwrle among four Roman forts in the land of the Ordovices, the land that later became Powys. It was an outpost of Deva, the legionary fortress at Chester, and the tiles found on the spot show that it was built by men of the Twentieth Legion.[[cite:cb13-lloyd-caergwrle-roman]] Ore seems to have been smelted here, and the remains dug up at Bryn Iorcyn, a little to the south, suggest a busy settlement.[[cite:cb13-lloyd-caergwrle-roman]]",
        "In 1606, in Camden’s time, a hypocaust was found near the castle, cut out of the living rock. It had a brick floor and a roof of polished tiles on brick pillars, and some of the tiles were stamped LEGIO XX.[[cite:cb13-pennant-caergwrle,t3a-lewis-hope]] Pennant also heard of great beds of iron cinders near Caer Estyn, and he traced a Roman road from the village towards Mold.[[cite:cb13-pennant-caergwrle]]",
        "## Hope and Its Old Church",
        "Pennant wrote that in the old division of Wales the district belonged to the Cantref y Rhiw. Later the English counted it in their hundred of Exestan and joined it to the county of Chester. In Domesday Book Hope was held by one Gislebert, and before him by Edwin, a free man.[[cite:cb13-pennant-caergwrle]] In the time of Owain Gwynedd the Welsh had it back, and Pennant found that it was then part of the lands of Gruffudd Maelor of Powys.[[cite:cb13-pennant-caergwrle]]",
        "The parish church of St Cynfarch at Hope is an early medieval foundation, with early inscribed stones built into its walls, and in 1291 it was a mother church. The village’s Welsh name is written Hob in 1580 and yr Hob in 1590.[[cite:t3a-cpat-hope]] Church and castle have looked at each other across the Alyn ever since.",
        "## Dafydd ap Gruffudd, Lord of Hope",
        "Caergwrle belongs above all to one man. Dafydd ap Gruffudd was the younger brother of Llywelyn ap Gruffudd, Prince of Wales.[[cite:g07-dwb-dafyddg]] After the war of 1277 and the peace that followed, Dafydd was given two of the Four Cantrefs of the Middle Country, Rhufoniog and Dyffryn Clwyd, with the lordship of Hope. With them came the hand of Elizabeth, daughter of the Earl of Derby.[[cite:cb13-lloyd-1277]] John Morris, reading the royal rolls, found that Denbigh and Hope were Dafydd’s two castles.[[cite:cb13-morris-dafydd]]",
        "Cadw records that the land at Caergwrle had been taken from Powys and given to Dafydd by Edward I.[[cite:g24-cadw-caergwrle,f20b-gatehouse-caergwrle]] So the rock above the Alyn, once in the hands of the princes of Powys, came to a prince of the line of Gwynedd.",
        "## The Last Castle of a Welsh Prince",
        "Dafydd began to build on the rock in about 1278.[[cite:f20b-gatehouse-caergwrle,g24-cadw-caergwrle]] Coflein, the national record of the historic places of Wales, calls it the last native Welsh stone-built castle.[[cite:f20b-gatehouse-caergwrle]] By Pennant’s day what was left was small: an oblong plan with few towers. He could not trace the founder, but its shape, and its likeness to castles whose builders he knew, made him sure that it was ‘one of the few Welsh fortresses that we have to boast of’, the work of his own countrymen.[[cite:cb13-pennant-caergwrle]] The records have since borne him out.[[cite:g24-cadw-caergwrle]]",
        "The inner ward has an irregular plan. Its curtain wall is of local rubble faced with squared stone, and long D-shaped towers jutted out from it to the north and to the south-east.[[cite:f20b-gatehouse-caergwrle]] The D-shaped tower is one of the marks of a castle of the Welsh princes; Cadw calls it characteristically Welsh.[[cite:g04-cadw-ewloe]] Beside the north tower, inside the thickness of the wall, are traces of a spiral stair and a latrine. On the north and east a ditch was cut into the rock, with a bank on its far side, and in the south-east corner stands a bread oven of the thirteenth century, about four metres square.[[cite:f20b-gatehouse-caergwrle]]",
        "From the walls the view runs far over Cheshire.[[cite:g24-bbc-caergwrle]] This was a castle on the very edge of Dafydd’s lands, looking towards England and towards Chester, where the king’s justiciar sat in judgement over the borderland.[[cite:b3g-morris-1282a]]",
        "## Dafydd’s Grievances",
        "Dafydd soon found that the king’s peace did not give him what he had hoped. Morris wrote that he had been given lands, but not the principality of Eryri or Anglesey, and that he was treated as a vassal of the English crown. He was made to appear before the Justiciar of Chester to prove his title to his own lands, and an inquiry was held in January and February 1282. Even Morris judged it unwise of Edward not to satisfy him.[[cite:b3g-morris-1282a]]",
        "Dafydd set down his wrongs himself, and the list survives. He had been summoned to answer at Chester for his villages of Hope and Estyn, though by the peace he had only to answer by the laws of Wales. The justice of Chester cut down his wood of Llewenni and sold the timber into Ireland. And at court he was warned that, as soon as Reginald de Grey came back, he would be seized, his woods cut down and his children taken as pledges.[[cite:dy-will-dafydd]] So, in his own words, ‘fearing his owne life and his children’s’, he began to defend himself and his people.[[cite:dy-will-dafydd]] Pennant read the same story: the justiciar cut down Dafydd’s woods about Hope and tried to take away his rights.[[cite:cb13-pennant-caergwrle]]",
        "## Palm Sunday, 1282",
        "On the night of 21 March 1282, the eve of Palm Sunday, Dafydd swooped down on Hawarden in an attack nobody expected. The garrison was overpowered and Roger de Clifford, the king’s man there, was taken.[[cite:b3g-morris-1282a,t3pb-lloyd2-hawarden]] Cadw counts Caergwrle as the base for that attack, which began Edward’s second Welsh war.[[cite:g24-cadw-caergwrle]]",
        "Lloyd wrote that it was Dafydd, deeply dissatisfied with the state of affairs in his lordships of Denbigh and Hope, who first threw down the gage of battle. In the week that followed, by plans no doubt made beforehand, the princes of the south attacked the royal castles of Aberystwyth, Llandovery and Carreg Cennen.[[cite:t3pb-lloyd2-hawarden]] Dafydd himself rode south and, with Gruffudd and Llywelyn, the sons of Rhys Fychan, took Llandovery and Carreg Cennen on 26 March. Morris admired this dash from north to south and back again: Edward never knew where the next blow would fall.[[cite:b3g-morris-1282a]] When Llywelyn made common cause with them, the whole country was aflame.[[cite:t3pb-lloyd2-hawarden]]",
        "-> battle-hawarden.html | The taking of Hawarden, 1282",
        "-> place-hawarden-old-castle.html | Hawarden Old Castle",
        "## Hope Given Up, Not Lost",
        "Edward gathered his army round Chester in the spring. His plan was to march along the coast to Flint and Rhuddlan, but first Dafydd’s forces had to be held in check, for their base was at Denbigh, with outposts at Dinas Brân, Hope and Hawarden. Reginald de Grey was sent to work his way westwards up the Dee.[[cite:cb13-morris-dafydd]]",
        "Dafydd would not be caught in a castle as in a trap. Morris tells how he fell back at once from Hope, but not before he had partly dismantled the fortress and stopped up the wells, so that the English had to wait while they rebuilt it.[[cite:cb13-morris-dafydd]] It was the same wise plan that the Welsh followed in the south that spring, when they destroyed the castles they took rather than be shut up in them.[[cite:b3g-morris-1282a]]",
        "On 16 June Grey took possession. He made Hugh de Pulford constable of Hope, with thirty-six horsemen, thirty crossbowmen and 2,600 longbowmen, to beat off the attacks of Dafydd’s men from the hills while the castle was repaired.[[cite:cb13-morris-dafydd]] Great gangs of workmen were brought from the northern and midland counties of England: 430 woodmen at first and 300 more in July, 340 carpenters and forty masons. Through July and August they threw down an unsafe tower and cleared out the wells.[[cite:fl2-morris-1282c,cb13-morris-dafydd]] Edward even planned a new town around the castle.[[cite:g24-bbc-caergwrle]]",
        "Hope became the forward base for the English push inland, and Dafydd probably left Hawarden in July.[[cite:cb13-morris-dafydd]] At the end of June Richard de Grey, with six lances, occupied a castle which Morris thought was most likely Ewloe, the castle of the princes in the woods to the north.[[cite:fl2-morris-1282c]]",
        "-> place-ewloe.html | Ewloe Castle, the princes’ castle in the wood",
        "## Queen Eleanor’s Hope",
        "As soon as the castle was in his hands, Pennant wrote, Edward gave it with everything that belonged to it to his queen, Eleanor, and from her the place came to be called Queen Hope. The queen stayed here on her way to Caernarfon.[[cite:cb13-pennant-caergwrle]] Morris found the grant in the records too: when the war was over, Hope was given to Queen Eleanor, while Denbigh went to the Earl of Lincoln and Ruthin to Grey.[[cite:cb13-morris-eleanor]]",
        "Either then or soon after, the castle was burnt by an accidental fire.[[cite:cb13-pennant-caergwrle]] Coflein records that it was damaged by fire after the grant to the queen in 1283, and that it seems to have been little used afterwards.[[cite:f20b-gatehouse-caergwrle]] Cadw thinks the castle was probably never finished. It was abandoned after the fire, and by 1335 it was in ruins.[[cite:g24-cadw-caergwrle]]",
        "The Crown did not quite forget it. In 1307, the first year of Edward II, the castle and manor were granted to John de Cromwell on condition that he repaired the castle, which was then ruinous, and in 1317 he was told to raise fifty foot soldiers from his lands here for the wars in Scotland.[[cite:cb13-pennant-caergwrle]]",
        "## Dafydd, Prince of Wales",
        "Dafydd’s war did not end at Hope. When Llywelyn fell beside the River Irfon in the land of Builth on 11 December 1282, Dafydd carried on the fight.[[cite:t3pb-lloyd2-hawarden,g07-dwb-dafyddg]] The Dictionary of Welsh Biography says that he played a prominent and not unheroic part in the war, and that he held out until the following June. A month before he was betrayed he was still writing letters as Prince of Wales from his mountain stronghold of Dolbadarn.[[cite:g07-dwb-dafyddg]]",
        "In June 1283 he was taken, with his two sons, his wife and his daughters. After Michaelmas he was put to death at Shrewsbury, and his head was carried to London.[[cite:dw-ac-1283,g07-dwb-dafyddg]] He was the last prince of Gwynedd to stand against the English king, and the castle on the rock at Caergwrle was the last that any native prince of Wales built.[[cite:g24-cadw-caergwrle]]",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, Prince of Wales",
        "-> event-dafydd-fights-on.html | Dafydd fights on, 1283",
        "## The Borough of Hope",
        "A small town lived on beneath the ruined castle. In 1351 Edward the Black Prince, at Chester, gave a charter that made the constable of the castle of Caergwrle, or Hope, the mayor of the borough. From the reign of Henry VIII it joined Flint, Caerwys, Overton and Rhuddlan in sending a member to Parliament.[[cite:t3a-lewis-hope]]",
        "The lordship passed through great hands. Richard II granted Hope and Hopedale to John Holland, Earl of Huntingdon, in 1388. On 1 January 1401 Henry IV granted the manor to Sir John Stanley, and in 1484 Richard III gave Hope to the second Lord Stanley. The Stanleys, later Earls of Derby, still held it in Pennant’s day.[[cite:cb13-pennant-caergwrle]]",
        "When John Leland rode this way in the reign of Henry VIII, he called the district ‘Hope, alias Quene Hope lordship’, belonging chiefly to the king. The town, he said, had decayed, though it was once a borough with privileges, ‘and is caullid yn Walsch Cairgorles. Ther stonde yet greate walles of a castel set on hylle, wher be diggid good mille stonis’.[[cite:cb13-leland-hope]] Even in ruin the rock was still giving the valley its millstones.",
        "Samuel Lewis described the parish of Hope in 1849 with nearly three thousand people (from the census of 1841) living in Hope, Caergwrle, Cefn-y-bedd and Pen-y-mynydd. Fairs were held four times a year, and the lime-works at the Frith employed thirty to forty men.[[cite:t3a-lewis-hope]]",
        "## Caergwrle Today",
        "Today Castell Caergwrle is one of the newest sites in Cadw’s care, and it is open all year. Cadw uses its Welsh name in English as well.[[cite:g24-cadw-caergwrle,g24-cadw-names]] A short climb from the village brings you to the broken towers, and from the top the view runs far over Cheshire, just as it did for Dafydd.[[cite:g24-bbc-caergwrle]] Below, the Alyn still winds through the narrow gap that the castle was built to guard.[[cite:cb13-pennant-caergwrle]]",
        "The village has known other friends of Wales. The young Emrys ap Iwan, who became one of the great champions of Cymraeg, had charge of an English church at Caergwrle for three months after his years at Bala.[[cite:n0212b-dwb-emrys]]",
        "-> person-emrys-ap-iwan.html | Emrys ap Iwan",
        "## More to Read",
        "-> town-caergwrle.html | Caergwrle and Hope",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> place-flint-castle.html | Flint Castle",
        "-> place-dinasbran.html | Dinas Brân",
    ],
    cy=[
        "Saif Castell Caergwrle ar graig uwchben afon Alun, lle mae bryniau Sir y Fflint yn agor tua Swydd Gaer. Mae ei furiau’n ddrylliedig bellach, ond mae ganddo le balch yn hanes Cymru. Fe’i codwyd rhwng 1278 ac 1282 gan Ddafydd ap Gruffudd, brawd Llywelyn ap Gruffudd, a hwn oedd y castell olaf a godwyd gan un o dywysogion brodorol Cymru.[[cite:g24-cadw-caergwrle,f20b-gatehouse-caergwrle]] Oddi yma, ar noswyl Sul y Blodau 1282, y trawodd Dafydd ergyd gyntaf y rhyfel olaf dros ryddid Gwynedd.[[cite:g24-cadw-caergwrle,t3pb-lloyd2-hawarden]]",
        "|| Saif | Ar graig uwchben afon Alun yng Nghaergwrle, ym mhlwyf yr Hob, Sir y Fflint[[cite:t3a-lewis-hope,cb13-pennant-caergwrle]]",
        "|| Codwyd | Rhwng 1278 ac 1282, gan Ddafydd ap Gruffudd[[cite:g24-cadw-caergwrle]]",
        "|| Cynllun | Ward fewnol afreolaidd â thyrau hir siâp D i’r gogledd ac i’r de-ddwyrain[[cite:f20b-gatehouse-caergwrle]]",
        "|| Yn adfail | Erbyn 1335[[cite:g24-cadw-caergwrle,g24-bbc-caergwrle]]",
        "|| Yng ngofal | Cadw, ar agor drwy’r flwyddyn[[cite:g24-cadw-caergwrle]]",
        "## Craig uwchben Alun",
        "Daeth Thomas Pennant yma yn yr 1770au a chael y castell ar ben craig fawr, yn serth fel wal ar un ochr ac yn llethrog ar y lleill. Safai rhai o’r muriau a rhan o dŵr crwn o hyd, ac roedd ffosydd dwfn iawn wedi’u torri drwy’r graig lle bynnag y gallai gelyn ddod yn agos.[[cite:cb13-pennant-caergwrle]] Wrth ymyl y castell, i’r gogledd-ddwyrain, gwelodd lecyn gwastad eang a chlawdd o bridd a cherrig a ffos o’i gwmpas, a thybiai fod y Brythoniaid wedi dal y bryn ymhell cyn bod castell yno. Dros y cwm roedd Caer Estyn, hen wersyll ag un clawdd ac un ffos, a chredai Pennant fod y ddwy wedi gwarchod y ffordd i mewn i Gymru gyda’i gilydd.[[cite:cb13-pennant-caergwrle,t3a-lewis-hope]]",
        "Mae’n hawdd gweld pam. O dan y graig mae’r dyffryn bron â chau, gan adael lle yn unig i Alun ymdroelli drwy ei phantiau coediog nes cyrraedd y wlad agored ger eglwys Gresffordd.[[cite:cb13-pennant-caergwrle]] Mae pentref yr Hob lai na milltir i ffwrdd dros yr afon, ac mae Clawdd Wat yn rhedeg ar hyd ei ochr ddwyreiniol.[[cite:t3a-cpat-hope]] Pwy bynnag a ddaliai’r bwlch hwn, daliai un o’r drysau rhwng Lloegr a bryniau gogledd-ddwyrain Cymru.",
        "## Y fowlen o’r cae islaw",
        "Daeth trysor hynaf Caergwrle o’r ddaear o dan y castell. Yn 1823 trodd gweithiwr a oedd yn cloddio draen mewn cae gwlyb ger Alun fowlen doredig o siâl, alcam ac aur.[[cite:g24-museum-caergwrle-bowl,g24-museum-caergwrle-reconserve]] Mae’n ddarlun prin o long o Oes yr Efydd. Mae’r aur yn dangos tarianau, neu heulddisgiau efallai, gyda rhwyfau a thonnau, ac mae llygaid gwyliadwrus ar y pen blaen ac ar y starn.[[cite:g24-museum-caergwrle-bowl]]",
        "Rhoddwyd y fowlen i’r Amgueddfa Genedlaethol yn 1912. Adferwyd hi gyntaf gan staff yr Amgueddfa Brydeinig, mewn cwyr gan mwyaf, a phan aeth yr atgyweiriad hwnnw’n ansefydlog tynnwyd hi’n ddarnau a’i thrwsio eto ar gyfer oriel ‘Gwreiddiau’ yng Nghaerdydd.[[cite:g24-museum-caergwrle-reconserve,g24-museum-caergwrle-bowl]] Mae tua hanner y fowlen wedi goroesi. Credir mai offrwm ydoedd, ac ni chafwyd dim tebyg iddi yn unman arall.[[cite:g24-museum-caergwrle-bowl,g24-museum-caergwrle-reconserve]]",
        "## Y Rhufeiniaid yng Nghaergwrle",
        "Daeth y Rhufeiniaid yma hefyd. Cyfrifodd J. E. Lloyd Gaergwrle ymhlith pedair caer Rufeinig yng ngwlad yr Ordoficiaid, y wlad a aeth yn Bowys yn ddiweddarach. Allbost i Deva, y gaer lengol yng Nghaer, ydoedd, a dengys y teils a gafwyd yno mai gwŷr yr Ugeinfed Leng a’i cododd.[[cite:cb13-lloyd-caergwrle-roman]] Mae’n ymddangos y toddid mwyn yma, ac mae’r olion a gloddiwyd ym Mryn Iorcyn, ychydig i’r de, yn awgrymu anheddiad prysur.[[cite:cb13-lloyd-caergwrle-roman]]",
        "Yn 1606, yn amser Camden, cafwyd hypocawst ger y castell, wedi’i naddu o’r graig fyw. Roedd ganddo lawr o frics a tho o deils llyfn ar bileri brics, ac roedd y geiriau LEGIO XX ar rai o’r teils.[[cite:cb13-pennant-caergwrle,t3a-lewis-hope]] Clywodd Pennant hefyd am welyau mawr o golsion haearn ger Caer Estyn, a dilynodd ffordd Rufeinig o’r pentref tua’r Wyddgrug.[[cite:cb13-pennant-caergwrle]]",
        "## Yr Hob a’i hen eglwys",
        "Ysgrifennodd Pennant fod y fro, yn hen raniad Cymru, yn perthyn i Gantref y Rhiw. Yn ddiweddarach cyfrifodd y Saeson hi yn eu cantref Exestan a’i chysylltu â sir Gaer. Yn Llyfr Domesday daliai un Gislebert yr Hob, ac Edwin, gŵr rhydd, o’i flaen.[[cite:cb13-pennant-caergwrle]] Yn amser Owain Gwynedd roedd y Cymry wedi’i hennill yn ôl, a chafodd Pennant ei bod bryd hynny’n rhan o diroedd Gruffudd Maelor o Bowys.[[cite:cb13-pennant-caergwrle]]",
        "Mae eglwys blwyf Sant Cynfarch yn yr Hob yn sefydliad o’r Oesoedd Canol cynnar, â meini arysgrifedig cynnar wedi’u codi yn ei muriau, ac yn 1291 roedd yn fam-eglwys. Ysgrifennir enw Cymraeg y pentref yn Hob yn 1580 ac yr Hob yn 1590.[[cite:t3a-cpat-hope]] Mae’r eglwys a’r castell wedi edrych ar ei gilydd dros Alun byth ers hynny.",
        "## Dafydd ap Gruffudd, arglwydd yr Hob",
        "I un gŵr y perthyn Caergwrle yn fwy na neb. Dafydd ap Gruffudd oedd brawd iau Llywelyn ap Gruffudd, Tywysog Cymru.[[cite:g07-dwb-dafyddg]] Wedi rhyfel 1277 a’r heddwch a’i dilynodd, rhoddwyd i Ddafydd ddau o Bedwar Cantref y Berfeddwlad, Rhufoniog a Dyffryn Clwyd, ynghyd ag arglwyddiaeth yr Hob. Gyda hwy daeth llaw Elizabeth, merch Iarll Derby.[[cite:cb13-lloyd-1277]] Wrth ddarllen rholiau’r brenin, cafodd John Morris mai Dinbych a’r Hob oedd dau gastell Dafydd.[[cite:cb13-morris-dafydd]]",
        "Mae Cadw yn cofnodi bod y tir yng Nghaergwrle wedi’i gymryd o Bowys a’i roi i Ddafydd gan Edward I.[[cite:g24-cadw-caergwrle,f20b-gatehouse-caergwrle]] Felly daeth y graig uwchben Alun, a fu unwaith yn nwylo tywysogion Powys, i dywysog o linach Gwynedd.",
        "## Castell olaf tywysog o Gymro",
        "Dechreuodd Dafydd godi ar y graig tua 1278.[[cite:f20b-gatehouse-caergwrle,g24-cadw-caergwrle]] Geilw Coflein, cofnod cenedlaethol lleoedd hanesyddol Cymru, ef yn gastell carreg olaf y Cymry brodorol.[[cite:f20b-gatehouse-caergwrle]] Erbyn dydd Pennant ychydig oedd ar ôl: cynllun hirgul ag ychydig dyrau. Ni allai olrhain y sylfaenydd, ond gwnaeth ei siâp, a’i debygrwydd i gestyll yr adwaenai eu hadeiladwyr, ef yn sicr mai ‘un o’r ychydig gaerau Cymreig y gallwn ymffrostio ynddynt’ ydoedd, gwaith ei gydwladwyr ei hun.[[cite:cb13-pennant-caergwrle]] Mae’r cofnodion wedi profi ei fod yn iawn.[[cite:g24-cadw-caergwrle]]",
        "Mae cynllun y ward fewnol yn afreolaidd. Mae ei llenfur o rwbel lleol wedi’i wynebu â cherrig sgwâr, ac roedd tyrau hir siâp D yn ymwthio ohono i’r gogledd ac i’r de-ddwyrain.[[cite:f20b-gatehouse-caergwrle]] Mae’r tŵr siâp D yn un o nodau castell tywysogion Cymru; mae Cadw yn ei alw’n nodweddiadol Gymreig.[[cite:g04-cadw-ewloe]] Wrth ymyl y tŵr gogleddol, yn nhrwch y mur, mae olion grisiau tro a geudy. Ar y gogledd a’r dwyrain torrwyd ffos yn y graig, â chlawdd yr ochr draw iddi, ac yn y gornel dde-ddwyreiniol saif popty bara o’r drydedd ganrif ar ddeg, tua phedwar metr sgwâr.[[cite:f20b-gatehouse-caergwrle]]",
        "O’r muriau mae’r olygfa’n ymestyn ymhell dros Swydd Gaer.[[cite:g24-bbc-caergwrle]] Castell ar union ymyl tiroedd Dafydd oedd hwn, yn edrych tua Lloegr a thua Chaer, lle eisteddai ustus y brenin i farnu’r gororau.[[cite:b3g-morris-1282a]]",
        "## Cwynion Dafydd",
        "Buan y cafodd Dafydd nad oedd heddwch y brenin yn rhoi iddo’r hyn a obeithiai. Ysgrifennodd Morris iddo gael tiroedd, ond nid tywysogaeth Eryri na Môn, a’i fod yn cael ei drin fel deiliad i goron Lloegr. Gorfodwyd ef i ymddangos gerbron Ustus Caer i brofi ei hawl i’w diroedd ei hun, a chynhaliwyd ymchwiliad yn Ionawr a Chwefror 1282. Barnai hyd yn oed Morris mai annoeth fu i Edward beidio â’i fodloni.[[cite:b3g-morris-1282a]]",
        "Gosododd Dafydd ei gamweddau ar bapur ei hun, ac mae’r rhestr wedi goroesi. Fe’i gwysiwyd i ateb yng Nghaer dros ei drefi yn yr Hob ac Estyn, er nad oedd rhaid iddo, yn ôl yr heddwch, ateb ond yn ôl cyfraith Cymru. Torrodd ustus Caer ei goed yn Lleweni a gwerthu’r pren i Iwerddon. Ac yn y llys rhybuddiwyd ef, cyn gynted ag y dôi Reginald de Grey yn ôl, y câi ei ddal, ei goed eu torri a’i blant eu cymryd yn wystlon.[[cite:dy-will-dafydd]] Felly, yn ei eiriau ei hun, ‘gan ofni am ei fywyd ei hun a bywydau ei blant’, dechreuodd amddiffyn ei hun a’i bobl.[[cite:dy-will-dafydd]] Darllenodd Pennant yr un hanes: torrodd yr ustus goed Dafydd o gwmpas yr Hob a cheisio dwyn ei hawliau.[[cite:cb13-pennant-caergwrle]]",
        "## Sul y Blodau, 1282",
        "Ar noson 21 Mawrth 1282, noswyl Sul y Blodau, disgynnodd Dafydd ar Benarlâg mewn ymosodiad nad oedd neb yn ei ddisgwyl. Trechwyd y garsiwn a daliwyd Roger de Clifford, gŵr y brenin yno.[[cite:b3g-morris-1282a,t3pb-lloyd2-hawarden]] Mae Cadw yn cyfrif Caergwrle yn ganolfan i’r ymosodiad hwnnw, a ddechreuodd ail ryfel Edward yng Nghymru.[[cite:g24-cadw-caergwrle]]",
        "Ysgrifennodd Lloyd mai Dafydd, yn anfodlon iawn ar y sefyllfa yn ei arglwyddiaethau yn Ninbych a’r Hob, a daflodd her y frwydr gyntaf. Yn yr wythnos a ddilynodd, drwy gynlluniau a wnaed ymlaen llaw yn ddiau, ymosododd tywysogion y de ar gestyll y brenin yn Aberystwyth, Llanymddyfri a Charreg Cennen.[[cite:t3pb-lloyd2-hawarden]] Marchogodd Dafydd ei hun tua’r de a, gyda Gruffudd a Llywelyn, meibion Rhys Fychan, cipiodd Lanymddyfri a Charreg Cennen ar 26 Mawrth. Edmygai Morris y rhuthr hwn o’r gogledd i’r de ac yn ôl: ni wyddai Edward fyth ble y disgynnai’r ergyd nesaf.[[cite:b3g-morris-1282a]] Pan ymunodd Llywelyn â hwy, roedd y wlad gyfan ar dân.[[cite:t3pb-lloyd2-hawarden]]",
        "-> battle-hawarden.html | Cipio Penarlâg, 1282",
        "-> place-hawarden-old-castle.html | Hen Gastell Penarlâg",
        "## Ildio’r Hob, nid ei golli",
        "Casglodd Edward ei fyddin o gwmpas Caer yn y gwanwyn. Ei gynllun oedd gorymdeithio ar hyd yr arfordir i’r Fflint a Rhuddlan, ond yn gyntaf rhaid oedd atal lluoedd Dafydd, oherwydd roedd eu canolfan yn Ninbych a’u hallbyst yn Ninas Brân, yr Hob a Phenarlâg. Anfonwyd Reginald de Grey i weithio’i ffordd tua’r gorllewin i fyny Dyfrdwy.[[cite:cb13-morris-dafydd]]",
        "Ni fynnai Dafydd gael ei ddal mewn castell fel mewn magl. Mae Morris yn adrodd iddo gilio ar unwaith o’r Hob, ond nid cyn datgymalu’r gaer yn rhannol a chau’r ffynhonnau, fel y bu rhaid i’r Saeson aros tra oeddent yn ei hailgodi.[[cite:cb13-morris-dafydd]] Yr un cynllun doeth oedd gan y Cymry yn y de y gwanwyn hwnnw, pan ddinistrient y cestyll a gipient yn hytrach na chael eu cau ynddynt.[[cite:b3g-morris-1282a]]",
        "Ar 16 Mehefin cymerodd Grey feddiant. Gwnaeth Hugh de Pulford yn gwnstabl yr Hob, gyda 36 o farchogion, deg ar hugain o wŷr bwa croes a 2,600 o saethwyr bwa hir, i guro’n ôl ymosodiadau gwŷr Dafydd o’r bryniau tra trwsid y castell.[[cite:cb13-morris-dafydd]] Dygwyd gangiau mawr o weithwyr o siroedd gogledd a chanolbarth Lloegr: 430 o goedwyr ar y dechrau a 300 arall ym mis Gorffennaf, 340 o seiri coed a deugain o seiri maen. Drwy Orffennaf ac Awst bwriasant i lawr dŵr anniogel a glanhau’r ffynhonnau.[[cite:fl2-morris-1282c,cb13-morris-dafydd]] Cynlluniodd Edward hyd yn oed dref newydd o gwmpas y castell.[[cite:g24-bbc-caergwrle]]",
        "Aeth yr Hob yn ganolfan flaen i wthiad y Saeson tua’r tir, ac mae’n debyg i Ddafydd adael Penarlâg ym mis Gorffennaf.[[cite:cb13-morris-dafydd]] Ddiwedd Mehefin meddiannodd Richard de Grey, gyda chwe gwaywffon, gastell y tybiai Morris mai Ewloe ydoedd yn fwyaf tebyg, castell y tywysogion yn y coed i’r gogledd.[[cite:fl2-morris-1282c]]",
        "-> place-ewloe.html | Castell Ewloe, castell y tywysogion yn y coed",
        "## Hob y Frenhines Eleanor",
        "Cyn gynted ag y daeth y castell i’w ddwylo, ysgrifennodd Pennant, rhoddodd Edward ef a’r cyfan a berthynai iddo i’w frenhines, Eleanor, ac oddi wrthi hi y daethpwyd i alw’r lle yn Queen Hope. Arhosodd y frenhines yma ar ei ffordd i Gaernarfon.[[cite:cb13-pennant-caergwrle]] Cafodd Morris y rhodd yn y cofnodion hefyd: wedi’r rhyfel rhoddwyd yr Hob i’r Frenhines Eleanor, tra aeth Dinbych i Iarll Lincoln a Rhuthun i Grey.[[cite:cb13-morris-eleanor]]",
        "Naill ai bryd hynny neu’n fuan wedyn, llosgwyd y castell gan dân damweiniol.[[cite:cb13-pennant-caergwrle]] Mae Coflein yn cofnodi iddo gael ei ddifrodi gan dân wedi’r rhodd i’r frenhines yn 1283, ac mai ychydig o ddefnydd a wnaed ohono wedyn.[[cite:f20b-gatehouse-caergwrle]] Tybia Cadw na orffennwyd y castell erioed, yn ôl pob tebyg. Fe’i gadawyd wedi’r tân, ac erbyn 1335 roedd yn adfail.[[cite:g24-cadw-caergwrle]]",
        "Nid anghofiodd y Goron ef yn llwyr. Yn 1307, blwyddyn gyntaf Edward II, rhoddwyd y castell a’r faenor i John de Cromwell ar yr amod ei fod yn trwsio’r castell, a oedd yn adfail bryd hynny, ac yn 1317 gorchmynnwyd iddo godi hanner cant o filwyr traed o’i diroedd yma ar gyfer y rhyfeloedd yn yr Alban.[[cite:cb13-pennant-caergwrle]]",
        "## Dafydd, Tywysog Cymru",
        "Ni ddaeth rhyfel Dafydd i ben yn yr Hob. Pan syrthiodd Llywelyn ger afon Irfon yng ngwlad Buellt ar 11 Rhagfyr 1282, daliodd Dafydd ati i ymladd.[[cite:t3pb-lloyd2-hawarden,g07-dwb-dafyddg]] Dywed y Bywgraffiadur iddo chwarae rhan amlwg, ac nid anarwrol, yn y rhyfel, a’i fod wedi dal allan hyd y Mehefin canlynol. Fis cyn ei fradychu roedd yn dal i ysgrifennu llythyrau fel Tywysog Cymru o’i gadarnle mynyddig yn Nolbadarn.[[cite:g07-dwb-dafyddg]]",
        "Ym Mehefin 1283 fe’i daliwyd, gyda’i ddau fab, ei wraig a’i ferched. Wedi Gŵyl Fihangel fe’i dienyddiwyd yn yr Amwythig, a chludwyd ei ben i Lundain.[[cite:dw-ac-1283,g07-dwb-dafyddg]] Ef oedd tywysog olaf Gwynedd i sefyll yn erbyn brenin Lloegr, a’r castell ar y graig yng Nghaergwrle oedd yr olaf a gododd unrhyw dywysog brodorol o Gymru.[[cite:g24-cadw-caergwrle]]",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, Tywysog Cymru",
        "-> event-dafydd-fights-on.html | Dafydd yn ymladd ymlaen, 1283",
        "## Bwrdeistref yr Hob",
        "Parhaodd tref fechan o dan y castell adfeiliedig. Yn 1351 rhoddodd Edward y Tywysog Du, yng Nghaer, siarter a wnâi gwnstabl castell Caergwrle, neu’r Hob, yn faer y fwrdeistref. O deyrnasiad Harri VIII ymunodd â’r Fflint, Caerwys, Owrtyn a Rhuddlan i anfon aelod i’r Senedd.[[cite:t3a-lewis-hope]]",
        "Aeth yr arglwyddiaeth drwy ddwylo mawrion. Rhoddodd Rhisiart II yr Hob a Hopedale i John Holland, Iarll Huntingdon, yn 1388. Ar 1 Ionawr 1401 rhoddodd Harri IV y faenor i Syr John Stanley, ac yn 1484 rhoddodd Rhisiart III yr Hob i’r ail Arglwydd Stanley. Roedd teulu Stanley, Ieirll Derby yn ddiweddarach, yn dal i’w dal yn nydd Pennant.[[cite:cb13-pennant-caergwrle]]",
        "Pan farchogodd John Leland y ffordd hon yn nheyrnasiad Harri VIII, galwodd y fro yn ‘Hope, alias Quene Hope lordship’, yn perthyn yn bennaf i’r brenin. Roedd y dref, meddai, wedi dirywio, er iddi fod unwaith yn fwrdeistref freintiedig, ‘and is caullid yn Walsch Cairgorles. Ther stonde yet greate walles of a castel set on hylle, wher be diggid good mille stonis’.[[cite:cb13-leland-hope]] Hyd yn oed yn adfail roedd y graig yn dal i roi meini melin i’r dyffryn.",
        "Disgrifiodd Samuel Lewis blwyf yr Hob yn 1849, a bron dair mil o bobl (yn ôl cyfrifiad 1841) yn byw yn yr Hob, Caergwrle, Cefn-y-bedd a Phen-y-mynydd. Cynhelid ffeiriau bedair gwaith y flwyddyn, ac roedd gwaith calch y Frith yn cyflogi rhwng deg ar hugain a deugain o ddynion.[[cite:t3a-lewis-hope]]",
        "## Caergwrle heddiw",
        "Heddiw mae Castell Caergwrle yn un o’r safleoedd mwyaf newydd yng ngofal Cadw, ac mae ar agor drwy’r flwyddyn. Mae Cadw yn defnyddio’i enw Cymraeg yn Saesneg hefyd.[[cite:g24-cadw-caergwrle,g24-cadw-names]] Mae dringfa fer o’r pentref yn dod â chi at y tyrau drylliedig, ac o’r copa mae’r olygfa’n ymestyn ymhell dros Swydd Gaer, yn union fel y gwnâi i Ddafydd.[[cite:g24-bbc-caergwrle]] Islaw, mae Alun yn dal i ymdroelli drwy’r bwlch cul y codwyd y castell i’w warchod.[[cite:cb13-pennant-caergwrle]]",
        "Mae’r pentref wedi adnabod cyfeillion eraill i Gymru. Bu’r Emrys ap Iwan ifanc, a aeth yn un o bencampwyr mawr y Gymraeg, yng ngofal eglwys Saesneg yng Nghaergwrle am dri mis wedi ei flynyddoedd yn y Bala.[[cite:n0212b-dwb-emrys]]",
        "-> person-emrys-ap-iwan.html | Emrys ap Iwan",
        "## Rhagor i’w ddarllen",
        "-> town-caergwrle.html | Caergwrle a’r Hob",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> place-flint-castle.html | Castell y Fflint",
        "-> place-dinasbran.html | Dinas Brân",
    ])

LONG["cefnllys-castle"] = dict(
    en=[
        "Cefnllys stands high on a lonely hill in a great loop of the River Ithon, just over a mile east of Llandrindod Wells. Only grassy banks and mounds are left on the summit, but this was once one of the chief castles of the middle March.[[cite:g70-heneb-cefnllys,g1b-cef-cpat]] In the winter of 1262 the men of Maelienydd took it by a stratagem, and opened the way for Llywelyn ap Gruffudd to win back the whole region for Wales.[[cite:b3g-lloyd-1262,f3b-lloyd2-cefnllys]]",
        "|| Stands | On a high hill in a loop of the River Ithon, just over a mile east of Llandrindod Wells[[cite:g70-heneb-cefnllys]]",
        "|| Built | 1240–1246, by Roger Mortimer; a stronger keep about 1273[[cite:g1b-cef-cpat]]",
        "|| Taken | 29 November 1262, by the men of Maelienydd[[cite:b3g-lloyd-1262]]",
        "|| Also called | Castell Glyn Ithon[[cite:cb13-lewis-cefnllys,cb13-williams-parish]]",
        "|| Borough | One of the five Radnorshire boroughs that sent a Member to Parliament from 1535[[cite:g70-heneb-cefnllys]]",
        "## The Ridge of the Court",
        "The name is first written in 1246, as Keventhles. It joins two Welsh words, cefn, a ridge, and llys, a court, and Samuel Lewis turned it as ‘the palace ridge’ or hill.[[cite:g1b-cef-cpat,cb13-lewis-cefnllys]] The castle was sometimes called Castell Glyn Ithon, from its place on a rise in a glen of the Ithon, which almost circles it.[[cite:cb13-lewis-cefnllys,cb13-williams-parish]]",
        "Jonathan Williams, the historian of Radnorshire, described the site with feeling. The castle stood on a bank of the Ithon and was almost surrounded by the river, except for one narrow neck of land. ‘Strong by nature, and fortified by art’, it must have been impregnable before gunpowder, for it could be reached only from the north, by a narrow defile ‘which a hundred men might defend against a thousand’.[[cite:cb13-williams-castle]]",
        "A writer named Malkin had argued from the name that there was never a castle here at all, only a court. Williams answered that the lords of the March held their courts in castles, and that tradition and the old books agreed that a castle had stood on the hill.[[cite:cb13-williams-castle]] Lewis, writing later, found a castle of this place named in a list of border castles from the early years of Henry III.[[cite:cb13-lewis-cefnllys]]",
        "The hilltop is large. There are two mottes, one at each end of the hill, with a bailey joined to the southern one, and the great bailey probably began as a hillfort of the Iron Age.[[cite:g1b-cef-cpat]] Below, on a spur near the river, are the church and the site of the little town.[[cite:g70-heneb-cefnllys]]",
        "## Elystan Glodrydd",
        "Welsh memory reaches back further than the Normans. There is a recorded tradition that Elystan Glodrydd had a castle on this hill in the tenth century.[[cite:g70-heneb-cefnllys,g1b-cef-cpat]] Whether or not his hall stood here, the old name, the ridge of the court, keeps the memory of a Welsh lord’s seat above the Ithon.[[cite:g1b-cef-cpat]]",
        "## The Land of Maelienydd",
        "Cefnllys lies in Maelienydd, one of the lands between the Wye and the Severn that kept Welsh princes of their own. In the days of the Lord Rhys its prince was Cadwallon ap Madog, Rhys’s first cousin, who stood among the princes allied with him.[[cite:cb13-lloyd-maelienydd]]",
        "Hidden in a mountain glen of Maelienydd lay the Cistercian abbey of Cwm Hir, founded in earnest in 1176.[[cite:cb13-lloyd-maelienydd]] Williams wrote that Cadwallon, lord of Maelienydd, was its founder, and that he gave it the lands on which it lived.[[cite:cb13-williams-mortimer]]",
        "-> place-cwmhir.html | Abbey Cwmhir",
        "## Mortimer’s Castle",
        "The Mortimers of Wigmore pressed into Maelienydd from the English border. Roger Mortimer built a stone castle on the hill between 1240 and 1246.[[cite:g1b-cef-cpat,g70-heneb-cefnllys]] Williams gave the year as 1242, and wrote that the same Roger built Knucklas Castle and the church of Presteigne.[[cite:cb13-williams-mortimer]]",
        "When Roger’s father, Ralph Mortimer, died in 1246, the castles of Wigmore, Cefnllys and Knucklas were in the king’s hands on 2 October that year. Roger paid a fine of two thousand marks for his father’s lands in February 1247.[[cite:g1b-cef-lloyd713]] His wife, Matilda de Breos, had brought him Radnor. With Maelienydd, Gwerthrynion and Radnor, Lloyd wrote, these border lands were slowly raising the family to great power, and in time its head would be called Earl of March.[[cite:cb13-lloyd-1246]]",
        "## St Andrew’s Day, 1262",
        "Then came the winter of 1262. About the feast of St Andrew, Brut y Tywysogion says, some men came by the counsel of the men of Maelienydd to the new castle that Roger Mortimer had in Maelienydd. They got in by a ruse, and seized Hywel ap Meurig, the constable, with his wife, his sons and his daughters.[[cite:b3g-brut-1262]] Lloyd gives the day as 29 November.[[cite:b3g-lloyd-1262]]",
        "They sent word to Llywelyn’s steward and constable, who hurried there and set fire to the castle.[[cite:b3g-brut-1262]] The men of Maelienydd had begun to pull down its walls, so that it could not be held against them again.[[cite:f3b-lloyd2-cefnllys,b3g-lloyd-1262]]",
        "> And when Llywelyn became acquainted with that, he collected an army, and came into Maelienydd, and received the homage of the men of Maelienydd. | Brut y Tywysogion, the year 1262, translated by John Williams ab Ithel",
        "## Llywelyn in the Ruins",
        "Roger Mortimer came quickly with a great force, and with him came young Humphrey de Bohun, heir of the Earl of Hereford, to repair the broken walls. They pitched their tents inside the ruined walls for a few days.[[cite:b3g-brut-1262,b3g-lloyd-1262]] Then Llywelyn came down on them with a still larger army and closed them in.[[cite:b3g-lloyd-1262]]",
        "He offered them a free passage through his lines back across the border, and they took it. Many suspected a secret bargain, but Lloyd says there was none: Llywelyn simply wished to make the winning of Maelienydd easier.[[cite:b3g-lloyd-1262]] The men of Maelienydd did homage to him, and he won two more castles.[[cite:b3g-brut-1262]]",
        "Before Christmas he had taken the castles of Bleddfa, Knucklas, Knighton, Norton and Presteigne, and added a wide region to his rule.[[cite:f3b-lloyd2-cefnllys]] His men raided the lowlands of Herefordshire as far as Weobley and Eardisley. Then, at the request of the good men of Brycheiniog, he went there and took the homage of that land too.[[cite:b3g-lloyd-1262,b3g-brut-1262]] Even in Ystrad Yw, the furthest corner of Brecknock, his banner flew, until his border lay only a few miles from Abergavenny.[[cite:b3g-lloyd-1262]] It had all begun on this hill above the Ithon.",
        "-> battle-cefnllys-taken.html | Cefnllys taken, 1262",
        "## Prince of Wales",
        "Five years later the English crown itself accepted what Llywelyn had won. At Rhyd Chwima, the ford of Montgomery, on 29 September 1267, he did homage to Henry III as Prince of Wales. Lloyd called the Treaty of Montgomery ‘a remarkable triumph for Llywelyn’, and wrote that since the coming of the Normans no Welsh prince had reached such a height of authority. His lands now ran along the southern March ‘from Kerry to Crickhowel’.[[cite:g07-lloyd-montgomery]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## The Second Castle",
        "The Mortimers came back to Cefnllys all the same. In about 1273, after the Treaty of Montgomery, they built a stronger keep at the south-west end of the hill.[[cite:g1b-cef-cpat]] So the hill came to carry two castle mounds, one at each end, which can still be traced in the grass.[[cite:g1b-cef-cpat]]",
        "In the war of 1277 the English pushed up the Severn and into the upper Wye. Roger Mortimer’s men helped to take Dolforwyn and to win back Builth, and afterwards Cefnllys was one of Mortimer’s castles of the March, with Radnor, Dolforwyn and Dunawd. Some twenty-five horse and eighty foot were enough to hold them all.[[cite:b3g-morris-1277]]",
        "When the king built his new castle at Builth, 120 axemen were set to cut four wide roads through the woods towards Mortimer’s castle of Cefnllys, for the safety of travellers. Morris called it a wise policy, for Builth was the most advanced English outpost in a wild part of Wales.[[cite:cb13-morris-builth]]",
        "In 1282, when the last war came, Roger Mortimer garrisoned his four chief castles at his own cost: Cefnllys, like Dolforwyn, with eight horsemen and twenty foot.[[cite:t3pa-morris-1282]] That December Llywelyn fell beside the River Irfon, in the land of Builth to the south-west.[[cite:t3pb-lloyd2-hawarden]]",
        "-> place-builth-castle.html | Builth Castle",
        "-> place-dolforwyn.html | Dolforwyn Castle",
        "## Owain Glyndŵr, 1406",
        "The Welsh came back to Cefnllys once more. In 1406, in the years of his great rising, Owain Glyndŵr burned the castle.[[cite:g1b-cef-cpat]] Once again a Mortimer stronghold on the hill fell to a prince of Wales.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## A House and a Poet",
        "The hill rose again in a gentler form. Between 1432 and 1459 a new constable built a house on the site, and his bard, praising it in verse, described the keep with an eight-sided tower.[[cite:g1b-cef-cpat]] So the praise poetry of Wales reached even this lonely hill, and gave us one of the few pictures of the castle in its later days.[[cite:g1b-cef-cpat]]",
        "## Into Ruin",
        "The Mortimer line ended in the reign of Henry VI, when Edmund, the last Mortimer Earl of March, died without children. Cefnllys passed to the house of York, and when Edward IV became king it was joined to the Crown.[[cite:cb13-williams-castle,cb13-williams-parish]]",
        "When John Leland passed about 1540, the castle was in ruins.[[cite:g1b-cef-cpat]] Camden, the Elizabethan antiquary, found it in ruins too.[[cite:cb13-williams-parish]] Since then wind and grass have had the hilltop, and the stones have gone, but the shape of the two castles is still there to be read.[[cite:g1b-cef-cpat]]",
        "## The Borough on the Hill",
        "Below the castle a small borough grew up. It had a market charter by 1297. In 1304 it had twenty-five tenants and a mill on the Ithon, and a toll was granted that year for a bridge, perhaps where the Shaky Bridge now crosses the river.[[cite:g1b-cef-cpat]] It was never large: there were only twenty burgesses in 1332, and fifty years later ten burgage plots lay empty.[[cite:g1b-cef-cpat]]",
        "Yet it kept its rights for centuries. Under the Act of Union of 1535 it was one of the five Radnorshire boroughs that joined to send a Member to Parliament.[[cite:g70-heneb-cefnllys]] Williams described how its burgesses were made: at the court leet the jury named fit persons, whether they lived in the borough or not, and the steward swore them in.[[cite:cb13-williams-parish]] The court leet was still held at Neuadd, a farmhouse a short way north, into the early nineteenth century.[[cite:cb13-williams-parish,g1b-cef-cpat]]",
        "By Lewis’s day the borough had a bailiff, a constable and burgesses, but the Reform Act had taken the vote from the burgesses at large, nearly two hundred of them, and only three houses in the borough were worth ten pounds a year.[[cite:cb13-lewis-cefnllys]] The lordship had long passed out of royal hands: Williams wrote that it was sold to the Hartstonge family, and that Sir Henry Hartstonge sold it to Benjamin Walsh, whose heir Sir John Walsh held it when Williams wrote.[[cite:cb13-williams-parish]]",
        "## The Church of St Michael",
        "The church of St Michael stands below the hill on the bank of the Ithon. It has a single chamber and a west tower. Its windows are of the sixteenth century, perhaps set in walls of the thirteenth, and inside are a thirteenth-century piscina, a font thought to be of the fourteenth century and a restored screen of the fifteenth.[[cite:g1b-cef-cpat]] Lewis found it ‘romantically situated’ among high hills, and hard to reach in winter.[[cite:cb13-lewis-cefnllys]]",
        "In 1893 the church was deliberately unroofed, but two years later it was heavily restored.[[cite:g1b-cef-cpat]] In the fields north-east of the churchyard, low platforms in the grass probably mark the houses of the medieval town, and they are now a scheduled monument.[[cite:g1b-cef-cpat]]",
        "## The Silver Ring",
        "Some years before Williams wrote, a silver thumb ring was dug up in a place called the Castle Garden. Many people believed that it was the signet ring of a prince of South Wales, probably Rhys, who was said to have stayed in the castle at times. Williams himself thought that it belonged to a far older age.[[cite:cb13-williams-castle,cb13-williams-parish]] Either way, the people of the parish remembered Cefnllys as a place where Welsh princes had lived.",
        "## The Parish in the Old Books",
        "Lewis gives a picture of the whole parish in 1849. It covered 4,003 acres and held 379 people. It was very hilly and, being mostly bare of woodland, looked bleak, yet from some of its hilltops there were views of striking interest. Lead ore and coal were thought to lie in the ground, but every attempt to find them had failed.[[cite:cb13-lewis-cefnllys]]",
        "Williams had counted 320 people in the parish in 1811, and he feared the number was falling, because small farms were being joined into larger ones.[[cite:cb13-williams-parish]] The parish remembered its old gifts to the poor. Thomas Palmer left land for them in 1712, Hugh Powell gave thirty-two pounds in 1714, and William Lewis left sixty pounds in 1831, half of the interest for farmers fallen on hard times and half for a schoolmaster.[[cite:cb13-lewis-cefnllys]]",
        "## Cefnllys Today",
        "The Ithon still loops round the hill, and in Williams’s day a stone bridge near the old castle joined the roads to Radnor, Kington, Knighton, Builth and Rhayader.[[cite:cb13-williams-parish]] Llandrindod, just over a mile away, lay in the old hundred of Cefnllys, and grew famous for its springs.[[cite:f13a-lewis-llandrindod,g70-heneb-cefnllys]]",
        "On the summit the banks of two castles still stand against the sky. It was here that the men of Maelienydd opened the way for their prince in 1262, and here that the men of Owain Glyndŵr came again in 1406.[[cite:b3g-lloyd-1262,g1b-cef-cpat]]",
        "-> town-llandrindod-wells.html | Llandrindod Wells",
        "## More to Read",
        "-> place-dinasbran.html | Dinas Brân",
        "-> place-caergwrle-castle.html | Caergwrle Castle",
    ],
    cy=[
        "Saif Cefnllys yn uchel ar fryn unig mewn dolen fawr o afon Ieithon, ychydig dros filltir i’r dwyrain o Landrindod. Dim ond cloddiau a thwmpathau glaswelltog sydd ar ôl ar y copa, ond bu unwaith yn un o brif gestyll canol y Mers.[[cite:g70-heneb-cefnllys,g1b-cef-cpat]] Yng ngaeaf 1262 cipiodd gwŷr Maelienydd ef drwy ystryw, ac agor y ffordd i Lywelyn ap Gruffudd ennill y fro gyfan yn ôl i Gymru.[[cite:b3g-lloyd-1262,f3b-lloyd2-cefnllys]]",
        "|| Saif | Ar fryn uchel mewn dolen o afon Ieithon, ychydig dros filltir i’r dwyrain o Landrindod[[cite:g70-heneb-cefnllys]]",
        "|| Codwyd | 1240–1246, gan Roger Mortimer; gorthwr cryfach tua 1273[[cite:g1b-cef-cpat]]",
        "|| Cipiwyd | 29 Tachwedd 1262, gan wŷr Maelienydd[[cite:b3g-lloyd-1262]]",
        "|| Enw arall | Castell Glyn Ieithon[[cite:cb13-lewis-cefnllys,cb13-williams-parish]]",
        "|| Bwrdeistref | Un o bum bwrdeistref Sir Faesyfed a anfonai Aelod i’r Senedd o 1535[[cite:g70-heneb-cefnllys]]",
        "## Cefnen y llys",
        "Ysgrifennwyd yr enw gyntaf yn 1246, fel Keventhles. Mae’n uno dau air Cymraeg, cefn a llys, a throdd Samuel Lewis ef yn ‘the palace ridge’, cefnen neu fryn y llys.[[cite:g1b-cef-cpat,cb13-lewis-cefnllys]] Gelwid y castell weithiau’n Gastell Glyn Ieithon, o’i le ar godiad tir mewn glyn o Ieithon, sydd bron â’i amgylchynu.[[cite:cb13-lewis-cefnllys,cb13-williams-parish]]",
        "Disgrifiodd Jonathan Williams, hanesydd Sir Faesyfed, y safle gydag angerdd. Safai’r castell ar lan Ieithon a’r afon bron â’i amgylchynu, ond am un gwddf cul o dir. ‘Cryf o natur, a chadarn o gelfyddyd’, rhaid ei fod yn anorchfygol cyn dyfod powdr gwn, oherwydd dim ond o’r gogledd y gellid ei gyrraedd, drwy fwlch cul ‘y gallai cant o wŷr ei amddiffyn rhag mil’.[[cite:cb13-williams-castle]]",
        "Dadleuasai awdur o’r enw Malkin o’r enw na fu castell yma erioed, dim ond llys. Atebodd Williams fod arglwyddi’r Mers yn cynnal eu llysoedd mewn cestyll, a bod traddodiad a’r hen lyfrau’n cytuno bod castell wedi sefyll ar y bryn.[[cite:cb13-williams-castle]] Cafodd Lewis, yn ysgrifennu’n ddiweddarach, gastell y lle hwn wedi’i enwi mewn rhestr o gestyll y gororau o flynyddoedd cynnar Harri III.[[cite:cb13-lewis-cefnllys]]",
        "Mae copa’r bryn yn fawr. Mae dau fwnt, un ym mhob pen i’r bryn, a beili ynghlwm wrth yr un deheuol, ac mae’n debyg mai fel bryngaer o Oes yr Haearn y dechreuodd y beili mawr.[[cite:g1b-cef-cpat]] Islaw, ar drwyn o dir ger yr afon, mae’r eglwys a safle’r dref fechan.[[cite:g70-heneb-cefnllys]]",
        "## Elystan Glodrydd",
        "Mae cof y Cymry’n cyrraedd ymhellach yn ôl na’r Normaniaid. Mae traddodiad wedi’i gofnodi fod gan Elystan Glodrydd gastell ar y bryn hwn yn y ddegfed ganrif.[[cite:g70-heneb-cefnllys,g1b-cef-cpat]] Boed ei neuadd yma ai peidio, mae’r hen enw, cefnen y llys, yn cadw’r cof am lys arglwydd o Gymro uwchben Ieithon.[[cite:g1b-cef-cpat]]",
        "## Gwlad Maelienydd",
        "Mae Cefnllys ym Maelienydd, un o’r gwledydd rhwng Gwy a Hafren a gadwodd eu tywysogion Cymreig eu hunain. Yn nyddiau’r Arglwydd Rhys ei thywysog oedd Cadwallon ap Madog, cefnder Rhys, a safai ymhlith y tywysogion a oedd yn gynghreiriaid iddo.[[cite:cb13-lloyd-maelienydd]]",
        "Ynghudd mewn glyn mynyddig ym Maelienydd roedd abaty Sistersaidd Cwm-hir, a sefydlwyd o ddifrif yn 1176.[[cite:cb13-lloyd-maelienydd]] Ysgrifennodd Williams mai Cadwallon, arglwydd Maelienydd, oedd ei sylfaenydd, a’i fod wedi rhoi iddo’r tiroedd a’i cynhaliai.[[cite:cb13-williams-mortimer]]",
        "-> place-cwmhir.html | Abaty Cwm-hir",
        "## Castell Mortimer",
        "Gwthiodd teulu Mortimer o Wigmore i mewn i Faelienydd o ffin Lloegr. Cododd Roger Mortimer gastell carreg ar y bryn rhwng 1240 ac 1246.[[cite:g1b-cef-cpat,g70-heneb-cefnllys]] Rhoddodd Williams y flwyddyn fel 1242, ac ysgrifennodd mai’r un Roger a gododd Gastell Cnwclas ac eglwys Llanandras.[[cite:cb13-williams-mortimer]]",
        "Pan fu farw tad Roger, Ralph Mortimer, yn 1246, roedd cestyll Wigmore, Cefnllys a Chnwclas yn nwylo’r brenin ar 2 Hydref y flwyddyn honno. Talodd Roger ddirwy o ddwy fil o farciau am diroedd ei dad yn Chwefror 1247.[[cite:g1b-cef-lloyd713]] Roedd ei wraig, Matilda de Breos, wedi dod â Maesyfed iddo. Gyda Maelienydd, Gwrtheyrnion a Maesyfed, ysgrifennodd Lloyd, roedd y tiroedd hyn ar y ffin yn codi’r teulu’n araf i rym mawr, a chyn hir câi ei ben ei alw’n Iarll y Mers.[[cite:cb13-lloyd-1246]]",
        "## Gŵyl Andras, 1262",
        "Yna daeth gaeaf 1262. Tua gŵyl Andras, medd Brut y Tywysogion, daeth rhai gwŷr drwy gyngor gwŷr Maelienydd i’r castell newydd a oedd gan Roger Mortimer ym Maelienydd. Aethant i mewn drwy ystryw, a dal Hywel ap Meurig, y cwnstabl, gyda’i wraig, ei feibion a’i ferched.[[cite:b3g-brut-1262]] Mae Lloyd yn rhoi’r dydd fel 29 Tachwedd.[[cite:b3g-lloyd-1262]]",
        "Anfonasant air at ddistain a chwnstabl Llywelyn, a frysiodd yno a rhoi’r castell ar dân.[[cite:b3g-brut-1262]] Roedd gwŷr Maelienydd wedi dechrau tynnu ei furiau i lawr, fel na ellid ei ddal yn eu herbyn eto.[[cite:f3b-lloyd2-cefnllys,b3g-lloyd-1262]]",
        "> A phan wybu Lywelyn hynny kynnullaw llu a oruc a dyuot hyt ym Maelenyd a chymryt gwrogaeth gwyr Maelenyd. | Brut y Tywysogion, y flwyddyn 1262, gol. John Williams ab Ithel",
        "## Llywelyn yn yr adfeilion",
        "Daeth Roger Mortimer yn gyflym â llu mawr, a chydag ef daeth yr Humphrey de Bohun ifanc, etifedd Iarll Henffordd, i drwsio’r muriau drylliedig. Codasant eu pebyll y tu mewn i’r muriau adfeiliedig am ychydig ddyddiau.[[cite:b3g-brut-1262,b3g-lloyd-1262]] Yna disgynnodd Llywelyn arnynt â byddin fwy fyth a’u cau i mewn.[[cite:b3g-lloyd-1262]]",
        "Cynigiodd ffordd rydd iddynt drwy ei linellau yn ôl dros y ffin, a derbyniasant hi. Amheuai llawer ryw fargen gudd, ond dywed Lloyd nad oedd un: dymunai Llywelyn yn syml hwyluso ennill Maelienydd.[[cite:b3g-lloyd-1262]] Gwnaeth gwŷr Maelienydd wrogaeth iddo, ac enillodd ddau gastell arall.[[cite:b3g-brut-1262]]",
        "Cyn y Nadolig roedd wedi cipio cestyll Bleddfa, Cnwclas, Trefyclo, Norton a Llanandras, ac ychwanegu ardal eang at ei deyrnas.[[cite:f3b-lloyd2-cefnllys]] Anrheithiodd ei wŷr iseldiroedd Swydd Henffordd hyd Weobley ac Eardisley. Yna, ar gais gwŷr da Brycheiniog, aeth yno a chymryd gwrogaeth y wlad honno hefyd.[[cite:b3g-lloyd-1262,b3g-brut-1262]] Hyd yn oed yn Ystrad Yw, cornel bellaf Brycheiniog, chwifiai ei faner, nes bod ei ffin ychydig filltiroedd yn unig o’r Fenni.[[cite:b3g-lloyd-1262]] Ar y bryn hwn uwchben Ieithon y dechreuodd y cyfan.",
        "-> battle-cefnllys-taken.html | Cipio Cefnllys, 1262",
        "## Tywysog Cymru",
        "Bum mlynedd yn ddiweddarach derbyniodd coron Lloegr ei hun yr hyn a enillasai Llywelyn. Yn Rhyd Chwima, rhyd Trefaldwyn, ar 29 Medi 1267, talodd wrogaeth i Harri III fel Tywysog Cymru. Galwodd Lloyd Gytundeb Trefaldwyn yn ‘fuddugoliaeth ryfeddol i Lywelyn’, ac ysgrifennodd na chyrhaeddodd yr un tywysog o Gymro y fath uchder o awdurdod er dyfodiad y Normaniaid. Ymestynnai ei diroedd bellach ar hyd y Mers deheuol ‘o Geri i Grucywel’.[[cite:g07-lloyd-montgomery]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Yr ail gastell",
        "Daeth y Mortimeriaid yn ôl i Gefnllys er hynny. Tua 1273, wedi Cytundeb Trefaldwyn, codasant orthwr cryfach ym mhen de-orllewinol y bryn.[[cite:g1b-cef-cpat]] Felly daeth dau fwnt castell i fod ar y bryn, un ym mhob pen, ac mae modd eu holrhain yn y glaswellt o hyd.[[cite:g1b-cef-cpat]]",
        "Yn rhyfel 1277 gwthiodd y Saeson i fyny Hafren ac i ran uchaf Gwy. Helpodd gwŷr Roger Mortimer i gipio Dolforwyn ac i adennill Llanfair-ym-Muallt, ac wedyn roedd Cefnllys yn un o gestyll Mortimer yn y Mers, gyda Maesyfed, Dolforwyn a Dunawd. Roedd tua phum marchog ar hugain a phedwar ugain o wŷr traed yn ddigon i’w dal i gyd.[[cite:b3g-morris-1277]]",
        "Pan gododd y brenin ei gastell newydd yn Llanfair-ym-Muallt, gosodwyd 120 o wŷr bwyell i dorri pedair ffordd lydan drwy’r coed tua chastell Mortimer yng Nghefnllys, er diogelwch teithwyr. Galwodd Morris hyn yn bolisi doeth, oherwydd Llanfair-ym-Muallt oedd allbost pellaf y Saeson mewn rhan wyllt o Gymru.[[cite:cb13-morris-builth]]",
        "Yn 1282, pan ddaeth y rhyfel olaf, gosododd Roger Mortimer wŷr yn ei bedwar prif gastell ar ei gost ei hun: Cefnllys, fel Dolforwyn, ag wyth marchog ac ugain o wŷr traed.[[cite:t3pa-morris-1282]] Y Rhagfyr hwnnw syrthiodd Llywelyn ger afon Irfon, yng ngwlad Buellt i’r de-orllewin.[[cite:t3pb-lloyd2-hawarden]]",
        "-> place-builth-castle.html | Castell Llanfair-ym-Muallt",
        "-> place-dolforwyn.html | Castell Dolforwyn",
        "## Owain Glyndŵr, 1406",
        "Daeth y Cymry yn ôl i Gefnllys unwaith eto. Yn 1406, ym mlynyddoedd ei wrthryfel mawr, llosgodd Owain Glyndŵr y castell.[[cite:g1b-cef-cpat]] Unwaith eto syrthiodd cadarnle’r Mortimeriaid ar y bryn i dywysog Cymru.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## Tŷ a bardd",
        "Cododd y bryn eto ar ffurf fwynach. Rhwng 1432 ac 1459 cododd cwnstabl newydd dŷ ar y safle, a disgrifiodd ei fardd, wrth ei foli ar gân, y gorthwr â thŵr wythochrog.[[cite:g1b-cef-cpat]] Felly cyrhaeddodd canu mawl Cymru hyd yn oed y bryn unig hwn, a rhoi inni un o’r ychydig ddarluniau o’r castell yn ei ddyddiau diweddarach.[[cite:g1b-cef-cpat]]",
        "## Yn adfail",
        "Daeth llinach Mortimer i ben yn nheyrnasiad Harri VI, pan fu farw Edmwnd, yr olaf o Fortimeriaid Ieirll y Mers, yn ddi-blant. Aeth Cefnllys i dŷ York, a phan ddaeth Edward IV yn frenin fe’i hunwyd â’r Goron.[[cite:cb13-williams-castle,cb13-williams-parish]]",
        "Pan aeth John Leland heibio tua 1540, roedd y castell yn adfail.[[cite:g1b-cef-cpat]] Cafodd Camden, yr hynafiaethydd o oes Elisabeth, ef yn adfail hefyd.[[cite:cb13-williams-parish]] Er hynny mae’r gwynt a’r glaswellt wedi cael copa’r bryn, ac mae’r cerrig wedi mynd, ond mae siâp y ddau gastell yno i’w ddarllen o hyd.[[cite:g1b-cef-cpat]]",
        "## Y fwrdeistref ar y bryn",
        "O dan y castell tyfodd bwrdeistref fechan. Roedd ganddi siarter marchnad erbyn 1297. Yn 1304 roedd ganddi bump ar hugain o denantiaid a melin ar Ieithon, a rhoddwyd toll y flwyddyn honno ar gyfer pont, efallai lle mae’r Bont Sigledig yn croesi’r afon heddiw.[[cite:g1b-cef-cpat]] Ni fu’n fawr erioed: dim ond ugain o fwrdeisiaid oedd yno yn 1332, a hanner canrif yn ddiweddarach roedd deg llain bwrdais yn wag.[[cite:g1b-cef-cpat]]",
        "Eto cadwodd ei hawliau am ganrifoedd. O dan Ddeddf Uno 1535 roedd yn un o bum bwrdeistref Sir Faesyfed a ymunai i anfon Aelod i’r Senedd.[[cite:g70-heneb-cefnllys]] Disgrifiodd Williams sut y gwneid ei bwrdeisiaid: yn y llys lît enwai’r rheithgor wŷr addas, yn byw yn y fwrdeistref neu beidio, a’r stiward yn eu tyngu i mewn.[[cite:cb13-williams-parish]] Cynhelid y llys lît o hyd yn Neuadd, ffermdy ychydig i’r gogledd, hyd ddechrau’r bedwaredd ganrif ar bymtheg.[[cite:cb13-williams-parish,g1b-cef-cpat]]",
        "Erbyn dydd Lewis roedd gan y fwrdeistref feili, cwnstabl a bwrdeisiaid, ond roedd Deddf Diwygio wedi tynnu’r bleidlais oddi ar y bwrdeisiaid yn gyffredinol, bron ddau gant ohonynt, a dim ond tri thŷ yn y fwrdeistref oedd werth deg punt y flwyddyn.[[cite:cb13-lewis-cefnllys]] Roedd yr arglwyddiaeth ers tro wedi gadael dwylo’r brenin: ysgrifennodd Williams iddi gael ei gwerthu i deulu Hartstonge, ac i Syr Henry Hartstonge ei gwerthu i Benjamin Walsh, a’i etifedd Syr John Walsh a’i daliai pan ysgrifennai Williams.[[cite:cb13-williams-parish]]",
        "## Eglwys Sant Mihangel",
        "Saif eglwys Sant Mihangel o dan y bryn ar lan Ieithon. Mae ganddi un siambr a thŵr gorllewinol. O’r unfed ganrif ar bymtheg y daw ei ffenestri, wedi’u gosod efallai mewn muriau o’r drydedd ganrif ar ddeg, ac oddi mewn mae piscina o’r drydedd ganrif ar ddeg, bedyddfaen y credir ei fod o’r bedwaredd ganrif ar ddeg a chroglen wedi’i hadfer o’r bymthegfed.[[cite:g1b-cef-cpat]] Cafodd Lewis hi ‘mewn lle rhamantus’ ymysg bryniau uchel, ac yn anodd ei chyrraedd yn y gaeaf.[[cite:cb13-lewis-cefnllys]]",
        "Yn 1893 tynnwyd to’r eglwys yn fwriadol, ond ddwy flynedd yn ddiweddarach fe’i hadferwyd yn helaeth.[[cite:g1b-cef-cpat]] Yn y caeau i’r gogledd-ddwyrain o’r fynwent, mae llwyfannau isel yn y glaswellt yn nodi tai’r dref ganoloesol yn ôl pob tebyg, ac maent bellach yn heneb gofrestredig.[[cite:g1b-cef-cpat]]",
        "## Y fodrwy arian",
        "Rai blynyddoedd cyn i Williams ysgrifennu, cloddiwyd modrwy fawd arian mewn lle a elwid Gardd y Castell. Credai llawer mai modrwy sêl un o dywysogion y De ydoedd, Rhys yn ôl pob tebyg, y dywedid iddo aros yn y castell o bryd i’w gilydd. Tybiai Williams ei hun ei bod yn perthyn i oes lawer hŷn.[[cite:cb13-williams-castle,cb13-williams-parish]] Y naill ffordd neu’r llall, cofiai pobl y plwyf am Gefnllys fel lle y bu tywysogion Cymru’n byw.",
        "## Y plwyf yn yr hen lyfrau",
        "Mae Lewis yn rhoi darlun o’r plwyf cyfan yn 1849. Roedd yn 4,003 erw ac yn gartref i 379 o bobl. Roedd yn fryniog iawn ac, am ei fod heb goed gan mwyaf, edrychai’n llwm, ac eto o rai o’i gopaon roedd golygfeydd trawiadol. Credid bod mwyn plwm a glo yn y ddaear, ond methodd pob ymgais i’w cael.[[cite:cb13-lewis-cefnllys]]",
        "Roedd Williams wedi cyfrif 320 o bobl yn y plwyf yn 1811, ac ofnai fod y nifer yn gostwng, am fod ffermydd bychain yn cael eu huno’n rhai mwy.[[cite:cb13-williams-parish]] Cofiai’r plwyf ei hen roddion i’r tlodion. Gadawodd Thomas Palmer dir iddynt yn 1712, rhoddodd Hugh Powell £32 yn 1714, a gadawodd William Lewis drigain punt yn 1831, hanner y llog i ffermwyr mewn cyni a hanner i ysgolfeistr.[[cite:cb13-lewis-cefnllys]]",
        "## Cefnllys heddiw",
        "Mae Ieithon yn dal i ddolennu o gwmpas y bryn, ac yn nydd Williams cysylltai pont garreg ger yr hen gastell y ffyrdd i Faesyfed, Ceintun, Trefyclo, Llanfair-ym-Muallt a Rhaeadr.[[cite:cb13-williams-parish]] Roedd Llandrindod, ychydig dros filltir i ffwrdd, yn hen hwndrwd Cefnllys, a daeth yn enwog am ei ffynhonnau.[[cite:f13a-lewis-llandrindod,g70-heneb-cefnllys]]",
        "Ar y copa mae cloddiau dau gastell yn dal i sefyll yn erbyn yr awyr. Yma yr agorodd gwŷr Maelienydd y ffordd i’w tywysog yn 1262, ac yma y daeth gwŷr Owain Glyndŵr eto yn 1406.[[cite:b3g-lloyd-1262,g1b-cef-cpat]]",
        "-> town-llandrindod-wells.html | Llandrindod",
        "## Rhagor i’w ddarllen",
        "-> place-dinasbran.html | Dinas Brân",
        "-> place-caergwrle-castle.html | Castell Caergwrle",
    ])

LONG["ewloe"] = dict(
    en=[
        "Castell Ewloe hides in a hollow deep in the woods of Wepre, in the borderland where the Cymry and the English so often met in war. It was built by the princes of Gwynedd, one of the last castles raised by the native princes of Wales.[[cite:g04-cadw-ewloe,g04-coflein-ewloe,g77-castlewales-ewloe]] It was never meant to hold the land like a great fortress. It stood rather as a statement of resistance, ‘a fierce cry of independence amongst the trees of the Perfeddwlad’.[[cite:g77-cc-ewloe]]",
        "|| Stands | On a narrow ridge above the Wepre Brook, where two streams meet, near Hawarden[[cite:g04-cadw-ewloe-lb,g04-coflein-ewloe]]",
        "|| Built of | Local yellow sandstone[[cite:g04-coflein-ewloe,g77-castlewales-ewloe]]",
        "|| Welsh Tower | Probably by Llywelyn the Great, some time after 1210[[cite:g04-cadw-ewloe]]",
        "|| Curtain walls and west tower | Added by Llywelyn ap Gruffudd after 1257[[cite:g04-coflein-ewloe,g04-cadw-ewloe]]",
        "|| Listed | Grade I, in Cadw’s care[[cite:g04-cadw-ewloe-lb,g04-cadw-ewloe]]",
        "## A Castle in a Hollow",
        "Most castles of the Welsh princes stand on crags with wide views: Dolbadarn above its lake, Dinas Brân on its hill, Castell y Bere on its rock.[[cite:g04-cadw-ewloe]] Ewloe is different. It sits in a hollow amid deep woodland, on a narrow ridge above the Wepre Brook where two streams meet.[[cite:g04-cadw-ewloe,g04-cadw-ewloe-lb,g04-coflein-ewloe]]",
        "Thomas Pennant found it in the 1770s a quarter of a mile off the Chester road, on the edge of a deep wooded dingle. It was a small fortress of two parts: an oblong tower rounded at one side, guarded by a strong wall some way from it, and an oblong yard with the remains of a round tower at its end. Ivy grew thick over the towers, which looked down on three wooded glens, ‘deep and darksome, forming a most gloomy solitude’.[[cite:cb13-pennant-ewloe]]",
        "## Tegeingl, the Land Between",
        "Ewloe lay in Tegeingl, the fourth cantref of the Middle Country, the Perfeddwlad. Under the later princes of Gwynedd that cantref took in the whole of Flintshire as far south as Connah’s Quay and Cilcain.[[cite:t3a-lloyd-tegeingl]] It was a land that changed hands again and again between Gwynedd and the earls and kings of England, and Ewloe watched over the heart of it.[[cite:g04-cadw-ewloe]]",
        "## Coed Eulo, 1157",
        "The woods around the castle were famous long before it was built. In the summer of 1157 Henry II invaded Gwynedd with a great army. For this war he called out three knights for every two once thought enough, and in the middle of July his forces gathered in the plains of Chester.[[cite:g73-barbier-1157]] Owain Gwynedd posted himself at Basingwerk, the old stronghold at the northern end of Wat’s Dyke that barred the road to Rhuddlan, while his sons Dafydd and Cynan held the great wood to the west, on the higher ground as far south as Hawarden.[[cite:f2a-lloyd2-1157]]",
        "Henry sent his main army along the coast and led his light troops into the forest himself. He walked straight into the trap.[[cite:f2a-lloyd2-1157]] Brut y Tywysogion says that Dafydd and Cynan ‘intercepted them in the trackless wood, and fought a severe battle with the king; who after having many of his men killed, scarcely escaped’.[[cite:g07-brut-1157]] Pennant told how the sons of Owain let the enemy march into the narrow wooded valleys until they were caught in the depth of the woods, and then fell on them suddenly and fiercely.[[cite:cb13-pennant-ewloe]]",
        "In the confusion Henry of Essex, the king’s standard-bearer, threw down the royal standard and fled, telling all he met that the king was dead. The king rallied his men and escaped with difficulty, and Eustace Fitz John and Robert de Courci were among the many who fell.[[cite:g73-barbier-1157,cb13-pennant-ewloe]] The king’s fleet fared no better. Its men landed on Anglesey and plundered the churches, and the next day the men of the island beat them so badly that scarcely a few escaped to the ships.[[cite:g07-brut-1157]]",
        "Gerald of Wales remembered one of the fallen. He wrote of a greyhound that guarded the body of its master, a young Welshman killed in the battle, for more than a week, keeping off the beasts and birds of the forest.[[cite:f2a-lloyd2-1157,cb13-pennant-ewloe]]",
        "Pennant also told how Owain outwitted the king afterwards. When Henry tried to cut off his retreat by marching along the shore between him and the mountains, the prince saw what he meant to do and drew back to a plain near St Asaph, still called Cil Owain, Owain’s Retreat, and from there to a strong camp on a rock above the church of St George, called Pen y Parc.[[cite:cb13-pennant-ewloe]] The king’s great army had won no battle in the woods of Tegeingl.[[cite:g07-brut-1157,f2a-lloyd2-1157]]",
        "## Where Was the Battle?",
        "The victory of 1157 has more than one name. J. E. Lloyd noted that one manuscript of Brut y Tywysogion calls the place Koet Kennadlaoc, probably for Pennardd Alaog, that is Hawarden, while Gerald of Wales, the Chester annals and Jocelyn of Brakelond place the fight near Coleshill. It was David Powel and the Gwentian Brut that gave it the name Coed Eulo.[[cite:f2a-lloyd2-1157]] Coflein judges that the battle most likely took place between Basingwerk and Hawarden, near Ewloe.[[cite:g07-coflein-coleshill]]",
        "In Pennant’s day the woods were still called Coed Eulo.[[cite:cb13-pennant-ewloe]] A plaque set in sandstone now marks the battle in Ewloe wood, near the ruins of the castle, remembering how two hundred Welshmen led by Owain Gwynedd nearly killed the English king.[[cite:g07-bbc-ewloe-plaque,g07-bbc-ewloe]]",
        "-> battle-ewloe-coed-eulo.html | The battle of Coed Eulo, 1157",
        "## A King of Wales",
        "Owain Gwynedd was no mere border lord. He later turned to King Louis VII of France, twice sending a Welsh monk with letters that told of his success in war and sought his alliance against Henry. Thomas Becket called him king of Wales, and Owain styled himself Walliarum rex.[[cite:g07-barbier,g04-barbier-louis]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd, king of Gwynedd",
        "## Tegeingl Won Back",
        "The ambush in the wood was long remembered, but the war of 1157 ended in a peace that cost Owain dear. Lloyd wrote that he had to give up all claim to Tegeingl, the very land in which Ewloe stands. Rhuddlan became a border fortress again, and Basingwerk was fortified for the king.[[cite:t3pb-lloyd2-tegeingl]]",
        "Owain waited for his chance, and it came after the great defeat of Henry II on the Berwyn in 1165. He set himself to destroy the royal castles built in Tegeingl in 1157. In 1166 he took Basingwerk, and when the king’s men came that autumn to rebuild it, a sudden onset of the Cymry scattered them. No fortress was ever raised there again.[[cite:t3pb-lloyd2-tegeingl]]",
        "In 1167 he turned to Rhuddlan. Rhys ap Gruffudd came up from the south to help Owain and his brother Cadwaladr, and for three months the siege went on. At the end of the year the castle fell. Owain destroyed it, with the stronghold of Prestatyn nearby, and so won undisputed possession of Tegeingl. Lloyd called it the crowning triumph of a career that had carried the bounds of Gwynedd to the Dyfi and the Dee.[[cite:t3pb-lloyd2-tegeingl]]",
        "-> place-basingwerk.html | Basingwerk Abbey",
        "-> place-rhuddlan.html | Rhuddlan Castle",
        "## The Welsh Tower",
        "Owain Gwynedd or Llywelyn the Great may first have fortified the site in earth and timber.[[cite:g04-coflein-ewloe]] The great D-shaped tower in the walled upper ward, known as the Welsh Tower, was probably built by Llywelyn the Great some time after 1210.[[cite:g04-cadw-ewloe,g04-cadw-ewloe-lb]] Its shape is the mark of the castles of the Welsh princes, and Cadw calls it characteristically Welsh.[[cite:g04-cadw-ewloe]]",
        "The tower had two floors over a basement. One tall, narrow window still survives that once lit the hall on the first floor.[[cite:g04-cadw-ewloe-lb]] Around it a curtain wall, once about fifteen feet high, enclosed the upper ward.[[cite:g04-cadw-ewloe-lb]]",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "## Tegeingl Lost, 1241",
        "The land was lost again in the time of Llywelyn the Great’s son. The summer of 1241 was one of remarkable drought, Lloyd wrote: marshes dried up and rivers became fordable, so that Henry III’s army crossed the great marsh of Rhuddlan with ease. Dafydd ap Llywelyn made peace with the king at Gwern Eigron on 29 August, and by that peace he lost Tegeingl. The king built a new castle on the rock of Diserth.[[cite:t3pb-lloyd2-degannwy]]",
        "## The Middle Country Rises, 1256",
        "In the summer of 1256 the Lord Edward, heir to the English crown, came to see his castles of Diserth and Deganwy. Soon after he left, the Cymry of the four cantrefs rose against the harsh rule of his officer Geoffrey Langley and called the prince of Gwynedd to their aid. Llywelyn ap Gruffudd crossed the Conwy and within a single week had restored Gwynedd to its old bounds, carrying his arms almost to the gates of Chester.[[cite:f2a-lloyd2-1256]]",
        "## The Prince’s Castle in the Wood",
        "Ewloe was the site of the family’s manor, and it was after this victory that Llywelyn ap Gruffudd built his castle in the wood.[[cite:g04-coflein-ewloe]] The only record of the castle from its own age is a report to Edward II in 1311 by Payn Tibotot, justice of Chester. It says that by 1257 Llywelyn had won Ewloe back from the English and built a castle in the wood, and that in 1311 it was still in great part standing.[[cite:g77-castlewales-ewloe]]",
        "Llywelyn added a lower ward with a curtain wall and a round tower at its western end.[[cite:g04-cadw-ewloe,g04-coflein-ewloe]] The two wards had no easy way between them, and each may have housed a prince’s household of its own.[[cite:g77-castlewales-ewloe]] In November 1259 and December 1260 the Wepre was the meeting place for high-level talks between Llywelyn and the envoys of the English king.[[cite:g77-cc-ewloe]]",
        "## Peace and War at Hawarden",
        "Hawarden lies only a short way along the road. On 5 January 1265, in the war between Henry III and his barons, Henry de Montfort met Llywelyn and Gruffudd ap Madog there and made peace along the line of the Dee, giving up all claim to the lands and castles that had fallen into Welsh hands.[[cite:t3pb-lloyd2-hawarden]] Later that year it was agreed that Llywelyn should be recognised as Prince of Wales, with the overlordship of the other Welsh lords.[[cite:t3pb-lloyd2-hawarden]]",
        "Then Simon de Montfort fell at Evesham on 4 August 1265, and Edward won back Chester. It seemed that Llywelyn might have a hard struggle to hold his ground. Instead he held it with ease. In September he took the castle of Hawarden, and to protect the valley of Mold he destroyed it completely. The army sent against him was scattered in flight.[[cite:t3pb-lloyd2-hawarden]]",
        "## Prince of Wales, 1267",
        "Two years later Llywelyn’s work was crowned. On 29 September 1267, at Rhyd Chwima, the ford of Montgomery, he did homage to Henry III as Prince of Wales. Lloyd called the Treaty of Montgomery ‘a remarkable triumph for Llywelyn, in the completeness with which it recognised his claims’.[[cite:g07-lloyd-montgomery]] By the treaty the crown gave up the four cantrefs of the Middle Country to him, and Robert of Montalt was to have Hawarden back, but was to build no castle there for thirty years.[[cite:t3pb-lloyd2-hawarden]] For those years Ewloe was a castle of a Prince of Wales whose title the English crown itself had accepted.[[cite:g04-coflein-ewloe,g07-lloyd-montgomery]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## The Last War",
        "Its days as a Welsh stronghold ended with the war of 1277. That year Edward I began Flint Castle, a short way along the estuary, the first castle he founded in his campaign against Llywelyn.[[cite:fl2-cadw-visit]] Ewloe fell to the English after the war.[[cite:g04-coflein-ewloe]]",
        "The last war began close by. On the eve of Palm Sunday 1282 Dafydd ap Gruffudd, lord of Denbigh and Hope, took the castle of Hawarden by assault, and soon the whole country was aflame.[[cite:t3pb-lloyd2-hawarden]] At the end of June that year Richard de Grey, with six lances, occupied a castle which, Morris thought, was most likely Ewloe.[[cite:fl2-morris-1282c]] The prince was betrayed and fell near Builth, by the River Irfon, on 11 December 1282, and with him ended the age of the princes who had built at Ewloe.[[cite:t3pb-lloyd2-hawarden]] It was never used as a stronghold again.[[cite:g04-coflein-ewloe]]",
        "-> battle-hawarden.html | The taking of Hawarden, 1282",
        "-> place-caergwrle-castle.html | Caergwrle Castle, Dafydd’s castle",
        "## The Silver Harp",
        "Ewloe kept one more link with the old Welsh world. When John Leland came through Flintshire in the reign of Henry VIII, he found that the ‘minus castelet, or pile’ at Castel Yollo belonged to Hoele, a gentleman of Flintshire. By ancient custom, as a privilege of his ancestors, Hoele gave ‘the bagge of the sylver harpe to the beste harper of North Walys’.[[cite:cb13-leland-ewloe]]",
        "Pennant thought that this Hoele was Thomas ap Richard ap Howel, lord of Mostyn, whose family long held that privilege.[[cite:cb13-pennant-ewloe]] So the castle in the wood belonged, in Tudor times, to the family that crowned the best harpers of the north. The manor of Ewloe was counted part of the manor of Mold, and Henry VIII later granted it to Peter Stanley, a gentleman of his household.[[cite:cb13-pennant-ewloe]]",
        "## Ewloe Today",
        "Today Ewloe is Grade I listed and in Cadw’s care. It is reached on foot through Wepre Park, and it stays free to visit, even after the land around it was sold at auction to a local farmer.[[cite:g04-cadw-ewloe-lb,g77-dp-ewloe,g04-cadw-ewloe]] Cadw now uses its Welsh name in English too: Castell Ewloe.[[cite:g77-gov-cadwnames]]",
        "Within a few miles of its walls Owain Gwynedd won his victory, Owain took back Tegeingl, Llywelyn made peace and war at Hawarden, and Dafydd struck the first blow of the last war.[[cite:f2a-lloyd2-1157,t3pb-lloyd2-tegeingl,t3pb-lloyd2-hawarden]] The yellow stones in the woods of Wepre still keep the memory of them all, a cry of independence raised by two princes named Llywelyn.[[cite:g04-cadw-ewloe]]",
        "## More to Read",
        "-> place-flint-castle.html | Flint Castle",
        "-> place-hawarden-old-castle.html | Hawarden Old Castle",
        "-> place-dinasbran.html | Dinas Brân",
    ],
    cy=[
        "Mae Castell Ewloe yn cuddio mewn pant yn nyfnder coed Gwepra, yn y gororau lle bu’r Cymry a’r Saeson yn cwrdd mewn rhyfel mor aml. Fe’i codwyd gan dywysogion Gwynedd, yn un o’r cestyll olaf a godwyd gan dywysogion brodorol Cymru.[[cite:g04-cadw-ewloe,g04-coflein-ewloe,g77-castlewales-ewloe]] Ni fwriadwyd erioed iddo ddal y wlad fel caer fawr. Safai yn hytrach yn ddatganiad o wrthsafiad, ‘cri ffyrnig o annibyniaeth ymysg coed y Berfeddwlad’.[[cite:g77-cc-ewloe]]",
        "|| Saif | Ar gefnen gul uwchben nant Gwepra, lle mae dwy nant yn cwrdd, ger Penarlâg[[cite:g04-cadw-ewloe-lb,g04-coflein-ewloe]]",
        "|| Defnydd | Tywodfaen melyn lleol[[cite:g04-coflein-ewloe,g77-castlewales-ewloe]]",
        "|| Y Tŵr Cymreig | Gan Lywelyn Fawr yn ôl pob tebyg, rywbryd wedi 1210[[cite:g04-cadw-ewloe]]",
        "|| Llenfuriau a’r tŵr gorllewinol | Ychwanegwyd gan Lywelyn ap Gruffudd wedi 1257[[cite:g04-coflein-ewloe,g04-cadw-ewloe]]",
        "|| Rhestredig | Gradd I, yng ngofal Cadw[[cite:g04-cadw-ewloe-lb,g04-cadw-ewloe]]",
        "## Castell mewn pant",
        "Mae’r rhan fwyaf o gestyll tywysogion Cymru yn sefyll ar greigiau â golygfeydd eang: Dolbadarn uwchben ei lyn, Dinas Brân ar ei fryn, Castell y Bere ar ei graig.[[cite:g04-cadw-ewloe]] Mae Ewloe yn wahanol. Mae’n eistedd mewn pant ynghanol coedwig drwchus, ar gefnen gul uwchben nant Gwepra lle mae dwy nant yn cwrdd.[[cite:g04-cadw-ewloe,g04-cadw-ewloe-lb,g04-coflein-ewloe]]",
        "Cafodd Thomas Pennant ef yn yr 1770au chwarter milltir oddi ar ffordd Caer, ar ymyl pant coediog dwfn. Caer fechan o ddwy ran ydoedd: tŵr hirgul a’i un ochr yn grwn, wedi’i warchod gan fur cryf beth ffordd oddi wrtho, a buarth hirgul ag olion tŵr crwn yn ei ben. Tyfai eiddew yn drwchus dros y tyrau, a edrychai i lawr ar dri glyn coediog, ‘dwfn a thywyll, yn unigedd prudd iawn’.[[cite:cb13-pennant-ewloe]]",
        "## Tegeingl, y wlad yn y canol",
        "Roedd Ewloe yn Nhegeingl, pedwerydd cantref y Berfeddwlad. Dan dywysogion diweddarach Gwynedd cynhwysai’r cantref hwnnw Sir y Fflint gyfan cyn belled i’r de â Chei Connah a Chilcain.[[cite:t3a-lloyd-tegeingl]] Gwlad oedd hi a newidiodd ddwylo dro ar ôl tro rhwng Gwynedd ac ieirll a brenhinoedd Lloegr, ac roedd Ewloe yn gwylio dros ei chanol.[[cite:g04-cadw-ewloe]]",
        "## Coed Ewlo, 1157",
        "Roedd y coed o gwmpas y castell yn enwog ymhell cyn ei godi. Yn haf 1157 goresgynnodd Harri II Wynedd â byddin fawr. Ar gyfer y rhyfel hwn galwodd dri marchog allan am bob dau a ystyrid yn ddigon gynt, a chanol Gorffennaf ymgasglodd ei luoedd ar wastatir Caer.[[cite:g73-barbier-1157]] Gosododd Owain Gwynedd ei hun yn Ninas Basing, yr hen gadarnle ym mhen gogleddol Clawdd Wat a gaeai’r ffordd i Ruddlan, tra daliai ei feibion Dafydd a Chynan y goedwig fawr i’r gorllewin, ar y tir uchel cyn belled i’r de â Phenarlâg.[[cite:f2a-lloyd2-1157]]",
        "Anfonodd Harri ei brif fyddin ar hyd yr arfordir ac arwain ei filwyr ysgafn i’r goedwig ei hun. Cerddodd yn syth i’r fagl.[[cite:f2a-lloyd2-1157]] Dywed Brut y Tywysogion i Ddafydd a Chynan eu cyfarfod yn y coed diffordd ac ymladd brwydr galed â’r brenin, ac iddo yntau, wedi colli llawer o’i wŷr, prin ddianc.[[cite:g07-brut-1157]] Adroddodd Pennant sut y gadawodd meibion Owain i’r gelyn gerdded i’r cymoedd cul coediog nes eu dal yn nyfnder y coed, ac yna disgyn arnynt yn sydyn ac yn ffyrnig.[[cite:cb13-pennant-ewloe]]",
        "Yn y dryswch taflodd Henry o Essex, cludydd baner y brenin, y faner frenhinol i lawr a ffoi, gan ddweud wrth bawb a gyfarfu fod y brenin wedi marw. Casglodd y brenin ei wŷr ynghyd a dianc o drwch blewyn, ac roedd Eustace Fitz John a Robert de Courci ymhlith y llu a syrthiodd.[[cite:g73-barbier-1157,cb13-pennant-ewloe]] Ni chafodd llynges y brenin well hwyl. Glaniodd ei gwŷr ym Môn ac ysbeilio’r eglwysi, a thrannoeth curodd gwŷr yr ynys hwy mor drwm nes mai prin ychydig a ddihangodd i’r llongau.[[cite:g07-brut-1157]]",
        "Cofiodd Gerallt Gymro un o’r rhai a syrthiodd. Ysgrifennodd am filgi a warchododd gorff ei feistr, Cymro ifanc a laddwyd yn y frwydr, am fwy nag wythnos, gan gadw bwystfilod ac adar y goedwig draw.[[cite:f2a-lloyd2-1157,cb13-pennant-ewloe]]",
        "Adroddodd Pennant hefyd sut y trechodd Owain gynllun y brenin wedyn. Pan geisiodd Harri dorri ei ffordd yn ôl drwy orymdeithio ar hyd y glannau rhyngddo a’r mynyddoedd, gwelodd y tywysog beth a fwriadai a chilio i wastadedd ger Llanelwy a elwir hyd heddiw yn Gil Owain, ac oddi yno i wersyll cadarn ar graig uwchben eglwys Llan Sain Siôr, o’r enw Pen y Parc.[[cite:cb13-pennant-ewloe]] Nid enillodd byddin fawr y brenin frwydr yng nghoed Tegeingl.[[cite:g07-brut-1157,f2a-lloyd2-1157]]",
        "## Ble roedd y frwydr?",
        "Mae gan fuddugoliaeth 1157 fwy nag un enw. Nododd J. E. Lloyd fod un o lawysgrifau Brut y Tywysogion yn galw’r lle yn Koet Kennadlaoc, am Bennardd Alaog yn ôl pob tebyg, sef Penarlâg, tra bo Gerallt Gymro, annalau Caer a Jocelyn o Brakelond yn gosod y frwydr ger Cwnsyllt. David Powel a Brut Gwent a roddodd iddi’r enw Coed Ewlo.[[cite:f2a-lloyd2-1157]] Barn Coflein yw mai rhwng Dinas Basing a Phenarlâg, ger Ewloe, yr ymladdwyd y frwydr yn fwyaf tebyg.[[cite:g07-coflein-coleshill]]",
        "Yn nydd Pennant gelwid y coed yn Goed Ewlo o hyd.[[cite:cb13-pennant-ewloe]] Mae plac mewn tywodfaen bellach yn nodi’r frwydr yng nghoed Ewloe, ger adfeilion y castell, gan gofio sut y bu bron i ddau gant o Gymry dan arweiniad Owain Gwynedd ladd brenin Lloegr.[[cite:g07-bbc-ewloe-plaque,g07-bbc-ewloe]]",
        "-> battle-ewloe-coed-eulo.html | Brwydr Coed Ewlo, 1157",
        "## Brenin Cymru",
        "Nid arglwydd ar y ffin yn unig oedd Owain Gwynedd. Yn ddiweddarach trodd at y Brenin Louis VII o Ffrainc, gan anfon mynach o Gymro ddwywaith â llythyrau a soniai am ei lwyddiant mewn rhyfel ac a geisiai ei gynghrair yn erbyn Harri. Galwai Thomas Becket ef yn frenin Cymru, a galwai Owain ei hun yn Walliarum rex.[[cite:g07-barbier,g04-barbier-louis]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd, brenin Gwynedd",
        "## Ennill Tegeingl yn ôl",
        "Cofiwyd y cyrch yn y coed yn hir, ond daeth rhyfel 1157 i ben mewn heddwch a gostiodd yn ddrud i Owain. Ysgrifennodd Lloyd fod rhaid iddo ildio pob hawl ar Degeingl, yr union wlad y saif Ewloe ynddi. Aeth Rhuddlan yn gaer ar y ffin eto, a chaerogwyd Dinas Basing dros y brenin.[[cite:t3pb-lloyd2-tegeingl]]",
        "Disgwyliodd Owain am ei gyfle, a daeth wedi gorchfygiad mawr Harri II ar y Berwyn yn 1165. Aeth ati i ddinistrio cestyll y brenin a godwyd yn Nhegeingl yn 1157. Yn 1166 cipiodd Ddinas Basing, a phan ddaeth gwŷr y brenin yr hydref hwnnw i’w hailgodi, chwalwyd hwy gan ruthr sydyn y Cymry. Ni chodwyd caer yno byth wedyn.[[cite:t3pb-lloyd2-tegeingl]]",
        "Yn 1167 trodd at Ruddlan. Daeth Rhys ap Gruffudd i fyny o’r de i helpu Owain a’i frawd Cadwaladr, ac am dri mis parhaodd y gwarchae. Ddiwedd y flwyddyn syrthiodd y castell. Dinistriodd Owain ef, ynghyd â chadarnle Prestatyn gerllaw, a thrwy hynny cafodd Degeingl yn ddiamheuol. Galwodd Lloyd hi’n goron gyrfa a estynnodd ffiniau Gwynedd hyd y Ddyfi a’r Ddyfrdwy.[[cite:t3pb-lloyd2-tegeingl]]",
        "-> place-basingwerk.html | Abaty Dinas Basing",
        "-> place-rhuddlan.html | Castell Rhuddlan",
        "## Y Tŵr Cymreig",
        "Efallai mai Owain Gwynedd neu Lywelyn Fawr a gododd amddiffynfa o bridd a phren yma gyntaf.[[cite:g04-coflein-ewloe]] Codwyd y tŵr mawr siâp D yn y ward uchaf furiog, a elwir y Tŵr Cymreig, gan Lywelyn Fawr rywbryd wedi 1210, yn ôl pob tebyg.[[cite:g04-cadw-ewloe,g04-cadw-ewloe-lb]] Ei siâp yw nod cestyll tywysogion Cymru, ac mae Cadw yn ei alw’n nodweddiadol Gymreig.[[cite:g04-cadw-ewloe]]",
        "Roedd gan y tŵr ddau lawr uwchben islawr. Mae un ffenestr gul uchel yn goroesi a fu unwaith yn goleuo’r neuadd ar y llawr cyntaf.[[cite:g04-cadw-ewloe-lb]] O’i gwmpas amgylchynai llenfur, tua phymtheg troedfedd o uchder ar un adeg, y ward uchaf.[[cite:g04-cadw-ewloe-lb]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Colli Tegeingl, 1241",
        "Collwyd y wlad eto yn amser mab Llywelyn Fawr. Bu haf 1241 yn un o sychder rhyfeddol, ysgrifennodd Lloyd: sychodd y corsydd a daeth yr afonydd yn rhydus, fel y croesodd byddin Harri III forfa mawr Rhuddlan yn rhwydd. Gwnaeth Dafydd ap Llywelyn heddwch â’r brenin yng Ngwern Eigron ar 29 Awst, a thrwy’r heddwch hwnnw collodd Degeingl. Cododd y brenin gastell newydd ar graig Diserth.[[cite:t3pb-lloyd2-degannwy]]",
        "## Y Berfeddwlad yn codi, 1256",
        "Yn haf 1256 daeth yr Arglwydd Edward, etifedd coron Lloegr, i weld ei gestyll yn Niserth a Degannwy. Yn fuan wedi iddo adael, cododd Cymry’r pedwar cantref yn erbyn rheolaeth galed ei swyddog Geoffrey Langley a galw tywysog Gwynedd i’w cynorthwyo. Croesodd Llywelyn ap Gruffudd afon Conwy ac o fewn un wythnos roedd wedi adfer Gwynedd i’w hen ffiniau, gan ddwyn ei arfau bron hyd at byrth Caer.[[cite:f2a-lloyd2-1256]]",
        "## Castell y tywysog yn y coed",
        "Yn Ewloe roedd maenor y teulu, ac wedi’r fuddugoliaeth hon y cododd Llywelyn ap Gruffudd ei gastell yn y coed.[[cite:g04-coflein-ewloe]] Yr unig gofnod o’r castell o’i oes ei hun yw adroddiad i Edward II yn 1311 gan Payn Tibotot, ustus Caer. Dywed fod Llywelyn erbyn 1257 wedi ennill Ewloe yn ôl oddi ar y Saeson a chodi castell yn y coed, a bod rhan fawr ohono’n dal i sefyll yn 1311.[[cite:g77-castlewales-ewloe]]",
        "Ychwanegodd Llywelyn ward isaf â llenfur a thŵr crwn yn ei phen gorllewinol.[[cite:g04-cadw-ewloe,g04-coflein-ewloe]] Nid oedd ffordd hawdd rhwng y ddwy ward, ac efallai fod pob un yn gartref i osgordd tywysog ei hun.[[cite:g77-castlewales-ewloe]] Ym mis Tachwedd 1259 a mis Rhagfyr 1260 bu Gwepra yn fan cyfarfod i drafodaethau ar y lefel uchaf rhwng Llywelyn a chenhadon brenin Lloegr.[[cite:g77-cc-ewloe]]",
        "## Heddwch a rhyfel ym Mhenarlâg",
        "Mae Penarlâg ychydig ffordd ar hyd y lôn. Ar 5 Ionawr 1265, yn y rhyfel rhwng Harri III a’i farwniaid, cyfarfu Henry de Montfort â Llywelyn a Gruffudd ap Madog yno a gwneud heddwch ar hyd y Ddyfrdwy, gan ildio pob hawl ar y tiroedd a’r cestyll a syrthiasai i ddwylo’r Cymry.[[cite:t3pb-lloyd2-hawarden]] Yn ddiweddarach y flwyddyn honno cytunwyd y câi Llywelyn ei gydnabod yn Dywysog Cymru, yn arglwydd ar yr arglwyddi Cymreig eraill.[[cite:t3pb-lloyd2-hawarden]]",
        "Yna syrthiodd Simon de Montfort yn Evesham ar 4 Awst 1265, ac adenillodd Edward Gaer. Ymddangosai y câi Llywelyn frwydr galed i ddal ei dir. Yn hytrach daliodd ef yn rhwydd. Ym mis Medi cipiodd gastell Penarlâg, ac i warchod dyffryn yr Wyddgrug fe’i dinistriodd yn llwyr. Chwalwyd y fyddin a yrrwyd yn ei erbyn, a ffoes.[[cite:t3pb-lloyd2-hawarden]]",
        "## Tywysog Cymru, 1267",
        "Ddwy flynedd yn ddiweddarach coronwyd gwaith Llywelyn. Ar 29 Medi 1267, yn Rhyd Chwima, rhyd Trefaldwyn, talodd wrogaeth i Harri III fel Tywysog Cymru. Galwodd Lloyd Gytundeb Trefaldwyn yn ‘fuddugoliaeth ryfeddol i Lywelyn, yng nghyflawnder ei gydnabyddiaeth o’i hawliau’.[[cite:g07-lloyd-montgomery]] Drwy’r cytundeb ildiodd y goron bedwar cantref y Berfeddwlad iddo, ac roedd Robert de Montalt i gael Penarlâg yn ôl, ond nid oedd i godi castell yno am ddeng mlynedd ar hugain.[[cite:t3pb-lloyd2-hawarden]] Am y blynyddoedd hynny roedd Ewloe yn gastell i Dywysog Cymru y derbyniodd coron Lloegr ei hun ei deitl.[[cite:g04-coflein-ewloe,g07-lloyd-montgomery]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Y rhyfel olaf",
        "Daeth ei ddyddiau fel cadarnle Cymreig i ben gyda rhyfel 1277. Y flwyddyn honno dechreuodd Edward I Gastell y Fflint, ychydig ffordd ar hyd yr aber, y castell cyntaf a sefydlodd yn ei ymgyrch yn erbyn Llywelyn.[[cite:fl2-cadw-visit]] Syrthiodd Ewloe i’r Saeson wedi’r rhyfel.[[cite:g04-coflein-ewloe]]",
        "Gerllaw y dechreuodd y rhyfel olaf. Ar noswyl Sul y Blodau 1282 cipiodd Dafydd ap Gruffudd, arglwydd Dinbych a’r Hob, gastell Penarlâg drwy ymosod arno, a chyn hir roedd y wlad gyfan ar dân.[[cite:t3pb-lloyd2-hawarden]] Ddiwedd Mehefin y flwyddyn honno meddiannodd Richard de Grey, gyda chwe gwaywffon, gastell a oedd, ym marn Morris, yn fwyaf tebyg yn Ewloe.[[cite:fl2-morris-1282c]] Bradychwyd y tywysog a syrthiodd ger Llanfair-ym-Muallt, wrth afon Irfon, ar 11 Rhagfyr 1282, a chydag ef daeth oes y tywysogion a adeiladodd yn Ewloe i ben.[[cite:t3pb-lloyd2-hawarden]] Ni ddefnyddiwyd ef fel cadarnle byth wedyn.[[cite:g04-coflein-ewloe]]",
        "-> battle-hawarden.html | Cipio Penarlâg, 1282",
        "-> place-caergwrle-castle.html | Castell Caergwrle, castell Dafydd",
        "## Y delyn arian",
        "Cadwodd Ewloe un cyswllt arall â’r hen fyd Cymreig. Pan ddaeth John Leland drwy Sir y Fflint yn nheyrnasiad Harri VIII, cafodd fod y ‘minus castelet, or pile’ yng Nghastell Ewlo yn eiddo i Hoele, gŵr bonheddig o Sir y Fflint. Yn ôl hen arfer, fel braint a ddaeth iddo gan ei hynafiaid, rhoddai Hoele ‘the bagge of the sylver harpe to the beste harper of North Walys’.[[cite:cb13-leland-ewloe]]",
        "Tybiai Pennant mai Thomas ap Rhisiart ap Hywel, arglwydd Mostyn, oedd yr Hoele hwn, a bod ei deulu wedi dal y fraint honno’n hir.[[cite:cb13-pennant-ewloe]] Felly yn oes y Tuduriaid perthynai’r castell yn y coed i’r teulu a goronai delynorion gorau’r gogledd. Cyfrifid maenor Ewloe yn rhan o faenor yr Wyddgrug, a rhoddodd Harri VIII hi’n ddiweddarach i Peter Stanley, gŵr bonheddig o’i lys.[[cite:cb13-pennant-ewloe]]",
        "## Ewloe heddiw",
        "Heddiw mae Ewloe yn rhestredig Gradd I ac yng ngofal Cadw. Fe’i cyrhaeddir ar droed drwy Barc Gwepra, ac mae’n dal yn rhad ac am ddim i ymweld ag ef, hyd yn oed wedi i’r tir o’i gwmpas gael ei werthu mewn ocsiwn i ffermwr lleol.[[cite:g04-cadw-ewloe-lb,g77-dp-ewloe,g04-cadw-ewloe]] Mae Cadw bellach yn defnyddio’i enw Cymraeg yn Saesneg hefyd: Castell Ewloe.[[cite:g77-gov-cadwnames]]",
        "O fewn ychydig filltiroedd i’w furiau enillodd Owain Gwynedd ei fuddugoliaeth, adenillodd Owain Degeingl, gwnaeth Llywelyn heddwch a rhyfel ym Mhenarlâg, a tharodd Dafydd ergyd gyntaf y rhyfel olaf.[[cite:f2a-lloyd2-1157,t3pb-lloyd2-tegeingl,t3pb-lloyd2-hawarden]] Mae’r cerrig melyn yng nghoed Gwepra yn dal i gadw’r cof amdanynt oll, yn gri o annibyniaeth a godwyd gan ddau dywysog o’r enw Llywelyn.[[cite:g04-cadw-ewloe]]",
        "## Rhagor i’w ddarllen",
        "-> place-flint-castle.html | Castell y Fflint",
        "-> place-hawarden-old-castle.html | Hen Gastell Penarlâg",
        "-> place-dinasbran.html | Dinas Brân",
    ])

LONG["gwrych-castle"] = dict(
    en=[
        "Gwrych Castle stretches along the wooded hillside west of Abergele, its grey towers and battlements looking out over the sea. It is not a medieval castle but a dream of one, begun in 1819 for Lloyd Hesketh Bamford-Hesketh, and Cadw counts it among the finest Picturesque compositions of its date in Britain.[[cite:cb13-cadw-gwrych,g23-cadw-gwrych]] Yet it was built on ground rich in Welsh history, and its builder set that history in stone at his gates.[[cite:cb13-cadw-tanyrogof]]",
        "|| Stands | On a wooded hillside about 1¼ miles west of Abergele[[cite:cb13-cadw-gwrych]]",
        "|| Built | From 1819, for Lloyd Hesketh Bamford-Hesketh, with Thomas Rickman[[cite:cb13-cadw-gwrych,cb13-cadw-tanyrogof]]",
        "|| Towers | Eighteen in all; the Hesketh Tower is about 30 metres high[[cite:cb13-cadw-gwrych,g23-lewis-abergele]]",
        "|| Listed | Grade I, since 1950[[cite:cb13-cadw-gwrych]]",
        "## The Pass of Cefn Ogo",
        "Abergele takes its name from its place near the mouth of the River Gele. The town lies on the great road from Chester to Holyhead, half a mile from the sea.[[cite:g23-lewis-abergele]] Just to the west the limestone hills come down close to the shore, and the road squeezes through the defile of Cefn Ogo, the narrowest pass on this coast.[[cite:f10a-lewis-abergele]] Samuel Lewis wrote that it had been said that on no spot in Wales had more blood been shed than in this pass.[[cite:f10a-lewis-abergele,g23-lewis-abergele]]",
        "High above the road, beyond Gwrych, is the cavern of Cefn Ogo. J. O. Halliwell, who walked here with his family and wrote of it in 1860, found its entrance compared to ‘the portal of a noble cathedral’. Thomas Johnson the botanist had visited it in 1639, and called the hill Garth Gogo.[[cite:cb13-halliwell]] On a hill nearby stood the great camp of Castell Mawr, and on Coppa’r Wylfa, ‘the mount of the watch-tower’, the remains of an ancient British fortress of great strength.[[cite:g23-lewis-abergele]] This coast has been watched and fought over for a very long time.",
        "## The Four Stones at the Gate",
        "Lloyd Hesketh Bamford-Hesketh knew it. At Tan-yr-Ogof Lodge, the castellated gateway by the road, he set four sandstone tablets into the battlements. They remember the history of this strategic place. From left to right they tell of the battle between Harold and Gruffudd ap Llywelyn; the routing of Hugh Lupus on his way to invade Anglesey; the repulse of Henry II by Owain Gwynedd; and the betrayal of Richard II by Henry Percy, Earl of Northumberland.[[cite:cb13-cadw-tanyrogof]]",
        "Three of the four stones remember Welsh victories won in this pass, and the fourth a betrayal that came only a year before the rising of Owain Glyndŵr.[[cite:cb13-cadw-tanyrogof,f10a-lewis-abergele,b3h-ogs-1400]] Each is worth telling.",
        "## Gruffudd ap Llywelyn and Harold",
        "The first stone remembers the eleventh century. Lewis wrote that in the pass of Cefn Ogo Gruffudd ap Llywelyn, king of the Cymry, defeated Harold, who would later be king of England, and drove him back to Rhuddlan.[[cite:g23-lewis-abergele]]",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, king of all Wales",
        "## Hugh of Chester Turned Back",
        "The second stone remembers the Normans. In the reign of William the Conqueror, Lewis wrote, Hugh Lupus, Earl of Chester, was marching through the defile of Cefn Ogo to invade Anglesey when he was attacked by an armed band of Welshmen posted there. After a stubborn battle, 1,100 men were left dead.[[cite:f10a-lewis-abergele]]",
        "The earl did reach Anglesey in the end. In 1098, Pennant wrote, he and Hugh, Earl of Shrewsbury, built a fort at Aber Lleiniog and treated the people harshly. But Magnus, king of Norway, came with his fleet, and the Earl of Shrewsbury fell with an arrow in his eye.[[cite:cb03-pennant-lleiniog]]",
        "## Owain Gwynedd and Henry II",
        "The third stone remembers Owain Gwynedd. When Henry II invaded in 1157, Owain drew back from Flintshire and fortified himself in this pass. He threw back the king’s forces, then retired to Pen-y-parc and effectually checked the invasion, as Lewis tells it.[[cite:f10a-lewis-abergele,g23-lewis-abergele]] It was the same campaign in which the sons of Owain ambushed the king in the woods near Ewloe, and the king scarcely escaped with his life.[[cite:g07-brut-1157]]",
        "-> place-ewloe.html | Ewloe Castle and the battle of 1157",
        "-> person-owain-gwynedd.html | Owain Gwynedd, king of Gwynedd",
        "## Richard II at Penmaen Rhos",
        "The fourth stone remembers 1399. King Richard II was at Conwy when Henry Percy, Earl of Northumberland, came to him and swore at the altar that he meant him no harm. On the road east, near Penmaen Rhos, the king saw the Northumberland banners. He was taken, and brought by way of Rhuddlan to Flint.[[cite:fl2-taylor-1399,f10a-lewis-abergele]] Halliwell, reading the account of a man who rode with the king, thought the capture took place on the ridge of Penmaen Rhos, where Northumberland had drawn up his men ‘under the rough and lofty cliffs of a rock’.[[cite:cb13-halliwell]]",
        "At Flint, Richard gave himself up to Henry Bolingbroke, who soon became Henry IV.[[cite:fl2-taylor-1399]] The next year, on 16 September 1400, Owain Glyndŵr was proclaimed Prince of Wales at Glyndyfrdwy, and within days his men struck at Ruthin, Denbigh, Rhuddlan and Flint.[[cite:b3h-ogs-1400]]",
        "-> place-flint-castle.html | Flint Castle",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## The Old House of Gwrych and a Young Poet",
        "Before the castle there was an older house at Gwrych. When the poet Felicia Dorothea Browne, later Felicia Hemans, was seven years old, her family moved from Liverpool to Gwrych near Abergele. She read eagerly, and in 1808, just after her fourteenth birthday, she published her Juvenile Poems.[[cite:f13b-dwb-hemans,g23-lewis-abergele]] She went on to write almost without a break, and her play The Vespers of Palermo was performed at Covent Garden in 1823.[[cite:f13b-dwb-hemans]]",
        "In her girlhood the hillside was still bare. A traveller’s handbook of 1793 said that Gwrych’s ‘bleak situation calls aloud for plantations to shelter it from the winter’s blast’. By Halliwell’s day the hills had been changed by the many plantations of trees that now covered them.[[cite:cb13-halliwell]]",
        "## Building the Castle",
        "Lloyd Hesketh Bamford-Hesketh had firm ideas. The architect C. A. Busby drew up a castellated scheme for him as early as 1814, but Hesketh set it aside in favour of his own designs. Thomas Rickman was consulted from 1816 and drew a full scheme in 1817, and the foundation stone was laid in 1819.[[cite:cb13-cadw-gwrych]] Rickman is best known for his writings on Gothic architecture.[[cite:cb13-cadw-kingslodge]] The cast-iron windows, in the Perpendicular style, came from John Cragg’s Mersey Iron Foundry, where Rickman had worked on his iron churches in Liverpool.[[cite:cb13-cadw-gwrych]]",
        "Client and architect designed the castle together. The main work was complete by 1822, but Hesketh was still producing designs in the 1850s. The walls belong to three or more different campaigns, and many of the lesser turrets and bastions were still being added well into the second half of the nineteenth century.[[cite:cb13-cadw-tanyrogof]] Henry Kennedy built part of the east front and the upper courtyard in the 1840s and 1850s.[[cite:cb13-cadw-gwrych]]",
        "## Eighteen Towers",
        "Gwrych is built of the local grey limestone, with slate roofs. Its heart has large traceried windows and is broken up by towers and turrets, the chief of them the Hesketh Tower, about thirty metres high. Round it runs a mass of towers, round and square, along great curtain walls. They are placed at random for the sake of the picture, and many are only shells. There are eighteen in all.[[cite:cb13-cadw-gwrych]]",
        "Lewis, writing in 1849, gave the front as more than 480 yards long, with eighteen embattled towers.[[cite:g23-lewis-abergele]] Today the whole frontage, with the terraces on either side, is said to stretch for over three-quarters of a mile.[[cite:cb13-cadw-gwrych]] The main block is set into the hillside, three storeys high over a basement at the front and a single storey behind, round a small inner courtyard. A stable yard stands to the south-west, its buildings set round a quadrangle in the same castle style.[[cite:cb13-cadw-gwrych]]",
        "## Inside the Castle",
        "Hesketh’s granddaughter married the twelfth Earl of Dundonald, and in about 1914 the architect C. E. Elcock made changes for Lord and Lady Dundonald.[[cite:cb13-cadw-gwrych]] From those years come the stone chimneypiece in the entrance hall, made in imitation of early seventeenth-century work, and the dining room in a heavy late seventeenth-century style, with a splayed bay window and a coved ceiling hung with plaster garlands.[[cite:cb13-cadw-gwrych]]",
        "A grand staircase of fifty-two steps climbs in three flights. The windows once glowed with stained glass by George Lyon, J. Alexander Forrest, Ward & Nixon and Ward & Hughes, but nearly all of it has been lost, and the staircase has lost its marble dado and its wrought-iron balustrade.[[cite:cb13-cadw-gwrych]]",
        "## The Lodges and the Park",
        "Gwrych was meant to be seen from the road. Its boundary wall, with lodges and gates, probably followed the completion of the main building in about 1822, and work went on until about 1850.[[cite:cb13-cadw-kingslodge]] The King’s Lodge, also called the Abergele Lodge, was the main entrance to the park. Its twin drum towers were built in the manner of the Edwardian castles of North Wales, and the family arms are carved over the outer gate.[[cite:cb13-cadw-kingslodge]]",
        "Tan-yr-Ogof Lodge, with the four stones, has a tall castellated wall about ten metres high, with drum towers on each side, and from it low battlemented walls run along the road and up into the hill.[[cite:cb13-cadw-tanyrogof]] Both lodges are listed Grade II*.[[cite:cb13-cadw-tanyrogof,cb13-cadw-kingslodge]]",
        "## A Refuge in the War",
        "Gwrych has a quieter story too, and a kind one. During the Second World War about two hundred Jewish refugee children who had come to Britain on the Kindertransport lived at the castle. Lord Dundonald offered it rent-free, and the Gwrych Castle Agricultural Training Centre opened on 31 August 1939 with 180 children.[[cite:n0212b-nation-gwrych]]",
        "The children divided their days between farm work and study. In December 1940 the castle hosted the first national gathering of Bnei Akiva. When Isidore Wartski, mayor of Bangor, visited in February 1940, he praised the excellent friendships the young people had made with their neighbours, and the Jewish community of Llandudno raised money and clothing for them. The centre closed in 1941.[[cite:n0212b-nation-gwrych]]",
        "## Gwrych Today",
        "Gwrych Castle was listed Grade I on 27 October 1950. Cadw calls it a magnificent large-scale example of a Romantic castellated mansion, important for the way it sits in its setting, and one of the finest Picturesque compositions of its date in Britain.[[cite:cb13-cadw-gwrych,g23-cadw-gwrych]] Its interior suffered much from neglect in later years, but the great front still climbs the hillside above Abergele.[[cite:cb13-cadw-gwrych]]",
        "And at its gate the four stones still speak of Gruffudd ap Llywelyn, of the men who stood against Hugh of Chester, of Owain Gwynedd, and of the king taken at Penmaen Rhos. A castle that never saw a battle keeps the memory of the battles fought below it.[[cite:cb13-cadw-tanyrogof]]",
        "-> town-abergele.html | Abergele",
        "## More to Read",
        "-> place-rhuddlan.html | Rhuddlan Castle",
        "-> place-caergwrle-castle.html | Caergwrle Castle",
    ],
    cy=[
        "Mae Castell Gwrych yn ymestyn ar hyd y llethr coediog i’r gorllewin o Abergele, a’i dyrau llwyd a’i furfylchau’n edrych allan dros y môr. Nid castell canoloesol mohono ond breuddwyd am un, a ddechreuwyd yn 1819 i Lloyd Hesketh Bamford-Hesketh, ac mae Cadw yn ei gyfrif ymhlith cyfansoddiadau Darluniaidd gorau ei gyfnod ym Mhrydain.[[cite:cb13-cadw-gwrych,g23-cadw-gwrych]] Eto fe’i codwyd ar dir sy’n llawn o hanes Cymru, a gosododd ei adeiladydd yr hanes hwnnw mewn carreg wrth ei byrth.[[cite:cb13-cadw-tanyrogof]]",
        "|| Saif | Ar lethr coediog tua milltir a chwarter i’r gorllewin o Abergele[[cite:cb13-cadw-gwrych]]",
        "|| Codwyd | O 1819, i Lloyd Hesketh Bamford-Hesketh, gyda Thomas Rickman[[cite:cb13-cadw-gwrych,cb13-cadw-tanyrogof]]",
        "|| Tyrau | Deunaw i gyd; mae Tŵr Hesketh tua 30 metr o uchder[[cite:cb13-cadw-gwrych,g23-lewis-abergele]]",
        "|| Rhestredig | Gradd I, er 1950[[cite:cb13-cadw-gwrych]]",
        "## Bwlch Cefn Ogo",
        "Mae Abergele yn cael ei henw o’i lle ger aber afon Gele. Saif y dref ar y ffordd fawr o Gaer i Gaergybi, hanner milltir o’r môr.[[cite:g23-lewis-abergele]] Ychydig i’r gorllewin daw’r bryniau calchfaen i lawr yn agos at y lan, ac mae’r ffordd yn gwasgu drwy fwlch Cefn Ogo, y bwlch culaf ar yr arfordir hwn.[[cite:f10a-lewis-abergele]] Ysgrifennodd Samuel Lewis y dywedid na thywalltwyd mwy o waed ar unrhyw lecyn yng Nghymru nag yn y bwlch hwn.[[cite:f10a-lewis-abergele,g23-lewis-abergele]]",
        "Yn uchel uwchben y ffordd, y tu hwnt i Wrych, mae ogof Cefn Ogo. Cafodd J. O. Halliwell, a gerddodd yma gyda’i deulu ac a ysgrifennodd amdano yn 1860, fod ei mynedfa wedi’i chymharu â ‘phorth eglwys gadeiriol urddasol’. Ymwelasai Thomas Johnson y botanegydd â hi yn 1639, a galw’r bryn yn Garth Gogo.[[cite:cb13-halliwell]] Ar fryn gerllaw safai gwersyll mawr Castell Mawr, ac ar Goppa’r Wylfa, ‘bryn y tŵr gwylio’, olion caer Frythonig hynafol o gryfder mawr.[[cite:g23-lewis-abergele]] Bu gwylio ac ymladd ar yr arfordir hwn am amser maith iawn.",
        "## Y pedair carreg wrth y porth",
        "Gwyddai Lloyd Hesketh Bamford-Hesketh hynny. Ym Mhorthordy Tan-yr-Ogof, y porth castellog wrth y ffordd, gosododd bedair llech dywodfaen yn y murfylchau. Maent yn cofio hanes y lle strategol hwn. O’r chwith i’r dde maent yn sôn am y frwydr rhwng Harold a Gruffudd ap Llywelyn; am chwalu Hugh Lupus ar ei ffordd i oresgyn Môn; am yrru Harri II yn ôl gan Owain Gwynedd; ac am fradychu Rhisiart II gan Henry Percy, Iarll Northumberland.[[cite:cb13-cadw-tanyrogof]]",
        "Mae tair o’r pedair carreg yn cofio buddugoliaethau Cymreig yn y bwlch hwn, a’r bedwaredd yn cofio brad a ddaeth flwyddyn yn unig cyn gwrthryfel Owain Glyndŵr.[[cite:cb13-cadw-tanyrogof,f10a-lewis-abergele,b3h-ogs-1400]] Mae pob un yn werth ei hadrodd.",
        "## Gruffudd ap Llywelyn a Harold",
        "Mae’r garreg gyntaf yn cofio’r unfed ganrif ar ddeg. Ysgrifennodd Lewis i Ruffudd ap Llywelyn, brenin y Cymry, drechu Harold, a ddaeth yn frenin Lloegr yn ddiweddarach, ym mwlch Cefn Ogo, a’i yrru’n ôl i Ruddlan.[[cite:g23-lewis-abergele]]",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, brenin Cymru gyfan",
        "## Troi Hugh o Gaer yn ôl",
        "Mae’r ail garreg yn cofio’r Normaniaid. Yn nheyrnasiad Gwilym Goncwerwr, ysgrifennodd Lewis, roedd Hugh Lupus, Iarll Caer, yn gorymdeithio drwy fwlch Cefn Ogo i oresgyn Môn pan ymosododd mintai arfog o Gymry a oedd yn aros yno arno. Wedi brwydr ystyfnig gadawyd 1,100 o wŷr yn farw.[[cite:f10a-lewis-abergele]]",
        "Cyrhaeddodd yr iarll Fôn yn y diwedd. Yn 1098, ysgrifennodd Pennant, cododd ef a Hugh, Iarll Amwythig, gaer yn Aber Lleiniog a thrin y bobl yn llym. Ond daeth Magnus, brenin Norwy, â’i lynges, a syrthiodd Iarll Amwythig â saeth yn ei lygad.[[cite:cb03-pennant-lleiniog]]",
        "## Owain Gwynedd a Harri II",
        "Mae’r drydedd garreg yn cofio Owain Gwynedd. Pan oresgynnodd Harri II yn 1157, ciliodd Owain o Sir y Fflint a chaerogi ei hun yn y bwlch hwn. Gyrrodd luoedd y brenin yn ôl, ac yna encilio i Ben-y-parc ac atal y goresgyniad yn effeithiol, fel yr adrodda Lewis.[[cite:f10a-lewis-abergele,g23-lewis-abergele]] Yr un ymgyrch oedd hon ag un y cyrch gan feibion Owain ar y brenin yn y coed ger Ewloe, pan mai prin y dihangodd y brenin â’i fywyd.[[cite:g07-brut-1157]]",
        "-> place-ewloe.html | Castell Ewloe a brwydr 1157",
        "-> person-owain-gwynedd.html | Owain Gwynedd, brenin Gwynedd",
        "## Rhisiart II ym Mhenmaen Rhos",
        "Mae’r bedwaredd garreg yn cofio 1399. Roedd y Brenin Rhisiart II yng Nghonwy pan ddaeth Henry Percy, Iarll Northumberland, ato a thyngu wrth yr allor nad oedd yn bwriadu niwed iddo. Ar y ffordd tua’r dwyrain, ger Penmaen Rhos, gwelodd y brenin faneri Northumberland. Fe’i daliwyd, a’i ddwyn drwy Ruddlan i’r Fflint.[[cite:fl2-taylor-1399,f10a-lewis-abergele]] Tybiai Halliwell, wrth ddarllen hanes gŵr a farchogai gyda’r brenin, mai ar gefnen Penmaen Rhos y digwyddodd y dal, lle gosodasai Northumberland ei wŷr ‘dan glogwyni garw ac uchel craig’.[[cite:cb13-halliwell]]",
        "Yn y Fflint ildiodd Rhisiart i Henry Bolingbroke, a ddaeth yn fuan yn Harri IV.[[cite:fl2-taylor-1399]] Y flwyddyn ganlynol, ar 16 Medi 1400, cyhoeddwyd Owain Glyndŵr yn Dywysog Cymru yng Nglyndyfrdwy, ac o fewn dyddiau trawodd ei wŷr Ruthun, Dinbych, Rhuddlan a’r Fflint.[[cite:b3h-ogs-1400]]",
        "-> place-flint-castle.html | Castell y Fflint",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## Hen dŷ Gwrych a bardd ifanc",
        "Cyn y castell roedd tŷ hŷn yng Ngwrych. Pan oedd y bardd Felicia Dorothea Browne, Felicia Hemans yn ddiweddarach, yn saith oed, symudodd ei theulu o Lerpwl i Wrych ger Abergele. Darllenai’n awchus, ac yn 1808, ychydig wedi ei phen-blwydd yn bedair ar ddeg, cyhoeddodd ei Juvenile Poems.[[cite:f13b-dwb-hemans,g23-lewis-abergele]] Aeth ymlaen i ysgrifennu bron yn ddi-dor, a pherfformiwyd ei drama The Vespers of Palermo yn Covent Garden yn 1823.[[cite:f13b-dwb-hemans]]",
        "Pan oedd hi’n ferch ifanc roedd y llethr yn foel o hyd. Dywedodd llawlyfr i deithwyr yn 1793 fod ‘safle llwm’ Gwrych yn galw’n uchel am blanhigfeydd i’w gysgodi rhag gwynt y gaeaf. Erbyn dydd Halliwell roedd y bryniau wedi’u newid gan y planhigfeydd coed niferus a oedd yn eu gorchuddio bellach.[[cite:cb13-halliwell]]",
        "## Codi’r castell",
        "Roedd gan Lloyd Hesketh Bamford-Hesketh syniadau pendant. Lluniodd y pensaer C. A. Busby gynllun castellog iddo mor gynnar ag 1814, ond rhoddodd Hesketh ef heibio er mwyn ei gynlluniau ei hun. Ymgynghorwyd â Thomas Rickman o 1816 a lluniodd gynllun llawn yn 1817, a gosodwyd y garreg sylfaen yn 1819.[[cite:cb13-cadw-gwrych]] Mae Rickman yn fwyaf adnabyddus am ei ysgrifau ar bensaernïaeth Gothig.[[cite:cb13-cadw-kingslodge]] Daeth y ffenestri haearn bwrw, ar y dull Perpendicwlar, o ffowndri John Cragg ar Lannau Merswy, lle bu Rickman yn gweithio ar ei eglwysi haearn yn Lerpwl.[[cite:cb13-cadw-gwrych]]",
        "Cynlluniodd y perchennog a’r pensaer y castell gyda’i gilydd. Roedd y prif waith wedi’i orffen erbyn 1822, ond roedd Hesketh yn dal i lunio cynlluniau yn yr 1850au. Perthyn y muriau i dair ymgyrch wahanol neu fwy, ac roedd llawer o’r tyredau a’r bastiynau llai yn dal i gael eu hychwanegu ymhell i ail hanner y bedwaredd ganrif ar bymtheg.[[cite:cb13-cadw-tanyrogof]] Cododd Henry Kennedy ran o’r wyneb dwyreiniol a’r cwrt uchaf yn yr 1840au a’r 1850au.[[cite:cb13-cadw-gwrych]]",
        "## Deunaw tŵr",
        "Codwyd Gwrych o’r calchfaen llwyd lleol, â thoeau llechi. Mae ffenestri addurnog mawr yn ei galon, ac mae tyrau a thyredau’n ei dorri, a’r pennaf ohonynt yw Tŵr Hesketh, tua deg metr ar hugain o uchder. O’i gwmpas mae llu o dyrau, crwn a sgwâr, ar hyd llenfuriau mawr. Fe’u gosodwyd ar hap er mwyn y darlun, ac nid yw llawer ohonynt ond cregyn. Mae deunaw i gyd.[[cite:cb13-cadw-gwrych]]",
        "Rhoddodd Lewis, yn ysgrifennu yn 1849, hyd y blaen fel mwy na 480 llath, â deunaw tŵr murfylchog.[[cite:g23-lewis-abergele]] Heddiw dywedir bod y blaen cyfan, gyda’r terasau bob ochr, yn ymestyn dros dri chwarter milltir.[[cite:cb13-cadw-gwrych]] Mae’r prif floc wedi’i osod yn y llethr, yn dri llawr uwchben islawr yn y blaen ac un llawr yn y cefn, o gwmpas cwrt mewnol bychan. Mae iard stablau i’r de-orllewin, a’i hadeiladau o gwmpas pedrongl yn yr un dull castellog.[[cite:cb13-cadw-gwrych]]",
        "## Y tu mewn i’r castell",
        "Priododd wyres Hesketh â deuddegfed Iarll Dundonald, a thua 1914 gwnaeth y pensaer C. E. Elcock newidiadau i’r Arglwydd a’r Arglwyddes Dundonald.[[cite:cb13-cadw-gwrych]] O’r blynyddoedd hynny y daw’r simnai garreg yn y neuadd fynediad, a wnaed i ddynwared gwaith dechrau’r ail ganrif ar bymtheg, a’r ystafell fwyta yn null trwm diwedd yr ail ganrif ar bymtheg, â ffenestr fae a nenfwd crwm a garlantau plastr arno.[[cite:cb13-cadw-gwrych]]",
        "Mae grisiau mawr o ddeuddeg gris a deugain yn dringo mewn tair rhes. Unwaith disgleiriai’r ffenestri â gwydr lliw gan George Lyon, J. Alexander Forrest, Ward & Nixon a Ward & Hughes, ond collwyd bron y cyfan ohono, ac mae’r grisiau wedi colli eu dado marmor a’u canllaw haearn gyr.[[cite:cb13-cadw-gwrych]]",
        "## Y porthordai a’r parc",
        "Bwriadwyd i Wrych gael ei weld o’r ffordd. Mae’n debyg i’r mur terfyn, â’i borthordai a’i byrth, ddilyn cwblhau’r prif adeilad tua 1822, a pharhaodd y gwaith hyd tua 1850.[[cite:cb13-cadw-kingslodge]] Porthordy’r Brenin, a elwir hefyd yn Borthordy Abergele, oedd prif fynedfa’r parc. Codwyd ei dyrau crwn deuol yn null cestyll Edwardaidd Gogledd Cymru, ac mae arfau’r teulu wedi’u cerfio uwchben y porth allanol.[[cite:cb13-cadw-kingslodge]]",
        "Mae gan Borthordy Tan-yr-Ogof, gyda’r pedair carreg, fur castellog uchel tua deg metr o uchder, â thyrau crwn bob ochr, ac ohono mae muriau murfylchog isel yn rhedeg ar hyd y ffordd ac i fyny i’r bryn.[[cite:cb13-cadw-tanyrogof]] Mae’r ddau borthordy’n rhestredig Gradd II*.[[cite:cb13-cadw-tanyrogof,cb13-cadw-kingslodge]]",
        "## Lloches yn y rhyfel",
        "Mae gan Wrych stori dawelach hefyd, a stori garedig. Yn ystod yr Ail Ryfel Byd bu tua dau gant o blant Iddewig, ffoaduriaid a ddaethai i Brydain ar y Kindertransport, yn byw yn y castell. Cynigiodd yr Arglwydd Dundonald ef yn ddi-rent, ac agorodd Canolfan Hyfforddi Amaethyddol Castell Gwrych ar 31 Awst 1939 gyda 180 o blant.[[cite:n0212b-nation-gwrych]]",
        "Rhannai’r plant eu dyddiau rhwng gwaith fferm ac astudio. Ym mis Rhagfyr 1940 cynhaliwyd cynulliad cenedlaethol cyntaf Bnei Akiva yn y castell. Pan ymwelodd Isidore Wartski, maer Bangor, ym mis Chwefror 1940, canmolodd y cyfeillgarwch rhagorol a wnaethai’r bobl ifanc â’u cymdogion, a chododd cymuned Iddewig Llandudno arian a dillad iddynt. Caeodd y ganolfan yn 1941.[[cite:n0212b-nation-gwrych]]",
        "## Gwrych heddiw",
        "Rhestrwyd Castell Gwrych yn Radd I ar 27 Hydref 1950. Mae Cadw yn ei alw’n enghraifft odidog ar raddfa fawr o blasty castellog Rhamantaidd, pwysig am y modd y mae’n eistedd yn ei safle, ac yn un o gyfansoddiadau Darluniaidd gorau ei gyfnod ym Mhrydain.[[cite:cb13-cadw-gwrych,g23-cadw-gwrych]] Dioddefodd y tu mewn yn fawr gan esgeulustod yn y blynyddoedd diweddarach, ond mae’r blaen mawr yn dal i ddringo’r llethr uwchben Abergele.[[cite:cb13-cadw-gwrych]]",
        "Ac wrth ei borth mae’r pedair carreg yn dal i sôn am Ruffudd ap Llywelyn, am y gwŷr a safodd yn erbyn Hugh o Gaer, am Owain Gwynedd, ac am y brenin a ddaliwyd ym Mhenmaen Rhos. Mae castell na welodd frwydr erioed yn cadw’r cof am y brwydrau a ymladdwyd islaw iddo.[[cite:cb13-cadw-tanyrogof]]",
        "-> town-abergele.html | Abergele",
        "## Rhagor i’w ddarllen",
        "-> place-rhuddlan.html | Castell Rhuddlan",
        "-> place-caergwrle-castle.html | Castell Caergwrle",
    ])

PLACES = [
    ("caergwrle-castle", "Caergwrle Castle", "Castell Caergwrle", "medieval", 53.1078, -3.0366, "1278", "castle", "",
     "Dafydd ap Gruffudd’s castle on a rock above the Alyn, the last castle built by a native prince of Wales, from which he struck the first blow of the war of 1282.",
     "Castell Dafydd ap Gruffudd ar graig uwchben Alun, y castell olaf a godwyd gan un o dywysogion brodorol Cymru, ac oddi yno y trawodd ergyd gyntaf rhyfel 1282."),
    ("cefnllys-castle", "Cefnllys Castle", "Castell Cefnllys", "medieval", 52.2429, -3.3379, "1240s", "castle", "",
     "Roger Mortimer’s castle on a hill in a loop of the Ithon, taken by the men of Maelienydd in 1262 for Llywelyn ap Gruffudd and burned by Owain Glyndŵr in 1406.",
     "Castell Roger Mortimer ar fryn mewn dolen o Ieithon, a gipiwyd gan wŷr Maelienydd yn 1262 dros Lywelyn ap Gruffudd ac a losgwyd gan Owain Glyndŵr yn 1406."),
    ("gwrych-castle", "Gwrych Castle", "Castell Gwrych", "industrial", 53.283, -3.609, "1819", "castle", "",
     "Lloyd Hesketh Bamford-Hesketh’s great castellated house of eighteen towers above Abergele, whose gate stones remember the battles of the pass of Cefn Ogo.",
     "Plasty castellog mawr Lloyd Hesketh Bamford-Hesketh, â deunaw tŵr, uwchben Abergele, a’i gerrig porth yn cofio brwydrau bwlch Cefn Ogo."),
]

PHOTOS = {
    "caergwrle-castle": ("Castell Caergwrle Castle ger Wrecsam Wrexham North Wales 44.JPG", "The broken towers of Caergwrle Castle on their rock above the Alyn",
                         "Tyrau drylliedig Castell Caergwrle ar eu craig uwchben Alun", "Llywelyn2000, CC BY-SA 4.0"),
    "cefnllys-castle": ("Across the Ithon valley to Castle Bank - geograph.org.uk - 1590185 crop.jpg", "Across the Ithon valley to the hill of Cefnllys Castle",
                        "Dros ddyffryn Ieithon at fryn Castell Cefnllys", "Andrew Hill, CC BY-SA 2.0"),
    "gwrych-castle": ("Gwrych_Castle,_Denbighshire.jpeg", "Gwrych Castle on its hillside above Abergele, an old engraving",
                      "Castell Gwrych ar ei lethr uwchben Abergele, hen engrafiad", "Thomas Jeavons, engraver, public domain"),
}
