"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b04:
Carmarthen Castle (new place "carmarthen-castle"), Coity Castle (new place "coity-castle"), Kenfig Castle (new place
"kenfig-castle") and Llandovery Castle (place id "llanymddyfri", place-llanymddyfri.html). Same format as src/place_long.py.
The old LONG/GROW/ADD text for Llanymddyfri was rewritten whole here and taken out of place_long_glyndwr_b.py,
place_grow_glyndwr_b.py and five_b29a.py (their CITES stay).

New sources, prefix cb04-, each opened and read on 30 November 2026: Neil Ludlow, Carmarthen Castle / Castell Caerfyrddin
(Carmarthenshire County Council, 2007, the Heneb booklet); Heneb's historic landscape pages for Carmarthen and for Kenfig and
Margam Burrows; J. E. Lloyd, A History of Wales (1911), vol. II; Samuel Lewis, A Topographical Dictionary of Wales (1849,
British History Online: Carmarthen, Coyty, Kenvig); J. R. Phillips, Memoirs of the Civil War in Wales (1874), vol. I; Gerald
of Wales, Itinerary (Hoare's translation, Everyman edition); G. T. Clark, Mediaeval Military Architecture in England (1884),
vol. I (Coyty); The Itinerary in Wales of John Leland (ed. Toulmin Smith, 1906); Annales de Margan in Annales Monastici, vol. I
(Rolls Series, 1864); Brut y Tywysogion (ed. John Williams ab Ithel, 1860); the Chronicle of Adam of Usk (ed. E. Maunde Thompson, 1904); Cadw's visitor page for Coity Castle.
Older keys are reused for what their notes say. Left out for want of a source: the death of Edmund Tudor (the sources
differ on Carmarthen or Pembroke), and any Llywelyn Bren attack on Kenfig.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_LUD = ("Neil Ludlow (Carmarthenshire County Council, 2007); Heneb", "Neil Ludlow (Cyngor Sir Caerfyrddin, 2007); Heneb")
_LUDU = "https://heneb.org.uk/wp-content/uploads/2024/11/carmarthencastle.pdf"
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LLOYDU = _AO + "historyofwalesfr02lloyuoft"
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_HEN = ("Heneb, the Trust for Welsh Archaeology", "Heneb, Ymddiriedolaeth Archaeoleg Cymru")
_CLARK = ("G. T. Clark (London: Wyman, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman, 1884); Internet Archive")
_LEL = ("John Leland, ed. Lucy Toulmin Smith (London: George Bell, 1906); Internet Archive",
        "John Leland, gol. Lucy Toulmin Smith (Llundain: George Bell, 1906); Internet Archive")
_LELU = _AO + "itineraryinwales00lelauoft"
_MARG = ("ed. H. R. Luard, Annales Monastici, vol. I (Rolls Series, 1864); Internet Archive",
         "gol. H. R. Luard, Annales Monastici, cyf. I (Cyfres y Rholiau, 1864); Internet Archive")

# ---------- Carmarthen ----------
_s("cb04-ludlow-early", "Ludlow, Carmarthen Castle", "Ludlow, Castell Caerfyrddin",
   "Carmarthen Castle / Castell Caerfyrddin, pp. 4–7: Military history; the early years", *_LUD,
   "Carmarthen has origins as the Roman Moridunum, making it the oldest town in Wales; Henry I ordered the castle built in "
   "about 1106 as a royal foothold in Wales, on a steep bluff above the Tywi and its bridging point, with an earthen motte; "
   "the river was navigable to here, so the castle and the town settled outside its gates by 1116 could be supplied by sea; "
   "the timber castle was burnt by the Welsh in 1116; a small lordship surrounded it by 1130; in 1137 it was taken and held by "
   "the Welsh; it was back in Norman hands by 1159 but was threatened again and again by the Lord Rhys from Dinefwr, and by "
   "his death in 1197 only Carmarthen and Pembroke were left to the Normans; a motte and two baileys of timber; rebuilt in 1145 "
   "and again by the Welsh in 1150; in 1181–3 Henry II spent £170, perhaps on stone, and the foundations of a round tower were "
   "found on the motte; in 1215 the Welsh took it and ‘razed it to the ground’, so it was still mainly of timber.",
   "Mae gwreiddiau Caerfyrddin yn Moridunum y Rhufeiniaid, sy’n ei gwneud yn dref hynaf Cymru; gorchmynnodd Harri I godi’r "
   "castell tua 1106 yn droedle brenhinol yng Nghymru, ar glogwyn serth uwchben Tywi a’i man croesi, gyda thomen bridd; gellid "
   "hwylio’r afon hyd yma, felly gellid cyflenwi’r castell a’r dref a godwyd wrth ei byrth erbyn 1116 o’r môr; llosgwyd y castell "
   "pren gan y Cymry yn 1116; roedd arglwyddiaeth fechan o’i gwmpas erbyn 1130; yn 1137 fe’i cipiwyd a’i ddal gan y Cymry; "
   "roedd yn ôl yn nwylo’r Normaniaid erbyn 1159 ond fe’i bygythiwyd dro ar ôl tro gan yr Arglwydd Rhys o Ddinefwr, ac erbyn ei "
   "farw yn 1197 dim ond Caerfyrddin a Phenfro oedd ar ôl i’r Normaniaid; tomen a dau feili o bren; ailgodwyd yn 1145 ac eto gan "
   "y Cymry yn 1150; yn 1181–3 gwariodd Harri II £170, ar gerrig efallai, a chafwyd sylfeini tŵr crwn ar y domen; yn 1215 "
   "cipiodd y Cymry ef a’i ‘chwalu’n ulw’, felly pren oedd y rhan fwyaf ohono o hyd.", _LUDU)
_s("cb04-ludlow-13c", "Ludlow, Carmarthen Castle", "Ludlow, Castell Caerfyrddin",
   "Carmarthen Castle / Castell Caerfyrddin, pp. 7–9: The 13th century: the stone castle", *_LUD,
   "The Welsh under Llywelyn the Great held Carmarthen until 1223, when William Marshal took it; it was rebuilt in stone soon "
   "afterwards, the walls probably begun by Hubert de Burgh and perhaps complete by 1233, when the town wall was begun and the "
   "castle withstood a three-month siege by the Welsh; later documents name the ‘five towers’ of the inner bailey and a "
   "shell-keep on the motte; Henry III took it back in 1241 and built a King’s Hall and King’s Chamber; Welsh raids struck "
   "Carmarthen in 1244 and 1246; in 1257 an army sent from the castle met the Welsh under Maredudd, grandson of the Lord Rhys, "
   "at Coed Llathen near Llandeilo on 2 June and lost more than 2,000 men, among them its leader Stephen Bauzan; the field names "
   "there include the Field of Death, the Field of Vengeance, the Field of Groans and the Place of Shouting; Edward I’s "
   "campaigns in the south in 1276–7 and 1282–3 were waged from Carmarthen; the royal army under Robert Tibetot was defeated "
   "again near Llandeilo in 1282; the region was made a county, Carmarthenshire, run from the castle.",
   "Daliodd y Cymry dan Lywelyn Fawr Gaerfyrddin hyd 1223, pan gipiodd William Marshal ef; fe’i hailgodwyd o gerrig yn fuan "
   "wedyn, a’r muriau wedi’u dechrau gan Hubert de Burgh fwy na thebyg ac efallai wedi’u gorffen erbyn 1233, pan ddechreuwyd mur y "
   "dref a phan wrthsafodd y castell warchae tri mis gan y Cymry; mae dogfennau diweddarach yn enwi ‘pum tŵr’ y beili mewnol a "
   "gorthwr cragen ar y domen; adfeddiannodd Harri III ef yn 1241 a chodi Neuadd y Brenin a Siambr y Brenin; trawodd cyrchoedd "
   "Cymreig Gaerfyrddin yn 1244 a 1246; yn 1257 cyfarfu byddin o’r castell â’r Cymry dan Faredudd, ŵyr yr Arglwydd Rhys, yng "
   "Nghoed Llathen ger Llandeilo ar 2 Mehefin a cholli dros 2,000 o ddynion, gan gynnwys ei harweinydd Stephen Bauzan; mae enwau’r "
   "caeau yno yn cynnwys Cae Tranc, Cae Dial, Cae Ochain a Chongl y Waedd; o Gaerfyrddin y dygwyd ymgyrchoedd Edward I yn y de yn "
   "1276–7 a 1282–3; trechwyd byddin y brenin dan Robert Tibetot eto ger Llandeilo yn 1282; gwnaed y rhanbarth yn sir, Sir "
   "Gaerfyrddin, a weinyddid o’r castell.", _LUDU)
_s("cb04-ludlow-govt", "Ludlow, Carmarthen Castle", "Ludlow, Castell Caerfyrddin",
   "Carmarthen Castle / Castell Caerfyrddin, pp. 10–15: A centre of government; living conditions; the castle in the landscape", *_LUD,
   "After 1283 Carmarthen Castle was the centre of government for all south Wales, as Caernarfon was for the north, with a "
   "resident Justiciar, a Chamberlain whose exchequer was at the castle, a Constable and, from 1284, a sheriff for the new county; "
   "some deputies came from local Welsh families in the 14th century; in 1287 Rhys ap Maredudd rose and burned Carmarthen ‘to the "
   "gates’ but could not take the castle, and a huge force gathered there to besiege Dryslwyn; Edward I stayed several times and "
   "Richard II stayed on his way to and from Ireland in 1399; there were halls for the king, the knights and the queen, the "
   "mansions of the Justiciar and Chamberlain, stables, kitchens, an armoury, a bakehouse, wine cellars and at least two chapels; "
   "the manor of Llanllwch west of the town fed the castle, the Welsh tenants of the lordship gave the lord’s larder seventeen "
   "cows a year, and huge quantities of French wine came by sea; a new bridge and barbican were added by 1317; garrisoned against "
   "French invasion scares in 1338, 1359, 1367 and 1385; the Laws in Wales Act of 1535 ended its role as a centre of government, though "
   "courts were held there for a century more.",
   "Wedi 1283 Castell Caerfyrddin oedd canolfan llywodraeth de Cymru gyfan, fel Caernarfon i’r gogledd, gyda Phrifustus preswyl, "
   "Siambrlen a’i drysorlys yn y castell, Cwnstabl ac, o 1284, siryf i’r sir newydd; daeth rhai dirprwyon o deuluoedd Cymreig lleol "
   "yn y 14eg ganrif; yn 1287 cododd Rhys ap Maredudd a llosgi Caerfyrddin ‘hyd y pyrth’ ond methu â chipio’r castell, a chasglodd "
   "llu enfawr yno i warchae ar y Dryslwyn; arhosodd Edward I sawl tro ac arhosodd Rhisiart II ar ei ffordd i Iwerddon ac yn ôl yn "
   "1399; roedd neuaddau i’r brenin, y marchogion a’r frenhines, plastai’r Prifustus a’r Siambrlen, stablau, ceginau, arfdy, "
   "popty, selerau gwin ac o leiaf ddau gapel; bwydid y castell gan faenor Llanllwch i’r gorllewin o’r dref, rhoddai tenantiaid "
   "Cymreig yr arglwyddiaeth ddwy fuwch ar bymtheg y flwyddyn i bantri’r arglwydd, a deuai llawer iawn o win Ffrainc ar y môr; "
   "ychwanegwyd pont a rhagfur newydd erbyn 1317; gosodwyd garsiwn ynddo rhag ofn ymosodiad Ffrengig yn 1338, 1359, 1367 a 1385; "
   "daeth Deddf Cyfreithiau yng Nghymru 1535 â’i waith yn ganolfan llywodraeth i ben, er i lysoedd gael eu cynnal yno am ganrif arall.", _LUDU)
_s("cb04-ludlow-later", "Ludlow, Carmarthen Castle", "Ludlow, Castell Caerfyrddin",
   "Carmarthen Castle / Castell Caerfyrddin, pp. 13–15: The 14th–17th centuries: war and government", *_LUD,
   "Glyndŵr fell on south Wales in 1403 and Carmarthen Castle surrendered, but only after the town had been burnt; it was "
   "retaken two months later when Henry IV came in person, and the garrisons he left averaged 300 soldiers, among them Geoffrey "
   "Chaucer’s son Thomas; by 1405 the French had joined Glyndŵr’s cause, and a Welsh and French force of 10,000 marched on "
   "Carmarthen Castle and received its surrender a second time; it was held for nearly a year; afterwards the town walls were "
   "extended and the destroyed gatehouse rebuilt; in the Civil War it was taken by Parliament without resistance in 1644, soon "
   "recaptured and perhaps strengthened; an earthwork rampart was thrown round the town, of which ‘The Bulwarks’ survive, the only "
   "defence of its kind left in Britain; after the king’s defeat in 1645 the castle surrendered to Parliament and appears to have "
   "been slighted on Cromwell’s orders, and in 1660 it was reported ‘quite demolished’.",
   "Ymosododd Glyndŵr ar dde Cymru yn 1403 ac ildiodd Castell Caerfyrddin, ond dim ond wedi llosgi’r dref; fe’i hailgipiwyd "
   "ddeufis wedyn pan ddaeth Harri IV yno ei hun, ac roedd y garsiynau a adawodd yn 300 o filwyr ar gyfartaledd, gan gynnwys "
   "Thomas, mab Geoffrey Chaucer; erbyn 1405 roedd y Ffrancod wedi ymuno ag achos Glyndŵr, a gorymdeithiodd llu o 10,000 o Gymry a "
   "Ffrancod ar Gastell Caerfyrddin a derbyn ei ildio eilwaith; fe’i daliwyd am bron i flwyddyn; wedyn estynnwyd muriau’r dref ac "
   "ailgodi’r porthdy a ddinistriwyd; yn y Rhyfel Cartref cipiodd y Senedd ef yn ddiwrthwynebiad yn 1644, fe’i hailgipiwyd yn fuan "
   "ac efallai ei gryfhau; codwyd gwrthglawdd o gwmpas y dref, ac mae’r ‘Bulwarks’ wedi goroesi, yr unig amddiffynfa o’i bath sydd "
   "ar ôl ym Mhrydain; wedi trechu’r brenin yn 1645 ildiodd y castell i’r Senedd ac ymddengys iddo gael ei ddifetha ar orchymyn "
   "Cromwell, ac yn 1660 dywedwyd ei fod ‘wedi’i ddymchwel yn llwyr’.", _LUDU)
_s("cb04-ludlow-gaol", "Ludlow, Carmarthen Castle", "Ludlow, Castell Caerfyrddin",
   "Carmarthen Castle / Castell Caerfyrddin, pp. 3, 18–21: The county gaol", *_LUD,
   "County Hall, a French-inspired mock château, stands on the castle site; one of the five towers was called the Prison Tower, "
   "and by the later Middle Ages most towers were dungeons; after the 17th century the inner bailey stayed in use as a gaol and the "
   "outer bailey became Castle Green by the 1740s; conditions were dreadful, so the gaol was rebuilt in 1789–92 on the advice of "
   "the reformer John Howard and to designs by John Nash, with cells round open courtyards, a chapel and an infirmary; it was "
   "rebuilt again in 1868–9; public executions until 1829, the last execution in 1894; the gaol closed in 1922 and was demolished "
   "in 1933–39 for County Hall, built 1939–55; enhancement work began under Dyfed County Council in 1993.",
   "Saif Neuadd y Sir, ‘château’ ffug o ysbrydoliaeth Ffrengig, ar safle’r castell; gelwid un o’r pum tŵr yn Dŵr y Carchar, ac "
   "erbyn diwedd yr Oesoedd Canol roedd y rhan fwyaf o’r tyrau’n ddaeardai; wedi’r 17eg ganrif parhaodd y beili mewnol yn garchar "
   "ac aeth y beili allanol yn Castle Green erbyn y 1740au; roedd yr amodau’n enbyd, felly ailgodwyd y carchar yn 1789–92 ar gyngor "
   "y diwygiwr John Howard ac i gynlluniau John Nash, gyda chelloedd o gwmpas buarthau agored, capel ac ysbyty; fe’i hailgodwyd eto "
   "yn 1868–9; crogi cyhoeddus hyd 1829, a’r crogi olaf yn 1894; caeodd y carchar yn 1922 ac fe’i dymchwelwyd yn 1933–39 i wneud "
   "lle i Neuadd y Sir, a godwyd 1939–55; dechreuodd y gwaith gwella dan Gyngor Sir Dyfed yn 1993.", _LUDU)
_s("cb04-ludlow-tour", "Ludlow, Carmarthen Castle", "Ludlow, Castell Caerfyrddin",
   "Carmarthen Castle / Castell Caerfyrddin, pp. 22–28: Descriptive tour", *_LUD,
   "Carmarthen was one of the largest castles in Wales, covering nearly a hectare; an inner bailey faced the town and an outer "
   "bailey lay to the east; the motte, thrown up about 1106, is over 10 metres high and 30 metres across, and its shell-keep, "
   "probably of the 1230s, partly encases the mound, as at Berkeley and Farnham; steps lead up from the County Hall car park; "
   "the gatehouse, 13 metres high over Nott Square, the medieval marketplace, dates in its present form from 1409, with two round "
   "towers, a portcullis, machicolations and the constable’s chamber above; excavation in 2003 found the piers of the medieval "
   "bridge over the ditch; the Southwest Tower, three storeys and 15 metres high, once taller, may be the 1230s ‘Prison Tower’ of "
   "1321 and was cleared of houses in 1994–5; the Square Tower probably held the postern; the stone is local limestone and "
   "sandstone with Bath stone dressings.",
   "Roedd Caerfyrddin yn un o gestyll mwyaf Cymru, yn ymestyn dros bron i hectar; wynebai’r beili mewnol y dref a gorweddai’r "
   "beili allanol i’r dwyrain; mae’r domen, a godwyd tua 1106, dros 10 metr o uchder a 30 metr ar draws, ac mae ei gorthwr cragen, o’r "
   "1230au fwy na thebyg, yn rhannol amgáu’r domen, fel yn Berkeley a Farnham; mae grisiau’n arwain i fyny o faes parcio Neuadd y "
   "Sir; mae’r porthdy, 13 metr o uchder uwchben Sgwâr Nott, marchnadfa’r Oesoedd Canol, yn ei ffurf bresennol o 1409, gyda dau dŵr "
   "crwn, porthcwlis, tyllau tywallt a siambr y cwnstabl uwchben; yn 2003 cafwyd pileri’r bont ganoloesol dros y ffos; mae Tŵr y "
   "De-orllewin, tri llawr a 15 metr o uchder, a fu’n dalach, efallai’n ‘Dŵr y Carchar’ o’r 1230au a enwyd yn 1321, ac fe’i "
   "rhyddhawyd o’r tai o’i gwmpas yn 1994–5; mae’n debyg mai yn y Tŵr Sgwâr yr oedd y bostern; carreg galch a thywodfaen leol yw’r "
   "deunydd, gyda manylion o garreg Caerfaddon.", _LUDU)
_s("cb04-heneb-carm", "Heneb, Carmarthen", "Heneb, Caerfyrddin",
   "Towy Valley historic landscape, area 181: Carmarthen", *_HEN,
   "Moridunum had been set up by the early 2nd century as a suburb of a fort of AD 75; a castle was first raised in 1093 at "
   "Rhydygors, south of the town, then abandoned for the present site in 1109, overlooking a bridging point and away from the "
   "clas church of St Teulyddog and St Peter’s (‘Old Carmarthen’); the royal castle’s borough, New Carmarthen, had a charter "
   "under Henry II and stone defences in the 1230s; 181 burgesses in 1275; the clas church became an Augustinian priory in 1125 "
   "and a Franciscan friary was founded between 1272 and 1282; the castle is a motte-and-bailey whose bailey held a gaol, first "
   "designed by John Nash, from the 1780s to the 1920s, and County Hall from 1938; the town’s streets and burgage plots still "
   "follow the medieval plan round the castle.",
   "Roedd Moridunum wedi’i sefydlu erbyn dechrau’r 2il ganrif yn faestref i gaer o 75 OC; codwyd castell gyntaf yn 1093 yn "
   "Rhydygors, i’r de o’r dref, a’i adael am y safle presennol yn 1109, uwchben man croesi ac ymhell o eglwys glas Teulyddog a "
   "Sant Pedr (‘Hen Gaerfyrddin’); cafodd bwrdeistref y castell brenhinol, Caerfyrddin Newydd, siarter dan Harri II ac amddiffynfeydd "
   "cerrig yn y 1230au; 181 o fwrdeisiaid yn 1275; aeth yr eglwys glas yn briordy Awstinaidd yn 1125 a sefydlwyd brodordy "
   "Ffransisgaidd rhwng 1272 a 1282; castell mwnt a beili yw’r castell, a bu carchar, a gynlluniwyd gyntaf gan John Nash, yn ei feili "
   "o’r 1780au hyd y 1920au, a Neuadd y Sir er 1938; mae strydoedd a lleiniau bwrdais y dref yn dal i ddilyn cynllun yr Oesoedd "
   "Canol o gwmpas y castell.", "https://heneb.org.uk/hcla/towy-valley/181-carmarthen/")
_s("cb04-lloyd-rhydygors", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 401, 406, 427–428", *_LLOYD,
   "William fitz Baldwin, sheriff of Devon, was sent by Rufus to plant a Norman post at Rhydygors, a ford on the Towy a mile south "
   "of the old Roman fort of Carmarthen and the church of Llandeulyddog; on his death in 1096 the garrison abandoned it; in 1109 the "
   "local fortress is Carmarthen, where Walter, sheriff of Gloucester, acts for the king; the new stronghold was not built within "
   "the Roman walls, where the church stood, but on a height close by, looking down on the Towy, which gave easy access to the sea "
   "for light vessels; ‘Henceforward, Carmarthen is always a royal fortress’, and the Pipe Roll of 1130 shows it as an important "
   "centre where a considerable revenue was collected for the crown.",
   "Anfonwyd William fitz Baldwin, siryf Dyfnaint, gan Wilym Goch i blannu gwersyll Normanaidd yn Rhydygors, rhyd ar Dywi filltir i’r "
   "de o hen gaer Rufeinig Caerfyrddin ac eglwys Llandeulyddog; ar ei farw yn 1096 gadawodd y garsiwn y lle; yn 1109 Caerfyrddin yw’r "
   "gaer leol, lle mae Walter, siryf Caerloyw, yn gweithredu dros y brenin; ni chodwyd y cadarnle newydd o fewn y muriau Rhufeinig, "
   "lle safai’r eglwys, ond ar fryn gerllaw, yn edrych i lawr ar Dywi, a roddai ffordd hawdd i’r môr i longau ysgafn; ‘O hyn allan, "
   "caer frenhinol yw Caerfyrddin bob amser’, a dengys Rhôl y Pib 1130 ei bod yn ganolfan bwysig lle cesglid cryn incwm i’r goron.",
   _LLOYDU)
_s("cb04-lewis-carm", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "Carmarthen (Caer-Fyrddin), in A Topographical Dictionary of Wales (1849)", *_LEWIS,
   "Carmarthen was the Maridunum of Ptolemy and the Roman station is thought to have stood where the castle was later built; Lewis "
   "says the princes of the south made it their chief seat until the seat moved to Dinefwr in 877; in about 1116 Gruffudd ap Rhys "
   "ap Tewdwr attacked the castle, which the Normans had put in the keeping of Welsh lords in turn for fourteen days each, and "
   "ordered his men to raise the shout of victory at the first assault; in 1137 the castle was destroyed by Owain Gwynedd and again "
   "by his sons in 1143; Gilbert, Earl of Clare, rebuilt it; Rhys ap Gruffudd besieged it in 1159 and had to raise the siege; Lewis "
   "gives 1195 for Rhys’s taking and breaking of the castle; in 1215 Llywelyn ab Iorwerth took it after a siege of five days and "
   "kept it, repairing it, until 1223; then his son Gruffudd came with 9,000 men, fought the Earl of Pembroke across the Tywi until "
   "darkness parted them, and withdrew for want of food; in 1233 the castle held out for three months and was relieved by sea; "
   "Edward I made Carmarthen the seat of his courts of chancery and exchequer and the great sessions for South Wales; about 1450 a "
   "grand eisteddfod was held in the town; in 1485 a division of Henry Tudor’s army under Rhys ap Thomas passed through; in the "
   "Civil War the castle was taken by Colonel Laugharne; in 1648 Cromwell ordered it dismantled, and part of the keep was a common "
   "gaol until 1787, when it was taken into the new county gaol, completed in 1792.",
   "Caerfyrddin oedd Maridunum Ptolemi a chredir bod y gwersyll Rhufeinig ar safle’r castell diweddarach; dywed Lewis i dywysogion "
   "y de ei gwneud yn brif lys iddynt nes symud y llys i Ddinefwr yn 877; tua 1116 ymosododd Gruffudd ap Rhys ap Tewdwr ar y "
   "castell, a roesai’r Normaniaid yng ngofal arglwyddi Cymreig bob yn ail am bedwar diwrnod ar ddeg yr un, a gorchymyn i’w wŷr godi "
   "bloedd buddugoliaeth ar yr ymosodiad cyntaf; yn 1137 dinistriwyd y castell gan Owain Gwynedd ac eto gan ei feibion yn 1143; "
   "ailgododd Gilbert, Iarll Clare, ef; gwarchaeodd Rhys ap Gruffudd arno yn 1159 a gorfod codi’r gwarchae; rhydd Lewis 1195 am "
   "gipio a chwalu’r castell gan Rhys; yn 1215 cipiodd Llywelyn ab Iorwerth ef wedi gwarchae pum niwrnod a’i gadw, gan ei atgyweirio, "
   "hyd 1223; yna daeth ei fab Gruffudd gyda 9,000 o wŷr, ymladd ag Iarll Penfro ar draws Tywi nes i’r tywyllwch eu gwahanu, ac "
   "encilio o eisiau bwyd; yn 1233 daliodd y castell am dri mis ac fe’i cynorthwywyd o’r môr; gwnaeth Edward I Gaerfyrddin yn "
   "sedd ei lysoedd siawnsri a thrysorlys a’r sesiwn fawr i Dde Cymru; tua 1450 cynhaliwyd eisteddfod fawr yn y dref; yn 1485 aeth "
   "rhan o fyddin Harri Tudur dan Rys ap Thomas drwyddi; yn y Rhyfel Cartref cipiwyd y castell gan y Cyrnol Laugharne; yn 1648 "
   "gorchmynnodd Cromwell ei ddatgymalu, a bu rhan o’r gorthwr yn garchar cyffredin hyd 1787, pan gynhwyswyd ef yng ngharchar newydd "
   "y sir, a orffennwyd yn 1792.", _BHO + "pp180-202")
_s("cb04-phil-carm", "Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 214–215, 232–233",
   "John Roland Phillips (London: Longmans, Green, 1874); Internet Archive", "John Roland Phillips (Llundain: Longmans, Green, 1874); Internet Archive",
   "Carmarthen, the strongest Royalist hold in the south-west, was meanly garrisoned with three or four hundred foot and about a "
   "hundred and fifty horse, and fortified with a mud wall; Laugharne mustered on Colby Moor on 10 or 11 April 1644 and, with "
   "Admiral Swanley, entered the town after a weak resistance; an old Carmarthen roll says ‘the towne of Carmarthen was gotten by "
   "the sword by Pembrokeshire men in April, 1644’; in June 1644 Sir Charles Gerard ‘fell on the town of Carmarthen, which he "
   "presently mastered, and there placed a strong garrison under Colonel Lovelace’, and was fortifying it for the king.",
   "Roedd Caerfyrddin, cadarnle cryfaf y Brenhinwyr yn y de-orllewin, â garsiwn tila o dri neu bedwar cant o wŷr traed a thua chant "
   "a hanner o wŷr meirch, a mur o fwd o’i chwmpas; casglodd Laugharne ei lu ar Rostir Colby ar 10 neu 11 Ebrill 1644 a, gyda’r "
   "Llyngesydd Swanley, mynd i’r dref wedi gwrthsafiad gwan; dywed hen rôl o Gaerfyrddin ‘the towne of Carmarthen was gotten by "
   "the sword by Pembrokeshire men in April, 1644’; ym Mehefin 1644 ‘fell on the town of Carmarthen’ Syr Charles Gerard, ei meistroli "
   "a gosod garsiwn cryf ynddi dan y Cyrnol Lovelace, a’i chryfhau dros y brenin.", _AO + "memoirsofcivilwa01philiala")
_s("cb04-gerald-carm", "Gerald of Wales, Itinerary", "Gerallt Gymro, Itinerarium",
   "The Itinerary through Wales, book I, chapter X: Tywy river, Caermardyn", "Giraldus Cambrensis, trans. R. C. Hoare (Everyman edition); Internet Archive",
   "Gerallt Gymro, cyf. R. C. Hoare (argraffiad Everyman); Internet Archive",
   "Crossing the Tywi by boat in 1188, Gerald came to Carmarthen; after the death of Henry II, Rhys ap Gruffudd took Llansteffan "
   "and Laugharne by assault and besieged Carmarthen, but failed; Gerald writes that the name means the city of Merlin, and that "
   "‘this ancient city is situated on the banks of the noble river Tywy, surrounded by woods and pastures, and was strongly "
   "inclosed with walls of brick, part of which are still standing’, with Cantref Mawr to the east, a safe refuge for the men of the "
   "south, and Dinefwr, the royal seat of the princes of the south.",
   "Wedi croesi Tywi mewn cwch yn 1188, daeth Gerallt i Gaerfyrddin; wedi marw Harri II cipiodd Rhys ap Gruffudd Lansteffan a "
   "Thalacharn drwy ymosod a gwarchae ar Gaerfyrddin, ond methu; dywed Gerallt mai dinas Myrddin yw ystyr yr enw, a bod ‘y ddinas "
   "hynafol hon ar lan afon fonheddig Tywi, ynghanol coed a phorfeydd, wedi’i hamgáu’n gadarn â muriau o briddfeini, y mae rhan "
   "ohonynt yn sefyll o hyd’, gyda’r Cantref Mawr i’r dwyrain, lloches ddiogel i wŷr y de, a Dinefwr, llys brenhinol tywysogion y de.",
   _AO + "itinerarythroug00girauoft")

# ---------- Llandovery ----------
_s("cb04-lloyd-llandovery", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 429, 434, 474, 511, 579, 617–619, 634, 641, 735",
   *_LLOYD,
   "Richard fitz Pons received Cantref Bychan before 1116, when his castle is first named, standing near the meeting of many "
   "streams not far from the church of St Dingad, ‘and hence acquired its name of Llanamddyfri (now Llandovery), “the church amid "
   "the waters”’; he gave it into the keeping of a local Welsh lord, Maredudd ap Rhydderch ap Caradog, who in 1116 defended it "
   "so stoutly against Gruffudd ap Rhys that only the outworks were taken; in the rising after 1136 a son of Maredudd ap Rhydderch "
   "was in full revolt in Cantref Bychan and the Cliffords lost all authority round Llandovery; in 1162 the Lord Rhys took the "
   "castle, though the government had spent large sums on it ‘as though it were one of the buttresses of the realm’; in 1195 Rhys "
   "Gryg and his young brother Maredudd won Dinefwr and Llanymddyfri by an understanding with the men of the two cantrefs; "
   "Maredudd ap Rhys, lord of Cantref Bychan and its castle, was killed on 2 July 1201; in 1203 Maelgwn seized Llandovery; in "
   "1204 Cantref Bychan went to the young Rhys and Owain ap Gruffudd; on 8 September 1210 Rhys Gryg with royal troops took "
   "Llandovery from his nephews, with a number of valuable horses; in 1213 it capitulated to the nephews; in 1277 Rhys Wyndod "
   "surrendered Dinefwr and Llandovery, ‘which thus passed finally from the line of Rhys ap Tewdwr’.",
   "Cafodd Richard fitz Pons Gantref Bychan cyn 1116, pan enwir ei gastell gyntaf, a safai wrth gymer llawer o nentydd heb fod ymhell "
   "o eglwys Dingad, ‘ac felly y cafodd ei enw Llanamddyfri (Llandovery yn awr), “yr eglwys ymysg y dyfroedd”’; rhoes ef yng ngofal "
   "arglwydd Cymreig lleol, Maredudd ap Rhydderch ap Caradog, a’i hamddiffynnodd mor gadarn yn erbyn Gruffudd ap Rhys yn 1116 nes "
   "mai’r gweithiau allanol yn unig a gipiwyd; yn y gwrthryfel wedi 1136 roedd mab i Faredudd ap Rhydderch yn llwyr wrthryfela yn y "
   "Cantref Bychan a chollodd y Cliffordiaid bob awdurdod o gwmpas Llanymddyfri; yn 1162 cipiodd yr Arglwydd Rhys y castell, er i’r "
   "llywodraeth wario symiau mawr arno ‘fel petai’n un o gynheiliaid y deyrnas’; yn 1195 enillodd Rhys Gryg a’i frawd ifanc Maredudd "
   "Ddinefwr a Llanymddyfri drwy gytundeb â gwŷr y ddau gantref; lladdwyd Maredudd ap Rhys, arglwydd y Cantref Bychan a’i gastell, ar "
   "2 Gorffennaf 1201; yn 1203 cipiodd Maelgwn Lanymddyfri; yn 1204 aeth y Cantref Bychan i Rys ac Owain ap Gruffudd ifanc; ar 8 Medi "
   "1210 cipiodd Rhys Gryg gyda milwyr y brenin Lanymddyfri oddi ar ei neiaint, gyda nifer o geffylau gwerthfawr; yn 1213 ildiodd i’r "
   "neiaint; yn 1277 ildiodd Rhys Wyndod Ddinefwr a Llanymddyfri, ‘ac felly yr aethant yn derfynol o linach Rhys ap Tewdwr’.",
   _LLOYDU)
_s("cb04-usk-1401", "Adam of Usk, Chronicle", "Adda o Frynbuga, Cronicl",
   "Chronicon Adae de Usk, A.D. 1377–1421, the year 1401 (pp. 70, 237–238)",
   "Adam of Usk, ed. and trans. Sir Edward Maunde Thompson (London: Henry Frowde, 1904); Internet Archive",
   "Adda o Frynbuga, gol. a chyf. Syr Edward Maunde Thompson (Llundain: Henry Frowde, 1904); Internet Archive",
   "In 1401 the English invaded the parts that had risen for Owain with a strong power, laying them waste and sparing not even the "
   "monastery of Strata Florida, where the king himself lodged and whose church they used as a stable, and carried more than a "
   "thousand children into England; ‘Yet did the same Owen do no small hurt to the English’, carrying off the arms, horses and "
   "tents of the prince of Wales to the fastnesses of Snowdon; among those slain was ‘Llewellyn ap Griffith Vaughan, of Cayo in "
   "the county of Cardigan, a man of gentle birth and bountiful, who yearly used sixteen tuns of wine in his household’, who ‘because "
   "he was well disposed to the said Owen’ was put to death at Llandovery on the feast of St Denis, 9 October, ‘in the presence of "
   "the king and his eldest son, and by his command’; the editor notes that the Latin ‘cum filio suo primogenito’ might more "
   "strictly mean that Llywelyn’s own eldest son died with him.",
   "Yn 1401 goresgynnodd y Saeson y parthau a gododd dros Owain gyda llu cryf, gan eu diffeithio heb arbed hyd yn oed fynachlog Ystrad "
   "Fflur, lle lletyai’r brenin ei hun ac y defnyddiwyd ei heglwys yn stabl, a chario dros fil o blant i Loegr; ‘Ac eto gwnaeth yr "
   "un Owain gryn niwed i’r Saeson’, gan gario arfau, meirch a phebyll tywysog Cymru i gadernid Eryri; ymhlith y lladdedigion roedd "
   "‘Llywelyn ap Gruffudd Fychan, o Gaeo yn sir Aberteifi, gŵr bonheddig a hael, a ddefnyddiai un dunnell ar bymtheg o win yn ei "
   "dŷ bob blwyddyn’, a roddwyd i farwolaeth yn Llanymddyfri ‘am ei fod yn ffafriol i’r Owain hwnnw’ ar ŵyl Sant Denis, 9 Hydref, "
   "‘ym mhresenoldeb y brenin a’i fab hynaf, a thrwy ei orchymyn’; noda’r golygydd y gallai’r Lladin ‘cum filio suo primogenito’ olygu "
   "yn fwy manwl i fab hynaf Llywelyn ei hun farw gydag ef.", _AO + "chroniconadaedeu00adamuoft")

# ---------- Coity ----------
_s("cb04-brut-llandovery", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, the years 1157–1158, 1201–1204, 1210, 1213, 1216, 1227 and 1270",
   "ed. and trans. John Williams ab Ithel (Rolls Series, 1860); Internet Archive",
   "gol. a chyf. John Williams ab Ithel (Cyfres y Rholiau, 1860); Internet Archive",
   "Walter Clifford, whose property the castle of Llanymddyfri was, carried a booty out of the land of Rhys ap Gruffudd and killed "
   "many of his men; Rhys sent to tell the king, who would not make amends; then Rhys joined his war-band at the castle of "
   "Llanymddyfri and won the castle; 1201: Maredudd ap Rhys, ‘an extremely courteous young man, the terror of his enemies, the love of "
   "his friends, being like a lightning of fire between armed hosts, the hope of the South Wales men, the dread of England, the honour "
   "of the cities, and the ornament of the world’, was slain at Carnwyllion, and his brother Gruffudd took his castle at Llanymddyfri "
   "and the cantref, then on the feast of St James died at Strata Florida, having taken the religious habit, and was buried there; "
   "1210: after Rhys Gryg made peace with the king, he gained the castle of Llanymddyfri with the king’s help, the garrison, despairing, "
   "surrendering it with sixteen steeds in it on the feast of St Mary in September, on terms that they should go safe with all they "
   "had; 1213: Rhys Gryg strengthened Llanymddyfri with men, arms, food, engines and other necessaries, but young Rhys gathered a vast "
   "army of Welsh and French in Brycheiniog and came to Llanymddyfri, and before they had pitched their tents the garrison gave up the "
   "castle on condition of safety of lives and limbs; 1216: at the partition at Aberdyfi before Llywelyn ab Iorwerth, Maelgwn ap Rhys "
   "was allotted the castle of Llanymddyfri with the commotes of Hirfryn and Mallaen and the manor of Myddfai; 1227: Rhys Gryg was "
   "captured at Llanarthne by his son Rhys Fychan and set free for the castle of Llanymddyfri; 1270: Maredudd ap Gruffudd, lord of "
   "Hirfryn, died on the morrow of the feast of St Lucy in the castle of Llanymddyfri and was buried in the chapter house of the monks "
   "at Strata Florida. The Welsh quotation is the Red Book text, its spelling lightly modernised.",
   "Dygodd Walter Clifford, a oedd biau castell Llanymddyfri, anrhaith o dir Rhys ap Gruffudd a lladd llawer o’i wŷr; anfonodd Rhys "
   "i ddweud wrth y brenin, nad unionai’r cam; yna ymunodd Rhys â’i osgordd yng nghastell Llanymddyfri a goresgyn y castell; 1201: "
   "lladdwyd Maredudd ap Rhys, ‘gwas ieuanc addfwyn campus, yn aruthredd i’w elynion, cariad i’w gyfeillion, megis lluched o dân rhwng "
   "torfeydd arfog, gobaith y Deheuwyr, ofn Lloegr, anrhydedd y caerau a thegwch y byd’, yng Ngharnwyllion, a goresgynnodd ei frawd "
   "Gruffudd ei gastell yn Llanymddyfri a’r cantref, ac ar ŵyl Iago Ebostol bu farw yn Ystrad Fflur wedi cymryd abid crefydd, ac yno y’i "
   "claddwyd; 1210: wedi i Rys Gryg wneud heddwch â’r brenin, cafodd gastell Llanymddyfri gyda chymorth y brenin, a’r garsiwn, wedi "
   "anobeithio, yn ei ildio ac un ar bymtheg o feirch ynddo ar ŵyl Fair ym Medi, ar yr amod eu bod yn mynd yn ddiogel gyda’u holl "
   "eiddo; 1213: cadarnhaodd Rhys Gryg Lanymddyfri â gwŷr ac arfau, bwyd a pheiriannau ac angenrheidiau eraill, ond casglodd Rhys Ieuanc "
   "lu mawr o Gymry a Ffrancod ym Mrycheiniog a chyrchu Llanymddyfri, a chyn iddynt godi eu pebyll rhoddodd y castellwyr y castell iddo "
   "ar amod cael eu heneidiau a’u haelodau’n iach; 1216: yn y rhaniad yn Aberdyfi gerbron Llywelyn ab Iorwerth, rhoddwyd i Faelgwn ap "
   "Rhys gastell Llanymddyfri gyda chymydau Hirfryn a Mallaen a maenor Myddfai; 1227: daliwyd Rhys Gryg yn Llanarthne gan ei fab Rhys "
   "Fychan a’i ryddhau am gastell Llanymddyfri; 1270: bu farw Maredudd ap Gruffudd, arglwydd Hirfryn, drannoeth gŵyl Lucy yng nghastell "
   "Llanymddyfri, a’i gladdu yng nghabidyldy’r mynachod yn Ystrad Fflur. Testun Llyfr Coch Hergest yw’r dyfyniad Cymraeg, a’i sillafu "
   "wedi’i ddiweddaru ychydig.",
   _AO + "brutytywysogiono00cara")
_s("cb04-clark-coity", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 113–114, 487–491: Coyty Castle, Glamorgan", *_CLARK,
   "The lordship of Coyty ‘is regarded by the Welsh as an Honour of high antiquity, the estate and seat of a royal lineage, and the "
   "inheritance of one of the sons of Jestyn, the last native lord of Morganwg’; it was divided into Coyty Anglia and Coyty Wallia "
   "and held as a ‘member’ under the lord of Glamorgan; Fitzhamon granted it to Sir Payne de Turberville; unlike most Norman sites in "
   "Glamorgan it was an earlier place of strength, a circular raised area within a moat; Payne is reputed to have married Sybil, "
   "heiress of the old Welsh lords of Coyty, and ‘the Turbervilles much inclined to the Welsh side’ in disputes with their "
   "overlords; a later Gilbert married Maud, daughter of Morgan Gam, lord of Avan, and may have been the real builder, in "
   "possession in 1207; a circular inner ward about 48 yards across, with a rectangular outer ward 68 by 43 yards; a ditch 90 to 100 "
   "feet broad and 20 to 60 feet deep; a curtain 8 feet thick; an east gatehouse opening on the churchyard, probably of Richard "
   "II’s reign, with Tudor windows; a keep with vaults springing from an eight-sided pier; a curious round tower on the "
   "south-west, its basement a great vaulted sewage chamber; hall and chapel on the south side; built of lias rubble, the round tower "
   "of sandstone, quoined with Sutton stone; much has fallen since 1832; owned by the Earl of Dunraven, the ditch by Mr Nicholl of "
   "Merthyr Mawr; the lordship was a ‘member’ of the county, held under the lord of Glamorgan but not among the thirty-six and three-fifths knights’ fees that served Cardiff Castle; Sir Pagan was followed by his son Sir Simon, who died childless, then by Simon’s brother Sir Gilbert, father of a second Sir Pagan, father of the Gilbert who married Maud; the east gatehouse is 20 feet broad by 24 deep, 16 feet projecting, reached from the churchyard by a passage cut through a low bank, with holes for the drawbridge chains, a square-headed recess to house the lifted bridge round a pointed arch, now a causeway, a large portcullis groove for a wooden grate and a door, a vaulted passage with a well-stair on one side and a lodge on the other, and two upper floors, the portcullis chamber with windows each end and side, a fireplace and a mural stair to the rampart, the top room with its timber floor and roof gone; the southern curtain of large boulders, with two small trefoil-headed windows, is probably the oldest part; south of the gatehouse the curtain is externally about 40 feet high, and north of the round tower 60 feet, pierced with windows and with a lofty chimney; beside the round tower a postern with a vaulted stair, protected by machicolated masonry; a well 4 feet across in the open court; the outer ward has a low south wall with windows as of lodgings, a strongly buttressed north wall, a western gate between buttresses and a double ditch on the weak north front; banks and ditches in a field to the north-east may have been thrown up when the castle was attacked; the roofs were of slabs of tile-stone; Near Bridgend, ‘Coyty, a famous Welsh seat, but built or rebuilt by the Turbervilles’.",
   "‘Ystyrir arglwyddiaeth Coety gan y Cymry yn Anrhydedd o hynafiaeth fawr, ystad a llys llinach frenhinol, ac etifeddiaeth un o "
   "feibion Iestyn, arglwydd brodorol olaf Morgannwg’; fe’i rhannwyd yn Goety Anglia a Choety Wallia a’i dal yn ‘aelod’ dan arglwydd "
   "Morgannwg; rhoddodd Fitzhamon hi i Syr Payn de Turberville; yn wahanol i’r rhan fwyaf o safleoedd Normanaidd Morgannwg roedd yn "
   "gadarnle cynharach, llecyn crwn uchel o fewn ffos; dywedir i Payn briodi Sybil, aeres hen arglwyddi Cymreig Coety, a ‘thueddai’r "
   "Turbervilliaid yn fawr at ochr y Cymry’ yn eu cwerylon â’u harglwyddi; priododd Gilbert diweddarach Mallt, merch Morgan Gam, "
   "arglwydd Afan, ac efallai mai ef oedd yr adeiladydd go iawn, yn ei feddiant yn 1207; ward fewnol gron tua 48 llath ar draws, gyda "
   "ward allanol hirsgwar 68 wrth 43 llath; ffos 90 i 100 troedfedd o led a 20 i 60 troedfedd o ddyfnder; llenfur 8 troedfedd o "
   "drwch; porthdy dwyreiniol yn agor ar y fynwent, o deyrnasiad Rhisiart II fwy na thebyg, gyda ffenestri Tuduraidd; gorthwr â "
   "chromgelloedd yn codi o biler wythochrog; tŵr crwn rhyfedd ar y de-orllewin, a’i islawr yn siambr garthion fawr gromennog; neuadd "
   "a chapel ar yr ochr ddeheuol; o rwbel lias, y tŵr crwn o dywodfaen, a chonglfeini o garreg Sutton; syrthiodd llawer er 1832; "
   "eiddo Iarll Dunraven, a’r ffos yn eiddo Mr Nicholl o Ferthyr Mawr; roedd yr arglwyddiaeth yn ‘aelod’ o’r sir, a ddelid dan arglwydd Morgannwg ond nid ymhlith y tri deg chwech a thair rhan o bump o ffioedd marchog a wasanaethai Gastell Caerdydd; dilynwyd Syr Payn gan ei fab Syr Simon, a fu farw’n ddi-blant, yna gan frawd Simon, Syr Gilbert, tad ail Syr Payn, tad y Gilbert a briododd Fallt; mae’r porthdy dwyreiniol yn 20 troedfedd o led a 24 o ddyfnder, yn ymwthio 16 troedfedd, a cheid ato o’r fynwent ar hyd llwybr drwy glawdd isel, gyda thyllau i gadwyni’r bont godi, cilfach â phen sgwâr i dderbyn y bont o amgylch bwa pigfain, sarn bellach, rhigol fawr i ddôr gwymp bren a drws, cyntedd cromennog â grisiau tro ar un ochr a phorthordy ar y llall, a dau lawr uchaf, siambr y ddôr gwymp â ffenestri ym mhob pen ac ochr, lle tân a grisiau yn y mur i’r rhagfur, a’r ystafell uchaf heb ei llawr a’i tho pren; y llenfur deheuol o glogfeini mawr, gyda dwy ffenestr fechan â phennau trifeillion, yw’r rhan hynaf fwy na thebyg; i’r de o’r porthdy mae’r llenfur tua 40 troedfedd o uchder ar y tu allan, ac i’r gogledd o’r tŵr crwn 60 troedfedd, â ffenestri drwyddo a simnai uchel; wrth ymyl y tŵr crwn porth cefn â grisiau cromennog, wedi’i warchod gan waith maen â thyllau tywallt; ffynnon 4 troedfedd ar draws yn y cwrt agored; mae gan y ward allanol fur deheuol isel â ffenestri fel llety, mur gogleddol â bwtresi cryf, porth gorllewinol rhwng bwtresi a ffos ddwbl ar y ffrynt gogleddol gwan; gallai cloddiau a ffosydd mewn cae i’r gogledd-ddwyrain fod wedi’u codi pan ymosodwyd ar y castell; toid â llechi o garreg deils; ger Pen-y-bont, ‘Coety, llys Cymreig enwog, ond a godwyd neu "
   "a ailgodwyd gan y Turbervilliaid’.", _AO + "mediaevalmilitar01claruoft")
_s("cb04-leland-coity", "Leland, Itinerary in Wales", "Leland, Itinerary in Wales",
   "The Itinerary in Wales of John Leland in or about the Years 1536–1539, part III (Glamorgan), pp. 21, 28–29", *_LEL,
   "Tir Coety, the second lordship to the north, is rich in corn in the south, with good wood in the park of Coity; ‘The castel of "
   "Coite standith on a playn grounde a mile by north est from Penbont a good market toun standing on Ogor’, half a mile from the "
   "Ewenni and a mile from the Ogwr; ‘This castelle is maintainid, and sum say that it longgid ons to Payne, caullid for his "
   "ruffeling there Diable. Now Gamage is lorde of it, and it is his principal house.’",
   "Tir Coety, yr ail arglwyddiaeth tua’r gogledd, yn llawn ŷd yn y de, gyda choed da ym mharc Coety; ‘The castel of Coite standith "
   "on a playn grounde a mile by north est from Penbont a good market toun standing on Ogor’, hanner milltir o Ewenni a milltir o "
   "Ogwr; ‘This castelle is maintainid, and sum say that it longgid ons to Payne, caullid for his ruffeling there Diable. Now "
   "Gamage is lorde of it, and it is his principal house.’", _LELU)
_s("cb04-lewis-coity", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "Coyty, otherwise Coity, in A Topographical Dictionary of Wales (1849)", *_LEWIS,
   "A parish on the east bank of the Ogwr, of the Higher hamlet (Coyty Wallia) and the Lower hamlet (Coyty Anglia), the latter part "
   "of Bridgend and called Oldcastle; Fitz-Hamon gave the lordship to Sir Payne de Turberville, by whom Coyty Castle, ‘which is "
   "considerable even in its ruins’, was taken and completed; from the Turbervilles it passed to Sir Richard Berkrolles, then to "
   "the Gamage, Sydney and Wyndham families, and to the Earl of Dunraven by marriage with the Wyndham heiress; the church of St Mary "
   "has been well restored, and a vault in its chancel held Sir Gilbert Gamage and his lady; Dafydd Hopkin, a poet admitted to the "
   "Gorsedd of Glamorgan in 1700, who presided over it in 1730, was a native of the parish.",
   "Plwyf ar lan ddwyreiniol Ogwr, o’r Gymdogaeth Uchaf (Coety Wallia) a’r Gymdogaeth Isaf (Coety Anglia), a’r olaf yn rhan o "
   "Ben-y-bont ac a elwid yr Hen Gastell; rhoddodd Fitz-Hamon yr arglwyddiaeth i Syr Payn de Turberville, a feddiannodd ac a orffennodd "
   "Gastell Coety, ‘sy’n sylweddol hyd yn oed yn ei adfeilion’; o’r Turbervilliaid aeth i Syr Richard Berkrolles, yna i deuluoedd "
   "Gamage, Sydney a Wyndham, ac i Iarll Dunraven drwy briodi aeres Wyndham; mae eglwys y Santes Fair wedi’i hadfer yn dda, ac yng "
   "nghladdgell ei changell roedd Syr Gilbert Gamage a’i wraig; brodor o’r plwyf oedd Dafydd Hopkin, bardd a dderbyniwyd i Orsedd "
   "Morgannwg yn 1700, a fu’n llywyddu arni yn 1730.", _BHO + "pp262-273")
_s("cb04-cadw-coity", "Cadw, Coity Castle", "Cadw, Castell Coety",
   "Castell Coety / Coity Castle: visitor page", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
   "Founded in the early 12th century, its remains are ‘a centuries-spanning jumble of architectural styles’; begun as an earthwork "
   "castle around 1100, with the stone keep and curtain wall added in the late 12th century; major rebuilding took place in the 14th "
   "century and again in the 15th, after Owain Glyndŵr laid siege to the castle; further changes in the early 16th century added a "
   "third floor; a dry moat surrounds much of it; free entry; about 2 miles north-east of Bridgend.",
   "Fe’i sefydlwyd ar ddechrau’r 12fed ganrif, a’i olion yn ‘gymysgedd o arddulliau dros ganrifoedd’; dechreuodd yn gastell "
   "pridd tua 1100, ac ychwanegwyd y gorthwr cerrig a’r llenfur ar ddiwedd y 12fed ganrif; bu ailgodi mawr yn y 14eg ganrif ac eto yn "
   "y 15fed, wedi i Owain Glyndŵr warchae ar y castell; ychwanegodd newidiadau ar ddechrau’r 16eg ganrif drydydd llawr; mae ffos sych "
   "o gwmpas llawer ohono; mynediad am ddim; tua 2 filltir i’r gogledd-ddwyrain o Ben-y-bont ar Ogwr.",
   "https://cadw.gov.wales/visit/places-to-visit/coity-castle")

# ---------- Kenfig ----------
_s("cb04-margam-kenfig", "Annales de Margan", "Annales de Margan",
   "Annales de Margan, A.D. 1066–1232, the years 1167, 1185, 1228 and 1232", *_MARG,
   "1167: the town of Kenfig (villa de Kenefeg) was burnt by the Welsh for the first time, on the night of St Hilary (14 January); "
   "1185: the Welsh laid waste the country of Glamorgan with fire and plunder, burning Cardiff and the town of Kenfig for the "
   "second time, and the castle of Neath was besieged until an army came from England; in the year of Stephen Langton’s death "
   "(1228) a man’s house in the town of Kenfig was burnt to the ground by lightning; 1232: in Lent many of the nobler princes of "
   "the Welsh, at Llywelyn’s command, came with a great army to the town of Kenfig to plunder and destroy it; the townsfolk, "
   "forewarned, sent their cattle elsewhere and themselves burned part of the town within the gates; the Welsh burned the rest "
   "outside the gates and rushed with a great shout to take the tower, which was still girt only with a ditch and hedge, but "
   "the men within defended themselves bravely, and after the first assault the Welsh went up into the mountains; ‘one thing in "
   "them was praiseworthy and wonderful’: though in great need of food, they spared the church and churchyard and all who were in them.",
   "1167: llosgwyd tref Cynffig (villa de Kenefeg) gan y Cymry am y tro cyntaf, ar nos Sant Hilari (14 Ionawr); 1185: diffeithiodd y "
   "Cymry wlad Morgannwg â thân ac ysbail, gan losgi Caerdydd a thref Cynffig am yr eildro, a gwarchaewyd ar gastell Castell-nedd nes i "
   "fyddin ddod o Loegr; ym mlwyddyn marw Stephen Langton (1228) llosgwyd tŷ gŵr yn nhref Cynffig i’r llawr gan fellten; 1232: yn y "
   "Grawys daeth llawer o dywysogion bonheddicaf y Cymry, ar orchymyn Llywelyn, gyda byddin fawr i dref Cynffig i’w hysbeilio a’i "
   "dinistrio; anfonodd y trigolion, wedi’u rhybuddio, eu gwartheg i leoedd eraill a llosgi eu hunain ran o’r dref o fewn y pyrth; "
   "llosgodd y Cymry’r gweddill y tu allan i’r pyrth a rhuthro â bloedd fawr i gipio’r tŵr, nad oedd ond ffos a gwrych o’i gwmpas "
   "o hyd, ond amddiffynnodd y gwŷr oddi mewn eu hunain yn ddewr, ac wedi’r ymosodiad cyntaf aeth y Cymry i fyny i’r mynyddoedd; ‘un "
   "peth ynddynt oedd yn glodwiw a rhyfeddol’: er bod arnynt angen bwyd yn fawr, arbedasant yr eglwys a’r fynwent a phawb oedd ynddynt.",
   _AO + "annalesmonastici01luar")
_s("cb04-leland-kenfig", "Leland, Itinerary in Wales", "Leland, Itinerary in Wales",
   "The Itinerary in Wales of John Leland in or about the Years 1536–1539, part III (Glamorgan), p. 29", *_LEL,
   "From Newton to the Kenfig river is six miles, three of high cliffs and the rest low shore and sandy ground, ‘For the rages of "
   "Severn Se castith ther up much sand’; ‘There is a litle village on the est side of Kenfik, and a castel, booth in ruine and "
   "almost shokid and devourid with the sandes that the Severn Se ther castith up. Kenfik was in the Clares tyme a borow toun. It "
   "standith a litle within the mouth [of] Kenfik water.’ Margam abbey and village stand two miles to the north-east.",
   "O Drenewydd i afon Cynffig mae chwe milltir, tair o glogwyni uchel a’r gweddill yn draeth isel a thir tywodlyd, ‘For the rages "
   "of Severn Se castith ther up much sand’; ‘There is a litle village on the est side of Kenfik, and a castel, booth in ruine and "
   "almost shokid and devourid with the sandes that the Severn Se ther castith up. Kenfik was in the Clares tyme a borow toun.’ Saif "
   "abaty a phentref Margam ddwy filltir i’r gogledd-ddwyrain.", _LELU)
_s("cb04-clark-kenfig", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 112–113: Glamorgan", *_CLARK,
   "The Norman settlers of Glamorgan lived in the strip of open fertile land between the mountains and the sea, while the hill "
   "country held a native population ‘ever ready to assist their countrymen’; the chief castle was Cardiff, but the lord also held "
   "castles at Dinas Powys, Llantrisant, Kenfig and Neath for the general protection; ‘Kenfig, which stood upon a brook near the sea "
   "coast, has been completely swallowed up by blown sand, “consumptum per sabulonem,” and only a fragment is now visible.’",
   "Trigai gwladychwyr Normanaidd Morgannwg yn y llain o dir agored ffrwythlon rhwng y mynyddoedd a’r môr, tra oedd yn y blaenau "
   "boblogaeth frodorol ‘bob amser yn barod i helpu eu cydwladwyr’; Caerdydd oedd y prif gastell, ond daliai’r arglwydd gestyll hefyd "
   "yn Ninas Powys, Llantrisant, Cynffig a Chastell-nedd er diogelwch cyffredinol; ‘Kenfig, which stood upon a brook near the sea "
   "coast, has been completely swallowed up by blown sand, “consumptum per sabulonem,” and only a fragment is now visible.’",
   _AO + "mediaevalmilitar01claruoft")
_s("cb04-heneb-kenfig", "Heneb, Kenfig and Margam Burrows", "Heneb, Twyni Cynffig a Margam",
   "Merthyr Mawr, Kenfig and Margam Burrows: historic landscape character area", *_HEN,
   "Be-sanding was very active in the 13th to 15th centuries, with a worse climate, storms, higher rainfall and abnormal tides; "
   "Kenfig Castle and the church of St James are first named in 1135–54, so the borough had been founded by the middle of the "
   "12th century with earth and timber defences; between 1167 and 1321 the Welsh, confined to the uplands of Margam Mountain, made "
   "no fewer than eight recorded attacks; in the mid 14th century the borough held perhaps 700–800 people; through the 15th century "
   "the sand encroached, by 1470 the town was virtually abandoned, and the next year the burgesses were told to leave their church "
   "and move to Pyle; Leland saw village and castle ‘almost shokid and devoured with the sandes’; by 1572 only three burgesses "
   "remained, and a borough survey of 1665 recorded a single family living ‘on the site of the ould castle’.",
   "Roedd claddu tywod yn gryf iawn yn y 13eg i’r 15fed ganrif, gyda hinsawdd waeth, stormydd, mwy o law a llanw anarferol; enwir "
   "Castell Cynffig ac eglwys Sant Iago gyntaf yn 1135–54, felly sefydlwyd y fwrdeistref erbyn canol y 12fed ganrif gydag amddiffynfeydd "
   "o bridd a phren; rhwng 1167 a 1321 gwnaeth y Cymry, a gyfyngwyd i ucheldir Mynydd Margam, o leiaf wyth ymosodiad a gofnodwyd; yng "
   "nghanol y 14eg ganrif roedd efallai 700–800 o bobl yn y fwrdeistref; drwy’r 15fed ganrif llifodd y tywod i mewn, erbyn 1470 roedd y "
   "dref bron yn wag, a’r flwyddyn wedyn dywedwyd wrth y bwrdeisiaid am adael eu heglwys a symud i’r Pîl; gwelodd Leland bentref a "
   "chastell ‘almost shokid and devoured with the sandes’; erbyn 1572 dim ond tri bwrdais oedd ar ôl, a chofnododd arolwg o’r "
   "fwrdeistref yn 1665 un teulu yn byw ‘on the site of the ould castle’.",
   "https://heneb.org.uk/hcla/merthyr-mawr-kenfig-and-margam-burrows/")
_s("cb04-lewis-kenfig", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "Kenvig (Cefn-y-figyn), Lower, in A Topographical Dictionary of Wales (1849)", *_LEWIS,
   "Kenfig passed with the other lands of Iestyn ap Gwrgant, the last prince of Glamorgan, to Fitz-Hamon, who kept it for himself; "
   "about the middle of the 14th century the castle, town and lordship formed part of the dower of the widow of Hugh le Despenser on "
   "her marriage to Guy de Brien; the decay of the old town, castle and church is put down to a great inundation of sand from the "
   "sea about the middle of the 16th century, and an Act of 1554 dealt with the damage by sea-sand in Glamorganshire; the road from "
   "Cardiff to Swansea and Carmarthen once passed through the town; of the castle there remained only part of one tower, rising "
   "about twelve feet above the sand, and traces of the moat; about 300 yards to the south were the ancient church and cemetery, "
   "where drifting sand often bared human bones; the ancient church of St Mary Magdalene was granted to Margam Abbey early in the "
   "13th century; the present parish church is at Pyle; the borough was ‘one of the most ancient in Wales’.",
   "Aeth Cynffig gyda thiroedd eraill Iestyn ap Gwrgant, tywysog olaf Morgannwg, i Fitz-Hamon, a’i cadwodd iddo’i hun; tua chanol y "
   "14eg ganrif roedd y castell, y dref a’r arglwyddiaeth yn rhan o waddol gweddw Hugh le Despenser ar ei phriodas â Guy de Brien; "
   "priodolir dadfeiliad yr hen dref, y castell a’r eglwys i lifeiriant mawr o dywod o’r môr tua chanol yr 16eg ganrif, ac ymdriniodd "
   "Deddf 1554 â’r difrod gan dywod y môr ym Morgannwg; âi’r ffordd o Gaerdydd i Abertawe a Chaerfyrddin drwy’r dref gynt; o’r "
   "castell dim ond rhan o un tŵr oedd ar ôl, yn codi tua deuddeg troedfedd uwchlaw’r tywod, ac olion y ffos; tua 300 llath i’r de "
   "roedd yr hen eglwys a’r fynwent, lle dinoethai’r tywod esgyrn dynol yn aml; rhoddwyd hen eglwys Mair Magdalen i Abaty Margam yn "
   "gynnar yn y 13eg ganrif; yn y Pîl y mae eglwys y plwyf heddiw; roedd y fwrdeistref ‘ymhlith yr hynaf yng Nghymru’.",
   _BHO + "pp445-456")
_s("cb04-gerald-margam", "Gerald of Wales, Itinerary", "Gerallt Gymro, Itinerarium",
   "The Itinerary through Wales, book I, chapters VII–VIII: Margam; the passage of the Avon and Neath",
   "Giraldus Cambrensis, trans. R. C. Hoare (Everyman edition); Internet Archive", "Gerallt Gymro, cyf. R. C. Hoare (argraffiad Everyman); Internet Archive",
   "In 1188 Archbishop Baldwin and Gerald went on from Llandaff by the little cell of Ewenny to the noble Cistercian monastery of "
   "Margam, under its abbot Conan more celebrated for charity than any other house of the order in Wales; then, ‘not far from "
   "Margan, where the alternate vicissitudes of a sandy shore and the tide commence’, they forded the Afan and went along the "
   "shore ‘under the guidance of Morgan, eldest son of Caradoc’, ‘the prince of that country’, towards the Neath and its "
   "quicksands, where Gerald’s pack-horse with his books sank and was pulled out; Margam, in a time of scarcity with crowds of the poor daily at its gates, sent a ship to Bristol for corn, and when contrary winds held it back, on the very day the corn would have failed, a field near the monastery was found ripe more than a month before harvest and fed the brethren and the poor until autumn; a large, beautiful, many-coloured greyhound of Owain, one of the sons of Caradog son of Iestyn, received seven wounds from arrows and lances in defence of its master, doing the enemy much injury, and when healed was sent to Henry II; the translator’s note records that Margam was founded in 1147 by Robert earl of Gloucester.",
   "Yn 1188 aeth yr Archesgob Baldwin a Gerallt ymlaen o Landaf heibio i gell fechan Ewenni i fynachlog Sistersaidd fonheddig Margam, "
   "a oedd dan ei habad Cynan yn enwocach am ei helusen nag unrhyw dŷ arall o’r urdd yng Nghymru; yna, ‘heb fod ymhell o Fargam, "
   "lle mae traeth tywodlyd a’r llanw bob yn ail yn dechrau’, rhydiasant afon Afan a mynd ar hyd y traeth ‘dan arweiniad Morgan, mab "
   "hynaf Caradog’, ‘tywysog y wlad honno’, tua Nedd a’i thraethau byw, lle suddodd pyn-farch Gerallt a’i lyfrau a’i dynnu allan; anfonodd Margam, mewn cyfnod o brinder pan ddeuai tyrfaoedd o dlodion at ei phyrth bob dydd, long i Fryste am ŷd, a phan ddaliwyd hi’n ôl gan wyntoedd croes, ar yr union ddiwrnod y byddai’r ŷd wedi pallu, cafwyd cae ger y fynachlog yn aeddfed fwy na mis cyn y cynhaeaf, a bu’n bwydo’r brodyr a’r tlodion hyd yr hydref; cafodd milgi mawr, hardd, amryliw Owain, un o feibion Caradog ab Iestyn, saith clwyf gan saethau a gwaywffyn wrth amddiffyn ei feistr, gan wneud niwed mawr i’r gelyn, ac wedi gwella fe’i hanfonwyd at Harri II; noda nodyn y cyfieithydd i Fargam gael ei sefydlu yn 1147 gan Robert iarll Caerloyw.",
   _AO + "itinerarythroug00girauoft")


LONG["carmarthen-castle"] = dict(
    en=[
        "On a steep bluff above the river Tywi, where ships once sailed up from the sea, stands what is left of Carmarthen Castle. Most travellers today notice only County Hall, the great building like a French château that rises above the road to the west. Yet beneath it and around it lie the remains of one of the largest castles in Wales, which once covered nearly a hectare.[[cite:cb04-ludlow-gaol,cb04-ludlow-tour]] For more than three hundred years the princes of Deheubarth, Llywelyn the Great and Owain Glyndŵr came against these walls, and again and again they won them. This is the story of the castle that held the key to the south-west.",
        "|| Stands | On a bluff above the Tywi, at the head of Nott Square, Carmarthen[[cite:cb04-ludlow-tour]]",
        "|| Founded | About 1106, by order of Henry I[[cite:cb04-ludlow-early]]",
        "|| Won by the Welsh | 1137, 1146, 1215, 1403 and 1405[[cite:cb04-ludlow-early,b3f-brut-1146,b3g-brut-1215,cb04-ludlow-later]]",
        "|| Gatehouse | Rebuilt in 1409, 13 metres high[[cite:cb04-ludlow-tour]]",
        "|| Later use | The county gaol, then County Hall[[cite:cb04-ludlow-gaol]]",
        "## Moridunum and the Ford at Rhydygors",
        "Carmarthen is older than its castle by a thousand years. The Romans built the fort of Moridunum here in AD 75, and by the early second century a town had grown beside it, with civic buildings and an amphitheatre. Carmarthen has a good claim to be the oldest town in Wales.[[cite:g03-coflein-carmarthen,cb04-heneb-carm,cb04-ludlow-early]] Its Welsh name, Caerfyrddin, is joined in Welsh tradition to Myrddin, famed for his prophetic poetry, and Geoffrey of Monmouth wrote in 1138 that Merlin came from Carmarthen.[[cite:g03-coflein-carmarthen]] When Gerald of Wales came here in 1188, he found ‘this ancient city’ on the banks of ‘the noble river Tywy, surrounded by woods and pastures’, still partly enclosed by its old walls.[[cite:cb04-gerald-carm]]",
        "-> place-moridunum.html | Moridunum, the Roman town",
        "-> person-myrddin.html | Myrddin",
        "Samuel Lewis, writing in 1849, recorded the belief that the princes of the south once held their chief court at Carmarthen, before the seat of their kingdom moved up the valley to Dinefwr.[[cite:cb04-lewis-carm]] The first Norman stronghold did not stand on the present site. In 1093 William fitz Baldwin, sheriff of Devon, was sent by William Rufus to plant a castle at Rhydygors, a ford on the Tywi about a mile south of the Roman fort. When he died in 1096, his garrison abandoned it.[[cite:cb04-lloyd-rhydygors,cb04-heneb-carm]]",
        "## The King’s Castle on the Bluff",
        "Henry I wanted a royal foothold in Wales that his own barons could not claim, and in about 1106 he ordered a castle built at Carmarthen. By 1109 his officer Walter, sheriff of Gloucester, was busy there in the king’s name.[[cite:cb04-ludlow-early,cb04-lloyd-rhydygors]] The new castle was not raised inside the Roman walls, where the old church of Llandeulyddog stood, but on a height close by, looking down on the river. A tall earthen motte was thrown up on the edge of the bluff, and the Tywi, navigable this far, let ships bring supplies straight from the sea.[[cite:cb04-lloyd-rhydygors,cb04-ludlow-early]]",
        "A town of merchants and craftsmen grew up at the castle gates, and it was called New Carmarthen, to tell it apart from Old Carmarthen round the church and the Roman ruins. From now on Carmarthen was always a royal fortress, and by 1130 it was a busy centre where money was gathered for the crown.[[cite:cb04-heneb-carm,cb04-lloyd-rhydygors]]",
        "## Gruffudd ap Rhys and the Night Attack",
        "The land around was not Norman land. Ystrad Tywi belonged to a powerful Welsh dynasty with its own kings and princes, and the castle stood in hostile country.[[cite:cb04-ludlow-early]] In 1116 Gruffudd ap Rhys, son of the last king of Deheubarth, came home from Ireland and rose to win back his father’s kingdom. He made a night attack on Carmarthen and burned the outer ward, though the garrison in the tower held out.[[cite:g07-brut-1113,cb04-ludlow-early]] Lewis tells how Gruffudd ordered his men to raise the shout of victory at the very first assault, so that the defenders were thrown into confusion.[[cite:cb04-lewis-carm]]",
        "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys",
        "## The Sons of Gruffudd ap Rhys",
        "In 1137 the castle was taken again, this time by Owain Gwynedd, and it was held by the Welsh.[[cite:cb04-ludlow-early,cb04-lewis-carm]] Earl Gilbert of Clare rebuilt it in 1145, but in 1146 Cadell ap Gruffudd and Hywel ab Owain Gwynedd won it ‘in a severe struggle’.[[cite:tb10-lloyd2-sons,b3f-brut-1146]] Lloyd tells how the Normans and Flemings of Dyfed came to win it back, and how Maredudd ap Gruffudd, little more than a boy, held it against a far greater force. He let the enemy climb their ladders and then flung them down into the ditch.[[cite:tb10-lloyd2-sons]] The chronicle said of him that ‘though he was young of age’ he ‘had the achievement of a knight’.[[cite:b3f-brut-1146]]",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd, prince and poet",
        "-> battle-dinweiler-and-carmarthen-won-back.html | Dinweiler and Carmarthen won back",
        "Cadell made Carmarthen the chief seat of his rule.[[cite:tb10-lloyd2-sons]] In 1150 he repaired the castle ‘for the ornament and strength of his kingdom’, the chronicle says, and the Welsh rebuilding of that year is the earliest known work on the castle by a Welsh prince.[[cite:b3f-brut-1150,cb04-ludlow-early]]",
        "## The Lord Rhys at the Gates",
        "By 1159 the castle was back in the king’s hands. In that year Rhys ap Gruffudd, the youngest of the brothers, laid siege to it, and Henry II had to send earls and an army to save it.[[cite:cb04-ludlow-early,cb04-lewis-carm]] Through the later twelfth century Rhys, ruling from Dinefwr, won lordship after lordship from the Normans, until he was the acknowledged ruler of the south-west.[[cite:cb04-ludlow-early]] The king knew how much was at stake: in 1181–3 Henry II spent £170 on Carmarthen, a great sum for the time, perhaps on stone, and the footings of a round tower have been found on the motte.[[cite:cb04-ludlow-early]]",
        "When Henry II died in 1189, Rhys took Laugharne and Llansteffan in a single onslaught and closely besieged Carmarthen.[[cite:b3f-lloyd-1189,cb04-gerald-carm]] Lewis records that, in his last campaigns, the Lord Rhys took the castle and broke it down.[[cite:cb04-lewis-carm]] By the time he died in 1197, only Carmarthen and Pembroke were left to the Normans in all south-west Wales.[[cite:cb04-ludlow-early]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> battle-the-lord-rhys-takes-the-castles.html | The Lord Rhys takes the castles",
        "## Llywelyn Takes Carmarthen in Five Days",
        "After the Lord Rhys, his sons fought over his lands, and Carmarthen became a royal prison. In 1213 his son Rhys Gryg was taken and shut up in the castle; he was set free in June 1215.[[cite:cc-lloyd2-rhysgryg]] That December, for the first time, all the princes of Wales followed Llywelyn ab Iorwerth to war. On 8 December he came against Carmarthen, and in five days it surrendered.[[cite:kw-lloyd-1215,b3g-brut-1215]] Kidwelly, Llansteffan, Laugharne and St Clears followed, then Cardigan and Cilgerran, and the chronicle remembered the march for its gentle peace and ‘fair winter weather, such as had never been seen or heard of before’.[[cite:hw5-bj-1215,kw-lloyd-1215]] The castle, still mostly of timber, was razed to the ground.[[cite:cb04-ludlow-early]]",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "Llywelyn kept Carmarthen and repaired it, and his men held it until 1223.[[cite:cb04-lewis-carm,cb04-ludlow-13c]] Then William Marshal, Earl of Pembroke, landed from Ireland, took Cardigan on 24 April and Carmarthen two days later.[[cite:b3g-lloyd-1223]] Llywelyn sent his son Gruffudd south with a great army. The two hosts fought across the Tywi until darkness parted them, and for days they faced each other over the river, until hunger forced Gruffudd home.[[cite:cb04-lewis-carm,b3g-lloyd-1223]]",
        "-> person-gruffudd-ap-llywelyn-fawr.html | Gruffudd ap Llywelyn",
        "-> battle-william-marshal-retakes-cardigan-and-carmarthen.html | William Marshal retakes Cardigan and Carmarthen",
        "## Stone Walls and the Siege of 1233",
        "Now the castle was rebuilt in stone. The walls were probably begun by Hubert de Burgh, and documents speak of the ‘five towers’ of the inner bailey and a shell-keep on the motte. The town was given its own stone wall in the 1230s.[[cite:cb04-ludlow-13c,cb04-heneb-carm]] The new walls were soon tested. In 1233 Richard Marshal, at odds with Henry III, joined with Welsh princes and besieged Carmarthen for three months.[[cite:cb04-lewis-carm,cb04-ludlow-13c]] In March 1234 a fleet came from Bristol to break the siege. The bridge was broken, and the old warrior Rhys Gryg, who had ridden beside Llywelyn for twenty years, was mortally wounded.[[cite:mm-lloyd-1234]] He died at Llandeilo Fawr and was buried at St Davids.[[cite:dwb-rhys-gryg]]",
        "-> battle-the-siege-of-carmarthen-and-the-bridge-on-the-tywi.html | The siege of Carmarthen and the bridge on the Tywi",
        "## The King’s Hall and the Wars of Llywelyn ap Gruffudd",
        "Henry III took the castle back into his own hands in 1241 and built a King’s Hall and a King’s Chamber. But a new wave of Welsh resistance was rising. Carmarthen was attacked in 1244 and 1246, and under Llywelyn ap Gruffudd most of Wales came under Welsh rule.[[cite:cb04-ludlow-13c]] In 1257 an army marched out from Carmarthen to win back the Tywi valley. On 2 June it met Maredudd ap Rhys, grandson of the Lord Rhys, at Coed Llathen near Llandeilo, and it was destroyed: more than two thousand men fell, among them their leader Stephen Bauzan. The fields there are still called the Field of Death, the Field of Vengeance, the Field of Groans and the Place of Shouting.[[cite:cb04-ludlow-13c]] The next year the seneschal of Carmarthen, Patrick de Chaworth, was defeated near Kidwelly, and the English fled back to Carmarthen.[[cite:t3b-coflein-kidwelly1258]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "Edward I waged his southern campaigns of 1276–7 and 1282–3 from Carmarthen. In 1282 his army marched up the Tywi again and was beaten once more near Llandeilo.[[cite:cb04-ludlow-13c]] Only after Llywelyn fell did the south-west pass into the king’s hands, and it was made into a county, Carmarthenshire, run from the castle.[[cite:cb04-ludlow-13c]]",
        "## The Capital of the South",
        "For two hundred years Carmarthen Castle was the centre of government for all south Wales, as Caernarfon was for the north. A Justiciar ruled there for the king, a Chamberlain kept the exchequer, and Edward I made the town the seat of his courts for South Wales.[[cite:cb04-ludlow-govt,cb04-lewis-carm]] In 1287 Rhys ap Maredudd of Dryslwyn rose in arms and burned Carmarthen ‘to the gates’, though he could not take the castle.[[cite:cb04-ludlow-govt]]",
        "-> person-rhys-ap-maredudd.html | Rhys ap Maredudd",
        "-> event-the-rising-of-rhys-ap-maredudd.html | The rising of Rhys ap Maredudd",
        "Inside the walls it was a crowded, noisy place. There were halls for the king, the knights and the queen, houses for the Justiciar and the Chamberlain, stables, kitchens, an armoury, a bakehouse, wine cellars and at least two chapels. The Welsh tenants of the lordship gave seventeen cows a year to the lord’s larder, the manor of Llanllwch west of the town grew its corn, and great quantities of French wine came up the river by ship.[[cite:cb04-ludlow-govt]] Richard II stayed here on his way to Ireland and back in 1399.[[cite:cb04-ludlow-govt]]",
        "## Owain Glyndŵr Takes the Town",
        "In July 1403 Owain Glyndŵr came down the Tywi valley. On 2 July the Cymry of Carmarthenshire rose and surrounded Dinefwr; within two days ‘all Caermarthenshire, Kidwelly, Carnwaltham, and Yskenyn’ had joined him.[[cite:kw-wylie-carew]] On 6 July his men entered Carmarthen across the bridge over the Tywi. With Owain rode Henry Dwn, Rhys Ddu, Rhys ap Gruffudd ap Llywelyn and Rhys Gethin, and the constable, Wigmore, yielded up the castle.[[cite:cc-ellis-hanard,b3h-ogs-carm]] The keeper of Dinefwr wrote to warn the king that Owain had 8,240 spears, and signed himself ‘yn hast and yn dred’.[[cite:cc-ellis-hanard]] Carmarthen was then the chief port of the south-west, with wool and hides on its quays, and John Llwyd, a leading merchant of the town, joined Owain.[[cite:b3h-ogs-carm]]",
        "-> battle-owain-takes-carmarthen.html | Owain takes Carmarthen",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "At Carmarthen Owain sent for Hopcyn ap Tomas of Gower, a patron of poets and collector of Welsh manuscripts, who was held to be a ‘maister of Brut’, to tell him what the old prophecies said of his fortune.[[cite:kw-wylie-carew,g1a-dwb-hopcyn]] Henry IV came in person two months later and won the castle back, and left a garrison of about three hundred soldiers.[[cite:cb04-ludlow-later]] In October French and Breton ships landed in Carmarthen Bay to help Owain.[[cite:kw-wylie-french]]",
        "-> person-hopcyn-ap-tomos.html | Hopcyn ap Tomas",
        "In 1405 a French army landed in Milford Haven. Welsh and French together, some ten thousand strong, marched on Carmarthen and received the castle’s surrender a second time, and they held it for nearly a year.[[cite:cb04-ludlow-later,b3h-ogs-woodbury]] When the war was over, the town walls were extended and the gatehouse, which had been destroyed, was rebuilt in 1409. That gatehouse still stands today.[[cite:cb04-ludlow-later,cb04-ludlow-tour]]",
        "-> event-the-french-land.html | The French land",
        "## The Eisteddfod of Carmarthen",
        "The town that the castle guarded was also a home of Welsh learning. The Black Book of Carmarthen, one of the earliest surviving manuscripts written wholly in Cymraeg, takes its name from the Priory of St John the Evangelist and Teulyddog, where it is thought to have been written about 1250.[[cite:g03-nlw-black]] About 1450, when Gruffudd ap Nicolas was at the height of his power, a great eisteddfod was held at Carmarthen. He sat in judgement over the poets, the chair was given to Dafydd ab Edmwnd, and the bardic metres were set in order.[[cite:g04-dwb-gapn,cb04-lewis-carm]]",
        "-> event-the-black-book-of-carmarthen.html | The Black Book of Carmarthen",
        "-> event-the-carmarthen-eisteddfod.html | The Carmarthen Eisteddfod",
        "-> person-dafydd-ab-edmwnd.html | Dafydd ab Edmwnd",
        "## Tudors and the Civil War",
        "In August 1485, after Henry Tudor landed at Milford Haven, a division of his army passed through Carmarthen under Rhys ap Thomas, who joined him at Shrewsbury with a great body of Welsh followers.[[cite:cb04-lewis-carm]] The Laws in Wales Act of 1535 ended the castle’s days as a seat of government, though courts were held there for about another century.[[cite:cb04-ludlow-govt]]",
        "-> person-rhys-ap-thomas.html | Sir Rhys ap Thomas",
        "In the Civil War Carmarthen was the strongest Royalist hold in the south-west, though its garrison was small and the town had only a mud wall. In April 1644 Rowland Laugharne and the admiral Swanley took it, and an old roll of Carmarthen says ‘the towne of Carmarthen was gotten by the sword by Pembrokeshire men’.[[cite:cb04-phil-carm]] By June Sir Charles Gerard had taken it back for the king and was fortifying it.[[cite:cb04-phil-carm]] A great earthwork was thrown round the town, and part of it, the Bulwarks, still survives, the only defence of its kind left in Britain. After the king’s defeat the castle surrendered to Parliament and was slighted, and in 1660 it was said to be ‘quite demolished’.[[cite:cb04-ludlow-later]]",
        "-> person-rowland-laugharne.html | Rowland Laugharne",
        "## From Gaol to County Hall",
        "The castle had always held prisoners, and one of its towers was called the Prison Tower. After the Civil War the inner bailey went on as the county gaol.[[cite:cb04-ludlow-gaol]] Conditions were so dreadful that it was rebuilt in 1789–92, on the advice of the reformer John Howard and to designs by the architect John Nash, with cells round open courtyards, a chapel and an infirmary.[[cite:cb04-ludlow-gaol,cb04-heneb-carm]] The gaol was rebuilt again in 1868–9 and closed in 1922. It was pulled down in the 1930s, and County Hall was built on the site between 1939 and 1955.[[cite:cb04-ludlow-gaol]]",
        "## What Can Be Seen Today",
        "Since 1993 the county council has cleared, dug and conserved the remains, and they can be explored again.[[cite:cb04-ludlow-gaol,cb04-ludlow-tour]] The motte, thrown up in about 1106, is more than 10 metres high and 30 metres across. A steep flight of steps leads up from the County Hall car park to its top, where a shell-keep wall partly wraps round the mound, as at Berkeley and Farnham in England.[[cite:cb04-ludlow-tour]] From the top there are fine views over the old town, whose back walls still run out from the motte along the lines of the medieval burgage plots.[[cite:cb04-ludlow-tour,cb04-heneb-carm]]",
        "The great gatehouse of 1409 stands 13 metres high over Nott Square, the medieval marketplace, and it is still the main way in from the town. Two round towers flank the gate passage, which was closed by a portcullis and guarded by chutes for dropping missiles, and above them is the constable’s chamber.[[cite:cb04-ludlow-tour]] In 2003 diggers found the stone piers of the medieval bridge that once crossed the ditch in front of it.[[cite:cb04-ludlow-tour]] On the side above the river rises the Southwest Tower, three storeys and 15 metres high, with bold spur buttresses. It may be the Prison Tower named in 1321, and it was hidden behind houses until 1994–5.[[cite:cb04-ludlow-tour]] Beside it the Square Tower looks down over the Tywi, the river that brought the castle its ships, its wine and its enemies.[[cite:cb04-ludlow-tour]]",
        "## More to Read",
        "-> town-carmarthen.html | The town of Carmarthen",
        "-> place-dinefwr.html | Dinefwr, seat of the princes of Deheubarth",
        "-> place-kidwelly.html | Kidwelly Castle",
        "-> place-llanymddyfri.html | Llandovery Castle, up the Tywi",
    ],
    cy=[
        "Ar glogwyn serth uwchben afon Tywi, lle hwyliai llongau i fyny o’r môr gynt, saif yr hyn sydd ar ôl o Gastell Caerfyrddin. Dim ond Neuadd y Sir a wêl y rhan fwyaf o deithwyr heddiw, yr adeilad mawr tebyg i château Ffrengig sy’n codi uwchben y ffordd i’r gorllewin. Ac eto oddi tani ac o’i chwmpas mae olion un o gestyll mwyaf Cymru, a fu unwaith yn ymestyn dros bron i hectar.[[cite:cb04-ludlow-gaol,cb04-ludlow-tour]] Am dros dri chan mlynedd daeth tywysogion Deheubarth, Llywelyn Fawr ac Owain Glyndŵr yn erbyn y muriau hyn, a dro ar ôl tro fe’u henillwyd ganddynt. Dyma stori’r castell a ddaliai allwedd y de-orllewin.",
        "|| Saif | Ar glogwyn uwchben Tywi, ar ben Sgwâr Nott, Caerfyrddin[[cite:cb04-ludlow-tour]]",
        "|| Sefydlwyd | Tua 1106, ar orchymyn Harri I[[cite:cb04-ludlow-early]]",
        "|| Enillwyd gan y Cymry | 1137, 1146, 1215, 1403 a 1405[[cite:cb04-ludlow-early,b3f-brut-1146,b3g-brut-1215,cb04-ludlow-later]]",
        "|| Porthdy | Ailgodwyd yn 1409, 13 metr o uchder[[cite:cb04-ludlow-tour]]",
        "|| Defnydd diweddarach | Carchar y sir, yna Neuadd y Sir[[cite:cb04-ludlow-gaol]]",
        "## Moridunum a’r Rhyd yn Rhydygors",
        "Mae Caerfyrddin fil o flynyddoedd yn hŷn na’i chastell. Cododd y Rhufeiniaid gaer Moridunum yma yn 75 OC, ac erbyn dechrau’r ail ganrif roedd tref wedi tyfu wrth ei hochr, gydag adeiladau dinesig ac amffitheatr. Mae gan Gaerfyrddin hawl dda i fod yn dref hynaf Cymru.[[cite:g03-coflein-carmarthen,cb04-heneb-carm,cb04-ludlow-early]] Cysylltir ei henw Cymraeg, Caerfyrddin, yn nhraddodiad Cymru â Myrddin, a oedd yn enwog am ei farddoniaeth broffwydol, ac ysgrifennodd Sieffre o Fynwy yn 1138 mai o Gaerfyrddin y deuai Myrddin.[[cite:g03-coflein-carmarthen]] Pan ddaeth Gerallt Gymro yma yn 1188, cafodd ‘y ddinas hynafol hon’ ar lan ‘afon fonheddig Tywi, ynghanol coed a phorfeydd’, a rhan o’i hen furiau yn dal o’i chwmpas.[[cite:cb04-gerald-carm]]",
        "-> place-moridunum.html | Moridunum, y dref Rufeinig",
        "-> person-myrddin.html | Myrddin",
        "Cofnododd Samuel Lewis, yn 1849, y gred fod tywysogion y de unwaith yn cadw eu prif lys yng Nghaerfyrddin, cyn i sedd eu teyrnas symud i fyny’r dyffryn i Ddinefwr.[[cite:cb04-lewis-carm]] Nid ar y safle presennol y safai’r cadarnle Normanaidd cyntaf. Yn 1093 anfonwyd William fitz Baldwin, siryf Dyfnaint, gan Wilym Goch i blannu castell yn Rhydygors, rhyd ar Dywi tua milltir i’r de o’r gaer Rufeinig. Pan fu farw yn 1096, gadawodd ei garsiwn y lle.[[cite:cb04-lloyd-rhydygors,cb04-heneb-carm]]",
        "## Castell y Brenin ar y Clogwyn",
        "Roedd Harri I am gael troedle brenhinol yng Nghymru na allai ei farwniaid ei hun ei hawlio, a thua 1106 gorchmynnodd godi castell yng Nghaerfyrddin. Erbyn 1109 roedd ei swyddog Walter, siryf Caerloyw, wrthi yno yn enw’r brenin.[[cite:cb04-ludlow-early,cb04-lloyd-rhydygors]] Ni chodwyd y castell newydd o fewn y muriau Rhufeinig, lle safai hen eglwys Llandeulyddog, ond ar fryn gerllaw, yn edrych i lawr ar yr afon. Codwyd tomen bridd uchel ar ymyl y clogwyn, a gellid hwylio Tywi hyd yma, felly gallai llongau ddod â chyflenwadau yn syth o’r môr.[[cite:cb04-lloyd-rhydygors,cb04-ludlow-early]]",
        "Tyfodd tref o fasnachwyr a chrefftwyr wrth byrth y castell, a’i galw’n Gaerfyrddin Newydd, i’w gwahaniaethu oddi wrth yr Hen Gaerfyrddin o gwmpas yr eglwys a’r adfeilion Rhufeinig. O hyn allan caer frenhinol oedd Caerfyrddin bob amser, ac erbyn 1130 roedd yn ganolfan brysur lle cesglid arian i’r goron.[[cite:cb04-heneb-carm,cb04-lloyd-rhydygors]]",
        "## Gruffudd ap Rhys a’r Ymosodiad Liw Nos",
        "Nid tir Normanaidd oedd y wlad o gwmpas. Perthynai Ystrad Tywi i linach Gymreig rymus â’i brenhinoedd a’i thywysogion ei hun, a safai’r castell mewn gwlad elyniaethus.[[cite:cb04-ludlow-early]] Yn 1116 daeth Gruffudd ap Rhys, mab brenin olaf Deheubarth, adref o Iwerddon a chodi i ennill teyrnas ei dad yn ôl. Ymosododd liw nos ar Gaerfyrddin a llosgi’r ward allanol, er i’r garsiwn yn y tŵr ddal eu tir.[[cite:g07-brut-1113,cb04-ludlow-early]] Dywed Lewis i Ruffudd orchymyn i’w wŷr godi bloedd buddugoliaeth ar yr ymosodiad cyntaf un, nes taflu’r amddiffynwyr i ddryswch.[[cite:cb04-lewis-carm]]",
        "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys",
        "## Meibion Gruffudd ap Rhys",
        "Yn 1137 cipiwyd y castell eto, y tro hwn gan Owain Gwynedd, a’r Cymry a’i daliodd.[[cite:cb04-ludlow-early,cb04-lewis-carm]] Ailgododd yr Iarll Gilbert o Clare ef yn 1145, ond yn 1146 enillodd Cadell ap Gruffudd a Hywel ab Owain Gwynedd ef ‘drwy gadarn ymrysson’.[[cite:tb10-lloyd2-sons,b3f-brut-1146]] Adrodda Lloyd sut y daeth Normaniaid a Ffleminiaid Dyfed i’w ennill yn ôl, a sut y daliodd Maredudd ap Gruffudd, nad oedd fawr mwy na bachgen, ef yn erbyn llu llawer mwy. Gadawodd i’r gelyn ddringo eu hysgolion ac yna eu taflu i lawr i’r ffos.[[cite:tb10-lloyd2-sons]] Dywedodd y cronicl amdano ‘er ei fod yn ifanc o oed’ fod ganddo ‘gamp marchog’.[[cite:b3f-brut-1146]]",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd, tywysog a bardd",
        "-> battle-dinweiler-and-carmarthen-won-back.html | Ennill Dinweiler a Chaerfyrddin yn ôl",
        "Gwnaeth Cadell Gaerfyrddin yn brif sedd ei deyrnasiad.[[cite:tb10-lloyd2-sons]] Yn 1150 atgyweiriodd y castell ‘er harddwch a chadernid ei deyrnas’, medd y cronicl, a’r ailgodi Cymreig hwnnw yw’r gwaith cynharaf a wyddys ar y castell gan dywysog o Gymro.[[cite:b3f-brut-1150,cb04-ludlow-early]]",
        "## Yr Arglwydd Rhys wrth y Pyrth",
        "Erbyn 1159 roedd y castell yn ôl yn nwylo’r brenin. Y flwyddyn honno gwarchaeodd Rhys ap Gruffudd, yr ieuengaf o’r brodyr, arno, a bu raid i Harri II anfon ieirll a byddin i’w achub.[[cite:cb04-ludlow-early,cb04-lewis-carm]] Drwy ddiwedd y ddeuddegfed ganrif enillodd Rhys, a deyrnasai o Ddinefwr, arglwyddiaeth ar ôl arglwyddiaeth oddi ar y Normaniaid, nes ei fod yn rheolwr cydnabyddedig y de-orllewin.[[cite:cb04-ludlow-early]] Gwyddai’r brenin faint oedd yn y fantol: yn 1181–3 gwariodd Harri II £170 ar Gaerfyrddin, swm mawr yn y dyddiau hynny, ar gerrig efallai, a chafwyd sylfeini tŵr crwn ar y domen.[[cite:cb04-ludlow-early]]",
        "Pan fu farw Harri II yn 1189, cipiodd Rhys Dalacharn a Llansteffan mewn un rhuthr a gwarchae’n dynn ar Gaerfyrddin.[[cite:b3f-lloyd-1189,cb04-gerald-carm]] Cofnoda Lewis i’r Arglwydd Rhys, yn ei ymgyrchoedd olaf, gipio’r castell a’i chwalu.[[cite:cb04-lewis-carm]] Erbyn ei farw yn 1197, dim ond Caerfyrddin a Phenfro oedd ar ôl i’r Normaniaid yn holl dde-orllewin Cymru.[[cite:cb04-ludlow-early]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> battle-the-lord-rhys-takes-the-castles.html | Yr Arglwydd Rhys yn cipio’r cestyll",
        "## Llywelyn yn Cipio Caerfyrddin mewn Pum Niwrnod",
        "Wedi’r Arglwydd Rhys bu ei feibion yn ymladd am ei diroedd, ac aeth Caerfyrddin yn garchar brenhinol. Yn 1213 daliwyd ei fab Rhys Gryg a’i gau yn y castell; fe’i rhyddhawyd ym Mehefin 1215.[[cite:cc-lloyd2-rhysgryg]] Y Rhagfyr hwnnw, am y tro cyntaf, dilynodd holl dywysogion Cymru Lywelyn ab Iorwerth i ryfel. Ar 8 Rhagfyr daeth yn erbyn Caerfyrddin, ac ymhen pum niwrnod fe’i hildiwyd.[[cite:kw-lloyd-1215,b3g-brut-1215]] Dilynodd Cydweli, Llansteffan, Talacharn a Sanclêr, yna Aberteifi a Chilgerran, a chofiodd y cronicl am yr ymgyrch am ei hedwch araf a’i ‘thegwch hinon y gaeaf, na welwyd na chlywyd ei fath o’r blaen’.[[cite:hw5-bj-1215,kw-lloyd-1215]] Chwalwyd y castell, a oedd yn bren gan mwyaf o hyd, yn ulw.[[cite:cb04-ludlow-early]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "Cadwodd Llywelyn Gaerfyrddin a’i atgyweirio, a daliodd ei wŷr ef hyd 1223.[[cite:cb04-lewis-carm,cb04-ludlow-13c]] Yna glaniodd William Marshal, Iarll Penfro, o Iwerddon, cipio Aberteifi ar 24 Ebrill a Chaerfyrddin ddeuddydd wedyn.[[cite:b3g-lloyd-1223]] Anfonodd Llywelyn ei fab Gruffudd i’r de gyda byddin fawr. Ymladdodd y ddau lu ar draws Tywi nes i’r tywyllwch eu gwahanu, ac am ddyddiau buont yn wynebu ei gilydd dros yr afon, nes i newyn yrru Gruffudd adref.[[cite:cb04-lewis-carm,b3g-lloyd-1223]]",
        "-> person-gruffudd-ap-llywelyn-fawr.html | Gruffudd ap Llywelyn",
        "-> battle-william-marshal-retakes-cardigan-and-carmarthen.html | William Marshal yn adennill Aberteifi a Chaerfyrddin",
        "## Muriau Cerrig a Gwarchae 1233",
        "Yn awr ailgodwyd y castell o gerrig. Hubert de Burgh a ddechreuodd y muriau fwy na thebyg, ac mae dogfennau’n sôn am ‘bum tŵr’ y beili mewnol a gorthwr cragen ar y domen. Cafodd y dref ei mur cerrig ei hun yn y 1230au.[[cite:cb04-ludlow-13c,cb04-heneb-carm]] Profwyd y muriau newydd yn fuan. Yn 1233 ymunodd Richard Marshal, a oedd yn groes i Harri III, â thywysogion Cymru a gwarchae ar Gaerfyrddin am dri mis.[[cite:cb04-lewis-carm,cb04-ludlow-13c]] Ym Mawrth 1234 daeth llynges o Fryste i dorri’r gwarchae. Torrwyd y bont, a chafodd yr hen ryfelwr Rhys Gryg, a fuasai’n marchogaeth wrth ochr Llywelyn am ugain mlynedd, ei glwyfo’n angheuol.[[cite:mm-lloyd-1234]] Bu farw yn Llandeilo Fawr a’i gladdu yn Nhyddewi.[[cite:dwb-rhys-gryg]]",
        "-> battle-the-siege-of-carmarthen-and-the-bridge-on-the-tywi.html | Gwarchae Caerfyrddin a’r bont ar Dywi",
        "## Neuadd y Brenin a Rhyfeloedd Llywelyn ap Gruffudd",
        "Cymerodd Harri III y castell yn ôl i’w ddwylo ei hun yn 1241 a chodi Neuadd y Brenin a Siambr y Brenin. Ond roedd ton newydd o wrthsafiad Cymreig yn codi. Ymosodwyd ar Gaerfyrddin yn 1244 a 1246, a than Lywelyn ap Gruffudd daeth y rhan fwyaf o Gymru dan reolaeth y Cymry.[[cite:cb04-ludlow-13c]] Yn 1257 gorymdeithiodd byddin allan o Gaerfyrddin i adennill dyffryn Tywi. Ar 2 Mehefin cyfarfu â Maredudd ap Rhys, ŵyr yr Arglwydd Rhys, yng Nghoed Llathen ger Llandeilo, a’i dinistrio: syrthiodd dros ddwy fil o wŷr, gan gynnwys eu harweinydd Stephen Bauzan. Gelwir y caeau yno o hyd yn Gae Tranc, Cae Dial, Cae Ochain a Chongl y Waedd.[[cite:cb04-ludlow-13c]] Y flwyddyn wedyn trechwyd distain Caerfyrddin, Patrick de Chaworth, ger Cydweli, a ffodd y Saeson yn ôl i Gaerfyrddin.[[cite:t3b-coflein-kidwelly1258]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "O Gaerfyrddin y dygodd Edward I ei ymgyrchoedd yn y de yn 1276–7 a 1282–3. Yn 1282 gorymdeithiodd ei fyddin i fyny Tywi eto a chael ei threchu unwaith yn rhagor ger Llandeilo.[[cite:cb04-ludlow-13c]] Dim ond wedi cwymp Llywelyn yr aeth y de-orllewin i ddwylo’r brenin, a’i wneud yn sir, Sir Gaerfyrddin, a weinyddid o’r castell.[[cite:cb04-ludlow-13c]]",
        "## Prifddinas y De",
        "Am ddau gan mlynedd Castell Caerfyrddin oedd canolfan llywodraeth de Cymru gyfan, fel Caernarfon i’r gogledd. Rheolai Prifustus yno dros y brenin, cadwai Siambrlen y trysorlys, a gwnaeth Edward I y dref yn sedd ei lysoedd i Dde Cymru.[[cite:cb04-ludlow-govt,cb04-lewis-carm]] Yn 1287 cododd Rhys ap Maredudd o’r Dryslwyn mewn arfau a llosgi Caerfyrddin ‘hyd y pyrth’, er na allai gipio’r castell.[[cite:cb04-ludlow-govt]]",
        "-> person-rhys-ap-maredudd.html | Rhys ap Maredudd",
        "-> event-the-rising-of-rhys-ap-maredudd.html | Gwrthryfel Rhys ap Maredudd",
        "Y tu mewn i’r muriau roedd yn lle prysur a swnllyd. Roedd neuaddau i’r brenin, y marchogion a’r frenhines, tai i’r Prifustus a’r Siambrlen, stablau, ceginau, arfdy, popty, selerau gwin ac o leiaf ddau gapel. Rhoddai tenantiaid Cymreig yr arglwyddiaeth ddwy fuwch ar bymtheg y flwyddyn i bantri’r arglwydd, tyfai maenor Llanllwch i’r gorllewin o’r dref ei ŷd, a deuai llawer iawn o win Ffrainc i fyny’r afon ar longau.[[cite:cb04-ludlow-govt]] Arhosodd Rhisiart II yma ar ei ffordd i Iwerddon ac yn ôl yn 1399.[[cite:cb04-ludlow-govt]]",
        "## Owain Glyndŵr yn Cipio’r Dref",
        "Ym mis Gorffennaf 1403 daeth Owain Glyndŵr i lawr dyffryn Tywi. Ar 2 Gorffennaf cododd Cymry Sir Gaerfyrddin ac amgylchynu Dinefwr; ymhen deuddydd roedd ‘all Caermarthenshire, Kidwelly, Carnwaltham, and Yskenyn’ wedi ymuno ag ef.[[cite:kw-wylie-carew]] Ar 6 Gorffennaf aeth ei wŷr i mewn i Gaerfyrddin dros y bont ar Dywi. Gydag Owain marchogai Henry Dwn, Rhys Ddu, Rhys ap Gruffudd ap Llywelyn a Rhys Gethin, ac ildiodd y cwnstabl, Wigmore, y castell.[[cite:cc-ellis-hanard,b3h-ogs-carm]] Ysgrifennodd ceidwad Dinefwr i rybuddio’r brenin fod gan Owain 8,240 o waywffyn, a’i lofnodi ei hun ‘yn hast and yn dred’.[[cite:cc-ellis-hanard]] Caerfyrddin oedd prif borthladd y de-orllewin bryd hynny, gyda gwlân a chrwyn ar ei chei, ac ymunodd John Llwyd, un o brif fasnachwyr y dref, ag Owain.[[cite:b3h-ogs-carm]]",
        "-> battle-owain-takes-carmarthen.html | Owain yn cipio Caerfyrddin",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "Yng Nghaerfyrddin anfonodd Owain am Hopcyn ap Tomas o Ŵyr, noddwr beirdd a chasglwr llawysgrifau Cymraeg, a gyfrifid yn ‘maister of Brut’, i ddweud wrtho beth a ddywedai’r hen broffwydoliaethau am ei ffawd.[[cite:kw-wylie-carew,g1a-dwb-hopcyn]] Daeth Harri IV ei hun ddeufis yn ddiweddarach ac ennill y castell yn ôl, a gadael garsiwn o tua thri chant o filwyr.[[cite:cb04-ludlow-later]] Ym mis Hydref glaniodd llongau Ffrengig a Llydewig ym Mae Caerfyrddin i helpu Owain.[[cite:kw-wylie-french]]",
        "-> person-hopcyn-ap-tomos.html | Hopcyn ap Tomas",
        "Yn 1405 glaniodd byddin Ffrengig yn Aberdaugleddau. Gorymdeithiodd y Cymry a’r Ffrancod gyda’i gilydd, tua deng mil ohonynt, ar Gaerfyrddin a derbyn ildio’r castell eilwaith, a’i ddal am bron i flwyddyn.[[cite:cb04-ludlow-later,b3h-ogs-woodbury]] Wedi’r rhyfel estynnwyd muriau’r dref ac ailgodwyd y porthdy, a ddinistriwyd, yn 1409. Mae’r porthdy hwnnw’n sefyll o hyd.[[cite:cb04-ludlow-later,cb04-ludlow-tour]]",
        "-> event-the-french-land.html | Y Ffrancod yn glanio",
        "## Eisteddfod Caerfyrddin",
        "Roedd y dref a warchodai’r castell hefyd yn gartref i ddysg Gymraeg. Mae Llyfr Du Caerfyrddin, un o’r llawysgrifau cynharaf sydd wedi goroesi a ysgrifennwyd yn gyfan gwbl yn Gymraeg, yn cael ei enw o Briordy Ioan Efengylydd a Theulyddog, lle credir iddo gael ei ysgrifennu tua 1250.[[cite:g03-nlw-black]] Tua 1450, pan oedd Gruffudd ap Nicolas ar anterth ei rym, cynhaliwyd eisteddfod fawr yng Nghaerfyrddin. Ef a farnai’r beirdd, rhoddwyd y gadair i Ddafydd ab Edmwnd, a rhoddwyd trefn ar y mesurau caeth.[[cite:g04-dwb-gapn,cb04-lewis-carm]]",
        "-> event-the-black-book-of-carmarthen.html | Llyfr Du Caerfyrddin",
        "-> event-the-carmarthen-eisteddfod.html | Eisteddfod Caerfyrddin",
        "-> person-dafydd-ab-edmwnd.html | Dafydd ab Edmwnd",
        "## Y Tuduriaid a’r Rhyfel Cartref",
        "Ym mis Awst 1485, wedi i Harri Tudur lanio yn Aberdaugleddau, aeth rhan o’i fyddin drwy Gaerfyrddin dan Rys ap Thomas, a ymunodd ag ef yn Amwythig gyda llu mawr o ddilynwyr Cymreig.[[cite:cb04-lewis-carm]] Daeth Deddf Cyfreithiau yng Nghymru 1535 â dyddiau’r castell yn sedd llywodraeth i ben, er i lysoedd gael eu cynnal yno am ryw ganrif arall.[[cite:cb04-ludlow-govt]]",
        "-> person-rhys-ap-thomas.html | Syr Rhys ap Thomas",
        "Yn y Rhyfel Cartref Caerfyrddin oedd cadarnle cryfaf y Brenhinwyr yn y de-orllewin, er mai bach oedd ei garsiwn ac nad oedd gan y dref ond mur o fwd. Ym mis Ebrill 1644 cipiodd Rowland Laugharne a’r llyngesydd Swanley hi, a dywed hen rôl o Gaerfyrddin ‘the towne of Carmarthen was gotten by the sword by Pembrokeshire men’.[[cite:cb04-phil-carm]] Erbyn Mehefin roedd Syr Charles Gerard wedi’i hennill yn ôl dros y brenin ac yn ei chryfhau.[[cite:cb04-phil-carm]] Codwyd gwrthglawdd mawr o gwmpas y dref, ac mae rhan ohono, y Bulwarks, wedi goroesi, yr unig amddiffynfa o’i bath sydd ar ôl ym Mhrydain. Wedi trechu’r brenin ildiodd y castell i’r Senedd a’i ddifetha, ac yn 1660 dywedwyd ei fod ‘wedi’i ddymchwel yn llwyr’.[[cite:cb04-ludlow-later]]",
        "-> person-rowland-laugharne.html | Rowland Laugharne",
        "## O Garchar i Neuadd y Sir",
        "Bu carcharorion yn y castell erioed, a gelwid un o’i dyrau yn Dŵr y Carchar. Wedi’r Rhyfel Cartref parhaodd y beili mewnol yn garchar y sir.[[cite:cb04-ludlow-gaol]] Roedd yr amodau mor enbyd nes ei ailgodi yn 1789–92, ar gyngor y diwygiwr John Howard ac i gynlluniau’r pensaer John Nash, gyda chelloedd o gwmpas buarthau agored, capel ac ysbyty.[[cite:cb04-ludlow-gaol,cb04-heneb-carm]] Ailgodwyd y carchar eto yn 1868–9 a’i gau yn 1922. Fe’i tynnwyd i lawr yn y 1930au, a chodwyd Neuadd y Sir ar y safle rhwng 1939 a 1955.[[cite:cb04-ludlow-gaol]]",
        "## Yr Hyn a Welir Heddiw",
        "Er 1993 mae’r cyngor sir wedi clirio, cloddio a diogelu’r olion, a gellir eu crwydro unwaith eto.[[cite:cb04-ludlow-gaol,cb04-ludlow-tour]] Mae’r domen, a godwyd tua 1106, dros 10 metr o uchder a 30 metr ar draws. Mae rhes serth o risiau yn arwain i fyny o faes parcio Neuadd y Sir i’w phen, lle mae mur gorthwr cragen yn rhannol lapio am y domen, fel yn Berkeley a Farnham yn Lloegr.[[cite:cb04-ludlow-tour]] O’r copa mae golygfeydd gwych dros yr hen dref, y mae ei muriau cefn yn dal i redeg allan o’r domen ar hyd llinellau lleiniau bwrdais yr Oesoedd Canol.[[cite:cb04-ludlow-tour,cb04-heneb-carm]]",
        "Saif porthdy mawr 1409 yn 13 metr o uchder uwchben Sgwâr Nott, marchnadfa’r Oesoedd Canol, a dyma’r brif fynedfa o’r dref o hyd. Mae dau dŵr crwn o boptu’r porth, a gaeid gan borthcwlis ac a warchodid gan dyllau i ollwng taflegrau, ac uwch eu pennau mae siambr y cwnstabl.[[cite:cb04-ludlow-tour]] Yn 2003 cafodd cloddwyr bileri cerrig y bont ganoloesol a groesai’r ffos o’i flaen.[[cite:cb04-ludlow-tour]] Ar yr ochr uwchben yr afon cyfyd Tŵr y De-orllewin, tri llawr a 15 metr o uchder, gyda bwtresi sbardun cryfion. Efallai mai hwn yw Tŵr y Carchar a enwyd yn 1321, a bu ynghudd y tu ôl i dai hyd 1994–5.[[cite:cb04-ludlow-tour]] Wrth ei ymyl mae’r Tŵr Sgwâr yn edrych i lawr dros Dywi, yr afon a ddaeth â’i longau, ei win a’i elynion i’r castell.[[cite:cb04-ludlow-tour]]",
        "## Rhagor i’w Ddarllen",
        "-> town-carmarthen.html | Tref Caerfyrddin",
        "-> place-dinefwr.html | Dinefwr, sedd tywysogion Deheubarth",
        "-> place-kidwelly.html | Castell Cydweli",
        "-> place-llanymddyfri.html | Castell Llanymddyfri, i fyny Tywi",
    ],
)


LONG["llanymddyfri"] = dict(
    en=[
        "On a rocky knoll in the middle of Llandovery stand the broken towers of a castle that was won and lost by the princes of Deheubarth more often than almost any other in Wales. Here, in 1401, Llywelyn ap Gruffudd Fychan of Caeo gave his life rather than betray Owain Glyndŵr, and beside the walls his tall steel figure now keeps watch over the town.[[cite:lp-llanymddyfri-cadw,g46-usk-caeo,g31-natgeo-caeo,g03-tel-caeo]] This is the castle of the Cantref Bychan, and its story is told by the chronicles of the princes, by an eyewitness churchman, and by the town that grew up around it.",
        "|| Stands | On a rock outcrop beside the main car park, Llandovery[[cite:lp-llanymddyfri-cadw]]",
        "|| Founded | Before 1116, by Richard fitz Pons[[cite:cb04-lloyd-llandovery,lp-llanymddyfri-cadw]]",
        "|| Stone castle | Late 13th century[[cite:lp-llanymddyfri-cadw]]",
        "|| Llywelyn ap Gruffudd Fychan died | 9 October 1401[[cite:g46-usk-caeo,g03-ogs-1401]]",
        "|| Listed | Grade II*, and a scheduled monument[[cite:lp-llanymddyfri-cadw]]",
        "## The Church Amid the Waters",
        "Llandovery stands where many streams run together on their way to the Tywi. The castle was built near the old church of St Dingad, and so the place was called Llanymddyfri, ‘the church amid the waters’.[[cite:cb04-lloyd-llandovery]] People had come this way long before the castle. On the hill above the town, at Llanfair-ar-y-bryn, the Romans built a fort in the 70s AD, thought to be Alabum, and the walls of St Mary’s church there still hold pieces of Roman tile.[[cite:g03-coflein-llanfair-alabum]]",
        "-> town-llandovery.html | The town of Llandovery",
        "## Richard fitz Pons and His Welsh Castellan",
        "The castle was first raised for the Norman Richard fitz Pons, who was given the cantref of Cantref Bychan by the king. It was made by cutting a natural mound into a stronghold, with a small bailey and perhaps further enclosures to the north.[[cite:lp-llanymddyfri-coflein,lp-llanymddyfri-cadw,cb04-lloyd-llandovery]] Richard is not known to have had any other castle in the cantref, and he put even this one into the keeping of a local Welsh lord, Maredudd ap Rhydderch ap Caradog.[[cite:cb04-lloyd-llandovery]]",
        "In 1116 Gruffudd ap Rhys, the heir of Deheubarth, rose to win back his father’s land. He came against Llandovery and burned the outworks, but Maredudd held the keep so stoutly that it could not be taken.[[cite:cb04-lloyd-llandovery,g07-brut-1113,f29a-lewis-llandovery]] Twenty years later, in the great rising of 1136, the Welsh of Cantref Bychan rose again, led by a son of Maredudd ap Rhydderch, and the Clifford family, heirs of Richard fitz Pons, lost all authority around Llandovery.[[cite:cb04-lloyd-llandovery]]",
        "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys",
        "## The Lord Rhys Takes the Castle",
        "Henry II knew how much this castle mattered. Between 1159 and 1162 he spent heavily on it, ‘as though it were one of the buttresses of the realm’, in J. E. Lloyd’s words.[[cite:lp-llanymddyfri-cadw,cb04-lloyd-llandovery]] It was not enough. The chronicle of the princes tells how the trouble began. Walter Clifford, whose castle Llandovery was, carried off plunder from the land of Rhys ap Gruffudd and killed many of his people. Rhys sent messengers to tell the king, but the king would give him no redress. So Rhys joined his war-band at Llandovery and won the castle.[[cite:cb04-brut-llandovery]] Lewis puts this in 1158, and Lloyd records the Lord Rhys taking the castle in 1162.[[cite:f29a-lewis-llandovery,cb04-lloyd-llandovery]] Llandovery had become a castle of Deheubarth.",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "## The Sons and Grandsons of the Lord Rhys",
        "After the Lord Rhys, his sons and grandsons held the castle in turn, and its story is the story of their family. In 1195 two of his sons, Rhys Gryg and the young Maredudd, made an understanding with the men of Cantref Mawr and Cantref Bychan and took both Dinefwr and Llandovery.[[cite:cb04-lloyd-llandovery,cc-lloyd2-rhysgryg]] Maredudd became lord of Cantref Bychan and its castle, but on 2 July 1201 he was killed in Carnwyllion.[[cite:cb04-lloyd-llandovery]] The chronicle of the princes mourned him in words that still ring.",
        "> An extremely courteous young man, the terror of his enemies, the love of his friends, being like a lightning of fire between armed hosts, the hope of the South Wales men, the dread of England, the honour of the cities, and the ornament of the world. | Brut y Tywysogion, on Maredudd ap Rhys, 1201[[cite:cb04-brut-llandovery]]",
        "His brother Gruffudd took his castle at Llandovery and the cantref around it. Within weeks, on the feast of St James, Gruffudd too was dead. He had taken the habit of a monk at Strata Florida, and he was buried there.[[cite:cb04-brut-llandovery]] He left two young sons, Rhys and Owain.[[cite:cb04-lloyd-llandovery,f29a-lewis-llandovery]]",
        "In 1203 another brother, Maelgwn, seized Llandovery with the help of Gwenwynwyn of Powys. A year later he was driven out by a compact between his nephews and Rhys Gryg, and the young Rhys and Owain ap Gruffudd took Cantref Bychan as their share.[[cite:cb04-lloyd-llandovery]] In 1210 Rhys Gryg won it from his nephews with the help of the king’s troops.[[cite:cb04-lloyd-llandovery,cc-lloyd2-rhysgryg]] The garrison held out until they had lost all hope, and then, on the feast of St Mary in September, they gave up the castle with sixteen horses in it, on terms that they should go safe with all they had.[[cite:cb04-brut-llandovery]] In 1213 the nephews beat Rhys Gryg near Llandeilo and took Dinefwr.[[cite:cb04-lloyd-llandovery,cc-lloyd2-rhysgryg]] He had filled Llandovery with men and arms, food and siege engines, but young Rhys gathered a great army of Welsh and French in Brycheiniog and marched on it, and before they had even pitched their tents the garrison gave up the castle, on condition that their lives and limbs were spared.[[cite:cb04-brut-llandovery]] In 1216 the princes of the south shared out their lands at Aberdyfi, in the presence of Llywelyn ab Iorwerth, and the castle of Llandovery, with the commotes of Hirfryn and Mallaen and the manor of Myddfai, fell to Maelgwn ap Rhys.[[cite:cb04-brut-llandovery]] In 1227 Rhys Gryg was held at Llanarthne by his son Rhys Fychan, and was set free in return for the castle of Llandovery.[[cite:cb04-brut-llandovery]] Again and again, through all these years, Llandovery was a castle of the house of Deheubarth.",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "## The Wars of Llywelyn ap Gruffudd",
        "In December 1270 Maredudd ap Gruffudd, lord of Hirfryn, died in the castle of Llandovery, on the day after the feast of St Lucy. He was buried in the chapter house of the monks at Strata Florida.[[cite:cb04-brut-llandovery]]",
        "The English did not hold the castle securely until 1277.[[cite:lp-llanymddyfri-cadw,g04-cadw-llandovery]] In that year, as Edward I’s armies closed in, Rhys Wyndod surrendered Dinefwr and Llandovery, ‘which thus passed finally from the line of Rhys ap Tewdwr’.[[cite:cb04-lloyd-llandovery]] But the Cymry were not finished. In March 1282 the lords of the south rose with Llywelyn ap Gruffudd and his brother Dafydd and attacked the royal castles of Aberystwyth, Llandovery and Carreg Cennen. Llandovery was won back for a time.[[cite:g05-lloyd-1282,lp-llanymddyfri-cadw]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## The Stone Castle",
        "The walls that stand today were built in the late thirteenth century, most likely by John Giffard. On the mound are a great D-shaped tower on the west, part of a gatehouse of two towers, a turret over the well on the north, and lengths of curtain wall, with the half-buried footings of a shell keep.[[cite:lp-llanymddyfri-cadw,lp-llanymddyfri-coflein]] The castle stood on a natural outcrop above the Afon Brân, and the town grew up at its foot.[[cite:g04-cadw-llandovery]] In 1400 Henry IV came here himself.[[cite:lp-llanymddyfri-cadw]]",
        "## Llywelyn ap Gruffudd Fychan of Caeo",
        "In September 1400 Owain Glyndŵr was proclaimed Prince of Wales, and in 1401 the rising spread across the land. That autumn Henry IV led his army into the west to crush it.[[cite:cb04-usk-1401]] Adam of Usk, a churchman who knew the king’s court, wrote what the army did. It laid the country waste with fire and sword. It did not spare even the abbey of Strata Florida, where the king himself lodged, and whose church it used as a stable, and it carried more than a thousand children away into England. ‘Yet did the same Owen do no small hurt to the English’, Adam adds, and Owain bore away the arms, horses and tents of the king’s eldest son to the mountains of Eryri.[[cite:cb04-usk-1401]]",
        "-> place-strataflorida.html | Strata Florida Abbey",
        "Llywelyn ap Gruffudd Fychan was a gentleman of Caeo, in the hills north of the Tywi, and a very wealthy man. When the king’s troops came into the district looking for Owain’s army, Llywelyn, the local lord, led them the wrong way, and so bought time for Owain to escape.[[cite:g31-natgeo-caeo,g03-tel-caeo]] He did it knowing what it would cost.",
        "> A man of gentle birth and bountiful, who yearly used sixteen tuns of wine in his household. | Adam of Usk, on Llywelyn ap Gruffudd Fychan[[cite:g46-usk-caeo,cb04-usk-1401]]",
        "Sixteen tuns of wine a year was the mark of a great Welsh house, whose door was open to poets and travellers alike.[[cite:g46-usk-caeo]] On the feast of St Denis, 9 October 1401, Llywelyn was brought before the king at Llandovery. Because he was ‘well disposed to the said Owen’, Adam writes, he was put to death there, ‘in the presence of the king and his eldest son, and by his command’.[[cite:cb04-usk-1401,g03-ogs-1401]] Adam’s Latin may also mean that Llywelyn’s own eldest son died beside him.[[cite:cb04-usk-1401,g03-adam-usk-1401]] He would not betray his prince, and he died for Owain before the castle gate.[[cite:g03-tel-caeo]]",
        "-> person-llywelyn-ap-gruffudd-fychan.html | Llywelyn ap Gruffudd Fychan",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "## Owain at the Gates",
        "Llywelyn’s loyalty was not in vain. Two years later Owain came back to the Tywi valley in strength. On 3 July 1403 he surprised Llandovery, left three hundred men to watch the castle, and marched on down the valley to Llandeilo and Dinefwr.[[cite:b3h-wylie-1403,gl-ogs-1403,lp-llanymddyfri-cadw]] Within days Dryslwyn, Carmarthen, Llansteffan and Newcastle Emlyn were his, and by December he held almost all of Wales.[[cite:gl-ogs-1403]]",
        "-> event-glyndwrs-rising.html | The rising of Owain Glyndŵr",
        "-> place-carregcennen.html | Carreg Cennen, besieged the same week",
        "## The King’s Charter and the Drovers",
        "When the wars were over, Llandovery grew as a market town. Richard III gave it its first charter on 26 January 1485. He confirmed the liberties of ‘the Bailiff and Burgesses of the Borough of Llanymtheverye’, and granted them the lands ‘from the water called Tewye to the water of Devye’; the wording shows that the town had long been a borough of note. Henry VIII confirmed the charter in 1531, and Elizabeth in 1590.[[cite:f29a-lewis-llandovery]] Each year, on the Thursday before Michaelmas, the burgesses chose a bailiff who was also their coroner and judge. A town hall was built in 1752 with the corn market beneath it, and five fairs a year were held for horses, cattle, sheep and pigs.[[cite:f29a-lewis-llandovery]]",
        "This was a town of the drovers, who walked the cattle of Wales to the markets of England. In 1799 David Jones founded the Bank of the Black Ox here to serve them, and its first office was in the rear wing of the King’s Head inn on the Market Square, where it stayed until 1848.[[cite:g03-cadw-kingshead]] About a mile above the town William Edwards, the self-taught builder of the great bridge at Pontypridd, set a stone bridge of one arch across the Tywi.[[cite:f29a-lewis-llandovery]]",
        "## The Old Vicar and the Hymn Writer",
        "Llandovery is proud too of Rhys Prichard, the Old Vicar, born here in all likelihood and given the living of the town on 6 August 1602.[[cite:pt-prichard-dwb]] He taught the faith in plain Welsh verses for farmers, travellers and soldiers, and after his death they were gathered as Canwyll y Cymry, the Welshmen’s Candle, which became as dear to the people of Wales as the Pilgrim’s Progress. An edition was printed in Llandovery itself in 1770.[[cite:g27-gtj-candle,g27-dwb-prichard]]",
        "-> person-rhys-prichard.html | Rhys Prichard, the Old Vicar",
        "In the churchyard of Llanfair-ar-y-bryn, inside the old Roman fort, lies William Williams of Pantycelyn, the great hymn writer of Wales.[[cite:g03-coflein-llanfair-alabum]] On the High Street stands the Memorial Chapel built in his honour in 1886–88, paid for by a national subscription; its communion table and chairs were a gift from the Khasi Hills of India, where Welsh missionaries had put many of his hymns into the local language.[[cite:g03-cadw-pantycelyn-chapel]]",
        "-> person-pantycelyn.html | William Williams Pantycelyn",
        "## A Town of Books and Scholars",
        "In the nineteenth century Llandovery became a home of Welsh learning. The press of William Rees printed valuable works on the literature and history of Wales.[[cite:f29a-lewis-llandovery]] On 1 March 1848 the Welsh Collegiate Institution opened in the town, founded by Thomas Phillips of London. Twenty scholars from the dioceses of St Davids and Llandaf were taught free, and every scholar on the foundation gave part of his time to the careful study of Cymraeg and its literature. Within months more than eighty pupils had come.[[cite:f29a-lewis-llandovery]] So the town that held out for the princes, and that keeps Llywelyn of Caeo beside its castle, became in its turn a town of books.",
        "## The Statue of Llywelyn",
        "For six hundred years Llywelyn of Caeo had no memorial. Then, in 1998, the town began a project to honour him. The winning design, by the brothers Toby and Gideon Petersen of St Clears, is a figure sixteen feet high in stainless steel, standing on a 17-tonne stone brought from the hills north of the town.[[cite:g31-bbc-llandovery-memorial]] It is an empty suit of armour: helmet, cloak, shield, spear and sword, with empty space where the body should be. It recalls the cruel death Llywelyn was made to die.[[cite:g19-natgeo-llandovery]] More than two thousand people came to its unveiling on 6 October 2001, six hundred years after his death.[[cite:g31-bbc-llandovery-memorial,g03-tel-caeo]]",
        "## The Castle Today",
        "The castle mound is open to all, free, beside the main car park in the middle of the town. An outer bank on the west was levelled for the car park in 1967–68, but the towers and walls still stand on the rock above it.[[cite:lp-llanymddyfri-coflein,lp-llanymddyfri-cadw]] From the top a visitor can look out over the meeting of the waters that gave the town its name, and up to the hills of Caeo, where Llywelyn rode out to lead the king’s army astray.",
        "## More to Read",
        "-> place-dinefwr.html | Dinefwr, seat of the princes of Deheubarth",
        "-> place-monuments-of-llandovery-and-llangadog.html | The ancient monuments of Llandovery and Llangadog",
        "-> place-carmarthen-castle.html | Carmarthen Castle, down the Tywi",
        "-> place-talley.html | Talley Abbey, founded by the Lord Rhys",
    ],
    cy=[
        "Ar fryncyn creigiog yng nghanol Llanymddyfri saif tyrau drylliedig castell a enillwyd ac a gollwyd gan dywysogion Deheubarth yn amlach na bron unrhyw un arall yng Nghymru. Yma, yn 1401, rhoddodd Llywelyn ap Gruffudd Fychan o Gaeo ei fywyd yn hytrach na bradychu Owain Glyndŵr, a ger y muriau mae ei ffigur dur tal yn gwylio’r dref heddiw.[[cite:lp-llanymddyfri-cadw,g46-usk-caeo,g31-natgeo-caeo,g03-tel-caeo]] Dyma gastell y Cantref Bychan, ac adroddir ei stori gan groniclau’r tywysogion, gan eglwyswr a welodd y cyfan, a chan y dref a dyfodd o’i gwmpas.",
        "|| Saif | Ar frigiad o graig ger y prif faes parcio, Llanymddyfri[[cite:lp-llanymddyfri-cadw]]",
        "|| Sefydlwyd | Cyn 1116, gan Richard fitz Pons[[cite:cb04-lloyd-llandovery,lp-llanymddyfri-cadw]]",
        "|| Castell cerrig | Diwedd y 13eg ganrif[[cite:lp-llanymddyfri-cadw]]",
        "|| Bu farw Llywelyn ap Gruffudd Fychan | 9 Hydref 1401[[cite:g46-usk-caeo,g03-ogs-1401]]",
        "|| Rhestredig | Gradd II*, a heneb gofrestredig[[cite:lp-llanymddyfri-cadw]]",
        "## Yr Eglwys Ymysg y Dyfroedd",
        "Saif Llanymddyfri lle mae llawer o nentydd yn cwrdd ar eu ffordd i Dywi. Codwyd y castell ger hen eglwys Dingad, ac felly galwyd y lle yn Llanymddyfri, ‘yr eglwys ymysg y dyfroedd’.[[cite:cb04-lloyd-llandovery]] Roedd pobl wedi dod y ffordd hon ymhell cyn y castell. Ar y bryn uwchben y dref, yn Llanfair-ar-y-bryn, cododd y Rhufeiniaid gaer yn y 70au OC, y credir mai Alabum ydoedd, ac mae muriau eglwys y Santes Fair yno’n dal i gadw darnau o deils Rhufeinig.[[cite:g03-coflein-llanfair-alabum]]",
        "-> town-llandovery.html | Tref Llanymddyfri",
        "## Richard fitz Pons a’i Gwnstabl Cymreig",
        "Codwyd y castell gyntaf i’r Norman Richard fitz Pons, a gafodd y Cantref Bychan gan y brenin. Fe’i gwnaed drwy naddu twmpath naturiol yn gadarnle, gyda beili bach ac efallai ragor o glostiroedd i’r gogledd.[[cite:lp-llanymddyfri-coflein,lp-llanymddyfri-cadw,cb04-lloyd-llandovery]] Nid oes sôn am unrhyw gastell arall gan Richard yn y cantref, a rhoddodd hyd yn oed hwn yng ngofal arglwydd Cymreig lleol, Maredudd ap Rhydderch ap Caradog.[[cite:cb04-lloyd-llandovery]]",
        "Yn 1116 cododd Gruffudd ap Rhys, etifedd Deheubarth, i ennill tir ei dad yn ôl. Daeth yn erbyn Llanymddyfri a llosgi’r gweithiau allanol, ond daliodd Maredudd y gorthwr mor gadarn fel na ellid ei gipio.[[cite:cb04-lloyd-llandovery,g07-brut-1113,f29a-lewis-llandovery]] Ugain mlynedd wedyn, yng ngwrthryfel mawr 1136, cododd Cymry’r Cantref Bychan eto dan arweiniad mab i Faredudd ap Rhydderch, a chollodd teulu Clifford, etifeddion Richard fitz Pons, bob awdurdod o gwmpas Llanymddyfri.[[cite:cb04-lloyd-llandovery]]",
        "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys",
        "## Yr Arglwydd Rhys yn Cipio’r Castell",
        "Gwyddai Harri II gymaint oedd gwerth y castell hwn. Rhwng 1159 a 1162 gwariodd yn helaeth arno, ‘fel petai’n un o gynheiliaid y deyrnas’, yng ngeiriau J. E. Lloyd.[[cite:lp-llanymddyfri-cadw,cb04-lloyd-llandovery]] Nid oedd hynny’n ddigon. Mae Brut y Tywysogion yn adrodd sut y dechreuodd yr helynt. Dygodd Walter Clifford, a oedd biau castell Llanymddyfri, anrhaith o dir Rhys ap Gruffudd a lladd llawer o’i bobl. Anfonodd Rhys negeswyr i ddweud wrth y brenin, ond ni roddai’r brenin iawn iddo. Felly ymunodd Rhys â’i osgordd yn Llanymddyfri ac ennill y castell.[[cite:cb04-brut-llandovery]] Rhydd Lewis hyn yn 1158, ac mae Lloyd yn cofnodi i’r Arglwydd Rhys gipio’r castell yn 1162.[[cite:f29a-lewis-llandovery,cb04-lloyd-llandovery]] Roedd Llanymddyfri wedi dod yn gastell i Ddeheubarth.",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "## Meibion ac Wyrion yr Arglwydd Rhys",
        "Wedi’r Arglwydd Rhys daliodd ei feibion a’i wyrion y castell bob yn ail, a stori eu teulu hwy yw ei stori. Yn 1195 gwnaeth dau o’i feibion, Rhys Gryg a’r Maredudd ifanc, gytundeb â gwŷr y Cantref Mawr a’r Cantref Bychan a chipio Dinefwr a Llanymddyfri ill dau.[[cite:cb04-lloyd-llandovery,cc-lloyd2-rhysgryg]] Daeth Maredudd yn arglwydd y Cantref Bychan a’i gastell, ond ar 2 Gorffennaf 1201 fe’i lladdwyd yng Ngharnwyllion.[[cite:cb04-lloyd-llandovery]] Galarodd Brut y Tywysogion amdano mewn geiriau sy’n atseinio hyd heddiw.",
        "> Gwas ieuanc addfwyn campus, yn aruthredd i’w elynion, yn gariad i’w gyfeillion, megis lluched o dân rhwng torfeydd arfog, gobaith y Deheuwyr, ofn Lloegr, anrhydedd y caerau a thegwch y byd. | Brut y Tywysogion, am Faredudd ap Rhys, 1201[[cite:cb04-brut-llandovery]]",
        "Cymerodd ei frawd Gruffudd ei gastell yn Llanymddyfri a’r cantref o’i gwmpas. O fewn ychydig wythnosau, ar ŵyl Sant Iago, roedd Gruffudd yntau wedi marw. Roedd wedi cymryd abid mynach yn Ystrad Fflur, ac yno y’i claddwyd.[[cite:cb04-brut-llandovery]] Gadawodd ddau fab ifanc, Rhys ac Owain.[[cite:cb04-lloyd-llandovery,f29a-lewis-llandovery]]",
        "Yn 1203 cipiodd brawd arall, Maelgwn, Lanymddyfri gyda chymorth Gwenwynwyn o Bowys. Flwyddyn wedyn fe’i gyrrwyd allan gan gytundeb rhwng ei neiaint a Rhys Gryg, a chymerodd Rhys ac Owain ap Gruffudd ifanc y Cantref Bychan yn gyfran iddynt.[[cite:cb04-lloyd-llandovery]] Yn 1210 enillodd Rhys Gryg ef oddi ar ei neiaint gyda chymorth milwyr y brenin.[[cite:cb04-lloyd-llandovery,cc-lloyd2-rhysgryg]] Daliodd y garsiwn eu tir nes colli pob gobaith, ac yna, ar ŵyl Fair ym mis Medi, ildiasant y castell ac un ar bymtheg o feirch ynddo, ar yr amod eu bod yn cael mynd yn ddiogel gyda’u holl eiddo.[[cite:cb04-brut-llandovery]] Yn 1213 trechodd y neiaint Rys Gryg ger Llandeilo a chipio Dinefwr.[[cite:cb04-lloyd-llandovery,cc-lloyd2-rhysgryg]] Roedd ef wedi llenwi Llanymddyfri â gwŷr ac arfau, bwyd a pheiriannau gwarchae, ond casglodd Rhys Ieuanc lu mawr o Gymry a Ffrancod ym Mrycheiniog a chyrchu arno, a chyn iddynt hyd yn oed godi eu pebyll ildiodd y garsiwn y castell, ar yr amod bod eu heinioes a’u haelodau’n ddiogel.[[cite:cb04-brut-llandovery]] Yn 1216 rhannodd tywysogion y De eu tiroedd yn Aberdyfi, gerbron Llywelyn ab Iorwerth, a daeth castell Llanymddyfri, gyda chymydau Hirfryn a Mallaen a maenor Myddfai, i ran Maelgwn ap Rhys.[[cite:cb04-brut-llandovery]] Yn 1227 daliwyd Rhys Gryg yn Llanarthne gan ei fab Rhys Fychan, a’i ryddhau yn gyfnewid am gastell Llanymddyfri.[[cite:cb04-brut-llandovery]] Dro ar ôl tro, drwy’r holl flynyddoedd hyn, castell tŷ Deheubarth oedd Llanymddyfri.",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "## Rhyfeloedd Llywelyn ap Gruffudd",
        "Ym mis Rhagfyr 1270 bu farw Maredudd ap Gruffudd, arglwydd Hirfryn, yng nghastell Llanymddyfri, drannoeth gŵyl Santes Lucy. Fe’i claddwyd yng nghabidyldy’r mynachod yn Ystrad Fflur.[[cite:cb04-brut-llandovery]]",
        "Ni ddaliodd y Saeson y castell yn ddiogel hyd 1277.[[cite:lp-llanymddyfri-cadw,g04-cadw-llandovery]] Y flwyddyn honno, wrth i fyddinoedd Edward I gau amdano, ildiodd Rhys Wyndod Ddinefwr a Llanymddyfri, ‘ac felly yr aethant yn derfynol o linach Rhys ap Tewdwr’.[[cite:cb04-lloyd-llandovery]] Ond nid oedd y Cymry wedi gorffen. Ym Mawrth 1282 cododd arglwyddi’r de gyda Llywelyn ap Gruffudd a’i frawd Dafydd ac ymosod ar gestyll brenhinol Aberystwyth, Llanymddyfri a Charreg Cennen. Enillwyd Llanymddyfri yn ôl am gyfnod.[[cite:g05-lloyd-1282,lp-llanymddyfri-cadw]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Y Castell Cerrig",
        "Codwyd y muriau sy’n sefyll heddiw ar ddiwedd y drydedd ganrif ar ddeg, gan John Giffard yn ôl pob tebyg. Ar y domen mae tŵr mawr siâp D ar y gorllewin, rhan o borthdy dau dŵr, tyred uwchben y ffynnon ar y gogledd, a darnau o lenfur, gyda sylfeini hanner-claddedig gorthwr cragen.[[cite:lp-llanymddyfri-cadw,lp-llanymddyfri-coflein]] Safai’r castell ar frigiad naturiol uwchben afon Brân, a thyfodd y dref wrth ei droed.[[cite:g04-cadw-llandovery]] Yn 1400 daeth Harri IV yma ei hun.[[cite:lp-llanymddyfri-cadw]]",
        "## Llywelyn ap Gruffudd Fychan o Gaeo",
        "Ym Medi 1400 cyhoeddwyd Owain Glyndŵr yn Dywysog Cymru, ac yn 1401 lledodd y gwrthryfel drwy’r wlad. Yr hydref hwnnw arweiniodd Harri IV ei fyddin i’r gorllewin i’w lethu.[[cite:cb04-usk-1401]] Ysgrifennodd Adda o Frynbuga, eglwyswr a adwaenai lys y brenin, beth a wnaeth y fyddin. Diffeithiodd y wlad â thân a chleddyf. Nid arbedodd hyd yn oed abaty Ystrad Fflur, lle lletyai’r brenin ei hun, a defnyddiodd ei heglwys yn stabl, a chariodd dros fil o blant i Loegr. ‘Ac eto gwnaeth yr un Owain gryn niwed i’r Saeson’, ychwanega Adda, a dygodd Owain arfau, meirch a phebyll mab hynaf y brenin i fynyddoedd Eryri.[[cite:cb04-usk-1401]]",
        "-> place-strataflorida.html | Abaty Ystrad Fflur",
        "Gŵr bonheddig o Gaeo, yn y bryniau i’r gogledd o Dywi, oedd Llywelyn ap Gruffudd Fychan, a dyn cyfoethog iawn. Pan ddaeth milwyr y brenin i’r ardal yn chwilio am fyddin Owain, arweiniodd Llywelyn, yr arglwydd lleol, hwy ar hyd y ffordd anghywir, ac felly prynu amser i Owain ddianc.[[cite:g31-natgeo-caeo,g03-tel-caeo]] Gwnaeth hynny gan wybod beth fyddai’r gost.",
        "> Gŵr bonheddig a hael, a ddefnyddiai un dunnell ar bymtheg o win yn ei dŷ bob blwyddyn. | Adda o Frynbuga, am Lywelyn ap Gruffudd Fychan[[cite:g46-usk-caeo,cb04-usk-1401]]",
        "Roedd un dunnell ar bymtheg o win y flwyddyn yn arwydd o dŷ Cymreig mawr, a’i ddrws yn agored i feirdd a theithwyr fel ei gilydd.[[cite:g46-usk-caeo]] Ar ŵyl Sant Denis, 9 Hydref 1401, dygwyd Llywelyn gerbron y brenin yn Llanymddyfri. Am ei fod yn ‘ffafriol i’r Owain hwnnw’, medd Adda, rhoddwyd ef i farwolaeth yno, ‘ym mhresenoldeb y brenin a’i fab hynaf, a thrwy ei orchymyn’.[[cite:cb04-usk-1401,g03-ogs-1401]] Gall Lladin Adda olygu hefyd i fab hynaf Llywelyn ei hun farw wrth ei ochr.[[cite:cb04-usk-1401,g03-adam-usk-1401]] Ni fynnai fradychu ei dywysog, a bu farw dros Owain o flaen porth y castell.[[cite:g03-tel-caeo]]",
        "-> person-llywelyn-ap-gruffudd-fychan.html | Llywelyn ap Gruffudd Fychan",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "## Owain wrth y Pyrth",
        "Nid yn ofer y bu ffyddlondeb Llywelyn. Ddwy flynedd wedyn daeth Owain yn ôl i ddyffryn Tywi yn gryf. Ar 3 Gorffennaf 1403 rhuthrodd yn ddirybudd ar Lanymddyfri, gadael tri chant o wŷr i wylio’r castell, a gorymdeithio ymlaen i lawr y dyffryn i Landeilo a Dinefwr.[[cite:b3h-wylie-1403,gl-ogs-1403,lp-llanymddyfri-cadw]] O fewn dyddiau roedd y Dryslwyn, Caerfyrddin, Llansteffan a Chastellnewydd Emlyn yn eiddo iddo, ac erbyn Rhagfyr daliai bron y cyfan o Gymru.[[cite:gl-ogs-1403]]",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "-> place-carregcennen.html | Carreg Cennen, dan warchae yr un wythnos",
        "## Siarter y Brenin a’r Porthmyn",
        "Wedi’r rhyfeloedd tyfodd Llanymddyfri yn dref farchnad. Rhoddodd Rhisiart III ei siarter gyntaf iddi ar 26 Ionawr 1485. Cadarnhaodd ryddid ‘the Bailiff and Burgesses of the Borough of Llanymtheverye’, a rhoi iddynt y tiroedd ‘from the water called Tewye to the water of Devye’; dengys y geiriad fod y dref wedi bod yn fwrdeistref o bwys ers tro. Cadarnhaodd Harri VIII y siarter yn 1531, ac Elisabeth yn 1590.[[cite:f29a-lewis-llandovery]] Bob blwyddyn, ar y dydd Iau cyn Gŵyl Fihangel, dewisai’r bwrdeisiaid feili a oedd hefyd yn grwner ac yn farnwr iddynt. Codwyd neuadd y dref yn 1752 gyda’r farchnad ŷd oddi tani, a chynhelid pum ffair y flwyddyn i geffylau, gwartheg, defaid a moch.[[cite:f29a-lewis-llandovery]]",
        "Tref y porthmyn oedd hon, a gerddai wartheg Cymru i farchnadoedd Lloegr. Yn 1799 sefydlodd David Jones Fanc yr Eidion Du yma i’w gwasanaethu, ac roedd ei swyddfa gyntaf yn adain gefn tafarn y King’s Head ar Sgwâr y Farchnad, lle bu hyd 1848.[[cite:g03-cadw-kingshead]] Tua milltir uwchlaw’r dref gosododd William Edwards, adeiladydd hunanddysgedig y bont fawr ym Mhontypridd, bont gerrig o un bwa dros Dywi.[[cite:f29a-lewis-llandovery]]",
        "## Yr Hen Ficer a’r Emynydd",
        "Mae Llanymddyfri’n falch hefyd o Rys Prichard, yr Hen Ficer, a aned yma yn ôl pob tebyg ac a gafodd fywoliaeth y dref ar 6 Awst 1602.[[cite:pt-prichard-dwb]] Dysgodd y ffydd mewn penillion Cymraeg syml i ffermwyr, teithwyr a milwyr, ac wedi ei farw casglwyd hwy yn Canwyll y Cymry, a ddaeth mor annwyl gan bobl Cymru â Thaith y Pererin. Argraffwyd un argraffiad yn Llanymddyfri ei hun yn 1770.[[cite:g27-gtj-candle,g27-dwb-prichard]]",
        "-> person-rhys-prichard.html | Rhys Prichard, yr Hen Ficer",
        "Ym mynwent Llanfair-ar-y-bryn, o fewn yr hen gaer Rufeinig, gorwedd William Williams Pantycelyn, emynydd mawr Cymru.[[cite:g03-coflein-llanfair-alabum]] Ar y Stryd Fawr saif y Capel Coffa a godwyd er anrhydedd iddo yn 1886–88, a dalwyd amdano drwy danysgrifiad cenedlaethol; rhodd o Fryniau Khasia yn India oedd ei fwrdd cymun a’i gadeiriau, lle roedd cenhadon o Gymru wedi troi llawer o’i emynau i’r iaith leol.[[cite:g03-cadw-pantycelyn-chapel]]",
        "-> person-pantycelyn.html | William Williams Pantycelyn",
        "## Tref Llyfrau ac Ysgolheigion",
        "Yn y bedwaredd ganrif ar bymtheg daeth Llanymddyfri yn gartref i ddysg Gymraeg. Argraffodd gwasg William Rees weithiau gwerthfawr ar lenyddiaeth a hanes Cymru.[[cite:f29a-lewis-llandovery]] Ar 1 Mawrth 1848 agorodd y Sefydliad Colegol Cymreig yn y dref, a sefydlwyd gan Thomas Phillips o Lundain. Câi ugain o ysgolheigion o esgobaethau Tyddewi a Llandaf eu dysgu am ddim, a rhoddai pob ysgolor ar y sylfaen ran o’i amser i astudio’r Gymraeg a’i llenyddiaeth yn fanwl. O fewn misoedd roedd dros wyth deg o ddisgyblion wedi dod.[[cite:f29a-lewis-llandovery]] Felly daeth y dref a ddaliodd allan dros y tywysogion, ac sy’n cadw Llywelyn o Gaeo wrth ei chastell, yn ei thro yn dref llyfrau.",
        "## Cerflun Llywelyn",
        "Am chwe chan mlynedd nid oedd cofeb i Lywelyn o Gaeo. Yna, yn 1998, dechreuodd y dref brosiect i’w anrhydeddu. Y cynllun buddugol, gan y brodyr Toby a Gideon Petersen o Sanclêr, yw ffigur un droedfedd ar bymtheg o uchder o ddur gwrthstaen, yn sefyll ar garreg 17 tunnell a ddygwyd o’r bryniau i’r gogledd o’r dref.[[cite:g31-bbc-llandovery-memorial]] Arfwisg wag ydyw: helm, clogyn, tarian, gwaywffon a chleddyf, a gwagle lle dylai’r corff fod. Mae’n dwyn i gof y farwolaeth greulon a orfodwyd ar Lywelyn.[[cite:g19-natgeo-llandovery]] Daeth dros ddwy fil o bobl i’w ddadorchuddio ar 6 Hydref 2001, chwe chan mlynedd wedi ei farw.[[cite:g31-bbc-llandovery-memorial,g03-tel-caeo]]",
        "## Y Castell Heddiw",
        "Mae tomen y castell ar agor i bawb, yn rhad ac am ddim, ger y prif faes parcio yng nghanol y dref. Gwastatawyd clawdd allanol ar y gorllewin i wneud y maes parcio yn 1967–68, ond mae’r tyrau a’r muriau’n dal i sefyll ar y graig uwch ei ben.[[cite:lp-llanymddyfri-coflein,lp-llanymddyfri-cadw]] O’r copa gall ymwelydd edrych allan dros gymer y dyfroedd a roddodd i’r dref ei henw, ac i fyny at fryniau Caeo, lle marchogodd Llywelyn allan i arwain byddin y brenin ar gyfeiliorn.",
        "## Rhagor i’w Ddarllen",
        "-> place-dinefwr.html | Dinefwr, sedd tywysogion Deheubarth",
        "-> place-monuments-of-llandovery-and-llangadog.html | Henebion hynafol Llanymddyfri a Llangadog",
        "-> place-carmarthen-castle.html | Castell Caerfyrddin, i lawr Tywi",
        "-> place-talley.html | Abaty Talyllychau, a sefydlwyd gan yr Arglwydd Rhys",
    ],
)


LONG["coity-castle"] = dict(
    en=[
        "Two miles north-east of Bridgend, beside the parish church, the ruins of Coity Castle rise from a deep, dry moat. Cadw calls them ‘a centuries-spanning jumble of architectural styles’, for the castle was lived in and rebuilt for four hundred years.[[cite:cb04-cadw-coity]] Yet the Cymry knew this place long before the Normans came. Coity was regarded by the Welsh as an honour of great age, ‘the estate and seat of a royal lineage’, and in 1404 and 1405 it stood at the heart of the war of Owain Glyndŵr in Glamorgan.[[cite:cb04-clark-coity,b3h-wylie-coity]]",
        "|| Stands | Beside St Mary’s church, Coity, about 2 miles north-east of Bridgend[[cite:cb04-cadw-coity,cb04-leland-coity]]",
        "|| Founded | About 1100, as an earthwork castle[[cite:cb04-cadw-coity]]",
        "|| Lords | Turberville, Berkrolles, Gamage, Sidney, Wyndham[[cite:cb04-lewis-coity]]",
        "|| Besieged | By Owain Glyndŵr’s men, 1404–1405[[cite:k5-ogs-1404,b3h-ogs-1405]]",
        "|| Care of | Cadw, free to visit[[cite:cb04-cadw-coity,t5-cadw-coity]]",
        "## An Honour of the Welsh",
        "Coity stands on level ground between the rivers Ogwr and Ewenni, in a land rich in corn, with good woods in its old park.[[cite:cb04-leland-coity]] Its lordship was split into two halves, Coity Wallia, the Welsh part in the hills, and Coity Anglia, the English part around Oldcastle, which later became part of Bridgend.[[cite:cb04-clark-coity,cb04-lewis-coity]] The antiquary G. T. Clark wrote that the Welsh regarded the lordship as ‘an Honour of high antiquity, the estate and seat of a royal lineage, and the inheritance of one of the sons of Jestyn, the last native lord of Morganwg’.[[cite:cb04-clark-coity]] Coity was one of the ‘members’ of Glamorgan. It was held under the lord of Glamorgan, but it lay outside the body of the shire and was not counted among the knights’ fees that owed service to Cardiff Castle.[[cite:cb04-clark-coity]]",
        "Unlike most castle sites in Glamorgan, Coity was already a stronghold before the Normans arrived. Clark saw that its raised, round inner ward and the moat around it were older than any stone on the site, and he thought the Norman who took it found a strong house already standing there.[[cite:cb04-clark-coity]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, last king of Morgannwg",
        "## Payn de Turberville and the Welsh Heiress",
        "When Robert fitz Hamon won the lowlands of Glamorgan, the land between the Ogwr and the Ewenni went to Payn de Turberville, who founded a house that left its mark deep in the history of Glamorgan.[[cite:b3h-lloyd-glam,cb04-lewis-coity]] With Ogmore and Newcastle, Coity was one of three strongholds that guarded the vale against the Welsh-held west.[[cite:f13c-cadw-ogmore]]",
        "It is told that Payn, one of Fitzhamon’s twelve knights, was forgotten when the land was shared out, and was told: ‘Here are arms and here are men, go get it where you can.’ He rode to Coity, which was still in Welsh hands, and summoned its lord, Morgan. Morgan came out leading his daughter by one hand, with a sword in the other. He offered to yield the castle if Payn would marry her, or else to settle the matter by single combat. Payn gave him his sword by the blade, embraced the daughter, and married her in church, and so the lordship passed to him.[[cite:f25c-brad-turb]] The old texts name the heiress differently, as Sybil or as Assar, but they agree that Payn won Coity through a Welsh bride.[[cite:cb04-clark-coity,ddf-iolo-courts]]",
        "On his father-in-law’s advice Payn kept two thousand of the best Welsh soldiers. He then refused tribute to Fitzhamon and looked instead to Caradog, son of Iestyn, as his chief, and he was too strong to be forced.[[cite:f25c-brad-turb]] Clark noted that ‘the Turbervilles much inclined to the Welsh side’ in the quarrels between them and their overlords. Payn was followed by his son Sir Simon, who died childless, and then by Simon’s brother Sir Gilbert. Gilbert’s son was a second Payn, and his son in turn was a second Gilbert, who married Maud, daughter of Morgan Gam, lord of Afan, a descendant of Iestyn.[[cite:cb04-clark-coity]] When Leland came this way in the 1530s, he heard that the first lord had been called ‘Diable’ for his fierceness.[[cite:cb04-leland-coity]]",
        "## Earth and Timber, Then Stone",
        "The first castle, of about 1100, was an earthwork with timber defences. By the end of the twelfth century these were largely replaced in stone, with a keep and a strong curtain wall.[[cite:cb04-cadw-coity,t5-coflein-coity]] Clark thought that Gilbert de Turberville, who held Coity in 1207, may have been the real builder of the stone castle.[[cite:cb04-clark-coity]]",
        "The castle has two parts. The inner ward is round, about 44 metres across, raised high above the ground outside and wrapped in a curtain wall more than 2 metres thick. To the north-west lies a larger, rectangular outer ward, probably added later. Around them both runs a ditch up to 30 metres broad and, where it guards the inner ward, as much as 18 metres deep.[[cite:cb04-clark-coity]] The walls are mostly of local lias rubble, the corners finished with Sutton stone from the Glamorgan coast.[[cite:cb04-clark-coity]]",
        "## The Keep, the Hall and the Curious Tower",
        "On the north side of the inner ward, beside the gate to the outer ward, stood the keep. Its ground floor was vaulted in eight cells, and the ribs sprang to and from a central eight-sided pillar; the chamber above was vaulted in the same way. A small vaulted room in its base may have been a prison.[[cite:cb04-clark-coity]] Along the south side of the court stood the hall and the chapel, both on the first floor, with vaulted cellars beneath and the kitchen nearby.[[cite:cb04-clark-coity]]",
        "On the south-west is a tower that Clark called ‘a very curious and a very unusual structure’. It stands out into the ditch on a neck of wall, and its upper floors held privies, whose shafts ran down into one huge vaulted chamber at its base.[[cite:cb04-clark-coity]] Clark found nothing like it elsewhere: ‘At Coyty the filth was collected in an enormous vaulted chamber.’[[cite:cb04-clark-coity]] The main gatehouse, on the east, opens straight onto the churchyard of St Mary’s, so that castle and church stand side by side as they have for eight hundred years.[[cite:cb04-clark-coity,cb04-lewis-coity]]",
        "## The East Gate and the Walls",
        "The east gatehouse is square, about 6 metres broad and 7 metres deep, and it stands out some 5 metres beyond the curtain. A way cut through a low bank outside the ditch led from the churchyard to the gate. A drawbridge once crossed the ditch here. Its chains passed through two holes that can still be seen above the arch, and when it was raised it filled a square-headed recess around the pointed doorway; a causeway has taken its place. Behind the bridge came a portcullis, a wooden grate running in a large groove, and then a door. On one side of the vaulted passage a spiral stair climbed to the roof, and on the other was a small lodge.[[cite:cb04-clark-coity]]",
        "Above the passage were two more floors. The first, from which the portcullis was worked, had windows on every side and a fireplace in its south wall, and from it a stair in the thickness of the wall led out onto the rampart. The floor and roof of the top room were of timber, and they are gone. Clark thought the gatehouse was built in the reign of Richard II, with its windows put in later, in Tudor times.[[cite:cb04-clark-coity]]",
        "The curtain wall shows how the castle grew. Its oldest part is on the south, built of great boulders with wide joints, and in it are two small trefoil-headed windows that light the vaulted chamber under the hall. South of the gatehouse the wall stands about 12 metres high on the outside, and beyond the round tower it rises to some 18 metres, pierced by the windows of the hall and its rooms and crowned by a tall chimney. Beside the round tower a narrow postern opened onto a vaulted stair up to the living rooms, guarded above by a mass of masonry with a machicolation at its top. The well, a little more than a metre across, lies in the open court.[[cite:cb04-clark-coity]]",
        "The outer ward was simpler. Its south wall is low and pierced with windows, as if for lodgings, and its north wall is strongly buttressed. Its gate, on the west, was a plain opening between two buttresses. Because the north side was weak by nature, it was guarded by a double ditch. In a field to the north-east Clark found banks and ditches which, he thought, may have been thrown up when the castle was attacked. The roofs of the castle were covered with thin slabs of tile-stone, and the round tower, unlike the rest, was built of sandstone.[[cite:cb04-clark-coity]]",
        "## Payn de Turberville and Llywelyn Bren",
        "In the early fourteenth century a later Payn de Turberville of Coity rose high. After Gilbert de Clare, lord of Glamorgan, was killed at Bannockburn in 1314, Payn was made keeper of Glamorgan on 1 December 1315.[[cite:cp-lom-157,g19-dwb-bren]] He began at once to put out the old officers, and Welshmen were removed from office. Among them was Llywelyn Bren, lord of Senghennydd, a great-grandson of Ifor Bach and ‘a great man and powerful in his own country’.[[cite:cp-vita,g19-dwb-bren]] Llywelyn said before many witnesses: ‘The day will come when I will make Payn’s pride cease.’[[cite:cp-vita]]",
        "Early in 1316 Llywelyn raised the hill country of Glamorgan and laid siege to Caerphilly. When the lords of the March came against him in great strength, he would not let his people suffer for him. ‘I will give myself up for the whole people’, he told his men, ‘for it is better that one man die than that the whole nation be destroyed.’[[cite:cp-vita,g19-dwb-bren]] His courage won the admiration even of a chronicler who was not Welsh.[[cite:g19-dwb-bren]]",
        "-> person-llywelyn-bren.html | Llywelyn Bren",
        "-> event-llywelyn-bren-rises.html | Llywelyn Bren rises",
        "## Owain Glyndŵr’s Siege",
        "The Turberville line came to an end, and Coity passed through Katherine Turberville to the Berkrolles family of St Athan.[[cite:b3h-brad-coity,cb04-lewis-coity]] Then came the great rising of Owain Glyndŵr. In May 1404 his men attacked Coity Castle, and in June they swept through the Vale of Glamorgan and attacked Cardiff.[[cite:k5-ogs-1404]] Coity was besieged and in great danger of falling. Its lord, Sir Lawrence Berkrolles, held it stoutly, and the clergy lent money to pay troops to rescue it.[[cite:b3h-wylie-coity]]",
        "In the autumn of 1404 the king’s sons, Prince Henry and Prince John, were sent with an army to relieve Coity. For a fortnight they could only push their way slowly forward, and the autumn and winter that followed were quiet ‘for the excellent reason that Owen had it all his own way’.[[cite:f22b-brad-1404,f9b-brad-tutbury]] The siege went on. The king’s accounts of these years record payments to ‘Lords, archers and men-at-arms to go to the rescue of Coity castle in Wales’.[[cite:f25c-brad-rolls]]",
        "-> battle-the-siege-of-coity.html | The siege of Coity",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "Through the summer of 1405 the castle was still held, but only with the greatest difficulty. In September Henry IV himself came into Glamorgan on his fifth invasion of Wales, and on 10 September he ended the siege of Coity.[[cite:b3h-brad-coity,b3h-ogs-1405]] Then the floods came. Every river ran bank-high, and the king’s carts were swept away or taken by Owain’s men.[[cite:b3h-brad-coity]] His army had to cross the Rhondda, whose people were stout fighters for Glyndŵr and answered to the famous war-cry, ‘Cadwgan, whet thy battle-axe’, the call of their leader Cadwgan, who would march up and down the valley sharpening his axe to call the people to arms.[[cite:b3h-brad-coity]]",
        "Sir Lawrence Berkrolles of St Athan had come into Coity through his mother’s family, the Turbervilles, who had held it for three hundred years.[[cite:b3h-brad-coity]] The Iolo manuscripts tell a story of him and Owain. In a lull in the war, about 1406, a stranger came to Coity and asked in French for a night’s lodging. He stayed four days and three nights, while Sir Lawrence’s men rode out hunting for Owain. When he left, he gave his host his hand, told him he was Owain Glyndŵr, thanked him for his kindness, and swore that he would never take revenge for what Sir Lawrence had meant to do.[[cite:b3h-brad-coity]]",
        "The siege left its mark in stone. After the damage of 1404–1405 a new west gate and gatehouse were built, and Cadw dates major rebuilding work at the castle to the fifteenth century, after Owain’s siege.[[cite:t5-coflein-coity,cb04-cadw-coity]]",
        "## The Gamages and the Tudor Castle",
        "From the Berkrolles family Coity passed to the Gamages.[[cite:cb04-lewis-coity]] In the early sixteenth century the castle was altered again and given a third floor, and Clark saw that Tudor windows had been put into the gatehouse and the keep.[[cite:cb04-cadw-coity,cb04-clark-coity]] When the antiquary John Leland passed this way in about 1538, he found the castle still kept up: ‘This castelle is maintainid … Now Gamage is lorde of it, and it is his principal house.’[[cite:cb04-leland-coity]] In the chancel of the church beside it lies a vault that held Sir Gilbert Gamage and his lady.[[cite:cb04-lewis-coity]]",
        "From the Gamages the lordship passed to the Sidneys, then to the Wyndhams, and at last, by marriage with the Wyndham heiress, to the Earls of Dunraven.[[cite:cb04-lewis-coity]] The parish kept its Welsh voice. The poet Dafydd Hopkin, a native of Coity, was admitted to the Gorsedd of Glamorgan in 1700 and presided over it in 1730.[[cite:cb04-lewis-coity]]",
        "## Ruin and Care",
        "When the family left, the castle slowly fell into ruin. Clark, writing in the nineteenth century, said large parts of it had fallen since 1832, and the deep ditch had been planted with trees by the Nicholls of Merthyr Mawr.[[cite:cb04-clark-coity]] Yet Lewis still found it ‘considerable even in its ruins’.[[cite:cb04-lewis-coity]]",
        "Today Coity Castle is in the care of Cadw. A three-year programme of conservation, using traditional methods, began in 2020.[[cite:t5-cadw-coity]] It is free to visit, and the dry moat still runs round much of it.[[cite:cb04-cadw-coity]] A visitor can walk from the churchyard through the east gate into the round inner ward, see the vaulted keep and the great curtain, and stand where the garrison held out against Owain’s men through the long months of 1404 and 1405.",
        "## More to Read",
        "-> town-bridgend.html | Bridgend",
        "-> place-ewenny-priory.html | Ewenny Priory, close by",
        "-> place-cromlechs-coity-tythegston-creigiau.html | The cromlechs of Coity, Tythegston and Creigiau",
        "-> place-kenfig-castle.html | Kenfig Castle, on the coast to the west",
        "-> place-cardiff-castle.html | Cardiff Castle, seat of the lords of Glamorgan",
    ],
    cy=[
        "Ddwy filltir i’r gogledd-ddwyrain o Ben-y-bont ar Ogwr, wrth ymyl eglwys y plwyf, cyfyd adfeilion Castell Coety o ffos ddofn, sych. Geilw Cadw hwy yn ‘gymysgedd o arddulliau dros ganrifoedd’, oherwydd bu pobl yn byw yn y castell ac yn ei ailgodi am bedwar can mlynedd.[[cite:cb04-cadw-coity]] Ac eto roedd y Cymry yn adnabod y lle hwn ymhell cyn i’r Normaniaid ddod. Ystyrid Coety gan y Cymry yn anrhydedd hen iawn, ‘ystad a llys llinach frenhinol’, ac yn 1404 a 1405 safai yng nghanol rhyfel Owain Glyndŵr ym Morgannwg.[[cite:cb04-clark-coity,b3h-wylie-coity]]",
        "|| Saif | Wrth ymyl eglwys y Santes Fair, Coety, tua 2 filltir i’r gogledd-ddwyrain o Ben-y-bont ar Ogwr[[cite:cb04-cadw-coity,cb04-leland-coity]]",
        "|| Sefydlwyd | Tua 1100, yn gastell pridd[[cite:cb04-cadw-coity]]",
        "|| Arglwyddi | Turberville, Berkrolles, Gamage, Sidney, Wyndham[[cite:cb04-lewis-coity]]",
        "|| Dan warchae | Gan wŷr Owain Glyndŵr, 1404–1405[[cite:k5-ogs-1404,b3h-ogs-1405]]",
        "|| Yng ngofal | Cadw, mynediad am ddim[[cite:cb04-cadw-coity,t5-cadw-coity]]",
        "## Anrhydedd y Cymry",
        "Saif Coety ar dir gwastad rhwng afonydd Ogwr ac Ewenni, mewn gwlad llawn ŷd, gyda choed da yn ei hen barc.[[cite:cb04-leland-coity]] Rhannwyd ei harglwyddiaeth yn ddau hanner, Coety Wallia, y rhan Gymreig yn y bryniau, a Choety Anglia, y rhan Seisnig o gwmpas yr Hen Gastell, a aeth yn rhan o Ben-y-bont wedyn.[[cite:cb04-clark-coity,cb04-lewis-coity]] Ysgrifennodd yr hynafiaethydd G. T. Clark fod y Cymry’n ystyried yr arglwyddiaeth yn ‘Anrhydedd o hynafiaeth fawr, ystad a llys llinach frenhinol, ac etifeddiaeth un o feibion Iestyn, arglwydd brodorol olaf Morgannwg’.[[cite:cb04-clark-coity]] Roedd Coety yn un o ‘aelodau’ Morgannwg. Fe’i delid dan arglwydd Morgannwg, ond safai y tu allan i gorff y sir ac nid oedd yn cael ei chyfrif ymhlith y ffioedd marchog a oedd yn gwasanaethu Castell Caerdydd.[[cite:cb04-clark-coity]]",
        "Yn wahanol i’r rhan fwyaf o safleoedd cestyll Morgannwg, roedd Coety eisoes yn gadarnle cyn i’r Normaniaid gyrraedd. Gwelodd Clark fod ei ward fewnol gron, uchel a’r ffos o’i chwmpas yn hŷn nag unrhyw garreg ar y safle, a thybiai i’r Norman a’i cipiodd gael tŷ cadarn yn sefyll yno eisoes.[[cite:cb04-clark-coity]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, brenin olaf Morgannwg",
        "## Payn de Turberville a’r Aeres Gymreig",
        "Pan enillodd Robert fitz Hamon iseldir Morgannwg, aeth y tir rhwng Ogwr ac Ewenni i Payn de Turberville, a sefydlodd dŷ a adawodd ei ôl yn ddwfn ar hanes Morgannwg.[[cite:b3h-lloyd-glam,cb04-lewis-coity]] Gydag Ogwr a’r Castell Newydd, roedd Coety yn un o dri chadarnle a warchodai’r fro rhag y gorllewin a ddelid gan y Cymry.[[cite:f13c-cadw-ogmore]]",
        "Dywedir i Payn, un o ddeuddeg marchog Fitzhamon, gael ei anghofio wrth rannu’r tir, a chael gwybod: ‘Dyma arfau a dyma wŷr, dos i’w gael lle gelli.’ Marchogodd i Goety, a oedd yn nwylo’r Cymry o hyd, a galw ar ei arglwydd, Morgan. Daeth Morgan allan yn arwain ei ferch ag un llaw, a chleddyf yn y llall. Cynigiodd ildio’r castell pe bai Payn yn ei phriodi, neu fel arall setlo’r mater drwy ornest rhwng y ddau. Rhoddodd Payn ei gleddyf iddo gerfydd y llafn, cofleidio’r ferch, a’i phriodi mewn eglwys, ac felly aeth yr arglwyddiaeth iddo.[[cite:f25c-brad-turb]] Mae’r hen destunau’n enwi’r aeres yn wahanol, yn Sybil neu’n Assar, ond cytunant mai drwy briodferch Gymreig yr enillodd Payn Goety.[[cite:cb04-clark-coity,ddf-iolo-courts]]",
        "Ar gyngor ei dad-yng-nghyfraith cadwodd Payn ddwy fil o filwyr gorau’r Cymry. Gwrthododd wedyn dalu teyrnged i Fitzhamon gan edrych yn hytrach ar Garadog, mab Iestyn, yn arglwydd iddo, ac roedd yn rhy gryf i’w orfodi.[[cite:f25c-brad-turb]] Nododd Clark fod ‘y Turbervilliaid yn tueddu’n fawr at ochr y Cymry’ yn y cwerylon rhyngddynt a’u harglwyddi. Dilynwyd Payn gan ei fab Syr Simon, a fu farw’n ddi-blant, ac yna gan frawd Simon, Syr Gilbert. Mab Gilbert oedd ail Payn, a’i fab yntau oedd ail Gilbert, a briododd Fallt, merch Morgan Gam, arglwydd Afan, un o ddisgynyddion Iestyn.[[cite:cb04-clark-coity]] Pan ddaeth Leland y ffordd hon yn y 1530au, clywodd i’r arglwydd cyntaf gael ei alw’n ‘Diable’ am ei ffyrnigrwydd.[[cite:cb04-leland-coity]]",
        "## Pridd a Phren, yna Carreg",
        "Gwrthglawdd gydag amddiffynfeydd pren oedd y castell cyntaf, tua 1100. Erbyn diwedd y ddeuddegfed ganrif disodlwyd y rhain gan gerrig gan mwyaf, gyda gorthwr a llenfur cryf.[[cite:cb04-cadw-coity,t5-coflein-coity]] Tybiai Clark mai Gilbert de Turberville, a ddaliai Goety yn 1207, efallai oedd gwir adeiladydd y castell cerrig.[[cite:cb04-clark-coity]]",
        "Mae dwy ran i’r castell. Mae’r ward fewnol yn gron, tua 44 metr ar draws, wedi’i chodi’n uchel uwchlaw’r tir y tu allan a’i lapio mewn llenfur dros 2 fetr o drwch. I’r gogledd-orllewin gorwedd ward allanol hirsgwar, fwy, a ychwanegwyd yn ddiweddarach fwy na thebyg. O gwmpas y ddwy rhed ffos hyd at 30 metr o led ac, lle mae’n gwarchod y ward fewnol, hyd at 18 metr o ddyfnder.[[cite:cb04-clark-coity]] Rwbel lias lleol yw’r rhan fwyaf o’r muriau, a’r conglau wedi’u gorffen â charreg Sutton o arfordir Morgannwg.[[cite:cb04-clark-coity]]",
        "## Y Gorthwr, y Neuadd a’r Tŵr Rhyfedd",
        "Ar ochr ogleddol y ward fewnol, wrth y porth i’r ward allanol, safai’r gorthwr. Roedd ei lawr isaf yn gromennog mewn wyth cell, a’r asennau’n codi i biler canolog wythochrog ac ohono; roedd y siambr uwchben wedi’i chromennu yn yr un modd. Efallai mai carchar oedd ystafell fach gromennog yn ei waelod.[[cite:cb04-clark-coity]] Ar hyd ochr ddeheuol y cwrt safai’r neuadd a’r capel, y ddau ar y llawr cyntaf, gyda selerau cromennog oddi tanynt a’r gegin gerllaw.[[cite:cb04-clark-coity]]",
        "Ar y de-orllewin mae tŵr a alwodd Clark yn ‘adeilad rhyfedd ac anarferol iawn’. Saif allan i’r ffos ar wddf o fur, a daliai ei loriau uchaf dai bach, a’u siafftiau’n rhedeg i lawr i un siambr gromennog enfawr yn ei waelod.[[cite:cb04-clark-coity]] Ni chafodd Clark ddim byd tebyg yn unman arall: ‘Yng Nghoety cesglid y budreddi mewn siambr gromennog enfawr.’[[cite:cb04-clark-coity]] Mae’r prif borthdy, ar y dwyrain, yn agor yn syth ar fynwent eglwys y Santes Fair, fel bod y castell a’r eglwys yn sefyll ochr yn ochr fel y gwnaethant ers wyth can mlynedd.[[cite:cb04-clark-coity,cb04-lewis-coity]]",
        "## Y Porth Dwyreiniol a’r Muriau",
        "Mae porthdy’r dwyrain yn sgwâr, tua 6 metr o led a 7 metr o ddyfnder, ac mae’n ymwthio rhyw 5 metr y tu hwnt i’r llenfur. Arweiniai llwybr a dorrwyd drwy glawdd isel y tu allan i’r ffos o’r fynwent at y porth. Croesai pont godi’r ffos yma gynt. Âi ei chadwyni drwy ddau dwll sydd i’w gweld o hyd uwchben y bwa, a phan godid hi llenwai gilfach â phen sgwâr o amgylch y drws pigfain; sarn sydd yn ei lle bellach. Y tu ôl i’r bont deuai dôr gwymp, sef rhwyll bren yn rhedeg mewn rhigol fawr, ac yna drws. Ar un ochr i’r cyntedd cromennog dringai grisiau tro i’r to, ac ar yr ochr arall roedd porthordy bychan.[[cite:cb04-clark-coity]]",
        "Uwchben y cyntedd roedd dau lawr arall. Roedd gan y cyntaf, lle gweithid y ddôr gwymp, ffenestri ar bob ochr a lle tân yn ei fur deheuol, ac ohono arweiniai grisiau yn nhrwch y mur allan i’r rhagfur. O bren yr oedd llawr a tho’r ystafell uchaf, ac maent wedi diflannu. Credai Clark i’r porthdy gael ei godi yn nheyrnasiad Rhisiart II, a rhoi ei ffenestri ynddo’n ddiweddarach, yn oes y Tuduriaid.[[cite:cb04-clark-coity]]",
        "Mae’r llenfur yn dangos sut y tyfodd y castell. Mae’r rhan hynaf ar y de, wedi’i chodi o glogfeini mawr â bylchau llydan rhyngddynt, ac ynddi mae dwy ffenestr fechan â phennau trifeillion sy’n goleuo’r siambr gromennog dan y neuadd. I’r de o’r porthdy saif y mur tua 12 metr o uchder ar y tu allan, a thu hwnt i’r tŵr crwn mae’n codi i ryw 18 metr, gyda ffenestri’r neuadd a’i hystafelloedd drwyddo a simnai dal ar ei ben. Wrth ymyl y tŵr crwn agorai porth cefn cul ar risiau cromennog i fyny i’r ystafelloedd byw, wedi’i warchod uwchben gan glamp o waith maen â thwll tywallt ar ei ben. Mae’r ffynnon, ychydig dros fetr ar draws, yn y cwrt agored.[[cite:cb04-clark-coity]]",
        "Roedd y ward allanol yn symlach. Mae ei mur deheuol yn isel a ffenestri drwyddo, fel petai ar gyfer llety, ac mae ei mur gogleddol wedi’i gynnal gan fwtresi cryf. Bwlch plaen rhwng dau fwtres oedd ei phorth, ar y gorllewin. Am fod yr ochr ogleddol yn wan o ran natur, fe’i gwarchodwyd gan ffos ddwbl. Mewn cae i’r gogledd-ddwyrain cafodd Clark gloddiau a ffosydd a allai, yn ei farn ef, fod wedi’u codi pan ymosodwyd ar y castell. Toid y castell â llechi tenau o garreg deils, ac yn wahanol i’r gweddill codwyd y tŵr crwn o dywodfaen.[[cite:cb04-clark-coity]]",
        "## Payn de Turberville a Llywelyn Bren",
        "Ar ddechrau’r bedwaredd ganrif ar ddeg cododd Payn de Turberville diweddarach o Goety yn uchel. Wedi i Gilbert de Clare, arglwydd Morgannwg, gael ei ladd yn Bannockburn yn 1314, gwnaed Payn yn geidwad Morgannwg ar 1 Rhagfyr 1315.[[cite:cp-lom-157,g19-dwb-bren]] Dechreuodd yn syth ddisodli’r hen swyddogion, a symudwyd Cymry o’u swyddi. Yn eu plith roedd Llywelyn Bren, arglwydd Senghennydd, gor-ŵyr i Ifor Bach a ‘gŵr mawr a nerthol yn ei wlad ei hun’.[[cite:cp-vita,g19-dwb-bren]] Dywedodd Llywelyn gerbron llawer o dystion: ‘Daw’r dydd pan wnaf i falchder Payn ddarfod.’[[cite:cp-vita]]",
        "Yn gynnar yn 1316 cododd Llywelyn flaenau Morgannwg a gwarchae ar Gaerffili. Pan ddaeth arglwyddi’r Mers yn ei erbyn yn gryf iawn, ni fynnai adael i’w bobl ddioddef o’i achos. ‘Rhoddaf fy hun i fyny dros yr holl bobl’, meddai wrth ei wŷr, ‘oherwydd gwell yw i un dyn farw nag i’r holl genedl gael ei difetha.’[[cite:cp-vita,g19-dwb-bren]] Enillodd ei ddewrder edmygedd hyd yn oed croniclwr nad oedd yn Gymro.[[cite:g19-dwb-bren]]",
        "-> person-llywelyn-bren.html | Llywelyn Bren",
        "-> event-llywelyn-bren-rises.html | Llywelyn Bren yn codi",
        "## Gwarchae Owain Glyndŵr",
        "Daeth llinach Turberville i ben, ac aeth Coety drwy Katherine Turberville i deulu Berkrolles o Sain Tathan.[[cite:b3h-brad-coity,cb04-lewis-coity]] Yna daeth gwrthryfel mawr Owain Glyndŵr. Ym Mai 1404 ymosododd ei wŷr ar Gastell Coety, ac ym Mehefin ysgubasant drwy Fro Morgannwg ac ymosod ar Gaerdydd.[[cite:k5-ogs-1404]] Rhoddwyd Coety dan warchae ac roedd mewn perygl mawr o syrthio. Daliodd ei arglwydd, Syr Lawrence Berkrolles, ef yn gadarn, a rhoddodd y clerigwyr arian ar fenthyg i dalu milwyr i’w achub.[[cite:b3h-wylie-coity]]",
        "Yn hydref 1404 anfonwyd meibion y brenin, y Tywysog Harri a’r Tywysog John, gyda byddin i achub Coety. Am bythefnos ni allent ond gwthio ymlaen yn araf, a bu’r hydref a’r gaeaf wedyn yn dawel ‘am y rheswm rhagorol fod Owain yn cael popeth fel y mynnai’.[[cite:f22b-brad-1404,f9b-brad-tutbury]] Parhaodd y gwarchae. Cofnoda cyfrifon y brenin y blynyddoedd hyn daliadau i ‘Lords, archers and men-at-arms to go to the rescue of Coity castle in Wales’.[[cite:f25c-brad-rolls]]",
        "-> battle-the-siege-of-coity.html | Gwarchae Coety",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "Drwy haf 1405 roedd y castell yn dal yn eu dwylo, ond gyda’r anhawster mwyaf. Ym Medi daeth Harri IV ei hun i Forgannwg ar ei bumed ymosodiad ar Gymru, ac ar 10 Medi daeth â gwarchae Coety i ben.[[cite:b3h-brad-coity,b3h-ogs-1405]] Yna daeth y llifogydd. Rhedai pob afon yn llawn at y glannau, ac ysgubwyd troliau’r brenin ymaith neu eu cipio gan wŷr Owain.[[cite:b3h-brad-coity]] Bu raid i’w fyddin groesi’r Rhondda, a’i phobl yn ymladdwyr cadarn dros Glyndŵr a atebai i’r waedd ryfel enwog, ‘Cadwgan, whet thy battle-axe’, galwad eu harweinydd Cadwgan, a gerddai i fyny ac i lawr y cwm yn hogi ei fwyell i alw’r bobl i’r gad.[[cite:b3h-brad-coity]]",
        "Roedd Syr Laurence Berkrolles o Sain Tathan wedi etifeddu Coety drwy deulu ei fam, y Turbervilliaid, a fu’n ei dal am dri chan mlynedd.[[cite:b3h-brad-coity]] Mae llawysgrifau Iolo yn adrodd stori amdano ef ac Owain. Mewn seibiant yn y rhyfel, tua 1406, daeth dieithryn i Goety a gofyn yn Ffrangeg am lety noson. Arhosodd bedwar diwrnod a thair noson, tra marchogai gwŷr Syr Laurence allan i chwilio am Owain. Wrth ymadael estynnodd ei law i’w westeiwr, dweud mai Owain Glyndŵr ydoedd, diolch iddo am ei garedigrwydd, a thyngu na ddialai byth am yr hyn a fwriadodd Syr Laurence.[[cite:b3h-brad-coity]]",
        "Gadawodd y gwarchae ei ôl ar y garreg. Wedi difrod 1404–1405 codwyd porth a phorthdy newydd ar y gorllewin, ac mae Cadw yn dyddio ailgodi mawr yn y castell i’r bymthegfed ganrif, wedi gwarchae Owain.[[cite:t5-coflein-coity,cb04-cadw-coity]]",
        "## Teulu Gamage a’r Castell Tuduraidd",
        "O deulu Berkrolles aeth Coety i deulu Gamage.[[cite:cb04-lewis-coity]] Ar ddechrau’r unfed ganrif ar bymtheg newidiwyd y castell eto a rhoi trydydd llawr iddo, a gwelodd Clark fod ffenestri Tuduraidd wedi’u gosod yn y porthdy a’r gorthwr.[[cite:cb04-cadw-coity,cb04-clark-coity]] Pan aeth yr hynafiaethydd John Leland heibio tua 1538, cafodd y castell yn dal mewn cyflwr da: ‘This castelle is maintainid … Now Gamage is lorde of it, and it is his principal house.’[[cite:cb04-leland-coity]] Yng nghangell yr eglwys gerllaw mae claddgell a ddaliai Syr Gilbert Gamage a’i wraig.[[cite:cb04-lewis-coity]]",
        "O deulu Gamage aeth yr arglwyddiaeth i deulu Sidney, yna i deulu Wyndham, ac yn y diwedd, drwy briodi aeres Wyndham, i Ieirll Dunraven.[[cite:cb04-lewis-coity]] Cadwodd y plwyf ei lais Cymraeg. Derbyniwyd y bardd Dafydd Hopkin, brodor o Goety, i Orsedd Morgannwg yn 1700, a bu’n llywyddu arni yn 1730.[[cite:cb04-lewis-coity]]",
        "## Adfail a Gofal",
        "Wedi i’r teulu adael, aeth y castell yn adfail yn araf. Dywedodd Clark, yn y bedwaredd ganrif ar bymtheg, fod rhannau mawr ohono wedi syrthio er 1832, a bod teulu Nicholl o Ferthyr Mawr wedi plannu coed yn y ffos ddofn.[[cite:cb04-clark-coity]] Ac eto cafodd Lewis ef yn ‘sylweddol hyd yn oed yn ei adfeilion’.[[cite:cb04-lewis-coity]]",
        "Heddiw mae Castell Coety yng ngofal Cadw. Dechreuodd rhaglen gadwraeth dair blynedd, gan ddefnyddio dulliau traddodiadol, yn 2020.[[cite:t5-cadw-coity]] Mae mynediad am ddim, ac mae’r ffos sych yn dal i redeg o gwmpas llawer ohono.[[cite:cb04-cadw-coity]] Gall ymwelydd gerdded o’r fynwent drwy’r porth dwyreiniol i’r ward fewnol gron, gweld y gorthwr cromennog a’r llenfur mawr, a sefyll lle daliodd y garsiwn allan yn erbyn gwŷr Owain drwy fisoedd hir 1404 a 1405.",
        "## Rhagor i’w Ddarllen",
        "-> town-bridgend.html | Pen-y-bont ar Ogwr",
        "-> place-ewenny-priory.html | Priordy Ewenni, gerllaw",
        "-> place-cromlechs-coity-tythegston-creigiau.html | Cromlechi Coety, Llandudwg a Chreigiau",
        "-> place-kenfig-castle.html | Castell Cynffig, ar yr arfordir i’r gorllewin",
        "-> place-cardiff-castle.html | Castell Caerdydd, sedd arglwyddi Morgannwg",
    ],
)


LONG["kenfig-castle"] = dict(
    en=[
        "In the dunes between Pyle and the sea, a single broken tower rises out of the sand. It is all that can be seen of Kenfig Castle, and beneath the dunes around it lies a whole medieval town. Kenfig has been called the Pompeii of Britain.[[cite:t3e-heneb-kenfig,g82-castlewales-kenfig]] For three hundred years it was the western outpost of the lords of Glamorgan, attacked again and again by the Cymry of the hills, and then, slowly, the sand came in from the sea and buried it all.[[cite:cb04-heneb-kenfig]]",
        "|| Stands | In the dunes of Kenfig Burrows, south of the main railway, near Pyle[[cite:t3e-heneb-kenfig]]",
        "|| First named | 1135–54, with the church of St James[[cite:cb04-heneb-kenfig]]",
        "|| Attacked | At least eight recorded Welsh attacks, 1167–1321[[cite:cb04-heneb-kenfig]]",
        "|| Lost to the sand | The town virtually abandoned by 1470[[cite:cb04-heneb-kenfig]]",
        "|| Dug | 1924–32[[cite:g82-castlewales-kenfig]]",
        "## The River and the Port Way",
        "The castle and town took their name from the river Cynffig, which rises on Margam Mountain about three and a half miles to the north.[[cite:t3e-heneb-kenfig]] Lewis gave another reading of the name, Cefn-y-figyn, the ridge above the bog.[[cite:cb04-lewis-kenfig,f2b-lewis-kenvig]] Once a broad estuary reached inland almost to the castle; Kenfig Pool is what is left of it. So the castle and its borough stood on a port and river of some consequence.[[cite:t3e-heneb-kenfig]]",
        "The site was well chosen for another reason. Close by, the Roman road from Cardiff to Neath crossed the river. In the Middle Ages this was the Port Way, the main road along the coast, and the road from Cardiff to Swansea and Carmarthen once ran through the town itself.[[cite:t3e-heneb-kenfig,cb04-lewis-kenfig]] People had lived here long before. Finds of the prehistoric, Roman and early medieval ages have come out of the sand.[[cite:t3e-heneb-kenfig]] By the road between Kenfig and Margam stood a stone carved in the sixth century with a Roman name, Pumpeius Carantorius, in Roman letters and in Ogham. It now stands in the Margam Stones Museum.[[cite:g76-cisp-pumpeius,cb04-lewis-kenfig]]",
        "-> place-margam.html | Margam Abbey and its stones",
        "## Iestyn ap Gwrgant and the Lord of Glamorgan",
        "Tradition holds that Iestyn ap Gwrgant, the last native king of Morgannwg, had a castle at Kenfig in 1080.[[cite:g08-ggat-kenfig]] When Robert fitz Hamon took the lowlands of Glamorgan, Kenfig passed with the other lands of Iestyn into his hands, and he kept it for himself rather than giving it to one of his knights.[[cite:cb04-lewis-kenfig,f2b-lewis-kenvig]] But the land between the Neath and the Afan, just to the west, was given, ‘with wise generosity’ in Lloyd’s words, to Iestyn’s son Caradog. He and his heirs long held that land, with their own castle and borough at Aberafan.[[cite:f24a-lloyd2-iestyn]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, last king of Morgannwg",
        "So Kenfig became the western outpost of the lords of Glamorgan. Their chief castle was Cardiff, but they also held castles at Dinas Powys, Llantrisant, Kenfig and Neath for the defence of the lowland, where the Norman settlers lived between the mountains and the sea.[[cite:cb04-clark-kenfig]] The hills above belonged to the Cymry, ‘ever ready to assist their countrymen’, as Clark put it, and from Margam Mountain they could look down on Kenfig’s walls.[[cite:cb04-clark-kenfig,g08-ggat-kenfig]]",
        "## The First Castle",
        "Kenfig Castle and the church of St James are first named in 1135–54, so the borough had been founded by the middle of the twelfth century.[[cite:cb04-heneb-kenfig]] The castle stood on a low knoll, washed by the river on the west and north. At first it was a roughly round court, about 37 metres across, inside a bank and a timber palisade. Within the court rose a fine square tower, 14 metres each way, its walls strengthened by slim buttresses of dressed stone at the corners and the middle of each side. It would have stood high above the town.[[cite:g82-castlewales-kenfig]]",
        "## Burnt by the Cymry",
        "Because Kenfig stood on the frontier, its story is unusually well recorded, and much of it was written by the monks of Margam, a few miles away.[[cite:t3e-heneb-kenfig]] Their chronicle says that on the night of St Hilary, 14 January 1167, ‘the town of Kenfig was burnt by the Welsh for the first time’.[[cite:cb04-margam-kenfig]] Between 1167 and 1321 the Cymry made at least eight recorded attacks on the town.[[cite:cb04-heneb-kenfig]]",
        "In 1183 the lord of Glamorgan died, and the land was run by the king’s officers. Two years later, in 1185, the Cymry rose across Glamorgan. They burned Cardiff and burned Kenfig for the second time, and they besieged the castle of Neath so closely that knights had to be sent by sea to save it.[[cite:cb04-margam-kenfig,t3e-lloyd-1185]] Lloyd believed that a prime mover of the rising was Morgan ap Caradog, lord of Aberafan, grandson of Iestyn and nephew of the Lord Rhys.[[cite:f24a-lloyd2-iestyn]]",
        "Three years later, in 1188, Morgan ap Caradog showed a very different side of his country. When Archbishop Baldwin and Gerald of Wales travelled through Glamorgan to preach the Crusade, they went from Ewenny to the great abbey of Margam, and then along the sandy shore of this coast. Morgan, ‘the prince of that country’, rode with them as their guide across the rivers and the quicksands.[[cite:cb04-gerald-margam]]",
        "Morgan was no stranger to the Lord Rhys. He had followed his father Caradog at Aberafan, and his mother Gwladus was Rhys’s sister. In 1175 he went with Rhys to the king’s council at Gloucester, among the princes of the south whom the Lord Rhys led there.[[cite:f24a-lloyd2-iestyn]]",
        "Gerald found Margam, under its learned and prudent abbot Conan, more famous for its charity than any other Cistercian house in Wales. He tells how, in a time of scarcity, when crowds of the poor came every day to the gates, the brothers sent a ship to Bristol to buy corn for them. Contrary winds held the ship back. On the very day that the corn would have run out, a field near the abbey was found ripe, more than a month before harvest, and it fed the monks and the poor until autumn.[[cite:cb04-gerald-margam]] The abbey itself had been founded in 1147 by Robert, earl of Gloucester.[[cite:cb04-gerald-margam]]",
        "Gerald tells too of a greyhound that belonged to Owain, one of the sons of Caradog ap Iestyn. It was large and beautiful and spotted with many colours, and it took seven wounds from arrows and lances in defence of its master, doing the attackers much harm. When its wounds had healed, it was sent to King Henry II as a witness to so great a deed.[[cite:cb04-gerald-margam]] Further along this same shore, near the Neath, Gerald nearly lost his books, when the pack-horse that carried them sank into the quicksand and had to be pulled out.[[cite:cb04-gerald-margam]]",
        "-> place-ewenny-priory.html | Ewenny Priory",
        "## Llywelyn’s Princes at the Gates, 1232",
        "Not every fire at Kenfig was set by an enemy. In 1228, the monks of Margam noted, a man’s house in the town was burnt to the ground by lightning.[[cite:cb04-margam-kenfig]]",
        "The fullest story of all comes from 1232. In Lent that year, at the command of Llywelyn ab Iorwerth, many of the noblest princes of the Cymry came with a great army to Kenfig.[[cite:cb04-margam-kenfig]] The townsfolk had been warned. They sent their cattle away and burned part of the town inside the gates themselves, so that nothing should be left to take. The Welsh burned the rest outside the gates, and then, with a great shout, they rushed to take the tower, which was still defended only by a ditch and a hedge. The men inside fought hard, and after the first assault the attackers went back up into the mountains.[[cite:cb04-margam-kenfig,f2b-lewis-kenvig]]",
        "The monk of Margam, who was no friend of the attackers, still set down one thing in their praise. ‘One thing in them was praiseworthy and wonderful’, he wrote: although they were in great need of food, they spared the church and the churchyard and everyone who had taken refuge in them.[[cite:cb04-margam-kenfig]]",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "## The Stone Castle of about 1300",
        "Kenfig was made stronger. In about 1300 the castle was largely rebuilt. The old bank was thrown down to level the court, and a stout stone curtain wall was built in its place, with a large stone gatehouse facing into the town. The great tower was rebuilt too, and its south-west wall entirely renewed.[[cite:g82-castlewales-kenfig]] The castle was kept up through the fourteenth century.[[cite:g82-castlewales-kenfig]]",
        "In the reign of Edward II the younger Hugh Despenser, lord of Glamorgan, won Kenfig a new charter. Thomas le Despenser confirmed its charter in 1360, and it was renewed in 1396 and again in 1423.[[cite:f2b-lewis-kenvig]] In the middle of the fourteenth century the castle, town and lordship of Kenfig formed part of the dower of the widow of Hugh le Despenser when she married Guy de Brien.[[cite:cb04-lewis-kenfig]]",
        "## The Town at Its Height",
        "In the middle of the fourteenth century Kenfig was a busy borough of perhaps seven or eight hundred people. The records name its High Street, East Street and West Street, a chapel of St Thomas, a guildhall and a hospital for lepers.[[cite:t3e-heneb-kenfig,cb04-heneb-kenfig]] The old parish church, dedicated to St Mary Magdalene, had been granted to Margam Abbey early in the thirteenth century.[[cite:cb04-lewis-kenfig]] The castle still mattered in the war of Owain Glyndŵr: in September 1403 Henry IV ordered corn, wine, oats, dried fish and beer to be gathered at Bristol for the garrisons of his southern castles, and Kenfig was on the list.[[cite:kw-wylie-king]]",
        "## The Coming of the Sand",
        "Then the weather turned against the town. From the thirteenth to the fifteenth century the climate grew worse, with storms, heavier rain and unusually high tides, and the sand dunes along the coast were torn away and driven inland.[[cite:cb04-heneb-kenfig]] Through the fifteenth century the sand crept into Kenfig. By 1470 the town was almost empty, and the next year the burgesses were told to leave their church and move to Pyle, where a new village was growing.[[cite:cb04-heneb-kenfig,g08-ggat-kenfig]]",
        "In the 1530s the antiquary John Leland rode along this coast. From Newton to the Kenfig river, he wrote, was six miles, three of them high cliffs and the rest low shore and sandy ground, ‘for the rages of Severn Se castith ther up much sand’. Margam abbey and its village, he noted, stood two miles to the north-east.[[cite:cb04-leland-kenfig]]",
        "Of Kenfig itself he wrote: ‘There is a litle village on the est side of Kenfik, and a castel, booth in ruine and almost shokid and devourid with the sandes that the Severn Se ther castith up. Kenfik was in the Clares tyme a borow toun.’[[cite:cb04-leland-kenfig]] In 1554 an Act of Parliament dealt with the harm done by sea-sand in Glamorgan.[[cite:cb04-lewis-kenfig]] By 1572 only three burgesses were left, and a survey of 1665 found a single family living ‘on the site of the ould castle’.[[cite:cb04-heneb-kenfig]] Clark wrote that Kenfig ‘has been completely swallowed up by blown sand, “consumptum per sabulonem”’.[[cite:cb04-clark-kenfig]] In time farmsteads grew up along the old strip fields of the borough, towards Mawdlam.[[cite:t3e-heneb-kenfig]]",
        "## The Borough That Would Not Die",
        "Yet Kenfig did not give up its name or its rights. Lewis, in 1849, called it ‘one of the most ancient’ boroughs in Wales. It was still governed by a constable of the castle, a portreeve, aldermen, a recorder, a hayward and two ale-tasters, and its burgesses had common pasture on the wide wastes of the borough.[[cite:cb04-lewis-kenfig,f2b-lewis-kenvig]] Until 1832 it helped to return a member of Parliament with Cardiff, Aberafan, Cowbridge, Llantrisant, Loughor, Neath and Swansea.[[cite:f2b-lewis-kenvig]]",
        "Two fairs of eight days each were held, one from Whit-Tuesday and one from the eve of St James. Before 1832 the borough had 230 burgesses with a vote, and after that it still shared a member with Swansea, Aberafan, Loughor and Neath. Its town hall was built in about 1800 for £400, with a public house beneath it.[[cite:f2b-lewis-kenvig]]",
        "The people fought the sand as well. Tenants of farms on the moor promised, in their leases, to give a day’s work or more each year to plant the sand banks with marram grass to hold them down.[[cite:f2b-lewis-kenvig]] The borough’s silver mace, from the reign of George I, is now in the care of National Museum Wales.[[cite:g08-museum-kenfigmace]] The Prince of Wales inn at Kenfig has served as the town hall and the court house, and as a mortuary for sailors washed up on the nearby beaches.[[cite:g82-bbc-kenfiginn]] Kenfig Pool, nearly two miles round, lies close to the shore, yet Lewis noted that its water was never salt.[[cite:f2b-lewis-kenvig]]",
        "## Kenfig Today",
        "In 1849 Lewis saw only part of one tower of the castle, standing about twelve feet above the sand, and traces of the moat around it. To the south lay the old church and graveyard, where the drifting sand often laid bare the bones of the dead.[[cite:cb04-lewis-kenfig]] The castle was dug between 1924 and 1932, and its walls still rise from the dunes beside the river.[[cite:g82-castlewales-kenfig]] The buried castle and town are best found from the main railway and the M4 motorway, which pass close by: the castle lies just south of the railway, some 300 metres west of the point where the motorway crosses it.[[cite:t3e-heneb-kenfig]]",
        "A visitor who walks out through the dunes of Kenfig Burrows today walks over the streets of a lost town. Under the sand lie the High Street and the guildhall, the chapel and the houses of the burgesses who held this coast for three hundred years. Only the tower stands above them, keeping watch over the river, the pool and the sea that took the town away.[[cite:cb04-heneb-kenfig,t3e-heneb-kenfig]]",
        "## More to Read",
        "-> place-coity-castle.html | Coity Castle, inland to the east",
        "-> town-bridgend.html | Bridgend",
        "-> place-neathabbey.html | Neath Abbey",
        "-> place-cardiff-castle.html | Cardiff Castle, chief seat of the lords of Glamorgan",
    ],
    cy=[
        "Yn y twyni rhwng y Pîl a’r môr, cyfyd un tŵr drylliedig allan o’r tywod. Dyma’r cyfan a welir o Gastell Cynffig, ac o dan y twyni o’i gwmpas gorwedd tref ganoloesol gyfan. Galwyd Cynffig yn Bompeii Prydain.[[cite:t3e-heneb-kenfig,g82-castlewales-kenfig]] Am dri chan mlynedd hwn oedd allbost gorllewinol arglwyddi Morgannwg, a ymosodwyd arno dro ar ôl tro gan Gymry’r bryniau, ac yna, yn araf, daeth y tywod i mewn o’r môr a chladdu’r cyfan.[[cite:cb04-heneb-kenfig]]",
        "|| Saif | Yn nhwyni Cynffig, i’r de o’r brif reilffordd, ger y Pîl[[cite:t3e-heneb-kenfig]]",
        "|| Enwir gyntaf | 1135–54, gydag eglwys Sant Iago[[cite:cb04-heneb-kenfig]]",
        "|| Ymosodwyd arno | O leiaf wyth ymosodiad Cymreig a gofnodwyd, 1167–1321[[cite:cb04-heneb-kenfig]]",
        "|| Collwyd i’r tywod | Y dref bron yn wag erbyn 1470[[cite:cb04-heneb-kenfig]]",
        "|| Cloddiwyd | 1924–32[[cite:g82-castlewales-kenfig]]",
        "## Yr Afon a Ffordd y Porth",
        "Cafodd y castell a’r dref eu henw o afon Cynffig, sy’n codi ar Fynydd Margam tua thair milltir a hanner i’r gogledd.[[cite:t3e-heneb-kenfig]] Rhoddodd Lewis ystyr arall i’r enw, Cefn-y-figyn, y grib uwchben y gors.[[cite:cb04-lewis-kenfig,f2b-lewis-kenvig]] Gynt cyrhaeddai aber lydan i mewn i’r tir bron at y castell; Pwll Cynffig yw’r hyn sydd ar ôl ohoni. Felly safai’r castell a’i fwrdeistref ar borthladd ac afon o gryn bwys.[[cite:t3e-heneb-kenfig]]",
        "Roedd y safle wedi’i ddewis yn dda am reswm arall. Gerllaw croesai’r ffordd Rufeinig o Gaerdydd i Gastell-nedd yr afon. Yn yr Oesoedd Canol hon oedd Ffordd y Porth, y brif ffordd ar hyd yr arfordir, ac âi’r ffordd o Gaerdydd i Abertawe a Chaerfyrddin drwy’r dref ei hun gynt.[[cite:t3e-heneb-kenfig,cb04-lewis-kenfig]] Roedd pobl wedi byw yma ymhell cyn hynny. Daeth darganfyddiadau o’r oesoedd cynhanesyddol, Rhufeinig a chanoloesol cynnar allan o’r tywod.[[cite:t3e-heneb-kenfig]] Wrth y ffordd rhwng Cynffig a Margam safai carreg a gerfiwyd yn y chweched ganrif ag enw Rhufeinig, Pumpeius Carantorius, mewn llythrennau Rhufeinig ac mewn Ogam. Mae’n sefyll heddiw yn Amgueddfa Gerrig Margam.[[cite:g76-cisp-pumpeius,cb04-lewis-kenfig]]",
        "-> place-margam.html | Abaty Margam a’i gerrig",
        "## Iestyn ap Gwrgant ac Arglwydd Morgannwg",
        "Yn ôl traddodiad roedd gan Iestyn ap Gwrgant, brenin brodorol olaf Morgannwg, gastell yng Nghynffig yn 1080.[[cite:g08-ggat-kenfig]] Pan gipiodd Robert fitz Hamon iseldir Morgannwg, aeth Cynffig gyda thiroedd eraill Iestyn i’w ddwylo, a’i gadw iddo’i hun yn hytrach na’i roi i un o’i farchogion.[[cite:cb04-lewis-kenfig,f2b-lewis-kenvig]] Ond rhoddwyd y tir rhwng Nedd ac Afan, ychydig i’r gorllewin, ‘yn ddoeth o hael’ yng ngeiriau Lloyd, i Garadog fab Iestyn. Daliodd ef a’i etifeddion y tir hwnnw am amser maith, gyda’u castell a’u bwrdeistref eu hunain yn Aberafan.[[cite:f24a-lloyd2-iestyn]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, brenin olaf Morgannwg",
        "Felly daeth Cynffig yn allbost gorllewinol arglwyddi Morgannwg. Caerdydd oedd eu prif gastell, ond daliasant gestyll hefyd yn Ninas Powys, Llantrisant, Cynffig a Chastell-nedd i amddiffyn yr iseldir, lle trigai’r gwladychwyr Normanaidd rhwng y mynyddoedd a’r môr.[[cite:cb04-clark-kenfig]] I’r Cymry y perthynai’r bryniau uwchben, ‘bob amser yn barod i helpu eu cydwladwyr’, fel y dywedodd Clark, ac o Fynydd Margam gallent edrych i lawr ar furiau Cynffig.[[cite:cb04-clark-kenfig,g08-ggat-kenfig]]",
        "## Y Castell Cyntaf",
        "Enwir Castell Cynffig ac eglwys Sant Iago gyntaf yn 1135–54, felly roedd y fwrdeistref wedi’i sefydlu erbyn canol y ddeuddegfed ganrif.[[cite:cb04-heneb-kenfig]] Safai’r castell ar fryncyn isel, a’r afon yn golchi ei ochrau gorllewinol a gogleddol. Ar y dechrau cwrt crwn oedd ef, tua 37 metr ar draws, o fewn clawdd a phalis pren. Yn y cwrt codai tŵr sgwâr gwych, 14 metr bob ffordd, a’i furiau wedi’u cryfhau gan fwtresi main o garreg nadd ar y conglau ac yng nghanol pob ochr. Byddai wedi sefyll yn uchel uwchben y dref.[[cite:g82-castlewales-kenfig]]",
        "## Llosgi gan y Cymry",
        "Am fod Cynffig ar y ffin, cofnodwyd ei stori’n anarferol o lawn, ac ysgrifennwyd llawer ohoni gan fynaich Margam, ychydig filltiroedd i ffwrdd.[[cite:t3e-heneb-kenfig]] Dywed eu cronicl i ‘dref Cynffig gael ei llosgi gan y Cymry am y tro cyntaf’ ar nos Sant Hilari, 14 Ionawr 1167.[[cite:cb04-margam-kenfig]] Rhwng 1167 a 1321 gwnaeth y Cymry o leiaf wyth ymosodiad a gofnodwyd ar y dref.[[cite:cb04-heneb-kenfig]]",
        "Yn 1183 bu farw arglwydd Morgannwg, ac aeth y wlad i ddwylo swyddogion y brenin. Ddwy flynedd wedyn, yn 1185, cododd y Cymry drwy Forgannwg. Llosgasant Gaerdydd a llosgi Cynffig am yr eildro, a gwarchae ar gastell Castell-nedd mor dynn nes bu raid anfon marchogion ar y môr i’w achub.[[cite:cb04-margam-kenfig,t3e-lloyd-1185]] Credai Lloyd mai un o brif gynhyrfwyr y gwrthryfel oedd Morgan ap Caradog, arglwydd Aberafan, ŵyr Iestyn a nai’r Arglwydd Rhys.[[cite:f24a-lloyd2-iestyn]]",
        "Dair blynedd wedyn, yn 1188, dangosodd Morgan ap Caradog wedd wahanol iawn ar ei wlad. Pan deithiodd yr Archesgob Baldwin a Gerallt Gymro drwy Forgannwg i bregethu’r Groesgad, aethant o Ewenni i abaty mawr Margam, ac yna ar hyd traeth tywodlyd yr arfordir hwn. Marchogodd Morgan, ‘tywysog y wlad honno’, gyda hwy yn dywysydd dros yr afonydd a’r traethau byw.[[cite:cb04-gerald-margam]]",
        "Nid dieithryn i’r Arglwydd Rhys oedd Morgan. Roedd wedi dilyn ei dad Caradog yn Aberafan, a’i fam Gwladus oedd chwaer Rhys. Yn 1175 aeth gyda Rhys i gyngor y brenin yng Nghaerloyw, ymhlith tywysogion y De a arweiniodd yr Arglwydd Rhys yno.[[cite:f24a-lloyd2-iestyn]]",
        "Cafodd Gerallt fod Margam, dan ei habad dysgedig a doeth Cynan, yn enwocach am ei helusen nag unrhyw dŷ Sistersaidd arall yng Nghymru. Mae’n adrodd sut, mewn cyfnod o brinder, pan ddeuai tyrfaoedd o dlodion at y pyrth bob dydd, yr anfonodd y brodyr long i Fryste i brynu ŷd ar eu cyfer. Daliwyd y llong yn ôl gan wyntoedd croes. Ar yr union ddiwrnod y byddai’r ŷd wedi darfod, cafwyd bod cae ger yr abaty yn aeddfed, fwy na mis cyn y cynhaeaf, a bu’n bwydo’r mynachod a’r tlodion hyd yr hydref.[[cite:cb04-gerald-margam]] Sefydlwyd yr abaty ei hun yn 1147 gan Robert, iarll Caerloyw.[[cite:cb04-gerald-margam]]",
        "Mae Gerallt hefyd yn sôn am filgi a berthynai i Owain, un o feibion Caradog ab Iestyn. Roedd yn fawr a hardd ac yn frith o liwiau lawer, a chafodd saith clwyf gan saethau a gwaywffyn wrth amddiffyn ei feistr, gan wneud niwed mawr i’r ymosodwyr. Wedi i’w glwyfau wella, fe’i hanfonwyd at y Brenin Harri II yn dyst i gamp mor fawr.[[cite:cb04-gerald-margam]] Ymhellach ar hyd yr un traeth, ger Nedd, bu bron i Gerallt golli ei lyfrau, pan suddodd y pynfarch a’u cariai i’r traeth byw a bu’n rhaid ei dynnu allan.[[cite:cb04-gerald-margam]]",
        "-> place-ewenny-priory.html | Priordy Ewenni",
        "## Tywysogion Llywelyn wrth y Pyrth, 1232",
        "Nid gelyn a gyneuodd bob tân yng Nghynffig. Yn 1228, nododd mynachod Margam, llosgwyd tŷ dyn yn y dref i’r llawr gan fellten.[[cite:cb04-margam-kenfig]]",
        "Daw’r stori lawnaf oll o 1232. Yn y Grawys y flwyddyn honno, ar orchymyn Llywelyn ab Iorwerth, daeth llawer o dywysogion bonheddicaf y Cymry gyda byddin fawr i Gynffig.[[cite:cb04-margam-kenfig]] Roedd y trigolion wedi cael rhybudd. Anfonasant eu gwartheg i ffwrdd a llosgi eu hunain ran o’r dref o fewn y pyrth, fel na fyddai dim ar ôl i’w gymryd. Llosgodd y Cymry’r gweddill y tu allan i’r pyrth, ac yna, â bloedd fawr, rhuthrasant i gipio’r tŵr, nad oedd ond ffos a gwrych yn ei amddiffyn o hyd. Ymladdodd y gwŷr oddi mewn yn galed, ac wedi’r ymosodiad cyntaf aeth yr ymosodwyr yn ôl i fyny i’r mynyddoedd.[[cite:cb04-margam-kenfig,f2b-lewis-kenvig]]",
        "Ac eto cofnododd mynach Margam, nad oedd yn gyfaill i’r ymosodwyr, un peth er eu clod. ‘Un peth ynddynt oedd yn glodwiw a rhyfeddol’, ysgrifennodd: er bod arnynt angen bwyd yn fawr, arbedasant yr eglwys a’r fynwent a phawb a gymerodd loches ynddynt.[[cite:cb04-margam-kenfig]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Y Castell Cerrig tua 1300",
        "Cryfhawyd Cynffig. Tua 1300 ailgodwyd llawer o’r castell. Bwriwyd yr hen glawdd i lawr i wastatáu’r cwrt, a chodwyd llenfur cerrig cadarn yn ei le, gyda phorthdy cerrig mawr yn wynebu’r dref. Ailgodwyd y tŵr mawr hefyd, ac adnewyddwyd ei fur de-orllewinol yn llwyr.[[cite:g82-castlewales-kenfig]] Cadwyd y castell mewn cyflwr da drwy’r bedwaredd ganrif ar ddeg.[[cite:g82-castlewales-kenfig]]",
        "Yn nheyrnasiad Edward II enillodd Hugh Despenser yr ieuengaf, arglwydd Morgannwg, siarter newydd i Gynffig. Cadarnhaodd Thomas le Despenser ei siarter yn 1360, ac fe’i hadnewyddwyd yn 1396 ac eto yn 1423.[[cite:f2b-lewis-kenvig]] Yng nghanol y bedwaredd ganrif ar ddeg roedd castell, tref ac arglwyddiaeth Cynffig yn rhan o waddol gweddw Hugh le Despenser pan briododd Guy de Brien.[[cite:cb04-lewis-kenfig]]",
        "## Y Dref ar ei Hanterth",
        "Yng nghanol y bedwaredd ganrif ar ddeg roedd Cynffig yn fwrdeistref brysur o efallai saith neu wyth cant o bobl. Mae’r cofnodion yn enwi ei Stryd Fawr, ei Stryd y Dwyrain a’i Stryd y Gorllewin, capel Sant Tomos, neuadd y dref ac ysbyty i wahangleifion.[[cite:t3e-heneb-kenfig,cb04-heneb-kenfig]] Roedd yr hen eglwys blwyf, a gysegrwyd i Fair Magdalen, wedi’i rhoi i Abaty Margam yn gynnar yn y drydedd ganrif ar ddeg.[[cite:cb04-lewis-kenfig]] Roedd y castell yn dal o bwys yn rhyfel Owain Glyndŵr: ym Medi 1403 gorchmynnodd Harri IV gasglu ŷd, gwin, ceirch, pysgod sych a chwrw ym Mryste i garsiynau ei gestyll yn y de, ac roedd Cynffig ar y rhestr.[[cite:kw-wylie-king]]",
        "## Dyfodiad y Tywod",
        "Yna trodd y tywydd yn erbyn y dref. O’r drydedd ganrif ar ddeg hyd y bymthegfed aeth yr hinsawdd yn waeth, gyda stormydd, mwy o law a llanw anarferol o uchel, a rhwygwyd y twyni tywod ar hyd yr arfordir a’u gyrru i mewn i’r tir.[[cite:cb04-heneb-kenfig]] Drwy’r bymthegfed ganrif ymlusgodd y tywod i mewn i Gynffig. Erbyn 1470 roedd y dref bron yn wag, a’r flwyddyn wedyn dywedwyd wrth y bwrdeisiaid am adael eu heglwys a symud i’r Pîl, lle roedd pentref newydd yn tyfu.[[cite:cb04-heneb-kenfig,g08-ggat-kenfig]]",
        "Yn y 1530au marchogodd yr hynafiaethydd John Leland ar hyd yr arfordir hwn. O Drenewydd yn Notais at afon Cynffig, ysgrifennodd, roedd chwe milltir, tair ohonynt yn glogwyni uchel a’r gweddill yn draeth isel a thir tywodlyd, ‘for the rages of Severn Se castith ther up much sand’. Safai abaty a phentref Margam, nododd, ddwy filltir i’r gogledd-ddwyrain.[[cite:cb04-leland-kenfig]]",
        "Am Gynffig ei hun ysgrifennodd: ‘There is a litle village on the est side of Kenfik, and a castel, booth in ruine and almost shokid and devourid with the sandes that the Severn Se ther castith up. Kenfik was in the Clares tyme a borow toun.’[[cite:cb04-leland-kenfig]] Yn 1554 ymdriniodd Deddf Seneddol â’r niwed a wnaed gan dywod y môr ym Morgannwg.[[cite:cb04-lewis-kenfig]] Erbyn 1572 dim ond tri bwrdais oedd ar ôl, a chafodd arolwg yn 1665 un teulu’n byw ‘on the site of the ould castle’.[[cite:cb04-heneb-kenfig]] Ysgrifennodd Clark fod Cynffig ‘wedi’i llyncu’n llwyr gan dywod a chwythwyd, “consumptum per sabulonem”’.[[cite:cb04-clark-kenfig]] Ymhen amser tyfodd ffermydd ar hyd hen leiniau caeau’r fwrdeistref, tua Mawdlam.[[cite:t3e-heneb-kenfig]]",
        "## Y Fwrdeistref na Fynnai Farw",
        "Ac eto ni roddodd Cynffig y gorau i’w henw na’i hawliau. Galwodd Lewis hi, yn 1849, yn un o’r bwrdeistrefi ‘hynaf’ yng Nghymru. Fe’i llywodraethid o hyd gan gwnstabl y castell, porthfaer, henaduriaid, cofiadur, ceidwad y cloddiau a dau brofwr cwrw, ac roedd gan ei bwrdeisiaid borfa gyffredin ar diroedd comin eang y fwrdeistref.[[cite:cb04-lewis-kenfig,f2b-lewis-kenvig]] Hyd 1832 helpai i ethol aelod seneddol gyda Chaerdydd, Aberafan, y Bont-faen, Llantrisant, Casllwchwr, Castell-nedd ac Abertawe.[[cite:f2b-lewis-kenvig]]",
        "Cynhelid dwy ffair o wyth niwrnod yr un, un o ddydd Mawrth y Sulgwyn ac un o noswyl Sant Iago. Cyn 1832 roedd gan y fwrdeistref 230 o fwrdeisiaid â phleidlais, ac wedi hynny rhannai aelod seneddol ag Abertawe, Aberafan, Casllwchwr a Chastell-nedd o hyd. Codwyd neuadd y dref tua 1800 am £400, gyda thafarn oddi tani.[[cite:f2b-lewis-kenvig]]",
        "Ymladdodd y bobl yn erbyn y tywod hefyd. Addawai tenantiaid ffermydd ar y rhos, yn eu prydlesi, roi diwrnod o waith neu fwy bob blwyddyn i blannu moresg ar y twyni i’w dal i lawr.[[cite:f2b-lewis-kenvig]] Mae byrllysg arian y fwrdeistref, o deyrnasiad Siôr I, bellach yng ngofal Amgueddfa Cymru.[[cite:g08-museum-kenfigmace]] Bu tafarn y Prince of Wales yng Nghynffig yn neuadd y dref ac yn llys barn, ac yn gorffdy i forwyr a olchwyd i’r lan ar y traethau cyfagos.[[cite:g82-bbc-kenfiginn]] Gorwedd Pwll Cynffig, bron i ddwy filltir o’i gwmpas, yn agos at y traeth, ac eto nododd Lewis nad oedd ei ddŵr byth yn hallt.[[cite:f2b-lewis-kenvig]]",
        "## Cynffig Heddiw",
        "Yn 1849 dim ond rhan o un tŵr o’r castell a welodd Lewis, yn sefyll tua deuddeg troedfedd uwchlaw’r tywod, ac olion y ffos o’i gwmpas. I’r de gorweddai’r hen eglwys a’r fynwent, lle byddai’r tywod a chwythid yn aml yn dinoethi esgyrn y meirw.[[cite:cb04-lewis-kenfig]] Cloddiwyd y castell rhwng 1924 a 1932, ac mae ei furiau’n dal i godi o’r twyni wrth yr afon.[[cite:g82-castlewales-kenfig]] Y ffordd orau o ddod o hyd i’r castell a’r dref gladdedig yw o’r brif reilffordd a thraffordd yr M4, sy’n mynd heibio’n agos: saif y castell ychydig i’r de o’r rheilffordd, tua 300 metr i’r gorllewin o’r man lle mae’r draffordd yn ei chroesi.[[cite:t3e-heneb-kenfig]]",
        "Mae ymwelydd sy’n cerdded allan drwy dwyni Cynffig heddiw yn cerdded dros strydoedd tref goll. O dan y tywod gorwedd y Stryd Fawr a neuadd y dref, y capel a thai’r bwrdeisiaid a ddaliodd yr arfordir hwn am dri chan mlynedd. Dim ond y tŵr sy’n sefyll uwch eu pennau, yn gwylio’r afon, y pwll a’r môr a ddygodd y dref ymaith.[[cite:cb04-heneb-kenfig,t3e-heneb-kenfig]]",
        "## Rhagor i’w Ddarllen",
        "-> place-coity-castle.html | Castell Coety, yn y tir i’r dwyrain",
        "-> town-bridgend.html | Pen-y-bont ar Ogwr",
        "-> place-neathabbey.html | Abaty Nedd",
        "-> place-cardiff-castle.html | Castell Caerdydd, prif sedd arglwyddi Morgannwg",
    ],
)


PLACES = [
    ("carmarthen-castle", "Carmarthen Castle", "Castell Caerfyrddin", "medieval", 51.856, -4.30569, "c. 1106", "castle", "",
     "The king’s chief castle in south Wales, won by Llywelyn the Great in five days in 1215 and twice by Owain Glyndŵr; its gatehouse of 1409 still towers over Nott Square.",
     "Prif gastell y brenin yn ne Cymru, a enillwyd gan Lywelyn Fawr mewn pum niwrnod yn 1215 a dwywaith gan Owain Glyndŵr; mae ei borthdy o 1409 yn dal i godi uwchben Sgwâr Nott."),
    ("coity-castle", "Coity Castle", "Castell Coety", "medieval", 51.52212, -3.5534, "early 12th century", "castle", "",
     "An ancient Welsh honour won by Payn de Turberville through a Welsh bride, and besieged by Owain Glyndŵr’s men through 1404 and 1405.",
     "Hen anrhydedd Gymreig a enillodd Payn de Turberville drwy briodferch Gymreig, ac a fu dan warchae gwŷr Owain Glyndŵr drwy 1404 a 1405."),
    ("kenfig-castle", "Kenfig Castle", "Castell Cynffig", "medieval", 51.52922, -3.72981, "12th century", "castle", "",
     "The western outpost of the lords of Glamorgan, attacked at least eight times by the Cymry, whose castle and borough were buried by the sand.",
     "Allbost gorllewinol arglwyddi Morgannwg, a ymosodwyd arno o leiaf wyth gwaith gan y Cymry, ac a gladdwyd, yn gastell a bwrdeistref, gan y tywod."),
]

PHOTOS = {
    "carmarthen-castle": ("Carmarthen castle and town engraving.jpg", "Carmarthen Castle and the town above the Tywi, an old engraving",
                          "Castell Caerfyrddin a’r dref uwchben Tywi, hen engrafiad", "Thomas Pennant, National Library of Wales, public domain"),
    "coity-castle": ("Coitycastledomesticrange.jpg", "The domestic range of Coity Castle", "Rhes y tai byw yng Nghastell Coety",
                     "Celia Kozlowski, CC BY 3.0"),
    "kenfig-castle": ("Kenfig Castle - geograph.org.uk - 316550.jpg", "The tower of Kenfig Castle rising from the dunes",
                      "Tŵr Castell Cynffig yn codi o’r twyni", "Alan Hughes, CC BY-SA 2.0"),
}
