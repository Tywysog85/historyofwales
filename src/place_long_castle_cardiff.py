"""Castell Caerdydd, Cardiff Castle: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute
page, with more pages on its sieges, builders and people). Same format as src/place_long.py; the place id is
"cardiff-castle" (new in src/places2.py), so the page is place-cardiff-castle.html.

The new sources for the whole Cardiff set (the castle, the Roman forts, Ifor Bach, Owain Glyndŵr's taking of Cardiff)
are all kept here, prefix cf-. The older keys (g08-, g19-, g31-, g43-, b3h-, k5- ...) stay where they were and are reused.
House rules (EDITORIAL.md): proud of the Welsh who fought for their land, plain about the Norman lords; longbowmen,
not archers; kings are kings."""
from person_long_common import src

LONG, CITES = {}, {}

_CLARK = "https://archive.org/stream/mediaevalmilitar01claruoft/mediaevalmilitar01claruoft_djvu.txt"
_MORGAN = "https://archive.org/stream/landofmorganbein00clarrich/landofmorganbein00clarrich_djvu.txt"
_LL2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LL1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_GERALD = "https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt"
_MARGAM = "https://archive.org/stream/annalesmonastici01unse/annalesmonastici01unse_djvu.txt"
_WARD = "https://archive.org/stream/sim_archaeologia-tracts-relating-to-antiquity_1900_57/sim_archaeologia-tracts-relating-to-antiquity_1900_57_djvu.txt"
_HAV = "https://archive.org/stream/cu31924028052078/cu31924028052078_djvu.txt"
_WY1 = "https://archive.org/stream/historyofengland01wyliuoft/historyofengland01wyliuoft_djvu.txt"
_WY2 = "https://archive.org/stream/historyofengland02wyliuoft/historyofengland02wyliuoft_djvu.txt"
_CR1 = "https://archive.org/details/cu31924091779144"
_CR4 = "https://archive.org/details/cu31924091779227"
_CR5 = "https://archive.org/details/cardiffrecordsbe05card"
_CC = "https://www.cardiffcastle.com/"

_LL_BY = ("J. E. Lloyd, Longmans, 1911", "J. E. Lloyd, Longmans, 1911")
_CLARK_BY = ("G. T. Clark, Wyman and Sons, 1884", "G. T. Clark, Wyman and Sons, 1884")
_MORGAN_BY = ("G. T. Clark, Whiting and Co., 1883", "G. T. Clark, Whiting and Co., 1883")
_WARD_BY = ("John Ward, Archaeologia, vol. 57, Society of Antiquaries of London, 1901",
            "John Ward, Archaeologia, cyf. 57, Cymdeithas Hynafiaethwyr Llundain, 1901")
_HAV_BY = ("F. Haverfield, Honourable Society of Cymmrodorion, 1910", "F. Haverfield, Anrhydeddus Gymdeithas y Cymmrodorion, 1910")
_WY_BY = ("James Hamilton Wylie, Longmans, 1884–1894", "James Hamilton Wylie, Longmans, 1884–1894")
_CR_BY = ("ed. J. Hobson Matthews for the Corporation of Cardiff, 1898–1911", "gol. J. Hobson Matthews i Gorfforaeth Caerdydd, 1898–1911")
_CC_BY = ("Cardiff Castle (Cardiff Council)", "Castell Caerdydd (Cyngor Caerdydd)")


def _s(key, short_en, short_cy, title, by, note, url):
    CITES[key] = src(short_en, short_cy, title, by[0], by[1], note[0], note[1], url=url)


def _cc(key, path, title, note):
    _s(key, "Cardiff Castle", "Castell Caerdydd", title, _CC_BY, note, _CC + path)


# ---------- G. T. Clark, the castle as it stood before Burges finished ----------
_s("cf-clark-lords", "Clark, Military Architecture", "Clark, Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, ‘Cardiff Castle, Glamorgan’, pp. 336–337", _CLARK_BY,
   ("The castle was the inheritance and occasional home of great barons from the reign of Rufus to that of Henry VI; "
    "probably a Roman castrum, it was won about 1090 by Robert Fitzhamon and made the head of his lordship of Glamorgan; "
    "Mabel his heiress married Robert, Earl of Gloucester, the reputed builder of the Norman parts; then Earl William "
    "(d. 1173 by Clark’s reckoning), John as husband of Isabel, the de Clares for nearly a century, and the Despensers; "
    "Thomas Despenser, made earl of Gloucester in 1397, was beheaded in 1400; Isabel Despenser, the final heiress, was born "
    "at Cardiff Castle and married in turn the two cousins Richard Beauchamp, earl of Worcester, and Richard Beauchamp, "
    "earl of Warwick; then Richard Neville, earl of Warwick, and after 1471 Richard, duke of Gloucester, later Richard III; "
    "after Bosworth it went to the Crown, then to Jasper Tudor, duke of Bedford, until his death in 1495; Henry VII and his "
    "son leased the lordship to Charles Somerset, who was living at Cardiff in 1513; Edward VI granted the castle to "
    "William Herbert, first of the new earls of Pembroke, in whose heirs the whole has since remained.",
    "Bu’r castell yn etifeddiaeth ac yn gartref achlysurol i farwniaid mawr o deyrnasiad Gwilym Goch hyd Harri VI; caer "
    "Rufeinig yn ôl pob tebyg, fe’i henillwyd tua 1090 gan Robert Fitzhamon a’i wneud yn ben ar ei arglwyddiaeth ym "
    "Morgannwg; priododd Mabel ei aeres â Robert, iarll Caerloyw, y dywedir mai ef a gododd y rhannau Normanaidd; wedyn yr "
    "iarll Wiliam, John yn ŵr i Isabel, teulu de Clare am bron i ganrif, a’r Despenseriaid; dienyddiwyd Thomas Despenser yn "
    "1400; ganed Isabel Despenser, yr aeres olaf, yng Nghastell Caerdydd a phriododd yn eu tro ddau gefnder o’r enw Richard "
    "Beauchamp, iarll Caerwrangon ac iarll Warwick; wedyn Richard Neville, ac ar ôl 1471 Richard, dug Caerloyw, Richard III "
    "wedi hynny; ar ôl Bosworth aeth i’r Goron, yna i Siasbar Tudur hyd ei farw yn 1495; prydlesodd Harri VII a’i fab yr "
    "arglwyddiaeth i Charles Somerset, a oedd yn byw yng Nghaerdydd yn 1513; rhoddodd Edward VI y castell i William Herbert, "
    "y cyntaf o ieirll newydd Penfro, a’r cyfan wedi aros yn llinach ei etifeddion."), _CLARK)
_s("cf-clark-fabric", "Clark, Military Architecture", "Clark, Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, ‘Cardiff Castle, Glamorgan’, pp. 337–343", _CLARK_BY,
   ("The castle stands on the gravel plain between the Taff and the Rhymney, about 200 yards from the Taff, at its lowest "
    "ordinary ford, a position with a river in front and behind and the sea close on the south; nearly square, 200 by 216 "
    "yards; the west and part of the south sides are walls 40 feet high and 10 feet thick, probably the work of Earl Robert; "
    "close west of the south gate is the Black Tower, with two prisons in its lowest storey called Stavell y Oged and "
    "Stavell Wen; the mound rises 32 feet from a base 60 yards across and is crowned by the shell keep, called by Leland "
    "the White Tower, of twelve nearly equal sides, 80 feet across, its wall 9 feet thick and 30 feet high, probably the "
    "work of Earl Robert, its gate-tower the work of Isabel Beauchamp or her Warwick husband; the cluster of towers on the "
    "south slope of the mound was the reputed scene of Robert Curthose’s imprisonment; the great cross wall from the keep "
    "to the Black Tower was probably added by an early de Clare after the successful attack of Ivor Bach; the octagonal "
    "tower of the lodgings, 75 feet high, machicolated and with grotesque heads, much like Guy’s Tower at Warwick, was "
    "probably built between 1425 and 1439 when Richard, earl of Warwick, was lord of Cardiff; a vaulted bay of the hall "
    "bears the painted arms of Richard, earl of Warwick, and Isabel Despenser, who built these turrets.",
    "Saif y castell ar y gwastad graean rhwng Taf a Rhymni, tua 200 llath o afon Taf, wrth ei rhyd isaf arferol, gydag afon "
    "o’i flaen a’r tu ôl iddo a’r môr yn agos i’r de; bron yn sgwâr, 200 wrth 216 llath; muriau 40 troedfedd o uchder a 10 "
    "troedfedd o drwch yw’r ochr orllewinol a rhan o’r ochr ddeheuol, gwaith yr iarll Robert yn ôl pob tebyg; i’r gorllewin "
    "o’r porth deheuol saif y Tŵr Du, gyda dau garchar yn ei lawr isaf a elwid Stavell y Oged a Stavell Wen; cyfyd y mwnt 32 "
    "troedfedd o sylfaen 60 llath ar draws, a’r gorthwr cragen ar ei ben, a alwodd Leland y Tŵr Gwyn, o ddeuddeg ochr, 80 "
    "troedfedd ar draws, ei fur 9 troedfedd o drwch a 30 o uchder; yn y clwstwr o dyrau ar lethr deheuol y mwnt, yn ôl yr "
    "hanes, y carcharwyd Robert Curthose; ychwanegwyd y mur croes mawr o’r gorthwr i’r Tŵr Du gan un o’r de Clare cynnar, "
    "mae’n debyg, ar ôl ymosodiad llwyddiannus Ifor Bach; codwyd tŵr wythonglog y llety, 75 troedfedd o uchder, rhwng 1425 "
    "a 1439 yn ôl pob tebyg, pan oedd Richard, iarll Warwick, yn arglwydd Caerdydd; mae arfau Richard ac Isabel Despenser "
    "wedi’u peintio ar gromen un o fwâu’r neuadd."), _CLARK)

# ---------- Clark, The Land of Morgan ----------
_s("cf-morgan-curthose", "Clark, The Land of Morgan", "Clark, The Land of Morgan",
   "The Land of Morgan: being a contribution towards the history of the lordship of Glamorgan, pp. 47–48", _MORGAN_BY,
   ("Earl Robert, known to have built Bristol Castle, is reported also to have built that of Cardiff, and the polygonal "
    "keep and outer wall agree with that tradition; in 1126 Duke Robert was taken from Devizes into the earl’s charge, "
    "lodged first at Bristol and very soon afterwards at Cardiff, where he died in 1134, having, it is said, lost his "
    "eyesight; the keep is the only part now standing that could then have been built, and the tower named after him is "
    "later; Earl Robert founded Margam Abbey in 1147.",
    "Dywedir i’r iarll Robert, a gododd Gastell Bryste, godi castell Caerdydd hefyd, ac mae’r gorthwr amlochrog a’r mur "
    "allanol yn cytuno â’r traddodiad; yn 1126 symudwyd y Dug Robert o Devizes i ofal yr iarll, a’i letya ym Mryste ac yn "
    "fuan wedyn yng Nghaerdydd, lle bu farw yn 1134, wedi colli ei olwg, meddir; y gorthwr yw’r unig ran sy’n sefyll a allai "
    "fod wedi’i chodi bryd hynny; sefydlodd yr iarll Robert Abaty Margam yn 1147."), _MORGAN)
_s("cf-morgan-ivor", "Clark, The Land of Morgan", "Clark, The Land of Morgan",
   "The Land of Morgan: being a contribution towards the history of the lordship of Glamorgan, pp. 56–57, 62, 71", _MORGAN_BY,
   ("A great event of Earl William’s time, by the Welsh chronicles, was his war with Ivor ap Meyric, or Ivor Bach, lord of "
    "Senghenydd, whom the earl threatened to deprive; his stronghold seems to have been on the high ground above the later "
    "Castell Coch, overlooking the plain of Cardiff; Cardiff Castle had a wall 40 feet high and 11 feet thick, 120 "
    "men-at-arms, a large body of longbowmen and a strong watch, with paid soldiers in the town; Ivor and his Welshmen scaled "
    "the wall at night, carried the earl, countess and son off to the hills and dictated his own terms; ‘a marvel of "
    "audacity’; his descendants long remained the mesne lords of Senghenydd and still held land about Merthyr, Morlais, "
    "Van, Eglwysilan and Llanishen; the raid probably led a century later to the building of Whitchurch, Castell Coch and "
    "Morlais; in 1175–6 Griffith ap Ivor Bach of Senghenydd came with Rhys ap Gruffydd to Henry II at Gloucester; in 1211 "
    "the Welsh under Cadwalon ap Ivor Bach burnt and plundered Glamorgan.",
    "Un o ddigwyddiadau mawr dyddiau’r iarll Wiliam, yn ôl y croniclau Cymraeg, oedd ei ryfel ag Ifor ap Meurig, neu Ifor "
    "Bach, arglwydd Senghennydd, y bygythiodd yr iarll ei ddifeddiannu; mae’n debyg fod ei gadarnle ar y tir uchel uwchben "
    "Castell Coch, yn edrych dros wastad Caerdydd; roedd gan Gastell Caerdydd fur 40 troedfedd o uchder ac 11 o drwch, 120 o "
    "wŷr arfog, llu o saethwyr bwa hir a gwyliadwriaeth gref; dringodd Ifor a’i Gymry’r mur liw nos, cludo’r iarll, yr iarlles a’u "
    "mab i’r bryniau a gosod ei delerau ei hun; ‘rhyfeddod o hyfdra’; bu ei ddisgynyddion yn arglwyddi Senghennydd am amser "
    "hir, gyda thir o gwmpas Merthyr, Morlais, y Fan, Eglwysilan a Llanisien; yn ôl Clark arweiniodd y cyrch at godi "
    "Whitchurch, Castell Coch a Morlais ganrif yn ddiweddarach; yn 1175–6 daeth Gruffudd ab Ifor Bach o Senghennydd gyda Rhys "
    "ap Gruffudd at Harri II yng Nghaerloyw; yn 1211 llosgodd y Cymry dan Gadwallon ab Ifor Bach Forgannwg."), _MORGAN)

# ---------- Gerald of Wales ----------
_s("cf-gerald-ivor", "Gerald of Wales", "Gerallt Gymro",
   "The Itinerary through Wales, book I, chapter VI: Newport and Caerdyf (Everyman edition, pp. 57–58)",
   ("Giraldus Cambrensis, written about 1191; translated by Sir Richard Colt Hoare", "Gerallt Gymro, ysgrifennwyd tua 1191; cyfieithiad Syr Richard Colt Hoare"),
   ("‘We approached the noble castle of Caerdyf, situated on the banks of the river Taf’; William earl of Gloucester, who "
    "held by hereditary right all the province of Gwladvorgan, ‘that is, the land of Morgan’, had a dispute with ‘Ivor the "
    "Little, being a man of short stature, but of great courage’, who ‘after the manner of the Welsh’ owned a tract of "
    "mountainous and woody country, of which the earl tried to deprive him; the castle was surrounded with high walls, "
    "guarded by 120 men-at-arms, a numerous body of longbowmen and a strong watch, and the city held many paid soldiers; yet "
    "Ivor ‘in the dead of night, secretly scaled the walls’, seized the count and countess with their only son, carried "
    "them into the woods, and did not release them until he had recovered everything unjustly taken from him and received "
    "a compensation of additional property; Gerald then quotes Juvenal: beware of doing great wrong to the brave and the "
    "wretched; take all their gold and silver, the plundered still have their arms.",
    "‘Daethom at gastell urddasol Caerdyf, ar lannau afon Taf’; roedd gan Wiliam iarll Caerloyw, a ddaliai holl dalaith "
    "Gwlad Forgan, ‘sef gwlad Morgan’, trwy hawl etifeddol, anghydfod ag ‘Ifor Bach, gŵr byr o gorff ond o wroldeb mawr’, a "
    "oedd ‘yn ôl dull y Cymry’ yn berchen ar ddarn o wlad fynyddig a choediog y ceisiodd yr iarll ei ddwyn oddi arno; roedd "
    "muriau uchel o gwmpas y castell, 120 o wŷr arfog, llu o saethwyr bwa hir a gwyliadwriaeth gref, a llawer o filwyr cyflog yn y "
    "dref; eto ‘yn nhrymder nos’ dringodd Ifor y muriau’n ddirgel, cipio’r iarll a’r iarlles a’u hunig fab, eu cludo i’r "
    "coed, a’u cadw nes cael yn ôl bopeth a gymerwyd yn anghyfiawn ac iawndal o ragor o dir; dyfynna Gerallt Iwfenal: "
    "gochel wneud cam mawr â’r dewr a’r truan; cymer eu holl aur a’u harian, mae eu harfau’n aros i’r ysbeiliedig."), _GERALD)
