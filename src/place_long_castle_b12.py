"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b12:
Barry Castle (new place "barry-castle"), Benton Castle in Pembrokeshire (new place "benton-castle"), Bronllys Castle (new
place "bronllys-castle") and Builth Castle (new place "builth-castle"). Same format as src/place_long_castle_b01.py.
None of the four had a place, a LONG, a GROW or a five-minute ADD before, so nothing was cut from the shared files.

New sources, prefix cb12-, each opened and read on 2 December 2026: Samuel Lewis, A Topographical Dictionary of Wales
(1849, British History Online: Barry, Barry Island, Bronllys, Builth); G. T. Clark, Mediaeval Military Architecture in
England (1884), vol. I (Bronllys Tower, the Castle of Builth, the castles of the late twelfth century); G. T. Clark, The
Land of Morgan (1883); J. E. Lloyd, A History of Wales (1911), vol. II; John E. Morris, The Welsh Wars of Edward I (1901);
Gerald of Wales, The Itinerary through Wales (Everyman, 1908); The Itinerary in Wales of John Leland, ed. L. Toulmin Smith
(1906); Richard Fenton, A Historical Tour through Pembrokeshire (1811); the Royal Commission's Inventory of the County of
Pembroke (1925), which quotes G. T. Clark's account of Benton in Archaeologia Cambrensis (1865); Cadw's visitor page for
Castell Bronllys. Older keys (g02-, g05-, b3g-, bt-, t3b-, sp-, cb03-) are reused for what their notes say.

Sources are thin for Barry and Benton: the Cadw reports for both could not be found from the cloud, and Coflein is blocked,
so those two pages hold what the old books say (about 1,500 and 1,400 words). Left out for want of a source that could be
opened: the dates of the present ruins at Barry beyond Clark's "Henry III or Edward I"; the twentieth-century owners of
Benton.

Builth deepened 4 December 2026 (keys cbb-): the 1282 part told as a betrayal, as Ifan asked on 3 December 2026
(memory: llywelyn-death-rule): the trap at Aberedw, the smith, the castle's garrison refusing the prince, the saying
"Bradwyr Aberedw, Bradwyr Buallt", the letter in false names; the killer is never named. New sources: Theophilus Jones,
History of Brecknock, vol. I (Glanusk edition, 1909), pp. 85-88, and Brut y Tywysogion (Rolls Series, 1860) on Buellt.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_CLARK = ("G. T. Clark (London: Wyman and Sons, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive")
_MORGAN = ("G. T. Clark (London: Whiting and Co., 1883); Internet Archive", "G. T. Clark (Llundain: Whiting and Co., 1883); Internet Archive")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_MORRIS = ("John E. Morris (Oxford: Clarendon Press, 1901); Internet Archive", "John E. Morris (Rhydychen: Clarendon Press, 1901); Internet Archive")
_GERALD = ("Giraldus Cambrensis, tr. Sir Richard Colt Hoare, introduction by W. Llewelyn Williams (London: J. M. Dent, Everyman’s Library, 1908); Internet Archive",
           "Gerallt Gymro, cyf. Syr Richard Colt Hoare, rhagymadrodd gan W. Llewelyn Williams (Llundain: J. M. Dent, Everyman’s Library, 1908); Internet Archive")
_LELAND = ("John Leland, ed. Lucy Toulmin Smith (London: George Bell and Sons, 1906; written about 1536–39); Internet Archive",
           "John Leland, gol. Lucy Toulmin Smith (Llundain: George Bell and Sons, 1906; ysgrifennwyd tua 1536–39); Internet Archive")
_FENTON = ("Richard Fenton (London: Longman, Hurst, Rees, Orme and Co., 1811); Internet Archive",
           "Richard Fenton (Llundain: Longman, Hurst, Rees, Orme and Co., 1811); Internet Archive")
_RCAHM = ("Royal Commission on Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1925); Internet Archive",
          "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1925); Internet Archive")

# ---------- shared ----------
_s("cb12-lewis-barry", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Barry; Barry Island", *_LEWIS,
   "Barry is a parish on the shore of the Bristol Channel, 10 miles south-west of Cardiff, with 104 people in 1841; the manor "
   "belonged to the six sons of the late Sir Samuel Romilly; the church is dedicated to St Nicholas; ‘the only memorial of the "
   "ancient castle that stood here, is its gateway, which still remains’. Barry Island is a small islet joined to the mainland "
   "by a narrow isthmus dry at low water, about a mile and a half round and about 300 acres; Barry is supposed to take its name "
   "from St Baruch, who was buried there; in later times it was held by the family of Barri, of whom Giraldus de Barri was the most "
   "distinguished, born at Manorbier; some of the family later settled in Ireland and were ennobled; on the western side of the "
   "island, opposite the ruins of Barry Castle, were faint traces of a similar building and of two ancient chapels.",
   "Plwyf ar lan Môr Hafren yw’r Barri, 10 milltir i’r de-orllewin o Gaerdydd, gyda 104 o bobl yn 1841; roedd y faenor yn eiddo i "
   "chwe mab y diweddar Syr Samuel Romilly; cysegrwyd yr eglwys i Sant Nicolas; ‘yr unig gofeb o’r hen gastell a safai yma yw ei "
   "borth, sy’n aros o hyd’. Ynys fechan yw Ynys y Barri wedi’i chysylltu â’r tir mawr gan wddf cul sy’n sych ar drai, tua milltir "
   "a hanner o’i hamgylch a thua 300 erw; tybir mai o Sant Baruch, a gladdwyd yno, y daw’r enw; yn ddiweddarach daliwyd hi gan "
   "deulu Barri, a’r enwocaf ohonynt oedd Gerallt de Barri, a aned ym Maenorbŷr; ymsefydlodd rhai o’r teulu yn Iwerddon wedyn a’u "
   "gwneud yn arglwyddi; ar ochr orllewinol yr ynys, gyferbyn ag adfeilion Castell y Barri, roedd olion gwan adeilad tebyg a dau hen gapel.",
   _BHO + "pp68-81")
_s("cb12-gerald-barry", "Gerald, Itinerary", "Gerallt, Hanes y Daith",
   "The Itinerary through Wales, book I, chapter 6, pp. 60–61", *_GERALD,
   "Gerald: not far from Cardiff is a small island near the shore of the Severn, called Barri from St Baroc, who once lived there and "
   "whose remains lie in a chapel overgrown with ivy; ‘from hence a noble family, of the maritime parts of South Wales, who owned this "
   "island and the adjoining estates, received the name of de Barri’; in a rock near the entrance of the island is a small cavity where "
   "a noise is heard like smiths at work, bellows, hammers, grinding of tools and roaring furnaces. Hoare’s note: the Barrys in Ireland, "
   "as well as Gerald’s family, are said to take their name from the island.",
   "Gerallt: heb fod ymhell o Gaerdydd mae ynys fechan ger glan Hafren, o’r enw Barri, o Sant Baroc, a fu’n byw yno unwaith ac y mae "
   "ei weddillion mewn capel dan iorwg; ‘oddi yma y cafodd teulu bonheddig o arfordir De Cymru, a oedd yn berchen ar yr ynys hon a’r "
   "stadau gerllaw, yr enw de Barri’; mewn craig ger mynedfa’r ynys mae twll bach lle clywir sŵn fel gofaint wrth eu gwaith, megin, "
   "morthwylion, hogi offer a rhuo ffwrneisi. Nodyn Hoare: dywedir bod teulu Barry yn Iwerddon, yn ogystal â theulu Gerallt, yn cael eu henw o’r ynys.",
   "https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt")
_s("cb12-gerald-intro", "Williams, Introduction", "Williams, Rhagymadrodd",
   "The Itinerary through Wales, Introduction, pp. vii–viii", *_GERALD,
   "Gerald the Welshman was born, probably in 1147, at Manorbier Castle; his father, William de Barri, took his name from the little "
   "island of Barry off the coast of Glamorgan; his mother, Angharad, was the daughter of Gerald de Windsor and Princess Nest, daughter "
   "of Rhys ap Tewdwr; he was reared in the traditions of the House of Dinefwr; ‘with a true instinct’ he described himself as a Welshman.",
   "Ganed Gerallt Gymro, yn 1147 fwy na thebyg, yng Nghastell Maenorbŷr; cymerodd ei dad, William de Barri, ei enw o ynys fechan y "
   "Barri ger arfordir Morgannwg; ei fam oedd Angharad, merch Gerallt de Windsor a’r Dywysoges Nest, merch Rhys ap Tewdwr; fe’i "
   "magwyd yn nhraddodiadau Tŷ Dinefwr; ‘gyda greddf gywir’ galwodd ei hun yn Gymro.",
   _AO + "itinerarythroug00girauoft")
_s("cb12-lloyd-barri", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 423, 538, 555", *_LLOYD,
   "Manorbier was the home of Odo of Barry; about 1130 Odo was succeeded by his son William, who married Angharad, daughter of Gerald "
   "of Windsor, and became the father of Giraldus Cambrensis; the Pipe Roll of 1130 shows ‘Willelmus filius Odonis de Barri’ paying for "
   "his father’s land; the family took its name from Barry Island on the coast of Glamorgan; in May 1169 Robert of Barry, Gerald’s "
   "brother, landed at Bannow Bay near Waterford with Robert fitz Stephen; Giraldus was born at Manorbier about 1146, and his brother "
   "Robert was one of the foremost of the invaders of Ireland, and another brother, Philip, also took part.",
   "Maenorbŷr oedd cartref Odo o’r Barri; tua 1130 dilynwyd Odo gan ei fab William, a briododd Angharad, merch Gerallt de Windsor, "
   "a dod yn dad i Gerallt Gymro; mae Rhôl y Pib 1130 yn dangos ‘Willelmus filius Odonis de Barri’ yn talu am dir ei dad; cymerodd y "
   "teulu ei enw o Ynys y Barri ar arfordir Morgannwg; ym Mai 1169 glaniodd Robert o’r Barri, brawd Gerallt, ym Mae Bannow ger "
   "Waterford gyda Robert fitz Stephen; ganed Gerallt ym Maenorbŷr tua 1146, ac roedd ei frawd Robert ymhlith blaenaf goresgynwyr Iwerddon, a chymerodd brawd arall, Philip, ran hefyd.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb12-leland-barry", "Leland, Itinerary in Wales", "Leland, Itinerary in Wales",
   "The Itinerary in Wales of John Leland, Part III (Glamorgan), pp. 23–24", *_LELAND,
   "From Sully mouth to Aberbarrey, where a little rill of fresh water comes to the Severn, is about a mile; ‘On this bekke stondith "
   "the castelle of Barrey aboute a quarter of a mile beyond the west ripe of it. This castelle stondith on a litle hil, and most of it "
   "is in ruine. Master S. John of Bedfordshir is lorde of it. Maurice S. John, uncle to Syr John S. John, was owner of it.’ Barrey Isle "
   "lies right against the brook mouth; at full sea the passage is a flight-shot over; at low water there is a broken causeway; the isle "
   "is about a mile round, with very good corn, grass and some wood.",
   "O aber Sili i Aberbarrey, lle daw nant fach o ddŵr croyw i Hafren, mae tua milltir; ‘Ar y nant hon saif castell y Barri tua "
   "chwarter milltir y tu hwnt i’w glan orllewinol. Saif y castell hwn ar fryn bach, ac mae’r rhan fwyaf ohono’n adfail. Meistr S. John "
   "o Swydd Bedford yw ei arglwydd. Maurice S. John, ewythr Syr John S. John, oedd ei berchen.’ Gorwedd Ynys y Barri gyferbyn ag aber "
   "y nant; ar benllanw mae’r groesfan gymaint ag ergyd saeth; ar drai mae sarn doredig; mae’r ynys tua milltir o’i hamgylch, gydag ŷd, "
   "glaswellt da a pheth coed.",
   _AO + "itineraryinwales00lelauoft")
_s("cb12-clark-morgan", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan: its Conquest and its Conquerors, pp. 15, 26–28, 54, 70", *_MORGAN,
   "Barry is among the names of knightly tenants of the Honour of Gloucester found in Glamorgan in the 11th to 13th centuries, many also holding lands in Devon, Dorset and Somerset; ‘every landowner’s house was literally his castle’; ‘within "
   "a radius of six miles from Barry, half the circle being occupied by the sea, were twelve castles’; in the reign of Henry III, ‘a great age for castle building in Wales’, many strong places in Glamorgan were renewed, and to that reign or "
   "Edward I ‘are due the fine gateways at Neath and Llanblethian, a smaller one at Barry’; among the knights from the lordship who won "
   "and settled estates in Ireland after 1169 were Barry, Cogan, Kenefek, Penrice, Scurlock and about a hundred others; Clark prints a "
   "Latin verse on the island ‘Barri dicta antiquitus’ near Cardiff, where an ear put to a small cleft hears bellows, metal and furnaces.",
   "Mae Barry ymhlith enwau marchogion Anrhydedd Caerloyw a geir ym Morgannwg yn yr 11eg i’r 13eg ganrif, a llawer yn dal tiroedd yn Nyfnaint, Dorset a Gwlad yr Haf hefyd; ‘roedd tŷ pob tirfeddiannwr yn llythrennol yn gastell iddo’; ‘o fewn chwe milltir i’r "
   "Barri, a hanner y cylch yn fôr, roedd deuddeg castell’; i deyrnasiad Harri III neu Edward I ‘y perthyn pyrth gwych Castell-nedd a "
   "Llanfleiddan, ac un llai yn y Barri’; ymhlith marchogion yr arglwyddiaeth a enillodd ac a ymsefydlodd ar stadau yn Iwerddon wedi "
   "1169 roedd Barry, Cogan, Kenefek, Penrice, Scurlock a thua chant arall; mae Clark yn argraffu pennill Lladin ar yr ynys ‘a elwid "
   "gynt yn Barri’ ger Caerdydd, lle clyw clust wrth hollt fach sŵn megin, metel a ffwrneisi.",
   _AO + "landofmorganbein00clarrich")

# ---------- Bronllys ----------
_s("cb12-lewis-bronllys", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Bronllŷs, or Brynllys (Brwynllŷs)", *_LEWIS,
   "Bronllys parish, 8 miles north-east of Brecon on the road to Hay, near the river Llynfi; its castle on the summit of an artificial "
   "mount on the banks of the Llynfi seems designed to protect the pass of that river and to communicate with the strong post at Dinas, "
   "about three miles south; its origin is obscure; the first historical notice is in the reign of Henry I, who granted it with the "
   "castle of Llandovery and the manor of Cantref Bychan to Richard Fitz-Pons; it passed to the de Clifford, Giffard, de Bohun and "
   "Stafford families, and on the attainder of the last Duke of Buckingham under Henry VIII to the Crown; towards the end of the 12th "
   "century it was damaged by fire, when Mahel, lord of Brecknock, was killed by a falling stone; the remains are one lofty round tower "
   "of great solidity, of small hewn stones, its first entrance high above the ground, probably reached by wooden steps; the house "
   "Trefithel is said to be named from Ithel, King of Gwent, slain by the men of Brycheiniog about 846; the Llynfi joins the Wye near Glasbury.",
   "Plwyf Bronllys, 8 milltir i’r gogledd-ddwyrain o Aberhonddu ar y ffordd i’r Gelli, ger afon Llynfi; mae’r castell ar gopa twmpath "
   "gwneud ar lan Llynfi fel petai i warchod bwlch yr afon a chysylltu â’r amddiffynfa gref yn Ninas, tua thair milltir i’r de; mae ei "
   "darddiad yn dywyll; daw’r sôn hanesyddol cyntaf yn nheyrnasiad Harri I, a’i rhoddodd gyda chastell Llanymddyfri a maenor y Cantref "
   "Bychan i Richard Fitz-Pons; aeth i deuluoedd de Clifford, Giffard, de Bohun a Stafford, ac wedi difreinio Dug olaf Buckingham dan "
   "Harri VIII i’r Goron; tua diwedd y 12fed ganrif fe’i difrodwyd gan dân, pan laddwyd Mahel, arglwydd Brycheiniog, gan garreg yn "
   "cwympo; yr hyn sy’n aros yw un tŵr crwn uchel, cadarn iawn, o gerrig nadd bach, a’i fynedfa gyntaf ymhell uwchben y llawr, trwy "
   "risiau pren mae’n debyg; dywedir bod tŷ Trefithel wedi’i enwi ar ôl Ithel, Brenin Gwent, a laddwyd gan wŷr Brycheiniog tua 846; "
   "mae Llynfi’n ymuno â Gwy ger y Clas-ar-Wy.",
   _BHO + "pp130-134")
_s("cb12-clark-bronllys", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 283–286: Bronllys Tower, Brecknockshire", *_CLARK,
   "Bronllys Tower stands on the left bank of the Llynfi, close north of Talgarth, on the old way between Hereford and Brecon, on a "
   "mound largely artificial, perhaps 60 feet above the stream; the tower stood within a base court; it is 37 feet across at the base, "
   "battering in to 12 feet up where a bold string-course girds it, then 34 feet across to the top, now about 60 and perhaps once 70 "
   "feet high; a basement and three floors; the vaulted basement, walls 9 feet 6 inches thick, lit only by a high loop, with a hollow in its floor that may mark a well and two later breaches showing drains in the wall, was reached only by a trap door and eight "
   "steep steps from the first floor; the first floor was entered by a door 12 feet above the ground, by outside steps, probably of "
   "wood; the second floor, the best room, had a hooded fireplace and a window with a cinquefoil head; mural stairs led up; the third "
   "floor had a garderobe, a small fireplace and windows; the door and window dressings are excellent; the walls may be assigned to the "
   "first quarter of the 13th century, and the tower was lived in, as a place of defence and then a dwelling, for two and a half "
   "centuries more, with later alterations.",
   "Saif Tŵr Bronllys ar lan chwith Llynfi, ychydig i’r gogledd o Dalgarth, ar yr hen ffordd rhwng Henffordd ac Aberhonddu, ar dwmpath "
   "gwneud gan mwyaf, tua 60 troedfedd uwchben yr afon; safai’r tŵr o fewn beili; mae’n 37 troedfedd ar draws wrth ei droed, yn culhau "
   "i 12 troedfedd i fyny lle mae cwrs llinyn amlwg o’i amgylch, ac yna’n 34 troedfedd ar draws i’r brig, sydd tua 60 troedfedd ac efallai "
   "70 gynt; islawr a thri llawr; dim ond drwy ddrws trap ac wyth gris serth o’r llawr cyntaf y ceid mynd i’r islawr bwaog, â muriau 9 "
   "troedfedd 6 modfedd o drwch, dim ond saethdwll uchel yn ei oleuo, pant a allai nodi ffynnon yn ei lawr a dau dwll diweddarach yn dangos draeniau yn y mur; ceid mynd i’r llawr cyntaf trwy ddrws 12 troedfedd uwchben y llawr, ar risiau allanol, o bren mae’n "
   "debyg; roedd gan yr ail lawr, yr ystafell orau, le tân â chwfl a ffenestr â phen pumdalen; arweiniai grisiau yn y mur i fyny; roedd "
   "gan y trydydd llawr dŷ bach, lle tân bychan a ffenestri; mae fframiau’r drysau a’r ffenestri’n ardderchog; gellir rhoi’r muriau i "
   "chwarter cyntaf y 13eg ganrif, a bu pobl yn byw yn y tŵr, fel amddiffynfa ac yna’n gartref, am ddwy ganrif a hanner wedyn, gyda newidiadau diweddarach.",
   _AO + "medivalmilitarya01clar")
_s("cb12-gerald-bronllys", "Gerald, Itinerary", "Gerallt, Hanes y Daith",
   "The Itinerary through Wales, book I, chapter 2, pp. 27–29", *_GERALD,
   "Mahel, youngest but one of the sons of Earl Milo, being entertained by Walter de Clifford in the castle of Brendlais, the house "
   "was by accident burned down, and a stone falling from the principal tower struck him a mortal blow; he died within the first year "
   "of his rule. Brachanus (Brychan), a powerful ruler of old, gave his name to the province of Brycheiniog; the British histories say "
   "he had twenty-four daughters, who gave their lives to religion. Hoare’s notes: Brendlais, or Brynllys, is a small village between "
   "Brecon and Hay, where a stately round tower marks the castle of the Cliffords; Richard de Pwns had from Henry I the Cantref Bychan "
   "and Llandovery castle; a later Walter de Clifford married Margaret, daughter of Llywelyn, prince of Wales, and widow of John de Braose.",
   "Pan oedd Mahel, yr ieuengaf ond un o feibion yr Iarll Milo, yn westai i Walter de Clifford yng nghastell Brendlais, llosgodd y tŷ "
   "drwy ddamwain, a tharodd carreg a gwympodd o’r prif dŵr ergyd farwol iddo; bu farw cyn diwedd blwyddyn gyntaf ei lywodraeth. "
   "Rhoddodd Brachanus (Brychan), rheolwr grymus gynt, ei enw i dalaith Brycheiniog; dywed yr hanesion Brythonig fod iddo bedair merch "
   "ar hugain, a roddodd eu bywydau i grefydd. Nodiadau Hoare: pentref bach rhwng Aberhonddu a’r Gelli yw Brendlais, neu Brynllys, lle "
   "mae tŵr crwn urddasol yn nodi castell teulu Clifford; cafodd Richard de Pwns y Cantref Bychan a chastell Llanymddyfri gan Harri I; "
   "priododd Walter de Clifford diweddarach Marged, merch Llywelyn, tywysog Cymru, a gweddw John de Braose.",
   "https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt")
_s("cb12-lloyd-bronllys", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 438, 547, 662, 677–678", *_LLOYD,
   "Talgarth, the ancient capital of Brycheiniog, was kept by Bernard de Neufmarché in his own hands; about the middle of the 12th "
   "century Walter, son of Richard fitz Pons, held the commote of Cantref Selyf and ruled it ‘from his castle of Bronllys overhanging "
   "the Llynfi’; Henry, son of Earl Miles, was slain in Gwent on 12 April 1175, and his brother Mahel a few months later was killed in "
   "a fire at Walter Clifford’s castle of Bronllys, when a stone from the summit of the keep fell on his head; the inheritance was then "
   "divided, and Brecknock went to Bertha, wife of William de Braose, lord of Radnor and Builth; Henry III was at ‘Brenles (= Bronllys)’ "
   "on 20 September 1223; in August 1233 Henry moved against Richard Marshal, Earl of Pembroke, and took measures against ‘the earl’s ally, Walter Clifford’; Walter’s lands were seized and the king held his castles of Bronllys and Glasbury, "
   "until Walter made his peace on 17 September at Shrewsbury.",
   "Cadwodd Bernard de Neufmarché Dalgarth, hen brifddinas Brycheiniog, yn ei law ei hun; tua chanol y 12fed ganrif daliai Walter, mab "
   "Richard fitz Pons, gwmwd Cantref Selyf a’i reoli ‘o’i gastell ym Mronllys uwchben Llynfi’; lladdwyd Harri, mab yr Iarll Miles, yng "
   "Ngwent ar 12 Ebrill 1175, ac ymhen ychydig fisoedd lladdwyd ei frawd Mahel mewn tân yng nghastell Walter Clifford ym Mronllys, pan "
   "gwympodd carreg o ben y gorthwr ar ei ben; rhannwyd yr etifeddiaeth wedyn, ac aeth Brycheiniog i Bertha, gwraig William de Braose, "
   "arglwydd Maesyfed a Buellt; roedd Harri III yn ‘Brenles (= Bronllys)’ ar 20 Medi 1223; yn Awst 1233 symudodd Harri yn erbyn Richard Marshal, Iarll Penfro, a chymryd camau yn erbyn ‘cynghreiriad yr iarll, Walter Clifford’; cipiwyd tiroedd Walter "
   "a daliodd y brenin ei gestyll ym Mronllys a’r Clas-ar-Wy, nes i Walter wneud ei heddwch ar 17 Medi yn Amwythig.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb12-leland-bronllys", "Leland, Itinerary in Wales", "Leland, Itinerary in Wales",
   "The Itinerary in Wales of John Leland, Part VI (Brecknockshire), p. 109", *_LELAND,
   "‘Broynlles (a place wher [russhis] grouith) Castel in the midde way betwix the Hay and Breknok. It standith in the hundrede of "
   "Cantercely.’ The editor adds: Brwyn-llys, the court of (the man) Brwyn.",
   "‘Broynlles (lle mae [brwyn] yn tyfu) Castell hanner ffordd rhwng y Gelli ac Aberhonddu. Saif yng nghantref Selyf.’ Ychwanega’r "
   "golygydd: Brwyn-llys, llys (y gŵr) Brwyn.",
   _AO + "itineraryinwales00lelauoft")
