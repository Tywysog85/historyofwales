"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b06:
Skenfrith Castle (new place "skenfrith-castle"), White Castle, Monmouthshire (new place "white-castle"), Swansea Castle
(new place "swansea-castle") and Bodelwyddan Castle (new place "bodelwyddan-castle"). Same format as src/place_long.py.
None of the four had a place, LONG, GROW or five-minute ADD of its own before this file, so nothing was taken out elsewhere.

New sources, prefix cb06-, each opened and read on 30 November 2026: William Coxe, An Historical Tour in Monmouthshire
(1801), chapters 30 and 34; G. T. Clark, Mediaeval Military Architecture in England (1884), vol. I (Gower) and vol. II
(Skenfrith, White Castle); J. E. Lloyd, A History of Wales (1911), vols. I and II; Brut y Tywysogion, ed. J. Williams ab
Ithel (1860); Giraldus Cambrensis, The Itinerary through Wales (Everyman, 1908); Samuel Lewis, A Topographical Dictionary
of Wales (1849, British History Online: Swansea); Thomas Pennant, Tours in Wales (1883 edition), vols. I and III; Cadw's
scheduled-monument reports MM088 (Skenfrith), MM006 (White Castle), GM012 and GM441 (Swansea) and listed-building reports
11568 (Swansea Castle), 1383 (Bodelwyddan Castle), 1384 (its ice house) and 80752 (its obelisk), found through the Welsh
Government's open Cadw data; Cadw's visitor pages for Skenfrith, White Castle and Swansea. Older keys (cb03-, b3g-, b3h-,
mg-, b3a-, mm-, g4a-, g4d-, g08-, f13b-, t3d-, g25-) are reused for what their notes say.
Left out for want of a source that could be opened: the story that Joseph Hansom of Hansom and Welch invented the hansom
cab; the Swansea Blitz damage to the castle; the Bodelwyddan art collections in detail.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_COXE = ("William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive",
         "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive")
_CLARK = ("G. T. Clark (London: Wyman and Sons, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_BRUT = ("ed. John Williams ab Ithel (London: Longman, Green, 1860, Rolls Series); Internet Archive",
         "gol. John Williams ab Ithel (Llundain: Longman, Green, 1860, Cyfres y Rholiau); Internet Archive")
_GIR = ("Giraldus Cambrensis, tr. Sir Richard Colt Hoare, intro. W. Llewelyn Williams (London: J. M. Dent, Everyman, 1908); Internet Archive",
        "Gerallt Gymro, cyf. Syr Richard Colt Hoare, rhagymadrodd W. Llewelyn Williams (Llundain: J. M. Dent, Everyman, 1908); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_PEN = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
        "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive")
_CSAM = ("Cadw, Scheduled Monuments Full Report", "Cadw, Adroddiad Llawn ar Henebion Cofrestredig")
_CLB = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")

# ---------- The Three Castles: Skenfrith and White Castle ----------
_s("cb06-coxe-three", "Coxe, Monmouthshire", "Coxe, Sir Fynwy",
   "An Historical Tour in Monmouthshire, chapter 34, pp. 326–329: White Castle", *_COXE,
   "The three castles are treated together, as they all passed to the house of Lancaster and made one district, the hundred "
   "of the three castles; Coxe thought Brian Fitz Count probably built or strengthened them; in 7 John William de Braose gave "
   "800 marks, three horses for the great saddle, ten greyhounds and more to have livery of the castles of Grosmont, Skenfrith "
   "and Llanteilo, ‘which were of his inheritance’, held of the king for two knights’ fees; Henry III gave them to Hubert de "
   "Burgh, who did not regain his liberty until he had resigned them to the crown; in 1267 Henry III granted them to Edmund "
   "Crouchback, earl of Lancaster, and they passed to John of Gaunt and the duchy of Lancaster, which still held them, leased "
   "to the Powells of Llantilio, then John Lewis and his son, then the Duke of Beaufort. White Castle lies a mile and a half "
   "north of Llantilio Crossenny, on a ridge within a deep moat 286 yards round, its walls faced with brown hewn stone, oval, "
   "with six round towers outside the walls, the main gate to the north between two high towers with portcullis and "
   "drawbridge, another entrance to the south-west; the walls have no windows but loops for arrows; the court 145 by 106 "
   "feet, then pasture for horses and cows; a barbican beyond the moat with square and round towers, its area a corn field; "
   "the best tower at least 60 feet high, the moat 14 to 18 feet deep and 40 to 70 broad; called Whyt Castle, Castell Blaunch "
   "and Album Castrum, and said to take its name from Sir Gwyn ap Gwaithfoed, its owner when the Normans came, so Castell "
   "Gwyn; held by William de Braose under Henry II, seized by the Welsh on his banishment, recovered by his son Reginald; "
   "Leland: ‘this castle standeth on a hill, and is drye moted; it is made almost of great slate stone, and is the greatest of "
   "the three’; Churchyard: ‘A statelie seate, a loftie princely place’; under James I the jury called it ‘ruinous and in "
   "decay time out of mind’.",
   "Ymdrinnir â’r tri chastell gyda’i gilydd, gan iddynt oll fynd i dŷ Lancaster a ffurfio un ardal, cantref y tri chastell; "
   "credai Coxe mai Brian Fitz Count a’u cododd neu a’u cryfhaodd; yn 7 John rhoddodd William de Braose 800 marc, tri cheffyl "
   "i’r cyfrwy mawr, deg milgi a rhagor i gael meddiant o gestyll y Grysmwnt, Ynysgynwraidd a Llandeilo, ‘a oedd o’i "
   "etifeddiaeth’, a ddelid o’r brenin am wasanaeth dau ffi marchog; rhoddodd Harri III hwy i Hubert de Burgh, na chafodd ei "
   "ryddid yn ôl nes iddo eu hildio i’r Goron; yn 1267 rhoddodd Harri III hwy i Edmwnd Crouchback, iarll Lancaster, ac aethant "
   "i John o Gaunt ac i ddugiaeth Lancaster, a’u daliai o hyd, ar brydles i deulu Powell o Landeilo, yna John Lewis a’i fab, "
   "yna Dug Beaufort. Saif y Castell Gwyn filltir a hanner i’r gogledd o Landeilo Gresynni, ar grib o fewn ffos ddofn 286 llath "
   "o amgylch, a’i furiau o gerrig nadd brown, yn hirgrwn, â chwe thŵr crwn y tu allan i’r muriau, y prif borth i’r gogledd "
   "rhwng dau dŵr uchel â phorthcwlis a phont godi, a mynedfa arall i’r de-orllewin; nid oes ffenestri yn y muriau, dim ond "
   "agennau saethu; y cwrt yn 145 wrth 106 troedfedd, yn borfa i geffylau a gwartheg bryd hynny; barbican y tu hwnt i’r ffos "
   "â thyrau sgwâr a chrwn, a’i lawr yn gae ŷd; y tŵr gorau yn 60 troedfedd o leiaf, y ffos yn 14 i 18 troedfedd o ddyfnder a "
   "40 i 70 o led; fe’i gelwid Whyt Castle, Castell Blaunch ac Album Castrum, a dywedir iddo gael ei enw gan Syr Gwyn ap "
   "Gwaithfoed, ei berchennog pan ddaeth y Normaniaid, felly Castell Gwyn; daliwyd gan William de Braose dan Harri II, "
   "cipiwyd gan y Cymry pan alltudiwyd ef, ac adenillwyd gan ei fab Reginald; Leland: ‘mae’r castell hwn ar fryn, a ffos sych "
   "iddo; mae wedi’i wneud bron o gerrig llechfaen mawr, a dyma’r mwyaf o’r tri’; Churchyard: ‘A statelie seate, a loftie "
   "princely place’; dan Iago I galwodd y rheithgor ef yn ‘adfeiliedig a dadfeiliedig er cyn cof’.",
   _AO + "historicaltourin00coxe")
_s("cb06-coxe-skenfrith", "Coxe, Monmouthshire", "Coxe, Sir Fynwy",
   "An Historical Tour in Monmouthshire, chapter 34, pp. 329–331: Skenfrith Castle", *_COXE,
   "Skenfrith lies about five miles east of White Castle and seven north of Monmouth, seldom visited, the way to it a narrow, "
   "steep and stony lane; the village had a church, a few cottages and two public houses; the castle lies in a secluded spot "
   "among hills ‘on the margin of the limpid and murmuring Monnow’, small, with no outworks, made for a small garrison to "
   "command the river or an important pass; its court a trapezium, then a kitchen garden, 160 feet long and 170 at its "
   "broadest; the walls flanked by five round towers; near the centre a ‘Juliet’ or high round keep on a small rise, its "
   "entrance several feet above the ground; the walls had only small loops; seen best from the two-arched stone bridge over "
   "the Monnow. Enderbie names Bach, son of Cadifor ap Gwaithfoed, as lord of Skenfrith, from whom a Norman took it; Coxe "
   "judged it the oldest castle in Monmouthshire, older than the Conquest; it always went with the other two castles, to "
   "Henry III, Edmund of Lancaster, John of Gaunt and the duchy. Leland: ‘The castle of Skenfrith standeth five miles above "
   "Monmouth towne, on Mone river, on the very ripe of it … and in times past … the river did goe about the castle dike. "
   "Much of the utterwarde of this castle yet standeth: the site of it somewhat lowe. There is a stone bridge over Mone a "
   "little above the castle. Hubert de Burgh earl of Kent was lord of Skenfrith’; under James I the jury called it ‘ruinous "
   "and decayed time out of the memory of man’; in the north aisle of the church is the tomb of John Morgan (died 2 September "
   "1557) and Anne his wife (died 4 January 1564), their figures carved on a flat stone. A footnote: Gwaithfoed, ‘prince of "
   "Cardigan in right of his mother’, died in 1057.",
   "Saif Ynysgynwraidd tua phum milltir i’r dwyrain o’r Castell Gwyn a saith i’r gogledd o Drefynwy, heb lawer yn ymweld, "
   "a’r ffordd ato’n lôn gul, serth a charegog; roedd yn y pentref eglwys, ychydig o fythynnod a dwy dafarn; saif y castell "
   "mewn llecyn diarffordd ymhlith bryniau ‘ar lan afon Mynwy loyw a murmurol’, yn fychan, heb allfuriau, wedi’i wneud i "
   "garsiwn bach reoli’r afon neu fwlch pwysig; mae ei gwrt yn drapesiwm, yn ardd lysiau bryd hynny, 160 troedfedd o hyd a "
   "170 ar ei letaf; pum tŵr crwn ar y muriau; ger y canol ‘Juliet’ neu orthwr crwn uchel ar godiad bach, a’i fynedfa rai "
   "troedfeddi uwchlaw’r ddaear; dim ond agennau bach oedd yn y muriau; fe’i gwelir orau o’r bont gerrig ddau fwa dros Fynwy. "
   "Enwa Enderbie Bach, fab Cadifor ap Gwaithfoed, yn arglwydd Ynysgynwraidd, a Norman yn ei gymryd oddi arno; barnai Coxe mai "
   "hwn oedd castell hynaf Sir Fynwy, yn hŷn na’r Goncwest; âi bob amser gyda’r ddau gastell arall, i Harri III, Edmwnd o "
   "Lancaster, John o Gaunt a’r ddugiaeth. Leland: saif castell Ynysgynwraidd bum milltir uwchlaw Trefynwy, ar lan afon "
   "Mynwy, ac yn yr hen amser âi’r afon o amgylch ffos y castell; mae llawer o’r ward allanol yn sefyll o hyd, a’r safle braidd "
   "yn isel; mae pont gerrig dros Fynwy ychydig uwchlaw’r castell; Hubert de Burgh iarll Caint oedd arglwydd Ynysgynwraidd; "
   "dan Iago I galwodd y rheithgor ef yn ‘adfeiliedig a dadfeiliedig er cyn cof dyn’; yn eil ogleddol yr eglwys mae beddrod "
   "John Morgan (bu farw 2 Medi 1557) ac Anne ei wraig (bu farw 4 Ionawr 1564), a’u delwau wedi’u cerfio ar garreg wastad. "
   "Troednodyn: bu farw Gwaithfoed, ‘tywysog Ceredigion trwy hawl ei fam’, yn 1057.",
   _AO + "historicaltourin00coxe")
_s("cb06-coxe-llantilio", "Coxe, Monmouthshire", "Coxe, Sir Fynwy",
   "An Historical Tour in Monmouthshire, chapter 30, pp. 283–287: Llantilio Crossenny", *_COXE,
   "Llantilio Crossenny lies nearly midway between Abergavenny and Monmouth, in rich, wooded, rolling country under the "
   "Skirrid, ‘crowned by the majestic ruins of White Castle’; the name means the church of St Teilo (Teliau) by the cross "
   "where two roads met; the parish church is a large, handsome Gothic building with a tower of stone and a high spire "
   "covered with shingles, seen from all the country round; about twelve years before Coxe wrote, lightning struck the spire "
   "at night, and a man near White Castle first saw the blaze and ran to Llantilio to wake the household, who helped to put "
   "out the fire.",
   "Saif Llandeilo Gresynni bron hanner ffordd rhwng y Fenni a Threfynwy, mewn gwlad gyfoethog, goediog a thonnog dan "
   "Ysgyryd, ‘wedi’i choroni gan adfeilion mawreddog y Castell Gwyn’; ystyr yr enw yw eglwys Sant Teilo (Teliau) wrth y "
   "groes lle cyfarfyddai dwy ffordd; mae eglwys y plwyf yn adeilad Gothig mawr a hardd â thŵr carreg a meindwr uchel dan "
   "estyll pren, i’w weld o’r holl wlad o gwmpas; tua deuddeng mlynedd cyn i Coxe ysgrifennu, trawodd mellten y meindwr yn y "
   "nos, a gwelodd dyn ger y Castell Gwyn y fflamau gyntaf a rhedeg i Landeilo i ddeffro’r teulu, a helpodd i ddiffodd y tân.",
   _AO + "historicaltourin00coxe")
_s("cb06-coxe-grosmont", "Coxe, Monmouthshire", "Coxe, Sir Fynwy",
   "An Historical Tour in Monmouthshire, chapter 34, pp. 334–335: Grosmont Castle", *_COXE,
   "Grosmont was invested by ‘Lewellin prince of Wales’, and when the king came with a great army to raise the siege, ‘the "
   "Welshmen … saved their lives by their legges’; on a later expedition against Richard Marshal, earl of Pembroke, who had "
   "thrown himself on Llywelyn’s protection, the king fell back to Grosmont and camped by the castle, and in the night a "
   "large party of horsemen surprised the king’s troops asleep in the trenches and carried off five hundred horses, many "
   "wagons, baggage, provisions and much treasure.",
   "Gosododd ‘Lewellin tywysog Cymru’ warchae ar y Grysmwnt, a phan ddaeth y brenin â byddin fawr i’w godi, achubodd y "
   "Cymry eu bywydau trwy ffoi; ar daith ddiweddarach yn erbyn Richard Marshal, iarll Penfro, a oedd wedi ymddiried ei hun i "
   "nawdd Llywelyn, ciliodd y brenin i’r Grysmwnt a gwersylla wrth y castell, ac yn y nos synnodd mintai fawr o farchogion "
   "wŷr y brenin yn cysgu yn y ffosydd a chipio pum cant o geffylau, llawer o wagenni, pac, bwyd a llawer o drysor.",
   _AO + "historicaltourin00coxe")
_s("cb06-clark-skenfrith", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. II, pp. 467–472: Skenfrith Castle", *_CLARK,
   "Clark thought Skenfrith one of the strong places thrown up in the Mercian age and taken over by the Normans; it stands in "
   "the deep valley on the bank of the Monnow, five miles below Grosmont and six above Monmouth, the south-eastern point of "
   "the Monmouthshire trilateral with Grosmont and White Castle; he quotes Churchyard’s lines; its strength lay in its low, "
   "marshy site, the Monnow flowing within a few feet of the walls and filling its ditches; it marks the meeting of several "
   "valleys and was still hard to reach; it suffered little from alteration or violence; the keep is a cylinder 36 feet "
   "across with walls 7 feet thick, about 40 feet high, battering below a half-round string course 10 feet up; the ground-"
   "floor door is a later opening; the basement a store-room 22 feet 4 inches across, reached by ladder; the first floor, "
   "14 feet high, was the principal chamber, entered by the original round-headed door on the west, with a mural stair in a "
   "half-round buttress to the second floor and battlements; the roof must have let the battlements be defended from above; "
   "the curtain is 8 feet thick and 30 to 40 feet high, the court raised 6 to 10 feet; four round corner towers with walls 8 "
   "feet thick, three loops each and timber floors; a half-round solid buttress tower on the south front; a doorway at "
   "river level in the north wall was probably for boats, as at Caerphilly; no regular gatehouse; the material old red "
   "sandstone; the mill leat and the Monnow defended the north, a broad ditch fed by the river the other sides; the plan a "
   "trapezium; he dated keep and walls to King John or early Henry III; Bach, a son of Cadifor ap Gwaethfoed, said to have "
   "held Skenfrith when the Normans came, perhaps after Caradog ap Gruffudd’s victorious campaign of 1065; the Pipe Roll of "
   "1 John shows Skenfrith and Llanteilo (White Castle) as the king’s; in 1205 John granted Skenfrith, Llanteilo and "
   "Grosmont to William de Breos, to hold as Hubert de Burgh had held them, Geoffrey, Earl of Essex, being allowed 20 marks he "
   "had paid De Burgh for fortifying them; in 1219 De Burgh was to have seisin of the three castles forfeited by William de "
   "Breos; Reginald de Breos objected; in 1220 De Burgh held them; the king sent a messenger to Skenfrith in 1223, and the "
   "sheriff of Hereford was told to send De Burgh 2,000 quarrels (crossbow bolt heads) there; after Edward I’s settlement of "
   "Wales they probably fell to ruin and passed to the duchy of Lancaster; the parish church stands a few yards west, with the "
   "tomb of John Morgan (d. 1557) and Ann his wife (d. 1564).",
   "Credai Clark fod Ynysgynwraidd yn un o’r cadarnleoedd a godwyd yn oes y Mersiaid ac a gymerwyd gan y Normaniaid; saif yn "
   "y dyffryn dwfn ar lan Mynwy, bum milltir islaw’r Grysmwnt a chwech uwchlaw Trefynwy, pwynt de-ddwyreiniol triongl Sir "
   "Fynwy gyda’r Grysmwnt a’r Castell Gwyn; dyfynna linellau Churchyard; yn ei safle isel a chorsiog roedd ei gryfder, ac afon "
   "Mynwy’n llifo o fewn ychydig droedfeddi i’r muriau ac yn llenwi ei ffosydd; mae’n nodi man cyfarfod sawl dyffryn ac roedd "
   "yn anodd ei gyrraedd o hyd; ni ddioddefodd fawr gan newid na thrais; mae’r gorthwr yn silindr 36 troedfedd ar draws â "
   "muriau 7 troedfedd o drwch, tua 40 troedfedd o uchder, yn goleddu islaw cordyn hanner crwn 10 troedfedd i fyny; agoriad "
   "diweddarach yw drws y llawr isaf; storfa oedd yr islawr, 22 troedfedd 4 modfedd ar draws, a ysgol yn mynd iddo; y llawr "
   "cyntaf, 14 troedfedd o uchder, oedd y brif ystafell, â’r drws gwreiddiol bwa crwn ar y gorllewin a grisiau yn y mur mewn "
   "bwtres hanner crwn i’r ail lawr a’r bylchfuriau; rhaid bod y to’n caniatáu amddiffyn y bylchfuriau oddi uchod; mae’r "
   "llenfur yn 8 troedfedd o drwch a 30 i 40 troedfedd o uchder, a’r cwrt wedi’i godi 6 i 10 troedfedd; pedwar tŵr crwn yn "
   "y corneli â muriau 8 troedfedd o drwch, tair agen saethu ym mhob un a lloriau pren; tŵr bwtres hanner crwn solet ar yr "
   "wyneb deheuol; drws ar lefel yr afon yn y mur gogleddol, i gychod yn ôl pob tebyg, fel yng Nghaerffili; dim porthdy "
   "rheolaidd; y defnydd yn hen dywodfaen coch; ffrwd y felin ac afon Mynwy’n amddiffyn y gogledd, a ffos lydan o ddŵr yr afon "
   "yr ochrau eraill; y cynllun yn drapesiwm; dyddiodd y gorthwr a’r muriau i oes y Brenin John neu ddechrau oes Harri III; "
   "dywedir mai Bach, fab Cadifor ap Gwaethfoed, a ddaliai Ynysgynwraidd pan ddaeth y Normaniaid, efallai wedi ymgyrch "
   "fuddugol Caradog ap Gruffudd yn 1065; dengys Rhôl y Pib am 1 John mai eiddo’r brenin oedd Ynysgynwraidd a Llandeilo (y "
   "Castell Gwyn); yn 1205 rhoddodd John Ynysgynwraidd, Llandeilo a’r Grysmwnt i William de Breos, i’w dal fel y daliasai "
   "Hubert de Burgh hwy, a chaniatawyd i Geoffrey, Iarll Essex, 20 marc a dalasai i De Burgh am eu cryfhau; yn 1219 roedd De "
   "Burgh i gael meddiant o’r tri chastell a fforffedwyd gan William de Breos; gwrthwynebodd Reginald de Breos; yn 1220 De "
   "Burgh a’u daliai; anfonodd y brenin negesydd i Ynysgynwraidd yn 1223, a gorchmynnwyd i siryf Henffordd anfon 2,000 o "
   "folltau bwa croes yno at De Burgh; wedi setliad Edward I yng Nghymru aethant yn adfail yn ôl pob tebyg, ac i ddugiaeth "
   "Lancaster; saif eglwys y plwyf ychydig lathenni i’r gorllewin, â beddrod John Morgan (m. 1557) ac Ann ei wraig (m. 1564).",
   _AO + "mediaevalmilitar02clar")
_s("cb06-clark-white", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. II, pp. 517–521: White Castle", *_CLARK,
   "Unlike Grosmont and Skenfrith, White Castle stands far from any river, reached by a long, steep climb, five miles and a "
   "half from Skenfrith and five from Grosmont, the western and most exposed point of the trilateral; its decay is due to "
   "time rather than violence; it has no keep and one main line of defence, covered at the main gate by a walled barbican "
   "and at the lesser gate by an earthwork; its ditches are formidable, and it is ‘not inferior in strength to any castle in "
   "the March’; the inner ward is pear-shaped, 50 by 37 yards; the wall 10 feet thick at the base, about 30 feet high to the "
   "wall-walk; six towers, the two northern forming the great gatehouse; the towers have timber floors and no stairs except "
   "in the gatehouse; the gate passage 10 feet wide, its portcullis groove outside the gate, worked from a machicolation; the "
   "ditch at the gate nearly 100 feet broad and 30 to 40 feet deep, with no stone bridge piers, so the roadway probably rested "
   "on trestles; the lesser gate in the south wall; the court then clear of buildings except heaps that showed timber barracks "
   "against the walls, no trace of hall, chapel, kitchen or well, only two small fireplaces in the north-east gate tower; the "
   "towers about 60 feet high, their bases carried down the slope of the ditch; the great barbican about 56 by 74 yards, its "
   "curtain about 5 feet thick and 15 to 18 feet high, with three drum towers and one angular tower that had been the kitchen, "
   "with an oven and a large fireplace; its outer gatehouse at the south-east corner; the lesser barbican to the south of "
   "earth only, a lunette 20 by 100 yards with its own ditch, joined to the castle by a narrow bridge; a larger earthwork "
   "covering the east side, probably palisaded, could shelter the country people and their cattle; the castle could lodge a "
   "large body of troops, and with Grosmont and Skenfrith would make the retreat of an army from Gwent almost impossible; "
   "Clark thought the masonry of John’s or Henry III’s time and the earthworks Norman; the name Castell Gwyn is said to come "
   "from Gwyn ap Gwaethfoed, brother of the reputed founder of Skenfrith; it was held by the De Breose family, by the Crown "
   "and finally by the Dukes of Lancaster; under James I it was a ruin.",
   "Yn wahanol i’r Grysmwnt ac Ynysgynwraidd, saif y Castell Gwyn ymhell o unrhyw afon, a dringfa hir a serth ato, bum "
   "milltir a hanner o Ynysgynwraidd a phump o’r Grysmwnt, pwynt gorllewinol a mwyaf agored y triongl; amser yn hytrach na "
   "thrais a’i dadfeiliodd; nid oes gorthwr iddo ac un brif linell amddiffyn sydd, gyda barbican caerog o flaen y prif borth "
   "a gwrthglawdd o flaen y porth lleiaf; mae ei ffosydd yn aruthrol, ac ‘nid yw’n wannach nag unrhyw gastell yn y Mers’; mae’r "
   "ward fewnol ar ffurf gellygen, 50 wrth 37 llath; y mur yn 10 troedfedd o drwch wrth ei sail, tua 30 troedfedd o uchder at "
   "y rhodfa; chwe thŵr, a’r ddau ogleddol yn ffurfio’r porthdy mawr; lloriau pren sydd i’r tyrau a dim grisiau ond yn y "
   "porthdy; y porth yn 10 troedfedd o led, a rhigol y porthcwlis y tu allan i’r porth, yn cael ei weithio o fachicoliad; y "
   "ffos wrth y porth bron 100 troedfedd o led a 30 i 40 troedfedd o ddyfnder, heb bileri carreg i bont, felly safai’r ffordd "
   "ar drestlau yn ôl pob tebyg; y porth lleiaf yn y mur deheuol; y cwrt yn glir o adeiladau bryd hynny ond tomenni a ddangosai "
   "farics pren yn erbyn y muriau, heb ôl neuadd, capel, cegin na ffynnon, dim ond dau le tân bach yn nhŵr gogledd-ddwyreiniol "
   "y porth; y tyrau tua 60 troedfedd o uchder, a’u sylfeini’n mynd i lawr llethr y ffos; y barbican mawr tua 56 wrth 74 llath, "
   "a’i lenfur tua 5 troedfedd o drwch a 15 i 18 troedfedd o uchder, â thri thŵr crwn ac un tŵr onglog a fu’n gegin, â ffwrn "
   "a lle tân mawr; ei borthdy allanol yn y gornel dde-ddwyreiniol; y barbican lleiaf i’r de o bridd yn unig, hanner lleuad 20 "
   "wrth 100 llath â’i ffos ei hun, wedi’i gysylltu â’r castell gan bont gul; gallai gwrthglawdd mwy ar yr ochr ddwyreiniol, a "
   "phalis arno yn ôl pob tebyg, gysgodi gwerin y wlad a’u gwartheg; gallai’r castell letya llu mawr o filwyr, a chyda’r "
   "Grysmwnt ac Ynysgynwraidd byddai’n gwneud enciliad byddin o Went bron yn amhosibl; credai Clark fod y gwaith maen o oes John "
   "neu Harri III a’r gwrthgloddiau’n Normanaidd; dywedir bod yr enw Castell Gwyn yn dod o Gwyn ap Gwaethfoed, brawd sylfaenydd "
   "tybiedig Ynysgynwraidd; fe’i daliwyd gan deulu De Breos, gan y Goron ac yn olaf gan Ddugiaid Lancaster; dan Iago I adfail "
   "ydoedd.",
   _AO + "mediaevalmilitar02clar")
