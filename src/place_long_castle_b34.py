"""Shorter castle pages (Ifan, 7 December 2026: one five-minute page for each "group C" castle). File b34:
St Illtyd's Motte (new place "st-illtyds-motte", the mound by St Illtyd's church, Llanhilleth, above the Ebbw Fach),
Tinboeth Castle (new place "tinboeth-castle", the Mortimer castle inside the hillfort above the Ithon near Llananno in
Maelienydd) and Upton Castle (new place "upton-castle", the castle-house of the Malefants above the Carew river near
Cosheston). Same format as src/place_long_castle_b33.py, written as (English, Cymraeg) pairs. None of the three had a
place, LONG, GROW or ADD entry before, so nothing old was taken out. New sources, prefix cb34-, each opened and read on
25 December 2026; the full list is in the CITES below.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_CARTAE = ("G. T. Clark (Cardiff: William Lewis, 1910); Internet Archive", "G. T. Clark (Caerdydd: William Lewis, 1910); Internet Archive")
_MORGAN = ("G. T. Clark (London: Wyman, 1883); Internet Archive", "G. T. Clark (Llundain: Wyman, 1883); Internet Archive")
_PENNANT = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883); Internet Archive",
            "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883); Internet Archive")
_FENTON = ("Richard Fenton (London: Longman, Hurst, Rees and Orme, 1811); Internet Archive",
           "Richard Fenton (Llundain: Longman, Hurst, Rees ac Orme, 1811); Internet Archive")
_RCP = ("Royal Commission on Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1925); Internet Archive",
        "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1925); Internet Archive")
_AC = ("William Llewellin, Archaeologia Cambrensis, 3rd series, vol. X (London, 1864); Internet Archive",
       "William Llewellin, Archaeologia Cambrensis, 3edd gyfres, cyf. X (Llundain, 1864); Internet Archive")

_LLOYD1_URL = _AO + "historyofwalesfr01lloyuoft"
_LLOYD2_URL = _AO + "historyofwalesfr02lloyuoft"
_RCP_URL = _AO + "bwb_KV-186-425"


# ---------- st-illtyds-motte ----------
# ---------- St Illtyd's Motte (fragment for src/place_long_castle_b34.py; uses the b33 helpers _s, _page, _AO,
# _SAM, _CADW). New sources opened and read on 25 December 2026: Cadw scheduled-monument full report MM141 (record
# 2381); Cadw listed-building full report 1866 (St Illtyd's Church); William Coxe, An Historical Tour in Monmouthshire
# (1801), pp. 252-253; W. F. Skene, The Four Ancient Books of Wales (1868), vol. I p. 311 and vol. II p. 29; Samuel
# Lewis, A Topographical Dictionary of England (1848, British History Online: Llanhileth). Older keys reused for what
# their notes say: sp-heledd-lbs, bk-graves-skene, bk-graves-early, cb25-lloyd-gwynllwg, cb25-lloyd-morgan,
# cf-gwyn-lloyd-v2, cf-gwyn-dwb-morgan, cf-guco-lloyd-v2.

_COXE = ("William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive",
         "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive")
_SKENE = ("William F. Skene (Edinburgh: Edmonston and Douglas, 1868); Internet Archive",
          "William F. Skene (Caeredin: Edmonston a Douglas, 1868); Internet Archive")
_LEWIS_E = ("Samuel Lewis (London, 1848); British History Online", "Samuel Lewis (Llundain, 1848); British History Online")

_s("cb34-cadw-illtyd", "Cadw", "Cadw", "St Illtyd Castle Mound: scheduled monument MM141, full report", *_CADW,
   "Reference MM141, ‘St Illtyd Castle Mound’, designated 14/05/1952; Blaenau Gwent, community of Llanhilleth; Defence, "
   "motte, medieval. The remains of a motte and ditch of the medieval period (c. 1066–1540 AD): a steep-sided mound some "
   "35m in diameter at its base with a flat summit 17m across, on a ridge top high above the eastern flank of the Ebbw "
   "with wide views in all directions but the E; on the S side 3.5m high, with a ditch or quarry hole 2m wide and 1.5m "
   "deep towards the W end; the W side 5m high and very steep, with a flat-bottomed ditch 4m wide and 1m deep at its "
   "base, stopping halfway along the N side; a hollow 8m long and 0.6m deep on the NE; a retaining wall along the base on "
   "the E side; a path up from the N side. Immediately east of the medieval, possible pre-Conquest church of St Illtyd, "
   "which may have lain within any former bailey; beyond this the buried footings of the massive 13th or 14th century "
   "towers of Castell Taliorum. The motte may be a castle of the Welsh lords of Gwynllwg or a relic of the Norman "
   "invasion; of national importance for its potential to enhance knowledge of medieval timber castles and the Norman "
   "invasion of the south-Wales uplands; well preserved; group value with the church and the later masonry castle site, "
   "the relationship between early church and successive secular sites reflecting that at nearby Mynyddislwyn (MM035); "
   "one of a series of undocumented and similarly located early castles across the uplands of the former Welsh lands of "
   "Gwynllwg and Senghenydd; a strong probability of structural evidence and intact deposits. Cadw’s list also holds "
   "‘Twyn Tudor’, MM035, a medieval motte in the community of Ynysddu, Caerphilly.",
   "Cyfeirnod MM141, ‘St Illtyd Castle Mound’, dynodwyd 14/05/1952; Blaenau Gwent, cymuned Llanhiledd; amddiffynnol, "
   "mwnt, canoloesol. Olion mwnt a ffos o’r cyfnod canoloesol (tua 1066–1540 OC): twmpath serth tua 35m ar draws wrth ei "
   "waelod, a chopa gwastad 17m ar draws, ar ben crib yn uchel uwchben ochr ddwyreiniol afon Ebwy, gyda golygfeydd "
   "eang i bob cyfeiriad ond y dwyrain; 3.5m o uchder ar yr ochr ddeheuol, gyda ffos neu bwll cloddio 2m o led ac 1.5m "
   "o ddyfnder tua’r pen gorllewinol; yr ochr orllewinol 5m o uchder ac yn serth iawn, gyda ffos â gwaelod gwastad 4m o "
   "led ac 1m o ddyfnder wrth ei throed, yn dod i ben hanner ffordd ar hyd yr ochr ogleddol; pant 8m o hyd ar y "
   "gogledd-ddwyrain; mur cynnal ar hyd y gwaelod ar yr ochr ddwyreiniol; llwybr i fyny o’r gogledd. Yn union i’r "
   "dwyrain o eglwys ganoloesol Sant Illtud, a all fod yn hŷn na’r Goncwest ac a all fod wedi sefyll o fewn beili; y tu "
   "hwnt i hynny sylfeini claddedig tyrau anferth Castell Taliorum o’r 13eg neu’r 14eg ganrif. Gall y mwnt fod yn gastell "
   "i arglwyddi Cymreig Gwynllŵg neu’n olion goresgyniad y Normaniaid; o bwysigrwydd cenedlaethol am yr hyn y gall ei "
   "ddysgu am gestyll pren canoloesol a goresgyniad ucheldir de Cymru; mewn cyflwr da; gwerth grŵp gyda’r eglwys a "
   "safle’r castell carreg diweddarach, fel ym Mynyddislwyn gerllaw (MM035); un o gyfres o gestyll cynnar heb eu "
   "cofnodi ar draws ucheldir hen diroedd Cymreig Gwynllŵg a Senghennydd; tebygolrwydd cryf bod olion adeiladau a "
   "haenau cyflawn wedi goroesi. Yn rhestr Cadw hefyd mae ‘Twyn Tudor’, MM035, mwnt canoloesol yng nghymuned Ynys-ddu, "
   "Caerffili.",
   _SAM + "2381")
_s("cb34-cadw-illtyd-church", "Cadw listed building 1866", "Adeilad rhestredig Cadw 1866",
   "St Illtyd’s Church, Llanhilleth (listed building 1866), full report", *_CADW,
   "Grade II*, designated 06/06/1962; Blaenau Gwent, community of Llanhilleth, locality St Illtyd; large circular "
   "churchyard with remains of a medieval churchyard cross some 10 metres N of the church. History: largely late "
   "medieval/C16 detail, possibly with earlier masonry; early site indicated by circular churchyard; ‘First references "
   "to church in C9-C10 poem’; believed to have been rebuilt in the late C12 by the Cistercians; much rebuilding c1500, "
   "probably the date of the saddleback W tower and the barrel roofs; restored 1888–91 by Middleton, Prothero & Phillot "
   "of Cheltenham, who renewed the windows and added new furnishings; the stone-tiled roof reinstated, replacing red "
   "pantiles; closed in the 1930s due to subsidence of local coalmines; repaired and reopened 1943; closed again in 1957 "
   "due to extensive opencast works; when opencast operations ceased in 1962 the church had deteriorated badly and was "
   "closed permanently; passed into private ownership in 1984, then acquired by Blaenau Gwent Borough Council and fully "
   "restored; now open to visitors and used for concerts. Interior: eroded medieval font; neo-classical monuments "
   "including Joseph Needham +1819 (agent to Beaufort Ironworks). Listed as a well-preserved medieval parish church.",
   "Gradd II*, dynodwyd 06/06/1962; Blaenau Gwent, cymuned Llanhiledd; mynwent gron fawr gydag olion croes fynwent "
   "ganoloesol tua 10 metr i’r gogledd o’r eglwys. Hanes: manylion diwedd yr Oesoedd Canol/16eg ganrif yn bennaf; safle "
   "cynnar a ddangosir gan y fynwent gron; y cyfeiriadau cyntaf at yr eglwys mewn cerdd o’r 9fed–10fed ganrif; credir "
   "iddi gael ei hailgodi ddiwedd y 12fed ganrif gan y Sistersiaid; llawer o ailgodi tua 1500, dyddiad tebygol y tŵr "
   "talcen gorllewinol a’r toeau casgen; adferwyd 1888–91 gan Middleton, Prothero a Phillot o Cheltenham, a adnewyddodd "
   "y ffenestri; adferwyd y to teils carreg yn lle teils coch; caewyd yn y 1930au oherwydd ymsuddiant y pyllau glo; "
   "ailagorwyd 1943; caewyd eto yn 1957 oherwydd gwaith glo brig; pan ddaeth y gwaith i ben yn 1962 roedd yr eglwys "
   "wedi dirywio’n ddrwg a chaewyd hi am byth; i ddwylo preifat yn 1984, yna i Gyngor Bwrdeistref Blaenau Gwent a’i "
   "hadferodd yn llwyr; ar agor i ymwelwyr ac yn cael ei defnyddio ar gyfer cyngherddau. Y tu mewn: bedyddfaen "
   "canoloesol treuliedig; cofebion, yn eu plith Joseph Needham (bu farw 1819), asiant Gwaith Haearn Beaufort.",
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=1866")
_s("cb34-coxe-lanhiddel", "Coxe, Tour in Monmouthshire", "Coxe, Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, chapter 26, pp. 352–353: Lanhiddel", *_COXE,
   "p. 352: beyond Aberbeeg the two branches of the Ebwy unite; ‘as we mounted a steep ascent to Lanhiddel, a narrow "
   "plain of rich meadows’; at Lanhiddel he strolled ‘in the midst of a violent shower, to the church, which is situated "
   "on the summit’; p. 353: ‘a small but ancient gothic building, constructed in the most simple form … the bells being "
   "placed under the roof, and the ropes descending into the church’; the churchyard planted with twelve old yew trees, "
   "which surround the church; dedicated to St Ithel; ‘On the north-western side of the church are the remains of a "
   "fortified post, consisting of a small tumulus and circular entrenchment, which communicated with each other; within "
   "the latter are vestiges of subterraneous walls, faced with hewn stone, and not less than nine feet thick; at a little "
   "distance to the west is a higher mound or barrow’; ‘called Castell Taliurum by the natives, who could not explain "
   "the meaning, but said it was neither Welsh nor English’; supposed a corruption of Castrum Italorum, which led "
   "admirers of classic antiquity to ascribe it to the Romans; ‘According to the plan annexed, these remains do not bear "
   "a Roman character, but were probably erected by the Britons, and afterwards occupied and strengthened by the Norman "
   "conquerors of Gwent’.",
   "t. 352: y tu hwnt i Aberbîg mae dwy gangen afon Ebwy’n uno; dringo rhiw serth i Lanhiledd, gwastadedd cul o ddolydd "
   "breision; cerdded yng nghanol cawod drom at yr eglwys ar y copa; t. 353: adeilad Gothig bychan ond hynafol, o’r "
   "ffurf symlaf, y clychau dan y to a’r rhaffau’n disgyn i’r eglwys; deuddeg hen ywen o’i chwmpas yn y fynwent; "
   "cysegrwyd i Sant Ithel; ar ochr ogledd-orllewinol yr eglwys olion amddiffynfa, twmpath bychan a ffos gron yn cysylltu "
   "â’i gilydd; o fewn y ffos olion muriau tanddaearol wedi’u hwynebu â cherrig nadd, dim llai na naw troedfedd o "
   "drwch; ychydig i’r gorllewin twmpath neu grug uwch; ‘Castell Taliurum’ i’r brodorion, na allent egluro’r ystyr ond a "
   "ddywedent nad oedd na Chymraeg na Saesneg; tybid mai llygriad o Castrum Italorum ydoedd, a rhoddwyd ef i’r "
   "Rhufeiniaid; yn ôl y cynllun nid oes iddo gymeriad Rhufeinig, ‘but were probably erected by the Britons, and "
   "afterwards occupied and strengthened by the Norman conquerors of Gwent’.",
   _AO + "historicaltourin00coxe")
_s("cb34-skene-beddau", "Skene, Four Ancient Books of Wales", "Skene, Four Ancient Books of Wales",
   "The Four Ancient Books of Wales, vol. I p. 311 and vol. II p. 29: the Stanzas of the Graves, Black Book of "
   "Carmarthen", *_SKENE,
   "Vol. I, p. 311, stanza XIV, English: ‘After wearing dark-brown clothes, and red, and splendid, And riding "
   "magnificent steeds with sharp spears, In llan Heledd is the grave of Owain’; it follows the stanzas on the graves "
   "of the son of Osvran at Camlan, Bedwyr in Gallt Tryvan, Owain ab Urien at Llan Morvael and Rhydderch Hael at "
   "Abererch; vol. II, p. 29, the Welsh text of the Black Book of Carmarthen: ‘GWYDI gurum a choch a chein. A goruytaur "
   "maur minrein. In llan helet bet. owein.’",
   "Cyf. I, t. 311, pennill XIV, Saesneg: ‘After wearing dark-brown clothes, and red, and splendid, And riding "
   "magnificent steeds with sharp spears, In llan Heledd is the grave of Owain’; daw ar ôl penillion beddau mab Osfran "
   "yng Nghamlan, Bedwyr yng Ngallt Tryfan, Owain ab Urien yn Llanforfael a Rhydderch Hael yn Abererch; cyf. II, t. 29, "
   "testun Cymraeg Llyfr Du Caerfyrddin: ‘GWYDI gurum a choch a chein. A goruytaur maur minrein. In llan helet bet. "
   "owein.’",
   _AO + "fourancientbooks02skenuoft")
_s("cb34-lewis-llanhileth", "Lewis, Topographical Dictionary of England", "Lewis, Topographical Dictionary of England",
   "A Topographical Dictionary of England: Llanhileth", *_LEWIS_E,
   "LLANHILETH (St Iltyd), a parish in the union and division of Pont-y-Pool, hundred of Abergavenny, county of "
   "Monmouth, 11 miles (W. by N.) from Usk, with 662 inhabitants; 1,750 acres, of which 124 are common or waste; ‘Coal "
   "is obtained in the parish’; the living a discharged rectory, valued in the king’s books at £7. 15. 7½., in the gift "
   "of the Earl of Abergavenny; tithes commuted for £22 to an impropriator and £75 to the rector; glebe of 85 acres.",
   "LLANHILETH (Sant Illtud), plwyf yn undeb a rhaniad Pont-y-pŵl, cantref Abergafenni, sir Fynwy, 11 milltir (Gn. "
   "wrth Ogl.) o Frynbuga, gyda 662 o drigolion; 1,750 erw, 124 ohonynt yn dir comin neu wast; ceir glo yn y plwyf; y "
   "fywoliaeth yn rheithoriaeth, gwerth £7. 15. 7½. yn llyfrau’r brenin, yn rhodd Iarll Abergafenni; degwm wedi’i "
   "gymudo am £22 i amfeddwr a £75 i’r rheithor; tir llan o 85 erw.",
   "https://www.british-history.ac.uk/topographical-dict/england/pp121-124a")

LONG["st-illtyds-motte"] = _page([
    ("St Illtyd’s Motte is a steep earthen castle mound on a ridge top high above the eastern side of the Ebbw, right beside the old church of St Illtyd at Llanhilleth.[[cite:cb34-cadw-illtyd]] Cadw lists it as ‘St Illtyd Castle Mound’, a medieval motte and scheduled monument MM141, in the community of Llanhilleth, Blaenau Gwent.[[cite:cb34-cadw-illtyd]] Church and castle stand together in the uplands of the old Welsh lands of Gwynllŵg, and the church beside the mound is first named in a poem of the 9th or 10th century.[[cite:cb34-cadw-illtyd,cb34-cadw-illtyd-church]]",
     "Twmpath castell serth o bridd yw Mwnt Sant Illtud, ar ben crib yn uchel uwchben ochr ddwyreiniol afon Ebwy, yn union wrth ymyl hen eglwys Sant Illtud yn Llanhiledd.[[cite:cb34-cadw-illtyd]] Mae Cadw yn ei restru fel ‘St Illtyd Castle Mound’, mwnt canoloesol a heneb gofrestredig MM141, yng nghymuned Llanhiledd, Blaenau Gwent.[[cite:cb34-cadw-illtyd]] Saif yr eglwys a’r castell gyda’i gilydd yn ucheldir hen diroedd Cymreig Gwynllŵg, ac enwir yr eglwys wrth ymyl y twmpath am y tro cyntaf mewn cerdd o’r 9fed neu’r 10fed ganrif.[[cite:cb34-cadw-illtyd,cb34-cadw-illtyd-church]]"),
    ("|| Stands | On a ridge top above the eastern side of the Ebbw, right beside St Illtyd’s church[[cite:cb34-cadw-illtyd]]",
     "|| Saif | Ar ben crib uwchben ochr ddwyreiniol afon Ebwy, yn union wrth ymyl eglwys Sant Illtud[[cite:cb34-cadw-illtyd]]"),
    ("|| Kind | A medieval motte and ditch[[cite:cb34-cadw-illtyd]]",
     "|| Math | Mwnt a ffos canoloesol[[cite:cb34-cadw-illtyd]]"),
    ("|| Size | About 35 metres across at the base, with a flat top 17 metres across[[cite:cb34-cadw-illtyd]]",
     "|| Maint | Tua 35 metr ar draws wrth ei waelod, gyda chopa gwastad 17 metr ar draws[[cite:cb34-cadw-illtyd]]"),
    ("|| Land | The uplands of Gwynllŵg; later the hundred of Abergavenny[[cite:cb34-cadw-illtyd,cb34-lewis-llanhileth]]",
     "|| Tir | Ucheldir Gwynllŵg; wedyn cantref Abergafenni[[cite:cb34-cadw-illtyd,cb34-lewis-llanhileth]]"),
    ("|| Protected | A scheduled monument (Cadw MM141) since 14 May 1952[[cite:cb34-cadw-illtyd]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw MM141) ers 14 Mai 1952[[cite:cb34-cadw-illtyd]]"),
    ("## The Mound on the Ridge",
     "## Y Twmpath ar y Grib"),
    ("The motte is a steep-sided mound about 35 metres across at its base, with a flat summit 17 metres across.[[cite:cb34-cadw-illtyd]] It holds the top of the ridge, with wide views in every direction except the east.[[cite:cb34-cadw-illtyd]] On the south side the mound rises 3.5 metres, and towards its west end there is a ditch or quarry hole 2 metres wide and 1.5 metres deep.[[cite:cb34-cadw-illtyd]]",
     "Twmpath ag ochrau serth yw’r mwnt, tua 35 metr ar draws wrth ei waelod, gyda chopa gwastad 17 metr ar draws.[[cite:cb34-cadw-illtyd]] Mae’n dal pen y grib, gyda golygfeydd eang i bob cyfeiriad ond y dwyrain.[[cite:cb34-cadw-illtyd]] Ar yr ochr ddeheuol mae’r twmpath yn codi 3.5 metr, a thua’i ben gorllewinol mae ffos neu bwll cloddio 2 fetr o led ac 1.5 metr o ddyfnder.[[cite:cb34-cadw-illtyd]]"),
    ("The west side is the highest and steepest, rising 5 metres. At its foot runs a flat-bottomed ditch 4 metres wide and 1 metre deep, which stops halfway along the north side.[[cite:cb34-cadw-illtyd]] On the north-east there is a hollow 8 metres long. A retaining wall has been built along the foot of the mound on the east, and a path climbs to the summit from the north.[[cite:cb34-cadw-illtyd]]",
     "Yr ochr orllewinol yw’r uchaf a’r serthaf, yn codi 5 metr. Wrth ei throed rhed ffos â gwaelod gwastad, 4 metr o led ac 1 metr o ddyfnder, sy’n dod i ben hanner ffordd ar hyd yr ochr ogleddol.[[cite:cb34-cadw-illtyd]] Ar y gogledd-ddwyrain mae pant 8 metr o hyd. Codwyd mur cynnal ar hyd troed y twmpath ar y dwyrain, ac mae llwybr yn dringo i’r copa o’r gogledd.[[cite:cb34-cadw-illtyd]]"),
    ("Cadw protects the mound for what it can still teach about the timber castles of the Middle Ages and the Norman push into the uplands of south Wales. It is well preserved, and Cadw judges that remains of buildings and undisturbed layers are very likely to survive in and around it.[[cite:cb34-cadw-illtyd]]",
     "Mae Cadw yn gwarchod y twmpath am yr hyn y gall ei ddysgu o hyd am gestyll pren yr Oesoedd Canol a gwthiad y Normaniaid i ucheldir de Cymru. Mae mewn cyflwr da, ac yn ôl Cadw mae’n debygol iawn fod olion adeiladau a haenau heb eu cyffwrdd wedi goroesi ynddo ac o’i gwmpas.[[cite:cb34-cadw-illtyd]]"),
    ("## Church and Castle Side by Side",
     "## Eglwys a Chastell Ochr yn Ochr"),
    ("The church of St Illtyd stands right beside the motte, and Cadw notes that it may once have stood inside the castle’s bailey, its outer yard.[[cite:cb34-cadw-illtyd]] The church is far older than its present walls. Its large circular churchyard marks an early site, and the first reference to the church comes in a poem of the 9th or 10th century.[[cite:cb34-cadw-illtyd-church]] The remains of a medieval churchyard cross stand about 10 metres north of the church.[[cite:cb34-cadw-illtyd-church]]",
     "Saif eglwys Sant Illtud yn union wrth ymyl y mwnt, ac mae Cadw yn nodi y gallai fod wedi sefyll unwaith o fewn beili’r castell, ei iard allanol.[[cite:cb34-cadw-illtyd]] Mae’r eglwys yn llawer hŷn na’i muriau presennol. Mae ei mynwent gron fawr yn dangos safle cynnar, a daw’r cyfeiriad cyntaf at yr eglwys mewn cerdd o’r 9fed neu’r 10fed ganrif.[[cite:cb34-cadw-illtyd-church]] Saif olion croes fynwent ganoloesol tua 10 metr i’r gogledd o’r eglwys.[[cite:cb34-cadw-illtyd-church]]"),
    ("The Stanzas of the Graves in the Black Book of Carmarthen name a grave at Llan Helet: ‘After wearing dark-brown clothes, and red, and splendid, And riding magnificent steeds with sharp spears, In llan Heledd is the grave of Owain.’[[cite:cb34-skene-beddau,bk-graves-skene]] In the Welsh of the manuscript the last line reads ‘In llan helet bet owein’.[[cite:cb34-skene-beddau]] Baring-Gould and Fisher, in The Lives of the British Saints, took this Llan Helet to be the same name as Llanhilleth.[[cite:sp-heledd-lbs]]",
     "Mae Englynion y Beddau yn Llyfr Du Caerfyrddin yn enwi bedd yn Llan Helet: ‘Gwydi gurum a choch a chein, a goruytaur maur minrein, in llan helet bet owein.’[[cite:cb34-skene-beddau,bk-graves-skene]] Yn Saesneg Skene: wedi gwisgo dillad gwinau a choch a gwych, a marchogaeth meirch mawr â gwaywffyn llym, yn Llan Heledd mae bedd Owain.[[cite:cb34-skene-beddau]] Barnodd Baring-Gould a Fisher, yn The Lives of the British Saints, mai’r un enw yw’r Llan Helet hwn â Llanhiledd.[[cite:sp-heledd-lbs]]"),
    ("The parish name keeps that older form. Although the church is dedicated to Illtud, the parish lists of the 16th and 17th centuries spell the name Llan-hyledd or Llan-hiledd, and one manuscript adds vorwyn, ‘virgin’.[[cite:sp-heledd-lbs]] Heledd is a rare name. The best known Heledd was a daughter of Cyndrwyn, who ruled the part of old Powys around Shrewsbury, and the word heledd also means a brine or salt pit.[[cite:sp-heledd-lbs]]",
     "Mae enw’r plwyf yn cadw’r ffurf hŷn honno. Er bod yr eglwys wedi’i chysegru i Illtud, mae rhestrau plwyfi’r unfed a’r ail ganrif ar bymtheg yn sillafu’r enw Llan-hyledd neu Llan-hiledd, ac mae un llawysgrif yn ychwanegu vorwyn, ‘morwyn’.[[cite:sp-heledd-lbs]] Enw prin yw Heledd. Yr Heledd enwocaf oedd merch Cyndrwyn, a reolai’r rhan o’r hen Bowys o gwmpas Amwythig, ac ystyr y gair heledd hefyd yw pwll heli neu halen.[[cite:sp-heledd-lbs]]"),
    ("Alan Wilson and Baram Blackett, in Artorius Rex Discovered, read the Owain of the verse as Owain Finddu, great-grandson of Macsen and first king of Glywysing, who died about AD 436, and they place his grave under the great mound beside Llanhilleth church.[[cite:bk-graves-early]] Their reading of the royal graves of Glamorgan and Gwent has its own page, linked below.[[cite:bk-graves-early]]",
     "Mae Alan Wilson a Baram Blackett, yn Artorius Rex Discovered, yn darllen Owain y pennill fel Owain Finddu, gor-ŵyr Macsen a brenin cyntaf Glywysing, a fu farw tua 436 OC, ac maent yn gosod ei fedd dan y twmpath mawr wrth ymyl eglwys Llanhiledd.[[cite:bk-graves-early]] Mae eu darlleniad o feddau brenhinol Morgannwg a Gwent ar ei dudalen ei hun, a’r ddolen isod.[[cite:bk-graves-early]]"),
    ("## Coxe at Lanhiddel",
     "## Coxe yn Llanhiledd"),
    ("William Coxe came this way for his Historical Tour in Monmouthshire, published in 1801. Past the meeting of the two branches of the Ebbw he climbed a steep ascent to ‘Lanhiddel’, and walked through a violent shower to the church on the summit.[[cite:cb34-coxe-lanhiddel]] He found ‘a small but ancient gothic building, constructed in the most simple form’, its bells placed under the roof with the ropes coming down into the church, and twelve old yew trees standing round it. He gave the dedication as St Ithel.[[cite:cb34-coxe-lanhiddel]]",
     "Daeth William Coxe y ffordd hon ar gyfer ei Historical Tour in Monmouthshire, a gyhoeddwyd yn 1801. Heibio i fan cyfarfod dwy gangen afon Ebwy dringodd riw serth i ‘Lanhiddel’, a cherdded drwy gawod drom at yr eglwys ar y copa.[[cite:cb34-coxe-lanhiddel]] Cafodd adeilad Gothig bychan ond hynafol, o’r ffurf symlaf, a’i glychau dan y to a’r rhaffau’n disgyn i’r eglwys, a deuddeg hen ywen yn sefyll o’i chwmpas. Rhoddodd y cysegriad fel Sant Ithel.[[cite:cb34-coxe-lanhiddel]]"),
    ("On the north-western side of the church he saw the remains of a fortified post: a small tumulus and a circular entrenchment joined to each other. Inside the entrenchment were traces of underground walls faced with hewn stone, ‘not less than nine feet thick’, and a little to the west stood a higher mound or barrow.[[cite:cb34-coxe-lanhiddel]]",
     "Ar ochr ogledd-orllewinol yr eglwys gwelodd olion amddiffynfa: twmpath bychan a ffos gron wedi’u cysylltu â’i gilydd. O fewn y ffos roedd olion muriau tanddaearol wedi’u hwynebu â cherrig nadd, dim llai na naw troedfedd o drwch, ac ychydig i’r gorllewin safai twmpath neu grug uwch.[[cite:cb34-coxe-lanhiddel]]"),
    ("The people of the parish called the fortress Castell Taliurum. They could not explain the name, but said it was neither Welsh nor English. Some read it as Castrum Italorum, ‘the camp of the Italians’, and gave the work to the Romans.[[cite:cb34-coxe-lanhiddel]] Coxe judged from his plan that it had no Roman character, and wrote that the remains ‘were probably erected by the Britons, and afterwards occupied and strengthened by the Norman conquerors of Gwent’.[[cite:cb34-coxe-lanhiddel]]",
     "Galwai pobl y plwyf yr amddiffynfa yn Gastell Taliurum. Ni allent egluro’r enw, ond dywedent nad oedd na Chymraeg na Saesneg. Darllenai rhai ef fel Castrum Italorum, ‘gwersyll yr Eidalwyr’, a rhoi’r gwaith i’r Rhufeiniaid.[[cite:cb34-coxe-lanhiddel]] Barnodd Coxe o’i gynllun nad oedd iddo gymeriad Rhufeinig, ac ysgrifennodd mai’r Brythoniaid a’i cododd yn ôl pob tebyg, ac i goncwerwyr Normanaidd Gwent ei feddiannu a’i gryfhau wedyn.[[cite:cb34-coxe-lanhiddel]]"),
    ("Cadw now records, beyond the church, the buried footings of the massive towers of Castell Taliorum, built in the 13th or 14th century.[[cite:cb34-cadw-illtyd]] The hilltop therefore holds three works close together: an early church, a motte, and a later stone castle.[[cite:cb34-cadw-illtyd]]",
     "Mae Cadw bellach yn cofnodi, y tu hwnt i’r eglwys, sylfeini claddedig tyrau anferth Castell Taliorum, a godwyd yn y 13eg neu’r 14eg ganrif.[[cite:cb34-cadw-illtyd]] Felly mae pen y bryn yn dal tri gwaith yn agos at ei gilydd: eglwys gynnar, mwnt, a chastell carreg diweddarach.[[cite:cb34-cadw-illtyd]]"),
    ("## In the Uplands of Gwynllŵg",
     "## Yn Ucheldir Gwynllŵg"),
    ("Cadw sets the motte among a series of early castles across the uplands of the old Welsh lands of Gwynllŵg and Senghenydd, all standing in similar places and named in no record. Cadw names two builders for such castles: the Welsh lords of Gwynllŵg, or the Normans pressing into the hills.[[cite:cb34-cadw-illtyd]] Gwynllŵg was the cantref between the Rhymni and the Usk. It took its name from Gwynllyw, son of King Glywys, and the name lives on as Wentloog.[[cite:cb25-lloyd-gwynllwg]]",
     "Mae Cadw yn gosod y mwnt ymhlith cyfres o gestyll cynnar ar draws ucheldir hen diroedd Cymreig Gwynllŵg a Senghennydd, pob un mewn safle tebyg a heb ei enwi mewn unrhyw gofnod. Mae Cadw yn enwi dau adeiladydd i gestyll o’r fath: arglwyddi Cymreig Gwynllŵg, neu’r Normaniaid wrth wthio i’r bryniau.[[cite:cb34-cadw-illtyd]] Gwynllŵg oedd y cantref rhwng afon Rhymni ac afon Wysg. Cymerodd ei enw o Wynllyw, mab y Brenin Glywys, ac mae’r enw’n fyw o hyd yn Wentloog.[[cite:cb25-lloyd-gwynllwg]]"),
    ("In the 11th century Caradog ap Gruffydd ap Rhydderch held Gwynllŵg and Upper Gwent, and in 1072 he slew Maredudd ab Owain of Deheubarth in a battle on the banks of the Rhymni.[[cite:cf-gwyn-lloyd-v2]] His line held on. His grandson Morgan ab Owain made himself lord of Caerleon in the confusion after 1136, and in 1154 Henry II recognised him as lord of Caerleon.[[cite:cb25-lloyd-morgan,cf-gwyn-dwb-morgan]]",
     "Yn yr 11eg ganrif daliai Caradog ap Gruffudd ap Rhydderch Wynllŵg a Gwent Uwch Coed, ac yn 1072 lladdodd Faredudd ab Owain o Ddeheubarth mewn brwydr ar lannau afon Rhymni.[[cite:cf-gwyn-lloyd-v2]] Daliodd ei linach ei thir. Gwnaeth ei ŵyr Morgan ab Owain ei hun yn arglwydd Caerllion yn nryswch y blynyddoedd wedi 1136, ac yn 1154 cydnabu Harri II ef yn arglwydd Caerllion.[[cite:cb25-lloyd-morgan,cf-gwyn-dwb-morgan]]"),
    ("After Morgan died in 1158 his brother Iorwerth ab Owain held Caerleon, and won its keep back on 21 July 1173. Iorwerth’s son Hywel was one of six men who kept the castles of Glamorgan and Gwynllŵg for the king in 1184–5.[[cite:cf-gwyn-dwb-morgan,cf-gwyn-lloyd-v2]] In 1179 Hywel ab Iorwerth founded the abbey of Caerleon, or Llantarnam, and through it the white monks gained a footing in the highland pastures of Gwynllŵg around Mynydd Islwyn.[[cite:cf-gwyn-lloyd-v2]] Cadw’s listing gives the rebuilding of St Illtyd’s church in the late 12th century to the Cistercians, the white monks.[[cite:cb34-cadw-illtyd-church]]",
     "Wedi i Forgan farw yn 1158 daliodd ei frawd Iorwerth ab Owain Gaerllion, ac enillodd ei gorthwr yn ôl ar 21 Gorffennaf 1173. Roedd Hywel fab Iorwerth yn un o chwech a gadwai gestyll Morgannwg a Gwynllŵg dros y brenin yn 1184–5.[[cite:cf-gwyn-dwb-morgan,cf-gwyn-lloyd-v2]] Yn 1179 sefydlodd Hywel ab Iorwerth abaty Caerllion, neu Lantarnam, a thrwyddo cafodd y mynaich gwynion droedle ym mhorfeydd ucheldir Gwynllŵg o gwmpas Mynydd Islwyn.[[cite:cf-gwyn-lloyd-v2]] Mae rhestriad Cadw yn priodoli ailgodi eglwys Sant Illtud ddiwedd y 12fed ganrif i’r Sistersiaid, y mynaich gwynion.[[cite:cb34-cadw-illtyd-church]]"),
    ("Hywel’s son Morgan ap Hywel lost Caerleon to William Marshal in 1217 but kept his hold on Machen castle. He died a little before 15 March 1248, holding the commotes of Edlygion in Gwynllŵg and Llebenydd in Gwent, and his grandson Maredudd followed him at Machen.[[cite:cf-gwyn-dwb-morgan,cf-gwyn-lloyd-v2]] Cadw compares the hilltop at Llanhilleth with nearby Mynyddislwyn, where an early church likewise stands beside the castle sites that followed it; Cadw lists the motte there as Twyn Tudor (MM035).[[cite:cb34-cadw-illtyd]] Wilson and Blackett give the mound beside the church at Mynyddislwyn to Tewdwr Mawr, son of Emrys Wledig.[[cite:bk-graves-early]]",
     "Collodd mab Hywel, Morgan ap Hywel, Gaerllion i William Marshal yn 1217 ond cadwodd ei afael ar gastell Machen. Bu farw ychydig cyn 15 Mawrth 1248, yn dal cymydau Edlygion yng Ngwynllŵg a Llebenydd yng Ngwent, a’i ŵyr Maredudd a’i dilynodd ym Machen.[[cite:cf-gwyn-dwb-morgan,cf-gwyn-lloyd-v2]] Mae Cadw yn cymharu pen y bryn yn Llanhiledd â Mynyddislwyn gerllaw, lle mae eglwys gynnar hefyd yn sefyll wrth safleoedd y cestyll a’i dilynodd; mae Cadw yn rhestru’r mwnt yno fel Twyn Tudur (MM035).[[cite:cb34-cadw-illtyd]] Mae Wilson a Blackett yn rhoi’r twmpath wrth eglwys Mynyddislwyn i Dewdwr Mawr, mab Emrys Wledig.[[cite:bk-graves-early]]"),
    ("## Upper Gwent and Abergavenny",
     "## Gwent Uwch Coed ac Abergafenni"),
    ("In later centuries the parish was reckoned in the hundred of Abergavenny, and its living was in the gift of the Earl of Abergavenny.[[cite:cb34-lewis-llanhileth]] Abergavenny was the centre of the lordship of Gwent Uwch Coed, or Overwent, where William Rufus had settled Hamelin of Ballon.[[cite:cf-guco-lloyd-v2]] Upper Gwent had its own Welsh lords, among them Seisyll ap Dyfnwal, who married Gwladus, sister of the Lord Rhys.[[cite:cf-guco-lloyd-v2]]",
     "Mewn canrifoedd diweddarach cyfrifid y plwyf yng nghantref Abergafenni, ac roedd ei fywoliaeth yn rhodd Iarll Abergafenni.[[cite:cb34-lewis-llanhileth]] Abergafenni oedd canolfan arglwyddiaeth Gwent Uwch Coed, lle gosododd Wiliam Rufus Hamelin o Ballon.[[cite:cf-guco-lloyd-v2]] Roedd gan Went Uwch Coed ei harglwyddi Cymreig ei hun, yn eu plith Seisyll ap Dyfnwal, a briododd Wladus, chwaer yr Arglwydd Rhys.[[cite:cf-guco-lloyd-v2]]"),
    ("## The Church through the Centuries",
     "## Yr Eglwys ar Hyd y Canrifoedd"),
    ("Much of the church was rebuilt about 1500, and Cadw dates its saddleback west tower and its barrel roofs to that work.[[cite:cb34-cadw-illtyd-church]] It was restored in 1888–91 by Middleton, Prothero and Phillot of Cheltenham, who renewed the windows and put back the stone-tiled roof in place of red pantiles.[[cite:cb34-cadw-illtyd-church]] Inside are an eroded medieval font and memorials of the 18th and early 19th centuries, among them one to Joseph Needham, agent to the Beaufort Ironworks, who died in 1819.[[cite:cb34-cadw-illtyd-church]]",
     "Ailgodwyd llawer o’r eglwys tua 1500, ac mae Cadw yn dyddio’i thŵr talcen gorllewinol a’i thoeau casgen i’r gwaith hwnnw.[[cite:cb34-cadw-illtyd-church]] Fe’i hadferwyd yn 1888–91 gan Middleton, Prothero a Phillot o Cheltenham, a adnewyddodd y ffenestri a rhoi’r to teils carreg yn ôl yn lle teils coch.[[cite:cb34-cadw-illtyd-church]] Y tu mewn mae bedyddfaen canoloesol treuliedig a chofebion o’r 18fed ganrif a dechrau’r 19eg, yn eu plith un i Joseph Needham, asiant Gwaith Haearn Beaufort, a fu farw yn 1819.[[cite:cb34-cadw-illtyd-church]]"),
    ("Coal changed the valley. Samuel Lewis, in 1848, counted 662 people in a parish of 1,750 acres and noted that coal was worked there; the rectory was valued in the king’s books at £7 15s 7½d.[[cite:cb34-lewis-llanhileth]] The mines came close to taking the church. It closed in the 1930s because of subsidence from the coal workings, reopened in 1943, and closed again in 1957 for opencast mining all around it. When the opencast work stopped in 1962 the building had decayed badly, and it closed for good.[[cite:cb34-cadw-illtyd-church]]",
     "Glo a newidiodd y cwm. Yn 1848 cyfrifodd Samuel Lewis 662 o bobl mewn plwyf o 1,750 erw, a nododd fod glo yn cael ei gloddio yno; prisiwyd y rheithoriaeth yn llyfrau’r brenin yn £7 15s 7½c.[[cite:cb34-lewis-llanhileth]] Bu bron i’r pyllau gymryd yr eglwys. Fe’i caewyd yn y 1930au oherwydd ymsuddiant o’r gweithfeydd glo, fe’i hailagorwyd yn 1943, a’i chau eto yn 1957 oherwydd y glo brig o’i chwmpas. Pan ddaeth y gwaith glo brig i ben yn 1962 roedd yr adeilad wedi dirywio’n ddrwg, a chaewyd ef am byth.[[cite:cb34-cadw-illtyd-church]]"),
    ("That was not the end. The church passed into private hands in 1984, was then acquired by Blaenau Gwent Borough Council and fully restored, and it is now open to visitors and used for concerts. Cadw lists it at Grade II* as a well-preserved medieval parish church.[[cite:cb34-cadw-illtyd-church]]",
     "Nid dyna’r diwedd. Aeth yr eglwys i ddwylo preifat yn 1984, yna fe’i prynwyd gan Gyngor Bwrdeistref Blaenau Gwent a’i hadfer yn llwyr, ac mae bellach ar agor i ymwelwyr ac yn cael ei defnyddio ar gyfer cyngherddau. Mae Cadw yn ei rhestru yn Radd II* fel eglwys blwyf ganoloesol mewn cyflwr da.[[cite:cb34-cadw-illtyd-church]]"),
    ("## A Ridge of Many Ages",
     "## Crib Llawer Oes"),
    ("The ridge above the Ebbw keeps its layers in one place: a circular churchyard, a church dedicated to Illtud and first named in a poem of the 9th or 10th century, a castle mound of the Middle Ages and the buried towers of Castell Taliorum.[[cite:cb34-cadw-illtyd,cb34-cadw-illtyd-church]] Through the age of coal and the opencast years the mound kept its shape. It still rises beside the restored church, above the valley that the lords of Gwynllŵg once held.[[cite:cb34-cadw-illtyd,cf-gwyn-dwb-morgan]]",
     "Mae’r grib uwchben afon Ebwy yn cadw ei haenau mewn un man: mynwent gron, eglwys wedi’i chysegru i Illtud ac a enwir gyntaf mewn cerdd o’r 9fed neu’r 10fed ganrif, twmpath castell o’r Oesoedd Canol a thyrau claddedig Castell Taliorum.[[cite:cb34-cadw-illtyd,cb34-cadw-illtyd-church]] Drwy oes y glo a blynyddoedd y glo brig cadwodd y twmpath ei siâp. Mae’n dal i godi wrth ymyl yr eglwys a adferwyd, uwchben y cwm a ddaliai arglwyddi Gwynllŵg gynt.[[cite:cb34-cadw-illtyd,cf-gwyn-dwb-morgan]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> person-illtud.html | Illtud",
     "-> person-illtud.html | Illtud"),
    ("-> person-heledd.html | Heledd, daughter of Cyndrwyn",
     "-> person-heledd.html | Heledd, merch Cyndrwyn"),
    ("-> story-royal-graves-of-glamorgan.html | The royal graves of Glamorgan",
     "-> story-royal-graves-of-glamorgan.html | Beddau brenhinol Morgannwg"),
    ("-> place-cantref-gwynllwg.html | The cantref of Gwynllŵg",
     "-> place-cantref-gwynllwg.html | Cantref Gwynllŵg"),
    ("-> place-cantref-gwent-uwch-coed.html | Gwent Uwch Coed",
     "-> place-cantref-gwent-uwch-coed.html | Gwent Uwch Coed"),
    ("-> person-morgan-ab-owain.html | Morgan ab Owain, lord of Caerleon",
     "-> person-morgan-ab-owain.html | Morgan ab Owain, arglwydd Caerllion"),
    ("-> place-caerleon-castle.html | Caerleon Castle",
     "-> place-caerleon-castle.html | Castell Caerllion"),
    ("-> place-abergavenny-castle.html | Abergavenny Castle",
     "-> place-abergavenny-castle.html | Castell Abergafenni"),
])

# ---------- tinboeth-castle ----------
# ---------- Tinboeth Castle ----------
# Fragment for src/place_long_castle_b34.py (uses b33-style helpers: _s, _page, _AO, _BHO, _SAM, _CADW, _LLOYD,
# _LEWIS, _LLOYD1_URL, _LLOYD2_URL). Every new source opened and read on 25 December 2026.
_s("cb34-cadw-tinboeth", "Cadw", "Cadw", "Castell Tinboeth: scheduled monument RD038", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Castell Tinboeth’, number RD038, as a defensive site, a hillfort of "
   "the prehistoric period, in the community of Llanbadarn Fynydd, Powys.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Castell Tinboeth’, rhif RD038, yn safle amddiffynnol, "
   "bryngaer o’r cyfnod cynhanesyddol, yng nghymuned Llanbadarn Fynydd, Powys.",
   _SAM + "1918")
_s("cb34-cpat-tinboeth", "CPAT, Radnor Castles", "YACP, Cestyll Maesyfed",
   "Radnor Castles: a short guide to Castell Tinboeth and New Radnor castles",
   "Caroline Earwood and Neville Townsend for the Clwyd-Powys Archaeological Trust, Education Guides",
   "Caroline Earwood a Neville Townsend dros Ymddiriedolaeth Archaeolegol Clwyd-Powys, canllawiau addysg",
   "Castell Tinboeth lies on the bank of the river Ithon about a mile north of Llananno church; the medieval castle "
   "is set within an Iron Age hillfort, roughly circular and about 100 metres in diameter; the rampart, of stone and "
   "earth, broadens out on the east side and the entrance lies to the south-east; a ditch inside the rampart was "
   "quarried for the bank, and was deepened in the medieval period to get stone for the castle; the castle was "
   "probably built in the late 13th century by the Mortimers, and may have been built by Maud, wife of Roger Mortimer, "
   "after his death in 1282, when the Mortimer castle at Cymaron appears to have gone out of use; the hillfort "
   "defences formed the bailey or outer ward; the inner ward had a stone curtain wall, entered at the north-east "
   "corner through a gatehouse about 8 metres square; the stone walls are now banks of rubble; the inner ward is "
   "further protected by a deep ditch. Access: grid reference SO09017544, on a hill immediately east of the A483 "
   "Newtown to Llandrindod Wells road, above the Ithon; a footpath climbs steeply from the road just before Llananno "
   "bridge; about 15 minutes each way.",
   "Saif Castell Tinboeth ar lan afon Ieithon tua milltir i’r gogledd o eglwys Llananno; mae’r castell canoloesol o "
   "fewn bryngaer o Oes yr Haearn, yn grwn fwy neu lai a thua 100 metr ar draws; mae’r rhagfur, o garreg a phridd, yn "
   "lledu ar yr ochr ddwyreiniol a’r fynedfa i’r de-ddwyrain; cloddiwyd ffos y tu mewn i’r rhagfur am ddeunydd y "
   "clawdd, a’i dyfnhau yn yr Oesoedd Canol i gael carreg i’r castell; codwyd y castell, yn ôl pob tebyg, ar ddiwedd "
   "y 13eg ganrif gan y Mortimeriaid, efallai gan Maud, gwraig Roger Mortimer, wedi ei farw yn 1282, pan aeth castell "
   "Cymaron allan o ddefnydd; amddiffynfeydd y fryngaer oedd y beili neu’r ward allanol; roedd gan y ward fewnol "
   "lenfur carreg, a phorthdy tua 8 metr wrth 8 metr yn y gornel ogledd-ddwyreiniol; twmpathau o rwbel yw’r muriau bellach; "
   "mae ffos ddofn o amgylch y ward fewnol. Mynediad: cyfeirnod grid SO09017544, ar fryn yn union i’r dwyrain o "
   "ffordd yr A483 rhwng y Drenewydd a Llandrindod, uwchben Ieithon; llwybr serth o’r ffordd ger pont Llananno; tua "
   "15 munud bob ffordd.",
   "https://cpat.org.uk/wp-content/uploads/2018/12/Clwyd-Powys-Archaeological-Trust-Education-Guides-Radnor-Castles.pdf")
_s("cb34-williams-dynbod", "Williams, History of Radnorshire", "Williams, History of Radnorshire",
   "The History of Radnorshire, pp. 97, 185–191: Llanbadarn Fynydd and Llananno",
   "Jonathan Williams (Tenby: R. Mason, 1859); Internet Archive",
   "Jonathan Williams (Dinbych-y-pysgod: R. Mason, 1859); Internet Archive",
   "p. 97: Llanbadarn Fynydd and Llananno lay ‘within the manor of Y Gire’ in the lordship of Cantref Moelynaidd "
   "(Maelienydd); p. 185: Llanbadarn Fynydd held part of the lordship of Ywgre, part of the paramount manor of "
   "Cantref Moelynaidd; pp. 189–190 (Llananno): Evan Stephens, land-surveyor of Presteigne, owned ‘the site of Castle "
   "Dynbod’; ‘This strong and once impregnable fortress stood on the summit, and at the northern extremity, of a high "
   "hill called Crugyn, having a steep and inaccessible precipice towards the river Ieithon’; it occupied an area of "
   "180 feet in circumference; the foundations of the outer walls showed ‘a quadrangular base, with massy towers on "
   "the angles’; on the east stood a fragment of the outer wall 18 feet high and 12 feet thick, projecting over its "
   "base; other fragments weighing several tons lay in the moat; a deep foss enclosed a circular yard of 210 paces, "
   "once strengthened by a stone wall; three parallel entrenchments cut deep in the rock on the eastern slope and "
   "three more a few paces to the south-east guarded the easier approach; in front, tumuli and hillocks ‘resembling "
   "ancient places of interment after some sanguinary contest’; the fortress ‘was taken and demolished by Llewelyn ab "
   "Gruffudd, Prince of Wales, in the course of his expedition into this country against Roger Mortimer’ (the year is "
   "misprinted ‘1640’ on p. 190); the name is written Dynbod, Dinboeth and Daybod, Dynbod meaning ‘a fortified "
   "mansion’ and Dinboeth ‘an inflamed fortress’; p. 191: the parish also holds Ty-yn-y-bwlch, on an almost "
   "inaccessible rock in a narrow defile over the Ieithon, which tradition makes one of the residences of the "
   "descendants of Elystan Glodrydd.",
   "t. 97: roedd Llanbadarn Fynydd a Llananno ‘o fewn maenor Y Gire’ yn arglwyddiaeth Cantref Maelienydd; t. 185: "
   "roedd rhan o Lanbadarn Fynydd yn arglwyddiaeth Ywgre; tt. 189–190 (Llananno): Evan Stephens, tirfesurydd o "
   "Lanandras, oedd biau ‘safle Castell Dynbod’; safai’r gaer gref ar gopa a phen gogleddol bryn uchel o’r enw Crugyn, "
   "â dibyn serth tuag at afon Ieithon; 180 troedfedd o gylchedd; sylfaen bedairochrog â thyrau cedyrn ar y corneli; "
   "darn o’r mur allanol 18 troedfedd o uchder a 12 troedfedd o drwch ar y dwyrain; darnau o sawl tunnell yn y ffos; "
   "ffos ddofn o amgylch iard gron o 210 cam, â mur carreg gynt; tair ffos gyfochrog wedi’u torri yn y graig ar y "
   "llethr dwyreiniol a thair arall i’r de-ddwyrain; twmpathau o’i blaen fel beddau wedi brwydr waedlyd; fe’i "
   "cipiwyd a’i dymchwel gan Lywelyn ap Gruffudd, Tywysog Cymru, yn ei ymgyrch yn erbyn Roger Mortimer (camargraffwyd "
   "y flwyddyn yn ‘1640’ ar d. 190); ysgrifennid yr enw Dynbod, Dinboeth a Daybod, Dynbod yn ‘blasty caerog’ a "
   "Dinboeth yn ‘gaer ar dân’; t. 191: Ty-yn-y-bwlch, ar graig mewn ceunant cul uwchben Ieithon, un o gartrefi "
   "disgynyddion Elystan Glodrydd yn ôl traddodiad.",
   _AO + "historyradnorsh00willgoog")
_s("cb34-davies-dinbod", "Davies, Radnorshire", "Davies, Radnorshire",
   "Radnorshire (Cambridge County Geographies), pp. 119–120 and 146",
   "Lewis Davies (Cambridge: Cambridge University Press, 1912); Internet Archive",
   "Lewis Davies (Caergrawnt: Gwasg Prifysgol Caergrawnt, 1912); Internet Archive",
   "pp. 119–120: ‘Another castle on the Ithon is that of Dinbod … It vies with Carreg-cennen of Carmarthenshire or "
   "Harlech of Merionethshire in wildness of situation, for it is built on Crogen Hill, 1250 feet above sea-level, "
   "immediately overlooking the steep banks of the river. It was practically destroyed by Llewelyn ap Gruffydd in "
   "1260, but up to the beginning of the nineteenth century a portion of its keep was still standing’; the book "
   "carries photographs of the ‘Ruins of Dinbod Castle’ (p. 119) and ‘Dinbod Castle Moat, Llanano’ (p. 145); p. 146: "
   "‘Llanano, on the Ithon ten miles north-west of Rhayader, has the ruins of Dinbod Castle.’",
   "tt. 119–120: castell arall ar Ieithon yw Dinbod; mae’n cystadlu â Charreg Cennen yn sir Gaerfyrddin neu Harlech "
   "ym Meirionnydd am wylltineb ei safle, gan ei fod ar Fryn Crogen, 1250 troedfedd uwchben y môr, yn union uwchben "
   "glannau serth yr afon; fe’i dinistriwyd fwy neu lai gan Lywelyn ap Gruffudd yn 1260, ond safai rhan o’i orthwr hyd "
   "ddechrau’r bedwaredd ganrif ar bymtheg; lluniau o ‘Adfeilion Castell Dinbod’ (t. 119) a ‘Ffos Castell Dinbod, "
   "Llananno’ (t. 145); t. 146: mae adfeilion Castell Dinbod yn Llananno, ar Ieithon ddeng milltir i’r gogledd-orllewin "
   "o Raeadr.",
   _AO + "radnorshire00daviuoft")
_s("cb34-lloyd-cantref", "Lloyd, History of Wales, vol. I", "Lloyd, History of Wales, cyf. I",
   "A History of Wales, vol. I, p. 255: the cantref of Maelienydd", *_LLOYD,
   "p. 255: the cantref of Maelienydd extended ‘from the Teme to Radnor Forest and the neighbourhood of Llandrindod’; "
   "the Ieithon was its principal river, ‘winding its way south through miles of gorse-clad moor and upland "
   "pasture’; from an early period it was divided into three commotes named from the principal royal residences in "
   "them: Rhiwlallt along the Lugg, the ‘swydd’ of Buddugre, the northern portion of the cantref, whose centre, the "
   "‘Hill of Victory’, was on the banks of the Ieithon, and the ‘swydd’ of Dinieithon, the southern limb, named from "
   "the fortress of Cefnllys.",
   "t. 255: ymestynnai cantref Maelienydd o afon Tefeidiad i Fforest Clud a chyffiniau Llandrindod; Ieithon oedd ei "
   "brif afon, yn ymdroelli tua’r de drwy filltiroedd o rostir eithinog a phorfa fynydd; o gyfnod cynnar fe’i "
   "rhannwyd yn dri chwmwd a enwyd ar ôl y prif lysoedd ynddynt: Rhiwlallt ar hyd afon Llugwy, ‘swydd’ Buddugre, rhan "
   "ogleddol y cantref, a’i chanol, ‘Bryn y Fuddugoliaeth’, ar lannau Ieithon, a ‘swydd’ Dinieithon, y rhan ddeheuol, "
   "a enwyd ar ôl caer Cefn-llys.",
   _LLOYD1_URL)
_s("cb34-lloyd-mortimer", "Lloyd, History of Wales, vol. II", "Lloyd, History of Wales, cyf. II",
   "A History of Wales, vol. II, pp. 479, 580, 585 and 713: the Mortimers and Maelienydd", *_LLOYD,
   "p. 479: in 1144 Hugh Mortimer of Wigmore regained Maelienydd and Elfael; p. 580: in 1195 Roger Mortimer, "
   "returned from exile, attacked Maelienydd and rebuilt the castle of Cymaron; p. 585: the seizure of Cymaron had "
   "deprived the sons of Cadwallon, Maelgwn and Hywel, of a substantial part of their inheritance, and the death of "
   "Maelgwn in 1197 was a further blow to Welsh power in the district; p. 713: of the Breos heiresses, Matilda "
   "‘enriched her husband, Roger Mortimer, with Radnor’; in 1246 Roger, son of Ralph Mortimer, came into his father’s "
   "border manors, which, with Maelienydd, Gwerthrynion and Radnor, were raising the family towards the title of Earl "
   "of March.",
   "t. 479: yn 1144 adenillodd Hugh Mortimer o Wigmore Faelienydd ac Elfael; t. 580: yn 1195 ymosododd Roger "
   "Mortimer, wedi dychwelyd o alltudiaeth, ar Faelienydd ac ailgodi castell Cymaron; t. 585: amddifadodd cipio "
   "Cymaron feibion Cadwallon, Maelgwn a Hywel, o ran fawr o’u hetifeddiaeth, a bu marw Maelgwn yn 1197 yn ergyd "
   "bellach i rym y Cymry yn yr ardal; t. 713: cyfoethogodd Matilda, un o aeresau Breos, ei gŵr Roger Mortimer â "
   "Maesyfed; yn 1246 daeth Roger, mab Ralph Mortimer, i faenorau ei dad ar y ffin, a godai’r teulu, gyda "
   "Maelienydd, Gwrtheyrnion a Maesyfed, tua theitl Iarll y Mers.",
   _LLOYD2_URL)
_s("cb34-lloyd-cadwallon", "Lloyd, History of Wales, vol. II", "Lloyd, History of Wales, cyf. II",
   "A History of Wales, vol. II, p. 567: the death of Cadwallon ap Madog, 1179", *_LLOYD,
   "p. 567: in 1179 Cadwallon ap Madog had been succeeded in Maelienydd by his son Maelgwn; Cadwallon ‘had been "
   "killed by certain followers of Roger, the heir to the Mortimer estates, as he was returning from the king’s "
   "presence under the protection of a royal safe-conduct’; ‘some of the offenders were put to death and others "
   "forced to seek refuge in the woods, while Roger himself was cast into prison’.",
   "t. 567: yn 1179 dilynwyd Cadwallon ap Madog ym Maelienydd gan ei fab Maelgwn; lladdwyd Cadwallon gan rai o "
   "ddilynwyr Roger, etifedd ystadau Mortimer, wrth iddo ddychwelyd o ŵydd y brenin dan nawdd brenhinol; rhoddwyd rhai "
   "o’r troseddwyr i farwolaeth, gyrrwyd eraill i guddio yn y coedwigoedd, a bwriwyd Roger ei hun i garchar.",
   _LLOYD2_URL)
_s("cb34-lewis-llanano", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llanano and Llanbadarn-Vynydd", *_LEWIS,
   "Llanano: a parish in the hundreds of Knighton and Rhaiadr, county of Radnor, 12½ miles west of Knighton, with "
   "329 inhabitants; the turnpike-road from Builth to Newtown passes through the parish a little to the east of the "
   "church; the church, dedicated to St Wonno or Anno, is ‘beautifully situated on the bank of the river Ithon’. "
   "Llanbadarn-Vynydd: on the banks of the Ithon, in a mountainous district; the mountains ‘afford pasturage to "
   "numerous flocks of sheep’.",
   "Llananno: plwyf yng nghantrefi Trefyclo a Rhaeadr, sir Faesyfed, 12½ milltir i’r gorllewin o Drefyclo, â 329 o "
   "drigolion; mae’r ffordd dyrpeg o Lanfair-ym-Muallt i’r Drenewydd yn mynd drwy’r plwyf ychydig i’r dwyrain o’r "
   "eglwys; mae’r eglwys, i Sant Wonno neu Anno, ‘mewn safle hardd ar lan afon Ieithon’. Llanbadarn Fynydd: ar lannau "
   "Ieithon, mewn ardal fynyddig; mae’r mynyddoedd yn borfa i ddiadelloedd niferus o ddefaid.",
   _BHO + "pp473-478")

LONG["tinboeth-castle"] = _page([
    ("Castell Tinboeth stands on a high hill above the river Ithon, about a mile north of Llananno church, in the old Welsh land of Maelienydd.[[cite:cb34-cpat-tinboeth,cb34-lloyd-cantref]] Its builders set a stone castle inside an Iron Age hillfort about 100 metres across, so that the old rampart became the outer ward of the new fortress.[[cite:cb34-cpat-tinboeth]] The fortress on this hill was thrown down by Llywelyn ap Gruffudd, Prince of Wales, in his war against Roger Mortimer.[[cite:cb34-williams-dynbod,cb34-davies-dinbod]]",
     "Saif Castell Tinboeth ar fryn uchel uwchben afon Ieithon, tua milltir i’r gogledd o eglwys Llananno, yn hen wlad Gymreig Maelienydd.[[cite:cb34-cpat-tinboeth,cb34-lloyd-cantref]] Gosododd ei adeiladwyr gastell carreg y tu mewn i fryngaer o Oes yr Haearn tua 100 metr ar draws, fel y daeth yr hen ragfur yn ward allanol i’r gaer newydd.[[cite:cb34-cpat-tinboeth]] Taflwyd y gaer ar y bryn hwn i lawr gan Lywelyn ap Gruffudd, Tywysog Cymru, yn ei ryfel yn erbyn Roger Mortimer.[[cite:cb34-williams-dynbod,cb34-davies-dinbod]]"),
    ("|| Stands | On a hill above the Ithon, about a mile north of Llananno church[[cite:cb34-cpat-tinboeth]]",
     "|| Saif | Ar fryn uwchben Ieithon, tua milltir i’r gogledd o eglwys Llananno[[cite:cb34-cpat-tinboeth]]"),
    ("|| Kind | A stone castle with a gatehouse, inside an Iron Age hillfort[[cite:cb34-cpat-tinboeth,tcr-cadw-tinboeth]]",
     "|| Math | Castell carreg â phorthdy, o fewn bryngaer o Oes yr Haearn[[cite:cb34-cpat-tinboeth,tcr-cadw-tinboeth]]"),
    ("|| Other names | Dinboeth, Dynbod, Dinbod[[cite:cb34-williams-dynbod,cb34-davies-dinbod]]",
     "|| Enwau eraill | Dinboeth, Dynbod, Dinbod[[cite:cb34-williams-dynbod,cb34-davies-dinbod]]"),
    ("|| Taken | By Llywelyn ap Gruffudd, Prince of Wales[[cite:cb34-williams-dynbod,cb34-davies-dinbod]]",
     "|| Cipiwyd | Gan Lywelyn ap Gruffudd, Tywysog Cymru[[cite:cb34-williams-dynbod,cb34-davies-dinbod]]"),
    ("|| Protected | A scheduled monument (Cadw RD038)[[cite:cb34-cadw-tinboeth]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw RD038)[[cite:cb34-cadw-tinboeth]]"),
    ("## A Fortress on the Ithon",
     "## Caer ar Ieithon"),
    ("Jonathan Williams, the historian of Radnorshire, called it Castle Dynbod. He placed it on the summit and northern end of a high hill called Crugyn, with a steep precipice falling to the river.[[cite:cb34-williams-dynbod]] Lewis Davies, writing in 1912, named the hill Crogen and gave its height as 1,250 feet above the sea. For wildness of setting he set the castle beside Carreg Cennen and Harlech.[[cite:cb34-davies-dinbod]]",
     "Galwodd Jonathan Williams, hanesydd sir Faesyfed, ef yn Gastell Dynbod. Fe’i gosododd ar gopa a phen gogleddol bryn uchel o’r enw Crugyn, â dibyn serth yn disgyn i’r afon.[[cite:cb34-williams-dynbod]] Enwodd Lewis Davies, yn ysgrifennu yn 1912, y bryn yn Grogen, a rhoi ei uchder yn 1,250 troedfedd uwchben y môr. Am wylltineb ei safle gosododd y castell wrth ymyl Carreg Cennen a Harlech.[[cite:cb34-davies-dinbod]]"),
    ("The name was written in more than one way. Williams found Dynbod, Dinboeth and Daybod. He read Dynbod as ‘a fortified mansion’ and Dinboeth as ‘an inflamed fortress’, a burning fort.[[cite:cb34-williams-dynbod]] Lewis Davies wrote it Dinbod.[[cite:cb34-davies-dinbod]] Cadw lists the monument today as Castell Tinboeth.[[cite:cb34-cadw-tinboeth]]",
     "Ysgrifennid yr enw mewn mwy nag un ffordd. Cafodd Williams Dynbod, Dinboeth a Daybod. Darllenodd Dynbod fel ‘plasty caerog’ a Dinboeth fel ‘caer ar dân’.[[cite:cb34-williams-dynbod]] Dinbod yw ffurf Lewis Davies.[[cite:cb34-davies-dinbod]] Mae Cadw yn rhestru’r heneb heddiw fel Castell Tinboeth.[[cite:cb34-cadw-tinboeth]]"),
    ("Below the hill runs the road from Builth to Newtown, and close to it stands the church of Llananno, on the bank of the Ithon.[[cite:cb34-lewis-llanano]] Today a footpath climbs steeply from the A483 near Llananno bridge, through a wood and up the field edges to the castle, a walk of about 15 minutes each way.[[cite:cb34-cpat-tinboeth]]",
     "Islaw’r bryn rhed y ffordd o Lanfair-ym-Muallt i’r Drenewydd, ac yn agos ati saif eglwys Llananno, ar lan Ieithon.[[cite:cb34-lewis-llanano]] Heddiw mae llwybr yn dringo’n serth o’r A483 ger pont Llananno, drwy goedwig ac i fyny ymylon y caeau i’r castell, taith o tua 15 munud bob ffordd.[[cite:cb34-cpat-tinboeth]]"),
    ("## The Land of Maelienydd",
     "## Gwlad Maelienydd"),
    ("Maelienydd was a cantref of upland Wales, stretching from the Teme to Radnor Forest and the country round Llandrindod. The Ithon was its chief river, winding south, in J. E. Lloyd’s words, ‘through miles of gorse-clad moor and upland pasture’.[[cite:cb34-lloyd-cantref]] It had three commotes, each named from a royal seat: Rhiwlallt on the Lugg, Dinieithon in the south around Cefnllys, and Buddugre in the north, whose ‘Hill of Victory’ stood on the banks of the Ithon.[[cite:cb34-lloyd-cantref]]",
     "Cantref o ucheldir Cymru oedd Maelienydd, yn ymestyn o afon Tefeidiad i Fforest Clud a’r wlad o amgylch Llandrindod. Ieithon oedd ei brif afon, yn ymdroelli tua’r de, yng ngeiriau J. E. Lloyd, ‘drwy filltiroedd o rostir eithinog a phorfa fynydd’.[[cite:cb34-lloyd-cantref]] Roedd ganddo dri chwmwd, pob un wedi’i enwi ar ôl llys brenhinol: Rhiwlallt ar afon Llugwy, Dinieithon yn y de o amgylch Cefn-llys, a Buddugre yn y gogledd, a’i ‘Bryn y Fuddugoliaeth’ ar lannau Ieithon.[[cite:cb34-lloyd-cantref]]"),
    ("Tinboeth belonged to that northern country. Williams placed both Llananno and Llanbadarn Fynydd within the manor of Y Gire, part of the old lordship of the cantref.[[cite:cb34-williams-dynbod]] The hills here are high and open, and in Samuel Lewis’s day they gave pasture to great flocks of sheep.[[cite:cb34-lewis-llanano]]",
     "I’r wlad ogleddol honno y perthynai Tinboeth. Gosododd Williams Lananno a Llanbadarn Fynydd o fewn maenor Y Gire, rhan o hen arglwyddiaeth y cantref.[[cite:cb34-williams-dynbod]] Mae’r bryniau yma’n uchel ac agored, ac yn nyddiau Samuel Lewis rhoddent borfa i ddiadelloedd mawr o ddefaid.[[cite:cb34-lewis-llanano]]"),
    ("The rulers of Maelienydd came from the line of Elystan Glodrydd, ‘the Renowned’, whose family is one of the Five Royal Tribes of Wales.[[cite:r3b-wcd-elystan]] Through his descendant Madog ab Idnerth, who died in 1140, sprang the princes of Maelienydd and of Elfael.[[cite:cf-mael-lloyd-v2a]] In the same parish of Llananno, on a rock above a narrow pass of the Ithon, stood Ty-yn-y-bwlch, remembered as one of the homes of Elystan’s descendants.[[cite:cb34-williams-dynbod]]",
     "Deuai llywodraethwyr Maelienydd o linach Elystan Glodrydd, y mae ei deulu’n un o Bum Llwyth Brenhinol Cymru.[[cite:r3b-wcd-elystan]] O’i ddisgynnydd Madog ab Idnerth, a fu farw yn 1140, y tarddodd tywysogion Maelienydd ac Elfael.[[cite:cf-mael-lloyd-v2a]] Yn yr un plwyf, Llananno, ar graig uwchben bwlch cul ar Ieithon, safai Ty-yn-y-bwlch, a gofir fel un o gartrefi disgynyddion Elystan.[[cite:cb34-williams-dynbod]]"),
    ("## Cadwallon ap Madog and His Sons",
     "## Cadwallon ap Madog a’i Feibion"),
    ("The Mortimers of Wigmore wanted this land, and Madog’s sons paid dearly for holding it. Hywel and Cadwgan were slain in 1142; in 1144 Hugh Mortimer won back Maelienydd and Elfael, and in 1146 he killed a third son, Maredudd. The other two, Cadwallon and Einion, lived to rule Maelienydd and Elfael.[[cite:cb34-lloyd-mortimer,cf-mael-lloyd-v2a]]",
     "Roedd Mortimeriaid Wigmore yn chwennych y tir hwn, a thalodd meibion Madog yn ddrud am ei ddal. Lladdwyd Hywel a Chadwgan yn 1142; yn 1144 adenillodd Hugh Mortimer Faelienydd ac Elfael, ac yn 1146 lladdodd drydydd mab, Maredudd. Bu’r ddau arall, Cadwallon ac Einion, fyw i lywodraethu Maelienydd ac Elfael.[[cite:cb34-lloyd-mortimer,cf-mael-lloyd-v2a]]"),
    ("Cadwallon ap Madog was a first cousin of the Lord Rhys, and in 1175 he went with Rhys among the princes of the south to make peace with the king.[[cite:cb27-lloyd-maelienydd,cb27-brut-cadwallon]] When Gerald of Wales came to Llanbister, the principal church of Maelienydd, and met a cold welcome, Cadwallon came at once to his kinsman’s side. He made the clergy make amends and sent his son Hywel to guide Gerald through the rest of his tour.[[cite:cb27-lloyd-maelienydd]] Lloyd also credits Cadwallon, ‘at this time prince of Ceri and Maelienydd’, with bringing the monks of Cwm Hir back to their seat on the Clywedog on 1 August 1176.[[cite:cb27-lloyd-maelienydd]]",
     "Roedd Cadwallon ap Madog yn gefnder cyntaf i’r Arglwydd Rhys, ac yn 1175 aeth gyda Rhys ymhlith tywysogion y de i wneud heddwch â’r brenin.[[cite:cb27-lloyd-maelienydd,cb27-brut-cadwallon]] Pan ddaeth Gerallt Gymro i Lanbister, prif eglwys Maelienydd, a chael croeso oer, daeth Cadwallon ar unwaith at ochr ei geraint. Gwnaeth i’r clerigwyr wneud iawn, ac anfonodd ei fab Hywel i dywys Gerallt drwy weddill ei daith.[[cite:cb27-lloyd-maelienydd]] Mae Lloyd hefyd yn rhoi i Gadwallon, ‘tywysog Ceri a Maelienydd ar y pryd’, y clod am ddod â mynaich Cwm Hir yn ôl i’w cartref ar afon Clywedog ar 1 Awst 1176.[[cite:cb27-lloyd-maelienydd]]"),
    ("In 1179 Cadwallon was killed by followers of Roger Mortimer as he rode home from the king’s court under a royal safe-conduct. The killing was punished: some of the killers were put to death, and Roger himself was sent to prison.[[cite:cb27-lloyd-maelienydd,cb27-brut-cadwallon,cb34-lloyd-cadwallon]] His son Maelgwn ruled after him, and in 1188 Maelgwn ap Cadwallon of Maelienydd was among the three thousand who took the cross.[[cite:cb27-lloyd-maelienydd]]",
     "Yn 1179 lladdwyd Cadwallon gan ddilynwyr Roger Mortimer wrth iddo farchogaeth adref o lys y brenin dan nawdd brenhinol. Cosbwyd y lladd: rhoddwyd rhai o’r lladdwyr i farwolaeth, ac anfonwyd Roger ei hun i garchar.[[cite:cb27-lloyd-maelienydd,cb27-brut-cadwallon,cb34-lloyd-cadwallon]] Ei fab Maelgwn a lywodraethodd ar ei ôl, ac yn 1188 roedd Maelgwn ap Cadwallon o Faelienydd ymhlith y tair mil a gymerodd y groes.[[cite:cb27-lloyd-maelienydd]]"),
    ("In 1195 Roger Mortimer, back from exile, attacked Maelienydd and rebuilt the castle of Cymaron. Its loss took a large part of their inheritance from Cadwallon’s sons, Maelgwn and Hywel, and Maelgwn died in 1197.[[cite:cb34-lloyd-mortimer]] Through the next century the Mortimers grew stronger. In 1246 Roger, son of Ralph Mortimer, came into his father’s lands, and his wife Matilda de Breos brought him Radnor.[[cite:cb34-lloyd-mortimer]]",
     "Yn 1195 ymosododd Roger Mortimer, wedi dod yn ôl o alltudiaeth, ar Faelienydd ac ailgodi castell Cymaron. Collodd meibion Cadwallon, Maelgwn a Hywel, ran fawr o’u hetifeddiaeth gyda’i gipio, a bu farw Maelgwn yn 1197.[[cite:cb34-lloyd-mortimer]] Drwy’r ganrif nesaf cryfhaodd y Mortimeriaid. Yn 1246 daeth Roger, mab Ralph Mortimer, i diroedd ei dad, a dygodd ei wraig Matilda de Breos Faesyfed iddo.[[cite:cb34-lloyd-mortimer]]"),
    ("## Llywelyn Takes Dinbod",
     "## Llywelyn yn Cipio Dinbod"),
    ("Then the tide turned. Lewis Davies wrote that Llywelyn ap Gruffudd all but destroyed Dinbod in 1260.[[cite:cb34-davies-dinbod]] Williams told the same story: the fortress ‘was taken and demolished by Llewelyn ab Gruffudd, Prince of Wales, in the course of his expedition into this country against Roger Mortimer’.[[cite:cb34-williams-dynbod]] In front of the walls Williams saw mounds and hillocks that looked to him like graves after a hard fight.[[cite:cb34-williams-dynbod]]",
     "Yna trodd y llanw. Ysgrifennodd Lewis Davies i Lywelyn ap Gruffudd ddinistrio Dinbod fwy neu lai yn 1260.[[cite:cb34-davies-dinbod]] Adroddodd Williams yr un hanes: cipiwyd y gaer a’i dymchwel ‘gan Lywelyn ap Gruffudd, Tywysog Cymru, yn ystod ei ymgyrch i’r wlad hon yn erbyn Roger Mortimer’.[[cite:cb34-williams-dynbod]] O flaen y muriau gwelodd Williams dwmpathau a bryncynnau a edrychai iddo fel beddau wedi brwydr galed.[[cite:cb34-williams-dynbod]]"),
    ("Llywelyn’s hold on Maelienydd grew. On 29 November 1262 the men of Maelienydd took Roger Mortimer’s new castle at Cefnllys, and before Christmas Llywelyn had taken Bleddfa, Knucklas, Knighton, Norton and Presteigne.[[cite:tcr-lloyd]] By the Treaty of Montgomery in 1267 the king recognised Llywelyn as Prince of Wales, and Maelienydd was to be his if he could show his right to it.[[cite:tcr-lloyd]]",
     "Tyfodd gafael Llywelyn ar Faelienydd. Ar 29 Tachwedd 1262 cipiodd gwŷr Maelienydd gastell newydd Roger Mortimer yng Nghefn-llys, a chyn y Nadolig roedd Llywelyn wedi cipio Bleddfa, Cnwclas, Trefyclo, Norton a Llanandras.[[cite:tcr-lloyd]] Drwy Gytundeb Trefaldwyn yn 1267 cydnabu’r brenin Lywelyn yn Dywysog Cymru, a byddai Maelienydd yn eiddo iddo pe gallai ddangos ei hawl iddo.[[cite:tcr-lloyd]]"),
    ("## The Stone Castle",
     "## Y Castell Carreg"),
    ("The castle whose ruins stand on the hill is of stone. The Clwyd-Powys Archaeological Trust dates it to the late 13th century and gives it to the Mortimers. Its guide adds: ‘It may have been constructed by Maud, wife of Roger Mortimer after his death in 1282, at which time one of the other Mortimer castles, at Cymaron, appears to have gone out of use.’[[cite:cb34-cpat-tinboeth]] Maud was Matilda de Breos, who had brought Radnor to Roger.[[cite:cb34-lloyd-mortimer]] Cadw dates the castle to the 13th century.[[cite:tcr-cadw-tinboeth]]",
     "Castell carreg yw’r un y saif ei adfeilion ar y bryn. Mae Ymddiriedolaeth Archaeolegol Clwyd-Powys yn ei ddyddio i ddiwedd y 13eg ganrif ac yn ei roi i’r Mortimeriaid. Ychwanega ei chanllaw: ‘Efallai mai Maud, gwraig Roger Mortimer, a’i cododd wedi ei farw yn 1282, pan ymddengys i un arall o gestyll y Mortimeriaid, yng Nghymaron, fynd allan o ddefnydd.’[[cite:cb34-cpat-tinboeth]] Maud oedd Matilda de Breos, a ddygodd Faesyfed i Roger.[[cite:cb34-lloyd-mortimer]] Mae Cadw yn dyddio’r castell i’r 13eg ganrif.[[cite:tcr-cadw-tinboeth]]"),
    ("The builders used the hillfort well. Its rampart of stone and earth broadens on the east, and its entrance lies to the south-east. The ditch inside the rampart, first dug for the bank, was deepened in the Middle Ages to quarry stone for the castle.[[cite:cb34-cpat-tinboeth]] Within it rose an inner ward with a stone curtain wall and a deep ditch, entered at the north-east corner through a gatehouse about 8 metres square.[[cite:cb34-cpat-tinboeth,tcr-cadw-tinboeth]]",
     "Gwnaeth yr adeiladwyr ddefnydd da o’r fryngaer. Mae ei rhagfur o garreg a phridd yn lledu ar y dwyrain, a’i mynedfa i’r de-ddwyrain. Dyfnhawyd y ffos y tu mewn i’r rhagfur, a gloddiwyd gyntaf am y clawdd, yn yr Oesoedd Canol i gloddio carreg i’r castell.[[cite:cb34-cpat-tinboeth]] O’i mewn codai ward fewnol â llenfur carreg a ffos ddofn, a’r fynedfa yn y gornel ogledd-ddwyreiniol drwy borthdy tua 8 metr wrth 8 metr.[[cite:cb34-cpat-tinboeth,tcr-cadw-tinboeth]]"),
    ("Williams saw more of it than survives now. He traced a four-sided base with strong towers at the corners, and on the east side a fragment of the outer wall still stood 18 feet high and 12 feet thick. Other pieces weighing several tons lay in the moat below. Around the castle a deep ditch enclosed a round yard of 210 paces, once strengthened by a stone wall.[[cite:cb34-williams-dynbod]] On the eastern slope he counted three parallel trenches cut deep into the rock, and three more to the south-east, guarding the easier approach.[[cite:cb34-williams-dynbod]] Davies added that part of the keep stood until the beginning of the 19th century.[[cite:cb34-davies-dinbod]] Today the walls are banks of rubble.[[cite:cb34-cpat-tinboeth]]",
     "Gwelodd Williams fwy ohono nag sy’n aros heddiw. Olrheiniodd sylfaen bedairochrog â thyrau cedyrn ar y corneli, ac ar yr ochr ddwyreiniol safai darn o’r mur allanol o hyd, 18 troedfedd o uchder a 12 troedfedd o drwch. Gorweddai darnau eraill o sawl tunnell yr un yn y ffos islaw. O amgylch y castell roedd ffos ddofn yn cau iard gron o 210 cam, a fu unwaith wedi’i chryfhau â mur carreg.[[cite:cb34-williams-dynbod]] Ar y llethr dwyreiniol cyfrifodd dair ffos gyfochrog wedi’u torri’n ddwfn i’r graig, a thair arall i’r de-ddwyrain, yn gwarchod y ffordd haws i fyny.[[cite:cb34-williams-dynbod]] Ychwanegodd Davies fod rhan o’r gorthwr yn sefyll hyd ddechrau’r 19eg ganrif.[[cite:cb34-davies-dinbod]] Heddiw twmpathau o rwbel yw’r muriau.[[cite:cb34-cpat-tinboeth]]"),
    ("## Maelienydd Remembers",
     "## Maelienydd yn Cofio"),
    ("The year 1282 ended the age of the princes. Llywelyn was betrayed and killed near Builth on 11 December, and his body was carried for burial to the abbey of Cwm Hir, in the heart of Maelienydd.[[cite:cf-mael-acht]] Abbey and castle belong to the same cantref: Cwm Hir lies hidden in a mountain glen of Maelienydd, and Tinboeth stands above its chief river.[[cite:cb13-lloyd-maelienydd,cb34-lloyd-cantref,cb34-cpat-tinboeth]]",
     "Daeth oes y tywysogion i ben yn 1282. Bradychwyd a lladdwyd Llywelyn ger Llanfair-ym-Muallt ar 11 Rhagfyr, a chludwyd ei gorff i’w gladdu yn abaty Cwm Hir, yng nghanol Maelienydd.[[cite:cf-mael-acht]] Perthyn yr abaty a’r castell i’r un cantref: mae Cwm Hir ynghudd mewn cwm mynyddig ym Maelienydd, a saif Tinboeth uwchben ei brif afon.[[cite:cb13-lloyd-maelienydd,cb34-lloyd-cantref,cb34-cpat-tinboeth]]"),
    ("Castell Tinboeth holds the whole story of this upland cantref in one place. An Iron Age fort became a Marcher castle; the land of the line of Elystan Glodrydd was fought over for more than a century; and Llywelyn ap Gruffudd, Prince of Wales, came against the fortress and threw it down. Its rubble banks and rock-cut trenches are now a scheduled monument, protected by law, on the hill above Llananno.[[cite:cb34-cadw-tinboeth,cb34-cpat-tinboeth,cb34-williams-dynbod]]",
     "Mae Castell Tinboeth yn dal holl hanes y cantref mynyddig hwn mewn un lle. Daeth caer o Oes yr Haearn yn gastell y Mers; bu ymladd am dir llinach Elystan Glodrydd am fwy na chanrif; a daeth Llywelyn ap Gruffudd, Tywysog Cymru, yn erbyn y gaer a’i thaflu i lawr. Mae ei thwmpathau rwbel a’i ffosydd yn y graig bellach yn heneb gofrestredig, wedi’i gwarchod gan y gyfraith, ar y bryn uwchben Llananno.[[cite:cb34-cadw-tinboeth,cb34-cpat-tinboeth,cb34-williams-dynbod]]"),
    ("## More to Read",
     "## Mwy i’w Ddarllen"),
    ("-> place-cantref-maelienydd.html | The Cantref of Maelienydd",
     "-> place-cantref-maelienydd.html | Cantref Maelienydd"),
    ("-> place-cefnllys-castle.html | Cefnllys Castle",
     "-> place-cefnllys-castle.html | Castell Cefn-llys"),
    ("-> place-castell-y-blaidd.html | Castell y Blaidd",
     "-> place-castell-y-blaidd.html | Castell y Blaidd"),
    ("-> place-crug-eryr-castle.html | Crug Eryr Castle",
     "-> place-crug-eryr-castle.html | Castell Crug Eryr"),
    ("-> place-cwmhir.html | Abbey Cwmhir",
     "-> place-cwmhir.html | Abaty Cwm Hir"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd"),
])

# ---------- upton-castle ----------
# ---------- Upton Castle ----------
# Fragment for src/place_long_castle_b34.py (needs b33's helpers _s, _page, _AO, _BHO, _CADW, _LLOYD, _LEWIS, _FENTON,
# _RCP, _LLOYD1_URL, _LLOYD2_URL, _RCP_URL). New constants it defines itself: _LB, _AC52, _LAWS, _AC52_URL, _LAWS_URL.
# Older key reused for what its note says: d2r-gapn-dwb (DWB, Gruffudd ap Nicolas, in person_long_glyndwr_e.py).
# Every source opened and read on 25 December 2026.

_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="
_AC52 = ("Archaeologia Cambrensis, 2nd series, vol. III (London: W. Pickering, 1852); Internet Archive",
         "Archaeologia Cambrensis, 2il gyfres, cyf. III (Llundain: W. Pickering, 1852); Internet Archive")
_LAWS = ("Edward Laws (London: George Bell, 1888); Internet Archive", "Edward Laws (Llundain: George Bell, 1888); Internet Archive")
_AC52_URL = _AO + "sim_archaeologia-cambrensis_1852-07_3_11"
_LAWS_URL = _AO + "b21781023"

_s("cb34-cadw-upton", "Cadw", "Cadw", "Upton Castle: listed building 6031, Grade I", *_CADW,
   "Upton Castle, listed 14 May 1970 at Grade I, about 1¼ miles north-east of Cosheston: from the 13th century the residence "
   "of the Malefants, barons dependent on the earldom of Pembroke; the towers and upper-floor hall of the early residence "
   "survive as the north-east part of the present building, which is better described as a fortified house, ‘though the "
   "name Castle is too established to drop’; trefoil-headed windows probably of the 14th century; three early towers on "
   "the north front, the east one almost circular and the others semi-circular, with plain parapets on corbel tables and "
   "cross-loops with oillets; a spiral stair in the centre tower led to the main hall on the second floor; in the 15th "
   "century the castle passed by marriage from the Malefants to a line which took the name Bowen; greatly enlarged in "
   "the 17th and 19th centuries; sold in the late 18th century to John Tasker, when it was ruinous; later, by the "
   "marriage of Tasker’s niece, to the Rev. William Evans; John Tasker Evans died 1895 and Admiral Richard Evans 1927; "
   "sold in 1927 to Stanley Neale, in whose family it remains; the grounds were taken into the care of the National "
   "Park and opened to the public in 1976. Reason for listing: ‘a medieval fortified house subsidiary to Pembroke "
   "Castle and a rare building type surviving in a good state of completeness’.",
   "Castell Upton, a restrwyd ar 14 Mai 1970 ar Radd I, tua milltir a chwarter i’r gogledd-ddwyrain o Cosheston: o’r "
   "13eg ganrif cartref y Malefantiaid, barwniaid yn dibynnu ar iarllaeth Penfro; mae tyrau a neuadd llawr uchaf y "
   "cartref cynnar yn goroesi’n rhan ogledd-ddwyreiniol yr adeilad presennol, a ddisgrifir yn well fel tŷ caerog, er "
   "bod yr enw Castell wedi hen sefydlu; ffenestri â phennau trydalennog o’r 14eg ganrif mae’n debyg; tri thŵr cynnar "
   "ar y ffrynt gogleddol; grisiau tro yn y tŵr canol at y brif neuadd ar yr ail lawr; yn y 15fed ganrif aeth y "
   "castell drwy briodas o’r Malefantiaid i linach a gymerodd yr enw Bowen; ei helaethu’n fawr yn yr 17eg a’r 19eg "
   "ganrif; ei werthu ddiwedd y 18fed ganrif i John Tasker, pan oedd yn adfail; wedyn, drwy briodas nith Tasker, i’r "
   "Parch. William Evans; ei werthu yn 1927 i Stanley Neale, ac mae’n aros yn ei deulu; agorwyd y tiroedd i’r cyhoedd "
   "gan y Parc Cenedlaethol yn 1976. Rheswm dros restru: tŷ caerog canoloesol yn israddol i Gastell Penfro, a math prin "
   "o adeilad sydd wedi goroesi’n gyflawn iawn.",
   _LB + "6031")
_s("cb34-cadw-chapel", "Cadw", "Cadw", "Upton Chapel: listed building 6032, Grade I", *_CADW,
   "Upton Chapel, Grade I: 12th or 13th century, dedicated to St Giles, the only church in the parish of Upton and in "
   "effect the private chapel of the castle; the owner of Upton was patron of Nash, and before the Reformation the "
   "rector of Nash lived in the patron’s household; described in 1722 as a chapel-of-ease of Nash; doors and windows "
   "probably restored in the late 18th century; restored inside in 1978 by the owners of Upton Castle; chancel and nave "
   "linked by a plain round-headed arch; in the chancel a monument possibly of a priest and one of a female member of "
   "the Malefant family under an ogee canopy with finials; a 13th-century mailed effigy brought from Nash church; the "
   "effigy of William Malefant, d. 1362, in chain-mail, recessed into the north wall of the nave under a richly carved "
   "ogee canopy with miniature carved figures; tablets to the Bowen, Tasker, Evans and Neale families, among them John "
   "Tasker of Upton Castle and Bombay, d. 1800; ‘a unique candle-holder in the form of a fist’; ‘a fine Norman font’.",
   "Capel Upton, Gradd I: o’r 12fed neu’r 13eg ganrif, wedi’i gysegru i Sant Silyn, unig eglwys plwyf Upton ac i bob "
   "pwrpas capel preifat y castell; perchennog Upton oedd noddwr Nash, a chyn y Diwygiad roedd rheithor Nash yn byw "
   "yng nghartref y noddwr; capel anwes i Nash yn 1722; ei adfer y tu mewn yn 1978; yn y gangell gofeb offeiriad efallai "
   "ac un o wraig o deulu Malefant dan ganopi ogee; delw arfog o’r 13eg ganrif a ddygwyd o eglwys Nash; delw William "
   "Malefant, m. 1362, mewn arfwisg gadwyn, yn wal ogleddol corff yr eglwys dan ganopi ogee cerfiedig â ffigurau bach; "
   "llechau i deuluoedd Bowen, Tasker, Evans a Neale, yn eu plith John Tasker o Gastell Upton a Bombay, m. 1800; "
   "daliwr cannwyll unigryw ar ffurf dwrn; bedyddfaen Normanaidd gwych.",
   _LB + "6032")
_s("cb34-rcahmw-upton", "RCAHMW, Pembroke", "RCAHMW, Penfro",
   "Inventory VII: County of Pembroke, pp. xlviii, 253 and 401–403, nos. 754, 1133 and 1184", *_RCP,
   "p. xlviii: Pembroke the first stone castle, followed by Carew, Haverford, Manorbier and Cilgerran, and by the "
   "smaller structures of Narberth, Picton, Upton, Benton and Llawhaden; Picton and Upton inhabited throughout the "
   "ages and so keeping less of their first features. p. 253, no. 754: the 13th-century effigy of a knight that lay in "
   "Nash churchyard has been removed to Upton Chapel. pp. 401–402, no. 1133, the Castle: ‘A small castle was built upon "
   "the site indicated in the closing years of the 13th century, probably by the third member of the Maliphaunt family "
   "who settled at Upton’; footnote: Walter Malefaunt, the third bearer of the name, witnessed a grant of Aymer de "
   "Valence to the Hospitallers of Slebech in 1323; in plan similar to Picton Castle, and may have been built by the "
   "same craftsmen; a sketch by Norris about 1800; little now remains beyond the gateway with its two flanking circular "
   "towers (visited 4 May 1922). pp. 402–403, no. 1184, Upton Chapel: close to, but not joined to, the castle, though "
   "said once to have been part of the residence; chancel and nave with a bell-cote over the west gable; the Jacobean "
   "pulpit came from St Mary’s Church, Haverfordwest; a square Norman font, ‘one of the most perfect examples of the "
   "type in the county’; four monuments: a 13th-century mailed effigy once on an altar tomb at Nash, a knight in part "
   "mail and part plate under an ogee canopy, a lady under an ogee arch, ‘All the above represent departed Maliphaunts "
   "of the 14th century’, and a worn slab with a head and a long floriated cross; a stone taper-holder in the form of a "
   "man’s clenched fist on the north wall of the nave; a churchyard cross 5½ feet high; a case of 23 October 1722 "
   "called the chapel a chapel-of-ease of Nash, with the tradition that the rector of Nash, while unmarried, lived at "
   "Upton with the patron and had his diet there.",
   "t. xlviii: Penfro oedd y castell carreg cyntaf, ac yna Caeriw, Hwlffordd, Maenorbŷr a Chilgerran, a’r cestyll llai "
   "yn Arberth, Picton, Upton, Benton a Llanhuadain; bu pobl yn byw yn Picton ac Upton ar hyd yr oesoedd, felly "
   "cadwasant lai o’u nodweddion cyntaf. t. 253, rhif 754: symudwyd delw marchog o’r 13eg ganrif o fynwent Nash i Gapel "
   "Upton. tt. 401–402, rhif 1133, y Castell: codwyd castell bach ar y safle ym mlynyddoedd olaf y 13eg ganrif, gan y "
   "trydydd o deulu Maliphaunt a ymsefydlodd yn Upton yn ôl pob tebyg; troednodyn: Walter Malefaunt, y trydydd o’r enw, "
   "yn dyst i rodd Aymer de Valence i Farchogion yr Ysbyty yn Slebets yn 1323; ei gynllun yn debyg i Gastell Picton; "
   "braslun gan Norris tua 1800; ychydig sydd ar ôl heblaw’r porth a’i ddau dŵr crwn. tt. 402–403, rhif 1184, Capel "
   "Upton: yn agos at y castell ond heb ei gyffwrdd; pulpud Iago o Eglwys y Santes Fair, Hwlffordd; bedyddfaen "
   "Normanaidd sgwâr, un o’r enghreifftiau mwyaf perffaith yn y sir; pedair cofeb, delwau Maliphauntiaid y 14eg ganrif; "
   "daliwr tapr carreg ar ffurf dwrn; achos cyfreithiol 23 Hydref 1722: capel anwes i Nash, a’r traddodiad fod rheithor "
   "Nash, tra oedd yn ddibriod, yn byw ac yn bwyta yn Upton gyda’r noddwr.",
   _RCP_URL)
_s("cb34-fenton-upton", "Fenton, Pembrokeshire", "Fenton, Sir Benfro",
   "A Historical Tour through Pembrokeshire, pp. 247–250 and 428: Upton, Carew and Nash", *_FENTON,
   "pp. 247–249: from Lawrenny ‘a ferry I cross to visit Upton, where are still remains of a castellated mansion, the "
   "ancient residence of the Malenfants, or Malefants, a family that made a figure in Glamorganshire, as well as in this "
   "county, for several centuries’; the male line of the Pembrokeshire branch ended in Henry Malefant, whose daughter "
   "and coheiress Alice married Owen, second son of Griffith ap Nicholas of Newton, or Dynevawr, whose descendants took "
   "the surname of Bowen; within forty years the estate fell among coheiresses and the demesne was sold to Mr Tasker, "
   "who had made a fortune in India; ‘There is but little of the castle remaining besides the entrance between two "
   "bastions finely overgrown with ivy’; the chapel stands a little apart, with modern windows and a slated roof; the "
   "mother church, about a mile and a half off, is Nash; in the chapel a recumbent effigy of a warrior in complete mail "
   "under a rich stone canopy with small figures of the apostles in niches; a sculptured clenched hand coming out of "
   "the wall forms a holder for a taper; in the chancel a flat stone with the head of a priest and a cross fleury, and "
   "under a canopy ‘the figure of a lady very perfect’; on the south side tablets to the Bowens; the prospect over the "
   "branches of Milford Haven and towards the mountains, the place ‘almost insular’. pp. 249–250: ‘a short walk brings "
   "me to Carew Castle’, one of the royal demesnes of the princes of South Wales, given as a dowry with Nesta, daughter "
   "of Rhys ap Tewdwr, to Gerald de Windsor. p. 428: Upton was a chapel of the church of Nash; the effigy of a knight "
   "lying outside the north wall of Nash church; the tradition that ‘he died abroad, and that his body was landed at "
   "Cosherston Pill a little below the church, and that he was an admiral and a giant’.",
   "tt. 247–249: o Lawrenny croesodd Fenton ar fferi i weld Upton, lle mae olion plasty castellog o hyd, hen gartref y "
   "Malefantiaid, teulu a fu’n amlwg ym Morgannwg ac yn y sir hon am ganrifoedd; daeth llinach wrywaidd y gangen yn "
   "Sir Benfro i ben gyda Henry Malefant, a’i ferch a’i gydaeres Alice a briododd Owain, ail fab Gruffudd ap Nicolas o "
   "Drenewydd, neu Ddinefwr, a’u disgynyddion a gymerodd yr enw Bowen; o fewn deugain mlynedd gwerthwyd y stad i Mr "
   "Tasker; ychydig o’r castell sydd ar ôl heblaw’r fynedfa rhwng dau dŵr dan eiddew; y capel ychydig ar wahân; Nash "
   "yw’r fam eglwys, tua milltir a hanner i ffwrdd; delw rhyfelwr mewn arfwisg lawn dan ganopi carreg â ffigurau bach "
   "o’r apostolion; llaw gerfiedig gaeedig o’r wal yn dal tapr; carreg ag wyneb offeiriad a chroes; delw gwraig dan "
   "ganopi; llechau i’r Bowen; golygfa dros ganghennau Aberdaugleddau a thua’r mynyddoedd. tt. 249–250: taith gerdded "
   "fer i Gastell Caeriw, un o diroedd brenhinol tywysogion y de, a roddwyd yn waddol gyda Nest ferch Rhys ap Tewdwr i "
   "Gerallt de Windsor. t. 428: capel i eglwys Nash oedd Upton; delw marchog y tu allan i Nash; y traddodiad iddo farw "
   "dramor, i’w gorff gael ei lanio ym Mhwll Cosheston islaw’r eglwys, ac mai llyngesydd a chawr ydoedd.",
   _AO + "b22013179")
_s("cb34-fenton-docs", "Fenton, Pembrokeshire", "Fenton, Sir Benfro",
   "A Historical Tour through Pembrokeshire, Appendix, nos. 2 and 13, pp. 10–11 and 43–44", *_FENTON,
   "No. 2, pp. 10–11: Aymer de Valence, earl of Pembroke, and brother Roger, master of Slebech, settle their dispute "
   "over liberties; dated at London on 10 December in the 17th year of King Edward son of King Edward (1323); among "
   "the witnesses ‘Waltero Malefant’. No. 13, pp. 43–44: ‘Sir Francis at Court’s commission respecting a truce with "
   "Owen Glyndwr’: Francis de Court, knight, lord of Pembroke, to William Picton, Henry Malefant and Thomas Perrott; "
   "the community of the county, seeing that it could not resist Owain of Glyndyfrdwy and those who held with him, had "
   "made an agreement with him for a truce until the feast of the apostles Philip and James next, for two hundred "
   "pounds of silver; the three are to distrain all tenants in the neighbourhood of Carew to pay their share, forty "
   "shillings for each knight’s fee, with sums set on the rectories of Carew, Lawrenny, Martletwy, Jeffreyston and "
   "others; the money to be paid to Stephen Perrot and John Castlemartin as receivers; dated at Pembroke, 14 November "
   "in the seventh year of King Henry IV (1405).",
   "Rhif 2, tt. 10–11: cytundeb Aymer de Valence, iarll Penfro, a’r brawd Roger, meistr Slebets, dyddiedig Llundain, 10 "
   "Rhagfyr, 17eg blwyddyn Edward II (1323); ymhlith y tystion ‘Waltero Malefant’. Rhif 13, tt. 43–44: comisiwn Syr "
   "Francis à Court ynghylch cadoediad ag Owain Glyndŵr: Francis de Court, arglwydd Penfro, at William Picton, Henry "
   "Malefant a Thomas Perrott; gwelodd cymuned y sir na allai wrthsefyll Owain o Lyndyfrdwy a’i ddilynwyr, a gwnaeth "
   "gytundeb ag ef am gadoediad hyd ŵyl yr apostolion Philip ac Iago nesaf, am ddau gant o bunnoedd o arian; mae’r tri "
   "i atafaelu ar holl denantiaid cymdogaeth Caeriw i dalu eu cyfran, deugain swllt am bob ffi marchog; dyddiedig "
   "Penfro, 14 Tachwedd, seithfed blwyddyn Harri IV (1405).",
   _AO + "b22013179")
_s("cb34-lewis-upton", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Upton", *_LEWIS,
   "Upton, a parish in the hundred of Castlemartin, 3½ miles north-east of Pembroke, with 12 inhabitants; withdrawn a "
   "few years before from the hundred of Narberth; exceedingly small, inhabited only by one gentleman’s family, who own "
   "the whole; on an elevated site above a creek of Milford Haven; formerly distinguished for its castle, which, if not "
   "first built, was anciently held by the family of Maliphant, from whom it passed by marriage to the Bowens; bought "
   "by Mr Tasker, who left his estates among his three nieces, one of whom by marriage brought the castle to the Rev. "
   "William Evans; the remains, built into the present mansion, are chiefly the entrance gateway and its two circular "
   "bastions, one now a projecting window; views of the ruins of Carew Castle, ‘washed at their base by the converging "
   "estuaries which unite to form this branch of the Haven’; Upton is annexed to the rectory of Nash.",
   "Upton, plwyf yng nghantref Castellmartin, 3½ milltir i’r gogledd-ddwyrain o Benfro, gyda 12 o drigolion; "
   "symudwyd ychydig flynyddoedd ynghynt o gantref Arberth; bach iawn, ac un teulu bonheddig yn unig yn byw yno; ar dir "
   "uchel uwchben cilfach o Aberdaugleddau; enwog gynt am ei gastell, a ddaliwyd gan deulu Maliphant, ac a aeth drwy "
   "briodas i’r Bowen; prynwyd gan Mr Tasker, ac aeth drwy briodas ei nith i’r Parch. William Evans; yr olion, yn rhan "
   "o’r plasty, yw’r porth a’i ddau dŵr crwn, un bellach yn ffenestr; golygfa o adfeilion Castell Caeriw; Upton ynghlwm "
   "wrth reithoriaeth Nash.",
   _BHO + "pp414-416")
_s("cb34-freeman-upton", "Archaeologia Cambrensis, 1852", "Archaeologia Cambrensis, 1852",
   "E. A. Freeman, ‘On the Architectural Antiquities of South Pembrokeshire’, p. 191", *_AC52,
   "‘At Upton Castle there remains a gateway somewhat resembling that at Llawhaden on a smaller scale; though far more "
   "injured in detail, owing to the castle being still inhabited, it retains the double arch, and so may help to "
   "suggest the original appearance of its more stately fellow.’",
   "Yng Nghastell Upton mae porth sy’n debyg braidd i’r un yn Llanhuadain ar raddfa lai; er ei ddifrodi’n fwy am fod "
   "pobl yn byw yn y castell o hyd, mae’n cadw’r bwa dwbl, a gall awgrymu sut olwg oedd ar ei gymar mwy urddasol.",
   _AC52_URL)
_s("cb34-ac-malefant", "Archaeologia Cambrensis, 1852", "Archaeologia Cambrensis, 1852",
   "‘Outrageous Proceedings in the Time of Henry VI’, p. 210, note 1", *_AC52,
   "Weever’s Funeral Monuments (1767), p. 218, gives the inscription once in the church of St Bartholomew the Less, "
   "London: ‘Hic jacent Thomas Malefant miles, Baro de Winwere et dominus de St George in Com. Glamorgan et dominus de "
   "Okneton & Pyle in Com. Pembroke in Wallia qui obiit 8° die Maii 1438, et domina Margareta uxor ejus filia Thome "
   "Asteley et Henricus filius eorundem’; Winwere is Wenvoe, which Leland says belonged to the Malefants; the Flemings, "
   "lords of Wenvoe and St George’s, ended in the male line in the 14th century, when the heiress married a Malefant.",
   "Mae Weever (1767), t. 218, yn rhoi’r arysgrif a fu yn eglwys St Bartholomew the Less, Llundain: yma gorwedd Thomas "
   "Malefant, marchog, barwn Gwenfô ac arglwydd Sain Siorys yn sir Forgannwg ac arglwydd ‘Okneton’ a Pyle yn sir Benfro "
   "yng Nghymru, a fu farw 8 Mai 1438, a’r Fonesig Margaret ei wraig, merch Thomas Asteley, a Henry eu mab; daeth "
   "llinach wrywaidd y Fflemingiaid, arglwyddi Gwenfô a Sain Siorys, i ben yn y 14eg ganrif, pan briododd yr aeres â "
   "Malefant.",
   _AC52_URL)
_s("cb34-laws-upton", "Laws, Little England beyond Wales", "Laws, Little England beyond Wales",
   "The History of Little England beyond Wales, pp. 167, 174, 181 and 448", *_LAWS,
   "p. 167: Matthew Paris’s account of the fight at Cilgerran in 1258, where Lord Patrick was slain and with him "
   "‘Walter Malefiant’, footnote ‘Probably of Upton Castle’. p. 174: ‘Upton the stronghold of the Malephant family "
   "covered Carew on the Haven side’. p. 181: to the time of the Valence earls belong most of the early effigies of "
   "south Pembrokeshire, the knights in a mix of mail and plate, with examples at Stackpole Elidor, Manorbier and Upton; "
   "ladies in close-fitting dress at Stackpole Elidor and Upton; ‘The Upton knight was in all probability a "
   "Malephant’. p. 448, note 43: Thomas Bowen of Upton was grandson of Owen, second son of Griffith ap Nicholas; "
   "Owen ap Griffith gained Upton by marrying Alice, daughter and coheiress of Henry, son of Walter Malefant; the "
   "Bowens of Williamston were of this family.",
   "t. 167: hanes Matthew Paris am yr ymladd yng Nghilgerran yn 1258, lle lladdwyd yr Arglwydd Patrick a ‘Walter "
   "Malefiant’ gydag ef, o Gastell Upton yn ôl pob tebyg. t. 174: Upton, amddiffynfa teulu Malephant, yn gwarchod Caeriw "
   "ar ochr yr Hafan. t. 181: i oes ieirll Valence y perthyn y rhan fwyaf o ddelwau cynnar de Sir Benfro, y marchogion "
   "mewn arfwisg gadwyn a phlât, gydag enghreifftiau yn Stackpole Elidor, Maenorbŷr ac Upton; gwragedd mewn gwisg dynn "
   "yn Stackpole Elidor ac Upton. t. 448, nodyn 43: Thomas Bowen o Upton yn ŵyr i Owain, ail fab Gruffudd ap "
   "Nicolas; enillodd Owain Upton drwy briodi Alice, merch a chydaeres Henry fab Walter Malefant; o’r teulu hwn yr oedd "
   "Bowen Williamston.",
   _LAWS_URL)
_s("cb34-lloyd-penfro", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. I, p. 265: the cantref of Penfro", *_LLOYD,
   "Penfro, ‘the “land’s end” of Dyfed’, a long, low peninsula skirting the southern edge of Milford Haven; its famous "
   "places include Llonion, ‘now absorbed in the bustling activities of Pembroke Dock, which was famous throughout "
   "Wales for its crops of barley’, and Dinbych y Pysgod, a stronghold of the lords of Dyfed long before the English "
   "called it Tenby; ‘Penfro was among the first of the seven cantrefs to fall under foreign rule’, yet ‘its past had "
   "been too brilliant to be altogether forgotten’.",
   "Penfro, ‘pen draw’ Dyfed, gorynys hir isel ar hyd ymyl ddeheuol Aberdaugleddau; ymhlith ei leoedd enwog mae "
   "Llonion, sydd bellach yn rhan o Ddoc Penfro, ac a oedd yn enwog drwy Gymru am ei haidd, a Dinbych-y-pysgod, "
   "amddiffynfa arglwyddi Dyfed ymhell cyn i’r Saeson ei galw’n Tenby; Penfro oedd un o’r cyntaf o saith gantref Dyfed "
   "i syrthio dan reolaeth estron, ond roedd ei gorffennol yn rhy ddisglair i’w anghofio’n llwyr.",
   _LLOYD1_URL)
_s("cb34-lloyd-1258", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 725–726: the battle of Cilgerran, 1258", *_LLOYD,
   "Early in September 1258 Dafydd ap Gruffudd, Maredudd ab Owain and Rhys Fychan were in Emlyn; a meeting with "
   "Maredudd ap Rhys and Patrick of Chaworth, who had a large force from all the marcher lordships of west Wales, was "
   "to have been held at Cilgerran, but Patrick ‘was persuaded to deal treacherously with his foes, and on the evening "
   "of 4th September attacked them with all his host. Notwithstanding the surprise and their inferior numbers, the "
   "Welsh successfully met the onslaught, and in the rout which followed the lord of Kidwelly was slain.’",
   "Ddechrau Medi 1258 roedd Dafydd ap Gruffudd, Maredudd ab Owain a Rhys Fychan yn Emlyn; roedd cyfarfod i fod yng "
   "Nghilgerran â Maredudd ap Rhys a Patrick de Chaworth, a chanddo lu mawr o holl arglwyddiaethau’r Mers yng "
   "ngorllewin Cymru, ond perswadiwyd Patrick i ymddwyn yn dwyllodrus, ac ar noswaith 4 Medi ymosododd arnynt â’i holl "
   "lu; er y syndod a’u niferoedd llai, safodd y Cymry’n llwyddiannus, ac yn y ffo a ddilynodd lladdwyd arglwydd "
   "Cydweli.",
   _LLOYD2_URL)

LONG["upton-castle"] = _page([
    ("Upton Castle is the medieval fortified house of the Malefant family, on high ground above a creek of Milford Haven, three and a half miles north-east of Pembroke.[[cite:cb34-lewis-upton,cb34-cadw-upton]] Three round towers of the first castle still stand in its north front, and beside it is the little chapel of Saint Giles, which holds the stone effigies of the Malefants.[[cite:cb34-cadw-upton,cb34-cadw-chapel]] Cadw lists both buildings at Grade I.[[cite:cb34-cadw-upton,cb34-cadw-chapel]]",
     "Castell Upton yw tŷ caerog canoloesol teulu Malefant, ar dir uchel uwchben cilfach o Aberdaugleddau, dair milltir a hanner i’r gogledd-ddwyrain o Benfro.[[cite:cb34-lewis-upton,cb34-cadw-upton]] Mae tri thŵr crwn o’r castell cyntaf yn sefyll o hyd yn ei ffrynt gogleddol, a gerllaw mae capel bach Sant Silyn, sy’n dal delwau carreg y Malefantiaid.[[cite:cb34-cadw-upton,cb34-cadw-chapel]] Mae Cadw yn rhestru’r ddau adeilad ar Radd I.[[cite:cb34-cadw-upton,cb34-cadw-chapel]]"),
    ("|| Stands | Above a creek of Milford Haven, 3½ miles north-east of Pembroke, in the community of Cosheston[[cite:cb34-lewis-upton,cb34-cadw-upton]]",
     "|| Saif | Uwchben cilfach o Aberdaugleddau, 3½ milltir i’r gogledd-ddwyrain o Benfro, yng nghymuned Cosheston[[cite:cb34-lewis-upton,cb34-cadw-upton]]"),
    ("|| Built | In the closing years of the 13th century[[cite:cb34-rcahmw-upton]]",
     "|| Codwyd | Ym mlynyddoedd olaf y 13eg ganrif[[cite:cb34-rcahmw-upton]]"),
    ("|| Lords | The Malefants, then the Bowens, descendants of Gruffudd ap Nicolas of Dinefwr[[cite:cb34-fenton-upton,cb34-cadw-upton]]",
     "|| Arglwyddi | Y Malefantiaid, yna’r Bowen, disgynyddion Gruffudd ap Nicolas o Ddinefwr[[cite:cb34-fenton-upton,cb34-cadw-upton]]"),
    ("|| Chapel | St Giles, 12th or 13th century, with effigies of the Malefants[[cite:cb34-cadw-chapel]]",
     "|| Capel | Sant Silyn, o’r 12fed neu’r 13eg ganrif, gyda delwau’r Malefantiaid[[cite:cb34-cadw-chapel]]"),
    ("|| Protected | Castle and chapel listed at Grade I (Cadw 6031 and 6032)[[cite:cb34-cadw-upton,cb34-cadw-chapel]]",
     "|| Gwarchodir | Y castell a’r capel wedi’u rhestru ar Radd I (Cadw 6031 a 6032)[[cite:cb34-cadw-upton,cb34-cadw-chapel]]"),
    ("## A Headland in the Old Cantref of Penfro",
     "## Pentir yn Hen Gantref Penfro"),
    ("Upton lies in the old cantref of Penfro, which J. E. Lloyd called ‘the “land’s end” of Dyfed’, a long, low peninsula along the southern edge of Milford Haven.[[cite:cb34-lloyd-penfro]] Close by was Llonion, now part of Pembroke Dock, which was famous throughout Wales for its barley. Lloyd wrote that Penfro was among the first of the seven cantrefs of Dyfed to fall under foreign rule, but that ‘its past had been too brilliant to be altogether forgotten’.[[cite:cb34-lloyd-penfro]]",
     "Mae Upton yn hen gantref Penfro, a alwodd J. E. Lloyd yn ‘ben draw’ Dyfed, gorynys hir, isel ar hyd ymyl ddeheuol Aberdaugleddau.[[cite:cb34-lloyd-penfro]] Gerllaw roedd Llonion, sydd bellach yn rhan o Ddoc Penfro, ac a oedd yn enwog drwy Gymru am ei haidd. Ysgrifennodd Lloyd mai Penfro oedd un o’r cyntaf o saith gantref Dyfed i syrthio dan reolaeth estron, ond bod ei gorffennol ‘yn rhy ddisglair i’w anghofio’n llwyr’.[[cite:cb34-lloyd-penfro]]"),
    ("A short walk from Upton leads to Carew Castle. Richard Fenton recorded that Carew was one of the royal lands of the princes of south Wales, given as a dowry with Nest, daughter of Rhys ap Tewdwr, to Gerald of Windsor.[[cite:cb34-fenton-upton]] Samuel Lewis described the view from Upton over the ruins of Carew, ‘washed at their base by the converging estuaries which unite to form this branch of the Haven’.[[cite:cb34-lewis-upton]] Edward Laws, the historian of south Pembrokeshire, wrote that Upton ‘covered Carew on the Haven side’.[[cite:cb34-laws-upton]]",
     "Mae taith gerdded fer o Upton yn arwain at Gastell Caeriw. Cofnododd Richard Fenton mai Caeriw oedd un o diroedd brenhinol tywysogion y de, a roddwyd yn waddol gyda Nest, merch Rhys ap Tewdwr, i Gerallt de Windsor.[[cite:cb34-fenton-upton]] Disgrifiodd Samuel Lewis yr olygfa o Upton dros adfeilion Caeriw, a’r aberoedd sy’n cwrdd i ffurfio’r gangen hon o’r Hafan yn golchi eu traed.[[cite:cb34-lewis-upton]] Ysgrifennodd Edward Laws, hanesydd de Sir Benfro, fod Upton yn gwarchod Caeriw ar ochr yr Hafan.[[cite:cb34-laws-upton]]"),
    ("## The Malefants and Their Castle",
     "## Y Malefantiaid a’u Castell"),
    ("Fenton called the Malefants ‘a family that made a figure in Glamorganshire, as well as in this county, for several centuries’.[[cite:cb34-fenton-upton]] Cadw records that they lived at Upton from the 13th century, as barons who held their land under the earldom of Pembroke.[[cite:cb34-cadw-upton]] The Royal Commission of 1925 wrote that a small castle was built here in the closing years of the 13th century, by the third Malefant to settle at Upton. That third Walter Malefant witnessed a grant of Aymer de Valence, earl of Pembroke, to the Knights Hospitallers of Slebech in 1323.[[cite:cb34-rcahmw-upton,cb34-fenton-docs]]",
     "Galwodd Fenton y Malefantiaid yn deulu a fu’n amlwg ym Morgannwg ac yn y sir hon am ganrifoedd.[[cite:cb34-fenton-upton]] Mae Cadw yn cofnodi iddynt fyw yn Upton o’r 13eg ganrif, yn farwniaid a ddaliai eu tir dan iarllaeth Penfro.[[cite:cb34-cadw-upton]] Ysgrifennodd Comisiwn Brenhinol 1925 i gastell bach gael ei godi yma ym mlynyddoedd olaf y 13eg ganrif, gan y trydydd Malefant i ymsefydlu yn Upton. Roedd y trydydd Walter Malefant hwnnw’n dyst i rodd gan Aymer de Valence, iarll Penfro, i Farchogion yr Ysbyty yn Slebets yn 1323.[[cite:cb34-rcahmw-upton,cb34-fenton-docs]]"),
    ("In plan the castle was like Picton Castle.[[cite:cb34-rcahmw-upton]] The Royal Commission counted Upton among the smaller stone castles of the county, with Narberth, Picton, Benton and Llawhaden. Because people have lived in Picton and Upton through all the centuries since, both have kept less of their first features.[[cite:cb34-rcahmw-upton]]",
     "O ran cynllun roedd y castell yn debyg i Gastell Picton.[[cite:cb34-rcahmw-upton]] Cyfrifai’r Comisiwn Brenhinol Upton ymhlith cestyll carreg llai’r sir, gydag Arberth, Picton, Benton a Llanhuadain. Am fod pobl wedi byw yn Picton ac Upton drwy’r holl ganrifoedd ers hynny, cadwodd y ddau lai o’u nodweddion cyntaf.[[cite:cb34-rcahmw-upton]]"),
    ("The medieval part is the north-east corner of the present house. Three early towers stand on its north side, the east one almost round and the other two half-round, joined by short lengths of curtain wall. They have plain parapets on corbels, and cross-shaped loops for shooting.[[cite:cb34-cadw-upton]] A spiral stair in the centre tower climbs to the old hall on the second floor, and Cadw dates the trefoil-headed windows of the early house to the 14th century.[[cite:cb34-cadw-upton]] In 1852 the historian E. A. Freeman compared the gateway to the great gate of Llawhaden on a smaller scale, and noted that it ‘retains the double arch’.[[cite:cb34-freeman-upton]]",
     "Cornel ogledd-ddwyreiniol y tŷ presennol yw’r rhan ganoloesol. Mae tri thŵr cynnar ar ei ochr ogleddol, yr un dwyreiniol bron yn grwn a’r ddau arall yn hanner crwn, wedi’u cysylltu gan ddarnau byr o lenfur. Mae iddynt barapetau plaen ar gorbelau, a holltau saethu ar ffurf croes.[[cite:cb34-cadw-upton]] Mae grisiau tro yn y tŵr canol yn dringo i’r hen neuadd ar yr ail lawr, ac mae Cadw yn dyddio ffenestri pennau trydalennog y tŷ cynnar i’r 14eg ganrif.[[cite:cb34-cadw-upton]] Yn 1852 cymharodd yr hanesydd E. A. Freeman y porth â phorth mawr Llanhuadain ar raddfa lai, a nodi ei fod yn cadw’r bwa dwbl.[[cite:cb34-freeman-upton]]"),
    ("## Cilgerran and the Rising of Owain Glyndŵr",
     "## Cilgerran a Gwrthryfel Owain Glyndŵr"),
    ("The Malefants rode out with the lords of the March against the Welsh princes. In September 1258 Patrick of Chaworth was at Cardigan with a large force from all the marcher lordships of west Wales, and a meeting with Dafydd ap Gruffudd, Maredudd ab Owain and Rhys Fychan was to be held at Cilgerran. Instead Patrick attacked them by surprise on the evening of 4 September. The Welsh, fewer in number, met the onslaught and routed his army, and Patrick himself was slain.[[cite:cb34-lloyd-1258]] Laws, following the chronicler Matthew Paris, recorded that a Walter Malefant fell with him, and took him to be of Upton.[[cite:cb34-laws-upton]]",
     "Marchogai’r Malefantiaid gydag arglwyddi’r Mers yn erbyn tywysogion Cymru. Ym mis Medi 1258 roedd Patrick de Chaworth yn Aberteifi gyda llu mawr o holl arglwyddiaethau’r Mers yng ngorllewin Cymru, ac roedd cyfarfod i fod yng Nghilgerran â Dafydd ap Gruffudd, Maredudd ab Owain a Rhys Fychan. Yn lle hynny ymosododd Patrick arnynt yn ddirybudd ar noswaith 4 Medi. Safodd y Cymry, er eu bod yn llai o ran nifer, a chwalu ei fyddin, a lladdwyd Patrick ei hun.[[cite:cb34-lloyd-1258]] Cofnododd Laws, gan ddilyn y croniclwr Matthew Paris, i Walter Malefant syrthio gydag ef, a’i gymryd yn un o Upton.[[cite:cb34-laws-upton]]"),
    ("A century and a half later the land around Upton bought peace from Owain Glyndŵr. A commission of Francis à Court, lord of Pembroke, dated 14 November 1405, was sent to William Picton, Henry Malefant and Thomas Perrot.[[cite:cb34-fenton-docs]] It said that the people of the county, seeing that they could not resist Owain and those who held with him, had made a truce with him until the feast of Saint Philip and Saint James, for £200 in silver.[[cite:cb34-fenton-docs]] The three men were to collect the share owed by every tenant in the neighbourhood of Carew, at forty shillings for each knight’s fee, with set sums from the rectories of Carew, Lawrenny, Martletwy and other parishes.[[cite:cb34-fenton-docs]]",
     "Ganrif a hanner yn ddiweddarach prynodd y wlad o gwmpas Upton heddwch gan Owain Glyndŵr. Anfonwyd comisiwn gan Francis à Court, arglwydd Penfro, dyddiedig 14 Tachwedd 1405, at William Picton, Henry Malefant a Thomas Perrot.[[cite:cb34-fenton-docs]] Dywedai fod pobl y sir, o weld na allent wrthsefyll Owain a’r rhai a lynai wrtho, wedi gwneud cadoediad ag ef hyd ŵyl Sant Philip a Sant Iago, am £200 mewn arian.[[cite:cb34-fenton-docs]] Roedd y tri i gasglu’r gyfran oedd yn ddyledus gan bob tenant yng nghymdogaeth Caeriw, ar ddeugain swllt am bob ffi marchog, gyda symiau penodol o reithoriaethau Caeriw, Lawrenny, Martletwy a phlwyfi eraill.[[cite:cb34-fenton-docs]]"),
    ("The Malefants also held lands in Glamorgan. The monument of Sir Thomas Malefant, once in the church of St Bartholomew the Less in London, named him baron of Wenvoe and lord of St George’s in Glamorgan, and lord of ‘Okneton’, that is Upton, and of Pyle in Pembrokeshire. He died on 8 May 1438.[[cite:cb34-ac-malefant]]",
     "Daliai’r Malefantiaid diroedd ym Morgannwg hefyd. Roedd cofeb Syr Thomas Malefant, a fu unwaith yn eglwys St Bartholomew the Less yn Llundain, yn ei enwi’n farwn Gwenfô ac yn arglwydd Sain Siorys ym Morgannwg, ac yn arglwydd ‘Okneton’, sef Upton, a Pyle yn Sir Benfro. Bu farw ar 8 Mai 1438.[[cite:cb34-ac-malefant]]"),
    ("## The House of Dinefwr Comes to Upton",
     "## Tŷ Dinefwr yn Dod i Upton"),
    ("In the 15th century Upton passed by marriage to a Welsh line.[[cite:cb34-cadw-upton]] Fenton wrote that the male line of the Pembrokeshire Malefants ended with Henry Malefant, whose daughter and coheiress Alice married Owain, second son of Gruffudd ap Nicolas of Dinefwr. Their descendants took the surname Bowen, from ab Owain.[[cite:cb34-fenton-upton,cb34-laws-upton]]",
     "Yn y 15fed ganrif aeth Upton drwy briodas i linach Gymreig.[[cite:cb34-cadw-upton]] Ysgrifennodd Fenton i linach wrywaidd Malefantiaid Sir Benfro ddod i ben gyda Henry Malefant, a briododd ei ferch a’i gydaeres Alice ag Owain, ail fab Gruffudd ap Nicolas o Ddinefwr. Cymerodd eu disgynyddion y cyfenw Bowen, o ab Owain.[[cite:cb34-fenton-upton,cb34-laws-upton]]"),
    ("Gruffudd ap Nicolas was the leading figure in the government of south Wales in the middle of the 15th century. He was sheriff of Carmarthenshire in 1436, and he was judge over the poets at the Carmarthen eisteddfod, where the chair went to Dafydd ab Edmwnd and the bardic metres were set in order.[[cite:d2r-gapn-dwb]] His son Owain, heir of Bryn y Beirdd, was the companion of the poet Lewys Glyn Cothi, and Owain’s brother Thomas was the father of Sir Rhys ap Thomas.[[cite:d2r-gapn-dwb]] The Bowens held Upton for generations, and a branch of the family flourished at Williamston, near the Haven.[[cite:cb34-laws-upton,cb34-fenton-upton]]",
     "Gruffudd ap Nicolas oedd prif ffigur llywodraeth de Cymru yng nghanol y 15fed ganrif. Bu’n siryf sir Gaerfyrddin yn 1436, ac ef oedd y beirniad ar y beirdd yn eisteddfod Caerfyrddin, lle’r aeth y gadair i Ddafydd ab Edmwnd ac y rhoddwyd trefn ar fesurau cerdd dafod.[[cite:d2r-gapn-dwb]] Roedd ei fab Owain, etifedd Bryn y Beirdd, yn gydymaith i’r bardd Lewys Glyn Cothi, a brawd Owain, Thomas, oedd tad Syr Rhys ap Thomas.[[cite:d2r-gapn-dwb]] Daliodd y Bowen Upton am genedlaethau, a ffynnodd cangen o’r teulu yn Williamston, ger yr Hafan.[[cite:cb34-laws-upton,cb34-fenton-upton]]"),
    ("## The Chapel of Saint Giles",
     "## Capel Sant Silyn"),
    ("The chapel stands a few steps from the castle and dates from the 12th or 13th century. It was the only church in the parish and, in effect, the castle’s own chapel.[[cite:cb34-cadw-chapel]] The lord of Upton was patron of the church of Nash, and a case put to counsel in 1722 recorded the tradition that the rector of Nash, while unmarried, lived at Upton with the patron and ate at his table.[[cite:cb34-rcahmw-upton,cb34-cadw-chapel]]",
     "Saif y capel ychydig gamau o’r castell, ac mae’n dyddio o’r 12fed neu’r 13eg ganrif. Hwn oedd unig eglwys y plwyf ac, i bob pwrpas, capel y castell ei hun.[[cite:cb34-cadw-chapel]] Arglwydd Upton oedd noddwr eglwys Nash, a chofnododd achos a roddwyd gerbron cyfreithiwr yn 1722 y traddodiad fod rheithor Nash, tra oedd yn ddibriod, yn byw yn Upton gyda’r noddwr ac yn bwyta wrth ei fwrdd.[[cite:cb34-rcahmw-upton,cb34-cadw-chapel]]"),
    ("In the north wall of the nave lies the effigy of William Malefant, who died in 1362, in chain-mail under a richly carved canopy with tall sides bearing small carved figures.[[cite:cb34-cadw-chapel]] Fenton saw these figures as ‘the apostles in elegant niches’.[[cite:cb34-fenton-upton]] In the chancel lies a lady of the Malefant family under an ogee canopy, with a worn slab carved with a head and a long cross.[[cite:cb34-cadw-chapel,cb34-rcahmw-upton]] The Royal Commission wrote that these effigies represent Malefants of the 14th century.[[cite:cb34-rcahmw-upton]]",
     "Yn wal ogleddol corff yr eglwys gorwedd delw William Malefant, a fu farw yn 1362, mewn arfwisg gadwyn dan ganopi cerfiedig cyfoethog ag ochrau uchel a ffigurau bach cerfiedig arnynt.[[cite:cb34-cadw-chapel]] Gwelodd Fenton y ffigurau hyn fel yr apostolion mewn cilfachau cain.[[cite:cb34-fenton-upton]] Yn y gangell gorwedd gwraig o deulu Malefant dan ganopi ogee, gyda charreg dreuliedig ac arni ben a chroes hir.[[cite:cb34-cadw-chapel,cb34-rcahmw-upton]] Ysgrifennodd y Comisiwn Brenhinol mai Malefantiaid y 14eg ganrif yw’r delwau hyn.[[cite:cb34-rcahmw-upton]]"),
    ("A fourth effigy, a knight in mail of the 13th century, was brought to Upton from the churchyard of Nash.[[cite:cb34-rcahmw-upton,cb34-cadw-chapel]] Fenton heard the local tradition that this knight died abroad, that his body was landed at Cosheston Pill below the church, and that he was ‘an admiral and a giant’.[[cite:cb34-fenton-upton]] On the wall of the nave a stone fist reaches out to hold a taper, which Cadw calls ‘a unique candle-holder’. The chapel also keeps a Norman font that the Royal Commission called ‘one of the most perfect examples of the type in the county’.[[cite:cb34-cadw-chapel,cb34-rcahmw-upton]]",
     "Daethpwyd â phedwaredd ddelw, marchog mewn arfwisg gadwyn o’r 13eg ganrif, i Upton o fynwent Nash.[[cite:cb34-rcahmw-upton,cb34-cadw-chapel]] Clywodd Fenton y traddodiad lleol i’r marchog hwn farw dramor, i’w gorff gael ei lanio ym Mhwll Cosheston islaw’r eglwys, ac mai ‘llyngesydd a chawr’ ydoedd.[[cite:cb34-fenton-upton]] Ar wal corff yr eglwys mae dwrn carreg yn estyn allan i ddal tapr, a eilw Cadw yn ddaliwr cannwyll unigryw. Mae’r capel hefyd yn cadw bedyddfaen Normanaidd a alwodd y Comisiwn Brenhinol yn un o’r enghreifftiau mwyaf perffaith o’i fath yn y sir.[[cite:cb34-cadw-chapel,cb34-rcahmw-upton]]"),
    ("## Later Years at Upton",
     "## Blynyddoedd Diweddarach yn Upton"),
    ("The Bowen estate later fell among coheiresses and was sold.[[cite:cb34-fenton-upton]] In the late 18th century John Tasker, who had made his fortune in India, bought Upton when it lay in ruins. By the marriage of his niece it passed to the Rev. William Evans.[[cite:cb34-cadw-upton,cb34-lewis-upton]] When Fenton came, little was left ‘besides the entrance between two bastions finely overgrown with ivy’.[[cite:cb34-fenton-upton]] The house was greatly enlarged in the 17th and 19th centuries, and in 1927 it was sold to Stanley Neale, whose family still owns it.[[cite:cb34-cadw-upton]] In 1976 the castle grounds were taken into the care of the National Park and opened to the public, and in 1978 the chapel was restored inside.[[cite:cb34-cadw-upton,cb34-cadw-chapel]]",
     "Yn ddiweddarach syrthiodd stad y Bowen i blith cydaeresau a’i gwerthu.[[cite:cb34-fenton-upton]] Ddiwedd y 18fed ganrif prynodd John Tasker, a wnaeth ei ffortiwn yn India, Upton pan oedd yn adfail. Drwy briodas ei nith aeth i’r Parch. William Evans.[[cite:cb34-cadw-upton,cb34-lewis-upton]] Pan ddaeth Fenton, ychydig oedd ar ôl heblaw’r fynedfa rhwng dau dŵr dan orchudd hardd o eiddew.[[cite:cb34-fenton-upton]] Helaethwyd y tŷ’n fawr yn yr 17eg a’r 19eg ganrif, ac yn 1927 fe’i gwerthwyd i Stanley Neale, ac mae ei deulu’n berchen arno o hyd.[[cite:cb34-cadw-upton]] Yn 1976 cymerwyd tiroedd y castell i ofal y Parc Cenedlaethol a’u hagor i’r cyhoedd, ac yn 1978 adferwyd y capel y tu mewn.[[cite:cb34-cadw-upton,cb34-cadw-chapel]]"),
    ("Upton keeps a whole story of the Haven in one small place. Its towers were raised by the Malefants in sight of Carew, the old royal land of the princes of south Wales. Its lord Henry Malefant was named to gather the payment around Carew for the truce bought from Owain Glyndŵr, and in the 15th century the house passed to the line of Gruffudd ap Nicolas of Dinefwr. Cadw lists it today as a rare medieval fortified house surviving ‘in a good state of completeness’.[[cite:cb34-fenton-upton,cb34-fenton-docs,cb34-cadw-upton]]",
     "Mae Upton yn cadw hanes cyfan yr Hafan mewn un lle bach. Codwyd ei dyrau gan y Malefantiaid yng ngolwg Caeriw, hen dir brenhinol tywysogion y de. Enwyd ei arglwydd Henry Malefant i gasglu’r tâl o gwmpas Caeriw am y cadoediad a brynwyd oddi wrth Owain Glyndŵr, ac yn y 15fed ganrif aeth y tŷ i linach Gruffudd ap Nicolas o Ddinefwr. Mae Cadw yn ei restru heddiw’n dŷ caerog canoloesol prin sydd wedi goroesi’n gyflawn iawn.[[cite:cb34-fenton-upton,cb34-fenton-docs,cb34-cadw-upton]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-carew-castle.html | Carew Castle",
     "-> place-carew-castle.html | Castell Caeriw"),
    ("-> place-picton-castle.html | Picton Castle",
     "-> place-picton-castle.html | Castell Picton"),
    ("-> place-llawhaden-castle.html | Llawhaden Castle",
     "-> place-llawhaden-castle.html | Castell Llanhuadain"),
    ("-> place-cilgerran-castle.html | Cilgerran Castle",
     "-> place-cilgerran-castle.html | Castell Cilgerran"),
    ("-> town-pembroke.html | Pembroke, the town",
     "-> town-pembroke.html | Tref Penfro"),
    ("-> person-nest.html | Nest ferch Rhys",
     "-> person-nest.html | Nest ferch Rhys"),
    ("-> person-owain-glyndwr.html | Owain Glyndŵr",
     "-> person-owain-glyndwr.html | Owain Glyndŵr"),
    ("-> person-rhys-ap-thomas.html | Sir Rhys ap Thomas",
     "-> person-rhys-ap-thomas.html | Syr Rhys ap Thomas"),
    ("-> person-lewys-glyn-cothi.html | Lewys Glyn Cothi",
     "-> person-lewys-glyn-cothi.html | Lewys Glyn Cothi"),
    ("-> person-dafydd-ab-edmwnd.html | Dafydd ab Edmwnd",
     "-> person-dafydd-ab-edmwnd.html | Dafydd ab Edmwnd"),
])


PLACES = [
    ("st-illtyds-motte", "St Illtyd’s Motte", "Mwnt Sant Illtud", "medieval", 51.71056, -3.13428, "1066–1540",
         "castle", "",
         "The medieval castle mound beside St Illtyd’s church, Llanhilleth, high above the Ebbw in the uplands of Gwynllŵg.",
         "Y twmpath castell canoloesol wrth eglwys Sant Illtud, Llanhiledd, yn uchel uwchben afon Ebwy yn ucheldir Gwynllŵg."),
    ("tinboeth-castle", "Tinboeth Castle", "Castell Tinboeth", "medieval", 52.36924, -3.33711, "late 1200s", "castle", "",
         "The stone castle inside an Iron Age hillfort above the Ithon near Llananno, in Maelienydd, where Llywelyn ap Gruffudd threw down the fortress.",
         "Y castell carreg o fewn bryngaer o Oes yr Haearn uwchben Ieithon ger Llananno, ym Maelienydd, lle taflodd Llywelyn ap Gruffudd y gaer i lawr."),
    ("upton-castle", "Upton Castle", "Castell Upton", "medieval", 51.70600, -4.86640, "1290s", "castle", "",
         "The fortified house of the Malefants above a creek of Milford Haven near Carew, with its chapel of Saint Giles and their effigies.",
         "Tŷ caerog y Malefantiaid uwchben cilfach o Aberdaugleddau ger Caeriw, gyda’i gapel Sant Silyn a’u delwau."),
]

PHOTOS = {
    "st-illtyds-motte": ("St Illtyd church, Llanhiledd - geograph.org.uk - 3077767.jpg",
                              "St Illtyd’s church, Llanhilleth, which stands beside the motte",
                              "Eglwys Sant Illtud, Llanhiledd, sy’n sefyll wrth ymyl y mwnt",
                              "Philip Halling, CC BY-SA 2.0"),
    "tinboeth-castle": ("Castell Tinboeth - geograph.org.uk - 8094555.jpg", "Castell Tinboeth, near Llananno in Maelienydd",
                              "Castell Tinboeth, ger Llananno ym Maelienydd", "Chris Andrews, CC BY-SA 2.0"),
    "upton-castle": ("Towers built in to Upton Castle - geograph.org.uk - 8002915.jpg", "The medieval towers of the Malefants built into Upton Castle",
                          "Tyrau canoloesol y Malefantiaid yn rhan o Gastell Upton", "David Medcalf, CC BY-SA 2.0"),
}
