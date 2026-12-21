"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b11:
Picton Castle (new place "picton-castle"), Ruperra Castle (new place "ruperra-castle"), Ruthin Castle (new place
"ruthin-castle") and Sycharth, Owain Glyndŵr's court (place id "sycharth", place-sycharth.html). Same format as
src/place_long.py. The old Sycharth text was rewritten whole here and taken out of place_long_glyndwr_b.py (LONG),
place_grow_glyndwr_b.py (GROW), five_b25b.py and five_tenp3b.py (ADD["place:sycharth"]); their CITES stay.

New sources, prefix cb11-, each opened and read on 2 December 2026: George Borrow, Wild Wales (John Murray, 1901
impression), with his translation of Iolo Goch's poem to Sycharth; Iolo's own Cymraeg text from Y Cywyddwyr (Llyfrau'r
Ford Gron), already cited as cw-sycharth-ws; Cadw's full listed-building reports 825 (Ruthin Castle), 6043 (Picton
Castle) and 14069 (Ruperra Castle); Thomas Pennant, Tours in Wales, vol. II (1883 edition), on Ruthin; J. E. Morris,
The Welsh Wars of Edward I (1901), on Ruthin in 1282 and 1294; J. R. Phillips, Memoirs of the Civil War in Wales and
the Marches (1874), vols I and II; Richard Fenton, A Historical Tour through Pembrokeshire (1811); Samuel Lewis, A
Topographical Dictionary of Wales (1849): Slebech; William Coxe, An Historical Tour in Monmouthshire (1801).
Ruperra has fewer sources that could be opened (the Ruperra trust's pages and the RCAHMW volume could not be reached),
so its page is shorter than the others. Picton's picture is the gallery one, g:cast-picton (for the lead to set).
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_CADW = ("Cadw, Welsh Government, full report for listed buildings", "Cadw, Llywodraeth Cymru, adroddiad llawn ar adeiladau rhestredig")
_PHIL1 = ("John Roland Phillips, vol. I (London: Longmans, Green, 1874); Internet Archive", "John Roland Phillips, cyf. I (Llundain: Longmans, Green, 1874); Internet Archive")
_PHIL2 = ("John Roland Phillips, vol. II (London: Longmans, Green, 1874); Internet Archive", "John Roland Phillips, cyf. II (Llundain: Longmans, Green, 1874); Internet Archive")

# ---------- Sycharth ----------
_s("cb11-borrow-ode", "Borrow, Wild Wales", "Borrow, Wild Wales",
   "Wild Wales: its People, Language, and Scenery, chapters LXVI–LXVII, pp. 209–211: the ode to Sycharth",
   "George Borrow (London: John Murray, 1901 impression; first published 1862); Internet Archive",
   "George Borrow (Llundain: John Murray, argraffiad 1901; cyhoeddwyd gyntaf 1862); Internet Archive",
   "On the mound at Sycharth Borrow chanted the English translation he had made as a boy of Iolo Goch’s ode to Sycharth, "
   "and printed it whole: it begins ‘Twice have I pledg’d my word to thee / To come thy noble face to see’; it tells of the "
   "court ‘water girdled wide about’ with ‘a wide and stately door / Reached by a bridge the water o’er’; of the chief ‘In "
   "timber house on lightsome knoll’, ‘Upon four wooden columns proud’; ‘Tiled is the roof, on each house-top / Rise "
   "smoke-ejecting chimneys up’; nine halls, each with nine wardrobes; a church with glazed windows, an orchard, a park of "
   "fallow deer, a warren, a mill ‘a rushing brook upon’, a pigeon tower of stone, a fish-pond with perch and jack, herons "
   "and peacocks, ale from Shrewsbury; ‘Of all her sex his wife’s the best’; ‘His bairns approach me, pair by pair, / O what "
   "a nest of chieftains fair!’; ‘Here difficult it is to catch / A sight of either bolt or latch’; ‘And ne’er shall thirst "  # chieftain-ok (quote)
   "or hunger rude / In Sycharth venture to intrude.’",
   "Ar y domen yn Sycharth llafarganodd Borrow y cyfieithiad Saesneg a wnaeth yn fachgen o gywydd Iolo Goch i Sycharth, a’i "
   "argraffu’n gyfan: mae’n dechrau ‘Twice have I pledg’d my word to thee / To come thy noble face to see’; mae’n sôn am y "
   "llys â dŵr o’i gwmpas, a drws llydan urddasol y ceid ato dros bont ar y dŵr; am y pennaeth mewn tŷ pren ar fryn golau, "
   "ar bedair colofn bren; to teils a simneiau ar bob tŷ; naw neuadd, a naw cwpwrdd dillad ym mhob un; eglwys â ffenestri "
   "gwydr, perllan, parc ceirw, cwningar, melin ar nant fyrlymus, colomendy o garreg, pysgodlyn â draenogiaid a phenhwyaid, "
   "crehyrod a pheunod, cwrw o’r Amwythig; y wraig orau o’i rhyw; y plant yn dod bob yn ddau, ‘nythaid teg o benaethau’; "
   "prin y gwelid clicied na chlo; ac na ddeuai syched na newyn byth i Sycharth.",
   _AO + "wildwales00borr")

# ---------- Ruthin ----------
_s("cb11-cadw-ruthin", "Cadw", "Cadw", "Ruthin Castle (listed building 825, Grade I)", *_CADW,
   "Started in 1277 by Edward I as part of a royal building programme of border castles, at the same time as Flint and "
   "Rhuddlan; Ruthin became a Marcher lordship in 1282 under Reginald de Grey; attacked in 1400 in the rising of Owain "
   "Glyndŵr; ruined in the Civil War, some of its stone re-used in the town; bought by Sir Richard Myddelton in the 17th "
   "century; a house, now Ruthin Castle Hotel, built over much of the lower bailey from 1826, and some ruins given gothic "
   "touches in the 19th century; built along the crest of a hill as an elongated pentagon with a pointed east end, with an "
   "upper bailey to the north-east and a lower bailey to the south-west, surrounded by a moat; of large blocks of coursed "
   "red and grey sandstone; a curtain wall, battered towards the base and very high on the down-hill side; large round "
   "towers at the angles of each bailey; an east gatehouse with twin D-shaped towers, with chambers beneath, probably "
   "including prison cells; a postern gate; the remains of the hall in the upper bailey; a gateway with portcullis grooves "
   "in the lower bailey; the curtain wall partly damaged in the Civil War; listed Grade I for its exceptional historic "
   "importance as a large medieval border castle; scheduled monument DE022.",
   "Fe’i dechreuwyd yn 1277 gan Edward I yn rhan o raglen frenhinol o gestyll y ffin, yr un pryd â’r Fflint a Rhuddlan; "
   "daeth Rhuthun yn arglwyddiaeth y Mers yn 1282 dan Reginald de Grey; ymosodwyd arno yn 1400 yng ngwrthryfel Owain "
   "Glyndŵr; aeth yn adfail yn y Rhyfel Cartref, a defnyddiwyd peth o’i gerrig yn y dref; fe’i prynwyd gan Syr Richard "
   "Myddelton yn yr 17eg ganrif; codwyd tŷ, Gwesty Castell Rhuthun bellach, dros ran helaeth o’r beili isaf o 1826, a "
   "rhoddwyd golwg gothig i rai o’r adfeilion yn y 19eg ganrif; fe’i codwyd ar hyd crib bryn ar ffurf pentagon hir â phen "
   "dwyreiniol pigfain, â beili uchaf i’r gogledd-ddwyrain a beili isaf i’r de-orllewin, a ffos o’i gwmpas; o flociau mawr "
   "o dywodfaen coch a llwyd; llenfur yn goleddu tua’i waelod ac yn uchel iawn ar ochr y llethr; tyrau crwn mawr ar "
   "gonglau pob beili; porthdy dwyreiniol â dau dŵr siâp D, a siambrau oddi tanynt, celloedd carchar yn eu plith yn ôl pob "
   "tebyg; porth cefn; olion y neuadd yn y beili uchaf; porth â rhigolau dôr gwymp yn y beili isaf; difrodwyd y llenfur yn "
   "rhannol yn y Rhyfel Cartref; rhestredig Gradd I am ei bwysigrwydd hanesyddol eithriadol fel castell mawr canoloesol ar "
   "y ffin; heneb gofrestredig DE022.",
   _LB + "825")
_s("cb11-pennant-ruthin", "Pennant, Tours", "Pennant, Tours",
   "Tours in Wales, vol. II, pp. 181–186: Ruthin",
   "Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
   "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive",
   "The castle stood on the south side of the town, its base formed out of the native rock, with a very deep foss hewn "
   "out of the live stone; Thomas Churchyard described it: ‘This castle stands on rocke much like red bricke, / The dykes "
   "are cut with toole throughe stonie cragge; / The towers are hye, the walles are large and thicke’; the Welsh name of "
   "the fortress is Castell Goch yn Gwernvor, and the editor notes that Ruthin seems to mean Rhudd-ddin, red fort, and the "
   "castle ‘now certainly is red’; Edward I built the castle and gave it in 1281 with the cantref of Dyffryn Clwyd to "
   "Reginald de Grey, who in 1301 did homage for it at Chester to Edward of Caernarfon, then Prince of Wales; it stayed with "
   "the Greys until Richard, Earl of Kent, who had lost his fortune by gaming, sold it to Henry VII; Elizabeth gave it to "
   "Ambrose Dudley, Earl of Warwick; the town was burnt by Owen Glyndwr on 20 September 1400, surprised during the fair; "
   "in 1646 the castle stood a siege from February to the middle of April and surrendered with two months’ provisions to "
   "General Mytton, whose chaplain Mr Fogge was given fifty pounds for bringing the news; it was then demolished by order "
   "of the House; Dr Gabriel Goodman, Dean of Westminster, a native of Ruthin, founded a hospital for twelve poor people "
   "and a free school for Ruthin and Llanelidan, and was the patron of Camden; in 1310 John, son of Reginald de Grey, made "
   "the church collegiate with seven priests.",
   "Safai’r castell ar ochr ddeheuol y dref, a’i sylfaen wedi’i ffurfio o’r graig fyw, gyda ffos ddofn iawn wedi’i naddu "
   "o’r garreg fyw; disgrifiodd Thomas Churchyard ef: castell ar graig fel bricsen goch, ffosydd wedi’u torri ag erfyn "
   "drwy’r graig, tyrau uchel a muriau llydan a thrwchus; enw Cymraeg y gaer yw Castell Goch yn Gwernvor, a noda’r golygydd "
   "fod Rhuthun fel petai’n golygu Rhudd-ddin, caer goch, a bod y castell yn sicr yn goch; Edward I a gododd y castell a’i "
   "roi yn 1281 gyda chantref Dyffryn Clwyd i Reginald de Grey, a dalodd wrogaeth amdano yng Nghaer yn 1301 i Edward o "
   "Gaernarfon, Tywysog Cymru ar y pryd; arhosodd gyda theulu Grey hyd Richard, Iarll Caint, a gollodd ei ffortiwn yn "
   "gamblo ac a’i gwerthodd i Harri VII; rhoddodd Elisabeth ef i Ambrose Dudley, Iarll Warwick; llosgwyd y dref gan Owain "
   "Glyndŵr ar 20 Medi 1400, gan ei synnu adeg y ffair; yn 1646 safodd y castell warchae o Chwefror hyd ganol Ebrill ac "
   "ildio, â digon o fwyd am ddeufis, i’r Cadfridog Mytton, a rhoddwyd hanner can punt i’w gaplan Mr Fogge am ddwyn y "
   "newydd; dymchwelwyd ef wedyn ar orchymyn y Tŷ; sefydlodd Dr Gabriel Goodman, Deon Westminster, brodor o Ruthun, ysbyty "
   "i ddeuddeg o dlodion ac ysgol rydd i Ruthun a Llanelidan, a bu’n noddwr i Camden; yn 1310 gwnaeth John, mab Reginald "
   "de Grey, yr eglwys yn golegol â saith offeiriad.",
   _AO + "toursinwales02penn")
_s("cb11-morris-ruthin", "Morris, Welsh Wars", "Morris, Welsh Wars",
   "The Welsh Wars of Edward I, pp. 155, 177–178 and Appendix, pp. 308–309: Ruthin in 1282 and 1294",
   "John E. Morris (Oxford: Clarendon Press, 1901); Internet Archive", "John E. Morris (Rhydychen: Clarendon Press, 1901); Internet Archive",
   "At the outbreak of war in 1282 Dafydd, besides Hawarden, already held Hope and Denbigh, and Ruthin and Dinas Brân had to "
   "be reconquered by the English, so they were then in his hands; in the first fortnight of September 1282 Reginald Grey "
   "occupied Ruthin on the upper Clwyd and Edward joined him there; Grey was granted, for three knights’ fees, the cantref "
   "of Dyffryn Clwyd, the upper part of the vale, including Ruthin; Appendix: in the court rolls of Grey’s lordship of "
   "Ruthin, on Whit Sunday 1294 Iorwerth ap Cynwrig, asked for a return of men for a levy to Gascony, cursed the "
   "constable’s beard and his head, said the constable would have to order him more than once before he would go to "
   "France, and swore that before mid-month the constable and all the English would hear such news that they would not "
   "wish to come into Wales again; when the rising of 1294 came, Madog ap Llywelyn appeared in person to rally the men of "
   "Ruthin.",
   "Pan ddechreuodd rhyfel 1282 roedd Dafydd, heblaw Penarlâg, eisoes yn dal yr Hob a Dinbych, a bu’n rhaid i’r Saeson "
   "ailennill Rhuthun a Dinas Brân, felly roeddent yn ei ddwylo ef; yn ystod pythefnos cyntaf Medi 1282 meddiannodd "
   "Reginald Grey Ruthun ar ran uchaf afon Clwyd ac ymunodd Edward ag ef yno; rhoddwyd i Grey, am wasanaeth tri marchog, "
   "gantref Dyffryn Clwyd, rhan uchaf y dyffryn, gan gynnwys Rhuthun; Atodiad: yn rholiau llys arglwyddiaeth Grey yn "
   "Rhuthun, ar Sul y Sulgwyn 1294, pan ofynnwyd iddo am restr o ddynion ar gyfer llu i Gasgwyn, melltithiodd Iorwerth ap "
   "Cynwrig farf a phen y cwnstabl, dweud y byddai’n rhaid i’r cwnstabl ei orchymyn fwy nag unwaith cyn yr âi i Ffrainc, a "
   "thyngu y clywai’r cwnstabl a’r Saeson oll, cyn canol y mis, y fath newyddion na fynnent ddod i Gymru byth eto; pan "
   "ddaeth gwrthryfel 1294, ymddangosodd Madog ap Llywelyn ei hun i alw gwŷr Rhuthun i’r gad.",
   _AO + "welshwarsofedwar00morr")
_s("cb11-phil-goodman", "Phillips, Civil War", "Phillips, Civil War",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 9–17 and 40: Wales under Elizabeth", *_PHIL1,
   "Under Elizabeth Welshmen who had their country’s advancement at heart were made bishops; Dr Gabriel Goodman, of Ruthin, "
   "was Dean of Westminster, and with Richard Davies, Nicholas Robinson and William Salesbury used his influence for his "
   "country, probably bringing about the Act of 1563 for translating the Bible into Welsh; the cloisters of Westminster gave "
   "a home to many Welsh students, and Dr Morgan was a guest there while overseeing the printing of the Bible; Camden owed "
   "more to Goodman for his Britannia than to anyone else; in 1595 Goodman founded and richly endowed a grammar school at "
   "Ruthin, his native town, under a charter from Elizabeth; on a fair day in Ruthin in the autumn of 1400 Owen Glyndwr "
   "struck the first blow, and when the King took Grey’s side ‘the hour which the bards had sung of had arrived’.",
   "Dan Elisabeth penodwyd yn esgobion Gymry a chanddynt les eu gwlad wrth galon; roedd Dr Gabriel Goodman, o Ruthun, yn "
   "Ddeon Westminster, a chyda Richard Davies, Nicholas Robinson a William Salesbury defnyddiodd ei ddylanwad dros ei wlad, "
   "gan sicrhau Deddf 1563 i gyfieithu’r Beibl i’r Gymraeg yn ôl pob tebyg; rhoddodd clystyrau Westminster gartref i lawer o "
   "fyfyrwyr o Gymru, a bu Dr Morgan yn westai yno tra oedd yn goruchwylio argraffu’r Beibl; roedd Camden yn ddyledus i "
   "Goodman am ei Britannia yn fwy nag i neb arall; yn 1595 sefydlodd Goodman ysgol ramadeg yn Rhuthun, ei dref enedigol, a’i "
   "gwaddoli’n hael, dan siarter gan Elisabeth; ar ddiwrnod ffair yn Rhuthun yn hydref 1400 trawodd Owain Glyndŵr yr ergyd "
   "gyntaf, a phan ochrodd y Brenin â Grey roedd yr awr y canodd y beirdd amdani wedi dod.",
   _AO + "memoirsofcivilwa01philiala")
_s("cb11-phil-ruthin", "Phillips, Civil War", "Phillips, Civil War",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 361–362, and vol. II, pp. 301–303 and 372: Ruthin Castle, 1646–1648", *_PHIL2,
   "In 1646 Ruthin Castle was the first of the North Wales garrisons to fall to Major-General Mytton, which ‘reflects no "
   "discredit on the Royalists who had charge of that fortress’; Mytton wrote to the Speaker on 8 April 1646 that ‘the "
   "reducing of this Castle of Ruthin hath cost me more time and ammunition than I expected’; with a mine almost ready to "
   "spring and batteries prepared for a demi-cannon and a culverin, it was agreed that day to be surrendered; there was "
   "provision in it for two months longer; he wanted it unspoiled as ‘the most convenient place for a garrison in all North "
   "Wales’; the articles were agreed with John Reynolds, deputy governor of the castle; in 1648 it was ordered that the "
   "castles of Ruthin and Rhuddlan be made untenable, the demolishing of Ruthin being given to Simon Thelwall of Plas-y-Ward "
   "and the governor of Denbigh.",
   "Yn 1646 Castell Rhuthun oedd y cyntaf o garsiynau’r Gogledd i syrthio i’r Uwchfrigadydd Mytton, nad yw’n ‘dwyn anfri ar "
   "y Brenhinwyr oedd yn gofalu am y gaer honno’; ysgrifennodd Mytton at y Llefarydd ar 8 Ebrill 1646 fod darostwng Castell "
   "Rhuthun wedi costio mwy o amser a ffrwydron iddo nag a ddisgwyliai; gyda chloddfa bron yn barod i’w thanio a batrïau’n "
   "barod i hanner canon a chylfarin, cytunwyd y diwrnod hwnnw i’w ildio; roedd ynddo fwyd am ddeufis arall; mynnai ei gael "
   "yn gyfan fel y lle hwylusaf i garsiwn yn holl Ogledd Cymru; cytunwyd yr amodau â John Reynolds, dirprwy lywodraethwr y "
   "castell; yn 1648 gorchmynnwyd gwneud castell Rhuthun a chastell Rhuddlan yn amhosibl eu dal, a rhoddwyd y gwaith o "
   "ddymchwel Rhuthun i Simon Thelwall o Blas-y-Ward a llywodraethwr Dinbych.",
   _AO + "memoirsofcivilwa02philiala")

# ---------- Picton ----------
_s("cb11-cadw-picton", "Cadw", "Cadw", "Picton Castle (listed building 6043, Grade I)", *_CADW,
   "In extensive private grounds overlooking the meeting of the two Cleddau rivers; the seat of the Wogan, Dwnn and "
   "Philipps families in a uniquely unbroken line, passing to Dwnn about 1420 and to Philipps about 1490 by marriage with "
   "heiresses; believed never to have been besieged until the Civil War; it replaced an earlier motte and bailey; thought "
   "to have been built by Sir John Wogan, Justiciar of Ireland 1295–1313, and probably standing in 1302, when he was called "
   "Dominus de Pyketon; of unusual design but planned on the concentric principle: a hall raised over an undercroft, with "
   "five main half-round turrets and two narrower bastions flanking a portcullised entrance on the east, and an outer "
   "curtain wall; Dineley drew it in 1684 and the Buck brothers engraved it in the 18th century; in 1697 Sir John Philipps, "
   "the 4th baronet, took down most of the outer curtain and made a raised causeway to a new entrance at hall level; the "
   "6th baronet remodelled the whole interior from about 1749, perhaps with James Gibbs, with the joiner James Rich, who "
   "planned the chapel in 1753, and the mason Henry Cheere, who made fireplaces, among them one with cherubs shearing and "
   "one with cherubs skating; Lord Milford replaced the west bastion with a four-storey Regency wing about 1801; in the "
   "late 1820s R. B. P. Philipps had Thomas Rowlands of Haverfordwest add Norman-style doorway and windows and a broad "
   "terrace; in 1960–63 the hall was re-roofed under Donald Insall; in the undercroft the slots of the old portcullis, "
   "cross-loops, two guard rooms and rib vaults survive; the library is a round room in the south-east bastion; listed "
   "Grade I as a castle in the defences of the earldom of Pembroke, with Georgian and Regency interiors of exceptionally "
   "high quality.",
   "Mewn tiroedd preifat helaeth uwchben y man lle mae dwy afon Cleddau’n cwrdd; cartref teuluoedd Wogan, Dwnn a Philipps "
   "mewn llinach ddi-dor unigryw, a aeth i deulu Dwnn tua 1420 ac i deulu Philipps tua 1490 drwy briodas ag aeresau; credir "
   "na fu dan warchae erioed cyn y Rhyfel Cartref; disodlodd fwnt a beili cynharach; credir mai Syr John Wogan, Ustus "
   "Iwerddon 1295–1313, a’i cododd, a’i fod yn sefyll yn 1302, pan alwyd ef yn Dominus de Pyketon; cynllun anarferol ond ar "
   "yr egwyddor gydganol: neuadd uwchben croglofft isaf, gyda phum tyred hanner crwn a dau dŵr culach o boptu mynedfa â dôr "
   "gwymp ar y dwyrain, a llenfur allanol; tynnodd Dineley ei lun yn 1684 ac ysgythrodd y brodyr Buck ef yn y 18fed ganrif; "
   "yn 1697 tynnodd Syr John Philipps, y 4ydd barwnig, y rhan fwyaf o’r llenfur allanol i lawr a gwneud sarn uchel at "
   "fynedfa newydd ar lefel y neuadd; ailwampiodd y 6ed barwnig y tu mewn i gyd o tua 1749, efallai gyda James Gibbs, gyda’r "
   "saer James Rich, a gynlluniodd y capel yn 1753, a’r saer maen Henry Cheere, a wnaeth leoedd tân, yn eu plith un â "
   "cherwbiaid yn cneifio ac un â cherwbiaid yn sglefrio; rhoddodd yr Arglwydd Milford adain Rhaglywiaeth bedwar llawr yn "
   "lle’r tŵr gorllewinol tua 1801; ddiwedd yr 1820au cafodd R. B. P. Philipps i Thomas Rowlands o Hwlffordd ychwanegu drws "
   "a ffenestri o arddull Normanaidd a theras llydan; yn 1960–63 cafodd y neuadd do newydd dan Donald Insall; yn y croglofft "
   "isaf erys rhigolau’r hen ddôr gwymp, tyllau saethu croes, dwy ystafell warchod a chladdgelloedd asennog; mae’r "
   "llyfrgell yn ystafell gron yn y tŵr de-ddwyreiniol; rhestredig Gradd I fel castell yn amddiffynfeydd iarllaeth Penfro, "
   "gyda thu mewn Sioraidd a Rhaglywiaeth o safon eithriadol o uchel.",
   _LB + "6043")
_s("cb11-fenton-picton", "Fenton, Pembrokeshire", "Fenton, Sir Benfro",
   "A Historical Tour through Pembrokeshire, pp. 277–285: Picton Castle",
   "Richard Fenton (London: Longman, Hurst, Rees, Orme, 1811); Internet Archive",
   "Richard Fenton (Llundain: Longman, Hurst, Rees, Orme, 1811); Internet Archive",
   "Fenton came up the eastern Cleddau and walked through the woods to Picton; from the east only can the moat be traced; "
   "he called it ‘a castle (and I believe a solitary instance) never forfeited, never deserted, never vacant, that never "
   "knew a melancholy blank in its want of a master, from whose walls hospitality was never exiled’; dated it to the "
   "followers of Arnulf de Montgomery in the time of William Rufus; named among its lords Sir John Wogan, Chief Justice of "
   "Ireland, Sir Henry Dwnn, ‘who fell fighting for his country’, and Sir John Philipps, ‘that great and good man’; the "
   "castle was an oblong flanked by large bastions, with two smaller bastions at the east end between which was the grand "
   "portcullised entrance, moated round and approached by a drawbridge; about ten years before, Lord Milford had added two "
   "magnificent rooms at the west end; the hall, a cube paved with black and white marble, with a gallery and organ at the "
   "east end and beyond it a chapel wainscotted with mahogany; a portrait of Sir Robert Walpole; a library in the middle "
   "south bastion and a breakfast room above it with windows nine feet deep through the walls; vast gardens and hot houses; "
   "a walk through the hanging wood above the estuary with a hermitage; an old encampment called Castle Lake; a belvedere; "
   "the castle was garrisoned for the King by Sir Richard Philipps, second baronet, and surrendered when a parliamentary "
   "trooper snatched the infant Erasmus Philipps from his nurse’s arms at a nursery window and threatened his life; Fenton "
   "traced the story that the governor was dragged out by the ears only to lines of Hudibras, and thought it a party slur; "
   "Lord Milford was eighth in descent from Sir Thomas Philipps of Cilsant, who had Picton in right of his wife Jane, "
   "daughter of Sir Henry Dwnn, whose line went back through the Wogans to Sir William de Picton; the family descended from "
   "Cadifor Fawr, lord of Blaen Cuch and later of Cilsant; Sir Aaron ap Rhys ap Bledri served under Richard I in the Holy "
   "Land; an old seal with the lion rampant of the Philippses of Cilsant was found near the castle.",
   "Daeth Fenton i fyny afon Cleddau ddwyreiniol a cherdded drwy’r coed i Bictwn; o’r dwyrain yn unig y gellir olrhain y "
   "ffos; galwodd ef yn gastell (ac efallai’r unig un) na chafodd ei fforffedu, na’i adael, na’i adael yn wag erioed, na "
   "fu erioed heb arglwydd, ac na alltudiwyd lletygarwch o’i furiau; dyddiodd ef i ddilynwyr Arnulf de Montgomery yn amser "
   "Wiliam Rufus; enwodd ymysg ei arglwyddi Syr John Wogan, Prif Ustus Iwerddon, Syr Harri Dwnn, a syrthiodd yn ymladd dros "
   "ei wlad, a Syr John Philipps, ‘y gŵr mawr a da hwnnw’; roedd y castell yn hirgul â thyrau mawr ar ei ochrau, a dau dŵr "
   "llai ar y pen dwyreiniol, rhyngddynt y fynedfa fawr â dôr gwymp, gyda ffos o’i gwmpas a phont godi ato; tua deng "
   "mlynedd cynt roedd yr Arglwydd Milford wedi ychwanegu dwy ystafell odidog ar y pen gorllewinol; y neuadd, ciwb â llawr o "
   "farmor du a gwyn, ag oriel ac organ ar y pen dwyreiniol a chapel wedi’i banelu â mahogani y tu hwnt iddi; portread o "
   "Syr Robert Walpole; llyfrgell yn y tŵr deheuol canol ac ystafell frecwast uwch ei phen â ffenestri naw troedfedd o "
   "ddyfnder drwy’r muriau; gerddi a thai gwydr helaeth; llwybr drwy’r goedwig uwchben yr aber, â meudwyfa; hen wersyll o’r "
   "enw Castle Lake; tŵr gwylio; daliwyd y castell dros y Brenin gan Syr Richard Philipps, yr ail farwnig, ac fe’i ildiwyd "
   "pan gipiodd marchog o’r Senedd y baban Erasmus Philipps o freichiau’i forwyn wrth ffenestr y feithrinfa a bygwth ei "
   "fywyd; olrheiniodd Fenton y stori i’r llywodraethwr gael ei lusgo allan gerfydd ei glustiau i linellau Hudibras yn "
   "unig, a’i chyfrif yn enllib plaid; roedd yr Arglwydd Milford yn wythfed o ddisgynyddion Syr Thomas Philipps o Gilsant, "
   "a gafodd Bictwn drwy ei wraig Siân, merch Syr Harri Dwnn, yr âi ei llinach yn ôl drwy deulu Wogan at Syr William de "
   "Picton; disgynnai’r teulu o Gadifor Fawr, arglwydd Blaen Cuch ac wedyn Cilsant; gwasanaethodd Syr Aaron ap Rhys ap "
   "Bledri dan Richard I yn y Wlad Sanctaidd; cafwyd hen sêl â llew rampant teulu Philipps Cilsant ger y castell.",
   _AO + "b22013179")
_s("cb11-lewis-slebech", "Lewis, Topographical Dictionary", "Lewis, Geiriadur Topograffyddol",
   "A Topographical Dictionary of Wales: Slebech",
   "Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online",
   "Picton Castle, the seat of Lord Milford, in the parish of Slebech on the northern bank of the Eastern Cleddau, a noble "
   "and spacious building that still keeps much of the character of a fortress; built by William de Picton, a follower of "
   "Arnulf de Montgomery, and ‘inhabited without intermission since that remote period’; in the war of Charles I it was "
   "‘gallantly defended by Sir Richard Philipps for the king’ and escaped destruction; the estate came by marriage with a "
   "descendant of the Wogans to Sir Thomas Philipps of Cilsant, father of John, the first baronet; R. B. P. Philipps was "
   "made a baronet in 1828 and Lord Milford in 1847; the park lies partly in Boulston parish.",
   "Castell Pictwn, cartref yr Arglwydd Milford, ym mhlwyf Slebets ar lan ogleddol Cleddau Ddu, adeilad urddasol ac eang "
   "sy’n cadw llawer o gymeriad caer; fe’i codwyd gan William de Picton, un o ddilynwyr Arnulf de Montgomery, a bu pobl yn "
   "byw ynddo’n ddi-dor ers y cyfnod pell hwnnw; yn rhyfel Siarl I fe’i hamddiffynnwyd yn ddewr gan Syr Richard Philipps "
   "dros y brenin a dihangodd rhag ei ddinistrio; daeth yr ystad drwy briodas â disgynnydd i deulu Wogan i Syr Thomas "
   "Philipps o Gilsant, tad John, y barwnig cyntaf; gwnaed R. B. P. Philipps yn farwnig yn 1828 ac yn Arglwydd Milford yn "
   "1847; mae’r parc yn rhannol ym mhlwyf Boulston.",
   "https://www.british-history.ac.uk/topographical-dict/wales/pp368-374")
_s("cb11-phil-picton", "Phillips, Civil War", "Phillips, Civil War",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 292–293 and 335–336: Picton Castle, 1645", *_PHIL1,
   "After routing Laugharne’s forces before Newcastle Emlyn on 23 April 1645, Gerard marched next day to Haverfordwest, "
   "which the Parliamentarians left on his approach, and crossed the water to Picton Castle, the seat of Sir Richard "
   "Philipps, then garrisoned for the Parliament, Sir Richard being one of the few in the county inclined to it; it was a "
   "great stronghold, and its defenders refused to yield and defended it bravely, but it was stormed and taken before "
   "midnight, the Royalists losing nine soldiers, with one officer, a Colonel Butler, wounded; three barrels of powder, "
   "about 150 arms, twelve trunks of plate and a large sum of money were taken, and the baronet’s son and two daughters "
   "made prisoners; later in 1645 only Carew, Manorbier and Picton were left to the Royalists in Pembrokeshire; Picton was "
   "not so easily won, its garrison was stronger, and after a siege of nearly three weeks it was yielded to Laugharne on 20 "
   "September 1645, clearing the whole county; Parliament voted Laugharne £2,000 and the Slebech estate, and ordered "
   "thanksgiving in all the London churches.",
   "Wedi trechu lluoedd Laugharne o flaen Castellnewydd Emlyn ar 23 Ebrill 1645, gorymdeithiodd Gerard drannoeth i Hwlffordd, "
   "a adawyd gan y Seneddwyr wrth iddo nesáu, a chroesi’r dŵr i Gastell Pictwn, cartref Syr Richard Philipps, a oedd â "
   "garsiwn dros y Senedd ar y pryd, Syr Richard yn un o’r ychydig yn y sir a ogwyddai ati; roedd yn amddiffynfa fawr, a "
   "gwrthododd ei amddiffynwyr ildio a’i amddiffyn yn ddewr, ond fe’i cymerwyd drwy ymosodiad cyn hanner nos, a’r "
   "Brenhinwyr yn colli naw milwr, ac un swyddog, Cyrnol Butler, wedi’i glwyfo; cymerwyd tair casgen o bowdr, tua 150 o "
   "arfau, deuddeg cist o lestri arian a swm mawr o arian, a gwnaed mab a dwy ferch y barwnig yn garcharorion; yn "
   "ddiweddarach yn 1645 dim ond Caeriw, Maenorbŷr a Phictwn oedd gan y Brenhinwyr yn Sir Benfro; nid mor hawdd yr enillwyd "
   "Pictwn, roedd ei garsiwn yn gryfach, ac wedi gwarchae o bron dair wythnos fe’i hildiwyd i Laugharne ar 20 Medi 1645, gan "
   "glirio’r sir gyfan; pleidleisiodd y Senedd £2,000 a stad Slebets i Laugharne, a gorchymyn diolchgarwch yn holl eglwysi "
   "Llundain.",
   _AO + "memoirsofcivilwa01philiala")

# ---------- Ruperra ----------
_s("cb11-cadw-ruperra", "Cadw", "Cadw", "Ruperra Castle (listed building 14069, Grade II*)", *_CADW,
   "About 1½ miles east of Rudry church, on high ground above the Rhymney valley; built about 1626 by Sir Thomas Morgan, "
   "steward to the Earl of Pembroke, the latest example of the Elizabethan and Jacobean court taste for castellated "
   "mansions; its square plan with towers at the angles broadly like Wollaton Hall (about 1580) and Lulworth Castle (about "
   "1608); Charles I stayed there in 1645 after the battle of Naseby, when it was called one of the few houses fit for a "
   "king; brick used widely, one of the earliest such uses in Glamorgan; sold in the early 18th century to the Morgans of "
   "Machen and Tredegar; from 1782 Tredegar House was the main home and Ruperra was lived in by the heir; badly damaged by "
   "fire in 1785 and remodelled by Thomas Hardwick, who replaced the gablets with embattled parapets; lived in until the "
   "early 20th century; porches added after 1909 by Commander Courtenay Morgan; by the 1920s used only now and then; troops "
   "billeted there after Dunkirk in 1941, and the house gutted by fire in December 1941, abandoned since; a three-storey "
   "house, roughly square, with five-bay fronts between round corner towers; the south porch of Bath stone with a round-"
   "headed doorway between shell-headed niches, the arms of the Earls of Pembroke and of the Morgans, and royal arms, "
   "probably of Charles I; stepped mullioned windows; the hall on the first floor east of the porch; a kitchen on the north "
   "side; the south-east tower partly fell in 1982; ‘one of the most important Renaissance houses in South Wales’; "
   "scheduled monument GM379.",
   "Tua milltir a hanner i’r dwyrain o eglwys Rhydri, ar dir uchel uwchben dyffryn Rhymni; fe’i codwyd tua 1626 gan Syr "
   "Thomas Morgan, stiward Iarll Penfro, yr enghraifft olaf o chwaeth llys Elisabeth a Iago am blastai ar lun cestyll; ei "
   "gynllun sgwâr a thyrau ar y conglau yn debyg ar y cyfan i Wollaton Hall (tua 1580) a Chastell Lulworth (tua 1608); "
   "arhosodd Siarl I yno yn 1645 wedi brwydr Naseby, pan alwyd ef yn un o’r ychydig dai addas i frenin; defnyddiwyd brics yn "
   "helaeth, un o’r defnyddiau cynharaf felly ym Morgannwg; fe’i gwerthwyd ddechrau’r 18fed ganrif i deulu Morgan Machen a "
   "Thredegyr; o 1782 Tŷ Tredegar oedd y prif gartref a’r etifedd oedd yn byw yn Rhiwperra; difrodwyd yn ddrwg gan dân yn "
   "1785 a’i ailwampio gan Thomas Hardwick, a roddodd fylchfuriau yn lle’r talcenni bach; bu pobl yn byw ynddo hyd ddechrau’r "
   "20fed ganrif; ychwanegwyd cynteddau wedi 1909 gan y Comander Courtenay Morgan; erbyn yr 1920au dim ond yn achlysurol y’i "
   "defnyddid; lletywyd milwyr yno wedi Dunkirk yn 1941, a llosgwyd y tŷ’n gragen ym mis Rhagfyr 1941, ac mae’n wag ers "
   "hynny; tŷ tri llawr, sgwâr fwy neu lai, â ffryntiau pum bae rhwng tyrau crwn ar y conglau; y cyntedd deheuol o garreg "
   "Caerfaddon â drws bwa crwn rhwng cilfachau cragen, arfau Ieirll Penfro a theulu Morgan, ac arfau brenhinol, rhai Siarl "
   "I yn ôl pob tebyg; ffenestri myliynog grisiog; y neuadd ar y llawr cyntaf i’r dwyrain o’r cyntedd; cegin ar yr ochr "
   "ogleddol; syrthiodd rhan o’r tŵr de-ddwyreiniol yn 1982; un o dai Dadeni pwysicaf De Cymru; heneb gofrestredig GM379.",
   _LB + "14069")
_s("cb11-phil-ruperra", "Phillips, Civil War", "Phillips, Civil War",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 302–305, and vol. II, p. 259: the King in Glamorgan, July 1645", *_PHIL1,
   "After Naseby the King tried to raise men in South Wales; the people would serve him no longer under Gerard, whose "
   "Cavaliers had levied contributions heartlessly; the posse of Glamorgan, 4,000 strong, came together to state their "
   "grievances, backed by leading gentlemen such as Sir John Awbrey of Llantrithyd and Colonel Prichard of Llancaiach; the "
   "King was at Ruperra, a guest of Sir Philip Morgan, from 25 to 29 July 1645; on Tuesday the 29th he went to Cardiff and "
   "dined at the castle, and in the afternoon to the gathering of the countrymen at St Fagans, where the gentry were on "
   "horseback and the people drawn up in battle array; they demanded that the governor at Cardiff be removed and a Welshman "
   "put in his place, that they choose their own officers, that the Papists be removed and Gerard’s arrears remitted; one "
   "man, bolder than the rest, stepped forward and told the King they did not trust his promises, citing the warrant of "
   "£800 a month that Gerard had doubled within a week; the King went back to Cardiff that night; the diary printed in "
   "vol. II (the Iter Carolinum and Symonds) has, for Sunday 27 July 1645, ‘His Matie lay at Ruperrie, a faire seate of "
   "Mr. Morgan’, and that day the castle of Abergavenny burnt; on 24 July the gentlemen of Wales had earnestly persuaded "
   "the King to stay.",
   "Wedi Naseby ceisiodd y Brenin godi gwŷr yn Ne Cymru; ni fynnai’r bobl ei wasanaethu mwyach dan Gerard, y codasai ei "
   "Gafalïriaid drethi’n ddidrugaredd; daeth llu Morgannwg, 4,000 o gryfder, ynghyd i ddatgan eu cwynion, gyda chefnogaeth "
   "boneddigion blaenllaw fel Syr John Awbrey o Lantriddyd a’r Cyrnol Prichard o Lancaeach; bu’r Brenin yn Rhiwperra, yn "
   "westai i Syr Philip Morgan, o 25 hyd 29 Gorffennaf 1645; ddydd Mawrth y 29ain aeth i Gaerdydd a chiniawa yn y castell, "
   "ac yn y prynhawn i gynulliad gwŷr y wlad yn Sain Ffagan, lle’r oedd y boneddigion ar gefn eu ceffylau a’r bobl wedi’u "
   "trefnu fel byddin; mynnent symud llywodraethwr Caerdydd a rhoi Cymro yn ei le, cael dewis eu swyddogion eu hunain, "
   "symud y Pabyddion a dileu ôl-ddyledion Gerard; camodd un dyn, mentrusach na’r lleill, ymlaen a dweud wrth y Brenin nad "
   "oeddent yn ymddiried yn ei addewidion, gan nodi’r warant o £800 y mis a ddyblodd Gerard o fewn wythnos; aeth y Brenin "
   "yn ôl i Gaerdydd y noson honno; mae’r dyddiadur a argraffwyd yng nghyfrol II yn dweud, am ddydd Sul 27 Gorffennaf 1645, "
   "i’w Fawrhydi aros yn Rhiwperra, ‘a faire seate of Mr. Morgan’, ac i gastell y Fenni losgi’r diwrnod hwnnw; ar 24 "
   "Gorffennaf roedd boneddigion Cymru wedi erfyn yn daer ar y Brenin i aros.",
   _AO + "memoirsofcivilwa01philiala")
_s("cb11-coxe-ruperra", "Coxe, Monmouthshire", "Coxe, Sir Fynwy",
   "An Historical Tour in Monmouthshire, pp. 59–60, 68–70 and 73: Ruperra and the Morgans",
   "William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive", "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive",
   "From the hillfort of Pen y Park Newydd Coxe saw, to the north-west, ‘the castellated mansion and rich groves of "
   "Ruperra, connected with the chain of hills in Glamorganshire’; in Machen church, burial place of the Morgans of Machen, "
   "Tredegar and Ruperra, a tablet to John Morgan of Ruperra, son of Thomas Morgan of Machen and Tredegar, a London merchant "
   "who made a large fortune, bought Ruperra, retired there and died in 1715, leaving it to his nephew John, lord lieutenant "
   "of Monmouthshire and Brecknockshire and member for Monmouthshire, who died in 1719 aged 50; and to his son Sir William "
   "Morgan, born 1701, made a Knight of the Bath in 1725, who married Lady Rachel Cavendish and died in 1731, ‘Humane, "
   "courteous, and benevolent’; Coxe made a circuit by Ruperra house on his way from Caerphilly; Tredegar passed by the will "
   "of John Morgan to his sister Jane and her husband Sir Charles Gould, now Morgan, with an entail on their son Charles "
   "Morgan of Ruperra; Mr Edward Jones rented mines of lead, calamine and coal in Machen hill under Mr Morgan of Ruperra.",
   "O fryngaer Pen y Parc Newydd gwelodd Coxe, i’r gogledd-orllewin, blasty castellog a llwyni cyfoethog Rhiwperra, yn "
   "gysylltiedig â chadwyn bryniau Morgannwg; yn eglwys Machen, man claddu teulu Morgan Machen, Tredegyr a Rhiwperra, mae "
   "llechen i John Morgan o Riwperra, mab Thomas Morgan o Fachen a Thredegyr, masnachwr yn Llundain a wnaeth ffortiwn fawr, "
   "a brynodd Riwperra, ymddeol yno a marw yn 1715, gan ei adael i’w nai John, arglwydd raglaw Sir Fynwy a Sir Frycheiniog "
   "ac aelod seneddol Sir Fynwy, a fu farw yn 1719 yn 50 oed; ac i’w fab Syr William Morgan, a anwyd yn 1701, a wnaed yn "
   "Farchog y Baddon yn 1725, a briododd yr Arglwyddes Rachel Cavendish ac a fu farw yn 1731, yn ddyngarol, cwrtais a "
   "charedig; aeth Coxe heibio i dŷ Rhiwperra ar ei ffordd o Gaerffili; aeth Tredegyr drwy ewyllys John Morgan i’w chwaer "
   "Jane a’i gŵr Syr Charles Gould, Morgan bellach, ag olyniaeth i’w mab Charles Morgan o Riwperra; rhentai Mr Edward Jones "
   "gloddfeydd plwm, calamin a glo ym mynydd Machen dan Mr Morgan o Riwperra.",
   _AO + "historicaltourin00coxe")


LONG["sycharth"] = dict(
    en=[
        "Sycharth, in the quiet valley of the Cynllaith near Llansilin, was the chief court of Owain Glyndŵr and most probably the place where he was born. Today only a grassy mound and its banks are left in a meadow by the brook. Yet no home of any Welsh prince is better known, because one of the great poets of the age wrote a poem about it, room by room, and that poem has outlived the fire that destroyed the court.[[cite:g75-nation-sycharth,g72-castlewales-sycharth,g46-dwb-iolo]]",
        "|| Lord | Owain Glyndŵr, lord of Glyndyfrdwy and Cynllaith Owain[[cite:g50-dwb-glyndwr-line]]",
        "|| Praised by | Iolo Goch, in his cywydd to Sycharth[[cite:g1a-dwb-iolo-goch]]",
        "|| The mound | About 50 metres across and 10.6 metres high[[cite:ct-coflein-sycharth]]",
        "|| Burned | May 1403, by Prince Henry, the future Henry V[[cite:g19-bradley-1403,g75-nation-sycharth]]",
        "|| Dug | 1962–63, by Douglas Hague and C. Warhurst[[cite:ct-hague-1966]]",
        "## A Court Behind the First Ridge",
        "Sycharth lies in the south-east corner of north Wales, a bare half-mile from the border with England. Beyond the farm rise the earthworks of the motte and bailey where Owain kept his court.[[cite:g72-castlewales-sycharth,ct-coflein-sycharth]] The historian A. G. Bradley, whose life of Owain appeared in 1901, found the valley tucked away behind the first ridge of hills that rises above Oswestry, with Offa’s Dyke running along the top of its eastern side. Few strangers came that way, he wrote, but now and then an antiquary, to see the flat-topped mound in the meadow between a wooded hill and the Cynllaith brook.[[cite:t3pb-brad-sycharth]]",
        "For a long time even the place was forgotten by writers from outside. Many of them, Thomas Pennant among them, moved the name of Owain’s chief house to the banks of the Dee, and Samuel Lewis had to set the record straight in 1849: Sycharth stood here in the Cynllaith valley, and Owain lived here before he moved to Glyndyfrdwy.[[cite:t3pb-brad-henry1403,f25b-lewis-llansilin]]",
        "## The Lords of Cynllaith",
        "Owain came from the royal line of Powys. His father, Gruffudd Fychan II, was lord of Glyndyfrdwy and of Cynllaith Owain in northern Powys, lands once held whole by Gruffudd Maelor II, and the line came down from Madog ap Maredudd, the last king of all Powys.[[cite:g50-dwb-glyndwr-line]] Through his mother Helen, Owain was heir to the senior line of the royal house of Deheubarth as well, so in him the blood of two Welsh kingdoms met.[[cite:gl-owain-dwb]]",
        "He held two estates close together, with little but the deep vale of the Ceiriog between them. Glyndyfrdwy, on the Dee, was the larger property; Sycharth, running north and south with the waters of the Cynllaith, was the finer house.[[cite:t3pb-brad-sycharth]] Owain studied law at the Inns of Court in London and served as a soldier, and he rode in the Scottish expedition of 1385.[[cite:gl-owain-dwb]] He married Marged, a daughter of Sir David Hanmer, a judge of the King’s Bench, and their sons Gruffudd and Maredudd would one day fight beside him.[[cite:t3pb-brad-sycharth,g19-bradley-sycharth]]",
        "## Iolo Goch, the Poet of the Court",
        "The poet who made Sycharth famous was Iolo Goch, a man of the Vale of Clwyd. His family’s land had been at Lleweni near Denbigh, and he was later called Iolo Goch of Llechryd. He was most likely trained as a chorister at St Asaph, and his earliest poems date from the 1340s.[[cite:g46-dwb-iolo]] His patrons were the great men of Wales: two bishops of St Asaph, the Penmynydd family in Anglesey, Sir Hywel y Fwyall, constable of Criccieth, and Owain Glyndŵr.[[cite:g46-dwb-iolo,f25b-dwb-iolo]]",
        "Iolo was one of the first poets to use the cywydd, and he made it the measure for praise poetry, carrying on the work of the Poets of the Princes.[[cite:f25b-dwb-iolo,g1a-dwb-iolo-goch]] He wrote three cywyddau to Owain, and one of them is the poem on his court at Sycharth. A settled and well-ordered Wales was the ideal in his work, and he painted it twice: in Owain’s court, and in his poem to the ploughman.[[cite:g1a-dwb-iolo-goch,f25b-dwb-iolo]]",
        "## The Poem of Sycharth",
        "The poem opens with a promise. Iolo has twice pledged his word to come, and now he keeps it gladly, for there is no court like it under the sky. As a boy George Borrow made an English verse translation of the whole poem, and I quote his words here beside Iolo’s own.[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "> Twice have I pledg’d my word to thee / To come thy noble face to see | Iolo Goch, translated by George Borrow[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "Then he takes the listener round the court, as if walking through the gate. First comes the water. The court stands inside a moat, and a bridge leads over it to a single gateway, wide enough, says the Cymraeg, for a hundred loads to pass.[[cite:cw-sycharth-ws,ct-williams-pba]]",
        "> ’Tis water girdled wide about; / It shows a wide and stately door / Reached by a bridge the water o’er | Iolo Goch, translated by George Borrow[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "Inside, the buildings are joined by timber couples, each pair of beams locked into the next, so that the whole frame holds together like a knot. Iolo compares the work to the cloister of Westminster and to the bell tower of St Patrick’s, and calls it the fairest timber court in the kingdom.[[cite:ct-williams-pba,cw-sycharth-ws]] Gruffydd Aled Williams, who has read the poem line by line beside the archaeology, shows how closely Iolo describes a real building.[[cite:ct-williams-pba]]",
        "> There dwells the chief we all extol / In timber house on lightsome knoll; / Upon four wooden columns proud / Mounteth his mansion to the cloud | Iolo Goch, translated by George Borrow[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "On top of each of the four great posts was a loft, and in those lofts the visiting poets slept. The house had a tiled roof, which Williams thinks was most likely of slate, and chimneys to carry the smoke away.[[cite:cb11-borrow-ode,ct-williams-pba,ct-gatehouse-sycharth]]",
        "> Tiled is the roof, on each house-top / Rise smoke-ejecting chimneys up. / All of one form there are nine halls / Each with nine wardrobes in its walls | Iolo Goch, translated by George Borrow[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "## A Whole World Round the Court",
        "Sycharth was more than a house. Iolo tells of a church in the shape of a cross, chapels with glass windows, an orchard and a vineyard, a park where fallow deer fed without fear, a rabbit warren, fine horses, meadows of clover and hay, and cornfields within trim hedges.[[cite:cb11-borrow-ode,g19-bradley-sycharth]] The national record of the site lists the same things around the mound: the mill, the fishponds, the warren and the deer park of the poem.[[cite:ct-coflein-sycharth]]",
        "> A mill a rushing brook upon, / And pigeon tower fram’d of stone; / A fish-pond deep and dark to see | Iolo Goch, translated by George Borrow[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "The fishpond was full of pike, and Bradley adds that it held gwyniaid brought from Bala Lake. Herons and peacocks walked about the grounds.[[cite:t3pb-brad-sycharth,cb11-borrow-ode]] The table was famous. The ale came from Shrewsbury, there was whisky and bragget, white bread and wine, and a cook who was always busy.[[cite:cb11-borrow-ode,cw-sycharth-ws]] The bards were always welcome. ‘His mansion is the minstrels’ home’, in Borrow’s words, and you would find them there whenever you came.[[cite:cb11-borrow-ode]]",
        "## The Best of Wives",
        "At the heart of the court was Owain’s family. Iolo praised Marged as the best of wives, a lady of knightly stock, dignified, kind and generous, and he welcomed the children as they came to greet him.[[cite:cb11-borrow-ode,g19-bradley-sycharth]]",
        "> His bairns approach me, pair by pair, / O what a nest of princes fair! | Iolo Goch, translated by George Borrow[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "The poem ends with the welcome for which Sycharth was known. The hospitality was so open, Bradley wrote, that the porter had nothing to do.[[cite:g19-bradley-sycharth]] No door was locked and no one went without.",
        "> Here difficult it is to catch / A sight of either bolt or latch; / … / And ne’er shall thirst or hunger rude / In Sycharth venture to intrude. | Iolo Goch, translated by George Borrow[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "## The Mound and the Digging",
        "What is left today is the mound on which the house stood. It is a ditched motte about 50 metres across and 10.6 metres high, with a flat top about 26 metres across. To the south-west lies a crescent-shaped bailey about 64 metres by 32, where the great hall and the other buildings of the court would have stood.[[cite:ct-coflein-sycharth,ct-hague-1966]] A survey of the ground in 2009 found a second enclosure to the north.[[cite:ct-gatehouse-sycharth]]",
        "In 1962 and 1963 Douglas Hague and C. Warhurst dug on the top of the mound. They found the remains of two timber-framed buildings, oak burnt in the fire of 1403, and blue roofing slates, just as the poem would lead us to expect.[[cite:ct-hague-1966]] Hague then drew his own picture of how the court may have looked.[[cite:ct-hague-drawing]] Earlier still, in the 1890s, when the moat was drained, a great oak beam with a mortice cut in it came to light. Part of it is now kept by Amgueddfa Cymru, and it may come from the bridge over the moat that Iolo described.[[cite:ct-museum-timber]]",
        "## Taken on Paper, 1400",
        "In September 1400 Owain was proclaimed Prince of Wales at Glyndyfrdwy, and the great rising began with his attack on Ruthin.[[cite:b3h-ogs-1400]] When Henry IV came back from his march through north Wales that autumn, he declared Owain’s estates forfeit and gave them to his half-brother John Beaufort, Earl of Somerset.[[cite:b3h-ogs-1400,t3pb-brad-1400]] Bradley added that the king little thought how many years would pass before an English lord could venture to take possession of Sycharth or Glyndyfrdwy.[[cite:t3pb-brad-1400]]",
        "## The Prince’s Letter, May 1403",
        "The best witness to the court’s last days is the letter of the man who burned it. Prince Henry wrote it in French, dated at Shrewsbury on 15 May, and Bradley thought 1403 the likeliest year.[[cite:t3pb-brad-henry1403,g19-bradley-1403]] The prince had heard that Owain had gathered his forces in great numbers and would fight if the English stood against him, so he marched to the house he called ‘Saghern’, Owain’s principal mansion, expecting to find him there. He found nobody, and he burned the house and the homes of Owain’s tenants around it.[[cite:t3pb-brad-henry1403]]",
        "Sycharth came first because it lay right in the prince’s path, on the direct road from Shrewsbury up the valleys of the Vyrnwy and the Tanat and then up the Cynllaith brook.[[cite:t3pb-brad-henry1403]] From there he went on to Glyndyfrdwy and burned a fine lodge in Owain’s park, then laid waste the commote of Edeirnion and went on into Powys. There was no fodder for horses in Wales, so his men carried oats with them.[[cite:t3pb-brad-henry1403,g19-bradley-1403]]",
        "Owain was not there to see it, and he did not stop. That same year Llandovery was taken and Llandeilo burned, and Owain marched down the Tywi valley and took Carmarthen.[[cite:g19-bradley-1403]] He held to his cause for the rest of his life, and never asked for a pardon or accepted one.[[cite:g20-bradley-last]]",
        "## After the Fire",
        "The fire reached the parish church too. The church of St Silin at Llansilin, close to Sycharth, was in origin a clas church, the head of the deanery of Cynllaith, and it is thought to have been ruined in the early fifteenth century, at the same time as Sycharth. It was rebuilt about 1500 with two naves side by side.[[cite:g72-cadw-llansilin]] The poet Huw Morys, the Nightingale of Ceiriog, lived in the parish from about 1647 and lies on the south side of that church.[[cite:g72-dwb-huwmorys]]",
        "A few years after Owain’s death, Parliament, softening towards his memory, passed a law that let his heirs keep or win back part of his lands, and under it his daughter Alice Scudamore tried to recover Glyndyfrdwy and Sycharth.[[cite:cc-bradley-alice,t3pb-brad-1400]] The name of Owain clung to the land. The manor was still called Cynllaith Owain, and Lewis wrote that its court had been held in the parlour of the house at Sycharth until towards the end of the eighteenth century. Above the house, he noted, were the remains of a keep with a high mound and a deep ditch, and around it had been a park with fishponds and deer, as the poet described.[[cite:f25b-lewis-llansilin]]",
        "## The Walker Who Sang on the Mound",
        "George Borrow came this way on foot, as he tells in Wild Wales. Walking over from Llangedwyn, he met a man in a waggoner’s frock who pointed down the vale to a cluster of houses beside a strange-looking mound and said, ‘That is Sycharth.’[[cite:t3pb-borrow-sycharth]] In a neat cottage by the bridge David Robert and his wife Gwen rose to greet him, she in the old Welsh dress of round hat and long blue woollen gown. ‘Croesaw, dyn dieithr,’ she said: welcome, stranger.[[cite:t3pb-borrow-sycharth]]",
        "David Robert led him up the mound. Borrow found two ditches round the hill, one above the other, each about six feet deep, with large red bricks still to be seen in their sides. The stream from the wooded hill of Llwyn Sycharth, he wrote, now turned the wheel of a factory, as once it had turned the wheel of Owain’s mill and filled his moats.[[cite:t3pb-borrow-sycharth]] His guide would take no money for his trouble.",
        "Then, alone on the brow of the hill, with his face to the east, Borrow chanted the whole of the translation he had made as a boy of Iolo’s ode, to call back Owain and the times that were past.[[cite:cb11-borrow-ode]] When he went back to the cottage, the man asked him whether he had brought back Owen Glendower. ‘Not only him,’ said Borrow, ‘but his house, family, and all relating to him.’[[cite:cb11-borrow-ode]]",
        "## Sycharth Today",
        "The mound and its banks, south of Llansilin, are a scheduled monument in private hands, and visitors come by agreement with the Llangedwyn Estate.[[cite:g75-nation-sycharth]] In 2023 a petition of more than 10,000 names asked the Welsh Government to buy Sycharth for the nation, and it was debated in the Senedd that September.[[cite:g75-nation-sycharth]]",
        "The timber halls are gone, and the fishpond and the vineyard with them. But anyone who stands on the mound with Iolo’s poem in hand can still find the moat, the brook that turned the mill and the green hill where the house stood, and can picture the court where the gate was never locked, the poets slept in the lofts, and Owain Glyndŵr lived with his family before he raised the red dragon of Wales.",
        "## More to Read",
        "-> court-sycharth.html | Walk through Sycharth in 3D",
        "-> place-glyndyfrdwy.html | Glyndyfrdwy, Owain’s other court",
        "-> court-glyndyfrdwy.html | Glyndyfrdwy, Owain’s other court, in 3D",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "-> person-iolo-goch.html | Iolo Goch, the poet of Sycharth",
        "-> person-catrin-glyndwr.html | Catrin, Owain’s daughter",
        "-> event-glyndwrs-rising.html | The rising of Owain Glyndŵr",
        "-> battle-ruthin.html | Ruthin, 18 September 1400: the first blow",
        "-> story-glyndwr.html | The story of Owain Glyndŵr",
        "-> ride-glyndwr.html | Ride with Glyndŵr, 1400",
        "-> place-mathrafal.html | Mathrafal, the court of the kings of Powys",
    ],
    cy=[
        "Sycharth, yn nyffryn tawel Cynllaith ger Llansilin, oedd prif lys Owain Glyndŵr, a’r man lle ganed ef yn fwy na thebyg. Heddiw dim ond twmpath glaswelltog a’i gloddiau sydd ar ôl mewn dôl wrth y nant. Eto nid oes cartref yr un tywysog Cymreig yn fwy adnabyddus, oherwydd i un o feirdd mawr yr oes ganu cerdd iddo, ystafell wrth ystafell, a’r gerdd honno wedi goroesi’r tân a ddinistriodd y llys.[[cite:g75-nation-sycharth,g72-castlewales-sycharth,g46-dwb-iolo]]",
        "|| Arglwydd | Owain Glyndŵr, arglwydd Glyndyfrdwy a Chynllaith Owain[[cite:g50-dwb-glyndwr-line]]",
        "|| Ei foli gan | Iolo Goch, yn ei gywydd i Sycharth[[cite:g1a-dwb-iolo-goch]]",
        "|| Y domen | Tua 50 metr ar draws a 10.6 metr o uchder[[cite:ct-coflein-sycharth]]",
        "|| Ei losgi | Mai 1403, gan y Tywysog Harri, Harri V yn ddiweddarach[[cite:g19-bradley-1403,g75-nation-sycharth]]",
        "|| Cloddio | 1962–63, gan Douglas Hague a C. Warhurst[[cite:ct-hague-1966]]",
        "## Llys y Tu Ôl i’r Grib Gyntaf",
        "Mae Sycharth yng nghornel dde-ddwyreiniol gogledd Cymru, prin hanner milltir o’r ffin â Lloegr. Y tu hwnt i’r fferm cyfyd gwrthgloddiau’r mwnt a’r beili lle cadwai Owain ei lys.[[cite:g72-castlewales-sycharth,ct-coflein-sycharth]] Cafodd yr hanesydd A. G. Bradley, a gyhoeddodd fywyd Owain yn 1901, y dyffryn wedi’i guddio y tu ôl i’r grib gyntaf o fryniau sy’n codi uwchben Croesoswallt, a Chlawdd Offa’n rhedeg ar hyd copa ei ochr ddwyreiniol. Ychydig o ddieithriaid a ddeuai’r ffordd honno, meddai, ond ambell hynafiaethydd, i weld y twmpath pen-gwastad yn y ddôl rhwng bryn coediog a nant Cynllaith.[[cite:t3pb-brad-sycharth]]",
        "Am amser hir anghofiwyd hyd yn oed y man ei hun gan awduron o’r tu allan. Symudodd llawer ohonynt, Thomas Pennant yn eu plith, enw prif dŷ Owain i lannau Dyfrdwy, a bu’n rhaid i Samuel Lewis gywiro’r cofnod yn 1849: yma yn nyffryn Cynllaith y safai Sycharth, ac yma y bu Owain yn byw cyn symud i Lyndyfrdwy.[[cite:t3pb-brad-henry1403,f25b-lewis-llansilin]]",
        "## Arglwyddi Cynllaith",
        "O linach frenhinol Powys y daeth Owain. Roedd ei dad, Gruffudd Fychan II, yn arglwydd Glyndyfrdwy a Chynllaith Owain yng ngogledd Powys, tiroedd a ddaliwyd yn gyfan gynt gan Ruffudd Maelor II, a deuai’r llinach o Fadog ap Maredudd, brenin olaf Powys gyfan.[[cite:g50-dwb-glyndwr-line]] Drwy ei fam Elen roedd Owain hefyd yn etifedd llinach hynaf teulu brenhinol Deheubarth, felly ynddo ef cyfarfu gwaed dwy deyrnas Gymreig.[[cite:gl-owain-dwb]]",
        "Daliai ddwy ystad yn agos at ei gilydd, heb fawr ddim ond dyffryn dwfn Ceiriog rhyngddynt. Glyndyfrdwy, ar Ddyfrdwy, oedd yr ystad fwyaf; Sycharth, yn rhedeg o’r gogledd i’r de gyda dyfroedd Cynllaith, oedd y tŷ gwychaf.[[cite:t3pb-brad-sycharth]] Astudiodd Owain y gyfraith yn Ysbytai’r Frawdlys yn Llundain a gwasanaethu fel milwr, a marchogodd yn ymgyrch yr Alban yn 1385.[[cite:gl-owain-dwb]] Priododd Farged, merch Syr Dafydd Hanmer, un o farnwyr Mainc y Brenin, a byddai eu meibion Gruffudd a Maredudd un dydd yn ymladd wrth ei ochr.[[cite:t3pb-brad-sycharth,g19-bradley-sycharth]]",
        "## Iolo Goch, Bardd y Llys",
        "Y bardd a wnaeth Sycharth yn enwog oedd Iolo Goch, gŵr o Ddyffryn Clwyd. Bu tir ei deulu yn Lleweni ger Dinbych, a galwyd ef yn ddiweddarach yn Iolo Goch o Lechryd. Fe’i hyfforddwyd yn gorydd yn Llanelwy yn ôl pob tebyg, ac mae ei gerddi cynharaf yn perthyn i’r 1340au.[[cite:g46-dwb-iolo]] Gwŷr mawr Cymru oedd ei noddwyr: dau esgob Llanelwy, teulu Penmynydd ym Môn, Syr Hywel y Fwyall, cwnstabl Cricieth, ac Owain Glyndŵr.[[cite:g46-dwb-iolo,f25b-dwb-iolo]]",
        "Roedd Iolo ymhlith y beirdd cyntaf i ganu ar y cywydd, a gwnaeth ef yn fesur canu mawl, gan barhau gwaith Beirdd y Tywysogion.[[cite:f25b-dwb-iolo,g1a-dwb-iolo-goch]] Canodd dri chywydd i Owain, ac un ohonynt yw’r gerdd i’w lys yn Sycharth. Cymru sefydlog a threfnus oedd y ddelfryd yn ei waith, a pheintiodd hi ddwywaith: yn llys Owain, ac yn ei gywydd i’r llafurwr.[[cite:g1a-dwb-iolo-goch,f25b-dwb-iolo]]",
        "## Cywydd Sycharth",
        "Mae’r gerdd yn agor ag addewid. Mae Iolo wedi addo ddwywaith y daw, a nawr mae’n cadw’i air yn llawen, oherwydd nid oes llys tebyg dan yr awyr. Yn fachgen gwnaeth George Borrow gyfieithiad Saesneg o’r gerdd gyfan ar fydr, ond yma rwy’n dyfynnu geiriau Iolo ei hun.[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "> Addewais hyn it ddwywaith, / Addewid teg, addaw taith. | Iolo Goch[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "Yna mae’n mynd â’r gwrandäwr o gwmpas y llys, fel petai’n cerdded drwy’r porth. Y dŵr sy’n dod gyntaf. Saif y llys o fewn ffos, ac mae pont yn arwain drosti at un porth, digon llydan, medd y Gymraeg, i gant o lwythi fynd drwyddo.[[cite:cw-sycharth-ws,ct-williams-pba]]",
        "> Llyna’i modd a’r llun y mae / Mewn eurgylch dŵr mewn argae. / Pand da’r llys, pont ar y llyn, / Ac unporth lle’r âi ganpyn? | Iolo Goch[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "Y tu mewn, mae’r adeiladau wedi’u cysylltu â chyplau pren, pob pâr o drawstiau wedi’u cloi i’r nesaf, fel bod y ffrâm gyfan yn dal ynghyd fel cwlwm. Mae Iolo’n cymharu’r gwaith â chlwystr Westminster ac â chlochdy Padrig, ac yn ei alw’r llys pren tecaf yn y deyrnas.[[cite:ct-williams-pba,cw-sycharth-ws]] Mae Gruffydd Aled Williams, a ddarllenodd y gerdd fesul llinell ochr yn ochr â’r archaeoleg, yn dangos mor fanwl y mae Iolo’n disgrifio adeilad go iawn.[[cite:ct-williams-pba]]",
        "> Tŷ pren glân mewn top bryn glas. / Ar bedwar piler eres / Mae’i lofft ef, i nef yn nes. | Iolo Goch[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "Ar ben pob un o’r pedwar postyn mawr roedd llofft, ac yn y llofftydd hynny y cysgai’r beirdd ar ymweliad. Roedd gan y tŷ do teils, llechi yn fwy na thebyg ym marn Williams, a simneiau i gario’r mwg ymaith.[[cite:cb11-borrow-ode,ct-williams-pba,ct-gatehouse-sycharth]]",
        "> Oes to teilys ty, atolwg, / Heb simnai lle magai mwg? / Naw neuadd gyfladd gyflun, / A naw gwardrob ar bob un. | Iolo Goch[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "## Byd Cyfan o Gwmpas y Llys",
        "Roedd Sycharth yn fwy na thŷ. Mae Iolo’n sôn am eglwys ar ffurf croes, capeli â gwydrau gwiw, perllan a gwinllan, parc lle porai ceirw heb ofn, cwningar, meirch cryfion, dolydd o feillion a gwair, a meysydd ŷd o fewn gwrychoedd taclus.[[cite:cb11-borrow-ode,g19-bradley-sycharth]] Mae cofnod cenedlaethol y safle’n rhestru’r un pethau o gwmpas y domen: melin, pysgodlynnoedd, cwningar a pharc ceirw’r gerdd.[[cite:ct-coflein-sycharth]]",
        "> Melin deg ar ddifreg ddŵr, / A’i glomendy gloyw, maendwr; / Pysgodlyn, cyryglyn cau | Iolo Goch[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "Roedd y pysgodlyn yn llawn penhwyaid, ac ychwanega Bradley fod ynddo wyniaid wedi’u dwyn o Lyn Tegid. Cerddai crehyrod a pheunod o gwmpas y tiroedd.[[cite:t3pb-brad-sycharth,cb11-borrow-ode]] Roedd y bwrdd yn enwog. Deuai’r cwrw o’r Amwythig, roedd gwirodydd a bragod, bara gwyn a gwin, a chogydd prysur bob amser.[[cite:cb11-borrow-ode,cw-sycharth-ws]] Roedd croeso i’r beirdd bob amser. Pebyll beirdd oedd y llys, ac fe’u caech yno pryd bynnag y deuech.[[cite:cb11-borrow-ode]]",
        "## Gorau Gwraig",
        "Wrth galon y llys roedd teulu Owain. Canmolodd Iolo Farged fel y wraig orau o’r gwragedd, merch o linach marchogion, urddasol, hael a charedig, a chroesawodd y plant wrth iddynt ddod i’w gyfarch.[[cite:cb11-borrow-ode,g19-bradley-sycharth]]",
        "> A’i blant a ddeuant bob ddau, / Nythaid teg o benaethau. | Iolo Goch[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "Mae’r gerdd yn gorffen â’r croeso yr oedd Sycharth yn enwog amdano. Roedd y lletygarwch mor agored, meddai Bradley, fel nad oedd gan y porthor ddim i’w wneud.[[cite:g19-bradley-sycharth]] Nid oedd drws ar glo, ac nid âi neb heb ddim.",
        "> Anawdd yn fy nydd yno / Weled na chlicied na chlo, / … / Na gwall, na newyn, na gwarth, / Na syched fyth yn Sycharth. | Iolo Goch[[cite:cb11-borrow-ode,cw-sycharth-ws]]",
        "## Y Domen a’r Cloddio",
        "Yr hyn sydd ar ôl heddiw yw’r domen y safai’r tŷ arni. Tomen â ffos o’i chwmpas yw hi, tua 50 metr ar draws a 10.6 metr o uchder, â chopa gwastad tua 26 metr ar draws. I’r de-orllewin mae beili ar ffurf cilgant, tua 64 metr wrth 32, lle byddai’r neuadd fawr ac adeiladau eraill y llys wedi sefyll.[[cite:ct-coflein-sycharth,ct-hague-1966]] Cafodd arolwg o’r tir yn 2009 ail glostir i’r gogledd.[[cite:ct-gatehouse-sycharth]]",
        "Yn 1962 a 1963 bu Douglas Hague a C. Warhurst yn cloddio ar ben y domen. Cawsant olion dau adeilad ffrâm bren, derw wedi’i losgi yn nhân 1403, a llechi to gleision, yn union fel y byddai’r gerdd yn peri inni ddisgwyl.[[cite:ct-hague-1966]] Yna tynnodd Hague ei lun ei hun o sut y gallai’r llys fod wedi edrych.[[cite:ct-hague-drawing]] Yn gynharach eto, yn yr 1890au, pan sychwyd y ffos, daeth trawst derw mawr i’r golwg â mortais wedi’i dorri ynddo. Mae rhan ohono yng ngofal Amgueddfa Cymru heddiw, a gall ddod o’r bont dros y ffos a ddisgrifiodd Iolo.[[cite:ct-museum-timber]]",
        "## Ei Gymryd ar Bapur, 1400",
        "Ym Medi 1400 cyhoeddwyd Owain yn Dywysog Cymru yng Nglyndyfrdwy, a dechreuodd y gwrthryfel mawr gyda’i ymosodiad ar Ruthun.[[cite:b3h-ogs-1400]] Pan ddaeth Harri IV yn ôl o’i daith drwy ogledd Cymru yr hydref hwnnw, cyhoeddodd fod ystadau Owain wedi’u fforffedu a’u rhoi i’w hanner brawd John Beaufort, Iarll Somerset.[[cite:b3h-ogs-1400,t3pb-brad-1400]] Ychwanegodd Bradley mai prin y tybiai’r brenin faint o flynyddoedd a âi heibio cyn y mentrai unrhyw arglwydd o Sais feddiannu Sycharth neu Lyndyfrdwy.[[cite:t3pb-brad-1400]]",
        "## Llythyr y Tywysog, Mai 1403",
        "Y tyst gorau i ddyddiau olaf y llys yw llythyr y gŵr a’i llosgodd. Ysgrifennodd y Tywysog Harri ef yn Ffrangeg, wedi’i ddyddio yn yr Amwythig ar 15 Mai, a thybiai Bradley mai 1403 oedd y flwyddyn debycaf.[[cite:t3pb-brad-henry1403,g19-bradley-1403]] Clywsai’r tywysog fod Owain wedi casglu ei luoedd yn niferoedd mawr ac y byddai’n ymladd pe safai’r Saeson yn ei erbyn, felly gorymdeithiodd at y tŷ a alwai’n ‘Saghern’, prif blasty Owain, gan ddisgwyl ei gael yno. Ni chafodd neb, a llosgodd y tŷ a chartrefi tenantiaid Owain o’i gwmpas.[[cite:t3pb-brad-henry1403]]",
        "Daeth Sycharth gyntaf am ei fod yn union ar lwybr y tywysog, ar y ffordd uniongyrchol o’r Amwythig i fyny dyffrynnoedd Efyrnwy a Thanat ac yna i fyny nant Cynllaith.[[cite:t3pb-brad-henry1403]] Oddi yno aeth ymlaen i Lyndyfrdwy a llosgi porthordy hardd ym mharc Owain, yna anrheithio cwmwd Edeirnion a mynd ymlaen i Bowys. Nid oedd porthiant i geffylau yng Nghymru, felly cariai ei wŷr geirch gyda hwy.[[cite:t3pb-brad-henry1403,g19-bradley-1403]]",
        "Nid oedd Owain yno i’w weld, ac ni pheidiodd. Y flwyddyn honno cipiwyd Llanymddyfri a llosgwyd Llandeilo, a gorymdeithiodd Owain i lawr dyffryn Tywi a chipio Caerfyrddin.[[cite:g19-bradley-1403]] Glynodd wrth ei achos weddill ei oes, heb ofyn am bardwn na derbyn un.[[cite:g20-bradley-last]]",
        "## Wedi’r Tân",
        "Cyrhaeddodd y tân eglwys y plwyf hefyd. Clas oedd eglwys Sant Silin yn Llansilin, ger Sycharth, yn wreiddiol, pen deoniaeth Cynllaith, a chredir iddi gael ei difetha ddechrau’r bymthegfed ganrif, yr un pryd â Sycharth. Fe’i hailgodwyd tua 1500 â dau gorff ochr yn ochr.[[cite:g72-cadw-llansilin]] Bu’r bardd Huw Morys, Eos Ceiriog, yn byw yn y plwyf o tua 1647, ac mae’n gorwedd ar ochr ddeheuol yr eglwys honno.[[cite:g72-dwb-huwmorys]]",
        "Ychydig flynyddoedd wedi marw Owain, pasiodd y Senedd, wedi tyneru tuag at ei goffadwriaeth, gyfraith a adawai i’w etifeddion gadw neu adennill rhan o’i diroedd, a than honno ceisiodd ei ferch Alys Scudamore adennill Glyndyfrdwy a Sycharth.[[cite:cc-bradley-alice,t3pb-brad-1400]] Glynodd enw Owain wrth y tir. Cynllaith Owain oedd enw’r faenor o hyd, ac ysgrifennodd Lewis fod ei llys wedi’i gynnal ym mharlwr y tŷ yn Sycharth hyd tua diwedd y ddeunawfed ganrif. Uwchben y tŷ, nododd, roedd olion gorthwr â thomen uchel a ffos ddofn, ac o’i gwmpas bu parc â physgodlynnoedd a cheirw, fel y disgrifiodd y bardd.[[cite:f25b-lewis-llansilin]]",
        "## Y Cerddwr a Ganodd ar y Domen",
        "Daeth George Borrow y ffordd hon ar droed, fel y mae’n adrodd yn Wild Wales. Wrth gerdded draw o Langedwyn, cyfarfu â dyn mewn smoc wagenwr a bwyntiodd i lawr y dyffryn at glwstwr o dai wrth domen ryfedd yr olwg a dweud, ‘That is Sycharth.’[[cite:t3pb-borrow-sycharth]] Mewn bwthyn twt wrth y bont cododd David Robert a’i wraig Gwen i’w gyfarch, hithau yn yr hen wisg Gymreig, het gron a gŵn hir o wlân glas. ‘Croesaw, dyn dieithr,’ meddai hi.[[cite:t3pb-borrow-sycharth]]",
        "Arweiniodd David Robert ef i fyny’r domen. Cafodd Borrow ddwy ffos o gwmpas y bryn, y naill uwchben y llall, pob un tua chwe throedfedd o ddyfnder, a brics coch mawr i’w gweld o hyd yn eu hochrau. Roedd y nant o’r bryn coediog Llwyn Sycharth, ysgrifennodd, yn troi olwyn ffatri bellach, fel y trôi unwaith olwyn melin Owain a llenwi ei ffosydd.[[cite:t3pb-borrow-sycharth]] Ni dderbyniai ei dywysydd ddim arian am ei drafferth.",
        "Yna, ar ei ben ei hun ar ael y bryn, a’i wyneb tua’r dwyrain, llafarganodd Borrow y cyfieithiad cyfan a wnaeth yn fachgen o gywydd Iolo, i alw Owain a’r hen amser yn ôl.[[cite:cb11-borrow-ode]] Pan aeth yn ôl i’r bwthyn, gofynnodd y gŵr iddo a oedd wedi dod ag Owain Glyndŵr yn ôl. Atebodd Borrow ei fod wedi dod nid yn unig ag ef, ond â’i dŷ, ei deulu a’r cyfan a berthynai iddo.[[cite:cb11-borrow-ode]]",
        "## Sycharth Heddiw",
        "Mae’r domen a’i chloddiau, i’r de o Lansilin, yn heneb gofrestredig mewn dwylo preifat, a daw ymwelwyr drwy gytundeb ag Ystad Llangedwyn.[[cite:g75-nation-sycharth]] Yn 2023 gofynnodd deiseb o fwy na 10,000 o enwau i Lywodraeth Cymru brynu Sycharth i’r genedl, a chafodd ei thrafod yn y Senedd y mis Medi hwnnw.[[cite:g75-nation-sycharth]]",
        "Mae’r neuaddau pren wedi mynd, a’r pysgodlyn a’r winllan gyda hwy. Ond gall unrhyw un sy’n sefyll ar y domen â cherdd Iolo yn ei law ganfod y ffos o hyd, y nant a drôi’r felin a’r bryn glas lle safai’r tŷ, a dychmygu’r llys lle nad oedd y porth byth ar glo, lle cysgai’r beirdd yn y llofftydd, a lle bu Owain Glyndŵr yn byw gyda’i deulu cyn codi draig goch Cymru.",
        "## Rhagor i’w Ddarllen",
        "-> court-sycharth.html | Cerdded drwy Sycharth mewn 3D",
        "-> place-glyndyfrdwy.html | Glyndyfrdwy, llys arall Owain",
        "-> court-glyndyfrdwy.html | Glyndyfrdwy, llys arall Owain, mewn 3D",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "-> person-iolo-goch.html | Iolo Goch, bardd Sycharth",
        "-> person-catrin-glyndwr.html | Catrin, merch Owain",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "-> battle-ruthin.html | Rhuthun, 18 Medi 1400: yr ergyd gyntaf",
        "-> story-glyndwr.html | Hanes Owain Glyndŵr",
        "-> ride-glyndwr.html | Marchogaeth gyda Glyndŵr, 1400",
        "-> place-mathrafal.html | Mathrafal, llys brenhinoedd Powys",
    ],
)


LONG["ruthin-castle"] = dict(
    en=[
        "Ruthin Castle stands on a ridge of red sandstone at the south end of the town, above the river Clwyd. It was begun in 1277, in the first war between Edward I and Llywelyn ap Gruffudd, and became the seat of the Greys, lords of Dyffryn Clwyd. In September 1400 its town was the target of the first blow of Owain Glyndŵr’s great rising, and in 1402 its lord rode out of its gate into Owain’s trap. Today its broken towers stand in the gardens of a hotel, still red, as its name has always said.[[cite:cb11-cadw-ruthin,b3h-ogs-1400,g24-lewis-ruthin]]",
        "|| Begun | 1277, for Edward I, at the same time as Flint and Rhuddlan[[cite:cb11-cadw-ruthin]]",
        "|| Lords | The Greys of Ruthin, from 1282 until about 1508[[cite:cb11-morris-ruthin,t3a-cpat-ruthin]]",
        "|| Built of | Large blocks of red and grey sandstone[[cite:cb11-cadw-ruthin]]",
        "|| Besieged | 1644, and from February to April 1646[[cite:b3i-lewis-denbigh,cb11-pennant-ruthin]]",
        "|| Listed | Grade I, and a scheduled monument[[cite:cb11-cadw-ruthin]]",
        "## The Red Fort",
        "The castle gave the town its name. Its stone is red, and the old writers took Rhuthun to come from rhudd, red, and din, a fort: ‘the red or brown fortress’, as Samuel Lewis put it in 1849.[[cite:g24-lewis-ruthin,cb11-pennant-ruthin]] Its older Cymraeg name was Castell Coch yng Ngwernfor, the red castle in Gwernfor, and Pennant thought this name showed that the Cymry had a stronghold here before Edward I ever came.[[cite:cb11-pennant-ruthin,t1c-lewis-ruthin]]",
        "Long before the castle, Ruthin is believed to have been a maerdref, the home farm and centre of the commote of Dyffryn Clwyd under the Welsh princes, and a Welsh settlement may have grown up around Well Street, once called Welsh Street.[[cite:t3a-cpat-ruthin]]",
        "## Begun in 1277",
        "The first war of 1277 brought Dyffryn Clwyd under Edward I, and building began at once. Cadw counts Ruthin among a royal programme of border castles begun that year, with Flint and Rhuddlan.[[cite:cb11-cadw-ruthin,g24-cpat-ruthin]] But the lordship was soon given back into Welsh hands. Under the peace, Dyffryn Clwyd went to Dafydd ap Gruffudd, brother of Prince Llywelyn.[[cite:g24-cpat-ruthin]]",
        "When the last war began in 1282, Dafydd ap Gruffudd already held Hawarden, Hope and Denbigh, and Ruthin and Dinas Brân were in his hands too, for the English had to win them back.[[cite:cb11-morris-ruthin]] In the first fortnight of September 1282 Reginald de Grey came over from the Dee and took Ruthin, and Edward marched past Denbigh to join him there.[[cite:cb11-morris-ruthin]] For three knights’ service Grey was given the cantref of Dyffryn Clwyd, the upper part of the vale, with Ruthin as its head.[[cite:cb11-morris-ruthin]] He carried on the castle and laid out the new town, and in 1301 he did homage for it at Chester to Edward of Caernarfon, then Prince of Wales.[[cite:g24-cpat-ruthin,cb11-pennant-ruthin]]",
        "## The Castle on the Rock",
        "The castle was built along the crest of a hill, in the shape of a long pentagon with a pointed east end. It had two courts: an upper bailey to the north-east and a lower bailey to the south-west, with a moat around the whole.[[cite:cb11-cadw-ruthin]] Pennant saw that its base was formed out of the living rock, and that a very deep ditch had been hewn through the stone, with a gateway at each end.[[cite:cb11-pennant-ruthin]] The Tudor poet Thomas Churchyard was struck by it too.",
        "> This castle stands on rocke much like red bricke, / The dykes are cut with toole throughe stonie cragge; / The towers are hye, the walles are large and thicke | Thomas Churchyard, quoted by Pennant[[cite:cb11-pennant-ruthin]]",
        "The curtain wall leans outward towards its base and stands highest on the north-west, where the hill falls away. Large round towers stood at the corners of each court. The main gate faced east between two D-shaped towers, and beneath them are vaulted chambers, probably including prison cells. A small postern gate opened in the north-west wall, and in the lower bailey a wide gateway still has the grooves of its portcullis.[[cite:cb11-cadw-ruthin]] In the upper bailey stood the great hall, between two of the towers, with a narrow passage behind it along the curtain wall.[[cite:cb11-cadw-ruthin]]",
        "## Grey’s Town",
        "The town that grew under the castle was not only English. A charter of 1282 or soon after, in the words of the historian Ian Jack, reflected the wealth the place had already won under the Welsh princes and made a truly Anglo-Welsh community. By 1324 there were 70 burgesses holding 100 plots, and a third of them were Welsh.[[cite:t3a-cpat-ruthin]] St Peter’s Square was the market place from 1295.[[cite:g24-cpat-ruthin]] In 1310 John, son of Reginald de Grey, made St Peter’s church collegiate, with seven priests to pray daily for Edward I, Queen Eleanor and the Greys.[[cite:cb11-pennant-ruthin,t3a-cpat-ruthin]]",
        "The town suffered with the rest of Wales when the plague came. The Ruthin court rolls show that between a quarter and a third of its people died in the summer of 1349, most of them between 10 and 35 years old, and it took almost until the seventeenth century for the numbers to recover.[[cite:k5-ruthin-1994]] Yet Ruthin grew into a centre of the cloth trade, with a guild of fullers and weavers by about 1447.[[cite:t3a-cpat-ruthin]]",
        "## A Curse on the Constable’s Beard",
        "The men of Dyffryn Clwyd did not forget who they were. The court rolls of Grey’s lordship keep a scene from Whit Sunday 1294, when a levy of Welshmen was being raised for the king’s war in Gascony. Iorwerth ap Cynwrig, asked to give in a list of his men, cursed the constable’s beard and his head, and said the constable would have to order him more than once before he went to France.[[cite:cb11-morris-ruthin]] Then he swore that before the middle of the month the constable and all the English would hear such news that they would not wish to come into Wales again.[[cite:cb11-morris-ruthin]]",
        "He was right. That autumn Madog ap Llywelyn rose across all Wales, and he came to Ruthin in person to call its men to arms.[[cite:cb11-morris-ruthin]]",
        "## The Quarrel with Grey",
        "By 1400 the Greys had held the vale for more than a hundred years, and Reginald, Lord Grey of Ruthin, was a great lord, heir to the earldom of Pembroke.[[cite:b3h-brad-grey1,b3h-usk-grey]] His neighbour to the south was Owain Glyndŵr, lord of Glyndyfrdwy. In the spring of 1400 Owain complained to Parliament that Grey had seized his land, and his plea was rejected.[[cite:b3h-ogs-1400]] Phillips wrote that Owain, ‘despoiled of his property by the rapacious Reginald de Grey’, had appealed in vain to the court for justice.[[cite:cb11-phil-goodman]]",
        "Grey did Owain a worse wrong that summer. When Henry IV called his lords to war in Scotland, Owain’s summons was sent through Grey, who kept it from him until it was too late, so that Owain was spoken of at court as disloyal. Then Grey and Lord Talbot of Chirk came upon Owain’s house so suddenly that he had barely time to escape into the woods.[[cite:b3h-brad-grey1]] On 23 June Grey wrote from Ruthin to the king’s council that unless a speedy remedy were found, ‘this woll be an unruely cuntree within short tyme’.[[cite:t1c-wylie-grey]]",
        "## The Fair of September 1400",
        "On 16 September 1400 Owain was proclaimed Prince of Wales at Glyndyfrdwy, among his kinsmen and the Dean of St Asaph.[[cite:b3h-ogs-1400,ct-nation-llys]] The bards hailed him, for they saw in him the prince of the old prophecies who would wear the crown of Britain again, and his friend Iolo Goch was at his side.[[cite:g19-bradley-1400]] His banner was the red dragon of Wales on a white field.[[cite:b3h-brad-grey1]]",
        "Two days later, on 18 September, Owain led his men over the hills into the Vale of Clwyd. Ruthin was holding its fair, and the town was full of stock and goods. Owain fell on it that day and made a clean sweep of all that was gathered there.[[cite:b3h-ogs-1400,b3h-brad-grey1]] Lewis wrote that after some attempts on the castle, which held, Owain’s men burned the town and went back in safety to the mountains.[[cite:t1c-lewis-ruthin]] Pennant gives the date as 20 September, but the other records agree on the 18th.[[cite:cb11-pennant-ruthin,b3h-ogs-1400]]",
        "In Phillips’s words, ‘on a memorable fair-day in Ruthin, in the autumn of the year 1400, the first blow was struck’, and when the king took Grey’s side ‘the hour which the bards had sung of had arrived’.[[cite:cb11-phil-goodman]] Between 18 and 23 September Owain’s men struck at Denbigh, Rhuddlan, Flint, Hawarden, Holt, Oswestry and Welshpool, one after another.[[cite:b3h-ogs-1400]] The war of Owain Glyndŵr had begun, and the Cymry rose with him.",
        "## Grey Taken, 1402",
        "Owain came back for Grey himself. On 30 January 1402 his men raided Ruthin again, burning the town, plundering its lands and driving its cattle away towards the Dee.[[cite:t1b-wylie-grey1402]] A few days later he returned with only a small part of his force. Grey, warned, rode out of the castle with what troops he had, followed what looked like a retreat, and was drawn into a trap, surrounded and taken.[[cite:t1b-wylie-grey1402,b3h-brad-grey2]] One tradition puts the fight close to Ruthin, another at Bryn Saith Marchog, half way to Corwen.[[cite:b3h-brad-grey2]]",
        "Grey was carried deep into the mountains of Eryri and kept in the castle of Dolbadarn.[[cite:b3h-brad-grey2,t1c-brad-157]] His ransom was set at ten thousand marks. When the king’s council ordered talks in October 1402, Wylie points out, they were to be held with ‘Owen and his Council’: the rising had become a government, and England treated with it.[[cite:t1c-wylie-grey]] Grey had to sell his manor of Hertleigh in Kent, give his eldest son as a hostage, and promise never again to bear arms against Owain, and the chronicler Hardyng wrote that he was left so poor all his life that he had no power to make war.[[cite:b3h-brad-grey2]]",
        "## Lords and Owners",
        "The castle and lordship stayed with the Greys, whom Edward IV made earls of Kent, until Richard, Earl of Kent, who had lost his fortune at play, sold them to Henry VII.[[cite:cb11-pennant-ruthin,t1c-lewis-ruthin]] Henry bought the lordship in 1508 and gave the town a charter.[[cite:t3a-cpat-ruthin]] Henry VIII gave the castle to his son Henry Fitzroy, Duke of Richmond, and Elizabeth gave it to Ambrose Dudley, Earl of Warwick; James I leased it to Sir Francis Crane, who later bought it.[[cite:t1c-lewis-ruthin]] The antiquary Camden called Ruthin ‘the greatest market town in all the Vale, full of inhabitants and well replenished with buildings’, and from 1535 it was a county town.[[cite:t3a-cpat-ruthin]]",
        "## Gabriel Goodman of Ruthin",
        "Ruthin’s most famous son of those years was Dr Gabriel Goodman, Dean of Westminster. Phillips counts him among the Welshmen of Elizabeth’s day who had their country’s good at heart, and who probably helped bring about the Act of 1563 for translating the Bible into Cymraeg.[[cite:cb11-phil-goodman]] The cloisters of Westminster gave a home to many Welsh students, and William Morgan stayed there as Goodman’s guest while his Welsh Bible was being printed.[[cite:cb11-phil-goodman]] Camden owed more to Goodman for his Britannia than to anyone else.[[cite:cb11-phil-goodman,cb11-pennant-ruthin]]",
        "Goodman did not forget his home town. In 1595 he founded and richly endowed a grammar school at Ruthin under a charter from Elizabeth, and he built a hospital for twelve poor people, with a warden.[[cite:cb11-phil-goodman,cb11-pennant-ruthin]]",
        "## A Prisoner in the Castle",
        "In those same years the castle held one of the bravest men of the age. Richard Gwyn, a poet and schoolmaster born at Llanidloes, of the line of Bleddyn who ruled Powys, would not give up the old faith. Seized in June 1580, he was held in Ruthin Castle.[[cite:g27-nce-gwyn]] When he was carried in chains into the church at Wrexham, he rattled them so loudly that the minister could not be heard. His last words, when he died for his faith, were ‘Iesu, trugarha wrthyf’, Jesus, have mercy on me, and he is remembered as the first martyr of Wales.[[cite:g27-nce-gwyn]]",
        "## The Civil War",
        "In the wars of the seventeenth century the castle was held for Charles I. In October 1644 Sir Thomas Myddelton and Colonel Mytton met at Llangollen and attacked Ruthin Castle for two days, but could not take it and drew off.[[cite:b3i-lewis-denbigh,t1c-lewis-ruthin]] In 1645 Prince Maurice passed through and inspected its garrison on his way to Chester.[[cite:t1c-lewis-ruthin]]",
        "In February 1646 Major-General Mytton came again with a strong force and laid siege.[[cite:t1c-lewis-ruthin,cb11-pennant-ruthin]] The garrison held out for weeks. Mytton himself admitted to the Speaker of the Commons that ‘the reducing of this Castle of Ruthin hath cost me more time and ammunition than I expected when I first laid siege to it’.[[cite:cb11-phil-ruthin]] Phillips wrote that the fall of Ruthin ‘reflects no discredit on the Royalists who had charge of that fortress’.[[cite:cb11-phil-ruthin]]",
        "In the end Mytton had a mine almost ready to fire under the walls, and batteries built for a demi-cannon and a culverin. On 8 April the deputy governor, John Reynolds, agreed terms, and the garrison marched out with honour.[[cite:cb11-phil-ruthin]] They still had food for two months more.[[cite:cb11-phil-ruthin,cb11-pennant-ruthin]] Mytton had wanted the castle whole, for it was, he wrote, ‘the most convenient place for a garrison in all North Wales’.[[cite:cb11-phil-ruthin]]",
        "Parliament thought otherwise. In 1648 it was ordered that the castles of Ruthin and Rhuddlan be made useless for war, and the pulling down of Ruthin was given to Simon Thelwall of Plas-y-Ward and the governor of Denbigh.[[cite:cb11-phil-ruthin]] The curtain wall was broken, and some of the stone was carried off into the town.[[cite:cb11-cadw-ruthin]]",
        "## The Castle Reborn",
        "After the Restoration the castle and its lands were bought by Sir Richard Myddelton of Chirk.[[cite:t1c-lewis-ruthin,cb11-cadw-ruthin]] When Pennant came, its poor remains hung over the slope to the west, a fragment or two of a tower still mixed with the living rock.[[cite:cb11-pennant-ruthin]] From 1826 a new castellated house was built over much of the lower bailey by Frederick West, and the ruins of the upper bailey were turned into gardens, some of them given gothic touches.[[cite:cb11-cadw-ruthin,t1c-lewis-ruthin]] That house is now Ruthin Castle Hotel.[[cite:cb11-cadw-ruthin]]",
        "Much of the medieval castle can still be traced. The gatehouse towers stand, one of them two storeys high; the curtain wall runs round the upper bailey with three round towers along its high north-west side; and the walls of the hall still stand between the towers.[[cite:cb11-cadw-ruthin]] Cadw lists the castle at Grade I for its exceptional importance as a large medieval border castle.[[cite:cb11-cadw-ruthin]]",
        "In the square below, where the fair was held in 1400, the timber-framed court house was built from timbers felled in 1421, and nearby Nantclwyd House was begun in the winter of 1434 to 1435.[[cite:g24-cpat-ruthin,g24-coflein-nantclwyd]] They were raised in a town that Owain’s men had burned, and they still stand.",
        "## More to Read",
        "-> battle-ruthin.html | Ruthin, 18 September 1400: the first blow",
        "-> battle-lord-grey-taken.html | Lord Grey taken, 1402",
        "-> battle-the-vyrnwy.html | The Vyrnwy, 24 September 1400",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "-> event-glyndwrs-rising.html | The rising of Owain Glyndŵr",
        "-> place-sycharth.html | Sycharth, Owain’s court",
        "-> place-dolbadarn.html | Dolbadarn, where Grey was held",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd",
        "-> person-madog-ap-llywelyn.html | Madog ap Llywelyn and the rising of 1294",
        "-> person-richard-gwyn.html | Richard Gwyn",
        "-> person-william-morgan.html | William Morgan and the Welsh Bible",
        "-> place-denbigh-castle.html | Denbigh Castle",
    ],
    cy=[
        "Saif Castell Rhuthun ar grib o dywodfaen coch ym mhen deheuol y dref, uwchben afon Clwyd. Fe’i dechreuwyd yn 1277, yn rhyfel cyntaf Edward I a Llywelyn ap Gruffudd, a daeth yn gartref i deulu Grey, arglwyddi Dyffryn Clwyd. Ym Medi 1400 ei dref oedd nod ergyd gyntaf gwrthryfel mawr Owain Glyndŵr, ac yn 1402 marchogodd ei arglwydd allan drwy ei borth i fagl Owain. Heddiw saif ei dyrau drylliedig yng ngerddi gwesty, yn goch o hyd, fel y mae ei enw wedi’i ddweud erioed.[[cite:cb11-cadw-ruthin,b3h-ogs-1400,g24-lewis-ruthin]]",
        "|| Ei ddechrau | 1277, i Edward I, yr un pryd â’r Fflint a Rhuddlan[[cite:cb11-cadw-ruthin]]",
        "|| Arglwyddi | Teulu Grey o Ruthun, o 1282 hyd tua 1508[[cite:cb11-morris-ruthin,t3a-cpat-ruthin]]",
        "|| Ei wneuthuriad | Blociau mawr o dywodfaen coch a llwyd[[cite:cb11-cadw-ruthin]]",
        "|| Gwarchaeau | 1644, ac o Chwefror hyd Ebrill 1646[[cite:b3i-lewis-denbigh,cb11-pennant-ruthin]]",
        "|| Rhestru | Gradd I, a heneb gofrestredig[[cite:cb11-cadw-ruthin]]",
        "## Y Gaer Goch",
        "Y castell a roddodd ei enw i’r dref. Mae ei garreg yn goch, a thybiai’r hen awduron fod Rhuthun yn dod o rhudd a din, caer: ‘y gaer goch neu frown’, fel y dywedodd Samuel Lewis yn 1849.[[cite:g24-lewis-ruthin,cb11-pennant-ruthin]] Ei enw Cymraeg hŷn oedd Castell Coch yng Ngwernfor, a thybiai Pennant fod yr enw hwn yn dangos bod gan y Cymry amddiffynfa yma cyn i Edward I erioed ddod.[[cite:cb11-pennant-ruthin,t1c-lewis-ruthin]]",
        "Ymhell cyn y castell, credir mai maerdref oedd Rhuthun, fferm y llys a chanolfan cwmwd Dyffryn Clwyd dan y tywysogion Cymreig, ac efallai i anheddiad Cymreig dyfu o gwmpas Stryd y Ffynnon, a elwid gynt yn Welsh Street.[[cite:t3a-cpat-ruthin]]",
        "## Ei Ddechrau yn 1277",
        "Daeth rhyfel cyntaf 1277 â Dyffryn Clwyd dan Edward I, a dechreuwyd codi ar unwaith. Mae Cadw yn cyfrif Rhuthun yn rhan o raglen frenhinol o gestyll y ffin a ddechreuwyd y flwyddyn honno, gyda’r Fflint a Rhuddlan.[[cite:cb11-cadw-ruthin,g24-cpat-ruthin]] Ond rhoddwyd yr arglwyddiaeth yn ôl i ddwylo Cymreig yn fuan. Dan y cytundeb heddwch aeth Dyffryn Clwyd i Ddafydd ap Gruffudd, brawd y Tywysog Llywelyn.[[cite:g24-cpat-ruthin]]",
        "Pan ddechreuodd y rhyfel olaf yn 1282, roedd Dafydd ap Gruffudd eisoes yn dal Penarlâg, yr Hob a Dinbych, ac roedd Rhuthun a Dinas Brân yn ei ddwylo hefyd, oherwydd bu’n rhaid i’r Saeson eu hennill yn ôl.[[cite:cb11-morris-ruthin]] Yn ystod pythefnos cyntaf Medi 1282 daeth Reginald de Grey drosodd o Ddyfrdwy a chipio Rhuthun, a gorymdeithiodd Edward heibio i Ddinbych i ymuno ag ef yno.[[cite:cb11-morris-ruthin]] Am wasanaeth tri marchog rhoddwyd i Grey gantref Dyffryn Clwyd, rhan uchaf y dyffryn, â Rhuthun yn ben arno.[[cite:cb11-morris-ruthin]] Aeth ymlaen â’r castell a gosod y dref newydd allan, ac yn 1301 talodd wrogaeth amdano yng Nghaer i Edward o Gaernarfon, Tywysog Cymru ar y pryd.[[cite:g24-cpat-ruthin,cb11-pennant-ruthin]]",
        "## Y Castell ar y Graig",
        "Codwyd y castell ar hyd crib bryn, ar ffurf pentagon hir â phen dwyreiniol pigfain. Roedd ganddo ddau gwrt: beili uchaf i’r gogledd-ddwyrain a beili isaf i’r de-orllewin, a ffos o gwmpas y cyfan.[[cite:cb11-cadw-ruthin]] Gwelodd Pennant fod ei sylfaen wedi’i ffurfio o’r graig fyw, a bod ffos ddofn iawn wedi’i naddu drwy’r garreg, a phorth ym mhob pen iddi.[[cite:cb11-pennant-ruthin]] Trawyd y bardd Tuduraidd Thomas Churchyard ganddo hefyd.",
        "> This castle stands on rocke much like red bricke, / The dykes are cut with toole throughe stonie cragge; / The towers are hye, the walles are large and thicke | Thomas Churchyard, a ddyfynnwyd gan Pennant[[cite:cb11-pennant-ruthin]]",
        "Mae’r llenfur yn goleddu tuag allan at ei waelod ac yn sefyll ar ei uchaf ar y gogledd-orllewin, lle mae’r bryn yn disgyn. Safai tyrau crwn mawr ar gonglau pob cwrt. Wynebai’r prif borth tua’r dwyrain rhwng dau dŵr siâp D, ac oddi tanynt mae siambrau bwaog, celloedd carchar yn eu plith yn ôl pob tebyg. Agorai porth cefn bach yn y mur gogledd-orllewinol, ac yn y beili isaf mae porth llydan â rhigolau ei ddôr gwymp o hyd.[[cite:cb11-cadw-ruthin]] Yn y beili uchaf safai’r neuadd fawr, rhwng dau o’r tyrau, â thramwyfa gul y tu ôl iddi ar hyd y llenfur.[[cite:cb11-cadw-ruthin]]",
        "## Tref Grey",
        "Nid Saeson yn unig oedd yn y dref a dyfodd dan y castell. Adlewyrchai siarter 1282 neu’n fuan wedyn, yng ngeiriau’r hanesydd Ian Jack, y cyfoeth a enillasai’r lle eisoes dan y tywysogion Cymreig, a chreodd gymuned Eingl-Gymreig go iawn. Erbyn 1324 roedd 70 o fwrdeisiaid yn dal 100 o leiniau, a thraean ohonynt yn Gymry.[[cite:t3a-cpat-ruthin]] Sgwâr San Pedr oedd y farchnad o 1295.[[cite:g24-cpat-ruthin]] Yn 1310 gwnaeth John, mab Reginald de Grey, eglwys San Pedr yn golegol, â saith offeiriad i weddïo bob dydd dros Edward I, y Frenhines Eleanor a theulu Grey.[[cite:cb11-pennant-ruthin,t3a-cpat-ruthin]]",
        "Dioddefodd y dref gyda gweddill Cymru pan ddaeth y pla. Dengys rholiau llys Rhuthun i rhwng chwarter a thraean o’i phobl farw yn haf 1349, y rhan fwyaf rhwng 10 a 35 oed, a chymerodd bron hyd yr ail ganrif ar bymtheg i’r niferoedd adfer.[[cite:k5-ruthin-1994]] Eto tyfodd Rhuthun yn ganolfan i’r fasnach frethyn, ag urdd o bannwyr a gwehyddion erbyn tua 1447.[[cite:t3a-cpat-ruthin]]",
        "## Melltith ar Farf y Cwnstabl",
        "Nid anghofiodd gwŷr Dyffryn Clwyd pwy oeddent. Mae rholiau llys arglwyddiaeth Grey yn cadw golygfa o Sul y Sulgwyn 1294, pan oedd llu o Gymry’n cael ei godi ar gyfer rhyfel y brenin yng Ngasgwyn. Pan ofynnwyd iddo am restr o’i ddynion, melltithiodd Iorwerth ap Cynwrig farf y cwnstabl a’i ben, a dweud y byddai’n rhaid i’r cwnstabl ei orchymyn fwy nag unwaith cyn yr âi i Ffrainc.[[cite:cb11-morris-ruthin]] Yna tyngodd y clywai’r cwnstabl a’r Saeson oll, cyn canol y mis, y fath newyddion na fynnent ddod i Gymru byth eto.[[cite:cb11-morris-ruthin]]",
        "Roedd yn llygad ei le. Yr hydref hwnnw cododd Madog ap Llywelyn drwy Gymru gyfan, a daeth i Ruthun ei hun i alw ei gwŷr i’r gad.[[cite:cb11-morris-ruthin]]",
        "## Y Ffrae â Grey",
        "Erbyn 1400 roedd teulu Grey wedi dal y dyffryn ers dros ganrif, ac roedd Reginald, Arglwydd Grey o Ruthun, yn arglwydd mawr, etifedd iarllaeth Penfro.[[cite:b3h-brad-grey1,b3h-usk-grey]] Ei gymydog i’r de oedd Owain Glyndŵr, arglwydd Glyndyfrdwy. Yng ngwanwyn 1400 cwynodd Owain wrth y Senedd fod Grey wedi cipio’i dir, a gwrthodwyd ei gais.[[cite:b3h-ogs-1400]] Ysgrifennodd Phillips fod Owain, wedi’i ysbeilio o’i eiddo gan Reginald de Grey farus, wedi apelio’n ofer at y llys am gyfiawnder.[[cite:cb11-phil-goodman]]",
        "Gwnaeth Grey gam gwaeth fyth ag Owain yr haf hwnnw. Pan alwodd Harri IV ei arglwyddi i ryfel yn yr Alban, anfonwyd gwŷs Owain drwy Grey, a’i cadwodd rhagddo nes ei bod yn rhy hwyr, fel y soniwyd am Owain yn y llys fel un anffyddlon. Yna daeth Grey a’r Arglwydd Talbot o’r Waun ar dŷ Owain mor sydyn nes mai prin y cafodd amser i ddianc i’r coed.[[cite:b3h-brad-grey1]] Ar 23 Mehefin ysgrifennodd Grey o Ruthun at gyngor y brenin, oni cheid ateb buan, ‘this woll be an unruely cuntree within short tyme’.[[cite:t1c-wylie-grey]]",
        "## Ffair Medi 1400",
        "Ar 16 Medi 1400 cyhoeddwyd Owain yn Dywysog Cymru yng Nglyndyfrdwy, ymhlith ei geraint a Deon Llanelwy.[[cite:b3h-ogs-1400,ct-nation-llys]] Croesawodd y beirdd ef, oherwydd gwelent ynddo dywysog yr hen broffwydoliaethau a fyddai’n gwisgo coron Prydain eto, ac roedd ei gyfaill Iolo Goch wrth ei ochr.[[cite:g19-bradley-1400]] Ei faner oedd draig goch Cymru ar faes gwyn.[[cite:b3h-brad-grey1]]",
        "Ddeuddydd yn ddiweddarach, ar 18 Medi, arweiniodd Owain ei wŷr dros y bryniau i Ddyffryn Clwyd. Roedd Rhuthun yn cynnal ei ffair, a’r dref yn llawn anifeiliaid a nwyddau. Syrthiodd Owain arni’r diwrnod hwnnw a sgubo’n lân bopeth a gasglwyd yno.[[cite:b3h-ogs-1400,b3h-brad-grey1]] Ysgrifennodd Lewis i wŷr Owain, wedi sawl ymgais ar y castell, a ddaliodd, losgi’r dref a dychwelyd yn ddiogel i’r mynyddoedd.[[cite:t1c-lewis-ruthin]] Mae Pennant yn rhoi’r dyddiad fel 20 Medi, ond mae’r cofnodion eraill yn cytuno ar y 18fed.[[cite:cb11-pennant-ruthin,b3h-ogs-1400]]",
        "Yng ngeiriau Phillips, ar ddiwrnod ffair cofiadwy yn Rhuthun, yn hydref y flwyddyn 1400, y trawyd yr ergyd gyntaf, a phan ochrodd y brenin â Grey roedd yr awr y canodd y beirdd amdani wedi dod.[[cite:cb11-phil-goodman]] Rhwng 18 a 23 Medi trawodd gwŷr Owain at Ddinbych, Rhuddlan, y Fflint, Penarlâg, Holt, Croesoswallt a’r Trallwng, y naill ar ôl y llall.[[cite:b3h-ogs-1400]] Roedd rhyfel Owain Glyndŵr wedi dechrau, a chododd y Cymry gydag ef.",
        "## Dal Grey, 1402",
        "Daeth Owain yn ôl am Grey ei hun. Ar 30 Ionawr 1402 ymosododd ei wŷr ar Ruthun eto, gan losgi’r dref, ysbeilio’i thiroedd a gyrru ei gwartheg ymaith tua Dyfrdwy.[[cite:t1b-wylie-grey1402]] Ymhen ychydig ddyddiau dychwelodd gyda rhan fach yn unig o’i lu. Marchogodd Grey, wedi’i rybuddio, allan o’r castell gyda’r milwyr oedd ganddo, dilyn yr hyn a edrychai fel encil, a chael ei ddenu i fagl, ei amgylchynu a’i ddal.[[cite:t1b-wylie-grey1402,b3h-brad-grey2]] Mae un traddodiad yn gosod yr ymladd yn agos at Ruthun, un arall ym Mryn Saith Marchog, hanner ffordd i Gorwen.[[cite:b3h-brad-grey2]]",
        "Cludwyd Grey yn ddwfn i fynyddoedd Eryri a’i gadw yng nghastell Dolbadarn.[[cite:b3h-brad-grey2,t1c-brad-157]] Gosodwyd ei bridwerth yn ddeng mil o farciau. Pan orchmynnodd cyngor y brenin drafodaethau yn Hydref 1402, noda Wylie, roeddent i’w cynnal ag Owain a’i Gyngor: roedd y gwrthryfel wedi troi’n llywodraeth, a Lloegr yn trafod â hi.[[cite:t1c-wylie-grey]] Bu’n rhaid i Grey werthu ei faenor Hertleigh yng Nghaint, rhoi ei fab hynaf yn wystl, ac addo na fyddai byth eto’n dwyn arfau yn erbyn Owain, ac ysgrifennodd y croniclwr Hardyng iddo gael ei adael mor dlawd ar hyd ei oes fel nad oedd ganddo nerth i ryfela.[[cite:b3h-brad-grey2]]",
        "## Arglwyddi a Pherchnogion",
        "Arhosodd y castell a’r arglwyddiaeth gyda theulu Grey, a wnaed yn ieirll Caint gan Edward IV, hyd nes i Richard, Iarll Caint, a gollasai ei ffortiwn yn gamblo, eu gwerthu i Harri VII.[[cite:cb11-pennant-ruthin,t1c-lewis-ruthin]] Prynodd Harri’r arglwyddiaeth yn 1508 a rhoi siarter i’r dref.[[cite:t3a-cpat-ruthin]] Rhoddodd Harri VIII y castell i’w fab Henry Fitzroy, Dug Richmond, a rhoddodd Elisabeth ef i Ambrose Dudley, Iarll Warwick; prydlesodd Iago I ef i Syr Francis Crane, a’i prynodd yn ddiweddarach.[[cite:t1c-lewis-ruthin]] Galwodd yr hynafiaethydd Camden Ruthun yn dref farchnad fwyaf yr holl Ddyffryn, yn llawn trigolion ac adeiladau, ac o 1535 roedd yn dref sirol.[[cite:t3a-cpat-ruthin]]",
        "## Gabriel Goodman o Ruthun",
        "Mab enwocaf Rhuthun yn y blynyddoedd hynny oedd Dr Gabriel Goodman, Deon Westminster. Mae Phillips yn ei gyfrif ymhlith Cymry oes Elisabeth a chanddynt les eu gwlad wrth galon, ac a helpodd i sicrhau Deddf 1563 i gyfieithu’r Beibl i’r Gymraeg yn ôl pob tebyg.[[cite:cb11-phil-goodman]] Rhoddodd clwystrau Westminster gartref i lawer o fyfyrwyr o Gymru, ac arhosodd William Morgan yno’n westai i Goodman tra oedd ei Feibl Cymraeg yn cael ei argraffu.[[cite:cb11-phil-goodman]] Roedd Camden yn ddyledus i Goodman am ei Britannia yn fwy nag i neb arall.[[cite:cb11-phil-goodman,cb11-pennant-ruthin]]",
        "Nid anghofiodd Goodman ei dref enedigol. Yn 1595 sefydlodd ysgol ramadeg yn Rhuthun a’i gwaddoli’n hael dan siarter gan Elisabeth, a chododd ysbyty i ddeuddeg o dlodion, â warden.[[cite:cb11-phil-goodman,cb11-pennant-ruthin]]",
        "## Carcharor yn y Castell",
        "Yn yr un blynyddoedd daliai’r castell un o wŷr dewraf yr oes. Ni fynnai Richard Gwyn, bardd ac athro ysgol a anwyd yn Llanidloes, o linach Bleddyn a fu’n rheoli Powys, ildio’r hen ffydd. Fe’i daliwyd ym Mehefin 1580 a’i gadw yng Nghastell Rhuthun.[[cite:g27-nce-gwyn]] Pan gariwyd ef mewn cadwyni i’r eglwys yn Wrecsam, ysgydwodd hwy mor uchel fel na ellid clywed y gweinidog. Ei eiriau olaf, pan fu farw dros ei ffydd, oedd ‘Iesu, trugarha wrthyf’, ac fe’i cofir fel merthyr cyntaf Cymru.[[cite:g27-nce-gwyn]]",
        "## Y Rhyfel Cartref",
        "Yn rhyfeloedd yr ail ganrif ar bymtheg daliwyd y castell dros Siarl I. Yn Hydref 1644 cyfarfu Syr Thomas Myddelton a’r Cyrnol Mytton yn Llangollen ac ymosod ar Gastell Rhuthun am ddeuddydd, ond methu â’i gipio a chilio.[[cite:b3i-lewis-denbigh,t1c-lewis-ruthin]] Yn 1645 aeth y Tywysog Maurice drwy’r dref ac archwilio’i garsiwn ar ei ffordd i Gaer.[[cite:t1c-lewis-ruthin]]",
        "Ym mis Chwefror 1646 daeth yr Uwchfrigadydd Mytton eto gyda llu cryf a gosod gwarchae.[[cite:t1c-lewis-ruthin,cb11-pennant-ruthin]] Daliodd y garsiwn allan am wythnosau. Cyfaddefodd Mytton ei hun wrth Lefarydd Tŷ’r Cyffredin fod darostwng Castell Rhuthun wedi costio mwy o amser a ffrwydron iddo nag a ddisgwyliai pan osododd y gwarchae gyntaf.[[cite:cb11-phil-ruthin]] Ysgrifennodd Phillips nad oedd cwymp Rhuthun yn dwyn dim anfri ar y Brenhinwyr a ofalai am y gaer.[[cite:cb11-phil-ruthin]]",
        "Yn y diwedd roedd gan Mytton gloddfa bron yn barod i’w thanio dan y muriau, a batrïau wedi’u codi i hanner canon a chylfarin. Ar 8 Ebrill cytunodd y dirprwy lywodraethwr, John Reynolds, ar amodau, a gorymdeithiodd y garsiwn allan ag anrhydedd.[[cite:cb11-phil-ruthin]] Roedd ganddynt fwyd am ddeufis arall o hyd.[[cite:cb11-phil-ruthin,cb11-pennant-ruthin]] Roedd Mytton am gael y castell yn gyfan, oherwydd hwn, meddai, oedd y lle hwylusaf i garsiwn yn holl Ogledd Cymru.[[cite:cb11-phil-ruthin]]",
        "Barnodd y Senedd yn wahanol. Yn 1648 gorchmynnwyd gwneud castell Rhuthun a chastell Rhuddlan yn ddiwerth i ryfel, a rhoddwyd y gwaith o dynnu Rhuthun i lawr i Simon Thelwall o Blas-y-Ward a llywodraethwr Dinbych.[[cite:cb11-phil-ruthin]] Torrwyd y llenfur, a chariwyd peth o’r cerrig ymaith i’r dref.[[cite:cb11-cadw-ruthin]]",
        "## Aileni’r Castell",
        "Wedi’r Adferiad prynwyd y castell a’i diroedd gan Syr Richard Myddelton o’r Waun.[[cite:t1c-lewis-ruthin,cb11-cadw-ruthin]] Pan ddaeth Pennant, crogai ei olion tlawd dros y llethr i’r gorllewin, darn neu ddau o dŵr yn gymysg â’r graig fyw o hyd.[[cite:cb11-pennant-ruthin]] O 1826 codwyd tŷ castellog newydd dros ran helaeth o’r beili isaf gan Frederick West, a throwyd adfeilion y beili uchaf yn erddi, a rhai ohonynt yn cael golwg gothig.[[cite:cb11-cadw-ruthin,t1c-lewis-ruthin]] Gwesty Castell Rhuthun yw’r tŷ hwnnw heddiw.[[cite:cb11-cadw-ruthin]]",
        "Gellir olrhain llawer o’r castell canoloesol o hyd. Saif tyrau’r porthdy, un ohonynt ddau lawr o uchder; rhed y llenfur o gwmpas y beili uchaf â thri thŵr crwn ar hyd ei ochr ogledd-orllewinol uchel; ac mae muriau’r neuadd yn dal i sefyll rhwng y tyrau.[[cite:cb11-cadw-ruthin]] Mae Cadw yn rhestru’r castell yn Radd I am ei bwysigrwydd eithriadol fel castell mawr canoloesol ar y ffin.[[cite:cb11-cadw-ruthin]]",
        "Yn y sgwâr islaw, lle cynhaliwyd y ffair yn 1400, codwyd y llys barn ffrâm bren o goed a dorrwyd yn 1421, a dechreuwyd Nantclwyd y Dre gerllaw yng ngaeaf 1434 i 1435.[[cite:g24-cpat-ruthin,g24-coflein-nantclwyd]] Fe’u codwyd mewn tref a losgwyd gan wŷr Owain, ac maent yn sefyll o hyd.",
        "## Rhagor i’w Ddarllen",
        "-> battle-ruthin.html | Rhuthun, 18 Medi 1400: yr ergyd gyntaf",
        "-> battle-lord-grey-taken.html | Dal yr Arglwydd Grey, 1402",
        "-> battle-the-vyrnwy.html | Efyrnwy, 24 Medi 1400",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "-> place-sycharth.html | Sycharth, llys Owain",
        "-> place-dolbadarn.html | Dolbadarn, lle cadwyd Grey",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd",
        "-> person-madog-ap-llywelyn.html | Madog ap Llywelyn a gwrthryfel 1294",
        "-> person-richard-gwyn.html | Richard Gwyn",
        "-> person-william-morgan.html | William Morgan a’r Beibl Cymraeg",
        "-> place-denbigh-castle.html | Castell Dinbych",
    ],
)


LONG["picton-castle"] = dict(
    en=[
        "Picton Castle stands in its own woods and parkland in Pembrokeshire, above the place where the two rivers Cleddau meet and run down to Milford Haven. It was built as a castle around 1300 and it is still a home today. Few castles anywhere can match its story, for it has passed down one family line, from the Wogans to the Dwnns and then to the Philippses, without a break, and for seven hundred years someone has lived within its walls.[[cite:cb11-cadw-picton,cb11-lewis-slebech]]",
        "|| Stands | In the parish of Slebech, above the meeting of the Cleddau rivers[[cite:cb11-lewis-slebech,cb11-cadw-picton]]",
        "|| Built | About 1300, thought to be by Sir John Wogan[[cite:cb11-cadw-picton]]",
        "|| Families | Wogan, then Dwnn (about 1420), then Philipps (about 1490)[[cite:cb11-cadw-picton]]",
        "|| Besieged | 1645, twice[[cite:cb11-phil-picton]]",
        "|| Listed | Grade I[[cite:cb11-cadw-picton]]",
        "## Above the Cleddau",
        "The castle lies in the parish of Slebech, near the northern bank of the Eastern Cleddau, about four miles east of Haverfordwest.[[cite:cb11-lewis-slebech]] Below it the two rivers join, and Cadw describes the castle standing in wide private grounds that look out over the meeting of the waters.[[cite:cb11-cadw-picton]]",
        "Richard Fenton, the Pembrokeshire historian, came to it by water, as he told in his book of 1811. He came up the Eastern Cleddau on the tide, landed by the ferry opposite Landshipping quay, and walked up through the woods. From that side, he wrote, the castle looked its best as part of a landscape, but to see it as a castle a visitor should come from the east, where the moat could still be traced, and ‘where nothing is wanting but the drawbridge and the portcullis’ to carry the mind back to the days of the Normans.[[cite:cb11-fenton-picton]]",
        "## William de Picton and the Wogans",
        "The first Picton was a motte and bailey, an earth and timber castle, at a place that guarded the English colony based on Pembroke.[[cite:cb11-cadw-picton]] Fenton and Lewis both say that the first lord was a knight called William de Picton, one of the followers of Arnulf de Montgomery, who came to Dyfed in the time of William Rufus, took this land as his share and gave it his own name.[[cite:cb11-fenton-picton,cb11-lewis-slebech]]",
        "The stone castle that stands today is thought to be the work of Sir John Wogan, who married the heiress of the Pictons. Wogan was one of the great men of his age: he was Justiciar of Ireland, ruling there for the king, from 1295 to 1313. He was probably building at Picton by 1302, when the records call him Dominus de Pyketon, the lord of Picton.[[cite:cb11-cadw-picton,cb11-fenton-picton]]",
        "## A Hall Among Five Towers",
        "Wogan built something unusual. Instead of a courtyard with towers round it, Picton is one solid block: a great hall raised over a vaulted ground floor, with five large half-round towers set against its sides and end, and two narrower towers at the east end guarding a gate with a portcullis. Around the whole ran an outer curtain wall. Cadw calls it ‘of unusual design, but planned on the concentric principle’, with two lines of defence.[[cite:cb11-cadw-picton]]",
        "Fenton saw the same plan: an oblong building flanked by great bastions, with a narrow end at the east between two smaller bastions, where the grand entrance with its portcullis had been, and a moat all round, crossed once by a drawbridge.[[cite:cb11-fenton-picton]] The earliest picture, a small drawing by Thomas Dineley of 1684, shows the old east gate into the ground floor, from which a stair led up to the hall, and the Buck brothers’ engraving of the eighteenth century shows the tall traceried windows of the hall.[[cite:cb11-cadw-picton]]",
        "Much of the medieval castle survives under the later rooms. Beneath the present entrance are the wall slots of the old portcullis, with cross-shaped loops behind them covering the passage, and a guard room on each side. The two east towers have stone vaults with eight ribs, and beneath the hall is a vaulted undercroft of six bays, with a great spiral stair beside the north-east tower.[[cite:cb11-cadw-picton]]",
        "## Wogan, Dwnn and Philipps",
        "From the Wogans the castle passed by marriage to the Dwnns about 1420, and from them, again by marriage, to the Philippses about 1490.[[cite:cb11-cadw-picton]] Fenton traced the line with care. Sir John Wogan married Joan, daughter and heir of Sir William de Picton; his great-grandson’s daughter Catherine married Owen Dwnn; their son Sir Henry Dwnn had a daughter Jane, and she married Sir Thomas Philipps of Cilsant, the first of his name to live at Picton.[[cite:cb11-fenton-picton]] Among the lords of the castle Fenton named Sir Henry Dwnn, ‘who fell fighting for his country’.[[cite:cb11-fenton-picton]]",
        "The Philippses were a family of Welsh descent. Fenton traced them back, through documents he trusted, to Cadifor Fawr, Cadifor the Great, one of the leading men of Dyfed, who was first lord of Blaen Cuch, near the source of the river Cuch, and then, by marriage, lord of Cilsant.[[cite:cb11-fenton-picton]] One of their forebears, Sir Aaron ap Rhys ap Bledri, served with Richard I in the Holy Land. An old seal bearing the lion rampant of the Philippses of Cilsant was dug up near the castle.[[cite:cb11-fenton-picton]] Sir Thomas Philipps of Cilsant was the father of John, the first baronet of the family.[[cite:cb11-lewis-slebech]]",
        "## Never Forfeited, Never Deserted",
        "This unbroken line is what Picton is famous for. Fenton thought it unmatched in Wales or England: a castle lived in without a break from the time of its first lord, by a regular line of lords of the place. He wrote with feeling.[[cite:cb11-fenton-picton]]",
        "> A castle (and I believe a solitary instance) never forfeited, never deserted, never vacant, that never knew a melancholy blank in its want of a master, from whose walls hospitality was never exiled | Richard Fenton, 1811[[cite:cb11-fenton-picton]]",
        "Lewis, writing in 1849, said the same in plainer words: the castle had been ‘inhabited without intermission since that remote period’.[[cite:cb11-lewis-slebech]] Cadw puts it more simply still: the seat of the Wogan, Dwnn and Philipps families ‘in a uniquely unbroken line’.[[cite:cb11-cadw-picton]]",
        "## The Civil War, 1645",
        "Picton is believed never to have been besieged until the Civil War.[[cite:cb11-cadw-picton]] Then, in 1645, it was taken twice in one year. Which side it was holding at first is told in two ways. Phillips, working from the newsbooks of the time, wrote that Picton, the seat of Sir Richard Philipps, was garrisoned for Parliament, Sir Richard being one of the few in the county who leaned that way.[[cite:cb11-phil-picton]] Fenton and Lewis, on the other hand, wrote that Sir Richard held it for the king.[[cite:cb11-fenton-picton,cb11-lewis-slebech]]",
        "In April 1645 the Royalist general Charles Gerard routed the Parliament’s forces before Newcastle Emlyn on the 23rd, and next day marched on Haverfordwest, which its garrison left as he came. Then he crossed the water to Picton. Phillips calls it ‘a great stronghold’, and says that those inside refused to yield and defended it bravely, until it was stormed and taken before midnight. Gerard lost nine soldiers, and an officer, Colonel Butler, was wounded.[[cite:cb11-phil-picton]] In the castle were found three barrels of powder, about 150 weapons, twelve trunks of silver plate and a large sum of money, and Sir Richard’s son and two daughters were made prisoners.[[cite:cb11-phil-picton]]",
        "By the late summer the tide had turned again. Major-General Rowland Laugharne cleared Pembrokeshire, and of all the Royalist garrisons only Carew, Manorbier and Picton were left. Carew and Manorbier fell early in September, but Picton, Phillips wrote, ‘was not so easily acquired’. Its garrison was stronger, and it held out through a siege of nearly three weeks before it was yielded to Laugharne on 20 September 1645.[[cite:cb11-phil-picton]] With that the whole county was cleared, and thanksgiving was ordered in all the churches of London.[[cite:cb11-phil-picton,b3i-laws]]",
        "## The Child at the Window",
        "Fenton heard a different account of how Picton came to be given up, kept in the family. In the lower storey of one of the towers was the nursery, with a small window that could still be seen in his day. A maid stood at it with the baby Erasmus Philipps in her arms when a trooper rode up with a letter. As she leaned out to take it, the soldier rose in his stirrups, snatched the child from her arms, and threatened his life unless the castle was surrendered, and to save the child it was given up.[[cite:cb11-fenton-picton]]",
        "A cruder story was told by the family’s enemies, that the governor had been dragged out of a window by the ears. Fenton searched for its source and could find nothing but some lines of the satirical poem Hudibras, which named no place and no person. He showed that the castle’s windows were too narrow for any man to be pulled through, and he set the story down as a party slur.[[cite:cb11-fenton-picton]] The castle escaped the destruction that ruined so many other fortresses of the war.[[cite:cb11-lewis-slebech]]",
        "## Sir John Philipps and the Welsh Schools",
        "The best remembered of all the lords of Picton is Sir John Philipps, the fourth baronet. At the castle he swept away most of the outer curtain wall in 1697 and built a raised causeway to a new entrance at the level of the hall.[[cite:cb11-cadw-picton]] But his great work was for the people of Wales. Fenton called him ‘that great and good man Sir John Philipps, whose marble too modestly records but half his worth’.[[cite:cb11-fenton-picton]]",
        "With John Pember, Sir John founded a school of the Society for Promoting Christian Knowledge at Laugharne. Its master in 1709 was a young curate called Griffith Jones.[[cite:f27b-dwb-gjones,f11b-dwb-gjones]] Sir John became his patron. On 27 July 1716 he made Griffith Jones rector of Llanddowror, and in 1718 the two men toured Wales, England and Scotland together, preaching. In 1720 Griffith Jones married Margaret Philipps, Sir John’s sister.[[cite:pv-gjones-dwb,f27b-dwb-gjones]]",
        "From Llanddowror Griffith Jones went on to found the circulating schools. They stayed three months in one place, usually in winter when farm work was slack, and taught people to read the Welsh Bible, with night schools for those who could not come by day.[[cite:pv-gjones-dwb]] By the report of 1761, in twenty-five years 3,495 schools had been held and more than 158,000 scholars taught.[[cite:f11b-dwb-gjones,td2611h-dwb-gjones]] So thousands of the Cymry learned to read the Bible in their own language, and the road to it ran through Picton.",
        "## The Georgian Hall",
        "The sixth baronet, another Sir John, remade the whole inside of the castle from about 1749. The architect is not known for certain; it may have been James Gibbs, who wrote to Sir John in 1752. The joiner James Rich planned the chapel in 1753, and the mason Henry Cheere made the fireplaces. All the plasterwork, panelling and joinery was renewed, sash windows put in, and the grounds laid out again.[[cite:cb11-cadw-picton]]",
        "The great hall is the finest room of those years. Its walls are divided into panels, with deep round-headed windows and a Doric frieze, and at its east end a gallery stands on columns. The floor is of white marble set with small black squares, and the chimneypiece by Cheere has a carving of cherubs shearing sheep.[[cite:cb11-cadw-picton]] Fenton saw the hall as ‘a cube of noble dimensions’, with an organ in the gallery and, beyond it, a chapel ‘handsomely wainscotted with mahogany’, and a portrait of Sir Robert Walpole on the wall.[[cite:cb11-fenton-picton]]",
        "In the south-east tower is the library, a round room in which all the bookcases are cut to the curve, and above it was what Fenton called ‘an elegant breakfasting room’, with windows nine feet deep through the old walls, looking out over the meeting of the Cleddau rivers.[[cite:cb11-cadw-picton,cb11-fenton-picton]]",
        "## Lord Milford’s Wing",
        "About 1801 Lord Milford pulled down the west tower and put up a large four-storey wing in its place, with two great rooms on the level of the hall, a dining room and a drawing room. Fenton admired the rooms but wished the outside had been made to match the old castle.[[cite:cb11-cadw-picton,cb11-fenton-picton]] In the dining room a chimneypiece by Cheere shows cherubs skating on ice.[[cite:cb11-cadw-picton]]",
        "Fenton walked round the grounds with care. He found vast gardens and hot houses, a park full of fine trees, and a walk that wound through the hanging wood above the estuary, with seats and a hermitage. On a point of land above the river was an old fortified camp called Castle Lake, and on the highest spot in the park, at the end of an avenue facing the castle door, stood a belvedere with a view over the whole county.[[cite:cb11-fenton-picton]]",
        "Lord Milford’s heir, R. B. P. Philipps, had the Haverfordwest architect Thomas Rowlands give the castle a Norman look in the late 1820s, with a round-arched doorway at the east entrance and a broad terrace with sweeping steps.[[cite:cb11-cadw-picton]] He was made a baronet in 1828 and Lord Milford in 1847.[[cite:cb11-lewis-slebech]] In 1960–63 the hall was given a new roof under the architect Donald Insall.[[cite:cb11-cadw-picton]]",
        "## A Castle Still Lived In",
        "Cadw lists Picton at Grade I, as a castle placed with care in the defences of the earldom of Pembroke, which keeps its medieval form and holds Georgian and Regency rooms of exceptionally high quality.[[cite:cb11-cadw-picton]] Its stone is the local limestone, roughly coursed, and its roofs of slate are hidden behind battlements in the local fashion.[[cite:cb11-cadw-picton]]",
        "Seven hundred years after Sir John Wogan began it, Picton is still what Fenton saw: a castle in the middle of its own woods, looking down over its lands to the inland sea of the Haven, never left empty, and linked by its most famous lord to the schools that taught Wales to read.",
        "## More to Read",
        "-> person-griffith-jones.html | Griffith Jones of Llanddowror",
        "-> place-llanddowror.html | Llanddowror",
        "-> place-carew-castle.html | Carew Castle",
        "-> place-manorbier-castle.html | Manorbier Castle",
        "-> place-llawhaden-castle.html | Llawhaden Castle",
        "-> place-penfro.html | Pembroke Castle",
    ],
    cy=[
        "Saif Castell Pictwn yn ei goedydd a’i barcdir ei hun yn Sir Benfro, uwchben y man lle mae dwy afon Cleddau’n cwrdd ac yn llifo i lawr i Aberdaugleddau. Fe’i codwyd yn gastell tua 1300 ac mae’n gartref o hyd heddiw. Ychydig o gestyll yn unman sy’n debyg iddo, oherwydd mae wedi mynd i lawr un llinach deuluol, o deulu Wogan i deulu Dwnn ac yna i deulu Philipps, heb doriad, ac am saith gan mlynedd mae rhywun wedi byw o fewn ei furiau.[[cite:cb11-cadw-picton,cb11-lewis-slebech]]",
        "|| Ei leoliad | Ym mhlwyf Slebets, uwchben cymer afonydd Cleddau[[cite:cb11-lewis-slebech,cb11-cadw-picton]]",
        "|| Ei godi | Tua 1300, gan Syr John Wogan yn ôl y gred[[cite:cb11-cadw-picton]]",
        "|| Teuluoedd | Wogan, yna Dwnn (tua 1420), yna Philipps (tua 1490)[[cite:cb11-cadw-picton]]",
        "|| Gwarchaeau | 1645, ddwywaith[[cite:cb11-phil-picton]]",
        "|| Rhestru | Gradd I[[cite:cb11-cadw-picton]]",
        "## Uwchben y Cleddau",
        "Saif y castell ym mhlwyf Slebets, ger glan ogleddol Cleddau Ddu, tua phedair milltir i’r dwyrain o Hwlffordd.[[cite:cb11-lewis-slebech]] Islaw iddo mae’r ddwy afon yn uno, ac mae Cadw yn disgrifio’r castell yn sefyll mewn tiroedd preifat eang sy’n edrych allan dros gymer y dyfroedd.[[cite:cb11-cadw-picton]]",
        "Daeth Richard Fenton, hanesydd Sir Benfro, ato ar ddŵr, fel yr adroddodd yn ei lyfr yn 1811. Daeth i fyny Cleddau Ddu gyda’r llanw, glanio wrth y fferi gyferbyn â chei Landshipping, a cherdded i fyny drwy’r coed. O’r ochr honno, ysgrifennodd, edrychai’r castell ar ei orau fel rhan o dirlun, ond i’w weld fel castell dylai ymwelydd ddod o’r dwyrain, lle gellid olrhain y ffos o hyd, a lle nad oedd eisiau dim ond y bont godi a’r ddôr gwymp i gario’r meddwl yn ôl i ddyddiau’r Normaniaid.[[cite:cb11-fenton-picton]]",
        "## William de Picton a Theulu Wogan",
        "Mwnt a beili oedd y Pictwn cyntaf, castell o bridd a phren, mewn man a warchodai’r wladfa Seisnig a oedd â’i chanolfan ym Mhenfro.[[cite:cb11-cadw-picton]] Dywed Fenton a Lewis ill dau mai marchog o’r enw William de Picton oedd yr arglwydd cyntaf, un o ddilynwyr Arnulf de Montgomery, a ddaeth i Ddyfed yn amser Wiliam Rufus, cymryd y tir hwn yn gyfran iddo a rhoi ei enw ei hun arno.[[cite:cb11-fenton-picton,cb11-lewis-slebech]]",
        "Credir mai gwaith Syr John Wogan, a briododd aeres teulu Picton, yw’r castell carreg sy’n sefyll heddiw. Roedd Wogan yn un o wŷr mawr ei oes: bu’n Ustus Iwerddon, yn rheoli yno dros y brenin, o 1295 hyd 1313. Roedd yn codi ym Mhictwn erbyn 1302 yn ôl pob tebyg, pan mae’r cofnodion yn ei alw’n Dominus de Pyketon, arglwydd Pictwn.[[cite:cb11-cadw-picton,cb11-fenton-picton]]",
        "## Neuadd Ymhlith Pum Tŵr",
        "Cododd Wogan rywbeth anarferol. Yn lle cwrt a thyrau o’i gwmpas, un bloc cadarn yw Pictwn: neuadd fawr wedi’i chodi uwchben llawr isaf bwaog, â phum tŵr mawr hanner crwn yn erbyn ei hochrau a’i phen, a dau dŵr culach ar y pen dwyreiniol yn gwarchod porth â dôr gwymp. O gwmpas y cyfan rhedai llenfur allanol. Mae Cadw yn ei alw’n gynllun anarferol ond ar yr egwyddor gydganol, â dwy linell o amddiffyn.[[cite:cb11-cadw-picton]]",
        "Gwelodd Fenton yr un cynllun: adeilad hirgul â thyrau mawr ar ei ochrau, a phen cul ar y dwyrain rhwng dau dŵr llai, lle bu’r fynedfa fawr â’i dôr gwymp, a ffos o’i gwmpas i gyd, a groesid gynt gan bont godi.[[cite:cb11-fenton-picton]] Mae’r llun cynharaf, darlun bach gan Thomas Dineley o 1684, yn dangos yr hen borth dwyreiniol i’r llawr isaf, ac o hwnnw arweiniai grisiau i fyny i’r neuadd, ac mae ysgythriad y brodyr Buck o’r ddeunawfed ganrif yn dangos ffenestri uchel addurnedig y neuadd.[[cite:cb11-cadw-picton]]",
        "Erys llawer o’r castell canoloesol dan yr ystafelloedd diweddarach. O dan y fynedfa bresennol mae rhigolau’r hen ddôr gwymp yn y mur, a thyllau saethu ar ffurf croes y tu ôl iddynt yn gwylio’r dramwyfa, ac ystafell warchod ar bob ochr. Mae gan y ddau dŵr dwyreiniol gladdgelloedd carreg ag wyth asen, ac o dan y neuadd mae croglofft isaf bwaog o chwe bae, â grisiau tro mawr wrth y tŵr gogledd-ddwyreiniol.[[cite:cb11-cadw-picton]]",
        "## Wogan, Dwnn a Philipps",
        "O deulu Wogan aeth y castell drwy briodas i deulu Dwnn tua 1420, ac oddi wrthynt hwy, drwy briodas eto, i deulu Philipps tua 1490.[[cite:cb11-cadw-picton]] Olrheiniodd Fenton y llinach yn ofalus. Priododd Syr John Wogan Joan, merch ac aeres Syr William de Picton; priododd Catrin, merch ei or-ŵyr, Owain Dwnn; roedd gan eu mab Syr Harri Dwnn ferch o’r enw Siân, a phriododd hi Syr Thomas Philipps o Gilsant, y cyntaf o’i enw i fyw ym Mhictwn.[[cite:cb11-fenton-picton]] Ymhlith arglwyddi’r castell enwodd Fenton Syr Harri Dwnn, a syrthiodd yn ymladd dros ei wlad.[[cite:cb11-fenton-picton]]",
        "Teulu o dras Gymreig oedd teulu Philipps. Olrheiniodd Fenton hwy, drwy ddogfennau yr ymddiriedai ynddynt, i Gadifor Fawr, un o wŷr blaenllaw Dyfed, a oedd yn gyntaf yn arglwydd Blaen Cuch, ger tarddiad afon Cuch, ac wedyn, drwy briodas, yn arglwydd Cilsant.[[cite:cb11-fenton-picton]] Gwasanaethodd un o’u hynafiaid, Syr Aaron ap Rhys ap Bledri, gyda Richard I yn y Wlad Sanctaidd. Cloddiwyd hen sêl â llew rampant teulu Philipps Cilsant arni ger y castell.[[cite:cb11-fenton-picton]] Syr Thomas Philipps o Gilsant oedd tad John, barwnig cyntaf y teulu.[[cite:cb11-lewis-slebech]]",
        "## Heb ei Fforffedu, Heb ei Adael",
        "Y llinach ddi-dor hon yw enwogrwydd Pictwn. Tybiai Fenton nad oedd ei debyg yng Nghymru na Lloegr: castell y bu pobl yn byw ynddo’n ddi-dor o amser ei arglwydd cyntaf, gan linach reolaidd o arglwyddi’r lle. Ysgrifennodd yn deimladwy.[[cite:cb11-fenton-picton]]",
        "> A castle (and I believe a solitary instance) never forfeited, never deserted, never vacant, that never knew a melancholy blank in its want of a master, from whose walls hospitality was never exiled | Richard Fenton, 1811[[cite:cb11-fenton-picton]]",
        "Dywedodd Lewis, yn 1849, yr un peth mewn geiriau plaenach: bu pobl yn byw yn y castell yn ddi-dor ers y cyfnod pell hwnnw.[[cite:cb11-lewis-slebech]] Mae Cadw yn ei ddweud yn symlach fyth: cartref teuluoedd Wogan, Dwnn a Philipps mewn llinach ddi-dor unigryw.[[cite:cb11-cadw-picton]]",
        "## Y Rhyfel Cartref, 1645",
        "Credir na fu Pictwn dan warchae erioed cyn y Rhyfel Cartref.[[cite:cb11-cadw-picton]] Yna, yn 1645, fe’i cipiwyd ddwywaith mewn blwyddyn. Mae dwy ffordd o adrodd pa ochr a’i daliai gyntaf. Ysgrifennodd Phillips, gan weithio o bapurau newydd y cyfnod, fod gan Bictwn, cartref Syr Richard Philipps, garsiwn dros y Senedd, gan fod Syr Richard yn un o’r ychydig yn y sir a ogwyddai’r ffordd honno.[[cite:cb11-phil-picton]] Ysgrifennodd Fenton a Lewis, ar y llaw arall, mai dros y brenin y daliai Syr Richard ef.[[cite:cb11-fenton-picton,cb11-lewis-slebech]]",
        "Yn Ebrill 1645 trechodd y cadfridog Brenhinol Charles Gerard luoedd y Senedd o flaen Castellnewydd Emlyn ar y 23ain, a thrannoeth gorymdeithio ar Hwlffordd, a adawyd gan ei garsiwn wrth iddo ddod. Yna croesodd y dŵr i Bictwn. Mae Phillips yn ei alw’n amddiffynfa fawr, ac yn dweud i’r rhai oddi mewn wrthod ildio a’i amddiffyn yn ddewr, nes ei gymryd drwy ymosodiad cyn hanner nos. Collodd Gerard naw milwr, a chlwyfwyd swyddog, y Cyrnol Butler.[[cite:cb11-phil-picton]] Yn y castell cafwyd tair casgen o bowdr, tua 150 o arfau, deuddeg cist o lestri arian a swm mawr o arian, a gwnaed mab Syr Richard a’i ddwy ferch yn garcharorion.[[cite:cb11-phil-picton]]",
        "Erbyn diwedd yr haf roedd y llanw wedi troi eto. Cliriodd yr Uwchfrigadydd Rowland Laugharne Sir Benfro, ac o’r holl garsiynau Brenhinol dim ond Caeriw, Maenorbŷr a Phictwn oedd ar ôl. Syrthiodd Caeriw a Maenorbŷr ddechrau Medi, ond nid mor hawdd yr enillwyd Pictwn, meddai Phillips. Roedd ei garsiwn yn gryfach, a daliodd allan drwy warchae o bron dair wythnos cyn ei ildio i Laugharne ar 20 Medi 1645.[[cite:cb11-phil-picton]] Gyda hynny cliriwyd y sir gyfan, a gorchmynnwyd diolchgarwch yn holl eglwysi Llundain.[[cite:cb11-phil-picton,b3i-laws]]",
        "## Y Plentyn wrth y Ffenestr",
        "Clywodd Fenton hanes gwahanol am sut yr ildiwyd Pictwn, a gadwyd yn y teulu. Yn llawr isaf un o’r tyrau roedd y feithrinfa, â ffenestr fach y gellid ei gweld o hyd yn ei ddydd ef. Safai morwyn wrthi â’r baban Erasmus Philipps yn ei breichiau pan farchogodd milwr ati â llythyr. Wrth iddi bwyso allan i’w gymryd, cododd y milwr yn ei warthol, cipio’r plentyn o’i breichiau, a bygwth ei fywyd oni ildid y castell, ac i achub y plentyn fe’i rhoddwyd i fyny.[[cite:cb11-fenton-picton]]",
        "Adroddai gelynion y teulu stori fwy amrwd, i’r llywodraethwr gael ei lusgo allan drwy ffenestr gerfydd ei glustiau. Chwiliodd Fenton am ei tharddiad ac ni chafodd ddim ond rhai llinellau o’r gerdd ddychan Hudibras, nad enwai na lle na pherson. Dangosodd fod ffenestri’r castell yn rhy gul i dynnu neb drwyddynt, a chyfrifodd y stori’n enllib plaid.[[cite:cb11-fenton-picton]] Dihangodd y castell rhag y dinistr a ddifethodd gynifer o gaerau eraill y rhyfel.[[cite:cb11-lewis-slebech]]",
        "## Syr John Philipps a’r Ysgolion Cymraeg",
        "Y gorau ei gof o holl arglwyddi Pictwn yw Syr John Philipps, y pedwerydd barwnig. Yn y castell ysgubodd ymaith y rhan fwyaf o’r llenfur allanol yn 1697 a chodi sarn uchel at fynedfa newydd ar lefel y neuadd.[[cite:cb11-cadw-picton]] Ond dros bobl Cymru y bu ei waith mawr. Galwodd Fenton ef yn ‘y gŵr mawr a da hwnnw Syr John Philipps’, nad oedd ei gofeb farmor yn cofnodi ond hanner ei werth, a hynny’n rhy wylaidd.[[cite:cb11-fenton-picton]]",
        "Gyda John Pember, sefydlodd Syr John ysgol y Gymdeithas er Taenu Gwybodaeth Gristnogol yn Nhalacharn. Ei hathro yn 1709 oedd curad ifanc o’r enw Griffith Jones.[[cite:f27b-dwb-gjones,f11b-dwb-gjones]] Daeth Syr John yn noddwr iddo. Ar 27 Gorffennaf 1716 gwnaeth Griffith Jones yn rheithor Llanddowror, ac yn 1718 teithiodd y ddau ddyn drwy Gymru, Lloegr a’r Alban gyda’i gilydd yn pregethu. Yn 1720 priododd Griffith Jones Margaret Philipps, chwaer Syr John.[[cite:pv-gjones-dwb,f27b-dwb-gjones]]",
        "O Landdowror aeth Griffith Jones ymlaen i sefydlu’r ysgolion cylchynol. Arhosent dri mis mewn un lle, yn y gaeaf fel arfer pan oedd gwaith y fferm yn llac, a dysgu pobl i ddarllen y Beibl Cymraeg, ag ysgolion nos i’r rhai na allai ddod yn y dydd.[[cite:pv-gjones-dwb]] Yn ôl adroddiad 1761, mewn pum mlynedd ar hugain cynhaliwyd 3,495 o ysgolion a dysgwyd dros 158,000 o ddisgyblion.[[cite:f11b-dwb-gjones,td2611h-dwb-gjones]] Felly dysgodd miloedd o’r Cymry ddarllen y Beibl yn eu hiaith eu hunain, ac roedd y ffordd at hynny’n rhedeg drwy Bictwn.",
        "## Y Neuadd Sioraidd",
        "Ailwnaeth y chweched barwnig, Syr John arall, du mewn y castell i gyd o tua 1749. Nid yw’r pensaer yn hysbys i sicrwydd; efallai mai James Gibbs ydoedd, a ysgrifennodd at Syr John yn 1752. Cynlluniodd y saer James Rich y capel yn 1753, a gwnaeth y saer maen Henry Cheere y lleoedd tân. Adnewyddwyd yr holl waith plastr, y paneli a’r gwaith coed, gosodwyd ffenestri codi, ac ail-luniwyd y tiroedd.[[cite:cb11-cadw-picton]]",
        "Y neuadd fawr yw ystafell orau’r blynyddoedd hynny. Rhennir ei muriau’n baneli, â ffenestri dwfn â phennau crwn a ffris Dorig, ac ar ei phen dwyreiniol saif oriel ar golofnau. Mae’r llawr o farmor gwyn a sgwariau bach du ynddo, ac ar y lle tân gan Cheere mae cerfiad o gerwbiaid yn cneifio defaid.[[cite:cb11-cadw-picton]] Gwelodd Fenton y neuadd fel ciwb o faint urddasol, ag organ yn yr oriel, a thu hwnt iddi gapel wedi’i banelu’n hardd â mahogani, a phortread o Syr Robert Walpole ar y mur.[[cite:cb11-fenton-picton]]",
        "Yn y tŵr de-ddwyreiniol mae’r llyfrgell, ystafell gron lle mae’r cypyrddau llyfrau i gyd wedi’u torri i’r tro, ac uwch ei phen roedd yr hyn a alwai Fenton yn ystafell frecwast gain, â ffenestri naw troedfedd o ddyfnder drwy’r hen furiau, yn edrych allan dros gymer afonydd Cleddau.[[cite:cb11-cadw-picton,cb11-fenton-picton]]",
        "## Adain yr Arglwydd Milford",
        "Tua 1801 tynnodd yr Arglwydd Milford y tŵr gorllewinol i lawr a chodi adain fawr bedwar llawr yn ei le, â dwy ystafell fawr ar lefel y neuadd, ystafell fwyta ac ystafell groeso. Edmygai Fenton yr ystafelloedd ond dymunai i’r tu allan gael ei wneud i gyd-fynd â’r hen gastell.[[cite:cb11-cadw-picton,cb11-fenton-picton]] Yn yr ystafell fwyta mae lle tân gan Cheere yn dangos cerwbiaid yn sglefrio ar iâ.[[cite:cb11-cadw-picton]]",
        "Cerddodd Fenton o gwmpas y tiroedd yn ofalus. Cafodd erddi a thai gwydr helaeth, parc yn llawn coed braf, a llwybr a ddolennai drwy’r goedwig ar y llethr uwchben yr aber, â seddau a meudwyfa. Ar bentir uwchben yr afon roedd hen wersyll caerog o’r enw Castle Lake, ac ar y man uchaf yn y parc, ym mhen rhodfa’n wynebu drws y castell, safai tŵr gwylio â golwg dros y sir gyfan.[[cite:cb11-fenton-picton]]",
        "Trefnodd etifedd yr Arglwydd Milford, R. B. P. Philipps, i’r pensaer Thomas Rowlands o Hwlffordd roi golwg Normanaidd i’r castell ddiwedd yr 1820au, â drws bwa crwn wrth y fynedfa ddwyreiniol a theras llydan â grisiau ysgubol.[[cite:cb11-cadw-picton]] Fe’i gwnaed yn farwnig yn 1828 ac yn Arglwydd Milford yn 1847.[[cite:cb11-lewis-slebech]] Yn 1960–63 cafodd y neuadd do newydd dan y pensaer Donald Insall.[[cite:cb11-cadw-picton]]",
        "## Castell y Mae Pobl yn Byw Ynddo o Hyd",
        "Mae Cadw yn rhestru Pictwn yn Radd I, fel castell a osodwyd yn ofalus yn amddiffynfeydd iarllaeth Penfro, sy’n cadw ei ffurf ganoloesol ac yn dal ystafelloedd Sioraidd a Rhaglywiaeth o safon eithriadol o uchel.[[cite:cb11-cadw-picton]] Ei garreg yw’r calchfaen lleol, mewn haenau garw, a chuddir ei doeau llechi y tu ôl i fylchfuriau yn y dull lleol.[[cite:cb11-cadw-picton]]",
        "Saith gan mlynedd wedi i Syr John Wogan ei ddechrau, mae Pictwn o hyd yr hyn a welodd Fenton: castell yng nghanol ei goedydd ei hun, yn edrych i lawr dros ei diroedd at fôr mewndirol yr Aberdaugleddau, heb ei adael yn wag erioed, ac wedi’i gysylltu drwy ei arglwydd enwocaf â’r ysgolion a ddysgodd Gymru i ddarllen.",
        "## Rhagor i’w Ddarllen",
        "-> person-griffith-jones.html | Griffith Jones, Llanddowror",
        "-> place-llanddowror.html | Llanddowror",
        "-> place-carew-castle.html | Castell Caeriw",
        "-> place-manorbier-castle.html | Castell Maenorbŷr",
        "-> place-llawhaden-castle.html | Castell Llawhaden",
        "-> place-penfro.html | Castell Penfro",
    ],
)


LONG["ruperra-castle"] = dict(
    en=[
        "Ruperra Castle stands on high ground above the Rhymney valley, between Caerphilly and Newport, in the woods near the village of Draethen. It looks like a castle, with round towers at its four corners and battlements along its walls, but it was built as a great house, about 1626, by Sir Thomas Morgan. It was one of the last houses in Wales to be built in the shape of a castle, and in the summer of 1645 a king stayed under its roof. Today it is a roofless shell, but it is still counted among the most important Renaissance houses in south Wales.[[cite:cb11-cadw-ruperra,cb11-phil-ruperra]]",
        "|| Built | About 1626, by Sir Thomas Morgan[[cite:cb11-cadw-ruperra]]",
        "|| Plan | A square house with a round tower at each corner[[cite:cb11-cadw-ruperra]]",
        "|| Royal guest | Charles I, 25–29 July 1645[[cite:cb11-phil-ruperra]]",
        "|| Fires | 1785 and December 1941[[cite:cb11-cadw-ruperra]]",
        "|| Listed | Grade II*, and a scheduled monument[[cite:cb11-cadw-ruperra]]",
        "## On the Hill Above the Rhymney",
        "The house stands about a mile and a half east of Rudry church, on high ground above the valley of the river Rhymney. It is reached by a private drive west of the lane between Michaelston-y-Fedw and Draethen.[[cite:cb11-cadw-ruperra]] It was built to be seen. When the traveller William Coxe stood on the old hillfort of Pen y Park Newydd in Monmouthshire around 1800 and looked out over the country, he picked out, to the north-west, ‘the castellated mansion and rich groves of Ruperra, connected with the chain of hills in Glamorganshire’.[[cite:cb11-coxe-ruperra]]",
        "## Sir Thomas Morgan’s Castle",
        "Ruperra was built about 1626 by Sir Thomas Morgan, steward to the Earl of Pembroke.[[cite:cb11-cadw-ruperra]] Over his front door he set two coats of arms side by side: the arms of the Earls of Pembroke on the left, and the arms of the Morgans on the right.[[cite:cb11-cadw-ruperra]]",
        "Cadw calls the house ‘the latest example of the Elizabethan and Jacobean court taste for castellated mansions’. In the reigns of Elizabeth and James I great men liked to build houses that looked like castles, with towers and battlements, though they were meant for living in, not for war. Ruperra’s square plan, with a tower at each corner, is much like Wollaton Hall in Nottinghamshire, of about 1580, and Lulworth Castle in Dorset, of about 1608.[[cite:cb11-cadw-ruperra]]",
        "## Brick, Stone and Glass",
        "The house was built with care and at great cost. Its walls were of brick and stone, rendered over on the outside, and brick was used so widely that Ruperra is one of the earliest brick buildings in Glamorgan.[[cite:cb11-cadw-ruperra]] It rose three storeys high, roughly square, with five bays of windows on each side between the round corner towers. The windows were large, with stone mullions, stepped so that the middle light was the tallest, and each row grew a little shorter towards the top of the house.[[cite:cb11-cadw-ruperra]]",
        "The front faced south. In the middle stood a porch two storeys high, built of fine Bath stone and richly carved. Its round-headed doorway stands between two niches with shell-shaped heads, and above it are carved friezes, a cornice and broken pediments over the two coats of arms. Higher still is a small temple front with Ionic columns, framing a royal coat of arms, probably that of Charles I.[[cite:cb11-cadw-ruperra]] The carving has worn away over the centuries, but the porch still shows how proud the builder was of his new house.",
        "Inside, the great hall was on the first floor, to the east of the porch, and two dressed stone doorways from its screens passage still survive. Below, on the north side, was the kitchen, with a large fireplace and doors leading to an inner kitchen and a pantry.[[cite:cb11-cadw-ruperra]]",
        "## A King After Naseby",
        "In June 1645 Charles I was defeated at Naseby, and he turned to Wales, where he hoped to raise a new army. That summer he went from house to house in the south: to Raglan, to Cardiff, to the house of Sir William Morgan in Monmouthshire, and to Mr Moore’s house at Crick.[[cite:cb11-phil-ruperra]] On 24 July he came to the Black Rock by the Severn, meaning to cross over towards Bristol, but the gentlemen of Wales begged him earnestly to stay, and the news that Bridgwater had fallen kept him on the Welsh side.[[cite:cb11-phil-ruperra]]",
        "So he came to Ruperra. Phillips, who worked from the diaries kept by men in the king’s company, found that Charles was at Ruperra as the guest of Sir Philip Morgan from 25 to 29 July 1645.[[cite:cb11-phil-ruperra]] One of those diaries has a short entry for the Sunday.",
        "> Sunday, July 27, 1645. His Matie lay at Ruperrie, a faire seate of Mr. Morgan | A diary of the king’s march, printed by Phillips[[cite:cb11-phil-ruperra]]",
        "On the same day, the diary adds, the castle of Abergavenny was burned and its garrison drawn out.[[cite:cb11-phil-ruperra]] It was said of Ruperra at that time that it was one of the few houses fit for a king.[[cite:cb11-cadw-ruperra]]",
        "## The Men of Glamorgan Speak Out",
        "What happened next shows the spirit of the people of Glamorgan. They had suffered badly under the king’s general in south Wales, Charles Gerard, whose troops had taken money and goods without mercy. Now the men of the county gathered in their thousands, four thousand of them, not to march for the king but to put their grievances before him, and some of the leading gentlemen of the county stood with them.[[cite:cb11-phil-ruperra]]",
        "On Tuesday 29 July the king rode from Ruperra to Cardiff, dined at the castle, and in the afternoon went out to meet the countrymen at St Fagans. The gentry were there on horseback, and the people were drawn up in battle order, with horsemen on the wings and a reserve behind.[[cite:cb11-phil-ruperra]] The king had not expected such a show.",
        "The men of Glamorgan made their demands plainly. They asked that the governor of Cardiff be removed and a Welshman put in his place, that they might choose their own officers, and that the heavy payments Gerard had demanded be forgiven.[[cite:cb11-phil-ruperra]] The king gave them a gracious answer and promised all their reasonable requests, but they would not take a promise alone; they wanted to see the changes made.[[cite:cb11-phil-ruperra]]",
        "Then one man, bolder than the rest, stepped forward and told the king to his face that they did not trust his promises. He reminded him that the county had been given a warrant under the Great Seal for a payment of £800 a month, and that within a week Gerard had brought out another warrant, signed by the king, for twice as much.[[cite:cb11-phil-ruperra]] The king went back to Cardiff that night, and the countrymen slept out in the open air.[[cite:cb11-phil-ruperra]] It was a rare day, when the plain people of a Welsh county stood before a king and asked for a Welshman to command them.",
        "## The Morgans of Machen and Tredegar",
        "In the early eighteenth century Ruperra was sold to the Morgans of Machen and Tredegar, the great family of that part of Wales.[[cite:cb11-cadw-ruperra]] Coxe read their story on the tablets in Machen church, where the family were buried. John Morgan, a son of Thomas Morgan of Machen and Tredegar, became a merchant in London and made a large fortune, then bought Ruperra and retired there, and died in 1715.[[cite:cb11-coxe-ruperra]]",
        "He left Ruperra to his nephew, another John Morgan, who was lord lieutenant of Monmouthshire and Brecknockshire and member of Parliament for Monmouthshire, and who died in 1719, aged fifty. His son, Sir William Morgan, born in 1701, was made a Knight of the Bath in 1725 and married Lady Rachel Cavendish, daughter of the Duke of Devonshire. He died young, in 1731, and his tablet in Machen church calls him ‘humane, courteous, and benevolent’, a lover of his neighbours, compassionate and charitable.[[cite:cb11-coxe-ruperra]]",
        "From 1782 the family lived mainly at Tredegar House, near Newport, and Ruperra became the home of the heir to the estate.[[cite:cb11-cadw-ruperra]] In Coxe’s day that was Charles Morgan of Ruperra, the son of Sir Charles Gould, who had taken the name Morgan through his wife Jane, the heiress of Tredegar.[[cite:cb11-coxe-ruperra]] The estate was rich in more than land. Coxe found a man called Edward Jones working mines of lead, calamine and coal in Machen hill as a tenant of Mr Morgan of Ruperra, with a railway that carried the wagons up and down the steep valley side.[[cite:cb11-coxe-ruperra]]",
        "## Fire and Rebuilding, 1785",
        "In 1785 Ruperra was badly damaged by fire. It was rebuilt by the architect Thomas Hardwick, who took away the small gables along the south and east fronts and gave the house the battlements it has today, so that it looked even more like a castle than before.[[cite:cb11-cadw-ruperra]] Coxe, who passed by on his way from Caerphilly, saw it in its new form a few years later.[[cite:cb11-coxe-ruperra]]",
        "## The Last Years",
        "The Morgans lived at Ruperra into the early twentieth century. After 1909 Commander Courtenay Morgan added porches on the east and west sides, but by the 1920s the house was used only now and then.[[cite:cb11-cadw-ruperra]] In 1941, after Dunkirk, soldiers were billeted there. In December of that year fire broke out and gutted the house, and it has stood empty ever since.[[cite:cb11-cadw-ruperra]] In 1982 part of the south-east tower fell.[[cite:cb11-cadw-ruperra]]",
        "Even as a ruin, Ruperra is highly valued. Cadw lists it at Grade II* as ‘one of the most important Renaissance houses in South Wales’, and it is also a scheduled monument.[[cite:cb11-cadw-ruperra]] The walls still stand to their full height, with their towers at the corners and the carved porch facing south, high above the Rhymney, where a king once stayed and where the men of Glamorgan were gathering to speak their minds.",
        "## More to Read",
        "-> place-rhaglan.html | Raglan Castle, where Charles I stayed in 1645",
        "-> place-caerffili.html | Caerphilly Castle",
        "-> battle-st-fagans.html | The battle of St Fagans, 1648",
        "-> place-castell-coch.html | Castell Coch",
    ],
    cy=[
        "Saif Castell Rhiwperra ar dir uchel uwchben dyffryn Rhymni, rhwng Caerffili a Chasnewydd, yn y coed ger pentref y Draethen. Mae’n edrych fel castell, â thyrau crwn ar ei bedair congl a bylchfuriau ar hyd ei furiau, ond fe’i codwyd yn dŷ mawr, tua 1626, gan Syr Thomas Morgan. Roedd yn un o’r tai olaf yng Nghymru a godwyd ar lun castell, ac yn haf 1645 arhosodd brenin dan ei do. Heddiw cragen heb do ydyw, ond fe’i cyfrifir o hyd ymhlith tai Dadeni pwysicaf de Cymru.[[cite:cb11-cadw-ruperra,cb11-phil-ruperra]]",
        "|| Ei godi | Tua 1626, gan Syr Thomas Morgan[[cite:cb11-cadw-ruperra]]",
        "|| Cynllun | Tŷ sgwâr â thŵr crwn ar bob congl[[cite:cb11-cadw-ruperra]]",
        "|| Gwestai brenhinol | Siarl I, 25–29 Gorffennaf 1645[[cite:cb11-phil-ruperra]]",
        "|| Tanau | 1785 a Rhagfyr 1941[[cite:cb11-cadw-ruperra]]",
        "|| Rhestru | Gradd II*, a heneb gofrestredig[[cite:cb11-cadw-ruperra]]",
        "## Ar y Bryn uwchben Rhymni",
        "Saif y tŷ tua milltir a hanner i’r dwyrain o eglwys Rhydri, ar dir uchel uwchben dyffryn afon Rhymni. Ceir ato ar hyd lôn breifat i’r gorllewin o’r ffordd fach rhwng Llanfihangel-y-fedw a’r Draethen.[[cite:cb11-cadw-ruperra]] Fe’i codwyd i’w weld. Pan safodd y teithiwr William Coxe ar hen fryngaer Pen y Parc Newydd yn Sir Fynwy tua 1800 ac edrych allan dros y wlad, nododd, i’r gogledd-orllewin, blasty castellog a llwyni cyfoethog Rhiwperra, yn gysylltiedig â chadwyn bryniau Morgannwg.[[cite:cb11-coxe-ruperra]]",
        "## Castell Syr Thomas Morgan",
        "Codwyd Rhiwperra tua 1626 gan Syr Thomas Morgan, stiward Iarll Penfro.[[cite:cb11-cadw-ruperra]] Uwchben ei ddrws ffrynt gosododd ddwy arfbais ochr yn ochr: arfau Ieirll Penfro ar y chwith, ac arfau teulu Morgan ar y dde.[[cite:cb11-cadw-ruperra]]",
        "Mae Cadw yn galw’r tŷ yr enghraifft olaf o chwaeth llys Elisabeth a Iago am blastai ar lun cestyll. Yn nheyrnasiad Elisabeth a Iago I hoffai gwŷr mawr godi tai a edrychai fel cestyll, â thyrau a bylchfuriau, er mai i fyw ynddynt yr oeddent, nid i ryfel. Mae cynllun sgwâr Rhiwperra, â thŵr ar bob congl, yn debyg iawn i Wollaton Hall yn Swydd Nottingham, o tua 1580, a Chastell Lulworth yn Dorset, o tua 1608.[[cite:cb11-cadw-ruperra]]",
        "## Brics, Carreg a Gwydr",
        "Codwyd y tŷ yn ofalus ac ar gost fawr. Roedd ei furiau o frics a charreg, wedi’u rendro ar y tu allan, a defnyddiwyd brics mor helaeth nes bod Rhiwperra yn un o’r adeiladau brics cynharaf ym Morgannwg.[[cite:cb11-cadw-ruperra]] Codai dri llawr o uchder, yn sgwâr fwy neu lai, â phum bae o ffenestri ar bob ochr rhwng y tyrau crwn ar y conglau. Roedd y ffenestri’n fawr, â myliynau carreg, yn risiog fel mai’r golau canol oedd yr uchaf, a phob rhes ychydig yn fyrrach tua phen y tŷ.[[cite:cb11-cadw-ruperra]]",
        "Wynebai’r ffrynt tua’r de. Yn y canol safai cyntedd deulawr, o garreg Caerfaddon gain a cherfiadau cyfoethog. Saif ei ddrws bwa crwn rhwng dwy gilfach â phennau ar ffurf cragen, ac uwch ei ben mae ffrisiau cerfiedig, cornis a phedimentau toredig dros y ddwy arfbais. Yn uwch eto mae ffrynt teml fach â cholofnau Ionig, yn fframio arfbais frenhinol, un Siarl I yn ôl pob tebyg.[[cite:cb11-cadw-ruperra]] Mae’r cerfio wedi treulio dros y canrifoedd, ond mae’r cyntedd yn dal i ddangos mor falch oedd yr adeiladydd o’i dŷ newydd.",
        "Y tu mewn, roedd y neuadd fawr ar y llawr cyntaf, i’r dwyrain o’r cyntedd, ac erys dau ddrws carreg nadd o’i chyntedd sgrin. Islaw, ar yr ochr ogleddol, roedd y gegin, â lle tân mawr a drysau’n arwain i gegin fewnol a pantri.[[cite:cb11-cadw-ruperra]]",
        "## Brenin wedi Naseby",
        "Ym Mehefin 1645 trechwyd Siarl I yn Naseby, a throdd at Gymru, lle gobeithiai godi byddin newydd. Yr haf hwnnw aeth o dŷ i dŷ yn y de: i Raglan, i Gaerdydd, i dŷ Syr William Morgan yn Sir Fynwy, ac i dŷ Mr Moore yng Nghrug.[[cite:cb11-phil-ruperra]] Ar 24 Gorffennaf daeth i’r Black Rock ar lan Hafren, gan fwriadu croesi tua Bryste, ond erfyniodd boneddigion Cymru’n daer arno i aros, a chadwodd y newydd fod Bridgwater wedi syrthio ef ar ochr Cymru.[[cite:cb11-phil-ruperra]]",
        "Felly daeth i Riwperra. Cafodd Phillips, a weithiai o’r dyddiaduron a gadwyd gan wŷr yng nghwmni’r brenin, fod Siarl yn Rhiwperra yn westai i Syr Philip Morgan o 25 hyd 29 Gorffennaf 1645.[[cite:cb11-phil-ruperra]] Mae gan un o’r dyddiaduron hynny gofnod byr am y Sul.",
        "> Sunday, July 27, 1645. His Matie lay at Ruperrie, a faire seate of Mr. Morgan | Dyddiadur taith y brenin, a argraffwyd gan Phillips[[cite:cb11-phil-ruperra]]",
        "Yr un diwrnod, ychwanega’r dyddiadur, llosgwyd castell y Fenni a thynnwyd ei garsiwn allan.[[cite:cb11-phil-ruperra]] Dywedid am Riwperra bryd hynny ei fod yn un o’r ychydig dai addas i frenin.[[cite:cb11-cadw-ruperra]]",
        "## Gwŷr Morgannwg yn Siarad yn Blaen",
        "Mae’r hyn a ddigwyddodd nesaf yn dangos ysbryd pobl Morgannwg. Buont yn dioddef yn enbyd dan gadfridog y brenin yn ne Cymru, Charles Gerard, y cymerai ei filwyr arian a nwyddau’n ddidrugaredd. Nawr ymgasglodd gwŷr y sir yn eu miloedd, pedair mil ohonynt, nid i orymdeithio dros y brenin ond i osod eu cwynion ger ei fron, a safai rhai o foneddigion blaenllaw’r sir gyda hwy.[[cite:cb11-phil-ruperra]]",
        "Ddydd Mawrth 29 Gorffennaf marchogodd y brenin o Riwperra i Gaerdydd, ciniawa yn y castell, ac yn y prynhawn mynd allan i gwrdd â gwŷr y wlad yn Sain Ffagan. Roedd y boneddigion yno ar gefn eu ceffylau, a’r bobl wedi’u trefnu fel byddin, â marchogion ar yr esgyll a byddin wrth gefn y tu ôl.[[cite:cb11-phil-ruperra]] Nid oedd y brenin wedi disgwyl y fath sioe.",
        "Gwnaeth gwŷr Morgannwg eu gofynion yn blaen. Gofynasant i lywodraethwr Caerdydd gael ei symud a Chymro i’w roi yn ei le, iddynt gael dewis eu swyddogion eu hunain, ac i’r taliadau trwm a fynnodd Gerard gael eu maddau.[[cite:cb11-phil-ruperra]] Rhoddodd y brenin ateb grasol iddynt ac addo eu holl geisiadau rhesymol, ond ni fynnent gymryd addewid yn unig; roeddent am weld y newidiadau’n cael eu gwneud.[[cite:cb11-phil-ruperra]]",
        "Yna camodd un dyn, mentrusach na’r lleill, ymlaen a dweud wrth y brenin yn ei wyneb nad oeddent yn ymddiried yn ei addewidion. Atgoffodd ef fod y sir wedi cael gwarant dan y Sêl Fawr am dâl o £800 y mis, ac o fewn wythnos fod Gerard wedi dwyn gwarant arall, wedi’i llofnodi gan y brenin, am ddwywaith cymaint.[[cite:cb11-phil-ruperra]] Aeth y brenin yn ôl i Gaerdydd y noson honno, a chysgodd gwŷr y wlad allan yn yr awyr agored.[[cite:cb11-phil-ruperra]] Diwrnod prin oedd hwnnw, pan safodd pobl gyffredin un o siroedd Cymru gerbron brenin a gofyn am Gymro i’w harwain.",
        "## Teulu Morgan Machen a Thredegyr",
        "Ddechrau’r ddeunawfed ganrif gwerthwyd Rhiwperra i deulu Morgan Machen a Thredegyr, teulu mawr y rhan honno o Gymru.[[cite:cb11-cadw-ruperra]] Darllenodd Coxe eu hanes ar y llechau yn eglwys Machen, lle claddwyd y teulu. Aeth John Morgan, mab i Thomas Morgan o Fachen a Thredegyr, yn fasnachwr yn Llundain a gwneud ffortiwn fawr, yna prynu Rhiwperra ac ymddeol yno, a bu farw yn 1715.[[cite:cb11-coxe-ruperra]]",
        "Gadawodd Riwperra i’w nai, John Morgan arall, a oedd yn arglwydd raglaw Sir Fynwy a Sir Frycheiniog ac yn aelod seneddol dros Sir Fynwy, ac a fu farw yn 1719, yn hanner cant oed. Gwnaed ei fab, Syr William Morgan, a anwyd yn 1701, yn Farchog y Baddon yn 1725, a phriododd yr Arglwyddes Rachel Cavendish, merch Dug Devonshire. Bu farw’n ifanc, yn 1731, ac mae ei lechen yn eglwys Machen yn ei alw’n ddyngarol, cwrtais a charedig, yn caru ei gymdogion, yn dosturiol ac yn elusengar.[[cite:cb11-coxe-ruperra]]",
        "O 1782 bu’r teulu’n byw yn bennaf yn Nhŷ Tredegar, ger Casnewydd, a daeth Rhiwperra yn gartref i etifedd yr ystad.[[cite:cb11-cadw-ruperra]] Yn nyddiau Coxe Charles Morgan o Riwperra oedd hwnnw, mab Syr Charles Gould, a gymerasai’r enw Morgan drwy ei wraig Jane, aeres Tredegyr.[[cite:cb11-coxe-ruperra]] Roedd yr ystad yn gyfoethog mewn mwy na thir. Cafodd Coxe ddyn o’r enw Edward Jones yn gweithio cloddfeydd plwm, calamin a glo ym mynydd Machen yn denant i Mr Morgan o Riwperra, â rheilffordd a gariai’r wagenni i fyny ac i lawr ochr serth y dyffryn.[[cite:cb11-coxe-ruperra]]",
        "## Tân ac Ailgodi, 1785",
        "Yn 1785 difrodwyd Rhiwperra’n ddrwg gan dân. Fe’i hailgodwyd gan y pensaer Thomas Hardwick, a dynnodd y talcenni bach ar hyd y ffryntiau deheuol a dwyreiniol a rhoi i’r tŷ y bylchfuriau sydd ganddo heddiw, fel ei fod yn edrych yn fwy fyth fel castell nag o’r blaen.[[cite:cb11-cadw-ruperra]] Gwelodd Coxe, a aeth heibio ar ei ffordd o Gaerffili, ef yn ei ffurf newydd ychydig flynyddoedd yn ddiweddarach.[[cite:cb11-coxe-ruperra]]",
        "## Y Blynyddoedd Olaf",
        "Bu teulu Morgan yn byw yn Rhiwperra hyd ddechrau’r ugeinfed ganrif. Wedi 1909 ychwanegodd y Comander Courtenay Morgan gynteddau ar yr ochrau dwyreiniol a gorllewinol, ond erbyn yr 1920au dim ond yn awr ac yn y man y defnyddid y tŷ.[[cite:cb11-cadw-ruperra]] Yn 1941, wedi Dunkirk, lletywyd milwyr yno. Ym mis Rhagfyr y flwyddyn honno torrodd tân allan a llosgi’r tŷ’n gragen, ac mae wedi sefyll yn wag byth ers hynny.[[cite:cb11-cadw-ruperra]] Yn 1982 syrthiodd rhan o’r tŵr de-ddwyreiniol.[[cite:cb11-cadw-ruperra]]",
        "Hyd yn oed yn adfail, mae Rhiwperra yn cael ei werthfawrogi’n fawr. Mae Cadw yn ei restru’n Radd II* fel un o dai Dadeni pwysicaf De Cymru, ac mae hefyd yn heneb gofrestredig.[[cite:cb11-cadw-ruperra]] Saif y muriau o hyd i’w llawn uchder, â’u tyrau ar y conglau a’r cyntedd cerfiedig yn wynebu’r de, yn uchel uwchben Rhymni, lle bu brenin yn aros unwaith a lle’r oedd gwŷr Morgannwg yn ymgasglu i ddweud eu barn.",
        "## Rhagor i’w Ddarllen",
        "-> place-rhaglan.html | Castell Rhaglan, lle bu Siarl I yn aros yn 1645",
        "-> place-caerffili.html | Castell Caerffili",
        "-> battle-st-fagans.html | Brwydr Sain Ffagan, 1648",
        "-> place-castell-coch.html | Castell Coch",
    ],
)

PLACES = [
    ("picton-castle", "Picton Castle", "Castell Pictwn", "medieval", 51.7841, -4.8854, "c. 1300", "castle", "",
     "The castle of the Wogans, Dwnns and Philippses above the meeting of the Cleddau rivers, lived in without a break for seven hundred years, taken twice in 1645, and home of Sir John Philipps, patron of Griffith Jones and his Welsh schools.",
     "Castell teuluoedd Wogan, Dwnn a Philipps uwchben cymer afonydd Cleddau, y bu pobl yn byw ynddo’n ddi-dor am saith gan mlynedd, a gipiwyd ddwywaith yn 1645, a chartref Syr John Philipps, noddwr Griffith Jones a’i ysgolion Cymraeg."),
    ("ruperra-castle", "Ruperra Castle", "Castell Rhiwperra", "tudor", 51.5702, -3.1271, "c. 1626", "castle", "",
     "Sir Thomas Morgan’s towered house of about 1626 above the Rhymney valley, one of the last houses in Wales built as a castle, where Charles I stayed in July 1645; gutted by fire in 1941.",
     "Tŷ tyrog Syr Thomas Morgan o tua 1626 uwchben dyffryn Rhymni, un o’r tai olaf yng Nghymru a godwyd fel castell, lle bu Siarl I yn aros yng Ngorffennaf 1645; fe’i llosgwyd yn gragen yn 1941."),
    ("ruthin-castle", "Ruthin Castle", "Castell Rhuthun", "medieval", 53.1122, -3.3117, "1277", "castle", "",
     "The red sandstone castle of the Greys above the Clwyd, held by Dafydd ap Gruffudd in 1282; Owain Glyndŵr’s rising began with his attack on its town in September 1400, and in 1402 he took its lord prisoner.",
     "Castell tywodfaen coch teulu Grey uwchben afon Clwyd, a ddaliwyd gan Ddafydd ap Gruffudd yn 1282; dechreuodd gwrthryfel Owain Glyndŵr gyda’i ymosodiad ar ei dref ym Medi 1400, ac yn 1402 daliodd ei arglwydd yn garcharor."),
]

PHOTOS = {
    "ruthin-castle": ("Castell_Rhuthun_-_adfeilion_y_goresgynwyr_(wel_o_lia_fe_drion_nhw)_27.JPG",
                      "The red sandstone ruins of Ruthin Castle", "Adfeilion tywodfaen coch Castell Rhuthun", "Llywelyn2000, CC BY-SA 3.0"),
    "ruperra-castle": ("Ruperra Castle Visit 2011.jpg", "Ruperra Castle, the towered house of Sir Thomas Morgan",
                       "Castell Rhiwperra, tŷ tyrog Syr Thomas Morgan", "Andrew King, CC BY-SA 2.0"),
}