_s("cb06-cadw-sam-skenfrith", "Cadw", "Cadw", "Skenfrith Castle (scheduled monument MM088)", *_CSAM,
   "On level ground beside the Monnow, which gave wet defences and transport; one of the Three Castles with White Castle "
   "(MM006) and Grosmont (MM007), a single lowland Marcher lordship; a castle may have been founded here as early as 1070 by "
   "William Fitz Osbern, its form unknown, and excavation found Romanesque architectural fragments, pottery and deposits from "
   "it; the present castle was built by Hubert de Burgh between 1219 and 1232: a raised, roughly rectangular platform within "
   "high curtain walls with boldly projecting round corner towers, a central round keep and timber-framed ranges against the "
   "walls, all within a broad, stone-lined wet moat fed by the river, which still washes the east wall; a very large outer "
   "enclosure to the north had a masonry wharf and may have taken in the 12th-century church and early village; the main "
   "entrance was a simple archway set high above the base of the wall; a postern or water gate in the east wall led to the "
   "river bank; the walls are windowless but keep their wall-walks and joist holes for timber hoarding; an oven in the north-"
   "east of the court; corner towers with flared bases entered at first floor; the keep stands on a low mound shown by "
   "excavation to have been formed over its base, not an earlier motte; two storeys above a battered plinth and string "
   "course, entered at first floor, with a round turret holding a newel stair; both upper rooms have hooded fireplaces, the "
   "first floor probably a reception room or private hall, the upper a fine chamber with a latrine and an oriel window "
   "facing east; holes at the wall-head for a timber gallery or hoard; the north-west range rebuilt in stone in the late 13th "
   "or early 14th century, its basement windows keeping iron bars and shutter hinges, and a solid half-round tower added "
   "midway along the west wall at the same time; the round keep is one of a group across the southern March sharing a "
   "first-floor entrance, battered plinth and string course (Tretower, Bronllys) and projecting turret (Longtown, Caldicot); "
   "the three castles are key sites in the development of the castle in the first half of the 13th century, innovative works "
   "of a leading magnate, little altered later; with the church and the village, once a borough, it forms a manorial group; "
   "the low site is likely to keep waterlogged deposits.",
   "Ar dir gwastad wrth afon Mynwy, a roddai amddiffynfeydd dŵr a ffordd i gludo; un o’r Tri Chastell gyda’r Castell Gwyn "
   "(MM006) a’r Grysmwnt (MM007), un arglwyddiaeth iseldir yn y Mers; efallai i gastell gael ei sefydlu yma mor gynnar â 1070 "
   "gan William Fitz Osbern, ond nid yw ei ffurf yn hysbys, a chafwyd darnau pensaernïol Romanésg, crochenwaith a dyddodion "
   "ohono wrth gloddio; Hubert de Burgh a gododd y castell presennol rhwng 1219 a 1232: llwyfan uchel tua phetryal o fewn "
   "llenfuriau uchel â thyrau crwn amlwg yn y corneli, gorthwr crwn yn y canol a rhesi ffrâm bren yn erbyn y muriau, y cyfan "
   "o fewn ffos ddŵr lydan wedi’i leinio â cherrig a’i bwydo gan yr afon, sy’n dal i olchi’r mur dwyreiniol; roedd gan "
   "glostir allanol mawr iawn i’r gogledd lanfa o gerrig ac efallai iddo gynnwys eglwys y 12fed ganrif a chraidd cynnar y "
   "pentref; bwa syml yn uchel uwchlaw sail y mur oedd y brif fynedfa; arweiniai porth cefn neu borth dŵr yn y mur "
   "dwyreiniol at lan yr afon; nid oes ffenestri yn y muriau ond cadwant eu rhodfeydd a thyllau trawstiau i hordiau pren; "
   "ffwrn yng ngogledd-ddwyrain y cwrt; tyrau’r corneli â sylfeini ar led ac â mynedfa ar y llawr cyntaf; saif y gorthwr ar "
   "dwmpath isel a ffurfiwyd dros ei sail, fel y dangosodd y cloddio, nid mwnt cynharach; dau lawr uwchlaw plinth goleddol a "
   "chordyn, mynedfa ar y llawr cyntaf, a thwred crwn â grisiau tro; mae lle tân â chwfl yn y ddwy ystafell uchaf, y llawr "
   "cyntaf yn ystafell groeso neu neuadd breifat yn ôl pob tebyg, a’r uchaf yn siambr gain â geudy a ffenestr oriel tua’r "
   "dwyrain; tyllau ar ben y mur i oriel bren neu hordd; ailgodwyd y rhes ogledd-orllewinol mewn carreg ddiwedd y 13eg neu "
   "ddechrau’r 14eg ganrif, a ffenestri ei hislawr yn cadw barrau haearn a cholfachau caeadau, ac ychwanegwyd tŵr hanner "
   "crwn solet hanner ffordd ar hyd y mur gorllewinol yr un pryd; mae’r gorthwr crwn yn un o grŵp ar draws de’r Mers sy’n "
   "rhannu mynedfa llawr cyntaf, plinth goleddol a chordyn (Tretŵr, Bronllys) a thwred ymwthiol (Longtown, Cil-y-coed); mae’r "
   "tri chastell yn safleoedd allweddol yn natblygiad y castell yn hanner cyntaf y 13eg ganrif, gwaith arloesol un o’r "
   "mawrion, heb ei newid fawr wedyn; gyda’r eglwys a’r pentref, a fu’n fwrdeistref, mae’n ffurfio grŵp maenoraidd; mae’r "
   "safle isel yn debyg o gadw dyddodion dan ddŵr.",
   _SAM + "586")
_s("cb06-cadw-sam-white", "Cadw", "Cadw", "White Castle (scheduled monument MM006)", *_CSAM,
   "With Grosmont (MM007) and Skenfrith (MM088) one of the Three Castles; probably first of earth and timber, built soon "
   "after the Norman conquest by William Fitz Osbern to stamp his overlordship on the area; the great mound, the deep moat "
   "and the crescent-shaped hornwork to the south may all belong to it; two phases of stone building about 100 years apart: "
   "at the south-east end of the inner ward the very thick foundations of a small squarish keep of the first half of the "
   "12th century, at first within a timber curtain; the stone curtain built in the 1180s, without towers, faceted, its "
   "entrance at the south end beside the keep; in the mid-13th century the crown granted the castle to the Lord Edward "
   "(later Edward I), his first castle in Wales and forerunner of his castles in the north; his works pulled down the keep "
   "and turned the castle round so that the entrance was at the north-western end, with a strong gatehouse of two round "
   "towers, doors, portcullis and drawbridge, and round towers on the angles of the curtain; the outer ward was walled in "
   "stone with towers and a small gatehouse on the south-east; its purpose was always military, and as a deterrent it "
   "succeeded, for it was never attacked; austere, only arrowslits, the moat exceptionally deep and steep-sided; the only "
   "civilian concession a chapel, its chancel on the second floor of the south-east tower and its nave projecting into the "
   "ward; timber buildings along the east and west walls: the kitchen with its round oven on the west, the hall, buttery and "
   "pantry on the east, and a well, private apartment and deep latrine pit to the south; troops probably lodged in the outer "
   "ward, the commander probably in the north-west tower; after Edward I’s pacification of Wales an administrative centre, "
   "a ruin by the 16th century.",
   "Gyda’r Grysmwnt (MM007) ac Ynysgynwraidd (MM088) un o’r Tri Chastell; o bridd a phren i ddechrau yn ôl pob tebyg, a godwyd "
   "yn fuan wedi’r goncwest Normanaidd gan William Fitz Osbern i osod ei arglwyddiaeth ar yr ardal; efallai fod y twmpath "
   "mawr, y ffos ddofn a’r gwrthglawdd hanner lleuad i’r de oll yn perthyn iddo; dau gyfnod o godi mewn carreg tua chan "
   "mlynedd ar wahân: ym mhen de-ddwyreiniol y ward fewnol sylfeini trwchus iawn gorthwr bach sgwâr o hanner cyntaf y 12fed "
   "ganrif, o fewn llenfur pren i ddechrau; codwyd y llenfur carreg yn yr 1180au, heb dyrau, yn amlochrog, a’r fynedfa yn y "
   "pen deheuol wrth y gorthwr; yng nghanol y 13eg ganrif rhoddodd y Goron y castell i’r Arglwydd Edward (Edward I wedyn), ei "
   "gastell cyntaf yng Nghymru a rhagflaenydd ei gestyll yn y gogledd; tynnodd ei waith y gorthwr i lawr a throi’r castell "
   "fel bod y fynedfa ym mhen y gogledd-orllewin, â phorthdy cryf o ddau dŵr crwn, dorau, porthcwlis a phont godi, a thyrau "
   "crwn ar onglau’r llenfur; caewyd y ward allanol â mur carreg, tyrau a phorthdy bach ar y de-ddwyrain; milwrol fu ei "
   "ddiben erioed, ac fel ataliad llwyddodd, gan na ymosodwyd arno erioed; llym, dim ond agennau saethu, a’r ffos yn eithriadol "
   "o ddwfn a serth; yr unig gonsesiwn sifil oedd capel, a’i gangell ar ail lawr y tŵr de-ddwyreiniol a’i gorff yn ymestyn i’r "
   "ward; adeiladau pren ar hyd y muriau dwyreiniol a gorllewinol: y gegin â’i ffwrn gron ar y gorllewin, y neuadd, y fwtri a’r "
   "pantri ar y dwyrain, a ffynnon, fflat preifat a phwll geudy dwfn i’r de; lletyai’r milwyr yn y ward allanol yn ôl pob "
   "tebyg, a’r cadlywydd yn y tŵr gogledd-orllewinol; wedi i Edward I dawelu Cymru bu’n ganolfan weinyddol, ac yn adfail erbyn "
   "yr 16eg ganrif.",
   _SAM + "2957")
_s("cb06-cadw-skenfrith-visit", "Cadw", "Cadw", "Skenfrith Castle: visit", *_CADW,
   "One of the ‘Three Castles of Gwent’ with Grosmont and White Castle, founded by the Norman lord William fitz Osbern; the "
   "remains are of the later fortress built in the 13th century by Hubert de Burgh, its walls round a circular keep like those "
   "at Bronllys and Tretower, built on an earthen mound as a last line of defence; the Three Castles controlled a large area of "
   "border country between the Wye and the Black Mountains, Skenfrith on the Monnow overlooking one of the main routes between "
   "Wales and England; part of the site is regularly flooded by the river.",
   "Un o ‘Dri Chastell Gwent’ gyda’r Grysmwnt a’r Castell Gwyn, a sefydlwyd gan yr arglwydd Normanaidd William fitz Osbern; "
   "olion y gaer ddiweddarach a gododd Hubert de Burgh yn y 13eg ganrif ydynt, a’i muriau o amgylch gorthwr crwn fel rhai "
   "Bronllys a Thretŵr, wedi’i godi ar dwmpath pridd yn llinell amddiffyn olaf; rheolai’r Tri Chastell ardal fawr o dir y "
   "ffin rhwng Gwy a’r Mynydd Du, ac Ynysgynwraidd ar afon Mynwy uwchben un o’r prif ffyrdd rhwng Cymru a Lloegr; mae’r afon yn "
   "gorlifo rhan o’r safle’n gyson.",
   "https://cadw.gov.wales/visit/places-to-visit/skenfrith-castle")
_s("cb06-cadw-white-visit", "Cadw", "Cadw", "White Castle: visit", *_CADW,
   "The best preserved and most imposing of the Three Castles with Grosmont and Skenfrith, built to control the border; first "
   "of wood and earth, then remade in stone; the name may come from the white rendering on its masonry; the large outer ward "
   "is as big as a football pitch, and the pear-shaped inner ward sits behind a deep, steep-sided, water-filled moat; many of "
   "its features are thought to be the work of the Lord Edward, later Edward I, who took the Three Castles in 1254; his "
   "first Welsh castle, a forerunner of the mighty fortresses he built in north Wales; the inner ward is reached by a bridge "
   "over the moat from the outer ward.",
   "Y gorau ei gyflwr a’r mwyaf mawreddog o’r Tri Chastell gyda’r Grysmwnt ac Ynysgynwraidd, a godwyd i reoli’r ffin; o bren "
   "a phridd i ddechrau, yna mewn carreg; efallai mai’r rendr gwyn ar ei furiau a roddodd ei enw iddo; mae’r ward allanol "
   "fawr cymaint â chae pêl-droed, a’r ward fewnol ar ffurf gellygen y tu ôl i ffos ddŵr ddofn a serth; credir mai’r "
   "Arglwydd Edward, Edward I wedyn, a gymerodd y Tri Chastell yn 1254, a wnaeth lawer o’i nodweddion; ei gastell Cymreig "
   "cyntaf, a rhagflaenydd y caerau mawr a gododd yng ngogledd Cymru; cyrhaeddir y ward fewnol dros bont ar draws y ffos o’r "
   "ward allanol.",
   "https://cadw.gov.wales/visit/places-to-visit/white-castle")
_s("cb06-lloyd-1232", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, p. 677 and notes 122 and 137", *_LLOYD,
   "In 1232 ‘the great edifice of the justiciar’s power came toppling down’; Peter of Rivaux succeeded to nearly all Hubert "
   "de Burgh’s possessions in Wales, and on 28 September 1232 notice was sent to the constable of the ‘three castles’ in Upper "
   "Gwent (Blancchastel = Llantilio); Hubert de Burgh, on his release from captivity at the end of October 1233, was carried "
   "off to Chepstow by way of the Aust ferry; Henry III was at Grosmont on 11, 12 and 13 November 1233.",
   "Yn 1232 ‘daeth adeilad mawr grym yr ustus i lawr’; cafodd Peter o Rivaux bron holl eiddo Hubert de Burgh yng Nghymru, ac "
   "ar 28 Medi 1232 anfonwyd rhybudd at gwnstabl y ‘tri chastell’ yng Ngwent Uwch Coed (Blancchastel = Llandeilo); wedi ei "
   "ryddhau o gaethiwed ddiwedd Hydref 1233, cludwyd Hubert de Burgh i Gas-gwent ar hyd fferi Aust; roedd Harri III yn y "
   "Grysmwnt ar 11, 12 a 13 Tachwedd 1233.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb06-lloyd-1254", "Lloyd, History of Wales", "Lloyd, Hanes Cymru", "A History of Wales, vol. II, p. 714", *_LLOYD,
   "In 1254 Henry III gave his son Edward, born in 1239, Ireland, Gascony, Cheshire and the crown lands in Wales, among them "
   "the Middle Country, Cardigan, Carmarthen, Montgomery, Builth and ‘the three castles of the famous trilateral of Upper "
   "Gwent, Grosmont, Skenfrith, and White Castle’; in 1255 Llywelyn ap Gruffudd became ruler of all Gwynedd above Conwy.",
   "Yn 1254 rhoddodd Harri III i’w fab Edward, a anwyd yn 1239, Iwerddon, Gasgwyn, Swydd Gaer a thiroedd y Goron yng "
   "Nghymru, yn eu plith y Berfeddwlad, Aberteifi, Caerfyrddin, Trefaldwyn, Buellt a ‘thri chastell triongl enwog Gwent Uwch "
   "Coed, y Grysmwnt, Ynysgynwraidd a’r Castell Gwyn’; yn 1255 daeth Llywelyn ap Gruffudd yn rheolwr holl Wynedd uwch Conwy.",
   _AO + "historyofwalesfr02lloyuoft")

# ---------- Swansea ----------
_s("cb06-cadw-sam-swansea", "Cadw", "Cadw", "Swansea Castle (scheduled monument GM012)", *_CSAM,
   "Swansea Castle stands on a clifftop below which the Tawe once flowed, commanding the lowest crossing of the river, the "
   "main east–west route in south Wales and a good harbour; in its heyday in the late 13th century it stretched from Welcome "
   "Lane in the north to Caer Street in the south, and from the clifftop almost to Princess Way; first mentioned in 1116, "
   "when the Welsh attacked it; founded by Henry I’s friend Henry de Beaumont, first earl of Warwick, as the seat of the "
   "lordship of Gower granted to him about 1106; first a motte and bailey, its ditch excavated north of the present remains; "
   "rebuilt in stone on the same site, probably after the Welsh razed it in 1217, a curtain wall and mural tower being found; "
   "this small ‘Old Castle’ had a large rectangular outer bailey walled in stone in the 13th century; the ‘New Castle’, of "
   "which the remains are part, lay in its south-east corner on the site of an earlier graveyard, of the late 13th to early "
   "14th century, when Edward I’s pacification had taken away its military importance; the de Braose lords preferred to live "
   "at Oystermouth; the gates and towers of the bailey, Harold’s Gate, Donald’s Tower, Bokynham Tower and Singleton Tower, "
   "were sold off in the early 14th century; the visible north and south blocks are probably the work of William de Braose II "
   "and III; the south block has its arcaded parapet, two large windows of the first-floor hall above three barrel-vaulted "
   "chambers, a sub-basement with battered walls giving access to the river, a solar reached by steps, a round garderobe "
   "tower at full height and a turret with an arrowslit; the north tower has cross arrowslits and three vaulted chambers, "
   "with four rooms inserted in the late 18th century when it was made a debtors’ prison.",
   "Saif Castell Abertawe ar ben clogwyn a llif afon Tawe islaw iddo gynt, gan reoli’r groesfan isaf ar yr afon, y brif "
   "ffordd o’r dwyrain i’r gorllewin yn ne Cymru a harbwr da; yn ei anterth ddiwedd y 13eg ganrif ymestynnai o Welcome Lane "
   "yn y gogledd i Stryd Caer yn y de, ac o ben y clogwyn bron at Princess Way; fe’i crybwyllir gyntaf yn 1116, pan ymosododd "
   "y Cymry arno; fe’i sefydlwyd gan Henry de Beaumont, cyfaill Harri I ac iarll cyntaf Warwick, yn ganolfan arglwyddiaeth "
   "Gŵyr a roddwyd iddo tua 1106; mwnt a beili i ddechrau, a’i ffos wedi’i chloddio i’r gogledd o’r olion presennol; ailgodwyd "
   "mewn carreg ar yr un safle, wedi i’r Cymry ei chwalu yn 1217 yn ôl pob tebyg, a chafwyd llenfur a thŵr mur; roedd gan yr "
   "‘Hen Gastell’ bach hwn feili allanol mawr petryal a gaewyd â mur carreg yn y 13eg ganrif; yn ei gornel dde-ddwyreiniol, ar "
   "safle mynwent gynharach, roedd y ‘Castell Newydd’, y mae’r olion yn rhan ohono, o ddiwedd y 13eg hyd ddechrau’r 14eg ganrif, "
   "pan oedd heddwch Edward I wedi dwyn ei bwysigrwydd milwrol; roedd yn well gan arglwyddi de Braose fyw yn Ystumllwynarth; "
   "gwerthwyd pyrth a thyrau’r beili, Porth Harold, Tŵr Donald, Tŵr Bokynham a Thŵr Singleton, ddechrau’r 14eg ganrif; gwaith "
   "William de Braose II a III yn ôl pob tebyg yw’r blociau gogleddol a deheuol a welir; mae gan y bloc deheuol ei barapet bwaog, "
   "dwy ffenestr fawr neuadd y llawr cyntaf uwchlaw tair siambr fwaog, is-islawr â muriau goleddol a mynediad i’r afon, solar "
   "a grisiau ato, tŵr geudy crwn ar ei lawn uchder a thwred ag agen saethu; mae gan y tŵr gogleddol agennau saethu croes a "
   "thair siambr fwaog, a phedair ystafell a osodwyd ddiwedd y 18fed ganrif pan wnaed ef yn garchar dyledwyr.",
   _SAM + "3759")
_s("cb06-cadw-sam-oldcastle", "Cadw", "Cadw", "Original Swansea Castle (scheduled monument GM441)", *_CSAM,
   "The remains of the first phases of Swansea Castle stand on the crest of a north–south gravel scarp, bounded on the east "
   "by the navigable Tawe, now The Strand; the castle suffered in many Welsh raids and changed hands many times; the first "
   "castle was a motte and bailey of which nothing stands above ground, the west side of its deep ditch having been "
   "excavated; the stone ‘Old Castle’ that followed, probably after 1217, is known from the west side of its curtain wall and "
   "a mural tower found below ground.",
   "Saif olion cyfnodau cyntaf Castell Abertawe ar grib sgarp graean o’r gogledd i’r de, ac afon Tawe fordwyol, sef The "
   "Strand heddiw, ar y dwyrain; dioddefodd y castell mewn llawer o gyrchoedd gan y Cymry a newid dwylo lawer gwaith; mwnt a "
   "beili oedd y castell cyntaf, heb ddim ohono uwchlaw’r ddaear, a chloddiwyd ochr orllewinol ei ffos ddofn; mae’r ‘Hen "
   "Gastell’ carreg a’i dilynodd, wedi 1217 yn ôl pob tebyg, yn hysbys o ochr orllewinol ei lenfur a thŵr mur a gafwyd dan "
   "ddaear.",
   _SAM + "3738")
_s("cb06-cadw-lb-swansea", "Cadw", "Cadw", "Swansea Castle (listed building 11568, Grade I)", *_CLB,
   "In the centre of the city on the curving west bank of the former course of the Tawe; largely of the 13th and 14th "
   "centuries, when the de Braose family held it, reused and built against later; two blocks, a small square tower on the "
   "north, later a debtors’ prison, which may hold the earliest surviving work, and a larger residential block at the south-"
   "east angle; its most distinguished feature is the arcaded parapet associated with the work of Henry Gower, Bishop of St "
   "Davids (d. 1347), in the bishop’s palaces at Lamphey and St Davids.",
   "Yng nghanol y ddinas ar lan orllewinol grom hen gwrs afon Tawe; o’r 13eg a’r 14eg ganrif yn bennaf, pan oedd yn eiddo i "
   "deulu de Braose, wedi’i ailddefnyddio ac adeiladu yn ei erbyn wedyn; dau floc, tŵr bach sgwâr ar y gogledd, carchar "
   "dyledwyr wedyn, a allai gynnwys y gwaith cynharaf sydd ar ôl, a bloc preswyl mwy yn y gornel dde-ddwyreiniol; ei nodwedd "
   "orau yw’r parapet bwaog a gysylltir â gwaith Henry Gower, Esgob Tyddewi (m. 1347), ym mhalasau’r esgob yn Llandyfái a "
   "Thyddewi.",
   _LB + "11568")
_s("cb06-brut-1116", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, s.a. 1113 [= 1116], pp. 122–125", *_BRUT,
   "After his attack on Llandovery, Gruffudd ap Rhys sent his companions to attack ‘a castle that was near Abertawy; and "
   "which belonged to an earl named Henry Beaumont’; they burned the outworks, but the garrison defended the tower and "
   "killed a few of his men, and he withdrew; after this many young men from every side gathered to him, hoping to restore "
   "the British kingdom.",
   "Wedi ei ymosodiad ar Lanymddyfri, anfonodd Gruffudd ap Rhys ei gymdeithion i ymosod ar ‘gastell a oedd yn ymyl Aber "
   "Tawy’, eiddo iarll o’r enw Henri Bemond; llosgasant yr allfuriau, ond amddiffynnodd y garsiwn y tŵr a lladd rhai o’i "
   "wŷr, ac enciliodd; wedi hyn ymgasglodd llawer o wŷr ieuainc o bob tu ato, yn gobeithio adfer teyrnas y Brythoniaid.",
   _AO + "brutytywysogiono00cara")
_s("cb06-brut-1215", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, s.a. 1215, pp. 286–289", *_BRUT,
   "Young Rhys (Rhys Ieuanc) gathered a great army, took Cydweli and Carnwyllion, then went into Gower; he took the castle "
   "of Llwchwr and the castle of Hugh, and the next day marched on Sein Henydd, and for fear of him the garrison burned the "
   "town; by the end of three days he had taken all the castles of Gower and went home ‘happy and victorious’.",
   "Casglodd Rhys Ieuanc fyddin fawr, cymerodd Gydweli a Charnwyllion, yna aeth i Ŵyr; cymerodd gastell Llwchwr a chastell "
   "Hu, a’r dydd wedyn gorymdeithiodd ar Sein Henydd, a rhag ei ofn llosgodd y castellwyr y dref; ymhen tri diwrnod roedd "
   "wedi cymryd holl gestyll Gŵyr ac aeth adref ‘yn llawen ac yn fuddugol’.",
   _AO + "brutytywysogiono00cara")
_s("cb06-brut-1217", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, s.a. 1217, pp. 302–305", *_BRUT,
   "Llywelyn led his army to Gower over the Black Mountain; Reginald de Breos came with six knights to put himself in "
   "Llywelyn’s hands; later that year Rhys Gryg destroyed the castle of Sein Henydd and all the castles of Gower, drove out "
   "the English settlers so that they had no hope of returning, and placed Welshmen to dwell in the lands.",
   "Arweiniodd Llywelyn ei fyddin i Ŵyr dros y Mynydd Du; daeth Reginald de Breos gyda chwe marchog i’w roi ei hun yn nwylo "
   "Llywelyn; yn ddiweddarach y flwyddyn honno chwalodd Rhys Gryg gastell Sein Henydd a holl gestyll Gŵyr, gyrrodd allan y "
   "gwladychwyr Saesneg fel nad oedd gobaith iddynt ddychwelyd, a gosododd Gymry i fyw yn y tiroedd.",
   _AO + "brutytywysogiono00cara")
_s("cb06-brut-1221", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, s.a. 1221, pp. 310–311", *_BRUT,
   "About the feast of St Nicholas, John de Breos repaired the castle of Abertawe and Sein Henydd ‘by the permission and "
   "advice of Llywelyn, son of Iorwerth’; the next year died young Rhys, son of Gruffudd, son of the Lord Rhys, praised as "
   "‘the light of the old’ and ‘the gem of the young’.",
   "Tua gŵyl Sant Nicolas, atgyweiriodd John de Breos gastell Aber Tawy a Sein Henydd ‘trwy ganiatâd a chyngor Llywelyn ab "
   "Iorwerth’; y flwyddyn wedyn bu farw Rhys Ieuanc fab Gruffudd fab yr Arglwydd Rhys, a ganmolir yn ‘oleuni’r hen’ ac yn "
   "‘em yr ieuainc’.",
   _AO + "brutytywysogiono00cara")