_s("cb12-cadw-bronllys", "Cadw, Castell Bronllys", "Cadw, Castell Bronllys",
   "Castell Bronllys: visitor page", *("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
   "First built as a motte-and-bailey castle in the late 11th or early 12th century; the surviving stone tower dates from the 13th "
   "century; visitors can climb the tower’s three floors, with far-reaching views; in disputed March border land the castle passed from "
   "English to Welsh hands several times; it was repaired in the early 15th century in response to the rising of Owain Glyndŵr before "
   "falling into ruin; remnants of walls and the deep fosse (dry moat) can still be seen; free entry, open daily 10am to 4pm.",
   "Codwyd gyntaf yn gastell mwnt a beili ddiwedd yr 11eg ganrif neu ddechrau’r 12fed; o’r 13eg ganrif y daw’r tŵr carreg sy’n aros; gall "
   "ymwelwyr ddringo tri llawr y tŵr, gyda golygfeydd pell; yn nhir dadleuol gororau’r Mers aeth y castell o ddwylo’r Saeson i ddwylo’r "
   "Cymry sawl gwaith; fe’i hatgyweiriwyd ddechrau’r 15fed ganrif oherwydd gwrthryfel Owain Glyndŵr cyn mynd yn adfail; gellir gweld olion "
   "muriau a’r ffos sych ddofn o hyd; mynediad am ddim, ar agor bob dydd 10am i 4pm.",
   "https://cadw.gov.wales/visit/places-to-visit/castell-bronllys")

# ---------- Builth ----------
_s("cb12-lewis-builth", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Builth, or Llanvair-yn-Muallt", *_LEWIS,
   "The proper name of the parish is Llanfair-ym-Muallt, St Mary’s in Builth; Buallt is derived from bu, an ox, and allt, a wooded "
   "height; the town arose after a castle was built, probably by the Normans under Bernard de Neufmarché about 1098; Philip de Braose "
   "conquered lands of Elystan Glodrydd on the Wye and made the lordship of Builth; William de Braose, a steadfast ally of Henry III, was "
   "made prisoner by Llywelyn, to whom the lordship of Builth, with a large sum of money, was given for his ransom; the castle, held under "
   "Prince Edward by Roger Mortimer, was taken in the night in 1260 by Llywelyn ap Gruffudd while Mortimer was away at Parliament, and "
   "Mortimer was later acquitted by the council; in 1282 Llywelyn came to Aberedw, about four miles below the town; John Giffard was "
   "afterwards governor of the castle for the Crown; on 20 December 1691 a fire raged for five hours and destroyed the homes of "
   "forty-one families; a stone bridge of six arches was built over the Wye in 1770.",
   "Enw cywir y plwyf yw Llanfair-ym-Muallt, eglwys Fair ym Muallt; daw Buallt o bu, ych, ac allt, llethr goediog; tyfodd y dref wedi codi "
   "castell, gan y Normaniaid dan Bernard de Neufmarché tua 1098 mae’n debyg; gorchfygodd Philip de Braose diroedd Elystan Glodrydd ar Wy "
   "a gwneud arglwyddiaeth Buellt; daliwyd William de Braose, cynghreiriad ffyddlon i Harri III, yn garcharor gan Lywelyn, a rhoddwyd "
   "arglwyddiaeth Buellt iddo, gyda swm mawr o arian, yn bridwerth; cipiwyd y castell, a ddelid dan y Tywysog Edward gan Roger Mortimer, "
   "liw nos yn 1260 gan Lywelyn ap Gruffudd tra oedd Mortimer i ffwrdd yn y Senedd, a chafwyd Mortimer yn ddieuog gan y cyngor wedyn; yn "
   "1282 daeth Llywelyn i Aberedw, tua phedair milltir islaw’r dref; John Giffard oedd llywodraethwr y castell dros y Goron wedyn; ar 20 "
   "Rhagfyr 1691 bu tân am bum awr a ddinistriodd gartrefi un teulu a deugain; codwyd pont gerrig chwe bwa dros Wy yn 1770.",
   _BHO + "pp134-139")
_s("cb12-clark-builth", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 304–309: The Castle of Builth", *_CLARK,
   "In 1219 the sheriff of Gloucestershire was told to help Reginald de Braose fortify his castle of Builth and dig its ditches; on 12 "
   "September 1223 the king called out the sheriffs because Reginald was besieged in Builth by Llywelyn ‘and a multitude of armed men’; "
   "in July 1260 Llywelyn besieged and took the castle while Roger Mortimer was in London, and in August still held it; after William de "
   "Braose died leaving only daughters, the Crown took the castles and granted them to Prince Edward, who held them in 1254; a castle ‘which could hold Llewelyn and his armed Welshmen in check, probably for several weeks’; the community of the country paid every second year 10 cows or 20 marks, each cow at 6s. 8d.; pleas of the court merchant in Llanfair 57s.; in 1285 a "
   "chantry in ‘the King’s Castle’ is named; in 1297 John Giffard was keeper; a survey of 1324 lists the castle yard, 40 acres of arable, "
   "four mills and the rents of Llanfair; the Mortimers, earls of March, held it in the 14th century, and on their fall it went to the "
   "Crown until Charles II; scarcely a trace of masonry remains; the site is nearly circular, about 180 by 190 yards, with a conical "
   "table-topped mound 60 feet high and 60 feet across the top, a ditch 100 to 120 feet broad, two curved platforms to the south, an "
   "outer ditch and bank; there was a central keep on the mound, and a curtain wall with two small mounds flanking the entrance.",
   "Yn 1219 gorchmynnwyd i siryf Swydd Gaerloyw helpu Reginald de Braose i gryfhau ei gastell ym Muallt a chloddio ei ffosydd; ar 12 Medi "
   "1223 galwodd y brenin y siryfion allan am fod Reginald dan warchae ym Muallt gan Lywelyn ‘a lliaws o wŷr arfog’; yng Ngorffennaf 1260 "
   "gwarchaeodd Llywelyn ar y castell a’i gipio tra oedd Roger Mortimer yn Llundain, ac ym mis Awst roedd yn dal ganddo; wedi i William de "
   "Braose farw a gadael merched yn unig, cymerodd y Goron y cestyll a’u rhoi i’r Tywysog Edward, a’u daliai yn 1254; castell ‘a allai ddal Llywelyn a’i Gymry arfog yn ôl, am rai wythnosau mae’n debyg’; talai cymuned y wlad bob yn ail flwyddyn 10 buwch neu 20 marc, pob buwch yn 6s. 8c.; dadleuon llys marchnad Llanfair 57s.; enwir siantri yn "
   "‘Castell y Brenin’ yn 1285; yn 1297 John Giffard oedd y ceidwad; mae arolwg 1324 yn rhestru beili’r castell, 40 erw o dir âr, pedair "
   "melin a rhenti Llanfair; daliodd teulu Mortimer, ieirll y Mers, ef yn y 14eg ganrif, ac wedi eu cwymp aeth i’r Goron hyd Siarl II; "
   "prin fod ôl o’r gwaith maen yn aros; mae’r safle bron yn grwn, tua 180 wrth 190 llath, gyda thwmpath crwn â phen gwastad 60 troedfedd "
   "o uchder a 60 troedfedd ar draws ei ben, ffos 100 i 120 troedfedd o led, dau lwyfan crwm i’r de, ffos a chlawdd allanol; roedd gorthwr "
   "canolog ar y mwnt, a llenfur gyda dau dwmpath bach bob ochr i’r fynedfa.",
   _AO + "medivalmilitarya01clar")
_s("cb12-morris-builth", "Morris, Welsh Wars of Edward I", "Morris, Welsh Wars of Edward I",
   "The Welsh Wars of Edward I, pp. 122, 147–148", *_MORRIS,
   "In 1277 the king’s forces struck into the upper Wye and reoccupied Builth and its ruined castle; as Llywelyn had destroyed the old "
   "castle, an entirely new one had to be built from the foundations; the work began in 1277 under Howel ap Meyrick, constable, "
   "answerable directly to the Crown; his garrison in 1277 was nine troopers and forty foot, falling next year to four troopers and ten foot; about £1,600 was spent in four years, part of it £200 taken from the men of Builth, apparently as a fine for having helped Llywelyn; 120 axemen cut four ‘trenches’ (roads through the forest) "
   "towards Cefnllys; the accounts of John of Radnor, apparently the architect at 1s. a day, describe a great central tower with six "
   "smaller towers in the curtain, two more big towers guarding the drawbridge, a hall, a chapel, kitchens, a smithy and stables; the "
   "freestone came from the Black Mountains and the lime-kilns were at Talgarth; the works were surveyed by the Earl of Lincoln, Roger "
   "Mortimer, Otto de Grandson and John de Vescy; Howel ap Meyrick died in 1281 and on 28 November the castle went to Roger Lestrange.",
   "Yn 1277 trawodd lluoedd y brenin i flaenau Gwy ac ailfeddiannu Buellt a’i gastell adfeiliedig; gan fod Llywelyn wedi dinistrio’r hen "
   "gastell, rhaid oedd codi un cwbl newydd o’i sylfeini; dechreuodd y gwaith yn 1277 dan Hywel ap Meurig, cwnstabl, a atebai’n syth i’r "
   "Goron; naw marchog a deugain o wŷr traed oedd ei garsiwn yn 1277, a phedwar marchog a deg o wŷr traed y flwyddyn wedyn; gwariwyd tua £1,600 mewn pedair blynedd, £200 ohono gan wŷr Buellt, yn ddirwy am helpu Llywelyn mae’n debyg; torrodd 120 o fwyellwyr bedair ‘ffos’ (ffyrdd drwy’r goedwig) tua Chefnllys; mae "
   "cyfrifon John o Faesyfed, y pensaer mae’n debyg, ar swllt y dydd, yn disgrifio tŵr canolog mawr gyda chwe thŵr llai yn y llenfur, dau "
   "dŵr mawr arall yn gwarchod y bont godi, neuadd, capel, ceginau, gefail a stablau; daeth y garreg nadd o’r Mynydd Du ac roedd yr "
   "odynau calch yn Nhalgarth; arolygwyd y gwaith gan Iarll Lincoln, Roger Mortimer, Otto de Grandson a John de Vescy; bu farw Hywel ap "
   "Meurig yn 1281 ac ar 28 Tachwedd aeth y castell i Roger Lestrange.",
   _AO + "welshwarsofedwar00morr")
_s("cb12-morris-1282", "Morris, Welsh Wars of Edward I", "Morris, Welsh Wars of Edward I",
   "The Welsh Wars of Edward I, pp. 171, 182–183, 242", *_MORRIS,
   "In 1282 Roger Lestrange held Builth; the castle was new and strong and was never captured; Llywelyn held the hills above the Irfon "
   "and a bridge over the river; he had expected the local Welsh to deliver Builth to him, ‘not that they were unsympathetic, but the "
   "English held that castle very strongly’; Edward later granted Builth and Isgennen to John Giffard; in 1294 John Giffard had weakened "
   "Builth by sending away some of his men, and in the rising Builth, like Cardigan and Bere, was blockaded in the absence of its constable.",
   "Yn 1282 daliai Roger Lestrange Fuellt; roedd y castell yn newydd a chryf ac ni chipiwyd ef erioed; daliai Llywelyn y bryniau uwchben "
   "Irfon a phont dros yr afon; disgwyliasai i Gymry’r ardal roi Buellt yn ei ddwylo, ‘nid am nad oeddent yn cydymdeimlo, ond am fod y "
   "Saeson yn dal y castell hwnnw’n gryf iawn’; rhoddodd Edward Fuellt ac Is Cennen i John Giffard wedyn; yn 1294 roedd John Giffard wedi "
   "gwanhau Buellt drwy anfon rhai o’i wŷr i ffwrdd, ac yn y gwrthryfel rhoddwyd gwarchae ar Fuellt, fel Aberteifi a’r Bere, tra oedd ei "
   "gwnstabl i ffwrdd.",
   "https://archive.org/stream/welshwarsofedwar00morr/welshwarsofedwar00morr_djvu.txt")
_s("cb12-leland-builth", "Leland, Itinerary in Wales", "Leland, Itinerary in Wales",
   "The Itinerary in Wales of John Leland, Part VI (Brecknockshire), pp. 109–110", *_LELAND,
   "‘Buelth apon Wy is a good market toun, and ther is a fair castel of the Kinges. This lordeship hath good plenti of woode.’",
   "‘Mae Buellt ar Wy yn dref farchnad dda, ac mae yno gastell teg y Brenin. Mae digon o goed yn yr arglwyddiaeth hon.’",
   _AO + "itineraryinwales00lelauoft")

_BRUT_BY = ("Brut y Tywysogion, ed. John Williams ab Ithel (Rolls Series, 1860); Internet Archive",
            "Brut y Tywysogion, gol. John Williams ab Ithel (Rolls Series, 1860); Internet Archive")
_s("cbb-brut-buellt", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, s.a. 1209, 1215, 1217, 1228 and 1260 (pp. 267, 283, 299, 317, 347): Buellt", *_BRUT_BY,
   "1209: Gelart, seneschal of Gloucester, fortified the castle of Buellt, ‘after the Welsh had previously killed many of his men’; "
   "that year Matilda de Braose, the mother of the sons of Gruffudd son of Rhys, died at Llanbadarn. 1215: Giles de Braose, bishop of "
   "Hereford, sent his brother to Brycheiniog, and ‘the good men of Brecheiniog received him honourably’; Giles then took Aberhonddu "
   "(Brecon), Maes Hyfaidd (Radnor), the Hay, Blaenllyfni and the castle of Buellt ‘without any opposition’. 1217: when young Rhys "
   "and Owain, sons of Gruffudd son of Rhys, saw that their uncle Reginald de Braose was going against the pact he had made with the "
   "good men of England and Wales, ‘they rose up against him, and wrested the whole of Buellt from him, except the castles’, and "
   "Llywelyn son of Iorwerth, angry with Reginald, turned his army against him. 1228: King Henry came with the strength of England to "
   "Ceri; the Welsh ‘fought with them furiously’; young William de Braose was taken wounded, ‘and for his liberation the castle of "
   "Buellt, with the district, and a vast sum of money, was given to Llywelyn’, and the king returned to England ‘with shame’. 1260: "
   "Llywelyn son of Gruffudd ‘entered Buellt, and took the whole of it from Roger Mortimer, except the castle’; then ‘the men of "
   "Llywelyn, by a night onset, without a single stroke of fighting, got the castle of Buellt’, took the garrison prisoners, secured "
   "the horses, the arms, the furniture and all the spoil, and destroyed the castle.",
   "1209: cadarnhaodd Gelart, distain Caerloyw, gastell Buellt, ‘wedi lladd o’r Cymry lawer o’i wŷr cyn hynny’; y flwyddyn honno bu "
   "farw Mahallt de Breos, mam meibion Gruffudd ap Rhys, yn Llanbadarn. 1215: anfonodd Giles de Breos, esgob Henffordd, ei frawd i "
   "Frycheiniog, a derbyniodd gwyrda Brycheiniog ef yn anrhydeddus; yna cafodd Giles Aberhonddu, Maesyfed, y Gelli, Blaenllyfni a "
   "chastell Buellt ‘heb un gwrthwynebiad’. 1217: pan welodd Rhys Ieuanc ac Owain, meibion Gruffudd ap Rhys, fod eu hewythr Reinallt "
   "de Breos yn mynd yn erbyn yr amod a wnaethai â gwyrda Lloegr a Chymru, codasant yn ei erbyn a goresgyn Buellt oll arno ‘eithr y "
   "cestyll’, a throes Llywelyn ab Iorwerth, yn ddig wrth Reinallt, ei fyddin yn ei erbyn. 1228: daeth y Brenin Harri gyda nerth "
   "Lloegr i Geri; ymladdodd y Cymry â hwy’n ffyrnig; daliwyd Gwilym de Breos ieuanc yn glwyfedig, a rhoddwyd castell Buellt a’r wlad, "
   "a swm dirfawr o arian, i Lywelyn yn bridwerth amdano, a dychwelodd y brenin i Loegr gyda chywilydd. 1260: aeth Llywelyn ap Gruffudd "
   "i Fuellt a dwyn Buellt oll gan Roger Mortimer ‘eithr y castell’; yna cafodd gwŷr Llywelyn, o gyrch nos, heb un ergyd ymladd, "
   "gastell Buellt, dal y castellwyr, cymryd y meirch, yr arfau, y dodrefn a’r holl ysbail, a distrywio’r castell.",
   _AO + "brutytywysogiono00cara")
_s("cbb-tjones-builth", "Jones, History of Brecknock", "Jones, History of Brecknock",
   "A History of the County of Brecknock, vol. I, pp. 85–88: Llewelyn seeks assistance at Aberedwy; his betrayal and escape; the "
   "burial place of the Welsh prince",
   "Theophilus Jones (1805), enlarged by Sir Joseph Russell Bailey, first Baron Glanusk (Brecknock: Blissett, Davies and Co., 1909); Internet Archive",
   "Theophilus Jones (1805), helaethwyd gan Syr Joseph Russell Bailey, Barwn Glanusk cyntaf (Aberhonddu: Blissett, Davies and Co., 1909); Internet Archive",
   "In Radnorshire and Brecknockshire Llywelyn ‘had a considerable number of friends, for he was the idol of his countrymen, or as an "
   "old chronicle describes him, “he was the captayne, the prayse, the law and the light of nations”’; his correspondence there became "
   "known to the English court, Humphrey de Bohun was sent down, and ‘Llewelyn’s friends were either intimidated or persuaded to desert "
   "him’; ‘led by the promises and flattered with the hopes of assistance held out to him by some men of power in the hundred of Builth "
   "and the neighbourhood’ he marched to Aberedwy, three miles below Builth, expecting a conference with friends, but a force from "
   "Herefordshire under Edmund Mortimer and John Giffard, told of his route by some of the inhabitants, almost surrounded him; he fled "
   "to Builth, reached the bridge over the Wye in time to pass and break it down, and there was no other bridge over the Wye nearer than "
   "Bredwardine, thirty miles below; some hours may have been spent ‘with the garrison of the castle of Builth, who awed by the approach "
   "of Mortimer, refused to treat with or support him’; it is ‘by no means improbable’ that he accused the garrison of Builth and the "
   "inhabitants of that country of perfidy, and gave the men of Aberedwy and Builth the epithet that ‘has stuck by them ever since’ "
   "(Bradwyr Aberedwy, Bradwyr Buallt); ‘repulsed by those from whom he expected support’, he went west up the vale of Irfon on the "
   "southern side about three miles, crossed a little above Llanynys church by Pont y Coed, the bridge of the wood, and stationed his "
   "few troops on the northern side, where the ground was higher, steep and wooded, so that a handful could hold the bridge; on his body "
   "were found a letter in cypher and his privy seal; his body was buried where the two roads from Builth divide to Llanafan and "
   "Llangammarch, ever since called Cefn y Bedd or Cefn Bedd Llewelyn; Edmund Mortimer reported that before his death he called for a "
   "priest and a white monk sang mass to him; Maud Longspee, Countess of Salisbury, daughter of Walter de Clifford and Margaret daughter "
   "of Llywelyn ap Iorwerth, aunt to the prince, who lived at times at Clifford and at Bronllys and married secondly Sir John Giffard, "
   "pleaded that he be absolved and buried in consecrated ground, and Mortimer, his kinsman, seconded her.",
   "Yn Sir Faesyfed a Sir Frycheiniog roedd gan Lywelyn nifer sylweddol o gyfeillion, ‘oherwydd ef oedd eilun ei gydwladwyr’, neu yng "
   "ngeiriau hen gronicl, ‘y capten, y clod, y gyfraith a goleuni’r cenhedloedd’; daeth ei ohebiaeth yno’n hysbys i lys Lloegr, anfonwyd "
   "Humphrey de Bohun i lawr, a chafodd cyfeillion Llywelyn naill ai eu dychryn neu eu perswadio i gefnu arno; wedi ei arwain gan "
   "addewidion a gobeithion o gymorth gan rai o wŷr grymus cantref Buallt a’r cyffiniau, aeth i Aberedw, dair milltir islaw Buallt, gan "
   "ddisgwyl cynhadledd â chyfeillion, ond bu bron i lu o Swydd Henffordd dan Edmund Mortimer a John Giffard, a gafodd wybod am ei ffordd "
   "gan rai o’r trigolion, ei amgylchynu; ffodd i Fuallt, cyrraedd y bont dros Wy mewn pryd i’w chroesi a’i thorri, ac nid oedd pont "
   "arall dros Wy yn nes na Bredwardine, ddeng milltir ar hugain islaw; efallai i rai oriau gael eu treulio gyda garsiwn castell "
   "Buallt, a wrthododd, wedi eu dychryn gan ddynesiad Mortimer, drafod ag ef na’i gefnogi; nid yw’n annhebygol iddo gyhuddo garsiwn "
   "Buallt a thrigolion y wlad o frad, a rhoi i wŷr Aberedw a Buallt yr enw sydd wedi glynu wrthynt byth er hynny (Bradwyr Aberedw, "
   "Bradwyr Buallt); wedi ei wrthod gan y rhai y disgwyliai gymorth ganddynt, aeth tua’r gorllewin i fyny dyffryn Irfon ar yr ochr "
   "ddeheuol tua thair milltir, croesi ychydig uwchben eglwys Llanynys dros Bont y Coed, a gosod ei ychydig filwyr ar yr ochr ogleddol, "
   "lle roedd y tir yn uwch, yn serth ac yn goediog, fel y gallai dyrnaid ddal y bont; cafwyd ar ei gorff lythyr mewn cod a’i sêl gyfrin; "
   "claddwyd ei gorff lle mae’r ddwy ffordd o Fuallt yn ymwahanu i Lanafan a Llangamarch, a elwir byth er hynny yn Gefn y Bedd neu Gefn "
   "Bedd Llywelyn; dywedodd Edmund Mortimer iddo alw am offeiriad cyn marw ac i fynach gwyn ganu offeren iddo; erfyniodd Maud Longspee, "
   "Iarlles Salisbury, merch Walter de Clifford a Marged ferch Llywelyn ab Iorwerth, modryb y tywysog, a fyddai’n byw weithiau yng "
   "Nghlifford ac ym Mronllys ac a briododd yn ail â Syr John Giffard, am iddo gael gollyngdod a’i gladdu mewn tir cysegredig, a "
   "chefnogodd Mortimer, ei berthynas, hi.",
   _AO + "historyofcountyo01jone")

# ---------- Benton ----------
_s("cb12-rcahm-benton", "RCAHM, Inventory of Pembroke", "RCAHM, Inventory of Pembroke",
   "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII: County of Pembroke, Introduction p. xlviii; Nos. 84 and 86, "
   "Burton parish", *_RCAHM,
   "Benton Castle is a small castle built to guard the pills and reaches of the upper waters of Milford Haven, on the edge of a steep "
   "cliff with a fine view both down the haven and up the narrowing channel; quoting G. T. Clark (Archaeologia Cambrensis, 1865): a very "
   "small court of irregular shape, at its south-west corner a small round tower of three floors with an octagonal battlement, probably "
   "later, each face with one embrasure; floors of timber, no fireplaces and no stairs, so each floor was probably reached by ladders and "
   "trap doors; a square projection on the west with garderobes for the two upper floors; a short low curtain 9 feet thick, pierced by "
   "the narrow pointed main gateway; a second, smaller ruined tower at its east end; drawings of the 18th century show a building on the "
   "north side; below, a small paddock defended by an earthwork for cattle in times of danger; in front of the entrance an outcrop of trap "
   "rock forms a natural barbican, and from it Sir Roderick Murchison named the ‘Benton’ rock of the district; the walls have been stripped "
   "of ivy and carefully restored (visited 20 July 1920). Pembroke was the first stone castle; Carew, Haverfordwest, Manorbier and Cilgerran "
   "soon followed, as did the smaller castles of Narberth, Picton, Upton, Benton and Llawhaden. No. 84: the ‘Benton Avenue’ of stones, "
   "described by Sir Gardner Wilkinson in 1870, is almost certainly modern.",
   "Castell bach yw Castell Benton a godwyd i warchod cilfachau a darnau uchaf Aberdaugleddau, ar ymyl clogwyn serth gyda golygfa dda i "
   "lawr yr aber ac i fyny’r sianel gul; gan ddyfynnu G. T. Clark (Archaeologia Cambrensis, 1865): cwrt bach iawn o siâp afreolaidd, ac yn "
   "ei gornel de-orllewinol dŵr crwn bach o dri llawr gyda murfylchau wythochrog, diweddarach mae’n debyg, ac un agen ym mhob wyneb; lloriau "
   "pren, dim lle tân a dim grisiau, felly ceid mynd i bob llawr mae’n debyg ar ysgolion a thrwy ddrysau trap; tafluniad sgwâr ar y gorllewin "
   "gyda thai bach i’r ddau lawr uchaf; llenfur byr isel 9 troedfedd o drwch, a’r prif borth cul bwaog trwyddo; ail dŵr llai, adfeiliedig, "
   "yn ei ben dwyreiniol; mae lluniau o’r 18fed ganrif yn dangos adeilad ar yr ochr ogleddol; islaw, padog bach wedi’i amddiffyn gan "
   "wrthglawdd i wartheg ar adegau o berygl; o flaen y fynedfa mae brigiad o graig trap yn farbican naturiol, ac ohono yr enwodd Syr "
   "Roderick Murchison graig ‘Benton’ yr ardal; tynnwyd yr iorwg oddi ar y muriau a’u hadfer yn ofalus (ymweliad 20 Gorffennaf 1920). "
   "Penfro oedd y castell carreg cyntaf; dilynodd Caeriw, Hwlffordd, Maenorbŷr a Chilgerran yn fuan, a’r cestyll llai yn Arberth, Picton, "
   "Upton, Benton a Llawhaden. Rhif 84: mae ‘Rhodfa Benton’ o feini, a ddisgrifiwyd gan Syr Gardner Wilkinson yn 1870, bron yn sicr yn fodern.",
   _AO + "bwb_KV-186-425")
_s("cb12-fenton-benton", "Fenton, Historical Tour", "Fenton, Historical Tour",
   "A Historical Tour through Pembrokeshire, pp. 240–246", *_FENTON,
   "The de la Roche family were men of the first distinction and great power, as the charter of Pill Priory shows, founded by the first "
   "of the name, Adam de Rupe; Fenton thought the care of the province of Rhos was given to one of the family, with Benton and Roch Castles "
   "the limits of his charge, living in each by turns; an inquisition of Edward IV’s reign shows their property ran nearly from one castle "
   "to the other; Thomas de la Roche died a minor in the ninth year of Richard II, leaving two daughters, Elen, who married Edmund de "
   "Ferrers, Lord Ferrers of Chartley, and Elizabeth, who married Sir George Longueville, who soon sold the property, and it was dispersed; "
   "an old house by Llangwm churchyard was called the Castle-house; up the river from Llangwm, at a sudden bend, ‘you are instantly "
   "enchanted by the view of Benton Castle’ on a small point of land stretching into the channel; Fenton thought it another barrier or "
   "look-out castle for the harbour and the province of Rhos, as Roch was on the side of St Brides Bay; built nearly on the same model as "
   "Roch; the main tower almost circular, its upper part a highly finished octagon, with much building once on its north-east side; ‘Nothing can exceed the beauty of this object looked at from either side’; the de la Roche chapel in Llangwm church belonged to the house at Nash.",
   "Roedd teulu de la Roche yn wŷr o’r bri uchaf a grym mawr, fel y dengys siarter Priordy Pill, a sefydlwyd gan y cyntaf o’r enw, Adam "
   "de Rupe; credai Fenton i ofal talaith Rhos gael ei roi i un o’r teulu, gyda chestyll Benton a’r Garn yn ffiniau ei ofal, gan fyw ym "
   "mhob un yn ei dro; dengys ymchwiliad o deyrnasiad Edward IV fod eu heiddo’n ymestyn bron o’r naill gastell i’r llall; bu farw Thomas de "
   "la Roche dan oed yn nawfed flwyddyn Rhisiart II, gan adael dwy ferch, Elen, a briododd Edmund de Ferrers, Arglwydd Ferrers o Chartley, "
   "ac Elizabeth, a briododd Syr George Longueville, a werthodd yr eiddo’n fuan, a chwalwyd ef; gelwid hen dŷ wrth fynwent Llangwm yn "
   "Dŷ’r Castell; i fyny’r afon o Langwm, wrth dro sydyn, ‘fe’ch swynir ar unwaith gan olwg Castell Benton’ ar bwynt bach o dir yn ymestyn "
   "i’r sianel; credai Fenton ei fod yn gastell gwylio arall dros yr harbwr a thalaith Rhos, fel roedd y Garn ar ochr Bae Sain Ffraid; "
   "fe’i codwyd bron ar yr un patrwm â’r Garn; mae’r prif dŵr bron yn grwn, a’i ran uchaf yn wythochr gorffenedig iawn, gyda llawer o "
   "adeiladau gynt ar ei ochr ogledd-ddwyreiniol; ‘ni all dim ragori ar harddwch y gwrthrych hwn o’r naill ochr neu’r llall’; perthynai capel de la Roche yn eglwys Llangwm i’r tŷ yn Nash.",
   _AO + "b22013179")
_s("cb12-fenton-williamston", "Fenton, Historical Tour", "Fenton, Historical Tour",
   "A Historical Tour through Pembrokeshire, pp. 247, 331", *_FENTON,
   "Gliding up with the tide past Lawrenny, ‘again Benton Castle presents itself, an object pleasing and picturesque viewed from any "
   "point’; Fenton thought the house at Williamston had sprung up because Benton Castle was abandoned as a home, ‘from a thorough change "
   "in the state of the country and the modes of life’; the land behind it, towards the haven, was a deer park in Queen Elizabeth’s time.",
   "Wrth lithro i fyny gyda’r llanw heibio i Lawrenni, ‘eto mae Castell Benton yn ymddangos, yn hyfryd a darluniadwy o bob man’; credai "
   "Fenton i’r tŷ yn Williamston godi am fod Castell Benton wedi’i adael fel cartref, ‘oherwydd newid llwyr yng nghyflwr y wlad a’r ffordd "
   "o fyw’; roedd y tir y tu ôl iddo, tua’r aber, yn barc ceirw yn oes y Frenhines Elisabeth.",
   _AO + "b22013179")
_s("cb12-clark-pembs", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 113–117: castles at the latter part of the twelfth century", *_CLARK,
   "Roch Castle, a square keep on a rugged rock, was built by Adam de Rupe, founder of the de la Roche family; ‘mention is also made of "
   "Benton Castle’ among the lesser castles of Pembrokeshire, with Castle Coning, Castleton and Poyntz Castle; the nearest castles west of "
   "Cardiff were Sully and Barry.",
   "Codwyd Castell y Garn, gorthwr sgwâr ar graig arw, gan Adam de Rupe, sylfaenydd teulu de la Roche; ‘sonnir hefyd am Gastell Benton’ "
   "ymhlith mân gestyll Sir Benfro, gyda Castle Coning, Castleton a Chastell Poyntz; y cestyll agosaf i’r gorllewin o Gaerdydd oedd Sili a’r Barri.",
   _AO + "medivalmilitarya01clar")
_s("cb12-lloyd-rhos", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 423–424, 659–660", *_LLOYD,
   "Henry I settled Flemings in Rhos (the local chroniclers give 1108); southern Dyfed lost its Welsh speech and became ‘Little England "
   "beyond Wales’; the chief castle of Rhos was Haverford, at the head of the estuary of the Western Cleddau. In the last days of August "
   "1220 Llywelyn ab Iorwerth destroyed the castles of Narberth and Wiston, set fire to the town of Haverford and ravaged Rhos; from his "
   "quarters at the priory of Pill on Milford Haven he threatened Pembroke itself, and the men of Pembroke bought off the attack by "
   "promising £100 to ‘the redoubtable lord of Gwynedd’; Llywelyn then returned to the north, having inflicted enormous damage on the Earl Marshal.",
   "Gosododd Harri I Fflemiaid yn Rhos (1108 yn ôl y croniclwyr lleol); collodd de Dyfed ei Chymraeg a mynd yn ‘Lloegr fach y tu hwnt i "
   "Gymru’; prif gastell Rhos oedd Hwlffordd, ym mhen aber Cleddau Wen. Yn nyddiau olaf Awst 1220 dinistriodd Llywelyn ab Iorwerth "
   "gestyll Arberth a Chas-wis, rhoi tref Hwlffordd ar dân ac anrheithio Rhos; o’i wersyll ym mhriordy Pill ar Aberdaugleddau bygythiodd "
   "Benfro ei hun, a phrynodd gwŷr Penfro heddwch drwy addo £100 i ‘arglwydd arswydus Gwynedd’; yna dychwelodd Llywelyn i’r gogledd, wedi gwneud niwed enfawr i’r Iarll Marsial.",
   _AO + "historyofwalesfr02lloyuoft")


PLACES = [
    ("barry-castle", "Barry Castle", "Castell y Barri", "medieval", 51.39664, -3.29389, "1100s", "castle", "",
     "The small castle of the de Barri family above the Barry brook, whose name, taken from Barry Island and Saint Baruc, was carried by Gerallt Gymro across Wales and by his brothers to Ireland; a gateway of the 1200s still stands.",
     "Castell bach teulu de Barri uwchben nant y Barri, y cariwyd ei enw, o Ynys y Barri a Sant Baruc, gan Gerallt Gymro ar draws Cymru a chan ei frodyr i Iwerddon; mae porth o’r 1200au yn sefyll o hyd."),
    ("benton-castle", "Benton Castle", "Castell Benton", "medieval", 51.7251, -4.88941, "late 1100s", "castle", "",
     "A small round-towered castle of the de la Roche lords on a wooded cliff above the Daugleddau, upper Milford Haven, watching the reaches of the river; long a ruin, restored by 1920.",
     "Castell bach tŵr crwn arglwyddi de la Roche ar glogwyn coediog uwchben Daugleddau, rhan uchaf Aberdaugleddau, yn gwylio darnau’r afon; adfail am amser hir, a adferwyd erbyn 1920."),
    ("bronllys-castle", "Bronllys Castle", "Castell Bronllys", "medieval", 52.0036, -3.24056, "c. 1100", "castle", "",
     "A tall round tower of the 1200s on its motte above the Llynfi near Talgarth, in the old heart of Brycheiniog: the Cliffords’ castle, held by the king in 1223 and 1233, repaired against Owain Glyndŵr, and open to climb today.",
     "Tŵr crwn tal o’r 1200au ar ei fwnt uwchben Llynfi ger Talgarth, yn hen galon Brycheiniog: castell teulu Clifford, a ddaliwyd gan y brenin yn 1223 a 1233, a atgyweiriwyd yn erbyn Owain Glyndŵr, ac y gellir ei ddringo heddiw."),
    ("builth-castle", "Builth Castle", "Castell Llanfair-ym-Muallt", "medieval", 52.1492, -3.39855, "1090s", "castle", "",
     "The great earthworks of the castle of Buallt above the Wye: besieged by Llywelyn Fawr in 1223, taken and razed by Llywelyn ap Gruffudd in 1260, rebuilt by Edward I in 1277–82, and the castle Llywelyn came near in his last days in December 1282.",
     "Gwrthgloddiau mawr castell Buallt uwchben Gwy: dan warchae Llywelyn Fawr yn 1223, wedi’i gipio a’i chwalu gan Lywelyn ap Gruffudd yn 1260, wedi’i ailgodi gan Edward I yn 1277–82, a’r castell y daeth Llywelyn yn agos ato yn ei ddyddiau olaf yn Rhagfyr 1282."),
]

PHOTOS = {
    "barry-castle": ("Barry Castle Gatehouse - geograph.org.uk - 7327490.jpg", "The gatehouse of Barry Castle", "Porth Castell y Barri",
                     "Alan Hughes, CC BY-SA 2.0"),
    "benton-castle": ("Benton Castle (geograph 2558966).jpg", "Benton Castle above the Daugleddau", "Castell Benton uwchben Daugleddau",
                      "David Purchase, CC BY-SA 2.0"),
    "bronllys-castle": ("Bronllys Castle - geograph.org.uk - 1921221.jpg", "The round tower of Bronllys Castle on its motte",
                        "Tŵr crwn Castell Bronllys ar ei fwnt", "Keith Salvesen, CC BY-SA 2.0"),
    "builth-castle": ("Builth_Wells_Castle_-_geograph.org.uk_-_1566860.jpg", "The earthworks of Builth Castle above the Wye",
                      "Gwrthgloddiau Castell Llanfair-ym-Muallt uwchben Gwy", "Wikimedia Commons"),
}


# =====================================================================================================================
LONG["builth-castle"] = dict(
    en=[
        "On the eastern edge of Builth Wells, a hundred yards above the river Wye, rise some of the grandest castle earthworks in Wales. A great round mound sixty feet high stands inside a ditch a hundred feet broad, with curved platforms and an outer bank around it.[[cite:cb12-clark-builth]] Almost no stone is left, yet this was the castle of Buallt, fought over by the princes of Wales for two hundred years, besieged by Llywelyn Fawr, taken by Llywelyn ap Gruffudd, rebuilt by Edward I, and standing within sight of the hills where Llywelyn, the last prince of Wales of the old line, was betrayed and killed in December 1282.[[cite:g02-gatehouse-builth,g02-bbc-builthmural]]",
        "|| Stands | On the east side of Builth Wells, above the Wye[[cite:cb12-clark-builth]]",
        "|| First raised | In the 1090s, a timber motte and bailey[[cite:g02-gatehouse-builth]]",
        "|| Taken by the Cymry | 1260, by Llywelyn ap Gruffudd[[cite:b3g-lloyd-1260]]",
        "|| Rebuilt | 1277–1282, by Edward I[[cite:cb12-morris-builth]]",
        "|| What is left | The great earthworks, about 180 by 190 yards[[cite:cb12-clark-builth,g05-coflein-builth]]",
        "## Buallt, the Land of the Wild Ox",
        "The town’s own name, in Cymraeg (Welsh) and in old legal papers alike, is Llanfair-ym-Muallt, ‘St Mary’s in Buallt’. Buallt was the name of the whole country round about, and Samuel Lewis read it as bu, an ox, and allt, a wooded height: a land of wooded hills for grazing cattle.[[cite:cb12-lewis-builth]] Thomas Morgan added that historians believed the wild ox once roamed freely in the forests here.[[cite:t3b-morgan-builth]]",
        "Buallt was an old cantref, a hundred of the kingdom, lying between the Wye and the Irfon north of Mynydd Epynt. In the sixteenth century it still held fifteen parishes, and its saint was Afan Buellt, grandson of Ceredig and great-grandson of Cunedda Wledig, who lived early in the sixth century and gave his name to Llanafan Fawr.[[cite:sp-afan-buellt-lbs]] When the castle came, it was set down in a land with a long history of its own.",
        "-> town-builth-wells.html | The town of Builth Wells",
        "## The Norman Motte",
        "The first castle was raised in the 1090s by the de Braose family, as a motte and bailey of earth and timber.[[cite:g02-gatehouse-builth]] Lewis wrote that the town grew up after the castle, and that Philip de Braose, one of the followers of Bernard de Neufmarché, took lands on the Wye that had belonged to the line of Elystan Glodrydd and made them into the lordship of Builth.[[cite:cb12-lewis-builth]]",
        "G. T. Clark, who measured the site in the nineteenth century, thought the great mound was very like those at Wigmore, Kilpeck and Richard’s Castle on the English border. The Normans, he said, usually built first in timber, for a castle of stone needed time and peace.[[cite:cb12-clark-builth]] The old records name the place Buellt, castrum de Beohelt and Buhelt.[[cite:g02-gatehouse-builth]]",
        "## The Princes of Deheubarth and Buallt",
        "The princes of Wales never let Buallt rest easy under its Norman lords, and the chronicle of the princes, Brut y Tywysogion, keeps the record. Under the year 1209 it tells how Gelart, the seneschal of Gloucester, had to fortify the castle of Buellt anew, ‘after the Welsh had previously killed many of his men’.[[cite:cbb-brut-buellt]] In the same year, it adds, Matilda de Braose died at Llanbadarn. She was the mother of the sons of Gruffudd ap Rhys, so that the grandsons of the Lord Rhys of Deheubarth were, through her, close kin to the lords of Builth.[[cite:cbb-brut-buellt]]",
        "When the barons rose against King John, the house of de Braose took back its own, with the good will of the men of Brycheiniog. Under 1215 the Brut tells how Giles de Braose, Bishop of Hereford, sent his brother into Brycheiniog, where ‘the good men of Brecheiniog received him honourably’, and then came himself and took Brecon, Radnor, Hay, Blaenllyfni and the castle of Buellt ‘without any opposition’.[[cite:cbb-brut-buellt]]",
        "Two years later Giles’s brother Reginald de Braose made his own peace with the king, against the pact he had made with the good men of England and Wales. His nephews would not stand for it. Young Rhys and Owain, the sons of Gruffudd ap Rhys and grandsons of the Lord Rhys, ‘rose up against him, and wrested the whole of Buellt from him, except the castles’.[[cite:cbb-brut-buellt]] Llywelyn ab Iorwerth, prince of Gwynedd, was angry with Reginald too, and turned his army against him.[[cite:cbb-brut-buellt]] From then on the castle of Builth stood at the heart of the long struggle between the house of de Braose and the princes of Wales.",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, prince of Deheubarth",
        "## Llywelyn Fawr at Builth",
        "In 1219 the king ordered the sheriff of Gloucestershire to help Reginald de Braose strengthen his castle of Builth and dig its ditches. The work was soon tested. On 12 September 1223 the king called out the sheriffs of England, because Reginald was besieged in Builth by Llywelyn ab Iorwerth ‘and a multitude of armed men’.[[cite:cb12-clark-builth]] Henry III himself came west; he was at Hereford on 19 September and at Bronllys, a few miles from Builth, on the 20th, and Llywelyn drew off.[[cite:cb12-lloyd-bronllys,cb12-lewis-builth]] Clark judged that the castle had held the prince and his armed men in check for several weeks.[[cite:cb12-clark-builth]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, Prince of Gwynedd",
        "-> place-bronllys-castle.html | Bronllys Castle, where the king came in 1223",
        "The prince of Gwynedd did not need to take Builth by storm in the end. In 1228 King Henry came into Wales with the strength of England, meaning to bring Llywelyn and all the Welsh princes under him, and camped at Ceri. On the other side of the wood the Cymry gathered with their prince, attacked, ‘and fought with them furiously’. Young William de Braose, Reginald’s son, was taken wounded, ‘and for his liberation the castle of Buellt, with the district, and a vast sum of money, was given to Llywelyn’. The king, says the Brut, went home to England ‘with shame’.[[cite:cbb-brut-buellt,cb12-lewis-builth]] In 1230 Llywelyn’s son and heir, Dafydd, married Isabella, the eldest daughter of William de Breos, and Builth came to Llywelyn.[[cite:g05-dwb-dafydd1]] For a time the castle of Buallt was in the hands of the prince of Wales.",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn",
        "William de Braose left only daughters, and in time the Crown took the castle. It was given with other lands to the king’s son Edward, born in 1239, and in 1254 Henry III gave Edward Builth along with Cardigan, Carmarthen, Montgomery and the Middle Country.[[cite:cb12-clark-builth,cb03-lloyd-1254]] Some time in the 1240s the castle had been rebuilt in stone.[[cite:g02-gatehouse-builth]]",
        "## Llywelyn ap Gruffudd Takes Builth, 1260",
        "By 1260 Builth was held for the Lord Edward by Roger Mortimer, who had driven out the Welsh tenants of Maredudd ab Owain. On 10 January Llywelyn ap Gruffudd came into the district with an army, took the lordship into his own hands and left men to besiege the castle, while he rode on to Dyfed and burned Tenby.[[cite:b3g-lloyd-1260]] The siege lasted through the spring and into the summer. On 17 July three of the men who kept the walls let the besiegers in by night, and Rhys Fychan razed the castle to its foundations.[[cite:b3g-lloyd-1260]]",
        "The Brut tells the fall of the castle in a few proud lines. Llywelyn ‘entered Buellt, and took the whole of it from Roger Mortimer, except the castle’. Then ‘the men of Llywelyn, by a night onset, without a single stroke of fighting, got the castle of Buellt’. They took the garrison prisoner, carried off the horses, the arms, the furniture and all the spoil, and destroyed the castle.[[cite:cbb-brut-buellt]]",
        "The fall of Builth was part of a wider rising. In April Llywelyn’s allies from Kerry and Cydewain burned Knighton, and Owain ap Maredudd of Elfael came to do homage to the prince.[[cite:b3g-lloyd-1260]] On 22 August a truce for two years was agreed at the ford of Montgomery, and J. E. Lloyd called the two years that followed ‘among the quietest in Welsh history’.[[cite:b3g-lloyd-1260]]",
        "Mortimer had been away in London. A pardon was drawn up stating that he had gone to Parliament by special order, and in August Llywelyn was still holding Builth.[[cite:cb12-clark-builth]] Lewis wrote that the council cleared Mortimer of any fault in the loss of the castle, though the Lord Edward entered a protest.[[cite:cb12-lewis-builth]] For seventeen years after that there was no castle at Builth at all, and the land of Buallt was ruled by the prince of Wales.[[cite:cb12-morris-builth]]",
        "-> battle-builth-taken.html | Builth taken, 1260",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## Edward I’s New Castle",
        "When war came again in 1277, the king’s army struck into the upper Wye and took back the lands of Builth and its ruined castle. Because Llywelyn had destroyed the old castle, an entirely new one had to be built from the foundations.[[cite:cb12-morris-builth]] The work began in 1277 under Howel ap Meyrick, a man of the March who now became the king’s own constable, answerable to no one but the Crown. In four years about £1,600 was spent on it.[[cite:cb12-morris-builth]] In the first year Howel’s garrison was nine troopers and forty foot soldiers, and the next year only four troopers and ten foot. Part of the money came from the men of Builth themselves, who paid £200, it seems as a fine for having stood by Llywelyn.[[cite:cb12-morris-builth]]",
        "The building accounts survive. They name John of Radnor, who seems to have been the master of the works at a shilling a day. His castle had a great central tower, with six smaller towers in the curtain wall and two more large towers guarding the drawbridge, and inside there were a hall, a chapel, kitchens, a smithy and stables.[[cite:cb12-morris-builth]] Freestone was quarried in the Black Mountains, and the lime-burners had their kilns at Talgarth. Quarrymen, carters, charcoal-burners, masons, carpenters, smiths and hodmen were all paid.[[cite:cb12-morris-builth]]",
        "Builth was the king’s most advanced post in a wild and hilly land. So a hundred and twenty axemen were set to cut four broad roads through the forest towards Mortimer’s castle of Cefnllys, for the safety of travellers.[[cite:cb12-morris-builth]] The great lords of the king’s court, the Earl of Lincoln, Roger Mortimer, Otto de Grandson and John de Vescy, came to inspect the work. Howel ap Meyrick lived just long enough to see it finished. He died in 1281, and on 28 November the castle was handed to Roger Lestrange.[[cite:cb12-morris-builth]]",
        "Clark found the foundations of a round or many-sided keep on the top of the mound, and a curtain wall running down from it across the ditch and along the platform, with two small mounds that once were towers on either side of the gate.[[cite:cb12-clark-builth]] In 1285 there was a chantry chapel within the walls, and the place was now called ‘the King’s Castle’.[[cite:cb12-clark-builth]]",
        "## Betrayed at Builth, December 1282",
        "In the autumn of 1282 the war went well for Wales. On 16 June a royal force was beaten near Llandeilo, and on 6 November the king’s men crossing the Menai Strait were overwhelmed. Llywelyn then went south, to draw the enemy away from Gwynedd.[[cite:bt-irfon-lloyd]] He came into the land of Buallt. The castle there had lately been rebuilt at great cost; it was new and strong, and it was held for the king by Roger Lestrange, with John Giffard and men of Shropshire.[[cite:bt-irfon-lloyd,cb12-morris-1282]]",
        "He did not come as a stranger. Theophilus Jones, the historian of Brecknock, wrote that in Radnorshire and Brecknockshire the prince ‘had a considerable number of friends, for he was the idol of his countrymen’, or, in the words of an old chronicle, ‘the captayne, the prayse, the law and the light of nations’.[[cite:cbb-tjones-builth]] But his letters to his friends in these parts had become known at the English court, and Humphrey de Bohun was sent down into Brycheiniog to undo his work. In Jones’s words, ‘Llewelyn’s friends were either intimidated or persuaded to desert him’.[[cite:cbb-tjones-builth]]",
        "Then came the trap, and it was laid first by the Marcher lords Roger and Edmund Mortimer, the prince’s own kin through Gwladus Ddu, daughter of Llywelyn the Great, who let him believe that they would come over to his side.[[cite:g05-stephenson]] Jones wrote that the prince was ‘led by the promises and flattered with the hopes of assistance held out to him by some men of power in the hundred of Builth and the neighbourhood’, and that he marched to Aberedw, on the Wye a few miles below Builth, where he expected to hold a meeting with his friends.[[cite:cbb-tjones-builth,bk-llywelyn-conquest-tjones]] An English chronicle kept at Hagnaby in Lincolnshire tells the same story from the other side: Roger Mortimer had asked Llywelyn to come and take the homage of himself and his men, and Mortimer and other English lords had arranged to take him and kill him by a trick.[[cite:g05-stephenson]] J. E. Morris, the historian of Edward’s Welsh wars, put it plainly: the Welsh account has the prince lured treacherously to a conference.[[cite:bt-morris-orewin]]",
        "At Aberedw he found not friends but enemies. A strong force from Herefordshire under Edmund Mortimer and John Giffard had been told of his road by some of the people of the country, and was closing round him.[[cite:cbb-tjones-builth,bk-llywelyn-conquest-tjones]] Among the rocks above the Edw, by Aberedw church, a small cave about six feet square is still called Llywelyn’s Cave, and there, it is said, the prince took shelter in those last days.[[cite:f21a-lewis-aberedw,cb12-lewis-builth]] There was snow on the ground. As Welsh tradition holds, he had the smith of Aberedw shoe his horse with the shoes turned backwards, so that its tracks would seem to lead the other way. But the smith, Madog Goch Min Mawr, red-haired, wide-mouthed Madog, gave the secret away.[[cite:bk-llywelyn-conquest-tjones]]",
        "The prince rode hard for Builth. He reached the bridge over the Wye in time to cross it and break it down behind him, and his pursuers were thrown off his track, for there was then no other bridge over the Wye nearer than Bredwardine, thirty miles downstream.[[cite:cbb-tjones-builth]]",
        "## The Gates of Buallt",
        "Now the castle of Buallt had its hour. Llywelyn had still not given up hope of help, and Jones believed that some hours were spent with the garrison of the castle of Builth. But the men who held it, ‘awed by the approach of Mortimer, refused to treat with or support him’.[[cite:cbb-tjones-builth]] The castle that Edward had raised on the ruins of the one Llywelyn’s own men had taken in 1260 kept its gates shut against the prince of Wales. It was new and strong, and the English held it very strongly for the king.[[cite:cb12-morris-1282]]",
        "Jones thought it likely that the prince reproached the garrison of Builth and the men of that country for their faithlessness, and that it was then that the name was given which, as Jones wrote, ‘has stuck by them ever since’: Bradwyr Aberedw, Bradwyr Buallt, the traitors of Aberedw, the traitors of Builth.[[cite:cbb-tjones-builth,bk-llywelyn-conquest-tjones]] The betrayal was the work of the lords who laid the trap and of the garrison who shut the castle against him; the prince of Wales was turned away from a castle in his own land.",
        "Turned away by those from whom he had looked for help, Llywelyn went west up the vale of the Irfon, on its southern side, for about three miles. A little above Llanynys church he crossed the river by a bridge called Pont y Coed, the bridge of the wood, and set his few men on the northern bank, where the ground was high, steep and wooded, and a handful could hold the bridge against many.[[cite:cbb-tjones-builth]] The Welsh chronicle in Peniarth MS 20 says that he had won the land as far as Llanganten, and had sent his men and his steward on to take the homage of the men of Brycheiniog, so that only a few men were left with him.[[cite:g05-coflein-irfon]]",
        "## Cilmeri, 11 December 1282",
        "Then, the same chronicle says, Roger Mortimer and Gruffudd ap Gwenwynwyn, with the king’s host, came upon them without warning, and Llywelyn and his foremost men were slain, on the feast of Pope Damasus, a fortnight to the day before Christmas.[[cite:g05-coflein-irfon]] The English crossed the Irfon by a ford, which their own chronicler says a Welshman showed them, and fell on the men at the bridge from behind. Taken by surprise, and without orders while their prince was away, the Welsh stood their ground manfully.[[cite:g05-coflein-irfon,bt-morris-orewin]] Llywelyn was struck down near the Irfon, almost alone, as he hastened to rejoin the men who held its northern bank.[[cite:b3g-lloyd-1283]] His poet speaks of the killing of the eighteen.[[cite:g05-stephenson]]",
        "Who struck the blow is not known. The chroniclers disagree, and the Royal Commission, which has weighed every account, says that they conflict and give no clear story.[[cite:g05-coflein-irfon,bk-llywelyn-conquest-tjones]] What is clear is that the prince of Wales was cut down far from the army that would have died for him, after he had been drawn there by false promises and turned away from the gates of Builth.[[cite:b3g-lloyd-1283,g05-stephenson,cbb-tjones-builth]]",
        "Two things were taken from his body by Edmund Mortimer: the prince’s privy seal, and a letter disguised under false names, a letter of treason; Jones calls it a letter in cipher.[[cite:g05-stephenson,cbb-tjones-builth]] When Archbishop Pecham heard of it, he told the king’s chancellor, Robert Burnell, that no one was to be harmed by it.[[cite:g05-stephenson]] Whose names lay hidden in that letter has never been known, but it shows that the prince still had friends in places the king did not trust. Edmund Mortimer also told the archbishop that the prince, as he lay wounded, had asked for a priest, and Jones adds that a white monk who was near sang mass for him before he died.[[cite:g05-stephenson,cbb-tjones-builth]]",
        "Even on the English side there was one who remembered whose grandson he was. Maud Longspee, Countess of Salisbury, was the daughter of Walter de Clifford and of Margaret, daughter of Llywelyn Fawr, and so the prince’s own cousin. She begged that he be absolved and his body laid in consecrated ground, and Edmund Mortimer, who was his kinsman too, supported her plea. She lived at times at Bronllys, a few miles from Builth, and her second husband was John Giffard, one of the very leaders of the force that hunted the prince down.[[cite:cbb-tjones-builth]]",
        "When he was known, his head was cut off and sent to the king, and then on to London.[[cite:g81-lloyd-head]] There it was raised on the Tower on an iron spike and crowned with ivy, in mockery of a prophecy that one of the Britons would be crowned in London.[[cite:fin1-nation-ivy]] Jones wrote that his body was first buried where the two roads from Builth divide, one to Llanafan and the other to Llangammarch, and that the place has been called ever since Cefn y Bedd, or Cefn Bedd Llywelyn, the ridge of Llywelyn’s grave.[[cite:cbb-tjones-builth]] At last the monks of Cwm Hir laid him in their abbey.[[cite:g81-lloyd-head,g05-cadw-cwmhir]]",
        "The stone on the roadside at Cilmeri still marks the place where Wales lost her prince. Gruffudd ab yr Ynad Coch made his great lament: ‘O God! that the sea might engulf the land! Why are we left to long-drawn weariness?’[[cite:bt-irfon-lloyd]] J. E. Lloyd ended his history with the words: ‘It was for a far distant generation to see that the last Prince had not lived in vain, but by his life-work had helped to build solidly the enduring fabric of Welsh nationality.’[[cite:bt-irfon-lloyd]]",
        "-> story-llywelyn-and-the-conquest.html | Llywelyn ap Gruffudd and the Edwardian conquest, the full story",
        "-> place-cilmeri.html | Cilmeri, where Llywelyn fell",
        "-> event-death-at-cilmeri.html | The death of Llywelyn at Cilmeri, 11 December 1282",
        "-> battle-irfon-bridge-cilmeri.html | The battle at Irfon Bridge",
        "-> place-cwmhir.html | Abbey Cwm Hir, where the prince’s body lies",
        "## The King’s Castle",
        "After 1282 Edward granted Builth and Isgennen to John Giffard, who had fought in the campaign.[[cite:cb12-morris-1282]] He was keeper of the castle in 1297, and the treasury cut his allowance because it was more than usual.[[cite:cb12-clark-builth]] In 1287, when Rhys ap Maredudd rose in Ystrad Tywi, it was to Builth that John Giffard fell back.[[cite:dn-morris-1287]]",
        "In 1294 Wales rose again under Madog ap Llywelyn. Giffard had weakened Builth by sending away some of his men, and when the rising came, all at once, the castle was blockaded with its constable away, as Cardigan and Castell y Bere were.[[cite:cb12-morris-1282]] It held. In all its life after 1277 the new castle was never taken.[[cite:cb12-morris-builth]]",
        "-> person-madog-ap-llywelyn.html | Madog ap Llywelyn",
        "-> event-madog-ap-llywelyns-revolt.html | The rising of Madog ap Llywelyn, 1294",
        "A survey of 1324 shows what the castle was worth in peace. The castle yard and its garden brought in twelve pence a year; there were forty acres of farmland and ten of meadow, a ferry, and four mills of the king’s, and the burgesses of Llanfair paid seventy shillings in rent. The people of the open country round about, the communitas patriae, paid the king every second year ten cows, or twenty marks in money at his choice, valuing each cow at six shillings and eightpence, and the town’s market court brought in fifty-seven shillings more.[[cite:cb12-clark-builth]] In the fourteenth century the castle and cantref passed to the Mortimers, earls of March, and when that family fell they came back to the Crown, which held them until the reign of Charles II.[[cite:cb12-clark-builth]]",
        "When John Leland rode through about 1538, he wrote: ‘Buelth apon Wy is a good market toun, and ther is a fair castel of the Kinges. This lordeship hath good plenti of woode.’[[cite:cb12-leland-builth,g05-coflein-builth]]",
        "## Stone for the Town",
        "The castle was probably pulled down in the late sixteenth century.[[cite:g05-coflein-builth]] On 20 December 1691 a fire broke out in the town and burned for five hours, destroying the houses of forty-one families.[[cite:cb12-lewis-builth]] When Builth was rebuilt, the last good stone of the castle was carried off for the new houses, and only the great earthworks were left.[[cite:g02-gatehouse-builth]] In 1770 a handsome stone bridge of six arches was built across the Wye, joining Brecknockshire to Radnorshire.[[cite:cb12-lewis-builth]]",
        "## The Earthworks Today",
        "What remains is still remarkable. The site is nearly round, about 180 yards north to south and 190 east to west. In the middle rises the mound, flat-topped, sixty feet across at the top and sixty feet high from the bottom of its ditch, which runs all the way round and is a hundred to a hundred and twenty feet broad.[[cite:cb12-clark-builth]] On the south side two curved platforms cover the mound, the larger up to ninety feet broad and four hundred feet long, with a deep trench between them. Outside them runs a second ditch, and around everything a bank on the edge of the outer ditch.[[cite:cb12-clark-builth]] The Royal Commission calls the earthworks ‘both complex and powerful’.[[cite:g05-coflein-builth]]",
        "Builth remembers its prince. Before the Royal Welsh Show one year a mural forty feet square was unveiled in the town, showing the last days of Llywelyn ap Gruffudd before he was killed at Cilmeri, two miles away.[[cite:g02-bbc-builthmural]] To stand on the mound of Buallt is to look out over the land he came to in December 1282, and over the hills where his story ended.",
        "## More to Read",
        "-> story-llywelyn-and-the-conquest.html | Llywelyn ap Gruffudd and the Edwardian conquest",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, the last prince of the old line",
        "-> place-cilmeri.html | Cilmeri",
        "-> battle-builth-taken.html | Builth taken, 1260",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> town-builth-wells.html | Builth Wells",
        "-> place-bronllys-castle.html | Bronllys Castle",
    ],
    cy=[
        "Ar ymyl ddwyreiniol Llanfair-ym-Muallt, gan llath uwchben afon Gwy, mae rhai o wrthgloddiau castell mwyaf mawreddog Cymru. Saif twmpath crwn mawr chwe deg troedfedd o uchder o fewn ffos gan troedfedd o led, gyda llwyfannau crwm a chlawdd allanol o’i amgylch.[[cite:cb12-clark-builth]] Prin fod carreg ar ôl, ac eto hwn oedd castell Buallt, yr ymladdodd tywysogion Cymru drosto am ddau gan mlynedd, y gwarchaeodd Llywelyn Fawr arno, a gipiwyd gan Lywelyn ap Gruffudd, a ailgodwyd gan Edward I, ac a safai o fewn golwg i’r bryniau lle cafodd Llywelyn, tywysog olaf Cymru o’r hen linach, ei fradychu a’i ladd yn Rhagfyr 1282.[[cite:g02-gatehouse-builth,g02-bbc-builthmural]]",
        "|| Saif | Ar ochr ddwyreiniol Llanfair-ym-Muallt, uwchben Gwy[[cite:cb12-clark-builth]]",
        "|| Codwyd gyntaf | Yn y 1090au, mwnt a beili o bren[[cite:g02-gatehouse-builth]]",
        "|| Cipiwyd gan y Cymry | 1260, gan Lywelyn ap Gruffudd[[cite:b3g-lloyd-1260]]",
        "|| Ailgodwyd | 1277–1282, gan Edward I[[cite:cb12-morris-builth]]",
        "|| Beth sydd ar ôl | Y gwrthgloddiau mawr, tua 180 wrth 190 llath[[cite:cb12-clark-builth,g05-coflein-builth]]",
        "## Buallt, Gwlad yr Ych Gwyllt",
        "Enw’r dref ei hun, yn Gymraeg ac yn yr hen bapurau cyfreithiol fel ei gilydd, yw Llanfair-ym-Muallt, eglwys Fair ym Muallt. Buallt oedd enw’r holl wlad o amgylch, a darllenai Samuel Lewis ef fel bu, ych, ac allt, llethr goediog: gwlad o fryniau coediog i bori gwartheg.[[cite:cb12-lewis-builth]] Ychwanegodd Thomas Morgan fod haneswyr yn credu i’r ych gwyllt grwydro’n rhydd unwaith yn y fforestydd yma.[[cite:t3b-morgan-builth]]",
        "Hen gantref oedd Buallt, rhan o’r deyrnas, yn gorwedd rhwng Gwy ac Irfon i’r gogledd o Fynydd Epynt. Yn yr unfed ganrif ar bymtheg roedd ynddo bymtheg plwyf o hyd, a’i sant oedd Afan Buellt, ŵyr Ceredig a gorŵyr Cunedda Wledig, a fu fyw yn gynnar yn y chweched ganrif ac a roddodd ei enw i Lanafan Fawr.[[cite:sp-afan-buellt-lbs]] Pan ddaeth y castell, fe’i gosodwyd mewn gwlad â hanes hir ei hun.",
        "-> town-builth-wells.html | Tref Llanfair-ym-Muallt",
        "## Y Mwnt Normanaidd",
        "Codwyd y castell cyntaf yn y 1090au gan deulu de Braose, yn fwnt a beili o bridd a phren.[[cite:g02-gatehouse-builth]] Ysgrifennodd Lewis i’r dref dyfu wedi’r castell, ac i Philip de Braose, un o ddilynwyr Bernard de Neufmarché, gymryd tiroedd ar Wy a fu’n eiddo i linach Elystan Glodrydd a’u gwneud yn arglwyddiaeth Buellt.[[cite:cb12-lewis-builth]]",
        "Credai G. T. Clark, a fesurodd y safle yn y bedwaredd ganrif ar bymtheg, fod y twmpath mawr yn debyg iawn i’r rhai yn Wigmore, Kilpeck a Richard’s Castle ar y ffin â Lloegr. Fel arfer, meddai, codai’r Normaniaid mewn pren yn gyntaf, oherwydd roedd castell carreg yn gofyn am amser a heddwch.[[cite:cb12-clark-builth]] Mae’r hen gofnodion yn enwi’r lle yn Buellt, castrum de Beohelt a Buhelt.[[cite:g02-gatehouse-builth]]",
        "## Tywysogion Deheubarth a Buallt",
        "Ni adawodd tywysogion Cymru i Fuallt orffwys yn dawel dan ei arglwyddi Normanaidd, ac mae cronicl y tywysogion, Brut y Tywysogion, yn cadw’r cof. Dan y flwyddyn 1209 mae’n adrodd i Gelart, distain Caerloyw, orfod cadarnhau castell Buellt o’r newydd, ‘wedi lladd o’r Cymry lawer o’i wŷr cyn hynny’.[[cite:cbb-brut-buellt]] Yr un flwyddyn, meddai, bu farw Mahallt de Breos yn Llanbadarn. Hi oedd mam meibion Gruffudd ap Rhys, fel bod wyrion yr Arglwydd Rhys o Ddeheubarth, drwyddi hi, yn perthyn yn agos i arglwyddi Buellt.[[cite:cbb-brut-buellt]]",
        "Pan gododd y barwniaid yn erbyn y Brenin John, cymerodd teulu de Breos ei eiddo yn ôl, gydag ewyllys da gwŷr Brycheiniog. Dan 1215 mae’r Brut yn adrodd i Giles de Breos, Esgob Henffordd, anfon ei frawd i Frycheiniog, lle ‘derbyniodd gwyrda Brycheiniog ef yn anrhydeddus’, ac yna dod ei hun a chael Aberhonddu, Maesyfed, y Gelli, Blaenllyfni a chastell Buellt ‘heb un gwrthwynebiad’.[[cite:cbb-brut-buellt]]",
        "Ddwy flynedd yn ddiweddarach gwnaeth Reinallt de Breos, brawd Giles, ei heddwch ei hun â’r brenin, yn groes i’r amod a wnaethai â gwyrda Lloegr a Chymru. Ni oddefai ei neiaint hynny. Cododd Rhys Ieuanc ac Owain, meibion Gruffudd ap Rhys ac wyrion yr Arglwydd Rhys, ‘yn ei erbyn, a goresgyn Buellt oll arno eithr y cestyll’.[[cite:cbb-brut-buellt]] Roedd Llywelyn ab Iorwerth, tywysog Gwynedd, yn ddig wrth Reinallt hefyd, a throes ei fyddin yn ei erbyn.[[cite:cbb-brut-buellt]] O hynny ymlaen safai castell Buellt yng nghanol yr ymdrech hir rhwng teulu de Breos a thywysogion Cymru.",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, tywysog Deheubarth",
        "## Llywelyn Fawr ym Muallt",
        "Yn 1219 gorchmynnodd y brenin i siryf Swydd Gaerloyw helpu Reginald de Braose i gryfhau ei gastell ym Muallt a chloddio ei ffosydd. Cyn hir rhoddwyd y gwaith ar brawf. Ar 12 Medi 1223 galwodd y brenin siryfion Lloegr allan, am fod Reginald dan warchae ym Muallt gan Lywelyn ab Iorwerth ‘a lliaws o wŷr arfog’.[[cite:cb12-clark-builth]] Daeth Harri III ei hun tua’r gorllewin; roedd yn Henffordd ar 19 Medi ac ym Mronllys, ychydig filltiroedd o Fuallt, ar yr 20fed, a thynnodd Llywelyn yn ôl.[[cite:cb12-lloyd-bronllys,cb12-lewis-builth]] Barnai Clark i’r castell ddal y tywysog a’i wŷr arfog yn ôl am rai wythnosau.[[cite:cb12-clark-builth]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, Tywysog Gwynedd",
        "-> place-bronllys-castle.html | Castell Bronllys, lle daeth y brenin yn 1223",
        "Yn y diwedd nid oedd angen i dywysog Gwynedd gipio Buallt trwy rym. Yn 1228 daeth y Brenin Harri i Gymru gyda nerth Lloegr, gan fwriadu darostwng Llywelyn a holl dywysogion Cymru, a gwersyllu yng Ngheri. Ar ochr arall y coed ymgasglodd y Cymry gyda’u tywysog, ymosod, ac ymladd â hwy’n ffyrnig. Daliwyd William de Braose ieuanc, mab Reginald, yn glwyfedig, ac yn bridwerth amdano ‘rhoddwyd castell Buellt a’r wlad, a swm dirfawr o arian, i Lywelyn’. Aeth y brenin adref i Loegr, medd y Brut, ‘gyda chywilydd’.[[cite:cbb-brut-buellt,cb12-lewis-builth]] Yn 1230 priododd Dafydd, mab ac etifedd Llywelyn, Isabella, merch hynaf William de Breos, a daeth Buellt i Lywelyn.[[cite:g05-dwb-dafydd1]] Am gyfnod roedd castell Buallt yn nwylo tywysog Cymru.",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn",
        "Gadawodd William de Braose ferched yn unig, ac ymhen amser cymerodd y Goron y castell. Fe’i rhoddwyd gyda thiroedd eraill i Edward, mab y brenin, a anwyd yn 1239, ac yn 1254 rhoddodd Harri III Fuellt i Edward ynghyd ag Aberteifi, Caerfyrddin, Trefaldwyn a’r Berfeddwlad.[[cite:cb12-clark-builth,cb03-lloyd-1254]] Rywbryd yn y 1240au roedd y castell wedi’i ailgodi mewn carreg.[[cite:g02-gatehouse-builth]]",
        "## Llywelyn ap Gruffudd yn Cipio Buallt, 1260",
        "Erbyn 1260 roedd Buallt yn cael ei ddal dros yr Arglwydd Edward gan Roger Mortimer, a oedd wedi gyrru allan denantiaid Cymreig Maredudd ab Owain. Ar 10 Ionawr daeth Llywelyn ap Gruffudd i’r ardal gyda byddin, cymryd yr arglwyddiaeth i’w ddwylo ei hun a gadael gwŷr i warchae ar y castell, tra marchogai ef ymlaen i Ddyfed a llosgi Dinbych-y-pysgod.[[cite:b3g-lloyd-1260]] Parhaodd y gwarchae drwy’r gwanwyn ac i’r haf. Ar 17 Gorffennaf gadawodd tri o’r gwŷr a gadwai’r muriau y gwarchaewyr i mewn liw nos, a chwalodd Rhys Fychan y castell hyd ei sylfeini.[[cite:b3g-lloyd-1260]]",
        "Mae’r Brut yn adrodd cwymp y castell mewn ychydig linellau balch. Aeth Llywelyn i Fuellt, a ‘dwyn Buellt oll gan Roger Mortimer eithr y castell’. Yna ‘cafodd gwŷr Llywelyn, o gyrch nos, heb un ergyd ymladd, gastell Buellt’. Daliasant y castellwyr, cymryd y meirch, yr arfau, y dodrefn a’r holl ysbail, a distrywio’r castell.[[cite:cbb-brut-buellt]]",
        "Rhan o wrthryfel ehangach oedd cwymp Buallt. Ym mis Ebrill llosgodd cynghreiriaid Llywelyn o Geri a Chedewain Dref-y-clawdd, a daeth Owain ap Maredudd o Elfael i dalu gwrogaeth i’r tywysog.[[cite:b3g-lloyd-1260]] Ar 22 Awst cytunwyd ar gadoediad am ddwy flynedd yn rhyd Trefaldwyn, a galwodd J. E. Lloyd y ddwy flynedd a ddilynodd ‘ymhlith y tawelaf yn hanes Cymru’.[[cite:b3g-lloyd-1260]]",
        "Bu Mortimer i ffwrdd yn Llundain. Lluniwyd pardwn yn datgan iddo fynd i’r Senedd trwy orchymyn arbennig, ac ym mis Awst roedd Llywelyn yn dal Buallt o hyd.[[cite:cb12-clark-builth]] Ysgrifennodd Lewis i’r cyngor glirio Mortimer o bob bai am golli’r castell, er i’r Arglwydd Edward brotestio.[[cite:cb12-lewis-builth]] Am ddwy flynedd ar bymtheg wedyn nid oedd castell ym Muallt o gwbl, a thywysog Cymru a reolai wlad Buallt.[[cite:cb12-morris-builth]]",
        "-> battle-builth-taken.html | Cipio Llanfair-ym-Muallt, 1260",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Castell Newydd Edward I",
        "Pan ddaeth rhyfel eto yn 1277, trawodd byddin y brenin i flaenau Gwy ac adennill tiroedd Buallt a’i gastell adfeiliedig. Gan fod Llywelyn wedi dinistrio’r hen gastell, rhaid oedd codi un cwbl newydd o’i sylfeini.[[cite:cb12-morris-builth]] Dechreuodd y gwaith yn 1277 dan Hywel ap Meurig, gŵr o’r Mers a ddaeth yn awr yn gwnstabl i’r brenin ei hun, heb ateb i neb ond y Goron. Mewn pedair blynedd gwariwyd tua £1,600 arno.[[cite:cb12-morris-builth]] Yn y flwyddyn gyntaf naw marchog a deugain o wŷr traed oedd garsiwn Hywel, a’r flwyddyn wedyn pedwar marchog a deg o wŷr traed yn unig. Daeth rhan o’r arian gan wŷr Buallt eu hunain, a dalodd £200, yn ddirwy, mae’n debyg, am iddynt sefyll gyda Llywelyn.[[cite:cb12-morris-builth]]",
        "Mae’r cyfrifon adeiladu wedi goroesi. Maent yn enwi John o Faesyfed, a oedd fel petai’n feistr y gwaith ar swllt y dydd. Roedd gan ei gastell dŵr canolog mawr, gyda chwe thŵr llai yn y llenfur a dau dŵr mawr arall yn gwarchod y bont godi, ac oddi mewn roedd neuadd, capel, ceginau, gefail a stablau.[[cite:cb12-morris-builth]] Codwyd carreg nadd yn y Mynydd Du, ac roedd odynau’r llosgwyr calch yn Nhalgarth. Talwyd chwarelwyr, cludwyr, llosgwyr golosg, seiri maen, seiri coed, gofaint a chludwyr morter i gyd.[[cite:cb12-morris-builth]]",
        "Buallt oedd safle mwyaf blaen y brenin mewn gwlad wyllt a bryniog. Felly gosodwyd cant ac ugain o fwyellwyr i dorri pedair ffordd lydan drwy’r goedwig tua chastell Mortimer yng Nghefnllys, er diogelwch teithwyr.[[cite:cb12-morris-builth]] Daeth arglwyddi mawr llys y brenin, Iarll Lincoln, Roger Mortimer, Otto de Grandson a John de Vescy, i arolygu’r gwaith. Bu Hywel ap Meurig fyw yn ddigon hir i’w weld wedi’i orffen. Bu farw yn 1281, ac ar 28 Tachwedd trosglwyddwyd y castell i Roger Lestrange.[[cite:cb12-morris-builth]]",
        "Cafodd Clark sylfeini gorthwr crwn neu amlochrog ar ben y twmpath, a llenfur yn rhedeg i lawr ohono ar draws y ffos ac ar hyd y llwyfan, gyda dau dwmpath bach a fu unwaith yn dyrau bob ochr i’r porth.[[cite:cb12-clark-builth]] Yn 1285 roedd capel siantri o fewn y muriau, a gelwid y lle bellach yn ‘Gastell y Brenin’.[[cite:cb12-clark-builth]]",
        "## Bradychu ym Muallt, Rhagfyr 1282",
        "Yn hydref 1282 aeth y rhyfel yn dda i Gymru. Ar 16 Mehefin trechwyd llu brenhinol ger Llandeilo, ac ar 6 Tachwedd llethwyd gwŷr y brenin a oedd yn croesi’r Fenai. Yna aeth Llywelyn tua’r de, i dynnu’r gelyn oddi wrth Wynedd.[[cite:bt-irfon-lloyd]] Daeth i wlad Buallt. Roedd y castell yno newydd ei ailgodi ar gost fawr; roedd yn newydd a chryf, ac yn cael ei ddal dros y brenin gan Roger Lestrange, gyda John Giffard a gwŷr Swydd Amwythig.[[cite:bt-irfon-lloyd,cb12-morris-1282]]",
        "Nid fel dieithryn y daeth. Ysgrifennodd Theophilus Jones, hanesydd Brycheiniog, fod gan y tywysog ‘nifer sylweddol o gyfeillion’ yn Sir Faesyfed a Sir Frycheiniog, ‘oherwydd ef oedd eilun ei gydwladwyr’, neu, yng ngeiriau hen gronicl, ‘y capten, y clod, y gyfraith a goleuni’r cenhedloedd’.[[cite:cbb-tjones-builth]] Ond roedd ei lythyrau at ei gyfeillion yn y parthau hyn wedi dod yn hysbys i lys Lloegr, ac anfonwyd Humphrey de Bohun i Frycheiniog i ddadwneud ei waith. Yng ngeiriau Jones, cafodd cyfeillion Llywelyn ‘naill ai eu dychryn neu eu perswadio i gefnu arno’.[[cite:cbb-tjones-builth]]",
        "Yna daeth y fagl, a’i gosod yn gyntaf gan arglwyddi’r Mers, Roger ac Edmund Mortimer, ceraint y tywysog ei hun drwy Wladus Ddu, merch Llywelyn Fawr, a adawodd iddo gredu y deuent drosodd i’w ochr.[[cite:g05-stephenson]] Ysgrifennodd Jones i’r tywysog gael ei ‘arwain gan yr addewidion a’i wenieithio â’r gobeithion o gymorth’ a gynigiwyd iddo gan rai o wŷr grymus cantref Buallt a’r cyffiniau, ac iddo fynd i Aberedw, ar lan Gwy ychydig filltiroedd islaw Llanfair-ym-Muallt, lle disgwyliai gyfarfod â’i gyfeillion.[[cite:cbb-tjones-builth,bk-llywelyn-conquest-tjones]] Mae cronicl Saesneg a gadwyd yn Hagnaby yn Swydd Lincoln yn adrodd yr un stori o’r ochr arall: roedd Roger Mortimer wedi gofyn i Lywelyn ddod i dderbyn gwrogaeth ganddo ef a’i wŷr, ac roedd Mortimer ac arglwyddi Seisnig eraill wedi trefnu i’w ddal a’i ladd drwy dwyll.[[cite:g05-stephenson]] Dywedodd J. E. Morris, hanesydd rhyfeloedd Cymreig Edward, yn blaen: yn ôl yr hanes Cymreig, denwyd y tywysog yn fradwrus i gynhadledd.[[cite:bt-morris-orewin]]",
        "Yn Aberedw nid cyfeillion a gafodd ond gelynion. Roedd llu cryf o Swydd Henffordd dan Edmund Mortimer a John Giffard wedi cael gwybod am ei ffordd gan rai o bobl y wlad, ac yn cau amdano.[[cite:cbb-tjones-builth,bk-llywelyn-conquest-tjones]] Ymysg y creigiau uwchben afon Edw, wrth eglwys Aberedw, gelwir ogof fechan tua chwe throedfedd sgwâr yn Ogof Llywelyn hyd heddiw, ac yno, meddir, y cysgododd y tywysog yn y dyddiau olaf hynny.[[cite:f21a-lewis-aberedw,cb12-lewis-builth]] Roedd eira ar y ddaear. Yn ôl traddodiad Cymru, cafodd of Aberedw i bedoli ei geffyl â’r pedolau o chwith, fel yr ymddangosai fod ei olion yn arwain y ffordd arall. Ond bradychodd yr of, Madog Goch Min Mawr, y gyfrinach.[[cite:bk-llywelyn-conquest-tjones]]",
        "Marchogodd y tywysog yn galed am Fuallt. Cyrhaeddodd y bont dros Wy mewn pryd i’w chroesi a’i thorri i lawr y tu ôl iddo, a thaflwyd ei erlidwyr oddi ar ei drywydd, oherwydd nid oedd yr adeg honno bont arall dros Wy yn nes na Bredwardine, ddeng milltir ar hugain i lawr yr afon.[[cite:cbb-tjones-builth]]",
        "## Pyrth Buallt",
        "Yn awr daeth awr castell Buallt. Nid oedd Llywelyn wedi rhoi’r gorau i obeithio am gymorth eto, a chredai Jones i rai oriau gael eu treulio gyda garsiwn castell Buallt. Ond gwrthododd y gwŷr a’i daliai, ‘wedi eu dychryn gan ddynesiad Mortimer’, drafod ag ef na’i gefnogi.[[cite:cbb-tjones-builth]] Cadwodd y castell a gododd Edward ar adfeilion yr un a gipiodd gwŷr Llywelyn ei hun yn 1260 ei byrth ynghau yn erbyn tywysog Cymru. Roedd yn newydd a chryf, a daliai’r Saeson ef yn gryf iawn dros y brenin.[[cite:cb12-morris-1282]]",
        "Credai Jones ei bod yn debygol i’r tywysog geryddu garsiwn Buallt a gwŷr y wlad honno am eu hanffyddlondeb, ac mai bryd hynny y rhoddwyd yr enw sydd, fel yr ysgrifennodd Jones, wedi glynu wrthynt byth er hynny: Bradwyr Aberedw, Bradwyr Buallt.[[cite:cbb-tjones-builth,bk-llywelyn-conquest-tjones]] Gwaith yr arglwyddi a osododd y fagl a’r garsiwn a gaeodd y castell yn ei erbyn oedd y brad; trowyd tywysog Cymru ymaith oddi wrth gastell yn ei wlad ei hun.",
        "Wedi ei droi ymaith gan y rhai y disgwyliai gymorth ganddynt, aeth Llywelyn tua’r gorllewin i fyny dyffryn Irfon, ar yr ochr ddeheuol, am tua thair milltir. Ychydig uwchben eglwys Llanynys croesodd yr afon dros bont a elwid Pont y Coed, a gosod ei ychydig wŷr ar y lan ogleddol, lle roedd y tir yn uchel, yn serth ac yn goediog, a gallai dyrnaid ddal y bont yn erbyn llawer.[[cite:cbb-tjones-builth]] Dywed y cronicl Cymraeg yn Llawysgrif Peniarth 20 iddo oresgyn y wlad hyd Langanten, ac anfon ei wŷr a’i ddistain ymlaen i dderbyn gwrogaeth gwŷr Brycheiniog, fel mai ychydig o wŷr yn unig a adawyd gydag ef.[[cite:g05-coflein-irfon]]",
        "## Cilmeri, 11 Rhagfyr 1282",
        "Yna, medd yr un cronicl, daeth Roger Mortimer a Gruffudd ap Gwenwynwyn, gyda llu’r brenin, arnynt yn ddirybudd, a lladdwyd Llywelyn a’i wŷr blaenaf, ar ŵyl y Pab Damasus, bythefnos union cyn y Nadolig.[[cite:g05-coflein-irfon]] Croesodd y Saeson afon Irfon dros ryd, a ddangoswyd iddynt gan Gymro yn ôl eu croniclwr eu hunain, ac ymosod ar y gwŷr wrth y bont o’r tu ôl. Er eu dal yn ddiarwybod, a heb orchmynion tra oedd eu tywysog i ffwrdd, safodd y Cymry eu tir yn wrol.[[cite:g05-coflein-irfon,bt-morris-orewin]] Trawyd Llywelyn i lawr ger Irfon, bron ar ei ben ei hun, wrth iddo frysio’n ôl at y gwŷr a ddaliai’r lan ogleddol.[[cite:b3g-lloyd-1283]] Mae ei fardd yn sôn am ladd y deunaw.[[cite:g05-stephenson]]",
        "Ni wyddys pwy a drawodd yr ergyd. Nid yw’r croniclwyr yn cytuno, ac mae’r Comisiwn Brenhinol, a bwysodd bob hanes, yn dweud eu bod yn gwrthdaro heb roi stori glir.[[cite:g05-coflein-irfon,bk-llywelyn-conquest-tjones]] Yr hyn sy’n glir yw i dywysog Cymru gael ei dorri i lawr ymhell o’r fyddin a fyddai wedi marw drosto, wedi iddo gael ei ddenu yno gan addewidion gau a’i droi ymaith oddi wrth byrth Buallt.[[cite:b3g-lloyd-1283,g05-stephenson,cbb-tjones-builth]]",
        "Cymerodd Edmund Mortimer ddau beth oddi ar ei gorff: sêl gyfrin y tywysog, a llythyr wedi ei guddio dan enwau ffug, llythyr brad; llythyr mewn cod yw ef yng ngeiriau Jones.[[cite:g05-stephenson,cbb-tjones-builth]] Pan glywodd yr Archesgob Pecham amdano, dywedodd wrth ganghellor y brenin, Robert Burnell, nad oedd neb i’w niweidio o’i herwydd.[[cite:g05-stephenson]] Ni wyddys byth pa enwau a guddiwyd yn y llythyr hwnnw, ond mae’n dangos fod gan y tywysog gyfeillion o hyd mewn mannau nad oedd y brenin yn ymddiried ynddynt. Dywedodd Edmund Mortimer hefyd wrth yr archesgob i’r tywysog, wrth orwedd yn glwyfedig, ofyn am offeiriad, ac ychwanega Jones i fynach gwyn a oedd gerllaw ganu offeren iddo cyn iddo farw.[[cite:g05-stephenson,cbb-tjones-builth]]",
        "Hyd yn oed ar ochr y Saeson roedd un a gofiai ŵyr i bwy ydoedd. Roedd Maud Longspee, Iarlles Salisbury, yn ferch i Walter de Clifford ac i Marged, merch Llywelyn Fawr, ac felly’n gyfnither i’r tywysog. Erfyniodd am iddo gael gollyngdod a chladdu ei gorff mewn tir cysegredig, a chefnogodd Edmund Mortimer, a oedd yn perthyn iddo yntau, ei chais. Byddai’n byw weithiau ym Mronllys, ychydig filltiroedd o Fuallt, a’i hail ŵr oedd John Giffard, un o union arweinwyr y llu a heliodd y tywysog i’w farwolaeth.[[cite:cbb-tjones-builth]]",
        "Pan adnabuwyd ef, torrwyd ei ben a’i anfon at y brenin, ac yna ymlaen i Lundain.[[cite:g81-lloyd-head]] Yno codwyd ef ar y Tŵr ar bigyn haearn a’i goroni ag eiddew, i wawdio proffwydoliaeth y coronid un o’r Brythoniaid yn Llundain.[[cite:fin1-nation-ivy]] Ysgrifennodd Jones i’w gorff gael ei gladdu gyntaf lle mae’r ddwy ffordd o Lanfair-ym-Muallt yn ymwahanu, un i Lanafan a’r llall i Langamarch, ac mai Cefn y Bedd, neu Gefn Bedd Llywelyn, yw enw’r lle byth er hynny.[[cite:cbb-tjones-builth]] Yn y diwedd rhoddodd mynaich Cwm Hir ef i orwedd yn eu habaty.[[cite:g81-lloyd-head,g05-cadw-cwmhir]]",
        "Mae’r maen ar fin y ffordd yng Nghilmeri yn dal i nodi’r lle y collodd Cymru ei thywysog. Canodd Gruffudd ab yr Ynad Coch ei farwnad fawr: ‘Och hyd atat ti, Dduw, na ddaw môr dros dir! Pa beth y’n gedir i ohiriaw?’[[cite:bt-irfon-lloyd]] Gorffennodd J. E. Lloyd ei hanes â’r geiriau: ‘Roedd i genhedlaeth bell weld nad yn ofer y bu fyw’r Tywysog olaf, ond iddo trwy waith ei fywyd helpu i adeiladu’n gadarn wead parhaol cenedligrwydd Cymru.’[[cite:bt-irfon-lloyd]]",
        "-> story-llywelyn-and-the-conquest.html | Llywelyn ap Gruffudd a’r goncwest Edwardaidd, yr hanes llawn",
        "-> place-cilmeri.html | Cilmeri, lle syrthiodd Llywelyn",
        "-> event-death-at-cilmeri.html | Marwolaeth Llywelyn yng Nghilmeri, 11 Rhagfyr 1282",
        "-> battle-irfon-bridge-cilmeri.html | Y frwydr ym Mhont Irfon",
        "-> place-cwmhir.html | Abaty Cwm Hir, lle gorwedd corff y tywysog",
        "## Castell y Brenin",
        "Wedi 1282 rhoddodd Edward Fuellt ac Is Cennen i John Giffard, a fu’n ymladd yn yr ymgyrch.[[cite:cb12-morris-1282]] Ef oedd ceidwad y castell yn 1297, a thorrodd y trysorlys ei lwfans am ei fod yn fwy na’r arfer.[[cite:cb12-clark-builth]] Yn 1287, pan gododd Rhys ap Maredudd yn Ystrad Tywi, i Fuallt yr enciliodd John Giffard.[[cite:dn-morris-1287]]",
        "Yn 1294 cododd Cymru eto dan Fadog ap Llywelyn. Roedd Giffard wedi gwanhau Buallt drwy anfon rhai o’i wŷr i ffwrdd, a phan ddaeth y gwrthryfel, yn sydyn ac ym mhobman, rhoddwyd gwarchae ar y castell tra oedd ei gwnstabl i ffwrdd, fel ar Aberteifi a Chastell y Bere.[[cite:cb12-morris-1282]] Daliodd. Yn ei holl oes wedi 1277 ni chipiwyd y castell newydd erioed.[[cite:cb12-morris-builth]]",
        "-> person-madog-ap-llywelyn.html | Madog ap Llywelyn",
        "-> event-madog-ap-llywelyns-revolt.html | Gwrthryfel Madog ap Llywelyn, 1294",
        "Mae arolwg o 1324 yn dangos beth oedd gwerth y castell adeg heddwch. Deuai beili’r castell a’i ardd â deuddeg ceiniog y flwyddyn; roedd deugain erw o dir fferm a deg o ddôl, fferi, a phedair melin i’r brenin, a thalai bwrdeisiaid Llanfair saith deg swllt o rent. Talai pobl y wlad agored o amgylch, y communitas patriae, ddeg buwch i’r brenin bob yn ail flwyddyn, neu ugain marc mewn arian fel y mynnai, gan roi gwerth chwe swllt ac wyth geiniog ar bob buwch, a deuai llys marchnad y dref â hanner cant a saith swllt arall.[[cite:cb12-clark-builth]] Yn y bedwaredd ganrif ar ddeg aeth y castell a’r cantref i deulu Mortimer, ieirll y Mers, a phan gwympodd y teulu hwnnw daethant yn ôl i’r Goron, a’u daliodd hyd deyrnasiad Siarl II.[[cite:cb12-clark-builth]]",
        "Pan farchogodd John Leland drwodd tua 1538, ysgrifennodd: ‘Buelth apon Wy is a good market toun, and ther is a fair castel of the Kinges. This lordeship hath good plenti of woode.’[[cite:cb12-leland-builth,g05-coflein-builth]]",
        "## Cerrig i’r Dref",
        "Mae’n debyg i’r castell gael ei dynnu i lawr ddiwedd yr unfed ganrif ar bymtheg.[[cite:g05-coflein-builth]] Ar 20 Rhagfyr 1691 torrodd tân allan yn y dref a llosgi am bum awr, gan ddinistrio tai un teulu a deugain.[[cite:cb12-lewis-builth]] Pan ailgodwyd Llanfair-ym-Muallt, cludwyd cerrig da olaf y castell i ffwrdd i’r tai newydd, a dim ond y gwrthgloddiau mawr a adawyd.[[cite:g02-gatehouse-builth]] Yn 1770 codwyd pont gerrig hardd chwe bwa dros Wy, yn cysylltu Sir Frycheiniog â Sir Faesyfed.[[cite:cb12-lewis-builth]]",
        "## Y Gwrthgloddiau Heddiw",
        "Mae’r hyn sydd ar ôl yn rhyfeddol o hyd. Mae’r safle bron yn grwn, tua 180 llath o’r gogledd i’r de a 190 o’r dwyrain i’r gorllewin. Yn y canol cyfyd y twmpath, â phen gwastad, chwe deg troedfedd ar draws ei ben a chwe deg troedfedd o uchder o waelod ei ffos, sy’n rhedeg yr holl ffordd o’i amgylch ac sydd rhwng cant a chant ac ugain troedfedd o led.[[cite:cb12-clark-builth]] Ar yr ochr ddeheuol mae dau lwyfan crwm yn gorchuddio’r twmpath, y mwyaf hyd at naw deg troedfedd o led a phedwar can troedfedd o hyd, gyda ffos ddofn rhyngddynt. Y tu allan iddynt rhed ail ffos, ac o amgylch y cyfan glawdd ar ymyl y ffos allanol.[[cite:cb12-clark-builth]] Geilw’r Comisiwn Brenhinol y gwrthgloddiau yn ‘gymhleth a grymus’.[[cite:g05-coflein-builth]]",
        "Mae Llanfair-ym-Muallt yn cofio ei thywysog. Cyn Sioe Frenhinol Cymru un flwyddyn dadorchuddiwyd murlun deugain troedfedd sgwâr yn y dref, yn dangos dyddiau olaf Llywelyn ap Gruffudd cyn ei ladd yng Nghilmeri, ddwy filltir i ffwrdd.[[cite:g02-bbc-builthmural]] Sefyll ar dwmpath Buallt yw edrych dros y wlad y daeth iddi yn Rhagfyr 1282, a thros y bryniau lle daeth ei hanes i ben.",
        "## Rhagor i’w Ddarllen",
        "-> story-llywelyn-and-the-conquest.html | Llywelyn ap Gruffudd a’r goncwest Edwardaidd",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, tywysog olaf yr hen linach",
        "-> place-cilmeri.html | Cilmeri",
        "-> battle-builth-taken.html | Cipio Llanfair-ym-Muallt, 1260",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> town-builth-wells.html | Llanfair-ym-Muallt",
        "-> place-bronllys-castle.html | Castell Bronllys",
    ])


# =====================================================================================================================
LONG["bronllys-castle"] = dict(
    en=[
        "Just north of Talgarth, on the old road from Brecon to Hay, a tall round tower stands on a green mound above the little river Llynfi. This is Bronllys Castle. For more than four hundred years it watched the pass of the Llynfi in the heart of the old kingdom of Brycheiniog, passing, as Cadw puts it, ‘from English to Welsh hands several times over the centuries’.[[cite:cb12-cadw-bronllys,cb12-lewis-bronllys]] Today anyone may climb its three floors for nothing and look out, as its watchmen did, over the hills.[[cite:cb12-cadw-bronllys]]",
        "|| Stands | On the Llynfi, close north of Talgarth, Powys[[cite:cb12-clark-bronllys]]",
        "|| First raised | Late 11th or early 12th century, a motte and bailey[[cite:cb12-cadw-bronllys]]",
        "|| The tower | Early 13th century, 37 feet across at the base[[cite:cb12-clark-bronllys]]",
        "|| Repaired | Early 15th century, in the time of Owain Glyndŵr[[cite:cb12-cadw-bronllys]]",
        "|| Today | Cared for by Cadw, free to enter[[cite:cb12-cadw-bronllys]]",
        "## The Court of Brwyn",
        "The name has been written many ways: Bronllys, Brynllys, Brwynllys, and in the Middle Ages Brendlais and Brenles.[[cite:cb12-lewis-bronllys,cb12-gerald-bronllys,cb12-lloyd-bronllys]] When John Leland passed by, about 1538, he wrote of ‘Broynlles Castel in the midde way betwix the Hay and Breknok’, and he took the name to mean a place where rushes grow, from brwyn, rushes. His editor offered another reading, Brwyn-llys, the court of a man named Brwyn.[[cite:cb12-leland-bronllys]] Either way it is a Cymraeg name, older than the castle that made it famous.",
        "## In the Heart of Brycheiniog",
        "Bronllys lies in the oldest part of Brycheiniog. Gerald of Wales wrote that a powerful ruler named Brychan once held the province and gave it his name, and that the British histories said he had twenty-four daughters, who all gave their lives to religion.[[cite:cb12-gerald-bronllys]] Two miles to the south is Talgarth, which J. E. Lloyd called the ancient capital of Brycheiniog.[[cite:cb12-lloyd-bronllys]]",
        "-> person-brychan.html | Brychan, king of Brycheiniog",
        "-> town-talgarth.html | Talgarth, the old royal centre of Brycheiniog",
        "The kings of the land are remembered in the parish too. An old house there was called Trefithel, Ithel’s house, and it is told that it took its name from Ithel, King of Gwent, who was killed by the men of Brycheiniog about the year 846. A bridge over the Llynfi nearby is still called Pontithel.[[cite:cb12-lewis-bronllys]] Below Bronllys the Llynfi runs on to join the Wye near Glasbury.[[cite:cb12-lewis-bronllys]]",
        "## The Motte by the Llynfi",
        "When Bernard de Neufmarché took Brycheiniog at the end of the eleventh century, he kept Talgarth in his own hands and shared the rest among his knights.[[cite:cb12-lloyd-bronllys]] The first castle at Bronllys was raised then or soon after, in the late eleventh or early twelfth century, as a motte and bailey of earth and timber.[[cite:cb12-cadw-bronllys]] Lewis thought it was placed to guard the pass of the Llynfi and to keep in touch with the stronghold at Dinas, about three miles to the south.[[cite:cb12-lewis-bronllys]]",
        "The mound is partly a natural knoll and partly built up by hand. It crowns the steep bank of the river, rising perhaps sixty feet above the stream and about thirty feet above the ground behind. Below it lies an enclosure shaped rather like a pear, with the river on its east side, and the tower did not stand alone: it had a walled base court around it.[[cite:cb12-clark-bronllys]] Parts of those walls, and the deep dry moat, can still be seen.[[cite:cb12-cadw-bronllys]]",
        "The first lord of Bronllys named in the records was Richard fitz Pons. Henry I gave him the castle, Lewis wrote, together with the castle of Llandovery and the Cantref Bychan.[[cite:cb12-lewis-bronllys,cb12-gerald-bronllys]] About the middle of the twelfth century his son Walter held the commote of Cantref Selyf and ruled it, in Lloyd’s words, ‘from his castle of Bronllys overhanging the Llynfi’.[[cite:cb12-lloyd-bronllys]] Walter’s family became known as the Cliffords, and they held Bronllys for generations.[[cite:cb12-gerald-bronllys]]",
        "## The Fire of 1175",
        "In 1175 Bronllys saw a death that was talked about all over the March. The great lordship of Brecon had come to the sons of Miles, Earl of Hereford, but one after another they died without heirs. Henry was killed in Gwent by Seisyll ap Dyfnwal on 12 April 1175, and a few months later his brother Mahel came to stay with Walter Clifford at Bronllys.[[cite:cb12-lloyd-bronllys]]",
        "While he was there the castle caught fire. Gerald of Wales wrote that the house was burned down by accident and that a stone fell from the principal tower onto Mahel’s head and gave him his death blow. Gerald, who told the story in his Itinerary through Wales, believed Mahel had been punished for wronging David, Bishop of St Davids.[[cite:cb12-gerald-bronllys]] With Mahel the male line of Earl Miles ended, and the lordship of Brecon passed by his sister Bertha to the house of de Braose, the lords of Radnor and Builth.[[cite:cb12-lloyd-bronllys]]",
        "-> person-gerallt-gymro.html | Gerald of Wales, who told the story",
        "-> town-brecon.html | Brecon, head of the lordship",
        "## Margaret, Daughter of Llywelyn",
        "The Cliffords of Bronllys were drawn into the family of the princes of Gwynedd. A later Walter de Clifford married Margaret, a daughter of Llywelyn ab Iorwerth, prince of Wales, and widow of John de Braose.[[cite:cb12-gerald-bronllys]] So for a time the lady of Bronllys was the daughter of Llywelyn Fawr, the greatest prince of his age.",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## The King at Bronllys",
        "In the autumn of 1223 Llywelyn laid siege to Builth, and Henry III marched west to its relief. The royal letters show the king’s road: Hereford on 19 September, ‘Brenles’, that is Bronllys, on the 20th, and Hereford again on the 24th.[[cite:cb12-lloyd-bronllys]] For one night the king of England lodged at Bronllys while the prince of Gwynedd was in the field a few miles away.",
        "-> place-builth-castle.html | Builth Castle, besieged by Llywelyn in 1223",
        "Ten years later Bronllys was taken by the king itself. In 1233 Richard Marshal, Earl of Pembroke, rose against Henry III, and Walter Clifford was among those who stood with him. Before 23 August Walter’s lands were seized, and by the end of the month the king held his castles of Bronllys and Glasbury. Walter made his peace at Shrewsbury on 17 September and served with the king in the war at the end of the year.[[cite:cb12-lloyd-bronllys]]",
        "## The Round Tower",
        "The tower that stands today was built of rough stone, in the first quarter of the thirteenth century, on top of the older mound.[[cite:cb12-clark-bronllys,cb12-cadw-bronllys]] It is thirty-seven feet across at its foot. For the first twelve feet the wall slopes inwards, and there a bold string-course rings the tower; above that it rises straight, thirty-four feet across, to a height of about sixty feet, and it may once have been seventy.[[cite:cb12-clark-bronllys]]",
        "Inside there is a basement and three floors. The basement is a round room eighteen feet across, with walls nine and a half feet thick and a pointed stone vault. It had no door. The only way in was through a trap door in the floor above, down eight very steep steps, and then most likely by a wooden ladder.[[cite:cb12-clark-bronllys]] Its only light was a small hole high in the wall, through which nothing could be seen, and in the middle of its floor is a hollow that may mark a well. At some later time two holes were broken through the thick wall from outside, on the east and the west, and they showed rough drains in the heart of the masonry, which gathered the waste of the upper floors into one outlet.[[cite:cb12-clark-bronllys]] Lewis noticed that the doorway arches and most of the windows were each made very simply, of two stones leaning together.[[cite:cb12-lewis-bronllys]]",
        "The first floor was entered by a door twelve feet up in the outside wall, reached by steps of timber that could be taken away. From a window seat a narrow stair inside the wall climbed to the second floor, the best room in the tower.[[cite:cb12-clark-bronllys]] It had a fireplace under a timber hood, stone window seats, and a window with a cinquefoil head, its five-lobed arch cut from only two stones. Another stair in the wall, lit by small loops, led on to the third floor, which had its own fireplace, a garderobe in the thickness of the wall and three windows, and from there the stair went up to the battlements, now gone.[[cite:cb12-clark-bronllys]]",
        "Clark admired the work. The masonry was rough, he wrote, but the dressings of the doors and windows were excellent, made of fine limestone tufa. Bronllys, he judged, was better finished than Penrice in Gower, which it matched in size, though not as fine as Tretower.[[cite:cb12-clark-bronllys]] For two and a half centuries after it was built the tower was lived in, first as a place of defence and then as a home, and later owners added new windows, fireplaces and doors.[[cite:cb12-clark-bronllys]]",
        "-> place-tretower.html | Tretower, the round tower’s finer neighbour",
        "## Lords of Bronllys",
        "After the Cliffords the castle passed to the Giffards, the de Bohuns and the Staffords. When Stafford, the last Duke of Buckingham, was attainted under Henry VIII, Bronllys came to the Crown.[[cite:cb12-lewis-bronllys]] In those long years the castle stood in the disputed lands of the March, and more than once it passed into Welsh hands.[[cite:cb12-cadw-bronllys]]",
        "## Glyndŵr and After",
        "When Owain Glyndŵr rose for the freedom of Wales, the castles of the March had to look to their walls. Bronllys was repaired in the early fifteenth century because of the rising, and only after that did it begin to fall into ruin.[[cite:cb12-cadw-bronllys]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "-> event-glyndwrs-rising.html | The rising of Owain Glyndŵr",
        "By Leland’s time it was simply ‘Broynlles Castel’, a landmark halfway between Hay and Brecon.[[cite:cb12-leland-bronllys]] The antiquaries of later centuries puzzled over it. Mr King, in his Munimenta Antiqua, thought the tower was older than the Romans; Theophilus Jones, the historian of Brecknockshire, believed it was raised about 1080; others guessed that crusaders had copied it from towers they had seen in the East. Lewis wisely set these guesses aside, noting only that its remains ‘bear evidence of great antiquity’.[[cite:cb12-lewis-bronllys]] In 1849 the tower stood alone in the village, a ‘venerable’ ruin of great solidity.[[cite:cb12-lewis-bronllys]]",
        "## Bronllys Castle Today",
        "Bronllys is now in the care of Cadw and is open every day, free of charge. A visitor can climb up through the tower’s floors, and from the highest levels the view shows at once why the place mattered: the valley of the Llynfi, the road between Hereford and Brecon, and the hills of Brycheiniog all around.[[cite:cb12-cadw-bronllys,cb12-clark-bronllys]] Beside the tower the remains of walls and the deep dry moat still trace the old base court.[[cite:cb12-cadw-bronllys]]",
        "It is a small castle with a long memory: of Brychan and the kings of Brycheiniog, of a lord killed by a falling stone, of the daughter of Llywelyn Fawr, of a king’s night on the road to Builth, and of the years when Owain Glyndŵr’s rising made men mend its walls once more.",
        "## More to Read",
        "-> town-talgarth.html | Talgarth",
        "-> place-builth-castle.html | Builth Castle",
        "-> place-tretower.html | Tretower",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "-> town-hay-on-wye.html | Hay-on-Wye",
    ],
    cy=[
        "Ychydig i’r gogledd o Dalgarth, ar yr hen ffordd o Aberhonddu i’r Gelli, saif tŵr crwn tal ar dwmpath gwyrdd uwchben afon fach Llynfi. Dyma Gastell Bronllys. Am fwy na phedwar can mlynedd bu’n gwylio bwlch Llynfi yng nghalon hen deyrnas Brycheiniog, gan fynd, yng ngeiriau Cadw, ‘o ddwylo’r Saeson i ddwylo’r Cymry sawl gwaith dros y canrifoedd’.[[cite:cb12-cadw-bronllys,cb12-lewis-bronllys]] Heddiw gall unrhyw un ddringo ei dri llawr am ddim ac edrych allan, fel y gwnâi ei wylwyr, dros y bryniau.[[cite:cb12-cadw-bronllys]]",
        "|| Saif | Ar Lynfi, ychydig i’r gogledd o Dalgarth, Powys[[cite:cb12-clark-bronllys]]",
        "|| Codwyd gyntaf | Diwedd yr 11eg neu ddechrau’r 12fed ganrif, mwnt a beili[[cite:cb12-cadw-bronllys]]",
        "|| Y tŵr | Dechrau’r 13eg ganrif, 37 troedfedd ar draws wrth ei droed[[cite:cb12-clark-bronllys]]",
        "|| Atgyweiriwyd | Dechrau’r 15fed ganrif, yn oes Owain Glyndŵr[[cite:cb12-cadw-bronllys]]",
        "|| Heddiw | Yng ngofal Cadw, mynediad am ddim[[cite:cb12-cadw-bronllys]]",
        "## Llys Brwyn",
        "Ysgrifennwyd yr enw mewn llawer ffordd: Bronllys, Brynllys, Brwynllys, ac yn yr Oesoedd Canol Brendlais a Brenles.[[cite:cb12-lewis-bronllys,cb12-gerald-bronllys,cb12-lloyd-bronllys]] Pan aeth John Leland heibio, tua 1538, ysgrifennodd am ‘Broynlles Castel in the midde way betwix the Hay and Breknok’, a chymerodd yr enw i olygu lle mae brwyn yn tyfu. Cynigiodd ei olygydd ddarlleniad arall, Brwyn-llys, llys gŵr o’r enw Brwyn.[[cite:cb12-leland-bronllys]] Y naill ffordd neu’r llall, enw Cymraeg ydyw, yn hŷn na’r castell a’i gwnaeth yn enwog.",
        "## Yng Nghalon Brycheiniog",
        "Saif Bronllys yn y rhan hynaf o Frycheiniog. Ysgrifennodd Gerallt Gymro i reolwr grymus o’r enw Brychan ddal y dalaith unwaith a rhoi ei enw iddi, a bod yr hanesion Brythonig yn dweud bod iddo bedair merch ar hugain, a roddodd eu bywydau i gyd i grefydd.[[cite:cb12-gerald-bronllys]] Ddwy filltir i’r de mae Talgarth, a alwodd J. E. Lloyd yn hen brifddinas Brycheiniog.[[cite:cb12-lloyd-bronllys]]",
        "-> person-brychan.html | Brychan, brenin Brycheiniog",
        "-> town-talgarth.html | Talgarth, hen ganolfan frenhinol Brycheiniog",
        "Cofir brenhinoedd y wlad yn y plwyf hefyd. Gelwid hen dŷ yno yn Drefithel, tŷ Ithel, a dywedir iddo gael ei enw gan Ithel, Brenin Gwent, a laddwyd gan wŷr Brycheiniog tua’r flwyddyn 846. Gelwir pont dros Lynfi gerllaw yn Bontithel o hyd.[[cite:cb12-lewis-bronllys]] Islaw Bronllys rhed Llynfi ymlaen i ymuno â Gwy ger y Clas-ar-Wy.[[cite:cb12-lewis-bronllys]]",
        "## Y Mwnt wrth Lynfi",
        "Pan gipiodd Bernard de Neufmarché Frycheiniog ddiwedd yr unfed ganrif ar ddeg, cadwodd Dalgarth yn ei law ei hun a rhannu’r gweddill rhwng ei farchogion.[[cite:cb12-lloyd-bronllys]] Codwyd y castell cyntaf ym Mronllys bryd hynny neu’n fuan wedyn, ddiwedd yr unfed ganrif ar ddeg neu ddechrau’r ddeuddegfed, yn fwnt a beili o bridd a phren.[[cite:cb12-cadw-bronllys]] Credai Lewis iddo gael ei osod i warchod bwlch Llynfi ac i gadw cysylltiad â’r amddiffynfa yn Ninas, tua thair milltir i’r de.[[cite:cb12-lewis-bronllys]]",
        "Bryncyn naturiol yw’r twmpath yn rhannol, a’i godi â llaw yn rhannol. Mae’n coroni glan serth yr afon, gan godi efallai chwe deg troedfedd uwchben y nant a thua deg troedfedd ar hugain uwchben y tir y tu ôl. Islaw iddo mae lloc ar ffurf gellygen braidd, a’r afon ar ei ochr ddwyreiniol, ac nid ar ei ben ei hun y safai’r tŵr: roedd beili â mur o’i amgylch.[[cite:cb12-clark-bronllys]] Gellir gweld rhannau o’r muriau hynny, a’r ffos sych ddofn, o hyd.[[cite:cb12-cadw-bronllys]]",
        "Richard fitz Pons oedd arglwydd cyntaf Bronllys a enwir yn y cofnodion. Rhoddodd Harri I y castell iddo, meddai Lewis, ynghyd â chastell Llanymddyfri a’r Cantref Bychan.[[cite:cb12-lewis-bronllys,cb12-gerald-bronllys]] Tua chanol y ddeuddegfed ganrif daliai ei fab Walter gwmwd Cantref Selyf a’i reoli, yng ngeiriau Lloyd, ‘o’i gastell ym Mronllys uwchben Llynfi’.[[cite:cb12-lloyd-bronllys]] Daeth teulu Walter i’w adnabod fel teulu Clifford, a daliasant Fronllys am genedlaethau.[[cite:cb12-gerald-bronllys]]",
        "## Tân 1175",
        "Yn 1175 gwelodd Bronllys farwolaeth y bu sôn amdani drwy’r Mers i gyd. Daethai arglwyddiaeth fawr Brycheiniog i feibion Miles, Iarll Henffordd, ond bu farw’r naill ar ôl y llall heb etifeddion. Lladdwyd Harri yng Ngwent gan Seisyll ap Dyfnwal ar 12 Ebrill 1175, ac ymhen ychydig fisoedd daeth ei frawd Mahel i aros gyda Walter Clifford ym Mronllys.[[cite:cb12-lloyd-bronllys]]",
        "Tra oedd yno aeth y castell ar dân. Ysgrifennodd Gerallt Gymro i’r tŷ losgi drwy ddamwain ac i garreg gwympo o’r prif dŵr ar ben Mahel a rhoi iddo’i ergyd farwol. Credai Gerallt, a adroddodd yr hanes yn hanes ei daith drwy Gymru, i Fahel gael ei gosbi am gamwri yn erbyn Dafydd, Esgob Tyddewi.[[cite:cb12-gerald-bronllys]] Gyda Mahel daeth llinach wrywaidd yr Iarll Miles i ben, ac aeth arglwyddiaeth Brycheiniog drwy ei chwaer Bertha i dŷ de Braose, arglwyddi Maesyfed a Buellt.[[cite:cb12-lloyd-bronllys]]",
        "-> person-gerallt-gymro.html | Gerallt Gymro, a adroddodd yr hanes",
        "-> town-brecon.html | Aberhonddu, pen yr arglwyddiaeth",
        "## Marged, Merch Llywelyn",
        "Tynnwyd teulu Clifford Bronllys i deulu tywysogion Gwynedd. Priododd Walter de Clifford diweddarach Marged, merch Llywelyn ab Iorwerth, tywysog Cymru, a gweddw John de Braose.[[cite:cb12-gerald-bronllys]] Felly am gyfnod merch Llywelyn Fawr, tywysog mwyaf ei oes, oedd arglwyddes Bronllys.",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Y Brenin ym Mronllys",
        "Yn hydref 1223 gwarchaeodd Llywelyn ar Fuallt, a gorymdeithiodd Harri III tua’r gorllewin i’w achub. Mae llythyrau’r brenin yn dangos ei daith: Henffordd ar 19 Medi, ‘Brenles’, sef Bronllys, ar yr 20fed, a Henffordd eto ar y 24ain.[[cite:cb12-lloyd-bronllys]] Am un noson lletyai brenin Lloegr ym Mronllys tra oedd tywysog Gwynedd yn y maes ychydig filltiroedd i ffwrdd.",
        "-> place-builth-castle.html | Castell Llanfair-ym-Muallt, dan warchae Llywelyn yn 1223",
        "Ddeng mlynedd yn ddiweddarach cymerwyd Bronllys gan y brenin ei hun. Yn 1233 cododd Richard Marshal, Iarll Penfro, yn erbyn Harri III, ac roedd Walter Clifford ymhlith y rhai a safodd gydag ef. Cyn 23 Awst cipiwyd tiroedd Walter, ac erbyn diwedd y mis daliai’r brenin ei gestyll ym Mronllys a’r Clas-ar-Wy. Gwnaeth Walter ei heddwch yn Amwythig ar 17 Medi a gwasanaethu gyda’r brenin yn y rhyfel ddiwedd y flwyddyn.[[cite:cb12-lloyd-bronllys]]",
        "## Y Tŵr Crwn",
        "Codwyd y tŵr sy’n sefyll heddiw o gerrig garw, yn chwarter cyntaf y drydedd ganrif ar ddeg, ar ben yr hen dwmpath.[[cite:cb12-clark-bronllys,cb12-cadw-bronllys]] Mae’n dri deg saith troedfedd ar draws wrth ei droed. Am y deuddeg troedfedd cyntaf mae’r mur yn gogwyddo i mewn, ac yno mae cwrs llinyn amlwg yn amgylchynu’r tŵr; uwchlaw hynny cyfyd yn syth, dri deg pedair troedfedd ar draws, i uchder o tua chwe deg troedfedd, ac efallai iddo fod yn saith deg gynt.[[cite:cb12-clark-bronllys]]",
        "Oddi mewn mae islawr a thri llawr. Ystafell gron deunaw troedfedd ar draws yw’r islawr, gyda muriau naw troedfedd a hanner o drwch a chromen garreg bigfain. Nid oedd drws iddi. Yr unig ffordd i mewn oedd trwy ddrws trap yn y llawr uwchben, i lawr wyth gris serth iawn, ac yna ar ysgol bren mae’n debyg.[[cite:cb12-clark-bronllys]] Ei unig olau oedd twll bach yn uchel yn y mur, na ellid gweld dim drwyddo, ac yng nghanol ei llawr mae pant a allai nodi ffynnon. Rywbryd yn ddiweddarach torrwyd dau dwll drwy’r mur trwchus o’r tu allan, ar y dwyrain a’r gorllewin, a dangosasant ddraeniau garw yng nghanol y gwaith maen, a gasglai wastraff y lloriau uchaf i un allfa.[[cite:cb12-clark-bronllys]] Sylwodd Lewis fod bwâu’r drysau a’r rhan fwyaf o’r ffenestri wedi’u gwneud yn syml iawn, o ddwy garreg yn pwyso ar ei gilydd.[[cite:cb12-lewis-bronllys]]",
        "Ceid mynd i’r llawr cyntaf trwy ddrws deuddeg troedfedd i fyny yn y mur allanol, ar risiau pren y gellid eu symud. O sedd ffenestr dringai grisiau cul yn y mur i’r ail lawr, ystafell orau’r tŵr.[[cite:cb12-clark-bronllys]] Roedd ynddi le tân dan gwfl pren, seddau ffenestr o garreg, a ffenestr â phen pumdalen, ei bwa pum llabed wedi’i dorri o ddwy garreg yn unig. Arweiniai grisiau eraill yn y mur, wedi’u goleuo gan saethdyllau bach, i’r trydydd llawr, a oedd â’i le tân ei hun, tŷ bach yn nhrwch y mur a thair ffenestr, ac oddi yno âi’r grisiau i fyny i’r murfylchau, sydd wedi mynd.[[cite:cb12-clark-bronllys]]",
        "Edmygai Clark y gwaith. Roedd y gwaith maen yn arw, meddai, ond roedd fframiau’r drysau a’r ffenestri’n ardderchog, o dwffa calchfaen cain. Barnai fod Bronllys wedi’i orffen yn well na Phen-rhys yng Ngŵyr, a oedd yr un faint ag ef, er nad cystal â Thretŵr.[[cite:cb12-clark-bronllys]] Am ddwy ganrif a hanner wedi ei godi bu pobl yn byw yn y tŵr, yn gyntaf fel amddiffynfa ac yna fel cartref, ac ychwanegodd perchnogion diweddarach ffenestri, lleoedd tân a drysau newydd.[[cite:cb12-clark-bronllys]]",
        "-> place-tretower.html | Tretŵr, cymydog gwychach y tŵr crwn",
        "## Arglwyddi Bronllys",
        "Ar ôl teulu Clifford aeth y castell i deuluoedd Giffard, de Bohun a Stafford. Pan ddifreiniwyd Stafford, Dug olaf Buckingham, dan Harri VIII, daeth Bronllys i’r Goron.[[cite:cb12-lewis-bronllys]] Yn y blynyddoedd hir hynny safai’r castell yn nhiroedd dadleuol y Mers, a mwy nag unwaith aeth i ddwylo’r Cymry.[[cite:cb12-cadw-bronllys]]",
        "## Glyndŵr a Wedyn",
        "Pan gododd Owain Glyndŵr dros ryddid Cymru, bu raid i gestyll y Mers edrych at eu muriau. Atgyweiriwyd Bronllys ddechrau’r bymthegfed ganrif oherwydd y gwrthryfel, a dim ond wedi hynny y dechreuodd fynd yn adfail.[[cite:cb12-cadw-bronllys]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "Erbyn oes Leland y cyfan ydoedd oedd ‘Broynlles Castel’, nod tir hanner ffordd rhwng y Gelli ac Aberhonddu.[[cite:cb12-leland-bronllys]] Pendronai hynafiaethwyr y canrifoedd wedyn yn ei gylch. Credai Mr King, yn ei Munimenta Antiqua, fod y tŵr yn hŷn na’r Rhufeiniaid; credai Theophilus Jones, hanesydd Sir Frycheiniog, iddo gael ei godi tua 1080; dyfalai eraill fod croesgadwyr wedi’i gopïo o dyrau a welsant yn y Dwyrain. Rhoddodd Lewis y dyfaliadau hyn o’r neilltu’n ddoeth, gan nodi’n unig fod ei olion ‘yn dangos hynafiaeth fawr’.[[cite:cb12-lewis-bronllys]] Yn 1849 safai’r tŵr ar ei ben ei hun yn y pentref, adfail ‘hybarch’ cadarn iawn.[[cite:cb12-lewis-bronllys]]",
        "## Castell Bronllys Heddiw",
        "Mae Bronllys bellach yng ngofal Cadw ac ar agor bob dydd, am ddim. Gall ymwelydd ddringo drwy loriau’r tŵr, ac o’r lefelau uchaf mae’r olygfa’n dangos ar unwaith pam roedd y lle’n bwysig: dyffryn Llynfi, y ffordd rhwng Henffordd ac Aberhonddu, a bryniau Brycheiniog o gwmpas.[[cite:cb12-cadw-bronllys,cb12-clark-bronllys]] Wrth ymyl y tŵr mae olion muriau a’r ffos sych ddofn yn dal i ddilyn yr hen feili.[[cite:cb12-cadw-bronllys]]",
        "Castell bach â chof hir ydyw: am Frychan a brenhinoedd Brycheiniog, am arglwydd a laddwyd gan garreg yn cwympo, am ferch Llywelyn Fawr, am noson brenin ar y ffordd i Fuallt, ac am y blynyddoedd pan wnaeth gwrthryfel Owain Glyndŵr i ddynion drwsio’i furiau unwaith eto.",
        "## Rhagor i’w Ddarllen",
        "-> town-talgarth.html | Talgarth",
        "-> place-builth-castle.html | Castell Llanfair-ym-Muallt",
        "-> place-tretower.html | Tretŵr",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "-> town-hay-on-wye.html | Y Gelli Gandryll",
    ])


# =====================================================================================================================
LONG["barry-castle"] = dict(
    en=[
        "Above the little Barry brook, west of Cardiff on the shore of the Severn Sea, stand the ruins of a small castle: a gateway and a few walls on a low hill. It is easy to pass by. Yet the family who held it took their name from the island just offshore, and carried it across Wales and over the sea to Ireland. The most famous of them, Gerald de Barri, became Gerallt Gymro, Gerald of Wales, the man who, with a true instinct, called himself a Welshman.[[cite:cb12-gerald-barry,cb12-gerald-intro,cb12-lewis-barry]]",
        "|| Stands | On a low hill a quarter of a mile west of the Barry brook[[cite:cb12-leland-barry]]",
        "|| Family | The de Barri family, who took their name from Barry Island[[cite:cb12-gerald-barry,cb12-lloyd-barri]]",
        "|| Gateway | Of the reign of Henry III or Edward I[[cite:cb12-clark-morgan]]",
        "|| Ruined by | About 1538, when Leland saw it[[cite:cb12-leland-barry]]",
        "## The Island of Saint Baruc",
        "The story of Barry begins on the island. Gerald of Wales wrote that not far from Cardiff, near the shore of the Severn, there was a small island called Barri, after Saint Baroc, who once lived there, and whose remains lay in a chapel overgrown with ivy.[[cite:cb12-gerald-barry]] The old church calendars remembered him as Baruc, a hermit of noble British blood. The Life of Saint Cadog records that he was a monk, a follower of Cadog, who was drowned on the way back from the island of Echni and was buried on the island that bears his name.[[cite:sp-baruc-lbs]]",
        "-> person-cadog.html | Cadog, Baruc’s master",
        "-> saints.html | The saints of Wales",
        "The island was about a mile and a half round, a small piece of limestone in a sandy bay, joined to the mainland by a narrow neck that was dry at low water.[[cite:cb12-lewis-barry]] When John Leland came, about 1538, he wrote that at full tide the crossing was a bowshot wide, and that at low water there was a broken causeway over the sands. The island, he said, had very good corn and grass and some wood, ‘and in the midle of it a fair litle Chapel of S. Barrok, wher much Pilgrimage usid’.[[cite:cb12-leland-barry,sp-baruc-lbs]] At Nell’s Point was the saint’s holy well, where women came on Ascension Day to bathe their eyes and drop a pin into the water.[[cite:sp-baruc-lbs,cb12-lewis-barry]]",
        "## The Smiths in the Rock",
        "Gerald told of a wonder on the island. In a rock near the entrance there was a small cleft, and if you put your ear to it you heard a noise like smiths at work: the blowing of bellows, the strokes of hammers, the grinding of tools and the roaring of furnaces. Gerald thought it might be the sea, rushing in under the hollow rocks with the ebb and flow of the tide.[[cite:cb12-gerald-barry]] The same wonder was told in a Latin verse that G. T. Clark printed: an island near Cardiff, ‘called Barri of old’, where an ear laid to a little crack heard now the breath of bellows, now the ring of metal, now the fire of a furnace.[[cite:cb12-clark-morgan]] By 1849 no one could find the cleft any more.[[cite:cb12-lewis-barry]]",
        "## The de Barri Family",
        "From this island a noble family of the coast of South Wales, who owned the island and the lands beside it, took the name de Barri. Gerald wrote this himself, and he was one of them.[[cite:cb12-gerald-barry,cb12-lloyd-barri]] The castle of Barry stood on the mainland, on a low hill above the brook.[[cite:cb12-leland-barry]] Samuel Lewis noted that opposite it, on the western side of the island, there were faint traces of a similar building and of two ancient chapels.[[cite:cb12-lewis-barry]]",
        "The family soon had a greater home in the west. Odo of Barry held Manorbier in Pembrokeshire, and about 1130 he was followed by his son William. The Pipe Roll of 1130 records ‘Willelmus filius Odonis de Barri’ paying for his father’s land.[[cite:cb12-lloyd-barri]] William married Angharad, the daughter of Gerald of Windsor, castellan of Pembroke, and of Nest, the daughter of Rhys ap Tewdwr, King of Deheubarth.[[cite:cb12-lloyd-barri,cb12-gerald-intro]] So the blood of the kings of Deheubarth came into the house of de Barri.",
        "-> person-nest.html | Nest, daughter of Rhys ap Tewdwr",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, King of Deheubarth",
        "-> place-manorbier-castle.html | Manorbier Castle, the family’s home in the west",
        "## Gerallt Gymro",
        "Their son Gerald was born at Manorbier, probably in 1146 or 1147.[[cite:cb12-gerald-intro,cb12-lloyd-barri]] He was raised, as his editor wrote, in the traditions of the House of Dinefwr, and heard as a child the stories of his great-grandfather Rhys ap Tewdwr and of the princes of the south.[[cite:cb12-gerald-intro]] Though his father’s people had come from Normandy, Gerald, ‘with a true instinct, described himself as a Welshman’.[[cite:cb12-gerald-intro]]",
        "Gerald became a scholar, a churchman and a writer, and in his Itinerary through Wales he set down the journey he made around the country. It is fitting that his own Itinerary is the book that explains the name of Barry.[[cite:cb12-gerald-barry]] Every time Gerald signed himself de Barri, he carried the name of this small island in the Severn Sea.",
        "-> person-gerallt-gymro.html | Gerallt Gymro, Gerald of Wales",
        "-> event-geralds-journey.html | Gerald’s journey through Wales, 1188",
        "## Barry in Ireland",
        "Gerald’s brothers took the name further still. In May 1169 Robert of Barry landed at Bannow Bay, in County Wexford, with the first of the knights who crossed from Wales to Ireland, and Lloyd counted him among ‘the foremost’ of them. Another brother, Philip, also took part.[[cite:cb12-lloyd-barri]] Clark found that many of the knights who won lands in Ireland at that time came from Glamorgan, and among their names was Barry.[[cite:cb12-clark-morgan]] Lewis wrote that some of the family settled in Ireland and became lords there, and the Barrys of Ireland, like Gerald’s family, were said to take their name from the island.[[cite:cb12-lewis-barry,cb12-gerald-barry]]",
        "## A Land of Small Castles",
        "Barry was one of many small castles in the Vale of Glamorgan. Many of the knights of the lords of Glamorgan also held lands in Devon, Dorset and Somerset, and Clark listed the names of those knightly families found in Glamorgan: Barry, Bonville, Fleming, Sully and many more.[[cite:cb12-clark-morgan]] Every landowner’s house, he wrote, was in those days literally his castle. Within six miles of Barry, with half the circle taken up by the sea, there were twelve castles.[[cite:cb12-clark-morgan]] The nearest castles west of Cardiff, Clark noted, were Sully and Barry.[[cite:cb12-clark-pembs]]",
        "-> town-dinas-powys.html | Dinas Powys, a neighbour in the Vale",
        "## The Gateway",
        "Most of the castle that can be seen today is later than the first de Barris. In the reign of Henry III, Clark wrote, a great age of castle building in Wales, many of the strong places of Glamorgan were renewed, and to that reign or the reign of Edward I belong the fine gateways of Neath and Llanblethian ‘and a smaller one at Barry’.[[cite:cb12-clark-morgan]] So in the thirteenth century the little castle was given a proper stone gateway, a sign that its lords still thought it worth keeping strong.",
        "When Leland rode along the coast he came to Aberbarrey, where the little brook met the Severn, about a mile from the mouth of the Sully. The castle of Barry, he wrote, stood about a quarter of a mile beyond the west bank of the brook. ‘This castelle stondith on a litle hil, and most of it is in ruine.’[[cite:cb12-leland-barry]] By then the de Barris were long gone. Its lord was Master St John of Bedfordshire, and before him it had belonged to Maurice St John, uncle of Sir John St John.[[cite:cb12-leland-barry]]",
        "## The Ruin",
        "In the centuries after Leland the castle went on crumbling. When Samuel Lewis wrote in 1849, Barry was a quiet parish of a hundred and four people (from the census of 1841), with a small church of St Nicholas and a manor owned by the six sons of Sir Samuel Romilly. ‘The only memorial of the ancient castle that stood here,’ he wrote, ‘is its gateway, which still remains.’[[cite:cb12-lewis-barry]]",
        "Then everything changed around it. The great dock was built, and the island was joined to the mainland and covered with houses.[[cite:cb12-gerald-barry]] The town that grew up kept the name the island had given to the castle, and the castle had given to Gerald.",
        "-> town-barry.html | The town of Barry",
        "-> event-barry-docks-open.html | Barry Docks open",
        "## More to Read",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "-> place-manorbier-castle.html | Manorbier Castle",
        "-> town-barry.html | Barry",
        "-> person-nest.html | Nest",
    ],
    cy=[
        "Uwchben nant fach y Barri, i’r gorllewin o Gaerdydd ar lan Môr Hafren, saif adfeilion castell bach: porth ac ambell fur ar fryn isel. Hawdd mynd heibio iddo. Ac eto cymerodd y teulu a’i daliai eu henw o’r ynys gerllaw, a’i gario ar draws Cymru a thros y môr i Iwerddon. Yr enwocaf ohonynt, Gerallt de Barri, a ddaeth yn Gerallt Gymro, y gŵr a’i galwai ei hun yn Gymro, gyda greddf gywir.[[cite:cb12-gerald-barry,cb12-gerald-intro,cb12-lewis-barry]]",
        "|| Saif | Ar fryn isel chwarter milltir i’r gorllewin o nant y Barri[[cite:cb12-leland-barry]]",
        "|| Teulu | Teulu de Barri, a gymerodd eu henw o Ynys y Barri[[cite:cb12-gerald-barry,cb12-lloyd-barri]]",
        "|| Porth | O deyrnasiad Harri III neu Edward I[[cite:cb12-clark-morgan]]",
        "|| Yn adfail | Erbyn tua 1538, pan welodd Leland ef[[cite:cb12-leland-barry]]",
        "## Ynys Sant Baruc",
        "Ar yr ynys y dechrau hanes y Barri. Ysgrifennodd Gerallt Gymro fod ynys fechan heb fod ymhell o Gaerdydd, ger glan Hafren, o’r enw Barri, ar ôl Sant Baroc, a fu’n byw yno unwaith, ac y gorweddai ei weddillion mewn capel dan iorwg.[[cite:cb12-gerald-barry]] Cofiai’r hen galendrau eglwysig ef fel Baruc, meudwy o waed bonheddig y Brythoniaid. Mae Buchedd Sant Cadog yn adrodd ei fod yn fynach, yn un o ddilynwyr Cadog, a foddwyd ar y ffordd yn ôl o ynys Echni ac a gladdwyd ar yr ynys sy’n dwyn ei enw.[[cite:sp-baruc-lbs]]",
        "-> person-cadog.html | Cadog, meistr Baruc",
        "-> saints.html | Seintiau Cymru",
        "Roedd yr ynys tua milltir a hanner o’i hamgylch, darn bach o galchfaen mewn bae tywodlyd, wedi’i chysylltu â’r tir mawr gan wddf cul a oedd yn sych ar drai.[[cite:cb12-lewis-barry]] Pan ddaeth John Leland, tua 1538, ysgrifennodd fod y groesfan ar benllanw cyn lleted ag ergyd saeth, a bod sarn doredig dros y tywod ar drai. Roedd gan yr ynys, meddai, ŷd a glaswellt da iawn a pheth coed, ‘ac yn ei chanol gapel bach teg i S. Barrok, lle bu llawer o bererindota’.[[cite:cb12-leland-barry,sp-baruc-lbs]] Yn Nell’s Point roedd ffynnon sanctaidd y sant, lle deuai gwragedd ar Ddydd Iau Dyrchafael i olchi eu llygaid a gollwng pin i’r dŵr.[[cite:sp-baruc-lbs,cb12-lewis-barry]]",
        "## Y Gofaint yn y Graig",
        "Adroddodd Gerallt am ryfeddod ar yr ynys. Mewn craig ger y fynedfa roedd hollt fach, ac o roi eich clust wrthi clywech sŵn fel gofaint wrth eu gwaith: chwythu megin, ergydion morthwylion, hogi offer a rhuo ffwrneisi. Credai Gerallt mai’r môr ydoedd efallai, yn rhuthro i mewn dan y creigiau gwag gyda thrai a llanw.[[cite:cb12-gerald-barry]] Adroddwyd yr un rhyfeddod mewn pennill Lladin a argraffodd G. T. Clark: ynys ger Caerdydd, ‘a elwid gynt yn Barri’, lle clywai clust wrth hollt fach yn awr anadl megin, yn awr gân metel, yn awr dân ffwrnais.[[cite:cb12-clark-morgan]] Erbyn 1849 ni allai neb ddod o hyd i’r hollt mwyach.[[cite:cb12-lewis-barry]]",
        "## Teulu de Barri",
        "O’r ynys hon cymerodd teulu bonheddig o arfordir De Cymru, a oedd yn berchen ar yr ynys a’r tiroedd gerllaw, yr enw de Barri. Gerallt ei hun a ysgrifennodd hyn, ac roedd yn un ohonynt.[[cite:cb12-gerald-barry,cb12-lloyd-barri]] Safai castell y Barri ar y tir mawr, ar fryn isel uwchben y nant.[[cite:cb12-leland-barry]] Nododd Samuel Lewis fod olion gwan adeilad tebyg a dau hen gapel gyferbyn ag ef, ar ochr orllewinol yr ynys.[[cite:cb12-lewis-barry]]",
        "Cyn hir roedd gan y teulu gartref mwy yn y gorllewin. Daliai Odo o’r Barri Faenorbŷr yn Sir Benfro, a thua 1130 dilynwyd ef gan ei fab William. Mae Rhôl y Pib 1130 yn cofnodi ‘Willelmus filius Odonis de Barri’ yn talu am dir ei dad.[[cite:cb12-lloyd-barri]] Priododd William Angharad, merch Gerallt de Windsor, castellydd Penfro, a Nest, merch Rhys ap Tewdwr, Brenin Deheubarth.[[cite:cb12-lloyd-barri,cb12-gerald-intro]] Felly daeth gwaed brenhinoedd Deheubarth i dŷ de Barri.",
        "-> person-nest.html | Nest, merch Rhys ap Tewdwr",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, Brenin Deheubarth",
        "-> place-manorbier-castle.html | Castell Maenorbŷr, cartref y teulu yn y gorllewin",
        "## Gerallt Gymro",
        "Ganed eu mab Gerallt ym Maenorbŷr, yn 1146 neu 1147 mae’n debyg.[[cite:cb12-gerald-intro,cb12-lloyd-barri]] Fe’i magwyd, fel yr ysgrifennodd ei olygydd, yn nhraddodiadau Tŷ Dinefwr, a chlywodd yn blentyn hanesion ei hen daid Rhys ap Tewdwr a thywysogion y de.[[cite:cb12-gerald-intro]] Er mai o Normandi y daethai pobl ei dad, ‘gyda greddf gywir, galwodd Gerallt ei hun yn Gymro’.[[cite:cb12-gerald-intro]]",
        "Daeth Gerallt yn ysgolhaig, yn eglwyswr ac yn awdur, ac yn ei Hanes y Daith trwy Gymru cofnododd y daith a wnaeth o amgylch y wlad. Mae’n addas mai ei Hanes y Daith ei hun yw’r llyfr sy’n egluro enw’r Barri.[[cite:cb12-gerald-barry]] Bob tro yr arwyddai Gerallt ei hun yn de Barri, cariai enw’r ynys fach hon ym Môr Hafren.",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "-> event-geralds-journey.html | Taith Gerallt drwy Gymru, 1188",
        "## Barry yn Iwerddon",
        "Aeth brodyr Gerallt â’r enw ymhellach fyth. Ym Mai 1169 glaniodd Robert o’r Barri ym Mae Bannow, yn Swydd Wexford, gyda’r cyntaf o’r marchogion a groesodd o Gymru i Iwerddon, a chyfrifai Lloyd ef ymhlith ‘y blaenaf’ ohonynt. Cymerodd brawd arall, Philip, ran hefyd.[[cite:cb12-lloyd-barri]] Cafodd Clark fod llawer o’r marchogion a enillodd diroedd yn Iwerddon bryd hynny’n dod o Forgannwg, ac yn eu plith roedd yr enw Barry.[[cite:cb12-clark-morgan]] Ysgrifennodd Lewis i rai o’r teulu ymsefydlu yn Iwerddon a dod yn arglwyddi yno, a dywedid bod teulu Barry yn Iwerddon, fel teulu Gerallt, yn cael eu henw o’r ynys.[[cite:cb12-lewis-barry,cb12-gerald-barry]]",
        "## Gwlad o Gestyll Bach",
        "Un o lawer o gestyll bach Bro Morgannwg oedd y Barri. Daliai llawer o farchogion arglwyddi Morgannwg diroedd yn Nyfnaint, Dorset a Gwlad yr Haf hefyd, a rhestrodd Clark enwau’r teuluoedd marchogion hynny a geir ym Morgannwg: Barry, Bonville, Fleming, Sully a llawer mwy.[[cite:cb12-clark-morgan]] Roedd tŷ pob tirfeddiannwr, meddai, yn llythrennol yn gastell iddo yn y dyddiau hynny. O fewn chwe milltir i’r Barri, a hanner y cylch yn fôr, roedd deuddeg castell.[[cite:cb12-clark-morgan]] Y cestyll agosaf i’r gorllewin o Gaerdydd, nododd Clark, oedd Sili a’r Barri.[[cite:cb12-clark-pembs]]",
        "-> town-dinas-powys.html | Dinas Powys, cymydog yn y Fro",
        "## Y Porth",
        "Mae’r rhan fwyaf o’r castell sydd i’w weld heddiw yn ddiweddarach na’r teulu de Barri cyntaf. Yn nheyrnasiad Harri III, ysgrifennodd Clark, oes fawr codi cestyll yng Nghymru, adnewyddwyd llawer o amddiffynfeydd Morgannwg, ac i’r deyrnasiad honno neu deyrnasiad Edward I y perthyn pyrth gwych Castell-nedd a Llanfleiddan ‘ac un llai yn y Barri’.[[cite:cb12-clark-morgan]] Felly yn y drydedd ganrif ar ddeg cafodd y castell bach borth carreg iawn, arwydd bod ei arglwyddi’n dal i’w ystyried yn werth ei gadw’n gryf.",
        "Pan farchogodd Leland ar hyd yr arfordir daeth i Aberbarrey, lle cyfarfyddai’r nant fach â Hafren, tua milltir o aber Sili. Safai castell y Barri, meddai, tua chwarter milltir y tu hwnt i lan orllewinol y nant. ‘This castelle stondith on a litle hil, and most of it is in ruine.’[[cite:cb12-leland-barry]] Erbyn hynny roedd teulu de Barri wedi hen fynd. Ei arglwydd oedd Meistr St John o Swydd Bedford, a chyn hynny bu’n eiddo i Maurice St John, ewythr Syr John St John.[[cite:cb12-leland-barry]]",
        "## Yr Adfail",
        "Yn y canrifoedd wedi Leland aeth y castell yn ei flaen i ddadfeilio. Pan ysgrifennodd Samuel Lewis yn 1849, plwyf tawel o gant a phedwar o bobl (yn ôl cyfrifiad 1841) oedd y Barri, gydag eglwys fach Sant Nicolas a maenor yn eiddo i chwe mab Syr Samuel Romilly. ‘Yr unig gofeb o’r hen gastell a safai yma,’ ysgrifennodd, ‘yw ei borth, sy’n aros o hyd.’[[cite:cb12-lewis-barry]]",
        "Yna newidiodd popeth o’i gwmpas. Codwyd y doc mawr, a chysylltwyd yr ynys â’r tir mawr a’i gorchuddio â thai.[[cite:cb12-gerald-barry]] Cadwodd y dref a dyfodd yr enw a roddodd yr ynys i’r castell, ac a roddodd y castell i Gerallt.",
        "-> town-barry.html | Tref y Barri",
        "-> event-barry-docks-open.html | Agor Dociau’r Barri",
        "## Rhagor i’w Ddarllen",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "-> place-manorbier-castle.html | Castell Maenorbŷr",
        "-> town-barry.html | Y Barri",
        "-> person-nest.html | Nest",
    ])


# =====================================================================================================================
LONG["benton-castle"] = dict(
    en=[
        "Where the Cleddau rivers meet and run down to Milford Haven, the tide fills a long wooded channel called the Daugleddau. On a small point of land above it, half hidden by trees, stands Benton Castle: a round tower crowned with an eight-sided battlement, and a short curtain wall. Richard Fenton, sailing up the river in 1811, wrote that at a sudden bend ‘you are instantly enchanted by the view of Benton Castle’.[[cite:cb12-fenton-benton]] It is a small castle, built to keep watch over the upper waters of the haven.[[cite:cb12-rcahm-benton]]",
        "|| Stands | On a cliff above the Daugleddau, upper Milford Haven, in Burton parish[[cite:cb12-rcahm-benton]]",
        "|| Lords | The de la Roche family, in Fenton’s account[[cite:cb12-fenton-benton]]",
        "|| Plan | A small court with a round tower of three floors[[cite:cb12-rcahm-benton]]",
        "|| Later | Abandoned as a home, and restored by 1920[[cite:cb12-fenton-williamston,cb12-rcahm-benton]]",
        "## Above the Daugleddau",
        "The castle stands on the edge of a steep cliff. From it there is a fine view both ways: down the widening water towards the sea, and up the narrowing channel inland.[[cite:cb12-rcahm-benton]] The Royal Commission, which visited on 20 July 1920, called it ‘a small castle built to guard the pills and reaches of the upper waters of Milford Haven’. A pill is a small tidal creek, and the haven is full of them.[[cite:cb12-rcahm-benton]]",
        "Fenton thought Benton was a look-out castle for the harbour. Though it stood on much lower ground than Roch, he wrote, it had nearly as wide a view, above all towards the mountains.[[cite:cb12-fenton-benton]] Coming up the river again past Lawrenny, he saw it once more: ‘again Benton Castle presents itself, an object pleasing and picturesque viewed from any point’.[[cite:cb12-fenton-williamston]]",
        "-> town-milford-haven.html | Milford Haven",
        "## Rhos and the March of Pembroke",
        "Benton lies in Rhos, the land between the Cleddau and St Brides Bay. Early in the twelfth century Henry I settled Flemings here, the local chroniclers say in 1108, and the chief castle of Rhos was Haverfordwest, at the head of the Western Cleddau.[[cite:cb12-lloyd-rhos]] Pembroke was the first stone castle of the county; Carew, Haverfordwest, Manorbier and Cilgerran soon followed, and the Royal Commission placed Benton among the smaller stone castles that came after, with Narberth, Picton, Upton and Llawhaden.[[cite:cb12-rcahm-benton]] G. T. Clark, writing of the castles of the late twelfth century in Pembrokeshire, noted that ‘mention is also made of Benton Castle’.[[cite:cb12-clark-pembs]]",
        "-> town-haverfordwest.html | Haverfordwest, the chief castle of Rhos",
        "-> place-carew-castle.html | Carew Castle, further down the haven",
        "## The de la Roche Lords",
        "Fenton linked Benton with the family of de la Roche. The first of the name, Adam de Rupe, built Roch Castle, a square keep on a rugged rock above St Brides Bay, and founded the priory of Pill on Milford Haven.[[cite:cb12-clark-pembs,cb12-fenton-benton]] His family, Fenton wrote, ‘were men of the first distinction, of great possessions and power’, and their names appear as witnesses on every deed of importance.[[cite:cb12-fenton-benton]]",
        "Fenton believed that the care of Rhos was given to one of the family, and that Benton and Roch Castles marked the two ends of his charge, so that he lived in each by turns. An inquiry made in the reign of Edward IV showed that their lands ran nearly from one castle to the other, with the right to name the priests of all the churches between.[[cite:cb12-fenton-benton]] Fenton also found, beside the churchyard at Llangwm, an old ivy-covered house called the Castle-house. There is a de la Roche chapel in Llangwm church, and he thought the house was where the family made ready before they went in to worship, ‘as subservient to Benton Castle and its inhabitants’.[[cite:cb12-fenton-benton]]",
        "## Llywelyn Fawr on the Haven",
        "The waters below Benton saw the prince of Gwynedd himself. In the last days of August 1220 Llywelyn ab Iorwerth came south, destroyed the castles of Narberth and Wiston, set fire to the town of Haverfordwest and ravaged the cantref of Rhos. He made his quarters at the priory of Pill on Milford Haven, the house the de la Roches had founded, and from there he threatened Pembroke itself. The men of Pembroke bought peace by promising £100 to ‘the redoubtable lord of Gwynedd’, and Llywelyn went back to the north, having done great harm to the Earl Marshal.[[cite:cb12-lloyd-rhos]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## The Tower",
        "Benton is built on almost the same plan as Roch, though with fewer ornaments inside.[[cite:cb12-fenton-benton]] G. T. Clark described it in 1865, and the Royal Commission printed his words. There is a very small court of irregular shape. At its south-west corner rises a small round tower of three floors, crowned by an eight-sided battlement, probably added later, with one opening in each face.[[cite:cb12-rcahm-benton]]",
        "The walls are thick and the floors were of timber. There seem to have been no fireplaces, and no stair in the thickness of the wall, so each floor was probably reached by ladders and trap doors. The doorway has a pointed arch, with no sign of a portcullis. On the west side a square turret rises to the top of the tower and holds the garderobes of the two upper floors, with a shaft running down to the ditch. The lowest floor is lit by narrow loops, one of which covers the castle entrance; above are small paired windows.[[cite:cb12-rcahm-benton]]",
        "From the first floor a door opens east onto a short, low curtain wall nine feet thick, with a battlement and a walk behind it. Through it runs the main gateway, a narrow pointed arch with no gatehouse. At the east end of the curtain stood a second, smaller tower, now ruined, and from there the wall went round the court. Drawings of the eighteenth century show another building on the north side, and an arch there may have been a postern.[[cite:cb12-rcahm-benton]]",
        "Below the castle lay a small paddock, defended by an earthwork, where cattle could be kept safe in times of danger. In front of the entrance an outcrop of hard trap rock forms a natural breastwork, a barbican made by nature. From this very rock the geologist Sir Roderick Murchison named a rock of the district ‘Benton’.[[cite:cb12-rcahm-benton]]",
        "## The End of the de la Roches",
        "The male line of the family ended in the reign of Richard II. Thomas de la Roche died young, in the ninth year of that king, leaving two daughters. Elen married Edmund de Ferrers, Lord Ferrers of Chartley, and Elizabeth married Sir George Longueville, who soon sold lands so far from his home, and the estate was broken up among many buyers.[[cite:cb12-fenton-benton]] Fenton traced the line back from Thomas through John, Robert, William, Thomas and John to Adam, the founder of Pill Priory.[[cite:cb12-fenton-benton]]",
        "## A House Left Behind",
        "In time the little castle was no longer wanted as a home. Fenton thought the nearby house at Williamston had grown up because Benton Castle was abandoned, ‘from a thorough change in the state of the country and the modes of life’. In Queen Elizabeth’s time the land behind it, running down to the haven, was a park with deer.[[cite:cb12-fenton-williamston]] For a long time Benton stood as an ivy-covered ruin, and by 1865 even the coping of its eight-sided battlement had almost gone.[[cite:cb12-rcahm-benton]]",
        "## Restored",
        "In the end the castle was given new life. By the time the Royal Commission came in 1920, the walls had been stripped of ivy and carefully restored.[[cite:cb12-rcahm-benton]] Near the castle the Commission also looked at the ‘Benton Avenue’, a line of standing stones that Sir Gardner Wilkinson had called one of the largest in the kingdom. A farmer told the Pembrokeshire antiquaries in 1897 that the stones had been set up by the mother of Sir John Scourfield, and the Commission judged that the avenue was almost certainly modern.[[cite:cb12-rcahm-benton]]",
        "Benton can still be seen from the water, rising out of the trees just as Fenton saw it. ‘Nothing can exceed the beauty of this object,’ he wrote, ‘looked at from either side, rising through tangled growth clothing the sides and summit of the ridge the castle stands on.’[[cite:cb12-fenton-benton]]",
        "## More to Read",
        "-> town-haverfordwest.html | Haverfordwest",
        "-> place-carew-castle.html | Carew Castle",
        "-> place-manorbier-castle.html | Manorbier Castle",
        "-> town-milford-haven.html | Milford Haven",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
    ],
    cy=[
        "Lle mae afonydd Cleddau’n cwrdd ac yn rhedeg i lawr i Aberdaugleddau, mae’r llanw’n llenwi sianel hir goediog o’r enw Daugleddau. Ar bwynt bach o dir uwch ei phen, wedi’i hanner guddio gan goed, saif Castell Benton: tŵr crwn â murfylchau wythochrog ar ei ben, a llenfur byr. Ysgrifennodd Richard Fenton, wrth hwylio i fyny’r afon yn 1811, ei fod, wrth dro sydyn, ‘wedi’i swyno ar unwaith gan olwg Castell Benton’.[[cite:cb12-fenton-benton]] Castell bach ydyw, a godwyd i wylio dyfroedd uchaf yr aber.[[cite:cb12-rcahm-benton]]",
        "|| Saif | Ar glogwyn uwchben Daugleddau, rhan uchaf Aberdaugleddau, ym mhlwyf Burton[[cite:cb12-rcahm-benton]]",
        "|| Arglwyddi | Teulu de la Roche, yn ôl Fenton[[cite:cb12-fenton-benton]]",
        "|| Cynllun | Cwrt bach gyda thŵr crwn o dri llawr[[cite:cb12-rcahm-benton]]",
        "|| Wedyn | Wedi’i adael fel cartref, a’i adfer erbyn 1920[[cite:cb12-fenton-williamston,cb12-rcahm-benton]]",
        "## Uwchben Daugleddau",
        "Saif y castell ar ymyl clogwyn serth. Ohono mae golygfa dda i’r ddau gyfeiriad: i lawr y dŵr sy’n lledu tua’r môr, ac i fyny’r sianel sy’n culhau tua’r tir.[[cite:cb12-rcahm-benton]] Galwodd y Comisiwn Brenhinol, a ymwelodd ar 20 Gorffennaf 1920, ef yn ‘gastell bach a godwyd i warchod cilfachau a darnau dyfroedd uchaf Aberdaugleddau’. Cilfach lanw fach yw pill, ac mae’r aber yn llawn ohonynt.[[cite:cb12-rcahm-benton]]",
        "Credai Fenton mai castell gwylio dros yr harbwr oedd Benton. Er ei fod ar dir llawer is na’r Garn, meddai, roedd ganddo olygfa bron cyn lleted, yn enwedig tua’r mynyddoedd.[[cite:cb12-fenton-benton]] Wrth ddod i fyny’r afon eto heibio i Lawrenni, gwelodd ef unwaith eto: ‘eto mae Castell Benton yn ymddangos, yn hyfryd a darluniadwy o bob man’.[[cite:cb12-fenton-williamston]]",
        "-> town-milford-haven.html | Aberdaugleddau",
        "## Rhos a Mers Penfro",
        "Saif Benton yn Rhos, y wlad rhwng Cleddau a Bae Sain Ffraid. Yn gynnar yn y ddeuddegfed ganrif gosododd Harri I Fflemiaid yma, yn 1108 yn ôl y croniclwyr lleol, a phrif gastell Rhos oedd Hwlffordd, ym mhen Cleddau Wen.[[cite:cb12-lloyd-rhos]] Penfro oedd castell carreg cyntaf y sir; dilynodd Caeriw, Hwlffordd, Maenorbŷr a Chilgerran yn fuan, a gosododd y Comisiwn Brenhinol Benton ymhlith y cestyll carreg llai a ddaeth wedyn, gydag Arberth, Picton, Upton a Llawhaden.[[cite:cb12-rcahm-benton]] Wrth ysgrifennu am gestyll diwedd y ddeuddegfed ganrif yn Sir Benfro, nododd G. T. Clark fod ‘sôn hefyd am Gastell Benton’.[[cite:cb12-clark-pembs]]",
        "-> town-haverfordwest.html | Hwlffordd, prif gastell Rhos",
        "-> place-carew-castle.html | Castell Caeriw, ymhellach i lawr yr aber",
        "## Arglwyddi de la Roche",
        "Cysylltai Fenton Benton â theulu de la Roche. Cododd y cyntaf o’r enw, Adam de Rupe, Gastell y Garn, gorthwr sgwâr ar graig arw uwchben Bae Sain Ffraid, a sefydlu priordy Pill ar Aberdaugleddau.[[cite:cb12-clark-pembs,cb12-fenton-benton]] Roedd ei deulu, ysgrifennodd Fenton, ‘yn wŷr o’r bri uchaf, o eiddo a grym mawr’, ac mae eu henwau i’w gweld yn dystion ar bob gweithred o bwys.[[cite:cb12-fenton-benton]]",
        "Credai Fenton i ofal Rhos gael ei roi i un o’r teulu, ac mai cestyll Benton a’r Garn oedd dau ben ei ofal, fel y byddai’n byw ym mhob un yn ei dro. Dangosodd ymchwiliad yn nheyrnasiad Edward IV fod eu tiroedd yn ymestyn bron o’r naill gastell i’r llall, gyda’r hawl i enwi offeiriaid yr holl eglwysi rhyngddynt.[[cite:cb12-fenton-benton]] Cafodd Fenton hefyd, wrth fynwent Llangwm, hen dŷ dan iorwg o’r enw Tŷ’r Castell. Mae capel de la Roche yn eglwys Llangwm, a chredai mai yn y tŷ y paratoai’r teulu cyn mynd i mewn i addoli, ‘yn gwasanaethu Castell Benton a’i drigolion’.[[cite:cb12-fenton-benton]]",
        "## Llywelyn Fawr ar yr Aber",
        "Gwelodd y dyfroedd islaw Benton dywysog Gwynedd ei hun. Yn nyddiau olaf Awst 1220 daeth Llywelyn ab Iorwerth tua’r de, dinistrio cestyll Arberth a Chas-wis, rhoi tref Hwlffordd ar dân ac anrheithio cantref Rhos. Gwnaeth ei wersyll ym mhriordy Pill ar Aberdaugleddau, y tŷ a sefydlodd teulu de la Roche, ac oddi yno bygythiodd Benfro ei hun. Prynodd gwŷr Penfro heddwch drwy addo £100 i ‘arglwydd arswydus Gwynedd’, ac aeth Llywelyn yn ôl i’r gogledd, wedi gwneud niwed mawr i’r Iarll Marsial.[[cite:cb12-lloyd-rhos]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Y Tŵr",
        "Codwyd Benton bron ar yr un cynllun â’r Garn, ond gyda llai o addurn oddi mewn.[[cite:cb12-fenton-benton]] Disgrifiodd G. T. Clark ef yn 1865, ac argraffodd y Comisiwn Brenhinol ei eiriau. Mae cwrt bach iawn o siâp afreolaidd. Yn ei gornel de-orllewinol cyfyd tŵr crwn bach o dri llawr, â murfylchau wythochrog ar ei ben, a ychwanegwyd yn ddiweddarach mae’n debyg, gydag un agen ym mhob wyneb.[[cite:cb12-rcahm-benton]]",
        "Mae’r muriau’n drwchus a’r lloriau o bren oeddent. Ymddengys nad oedd lle tân, na grisiau yn nhrwch y mur, felly ceid mynd i bob llawr ar ysgolion a thrwy ddrysau trap mae’n debyg. Mae bwa pigfain i’r drws, heb ôl porthcwlis. Ar yr ochr orllewinol cyfyd tyred sgwâr i ben y tŵr, sy’n dal tai bach y ddau lawr uchaf, gyda siafft yn rhedeg i lawr i’r ffos. Goleuir y llawr isaf gan saethdyllau cul, ac mae un ohonynt yn gwylio mynedfa’r castell; uwchben mae ffenestri bach mewn parau.[[cite:cb12-rcahm-benton]]",
        "O’r llawr cyntaf mae drws yn agor tua’r dwyrain i lenfur byr isel naw troedfedd o drwch, gyda murfylchau a rhodfa y tu ôl iddynt. Trwyddo rhed y prif borth, bwa pigfain cul heb borthdy. Ym mhen dwyreiniol y llenfur safai ail dŵr llai, sydd bellach yn adfail, ac oddi yno âi’r mur o amgylch y cwrt. Mae lluniau o’r ddeunawfed ganrif yn dangos adeilad arall ar yr ochr ogleddol, ac efallai mai porth cefn oedd bwa yno.[[cite:cb12-rcahm-benton]]",
        "Islaw’r castell roedd padog bach, wedi’i amddiffyn gan wrthglawdd, lle gellid cadw gwartheg yn ddiogel ar adegau o berygl. O flaen y fynedfa mae brigiad o graig trap galed yn ffurfio gwrthglawdd naturiol, barbican a wnaed gan natur. O’r union graig hon yr enwodd y daearegwr Syr Roderick Murchison graig o’r ardal yn ‘Benton’.[[cite:cb12-rcahm-benton]]",
        "## Diwedd Teulu de la Roche",
        "Daeth llinach wrywaidd y teulu i ben yn nheyrnasiad Rhisiart II. Bu farw Thomas de la Roche yn ifanc, yn nawfed flwyddyn y brenin hwnnw, gan adael dwy ferch. Priododd Elen Edmund de Ferrers, Arglwydd Ferrers o Chartley, a phriododd Elizabeth Syr George Longueville, a werthodd yn fuan diroedd mor bell o’i gartref, a chwalwyd yr ystad rhwng llawer o brynwyr.[[cite:cb12-fenton-benton]] Olrheiniodd Fenton y llinach yn ôl o Thomas drwy John, Robert, William, Thomas a John i Adam, sylfaenydd Priordy Pill.[[cite:cb12-fenton-benton]]",
        "## Tŷ a Adawyd",
        "Ymhen amser nid oedd eisiau’r castell bach fel cartref mwyach. Credai Fenton i’r tŷ gerllaw yn Williamston dyfu am fod Castell Benton wedi’i adael, ‘oherwydd newid llwyr yng nghyflwr y wlad a’r ffordd o fyw’. Yn oes y Frenhines Elisabeth roedd y tir y tu ôl iddo, yn rhedeg i lawr i’r aber, yn barc â cheirw.[[cite:cb12-fenton-williamston]] Am amser hir safai Benton yn adfail dan iorwg, ac erbyn 1865 roedd hyd yn oed copin ei furfylchau wythochrog bron wedi mynd.[[cite:cb12-rcahm-benton]]",
        "## Ei Adfer",
        "Yn y diwedd cafodd y castell fywyd newydd. Erbyn i’r Comisiwn Brenhinol ddod yn 1920, roedd yr iorwg wedi’i dynnu oddi ar y muriau a’r rheini wedi’u hadfer yn ofalus.[[cite:cb12-rcahm-benton]] Ger y castell edrychodd y Comisiwn hefyd ar ‘Rodfa Benton’, rhes o feini hirion a alwodd Syr Gardner Wilkinson yn un o’r mwyaf yn y deyrnas. Dywedodd ffermwr wrth hynafiaethwyr Sir Benfro yn 1897 mai mam Syr John Scourfield a osododd y meini, a barnodd y Comisiwn fod y rhodfa bron yn sicr yn fodern.[[cite:cb12-rcahm-benton]]",
        "Gellir gweld Benton o’r dŵr o hyd, yn codi o’r coed yn union fel y gwelodd Fenton ef. ‘Ni all dim ragori ar harddwch y gwrthrych hwn,’ ysgrifennodd, ‘o edrych arno o’r naill ochr neu’r llall, yn codi drwy’r tyfiant clymog sy’n gwisgo ochrau a chopa’r grib y saif y castell arni.’[[cite:cb12-fenton-benton]]",
        "## Rhagor i’w Ddarllen",
        "-> town-haverfordwest.html | Hwlffordd",
        "-> place-carew-castle.html | Castell Caeriw",
        "-> place-manorbier-castle.html | Castell Maenorbŷr",
        "-> town-milford-haven.html | Aberdaugleddau",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
    ])
