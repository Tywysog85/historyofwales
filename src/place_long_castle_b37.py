"""Shorter castle pages (Ifan, 7 December 2026: one five-minute page for each "group C" castle). File b37:
Tomen y Cefnlloer (new place "tomen-y-cefnlloer", the mound on Moel Frochas above Llanfyllin in Mochnant), Tomen y Clawdd
(new place "tomen-y-clawdd", the motte of Meisgyn at Llantwit Fardre) and Tomen y Faerdre (new place "tomen-y-faerdre",
the mound of the maerdref of Iâl at Llanarmon-yn-Iâl). Same format as src/place_long_castle_b36.py, written as
(English, Cymraeg) pairs. None had a place, LONG, GROW or ADD entry before. New sources, prefix cb37-, each opened and
read on 1 January 2027.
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





# ---------- tomen-y-cefnlloer ----------
# ---------- Tomen y Cefnlloer (fragment for src/place_long_castle_b37.py; uses the b36 helpers _s, _page, _AO, _SAM,
# _CADW, _LLOYD, _LLOYD2_URL). New place "tomen-y-cefnlloer". No place, LONG, GROW or ADD entry existed before (grep
# 'cefnlloer' in src/ found nothing), so nothing old was taken out. New sources, prefix cb37-, each opened and read on
# 1 January 2027: Cadw scheduled-monument full reports MG026 (record 3535) and MG027 (record 3534, Tomen yr Allt, for its
# grid reference only); Cadw listed-building full report 8590 (St Myllin's Church, Llanfyllin, for its grid reference);
# RCAHMW, Inventory of the County of Montgomery (1911), no. 632 (p. 125, with its footnote) and no. 483 (p. 95);
# T. W. Hancock, 'Llanrhaiadr-yn-Mochnant', Montgomeryshire Collections vol. 4 (1871), pp. 239-240; J. Graham Williams,
# 'On Tomen-yr-Allt and Tomen-Cefnllawr', same volume, Proceedings p. xxviii; J. E. Lloyd, A History of Wales (1911),
# vol. 2, pp. 584 n., 697 n. 15, 709, 733-734, 748. Older keys reused for what their notes say: cf-pwen-lloyd-ch8,
# cf-pfad-lloyd-1165, ch2-brut-1165, cf-pwen-dwb-owain, cb36-hancock-mochnant, cf-mech-lloyd-v2, cf-mech-brut,
# cf-mech-dwb-owain, cf-mech-lewis-llanfyllin.
# Not found from the cloud: Coflein (403) and Archwilio; Commons API rate-limited (429), so the picture is one already on
# the site. Left out: Graham Williams's argument from Josephus and Moses (his own surmise); Hancock's 'Coed y clawdd'
# rampart as a flank defence of the mound (his reading only; the Royal Commission thought the nearby dyke not
# defensive); the Royal Commission's '21 feet' for the enclosure (it does not fit Cadw's 18 by 22 metres, likely a
# misprint); the 1293 date of the Llanfyllin charter (Lewis gives only 'the time of Edward I'); the township of the
# farm of Moelfroches (no source opened names it).

_MC37 = ("Thomas W. Hancock, Collections Historical and Archaeological relating to Montgomeryshire, vol. 4 (London: "
         "Powys-land Club, 1871); Internet Archive",
         "Thomas W. Hancock, Collections Historical and Archaeological relating to Montgomeryshire, cyf. 4 (Llundain: "
         "Clwb Powys-land, 1871); Internet Archive")
_RCM37 = ("Royal Commission on Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1911); "
          "Internet Archive",
          "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1911); Internet Archive")

_s("cb37-cadw-cefnlloer", "Cadw", "Cadw", "Tomen y Cefnlloer: scheduled monument MG026, full report", *_CADW,
   "Reference MG026, ‘Tomen y Cefnlloer’; Powys, community of Llanfyllin; easting 311875, northing 322579; Defence, "
   "motte, medieval. The remains of a motte and ditch of the medieval period (c. 1066–1540 AD). A motte is a large "
   "conical or pyramidal mound of soil and/or stone, usually surrounded by a wet or dry ditch, and surmounted by a "
   "tower of timber or stone. Tomen-y-Cefnlloer is a ditched mound set towards the west end of an east–west ridge, "
   "with steep slopes on the north and south, c. 27–28m in diameter and 4.2m high, with a somewhat irregular summit "
   "c. 10m by 8.0m. On the east is a scarped bailey platform, c. 18m by 22m; there is a further possible platform to "
   "the west. Of national importance for its potential to enhance knowledge of medieval defensive practices; "
   "well preserved and an important relic of the medieval landscape; a strong probability of structural evidence and "
   "intact deposits. Set beside the grid reference of St Dogfan’s Church, Llanrhaeadr-ym-Mochnant (Cadw listed "
   "building 636: 312393, 326025), this puts the mound about 3,485 metres, just over two miles, south of that church.",
   "Cyfeirnod MG026, ‘Tomen y Cefnlloer’; Powys, cymuned Llanfyllin; dwyreiniad 311875, gogleddiad 322579; "
   "amddiffynnol, mwnt, canoloesol. Olion mwnt a ffos o’r cyfnod canoloesol (tua 1066–1540 OC). Twmpath mawr conigol "
   "neu byramidaidd o bridd a/neu garreg yw mwnt, gyda ffos wlyb neu sych o’i gwmpas fel arfer, a thŵr o bren neu "
   "garreg ar ei ben. Twmpath â ffos yw Tomen y Cefnlloer, tua phen gorllewinol crib sy’n rhedeg o’r dwyrain i’r "
   "gorllewin, â llethrau serth i’r gogledd a’r de, tua 27–28m ar draws a 4.2m o uchder, â chopa braidd yn afreolaidd "
   "tua 10m wrth 8.0m. Ar y dwyrain mae llwyfan beili â llethrau wedi’u torri, tua 18m wrth 22m; mae llwyfan posibl "
   "arall i’r gorllewin. O bwysigrwydd cenedlaethol am ei botensial i ehangu ein gwybodaeth am ddulliau amddiffyn "
   "canoloesol; wedi’i gadw’n dda ac yn grair pwysig o’r dirwedd ganoloesol; tebygolrwydd cryf o dystiolaeth "
   "adeileddol a dyddodion cyfan. O’i osod wrth gyfeirnod grid Eglwys Sant Dogfan, Llanrhaeadr-ym-Mochnant (adeilad "
   "rhestredig 636 Cadw: 312393, 326025), mae hyn yn rhoi’r domen ychydig dros ddwy filltir i’r de o’r eglwys honno.",
   _SAM + "3535")

_s("cb37-cadw-allt", "Cadw", "Cadw", "Tomen yr Allt Castle Mound: scheduled monument MG027, full report", *_CADW,
   "Reference MG027, ‘Tomen yr Allt Castle Mound’; Powys, community of Llanfyllin; easting 312670, northing 321118; "
   "Defence, motte, medieval (c. 1066–1540 AD); well preserved and of national importance. Set beside the grid "
   "reference of Tomen y Cefnlloer (MG026: 311875, 322579), this puts Tomen yr Allt about 1,660 metres, a mile, "
   "south-south-east of Tomen y Cefnlloer.",
   "Cyfeirnod MG027, ‘Tomen yr Allt Castle Mound’; Powys, cymuned Llanfyllin; dwyreiniad 312670, gogleddiad 321118; "
   "amddiffynnol, mwnt, canoloesol (tua 1066–1540 OC); wedi’i gadw’n dda ac o bwysigrwydd cenedlaethol. O’i osod wrth "
   "gyfeirnod grid Tomen y Cefnlloer (MG026: 311875, 322579), mae hyn yn rhoi Tomen yr Allt tua milltir i’r "
   "de-dde-ddwyrain o Domen y Cefnlloer.",
   _SAM + "3534")

_s("cb37-cadw-myllin", "Cadw", "Cadw", "St Myllin’s Church, Llanfyllin: listed building 8590, full report", *_CADW,
   "Listed building 8590, St Myllin’s Church, grade II, designated 25/10/1951; Powys, community of Llanfyllin Town; "
   "easting 314177, northing 319566; set back from High Street almost opposite the Council House; built about "
   "1706–1710, replacing an earlier church on the site. Set beside the grid reference of Tomen y Cefnlloer (MG026: "
   "311875, 322579), this puts the mound about 3,790 metres, some two and a third miles, north-west of the church.",
   "Adeilad rhestredig 8590, Eglwys Sant Myllin, gradd II, dynodwyd 25/10/1951; Powys, cymuned Tref Llanfyllin; "
   "dwyreiniad 314177, gogleddiad 319566; yn ôl o’r Stryd Fawr bron gyferbyn â Thŷ’r Cyngor; codwyd tua 1706–1710 yn "
   "lle eglwys gynharach ar y safle. O’i osod wrth gyfeirnod grid Tomen y Cefnlloer (MG026: 311875, 322579), mae hyn "
   "yn rhoi’r domen tua dwy filltir a thraean i’r gogledd-orllewin o’r eglwys.",
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=8590&lang=en")

_s("cb37-rcm-frochas", "RCAHMW, Montgomery (1911)", "CBHC, Trefaldwyn (1911)",
   "An Inventory of the Ancient Monuments in Wales and Monmouthshire: I. County of Montgomery, nos. 632 and 483",
   *_RCM37,
   "P. 125, parish of Llanrhaiadr ym Mochnant, no. 632, under ‘Norman-Welsh mounts, with enclosures’: ‘Domen Moel "
   "Frochas’, 6-inch Ordnance sheet Mont. 9 N.E. ‘A mound, with fosse and outer enclosure. The situation is at the end "
   "and on the highest point of Moel Frochas, with the ground falling sharply on all sides except along the line of the "
   "hill, and with splendid prospects of the country around.’ The mound rises from a shallow fosse to a height of about "
   "20 feet, the counterscarp nowhere more than 7 feet high; the moat surrounded the mound, but on the north it has been "
   "filled in by earth shovelled from the top of the mound in past excavations; the enclosure was placed to the east of "
   "the mound, ‘on its most vulnerable side’, horseshoe-shaped. Visited 13 June 1910. Footnote: ‘This is called Tomen "
   "Cefnllawr in Mont. Coll., 1871, IV, xxviii, where it is termed “a mound of judicature.” Locally it is called “Tomen "
   "Cenllor,” which has been made into “Tomen yr Cefn lle oer” on the Ordnance sheet.’ P. 95, parish of Llanfyllin, "
   "no. 483, Domen yr Allt: ‘A fine and perfect mound castle, with deep fosse’, on the highest point of Coed yr Allt, "
   "about two miles north-west of the town of Llanfyllin. Visited 13 June 1910.",
   "T. 125, plwyf Llanrhaeadr-ym-Mochnant, rhif 632, dan ‘Norman-Welsh mounts, with enclosures’: ‘Domen Moel Frochas’, "
   "dalen 6 modfedd yr Arolwg Ordnans Mont. 9 N.E. Twmpath â ffos a lloc allanol, ym mhen ac ar fan uchaf Moel Frochas, "
   "â’r tir yn disgyn yn serth ar bob ochr ond ar hyd llinell y bryn, a golygfeydd ysblennydd o’r wlad o gwmpas. Cyfyd "
   "y twmpath o ffos fas i uchder o tua 20 troedfedd, a’r gwrthsgarp heb fod yn uwch na 7 troedfedd yn unman; roedd y "
   "ffos o amgylch y twmpath, ond ar y gogledd fe’i llenwyd â phridd a rawiwyd o ben y twmpath mewn cloddio gynt; "
   "gosodwyd y lloc i’r dwyrain o’r twmpath, ar ei ochr wannaf, ar ffurf pedol. Ymwelwyd 13 Mehefin 1910. Troednodyn: "
   "fe’i gelwir yn Tomen Cefnllawr yn Mont. Coll., 1871, IV, xxviii, lle’i disgrifir fel ‘a mound of judicature’; yn "
   "lleol fe’i gelwir yn ‘Tomen Cenllor’, a wnaed yn ‘Tomen yr Cefn lle oer’ ar ddalen yr Arolwg Ordnans. T. 95, plwyf "
   "Llanfyllin, rhif 483, Domen yr Allt: castell mwnt gwych a chyflawn, â ffos ddofn, ar fan uchaf Coed yr Allt, tua dwy "
   "filltir i’r gogledd-orllewin o dref Llanfyllin. Ymwelwyd 13 Mehefin 1910.",
   _AO + "inventoryofancie00roya")

_s("cb37-hancock-cefnllawr", "Mont. Coll., 4 (1871)", "Mont. Coll., 4 (1871)",
   "‘Llanrhaiadr-yn-Mochnant: its Parochial History and Antiquities’, pp. 239–240", *_MC37,
   "P. 239: ‘Tomen Cefnlloer, or Cefnllawr, or Tomen Moelfroches, is situated on the farm of Moelfroches, on the summit "
   "of the ridge, which is crossed by the road from Llanfyllin to Llanrhaiadr. It is a conspicuous object at a "
   "distance, and, from its top, a commanding view is obtained of several mountain passes and valleys. This mound is "
   "partially moated; it has also two outworks on the east side.’ A deep trench across its centre shows it has been "
   "explored, said to have been done by country labourers seeking supposed hidden treasure; ‘A few articles and "
   "weapons were found, but we have failed to get a clue to their description or destination.’ ‘According to "
   "tradition its name is derived from “Llawr,” one of the sons of Llywarch Hen, a prince and poet of the sixth century, "
   "who fought and fell here.’ From the mound may be seen Bwlch Llorien, ‘now called Llorian and Lloran’, with Moel "
   "Llorian and its solitary standing stone; the pass of Lloran enters Llanrhaiadr parish on the north-east. Pp. "
   "239–240: the verses of Llywarch Hen, ‘Maen and Madawg, and Medel, brave men, Invincible brothers, Selyv, Heilyn, "
   "Llawr, Lliver’; ‘The grave of Gwell is in Rhiw Velen, The grave of Sawyl is in Llangollen, Llavyr is entombed in "
   "Bwlch Llorien’ (Welsh: ‘Gwarcheidw Llavyr Bwlch Llorien’); note: Heilyn is remembered in Moel Heilyn, ‘a summit "
   "just opposite, and within bow-shot of the tumulus’, and Llwybr Heilyn; Lliver in Rhos Lliver and Rhos Llivorion.",
   "T. 239: mae Tomen Cefnlloer, neu Gefnllawr, neu Domen Moelfroches, ar fferm Moelfroches, ar ben y grib a groesir gan "
   "y ffordd o Lanfyllin i Lanrhaeadr. Mae’n wrthrych amlwg o bell, ac o’i phen ceir golwg eang ar sawl bwlch mynydd a "
   "dyffryn. Mae ffos yn rhannol o’i chwmpas, ac mae ganddi ddau allwaith ar yr ochr ddwyreiniol. Dengys ffos ddofn ar "
   "draws ei chanol iddi gael ei chloddio, gan weithwyr y wlad, meddir, yn chwilio am drysor cudd; cafwyd ychydig o "
   "bethau ac arfau, ond methwyd cael gwybod beth oeddent na ble’r aethant. Yn ôl traddodiad daw ei henw o ‘Llawr’, un "
   "o feibion Llywarch Hen, tywysog a bardd o’r chweched ganrif, a fu’n ymladd ac a syrthiodd yma. O’r domen gellir "
   "gweld Bwlch Llorien, a elwir bellach yn Llorian a Lloran, gyda Moel Llorian a’i maen hir unig; daw bwlch Lloran i "
   "blwyf Llanrhaeadr ar y gogledd-ddwyrain. Tt. 239–240: penillion Llywarch Hen, ‘Maen a Madawg, a Medel dewrwyr … "
   "Selyf, Heilyn, Llawr, Lliver’; ‘Bedd Gwell yn y Rhiw Velen, Bedd Sawyl yn Llangollen, Gwarcheidw Llavyr Bwlch "
   "Llorien’; nodyn: cofir Heilyn ym Moel Heilyn, copa gyferbyn, o fewn ergyd bwa i’r domen, ac yn Llwybr Heilyn; "
   "Lliver yn Rhos Lliver a Rhos Llivorion.",
   _AO + "collectionshist04clubgoog")

_s("cb37-williams-tomen", "Mont. Coll., 4 (1871)", "Mont. Coll., 4 (1871)",
   "J. Graham Williams, ‘On Tomen-yr-Allt and Tomen-Cefnllawr’, Proceedings, p. xxviii", *_MC37,
   "A note dated Penllyn, Pwllheli, 28 September 1871, by J. Graham Williams, author of British Encampments, written "
   "after seeing prints of the two tomens sent by the Club’s honorary secretary, M. C. Jones: comparing them with "
   "Tomen y Mur in Merioneth and the tomens of Dolbenmaen and Nefyn in Caernarfonshire, ‘I am induced to think they "
   "were all erected as mounds of judicature, the same as the Tynwald Mound in the Isle of Man’, and not as mounds of "
   "offence or defence or as burial mounds; he hoped members would take up the subject.",
   "Nodyn dyddiedig Penllyn, Pwllheli, 28 Medi 1871, gan J. Graham Williams, awdur British Encampments, a ysgrifennwyd "
   "wedi gweld lluniau o’r ddwy domen a anfonwyd gan ysgrifennydd mygedol y Clwb, M. C. Jones: o’u cymharu â Thomen y "
   "Mur ym Meirionnydd a thomenni Dolbenmaen a Nefyn yn sir Gaernarfon, credai iddynt oll gael eu codi yn dwmpathau "
   "barn, fel Bryn Tynwald ar Ynys Manaw, ac nid i ymosod nac amddiffyn nac fel beddau; gobeithiai y byddai aelodau’n "
   "ymgymryd â’r pwnc.",
   _AO + "collectionshist04clubgoog")

_s("cb37-lloyd-mochnant", "Lloyd, History of Wales, vol. 2", "Lloyd, History of Wales, cyf. 2",
   "A History of Wales, vol. 2, pp. 584, 697, 709, 733–734 and 748", *_LLOYD,
   "P. 584 note: ‘In all the lists of commotes Mochnant above Rhaeadr is separated from Mochnant below Rhaeadr, and the "
   "one appears in Powys Wenwynwyn, the other in Powys Fadog. The division of 1166 … must, therefore, have been "
   "permanent’; the two names could not have arisen before 1195. P. 697 n. 15: in 1241 the king’s court upheld the "
   "claim of Llywelyn Fychan and Owain Fychan of Mechain to Mochnant Uwch Rhaeadr, held by Dafydd [ap Llywelyn] with the "
   "bulk of Powys Wenwynwyn. P. 709: Southern Powys belonged to Gruffudd ap Gwenwynwyn, lord of Cyfeiliog, Mawddwy, "
   "Arwystli, Caereinion, Llannerch Hudol, Ystrad Marchell, Deuddwr, and Mochnant above the Rhaeadr; Mechain was divided "
   "between three brothers. Pp. 733–734: on 12 December 1263 Llywelyn came to an agreement with Gruffudd ap Gwenwynwyn, "
   "who submitted to him as suzerain and lord and in return received the territories Llywelyn had occupied: Cyfeiliog, "
   "Arwystli, Caereinion and Mochnant, lost to him for several years. P. 748: from his castle of Pool Gruffudd ruled "
   "almost the whole of the modern Montgomeryshire; until 1274 he was Llywelyn’s cordial supporter and ally, joining, "
   "for instance, in the campaign of 1271 against Caerphilly.",
   "T. 584 nodyn: ym mhob rhestr o gymydau mae Mochnant Uwch Rhaeadr ar wahân i Fochnant Is Rhaeadr, y naill ym Mhowys "
   "Wenwynwyn a’r llall ym Mhowys Fadog, felly rhaid bod rhaniad 1166 yn barhaol; ni allai’r ddau enw fod wedi codi cyn "
   "1195. T. 697 n. 15: yn 1241 cadarnhaodd llys y brenin hawl Llywelyn Fychan ac Owain Fychan o Fechain i Fochnant Uwch "
   "Rhaeadr, a ddelid gan Ddafydd [ap Llywelyn] gyda’r rhan fwyaf o Bowys Wenwynwyn. T. 709: perthynai De Powys i "
   "Ruffudd ap Gwenwynwyn, arglwydd Cyfeiliog, Mawddwy, Arwystli, Caereinion, Llannerch Hudol, Ystrad Marchell, Deuddwr "
   "a Mochnant Uwch Rhaeadr; rhannwyd Mechain rhwng tri brawd. Tt. 733–734: ar 12 Rhagfyr 1263 daeth Llywelyn i gytundeb "
   "â Gruffudd ap Gwenwynwyn, a ymostyngodd iddo fel arglwydd ac a gafodd yn ôl y tiroedd a feddiannodd Llywelyn: "
   "Cyfeiliog, Arwystli, Caereinion a Mochnant, a gollasai ers rhai blynyddoedd. T. 748: o’i gastell yn y Trallwng "
   "rheolai Gruffudd bron y cyfan o sir Drefaldwyn heddiw; hyd 1274 bu’n gefnogwr ac yn gynghreiriad cynnes i Lywelyn, "
   "gan ymuno, er enghraifft, yn ymgyrch 1271 yn erbyn Caerffili.",
   _LLOYD2_URL)


LONG["tomen-y-cefnlloer"] = _page([
    ("Tomen y Cefnlloer is a castle mound of the days of the princes of Powys, on the ridge of Moel Frochas between "
     "Llanrhaeadr-ym-Mochnant and Llanfyllin. It stands in the old parish of Llanrhaeadr, in the commote of Mochnant Uwch "
     "Rhaeadr, just over two miles south of St Dogfan’s church and some two and a third miles north-west of St Myllin’s "
     "church in Llanfyllin; today it lies in the community of Llanfyllin.[[cite:cb37-rcm-frochas,cb37-cadw-cefnlloer,cb37-cadw-myllin]] "
     "The road from Llanfyllin to Llanrhaeadr crosses the same ridge, and from the top of the mound there is a wide view "
     "over the mountain passes and valleys around. The mound is 4.2 metres high with a bailey on its eastern side, and "
     "Cadw protects it as a monument of national importance.[[cite:cb37-hancock-cefnllawr,cb37-cadw-cefnlloer]]",
     "Twmpath castell o oes tywysogion Powys yw Tomen y Cefnlloer, ar grib Moel Frochas rhwng Llanrhaeadr-ym-Mochnant a "
     "Llanfyllin. Saif yn hen blwyf Llanrhaeadr, yng nghwmwd Mochnant Uwch Rhaeadr, ychydig dros ddwy filltir i’r de o "
     "eglwys Sant Dogfan a thua dwy filltir a thraean i’r gogledd-orllewin o eglwys Sant Myllin yn Llanfyllin; heddiw "
     "mae yng nghymuned Llanfyllin.[[cite:cb37-rcm-frochas,cb37-cadw-cefnlloer,cb37-cadw-myllin]] Mae’r ffordd o "
     "Lanfyllin i Lanrhaeadr yn croesi’r un grib, ac o ben y domen ceir golwg eang dros y bylchau mynydd a’r dyffrynnoedd "
     "o gwmpas. Mae’r twmpath yn 4.2 metr o uchder gyda beili ar ei ochr ddwyreiniol, ac mae Cadw yn ei warchod fel "
     "heneb o bwysigrwydd cenedlaethol.[[cite:cb37-hancock-cefnllawr,cb37-cadw-cefnlloer]]"),
    ("|| Stands | On the ridge of Moel Frochas, just over two miles south of Llanrhaeadr-ym-Mochnant church[[cite:cb37-rcm-frochas,cb37-cadw-cefnlloer]]",
     "|| Saif | Ar grib Moel Frochas, ychydig dros ddwy filltir i’r de o eglwys Llanrhaeadr-ym-Mochnant[[cite:cb37-rcm-frochas,cb37-cadw-cefnlloer]]"),
    ("|| Kind | A motte with a ditch and a bailey, about 27 metres across and 4.2 metres high[[cite:cb37-cadw-cefnlloer]]",
     "|| Math | Mwnt â ffos a beili, tua 27 metr ar draws a 4.2 metr o uchder[[cite:cb37-cadw-cefnlloer]]"),
    ("|| Date | Medieval[[cite:cb37-cadw-cefnlloer]]",
     "|| Dyddiad | Canoloesol[[cite:cb37-cadw-cefnlloer]]"),
    ("|| Commote | Mochnant Uwch Rhaeadr, in Southern Powys; later Montgomeryshire, now Powys[[cite:cf-pwen-lloyd-ch8,cb37-lloyd-mochnant]]",
     "|| Cwmwd | Mochnant Uwch Rhaeadr, yn Ne Powys; sir Drefaldwyn wedyn, Powys heddiw[[cite:cf-pwen-lloyd-ch8,cb37-lloyd-mochnant]]"),
    ("|| Protected | A scheduled monument (Cadw MG026)[[cite:cb37-cadw-cefnlloer]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw MG026)[[cite:cb37-cadw-cefnlloer]]"),

    ("## Mochnant Above the Waterfall",
     "## Mochnant Uwch y Rhaeadr"),
    ("Mochnant was a commote of Powys, the ‘fair wooded country’ of the poet Llywarch ap Llywelyn, where the Tanat "
     "broadens beneath the Berwyn. Its church was Llanrhaeadr, the church of St Dogfan, still served by a community of "
     "clergy in the days of Edward I. In the twelfth century the commote was split into two halves, Uwch Rhaeadr and Is "
     "Rhaeadr, above and below the stream that comes down from the great waterfall, and that stream has been a boundary "
     "ever since: first between the two halves of Powys, and later between the counties of Montgomery and "
     "Denbigh.[[cite:cf-pwen-lloyd-ch8]] The split came in 1166, when the two princes Owain Cyfeiliog and Owain Fychan "
     "drove their uncle Iorwerth Goch out of Mochnant and shared it between them, as the Brut "
     "records.[[cite:ch2-brut-1165,cf-pfad-lloyd-1165]]",
     "Cwmwd ym Mhowys oedd Mochnant, ‘gwlad deg goediog’ y bardd Llywarch ap Llywelyn, lle mae Tanad yn lledu "
     "dan y Berwyn. Ei heglwys oedd Llanrhaeadr, eglwys Sant Dogfan, a wasanaethid gan gymuned o glerigwyr o hyd yn "
     "nyddiau Edward I. Yn y ddeuddegfed ganrif rhannwyd y cwmwd yn ddau hanner, Uwch Rhaeadr ac Is Rhaeadr, uwchlaw ac "
     "islaw’r nant sy’n dod i lawr o’r pistyll mawr, a bu’r nant honno’n ffin byth oddi ar hynny: yn gyntaf rhwng dau "
     "hanner Powys, ac yn ddiweddarach rhwng siroedd Trefaldwyn a Dinbych.[[cite:cf-pwen-lloyd-ch8]] Daeth y rhaniad yn "
     "1166, pan yrrodd y ddau dywysog Owain Cyfeiliog ac Owain Fychan eu hewythr Iorwerth Goch o Fochnant a’i rannu "
     "rhyngddynt, fel y cofnoda’r Brut.[[cite:ch2-brut-1165,cf-pfad-lloyd-1165]]"),
    ("Mochnant Uwch Rhaeadr, the upper half, fell to Owain Cyfeiliog, and Mochnant Is Rhaeadr to Owain Fychan. Thomas "
     "Hancock, the historian of the parish, set out the manor that came down from the upper half: Llangynog, Pennant, "
     "Hirnant, part of Llanwddyn, and the townships of Glanhafon, Cefncoch, Nantfyllon, Castellmoch and Marchnant Isaf in "
     "Llanrhaeadr.[[cite:cb36-hancock-mochnant]] Tomen y Cefnlloer stands on the Montgomeryshire side of the parish, in "
     "this upper half, the land of Owain Cyfeiliog and his heirs.[[cite:cb37-rcm-frochas,cb36-hancock-mochnant]] The "
     "lists of commotes always keep the two Mochnants apart, the upper in Powys Wenwynwyn and the lower in Powys Fadog, "
     "and J. E. Lloyd drew from them that the division of 1166 was permanent. The names Powys Wenwynwyn and Powys Fadog themselves arose only after "
     "1195, when a new generation of princes took up the inheritance.[[cite:cb37-lloyd-mochnant]]",
     "Syrthiodd Mochnant Uwch Rhaeadr, yr hanner uchaf, i Owain Cyfeiliog, a Mochnant Is Rhaeadr i Owain Fychan. "
     "Rhestrodd Thomas Hancock, hanesydd y plwyf, y faenor a ddaeth o’r hanner uchaf: Llangynog, Pennant, Hirnant, rhan o "
     "Lanwddyn, a threfgorddau Glanhafon, Cefn-coch, Nantfyllon, Castellmoch a Marchnant Isaf yn "
     "Llanrhaeadr.[[cite:cb36-hancock-mochnant]] Saif Tomen y Cefnlloer ar ochr sir Drefaldwyn i’r plwyf, yn yr hanner "
     "uchaf hwn, tir Owain Cyfeiliog a’i etifeddion.[[cite:cb37-rcm-frochas,cb36-hancock-mochnant]] Mae rhestrau’r "
     "cymydau bob amser yn cadw’r ddau Fochnant ar wahân, yr uchaf ym Mhowys Wenwynwyn a’r isaf ym Mhowys Fadog, a "
     "chasglodd J. E. Lloyd ohonynt fod rhaniad 1166 yn barhaol. Dim ond wedi 1195 y cododd yr enwau Powys Wenwynwyn a Phowys Fadog eu hunain, pan "
     "gymerodd cenhedlaeth newydd o dywysogion yr etifeddiaeth.[[cite:cb37-lloyd-mochnant]]"),

    ("## The Lords of Southern Powys",
     "## Arglwyddi De Powys"),
    ("Owain Cyfeiliog was one of the great princes of his age. He stood with Owain Fychan in 1163 to destroy the royal "
     "castle of Carreghofa, came to the muster of the princes under Owain Gwynedd against Henry II in 1165, and in 1170 "
     "founded the Cistercian abbey of Strata Marcella. Gerald of Wales named him one of three princes in Wales "
     "conspicuous ‘for the justice, wisdom, and moderation of their rule’, and his poem the Drinking-horn of Owain is the "
     "best picture there is of a Welsh prince and his war-band on campaign. In 1195 he handed his lands to his son "
     "Gwenwynwyn and retired to Strata Marcella, where he died in 1197 and lies buried.[[cite:cf-pwen-dwb-owain]] From "
     "Gwenwynwyn the southern half of Powys took its name, Powys Wenwynwyn, and Mochnant Uwch Rhaeadr went with "
     "it.[[cite:cb37-lloyd-mochnant]]",
     "Roedd Owain Cyfeiliog yn un o dywysogion mawr ei oes. Safodd gydag Owain Fychan yn 1163 i ddinistrio castell "
     "brenhinol Carreghwfa, daeth i lu’r tywysogion dan Owain Gwynedd yn erbyn Harri II yn 1165, ac yn 1170 sefydlodd "
     "abaty Sistersaidd Ystrad Marchell. Enwodd Gerallt Gymro ef yn un o dri thywysog yng Nghymru a oedd yn nodedig am "
     "gyfiawnder, doethineb a chymedroldeb eu llywodraeth, a’i gerdd Hirlas Owain yw’r darlun gorau sydd gennym o "
     "dywysog Cymreig a’i osgordd ar ymgyrch. Yn 1195 trosglwyddodd ei diroedd i’w fab Gwenwynwyn ac ymneilltuo i Ystrad "
     "Marchell, lle bu farw yn 1197 ac y’i claddwyd.[[cite:cf-pwen-dwb-owain]] O Wenwynwyn y cafodd hanner deheuol Powys "
     "ei enw, Powys Wenwynwyn, ac aeth Mochnant Uwch Rhaeadr gydag ef.[[cite:cb37-lloyd-mochnant]]"),
    ("The upper half of Mochnant was claimed and held by more than one line of princes in the thirteenth century. In "
     "1241 the king’s court upheld the claim of Llywelyn Fychan and Owain Fychan of Mechain, princes of the line of Owain "
     "Fychan, to Mochnant Uwch Rhaeadr, which Dafydd ap Llywelyn had held with the rest of Powys "
     "Wenwynwyn.[[cite:cb37-lloyd-mochnant,cf-mech-lloyd-v2]] By the middle of the century it was in the hands of "
     "Gwenwynwyn’s son, Gruffudd ap Gwenwynwyn, lord of Cyfeiliog, Mawddwy, Arwystli, Caereinion and the rest of Southern "
     "Powys. On 12 December 1263 Gruffudd made his peace with Llywelyn ap Gruffudd, took him as his lord, and received "
     "back Cyfeiliog, Arwystli, Caereinion and Mochnant. From his castle at Pool he then ruled almost the whole of modern "
     "Montgomeryshire, and until 1274 he stood beside Llywelyn as his ally, joining the campaign of 1271 against "
     "Caerphilly.[[cite:cb37-lloyd-mochnant]]",
     "Hawliwyd a daliwyd hanner uchaf Mochnant gan fwy nag un llinach o dywysogion yn y drydedd ganrif ar ddeg. Yn 1241 "
     "cadarnhaodd llys y brenin hawl Llywelyn Fychan ac Owain Fychan o Fechain, tywysogion o linach Owain Fychan, i Fochnant Uwch "
     "Rhaeadr, a ddaliasai Dafydd ap Llywelyn gyda gweddill Powys Wenwynwyn.[[cite:cb37-lloyd-mochnant,cf-mech-lloyd-v2]] "
     "Erbyn canol y ganrif roedd yn nwylo mab Gwenwynwyn, Gruffudd ap Gwenwynwyn, arglwydd Cyfeiliog, Mawddwy, Arwystli, "
     "Caereinion a gweddill De Powys. Ar 12 Rhagfyr 1263 gwnaeth Gruffudd heddwch â Llywelyn ap Gruffudd, ei gymryd yn "
     "arglwydd, a chael yn ôl Gyfeiliog, Arwystli, Caereinion a Mochnant. O’i gastell yn y Trallwng rheolai wedyn bron y "
     "cyfan o sir Drefaldwyn heddiw, a hyd 1274 safodd gyda Llywelyn fel ei gynghreiriad, gan ymuno yn ymgyrch 1271 yn "
     "erbyn Caerffili.[[cite:cb37-lloyd-mochnant]]"),

    ("## A Neighbour Across the Parish Line",
     "## Cymydog dros Ffin y Plwyf"),
    ("Tomen y Cefnlloer has a neighbour. About a mile to the south-south-east, across the line into the parish of "
     "Llanfyllin, stands Tomen yr Allt, a second scheduled motte, which the Royal Commission in 1910 called ‘a fine and "
     "perfect mound castle, with deep fosse’.[[cite:cb37-cadw-allt,cb37-rcm-frochas]] Llanfyllin lay in Mechain Uwch "
     "Coed, and the struggles of the princes reached it too. In May 1257 Llywelyn ap Gruffudd came into the land of "
     "Gruffudd ap Gwenwynwyn and destroyed the castle of Bodyddon, in a township of Llanfyllin parish, and Lloyd pointed "
     "to Tomen yr Allt, near Abernaint, as the mound of that castle.[[cite:cf-mech-brut,cf-mech-lloyd-v2]] The "
     "Commission surveyed the two mounds on the same day, 13 June 1910.[[cite:cb37-rcm-frochas]]",
     "Mae gan Domen y Cefnlloer gymydog. Tua milltir i’r de-dde-ddwyrain, dros y ffin i blwyf Llanfyllin, saif Tomen yr "
     "Allt, ail fwnt cofrestredig, a alwodd y Comisiwn Brenhinol yn 1910 yn ‘a fine and perfect mound castle, with deep "
     "fosse’.[[cite:cb37-cadw-allt,cb37-rcm-frochas]] Roedd Llanfyllin ym Mechain Uwch Coed, a chyrhaeddodd brwydrau’r "
     "tywysogion yno hefyd. Ym Mai 1257 daeth Llywelyn ap Gruffudd i dir Gruffudd ap Gwenwynwyn a dinistrio castell "
     "Bodyddon, mewn trefgordd ym mhlwyf Llanfyllin, a chyfeiriodd Lloyd at Domen yr Allt, ger Abernaint, fel twmpath y "
     "castell hwnnw.[[cite:cf-mech-brut,cf-mech-lloyd-v2]] Archwiliodd y Comisiwn y ddwy domen ar yr un diwrnod, 13 "
     "Mehefin 1910.[[cite:cb37-rcm-frochas]]"),
    ("Below the ridge lies the town of Llanfyllin. Its people received their first "
     "charter of incorporation from Llywelyn ap Gruffudd ap Gwenwynwyn in the time of Edward I; the charter let the "
     "burgesses pursue thieves for a league from the town, and it was confirmed by Edward de Charlton, lord of Powys, in "
     "the sixth year of Henry V, and again by later lords and by Queen Elizabeth.[[cite:cf-mech-lewis-llanfyllin]] In "
     "Mechain below the Forest the heirs of Owain Fychan ruled on, over a smaller realm, until the end of the thirteenth "
     "century, while Mechain above the Forest, with Llanfyllin, was the land of Gruffudd ap "
     "Gwenwynwyn.[[cite:cf-mech-dwb-owain,cf-mech-lloyd-v2,cf-mech-brut]] So the mound on Moel Frochas stood at the "
     "meeting of Mochnant and Mechain, in the lands of the house of Gwenwynwyn.[[cite:cb37-lloyd-mochnant,cf-mech-lloyd-v2]]",
     "O dan y grib mae tref Llanfyllin. Cafodd ei phobl eu siarter ymgorffori gyntaf gan "
     "Lywelyn ap Gruffudd ap Gwenwynwyn yn amser Edward I; caniatâi’r siarter i’r bwrdeisiaid ymlid lladron hyd at "
     "tua thair milltir o’r dref, ac fe’i cadarnhawyd gan Edward de Charlton, arglwydd Powys, yn chweched flwyddyn Harri V, ac "
     "eto gan arglwyddi diweddarach a chan y Frenhines Elisabeth.[[cite:cf-mech-lewis-llanfyllin]] Ym Mechain Is Coed daliodd "
     "etifeddion Owain Fychan i reoli, dros deyrnas lai, hyd ddiwedd y drydedd ganrif ar ddeg, tra oedd "
     "Mechain Uwch Coed, gyda Llanfyllin, yn dir Gruffudd ap Gwenwynwyn.[[cite:cf-mech-dwb-owain,cf-mech-lloyd-v2,cf-mech-brut]] "
     "Felly safai’r domen ar Foel Frochas, lle’r oedd Mochnant a Mechain yn cwrdd, yn nhiroedd tŷ Gwenwynwyn."
     "[[cite:cb37-lloyd-mochnant,cf-mech-lloyd-v2]]"),

    ("## The Mound on Moel Frochas",
     "## Y Domen ar Foel Frochas"),
    ("A motte, Cadw explains, is a large conical or pyramidal mound of earth or stone, usually ringed by a wet or dry "
     "ditch and crowned by a tower of timber or stone. Tomen y Cefnlloer is such a mound, set towards the western end of "
     "a ridge that runs east and west, with steep slopes falling away on the north and south. It is about 27 to 28 "
     "metres across and 4.2 metres high, with a somewhat uneven top about 10 metres by 8. On its eastern side lies a "
     "bailey, a platform with cut-back slopes about 18 metres by 22, and there may be a second platform on the "
     "west.[[cite:cb37-cadw-cefnlloer]] Cadw counts the site well preserved, an important relic of the medieval "
     "landscape, with a strong likelihood that the remains of its buildings and undisturbed deposits still lie in the "
     "ground.[[cite:cb37-cadw-cefnlloer]]",
     "Twmpath mawr conigol neu byramidaidd o bridd neu garreg yw mwnt, eglura Cadw, fel arfer â ffos wlyb neu sych o’i "
     "gwmpas a thŵr o bren neu garreg ar ei ben. Twmpath o’r fath yw Tomen y Cefnlloer, tua phen gorllewinol crib sy’n "
     "rhedeg o’r dwyrain i’r gorllewin, â llethrau serth yn disgyn ar y gogledd a’r de. Mae tua 27 i 28 metr ar draws a "
     "4.2 metr o uchder, â chopa braidd yn anwastad tua 10 metr wrth 8. Ar ei ochr ddwyreiniol mae beili, llwyfan â "
     "llethrau wedi’u torri’n ôl, tua 18 metr wrth 22, ac efallai fod ail lwyfan ar y gorllewin.[[cite:cb37-cadw-cefnlloer]] "
     "Mae Cadw yn cyfrif y safle wedi’i gadw’n dda, yn grair pwysig o’r dirwedd ganoloesol, gyda thebygolrwydd cryf fod "
     "olion ei adeiladau a dyddodion heb eu cyffwrdd yn dal yn y ddaear.[[cite:cb37-cadw-cefnlloer]]"),
    ("The Royal Commission’s surveyors came on 13 June 1910 and listed the site as ‘Domen Moel Frochas’, among the mounds "
     "with enclosures. They found it at the end and on the highest point of Moel Frochas, with the ground falling sharply "
     "on every side except along the line of the hill, ‘and with splendid prospects of the country around’. The mound "
     "rose about 20 feet from a shallow ditch. The ditch had once run right round it, but on the north it had been filled "
     "with earth shovelled off the top of the mound by diggers in the past. The enclosure lay on the east, the side most "
     "open to attack, shaped like a horseshoe with its banks bowed gently outward.[[cite:cb37-rcm-frochas]]",
     "Daeth syrfewyr y Comisiwn Brenhinol ar 13 Mehefin 1910 a rhestru’r safle fel ‘Domen Moel Frochas’, ymhlith y "
     "twmpathau â llociau. Cawsant hi ym mhen ac ar fan uchaf Moel Frochas, â’r tir yn disgyn yn serth ar bob ochr ond ar "
     "hyd llinell y bryn, a golygfeydd ysblennydd o’r wlad o’i chwmpas. Codai’r twmpath tua 20 troedfedd o ffos fas. Bu’r "
     "ffos unwaith yn rhedeg yr holl ffordd o’i chwmpas, ond ar y gogledd fe’i llenwyd â phridd a rawiwyd oddi ar ben y "
     "twmpath gan gloddwyr gynt. Roedd y lloc ar y dwyrain, yr ochr fwyaf agored i ymosodiad, ar ffurf pedol â’i gloddiau "
     "wedi’u plygu ychydig tuag allan.[[cite:cb37-rcm-frochas]]"),
    ("Thomas Hancock had described the same mound almost forty years before, in his history of the parish printed in 1871. He "
     "placed it on the farm of Moelfroches, on the summit of the ridge crossed by the road from Llanfyllin to "
     "Llanrhaeadr, ‘a conspicuous object at a distance’, with a commanding view from its top over several mountain passes "
     "and valleys. It was partly moated and had two outworks on its eastern side. A deep trench across its centre showed "
     "that it had been dug into, by country labourers, it was said, hunting for hidden treasure. ‘A few articles and "
     "weapons were found,’ Hancock wrote, ‘but we have failed to get a clue to their description or "
     "destination.’[[cite:cb37-hancock-cefnllawr]]",
     "Roedd Thomas Hancock wedi disgrifio’r un domen bron ddeugain mlynedd ynghynt, yn ei hanes o’r plwyf a argraffwyd yn "
     "1871. Fe’i gosododd ar fferm Moelfroches, ar ben y grib a groesir gan y ffordd o Lanfyllin i Lanrhaeadr, yn "
     "wrthrych amlwg o bell, gyda golwg eang o’i phen dros sawl bwlch mynydd a dyffryn. Roedd ffos yn rhannol o’i chwmpas "
     "ac roedd ganddi ddau allwaith ar ei hochr ddwyreiniol. Dangosai ffos ddofn ar draws ei chanol iddi gael ei chloddio, "
     "gan weithwyr y wlad, meddid, yn chwilio am drysor cudd. Cafwyd ychydig o bethau ac arfau, ysgrifennodd Hancock, ond "
     "methwyd cael gwybod beth oeddent na ble’r aethant.[[cite:cb37-hancock-cefnllawr]]"),

    ("## Llawr Son of Llywarch",
     "## Llawr fab Llywarch"),
    ("The mound has gone by several names. Hancock called it Tomen Cefnlloer, Cefnllawr or Tomen Moelfroches; the Royal "
     "Commission listed it as Domen Moel Frochas, and noted that people of the district called it ‘Tomen Cenllor’, which "
     "had become ‘Tomen yr Cefn lle oer’ on the Ordnance map.[[cite:cb37-hancock-cefnllawr,cb37-rcm-frochas]] The name "
     "carries a tradition of the parish. Hancock recorded that it came from Llawr, one of the sons of Llywarch Hen, prince "
     "and poet of the sixth century, who fought and fell here. The old verses of Llywarch name his sons, ‘Selyv, Heilyn, "
     "Llawr, Lliver’, and tell where they lie: ‘The grave of Gwell is in Rhiw Velen, The grave of Sawyl is in Llangollen, "
     "Llavyr is entombed in Bwlch Llorien.’[[cite:cb37-hancock-cefnllawr]]",
     "Aeth y domen dan sawl enw. Galwodd Hancock hi’n Domen Cefnlloer, Cefnllawr neu Domen Moelfroches; rhestrodd y "
     "Comisiwn Brenhinol hi fel Domen Moel Frochas, a nodi bod pobl yr ardal yn ei galw’n ‘Tomen Cenllor’, a aethai’n "
     "‘Tomen yr Cefn lle oer’ ar fap yr Arolwg Ordnans.[[cite:cb37-hancock-cefnllawr,cb37-rcm-frochas]] Mae’r enw’n cario "
     "traddodiad y plwyf. Cofnododd Hancock ei fod yn dod o Lawr, un o feibion Llywarch Hen, tywysog a bardd o’r chweched "
     "ganrif, a fu’n ymladd ac a syrthiodd yma. Mae hen benillion Llywarch yn enwi ei feibion, ‘Selyf, Heilyn, Llawr, "
     "Lliver’, ac yn dweud ble maent yn gorwedd: ‘Bedd Gwell yn y Rhiw Velen, Bedd Sawyl yn Llangollen, Gwarcheidw Llavyr "
     "Bwlch Llorien.’[[cite:cb37-hancock-cefnllawr]]"),
    ("From the top of the mound, Hancock wrote, Bwlch Llorien can be seen, the pass now called Llorian or Lloran, which "
     "enters Llanrhaeadr parish on the north-east, with Moel Llorian above it and a lone standing stone on its crown. The "
     "other sons have their places close by. Heilyn is remembered in Moel Heilyn, a summit just opposite and within "
     "bow-shot of the mound, and in the path called Llwybr Heilyn, while Lliver lives on in Rhos Lliver and Rhos Llivorion "
     "nearby.[[cite:cb37-hancock-cefnllawr]] In the same year J. Graham Williams of Pwllheli, writing to the Powys-land "
     "Club about this mound and Tomen yr Allt, set them beside Tomen y Mur, Dolbenmaen and Nefyn and held that they had "
     "been raised as mounds of judicature, places of assembly like the Tynwald in the Isle of Man.[[cite:cb37-williams-tomen]]",
     "O ben y domen, ysgrifennodd Hancock, gellir gweld Bwlch Llorien, y bwlch a elwir bellach yn Llorian neu Lloran, sy’n "
     "dod i blwyf Llanrhaeadr ar y gogledd-ddwyrain, gyda Moel Llorian uwch ei ben a maen hir unig ar ei chopa. Mae gan y "
     "meibion eraill eu lleoedd gerllaw. Cofir Heilyn ym Moel Heilyn, copa gyferbyn ac o fewn ergyd bwa i’r domen, ac yn y "
     "llwybr a elwir Llwybr Heilyn, tra bo Lliver yn fyw yn Rhos Lliver a Rhos Llivorion gerllaw.[[cite:cb37-hancock-cefnllawr]] "
     "Yn yr un flwyddyn ysgrifennodd J. Graham Williams o Bwllheli at Glwb Powys-land am y domen hon a Thomen yr Allt, "
     "gan eu gosod ochr yn ochr â Thomen y Mur, Dolbenmaen a Nefyn, a dal iddynt gael eu codi yn dwmpathau barn, mannau "
     "ymgynnull fel y Tynwald ar Ynys Manaw.[[cite:cb37-williams-tomen]]"),

    ("## A Mound Between Two Towns",
     "## Tomen rhwng Dwy Dref"),
    ("Tomen y Cefnlloer still stands on its ridge between Llanrhaeadr and Llanfyllin, with its ditch, its bailey on the "
     "east and its view over the passes, much as the Royal Commission found it in 1910.[[cite:cb37-cadw-cefnlloer,cb37-rcm-frochas]] "
     "It belongs to the upper half of Mochnant, the share that fell to Owain Cyfeiliog in 1166 and passed to Gwenwynwyn "
     "and to Gruffudd ap Gwenwynwyn, whose lands reached right across Southern Powys. A mile away stands Tomen yr Allt, "
     "and below lies Llanfyllin, the town that took its first charter from a prince of the same "
     "house.[[cite:cb37-lloyd-mochnant,cb37-cadw-allt,cf-mech-lewis-llanfyllin]] The stream of the Rhaeadr, which the two "
     "Owains made their boundary, remains a boundary still, and the mound keeps in its names the story of Llawr and the "
     "sons of Llywarch.[[cite:cf-pwen-lloyd-ch8,cb37-hancock-cefnllawr]]",
     "Saif Tomen y Cefnlloer o hyd ar ei chrib rhwng Llanrhaeadr a Llanfyllin, gyda’i ffos, ei beili ar y dwyrain a’i "
     "golygfa dros y bylchau, fwy neu lai fel y’i cafodd y Comisiwn Brenhinol yn 1910.[[cite:cb37-cadw-cefnlloer,cb37-rcm-frochas]] "
     "Perthyn i hanner uchaf Mochnant, y gyfran a syrthiodd i Owain Cyfeiliog yn 1166 ac a aeth i Wenwynwyn ac i "
     "Ruffudd ap Gwenwynwyn, yr oedd ei diroedd yn ymestyn ar draws De Powys. Filltir i ffwrdd saif Tomen yr Allt, ac "
     "islaw mae Llanfyllin, y dref a gafodd ei siarter gyntaf gan dywysog o’r un tŷ.[[cite:cb37-lloyd-mochnant,cb37-cadw-allt,cf-mech-lewis-llanfyllin]] "
     "Mae nant y Rhaeadr, a wnaeth y ddau Owain yn ffin iddynt, yn ffin o hyd, ac mae’r domen yn cadw yn ei henwau hanes "
     "Llawr a meibion Llywarch.[[cite:cf-pwen-lloyd-ch8,cb37-hancock-cefnllawr]]"),

    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> town-llanfyllin.html | Llanfyllin",
     "-> town-llanfyllin.html | Llanfyllin"),
    ("-> town-llanrhaeadr-ym-mochnant.html | Llanrhaeadr-ym-Mochnant",
     "-> town-llanrhaeadr-ym-mochnant.html | Llanrhaeadr-ym-Mochnant"),
    ("-> place-tomen-cefn-glaniwrch.html | Tomen Cefn Glaniwrch",
     "-> place-tomen-cefn-glaniwrch.html | Tomen Cefn Glaniwrch"),
    ("-> place-cantref-powys-wenwynwyn.html | Powys Wenwynwyn",
     "-> place-cantref-powys-wenwynwyn.html | Powys Wenwynwyn"),
    ("-> place-cantref-mechain.html | The Cantref of Mechain",
     "-> place-cantref-mechain.html | Cantref Mechain"),
    ("-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
     "-> person-owain-cyfeiliog.html | Owain Cyfeiliog"),
    ("-> person-gwenwynwyn.html | Gwenwynwyn",
     "-> person-gwenwynwyn.html | Gwenwynwyn"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd"),
    ("-> person-llywarch-hen.html | Llywarch Hen",
     "-> person-llywarch-hen.html | Llywarch Hen"),
    ("-> place-maen-beuno-and-the-standing-stones-of-mochnant.html | The Standing Stones of Mochnant",
     "-> place-maen-beuno-and-the-standing-stones-of-mochnant.html | Meini Hirion Mochnant"),
])

_PLACE_1 = ("tomen-y-cefnlloer", "Tomen y Cefnlloer", "Tomen y Cefnlloer", "medieval", 52.79347, -3.30841,
         "1066–1540", "castle", "",
         "The castle mound on the ridge of Moel Frochas between Llanrhaeadr-ym-Mochnant and Llanfyllin, in the commote of Mochnant Uwch Rhaeadr that fell to Owain Cyfeiliog in 1166.",
         "Y twmpath castell ar grib Moel Frochas rhwng Llanrhaeadr-ym-Mochnant a Llanfyllin, yng nghwmwd Mochnant Uwch Rhaeadr a syrthiodd i Owain Cyfeiliog yn 1166.")

_PHOTO_1 = {"tomen-y-cefnlloer": ("Llanfyllin High Street - geograph.org.uk - 1923090.jpg",
                               "The High Street, Llanfyllin, the town below the ridge, some two and a third miles south-east of the mound",
                               "Y Stryd Fawr, Llanfyllin, y dref islaw’r grib, tua dwy filltir a thraean i’r de-ddwyrain o’r domen",
                               "nick macneill, CC BY-SA 2.0")}


# ---------- tomen-y-clawdd ----------
# ---------- Tomen y Clawdd (fragment for src/place_long_castle_b37.py; uses the b36 helpers _s, _page, _AO, _BHO,
# _SAM, _CADW, _LLOYD, _LEWIS, _MORGAN, _LLOYD2_URL). New place "tomen-y-clawdd". No place, LONG, GROW or ADD entry
# existed before (only the castles_data.json map row, Q20601883), so nothing old was taken out. New sources, prefix
# cb37-, each opened and read on 1 January 2027: Cadw scheduled-monument full report GM064 (record 3466); Samuel Lewis,
# Lantwit-Vairdre (BHO); J. E. Lloyd, History of Wales vol. 2, pp. 441, 674, 703, 723-724, 753; Brut y Tywysogion
# (Rolls 1860) pp. 332-333; G. T. Clark, The Land of Morgan (1883) pp. 106, 109, 116; J. S. Corbett, 'Llantrissant
# Castle', Archaeologia Cambrensis 6th ser. vol. 1 (1901) pp. 1-2; J. S. Corbett, Glamorgan: Papers and Notes on the
# Lordship and its Members (1925) pp. 41, 54-56, 60-61, 256. Older keys reused for what their notes say: la-lloyd,
# la-dwb-caradog, la-dwb-morgan, la-charters, la-gerald, la-brut, cf-lloyd-507, cf-lloyd-544, cf-gerald-ivor,
# cf-lloyd-679, cb20-lloyd-miskin, cb20-clark-tiriarll, f10c-lewis-knighton.
# Not reached from the cloud: the RCAHMW Glamorgan Inventory vol. III part 1a (Early Castles, 1991) is not on the
# Internet Archive; Coflein, Gatehouse and ancientmonuments.uk answer 403. So the page gives no measurements of the
# mound (a search snippet gave 3.3m high and a 21m top, but I could not open the record) and no other names for it.
# Left out: Clark's note that Hywel ap Maredudd blinded his uncle Morgan ap Cadwallon in 1228 and burned St Nicholas
# and St Hilary in 1229 (house rule: nothing negative about Welsh figures); who raised the mound (no source says).

_BRUT37 = ("ed. John Williams ab Ithel, Rolls Series (London: Longman, 1860); Internet Archive",
           "gol. John Williams ab Ithel, Cyfres y Rolls (Llundain: Longman, 1860); Internet Archive")
_CORB25 = ("John Stuart Corbett, for the Cardiff Naturalists’ Society (Cardiff, 1925); Internet Archive",
           "John Stuart Corbett, i Gymdeithas Naturiaethwyr Caerdydd (Caerdydd, 1925); Internet Archive")
_CORB25_URL = _AO + "glamorganpapersn0000john"
_CORB01 = ("John Stuart Corbett, Archaeologia Cambrensis, 6th series, vol. I (London, 1901); Internet Archive",
           "John Stuart Corbett, Archaeologia Cambrensis, 6ed gyfres, cyf. I (Llundain, 1901); Internet Archive")

_s("cb37-cadw-clawdd", "Cadw", "Cadw", "Tomen y Clawdd: scheduled monument GM064, full report", *_CADW,
   "Reference GM064, ‘Tomen y Clawdd’; Rhondda Cynon Taff, community of Llantwit Fardre; easting 309161, northing "
   "186476; Defence, motte, medieval. The remains of a motte of the medieval period (c. 1066–1540 AD). Tomen y Clawdd "
   "is situated at the confluence of two streams on high ground on the edge of the uplands. ‘The uplands were under "
   "Welsh control and this area may have marked the northern limit of Norman control in this region.’ This earthwork "
   "castle consists of a motte with steep sides with a circular, flat top. The ditch is boggy in places and may "
   "originally have held water. Of national importance for its potential to enhance knowledge of medieval defensive "
   "practices; well preserved and an important relic of the medieval landscape; a strong probability of structural "
   "evidence and intact associated deposits.",
   "Cyfeirnod GM064, ‘Tomen y Clawdd’; Rhondda Cynon Taf, cymuned Llanilltud Faerdref; dwyreiniad 309161, gogleddiad "
   "186476; amddiffynnol, mwnt, canoloesol. Olion mwnt o’r cyfnod canoloesol (tua 1066–1540 OC). Saif Tomen y Clawdd "
   "lle mae dwy nant yn cwrdd, ar dir uchel ar ymyl yr ucheldir. Roedd yr ucheldir dan reolaeth y Cymry, ac efallai mai "
   "yma yr oedd terfyn gogleddol rheolaeth y Normaniaid yn y fro. Mwnt ag ochrau serth a phen crwn, gwastad yw’r "
   "castell pridd hwn. Mae’r ffos yn gorsiog mewn mannau ac efallai iddi ddal dŵr yn wreiddiol. O bwysigrwydd "
   "cenedlaethol am ei botensial i ehangu ein gwybodaeth am ddulliau amddiffyn canoloesol; wedi’i gadw’n dda ac yn "
   "grair pwysig o’r dirwedd ganoloesol; tebygolrwydd cryf o dystiolaeth adeileddol a dyddodion cysylltiedig cyfan.",
   _SAM + "3466")

_s("cb37-lewis-vairdre", "Lewis", "Lewis", "A Topographical Dictionary of Wales: Lantwit-Vairdre", *_LEWIS,
   "‘LANTWIT-VAIRDRE (LLAN-ILLTYD-FAERDRE), a parish, in the union of Cardiff, hundred of Miskin, county of "
   "Glamorgan, South Wales, 2 miles (E.N.E.) from Llantrissent; comprising the Higher and Lower divisions, and "
   "containing 2192 inhabitants. This parish is bordered on the east by the river Tâf, and abounds with coal’; the "
   "tin-works of Messrs Crawshay at Treforest; the church, dedicated to St Illtyd, ‘is situated in a sequestered spot, "
   "and surrounded only by a few cottages’; Morgan Griffith in 1644 left a rent-charge of £2 for four poor families and "
   "twenty marks towards four houses near the church.",
   "‘LANTWIT-VAIRDRE (LLAN-ILLTYD-FAERDRE)’, plwyf yn undeb Caerdydd, hwndrwd Meisgyn, sir Forgannwg, 2 filltir i’r "
   "dwyrain-gogledd-ddwyrain o Lantrisant; yn cynnwys y rhaniadau Uchaf ac Isaf, a 2,192 o drigolion. Ffinir y plwyf "
   "ar y dwyrain gan afon Taf, ac mae’n llawn glo; gwaith tun y Meistri Crawshay yn Nhrefforest; saif yr eglwys, a "
   "gysegrwyd i Sant Illtud, ‘mewn man diarffordd, heb ddim ond ychydig fythynnod o’i chwmpas’; gadawodd Morgan "
   "Griffith yn 1644 rent-dâl o £2 i bedwar teulu tlawd ac ugain marc tuag at bedwar tŷ ger yr eglwys.",
   _BHO + "pp459-473")

_s("cb37-lloyd-clawdd-441", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. 2, pp. 440–441", *_LLOYD,
   "pp. 440–441: Robert fitz Hamon kept the coast from the Rhymney to the Afan; the land between the Neath and the Afan "
   "was bestowed on the dispossessed dynasty, and Iestyn’s son Caradog became lord of Rhwng Nedd ac Afan; ‘The regions "
   "of Meisgyn, Glyn Rhondda and Senghenydd were left in the hands of the Welsh, who ranged over the wide moorlands with "
   "their sheep and cattle and from time to time reminded their more prosperous neighbours of the plain by sudden raids "
   "upon them of the ancient and unforgotten claims of a conquered people’.",
   "tt. 440–441: cadwodd Robert fitz Hamon yr arfordir o Rymni i Afan; rhoddwyd y tir rhwng Nedd ac Afan i’r llinach a "
   "ddifeddiannwyd, a daeth Caradog fab Iestyn yn arglwydd Rhwng Nedd ac Afan; gadawyd Meisgyn, Glynrhondda a "
   "Senghennydd yn nwylo’r Cymry, a grwydrai’r rhosydd eang gyda’u defaid a’u gwartheg, gan atgoffa eu cymdogion "
   "cyfoethocach ar y gwastadedd, drwy gyrchoedd sydyn, o hen hawliau diangof pobl a orchfygwyd.",
   _LLOYD2_URL)

_s("cb37-lloyd-clawdd-hywel", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. 2, p. 674 and note 109", *_LLOYD,
   "p. 674: in the war of 1231 Llywelyn crossed the mountains to Neath; ‘He had the help of the Welsh princes of "
   "Glamorgan, Rhys ap Gruffydd, Hywel ap Maredudd, and Morgan Gam, and at the end of June with their aid took and "
   "razed to the ground the castle of Neath, a success soon followed by the capture of Kidwelly’. Note 109: Rhys was "
   "the son of Gruffydd ab Ifor and, like his father, lord of Senghenydd; ‘Hywel was the son of Maredudd ap Caradog ab "
   "Iestyn and his portion of Morgannwg was Miskin, to which he seems in 1228 to have added Glyn Rhondda, held by his "
   "cousin, Morgan ap Cadwallon’; Morgan Gam inherited Rhwng Nedd ac Afan from his father, Morgan ap Caradog ab Iestyn.",
   "t. 674: yn rhyfel 1231 croesodd Llywelyn y mynyddoedd i Gastell-nedd; cafodd help tywysogion Cymreig Morgannwg, "
   "Rhys ap Gruffudd, Hywel ap Maredudd a Morgan Gam, ac ar ddiwedd Mehefin, gyda’u cymorth, cipiodd gastell Nedd a’i "
   "chwalu i’r llawr, a chipio Cydweli yn fuan wedyn. Nodyn 109: mab Gruffudd ab Ifor oedd Rhys ac, fel ei dad, "
   "arglwydd Senghennydd; mab Maredudd ap Caradog ab Iestyn oedd Hywel, a’i gyfran ef o Forgannwg oedd Meisgyn; "
   "ymddengys iddo ychwanegu ati yn 1228 Glynrhondda, a ddelid gan ei gefnder Morgan ap Cadwallon; etifeddodd Morgan Gam "
   "Rwng Nedd ac Afan gan ei dad, Morgan ap Caradog ab Iestyn.",
   _LLOYD2_URL)

_s("cb37-lloyd-clawdd-1245", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. 2, p. 703, note", *_LLOYD,
   "p. 703, note: the list of Dafydd ap Llywelyn’s allies at the beginning of 1245 (Rymer, i. 258) includes, in "
   "Glamorgan, ‘Rhys ap Gruffydd, Hywel ap Maredudd and the son of Morgan Crookback’, with Llywelyn ap Gruffydd, the "
   "future prince of Wales, among the allies from the north.",
   "t. 703, nodyn: mae rhestr cynghreiriaid Dafydd ap Llywelyn ar ddechrau 1245 (Rymer, i. 258) yn cynnwys, ym "
   "Morgannwg, Rhys ap Gruffudd, Hywel ap Maredudd a mab Morgan Gam, gyda Llywelyn ap Gruffudd, tywysog Cymru i ddod, "
   "ymhlith y cynghreiriaid o’r gogledd.",
   _LLOYD2_URL)

_s("cb37-lloyd-clawdd-1258", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. 2, pp. 723–724", *_LLOYD,
   "pp. 723–724: early in 1258 ‘Every Welsh prince except Gruffydd ap Gwenwynwyn was now on his side’; at an assembly "
   "of the magnates of all Wales Llywelyn received their homage and began to style himself ‘prince of Wales’; he "
   "allied himself with the national party in Scotland, and on 18 March 1258 the Earl of Menteith and his associates "
   "put in the hands of the Welsh envoy, Gwion of Bangor, a document in which they bound themselves to make no separate "
   "peace; the names in that document may well be regarded as a list of those present at the assembly; the earliest "
   "datable use of the title ‘prince of Wales’ by Llywelyn is in the Scottish agreement.",
   "tt. 723–724: yn gynnar yn 1258 roedd pob tywysog Cymreig ond Gruffudd ap Gwenwynwyn ar ei ochr; mewn cynulliad o "
   "wŷr mawr Cymru gyfan derbyniodd Llywelyn eu gwrogaeth a dechrau ei alw ei hun yn ‘dywysog Cymru’; gwnaeth gynghrair "
   "â’r blaid genedlaethol yn yr Alban, ac ar 18 Mawrth 1258 rhoddodd Iarll Menteith a’i gymdeithion i’r llysgennad "
   "Cymreig, Gwion o Fangor, ddogfen yn eu rhwymo i beidio â gwneud heddwch ar wahân; gellir ystyried yr enwau yn y "
   "ddogfen yn rhestr o’r rhai a oedd yn y cynulliad; yn y cytundeb â’r Alban y ceir y defnydd cynharaf y gellir ei "
   "ddyddio o’r teitl ‘tywysog Cymru’ gan Lywelyn.",
   _LLOYD2_URL)

_s("cb37-lloyd-clawdd-1268", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. 2, p. 753", *_LLOYD,
   "p. 753: early in 1268 Gilbert de Clare began the building of Caerphilly; in September 1268, after a conference "
   "with royal commissioners at Montgomery, Llywelyn and Gilbert agreed at Gwenddwr in Cantref Selyf to lay their "
   "claims before four Welsh and four English arbiters, ‘and in the meantime Llywelyn was allowed to retain Senghenydd "
   "north of the Caeach and Miskin north of Pontypridd’; in October 1270 war blazed out again and Llywelyn destroyed "
   "the castle at Caerphilly.",
   "t. 753: yn gynnar yn 1268 dechreuodd Gilbert de Clare godi Caerffili; ym Medi 1268, wedi cynhadledd gyda "
   "chomisiynwyr y brenin yn Nhrefaldwyn, cytunodd Llywelyn a Gilbert yng Ngwenddwr yng Nghantref Selyf i roi eu "
   "hawliau gerbron pedwar canolwr Cymreig a phedwar Saesneg, a chafodd Llywelyn gadw yn y cyfamser Senghennydd i’r "
   "gogledd o’r Caeach a Meisgyn i’r gogledd o Bontypridd; ym mis Hydref 1270 torrodd rhyfel allan eto a dinistriodd "
   "Llywelyn y castell yng Nghaerffili.",
   _LLOYD2_URL)

_s("cb37-brut-clawdd-1246", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, or the Chronicle of the "
   "Princes, pp. 332–333 (year 1246)", *_BRUT37,
   "Year 1246: ‘a rainy year’; Dafydd son of Llywelyn died at Aber in March and was buried with his father at "
   "Aberconwy; Maelgwn the Little fled into Gwynedd to Owain and Llywelyn, the sons of Gruffudd; ‘and Maelgwn the "
   "Little and Howel, son of Maredudd of Glamorgan, who were then along with them in Gwynedd, being entirely "
   "dispossessed by the earl of Clare. And when they became acquainted with that, they kept themselves in the "
   "mountains and the wilds.’ Welsh text (p. 332): ‘a Howel ab Maredud o wlat Uorgan a oed yna y gyt ac wynt "
   "yGwyned wedy y digyuoethi yn gwbyl o iarll Clar’; ‘yd ymgadwassant yny mynydoed ar ynyalwch’.",
   "Blwyddyn 1246: ‘blwydyn glawawc’; bu farw Dafydd ap Llywelyn yn Aber ym mis Mawrth a’i gladdu gyda’i dad yn "
   "Aberconwy; ffodd Maelgwn Fychan i Wynedd at Owain a Llywelyn, meibion Gruffudd; testun Cymraeg (t. 332): ‘a Howel "
   "ab Maredud o wlat Uorgan a oed yna y gyt ac wynt yGwyned wedy y digyuoethi yn gwbyl o iarll Clar. A gwedy gwybot o "
   "nadunt hynny yd ymgadwassant yny mynydoed ar ynyalwch.’",
   _AO + "brutytywysogiono00cara")

_s("cb37-clark-clawdd-howel", "Clark, The Land of Morgan", "Clark, The Land of Morgan",
   "The Land of Morgan: being a Contribution towards the History of the Lordship of Glamorgan, pp. 106, 109, 116",
   *_MORGAN,
   "p. 106: 25 July 1242, a dispute arose between Howel ap Meredith, Rhys ap Griffith and Gilbert de Turberville "
   "‘touching an infraction of the truce in Miscin and Senghenydd’; the Abbot of Tewkesbury, William de Cardiff, James "
   "de Clare and others of the earl’s friends summoned a ‘comitatus’ at Cardiff on 28 July, took hostages from the "
   "Welshmen and lodged them in Cardiff Castle. p. 109: in 1245 Henry summoned certain Welsh lords to do homage to him "
   "at Westminster on 30 April, among them the son of Morgan Gam and Howel ap Meredith; ‘The latter had been disseized "
   "of his lands by the Earl.’ p. 116: in 1258 ‘Howel ap Meredith and the Welsh leaders had made an alliance with "
   "Scotland.’",
   "t. 106: 25 Gorffennaf 1242, cododd anghydfod rhwng Hywel ap Maredudd, Rhys ap Gruffudd a Gilbert de Turberville "
   "ynghylch torri’r cadoediad ym Meisgyn a Senghennydd; galwodd Abad Tewkesbury, William de Cardiff, James de Clare a "
   "chyfeillion eraill yr iarll ‘comitatus’ yng Nghaerdydd ar 28 Gorffennaf, cymryd gwystlon gan y Cymry a’u cadw yng "
   "Nghastell Caerdydd. t. 109: yn 1245 galwodd Harri rai o arglwyddi Cymru i wneud gwrogaeth iddo yn San Steffan ar 30 "
   "Ebrill, yn eu plith mab Morgan Gam a Hywel ap Maredudd; roedd yr iarll wedi dwyn tiroedd Hywel oddi arno. t. 116: yn "
   "1258 roedd Hywel ap Maredudd ac arweinwyr y Cymry wedi gwneud cynghrair â’r Alban.",
   _AO + "landofmorganbein00clarrich")

_s("cb37-corbett-clawdd-1901", "Corbett, Llantrissant Castle", "Corbett, Castell Llantrisant",
   "Llantrissant Castle, Archaeologia Cambrensis 1901, pp. 1–2", *_CORB01,
   "pp. 1–2: Fitz-Hamon’s conquest was very far from complete; ‘The great Lordships of Senghenydd, Miscin and "
   "Glynrhondda, comprising the whole of the north-east of the county, remained in the hands of Welsh Lords until "
   "about the middle of the thirteenth century’; Miscin ‘extends from the Brecknockshire border on the north to the "
   "parish of Llandaff on the south’; a Penrice document dated 1246, printed in Clark’s Cartae (vol. iii, p. 424), "
   "refers to the ‘ballivi castrorum de Neth et Landtrissen’, showing that a castle then existed at Llantrisant, about "
   "the date at which Howel ap Meredith, the last Welsh lord of Miskin, was dispossessed by Richard de Clare, as the "
   "Brut confirms under 1246.",
   "tt. 1–2: roedd concwest Fitz-Hamon ymhell o fod yn gyflawn; arhosodd arglwyddiaethau mawr Senghennydd, Meisgyn a "
   "Glynrhondda, sef holl ogledd-ddwyrain y sir, yn nwylo arglwyddi Cymreig hyd tua chanol y drydedd ganrif ar ddeg; "
   "ymestyn Meisgyn o ffin sir Frycheiniog yn y gogledd hyd blwyf Llandaf yn y de; mae dogfen o Benrhys, dyddiedig 1246, "
   "a argraffwyd yn Cartae Clark (cyf. iii, t. 424), yn sôn am ‘ballivi castrorum de Neth et Landtrissen’, sy’n dangos "
   "bod castell yn Llantrisant erbyn hynny, tua’r adeg y difeddiannwyd Hywel ap Maredudd, arglwydd Cymreig olaf "
   "Meisgyn, gan Richard de Clare, fel y cadarnha’r Brut dan 1246.",
   _AO + "sim_archaeologia-cambrensis_1901-01_1_part-1")

_s("cb37-corbett-clawdd-lords", "Corbett, Glamorgan", "Corbett, Morgannwg",
   "Glamorgan: Papers and Notes on the Lordship and its Members, pp. 41, 54–56", *_CORB25,
   "p. 41: Ifor Bach, the Welsh lord of Senghenydd, surprised Cardiff Castle and took prisoner William, Earl of "
   "Gloucester (Giraldus and the Annals of Margam, the latter giving 1158); ‘Where the seats of government, if the "
   "expression may be used, of the Welsh lords of Senghenydd, Miscin, and Glynrhondda were situate is not "
   "ascertained’; in 1245–47 Richard de Clare expelled Richard Siward and ‘Howel ap Meredith, the Welsh lord of "
   "Miscin’; at the Extent of 1262 Senghenydd, Glynrhondda and Afan remained Welsh. pp. 54–56: Senghenydd, ‘by far the "
   "largest of the old member lordships’, remained under Welsh lords until 1266; it contained the whole of the parishes "
   "of Merthyr Tydfil, Gelligaer, Llanfabon and Eglwysilan, the hamlet of Van, Rudry, the Glamorgan part of "
   "Michaelston-y-fedw and nearly the whole of Whitchurch; Senghenydd supra is the part north of the Caiach brook, "
   "subtus the part south of it; some sixty years after the conquest Ifor Bach was lord of "
   "Senghenydd.",
   "t. 41: synnodd Ifor Bach, arglwydd Cymreig Senghennydd, Gastell Caerdydd a chymryd William, Iarll Caerloyw, yn "
   "garcharor (Gerallt ac Annales Margam, sy’n rhoi 1158); ‘nid yw’n hysbys’ ble’r oedd canolfannau llywodraeth "
   "arglwyddi Cymreig Senghennydd, Meisgyn a Glynrhondda; yn 1245–47 gyrrodd Richard de Clare Richard Siward a Hywel ap "
   "Maredudd, arglwydd Cymreig Meisgyn, allan; adeg Stent 1262 roedd Senghennydd, Glynrhondda ac Afan yn dal yn "
   "Gymreig. tt. 54–56: Senghennydd, ‘y fwyaf o lawer o’r hen arglwyddiaethau aelod’, dan arglwyddi Cymreig hyd 1266; "
   "yn cynnwys plwyfi cyfan Merthyr Tudful, Gelligaer, Llanfabon ac Eglwysilan, pentrefan y Fan, Rhydri, rhan "
   "Morgannwg o Lanfihangel-y-fedw a bron y cyfan o’r Eglwys Newydd; Senghennydd Uwch Caeach i’r gogledd o nant "
   "Caeach, Is Caeach i’r de; tua thrigain mlynedd wedi’r goncwest Ifor Bach oedd arglwydd Senghennydd.",
   _CORB25_URL)

_s("cb37-corbett-clawdd-miscin", "Corbett, Glamorgan", "Corbett, Morgannwg",
   "Glamorgan: Papers and Notes on the Lordship and its Members, pp. 59–61, 256", *_CORB25,
   "pp. 59–61: Miscin, another of the old member lordships, ‘remained in the hands of Welsh Lords for long after "
   "FitzHamon’s time’; ‘It is bounded by Senghenydd on the east, on the north by Brecknockshire, on the west for the "
   "most part by Glynrhondda’, and on the south by Peterston, St Fagans and part of Llandaff; ‘Over this large "
   "district, in the times succeeding the Norman conquest, descendants of Jestyn ap Gwrgan ruled’; a charter of King "
   "John of 1205 confirms to Margam common of pasture in the mountains between the Taff and Neath rivers as a grant "
   "made by Morgan ap Caradoc, ‘and the fact of the grant indicates that Morgan was Lord of the whole of the hill "
   "district between the two rivers named’; a grant by Caradoc Uerbeis of land in Miscin was made with the consent of "
   "his lord, Morgan ap Caradoc; Morgan was living in 1188 and guided Giraldus and Archbishop Baldwin over the marsh "
   "beyond Neath; in 1245–1247 Meredith’s son Howel was lord of Miscin and was dispossessed by Richard de Clare; from "
   "Richard de Clare’s time the lords of Cardiff were also lords of Miscin. p. 256: the survey of Henry, Earl of "
   "Pembroke, of 1570, made for Miscin at Llantrisant on 20 September, lists freeholders in ‘Lanetwyde in the fee of "
   "Myskyn (Llantwit Fardre)’ and demesne lands let in Llantwit Fardre.",
   "tt. 59–61: arhosodd Meisgyn, un arall o’r hen arglwyddiaethau aelod, yn nwylo arglwyddi Cymreig ymhell wedi dyddiau "
   "FitzHamon; fe’i ffinir gan Senghennydd ar y dwyrain, sir Frycheiniog ar y gogledd, Glynrhondda gan mwyaf ar y "
   "gorllewin, a Llanbedr-y-fro, Sain Ffagan a rhan o Landaf ar y de; dros y fro fawr hon, wedi’r goncwest Normanaidd, "
   "llywodraethai disgynyddion Iestyn ap Gwrgant; mae siarter y Brenin John, 1205, yn cadarnhau i Fargam hawl pori yn y "
   "mynyddoedd rhwng Taf a Nedd fel rhodd gan Forgan ap Caradog, sy’n dangos mai Morgan oedd arglwydd yr holl fryndir "
   "rhwng y ddwy afon; rhoddwyd tir ym Meisgyn gan Garadog Uerbeis gyda chaniatâd ei arglwydd, Morgan ap Caradog; roedd "
   "Morgan yn fyw yn 1188 a thywysodd Gerallt a’r Archesgob Baldwin dros y gors y tu hwnt i Nedd; yn 1245–1247 Hywel "
   "fab Maredudd oedd arglwydd Meisgyn, a’i ddifeddiannu gan Richard de Clare; o amser Richard de Clare ymlaen "
   "arglwyddi Caerdydd oedd arglwyddi Meisgyn hefyd. t. 256: mae arolwg Henry, Iarll Penfro, yn 1570, a wnaed dros "
   "Feisgyn yn Llantrisant ar 20 Medi, yn rhestru rhydd-ddeiliaid yn ‘Lanetwyde in the fee of Myskyn (Llantwit "
   "Fardre)’ a thiroedd demên ar osod yn Llanilltud Faerdref.",
   _CORB25_URL)


LONG["tomen-y-clawdd"] = _page([
    ("Tomen y Clawdd is a medieval castle mound in the community of Llantwit Fardre, in Rhondda Cynon Taf. It stands on high ground where two streams meet, on the edge of the uplands of Glamorgan, and it is a scheduled monument, Cadw GM064.[[cite:cb37-cadw-clawdd]] Its ground lay in Meisgyn, the great hill lordship that ran from the Brecknockshire border down towards Llandaff, with Senghenydd on its east and Glynrhondda on its west. After the Normans took the Vale, the descendants of Iestyn ap Gwrgant ruled Meisgyn, and the hills of the north-east of the county stayed in the hands of Welsh lords until about the middle of the thirteenth century.[[cite:cb37-corbett-clawdd-miscin,cb37-corbett-clawdd-1901]] This is the story of the mound and of the lords of those hills, from Caradog ab Iestyn and his sons, through Ifor Bach across the Taff, to Hywel ap Maredudd, the last Welsh lord of Meisgyn.",
     "Tomen gastell ganoloesol yng nghymuned Llanilltud Faerdref, yn Rhondda Cynon Taf, yw Tomen y Clawdd. Saif ar dir uchel lle mae dwy nant yn cwrdd, ar ymyl ucheldir Morgannwg, ac mae’n heneb gofrestredig, Cadw GM064.[[cite:cb37-cadw-clawdd]] Roedd ei thir ym Meisgyn, yr arglwyddiaeth fryniog fawr a ymestynnai o ffin sir Frycheiniog i lawr tua Llandaf, gyda Senghennydd ar ei dwyrain a Glynrhondda ar ei gorllewin. Wedi i’r Normaniaid gipio’r Fro, disgynyddion Iestyn ap Gwrgant a reolai Feisgyn, ac arhosodd bryniau gogledd-ddwyrain y sir yn nwylo arglwyddi Cymreig hyd tua chanol y drydedd ganrif ar ddeg.[[cite:cb37-corbett-clawdd-miscin,cb37-corbett-clawdd-1901]] Dyma hanes y domen ac arglwyddi’r bryniau hynny, o Garadog ab Iestyn a’i feibion, drwy Ifor Bach dros afon Taf, hyd at Hywel ap Maredudd, arglwydd Cymreig olaf Meisgyn."),
    ("|| Stands | On high ground where two streams meet, in the community of Llantwit Fardre, Rhondda Cynon Taf[[cite:cb37-cadw-clawdd]]",
     "|| Saif | Ar dir uchel lle mae dwy nant yn cwrdd, yng nghymuned Llanilltud Faerdref, Rhondda Cynon Taf[[cite:cb37-cadw-clawdd]]"),
    ("|| Kind | A motte, an earth castle mound with steep sides and a round, flat top, inside a ditch[[cite:cb37-cadw-clawdd]]",
     "|| Math | Mwnt, tomen gastell o bridd ag ochrau serth a phen crwn, gwastad, o fewn ffos[[cite:cb37-cadw-clawdd]]"),
    ("|| Lordship | Meisgyn, the Welsh hill lordship west of the Taff[[cite:cb37-corbett-clawdd-miscin,cb37-lewis-vairdre]]",
     "|| Arglwyddiaeth | Meisgyn, arglwyddiaeth fryniog y Cymry i’r gorllewin o afon Taf[[cite:cb37-corbett-clawdd-miscin,cb37-lewis-vairdre]]"),
    ("|| Period | Medieval[[cite:cb37-cadw-clawdd]]",
     "|| Cyfnod | Canoloesol[[cite:cb37-cadw-clawdd]]"),
    ("|| Protected | A scheduled monument (Cadw GM064)[[cite:cb37-cadw-clawdd]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw GM064)[[cite:cb37-cadw-clawdd]]"),
    ("## A Mound on the Edge of the Uplands",
     "## Tomen ar Ymyl yr Ucheldir"),
    ("Tomen y Clawdd is an earthwork castle: a motte with steep sides and a round, flat top. The ditch about it is still boggy in places. The mound sits on high ground at the meeting of two streams, on the very edge of the uplands. Cadw records that those uplands were under Welsh control, and in its reading this ground marked the northern limit of Norman rule in the region. The monument is of national importance. It is well preserved, an important relic of the medieval landscape, and there is a strong probability that the remains of its buildings and the layers laid down in its working life still lie intact in the ground.[[cite:cb37-cadw-clawdd]] Its name is plain Cymraeg: clawdd is the word that gives Knighton its Welsh name, Tref-y-clawdd, ‘the town upon the dyke’.[[cite:f10c-lewis-knighton]]",
     "Castell pridd yw Tomen y Clawdd: mwnt ag ochrau serth a phen crwn, gwastad. Mae’r ffos o’i chwmpas yn gorsiog mewn mannau hyd heddiw. Saif y domen ar dir uchel lle mae dwy nant yn cwrdd, ar union ymyl yr ucheldir. Mae Cadw yn cofnodi bod yr ucheldir hwnnw dan reolaeth y Cymry, ac yn ei darlleniad hi yma roedd terfyn gogleddol rheolaeth y Normaniaid yn y fro. Mae’r heneb o bwysigrwydd cenedlaethol. Mae wedi’i chadw’n dda, yn grair pwysig o’r dirwedd ganoloesol, ac mae tebygolrwydd cryf fod olion ei hadeiladau a’r haenau a osodwyd yn ystod ei hoes yn dal yn gyfan yn y ddaear.[[cite:cb37-cadw-clawdd]] Cymraeg plaen yw ei henw: clawdd yw’r gair sy’n rhoi i Drefyclo ei henw Cymraeg, Tref-y-clawdd, ‘y dref ar y clawdd’.[[cite:f10c-lewis-knighton]]"),
    ("The mound stands in the old parish of Llantwit Fardre, in Cymraeg Llanilltud Faerdref. Samuel Lewis described it in 1849 as a parish in the hundred of Miskin, two miles east-north-east of Llantrisant, with a Higher and a Lower division and 2,192 people. The Taff formed its eastern border, and the parish already abounded with coal, with the Crawshays’ great tin-works at Treforest. Its church, dedicated to St Illtud, stood ‘in a sequestered spot, and surrounded only by a few cottages’.[[cite:cb37-lewis-vairdre]] The hundred still carried the old lordship’s name. When the Earl of Pembroke’s officers surveyed Meisgyn at Llantrisant on 20 September 1570, they listed freeholders in ‘Lanetwyde in the fee of Myskyn’, which John Stuart Corbett identified as Llantwit Fardre, and demesne lands let in the same parish.[[cite:cb37-corbett-clawdd-miscin]] Tomen y Clawdd belongs to that fee of Meisgyn, on the western bank of the Taff.",
     "Saif y domen yn hen blwyf Llanilltud Faerdref. Yn 1849 disgrifiodd Samuel Lewis ef fel plwyf yn hwndrwd Meisgyn, ddwy filltir i’r dwyrain-gogledd-ddwyrain o Lantrisant, gyda rhaniad Uchaf ac Isaf a 2,192 o bobl. Afon Taf oedd ei ffin ddwyreiniol, ac roedd y plwyf eisoes yn llawn glo, gyda gwaith tun mawr teulu Crawshay yn Nhrefforest. Safai ei eglwys, a gysegrwyd i Sant Illtud, ‘mewn man diarffordd, heb ddim ond ychydig fythynnod o’i chwmpas’.[[cite:cb37-lewis-vairdre]] Roedd yr hwndrwd yn dal i ddwyn enw’r hen arglwyddiaeth. Pan arolygodd swyddogion Iarll Penfro Feisgyn yn Llantrisant ar 20 Medi 1570, rhestrwyd rhydd-ddeiliaid yn ‘Lanetwyde in the fee of Myskyn’, sef Llanilltud Faerdref yn ôl John Stuart Corbett, a thiroedd demên ar osod yn yr un plwyf.[[cite:cb37-corbett-clawdd-miscin]] I’r ffi honno ym Meisgyn, ar lan orllewinol afon Taf, y perthyn Tomen y Clawdd."),
    ("## Meisgyn and the House of Iestyn",
     "## Meisgyn a Thylwyth Iestyn"),
    ("When Robert fitz Hamon won Glamorgan, he kept for himself the rich coast from the Rhymney to the Afan. The land between the Neath and the Afan went to the family he had overthrown, and Caradog, son of Iestyn ap Gwrgant, the last Welsh ruler of Glamorgan, became lord of Rhwng Nedd ac Afan.[[cite:la-lloyd,cf-gorf-lloyd-v2]] The hills were left to the Cymry. J. E. Lloyd wrote that the regions of Meisgyn, Glynrhondda and Senghenydd ‘were left in the hands of the Welsh, who ranged over the wide moorlands with their sheep and cattle and from time to time reminded their more prosperous neighbours of the plain by sudden raids upon them of the ancient and unforgotten claims of a conquered people’.[[cite:cb37-lloyd-clawdd-441]] Caradog married Gwladus, daughter of Gruffudd ap Rhys of Deheubarth and sister of the Lord Rhys, and they had four sons, Morgan, Maredudd, Owain and Cadwallon.[[cite:la-dwb-caradog]] Gerald of Wales, passing through in 1188, wrote that these four nephews of Rhys ruled for their father in those parts.[[cite:la-gerald]]",
     "Pan enillodd Robert fitz Hamon Forgannwg, cadwodd iddo’i hun yr arfordir cyfoethog o Rymni i Afan. Aeth y tir rhwng Nedd ac Afan i’r teulu a ddymchwelodd, a daeth Caradog, mab Iestyn ap Gwrgant, rheolwr Cymreig olaf Morgannwg, yn arglwydd Rhwng Nedd ac Afan.[[cite:la-lloyd,cf-gorf-lloyd-v2]] Gadawyd y bryniau i’r Cymry. Ysgrifennodd J. E. Lloyd i Feisgyn, Glynrhondda a Senghennydd gael eu gadael yn nwylo’r Cymry, a grwydrai’r rhosydd eang gyda’u defaid a’u gwartheg ac a atgoffai eu cymdogion cyfoethocach ar y gwastadedd, o bryd i’w gilydd, drwy gyrchoedd sydyn, am ‘hen hawliau diangof pobl a orchfygwyd’.[[cite:cb37-lloyd-clawdd-441]] Priododd Caradog â Gwladus, merch Gruffudd ap Rhys o Ddeheubarth a chwaer yr Arglwydd Rhys, a chawsant bedwar mab, Morgan, Maredudd, Owain a Chadwallon.[[cite:la-dwb-caradog]] Wrth deithio drwy’r wlad yn 1188 ysgrifennodd Gerallt Gymro fod y pedwar nai hyn i Rys yn llywodraethu dros eu tad yn y parthau hynny.[[cite:la-gerald]]"),
    ("Each son had his share of the hills. Maredudd ap Caradog held Meisgyn, and Cadwallon held Glynrhondda, while Morgan, the eldest, followed his father at Afan.[[cite:la-dwb-morgan,la-dwb-caradog]] A charter of Maredudd survives. Received into the brotherhood of Margam Abbey, he took the abbey’s grange of Llanfeuthin under his protection ‘as my own chattels’, and with the assent of his wife Nest he gave its monks timber and firewood from his woods and pasture for their oxen, horses and pigs.[[cite:la-charters]] Morgan’s lordship reached across Meisgyn too. A charter of King John of 1205 confirmed to Margam common of pasture in the mountains between the Taff and the Neath as a grant made by Morgan ap Caradog, and Corbett read it as proof that Morgan was lord of the whole hill country between the two rivers. A certain Caradog Uerbeis gave land in Meisgyn with the consent of his lord, Morgan ap Caradog, and in 1188 Morgan guided Gerald and Archbishop Baldwin over the marsh beyond Neath.[[cite:cb37-corbett-clawdd-miscin,la-dwb-morgan]]",
     "Cafodd pob mab ei gyfran o’r bryniau. Maredudd ap Caradog oedd yn dal Meisgyn, a Chadwallon yn dal Glynrhondda, tra dilynodd Morgan, yr hynaf, ei dad yn Afan.[[cite:la-dwb-morgan,la-dwb-caradog]] Mae siarter gan Faredudd wedi goroesi. Wedi ei dderbyn i frawdoliaeth Abaty Margam, cymerodd grange yr abaty yn Llanfeuthin dan ei nawdd ‘fel fy eiddo fy hun’, a chyda chaniatâd ei wraig Nest rhoddodd i’w fynaich goed a choed tân o’i goedwigoedd a phorfa i’w hychen, eu ceffylau a’u moch.[[cite:la-charters]] Ymestynnai arglwyddiaeth Morgan dros Feisgyn hefyd. Cadarnhaodd siarter y Brenin John yn 1205 i Fargam hawl pori yn y mynyddoedd rhwng Taf a Nedd fel rhodd gan Forgan ap Caradog, a darllenodd Corbett hynny’n brawf mai Morgan oedd arglwydd yr holl fryndir rhwng y ddwy afon. Rhoddodd un Caradog Uerbeis dir ym Meisgyn gyda chaniatâd ei arglwydd, Morgan ap Caradog, ac yn 1188 tywysodd Morgan Gerallt a’r Archesgob Baldwin dros y gors y tu hwnt i Nedd.[[cite:cb37-corbett-clawdd-miscin,la-dwb-morgan]]"),
    ("Morgan stood among the princes of the south. In 1175, the Brut records, the Lord Rhys took with him to the king all the princes of the South, and among them were ‘Morgan, son of Caradog, son of Iestin, by his sister Gwladus, of Glamorgan’ and ‘Gruffudd, son of Ivor, son of Meurug, of Senghenydd, his nephew by his sister Nest’.[[cite:la-brut]] Lloyd set the meeting at the council of Gloucester on 29 June 1175.[[cite:cf-lloyd-544]] The two houses of the hills were bound by marriage as well as by blood. Morgan ap Caradog married Gwenllian, daughter of Ifor Bach of Senghenydd, and the Dictionary of Welsh Biography calls him ‘always an unwilling vassal of the Norman lords of Glamorgan’, closely tied to the policy of his cousin the Lord Rhys.[[cite:la-dwb-morgan]] The lords on both banks of the Taff were kin to each other and kin to Dinefwr.",
     "Safai Morgan ymhlith tywysogion y De. Yn 1175, yn ôl y Brut, aeth yr Arglwydd Rhys â holl dywysogion y De gydag ef at y brenin, ac yn eu plith roedd ‘Morgan ab Cradawc ab Iestyn o wlat Vorgan o Wladus y chwaer’ a Gruffudd fab Ifor fab Meurig o Senghennydd, ei nai drwy ei chwaer Nest.[[cite:la-brut]] Gosododd Lloyd y cyfarfod yng nghyngor Caerloyw ar 29 Mehefin 1175.[[cite:cf-lloyd-544]] Roedd dau dylwyth y bryniau ynghlwm wrth ei gilydd drwy briodas yn ogystal â thrwy waed. Priododd Morgan ap Caradog â Gwenllian, merch Ifor Bach o Senghennydd, ac mae’r Bywgraffiadur Cymreig yn ei alw’n ddeiliad anfodlon bob amser i arglwyddi Normanaidd Morgannwg, ynghlwm wrth bolisi ei gefnder, yr Arglwydd Rhys.[[cite:la-dwb-morgan]] Roedd arglwyddi dwy lan afon Taf yn perthyn i’w gilydd ac yn perthyn i Ddinefwr."),
    ("## Ifor Bach Across the Taff",
     "## Ifor Bach Dros Afon Taf"),
    ("East of the river lay Senghenydd, ‘by far the largest of the old member lordships’ of Glamorgan. It held the whole of the parishes of Merthyr Tydfil, Gelligaer, Llanfabon and Eglwysilan, with Rudry, the hamlet of Van and nearly all of Whitchurch, and the Caiach brook divided it into an upper and a lower half.[[cite:cb37-corbett-clawdd-lords]] In the 1150s its lord was Ifor ap Meurig, whose wife Nest was a sister of Rhys ap Gruffudd of Deheubarth, the Lord Rhys. Lloyd wrote: ‘He was short of stature, and therefore known as “Ifor Bach,” but no man excelled him in daring and resource’. Ifor quarrelled with his overlord, William, Earl of Gloucester, over the extent of his land, and in 1158, the year the Margam annals give, he struck at the earl in his own castle of Cardiff.[[cite:cf-lloyd-507,cb37-corbett-clawdd-lords]] The castle was strongly walled and well watched, and the town below was full of knights, longbowmen and paid soldiers.[[cite:cf-lloyd-507]]",
     "I’r dwyrain o’r afon roedd Senghennydd, ‘y fwyaf o lawer o’r hen arglwyddiaethau aelod’ ym Morgannwg. Roedd yn cynnwys plwyfi cyfan Merthyr Tudful, Gelligaer, Llanfabon ac Eglwysilan, gyda Rhydri, pentrefan y Fan a bron y cyfan o’r Eglwys Newydd, ac roedd nant Caeach yn ei rhannu’n hanner uchaf ac isaf.[[cite:cb37-corbett-clawdd-lords]] Yn y 1150au ei harglwydd oedd Ifor ap Meurig, a’i wraig Nest yn chwaer i Rys ap Gruffudd o Ddeheubarth, yr Arglwydd Rhys. Ysgrifennodd Lloyd ei fod yn fyr o gorff, ac felly’n cael ei alw’n ‘Ifor Bach’, ond nad oedd neb a ragorai arno mewn beiddgarwch a dyfeisgarwch. Ffraeodd Ifor â’i arglwydd, William, Iarll Caerloyw, ynghylch maint ei dir, ac yn 1158, y flwyddyn a rydd annales Margam, trawodd at yr iarll yn ei gastell ei hun yng Nghaerdydd.[[cite:cf-lloyd-507,cb37-corbett-clawdd-lords]] Roedd muriau cryfion a gwylwyr da o gwmpas y castell, ac roedd y dref oddi tano’n llawn marchogion, saethwyr bwa hir a milwyr cyflog.[[cite:cf-lloyd-507]]"),
    ("Gerald of Wales told what followed. Ivor, ‘a man of short stature, but of great courage’, ‘in the dead of night, secretly scaled the walls’, seized the earl, the countess and their only son, and carried them off into his woods. He did not let them go until he had recovered everything unjustly taken from him and received more land besides.[[cite:cf-gerald-ivor]] Lloyd judged that the deed showed that the Cymry of Glamorgan, ‘though conquered, were not yet crushed’.[[cite:cf-lloyd-507]] Ifor’s son Gruffudd and grandson Rhys held Senghenydd after him.[[cite:cb37-lloyd-clawdd-hywel]] No record names the lord who raised Tomen y Clawdd, and Corbett wrote that where the Welsh lords of Senghenydd, Meisgyn and Glynrhondda had their seats of government ‘is not ascertained’.[[cite:cb37-corbett-clawdd-lords]] The mound on the Meisgyn side of the Taff, facing Senghenydd across the valley, stands in the country these lords held.",
     "Adroddodd Gerallt Gymro yr hyn a ddilynodd. Dringodd Ifor, ‘gŵr byr o gorff ond o ddewrder mawr’, y muriau’n ddirgel ym mherfedd y nos, cipio’r iarll, yr iarlles a’u hunig fab, a’u dwyn ymaith i’w goedwigoedd. Ni ollyngodd hwy’n rhydd nes iddo adennill popeth a gymerwyd oddi arno’n anghyfiawn a derbyn rhagor o dir yn ychwanegol.[[cite:cf-gerald-ivor]] Barn Lloyd oedd fod y weithred yn dangos nad oedd Cymry Morgannwg, ‘er eu gorchfygu, wedi eu llethu eto’.[[cite:cf-lloyd-507]] Daliodd ei fab Gruffudd a’i ŵyr Rhys Senghennydd ar ei ôl.[[cite:cb37-lloyd-clawdd-hywel]] Nid oes cofnod yn enwi’r arglwydd a gododd Domen y Clawdd, ac ysgrifennodd Corbett nad yw’n hysbys ble’r oedd canolfannau llywodraeth arglwyddi Cymreig Senghennydd, Meisgyn a Glynrhondda.[[cite:cb37-corbett-clawdd-lords]] Saif y domen ar ochr Meisgyn i afon Taf, yn wynebu Senghennydd dros y cwm, yn y wlad a ddaliai’r arglwyddi hyn."),
    ("## Hywel ap Maredudd, Last Lord of Meisgyn",
     "## Hywel ap Maredudd, Arglwydd Olaf Meisgyn"),
    ("Hywel, son of Maredudd ap Caradog ab Iestyn, held Meisgyn as his portion of Morgannwg, and in 1228, by Lloyd’s reading of the records, he added Glynrhondda to it, the land of his cousin Morgan ap Cadwallon.[[cite:cb37-lloyd-clawdd-hywel]] He was one of the Welsh princes of Glamorgan who fought beside Llywelyn ab Iorwerth. In the war of 1231 Llywelyn crossed the mountains to Neath, and ‘He had the help of the Welsh princes of Glamorgan, Rhys ap Gruffydd, Hywel ap Maredudd, and Morgan Gam’. This Rhys ap Gruffudd was the son of Gruffudd ab Ifor and grandson of Ifor Bach, lord of Senghenydd like his father, and not the Lord Rhys of Deheubarth.[[cite:cb37-lloyd-clawdd-hywel]] At the end of June, with their aid, he took the castle of Neath and razed it to the ground, and the capture of Kidwelly followed soon after.[[cite:cb37-lloyd-clawdd-hywel]] The lords of Meisgyn, Senghenydd and Afan, all of the blood of Iestyn and Ifor, went to war together under the prince of Gwynedd.",
     "Daliai Hywel, mab Maredudd ap Caradog ab Iestyn, Feisgyn yn gyfran iddo o Forgannwg, ac yn 1228, yn ôl darlleniad Lloyd o’r cofnodion, ychwanegodd ati Glynrhondda, tir ei gefnder Morgan ap Cadwallon.[[cite:cb37-lloyd-clawdd-hywel]] Roedd yn un o dywysogion Cymreig Morgannwg a ymladdodd ochr yn ochr â Llywelyn ab Iorwerth. Yn rhyfel 1231 croesodd Llywelyn y mynyddoedd i Nedd, a chafodd help tywysogion Cymreig Morgannwg, Rhys ap Gruffudd, Hywel ap Maredudd a Morgan Gam. Mab Gruffudd ab Ifor ac ŵyr Ifor Bach oedd y Rhys ap Gruffudd hwn, arglwydd Senghennydd fel ei dad, ac nid yr Arglwydd Rhys o Ddeheubarth.[[cite:cb37-lloyd-clawdd-hywel]] Ar ddiwedd Mehefin, gyda’u cymorth, cipiodd gastell Nedd a’i chwalu i’r llawr, a dilynodd cipio Cydweli yn fuan wedyn.[[cite:cb37-lloyd-clawdd-hywel]] Aeth arglwyddi Meisgyn, Senghennydd ac Afan, o waed Iestyn ac Ifor bob un, i ryfel gyda’i gilydd dan dywysog Gwynedd."),
    ("The earls of Gloucester pressed harder on the hills each year. On 25 July 1242 a dispute arose between Hywel ap Maredudd, Rhys ap Gruffudd of Senghenydd and Gilbert de Turberville of Coety over a breach of the truce in Meisgyn and Senghenydd. The earl’s friends called a county court at Cardiff on 28 July, took hostages from the Welshmen and lodged them in Cardiff Castle.[[cite:cb37-clark-clawdd-howel]] At the beginning of 1245 Hywel stood with Dafydd ap Llywelyn, prince of Gwynedd. The list of Dafydd’s allies names, for Glamorgan, ‘Rhys ap Gruffydd, Hywel ap Maredudd and the son of Morgan Crookback’, beside the young Llywelyn ap Gruffudd.[[cite:cb37-lloyd-clawdd-1245]] That year King Henry III summoned Welsh lords to do him homage at Westminster on 30 April, Hywel among them, and by then, G. T. Clark wrote, Hywel ‘had been disseized of his lands by the Earl’.[[cite:cb37-clark-clawdd-howel]]",
     "Pwysai ieirll Caerloyw yn drymach ar y bryniau bob blwyddyn. Ar 25 Gorffennaf 1242 cododd anghydfod rhwng Hywel ap Maredudd, Rhys ap Gruffudd o Senghennydd a Gilbert de Turberville o Goety ynghylch torri’r cadoediad ym Meisgyn a Senghennydd. Galwodd cyfeillion yr iarll lys sir yng Nghaerdydd ar 28 Gorffennaf, cymryd gwystlon gan y Cymry a’u cadw yng Nghastell Caerdydd.[[cite:cb37-clark-clawdd-howel]] Ar ddechrau 1245 safai Hywel gyda Dafydd ap Llywelyn, tywysog Gwynedd. Mae rhestr cynghreiriaid Dafydd yn enwi, dros Forgannwg, Rhys ap Gruffudd, Hywel ap Maredudd a mab Morgan Gam, ochr yn ochr â’r Llywelyn ap Gruffudd ifanc.[[cite:cb37-lloyd-clawdd-1245]] Y flwyddyn honno galwodd y Brenin Harri III arglwyddi Cymreig i wneud gwrogaeth iddo yn San Steffan ar 30 Ebrill, Hywel yn eu plith, ac erbyn hynny, meddai G. T. Clark, roedd yr iarll wedi dwyn ei diroedd oddi arno.[[cite:cb37-clark-clawdd-howel]]"),
    ("The Brut tells the end under 1246, a rainy year, in which Dafydd ap Llywelyn died at Aber. Maelgwn Fychan of Ceredigion had fled into Gwynedd to Owain and Llywelyn, the sons of Gruffudd, and with them was ‘Howel, son of Maredudd of Glamorgan’, both men ‘entirely dispossessed by the earl of Clare’, in the Welsh text ‘wedy y digyuoethi yn gwbyl o iarll Clar’. When they learned of it, ‘they kept themselves in the mountains and the wilds’.[[cite:cb37-brut-clawdd-1246]] Lloyd wrote that Richard de Clare expelled Hywel from Meisgyn in 1246, ‘so that he was forced to take refuge in Gwynedd and abandon his territory to the chief lord’. The conquest was final, and the earl built the castle of Llantrisant to hold the lordship.[[cite:cb20-lloyd-miskin]] A document of 1246 already speaks of the bailiffs of the castles of Neath and Llantrisant.[[cite:cb37-corbett-clawdd-1901]]",
     "Mae’r Brut yn adrodd y diwedd dan 1246, blwyddyn lawog, pan fu farw Dafydd ap Llywelyn yn Aber. Roedd Maelgwn Fychan o Geredigion wedi ffoi i Wynedd at Owain a Llywelyn, meibion Gruffudd, a chyda hwy roedd ‘Howel ab Maredud o wlat Uorgan’, y ddau ‘wedy y digyuoethi yn gwbyl o iarll Clar’. Pan glywsant hynny, ‘yd ymgadwassant yny mynydoed ar ynyalwch’, sef iddynt gadw eu hunain yn y mynyddoedd a’r diffeithwch.[[cite:cb37-brut-clawdd-1246]] Ysgrifennodd Lloyd i Richard de Clare yrru Hywel o Feisgyn yn 1246, ‘fel y gorfu iddo ffoi i Wynedd a gadael ei diriogaeth i’r prif arglwydd’. Roedd y goncwest yn derfynol, a chododd yr iarll gastell Llantrisant i ddal yr arglwyddiaeth.[[cite:cb20-lloyd-miskin]] Mae dogfen o 1246 eisoes yn sôn am feilïaid cestyll Nedd a Llantrisant.[[cite:cb37-corbett-clawdd-1901]]"),
    ("Hywel stayed in the Welsh cause. In 1258, Clark recorded, ‘Howel ap Meredith and the Welsh leaders had made an alliance with Scotland’.[[cite:cb37-clark-clawdd-howel]] That was the year in which, as Lloyd told it, every Welsh prince but Gruffudd ap Gwenwynwyn stood on the side of Llywelyn ap Gruffudd, who took the homage of the magnates of all Wales and began to style himself prince of Wales. On 18 March 1258 the Earl of Menteith and his associates put into the hands of the Welsh envoy, Gwion of Bangor, a document in which they bound themselves to make no separate peace with the English king. It holds the earliest datable use of Llywelyn’s title of prince of Wales.[[cite:cb37-lloyd-clawdd-1258]] The last lord of Meisgyn, driven from his hills twelve years before, stood among the leaders of a Wales united under one prince.",
     "Arhosodd Hywel yn achos y Cymry. Yn 1258, yn ôl Clark, roedd Hywel ap Maredudd ac arweinwyr y Cymry wedi gwneud cynghrair â’r Alban.[[cite:cb37-clark-clawdd-howel]] Dyna’r flwyddyn, yn ôl Lloyd, pan safai pob tywysog Cymreig ond Gruffudd ap Gwenwynwyn ar ochr Llywelyn ap Gruffudd, a dderbyniodd wrogaeth gwŷr mawr Cymru gyfan a dechrau ei alw ei hun yn dywysog Cymru. Ar 18 Mawrth 1258 rhoddodd Iarll Menteith a’i gymdeithion i’r llysgennad Cymreig, Gwion o Fangor, ddogfen yn eu rhwymo i beidio â gwneud heddwch ar wahân â brenin Lloegr. Ynddi hi y ceir y defnydd cynharaf y gellir ei ddyddio o deitl Llywelyn, tywysog Cymru.[[cite:cb37-lloyd-clawdd-1258]] Safai arglwydd olaf Meisgyn, a yrrwyd o’i fryniau ddeuddeng mlynedd ynghynt, ymhlith arweinwyr Cymru a unwyd dan un tywysog."),
    ("## The Hills After the Welsh Lords",
     "## Y Bryniau Wedi’r Arglwyddi Cymreig"),
    ("Senghenydd held out longer. At the Extent of 1262 Senghenydd, Glynrhondda and Afan were still Welsh.[[cite:cb37-corbett-clawdd-lords]] At the beginning of 1267 Gruffudd ap Rhys, the last of the ruling house of Senghenydd, was taken prisoner at Cardiff and sent across the sea to Kilkenny, and early in 1268 Gilbert de Clare began to build Caerphilly.[[cite:cf-lloyd-679]] Llywelyn ap Gruffudd answered in the same year. When he and Gilbert agreed at Gwenddwr in September 1268 to put their claims to arbiters, Llywelyn was allowed in the meantime ‘to retain Senghenydd north of the Caeach and Miskin north of Pontypridd’, and in October 1270 he destroyed the rising castle at Caerphilly.[[cite:cb37-lloyd-clawdd-1268]] The prince of Wales kept the upper halves of both lordships of the Taff. Under the earls the people of the hills stayed Welsh. In the inquests of the thirteenth century Clark found that the jurors at Cardiff were all English, but ‘At Llantrissent and at Llangonydd all are Welsh’.[[cite:cb20-clark-tiriarll]]",
     "Daliodd Senghennydd ei thir yn hwy. Adeg Stent 1262 roedd Senghennydd, Glynrhondda ac Afan yn dal yn Gymreig.[[cite:cb37-corbett-clawdd-lords]] Ar ddechrau 1267 cymerwyd Gruffudd ap Rhys, yr olaf o dylwyth llywodraethol Senghennydd, yn garcharor yng Nghaerdydd a’i anfon dros y môr i Kilkenny, ac yn gynnar yn 1268 dechreuodd Gilbert de Clare godi Caerffili.[[cite:cf-lloyd-679]] Atebodd Llywelyn ap Gruffudd yr un flwyddyn. Pan gytunodd ef a Gilbert yng Ngwenddwr ym Medi 1268 i roi eu hawliau gerbron canolwyr, cafodd Llywelyn gadw yn y cyfamser Senghennydd i’r gogledd o’r Caeach a Meisgyn i’r gogledd o Bontypridd, ac ym mis Hydref 1270 dinistriodd y castell newydd yng Nghaerffili.[[cite:cb37-lloyd-clawdd-1268]] Roedd tywysog Cymru yn dal hanner uchaf dwy arglwyddiaeth afon Taf. Dan yr ieirll arhosodd pobl y bryniau’n Gymry. Yn arolygon y drydedd ganrif ar ddeg canfu Clark mai Saeson oedd y rheithwyr i gyd yng Nghaerdydd, ond ‘Yn Llantrisant ac yn Llangynwyd Cymry ydynt i gyd’.[[cite:cb20-clark-tiriarll]]"),
    ("Tomen y Clawdd still keeps its place above the meeting of the two streams, where the Vale gives way to the hills. It stands in the land of Meisgyn, which the sons of Caradog ab Iestyn ruled, across the Taff from the Senghenydd of Ifor Bach, the man who carried an earl out of Cardiff Castle. Hywel ap Maredudd, the last Welsh lord of this country, fought beside Llywelyn ab Iorwerth at Neath, lost his hills to Richard de Clare in 1246, and still stood among the leaders of Wales in 1258.[[cite:cb37-lloyd-clawdd-hywel,cb37-brut-clawdd-1246,cb37-clark-clawdd-howel]] Cadw counts the mound of national importance, for the evidence of its working life that still lies intact in the ground.[[cite:cb37-cadw-clawdd]] Its Cymraeg name, the parish of Illtud around it and the roll of the Welsh lords of Meisgyn keep the hills of this corner of Glamorgan in the story of Wales.",
     "Mae Tomen y Clawdd yn dal ei lle uwchben cymer y ddwy nant, lle mae’r Fro yn ildio i’r bryniau. Saif yng ngwlad Meisgyn, a reolwyd gan feibion Caradog ab Iestyn, dros afon Taf o Senghennydd Ifor Bach, y gŵr a ddygodd iarll allan o Gastell Caerdydd. Ymladdodd Hywel ap Maredudd, arglwydd Cymreig olaf y wlad hon, ochr yn ochr â Llywelyn ab Iorwerth yn Nedd, collodd ei fryniau i Richard de Clare yn 1246, a safai o hyd ymhlith arweinwyr Cymru yn 1258.[[cite:cb37-lloyd-clawdd-hywel,cb37-brut-clawdd-1246,cb37-clark-clawdd-howel]] Mae Cadw yn cyfrif y domen o bwysigrwydd cenedlaethol, am y dystiolaeth o’i hoes sy’n dal yn gyfan yn y ddaear.[[cite:cb37-cadw-clawdd]] Mae ei henw Cymraeg, plwyf Illtud o’i chwmpas a rhestr arglwyddi Cymreig Meisgyn yn cadw bryniau’r gornel hon o Forgannwg yn hanes Cymru."),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-llantrisant-castle.html | Llantrisant Castle, built for Meisgyn after 1246",
     "-> place-llantrisant-castle.html | Castell Llantrisant, a godwyd i Feisgyn wedi 1246"),
    ("-> story-lords-of-afan.html | The Lords of Afan, the House of Caradog ab Iestyn",
     "-> story-lords-of-afan.html | Arglwyddi Afan, Tylwyth Caradog ab Iestyn"),
    ("-> person-ifor-bach.html | Ifor Bach, Lord of Senghenydd",
     "-> person-ifor-bach.html | Ifor Bach, Arglwydd Senghennydd"),
    ("-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant",
     "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant"),
    ("-> town-llantrisant.html | Llantrisant",
     "-> town-llantrisant.html | Llantrisant"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru"),
])


_PLACE_2 = ("tomen-y-clawdd", "Tomen y Clawdd", "Tomen y Clawdd", "medieval", 51.56976, -3.31208, "1066–1540", "castle", "",
         "The medieval castle mound on high ground where two streams meet in Llantwit Fardre, in Meisgyn, the Welsh hill lordship west of the Taff that Richard de Clare took from Hywel ap Maredudd in 1246.",
         "Y domen gastell ganoloesol ar dir uchel lle mae dwy nant yn cwrdd yn Llanilltud Faerdref, ym Meisgyn, arglwyddiaeth fryniog y Cymry i’r gorllewin o afon Taf a gipiodd Richard de Clare oddi ar Hywel ap Maredudd yn 1246.")

_PHOTO_2 = {
    "tomen-y-clawdd": ("Llantrisant Castle - geograph.org.uk - 6329169.jpg",
                       "The Raven tower of Llantrisant Castle, the castle built to hold Meisgyn after 1246",
                       "Tŵr y Gigfran, Castell Llantrisant, y castell a godwyd i ddal Meisgyn wedi 1246",
                       "Alan Hughes, CC BY-SA 2.0"),
}


# ---------- tomen-y-faerdre ----------
# ---------- Tomen y Faerdre (fragment for src/place_long_castle_b37.py; uses the b36 helpers _s, _page, _AO, _BHO, _SAM,
# _CADW, _LLOYD, _LEWIS, _PENNANT, _LLOYD2_URL). New place "tomen-y-faerdre", the castle mound by the Alun at
# Llanarmon-yn-Iâl, in the commote of Iâl, Powys Fadog. No place, LONG, GROW or ADD entry existed before (only rows in
# src/castles_data.json), so nothing old is taken out. New sources, prefix cb37-, each opened and read on 1 January 2027:
# Cadw scheduled-monument full report DE006 (record 2921); Clwyd-Powys Archaeological Trust, Historic Settlement Survey,
# Denbighshire (2014), Llanarmon-yn-Iâl; Palmer and Owen, Ancient Tenures (1910), pp. 101-103, 120, 155-156; Brut y
# Tywysogion, ed. Williams ab Ithel (1860), pp. 176-177, 188-189; Lloyd, History of Wales, vol. 2, pp. 636-638;
# Pennant, Tours in Wales, ed. Rhys (1883), vol. II, pp. 13-18, 25-26; Lewis, Topographical Dictionary (1849), Llanarmon.
# Older keys reused for what their notes say: b3f-lloyd-1150 (src/battle_long_3min_f.py), and from
# src/place_long_cantref_powys_fadog.py cf-pfad-lloyd-ch8, cf-pfad-lloyd-madog, cf-pfad-dwb-madog,
# cf-pfad-lloyd-gruffudd, cf-pfad-lloyd-fadog, cf-pfad-lloyd-1269.
# Note for the lead: Cadw's DE006 report ties this mound to Owain Gwynedd's castle in Iâl of 1149 and its burning in
# 1157; Lloyd, the DWB and this site (battle_long_3min_f, battle_long_chron2) place Owain's castle at Tomen y Rhodwydd.
# The page tells the story as the site does and gives Cadw's record of this mound as a plain fact (checker, 1 Jan 2027).
# Left out: the Pipe Roll detail of 1212 (only in secondary websites, not opened at source); the killing of Gruffudd
# Iâl in 1238 (not about the mound); Lewis's and Pennant's notes on the tumuli of the parish and on Bodidris beyond a
# line; the Trust's guesses about an earlier llys and church on the east bank.

_s("cb37-cadw-faerdre", "Cadw", "Cadw", "Tomen y Faerdre Castle Mound: scheduled monument DE006, full report", *_CADW,
   "Reference DE006, ‘Tomen y Faerdre Castle Mound’; Denbighshire, community of Llanarmon-yn-Ial; easting 319328, "
   "northing 356150; Defence, motte, medieval. The monument comprises the remains of a motte and ditch of the medieval "
   "period (about 1066-1540). A motte is a large conical or pyramidal mound of soil and/or stone, usually surrounded by "
   "a wet or dry ditch, and surmounted by a tower of timber or stone. Tomen y Faerdre is a mound with a summit about 30m "
   "across and 6m high, set upon a natural outcrop with the Afon Alyn on the north-west; the motte is ditched and "
   "counterscarped away from the river. It is considered to have been built by Owain Gwynedd in 1149 in connection with "
   "his annexation of Powys; it was then taken by Iorwerth Goch ap Maredudd of Powys and burnt in 1157, and later "
   "restored and ditched by King John of England in 1212. The monument is of national importance for its potential to "
   "enhance knowledge of medieval defensive practices; it is well preserved, an important relic of the medieval "
   "landscape, and keeps a strong probability of structural evidence and intact associated deposits.",
   "Cyfeirnod DE006, ‘Tomen y Faerdre Castle Mound’; Sir Ddinbych, cymuned Llanarmon-yn-Iâl; dwyreiniad 319328, "
   "gogleddiad 356150; Amddiffyn, mwnt, canoloesol. Olion mwnt a ffos o’r Oesoedd Canol (tua 1066-1540) yw’r heneb. "
   "Twmpath mawr conigol neu byramidaidd o bridd a/neu gerrig yw mwnt, â ffos wlyb neu sych o’i gwmpas fel arfer, a thŵr "
   "o bren neu garreg ar ei ben. Twmpath yw Tomen y Faerdre a’i ben tua 30m ar draws a 6m o uchder, ar frigiad naturiol "
   "o graig ac afon Alun i’r gogledd-orllewin; mae ffos a gwrthglawdd o gylch y mwnt ar yr ochr draw i’r afon. Ystyrir "
   "iddo gael ei godi gan Owain Gwynedd yn 1149 wrth iddo gyfeddiannu rhan o Bowys; cipiwyd ef wedyn gan Iorwerth Goch "
   "ap Maredudd o Bowys a’i losgi yn 1157, ac yn ddiweddarach fe’i hadferwyd a chloddiwyd ffos iddo gan y Brenin John o "
   "Loegr yn 1212. Mae’r heneb o bwysigrwydd cenedlaethol am y gall ychwanegu at ein gwybodaeth am amddiffyn yn yr "
   "Oesoedd Canol; mae mewn cyflwr da, yn grair pwysig o’r tirlun canoloesol, ac yn debygol iawn o gadw tystiolaeth o "
   "adeiladau a haenau cysylltiedig cyfan.",
   _SAM + "2921")

_s("cb37-cpat-llanarmon", "Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys",
   "Historic Settlement Survey, Denbighshire (2014): Llanarmon-yn-Iâl",
   "Clwyd-Powys Archaeological Trust (2014); archive of Heneb, the Trust for Welsh Archaeology",
   "Ymddiriedolaeth Archaeolegol Clwyd-Powys (2014); archif Heneb, Ymddiriedolaeth Archaeoleg Cymru",
   "Llanarmon-yn-Iâl is set high in the valley of the River Alyn as it runs north off the Clwydian Hills; the mill and "
   "the motte lie in the valley below the village, the motte on the far bank. The name appears as Sancto Garmano in the "
   "Norwich Taxation of 1254, as Lanarmavn in the taxation of 1291, and as Thlanharmon in Yal in a document of 1314; "
   "St Garmon’s has long been held the leading church of the commote of Yale, a mother church with a clas community. "
   "Glanville Jones argued that around the church, on the west side of the river, lay the maerdref or bond settlement, "
   "Tre’r Llan, whose bondmen worked the lord’s demesne attached to his llys or court. On the east bank is the motte, "
   "Tomen y Faerdre, established in the 12th century; here too was the manorial court or caput of the lord of Yale, "
   "with a mill and demesne land, all recorded in an Extent of Bromfield and Yale in 1315, when the court consisted of "
   "‘one hall, one chamber, one stable, one grange and one cattle shed, and each house shall be 64 feet in length, and "
   "in breadth as best fitting, except that they ought not to thatch, but they roof the said house with lathes’. The "
   "Royal Commission in 1914 argued that the motte itself was the llys. The motte is scarped from a natural knoll on the "
   "east side of the village; beside the manorial centre was a park, still known "
   "from place-names; a mill close to the Alun stands on a site used since at least 1315. John Leland called Llanarmon "
   "the most famous parish in Yale, with ‘greate pilgremage and offering’ to St Armon.",
   "Saif Llanarmon-yn-Iâl yn uchel yn nyffryn afon Alun wrth iddi lifo tua’r gogledd oddi ar Fryniau Clwyd; mae’r felin "
   "a’r mwnt yn y dyffryn islaw’r pentref, a’r mwnt ar y lan bellaf. Ceir yr enw fel Sancto Garmano yn Nhrethiad "
   "Norwich 1254, fel Lanarmavn yn nhrethiad 1291, ac fel Thlanharmon in Yal mewn dogfen o 1314; ers tro ystyrir eglwys "
   "Garmon yn brif eglwys cwmwd Iâl, mam-eglwys â chymuned clas. Dadleuodd Glanville Jones mai o gylch yr eglwys, ar "
   "ochr orllewinol yr afon, yr oedd y faerdref neu’r anheddiad caeth, Tre’r Llan, y gweithiai ei daeogion dir bwrdd yr "
   "arglwydd ger ei lys. Ar y lan ddwyreiniol mae’r mwnt, Tomen y Faerdre, a godwyd yn y 12fed ganrif; yma hefyd yr "
   "oedd llys maenor neu ganolfan arglwydd Iâl, â melin a thir bwrdd, a gofnodwyd oll yn Stent Brwmffild ac Iâl yn "
   "1315, pan oedd y llys yn neuadd, siambr, stabl, ysgubor a beudy, pob tŷ yn 64 troedfedd o hyd, a’u toi ag estyll yn "
   "lle gwellt. Dadleuodd y Comisiwn Brenhinol yn 1914 mai’r mwnt ei hun oedd y llys. Naddwyd y mwnt o fryncyn naturiol "
   "ar ochr ddwyreiniol y pentref; ger y ganolfan roedd "
   "parc, y gellir ei adnabod o enwau lleoedd o hyd; saif melin ger afon Alun ar safle a ddefnyddiwyd er o leiaf 1315. "
   "Galwodd John Leland Lanarmon yn blwyf enwocaf Iâl, â phererindod ac offrwm mawr i Sant Garmon.",
   "https://heneb.org.uk/archive/cpat/ycom/denbigh/llanarmonynial.pdf")

_s("cb37-palmer-faerdre", "Palmer and Owen, Ancient Tenures (1910)", "Palmer ac Owen, Ancient Tenures (1910)",
   "A History of Ancient Tenures of Land in North Wales and the Marches, 2nd ed., pp. 101–103, 120, 155–156",
   "Alfred Neobard Palmer and Edward Owen (Wrexham and London: the authors, 1910); Internet Archive",
   "Alfred Neobard Palmer ac Edward Owen (Wrecsam a Llundain: yr awduron, 1910); Internet Archive",
   "The maerdref was not in origin a farm on an estate but that particular tract of land in a commote which in a special "
   "sense belonged to the lord of the commote, always within or near his llys or official residence; it was on the men "
   "of the maerdref that the lord chiefly depended for ploughing, sowing and reaping his land and mowing his meadow; "
   "‘maerdy’ and ‘maerdref’ are, almost wherever they occur, notes of the demesne; Deganwy castle, at the maerdref of "
   "Creuddyn, was still called ‘Castell y faerdre’ in 1635 (pp. 101–103). ‘In the commot of Yale the moated mound of "
   "Tomen y faerdre is not in the township of Llanarmon, the caput of the commot, but in that of Creigiog is glan, and "
   "separated from Llanarmon by the river Alyn’; the lord’s castle, park, court house, mill or meadow, even when "
   "detached, always lay on the lord’s demesne (pp. 120–121). After the deaths of Llywelyn and Gruffudd, children and heirs of Madog ap Gruffudd, the last reigning prince of "
   "Powys Fadog, Edward I took all their lands into his own hands, and on "
   "7 October 1282 gave the commotes of Wrexham and Marford to John, earl of Warenne and Surrey, with the commote of "
   "Yale and the castle of Dinas Brân, held till then by Gruffudd ap Gruffudd, alias Gruffudd Fychan; ‘Thus was "
   "constituted the lordship of Bromfield and Yale’ (pp. 155–156).",
   "Nid fferm ar ystad oedd y faerdref yn wreiddiol ond y darn arbennig hwnnw o dir mewn cwmwd a berthynai mewn ystyr "
   "neilltuol i arglwydd y cwmwd, bob amser yn ymyl ei lys; ar wŷr y faerdref y dibynnai’r arglwydd yn bennaf i aredig, "
   "hau a medi ei dir a thorri ei weirglodd; mae ‘maerdy’ a ‘maerdref’, bron ym mhob man y digwyddant, yn arwydd o dir "
   "bwrdd; gelwid castell Degannwy, ym maerdref Creuddyn, yn ‘Gastell y faerdre’ o hyd yn 1635 (tt. 101–103). Yng "
   "nghwmwd Iâl nid yw twmpath ffosedig Tomen y Faerdre yn nhrefgordd Llanarmon, pen y cwmwd, ond yn nhrefgordd "
   "Creigiog Is Glan, wedi’i gwahanu oddi wrth Lanarmon gan afon Alun; roedd castell, parc, llys, melin neu weirglodd yr "
   "arglwydd, hyd yn oed pan fyddent ar wahân, bob amser ar ei dir bwrdd (tt. 120–121). Wedi marw Llywelyn a Gruffudd, "
   "plant ac etifeddion Madog ap Gruffudd, tywysog olaf Powys Fadog, cymerodd Edward I eu holl diroedd i’w law ei hun, ac ar 7 Hydref 1282 "
   "rhoddodd gymydau Wrecsam a Marffordd i John, iarll Warenne a Surrey, gyda chwmwd Iâl a chastell Dinas Brân, a "
   "ddaliwyd hyd hynny gan Ruffudd ap Gruffudd, neu Ruffudd Fychan; felly y lluniwyd arglwyddiaeth Brwmffild ac Iâl "
   "(tt. 155–156).",
   _AO + "cu31924030047835")

_s("cb37-brut-ial", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, pp. 176–177 and 188–189 (the castle in Iâl)",
   "ed. and trans. John Williams ab Ithel (London: Longman, 1860); Internet Archive",
   "gol. a chyf. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive",
   "Under 1148 (p. 177): ‘The ensuing year, Owain, son of Gruffudd, son of Cynan, built a castle in Yale’; Welsh text "
   "(p. 176): ‘y dadeilawd Owein uab Grufud ab Kynan gastell yn Ial’. After Henry II’s expedition into Gwynedd, when the "
   "king made peace with Owain and Cadwaladr had his territory restored to him, and the king returned to England "
   "(p. 189): ‘Then Iorwerth the Red, son of Maredudd, returned to the castle of Yale, and burned it’; Welsh text "
   "(p. 188): ‘yd ymchoelawd Iorwoerth Goch uab Maredud y gastell Ial ac y llosges’.",
   "Dan 1148 (t. 176): ‘y dadeilawd Owein uab Grufud ab Kynan gastell yn Ial’. Wedi ymgyrch Harri II i Wynedd, pan "
   "wnaeth y brenin heddwch ag Owain a chael o Gadwaladr ei gyfoeth yn ôl, a’r brenin yn dychwelyd i Loegr (t. 188): "
   "‘yd ymchoelawd Iorwoerth Goch uab Maredud y gastell Ial ac y llosges’.",
   _AO + "brutytywysogiono00cara")

_s("cb37-lloyd-john-faerdre", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. 2, ch. XVII, ‘Llywelyn the Great’, pp. 636–638", *_LLOYD,
   "In 1211 John took the four cantrefs of the Perfeddwlad from Llywelyn, with some thirty hostages and a great tribute "
   "of cattle; he then set out on a scheme of conquest and settlement over the whole of Wales, and not only at "
   "Aberystwyth, ‘but also in the Middle Country and in Powys, castles began to rise’. At the end of June 1212 a league "
   "of Llywelyn, Maelgwn, Rhys Gryg and Gwenwynwyn rose in sudden revolt, released by the pope from their allegiance; "
   "Llywelyn recovered the whole of the Perfeddwlad except the castles of Rhuddlan and Deganwy, and Gwenwynwyn besieged "
   "Robert of Vieuxpont in his new castle at Mathrafal; Madog ap Gruffudd in north Wales held aloof from the rising, "
   "and Llywelyn regained ‘his natural position as leader of the Welsh people’.",
   "Yn 1211 cymerodd John bedwar cantref y Berfeddwlad oddi ar Lywelyn, gyda thua deg ar hugain o wystlon a theyrnged "
   "fawr o wartheg; yna aeth ati i goncro a gwladychu Cymru gyfan, ac nid yn Aberystwyth yn unig ond yn y Berfeddwlad ac "
   "ym Mhowys hefyd dechreuodd cestyll godi. Ddiwedd Mehefin 1212 cododd cynghrair Llywelyn, Maelgwn, Rhys Gryg a "
   "Gwenwynwyn mewn gwrthryfel sydyn, wedi i’r pab eu rhyddhau o’u teyrngarwch; adenillodd Llywelyn y Berfeddwlad gyfan "
   "ac eithrio cestyll Rhuddlan a Degannwy, a gwarchaeodd Gwenwynwyn ar Robert de Vieuxpont yn ei gastell newydd ym "
   "Mathrafal; cadwodd Madog ap Gruffudd yn y gogledd allan o’r codiad, ac adenillodd Llywelyn ei le naturiol yn "
   "arweinydd y Cymry.",
   _LLOYD2_URL)

_s("cb37-pennant-faerdre", "Pennant, Tours in Wales", "Pennant, Tours in Wales",
   "Tours in Wales, vol. II, pp. 13–18 and 25–26: Tommen y Rhodwydd, Llanarmon and Tommen y Vardra", *_PENNANT,
   "Close to the road-side lies Tommen y Rhodwydd, once a fortress known as the castle of Yale, built by Owain Gwynedd "
   "about 1148; a vast artificial mount with a loftier one near one end, the keep, surrounded by a great foss and "
   "rampart, with a single entrance; burnt nine years after it was built by Iorwerth Goch ap Maredudd; from Tommen y Rhodwydd Pennant ‘crossed the country for about two miles to the village of Llandegla’ (pp. 13–15). At "
   "Llanarmon the church is dedicated to St Germanus, whose image is in the church wall; in Leland’s day there was a "
   "great resort of pilgrims; in the church is the tomb of Gruffudd ap Llywelyn ab Ynyr, inscribed ‘Hic jacet Grufudd ap "
   "Lhewelyn ap Ynyr’, with a dog at his feet (pp. 17–18). ‘Upon the bank of the river, near the village of Llanarmon, "
   "is a vast artificial mount, called Tommen y Vardra, once the site of a castelet; the reliques of which appear in a "
   "small square foundation. The river bounds one side of the mount, a deep ditch the other.’ Not far from it is a great "
   "natural cavern (p. 25). Rhys’s note: ‘Y Vardra means Y Faerdref, the town of the mayor or the steward, a place-name "
   "of frequent occurrence in Wales’ (p. 25).",
   "Ar fin y ffordd mae Tomen y Rhodwydd, caer a elwid gynt yn gastell Iâl, a gododd Owain Gwynedd tua 1148; twmpath "
   "mawr o waith dyn ac un uwch ger un pen, y gorthwr, a ffos a chlawdd mawr o’u cwmpas, ag un fynedfa; fe’i llosgwyd naw "
   "mlynedd wedi’i godi gan Iorwerth Goch ap Maredudd; o Domen y Rhodwydd croesodd Pennant y wlad am tua dwy filltir i bentref Llandegla (tt. 13–15). Yn Llanarmon cysegrwyd yr eglwys i Garmon, a’i ddelw "
   "ym mur yr eglwys; yn nydd Leland deuai tyrfa o bererinion yno; yn yr eglwys mae beddrod Gruffudd ap Llywelyn ab Ynyr, "
   "a’r geiriau ‘Hic jacet Grufudd ap Lhewelyn ap Ynyr’, a chi wrth ei draed (tt. 17–18). Ar lan yr afon, ger pentref "
   "Llanarmon, mae twmpath mawr o waith dyn o’r enw Tommen y Vardra, safle caer fechan gynt, y gwelir ei holion mewn "
   "sylfaen fechan sgwâr; yr afon sy’n ffinio un ochr i’r twmpath a ffos ddofn y llall. Heb fod ymhell ohono mae ogof "
   "naturiol fawr (t. 25). Nodyn Rhys: ystyr Y Vardra yw Y Faerdref, tref y maer neu’r stiward, enw lle cyffredin yng "
   "Nghymru (t. 25).",
   _AO + "toursinwales02penn")

_s("cb37-lewis-llanarmon", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llanarmon (Yale), pp. 473–478", *_LEWIS,
   "Llanarmon, a parish in the union of Ruthin, chiefly in the hundred of Yale, county of Denbigh, five miles east by "
   "south of Ruthin, with 1,823 inhabitants and about 14,000 acres; the village is pleasantly situated on the river "
   "Alyn; Bodidris was the seat of the Lloyd family, founded by Ynyr of Yale, who fought under Llywelyn the Great; the "
   "church, dedicated to St Germanus or Garmon, holds the armed figure of a knight inscribed ‘Hic jacet Gryfyd ap "
   "Llewelyn ap Ynyr’; in a niche in the outer wall is the figure of a bishop said to be St Germanus; about a mile and a "
   "half from the village are two artificial mounts, on the loftier of which stood the castle of Iâl built by Owain "
   "Gwynedd in 1148; near Tommen-y-Rhodwydd is a spring dedicated to St Garmon.",
   "Llanarmon, plwyf yn undeb Rhuthun, yn bennaf yng nghantref Iâl, Sir Ddinbych, bum milltir i’r dwyrain a’r de o "
   "Ruthun, â 1,823 o drigolion a thua 14,000 o erwau; saif y pentref yn hyfryd ar afon Alun; Bodidris oedd cartref "
   "teulu’r Llwydiaid, a sefydlwyd gan Ynyr o Iâl, a ymladdodd dan Lywelyn Fawr; yn yr eglwys, a gysegrwyd i Garmon, mae "
   "delw marchog arfog a’r geiriau ‘Hic jacet Gryfyd ap Llewelyn ap Ynyr’; mewn cilfach yn y mur allanol mae delw esgob "
   "y dywedir mai Garmon ydyw; tua milltir a hanner o’r pentref mae dau dwmpath o waith dyn, ac ar yr uchaf safai castell "
   "Iâl a gododd Owain Gwynedd yn 1148; ger Tomen y Rhodwydd mae ffynnon wedi’i chysegru i Garmon.",
   _BHO + "pp473-478")


LONG["tomen-y-faerdre"] = _page([
    ("Tomen y Faerdre is the castle mound of the commote of Iâl, raised on a rocky knoll on the east bank of the Alun, facing the village and church of Llanarmon-yn-Iâl across the river.[[cite:cb37-cadw-faerdre,cb37-cpat-llanarmon]] Its name means ‘the mound of the maerdref’, the township that belonged to the lord of the commote and worked the land around his court.[[cite:cb37-pennant-faerdre,cb37-palmer-faerdre]] The mound was the centre of the lords of Iâl, with their mill and demesne beside it. Cadw records that King John restored it and cut its ditch in 1212, and protects it as a monument of national importance.[[cite:cf-pfad-lloyd-ch8,cb37-cpat-llanarmon,cb37-cadw-faerdre]]",
     "Tomen y Faerdre yw tomen gastell cwmwd Iâl, a godwyd ar fryncyn creigiog ar lan ddwyreiniol afon Alun, gyferbyn â phentref ac eglwys Llanarmon-yn-Iâl dros yr afon.[[cite:cb37-cadw-faerdre,cb37-cpat-llanarmon]] Ystyr yr enw yw ‘tomen y faerdref’, y drefgordd a berthynai i arglwydd y cwmwd ac a weithiai’r tir o gylch ei lys.[[cite:cb37-pennant-faerdre,cb37-palmer-faerdre]] Y domen oedd canolfan arglwyddi Iâl, a’u melin a’u tir bwrdd wrth ei hymyl. Mae Cadw yn cofnodi i’r Brenin John ei hadfer a thorri ei ffos yn 1212, ac yn ei gwarchod fel heneb o bwysigrwydd cenedlaethol.[[cite:cf-pfad-lloyd-ch8,cb37-cpat-llanarmon,cb37-cadw-faerdre]]"),
    ("|| Stands | On the east bank of the Alun, across the river from Llanarmon-yn-Iâl, Denbighshire[[cite:cb37-cadw-faerdre,cb37-palmer-faerdre]]",
     "|| Saif | Ar lan ddwyreiniol afon Alun, dros yr afon o Lanarmon-yn-Iâl, Sir Ddinbych[[cite:cb37-cadw-faerdre,cb37-palmer-faerdre]]"),
    ("|| Kind | A motte, an earth castle mound shaped from a natural outcrop, with a ditch and counterscarp[[cite:cb37-cadw-faerdre]]",
     "|| Math | Mwnt, tomen gastell o bridd wedi’i naddu o frigiad naturiol, â ffos a gwrthglawdd[[cite:cb37-cadw-faerdre]]"),
    ("|| Size | About 6 metres high, with a summit about 30 metres across[[cite:cb37-cadw-faerdre]]",
     "|| Maint | Tua 6 metr o uchder, a’i phen tua 30 metr ar draws[[cite:cb37-cadw-faerdre]]"),
    ("|| Recorded | Restored and ditched for King John in 1212; the lord’s court of Iâl in 1315[[cite:cb37-cadw-faerdre,cb37-cpat-llanarmon]]",
     "|| Cofnodwyd | Adferwyd a chloddiwyd ffos iddi dros y Brenin John yn 1212; llys arglwydd Iâl yn 1315[[cite:cb37-cadw-faerdre,cb37-cpat-llanarmon]]"),
    ("|| Protected | A scheduled monument (Cadw DE006)[[cite:cb37-cadw-faerdre]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw DE006)[[cite:cb37-cadw-faerdre]]"),
    ("## The Maerdref of Iâl",
     "## Maerdref Iâl"),
    ("J. E. Lloyd took the commote of Iâl for the ancient home of the kings of Powys in the north of their realm: a long strip of upland that took in the western part of the valley of the Alun and reached the Dee at the gorges of Llangollen. In it stood the hill-fort of Dinas Brân, the pillar of King Elisedd, and the old church of Llanarmon-yn-Iâl, which honoured St Garmon, the saint of the founder of the house of Powys. ‘Iâl was the heart of Northern Powys’, Lloyd wrote, and it stayed in Welsh hands for as long as the Cymry kept their independence.[[cite:cf-pfad-lloyd-ch8]] Garmon’s church was long held the leading church of the commote, a mother church served by a clas. It appears as Sancto Garmano in the taxation of 1254 and as Thlanharmon in Yal in 1314.[[cite:cb37-cpat-llanarmon]]",
     "Credai J. E. Lloyd mai cwmwd Iâl oedd hen gartref brenhinoedd Powys yng ngogledd eu teyrnas: llain hir o ucheldir a gynhwysai ran orllewinol dyffryn Alun ac a gyrhaeddai Ddyfrdwy wrth geunentydd Llangollen. Ynddo safai caer Dinas Brân, colofn y Brenin Elisedd, a hen eglwys Llanarmon-yn-Iâl, a anrhydeddai Sant Garmon, sant sylfaenydd tŷ Powys. Iâl oedd calon gogledd Powys, chwedl Lloyd, ac arhosodd yn nwylo’r Cymry cyhyd ag y cadwasant eu hannibyniaeth.[[cite:cf-pfad-lloyd-ch8]] Ers tro ystyrir eglwys Garmon yn brif eglwys y cwmwd, mam-eglwys a wasanaethid gan glas. Fe’i ceir fel Sancto Garmano yn nhrethiad 1254 ac fel Thlanharmon in Yal yn 1314.[[cite:cb37-cpat-llanarmon]]"),
    ("Every commote under the Welsh princes had its maerdref, the land that belonged in a special sense to the lord of the commote and lay beside his llys, his court. Alfred Neobard Palmer and Edward Owen showed that the lord relied above all on the men of the maerdref to plough, sow and reap his fields and mow his meadows, and that the names maerdy and maerdref mark the lord’s own land almost wherever they are found.[[cite:cb37-palmer-faerdre]] At Llanarmon the historian Glanville Jones placed the bond township of the maerdref, Tre’r Llan, around the church, with the lord’s court across the river. Palmer and Owen noted that the moated mound lies not in the township of Llanarmon, the head of the commote, but in Creigiog Is Glan, with the Alun between them, as the lord’s castle, mill and park were always his own demesne wherever they lay.[[cite:cb37-cpat-llanarmon,cb37-palmer-faerdre]]",
     "Roedd gan bob cwmwd dan y tywysogion Cymreig ei faerdref, y tir a berthynai mewn ystyr arbennig i arglwydd y cwmwd ac a orweddai wrth ei lys. Dangosodd Alfred Neobard Palmer ac Edward Owen mai ar wŷr y faerdref y dibynnai’r arglwydd yn anad neb i aredig, hau a medi ei gaeau a thorri ei weirgloddiau, a bod yr enwau maerdy a maerdref yn nodi tir yr arglwydd ei hun bron ym mhob man y ceir hwy.[[cite:cb37-palmer-faerdre]] Yn Llanarmon gosododd yr hanesydd Glanville Jones drefgordd gaeth y faerdref, Tre’r Llan, o gylch yr eglwys, a llys yr arglwydd dros yr afon. Nododd Palmer ac Owen nad yn nhrefgordd Llanarmon, pen y cwmwd, y mae’r domen ffosedig ond yng Nghreigiog Is Glan, ac afon Alun rhyngddynt, gan mai tir bwrdd yr arglwydd oedd ei gastell, ei felin a’i barc lle bynnag y safent.[[cite:cb37-cpat-llanarmon,cb37-palmer-faerdre]]"),
    ("## Owain Gwynedd and the Castle of Iâl",
     "## Owain Gwynedd a Chastell Iâl"),
    ("In the wars of the twelfth century Iâl lay between Gwynedd and Powys. Mold had fallen to the men of Gwynedd, and the Brut records that Owain Gwynedd, son of Gruffudd ap Cynan, ‘built a castle in Yale’; Lloyd dates it to 1149 and places it at Buddugre, commanding the pass from Dyffryn Clwyd, the mound now called Tomen y Rhodwydd, beside the road about two miles from Llandegla.[[cite:b3f-lloyd-1150,cb37-brut-ial,cf-pfad-lloyd-madog,cb37-pennant-faerdre]] Madog ap Maredudd, the last king of all Powys, lost his lands in Iâl for a time and won them back in 1157 with the support of Henry II, when the king came into north Wales.[[cite:cf-pfad-dwb-madog]] After the king made peace with Owain and went home, the Brut continues, ‘Iorwerth the Red, son of Maredudd, returned to the castle of Yale, and burned it’.[[cite:cb37-brut-ial]]",
     "Yn rhyfeloedd y ddeuddegfed ganrif gorweddai Iâl rhwng Gwynedd a Phowys. Roedd yr Wyddgrug wedi syrthio i wŷr Gwynedd, ac mae’r Brut yn cofnodi i Owain Gwynedd fab Gruffudd ap Cynan godi ‘gastell yn Ial’; mae Lloyd yn ei ddyddio i 1149 ac yn ei osod ym Muddugre, yn rheoli’r bwlch o Ddyffryn Clwyd, y domen a elwir heddiw yn Domen y Rhodwydd, ar fin y ffordd tua dwy filltir o Landegla.[[cite:b3f-lloyd-1150,cb37-brut-ial,cf-pfad-lloyd-madog,cb37-pennant-faerdre]] Collodd Madog ap Maredudd, brenin olaf Powys gyfan, ei diroedd yn Iâl am gyfnod a’u hennill yn ôl yn 1157 gyda chefnogaeth Harri II, pan ddaeth y brenin i ogledd Cymru.[[cite:cf-pfad-dwb-madog]] Wedi i’r brenin wneud heddwch ag Owain a mynd adref, medd y Brut, ‘yd ymchoelawd Iorwoerth Goch uab Maredud y gastell Ial ac y llosges’.[[cite:cb37-brut-ial]]"),
    ("Thomas Pennant, following David Powel, described Tomen y Rhodwydd as the castle of Iâl that Owain Gwynedd built and Iorwerth Goch burnt nine years later, and in 1849 Samuel Lewis recorded the castle of Iâl on the loftier of two great mounds about a mile and a half from Llanarmon.[[cite:cb37-pennant-faerdre,cb37-lewis-llanarmon]] Cadw’s record for Tomen y Faerdre also links this mound to Owain Gwynedd in 1149, as part of his annexation of Powys, and to its taking and burning by Iorwerth Goch ap Maredudd of Powys in 1157.[[cite:cb37-cadw-faerdre]] Both mounds were castles of the commote of Iâl in the years when the princes of Gwynedd and of Powys contended for it, and Tomen y Faerdre remained the seat of its lords.[[cite:cb37-cpat-llanarmon]]",
     "Disgrifiodd Thomas Pennant, gan ddilyn David Powel, Domen y Rhodwydd fel castell Iâl a gododd Owain Gwynedd ac a losgodd Iorwerth Goch naw mlynedd yn ddiweddarach, ac yn 1849 cofnododd Samuel Lewis gastell Iâl ar yr uchaf o ddau dwmpath mawr tua milltir a hanner o Lanarmon.[[cite:cb37-pennant-faerdre,cb37-lewis-llanarmon]] Mae cofnod Cadw ar gyfer Tomen y Faerdre hefyd yn cysylltu’r domen hon ag Owain Gwynedd yn 1149, yn rhan o’i gyfeddiannu ar Bowys, ac â’i chipio a’i llosgi gan Iorwerth Goch ap Maredudd o Bowys yn 1157.[[cite:cb37-cadw-faerdre]] Castell yng nghwmwd Iâl oedd y naill domen a’r llall yn y blynyddoedd pan ymrysonai tywysogion Gwynedd a Phowys amdano, ac arhosodd Tomen y Faerdre yn ganolfan ei arglwyddi.[[cite:cb37-cpat-llanarmon]]"),
    ("## The Lords of Powys Fadog and King John",
     "## Arglwyddi Powys Fadog a’r Brenin John",),
    ("After Madog ap Maredudd died in 1160 his lands were shared, and Iâl passed with Maelor to his son Gruffudd Maelor. At the Council of Oxford in 1177 northern Powys was represented by ‘Gruffydd of Bromfield, ruler of Maelor and of Iâl’.[[cite:cf-pfad-dwb-gruffudd,cf-pfad-lloyd-gruffudd]] His son Madog ap Gruffudd, who gave his name to Powys Fadog, came to rule Welsh and English Maelor, Iâl, Nanheudwy and Cynllaith. On 28 January 1201 Madog settled Cistercian monks at Llyn Egwestl in Iâl, in the valley named from the pillar of Elisedd Glyn y Groes, and so founded Valle Crucis, endowing it with lands in Iâl and Glyndyfrdwy. Tomen y Faerdre and the abbey thus stood in the same commote, under the same lord.[[cite:cf-pfad-lloyd-fadog]]",
     "Wedi marw Madog ap Maredudd yn 1160 rhannwyd ei diroedd, ac aeth Iâl gyda Maelor i’w fab Gruffudd Maelor. Yng Nghyngor Rhydychen yn 1177 cynrychiolid gogledd Powys gan Ruffudd o Fromffild, rheolwr Maelor ac Iâl.[[cite:cf-pfad-dwb-gruffudd,cf-pfad-lloyd-gruffudd]] Daeth ei fab Madog ap Gruffudd, a roes ei enw i Bowys Fadog, i reoli Maelor Gymraeg a Saesneg, Iâl, Nanheudwy a Chynllaith. Ar 28 Ionawr 1201 gosododd Madog fynaich Sistersaidd yn Llyn Egwestl yn Iâl, yn y glyn a enwyd ar ôl colofn Elisedd yn Lyn y Groes, a thrwy hynny sefydlu Abaty Glyn y Groes, a’i waddoli â thiroedd yn Iâl a Glyndyfrdwy. Safai Tomen y Faerdre a’r abaty felly yn yr un cwmwd, dan yr un arglwydd.[[cite:cf-pfad-lloyd-fadog]]"),
    ("In 1211 King John marched into Gwynedd and took the four cantrefs of the Perfeddwlad from Llywelyn ab Iorwerth. He then reached for the whole of Wales, and ‘in the Middle Country and in Powys, castles began to rise’, in Lloyd’s words.[[cite:cb37-lloyd-john-faerdre]] Cadw records that Tomen y Faerdre was restored and ditched for the king in 1212.[[cite:cb37-cadw-faerdre]] At the end of June that year Llywelyn, Maelgwn ap Rhys, Rhys Gryg and Gwenwynwyn rose together, released by the pope from their allegiance to John. Llywelyn won back the whole of the Perfeddwlad except the castles of Rhuddlan and Deganwy, and Madog ap Gruffudd of northern Powys stood apart from the rising. In Lloyd’s judgement the summer of 1212 gave Llywelyn back ‘his natural position as leader of the Welsh people’.[[cite:cb37-lloyd-john-faerdre]]",
     "Yn 1211 ymdeithiodd y Brenin John i Wynedd a chymryd pedwar cantref y Berfeddwlad oddi ar Lywelyn ab Iorwerth. Yna estynnodd am Gymru gyfan, a dechreuodd cestyll godi yn y Berfeddwlad ac ym Mhowys, chwedl Lloyd.[[cite:cb37-lloyd-john-faerdre]] Mae Cadw yn cofnodi i Domen y Faerdre gael ei hadfer a’i ffosi dros y brenin yn 1212.[[cite:cb37-cadw-faerdre]] Ddiwedd Mehefin y flwyddyn honno cododd Llywelyn, Maelgwn ap Rhys, Rhys Gryg a Gwenwynwyn gyda’i gilydd, wedi i’r pab eu rhyddhau o’u teyrngarwch i John. Adenillodd Llywelyn y Berfeddwlad gyfan ac eithrio cestyll Rhuddlan a Degannwy, a chadwodd Madog ap Gruffudd o ogledd Powys allan o’r codiad. Ym marn Lloyd rhoddodd haf 1212 ei le naturiol yn ôl i Lywelyn yn arweinydd y Cymry.[[cite:cb37-lloyd-john-faerdre]]"),
    ("## The Court of the Lord of Iâl",
     "## Llys Arglwydd Iâl"),
    ("Powys Fadog stayed with the line of Madog. When his son Gruffudd ap Madog died in December 1269 and was buried at Valle Crucis, his lands were shared among his four sons, and Gruffudd ap Gruffudd received Iâl; he appears as ‘dominus de Yale’, lord of Iâl, in February 1278.[[cite:cf-pfad-lloyd-1269]] After the deaths of Llywelyn and Gruffudd, the young sons and heirs of Madog, eldest son of Gruffudd ap Madog and the last reigning prince of Powys Fadog, Edward I took their lands into his own hands. On 7 October 1282 he gave the commotes of Wrexham and Marford to John de Warenne, earl of Surrey, with the commote of Iâl and the castle of Dinas Brân, which Gruffudd Fychan had held until then. ‘Thus was constituted the lordship of Bromfield and Yale,’ Palmer and Owen wrote.[[cite:cb37-palmer-faerdre]]",
     "Arhosodd Powys Fadog gyda llinach Madog. Pan fu farw ei fab Gruffudd ap Madog ym mis Rhagfyr 1269 a’i gladdu yng Nglyn y Groes, rhannwyd ei diroedd rhwng ei bedwar mab, a chafodd Gruffudd ap Gruffudd Iâl; mae’n ymddangos fel ‘dominus de Yale’, arglwydd Iâl, ym mis Chwefror 1278.[[cite:cf-pfad-lloyd-1269]] Wedi marw Llywelyn a Gruffudd, meibion ifainc ac etifeddion Madog, mab hynaf Gruffudd ap Madog a thywysog olaf Powys Fadog, cymerodd Edward I eu tiroedd i’w law ei hun. Ar 7 Hydref 1282 rhoddodd gymydau Wrecsam a Marffordd i John de Warenne, iarll Surrey, gyda chwmwd Iâl a chastell Dinas Brân, a ddaliwyd hyd hynny gan Ruffudd Fychan. Felly y lluniwyd arglwyddiaeth Brwmffild ac Iâl, chwedl Palmer ac Owen.[[cite:cb37-palmer-faerdre]]"),
    ("The old centre of the commote carried on under the new lords. An Extent of Bromfield and Yale made in 1315 records the manorial court of Iâl at Tomen y Faerdre, with a mill and demesne land. The court was to consist of ‘one hall, one chamber, one stable, one grange and one cattle shed’, each house 64 feet long, roofed with laths rather than thatch. A mill still stands close to the Alun on a site in use since at least 1315, and a park lay beside the court, still known from the names of fields. The Royal Commission, writing in 1914, argued that the mound itself had been the llys of the lords of Iâl.[[cite:cb37-cpat-llanarmon]]",
     "Parhaodd hen ganolfan y cwmwd dan yr arglwyddi newydd. Mae Stent Brwmffild ac Iâl a wnaed yn 1315 yn cofnodi llys maenor Iâl yn Nhomen y Faerdre, â melin a thir bwrdd. Roedd y llys i gynnwys neuadd, siambr, stabl, ysgubor a beudy, pob tŷ yn 64 troedfedd o hyd, a’u toi ag estyll yn lle gwellt. Saif melin o hyd ger afon Alun ar safle a ddefnyddiwyd er o leiaf 1315, ac roedd parc wrth ymyl y llys, y gellir ei adnabod o hyd o enwau’r caeau. Dadleuodd y Comisiwn Brenhinol, yn 1914, mai’r domen ei hun oedd llys arglwyddi Iâl.[[cite:cb37-cpat-llanarmon]]"),
    ("## Tommen y Vardra",
     "## Tommen y Vardra"),
    ("Thomas Pennant described Llanarmon in his Tours in Wales. He found the church dedicated to St Germanus, with an image of the saint in the wall and, inside, the tomb of Gruffudd ap Llywelyn ab Ynyr of Bodidris with a dog at his feet. ‘Upon the bank of the river, near the village of Llanarmon,’ he wrote, ‘is a vast artificial mount, called Tommen y Vardra, once the site of a castelet; the reliques of which appear in a small square foundation. The river bounds one side of the mount, a deep ditch the other.’ John Rhys, editing the Tours in 1883, explained the name: ‘Y Vardra means Y Faerdref, the town of the mayor or the steward, a place-name of frequent occurrence in Wales.’[[cite:cb37-pennant-faerdre]] Samuel Lewis found the village ‘pleasantly situated on the river Alyn’ in 1849, with Garmon’s church still holding its knight and its bishop.[[cite:cb37-lewis-llanarmon]]",
     "Disgrifiodd Thomas Pennant Lanarmon yn ei Tours in Wales. Cafodd yr eglwys wedi’i chysegru i Garmon, â delw o’r sant yn y mur ac, oddi mewn, feddrod Gruffudd ap Llywelyn ab Ynyr o Fodidris a chi wrth ei draed. Ar lan yr afon, ger pentref Llanarmon, meddai, mae twmpath mawr o waith dyn o’r enw Tommen y Vardra, safle caer fechan gynt, y gwelir ei holion mewn sylfaen fechan sgwâr; yr afon sy’n ffinio un ochr i’r twmpath a ffos ddofn y llall. Eglurodd John Rhys, wrth olygu’r Tours yn 1883, mai ystyr Y Vardra yw Y Faerdref, tref y maer neu’r stiward, enw lle cyffredin yng Nghymru.[[cite:cb37-pennant-faerdre]] Cafodd Samuel Lewis y pentref mewn man hyfryd ar afon Alun yn 1849, ac eglwys Garmon yn dal i gadw ei marchog a’i hesgob.[[cite:cb37-lewis-llanarmon]]"),
    ("Tomen y Faerdre still rises from its outcrop above the Alun, its ditch and counterscarp turned away from the river, across the water from Garmon’s church. Cadw counts it well preserved and an important relic of the medieval landscape, with a strong likelihood that the mound and the ground around it still hold the remains of its buildings.[[cite:cb37-cadw-faerdre]] Its name keeps the memory of the maerdref of Iâl, and its story runs from the contest of Owain Gwynedd and the princes of Powys, through the work of 1212, to the court of the lords of Iâl recorded in 1315. Tomen y Rhodwydd, the other castle mound of the commote, stands beside the road about two miles from Llandegla, and the two together mark the heart of northern Powys.[[cite:cb37-cpat-llanarmon,cb37-pennant-faerdre,cf-pfad-lloyd-ch8]]",
     "Mae Tomen y Faerdre yn dal i godi o’i brigiad uwchben afon Alun, a’i ffos a’i gwrthglawdd yn wynebu oddi wrth yr afon, dros y dŵr o eglwys Garmon. Mae Cadw yn ei chyfrif mewn cyflwr da ac yn grair pwysig o’r tirlun canoloesol, a’r domen a’r tir o’i chwmpas yn debygol iawn o gadw olion ei hadeiladau.[[cite:cb37-cadw-faerdre]] Mae ei henw yn cadw cof am faerdref Iâl, ac mae ei hanes yn rhedeg o ymryson Owain Gwynedd a thywysogion Powys, drwy waith 1212, hyd at lys arglwyddi Iâl a gofnodwyd yn 1315. Saif Tomen y Rhodwydd, tomen gastell arall y cwmwd, ar fin y ffordd tua dwy filltir o Landegla, a gyda’i gilydd mae’r ddwy yn nodi calon gogledd Powys.[[cite:cb37-cpat-llanarmon,cb37-pennant-faerdre,cf-pfad-lloyd-ch8]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-cantref-powys-fadog.html | Powys Fadog",
     "-> place-cantref-powys-fadog.html | Powys Fadog"),
    ("-> place-vallecrucis.html | Valle Crucis Abbey",
     "-> place-vallecrucis.html | Abaty Glyn y Groes"),
    ("-> place-dinasbran.html | Dinas Brân",
     "-> place-dinasbran.html | Dinas Brân"),
    ("-> person-owain-gwynedd.html | Owain Gwynedd",
     "-> person-owain-gwynedd.html | Owain Gwynedd"),
    ("-> person-madog-ap-maredudd.html | Madog ap Maredudd",
     "-> person-madog-ap-maredudd.html | Madog ap Maredudd"),
    ("-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor",
     "-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor"),
    ("-> event-gruffudd-ap-madog-and-powys-fadog.html | Gruffudd ap Madog and Powys Fadog, 1257–1282",
     "-> event-gruffudd-ap-madog-and-powys-fadog.html | Gruffudd ap Madog a Phowys Fadog, 1257–1282"),
    ("-> battle-mold-castle-taken.html | Mold Castle taken, 1146",
     "-> battle-mold-castle-taken.html | Cipio Castell yr Wyddgrug, 1146"),
    ("-> person-garmon.html | Garmon",
     "-> person-garmon.html | Garmon"),
    ("-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth",
     "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth"),
])

_PLACE_3 = ("tomen-y-faerdre", "Tomen y Faerdre", "Tomen y Faerdre", "medieval", 53.09643, -3.20633, "1212", "castle", "",
         "The castle mound by the Alun at Llanarmon-yn-Iâl, at the maerdref of the commote of Iâl in Powys Fadog, restored for King John in 1212 and the court of the lords of Iâl in 1315.",
         "Y domen gastell ger afon Alun yn Llanarmon-yn-Iâl, ym maerdref cwmwd Iâl ym Mhowys Fadog, a adferwyd dros y Brenin John yn 1212 ac a oedd yn llys arglwyddi Iâl yn 1315.")

_PHOTO_3 = {"tomen-y-faerdre": ("Tomen y Faerdre at Llanarmon-yn-Ial - geograph.org.uk - 8246600.jpg",
                             "Tomen y Faerdre, the castle mound of the maerdref of Iâl, on its outcrop above the Alun at Llanarmon-yn-Iâl",
                             "Tomen y Faerdre, tomen gastell maerdref Iâl, ar ei brigiad uwchben afon Alun yn Llanarmon-yn-Iâl",
                             "Jeremy Bolwell, CC BY-SA 2.0")}


PLACES = [_PLACE_1, _PLACE_2, _PLACE_3]

PHOTOS = {**_PHOTO_1, **_PHOTO_2, **_PHOTO_3}