_s("cb06-lloyd-gower", "Lloyd, History of Wales", "Lloyd, Hanes Cymru", "A History of Wales, vol. I, pp. 269–270; vol. II, p. 430", *_LLOYD,
   "Before the Normans, Swansea ‘was in all probability but a stretch of sand, the haunt of sea-gull and plover’; its early "
   "English forms, Sweinesie, Sweynesia, Sweynese, show the name is the ‘ey’ (island) of a Norse Sweyn, not ‘swan’ or ‘sea’; "
   "Gower had been held by Hywel ap Goronwy, and after his death Henry I granted it to his friend and companion Earl Henry of "
   "Warwick, ‘who fixed the centre of the lordship at the mouth of the Tawe and thus became the founder of Swansea’; English "
   "settlers changed the southern half, and the distinction grew between Welsh and English Gower; Earl Henry died in 1119 "
   "and was followed by his son Roger.",
   "Cyn y Normaniaid, ‘nid oedd Abertawe, yn ôl pob tebyg, ond darn o dywod, cynefin gwylan a chwtiad’; dengys ei ffurfiau "
   "Saesneg cynnar, Sweinesie, Sweynesia, Sweynese, mai ‘ey’ (ynys) rhyw Sweyn o Norseman yw’r enw, nid ‘swan’ na ‘sea’; "
   "Hywel ap Goronwy a ddaliai Ŵyr, ac wedi ei farw rhoddodd Harri I ef i’w gyfaill Iarll Henry o Warwick, ‘a osododd ganol yr "
   "arglwyddiaeth yn aber Tawe a thrwy hynny sefydlu Abertawe’; newidiodd gwladychwyr Saesneg yr hanner deheuol, a thyfodd y "
   "gwahaniaeth rhwng Gŵyr Gymraeg a Gŵyr Saesneg; bu farw’r Iarll Henry yn 1119 a’i ddilyn gan ei fab Roger.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb06-lloyd-swansea-wars", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 434, 470, 576, 638, 645, 652, 657, 677 and 719", *_LLOYD,
   "1116: Gruffudd ap Rhys’s siege of the Earl of Warwick’s castle at Swansea won only the outworks, but crowds of young "
   "Welshmen gathered to him; 1 January 1136: Hywel ap Maredudd beat the settlers of Gower in battle between Loughor and "
   "Swansea, killing over 500, the Welsh’s first taste of victory and the signal for a rising in all South Wales; 1192: the "
   "Lord Rhys laid a long siege to Swansea, which famine almost brought to fall, but discord among his sons and the drowning "
   "of some of his men made him withdraw; 1212: Rhys Gryg set fire to the town of Swansea; 1215: the younger Rhys swept the "
   "coast from Swansea to Carmarthen; 1217: Llywelyn marched over the Black Mountains and down the Tawe, and Reginald de "
   "Breos with six knights came to meet him and surrendered Swansea, which Llywelyn left Rhys Gryg to guard; 1219: Llywelyn "
   "gave his daughter Margaret to John de Breos, took Gower from Rhys Gryg for him, and in December 1221 encouraged him to "
   "repair the demolished castle of Swansea; 1232: John de Breos was killed at Bramber by a fall from his horse, and Gower "
   "and Swansea came into the king’s hands; 1257: Llywelyn ap Gruffudd’s army won the Welsh of Gower, Kidwelly and "
   "Carnwyllion to his obedience.",
   "1116: dim ond yr allfuriau a enillodd gwarchae Gruffudd ap Rhys ar gastell Iarll Warwick yn Abertawe, ond ymgasglodd "
   "tyrfaoedd o Gymry ifainc ato; 1 Ionawr 1136: trechodd Hywel ap Maredudd wladychwyr Gŵyr mewn brwydr rhwng Casllwchwr ac "
   "Abertawe, gan ladd dros 500, blas cyntaf y Cymry ar fuddugoliaeth a’r arwydd i godi drwy holl Dde Cymru; 1192: gosododd yr "
   "Arglwydd Rhys warchae hir ar Abertawe, a bu bron i newyn ei chwympo, ond gwnaeth anghydfod rhwng ei feibion a boddi rhai "
   "o’i wŷr iddo encilio; 1212: rhoddodd Rhys Gryg dref Abertawe ar dân; 1215: ysgubodd Rhys Ieuanc yr arfordir o Abertawe i "
   "Gaerfyrddin; 1217: gorymdeithiodd Llywelyn dros y Mynydd Du ac i lawr dyffryn Tawe, a daeth Reginald de Breos gyda chwe "
   "marchog i’w gyfarfod ac ildio Abertawe, a gadawodd Llywelyn Rys Gryg i’w gwarchod; 1219: rhoddodd Llywelyn ei ferch "
   "Margaret i John de Breos, cymerodd Ŵyr oddi ar Rys Gryg iddo, ac yn Rhagfyr 1221 ei annog i atgyweirio castell drylliedig "
   "Abertawe; 1232: lladdwyd John de Breos yn Bramber gan gwymp oddi ar ei geffyl, a daeth Gŵyr ac Abertawe i ddwylo’r brenin; "
   "1257: enillodd byddin Llywelyn ap Gruffudd Gymry Gŵyr, Cydweli a Charnwyllion i’w ufudd-dod.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb06-gir-swansea", "Gerald, Itinerary", "Gerallt, Hanes y Daith",
   "The Itinerary through Wales, book I, chapter 8, pp. 67–68, with notes", *_GIR,
   "‘Entering the province called Goer, we spent the night at the castle of Sweynsei, which in Welsh is called Abertawe, or "
   "the fall of the river Tawe into the sea’; next morning after mass many took the cross, and an old man of the district "
   "named Cador gave the archbishop a tenth of all he had, asking remission of half his penance, then came back and offered "
   "as much again for the other half, and the archbishop, smiling at his devout ingenuity, embraced him; Hoare’s note: the "
   "old castle, then a prison, was so surrounded by houses that a stranger might visit Swansea without knowing it was there, "
   "it passed to the see of St Davids and was rebuilt by Bishop Gower; the 1908 note: no longer a prison but the office of the "
   "‘Cambria Daily Leader’, and Swansea ‘is still known to Welshmen, as in the days of Giraldus, as Abertawe’.",
   "‘Wrth ddod i’r dalaith a elwir Gŵyr, treuliasom y nos yng nghastell Sweynsei, a elwir yn Gymraeg Abertawe, sef cwymp "
   "afon Tawe i’r môr’; fore trannoeth wedi’r offeren cymerodd llawer y groes, a rhoddodd hen ŵr o’r ardal o’r enw Cador "
   "ddegfed ran o’i holl eiddo i’r archesgob, gan ofyn maddau hanner ei benyd, yna dychwelodd a chynnig yr un faint eto am "
   "yr hanner arall, a gwenodd yr archesgob ar ei ddyfeisgarwch duwiol a’i gofleidio; nodyn Hoare: roedd yr hen gastell, yn "
   "garchar bryd hynny, wedi’i amgylchynu gan dai fel y gallai dieithryn ymweld ag Abertawe heb wybod ei fod yno, aeth i "
   "esgobaeth Tyddewi a’i ailgodi gan yr Esgob Gower; nodyn 1908: nid carchar mwyach ond swyddfa’r ‘Cambria Daily Leader’, "
   "ac mae Abertawe ‘yn dal yn hysbys i Gymry, fel yn nyddiau Gerallt, fel Abertawe’.",
   _AO + "itinerarythrough00giraiala")
_s("cb06-lewis-swansea", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Swansea", *_LEWIS,
   "The Welsh call the town ‘Abertawy’, from the mouth of the Tawe; Lewis says it was the capital of Gower and ‘the key to "
   "the English possessions in Glamorgan’; Rhys ap Gruffudd attacked it but the castle resisted, and he burned the town; "
   "early in the 13th century Rhys Fychan, helped by Llywelyn ab Iorwerth, destroyed the Norman fortresses of Gower, and "
   "Llywarch ap Llywelyn’s ode to the victor says: ‘In Swansea, that peaceless town, the towers are rent, and now peace "
   "prevails there; in strongly fortified Swansea, the key of England, all the women are widows’; Henry Gower, Bishop of St "
   "Davids, restored the castle, as well as building the palace at St Davids and enlarging Lamphey, all three marked by an "
   "open parapet pierced with arches; in 1331 the bishop, a native of Gower, founded a hospital of St David at Swansea, worth "
   "£20 at the Dissolution; in Owain Glyndŵr’s rising the town was burned; the borough had charters from the de Breos lords "
   "and from King John, Henry III, William de Breos (1305, with wood for building ships and houses and the right to elect a "
   "portreeve) and Edward III; Oliver Cromwell was made lord of Swansea and Gower by Parliament, gave £10 to the poor in May "
   "1648, dined there in July 1649 with the portreeve William Bayly, and in 1655 gave a charter making the town a body of "
   "mayor, aldermen and burgesses.",
   "Gelwir y dref gan y Cymry yn ‘Abertawy’, o aber afon Tawe; dywed Lewis mai hi oedd prifddinas Gŵyr ac ‘allwedd eiddo’r "
   "Saeson ym Morgannwg’; ymosododd Rhys ap Gruffudd arni ond safodd y castell, a llosgodd y dref; ddechrau’r 13eg ganrif "
   "chwalodd Rhys Fychan, gyda help Llywelyn ab Iorwerth, gaerau Normanaidd Gŵyr, a dywed awdl Llywarch ap Llywelyn i’r "
   "buddugwr: yn Abertawe, y dref ddi-hedd, mae’r tyrau wedi’u rhwygo, a heddwch yno bellach; yn Abertawe gadarn, allwedd "
   "Lloegr, gweddwon yw’r gwragedd oll; adferodd Henry Gower, Esgob Tyddewi, y castell, ac adeiladu’r palas yn Nhyddewi ac "
   "ehangu Llandyfái, y tri â pharapet agored a bwâu drwyddo; yn 1331 sefydlodd yr esgob, a aned yng Ngŵyr, ysbyty Dewi Sant "
   "yn Abertawe, gwerth £20 adeg y Diddymu; yng ngwrthryfel Owain Glyndŵr llosgwyd y dref; cafodd y fwrdeistref siarteri gan "
   "arglwyddi de Breos a chan y Brenin John, Harri III, William de Breos (1305, â choed i adeiladu llongau a thai a’r hawl i "
   "ethol porthfaer) ac Edward III; gwnaed Oliver Cromwell yn arglwydd Abertawe a Gŵyr gan y Senedd, rhoddodd £10 i’r tlodion "
   "ym Mai 1648, ciniawodd yno yng Ngorffennaf 1649 gyda’r porthfaer William Bayly, ac yn 1655 rhoddodd siarter yn gwneud y "
   "dref yn gorff o faer, henaduriaid a bwrdeisiaid.",
   "https://www.british-history.ac.uk/topographical-dict/wales/pp374-384")
_s("cb06-clark-gower", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 162–163: the castles of Glamorgan and Gower", *_CLARK,
   "On the Tawe stands ‘the castle of Abertawe or Swansea, a structure remarkable for its open parapet with a rampart wall "
   "above the arches, the work of Bishop Gower’; Swansea was the caput (head) of Gower under the Earls of Warwick and the De "
   "Braoses, and under it were the castles of Oystermouth and Loughor, ‘called the keys of Gower’.",
   "Ar afon Tawe saif ‘castell Abertawe, adeilad hynod am ei barapet agored a mur rhodfa uwchlaw’r bwâu, gwaith yr Esgob "
   "Gower’; Abertawe oedd pen arglwyddiaeth Gŵyr dan Ieirll Warwick a theulu De Braose, ac oddi tano roedd cestyll "
   "Ystumllwynarth a Chasllwchwr, ‘a elwir yn allweddi Gŵyr’.",
   _AO + "mediaevalmilitar01claruoft")

# ---------- Bodelwyddan ----------
_s("cb06-cadw-lb-bodelwyddan", "Cadw", "Cadw", "Bodelwyddan Castle (listed building 1383, Grade II*)", *_CLB,
   "On rising ground about 2½ miles west of St Asaph and just over half a mile south of Bodelwyddan village, in grounds within a park "
   "wall; the mansion of the Humphreys family, sold to Sir William Williams, Speaker of the House of Commons, about 1690; a "
   "drawing of that time shows a double-pile house of two storeys and an attic with two wings on the south-east front; little "
   "changed in the 18th century; the Williamses grew rich on lead mining; in 1805 Sir John Williams, first baronet, remodelled "
   "it in the Greek Revival style with a Doric loggia; his son Sir John Hay Williams, who inherited in 1830, had the architects "
   "Hansom and Welch turn it into a castle, about 1830–42; a private gasworks by 1871; Sir William Grenville Williams made "
   "more changes from 1876, his monogram and the cross-foxes crest with the date 1886 in the tiles of the entrance hall and "
   "Watts Hall; he died in 1904, and under Sir William Willoughby Williams the estate was sold in 1918; the Army used the house "
   "in the Great War and the War Office bought it; in 1920 Mrs Florence Lindley leased it and opened Lowther College, which "
   "bought the freehold in 1925 and closed in 1982; Clwyd County Council took it, part became a hotel, and Bodelwyddan Castle "
   "Trust ran the house and art gallery; about 1860 it was the seat of Lady Margaret Willoughby de Broke’s model estate of "
   "mansion, lodge, village, school, church and parsonage; built of local limestone with a corbelled, crenellated parapet, "
   "towers hiding chimneys, twin towers on the north-east joined by a high battlemented arch, lattice gates like portcullises "
   "and machicolations; on the north-east front a possibly 17th-century carved figure in a niche, named by a Welsh inscription "
   "‘Y Gwr Hir’, with bones said to be walled up there; inside, a drawing room with fan vaulting on king’s-head corbels and "
   "early gas brackets, a dining room fireplace carved with a scene of stone quarrying, a billiard room with a hunting frieze; "
   "the south-east front keeps the three-part form of the earlier 16th- or 17th-century house at its core.",
   "Ar dir sy’n codi tua 2½ milltir i’r gorllewin o Lanelwy ac ychydig dros hanner milltir i’r de o bentref Bodelwyddan, mewn tir o fewn "
   "mur parc; plasty teulu Humphreys, a werthwyd i Syr William Williams, Llefarydd Tŷ’r Cyffredin, tua 1690; dengys llun o’r "
   "cyfnod dŷ dwbl deulawr a chroglofft â dwy adain ar y blaen de-ddwyreiniol; ychydig o newid yn y 18fed ganrif; daeth y "
   "teulu’n gyfoethog ar fwyngloddio plwm; yn 1805 ailwampiodd Syr John Williams, y barwnig cyntaf, ef yn null yr Adfywiad "
   "Groegaidd â loggia Dorig; cyflogodd ei fab Syr John Hay Williams, a etifeddodd yn 1830, y penseiri Hansom a Welch i’w droi’n "
   "gastell, tua 1830–42; gwaith nwy preifat erbyn 1871; gwnaeth Syr William Grenville Williams ragor o newidiadau o 1876, a’i "
   "fonogram a chrib y llwynogod croes gyda’r dyddiad 1886 yn nheils y cyntedd a Neuadd Watts; bu farw yn 1904, a than Syr "
   "William Willoughby Williams gwerthwyd yr ystad yn 1918; defnyddiodd y Fyddin y tŷ yn y Rhyfel Mawr a’i brynu gan y Swyddfa "
   "Ryfel; yn 1920 cymerodd Mrs Florence Lindley brydles arno ac agor Coleg Lowther, a brynodd y rhydd-ddaliad yn 1925 ac a "
   "gaeodd yn 1982; daeth i Gyngor Sir Clwyd, aeth rhan yn westy, a rhedai Ymddiriedolaeth Castell Bodelwyddan y tŷ a’r oriel; "
   "tua 1860 roedd yn ganolfan ystad fodel yr Arglwyddes Margaret Willoughby de Broke o blasty, porthordy, pentref, ysgol, "
   "eglwys a phersondy; o galchfaen lleol â pharapet bylchog ar gorbelau, tyrau’n cuddio simneiau, dau dŵr ar y gogledd-"
   "ddwyrain wedi’u cysylltu â bwa uchel bylchog, gatiau dellt fel porthcwlis a machicoliadau; ar y blaen gogledd-ddwyreiniol "
   "ddelw gerfiedig, o’r 17eg ganrif efallai, mewn cilfach, a’r arysgrif Gymraeg ‘Y Gwr Hir’ arni, a dywedir bod esgyrn wedi’u "
   "cau yn y mur yno; y tu mewn, ystafell groeso â chromen wyntyll ar gorbelau pennau brenhinoedd a hen fracedi nwy, lle tân "
   "yn yr ystafell fwyta wedi’i gerfio â golygfa chwarel gerrig, ac ystafell biliards â ffris hela; mae’r blaen de-ddwyreiniol "
   "yn cadw ffurf deirran y tŷ cynharach o’r 16eg neu’r 17eg ganrif sydd wrth ei graidd.",
   _LB + "1383")
_s("cb06-cadw-lb-icehouse", "Cadw", "Cadw", "Bodelwyddan Castle Ice House (listed building 1384, Grade II*)", *_CLB,
   "Probably late 18th century, perhaps built on or near a lead mine shaft, with several mines close by; a round red-brick ice "
   "house with a dome; in his diary for 1844 Sir John Hay Williams records forty men and eight teams of horses hauling ice "
   "to fill it, probably from the pools of Felin-y-gors at the east edge of the park.",
   "O ddiwedd y 18fed ganrif yn ôl pob tebyg, efallai ar neu ger siafft mwynglawdd plwm, a sawl mwynglawdd gerllaw; tŷ iâ "
   "crwn o frics coch â chromen; yn ei ddyddiadur am 1844 cofnoda Syr John Hay Williams ddeugain dyn ac wyth gwedd o geffylau’n "
   "cludo iâ i’w lenwi, o byllau Felin-y-gors ar ymyl ddwyreiniol y parc yn ôl pob tebyg.",
   _LB + "1384")
_s("cb06-cadw-lb-obelisk", "Cadw", "Cadw", "Obelisk in Bodelwyddan Castle Garden (listed building 80752)", *_CLB,
   "A limestone obelisk about 5 m high, put up in 1837 by Sir John Hay Williams in honour of his parents, and used in 1857 by "
   "Hugh, third baronet, in memory of his brother-in-law Henry Peyto Verney, Lord Willoughby de Broke (d. 1852), recording "
   "his ‘unvarying kindness and interest to this place’; the Bodelwyddan fortune, overstretched, was rescued when Margaret, "
   "sister of the third baronet, married into the wealth of the Willoughby de Broke family of Compton Verney; after her "
   "husband’s death she spent freely on the estate, above all on the Marble Church, despite opposition from his family; the "
   "obelisk was moved to its present place in 1990.",
   "Obelisg calchfaen tua 5 m o uchder, a godwyd yn 1837 gan Syr John Hay Williams er anrhydedd i’w rieni, a’i ddefnyddio yn "
   "1857 gan Hugh, y trydydd barwnig, er cof am ei frawd-yng-nghyfraith Henry Peyto Verney, Arglwydd Willoughby de Broke (m. "
   "1852), gan gofnodi ei ‘garedigrwydd a’i ddiddordeb di-ball yn y lle hwn’; achubwyd ffortiwn gorestynedig Bodelwyddan pan "
   "briododd Margaret, chwaer y trydydd barwnig, i gyfoeth teulu Willoughby de Broke o Compton Verney; wedi marw ei gŵr "
   "gwariodd yn hael ar yr ystad, yn anad dim ar yr Eglwys Farmor, er gwaethaf gwrthwynebiad ei deulu ef; symudwyd yr obelisg "
   "i’w le presennol yn 1990.",
   _LB + "80752")
_s("cb06-pennant-bodlewyddan", "Pennant, Tours in Wales", "Pennant, Teithiau yng Nghymru",
   "Tours in Wales, vol. III, pp. 28–29 (Beaumaris), 75 (Llantrisant) and 155 (Bodlewyddan); vol. I, p. 110 (Northop)", *_PEN,
   "Bodlewyddan, the seat of John Williams, was bought by his grandfather Sir William, Speaker of the House of Commons; before "
   "that it was for many generations the property of the Humphreys, descended from Rhys Goch, brother to Gwerydd ap Rhys, "
   "one of the fifteen tribes of North Wales, a contemporary of Owain Gwynedd; the editor adds that Sir John Williams was made "
   "a baronet in 1798 and greatly enlarged the house and improved the grounds; at Beaumaris, Henllys was the seat of Gwerydd "
   "ap Rhys Goch and his posterity until Edward I removed them to Bodlewyddan and gave their old patrimony to his new "
   "borough; Llantrisant church in Anglesey has the monument of the Rev. Hugh Williams, ancestor of the families of Wynnstay "
   "and Bodlewyddan and father of Sir William Williams, Speaker and solicitor general in 1687; at Northop Pennant suspected a "
   "carved tomb was that of a captain of Tegeingl named in the pedigree of the Humphreys of Bodlewyddan.",
   "Prynwyd Bodlewyddan, cartref John Williams, gan ei daid Syr William, Llefarydd Tŷ’r Cyffredin; cyn hynny bu’n eiddo i "
   "deulu Humphreys am genedlaethau lawer, disgynyddion Rhys Goch, brawd Gwerydd ap Rhys, un o bymtheg llwyth Gwynedd, cyfoeswr "
   "ag Owain Gwynedd; ychwanega’r golygydd i Syr John Williams gael ei wneud yn farwnig yn 1798 ac iddo ehangu’r tŷ’n fawr a "
   "gwella’r tiroedd; ym Miwmares, Henllys oedd cartref Gwerydd ap Rhys Goch a’i ddisgynyddion nes i Edward I eu symud i "
   "Fodlewyddan a rhoi eu hen dreftadaeth i’w fwrdeistref newydd; yn eglwys Llantrisant ym Môn mae cofeb y Parch. Hugh "
   "Williams, hynafiad teuluoedd Wynnstay a Bodlewyddan a thad Syr William Williams, Llefarydd a chyfreithiwr cyffredinol yn "
   "1687; yn Llaneurgain tybiai Pennant mai beddrod capten o Degeingl a enwir yn ach Humphreysiaid Bodlewyddan oedd un bedd "
   "cerfiedig.",
   _AO + "toursinwales03penn")


