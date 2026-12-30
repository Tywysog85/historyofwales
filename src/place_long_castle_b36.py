"""Shorter castle pages (Ifan, 7 December 2026: one five-minute page for each "group C" castle). File b36:
Tomen Cefn Glaniwrch (new place "tomen-cefn-glaniwrch", the motte above the Iwrch in Mochnant Is Rhaeadr), Tomen Llanio
(new place "tomen-llanio", the motte by the Roman fort of Bremia in Pennardd, Ceredigion) and Tomen y Bala (new place
"tomen-y-bala", the motte of the princely court of Penllyn, won by Llywelyn ab Iorwerth in 1202). Same format as
src/place_long_castle_b35.py, written as (English, Cymraeg) pairs. None of the three had a place, LONG, GROW or ADD
entry before, so nothing old was taken out. New sources, prefix cb36-, each opened and read on 30 December 2026.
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




# ---------- tomen-cefn-glaniwrch ----------
# ---------- tomen-cefn-glaniwrch ----------
# ---------- Tomen Cefn Glaniwrch (fragment for src/place_long_castle_b36.py; uses the b35 helpers _s, _page, _AO,
# _SAM, _CADW). New place "tomen-cefn-glaniwrch". New sources, prefix cb36-, each opened and read on 30 December 2026:
# Cadw scheduled-monument full report DE123 (record 2946); Cadw listed-building full report 636 (St Dogfan's church,
# for its grid reference); Clwyd-Powys Archaeological Trust (now Heneb), Tanat Valley Historic Landscape
# Characterisation, areas 1004 (Trebrys), 1007 (Cefn-côch), 1008 (Allt Tair Ffynnon) and 1009 (Llanrhaeadr-ym-Mochnant);
# T. W. Hancock, 'Llanrhaiadr-yn-Mochnant: its Parochial History and Antiquities', Montgomeryshire Collections vol. 4
# (1871), pp. 201, 210-212 and 238-239. Older keys reused for what their notes say: cf-pfad-lloyd-1165,
# cf-pfad-lloyd-ch8, cf-pwen-lloyd-ch8, cf-pwen-guest, cf-pwen-dwb-owain, cf-pfad-lloyd-gruffudd,
# cf-pfad-dwb-gruffudd, cf-pfad-dwb-madog2, cf-pfad-lloyd-1269, cf-pfad-lewis-denb, ch2-brut-1165, g29-dwb-rhirid,
# b3c-wcd-hywelabieuaf, m12-lewis-llandrillo.
# Not found from the cloud: the Royal Commission's Denbighshire inventory (1914) is not on the Internet Archive, Coflein
# answers 403 and Archwilio 522, so the motte has no early printed description here; Hancock (1871) lists the farm of
# Cefnglaniwrch but not the mound. Left out: Hancock's 'Caer Degfan' Roman-station guess on the Iwrch (his own
# surmise); Hancock's wording that Iorwerth Goch was 'slain' in 1166 (Lloyd and the Red Book text: driven out).

_CPAT36 = ("Clwyd-Powys Archaeological Trust, Historic Landscape Characterisation (now held by Heneb)",
           "Ymddiriedolaeth Archaeolegol Clwyd-Powys, Nodweddu Tirwedd Hanesyddol (yng ngofal Heneb bellach)")
_CPAT36_URL = "https://heneb.org.uk/archive/cpat/projects/longer/histland/tanat/"
_MC36 = ("Thomas W. Hancock, Collections Historical and Archaeological relating to Montgomeryshire, vol. 4 (London: "
         "Powys-land Club, 1871); Internet Archive",
         "Thomas W. Hancock, Collections Historical and Archaeological relating to Montgomeryshire, cyf. 4 (Llundain: "
         "Clwb Powys-land, 1871); Internet Archive")

_s("cb36-cadw-glaniwrch", "Cadw", "Cadw", "Tomen Cefn Glaniwrch: scheduled monument DE123, full report", *_CADW,
   "Reference DE123, ‘Tomen Cefn Glaniwrch’; Powys, community of Llanrhaeadr-ym-Mochnant; easting 314875, northing "
   "325377; Defence, motte, medieval. The remains of a motte and ditch of the medieval period (c. 1066–1540 AD). A "
   "motte is a large conical or pyramidal mound of soil and/or stone, usually surrounded by a wet or dry ditch, and "
   "surmounted by a tower of timber or stone. Tomen Cefn Glaniwrch is a mutilated ditched mound, c. 34m in diameter "
   "and 3.9m high, with traces of the ditch only on the south-east. A possible earlier rectangular enclosure, or "
   "associated bailey, has been suggested from LiDAR evidence. Of national importance for its potential to enhance "
   "knowledge of medieval defensive practices; well preserved and an important relic of the medieval landscape; a "
   "strong probability of structural evidence and intact deposits.",
   "Cyfeirnod DE123, ‘Tomen Cefn Glaniwrch’; Powys, cymuned Llanrhaeadr-ym-Mochnant; dwyreiniad 314875, gogleddiad "
   "325377; amddiffynnol, mwnt, canoloesol. Olion mwnt a ffos o’r cyfnod canoloesol (tua 1066–1540 OC). Twmpath mawr "
   "conigol neu byramidaidd o bridd a/neu garreg yw mwnt, gyda ffos wlyb neu sych o’i gwmpas fel arfer, a thŵr o bren "
   "neu garreg ar ei ben. Twmpath â ffos, wedi’i niweidio, yw Tomen Cefn Glaniwrch, tua 34m ar draws a 3.9m o uchder, "
   "ag olion y ffos ar y de-ddwyrain yn unig. Awgrymwyd o dystiolaeth LiDAR loc petryal cynharach, neu feili cysylltiedig. "
   "O bwysigrwydd cenedlaethol am ei botensial i ehangu ein gwybodaeth am ddulliau amddiffyn canoloesol; wedi’i gadw’n "
   "dda ac yn grair pwysig o’r dirwedd ganoloesol; tebygolrwydd cryf o dystiolaeth adeileddol a dyddodion cyfan.",
   _SAM + "2946")

_s("cb36-cadw-dogfan", "Cadw", "Cadw", "Church of St Dogfan, Llanrhaeadr-ym-Mochnant: listed building 636, full report",
   *_CADW,
   "Listed building 636, Church of St Dogfan, designated 04/01/1966; Powys, community of Llanrhaeadr-ym-Mochnant, "
   "in the village; easting 312393, northing 326025; St Dogfan’s is the parish church of Llanrhaeadr, the mother church "
   "of the commote of Mochnant, of clas origin. Set beside the grid reference of the motte (Cadw DE123: 314875, "
   "325377), this puts Tomen Cefn Glaniwrch about 2,565 metres, a mile and a half, east-south-east of the church.",
   "Adeilad rhestredig 636, Eglwys Sant Dogfan, dynodwyd 04/01/1966; Powys, cymuned Llanrhaeadr-ym-Mochnant, yn y "
   "pentref; dwyreiniad 312393, gogleddiad 326025; Sant Dogfan yw eglwys plwyf Llanrhaeadr, mam-eglwys cwmwd "
   "Mochnant, o darddiad clas. O’i osod wrth gyfeirnod grid y mwnt (Cadw DE123: 314875, 325377), "
   "mae hyn yn rhoi Tomen Cefn Glaniwrch tua milltir a hanner i’r dwyrain-de-ddwyrain o’r eglwys.",
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=636&lang=en")

_s("cb36-cpat-trebrys", "CPAT, Tanat Valley: Trebrys", "YACP, Dyffryn Tanat: Trebrys",
   "The Tanat Valley: Trebrys, Llanrhaeadr-ym-Mochnant and Llansilin (HLCA 1004)", *_CPAT36,
   "The area lies in the medieval parishes of Llanrhaeadr-ym-Mochnant, Llanarmon and Llansilin and in the ancient "
   "commote of Mochnant Is Rhaeadr, Denbighshire. ‘One of the most prominent archaeological monuments in the "
   "character area is the probably 12th- to 13th-century Tomen Cefn Glaniwrch, one of a number of similar sites in "
   "Dyffryn Tanat.’ Like Tomen Cefn-côch nearly three miles to the west, in Mochnant Uwch Rhaeadr, it "
   "is prominently sited on the edge of the lower hills; there is no evidence of medieval settlement or land-use near "
   "either, suggesting both had a purely military function. The area is bounded by upland on the north and east, the "
   "Afon Iwrch on the west and the Lleiriog stream on the south-east; scattered large farms of late medieval or early "
   "post-medieval origin (Trewern, Cefn-isaf, Trebrys, Trefeiliw, Lloran-uchaf and others); about 1560 Maurice ap "
   "Meredith of Lloran-uchaf was still dividing his estate between his eight sons; lynchets show that ploughing was "
   "once far more widely practised; George Borrow, Wild Wales (1862): ‘The valley was beautiful and dotted with "
   "various farm-houses, and the land appeared to be in as high a state of cultivation as the soil of my own Norfolk’.",
   "Mae’r ardal ym mhlwyfi canoloesol Llanrhaeadr-ym-Mochnant, Llanarmon a Llansilin ac yn hen gwmwd Mochnant Is "
   "Rhaeadr, sir Ddinbych. Un o henebion amlycaf yr ardal yw Tomen Cefn Glaniwrch, o’r 12fed i’r 13eg ganrif yn ôl "
   "pob tebyg, un o nifer o safleoedd tebyg yn Nyffryn Tanat. Fel Tomen Cefn-côch bron i dair milltir i’r "
   "gorllewin, ym Mochnant Uwch Rhaeadr, saif mewn lle amlwg ar ymyl y bryniau isaf; nid oes tystiolaeth o anheddu "
   "na defnydd tir canoloesol yn agos at yr un o’r ddwy, sy’n awgrymu mai diben milwrol yn unig oedd iddynt. Ffinir "
   "yr ardal gan ucheldir i’r gogledd a’r dwyrain, afon Iwrch i’r gorllewin a nant Lleiriog i’r de-ddwyrain; ffermydd "
   "mawr gwasgaredig o darddiad canoloesol hwyr neu ôl-ganoloesol cynnar (Trewern, Cefn-isaf, Trebrys, Trefeiliw, "
   "Llorran Uchaf ac eraill); tua 1560 roedd Maurice ap Meredith o Lorran Uchaf yn dal i rannu ei stad rhwng ei wyth "
   "mab; dengys lynsedi fod aredig yn llawer mwy cyffredin gynt; George Borrow, Wild Wales (1862): ‘The valley was "
   "beautiful and dotted with various farm-houses, and the land appeared to be in as high a state of cultivation as "
   "the soil of my own Norfolk’.",
   _CPAT36_URL + "1004.htm")

_s("cb36-cpat-cefncoch", "CPAT, Tanat Valley: Cefn-côch", "YACP, Dyffryn Tanat: Cefn-côch",
   "The Tanat Valley: Cefn-côch, Llanrhaeadr-ym-Mochnant (HLCA 1007)", *_CPAT36,
   "The area lay within the ancient commote of Mochnant Uwch Rhaeadr, Montgomeryshire. ‘The principal archaeological "
   "monument in the character area is the probably 12th- to 13th-century Tomen Cefn-côch motte, one of up to four "
   "similar sites in Dyffryn Tanat.’ Like Tomen Cefn Glaniwrch nearly three miles to the east, in the "
   "adjacent commote of Mochnant Is Rhaeadr, it is prominently sited on the edge of the lower hills and gives one of "
   "the best viewpoints in Dyffryn Tanat; with no evidence of medieval settlement near either, both, sited on the "
   "edge of the commons, had a purely military function.",
   "Roedd yr ardal yn hen gwmwd Mochnant Uwch Rhaeadr, sir Drefaldwyn. Prif heneb yr ardal yw mwnt Tomen Cefn-côch, o’r "
   "12fed i’r 13eg ganrif yn ôl pob tebyg, un o hyd at bedwar safle tebyg yn Nyffryn Tanat. Fel Tomen Cefn Glaniwrch "
   "bron i dair milltir i’r dwyrain, yng nghwmwd cyfagos Mochnant Is Rhaeadr, saif mewn lle amlwg ar ymyl "
   "y bryniau isaf, ac oddi yno ceir un o’r golygfeydd gorau yn Nyffryn Tanat; heb dystiolaeth o anheddu canoloesol "
   "yn agos at yr un o’r ddwy, roedd gan y ddwy, ar ymyl y tir comin, ddiben milwrol yn unig.",
   _CPAT36_URL + "1007.htm")

_s("cb36-cpat-maerdy", "CPAT, Tanat Valley: Allt Tair Ffynnon", "YACP, Dyffryn Tanat: Allt Tair Ffynnon",
   "The Tanat Valley: Allt Tair Ffynnon, Llangedwyn (HLCA 1008)", *_CPAT36,
   "The area fell within the ancient commote of Mochnant Is Rhaeadr, Denbighshire. Tomen y Maerdy, ‘one of four "
   "possible medieval earthwork castles in Dyffryn Tanat’, lies at the foot of a narrow ravine south of "
   "Glantanat-isaf. ‘The maer was one of the chief officials within the medieval commote and the association with "
   "this official in the place-name suggests that the motte may have been an administrative centre during perhaps the "
   "12th century’; any such role passed to Llanrhaeadr-ym-Mochnant as it grew into a market town in the 13th century.",
   "Roedd yr ardal yn hen gwmwd Mochnant Is Rhaeadr, sir Ddinbych. Mae Tomen y Maerdy, un o bedwar castell pridd "
   "canoloesol posibl yn Nyffryn Tanat, wrth droed ceunant cul i’r de o Lan Tanat Isaf. Y maer oedd un o brif "
   "swyddogion y cwmwd canoloesol, ac mae’r cysylltiad â’r swyddog hwnnw yn yr enw’n awgrymu y gallai’r mwnt fod wedi "
   "bod yn ganolfan weinyddol yn y 12fed ganrif efallai; aeth unrhyw swyddogaeth o’r fath i Lanrhaeadr-ym-Mochnant wrth "
   "iddi dyfu’n dref farchnad yn y 13eg ganrif.",
   _CPAT36_URL + "1008.htm")

_s("cb36-cpat-llanrhaeadr", "CPAT, Tanat Valley: Llanrhaeadr", "YACP, Dyffryn Tanat: Llanrhaeadr",
   "The Tanat Valley: Llanrhaeadr-ym-Mochnant (HLCA 1009)", *_CPAT36,
   "The earliest settlement probably grew round the clas church at Llanrhaeadr, established by at least the 9th "
   "century; it later became the centre of administration for Mochnant within the kingdom of Powys. In the later 12th "
   "century Mochnant was divided along the Afon Rhaeadr, splitting the village and the parish in two; the later county "
   "boundary followed it, the north bank in Denbighshire and the south bank in Montgomeryshire, until the two parts "
   "were reunited in Powys in 1996. The Denbighshire part became part of the Marcher lordship of Chirkland after the "
   "Edwardian conquest; the right to hold a market and fairs was granted in 1284.",
   "Tyfodd yr anheddiad cynharaf o gwmpas eglwys glas Llanrhaeadr, a sefydlwyd erbyn y 9fed ganrif o leiaf; daeth "
   "wedyn yn ganolfan weinyddol Mochnant yn nheyrnas Powys. Yn niwedd y 12fed ganrif rhannwyd Mochnant ar hyd afon "
   "Rhaeadr, gan hollti’r pentref a’r plwyf yn ddau; dilynodd ffin y siroedd hi wedyn, y lan ogleddol yn sir Ddinbych "
   "a’r lan ddeheuol yn sir Drefaldwyn, nes eu huno ym Mhowys yn 1996. Daeth rhan sir Ddinbych yn rhan o arglwyddiaeth "
   "y Mers yn y Waun wedi’r goresgyniad Edwardaidd; rhoddwyd yr hawl i gynnal marchnad a ffeiriau yn 1284.",
   _CPAT36_URL + "1009.htm")

_s("cb36-hancock-mochnant", "Mont. Coll., 4 (1871)", "Mont. Coll., 4 (1871)",
   "‘Llanrhaiadr-yn-Mochnant: its Parochial History and Antiquities’, chapter I, pp. 201, 210–212 and 238–239", *_MC36,
   "P. 201: the commote of Mochnant was divided into two; quoting the Brut, ‘those two Owains shared and divided "
   "Mochnant between them, so that Mochnant-uwch-Raeadyr fell to Owain Kyfeiliawc and Mochnant-is-Raeadyr to Owain "
   "Vychan’; the manor of Mochnant uwch Raeadyr takes in Llangynog, Pennant, Hirnant, part of Llanwddyn and the "
   "townships of Glanhavon, Cefncoch, Nantfyllon, Castellmoch and Marchnant-isa in Llanrhaiadr, and the manor of "
   "Mochnant is Raeadyr ‘embraces the remaining townships of the parish of Llanrhaiadr’, with Llanarmon Mynydd Mawr, "
   "parts of Llangedwyn and others in Denbighshire. P. 210–211 (table of farms): Cefnglaniwrch, in the township of "
   "Trefeiliw, owned by Sir W. W. Wynn. P. 212: ‘The Iwrch (Roebuck)’ rises at the head of Cwm Maengwynedd, is joined "
   "near its source by a streamlet called the Ewig (Hind), and in great rain ‘swells, and rushes in great volume and "
   "force. It has even swept away the bridges in its lower course.’ Pp. 238–239: Tomen y Maerdy, on a platform above "
   "the ravine of Bwlch y Polion near Glantanat-isa, 423 feet round the base and 30 feet high; Hendomen, of like size, "
   "‘within rifle shot of it, on the back of an opposite ridge (called a “Cefn”)’.",
   "T. 201: rhannwyd cwmwd Mochnant yn ddau; gan ddyfynnu’r Brut, rhannodd y ddau Owain Fochnant rhyngddynt, fel y "
   "syrthiodd Mochnant Uwch Rhaeadr i Owain Cyfeiliog a Mochnant Is Rhaeadr i Owain Fychan; mae maenor Mochnant Uwch "
   "Rhaeadr yn cynnwys Llangynog, Pennant, Hirnant, rhan o Lanwddyn a threfgorddau Glanhafon, Cefn-coch, Nantfyllon, "
   "Castellmoch a Marchnant Isaf yn Llanrhaeadr, ac mae maenor Mochnant Is Rhaeadr yn cynnwys gweddill trefgorddau "
   "plwyf Llanrhaeadr, gyda Llanarmon Mynydd Mawr, rhannau o Langedwyn ac eraill yn sir Ddinbych. Tt. 210–211 (tabl "
   "ffermydd): Cefnglaniwrch, yn nhrefgordd Trefeiliw, eiddo Syr W. W. Wynn. T. 212: mae’r Iwrch (‘Roebuck’) yn "
   "tarddu ym mhen Cwm Maengwynedd, ac ymuna nant fach o’r enw’r Ewig â hi ger ei tharddiad; mewn glaw mawr mae’n "
   "chwyddo ac yn rhuthro’n gryf, a bu iddi hyd yn oed ysgubo ymaith y pontydd yn ei rhan isaf. Tt. 238–239: Tomen y "
   "Maerdy, ar lwyfan uwchben ceunant Bwlch y Polion ger Glan Tanat Isaf, 423 troedfedd o gwmpas ei gwaelod a 30 "
   "troedfedd o uchder; Hendomen, o’r un maint, o fewn ergyd reiffl iddi, ar gefn crib gyferbyn (a elwir yn ‘Cefn’).",
   _AO + "collectionshist04clubgoog")


LONG["tomen-cefn-glaniwrch"] = _page([
    ("Tomen Cefn Glaniwrch is a castle mound of the days of the princes of Powys, in the old commote of Mochnant Is "
     "Rhaeadr, in the parish of Llanrhaeadr-ym-Mochnant. It stands on the edge of the lower hills on the northern side of "
     "Dyffryn Tanat, about a mile and a half east-south-east of the church of St Dogfan, the mother church of "
     "Mochnant.[[cite:cb36-cadw-glaniwrch,cb36-cpat-trebrys,cb36-cadw-dogfan]] The Clwyd-Powys Archaeological Trust dates "
     "it to the twelfth or thirteenth century and counts it among the most prominent monuments of its stretch of the "
     "valley. The mound is about 34 metres across and 3.9 metres high, and Cadw protects it as a monument of national "
     "importance.[[cite:cb36-cpat-trebrys,cb36-cadw-glaniwrch]]",
     "Twmpath castell o oes tywysogion Powys yw Tomen Cefn Glaniwrch, yn hen gwmwd Mochnant Is Rhaeadr, ym mhlwyf "
     "Llanrhaeadr-ym-Mochnant. Saif ar ymyl y bryniau isaf ar ochr ogleddol Dyffryn Tanat, tua milltir a hanner i’r "
     "dwyrain-de-ddwyrain o eglwys Sant Dogfan, mam-eglwys Mochnant.[[cite:cb36-cadw-glaniwrch,cb36-cpat-trebrys,cb36-cadw-dogfan]] "
     "Mae Ymddiriedolaeth Archaeolegol Clwyd-Powys yn ei dyddio i’r ddeuddegfed neu’r drydedd ganrif ar ddeg ac yn ei "
     "chyfrif ymhlith henebion amlycaf ei rhan hi o’r dyffryn. Mae’r twmpath tua 34 metr ar draws a 3.9 metr o uchder, "
     "ac mae Cadw yn ei warchod fel heneb o bwysigrwydd cenedlaethol.[[cite:cb36-cpat-trebrys,cb36-cadw-glaniwrch]]"),
    ("|| Stands | On the edge of the hills above Dyffryn Tanat, a mile and a half east-south-east of Llanrhaeadr-ym-Mochnant church[[cite:cb36-cadw-glaniwrch,cb36-cadw-dogfan]]",
     "|| Saif | Ar ymyl y bryniau uwchben Dyffryn Tanat, milltir a hanner i’r dwyrain-de-ddwyrain o eglwys Llanrhaeadr-ym-Mochnant[[cite:cb36-cadw-glaniwrch,cb36-cadw-dogfan]]"),
    ("|| Kind | A motte with a ditch, about 34 metres across and 3.9 metres high[[cite:cb36-cadw-glaniwrch]]",
     "|| Math | Mwnt â ffos, tua 34 metr ar draws a 3.9 metr o uchder[[cite:cb36-cadw-glaniwrch]]"),
    ("|| Date | The twelfth or thirteenth century[[cite:cb36-cpat-trebrys]]",
     "|| Dyddiad | Y ddeuddegfed neu’r drydedd ganrif ar ddeg[[cite:cb36-cpat-trebrys]]"),
    ("|| Commote | Mochnant Is Rhaeadr, in Northern Powys; later Denbighshire, now Powys[[cite:cb36-cpat-trebrys,cb36-cpat-llanrhaeadr]]",
     "|| Cwmwd | Mochnant Is Rhaeadr, yng Ngogledd Powys; sir Ddinbych wedyn, Powys heddiw[[cite:cb36-cpat-trebrys,cb36-cpat-llanrhaeadr]]"),
    ("|| Protected | A scheduled monument (Cadw DE123)[[cite:cb36-cadw-glaniwrch]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw DE123)[[cite:cb36-cadw-glaniwrch]]"),

    ("## Mochnant Beneath the Berwyn",
     "## Mochnant dan y Berwyn"),
    ("Mochnant was a commote of Powys under the Berwyn, where the valley of the Tanat broadens into a fertile plain. The "
     "poet Llywarch ap Llywelyn called it ‘fair wooded country’, and the Mabinogi gives its name a story of its own. In "
     "Math Son of Mathonwy, Gwydion drove the swine of Pryderi north from Ceredigion, and one night they rested in ‘that "
     "Commot in Powys, which also upon account thereof is called Mochnant’, the stream of the pigs.[[cite:cf-pwen-lloyd-ch8,cf-pwen-guest]] "
     "Its holy centre was Llanrhaeadr, the church of St Dogfan, a clas church founded by the ninth century at the latest "
     "and still served by a community of clergy in the days of Edward I. Round that church grew the village, which became "
     "the seat of government for Mochnant within the kingdom of Powys.[[cite:cf-pfad-lloyd-ch8,cb36-cpat-llanrhaeadr]]",
     "Cwmwd ym Mhowys dan y Berwyn oedd Mochnant, lle mae dyffryn Tanad yn lledu’n wastadedd ffrwythlon. Galwodd y bardd "
     "Llywarch ap Llywelyn ef yn ‘Mochnant cain amgant coediog’, ac mae’r Mabinogi yn rhoi stori i’w enw. Ym Math fab "
     "Mathonwy gyrrodd Gwydion foch Pryderi tua’r gogledd o Geredigion, ac un noson gorffwysasant yn y cwmwd ym Mhowys a "
     "elwir Mochnant o’r achos hwnnw, nant y moch.[[cite:cf-pwen-lloyd-ch8,cf-pwen-guest]] Ei chanolfan sanctaidd oedd "
     "Llanrhaeadr, eglwys Sant Dogfan, eglwys clas a sefydlwyd erbyn y nawfed ganrif fan bellaf ac a wasanaethid gan "
     "gymuned o glerigwyr o hyd yn nyddiau Edward I. O gwmpas yr eglwys honno tyfodd y pentref, a ddaeth yn ganolfan "
     "llywodraeth Mochnant yn nheyrnas Powys.[[cite:cf-pfad-lloyd-ch8,cb36-cpat-llanrhaeadr]]"),
    ("The men of Mochnant had a place at the courts of their princes. Rhirid Flaidd, a leading nobleman and a noted "
     "warrior, greatly favoured in the courts of Powys, held lands in Mochnant and at Pennant Melangell, and Cynddelw "
     "Brydydd Mawr, chief poet of Powys under Madog ap Maredudd, sang three poems to him.[[cite:g29-dwb-rhirid]] High in "
     "the hills to the north, at the head of the valley of the Iwrch, lies Maen Gwynedd, on the old way over the Berwyn "
     "between Llanrhaeadr and Llandrillo. Samuel Lewis recorded the pass of Bwlch y Maen Gwynedd as the place where "
     "Rhodri the Great appointed a meeting of the princes of Gwynedd and Powys, and a Welsh triad remembers the fetching "
     "of Hywel ab Ieuaf from Maen Gwynedd to fight in a battle of the tenth century.[[cite:cb36-hancock-mochnant,m12-lewis-llandrillo,b3c-wcd-hywelabieuaf]]",
     "Roedd gan wŷr Mochnant le yn llysoedd eu tywysogion. Daliai Rhirid Flaidd, uchelwr blaenllaw a rhyfelwr enwog, mawr "
     "ei barch yn llysoedd Powys, diroedd ym Mochnant ac ym Mhennant Melangell, a chanodd Cynddelw Brydydd Mawr, prif "
     "fardd Powys dan Fadog ap Maredudd, dair cerdd iddo.[[cite:g29-dwb-rhirid]] Yn uchel yn y bryniau i’r gogledd, ym "
     "mhen dyffryn Iwrch, mae Maen Gwynedd, ar yr hen ffordd dros y Berwyn rhwng Llanrhaeadr a Llandrillo. Cofnododd "
     "Samuel Lewis fwlch Bwlch y Maen Gwynedd fel y man lle trefnodd Rhodri Mawr gyfarfod rhwng tywysogion Gwynedd a "
     "Phowys, ac mae triawd Cymraeg yn cofio cyrchu Hywel ab Ieuaf o Faen Gwynedd i ymladd mewn brwydr yn y ddegfed "
     "ganrif.[[cite:cb36-hancock-mochnant,m12-lewis-llandrillo,b3c-wcd-hywelabieuaf]]"),

    ("## The Two Owains and the Rhaeadr Line",
     "## Y Ddau Owain a Ffin y Rhaeadr"),
    ("After the death of Madog ap Maredudd in 1160 Powys was never again ruled by a single prince. In the north his son "
     "Gruffudd Maelor took Maelor and Iâl, and another son, Owain Fychan, came to hold Mechain and Cynllaith, while in "
     "the south his nephew Owain Cyfeiliog held Cyfeiliog.[[cite:cf-pfad-dwb-gruffudd,cf-pfad-lloyd-gruffudd,cf-pwen-dwb-owain]] "
     "The two Owains stood together against the crown. In 1163 they destroyed the royal castle of Carreghofa, and in "
     "1165 they came with the other princes of Wales to the great muster under Owain Gwynedd at Corwen, which turned "
     "back the army of Henry II on the Berwyn.[[cite:cf-pwen-dwb-owain,cf-pfad-lloyd-1165]] In 1166 they drove their "
     "uncle Iorwerth Goch out of Mochnant and shared it between them, as the Red Book text of the Brut records.[[cite:ch2-brut-1165,cf-pfad-lloyd-1165]]",
     "Wedi marw Madog ap Maredudd yn 1160 ni fu Powys byth eto dan un tywysog. Yn y gogledd cymerodd ei fab Gruffudd "
     "Maelor Faelor ac Iâl, a daeth mab arall, Owain Fychan, i ddal Mechain a Chynllaith, tra daliai ei nai Owain "
     "Cyfeiliog gwmwd Cyfeiliog yn y de.[[cite:cf-pfad-dwb-gruffudd,cf-pfad-lloyd-gruffudd,cf-pwen-dwb-owain]] "
     "Safodd y ddau Owain gyda’i gilydd yn erbyn y goron. Yn 1163 dinistriasant gastell brenhinol Carreghwfa, ac yn 1165 "
     "daethant gyda thywysogion eraill Cymru i’r llu mawr dan Owain Gwynedd yng Nghorwen, a drodd fyddin Harri II yn ôl "
     "ar y Berwyn.[[cite:cf-pwen-dwb-owain,cf-pfad-lloyd-1165]] Yn 1166 gyrasant eu hewythr Iorwerth Goch o Fochnant a’i "
     "rannu rhyngddynt, fel y cofnoda testun Llyfr Coch y Brut.[[cite:ch2-brut-1165,cf-pfad-lloyd-1165]]"),
    ("The line of the share was the Rhaeadr, the stream that comes down from the great waterfall through the village. "
     "Mochnant Uwch Rhaeadr, above the stream, fell to Owain Cyfeiliog, and Mochnant Is Rhaeadr, below it, to Owain "
     "Fychan.[[cite:cb36-hancock-mochnant,cf-pfad-lloyd-1165]] The line never moved. It parted Northern from Southern "
     "Powys, and in later times the counties of Denbigh and Montgomery, so that the village itself lay in two shires. "
     "Hancock, the historian of the parish, set out the two manors that came down from the old division: Llangynog, "
     "Pennant and the townships of Glanhafon, Cefncoch and others in the upper, and the rest of the parish, with Llanarmon Mynydd Mawr and part "
     "of Llangedwyn, in the lower.[[cite:cf-pfad-lloyd-1165,cb36-cpat-llanrhaeadr,cb36-hancock-mochnant]] Tomen Cefn "
     "Glaniwrch stands in the lower half, the land of Owain Fychan and his heirs.[[cite:cb36-cpat-trebrys]]",
     "Y Rhaeadr oedd ffin y rhannu, y nant sy’n dod i lawr o’r pistyll mawr drwy’r pentref. Syrthiodd Mochnant Uwch "
     "Rhaeadr i Owain Cyfeiliog, a Mochnant Is Rhaeadr i Owain Fychan.[[cite:cb36-hancock-mochnant,cf-pfad-lloyd-1165]] "
     "Ni symudodd y ffin erioed. Rhannai Ogledd a De Powys, ac yn ddiweddarach siroedd Dinbych a Threfaldwyn, fel bod y "
     "pentref ei hun mewn dwy sir. Rhestrodd Hancock, hanesydd y plwyf, y ddwy faenor a ddaeth o’r hen raniad: "
     "Llangynog, Pennant a threfgorddau Glanhafon, Cefn-coch ac eraill yn yr uchaf, a gweddill y plwyf, gyda Llanarmon Mynydd Mawr a rhan o "
     "Langedwyn, yn yr isaf.[[cite:cf-pfad-lloyd-1165,cb36-cpat-llanrhaeadr,cb36-hancock-mochnant]] Saif Tomen Cefn "
     "Glaniwrch yn yr hanner isaf, tir Owain Fychan a’i etifeddion.[[cite:cb36-cpat-trebrys]]"),
    ("At the council of Oxford in May 1177 Owain Fychan was lord of Mechain, Cynllaith and Mochnant Is Rhaeadr, and "
     "Cynddelw hailed him as lord of Mochnant. When he died in 1187, his brother Gruffudd Maelor took Cynllaith and "
     "lower Mochnant and made Northern Powys whole again.[[cite:cf-pfad-lloyd-gruffudd,cf-pfad-dwb-gruffudd]] From "
     "1197 Gruffudd’s son Madog ruled all Powys north of the Rhaeadr and the Tanat, including part of Mochnant, and the "
     "land took his name as Powys Fadog. Madog held faithfully to Llywelyn ab Iorwerth to the end, and founded Valle "
     "Crucis, where he was buried in 1236.[[cite:cf-pfad-dwb-madog2]] In December 1247 his four sons made a gift to the "
     "abbey, and among the witnesses were their men of Mochnant Is Rhaeadr.[[cite:cf-pfad-lloyd-1269]]",
     "Yng nghyngor Rhydychen ym Mai 1177 roedd Owain Fychan yn arglwydd Mechain, Cynllaith a Mochnant Is Rhaeadr, a "
     "galwodd Cynddelw ef yn arglwydd Mochnant. Pan fu farw yn 1187, cymerodd ei frawd Gruffudd Maelor Gynllaith a "
     "Mochnant Isaf a gwneud Gogledd Powys yn gyfan unwaith eto.[[cite:cf-pfad-lloyd-gruffudd,cf-pfad-dwb-gruffudd]] O "
     "1197 ymlaen rheolai Madog fab Gruffudd holl Bowys i’r gogledd o’r Rhaeadr a Thanad, gan gynnwys rhan o Fochnant, a "
     "chymerodd y wlad ei enw, Powys Fadog. Glynodd Madog yn ffyddlon wrth Lywelyn ab Iorwerth hyd y diwedd, a "
     "sefydlodd Lyn y Groes, lle’i claddwyd yn 1236.[[cite:cf-pfad-dwb-madog2]] Ym mis Rhagfyr 1247 gwnaeth ei bedwar "
     "mab rodd i’r abaty, ac ymhlith y tystion roedd eu gwŷr o Fochnant Is Rhaeadr.[[cite:cf-pfad-lloyd-1269]]"),

    ("## The Mound on Cefn Glaniwrch",
     "## Y Domen ar Gefn Glaniwrch"),
    ("A motte, Cadw explains, is a large conical or pyramidal mound of earth or stone, usually ringed by a wet or dry "
     "ditch and crowned by a tower of timber or stone. Tomen Cefn Glaniwrch is such a mound, about 34 metres across and "
     "3.9 metres high, worn and cut about over the centuries, with traces of its ditch still showing on the "
     "south-east.[[cite:cb36-cadw-glaniwrch]] The castle may once have been larger than the mound alone. Survey by "
     "LiDAR, which maps the shape of the ground from the air, has shown the outline of a rectangular enclosure beside "
     "it, either an earlier work or a bailey belonging to the motte. Cadw counts the site well preserved, an important "
     "relic of the medieval landscape, with a strong likelihood that the remains of its buildings and undisturbed "
     "deposits still lie in the ground.[[cite:cb36-cadw-glaniwrch]]",
     "Twmpath mawr conigol neu byramidaidd o bridd neu garreg yw mwnt, eglura Cadw, fel arfer â ffos wlyb neu sych o’i "
     "gwmpas a thŵr o bren neu garreg ar ei ben. Twmpath o’r fath yw Tomen Cefn Glaniwrch, tua 34 metr ar draws a 3.9 "
     "metr o uchder, wedi’i dreulio a’i dorri dros y canrifoedd, ag olion ei ffos i’w gweld o hyd ar y "
     "de-ddwyrain.[[cite:cb36-cadw-glaniwrch]] Efallai fod y castell unwaith yn fwy na’r twmpath yn unig. Mae arolwg "
     "LiDAR, sy’n mapio siâp y tir o’r awyr, wedi dangos amlinell lloc petryal wrth ei ymyl, naill ai gwaith cynharach "
     "neu feili’n perthyn i’r mwnt. Mae Cadw yn cyfrif y safle wedi’i gadw’n dda, yn grair pwysig o’r dirwedd "
     "ganoloesol, gyda thebygolrwydd cryf fod olion ei adeiladau a dyddodion heb eu cyffwrdd yn dal yn y ddaear.[[cite:cb36-cadw-glaniwrch]]"),
    ("The site was chosen for watching rather than for farming. The mound stands prominently on the edge of the lower "
     "hills, above the floor of the valley. The Trust found no sign of medieval settlement or tilled land "
     "close by, and so reads Tomen Cefn Glaniwrch as a castle raised for war, a strongpoint of the lords of Mochnant "
     "Is Rhaeadr.[[cite:cb36-cpat-trebrys]] Around it lies country bounded by the Iwrch on the west and the Lleiriog "
     "stream on the south-east, with high ground on the north and east.[[cite:cb36-cpat-trebrys]] The ridge gave the "
     "mound its name: Cefn Glaniwrch, the ridge of Glaniwrch, and Hancock in 1871 listed a farm called Cefnglaniwrch "
     "in the township of Trefeiliw, then owned by Sir Watkin Williams Wynn.[[cite:cb36-hancock-mochnant]]",
     "Dewiswyd y safle i wylio yn hytrach nag i ffermio. Saif y twmpath mewn lle amlwg ar ymyl y bryniau isaf, uwchben "
     "llawr y dyffryn. Ni chafodd yr Ymddiriedolaeth arwydd o anheddu canoloesol na thir wedi’i drin "
     "gerllaw, ac felly mae’n darllen Tomen Cefn Glaniwrch fel castell a godwyd i ryfel, cadarnle arglwyddi Mochnant Is "
     "Rhaeadr.[[cite:cb36-cpat-trebrys]] O’i gwmpas mae gwlad a ffinnir gan afon Iwrch i’r gorllewin a nant Lleiriog i’r "
     "de-ddwyrain, a thir uchel i’r gogledd a’r dwyrain.[[cite:cb36-cpat-trebrys]] Y grib a roes ei henw i’r domen: Cefn "
     "Glaniwrch, cefn Glaniwrch, a rhestrodd Hancock yn 1871 fferm o’r enw Cefnglaniwrch yn nhrefgordd Trefeiliw, eiddo "
     "Syr Watkin Williams Wynn bryd hynny.[[cite:cb36-hancock-mochnant]]"),

    ("## A Chain of Mounds in Dyffryn Tanat",
     "## Cadwyn o Domennydd yn Nyffryn Tanat"),
    ("Tomen Cefn Glaniwrch is one of a group of earthwork castles in Dyffryn Tanat. Its partner in the other half of "
     "Mochnant is Tomen Cefn-côch, nearly three miles to the west, across the Rhaeadr in Mochnant Uwch Rhaeadr, the land of Owain "
     "Cyfeiliog’s line. The Trust dates both to the twelfth or thirteenth century. Both stand on the edge of the lower "
     "hills, and Tomen Cefn-côch gives one of the best views in the valley.[[cite:cb36-cpat-trebrys,cb36-cpat-cefncoch]] "
     "Neither has any trace of medieval settlement around it, and the Trust sees in both castles built for war alone, "
     "set on the edge of the common land. The two mounds stood on either side of the stream that parted the two halves of "
     "Mochnant, one in each of the neighbouring commotes, so that each half of the old commote had a castle of its "
     "own on the edge of its hills.[[cite:cb36-cpat-cefncoch,cb36-cpat-trebrys]]",
     "Mae Tomen Cefn Glaniwrch yn un o grŵp o gestyll pridd yn Nyffryn Tanat. Ei chymar yn hanner arall Mochnant yw Tomen Cefn-côch, bron i "
     "dair milltir i’r gorllewin, dros y Rhaeadr ym Mochnant Uwch Rhaeadr, tir llinach Owain Cyfeiliog. Mae’r "
     "Ymddiriedolaeth yn dyddio’r ddwy i’r ddeuddegfed neu’r drydedd ganrif ar ddeg. Saif y ddwy ar ymyl y bryniau isaf, "
     "ac o Domen Cefn-côch ceir un o’r golygfeydd gorau yn y dyffryn.[[cite:cb36-cpat-trebrys,cb36-cpat-cefncoch]] Nid "
     "oes olion anheddu canoloesol o gwmpas yr un o’r ddwy, ac mae’r Ymddiriedolaeth yn gweld yn y ddwy gestyll a godwyd "
     "i ryfel yn unig, ar ymyl y tir comin. Safai’r ddwy domen o boptu’r nant a rannai ddau hanner Mochnant, un ym mhob "
     "un o’r ddau gwmwd cyfagos, fel bod gan bob hanner o’r hen gwmwd ei gastell ei hun ar ymyl ei fryniau.[[cite:cb36-cpat-cefncoch,cb36-cpat-trebrys]]"),
    ("Lower down the valley, in the same commote of Mochnant Is Rhaeadr, stands Tomen y Maerdy, at the foot of a narrow "
     "ravine south of Glantanat-isaf. Hancock measured it at 423 feet round the base and 30 feet high, and recorded "
     "another great mound, Hendomen, on the back of a ridge opposite.[[cite:cb36-cpat-maerdy,cb36-hancock-mochnant]] The "
     "name of Tomen y Maerdy holds the title of the maer, one of the chief officers of the medieval commote, and the Trust "
     "reads it as a centre of government for Mochnant in the twelfth century. That work later passed to Llanrhaeadr, as "
     "the village grew into a market town in the thirteenth century.[[cite:cb36-cpat-maerdy]] Together these mounds show "
     "a commote held and governed by its own Welsh lords, with a mound for the officer and mounds for the watch.",
     "Yn is i lawr y dyffryn, yn yr un cwmwd, Mochnant Is Rhaeadr, saif Tomen y Maerdy, wrth droed ceunant cul i’r de o "
     "Lan Tanat Isaf. Mesurodd Hancock hi’n 423 troedfedd o gwmpas ei gwaelod a 30 troedfedd o uchder, a chofnododd "
     "domen fawr arall, Hendomen, ar gefn crib gyferbyn.[[cite:cb36-cpat-maerdy,cb36-hancock-mochnant]] Mae enw Tomen y "
     "Maerdy yn cadw teitl y maer, un o brif swyddogion y cwmwd canoloesol, ac mae’r Ymddiriedolaeth yn ei darllen fel "
     "canolfan llywodraeth Mochnant yn y ddeuddegfed ganrif. Aeth y gwaith hwnnw wedyn i Lanrhaeadr, wrth i’r pentref "
     "dyfu’n dref farchnad yn y drydedd ganrif ar ddeg.[[cite:cb36-cpat-maerdy]] Gyda’i gilydd mae’r tomennydd hyn yn "
     "dangos cwmwd a ddelid ac a lywodraethid gan ei arglwyddi Cymreig ei hun, â thomen i’r swyddog a thomennydd i’r "
     "wyliadwriaeth."),

    ("## The Iwrch and Its Farms",
     "## Yr Iwrch a’i Ffermydd"),
    ("The stream below the mound is the Iwrch, the roebuck. Hancock traced it from the head of Cwm Maengwynedd, where a "
     "sister streamlet called the Ewig, the hind, joins it near its source. In dry weather it is a small brook, but in "
     "heavy rain, he wrote, it ‘swells, and rushes in great volume and force. It has even swept away the bridges in its "
     "lower course.’[[cite:cb36-hancock-mochnant]] East of the Iwrch the land is a country of large scattered farms of "
     "late medieval and early modern origin, among them Trewern, Trebrys and Trefeiliw, set in their own fields. As late "
     "as about 1560 Maurice ap Meredith of Lloran-uchaf still kept the old Welsh custom of dividing his estate among his "
     "eight sons.[[cite:cb36-cpat-trebrys]]",
     "Yr Iwrch yw’r nant islaw’r domen. Olrheiniodd Hancock hi o ben Cwm Maengwynedd, lle mae nant fach chwaer o’r enw’r "
     "Ewig yn ymuno â hi ger ei tharddiad. Mewn tywydd sych nant fechan yw hi, ond mewn glaw trwm, ysgrifennodd, mae’n "
     "chwyddo ac yn rhuthro’n gryf, a bu iddi hyd yn oed ysgubo ymaith y pontydd yn ei rhan isaf.[[cite:cb36-hancock-mochnant]] "
     "I’r dwyrain o’r Iwrch mae’r tir yn wlad o ffermydd mawr gwasgaredig o darddiad canoloesol hwyr a modern cynnar, yn "
     "eu plith Trewern, Trebrys a Threfeiliw, yn eu caeau eu hunain. Mor ddiweddar â thua 1560 roedd Maurice ap Meredith "
     "o Lorran Uchaf yn dal i gadw’r hen arfer Cymreig o rannu ei stad rhwng ei wyth mab.[[cite:cb36-cpat-trebrys]]"),
    ("The lynchets on the slopes show that much more of this land was once ploughed than today. George Borrow, who came "
     "this way in the middle of the nineteenth century, saw it at its best. ‘The valley was beautiful and dotted with "
     "various farm-houses,’ he wrote in Wild Wales, ‘and the land appeared to be in as high a state of cultivation as "
     "the soil of my own Norfolk.’[[cite:cb36-cpat-trebrys]] The castle of the lords of Mochnant had become a green "
     "mound among fields, still marked on the map by the name of the ridge it stands on.",
     "Dengys y lynsedi ar y llethrau fod llawer mwy o’r tir hwn wedi’i aredig gynt nag heddiw. Gwelodd George Borrow, a "
     "ddaeth y ffordd hon ganol y bedwaredd ganrif ar bymtheg, y wlad ar ei gorau. ‘The valley was beautiful and dotted "
     "with various farm-houses,’ ysgrifennodd yn Wild Wales, ‘and the land appeared to be in as high a state of "
     "cultivation as the soil of my own Norfolk.’[[cite:cb36-cpat-trebrys]] Roedd castell arglwyddi Mochnant wedi troi’n "
     "dwmpath gwyrdd ymhlith caeau, wedi’i nodi ar y map o hyd gan enw’r grib y saif arni."),

    ("## After the Princes",
     "## Wedi’r Tywysogion",),
    ("Until the war of 1277 the house of Powys Fadog held to the cause of Gwynedd, and Llywelyn ap Gruffudd’s hold on "
     "Powys was complete.[[cite:cf-pfad-lloyd-1269]] After the conquest, Edward I placed Llywelyn ap Gruffudd ap Madog, "
     "lord of Chirk and Nanheudwy, in the charge of Roger Mortimer, and the Denbighshire half of Mochnant became part of "
     "the Marcher lordship of Chirkland.[[cite:cf-pfad-lewis-denb,cb36-cpat-llanrhaeadr]] In 1284 Llanrhaeadr was granted "
     "the right to hold a market and fairs. The old Rhaeadr line lived on as the border of Denbighshire and "
     "Montgomeryshire for centuries, until in 1996 the two halves of the parish were joined again in the county of "
     "Powys, the name of the old kingdom.[[cite:cb36-cpat-llanrhaeadr]]",
     "Hyd ryfel 1277 glynodd tŷ Powys Fadog wrth achos Gwynedd, ac roedd gafael Llywelyn ap Gruffudd ar Bowys yn "
     "llwyr.[[cite:cf-pfad-lloyd-1269]] Wedi’r goresgyniad, rhoddodd Edward I Lywelyn ap Gruffudd ap Madog, arglwydd y "
     "Waun a Nanheudwy, yng ngofal Roger Mortimer, a daeth hanner sir Ddinbych Mochnant yn rhan o arglwyddiaeth y Mers yn "
     "y Waun.[[cite:cf-pfad-lewis-denb,cb36-cpat-llanrhaeadr]] Yn 1284 cafodd Llanrhaeadr yr hawl i gynnal marchnad a "
     "ffeiriau. Parhaodd hen ffin y Rhaeadr yn ffin rhwng sir Ddinbych a sir Drefaldwyn am ganrifoedd, nes yn 1996 "
     "unwyd dau hanner y plwyf eto yn sir Powys, enw’r hen deyrnas.[[cite:cb36-cpat-llanrhaeadr]]"),

    ("## A Watch Over the Tanat",
     "## Gwyliadwriaeth dros Danad"),
    ("Tomen Cefn Glaniwrch carries no name of a builder and no date in any chronicle, yet its story can be read from the "
     "land around it. It stands in Mochnant Is Rhaeadr, the half of the commote that fell to Owain Fychan in 1166 and "
     "passed to Gruffudd Maelor and the princes of Powys Fadog. It faces Tomen Cefn-côch across the Rhaeadr line, and it "
     "shares the valley with Tomen y Maerdy, the mound of the commote’s officer. Today Cadw guards it as a monument of "
     "national importance, a castle of the age of the Welsh princes of Powys still keeping its place on the edge of the hills above "
     "the Tanat.[[cite:cb36-cpat-trebrys,cb36-cpat-cefncoch,cb36-cpat-maerdy,cf-pfad-lloyd-1165,cb36-cadw-glaniwrch]]",
     "Nid yw Tomen Cefn Glaniwrch yn dwyn enw adeiladydd na dyddiad mewn unrhyw gronicl, ac eto gellir darllen ei stori o’r "
     "tir o’i chwmpas. Saif ym Mochnant Is Rhaeadr, hanner y cwmwd a syrthiodd i Owain Fychan yn 1166 ac a aeth i "
     "Ruffudd Maelor a thywysogion Powys Fadog. Mae’n wynebu Tomen Cefn-côch dros ffin y Rhaeadr, ac yn rhannu’r dyffryn "
     "â Thomen y Maerdy, tomen swyddog y cwmwd. Heddiw mae Cadw yn ei gwarchod fel heneb o bwysigrwydd cenedlaethol, "
     "castell o oes tywysogion Cymreig Powys yn dal ei le ar ymyl y bryniau uwchben Tanad.[[cite:cb36-cpat-trebrys,cb36-cpat-cefncoch,cb36-cpat-maerdy,cf-pfad-lloyd-1165,cb36-cadw-glaniwrch]]"),

    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> town-llanrhaeadr-ym-mochnant.html | Llanrhaeadr-ym-Mochnant",
     "-> town-llanrhaeadr-ym-mochnant.html | Llanrhaeadr-ym-Mochnant"),
    ("-> place-cantref-powys-fadog.html | Powys Fadog",
     "-> place-cantref-powys-fadog.html | Powys Fadog"),
    ("-> place-cantref-powys-wenwynwyn.html | Powys Wenwynwyn",
     "-> place-cantref-powys-wenwynwyn.html | Powys Wenwynwyn"),
    ("-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
     "-> person-owain-cyfeiliog.html | Owain Cyfeiliog"),
    ("-> person-madog-ap-maredudd.html | Madog ap Maredudd",
     "-> person-madog-ap-maredudd.html | Madog ap Maredudd"),
    ("-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor",
     "-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor"),
    ("-> place-maen-beuno-and-the-standing-stones-of-mochnant.html | The Standing Stones of Mochnant",
     "-> place-maen-beuno-and-the-standing-stones-of-mochnant.html | Meini Hirion Mochnant"),
])

# ---------- tomen-llanio ----------
# ---------- tomen-llanio ----------
# ---------- Tomen Llanio (fragment for src/place_long_castle_b36.py; uses the b35 helpers _s, _page, _AO, _BHO, _SAM,
# _CADW, _LLOYD, _LEWIS, _LLOYD1_URL, _LLOYD2_URL). New sources opened and read on 30 December 2026: Cadw
# scheduled-monument full reports CD022 (record 1835), CD129 (record 1888) and CD120 (record 2569); Samuel Rush
# Meyrick, The History and Antiquities of the County of Cardigan (1808), Introduction pp. xi-xii and pp. 247, 251,
# 272-273; J. E. Lloyd, A History of Wales (1911), vol. I pp. 39, 74; Samuel Lewis, A Topographical Dictionary of
# Wales (1849, British History Online: Llandewy-Brevi); Archaeologia Cambrensis, 4th series, vol. IX (1878),
# pp. 351, 353. Older keys reused for what their notes say: f18b-lewis-tregaron, cf-uaer-lloyd-ch8, cf-uaer-lloyd-v2,
# pt1224e-lloyd-uwchaeron, bk3b-dwb-rhydderch, t3e-rib-407.

_MEYRICK_TL = ("Samuel Rush Meyrick (London: T. Bensley, 1808); Internet Archive",
               "Samuel Rush Meyrick (Llundain: T. Bensley, 1808); Internet Archive")
_MEYRICK_TL_URL = _AO + "b22008913"

_s("cb36-cadw-tomen", "Cadw", "Cadw", "Tomen Llanio: scheduled monument CD022, full report", *_CADW,
   "Reference CD022, ‘Tomen Llanio’, designated 01/04/1931; Ceredigion, community of Llanddewi Brefi; grid reference "
   "easting 266072, northing 257904; Defence, motte, medieval. The remains of a motte and ditch of the medieval period "
   "(c. 1066–1540 AD). A motte is a large conical or pyramidal mound of soil and/or stone, usually surrounded by a wet "
   "or dry ditch, and surmounted by a tower of timber or stone. The mound is c. 15m in diameter, c. 7m high and flat on "
   "top, surrounded by a ditch c. 1m deep. ‘No bailey visible; the monument probably never had one.’ Of national "
   "importance for its potential to enhance knowledge of medieval defensive practices; well preserved and an important "
   "relic of the medieval landscape, with a strong probability of structural evidence and intact deposits.",
   "Cyfeirnod CD022, ‘Tomen Llanio’, dynodwyd 01/04/1931; Ceredigion, cymuned Llanddewi Brefi; cyfeirnod grid dwyreiniad "
   "266072, gogleddiad 257904; amddiffynnol, mwnt, canoloesol. Olion mwnt a ffos o’r cyfnod canoloesol (tua 1066–1540 "
   "OC). Twmpath mawr conigol neu byramidaidd o bridd a/neu garreg yw mwnt, gyda ffos wlyb neu sych o’i gwmpas fel "
   "arfer, a thŵr o bren neu garreg ar ei ben. Mae’r twmpath tua 15m ar draws, tua 7m o uchder ac yn wastad ar ei ben, "
   "gyda ffos tua 1m o ddyfnder o’i gwmpas. Nid oes beili i’w weld, ac mae’n debyg na fu un erioed. O bwysigrwydd "
   "cenedlaethol am y gall ychwanegu at ein gwybodaeth am amddiffynfeydd canoloesol; mewn cyflwr da ac yn grair pwysig "
   "o’r dirwedd ganoloesol, gyda phob tebygolrwydd bod olion adeiladau a haenau cyfan wedi goroesi.",
   _SAM + "1835")

_s("cb36-cadw-bremia", "Cadw", "Cadw", "Llanio Roman Fort and Bathhouse: scheduled monument CD129, full report", *_CADW,
   "Reference CD129; Ceredigion, community of Llanddewi Brefi; grid reference easting 264392, northing 256441. Llanio, "
   "‘tentatively identified as the Roman Bremia’, is the site of an extensive Roman military settlement centred on a "
   "fort suspected since the late 17th century, when Edward Lhuyd recorded coins, bricks and pottery at ‘Cae’r Castell’, "
   "east of Llanio-isaf farm. Excavations in the 19th and 20th centuries; features seen on aerial photographs in the dry "
   "summers of 1975 and 1976; few traces on the ground, but a slight hollow marks the courtyard of the headquarters "
   "building. The fort stood on a gravel terrace above the northern edge of the Teifi floodplain, a near-square "
   "enclosure with rounded corners about 130m across, facing south-east towards the river crossing. Established around "
   "AD 73–77, refurbished perhaps for a smaller garrison around AD 100–120, abandoned around AD 120–130 or earlier. Five "
   "inscribed stones found, two recording legionary work and two the Cohors II Asturum, a cavalry unit 500 strong. An "
   "excavated bath-house of the 1st-century ‘row’ type, with a hot room at its northern end, lies c. 100m south of the "
   "fort near a copious spring.",
   "Cyfeirnod CD129; Ceredigion, cymuned Llanddewi Brefi; cyfeirnod grid dwyreiniad 264392, gogleddiad 256441. Llanio, "
   "a uniaethir dros dro â Bremia Rufeinig, yw safle anheddiad milwrol Rhufeinig helaeth o amgylch caer yr amheuwyd ei "
   "bod yno ers diwedd yr 17eg ganrif, pan gofnododd Edward Lhuyd ddarnau arian, brics a chrochenwaith yng ‘Nghae’r "
   "Castell’, i’r dwyrain o fferm Llanio-isaf. Cloddio yn y 19eg a’r 20fed ganrif; olion i’w gweld ar awyrluniau yn "
   "hafau sych 1975 a 1976; ychydig sydd ar y ddaear, ond mae pant bach yn nodi buarth adeilad y pencadlys. Safai’r gaer "
   "ar deras graean uwchben ymyl ogleddol gorlifdir Teifi, lloc bron yn sgwâr â chorneli crwn tua 130m ar draws, yn "
   "wynebu’r de-ddwyrain tua’r groesfan. Fe’i sefydlwyd tua 73–77 OC, fe’i hadnewyddwyd efallai i garsiwn llai tua "
   "100–120 OC, a’i gadael tua 120–130 OC neu’n gynt. Cafwyd pum carreg arysgrifedig, dwy’n cofnodi gwaith y llengoedd a "
   "dwy’n dangos presenoldeb y Cohors II Asturum, uned o 500 o wŷr meirch. Mae baddondy wedi’i gloddio, o’r math ‘rhes’ "
   "o’r ganrif gyntaf ag ystafell boeth yn ei ben gogleddol, tua 100m i’r de o’r gaer, ger ffynnon helaeth.",
   _SAM + "1888")

_s("cb36-cadw-vicus", "Cadw", "Cadw", "Roman Roads and Vicus W of Llanio Roman Fort: scheduled monument CD120, full report",
   *_CADW,
   "Reference CD120; Ceredigion, community of Llanddewi Brefi. Buried features and earthworks of the vicus west of the "
   "fort, known from air photography, limited excavation and partial geophysical survey; the main features, seen as "
   "parch marks in dry seasons, are a road running north-south and another from the west gate of the fort that joins "
   "it. Around this junction grew a substantial settlement outside the walls, with several phases of timber buildings "
   "and some industrial work; founded in the AD 70s and abandoned by AD 130 at the latest.",
   "Cyfeirnod CD120; Ceredigion, cymuned Llanddewi Brefi. Olion claddedig a gwrthgloddiau’r vicus i’r gorllewin o’r "
   "gaer, a wyddys o awyrluniau, cloddio cyfyngedig ac arolwg geoffisegol rhannol; y prif olion, a welir fel olion "
   "crasu mewn tymhorau sych, yw ffordd yn rhedeg o’r gogledd i’r de ac un arall o borth gorllewinol y gaer sy’n ymuno "
   "â hi. O gwmpas y gyffordd tyfodd anheddiad sylweddol y tu allan i’r muriau, gyda sawl cyfnod o adeiladau pren a "
   "pheth gwaith diwydiannol; fe’i sefydlwyd yn y 70au OC a’i adael erbyn 130 OC fan bellaf.",
   _SAM + "2569")

_s("cb36-meyrick-llanio", "Meyrick 1808", "Meyrick 1808",
   "The History and Antiquities of the County of Cardigan: Introduction pp. xi–xii; Tregaron, pp. 247, 251; Llanio, "
   "pp. 272–273", *_MEYRICK_TL,
   "Introduction p. xi: ‘The city of Loventium was the only one in Cardiganshire, and that occupied the site of the "
   "present Llanio issav, and Llanio uchav’; one field ‘is still called by the natives Cae’r Castell, or The Field of "
   "the Castle, and in this the foundation of a Roman building was discovered 150 feet in length, and 72 feet in "
   "breadth’; the road called Sarn Helen ran through it from Carmarthen to Penallt near Machynlleth, ‘about 30 feet in "
   "breadth’, stone sides and a gravel centre. p. xii: on Sarn Helen between Carmarthen and Llanio are several tumuli, "
   "and ‘Tommen Llanio might also have been one of these, as no mention is made of it as a Welsh or Norman castle in "
   "the ancient Welsh records. This tumulus is moated.’ p. 247: Leland says ‘The chefe town of Pennarth Lordship being "
   "in Cairdiganshire is Tregaron.’ p. 251 (Tregaron parish): ‘in this parish is Tommen Llanio, a moated tumulus, but "
   "whether erected by the Romans, or of later date; whether for the purpose of defence or burial, it is impossible now "
   "to determine’. pp. 272–273: Llanio, ‘now the property of Colonel Johnes, of Havod’, divided into Llanio issav and "
   "Llanio uchav, was the Roman station on Sarn Helen; coins and culinary utensils dug up; three inscribed stones built "
   "into the walls of two cottages; ‘Almost the whole of this place is covered with the fragments of the finest brick’; "
   "a large piece of lead dug up there weighed sixteen pounds when melted; a field south-east of the farmhouse, ‘Caer "
   "Castell’, still held the foundations of buildings.",
   "Cyflwyniad t. xi: Loventium oedd yr unig ddinas yn sir Aberteifi, ar safle Llanio-isaf a Llanio-uchaf heddiw; "
   "gelwir un cae o hyd yn Gae’r Castell, a chafwyd ynddo sylfaen adeilad Rhufeinig 150 troedfedd o hyd a 72 troedfedd "
   "o led; rhedai’r ffordd o’r enw Sarn Helen drwyddo o Gaerfyrddin i Benallt ger Machynlleth, tua 30 troedfedd o led, "
   "ag ochrau carreg a chanol o raean. t. xii: ar Sarn Helen rhwng Caerfyrddin a Llanio mae sawl tomen, ac ‘efallai mai "
   "un o’r rhain oedd Tommen Llanio hefyd, gan nad oes sôn amdani fel castell Cymreig na Normanaidd yn yr hen gofnodion "
   "Cymreig. Mae ffos o gwmpas y domen hon.’ t. 247: dywed Leland mai Tregaron yw prif dref Arglwyddiaeth Pennardd yn sir "
   "Aberteifi. t. 251 (plwyf Tregaron): ‘yn y plwyf hwn mae Tommen Llanio, tomen â ffos o’i chwmpas’, ond ni ellir "
   "penderfynu mwyach ai’r Rhufeiniaid a’i cododd ai rhywrai diweddarach, nac ai i amddiffyn ynteu i gladdu. tt. "
   "272–273: Llanio, ‘eiddo’r Cyrnol Johnes o’r Hafod’, wedi’i rannu’n Llanio-isaf a Llanio-uchaf, oedd yr orsaf "
   "Rufeinig ar Sarn Helen; codwyd darnau arian a llestri coginio; mae tair carreg arysgrifedig wedi’u gosod yn waliau "
   "dau fwthyn; mae darnau o’r brics gorau dros bron yr holl le; pwysai talp mawr o blwm a gloddiwyd yno un pwys ar "
   "bymtheg wedi’i doddi; roedd sylfeini adeiladau o hyd mewn cae i’r de-ddwyrain o’r ffermdy, ‘Caer Castell’.",
   _MEYRICK_TL_URL)

_s("cb36-lloyd-llanio", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. I, pp. 39 and 74: the fort of Llanio", *_LLOYD,
   "p. 39: Ptolemy’s Luentinum ‘is further supposed to be Llanio in Cardiganshire’. p. 74: a road ran south from Cefn "
   "Caer into Cardiganshire which, from the Wyre onwards, is clearly traceable and bears the name of Sarn Helen; ‘At the "
   "passage of the Teifi it was guarded by the fort of Llanio’, which may be the Luentinum of Ptolemy; the ground is now "
   "partly occupied by the farmhouse and buildings of Llanio Isaf; four inscriptions dug out of the ruins point to a "
   "military site, and one mentions, as does the inscription in the wall of Llanddewi Brefi church, ‘which is not far "
   "off’, the second cohort of Astures, a body of Spanish auxiliaries.",
   "t. 39: tybir hefyd mai Llanio yn sir Aberteifi yw Luentinum Ptolemi. t. 74: rhedai ffordd tua’r de o Gefn Caer i "
   "sir Aberteifi sydd, o afon Wyre ymlaen, i’w holrhain yn eglur ac sy’n dwyn yr enw Sarn Helen; wrth groesi Teifi fe’i "
   "gwarchodid gan gaer Llanio, a all fod yn Luentinum Ptolemi; mae ffermdy ac adeiladau Llanio Isaf ar ran o’r tir "
   "heddiw; mae pedair arysgrif a gloddiwyd o’r adfeilion yn dangos safle milwrol, ac mae un, fel yr arysgrif yn wal "
   "eglwys Llanddewi Brefi gerllaw, yn sôn am ail gohort yr Astwriaid, mintai o filwyr cynorthwyol o Sbaen.",
   _LLOYD1_URL)

_s("cb36-lewis-brefi", "Lewis 1849", "Lewis 1849", "A Topographical Dictionary of Wales: Llandewy-Brevi", *_LEWIS,
   "Llandewy-Brevi (Llan-Ddewi-Brefi), a parish in the union of Tregaron, comprising townships in the Upper division "
   "and, in the Lower division of the hundred of Penarth, the chapelries of Blaen-Penal and Gartheli and the townships "
   "of Cugian, Gwynvil and Llanio; 2,591 people; crossed by the Teivy and the road from Lampeter to Tregaron; named from "
   "its church of St David; ‘a memorable convocation of the fathers of the Christian Church was held in 519’, presided "
   "over by St David; a college founded here by Thomas Beck, Bishop of St David’s, for a precentor and twelve "
   "prebendaries, which lasted till the Dissolution; the church, on an eminence said to be the spot where the saint "
   "stood while preaching, a spacious structure with a massive square tower.",
   "Llandewy-Brevi (Llanddewi Brefi), plwyf yn undeb Tregaron, yn cynnwys trefgorddau yn y rhaniad Uchaf ac, yn rhaniad "
   "Isaf cantref (hundred) Penarth, gapelyddiaethau Blaenpennal a Gartheli a threfgorddau Cugian, Gwynfil a Llanio; 2,591 "
   "o bobl; mae Teifi a’r ffordd o Lanbedr i Dregaron yn ei groesi; fe’i henwyd o’i eglwys i Ddewi Sant; cynhaliwyd "
   "cymanfa nodedig o dadau’r Eglwys Gristnogol yno yn 519, a Dewi yn llywyddu; sefydlwyd coleg yno gan Thomas "
   "Beck, Esgob Tyddewi, i gantor a deuddeg prebendari, a barhaodd hyd y Diddymiad; yr eglwys, ar godiad tir y dywedir "
   "mai yno y safai’r sant wrth bregethu, yn adeilad eang â thŵr sgwâr cadarn.",
   _BHO + "pp524-536")

_s("cb36-ac-1878", "Archaeologia Cambrensis", "Archaeologia Cambrensis",
   "‘Lampeter Meeting. Report’, Archaeologia Cambrensis, 4th series, vol. IX (1878), pp. 351 and 353",
   "Cambrian Archaeological Association (London, 1878); Internet Archive",
   "Cymdeithas Hynafiaethau Cymru (Llundain, 1878); Internet Archive",
   "p. 351: on the Friday of the Lampeter meeting, August 1878, two parties went out, both taking in Llanio. p. 353: ‘At "
   "Llanio traces could be seen of portions of the Roman camp, Loventium, and in all directions pieces of Roman brick "
   "and mortar; but much excavation will have to be done before any satisfactory account can be given of it. In the "
   "walls of the farmhouse and outbuildings the Roman inscriptions, OVERIONI and COH. II. (AUG.?), were examined.’",
   "t. 351: ar ddydd Gwener cyfarfod Llanbedr, Awst 1878, aeth dwy fintai allan, a’r ddwy’n ymweld â Llanio. t. 353: yn "
   "Llanio roedd olion rhannau o’r gwersyll Rhufeinig, Loventium, i’w gweld, a darnau o frics a morter Rhufeinig ym "
   "mhobman, ond byddai angen llawer o gloddio cyn y gellid rhoi hanes boddhaol ohono; archwiliwyd yr arysgrifau "
   "Rhufeinig OVERIONI a COH. II. (AUG.?) yn waliau’r ffermdy a’r tai allan.",
   _AO + "sim_archaeologia-cambrensis_1878-10_9_36")

LONG["tomen-llanio"] = _page([
    ("Tomen Llanio is a castle mound of the Middle Ages in the valley of the Teifi, in the parish of Llanddewi Brefi in Ceredigion. It rises about seven metres from a ringing ditch, and Cadw protects it as a monument of national importance.[[cite:cb36-cadw-tomen]] It stands in old Roman country, near the fort at Llanio that guarded the crossing of the Teifi on the road called Sarn Helen, and in the Middle Ages it lay in Pennardd, the commote of Ceredigion that took in Tregaron, Llanddewi Brefi and Strata Florida.[[cite:cb36-lloyd-llanio,cf-uaer-lloyd-ch8]] Its story is the story of that ground, from the soldiers of Rome to the princes of Deheubarth.",
     "Twmpath castell o’r Oesoedd Canol yn nyffryn Teifi yw Tomen Llanio, ym mhlwyf Llanddewi Brefi yng Ngheredigion. Mae’n codi tua saith metr o ffos o’i chwmpas, ac mae Cadw yn ei gwarchod fel heneb o bwysigrwydd cenedlaethol.[[cite:cb36-cadw-tomen]] Saif mewn hen wlad Rufeinig, ger y gaer yn Llanio a warchodai’r groesfan dros Deifi ar y ffordd a elwir Sarn Helen, ac yn yr Oesoedd Canol roedd ym Mhennardd, cwmwd yng Ngheredigion a gynhwysai Dregaron, Llanddewi Brefi ac Ystrad Fflur.[[cite:cb36-lloyd-llanio,cf-uaer-lloyd-ch8]] Hanes y tir hwnnw yw ei hanes hi, o filwyr Rhufain hyd dywysogion Deheubarth."),
    ("|| Stands | In the Teifi valley, community of Llanddewi Brefi, about a mile and a half north-east of the Roman fort at Llanio[[cite:cb36-cadw-tomen,cb36-cadw-bremia]]",
     "|| Saif | Yn nyffryn Teifi, cymuned Llanddewi Brefi, tua milltir a hanner i’r gogledd-ddwyrain o’r gaer Rufeinig yn Llanio[[cite:cb36-cadw-tomen,cb36-cadw-bremia]]"),
    ("|| Kind | A motte, about 15 metres across and 7 metres high, with a ditch[[cite:cb36-cadw-tomen]]",
     "|| Math | Mwnt, tua 15 metr ar draws a 7 metr o uchder, â ffos[[cite:cb36-cadw-tomen]]"),
    ("|| Commote | Pennardd, in Uwch Aeron, Ceredigion[[cite:cf-uaer-lloyd-ch8]]",
     "|| Cwmwd | Pennardd, yn Uwch Aeron, Ceredigion[[cite:cf-uaer-lloyd-ch8]]"),
    ("|| Protected | A scheduled monument (Cadw CD022), since 1931[[cite:cb36-cadw-tomen]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw CD022), ers 1931[[cite:cb36-cadw-tomen]]"),
    ("## A Castle Mound Above the Teifi",
     "## Twmpath Castell Uwchben Teifi"),
    ("The mound is round, about 15 metres across and about 7 metres high, and its top is flat. A ditch about a metre deep runs all round its foot. Cadw explains that a motte of this kind is a great heaped mound of soil and stone, ringed by a wet or dry ditch, with a tower of timber or stone on its summit. Many mottes had a bailey, a yard below the mound fenced with its own bank and ditch, but no bailey can be seen at Tomen Llanio, and Cadw judges that it never had one. The flat top was the castle: a timber tower on a high, steep mound, looking out over the river meadows of the Teifi.[[cite:cb36-cadw-tomen]]",
     "Mae’r twmpath yn grwn, tua 15 metr ar draws a thua 7 metr o uchder, ac mae ei ben yn wastad. Mae ffos tua metr o ddyfnder yn rhedeg o gwmpas ei droed i gyd. Eglura Cadw mai twmpath mawr o bridd a cherrig yw mwnt o’r fath, gyda ffos wlyb neu sych o’i gwmpas a thŵr o bren neu garreg ar ei ben. Roedd beili gan lawer o fwntiau, buarth islaw’r twmpath â’i glawdd a’i ffos ei hun, ond nid oes beili i’w weld yn Nhomen Llanio, a barn Cadw yw na fu un erioed. Y pen gwastad oedd y castell: tŵr pren ar dwmpath uchel, serth, yn edrych dros ddolydd Teifi.[[cite:cb36-cadw-tomen]]"),
    ("The mound was scheduled as an ancient monument on 1 April 1931. Cadw’s report dates it to the medieval period, between about 1066 and 1540, and records it as well preserved, an important relic of the medieval landscape. The scheduled area takes in the ground around the mound as well, for Cadw records that the mound keeps significant archaeological evidence, of its buildings and of its undisturbed layers, beneath the turf. Cadw values it for what it can still teach about the way castles were built and held in the Middle Ages, and on its grid references the mound stands about a mile and a half north-east of the Roman fort that gives it its name.[[cite:cb36-cadw-tomen,cb36-cadw-bremia]]",
     "Cofrestrwyd y twmpath yn heneb ar 1 Ebrill 1931. Mae adroddiad Cadw yn ei ddyddio i’r cyfnod canoloesol, rhwng tua 1066 a 1540, ac yn ei gofnodi mewn cyflwr da, yn grair pwysig o’r dirwedd ganoloesol. Mae’r ardal gofrestredig yn cynnwys y tir o gwmpas y twmpath hefyd, gan fod Cadw yn cofnodi bod y twmpath yn cadw tystiolaeth archaeolegol bwysig, o’i adeiladau ac o’i haenau cyfan, dan y dywarchen. Mae Cadw yn ei gwerthfawrogi am yr hyn y gall ei ddysgu o hyd am y modd y codid ac y delid cestyll yn yr Oesoedd Canol, ac yn ôl ei gyfeirnodau grid saif y twmpath tua milltir a hanner i’r gogledd-ddwyrain o’r gaer Rufeinig sy’n rhoi iddo’i enw.[[cite:cb36-cadw-tomen,cb36-cadw-bremia]]"),
    ("## Bremia, the Roman Fort at Llanio",
     "## Bremia, y Gaer Rufeinig yn Llanio"),
    ("Long before the mound was raised, Llanio was a place of soldiers. The Roman road called Sarn Helen ran south from Cefn Caer into Ceredigion, and J. E. Lloyd wrote that ‘at the passage of the Teifi it was guarded by the fort of Llanio’.[[cite:cb36-lloyd-llanio]] Cadw’s record names the fort Bremia. It stood on a gravel terrace above the northern edge of the Teifi’s flood plain, a near-square enclosure with rounded corners, about 130 metres across, facing south-east towards the river crossing. It was built about AD 73 to 77, refitted perhaps for a smaller garrison about AD 100 to 120, and left about AD 120 to 130.[[cite:cb36-cadw-bremia]]",
     "Ymhell cyn codi’r twmpath, roedd Llanio yn lle milwyr. Rhedai’r ffordd Rufeinig a elwir Sarn Helen tua’r de o Gefn Caer i Geredigion, ac ysgrifennodd J. E. Lloyd fod caer Llanio yn ei gwarchod wrth groesi Teifi.[[cite:cb36-lloyd-llanio]] Mae cofnod Cadw yn enwi’r gaer yn Bremia. Safai ar deras graean uwchben ymyl ogleddol gorlifdir Teifi, lloc bron yn sgwâr â chorneli crwn, tua 130 metr ar draws, yn wynebu’r de-ddwyrain tua’r groesfan. Fe’i codwyd tua 73 i 77 OC, fe’i hadnewyddwyd efallai i garsiwn llai tua 100 i 120 OC, a’i gadael tua 120 i 130 OC.[[cite:cb36-cadw-bremia]]"),
    ("Five inscribed stones have been found at Llanio. Two record the work of the legions, and two name the Second Cohort of Asturians, a cavalry unit 500 strong, raised in Spain.[[cite:cb36-cadw-bremia,cb36-lloyd-llanio]] One of these stones was seen built into a cottage wall at Llanio in or before 1806, later set upside down in the barn doorway at Llanio-isaf, and is now in the National Museum in Cardiff.[[cite:t3e-rib-407]] About 100 metres south of the fort, by a strong spring, lay its bath-house, a row of rooms with the hot room at the northern end. West of the fort, where a road from its west gate met a road running north and south, a busy settlement of timber buildings grew up, with workshops of its own, and it lasted as long as the fort it served.[[cite:cb36-cadw-bremia,cb36-cadw-vicus]]",
     "Cafwyd pum carreg arysgrifedig yn Llanio. Mae dwy’n cofnodi gwaith y llengoedd, a dwy’n enwi Ail Gohort yr Astwriaid, uned o 500 o wŷr meirch, a godwyd yn Sbaen.[[cite:cb36-cadw-bremia,cb36-lloyd-llanio]] Gwelwyd un o’r cerrig hyn wedi’i gosod mewn wal bwthyn yn Llanio yn 1806 neu cyn hynny, yn ddiweddarach wyneb i waered yn nrws ysgubor Llanio-isaf, ac mae bellach yn yr Amgueddfa Genedlaethol yng Nghaerdydd.[[cite:t3e-rib-407]] Tua 100 metr i’r de o’r gaer, ger ffynnon gref, roedd ei baddondy, rhes o ystafelloedd â’r ystafell boeth yn y pen gogleddol. I’r gorllewin o’r gaer, lle cyfarfu ffordd o’i phorth gorllewinol â ffordd yn rhedeg o’r gogledd i’r de, tyfodd anheddiad prysur o adeiladau pren, â’i weithdai ei hun, a pharhaodd cyhyd â’r gaer a wasanaethai.[[cite:cb36-cadw-bremia,cb36-cadw-vicus]]"),
    ("## What the Old Writers Saw",
     "## Yr Hyn a Welodd yr Hen Awduron"),
    ("The antiquaries of Ceredigion knew Llanio well. Edward Lhuyd recorded Roman coins, bricks and pottery at Cae’r Castell, east of Llanio-isaf, late in the 17th century.[[cite:cb36-cadw-bremia]] Samuel Rush Meyrick, in his history of the county in 1808, called the place Loventium and wrote that in Cae’r Castell, ‘the Field of the Castle’, the foundation of a Roman building 150 feet long and 72 feet wide had been found. Llanio then belonged to Colonel Johnes of Hafod. Coins and kitchen vessels had been dug up there, three inscribed stones were built into the walls of two cottages, and ‘almost the whole of this place is covered with the fragments of the finest brick’. A lump of lead found in one field weighed sixteen pounds when it was melted.[[cite:cb36-meyrick-llanio]]",
     "Roedd hynafiaethwyr Ceredigion yn adnabod Llanio’n dda. Cofnododd Edward Lhuyd ddarnau arian, brics a chrochenwaith Rhufeinig yng Nghae’r Castell, i’r dwyrain o Lanio-isaf, ar ddiwedd yr 17eg ganrif.[[cite:cb36-cadw-bremia]] Galwodd Samuel Rush Meyrick, yn ei hanes y sir yn 1808, y lle yn Loventium, ac ysgrifennodd fod sylfaen adeilad Rhufeinig 150 troedfedd o hyd a 72 troedfedd o led wedi’i chael yng Nghae’r Castell. Eiddo’r Cyrnol Johnes o’r Hafod oedd Llanio bryd hynny. Codwyd darnau arian a llestri cegin yno, roedd tair carreg arysgrifedig yn waliau dau fwthyn, ac roedd darnau o’r brics gorau dros bron yr holl le. Pwysai talp o blwm a gafwyd mewn un cae un pwys ar bymtheg wedi’i doddi.[[cite:cb36-meyrick-llanio]]"),
    ("Meyrick also described the mound. He called it ‘Tommen Llanio, a moated tumulus’, and placed it in the parish of Tregaron. He wondered whether the Romans had raised it beside their road, and noted that ‘no mention is made of it as a Welsh or Norman castle in the ancient Welsh records’.[[cite:cb36-meyrick-llanio]] Samuel Lewis, in 1849, recorded it in the same parish as an artificial mound ringed by a moat, without naming a builder.[[cite:f18b-lewis-tregaron]] In August 1878 the Cambrian Archaeological Association, meeting at Lampeter, came to Llanio, saw the Roman brick and mortar lying ‘in all directions’, and read the inscriptions OVERIONI and COH. II in the walls of the farmhouse.[[cite:cb36-ac-1878]] The mound’s own question was settled by the surveyors of the 20th century: Cadw records Tomen Llanio as a motte of the medieval period, a castle.[[cite:cb36-cadw-tomen]]",
     "Disgrifiodd Meyrick y twmpath hefyd. Fe’i galwodd yn ‘Tommen Llanio, a moated tumulus’, tomen â ffos o’i chwmpas, a’i osod ym mhlwyf Tregaron. Holodd ai’r Rhufeiniaid a’i cododd wrth eu ffordd, a nododd nad oes sôn amdani fel castell Cymreig na Normanaidd yn yr hen gofnodion Cymreig.[[cite:cb36-meyrick-llanio]] Yn 1849 cofnododd Samuel Lewis y twmpath yn yr un plwyf fel twmpath a godwyd gan ddyn â ffos o’i gwmpas, heb enwi neb a’i cododd.[[cite:f18b-lewis-tregaron]] Ym mis Awst 1878 daeth Cymdeithas Hynafiaethau Cymru, yn ei chyfarfod yn Llanbedr Pont Steffan, i Lanio, gweld y brics a’r morter Rhufeinig ym mhobman, a darllen yr arysgrifau OVERIONI a COH. II yn waliau’r ffermdy.[[cite:cb36-ac-1878]] Atebwyd cwestiwn y twmpath ei hun gan arolygwyr yr 20fed ganrif: mae Cadw yn cofnodi Tomen Llanio yn fwnt o’r cyfnod canoloesol, yn gastell.[[cite:cb36-cadw-tomen]]"),
    ("## Pennardd, the Commote Above Aeron",
     "## Pennardd, y Cwmwd Uwch Aeron"),
    ("In the Middle Ages Ceredigion was a land of ten commotes, and each commote had its own llys, the court where its lord received the dues of its people. J. E. Lloyd wrote that ‘the south-eastern angle of Ceredigion belonged to the commote of Pennardd, an extensive region which took in Tregaron, Llanddewi Brefi and the site of the future abbey of Strata Florida’. With its neighbours it was counted in Uwch Aeron, the part of Ceredigion above the river Aeron.[[cite:cf-uaer-lloyd-ch8]] The name lasted long after the princes. The antiquary John Leland, in the reign of Henry VIII, wrote that ‘the chefe town of Pennarth Lordship being in Cairdiganshire is Tregaron’, and in 1849 the township of Llanio still lay in the Lower division of the hundred of Penarth.[[cite:cb36-meyrick-llanio,cb36-lewis-brefi]]",
     "Yn yr Oesoedd Canol roedd Ceredigion yn wlad o ddeg cwmwd, a llys gan bob cwmwd, lle derbyniai ei arglwydd daliadau ei bobl. Ysgrifennodd J. E. Lloyd mai i gwmwd Pennardd y perthynai cornel de-ddwyreiniol Ceredigion, bro eang a gynhwysai Dregaron, Llanddewi Brefi a safle abaty Ystrad Fflur a oedd i ddod. Gyda’i gymdogion fe’i cyfrifid yn Uwch Aeron, y rhan o Geredigion uwchlaw afon Aeron.[[cite:cf-uaer-lloyd-ch8]] Parhaodd yr enw ymhell wedi’r tywysogion. Ysgrifennodd yr hynafiaethydd John Leland, yn nheyrnasiad Harri VIII, mai Tregaron oedd prif dref Arglwyddiaeth Pennardd yn sir Aberteifi, ac yn 1849 roedd trefgordd Llanio o hyd yn rhaniad Isaf cantref Penarth.[[cite:cb36-meyrick-llanio,cb36-lewis-brefi]]"),
    ("The most famous place in Pennardd was Llanddewi Brefi. Lloyd wrote that it was known through the length and breadth of Wales as the place where the hill of Brefi rose beneath the feet of Dewi Sant and made a pulpit from which he spoke to the synod and the crowds gathered there. The clas founded there was a daughter house of St Davids, and Llanddewi, with the moorland above it, became a manor and forest of the bishop.[[cite:cf-uaer-lloyd-ch8]] Thomas Bek, Bishop of St Davids, founded a college at Llanddewi Brefi in 1287, and Samuel Lewis recorded that it was for a precentor and twelve prebendaries and lasted until the Dissolution.[[cite:g6c7-dwb-bek,cb36-lewis-brefi]]",
     "Y lle enwocaf ym Mhennardd oedd Llanddewi Brefi. Ysgrifennodd Lloyd ei fod yn hysbys drwy Gymru benbaladr fel y lle y cododd bryn Brefi dan draed Dewi Sant gan ffurfio pulpud y llefarodd ohono wrth y synod a’r tyrfaoedd a ymgasglodd yno. Merch-dŷ i Dyddewi oedd y clas a sefydlwyd yno, a daeth Llanddewi, gyda’r rhostir uwch ei ben, yn faenor a fforest i’r esgob.[[cite:cf-uaer-lloyd-ch8]] Sefydlodd Thomas Bek, Esgob Tyddewi, goleg yn Llanddewi Brefi yn 1287, a chofnododd Samuel Lewis ei fod i gantor a deuddeg prebendari ac iddo barhau hyd y Diddymiad.[[cite:g6c7-dwb-bek,cb36-lewis-brefi]]"),
    ("## The Princes of Deheubarth in the Teifi Valley",
     "## Tywysogion Deheubarth yn Nyffryn Teifi"),
    ("For some 400 years Ceredigion was ruled by the line of Ceredig, and in the age of the castles the valley of the Teifi was fought over again and again.[[cite:cf-uaer-lloyd-ch8]] In 1137 Owain Gwynedd and his brother Cadwaladr came into Ceredigion by the eastern route and destroyed in turn the Norman castles of Ystrad Meurig, Lampeter and Castell Hywel, then crossed the Teifi and took Carmarthen. In 1150 Cadell, Maredudd and Rhys, the sons of Gruffudd ap Rhys, took all of Ceredigion south of the Aeron, and in 1151 they won most of the north as well and secured it by rebuilding Ystrad Meurig. With that, Ceredigion was won back for the house of Deheubarth, the house of the Lord Rhys.[[cite:cf-uaer-lloyd-v2]]",
     "Am ryw 400 mlynedd llinach Ceredig a lywodraethai Geredigion, ac yn oes y cestyll ymladdwyd dros ddyffryn Teifi dro ar ôl tro.[[cite:cf-uaer-lloyd-ch8]] Yn 1137 daeth Owain Gwynedd a’i frawd Cadwaladr i Geredigion ar hyd y ffordd ddwyreiniol a dinistrio fesul un gestyll Normanaidd Ystrad Meurig, Llanbedr Pont Steffan a Chastell Hywel, cyn croesi Teifi a chipio Caerfyrddin. Yn 1150 cymerodd Cadell, Maredudd a Rhys, meibion Gruffudd ap Rhys, holl Geredigion i’r de o Aeron, ac yn 1151 enillasant y rhan fwyaf o’r gogledd hefyd a’i ddiogelu drwy ailgodi Ystrad Meurig. Felly enillwyd Ceredigion yn ôl i dŷ Deheubarth, tŷ’r Arglwydd Rhys.[[cite:cf-uaer-lloyd-v2]]"),
    ("A century later Pennardd had a lord of that house. About 1240, Lloyd records, the princes of Deheubarth were Maelgwn Fychan of Is Aeron, Maredudd ab Owain of Uwch Aeron and Rhys Mechyll of Dinefwr, and Maredudd held the commotes of Geneu’r Glyn, Is Coed, Gwynionydd, Mabwynion and Pennardd. In December 1256 Llywelyn ap Gruffudd won the lands about Llanbadarn and gave them to Maredudd ab Owain, who took Llywelyn as his lord for that grant and for the cantref of Buellt.[[cite:pt1224e-lloyd-uwchaeron]] His children kept the learning of the Cymry alive: his son Gruffudd and his daughter Efa had Latin and Old French prose works put into Cymraeg. After Maredudd’s death in 1265 his three sons, Owain, Gruffudd and Cynan, shared his lands south of the Ystwyth.[[cite:bk3b-dwb-rhydderch,pt1224e-lloyd-uwchaeron]]",
     "Ganrif yn ddiweddarach roedd gan Bennardd arglwydd o’r tŷ hwnnw. Tua 1240, yn ôl Lloyd, tywysogion Deheubarth oedd Maelgwn Fychan o Is Aeron, Maredudd ab Owain o Uwch Aeron a Rhys Mechyll o Ddinefwr, a daliai Maredudd gymydau Genau’r Glyn, Is Coed, Gwynionydd, Mabwynion a Phennardd. Ym mis Rhagfyr 1256 enillodd Llywelyn ap Gruffudd y tiroedd o gwmpas Llanbadarn a’u rhoi i Faredudd ab Owain, a gydnabu Lywelyn yn arglwydd iddo am y rhodd honno ac am gantref Buellt.[[cite:pt1224e-lloyd-uwchaeron]] Cadwodd ei blant ddysg y Cymry yn fyw: trefnodd ei fab Gruffudd a’i ferch Efa fod gweithiau rhyddiaith Lladin a Hen Ffrangeg yn cael eu troi i’r Gymraeg. Wedi marw Maredudd yn 1265 rhannodd ei dri mab, Owain, Gruffudd a Chynan, ei diroedd i’r de o Ystwyth.[[cite:bk3b-dwb-rhydderch,pt1224e-lloyd-uwchaeron]]"),
    ("## Tomen Llanio Today",
     "## Tomen Llanio Heddiw"),
    ("Tomen Llanio still stands in the fields of the Teifi valley, a flat-topped mound about seven metres high inside its ditch, in the community of Llanddewi Brefi.[[cite:cb36-cadw-tomen]] Within a few miles lie Tregaron, the old chief town of Pennardd, the church of Dewi at Llanddewi Brefi, and the grass-grown lines of the fort where the Asturian horsemen kept the crossing of the river.[[cite:cb36-meyrick-llanio,cb36-lewis-brefi,cb36-cadw-bremia]] The mound has outlasted the records that might have named its builder, yet it stands in one of the oldest-settled corners of Ceredigion, a castle of the commote of Pennardd that has kept its place above the Teifi since the Middle Ages, protected now as a monument of national importance.[[cite:cb36-meyrick-llanio,cb36-cadw-tomen]]",
     "Saif Tomen Llanio o hyd yng nghaeau dyffryn Teifi, twmpath pen-gwastad tua saith metr o uchder o fewn ei ffos, yng nghymuned Llanddewi Brefi.[[cite:cb36-cadw-tomen]] O fewn ychydig filltiroedd mae Tregaron, hen brif dref Pennardd, eglwys Dewi yn Llanddewi Brefi, a llinellau glaswelltog y gaer lle cadwai’r marchogion o Astwria’r groesfan dros yr afon.[[cite:cb36-meyrick-llanio,cb36-lewis-brefi,cb36-cadw-bremia]] Mae’r twmpath wedi goroesi’r cofnodion a allai fod wedi enwi’r sawl a’i cododd, ac eto saif yn un o gorneli hynaf eu hanheddu yng Ngheredigion, castell o gwmwd Pennardd sydd wedi cadw ei le uwchben Teifi ers yr Oesoedd Canol, a’i warchod heddiw fel heneb o bwysigrwydd cenedlaethol.[[cite:cb36-meyrick-llanio,cb36-cadw-tomen]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-llanddewibrefi.html | Llanddewi Brefi",
     "-> place-llanddewibrefi.html | Llanddewi Brefi"),
    ("-> event-the-synod-at-llanddewi-brefi.html | The Synod at Llanddewi Brefi",
     "-> event-the-synod-at-llanddewi-brefi.html | Synod Llanddewi Brefi"),
    ("-> place-cantref-uwch-aeron.html | The Cantref of Uwch Aeron",
     "-> place-cantref-uwch-aeron.html | Cantref Uwch Aeron"),
    ("-> town-tregaron.html | Tregaron",
     "-> town-tregaron.html | Tregaron"),
    ("-> event-sarn-helen.html | Sarn Helen",
     "-> event-sarn-helen.html | Sarn Helen"),
    ("-> era-roman.html | Roman Wales",
     "-> era-roman.html | Cymru Rufeinig"),
    ("-> place-strataflorida.html | Strata Florida Abbey",
     "-> place-strataflorida.html | Abaty Ystrad Fflur"),
    ("-> place-ystrad-meurig-castle.html | Ystrad Meurig Castle",
     "-> place-ystrad-meurig-castle.html | Castell Ystrad Meurig"),
    ("-> place-lampeter-castle.html | Lampeter Castle",
     "-> place-lampeter-castle.html | Castell Llanbedr Pont Steffan"),
    ("-> person-dewi-sant.html | Dewi Sant",
     "-> person-dewi-sant.html | Dewi Sant"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys",
     "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd"),
])

# ---------- tomen-y-bala ----------
# ---------- tomen-y-bala ----------
# ---------- Tomen y Bala (fragment for src/place_long_castle_b36.py; uses the b35 helpers _s, _page, _AO, _SAM, _CADW,
# _LLOYD, _PENNANT). New place "tomen-y-bala", the castle mound in the town of Bala in Penllyn. No place, LONG, GROW or
# ADD entry existed before, so nothing old is taken out. New sources, prefix cb36-, each opened and read on
# 30 December 2026: Cadw scheduled-monument full report ME016 (record 283); Royal Commission, Inventory of Merioneth
# (1921), Parish of Bala, nos. 1 and 3, pp. 1-2; Brut y Tywysogion, ed. Williams ab Ithel (1860), pp. 257-259;
# Pennant, Tours in Wales, ed. Rhys (1883), vol. II pp. 204-208.
# Older keys reused for what their notes say: cb25-lloyd-1202, cb25-lloyd-penllyn, sd16a7-lloyd2-1202, cf-penl-lloyd-ch8,
# cf-penl-lloyd-v2, cf-penl-brut, cf-penl-bowen, cf-penl-lewis-llanfor, cf-penl-lewis-llandderfel, g2a-dwb-llywelyn,
# g23-lewis-bala, f12b-lewis-bala, f16a-lewis-bala.
# Left out: Pennant's and Lewis's belief that the mound was Roman is told only as their view (Cadw and the Royal
# Commission show a medieval motte); Lewis's charter date of 1311 (the Royal Commission, after E. A. Lewis, gives about
# 1310 for the founding and 1324 for the free-borough charter); the Commission's remark on the settlers of the borough
# and on wild animals; Pennant's notes on Einion de Stanedon and Walter de Manny; the 1324 Mallwyd inquisition held at Bala.

_s("cb36-cadw-bala", "Cadw", "Cadw", "Tomen y Bala Castle Mound: scheduled monument ME016, full report", *_CADW,
   "Reference ME016, ‘Tomen y Bala Castle Mound’; Gwynedd, community of Bala; easting 292804, northing 336093; "
   "Defence, motte, medieval. A motte is a large conical or pyramidal mound of soil and/or stone, usually surrounded "
   "by a wet or dry ditch, and surmounted by a tower of timber or stone; here the evidence for a surrounding ditch and "
   "bailey, if the latter existed, has been lost beneath the later development of the town of Bala. The motte is 40m "
   "in diameter and 8m high, with a level summit approximately 16.5m across. The castle can be associated with a manor "
   "or llys, a princely court of Penllyn commote. Its conquest is recorded in 1202 and it may have remained active into "
   "the thirteenth century. Edward I was present at Bala in 1284. In about 1310 a borough was laid out south-west of "
   "the motte, though by the early fifteenth century a garrison was present in the town with no mention of the castle. "
   "The monument is of national importance for its potential to enhance knowledge of medieval settlement and defence; "
   "the structure may contain information on chronology and building techniques.",
   "Cyfeirnod ME016, ‘Tomen y Bala Castle Mound’; Gwynedd, cymuned y Bala; dwyreiniad 292804, gogleddiad 336093; "
   "Amddiffyn, mwnt, canoloesol. Twmpath mawr conigol neu byramidaidd o bridd a/neu gerrig yw mwnt, â ffos wlyb neu "
   "sych o’i gwmpas fel arfer, a thŵr o bren neu garreg ar ei ben; yma collwyd olion y ffos ac unrhyw feili dan "
   "ddatblygiad diweddarach tref y Bala. Mae’r mwnt yn 40m ar draws ac 8m o uchder, a’i ben gwastad tua 16.5m ar "
   "draws. Gellir cysylltu’r castell â maenor neu lys, llys tywysogaidd cwmwd Penllyn. Cofnodir ei oresgyn yn 1202, a "
   "gallai fod mewn defnydd hyd y drydedd ganrif ar ddeg. Bu Edward I yn y Bala yn 1284. Tua 1310 gosodwyd bwrdeistref "
   "i’r de-orllewin o’r mwnt, ond erbyn dechrau’r bymthegfed ganrif roedd garsiwn yn y dref heb sôn am y castell. Mae’r "
   "heneb o bwysigrwydd cenedlaethol am y gall ychwanegu at ein gwybodaeth am anheddu ac amddiffyn canoloesol; gall y "
   "strwythur gynnwys gwybodaeth am ei ddyddiad a’r dulliau adeiladu.",
   _SAM + "283")

_s("cb36-rcahmw-tomen", "Royal Commission, Inventory of Merioneth (1921)", "Y Comisiwn Brenhinol, Rhestr Meirionnydd (1921)",
   "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VI: County of Merioneth, Parish of Bala, nos. 1 and 3, pp. 1–2",
   "Royal Commission on Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1921); Internet Archive",
   "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1921); Internet Archive",
   "No. 1, Tomen y Bala: about the centre of the small corporate town of Bala is a large artificial mound, ‘a quite "
   "unmistakable example’ of the class of mottes; Edward Lhuyd, writing about 1698, states that the mound was then "
   "surrounded by a ditch; the growth of the town has swept away those features, and the mound is now confined within "
   "a stone wall and thickset hedge, its slopes planted with trees; it makes but a single appearance in Welsh national "
   "history, in 1202, when Brut y Tywysogion (p. 258) records its destruction by Llywelyn ap Iorwerth; the commote of "
   "Penllyn was then part of Powys; no later mention is made of the site as the head of a manor; visited 15 May 1915. "
   "Note: the mound was dug into in 1745; the Rev. George Griffiths, rector of Llanycil, wrote to the Rev. Charles "
   "Lyttelton, dean of Exeter: ‘I have begun my search in Tommen y Bala, and am gone above 2 yeards into it; found "
   "nothing as yet’; a few months later William Price of Rhiwlas wrote that Mr Griffiths ‘will find nothing in it "
   "except some ashes’. No. 3, the Borough of Bala: quoting E. A. Lewis, Mediaeval Boroughs of Snowdonia, p. 55: ‘The "
   "town of Bala was founded by Roger de Mortimer, the Justiciar of North Wales, about 1310’; fifty-three burgages "
   "were measured out, thirty-four on the royal demesne of Penllyn and nineteen on freehold lands; only forty-four "
   "were built upon in the following year; the markets and fairs previously held at Llanfor, producing £10 a year, "
   "were removed there; the first charter constituting it a free borough was granted by Edward II in 1324; the "
   "medieval town was the central mart of Penllyn, with markets every Saturday and fairs in early May and late June, "
   "and Bala was one of the foremost marts in North Wales.",
   "Rhif 1, Tomen y Bala: tua chanol tref gorfforedig fechan y Bala mae twmpath mawr o waith dyn, enghraifft ddiamheuol "
   "o’r dosbarth o fwntiau; dywed Edward Lhuyd, tua 1698, fod ffos o amgylch y twmpath bryd hynny; ysgubodd twf y dref "
   "y nodweddion hynny ymaith, ac mae’r twmpath bellach o fewn wal gerrig a gwrych trwchus, a’i lethrau wedi’u plannu â "
   "choed; un ymddangosiad yn unig a wna yn hanes cenedlaethol Cymru, yn 1202, pan gofnoda Brut y Tywysogion (t. 258) "
   "ei ddistrywio gan Lywelyn ap Iorwerth; roedd cwmwd Penllyn yn rhan o Bowys bryd hynny; nid oes sôn wedyn am y safle "
   "fel pen maenor; ymwelwyd 15 Mai 1915. Nodyn: cloddiwyd i’r twmpath yn 1745; ysgrifennodd y Parch. George Griffiths, "
   "rheithor Llanycil, at y Parch. Charles Lyttelton, deon Caerwysg, iddo ddechrau chwilio yn Nhomen y Bala a mynd dros "
   "ddwy lathen i mewn iddi heb gael dim eto; ychydig fisoedd wedyn ysgrifennodd William Price o’r Rhiwlas na châi Mr "
   "Griffiths ddim ynddi ond peth lludw. Rhif 3, Bwrdeistref y Bala: gan ddyfynnu E. A. Lewis, Mediaeval Boroughs of "
   "Snowdonia, t. 55: sefydlwyd tref y Bala gan Roger de Mortimer, Ustus Gogledd Cymru, tua 1310; mesurwyd tri deg tri "
   "ar hugain o fwrdeisiaethau (53), 34 ar dir y brenin ym Mhenllyn a 19 ar dir rhydd; dim ond 44 a adeiladwyd y "
   "flwyddyn ganlynol; symudwyd yno’r marchnadoedd a’r ffeiriau a gynhelid gynt yn Llanfor, gwerth £10 y flwyddyn; "
   "rhoddwyd y siarter gyntaf a’i gwnâi’n fwrdeistref rydd gan Edward II yn 1324; y dref ganoloesol oedd prif farchnad "
   "Penllyn, â marchnad bob dydd Sadwrn a ffeiriau ddechrau Mai a diwedd Mehefin, a’r Bala oedd un o brif farchnadoedd "
   "gogledd Cymru.",
   _AO + "inventoryofanci06roya")

_s("cb36-brut-1202", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, 1202, pp. 257–259",
   "ed. and trans. John Williams ab Ithel (London: Longman, 1860); Internet Archive",
   "gol. a chyf. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive",
   "That year, about the first feast of St Mary in the autumn, Llywelyn son of Iorwerth raised an army from Powys to "
   "bring Gwenwynwyn under his subjection and possess the country, ‘For though Gwenwynwyn was near to him as to "
   "kindred, he was a foe to him as to deeds’; on his march he called to him all the other princes related to him; "
   "Elise son of Madog son of Maredudd refused to combine in the presence of all, ‘and with all his energy he "
   "endeavoured to bring about a peace with Gwenwynwyn’; after the clergy and the religious had concluded a peace "
   "between Gwenwynwyn and Llywelyn, the territory of Elise son of Madog, his uncle, was taken from him, and there was "
   "given him for maintenance, in charity, the castle of Crogen with seven small townships; ‘And thus, after conquering "
   "the castle of Bala, Llywelyn returned back happily.’ Welsh text, p. 258: ‘Ac uelly gwedy goresgyn castell y Bala yd "
   "ymchoelawd Llywelyn drachefyn yn hyfryt.’",
   "Y flwyddyn honno, tua gŵyl Fair gyntaf yr hydref, cododd Llywelyn ab Iorwerth lu o Bowys i ddarostwng Gwenwynwyn a "
   "goresgyn ei wlad, ‘kanys kynn bei agos Gwenwynwyn idaw o gerennyd, gelyn oed idaw herwyd gweithredoed’; ar ei daith "
   "galwodd ato’r tywysogion eraill a oedd yn perthyn iddo; gwrthododd Elise ap Madog ap Maredudd ymuno yng ngŵydd pawb, "
   "ac â’i holl ynni ceisiodd wneud heddwch â Gwenwynwyn; wedi i’r eglwyswyr a’r crefyddwyr wneud heddwch rhwng "
   "Gwenwynwyn a Llywelyn, dygwyd tir Elise, ewythr Llywelyn, oddi arno, ac yn y diwedd rhoddwyd iddo yn gardod at ei "
   "gynnal gastell Crogen a saith tref fechan gydag ef; ‘Ac uelly gwedy goresgyn castell y Bala yd ymchoelawd Llywelyn "
   "drachefyn yn hyfryt.’",
   _AO + "brutytywysogiono00cara")

_s("cb36-pennant-bala", "Pennant, Tours in Wales", "Pennant, Tours in Wales",
   "Tours in Wales, vol. II, pp. 204–208: Bala and Bala Lake", *_PENNANT,
   "Bala, a small town in the parish of Llanycil, noted for its vast trade in woollen stockings, and its great markets "
   "every Saturday morning, when from two to five hundred pounds’ worth are sold each day; women and children knit along "
   "the roads; in winter they meet to knit round a fire, the Cymmorth Gwau or knitting assembly. ‘Close to the "
   "south-east end of the town, is a great artificial mount, called Tommen y Bala, in the summer time usually covered "
   "in a picturesque manner with knitters, of both sexes, and all ages.’ From the summit is a fine view of Llyn Tegid "
   "and the mountains: on the right the two Arenigs, Fawr and Fach; beyond the farther end the Arans, Aran Mowddwy and "
   "Penllyn; and beyond all ‘the great Cader Idris closes the view’. Pennant took the mount to be Roman, with a "
   "castelet on its summit ‘to secure the pass towards the sea’, later used by the Welsh, and one of a chain of mounts "
   "towards Ruthin, Rug and Gwyddelwern. Bala takes its name from its nearness to the place where a river leaves a "
   "lake. Near the west side, close to the bridge and ‘just opposite to Tommen y Bala’, stood another castelet, which "
   "he took to be the castle of Bala that Llywelyn ap Iorwerth founded in 1202, called in a manuscript Castell Gronw "
   "Befr o Benllyn.",
   "Tref fechan ym mhlwyf Llanycil yw’r Bala, yn enwog am ei masnach fawr mewn hosanau gwlân a’i marchnadoedd mawr bob "
   "bore Sadwrn, pan werthid gwerth rhwng dau a phum can punt bob dydd; mae gwragedd a phlant yn gwau ar hyd y ffyrdd; "
   "yn y gaeaf deuant ynghyd i wau o gylch y tân, sef y Cymorth Gwau. Ger pen de-ddwyreiniol y dref mae twmpath mawr o "
   "waith dyn, Tomen y Bala, wedi’i orchuddio yn yr haf gan wewyr o’r ddau ryw ac o bob oed. O’r copa ceir golwg deg ar "
   "Lyn Tegid a’r mynyddoedd: ar y dde y ddwy Arennig, Fawr a Fach; tu hwnt i ben pellaf y llyn yr Arannau, Aran "
   "Fawddwy ac Aran Benllyn; a thu hwnt i’r cyfan Gadair Idris yn cau’r olygfa. Credai Pennant mai Rhufeinig oedd y "
   "twmpath, â chaer fechan ar ei ben i ddiogelu’r bwlch tua’r môr, a ddefnyddiwyd wedyn gan y Cymry, ac un o gadwyn o "
   "dwmpathau tua Rhuthun, y Rhug a Gwyddelwern. Cafodd y Bala ei henw o’i bod ger y man lle mae afon yn gadael llyn. "
   "Ger yr ochr orllewinol, wrth y bont ac yn union gyferbyn â Thomen y Bala, safai caer fechan arall, a dybiai ef "
   "oedd castell y Bala a sefydlodd Llywelyn ab Iorwerth yn 1202, a elwid mewn llawysgrif yn Gastell Gronw Befr o Benllyn.",
   _AO + "toursinwales02penn")


LONG["tomen-y-bala"] = _page([
    ("Tomen y Bala is the great castle mound in the heart of Bala, the town at the outflow of the Dee from Llyn Tegid, in the old cantref of Penllyn.[[cite:cb36-cadw-bala,cb36-rcahmw-tomen,g23-lewis-bala]] It was the castle of Bala that Llywelyn ab Iorwerth won in 1202, when he took Penllyn from his uncle Elise ap Madog and brought the lakeside country into Gwynedd.[[cite:cb36-brut-1202,cb25-lloyd-1202]] The mound stands 8 metres high and 40 metres across, with a level summit about 16.5 metres wide. Cadw links it with the llys, the princely court, of the commote of Penllyn, records that the town of Bala was laid out beside it in about 1310, and protects it as a monument of national importance.[[cite:cb36-cadw-bala]]",
     "Tomen y Bala yw’r domen gastell fawr yng nghanol y Bala, y dref lle llifa Dyfrdwy allan o Lyn Tegid, yn hen gantref Penllyn.[[cite:cb36-cadw-bala,cb36-rcahmw-tomen,g23-lewis-bala]] Hwn oedd castell y Bala a enillodd Llywelyn ab Iorwerth yn 1202, pan gymerodd Benllyn oddi ar ei ewythr Elise ap Madog a dwyn gwlad y llyn i Wynedd.[[cite:cb36-brut-1202,cb25-lloyd-1202]] Mae’r domen yn 8 metr o uchder a 40 metr ar draws, a’i phen gwastad tua 16.5 metr o led. Mae Cadw yn ei chysylltu â llys tywysogaidd cwmwd Penllyn, yn cofnodi i dref y Bala gael ei gosod wrth ei hymyl tua 1310, ac yn ei gwarchod fel heneb o bwysigrwydd cenedlaethol.[[cite:cb36-cadw-bala]]"),
    ("|| Stands | In the centre of Bala, at the north-eastern end of Llyn Tegid[[cite:cb36-cadw-bala,f16a-lewis-bala]]",
     "|| Saif | Yng nghanol y Bala, ym mhen gogledd-ddwyreiniol Llyn Tegid[[cite:cb36-cadw-bala,f16a-lewis-bala]]"),
    ("|| Kind | A motte, an earth castle mound once crowned by a tower[[cite:cb36-cadw-bala]]",
     "|| Math | Mwnt, tomen gastell o bridd a thŵr ar ei phen gynt[[cite:cb36-cadw-bala]]"),
    ("|| Size | 40 metres across and 8 metres high, with a summit about 16.5 metres across[[cite:cb36-cadw-bala]]",
     "|| Maint | 40 metr ar draws ac 8 metr o uchder, a’i phen tua 16.5 metr ar draws[[cite:cb36-cadw-bala]]"),
    ("|| Recorded | Won by Llywelyn ab Iorwerth in 1202[[cite:cb36-brut-1202,cb36-cadw-bala]]",
     "|| Cofnodwyd | Enillwyd gan Lywelyn ab Iorwerth yn 1202[[cite:cb36-brut-1202,cb36-cadw-bala]]"),
    ("|| Protected | A scheduled monument (Cadw ME016)[[cite:cb36-cadw-bala]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw ME016)[[cite:cb36-cadw-bala]]"),
    ("## The Castle of Penllyn",
     "## Castell Penllyn"),
    ("Penllyn, ‘Lakehead’, was a border cantref with Llyn Tegid at its centre, ringed by high mountains. J. E. Lloyd linked the old royal seat of the district with Caer Gai, at the head of the lake, ‘although in later times Y Bala, which signifies “The Outlet,” was the seat of the chief stronghold of the region’.[[cite:cb25-lloyd-penllyn]] Ardudwy and Meirionydd hemmed the cantref in on the west, so that it lay open to the men of Gwynedd, and it fell to them in the days of Llywelyn ab Iorwerth.[[cite:cf-penl-lloyd-ch8]] Until then it was a land of Powys. In 1116, after Einion ap Cadwgan and Gruffudd ap Maredudd had taken the castle of Cymer, the Brut records that they shared Penllyn between them, one half going with Cyfeiliog and Mawddwy to Gruffudd, and the other with Meirionydd to the sons of Cadwgan.[[cite:cf-penl-brut]]",
     "Cantref ffin oedd Penllyn, ‘pen y llyn’, a Llyn Tegid yn ei ganol a mynyddoedd uchel o’i gwmpas. Cysylltodd J. E. Lloyd hen lys brenhinol y fro â Chaer Gai, ym mhen pellaf y llyn, er mai yn y Bala, ‘yr all-lif’, y safai prif amddiffynfa’r fro mewn oesoedd diweddarach.[[cite:cb25-lloyd-penllyn]] Caeai Ardudwy a Meirionnydd y cantref i mewn ar y gorllewin, fel ei fod yn agored i wŷr Gwynedd, ac iddynt hwy y syrthiodd yn nyddiau Llywelyn ab Iorwerth.[[cite:cf-penl-lloyd-ch8]] Hyd hynny gwlad ym Mhowys ydoedd. Yn 1116, wedi i Einion ap Cadwgan a Gruffudd ap Maredudd gipio castell Cymer, cofnoda’r Brut iddynt rannu Penllyn rhyngddynt, a’r naill hanner yn mynd gyda Chyfeiliog a Mawddwy i Ruffudd, a’r llall gyda Meirionnydd i feibion Cadwgan.[[cite:cf-penl-brut]]"),
    ("Madog ap Maredudd, whose rule reached over the whole of Powys, died early in 1160 and was buried in the church of Tysilio at Meifod. His sons shared his lands, and Owain Brogyntyn became lord of Penllyn and Edeirnion. Owain gave Llyn Tegid itself, and the land of Gwernhefin in Penllyn, to the monks of Basingwerk Abbey, and after him Penllyn passed to another son of Madog, Elise ap Madog.[[cite:cf-penl-lloyd-v2]]",
     "Bu farw Madog ap Maredudd, a’i lywodraeth yn ymestyn dros Bowys gyfan, yn gynnar yn 1160, a’i gladdu yn eglwys Tysilio ym Meifod. Rhannodd ei feibion ei diroedd, a daeth Owain Brogyntyn yn arglwydd Penllyn ac Edeirnion. Rhoddodd Owain Lyn Tegid ei hun, a thir Gwernhefin ym Mhenllyn, i fynaich Abaty Dinas Basing, ac ar ei ôl aeth Penllyn i fab arall i Fadog, Elise ap Madog.[[cite:cf-penl-lloyd-v2]]"),
    ("## Llywelyn Wins the Castle of Bala, 1202",
     "## Llywelyn yn Ennill Castell y Bala, 1202"),
    ("Llywelyn ab Iorwerth was bound to Powys by blood. His mother was Margaret, daughter of Madog ap Maredudd, so that Elise ap Madog was his uncle, and the Dictionary of Welsh Biography places his upbringing in Powys. Between 1199 and 1203, the same dictionary records, he restored undivided rule over Gwynedd together with Meirionydd and Penllyn.[[cite:g2a-dwb-llywelyn]] In 1202 Meirionydd passed to Hywel ap Gruffudd, a young prince who submitted wholly to Llywelyn, ‘thus establishing the lord of Gwynedd in full authority from the Dovey to the Dee’, in Lloyd’s words. In August of that year Llywelyn gathered a force against Gwenwynwyn of southern Powys, and Gerald of Wales, coming to Gwenwynwyn late that month, found him away on campaign against Llywelyn.[[cite:sd16a7-lloyd2-1202]]",
     "Roedd Llywelyn ab Iorwerth ynghlwm wrth Bowys drwy waed. Ei fam oedd Marared, merch Madog ap Maredudd, fel mai Elise ap Madog oedd ei ewythr, ac mae’r Bywgraffiadur Cymreig yn gosod ei fagwraeth ym Mhowys. Rhwng 1199 a 1203, yn ôl yr un gwaith, adferodd lywodraeth ddi-ran dros Wynedd ynghyd â Meirionnydd a Phenllyn.[[cite:g2a-dwb-llywelyn]] Yn 1202 aeth Meirionnydd i Hywel ap Gruffudd, tywysog ifanc a ymostyngodd yn llwyr i Lywelyn, gan sefydlu arglwydd Gwynedd mewn awdurdod llawn o Ddyfi hyd Ddyfrdwy, chwedl Lloyd. Ym mis Awst y flwyddyn honno casglodd Llywelyn lu yn erbyn Gwenwynwyn o dde Powys, a phan ddaeth Gerallt Gymro at Wenwynwyn yn hwyr y mis hwnnw cafodd ef i ffwrdd ar ymgyrch yn erbyn Llywelyn.[[cite:sd16a7-lloyd2-1202]]"),
    ("The Brut tells the story of the castle of Bala. About the first feast of St Mary in the autumn, Llywelyn raised an army to bring Gwenwynwyn under his rule, ‘For though Gwenwynwyn was near to him as to kindred, he was a foe to him as to deeds’. On the march he called to him all the other princes of his kin to make war together against Gwenwynwyn. Elise ap Madog would not join them, and ‘with all his energy he endeavoured to bring about a peace with Gwenwynwyn’. The clergy and the men of religion then made peace between Gwenwynwyn and Llywelyn. Elise’s lands were taken from him, and he was given for his keep, in charity, the castle of Crogen with seven small townships. ‘And thus,’ the Brut ends, ‘after conquering the castle of Bala, Llywelyn returned back happily.’[[cite:cb36-brut-1202]]",
     "Mae’r Brut yn adrodd hanes castell y Bala. Tua gŵyl Fair gyntaf yr hydref cododd Llywelyn lu i ddarostwng Gwenwynwyn, ‘kanys kynn bei agos Gwenwynwyn idaw o gerennyd, gelyn oed idaw herwyd gweithredoed’. Ar ei daith galwodd ato’r holl dywysogion eraill o’i deulu i ryfela gyda’i gilydd yn erbyn Gwenwynwyn. Ni fynnai Elise ap Madog ymuno â hwy, ac â’i holl ynni ceisiodd wneud heddwch â Gwenwynwyn. Yna gwnaeth yr eglwyswyr a’r crefyddwyr heddwch rhwng Gwenwynwyn a Llywelyn. Dygwyd tiroedd Elise oddi arno, a rhoddwyd iddo yn gardod at ei gynnal gastell Crogen a saith tref fechan. ‘Ac uelly,’ medd y Brut i gloi, ‘gwedy goresgyn castell y Bala yd ymchoelawd Llywelyn drachefyn yn hyfryt.’[[cite:cb36-brut-1202]]"),
    ("Crogen is a township in the eastern part of Llandderfel, a parish four miles from Bala.[[cite:sd16a7-lloyd2-1202,cf-penl-lewis-llandderfel]] Lloyd wrote that Llywelyn ‘dispossessed him of Penllyn and its castle of Bala’, and in his note he named the place: ‘The well-known “Tomen y Bala” is, no doubt, the castle mound.’[[cite:cb25-lloyd-1202]] Cadw records the castle’s conquest in 1202, and the Royal Commission, in its inventory of Merioneth in 1921, called that year its single appearance in the national history of Wales.[[cite:cb36-cadw-bala,cb36-rcahmw-tomen]]",
     "Trefgordd yn rhan ddwyreiniol Llandderfel, plwyf bedair milltir o’r Bala, yw Crogen.[[cite:sd16a7-lloyd2-1202,cf-penl-lewis-llandderfel]] Ysgrifennodd Lloyd i Lywelyn ddwyn oddi ar Elise Benllyn a’i gastell yn y Bala, ac yn ei nodyn enwodd y lle: Tomen y Bala adnabyddus, yn ddiau, yw tomen y castell.[[cite:cb25-lloyd-1202]] Mae Cadw yn cofnodi goresgyn y castell yn 1202, a galwodd y Comisiwn Brenhinol, yn ei restr o henebion Meirionnydd yn 1921, y flwyddyn honno yn unig ymddangosiad y castell yn hanes cenedlaethol Cymru.[[cite:cb36-cadw-bala,cb36-rcahmw-tomen]]"),
    ("## Princes, a King and a New Borough",
     "## Tywysogion, Brenin a Bwrdeistref Newydd"),
    ("Cadw places the castle in use into the thirteenth century, under the princes of Gwynedd. Llywelyn ap Gruffudd held Penllyn, as his charter to Basingwerk of 8 April 1247 shows, and in 1274 the further examination of a plot against him was to take place at Llanfor in Penllyn, a mile north-east of Bala.[[cite:cb36-cadw-bala,cf-penl-lloyd-v2,cf-penl-lewis-llanfor]] Edward I was at Bala in 1284.[[cite:cb36-cadw-bala]] In the Statute of Wales of the same year the commote of Penllyn was placed under a new sheriff of Merioneth, together with the cantref of Meirionydd and the commotes of Ardudwy and Edeirnion.[[cite:cf-penl-bowen]] By then the wooden tower on the mound had gone, and the Royal Commission found no later mention of the site as the head of a manor.[[cite:cb36-rcahmw-tomen]]",
     "Mae Cadw yn gosod y castell mewn defnydd hyd y drydedd ganrif ar ddeg, dan dywysogion Gwynedd. Llywelyn ap Gruffudd oedd yn dal Penllyn, fel y dengys ei siarter i Ddinas Basing ar 8 Ebrill 1247, ac yn 1274 roedd yr ymchwiliad pellach i gynllwyn yn ei erbyn i’w gynnal yn Llanfor ym Mhenllyn, filltir i’r gogledd-ddwyrain o’r Bala.[[cite:cb36-cadw-bala,cf-penl-lloyd-v2,cf-penl-lewis-llanfor]] Bu Edward I yn y Bala yn 1284.[[cite:cb36-cadw-bala]] Yn Statud Cymru y flwyddyn honno gosodwyd cwmwd Penllyn dan siryf newydd Meirionnydd, ynghyd â chantref Meirionnydd a chymydau Ardudwy ac Edeirnion.[[cite:cf-penl-bowen]] Erbyn hynny roedd y tŵr pren ar y domen wedi mynd, ac ni chafodd y Comisiwn Brenhinol sôn diweddarach am y safle fel pen maenor.[[cite:cb36-rcahmw-tomen]]"),
    ("The town of Bala grew at the foot of the mound, and Cadw records that a borough was laid out to the south-west of the motte in about 1310.[[cite:cb36-cadw-bala]] The Royal Commission, quoting E. A. Lewis’s Mediaeval Boroughs of Snowdonia, gives the details: ‘The town of Bala was founded by Roger de Mortimer, the Justiciar of North Wales, about 1310.’ Fifty-three burgages were measured out, thirty-four on the royal demesne of Penllyn and nineteen on freehold land, and forty-four of them were built on in the following year. The markets and fairs held until then at Llanfor, worth £10 a year, were moved to the new town, and the first charter making Bala a free borough was granted by Edward II in 1324.[[cite:cb36-rcahmw-tomen]]",
     "Tyfodd tref y Bala wrth droed y domen, ac mae Cadw yn cofnodi i fwrdeistref gael ei gosod i’r de-orllewin o’r mwnt tua 1310.[[cite:cb36-cadw-bala]] Mae’r Comisiwn Brenhinol, gan ddyfynnu Mediaeval Boroughs of Snowdonia E. A. Lewis, yn rhoi’r manylion: sefydlwyd tref y Bala gan Roger de Mortimer, Ustus Gogledd Cymru, tua 1310. Mesurwyd 53 o fwrdeisiaethau, 34 ar dir y brenin ym Mhenllyn a 19 ar dir rhydd, ac adeiladwyd ar 44 ohonynt y flwyddyn ganlynol. Symudwyd i’r dref newydd y marchnadoedd a’r ffeiriau a gynhelid hyd hynny yn Llanfor, gwerth £10 y flwyddyn, a rhoddwyd y siarter gyntaf a wnâi’r Bala’n fwrdeistref rydd gan Edward II yn 1324.[[cite:cb36-rcahmw-tomen]]"),
    ("Samuel Lewis, in 1849, listed the charter’s grants: a mayor and two bailiffs, a guild merchant, and freedom from toll in England and in all the king’s lands.[[cite:f12b-lewis-bala]] The medieval town was the central market of Penllyn, with a market every Saturday and fairs in early May and late June, and the Royal Commission counted Bala among the foremost markets in north Wales.[[cite:cb36-rcahmw-tomen]] The castle itself had passed out of the record. Cadw notes that by the early fifteenth century a garrison was kept in the town, with no mention of the castle.[[cite:cb36-cadw-bala]]",
     "Rhestrodd Samuel Lewis, yn 1849, roddion y siarter: maer a dau feili, urdd masnach, a rhyddid rhag toll yn Lloegr ac yn holl diroedd y brenin.[[cite:f12b-lewis-bala]] Y dref ganoloesol oedd prif farchnad Penllyn, â marchnad bob dydd Sadwrn a ffeiriau ddechrau Mai a diwedd Mehefin, a chyfrifai’r Comisiwn Brenhinol y Bala ymhlith prif farchnadoedd gogledd Cymru.[[cite:cb36-rcahmw-tomen]] Roedd y castell ei hun wedi diflannu o’r cofnodion. Noda Cadw fod garsiwn yn y dref erbyn dechrau’r bymthegfed ganrif, heb sôn am y castell.[[cite:cb36-cadw-bala]]"),
    ("## Knitters on the Mound",
     "## Gwewyr ar y Domen"),
    ("Thomas Pennant, in his Tours in Wales, found Bala noted for its vast trade in woollen stockings, with great markets every Saturday morning at which £200 to £500 (‘from two to five hundred pounds’) worth were sold in a day. Close to the south-east end of the town he described ‘a great artificial mount, called Tommen y Bala, in the summer time usually covered in a picturesque manner with knitters, of both sexes, and all ages’. From the summit he looked across Llyn Tegid to the two Arenigs, Fawr and Fach, on the right, to the Arans beyond the far end of the lake, and beyond all to Cadair Idris, which ‘closes the view’.[[cite:cb36-pennant-bala]]",
     "Cafodd Thomas Pennant, yn ei Tours in Wales, fod y Bala yn enwog am ei masnach fawr mewn hosanau gwlân, a marchnadoedd mawr bob bore Sadwrn lle gwerthid gwerth £200 i £500 (rhwng dau a phum can punt) mewn diwrnod. Ger pen de-ddwyreiniol y dref disgrifiodd dwmpath mawr o waith dyn, Tomen y Bala, a orchuddid yn yr haf fel arfer gan wewyr o’r ddau ryw ac o bob oed. O’r copa edrychodd dros Lyn Tegid at y ddwy Arennig, Fawr a Fach, ar y dde, at yr Arannau tu hwnt i ben pellaf y llyn, a thu hwnt i’r cyfan at Gadair Idris, sy’n cau’r olygfa.[[cite:cb36-pennant-bala]]"),
    ("Pennant took the mound for Roman work, set there with a small fort on its summit ‘to secure the pass towards the sea’, and he counted it one of a chain of mounts reaching towards Ruthin, Rug and Gwyddelwern. He placed Llywelyn’s castle of 1202 at a second mound across the river, close to the bridge and ‘just opposite to Tommen y Bala’, the site known as Castell Gronw.[[cite:cb36-pennant-bala]] Samuel Lewis repeated the Roman view in 1849, and added that the Cymry used Tomen y Bala as one of a chain of forts to defend themselves against the lords marcher.[[cite:f12b-lewis-bala]] Lloyd and the Royal Commission identified Tomen y Bala itself as the castle that Llywelyn won, and the Commission called the mound ‘a quite unmistakable example’ of a motte; Cadw dates it to the medieval period.[[cite:cb25-lloyd-1202,cb36-rcahmw-tomen,cb36-cadw-bala]]",
     "Credai Pennant mai gwaith Rhufeinig oedd y twmpath, wedi’i osod yno â chaer fechan ar ei ben i ddiogelu’r bwlch tua’r môr, a’i gyfrif yn un o gadwyn o dwmpathau tua Rhuthun, y Rhug a Gwyddelwern. Gosododd gastell Llywelyn yn 1202 ar ail dwmpath dros yr afon, ger y bont ac yn union gyferbyn â Thomen y Bala, sef y safle a elwir Castell Gronw.[[cite:cb36-pennant-bala]] Ailadroddodd Samuel Lewis y farn Rufeinig yn 1849, gan ychwanegu i’r Cymry ddefnyddio Tomen y Bala yn un o gadwyn o gaerau i’w hamddiffyn eu hunain rhag arglwyddi’r Mers.[[cite:f12b-lewis-bala]] Dangosodd Lloyd a’r Comisiwn Brenhinol mai Tomen y Bala ei hun oedd y castell a enillodd Llywelyn, a galwodd y Comisiwn y domen yn enghraifft ddiamheuol o fwnt; mae Cadw yn ei dyddio i’r Oesoedd Canol.[[cite:cb25-lloyd-1202,cb36-rcahmw-tomen,cb36-cadw-bala]]"),
    ("The mound has kept its secrets. In 1745 George Griffiths, rector of Llanycil, dug into it for Charles Lyttelton, dean of Exeter: ‘I have begun my search in Tommen y Bala, and am gone above 2 yeards into it; found nothing as yet’. A few months later William Price of Rhiwlas told the dean that the rector would ‘find nothing in it except some ashes’.[[cite:cb36-rcahmw-tomen]] Edward Lhuyd, writing about 1698, recorded a ditch round the mound. The growth of the town has since swept away the ditch and any bailey, and when the Royal Commission came on 15 May 1915 the mound stood within a stone wall and a thick hedge, its slopes planted with trees.[[cite:cb36-rcahmw-tomen,cb36-cadw-bala]]",
     "Mae’r domen wedi cadw ei chyfrinachau. Yn 1745 cloddiodd George Griffiths, rheithor Llanycil, i mewn iddi ar ran Charles Lyttelton, deon Caerwysg: ‘I have begun my search in Tommen y Bala, and am gone above 2 yeards into it; found nothing as yet’. Ychydig fisoedd wedyn dywedodd William Price o’r Rhiwlas wrth y deon na châi’r rheithor ddim ynddi ond peth lludw.[[cite:cb36-rcahmw-tomen]] Cofnododd Edward Lhuyd, tua 1698, fod ffos o amgylch y domen. Ers hynny ysgubodd twf y dref y ffos ac unrhyw feili ymaith, a phan ddaeth y Comisiwn Brenhinol ar 15 Mai 1915 safai’r domen o fewn wal gerrig a gwrych trwchus, a’i llethrau wedi’u plannu â choed.[[cite:cb36-rcahmw-tomen,cb36-cadw-bala]]"),
    ("## Tomen y Bala Today",
     "## Tomen y Bala Heddiw"),
    ("Tomen y Bala still rises in the centre of the town, and Cadw values it for what it can yet tell of medieval settlement and defence: the mound holds evidence of when and how it was built, and the ground around it holds a strong likelihood of buried features of the castle.[[cite:cb36-cadw-bala]] It stands close to the outflow of the Dee from Llyn Tegid, the ‘running out’ that gave the town its name.[[cite:g23-lewis-bala]] Its story is the story of Penllyn. It was a stronghold of the lords of Powys at the outflow of the lake, the castle that Llywelyn ab Iorwerth won in 1202 to bring the cantref into Gwynedd, and the mound at whose foot the market town of Bala was planted about 1310.[[cite:cb36-brut-1202,cb36-cadw-bala,cb36-rcahmw-tomen]] In Pennant’s day the knitters of Bala sat on its slopes in summer, and the town around it became a centre of Welsh religious life, home of the Bala Association of the Calvinistic Methodists and of their college, founded in 1837.[[cite:cb36-pennant-bala,g23-lewis-bala]]",
     "Mae Tomen y Bala yn dal i godi yng nghanol y dref, ac mae Cadw yn ei gwerthfawrogi am yr hyn y gall ei ddweud eto am anheddu ac amddiffyn canoloesol: mae’r domen ei hun yn cadw tystiolaeth o pryd a sut y’i codwyd, ac mae’n gryf debygol fod olion claddedig y castell yn y tir o’i chwmpas.[[cite:cb36-cadw-bala]] Saif yn agos i’r fan lle llifa Dyfrdwy allan o Lyn Tegid, y ‘rhediad allan’ a roddodd i’r dref ei henw.[[cite:g23-lewis-bala]] Hanes Penllyn yw ei hanes hi. Bu’n amddiffynfa i arglwyddi Powys yn all-lif y llyn, yn gastell a enillodd Llywelyn ab Iorwerth yn 1202 i ddwyn y cantref i Wynedd, ac yn domen y plannwyd tref farchnad y Bala wrth ei throed tua 1310.[[cite:cb36-brut-1202,cb36-cadw-bala,cb36-rcahmw-tomen]] Yn nyddiau Pennant eisteddai gwewyr y Bala ar ei llethrau yn yr haf, a daeth y dref o’i chwmpas yn ganolfan i fywyd crefyddol Cymru, yn gartref i Gymdeithasfa’r Methodistiaid Calfinaidd yn y Bala ac i’w coleg, a sefydlwyd yn 1837.[[cite:cb36-pennant-bala,g23-lewis-bala]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-cantref-penllyn.html | The Cantref of Penllyn",
     "-> place-cantref-penllyn.html | Cantref Penllyn"),
    ("-> town-bala.html | Bala",
     "-> town-bala.html | Y Bala"),
    ("-> place-castell-gronw.html | Castell Gronw",
     "-> place-castell-gronw.html | Castell Gronw"),
    ("-> place-carndochan-castle.html | Carndochan Castle",
     "-> place-carndochan-castle.html | Castell Carndochan"),
    ("-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth",
     "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth"),
])


PLACES = [
    ("tomen-cefn-glaniwrch", "Tomen Cefn Glaniwrch", "Tomen Cefn Glaniwrch", "medieval", 52.81918, -3.26459,
         "12th–13th century", "castle", "",
         "The castle mound on the edge of the hills above Dyffryn Tanat, east of Llanrhaeadr-ym-Mochnant, in the commote of Mochnant Is Rhaeadr that fell to Owain Fychan in 1166.",
         "Y twmpath castell ar ymyl y bryniau uwchben Dyffryn Tanat, i’r dwyrain o Lanrhaeadr-ym-Mochnant, yng nghwmwd Mochnant Is Rhaeadr a syrthiodd i Owain Fychan yn 1166."),
    ("tomen-llanio", "Tomen Llanio", "Tomen Llanio", "medieval", 52.20304, -3.9612, "1066–1540", "castle", "",
         "The medieval castle mound in the Teifi valley near Llanddewi Brefi, in the old commote of Pennardd, close to the Roman fort of Bremia at Llanio.",
         "Y twmpath castell canoloesol yn nyffryn Teifi ger Llanddewi Brefi, yn hen gwmwd Pennardd, yn agos at gaer Rufeinig Bremia yn Llanio."),
    ("tomen-y-bala", "Tomen y Bala", "Tomen y Bala", "medieval", 52.91153, -3.59551, "1202", "castle", "",
         "The great castle mound in the centre of Bala, the castle of Penllyn that Llywelyn ab Iorwerth won from Elise ap Madog in 1202.",
         "Y domen gastell fawr yng nghanol y Bala, castell Penllyn a enillodd Llywelyn ab Iorwerth oddi ar Elise ap Madog yn 1202."),
]

PHOTOS = {
    "tomen-cefn-glaniwrch": ("Church of St Dogfan, Llanrhaeadr-ym-Mochnant - geograph.org.uk - 6164901.jpg",
                             "St Dogfan’s church, Llanrhaeadr-ym-Mochnant, the mother church of Mochnant, a mile and a half west of the mound",
                             "Eglwys Sant Dogfan, Llanrhaeadr-ym-Mochnant, mam-eglwys Mochnant, filltir a hanner i’r gorllewin o’r domen",
                             "Richard Law, CC BY-SA 2.0"),
    "tomen-llanio": ("A view of Llanddewibrefi from Bronhelen NLW3362321.jpg",
                     "Llanddewi Brefi in the Teifi valley, the parish of Tomen Llanio, photographed by John Thomas",
                     "Llanddewi Brefi yn nyffryn Teifi, plwyf Tomen Llanio, ffotograff gan John Thomas",
                     "John Thomas, National Library of Wales, public domain"),
    "tomen-y-bala": ("Tomen y Bala - geograph.org.uk - 2134566.jpg",
                          "Tomen y Bala, the castle mound of Penllyn in the centre of Bala",
                          "Tomen y Bala, tomen gastell Penllyn yng nghanol y Bala",
                          "John H Darch, CC BY-SA 2.0"),
}