_s("cf-gerald-piran", "Gerald of Wales", "Gerallt Gymro",
   "The Itinerary through Wales, book I, chapter VI: Newport and Caerdyf (Everyman edition, pp. 58–59)",
   ("Giraldus Cambrensis, written about 1191; translated by Sir Richard Colt Hoare", "Gerallt Gymro, ysgrifennwyd tua 1191; cyfieithiad Syr Richard Colt Hoare"),
   ("In the town of Caerdyf King Henry II, on his return from Ireland, passed the night of the first Sunday after Easter; "
    "after mass in the chapel of St Piranus a man in a white robe, barefoot, spoke to him in English, ‘God hold the, "
    "cuing’, and in the name of Christ and the saints commanded him to forbid all buying, selling and work on Sundays.",
    "Yn nhref Caerdyf treuliodd y Brenin Harri II noson y Sul cyntaf wedi’r Pasg ar ei ffordd adref o Iwerddon; ar ôl yr "
    "offeren yng nghapel Sant Piran siaradodd gŵr mewn mantell wen, yn droednoeth, ag ef yn Saesneg, ‘God hold the, cuing’, "
    "a gorchymyn iddo yn enw Crist a’r saint wahardd pob prynu, gwerthu a gwaith ar y Sul."), _GERALD)

# ---------- the Margam chronicle ----------
_s("cf-margam", "Annals of Margam", "Annales Margam",
   "Annales de Margan, in Annales Monastici, vol. I, ed. H. R. Luard (Rolls Series, 1864)",
   ("The chronicle of Margam Abbey, Glamorgan, written in Latin; ed. H. R. Luard, Longman, 1864",
    "Cronicl Abaty Margam, Morgannwg, yn Lladin; gol. H. R. Luard, Longman, 1864"),
   ("Under 1134: ‘Robertus comes Normannie apud Cardif obiit’, Robert count of Normandy died at Cardiff; under 1158: "
    "‘Comes Gloucestriae Willelmus in castello Cardiviae captus est a Walensibus, et comitissa Gloucestriae Hawysia’, "
    "William earl of Gloucester was taken by the Welsh in the castle of Cardiff, and Hawise countess of Gloucester.",
    "Dan 1134: ‘Robertus comes Normannie apud Cardif obiit’, bu farw Robert iarll Normandi yng Nghaerdydd; dan 1158: "
    "‘Comes Gloucestriae Willelmus in castello Cardiviae captus est a Walensibus, et comitissa Gloucestriae Hawysia’, "
    "daliwyd Wiliam iarll Caerloyw gan y Cymry yng nghastell Caerdydd, a Hawise iarlles Caerloyw."), _MARGAM)

# ---------- J. E. Lloyd ----------
_s("cf-lloyd-439", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 402, 439–441", _LL_BY,
   ("Robert fitz Hamon, a favourite of Rufus, no doubt began by building a castle at Cardiff, the capital and centre of "
    "his lordship, and the Welsh kingdom of Morgannwg was closed; on the site of the Roman fortress at Caerdyf he raised "
    "the moated mound that was the beginning of Cardiff Castle, on which was later placed the many-sided keep of masonry, "
    "‘the visible sign for many generations of the authority of the lords of Glamorgan’; Cardiff became a borough with "
    "the parish church of St Mary and the chapel of St John, the sheriff held the county court there, and the knights of "
    "the outlying fiefs came to it to do their service; Caer Dyf, whence the English Cardiff, is the older form and the "
    "modern Welsh Caer Dydd comes from it; Fitz Hamon died in March 1107 of a head wound; for some twenty-five years Earl "
    "Robert ruled at Bristol and Cardiff, and kept at Cardiff, within the strong walls of his castle, ‘that illustrious "
    "prisoner of the king’s, Duke Robert of Normandy’, from 1126 until his death in February 1134.",
    "Mae’n siŵr i Robert fitz Hamon, ffefryn Gwilym Goch, ddechrau trwy godi castell yng Nghaerdydd, prifddinas a chanolfan "
    "ei arglwyddiaeth, a daeth teyrnas Gymreig Morgannwg i ben; ar safle’r gaer Rufeinig yng Nghaerdyf cododd y mwnt a’i "
    "ffos a fu’n ddechrau Castell Caerdydd, a’r gorthwr maen amlochrog ar ei ben yn ddiweddarach, ‘arwydd gweladwy am "
    "genedlaethau o awdurdod arglwyddi Morgannwg’; daeth Caerdydd yn fwrdeistref gydag eglwys blwyf y Santes Fair a chapel "
    "Sant Ioan, cynhaliai’r siryf lys y sir yno, a deuai marchogion y ffiefau pellennig yno i wneud eu gwasanaeth; Caer Dyf, "
    "y daeth y Saesneg Cardiff ohono, yw’r ffurf hŷn, a daw’r Gymraeg Caer Dydd ohono; bu farw Fitz Hamon ym Mawrth 1107 o "
    "glwyf i’w ben; am ryw bum mlynedd ar hugain bu’r iarll Robert yn rheoli ym Mryste a Chaerdydd, a chadwodd yng "
    "Nghaerdydd, o fewn muriau cryfion ei gastell, ‘garcharor enwog y brenin, y Dug Robert o Normandi’, o 1126 hyd ei farw "
    "ym mis Chwefror 1134."), _LL2)
_s("cf-lloyd-507", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 507–508", _LL_BY,
   ("A dramatic incident of 1158, ‘an illustration of the irrepressible spirit of independence which still lived in "
    "districts supposed to be completely subjected to baronial power’: the hills of Senghenydd, between the Rhymney and "
    "the Taff, were held as a dependent barony of Glamorgan by Ifor ap Meurig, whose wife Nest was a sister of Rhys ap "
    "Gruffydd; ‘He was short of stature, and therefore known as “Ifor Bach,” but no man excelled him in daring and "
    "resource’; having a quarrel with Earl William over the extent of his holding, he planned to kidnap the earl, the "
    "countess and the heir in Cardiff Castle; the castle was strongly walled and well watched and the town full of knights, "
    "longbowmen and other troops; with ladders and probably secret allies within, Ifor and his companions reached the earl’s "
    "rooms, seized him, Countess Hawise and their young son Robert, and were in their own woods before a hand could be "
    "lifted; Ifor’s demands were granted, and the deed showed that the Welsh of Glamorgan, ‘though conquered, were not yet "
    "crushed’; the date comes from the Margam annals; the sheriff of Worcestershire paid ‘Iuori paruo’ four marks in "
    "1160–1 (Pipe Roll).",
    "Digwyddiad dramatig yn 1158, ‘enghraifft o’r ysbryd annibyniaeth anorchfygol a oedd yn dal yn fyw mewn ardaloedd y "
    "tybid eu bod dan lwyr reolaeth y barwniaid’: daliai Ifor ap Meurig fryniau Senghennydd, rhwng Rhymni a Thaf, yn "
    "farwniaeth dan arglwyddiaeth Morgannwg, a’i wraig Nest yn chwaer i Rhys ap Gruffudd; ‘Roedd yn fyr o gorff, ac felly "
    "fe’i gelwid yn “Ifor Bach,” ond nid oedd neb yn rhagori arno mewn beiddgarwch a dyfeisgarwch’; mewn ffrae â’r iarll "
    "Wiliam am faint ei dir, cynlluniodd i gipio’r iarll, yr iarlles a’r etifedd yng Nghastell Caerdydd; roedd muriau cryf "
    "a gwylwyr da i’r castell a’r dref yn llawn marchogion, saethwyr bwa hir a milwyr eraill; gydag ysgolion, a chyfeillion cudd o’r "
    "tu mewn mae’n debyg, cyrhaeddodd Ifor a’i gymdeithion ystafelloedd yr iarll, cipio ef, yr iarlles Hawise a’u mab ifanc "
    "Robert, a bod yn eu coedydd eu hunain cyn i neb godi llaw; caniatawyd gofynion Ifor, a dangosodd y weithred fod Cymry "
    "Morgannwg, ‘er eu concro, heb eu llethu eto’; daw’r dyddiad o gronicl Margam; talodd siryf Swydd Gaerwrangon bedair "
    "marc i ‘Iuori paruo’ yn 1160–1 (Rhôl Bib)."), _LL2)
_s("cf-lloyd-544", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 543–545", _LL_BY,
   ("Henry II, travelling home from Ireland in 1172, lingered after mass on Low Sunday in St Piran’s chapel within the "
    "walls of Cardiff Castle (Leland placed the chapel in Shoemaker Street, now Duke Street); at the council of Gloucester "
    "on 29 June 1175 Rhys ap Gruffydd came at the head of the minor princes of the South, among them ‘Gruffydd of "
    "Senghenydd, son of the redoubtable Ifor Bach, and another nephew, therefore, of the lord of Aberteifi’; the Margam "
    "charters show Gruffydd was the son of Ifor and Nest.",
    "Arhosodd Harri II, ar ei ffordd adref o Iwerddon yn 1172, ar ôl yr offeren ar Sul y Pasg Bach yng nghapel Sant Piran "
    "o fewn muriau Castell Caerdydd (rhoddodd Leland y capel yn Heol y Cryddion, Stryd Duke heddiw); yng nghyngor Caerloyw "
    "ar 29 Mehefin 1175 daeth Rhys ap Gruffudd ar ben mân dywysogion y De, yn eu plith ‘Gruffudd o Senghennydd, mab yr enwog "
    "Ifor Bach, ac felly nai arall i arglwydd Aberteifi’; dengys siarteri Margam mai mab Ifor a Nest oedd Gruffudd."), _LL2)
_s("cf-lloyd-571", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 571", _LL_BY,
   ("After Earl William died in 1183 Glamorgan was run by the king’s officers, who in 1185 had to face a great Welsh "
    "rising in which the towns of Cardiff and Kenfig were burnt and Neath castle was so closely beset that knights had to "
    "be sent by sea to relieve it.",
    "Ar ôl marw’r iarll Wiliam yn 1183 swyddogion y brenin a lywodraethai Forgannwg, ac yn 1185 bu’n rhaid iddynt wynebu "
    "gwrthryfel Cymreig mawr pan losgwyd trefi Caerdydd a Chynffig a phan warchaewyd castell Castell-nedd mor dynn nes bod "
    "angen anfon marchogion dros y môr i’w achub."), _LL2)
_s("cf-lloyd-607", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 607–608, 637", _LL_BY,
   ("Walter Map tells how Cadwallon ab Ifor, lord of Senghenydd, owned a most valuable mare, kept by day among his men "
    "and by night tethered at the far end of his hall at Gelligaer, with the fire, the sleeping teulu and four slaves "
    "between her and the door; Trahaearn, laughing at a North Welshman who thought the task too hard, cut a hole in the "
    "door, slid the bolt and rode off with her into the dark forest; there is a moated mound at Gelligaer pointing to a "
    "llys of the lords of Senghenydd; in 1211 Cadwallon ab Ifor Bach of Senghenydd, who had served King John in his "
    "foreign wars, broke into revolt and ravaged the lowlands of Glamorgan; he was with the king in Normandy in 1203, helped "
    "Gerald of Wales in his money troubles, and Gerald calls him his kinsman: they were second cousins.",
    "Mae Walter Map yn adrodd sut yr oedd gan Gadwallon ab Ifor, arglwydd Senghennydd, gaseg werthfawr iawn, a gedwid liw "
    "dydd ymysg ei wŷr a liw nos wedi’i rhwymo ym mhen draw ei neuadd yng Ngelligaer, gyda’r tân, y teulu’n cysgu a "
    "phedwar caeth rhyngddi a’r drws; chwarddodd Trahaearn am ben gŵr o’r Gogledd a dybiai’r gwaith yn rhy anodd, torrodd "
    "dwll yn y drws, llithro’r follt a marchogaeth ymaith gyda hi i’r goedwig dywyll; mae mwnt a ffos yng Ngelligaer sy’n "
    "awgrymu llys arglwyddi Senghennydd; yn 1211 cododd Cadwallon ab Ifor Bach o Senghennydd, a fu’n gwasanaethu’r Brenin "
    "John yn ei ryfeloedd tramor, mewn gwrthryfel ac anrheithio iseldir Morgannwg; bu gyda’r brenin yn Normandi yn 1203, "
    "helpodd Gerallt Gymro yn ei helbulon ariannol, ac mae Gerallt yn ei alw’n gâr: roeddent yn gyfyrdyr."), _LL2)
_s("cf-lloyd-679", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 679, 690 note, 753", _LL_BY,
   ("In October 1233 the friends of Richard Marshal in Glamorgan carried Cardiff Castle by assault, and the Welsh acted "
    "with the Marshal interest and the knights of Glamorgan against the Crown; Rhys, son of Gruffydd ab Ifor, was no doubt "
    "lord of Senghenydd like his father; at the beginning of 1267 Gruffydd ap Rhys, last of the ruling house of "
    "Senghenydd, was taken prisoner at Cardiff and sent across the sea to Kilkenny for safe keeping, and early in 1268 "
    "Gilbert de Clare began the building of Caerphilly.",
    "Ym mis Hydref 1233 cipiodd cyfeillion Richard Marshal ym Morgannwg Gastell Caerdydd trwy ymosodiad, a gweithredodd y "
    "Cymry gyda phlaid Marshal a marchogion Morgannwg yn erbyn y Goron; roedd Rhys, mab Gruffudd ab Ifor, yn arglwydd "
    "Senghennydd fel ei dad, mae’n siŵr; ar ddechrau 1267 daliwyd Gruffudd ap Rhys, yr olaf o dŷ llywodraethol Senghennydd, "
    "yng Nghaerdydd a’i anfon dros y môr i Kilkenny i’w gadw, ac yn gynnar yn 1268 dechreuodd Gilbert de Clare godi "
    "Caerffili."), _LL2)
_s("cf-lloyd1-77", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 77–78", _LL_BY,
   ("It had long been suspected from the situation, the name and the visible remains that Cardiff began as a Roman "
    "station, and this was proved by the digging set on foot by the late Marquess of Bute; the Roman wall, over 10 feet "
    "thick, was found buried in the great earthen rampart thrown over it by later defenders for nearly two-thirds of its "
    "length, with polygonal bastions at regular intervals and the north gateway with its guard chambers exceptionally well "
    "preserved; it had apparently been long occupied and altered by the addition of the bastions at the close of the Roman "
    "period; the fort covered about 10 acres, and in the hills to the north was a smaller station near the church of "
    "Gelligaer.",
    "Roedd hir amau, o’r safle, yr enw a’r olion gweladwy, i Gaerdydd ddechrau fel gorsaf Rufeinig, a phrofwyd hynny gan y "
    "cloddio a gychwynnwyd gan y diweddar Ardalydd Bute; cafwyd y mur Rhufeinig, dros 10 troedfedd o drwch, wedi’i gladdu "
    "yn y clawdd pridd mawr a daflwyd drosto gan amddiffynwyr diweddarach am bron i ddwy ran o dair o’i hyd, gyda "
    "chadarnfeydd amlochrog yn rheolaidd ar ei hyd a’r porth gogleddol a’i gelloedd gwarchod wedi goroesi’n eithriadol o "
    "dda; roedd yn ôl pob golwg wedi’i dal am amser hir a’i newid trwy ychwanegu’r cadarnfeydd ar ddiwedd y cyfnod "
    "Rhufeinig; roedd y gaer tua 10 erw, ac yn y bryniau i’r gogledd roedd gorsaf lai ger eglwys Gelligaer."), _LL1)