LONG["skenfrith-castle"] = dict(
    en=[
        "Skenfrith Castle stands low in the green valley of the Monnow, so close to the river that floodwater still runs against its eastern wall. Its round keep rises from the middle of a four-sided court, ringed by curtain walls and round towers of old red sandstone. With Grosmont and White Castle it made one of the most famous groups of castles in Wales, the Three Castles of Gwent, which held the border country between the Wye and the Black Mountains.[[cite:cb06-cadw-skenfrith-visit,cb06-clark-skenfrith]] Its Cymraeg name is Ynysgynwraidd, and J. E. Lloyd traced the English name Skenfrith back to the Welsh ‘ynys gynwreid’.[[cite:cb03-lloyd-1201]]",
        "|| Stands | On the bank of the Monnow, about six miles above Monmouth[[cite:cb06-clark-skenfrith]]",
        "|| Built | The present castle by Hubert de Burgh, between 1219 and 1232[[cite:cb06-cadw-sam-skenfrith]]",
        "|| Plan | A raised four-sided court with round corner towers and a round keep in the middle[[cite:cb06-cadw-sam-skenfrith]]",
        "|| Group | One of the Three Castles of Gwent, with Grosmont and White Castle[[cite:b3h-lloyd-3castles]]",
        "|| Protected | Scheduled monument MM088, in the care of Cadw[[cite:cb06-cadw-sam-skenfrith]]",
        "## A Castle in the Valley",
        "Most castles of the March were set on rocks and hilltops. Skenfrith is different. The antiquary G. T. Clark, who measured it in the 1880s, wrote that its strength lay in its low and marshy ground: the Monnow flowed within a few feet of the walls and spilled into its broad ditches. It stands where several valleys meet, five miles below Grosmont and six above Monmouth, and it formed the south-eastern corner of the Monmouthshire triangle, with Grosmont and White Castle at the other two corners.[[cite:cb06-clark-skenfrith]] Cadw describes it as standing on the banks of the river above one of the main routes between Wales and England.[[cite:cb06-cadw-skenfrith-visit]]",
        "The river was both a moat and a road. Cadw’s report on the monument tells how the Monnow gave the castle its wet defences and a way to bring goods by water, and how digging has found a great outer enclosure to the north, with a masonry wharf on the riverside.[[cite:cb06-cadw-sam-skenfrith]] The place was always hard to reach by land. When William Coxe rode there in about 1800, he wrote that travellers seldom came, for the lane was narrow, steep and stony. He found the castle in a quiet spot among the hills, ‘on the margin of the limpid and murmuring Monnow’.[[cite:cb06-coxe-skenfrith]]",
        "Because it was so out of the way, Clark believed, Skenfrith suffered little from later rebuilding and little from war. Time, he said, had done most of the damage, and in his day the walls were hidden under a rich mantle of ivy.[[cite:cb06-clark-skenfrith]]",
        "## Lords Before the Normans",
        "Welsh pedigrees remembered who held this valley before the castle-builders came. Coxe, following the older writer Enderbie, named Bach, son of Cadifor ap Gwaithfoed, as lord of Skenfrith, and said that one of the Norman lords took it from him. In Coxe’s account Gwaithfoed, who died in 1057, ruled in Ceredigion in his mother’s right, and his sons were the forefathers of many families of the district.[[cite:cb06-coxe-skenfrith]] Clark told the same story. He called Gwaithfoed the reputed ancestor of several families of Monmouthshire and east Glamorgan, and thought his family might have won the land in the victorious campaign of Caradog ap Gruffudd in 1065.[[cite:cb06-clark-skenfrith]]",
        "Both men believed the castle mound was older than the Normans. Coxe judged from the plain shape of the walls that Skenfrith was the oldest castle in Monmouthshire, and Clark thought it one of the strong places thrown up in the Mercian age.[[cite:cb06-coxe-skenfrith,cb06-clark-skenfrith]] Later digging told a different story. Cadw’s report says that the low mound under the keep was formed over the base of the tower, and is not the remains of an earlier motte.[[cite:cb06-cadw-sam-skenfrith]]",
        "The first Norman castle here is still a puzzle. Cadw says that a castle may have been founded as early as 1070 by William Fitz Osbern, the Norman lord of the border, but that its form is unknown. Excavation found Romanesque carved stones, pottery and layers from that early castle beneath the later one.[[cite:cb06-cadw-sam-skenfrith,cb06-cadw-skenfrith-visit]]",
        "## The King’s Three Castles",
        "From early on, Skenfrith never stood alone. Lloyd wrote that the castles of Grosmont, White Castle and Skenfrith made a triangle in Upper Gwent and nearly always went together. Under Henry II they were royal castles, and the sheriff of Hereford answered for them.[[cite:cb03-lloyd-1201]] The Pipe Roll of the first year of King John shows Skenfrith and White Castle in the king’s hands.[[cite:cb06-clark-skenfrith]]",
        "On 26 July 1201 John gave the three castles to Hubert de Burgh, one of his most trusted servants.[[cite:cb03-lloyd-1201]] Hubert seems to have begun to strengthen them, for when the king took them back, the Earl of Essex was allowed twenty marks that he had paid to De Burgh for fortifying them.[[cite:cb06-clark-skenfrith]] On 16 December 1205 the king handed them instead to William de Breos.[[cite:cb03-lloyd-1201]] Coxe copied the price from the old records: William gave eight hundred marks, three horses for the great saddle, ten greyhounds and more, to have the castles of Grosmont, Skenfrith and Llantilio, ‘which were of his inheritance’, and he held them of the king for the service of two knights.[[cite:cb06-coxe-three]]",
        "The Breos family soon fell from royal favour, and the three castles changed hands again. Clark found that John of Monmouth, a powerful baron of the district, had a claim which the king admitted. Yet in 1219 Hubert de Burgh was ordered to take the three castles, forfeited because William de Breos had turned against the king. Reginald de Breos, William’s heir, objected in the king’s court, but by 1220 Hubert held them.[[cite:cb06-clark-skenfrith]]",
        "## Hubert de Burgh Builds in Stone",
        "The castle we see today is Hubert’s. Cadw dates it between 1219 and 1232.[[cite:cb06-cadw-sam-skenfrith]] By then Hubert was justiciar, the king’s chief minister, and Lloyd wrote that he had been a Welsh marcher lord through his three castles of Grosmont, Skenfrith and White Castle since the beginning of Henry III’s reign. In 1223 he added the castle and honour of Montgomery.[[cite:mg-lloyd-hubert]] The records show the castle busy in those years. In 1223 the king sent a messenger to Skenfrith, and the sheriff of Hereford was told to send two thousand quarrels, the heads of crossbow bolts, to Hubert there.[[cite:cb06-clark-skenfrith]]",
        "Hubert built on a grand plan. His men raised a roughly rectangular platform of earth and set high curtain walls around it, with round towers boldly jutting out at the corners. In the middle stood a round keep, and against the inner face of the walls ran ranges of timber-framed buildings. The whole was ringed by a broad wet moat, lined with stone and fed by the river.[[cite:cb06-cadw-sam-skenfrith]] Clark measured the court as a lopsided four-sided figure, its north and south sides about 74 and 71 yards long, and the ground inside the walls six to ten feet higher than the ground outside, raised by hand.[[cite:cb06-clark-skenfrith]]",
        "## The Round Keep",
        "The keep is the heart of Skenfrith. Clark found it a cylinder 36 feet across, with walls seven feet thick, standing about forty feet high. Its lower part slopes outwards, below a bold half-round band of stone ten feet up, so that at its foot the wall is ten feet thick.[[cite:cb06-clark-skenfrith]] Cadw counts it among a group of round towers across the southern March that share the same marks: an entrance on the first floor, a high sloping base and a string course, as at Tretower and Bronllys, and a projecting stair turret, as at Longtown and Caldicot.[[cite:cb06-cadw-sam-skenfrith]]",
        "The way in was on the first floor, through a round-headed door on the west, reached by steps or a ladder. The doorway at ground level today was cut later. Below lay a dark store-room, 22 feet across, reached only by a ladder through the floor.[[cite:cb06-clark-skenfrith,cb06-cadw-sam-skenfrith]] A round turret on the side of the keep held a winding stair to the upper floor and the battlements.[[cite:cb06-cadw-sam-skenfrith]]",
        "These were not bare rooms. Both upper floors had fireplaces with projecting hoods. The first floor was probably a reception room or private hall, and the top floor a fine chamber with its own latrine and an oriel window looking east over the river.[[cite:cb06-cadw-sam-skenfrith]] A row of square holes at the top of the wall shows where a timber gallery once jutted out, from which defenders could drop missiles on anyone at the foot of the tower.[[cite:cb06-cadw-sam-skenfrith]] Clark argued that the roof must have let the men on the battlements fight from above, which was the only way such a tower could be defended.[[cite:cb06-clark-skenfrith]]",
        "## Walls, Towers and the River Gate",
        "The curtain walls are eight feet thick and thirty to forty feet high. Each of the four corner towers was round, with walls eight feet thick, three arrow loops and timber floors, and their bases flare outwards like the keep’s.[[cite:cb06-clark-skenfrith,cb06-cadw-sam-skenfrith]] The walls have no windows to the outside, but they keep most of their wall-walks, and the holes for the beams of a timber hoarding, a covered fighting gallery that hung over the outer face.[[cite:cb06-cadw-sam-skenfrith]]",
        "There was no great gatehouse. The main entrance was a simple archway set high above the base of the curtain wall, and most of it has gone.[[cite:cb06-cadw-sam-skenfrith]] Clark thought it was a plain doorway in the wall, like the lesser gate at White Castle, and that a raised causeway led from it straight across the court to the keep.[[cite:cb06-clark-skenfrith]] On the river side a smaller gate led down to the bank. Clark believed boats could come right up to it, as at Caerphilly, and the mill leat and the Monnow together guarded the whole north side.[[cite:cb06-clark-skenfrith,cb06-cadw-sam-skenfrith]]",
        "Inside, the people of the castle lived in timber ranges built against the walls. Digging has uncovered their stone footings and the remains of an oven in the north-east corner of the court. Late in the 13th century or early in the 14th, the north-western range was rebuilt in stone, and its basement still keeps windows with iron bars and the hinges of their shutters. At the same time a solid half-round tower was added halfway along the western wall.[[cite:cb06-cadw-sam-skenfrith]]",
        "-> place-tretower.html | Tretower, with a round keep of the same family",
        "## War with the King, and Llywelyn Fawr",
        "Hubert’s power did not last. In 1232, wrote Lloyd, ‘the great edifice of the justiciar’s power came toppling down’. His Welsh lands passed to Peter of Rivaux, and on 28 September that year the constable of the three castles in Upper Gwent was told to obey the new master.[[cite:cb06-lloyd-1232]] Coxe recorded that Hubert was imprisoned and almost starved, and did not win back his freedom until he had given up the three castles to the crown.[[cite:cb06-coxe-three]]",
        "The next year the border went to war. Richard Marshal, Earl of Pembroke, ‘a gallant and high-minded knight’ in Lloyd’s words, was driven into revolt against the king’s foreign advisers, and in October 1233 Llywelyn ab Iorwerth, Llywelyn Fawr, took his side.[[cite:b3g-lloyd-1233]] Hubert himself was carried off to Chepstow by the Marshal’s friends at the end of October.[[cite:cb06-lloyd-1232]] Henry III came to Grosmont, five miles up the valley, and camped by the castle from 11 to 13 November. There, at dawn, the Marshal’s men fell on the king’s camp, caught the soldiers asleep in their trenches, and carried off five hundred horses, wagons, baggage, food and much treasure. The king was forced to withdraw.[[cite:b3g-lloyd-1233,cb06-coxe-grosmont]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, prince of Gwynedd",
        "-> place-grosmont-castle.html | Grosmont Castle, the third of the Three Castles",
        "## The Lord Edward and the House of Lancaster",
        "In 1254 Henry III gave his son, the Lord Edward, the crown lands in Wales, and among them, Lloyd wrote, were ‘the three castles of the famous trilateral of Upper Gwent, Grosmont, Skenfrith, and White Castle’.[[cite:cb06-lloyd-1254]] In 1267 the king granted the three castles to his younger son Edmund Crouchback, Earl of Lancaster. From then on they followed the fortunes of the house of Lancaster, passed to John of Gaunt, and became part of the duchy of Lancaster, which still owned them in Coxe’s day.[[cite:cb06-coxe-three,cb06-coxe-skenfrith]]",
        "When the princes of Wales fell, Skenfrith’s work as a fortress was done. Clark thought the three castles were probably left to fall into ruin after Edward I settled Wales.[[cite:cb06-clark-skenfrith]] Cadw’s report adds that the castles of the triangle were little altered in the later Middle Ages, and so they still show the new ideas of a great builder of the early 13th century.[[cite:cb06-cadw-sam-skenfrith]] In the rising of Owain Glyndŵr the fighting came close again, for Grosmont was besieged in the 15th century.[[cite:mm-cadw-grosmont]]",
        "-> battle-grosmont.html | The fight at Grosmont, 1405",
        "## What the Travellers Saw",
        "John Leland, who toured for Henry VIII, wrote: ‘The castle of Skenfrith standeth five miles above Monmouth towne, on Mone river, on the very ripe of it … the river did goe about the castle dike. Much of the utterwarde of this castle yet standeth: the site of it somewhat lowe. There is a stone bridge over Mone a little above the castle. Hubert de Burgh earl of Kent was lord of Skenfrith.’[[cite:cb06-coxe-skenfrith]] Thomas Churchyard, in his Worthines of Wales of 1587, put the three castles into verse: ‘Grosmont is one, on hill it builded was; Skenfrith the next, in valley it is found.’[[cite:cb06-clark-skenfrith]]",
        "By the reign of James I the castle was a ruin, and a jury called it ‘ruinous and decayed time out of the memory of man’.[[cite:cb06-coxe-skenfrith,cb06-clark-skenfrith]] When Coxe came, the court was a kitchen garden. He found five round towers on the walls and, near the centre, the tall round keep, which he called by the old antiquaries’ name, a ‘Juliet’. He thought the ruins looked best from the bridge of two arches over the Monnow, with the keep rising above the broken walls.[[cite:cb06-coxe-skenfrith]]",
        "## The Church and the Village",
        "A few yards west of the castle stands the parish church of Skenfrith. Inside, in the north aisle, is the tomb of John Morgan, who died on 2 September 1557, and Anne his wife, who died on 4 January 1564, their figures carved on a flat stone with their coats of arms around them.[[cite:cb06-coxe-skenfrith,cb06-clark-skenfrith]] Cadw sees the castle, the church and the village as one group. The village was once a borough, and the castle’s great outer enclosure may have reached west to take in the church and the first houses of the village.[[cite:cb06-cadw-sam-skenfrith]]",
        "## Skenfrith Today",
        "Skenfrith is in the care of Cadw and open to all. Its well-kept walls still ring the round keep, which stands on its earthen mound as the last place of defence if the court were ever taken.[[cite:cb06-cadw-skenfrith-visit]] Part of the site is still flooded by the river from time to time, as it was when the moat was full.[[cite:cb06-cadw-skenfrith-visit]] The ground is low and wet, and Cadw expects it to hold waterlogged layers, wood and other finds that could tell much more about life in the castle.[[cite:cb06-cadw-sam-skenfrith]] Walk on the bank of the Monnow, look up at the keep, and the valley that Hubert de Burgh fortified, and the lords of Gwaithfoed’s line held before him, is still there to see.",
        "## More to Read",
        "-> place-white-castle.html | White Castle",
        "-> place-monmouth-castle.html | Monmouth Castle, six miles down the Monnow",
        "-> place-rhaglan.html | Raglan Castle",
    ],
    cy=[
        "Saif Castell Ynysgynwraidd yn isel yn nyffryn gwyrdd afon Mynwy, mor agos at yr afon fel bod dŵr y llif yn dal i redeg yn erbyn ei fur dwyreiniol. Cyfyd ei orthwr crwn o ganol cwrt pedairochrog, a llenfuriau a thyrau crwn o hen dywodfaen coch o’i amgylch. Gyda’r Grysmwnt a’r Castell Gwyn ffurfiai un o grwpiau enwocaf cestyll Cymru, Tri Chastell Gwent, a ddaliai dir y ffin rhwng Gwy a’r Mynydd Du.[[cite:cb06-cadw-skenfrith-visit,cb06-clark-skenfrith]] Ynysgynwraidd yw ei enw Cymraeg, ac olrheiniodd J. E. Lloyd yr enw Saesneg Skenfrith yn ôl i’r Gymraeg ‘ynys gynwreid’.[[cite:cb03-lloyd-1201]]",
        "|| Saif | Ar lan afon Mynwy, tua chwe milltir uwchlaw Trefynwy[[cite:cb06-clark-skenfrith]]",
        "|| Codwyd | Y castell presennol gan Hubert de Burgh, rhwng 1219 a 1232[[cite:cb06-cadw-sam-skenfrith]]",
        "|| Cynllun | Cwrt pedairochrog wedi’i godi, â thyrau crwn yn y corneli a gorthwr crwn yn y canol[[cite:cb06-cadw-sam-skenfrith]]",
        "|| Grŵp | Un o Dri Chastell Gwent, gyda’r Grysmwnt a’r Castell Gwyn[[cite:b3h-lloyd-3castles]]",
        "|| Gwarchodir | Heneb gofrestredig MM088, yng ngofal Cadw[[cite:cb06-cadw-sam-skenfrith]]",
        "## Castell yn y dyffryn",
        "Ar greigiau a phennau bryniau y codwyd y rhan fwyaf o gestyll y Mers. Mae Ynysgynwraidd yn wahanol. Ysgrifennodd yr hynafiaethydd G. T. Clark, a’i mesurodd yn yr 1880au, mai yn ei dir isel a chorsiog roedd ei gryfder: llifai afon Mynwy o fewn ychydig droedfeddi i’r muriau a gorlifo i’w ffosydd llydan. Saif lle mae sawl dyffryn yn cwrdd, bum milltir islaw’r Grysmwnt a chwech uwchlaw Trefynwy, a ffurfiai gornel dde-ddwyreiniol triongl Sir Fynwy, gyda’r Grysmwnt a’r Castell Gwyn yn y ddwy gornel arall.[[cite:cb06-clark-skenfrith]] Dywed Cadw ei fod yn sefyll ar lan yr afon uwchben un o’r prif ffyrdd rhwng Cymru a Lloegr.[[cite:cb06-cadw-skenfrith-visit]]",
        "Roedd yr afon yn ffos ac yn ffordd. Mae adroddiad Cadw ar yr heneb yn adrodd sut y rhoddai afon Mynwy amddiffynfeydd dŵr i’r castell a ffordd i ddod â nwyddau ar ddŵr, a sut y daeth cloddio o hyd i glostir allanol mawr i’r gogledd, â glanfa o gerrig ar lan yr afon.[[cite:cb06-cadw-sam-skenfrith]] Bu’r lle’n anodd ei gyrraedd dros dir erioed. Pan farchogodd William Coxe yno tua 1800, ysgrifennodd mai anaml y deuai teithwyr, gan fod y lôn yn gul, yn serth ac yn garegog. Cafodd y castell mewn llecyn tawel ymhlith y bryniau, ‘ar lan afon Mynwy loyw a murmurol’.[[cite:cb06-coxe-skenfrith]]",
        "Am ei fod mor ddiarffordd, credai Clark, ychydig a ddioddefodd Ynysgynwraidd gan ailadeiladu diweddarach ac ychydig gan ryfel. Amser, meddai, a wnaeth y rhan fwyaf o’r difrod, ac yn ei ddydd ef roedd y muriau ynghudd dan fantell gyfoethog o eiddew.[[cite:cb06-clark-skenfrith]]",
        "## Arglwyddi cyn y Normaniaid",
        "Cofiai achau Cymreig pwy a ddaliai’r dyffryn hwn cyn i’r codwyr cestyll ddod. Enwodd Coxe, gan ddilyn yr awdur hŷn Enderbie, Bach fab Cadifor ap Gwaithfoed yn arglwydd Ynysgynwraidd, a dywedodd i un o’r arglwyddi Normanaidd ei gymryd oddi arno. Yn ôl Coxe roedd Gwaithfoed, a fu farw yn 1057, yn rheoli yng Ngheredigion trwy hawl ei fam, a’i feibion oedd hynafiaid llawer o deuluoedd yr ardal.[[cite:cb06-coxe-skenfrith]] Adroddodd Clark yr un stori. Galwodd Gwaithfoed yn hynafiad tybiedig sawl teulu yn Sir Fynwy a dwyrain Morgannwg, a chredai efallai i’w deulu ennill y tir yn ymgyrch fuddugol Caradog ap Gruffudd yn 1065.[[cite:cb06-clark-skenfrith]]",
        "Credai’r ddau fod twmpath y castell yn hŷn na’r Normaniaid. Barnai Coxe o ffurf syml y muriau mai Ynysgynwraidd oedd castell hynaf Sir Fynwy, a chredai Clark ei fod yn un o’r cadarnleoedd a godwyd yn oes y Mersiaid.[[cite:cb06-coxe-skenfrith,cb06-clark-skenfrith]] Adroddodd cloddio diweddarach stori wahanol. Dywed adroddiad Cadw i’r twmpath isel dan y gorthwr gael ei ffurfio dros sail y tŵr, ac nad olion mwnt cynharach mohono.[[cite:cb06-cadw-sam-skenfrith]]",
        "Pos o hyd yw’r castell Normanaidd cyntaf yma. Dywed Cadw efallai i gastell gael ei sefydlu mor gynnar â 1070 gan William Fitz Osbern, arglwydd Normanaidd y ffin, ond nad yw ei ffurf yn hysbys. Cafwyd cerrig cerfiedig Romanésg, crochenwaith a haenau o’r castell cynnar hwnnw dan yr un diweddarach.[[cite:cb06-cadw-sam-skenfrith,cb06-cadw-skenfrith-visit]]",
        "## Tri chastell y brenin",
        "O’r dechrau, ni safai Ynysgynwraidd ar ei ben ei hun. Ysgrifennodd Lloyd fod cestyll y Grysmwnt, y Castell Gwyn ac Ynysgynwraidd yn ffurfio triongl yng Ngwent Uwch Coed ac yn mynd gyda’i gilydd bron bob amser. Dan Harri II cestyll brenhinol oeddynt, a siryf Henffordd yn atebol amdanynt.[[cite:cb03-lloyd-1201]] Dengys Rhôl y Pib am flwyddyn gyntaf y Brenin John fod Ynysgynwraidd a’r Castell Gwyn yn nwylo’r brenin.[[cite:cb06-clark-skenfrith]]",
        "Ar 26 Gorffennaf 1201 rhoddodd John y tri chastell i Hubert de Burgh, un o’i weision mwyaf ffyddlon.[[cite:cb03-lloyd-1201]] Ymddengys i Hubert ddechrau eu cryfhau, oherwydd pan gymerodd y brenin hwy’n ôl, caniatawyd i Iarll Essex ugain marc a dalasai i De Burgh am eu cadarnhau.[[cite:cb06-clark-skenfrith]] Ar 16 Rhagfyr 1205 rhoddodd y brenin hwy yn hytrach i William de Breos.[[cite:cb03-lloyd-1201]] Copïodd Coxe y pris o’r hen gofnodion: rhoddodd William wyth gant o farciau, tri cheffyl i’r cyfrwy mawr, deg milgi a rhagor, i gael cestyll y Grysmwnt, Ynysgynwraidd a Llandeilo, ‘a oedd o’i etifeddiaeth’, a’u dal o’r brenin am wasanaeth dau farchog.[[cite:cb06-coxe-three]]",
        "Cyn hir collodd teulu Breos ffafr y brenin, a newidiodd y tri chastell ddwylo eto. Canfu Clark fod gan John o Drefynwy, barwn grymus yn yr ardal, hawl a gydnabu’r brenin. Ac eto yn 1219 gorchmynnwyd i Hubert de Burgh gymryd y tri chastell, a fforffedwyd am i William de Breos droi yn erbyn y brenin. Gwrthwynebodd Reginald de Breos, etifedd William, yn llys y brenin, ond erbyn 1220 Hubert a’u daliai.[[cite:cb06-clark-skenfrith]]",
        "## Hubert de Burgh yn codi mewn carreg",
        "Castell Hubert yw’r castell a welwn heddiw. Mae Cadw yn ei ddyddio rhwng 1219 a 1232.[[cite:cb06-cadw-sam-skenfrith]] Erbyn hynny Hubert oedd yr ustus, prif weinidog y brenin, ac ysgrifennodd Lloyd ei fod yn arglwydd yn y Mers drwy ei dri chastell, y Grysmwnt, Ynysgynwraidd a’r Castell Gwyn, er dechrau teyrnasiad Harri III. Yn 1223 ychwanegodd gastell ac anrhydedd Trefaldwyn.[[cite:mg-lloyd-hubert]] Dengys y cofnodion fod y castell yn brysur yn y blynyddoedd hynny. Yn 1223 anfonodd y brenin negesydd i Ynysgynwraidd, a gorchmynnwyd i siryf Henffordd anfon dwy fil o folltau bwa croes at Hubert yno.[[cite:cb06-clark-skenfrith]]",
        "Adeiladodd Hubert ar gynllun mawreddog. Cododd ei ddynion lwyfan o bridd tua phetryal a gosod llenfuriau uchel o’i amgylch, a thyrau crwn yn ymwthio’n eofn yn y corneli. Yn y canol safai gorthwr crwn, ac yn erbyn wyneb mewnol y muriau rhedai rhesi o adeiladau ffrâm bren. Amgylchynid y cyfan gan ffos ddŵr lydan, wedi’i leinio â cherrig a’i bwydo gan yr afon.[[cite:cb06-cadw-sam-skenfrith]] Mesurodd Clark y cwrt yn ffurf bedairochrog anghymesur, ei ochrau gogleddol a deheuol tua 74 a 71 llath o hyd, a’r tir y tu mewn i’r muriau chwech i ddeg troedfedd yn uwch na’r tir y tu allan, wedi’i godi â llaw.[[cite:cb06-clark-skenfrith]]",
        "## Y gorthwr crwn",
        "Y gorthwr yw calon Ynysgynwraidd. Cafodd Clark ei fod yn silindr 36 troedfedd ar draws, â muriau saith troedfedd o drwch, tua deugain troedfedd o uchder. Mae ei ran isaf yn goleddu tuag allan, islaw cordyn eofn hanner crwn o garreg ddeg troedfedd i fyny, fel bod y mur yn ddeg troedfedd o drwch wrth ei droed.[[cite:cb06-clark-skenfrith]] Mae Cadw yn ei gyfrif ymhlith grŵp o dyrau crwn ar draws de’r Mers sy’n rhannu’r un nodau: mynedfa ar y llawr cyntaf, sail uchel goleddol a chordyn, fel yn Nhretŵr a Bronllys, a thwred grisiau ymwthiol, fel yn Longtown a Chil-y-coed.[[cite:cb06-cadw-sam-skenfrith]]",
        "Ar y llawr cyntaf roedd y ffordd i mewn, trwy ddrws bwa crwn ar y gorllewin, a grisiau neu ysgol ato. Torrwyd y drws ar lefel y ddaear heddiw yn ddiweddarach. Islaw roedd storfa dywyll, 22 troedfedd ar draws, nad oedd modd mynd iddi ond ar ysgol drwy’r llawr.[[cite:cb06-clark-skenfrith,cb06-cadw-sam-skenfrith]] Daliai twred crwn ar ochr y gorthwr risiau tro i’r llawr uchaf a’r bylchfuriau.[[cite:cb06-cadw-sam-skenfrith]]",
        "Nid ystafelloedd moel mo’r rhain. Roedd lle tân â chwfl ymwthiol ar y ddau lawr uchaf. Ystafell groeso neu neuadd breifat oedd y llawr cyntaf yn ôl pob tebyg, a’r llawr uchaf yn siambr gain â’i geudy ei hun a ffenestr oriel yn edrych tua’r dwyrain dros yr afon.[[cite:cb06-cadw-sam-skenfrith]] Dengys rhes o dyllau sgwâr ar ben y mur lle’r ymwthiai oriel bren gynt, a gallai’r amddiffynwyr ollwng pethau ohoni ar unrhyw un wrth droed y tŵr.[[cite:cb06-cadw-sam-skenfrith]] Dadleuai Clark fod rhaid i’r to adael i’r dynion ar y bylchfuriau ymladd oddi uchod, sef yr unig ffordd i amddiffyn tŵr o’r fath.[[cite:cb06-clark-skenfrith]]",
        "## Muriau, tyrau a phorth yr afon",
        "Mae’r llenfuriau’n wyth troedfedd o drwch a deg ar hugain i ddeugain troedfedd o uchder. Roedd pob un o’r pedwar tŵr cornel yn grwn, â muriau wyth troedfedd o drwch, tair agen saethu a lloriau pren, a’u sylfeini’n lledu tuag allan fel rhai’r gorthwr.[[cite:cb06-clark-skenfrith,cb06-cadw-sam-skenfrith]] Nid oes ffenestri tuag allan yn y muriau, ond cadwant y rhan fwyaf o’u rhodfeydd, a’r tyllau i drawstiau hordd bren, oriel ymladd dan do a grogai dros yr wyneb allanol.[[cite:cb06-cadw-sam-skenfrith]]",
        "Nid oedd porthdy mawr. Bwa syml yn uchel uwchlaw sail y llenfur oedd y brif fynedfa, ac mae’r rhan fwyaf ohoni wedi mynd.[[cite:cb06-cadw-sam-skenfrith]] Credai Clark mai drws plaen yn y mur ydoedd, fel porth lleiaf y Castell Gwyn, a bod sarn wedi’i chodi yn arwain ohono’n syth ar draws y cwrt at y gorthwr.[[cite:cb06-clark-skenfrith]] Ar ochr yr afon arweiniai porth llai i lawr at y lan. Credai Clark y gallai cychod ddod reit ato, fel yng Nghaerffili, a gwarchodai ffrwd y felin ac afon Mynwy gyda’i gilydd yr holl ochr ogleddol.[[cite:cb06-clark-skenfrith,cb06-cadw-sam-skenfrith]]",
        "Y tu mewn, trigai pobl y castell mewn rhesi pren a godwyd yn erbyn y muriau. Mae cloddio wedi dadorchuddio eu sylfeini carreg ac olion ffwrn yng nghornel ogledd-ddwyreiniol y cwrt. Ddiwedd y 13eg ganrif neu ddechrau’r 14eg, ailgodwyd y rhes ogledd-orllewinol mewn carreg, ac mae ei hislawr yn dal i gadw ffenestri â barrau haearn a cholfachau eu caeadau. Yr un pryd ychwanegwyd tŵr hanner crwn solet hanner ffordd ar hyd y mur gorllewinol.[[cite:cb06-cadw-sam-skenfrith]]",
        "-> place-tretower.html | Tretŵr, â gorthwr crwn o’r un teulu",
        "## Rhyfel â’r brenin, a Llywelyn Fawr",
        "Ni pharhaodd grym Hubert. Yn 1232, ysgrifennodd Lloyd, ‘daeth adeilad mawr grym yr ustus i lawr’. Aeth ei diroedd yng Nghymru i Peter o Rivaux, ac ar 28 Medi y flwyddyn honno dywedwyd wrth gwnstabl y tri chastell yng Ngwent Uwch Coed am ufuddhau i’r meistr newydd.[[cite:cb06-lloyd-1232]] Cofnododd Coxe i Hubert gael ei garcharu a bron ei newynu, ac na chafodd ei ryddid yn ôl nes iddo ildio’r tri chastell i’r Goron.[[cite:cb06-coxe-three]]",
        "Y flwyddyn wedyn aeth y ffin i ryfel. Gyrrwyd Richard Marshal, Iarll Penfro, ‘marchog dewr ac uchelfrydig’ yng ngeiriau Lloyd, i wrthryfel yn erbyn cynghorwyr estron y brenin, ac yn Hydref 1233 ochrodd Llywelyn ab Iorwerth, Llywelyn Fawr, ag ef.[[cite:b3g-lloyd-1233]] Cludwyd Hubert ei hun i Gas-gwent gan gyfeillion y Marshal ddiwedd Hydref.[[cite:cb06-lloyd-1232]] Daeth Harri III i’r Grysmwnt, bum milltir i fyny’r dyffryn, a gwersylla wrth y castell o 11 hyd 13 Tachwedd. Yno, ar doriad gwawr, syrthiodd gwŷr y Marshal ar wersyll y brenin, dal y milwyr yn cysgu yn eu ffosydd, a chipio pum cant o geffylau, wagenni, pac, bwyd a llawer o drysor. Bu raid i’r brenin encilio.[[cite:b3g-lloyd-1233,cb06-coxe-grosmont]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, tywysog Gwynedd",
        "-> place-grosmont-castle.html | Castell y Grysmwnt, y trydydd o’r Tri Chastell",
        "## Yr Arglwydd Edward a thŷ Lancaster",
        "Yn 1254 rhoddodd Harri III i’w fab, yr Arglwydd Edward, diroedd y Goron yng Nghymru, ac yn eu plith, ysgrifennodd Lloyd, roedd ‘tri chastell triongl enwog Gwent Uwch Coed, y Grysmwnt, Ynysgynwraidd a’r Castell Gwyn’.[[cite:cb06-lloyd-1254]] Yn 1267 rhoddodd y brenin y tri chastell i’w fab iau Edmwnd Crouchback, Iarll Lancaster. O hynny ymlaen dilynasant ffawd tŷ Lancaster, aethant i John o Gaunt, a dod yn rhan o ddugiaeth Lancaster, a’u piau o hyd yn nyddiau Coxe.[[cite:cb06-coxe-three,cb06-coxe-skenfrith]]",
        "Pan gwympodd tywysogion Cymru, daeth gwaith Ynysgynwraidd fel caer i ben. Credai Clark i’r tri chastell gael eu gadael i adfeilio yn ôl pob tebyg wedi i Edward I osod trefn ar Gymru.[[cite:cb06-clark-skenfrith]] Ychwanega adroddiad Cadw mai ychydig o newid a fu ar gestyll y triongl yn yr Oesoedd Canol diweddar, ac felly maent yn dal i ddangos syniadau newydd un o adeiladwyr mawr dechrau’r 13eg ganrif.[[cite:cb06-cadw-sam-skenfrith]] Yng ngwrthryfel Owain Glyndŵr daeth yr ymladd yn agos eto, oherwydd gosodwyd gwarchae ar y Grysmwnt yn y 15fed ganrif.[[cite:mm-cadw-grosmont]]",
        "-> battle-grosmont.html | Yr ymladd yn y Grysmwnt, 1405",
        "## Yr hyn a welodd y teithwyr",
        "Ysgrifennodd John Leland, a deithiodd dros Harri VIII, fod castell Ynysgynwraidd bum milltir uwchlaw Trefynwy, ar lan afon Mynwy, a’r afon yn mynd o amgylch ffos y castell gynt; roedd llawer o’r ward allanol yn sefyll o hyd, a’r safle braidd yn isel; roedd pont gerrig dros Fynwy ychydig uwchlaw’r castell; a Hubert de Burgh iarll Caint oedd arglwydd Ynysgynwraidd.[[cite:cb06-coxe-skenfrith]] Rhoddodd Thomas Churchyard, yn ei Worthines of Wales yn 1587, y tri chastell ar gân: ‘Grosmont is one, on hill it builded was; Skenfrith the next, in valley it is found.’[[cite:cb06-clark-skenfrith]]",
        "Erbyn teyrnasiad Iago I adfail oedd y castell, a galwodd rheithgor ef yn ‘adfeiliedig a dadfeiliedig er cyn cof dyn’.[[cite:cb06-coxe-skenfrith,cb06-clark-skenfrith]] Pan ddaeth Coxe, gardd lysiau oedd y cwrt. Cafodd bum tŵr crwn ar y muriau ac, yn agos i’r canol, y gorthwr crwn tal, a alwodd wrth enw’r hen hynafiaethwyr, ‘Juliet’. Credai mai o’r bont ddau fwa dros afon Mynwy yr edrychai’r adfeilion orau, a’r gorthwr yn codi uwchlaw’r muriau drylliedig.[[cite:cb06-coxe-skenfrith]]",
        "## Yr eglwys a’r pentref",
        "Ychydig lathenni i’r gorllewin o’r castell saif eglwys plwyf Ynysgynwraidd. Y tu mewn, yn yr eil ogleddol, mae beddrod John Morgan, a fu farw ar 2 Medi 1557, ac Anne ei wraig, a fu farw ar 4 Ionawr 1564, a’u delwau wedi’u cerfio ar garreg wastad a’u harfbeisiau o’u cwmpas.[[cite:cb06-coxe-skenfrith,cb06-clark-skenfrith]] Gwêl Cadw y castell, yr eglwys a’r pentref yn un grŵp. Bu’r pentref yn fwrdeistref unwaith, ac efallai fod clostir allanol mawr y castell yn ymestyn tua’r gorllewin i gynnwys yr eglwys a thai cyntaf y pentref.[[cite:cb06-cadw-sam-skenfrith]]",
        "## Ynysgynwraidd heddiw",
        "Mae Ynysgynwraidd yng ngofal Cadw ac yn agored i bawb. Mae ei furiau trefnus yn dal i amgylchynu’r gorthwr crwn, sy’n sefyll ar ei dwmpath pridd yn fan amddiffyn olaf pe cipid y cwrt.[[cite:cb06-cadw-skenfrith-visit]] Mae’r afon yn dal i orlifo rhan o’r safle o bryd i’w gilydd, fel pan oedd y ffos yn llawn.[[cite:cb06-cadw-skenfrith-visit]] Mae’r tir yn isel ac yn wlyb, a disgwylia Cadw iddo gadw haenau dan ddŵr, pren a darganfyddiadau eraill a allai ddweud llawer mwy am fywyd y castell.[[cite:cb06-cadw-sam-skenfrith]] Cerddwch ar lan afon Mynwy, edrychwch i fyny ar y gorthwr, ac mae’r dyffryn a gaerogodd Hubert de Burgh, ac a ddaliodd arglwyddi o linach Gwaithfoed o’i flaen, yno i’w weld o hyd.",
        "## Rhagor i’w ddarllen",
        "-> place-white-castle.html | Y Castell Gwyn",
        "-> place-monmouth-castle.html | Castell Trefynwy, chwe milltir i lawr afon Mynwy",
        "-> place-rhaglan.html | Castell Rhaglan",
    ])


