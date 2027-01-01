"""Shorter castle pages (Ifan, 7 December 2026: one five-minute page for each "group C" castle). File b39, the last
of group C: Twmpath Motte (new place "twmpath-motte", the motte at Rhiwbina below the Wenallt), Twyn Castell (new place
"twyn-castell", the motte by Gelligaer in Senghenydd Uwch Caeach), Ty'n-y-Celyn Castle Mound (new place
"tyn-y-celyn-castle-mound", in Lower Pennant, Mochnant Uwch Rhaeadr) and Twyn Tudur (new place "twyn-tudur", the
mound by St Tudur's church, Mynyddislwyn, in upland Gwynllŵg). Same format as src/place_long_castle_b38.py, written as
(English, Cymraeg) pairs. None had a place, LONG, GROW or ADD entry before. New sources, prefix cb39-, each opened and
read on 1 January 2027. Ystrad Peithyll is told on its battle page; Twyn y Gregen (Cadw MM080) was left for want of
sources (its 1936 excavation report in Arch. Camb. 91 could not be opened from the cloud).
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





# ---------- twmpath-motte ----------
# ---------- Twmpath Motte, Rhiwbina (fragment for src/place_long_castle_b39.py; uses the b36 helpers _s, _page, _AO,
# _BHO, _SAM, _CADW, _LEWIS). New place "twmpath-motte". New sources, prefix cb39-, each opened and read on 1 January
# 2027: Cadw scheduled-monument full reports GM017 (record 3465, Twmpath, Rhiwbina) and GM097 (record 3380, Wenallt
# Camp); Samuel Lewis, Topographical Dictionary of Wales (1849), Whitchurch, on British History Online; J. S. Corbett,
# Glamorgan: Papers and Notes on the Lordship and its Members, ed. D. R. Paterson (Cardiff, 1925), pp. 40-43, 54-58,
# 125-126 and 169-172. Older keys reused for what their notes say: cb14-cns-kibur, cb14-cadw-morgraig, cp-lloyd-ifor,
# cf-gerald-ivor, cf-morgan-ivor, cb14-lloyd-senghenydd, cp-lloyd-753, cp-lom-130, cp-vita, pg-bren-dwb, cp-lom-157,
# cp-cpr-1316.
# Not found from the cloud: the Royal Commission's Glamorgan inventory volume on early castles is not on the Internet
# Archive (the 1976 prehistoric volume is lending-only, 403), Coflein answers 403; no charter, chronicle or survey read
# here names the mound or its builder, so the page gives no builder or date closer than Cadw's "medieval".

_CORB39 = ("John Stuart Corbett, ed. D. R. Paterson (Cardiff: William Lewis for the Cardiff Naturalists’ Society, 1925); "
           "Internet Archive",
           "John Stuart Corbett, gol. D. R. Paterson (Caerdydd: William Lewis dros Gymdeithas Naturiaethwyr Caerdydd, "
           "1925); Internet Archive")
_CORB39_URL = _AO + "glamorganpapersn0000john"
_CORB39_T = "Glamorgan: Papers and Notes on the Lordship and its Members"

_s("cb39-cadw-twmpath", "Cadw", "Cadw", "Twmpath, Rhiwbina: scheduled monument GM017, full report", *_CADW,
   "Reference GM017, ‘Twmpath, Rhiwbina’, designated 23/07/1930; Cardiff, community of Rhiwbina; easting 315376, "
   "northing 182199; Defence, motte, medieval. The remains of a motte of the medieval period (c. 1066–1540 AD). The motte "
   "is large and stands in a grass field on the edge of a built-up area; about 6m high with steep sides; the top is 16m "
   "in diameter, grass-covered and flat, with a slight depression on the south side, eroded in places, especially on the "
   "west. It is surrounded by a ditch: on the east 4–5m wide with an outer depth of c. 1.2m, on the west 4m wide and "
   "c. 1m deep, on the north and south shallower and very gently sloping. Of national importance for its potential to "
   "enhance knowledge of medieval defensive practices; well preserved and an important relic of the medieval landscape; "
   "a strong probability of structural evidence and intact deposits.",
   "Cyfeirnod GM017, ‘Twmpath, Rhiwbina’, dynodwyd 23/07/1930; Caerdydd, cymuned Rhiwbina; dwyreiniad 315376, "
   "gogleddiad 182199; amddiffynnol, mwnt, canoloesol. Olion mwnt o’r cyfnod canoloesol (tua 1066–1540 OC). Mae’r mwnt "
   "yn fawr ac yn sefyll mewn cae glas ar ymyl ardal adeiledig; tua 6m o uchder ag ochrau serth; mae’r copa’n 16m ar "
   "draws, yn wastad a than laswellt, gyda phant bach ar yr ochr ddeheuol, ac wedi erydu mewn mannau, yn enwedig ar y "
   "gorllewin. Mae ffos o’i gwmpas: ar y dwyrain 4–5m o led a thua 1.2m o ddyfnder allanol, ar y gorllewin 4m o led a "
   "thua 1m o ddyfnder, ar y gogledd a’r de yn fasach ac yn goleddu’n dyner iawn. O bwysigrwydd cenedlaethol am ei "
   "botensial i ehangu ein gwybodaeth am ddulliau amddiffyn canoloesol; wedi’i gadw’n dda ac yn grair pwysig o’r "
   "dirwedd ganoloesol; tebygolrwydd cryf o dystiolaeth adeileddol a dyddodion cyfan.",
   _SAM + "3465")

_s("cb39-cadw-wenallt-twmpath", "Cadw", "Cadw", "Wenallt Camp, Rhiwbina: scheduled monument GM097, full report", *_CADW,
   "Reference GM097, ‘Wenallt Camp, Rhiwbina’; Cardiff, community of Rhiwbina; easting 315210, northing 182758; "
   "Defence, hillfort, prehistoric. A defended enclosure, probably of the Iron Age (c. 800 BC – AD 74), on the south end "
   "of a spur overlooking Cardiff: a single banked enclosure of roughly oval outline, with old quarry workings north of "
   "it; the bank is up to about 2m high outside, with a small ditch on the north-west and north. Set beside the grid "
   "reference of Twmpath (Cadw GM017: 315376, 182199), this puts the camp about 580 metres, a third of a mile, "
   "north-north-west of the motte.",
   "Cyfeirnod GM097, ‘Wenallt Camp, Rhiwbina’; Caerdydd, cymuned Rhiwbina; dwyreiniad 315210, gogleddiad 182758; "
   "amddiffynnol, bryngaer, cynhanesyddol. Lloc amddiffynnol, o Oes yr Haearn mae’n debyg (tua 800 CC – 74 OC), ar ben "
   "deheuol esgair uwchben Caerdydd: lloc hirgrwn ag un clawdd, a hen chwareli i’r gogledd ohono; mae’r clawdd hyd at "
   "tua 2m o uchder ar y tu allan, gyda ffos fechan ar y gogledd-orllewin a’r gogledd. O’i osod wrth gyfeirnod grid y "
   "Twmpath (Cadw GM017: 315376, 182199), mae hyn yn rhoi’r gaer tua thraean milltir i’r gogledd-ogledd-orllewin o’r mwnt.",
   _SAM + "3380")

_s("cb39-lewis-twmpath-whitchurch", "Lewis, 1849", "Lewis, 1849",
   "A Topographical Dictionary of Wales: Whitchurch (Glamorgan)", *_LEWIS,
   "Whitchurch, a parish partly in the hundred of Caerphilly and partly in that of Kibbor, 3 miles north-north-west of "
   "Cardiff, on the turnpike road from Cardiff to Merthyr Tydfil; ‘said to be the best barley parish in the Vale of "
   "Glamorgan’; Castell Coch ‘built by Ivor ab Cadivor (called also Ivor Bâch) to defend the pass up the valley of the "
   "Tâf’; the church dedicated to St Mary; ‘There are an encampment supposed to be of Roman construction, and a lofty "
   "tumulus; but nothing is known of their origin.’",
   "Yr Eglwys Newydd, plwyf yn rhannol yng nghantref Caerffili ac yn rhannol yng nghantref Cibwr, 3 milltir i’r "
   "gogledd-ogledd-orllewin o Gaerdydd, ar y ffordd dyrpeg o Gaerdydd i Ferthyr Tudful; ‘y plwyf haidd gorau ym Mro "
   "Morgannwg’, meddid; Castell Coch ‘a godwyd gan Ifor ap Cadifor (a elwir hefyd Ifor Bach) i amddiffyn y bwlch i fyny "
   "Dyffryn Taf’; yr eglwys wedi’i chysegru i Fair; ‘There are an encampment supposed to be of Roman construction, and a "
   "lofty tumulus; but nothing is known of their origin.’",
   _BHO + "pp419-438")

_s("cb39-corbett-twmpath-mottes", "Corbett, Glamorgan", "Corbett, Morgannwg", _CORB39_T + ", pp. 40–43", *_CORB39,
   "Senghenydd, Miscin, Glynrhondda and Avan were in the hands of Welsh lords, who held under the chief lord but were "
   "no doubt practically independent; ‘Various abandoned mounds which probably have been “mottes” on which wooden castles "
   "existed (but which have not been fully explored) may represent either temporarily successful Norman attempts or "
   "erection of Welsh [lords] in imitation of the Norman practice’; the status of Whitchurch, Radyr, Pentyrch and Clun, "
   "often called manors in medieval documents, seems to point the same way; Ivor Bach surprised Cardiff Castle and took "
   "Earl William prisoner (Giraldus and the Annals of Margam, the latter giving 1158); in 1262 Senghenydd remained Welsh, "
   "its lord owing only a horse and arms at death; in 1266 Gilbert de Clare dispossessed and imprisoned Griffith ap Rhys, "
   "the last Welsh lord of Senghenydd. p. 43: the north-eastern part of Kibbor was ‘the country (patria) of the Welshmen "
   "of Kibbor, who held their lands in Welshery, and were subject to no service except suit to the Comitatus at Cardiff’.",
   "Roedd Senghennydd, Meisgyn, Glynrhondda ac Afan yn nwylo arglwyddi Cymreig, a ddaliai dan y prif arglwydd ond a oedd "
   "yn annibynnol i bob pwrpas; gall amryw domennydd segur a fu’n fwnt i gestyll pren (heb eu llawn archwilio) gynrychioli "
   "ymgais Normanaidd a lwyddodd am dro, neu waith arglwyddi Cymreig yn dilyn arfer y Normaniaid; mae statws yr Eglwys "
   "Newydd, Radur, Pentyrch a’r Clun, a elwir yn faenorau mewn dogfennau canoloesol, yn pwyntio’r un ffordd; synnodd Ifor "
   "Bach Gastell Caerdydd a chipio’r Iarll William (Gerallt ac Annales de Margan, yr olaf yn rhoi 1158); yn 1262 roedd "
   "Senghennydd yn Gymreig o hyd, a’i harglwydd yn ddyledus o ddim ond march ac arfau wrth farw; yn 1266 difeddiannodd a "
   "charcharodd Gilbert de Clare Ruffudd ap Rhys, arglwydd Cymreig olaf Senghennydd. t. 43: gelwid rhan ogledd-ddwyreiniol "
   "Cibwr yn ‘wlad (patria) Cymry Cibwr’, a ddaliai eu tiroedd yn ôl arfer Cymreig, heb ddyletswydd ond mynychu’r llys sir yng "
   "Nghaerdydd.",
   _CORB39_URL)

_s("cb39-corbett-twmpath-senghenydd", "Corbett, Glamorgan", "Corbett, Morgannwg", _CORB39_T + ", pp. 54–58", *_CORB39,
   "Senghenydd, by far the largest of the old member lordships, remained under Welsh lords until 1266; Giraldus counted "
   "it as the fourth part of a cantref in the diocese of Llandaff; a Book of Llandaff grant of Bishop Joseph’s time "
   "(1022–1046) places land reaching to the sea in Senghenydd, which would make Senghenydd include Kibbor; it contains "
   "Merthyr Tydfil, Gelligaer, Llanfabon, Eglwysilan, Van, Rudry, part of Michaelston-y-fedw ‘and nearly the whole of "
   "Whitchurch’; Senghenydd supra lies north of the Caiach brook, subtus south of it. Ifor Bach’s descendants as lords: "
   "Griffith ap Ifor, Rhys ap Griffith, Griffith ap Rhys; about 1170 Earl William confirmed a grant to Margam made by "
   "Griffith son of Ifor for founding a monastery; in 1242 Rhys ap Griffith, Howel ap Meredith and Gilbert de Turberville "
   "fought one another, and Rhys gave his son as hostage at Cardiff; the Extent of 1262 shows Griffith ap Rhys holding two "
   "commotes in Senghenydd owing only a heriot of a horse and arms; in 1268 Gilbert de Clare began Caerphilly, and "
   "Llewelyn ap Griffith, who claimed to be over-lord of Senghenydd, attacked it. In 1295, the year of Gilbert’s death, "
   "‘a great Welsh rising, which was put down by King Edward I in person’, left nearly complete destruction in "
   "Senghenydd except the castle; at Whitchurch (Album Monasterium), though the mill had been burnt, receipts came to "
   "£9 4s. 2d., and rents of customary tenants there suggest Whitchurch was annexed earlier than the rest of Senghenydd.",
   "Senghennydd, y fwyaf o lawer o’r hen arglwyddiaethau aelod, a fu dan arglwyddi Cymreig hyd 1266; cyfrifai Gerallt hi "
   "yn bedwaredd ran cantref yn esgobaeth Llandaf; mae grant yn Llyfr Llandaf o gyfnod yr Esgob Joseff (1022–1046) yn "
   "rhoi tir hyd y môr yn Senghennydd, a fyddai’n cynnwys Cibwr yn Senghennydd; mae’n cynnwys Merthyr Tudful, Gelli-gaer, "
   "Llanfabon, Eglwysilan, y Fan, Rhydri, rhan o Lanfedw ‘a bron y cyfan o’r Eglwys Newydd’; Senghennydd Uwch Caiach i’r "
   "gogledd o nant Caiach, Is Caiach i’r de. Disgynyddion Ifor Bach yn arglwyddi: Gruffudd ab Ifor, Rhys ap Gruffudd, "
   "Gruffudd ap Rhys; tua 1170 cadarnhaodd yr Iarll William rodd i Fargam a wnaed gan Ruffudd fab Ifor i sefydlu "
   "mynachlog; yn 1242 ymladdodd Rhys ap Gruffudd, Hywel ap Maredudd a Gilbert de Turberville â’i gilydd, a rhoddodd Rhys "
   "ei fab yn wystl yng Nghaerdydd; dengys Stent 1262 Ruffudd ap Rhys yn dal dau gwmwd yn Senghennydd heb ddyled ond "
   "ebediw o farch ac arfau; yn 1268 dechreuodd Gilbert de Clare Gaerffili, ac ymosododd Llywelyn ap Gruffudd, a hawliai "
   "fod yn arglwydd ar Senghennydd, arno. Yn 1295, blwyddyn marw Gilbert, gadawodd ‘gwrthryfel Cymreig mawr’, a roddwyd i "
   "lawr gan Edward I ei hun, ddinistr bron yn llwyr yn Senghennydd ac eithrio’r castell; yn yr Eglwys Newydd (Album "
   "Monasterium), er llosgi’r felin, daeth y derbyniadau i £9 4s. 2g., ac mae rhenti tenantiaid caeth yno’n awgrymu i’r "
   "Eglwys Newydd gael ei chyfeddiannu’n gynt na gweddill Senghennydd.",
   _CORB39_URL)

_s("cb39-corbett-twmpath-kibbor", "Corbett, Glamorgan", "Corbett, Morgannwg", _CORB39_T + ", pp. 125–126, 169–172",
   *_CORB39,
   "pp. 169–172: Kibbor was an old commote, afterwards a lordship; Leland: ‘Kibworth lyith from the Mouthe of Remney up "
   "to an Hille in the same Commote caullid Keuen On … This Hille goith as a Waulle over-thwart betwix the Rivers of "
   "Thaue and Remny’; Kibbor comprised Roath, Llanedeyrn, Llanishen, Lisvane, the parts of St John’s and St Mary’s east "
   "of the Taff and part of Whitchurch; ‘Whitchurch was a member of Senghenydd, but the bounds of the Lordship did not "
   "include the whole of the modern parish’; the boundary of Kibbor from the Taff to Cefn Onn matched the boundary "
   "between the lordships of Kibbor and Senghenydd; Rhys Myryke: Kybor was ‘endued with libertyes and priviledges above "
   "the rest … and therefore termed, in Welsh “Comod Bryniol”’; the coroner of Glamorgan had to hold lands in Kibbor. "
   "pp. 125–126: a Book of Llandaff grant headed ‘Riu Brein’ shows that the western part of the Cefn Onn ridge, "
   "including the site on which Castell Coch was afterwards built, was given to Llandaff.",
   "tt. 169–172: hen gwmwd oedd Cibwr, arglwyddiaeth wedyn; Leland: mae Cibwr yn ymestyn o aber Rhymni hyd fryn yn yr un "
   "cwmwd a elwir Cefn Onn, sy’n mynd fel mur ar draws rhwng afonydd Taf a Rhymni; cynhwysai Cibwr y Rhath, Llanedern, "
   "Llanisien, Llys-faen, rhannau plwyfi Sant Ioan a’r Santes Fair i’r dwyrain o Daf a rhan o’r Eglwys Newydd; ‘aelod o "
   "Senghennydd oedd yr Eglwys Newydd, ond nid oedd ffiniau’r arglwyddiaeth yn cynnwys y plwyf cyfan’; cyfatebai ffin "
   "Cibwr o Daf i Gefn Onn i’r ffin rhwng arglwyddiaethau Cibwr a Senghennydd; Rhys Meurug: roedd gan Gibwr ‘ryddid a "
   "breintiau uwchlaw’r gweddill … ac felly fe’i gelwid yn Gymraeg yn “Comod Bryniol”’; rhaid oedd i grwner Morgannwg "
   "ddal tir yng Nghibwr. tt. 125–126: dengys grant yn Llyfr Llandaf dan y pennawd ‘Riu Brein’ i ran orllewinol crib Cefn "
   "Onn, gan gynnwys y safle lle codwyd Castell Coch wedyn, gael ei rhoi i Landaf.",
   _CORB39_URL)


LONG["twmpath-motte"] = _page([
    ("Twmpath is a castle mound of the Middle Ages at Rhiwbina, on the northern edge of Cardiff, standing at the foot of "
     "the Wenallt where the last ridge of the uplands looks down over the plain of the Taff and the Rhymney. It lay in the "
     "borderland between Cibwr, the commote of the Cardiff plain, and Senghenydd, the hill lordship that Ifor Bach and his "
     "descendants ruled as Welsh lords until the 1260s. The mound is about 6 metres high with steep sides and a flat top "
     "16 metres across, ringed by its ditch, and it has been protected since 1930. Cadw counts it a monument of national "
     "importance and an important relic of the medieval landscape.[[cite:cb39-cadw-twmpath,cb39-corbett-twmpath-kibbor,cb39-corbett-twmpath-senghenydd]]",
     "Mwnt castell o’r Oesoedd Canol yw’r Twmpath yn Rhiwbina, ar ymyl ogleddol Caerdydd, wrth droed y Wenallt lle mae "
     "crib olaf yr ucheldir yn edrych i lawr dros wastadedd Taf a Rhymni. Safai ar y ffin rhwng Cibwr, cwmwd gwastadedd "
     "Caerdydd, a Senghennydd, yr arglwyddiaeth fynyddig a reolwyd gan Ifor Bach a’i ddisgynyddion yn arglwyddi Cymreig hyd "
     "y 1260au. Mae’r twmpath tua 6 metr o uchder, ag ochrau serth a chopa gwastad 16 metr ar draws, a’i ffos o’i gwmpas, "
     "ac fe’i gwarchodir er 1930. Mae Cadw yn ei gyfrif yn heneb o bwysigrwydd cenedlaethol ac yn grair pwysig o’r dirwedd "
     "ganoloesol.[[cite:cb39-cadw-twmpath,cb39-corbett-twmpath-kibbor,cb39-corbett-twmpath-senghenydd]]"),
    ("|| Stands | In a field on the edge of Rhiwbina, north Cardiff, at the foot of the Wenallt[[cite:cb39-cadw-twmpath,cb39-cadw-wenallt-twmpath]]",
     "|| Saif | Mewn cae ar ymyl Rhiwbina, gogledd Caerdydd, wrth droed y Wenallt[[cite:cb39-cadw-twmpath,cb39-cadw-wenallt-twmpath]]"),
    ("|| Kind | A motte with a ditch, about 6 metres high, its flat top 16 metres across[[cite:cb39-cadw-twmpath]]",
     "|| Math | Mwnt â ffos, tua 6 metr o uchder, a’i gopa gwastad 16 metr ar draws[[cite:cb39-cadw-twmpath]]"),
    ("|| Date | Medieval (Cadw: c. 1066–1540)[[cite:cb39-cadw-twmpath]]",
     "|| Dyddiad | Canoloesol (Cadw: tua 1066–1540)[[cite:cb39-cadw-twmpath]]"),
    ("|| Lordship | The borderland of Cibwr and Senghenydd, in the parish of Whitchurch[[cite:cb39-corbett-twmpath-kibbor]]",
     "|| Arglwyddiaeth | Ffindir Cibwr a Senghennydd, ym mhlwyf yr Eglwys Newydd[[cite:cb39-corbett-twmpath-kibbor]]"),
    ("|| Protected | A scheduled monument since 23 July 1930 (Cadw GM017)[[cite:cb39-cadw-twmpath]]",
     "|| Gwarchodir | Heneb gofrestredig er 23 Gorffennaf 1930 (Cadw GM017)[[cite:cb39-cadw-twmpath]]"),

    ("## The Mound Below the Wenallt",
     "## Y Twmpath dan y Wenallt"),
    ("The Twmpath stands in a grass field on the edge of the houses of Rhiwbina. Its sides rise steeply for about 6 "
     "metres to a flat, grassy top 16 metres across, with a slight hollow on the south side; a motte of this kind was crowned by a "
     "tower of timber or stone. A ditch runs all the way round. On the east it is 4 to 5 metres wide and about 1.2 metres deep on "
     "its outer side; on the west it is 4 metres wide and about a metre deep; on the north and south it is shallower, "
     "sloping gently. The rim of the top has eroded in places, above all on the west, yet the mound is well preserved, "
     "and Cadw judges that the buried remains of its buildings and the layers of its use survive "
     "intact.[[cite:cb39-cadw-twmpath]]",
     "Saif y Twmpath mewn cae glas ar ymyl tai Rhiwbina. Mae ei ochrau’n codi’n serth am tua 6 metr at gopa gwastad, "
     "glaswelltog, 16 metr ar draws, gyda phant bach ar yr ochr ddeheuol; coronid mwnt o’r math hwn gan dŵr o bren neu garreg. Mae ffos yn "
     "rhedeg yr holl ffordd o’i gwmpas. Ar y dwyrain mae’n 4 i 5 metr o led a thua 1.2 metr o ddyfnder ar ei hochr allanol; "
     "ar y gorllewin mae’n 4 metr o led a thua metr o ddyfnder; ar y gogledd a’r de mae’n fasach, yn goleddu’n dyner. Mae "
     "ymyl y copa wedi erydu mewn mannau, yn enwedig ar y gorllewin, ond mae’r twmpath wedi’i gadw’n dda, a barn Cadw "
     "yw bod olion claddedig ei adeiladau a haenau ei ddefnydd yn goroesi’n gyfan.[[cite:cb39-cadw-twmpath]]"),
    ("A third of a mile to the north-north-west, on the southern end of the spur of the Wenallt, is a far older work: an "
     "oval enclosure with a single bank, which Cadw dates to the Iron Age, looking out over Cardiff, with old quarry workings "
     "behind it.[[cite:cb39-cadw-wenallt-twmpath]] Samuel Lewis described the parish of Whitchurch in "
     "1849. He wrote of the ‘best barley parish in the Vale of Glamorgan’ and of Castell Coch guarding the pass of the Taff, "
     "and added that ‘there are an encampment supposed to be of Roman construction, and a lofty tumulus; but nothing is "
     "known of their origin’. Today Cadw records in Rhiwbina the camp on the Wenallt as a prehistoric enclosure and the Twmpath as a "
     "medieval motte, the mound of a castle.[[cite:cb39-lewis-twmpath-whitchurch,cb39-cadw-wenallt-twmpath,cb39-cadw-twmpath]]",
     "Draean milltir i’r gogledd-ogledd-orllewin, ar ben deheuol esgair y Wenallt, mae gwaith llawer hŷn: lloc hirgrwn ag "
     "un clawdd, a ddyddir gan Cadw i Oes yr Haearn, yn edrych allan dros Gaerdydd, a hen chwareli y tu ôl iddo.[[cite:cb39-cadw-wenallt-twmpath]] "
     "Disgrifiodd Samuel Lewis blwyf yr Eglwys Newydd yn 1849. Ysgrifennodd am ‘y plwyf "
     "haidd gorau ym Mro Morgannwg’ ac am Gastell Coch yn gwarchod bwlch Taf, gan ychwanegu bod yno wersyll y tybid ei fod o "
     "waith y Rhufeiniaid a thwmpath uchel, ond na wyddid dim am eu tarddiad. Heddiw mae Cadw yn cofnodi yn Rhiwbina y gaer ar y Wenallt "
     "yn lloc cynhanesyddol a’r Twmpath yn fwnt canoloesol, twmpath castell.[[cite:cb39-lewis-twmpath-whitchurch,cb39-cadw-wenallt-twmpath,cb39-cadw-twmpath]]"),

    ("## Where Cibwr Met Senghenydd",
     "## Lle Cyfarfu Cibwr a Senghennydd"),
    ("The ridge above the Twmpath was the great divide of this country. John Leland described the commote of Cibwr running "
     "from the mouth of the Rhymney up to ‘an Hille in the same Commote caullid Keuen On’, which ‘goith as a Waulle "
     "over-thwart betwix the Rivers of Thaue and Remny’. South of that wall lay Cibwr, with Roath, Llanishen, Lisvane and "
     "part of Whitchurch. North of it lay Senghenydd. The line of Cibwr from the Taff to Cefn Onn was the line between the "
     "two lordships, and Whitchurch, a member of Senghenydd, was split between them. Cibwr had its own standing. Rhys "
     "Meurug called it the ‘Comod Bryniol’ for its liberties above the rest, the coroner of Glamorgan had to hold land "
     "there, and its north-eastern part was the patria of ‘the Welshmen of Kibbor’, who held their lands by Welsh custom "
     "and owed no service but attendance at the county court in Cardiff.[[cite:cb39-corbett-twmpath-kibbor,cb39-corbett-twmpath-mottes]]",
     "Y grib uwchben y Twmpath oedd rhaniad mawr y wlad hon. Disgrifiodd John Leland gwmwd Cibwr yn ymestyn o aber Rhymni "
     "hyd fryn yn yr un cwmwd a elwid Cefn Onn, a âi ‘fel mur’ ar draws rhwng afonydd Taf a Rhymni. I’r de o’r mur hwnnw "
     "roedd Cibwr, gyda’r Rhath, Llanisien, Llys-faen a rhan o’r Eglwys Newydd. I’r gogledd roedd Senghennydd. Ffin Cibwr o "
     "Daf i Gefn Onn oedd y ffin rhwng y ddwy arglwyddiaeth, a rhannwyd yr Eglwys Newydd, aelod o Senghennydd, rhyngddynt. "
     "Roedd gan Gibwr ei statws ei hun. Galwodd Rhys Meurug ef yn ‘Comod Bryniol’ am ei freintiau uwchlaw’r gweddill, rhaid "
     "oedd i grwner Morgannwg ddal tir yno, a’i ran ogledd-ddwyreiniol oedd patria ‘Cymry Cibwr’, a ddaliai eu tiroedd yn ôl "
     "arfer Cymreig heb ddyletswydd ond mynychu’r llys sir yng Nghaerdydd.[[cite:cb39-corbett-twmpath-kibbor,cb39-corbett-twmpath-mottes]]"),
    ("The hills themselves carried old names and old claims. A grant in the Book of Llandaff headed ‘Riu Brein’ gave the "
     "western part of the Cefn Onn ridge to the church of Llandaff, including the ground where Castell Coch was built long "
     "afterwards. Another grant, of the time of Bishop Joseph (1022–1046), placed land running down to the sea in "
     "Senghenydd, so that in those early days the name of Senghenydd reached over the plain as "
     "well.[[cite:cb39-corbett-twmpath-kibbor,cb39-corbett-twmpath-senghenydd]] Old documents also name a Castell Kibur. "
     "D. R. Paterson of the Cardiff Naturalists’ Society looked for it on high ground, since an early charter speaks of "
     "lands ‘subtus Kybur’, below Cibwr, and he pointed to the earthwork on the point of the Wenallt, the western end of "
     "Cefn Onn, on the hill above the Twmpath.[[cite:cb14-cns-kibur]]",
     "Roedd enwau hen a hawliau hen ar y bryniau eu hunain. Rhoddodd grant yn Llyfr Llandaf dan y pennawd ‘Riu Brein’ ran "
     "orllewinol crib Cefn Onn i eglwys Llandaf, gan gynnwys y tir lle codwyd Castell Coch ymhen hir. Gosododd grant arall, "
     "o gyfnod yr Esgob Joseff (1022–1046), dir a redai i lawr i’r môr yn Senghennydd, fel bod enw Senghennydd, yn y dyddiau "
     "cynnar hynny, yn ymestyn dros y gwastadedd hefyd.[[cite:cb39-corbett-twmpath-kibbor,cb39-corbett-twmpath-senghenydd]] "
     "Mae hen ddogfennau hefyd yn enwi Castell Kibur. Chwiliodd D. R. Paterson o Gymdeithas Naturiaethwyr Caerdydd amdano ar "
     "dir uchel, gan fod siarter gynnar yn sôn am diroedd ‘subtus Kybur’, islaw Cibwr, a chyfeiriodd at y gwrthglawdd ar "
     "drwyn y Wenallt, pen gorllewinol Cefn Onn, ar y bryn uwchben y Twmpath.[[cite:cb14-cns-kibur]]"),

    ("## The Welsh Lords of Senghenydd",
     "## Arglwyddi Cymreig Senghennydd"),
    ("Senghenydd, the hill country between the Taff and the Rhymney, was by far the largest of the member lordships of "
     "Glamorgan, and it stayed under Welsh lords until the 1260s, long after the Normans reached Cardiff. Its most famous lord "
     "was Ifor ap Meurig, Ifor Bach, whose wife Nest was a sister of the Lord Rhys. Gerald of Wales called him ‘a man of "
     "short stature, but of great courage’. When Earl William of Gloucester tried to take his mountain land from him, Ifor "
     "scaled the walls of Cardiff Castle by night, though 120 men-at-arms, a body of longbowmen and a strong watch guarded "
     "it, and carried the earl, the countess and their son off into the woods. He held them until all that had been taken "
     "was restored to him, with more land besides. The Annals of Margam give the year as 1158.[[cite:cb39-corbett-twmpath-senghenydd,cp-lloyd-ifor,cf-gerald-ivor,cb39-corbett-twmpath-mottes]]",
     "Senghennydd, y fro fynyddig rhwng Taf a Rhymni, oedd y fwyaf o lawer o arglwyddiaethau aelod Morgannwg, ac arhosodd "
     "dan arglwyddi Cymreig hyd y 1260au, ymhell wedi i’r Normaniaid gyrraedd Caerdydd. Ei harglwydd enwocaf oedd Ifor ap Meurig, "
     "Ifor Bach, a’i wraig Nest yn chwaer i’r Arglwydd Rhys. Galwodd Gerallt Gymro ef yn ‘ŵr byr o gorff ond o wroldeb "
     "mawr’. Pan geisiodd yr Iarll William o Gaerloyw ddwyn ei dir mynyddig oddi arno, dringodd Ifor furiau Castell Caerdydd "
     "liw nos, er bod 120 o wŷr arfog, llu o saethwyr bwa hir a gwyliadwriaeth gref yn ei warchod, a chludo’r iarll, yr "
     "iarlles a’u mab i’r coed. Cadwodd hwy nes cael yn ôl y cyfan a gymerwyd, a rhagor o dir hefyd. Mae Annales de Margan "
     "yn rhoi’r flwyddyn yn 1158.[[cite:cb39-corbett-twmpath-senghenydd,cp-lloyd-ifor,cf-gerald-ivor,cb39-corbett-twmpath-mottes]]"),
    ("His line held the hills after him. About 1170 his son Gruffudd ab Ifor gave land to Margam for the founding of a "
     "monastery, a gift Earl William confirmed, and in 1175 Gruffudd came with the Lord Rhys to Henry II. In 1211 "
     "Cadwallon ab Ifor Bach rose and ravaged the lowlands of Glamorgan. Gruffudd’s son Rhys was lord of Senghenydd in "
     "1242, when he gave his own son as a hostage at Cardiff. Rhys’s son Gruffudd ap Rhys appears in the Extent of 1262 "
     "holding two commotes in Senghenydd and owing nothing but a horse and arms at his death, which was independence in all "
     "but name. Early in 1267 Gilbert de Clare had him seized at Cardiff and sent across the sea to Kilkenny, and with him "
     "ended the rule of the house of Ifor Bach in Senghenydd.[[cite:cp-lloyd-ifor,cb39-corbett-twmpath-senghenydd,cb14-lloyd-senghenydd]]",
     "Daliodd ei linach y bryniau ar ei ôl. Tua 1170 rhoddodd ei fab Gruffudd ab Ifor dir i Fargam i sefydlu mynachlog, rhodd "
     "a gadarnhaodd yr Iarll William, ac yn 1175 daeth Gruffudd gyda’r Arglwydd Rhys at Harri II. Yn 1211 "
     "cododd Cadwallon ab Ifor Bach ac anrheithio iseldir Morgannwg. Mab Gruffudd, Rhys, oedd arglwydd Senghennydd yn 1242, "
     "pan roddodd ei fab ei hun yn wystl yng Nghaerdydd. Mae mab Rhys, Gruffudd ap Rhys, yn ymddangos yn Stent 1262 yn dal "
     "dau gwmwd yn Senghennydd heb ddyled ond march ac arfau wrth farw, sef annibyniaeth ym mhopeth ond enw. Yn gynnar yn "
     "1267 cipiwyd ef gan Gilbert de Clare yng Nghaerdydd a’i anfon dros y môr i Kilkenny, a chydag ef daeth rheolaeth "
     "teulu Ifor Bach yn Senghennydd i ben.[[cite:cp-lloyd-ifor,cb39-corbett-twmpath-senghenydd,cb14-lloyd-senghenydd]]"),

    ("## Mounds of the Borderland",
     "## Tomennydd y Ffindir"),
    ("No charter or chronicle names the Twmpath or the man who raised it. John Stuart Corbett, writing of "
     "the Welsh lordships of Glamorgan, set such mounds in the long contest between the plain and the hills. The abandoned "
     "mottes of these lordships, once crowned with wooden castles, mark either Norman pushes into Welsh country that held "
     "for a time, or works raised by Welsh lords after the Norman fashion. He saw the same contest in the manors of "
     "Whitchurch, Radyr, Pentyrch and Clun on the edge of the hill lordships. At Whitchurch the rents of customary tenants, "
     "rare in the hill country, led him to judge that this part of Senghenydd passed out of Welsh hands earlier than the "
     "rest.[[cite:cb39-corbett-twmpath-mottes,cb39-corbett-twmpath-senghenydd]]",
     "Nid oes siarter na chronicl sy’n enwi’r Twmpath na’r gŵr a’i cododd. Gosododd John Stuart Corbett, wrth "
     "ysgrifennu am arglwyddiaethau Cymreig Morgannwg, domennydd o’r fath yn yr ymryson hir rhwng y gwastadedd a’r bryniau. "
     "Mae mwntiau segur yr arglwyddiaethau hyn, a goronwyd gynt â chestyll pren, yn nodi naill ai ymgyrchoedd Normanaidd i "
     "wlad Gymreig a ddaliodd am dro, neu waith arglwyddi Cymreig yn dilyn dull y Normaniaid. Gwelai’r un ymryson ym "
     "maenorau’r Eglwys Newydd, Radur, Pentyrch a’r Clun ar ymyl yr arglwyddiaethau mynyddig. Yn yr Eglwys Newydd arweiniodd "
     "rhenti tenantiaid caeth, prin yn y bryniau, iddo farnu i’r rhan hon o Senghennydd fynd o ddwylo Cymreig yn gynt na’r "
     "gweddill.[[cite:cb39-corbett-twmpath-mottes,cb39-corbett-twmpath-senghenydd]]"),
    ("Once Gruffudd ap Rhys was gone, Gilbert de Clare fortified the whole edge of the hills. Early in 1268 he began "
     "Caerphilly, and Llywelyn ap Gruffudd, Prince of Wales, who claimed Senghenydd as its overlord, came south and in "
     "October 1270 destroyed the rising castle; in November 1271 he was about to do so again when the bishops of Lichfield "
     "and Worcester took the castle into the king’s keeping. Besides Caerphilly the earl built Castell Coch to guard the "
     "pass of the Taff, Morlais further north, and a round tower at Whitchurch to complete the "
     "chain.[[cite:cp-lloyd-753,cb39-corbett-twmpath-senghenydd,cb14-clark-lom,cp-lom-130]]",
     "Wedi i Ruffudd ap Rhys fynd, cadarnhaodd Gilbert de Clare holl ymyl y bryniau. Yn gynnar yn 1268 dechreuodd "
     "Gaerffili, a daeth Llywelyn ap Gruffudd, Tywysog Cymru, a hawliai Senghennydd yn arglwydd arni, tua’r de ac ym mis "
     "Hydref 1270 dinistrio’r castell oedd yn codi; ym mis Tachwedd 1271 roedd ar fin gwneud hynny eto pan gymerodd esgobion "
     "Caerlwytgoed a Chaerwrangon y castell i ofal y brenin. Yn ogystal â Chaerffili cododd yr iarll Gastell Coch i "
     "warchod bwlch Taf, Morlais ymhellach i’r gogledd, a thŵr crwn yn yr Eglwys Newydd i gwblhau’r "
     "gadwyn.[[cite:cp-lloyd-753,cb39-corbett-twmpath-senghenydd,cb14-clark-lom,cp-lom-130]]"),

    ("## Llywelyn Bren and the Hillsmen",
     "## Llywelyn Bren a Gwŷr y Bryniau"),
    ("The hills did not forget their lords. In 1295 a great Welsh rising, put down by Edward I in person, swept "
     "Senghenydd; afterwards nearly everything there but Caerphilly Castle lay in ruins, and even at Whitchurch the mill "
     "had been burnt.[[cite:cb39-corbett-twmpath-senghenydd]] Twenty years later the great-grandson of Ifor Bach rose. "
     "Llywelyn ap Gruffudd, called Llywelyn Bren, was a man of culture and wealth in Senghenydd and Meisgyn, ‘a great man "
     "and powerful in his own parts’, who had held high office under Gilbert de Clare. In the reign of Edward II he "
     "claimed the fortlet on his own ground at Whitchurch, and it was allowed him; G. T. Clark calls him the representative of Ifor Bach. When Payn de "
     "Turberville, keeper of Glamorgan from 1315, pushed him out of office, he went home secretly early in 1316 and raised "
     "the hillsmen.[[cite:pg-bren-dwb,cp-vita,cp-lom-130,cp-lom-157]]",
     "Nid anghofiodd y bryniau eu harglwyddi. Yn 1295 ysgubodd gwrthryfel Cymreig mawr, a roddwyd i lawr gan Edward I ei "
     "hun, drwy Senghennydd; wedyn roedd bron popeth yno ond Castell Caerffili yn adfeilion, a hyd yn oed yn yr Eglwys "
     "Newydd roedd y felin wedi’i llosgi.[[cite:cb39-corbett-twmpath-senghenydd]] Ugain mlynedd yn ddiweddarach cododd "
     "gor-ŵyr Ifor Bach. Roedd Llywelyn ap Gruffudd, a elwid Llywelyn Bren, yn ŵr diwylliedig a chyfoethog yn Senghennydd "
     "a Meisgyn, ‘gŵr mawr a nerthol yn ei barthau ei hun’, a fuasai’n dal swydd uchel dan Gilbert de Clare. Yn oes Edward "
     "II hawliodd y gaer fechan ar ei dir ei hun yn yr Eglwys Newydd, a’i chael; geilw G. T. Clark ef yn gynrychiolydd Ifor Bach. Pan wthiodd Payn de "
     "Turberville, ceidwad Morgannwg o 1315, ef o’i swydd, aeth adref yn ddirgel yn gynnar yn 1316 a chodi gwŷr y "
     "bryniau.[[cite:pg-bren-dwb,cp-vita,cp-lom-130,cp-lom-157]]"),
    ("His men attacked Caerphilly and burned its outer ward, and the king sent the Earl of Hereford, both Roger Mortimers "
     "and a great company against him. Llywelyn would not see his people destroyed for his sake. He came down from the "
     "hills and gave himself up without terms, and the chronicler of Edward II’s life recorded his words:[[cite:cp-vita,cp-cpr-1316]]",
     "Ymosododd ei wŷr ar Gaerffili a llosgi ei ward allanol, ac anfonodd y brenin Iarll Henffordd, y ddau Roger Mortimer "
     "a llu mawr yn ei erbyn. Ni fynnai Llywelyn weld ei bobl yn cael eu dinistrio o’i achos ef. Daeth i lawr o’r bryniau ac "
     "ildio heb amodau, a chofnododd croniclydd bywyd Edward II ei eiriau:[[cite:cp-vita,cp-cpr-1316]]"),
    ("> ‘I will give myself up for the whole people, for it is better that one man die than that the whole nation be "
     "exiled or put to the sword.’[[cite:cp-vita]]",
     "> ‘Rhoddaf fy hun i fyny dros yr holl bobl, oherwydd gwell yw i un farw nag i’r genedl gyfan gael ei halltudio neu "
     "ei rhoi i’r cleddyf.’[[cite:cp-vita]]"),
    ("He was held in the Tower of London until June 1317, and the Despensers seized his lands and put him to death at "
     "Cardiff; his killing was later among the charges laid against them. In February 1327, after the fall of Edward II, "
     "his sons Gruffudd, John, Meurig, Roger, William and Llywelyn recovered the family lands in Senghenydd, and the line "
     "of Ifor Bach held land in these hills once more.[[cite:pg-bren-dwb]]",
     "Fe’i cadwyd yn Nhŵr Llundain hyd Fehefin 1317, a chipiodd y Despenseriaid ei diroedd a’i ddienyddio yng Nghaerdydd; "
     "roedd ei ladd yn ddiweddarach ymhlith y cyhuddiadau yn eu herbyn. Ym mis Chwefror 1327, wedi cwymp Edward II, adferwyd "
     "tiroedd y teulu yn Senghennydd i’w feibion Gruffudd, John, Meurig, Roger, William a Llywelyn, a daliodd llinach Ifor "
     "Bach dir yn y bryniau hyn unwaith eto.[[cite:pg-bren-dwb]]"),

    ("## A Castle Mound on the Edge of the City",
     "## Twmpath Castell ar Ymyl y Ddinas"),
    ("The Twmpath now stands where the houses of Cardiff meet the fields and woods of the Wenallt, with the Iron Age camp "
     "above it on the spur and the ridge of Cefn Onn running east behind. It belongs to the borderland it always marked, "
     "between the plain of Cibwr and the hills of Senghenydd, where Ifor Bach’s line held out as Welsh lords into the "
     "1260s and Llywelyn Bren raised the hillsmen in 1316. Its ditch still rings it, its top is still level, "
     "and since July 1930 the law has protected it as a monument of national importance, a well-preserved medieval castle mound "
     "on the northern edge of the capital of Wales.[[cite:cb39-cadw-twmpath,cb39-cadw-wenallt-twmpath,cb39-corbett-twmpath-kibbor,pg-bren-dwb]]",
     "Saif y Twmpath heddiw lle mae tai Caerdydd yn cyfarfod â chaeau a choed y Wenallt, gyda chaer Oes yr Haearn uwch ei "
     "ben ar yr esgair a chrib Cefn Onn yn rhedeg tua’r dwyrain y tu ôl. Mae’n perthyn i’r ffindir a nododd erioed, rhwng "
     "gwastadedd Cibwr a bryniau Senghennydd, lle daliodd llinach Ifor Bach yn arglwyddi Cymreig hyd y 1260au a lle cododd "
     "Llywelyn Bren wŷr y bryniau yn 1316. Mae ei ffos o’i gwmpas o hyd, mae ei gopa’n wastad o hyd, ac er "
     "Gorffennaf 1930 mae’r gyfraith wedi’i warchod yn heneb o bwysigrwydd cenedlaethol, twmpath castell canoloesol wedi’i "
     "gadw’n dda ar ymyl ogleddol prifddinas Cymru.[[cite:cb39-cadw-twmpath,cb39-cadw-wenallt-twmpath,cb39-corbett-twmpath-kibbor,pg-bren-dwb]]"),

    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> person-ifor-bach.html | Ifor Bach",
     "-> person-ifor-bach.html | Ifor Bach"),
    ("-> person-llywelyn-bren.html | Llywelyn Bren",
     "-> person-llywelyn-bren.html | Llywelyn Bren"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd"),
    ("-> place-castell-coch.html | Castell Coch",
     "-> place-castell-coch.html | Castell Coch"),
    ("-> place-morgraig-castle.html | Castell Morgraig",
     "-> place-morgraig-castle.html | Castell Morgraig"),
    ("-> place-morlais-castle.html | Morlais Castle",
     "-> place-morlais-castle.html | Castell Morlais"),
    ("-> place-cardiff-castle.html | Cardiff Castle",
     "-> place-cardiff-castle.html | Castell Caerdydd"),
    ("-> town-caerphilly.html | Caerphilly",
     "-> town-caerphilly.html | Caerffili"),
    ("-> town-cardiff.html | Cardiff",
     "-> town-cardiff.html | Caerdydd"),
])


_PLACE_1 = ("twmpath-motte", "Twmpath Motte", "Y Twmpath, Rhiwbina", "medieval", 51.53234, -3.22147, "1066–1540",
         "castle", "",
         "The medieval castle mound at Rhiwbina, north Cardiff, below the Wenallt, on the border of Cibwr and the Welsh hill lordship of Senghenydd held by the line of Ifor Bach.",
         "Y twmpath castell canoloesol yn Rhiwbina, gogledd Caerdydd, dan y Wenallt, ar ffin Cibwr ac arglwyddiaeth fynyddig Gymreig Senghennydd a ddaliwyd gan linach Ifor Bach.")

_PHOTO_1 = {
    "twmpath-motte": ("Castell Coch 2018.jpg",
                      "Castell Coch above the Taff, one of the castles Gilbert de Clare built along the edge of the hills of Senghenydd",
                      "Castell Coch uwchben Taf, un o’r cestyll a gododd Gilbert de Clare ar hyd ymyl bryniau Senghennydd",
                      "DeFacto, CC BY-SA 4.0"),
}


# ---------- twyn-castell ----------
# Twyn Castell, the motte at Gelligaer in Senghenydd Uwch Caeach (Cadw GM121, RecordNumber 2248). New place
# "twyn-castell"; no place, LONG, GROW or ADD entry before (grep of src/*.py found it only inside the Gelligaer
# village/woven pages). New sources, prefix cb39-, each opened and read on 1 January 2027.
# Older keys reused for what their notes say: f17a-lloyd2-ifor, f17a-lloyd2-seng1267, t3e-lloyd-gelligaer-hall,
# f19b-lewis-gelligaer, cf-brei-dwb-ifor, cf-brei-dwb-bren, cf-brei-brut, t1215c7-ggat-gelligaer, vl-gelligaer-hlc.
# Left out: Corbett's date 1266 for the taking of Gruffudd ap Rhys (Lloyd and Clark give early 1267 for Kilkenny);
# the tale of Einion ap Collwyn (Corbett calls it legend of the conquest); Clark's placing of Ifor's stronghold above
# Castell Coch (not Gelligaer); the Welsh pedigrees' marriage of Ifor to the earl's daughter.

_GGAT_TC = "https://heneb.org.uk/archive/ggat/cadw/historic_landscape/Gelligaer/english/gelligaer_001.html"
_CORBETT = ("John Stuart Corbett, ed. D. Rhys Phillips (Cardiff, 1925); Internet Archive",
            "John Stuart Corbett, gol. D. Rhys Phillips (Caerdydd, 1925); Internet Archive")
_CORBETT_URL = _AO + "glamorganpapersn0000john"
_CLARK_URL = _AO + "landofmorganbein00clarrich"

_s("cb39-cadw-twyncastell", "Cadw", "Cadw", "Twyn Castell: scheduled monument GM121, full report", *_CADW,
   "Reference GM121, ‘Twyn Castell’; Caerphilly, community of Gelligaer; easting 313672, northing 196942; Defence, "
   "motte, medieval (about 1066–1540). A motte is a large conical or pyramidal mound of soil and/or stone, usually "
   "surrounded by a wet or dry ditch and surmounted by a tower of timber or stone. Twyn Castell is a large "
   "steep-sided motte with a flat top 15m in diameter. It is of national importance for its potential to enhance "
   "knowledge of medieval defensive practices; it is well preserved and an important relic of the medieval "
   "landscape, with a strong probability of structural evidence and intact deposits.",
   "Cyfeirnod GM121, ‘Twyn Castell’; Caerffili, cymuned Gelli-gaer; dwyreiniad 313672, gogleddiad 196942; Amddiffyn, "
   "mwnt, canoloesol (tua 1066–1540). Twmpath mawr conigol neu byramidaidd o bridd a/neu gerrig yw mwnt, â ffos wlyb "
   "neu sych o’i gwmpas fel arfer a thŵr o bren neu garreg ar ei ben. Mae Twyn Castell yn fwnt mawr serth ei ochrau "
   "a’i ben gwastad 15m ar draws. Mae o bwysigrwydd cenedlaethol am y gall ychwanegu at ein gwybodaeth am ddulliau "
   "amddiffyn canoloesol; mae mewn cyflwr da ac yn grair pwysig o’r dirwedd ganoloesol, ac mae’n gryf debygol fod "
   "tystiolaeth o adeiladwaith a haenau cyfan ynddo.",
   _SAM + "2248")

_s("cb39-ggat-twyncastell", "Gelligaer historic landscape: Gelligaer Historic Settlement",
   "Tirwedd hanesyddol Gelli-gaer: Anheddiad Hanesyddol Gelli-gaer",
   "Historic Landscape Characterisation: Gelligaer, HLCA 001 Gelligaer Historic Settlement",
   "Glamorgan-Gwent Archaeological Trust, for Cadw", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, i Cadw",
   "The area takes in the Roman forts, the medieval earthwork castle of Twyn Castell to the south and the church of "
   "St Cattwg. The Flavian earth and timber fort held a commanding position on the broad spur of Cefn Gelligaer about "
   "240m above sea level, on the Roman road from Brecon via Penydarren and Caerphilly to Cardiff; the later stone fort "
   "had a bath-house annexe, one of the finest known in Wales. Twyn Castell is a strongly fortified earthwork castle "
   "150m south-east of the Roman fort; its building has been attributed to the Welsh rulers of the mountain commotes "
   "of Senghenydd, and it may have been the fortress of Cadwallon, son of Ifor Bach, mentioned in the Pipe Roll for "
   "1197–98. After the English annexation of Senghenydd in 1267 Gelligaer became one of the demesne manors of the "
   "lordship of Caerphilly, and the castle may have ceased to function militarily then. The remains are a large "
   "steep-sided mound or motte with a flat top of roughly oval shape, set in a narrow ravine; no defended bailey or "
   "settlement has yet come to light. The castle probably dates to the 12th century, as may the parish church on "
   "higher ground to the north; the church first appears in documents in 1254 and its churchyard on the Tithe Map of "
   "1842 was curving in shape. The historic core is a conservation area.",
   "Mae’r ardal yn cynnwys y caerau Rhufeinig, castell pridd canoloesol Twyn Castell i’r de ac eglwys Sant Cattwg. "
   "Roedd y gaer bridd a phren o gyfnod y Fflafiaid mewn safle awdurdodol ar drwyn llydan Cefn Gelli-gaer, tua 240m uwch "
   "lefel y môr, ar y ffordd Rufeinig o Aberhonddu drwy Ben-y-darren a Chaerffili i Gaerdydd; roedd gan y gaer garreg "
   "ddiweddarach atodiad baddondy, un o’r goreuon y gwyddys amdanynt yng Nghymru. Castell pridd cadarn yw Twyn Castell, "
   "150m i’r de-ddwyrain o’r gaer Rufeinig; priodolir ei godi i reolwyr Cymreig cymydau mynydd Senghennydd, a gallai fod "
   "yn gadarnle Cadwallon fab Ifor Bach, a enwir yn Rhôl y Pib am 1197–98. Wedi i’r Saeson gyfeddiannu Senghennydd yn "
   "1267 daeth Gelli-gaer yn un o faenorau demên arglwyddiaeth Caerffili, a gall fod y castell wedi peidio â bod yn "
   "amddiffynfa bryd hynny. Twmpath neu fwnt mawr serth yw’r olion, â phen gwastad tua hirgrwn, mewn ceunant cul; ni "
   "chafwyd eto olion beili amddiffynnol nac anheddiad. Mae’n debyg mai o’r 12g y mae’r castell, fel eglwys y plwyf ar "
   "dir uwch i’r gogledd efallai; mae’r eglwys yn ymddangos gyntaf yn y dogfennau yn 1254, ac roedd ei mynwent ar Fap y "
   "Degwm yn 1842 ar ffurf gron. Mae’r craidd hanesyddol yn ardal gadwraeth.",
   _GGAT_TC)

_s("cb39-lloyd1-twyn-senghenydd", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 275 and 277 and note 273", *_LLOYD,
   "Morgannwg was reputed a land of seven cantrefs, among them Y Cantref Breiniol, ‘the Privileged Cantref’; the Taff "
   "and the Rhymney, flowing south in parallel valleys a few miles apart, were its western and eastern bounds; there are "
   "indications that its ancient title was Senghenydd, a name later limited to the part north of the ridge of Cefn On; "
   "the district may always have been the chief seat of civil power in Morgannwg. Note 273: before its division into "
   "the commotes of Uwch Caeach and Is Caeach, Senghenydd was itself a commote, which is what Giraldus means when he "
   "calls it the fourth part of a cantref.",
   "Ystyrid Morgannwg yn wlad saith cantref, yn eu plith Y Cantref Breiniol; Taf a Rhymni, yn llifo tua’r de mewn "
   "cymoedd cyfochrog ychydig filltiroedd ar wahân, oedd ei ffiniau gorllewinol a dwyreiniol; mae arwyddion mai "
   "Senghennydd oedd ei hen enw, enw a gyfyngwyd wedyn i’r rhan i’r gogledd o grib Cefn Onn; efallai mai yma erioed y "
   "bu prif sedd y grym sifil ym Morgannwg. Nodyn 273: cyn ei rannu’n gymydau Uwch Caeach ac Is Caeach, cwmwd oedd "
   "Senghennydd ei hun, a dyna a feddylia Gerallt wrth ei alw’n bedwaredd ran cantref.",
   _LLOYD1_URL)

_s("cb39-lloyd-twyn-gloucester", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 544–545", *_LLOYD,
   "The assembly at Gloucester on 29 June 1175 was given to Welsh business and showed the commanding position Rhys ap "
   "Gruffydd had won: he came at the head of all the minor princes of the South, most of them tied to him by kinship "
   "or marriage; two came from Morgannwg, Morgan ap Caradog ab Iestyn of Aberafan and Gruffydd of Senghenydd, son of "
   "the redoubtable Ifor Bach, and so another nephew of the lord of Aberteifi.",
   "Rhoddwyd y cynulliad yng Nghaerloyw ar 29 Mehefin 1175 i faterion Cymru, a dangosodd safle awdurdodol Rhys ap "
   "Gruffudd: daeth ar ben holl fân dywysogion y De, y rhan fwyaf yn perthyn iddo drwy waed neu briodas; daeth dau o "
   "Forgannwg, Morgan ap Caradog ab Iestyn o Aberafan a Gruffudd o Senghennydd, mab yr enwog Ifor Bach, ac felly nai "
   "arall i arglwydd Aberteifi.",
   _LLOYD2_URL)

_s("cb39-lloyd-twyn-llys", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 607–608 and note", *_LLOYD,
   "Note to the story of the mare of Gelligaer (from Walter Map, De Nugis, pp. 101–2): the owner is called "
   "‘Cadolanus filius Vther’, but the naming of ‘Gesligair’ as his home is a strong presumption that Cadwallon ab Ifor "
   "Bach is meant; ‘There is a moated mound at Gelligaer (besides the Roman fort), pointing to the existence here of a "
   "“llys” of the lords of Senghenydd’ (citing Archaeologia Cambrensis, 6th series, vol. I (1901), p. 59).",
   "Nodyn i stori caseg Gelli-gaer (o Walter Map, De Nugis, tt. 101–2): gelwir y perchennog yn ‘Cadolanus filius "
   "Vther’, ond mae enwi ‘Gesligair’ yn gartref iddo yn awgrym cryf mai Cadwallon ab Ifor Bach a olygir; mae twmpath â "
   "ffos yng Ngelli-gaer (heblaw’r gaer Rufeinig), sy’n dangos bod yma ‘lys’ i arglwyddi Senghennydd (gan gyfeirio at "
   "Archaeologia Cambrensis, 6ed gyfres, cyf. I (1901), t. 59).",
   _LLOYD2_URL)

_s("cb39-lloyd-twyn-cadwallon", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 637, 673–674 and notes", *_LLOYD,
   "p. 637: in 1211 another Welsh prince who had done battle for King John in his foreign wars, Cadwallon ab Ifor Bach "
   "of Senghenydd, broke out into revolt and ravaged the lowlands of Glamorgan. pp. 673–674: in the war of 1231 "
   "Llywelyn had the help of the Welsh princes of Glamorgan, Rhys ap Gruffydd, Hywel ap Maredudd and Morgan Gam, and "
   "at the end of June with their aid took and razed to the ground the castle of Neath; the note adds that Rhys was "
   "the son of Gruffydd ab Ifor, who died in 1211 (Brut y Tywysogion, MS C), and, like his father, lord of Senghenydd.",
   "t. 637: yn 1211 torrodd tywysog Cymreig arall a fu’n ymladd dros y Brenin John yn ei ryfeloedd tramor, Cadwallon "
   "ab Ifor Bach o Senghennydd, allan mewn gwrthryfel ac anrheithio gwastadeddau Morgannwg. tt. 673–674: yn rhyfel 1231 "
   "cafodd Llywelyn gymorth tywysogion Cymreig Morgannwg, Rhys ap Gruffudd, Hywel ap Maredudd a Morgan Gam, ac ar "
   "ddiwedd Mehefin gyda’u cymorth cipiodd gastell Castell-nedd a’i chwalu i’r llawr; ychwanega’r nodyn mai mab "
   "Gruffudd ab Ifor, a fu farw yn 1211 (Brut y Tywysogion, llsgr. C), oedd Rhys, ac arglwydd Senghennydd fel ei dad.",
   _LLOYD2_URL)

_s("cb39-lloyd-twyn-rhys", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 713 and note", *_LLOYD,
   "Rhys ap Gruffydd was followed in Senghenydd by his son Gruffydd; time was turning these raiders into feudal barons, "
   "scarcely to be told apart from the Turbevilles of Coety, the Sumerys of Dinas Powis and the Umfravilles of Penmark "
   "among whom they lived. Note: ‘Griffid ab Rees tenet ii cummod (i.e. Uwch Caeach and Is Caeach) in Seingeniht’ "
   "(Cartae Glam. i. 107–9); Rhys died in July 1256.",
   "Dilynwyd Rhys ap Gruffudd yn Senghennydd gan ei fab Gruffudd; roedd amser yn troi’r rhain yn farwniaid ffiwdal, "
   "prin y gellid eu gwahaniaethu oddi wrth deuluoedd Coety, Dinas Powys a Phen-marc yr oeddent yn byw yn eu plith. "
   "Nodyn: ‘Griffid ab Rees tenet ii cummod (sef Uwch Caeach ac Is Caeach) in Seingeniht’ (Cartae Glam. i. 107–9); bu "
   "farw Rhys ym mis Gorffennaf 1256.",
   _LLOYD2_URL)

_s("cb39-lloyd-twyn-1268", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 752–753", *_LLOYD,
   "Gruffydd ap Rhys, last of the ruling house of Senghenydd, was taken prisoner at Cardiff at the beginning of 1267 and "
   "sent across the sea to Kilkenny; early in 1268 Gilbert began the fortress at Caerphilly at the entrance of the "
   "Rhymney valley; in September 1268, after a conference with royal commissioners sent to Montgomery, the two "
   "antagonists agreed at Gwenddwr in Cantref Selyf to lay their claims before four Welsh and four English arbiters, "
   "and in the meantime Llywelyn was allowed to retain Senghenydd north of the Caeach and Miskin north of Pontypridd; "
   "in October 1270 war broke out again and Llywelyn destroyed the castle at Caerphilly.",
   "Daliwyd Gruffudd ap Rhys, olaf o dylwyth llywodraethol Senghennydd, yng Nghaerdydd ddechrau 1267 a’i anfon dros y "
   "môr i Kilkenny; yn gynnar yn 1268 dechreuodd Gilbert y gaer yng Nghaerffili ar fynedfa dyffryn Rhymni; ym mis Medi "
   "1268, wedi cynhadledd â chomisiynwyr y brenin a anfonwyd i Drefaldwyn, cytunodd y ddau wrthwynebydd yng Ngwenddwr "
   "yng Nghantref Selyf i roi eu hawliau gerbron pedwar cyflafareddwr Cymreig a phedwar Sais, ac yn y cyfamser "
   "caniatawyd i Lywelyn gadw Senghennydd i’r gogledd o Gaeach a Meisgyn i’r gogledd o Bontypridd; ym mis Hydref 1270 "
   "torrodd rhyfel allan eto a dinistriodd Llywelyn y castell yng Nghaerffili.",
   _LLOYD2_URL)

_s("cb39-corbett-twyn-senghenydd", "Corbett, Glamorgan (1925)", "Corbett, Morgannwg (1925)",
   "Glamorgan: Papers and Notes on the Lordship and its Members, ‘Member Lordships of Glamorgan: Senghenydd’, pp. 54–58",
   *_CORBETT,
   "Senghenydd held the whole of the parishes of Merthyr Tydfil, Gelligaer, Llanfabon and Eglwysilan, the hamlet of "
   "Van, Rudry, the Glamorgan part of Llanfedw and nearly all of Whitchurch; Senghenydd supra is the part north of the "
   "Caiach brook, subtus south of it. Ifor Bach took William, Earl of Gloucester, his countess and their son prisoner in "
   "Cardiff Castle in 1158 (Annals of Margam); his successors were Griffith ap Ifor, Rhys ap Griffith and Griffith ap "
   "Rhys, the last Welsh lord of Senghenydd. About 1170 Earl William confirmed a grant to Margam made by Griffith son of "
   "Ifor for founding a monastery. In 1242 (Annals of Tewkesbury) Howel ap Meredith, Rhys ap Griffith and Gilbert de "
   "Turbervill disturbed Senghenydd and Miscin by fighting one another; a county court at Cardiff pacified them and "
   "took hostages, the hostage for Rhys being his son, put into Cardiff Castle. The Extent of 1262 shows Griffith ap "
   "Rhys holding two commotes in Senghenydd owing no service but a heriot of a horse and arms at death, ‘practical "
   "independence’. Gilbert de Clare dispossessed him and sent him to Kilkenny; in 1268 de Clare began Caerphilly Castle, "
   "which led to a long dispute with Llywelyn ap Gruffudd, who claimed to be overlord of Senghenydd and in part "
   "destroyed the castle while it was being built.",
   "Cynhwysai Senghennydd blwyfi cyfan Merthyr Tudful, Gelli-gaer, Llanfabon ac Eglwysilan, hamled y Fan, Rhydri, rhan "
   "Morgannwg o Lanfihangel-y-fedw a bron y cyfan o’r Eglwys Newydd; Senghennydd Uwch yw’r rhan i’r gogledd o nant "
   "Caeach, ac Is i’r de ohoni. Cipiodd Ifor Bach Wiliam, Iarll Caerloyw, ei iarlles a’u mab yng Nghastell Caerdydd yn "
   "1158 (Blwyddnodion Margam); ei olynwyr oedd Gruffudd ab Ifor, Rhys ap Gruffudd a Gruffudd ap Rhys, arglwydd Cymreig "
   "olaf Senghennydd. Tua 1170 cadarnhaodd yr Iarll Wiliam rodd i Fargam a wnaethai Gruffudd fab Ifor er mwyn sefydlu "
   "mynachlog. Yn 1242 (Blwyddnodion Tewkesbury) tarfodd Hywel ap Maredudd, Rhys ap Gruffudd a Gilbert de Turberville "
   "ar Senghennydd a Meisgyn drwy ymladd â’i gilydd; tawelwyd hwy gan lys sir yng Nghaerdydd a chymerwyd gwystlon, a "
   "mab Rhys yn wystl drosto yng Nghastell Caerdydd. Dengys Stent 1262 fod Gruffudd ap Rhys yn dal dau gwmwd yn "
   "Senghennydd heb ddyled ond ebediw o farch ac arfau adeg ei farw, annibyniaeth yn ymarferol. Fe’i difeddiannwyd gan "
   "Gilbert de Clare a’i yrru i Kilkenny; yn 1268 dechreuodd de Clare Gastell Caerffili, a arweiniodd at ymryson hir â "
   "Llywelyn ap Gruffudd, a hawliai fod yn arglwydd ar Senghennydd ac a ddinistriodd y castell yn rhannol tra oedd yn "
   "cael ei godi.",
   _CORBETT_URL)

_s("cb39-corbett-twyn-1316", "Corbett, Glamorgan (1925)", "Corbett, Morgannwg (1925)",
   "Glamorgan: Papers and Notes on the Lordship and its Members, ‘Historical References to Cardiff’, pp. 145–147",
   *_CORBETT,
   "The account of John Giffard of Brimpsfield, keeper from 20 April to 29 September [1316], shows the effects of the "
   "rising of Llywelyn Bren: among them, ‘Merthyr and Gelligaer—Mills destroyed, and many Welsh who held no land "
   "killed’; at Caerphilly 23 burgages were burnt and the drawbridge at the castle destroyed.",
   "Dengys cyfrif John Giffard o Brimpsfield, ceidwad o 20 Ebrill hyd 29 Medi [1316], effeithiau gwrthryfel Llywelyn "
   "Bren: yn eu plith, ym Merthyr a Gelli-gaer dinistriwyd melinau a lladdwyd llawer o Gymry heb dir; yng Nghaerffili "
   "llosgwyd 23 o fwrdeisiaethau a dinistriwyd pont godi’r castell.",
   _CORBETT_URL)

_s("cb39-clark-twyn-ifor", "Clark, Land of Morgan (1883)", "Clark, Land of Morgan (1883)",
   "The Land of Morgan: being a contribution towards the history of the Lordship of Glamorgan, pp. 3, 47 and 56–57",
   *_MORGAN,
   "p. 3: one hill lordship, the two commotes of Senghenydd, was held of the lord of Glamorgan per baroniam; all the "
   "greater tenants except the lords of Avan and Senghenydd and perhaps one or two more were of Norman blood. p. 47: "
   "the Welsh lord of Senghenydd was allowed to retain his patrimony. pp. 56–57: Cardiff Castle was defended by a wall "
   "40 feet high and 11 feet thick, with 120 men at arms, a large body of archers and a strong watch; Ivor and his "
   "Welshmen scaled the wall at night and carried off the earl, countess and son to the hills; Ivor’s descendants long "
   "continued to be the mesne lords of Senghenydd and still hold property both above the Caiach about Merthyr and "
   "Morlais and below it about Van, Eglwysilan and Llanishen; the tower of Whitchurch, Castell Coch, Morlais and "
   "Caerphilly were all built by the de Clares upon the private domain of Ivor’s descendants.",
   "t. 3: daliwyd un arglwyddiaeth fynyddig, dau gwmwd Senghennydd, dan arglwydd Morgannwg per baroniam; roedd yr holl "
   "brif ddeiliaid ond arglwyddi Afan a Senghennydd ac efallai un neu ddau arall o waed Normanaidd. t. 47: caniatawyd i "
   "arglwydd Cymreig Senghennydd gadw ei dreftadaeth. tt. 56–57: amddiffynnid Castell Caerdydd gan fur 40 troedfedd o "
   "uchder ac 11 troedfedd o drwch, gyda 120 o wŷr arfog, llu o saethwyr a gwyliadwriaeth gref; dringodd Ifor a’i "
   "Gymry’r mur liw nos a chludo’r iarll, yr iarlles a’u mab i’r bryniau; bu disgynyddion Ifor yn arglwyddi mân "
   "Senghennydd am amser hir, ac maent yn dal i feddu tir uwchben Caeach o gwmpas Merthyr a Morlais ac islaw iddi o "
   "gwmpas y Fan, Eglwysilan a Llanisien; codwyd tŵr yr Eglwys Newydd, Castell Coch, Morlais a Chaerffili oll gan y de "
   "Clares ar dir preifat disgynyddion Ifor.",
   _CLARK_URL)

_s("cb39-clark-twyn-1267", "Clark, Land of Morgan (1883)", "Clark, Land of Morgan (1883)",
   "The Land of Morgan: being a contribution towards the history of the Lordship of Glamorgan, pp. 130–131", *_MORGAN,
   "Griffith ap Rhys, taken prisoner, was committed to Cardiff Castle and thence, in 1267, sent to Kilkenny for greater "
   "security. At Michaelmas 1268 a compromise was agreed between Llywelyn and the earl; the violence complained of had "
   "chiefly been in Senghenydd, Glyn Rhondda and Miscin; the compromise lasted only a short time, and the final result "
   "was the building of the great castle of Caerphilly.",
   "Daliwyd Gruffudd ap Rhys, ei roi yng Nghastell Caerdydd ac oddi yno, yn 1267, ei anfon i Kilkenny i’w gadw’n "
   "fwy diogel. Ar Ŵyl Fihangel 1268 cytunwyd ar gyfaddawd rhwng Llywelyn a’r iarll; yn Senghennydd, Glynrhondda a "
   "Meisgyn yn bennaf y bu’r trais y cwynwyd amdano; byr fu oes y cyfaddawd, a’r canlyniad terfynol oedd codi castell "
   "mawr Caerffili.",
   _CLARK_URL)

LONG["twyn-castell"] = _page([
    ("Twyn Castell is the castle mound of Gelligaer, on the ridge between the Taff and the Rhymney in the hills north of Cardiff. It is a large, steep-sided motte with a flat top 15 metres across, set in a narrow ravine 150 metres south-east of the Roman fort, and the Glamorgan-Gwent Archaeological Trust gives its building to the Welsh rulers of the mountain commotes of Senghenydd.[[cite:cb39-cadw-twyncastell,cb39-ggat-twyncastell]] Those rulers were the house of Ifor Bach, the lord who carried the Earl of Gloucester out of Cardiff Castle by night in 1158, and for more than a century after that raid his sons, grandsons and great-grandson held the upland commote of Senghenydd Uwch Caeach as their own. The mound at Gelligaer is the mark they left on the ground, and its story is theirs.[[cite:f17a-lloyd2-ifor,cb39-lloyd-twyn-llys]]",
     "Twyn Castell yw tomen gastell Gelli-gaer, ar y grib rhwng Taf a Rhymni yn y bryniau i’r gogledd o Gaerdydd. Mwnt mawr serth yw, a’i ben gwastad 15 metr ar draws, mewn ceunant cul 150 metr i’r de-ddwyrain o’r gaer Rufeinig, ac mae Ymddiriedolaeth Archaeolegol Morgannwg-Gwent yn priodoli ei godi i reolwyr Cymreig cymydau mynydd Senghennydd.[[cite:cb39-cadw-twyncastell,cb39-ggat-twyncastell]] Tylwyth Ifor Bach oedd y rheolwyr hynny, yr arglwydd a gludodd Iarll Caerloyw allan o Gastell Caerdydd liw nos yn 1158, ac am fwy na chanrif wedi’r cyrch hwnnw daliodd ei feibion, ei wyrion a’i or-ŵyr gwmwd mynyddig Senghennydd Uwch Caeach yn eiddo iddynt eu hunain. Y domen yng Ngelli-gaer yw’r ôl a adawsant ar y tir, a’u stori hwy yw ei stori hithau.[[cite:f17a-lloyd2-ifor,cb39-lloyd-twyn-llys]]"),
    ("|| Stands | At Gelligaer, 150 metres south-east of the Roman fort, in Caerphilly county borough[[cite:cb39-ggat-twyncastell,cb39-cadw-twyncastell]]",
     "|| Saif | Yng Ngelli-gaer, 150 metr i’r de-ddwyrain o’r gaer Rufeinig, ym mwrdeistref sirol Caerffili[[cite:cb39-ggat-twyncastell,cb39-cadw-twyncastell]]"),
    ("|| Kind | A motte, an earth castle mound once crowned by a tower[[cite:cb39-cadw-twyncastell]]",
     "|| Math | Mwnt, tomen gastell o bridd a thŵr ar ei phen gynt[[cite:cb39-cadw-twyncastell]]"),
    ("|| Size | Steep-sided, with a flat top 15 metres across[[cite:cb39-cadw-twyncastell]]",
     "|| Maint | Serth ei ochrau, a’i ben gwastad 15 metr ar draws[[cite:cb39-cadw-twyncastell]]"),
    ("|| Lords | The Welsh lords of Senghenydd, the house of Ifor Bach, until 1267[[cite:cb39-ggat-twyncastell,cb39-corbett-twyn-senghenydd]]",
     "|| Arglwyddi | Arglwyddi Cymreig Senghennydd, tylwyth Ifor Bach, hyd 1267[[cite:cb39-ggat-twyncastell,cb39-corbett-twyn-senghenydd]]"),
    ("|| Protected | A scheduled monument (Cadw GM121)[[cite:cb39-cadw-twyncastell]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw GM121)[[cite:cb39-cadw-twyncastell]]"),
    ("## The Hill Commote of Senghenydd",
     "## Cwmwd Mynyddig Senghennydd"),
    ("Morgannwg was reckoned a land of seven cantrefs, and one of them, Y Cantref Breiniol, ‘the Privileged Cantref’, lay between the Taff and the Rhymney, which run south from the mountains of Brycheiniog in parallel valleys a few miles apart. J. E. Lloyd found signs that its ancient name was Senghenydd, and that in later ages the district was certainly the chief seat of civil power in Morgannwg. Senghenydd was first a single commote, the ‘fourth part of a cantref’ in the words of Gerald of Wales, and it was later divided into two: Uwch Caeach and Is Caeach, above and below the Caeach brook.[[cite:cb39-lloyd1-twyn-senghenydd,cf-brei-brut]]",
     "Cyfrifid Morgannwg yn wlad saith cantref, ac un ohonynt, Y Cantref Breiniol, a orweddai rhwng Taf a Rhymni, sy’n llifo tua’r de o fynyddoedd Brycheiniog mewn cymoedd cyfochrog ychydig filltiroedd ar wahân. Cafodd J. E. Lloyd arwyddion mai Senghennydd oedd ei hen enw, ac mai yma, yn sicr, y bu prif sedd y grym sifil ym Morgannwg mewn oesoedd diweddarach. Un cwmwd oedd Senghennydd i ddechrau, ‘pedwaredd ran cantref’ yng ngeiriau Gerallt Gymro, ac fe’i rhannwyd wedyn yn ddau: Uwch Caeach ac Is Caeach, uwchben ac islaw nant Caeach.[[cite:cb39-lloyd1-twyn-senghenydd,cf-brei-brut]]"),
    ("John Stuart Corbett set out the bounds of the lordship as they stood after the Norman coming: the whole of the parishes of Merthyr Tydfil, Gelligaer, Llanfabon and Eglwysilan, with Van, Rudry, part of Llanfedw and nearly all of Whitchurch, and he placed Senghenydd supra, the upper commote, north of the Caeach.[[cite:cb39-corbett-twyn-senghenydd]] Gelligaer lay in that upper commote. Samuel Lewis tells how, about the close of the eleventh century, the Welsh drew a Norman army into the mountains and routed it at Gelligaer, so that the few who escaped had to shelter in their castles.[[cite:f19b-lewis-gelligaer]] G. T. Clark recorded that the Welsh lord of Senghenydd kept his patrimony, holding his two commotes of the lord of Glamorgan by barony, one of the very few great tenants of the lordship who were not of Norman blood.[[cite:cb39-clark-twyn-ifor]]",
     "Gosododd John Stuart Corbett ffiniau’r arglwyddiaeth fel yr oeddent wedi dyfodiad y Normaniaid: plwyfi cyfan Merthyr Tudful, Gelli-gaer, Llanfabon ac Eglwysilan, gyda’r Fan, Rhydri, rhan o Lanfihangel-y-fedw a bron y cyfan o’r Eglwys Newydd, a gosododd Senghennydd Uwch, y cwmwd uchaf, i’r gogledd o Gaeach.[[cite:cb39-corbett-twyn-senghenydd]] Yn y cwmwd uchaf hwnnw yr oedd Gelli-gaer. Mae Samuel Lewis yn adrodd sut, tua diwedd yr unfed ganrif ar ddeg, y denodd y Cymry fyddin Normanaidd i’r mynyddoedd a’i gyrru ar ffo yng Ngelli-gaer, fel y bu rhaid i’r ychydig a ddihangodd lochesu yn eu cestyll.[[cite:f19b-lewis-gelligaer]] Cofnododd G. T. Clark i arglwydd Cymreig Senghennydd gadw ei dreftadaeth, gan ddal ei ddau gwmwd dan arglwydd Morgannwg drwy farwniaeth, yn un o’r ychydig iawn o brif ddeiliaid yr arglwyddiaeth nad oeddent o waed Normanaidd.[[cite:cb39-clark-twyn-ifor]]"),
    ("## Ifor Bach and His Sons",
     "## Ifor Bach a’i Feibion"),
    ("The most famous of these lords was Ifor ap Meurig, called Ifor Bach for his short stature, whose wife Nest was a sister of the Lord Rhys. In 1158, in a quarrel with his overlord Earl William over the extent of his lands, he made for Cardiff Castle. Clark gives its wall as 40 feet high and 11 feet thick, held by 120 men-at-arms, a large body of archers and a strong watch, yet Ifor and his men scaled it at night and carried the earl, Countess Hawise and their young son Robert away into the woods of Senghenydd. He did not let them go until the earl had given back what had been taken from him and added more land besides. Lloyd saw in the deed proof that the Welsh of Glamorgan, though conquered, were not yet crushed.[[cite:f17a-lloyd2-ifor,cb39-clark-twyn-ifor,cf-brei-dwb-ifor]]",
     "Yr enwocaf o’r arglwyddi hyn oedd Ifor ap Meurig, a elwid yn Ifor Bach am ei fod yn fyr o gorff, a’i wraig Nest yn chwaer i’r Arglwydd Rhys. Yn 1158, mewn ffrae â’i arglwydd yr Iarll Wiliam ynghylch maint ei diroedd, aeth am Gastell Caerdydd. Dywed Clark fod y mur yn 40 troedfedd o uchder ac 11 troedfedd o drwch, a 120 o wŷr arfog, llu o saethwyr a gwyliadwriaeth gref yn ei gadw, ac eto dringodd Ifor a’i wŷr drosto liw nos a chludo’r iarll, yr Iarlles Hawise a’u mab ifanc Robert ymaith i goedwigoedd Senghennydd. Ni ollyngodd hwy nes i’r iarll roi’n ôl yr hyn a gymerwyd oddi arno ac ychwanegu rhagor o dir. Gwelai Lloyd yn y weithred brawf nad oedd Cymry Morgannwg, er eu concro, wedi eu llethu.[[cite:f17a-lloyd2-ifor,cb39-clark-twyn-ifor,cf-brei-dwb-ifor]]"),
    ("Ifor’s son Gruffudd followed him before 1170, and about that year the earl confirmed a grant Gruffudd had made to the monks of Margam for founding a monastery.[[cite:cf-brei-dwb-ifor,cb39-corbett-twyn-senghenydd]] At the great council of Gloucester on 29 June 1175 Gruffudd of Senghenydd came among the princes of the South who gathered behind his uncle, the Lord Rhys, at an assembly that, in Lloyd’s words, gave striking proof of the commanding position Rhys had won.[[cite:cb39-lloyd-twyn-gloucester]] Gruffudd died in 1211. His brother Cadwallon ab Ifor had fought for King John in his wars abroad, yet in that same year Cadwallon rose in revolt and ravaged the lowlands of Glamorgan.[[cite:cb39-lloyd-twyn-cadwallon]]",
     "Dilynwyd Ifor cyn 1170 gan ei fab Gruffudd, a thua’r flwyddyn honno cadarnhaodd yr iarll rodd a wnaethai Gruffudd i fynaich Margam er mwyn sefydlu mynachlog.[[cite:cf-brei-dwb-ifor,cb39-corbett-twyn-senghenydd]] Yng nghyngor mawr Caerloyw ar 29 Mehefin 1175 daeth Gruffudd o Senghennydd ymhlith tywysogion y De a ymgasglodd y tu ôl i’w ewythr, yr Arglwydd Rhys, mewn cynulliad a roddodd, yng ngeiriau Lloyd, brawf trawiadol o’r safle awdurdodol a enillasai Rhys.[[cite:cb39-lloyd-twyn-gloucester]] Bu farw Gruffudd yn 1211. Bu ei frawd Cadwallon ab Ifor yn ymladd dros y Brenin John yn ei ryfeloedd tramor, ac eto yn yr un flwyddyn cododd Cadwallon mewn gwrthryfel ac anrheithio gwastadeddau Morgannwg.[[cite:cb39-lloyd-twyn-cadwallon]]"),
    ("## The Hall at Gelligaer",
     "## Y Neuadd yng Ngelli-gaer"),
    ("Cadwallon’s home was at Gelligaer. Walter Map tells of a famous mare he owned, which grazed among his men by day and at night was tethered at the far end of his hall there, with the banked fire on the open hearth between her and the only door and his war band asleep around it. Even so, a bold raider named Trahaearn cut a hole in the door one starless night, slipped the bolt and rode away with her through the forest.[[cite:t3e-lloyd-gelligaer-hall]] Map gives the owner as ‘Cadolanus’, but Lloyd showed that the naming of Gelligaer as his home points to Cadwallon ab Ifor Bach, and he added that the moated mound at Gelligaer, apart from the Roman fort, marks the llys, the court, of the lords of Senghenydd.[[cite:cb39-lloyd-twyn-llys]] The Glamorgan-Gwent Archaeological Trust likewise ties Twyn Castell to Cadwallon, son of Ifor Bach, and to the record of him in the Pipe Roll for 1197–98.[[cite:cb39-ggat-twyncastell]]",
     "Yng Ngelli-gaer yr oedd cartref Cadwallon. Mae Walter Map yn sôn am gaseg enwog oedd ganddo, a borai ymhlith ei wŷr yn y dydd ac a glymid y nos ym mhen pellaf ei neuadd yno, a’r tân wedi’i fancio ar yr aelwyd agored rhyngddi a’r unig ddrws a’i osgordd yn cysgu o’i gwmpas. Er hynny, torrodd ysbeiliwr beiddgar o’r enw Trahaearn dwll yn y drws un noson ddi-sêr, symud y follt a marchogaeth ymaith arni drwy’r goedwig.[[cite:t3e-lloyd-gelligaer-hall]] ‘Cadolanus’ yw enw Map ar y perchennog, ond dangosodd Lloyd fod enwi Gelli-gaer yn gartref iddo yn pwyntio at Gadwallon ab Ifor Bach, ac ychwanegodd fod y twmpath â ffos yng Ngelli-gaer, heblaw’r gaer Rufeinig, yn nodi llys arglwyddi Senghennydd.[[cite:cb39-lloyd-twyn-llys]] Mae Ymddiriedolaeth Archaeolegol Morgannwg-Gwent hithau’n cysylltu Twyn Castell â Chadwallon fab Ifor Bach, ac â’r cofnod amdano yn Rhôl y Pib am 1197–98.[[cite:cb39-ggat-twyncastell]]"),
    ("The mound itself fits that story. The Trust describes a strongly fortified earthwork castle, a large steep-sided motte with a flat top of roughly oval shape, set in a narrow ravine, with no defended bailey yet found beside it, and dates it to the 1100s.[[cite:cb39-ggat-twyncastell]] Cadw gives the flat summit as 15 metres across, and explains that a motte of this kind was crowned by a tower of timber or stone.[[cite:cb39-cadw-twyncastell]] The lords of Senghenydd chose a place already old in their day. The Roman fort on the broad spur of Cefn Gelligaer stood about 240 metres above the sea, on the road from Brecon through Penydarren and Caerphilly to Cardiff, and the church of St Cattwg, first named in a document in 1254, rises on the higher ground nearby. Castle, church and forts together made the heart of medieval Gelligaer.[[cite:cb39-ggat-twyncastell,vl-gelligaer-hlc]]",
     "Mae’r domen ei hun yn gweddu i’r stori honno. Mae’r Ymddiriedolaeth yn disgrifio castell pridd cadarn, mwnt mawr serth â phen gwastad tua hirgrwn, mewn ceunant cul, heb feili amddiffynnol wedi’i ganfod eto wrth ei ymyl, ac yn ei ddyddio i’r 1100au.[[cite:cb39-ggat-twyncastell]] Dywed Cadw fod y copa gwastad yn 15 metr ar draws, ac esbonia fod tŵr o bren neu garreg ar ben mwnt o’r fath.[[cite:cb39-cadw-twyncastell]] Dewisodd arglwyddi Senghennydd le oedd eisoes yn hen yn eu dydd hwy. Safai’r gaer Rufeinig ar drwyn llydan Cefn Gelli-gaer tua 240 metr uwch y môr, ar y ffordd o Aberhonddu drwy Ben-y-darren a Chaerffili i Gaerdydd, ac mae eglwys Sant Cattwg, a enwir gyntaf mewn dogfen yn 1254, yn codi ar y tir uwch gerllaw. Y castell, yr eglwys a’r caerau gyda’i gilydd oedd calon Gelli-gaer yr Oesoedd Canol.[[cite:cb39-ggat-twyncastell,vl-gelligaer-hlc]]"),
    ("## The Last Welsh Lords of Senghenydd",
     "## Arglwyddi Cymreig Olaf Senghennydd"),
    ("Gruffudd’s son Rhys ap Gruffudd held Senghenydd after him. In the war of 1231 he rode with Llywelyn ab Iorwerth, and at the end of June, with Hywel ap Maredudd and Morgan Gam, he helped the prince take Neath Castle and raze it to the ground.[[cite:cb39-lloyd-twyn-cadwallon]] In 1242 the annals of Tewkesbury record Rhys fighting Hywel ap Maredudd of Miskin and Gilbert de Turberville; the earl’s men held a county court at Cardiff to settle the quarrel and took hostages, and Rhys gave his own son, who was kept in Cardiff Castle.[[cite:cb39-corbett-twyn-senghenydd]] Rhys died in July 1256. His son Gruffudd ap Rhys then held both commotes, Uwch Caeach and Is Caeach, and the Extent of 1262 shows that he owed nothing for them but a horse and arms at his death, which Corbett called ‘practical independence’.[[cite:cb39-lloyd-twyn-rhys,cb39-corbett-twyn-senghenydd]]",
     "Daliodd Rhys ap Gruffudd, mab Gruffudd, Senghennydd ar ei ôl. Yn rhyfel 1231 marchogodd gyda Llywelyn ab Iorwerth, ac ar ddiwedd Mehefin, gyda Hywel ap Maredudd a Morgan Gam, helpodd y tywysog i gipio Castell-nedd a’i chwalu i’r llawr.[[cite:cb39-lloyd-twyn-cadwallon]] Yn 1242 mae blwyddnodion Tewkesbury yn cofnodi Rhys yn ymladd â Hywel ap Maredudd o Feisgyn a Gilbert de Turberville; cynhaliodd gwŷr yr iarll lys sir yng Nghaerdydd i dorri’r ddadl a chymryd gwystlon, a rhoddodd Rhys ei fab ei hun, a gadwyd yng Nghastell Caerdydd.[[cite:cb39-corbett-twyn-senghenydd]] Bu farw Rhys ym mis Gorffennaf 1256. Daliodd ei fab Gruffudd ap Rhys y ddau gwmwd wedyn, Uwch Caeach ac Is Caeach, a dengys Stent 1262 nad oedd arno ddim amdanynt ond march ac arfau adeg ei farw, a alwodd Corbett yn annibyniaeth yn ymarferol.[[cite:cb39-lloyd-twyn-rhys,cb39-corbett-twyn-senghenydd]]"),
    ("That freedom ended with Gilbert de Clare. Early in 1267 Gruffudd ap Rhys, last of the ruling house of Senghenydd, was seized at Cardiff and sent across the sea to Kilkenny, and in 1268 Gilbert began the great castle of Caerphilly at the mouth of the Rhymney valley.[[cite:f17a-lloyd2-seng1267,cb39-clark-twyn-1267]] Llywelyn ap Gruffudd, Prince of Wales, claimed the overlordship of Senghenydd. In September 1268, at Gwenddwr in Cantref Selyf, the two sides agreed to put their claims to arbiters, and in the meantime Llywelyn kept Senghenydd north of the Caeach, the commote of Twyn Castell. In October 1270 he destroyed the rising castle at Caerphilly, and when Gilbert built again in 1271 the prince brought an army against it.[[cite:cb39-lloyd-twyn-1268,f17a-lloyd2-seng1267,cb39-corbett-twyn-senghenydd]] After the annexation Gelligaer became one of the demesne manors of the lordship of Caerphilly, and the Trust links the end of the mound’s days as a fortress with that change.[[cite:cb39-ggat-twyncastell]]",
     "Daeth y rhyddid hwnnw i ben gyda Gilbert de Clare. Yn gynnar yn 1267 daliwyd Gruffudd ap Rhys, olaf o dylwyth llywodraethol Senghennydd, yng Nghaerdydd a’i anfon dros y môr i Kilkenny, ac yn 1268 dechreuodd Gilbert gastell mawr Caerffili ar geg dyffryn Rhymni.[[cite:f17a-lloyd2-seng1267,cb39-clark-twyn-1267]] Hawliai Llywelyn ap Gruffudd, Tywysog Cymru, mai ef oedd arglwydd Senghennydd. Ym mis Medi 1268, yng Ngwenddwr yng Nghantref Selyf, cytunodd y ddwy ochr i roi eu hawliau gerbron cyflafareddwyr, ac yn y cyfamser cadwodd Llywelyn Senghennydd i’r gogledd o Gaeach, cwmwd Twyn Castell. Ym mis Hydref 1270 dinistriodd y castell oedd yn codi yng Nghaerffili, a phan ailgododd Gilbert yn 1271 daeth y tywysog â byddin yn ei erbyn.[[cite:cb39-lloyd-twyn-1268,f17a-lloyd2-seng1267,cb39-corbett-twyn-senghenydd]] Wedi’r cyfeddiannu daeth Gelli-gaer yn un o faenorau demên arglwyddiaeth Caerffili, ac mae’r Ymddiriedolaeth yn cysylltu diwedd dyddiau’r domen fel amddiffynfa â’r newid hwnnw.[[cite:cb39-ggat-twyncastell]]"),
    ("## The Line of Ifor After 1267",
     "## Llinach Ifor Wedi 1267"),
    ("The house of Ifor Bach did not fade from Senghenydd. Gruffudd ap Rhys’s son Llywelyn Bren, a great-grandson of Ifor and Nest, was a man of culture and wide lands in Senghenydd and Miskin, ‘a great man and powerful in his own country’. Early in 1316 he raised the hill country of Glamorgan and attacked Caerphilly, and when the marcher lords came against him he made a brave personal surrender that won the admiration even of an English chronicler. He was put to death at Cardiff under the Despensers, and his killing was later among the charges brought against them; on 11 February 1327 his six sons were given back their lands in Senghenydd.[[cite:cf-brei-dwb-bren]] The keeper’s account of that year of war shows how deep the rising ran in the old commote: at Merthyr and Gelligaer the mills were destroyed.[[cite:cb39-corbett-twyn-1316]]",
     "Ni phylodd tylwyth Ifor Bach o Senghennydd. Roedd Llywelyn Bren, mab Gruffudd ap Rhys a gor-ŵyr i Ifor a Nest, yn ŵr diwylliedig â thiroedd eang yn Senghennydd a Meisgyn, ‘gŵr mawr a nerthol yn ei wlad ei hun’. Yn gynnar yn 1316 cododd fryndir Morgannwg ac ymosod ar Gaerffili, a phan ddaeth arglwyddi’r Mers yn ei erbyn ildiodd ei hun yn bersonol ac yn ddewr, nes ennill edmygedd hyd yn oed croniclwr o Sais. Fe’i lladdwyd yng Nghaerdydd dan y Despenseriaid, a bu ei ladd yn ddiweddarach ymhlith y cyhuddiadau yn eu herbyn; ar 11 Chwefror 1327 cafodd ei chwe mab eu tiroedd yn Senghennydd yn ôl.[[cite:cf-brei-dwb-bren]] Dengys cyfrif y ceidwad am y flwyddyn ryfel honno mor ddwfn yr aeth y gwrthryfel yn yr hen gwmwd: ym Merthyr a Gelli-gaer dinistriwyd y melinau.[[cite:cb39-corbett-twyn-1316]]"),
    ("Clark, writing in 1883, found that Ifor’s descendants, in the male and the female line, still held land on both sides of the Caeach, about Merthyr and Morlais above it and about Van, Eglwysilan and Llanishen below. He noted too that the castles the de Clares raised in Senghenydd, at Whitchurch, Castell Coch, Morlais and Caerphilly, all stood on the private domain of Ifor’s house.[[cite:cb39-clark-twyn-ifor]] Twyn Castell is older than all of them. It is the castle the Welsh lords built for themselves, in the upland heart of their own commote, before any de Clare tower rose in the hills.[[cite:cb39-ggat-twyncastell,cb39-clark-twyn-ifor]]",
     "Cafodd Clark, yn ysgrifennu yn 1883, fod disgynyddion Ifor, yn llinach y gwryw a’r fenyw, yn dal tir ar ddwy ochr Caeach, o gwmpas Merthyr a Morlais uwch ei phen ac o gwmpas y Fan, Eglwysilan a Llanisien islaw. Nododd hefyd fod y cestyll a gododd y de Clares yn Senghennydd, yn yr Eglwys Newydd, Castell Coch, Morlais a Chaerffili, oll yn sefyll ar dir preifat tylwyth Ifor.[[cite:cb39-clark-twyn-ifor]] Mae Twyn Castell yn hŷn na’r un ohonynt. Dyma’r castell a gododd yr arglwyddi Cymreig iddynt eu hunain, yng nghalon fynyddig eu cwmwd eu hunain, cyn i’r un tŵr de Clare godi yn y bryniau.[[cite:cb39-ggat-twyncastell,cb39-clark-twyn-ifor]]"),
    ("## Twyn Castell Today",
     "## Twyn Castell Heddiw"),
    ("Twyn Castell still rises in its ravine at Gelligaer, a short walk from the Roman fort and the church of St Cattwg, within the village’s historic core, now a conservation area.[[cite:cb39-ggat-twyncastell]] Cadw counts it a monument of national importance: it is well preserved, an important relic of the medieval landscape, and there is a strong likelihood that the mound and the ground around it hold the remains of its buildings and undisturbed layers from the centuries of its use.[[cite:cb39-cadw-twyncastell]] For the story of Wales it is the seat of a Welsh house that kept its own commote in the hills for more than a century after Ifor Bach’s raid of 1158, the house of Ifor Bach, Cadwallon and Gruffudd ap Rhys. The mound at Gelligaer is where that story can still be found on the ground.[[cite:f17a-lloyd2-ifor,cb39-lloyd-twyn-llys,cb39-corbett-twyn-senghenydd]]",
     "Mae Twyn Castell yn dal i godi yn ei geunant yng Ngelli-gaer, dafliad carreg o’r gaer Rufeinig ac eglwys Sant Cattwg, o fewn craidd hanesyddol y pentref, sydd bellach yn ardal gadwraeth.[[cite:cb39-ggat-twyncastell]] Mae Cadw yn ei chyfrif yn heneb o bwysigrwydd cenedlaethol: mae mewn cyflwr da, yn grair pwysig o’r dirwedd ganoloesol, ac mae’n gryf debygol fod y domen a’r tir o’i chwmpas yn cadw olion ei hadeiladau a haenau heb eu tarfu o ganrifoedd ei defnydd.[[cite:cb39-cadw-twyncastell]] I hanes Cymru dyma sedd tylwyth Cymreig a gadwodd ei gwmwd ei hun yn y bryniau am fwy na chanrif wedi cyrch Ifor Bach yn 1158, tylwyth Ifor Bach, Cadwallon a Gruffudd ap Rhys. Yn y domen yng Ngelli-gaer y mae’r stori honno i’w chael ar y tir o hyd.[[cite:f17a-lloyd2-ifor,cb39-lloyd-twyn-llys,cb39-corbett-twyn-senghenydd]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-cantref-breiniol.html | The Cantref Breiniol",
     "-> place-cantref-breiniol.html | Y Cantref Breiniol"),
    ("-> town-gelligaer.html | Gelligaer",
     "-> town-gelligaer.html | Gelli-gaer"),
    ("-> person-ifor-bach.html | Ifor Bach",
     "-> person-ifor-bach.html | Ifor Bach"),
    ("-> person-llywelyn-bren.html | Llywelyn Bren",
     "-> person-llywelyn-bren.html | Llywelyn Bren"),
    ("-> place-caerffili.html | Caerphilly Castle",
     "-> place-caerffili.html | Castell Caerffili"),
    ("-> place-castell-coch.html | Castell Coch",
     "-> place-castell-coch.html | Castell Coch"),
])

_PLACE_2 = ("twyn-castell", "Twyn Castell", "Twyn Castell", "medieval", 51.6646, -3.24958, "1100s–1267", "castle", "",
         "The castle mound at Gelligaer, seat of the Welsh lords of Senghenydd, the house of Ifor Bach, until Gilbert de Clare seized Gruffudd ap Rhys in 1267.",
         "Y domen gastell yng Ngelli-gaer, sedd arglwyddi Cymreig Senghennydd, tylwyth Ifor Bach, hyd nes i Gilbert de Clare gipio Gruffudd ap Rhys yn 1267.")

_PHOTO_2 = {"twyn-castell": ("Gelligaer, Harp Inn.jpg",
                          "Gelligaer, the village of Twyn Castell, the castle mound of the lords of Senghenydd",
                          "Gelli-gaer, pentref Twyn Castell, tomen gastell arglwyddi Senghennydd",
                          "Roger Cornfoot, CC BY-SA 2.0")}


# ---------- tyn-y-celyn-castle-mound ----------
# ---------- Ty'n-y-Celyn Castle Mound (fragment for src/place_long_castle_b39.py; uses the b36 helpers _s, _page, _AO,
# _BHO, _SAM, _CADW, _LEWIS). New place "tyn-y-celyn-castle-mound". No place, LONG, GROW or ADD entry existed before
# (grep 'celyn' in src/*.py, leaving out Maes Celyn and Capel Celyn, found nothing for this mound), so nothing old was
# taken out. New sources, prefix cb39-, each opened and read on 1 January 2027: Cadw scheduled-monument full report
# MG028 (record 725); Cadw listed-building full report 7634 (St Melangell's Church, for its grid reference); RCAHMW,
# Inventory of the County of Montgomery (1911), nos. 847, 849 and 853 (pp. 167-168); T. W. Hancock, 'Pennant Melangell:
# its Parochial History and Antiquities', Montgomeryshire Collections vol. 10 (1877), pp. 221-222 and 225, vol. 11 (1878),
# pp. 338-339, and vol. 12 (1879), pp. 53-55 and 80; Samuel Lewis, Topographical Dictionary of Wales (1849), 'Pennant, or
# Pennant-Melangell'; Clwyd-Powys Archaeological Trust (now Heneb), Tanat Valley Historic Landscape Characterisation,
# areas 1020 (Penybontfawr) and 1006 (Garthgelynen). Older keys reused for what their notes say: cf-pwen-lloyd-ch8,
# cf-pwen-guest, cb36-hancock-mochnant, ch2-brut-1165, cf-pfad-lloyd-1165, cf-pwen-dwb-owain, cf-pwen-dwb-gwen,
# cf-pwen-dwb-gruff, cb37-lloyd-mochnant, cb37-cadw-cefnlloer, cb36-cadw-glaniwrch.
# Not found from the cloud: Coflein (403); Commons API (blocked), so the picture is one already on the site. Left out:
# Hancock's view that the mound is 'of a similar character, intention, and age' as the Maerdy mounds (his own surmise,
# given only as a comparison); Lewis's reason for Iorwerth Drwyndwn losing the succession and the word 'killed'
# (tradition only; the site keeps to 'died'); any builder or date for the mound beyond Cadw's 'medieval'.

_MC39 = ("Thomas W. Hancock, Collections Historical and Archaeological relating to Montgomeryshire (London: Powys-land "
         "Club); Internet Archive",
         "Thomas W. Hancock, Collections Historical and Archaeological relating to Montgomeryshire (Llundain: Clwb "
         "Powys-land); Internet Archive")
_RCM39 = ("Royal Commission on Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1911); "
          "Internet Archive",
          "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1911); Internet Archive")
_CPAT39 = ("Clwyd-Powys Archaeological Trust, Historic Landscape Characterisation (now held by Heneb)",
           "Ymddiriedolaeth Archaeolegol Clwyd-Powys, Nodweddu Tirwedd Hanesyddol (yng ngofal Heneb bellach)")
_CPAT39_URL = "https://heneb.org.uk/archive/cpat/projects/longer/histland/tanat/"

_s("cb39-cadw-celyn", "Cadw", "Cadw", "Ty'n-y-Celyn Castle Mound: scheduled monument MG028, full report", *_CADW,
   "Reference MG028, ‘Ty'n-y-Celyn Castle Mound’; Powys, community of Llanrhaeadr-ym-Mochnant; easting 310476, northing "
   "326261; Defence, motte, medieval. The remains of a motte of the medieval period (c. 1066–1540 AD). A motte "
   "is a large conical or pyramidal mound of soil and/or stone, usually surrounded by a wet or dry ditch, and surmounted "
   "by a tower of timber or stone. It is a large steep-sided motte with a flat top 15m in diameter. Of national importance for its potential to enhance knowledge of medieval defensive "
   "practices; well preserved and an important relic of the medieval landscape; a strong probability of structural "
   "evidence and intact associated deposits. Set beside other Cadw grid references, this puts the mound about 1,930 "
   "metres, a little over a mile, west of St Dogfan’s Church, Llanrhaeadr (listed building 636: 312393, 326025); about "
   "8,060 metres, five miles, east of St Melangell’s Church, Cwm Pennant (listed building 7634, grade I, community of "
   "Llangynog: 302420, 326550); about 3,940 metres, some two and a half miles, north-north-west of Tomen y Cefnlloer "
   "(MG026: 311875, 322579); and about 4,490 metres, nearly three miles, west of Tomen Cefn Glaniwrch (DE123: 314875, "
   "325377).",
   "Cyfeirnod MG028, ‘Ty'n-y-Celyn Castle Mound’; Powys, cymuned Llanrhaeadr-ym-Mochnant; dwyreiniad 310476, gogleddiad "
   "326261; amddiffynnol, mwnt, canoloesol. Olion mwnt o’r cyfnod canoloesol (tua 1066–1540 OC). Twmpath mawr "
   "conigol neu byramidaidd o bridd a/neu garreg yw mwnt, gyda ffos wlyb neu sych o’i gwmpas fel arfer, a thŵr o bren neu "
   "garreg ar ei ben. Mwnt mawr serth yw hwn, a’i ben gwastad 15m ar draws. O bwysigrwydd cenedlaethol am ei botensial i ehangu ein gwybodaeth am ddulliau amddiffyn "
   "canoloesol; wedi’i gadw’n dda ac yn grair pwysig o’r dirwedd ganoloesol; tebygolrwydd cryf o dystiolaeth adeileddol "
   "a dyddodion cyfan. O’i osod wrth gyfeirnodau grid eraill Cadw, mae hyn yn rhoi’r domen ychydig dros filltir i’r "
   "gorllewin o Eglwys Sant Dogfan, Llanrhaeadr (adeilad rhestredig 636: 312393, 326025); pum milltir i’r dwyrain o "
   "Eglwys Santes Melangell, Cwm Pennant (adeilad rhestredig 7634, gradd I, cymuned Llangynog: 302420, 326550); tua dwy "
   "filltir a hanner i’r gogledd-gogledd-orllewin o Domen y Cefnlloer (MG026: 311875, 322579); a bron i dair milltir i’r "
   "gorllewin o Domen Cefn Glaniwrch (DE123: 314875, 325377).",
   _SAM + "725")

_s("cb39-rcm-celyn", "RCAHMW, Montgomery (1911)", "CBHC, Trefaldwyn (1911)",
   "An Inventory of the Ancient Monuments in Wales and Monmouthshire: I. County of Montgomery, nos. 847, 849 and 853",
   *_RCM39,
   "P. 167, parish of Pennant, Division II (Earthworks), sub-division D (Castle mounts, without enclosures), no. 847, "
   "‘Tomen’, 6-inch Ordnance sheet Mont. 5 S.W., lat. 52° 49′ 34″, long. 3° 19′ 44″; owner Mr Robert Roberts, Bodynfol, "
   "Llanfechain; occupier Mr Morris Jones, Tyncelyn. ‘On the farm of Tyncelyn, immediately behind Tyn domen (Tithe "
   "Schedule, No. 1053), and in a field called “Cae’r domen” (Tithe Schedule, No. 1031), stands a well-preserved circular "
   "mound 30 feet high. Its summit has a diameter of 40 feet, and is quite level. A well-defined moat, 3 feet deep, "
   "surrounds the mound, save on the east, where it has evidently been filled up. The moat is 10 feet wide, and contains "
   "water all the year round. There is no trace of an adjoining bailey. The mound is described as a “Tumulus” upon the "
   "Ordnance sheet, but has far greater resemblance to a military structure.’ Visited 30 August 1910. No. 848: Pen y "
   "bont Farm, in the village of Pen y bont fawr, lat. 52° 48′ 35″, long. 3° 21′ 17″ (from these figures the mound lies "
   "about 2,500 metres, a mile and a half, north-east of it). No. 849, the parish church of St Thomas: townships of "
   "Cornorion, Garthgelynen Fawr (including Peniarth), Garthgelynen Fach, Cwm Blowty and Glanhafon; ‘The old parish of "
   "Pennant consisted of two parts, known as Upper and Lower’, the upper, with the ancient church of St Melangell, now "
   "merged into Llangynog; the present parish is the lower part, its church erected at Pen y bont fawr and consecrated "
   "in 1855; the larger of the two bells was brought from the mother church of Pennant Melangell. P. 168, no. 853, "
   "Castell pren, lat. 52° 49′ 23″, long. 3° 20′ 24″, a farm a little over a mile north-east of the village of Pen y bont "
   "fawr, called ‘Plas y garnedd’ in an 18th-century document (from these figures it lies about 820 metres, half a mile, "
   "west-south-west of the mound).",
   "T. 167, plwyf Pennant, Adran II (Gwrthgloddiau), is-adran D (tomenni castell heb loc), rhif 847, ‘Tomen’, dalen 6 "
   "modfedd yr Arolwg Ordnans Mont. 5 S.W., lled. 52° 49′ 34″, hyd. 3° 19′ 44″; perchennog Mr Robert Roberts, Bodynfol, "
   "Llanfechain; deiliad Mr Morris Jones, Tyncelyn. Ar fferm Tyncelyn, yn union y tu ôl i Dyn domen (Rhestr y Degwm, rhif "
   "1053), ac mewn cae o’r enw ‘Cae’r domen’ (Rhestr y Degwm, rhif 1031), saif twmpath crwn wedi’i gadw’n dda, 30 "
   "troedfedd o uchder. Mae ei gopa’n 40 troedfedd ar draws ac yn hollol wastad. Mae ffos amlwg, 3 troedfedd o ddyfnder, "
   "o amgylch y twmpath, ac eithrio ar y dwyrain, lle mae’n amlwg iddi gael ei llenwi. Mae’r ffos yn 10 troedfedd o led "
   "ac mae dŵr ynddi drwy’r flwyddyn. Nid oes ôl beili wrth ei ymyl. Disgrifir y twmpath fel ‘Tumulus’ ar ddalen yr "
   "Arolwg Ordnans, ond mae’n llawer tebycach i adeiledd milwrol. Ymwelwyd 30 Awst 1910. Rhif 848: Fferm Pen y bont, ym "
   "mhentref Pen-y-bont-fawr, lled. 52° 48′ 35″, hyd. 3° 21′ 17″ (o’r ffigurau hyn mae’r domen tua milltir a hanner i’r "
   "gogledd-ddwyrain ohoni). Rhif 849, eglwys y plwyf, Sant Tomos: trefgorddau Cornorion, Garthgelynen Fawr (gan "
   "gynnwys Peniarth), Garthgelynen Fach, Cwm Blowty a Glanhafon; roedd hen blwyf Pennant yn ddwy ran, Uchaf ac Isaf, a’r "
   "rhan uchaf, gydag eglwys hynafol Santes Melangell, bellach wedi’i huno â Llangynog; y rhan isaf yw’r plwyf presennol, "
   "a’i eglwys wedi’i chodi ym Mhen-y-bont-fawr a’i chysegru yn 1855; daethpwyd â’r fwyaf o’r ddwy gloch o fam-eglwys "
   "Pennant Melangell. T. 168, rhif 853, Castell pren, lled. 52° 49′ 23″, hyd. 3° 20′ 24″, fferm ychydig dros filltir i’r "
   "gogledd-ddwyrain o bentref Pen-y-bont-fawr, a elwir yn ‘Plas y garnedd’ mewn dogfen o’r 18fed ganrif (o’r ffigurau "
   "hyn mae tua hanner milltir i’r gorllewin-dde-orllewin o’r domen).",
   _AO + "inventoryofancie00roya")

_s("cb39-hancock-celyn-parish", "Mont. Coll., 10 (1877) and 11 (1878)", "Mont. Coll., 10 (1877) ac 11 (1878)",
   "‘Pennant Melangell: its Parochial History and Antiquities’, chapters I–II, vol. 10, pp. 221–222 and 225; vol. 11, "
   "pp. 338–339", *_MC39,
   "Vol. 10 (1877), p. 221: ‘The parish of Pennant is broken up into separated parcels. Its main portions lie in the "
   "basin of the Tanat’; it takes its name from the glen at the head of the Vale of the Tanat where the old parish "
   "church stands; ‘The word Pennant signifies the highest glen’; the parishes of Llangynog, Llanrhaiadr, Llanfyllin, "
   "Hirnant and Llanwddyn bound it and dismember it; pp. 221–222: apart from about fifty acres in Cwmblotty in the "
   "Denbighshire part of Llanrhaiadr, in Mochnant Is Rhaeadr, ‘it is otherwise wholly situated in the manor of "
   "Mochnant-uwch-Rhaeadr (that is Upper Mochnant)’; p. 222: distinguished as Upper and Lower Pennant; p. 225: ‘The "
   "parish of Llangynog, and the township of Glanhafon, belonging to Llanrhaiadr parish, intervene and divide the two "
   "parts of Pennant’; the townships of the lower division are Garthgelynenfawr, Garthgelynenfechan and Cornorion. Vol. "
   "11 (1878), p. 338: in 1851 the Lower Division held 498 people (Garthgelynenfawr 210, Garthgelynenfechan 182, "
   "Cornorion 106) and the Upper 250, the whole parish 748; p. 339: ‘The capital village of the parish is at "
   "Penybontfawr, in Lower Pennant’; the only school in the parish is at Penybontfawr, built in 1859 at a cost of £617.",
   "Cyf. 10 (1877), t. 221: mae plwyf Pennant wedi’i dorri’n ddarnau ar wahân, a’i brif rannau ym masn afon Tanat; daw "
   "ei enw o’r cwm ym mhen Dyffryn Tanat lle saif yr hen eglwys; ystyr Pennant yw’r cwm uchaf; mae plwyfi Llangynog, "
   "Llanrhaeadr, Llanfyllin, Hirnant a Llanwddyn yn ffinio ag ef ac yn ei ddatgymalu; tt. 221–222: ar wahân i tua hanner "
   "can erw yng Nghwm Blowty yn rhan sir Ddinbych o Lanrhaeadr, ym Mochnant Is Rhaeadr, mae’r cyfan ym maenor Mochnant "
   "Uwch Rhaeadr; t. 222: fe’i gwahaniaethir yn Bennant Uchaf ac Isaf; t. 225: mae plwyf Llangynog a threfgordd "
   "Glanhafon, sy’n perthyn i blwyf Llanrhaeadr, yn gorwedd rhwng dwy ran Pennant ac yn eu gwahanu; trefgorddau’r rhan "
   "isaf yw Garthgelynen Fawr, Garthgelynen Fechan a Chornorion. Cyf. 11 (1878), t. 338: yn 1851 roedd 498 o bobl yn y "
   "Rhan Isaf (Garthgelynen Fawr 210, Garthgelynen Fechan 182, Cornorion 106) a 250 yn yr Uchaf, 748 yn y plwyf cyfan; "
   "t. 339: prif bentref y plwyf yw Pen-y-bont-fawr, ym Mhennant Isaf; yr unig ysgol yn y plwyf yw’r un ym "
   "Mhen-y-bont-fawr, a godwyd yn 1859 am £617.",
   _AO + "montycollections10powyuoft")

_s("cb39-hancock-celyn-tumulus", "Mont. Coll., 12 (1879)", "Mont. Coll., 12 (1879)",
   "‘Pennant Melangell: its Parochial History and Antiquities’, chapters III–IV, pp. 53–55 and 79–80", *_MC39,
   "Pp. 53–55: the History of Monacella from a Latin manuscript, as translated by the Rev. Robert Williams of "
   "Llangadwaladr: Brochwel Ysgithrog, prince of Powys, went hunting ‘in the year of our Lord 604’ to Pennant, where his "
   "hounds chased a hare into a thicket and he found a virgin at prayer with the hare under the fold of her garment; "
   "the hounds would not go near; she said she had not seen the face of man for fifteen years, that she was the daughter "
   "of King Iowchel of Ireland, and that her name was Monacella; the prince gave her his lands ‘for the service of God, "
   "and that they may be a perpetual asylum, refuge, and defence’; she lived there thirty-seven years, the hares tame "
   "about her. P. 79: Iorwerth Drwyndwn (who died about 1180) died, according to tradition, on the hill above Pennant "
   "Church, at a place called Bwlch Croes Iorwerth; Hancock held that the churchyard effigies commemorate Iorwerth "
   "Drwyndwn and Melangell. P. 80: ‘The only vestige in the shape of military earthworks in the parish, is the Tumulus "
   "on the lands of Tyndomen, on Cefncoch ridge, in Lower Pennant; which measures about 128 feet diameter at the base, "
   "and 41 feet at the top, and has a height of about 30 feet. It is of a similar character, intention, and age no doubt "
   "as those of the Maerdy, and Tyndomen in the adjoining parish of Llanrhaiadr. The names of places in the immediate "
   "vicinity are all indicative of strife and war.’",
   "Tt. 53–55: Buchedd Monacella o lawysgrif Ladin, yng nghyfieithiad y Parch. Robert Williams, Llangadwaladr: aeth "
   "Brochwel Ysgithrog, tywysog Powys, i hela ‘yn y flwyddyn 604’ i Bennant, lle rhedodd ei gŵn ar ôl ysgyfarnog i "
   "ddrysni a chafodd yntau forwyn yn gweddïo gyda’r ysgyfarnog dan blyg ei gwisg; ni âi’r cŵn yn agos; dywedodd na "
   "welsai wyneb dyn ers pymtheng mlynedd, mai merch y Brenin Iowchel o Iwerddon ydoedd, ac mai Monacella oedd ei henw; "
   "rhoddodd y tywysog ei diroedd iddi at wasanaeth Duw, yn noddfa, lloches ac amddiffyn parhaol; bu fyw yno "
   "dri deg saith o flynyddoedd, a’r ysgyfarnogod yn ddof o’i chwmpas. T. 79: bu farw Iorwerth Drwyndwn (a fu farw tua "
   "1180), yn ôl traddodiad, ar y bryn uwchben eglwys Pennant, mewn lle o’r enw Bwlch Croes Iorwerth; daliai Hancock fod "
   "delwau’r fynwent yn coffáu Iorwerth Drwyndwn a Melangell. T. 80: yr unig olion gwrthgloddiau milwrol yn y plwyf yw’r "
   "‘Tumulus’ ar diroedd Tyndomen, ar grib Cefncoch, ym Mhennant Isaf, tua 128 troedfedd ar draws ei waelod a 41 "
   "troedfedd ar ei ben, a thua 30 troedfedd o uchder; mae’n debyg o ran natur, bwriad ac oed i rai’r Maerdy a Thyndomen "
   "ym mhlwyf cyfagos Llanrhaeadr; mae enwau’r lleoedd o’i gwmpas i gyd yn sôn am ymrafael a rhyfel.",
   _AO + "montycollections12powyuoft")

_s("cb39-lewis-celyn-pennant", "Lewis 1849", "Lewis 1849", "A Topographical Dictionary of Wales: Pennant, or "
   "Pennant-Melangell", *_LEWIS,
   "A village and parish in the Upper division of the hundred of Llanvyllin, county of Montgomery, 10 miles from "
   "Llanvyllin, 795 inhabitants; the name signifies ‘the head of the brook’, from its place near the source of the "
   "Tanat, which falls into the Vyrnwy near Llanymynech; St Monacella, by the Welsh called Melangell, had passed fifteen "
   "years in a small cell among the rocks near the church when Brochwel Yscythrog, Prince of Powys, gave her lands, with "
   "the privilege of sanctuary to all who fled thither; Iorwerth Drwyndwn, eldest son of Owain Gwynedd, fled to this "
   "place for shelter, and died not long afterwards at Bwlchcroes Iorwerth, not far from Pennant; ‘The parish is "
   "remarkable for the irregularity of its boundaries, portions of it being separated from others by the intervention "
   "of the parishes of Llangynog, Llanrhaiadr, and Hîrnant’; area 5,000 acres, of which 2,872 common or waste.",
   "Pentref a phlwyf yn rhan Uchaf cantref Llanfyllin, sir Drefaldwyn, 10 milltir o Lanfyllin, 795 o drigolion; ystyr "
   "yr enw yw ‘pen y nant’, am ei fod ger tarddiad afon Tanat, sy’n llifo i’r Efyrnwy ger Llanymynech; roedd Santes "
   "Monacella, a elwir gan y Cymry yn Felangell, wedi treulio pymtheng mlynedd mewn cell fechan ymhlith y creigiau ger yr "
   "eglwys pan roddodd Brochwel Ysgithrog, tywysog Powys, diroedd iddi, gyda braint noddfa i bawb a ffoai yno; ffodd "
   "Iorwerth Drwyndwn, mab hynaf Owain Gwynedd, yno am loches, a bu farw heb fod yn hir wedyn ym Mwlch Croes Iorwerth, "
   "heb fod ymhell o Bennant; mae’r plwyf yn nodedig am afreoleidd-dra ei ffiniau, gyda phlwyfi Llangynog, Llanrhaeadr a "
   "Hirnant yn gwahanu rhannau ohono oddi wrth ei gilydd; 5,000 o erwau, 2,872 ohonynt yn dir comin neu ddiffaith.",
   _BHO + "pp308-318")

_s("cb39-cpat-celyn-tanat", "CPAT, Tanat Valley", "YACP, Dyffryn Tanat",
   "The Tanat Valley: Penybontfawr (HLCA 1020) and Garthgelynen (HLCA 1006)", *_CPAT39,
   "HLCA 1020: the area fell within the commote of Mochnant Uwch Rhaeadr, Montgomeryshire, in a detached portion of the "
   "medieval parish of Pennant Melangell, whose church lay in Cwm Pennant to the west; St Thomas’s Church was built at "
   "Penybontfawr in the mid 19th century for the growing population of the lower portion of the parish and later became "
   "its parish church when the upper portion was merged with Llangynog; the village (formerly Bont Fawr) is almost "
   "wholly of the 19th century, grown up at the crossroads of the turnpikes between Oswestry, west Wales, Shrewsbury and "
   "Bala; old chapel 1835, church 1855, chapel 1867; Penybont Farm an early 17th-century stone farmhouse, and "
   "Peniarth-uchaf with a late 15th- to early 16th-century cruck-built building. HLCA 1006: the lower hill-slopes on the "
   "northern side of the Tanat valley between Llangynog and Llanrhaeadr lay within the parishes of Llangynog, the lower "
   "detached portion of Pennant Melangell and the Denbighshire part of Llanrhaeadr, and administratively within the "
   "commote of Mochnant Uwch Rhaeadr; a significant portion of the farms have or had cruck-framed hall houses or box-framed farmhouses of the "
   "late 15th to early 17th century.",
   "HLCA 1020: roedd yr ardal yng nghwmwd Mochnant Uwch Rhaeadr, sir Drefaldwyn, mewn rhan ar wahân o blwyf canoloesol "
   "Pennant Melangell, yr oedd ei eglwys yng Nghwm Pennant i’r gorllewin; codwyd Eglwys Sant Tomos ym Mhen-y-bont-fawr yng "
   "nghanol y 19eg ganrif ar gyfer poblogaeth gynyddol rhan isaf y plwyf, a daeth yn eglwys y plwyf pan unwyd y rhan "
   "uchaf â Llangynog; mae’r pentref (Bont Fawr gynt) bron i gyd o’r 19eg ganrif, wedi tyfu wrth groesffordd y "
   "tyrpegiau rhwng Croesoswallt, gorllewin Cymru, Amwythig a’r Bala; hen gapel 1835, eglwys 1855, capel 1867; Fferm "
   "Penybont yn ffermdy carreg o ddechrau’r 17eg ganrif, a Pheniarth Uchaf ag adeilad nenffyrch o ddiwedd y 15fed neu "
   "ddechrau’r 16eg ganrif. HLCA 1006: roedd llethrau isaf ochr ogleddol dyffryn Tanat rhwng Llangynog a Llanrhaeadr ym "
   "mhlwyfi Llangynog, rhan isaf ar wahân Pennant Melangell a rhan sir Ddinbych o Lanrhaeadr, ac yng nghwmwd Mochnant "
   "Uwch Rhaeadr; mae gan gyfran sylweddol o’r ffermydd, neu roedd ganddynt, neuaddau nenffyrch neu ffermdai ffrâm bocs o ddiwedd y "
   "15fed hyd ddechrau’r 17eg ganrif.",
   _CPAT39_URL + "1020.htm")


LONG["tyn-y-celyn-castle-mound"] = _page([
    ("Ty'n-y-Celyn Castle Mound is a medieval motte in the Tanat valley, on the farm of Tyncelyn in Lower Pennant, the "
     "eastern part of the old parish of Pennant Melangell. It stands a little over a mile west of St Dogfan’s church at "
     "Llanrhaeadr-ym-Mochnant, about a mile and a half north-east of Pen-y-bont-fawr, and five miles east of the mother "
     "church of St Melangell in Cwm Pennant. Today it lies in the community of "
     "Llanrhaeadr-ym-Mochnant.[[cite:cb39-cadw-celyn,cb39-rcm-celyn]] The mound is a motte, the kind of earthwork that "
     "carried a tower of timber or stone, and Cadw protects it as a monument of national importance, well preserved and with a "
     "strong likelihood of buried remains. It belongs to Mochnant Uwch Rhaeadr, the upper half of the commote of Mochnant, "
     "the land of the princes of Southern Powys.[[cite:cb39-cadw-celyn,cb39-hancock-celyn-parish]]",
     "Mwnt canoloesol yn nyffryn Tanat yw Tomen Tŷ'n-y-celyn, ar fferm Tyncelyn ym Mhennant Isaf, rhan ddwyreiniol hen "
     "blwyf Pennant Melangell. Saif ychydig dros filltir i’r gorllewin o eglwys Sant Dogfan yn Llanrhaeadr-ym-Mochnant, tua "
     "milltir a hanner i’r gogledd-ddwyrain o Ben-y-bont-fawr, a phum milltir i’r dwyrain o fam-eglwys Santes Melangell yng "
     "Nghwm Pennant. Heddiw mae yng nghymuned Llanrhaeadr-ym-Mochnant.[[cite:cb39-cadw-celyn,cb39-rcm-celyn]] Mwnt yw’r "
     "domen, y math o wrthglawdd a gariai dŵr o bren neu garreg, ac mae Cadw yn ei gwarchod fel heneb o "
     "bwysigrwydd cenedlaethol, wedi’i chadw’n dda a chyda thebygolrwydd cryf o olion claddedig. Perthyn i Fochnant Uwch "
     "Rhaeadr, hanner uchaf cwmwd Mochnant, tir tywysogion De Powys.[[cite:cb39-cadw-celyn,cb39-hancock-celyn-parish]]"),
    ("|| Stands | On the farm of Tyncelyn, Lower Pennant, a little over a mile west of Llanrhaeadr-ym-Mochnant church[[cite:cb39-rcm-celyn,cb39-cadw-celyn]]",
     "|| Saif | Ar fferm Tyncelyn, Pennant Isaf, ychydig dros filltir i’r gorllewin o eglwys Llanrhaeadr-ym-Mochnant[[cite:cb39-rcm-celyn,cb39-cadw-celyn]]"),
    ("|| Kind | A motte with a wet ditch, about 30 feet (9 metres) high, with no bailey[[cite:cb39-rcm-celyn,cb39-cadw-celyn]]",
     "|| Math | Mwnt â ffos wlyb, tua 30 troedfedd (9 metr) o uchder, heb feili[[cite:cb39-rcm-celyn,cb39-cadw-celyn]]"),
    ("|| Date | Medieval[[cite:cb39-cadw-celyn]]",
     "|| Dyddiad | Canoloesol[[cite:cb39-cadw-celyn]]"),
    ("|| Commote | Mochnant Uwch Rhaeadr, in Southern Powys; later Montgomeryshire, now Powys[[cite:cb39-hancock-celyn-parish,cb39-cpat-celyn-tanat]]",
     "|| Cwmwd | Mochnant Uwch Rhaeadr, yn Ne Powys; sir Drefaldwyn wedyn, Powys heddiw[[cite:cb39-hancock-celyn-parish,cb39-cpat-celyn-tanat]]"),
    ("|| Protected | A scheduled monument (Cadw MG028)[[cite:cb39-cadw-celyn]]",
     "|| Gwarchodaeth | Heneb gofrestredig (Cadw MG028)[[cite:cb39-cadw-celyn]]"),

    ("## The Mound on the Farm of Tyncelyn",
     "## Y Domen ar Fferm Tyncelyn"),
    ("The Royal Commission on Ancient Monuments came to the mound on 30 August 1910 and entered it in its inventory of "
     "Montgomeryshire as a castle mount without an enclosure. On the farm of Tyncelyn, immediately behind the house called "
     "Tyn domen and in a field called Cae’r domen, it found ‘a well-preserved circular mound 30 feet high’, its summit 40 "
     "feet across and ‘quite level’. A moat 10 feet wide and 3 feet deep ran round it on every side but the east, where it "
     "had been filled up, and it held water all the year round. There was no trace of a bailey. The Ordnance map called "
     "the mound a ‘Tumulus’, but the Commission wrote that it had ‘far greater resemblance to a military "
     "structure’.[[cite:cb39-rcm-celyn]]",
     "Daeth y Comisiwn Brenhinol Henebion at y domen ar 30 Awst 1910 a’i chofnodi yn ei restr o sir Drefaldwyn fel tomen "
     "gastell heb loc. Ar fferm Tyncelyn, yn union y tu ôl i’r tŷ o’r enw Tyn domen ac mewn cae o’r enw Cae’r domen, cafodd "
     "‘a well-preserved circular mound 30 feet high’, twmpath crwn 30 troedfedd o uchder, a’i gopa’n 40 troedfedd ar draws "
     "ac yn hollol wastad. Roedd ffos 10 troedfedd o led a 3 troedfedd o ddyfnder o’i chwmpas ar bob ochr ond y dwyrain, lle "
     "y’i llenwyd, ac roedd dŵr ynddi drwy’r flwyddyn. Nid oedd ôl beili. Galwai map yr Arolwg Ordnans y domen yn "
     "‘Tumulus’, ond ysgrifennodd y Comisiwn ei bod yn llawer tebycach i adeiledd milwrol.[[cite:cb39-rcm-celyn]]"),
    ("Thirty years before, Thomas Hancock of Llanrhaeadr, the historian of the parish, had measured the same mound for the "
     "Powys-land Club. He called it ‘the only vestige in the shape of military earthworks in the parish’, the mound on the "
     "lands of Tyndomen in Lower Pennant, about 128 feet across at the base and 41 feet at the top, and about 30 feet "
     "high. He set it beside the mounds of the Maerdy across the parish boundary in Llanrhaeadr, and he noted that ‘the "
     "names of places in the immediate vicinity are all indicative of strife and war’.[[cite:cb39-hancock-celyn-tumulus]] "
     "The two records agree on its height of about 30 feet, some 9 metres, and on its flat top about 40 feet, some 12 "
     "metres, across. Cadw now describes it as a large, steep-sided motte of the medieval period with a flat top, well preserved and an important "
     "relic of the medieval landscape.[[cite:cb39-rcm-celyn,cb39-cadw-celyn]]",
     "Ddeng mlynedd ar hugain ynghynt roedd Thomas Hancock o Lanrhaeadr, hanesydd y plwyf, wedi mesur yr un domen i Glwb "
     "Powys-land. Fe’i galwodd yn ‘the only vestige in the shape of military earthworks in the parish’, yr unig olion "
     "gwrthgloddiau milwrol yn y plwyf, y domen ar diroedd Tyndomen ym Mhennant Isaf, tua 128 troedfedd ar draws ei gwaelod "
     "a 41 troedfedd ar ei phen, a thua 30 troedfedd o uchder. Fe’i gosododd ochr yn ochr â thomenni’r Maerdy dros ffin y "
     "plwyf yn Llanrhaeadr, a nododd fod enwau’r lleoedd o’i chwmpas i gyd yn sôn am ymrafael a "
     "rhyfel.[[cite:cb39-hancock-celyn-tumulus]] Mae’r ddau gofnod yn cytuno ar ei huchder, tua 30 troedfedd, rhyw 9 metr, "
     "ac ar ei phen gwastad tua 40 troedfedd, rhyw 12 metr, ar draws. Mae Cadw bellach yn ei disgrifio fel mwnt mawr serth o’r "
     "cyfnod canoloesol â phen gwastad, wedi’i chadw’n dda ac yn grair pwysig o’r dirwedd ganoloesol.[[cite:cb39-rcm-celyn,cb39-cadw-celyn]]"),

    ("## Lower Pennant",
     "## Pennant Isaf"),
    ("The mound stands in a parish broken into pieces. Hancock wrote that ‘the parish of Pennant is broken up into "
     "separated parcels’, its main parts in the basin of the Tanat, and Samuel Lewis called it ‘remarkable for the "
     "irregularity of its boundaries’. The name means the highest glen, the glen at the head of the Tanat where the old "
     "church stands.[[cite:cb39-hancock-celyn-parish,cb39-lewis-celyn-pennant]] The parish of Llangynog and the township of "
     "Glanhafon lie between its two halves, Upper and Lower Pennant. Lower Pennant was made up of the townships of "
     "Garthgelynen Fawr, Garthgelynen Fechan and Cornorion, and in 1851 it held 498 of the parish’s 748 people. Save for "
     "about fifty acres in Cwm Blowty, the whole parish lay in the manor of Mochnant Uwch Rhaeadr, the upper half of the "
     "old commote.[[cite:cb39-hancock-celyn-parish]]",
     "Saif y domen mewn plwyf sydd wedi’i dorri’n ddarnau. Ysgrifennodd Hancock fod plwyf Pennant wedi’i chwalu’n "
     "ddarnau ar wahân, a’i brif rannau ym masn afon Tanat, a dywedodd Samuel Lewis ei fod yn nodedig am afreoleidd-dra ei "
     "ffiniau. Ystyr yr enw yw’r cwm uchaf, y cwm ym mhen Tanat lle saif yr hen "
     "eglwys.[[cite:cb39-hancock-celyn-parish,cb39-lewis-celyn-pennant]] Mae plwyf Llangynog a threfgordd Glanhafon yn "
     "gorwedd rhwng ei ddau hanner, Pennant Uchaf a Phennant Isaf. Trefgorddau Garthgelynen Fawr, Garthgelynen Fechan a "
     "Chornorion oedd Pennant Isaf, ac yn 1851 roedd 498 o 748 o bobl y plwyf yn byw yno. Ar wahân i tua hanner can erw yng "
     "Nghwm Blowty, roedd y plwyf cyfan ym maenor Mochnant Uwch Rhaeadr, hanner uchaf yr hen "
     "gwmwd.[[cite:cb39-hancock-celyn-parish]]"),
    ("In time the lower part became a parish of its own. Pen-y-bont-fawr, once called Bont Fawr, grew up in the "
     "nineteenth century at the crossroads of the turnpikes between Oswestry, Shrewsbury, Bala and west Wales, and Hancock "
     "called it ‘the capital village of the parish’.[[cite:cb39-cpat-celyn-tanat,cb39-hancock-celyn-parish]] Its church of "
     "St Thomas was consecrated in 1855, and the larger of its two bells was brought from the mother church of Pennant "
     "Melangell. When the upper part of the parish was joined to Llangynog, the church at Pen-y-bont-fawr became the "
     "parish church of Pennant.[[cite:cb39-rcm-celyn,cb39-cpat-celyn-tanat]] The farms round about are older than the "
     "village: Penybont Farm is an early seventeenth-century stone house, and Peniarth-uchaf has a cruck-built building of "
     "the late fifteenth or early sixteenth century.[[cite:cb39-cpat-celyn-tanat]]",
     "Ymhen amser daeth y rhan isaf yn blwyf ar ei phen ei hun. Tyfodd Pen-y-bont-fawr, Bont Fawr gynt, yn y bedwaredd "
     "ganrif ar bymtheg wrth groesffordd y tyrpegiau rhwng Croesoswallt, Amwythig, y Bala a gorllewin Cymru, a’i alw gan "
     "Hancock yn brif bentref y plwyf.[[cite:cb39-cpat-celyn-tanat,cb39-hancock-celyn-parish]] Cysegrwyd ei eglwys, Sant "
     "Tomos, yn 1855, a daethpwyd â’r fwyaf o’i dwy gloch o fam-eglwys Pennant Melangell. Pan unwyd rhan uchaf y plwyf â "
     "Llangynog, daeth yr eglwys ym Mhen-y-bont-fawr yn eglwys plwyf Pennant.[[cite:cb39-rcm-celyn,cb39-cpat-celyn-tanat]] "
     "Mae’r ffermydd o gwmpas yn hŷn na’r pentref: ffermdy carreg o ddechrau’r ail ganrif ar bymtheg yw Fferm Penybont, ac "
     "mae gan Beniarth Uchaf adeilad nenffyrch o ddiwedd y bymthegfed neu ddechrau’r unfed ganrif ar "
     "bymtheg.[[cite:cb39-cpat-celyn-tanat]]"),

    ("## Melangell’s Sanctuary",
     "## Noddfa Melangell"),
    ("The mother church of the parish, five miles up the valley, is the church of St Melangell, the ancient sanctuary "
     "that J. E. Lloyd described hidden in a fold of the mountains, with its venerable yews.[[cite:cb39-cadw-celyn,cf-pwen-lloyd-ch8]] "
     "The Latin History of Monacella, which Hancock printed in English, tells how Brochwel Ysgithrog, prince of Powys, went "
     "hunting at Pennant in the year 604. His hounds chased a hare into a thorny thicket, and there he found a maiden at "
     "prayer with the hare sheltering under the fold of her dress, and the hounds would come no nearer. She told him she "
     "was the daughter of a king of Ireland and had not seen the face of a man for fifteen years. Brochwel gave her the "
     "land ‘for the service of God, and that they may be a perpetual asylum, refuge, and defence’.[[cite:cb39-hancock-celyn-tumulus,cb39-lewis-celyn-pennant]]",
     "Mam-eglwys y plwyf, bum milltir i fyny’r dyffryn, yw eglwys Santes Melangell, yr hen noddfa a ddisgrifiodd J. E. "
     "Lloyd yn guddiedig ym mhlyg y mynyddoedd, gyda’i hywen hynafol.[[cite:cb39-cadw-celyn,cf-pwen-lloyd-ch8]] Mae "
     "Buchedd Ladin Monacella, a argraffodd Hancock yn Saesneg, yn adrodd sut yr aeth Brochwel Ysgithrog, tywysog Powys, i "
     "hela ym Mhennant yn y flwyddyn 604. Rhedodd ei gŵn ar ôl ysgyfarnog i ddrysni o ddrain, ac yno cafodd forwyn yn "
     "gweddïo a’r ysgyfarnog yn llochesu dan blyg ei gwisg, ac nid âi’r cŵn yn nes. Dywedodd wrtho mai merch i frenin "
     "Iwerddon ydoedd ac na welsai wyneb dyn ers pymtheng mlynedd. Rhoddodd Brochwel y tir iddi at wasanaeth Duw, yn "
     "noddfa, lloches ac amddiffyn am byth.[[cite:cb39-hancock-celyn-tumulus,cb39-lewis-celyn-pennant]]"),
    ("Melangell lived there for thirty-seven years, the story goes on, with the hares as tame about her as any farm "
     "animal, and the princes of Powys after Brochwel confirmed Pennant as a perpetual place of refuge.[[cite:cb39-hancock-celyn-tumulus]] "
     "The valley kept that name for shelter. Lewis recorded that Iorwerth Drwyndwn, the eldest son of Owain Gwynedd, came "
     "to Pennant for shelter and died not long afterwards at Bwlch Croes Iorwerth, not "
     "far away; Hancock placed that pass on the hill above the church.[[cite:cb39-lewis-celyn-pennant,cb39-hancock-celyn-tumulus]] The "
     "mound at Tyncelyn stands in the lower part of this same parish, on the road down the valley from the sanctuary "
     "towards Llanrhaeadr.[[cite:cb39-hancock-celyn-parish,cb39-cadw-celyn]]",
     "Bu Melangell fyw yno am dri deg saith o flynyddoedd, medd yr hanes, a’r ysgyfarnogod mor ddof o’i chwmpas ag unrhyw "
     "anifail fferm, a chadarnhaodd tywysogion Powys ar ôl Brochwel Bennant yn lle noddfa am "
     "byth.[[cite:cb39-hancock-celyn-tumulus]] Cadwodd y cwm yr enw hwnnw am loches. Cofnododd Lewis i Iorwerth Drwyndwn, "
     "mab hynaf Owain Gwynedd, ddod i Bennant am loches a marw heb fod yn hir wedyn ym Mwlch Croes "
     "Iorwerth, heb fod ymhell; gosododd Hancock y bwlch hwnnw ar y bryn uwchben yr eglwys.[[cite:cb39-lewis-celyn-pennant,cb39-hancock-celyn-tumulus]] Saif y domen yn Nhyncelyn yn rhan isaf yr un "
     "plwyf, ar y ffordd i lawr y dyffryn o’r noddfa tua Llanrhaeadr.[[cite:cb39-hancock-celyn-parish,cb39-cadw-celyn]]"),

    ("## Mochnant Above the Waterfall",
     "## Mochnant Uwch Rhaeadr"),
    ("Mochnant was a commote of Powys, the ‘fair wooded country’ of the poet Llywarch ap Llywelyn, where the Tanat "
     "broadens beneath the Berwyn; the story of Math son of Mathonwy says it took its name from the swine of Gwydion, "
     "which rested in ‘that Commot in Powys, which also upon account thereof is called Mochnant’.[[cite:cf-pwen-lloyd-ch8,cf-pwen-guest]] "
     "In 1166 the two Owains, Owain Cyfeiliog and Owain Fychan, drove their uncle Iorwerth Goch out of Mochnant and shared "
     "it between them, making the stream of the Rhaeadr the line between the two halves, as the Brut records. Mochnant "
     "Uwch Rhaeadr, above the waterfall, fell to Owain Cyfeiliog, and the stream has been a boundary ever since, later "
     "between the counties of Montgomery and Denbigh.[[cite:ch2-brut-1165,cf-pfad-lloyd-1165,cb36-hancock-mochnant,cf-pwen-lloyd-ch8]]",
     "Cwmwd ym Mhowys oedd Mochnant, ‘gwlad deg goediog’ y bardd Llywarch ap Llywelyn, lle mae Tanat yn lledu islaw’r "
     "Berwyn; dywed stori Math fab Mathonwy iddo gael ei enw o foch Gwydion, a orffwysodd yn y cwmwd hwnnw ym Mhowys a "
     "elwir felly yn Fochnant.[[cite:cf-pwen-lloyd-ch8,cf-pwen-guest]] Yn 1166 gyrrodd y ddau Owain, Owain Cyfeiliog ac "
     "Owain Fychan, eu hewythr Iorwerth Goch allan o Fochnant a’i rannu rhyngddynt, gan wneud nant y Rhaeadr yn ffin rhwng "
     "y ddau hanner, fel y cofnoda’r Brut. Syrthiodd Mochnant Uwch Rhaeadr i Owain Cyfeiliog, a bu’r nant yn ffin byth "
     "oddi ar hynny, yn ddiweddarach rhwng siroedd Trefaldwyn a "
     "Dinbych.[[cite:ch2-brut-1165,cf-pfad-lloyd-1165,cb36-hancock-mochnant,cf-pwen-lloyd-ch8]]"),
    ("Owain Cyfeiliog was both prince and poet. He came to the muster of the princes under Owain Gwynedd against Henry II "
     "in 1165, and in 1170 he founded the Cistercian abbey of Strata Marcella, where he died in 1197 and lies buried. In "
     "1195 he handed his lands to his son Gwenwynwyn.[[cite:cf-pwen-dwb-owain]] When Gwenwynwyn gained Arwystli in 1197, "
     "almost the whole country between the Tanat and the Severn came under his rule, and from then on it was known as "
     "Powys Wenwynwyn, broadly the later county of Montgomery. He allied with Llywelyn the Great in 1212 and did homage to "
     "him in 1215.[[cite:cf-pwen-dwb-gwen]] Mochnant Uwch Rhaeadr, and the mound in Lower Pennant with it, lay inside "
     "that southern Powys, at the northern edge of its lands along the Tanat.[[cite:cb37-lloyd-mochnant,cb39-cpat-celyn-tanat]]",
     "Roedd Owain Cyfeiliog yn dywysog ac yn fardd. Daeth i lu’r tywysogion dan Owain Gwynedd yn erbyn Harri II yn 1165, "
     "ac yn 1170 sefydlodd abaty Sistersaidd Ystrad Marchell, lle bu farw yn 1197 ac y’i claddwyd. Yn 1195 trosglwyddodd "
     "ei diroedd i’w fab Gwenwynwyn.[[cite:cf-pwen-dwb-owain]] Pan gafodd Gwenwynwyn Arwystli yn 1197, daeth bron yr holl "
     "wlad rhwng Tanat a Hafren dan ei reolaeth, ac o hynny ymlaen fe’i gelwid yn Bowys Wenwynwyn, yn fras sir Drefaldwyn "
     "ddiweddarach. Gwnaeth gynghrair â Llywelyn Fawr yn 1212 a thalu gwrogaeth iddo yn 1215.[[cite:cf-pwen-dwb-gwen]] Roedd "
     "Mochnant Uwch Rhaeadr, a’r domen ym Mhennant Isaf gydag ef, o fewn y Powys deheuol hwnnw, ar ymyl ogleddol ei "
     "diroedd ar hyd Tanat.[[cite:cb37-lloyd-mochnant,cb39-cpat-celyn-tanat]]"),

    ("In the thirteenth century upper Mochnant passed to Gwenwynwyn’s son. In 1241 Henry III invested Gruffudd ap "
     "Gwenwynwyn with the family lands of Arwystli, Cyfeiliog, Mawddwy, Caereinion, Y Tair Swydd and Upper Mochnant. In "
     "the same year the king’s court upheld a claim to Mochnant Uwch Rhaeadr by Llywelyn Fychan and Owain Fychan of "
     "Mechain, a commote that Dafydd ap Llywelyn had held with most of Powys "
     "Wenwynwyn.[[cite:cf-pwen-dwb-gruff,cb37-lloyd-mochnant]] On 12 December 1263 Gruffudd came to terms with Llywelyn ap "
     "Gruffudd, taking him as his lord, and in return he received back Cyfeiliog, Arwystli, Caereinion and Mochnant. The "
     "Treaty of Montgomery of 1267 confirmed the arrangement. From his castle at Pool, Gruffudd then ruled almost the "
     "whole of modern Montgomeryshire, and in 1271 he joined Llywelyn’s campaign against "
     "Caerphilly.[[cite:cb37-lloyd-mochnant,cf-pwen-dwb-gruff]]",
     "Yn y drydedd ganrif ar ddeg aeth Mochnant uchaf i fab Gwenwynwyn. Yn 1241 rhoddodd Harri III i Ruffudd ap "
     "Gwenwynwyn diroedd y teulu yn Arwystli, Cyfeiliog, Mawddwy, Caereinion, Y Tair Swydd a Mochnant Uchaf. Yr un "
     "flwyddyn cadarnhaodd llys y brenin hawl Llywelyn Fychan ac Owain Fychan o Fechain i Fochnant Uwch Rhaeadr, cwmwd a "
     "ddaliasai Dafydd ap Llywelyn gyda’r rhan fwyaf o Bowys Wenwynwyn.[[cite:cf-pwen-dwb-gruff,cb37-lloyd-mochnant]] Ar 12 "
     "Rhagfyr 1263 daeth Gruffudd i gytundeb â Llywelyn ap Gruffudd, gan ei gymryd yn arglwydd, a chafodd yn ôl Gyfeiliog, "
     "Arwystli, Caereinion a Mochnant. Cadarnhaodd Cytundeb Trefaldwyn 1267 y trefniant. O’i gastell yn y Trallwng rheolai "
     "Gruffudd wedyn bron y cyfan o sir Drefaldwyn heddiw, ac yn 1271 ymunodd ag ymgyrch Llywelyn yn erbyn "
     "Caerffili.[[cite:cb37-lloyd-mochnant,cf-pwen-dwb-gruff]]"),

    ("## A Motte in the Tanat Valley",
     "## Mwnt yn Nyffryn Tanat"),
    ("Ty'n-y-Celyn is one of a group of mottes in the Mochnant country. Some two and a half miles to the south-south-east, "
     "on the ridge of Moel Frochas, stands Tomen y Cefnlloer, and nearly three miles to the east, above the Iwrch on the "
     "lower side of the Rhaeadr, stands Tomen Cefn Glaniwrch; both have their own pages on this "
     "site.[[cite:cb39-cadw-celyn,cb37-cadw-cefnlloer,cb36-cadw-glaniwrch]] Closer at hand, about half a mile west-south-west of the "
     "mound, the Royal Commission listed the farm of Castell Pren, a little over a mile north-east of Pen-y-bont-fawr, "
     "which an eighteenth-century document calls Plas y Garnedd.[[cite:cb39-rcm-celyn]] On the northern slopes of the "
     "valley between Llangynog and Llanrhaeadr, in Llangynog, Lower Pennant and the Denbighshire part of Llanrhaeadr, many farms have or had cruck-framed hall houses or "
     "timber-framed farmhouses of the late fifteenth to early seventeenth century, a sign of a long-settled "
     "countryside.[[cite:cb39-cpat-celyn-tanat]]",
     "Mae Tŷ'n-y-celyn yn un o griw o fwntiau yng ngwlad Mochnant. Tua dwy filltir a hanner i’r de-dde-ddwyrain, ar grib "
     "Moel Frochas, saif Tomen y Cefnlloer, a bron i dair milltir i’r dwyrain, uwchben afon Iwrch ar ochr isaf y Rhaeadr, "
     "saif Tomen Cefn Glaniwrch; mae gan y ddwy eu tudalennau eu hunain ar y "
     "wefan.[[cite:cb39-cadw-celyn,cb37-cadw-cefnlloer,cb36-cadw-glaniwrch]] Yn nes, tua hanner milltir i’r gorllewin-dde-orllewin o’r "
     "domen, rhestrodd y Comisiwn Brenhinol fferm Castell Pren, ychydig dros filltir i’r gogledd-ddwyrain o "
     "Ben-y-bont-fawr, a elwir yn Plas y Garnedd mewn dogfen o’r ddeunawfed ganrif.[[cite:cb39-rcm-celyn]] Ar lethrau "
     "gogleddol y dyffryn rhwng Llangynog a Llanrhaeadr, ym mhlwyfi Llangynog, Pennant Isaf a rhan sir Ddinbych o Lanrhaeadr, mae gan lawer o ffermydd, neu roedd ganddynt, "
     "neuaddau nenffyrch neu ffermdai ffrâm bren o ddiwedd y bymthegfed hyd ddechrau’r ail ganrif ar bymtheg, arwydd o "
     "gefn gwlad a fu’n gartref i bobl ers amser maith.[[cite:cb39-cpat-celyn-tanat]]"),

    ("Ty'n-y-Celyn Castle Mound still stands on its farm in Lower Pennant, 30 feet high, with its level top and its "
     "water-filled ditch, much as the Royal Commission found it in 1910 and as Hancock measured it a generation "
     "before.[[cite:cb39-rcm-celyn,cb39-hancock-celyn-tumulus,cb39-cadw-celyn]] It belongs to the upper half of Mochnant, "
     "the share that fell to Owain Cyfeiliog in 1166 and passed to Gwenwynwyn and to Gruffudd ap Gwenwynwyn, lords of "
     "the whole of Southern Powys. Five miles up the valley lies Melangell’s sanctuary, the mother church of its parish, "
     "and a little over a mile down the valley lies Llanrhaeadr, the mother church of the "
     "commote.[[cite:cf-pfad-lloyd-1165,cf-pwen-dwb-gwen,cf-pwen-dwb-gruff,cf-pwen-lloyd-ch8,cb36-cadw-dogfan]] The mound keeps its place between them, in the "
     "field still called Cae’r domen, a monument of the princes of Powys in the Tanat valley.[[cite:cb39-rcm-celyn,cb39-cadw-celyn]]",
     "Saif Tomen Tŷ'n-y-celyn o hyd ar ei fferm ym Mhennant Isaf, 30 troedfedd o uchder, gyda’i phen gwastad a’i ffos "
     "lawn dŵr, fwy neu lai fel y’i cafodd y Comisiwn Brenhinol yn 1910 ac fel y’i mesurwyd gan Hancock genhedlaeth "
     "ynghynt.[[cite:cb39-rcm-celyn,cb39-hancock-celyn-tumulus,cb39-cadw-celyn]] Perthyn i hanner uchaf Mochnant, y gyfran a "
     "syrthiodd i Owain Cyfeiliog yn 1166 ac a aeth i Wenwynwyn ac i Ruffudd ap Gwenwynwyn, arglwyddi De Powys i gyd. Bum "
     "milltir i fyny’r dyffryn mae noddfa Melangell, mam-eglwys ei phlwyf, ac ychydig dros filltir i lawr y dyffryn mae "
     "Llanrhaeadr, mam-eglwys y cwmwd.[[cite:cf-pfad-lloyd-1165,cf-pwen-dwb-gwen,cf-pwen-dwb-gruff,cf-pwen-lloyd-ch8,cb36-cadw-dogfan]] Mae’r domen yn cadw ei lle "
     "rhyngddynt, yn y cae a elwir o hyd yn Cae’r domen, heneb o oes tywysogion Powys yn nyffryn "
     "Tanat.[[cite:cb39-rcm-celyn,cb39-cadw-celyn]]"),

    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-pennantmelangell.html | Pennant Melangell",
     "-> place-pennantmelangell.html | Pennant Melangell"),
    ("-> person-melangell.html | Saint Melangell",
     "-> person-melangell.html | Santes Melangell"),
    ("-> town-llanrhaeadr-ym-mochnant.html | Llanrhaeadr-ym-Mochnant",
     "-> town-llanrhaeadr-ym-mochnant.html | Llanrhaeadr-ym-Mochnant"),
    ("-> place-tomen-y-cefnlloer.html | Tomen y Cefnlloer",
     "-> place-tomen-y-cefnlloer.html | Tomen y Cefnlloer"),
    ("-> place-tomen-cefn-glaniwrch.html | Tomen Cefn Glaniwrch",
     "-> place-tomen-cefn-glaniwrch.html | Tomen Cefn Glaniwrch"),
    ("-> place-cantref-powys-wenwynwyn.html | Powys Wenwynwyn",
     "-> place-cantref-powys-wenwynwyn.html | Powys Wenwynwyn"),
    ("-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
     "-> person-owain-cyfeiliog.html | Owain Cyfeiliog"),
    ("-> person-gwenwynwyn.html | Gwenwynwyn",
     "-> person-gwenwynwyn.html | Gwenwynwyn"),
    ("-> person-iorwerth-drwyndwn.html | Iorwerth Drwyndwn",
     "-> person-iorwerth-drwyndwn.html | Iorwerth Drwyndwn"),
    ("-> person-brochwel-ysgithrog.html | Brochwel Ysgithrog",
     "-> person-brochwel-ysgithrog.html | Brochwel Ysgithrog"),
])

_PLACE_3 = ("tyn-y-celyn-castle-mound", "Ty'n-y-Celyn Castle Mound", "Tomen Tŷ'n-y-celyn", "medieval", 52.82641, -3.33009,
         "1066–1540", "castle", "",
         "The castle mound on the farm of Tyncelyn in Lower Pennant, between Pen-y-bont-fawr and Llanrhaeadr-ym-Mochnant, in the commote of Mochnant Uwch Rhaeadr that fell to Owain Cyfeiliog in 1166.",
         "Y domen gastell ar fferm Tyncelyn ym Mhennant Isaf, rhwng Pen-y-bont-fawr a Llanrhaeadr-ym-Mochnant, yng nghwmwd Mochnant Uwch Rhaeadr a syrthiodd i Owain Cyfeiliog yn 1166.")

_PHOTO_3 = {"tyn-y-celyn-castle-mound": ("Village scene, Penybontfawr - geograph.org.uk - 771096.jpg",
                                      "Pen-y-bont-fawr, the village of Lower Pennant, about a mile and a half south-west of the mound",
                                      "Pen-y-bont-fawr, pentref Pennant Isaf, tua milltir a hanner i’r de-orllewin o’r domen",
                                      "andy dolman, CC BY-SA 2.0")}


# ---------- twyn-tudur ----------
# Twyn Tudur, the motte beside St Tudur's church, Mynyddislwyn, in upland Gwynllŵg (Cadw MM035 "Twyn Tudor",
# RecordNumber 2972; community of Ynysddu, Caerphilly). New place "twyn-tudur"; no place, LONG, GROW or ADD entry
# before (grep of src/*.py found the name only in bk_temples_stars.py, as an Ordnance Survey name). New sources,
# prefix cb39-, each opened and read on 1 January 2027.
# Older keys reused for what their notes say: cf-gwyn-lloyd-v2, cf-gwyn-dwb-morgan, cf-gwyn-cadw-machen,
# cb18-brut-1236, cb34-cadw-illtyd, cb39-cadw-twyncastell, cb39-ggat-twyncastell (the Twyn Castell fragment in this same file),
# pi-isl-dwb, g48-bbc-cymru-islwyn.
# Left out: the folk tales of the mound printed in modern guidebooks (Roman soldiers, a buried saint, treasure),
# which I could read only as search snippets; Phillips, Earthwork Castles of Gwent and Ergyng (2006) and the RCAHMW
# Glamorgan inventory, both lending-only; the commote name for Mynyddislwyn (no source opened names it); Cadw's
# wording of the church dedication (the site never uses that word).

_LEWIS_ENG = ("Samuel Lewis (London, 1848); British History Online", "Samuel Lewis (Llundain, 1848); British History Online")
_LBS = ("S. Baring-Gould and John Fisher, vol. IV (London: Honourable Society of Cymmrodorion, 1913); Internet Archive",
        "S. Baring-Gould a John Fisher, cyf. IV (Llundain: Anrhydeddus Gymdeithas y Cymmrodorion, 1913); Internet Archive")
_COXE = ("William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive",
         "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive")

_s("cb39-cadw-twyntudur", "Cadw", "Cadw", "Twyn Tudor: scheduled monument MM035, full report", *_CADW,
   "Reference MM035, ‘Twyn Tudor’; designated 2 November 1933; Caerphilly, community of Ynysddu; easting 319335, "
   "northing 193814; Defence, motte, medieval. The remains of a motte, a military stronghold built during the medieval "
   "period. It stands on level ground high on the western flank of Mynyddislwyn with expansive views to the west, close "
   "to the south of St Tudur’s church, a late medieval building with presumed pre-conquest origins. A large and "
   "steep-sided mound, 12m high, with a slightly dished summit 14m in diameter; a shallow ditch 5m wide and 1.5m deep "
   "surrounds the south, north and east sides, becoming 0.6m deep on the north; no ditch is discernible on the west and "
   "no bailey is evident. Other than a folk tradition of a burial mound it is undocumented. It lay deep within the "
   "upland portion of the former Welsh kingdom of Gwynllwg, annexed by the Clares in the mid-13th century. The "
   "relationship of upland motte and early church is very similar to that at nearby St Illtyd, Llanhilleth (MM141). Of "
   "national importance for its potential to enhance knowledge of medieval defensive architecture and settlement; with "
   "the adjacent church it forms an important element in the medieval landscape and shares group value with a series "
   "of other upland mottes in the former Welsh territories of Gwynllwg and Senghenydd.",
   "Cyfeirnod MM035, ‘Twyn Tudor’; dynodwyd 2 Tachwedd 1933; Caerffili, cymuned Ynys-ddu; dwyreiniad 319335, gogleddiad "
   "193814; Amddiffyn, mwnt, canoloesol. Olion mwnt, cadarnle milwrol a godwyd yn yr oesoedd canol. Saif ar dir gwastad "
   "yn uchel ar ochr orllewinol Mynyddislwyn, â golygfeydd eang tua’r gorllewin, yn agos i’r de o eglwys Sant Tudur, "
   "adeilad o ddiwedd yr oesoedd canol y tybir ei fod yn hŷn na’r goncwest o ran ei wreiddiau. Twmpath mawr serth, 12m "
   "o uchder, â chopa ychydig yn bantiog 14m ar draws; ffos fas 5m o led ac 1.5m o ddyfnder ar yr ochrau deheuol, "
   "gogleddol a dwyreiniol, yn 0.6m o ddyfnder ar y gogledd; dim ffos i’w gweld ar y gorllewin a dim beili. Ac eithrio "
   "traddodiad gwerin am dwmpath claddu, nid oes cofnod ohono. Safai’n ddwfn yn rhan fynyddig hen deyrnas Gymreig "
   "Gwynllŵg, a gyfeddiannwyd gan y Clariaid yng nghanol y 13g. Mae’r berthynas rhwng mwnt ucheldir ac eglwys gynnar yn "
   "debyg iawn i’r hyn a geir yn Sant Illtud, Llanhiledd (MM141). O bwysigrwydd cenedlaethol; gyda’r eglwys gyfagos mae’n "
   "elfen bwysig yn y dirwedd ganoloesol ac mae iddo werth grŵp gyda chyfres o fwntiau ucheldir eraill yn hen diroedd "
   "Cymreig Gwynllŵg a Senghennydd.",
   _SAM + "2972")

_s("cb39-cadw-tudur-church", "Cadw listed building 1882", "Adeilad rhestredig Cadw 1882",
   "Church of St Tudor, Mynyddislwyn: listed building 1882, full report", *_CADW,
   "Grade II*, designated 25 May 1962; on the crest of Mynyddislwyn, surrounded by a walled churchyard; community of "
   "Ynysddu. Twyn Tudor medieval motte is adjacent to the south. The church is first mentioned about 1102, but all "
   "surviving masonry appears later; the north arcade suggests a later medieval enlargement of the nave. Severely "
   "damaged by fire in 1800, restored and reopened in 1820; further restored in 1906–7, the date of the barrel roof. The "
   "churchyard was cleared in the 19th century, as revealed by older yews standing on mounds. Before separate parishes "
   "were created in the later 19th century, Mynyddislwyn parish church served a large community of rural farmsteads and "
   "early industrial development in the valleys. Nave windows have a fine set of early 19th-century iron-framed glazing; "
   "stained glass in the east windows, chancel and a south window by John Petts, late 20th century. Listed as an "
   "important historic parish church of south-east Wales in a commanding position, with a medieval nave arcade and a "
   "rare set of early 19th-century iron-framed windows. Sources include Bradney, A History of Monmouthshire, vol. V, and "
   "the Mynyddislwyn Tithe Map of 1846.",
   "Gradd II*, dynodwyd 25 Mai 1962; ar grib Mynyddislwyn, â mynwent furiog o’i chwmpas; cymuned Ynys-ddu. Mae mwnt "
   "canoloesol Twyn Tudur gerllaw i’r de. Sonnir am yr eglwys gyntaf tua 1102, ond mae’r holl waith maen sydd wedi goroesi "
   "yn ddiweddarach; mae’r arcêd ogleddol yn awgrymu ehangu corff yr eglwys yn niwedd yr oesoedd canol. Difrodwyd yn ddrwg "
   "gan dân yn 1800, fe’i hadferwyd a’i hailagor yn 1820; adferwyd eto yn 1906–7, dyddiad y to casgen. Cliriwyd y fynwent "
   "yn y 19g, fel y dengys yr hen ywennod sy’n sefyll ar dwmpathau. Cyn creu plwyfi ar wahân yn niwedd y 19g, gwasanaethai "
   "eglwys blwyf Mynyddislwyn gymuned fawr o ffermydd gwledig a diwydiant cynnar yn y cymoedd. Mae gan ffenestri corff yr "
   "eglwys set gain o wydro mewn fframiau haearn o ddechrau’r 19g; gwydr lliw yn ffenestri’r dwyrain, y gangell ac un "
   "ffenestr ddeheuol gan John Petts, diwedd yr 20g. Rhestrwyd fel eglwys blwyf hanesyddol bwysig yn ne-ddwyrain Cymru "
   "mewn safle awdurdodol, ag arcêd ganoloesol a set brin o ffenestri haearn o ddechrau’r 19g.",
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=1882")

_s("cb39-lewis-mynyddislwyn", "Lewis, Topographical Dictionary of England", "Lewis, Topographical Dictionary of England",
   "A Topographical Dictionary of England, ‘Mynyddyslwyn (St. Tyder)’ and ‘Mynyddmaen’, pp. 362–363", *_LEWIS_ENG,
   "‘MYNYDDYSLWYN (St. Tyder), a parish, in the union of Newport, Lower division of the hundred of Wentlloog, county of "
   "Monmouth, 8 miles (S. W.) from Pont-y-Pool, and 9¼ (N. W. by W.) from Newport; containing, with the hamlets of "
   "Clawrplwyf, Mynyddmaen, and Penmaen, 5385 inhabitants’; 13,983 acres, of which 2001 common or waste; the lower "
   "grounds watered by the Sirhowy and Ebbw; iron-works of considerable extent, extensive coal mines, and quarries of "
   "sandstone raised ‘for the construction of docks or for heavy masonry’, carried by canal and tramroads to Newport; a "
   "perpetual curacy in the gift of the Bishop of Llandaff, net income £150; tithes commuted for £580; ‘The church is a "
   "spacious and handsome structure, with a tower, and contains 1000 sittings’; a separate incumbency at Penmaen; places "
   "of worship for Baptists, Independents, Welsh Methodists and Wesleyans; ‘Some vestiges remain of a religious house; "
   "and near the church is a large tumulus on an eminence, supposed to have been a signal station.’",
   "‘MYNYDDYSLWYN (St. Tyder)’, plwyf yn undeb Casnewydd, rhaniad isaf hwndrwd Gwynllŵg, sir Fynwy, 8 milltir i’r "
   "de-orllewin o Bont-y-pŵl a 9¼ i’r gogledd-orllewin o Gasnewydd; gyda phentrefannau Clawrplwyf, Mynyddmaen a Phenmaen, "
   "5385 o drigolion; 13,983 erw, 2001 ohonynt yn dir comin neu ddiffaith; afonydd Sirhywi ac Ebwy yn dyfrhau’r tir isaf; "
   "gweithfeydd haearn mawr, pyllau glo helaeth a chwareli tywodfaen ar gyfer codi dociau a gwaith maen trwm, a gludid ar "
   "gamlas a thramffyrdd i Gasnewydd; curadiaeth barhaol yn rhodd Esgob Llandaf, incwm net £150; degwm wedi’i gymudo am "
   "£580; ‘The church is a spacious and handsome structure, with a tower, and contains 1000 sittings’; bywoliaeth ar wahân "
   "ym Mhenmaen; addoldai i’r Bedyddwyr, yr Annibynwyr, y Methodistiaid Cymreig a’r Wesleaid; ‘Some vestiges remain of a "
   "religious house; and near the church is a large tumulus on an eminence, supposed to have been a signal station.’",
   "https://www.british-history.ac.uk/topographical-dict/england/pp362-363")

_s("cb39-lbs-tudur", "Baring-Gould and Fisher, Lives of the British Saints", "Baring-Gould a Fisher, Lives of the British Saints",
   "The Lives of the British Saints, vol. IV, ‘S. Tudur, Confessor’, pp. 269–271", *_LBS,
   "p. 270: ‘The church of Mynydd Islwyn, in Monmouthshire, is sometimes assumed to be dedicated to him’ [Tudur of "
   "Darowen], but the parish ‘was formerly sometimes called “Plwyf Tudur ab Hywel” (e.g., Peniarth MS. 147, circa "
   "1566)’; ‘Browne Willis gives the parish feast on October 7’ (Browne Willis, Llandaff, 1719, and Parochiale "
   "Anglicanum, 1733). Tudur of Darowen, son of Hawystl Gloff, is kept on 14 or 15 October.",
   "t. 270: tybir weithiau fod eglwys Mynydd Islwyn, sir Fynwy, wedi’i chysegru iddo [Tudur Darowen], ond gelwid y plwyf "
   "gynt weithiau yn ‘Plwyf Tudur ab Hywel’ (e.e. Llawysgrif Peniarth 147, tua 1566); mae Browne Willis yn rhoi gŵyl y "
   "plwyf ar 7 Hydref (Browne Willis, Llandaff, 1719, a Parochiale Anglicanum, 1733). Cedwir Tudur Darowen, mab Hawystl "
   "Gloff, ar 14 neu 15 Hydref.",
   _AO + "livesofbritishsa04bariuoft")

_s("cb39-coxe-mynyddislwyn", "Coxe, Historical Tour in Monmouthshire", "Coxe, Historical Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, p. 257", *_COXE,
   "‘At Newbridge, so called from a bridge which crosses the Ebwy, large quantities of coal are brought down a rail road, "
   "from the mines of Mynydd Yslwyn, and conveyed by the canal to Newport. Between Newbridge and Risca, numerous houses, "
   "mills, forges, and hamlets, are scattered on the side of the canal, and on the banks of the Ebwy, and the whole valley "
   "becomes a scene of bustle and activity.’",
   "Yn Nhrecelyn, a enwyd ar ôl pont dros Ebwy, deuai llawer iawn o lo i lawr rheilffordd o byllau Mynydd Islwyn, a’i "
   "gludo ar y gamlas i Gasnewydd; rhwng Trecelyn a Rhisga roedd llawer o dai, melinau, gefeiliau a phentrefannau ar lan y "
   "gamlas ac ar lannau Ebwy, ac roedd yr holl gwm yn llawn prysurdeb.",
   _AO + "historicaltourin00coxe")

_s("cb39-cadw-twmbarlwm-tudur", "Cadw", "Cadw", "Twm-Barlwm Mound and Bailey Castle: scheduled monument MM044, full report", *_CADW,
   "Reference MM044; Caerphilly, community of Risca; an Iron Age hillfort with a medieval, probably Norman, motte at the "
   "east end, on a conical hill at the west end of Mynydd Henllys, with panoramic views in all directions; the ramparts "
   "enclose roughly 9 acres; the motte, built over the line of the Iron Age ramparts, is steep-sided, 7m high, with a "
   "flat summit 17m in diameter and a rock-cut ditch on the west, shown by excavation in 2022 to have been V-shaped and "
   "about 6m deep; ‘likely to date from the early post-conquest period although its original function is unknown’.",
   "Cyfeirnod MM044; Caerffili, cymuned Rhisga; bryngaer o Oes yr Haearn â mwnt canoloesol, Normanaidd mae’n debyg, ar y pen "
   "dwyreiniol, ar fryn conigol ym mhen gorllewinol Mynydd Henllys, â golygfeydd i bob cyfeiriad; mae’r rhagfuriau’n cau "
   "tua 9 erw; mae’r mwnt, a godwyd dros linell y rhagfuriau, yn serth, 7m o uchder, â chopa gwastad 17m ar draws a ffos "
   "wedi’i thorri yn y graig ar y gorllewin, a oedd, fel y dangosodd cloddio yn 2022, ar ffurf V a thua 6m o ddyfnder; "
   "mae’n debyg ei fod o’r cyfnod cynnar wedi’r goncwest, er nad yw ei ddiben gwreiddiol yn hysbys.",
   _SAM + "2349")

LONG["twyn-tudur"] = _page([
    ("Twyn Tudur is the castle mound of Mynyddislwyn, the mountain parish between the Sirhowy and the Ebbw in the hills north-west of Newport. It stands on level ground high on the western flank of the mountain, just south of the parish church of St Tudur, with wide views to the west, and it is a large, steep-sided mound 12 metres high with a slightly dished top 14 metres across. It lay deep in the hill country of Gwynllŵg, the cantref between the Rhymney and the Usk, the land of the Welsh lords of Caerleon and Machen. Cadw scheduled it as a monument on 2 November 1933 and counts it of national importance.[[cite:cb39-cadw-twyntudur,cf-gwyn-lloyd-v2]] Mound and church have stood side by side since the Middle Ages, and the parish round them, once a land of scattered farms, became a parish of coal and iron.",
     "Twyn Tudur yw tomen gastell Mynyddislwyn, y plwyf mynyddig rhwng Sirhywi ac Ebwy yn y bryniau i’r gogledd-orllewin o Gasnewydd. Saif ar dir gwastad yn uchel ar ochr orllewinol y mynydd, ychydig i’r de o eglwys blwyf Sant Tudur, â golygfeydd eang tua’r gorllewin, ac mae’n dwmpath mawr serth 12 metr o uchder â chopa ychydig yn bantiog 14 metr ar draws. Safai’n ddwfn ym mryndir Gwynllŵg, y cantref rhwng Rhymni ac Wysg, tir arglwyddi Cymreig Caerllion a Machen. Cofrestrodd Cadw ef yn heneb ar 2 Tachwedd 1933 ac mae’n ei gyfrif o bwysigrwydd cenedlaethol.[[cite:cb39-cadw-twyntudur,cf-gwyn-lloyd-v2]] Mae’r domen a’r eglwys wedi sefyll ochr yn ochr er yr oesoedd canol, a daeth y plwyf o’u cwmpas, a fu unwaith yn wlad o ffermydd gwasgaredig, yn blwyf glo a haearn."),
    ("|| Stands | On the western flank of Mynyddislwyn, just south of St Tudur’s church, in Caerphilly county borough[[cite:cb39-cadw-twyntudur]]",
     "|| Saif | Ar ochr orllewinol Mynyddislwyn, ychydig i’r de o eglwys Sant Tudur, ym mwrdeistref sirol Caerffili[[cite:cb39-cadw-twyntudur]]"),
    ("|| Kind | A motte, an earth castle mound, with no bailey[[cite:cb39-cadw-twyntudur]]",
     "|| Math | Mwnt, tomen gastell o bridd, heb feili[[cite:cb39-cadw-twyntudur]]"),
    ("|| Size | 12 metres high, with a top 14 metres across[[cite:cb39-cadw-twyntudur]]",
     "|| Maint | 12 metr o uchder, â chopa 14 metr ar draws[[cite:cb39-cadw-twyntudur]]"),
    ("|| Lords | The Welsh lords of Gwynllŵg, Caerleon and Machen, until the Clares took the uplands in the 1200s[[cite:cb39-cadw-twyntudur,cf-gwyn-dwb-morgan]]",
     "|| Arglwyddi | Arglwyddi Cymreig Gwynllŵg, Caerllion a Machen, hyd nes i’r Clariaid gymryd yr ucheldir yn y 1200au[[cite:cb39-cadw-twyntudur,cf-gwyn-dwb-morgan]]"),
    ("|| Protected | A scheduled monument (Cadw MM035), since 1933[[cite:cb39-cadw-twyntudur]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw MM035), er 1933[[cite:cb39-cadw-twyntudur]]"),
    ("## The Mound on the Mountain",
     "## Y Domen ar y Mynydd"),
    ("Cadw describes a motte, a military stronghold of the Middle Ages, raised as a great cone of earth. A shallow ditch 5 metres wide and 1.5 metres deep runs round its south, north and east sides, growing shallower to the north, where it is 0.6 metres deep. On the west, where the ground falls away towards the Sirhowy valley, no ditch can be seen, and there is no trace of a bailey, the yard that many castle mounds had beside them.[[cite:cb39-cadw-twyntudur]] The mound stood alone on the hill beside the church, with the wide views to the west that Cadw records. The parish has kept a tradition that it was a burial mound, and in 1848 Samuel Lewis wrote that near the church was ‘a large tumulus on an eminence, supposed to have been a signal station’.[[cite:cb39-cadw-twyntudur,cb39-lewis-mynyddislwyn]]",
     "Mae Cadw yn disgrifio mwnt, cadarnle milwrol o’r oesoedd canol, a godwyd yn gôn mawr o bridd. Mae ffos fas 5 metr o led ac 1.5 metr o ddyfnder yn rhedeg o gwmpas ei ochrau deheuol, gogleddol a dwyreiniol, gan fynd yn fasach tua’r gogledd, lle mae’n 0.6 metr o ddyfnder. Ar y gorllewin, lle mae’r tir yn disgyn tua chwm Sirhywi, ni welir ffos, ac nid oes ôl beili, yr iard a oedd gan lawer o domenni castell wrth eu hymyl.[[cite:cb39-cadw-twyntudur]] Safai’r domen ar ei phen ei hun ar y bryn wrth yr eglwys, â’r golygfeydd eang tua’r gorllewin a gofnodir gan Cadw. Mae’r plwyf wedi cadw traddodiad mai twmpath claddu ydoedd, ac yn 1848 ysgrifennodd Samuel Lewis fod ger yr eglwys ‘a large tumulus on an eminence, supposed to have been a signal station’, twmpath mawr ar godiad tir, y tybid ei fod yn orsaf arwyddion.[[cite:cb39-cadw-twyntudur,cb39-lewis-mynyddislwyn]]"),
    ("No charter or chronicle names the mound, and Cadw’s record names no builder and gives no year for it. What the record does give is its place: it stood deep within the upland part of the old Welsh kingdom of Gwynllŵg, which the Clare earls annexed in the middle of the thirteenth century. Cadw joins it in one group with the other castle mounds of the uplands of Gwynllŵg and of Senghenydd to the west, the former Welsh lands on either side of the Rhymney, and it finds the pairing of a mound with an early church very like that at St Illtyd’s, Llanhilleth, a few miles to the north, high above the Ebbw.[[cite:cb39-cadw-twyntudur,cb34-cadw-illtyd]] So the way to read Twyn Tudur is through the story of the Welsh lords who held these hills.",
     "Nid oes siarter na chronicl yn enwi’r domen, ac nid yw cofnod Cadw yn enwi ei chodwr nac yn rhoi blwyddyn iddi. Yr hyn a rydd y cofnod yw ei lle: safai’n ddwfn yn rhan fynyddig hen deyrnas Gymreig Gwynllŵg, a gyfeddiannwyd gan ieirll Clare yng nghanol y drydedd ganrif ar ddeg. Mae Cadw yn ei gosod mewn un grŵp gyda thomenni castell eraill ucheldir Gwynllŵg a Senghennydd i’r gorllewin, yr hen diroedd Cymreig ar ddwy ochr Rhymni, ac mae’n gweld bod paru tomen ag eglwys gynnar yn debyg iawn i’r hyn a geir yn Sant Illtud, Llanhiledd, ychydig filltiroedd i’r gogledd, yn uchel uwchben Ebwy.[[cite:cb39-cadw-twyntudur,cb34-cadw-illtyd]] Felly drwy stori’r arglwyddi Cymreig a ddaliai’r bryniau hyn y mae darllen Twyn Tudur."),
    ("## The Church of Tudur",
     "## Eglwys Tudur"),
    ("The church beside the mound is first mentioned about 1102, and Cadw takes its beginnings to be older than the Norman coming, though the stone that stands today is later: a long north aisle and arcade added when the nave was enlarged late in the Middle Ages, and a west tower of three storeys. Fire badly damaged the church in 1800, and it was restored and reopened in 1820; its iron-framed windows, with their glazing of the early nineteenth century, are a rare set today. It was restored again in 1906–7, and John Petts made stained glass for it late in the twentieth century. Cadw listed it at Grade II* on 25 May 1962 as an important historic parish church of south-east Wales in a commanding position.[[cite:cb39-cadw-tudur-church,cb39-cadw-twyntudur]]",
     "Sonnir am yr eglwys wrth y domen gyntaf tua 1102, ac mae Cadw yn tybio bod ei dechreuad yn hŷn na dyfodiad y Normaniaid, er bod y maen sy’n sefyll heddiw yn ddiweddarach: eil ogleddol hir ac arcêd a ychwanegwyd pan ehangwyd corff yr eglwys yn niwedd yr oesoedd canol, a thŵr gorllewinol tri llawr. Difrododd tân yr eglwys yn ddrwg yn 1800, ac fe’i hadferwyd a’i hailagor yn 1820; mae ei ffenestri mewn fframiau haearn, â’u gwydro o ddechrau’r bedwaredd ganrif ar bymtheg, yn set brin heddiw. Fe’i hadferwyd eto yn 1906–7, a gwnaeth John Petts wydr lliw iddi yn niwedd yr ugeinfed ganrif. Rhestrodd Cadw hi yn Radd II* ar 25 Mai 1962 fel eglwys blwyf hanesyddol bwysig yn ne-ddwyrain Cymru mewn safle awdurdodol.[[cite:cb39-cadw-tudur-church,cb39-cadw-twyntudur]]"),
    ("The mound takes its name from the church and its Tudur. Lewis gave the church as St Tyder, and Cadw calls it St Tudur’s. Sabine Baring-Gould and John Fisher, in their Lives of the British Saints of 1913, set down an older name for the parish from a Welsh manuscript, Peniarth MS 147, written about 1566: ‘Plwyf Tudur ab Hywel’, the parish of Tudur son of Hywel. They noted too that Browne Willis, writing in 1719 and 1733, gave the parish feast as 7 October, a day of its own, a week before the feast of Tudur of Darowen in Cyfeiliog.[[cite:cb39-lewis-mynyddislwyn,cb39-cadw-twyntudur,cb39-lbs-tudur]] So the name of a Welsh Tudur has stayed on the mountain for more than four centuries of record, on the church, the parish and the castle mound alike.",
     "Mae’r domen yn cymryd ei henw o’r eglwys a’i Thudur. Rhoddodd Lewis yr eglwys fel St Tyder, ac mae Cadw yn ei galw’n eglwys Sant Tudur. Cofnododd Sabine Baring-Gould a John Fisher, yn eu Lives of the British Saints yn 1913, enw hŷn ar y plwyf o lawysgrif Gymraeg, Peniarth 147, a ysgrifennwyd tua 1566: ‘Plwyf Tudur ab Hywel’. Nodasant hefyd fod Browne Willis, yn ysgrifennu yn 1719 a 1733, yn rhoi gŵyl y plwyf ar 7 Hydref, diwrnod iddo’i hun, wythnos cyn gŵyl Tudur Darowen yng Nghyfeiliog.[[cite:cb39-lewis-mynyddislwyn,cb39-cadw-twyntudur,cb39-lbs-tudur]] Felly mae enw Tudur Cymreig wedi aros ar y mynydd dros fwy na phedair canrif o gofnodion, ar yr eglwys, y plwyf a’r domen gastell fel ei gilydd."),
    ("## Gwynllŵg and the Lords of Caerleon",
     "## Gwynllŵg ac Arglwyddi Caerllion"),
    ("Gwynllŵg stretched from the Rhymney to the Usk. In the eleventh century it was held by Caradog ap Gruffudd, who in 1072 defeated and slew Maredudd ab Owain of Deheubarth in a battle on the banks of the Rhymney. After the Normans came, the cantref was joined to the lordship of Glamorgan, and its chief castle was raised on the Usk below the church of Gwynllyw: the Welsh called it Y Castell Newydd ar Wysg, and the English, from the settlement at its foot, New Port.[[cite:cf-gwyn-lloyd-v2]] The castle held the coast and the marsh. The hills behind, where Twyn Tudur stands, were the country of Caradog’s descendants, and Lloyd and the Dictionary of Welsh Biography follow that family through two centuries of rule in Gwynllŵg and Caerleon.",
     "Ymestynnai Gwynllŵg o Rymni i Wysg. Yn yr unfed ganrif ar ddeg fe’i daliwyd gan Garadog ap Gruffudd, a orchfygodd ac a laddodd Faredudd ab Owain o Ddeheubarth yn 1072 mewn brwydr ar lan Rhymni. Wedi dyfodiad y Normaniaid, unwyd y cantref ag arglwyddiaeth Morgannwg, a chodwyd ei brif gastell ar Wysg islaw eglwys Gwynllyw: ei alw a wnâi’r Cymry yn Y Castell Newydd ar Wysg, a’r Saeson, o’r anheddiad wrth ei droed, New Port.[[cite:cf-gwyn-lloyd-v2]] Daliai’r castell yr arfordir a’r morfa. Y bryniau y tu ôl, lle saif Twyn Tudur, oedd gwlad disgynyddion Caradog, ac mae Lloyd a’r Bywgraffiadur yn dilyn y teulu hwnnw drwy ddwy ganrif o lywodraeth yng Ngwynllŵg a Chaerllion."),
    ("By 1140 Caradog’s son Owain was in Gwynllŵg. Owain’s son Morgan ab Owain seized the castle of Usk in the troubles of Stephen’s reign and made himself lord of Caerleon, and in 1154 Henry II recognised him as lord there. When Morgan was slain in 1158, with his chief bard Gwrgant ap Rhys, his brother Iorwerth ab Owain followed him. Henry took Caerleon from Iorwerth in 1171, but on 21 July 1173 Iorwerth won back its keep, and through the good offices of the Lord Rhys he was restored to Caerleon after the council at Gloucester in 1175.[[cite:cf-gwyn-dwb-morgan,cf-gwyn-lloyd-v2]] His son Hywel ab Iorwerth, lord of Caerleon, was one of six men who kept the castles of Glamorgan and Gwynllŵg for the king in 1184–5.",
     "Erbyn 1140 roedd Owain fab Caradog yng Ngwynllŵg. Cipiodd mab Owain, Morgan ab Owain, gastell Brynbuga yn helyntion teyrnasiad Steffan a’i wneud ei hun yn arglwydd Caerllion, ac yn 1154 cydnabu Harri II ef yn arglwydd yno. Pan laddwyd Morgan yn 1158, gyda’i brif fardd Gwrgant ap Rhys, dilynwyd ef gan ei frawd Iorwerth ab Owain. Cymerodd Harri Gaerllion oddi ar Iorwerth yn 1171, ond ar 21 Gorffennaf 1173 adenillodd Iorwerth ei gorthwr, a thrwy gymorth yr Arglwydd Rhys adferwyd ef i Gaerllion wedi’r cyngor yng Nghaerloyw yn 1175.[[cite:cf-gwyn-dwb-morgan,cf-gwyn-lloyd-v2]] Roedd ei fab Hywel ab Iorwerth, arglwydd Caerllion, yn un o chwech a gadwai gestyll Morgannwg a Gwynllŵg i’r brenin yn 1184–5."),
    ("Hywel’s gift to the hills of Mynyddislwyn was a monastery. In 1179 he founded the abbey of Caerleon, or Llantarnam, at Nant Teyrnon, a colony of white monks from Strata Florida, and through it, as Lloyd wrote, the monks gained ‘a footing in the highland pastures of Gwynllwg and Miskin, around Mynydd Islwyn and Aberdare’.[[cite:cf-gwyn-lloyd-v2]] So the monks of a Welsh lord’s abbey had their pastures on this mountain. When Samuel Lewis described the parish in 1848 he noted that ‘some vestiges remain of a religious house’ there, in the same breath as the tumulus by the church.[[cite:cb39-lewis-mynyddislwyn]] The church, the mound and the monks’ pastures were all part of one Welsh lordship in the hills, held from Caerleon and from Machen.",
     "Rhodd Hywel i fryniau Mynyddislwyn oedd mynachlog. Yn 1179 sefydlodd abaty Caerllion, neu Lantarnam, yn Nant Teyrnon, yn wladfa o fynaich gwyn o Ystrad Fflur, a thrwyddo, fel yr ysgrifennodd Lloyd, cafodd y mynaich droedle ‘in the highland pastures of Gwynllwg and Miskin, around Mynydd Islwyn and Aberdare’, ym mhorfeydd uchel Gwynllŵg a Meisgyn o amgylch Mynydd Islwyn ac Aberdâr.[[cite:cf-gwyn-lloyd-v2]] Felly roedd porfeydd mynaich abaty arglwydd Cymreig ar y mynydd hwn. Pan ddisgrifiodd Samuel Lewis y plwyf yn 1848 nododd fod ‘some vestiges remain of a religious house’ yno, rhai olion tŷ crefydd, yn yr un anadl â’r twmpath wrth yr eglwys.[[cite:cb39-lewis-mynyddislwyn]] Roedd yr eglwys, y domen a phorfeydd y mynaich oll yn rhan o un arglwyddiaeth Gymreig yn y bryniau, a ddelid o Gaerllion ac o Fachen."),
    ("## Morgan ap Hywel and Maredudd ap Gruffudd",
     "## Morgan ap Hywel a Maredudd ap Gruffudd"),
    ("Hywel’s son Morgan ap Hywel followed him about 1210 and witnessed a Bassaleg charter of 1214–16 as ‘Morgan de Karlion’. An ally of Llywelyn ab Iorwerth, he was attacked by the Earl Marshal in 1217 and lost his ancestral seat of Caerleon, and in 1220 he sued the earl for it in the king’s court. He kept his hold on Machen, his castle on the rocks above the Rhymney below Mynydd Machen. In 1236 Gilbert, earl of Pembroke, took Morgan’s castle at Machen by treachery, and when he had fortified it he gave it back, for fear of Llywelyn ab Iorwerth.[[cite:cf-gwyn-dwb-morgan,cf-gwyn-lloyd-v2,cb18-brut-1236,cf-gwyn-cadw-machen]] Morgan died a little before 15 March 1248, holding the commotes of Edelygion in Gwynllŵg and Llebenydd in Gwent.",
     "Dilynodd mab Hywel, Morgan ap Hywel, ef tua 1210 a thystio i siarter Basaleg 1214–16 fel ‘Morgan de Karlion’. Yn gynghreiriad i Lywelyn ab Iorwerth, ymosododd y Marsial arno yn 1217 a chollodd ei sedd hynafol, Caerllion, ac yn 1220 erlynodd yr iarll amdani yn llys y brenin. Cadwodd ei afael ar Fachen, ei gastell ar y creigiau uwchben Rhymni islaw Mynydd Machen. Yn 1236 cafodd Gilbert, iarll Penfro, gastell Morgan ym Machen drwy dwyll, ac wedi ei gadarnhau fe’i rhoddodd yn ôl, rhag ofn Llywelyn ab Iorwerth.[[cite:cf-gwyn-dwb-morgan,cf-gwyn-lloyd-v2,cb18-brut-1236,cf-gwyn-cadw-machen]] Bu farw Morgan ychydig cyn 15 Mawrth 1248, yn dal cymydau Edelygion yng Ngwynllŵg a Llebenydd yng Ngwent."),
    ("His heir at Machen was his grandson Maredudd ap Gruffudd, the son of his daughter Gwerful, who held the commote of Edelygion of the Earl of Gloucester at ‘Machhein’ and died in 1270.[[cite:cf-gwyn-dwb-morgan,cf-gwyn-lloyd-v2]] His castle of Machen above the Rhymney bears the name Castell Meredydd, after Maredudd Gethin, who by tradition built it before 1201, and Cadw counts it, with the possible exception of Castell Arnallt, the only documented Welsh stone castle in Gwent whose remains can be identified.[[cite:cf-gwyn-cadw-machen]] After Maredudd the lordship passed with the Clare lands, and in the end to Elizabeth, sister of the Gilbert de Clare who fell in 1314.[[cite:cf-gwyn-dwb-morgan]] Maredudd already held his commote of the Clare earl of Gloucester, and that is the annexation of upland Gwynllŵg in the middle of the thirteenth century of which Cadw speaks; Twyn Tudur, in the hills north of Machen, passed with those uplands into the hands of the Clares, still standing beside its church.[[cite:cf-gwyn-lloyd-v2,cb39-cadw-twyntudur]]",
     "Ei etifedd ym Machen oedd ei ŵyr Maredudd ap Gruffudd, mab ei ferch Gwerful, a ddaliai gwmwd Edelygion gan Iarll Caerloyw ym ‘Machhein’ ac a fu farw yn 1270.[[cite:cf-gwyn-dwb-morgan,cf-gwyn-lloyd-v2]] Mae ei gastell ym Machen uwchben Rhymni yn dwyn yr enw Castell Meredydd, ar ôl Maredudd Gethin, a’i cododd yn ôl traddodiad cyn 1201, ac mae Cadw yn ei gyfrif, ac eithrio Castell Arnallt efallai, yr unig gastell carreg Cymreig cofnodedig yng Ngwent y gellir gweld ei olion.[[cite:cf-gwyn-cadw-machen]] Wedi Maredudd aeth yr arglwyddiaeth gyda thiroedd Clare, ac yn y diwedd i Elizabeth, chwaer y Gilbert de Clare a laddwyd yn 1314.[[cite:cf-gwyn-dwb-morgan]] Daliai Maredudd ei gwmwd eisoes gan iarll Clare, Iarll Caerloyw, a dyna gyfeddiannu Gwynllŵg fynyddig yng nghanol y drydedd ganrif ar ddeg y mae Cadw yn sôn amdano; aeth Twyn Tudur, yn y bryniau i’r gogledd o Fachen, gyda’r ucheldir hwnnw i ddwylo’r Clariaid, yn dal i sefyll wrth ei eglwys.[[cite:cf-gwyn-lloyd-v2,cb39-cadw-twyntudur]]"),
    ("## The Castle Mounds of the Hills",
     "## Tomenni Castell y Bryniau"),
    ("Twyn Tudur has neighbours of its own kind. On Twmbarlwm, the conical hill at the west end of Mynydd Henllys, a motte 7 metres high with a flat top 17 metres across was raised at the east end of an Iron Age hillfort, with a rock-cut ditch that excavation in 2022 showed to have been about 6 metres deep.[[cite:cb39-cadw-twmbarlwm-tudur]] At Llanhilleth, St Illtyd’s mound stands by its church high above the Ebbw, and Cadw names it a castle of the uplands of the former Welsh lands of Gwynllŵg and Senghenydd, like Twyn Tudur.[[cite:cb34-cadw-illtyd]] West of the Rhymney, at Gelligaer in Senghenydd, Twyn Castell rises in its ravine below the church of St Cattwg, on the hills of the Welsh rulers of Senghenydd, the house of Ifor Bach.[[cite:cb39-cadw-twyncastell,cb39-ggat-twyncastell]] Mound by mound, the castles of the hill country stand where the Welsh lords of Gwynllŵg and Senghenydd held their land.",
     "Mae gan Dwyn Tudur gymdogion o’r un math. Ar Dwmbarlwm, y bryn conigol ym mhen gorllewinol Mynydd Henllys, codwyd mwnt 7 metr o uchder â chopa gwastad 17 metr ar draws ym mhen dwyreiniol bryngaer o Oes yr Haearn, â ffos wedi’i thorri yn y graig a oedd, fel y dangosodd cloddio yn 2022, tua 6 metr o ddyfnder.[[cite:cb39-cadw-twmbarlwm-tudur]] Yn Llanhiledd mae tomen Sant Illtud yn sefyll wrth ei heglwys yn uchel uwchben Ebwy, ac mae Cadw yn ei henwi’n un o gestyll ucheldir hen diroedd Cymreig Gwynllŵg a Senghennydd, fel Twyn Tudur.[[cite:cb34-cadw-illtyd]] I’r gorllewin o Rymni, yng Ngelli-gaer yn Senghennydd, mae Twyn Castell yn codi yn ei geunant islaw eglwys Sant Cattwg, ar fryniau rheolwyr Cymreig Senghennydd, tylwyth Ifor Bach.[[cite:cb39-cadw-twyncastell,cb39-ggat-twyncastell]] Tomen wrth domen, saif cestyll y bryndir lle daliai arglwyddi Cymreig Gwynllŵg a Senghennydd eu tir."),
    ("## The Parish of Coal and Iron",
     "## Plwyf y Glo a’r Haearn"),
    ("The mountain parish round the mound changed out of all knowing after 1800. In 1801 William Coxe recorded large quantities of coal brought down a railroad ‘from the mines of Mynydd Yslwyn’ to Newbridge and carried by canal to Newport, with houses, mills, forges and hamlets along the Ebbw.[[cite:cb39-coxe-mynyddislwyn]] By 1848 Lewis counted 5,385 people in the parish, with its hamlets of Clawrplwyf, Mynyddmaen and Penmaen, on 13,983 acres watered by the Sirhowy and the Ebbw; there were ironworks, extensive coal mines and quarries of sandstone for docks, and chapels for Baptists, Independents, Welsh Methodists and Wesleyans. The church then held 1,000 sittings.[[cite:cb39-lewis-mynyddislwyn]] Until new parishes were made later in the century, the church by Twyn Tudur served the farms and the new industry of all the valleys below it.[[cite:cb39-cadw-tudur-church]]",
     "Newidiodd y plwyf mynyddig o gwmpas y domen y tu hwnt i adnabod wedi 1800. Yn 1801 cofnododd William Coxe lawer iawn o lo yn dod i lawr rheilffordd ‘from the mines of Mynydd Yslwyn’, o byllau Mynydd Islwyn, i Drecelyn a’i gludo ar y gamlas i Gasnewydd, gyda thai, melinau, gefeiliau a phentrefannau ar hyd Ebwy.[[cite:cb39-coxe-mynyddislwyn]] Erbyn 1848 cyfrifodd Lewis 5,385 o bobl yn y plwyf, gyda’i bentrefannau Clawrplwyf, Mynyddmaen a Phenmaen, ar 13,983 erw a ddyfrheid gan Sirhywi ac Ebwy; roedd yno weithfeydd haearn, pyllau glo helaeth a chwareli tywodfaen ar gyfer dociau, a chapeli i’r Bedyddwyr, yr Annibynwyr, y Methodistiaid Cymreig a’r Wesleaid. Daliai’r eglwys 1,000 o seddau bryd hynny.[[cite:cb39-lewis-mynyddislwyn]] Hyd nes y crëwyd plwyfi newydd yn ddiweddarach yn y ganrif, gwasanaethai’r eglwys wrth Dwyn Tudur ffermydd a diwydiant newydd yr holl gymoedd islaw.[[cite:cb39-cadw-tudur-church]]"),
    ("The parish gave Wales one of its great poets. William Thomas was born on 3 April 1832 at Tŷ’r Agent near Ynysddu, in the Sirhowy valley below the mountain, and he took the name of the mountain, Mynydd Islwyn, as his bardic name. As Islwyn he wrote the two long poems called Y Storm, on the pilgrimage of the soul and its victory over the storm of life, and he spent his whole life in his native district.[[cite:pi-isl-dwb,g48-bbc-cymru-islwyn]] So the name of the mountain of Twyn Tudur lives on in Welsh poetry as well as in the record of its castle.",
     "Rhoddodd y plwyf un o’i beirdd mawr i Gymru. Ganed William Thomas ar 3 Ebrill 1832 yn Nhŷ’r Agent ger Ynys-ddu, yng nghwm Sirhywi islaw’r mynydd, a chymerodd enw’r mynydd, Mynydd Islwyn, yn enw barddol. Fel Islwyn ysgrifennodd y ddwy gerdd hir a elwir Y Storm, ar bererindod yr enaid a’i fuddugoliaeth dros storm bywyd, a threuliodd ei oes gyfan yn ei fro enedigol.[[cite:pi-isl-dwb,g48-bbc-cymru-islwyn]] Felly mae enw mynydd Twyn Tudur yn byw ym marddoniaeth Gymraeg yn ogystal ag yng nghofnod ei gastell."),
    ("## Twyn Tudur Today",
     "## Twyn Tudur Heddiw"),
    ("Twyn Tudur still rises on the crest of Mynyddislwyn beside the walled churchyard of St Tudur, with the old yews of the churchyard standing on their own mounds nearby.[[cite:cb39-cadw-tudur-church]] Cadw counts the mound well preserved and of national importance, and expects it to hold evidence of when it was built, how it was made and what it was for; together, mound and church form one part of the wider medieval landscape of the hills.[[cite:cb39-cadw-twyntudur]] It belongs to the story of Gwynllŵg: of Caradog ap Gruffudd and his line, of Hywel ab Iorwerth’s monks in the mountain pastures, of Morgan ap Hywel holding Machen against the Marshals and of his grandson Maredudd ap Gruffudd, who held Machen after him. The mound on the mountain keeps the memory of the Welsh lordship of these hills.",
     "Mae Twyn Tudur yn dal i godi ar grib Mynyddislwyn wrth fynwent furiog Sant Tudur, a hen ywennod y fynwent yn sefyll ar eu twmpathau eu hunain gerllaw.[[cite:cb39-cadw-tudur-church]] Mae Cadw yn cyfrif y domen mewn cyflwr da ac o bwysigrwydd cenedlaethol, ac yn disgwyl iddi ddal tystiolaeth o bryd y’i codwyd, sut y’i gwnaed ac i beth y bu; gyda’i gilydd mae’r domen a’r eglwys yn un rhan o dirwedd ganoloesol ehangach y bryniau.[[cite:cb39-cadw-twyntudur]] Mae’n perthyn i stori Gwynllŵg: Caradog ap Gruffudd a’i linach, mynaich Hywel ab Iorwerth ym mhorfeydd y mynydd, Morgan ap Hywel yn dal Machen yn erbyn y Marsialiaid a’i ŵyr Maredudd ap Gruffudd, a ddaliodd Fachen ar ei ôl. Mae’r domen ar y mynydd yn cadw cof arglwyddiaeth Gymreig y bryniau hyn."),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-cantref-gwynllwg.html | Gwynllŵg",
     "-> place-cantref-gwynllwg.html | Gwynllŵg"),
    ("-> place-castell-machen.html | Castell Machen",
     "-> place-castell-machen.html | Castell Machen"),
    ("-> place-st-illtyds-motte.html | St Illtyd’s Motte",
     "-> place-st-illtyds-motte.html | Mwnt Sant Illtud"),
    ("-> place-twmbarlwm.html | Twmbarlwm",
     "-> place-twmbarlwm.html | Twmbarlwm"),
    ("-> place-llantarnam-abbey.html | Llantarnam Abbey",
     "-> place-llantarnam-abbey.html | Abaty Llantarnam"),
    ("-> person-morgan-ab-owain.html | Morgan ab Owain",
     "-> person-morgan-ab-owain.html | Morgan ab Owain"),
    ("-> person-islwyn.html | Islwyn",
     "-> person-islwyn.html | Islwyn"),
    ("-> town-newbridge.html | Newbridge",
     "-> town-newbridge.html | Trecelyn"),
])

_PLACE_4 = ("twyn-tudur", "Twyn Tudur", "Twyn Tudur", "medieval", 51.63729, -3.16707, "1066–1540", "castle", "",
         "The castle mound beside St Tudur’s church on Mynyddislwyn, in the hill country of Gwynllŵg held by the Welsh lords of Caerleon and Machen.",
         "Y domen gastell wrth eglwys Sant Tudur ar Fynyddislwyn, ym mryndir Gwynllŵg a ddaliwyd gan arglwyddi Cymreig Caerllion a Machen.")

_PHOTO_4 = {"twyn-tudur": ("Twyn Tudur, Mynyddislwyn (geograph 5171114).jpg",
                        "Twyn Tudur, the castle mound beside St Tudur’s church on Mynyddislwyn, in upland Gwynllŵg",
                        "Twyn Tudur, y domen gastell wrth eglwys Sant Tudur ar Fynyddislwyn, yng Ngwynllŵg fynyddig",
                        "M J Roscoe, CC BY-SA 2.0")}


PLACES = [_PLACE_1, _PLACE_2, _PLACE_3, _PLACE_4]

PHOTOS = {**_PHOTO_1, **_PHOTO_2, **_PHOTO_3, **_PHOTO_4}