# ---------- John Ward, the Roman fort found again ----------
_WARD_T = "‘Cardiff Castle: its Roman Origin’, Archaeologia, vol. 57 (1901)"
_s("cf-ward-site", "Ward, Archaeologia", "Ward, Archaeologia", _WARD_T + ", pp. 335–337", _WARD_BY,
   ("Read on 21 March 1901; the castle stands on the east bank of the Taff, a mile and a half from its mouth, in a "
    "low-lying alluvial tract through which the Ely (a mile and a half west) and the Rhymney (two miles east) also run, so "
    "that it commanded the estuaries of three rivers, with abundant water for its moats; it stood on the great Roman road "
    "from Gloucester to Carmarthen, and a north road ran by the small station of Gelligaer to the great station near "
    "Brecon; small outposts seem to have guarded the crossings of the Rhymney and the Ely; the earth bank round the castle "
    "is 25 or 26 feet high and 80 feet across at the base.",
    "Darllenwyd ar 21 Mawrth 1901; saif y castell ar lan ddwyreiniol afon Taf, filltir a hanner o’i haber, mewn tir isel "
    "llifwaddod lle mae Elái (filltir a hanner i’r gorllewin) a Rhymni (ddwy filltir i’r dwyrain) hefyd yn llifo, fel ei fod "
    "yn gwarchod aberoedd tair afon, gyda digon o ddŵr i’w ffosydd; safai ar y ffordd Rufeinig fawr o Gaerloyw i "
    "Gaerfyrddin, ac âi ffordd tua’r gogledd heibio gorsaf fechan Gelligaer at yr orsaf fawr ger Aberhonddu; mae’n debyg "
    "fod gwersylloedd bach yn gwarchod croesfannau Rhymni ac Elái; mae’r clawdd pridd o gwmpas y castell yn 25 neu 26 "
    "troedfedd o uchder ac 80 troedfedd ar draws ei waelod."), _WARD)
_s("cf-ward-find", "Ward, Archaeologia", "Ward, Archaeologia", _WARD_T + ", pp. 338–340", _WARD_BY,
   ("In 1763 the Rev. W. Harris first gave Cardiff a Roman origin, from its place on the Roman road, the word ‘caer’ and "
    "Roman coins found in the castle; in 1777 a writer signing himself ‘Siluris’ recalled a Roman hypocaust found near the "
    "south-west angle of the castle green when he was a boy; G. T. Clark in 1862 stressed the site’s strength from a Roman "
    "point of view; in 1889 Lord Bute had part of the east bank removed for a raised passage to his gardens, which "
    "uncovered a massive wall, about 10 feet thick, already ancient when the bank was thrown over it; by early 1890 a long "
    "stretch of the east side with three bastions had been bared and Clark at once pronounced it Roman; work stopped in "
    "1890 and began again in 1897 with the rebuilding of the Roman wall as a retaining wall with a gallery inside it; in "
    "January 1898 the north-east corner and its bastion were laid bare, and Ward, with men lent by Lord Bute, excavated "
    "along the north side until the autumn of 1900, finding the Roman north gate.",
    "Yn 1763 y Parch. W. Harris oedd y cyntaf i roi tarddiad Rhufeinig i Gaerdydd, o’i lle ar y ffordd Rufeinig, y gair "
    "‘caer’ a darnau arian Rhufeinig a gafwyd yn y castell; yn 1777 cofiodd awdur a alwai ei hun yn ‘Siluris’ hypocawst "
    "Rhufeinig a gafwyd ger cornel dde-orllewinol lawnt y castell pan oedd yn fachgen; yn 1862 pwysleisiodd G. T. Clark "
    "gryfder y safle o safbwynt Rhufeinig; yn 1889 symudodd Arglwydd Bute ran o’r clawdd dwyreiniol ar gyfer rhodfa uchel "
    "i’w erddi, a daeth mur anferth i’r golwg, tua 10 troedfedd o drwch, a oedd eisoes yn hen pan daflwyd y clawdd drosto; "
    "erbyn dechrau 1890 roedd darn hir o’r ochr ddwyreiniol a thair cadarnfa yn y golwg a chyhoeddodd Clark ar unwaith ei "
    "fod yn Rhufeinig; ataliwyd y gwaith yn 1890 a’i ailddechrau yn 1897 trwy ailgodi’r mur Rhufeinig yn fur cynnal ag oriel "
    "ynddo; yn Ionawr 1898 daeth y gornel ogledd-ddwyreiniol a’i chadarnfa i’r golwg, a chloddiodd Ward, gyda dynion a "
    "fenthycodd Arglwydd Bute, ar hyd yr ochr ogleddol hyd hydref 1900, gan ddod o hyd i’r porth Rhufeinig gogleddol."), _WARD)
_s("cf-ward-wall", "Ward, Archaeologia", "Ward, Archaeologia", _WARD_T + ", pp. 340–345", _WARD_BY,
   ("The builders cut a shallow trench about 15 feet wide, filled it with boulders from the Taff (‘popples’), spread "
    "mortar over them and laid a plinth course about 11 feet wide; the wall on it is 10 feet 2 inches to 10 feet 6 inches "
    "thick, stepped in on the inner side to 8 feet 2 inches; its faces are of lias limestone, probably from Leckwith Hill, "
    "its core of Taff boulders bound into a rock-like mass with grout; no tiles were used; it still stands 12 to 16 feet "
    "high; behind it was a Roman earth bank about 11 feet high; the bastions are half-decagons bonded into the wall, the "
    "north-east one an incomplete octagon; the middle bastion of the east side held a chamber, probably for a postern; the "
    "north gate has a single passage 9 feet 10 inches wide between pilasters of Dundry stone, with pivot-stones of red "
    "Radyr conglomerate from near Llandaff, three successive road surfaces of stones and iron cinder, and a guard-chamber on "
    "each side, the larger 11 feet by 12 feet 8 inches.",
    "Torrodd yr adeiladwyr ffos fas tua 15 troedfedd o led, ei llenwi â cherrig crynion o afon Taf (‘popples’), taenu "
    "morter drostynt a gosod cwrs plinth tua 11 troedfedd o led; mae’r mur arno rhwng 10 troedfedd 2 fodfedd a 10 troedfedd "
    "6 modfedd o drwch, yn camu i mewn ar yr ochr fewnol i 8 troedfedd 2 fodfedd; o galchfaen lias y mae ei wynebau, o "
    "Fryn Lecwydd yn ôl pob tebyg, a’i graidd o gerrig crynion Taf wedi’u rhwymo’n un graig â growt; ni ddefnyddiwyd "
    "teils; mae’n dal 12 i 16 troedfedd o uchder; y tu ôl iddo roedd clawdd pridd Rhufeinig tua 11 troedfedd o uchder; "
    "hanner degonau wedi’u clymu i’r mur yw’r cadarnfeydd, a’r un ogledd-ddwyreiniol yn wythong anghyflawn; roedd siambr "
    "yn y gadarnfa ganol ar yr ochr ddwyreiniol, ar gyfer drws cefn mae’n debyg; mae gan y porth gogleddol un fynedfa 9 "
    "troedfedd 10 modfedd o led rhwng pilastrau o garreg Dundry, meini colyn o gydgrynfaen coch Radur ger Llandaf, tri wyneb "
    "ffordd o gerrig a sorod haearn y naill ar ben y llall, a chell warchod bob ochr, yr un fwyaf yn 11 troedfedd wrth 12 "
    "troedfedd 8 modfedd."), _WARD)
_s("cf-ward-plan", "Ward, Archaeologia", "Ward, Archaeologia", _WARD_T + ", pp. 345–350", _WARD_BY,
   ("The northern half of the medieval ‘ten-foot wall’ on the west keeps the Roman thickness and line; the whole fort was "
    "nearly square, its sides measuring 596 and 598 feet north and south and 647 and 646 feet east and west, three sides "
    "bowing slightly outwards; it had a north and a south gate and probably an east and a west postern, a bastion at each "
    "corner and one midway along each half-side; it is of the family of the late Roman coast forts of Richborough, "
    "Porchester, Burgh Castle, Lympne and Pevensey, and its many-sided bastions are shared only by Caerwent; the curtain "
    "plinth runs on behind the bastions with the rounded corner of an older type of fort, suggesting an earlier fort rebuilt "
    "on its old plinth; of ten legible coins, from Faustina to Julian, six of Victorinus, Tetricus the younger, Carausius, "
    "Constantine the Great and Julian (AD 265–363) lay at the Roman level near the gate, showing the fort was held to the "
    "end of Roman rule.",
    "Mae hanner gogleddol y ‘mur deg troedfedd’ canoloesol ar y gorllewin yn cadw trwch a llinell y Rhufeiniaid; roedd y "
    "gaer gyfan bron yn sgwâr, ei hochrau’n mesur 596 a 598 troedfedd i’r gogledd a’r de a 647 a 646 troedfedd i’r "
    "dwyrain a’r gorllewin, a thair ochr yn chwyddo ychydig tuag allan; roedd ganddi borth i’r gogledd a’r de a drws cefn i’r "
    "dwyrain a’r gorllewin mae’n debyg, cadarnfa ym mhob cornel ac un hanner ffordd ar hyd pob hanner ochr; mae o’r un "
    "teulu â chaerau arfordir diweddar Richborough, Porchester, Burgh Castle, Lympne a Pevensey, ac mae ei chadarnfeydd "
    "amlochrog yn debyg i rai Caer-went yn unig; mae plinth y llenfur yn rhedeg ymlaen y tu ôl i’r cadarnfeydd gyda chornel "
    "gron hen fath o gaer, sy’n awgrymu caer gynharach a ailgodwyd ar ei hen blinth; o ddeg darn arian darllenadwy, o "
    "Faustina hyd Julian, roedd chwech, rhai Victorinus, Tetricus yr ieuaf, Carausius, Cystennin Fawr a Julian (265–363 OC), "
    "ar y lefel Rufeinig ger y porth, gan ddangos i’r gaer gael ei dal hyd ddiwedd y cyfnod Rhufeinig."), _WARD)
_s("cf-ward-after", "Ward, Archaeologia", "Ward, Archaeologia", _WARD_T + ", pp. 350–352", _WARD_BY,
   ("When the great bank was thrown over the Roman lines, the wall had long served as a quarry; black mould and countless "
    "snail shells in the rubble showed long, unchecked growth; the ruined core still stood 10 to 14 feet high, but the north "
    "gate was almost buried in its own debris; the moated mound was already there before the bank, which swerves outwards "
    "round its moat; Roman coins were found in the mound’s moat when it was re-dug; Ward judged that the fort was "
    "abandoned after the legions left, that the mound with its palisades and timber buildings was raised after an interval "
    "of perhaps centuries, that the strong shell keep followed in the eleventh or twelfth century, and then the medieval "
    "fortress made use of the Roman lines; a postscript records that pipe cuttings through the west ‘ten-foot wall’ found "
    "the same boulder foundation as the undoubted Roman work.",
    "Pan daflwyd y clawdd mawr dros y llinellau Rhufeinig, roedd y mur wedi bod yn chwarel ers amser hir; dangosai pridd du "
    "a chregyn malwod dirifedi yn y rwbel dyfiant hir heb ei atal; safai’r craidd drylliedig 10 i 14 troedfedd o uchder o "
    "hyd, ond roedd y porth gogleddol bron wedi’i gladdu yn ei rwbel ei hun; roedd y mwnt a’i ffos yno cyn y clawdd, sy’n "
    "gwyro tuag allan o gwmpas ei ffos; cafwyd darnau arian Rhufeinig yn ffos y mwnt pan ailgloddiwyd hi; barnodd Ward i’r "
    "gaer gael ei gadael ar ôl i’r llengoedd fynd, i’r mwnt a’i balisau a’i adeiladau pren gael ei godi ar ôl bwlch o "
    "ganrifoedd efallai, i’r gorthwr cragen cryf ddilyn yn yr unfed neu’r ddeuddegfed ganrif, ac yna i’r gaer ganoloesol "
    "ddefnyddio’r llinellau Rhufeinig; noda ôl-nodyn i dyllau pibellau trwy’r ‘mur deg troedfedd’ gorllewinol daro’r un "
    "sylfaen o gerrig crynion â’r gwaith Rhufeinig diamheuol."), _WARD)
_s("cf-haverfield", "Haverfield, Roman Wales", "Haverfield, Roman Wales",
   "Military Aspects of Roman Wales (Transactions of the Honourable Society of Cymmrodorion, 1908–9), pp. 102–106", _HAV_BY,
   ("Seeking the missing ‘station’ of the Antonine Itinerary at Cardiff, Haverfield would emend it to run Caerleon to "
    "Cardiff, then Cardiff to near Pyle; forts should be looked for at the mouths of the Usk, the Taff and Rhymney, the "
    "Neath, the Loughor and the Towy; Clark, ‘rightly known as Castle Clark’, suggested in 1862 that the castle covered a "
    "Roman fort, and digging in 1888–90 and from 1898 proved it; the fort measured about 585 by 620 feet inside its walls, "
    "about 8 acres, with a wall of rubble faced with coursed masonry 10 feet thick and found up to 16 feet high, and "
    "bastions every 120 to 145 feet; projecting bastions were rarely used before about AD 300, so the wall and gate as found "
    "date from about then, perhaps when, after the fall of Carausius and Allectus, the coast was defended against Irish "
    "raiders; a Samian saucer and a coin of Trajan found in 1892 under High Street may mark a civil settlement; his "
    "conclusion: a fort was planted at Cardiff in the first or early second century, given up, and reoccupied in the late "
    "third or fourth century with its walls rebuilt from the plinth upwards.",
    "Wrth chwilio am ‘orsaf’ goll Teithlyfr Antoninus yng Nghaerdydd, byddai Haverfield yn ei diwygio i redeg o Gaerllion i "
    "Gaerdydd, yna o Gaerdydd i gyffiniau’r Pîl; dylid chwilio am gaerau wrth aberoedd Wysg, Taf a Rhymni, Nedd, Llwchwr a "
    "Thywi; awgrymodd Clark, ‘a elwir yn deg yn Castle Clark’, yn 1862 fod y castell ar ben caer Rufeinig, a phrofodd "
    "cloddio yn 1888–90 ac o 1898 hynny; roedd y gaer tua 585 wrth 620 troedfedd y tu mewn i’w muriau, tua 8 erw, gyda mur "
    "o rwbel â wyneb o gerrig nadd 10 troedfedd o drwch hyd at 16 troedfedd o uchder, a chadarnfeydd bob 120 i 145 "
    "troedfedd; anaml y defnyddid cadarnfeydd ymwthiol cyn tua 300 OC, felly mae’r mur a’r porth o tua’r adeg honno, efallai "
    "pan amddiffynnwyd yr arfordir rhag ysbeilwyr o Iwerddon ar ôl cwymp Carausius ac Allectus; gall soser Samaidd a darn "
    "arian o deyrnasiad Trajan a gafwyd yn 1892 dan y Stryd Fawr ddangos anheddiad sifil; ei gasgliad: plannwyd caer yng "
    "Nghaerdydd yn y ganrif gyntaf neu ddechrau’r ail, ei gadael, a’i hailfeddiannu ddiwedd y drydedd ganrif neu yn y "
    "bedwaredd gyda’i muriau wedi’u hailgodi o’r plinth i fyny."), _HAV)