LONG["white-castle"] = dict(
    en=[
        "White Castle crowns a lonely hill in the farmland of northern Monmouthshire, between Abergavenny and Monmouth. Behind a deep moat still full of water rise six round towers and a mighty gatehouse, and beyond the moat lies an outer ward as big as a football pitch. Cadw calls it the best preserved and most imposing of the Three Castles of Gwent, with Grosmont and Skenfrith.[[cite:cb06-cadw-white-visit]] It was the first castle in Wales of the Lord Edward, later Edward I, and yet in all its long life no enemy is known ever to have attacked it.[[cite:cb06-cadw-sam-white]]",
        "|| Stands | A mile and a half north of Llantilio Crossenny[[cite:cb06-coxe-three]]",
        "|| Old names | Llantilio, Castell Gwyn, Blancchastel, Album Castrum[[cite:cb06-coxe-three,cb06-lloyd-1232]]",
        "|| Built | Earth and timber after the Norman conquest; stone from the 12th century; remade for the Lord Edward after 1254[[cite:cb06-cadw-sam-white,cb06-cadw-white-visit]]",
        "|| Group | One of the Three Castles of Gwent, with Grosmont and Skenfrith[[cite:b3h-lloyd-3castles]]",
        "|| Protected | Scheduled monument MM006, in the care of Cadw[[cite:cb06-cadw-sam-white]]",
        "## Teilo’s Hill",
        "The hill on which White Castle stands was known to Welsh history long before any castle. The Lives of the British Saints records that in about AD 577, after the battle of Deorham, the Saxons crossed the Wye and marched along the old Roman road towards Abergavenny. Iddon son of Ynyr, king of Gwent, blocked their way where Llantilio Crossenny stands today.[[cite:b3a-lbs-teilo]] Teilo, the great saint of south Wales, went with the king to bless his army, and with his clergy watched the battle from the little hill where White Castle now stands. Iddon beat the enemy and took much spoil, and in thanks he gave the saint land about the mount, where Teilo built a church.[[cite:b3a-lbs-teilo]] It was a hard time for the Britons. The same book explains that the defeat at Deorham had cut off the Britons of Wales from their kin in Devon and Cornwall, and left the valleys of the Severn, the Wye and the Usk open to attack. Iddon’s victory below this hill kept Gwent free.[[cite:b3a-lbs-teilo]]",
        "The church still gives the parish its name. Coxe explained Llantilio Crossenny as the church of St Teilo by the cross where two roads met.[[cite:cb06-coxe-llantilio]] Its tall spire, covered with wooden shingles, can be seen from all the country round. About twelve years before Coxe wrote, lightning struck it in the night, and it was a man living near White Castle who first saw the flames and ran down to wake the household at Llantilio, so that the fire was put out.[[cite:cb06-coxe-llantilio]] Lloyd noted that the castle itself was long called Llantilio, after the parish in which it stands.[[cite:cb03-lloyd-1201]]",
        "-> person-teilo.html | Teilo, saint of Llandeilo",
        "## Why White?",
        "Old records call the castle Whyt Castle, Castell Blaunch or Blanch, and in Latin Album Castrum, all meaning the White Castle.[[cite:cb06-coxe-three]] There are two ways of explaining the name. Coxe and Clark both give the Welsh account: that it was named after Gwyn ap Gwaithfoed, who held it when the Normans came, so that Castell Gwyn, Gwyn’s castle, became the White Castle, since gwyn means white in Cymraeg.[[cite:cb06-coxe-three,cb06-clark-white]] Clark adds that Gwyn was a brother of Bach, the lord of Skenfrith.[[cite:cb06-clark-white]] Cadw suggests that the medieval name may come from the white rendering that once covered its stone walls.[[cite:cb06-cadw-white-visit]]",
        "-> place-skenfrith-castle.html | Skenfrith Castle, held by Gwyn’s brother Bach",
        "## The First Castle",
        "The first castle on the hill was built of earth and timber. Cadw thinks it was raised soon after the Norman conquest by William Fitz Osbern, to stamp his lordship on the land. The great mound under the stone castle, the deep moat around it and the crescent-shaped earthwork to the south may all belong to that first castle.[[cite:cb06-cadw-sam-white]] Clark marvelled at the size of these earthworks. They were, he said, of no ordinary kind, and the Normans had made them bigger than usual because the position was so important.[[cite:cb06-clark-white]] He also weighed when the stone walls were built. The masonry, he thought, belonged to the age of King John or of Henry III, about the same time as Skenfrith or a little later, and he was sure the earthworks were made to suit a castle of stone, not a timber hall. The writers of his century did not always agree, and Coxe, looking at the same walls, had thought they might be older than the Normans.[[cite:cb06-clark-white,cb06-coxe-three]] The digging of later years has settled much of the argument, and its results follow here.",
        "Stone came in the 12th century. At the south-eastern end of the inner ward lie the very thick foundations of a small, squarish keep built in the first half of that century, which was at first surrounded by a fence of timber.[[cite:cb06-cadw-sam-white]] In the 1180s the timber was replaced by a stone curtain wall. It had no towers and was built in straight faces, and its entrance was at the southern end, beside the keep.[[cite:cb06-cadw-sam-white]] These were the years when the three castles were royal castles, and the sheriff of Hereford answered for them to Henry II.[[cite:cb03-lloyd-1201]]",
        "## Breos, De Burgh and the Crown",
        "White Castle shared the fortunes of Grosmont and Skenfrith. King John gave the three castles to Hubert de Burgh in 1201 and to William de Breos in 1205.[[cite:cb03-lloyd-1201]] Coxe writes that William de Breos held Castell Gwyn in Henry II’s reign, that on his banishment it was seized by the Welsh, and that his son Reginald won it back.[[cite:cb06-coxe-three]] From about 1219 Hubert de Burgh held it again, until his fall in 1232, when the constable of the three castles was told to obey Peter of Rivaux. The record of that order names the castle ‘Blancchastel’.[[cite:cb06-clark-skenfrith,cb06-lloyd-1232]]",
        "In 1233 the war of Richard Marshal and Llywelyn Fawr against the king swept through the March. Llywelyn besieged Grosmont, the king came to raise the siege, and at dawn on 11 November the Marshal’s men raided the royal camp beside Grosmont and drove the king away.[[cite:cb03-clark-grosmont,b3g-lloyd-1233]] White Castle, five miles to the south-west, was part of the same group, and Clark saw how the three together could make the retreat of any army that broke into Gwent almost impossible.[[cite:cb06-clark-white]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## The Lord Edward’s First Castle",
        "In 1254 Henry III gave his fifteen-year-old son Edward a great share of the crown lands in Wales, among them the three castles of the ‘famous trilateral of Upper Gwent’.[[cite:cb06-lloyd-1254]] White Castle became Edward’s first castle in Wales. Cadw sees the work done there as a forerunner of the mighty fortresses he later built in the north.[[cite:cb06-cadw-white-visit,cb06-cadw-sam-white]]",
        "It was a time of danger for the March. In 1255 Llywelyn ap Gruffudd became ruler of all Gwynedd above the Conwy, and within two years his armies were winning the Welsh of Gower, Kidwelly and Carnwyllion to his side.[[cite:cb06-lloyd-1254,cb06-lloyd-swansea-wars]] The prince of Wales was on the rise, and the border castles had to be made ready.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, prince of Wales",
        "Edward’s builders turned White Castle round. They pulled down the old keep and moved the main entrance to the north-western end, facing the outer ward. There they built a strong gatehouse between two round towers, with doors, a portcullis and a drawbridge. Round towers were added at the angles of the curtain wall, and the outer ward, which may already have had a timber fence and ditch, was walled in stone with towers at its corners and a small gatehouse on the south-east.[[cite:cb06-cadw-sam-white]]",
        "## Walls and Towers",
        "Clark measured the inner ward as pear-shaped, fifty yards long and thirty-seven across. Its wall is ten feet thick at the foot, sloping in to seven feet, and stands about thirty feet high to the wall-walk.[[cite:cb06-clark-white]] The towers are tall and bold, and their outer halves run down the slope of the moat, which gives them a very broad base.[[cite:cb06-clark-white]] Coxe thought the most complete of them was at least sixty feet high.[[cite:cb06-coxe-three]]",
        "The great gate is hidden from all sides but the front by the two towers that jut out on either side of it. Its passage is ten feet wide. Clark found the groove of the portcullis on the outside of the gate, worked from a projecting gallery between the towers. In front of the gate the moat was nearly a hundred feet wide and thirty to forty feet deep, and as there were no stone piers to carry a bridge, he thought the roadway must have rested on timber trestles.[[cite:cb06-clark-white]] A lesser gate in the south wall, a plain opening about ten feet wide, was reached along a narrow path between the wall and the moat, watched by two loops and the south-east tower.[[cite:cb06-clark-white]]",
        "## A Castle Built for Soldiers",
        "Clark was struck by how plain the castle was. He found no hall, no chapel, no kitchen, no well and no carved stone of any kind, only the heaps where timber barracks had stood against the walls. He judged that it was built to hold a large body of soldiers, and that it was ‘not inferior in strength to any castle in the March’.[[cite:cb06-clark-white]]",
        "Later work has filled in the picture he could not see. Cadw’s report shows that there was a chapel after all: its chancel was on the second floor of the south-east tower, and its nave reached out into the inner ward. Timber buildings stood along the walls: the kitchen, with its round oven, on the west; the hall, buttery and pantry on the east; and to the south a well, a private apartment and a deep latrine pit. The soldiers probably lived in timber buildings in the outer ward, and their commander probably lodged in the north-west tower.[[cite:cb06-cadw-sam-white]]",
        "The outer ward was itself a fortress. Clark measured this great barbican at about 56 yards by 74. Its curtain wall was five feet thick and fifteen to eighteen feet high, with three drum towers and one angular tower, which held an oven and a great fireplace, the kitchen of the outer ward. Its gatehouse stood at the south-eastern corner.[[cite:cb06-clark-white]] To the south lay a second, smaller outwork of earth alone, shaped like a half-moon, a hundred yards long, with its own ditch. Beyond them both, a wide earthwork covered the whole east side. Clark thought it had been fenced with a palisade, so that the country people and their cattle could shelter there in time of war.[[cite:cb06-clark-white]]",
        "Coxe walked all round it in about 1800. He paced the moat at 286 yards round, from fourteen to eighteen feet deep and forty to seventy feet broad, and noted that the walls had no windows to the field, only narrow loops. The court was then pasture for horses and cows, which sheltered in the ruined towers, and as he crossed it he put up a hare.[[cite:cb06-coxe-three]]",
        "## Never Attacked",
        "Cadw’s report sums up the castle’s life in one line: its sole purpose was military, and as a deterrent it succeeded admirably, for it was never attacked.[[cite:cb06-cadw-sam-white]] After Edward I brought the wars in Wales to an end, White Castle carried on as a centre of government for the lordship, and by the 16th century it had fallen into ruin.[[cite:cb06-cadw-sam-white]] Clark noted that its decay was the work of time rather than of war, for its walls and towers were all still standing.[[cite:cb06-clark-white]]",
        "In 1267 Henry III granted the three castles to his son Edmund, Earl of Lancaster, and they passed down to John of Gaunt and the duchy of Lancaster.[[cite:cb06-coxe-three]] Leland, in Henry VIII’s time, wrote that the castle ‘standeth on a hill, and is drye moted; it is made almost of great slate stone, and is the greatest of the three’. Thomas Churchyard praised it in 1587 as ‘A statelie seate, a loftie princely place’.[[cite:cb06-coxe-three]] Under James I a jury called it ‘ruinous and in decay time out of mind’.[[cite:cb06-coxe-three]] In Coxe’s day the duchy leased the three castles to the Powell family of Llantilio, then to John Lewis and his son, and later to the Duke of Beaufort.[[cite:cb06-coxe-three]]",
        "## The Three Together",
        "White Castle was the western point of the triangle and the most exposed, five and a half miles from Skenfrith and five from Grosmont.[[cite:cb06-clark-white]] Unlike its two partners in the valley of the Monnow, it stands far from any river, at the top of a long, steep climb. Clark saw the three as one system: a Welsh army entering Gwent would find it hard to get past them, and once inside the line, almost impossible to get out again.[[cite:cb06-clark-white]] Cadw adds that the three castles together are key sites for understanding how the castle developed in the first half of the 13th century.[[cite:cb06-cadw-sam-skenfrith]]",
        "-> place-grosmont-castle.html | Grosmont Castle",
        "## White Castle Today",
        "Today White Castle is in the care of Cadw. A small bridge over a dry ditch leads into the grassy outer ward, and from there a second bridge crosses the water-filled moat into the inner ward.[[cite:cb06-cadw-white-visit]] The towers still stand to a great height, the gatehouse still frowns over the moat, and the hill still looks over the plain where, in the account of the saints, King Iddon won his battle and Teilo prayed.[[cite:cb06-cadw-white-visit,b3a-lbs-teilo]] Coxe, from the house at Llantilio, saw the hills ‘crowned by the majestic ruins of White Castle’, and so they are still.[[cite:cb06-coxe-llantilio]]",
        "## More to Read",
        "-> place-monmouth-castle.html | Monmouth Castle",
        "-> place-rhaglan.html | Raglan Castle",
        "-> place-tretower.html | Tretower",
    ],
    cy=[
        "Mae’r Castell Gwyn yn coroni bryn unig yn nhir fferm gogledd Sir Fynwy, rhwng y Fenni a Threfynwy. Y tu ôl i ffos ddofn sy’n dal yn llawn dŵr cyfyd chwe thŵr crwn a phorthdy nerthol, a’r tu hwnt i’r ffos gorwedd ward allanol cymaint â chae pêl-droed. Geilw Cadw ef y gorau ei gyflwr a’r mwyaf mawreddog o Dri Chastell Gwent, gyda’r Grysmwnt ac Ynysgynwraidd.[[cite:cb06-cadw-white-visit]] Hwn oedd castell cyntaf yr Arglwydd Edward, Edward I wedyn, yng Nghymru, ac eto yn ei holl fywyd hir ni wyddys i unrhyw elyn ymosod arno erioed.[[cite:cb06-cadw-sam-white]]",
        "|| Saif | Filltir a hanner i’r gogledd o Landeilo Gresynni[[cite:cb06-coxe-three]]",
        "|| Hen enwau | Llandeilo, Castell Gwyn, Blancchastel, Album Castrum[[cite:cb06-coxe-three,cb06-lloyd-1232]]",
        "|| Codwyd | Pridd a phren wedi’r goncwest Normanaidd; carreg o’r 12fed ganrif; ailwampiwyd i’r Arglwydd Edward wedi 1254[[cite:cb06-cadw-sam-white,cb06-cadw-white-visit]]",
        "|| Grŵp | Un o Dri Chastell Gwent, gyda’r Grysmwnt ac Ynysgynwraidd[[cite:b3h-lloyd-3castles]]",
        "|| Gwarchodir | Heneb gofrestredig MM006, yng ngofal Cadw[[cite:cb06-cadw-sam-white]]",
        "## Bryn Teilo",
        "Roedd y bryn lle saif y Castell Gwyn yn hysbys i hanes Cymru ymhell cyn unrhyw gastell. Dywed Lives of the British Saints i’r Saeson, tua 577 OC, wedi brwydr Deorham, groesi afon Gwy a gorymdeithio ar hyd yr hen ffordd Rufeinig tua’r Fenni. Rhwystrodd Iddon fab Ynyr, brenin Gwent, eu ffordd lle saif Llandeilo Gresynni heddiw.[[cite:b3a-lbs-teilo]] Aeth Teilo, sant mawr de Cymru, gyda’r brenin i fendithio’i fyddin, a gwyliodd ef a’i glerigwyr y frwydr o’r bryncyn lle saif y Castell Gwyn heddiw. Trechodd Iddon y gelyn a chymryd llawer o ysbail, ac o ddiolch rhoddodd i’r sant dir o amgylch y bryn, lle cododd Teilo eglwys.[[cite:b3a-lbs-teilo]] Roedd yn gyfnod caled i’r Brythoniaid. Esbonia’r un llyfr fod y golled yn Deorham wedi torri Brythoniaid Cymru oddi wrth eu tylwyth yn Nyfnaint a Chernyw, a gadael dyffrynnoedd Hafren, Gwy ac Wysg yn agored i ymosodiad. Cadwodd buddugoliaeth Iddon islaw’r bryn hwn Went yn rhydd.[[cite:b3a-lbs-teilo]]",
        "Mae’r eglwys yn dal i roi ei henw i’r plwyf. Esboniodd Coxe mai ystyr Llandeilo Gresynni yw eglwys Sant Teilo wrth y groes lle cyfarfyddai dwy ffordd.[[cite:cb06-coxe-llantilio]] Gellir gweld ei meindwr tal, dan estyll pren, o’r holl wlad o gwmpas. Tua deuddeng mlynedd cyn i Coxe ysgrifennu, trawodd mellten ef yn y nos, a dyn a oedd yn byw ger y Castell Gwyn a welodd y fflamau gyntaf a rhedeg i lawr i ddeffro’r teulu yn Llandeilo, fel y diffoddwyd y tân.[[cite:cb06-coxe-llantilio]] Nododd Lloyd mai Llandeilo y gelwid y castell ei hun am amser hir, ar ôl y plwyf lle saif.[[cite:cb03-lloyd-1201]]",
        "-> person-teilo.html | Teilo, sant Llandeilo",
        "## Pam gwyn?",
        "Geilw hen gofnodion y castell yn Whyt Castle, Castell Blaunch neu Blanch, ac yn Lladin Album Castrum, a’r cyfan yn golygu’r Castell Gwyn.[[cite:cb06-coxe-three]] Mae dwy ffordd o esbonio’r enw. Rhydd Coxe a Clark ill dau’r hanes Cymreig: iddo gael ei enwi ar ôl Gwyn ap Gwaithfoed, a’i daliai pan ddaeth y Normaniaid, fel yr aeth Castell Gwyn, castell Gwyn, yn White Castle yn Saesneg.[[cite:cb06-coxe-three,cb06-clark-white]] Ychwanega Clark fod Gwyn yn frawd i Bach, arglwydd Ynysgynwraidd.[[cite:cb06-clark-white]] Awgryma Cadw efallai mai’r rendr gwyn a orchuddiai ei furiau carreg gynt a roddodd yr enw canoloesol.[[cite:cb06-cadw-white-visit]]",
        "-> place-skenfrith-castle.html | Castell Ynysgynwraidd, a ddaliai Bach brawd Gwyn",
        "## Y castell cyntaf",
        "O bridd a phren y codwyd y castell cyntaf ar y bryn. Cred Cadw iddo gael ei godi yn fuan wedi’r goncwest Normanaidd gan William Fitz Osbern, i osod ei arglwyddiaeth ar y tir. Efallai fod y twmpath mawr dan y castell carreg, y ffos ddofn o’i amgylch a’r gwrthglawdd hanner lleuad i’r de oll yn perthyn i’r castell cyntaf hwnnw.[[cite:cb06-cadw-sam-white]] Rhyfeddai Clark at faint y gwrthgloddiau hyn. Nid rhai cyffredin mohonynt, meddai, a gwnaeth y Normaniaid hwy’n fwy nag arfer am fod y safle mor bwysig.[[cite:cb06-clark-white]] Pwysodd hefyd pryd y codwyd y muriau carreg. Perthynai’r gwaith maen, meddai, i oes y Brenin John neu Harri III, tua’r un pryd ag Ynysgynwraidd neu ychydig yn ddiweddarach, ac roedd yn sicr i’r gwrthgloddiau gael eu gwneud i weddu i gastell carreg, nid neuadd bren. Nid oedd awduron ei ganrif bob amser yn cytuno, a chredai Coxe, wrth edrych ar yr un muriau, y gallent fod yn hŷn na’r Normaniaid.[[cite:cb06-clark-white,cb06-coxe-three]] Mae cloddio’r blynyddoedd diweddarach wedi setlo llawer o’r ddadl, a dyma’i ganlyniadau.",
        "Daeth carreg yn y 12fed ganrif. Ym mhen de-ddwyreiniol y ward fewnol gorwedd sylfeini trwchus iawn gorthwr bach sgwâr a godwyd yn hanner cyntaf y ganrif honno, a ffens bren o’i amgylch ar y dechrau.[[cite:cb06-cadw-sam-white]] Yn yr 1180au daeth llenfur carreg yn lle’r pren. Nid oedd tyrau iddo, fe’i codwyd yn wynebau syth, ac roedd ei fynedfa yn y pen deheuol, wrth y gorthwr.[[cite:cb06-cadw-sam-white]] Dyma’r blynyddoedd pan oedd y tri chastell yn gestyll brenhinol, a siryf Henffordd yn atebol amdanynt i Harri II.[[cite:cb03-lloyd-1201]]",
        "## Breos, De Burgh a’r Goron",
        "Rhannai’r Castell Gwyn ffawd y Grysmwnt ac Ynysgynwraidd. Rhoddodd y Brenin John y tri chastell i Hubert de Burgh yn 1201 ac i William de Breos yn 1205.[[cite:cb03-lloyd-1201]] Dywed Coxe mai William de Breos a ddaliai Gastell Gwyn yn nheyrnasiad Harri II, i’r Cymry ei gipio pan alltudiwyd ef, ac i’w fab Reginald ei adennill.[[cite:cb06-coxe-three]] O tua 1219 Hubert de Burgh a’i daliai eto, hyd ei gwymp yn 1232, pan ddywedwyd wrth gwnstabl y tri chastell am ufuddhau i Peter o Rivaux. Mae cofnod y gorchymyn hwnnw’n galw’r castell yn ‘Blancchastel’.[[cite:cb06-clark-skenfrith,cb06-lloyd-1232]]",
        "Yn 1233 ysgubodd rhyfel Richard Marshal a Llywelyn Fawr yn erbyn y brenin drwy’r Mers. Gosododd Llywelyn warchae ar y Grysmwnt, daeth y brenin i’w godi, ac ar doriad gwawr 11 Tachwedd ymosododd gwŷr y Marshal ar y gwersyll brenhinol wrth y Grysmwnt a gyrru’r brenin ymaith.[[cite:cb03-clark-grosmont,b3g-lloyd-1233]] Roedd y Castell Gwyn, bum milltir i’r de-orllewin, yn rhan o’r un grŵp, a gwelodd Clark sut y gallai’r tri gyda’i gilydd wneud enciliad unrhyw fyddin a dorrai i mewn i Went bron yn amhosibl.[[cite:cb06-clark-white]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Castell cyntaf yr Arglwydd Edward",
        "Yn 1254 rhoddodd Harri III i’w fab Edward, a oedd yn bymtheg oed, ran fawr o diroedd y Goron yng Nghymru, yn eu plith dri chastell ‘triongl enwog Gwent Uwch Coed’.[[cite:cb06-lloyd-1254]] Daeth y Castell Gwyn yn gastell cyntaf Edward yng Nghymru. Gwêl Cadw y gwaith a wnaed yno’n rhagflaenydd y caerau nerthol a gododd wedyn yn y gogledd.[[cite:cb06-cadw-white-visit,cb06-cadw-sam-white]]",
        "Roedd yn gyfnod o berygl i’r Mers. Yn 1255 daeth Llywelyn ap Gruffudd yn rheolwr holl Wynedd uwch Conwy, ac o fewn dwy flynedd roedd ei fyddinoedd yn ennill Cymry Gŵyr, Cydweli a Charnwyllion i’w ochr.[[cite:cb06-lloyd-1254,cb06-lloyd-swansea-wars]] Roedd tywysog Cymru ar gynnydd, a rhaid oedd paratoi cestyll y ffin.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, tywysog Cymru",
        "Trodd adeiladwyr Edward y Castell Gwyn o chwith. Tynasant yr hen orthwr i lawr a symud y brif fynedfa i’r pen gogledd-orllewinol, yn wynebu’r ward allanol. Yno codasant borthdy cryf rhwng dau dŵr crwn, â dorau, porthcwlis a phont godi. Ychwanegwyd tyrau crwn ar onglau’r llenfur, a chaewyd y ward allanol, a oedd efallai eisoes â ffens bren a ffos, â mur carreg, tyrau yn ei chorneli a phorthdy bach ar y de-ddwyrain.[[cite:cb06-cadw-sam-white]]",
        "## Muriau a thyrau",
        "Mesurodd Clark y ward fewnol ar ffurf gellygen, hanner can llath o hyd a dwy lath ar bymtheg ar hugain ar draws. Mae ei mur yn ddeg troedfedd o drwch wrth y troed, yn culhau i saith troedfedd, ac yn sefyll tua deg troedfedd ar hugain at y rhodfa.[[cite:cb06-clark-white]] Mae’r tyrau’n dal ac yn eofn, a’u hanner allanol yn rhedeg i lawr llethr y ffos, sy’n rhoi sail lydan iawn iddynt.[[cite:cb06-clark-white]] Credai Coxe fod y mwyaf cyflawn ohonynt yn drigain troedfedd o uchder o leiaf.[[cite:cb06-coxe-three]]",
        "Cuddir y porth mawr o bob cyfeiriad ond y blaen gan y ddau dŵr sy’n ymwthio o boptu iddo. Mae ei dramwyfa’n ddeg troedfedd o led. Cafodd Clark rigol y porthcwlis ar du allan y porth, a weithid o oriel ymwthiol rhwng y tyrau. O flaen y porth roedd y ffos bron gan troedfedd o led a deg ar hugain i ddeugain troedfedd o ddyfnder, a chan nad oedd pileri carreg i gynnal pont, credai fod rhaid bod y ffordd yn gorwedd ar drestlau pren.[[cite:cb06-clark-white]] Cyrhaeddid porth lleiaf yn y mur deheuol, agoriad plaen tua deg troedfedd o led, ar hyd llwybr cul rhwng y mur a’r ffos, dan wyliadwriaeth dwy agen saethu a’r tŵr de-ddwyreiniol.[[cite:cb06-clark-white]]",
        "## Castell a godwyd i filwyr",
        "Trawyd Clark gan mor blaen oedd y castell. Ni chafodd neuadd, capel, cegin, ffynnon na charreg gerfiedig o unrhyw fath, dim ond y tomenni lle safai baricsau pren yn erbyn y muriau. Barnodd iddo gael ei godi i ddal llu mawr o filwyr, ac nad oedd ‘yn wannach nag unrhyw gastell yn y Mers’.[[cite:cb06-clark-white]]",
        "Mae gwaith diweddarach wedi llenwi’r darlun na allai ef ei weld. Dengys adroddiad Cadw fod capel yno wedi’r cyfan: roedd ei gangell ar ail lawr y tŵr de-ddwyreiniol, a’i gorff yn ymestyn i’r ward fewnol. Safai adeiladau pren ar hyd y muriau: y gegin, â’i ffwrn gron, ar y gorllewin; y neuadd, y fwtri a’r pantri ar y dwyrain; ac i’r de ffynnon, fflat preifat a phwll geudy dwfn. Trigai’r milwyr mewn adeiladau pren yn y ward allanol yn ôl pob tebyg, a’u cadlywydd yn y tŵr gogledd-orllewinol.[[cite:cb06-cadw-sam-white]]",
        "Roedd y ward allanol yn gaer ynddi’i hun. Mesurodd Clark y barbican mawr hwn yn tua 56 wrth 74 llath. Roedd ei lenfur yn bum troedfedd o drwch a phymtheg i ddeunaw troedfedd o uchder, â thri thŵr crwn ac un tŵr onglog, a ddaliai ffwrn a lle tân mawr, cegin y ward allanol. Safai ei borthdy yn y gornel dde-ddwyreiniol.[[cite:cb06-clark-white]] I’r de gorweddai ail allfur llai o bridd yn unig, ar ffurf hanner lleuad, can llath o hyd, â’i ffos ei hun. Y tu hwnt i’r ddau, gorchuddiai gwrthglawdd llydan yr holl ochr ddwyreiniol. Credai Clark fod palis o’i amgylch, fel y gallai gwerin y wlad a’u gwartheg gysgodi yno adeg rhyfel.[[cite:cb06-clark-white]]",
        "Cerddodd Coxe o’i amgylch tua 1800. Camodd y ffos yn 286 llath o amgylch, o bedair ar ddeg i ddeunaw troedfedd o ddyfnder a deugain i saith deg troedfedd o led, a nododd nad oedd ffenestri tua’r maes yn y muriau, dim ond agennau cul. Porfa i geffylau a gwartheg oedd y cwrt bryd hynny, a gysgodai yn y tyrau adfeiliedig, ac wrth ei groesi cododd ysgyfarnog.[[cite:cb06-coxe-three]]",
        "## Ni ymosodwyd arno erioed",
        "Crynhoa adroddiad Cadw fywyd y castell mewn un llinell: milwrol yn unig oedd ei ddiben, ac fel ataliad llwyddodd yn rhagorol, oherwydd ni ymosodwyd arno erioed.[[cite:cb06-cadw-sam-white]] Wedi i Edward I ddod â’r rhyfeloedd yng Nghymru i ben, parhaodd y Castell Gwyn yn ganolfan llywodraeth i’r arglwyddiaeth, ac erbyn yr 16eg ganrif roedd yn adfail.[[cite:cb06-cadw-sam-white]] Nododd Clark mai gwaith amser yn hytrach na rhyfel oedd ei ddirywiad, oherwydd roedd ei furiau a’i dyrau i gyd yn sefyll o hyd.[[cite:cb06-clark-white]]",
        "Yn 1267 rhoddodd Harri III y tri chastell i’w fab Edmwnd, Iarll Lancaster, ac aethant i lawr i John o Gaunt ac i ddugiaeth Lancaster.[[cite:cb06-coxe-three]] Ysgrifennodd Leland, yn oes Harri VIII, fod y castell ar fryn a ffos sych iddo, wedi’i wneud bron o gerrig llechfaen mawr, ac mai dyma’r mwyaf o’r tri. Canmolodd Thomas Churchyard ef yn 1587 yn ‘A statelie seate, a loftie princely place’.[[cite:cb06-coxe-three]] Dan Iago I galwodd rheithgor ef yn ‘adfeiliedig a dadfeiliedig er cyn cof’.[[cite:cb06-coxe-three]] Yn nyddiau Coxe gosodai’r ddugiaeth y tri chastell ar brydles i deulu Powell o Landeilo, yna i John Lewis a’i fab, ac wedyn i Ddug Beaufort.[[cite:cb06-coxe-three]]",
        "## Y tri gyda’i gilydd",
        "Y Castell Gwyn oedd pwynt gorllewinol y triongl a’r mwyaf agored, bum milltir a hanner o Ynysgynwraidd a phump o’r Grysmwnt.[[cite:cb06-clark-white]] Yn wahanol i’w ddau gymar yn nyffryn Mynwy, saif ymhell o unrhyw afon, ar ben dringfa hir a serth. Gwelai Clark y tri yn un system: byddai byddin Gymreig a ddeuai i Went yn ei chael yn anodd mynd heibio iddynt, ac unwaith y tu mewn i’r llinell, bron yn amhosibl dod allan eto.[[cite:cb06-clark-white]] Ychwanega Cadw fod y tri chastell gyda’i gilydd yn safleoedd allweddol i ddeall sut y datblygodd y castell yn hanner cyntaf y 13eg ganrif.[[cite:cb06-cadw-sam-skenfrith]]",
        "-> place-grosmont-castle.html | Castell y Grysmwnt",
        "## Y Castell Gwyn heddiw",
        "Heddiw mae’r Castell Gwyn yng ngofal Cadw. Arweinia pont fach dros ffos sych i’r ward allanol laswelltog, ac oddi yno mae ail bont yn croesi’r ffos ddŵr i’r ward fewnol.[[cite:cb06-cadw-white-visit]] Mae’r tyrau’n dal i sefyll yn uchel, mae’r porthdy’n dal i wgu dros y ffos, ac mae’r bryn yn dal i edrych dros y gwastadedd lle, yn hanes y saint, yr enillodd y Brenin Iddon ei frwydr ac y gweddïodd Teilo.[[cite:cb06-cadw-white-visit,b3a-lbs-teilo]] Gwelodd Coxe, o’r tŷ yn Llandeilo, y bryniau ‘wedi’u coroni gan adfeilion mawreddog y Castell Gwyn’, ac felly y maent o hyd.[[cite:cb06-coxe-llantilio]]",
        "## Rhagor i’w ddarllen",
        "-> place-monmouth-castle.html | Castell Trefynwy",
        "-> place-rhaglan.html | Castell Rhaglan",
        "-> place-tretower.html | Tretŵr",
    ])


