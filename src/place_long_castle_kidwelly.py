"""Castell Cydweli: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute page, with more
pages on its sieges, builders and people). Same format as src/place_long.py; the place id is "kidwelly" (places3.py),
so the page is place-kidwelly.html. The town has its own page, town-kidwelly.html, and the tinplate works theirs,
place-kidwelly-tinplate.html; both are linked below and left alone.

The set: this page; Gwenllian (person-gwenllian.html, src/person_long_castle_kidwelly.py); the battle of Maes Gwenllian
and Glyndwr's siege of 1403 (battle-maes-gwenllian.html, battle-kidwelly.html, src/battle_long_castle_kidwelly.py); and
the great revolt of 1136-1137 (event-gwenllian-and-the-great-revolt.html, src/event_long_castle_kidwelly.py).

The new sources for the whole set (prefix kw-) are kept here. Each was opened and read on 23 November 2026: Cadw's
listed-building report 11876 and visitor page, Clark's Mediaeval Military Architecture (1884), J. E. Lloyd's History of
Wales (1911), Brut y Tywysogion and the History of Gruffudd ap Cynan (the site's own library copies), Gerald of Wales's
Itinerary (Colt Hoare's translation, Everyman), Wylie's History of England under Henry the Fourth (1884) and Lewis's
Topographical Dictionary of Wales (1849). The older keys (g04-, g70-, lp-, b3f-, b3h-, ...) stay where they were.
Left out for want of a source that could be opened: the date and makers of the Gwenllian memorial at the castle, and
anything on Henry Dwn beyond what Wylie, Bradley, Evans and the Owain Glyndwr Society say.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_HW, _HW_CY = "https://historyofwales.cymru/en/library/", "https://historyofwales.cymru/cy/llyfrgell/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


def _lib(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, page):
    CITES[key] = dict(short=(short_en, short_cy), t=title, by=(by_en, by_cy), note=(note_en, note_cy),
                      url=_HW + page, url_cy=_HW_CY + page, lang="en")


# ---------------------------------------------------------------- Cadw
_s("kw-cadw-lb", "Cadw, listed building 11876", "Cadw, adeilad rhestredig 11876",
   "Kidwelly Castle: full report for listed buildings", "Cadw", "Cadw",
   "Grade I, ‘one of the finest castles in Wales’, on a bluff above the west bank of the Gwendraeth Fach. Founded about "
   "1106 by Bishop Roger of Salisbury; Maurice de Londres was lord at the time of the Lady Gwenllian’s rising in 1136; "
   "control passed back to the Welsh under the Lord Rhys about 1159, and Rhys is said to have built a castle here in "
   "1190; in Norman hands by 1201, retaken by Rhys Gryg in 1215 and by Llywelyn the Great in 1231; Norman control was "
   "re-established by 1244, when the de Londres heiress Hawise (d. 1274) married Patrick de Chaworth (d. 1258); Pain de "
   "Chaworth (d. 1279) rebuilt the inner ward after his return from the Eighth Crusade in 1273; it passed in 1283 to an "
   "infant heiress, betrothed in 1291 to Henry, son of Edmund of Lancaster, Edward I’s brother; under Henry (d. 1345) and "
   "his son Henry, first Duke of Lancaster (d. 1361) it was probably completed; under royal control from 1399; besieged in "
   "1403 by Henry Dwnn in the Glyndŵr rising; granted to Sir Rhys ap Thomas after 1485, back to the Crown in 1531; in "
   "decay by the early 1600s; owned by the Vaughans of Golden Grove from 1630 until 1927, when the Earl of Cawdor gave it "
   "to the state; excavated 1930–1 by Sir Cyril Fox and C. A. R. Radford. First a semicircular ringwork; the square stone "
   "inner ward with four round corner towers built in the 1270s; a hall on the east side about 1298, and the chapel "
   "projecting from the south-east tower possibly of the same date; in the early 1300s outer walls with four towers and "
   "a small north gatehouse replaced the palisade, and the inner towers were raised; the great south gatehouse was begun "
   "in the earlier 1300s, not finished when damaged in 1403, and finished in 1422; domestic additions about 1485–1525, "
   "among them a kitchen of about 1500 and two great gabled ranges in the outer ward. Built of millstone grit boulders "
   "with sandstone and some Sutton limestone; the south-west tower has a domed vault.",
   "Gradd I, ‘un o gestyll gorau Cymru’, ar glogwyn uwchben glan orllewinol y Wendraeth Fach. Fe’i sefydlwyd tua 1106 "
   "gan yr Esgob Roger o Gaersallog; Maurice de Londres oedd yr arglwydd adeg gwrthryfel yr Arglwyddes Gwenllian yn "
   "1136; aeth yn ôl i’r Cymry dan yr Arglwydd Rhys tua 1159, a dywedir i Rhys godi castell yma yn 1190; yn nwylo’r "
   "Normaniaid erbyn 1201, adenillwyd gan Rhys Gryg yn 1215 a chan Lywelyn Fawr yn 1231; adferwyd rheolaeth y Normaniaid "
   "erbyn 1244, pan briododd Hawise, aeres de Londres (bu farw 1274), â Patrick de Chaworth (bu farw 1258); ailgododd "
   "Pain de Chaworth (bu farw 1279) y ward fewnol wedi iddo ddychwelyd o’r Wythfed Groesgad yn 1273; aeth yn 1283 i aeres "
   "fach, a ddyweddïwyd yn 1291 â Harri, mab Edmund o Gaerhirfryn, brawd Edward I; dan Harri (bu farw 1345) a’i fab Harri, "
   "Dug cyntaf Caerhirfryn (bu farw 1361) fe’i gorffennwyd yn ôl pob tebyg; dan reolaeth y Goron o 1399; gwarchaewyd arno "
   "yn 1403 gan Henry Dwnn yng ngwrthryfel Glyndŵr; rhoddwyd i Syr Rhys ap Thomas wedi 1485, ac yn ôl i’r Goron yn 1531; "
   "yn adfeilio erbyn dechrau’r 1600au; yn eiddo i Fychaniaid y Gelli Aur o 1630 hyd 1927, pan roddodd Iarll Cawdor ef i’r "
   "wladwriaeth; cloddiwyd 1930–1 gan Syr Cyril Fox a C. A. R. Radford. Cylchwaith hanner cylch i ddechrau; codwyd y ward "
   "fewnol sgwâr o gerrig â phedwar tŵr crwn ar y conglau yn y 1270au; neuadd ar yr ochr ddwyreiniol tua 1298, a’r capel "
   "sy’n ymestyn o’r tŵr de-ddwyreiniol efallai o’r un cyfnod; ar ddechrau’r 1300au daeth muriau allanol â phedwar tŵr a "
   "phorthdy bach gogleddol yn lle’r palis, a chodwyd y tyrau mewnol yn uwch; dechreuwyd y porthdy deheuol mawr yn gynnar "
   "yn y 1300au, nid oedd wedi’i orffen pan ddifrodwyd ef yn 1403, a gorffennwyd ef yn 1422; ychwanegiadau byw tua "
   "1485–1525, yn eu plith gegin o tua 1500 a dwy res fawr dalcennog yn y ward allanol. Wedi’i godi o glogfeini grut melin "
   "gyda thywodfaen a pheth calchfaen Sutton; mae gan y tŵr de-orllewinol nenfwd cromennog.",
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11876")

_s("kw-cadw-visit", "Cadw, Kidwelly Castle", "Cadw, Castell Cydweli", "Kidwelly Castle: opening times, prices and visitor information",
   "Cadw, Places to visit (read November 2026)", "Cadw, Lleoedd i ymweld â nhw (darllenwyd Tachwedd 2026)",
   "Open 9.30am–5pm from March to June and in September and October, 9.30am–6pm in July and August, 10am–4pm from "
   "November to February, last entry 30 minutes before closing, closed 24–26 December and 1 January; postcode SA17 5BQ; "
   "an exhibition inside the monument, a gift shop and guidebook, a car park; visitors follow a one-way system on the wall "
   "walks, and the main tower leads to an open viewpoint on its curved roof; to attack it you first had to take the great "
   "gatehouse with its drawbridge and portcullis, and then faced the four towers of the inner ward.",
   "Ar agor 9.30yb–5yh o fis Mawrth hyd fis Mehefin ac ym mis Medi a mis Hydref, 9.30yb–6yh ym mis Gorffennaf a mis Awst, "
   "10yb–4yh o fis Tachwedd hyd fis Chwefror, y mynediad olaf 30 munud cyn cau, ar gau 24–26 Rhagfyr ac 1 Ionawr; cod "
   "post SA17 5BQ; arddangosfa y tu mewn i’r heneb, siop a llawlyfr, maes parcio; mae ymwelwyr yn dilyn system unffordd ar "
   "rodfeydd y muriau, ac mae’r prif dŵr yn arwain at olygfan agored ar ei do crwn; i ymosod arno roedd rhaid yn gyntaf "
   "gipio’r porthdy mawr â’i bont godi a’i borthcwlis, ac yna wynebu pedwar tŵr y ward fewnol.",
   "https://cadw.gov.wales/visit/places-to-visit/kidwelly-castle")

# ---------------------------------------------------------------- Clark, Mediaeval Military Architecture (1884)
_CL = _AO + "mediaevalmilitar02clar"
_CLBY = ("G. T. Clark, Mediaeval Military Architecture in England, vol. II (Wyman, 1884); Internet Archive",
         "G. T. Clark, Mediaeval Military Architecture in England, cyf. II (Wyman, 1884); Internet Archive")
_s("kw-clark-site", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Kidwelly Castle, Caermarthenshire (pp. 153–155)", *_CLBY,
   "The castle and town stand on either bank of the Gwendraeth Fach, the castle 80 to 100 feet above the river on the "
   "steep, rocky right bank, so that it ‘protects and overawes’ the town and priory below; a weir and leat take water to "
   "the mill between castle and bridge; Kidwelly is eleven miles from the tower of Llwchwr, five from Llansteffan, nine "
   "from Carmarthen, thirteen from Dryslwyn and eighteen from Dinefwr; Cydweli is one of the three commotes of Eginog; the "
   "lordship reaches from the Llwchwr to the Tywi, and its courts are held in the castle; it is a castle of the "
   "Edwardian or concentric type, ‘slightly modified from the perfect examples of Beaumaris and Caerphilly’; nearly a "
   "semicircle in plan, the curve formed by the main ditch and the chord by the cliff and river, covering about three "
   "acres.",
   "Saif y castell a’r dref ar ddwy lan y Wendraeth Fach, y castell 80 i 100 troedfedd uwchben yr afon ar y lan dde serth "
   "a chreigiog, fel ei fod yn ‘diogelu ac yn arswydo’ y dref a’r priordy islaw; mae cored a ffrwd yn mynd â dŵr i’r "
   "felin rhwng y castell a’r bont; mae Cydweli un filltir ar ddeg o dŵr Llwchwr, pump o Lansteffan, naw o Gaerfyrddin, "
   "tair ar ddeg o Ddryslwyn a deunaw o Ddinefwr; Cydweli yw un o dri chwmwd Eginog; mae’r arglwyddiaeth yn ymestyn o’r "
   "Llwchwr i’r Tywi, a chynhelir ei llysoedd yn y castell; castell o’r math Edwardaidd neu gonsentrig ydyw, ‘wedi’i "
   "addasu ychydig o enghreifftiau perffaith Biwmares a Chaerffili’; bron yn hanner cylch, y ffos fawr yn ffurfio’r tro "
   "a’r clogwyn a’r afon yn ffurfio’r cord, tua thair erw.",
   _CL)
_s("kw-clark-inner", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Kidwelly Castle, Caermarthenshire: the inner ward (pp. 155–157)", *_CLBY,
   "Four drum towers, all of one date and nearly one pattern, 30 feet across with walls 9 feet thick and 44 feet high, "
   "each with a stair turret rising to 53 feet; the curtains enclose a quadrangle 80 yards square; the chapel tower "
   "projects down the steep, its outer face 56 feet high and its inner only 20, the chapel on the rampart level with a "
   "clerestory of nine long, narrow trefoiled windows, a piscina and a vestry; the hall, 60 feet by 25, with a retiring "
   "room, filled the east side; the kitchen in the south-west corner had a large fireplace at each end and a narrow door "
   "within a wider arch, with buttery hatches beside it.",
   "Pedwar tŵr crwn, i gyd o’r un cyfnod a bron o’r un patrwm, 30 troedfedd ar draws â muriau 9 troedfedd o drwch a 44 "
   "troedfedd o uchder, pob un â thyred grisiau’n codi i 53 troedfedd; mae’r llenfuriau’n amgáu sgwâr 80 llath; mae tŵr y "
   "capel yn ymestyn i lawr y llethr, ei wyneb allanol yn 56 troedfedd o uchder a’r mewnol yn ddim ond 20, a’r capel ar "
   "lefel y rhagfur â chlerestori o naw ffenestr hir, gul, deirdalennog, piscina a festri; llanwai’r neuadd, 60 troedfedd "
   "wrth 25, ag ystafell encilio, yr ochr ddwyreiniol; roedd gan y gegin yn y gongl dde-orllewinol le tân mawr ym mhob pen "
   "a drws cul o fewn bwa lletach, â ffenestri gweini wrth ei ochr.",
   _CL)
_s("kw-clark-gate", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Kidwelly Castle, Caermarthenshire: the great gatehouse and outer ward (pp. 157–160)", *_CLBY,
   "‘The great gatehouse is a fine pile of building’, 80 feet broad, 50 deep and 62 high, its gateway flanked by two "
   "round towers with a bold machicolation above; a watch-tower at its north-west angle, known as Pigin Tower (Pigwn, "
   "beacon), rises 93 feet above the court and commands a wide view over sea and land; portcullis grooves at each end of "
   "the passage and gates opening inwards, so that it could be held from either side; guard chambers and dungeons below, "
   "a stateroom 40 feet by 17 with two large windows and a fireplace on the first floor, a vaulted kitchen, and rooms for "
   "‘persons of condition’ above; the drawbridge fell on a pier joined to a small round barbican; the outer curtain is "
   "330 feet long and curved, with three half-round mural towers, the middle one fallen into the ditch; the main ditch is "
   "about 30 feet broad; the castle has been dismantled but none of its towers or walls blown up.",
   "‘Mae’r porthdy mawr yn adeilad gwych’, 80 troedfedd o led, 50 o ddyfnder a 62 o uchder, a’i borth rhwng dau dŵr crwn "
   "â pheirianwaith tywallt amlwg uwchben; mae tŵr gwylio yn ei gongl ogledd-orllewinol, a elwir Tŵr Pigin (Pigwn), yn "
   "codi 93 troedfedd uwchben y cwrt ac yn edrych dros fôr a thir; rhigolau porthcwlis ym mhob pen i’r rhodfa a’r pyrth "
   "yn agor i mewn, fel y gellid ei ddal o’r naill ochr; siambrau gwylwyr a dwnsiynau islaw, ystafell fawr 40 troedfedd "
   "wrth 17 â dwy ffenestr fawr a lle tân ar y llawr cyntaf, cegin gromennog, ac ystafelloedd i ‘bobl o fri’ uwchben; "
   "disgynnai’r bont godi ar biler ynghlwm wrth farbican crwn bach; mae’r llenfur allanol yn 330 troedfedd o hyd ac yn "
   "grwm, â thri thŵr hanner crwn, a’r un canol wedi syrthio i’r ffos; mae’r brif ffos tua 30 troedfedd o led; datgymalwyd "
   "y castell ond ni chwythwyd yr un o’i dyrau na’i furiau.",
   _CL)
_s("kw-clark-date", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Kidwelly Castle, Caermarthenshire: dates and history (pp. 161–162)", *_CLBY,
   "Nothing can safely be called Norman work; the plan seems of one date, of Henry III or early Edward I, the towers and "
   "curtains of the inner ward about 1260–80, the hall a little later, the outer walls a little later still; the great "
   "gatehouse early Perpendicular, and Pigin Tower a later addition; Maurice de Londres had a park at Kidwelly; from the "
   "family of de Londres Kidwelly passed by an heiress to the Chaworths, whose heiress married Henry of Lancaster, "
   "grandson of Henry III; his son and grandson held the castle until their line ended in a daughter who married John of "
   "Gaunt and was the mother of Henry IV, ‘since which time the estates of the Duchy of Lancaster, including Kidwelly, "
   "have remained in the Crown’; now in the hands of the Earl of Cawdor.",
   "Ni ellir galw dim yn waith Normanaidd yn sicr; ymddengys fod y cynllun o’r un cyfnod, adeg Harri III neu ddechrau "
   "teyrnasiad Edward I, tyrau a llenfuriau’r ward fewnol tua 1260–80, y neuadd ychydig yn ddiweddarach, a’r muriau "
   "allanol yn ddiweddarach eto; y porthdy mawr yn Berpendicwlar cynnar, a Thŵr Pigin yn ychwanegiad diweddarach; roedd gan "
   "Maurice de Londres barc yng Nghydweli; o deulu de Londres aeth Cydweli drwy aeres i’r Chaworthiaid, a’u haeres hwythau "
   "a briododd Harri o Gaerhirfryn, ŵyr Harri III; daliodd ei fab a’i ŵyr y castell nes i’w llinach ddod i ben mewn merch "
   "a briododd John o Gaunt ac a oedd yn fam i Harri IV, ‘ac ers hynny mae ystadau Dugiaeth Caerhirfryn, gan gynnwys "
   "Cydweli, wedi aros yn eiddo’r Goron’; bellach yn nwylo Iarll Cawdor.",
   _CL)

# ---------------------------------------------------------------- Lloyd, History of Wales (1911), vol. II
_LL = _AO + "historyofwalesfr02lloyuoft"
_LLBY = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II (Longmans, 1911); "
         "Internet Archive",
         "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. II (Longmans, 1911); "
         "Internet Archive")
_s("kw-lloyd-1106", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, pp. 429–431", *_LLBY,
   "After the death of Hywel ap Gronw in 1106 the commote of Cydweli was given by the king to his minister Bishop Roger "
   "of Salisbury, justiciar of the realm, who built a castle where the Lesser Gwendraeth falls into the sea, guarding the "
   "road to Carmarthen; around it grew the borough of Kidwelly, with Norman, English and Flemish burgesses, who before "
   "1115 had their own church of St Mary; towards the end of Henry I’s reign the lordship passed to Maurice of London, "
   "whose family were settled at Ogmore in Glamorgan; Kidwelly Priory was founded before 1115 by the builder of the "
   "castle, Bishop Roger, as a cell of Sherborne.",
   "Wedi marw Hywel ap Goronwy yn 1106 rhoddodd y brenin gwmwd Cydweli i’w weinidog yr Esgob Roger o Gaersallog, "
   "ustus y deyrnas, a gododd gastell lle mae’r Wendraeth Fach yn llifo i’r môr, yn gwarchod y ffordd i Gaerfyrddin; o’i "
   "gwmpas tyfodd bwrdeistref Cydweli, â bwrdeisiaid Normanaidd, Seisnig a Fflemaidd, a oedd cyn 1115 â’u heglwys eu hunain, "
   "y Santes Fair; tua diwedd teyrnasiad Harri I aeth yr arglwyddiaeth i Maurice o Lundain, yr oedd ei deulu wedi ymsefydlu "
   "yn Ogwr ym Morgannwg; sefydlwyd Priordy Cydweli cyn 1115 gan adeiladydd y castell, yr Esgob Roger, yn gell i Sherborne.",
   _LL)
_s("kw-lloyd-revolt", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, pp. 472–476", *_LLBY,
   "The Llanbadarn chronicler hails Owain and Cadwaladr as ‘two bold lions, virtuous, fearless and wise, who guard the "
   "churches and their indwellers, defend the poor and overcome their enemies’; after Crug Mawr the castle of Cardigan "
   "alone held out, sheltering Richard fitz Gilbert’s widow, whom Miles of Gloucester brought out to England; Stephen "
   "sent Baldwin, Richard’s brother, with light-armed knights and 500 bowmen, but he got no further than Brecon, where he "
   "heard that the Welsh had made the mountain roads impassable with felled trees, and went back to England; Stephen gave "
   "up sending expeditions; in 1137 Gruffudd ap Rhys swept across Rhos and very soon afterwards died, ‘cut off in the "
   "flower of life’, while the sons of Gwenllian, Maredudd and Rhys, were still children (Maredudd was in his twenty-fifth year when he died in 1155, so born in 1130 or 1131, and Rhys was younger); Owain and Cadwaladr came a "
   "third time and took Ystrad Meurig, ‘Stephen’s Castle’ (perhaps Lampeter) and Humphrey’s Castle, and then Carmarthen; "
   "in 1138 they brought a fleet of fifteen Danish ships into the Teifi against Cardigan, and Ceredigion was divided "
   "between Cadwaladr in the north and Hywel ab Owain in the south.",
   "Mae croniclydd Llanbadarn yn cyfarch Owain a Chadwaladr fel ‘dau lew glew, rhinweddol, di-ofn a doeth, sy’n gwarchod "
   "yr eglwysi a’u trigolion, yn amddiffyn y tlawd ac yn trechu eu gelynion’; wedi Crug Mawr dim ond castell Aberteifi a "
   "ddaliodd, yn lloches i weddw Richard fitz Gilbert, a ddygwyd i Loegr gan Miles o Gaerloyw; anfonodd Steffan Baldwin, "
   "brawd Richard, gyda marchogion ysgafn a 500 o wŷr bwa, ond nid aeth ymhellach nag Aberhonddu, lle clywodd fod y "
   "Cymry wedi cau ffyrdd y mynydd â choed wedi’u cwympo, a throdd yn ôl i Loegr; rhoddodd Steffan y gorau i anfon "
   "byddinoedd; yn 1137 ysgubodd Gruffudd ap Rhys drwy Rhos a bu farw yn fuan wedyn, ‘yn ei anterth’, a meibion "
   "Gwenllian, Maredudd a Rhys, yn blant o hyd (roedd Maredudd yn ei bumed flwyddyn ar hugain pan fu farw yn 1155, felly fe’i ganed yn 1130 neu 1131, ac roedd Rhys yn iau); daeth Owain a Chadwaladr y drydedd waith a chipio Ystrad Meurig, ‘Castell "
   "Steffan’ (Llanbedr Pont Steffan efallai) a Chastell Hwmffre, ac yna Gaerfyrddin; yn 1138 daethant â llynges o bymtheg "
   "llong o Ddenmarc i’r Teifi yn erbyn Aberteifi, a rhannwyd Ceredigion rhwng Cadwaladr yn y gogledd a Hywel ab Owain yn "
   "y de.",
   _LL)
_s("kw-lloyd-1136n", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, p. 470, notes 31–33", *_LLBY,
   "Lloyd’s sources for the battle of Gower are the continuation of Florence of Worcester, the Gesta Stephani and "
   "Gerald, whose words ‘Anglos de finibus illis’ show that there was an English colony there; for Gwenllian’s march he "
   "follows Gerald’s Itinerary, and ‘for Gwenllian and her children’ the pedigrees of Jesus College MS. 20, printed in Y "
   "Cymmrodor vol. viii; Gerald’s mention of ‘Geoffrey, the bishop’s constable’ seems to show that Bishop Roger, though "
   "he had parted with the lordship, still kept his hold on the castle; for the name Maes Gwenllian he cites Colt "
   "Hoare’s notes to the Itinerary.",
   "Ffynonellau Lloyd i frwydr Gŵyr yw parhad Florence o Gaerwrangon, y Gesta Stephani a Gerallt, y mae ei eiriau "
   "‘Anglos de finibus illis’ yn dangos bod gwladfa Seisnig yno; i orymdaith Gwenllian mae’n dilyn Taith Gerallt, ac ‘i "
   "Wenllian a’i phlant’ achau Llawysgrif Coleg Iesu 20, a argraffwyd yn Y Cymmrodor cyf. viii; mae sôn Gerallt am "
   "‘Geoffrey, cwnstabl yr esgob’ fel petai’n dangos bod yr Esgob Roger, er iddo ollwng yr arglwyddiaeth, wedi cadw’i "
   "afael ar y castell; i’r enw Maes Gwenllian mae’n dyfynnu nodiadau Colt Hoare i’r Daith.",
   _LL)
_s("kw-lloyd-1150", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, pp. 502–503", *_LLBY,
   "Cadell ap Gruffudd made Carmarthen the capital of his growing realm and in 1150 protected it by laying waste the "
   "region of Cydweli; after Cadell was struck down in 1151, his brothers Maredudd and Rhys, young as they were, became "
   "the leaders of the men of the south, and ‘took advantage of their hold over Cydweli’ to cross the Llwchwr into Gower "
   "and destroy the castle guarding the river crossing.",
   "Gwnaeth Cadell ap Gruffudd Gaerfyrddin yn brifddinas ei deyrnas a oedd yn tyfu, ac yn 1150 diogelodd hi drwy "
   "anrheithio bro Cydweli; wedi i Gadell gael ei daro i lawr yn 1151, daeth ei frodyr Maredudd a Rhys, er mor ifanc "
   "oeddent, yn arweinwyr gwŷr y de, a manteisio ar eu gafael ar Gydweli i groesi’r Llwchwr i Ŵyr a dinistrio’r castell a "
   "warchodai’r rhyd.",
   _LL)
_s("kw-lloyd-1190", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, p. 576 and note", *_LLBY,
   "In 1190 the Lord Rhys strengthened his hold on the region of Cydweli, which he had already taken from its Norman "
   "lord, William of London, by rebuilding the ruined fortress which was its centre; William, son of Maurice, had "
   "succeeded to Ogmore and Kidwelly about 1160.",
   "Yn 1190 cryfhaodd yr Arglwydd Rhys ei afael ar fro Cydweli, yr oedd eisoes wedi’i chipio oddi ar ei harglwydd "
   "Normanaidd, William o Lundain, drwy ailgodi’r gaer adfeiliedig a oedd yn ganolbwynt iddi; roedd William, mab Maurice, "
   "wedi etifeddu Ogwr a Chydweli tua 1160.",
   _LL)
_s("kw-lloyd-1141", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, p. 593", *_LLBY,
   "In 1141 Maurice of London, lord of Ogmore and Kidwelly, gave to St Peter’s, Gloucester, certain churches near the "
   "river Ewenny, and so the priory of Ewenny was founded as a cell of the great western abbey; a noble church was "
   "built there, which still stands in its massive Norman strength.",
   "Yn 1141 rhoddodd Maurice o Lundain, arglwydd Ogwr a Chydweli, rai eglwysi ger afon Ewenni i Sant Pedr, Caerloyw, "
   "ac felly sefydlwyd priordy Ewenni yn gell i’r abaty mawr hwnnw yn y gorllewin; codwyd eglwys wych yno, sy’n sefyll "
   "o hyd yn ei chadernid Normanaidd enfawr.",
   _LL)
_s("kw-lloyd-1201", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, p. 617 and note", *_LLBY,
   "On 2 July 1201 Maredudd ap Rhys, lord of Cantref Bychan and its castle of Llandovery, was killed in the commote of "
   "Carnwyllion by the followers of William of London, lord of Kidwelly; Maredudd was buried at Kidwelly.",
   "Ar 2 Gorffennaf 1201 lladdwyd Maredudd ap Rhys, arglwydd y Cantref Bychan a’i gastell yn Llanymddyfri, yng nghwmwd "
   "Carnwyllion gan ddilynwyr William o Lundain, arglwydd Cydweli; claddwyd Maredudd yng Nghydweli.",
   _LL)
_s("kw-lloyd-1215", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, p. 648", *_LLBY,
   "In December 1215 Llywelyn led all the princes of Wales to battle for the first time; on the 8th he attacked "
   "Carmarthen, which surrendered in five days, and then with little ado made himself master of the castles of Kidwelly, "
   "Llansteffan, St Clears, Laugharne, Narberth and Newport; on the 26th Cardigan and Cilgerran were taken.",
   "Ym mis Rhagfyr 1215 arweiniodd Llywelyn holl dywysogion Cymru i ryfel am y tro cyntaf; ar yr 8fed ymosododd ar "
   "Gaerfyrddin, a ildiodd ymhen pum niwrnod, ac yna heb fawr o drafferth daeth yn feistr ar gestyll Cydweli, Llansteffan, "
   "Sanclêr, Talacharn, Arberth a Threfdraeth; ar y 26ain cipiwyd Aberteifi a Chilgerran.",
   _LL)
_s("kw-lloyd-1220", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, p. 659 and note", *_LLBY,
   "In August 1220 Llywelyn marched south and, after a skirmish at Carmarthen, persuaded Rhys Gryg to give up Kidwelly, "
   "Carnwyllion, Widigada and Gower; Rhys Gryg had received Kidwelly and Carnwyllion in 1216, and they were now restored "
   "to Hawise, the heiress of Thomas of London.",
   "Ym mis Awst 1220 gorymdeithiodd Llywelyn tua’r de ac, wedi ysgarmes yng Nghaerfyrddin, perswadiodd Rhys Gryg i ildio "
   "Cydweli, Carnwyllion, Widigada a Gŵyr; roedd Rhys Gryg wedi derbyn Cydweli a Charnwyllion yn 1216, ac fe’u rhoddwyd "
   "yn ôl yn awr i Hawise, aeres Thomas o Lundain.",
   _LL)
_s("kw-lloyd-1244", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, p. 712 and note", *_LLBY,
   "Kidwelly was still held by Hawise of London; her first husband, Walter de Breos, who had obtained the honour of "
   "Kidwelly and Carnwyllion with her in July 1223, was dead, and early in 1244 she married Patrick of Chaworth, who with "
   "her paid a fine of one hundred marks for Kidwelly that December.",
   "Hawise o Lundain a ddaliai Gydweli o hyd; roedd ei gŵr cyntaf, Walter de Breos, a gafodd anrhydedd Cydweli a "
   "Charnwyllion gyda hi ym mis Gorffennaf 1223, wedi marw, ac yn gynnar yn 1244 priododd hi Patrick de Chaworth, a "
   "dalodd gyda hi ddirwy o gan marc am Gydweli y mis Rhagfyr hwnnw.",
   _LL)
_s("kw-lloyd-1258", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, p. 725", *_LLBY,
   "Early in September 1258 Dafydd ap Gruffudd, Maredudd ab Owain and Rhys Fychan were in Emlyn, where a meeting was "
   "to have been held at Cilgerran with Maredudd ap Rhys and Patrick of Chaworth; Patrick was persuaded to deal "
   "treacherously and attacked them with all his host on the evening of 4 September; in spite of the surprise and their "
   "smaller numbers the Welsh met the onslaught, and in the rout that followed the lord of Kidwelly was slain.",
   "Yn gynnar ym mis Medi 1258 roedd Dafydd ap Gruffudd, Maredudd ab Owain a Rhys Fychan yn Emlyn, lle bwriedid cyfarfod "
   "yng Nghilgerran â Maredudd ap Rhys a Patrick de Chaworth; perswadiwyd Patrick i dorri’r ymddiried ac ymosododd arnynt "
   "â’i holl lu ar noson 4 Medi; er gwaethaf y syndod a’u niferoedd llai safodd y Cymry’r ymosodiad, ac yn y chwalfa a "
   "ddilynodd lladdwyd arglwydd Cydweli.",
   _LL)
_s("kw-lloyd-1275", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, pp. 749–750 and note", *_LLBY,
   "On the death of Patrick of Chaworth in 1258 his widow Hawise, lady of Kidwelly in her own right, had the custody of "
   "his land and heir; in due course Pain succeeded, and in 1275 he held the barony of Kidwelly and Carnwyllion; Hawise "
   "died in 1274; Carmarthen joined hands on the east with Pain of Chaworth, lord of Kidwelly.",
   "Pan fu farw Patrick de Chaworth yn 1258 cafodd ei weddw Hawise, arglwyddes Cydweli yn ei hawl ei hun, ofal ei dir a’i "
   "etifedd; ymhen amser daeth Pain yn arglwydd, ac yn 1275 daliai farwniaeth Cydweli a Charnwyllion; bu farw Hawise yn "
   "1274; ar y dwyrain ffiniai Caerfyrddin â Pain de Chaworth, arglwydd Cydweli.",
   _LL)

# ---------------------------------------------------------------- Brut y Tywysogion (the site's library copy)
_BTBY = ("The Red Book of Hergest text with John Williams ab Ithel’s translation (1860); History of Wales library",
         "Testun Llyfr Coch Hergest gyda chyfieithiad John Williams ab Ithel (1860); llyfrgell History of Wales")
_lib("kw-brut-1093", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion (the year 1093 in the chronicle’s reckoning)", *_BTBY,
     "‘The French devastated Gower, Cydweli, and the Vale of Tywi; and the countries remained a desert.’",
     "‘Anrheithiodd y Ffrancod Ŵyr, Cydweli ac Ystrad Tywi; ac arhosodd y gwledydd yn ddiffeithwch.’",
     "brut-tywysogion-1039-1099")
_lib("kw-brut-1135", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion (the year 1135 in the chronicle’s reckoning, that is 1136)", *_BTBY,
     "Owain and Cadwaladr, sons of Gruffudd ap Cynan, ‘the ornament of all the Britons, their safety, their liberty, and "
     "their strength … two brave lions … protectors of the churches … the defenders of the poor’, led an army into "
     "Ceredigion and burned the castles of Walter de Bec and Aberystwyth, and with Hywel ap Maredudd, Madog ab Idnerth and "
     "the sons of Hywel the castles of Richard de la Mare, Dineirth and Caerwedros; at the close of the year they came "
     "again with about six thousand foot and two thousand one hundred horsemen in armour, joined by Gruffudd ap Rhys; "
     "against them came Stephen the constable, Robert fitz Martin, the sons of Gerald the steward, the Flemings and all "
     "the Marchers; the enemy fled, many drowned in the river, about three thousand were lost, and Owain and Cadwaladr "
     "went home ‘happy and rejoicing’ with prisoners, spoils, costly garments and arms.",
     "Arweiniodd Owain a Chadwaladr, meibion Gruffudd ap Cynan, ‘tegwch yr holl Frytaniaid, eu diogelwch, eu rhyddid a’u "
     "nerth … dau lew dewr … amddiffynwyr yr eglwysi … amddiffynwyr y tlodion’, fyddin i Geredigion a llosgi cestyll "
     "Walter de Bec ac Aberystwyth, a chyda Hywel ap Maredudd, Madog ab Idnerth a meibion Hywel gestyll Richard de la Mare, "
     "Dineirth a Chaerwedros; ar ddiwedd y flwyddyn daethant eto â thua chwe mil o wŷr traed a dwy fil a chant o wŷr meirch "
     "arfog, ac ymunodd Gruffudd ap Rhys â hwy; yn eu herbyn daeth Steffan y cwnstabl, Robert fab Martin, meibion Gerald y "
     "stiward, y Fflemingiaid a’r holl Bersyddion; ffodd y gelyn, boddodd llawer yn yr afon, collwyd tua thair mil, ac aeth "
     "Owain a Chadwaladr adref ‘yn llawen ac yn gorfoleddu’ â charcharorion, ysbail, gwisgoedd drud ac arfau.",
     "brut-tywysogion-1100-1135")
_lib("kw-brut-1149", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion (the years 1149 and 1158 in the chronicle’s reckoning)", *_BTBY,
     "1149: ‘Cadell, son of Gruffudd, repaired the castle of Caermarthen, for the ornament and strength of his kingdom and "
     "ravaged Cydweli.’ 1158: ‘the lord Rhys, son of Gruffudd, subdued and burned the castles which the French had erected "
     "across Dyved.’",
     "1149: ‘Atgyweiriodd Cadell ap Gruffudd gastell Caerfyrddin, er tegwch a chadernid ei deyrnas, ac anrheithio "
     "Cydweli.’ 1158: ‘darostyngodd yr Arglwydd Rhys ap Gruffudd y cestyll a godasai’r Ffrancod ar draws Dyfed a’u "
     "llosgi.’",
     "brut-tywysogion-1136-1170")
_lib("kw-brut-1215", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion (the years 1215 and 1216)", *_BTBY,
     "1215: ‘Young Rhys collected also an army of vast magnitude, and obtained possession of Cydweli, and Carnwyllon, and "
     "burned the castle’; Llywelyn’s winter campaign took ‘the castle of Senghenydd, the castle of Cydweli, Caermarthen, "
     "Llanstephan, St. Clare, Talacharn, Trevdraeth, Aberteivi, and Cilgerran’, in ‘such fine weather as had never been "
     "seen’; 1216: at the partition of Aberdyfi, in the presence of Llywelyn, ‘to Rhys the Hoarse’ (Rhys Gryg) ‘likewise "
     "came Cydweli and Carnwyllon’.",
     "1215: ‘Casglodd Rhys Ieuanc hefyd fyddin fawr dros ben, a chafodd Gydweli a Charnwyllion, a llosgi’r castell’; "
     "cipiodd ymgyrch aeaf Llywelyn ‘gastell Senghennydd, castell Cydweli, Caerfyrddin, Llansteffan, Sanclêr, Talacharn, "
     "Trefdraeth, Aberteifi a Chilgerran’, mewn ‘tywydd mor deg na welwyd ei debyg’; 1216: yn rhaniad Aberdyfi, gerbron "
     "Llywelyn, ‘i Rys Gryg hefyd y daeth Cydweli a Charnwyllion’.",
     "brut-tywysogion-1201-1240")
_lib("kw-brut-1223", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion (the year 1223)", *_BTBY,
     "When William Marshal took Cardigan and Carmarthen, Llywelyn sent his son Gruffudd with a great army against him; "
     "hearing that the earl meant to come to Cydweli, Gruffudd went there ‘accompanied by the nobility of Wales’; Rhys "
     "Gryg warned them to guard against the burgesses and urged them to the woods, but they went to the town and burned "
     "the town and the church; the earl crossed the Tywi by Carmarthen bridge and they fought for most of the day, until "
     "both armies drew back to their tents, and for lack of food Gruffudd went home.",
     "Pan gipiodd William Marshal Aberteifi a Chaerfyrddin, anfonodd Llywelyn ei fab Gruffudd â byddin fawr yn ei erbyn; "
     "pan glywodd fod yr iarll yn bwriadu dod i Gydweli, aeth Gruffudd yno ‘gyda gwyrda Cymru’; rhybuddiodd Rhys Gryg hwy "
     "i ochel y bwrdeisiaid a’u hannog i’r coedydd, ond aethant i’r dref a llosgi’r dref a’r eglwys; croesodd yr iarll y "
     "Tywi dros bont Caerfyrddin ac ymladdasant y rhan fwyaf o’r dydd, nes i’r ddwy fyddin dynnu’n ôl i’w pebyll, ac o eisiau "
     "bwyd aeth Gruffudd adref.",
     "brut-tywysogion-1201-1240")
_lib("kw-brut-1231", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion (the year 1231)", *_BTBY,
     "Llywelyn burned the town and castle of Montgomery, Radnor, Hay and Brecon, reduced Caerleon to ashes, ‘and from "
     "thence he started for the castle of Nedd, and the castle of Cydweli, and cast them to the ground’.",
     "Llosgodd Llywelyn dref a chastell Trefaldwyn, Maesyfed, y Gelli ac Aberhonddu, a llosgi Caerllion yn lludw, ‘ac "
     "oddi yno cychwynnodd am gastell Nedd a chastell Cydweli, a’u bwrw i’r llawr’.",
     "brut-tywysogion-1201-1240")
_lib("kw-brut-1277", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion (the years 1258 and 1276–1277)", *_BTBY,
     "1258: Dafydd ap Gruffudd, Maredudd ab Owain, Rhys Fychan and Rhys Mechyll went to Emlyn to speak with Maredudd ap "
     "Rhys Gryg and ‘Patrick de Saves’, the king’s seneschal at Carmarthen, who broke the truce, ‘and then Patrick was "
     "slain, and many knights and infantry along with him’; 1276: the king sent his third army to Carmarthen and "
     "Ceredigion, ‘led by Pain, son of Patrick’; 1277: Pain brought the three commotes of Uwch Aeron under the king.",
     "1258: aeth Dafydd ap Gruffudd, Maredudd ab Owain, Rhys Fychan a Rhys Mechyll i Emlyn i siarad â Maredudd ap Rhys "
     "Gryg a ‘Patrick de Saves’, distain y brenin yng Nghaerfyrddin, a dorrodd y cadoediad, ‘ac yna lladdwyd Patrick, a "
     "llawer o farchogion a gwŷr traed gydag ef’; 1276: anfonodd y brenin ei drydedd fyddin i Gaerfyrddin a Cheredigion, "
     "‘dan arweiniad Pain fab Patrick’; 1277: darostyngodd Pain dri chwmwd Uwch Aeron i’r brenin.",
     "brut-tywysogion-1241-1282")

# ---------------------------------------------------------------- Gesta Stephani (the Acts of King Stephen)
_s("kw-gesta", "The Acts of King Stephen", "Gweithredoedd y Brenin Steffan",
   "The Acts of King Stephen (Gesta Stephani), book I, pp. 49–51",
   "Written in Stephen’s reign by an unnamed churchman; translated by Joseph Stevenson, The Church Historians of England, "
   "vol. V part 1 (Seeleys, 1858); Internet Archive",
   "Ysgrifennwyd yn ystod teyrnasiad Steffan gan glerigwr dienw; cyfieithiad Joseph Stevenson, The Church Historians of "
   "England, cyf. V rhan 1 (Seeleys, 1858); Internet Archive",
   "A hostile English account, written at the time: at the start of the revolt the Welsh hemmed in a force of knights "
   "and foot-soldiers ‘to the number of five hundred and sixteen’ and overthrew them, and then spread over the whole face "
   "of Wales; the king sent men-at-arms and bowmen hired at high wages, some of whom perished and others retreated; after "
   "Richard fitz Gilbert was killed in an ambush, the Welsh gathered from the different provinces into a mighty army, "
   "‘divided themselves in perfect order, and with military skill, into three troops’, and with shouts and a shower of "
   "arrows put to flight Richard’s soldiers and some three thousand others, many of whom were driven into the river; "
   "they broke down some of the barons’ castles and besieged others; Miles of Gloucester rescued Richard’s widow from her "
   "castle over the mountains; Baldwin, Richard’s brother, came with five hundred light-armed soldiers and bowmen as far "
   "as Brecon, heard that the Welsh had blocked the roads with tree trunks, and went home; Robert fitz Harold fortified a "
   "castle on their borders, which the Welsh then blockaded for a long time; and the king gave up trying to subdue them.",
   "Hanes Seisnig gelyniaethus, a ysgrifennwyd ar y pryd: ar ddechrau’r gwrthryfel amgylchynodd y Cymry lu o farchogion "
   "a gwŷr traed ‘yn rhifo pum cant ac un ar bymtheg’ a’u trechu, ac yna lledu dros holl wyneb Cymru; anfonodd y brenin "
   "wŷr arfog a gwŷr bwa wedi’u cyflogi’n ddrud, a bu farw rhai a chiliodd eraill; wedi lladd Richard fitz Gilbert mewn "
   "rhagod, ymgasglodd y Cymry o’r gwahanol daleithiau’n fyddin nerthol, ‘a’u rhannu eu hunain mewn trefn berffaith, a "
   "chyda medr milwrol, yn dair mintai’, a chyda bloeddiadau a chawod o saethau gyrrasant ar ffo filwyr Richard a rhyw "
   "dair mil o rai eraill, a gyrrwyd llawer ohonynt i’r afon; bwriasant i lawr rai o gestyll y barwniaid a gwarchae ar "
   "eraill; achubodd Miles o Gaerloyw weddw Richard o’i chastell dros y mynyddoedd; daeth Baldwin, brawd Richard, â "
   "phum cant o filwyr ysgafn a gwŷr bwa hyd Aberhonddu, clywodd fod y Cymry wedi cau’r ffyrdd â boncyffion, ac aeth "
   "adref; cododd Robert fitz Harold gastell ar eu ffiniau, a gwarchaeodd y Cymry arno am amser hir; a rhoddodd y "
   "brenin y gorau i geisio’u darostwng.",
   _AO + "churchhistorians51stev")

# ---------------------------------------------------------------- Gerald of Wales, Itinerary I.9 (Colt Hoare)
_s("kw-gerald-park", "Gerald of Wales, Itinerary", "Gerallt Gymro, y Daith",
   "The Itinerary through Wales, book I, chapter IX (pp. 71–72 and notes)",
   "Gerald of Wales, 1191; translated by Sir Richard Colt Hoare, Everyman’s Library (Dent, 1908); Internet Archive",
   "Gerallt Gymro, 1191; cyfieithiad Syr Richard Colt Hoare, Everyman’s Library (Dent, 1908); Internet Archive",
   "In 1188 Gerald and Archbishop Baldwin crossed the Llwchwr and the Gwendraeth and ‘arrived at the castle of Cydweli’; "
   "in the peaceful years of Henry I, Maurice de Londres had a forest near by, well stocked with deer, and was very "
   "careful of his venison; his wife, wanting the deer thinned, told him they were attacking the sheep on his pastures by "
   "the sea, and had wool put inside two stags to prove it, so that he let his dogs loose on them. The translator’s note "
   "derives Cydweli from cyd, a junction, and wyl, a flow, near the meeting of the Gwendraeth Fawr and Fach, and gives "
   "Leland’s story that the name came from a cat that made its bed in an oak.",
   "Yn 1188 croesodd Gerallt a’r Archesgob Baldwin y Llwchwr a’r Wendraeth a ‘chyrraedd castell Cydweli’; ym "
   "mlynyddoedd heddychlon Harri I roedd gan Maurice de Londres goedwig gerllaw, yn llawn ceirw, a gwarchodai ei gig "
   "carw’n ofalus; roedd ei wraig am weld llai o geirw, a dywedodd wrtho eu bod yn ymosod ar y defaid ar ei borfeydd ger y "
   "môr, a rhoi gwlân y tu mewn i ddau garw i’w brofi, fel y gollyngodd ei gŵn arnynt. Mae nodyn y cyfieithydd yn tarddu "
   "Cydweli o cyd ac wyl, llif, ger cymer y Wendraeth Fawr a’r Fach, ac yn rhoi stori Leland i’r enw ddod o gath a wnâi "
   "ei gwely mewn derwen.",
   _AO + "itinerarythroug00girauoft")

# ---------------------------------------------------------------- History of Gruffudd ap Cynan (library)
_lib("kw-hanes-family", "The History of Gruffudd ap Cynan", "Hanes Gruffudd ap Cynan",
     "The History of Gruffudd ap Cynan, chapters 5–12",
     "Written about 1250 from an older Latin life; translated by Arthur Jones (1910); History of Wales library",
     "Ysgrifennwyd tua 1250 o fuchedd Ladin hŷn; cyfieithiad Arthur Jones (1910); llyfrgell History of Wales",
     "Gruffudd took a wife, Angharad, daughter of Owain ab Edwin, ‘of noble birth, well-grown, with fair hair, large eyes … "
     "good-natured, eloquent … wise and prudent, and a woman of good counsel; merciful towards the kingdom, and charitable "
     "towards the needy’; their sons were Cadwallon, Owain and Cadwaladr, and their daughters Gwenllian, Margaret "
     "(Marared), Rhannillt, Susanna and Annest; on his deathbed he gave Angharad half his goods and the harbour of "
     "Abermenai, and to his daughters portions of his property; he was buried at Bangor.",
     "Cymerodd Gruffudd wraig, Angharad, merch Owain ab Edwin, ‘o waed bonheddig, tal, â gwallt golau, llygaid mawr … "
     "hynaws, huawdl … doeth a call, a gwraig o gyngor da; trugarog wrth y deyrnas, a hael wrth yr anghenus’; eu meibion "
     "oedd Cadwallon, Owain a Chadwaladr, a’u merched Gwenllian, Marared, Rhanillt, Susanna ac Annest; ar ei wely angau "
     "rhoddodd i Angharad hanner ei eiddo a phorthladd Abermenai, ac i’w ferched ran o’i eiddo; fe’i claddwyd ym Mangor.",
     "hanes-gruffudd-ap-cynan-5-8")

# ---------------------------------------------------------------- Wylie, Henry the Fourth (1884), vol. I
_WY = _AO + "historyofengland01wyliuoft"
_WYBY = ("James Hamilton Wylie, History of England under Henry the Fourth, vol. I (Longmans, 1884); Internet Archive",
         "James Hamilton Wylie, History of England under Henry the Fourth, cyf. I (Longmans, 1884); Internet Archive")
_s("kw-wylie-carew", "Wylie, Henry the Fourth", "Wylie, Henry the Fourth", "Vol. I, pp. 345–347", *_WYBY,
   "In the latter part of June 1403 the Welsh of Brecon and Radnorshire rose; on Monday 2 July the Welsh rose in "
   "Carmarthenshire and surrounded Dinefwr; on Wednesday 4 July ‘all Caermarthenshire, Kidwelly, Carnwaltham, and "
   "Yskenyn’ had joined Owain; after Carmarthen fell on 6 July he moved with 8,240 spearmen to take Kidwelly castle, but "
   "hearing of a strong force from Pembrokeshire under Thomas, Baron Carew, rested on the evening of 9 July at St Clears; "
   "10 July was spent in talks, and Owain passed that night at Laugharne; a party of 700 sent ahead to see whether the "
   "way was clear was cut off by Carew on 12 July, and Owain drew back to Carmarthen, where he sent for Hopcyn ap Tomas of "
   "Gower, known for his skill in reading ‘the Prophecy’.",
   "Yn niwedd Mehefin 1403 cododd Cymry Brycheiniog a Maesyfed; ddydd Llun 2 Gorffennaf cododd Cymry Sir Gaerfyrddin ac "
   "amgylchynu Dinefwr; ddydd Mercher 4 Gorffennaf roedd ‘holl Sir Gaerfyrddin, Cydweli, Carnwyllion ac Is-Cennen’ wedi "
   "ymuno ag Owain; wedi i Gaerfyrddin syrthio ar 6 Gorffennaf symudodd â 8,240 o wŷr gwaywffon i gipio castell Cydweli, "
   "ond pan glywodd am lu cryf o Sir Benfro dan Thomas, Barwn Carew, gorffwysodd ar noswaith 9 Gorffennaf yn Sanclêr; "
   "treuliwyd 10 Gorffennaf mewn trafodaeth, a threuliodd Owain y noson honno yn Nhalacharn; torrwyd i ffwrdd gan Carew ar "
   "12 Gorffennaf fintai o 700 a anfonwyd ymlaen i weld a oedd y ffordd yn glir, a throdd Owain yn ôl i Gaerfyrddin, lle "
   "anfonodd am Hopcyn ap Tomas o Ŵyr, a oedd yn enwog am ei fedr yn darllen ‘y Brophwydoliaeth’.",
   _WY)
_s("kw-wylie-dec", "Wylie, Henry the Fourth", "Wylie, Henry the Fourth", "Vol. I, pp. 377–378", *_WYBY,
   "In October 1403 Beaumaris was threatened, Cardiff castle in great peril and the garrison of Lampeter holding out "
   "‘with heroic courage’ against famine; the castle of Kidwelly had been attacked and its walls injured, and the "
   "constable’s letter of 4 October told of French and Bretons landed in Carmarthen Bay; John Penrees, the new keeper of "
   "Llansteffan, had been taken by Owain and was still a prisoner, and on 19 December David Howell was appointed and the "
   "castle re-garrisoned with 10 men-at-arms and 20 bowmen; the Duke of York’s command over the castles of the south, "
   "Kidwelly among them, dated from 29 November and was to last three years.",
   "Ym mis Hydref 1403 roedd Biwmares dan fygythiad, castell Caerdydd mewn perygl mawr a gwarchodlu Llanbedr Pont Steffan "
   "yn dal ‘â dewrder arwrol’ yn erbyn newyn; roedd castell Cydweli wedi’i ymosod arno a’i furiau wedi’u niweidio, ac "
   "roedd llythyr y cwnstabl ar 4 Hydref yn sôn am Ffrancod a Llydawyr wedi glanio ym Mae Caerfyrddin; roedd John Penrees, "
   "ceidwad newydd Llansteffan, wedi’i ddal gan Owain ac yn garcharor o hyd, ac ar 19 Rhagfyr penodwyd David Howell a "
   "rhoi gwarchodlu newydd o 10 gŵr arfog ac 20 o wŷr bwa yn y castell; roedd awdurdod Dug Efrog dros gestyll y de, "
   "Cydweli yn eu plith, yn dyddio o 29 Tachwedd ac i bara tair blynedd.",
   _WY)
_s("kw-wylie-french", "Wylie, Henry the Fourth", "Wylie, Henry the Fourth", "Vol. I, pp. 429–430", *_WYBY,
   "The French and Bretons reported in Carmarthen Bay in October 1403 had landed and done much damage to crops and farm "
   "buildings, but ‘had not been able to make head against the strong castles of Kidwelly and Caermarthen’; they did "
   "not go home, but with the help of the Welsh rode out the winter on and about the Welsh coasts; late in the year they "
   "moved north and attempted an assault on Caernarfon castle, their armed ships under the command of Jean d’Espagne.",
   "Roedd y Ffrancod a’r Llydawyr a welwyd ym Mae Caerfyrddin ym mis Hydref 1403 wedi glanio a gwneud niwed mawr i’r "
   "cnydau a’r adeiladau fferm, ond ‘ni allent ennill y llaw uchaf ar gestyll cryfion Cydweli a Chaerfyrddin’; nid aethant "
   "adref, ond gyda help y Cymry buont drwy’r gaeaf ar arfordir Cymru ac o’i gwmpas; ar ddiwedd y flwyddyn symudasant i’r "
   "gogledd a cheisio ymosod ar gastell Caernarfon, eu llongau arfog dan arweiniad Jean d’Espagne.",
   _WY)

_s("kw-wylie-king", "Wylie, Henry the Fourth", "Wylie, Henry the Fourth", "Vol. I, pp. 347–348, 374–377", *_WYBY,
   "On 28 July 1403 the archdeacon of Hereford wrote to the king that the country was lost unless he came at once, "
   "‘riding night and day’. In September, at Hereford, the king ordered corn, wine, oats, dried fish and beer gathered at "
   "Bristol for the garrisons of Cardiff, Newport, Brecon, Hay, Kenfig, Builth, Clifford, Dinas, Carmarthen, Kidwelly, "
   "Swansea, Carreg Cennen, Lampeter, Cardigan and Emlyn; at Defynnog he gave powers to grant pardons; by 24 September he "
   "was at Carmarthen, where grants were made to those who had lost their goods, the walls were to be repaired, and beer, "
   "honey and salt were to come by sea from Milford, Haverfordwest, Pembroke and Tenby; no serious effort was made to keep "
   "English authority there for long. The Earl of Somerset and three other leaders stayed a month with a disaffected, "
   "unpaid garrison; when the king turned home, its knights and esquires said they would not stay beyond their month ‘for "
   "anything in the world’, and on 8 October Somerset and his brother wrote that unless they were relieved the king was "
   "‘in great peril and on the highroad to ruin’.",
   "Ar 28 Gorffennaf 1403 ysgrifennodd archddiacon Henffordd at y brenin fod y wlad ar goll oni ddeuai ar unwaith, ‘gan "
   "farchogaeth nos a dydd’. Ym mis Medi, yn Henffordd, gorchmynnodd y brenin gasglu ŷd, gwin, ceirch, pysgod sych a "
   "chwrw ym Mryste ar gyfer gwarchodluoedd Caerdydd, Casnewydd, Aberhonddu, y Gelli, Cynffig, Llanfair-ym-Muallt, "
   "Clifford, Dinas, Caerfyrddin, Cydweli, Abertawe, Carreg Cennen, Llanbedr, Aberteifi ac Emlyn; yn Nefynnog rhoddodd "
   "hawl i roi pardwn; erbyn 24 Medi roedd yng Nghaerfyrddin, lle rhoddwyd grantiau i’r rhai a gollasai eu heiddo, roedd "
   "y muriau i’w trwsio, a chwrw, mêl a halen i ddod ar y môr o Aberdaugleddau, Hwlffordd, Penfro a Dinbych-y-pysgod; ni "
   "wnaed ymdrech o ddifrif i gadw awdurdod Lloegr yno yn hir. Arhosodd Iarll Somerset a thri arweinydd arall fis gyda "
   "gwarchodlu anfodlon heb ei dalu; pan drodd y brenin adref, dywedodd ei farchogion a’i ysweiniaid na arhosent wedi "
   "eu mis ‘am ddim yn y byd’, ac ar 8 Hydref ysgrifennodd Somerset a’i frawd fod y brenin, oni chaent eu rhyddhau, ‘mewn "
   "perygl mawr ac ar y briffordd i ddistryw’.",
   _WY)
_s("kw-wylie-1404", "Wylie, Henry the Fourth", "Wylie, Henry the Fourth", "Vol. I, pp. 456–457", *_WYBY,
   "In 1404 the Duke of York, as lieutenant of South Wales, was quite unable to pay the wages of the garrisons in "
   "Carmarthen, Cardigan and Newcastle Emlyn, although he had sold or pledged his silver and gold plate; the knights, "
   "esquires and others of the Carmarthen garrison looked in vain for their expected pay.",
   "Yn 1404 ni allai Dug Efrog, fel rhaglaw De Cymru, o gwbl dalu cyflogau gwarchodluoedd Caerfyrddin, Aberteifi a "
   "Chastellnewydd Emlyn, er iddo werthu neu wystlo ei lestri arian ac aur; edrychai marchogion, ysweiniaid ac eraill "
   "gwarchodlu Caerfyrddin yn ofer am eu tâl.",
   _WY)

# ---------------------------------------------------------------- Lewis, Topographical Dictionary of Wales (1849)
_s("kw-lewis", "Lewis, Topographical Dictionary of Wales", "Lewis, Topographical Dictionary of Wales",
   "A Topographical Dictionary of Wales: Kidwelly, or Cydweli",
   "Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online",
   "By the marriage of the heiress of the de Londres line to the house of Lancaster, the castle and lordship came to "
   "that earldom, and the town’s own jurisdiction came from the making of those estates into a county palatine under "
   "Edward III; Henry VII granted castle and lordship to Rhys ap Thomas, ‘to whose assistance that monarch had been "
   "materially indebted’; on the attainder of Rhys’s grandson Gruffudd they went back to the Crown; under Charles I they "
   "were sold to the Vaughans of Golden Grove, and later passed to Lord Cawdor; the Old Town on the west bank was walled "
   "with three gates, over one of which in Leland’s time stood the town hall with a prison beneath; four of the "
   "borough’s charters are under the seal of the Duchy of Lancaster; docks and a short canal were made about 1766 by "
   "Mr Kymer.",
   "Drwy briodas aeres llinach de Londres â thŷ Caerhirfryn daeth y castell a’r arglwyddiaeth i’r iarllaeth honno, a "
   "deilliodd awdurdod y dref ei hun o droi’r ystadau hynny’n balatinad dan Edward III; rhoddodd Harri VII y castell a’r "
   "arglwyddiaeth i Rhys ap Thomas, ‘yr oedd y brenin hwnnw yn ddyledus iawn i’w gymorth’; pan ddifreiniwyd Gruffudd, ŵyr "
   "Rhys, aethant yn ôl i’r Goron; dan Siarl I fe’u gwerthwyd i Fychaniaid y Gelli Aur, ac yn ddiweddarach aethant i’r "
   "Arglwydd Cawdor; roedd mur â thri phorth o amgylch yr Hen Dref ar y lan orllewinol, ac uwchben un ohonynt yn amser "
   "Leland safai neuadd y dref â charchar oddi tani; mae pedair o siarteri’r fwrdeistref dan sêl Dugiaeth Caerhirfryn; "
   "gwnaed dociau a chamlas fer tua 1766 gan Mr Kymer.",
   "https://www.british-history.ac.uk/topographical-dict/wales/pp445-456")


# ================================================================ the page
LONG["kidwelly"] = dict(
    en=[
        "Castell Cydweli rises on a rocky bluff above the Gwendraeth Fach, where the little river meets the tide on its way to Carmarthen Bay. Cadw lists it as one of the finest castles in Wales, and few castles anywhere carry so much of the story of the Welsh. It was built by a Norman bishop, it was marched against by a Welsh princess, and the Welsh princes won it back again and again over two hundred years. Owain Glyndŵr’s men laid siege to it, and after them it came to the Tudor hero Sir Rhys ap Thomas. I have tried to tell the whole story here, from the first earthwork to the castle you can walk through today.[[cite:kw-cadw-lb,lp-kidwelly-coflein]]",
        "|| Built | About 1106, by Bishop Roger of Salisbury; rebuilt in stone from the 1270s[[cite:kw-cadw-lb]]",
        "|| Gwenllian’s march | 1136[[cite:pm-gwenllian-dwb]]",
        "|| Held by the Welsh | The Lord Rhys from about 1159; Rhys Ieuanc and Rhys Gryg in 1215; Llywelyn the Great in 1231[[cite:kw-cadw-lb,kw-brut-1215]]",
        "|| Besieged | 1403, in the rising of Owain Glyndŵr[[cite:kw-cadw-lb]]",
        "|| Cared for by | Cadw[[cite:kw-cadw-visit]]",
        "## The place and its name",
        "Cydweli was one of the three commotes of the cantref of Eginog, and the lordship that later took its name reached from the river Llwchwr to the river Tywi. The castle stands eighty to a hundred feet above the river, on the steep right bank, so that it looks down on the town and the old priory across the water. It sat on the old road from Llwchwr to Carmarthen, eleven miles from the tower at Llwchwr and nine from Carmarthen.[[cite:kw-clark-site]] The name is Welsh. The translator of Gerald of Wales thought it came from cyd, a joining, for the two rivers Gwendraeth Fawr and Gwendraeth Fach meet the sea close by, though Leland, the Tudor traveller, had a story of his own about a cat that slept in an oak.[[cite:kw-gerald-park]]",
        "Long before any castle, Cydweli was Welsh land, part of the old kingdom of Deheubarth, and it suffered with the rest of the south when the Normans came. The Brut y Tywysogion, the chronicle of the princes, says that in the 1090s ‘the French devastated Gower, Cydweli, and the Vale of Tywi; and the countries remained a desert’.[[cite:kw-brut-1093]] For a few years after 1100 the king left Cydweli in the hands of a Welsh lord, Hywel ap Goronwy, but when Hywel was killed in 1106 the commote was handed to a Norman.[[cite:kw-lloyd-1106]]",
        "## The bishop’s castle",
        "That Norman was Roger, bishop of Salisbury, the chief minister of King Henry I. He built a castle where the Gwendraeth Fach falls into the sea, guarding the road to Carmarthen. It was a ringwork, a curved bank of earth with a ditch and a wooden fence, shaped like the letter D with the river cliff as its straight side.[[cite:kw-lloyd-1106,lp-kidwelly-coflein]] That first line was never lost. When the great stone castle came to be built, its outer wall followed the curve of the bishop’s bank.[[cite:lp-kidwelly-coflein]]",
        "Around the castle grew a borough of Norman, English and Flemish settlers, who before 1115 had their own church of St Mary. Bishop Roger also gave the church to the monks of Sherborne in Dorset, his old cathedral town, and a small Benedictine priory was founded beside it. The foundation charter was issued from Kidwelly Castle itself.[[cite:kw-lloyd-1106,g03-coflein-kidwelly-church]] The priory church still stands below the castle as St Mary’s, with its tall broach spire. It is listed as the largest parish church in south-west Wales (Dyfed).[[cite:g03-coflein-kidwelly-church]]",
        "Before Henry I died the lordship passed from the bishop to Maurice of London, whose family held Ogmore in Glamorgan.[[cite:kw-lloyd-1106]] Gerald of Wales, who came this way in 1188, says that Maurice kept a forest near the castle full of deer and guarded his venison closely. His wife wanted the deer thinned. She told him that they were killing the sheep on his pastures by the sea, and she had wool put inside two dead stags to prove it, until he set his hounds on them.[[cite:kw-gerald-park]]",
        "## Gwenllian, 1136",
        "When Henry I died at the end of 1135, the Welsh rose all across the south. Gruffudd ap Rhys, the heir of the old kings of Deheubarth, rode north to Gwynedd for help. While he was away his wife Gwenllian, daughter of King Gruffudd ap Cynan, raised an army and marched against Kidwelly.[[cite:b3f-lloyd-1136,pm-gwenllian-dwb]] Gerald of Wales called her ‘like the queen of the Amazons, and a second Penthesilea’. Against her came Maurice de Londres and Geoffrey, the bishop’s constable. Her son Morgan was killed and her son Maelgwn taken prisoner, and Gwenllian herself fell, with many of her followers.[[cite:g04-gerald-kidwelly]]",
        "The field where she fell, about a mile north-east of the castle, is still called Maes Gwenllian, a name already written down in a deed of 1432. Her monument stands near the castle gatehouse.[[cite:g04-coflein-maesgwenllian,g04-cadw-kidwelly-more]] Her story, and the battle, each have their own page on this site. Her rising was not the end of the matter. Within months her brothers Owain and Cadwaladr and her husband had won the great victory of Crug Mawr near Cardigan.[[cite:bt-lloyd-crug]]",
        "## The sons of Gwenllian",
        "Her sons grew up to take back what had been lost. In 1150 their elder half-brother Cadell, who held Carmarthen, laid waste the country around Cydweli to protect his new capital.[[cite:kw-lloyd-1150,kw-brut-1149]] The next year Maredudd and Rhys, the young sons of Gwenllian, used their hold over Cydweli to cross the Llwchwr into Gower and destroy the castle that guarded the crossing.[[cite:kw-lloyd-1150]]",
        "Rhys became the Lord Rhys, the greatest Welsh ruler of his age. Cadw writes that he captured Kidwelly Castle in 1159, the castle his mother had marched against, and that Henry II recognised him as ruler of the region.[[cite:g04-cadw-kidwelly-more]] In 1190 the chronicle says simply, ‘That year the lord Rhys built the castle of Cydweli.’ J. E. Lloyd explains that he had already taken the district from its Norman lord, William of London, Maurice’s son, and now rebuilt the ruined fortress at its centre.[[cite:g04-bj-1189,kw-lloyd-1190]]",
        "## The princes’ wars",
        "After the Lord Rhys died in 1197, Kidwelly was in Norman hands again by 1201.[[cite:kw-cadw-lb]] That July, Maredudd, one of the Lord Rhys’s sons and lord of Llandovery, was killed in Carnwyllion by the men of William of London. He was buried at Kidwelly.[[cite:kw-lloyd-1201]]",
        "In 1215 the Welsh struck back. Rhys Ieuanc, the Lord Rhys’s grandson, gathered ‘an army of vast magnitude’, took Cydweli and Carnwyllion and burned the castle. That December Llywelyn the Great led the princes of all Wales south. Carmarthen surrendered in five days, and Kidwelly, Llansteffan, St Clears, Laugharne, Narberth and Newport followed, in weather so fine, says the chronicle, that its like had never been seen.[[cite:kw-brut-1215,kw-lloyd-1215]] At the great sharing of the south at Aberdyfi in 1216, Cydweli and Carnwyllion went to Rhys Gryg, the Lord Rhys’s son.[[cite:kw-brut-1215]] In 1220 Llywelyn, then at peace with the king, persuaded Rhys Gryg to hand Kidwelly back to Hawise of London, the heiress of the old lords.[[cite:kw-lloyd-1220]]",
        "The princes came again in 1223. When William Marshal, earl of Pembroke, took Cardigan and Carmarthen, Llywelyn sent his son Gruffudd south with a great army. Hearing that the earl meant to come to Cydweli, Gruffudd marched there with the nobility of Wales and burned the town. The two armies fought beyond Carmarthen bridge for most of a day, until both drew back to their tents.[[cite:kw-brut-1223]] In 1231 Llywelyn the Great swept through the March, and the chronicle says that he went to the castles of Neath and Cydweli ‘and cast them to the ground’.[[cite:kw-brut-1231,g05-lloyd-1220]]",
        "In 1244 Hawise married her second husband, Patrick de Chaworth, and Kidwelly came to the family who would build the castle we see.[[cite:kw-lloyd-1244]] But the Welsh had not finished. In February and March 1257 the army of Llywelyn ap Gruffudd won the Welsh of Gower, Kidwelly and Carnwyllion to his side.[[cite:g05-lloyd-1256]] In 1258 the Welsh camped before Kidwelly and burned the houses before the castle, and when Patrick de Chaworth and Maredudd ap Rhys came out from Carmarthen against them, the Welsh won after a mighty battle near the bridge.[[cite:g78-coflein-kidwelly1258]] That September Patrick attacked the Welsh leaders at a meeting in Emlyn, and in the rout that followed the lord of Kidwelly was slain.[[cite:kw-lloyd-1258,kw-brut-1277]]",
        "## The castle within a castle",
        "Patrick’s son Pain de Chaworth went on crusade, and when he came home in 1273 he rebuilt the inner ward in stone. In the war of 1277 he led the king’s army into Carmarthen and Ceredigion.[[cite:kw-cadw-lb,kw-brut-1277]] By the 1280s Pain and his brother had raised the ‘castle within a castle’ that still stands today.[[cite:g70-cadw-kidwelly-visit]]",
        "The heart of it is a square inner ward, eighty yards across, with a round tower at each corner. G. T. Clark measured them in 1884: each tower is thirty feet across, with walls nine feet thick, and stands forty-four feet high, its stair turret rising to fifty-three.[[cite:kw-clark-inner]] Round the inner ward runs a lower outer ward in a half circle, following the line of the bishop’s old bank, with the cliff and the river guarding the east. Clark called it a castle of the concentric kind, ‘slightly modified from the perfect examples of Beaumaris and Caerphilly’.[[cite:kw-clark-site,kw-cadw-lb]]",
        "Inside the inner ward stood the lord’s hall, sixty feet long, added about 1298, and a chapel that juts out from the south-east tower over the steep slope to the river. The outer face of the chapel tower is fifty-six feet high, though from inside the ward it rises only twenty. Its chapel is lit by narrow trefoiled windows and still has its piscina for washing the holy vessels.[[cite:kw-cadw-lb,kw-clark-inner]] In the south-west corner a great kitchen had a fireplace at each end, and a narrow door within a wider arch so that servants could carry out the dishes.[[cite:kw-clark-inner]]",
        "## The great gatehouse",
        "In 1283 Kidwelly passed to a little girl, Matilda de Chaworth, who in 1291 was promised in marriage to Henry, nephew of King Edward I. So the castle came to the house of Lancaster.[[cite:kw-cadw-lb]] Under Henry and his son, the first Duke of Lancaster, the outer ward got its stone wall and towers in the early 1300s, and work began on a great new gatehouse to the south.[[cite:kw-cadw-lb]]",
        "Clark thought it ‘a fine pile of building’. It is eighty feet broad, fifty deep and sixty-two high. Its gateway runs between two round towers, with a portcullis at each end and gates that opened inwards, so that it could be held against an enemy from either side. Above the gate are guard rooms and a great chamber with a fireplace, and from its north-west corner a watch tower, the Pigwn or beacon, rises ninety-three feet above the court and looks out over sea and land.[[cite:kw-clark-gate]]",
        "The gatehouse was still unfinished when war came again. In 1403 Henry Dwn of Kidwelly and his son, fighting for Owain Glyndŵr, attacked the castle in June and again on 13 August, and later in the year they came once more with French and Breton soldiers.[[cite:g20-ogs-pembs,k5-ogs-1403]] The walls were damaged and the town around was laid waste, but the forces of Owain could not break through the gatehouse.[[cite:b3h-wylie-kidwelly,g70-cadw-kidwelly-visit]] The siege has its own page. The gatehouse was finished at last in 1422.[[cite:kw-cadw-lb]]",
        "## Lancaster and the Tudors",
        "Through the Lancaster line Kidwelly came to the Crown. When the Duke of Lancaster’s grandson took the throne as Henry IV in 1399, the castle passed into royal hands, and the estates of the Duchy of Lancaster, Kidwelly among them, stayed with the Crown.[[cite:kw-cadw-lb,kw-clark-date]] The town’s own rights grew from the Duchy, and four of its old charters are sealed with the Duchy’s seal.[[cite:kw-lewis]]",
        "After Bosworth in 1485, Henry VII gave the castle and lordship to Sir Rhys ap Thomas, to whom he owed so much.[[cite:kw-lewis]] Rhys and his family made it a great house. A new kitchen was built about 1500, and two long gabled halls were raised in the outer ward. They are the Tudor buildings you can still see.[[cite:kw-cadw-lb]] When Rhys’s grandson Rhys ap Gruffudd fell in 1531, Kidwelly went back to the Crown.[[cite:kw-cadw-lb,kw-lewis]]",
        "## Ruin and rescue",
        "By the early 1600s the castle was decaying. In 1630 it was sold to the Vaughans of Golden Grove, who owned it for almost three hundred years, and it then came to the Earls of Cawdor.[[cite:kw-cadw-lb,kw-lewis]] It was dismantled and its timber and iron taken away, but none of its towers or walls was ever blown up, which is why so much of it stands.[[cite:kw-clark-gate]] In 1927 the Earl of Cawdor gave the castle to the state, and in 1930 and 1931 Sir Cyril Fox and C. A. R. Radford dug there to learn how it was built.[[cite:kw-cadw-lb]]",
        "## Visiting today",
        "Kidwelly is cared for by Cadw. It opens every day except over Christmas and New Year, from 9.30 in the morning in the summer months and from 10 in the winter, and there is a car park close by and an exhibition inside the walls.[[cite:kw-cadw-visit]] You can walk the wall walks, climb the main tower to an open viewpoint on its roof, and look down on the town, the priory church and the river.[[cite:kw-cadw-visit]] Filmgoers know it too: it is the castle in the very first scene of Monty Python and the Holy Grail.[[cite:g70-cadw-kidwelly-visit]]",
        "Before you leave, stand by the gatehouse at Gwenllian’s memorial stone. Cadw calls her a powerful symbol of resistance, resilience and leadership.[[cite:g04-cadw-gwenllian]] This castle was built to hold down her people, and they never stopped coming back for it.",
        "## More on Kidwelly",
        "-> person-gwenllian.html | Gwenllian ferch Gruffudd, the warrior princess",
        "-> battle-maes-gwenllian.html | The battle of Maes Gwenllian, 1136",
        "-> event-gwenllian-and-the-great-revolt.html | The great revolt of 1136–1137",
        "-> battle-kidwelly.html | Glyndŵr’s siege of Kidwelly, 1403",
        "-> town-kidwelly.html | The town of Kidwelly",
        "-> place-kidwelly-tinplate.html | The Kidwelly tinplate works",
        "-> place-stones-of-mynydd-llangyndeyrn.html | The cromlechs and standing stones of Mynydd Llangyndeyrn",
    ],
    cy=[
        "Mae Castell Cydweli yn codi ar glogwyn creigiog uwchben y Wendraeth Fach, lle mae’r afon fach yn cwrdd â’r llanw ar ei ffordd i Fae Caerfyrddin. Mae Cadw yn ei restru yn un o gestyll gorau Cymru, ac ychydig o gestyll yn unman sy’n cario cymaint o stori’r Cymry. Esgob Normanaidd a’i cododd, tywysoges Gymreig a orymdeithiodd yn ei erbyn, ac enillodd tywysogion Cymru ef yn ôl dro ar ôl tro dros ddau gan mlynedd. Gwarchaeodd gwŷr Owain Glyndŵr arno, ac ar eu hôl daeth i arwr y Tuduriaid, Syr Rhys ap Thomas. Rwyf wedi ceisio adrodd yr holl hanes yma, o’r gwrthglawdd cyntaf hyd at y castell y gallwch gerdded drwyddo heddiw.[[cite:kw-cadw-lb,lp-kidwelly-coflein]]",
        "|| Codwyd | Tua 1106, gan yr Esgob Roger o Gaersallog; ei ailgodi mewn carreg o’r 1270au[[cite:kw-cadw-lb]]",
        "|| Gorymdaith Gwenllian | 1136[[cite:pm-gwenllian-dwb]]",
        "|| Yn nwylo’r Cymry | Yr Arglwydd Rhys o tua 1159; Rhys Ieuanc a Rhys Gryg yn 1215; Llywelyn Fawr yn 1231[[cite:kw-cadw-lb,kw-brut-1215]]",
        "|| Gwarchae | 1403, yng ngwrthryfel Owain Glyndŵr[[cite:kw-cadw-lb]]",
        "|| Yng ngofal | Cadw[[cite:kw-cadw-visit]]",
        "## Y lle a’i enw",
        "Roedd Cydweli yn un o dri chwmwd cantref Eginog, ac ymestynnai’r arglwyddiaeth a gymerodd ei henw yn ddiweddarach o afon Llwchwr hyd afon Tywi. Saif y castell wyth deg i gan troedfedd uwchben yr afon, ar y lan dde serth, fel ei fod yn edrych i lawr ar y dref a’r hen briordy dros y dŵr. Safai ar yr hen ffordd o Lwchwr i Gaerfyrddin, un filltir ar ddeg o’r tŵr yn Llwchwr a naw o Gaerfyrddin.[[cite:kw-clark-site]] Cymraeg yw’r enw. Credai cyfieithydd Gerallt Gymro ei fod yn dod o ‘cyd’, uniad, gan fod y ddwy afon, y Wendraeth Fawr a’r Wendraeth Fach, yn cyrraedd y môr gerllaw, er bod gan Leland, y teithiwr o oes y Tuduriaid, stori ei hun am gath a gysgai mewn derwen.[[cite:kw-gerald-park]]",
        "Ymhell cyn unrhyw gastell, tir Cymreig oedd Cydweli, rhan o hen deyrnas Deheubarth, a dioddefodd gyda gweddill y de pan ddaeth y Normaniaid. Dywed Brut y Tywysogion, cronicl y tywysogion, i’r ‘Ffrancod anrheithio Gŵyr, Cydweli ac Ystrad Tywi’ yn y 1090au, ‘ac arhosodd y gwledydd yn ddiffeithwch’.[[cite:kw-brut-1093]] Am rai blynyddoedd wedi 1100 gadawodd y brenin Gydweli yn nwylo arglwydd Cymreig, Hywel ap Goronwy, ond pan laddwyd Hywel yn 1106 rhoddwyd y cwmwd i Norman.[[cite:kw-lloyd-1106]]",
        "## Castell yr esgob",
        "Y Norman hwnnw oedd Roger, esgob Caersallog, prif weinidog y Brenin Harri I. Cododd gastell lle mae’r Wendraeth Fach yn llifo i’r môr, yn gwarchod y ffordd i Gaerfyrddin. Cylchwaith ydoedd, clawdd crwm o bridd â ffos a ffens bren, ar ffurf y llythyren D a’r clogwyn uwchben yr afon yn ochr syth iddi.[[cite:kw-lloyd-1106,lp-kidwelly-coflein]] Ni chollwyd y llinell gyntaf honno erioed. Pan godwyd y castell carreg mawr, dilynodd ei fur allanol dro hen glawdd yr esgob.[[cite:lp-kidwelly-coflein]]",
        "O gwmpas y castell tyfodd bwrdeistref o wladychwyr Normanaidd, Seisnig a Fflemaidd, a oedd cyn 1115 â’u heglwys eu hunain, y Santes Fair. Rhoddodd yr Esgob Roger yr eglwys hefyd i fynachod Sherborne yn Dorset, hen dref ei eglwys gadeiriol, a sefydlwyd priordy Benedictaidd bychan wrth ei hochr. Cyhoeddwyd y siarter sefydlu o Gastell Cydweli ei hun.[[cite:kw-lloyd-1106,g03-coflein-kidwelly-church]] Mae eglwys y priordy yn sefyll o hyd islaw’r castell fel Eglwys y Santes Fair, â’i meindwr broch tal. Fe’i rhestrir fel yr eglwys blwyf fwyaf yn ne-orllewin Cymru.[[cite:g03-coflein-kidwelly-church]]",
        "Cyn marw Harri I aeth yr arglwyddiaeth o’r esgob i Maurice o Lundain, yr oedd ei deulu’n dal Ogwr ym Morgannwg.[[cite:kw-lloyd-1106]] Mae Gerallt Gymro, a ddaeth y ffordd hon yn 1188, yn adrodd bod Maurice yn cadw coedwig yn llawn ceirw ger y castell, ac yn gwarchod ei gig carw’n glòs. Roedd ei wraig am weld llai o geirw. Dywedodd wrtho eu bod yn lladd y defaid ar ei borfeydd ger y môr, a rhoddodd wlân y tu mewn i ddau garw marw i’w brofi, nes iddo ollwng ei helgwn arnynt.[[cite:kw-gerald-park]]",
        "## Gwenllian, 1136",
        "Pan fu farw Harri I ar ddiwedd 1135, cododd y Cymry ar draws y de i gyd. Marchogodd Gruffudd ap Rhys, etifedd hen frenhinoedd Deheubarth, i’r gogledd i Wynedd i geisio cymorth. Tra oedd i ffwrdd cododd ei wraig Gwenllian, merch y Brenin Gruffudd ap Cynan, fyddin a gorymdeithio yn erbyn Cydweli.[[cite:b3f-lloyd-1136,pm-gwenllian-dwb]] Galwodd Gerallt Gymro hi ‘fel brenhines yr Amasoniaid, ac ail Penthesilea’. Yn ei herbyn daeth Maurice de Londres a Geoffrey, cwnstabl yr esgob. Lladdwyd ei mab Morgan a chymerwyd ei mab Maelgwn yn garcharor, a syrthiodd Gwenllian ei hun, gyda llawer o’i dilynwyr.[[cite:g04-gerald-kidwelly]]",
        "Gelwir y maes lle syrthiodd, tua milltir i’r gogledd-ddwyrain o’r castell, yn Faes Gwenllian o hyd, enw a ysgrifennwyd eisoes mewn gweithred o 1432. Mae ei chofeb yn sefyll ger porthdy’r castell.[[cite:g04-coflein-maesgwenllian,g04-cadw-kidwelly-more]] Mae gan ei stori hi, a’r frwydr, eu tudalennau eu hunain ar y wefan hon. Nid dyna ddiwedd y mater. O fewn misoedd roedd ei brodyr Owain a Chadwaladr a’i gŵr wedi ennill buddugoliaeth fawr Crug Mawr ger Aberteifi.[[cite:bt-lloyd-crug]]",
        "## Meibion Gwenllian",
        "Tyfodd ei meibion i adennill yr hyn a gollwyd. Yn 1150 anrheithiodd eu hanner brawd hŷn Cadell, a ddaliai Gaerfyrddin, y wlad o gwmpas Cydweli i ddiogelu ei brifddinas newydd.[[cite:kw-lloyd-1150,kw-brut-1149]] Y flwyddyn ganlynol defnyddiodd Maredudd a Rhys, meibion ifanc Gwenllian, eu gafael ar Gydweli i groesi’r Llwchwr i Ŵyr a dinistrio’r castell a warchodai’r rhyd.[[cite:kw-lloyd-1150]]",
        "Daeth Rhys yn Arglwydd Rhys, rheolwr Cymreig mwyaf ei oes. Mae Cadw yn adrodd iddo gipio Castell Cydweli yn 1159, y castell y gorymdeithiodd ei fam yn ei erbyn, ac i Harri II ei gydnabod yn rheolwr y fro.[[cite:g04-cadw-kidwelly-more]] Yn 1190 dywed y cronicl yn syml, ‘Y flwyddyn honno cododd yr Arglwydd Rhys gastell Cydweli.’ Mae J. E. Lloyd yn egluro ei fod eisoes wedi cipio’r fro oddi ar ei harglwydd Normanaidd, William o Lundain, mab Maurice, a’i fod yn awr yn ailgodi’r gaer adfeiliedig yn ei chanol.[[cite:g04-bj-1189,kw-lloyd-1190]]",
        "## Rhyfeloedd y tywysogion",
        "Wedi marw’r Arglwydd Rhys yn 1197, roedd Cydweli yn nwylo’r Normaniaid eto erbyn 1201.[[cite:kw-cadw-lb]] Y mis Gorffennaf hwnnw lladdwyd Maredudd, un o feibion yr Arglwydd Rhys ac arglwydd Llanymddyfri, yng Ngharnwyllion gan wŷr William o Lundain. Fe’i claddwyd yng Nghydweli.[[cite:kw-lloyd-1201]]",
        "Yn 1215 trawodd y Cymry’n ôl. Casglodd Rhys Ieuanc, ŵyr yr Arglwydd Rhys, ‘fyddin fawr dros ben’, cipio Cydweli a Charnwyllion a llosgi’r castell. Y mis Rhagfyr hwnnw arweiniodd Llywelyn Fawr dywysogion Cymru gyfan tua’r de. Ildiodd Caerfyrddin ymhen pum niwrnod, a dilynodd Cydweli, Llansteffan, Sanclêr, Talacharn, Arberth a Threfdraeth, mewn tywydd mor deg, medd y cronicl, na welwyd ei debyg erioed.[[cite:kw-brut-1215,kw-lloyd-1215]] Yn rhaniad mawr y de yn Aberdyfi yn 1216, aeth Cydweli a Charnwyllion i Rys Gryg, mab yr Arglwydd Rhys.[[cite:kw-brut-1215]] Yn 1220 perswadiodd Llywelyn, a oedd mewn heddwch â’r brenin bryd hynny, Rys Gryg i roi Cydweli yn ôl i Hawise o Lundain, aeres yr hen arglwyddi.[[cite:kw-lloyd-1220]]",
        "Daeth y tywysogion eto yn 1223. Pan gipiodd William Marshal, iarll Penfro, Aberteifi a Chaerfyrddin, anfonodd Llywelyn ei fab Gruffudd i’r de â byddin fawr. Pan glywodd fod yr iarll yn bwriadu dod i Gydweli, gorymdeithiodd Gruffudd yno gyda gwyrda Cymru a llosgi’r dref. Ymladdodd y ddwy fyddin y tu hwnt i bont Caerfyrddin am y rhan fwyaf o ddiwrnod, nes i’r ddwy dynnu’n ôl i’w pebyll.[[cite:kw-brut-1223]] Yn 1231 ysgubodd Llywelyn Fawr drwy’r Mers, ac mae’r cronicl yn dweud iddo fynd at gestyll Nedd a Chydweli ‘a’u bwrw i’r llawr’.[[cite:kw-brut-1231,g05-lloyd-1220]]",
        "Yn 1244 priododd Hawise ei hail ŵr, Patrick de Chaworth, a daeth Cydweli i’r teulu a fyddai’n codi’r castell a welwn ni.[[cite:kw-lloyd-1244]] Ond nid oedd y Cymry wedi gorffen. Ym mis Chwefror a mis Mawrth 1257 enillodd byddin Llywelyn ap Gruffudd Gymry Gŵyr, Cydweli a Charnwyllion i’w ochr.[[cite:g05-lloyd-1256]] Yn 1258 gwersyllodd y Cymry o flaen Cydweli a llosgi’r tai o flaen y castell, a phan ddaeth Patrick de Chaworth a Maredudd ap Rhys allan o Gaerfyrddin yn eu herbyn, enillodd y Cymry wedi brwydr nerthol ger y bont.[[cite:g78-coflein-kidwelly1258]] Y mis Medi hwnnw ymosododd Patrick ar arweinwyr y Cymry mewn cyfarfod yn Emlyn, ac yn y chwalfa a ddilynodd lladdwyd arglwydd Cydweli.[[cite:kw-lloyd-1258,kw-brut-1277]]",
        "## Castell o fewn castell",
        "Aeth mab Patrick, Pain de Chaworth, ar groesgad, a phan ddaeth adref yn 1273 ailgododd y ward fewnol mewn carreg. Yn rhyfel 1277 arweiniodd fyddin y brenin i Gaerfyrddin a Cheredigion.[[cite:kw-cadw-lb,kw-brut-1277]] Erbyn yr 1280au roedd Pain a’i frawd wedi codi’r ‘castell o fewn castell’ sy’n sefyll hyd heddiw.[[cite:g70-cadw-kidwelly-visit]]",
        "Ei galon yw ward fewnol sgwâr, wyth deg llath ar draws, â thŵr crwn ym mhob cornel. Mesurodd G. T. Clark hwy yn 1884: mae pob tŵr yn ddeg troedfedd ar hugain ar draws, â muriau naw troedfedd o drwch, ac yn sefyll pedair troedfedd a deugain o uchder, a’i dyred grisiau’n codi i dair a hanner cant.[[cite:kw-clark-inner]] O gwmpas y ward fewnol rhed ward allanol is mewn hanner cylch, yn dilyn llinell hen glawdd yr esgob, a’r clogwyn a’r afon yn gwarchod y dwyrain. Galwodd Clark ef yn gastell o’r math consentrig, ‘wedi’i addasu ychydig o enghreifftiau perffaith Biwmares a Chaerffili’.[[cite:kw-clark-site,kw-cadw-lb]]",
        "Y tu mewn i’r ward fewnol safai neuadd yr arglwydd, chwe deg troedfedd o hyd, a ychwanegwyd tua 1298, a chapel sy’n ymwthio o’r tŵr de-ddwyreiniol dros y llethr serth at yr afon. Mae wyneb allanol tŵr y capel yn bum deg chwe throedfedd o uchder, er mai dim ond ugain troedfedd y mae’n codi o’r tu mewn i’r ward. Goleuir ei gapel gan ffenestri cul teirdalennog, ac mae ei bisgina ar gyfer golchi’r llestri sanctaidd yno o hyd.[[cite:kw-cadw-lb,kw-clark-inner]] Yn y gornel dde-orllewinol roedd gan gegin fawr le tân ym mhob pen, a drws cul o fewn bwa lletach fel y gallai gweision gario’r seigiau allan.[[cite:kw-clark-inner]]",
        "## Y porthdy mawr",
        "Yn 1283 aeth Cydweli i ferch fach, Matilda de Chaworth, a addawyd yn 1291 yn wraig i Harri, nai’r Brenin Edward I. Felly daeth y castell i dŷ Caerhirfryn.[[cite:kw-cadw-lb]] Dan Harri a’i fab, Dug cyntaf Caerhirfryn, cafodd y ward allanol ei mur carreg a’i thyrau ar ddechrau’r 1300au, a dechreuwyd ar borthdy newydd mawr i’r de.[[cite:kw-cadw-lb]]",
        "Credai Clark ei fod yn ‘adeilad gwych’. Mae’n wyth deg troedfedd o led, hanner cant o ddyfnder a chwe deg dwy o uchder. Mae ei borth yn rhedeg rhwng dau dŵr crwn, â phorthcwlis ym mhob pen a phyrth a agorai i mewn, fel y gellid ei ddal yn erbyn gelyn o’r naill ochr. Uwchben y porth mae ystafelloedd gwylwyr ac ystafell fawr â lle tân, ac o’i gornel ogledd-orllewinol mae tŵr gwylio, y Pigwn, yn codi naw deg tair troedfedd uwchben y cwrt ac yn edrych allan dros fôr a thir.[[cite:kw-clark-gate]]",
        "Nid oedd y porthdy wedi’i orffen pan ddaeth rhyfel eto. Yn 1403 ymosododd Henry Dwn o Gydweli a’i fab, a ymladdai dros Owain Glyndŵr, ar y castell ym mis Mehefin ac eto ar 13 Awst, ac yn ddiweddarach yn y flwyddyn daethant unwaith eto gyda milwyr o Ffrainc a Llydaw.[[cite:g20-ogs-pembs,k5-ogs-1403]] Difrodwyd y muriau ac anrheithiwyd y dref o’i chwmpas, ond ni allai lluoedd Owain dorri drwy’r porthdy.[[cite:b3h-wylie-kidwelly,g70-cadw-kidwelly-visit]] Mae gan y gwarchae ei dudalen ei hun. Gorffennwyd y porthdy o’r diwedd yn 1422.[[cite:kw-cadw-lb]]",
        "## Caerhirfryn a’r Tuduriaid",
        "Drwy linach Caerhirfryn daeth Cydweli i’r Goron. Pan gipiodd ŵyr Dug Caerhirfryn yr orsedd fel Harri IV yn 1399, aeth y castell i ddwylo’r brenin, ac arhosodd ystadau Dugiaeth Caerhirfryn, Cydweli yn eu plith, gyda’r Goron.[[cite:kw-cadw-lb,kw-clark-date]] Tyfodd hawliau’r dref ei hun o’r Ddugiaeth, ac mae pedair o’i hen siarteri dan sêl y Ddugiaeth.[[cite:kw-lewis]]",
        "Wedi Bosworth yn 1485, rhoddodd Harri VII y castell a’r arglwyddiaeth i Syr Rhys ap Thomas, yr oedd mor ddyledus iddo.[[cite:kw-lewis]] Gwnaeth Rhys a’i deulu ef yn blasty mawr. Codwyd cegin newydd tua 1500, a chodwyd dwy neuadd hir dalcennog yn y ward allanol. Dyma’r adeiladau Tuduraidd y gallwch eu gweld o hyd.[[cite:kw-cadw-lb]] Pan gwympodd ŵyr Rhys, Rhys ap Gruffudd, yn 1531, aeth Cydweli yn ôl i’r Goron.[[cite:kw-cadw-lb,kw-lewis]]",
        "## Adfail ac achub",
        "Erbyn dechrau’r 1600au roedd y castell yn dadfeilio. Yn 1630 fe’i gwerthwyd i Fychaniaid y Gelli Aur, a fu’n berchen arno am bron dri chan mlynedd, ac yna daeth i Ieirll Cawdor.[[cite:kw-cadw-lb,kw-lewis]] Fe’i datgymalwyd a mynd â’i goed a’i haearn ymaith, ond ni chwythwyd yr un o’i dyrau na’i furiau erioed, a dyna pam y mae cymaint ohono’n sefyll.[[cite:kw-clark-gate]] Yn 1927 rhoddodd Iarll Cawdor y castell i’r wladwriaeth, ac yn 1930 a 1931 bu Syr Cyril Fox a C. A. R. Radford yn cloddio yno i ddysgu sut y’i codwyd.[[cite:kw-cadw-lb]]",
        "## Ymweld heddiw",
        "Cadw sy’n gofalu am Gydweli. Mae ar agor bob dydd ac eithrio dros y Nadolig a’r Flwyddyn Newydd, o 9.30 y bore yn fisoedd yr haf ac o 10 yn y gaeaf, ac mae maes parcio gerllaw ac arddangosfa o fewn y muriau.[[cite:kw-cadw-visit]] Gallwch gerdded rhodfeydd y muriau, dringo’r prif dŵr i olygfan agored ar ei do, ac edrych i lawr ar y dref, eglwys y priordy a’r afon.[[cite:kw-cadw-visit]] Mae gwylwyr ffilm yn ei adnabod hefyd: dyma’r castell yng ngolygfa gyntaf un Monty Python and the Holy Grail.[[cite:g70-cadw-kidwelly-visit]]",
        "Cyn gadael, sefwch ger y porthdy wrth garreg goffa Gwenllian. Mae Cadw yn ei galw’n symbol grymus o wrthsafiad, dycnwch ac arweiniad.[[cite:g04-cadw-gwenllian]] Codwyd y castell hwn i gadw ei phobl dan draed, ac ni pheidiasant erioed â dod yn ôl amdano.",
        "## Rhagor am Gydweli",
        "-> person-gwenllian.html | Gwenllian ferch Gruffudd, y dywysoges ryfelgar",
        "-> battle-maes-gwenllian.html | Brwydr Maes Gwenllian, 1136",
        "-> event-gwenllian-and-the-great-revolt.html | Gwrthryfel mawr 1136–1137",
        "-> battle-kidwelly.html | Gwarchae Glyndŵr ar Gydweli, 1403",
        "-> town-kidwelly.html | Tref Cydweli",
        "-> place-kidwelly-tinplate.html | Gwaith tunplat Cydweli",
        "-> place-stones-of-mynydd-llangyndeyrn.html | Cromlechi a meini hirion Mynydd Llangyndeyrn",
    ],
)