# ---------- Wylie, the fall of Cardiff in Owain's war ----------
_s("cf-wylie-1403", "Wylie, Henry the Fourth", "Wylie, Henry the Fourth",
   "History of England under Henry the Fourth, vol. I, pp. 374–376", _WY_BY,
   ("At Hereford in September 1403 the king ordered corn, wine, oats, dried fish and beer to be gathered at Bristol for "
    "the garrisons of Cardiff, Newport, Brecon, Kidwelly, Swansea, Carmarthen and other castles; he reached Carmarthen by "
    "24 September and then went home; while he was at Gloucester in October news came that Cardiff was attacked; levies "
    "from Devonshire were to gather at Uphill in Somerset by 1 November to cross the Channel to the relief of Cardiff.",
    "Yn Henffordd ym Medi 1403 gorchmynnodd y brenin gasglu ŷd, gwin, ceirch, pysgod sych a chwrw ym Mryste i garsiynau "
    "Caerdydd, Casnewydd, Aberhonddu, Cydweli, Abertawe, Caerfyrddin a chestyll eraill; cyrhaeddodd Gaerfyrddin erbyn 24 "
    "Medi ac yna aeth adref; tra oedd yng Nghaerloyw ym mis Hydref daeth y newydd fod Caerdydd dan ymosodiad; roedd gwŷr o "
    "Ddyfnaint i ymgasglu yn Uphill yng Ngwlad yr Haf erbyn 1 Tachwedd i groesi’r Sianel i achub Caerdydd."), _WY1)
_s("cf-wylie-1404", "Wylie, Henry the Fourth", "Wylie, Henry the Fourth",
   "History of England under Henry the Fourth, vol. I, pp. 445–446, and vol. II, pp. 13–14", _WY_BY,
   ("Vol. I: in the south the castle and town of Cardiff had long been threatened; on 26 October 1403 the Earl of Devon was "
    "commissioned to go to its rescue, but failed; the town was taken, plundered and burnt, and the garrison of the castle "
    "capitulated; Caerphilly, Usk, Caerleon and Newport followed the fate of Cardiff; 30,000 men were reckoned at Owain’s "
    "call; on 10 May 1404 he wrote to the King of France from Dolgellau as ‘Prince of Wales’. Vol. II: at Cardiff, in spite "
    "of the nearness of Bristol, the garrison of 24 men-at-arms and 479 longbowmen had been reduced to dire straits; one "
    "damaged parchment records their last purchases, 18s. 2d. for 4 lb of powder, 28 stones and 40 gads for their two guns "
    "and an iron pestle, three barrels of salt meat, a pipe of salmon, beans and beer; within a short while they yielded; "
    "Owain burnt the town and dismantled the castle, sparing only the house of the Grey Friars in Crockerstone Street, "
    "though even they lost their books and chalices.",
    "Cyf. I: yn y de bu castell a thref Caerdydd dan fygythiad am amser hir; ar 26 Hydref 1403 comisiynwyd Iarll Dyfnaint i "
    "fynd i’w hachub, ond methodd; cipiwyd y dref, ei hysbeilio a’i llosgi, ac ildiodd garsiwn y castell; dilynodd "
    "Caerffili, Brynbuga, Caerllion a Chasnewydd dynged Caerdydd; cyfrifid 30,000 o wŷr wrth alwad Owain; ar 10 Mai 1404 "
    "ysgrifennodd at frenin Ffrainc o Ddolgellau fel ‘Tywysog Cymru’. Cyf. II: yng Nghaerdydd, er mor agos oedd Bryste, "
    "roedd y garsiwn o 24 o wŷr arfog a 479 o saethwyr bwa hir mewn cyfyngder mawr; mae un memrwn drylliedig yn cofnodi eu "
    "pryniannau olaf, 18s. 2d. am 4 pwys o bowdr, 28 o gerrig a 40 o hoelion i’w dau ddryll a phestl haearn, tair casgen o "
    "gig hallt, pib o eog, ffa a chwrw; cyn hir ildiasant; llosgodd Owain y dref a datgymalu’r castell, gan arbed tŷ’r "
    "Brodyr Llwyd yn Stryd Crockerstone yn unig, er iddynt hwythau golli eu llyfrau a’u cwpanau cymun."), _WY2)

# ---------- Cardiff Records ----------
_s("cf-cr-1492", "Cardiff Records", "Cofnodion Caerdydd",
   "Cardiff Records, vol. I: Ministers’ Accounts, 1492 (pp. 169–197)", _CR_BY,
   ("The lord’s account for 1492 still charges nothing for several houses in Cardiff, among them one on the castle ditch, "
    "‘for that all the aforesaid houses were destroyed and burnt in the time of the Rebellion of Wales in bygone years’; "
    "the burgesses claimed toll money as murage, the gift of the late Countess of Warwick, to repair the walls and other "
    "defects of the borough, ‘which were very greatly damaged in the time of the rebellion of Wales’; the works of bondmen "
    "could not be sold, their holdings having been burned in the time of the Welsh rebellion.",
    "Nid yw cyfrif yr arglwydd am 1492 yn codi dim o hyd ar sawl tŷ yng Nghaerdydd, un ohonynt ar ffos y castell, ‘am i’r "
    "holl dai uchod gael eu dinistrio a’u llosgi yn amser Gwrthryfel Cymru yn y blynyddoedd a fu’; hawliai’r bwrdeisiaid "
    "arian toll fel murdreth, rhodd y ddiweddar Iarlles Warwick, i drwsio muriau’r fwrdeistref, ‘a ddifrodwyd yn fawr iawn "
    "yn amser gwrthryfel Cymru’; ni ellid gwerthu gwaith y taeogion, am i’w daliadau gael eu llosgi yn amser y gwrthryfel "
    "Cymreig."), _CR1)
_s("cf-cr-redcastle", "Cardiff Records", "Cofnodion Caerdydd",
   "Cardiff Records, vol. IV: Miscellanea, an Elizabethan description of the lordships about Cardiff (pp. 130–134)", _CR_BY,
   ("Written while Henry Herbert was Earl of Pembroke and Elizabeth was queen: the lordships of Roath and Spittle were "
    "part of the inheritance of ‘Yvor petitte’, lord of Senghenydd, long after Fitz Hamon’s conquest; in Whitchurch "
    "stands ‘the redd castle, the cheefe house and dwellinge of Yvor petites and his predecessors lords of the said "
    "lordship and of the lordship of Kybur both before fitz Hamon’s tyme and longe after’; the Red Castle stands on a "
    "hillside near the east bank of the Taff three miles north of Cardiff; Cardiff has a quay and a safe harbour, two "
    "parish churches, St Mary’s and St John’s, and two markets a week.",
    "Wedi’i ysgrifennu pan oedd Henry Herbert yn Iarll Penfro ac Elisabeth yn frenhines: roedd arglwyddiaethau’r Rhath a’r "
    "Sbyty yn rhan o etifeddiaeth ‘Yvor petitte’, arglwydd Senghennydd, ymhell ar ôl concwest Fitz Hamon; yn yr Eglwys "
    "Newydd saif ‘y castell coch, prif dŷ a thrigfan Ifor Bach a’i ragflaenwyr, arglwyddi’r arglwyddiaeth honno ac "
    "arglwyddiaeth Cibwr cyn amser Fitz Hamon ac yn hir wedyn’; saif y Castell Coch ar ochr bryn ger glan ddwyreiniol "
    "Taf dair milltir i’r gogledd o Gaerdydd; mae gan Gaerdydd gei a harbwr diogel, dwy eglwys blwyf, y Santes Fair a "
    "Sant Ioan, a dwy farchnad yr wythnos."), _CR4)
_s("cf-cr-1853", "Cardiff Records", "Cofnodion Caerdydd",
   "Cardiff Records, vol. IV: Council Minutes, 3 October 1853 (pp. 437–438)", _CR_BY,
   ("Frank Howard offered to give the Corporation ‘a Picture of the Surprize of Cardiff Castle by Ivor Bach’ if the "
    "Corporation would frame it and hang it in the New Town Hall at its own expense; the offer was ‘thankfully accepted’.",
    "Cynigiodd Frank Howard roi i’r Gorfforaeth ‘lun o Syndod Castell Caerdydd gan Ifor Bach’ os byddai’r Gorfforaeth yn "
    "ei fframio a’i hongian yn Neuadd newydd y Dref ar ei chost ei hun; derbyniwyd y cynnig ‘yn ddiolchgar’."), _CR4)
_s("cf-cr-llantrisant", "Cardiff Records", "Cofnodion Caerdydd",
   "Cardiff Records, vol. V: glossary of place-names, ‘Llantrisant’", _CR_BY,
   ("Llantrisant, the church of three saints, Illtud, Gwyno and Tyfodwg, an ancient borough and sister to Cardiff; its "
    "castle was destroyed by Owain Glyndŵr in 1404 and probably never rebuilt.",
    "Llantrisant, eglwys y tri sant, Illtud, Gwyno a Thyfodwg, hen fwrdeistref a chwaer i Gaerdydd; dinistriwyd ei chastell "
    "gan Owain Glyndŵr yn 1404 ac ni chafodd ei ailgodi wedyn mae’n debyg."), _CR5)

# ---------- Cardiff Castle's own history pages ----------
_cc("cf-cc-timeline", "history/timeline/", "Timeline",
    ("The first of four Roman forts was set up in the AD 50s beside the Taff, controlling a low river crossing with easy "
     "access to the sea, and about AD 270 the final fort was built in stone; in the 400s the fort was largely abandoned, "
     "but the settlement outside it lived on and probably took its name from Caer-Taff; 1093, Robert Fitzhamon built his "
     "motte and bailey inside the old fort; 1122, Robert FitzRoy, the Consul, rebuilt the keep in stone with its twelve "
     "sides, and he rides on the Banqueting Hall chimneypiece; 1126, Robert Curthose was moved to Cardiff and died here in "
     "1134; 1316–1318, during Llywelyn Bren’s revolt Cardiff was attacked, and he was later brought to the castle by Hugh "
     "Despenser the Younger and, without the king’s permission or a proper trial, hanged, drawn and quartered; 1404, the "
     "forces of ‘Welsh hero, Owain Glyndŵr’ attacked Cardiff, much of the town was burnt and the main gate and Black Tower "
     "badly damaged; 1422, Richard de Beauchamp repaired the south gate, added a second tower beside the Black Tower and "
     "built the core of the house and its octagonal tower; 1642–8, Cardiff changed hands several times, the castle was not "
     "slighted but the keep was abandoned as a home; 1776, the castle passed by marriage to Lord Mountstuart, later the "
     "1st Marquess of Bute, who had Capability Brown clear the grounds; 1848, the 2nd Marquess died at the castle and his "
     "six-month-old son was called ‘the richest baby in Britain’; 1865, the 3rd Marquess met William Burges; 1869–1874, the "
     "Clock Tower, on the site of a Roman bastion; 1881, Burges died aged 54 after a chill caught at Castell Coch, and "
     "William Frame carried on; 1892, the Animal Wall; 1900, the 3rd Marquess died aged 53.",
     "Codwyd y gyntaf o bedair caer Rufeinig yn y 50au OC ger afon Taf, i reoli croesfan isel ar yr afon gyda ffordd hawdd "
     "i’r môr, a thua 270 OC codwyd y gaer olaf o gerrig; yn y 400au gadawyd y gaer fwy neu lai, ond parhaodd yr anheddiad "
     "y tu allan ac mae’n debyg mai o Gaer-Taf y daeth ei enw; 1093, cododd Robert Fitzhamon ei fwnt a beili y tu mewn i’r "
     "hen gaer; 1122, ailgododd Robert FitzRoy, y Conswl, y gorthwr o gerrig â’i ddeuddeg ochr; 1126, symudwyd Robert "
     "Curthose i Gaerdydd a bu farw yma yn 1134; 1316–1318, ymosodwyd ar Gaerdydd yng ngwrthryfel Llywelyn Bren, a daeth "
     "Hugh Despenser yr Ieuaf ag ef i’r castell yn ddiweddarach a’i grogi, ei ddiberfeddu a’i chwarteru heb ganiatâd y "
     "brenin na phrawf teg; 1404, ymosododd lluoedd ‘yr arwr Cymreig, Owain Glyndŵr’ ar Gaerdydd, llosgwyd llawer o’r dref "
     "a difrodwyd y prif borth a’r Tŵr Du yn ddrwg; 1422, trwsiodd Richard de Beauchamp y porth deheuol, ychwanegu ail dŵr "
     "wrth y Tŵr Du a chodi craidd y tŷ a’i dŵr wythonglog; 1642–8, newidiodd Caerdydd ddwylo sawl gwaith, ni chwalwyd y "
     "castell ond gadawyd y gorthwr fel cartref; 1776, aeth y castell trwy briodas i’r Arglwydd Mountstuart, Ardalydd "
     "cyntaf Bute wedyn, a gafodd Capability Brown i glirio’r tir; 1848, bu farw’r 2il Ardalydd yn y castell a galwyd ei "
     "fab chwe mis oed ‘y babi cyfoethocaf ym Mhrydain’; 1865, cyfarfu’r 3ydd Ardalydd â William Burges; 1869–1874, y Tŵr "
     "Cloc, ar safle cadarnfa Rufeinig; 1881, bu farw Burges yn 54 oed ar ôl annwyd a gafodd yng Nghastell Coch, a "
     "pharhaodd William Frame â’r gwaith; 1892, Mur yr Anifeiliaid; 1900, bu farw’r 3ydd Ardalydd yn 53 oed."))
_cc("cf-cc-romans", "history/romans/", "The Romans, 55–400 AD",
    ("Excavations suggest the legions may have come as early as the first half of Nero’s reign (AD 54–68); the first fort, "
     "a campaign base in hostile country where the Taff nears the Bristol Channel, covered more than the present ten "
     "acres, with timber barracks, stores and workshops; about AD 75, with all Wales under Roman control, it was rebuilt "
     "smaller and craftsmen’s workshops grew up outside; about AD 300 a new fort was built with stone walls 10 feet thick "
     "backed by an earth bank, a naval base against raiders from the sea, held until the army left early in the fifth "
     "century; the princes of Glamorgan afterwards based themselves to the north.",
     "Awgryma cloddio y gallai’r llengoedd fod wedi cyrraedd mor gynnar â hanner cyntaf teyrnasiad Nero (54–68 OC); roedd y "
     "gaer gyntaf, gwersyll ymgyrch mewn gwlad elyniaethus lle mae Taf yn nesáu at Fôr Hafren, yn fwy na’r deg erw "
     "presennol, gyda barics, storfeydd a gweithdai pren; tua 75 OC, a Chymru gyfan dan reolaeth Rhufain, fe’i hailgodwyd yn "
     "llai a thyfodd gweithdai crefftwyr y tu allan; tua 300 OC codwyd caer newydd â muriau cerrig 10 troedfedd o drwch a "
     "chlawdd pridd y tu ôl iddynt, canolfan lyngesol rhag ysbeilwyr o’r môr, a daliwyd hi nes i’r fyddin ymadael ar "
     "ddechrau’r bumed ganrif; wedyn roedd tywysogion Morgannwg yn byw i’r gogledd."))
_cc("cf-cc-normans", "history/normans/", "The Normans, 1091–1216",
    ("The Normans raised a new castle inside the old Roman fort and kept their defences in the western half, the inner "
     "ward; at its north end Fitzhamon built a motte 40 feet high, probably topped by a timber stockade around the wooden "
     "buildings of the lord, his household and garrison; Robert, Earl of Gloucester, lord of Glamorgan from 1122, ‘lauded on "
     "all sides as a brave soldier, wise statesman and patron of the arts’, is credited with the first stone keep, and at "
     "King Henry’s request held Robert, Duke of Normandy, in it from 1126 until his death in 1134; after Earl William died "
     "without a son in 1183 the lordship passed to John, and in 1217 to Gilbert de Clare.",
     "Cododd y Normaniaid gastell newydd y tu mewn i’r hen gaer Rufeinig a chadw eu hamddiffynfeydd yn yr hanner "
     "gorllewinol, y beili mewnol; yn ei phen gogleddol cododd Fitzhamon fwnt 40 troedfedd o uchder, gyda phalis pren o "
     "gwmpas adeiladau pren yr arglwydd, ei deulu a’i garsiwn mae’n debyg; i Robert, iarll Caerloyw, arglwydd Morgannwg o "
     "1122, y priodolir y gorthwr carreg cyntaf, a thrwy gais y Brenin Harri cadwodd Robert, dug Normandi, ynddo o 1126 hyd "
     "ei farw yn 1134; ar ôl i’r iarll Wiliam farw heb fab yn 1183 aeth yr arglwyddiaeth i John, ac yn 1217 i Gilbert de "
     "Clare."))