LONG["swansea-castle"] = dict(
    en=[
        "In the middle of Swansea, between the shops of Castle Square and the busy road down to the Strand, stand the walls of an old castle, crowned with a row of graceful arches. It is easy to walk past them. Yet this was once a fortress of great importance, set on a clifftop above the river Tawe, guarding a harbour and the main road along south Wales.[[cite:g4a-cadw-swansea,cb06-cadw-sam-swansea]] For two hundred years it was fought over again and again by the princes of Deheubarth and Gwynedd, and its Cymraeg name, Abertawe, the mouth of the Tawe, is still the name of the city.[[cite:cb06-gir-swansea]]",
        "|| Stands | In the centre of Swansea, on the old west bank of the Tawe[[cite:cb06-cadw-lb-swansea]]",
        "|| Founded | About 1106, by Henry de Beaumont, Earl of Warwick[[cite:cb06-cadw-sam-swansea]]",
        "|| What remains | The ‘New Castle’ of the late 13th and early 14th centuries[[cite:cb06-cadw-sam-swansea]]",
        "|| Famous for | The arcaded parapet linked with Bishop Henry Gower[[cite:cb06-cadw-lb-swansea]]",
        "|| Protected | Grade I listed, and scheduled monuments GM012 and GM441[[cite:cb06-cadw-lb-swansea,cb06-cadw-sam-swansea,cb06-cadw-sam-oldcastle]]",
        "## Abertawe",
        "Before the Normans came, wrote J. E. Lloyd, the place where Swansea stands was in all probability but a stretch of sand, ‘the haunt of sea-gull and plover’.[[cite:cb06-lloyd-gower]] Its English name is older than the castle. The early spellings, Sweinesie and Sweynese, show that it was the ‘ey’, the island or shore, of a Norse seafarer called Sweyn, and has nothing to do with swans or the sea.[[cite:cb06-lloyd-gower]] The Welsh name tells a plainer story. Gerald of Wales wrote that the castle of ‘Sweynsei’ was called in Welsh Abertawe, ‘the fall of the river Tawe into the sea’.[[cite:cb06-gir-swansea]]",
        "Gower was Welsh land, part of the kingdom of Deheubarth. After the Normans broke into the south, Gower was held for a time by Hywel ap Goronwy, and on his death Henry I gave it to his friend and companion Henry de Beaumont, Earl of Warwick.[[cite:cb06-lloyd-gower]] Cadw dates the grant to about 1106.[[cite:cb06-cadw-sam-swansea]] The earl ‘fixed the centre of the lordship at the mouth of the Tawe and thus became the founder of Swansea’. English settlers came into the southern half of Gower, and so grew the difference, which lasted for centuries, between Welsh Gower in the hills and English Gower on the peninsula.[[cite:cb06-lloyd-gower]]",
        "## The First Castle",
        "The earl chose his site well. The castle stood on the crest of a ridge of gravel, with the navigable Tawe below it to the east, where the Strand runs today. From there it commanded the lowest crossing of the river, the main road from east to west across south Wales, and a good harbour.[[cite:cb06-cadw-sam-oldcastle,cb06-cadw-sam-swansea]] The first castle was a motte and bailey, an earth mound and a yard fenced with timber. Nothing of it stands today, but digging has found the west side of its deep ditch, north of the remains we see now.[[cite:cb06-cadw-sam-oldcastle]]",
        "## Gruffudd ap Rhys Strikes",
        "The castle is first named in 1116, and it is named because the Welsh attacked it.[[cite:cb06-cadw-sam-swansea]] Gruffudd ap Rhys, son of Rhys ap Tewdwr, the last king of Deheubarth, had come home from exile to win back his father’s kingdom. After burning the outworks of Llandovery, he sent his companions against ‘a castle that was near Abertawy’, which belonged to ‘an earl named Henry Beaumont’, as Brut y Tywysogion has it. They burned the outer works, but the garrison held the tower.[[cite:cb06-brut-1116]] Lloyd wrote that his victories won only the outworks of the castles, but that ‘crowds of young Welshmen gathered around him’.[[cite:cb06-lloyd-swansea-wars]] The Brut says they came hoping to restore the old British kingdom.[[cite:cb06-brut-1116]]",
        "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys, prince of Deheubarth",
        "## The Rising of 1136",
        "Twenty years later the whole south rose. On 1 January 1136, at the very start of King Stephen’s reign, Hywel ap Maredudd, a Welsh lord of western Brycheiniog, came down on the plains of Gower. Somewhere between Loughor and Swansea his men met the settlers of the lordship and beat them, killing more than five hundred. Lloyd called it the moment when the Welsh had their first taste of victory, and the signal for a general rising throughout South Wales.[[cite:cb06-lloyd-swansea-wars]] Gruffudd ap Rhys hurried north to ask the help of the sons of Gruffudd ap Cynan, and his wife Gwenllian, daughter of the king of Gwynedd, took the field herself.[[cite:cb06-lloyd-swansea-wars]]",
        "-> person-gwenllian.html | Gwenllian, who led an army in 1136",
        "-> battle-maes-gwenllian.html | The battle of Maes Gwenllian",
        "## Gerald of Wales Stays the Night",
        "In the spring of 1188 Archbishop Baldwin rode through Wales to preach the crusade, and Gerald of Wales rode with him. ‘Entering the province called Goer,’ Gerald wrote, ‘we spent the night at the castle of Sweynsei, which in Welsh is called Abertawe.’[[cite:cb06-gir-swansea]] Next morning, after mass, many took the cross. An old man of the district called Cador came forward and told the archbishop that if he still had the strength of his youth, nothing would keep him from the journey. Instead he gave a tenth of everything he owned, asking to be let off half his penance. A little later he came back and offered the same again for the other half, and the archbishop, smiling at his devout ingenuity, embraced him.[[cite:cb06-gir-swansea]]",
        "-> person-gerallt-gymro.html | Gerallt Gymro, Gerald of Wales",
        "## The Lord Rhys at the Gates",
        "Four years later Swansea faced the greatest of the princes of Deheubarth. In 1192 the Lord Rhys laid a long siege to the castle. Famine within the walls almost brought it to fall, and its fall would have given the Welsh the whole of Gower. But quarrels broke out among his sons, some of his men were drowned, and Rhys drew off.[[cite:cb06-lloyd-swansea-wars]] Even so, it was a year of triumph for his house, for Llawhaden had just fallen to his son Gruffudd, and in 1193 Wiston fell to Hywel Sais.[[cite:cb06-lloyd-swansea-wars]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "## Rhys Gryg and Young Rhys",
        "In the next generation the grandsons of the Lord Rhys came back to Swansea. In 1212, when Llywelyn ab Iorwerth rose against King John, Rhys Gryg set fire to the town.[[cite:cb06-lloyd-swansea-wars]] In 1215 young Rhys, Rhys Ieuanc, gathered a great army, took Kidwelly and Carnwyllion, and turned into Gower. He took the castle of Loughor, then marched on Sein Henydd, the old name that Lloyd shows was used for Swansea, and the garrison burned their own town for fear of him. Within three days he had all the castles of Gower, and went home, says the Brut, ‘happy and victorious’.[[cite:cb06-brut-1215,cb06-lloyd-swansea-wars]]",
        "In 1217 Llywelyn Fawr himself came south. He led his army over the bleak moors of the Black Mountain and down the valley of the Tawe. Reginald de Breos, lord of Gower, saw his lands being laid waste, and rode out with six knights to meet the prince and surrender Swansea to him. Llywelyn left Rhys Gryg to guard the mouth of the Tawe.[[cite:cb06-lloyd-swansea-wars,cb06-brut-1217]] Later that year Rhys Gryg pulled down the castle of Sein Henydd and all the castles of Gower, and gave the lands to Welshmen to live in.[[cite:cb06-brut-1217]] Cadw’s report agrees that the castle was probably razed by the Welsh in 1217.[[cite:cb06-cadw-sam-swansea]]",
        "The poets sang of it. Samuel Lewis quoted an ode by Llywarch ap Llywelyn, Prydydd y Moch, to the victor: ‘In Swansea, that peaceless town, the towers are rent, and now peace prevails there; in strongly fortified Swansea, the key of England, all the women are widows.’[[cite:cb06-lewis-swansea]]",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Rebuilt by Llywelyn’s Leave",
        "In 1219 Llywelyn gave his daughter Margaret in marriage to young John de Breos, took Gower from Rhys Gryg and gave it to his new son-in-law.[[cite:cb06-lloyd-swansea-wars]] At the feast of St Nicholas, in December 1221, John repaired the castle of Abertawe ‘by the permission and advice of Llywelyn, son of Iorwerth’, in the words of the Brut.[[cite:cb06-brut-1221,cb06-lloyd-swansea-wars]] So the castle of the lords of Gower rose again by the leave of the prince of Gwynedd.",
        "The new castle was of stone, on the same site. Nothing of it stands above ground now, but digging has found the west side of its curtain wall and one of its wall towers. This small fortress came to be called the ‘Old Castle’. To the south-west of it, a large, roughly rectangular outer bailey was walled in stone during the 13th century.[[cite:cb06-cadw-sam-oldcastle,cb06-cadw-sam-swansea]] In 1232 John de Breos was killed at Bramber by a fall from his horse, and while his son was under age Gower and Swansea passed into the king’s hands.[[cite:cb06-lloyd-swansea-wars]]",
        "In 1257 the Welsh of Gower answered another call. The army of Llywelyn ap Gruffudd came into the land between the Tywi and the Tawe and won the Welsh of Gower, Kidwelly and Carnwyllion to his obedience.[[cite:cb06-lloyd-swansea-wars]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
        "## The New Castle",
        "What we see today is part of a later building, the ‘New Castle’, raised in the south-east corner of the bailey in the late 13th and early 14th centuries, on ground that had once been a graveyard.[[cite:cb06-cadw-sam-swansea]] At its height the castle stretched from Welcome Lane in the north to Caer Street in the south, and from the clifftop almost to Princess Way in the west.[[cite:cb06-cadw-sam-swansea]] Cadw believes the north and south blocks that survive are probably the work of William de Braose II and William de Braose III.[[cite:cb06-cadw-sam-swansea,g08-bbc-swcastle]]",
        "By then the wars of the princes were over, and the castle had lost its work as a fortress. It became a centre of government for the lordship. The de Braose lords preferred to live at Oystermouth, on the bay, and early in the 14th century the gates and towers of the bailey, Harold’s Gate, Donald’s Tower, Bokynham Tower and Singleton Tower, were sold off.[[cite:cb06-cadw-sam-swansea]] Clark wrote that Swansea was the head of Gower under the Earls of Warwick and the de Braoses, with the castles of Oystermouth and Loughor under it, ‘called the keys of Gower’.[[cite:cb06-clark-gower]]",
        "The town grew around the castle. Lewis recorded the charters kept by the borough. The earliest came from the de Breos lords and from King John, and in 1305 William de Breos gave the burgesses wood for building ships and houses, and the right to choose their own portreeve.[[cite:cb06-lewis-swansea]]",
        "## The Arcaded Parapet",
        "The south block is the finest part of what remains. It was a house of some comfort. Two large windows on the south side lit the hall on the first floor, and below them narrow windows lit three vaulted chambers. In the wing to the east a basement with great sloping walls gave a way down to the river, and above it lay a solar, a private chamber, reached by steps. At the west end a round latrine tower still stands to its full height, and a little turret with an arrowslit guards the south-east corner.[[cite:cb06-cadw-sam-swansea]]",
        "Along the top of the outer walls runs the castle’s glory: a parapet carried on a row of open arches, with the wall-walk above them.[[cite:cb06-cadw-sam-swansea,cb06-clark-gower]] The same arches crown the bishop’s palaces at St Davids and Lamphey, and Cadw links them with Henry Gower, Bishop of St Davids, who died in 1347.[[cite:cb06-cadw-lb-swansea,g4a-cadw-swansea]] Lewis wrote that the bishop, a native of Gower, restored Swansea Castle, and in 1331 founded a hospital of St David in the town.[[cite:cb06-lewis-swansea]] Some historians now think the lord of Gower built the parapet himself, using the bishop’s masons, who were at work in Swansea at the time.[[cite:g4a-cw-swansea]]",
        "-> place-stdavids.html | St Davids, where the same arches crown the bishop’s palace",
        "## Glyndŵr and Cromwell",
        "In the great rising of Owain Glyndŵr the war came back to Swansea, and Lewis records that the town was burned.[[cite:cb06-lewis-swansea]] Two and a half centuries later came another time of war. In the Civil War, Parliament made Oliver Cromwell lord of Swansea and of the lordship of Gower. Lewis writes that Cromwell came to the town in May 1648 on his way to Pembroke and gave ten pounds for the poor, and in July 1649 he dined there with all his men, at the house of William Bayly, the portreeve, on his way to Ireland. In 1655 he gave the town a charter which made it a borough of mayor, aldermen and burgesses.[[cite:cb06-lewis-swansea]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## Prison, Market and Newspaper Office",
        "As the town grew, it swallowed the castle. In the late 18th century the north tower was made a debtors’ prison, and four rooms were built inside it; it had probably been used as a prison long before.[[cite:cb06-cadw-sam-swansea]] Other parts served as a town hall, a poor-house, a market house, cellars, shops, a Roman Catholic chapel and a dovecote.[[cite:g4a-cw-swansea]] When Sir Richard Colt Hoare translated Gerald’s journey in 1806, he wrote that the old castle was so hemmed in by houses that a stranger might visit Swansea without knowing it was there. A century later the castle housed the office of the Cambria Daily Leader, and the editor added that Swansea was still known to the Cymry, as in Gerald’s day, as Abertawe.[[cite:cb06-gir-swansea]]",
        "The newspaper offices on the castle site later saw the first steps of Swansea’s most famous son. Cadw records that the young Dylan Thomas worked as a reporter there.[[cite:g4a-cadw-swansea]]",
        "-> person-dylan-thomas.html | Dylan Thomas",
        "## Swansea Castle Today",
        "The newspaper buildings have gone, and the castle stands open to the sky again beside Castle Square, cared for by Cadw. Visitors can see it from the square and its gardens, though not climb on it.[[cite:g4a-cadw-swansea]] Cadw keeps the remains as a Grade I listed building and a scheduled monument, and under the streets around them the ditches and walls of the older castles still lie hidden.[[cite:cb06-cadw-lb-swansea,cb06-cadw-sam-oldcastle]] It is a small ruin now, but it was the key of Gower for two hundred years, and around it grew the city of Swansea.",
        "## More to Read",
        "-> town-swansea.html | Swansea",
        "-> event-the-swansea-blitz.html | The Swansea Blitz",
        "-> event-the-first-copper-works-at-swansea.html | The first copper works at Swansea",
    ],
    cy=[
        "Yng nghanol Abertawe, rhwng siopau Sgwâr y Castell a’r ffordd brysur i lawr at y Strand, saif muriau hen gastell, a rhes o fwâu gosgeiddig ar eu pen. Mae’n hawdd cerdded heibio iddynt. Ac eto bu hon yn gaer o bwys mawr, ar ben clogwyn uwchben afon Tawe, yn gwarchod harbwr a’r brif ffordd ar hyd de Cymru.[[cite:g4a-cadw-swansea,cb06-cadw-sam-swansea]] Am ddau gan mlynedd bu ymladd drosto dro ar ôl tro gan dywysogion Deheubarth a Gwynedd, a’i enw Cymraeg, Abertawe, aber afon Tawe, yw enw’r ddinas o hyd.[[cite:cb06-gir-swansea]]",
        "|| Saif | Yng nghanol Abertawe, ar hen lan orllewinol afon Tawe[[cite:cb06-cadw-lb-swansea]]",
        "|| Sefydlwyd | Tua 1106, gan Henry de Beaumont, Iarll Warwick[[cite:cb06-cadw-sam-swansea]]",
        "|| Yr hyn sydd ar ôl | Y ‘Castell Newydd’ o ddiwedd y 13eg a dechrau’r 14eg ganrif[[cite:cb06-cadw-sam-swansea]]",
        "|| Enwog am | Y parapet bwaog a gysylltir â’r Esgob Henry Gower[[cite:cb06-cadw-lb-swansea]]",
        "|| Gwarchodir | Rhestredig Gradd I, a henebion cofrestredig GM012 a GM441[[cite:cb06-cadw-lb-swansea,cb06-cadw-sam-swansea,cb06-cadw-sam-oldcastle]]",
        "## Abertawe",
        "Cyn i’r Normaniaid ddod, ysgrifennodd J. E. Lloyd, nid oedd y fan lle saif Abertawe, yn ôl pob tebyg, ond darn o dywod, ‘cynefin gwylan a chwtiad’.[[cite:cb06-lloyd-gower]] Mae ei henw Saesneg yn hŷn na’r castell. Dengys y sillafiadau cynnar, Sweinesie a Sweynese, mai ‘ey’, ynys neu draeth, morwr Norseg o’r enw Sweyn ydoedd, ac nad oes a wnelo ddim ag elyrch na’r môr.[[cite:cb06-lloyd-gower]] Mae’r enw Cymraeg yn adrodd stori symlach. Ysgrifennodd Gerallt Gymro mai Abertawe y gelwid castell ‘Sweynsei’ yn Gymraeg, ‘cwymp afon Tawe i’r môr’.[[cite:cb06-gir-swansea]]",
        "Tir Cymreig oedd Gŵyr, rhan o deyrnas Deheubarth. Wedi i’r Normaniaid dorri i mewn i’r de, Hywel ap Goronwy a ddaliai Ŵyr am gyfnod, ac wedi ei farw rhoddodd Harri I hi i’w gyfaill Henry de Beaumont, Iarll Warwick.[[cite:cb06-lloyd-gower]] Mae Cadw yn dyddio’r rhodd i tua 1106.[[cite:cb06-cadw-sam-swansea]] ‘Gosododd yr iarll ganol yr arglwyddiaeth yn aber Tawe a thrwy hynny sefydlu Abertawe’. Daeth gwladychwyr Saesneg i hanner deheuol Gŵyr, ac felly y tyfodd y gwahaniaeth, a barhaodd am ganrifoedd, rhwng Gŵyr Gymraeg yn y bryniau a Gŵyr Saesneg ar y penrhyn.[[cite:cb06-lloyd-gower]]",
        "## Y castell cyntaf",
        "Dewisodd yr iarll ei safle’n dda. Safai’r castell ar grib o raean, ac afon Tawe fordwyol islaw iddo i’r dwyrain, lle rhed y Strand heddiw. Oddi yno rheolai’r groesfan isaf ar yr afon, y brif ffordd o’r dwyrain i’r gorllewin ar draws de Cymru, a harbwr da.[[cite:cb06-cadw-sam-oldcastle,cb06-cadw-sam-swansea]] Mwnt a beili oedd y castell cyntaf, twmpath pridd a buarth â ffens bren. Nid oes dim ohono’n sefyll heddiw, ond mae cloddio wedi dod o hyd i ochr orllewinol ei ffos ddofn, i’r gogledd o’r olion a welwn yn awr.[[cite:cb06-cadw-sam-oldcastle]]",
        "## Gruffudd ap Rhys yn taro",
        "Yn 1116 yr enwir y castell gyntaf, ac fe’i henwir am i’r Cymry ymosod arno.[[cite:cb06-cadw-sam-swansea]] Roedd Gruffudd ap Rhys, mab Rhys ap Tewdwr, brenin olaf Deheubarth, wedi dod adref o alltudiaeth i ennill teyrnas ei dad yn ôl. Wedi llosgi allfuriau Llanymddyfri, anfonodd ei gymdeithion yn erbyn ‘castell a oedd yn ymyl Aber Tawy’, eiddo ‘iarll o’r enw Henri Bemond’, fel y dywed Brut y Tywysogion. Llosgasant y gweithfeydd allanol, ond daliodd y garsiwn y tŵr.[[cite:cb06-brut-1116]] Ysgrifennodd Lloyd mai dim ond allfuriau’r cestyll a enillodd ei fuddugoliaethau, ond bod ‘tyrfaoedd o Gymry ifainc wedi ymgasglu ato’.[[cite:cb06-lloyd-swansea-wars]] Dywed y Brut iddynt ddod yn gobeithio adfer hen deyrnas y Brythoniaid.[[cite:cb06-brut-1116]]",
        "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys, tywysog Deheubarth",
        "## Gwrthryfel 1136",
        "Ugain mlynedd yn ddiweddarach cododd yr holl dde. Ar 1 Ionawr 1136, ar union ddechrau teyrnasiad y Brenin Steffan, daeth Hywel ap Maredudd, arglwydd Cymreig yng ngorllewin Brycheiniog, i lawr ar wastadeddau Gŵyr. Rywle rhwng Casllwchwr ac Abertawe cyfarfu ei wŷr â gwladychwyr yr arglwyddiaeth a’u trechu, gan ladd mwy na phum cant. Galwodd Lloyd hi’r foment pan gafodd y Cymry eu blas cyntaf ar fuddugoliaeth, a’r arwydd i godi drwy holl Dde Cymru.[[cite:cb06-lloyd-swansea-wars]] Brysiodd Gruffudd ap Rhys i’r gogledd i ofyn cymorth meibion Gruffudd ap Cynan, ac aeth ei wraig Gwenllian, merch brenin Gwynedd, i’r maes ei hun.[[cite:cb06-lloyd-swansea-wars]]",
        "-> person-gwenllian.html | Gwenllian, a arweiniodd fyddin yn 1136",
        "-> battle-maes-gwenllian.html | Brwydr Maes Gwenllian",
        "## Gerallt Gymro’n aros y nos",
        "Yng ngwanwyn 1188 marchogodd yr Archesgob Baldwin drwy Gymru i bregethu’r groesgad, a Gerallt Gymro gydag ef. ‘Wrth ddod i’r dalaith a elwir Gŵyr,’ ysgrifennodd Gerallt, ‘treuliasom y nos yng nghastell Sweynsei, a elwir yn Gymraeg Abertawe.’[[cite:cb06-gir-swansea]] Fore trannoeth, wedi’r offeren, cymerodd llawer y groes. Daeth hen ŵr o’r ardal o’r enw Cador ymlaen a dweud wrth yr archesgob na fyddai dim yn ei gadw rhag y daith pe bai ganddo nerth ei ieuenctid o hyd. Yn hytrach rhoddodd ddegfed ran o’r cyfan oedd ganddo, gan ofyn cael ei ryddhau o hanner ei benyd. Ychydig wedyn daeth yn ôl a chynnig yr un faint eto am yr hanner arall, a gwenodd yr archesgob ar ei ddyfeisgarwch duwiol a’i gofleidio.[[cite:cb06-gir-swansea]]",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "## Yr Arglwydd Rhys wrth y pyrth",
        "Bedair blynedd yn ddiweddarach wynebodd Abertawe y mwyaf o dywysogion Deheubarth. Yn 1192 gosododd yr Arglwydd Rhys warchae hir ar y castell. Bu bron i newyn o fewn y muriau ei gwympo, a byddai ei gwymp wedi rhoi holl Ŵyr i’r Cymry. Ond torrodd ffraeo allan rhwng ei feibion, boddwyd rhai o’i wŷr, ac enciliodd Rhys.[[cite:cb06-lloyd-swansea-wars]] Er hynny, bu’n flwyddyn o fuddugoliaeth i’w dŷ, oherwydd roedd Llawhaden newydd syrthio i’w fab Gruffudd, ac yn 1193 syrthiodd Cas-wis i Hywel Sais.[[cite:cb06-lloyd-swansea-wars]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "## Rhys Gryg a Rhys Ieuanc",
        "Yn y genhedlaeth nesaf daeth wyrion yr Arglwydd Rhys yn ôl i Abertawe. Yn 1212, pan gododd Llywelyn ab Iorwerth yn erbyn y Brenin John, rhoddodd Rhys Gryg y dref ar dân.[[cite:cb06-lloyd-swansea-wars]] Yn 1215 casglodd Rhys Ieuanc fyddin fawr, cymerodd Gydweli a Charnwyllion, a throi i Ŵyr. Cymerodd gastell Llwchwr, yna gorymdeithiodd ar Sein Henydd, yr hen enw y dengys Lloyd ei ddefnyddio am Abertawe, a llosgodd y garsiwn eu tref eu hunain rhag ei ofn. O fewn tri diwrnod roedd holl gestyll Gŵyr ganddo, ac aeth adref, medd y Brut, ‘yn llawen ac yn fuddugol’.[[cite:cb06-brut-1215,cb06-lloyd-swansea-wars]]",
        "Yn 1217 daeth Llywelyn Fawr ei hun i’r de. Arweiniodd ei fyddin dros rosydd llwm y Mynydd Du ac i lawr dyffryn Tawe. Gwelodd Reginald de Breos, arglwydd Gŵyr, ei diroedd yn cael eu difrodi, a marchogodd allan gyda chwe marchog i gyfarfod â’r tywysog ac ildio Abertawe iddo. Gadawodd Llywelyn Rys Gryg i warchod aber Tawe.[[cite:cb06-lloyd-swansea-wars,cb06-brut-1217]] Yn ddiweddarach y flwyddyn honno tynnodd Rhys Gryg gastell Sein Henydd a holl gestyll Gŵyr i lawr, a rhoi’r tiroedd i Gymry i fyw ynddynt.[[cite:cb06-brut-1217]] Cytuna adroddiad Cadw i’r castell gael ei chwalu gan y Cymry yn 1217 yn ôl pob tebyg.[[cite:cb06-cadw-sam-swansea]]",
        "Canodd y beirdd amdano. Dyfynnodd Samuel Lewis awdl gan Lywarch ap Llywelyn, Prydydd y Moch, i’r buddugwr: yn Abertawe, y dref ddi-hedd, mae’r tyrau wedi’u rhwygo, a heddwch yno bellach; yn Abertawe gadarn, allwedd Lloegr, gweddwon yw’r gwragedd oll.[[cite:cb06-lewis-swansea]]",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Ailgodi trwy ganiatâd Llywelyn",
        "Yn 1219 rhoddodd Llywelyn ei ferch Margaret yn wraig i John de Breos ifanc, cymerodd Ŵyr oddi ar Rys Gryg a’i rhoi i’w fab-yng-nghyfraith newydd.[[cite:cb06-lloyd-swansea-wars]] Ar ŵyl Sant Nicolas, yn Rhagfyr 1221, atgyweiriodd John gastell Aber Tawy ‘trwy ganiatâd a chyngor Llywelyn ab Iorwerth’, yng ngeiriau’r Brut.[[cite:cb06-brut-1221,cb06-lloyd-swansea-wars]] Felly cododd castell arglwyddi Gŵyr eto trwy ganiatâd tywysog Gwynedd.",
        "O garreg roedd y castell newydd, ar yr un safle. Nid oes dim ohono’n sefyll uwchlaw’r ddaear yn awr, ond mae cloddio wedi dod o hyd i ochr orllewinol ei lenfur ac un o dyrau ei fur. Daeth y gaer fach hon i’w galw’n ‘Hen Gastell’. I’r de-orllewin ohoni, caewyd beili allanol mawr, tua phetryal, â mur carreg yn ystod y 13eg ganrif.[[cite:cb06-cadw-sam-oldcastle,cb06-cadw-sam-swansea]] Yn 1232 lladdwyd John de Breos yn Bramber gan gwymp oddi ar ei geffyl, a thra oedd ei fab dan oed aeth Gŵyr ac Abertawe i ddwylo’r brenin.[[cite:cb06-lloyd-swansea-wars]]",
        "Yn 1257 atebodd Cymry Gŵyr alwad arall. Daeth byddin Llywelyn ap Gruffudd i’r tir rhwng Tywi a Thawe ac ennill Cymry Gŵyr, Cydweli a Charnwyllion i’w ufudd-dod.[[cite:cb06-lloyd-swansea-wars]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
        "## Y Castell Newydd",
        "Rhan o adeilad diweddarach yw’r hyn a welwn heddiw, y ‘Castell Newydd’, a godwyd yng nghornel dde-ddwyreiniol y beili ddiwedd y 13eg a dechrau’r 14eg ganrif, ar dir a fu’n fynwent unwaith.[[cite:cb06-cadw-sam-swansea]] Yn ei anterth ymestynnai’r castell o Welcome Lane yn y gogledd i Stryd Caer yn y de, ac o ben y clogwyn bron at Princess Way yn y gorllewin.[[cite:cb06-cadw-sam-swansea]] Cred Cadw mai gwaith William de Braose II a William de Braose III yn ôl pob tebyg yw’r blociau gogleddol a deheuol sydd ar ôl.[[cite:cb06-cadw-sam-swansea,g08-bbc-swcastle]]",
        "Erbyn hynny roedd rhyfeloedd y tywysogion drosodd, a’r castell wedi colli ei waith fel caer. Daeth yn ganolfan llywodraeth i’r arglwyddiaeth. Roedd yn well gan arglwyddi de Braose fyw yn Ystumllwynarth, ar y bae, a dechrau’r 14eg ganrif gwerthwyd pyrth a thyrau’r beili, Porth Harold, Tŵr Donald, Tŵr Bokynham a Thŵr Singleton.[[cite:cb06-cadw-sam-swansea]] Ysgrifennodd Clark mai Abertawe oedd pen Gŵyr dan Ieirll Warwick a theulu de Braose, a chestyll Ystumllwynarth a Chasllwchwr oddi tano, ‘a elwir yn allweddi Gŵyr’.[[cite:cb06-clark-gower]]",
        "Tyfodd y dref o amgylch y castell. Cofnododd Lewis y siarteri a gadwai’r fwrdeistref. Daeth y cynharaf gan arglwyddi de Breos a chan y Brenin John, ac yn 1305 rhoddodd William de Breos goed i’r bwrdeisiaid i adeiladu llongau a thai, a’r hawl i ddewis eu porthfaer eu hunain.[[cite:cb06-lewis-swansea]]",
        "## Y parapet bwaog",
        "Y bloc deheuol yw’r rhan orau o’r hyn sydd ar ôl. Tŷ eithaf cysurus ydoedd. Goleuai dwy ffenestr fawr ar yr ochr ddeheuol y neuadd ar y llawr cyntaf, ac oddi tanynt goleuai ffenestri cul dair siambr fwaog. Yn yr adain i’r dwyrain rhoddai islawr â muriau goleddol mawr ffordd i lawr at yr afon, ac uwch ei ben roedd solar, siambr breifat, a grisiau ati. Yn y pen gorllewinol mae tŵr geudy crwn yn dal i sefyll ar ei lawn uchder, ac mae twred bach ag agen saethu yn gwarchod y gornel dde-ddwyreiniol.[[cite:cb06-cadw-sam-swansea]]",
        "Ar hyd pen y muriau allanol rhed gogoniant y castell: parapet ar res o fwâu agored, a’r rhodfa uwch eu pennau.[[cite:cb06-cadw-sam-swansea,cb06-clark-gower]] Mae’r un bwâu’n coroni palasau’r esgob yn Nhyddewi a Llandyfái, a chysyllta Cadw hwy â Henry Gower, Esgob Tyddewi, a fu farw yn 1347.[[cite:cb06-cadw-lb-swansea,g4a-cadw-swansea]] Ysgrifennodd Lewis i’r esgob, brodor o Ŵyr, adfer Castell Abertawe, ac yn 1331 sefydlu ysbyty Dewi Sant yn y dref.[[cite:cb06-lewis-swansea]] Cred rhai haneswyr bellach mai arglwydd Gŵyr ei hun a gododd y parapet, gan ddefnyddio seiri meini’r esgob, a oedd wrth eu gwaith yn Abertawe ar y pryd.[[cite:g4a-cw-swansea]]",
        "-> place-stdavids.html | Tyddewi, lle mae’r un bwâu’n coroni palas yr esgob",
        "## Glyndŵr a Cromwell",
        "Yng ngwrthryfel mawr Owain Glyndŵr daeth y rhyfel yn ôl i Abertawe, a chofnoda Lewis i’r dref gael ei llosgi.[[cite:cb06-lewis-swansea]] Ddwy ganrif a hanner yn ddiweddarach daeth cyfnod arall o ryfel. Yn y Rhyfel Cartref gwnaeth y Senedd Oliver Cromwell yn arglwydd Abertawe ac arglwyddiaeth Gŵyr. Dywed Lewis i Cromwell ddod i’r dref ym Mai 1648 ar ei ffordd i Benfro a rhoi deg punt i’r tlodion, ac yng Ngorffennaf 1649 ciniawodd yno gyda’i holl wŷr, yn nhŷ William Bayly, y porthfaer, ar ei ffordd i Iwerddon. Yn 1655 rhoddodd siarter i’r dref a’i gwnaeth yn fwrdeistref o faer, henaduriaid a bwrdeisiaid.[[cite:cb06-lewis-swansea]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## Carchar, marchnad a swyddfa papur newydd",
        "Wrth i’r dref dyfu, llyncodd y castell. Ddiwedd y 18fed ganrif gwnaed y tŵr gogleddol yn garchar dyledwyr, ac adeiladwyd pedair ystafell y tu mewn iddo; mae’n debyg iddo fod yn garchar ers amser maith cyn hynny.[[cite:cb06-cadw-sam-swansea]] Bu rhannau eraill yn neuadd y dref, yn dloty, yn neuadd farchnad, yn selerydd, yn siopau, yn gapel Catholig ac yn golomendy.[[cite:g4a-cw-swansea]] Pan gyfieithodd Syr Richard Colt Hoare daith Gerallt yn 1806, ysgrifennodd fod yr hen gastell wedi’i gau i mewn gan dai fel y gallai dieithryn ymweld ag Abertawe heb wybod ei fod yno. Ganrif yn ddiweddarach roedd swyddfa’r Cambria Daily Leader yn y castell, ac ychwanegodd y golygydd fod Abertawe’n dal yn hysbys i’r Cymry, fel yn nyddiau Gerallt, fel Abertawe.[[cite:cb06-gir-swansea]]",
        "Gwelodd swyddfeydd papur newydd safle’r castell gamau cyntaf mab enwocaf Abertawe yn ddiweddarach. Cofnoda Cadw i Dylan Thomas ifanc weithio yno’n ohebydd.[[cite:g4a-cadw-swansea]]",
        "-> person-dylan-thomas.html | Dylan Thomas",
        "## Castell Abertawe heddiw",
        "Mae adeiladau’r papur newydd wedi mynd, ac mae’r castell yn sefyll yn agored i’r awyr eto wrth Sgwâr y Castell, yng ngofal Cadw. Gall ymwelwyr ei weld o’r sgwâr a’i erddi, ond nid dringo arno.[[cite:g4a-cadw-swansea]] Ceidw Cadw yr olion yn adeilad rhestredig Gradd I ac yn heneb gofrestredig, a than y strydoedd o’u hamgylch mae ffosydd a muriau’r cestyll hŷn yn dal ynghudd.[[cite:cb06-cadw-lb-swansea,cb06-cadw-sam-oldcastle]] Adfail bach yw bellach, ond bu’n allwedd Gŵyr am ddau gan mlynedd, ac o’i gwmpas tyfodd dinas Abertawe.",
        "## Rhagor i’w ddarllen",
        "-> town-swansea.html | Abertawe",
        "-> event-the-swansea-blitz.html | Blitz Abertawe",
        "-> event-the-first-copper-works-at-swansea.html | Y gwaith copr cyntaf yn Abertawe",
    ])


LONG["bodelwyddan-castle"] = dict(
    en=[
        "Bodelwyddan Castle rises white on a green slope above the Vale of Clwyd, about two and a half miles west of St Asaph. With its battlements, its towers and its gates made to look like portcullises, it looks like a fortress of the Middle Ages. It is not. It is a country house of the old Welsh gentry, turned into a castle in the 1830s, and at its heart still stands the older house of the family that held this land for centuries.[[cite:cb06-cadw-lb-bodelwyddan]] Its story runs from the fifteen tribes of Gwynedd, through a Speaker of the House of Commons, a fortune in lead, a church of marble and the soldiers of the Great War, to a school for girls and a gallery of portraits.",
        "|| Stands | On rising ground about 2½ miles west of St Asaph, in a walled park[[cite:cb06-cadw-lb-bodelwyddan]]",
        "|| First family | The Humphreys, of the line of Rhys Goch[[cite:cb06-pennant-bodlewyddan]]",
        "|| Then | The Williams family, from about 1690[[cite:cb06-cadw-lb-bodelwyddan,f13b-dwb-wwilliams]]",
        "|| Made a castle | About 1830–42, by Hansom and Welch for Sir John Hay Williams[[cite:cb06-cadw-lb-bodelwyddan]]",
        "|| Listed | Grade II*[[cite:cb06-cadw-lb-bodelwyddan]]",
        "## The Line of the Fifteen Tribes",
        "Long before there was a castle, Bodelwyddan was the home of an old Welsh family. Thomas Pennant, who rode past it in the 1770s, wrote that it had been ‘for many generations the property of the Humphries’, who were descended from Rhys Goch, brother of Gwerydd ap Rhys, ‘one of the fifteen tribes of North Wales’ and a man of the age of Owain Gwynedd.[[cite:cb06-pennant-bodlewyddan]] The fifteen tribes were the great noble lines of Gwynedd, and Gwerydd’s was one of them.",
        "Pennant also knew how the family had come to the Vale of Clwyd. Their first home, he wrote, was Henllys, near Beaumaris in Anglesey, the seat of Gwerydd ap Rhys Goch and his descendants. When Edward I built his new town at Beaumaris, he moved them from Henllys to Bodelwyddan and gave their old lands to his new borough.[[cite:cb06-pennant-bodlewyddan]] So the family was uprooted by the conqueror, and made a new home on the other side of Gwynedd, where it stayed for some four hundred years.",
        "-> place-beaumaris.html | Beaumaris, where the family first lived",
        "Their memory lived on in the churches of the district. At Northop, Pennant saw an old carved tomb, and he suspected it was that of a captain of Tegeingl whose name appears in the pedigree of the Humphreys of Bodelwyddan.[[cite:cb06-pennant-bodlewyddan]] Cadw’s report on the house begins in the same way, with the mansion of the Humphreys family.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "## The Speaker",
        "In about 1690 the house was sold to one of the most remarkable Welsh lawyers of his age, Sir William Williams.[[cite:cb06-cadw-lb-bodelwyddan]] He was born in 1634, the eldest son of Hugh Williams, rector of Llantrisant and Llanrhuddlad in Anglesey, and was educated at Jesus College, Oxford, and at Gray’s Inn.[[cite:f13b-dwb-wwilliams]] Pennant saw his father’s monument in the church of Llantrisant, and called the Reverend Hugh Williams the ancestor of two great families of the north, Wynnstay and Bodelwyddan.[[cite:cb06-pennant-bodlewyddan]]",
        "William became Recorder of Chester and its Member of Parliament. In 1680, and again in the Oxford Parliament of 1681, he was chosen Speaker of the House of Commons.[[cite:f13b-dwb-wwilliams]] Pennant adds that he was the king’s solicitor general in 1687.[[cite:cb06-pennant-bodlewyddan]] After the Revolution of 1688 he helped to draw up the Bill of Rights, the great statement of the liberties of Parliament.[[cite:f13b-dwb-wwilliams]]",
        "He stood up for Wales as well. When William III planned to give the lordships of Denbigh, Bromfield and Yale to the Earl of Portland, Sir William joined Robert Price of Giler and other Welsh members to oppose the grant, and they won. He sat for Beaumaris in his last years, and died on 11 July 1700.[[cite:f13b-dwb-wwilliams]] When his younger son John married Catherine, daughter of Sir Hugh Owen of Orielton, his lands in Anglesey and at Bodelwyddan were settled on John, and from him came the Williamses of Bodelwyddan.[[cite:f13b-dwb-wwilliams]]",
        "## The House Before the Castle",
        "A drawing made in the Speaker’s time shows what Bodelwyddan looked like then: a double house of two storeys and an attic, with two wings reaching forward on the south-east front. It stayed much the same all through the 18th century.[[cite:cb06-cadw-lb-bodelwyddan]] Pennant called it the seat of John Williams, ‘a purchase of his grandfather, Sir William, speaker of the house of commons’.[[cite:cb06-pennant-bodlewyddan]]",
        "The family’s wealth came from under the ground. The Williamses grew rich on lead mining in north Wales, and there were mines close to the house itself.[[cite:cb06-cadw-lb-bodelwyddan,cb06-cadw-lb-icehouse]] In 1798 Sir John Williams was made a baronet, and the editor of Pennant’s Tours noted that he had greatly enlarged the house and improved the grounds.[[cite:cb06-pennant-bodlewyddan]] In 1805 he gave it a new face in the Greek style, with a front of three bays and a loggia of Doric columns.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "In the park there is a reminder of how a great house kept its food fresh before refrigerators. A round ice house of red brick, probably built in the late 18th century, stands near the castle, perhaps over an old mine shaft. In 1844 Sir John Hay Williams wrote in his diary that forty men and eight teams of horses were used to haul ice to fill it, probably from the pools of Felin-y-gors at the edge of the park.[[cite:cb06-cadw-lb-icehouse]]",
        "## Sir John Hay Williams’s Castle",
        "The castle that stands today is the work of Sir John Hay Williams, who inherited in 1830. He employed the architects Hansom and Welch to turn the house into a castle, and the work was done in about 1830 to 1842.[[cite:cb06-cadw-lb-bodelwyddan]] The house history kept by the Bodelwyddan Castle Trust says that the castle seen today is his work, carried on between 1830 and 1852, and that he also built a great wall around the estate and laid out a formal garden.[[cite:g25-bodelwyddan-castle,t3d-bodelwyddan-castle]] When Samuel Lewis described the parish of St Asaph in the 1840s, he counted Bodelwyddan among its finest mansions, ‘lately enlarged or rebuilt in the English castellated style’.[[cite:f13b-lewis-stasaph]] It had fine neighbours. Near by stood Pengwern, the seat of Lord Mostyn, and Bronwylfa, the home of Colonel Sir Thomas Henry Browne, which held trophies of the wars against Napoleon: the emperor’s own travelling map and books of the roads of France, taken from his library at Fontainebleau in 1815. For a time the poet Felicia Hemans lived at Bronwylfa too.[[cite:f13b-lewis-stasaph]]",
        "The new castle was built of the local limestone, cut with an axe and laid in courses. A corbelled and crenellated parapet hides the roofs, and tall stone towers hide the chimneys. On the north-east side, facing the village, two towers are joined high up by a battlemented arch, and the gates of the yards are made of lattice like a portcullis, with machicolations above them.[[cite:cb06-cadw-lb-bodelwyddan]] Only the south-east front, facing the park, is even on both sides, and it keeps the shape of the old house with its two forward wings.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "One old stone survived from the house before. On the north-east front, in a niche, stands a carved figure, possibly of the 17th century, with a Cymraeg inscription naming him ‘Y Gwr Hir’, the Tall Man. Bones are said to be walled up there.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "Inside, the finest room is the drawing room, in the Gothic style, with three bays of fan vaulting springing from carved heads of kings. The house had its own gas supply, and early gas lamps still stand on either side of the fireplace. In the dining room the fireplace is carved with a scene of stone quarrying, and the billiard room has a frieze of hunting scenes. The pelmets of the drawing room windows were found again in a cellar and put back, the library still has its bookcases with draw-out shelves, and the old kitchen keeps its smoke jack, which turned the roasting spit by the draught of the fire.[[cite:cb06-cadw-lb-bodelwyddan]] In 1837 Sir John put up an obelisk of limestone in the grounds in honour of his parents.[[cite:cb06-cadw-lb-obelisk]]",
        "## Lady Margaret and the Marble Church",
        "The building had stretched the family’s money, and help came through a marriage. Margaret, sister of the third baronet, married Henry Peyto Verney, Lord Willoughby de Broke, of Compton Verney in Warwickshire, and the wealth of that family rescued the Bodelwyddan fortune.[[cite:cb06-cadw-lb-obelisk]] When her husband died in 1852, Lady Margaret came home to Bodelwyddan, and at her wish it was made a parish of its own, apart from St Asaph.[[cite:t3d-cadw-marblechurch]]",
        "She spent freely on the estate, and above all on a new church, in spite of opposition from her late husband’s family.[[cite:cb06-cadw-lb-obelisk]] The church of St Margaret was designed by John Gibson. Its foundation stone was laid on 24 July 1856, and it was consecrated on 23 August 1860, at a cost of sixty thousand pounds. Outside it is built of limestone from the hills south of Abergele, and its spire rises more than 60 metres. Inside it is so rich in coloured marbles, from Anglesey, Belgium, Sicily and elsewhere, that it is known as the Marble Church.[[cite:g25-lb-marblechurch,t3d-cadw-marblechurch]] Lady Margaret’s name and her husband’s are carved on the arcades, and their heads at the entrance and the chancel arch. The heads of the bishop and of Queen Victoria flank the east window, and on the capitals of the nave Henry Smith carved the rose, the thistle, the leek, the shamrock and the ivy.[[cite:t3d-cadw-marblechurch]] In 1857 her brother added words to the obelisk in memory of Lord Willoughby de Broke and his ‘unvarying kindness and interest to this place’.[[cite:cb06-cadw-lb-obelisk]]",
        "Lady Margaret made Bodelwyddan a model estate. Cadw describes the castle, the north lodge, the village, the school, the church and the parsonage of about 1860 as an exceptional whole, which still survives.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "-> town-bodelwyddan.html | Bodelwyddan and the Marble Church",
        "## The Last of the Williamses",
        "From 1876 Sir William Grenville Williams made further changes. His monogram and his wife’s, with the family’s crest of cross foxes and the date 1886, are set in the floor tiles of the entrance hall and the Watts Hall. The architect is not known, but Cadw suggests it may have been John Gibson, who built the Marble Church.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "But the family’s fortune was failing. The lead mines that had made it rich gave out in the 1850s.[[cite:t3d-bodelwyddan-castle]] Sir William died in 1904, and under his successor, Sir William Willoughby Williams, with more losses, the estate was sold in 1918.[[cite:cb06-cadw-lb-bodelwyddan]] The house history of the trust traces the story of the estate back before 1460, and the Williamses had held it for more than two hundred years.[[cite:g25-bodelwyddan-castle]]",
        "## The Great War",
        "In the First World War the castle became a hospital where wounded soldiers could recover, and the Army took over the house.[[cite:g25-bodelwyddan-castle,cb06-cadw-lb-bodelwyddan]] Its park was used by the great camp at Kinmel nearby to train soldiers for the war in the trenches.[[cite:g25-bodelwyddan-castle]] The practice trenches can still be traced. Two firing lines about a metre deep, the front one zig-zagging sharply, are joined by winding communication trenches, with what may be a command post uphill to the west. The ground is pitted with shell holes, showing that the soldiers trained with live fire. Cadw protected them as a monument of national importance in 1995.[[cite:g25-cadw-sam-trenches]]",
        "After the war ended, more than seventeen thousand Canadian servicemen and women waited for months at Kinmel Park to go home. Many died in the influenza of 1918 and 1919, and more than eighty Canadians lie in the churchyard of the Marble Church below the castle.[[cite:g25-bbc-canadians,g25-lb-marblechurch]] The War Office bought the house after the war.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "## Lowther College",
        "In 1920 Mrs Florence Lindley took a lease on the castle and opened a private school there, Lowther College. The school bought the house outright in 1925.[[cite:cb06-cadw-lb-bodelwyddan]] For sixty-two years, until 1982, Bodelwyddan was a school for girls.[[cite:g25-bodelwyddan-castle,cb06-cadw-lb-bodelwyddan]]",
        "## A Gallery of Portraits",
        "When the school closed, the house stood empty until Clwyd County Council bought it in the 1980s. The council made it a museum and gallery, working with the National Portrait Gallery, the Victoria and Albert Museum and the Royal Academy of Arts, and the architect Roderick Gradidge restored the rooms to their Victorian splendour.[[cite:t3d-bodelwyddan-castle,cb06-cadw-lb-bodelwyddan]] Part of the estate became a hotel, with new buildings to the south and west, and the Bodelwyddan Castle Trust ran the house and art gallery.[[cite:cb06-cadw-lb-bodelwyddan]] In 1990 the obelisk of 1837 was moved to a new place on the lawn beside the walled garden.[[cite:cb06-cadw-lb-obelisk]]",
        "## Bodelwyddan Today",
        "Cadw lists the castle at Grade II*, as a mansion redesigned in the castle style in the early 19th century, whose main front still keeps the shape of the older house at its core, and as the seat of a remarkable model village and church.[[cite:cb06-cadw-lb-bodelwyddan]] The ice house, the obelisk and the garden buildings are listed too.[[cite:cb06-cadw-lb-icehouse,cb06-cadw-lb-obelisk]] From the castle the spire of the Marble Church is in sight, and beyond it the Vale of Clwyd. In one view lie the lands of the line of Gwerydd ap Rhys, the house of the Speaker, the church of Lady Margaret and the graves of the Canadians, the whole story of Bodelwyddan in one place.",
        "## More to Read",
        "-> town-st-asaph.html | St Asaph",
        "-> place-penrhyn.html | Penrhyn Castle, another castle-style house of the same years",
        "-> place-beaumaris.html | Beaumaris Castle",
    ],
    cy=[
        "Cyfyd Castell Bodelwyddan yn wyn ar lethr werdd uwchben Dyffryn Clwyd, tua dwy filltir a hanner i’r gorllewin o Lanelwy. Gyda’i fylchfuriau, ei dyrau a’i gatiau a wnaed i edrych fel porthcwlis, mae’n edrych fel caer o’r Oesoedd Canol. Nid felly y mae. Plasty hen uchelwyr Cymreig ydyw, a droswyd yn gastell yn yr 1830au, ac wrth ei galon saif o hyd hen dŷ’r teulu a ddaliai’r tir hwn am ganrifoedd.[[cite:cb06-cadw-lb-bodelwyddan]] Mae ei stori’n rhedeg o bymtheg llwyth Gwynedd, trwy Lefarydd Tŷ’r Cyffredin, ffortiwn mewn plwm, eglwys o farmor a milwyr y Rhyfel Mawr, at ysgol i ferched ac oriel o bortreadau.",
        "|| Saif | Ar dir sy’n codi tua 2½ milltir i’r gorllewin o Lanelwy, mewn parc â mur o’i amgylch[[cite:cb06-cadw-lb-bodelwyddan]]",
        "|| Y teulu cyntaf | Teulu Humphreys, o linach Rhys Goch[[cite:cb06-pennant-bodlewyddan]]",
        "|| Yna | Teulu Williams, o tua 1690[[cite:cb06-cadw-lb-bodelwyddan,f13b-dwb-wwilliams]]",
        "|| Troi’n gastell | Tua 1830–42, gan Hansom a Welch i Syr John Hay Williams[[cite:cb06-cadw-lb-bodelwyddan]]",
        "|| Rhestredig | Gradd II*[[cite:cb06-cadw-lb-bodelwyddan]]",
        "## Llinach y pymtheg llwyth",
        "Ymhell cyn bod castell, Bodelwyddan oedd cartref hen deulu Cymreig. Ysgrifennodd Thomas Pennant, a farchogodd heibio iddo yn yr 1770au, iddo fod ‘am genedlaethau lawer yn eiddo i’r Humphreysiaid’, disgynyddion Rhys Goch, brawd Gwerydd ap Rhys, ‘un o bymtheg llwyth Gogledd Cymru’ a gŵr o oes Owain Gwynedd.[[cite:cb06-pennant-bodlewyddan]] Y pymtheg llwyth oedd llinachau bonheddig mawr Gwynedd, ac roedd llinach Gwerydd yn un ohonynt.",
        "Gwyddai Pennant hefyd sut y daeth y teulu i Ddyffryn Clwyd. Eu cartref cyntaf, meddai, oedd Henllys, ger Biwmares ym Môn, cartref Gwerydd ap Rhys Goch a’i ddisgynyddion. Pan gododd Edward I ei dref newydd ym Miwmares, symudodd hwy o Henllys i Fodelwyddan a rhoi eu hen diroedd i’w fwrdeistref newydd.[[cite:cb06-pennant-bodlewyddan]] Felly diwreiddiwyd y teulu gan y concwerwr, a gwnaeth gartref newydd ar ochr arall Gwynedd, lle arhosodd am ryw bedwar can mlynedd.",
        "-> place-beaumaris.html | Biwmares, lle bu’r teulu’n byw gyntaf",
        "Roedd eu cof yn fyw yn eglwysi’r ardal. Yn Llaneurgain gwelodd Pennant hen feddrod cerfiedig, a thybiai mai bedd capten o Degeingl oedd hwnnw, y mae ei enw yn ach Humphreysiaid Bodelwyddan.[[cite:cb06-pennant-bodlewyddan]] Mae adroddiad Cadw ar y tŷ yn dechrau yn yr un modd, â phlasty teulu Humphreys.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "## Y Llefarydd",
        "Tua 1690 gwerthwyd y tŷ i un o gyfreithwyr Cymreig hynotaf ei oes, Syr William Williams.[[cite:cb06-cadw-lb-bodelwyddan]] Fe’i ganed yn 1634, mab hynaf Hugh Williams, rheithor Llantrisant a Llanrhuddlad ym Môn, a’i addysgu yng Ngholeg Iesu, Rhydychen, ac yn Gray’s Inn.[[cite:f13b-dwb-wwilliams]] Gwelodd Pennant gofeb ei dad yn eglwys Llantrisant, a galwodd y Parchedig Hugh Williams yn hynafiad dau deulu mawr yn y gogledd, Wynnstay a Bodelwyddan.[[cite:cb06-pennant-bodlewyddan]]",
        "Daeth William yn Gofiadur Caer ac yn Aelod Seneddol drosti. Yn 1680, ac eto yn Senedd Rhydychen yn 1681, fe’i dewiswyd yn Llefarydd Tŷ’r Cyffredin.[[cite:f13b-dwb-wwilliams]] Ychwanega Pennant ei fod yn gyfreithiwr cyffredinol y brenin yn 1687.[[cite:cb06-pennant-bodlewyddan]] Wedi Chwyldro 1688 helpodd i lunio’r Mesur Iawnderau, datganiad mawr rhyddid y Senedd.[[cite:f13b-dwb-wwilliams]]",
        "Safodd dros Gymru hefyd. Pan fwriadai Wiliam III roi arglwyddiaethau Dinbych, Bromfield ac Iâl i Iarll Portland, ymunodd Syr William â Robert Price o’r Giler ac aelodau Cymreig eraill i wrthwynebu’r rhodd, ac enillasant. Eisteddodd dros Fiwmares yn ei flynyddoedd olaf, a bu farw ar 11 Gorffennaf 1700.[[cite:f13b-dwb-wwilliams]] Pan briododd ei fab iau John â Catherine, merch Syr Hugh Owen o Orielton, setlwyd ei diroedd ym Môn ac ym Modelwyddan ar John, ac ohono ef y daeth teulu Williams Bodelwyddan.[[cite:f13b-dwb-wwilliams]]",
        "## Y tŷ cyn y castell",
        "Dengys llun a wnaed yn oes y Llefarydd sut olwg oedd ar Fodelwyddan bryd hynny: tŷ dwbl deulawr â chroglofft, a dwy adain yn ymestyn ymlaen ar y blaen de-ddwyreiniol. Arhosodd yn debyg iawn drwy gydol y 18fed ganrif.[[cite:cb06-cadw-lb-bodelwyddan]] Galwodd Pennant ef yn gartref John Williams, ‘a brynwyd gan ei daid, Syr William, llefarydd tŷ’r cyffredin’.[[cite:cb06-pennant-bodlewyddan]]",
        "O dan y ddaear y daeth cyfoeth y teulu. Daeth teulu Williams yn gyfoethog ar fwyngloddio plwm yng ngogledd Cymru, ac roedd mwyngloddiau yn agos at y tŷ ei hun.[[cite:cb06-cadw-lb-bodelwyddan,cb06-cadw-lb-icehouse]] Yn 1798 gwnaed Syr John Williams yn farwnig, a nododd golygydd Teithiau Pennant iddo ehangu’r tŷ’n fawr a gwella’r tiroedd.[[cite:cb06-pennant-bodlewyddan]] Yn 1805 rhoddodd wyneb newydd iddo yn null y Groegiaid, â blaen tri bae a loggia o golofnau Dorig.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "Yn y parc mae atgof o sut y cadwai tŷ mawr ei fwyd yn ffres cyn dyddiau’r oergell. Saif tŷ iâ crwn o frics coch, a godwyd ddiwedd y 18fed ganrif yn ôl pob tebyg, ger y castell, efallai dros hen siafft mwynglawdd. Yn 1844 ysgrifennodd Syr John Hay Williams yn ei ddyddiadur i ddeugain dyn ac wyth gwedd o geffylau gael eu defnyddio i gludo iâ i’w lenwi, o byllau Felin-y-gors ar ymyl y parc yn ôl pob tebyg.[[cite:cb06-cadw-lb-icehouse]]",
        "## Castell Syr John Hay Williams",
        "Gwaith Syr John Hay Williams, a etifeddodd yn 1830, yw’r castell sy’n sefyll heddiw. Cyflogodd y penseiri Hansom a Welch i droi’r tŷ’n gastell, a gwnaed y gwaith tua 1830 i 1842.[[cite:cb06-cadw-lb-bodelwyddan]] Dywed hanes y tŷ a gedwir gan Ymddiriedolaeth Castell Bodelwyddan mai ei waith ef, rhwng 1830 a 1852, yw’r castell a welir heddiw, ac iddo hefyd godi mur mawr o amgylch yr ystad a gosod gardd ffurfiol.[[cite:g25-bodelwyddan-castle,t3d-bodelwyddan-castle]] Pan ddisgrifiodd Samuel Lewis blwyf Llanelwy yn yr 1840au, cyfrifai Fodelwyddan ymhlith ei blastai gorau, ‘wedi’i ehangu neu ei ailgodi yn ddiweddar yn null castell Seisnig’.[[cite:f13b-lewis-stasaph]] Roedd ganddo gymdogion gwych. Gerllaw safai Pengwern, cartref yr Arglwydd Mostyn, a Bronwylfa, cartref y Cyrnol Syr Thomas Henry Browne, a ddaliai dlysau’r rhyfeloedd yn erbyn Napoleon: map teithio’r ymerawdwr ei hun a’i lyfrau o ffyrdd Ffrainc, a gymerwyd o’i lyfrgell yn Fontainebleau yn 1815. Am gyfnod bu’r bardd Felicia Hemans yn byw ym Mronwylfa hefyd.[[cite:f13b-lewis-stasaph]]",
        "Codwyd y castell newydd o’r calchfaen lleol, wedi’i naddu â bwyell a’i osod yn gyrsiau. Mae parapet bylchog ar gorbelau’n cuddio’r toeau, a thyrau carreg tal yn cuddio’r simneiau. Ar yr ochr ogledd-ddwyreiniol, yn wynebu’r pentref, mae dau dŵr wedi’u cysylltu’n uchel gan fwa bylchog, ac mae gatiau’r iardiau o ddellt fel porthcwlis, a machicoliadau uwch eu pennau.[[cite:cb06-cadw-lb-bodelwyddan]] Dim ond y blaen de-ddwyreiniol, yn wynebu’r parc, sy’n gymesur, ac mae’n cadw siâp yr hen dŷ â’i ddwy adain flaen.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "Goroesodd un hen garreg o’r tŷ cynt. Ar y blaen gogledd-ddwyreiniol, mewn cilfach, saif delw gerfiedig, o’r 17eg ganrif efallai, ac arysgrif Gymraeg yn ei enwi’n ‘Y Gwr Hir’. Dywedir bod esgyrn wedi’u cau yn y mur yno.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "Y tu mewn, yr ystafell orau yw’r ystafell groeso, yn y dull Gothig, â thri bae o gromen wyntyll yn codi o bennau brenhinoedd cerfiedig. Roedd gan y tŷ ei gyflenwad nwy ei hun, ac mae hen lampau nwy yn dal i sefyll o boptu’r lle tân. Yn yr ystafell fwyta mae’r lle tân wedi’i gerfio â golygfa o chwarel gerrig, ac mae ffris o olygfeydd hela yn yr ystafell biliards. Cafwyd pelmetau ffenestri’r ystafell groeso eto mewn seler a’u rhoi’n ôl, mae silffoedd tynnu allan y llyfrgell yn dal yno, ac mae’r hen gegin yn cadw ei jac mwg, a drôi’r bêr rostio gan ddrafft y tân.[[cite:cb06-cadw-lb-bodelwyddan]] Yn 1837 cododd Syr John obelisg calchfaen yn y tiroedd er anrhydedd i’w rieni.[[cite:cb06-cadw-lb-obelisk]]",
        "## Yr Arglwyddes Margaret a’r Eglwys Farmor",
        "Roedd yr adeiladu wedi ymestyn arian y teulu, a daeth help trwy briodas. Priododd Margaret, chwaer y trydydd barwnig, â Henry Peyto Verney, Arglwydd Willoughby de Broke, o Compton Verney yn Swydd Warwick, ac achubodd cyfoeth y teulu hwnnw ffortiwn Bodelwyddan.[[cite:cb06-cadw-lb-obelisk]] Pan fu farw ei gŵr yn 1852, daeth yr Arglwyddes Margaret adref i Fodelwyddan, ac ar ei dymuniad fe’i gwnaed yn blwyf ar ei ben ei hun, ar wahân i Lanelwy.[[cite:t3d-cadw-marblechurch]]",
        "Gwariodd yn hael ar yr ystad, ac yn anad dim ar eglwys newydd, er gwaethaf gwrthwynebiad teulu ei diweddar ŵr.[[cite:cb06-cadw-lb-obelisk]] John Gibson a gynlluniodd eglwys y Santes Marged. Gosodwyd ei charreg sylfaen ar 24 Gorffennaf 1856, a’i chysegru ar 23 Awst 1860, ar gost o drigain mil o bunnoedd. O’r tu allan fe’i codwyd o galchfaen o’r bryniau i’r de o Abergele, a chyfyd ei meindwr dros 60 metr. O’r tu mewn mae mor gyfoethog o farmor lliw, o Fôn, Gwlad Belg, Sisili a mannau eraill, fel yr adwaenir hi fel yr Eglwys Farmor.[[cite:g25-lb-marblechurch,t3d-cadw-marblechurch]] Mae enwau’r Arglwyddes Margaret a’i gŵr wedi’u cerfio ar yr arcedau, a’u pennau wrth y fynedfa a bwa’r gangell. Mae pennau’r esgob a’r Frenhines Victoria o boptu’r ffenestr ddwyreiniol, ac ar gapanau corff yr eglwys cerfiodd Henry Smith y rhosyn, yr ysgallen, y genhinen, y feillionen a’r eiddew.[[cite:t3d-cadw-marblechurch]] Yn 1857 ychwanegodd ei brawd eiriau at yr obelisg er cof am Arglwydd Willoughby de Broke a’i ‘garedigrwydd a’i ddiddordeb di-ball yn y lle hwn’.[[cite:cb06-cadw-lb-obelisk]]",
        "Gwnaeth yr Arglwyddes Margaret Fodelwyddan yn ystad fodel. Disgrifia Cadw y castell, y porthordy gogleddol, y pentref, yr ysgol, yr eglwys a’r persondy o tua 1860 yn gyfanwaith eithriadol, sy’n dal i oroesi.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "-> town-bodelwyddan.html | Bodelwyddan a’r Eglwys Farmor",
        "## Yr olaf o deulu Williams",
        "O 1876 gwnaeth Syr William Grenville Williams ragor o newidiadau. Mae ei fonogram ef a’i wraig, gyda chrib llwynogod croes y teulu a’r dyddiad 1886, wedi’u gosod yn nheils llawr y cyntedd a Neuadd Watts. Nid yw’r pensaer yn hysbys, ond awgryma Cadw efallai mai John Gibson ydoedd, a gododd yr Eglwys Farmor.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "Ond roedd ffortiwn y teulu’n pallu. Daeth y mwyngloddiau plwm a’i gwnaeth yn gyfoethog i ben yn yr 1850au.[[cite:t3d-bodelwyddan-castle]] Bu farw Syr William yn 1904, a than ei olynydd, Syr William Willoughby Williams, gyda rhagor o golledion, gwerthwyd yr ystad yn 1918.[[cite:cb06-cadw-lb-bodelwyddan]] Mae hanes y tŷ gan yr ymddiriedolaeth yn olrhain stori’r ystad yn ôl cyn 1460, ac roedd teulu Williams wedi’i dal am fwy na dau gan mlynedd.[[cite:g25-bodelwyddan-castle]]",
        "## Y Rhyfel Mawr",
        "Yn y Rhyfel Byd Cyntaf daeth y castell yn ysbyty lle gallai milwyr clwyfedig wella, a chymerodd y Fyddin y tŷ.[[cite:g25-bodelwyddan-castle,cb06-cadw-lb-bodelwyddan]] Defnyddiwyd ei barc gan wersyll mawr Cinmel gerllaw i hyfforddi milwyr ar gyfer y rhyfel yn y ffosydd.[[cite:g25-bodelwyddan-castle]] Gellir olrhain y ffosydd ymarfer o hyd. Mae dwy linell danio tua metr o ddyfnder, y flaenaf yn igam-ogamu’n siarp, wedi’u cysylltu gan ffosydd cyfathrebu troellog, a’r hyn a allai fod yn safle gorchymyn i fyny’r llethr i’r gorllewin. Mae’r tir yn dyllau sielau drosto, sy’n dangos i’r milwyr hyfforddi â thanio byw. Gwarchododd Cadw hwy fel heneb o bwys cenedlaethol yn 1995.[[cite:g25-cadw-sam-trenches]]",
        "Wedi diwedd y rhyfel, arhosodd mwy na dwy fil ar bymtheg o filwyr o Ganada, yn ddynion a merched, am fisoedd ym Mharc Cinmel i fynd adref. Bu farw llawer yn ffliw 1918 a 1919, ac mae mwy nag wyth deg o Ganadiaid yn gorwedd ym mynwent yr Eglwys Farmor islaw’r castell.[[cite:g25-bbc-canadians,g25-lb-marblechurch]] Prynodd y Swyddfa Ryfel y tŷ wedi’r rhyfel.[[cite:cb06-cadw-lb-bodelwyddan]]",
        "## Coleg Lowther",
        "Yn 1920 cymerodd Mrs Florence Lindley brydles ar y castell ac agor ysgol breifat yno, Coleg Lowther. Prynodd yr ysgol y tŷ yn llwyr yn 1925.[[cite:cb06-cadw-lb-bodelwyddan]] Am drigain a dwy o flynyddoedd, hyd 1982, bu Bodelwyddan yn ysgol i ferched.[[cite:g25-bodelwyddan-castle,cb06-cadw-lb-bodelwyddan]]",
        "## Oriel o bortreadau",
        "Pan gaeodd yr ysgol, safai’r tŷ’n wag nes i Gyngor Sir Clwyd ei brynu yn yr 1980au. Gwnaeth y cyngor ef yn amgueddfa ac oriel, gan weithio gyda’r Oriel Bortreadau Genedlaethol, Amgueddfa Victoria ac Albert a’r Academi Frenhinol, ac adferodd y pensaer Roderick Gradidge yr ystafelloedd i’w hysblander Fictoraidd.[[cite:t3d-bodelwyddan-castle,cb06-cadw-lb-bodelwyddan]] Aeth rhan o’r ystad yn westy, ag adeiladau newydd i’r de a’r gorllewin, a rhedai Ymddiriedolaeth Castell Bodelwyddan y tŷ a’r oriel gelf.[[cite:cb06-cadw-lb-bodelwyddan]] Yn 1990 symudwyd obelisg 1837 i le newydd ar y lawnt wrth yr ardd furiog.[[cite:cb06-cadw-lb-obelisk]]",
        "## Bodelwyddan heddiw",
        "Mae Cadw yn rhestru’r castell yn Radd II*, fel plasty a ailgynlluniwyd yn null castell ddechrau’r 19eg ganrif, y mae ei brif flaen yn dal i gadw siâp yr hen dŷ wrth ei graidd, ac fel canolfan pentref model ac eglwys hynod.[[cite:cb06-cadw-lb-bodelwyddan]] Mae’r tŷ iâ, yr obelisg ac adeiladau’r ardd yn rhestredig hefyd.[[cite:cb06-cadw-lb-icehouse,cb06-cadw-lb-obelisk]] O’r castell gellir gweld meindwr yr Eglwys Farmor, a’r tu hwnt iddo Ddyffryn Clwyd. Mewn un olygfa gorwedd tiroedd llinach Gwerydd ap Rhys, tŷ’r Llefarydd, eglwys yr Arglwyddes Margaret a beddau’r Canadiaid, holl stori Bodelwyddan mewn un lle.",
        "## Rhagor i’w ddarllen",
        "-> town-st-asaph.html | Llanelwy",
        "-> place-penrhyn.html | Castell Penrhyn, plasty arall ar ddull castell o’r un blynyddoedd",
        "-> place-beaumaris.html | Castell Biwmares",
    ])