_cc("cf-cc-declares", "history/de-clares/", "The de Clares, 1217–1314",
    ("Gilbert ‘the Red’ de Clare, lord from 1262, faced the ever-present threat of attack on Cardiff, the centre of the "
     "whole lordship of Glamorgan, and rebuilt its defences in great haste: a central embattled wall linking the improved "
     "keep with the south gate and the Black Tower, and in the outer ward permanent lodgings for the knights of Glamorgan "
     "and their men during their garrison duty; his son Gilbert, who dealt well with his Welsh neighbours, fell at "
     "Bannockburn in 1314 aged 23.",
     "Wynebai Gilbert ‘Goch’ de Clare, arglwydd o 1262, fygythiad parhaus o ymosodiad ar Gaerdydd, canolfan holl "
     "arglwyddiaeth Morgannwg, ac ailgododd ei hamddiffynfeydd ar frys mawr: mur canol â bylchfuriau yn cysylltu’r "
     "gorthwr gwell â’r porth deheuol a’r Tŵr Du, ac yn y beili allanol lety parhaol i farchogion Morgannwg a’u gwŷr yn "
     "ystod eu dyletswydd garsiwn; syrthiodd ei fab Gilbert, a ymwnâi’n dda â’i gymdogion Cymreig, yn Bannockburn yn 1314 "
     "yn 23 oed."))
_cc("cf-cc-despensers", "history/despencers/", "The Despensers, 1317–1416",
    ("Under Payn de Turberville as keeper all Welshmen were removed from office, among them Llywelyn Bren, ‘a "
     "great-grandson of the Welsh hero Ifor Bach’; in 1326 Edward II and Hugh Despenser fled to Glamorgan and were taken "
     "some ten miles west of the castle; Hugh was hanged at Hereford in 1326, and one charge against him was the murder of "
     "Llywelyn Bren; in 1404 Owain broke through the west gate of Cardiff and set fire to the castle and town, the "
     "ferocity owing in some measure to the hatred still felt by the Welsh for the Despensers for the murder of Llywelyn "
     "Bren; the only place spared was the house of the Grey Friars, whose friars, it was said, had given Llywelyn’s body "
     "Christian burial.",
     "Dan Payn de Turberville yn geidwad tynnwyd pob Cymro o’i swydd, yn eu plith Llywelyn Bren, ‘gor-ŵyr i’r arwr Cymreig "
     "Ifor Bach’; yn 1326 ffodd Edward II a Hugh Despenser i Forgannwg a’u dal ryw ddeng milltir i’r gorllewin o’r castell; "
     "crogwyd Hugh yn Henffordd yn 1326, ac un cyhuddiad yn ei erbyn oedd llofruddio Llywelyn Bren; yn 1404 torrodd Owain "
     "drwy borth gorllewinol Caerdydd a rhoi’r castell a’r dref ar dân, a’r ffyrnigrwydd i’w briodoli i raddau i’r "
     "casineb a deimlai’r Cymry o hyd at y Despenseriaid am lofruddio Llywelyn Bren; yr unig le a arbedwyd oedd tŷ’r "
     "Brodyr Llwyd, a roesai, meddid, gladdedigaeth Gristnogol i gorff Llywelyn."))
_cc("cf-cc-beauchamps", "history/beauchamps/", "The Beauchamps, 1416–1449",
    ("Richard Beauchamp died in 1422 and his widow Isabel, only 23, married his kinsman of the same name, Richard "
     "Beauchamp, Earl of Warwick, counsellor of Henry V and governor of the infant Henry VI; with peace in Glamorgan he "
     "moved out of the keep and built new lodgings against the west curtain wall, the core of the present house "
     "(1423–39), in the latest taste and related in style to the Rose Tower at Windsor.",
     "Bu farw Richard Beauchamp yn 1422 a phriododd ei weddw Isabel, dim ond 23 oed, ei gâr o’r un enw, Richard Beauchamp, "
     "Iarll Warwick, cynghorwr Harri V a gwarcheidwad y baban Harri VI; gyda heddwch ym Morgannwg symudodd allan o’r "
     "gorthwr a chodi llety newydd yn erbyn y llenfur gorllewinol, craidd y tŷ presennol (1423–39), yn y dull diweddaraf "
     "ac yn debyg i Dŵr y Rhosyn yn Windsor."))
_cc("cf-cc-tudors", "history/tudors/", "The Tudors, 1486–1551",
    ("After Bosworth Henry VII gave the lordship of Cardiff to his uncle Jasper Tudor in 1486; on Jasper’s death in 1495 it "
     "returned to the Crown and stayed in royal hands through the reigns of Henry VII and Henry VIII; in 1551 Edward VI "
     "granted it to William Herbert.",
     "Ar ôl Bosworth rhoddodd Harri VII arglwyddiaeth Caerdydd i’w ewythr Siasbar Tudur yn 1486; pan fu farw Siasbar yn 1495 "
     "dychwelodd i’r Goron ac arhosodd yn nwylo’r brenin drwy deyrnasiad Harri VII a Harri VIII; yn 1551 rhoddodd Edward VI "
     "hi i William Herbert."))
_cc("cf-cc-herberts", "history/herberts/", "The Herberts and Windsors, 1551–1776",
    ("William Herbert was made Baron Herbert of Cardiff and Earl of Pembroke in 1551, when he was given Cardiff Castle with "
     "Caerphilly and Castell Coch; his son Henry, the 2nd Earl, extended and modernised it in the 1580s; in the Civil War "
     "the castle was held at one time or another by both sides and so badly damaged that the keep was abandoned as a home; "
     "Father John Lloyd and Father Philip Evans were imprisoned in the Black Tower and in 1679 hanged, drawn and quartered "
     "for high treason as Catholic priests; the Glamorgan lands passed to Thomas, 1st Viscount Windsor, on his marriage to "
     "Charlotte Herbert in 1703, and became Bute property in 1776 through the marriage of Charlotte Jane Windsor to Lord "
     "Mountstuart, later the 1st Marquess of Bute.",
     "Gwnaed William Herbert yn Farwn Herbert o Gaerdydd ac yn Iarll Penfro yn 1551, pan roddwyd iddo Gastell Caerdydd gyda "
     "Chaerffili a Chastell Coch; estynnodd a moderneiddiodd ei fab Henry, yr 2il Iarll, ef yn y 1580au; yn y Rhyfel Cartref "
     "daliwyd y castell gan y naill ochr a’r llall ar wahanol adegau a’i ddifrodi mor ddrwg nes gadael y gorthwr fel "
     "cartref; carcharwyd y Tad John Lloyd a’r Tad Philip Evans yn y Tŵr Du ac yn 1679 eu crogi, eu diberfeddu a’u "
     "chwarteru am deyrnfradwriaeth fel offeiriaid Catholig; aeth tiroedd Morgannwg i Thomas, Is-iarll Windsor cyntaf, "
     "trwy ei briodas â Charlotte Herbert yn 1703, a daethant yn eiddo i Bute yn 1776 trwy briodas Charlotte Jane Windsor "
     "â’r Arglwydd Mountstuart, Ardalydd cyntaf Bute wedyn."))
_cc("cf-cc-butes", "history/butes/", "The Butes, 1776–1947",
    ("In the 1770s Capability Brown and Henry Holland landscaped the grounds and modernised the lodgings: Brown cleared away "
     "the Lodgings of the Norman Knights and the Shire Hall, stripped the keep of its ivy, cut down the trees on the mound "
     "and filled in the moat; the 2nd Marquess developed the estate for industry and shipping; his son the 3rd Marquess, "
     "‘one of the greatest private patrons of architecture this country has seen’, was six months old when his father died "
     "in March 1848; in 1865 he invited William Burges to report on the castle, beginning a sixteen-year partnership; he set "
     "up the Bute Workshops and ‘employed the finest Welsh craftsmen’; Burges restored the south wall with a covered parapet "
     "walk; the Clock Tower stands on the site of a Roman bastion; in 1872 Bute married Gwendolen Fitzalan Howard and Burges "
     "designed a Nursery for their four children; then the Bute, Herbert, Guest and Tank Towers, the restored Octagon Tower "
     "with its timber flèche, and the Library and Banqueting Hall in the medieval range; after Burges died in 1881 William "
     "Frame built the Animal Wall and restored the newly found Roman remains; in 1922–5 the 4th Marquess rebuilt the Roman "
     "wall along Duke Street and built the Barbican Tower to John Grant’s design, and a new entrance hall was added in "
     "1927; in the Second World War the castle largely escaped enemy action, though two lodges were destroyed, and the outer "
     "walls held air-raid shelters for nearly 2,000 people; in 1947 the castle was given to the people of Cardiff by the "
     "5th Marquess of Bute.",
     "Yn y 1770au tirluniodd Capability Brown a Henry Holland y tir a moderneiddio’r llety: cliriodd Brown Lety’r "
     "Marchogion Normanaidd a Neuadd y Sir, tynnu’r eiddew oddi ar y gorthwr, torri’r coed ar y mwnt a llenwi’r ffos; "
     "datblygodd yr 2il Ardalydd yr ystad ar gyfer diwydiant a llongau; roedd ei fab y 3ydd Ardalydd, ‘un o noddwyr preifat "
     "pensaernïaeth mwyaf y wlad hon’, yn chwe mis oed pan fu farw ei dad ym Mawrth 1848; yn 1865 gwahoddodd William Burges i "
     "lunio adroddiad ar y castell, dechrau partneriaeth un mlynedd ar bymtheg; sefydlodd Weithdai Bute a ‘chyflogi’r "
     "crefftwyr Cymreig gorau’; adferodd Burges y mur deheuol gyda rhodfa gaeedig ar y bylchfur; saif y Tŵr Cloc ar safle "
     "cadarnfa Rufeinig; yn 1872 priododd Bute â Gwendolen Fitzalan Howard a chynlluniodd Burges Feithrinfa i’w pedwar "
     "plentyn; wedyn tyrau Bute, Herbert, y Gwesteion a’r Tanc, y Tŵr Wythonglog wedi’i adfer â’i bigdwr pren, a’r "
     "Llyfrgell a’r Neuadd Wledda yn y rhes ganoloesol; ar ôl marw Burges yn 1881 cododd William Frame Fur yr Anifeiliaid "
     "ac adfer yr olion Rhufeinig newydd eu darganfod; yn 1922–5 ailgododd y 4ydd Ardalydd y mur Rhufeinig ar hyd Stryd Duke "
     "a chodi Tŵr y Barbican i gynllun John Grant, ac ychwanegwyd cyntedd newydd yn 1927; yn yr Ail Ryfel Byd dihangodd y "
     "castell rhag y gelyn fwy neu lai, er i ddau borthordy gael eu dinistrio, a daliai’r muriau allanol lochesau cyrch awyr "
     "i bron i 2,000 o bobl; yn 1947 rhoddwyd y castell i bobl Caerdydd gan 5ed Ardalydd Bute."))
_cc("cf-cc-history", "explore/history/", "History of Cardiff Castle: a 2,000-year-old story on one site",
    ("For nearly 2,000 years the same site has been adapted, rebuilt and reimagined; the Romans first built a fort here at "
     "the end of the AD 50s, and a series of four forts of different sizes stood on the site; after the Norman Conquest a "
     "wooden motte and bailey was set up within the old Roman fort; in the war of 1939–45 the 4th Marquess of Bute "
     "volunteered the castle for what will likely be its last defensive role, with air-raid shelters in tunnels inside the "
     "walls where almost 2,000 residents and local workers could shelter; on the passing of the 4th Marquess in 1947 the "
     "castle and its remaining parkland were given to the city of Cardiff and its people; after a time as home of the Royal "
     "Welsh College of Music and Drama it became a major visitor attraction.",
     "Am bron i 2,000 o flynyddoedd mae’r un safle wedi’i addasu, ei ailgodi a’i ail-ddychmygu; cododd y Rhufeiniaid gaer "
     "yma gyntaf ddiwedd y 50au OC, a safodd cyfres o bedair caer o feintiau gwahanol ar y safle; ar ôl y Goncwest "
     "Normanaidd codwyd mwnt a beili pren o fewn yr hen gaer Rufeinig; yn rhyfel 1939–45 cynigiodd 4ydd Ardalydd Bute y "
     "castell ar gyfer ei waith amddiffyn olaf mae’n debyg, gyda llochesau cyrch awyr mewn twneli o fewn y muriau lle gallai "
     "bron i 2,000 o drigolion a gweithwyr lleol gysgodi; pan fu farw’r 4ydd Ardalydd yn 1947 rhoddwyd y castell a’r "
     "parcdir oedd ar ôl i ddinas Caerdydd a’i phobl; ar ôl cyfnod yn gartref i Goleg Brenhinol Cerdd a Drama Cymru daeth "
     "yn atyniad mawr i ymwelwyr."))
_cc("cf-cc-family", "explore/bute-family/", "The Bute family and Cardiff Castle",
    ("The Butes were among the wealthiest families in the world in the nineteenth century, their fortune from coal that "
     "turned Cardiff into a great port; the 3rd Marquess, working with William Burges (1827–1881), made the castle ‘not a "
     "restoration, but a re-imagining’; after the death of the 4th Marquess the family gave the castle and much of its "
     "parkland to the city of Cardiff; for 25 years it was home to the National College of Music and Drama, and since 1974 "
     "it has been one of Wales’s most popular visitor attractions.",
     "Roedd y Butes ymhlith teuluoedd cyfoethocaf y byd yn y bedwaredd ganrif ar bymtheg, a’u ffortiwn o’r glo a wnaeth "
     "Gaerdydd yn borthladd mawr; gwnaeth y 3ydd Ardalydd, gyda William Burges (1827–1881), y castell ‘nid yn adferiad, ond "
     "yn ail-ddychmygiad’; ar ôl marw’r 4ydd Ardalydd rhoddodd y teulu’r castell a llawer o’i barcdir i ddinas Caerdydd; am "
     "25 mlynedd bu’n gartref i’r Coleg Cerdd a Drama Cenedlaethol, ac ers 1974 mae’n un o atyniadau mwyaf poblogaidd "
     "Cymru."))
_cc("cf-cc-hidden", "explore/hidden/", "Hidden Cardiff Castle: wartime shelters",
    ("Inside the reconstructed Roman walls are tunnels the 4th Marquess had made, it seems so that he could take his daily "
     "walks whatever the Welsh weather; in 1939–45 he gave them for use as air-raid shelters for almost 2,000 residents and "
     "local workers, protected by the earth banks and masonry above; beneath the south-east tower, opposite one of the "
     "surviving stretches of the third-century Roman fort, is the Chariot Corner, a cement and plaster mural finished in "
     "metallic gold paint, commissioned by Cardiff City Council in the 1980s, showing the Roman invasion and the fight with "
     "the Silures.",
     "Y tu mewn i’r muriau Rhufeinig a ailgodwyd mae twneli a wnaed i’r 4ydd Ardalydd, er mwyn iddo gael cerdded bob dydd "
     "beth bynnag fyddai tywydd Cymru, mae’n debyg; yn 1939–45 rhoddodd hwy’n llochesau cyrch awyr i bron i 2,000 o "
     "drigolion a gweithwyr lleol, dan gysgod y cloddiau pridd a’r gwaith maen uwchben; dan y tŵr de-ddwyreiniol, gyferbyn "
     "ag un o’r darnau o’r gaer Rufeinig o’r drydedd ganrif sydd ar ôl, mae Cornel y Cerbyd, murlun sment a phlastr wedi’i "
     "orffen ag aur metelig, a gomisiynwyd gan Gyngor Dinas Caerdydd yn y 1980au, yn dangos y goresgyniad Rhufeinig a’r "
     "frwydr â’r Silwriaid."))