PLACES = [
    ("skenfrith-castle", "Skenfrith Castle", "Castell Ynysgynwraidd", "medieval", 51.8781, -2.7903, "1219–1232", "castle", "",
     "Hubert de Burgh’s castle beside the Monnow, one of the Three Castles of Gwent: a raised court of round towers with a round keep in the middle, ringed by a moat fed from the river.",
     "Castell Hubert de Burgh ar lan afon Mynwy, un o Dri Chastell Gwent: cwrt uchel o dyrau crwn a gorthwr crwn yn ei ganol, a ffos o ddŵr yr afon o’i amgylch."),
    ("white-castle", "White Castle", "Y Castell Gwyn", "medieval", 51.8466, -2.9010, "1100s; 1250s", "castle", "",
     "The best preserved of the Three Castles of Gwent, on the hill where Teilo watched King Iddon’s victory: six round towers behind a water-filled moat, the Lord Edward’s first castle in Wales.",
     "Y gorau ei gyflwr o Dri Chastell Gwent, ar y bryn lle gwyliodd Teilo fuddugoliaeth y Brenin Iddon: chwe thŵr crwn y tu ôl i ffos ddŵr, castell cyntaf yr Arglwydd Edward yng Nghymru."),
    ("swansea-castle", "Swansea Castle", "Castell Abertawe", "medieval", 51.6203, -3.9418, "c. 1106", "castle", "",
     "The castle at the mouth of the Tawe, fought over by Gruffudd ap Rhys, the Lord Rhys, Rhys Gryg and Llywelyn Fawr, whose south block still wears its arcaded parapet in the heart of the city.",
     "Y castell yn aber Tawe, yr ymladdodd Gruffudd ap Rhys, yr Arglwydd Rhys, Rhys Gryg a Llywelyn Fawr drosto, a’i floc deheuol yn dal i wisgo’i barapet bwaog yng nghanol y ddinas."),
    ("bodelwyddan-castle", "Bodelwyddan Castle", "Castell Bodelwyddan", "industrial", 53.2640, -3.5022, "1830s", "castle", "",
     "The old house of the Humphreys and of Speaker Williams’s family, made a castle in the 1830s, a First World War hospital, then Lowther College and a gallery of portraits.",
     "Hen dŷ teulu Humphreys a theulu’r Llefarydd Williams, a wnaed yn gastell yn yr 1830au, yn ysbyty yn y Rhyfel Byd Cyntaf, yna’n Goleg Lowther ac yn oriel bortreadau."),
]

PHOTOS = {
    "skenfrith-castle": ("SKENFRITH_CASTLE.jpg", "The round keep of Skenfrith Castle inside its curtain walls", "Gorthwr crwn Castell Ynysgynwraidd o fewn ei lenfuriau",
                         "Davidmholmes51, CC BY-SA 4.0"),
    "white-castle": ("White_Castle,_Cadw_image.jpg", "White Castle above its water-filled moat", "Y Castell Gwyn uwchben ei ffos ddŵr", "Wikimedia Commons"),
    "swansea-castle": ("Swansea_Castle_2018.jpg", "The south block of Swansea Castle with its arcaded parapet", "Bloc deheuol Castell Abertawe a’i barapet bwaog",
                       "Tiia Monto, CC BY-SA 4.0"),
    "bodelwyddan-castle": ("Bodelwyddan_castle_view2_arp.jpg", "Bodelwyddan Castle above the Vale of Clwyd", "Castell Bodelwyddan uwchben Dyffryn Clwyd",
                           "Adrian Pingstone, public domain"),
}