_cc("cf-cc-visit", "visit/see-do/", "See and do",
    ("A standard ticket takes in the Castle Apartments, the Norman Keep, the remains of the Roman fort, the Wartime "
     "Shelters, the Firing Line museum and the Battlement Walks along almost three sides of the outer walls; it is possible "
     "the first motte and bailey was founded by William the Conqueror himself on his way back from a pilgrimage to St "
     "David’s, and the timber was replaced by the shell keep built in stone by Robert of Gloucester early in the 1100s; the "
     "core of the house dates from the 1400s; research has shown the shelters had dormitories with bunks, kitchens, toilets "
     "and first-aid posts; daily guided house tours; a replica trebuchet; the Chariot Corner.",
     "Mae tocyn arferol yn cynnwys Fflatiau’r Castell, y Gorthwr Normanaidd, olion y gaer Rufeinig, Lochesau’r Rhyfel, "
     "amgueddfa Firing Line a’r Teithiau ar y Bylchfuriau ar hyd bron i dair ochr y muriau allanol; mae’n bosibl mai "
     "Gwilym Goncwerwr ei hun a sefydlodd y mwnt a beili cyntaf ar ei ffordd yn ôl o bererindod i Dyddewi, a daeth gorthwr "
     "cragen carreg Robert o Gaerloyw yn lle’r pren yn gynnar yn y 1100au; mae craidd y tŷ o’r 1400au; dengys ymchwil fod "
     "gan y llochesau ystafelloedd cysgu â bynciau, ceginau, toiledau a mannau cymorth cyntaf; teithiau tywys bob dydd; copi "
     "o drebuchet; Cornel y Cerbyd."))
_cc("cf-cc-today", "explore/today/", "Cardiff Castle today",
    ("The castle is owned by the city and open to the public, with concerts and events in its grounds; during the COVID-19 "
     "pandemic the grounds were opened to all as a Public Square; because the castle was given to the city and its people "
     "in 1947, local residents and workers can apply for a Castle Key giving almost unlimited free entry for at least three "
     "years.",
     "Y ddinas biau’r castell ac mae’n agored i’r cyhoedd, gyda chyngherddau a digwyddiadau ar ei dir; yn ystod pandemig "
     "COVID-19 agorwyd y tir i bawb fel Sgwâr Cyhoeddus; am i’r castell gael ei roi i’r ddinas a’i phobl yn 1947, gall "
     "trigolion a gweithwyr lleol wneud cais am Allwedd y Castell sy’n rhoi mynediad am ddim bron yn ddi-ben-draw am o "
     "leiaf dair blynedd."))
_cc("cf-cc-rooms", "explore/interiors/", "Inside Cardiff Castle: the rooms",
    ("The Banqueting Hall, the largest room, in the oldest part of the house, from the fifteenth century, decorated over "
     "nearly fifteen years: its chimneypiece shows Robert, Earl of Gloucester, riding out to battle, and its murals of 1875 "
     "the war between the Empress Matilda and King Stephen; the Library, part of Richard Beauchamp’s great hall, with five "
     "carved figures holding tablets in Greek, Hebrew, Assyrian, hieroglyphs and runes, and Burges’s own bookcases and "
     "tables, which hide radiators; the Arab Room of 1881, one of Burges’s last designs, with a gilded muqarnas ceiling and "
     "his name carved on the chimneypiece as a memorial; the Summer Smoking Room at the top of the Clock Tower, completed "
     "1874, on the theme of the Universe; the Winter Smoking Room on the passage of time, with the zodiac and Norse gods; "
     "the Chaucer Room in a fifteenth-century tower, its spire added by Burges in 1878–9; the Nursery in the Guest Tower, "
     "finished 1879, where the four Bute children had Welsh and French nursery maids who taught them both languages, and "
     "the family spent about six weeks a year at Cardiff; Lord Bute’s Bedroom in the Bute Tower, on the theme of St John; "
     "the Roof Garden of about 1875, in the style of a Roman villa, with tiles of the life of Elijah and Hebrew text; the "
     "Small Dining Room of about 1875, with a table made to hold a growing vine.",
     "Y Neuadd Wledda, yr ystafell fwyaf, yn rhan hynaf y tŷ, o’r bymthegfed ganrif, a addurnwyd dros bron i bymtheng "
     "mlynedd: mae ei simnai’n dangos Robert, iarll Caerloyw, yn marchogaeth i ryfel, a’i murluniau o 1875 y rhyfel rhwng yr "
     "Ymerodres Matilda a’r Brenin Steffan; y Llyfrgell, rhan o neuadd fawr Richard Beauchamp, gyda phum ffigur cerfiedig yn "
     "dal llechau mewn Groeg, Hebraeg, Asyreg, hieroglyffau a rhedau, a chypyrddau llyfrau a byrddau Burges ei hun, sy’n "
     "cuddio rheiddiaduron; yr Ystafell Arabaidd o 1881, un o gynlluniau olaf Burges, â nenfwd muqarnas euraid a’i enw "
     "wedi’i gerfio ar y simnai er cof amdano; Ystafell Ysmygu’r Haf ar ben y Tŵr Cloc, a orffennwyd yn 1874, ar thema’r "
     "Bydysawd; Ystafell Ysmygu’r Gaeaf ar dreigl amser, gyda’r sidydd a duwiau’r Llychlynwyr; Ystafell Chaucer mewn tŵr o’r "
     "bymthegfed ganrif, a’i meindwr a ychwanegodd Burges yn 1878–9; y Feithrinfa yn Nhŵr y Gwesteion, a orffennwyd yn "
     "1879, lle’r oedd gan bedwar plentyn Bute forynion meithrin Cymraeg a Ffrangeg a ddysgai’r ddwy iaith iddynt, a’r teulu "
     "yn treulio tua chwe wythnos y flwyddyn yng Nghaerdydd; Ystafell Wely Arglwydd Bute yn Nhŵr Bute, ar thema Sant Ioan; "
     "yr Ardd ar y To o tua 1875, ar lun fila Rufeinig, gyda theils o fywyd Elias a thestun Hebraeg; yr Ystafell Fwyta Fach "
     "o tua 1875, â bwrdd a wnaed i ddal gwinwydden yn tyfu."))


LONG["cardiff-castle"] = dict(
    en=[
        "Cardiff Castle, Castell Caerdydd in Welsh, stands in the heart of the capital of Wales, where two thousand years of history are piled one on top of another inside a single square of walls. Roman soldiers built the first fort here beside the Taf. The Normans raised a great mound inside its ruins to hold down the land of Morgannwg. Welsh lords of the hills took it by daring and by storm, and a Victorian marquess turned it into a palace of dreams before his family gave it to the people of Cardiff.[[cite:cf-cc-history,g08-coflein-cdfcastle]]",
        "|| Roman forts | From the AD 50s; the last, of stone, in the late third century[[cite:cf-cc-timeline,g08-coflein-cdfroman]]",
        "|| Norman castle | Begun about 1081; shell keep of twelve sides, early 1100s[[cite:g08-coflein-cdfcastle,cf-clark-fabric]]",
        "|| Taken by the Welsh | Ifor Bach, 1158; Owain Glyndŵr, 1404[[cite:cf-margam,cf-wylie-1404]]",
        "|| Rebuilt | William Burges for the 3rd Marquess of Bute, from 1868[[cite:g08-coflein-cdfcastle,cf-cc-butes]]",
        "|| Given to the city | 1947[[cite:cf-cc-history]]",
        "## Caer on the Taf",
        "The castle stands on the flat gravel plain between the Taf and the Rhymni, about two hundred yards from the Taf at its lowest ordinary ford. G. T. Clark, the great Victorian student of castles, saw that a river in front, a river behind and the sea close on the south made it a place any skilled commander would choose.[[cite:cf-clark-fabric]] The Ely runs a mile and a half to the west, so the site watched over the mouths of three rivers at once.[[cite:cf-ward-site]]",
        "The name keeps the memory of the oldest walls. Caer Dyf, the fort on the Taf, is the older form: from it came the English Cardiff, and from it, in time, the Welsh Caerdydd.[[cite:cf-lloyd-439]] Gerald of Wales, riding through in 1188, called it ‘the noble castle of Caerdyf, situated on the banks of the river Taf’.[[cite:cf-gerald-ivor]]",
        "## The Roman forts",
        "The Romans first built a fort here at the end of the AD 50s, in the years of the long war against the Silures, and four forts of different sizes stood on the spot in turn.[[cite:cf-cc-history,g08-coflein-cdfroman]] The last was a great stone fort with walls ten feet thick and many-sided bastions, built late in the third century to guard the coast against raiders from the sea, and held until the end of Roman rule.[[cite:cf-cc-timeline,cf-ward-plan]]",
        "For centuries those Roman walls lay hidden under the Norman banks. They were found again in 1889, when Lord Bute had part of the east bank cut away, and today the line of the castle walls is the line of the Roman fort.[[cite:cf-ward-find,g08-coflein-cdfroman]]",
        "-> event-a-fort-at-cardiff.html | The Roman forts at Cardiff",
        "## The Normans come",
        "Welsh tradition, as Sir Edward Mansel of Margam set it down in 1591, holds that Iestyn ap Gwrgant, the last king of Morgannwg, received Robert Fitzhamon and his twelve knights at Cardiff, and that after a quarrel a bloody battle was fought near the town in which Iestyn was overthrown.[[cite:g50-cardiff-mansel]] The castle may have been founded by William the Conqueror himself in about 1081, on his way home from a pilgrimage to St Davids.[[cite:cf-cc-visit,g08-coflein-cdfcastle]]",
        "It was Fitzhamon, a favourite of King William Rufus, who made Cardiff the centre of his new lordship. On the site of the Roman fortress he raised the moated mound that was the beginning of the castle, about forty feet high, crowned at first with a timber stockade.[[cite:cf-lloyd-439,cf-cc-normans]] J. E. Lloyd judged that from the banks of the Taf his knights swept the country as far as the Tawe, and that the Welsh kingdom of Morgannwg was closed.[[cite:cf-lloyd-439]]",
        "Cardiff became a borough with two churches, St Mary’s and St John’s. The sheriff of Glamorgan held his county court here, and the knights who held the outlying lands came to the castle to do their service. Each had his own lodging inside the walls.[[cite:cf-lloyd-439]]",
        "## The keep and the captive duke",
        "Fitzhamon died of a head wound in 1107. His daughter Mabel was married to Robert, Earl of Gloucester, a son of King Henry I, who ruled at Bristol and Cardiff for some twenty-five years.[[cite:cf-lloyd-439]] Earl Robert is credited with the first stone keep, the shell of twelve nearly equal sides that still crowns the mound. Clark measured it at eighty feet across, its wall nine feet thick and thirty feet high, raised on a mound thirty-two feet high from a base sixty yards across.[[cite:cf-clark-fabric,cf-cc-timeline]] John Leland, in the sixteenth century, called it the White Tower.[[cite:cf-clark-fabric]]",
        "!! cast-cardiff-castle",
        "Behind those walls Earl Robert kept a famous prisoner. Robert Curthose, Duke of Normandy, the eldest son of William the Conqueror, had lost a war with his brother Henry. In 1126 he was given into the earl’s keeping and soon brought to Cardiff, where he died in February 1134.[[cite:cf-lloyd-439,cf-morgan-curthose]] The monks of Margam wrote it in their chronicle: ‘Robertus comes Normannie apud Cardif obiit’, Robert, count of Normandy, died at Cardiff.[[cite:cf-margam]]",
        "Kings passed this way too. In 1172 Henry II, travelling home from Ireland, heard mass on Low Sunday in the chapel of St Piran at Cardiff. As he mounted his horse, says Gerald, a barefoot man in a white robe stopped him and commanded him, in the name of Christ, to forbid all trading and work on Sundays.[[cite:cf-gerald-piran,cf-lloyd-544]]",
        "## Ifor Bach’s night",
        "The proudest night in the castle’s story belongs to a Welshman. Ifor ap Meurig, lord of Senghennydd in the hills between the Rhymni and the Taf, was short of stature and so known as Ifor Bach, but Lloyd wrote that no man excelled him in daring and resource. His wife Nest was a sister of the Lord Rhys.[[cite:cf-lloyd-507]]",
        "When William, Earl of Gloucester, tried to take part of his land, Ifor struck back. Gerald of Wales tells how the castle was ringed with high walls and guarded by a hundred and twenty men-at-arms, a large body of longbowmen and a strong watch. Yet Ifor, ‘in the dead of night, secretly scaled the walls’, seized the earl, the countess and their only son and carried them off into the woods. He did not let them go until he had won back all that had been taken from him, and more besides.[[cite:cf-gerald-ivor]] The chronicle of Margam dates it to 1158.[[cite:cf-margam]]",
        "Clark thought it was probably because of Ifor’s attack that a later lord built a great wall across the castle, from the keep to the south gate, to make an inner stronghold.[[cite:cf-clark-fabric]]",
        "-> person-ifor-bach.html | Ifor Bach, lord of Senghennydd",
        "## The Welsh of the hills",
        "Ifor’s night showed that the Welsh of Glamorgan, though conquered, were not crushed, and they proved it again and again.[[cite:cf-lloyd-507]] In 1185, in a great Welsh rising, the town of Cardiff was burnt.[[cite:cf-lloyd-571]] In 1211 Ifor’s son Cadwallon led the men of the hills down into the lowlands of Glamorgan.[[cite:cf-lloyd-607]] In 1233 the castle itself was carried by assault, when the Welsh fought beside Richard Marshal and the knights of Glamorgan against the Crown.[[cite:cf-lloyd-679]]",
        "The lords of Glamorgan answered with stone. In 1267 Gruffudd ap Rhys, the last of Ifor’s line to rule Senghennydd, was seized at Cardiff and shipped to Kilkenny in Ireland, and the next year Gilbert de Clare began to build Caerphilly.[[cite:cf-lloyd-679]] At Cardiff Gilbert ‘the Red’ rebuilt the defences in great haste: a central wall linking the keep with the south gate and the Black Tower, and lodgings in the outer ward for the knights of Glamorgan when they came to guard it.[[cite:cf-cc-declares]] In 1294, when all Wales rose, Morgan ap Maredudd drove the earl of Gloucester from his lands in Glamorgan.[[cite:g46-morris-1294]]",
        "The Black Tower beside the gate held the castle’s prisons. In Clark’s day its two lowest chambers still kept their Welsh names, Stavell y Oged and Stavell Wen.[[cite:cf-clark-fabric]]",
        "## Llywelyn Bren",
        "In 1314 the last young de Clare fell at Bannockburn, and the king’s keeper of Glamorgan, Payn de Turberville, put every Welshman out of office. Among them was Llywelyn Bren of Senghennydd, a great-grandson of Ifor Bach.[[cite:cf-cc-despensers,g19-dwb-bren]] In January 1316 he rose with the men of the hills and laid siege to Caerphilly. When the fight was lost he gave himself up at Ystradfellte and asked that he alone be punished, not his followers.[[cite:g31-ogs-bren,g19-cardiffcastle-bren]]",
        "Hugh Despenser the Younger, the new lord of Glamorgan, brought him to Cardiff Castle. There, without the king’s leave or a proper trial, he was hanged, drawn and quartered, and his body was buried near the castle by the Grey Friars.[[cite:cf-cc-timeline,g31-ogs-bren]] When Despenser himself was hanged at Hereford in 1326, one of the charges against him was the murder of Llywelyn Bren.[[cite:cf-cc-despensers]]",
        "-> person-llywelyn-bren.html | Llywelyn Bren, lord of Senghennydd",
        "## Owain Glyndŵr at Cardiff",
        "Wales did not forget. In 1403 Owain Glyndŵr’s men swept through Glamorgan and pressed hard on Cardiff, and a relief force of Devon men failed to save it.[[cite:b3h-brad-cardiff,cf-wylie-1403]] In 1404 the town was taken and burnt and the garrison of the castle gave in.[[cite:cf-wylie-1404,k5-ogs-1404]] The castle’s own history says that Owain broke through the west gate and set fire to castle and town, and that the only place spared was the house of the Grey Friars, who, it was said, had buried Llywelyn Bren.[[cite:cf-cc-despensers]]",
        "-> battle-cardiff.html | Owain Glyndŵr takes Cardiff, 1404",
        "## The Beauchamp lodgings",
        "Isabel Despenser, the heiress of the lordship, was born at Cardiff Castle.[[cite:cf-clark-lords]] Her second husband, Richard Beauchamp, Earl of Warwick, repaired the south gate that Owain’s men had damaged and, with peace returned to Glamorgan, moved out of the keep.[[cite:cf-cc-timeline,cf-cc-beauchamps]] Between 1423 and 1439 he built new lodgings against the west wall, the core of the house that still stands.[[cite:cf-cc-beauchamps]]",
        "Its finest piece is the octagonal tower, seventy-five feet high, with machicolations and grotesque heads of beasts at its corners, so like Guy’s Tower at Warwick that Clark believed it the work of the same lord.[[cite:cf-clark-fabric]] Inside, on the vault of one of the bays of the hall, the painted arms of Richard Beauchamp and Isabel Despenser can still be seen.[[cite:cf-clark-fabric]]",
        "## Kingmaker, king and Tudor",
        "The lordship passed with Beauchamp heiresses to Richard Neville, Earl of Warwick, the Kingmaker, and after his death in 1471 to Richard, Duke of Gloucester, who reigned as Richard III.[[cite:cf-clark-lords]] After Bosworth, Henry VII gave Cardiff in 1486 to his uncle Jasper Tudor, the Welshman who had guarded him through his years of exile. When Jasper died in 1495 it went back to the Crown.[[cite:cf-cc-tudors]]",
        "-> person-jasper-tudor.html | Jasper Tudor, lord of Cardiff",
        "## The Herberts",
        "In 1551 Edward VI granted the castle to William Herbert, who was made Baron Herbert of Cardiff and Earl of Pembroke, with Caerphilly and Castell Coch besides. His son Henry, the 2nd Earl, enlarged and modernised the house in the 1580s.[[cite:cf-cc-herberts,cf-clark-lords]]",
        "In the Civil War the castle changed hands more than once. In 1642 the Marquis of Hertford held it while he raised an army in Glamorgan and Gwent for the king.[[cite:lr2-phil-hertford,cf-cc-timeline]] Colonel Edward Prichard of Llancaiach later became its governor for Parliament.[[cite:g09-cadw-llancaiach]] In May 1648 Colonel Horton took Cardiff before the battle of St Fagans, the largest ever fought in Wales.[[cite:g27-huk-stfagans]] The castle escaped being slighted, but the keep was left so damaged that it was never lived in again.[[cite:cf-cc-timeline]]",
        "Two Welsh priests were held in the Black Tower in those hard years: Father John Lloyd and Father Philip Evans. In 1679 they were put to death at Cardiff for their Catholic faith.[[cite:cf-cc-herberts]]",
        "## The Butes",
        "In 1776 the castle passed by marriage to Lord Mountstuart, later the 1st Marquess of Bute.[[cite:cf-cc-herberts]] He brought in Capability Brown, who cleared the knights’ lodgings and the Shire Hall from the green, stripped the ivy from the keep and cut down the trees on the mound.[[cite:cf-cc-butes]] His grandson, the 2nd Marquess, built the West Bute Dock in 1839 and began the coal trade that made Cardiff one of the great ports of the world.[[cite:g08-visitcardiff,cf-cc-butes]]",
        "The 2nd Marquess died at the castle in 1848, and his son was only six months old, ‘the richest baby in Britain’.[[cite:cf-cc-timeline]] That child grew into the 3rd Marquess, a scholar of many languages and one of the greatest patrons of architecture of his age.[[cite:cf-cc-butes]]",
        "## William Burges’s palace",
        "In 1865 the young marquess met the architect William Burges, and asked him for a report on the castle. It began a partnership of sixteen years that turned the old fortress into a Gothic dream palace.[[cite:cf-cc-timeline]] Lord Bute set up his own workshops at the castle and employed the finest Welsh craftsmen.[[cite:cf-cc-butes]] Work on the Clock Tower began in 1869 and was finished in 1874, on the site of a Roman bastion.[[cite:cf-cc-timeline,g43-cardiffcastle-timeline]]",
        "Every room tells a story. The Banqueting Hall, in the oldest part of the house, shows Robert, Earl of Gloucester, riding out to war above its fireplace. In the Library five carved figures hold tablets in Greek, Hebrew, Assyrian, hieroglyphs and runes. The Summer Smoking Room at the top of the Clock Tower is painted as the heavens, and the Arab Room of 1881, one of Burges’s last designs, has a ceiling of gilded honeycomb carving.[[cite:cf-cc-rooms]]",
        "There is a Welsh thread in the house too. The four Bute children had a Welsh nursery maid and a French one, and they learned to speak both languages in the Nursery that Burges designed for them.[[cite:cf-cc-rooms]]",
        "Burges died in 1881, after a chill caught while inspecting Castell Coch, the castle he was rebuilding for Bute on the hill above the Taf.[[cite:cf-cc-timeline,fin2-cadw-moreccoch]] His assistant William Frame carried on. Frame built the Animal Wall, put up in 1892, and rebuilt the newly found Roman walls.[[cite:cf-cc-butes,cf-cc-timeline]] In 1922–5 the 4th Marquess rebuilt the Roman wall along Duke Street as well.[[cite:cf-cc-butes]]",
        "## Shelter in the walls",
        "The castle had one more defensive duty. In the Second World War the 4th Marquess opened the tunnels inside the rebuilt Roman walls as air-raid shelters, and when the sirens sounded almost two thousand people of Cardiff sheltered there.[[cite:cf-cc-hidden,cf-cc-history]] There were dormitories with bunks, kitchens, toilets and first-aid posts.[[cite:cf-cc-visit]] The castle itself largely escaped the bombs.[[cite:cf-cc-butes]]",
        "## Given to Cardiff",
        "After the death of the 4th Marquess in 1947, the family gave the castle and much of its parkland to the city of Cardiff and its people.[[cite:cf-cc-family,cf-cc-history]] For twenty-five years it was the home of the college of music and drama, and since 1974 it has been one of the most visited places in Wales.[[cite:cf-cc-family]] A gift to the city it remains: people who live and work in Cardiff can still ask for a Castle Key that lets them in free.[[cite:cf-cc-today]]",
        "## Visiting today",
        "Cardiff Castle is owned by the city and open to all.[[cite:cf-cc-today]] A ticket takes you into the Victorian rooms, up the steps to the Norman keep, past the Roman walls and into the wartime shelters, and along the battlements on almost three sides of the castle. Firing Line, the museum of the Welsh soldier, is inside the walls.[[cite:cf-cc-visit,rg-firingline]]",
        "Beneath the south-east tower, opposite a stretch of the Roman wall, the Chariot Corner shows in gold-painted plaster the Roman invasion and the long fight of the Silures.[[cite:cf-cc-hidden]] In the grounds the city holds concerts and gatherings, so that the old fort on the Taf is still, as it always was, the meeting place of Cardiff.[[cite:cf-cc-today]]",
        "## More on Cardiff Castle",
        "-> event-a-fort-at-cardiff.html | The Roman forts at Cardiff",
        "-> person-ifor-bach.html | Ifor Bach and his night raid of 1158",
        "-> battle-cardiff.html | Owain Glyndŵr takes Cardiff, 1404",
        "-> person-llywelyn-bren.html | Llywelyn Bren, put to death at Cardiff",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, the last king of Morgannwg",
        "-> town-cardiff.html | The city of Cardiff",
    ],
    cy=[
        "Saif Castell Caerdydd yng nghanol prifddinas Cymru, lle mae dwy fil o flynyddoedd o hanes wedi’u pentyrru y naill ar ben y llall o fewn un sgwâr o furiau. Milwyr Rhufeinig a gododd y gaer gyntaf yma ger afon Taf. Cododd y Normaniaid fwnt mawr yn ei hadfeilion i ddal gwlad Morgannwg. Cipiodd arglwyddi Cymreig y bryniau ef trwy feiddgarwch ac ymosodiad, a throdd ardalydd o oes Victoria ef yn balas breuddwydion cyn i’w deulu ei roi i bobl Caerdydd.[[cite:cf-cc-history,g08-coflein-cdfcastle]]",
        "|| Caerau Rhufeinig | O’r 50au OC; yr olaf, o gerrig, ddiwedd y drydedd ganrif[[cite:cf-cc-timeline,g08-coflein-cdfroman]]",
        "|| Castell Normanaidd | Dechreuwyd tua 1081; gorthwr cragen deuddeg ochr, dechrau’r 1100au[[cite:g08-coflein-cdfcastle,cf-clark-fabric]]",
        "|| Cipiwyd gan y Cymry | Ifor Bach, 1158; Owain Glyndŵr, 1404[[cite:cf-margam,cf-wylie-1404]]",
        "|| Ailgodwyd | William Burges i 3ydd Ardalydd Bute, o 1868[[cite:g08-coflein-cdfcastle,cf-cc-butes]]",
        "|| Rhoddwyd i’r ddinas | 1947[[cite:cf-cc-history]]",
        "## Caer ar afon Taf",
        "Saif y castell ar y gwastad graean rhwng Taf a Rhymni, tua dau gan llath o afon Taf wrth ei rhyd isaf arferol. Gwelodd G. T. Clark, myfyriwr mawr y cestyll yn oes Victoria, fod afon o’i flaen, afon y tu ôl iddo a’r môr yn agos i’r de yn ei wneud yn lle y byddai unrhyw gadlywydd medrus yn ei ddewis.[[cite:cf-clark-fabric]] Mae afon Elái filltir a hanner i’r gorllewin, felly gwyliai’r safle dros aberoedd tair afon ar unwaith.[[cite:cf-ward-site]]",
        "Mae’r enw’n cadw cof am y muriau hynaf. Caer Dyf, y gaer ar afon Taf, yw’r ffurf hŷn: ohoni hi y daeth y Saesneg Cardiff, ac ohoni hi, ymhen amser, y Gymraeg Caerdydd.[[cite:cf-lloyd-439]] Galwodd Gerallt Gymro, wrth farchogaeth heibio yn 1188, ef yn ‘gastell urddasol Caerdyf, ar lannau afon Taf’.[[cite:cf-gerald-ivor]]",
        "## Y caerau Rhufeinig",
        "Cododd y Rhufeiniaid gaer yma gyntaf ddiwedd y 50au OC, ym mlynyddoedd y rhyfel hir yn erbyn y Silwriaid, a safodd pedair caer o feintiau gwahanol ar y llecyn y naill ar ôl y llall.[[cite:cf-cc-history,g08-coflein-cdfroman]] Yr olaf oedd caer gerrig fawr â muriau deg troedfedd o drwch a chadarnfeydd amlochrog, a godwyd ddiwedd y drydedd ganrif i warchod yr arfordir rhag ysbeilwyr o’r môr, ac a ddaliwyd hyd ddiwedd rheolaeth Rhufain.[[cite:cf-cc-timeline,cf-ward-plan]]",
        "Am ganrifoedd bu’r muriau Rhufeinig hynny ynghudd dan gloddiau’r Normaniaid. Cafwyd hyd iddynt eto yn 1889, pan dorrodd Arglwydd Bute ran o’r clawdd dwyreiniol i ffwrdd, a heddiw llinell y gaer Rufeinig yw llinell muriau’r castell.[[cite:cf-ward-find,g08-coflein-cdfroman]]",
        "-> event-a-fort-at-cardiff.html | Y caerau Rhufeinig yng Nghaerdydd",
        "## Dyfodiad y Normaniaid",
        "Yn ôl traddodiad Cymru, fel y’i cofnododd Syr Edward Mansel o Fargam yn 1591, croesawodd Iestyn ap Gwrgant, brenin olaf Morgannwg, Robert Fitzhamon a’i ddeuddeg marchog i Gaerdydd, ac ar ôl ffrae ymladdwyd brwydr waedlyd ger y dref lle bwriwyd Iestyn i lawr.[[cite:g50-cardiff-mansel]] Efallai mai Gwilym Goncwerwr ei hun a sefydlodd y castell tua 1081, ar ei ffordd adref o bererindod i Dyddewi.[[cite:cf-cc-visit,g08-coflein-cdfcastle]]",
        "Fitzhamon, ffefryn y Brenin Gwilym Goch, a wnaeth Gaerdydd yn ganolfan ei arglwyddiaeth newydd. Ar safle’r gaer Rufeinig cododd y mwnt a’i ffos a fu’n ddechrau’r castell, tua deugain troedfedd o uchder, gyda phalis pren ar ei ben i ddechrau.[[cite:cf-lloyd-439,cf-cc-normans]] Barnodd J. E. Lloyd fod ei farchogion wedi ysgubo’r wlad o lannau Taf hyd at afon Tawe, a bod teyrnas Gymreig Morgannwg wedi dod i ben.[[cite:cf-lloyd-439]]",
        "Daeth Caerdydd yn fwrdeistref gyda dwy eglwys, y Santes Fair a Sant Ioan. Cynhaliai siryf Morgannwg lys y sir yma, a deuai’r marchogion a ddaliai’r tiroedd pellennig i’r castell i wneud eu gwasanaeth. Roedd gan bob un ei lety ei hun o fewn y muriau.[[cite:cf-lloyd-439]]",
        "## Y gorthwr a’r dug caeth",
        "Bu farw Fitzhamon o glwyf i’w ben yn 1107. Priodwyd ei ferch Mabel â Robert, iarll Caerloyw, mab i’r Brenin Harri I, a fu’n rheoli ym Mryste a Chaerdydd am ryw bum mlynedd ar hugain.[[cite:cf-lloyd-439]] I’r iarll Robert y priodolir y gorthwr carreg cyntaf, y gragen o ddeuddeg ochr bron yn gyfartal sy’n dal i goroni’r mwnt. Mesurodd Clark ef yn bedwar ugain troedfedd ar draws, ei fur naw troedfedd o drwch a deg troedfedd ar hugain o uchder, ar fwnt deuddeg troedfedd ar hugain o uchder o sylfaen trigain llath ar draws.[[cite:cf-clark-fabric,cf-cc-timeline]] Galwodd John Leland, yn yr unfed ganrif ar bymtheg, ef yn Dŵr Gwyn.[[cite:cf-clark-fabric]]",
        "!! cast-cardiff-castle",
        "Y tu ôl i’r muriau hynny cadwodd yr iarll Robert garcharor enwog. Roedd Robert Curthose, dug Normandi, mab hynaf Gwilym Goncwerwr, wedi colli rhyfel â’i frawd Harri. Yn 1126 rhoddwyd ef yng ngofal yr iarll a’i ddwyn yn fuan i Gaerdydd, lle bu farw ym mis Chwefror 1134.[[cite:cf-lloyd-439,cf-morgan-curthose]] Ysgrifennodd mynaich Margam yn eu cronicl: ‘Robertus comes Normannie apud Cardif obiit’, bu farw Robert, iarll Normandi, yng Nghaerdydd.[[cite:cf-margam]]",
        "Daeth brenhinoedd heibio hefyd. Yn 1172 clywodd Harri II, ar ei ffordd adref o Iwerddon, offeren ar Sul y Pasg Bach yng nghapel Sant Piran yng Nghaerdydd. Wrth iddo esgyn ar ei geffyl, medd Gerallt, ataliwyd ef gan ŵr troednoeth mewn mantell wen a orchmynnodd iddo, yn enw Crist, wahardd pob masnach a gwaith ar y Sul.[[cite:cf-gerald-piran,cf-lloyd-544]]",
        "## Noson Ifor Bach",
        "I Gymro y perthyn noson falchaf hanes y castell. Roedd Ifor ap Meurig, arglwydd Senghennydd yn y bryniau rhwng Rhymni a Thaf, yn fyr o gorff ac felly fe’i gelwid yn Ifor Bach, ond ysgrifennodd Lloyd nad oedd neb yn rhagori arno mewn beiddgarwch a dyfeisgarwch. Roedd ei wraig Nest yn chwaer i’r Arglwydd Rhys.[[cite:cf-lloyd-507]]",
        "Pan geisiodd Wiliam, iarll Caerloyw, gymryd rhan o’i dir, trawodd Ifor yn ôl. Mae Gerallt Gymro’n adrodd sut yr oedd muriau uchel o gwmpas y castell a chant ac ugain o wŷr arfog, llu o saethwyr bwa hir a gwyliadwriaeth gref yn ei warchod. Eto ‘yn nhrymder nos’ dringodd Ifor y muriau’n ddirgel, cipio’r iarll, yr iarlles a’u hunig fab a’u cludo i’r coed. Ni ollyngodd hwy’n rhydd nes iddo ennill yn ôl bopeth a gymerwyd oddi arno, a rhagor.[[cite:cf-gerald-ivor]] Mae cronicl Margam yn ei ddyddio i 1158.[[cite:cf-margam]]",
        "Tybiai Clark mai oherwydd ymosodiad Ifor, mae’n debyg, y cododd arglwydd diweddarach fur mawr ar draws y castell, o’r gorthwr i’r porth deheuol, i wneud cadarnle mewnol.[[cite:cf-clark-fabric]]",
        "-> person-ifor-bach.html | Ifor Bach, arglwydd Senghennydd",
        "## Cymry’r bryniau",
        "Dangosodd noson Ifor fod Cymry Morgannwg, er eu concro, heb eu llethu, a phrofasant hynny dro ar ôl tro.[[cite:cf-lloyd-507]] Yn 1185, mewn gwrthryfel Cymreig mawr, llosgwyd tref Caerdydd.[[cite:cf-lloyd-571]] Yn 1211 arweiniodd Cadwallon, mab Ifor, wŷr y bryniau i lawr i iseldir Morgannwg.[[cite:cf-lloyd-607]] Yn 1233 cipiwyd y castell ei hun trwy ymosodiad, pan ymladdodd y Cymry ochr yn ochr â Richard Marshal a marchogion Morgannwg yn erbyn y Goron.[[cite:cf-lloyd-679]]",
        "Atebodd arglwyddi Morgannwg â cherrig. Yn 1267 daliwyd Gruffudd ap Rhys, yr olaf o linach Ifor i reoli Senghennydd, yng Nghaerdydd a’i gludo dros y môr i Kilkenny yn Iwerddon, a’r flwyddyn wedyn dechreuodd Gilbert de Clare godi Caerffili.[[cite:cf-lloyd-679]] Yng Nghaerdydd ailgododd Gilbert ‘Goch’ yr amddiffynfeydd ar frys mawr: mur canol yn cysylltu’r gorthwr â’r porth deheuol a’r Tŵr Du, a llety yn y beili allanol i farchogion Morgannwg pan ddeuent i’w warchod.[[cite:cf-cc-declares]] Yn 1294, pan gododd Cymru gyfan, gyrrodd Morgan ap Maredudd iarll Caerloyw o’i diroedd ym Morgannwg.[[cite:g46-morris-1294]]",
        "Yn y Tŵr Du wrth y porth roedd carchardai’r castell. Yn nyddiau Clark roedd ei ddwy siambr isaf yn dal i gadw eu henwau Cymraeg, Stavell y Oged a Stavell Wen.[[cite:cf-clark-fabric]]",
        "## Llywelyn Bren",
        "Yn 1314 syrthiodd yr ifanc olaf o deulu de Clare yn Bannockburn, a thynnodd ceidwad Morgannwg dros y brenin, Payn de Turberville, bob Cymro o’i swydd. Yn eu plith roedd Llywelyn Bren o Senghennydd, gor-ŵyr i Ifor Bach.[[cite:cf-cc-despensers,g19-dwb-bren]] Ym mis Ionawr 1316 cododd gyda gwŷr y bryniau a gwarchae ar Gaerffili. Pan gollwyd y frwydr ildiodd yn Ystradfellte a gofyn mai ef yn unig a gâi ei gosbi, nid ei ddilynwyr.[[cite:g31-ogs-bren,g19-cardiffcastle-bren]]",
        "Daeth Hugh Despenser yr Ieuaf, arglwydd newydd Morgannwg, ag ef i Gastell Caerdydd. Yno, heb ganiatâd y brenin na phrawf teg, fe’i crogwyd, ei ddiberfeddu a’i chwarteru, a chladdwyd ei gorff ger y castell gan y Brodyr Llwyd.[[cite:cf-cc-timeline,g31-ogs-bren]] Pan grogwyd Despenser ei hun yn Henffordd yn 1326, un o’r cyhuddiadau yn ei erbyn oedd llofruddio Llywelyn Bren.[[cite:cf-cc-despensers]]",
        "-> person-llywelyn-bren.html | Llywelyn Bren, arglwydd Senghennydd",
        "## Owain Glyndŵr yng Nghaerdydd",
        "Nid anghofiodd Cymru. Yn 1403 ysgubodd gwŷr Owain Glyndŵr drwy Forgannwg a phwyso’n galed ar Gaerdydd, a methodd llu o wŷr Dyfnaint â’i hachub.[[cite:b3h-brad-cardiff,cf-wylie-1403]] Yn 1404 cipiwyd y dref a’i llosgi ac ildiodd garsiwn y castell.[[cite:cf-wylie-1404,k5-ogs-1404]] Dywed hanes y castell ei hun i Owain dorri drwy’r porth gorllewinol a rhoi’r castell a’r dref ar dân, ac mai’r unig le a arbedwyd oedd tŷ’r Brodyr Llwyd, a gladdodd Llywelyn Bren, meddid.[[cite:cf-cc-despensers]]",
        "-> battle-cardiff.html | Owain Glyndŵr yn cipio Caerdydd, 1404",
        "## Llety’r Beauchamp",
        "Ganed Isabel Despenser, aeres yr arglwyddiaeth, yng Nghastell Caerdydd.[[cite:cf-clark-lords]] Trwsiodd ei hail ŵr, Richard Beauchamp, iarll Warwick, y porth deheuol a ddifrodwyd gan wŷr Owain ac, a heddwch wedi dychwelyd i Forgannwg, symudodd allan o’r gorthwr.[[cite:cf-cc-timeline,cf-cc-beauchamps]] Rhwng 1423 a 1439 cododd lety newydd yn erbyn y mur gorllewinol, craidd y tŷ sy’n sefyll o hyd.[[cite:cf-cc-beauchamps]]",
        "Ei ddarn gorau yw’r tŵr wythonglog, saith deg pump troedfedd o uchder, â thyllau bwrw a phennau bwystfilod grotésg ar ei gorneli, mor debyg i Dŵr Guy yn Warwick nes bod Clark yn credu mai gwaith yr un arglwydd ydoedd.[[cite:cf-clark-fabric]] Y tu mewn, ar gromen un o fwâu’r neuadd, gellir gweld o hyd arfau Richard Beauchamp ac Isabel Despenser wedi’u peintio.[[cite:cf-clark-fabric]]",
        "## Gwneuthurwr brenhinoedd, brenin a Thudur",
        "Aeth yr arglwyddiaeth gydag aeresau’r Beauchamp i Richard Neville, iarll Warwick, y Gwneuthurwr Brenhinoedd, ac ar ôl ei farw yn 1471 i Richard, dug Caerloyw, a deyrnasodd fel Richard III.[[cite:cf-clark-lords]] Ar ôl Bosworth rhoddodd Harri VII Gaerdydd yn 1486 i’w ewythr Siasbar Tudur, y Cymro a’i gwarchododd drwy flynyddoedd ei alltudiaeth. Pan fu farw Siasbar yn 1495 aeth yn ôl i’r Goron.[[cite:cf-cc-tudors]]",
        "-> person-jasper-tudor.html | Siasbar Tudur, arglwydd Caerdydd",
        "## Yr Herbertiaid",
        "Yn 1551 rhoddodd Edward VI y castell i William Herbert, a wnaed yn Farwn Herbert o Gaerdydd ac yn Iarll Penfro, gyda Chaerffili a Chastell Coch hefyd. Helaethodd a moderneiddiodd ei fab Henry, yr 2il Iarll, y tŷ yn y 1580au.[[cite:cf-cc-herberts,cf-clark-lords]]",
        "Yn y Rhyfel Cartref newidiodd y castell ddwylo fwy nag unwaith. Yn 1642 daliodd Ardalydd Hertford ef tra codai fyddin ym Morgannwg a Gwent i’r brenin.[[cite:lr2-phil-hertford,cf-cc-timeline]] Daeth y Cyrnol Edward Prichard o Lancaiach yn llywodraethwr arno dros y Senedd yn ddiweddarach.[[cite:g09-cadw-llancaiach]] Ym mis Mai 1648 cipiodd y Cyrnol Horton Gaerdydd cyn brwydr Sain Ffagan, y fwyaf a ymladdwyd erioed yng Nghymru.[[cite:g27-huk-stfagans]] Dihangodd y castell rhag ei chwalu, ond gadawyd y gorthwr mor ddrylliedig fel na fu neb yn byw ynddo byth wedyn.[[cite:cf-cc-timeline]]",
        "Cadwyd dau offeiriad o Gymru yn y Tŵr Du yn y blynyddoedd caled hynny: y Tad John Lloyd a’r Tad Philip Evans. Yn 1679 fe’u rhoddwyd i farwolaeth yng Nghaerdydd am eu ffydd Gatholig.[[cite:cf-cc-herberts]]",
        "## Teulu Bute",
        "Yn 1776 aeth y castell trwy briodas i’r Arglwydd Mountstuart, Ardalydd cyntaf Bute wedyn.[[cite:cf-cc-herberts]] Daeth â Capability Brown yno, a gliriodd lety’r marchogion a Neuadd y Sir oddi ar y lawnt, tynnu’r eiddew oddi ar y gorthwr a thorri’r coed ar y mwnt.[[cite:cf-cc-butes]] Cododd ei ŵyr, yr 2il Ardalydd, Ddoc Gorllewinol Bute yn 1839 a dechrau’r fasnach lo a wnaeth Gaerdydd yn un o borthladdoedd mawr y byd.[[cite:g08-visitcardiff,cf-cc-butes]]",
        "Bu farw’r 2il Ardalydd yn y castell yn 1848, a’i fab ond chwe mis oed, ‘y babi cyfoethocaf ym Mhrydain’.[[cite:cf-cc-timeline]] Tyfodd y plentyn hwnnw’n 3ydd Ardalydd, ysgolhaig mewn llawer iaith ac un o noddwyr pensaernïaeth mwyaf ei oes.[[cite:cf-cc-butes]]",
        "## Palas William Burges",
        "Yn 1865 cyfarfu’r ardalydd ifanc â’r pensaer William Burges, a gofyn iddo am adroddiad ar y castell. Dechreuodd bartneriaeth un mlynedd ar bymtheg a drodd yr hen gaer yn balas breuddwydion Gothig.[[cite:cf-cc-timeline]] Sefydlodd Arglwydd Bute ei weithdai ei hun yn y castell a chyflogi’r crefftwyr Cymreig gorau.[[cite:cf-cc-butes]] Dechreuwyd ar y Tŵr Cloc yn 1869 a’i orffen yn 1874, ar safle cadarnfa Rufeinig.[[cite:cf-cc-timeline,g43-cardiffcastle-timeline]]",
        "Mae pob ystafell yn adrodd stori. Mae’r Neuadd Wledda, yn rhan hynaf y tŷ, yn dangos Robert, iarll Caerloyw, yn marchogaeth i ryfel uwchben ei lle tân. Yn y Llyfrgell mae pum ffigur cerfiedig yn dal llechau mewn Groeg, Hebraeg, Asyreg, hieroglyffau a rhedau. Mae Ystafell Ysmygu’r Haf ar ben y Tŵr Cloc wedi’i pheintio fel y nefoedd, ac mae gan yr Ystafell Arabaidd o 1881, un o gynlluniau olaf Burges, nenfwd o gerfwaith diliau euraid.[[cite:cf-cc-rooms]]",
        "Mae edau Gymreig yn y tŷ hefyd. Roedd gan bedwar plentyn Bute forwyn feithrin Gymraeg ac un Ffrangeg, a dysgasant siarad y ddwy iaith yn y Feithrinfa a gynlluniodd Burges ar eu cyfer.[[cite:cf-cc-rooms]]",
        "Bu farw Burges yn 1881, ar ôl annwyd a gafodd wrth archwilio Castell Coch, y castell yr oedd yn ei ailgodi i Bute ar y bryn uwchben afon Taf.[[cite:cf-cc-timeline,fin2-cadw-moreccoch]] Parhaodd ei gynorthwywr William Frame â’r gwaith. Cododd Frame Fur yr Anifeiliaid, a osodwyd yn 1892, ac ailgododd y muriau Rhufeinig newydd eu darganfod.[[cite:cf-cc-butes,cf-cc-timeline]] Yn 1922–5 ailgododd y 4ydd Ardalydd y mur Rhufeinig ar hyd Stryd Duke hefyd.[[cite:cf-cc-butes]]",
        "## Lloches yn y muriau",
        "Roedd gan y castell un gwaith amddiffyn arall. Yn yr Ail Ryfel Byd agorodd y 4ydd Ardalydd y twneli y tu mewn i’r muriau Rhufeinig a ailgodwyd yn llochesau cyrch awyr, a phan seiniai’r seirenau cysgodai bron i ddwy fil o bobl Caerdydd yno.[[cite:cf-cc-hidden,cf-cc-history]] Roedd ystafelloedd cysgu â bynciau, ceginau, toiledau a mannau cymorth cyntaf.[[cite:cf-cc-visit]] Dihangodd y castell ei hun rhag y bomiau fwy neu lai.[[cite:cf-cc-butes]]",
        "## Rhodd i Gaerdydd",
        "Ar ôl marw’r 4ydd Ardalydd yn 1947, rhoddodd y teulu’r castell a llawer o’i barcdir i ddinas Caerdydd a’i phobl.[[cite:cf-cc-family,cf-cc-history]] Am bum mlynedd ar hugain bu’n gartref i’r coleg cerdd a drama, ac ers 1974 mae’n un o’r lleoedd yr ymwelir â nhw fwyaf yng Nghymru.[[cite:cf-cc-family]] Rhodd i’r ddinas ydyw o hyd: gall pobl sy’n byw ac yn gweithio yng Nghaerdydd ofyn am Allwedd y Castell sy’n eu gadael i mewn am ddim.[[cite:cf-cc-today]]",
        "## Ymweld heddiw",
        "Y ddinas biau Castell Caerdydd ac mae’n agored i bawb.[[cite:cf-cc-today]] Mae tocyn yn eich tywys i’r ystafelloedd Fictoraidd, i fyny’r grisiau i’r gorthwr Normanaidd, heibio’r muriau Rhufeinig ac i mewn i lochesau’r rhyfel, ac ar hyd y bylchfuriau ar bron i dair ochr y castell. Mae Firing Line, amgueddfa’r milwr Cymreig, o fewn y muriau.[[cite:cf-cc-visit,rg-firingline]]",
        "Dan y tŵr de-ddwyreiniol, gyferbyn â darn o’r mur Rhufeinig, mae Cornel y Cerbyd yn dangos mewn plastr wedi’i beintio’n aur y goresgyniad Rhufeinig a brwydr hir y Silwriaid.[[cite:cf-cc-hidden]] Ar y tir mae’r ddinas yn cynnal cyngherddau a chynulliadau, fel bod yr hen gaer ar afon Taf, fel erioed, yn fan cyfarfod i Gaerdydd.[[cite:cf-cc-today]]",
        "## Rhagor am Gastell Caerdydd",
        "-> event-a-fort-at-cardiff.html | Y caerau Rhufeinig yng Nghaerdydd",
        "-> person-ifor-bach.html | Ifor Bach a’i gyrch liw nos yn 1158",
        "-> battle-cardiff.html | Owain Glyndŵr yn cipio Caerdydd, 1404",
        "-> person-llywelyn-bren.html | Llywelyn Bren, a roddwyd i farwolaeth yng Nghaerdydd",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, brenin olaf Morgannwg",
        "-> town-cardiff.html | Dinas Caerdydd",
    ])
