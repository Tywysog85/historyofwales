"""Seven group C castles, one shorter (five-minute) page each (Ifan, 7 December 2026: yes to the ~100 group C castles).
File b27: Castle Nimble, Old Radnor (new place "castle-nimble"), Cilwhybert Motte by the Tarell near Brecon (new place
"cilwhybert-motte"), Cresswell Castle at Cresswell Quay (new place "cresswell-castle"), Crug Eryr, the castle of the Welsh
lords of Maelienydd (new place "crug-eryr-castle"), Cymer Castle, Uchdryd ab Edwin's castle of 1116 above the Mawddach (new
place "cymer-castle"; the older place "cymer" is Cymer Abbey, which keeps its own page), Dale Castle (new place
"dale-castle"; the older place "dale" is Mill Bay, where Harri Tudur landed, which keeps its own page) and Dinerth Castle,
Castell Allt Craig Arth (new place "dinerth-castle"). Same format as src/place_long_castle_b01.py. None of the seven had a
place, a LONG, a GROW or a five-minute ADD before, so nothing was taken out of other files.

Shared names: the Gruffudd ap Rhys who built Dinerth before 1199 is the son of the Lord Rhys, NOT the earlier Gruffudd ap
Rhys (died 1137) of person-gruffudd-ap-rhys.html, so he is not linked. Cadwallon ap Madog of Maelienydd is not the king
Cadwallon of person-cadwallon.html, and Cadwaladr ap Gruffudd is not Cadwaladr Fendigaid of person-cadwaladr.html: neither is
linked.

New sources, prefix cb27-, each opened and read on 8 December 2026: Cadw's scheduled-monument reports (records 742 RD046,
1762 BR127, 2716 PE396, 4014 PE492, 243 RD003, 533 ME150, 758 CD092) and full listed-building reports 4742 (Cymmer Castle),
11990 (Dale Castle) and 19128 (the old castle at Dale Castle); the Gatehouse gazetteer records 844, 851, 46, 944, 750, 513
and 153 (which quote Coflein, the Welsh archaeological trusts and Cadw); J. E. Lloyd, A History of Wales (1911), vols. I and
II; Brut y Tywysogion, ed. John Williams ab Ithel (1860); Gerald of Wales, The Itinerary through Wales, trans. Sir Richard
Colt Hoare (Everyman); Jonathan Williams, History of Radnorshire (1859); Theophilus Jones, History of Brecknockshire
(Glanusk edition, 1909), vol. I; Richard Fenton, A Historical Tour through Pembrokeshire (1811); the Royal Commission's
Inventories of Merioneth (1921) and Pembrokeshire (1925); Samuel Lewis, A Topographical Dictionary of Wales (1849) on British
History Online. Older keys (cb22-, b3f-, f5c-, f25a-, g1b-, cb24-, g39-, g26-, f24b-, g02-) are reused for what their notes say.

Left out for want of a source that could be opened: the Royal Commission's Radnorshire inventory (1913), Coflein and the
Dictionary of Welsh Biography directly, Remfry's and King's castle books, and the "battle of Dineirth" of AD 904 in the Brut,
which may be another Dineirth (Llandrillo in Rhos), so it is not told here.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="
_GH = "https://www.gatehouse-gazetteer.info/Welshsites/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_GHB = ("Philip Davis, The Gatehouse gazetteer of medieval fortifications, quoting Coflein, Cadw and the Welsh archaeological trusts",
        "Philip Davis, gasetïr cestyll Gatehouse, yn dyfynnu Coflein, Cadw ac ymddiriedolaethau archaeolegol Cymru")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_BRUT = ("ed. and trans. John Williams ab Ithel (London: Longman, 1860); Internet Archive",
         "gol. a chyf. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive")
_GER = ("Giraldus Cambrensis, trans. Sir Richard Colt Hoare (Everyman’s Library, London: J. M. Dent); Internet Archive",
        "Gerallt Gymro, cyf. Syr Richard Colt Hoare (Everyman’s Library, Llundain: J. M. Dent); Internet Archive")
_WIL = ("Jonathan Williams (Tenby: R. Mason, 1859; written about 1818); Internet Archive",
        "Jonathan Williams (Dinbych-y-pysgod: R. Mason, 1859; ysgrifennwyd tua 1818); Internet Archive")
_TJ = ("Theophilus Jones, enlarged by Sir Joseph Bailey, Lord Glanusk (Brecknock: Blissett, Davies, 1909; first published 1805–09); Internet Archive",
       "Theophilus Jones, wedi’i helaethu gan Syr Joseph Bailey, Arglwydd Glanusk (Aberhonddu: Blissett, Davies, 1909; cyhoeddwyd gyntaf 1805–09); Internet Archive")
_FEN = ("Richard Fenton (London: Longman, Hurst, Rees, Orme, 1811); Internet Archive",
        "Richard Fenton (Llundain: Longman, Hurst, Rees, Orme, 1811); Internet Archive")
_RCP = ("Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1925); Internet Archive",
        "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1925); Internet Archive")
_RCM = ("Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1921); Internet Archive",
        "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1921); Internet Archive")

_L1 = _AO + "historyofwalesfr01lloyuoft"
_L2 = _AO + "historyofwalesfr02lloyuoft"
_BT = _AO + "brutytywysogiono00cara"
_IT = _AO + "itinerarythroug00girauoft"
_WR = _AO + "historyradnorsh00willgoog"
_TJU = _AO + "b31366727"
_FT = _AO + "b22013179"
_RCPU = _AO + "bwb_KV-186-425"
_RCMU = _AO + "inventoryofanci06roya"

# ---------- Crug Eryr ----------
_s("cb27-cadw-crugeryr", "Cadw, Crug Eryr", "Cadw, Crug Eryr", "Crug Eryr Mound and Bailey Castle (scheduled monument RD003, record 243)", *_CADW,
   "A motte and bailey in the community of New Radnor, on a spur at an altitude of 390 m with superb views north-west towards the Wye "
   "valley; the bailey is unusually small, a fairly regular circle raised about 3 m above the ground round it, behind an earthen rampart "
   "about 1 m high with a shallow ditch outside; the motte is about 5–6 m high, in an even shallower ditch joined to the bailey’s; first "
   "mentioned about 1188 by Giraldus Cambrensis, when it was the seat of Maelgwn, son of Cadwallon ap Madog, and thought to have stayed "
   "in Welsh hands through most of the Middle Ages; of national importance as one of the few documented motte and bailey castles of "
   "almost certain Welsh origin.",
   "Mwnt a beili yng nghymuned Maesyfed, ar esgair 390 m uwchben y môr gyda golygfeydd gwych i’r gogledd-orllewin tua dyffryn Gwy; mae’r "
   "beili’n anarferol o fach, yn gylch gweddol reolaidd wedi’i godi tua 3 m uwchlaw’r tir o’i amgylch, y tu ôl i ragfur pridd tua 1 m o "
   "uchder gyda ffos fas y tu allan; mae’r mwnt tua 5–6 m o uchder, mewn ffos fasach fyth sy’n ymuno â ffos y beili; fe’i crybwyllir "
   "gyntaf tua 1188 gan Gerallt Gymro, pan oedd yn gartref i Faelgwn, mab Cadwallon ap Madog, a chredir iddo aros yn nwylo’r Cymry drwy "
   "ran helaethaf yr Oesoedd Canol; o bwys cenedlaethol fel un o’r ychydig gestyll mwnt a beili a gofnodwyd sydd bron yn sicr o darddiad Cymreig.",
   _SAM + "243")
_s("cb27-gh-crugeryr", "Gatehouse, Castell Crugerydd", "Gatehouse, Castell Crugerydd", "Castell Crugerydd (The Gatehouse Record, no. 844)", *_GHB,
   "Coflein: a roughly square enclosure 40 m across, defined by a bank and ditch, 63 m by 60 m overall, with a ditched mound 26 m across and "
   "4.5 m high over its north-west angle. The Clwyd-Powys Archaeological Trust record: the mound’s flat summit is 5 m across; the ditch "
   "round the site is 5 m wide and 1 m deep; the entrance is across a causeway; excavated in 1936–37, when pottery perhaps of the "
   "thirteenth century came from the ditch of the motte; ‘known as Cruker’s Castle to Giraldus Cambrensis when he stayed there in 1188’; "
   "the site commands the Edw valley. Gatehouse’s comment: probably built by Cadwallon ap Madog, and named as a castle of his son Maelgwn "
   "in 1188.",
   "Coflein: lloc gweddol sgwâr 40 m ar draws, wedi’i ffurfio gan glawdd a ffos, 63 m wrth 60 m i gyd, gyda thwmpath â ffos 26 m ar draws "
   "a 4.5 m o uchder dros ei gornel ogledd-orllewinol. Cofnod Ymddiriedolaeth Archaeolegol Clwyd-Powys: mae copa gwastad y twmpath yn 5 m "
   "ar draws; mae’r ffos o amgylch y safle’n 5 m o led ac 1 m o ddyfnder; eir i mewn ar draws sarn; cloddiwyd yno yn 1936–37, pan gafwyd "
   "crochenwaith o’r drydedd ganrif ar ddeg efallai yn ffos y mwnt; ‘a adwaenid fel Cruker’s Castle i Gerallt Gymro pan arhosodd yno yn "
   "1188’; mae’r safle’n rheoli dyffryn Edw. Sylw Gatehouse: Cadwallon ap Madog a’i cododd yn ôl pob tebyg, a’i enwi’n gastell ei fab "
   "Maelgwn yn 1188.",
   _GH + "844.html")
_s("cb27-gerald-cruker", "Gerald of Wales, Itinerary", "Gerallt Gymro, Hanes y Daith", "The Itinerary through Wales, book I, chapter 1, pp. 11–14: Hereford and Radnor", *_GER,
   "In 1188 Baldwin, archbishop of Canterbury, journeying for the service of the holy cross, came to Radnor on Ash Wednesday with Ranulph "
   "de Glanville and there met Rhys, son of Gruffudd, prince of South Wales; after the sermon Gerald himself ‘arose the first’ and took the "
   "cross; he was followed by Peter, bishop of St David’s, and by ‘Eineon, son of Eineon Clyd, prince of Elvenia’, who said to Rhys, whose daughter he had married, ‘My father and lord! with your permission I hasten to revenge the injury offered to the great father of all.’ ‘Early on the following morning, after the celebration of mass … we came to Cruker Castle, two miles distant from Radnor, where "
   "a strong and valiant youth named Hector’ talked with the archbishop of taking the cross, and took it the next day. ‘The same evening, "
   "Malgo, son of Cadwallon, prince of Melenia, after a short but efficacious exhortation from the archbishop, and not without the tears "
   "and lamentations of his friends, was marked with the sign of the cross.’ The translator’s note placed Cruker at Old Radnor.",
   "Yn 1188 daeth Baldwin, archesgob Caergaint, ar daith yng ngwasanaeth y groes sanctaidd, i Faesyfed ar Ddydd Mercher y Lludw gyda Ranulph "
   "de Glanville a chyfarfod yno â Rhys ap Gruffudd, tywysog De Cymru; wedi’r bregeth Gerallt ei hun a ‘gododd gyntaf’ a chymryd y groes; ei ddilyn gan Peter, esgob Tyddewi, a chan ‘Einion ab Einion Clud, tywysog Elfael’, a ddywedodd wrth Rhys, yr oedd wedi priodi ei ferch, ‘Fy nhad a’m harglwydd! gyda’th ganiatâd brysiaf i ddial y cam a wnaed i dad mawr pawb.’ "
   "‘Yn gynnar fore trannoeth, wedi’r offeren … daethom i Gastell Cruker, ddwy filltir o Faesyfed, lle’ siaradodd llanc cryf a dewr o’r "
   "enw Hector â’r archesgob am gymryd y groes, a’i chymryd drannoeth. ‘Yr un noson’ derbyniodd Malgo, mab Cadwallon, tywysog Maelienydd, "
   "arwydd y groes wedi anogaeth fer ond effeithiol gan yr archesgob, ‘ac nid heb ddagrau a galar ei gyfeillion’. Gosododd nodyn y "
   "cyfieithydd Cruker ym Mhencraig.",
   _IT)
_s("cb27-lloyd-maelienydd", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 472 n. 59, 545, 558, 563, 567, 579, 585 and 599–600: Maelienydd and its princes", *_LLOYD,
   "Madog ab Idnerth died in 1140; two of his sons, Cadwallon and Einion, lived to rule Maelienydd and Elfael. Cadwallon ap Madog of "
   "Maelienydd was the first cousin of the Lord Rhys. When Gerald of Wales, as archdeacon, took up his quarters at Llanbister, ‘the "
   "principal church of Maelienydd’, and appealed to his kinsman Cadwallon, Cadwallon came at once, made the clergy of Llanbister make "
   "amends and sent his son Hywel to escort the archdeacon for the rest of his tour. Of the three thousand who took the cross in 1188 were "
   "Maelgwn ap Cadwallon of Maelienydd, Einion ab Einion Clud of Elfael and Maelgwn son of the Lord Rhys. In 1179 Cadwallon was succeeded "
   "by his son Maelgwn; he had been killed by followers of Roger Mortimer while returning from the king’s presence under a royal "
   "safe-conduct, and the crown treated it as far more serious than a local feud. In 1195 Roger Mortimer attacked Maelienydd and rebuilt "
   "Cymaron, which deprived the sons of Cadwallon, Maelgwn and Hywel, of a substantial part of their inheritance; Maelgwn died in 1197. "
   "On 1 August 1176 the monks of Cwm Hir were restored to their seat on the Clywedog, probably the work of Cadwallon ap Madog, ‘at this "
   "time prince of Ceri and Maelienydd’, with some help from Einion Clud of Elfael.",
   "Bu farw Madog ab Idnerth yn 1140; bu dau o’i feibion, Cadwallon ac Einion, fyw i lywodraethu Maelienydd ac Elfael. Roedd Cadwallon ap "
   "Madog o Faelienydd yn gefnder cyfan i’r Arglwydd Rhys. Pan gymerodd Gerallt Gymro, yn archddiacon, ei lety yn Llanbister, ‘prif "
   "eglwys Maelienydd’, a galw ar ei gâr Cadwallon, daeth Cadwallon ar unwaith, gwnaeth i glerigwyr Llanbister wneud iawn, ac anfonodd ei "
   "fab Hywel i hebrwng yr archddiacon weddill ei daith. Ymhlith y tair mil a gymerodd y groes yn 1188 roedd Maelgwn ap Cadwallon o "
   "Faelienydd, Einion ab Einion Clud o Elfael a Maelgwn mab yr Arglwydd Rhys. Yn 1179 dilynwyd Cadwallon gan ei fab Maelgwn; fe’i "
   "lladdwyd gan ddilynwyr Roger Mortimer wrth ddychwelyd o bresenoldeb y brenin dan nawdd brenhinol, a thrin y goron hynny’n llawer mwy "
   "difrifol na chynnen leol. Yn 1195 ymosododd Roger Mortimer ar Faelienydd ac ailgodi Cymaron, a gollodd i feibion Cadwallon, Maelgwn a "
   "Hywel, ran helaeth o’u hetifeddiaeth; bu farw Maelgwn yn 1197. Ar 1 Awst 1176 adferwyd mynaich Cwm Hir i’w cartref ar afon Clywedog, "
   "gwaith Cadwallon ap Madog yn ôl pob tebyg, ‘ar y pryd yn dywysog Ceri a Maelienydd’, gyda pheth help gan Einion Clud o Elfael.",
   _L2)
_s("cb27-brut-cadwallon", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, pp. 227 and 231 (the years 1175, 1177 and 1179 in the chronicle’s reckoning)", *_BRUT,
   "1175: by the advice of the king the Lord Rhys took with him all the princes of the South who had been in opposition to the king, "
   "‘that is to say, Cadwallon, son of Madog, of Maelienydd, his cousin; and Einon Clud of Elvael, his son in law’, and others. 1179: "
   "‘And then Cadwallon was killed.’ 1177: ‘Einon Clud was slain … And then the lord Rhys erected the castle of Rhaiadr Gwy.’",
   "1175: ar gyngor y brenin aeth yr Arglwydd Rhys â holl dywysogion y De a fu’n erbyn y brenin gydag ef, ‘sef Cadwallon ap Madog o "
   "Faelienydd, ei gefnder; ac Einion Clud o Elfael, ei fab yng nghyfraith’, ac eraill. 1179: ‘Ac yna y lladdwyd Cadwallon.’ 1177: ‘lladdwyd Einion Clud … Ac yna y cododd yr Arglwydd Rhys gastell Rhaeadr Gwy.’",
   _BT)

# ---------- Castle Nimble ----------
_s("cb27-cadw-nimble", "Cadw, Castle Nimble", "Cadw, Castle Nimble", "Castle Nimble (scheduled monument RD046, record 742)", *_CADW,
   "A motte and bailey in the community of Old Radnor, on level ground on the bank of a small stream; the motte is about 25 m across and "
   "1.6 m high, with a summit about 17 m by 16 m, ditched on the north, west and south, with a counterscarp bank 0.8 m high on the west "
   "and south; to its east a sub-rectangular bailey about 30 m east–west by 20 m inside, defended on the east and south by a bank 0.9 m "
   "above a ditch 0.6 m deep, and on the north by a ditch with an outer bank; well preserved and of national importance.",
   "Mwnt a beili yng nghymuned Pencraig, ar dir gwastad ar lan nant fach; mae’r mwnt tua 25 m ar draws ac 1.6 m o uchder, gyda chopa tua "
   "17 m wrth 16 m, â ffos ar y gogledd, y gorllewin a’r de, a chlawdd allanol 0.8 m o uchder ar y gorllewin a’r de; i’w ddwyrain mae "
   "beili petryal ei siâp tua 30 m o’r dwyrain i’r gorllewin a 20 m o’r tu mewn, wedi’i amddiffyn ar y dwyrain a’r de gan glawdd 0.9 m "
   "uwchlaw ffos 0.6 m o ddyfnder, ac ar y gogledd gan ffos a chlawdd allanol; wedi’i gadw’n dda ac o bwys cenedlaethol.",
   _SAM + "742")
_s("cb27-gh-nimble", "Gatehouse, Castle Nimble", "Gatehouse, Castle Nimble", "Castle Nimble, Old Radnor (The Gatehouse Record, no. 851)", *_GHB,
   "Coflein: a rather oval ditched motte, 26 m to 20 m across and 1.6 m high, with a summit about 16 m by 12 m, west of a banked and "
   "ditched bailey about 30 m by 20 m; a further enclosure on the south, about 68 m by 20 m, partly defined by a 38 m stretch of bank and "
   "ditch and elsewhere by scarps terraced into the natural edge of the floodplain, possibly a pond or pool; several mottes in the Walton "
   "basin go with water features; one conifer survives from the planting on the motte shown on the Ordnance Survey map of 1889. Paul "
   "Remfry wrote that there is no evidence that it was a forerunner of New Radnor, and that the motte is a collapsed stone tower. "
   "Gatehouse’s comment: it lies in the heart of an area of good arable land, rare in this part of mid Wales, and may have been the "
   "farmstead of a tenant who owed military service; some earthworks may be for managing water.",
   "Coflein: mwnt go hirgrwn â ffos, 26 m i 20 m ar draws ac 1.6 m o uchder, gyda chopa tua 16 m wrth 12 m, i’r gorllewin o feili â "
   "chlawdd a ffos tua 30 m wrth 20 m; lloc arall ar y de, tua 68 m wrth 20 m, wedi’i ffurfio’n rhannol gan 38 m o glawdd a ffos ac mewn "
   "mannau eraill gan lethrau wedi’u terasu i ymyl naturiol y gorlifdir, pwll efallai; mae sawl mwnt ym masn Walton yn mynd gyda "
   "nodweddion dŵr; mae un conwydden yn aros o’r plannu ar y mwnt a ddangosir ar fap yr Arolwg Ordnans yn 1889. Ysgrifennodd Paul Remfry "
   "nad oes tystiolaeth mai rhagflaenydd Maesyfed Newydd ydoedd, a bod y mwnt yn dŵr carreg a syrthiodd. Sylw Gatehouse: mae yng nghanol "
   "ardal o dir âr da, prin yn y rhan hon o ganolbarth Cymru, a gall fod yn fferm tenant a oedd yn ddyledus am wasanaeth milwrol; gall "
   "rhai gwrthgloddiau fod ar gyfer rheoli dŵr.",
   _GH + "851.html")
_s("cb27-williams-tumuli", "Williams, History of Radnorshire", "Williams, History of Radnorshire", "History of Radnorshire, pp. 138–140: Old Radnor", *_WIL,
   "The parish is called in Welsh Maesyfed Hen or Pen-y-craig, ‘descriptive of the situation of its church and palace … on the summit "
   "of a high rock’; seven manors, among them ‘Evenjobb, and Burlingjobb, of which the Earl of Oxford is the lord’; the four upright "
   "stones at Hindwell; ‘On the road leading from New Radnor to Walton are three tumuli, tommenau, or barrows, placed triangularly; one "
   "of them is of a considerable magnitude’; south of the churchyard a circular piece of ground in a deep moat was the base of the keep "
   "of a castle or palace, where foundations of buildings have often been dug up.",
   "Gelwir y plwyf yn Gymraeg yn Faesyfed Hen neu’n Ben-y-graig, ‘yn disgrifio safle ei eglwys a’i balas … ar gopa craig uchel’; saith "
   "maenor, yn eu plith ‘Evenjobb a Burlingjobb, ac Iarll Rhydychen yn arglwydd arnynt’; y pedair carreg unionsyth yn Hindwell; ‘Ar y "
   "ffordd o Faesyfed Newydd i Walton mae tair tomen neu grug, wedi’u gosod yn drionglog; mae un ohonynt yn fawr iawn’; i’r de o’r fynwent "
   "roedd darn crwn o dir mewn ffos ddofn yn sail i orthwr castell neu balas, lle cloddiwyd sylfeini adeiladau’n aml.",
   _WR)
_s("cb27-lloyd-radnor1196", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 402–403 and 581: Radnor", *_LLOYD,
   "About 1095 Philip of Briouze is found established at Radnor, ‘no longer debatable border land, but the centre of a Norman lordship’. "
   "In 1196 the Lord Rhys took and burnt Colwyn, ‘the principal fortress of Upper Elfael’; ‘pouring across the heights of Radnor Forest, "
   "his exultant army fell upon the border stronghold of Radnor itself, held by the house of Breos since the days of William Rufus’; "
   "Roger Mortimer of Wigmore and Hugh de Say of Richard’s Castle came to its defence and were utterly defeated; forty of their knights "
   "and a multitude of foot-soldiers fell; the Welsh set fire to the town and went on to force the surrender of Painscastle.",
   "Tua 1095 mae Philip de Briouze wedi ymsefydlu ym Maesyfed, ‘nid tir y ffin yr ymleddid amdano mwyach, ond canol arglwyddiaeth "
   "Normanaidd’. Yn 1196 cipiodd yr Arglwydd Rhys Golwyn a’i losgi, ‘prif gaer Elfael Uwch Mynydd’; ‘gan dywallt dros ucheldir Fforest "
   "Maesyfed, disgynnodd ei fyddin orfoleddus ar gadarnle Maesyfed ei hun, a ddaliwyd gan dylwyth Breos er dyddiau Gwilym Goch’; daeth "
   "Roger Mortimer o Wigmore a Hugh de Say o Richard’s Castle i’w amddiffyn a chawsant eu llwyr orchfygu; syrthiodd deugain o’u "
   "marchogion a thyrfa o wŷr traed; rhoddodd y Cymry’r dref ar dân a mynd ymlaen i orfodi Castell Paen i ildio.",
   _L2)
_s("cb27-brut-1196", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 243 (the year 1196 in the chronicle’s reckoning)", *_BRUT,
   "The Lord Rhys took the castle of Colwyn and burned it, and marched to Maes Hyvaidd (Radnor), which he burned; on the same day Roger "
   "Mortimer and Hugh de Say drew up their cavalry against the Welsh in an adjoining valley, and ‘the magnanimous Rhys … accoutred "
   "himself, like a lion of furious heart, with a mighty hand, and gallantly attacked his enemies, and turned them to flight’; then he "
   "attacked Pain’s castle.",
   "Cipiodd yr Arglwydd Rhys gastell Colwyn a’i losgi, a gorymdeithio i Faes Hyfaidd (Maesyfed), a losgodd; yr un dydd trefnodd Roger "
   "Mortimer a Hugh de Say eu marchogion yn erbyn y Cymry mewn cwm cyfagos, ac ymarfogodd ‘y Rhys mawrfrydig … fel llew â chalon "
   "ffyrnig, â llaw nerthol’, ymosod yn wrol ar ei elynion a’u troi ar ffo; yna ymosododd ar Gastell Paen.",
   _BT)

# ---------- Cilwhybert ----------
_s("cb27-cadw-cilwhybert", "Cadw, Cilwhybert", "Cadw, Cilwhybert", "Cilwhybert Castle Mound (scheduled monument BR127, record 1762)", *_CADW,
   "A motte and ditch of the medieval period (c. 1066–1540) in the community of Glyn Tarell: ‘Modrydd (Old Manor Farm, Cilwhybert) is a moderate-sized motte 33m in "
   "diameter at the base and approximately 4.5m high, with steep sides and a flat summit 11m wide’; its ditch is 6 m wide and 2 m deep "
   "with a counterscarp on the west, and holds water on the north and west; the modern farm buildings to the south probably stand on the "
   "site of the bailey; small excavations in the past showed that the motte is largely made of river boulders.",
   "Mwnt a ffos o’r cyfnod canoloesol (tua 1066–1540) yng nghymuned Glyn Tarell: ‘mae Modrydd (Old Manor Farm, Cilwhybert) yn fwnt canolig 33m ar draws yn ei waelod "
   "a thua 4.5m o uchder, gydag ochrau serth a chopa gwastad 11m o led’; mae ei ffos yn 6 m o led a 2 m o ddyfnder gyda chlawdd allanol "
   "ar y gorllewin, ac yn dal dŵr ar y gogledd a’r gorllewin; mae adeiladau’r fferm fodern i’r de yn sefyll ar safle’r beili yn ôl pob "
   "tebyg; dangosodd cloddiadau bach yn y gorffennol fod y mwnt wedi’i wneud yn bennaf o glogfeini afon.",
   _SAM + "1762")
_s("cb27-gh-cilwhybert", "Gatehouse, Cilwhybert", "Gatehouse, Cilwhybert", "Cilwhybert Motte (The Gatehouse Record, no. 46)", *_GHB,
   "Coflein: a moated mound set on a low spur rising above the Afon Tarell valley floor, a possible adjunct of the manor house thought "
   "to have stood on the site of Cilhybert farm, as shown on the Ordnance Survey map of 1888; the house of Cilhybert is of the "
   "seventeenth century and later; the map of 1904 shows the moat partly filled and ornamental planting on the mound. Gatehouse’s "
   "comment: a fine motte largely made of river boulders; the farm occupies the likely site of a bailey.",
   "Coflein: twmpath â ffos ar esgair isel uwchben llawr dyffryn afon Tarell, atodiad posibl i’r maenordy y credir iddo sefyll ar safle "
   "fferm Cilhybert, fel y dangosir ar fap yr Arolwg Ordnans yn 1888; mae tŷ Cilhybert o’r ail ganrif ar bymtheg ac yn ddiweddarach; "
   "mae map 1904 yn dangos y ffos wedi’i llenwi’n rhannol a phlannu addurnol ar y twmpath. Sylw Gatehouse: mwnt gwych wedi’i wneud yn "
   "bennaf o glogfeini afon; saif y fferm ar safle tebygol beili.",
   _GH + "46.html")
_s("cb27-lewis-llanspyddid", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Llanspythid, or Llanspyddid", *_LEWIS,
   "A parish of the hamlets of Llanspythid, Modrŷdd and Penpont, in the hundred of Devynock, 2 miles west of Brecknock, with 482 "
   "inhabitants; its name was said to come from an ancient hospitium supported by the priory of Malvern, to which Milo Fitz-Walter "
   "granted the manor and advowson; Modrydd had 4774 acres, 3221 of them common; the church of St Cattwg stands near the high road, its "
   "churchyard planted with yews, one of them twenty-seven feet in girth; a stone with a rude cross, said to commemorate Brychan, once "
   "stood in the churchyard; the parish is bounded on the north by the Usk, with bridges at Aberbrân, Abercamlais and Penpont; the village stands on the south bank ‘embosomed in a luxuriant grove of stately trees’, with views over the Vale of Usk; Penpont, Abercamlais and the remains of Aberbrân, ‘the ancient seat of the Williams family’, lie within two miles of each other; the Calvinistic Methodists had a chapel in the hamlet of Modrydd; in 1663 Tobias Williams left a "
   "rent-charge on the lands of Modrŷdd for bread for poor widows; on a hill above Aberbrân are the remains of a small encampment called the Gaer.",
   "Plwyf o bentrefannau Llansbyddyd, Modrydd a Phen-pont, yng nghantref Defynnog, 2 filltir i’r gorllewin o Aberhonddu, gyda 482 o "
   "drigolion; dywedid bod ei enw’n dod o hen hosbis a gynhelid gan briordy Malvern, y rhoddodd Milo Fitz-Walter y faenor a’r eglwys iddo; "
   "roedd gan Fodrydd 4774 erw, 3221 ohonynt yn dir comin; saif eglwys Sant Cadog wrth y briffordd, a’i mynwent yn llawn ywen, un ohonynt "
   "yn saith troedfedd ar hugain o gwmpas; safai carreg â chroes arw arni, y dywedid ei bod yn coffáu Brychan, yn y fynwent gynt; ffin y plwyf ar y gogledd yw afon Wysg, gyda phontydd yn Aberbrân, Abercamlais a Phen-pont; saif y pentref ar y lan ddeheuol ‘yng nghôl llwyn toreithiog o goed urddasol’, gyda golygfeydd dros Ddyffryn Wysg; mae Pen-pont, Abercamlais ac olion Aberbrân, ‘hen gartref teulu Williams’, o fewn dwy filltir i’w gilydd; roedd "
   "gan y Methodistiaid Calfinaidd gapel ym mhentrefan Modrydd; yn 1663 gadawodd Tobias Williams rent ar diroedd Modrydd am fara i "
   "weddwon tlawd; ar fryn uwchben Aberbrân mae olion gwersyll bach o’r enw y Gaer.",
   _BHO + "pp98-111")
_s("cb27-jones-llanspyddid", "Jones, History of Brecknockshire", "Jones, History of Brecknockshire", "History of the County of Brecknock, vol. I, pp. 97–98, 138, 166 and 193", *_TJ,
   "Einion Sais, second son of Rhys ap Hywel, served Edward III at Crécy and Poitiers, married the heiress of Howel lord of Miskin, bought "
   "nearly the whole of the hundred of Devynock ‘from Llywel on the borders of Carmarthenshire to the river Tarell near Brecon’, and "
   "built a castellated mansion in the parish of Llanspyddid, near Bettws or Penpont chapel, called Castell Einion Sais; Hugh Thomas, "
   "writing in 1698, remembered its ruins; it was called from its owner Castell Einion Sais, ‘an appellation by which the Welsh sometimes distinguish not only the English settlers among them, but also their own countrymen, who have been brought up and educated in England’; David Gam was his descendant in the fourth generation and inherited the estate. The county "
   "records show that in 1804 the hamlets of Penpont and Modrydd were detached from Llanspyddyd, and in 1890 the parishes of Llanspyddid, "
   "Modrydd and Glyn were moved to the petty sessional division of Merthyr and Pencelly. Milo Fitzwalter, who died in 1143, gave the "
   "tithes of Llanspyddid to the monks of Malvern, ‘and the church being dedicated to St. Cattwg, a Welsh saint, may indicate a "
   "pre-Norman foundation’.",
   "Gwasanaethodd Einion Sais, ail fab Rhys ap Hywel, Edward III yn Crécy a Poitiers, priododd aeres Hywel arglwydd Meisgyn, prynodd bron "
   "y cyfan o gantref Defynnog ‘o Lywel ar ffin Sir Gaerfyrddin hyd afon Tarell ger Aberhonddu’, a chododd blasty castellog ym mhlwyf "
   "Llansbyddyd, ger capel Betws neu Ben-pont, a elwid yn Gastell Einion Sais; cofiai Hugh Thomas, yn ysgrifennu yn 1698, ei adfeilion; fe’i galwyd ar ôl ei berchennog yn Gastell Einion Sais, ‘enw a roddai’r Cymry weithiau nid yn unig ar y Saeson a ymsefydlai yn eu plith, ond hefyd ar eu cydwladwyr a fagwyd ac a addysgwyd yn Lloegr’; "
   "roedd Dafydd Gam yn ddisgynnydd iddo yn y bedwaredd genhedlaeth ac etifeddodd yr ystad. Dengys cofnodion y sir i bentrefannau "
   "Pen-pont a Modrydd gael eu gwahanu oddi wrth Lansbyddyd yn 1804, ac yn 1890 symudwyd plwyfi Llansbyddyd, Modrydd a Glyn i adran "
   "sesiynau bach Merthyr a Phencelli. Rhoddodd Milo Fitzwalter, a fu farw yn 1143, ddegwm Llansbyddyd i fynaich Malvern, ‘a gall cysegru’r "
   "eglwys i Sant Cadog, sant Cymreig, ddangos sefydliad cyn y Normaniaid’.",
   _TJU)
_s("cb27-lloyd1-brycheiniog", "Lloyd, History of Wales, i", "Lloyd, History of Wales, i", "Vol. I, pp. 271–272: Brycheiniog", *_LLOYD,
   "It was to Brychan, through his son Rhain Dremrudd, that the later kings of Brycheiniog traced their descent; in the seventh century "
   "one Awst seems to have been its ruling prince, and in the age of Alfred the realm was held by Elise ap Tewdwr; Brycheiniog kept its "
   "independence until the tenth century was well advanced; it was divided into three cantrefs, and the names of two, Cantref Selyf and "
   "Cantref Tewdos, suggest a division between three co-heirs.",
   "At Frychan, drwy ei fab Rhain Dremrudd, yr olrheiniai brenhinoedd diweddarach Brycheiniog eu tras; yn y seithfed ganrif ymddengys mai "
   "Awst oedd ei frenin, ac yn oes Alfred roedd y deyrnas yn eiddo i Elise ap Tewdwr; cadwodd Brycheiniog ei hannibyniaeth nes bod y "
   "ddegfed ganrif ymhell ar ei hynt; fe’i rhannwyd yn dri chantref, ac mae enwau dau ohonynt, Cantref Selyf a Chantref Tewdos, yn awgrymu "
   "rhaniad rhwng tri chyd-etifedd.",
   _L1)

# ---------- Cresswell ----------
_s("cb27-cadw-cresswell", "Cadw, Cresswell Castle", "Cadw, Castell Cresswell", "Cresswell Castle 100m W of Cresswell Quay (scheduled monument PE396, record 2716)", *_CADW,
   "Designated 8 November 1978, in the community of Martletwy: a medieval house thought to have been founded in the thirteenth century by "
   "the Augustinian priory of Haverfordwest as a fortified manorial complex, at the highest navigable point of the river Cresswell; the "
   "present buildings date from the sixteenth century on, after the Barlow family of Slebech made it a home with stables, gardens and "
   "fishponds; abandoned in the later seventeenth century; three buildings round a courtyard about 30 m by 20 m, closed by a curtain wall "
   "standing about 5 m high, with small round towers at each corner, mostly to full height, though the south-east tower at the water’s "
   "edge, made into a columbarium or dovecot, has partly fallen; a rectangular hall stands to roof height against the north-east side; "
   "a stone well house outside by the north-west tower; north of the courtyard a garden pleasance in a castellated wall with six aumbries "
   "in its west side and traces of a stew pond; medieval tiles and a silver shilling of 1644 were found in the garden.",
   "Dynodwyd 8 Tachwedd 1978, yng nghymuned Martletwy: tŷ canoloesol y credir iddo gael ei sefydlu yn y drydedd ganrif ar ddeg gan briordy "
   "Awstinaidd Hwlffordd yn glwstwr maenoraidd caerog, ar y man uchaf y gellid hwylio iddo ar afon Cresswell; mae’r adeiladau presennol o’r "
   "unfed ganrif ar bymtheg ymlaen, wedi i deulu Barlow o Slebets ei droi’n gartref gyda stablau, gerddi a phyllau pysgod; fe’i gadawyd yn "
   "niwedd yr ail ganrif ar bymtheg; tri adeilad o gwmpas cwrt tua 30 m wrth 20 m, wedi’i gau gan len-fur tua 5 m o uchder, gyda thyrau "
   "crwn bach ym mhob cornel, y rhan fwyaf i’w llawn uchder, er bod y tŵr de-ddwyreiniol ar fin y dŵr, a wnaed yn golomendy, wedi syrthio’n "
   "rhannol; mae neuadd betryal yn sefyll hyd at y to ar yr ochr ogledd-ddwyreiniol; tŷ ffynnon carreg y tu allan wrth y tŵr "
   "gogledd-orllewinol; i’r gogledd o’r cwrt gardd bleser mewn mur castellog gyda chwe chwpwrdd yn ei ochr orllewinol ac olion pwll "
   "pysgod; cafwyd teils canoloesol a swllt arian o 1644 yn yr ardd.",
   _SAM + "2716")
_s("cb27-rcahmw-cresswell", "RCAHMW, Pembrokeshire", "CBHC, Sir Benfro", "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII: County of Pembroke, pp. 144–145, nos. 384 and 888: Cresswell Castle and Chapel", *_RCP,
   "Visited 6 March 1928: the ruins of a house ‘known locally as “The Palace,” probably because it might have been occupied by Barlow, "
   "bishop of St. Davids (1536–48)’, later bought from the crown by Barlow’s descendants; a rectangle (80 by 40 feet) with a round turret "
   "at each angle, two or three of them rudely vaulted in the style of the towers of the Pembrokeshire thirteenth-century churches, "
   "‘making it probable that the later domestic residence had been an earlier castellated building’; the fourth tower a dove cot; traces "
   "of a fine porch midway in the eastern front, and a short broad walk to the Cresswell river, tideable to this point; beyond the north "
   "wall an almost square garden, where a spring rose into a well and fed a fish-pond; a small chapel 300 yards west, 20 by 10 feet, with "
   "a stone bench along its west wall, its east wall fallen in 1921; it is called Christ’s Well in the crown conveyance to Thomas and Roger "
   "Barlow; in the seventeenth century the Barlows left Cresswell for Lawrenny. A silver shilling of 1644 was found in the garden in 1920 "
   "and is in the museum of the Carmarthenshire Antiquarian Society.",
   "Ymwelwyd 6 Mawrth 1928: adfeilion tŷ ‘a adwaenir yn lleol fel “The Palace,” efallai am y gallai Barlow, esgob Tyddewi (1536–48), fod "
   "wedi byw ynddo’, a brynwyd yn ddiweddarach gan ddisgynyddion Barlow gan y goron; petryal (80 wrth 40 troedfedd) gyda thwred crwn ym "
   "mhob cornel, dau neu dri ohonynt wedi’u cromennu’n arw yn null tyrau eglwysi Sir Benfro’r drydedd ganrif ar ddeg, ‘sy’n gwneud yn "
   "debygol mai adeilad castellog cynharach oedd y tŷ diweddarach’; y pedwerydd tŵr yn golomendy; olion porth gwych hanner ffordd ar hyd "
   "y ffrynt dwyreiniol, a rhodfa fer lydan at afon Cresswell, y daw’r llanw hyd ati; y tu hwnt i’r mur gogleddol gardd bron yn sgwâr, lle "
   "codai ffynnon i bydew a bwydo pwll pysgod; capel bach 300 llath i’r gorllewin, 20 wrth 10 troedfedd, gyda mainc garreg ar hyd ei fur "
   "gorllewinol, a’i fur dwyreiniol wedi syrthio yn 1921; fe’i gelwir yn Christ’s Well yn y trosglwyddiad gan y goron i Thomas a Roger "
   "Barlow; yn yr ail ganrif ar bymtheg gadawodd y Barlowiaid Gresswell am Lawrenni. Cafwyd swllt arian o 1644 yn yr ardd yn 1920 ac mae "
   "yn amgueddfa Cymdeithas Hynafiaethau Sir Gaerfyrddin.",
   _RCPU)
_s("cb27-rcahmw-carew-barlow", "RCAHMW, Pembrokeshire", "CBHC, Sir Benfro", "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII: County of Pembroke, Carew Castle (the evidence of 1633)", *_RCP,
   "In the evidence given at Carew on 24 April in the ninth year of Charles I, ‘William Barlow, of Creswell, esq., aged 65, spoke of the "
   "occupation of the castle and premises by Sir John Carew some fifteen years previously’, and said that when Sir John Carew died the "
   "castle was in decay.",
   "Yn y dystiolaeth a roddwyd yng Nghaeriw ar 24 Ebrill ym nawfed flwyddyn Siarl I, ‘siaradodd William Barlow, o Creswell, ysw., 65 oed, "
   "am Syr John Carew yn byw yn y castell a’r tiroedd rhyw bymtheng mlynedd ynghynt’, a dywedodd fod y castell yn dadfeilio pan fu farw "
   "Syr John Carew.",
   _RCPU)
_s("cb27-fenton-cresswell", "Fenton, Historical Tour", "Fenton, Historical Tour", "A Historical Tour through Pembrokeshire, pp. 246–247, 272–274: Lawrenny and Christ’s Well", *_FEN,
   "Lawrenny stands on a tongue of land between Garron Pill and the Cresswell estuary, the seat of Hugh Barlow, member for the town of "
   "Pembroke; from the front windows the park slopes to the river ‘branching into two estuaries, one going to Cresswell, the other terminating at Carew’, a superb view ‘when the tide is full in, and the setting sun gilds the magnificent ruins of the castle’; below the park is the quay where coal from Mr Barlow’s works ‘at a little distance from Cresswell, whither vessels of small "
   "tonnage can come up’ is shipped, lighters being loaded there for the larger vessels lying at Lawrenny; the small craft come and go "
   "‘from Cresswell, or, as it properly ought to be called, Christ’s Well’; ‘I take boat at Cresswell, where there is a quay for the "
   "shipping of coal’; the colliery is chiefly the property of Mr Barlow and Mr Allen; ‘Here formerly stood a chapel called Christ’s Well "
   "Chapel, and is mentioned in the schedule of the property purchased of the crown by Thomas and Roger Barlow.’",
   "Saif Lawrenni ar dafod o dir rhwng Garron Pill ac aber Cresswell, cartref Hugh Barlow, aelod tref Penfro; o’r ffenestri blaen mae’r parc yn disgyn at yr afon ‘sy’n ymrannu’n ddwy aber, un yn mynd i Gresswell, a’r llall yn darfod yng Nghaeriw’, golygfa wych ‘pan fo’r llanw i mewn yn llawn, a’r haul yn machlud yn euro adfeilion godidog y castell’; islaw’r parc mae’r cei lle "
   "llwythir glo o weithfeydd Mr Barlow ‘ychydig bellter o Gresswell, lle gall llongau bychain ddod i fyny’, a llwythir ysgraffau yno i’r "
   "llongau mwy yn Lawrenni; daw’r cychod bach a mynd ‘o Gresswell, neu, fel y dylid ei alw’n iawn, Christ’s Well’; ‘cymeraf gwch yn "
   "Cresswell, lle mae cei i lwytho glo’; eiddo Mr Barlow a Mr Allen yw’r lofa gan mwyaf; ‘Yma gynt safai capel o’r enw Capel Christ’s "
   "Well, a enwir yn rhestr yr eiddo a brynodd Thomas a Roger Barlow gan y goron.’",
   _FT)
_s("cb27-cadw-cresswellquay", "Cadw, Cresswell Quay", "Cadw, Cei Cresswell", "Cresswell Quay (scheduled monument PE492, record 4014)", *_CADW,
   "The remains of Cresswell Quay, an important part of the eighteenth-century carrying of anthracite coal from the local coalfields; four "
   "quays are still visible round a bend in the river, named from an estate plan of 1755: Bartlet Allen’s Quay, Owen, H Barlow & Powell’s "
   "Quay, Wogan’s Quay and G Barlow’s Quay, the last with a walled culm yard of the first half of the eighteenth century and an office; "
   "shallow-draught barges took the coal downstream to larger ports such as Milford Haven; shipping probably ended before 1835, the "
   "decline having begun by 1818; the survival of these features is thought to be unique.",
   "Olion Cei Cresswell, rhan bwysig o gludo glo carreg o’r meysydd glo lleol yn y ddeunawfed ganrif; mae pedwar cei i’w gweld o hyd o "
   "gwmpas tro yn yr afon, a enwyd o gynllun ystad 1755: Cei Bartlet Allen, Cei Owen, H Barlow a Powell, Cei Wogan a Chei G Barlow, yr "
   "olaf gydag iard gwlm â mur o hanner cyntaf y ddeunawfed ganrif a swyddfa; âi ysgraffau bas â’r glo i lawr yr afon i borthladdoedd mwy "
   "fel Aberdaugleddau; daeth y llongau i ben cyn 1835 yn ôl pob tebyg, wedi i’r dirywiad ddechrau erbyn 1818; credir bod y nodweddion hyn "
   "yn unigryw.",
   _SAM + "4014")
_s("cb27-lewis-lawrenny", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Lawrenny", *_LEWIS,
   "Lawrenny probably took its name from Llan-yr-ynys, ‘the church on the island’, the church standing on a neck of land almost surrounded "
   "by water; Lawrenny Hall, ‘now a ruin’, was the seat of the late Hugh Barlow, who represented Pembroke in eight successive parliaments, "
   "between Milford Haven and a wide creek running north-east towards Cresswell Quay; oysters were dredged in winter and carried to the "
   "London market in boats from Chatham and Rochester; the church of St Caradoc holds the Barlow monument.",
   "Cymerodd Lawrenni ei enw o Lan-yr-ynys yn ôl pob tebyg, ‘yr eglwys ar yr ynys’, a’r eglwys yn sefyll ar wddf o dir bron wedi’i amgylchu "
   "gan ddŵr; roedd Lawrenny Hall, ‘yn adfail bellach’, yn gartref i’r diweddar Hugh Barlow, a gynrychiolodd Benfro mewn wyth senedd o’r "
   "bron, rhwng Aberdaugleddau a chilfach lydan yn rhedeg i’r gogledd-ddwyrain tua Chei Cresswell; carthid wystrys yn y gaeaf a’u cludo i "
   "farchnad Llundain mewn cychod o Chatham a Rochester; yn eglwys Sant Caradog mae cofeb y Barlowiaid.",
   _BHO + "pp459-473")
_s("cb27-gh-cresswell", "Gatehouse, Cresswell", "Gatehouse, Cresswell", "Cresswell Castle Mansion (The Gatehouse Record, no. 944)", *_GHB,
   "The Dyfed Archaeological Trust record (1999, from Cadw 1989): a ruined complex of three buildings round a rectangular courtyard, "
   "walled, with a small round tower at each corner; its origins seem medieval, though much was altered in the sixteenth and seventeenth "
   "centuries, and by the end of the seventeenth century it was no longer lived in. Coflein: a walled enclosure about 30 m by 20 m with "
   "round turrets at the angles and a roofless gabled building about 15 m by 7 m attached on the north-east. Gatehouse’s comment: the later "
   "house was clearly domestic, but the earlier house seems likely to have had some martial features.",
   "Cofnod Ymddiriedolaeth Archaeolegol Dyfed (1999, o Cadw 1989): clwstwr adfeiliedig o dri adeilad o gwmpas cwrt petryal, â mur, gyda "
   "thŵr crwn bach ym mhob cornel; ymddengys ei wreiddiau’n ganoloesol, er i lawer gael ei newid yn yr unfed ganrif ar bymtheg a’r ail ganrif "
   "ar bymtheg, ac erbyn diwedd yr ail ganrif ar bymtheg nid oedd neb yn byw ynddo. Coflein: lloc â mur tua 30 m wrth 20 m gyda thyredau "
   "crwn ar y corneli ac adeilad talcennog heb do tua 15 m wrth 7 m ar yr ochr ogledd-ddwyreiniol. Sylw Gatehouse: roedd y tŷ diweddarach "
   "yn amlwg yn gartref, ond mae’n debygol fod gan y tŷ cynharach rai nodweddion milwrol.",
   _GH + "944.html")

# ---------- Cymer ----------
_s("cb27-cadw-cymer", "Cadw, Cymmer Castle", "Cadw, Castell Cymer", "Cymmer Castle (scheduled monument ME150, record 533)", *_CADW,
   "Designated 26 September 1994, in the community of Llanelltyd: it ‘stands on a prominent hilltop overlooking the valley leading down to "
   "the Mawddach estuary’ and is ‘of considerable importance as the earliest surviving example of a castle mound constructed by a Welsh "
   "Lord. The Brut y Tywysogion records that it was built by Uchdryd ab Edwin in 1116’; the centre of the mound is disturbed by a later "
   "folly or gazebo; the steep-sided mound is about 40 m across and 5–8 m high, with a flat top about 14 m across; on the east a gentler "
   "ramp, probably made for the folly; the folly, probably tied to the Nannau estate, is a ruined rectangular stone tower about 6.5 m by "
   "7.5 m with three floors: a cellar sunk partly into the mound, a main floor with a corner fireplace, and an attic.",
   "Dynodwyd 26 Medi 1994, yng nghymuned Llanelltyd: ‘saif ar ben bryn amlwg yn edrych dros y dyffryn sy’n arwain i lawr at aber y "
   "Fawddach’ ac mae ‘o bwys mawr fel yr enghraifft gynharaf sydd wedi goroesi o fwnt castell a godwyd gan arglwydd Cymreig. Mae Brut y "
   "Tywysogion yn cofnodi mai Uchdryd ab Edwin a’i cododd yn 1116’; tarfwyd ar ganol y twmpath gan ffoli neu gasebo diweddarach; mae’r "
   "twmpath serth tua 40 m ar draws a 5–8 m o uchder, gyda phen gwastad tua 14 m ar draws; ar y dwyrain mae llethr esmwythach, a wnaed i’r "
   "ffoli yn ôl pob tebyg; mae’r ffoli, a berthynai i ystad Nannau yn ôl pob tebyg, yn dŵr carreg petryal adfeiliedig tua 6.5 m wrth 7.5 m "
   "gyda thri llawr: seler wedi’i suddo’n rhannol i’r twmpath, prif lawr gyda lle tân mewn cornel, a llofft.",
   _SAM + "533")
_s("cb27-cadw-lb-cymer", "Cadw, Cymmer Castle", "Cadw, Castell Cymer", "Cymmer Castle (listed building 4742, Grade II)", *_CADW,
   "Listed 17 June 1966: on a hill north of Dolgellau with commanding views towards Cadair Idris and the Mawddach estuary, reached across "
   "fields from a lane running east from Llanelltyd bridge towards Llanfachreth; ‘The probable site of Cymer castle, which was built in "
   "1116 by Uchdryd ap Edwin; this is the first recorded mention of a Welsh castle which has survived to the present day’; the building "
   "stands on a 4.5 m high motte with a summit 13 m across; it may have begun as a hunting lodge or observation platform for the later "
   "abbots of Cymer, in whose former deer park it stands; ‘apparently used in the C18 as a clandestine gaming house, it has long been "
   "ruinous’; a rubble-built gabled tower of one and a half storeys over a raised basement, with a squat chimney on the north gable, a "
   "small angled fireplace and decayed oak lintels; ‘perhaps originally an early C16 lodge associated with Cymer abbey’.",
   "Rhestrwyd 17 Mehefin 1966: ar fryn i’r gogledd o Ddolgellau gyda golygfeydd eang tua Chadair Idris ac aber y Fawddach, a gyrhaeddir ar "
   "draws caeau o lôn yn rhedeg i’r dwyrain o bont Llanelltyd tua Llanfachreth; ‘Safle tebygol castell Cymer, a godwyd yn 1116 gan Uchdryd "
   "ab Edwin; dyma’r sôn cyntaf a gofnodwyd am gastell Cymreig sydd wedi goroesi hyd heddiw’; saif yr adeilad ar fwnt 4.5 m o uchder "
   "gyda chopa 13 m ar draws; efallai iddo ddechrau’n borthdy hela neu’n llwyfan gwylio i abadau diweddarach Cymer, y saif yn eu hen barc "
   "ceirw; ‘defnyddid ef yn ôl pob golwg yn y ddeunawfed ganrif yn dŷ gamblo dirgel, ac mae’n adfail ers tro’; tŵr talcennog o rwbel o lawr "
   "a hanner dros islawr uchel, gyda simnai fer ar y talcen gogleddol, lle tân bach ar ongl a linteri derw pydredig; ‘efallai’n wreiddiol "
   "yn borthdy o ddechrau’r unfed ganrif ar bymtheg yn perthyn i abaty Cymer’.",
   _LB + "4742")
_s("cb27-brut-cymer", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 141 (the year 1113 in the chronicle’s reckoning)", *_BRUT,
   "Einon son of Cadwgan ap Bleddyn and Gruffudd son of Maredudd ap Bleddyn joined to attack the castle of Uchtryd son of Edwin, ‘who was "
   "cousin to king Bleddyn’: Iweryd, the mother of Owain and Uchtryd, the sons of Edwin, and Bleddyn ap Cynfyn were sister and brother by "
   "the same father. ‘And the castle, of which we have spoken, was at Cymmer in Meirionydd; for Cadwgan, son of Bleddyn, had given "
   "Meirionydd and Cyveiliog to Uchtryd, son of Edwin, under an agreement that he should be faithful to him and to his sons’; after the "
   "death of Owain he made the castle; the others attacked it and burned it, and when some of the garrison had fled and some had come to "
   "them in peace, they divided Meirionnydd, Cyfeiliog and Penllyn: Cyfeiliog, with Mawddwy and half of Penllyn, to Gruffudd ap Maredudd; "
   "Meirionnydd and the other half of Penllyn to the sons of Cadwgan.",
   "Ymunodd Einion fab Cadwgan ap Bleddyn a Gruffudd fab Maredudd ap Bleddyn i ymosod ar gastell Uchdryd fab Edwin, ‘a oedd yn gefnder i’r "
   "brenin Bleddyn’: roedd Iweryd, mam Owain ac Uchdryd, meibion Edwin, a Bleddyn ap Cynfyn yn chwaer a brawd o’r un tad. ‘A’r castell y "
   "soniasom amdano oedd yng Nghymer ym Meirionnydd; canys rhoesai Cadwgan ap Bleddyn Feirionnydd a Chyfeiliog i Uchdryd ab Edwin dan "
   "amod iddo fod yn ffyddlon iddo ef ac i’w feibion’; wedi marw Owain y gwnaeth y castell; ymosododd y lleill arno a’i losgi, a phan "
   "ffodd rhai o’r gwarchodlu a phan ddaeth eraill atynt mewn heddwch, rhanasant Feirionnydd, Cyfeiliog a Phenllyn: Cyfeiliog, gyda Mawddwy "
   "a hanner Penllyn, i Ruffudd ap Maredudd; Meirionnydd a’r hanner arall o Benllyn i feibion Cadwgan.",
   _BT)
_s("cb27-lloyd-cymer", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 466–467 and 602: Meirionnydd and Cymer", *_LLOYD,
   "Meirionydd, given by Cadwgan ap Bleddyn to Uchtryd ab Edwin to be held as a vassal state of Powys; on the death of Owain ap Cadwgan in "
   "1116 Uchtryd resolved to be free and began to build at Cymer, ‘the “confluence” of the Wnion and the Mawddach’, a castle to guarantee "
   "his independence; Einion ap Cadwgan and Gruffudd ap Maredudd destroyed it, and Uchtryd lived on, a landless man, with his nephews in "
   "Dyffryn Clwyd; Meirionnydd was governed by Einion for seven years, and on his death in 1123 Cadwallon and Owain, the sons of Gruffudd "
   "ap Cynan, invaded the cantref in the interests of Gwynedd. Robert Vaughan wrote: ‘Upon a little bank near the monastery, called Y "
   "Pentre, once stood Castell Cymmer’; a tumulus marks the spot. In 1198 or 1199 Cwm Hir sent out a colony to Meirionnydd, where land "
   "was given, probably by Maredudd ap Cynan, ‘at that “cymer” or confluence of the Mawddach and the Wnion where once had stood the castle "
   "of Uchtryd ab Edwin’; Maredudd and his brother Gruffudd gave the abbey of Cymer ‘many a grassy vale between Trawsfynydd and Machynlleth’.",
   "Rhoesai Cadwgan ap Bleddyn Feirionnydd i Uchdryd ab Edwin i’w dal yn wladwriaeth ddeiliadol i Bowys; pan fu farw Owain ap Cadwgan yn "
   "1116 penderfynodd Uchdryd fod yn rhydd a dechrau codi yng Nghymer, ‘“cymer” Wnion a Mawddach’, gastell i sicrhau ei annibyniaeth; "
   "dinistriodd Einion ap Cadwgan a Gruffudd ap Maredudd ef, a bu Uchdryd fyw, heb dir, gyda’i neiaint yn Nyffryn Clwyd; llywodraethodd "
   "Einion Feirionnydd am saith mlynedd, a phan fu farw yn 1123 goresgynnodd Cadwallon ac Owain, meibion Gruffudd ap Cynan, y cantref er "
   "budd Gwynedd. Ysgrifennodd Robert Vaughan: ‘Ar dwmpath bach ger y fynachlog, a elwir Y Pentre, y safai Castell Cymer gynt’; mae tomen "
   "yn nodi’r fan. Yn 1198 neu 1199 anfonodd Cwm Hir wladfa i Feirionnydd, lle rhoddwyd tir, gan Faredudd ap Cynan yn ôl pob tebyg, ‘yn y "
   "“cymer” hwnnw o Fawddach a Wnion lle safai castell Uchdryd ab Edwin gynt’; rhoddodd Maredudd a’i frawd Gruffudd ‘lawer cwm glaswelltog "
   "rhwng Trawsfynydd a Machynlleth’ i abaty Cymer.",
   _L2)
_s("cb27-rcahmw-cymer", "RCAHMW, Merioneth", "CBHC, Meirionnydd", "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VI: County of Merioneth, p. 96, nos. 276–277: Cymmer Castle and Abbey", *_RCM,
   "Visited 20 September 1913: ‘a flat-topped mound about 15 feet in average height, and a summit diameter of 43 feet’, with a building "
   "of castellated style on top, erected probably in the eighteenth century as a summer house, now a neglected ruin; no sign of a bailey "
   "or a moat; ‘probably the site of the castle of Cymmer’; it stands in the township of Pentre, ‘of which it, doubtless, was the caput’. "
   "Cymer Abbey, the only monastic house in the county, was founded in 1199 and peopled by Cistercian monks from the Radnorshire abbey of Cwmhir.",
   "Ymwelwyd 20 Medi 1913: ‘twmpath pen-gwastad tua 15 troedfedd o uchder ar gyfartaledd, a chopa 43 troedfedd ar draws’, gydag adeilad "
   "ar ddull castell ar ei ben, a godwyd yn y ddeunawfed ganrif yn dŷ haf yn ôl pob tebyg, ac sydd bellach yn adfail esgeulus; dim golwg o "
   "feili na ffos; ‘safle castell Cymer yn ôl pob tebyg’; saif yn nhrefgordd Pentre, ‘y bu’n ddiau yn ben arni’. Sefydlwyd Abaty Cymer, "
   "yr unig dŷ mynachaidd yn y sir, yn 1199 a’i boblogi gan fynaich Sistersaidd o abaty Cwm Hir ym Maesyfed.",
   _RCMU)
_s("cb27-lewis-llanelltyd", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Llanelltyd", *_LEWIS,
   "Llanelltyd, 2 miles north-west of Dolgellau on the road to Barmouth, on the eastern bank of the Mawddach near its meeting with the "
   "Wnion, with 504 inhabitants; ‘the venerable remains of Cymmer Abbey, nearly opposite to the church, on the other side of the river, "
   "form an interesting feature in the village’; the seats of Hengwrt and Dôl-uwch-Eogrŷd, the latter built by one of the Nanney family of "
   "Nannau; the Mawddach was navigable for vessels of up to twenty tons as far as Maesygarnedd, and the tide flowed sometimes up to the "
   "bridge of Llanelltyd; the church of St Illtyd holds a monument to Sir Robert Howel Vaughan of Hengwrt and Nannau.",
   "Llanelltyd, 2 filltir i’r gogledd-orllewin o Ddolgellau ar y ffordd i’r Bermo, ar lan ddwyreiniol y Fawddach ger ei chymer â’r Wnion, "
   "gyda 504 o drigolion; ‘mae olion hybarch Abaty Cymer, bron gyferbyn â’r eglwys, yr ochr arall i’r afon, yn nodwedd ddiddorol yn y "
   "pentref’; plastai Hengwrt a Dôl-uwch-Eogryd, yr olaf wedi’i godi gan un o deulu Nannau; gellid hwylio llongau hyd at ugain tunnell ar y "
   "Fawddach cyn belled â Maesygarnedd, a deuai’r llanw weithiau hyd at bont Llanelltyd; yn eglwys Sant Illtud mae cofeb i Syr Robert Howel "
   "Vaughan o Hengwrt a Nannau.",
   _BHO + "pp1-14")
_s("cb27-gh-cymer", "Gatehouse, Cymmer Castle", "Gatehouse, Castell Cymer", "Cymmer Castle, Llanelltyd (The Gatehouse Record, no. 513)", *_GHB,
   "Coflein (2007): a roughly D-shaped mound topped by a ruined building, identified with the castle built by Uchdryd ap "
   "Edwin in 1116 and destroyed in the same year; it lies within the former deer park of the abbots of Cymer, and the building has been "
   "taken for an early sixteenth-century prospect tower or an eighteenth-century gazebo of the Hengwrt estate; the mound is based on a "
   "natural outcrop, about 46 m by 40 m, rising 5.2 m on the west but only 0.9 m on the east. "
   "The Gwynedd Archaeological Trust record follows the Royal Commission: ‘probably the site of the castle of "
   "Cymmer’, in the township of Pentre, of which it doubtless was the caput.",
   "Coflein (2007): twmpath siâp D yn fras gydag adeilad adfeiliedig ar ei ben, a gysylltir â’r castell a gododd Uchdryd "
   "ab Edwin yn 1116 ac a ddinistriwyd yr un flwyddyn; mae yn hen barc ceirw abadau Cymer, a thybiwyd mai tŵr gwylio o ddechrau’r unfed "
   "ganrif ar bymtheg neu gasebo o’r ddeunawfed ganrif yn perthyn i ystad Hengwrt yw’r adeilad; mae’r twmpath ar sail craig naturiol, tua "
   "46 m wrth 40 m, yn codi 5.2 m ar y gorllewin ond dim ond 0.9 m ar y dwyrain. "
   "Mae cofnod Ymddiriedolaeth Archaeolegol Gwynedd yn dilyn y Comisiwn Brenhinol: ‘safle castell Cymer yn ôl pob "
   "tebyg’, yn nhrefgordd Pentre, y bu’n ddiau yn ben arni.",
   _GH + "513.html")

# ---------- Dale ----------
_s("cb27-cadw-lb-dale", "Cadw, Dale Castle", "Cadw, Castell Dale", "Dale Castle (listed building 11990, Grade II)", *_CADW,
   "On rising ground west of the village, facing south: a medieval castle site, whose small remains are listed separately; a large square "
   "house was built to the north-east in the seventeenth or earlier eighteenth century; Dale was owned by the Walter family from about "
   "1500 until sold in 1669 to David Paynter of Broomhill, passed in 1705 to his son-in-law William Allen of Gelliswick, and in 1767 to "
   "John Lloyd of Mabws, Cardiganshire, whose descendants, the Lloyd-Philipps family, have held it since; about 1910 Rhodri Lloyd-Philipps "
   "remodelled the house, apparently to his own designs; a view by John Fenton of about 1810 shows a square battlemented block with small "
   "corner domes.",
   "Ar dir yn codi i’r gorllewin o’r pentref, yn wynebu’r de: safle castell canoloesol, a rhestrwyd ei olion bach ar wahân; codwyd tŷ "
   "sgwâr mawr i’r gogledd-ddwyrain yn yr ail ganrif ar bymtheg neu ddechrau’r ddeunawfed; roedd Dale yn eiddo i deulu Walter o tua 1500 "
   "nes ei werthu yn 1669 i David Paynter o Broomhill, aeth yn 1705 i’w fab yng nghyfraith William Allen o Gelliswick, ac yn 1767 i John "
   "Lloyd o Fabws, Ceredigion, a’i ddisgynyddion, teulu Lloyd-Philipps, sydd wedi’i ddal byth ers hynny; tua 1910 ailwampiodd Rhodri "
   "Lloyd-Philipps y tŷ, i’w gynlluniau ei hun yn ôl pob golwg; mae llun gan John Fenton tua 1810 yn dangos bloc sgwâr â bylchfuriau a "
   "chromennau bach ar y corneli.",
   _LB + "11990")
_s("cb27-cadw-lb-daleold", "Cadw, Dale Castle", "Cadw, Castell Dale", "Remains of old castle at Dale Castle and forecourt walls (listed building 19128, Grade II)", *_CADW,
   "Listed 10 December 1997: the remains of a medieval castle or tower house just south-west of the present house; ‘The castle belonged "
   "to the de Vale family from c1131 to about 1300 and then to ancestors of the Tudor dynasty’; it appears in a view of about 1810 as a "
   "small rectangular battlemented tower, in 1857 with a hipped-roofed range added to the west, and in the 1880s still complete; about "
   "1910, when the main house was remodelled for Rhodri Lloyd-Philipps, the old castle seems to have been reduced in height and unroofed, "
   "its back walls taken away, the rest becoming part of the forecourt walls; it keeps a complete basement and part of its ground floor; "
   "the basement has a large plastered curved stone vault and three recesses in the south wall; battlements of about 1910.",
   "Rhestrwyd 10 Rhagfyr 1997: olion castell canoloesol neu dŵr-dŷ ychydig i’r de-orllewin o’r tŷ presennol; ‘Roedd y castell yn eiddo i "
   "deulu de Vale o tua 1131 hyd tua 1300 ac yna i hynafiaid llinach y Tuduriaid’; mae’n ymddangos mewn llun tua 1810 fel tŵr petryal bach "
   "â bylchfuriau, yn 1857 gyda rhes â tho talcen-clun wedi’i hychwanegu i’r gorllewin, ac yn yr 1880au yn gyfan o hyd; tua 1910, pan "
   "ailwampiwyd y prif dŷ i Rhodri Lloyd-Philipps, ymddengys i’r hen gastell gael ei ostwng a cholli ei do, a thynnu ei furiau cefn, a’r "
   "gweddill yn rhan o furiau’r blaengwrt; mae’n cadw islawr cyfan a rhan o’i lawr daear; mae gan yr islawr gromen garreg grom fawr wedi’i "
   "phlastro a thair cilfach yn y mur deheuol; bylchfuriau tua 1910.",
   _LB + "19128")
_s("cb27-rcahmw-dale", "RCAHMW, Pembrokeshire", "CBHC, Sir Benfro", "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII: County of Pembroke, pp. 86–87, nos. 210–211: Dale", *_RCP,
   "Visited 21 September 1920: ‘The present castle of Dale consists of a north and south wing, with a connecting passage, but the only "
   "ancient portion is the south wing … The lower storey has a plain vault.’ Note: ‘The name of this place appears originally to have been "
   "Vale, not Dale. There was a knightly family called Vale in medieval Pembrokeshire, and in 1293 Robert de Vale received a grant of a "
   "weekly market and annual fair at his manor of Vale’; an earlier member of the family, Robert fitz Richard de Valle, one of Strongbow’s "
   "retinue, founded a nunnery at Timolin, County Kildare, about 1200; the Vales seem to have been followed at Dale by the Walters of Roch "
   "and Rosemarket, of whom Lucy Walter, mother of the Duke of Monmouth, was one; her portrait at Dale passed with the house to the Paynters, "
   "who took it to Portclew near Lamphey. Great Castle Head, close by, is a promontory fort of two ramparts and three ditches, where flints were found.",
   "Ymwelwyd 21 Medi 1920: ‘Mae castell presennol Dale yn adain ogleddol ac adain ddeheuol, gyda thramwyfa rhyngddynt, ond yr unig ran hynafol "
   "yw’r adain ddeheuol … Mae cromen blaen dros y llawr isaf.’ Nodyn: ‘Ymddengys mai Vale, nid Dale, oedd enw’r lle hwn yn wreiddiol. Roedd "
   "teulu marchogol o’r enw Vale yn Sir Benfro’r Oesoedd Canol, ac yn 1293 cafodd Robert de Vale hawl i farchnad wythnosol a ffair flynyddol "
   "yn ei faenor yn Vale’; sefydlodd aelod cynharach o’r teulu, Robert fitz Richard de Valle, un o osgordd Strongbow, leiandy yn Timolin, "
   "Swydd Kildare, tua 1200; ymddengys i deulu Walter o’r Garn a Rhosmarch ddilyn y Valeiaid yn Dale, a Lucy Walter, mam Dug Mynwy, yn un "
   "ohonynt; aeth ei phortread yn Dale gyda’r tŷ i’r Paynteriaid, a’i cludodd i Portclew ger Llandyfái. Caer bentir o ddau ragfur a thair "
   "ffos yw Great Castle Head gerllaw, lle cafwyd callestr.",
   _RCPU)
_s("cb27-fenton-dale", "Fenton, Historical Tour", "Fenton, Historical Tour", "A Historical Tour through Pembrokeshire, pp. 163–166, 171–172 and 400–401: Dale", *_FEN,
   "‘Stop at Dale, where what is called the Castle, though now retaining nothing or very little of a castellated appearance, a handsome "
   "mansion belonging to John Lloyd of Mabus in Cardiganshire, Esq. by marriage with Miss Allen, the heiress of this house, together with "
   "the church, a neat building close to it’; ‘in the time of De Vale, the ancient lord of the place, where he resided in his castle, it "
   "had the title of a borough, had a market and other privileges’; George Owen wrote in 1595 that ‘Dale rode is a goodlye bay and a "
   "faire rode of great receipte, and one of the best rodes and bayes of all Milforde’; near here the Earl of Richmond, afterwards Henry "
   "VII, landed and was joined by Sir Rhys ap Thomas and many of the principal men of the country, who went with him to Bosworth, ‘and to whose assistance and support he chiefly owed the acquisition of the crown of England’; Henry "
   "is said to have built a chapel near where he landed, on the word of George Owen; in a very ancient deed in Fenton’s possession, "
   "‘Robert de Vale, Lord of Dale, where in his castle he resided’, granted lands in Angle to Stephen son of Alexander; Sir William de "
   "Filbatch married Sarah, daughter of Robert de Vale of Dale; at Mullock bridge ‘there is a tradition that the gallant Sir Rhys ap Thomas, in order to fulfil an old prophecy importing that Henry must go to the crown over this illustrious Welshman’s back, condescended to crouch’ under its arch.",
   "‘Arhosaf yn Dale, lle mae’r hyn a elwir y Castell, er nad oes iddo bellach ddim neu fawr ddim o olwg castell, yn blasty hardd sy’n "
   "eiddo i John Lloyd o Fabws yng Ngheredigion, Ysw., drwy briodi Miss Allen, aeres y tŷ hwn, ynghyd â’r eglwys, adeilad taclus gerllaw’; "
   "‘yn amser De Vale, hen arglwydd y lle, a breswyliai yn ei gastell, roedd iddo deitl bwrdeistref, marchnad a breintiau eraill’; ysgrifennodd "
   "George Owen yn 1595 fod ‘Dale rode yn fae da ac yn angorfa deg a helaeth, ac yn un o’r angorfeydd a’r baeau gorau yn holl Aberdaugleddau’; "
   "gerllaw yma glaniodd Iarll Richmond, Harri VII wedyn, ac ymunodd Syr Rhys ap Thomas a llawer o brif wŷr y wlad ag ef, ac aethant gydag "
   "ef i Bosworth, ‘ac i’w cymorth a’u cefnogaeth hwy yn bennaf y bu’n ddyledus am ennill coron Lloegr’; dywedir i Harri godi capel ger y man y glaniodd, ar air George Owen; mewn gweithred hen iawn ym meddiant Fenton, rhoddodd "
   "‘Robert de Vale, Arglwydd Dale, a breswyliai yn ei gastell’, diroedd yn Angle i Stephen fab Alexander; priododd Syr William de Filbatch "
   "Sarah, merch Robert de Vale o Dale; ym mhont Mullock ‘mae traddodiad i’r dewr Syr Rhys ap Thomas, er mwyn cyflawni hen broffwydoliaeth y byddai Harri’n mynd at y goron dros gefn y Cymro enwog hwn, ymostwng i gyrcydu’ dan ei bwa.",
   _FT)

# ---------- Dinerth ----------
_s("cb27-cadw-dinerth", "Cadw, Castell Allt Craig-Arth", "Cadw, Castell Allt Craig Arth", "Castell Allt Craig-Arth (scheduled monument CD092, record 758)", *_CADW,
   "Designated 16 September 1949, in the community of Dyffryn Arth: a motte and bailey castle defended on three sides by steep slopes to "
   "streams and on the east by a double bank and ditch; the inner bank stands about 6.5 m above the ditch and 3.5 m above the inside; the "
   "motte seems partly natural, about 8 m high and oval, about 11 m across at its widest; a second mound to the west; the entrance through "
   "the two banks on the east is straight, at the north end, and there may have been a second entrance at the west; the site is in a wood.",
   "Dynodwyd 16 Medi 1949, yng nghymuned Dyffryn Arth: castell mwnt a beili wedi’i amddiffyn ar dair ochr gan lethrau serth i lawr at "
   "nentydd ac ar y dwyrain gan glawdd a ffos ddwbl; saif y clawdd mewnol tua 6.5 m uwchlaw’r ffos a 3.5 m uwchlaw’r tu mewn; ymddengys y "
   "mwnt yn rhannol naturiol, tua 8 m o uchder ac yn hirgrwn, tua 11 m ar draws ar ei letaf; ail dwmpath i’r gorllewin; mae’r fynedfa "
   "drwy’r ddau glawdd ar y dwyrain yn syth, yn y pen gogleddol, ac efallai bod ail fynedfa yn y gorllewin; mae’r safle mewn coedwig.",
   _SAM + "758")
_s("cb27-gh-dinerth", "Gatehouse, Dinerth", "Gatehouse, Dinerth", "Dinerth Castle, Castell Allt Craig Arth (The Gatehouse Record, no. 153)", *_GHB,
   "Coflein: a complex earthwork castle on a steep-sided narrow promontory above the meeting of the Arth and Erthig streams, about 90 m "
   "east–west by at most 24 m, opening onto a small plain on the east; the entrance crosses a swathe of double ramparts and ditches across "
   "the neck, the inner rampart rising some 7.2 m from its ditch; two steep-sided flat-topped mounds on the north side, the first 7.2 m "
   "high and some 30 m across with a near-rectangular summit about 10 m across, presumably for a tower, the second about 5.4 m high; "
   "ledges or platforms south of the mounds, probably the sites of the buildings of the castle court, including a hall; identified with "
   "a documented castle first recorded (as destroyed) in 1137, whose end is noted in 1207–8. D. J. C. King’s account of 1956, quoted there: ‘a strong "
   "confluence site, a type very common in Cardiganshire’; the Arth valley is ‘exceptionally formidable, with a headlong scarp about 60 ft. "
   "high, almost a cliff’, and the narrow ridge is about 30 yards across on top.",
   "Coflein: castell pridd cymhleth ar bentir cul serth uwchben cymer nentydd Arth ac Erthig, tua 90 m o’r dwyrain i’r gorllewin a 24 m ar "
   "y mwyaf, yn agor ar wastad bach ar y dwyrain; mae’r fynedfa’n croesi llain o ragfuriau a ffosydd dwbl ar draws y gwddf, a’r rhagfur "
   "mewnol yn codi tua 7.2 m o’i ffos; dau dwmpath serth pen-gwastad ar yr ochr ogleddol, y cyntaf 7.2 m o uchder a rhyw 30 m ar draws "
   "gyda chopa bron yn betryal tua 10 m ar draws, i dŵr mae’n debyg, a’r ail tua 5.4 m o uchder; silffoedd neu lwyfannau i’r de o’r "
   "twmpathau, safleoedd adeiladau cwrt y castell yn ôl pob tebyg, gan gynnwys neuadd; fe’i cysylltir â chastell a gofnodwyd gyntaf (wedi’i "
   "ddinistrio) yn 1137, a nodir ei ddiwedd yn 1207–8. Disgrifiad D. J. C. King yn 1956, a ddyfynnir yno: ‘safle cymer cryf, math cyffredin iawn yng "
   "Ngheredigion’; mae dyffryn Arth ‘yn arbennig o arswydus, gyda llethr syth tua 60 troedfedd o uchder, bron yn glogwyn’, a’r grib gul "
   "tua 30 llath ar draws ar ei phen.",
   _GH + "153.html")
_s("cb27-lloyd-dinerth", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 426, 472, 506, 617 and 621: Dineirth", *_LLOYD,
   "In 1110 Gilbert fitz Richard took the whole of the four cantrefs of Ceredigion and built castles to secure them. In 1136 Owain and "
   "Cadwaladr, joined by Hywel ap Maredudd and Madog ab Idnerth, took the castles of Richard de la Mare, of Dineirth, ‘possibly near "
   "Llanbadarn Trefeglwys’, and of Caerwedros. In June 1158 Earl Roger of Hertford garrisoned the castles ‘so lately held by Rhys’ at "
   "Ystrad Meurig, Castell Hywel, Aberdyfi, Dineirth and Llanrhystud. After the death of the Lord Rhys in 1197, Gruffudd ap Rhys won from "
   "his brother Maelgwn all Ceredigion except the castles of Cardigan and Ystrad Meurig, and in 1199 took Cilgerran; ‘Against this Maelgwn "
   "had nothing to set, save a solitary triumph at Dineirth in Ceredigion’. In 1208, when Llywelyn ab Iorwerth took southern Powys, "
   "Maelgwn ‘dismantled the castles of Aberystwyth, Ystrad Meurig, and Dineirth’; Llywelyn occupied the land as far as the Ystwyth, rebuilt "
   "Aberystwyth, and gave the district between the Ystwyth and the Aeron to the sons of Gruffudd ap Rhys.",
   "Yn 1110 cymerodd Gilbert fitz Richard holl bedwar cantref Ceredigion a chodi cestyll i’w diogelu. Yn 1136 cipiodd Owain a Chadwaladr, "
   "gyda Hywel ap Maredudd a Madog ab Idnerth, gestyll Richard de la Mare, Dinerth, ‘ger Llanbadarn Trefeglwys efallai’, a Chaerwedros. Ym "
   "Mehefin 1158 rhoddodd yr Iarll Roger o Hertford wŷr yn y cestyll ‘a ddaliasai Rhys mor ddiweddar’ yn Ystrad Meurig, Castell Hywel, "
   "Aberdyfi, Dinerth a Llanrhystud. Wedi marw’r Arglwydd Rhys yn 1197, enillodd Gruffudd ap Rhys oddi ar ei frawd Maelgwn holl Geredigion "
   "ac eithrio cestyll Aberteifi ac Ystrad Meurig, ac yn 1199 cipiodd Gilgerran; ‘Yn erbyn hyn nid oedd gan Faelgwn ddim, ond un "
   "fuddugoliaeth unig yn Ninerth yng Ngheredigion’. Yn 1208, pan gymerodd Llywelyn ab Iorwerth dde Powys, ‘datgymalodd’ Maelgwn ‘gestyll "
   "Aberystwyth, Ystrad Meurig a Dinerth’; meddiannodd Llywelyn y tir hyd afon Ystwyth, ailgododd Aberystwyth, a rhoi’r wlad rhwng Ystwyth ac "
   "Aeron i feibion Gruffudd ap Rhys.",
   _L2)
_s("cb27-brut-dinerth", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, pp. 159, 191, 255, 260–263 (the years 1136, 1158, 1199, 1203 and 1207 in the chronicle’s reckoning)", *_BRUT,
   "1136: with Hywel ap Maredudd and Madog ab Idnerth, the sons of Gruffudd ap Cynan ‘burned the castle of Rickert de la Mere, and the "
   "castle of Dinerth, and the castle of Caerwedros; and afterwards they returned home’. 1158: Roger, earl of Clare, came to Ystrad Meurig "
   "‘and the day following the calends of June, he stored that castle, the castle of Humfrey, the castle of Aberdovey, the castle of Dineir, "
   "and the castle of Rhystud’. 1199: ‘Maelgwn, son of Rhys, got possession of the castle of Dineirth, which Gruffudd, son of Rhys, had "
   "built’. 1203: ‘At the same time Maelgwn, son of Rhys, completed the castle of Dinerth’ (Welsh: ‘y gorffennodd Maelgwn ap Rys gastell "
   "Dinerth’). 1207: from fear of Llywelyn ab Iorwerth, Maelgwn ‘razed the castle of Ystrad Meurug to the ground, and burned Dineirth and "
   "Aberystwyth. But Llywelyn did not desist from his purpose; for he came to Aberystwyth and repaired it’.",
   "1136: gyda Hywel ap Maredudd a Madog ab Idnerth, ‘llosgasant’ feibion Gruffudd ap Cynan ‘gastell Richard de la Mare, a chastell Dinerth, "
   "a chastell Caerwedros; ac wedi hynny dychwelasant adref’. 1158: daeth Roger, iarll Clare, i Ystrad Meurig ‘a thrannoeth wedi calan "
   "Mehefin cadarnhaodd y castell hwnnw, castell Hwmffre, castell Aberdyfi, castell Dineir a chastell Rhystud’. 1199: ‘goresgynnodd Maelgwn "
   "ap Rhys gastell Dineirth, a adeiladasai Gruffudd ap Rhys’. 1203: ‘Yr un amser y gorffennodd Maelgwn ap Rhys gastell Dinerth’. 1207: o "
   "ofn Llywelyn ab Iorwerth, ‘bwriodd’ Maelgwn ‘gastell Ystrad Meurig i’r llawr, a llosgi Dineirth ac Aberystwyth. Ac nid ymataliodd "
   "Llywelyn; canys daeth i Aberystwyth a’i hatgyweirio’.",
   _BT)
_s("cb27-brut-1163", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 197 (the year 1163 in the chronicle’s reckoning)", *_BRUT,
   "When Rhys, son of Gruffudd, saw that the king fulfilled nothing of what he had promised, ‘he manfully entered the territory of Roger, "
   "earl of Clare’, dismantled and burned the castle of Aber Rheidol and the castle of the son of Gwynion, ‘and reconquered a second time "
   "the whole of Ceredigion’.",
   "Pan welodd Rhys ap Gruffudd nad oedd y brenin yn cyflawni dim o’r hyn a addawsai, ‘aeth yn wrol i diriogaeth Roger, iarll Clare’, "
   "datgymalu a llosgi castell Aberrheidol a chastell mab Gwynion, ‘ac ailoresgyn yr ail waith holl Geredigion’.",
   _BT)
_s("cb27-lewis-arth", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Llanbadarn-Trêveglwys (pp. 478–493) and Llandewy-Aberarth (pp. 511–524)", *_LEWIS,
   "Llanbadarn Trefeglwys lies on the river Arth and on the road from Aberystwyth to Lampeter, 5560 acres, with 1045 inhabitants; it was "
   "one of the prebends of the old collegiate church of Llanddewi Brefi; the church of St Padarn is ‘a very old plain building’. "
   "Llanddewi Aberarth takes its name from its church of St David and from its place at the mouth of the small river Arth, ‘which here "
   "discharges its waters into the bay of Cardigan’; the higher ground commands wide views across the open bay.",
   "Saif Llanbadarn Trefeglwys ar afon Arth ac ar y ffordd o Aberystwyth i Lanbedr Pont Steffan, 5560 erw, gyda 1045 o drigolion; roedd yn "
   "un o brebendau hen eglwys golegol Llanddewi Brefi; mae eglwys Sant Padarn ‘yn adeilad plaen hen iawn’. Cymer Llanddewi Aberarth ei enw "
   "o’i heglwys i Ddewi Sant ac o’i safle wrth aber afon fach Arth, ‘sy’n arllwys ei dyfroedd yma i fae Ceredigion’; mae’r tir uwch yn "
   "rhoi golygfeydd eang dros y bae agored.",
   _BHO + "pp478-493")


# =====================================================================
LONG["crug-eryr-castle"] = dict(
    en=[
        "Crug Eryr is a castle of the Welsh lords of Maelienydd, raised on a high spur in the hills west of New Radnor. Its earthworks stand about 390 metres above the sea and look north-west towards the valley of the Wye.[[cite:cb27-cadw-crugeryr]] It is one of the few mound-and-bailey castles in Wales that are both named in a record of their own day and almost certainly Welsh in origin, and it was named in 1188, when Gerald of Wales came this way with the Archbishop of Canterbury.[[cite:cb27-cadw-crugeryr,cb27-gerald-cruker]]",
        "|| Stands | On a spur about 390 metres up, in the community of New Radnor[[cite:cb27-cadw-crugeryr]]",
        "|| Kind | A castle mound (motte) and a small round bailey[[cite:cb27-cadw-crugeryr,cb27-gh-crugeryr]]",
        "|| Size | Mound about 5 to 6 metres high and about 26 metres across[[cite:cb27-cadw-crugeryr,cb27-gh-crugeryr]]",
        "|| Lords | The princes of Maelienydd: Cadwallon ap Madog and his son Maelgwn[[cite:cb27-gh-crugeryr,cb27-lloyd-maelienydd]]",
        "|| Protected | Scheduled monument RD003[[cite:cb27-cadw-crugeryr]]",
        "## The Mound and Its Bailey",
        "The castle is small and strong. Its bailey, the yard where the lord’s hall and stables stood, is unusually small: a fairly regular circle raised about 3 metres above the ground around it, behind an earthen rampart about a metre high with a shallow ditch outside.[[cite:cb27-cadw-crugeryr]] The mound rises about 5 or 6 metres beside it, ringed by an even shallower ditch that joins the ditch of the bailey.[[cite:cb27-cadw-crugeryr]]",
        "The Royal Commission’s record, Coflein, describes the whole work as a roughly square enclosure about 40 metres across, defined by a bank and ditch and measuring 63 metres by 60 metres overall, with the ditched mound, 26 metres across and 4.5 metres high, set over its north-west corner.[[cite:cb27-gh-crugeryr]] The summit of the mound is flat and about 5 metres across, and the way in crosses the ditch on a causeway.[[cite:cb27-gh-crugeryr]]",
        "The site was dug in 1936 and 1937, and pottery, perhaps of the thirteenth century, came out of the ditch of the mound.[[cite:cb27-gh-crugeryr]] From its spur the castle commands the valley of the Edw, and on a clear day the view runs far over the hills of Radnorshire towards the Wye.[[cite:cb27-gh-crugeryr,cb27-cadw-crugeryr]]",
        "## Maelienydd and Its Princes",
        "Crug Eryr belonged to Maelienydd, the land of the Welsh princes between the Wye and the Severn. Madog ab Idnerth, its lord, died in 1140, and two of his sons, Cadwallon and Einion Clud, lived to rule Maelienydd and Elfael.[[cite:cb27-lloyd-maelienydd]] Cadwallon ap Madog was the first cousin of the Lord Rhys, prince of Deheubarth, and stood beside him among the princes of the South.[[cite:cb27-lloyd-maelienydd,cb27-brut-cadwallon]]",
        "The Lord Rhys guarded this upland frontier too. In 1177, the year Einion Clud of Elfael was slain, Rhys raised his own castle at Rhayader, beside the Wye, to the west of these hills.[[cite:cb27-brut-cadwallon]]",
        "In 1175 the Lord Rhys took the princes of the South with him to the king at Gloucester, and the chronicle names first among them ‘Cadwallon, son of Madog, of Maelienydd, his cousin’.[[cite:cb27-brut-cadwallon]] Gatehouse, the national gazetteer of castles, thinks that Crug Eryr was probably built by this Cadwallon.[[cite:cb27-gh-crugeryr]]",
        "Cadwallon was a generous patron of the Church. When the young Gerald of Wales came into Maelienydd as archdeacon and took up his quarters at Llanbister, ‘the principal church of Maelienydd’, he called on his kinsman Cadwallon for help. Cadwallon came at once, set matters right with the clergy of Llanbister and sent his own son Hywel to guide the archdeacon for the rest of his journey.[[cite:cb27-lloyd-maelienydd]]",
        "On 1 August 1176 the monks of Cwm Hir were brought back to their abbey on the Clywedog. The historian J. E. Lloyd judged that this was probably the work of Cadwallon ap Madog, ‘at this time prince of Ceri and Maelienydd’, with some help from his brother Einion Clud of Elfael.[[cite:cb27-lloyd-maelienydd]] In 1179 Cadwallon was killed by followers of Roger Mortimer as he rode home from the king’s court under a royal safe-conduct, and the crown treated the deed as far more serious than a quarrel of the borders.[[cite:cb27-lloyd-maelienydd,cb27-brut-cadwallon]] His son Maelgwn followed him as lord of Maelienydd.[[cite:cb27-lloyd-maelienydd]]",
        "## Gerald of Wales at Cruker Castle",
        "In the spring of 1188 Baldwin, Archbishop of Canterbury, rode into Wales to preach the crusade, with Gerald of Wales in his company. On Ash Wednesday they came to Radnor, where the Lord Rhys met them, and when the archbishop had preached, Gerald himself ‘arose the first’ and took the cross.[[cite:cb27-gerald-cruker,cb22-lloyd-radnor]]",
        "Next came Peter, bishop of St David’s, and then Einion, son of Einion Clud, prince of Elfael and Cadwallon’s nephew. Einion turned to the Lord Rhys, whose daughter he had married, and said: ‘My father and lord! with your permission I hasten to revenge the injury offered to the great father of all.’[[cite:cb27-gerald-cruker,cb27-lloyd-maelienydd]] By meeting the archbishop at Radnor, Lloyd wrote, Rhys was asserting his authority over the lords of Elfael and the lands about them.[[cite:cb22-lloyd-radnor]]",
        "Gerald tells what happened next. ‘Early on the following morning, after the celebration of mass … we came to Cruker Castle, two miles distant from Radnor.’ There a strong and valiant young man named Hector talked with the archbishop about taking the cross, and took it the next day.[[cite:cb27-gerald-cruker]]",
        "‘The same evening, Malgo, son of Cadwallon, prince of Melenia, after a short but efficacious exhortation from the archbishop, and not without the tears and lamentations of his friends, was marked with the sign of the cross.’[[cite:cb27-gerald-cruker]] Malgo is Gerald’s Latin form of Maelgwn, and Melenia is Maelienydd. Maelgwn ap Cadwallon was one of about three thousand men who took the cross on that journey, beside Einion ab Einion Clud of Elfael and Maelgwn, son of the Lord Rhys.[[cite:cb27-lloyd-maelienydd]]",
        "Where was Cruker? The translator of Gerald’s book placed it at Old Radnor, and Samuel Lewis noted that Sir Richard Colt Hoare had made that link ‘but not satisfactorily’.[[cite:cb27-gerald-cruker,cb22-lewis-oldradnor]] Today Cadw and the Clwyd-Powys Archaeological Trust identify Cruker with Crug Eryr, and Cadw writes that it was then the seat of Maelgwn, son of Cadwallon ap Madog.[[cite:cb27-cadw-crugeryr,cb27-gh-crugeryr]]",
        "## After Maelgwn",
        "The years after 1188 were hard for the princes of Maelienydd. In 1195 Roger Mortimer attacked Maelienydd and rebuilt the castle of Cymaron, and that loss took a substantial part of their inheritance from the sons of Cadwallon, Maelgwn and Hywel.[[cite:cb27-lloyd-maelienydd]] Maelgwn died in 1197.[[cite:cb27-lloyd-maelienydd]]",
        "The year before, in 1196, the Lord Rhys had shown what the Welsh could still do on this border. He took Colwyn, crossed Radnor Forest and burned Radnor, and when Roger Mortimer and Hugh de Say came against him, he attacked them ‘like a lion of furious heart’ and put them to flight.[[cite:cb27-brut-1196,cb27-lloyd-radnor1196]]",
        "Cadw thinks that Crug Eryr stayed in Welsh hands through most of the Middle Ages, and the pottery from its ditch may belong to the thirteenth century.[[cite:cb27-cadw-crugeryr,cb27-gh-crugeryr]] It is of national importance as one of the few recorded castles of its kind of almost certain Welsh origin.[[cite:cb27-cadw-crugeryr]]",
        "## Seeing It Today",
        "The mound is still prominent on its hill, though time has worn the earthworks, and the ditch and rampart are strongest on the east, where a causeway crosses on the south.[[cite:cb27-gh-crugeryr]] Like most such sites it stands on private land, and Gatehouse asks visitors to seek the landowner’s leave and never to disturb a scheduled monument.[[cite:cb27-gh-crugeryr]]",
        "Standing on Crug Eryr, I think of the evening in 1188 when a prince of Maelienydd took the cross in his own castle, with his friends weeping round him, and of the Welsh lords who held this high ground for their own people.[[cite:cb27-gerald-cruker,cb27-cadw-crugeryr]]",
        "## More to Read",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> place-cwmhir.html | Abbey Cwmhir",
        "-> battle-radnor.html | The battle of Radnor, 1196",
        "-> place-castle-nimble.html | Castle Nimble, Old Radnor",
        "-> place-barland-motte.html | Barland Motte, Old Radnor",
    ],
    cy=[
        "Castell arglwyddi Cymreig Maelienydd yw Crug Eryr, a godwyd ar esgair uchel yn y bryniau i’r gorllewin o Faesyfed. Saif ei wrthgloddiau tua 390 metr uwchben y môr ac maent yn edrych i’r gogledd-orllewin tua dyffryn Gwy.[[cite:cb27-cadw-crugeryr]] Mae’n un o’r ychydig gestyll mwnt a beili yng Nghymru a enwir mewn cofnod o’u cyfnod eu hunain ac sydd bron yn sicr yn Gymreig eu tarddiad, a chafodd ei enwi yn 1188, pan ddaeth Gerallt Gymro y ffordd hon gydag Archesgob Caergaint.[[cite:cb27-cadw-crugeryr,cb27-gerald-cruker]]",
        "|| Lleoliad | Ar esgair tua 390 metr i fyny, yng nghymuned Maesyfed[[cite:cb27-cadw-crugeryr]]",
        "|| Math | Mwnt castell a beili bach crwn[[cite:cb27-cadw-crugeryr,cb27-gh-crugeryr]]",
        "|| Maint | Twmpath tua 5 i 6 metr o uchder a thua 26 metr ar draws[[cite:cb27-cadw-crugeryr,cb27-gh-crugeryr]]",
        "|| Arglwyddi | Tywysogion Maelienydd: Cadwallon ap Madog a’i fab Maelgwn[[cite:cb27-gh-crugeryr,cb27-lloyd-maelienydd]]",
        "|| Gwarchodaeth | Heneb gofrestredig RD003[[cite:cb27-cadw-crugeryr]]",
        "## Y Mwnt a’i Feili",
        "Castell bach a chryf ydyw. Mae ei feili, yr iard lle safai neuadd a stablau’r arglwydd, yn anarferol o fach: cylch gweddol reolaidd wedi’i godi tua 3 metr uwchlaw’r tir o’i gwmpas, y tu ôl i ragfur pridd tua metr o uchder gyda ffos fas y tu allan.[[cite:cb27-cadw-crugeryr]] Mae’r twmpath yn codi tua 5 neu 6 metr wrth ei ochr, a ffos fasach fyth o’i gwmpas sy’n ymuno â ffos y beili.[[cite:cb27-cadw-crugeryr]]",
        "Mae cofnod y Comisiwn Brenhinol, Coflein, yn disgrifio’r cyfan fel lloc gweddol sgwâr tua 40 metr ar draws, wedi’i ffurfio gan glawdd a ffos ac yn mesur 63 metr wrth 60 metr i gyd, gyda’r twmpath â ffos, 26 metr ar draws a 4.5 metr o uchder, dros ei gornel ogledd-orllewinol.[[cite:cb27-gh-crugeryr]] Mae copa’r twmpath yn wastad a thua 5 metr ar draws, ac mae’r ffordd i mewn yn croesi’r ffos ar sarn.[[cite:cb27-gh-crugeryr]]",
        "Cloddiwyd y safle yn 1936 a 1937, a daeth crochenwaith, o’r drydedd ganrif ar ddeg efallai, o ffos y twmpath.[[cite:cb27-gh-crugeryr]] O’i esgair mae’r castell yn rheoli dyffryn Edw, ac ar ddiwrnod clir mae’r olygfa’n ymestyn ymhell dros fryniau Maesyfed tua Gwy.[[cite:cb27-gh-crugeryr,cb27-cadw-crugeryr]]",
        "## Maelienydd a’i Thywysogion",
        "Perthynai Crug Eryr i Faelienydd, gwlad y tywysogion Cymreig rhwng Gwy a Hafren. Bu farw Madog ab Idnerth, ei harglwydd, yn 1140, a bu dau o’i feibion, Cadwallon ac Einion Clud, fyw i lywodraethu Maelienydd ac Elfael.[[cite:cb27-lloyd-maelienydd]] Roedd Cadwallon ap Madog yn gefnder cyfan i’r Arglwydd Rhys, tywysog Deheubarth, a safai wrth ei ochr ymhlith tywysogion y De.[[cite:cb27-lloyd-maelienydd,cb27-brut-cadwallon]]",
        "Gwarchodai’r Arglwydd Rhys y ffin ucheldir hon hefyd. Yn 1177, y flwyddyn y lladdwyd Einion Clud o Elfael, cododd Rhys ei gastell ei hun yn Rhaeadr Gwy, wrth afon Gwy, i’r gorllewin o’r bryniau hyn.[[cite:cb27-brut-cadwallon]]",
        "Yn 1175 aeth yr Arglwydd Rhys â thywysogion y De gydag ef at y brenin yng Nghaerloyw, ac mae’r cronicl yn enwi’n gyntaf yn eu plith ‘Cadwallon ap Madog o Faelienydd, ei gefnder’.[[cite:cb27-brut-cadwallon]] Mae Gatehouse, gasetïr cenedlaethol y cestyll, yn credu mai’r Cadwallon hwn a gododd Grug Eryr yn ôl pob tebyg.[[cite:cb27-gh-crugeryr]]",
        "Roedd Cadwallon yn noddwr hael i’r Eglwys. Pan ddaeth Gerallt Gymro ifanc i Faelienydd yn archddiacon a chymryd ei lety yn Llanbister, ‘prif eglwys Maelienydd’, galwodd ar ei gâr Cadwallon am help. Daeth Cadwallon ar unwaith, cywiro pethau gyda chlerigwyr Llanbister ac anfon ei fab ei hun, Hywel, i dywys yr archddiacon weddill ei daith.[[cite:cb27-lloyd-maelienydd]]",
        "Ar 1 Awst 1176 dygwyd mynaich Cwm Hir yn ôl i’w habaty ar afon Clywedog. Barnai’r hanesydd J. E. Lloyd mai gwaith Cadwallon ap Madog oedd hyn yn ôl pob tebyg, ‘ar y pryd yn dywysog Ceri a Maelienydd’, gyda pheth help gan ei frawd Einion Clud o Elfael.[[cite:cb27-lloyd-maelienydd]] Yn 1179 lladdwyd Cadwallon gan ddilynwyr Roger Mortimer wrth iddo farchogaeth adref o lys y brenin dan nawdd brenhinol, a thriniodd y goron y weithred yn llawer mwy difrifol na chynnen y gororau.[[cite:cb27-lloyd-maelienydd,cb27-brut-cadwallon]] Ei fab Maelgwn a’i dilynodd yn arglwydd Maelienydd.[[cite:cb27-lloyd-maelienydd]]",
        "## Gerallt Gymro yng Nghastell Cruker",
        "Yng ngwanwyn 1188 marchogodd Baldwin, Archesgob Caergaint, i Gymru i bregethu’r groesgad, a Gerallt Gymro yn ei gwmni. Ar Ddydd Mercher y Lludw daethant i Faesyfed, lle daeth yr Arglwydd Rhys i’w cyfarfod, ac wedi i’r archesgob bregethu, Gerallt ei hun a ‘gododd gyntaf’ a chymryd y groes.[[cite:cb27-gerald-cruker,cb22-lloyd-radnor]]",
        "Wedyn daeth Peter, esgob Tyddewi, ac yna Einion ab Einion Clud, tywysog Elfael a nai i Gadwallon. Trodd Einion at yr Arglwydd Rhys, yr oedd wedi priodi ei ferch, a dweud: ‘Fy nhad a’m harglwydd! gyda’th ganiatâd brysiaf i ddial y cam a wnaed i dad mawr pawb.’[[cite:cb27-gerald-cruker,cb27-lloyd-maelienydd]] Drwy gyfarfod â’r archesgob ym Maesyfed, ysgrifennodd Lloyd, roedd Rhys yn datgan ei awdurdod dros arglwyddi Elfael a’r tiroedd o’u cwmpas.[[cite:cb22-lloyd-radnor]]",
        "Mae Gerallt yn adrodd beth a ddigwyddodd wedyn. ‘Yn gynnar fore trannoeth, wedi’r offeren … daethom i Gastell Cruker, ddwy filltir o Faesyfed.’ Yno siaradodd gŵr ifanc cryf a dewr o’r enw Hector â’r archesgob am gymryd y groes, a’i chymryd drannoeth.[[cite:cb27-gerald-cruker]]",
        "‘Yr un noson’ derbyniodd ‘Malgo, mab Cadwallon, tywysog Melenia’ arwydd y groes, wedi anogaeth fer ond effeithiol gan yr archesgob, ‘ac nid heb ddagrau a galar ei gyfeillion’.[[cite:cb27-gerald-cruker]] Malgo yw ffurf Ladin Gerallt ar Maelgwn, a Melenia yw Maelienydd. Roedd Maelgwn ap Cadwallon yn un o ryw dair mil o wŷr a gymerodd y groes ar y daith honno, gydag Einion ab Einion Clud o Elfael a Maelgwn, mab yr Arglwydd Rhys.[[cite:cb27-lloyd-maelienydd]]",
        "Ble roedd Cruker? Gosododd cyfieithydd llyfr Gerallt ef ym Mhencraig, a nododd Samuel Lewis fod Syr Richard Colt Hoare wedi gwneud y cysylltiad hwnnw ‘ond nid yn foddhaol’.[[cite:cb27-gerald-cruker,cb22-lewis-oldradnor]] Heddiw mae Cadw ac Ymddiriedolaeth Archaeolegol Clwyd-Powys yn uniaethu Cruker â Chrug Eryr, ac mae Cadw yn ysgrifennu mai dyma gartref Maelgwn, mab Cadwallon ap Madog, bryd hynny.[[cite:cb27-cadw-crugeryr,cb27-gh-crugeryr]]",
        "## Wedi Maelgwn",
        "Roedd y blynyddoedd wedi 1188 yn galed i dywysogion Maelienydd. Yn 1195 ymosododd Roger Mortimer ar Faelienydd ac ailgodi castell Cymaron, a chollodd meibion Cadwallon, Maelgwn a Hywel, ran helaeth o’u hetifeddiaeth o’r herwydd.[[cite:cb27-lloyd-maelienydd]] Bu farw Maelgwn yn 1197.[[cite:cb27-lloyd-maelienydd]]",
        "Y flwyddyn cynt, yn 1196, roedd yr Arglwydd Rhys wedi dangos beth y gallai’r Cymry ei wneud o hyd ar y ffin hon. Cipiodd Golwyn, croesi Fforest Maesyfed a llosgi Maesyfed, a phan ddaeth Roger Mortimer a Hugh de Say yn ei erbyn, ymosododd arnynt ‘fel llew â chalon ffyrnig’ a’u troi ar ffo.[[cite:cb27-brut-1196,cb27-lloyd-radnor1196]]",
        "Cred Cadw i Grug Eryr aros yn nwylo’r Cymry drwy ran helaethaf yr Oesoedd Canol, a gall y crochenwaith o’i ffos berthyn i’r drydedd ganrif ar ddeg.[[cite:cb27-cadw-crugeryr,cb27-gh-crugeryr]] Mae o bwys cenedlaethol fel un o’r ychydig gestyll o’i fath a gofnodwyd sydd bron yn sicr o darddiad Cymreig.[[cite:cb27-cadw-crugeryr]]",
        "## Ei Weld Heddiw",
        "Mae’r twmpath yn amlwg o hyd ar ei fryn, er i amser dreulio’r gwrthgloddiau, ac mae’r ffos a’r rhagfur gryfaf ar y dwyrain, lle mae sarn yn croesi ar y de.[[cite:cb27-gh-crugeryr]] Fel y rhan fwyaf o safleoedd o’r fath mae ar dir preifat, ac mae Gatehouse yn gofyn i ymwelwyr geisio caniatâd y tirfeddiannwr a pheidio byth ag aflonyddu ar heneb gofrestredig.[[cite:cb27-gh-crugeryr]]",
        "Wrth sefyll ar Grug Eryr, rwy’n meddwl am y noson honno yn 1188 pan gymerodd tywysog Maelienydd y groes yn ei gastell ei hun, a’i gyfeillion yn wylo o’i gwmpas, ac am yr arglwyddi Cymreig a ddaliodd y tir uchel hwn dros eu pobl eu hunain.[[cite:cb27-gerald-cruker,cb27-cadw-crugeryr]]",
        "## Rhagor i’w Ddarllen",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> place-cwmhir.html | Abaty Cwm Hir",
        "-> battle-radnor.html | Brwydr Maesyfed, 1196",
        "-> place-castle-nimble.html | Castell Nimble, Pencraig",
        "-> place-barland-motte.html | Tomen Barland, Pencraig",
    ],
)


# =====================================================================
LONG["castle-nimble"] = dict(
    en=[
        "Castle Nimble is a small mound-and-bailey castle on level ground beside a stream in the parish of Old Radnor, in the green lowland of the Walton basin east of New Radnor.[[cite:cb27-cadw-nimble,cb27-gh-nimble]] No chronicle names it and no record tells who raised it, but its earthworks are well preserved, and it stands in a borderland where the Lord Rhys won one of his most famous victories.[[cite:cb27-cadw-nimble,cb27-lloyd-radnor1196]]",
        "|| Stands | In the community of Old Radnor, on level ground on the bank of a small stream[[cite:cb27-cadw-nimble]]",
        "|| Kind | A castle mound (motte) and bailey[[cite:cb27-cadw-nimble]]",
        "|| Size | Mound about 25 metres across and 1.6 metres high; bailey about 30 by 20 metres inside[[cite:cb27-cadw-nimble]]",
        "|| Lordship | Radnor[[cite:cb27-lloyd-radnor1196,cb22-lewis-oldradnor]]",
        "|| Protected | Scheduled monument RD046[[cite:cb27-cadw-nimble]]",
        "## The Mound and Its Bailey",
        "The mound is low and broad. Cadw measures it at about 25 metres across and only 1.6 metres high, with a wide summit about 17 metres by 16 metres.[[cite:cb27-cadw-nimble]] A ditch runs round it on the north, west and south, and on the west and south an outer bank about 0.8 metres high stands beyond the ditch.[[cite:cb27-cadw-nimble]]",
        "East of the mound lies the bailey, the yard where the buildings of the castle once stood. It is roughly rectangular, about 30 metres from east to west and 20 metres across inside. A bank about 0.9 metres high defends it on the east and south, above a ditch 0.6 metres deep, and on the north there is a ditch with a bank outside it.[[cite:cb27-cadw-nimble]]",
        "The Royal Commission’s record, Coflein, sees a little more. It describes the mound as rather oval, 26 metres by 20 metres, with a summit about 16 by 12 metres, and finds a further enclosure on the south, about 68 metres long and 20 metres wide.[[cite:cb27-gh-nimble]] Part of it is closed by a stretch of bank and ditch about 38 metres long, and the rest by scarps cut into the natural edge of the floodplain. It may have held a pond or pool.[[cite:cb27-gh-nimble]]",
        "Water seems to have mattered here. Coflein notes that several of the castle mounds of the Walton basin go with water features of this kind, and Gatehouse suggests that some of the banks may have kept out floods or held pools.[[cite:cb27-gh-nimble]] One conifer still stands from trees planted on the mound, which the Ordnance Survey drew on its map of 1889.[[cite:cb27-gh-nimble]]",
        "## Good Land in the Walton Basin",
        "Most of Radnorshire is hill country, but the Walton basin is a rare stretch of good farming land. Gatehouse points out that Castle Nimble stands in the heart of this arable land, ‘something relatively rare in this part of mid Wales’, and thinks it may have been the farmstead of a tenant who owed his lord military service.[[cite:cb27-gh-nimble]]",
        "The castle lies in the great parish of Old Radnor, which the Cymry called Pencraig, from its church on the summit of a rock.[[cite:cb22-lewis-oldradnor]] Jonathan Williams, the historian of Radnorshire, wrote that the Welsh named it Maesyfed Hen or Pen-y-craig, and listed its townships: Bareland and Burfa, Ednol, Evenjobb and Newcastle, Harpton and Wolfpits, Kinnerton and Salford, Old Radnor and Burlingjobb, Walton and Womaston.[[cite:cb27-williams-tumuli,cb22-williams-oldradnor]]",
        "Samuel Lewis counted 1,744 people in the parish in 1849, on more than ten thousand acres. The Somergill ran through it, and so did the Hindwell brook, which came from a small lake full of trout and eels.[[cite:cb22-lewis-oldradnor]] The church of St Stephen on its rock was ‘a spacious and venerable structure’, with a lofty tower, a carved oak screen across nave and aisles, a font cut from a single stone and a great carved organ case.[[cite:cb22-lewis-oldradnor]]",
        "The basin is full of older monuments too. Williams described the four upright stones at Hindwell, and three mounds placed in a triangle beside the road from New Radnor to Walton, one of them ‘of a considerable magnitude’.[[cite:cb27-williams-tumuli]] South of Old Radnor churchyard he saw a round piece of ground in a deep moat, the base of the keep of a castle or palace, where the foundations of buildings were often dug up.[[cite:cb27-williams-tumuli,cb22-williams-oldradnor]]",
        "Williams also noticed how long the Cymry held on in these townships. Burfa, he wrote, ‘remained a British post for some time after’ the English came, and when the Domesday survey reached Radnor it could only describe the land as ‘Wasta’, laid waste.[[cite:cb22-williams-oldradnor]] The Welsh name of the parish, Pencraig, lived on in the mouths of its people long after the Norman lords had come.[[cite:cb22-lewis-oldradnor]]",
        "## The Lordship of Radnor",
        "The Normans came early to this border. By about 1095 Philip of Briouze was established at Radnor, which was then, in J. E. Lloyd’s words, ‘no longer debatable border land, but the centre of a Norman lordship’.[[cite:cb27-lloyd-radnor1196]] Castle Nimble lay within that lordship, among the farms and townships of Old Radnor.[[cite:cb22-lewis-oldradnor,cb27-lloyd-radnor1196]] The lords of Radnor held Builth too from the first years of Norman rule in the south, so this quiet corner was tied to a much wider borderland.[[cite:cb22-lloyd-radnor]]",
        "The Welsh princes never forgot this land. In 1188, when Archbishop Baldwin came to Radnor to preach the crusade, the Lord Rhys rode there to meet him, asserting his authority over the lords of Elfael and the lands around.[[cite:cb22-lloyd-radnor]] Gerald of Wales, who was with the archbishop, took the cross there first of all.[[cite:cb27-gerald-cruker]]",
        "## The Lord Rhys at Radnor, 1196",
        "Eight years later the Lord Rhys came back with an army. In 1196 he took and burned Colwyn, the chief fortress of Upper Elfael, and then, ‘pouring across the heights of Radnor Forest, his exultant army fell upon the border stronghold of Radnor itself’.[[cite:cb27-lloyd-radnor1196]]",
        "Roger Mortimer of Wigmore and Hugh de Say of Richard’s Castle brought their horsemen into a valley close by. Brut y Tywysogion tells how ‘the magnanimous Rhys … accoutred himself, like a lion of furious heart, with a mighty hand, and gallantly attacked his enemies, and turned them to flight’.[[cite:cb27-brut-1196]] Forty knights and a multitude of foot soldiers fell, and the Welsh set fire to the town before they went on to force the surrender of Painscastle.[[cite:cb27-lloyd-radnor1196]]",
        "No record says that the fighting reached Castle Nimble, but it stood in the same small country of Radnor when the old prince won this victory, one of the last great victories of his long life.[[cite:cb27-cadw-nimble,cb27-lloyd-radnor1196]]",
        "## Who Raised It?",
        "The builder of Castle Nimble is not known. Some have wondered whether it was an earlier Radnor, but the castle historian Paul Remfry found no evidence for that, and he thought the low mound might be the fallen remains of a stone tower.[[cite:cb27-gh-nimble]] Gatehouse’s own view is that it may have been the defended farm of a tenant who held his land by military service.[[cite:cb27-gh-nimble]]",
        "Whoever built it, Cadw counts it of national importance. It is well preserved, and its earthworks may still hold evidence of when it was built, how it was built and how it was used.[[cite:cb27-cadw-nimble]]",
        "## Seeing It Today",
        "The mound and its bailey lie on private farmland. Gatehouse reminds visitors that most such sites are not open to the public, that permission must be sought from the landowner, and that it is an offence to disturb a scheduled monument.[[cite:cb27-gh-nimble]] From the lanes of the Walton basin, I like to picture it as it was: a small timber tower on its mound, a yard of farm buildings beside it, and the good land all round.[[cite:cb27-cadw-nimble,cb27-gh-nimble]]",
        "## More to Read",
        "-> battle-radnor.html | The battle of Radnor, 1196",
        "-> battle-painscastle.html | Painscastle",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> place-barland-motte.html | Barland Motte, Old Radnor",
        "-> place-crug-eryr-castle.html | Crug Eryr, the castle of the princes of Maelienydd",
        "-> story-radnor-forest-churches.html | The churches of Radnor Forest",
    ],
    cy=[
        "Castell mwnt a beili bach yw Castell Nimble, ar dir gwastad wrth nant ym mhlwyf Pencraig, ar iseldir gwyrdd basn Walton i’r dwyrain o Faesyfed.[[cite:cb27-cadw-nimble,cb27-gh-nimble]] Nid yw’r un cronicl yn ei enwi ac nid oes cofnod pwy a’i cododd, ond mae ei wrthgloddiau wedi’u cadw’n dda, ac mae’n sefyll mewn gororau lle enillodd yr Arglwydd Rhys un o’i fuddugoliaethau enwocaf.[[cite:cb27-cadw-nimble,cb27-lloyd-radnor1196]]",
        "|| Lleoliad | Yng nghymuned Pencraig, ar dir gwastad ar lan nant fach[[cite:cb27-cadw-nimble]]",
        "|| Math | Mwnt castell a beili[[cite:cb27-cadw-nimble]]",
        "|| Maint | Twmpath tua 25 metr ar draws ac 1.6 metr o uchder; beili tua 30 wrth 20 metr o’r tu mewn[[cite:cb27-cadw-nimble]]",
        "|| Arglwyddiaeth | Maesyfed[[cite:cb27-lloyd-radnor1196,cb22-lewis-oldradnor]]",
        "|| Gwarchodaeth | Heneb gofrestredig RD046[[cite:cb27-cadw-nimble]]",
        "## Y Mwnt a’i Feili",
        "Mae’r twmpath yn isel ac yn llydan. Mae Cadw yn ei fesur yn tua 25 metr ar draws a dim ond 1.6 metr o uchder, gyda chopa llydan tua 17 metr wrth 16 metr.[[cite:cb27-cadw-nimble]] Mae ffos yn rhedeg o’i gwmpas ar y gogledd, y gorllewin a’r de, ac ar y gorllewin a’r de saif clawdd allanol tua 0.8 metr o uchder y tu hwnt i’r ffos.[[cite:cb27-cadw-nimble]]",
        "I’r dwyrain o’r twmpath mae’r beili, yr iard lle safai adeiladau’r castell gynt. Mae’n fras yn betryal, tua 30 metr o’r dwyrain i’r gorllewin ac 20 metr ar draws o’r tu mewn. Mae clawdd tua 0.9 metr o uchder yn ei amddiffyn ar y dwyrain a’r de, uwchlaw ffos 0.6 metr o ddyfnder, ac ar y gogledd mae ffos â chlawdd y tu allan iddi.[[cite:cb27-cadw-nimble]]",
        "Mae cofnod y Comisiwn Brenhinol, Coflein, yn gweld ychydig mwy. Mae’n disgrifio’r twmpath fel un go hirgrwn, 26 metr wrth 20 metr, gyda chopa tua 16 wrth 12 metr, ac yn canfod lloc arall ar y de, tua 68 metr o hyd ac 20 metr o led.[[cite:cb27-gh-nimble]] Caeir rhan ohono gan ddarn o glawdd a ffos tua 38 metr o hyd, a’r gweddill gan lethrau wedi’u torri i ymyl naturiol y gorlifdir. Efallai iddo ddal pwll.[[cite:cb27-gh-nimble]]",
        "Mae’n ymddangos bod dŵr yn bwysig yma. Mae Coflein yn nodi bod sawl un o fwntiau castell basn Walton yn mynd gyda nodweddion dŵr o’r fath, ac mae Gatehouse yn awgrymu y gallai rhai o’r cloddiau fod wedi cadw llifogydd allan neu ddal pyllau.[[cite:cb27-gh-nimble]] Mae un gonwydden yn sefyll o hyd o’r coed a blannwyd ar y twmpath, a dynnodd yr Arolwg Ordnans ar ei fap yn 1889.[[cite:cb27-gh-nimble]]",
        "## Tir Da ym Masn Walton",
        "Gwlad fryniog yw’r rhan fwyaf o Sir Faesyfed, ond mae basn Walton yn llain brin o dir ffermio da. Mae Gatehouse yn nodi bod Castell Nimble yng nghanol y tir âr hwn, ‘rhywbeth go brin yn y rhan hon o ganolbarth Cymru’, ac mae’n credu efallai mai fferm tenant ydoedd a oedd yn ddyledus i’w arglwydd am wasanaeth milwrol.[[cite:cb27-gh-nimble]]",
        "Saif y castell ym mhlwyf mawr Pencraig, a gafodd yr enw gan y Cymry o’i eglwys ar ben craig.[[cite:cb22-lewis-oldradnor]] Ysgrifennodd Jonathan Williams, hanesydd Sir Faesyfed, mai Maesyfed Hen neu Ben-y-graig oedd yr enwau Cymraeg arno, a rhestrodd ei drefgorddau: Bareland a Burfa, Ednol, Evenjobb a Newcastle, Harpton a Wolfpits, Kinnerton a Salford, Pencraig a Burlingjobb, Walton a Womaston.[[cite:cb27-williams-tumuli,cb22-williams-oldradnor]]",
        "Cyfrifodd Samuel Lewis 1,744 o bobl yn y plwyf yn 1849, ar fwy na deng mil o erwau. Rhedai’r Somergill drwyddo, a nant Hindwell hefyd, a ddeuai o lyn bach yn llawn brithyll a llyswennod.[[cite:cb22-lewis-oldradnor]] Roedd eglwys San Steffan ar ei chraig yn ‘adeilad eang a hybarch’, gyda thŵr uchel, sgrin dderw gerfiedig ar draws corff ac eiliau’r eglwys, bedyddfaen wedi’i naddu o un garreg a chas organ mawr cerfiedig.[[cite:cb22-lewis-oldradnor]]",
        "Mae’r basn yn llawn henebion hŷn hefyd. Disgrifiodd Williams y pedair carreg unionsyth yn Hindwell, a thair tomen mewn triongl wrth y ffordd o Faesyfed i Walton, un ohonynt ‘yn fawr iawn’.[[cite:cb27-williams-tumuli]] I’r de o fynwent Pencraig gwelodd ddarn crwn o dir mewn ffos ddofn, sail gorthwr castell neu balas, lle cloddid sylfeini adeiladau’n aml.[[cite:cb27-williams-tumuli,cb22-williams-oldradnor]]",
        "Sylwodd Williams hefyd mor hir y daliodd y Cymry eu tir yn y trefgorddau hyn. Arhosodd Burfa, meddai, ‘yn safle Brythonig am beth amser wedi’ dyfodiad y Saeson, a phan gyrhaeddodd arolwg Domesday Faesyfed ni allai ond disgrifio’r tir fel ‘Wasta’, wedi’i ddifrodi.[[cite:cb22-williams-oldradnor]] Parhaodd enw Cymraeg y plwyf, Pencraig, ar wefusau ei bobl ymhell wedi i’r arglwyddi Normanaidd ddod.[[cite:cb22-lewis-oldradnor]]",
        "## Arglwyddiaeth Maesyfed",
        "Daeth y Normaniaid yn gynnar i’r ffin hon. Erbyn tua 1095 roedd Philip de Briouze wedi ymsefydlu ym Maesyfed, a oedd bryd hynny, yng ngeiriau J. E. Lloyd, ‘nid tir y ffin yr ymleddid amdano mwyach, ond canol arglwyddiaeth Normanaidd’.[[cite:cb27-lloyd-radnor1196]] Roedd Castell Nimble o fewn yr arglwyddiaeth honno, ymhlith ffermydd a threfgorddau Pencraig.[[cite:cb22-lewis-oldradnor,cb27-lloyd-radnor1196]] Daliai arglwyddi Maesyfed Lanfair-ym-Muallt hefyd o flynyddoedd cyntaf rheolaeth y Normaniaid yn y de, felly roedd y gornel dawel hon ynghlwm wrth ororau llawer ehangach.[[cite:cb22-lloyd-radnor]]",
        "Nid anghofiodd tywysogion Cymru’r tir hwn. Yn 1188, pan ddaeth yr Archesgob Baldwin i Faesyfed i bregethu’r groesgad, marchogodd yr Arglwydd Rhys yno i’w gyfarfod, gan ddatgan ei awdurdod dros arglwyddi Elfael a’r tiroedd o gwmpas.[[cite:cb22-lloyd-radnor]] Yno y cymerodd Gerallt Gymro, a oedd gyda’r archesgob, y groes yn gyntaf oll.[[cite:cb27-gerald-cruker]]",
        "## Yr Arglwydd Rhys ym Maesyfed, 1196",
        "Wyth mlynedd yn ddiweddarach daeth yr Arglwydd Rhys yn ôl gyda byddin. Yn 1196 cipiodd Golwyn, prif gaer Elfael Uwch Mynydd, a’i losgi, ac yna, ‘gan dywallt dros ucheldir Fforest Maesyfed, disgynnodd ei fyddin orfoleddus ar gadarnle Maesyfed ei hun’.[[cite:cb27-lloyd-radnor1196]]",
        "Daeth Roger Mortimer o Wigmore a Hugh de Say o Richard’s Castle â’u marchogion i gwm gerllaw. Mae Brut y Tywysogion yn adrodd sut yr ymarfogodd ‘y Rhys mawrfrydig … fel llew â chalon ffyrnig, â llaw nerthol’, gan ymosod yn wrol ar ei elynion a’u troi ar ffo.[[cite:cb27-brut-1196]] Syrthiodd deugain o farchogion a thyrfa o wŷr traed, a rhoddodd y Cymry’r dref ar dân cyn mynd ymlaen i orfodi Castell Paen i ildio.[[cite:cb27-lloyd-radnor1196]]",
        "Nid oes cofnod i’r ymladd gyrraedd Castell Nimble, ond safai yn yr un wlad fach o gwmpas Maesyfed pan enillodd yr hen dywysog y fuddugoliaeth hon, un o fuddugoliaethau mawr olaf ei oes hir.[[cite:cb27-cadw-nimble,cb27-lloyd-radnor1196]]",
        "## Pwy a’i Cododd?",
        "Nid yw adeiladydd Castell Nimble yn hysbys. Mae rhai wedi meddwl tybed ai Maesyfed gynharach ydoedd, ond ni chafodd hanesydd y cestyll Paul Remfry dystiolaeth o hynny, a chredai efallai mai olion tŵr carreg a syrthiodd yw’r twmpath isel.[[cite:cb27-gh-nimble]] Barn Gatehouse ei hun yw y gallai fod yn fferm amddiffynedig tenant a ddaliai ei dir drwy wasanaeth milwrol.[[cite:cb27-gh-nimble]]",
        "Pwy bynnag a’i cododd, mae Cadw yn ei gyfrif o bwys cenedlaethol. Mae wedi’i gadw’n dda, ac efallai fod ei wrthgloddiau’n dal tystiolaeth o hyd am pryd y’i codwyd, sut y’i codwyd a sut y’i defnyddiwyd.[[cite:cb27-cadw-nimble]]",
        "## Ei Weld Heddiw",
        "Mae’r twmpath a’i feili ar dir fferm preifat. Mae Gatehouse yn atgoffa ymwelwyr nad yw’r rhan fwyaf o safleoedd o’r fath ar agor i’r cyhoedd, bod rhaid gofyn caniatâd y tirfeddiannwr, a’i bod yn drosedd aflonyddu ar heneb gofrestredig.[[cite:cb27-gh-nimble]] O lonydd basn Walton, rwy’n hoffi ei ddychmygu fel yr oedd: tŵr pren bach ar ei dwmpath, iard o adeiladau fferm wrth ei ochr, a’r tir da o’i gwmpas.[[cite:cb27-cadw-nimble,cb27-gh-nimble]]",
        "## Rhagor i’w Ddarllen",
        "-> battle-radnor.html | Brwydr Maesyfed, 1196",
        "-> battle-painscastle.html | Castell Paen",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> place-barland-motte.html | Tomen Barland, Pencraig",
        "-> place-crug-eryr-castle.html | Crug Eryr, castell tywysogion Maelienydd",
        "-> story-radnor-forest-churches.html | Eglwysi Fforest Maesyfed",
    ],
)


# =====================================================================
LONG["cilwhybert-motte"] = dict(
    en=[
        "Cilwhybert Motte is a castle mound in the valley of the Tarell, just west of Brecon, beside the farm called Old Manor Farm, Cilwhybert. It stands in the old hamlet of Modrydd, once part of the parish of Llanspyddid, and today in the community of Glyn Tarell.[[cite:cb27-cadw-cilwhybert,cb27-lewis-llanspyddid]] No chronicle names it, but it is a fine, steep mound, built largely of river boulders, and its moat still holds water.[[cite:cb27-cadw-cilwhybert,cb27-gh-cilwhybert]]",
        "|| Stands | At Old Manor Farm, Cilwhybert, in the community of Glyn Tarell[[cite:cb27-cadw-cilwhybert]]",
        "|| Kind | A castle mound (motte) in a wet ditch[[cite:cb27-cadw-cilwhybert]]",
        "|| Size | 33 metres across at the base, about 4.5 metres high, flat top 11 metres wide[[cite:cb27-cadw-cilwhybert]]",
        "|| Old parish | Llanspyddid, hamlet of Modrydd[[cite:cb27-lewis-llanspyddid,cb27-jones-llanspyddid]]",
        "|| Protected | Scheduled monument BR127[[cite:cb27-cadw-cilwhybert]]",
        "## A Mound of River Boulders",
        "The mound is of a moderate size, 33 metres across at its foot and about 4.5 metres high, with steep sides and a flat summit 11 metres wide.[[cite:cb27-cadw-cilwhybert]] A ditch 6 metres wide and 2 metres deep runs all round it, with an outer bank on the west, and on the north and west sides the ditch still holds water.[[cite:cb27-cadw-cilwhybert]] Cadw dates it only broadly, to the Middle Ages between 1066 and 1540, for no record fixes the year it was raised.[[cite:cb27-cadw-cilwhybert]]",
        "Small digs in the past showed that the mound is made largely of river boulders.[[cite:cb27-cadw-cilwhybert,cb27-gh-cilwhybert]] The modern farm buildings to the south probably stand on the site of the bailey, the yard that once held the hall, the stables and the stores of the castle.[[cite:cb27-cadw-cilwhybert,cb27-gh-cilwhybert]]",
        "The Royal Commission’s record, Coflein, describes a moated mound set on a low spur above the valley floor of the Tarell. It thinks the mound may have gone with a manor house on the site of Cilhybert farm, whose present house is of the seventeenth century and later.[[cite:cb27-gh-cilwhybert]] By the time of the Ordnance Survey map of 1904 the moat had been partly filled, and the mound had been planted with ornamental trees.[[cite:cb27-gh-cilwhybert]]",
        "Gatehouse, the national gazetteer of castles, calls it simply ‘a fine motte largely made of river boulders’.[[cite:cb27-gh-cilwhybert]] Cadw counts it of national importance: it is well preserved, and the ground round it may still hold the remains of its buildings and the layers of its use.[[cite:cb27-cadw-cilwhybert]]",
        "## Brycheiniog Before the Normans",
        "The Tarell valley lay in the old kingdom of Brycheiniog. Its later kings traced their descent from Brychan, through his son Rhain Dremrudd, and in the age of King Alfred the realm was held by Elise ap Tewdwr.[[cite:cb27-lloyd1-brycheiniog]] Brycheiniog kept its independence until the tenth century was well advanced, and it was divided into three cantrefs, two of them named after Selyf and Tewdos, perhaps from a division of the land between three heirs.[[cite:cb27-lloyd1-brycheiniog]]",
        "The memory of Brychan was kept close to Cilwhybert. Samuel Lewis wrote that in the churchyard of Llanspyddid there once stood a stone marked with a rude cross, which was said to commemorate Brychan, or his father.[[cite:cb27-lewis-llanspyddid]]",
        "## The Normans in the Usk Valley",
        "By 1088 the Norman lord Bernard of Neufmarché had begun the conquest of Brycheiniog.[[cite:cb22-lloyd-brycheiniog]] In Easter week 1093 Rhys ap Tewdwr, king of Deheubarth, was killed by the Norman invaders not far from the new castle they were building at Brecon, and Brut y Tywysogion mourned that with him ‘the kingdom of Wales was overthrown’.[[cite:cb22-lloyd-brycheiniog]] Bernard founded Brecon Castle and gave the church of St John outside its walls to the monks of Battle, and it became a priory.[[cite:g02-cadw-breconcathedral]]",
        "Milo Fitz-Walter, a later Norman lord of these lands who died in 1143, granted the manor and church of Llanspyddid to the priory of Malvern, and gave its tithes to the monks there.[[cite:cb27-lewis-llanspyddid,cb27-jones-llanspyddid]] The name Llanspyddid was said to come from an ancient hospice, a house for travellers, kept here by Malvern.[[cite:cb27-lewis-llanspyddid]]",
        "No record says who raised the mound at Cilwhybert or when.[[cite:cb27-cadw-cilwhybert,cb27-gh-cilwhybert]] What is certain is that it stood on a low spur above the floor of the Tarell valley, close to Brecon.[[cite:cb27-gh-cilwhybert,cb27-cadw-cilwhybert]]",
        "## Llanspyddid and Modrydd",
        "In 1849 Lewis described Llanspyddid as a parish of three hamlets, Llanspyddid, Modrydd and Penpont, two miles west of Brecon, with 482 people.[[cite:cb27-lewis-llanspyddid]] Modrydd, the hamlet of Cilwhybert, was the largest, with 4,774 acres, of which 3,221 were common land on the hills.[[cite:cb27-lewis-llanspyddid]]",
        "The church of Llanspyddid stands near the high road and is dedicated to St Cattwg. The churchyard is planted with old yews, and Lewis measured one of them at twenty-seven feet round.[[cite:cb27-lewis-llanspyddid]] Theophilus Jones’s history of the county noted that the dedication to St Cattwg, ‘a Welsh saint, may indicate a pre-Norman foundation’.[[cite:cb27-jones-llanspyddid]]",
        "Modrydd had its own chapel of the Calvinistic Methodists, and in 1663 Tobias Williams left a rent-charge on the lands of Modrydd to buy bread for poor widows.[[cite:cb27-lewis-llanspyddid]] The county records show that Penpont and Modrydd were set apart from Llanspyddid in 1804, and in 1890 the parishes of Llanspyddid, Modrydd and Glyn were joined to the petty sessions of Merthyr and Pencelli.[[cite:cb27-jones-llanspyddid]]",
        "Lewis loved this stretch of the valley. The parish ran north to the Usk, which was crossed by bridges at Aberbrân, Abercamlais and Penpont, and the village stood on the south bank ‘embosomed in a luxuriant grove of stately trees’, looking over the Vale of Usk.[[cite:cb27-lewis-llanspyddid]] Penpont, Abercamlais and the remains of Aberbrân, ‘the ancient seat of the Williams family’, all lay within two miles of each other along the river.[[cite:cb27-lewis-llanspyddid]]",
        "## Castell Einion Sais",
        "A second, later castle stood in the same parish. Einion Sais, second son of Rhys ap Hywel, served Edward III at Crécy and Poitiers and came home a rich man. He married the heiress of Hywel, lord of Miskin, and bought nearly the whole hundred of Devynock, ‘from Llywel on the borders of Carmarthenshire to the river Tarell near Brecon’.[[cite:cb27-jones-llanspyddid]]",
        "He built a castellated mansion in the parish of Llanspyddid, near Betws or Penpont chapel, and it was known as Castell Einion Sais. Hugh Thomas, writing in 1698, remembered seeing its ruins.[[cite:cb27-jones-llanspyddid]] Jones explained the name: Sais, ‘the Englishman’, was a word the Welsh gave not only to English settlers but also to their own countrymen who had been brought up and educated in England.[[cite:cb27-jones-llanspyddid]] Dafydd Gam, the famous Welsh captain, was Einion’s descendant in the fourth generation and inherited the estate of Castell Einion Sais.[[cite:cb27-jones-llanspyddid]]",
        "So Einion Sais’s lands ran right up to the stream below Cilwhybert. The Tarell, in whose valley the old mound stands, was the eastern edge of the great estate of a Welsh soldier who had fought in France.[[cite:cb27-jones-llanspyddid,cb27-cadw-cilwhybert]]",
        "## Neighbours Across the Usk",
        "Across the Usk from Llanspyddid stands another castle mound, beside the church of Aberyscir, on a spur above the river.[[cite:cb22-cadw-aberyscir,cb22-gh-aberyscir]] The little parish of Aberyscir lies on the Yscir near its meeting with the Usk, three and a half miles west-north-west of Brecon.[[cite:cb22-lewis-aberyscir]] On a hill above Aberbrân, Lewis noted the remains of a small encampment, also called the Gaer.[[cite:cb27-lewis-llanspyddid]] Together they show how often men chose to guard this stretch of the Usk.[[cite:cb27-lewis-llanspyddid,cb27-cadw-cilwhybert]]",
        "Today the mound at Cilwhybert stands on private farmland, with its wet moat still round it on two sides.[[cite:cb27-cadw-cilwhybert]] Gatehouse asks visitors to seek the landowner’s leave, and never to disturb a scheduled monument.[[cite:cb27-gh-cilwhybert]]",
        "## More to Read",
        "-> place-brecon-castle.html | Brecon Castle",
        "-> place-aberyscir-castle.html | Aberyscir Castle",
        "-> place-ygaer.html | Y Gaer, the Roman fort near Brecon",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr",
        "-> person-dafydd-gam.html | Dafydd Gam",
        "-> story-brycheiniog-holds-on.html | Brycheiniog holds on",
    ],
    cy=[
        "Mwnt castell yn nyffryn Tarell yw Tomen Cilwhybert, ychydig i’r gorllewin o Aberhonddu, wrth y fferm a elwir Old Manor Farm, Cilwhybert. Saif yn hen bentrefan Modrydd, a fu unwaith yn rhan o blwyf Llansbyddyd, a heddiw yng nghymuned Glyn Tarell.[[cite:cb27-cadw-cilwhybert,cb27-lewis-llanspyddid]] Nid yw’r un cronicl yn ei enwi, ond mae’n dwmpath serth gwych, wedi’i godi’n bennaf o glogfeini afon, ac mae ei ffos yn dal dŵr o hyd.[[cite:cb27-cadw-cilwhybert,cb27-gh-cilwhybert]]",
        "|| Lleoliad | Yn Old Manor Farm, Cilwhybert, yng nghymuned Glyn Tarell[[cite:cb27-cadw-cilwhybert]]",
        "|| Math | Mwnt castell mewn ffos wlyb[[cite:cb27-cadw-cilwhybert]]",
        "|| Maint | 33 metr ar draws yn ei waelod, tua 4.5 metr o uchder, pen gwastad 11 metr o led[[cite:cb27-cadw-cilwhybert]]",
        "|| Hen blwyf | Llansbyddyd, pentrefan Modrydd[[cite:cb27-lewis-llanspyddid,cb27-jones-llanspyddid]]",
        "|| Gwarchodaeth | Heneb gofrestredig BR127[[cite:cb27-cadw-cilwhybert]]",
        "## Twmpath o Glogfeini Afon",
        "Mae’r twmpath o faint canolig, 33 metr ar draws wrth ei droed a thua 4.5 metr o uchder, gydag ochrau serth a chopa gwastad 11 metr o led.[[cite:cb27-cadw-cilwhybert]] Mae ffos 6 metr o led a 2 fetr o ddyfnder yn rhedeg o’i amgylch, gyda chlawdd allanol ar y gorllewin, ac ar yr ochrau gogleddol a gorllewinol mae’r ffos yn dal dŵr o hyd.[[cite:cb27-cadw-cilwhybert]] Dim ond yn fras y mae Cadw yn ei ddyddio, i’r Oesoedd Canol rhwng 1066 a 1540, gan nad oes cofnod yn nodi’r flwyddyn y’i codwyd.[[cite:cb27-cadw-cilwhybert]]",
        "Dangosodd cloddiadau bach yn y gorffennol fod y twmpath wedi’i wneud yn bennaf o glogfeini afon.[[cite:cb27-cadw-cilwhybert,cb27-gh-cilwhybert]] Mae adeiladau’r fferm fodern i’r de yn sefyll ar safle’r beili yn ôl pob tebyg, yr iard a fu unwaith yn dal neuadd, stablau a storfeydd y castell.[[cite:cb27-cadw-cilwhybert,cb27-gh-cilwhybert]]",
        "Mae cofnod y Comisiwn Brenhinol, Coflein, yn disgrifio twmpath â ffos ar esgair isel uwchben llawr dyffryn Tarell. Cred y gallai’r twmpath fod wedi mynd gyda maenordy ar safle fferm Cilhybert, y mae ei thŷ presennol o’r ail ganrif ar bymtheg ac yn ddiweddarach.[[cite:cb27-gh-cilwhybert]] Erbyn map yr Arolwg Ordnans yn 1904 roedd y ffos wedi’i llenwi’n rhannol, a choed addurnol wedi’u plannu ar y twmpath.[[cite:cb27-gh-cilwhybert]]",
        "Mae Gatehouse, gasetïr cenedlaethol y cestyll, yn ei alw’n syml yn ‘fwnt gwych wedi’i wneud yn bennaf o glogfeini afon’.[[cite:cb27-gh-cilwhybert]] Mae Cadw yn ei gyfrif o bwys cenedlaethol: mae wedi’i gadw’n dda, ac efallai fod y tir o’i gwmpas yn dal olion ei adeiladau a haenau ei ddefnydd o hyd.[[cite:cb27-cadw-cilwhybert]]",
        "## Brycheiniog Cyn y Normaniaid",
        "Roedd dyffryn Tarell yn hen deyrnas Brycheiniog. Olrheiniai ei brenhinoedd diweddarach eu tras o Frychan, drwy ei fab Rhain Dremrudd, ac yn oes y Brenin Alfred roedd y deyrnas yn eiddo i Elise ap Tewdwr.[[cite:cb27-lloyd1-brycheiniog]] Cadwodd Brycheiniog ei hannibyniaeth nes bod y ddegfed ganrif ymhell ar ei hynt, ac fe’i rhannwyd yn dri chantref, dau ohonynt wedi’u henwi ar ôl Selyf a Thewdos, efallai o raniad y tir rhwng tri etifedd.[[cite:cb27-lloyd1-brycheiniog]]",
        "Cadwyd cof Brychan yn agos at Gilwhybert. Ysgrifennodd Samuel Lewis fod carreg â chroes arw arni wedi sefyll unwaith ym mynwent Llansbyddyd, y dywedid ei bod yn coffáu Brychan, neu ei dad.[[cite:cb27-lewis-llanspyddid]]",
        "## Y Normaniaid yn Nyffryn Wysg",
        "Erbyn 1088 roedd yr arglwydd Normanaidd Bernard de Neufmarché wedi dechrau goresgyn Brycheiniog.[[cite:cb22-lloyd-brycheiniog]] Yn wythnos y Pasg 1093 lladdwyd Rhys ap Tewdwr, brenin Deheubarth, gan y goresgynwyr Normanaidd heb fod ymhell o’r castell newydd yr oeddent yn ei godi yn Aberhonddu, a galarodd Brut y Tywysogion mai gydag ef ‘y dymchwelwyd teyrnas Cymru’.[[cite:cb22-lloyd-brycheiniog]] Sefydlodd Bernard Gastell Aberhonddu a rhoi eglwys Sant Ioan y tu allan i’w furiau i fynaich Battle, a daeth yn briordy.[[cite:g02-cadw-breconcathedral]]",
        "Rhoddodd Milo Fitz-Walter, arglwydd Normanaidd diweddarach ar y tiroedd hyn a fu farw yn 1143, faenor ac eglwys Llansbyddyd i briordy Malvern, a rhoi ei degwm i’r mynaich yno.[[cite:cb27-lewis-llanspyddid,cb27-jones-llanspyddid]] Dywedid bod yr enw Llansbyddyd yn dod o hen hosbis, tŷ i deithwyr, a gadwai Malvern yma.[[cite:cb27-lewis-llanspyddid]]",
        "Nid oes cofnod pwy a gododd y twmpath yng Nghilwhybert na phryd.[[cite:cb27-cadw-cilwhybert,cb27-gh-cilwhybert]] Yr hyn sy’n sicr yw iddo sefyll ar esgair isel uwchben llawr dyffryn Tarell, yn agos at Aberhonddu.[[cite:cb27-gh-cilwhybert,cb27-cadw-cilwhybert]]",
        "## Llansbyddyd a Modrydd",
        "Yn 1849 disgrifiodd Lewis Lansbyddyd fel plwyf o dri phentrefan, Llansbyddyd, Modrydd a Phen-pont, ddwy filltir i’r gorllewin o Aberhonddu, gyda 482 o bobl.[[cite:cb27-lewis-llanspyddid]] Modrydd, pentrefan Cilwhybert, oedd y mwyaf, gyda 4,774 erw, 3,221 ohonynt yn dir comin ar y bryniau.[[cite:cb27-lewis-llanspyddid]]",
        "Saif eglwys Llansbyddyd ger y briffordd ac mae wedi’i chysegru i Sant Cadog. Mae hen ywen yn y fynwent, a mesurodd Lewis un ohonynt yn saith troedfedd ar hugain o gwmpas.[[cite:cb27-lewis-llanspyddid]] Nododd hanes y sir gan Theophilus Jones y gall y cysegriad i Sant Cadog, ‘sant Cymreig, ddangos sefydliad cyn y Normaniaid’.[[cite:cb27-jones-llanspyddid]]",
        "Roedd gan Fodrydd ei chapel ei hun i’r Methodistiaid Calfinaidd, ac yn 1663 gadawodd Tobias Williams rent ar diroedd Modrydd i brynu bara i weddwon tlawd.[[cite:cb27-lewis-llanspyddid]] Dengys cofnodion y sir i Ben-pont a Modrydd gael eu gwahanu oddi wrth Lansbyddyd yn 1804, ac yn 1890 ymunwyd plwyfi Llansbyddyd, Modrydd a Glyn â sesiynau bach Merthyr a Phencelli.[[cite:cb27-jones-llanspyddid]]",
        "Roedd Lewis yn hoff o’r rhan hon o’r dyffryn. Ymestynnai’r plwyf i’r gogledd hyd afon Wysg, a groesid gan bontydd yn Aberbrân, Abercamlais a Phen-pont, a safai’r pentref ar y lan ddeheuol ‘yng nghôl llwyn toreithiog o goed urddasol’, yn edrych dros Ddyffryn Wysg.[[cite:cb27-lewis-llanspyddid]] Roedd Pen-pont, Abercamlais ac olion Aberbrân, ‘hen gartref teulu Williams’, i gyd o fewn dwy filltir i’w gilydd ar hyd yr afon.[[cite:cb27-lewis-llanspyddid]]",
        "## Castell Einion Sais",
        "Safai ail gastell, diweddarach, yn yr un plwyf. Gwasanaethodd Einion Sais, ail fab Rhys ap Hywel, Edward III yn Crécy a Poitiers a dod adref yn ŵr cyfoethog. Priododd aeres Hywel, arglwydd Meisgyn, a phrynu bron y cyfan o gantref Defynnog, ‘o Lywel ar ffin Sir Gaerfyrddin hyd afon Tarell ger Aberhonddu’.[[cite:cb27-jones-llanspyddid]]",
        "Cododd blasty castellog ym mhlwyf Llansbyddyd, ger capel Betws neu Ben-pont, a’i enw oedd Castell Einion Sais. Cofiai Hugh Thomas, yn ysgrifennu yn 1698, weld ei adfeilion.[[cite:cb27-jones-llanspyddid]] Esboniodd Jones yr enw: gair oedd Sais a roddai’r Cymry nid yn unig ar Saeson a ymsefydlai yn eu plith ond hefyd ar eu cydwladwyr a fagwyd ac a addysgwyd yn Lloegr.[[cite:cb27-jones-llanspyddid]] Roedd Dafydd Gam, y capten Cymreig enwog, yn ddisgynnydd i Einion yn y bedwaredd genhedlaeth ac etifeddodd ystad Castell Einion Sais.[[cite:cb27-jones-llanspyddid]]",
        "Felly ymestynnai tiroedd Einion Sais hyd at y nant islaw Cilwhybert. Afon Tarell, y saif yr hen dwmpath yn ei dyffryn, oedd ffin ddwyreiniol ystad fawr milwr Cymreig a fu’n ymladd yn Ffrainc.[[cite:cb27-jones-llanspyddid,cb27-cadw-cilwhybert]]",
        "## Cymdogion Dros Wysg",
        "Dros afon Wysg o Lansbyddyd saif tomen gastell arall, wrth eglwys Aberysgir, ar esgair uwchben yr afon.[[cite:cb22-cadw-aberyscir,cb22-gh-aberyscir]] Mae plwyf bach Aberysgir ar afon Ysgir ger ei chymer ag afon Wysg, dair milltir a hanner i’r gorllewin-ogledd-orllewin o Aberhonddu.[[cite:cb22-lewis-aberyscir]] Ar fryn uwchben Aberbrân, nododd Lewis olion gwersyll bach, a elwid hefyd y Gaer.[[cite:cb27-lewis-llanspyddid]] Gyda’i gilydd maent yn dangos mor aml y dewisodd dynion warchod y rhan hon o afon Wysg.[[cite:cb27-lewis-llanspyddid,cb27-cadw-cilwhybert]]",
        "Heddiw saif y twmpath yng Nghilwhybert ar dir fferm preifat, a’i ffos wlyb o’i gwmpas o hyd ar ddwy ochr.[[cite:cb27-cadw-cilwhybert]] Mae Gatehouse yn gofyn i ymwelwyr geisio caniatâd y tirfeddiannwr, a pheidio byth ag aflonyddu ar heneb gofrestredig.[[cite:cb27-gh-cilwhybert]]",
        "## Rhagor i’w Ddarllen",
        "-> place-brecon-castle.html | Castell Aberhonddu",
        "-> place-aberyscir-castle.html | Castell Aberysgir",
        "-> place-ygaer.html | Y Gaer, y gaer Rufeinig ger Aberhonddu",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr",
        "-> person-dafydd-gam.html | Dafydd Gam",
        "-> story-brycheiniog-holds-on.html | Brycheiniog yn dal ei thir",
    ],
)


# =====================================================================
LONG["cresswell-castle"] = dict(
    en=[
        "Cresswell Castle is a ruined fortified house at the head of the tidal Cresswell river in south Pembrokeshire, about 100 metres west of Cresswell Quay.[[cite:cb27-cadw-cresswell]] It is thought to have begun in the thirteenth century as a defended manor of the Augustinian priory of Haverfordwest, at the highest point that boats could reach on the river, and it became a Tudor mansion of the Barlow family of Slebech.[[cite:cb27-cadw-cresswell]]",
        "|| Stands | About 100 metres west of Cresswell Quay, in the community of Martletwy; old parish of Lawrenny[[cite:cb27-cadw-cresswell,cb27-rcahmw-cresswell]]",
        "|| Kind | A fortified manor house, later a mansion[[cite:cb27-cadw-cresswell,cb27-gh-cresswell]]",
        "|| Size | Courtyard about 30 by 20 metres, walls about 5 metres high, a round tower at each corner[[cite:cb27-cadw-cresswell]]",
        "|| Owners | The priory of Haverfordwest; from the sixteenth century the Barlows[[cite:cb27-cadw-cresswell]]",
        "|| Protected | Scheduled monument PE396, since 8 November 1978[[cite:cb27-cadw-cresswell]]",
        "## The Courtyard and Its Towers",
        "The ruin is a group of three buildings set round a rectangular courtyard about 30 metres by 20 metres. A curtain wall closes the courtyard and still stands about 5 metres high, with a small round tower at each corner.[[cite:cb27-cadw-cresswell]] Most of the towers stand to their full height. The south-east tower, at the water’s edge, was made into a columbarium, a dovecot, and has partly fallen.[[cite:cb27-cadw-cresswell]]",
        "A rectangular hall stands to roof height against the north-east side, and the lower walls of smaller service buildings lie inside on the south-east. Outside, by the north-west tower, is a stone well house.[[cite:cb27-cadw-cresswell]]",
        "When the Royal Commission visited on 6 March 1928, the ruin was buried in thick growth and known locally as ‘The Palace’. The Commission thought the name came from William Barlow, bishop of St David’s from 1536 to 1548, who might have lived here.[[cite:cb27-rcahmw-cresswell]] Two or perhaps three of the towers were roughly vaulted in the style of the towers of the thirteenth-century churches of Pembrokeshire, ‘making it probable that the later domestic residence had been an earlier castellated building’.[[cite:cb27-rcahmw-cresswell]]",
        "The Commission also found traces of a fine porch in the middle of the east front, and a short, broad walk down to the river, which the tide reaches at this point.[[cite:cb27-rcahmw-cresswell]] Gatehouse, the national gazetteer of castles, agrees that the later house was clearly a home, but thinks the earlier house probably had some features built for defence.[[cite:cb27-gh-cresswell]] The round towers at all four corners of the courtyard are the clearest sign of that older purpose.[[cite:cb27-gh-cresswell,cb27-rcahmw-cresswell]]",
        "## The Garden and the Fishpond",
        "North of the courtyard lay a garden of pleasure, almost square, with a pleasant frontage on the river, enclosed by a castellated wall.[[cite:cb27-rcahmw-cresswell,cb27-cadw-cresswell]] Six small cupboards, called aumbries, are set into the west side of that wall.[[cite:cb27-cadw-cresswell]]",
        "A spring outside the north-west tower rose into a well, and its overflow fed a fishpond in the middle of the garden.[[cite:cb27-rcahmw-cresswell]] Cadw notes the traces of this stew pond still, and medieval floor tiles and a silver shilling of 1644 have been found in the garden.[[cite:cb27-cadw-cresswell]] The shilling was found in 1920 and was kept in the museum of the Carmarthenshire Antiquarian Society.[[cite:cb27-rcahmw-cresswell]]",
        "## Christ’s Well",
        "About 300 yards west of the house stand the ruins of a small chapel, 20 feet by 10, with a doorway in its north wall and a stone bench along its west end. Its east wall fell in 1921.[[cite:cb27-rcahmw-cresswell]]",
        "The chapel is named Christ’s Well in the Crown’s grant of the land to Thomas and Roger Barlow, and the Royal Commission thought it was first built as the chapel of the holy well beside the house.[[cite:cb27-rcahmw-cresswell]] Richard Fenton, the historian of Pembrokeshire, went further. He wrote of ‘Cresswell, or, as it properly ought to be called, Christ’s Well’, and of ‘a chapel called Christ’s Well Chapel’ that once stood here.[[cite:cb27-fenton-cresswell]] In Fenton’s eyes, then, the very name of Cresswell kept the memory of that holy well and its chapel.[[cite:cb27-fenton-cresswell]]",
        "## The Priory and the Barlows",
        "Cadw thinks the first buildings here were raised in the thirteenth century by the Augustinian canons of Haverfordwest priory, as a fortified centre for their manor, placed where the river was still deep enough for boats.[[cite:cb27-cadw-cresswell]] When the religious houses were dissolved under Henry VIII, the land passed to the Crown and was bought by Thomas and Roger Barlow.[[cite:cb27-rcahmw-cresswell,cb27-fenton-cresswell]]",
        "The Barlows of Slebech turned the old manor into a house to live in, with stables, gardens and fishponds, and the buildings that stand today date from the sixteenth century onwards.[[cite:cb27-cadw-cresswell]] In 1633 ‘William Barlow, of Creswell, esq., aged 65’ gave evidence in a dispute about Carew Castle, remembering how Sir John Carew had lived there some fifteen years before.[[cite:cb27-rcahmw-carew-barlow]]",
        "In the seventeenth century the family left Cresswell for their neighbouring mansion at Lawrenny, and the old house was abandoned and fell into ruin.[[cite:cb27-rcahmw-cresswell,cb27-cadw-cresswell]] By the end of that century no one lived in it.[[cite:cb27-gh-cresswell]]",
        "## Lawrenny and the Barlows",
        "Lawrenny stands on a tongue of land between Garron Pill and the Cresswell estuary.[[cite:cb27-fenton-cresswell]] Samuel Lewis thought its name came from Llan-yr-ynys, ‘the church on the island’, because the church stands on a neck of land almost surrounded by water.[[cite:cb27-lewis-lawrenny]]",
        "In Fenton’s day Lawrenny was the seat of Hugh Barlow, who sat in Parliament for Pembroke, and from its windows there was a fine view down the river towards Carew Castle.[[cite:cb27-fenton-cresswell]] Lewis wrote that Hugh Barlow represented Pembroke in eight parliaments in a row, and that by 1849 his hall was a ruin, though his monument stood in the church of St Caradoc.[[cite:cb27-lewis-lawrenny]]",
        "Lewis described the parish as lying between Milford Haven and a wide creek that runs north-east towards Cresswell Quay.[[cite:cb27-lewis-lawrenny]] Those waters fed the people in another way too. Oysters were dredged there in winter and carried to the London market in boats from Chatham and Rochester.[[cite:cb27-lewis-lawrenny]] So the creek below the old house served first the canons, then the Barlows’ coal, and then the oyster boats bound for London.[[cite:cb27-cadw-cresswell,cb27-cadw-cresswellquay,cb27-lewis-lawrenny]]",
        "## Coal and the Quay",
        "The river that brought the canons’ boats to Cresswell later carried coal. Fenton wrote that coal from Mr Barlow’s works was loaded at Cresswell into small vessels and into lighters, which took it down to the larger ships lying at Lawrenny.[[cite:cb27-fenton-cresswell]] ‘I take boat at Cresswell,’ he wrote, ‘where there is a quay for the shipping of coal’; the colliery belonged mostly to Mr Barlow and Mr Allen.[[cite:cb27-fenton-cresswell]]",
        "Cresswell Quay is itself a scheduled monument. Four quays can still be seen round a bend in the river, named on an estate plan of 1755: Bartlet Allen’s Quay, the quay of Owen, H Barlow and Powell, Wogan’s Quay and G Barlow’s Quay.[[cite:cb27-cadw-cresswellquay]] Beside the last is a walled culm yard of the early eighteenth century, and shallow barges carried the anthracite downstream to larger ports such as Milford Haven.[[cite:cb27-cadw-cresswellquay]] G Barlow’s Quay also had its own office beside the yard.[[cite:cb27-cadw-cresswellquay]]",
        "The trade had begun to fade by 1818, and shipping from Cresswell probably ended before 1835.[[cite:cb27-cadw-cresswellquay]] Cadw believes that the survival of these quays is unique, a rare picture of the early Pembrokeshire coal trade.[[cite:cb27-cadw-cresswellquay]]",
        "## Seeing It Today",
        "The ruin stands just upstream of the quay, among trees by the water.[[cite:cb27-cadw-cresswell]] When I picture it, I see the canons’ boats coming up on the tide, the dovecot tower at the water’s edge, and the walled garden with its fishpond fed by Christ’s Well.[[cite:cb27-cadw-cresswell,cb27-rcahmw-cresswell]] The house, its garden, the chapel and the quay all lie close together, so one short walk takes in the canons’ manor, the Barlows’ home and the coal trade that followed.[[cite:cb27-cadw-cresswell,cb27-rcahmw-cresswell,cb27-cadw-cresswellquay]]",
        "## More to Read",
        "-> place-carew-castle.html | Carew Castle",
        "-> place-picton-castle.html | Picton Castle",
        "-> place-haverfordwest-castle.html | Haverfordwest Castle",
        "-> place-benton-castle.html | Benton Castle",
        "-> story-vaulted-halls-pembrokeshire.html | The vaulted halls of Pembrokeshire",
    ],
    cy=[
        "Tŷ caerog adfeiliedig yw Castell Cresswell ym mhen llanw afon Cresswell yn ne Sir Benfro, tua 100 metr i’r gorllewin o Gei Cresswell.[[cite:cb27-cadw-cresswell]] Credir iddo ddechrau yn y drydedd ganrif ar ddeg fel maenor amddiffynedig i briordy Awstinaidd Hwlffordd, ar y man uchaf y gallai cychod ei gyrraedd ar yr afon, a daeth yn blasty Tuduraidd i deulu Barlow o Slebets.[[cite:cb27-cadw-cresswell]]",
        "|| Lleoliad | Tua 100 metr i’r gorllewin o Gei Cresswell, yng nghymuned Martletwy; hen blwyf Lawrenni[[cite:cb27-cadw-cresswell,cb27-rcahmw-cresswell]]",
        "|| Math | Maenordy caerog, plasty wedyn[[cite:cb27-cadw-cresswell,cb27-gh-cresswell]]",
        "|| Maint | Cwrt tua 30 wrth 20 metr, muriau tua 5 metr o uchder, tŵr crwn ym mhob cornel[[cite:cb27-cadw-cresswell]]",
        "|| Perchnogion | Priordy Hwlffordd; o’r unfed ganrif ar bymtheg y Barlowiaid[[cite:cb27-cadw-cresswell]]",
        "|| Gwarchodaeth | Heneb gofrestredig PE396, ers 8 Tachwedd 1978[[cite:cb27-cadw-cresswell]]",
        "## Y Cwrt a’i Dyrau",
        "Grŵp o dri adeilad o gwmpas cwrt petryal tua 30 metr wrth 20 metr yw’r adfail. Mae llen-fur yn cau’r cwrt ac yn sefyll tua 5 metr o uchder o hyd, gyda thŵr crwn bach ym mhob cornel.[[cite:cb27-cadw-cresswell]] Mae’r rhan fwyaf o’r tyrau’n sefyll i’w llawn uchder. Troswyd y tŵr de-ddwyreiniol, ar fin y dŵr, yn golomendy, ac mae wedi syrthio’n rhannol.[[cite:cb27-cadw-cresswell]]",
        "Mae neuadd betryal yn sefyll hyd at y to yn erbyn yr ochr ogledd-ddwyreiniol, ac mae muriau isaf adeiladau gwasanaeth llai y tu mewn ar y de-ddwyrain. Y tu allan, wrth y tŵr gogledd-orllewinol, mae tŷ ffynnon o garreg.[[cite:cb27-cadw-cresswell]]",
        "Pan ymwelodd y Comisiwn Brenhinol ar 6 Mawrth 1928, roedd yr adfail wedi’i gladdu dan dyfiant trwchus ac yn cael ei adnabod yn lleol fel ‘The Palace’. Credai’r Comisiwn fod yr enw’n dod o William Barlow, esgob Tyddewi o 1536 hyd 1548, a allai fod wedi byw yma.[[cite:cb27-rcahmw-cresswell]] Roedd dau neu efallai dri o’r tyrau wedi’u cromennu’n arw yn null tyrau eglwysi Sir Benfro’r drydedd ganrif ar ddeg, ‘sy’n gwneud yn debygol mai adeilad castellog cynharach oedd y tŷ diweddarach’.[[cite:cb27-rcahmw-cresswell]]",
        "Cafodd y Comisiwn hefyd olion porth gwych yng nghanol y ffrynt dwyreiniol, a rhodfa fer lydan i lawr at yr afon, y mae’r llanw’n ei chyrraedd yn y fan hon.[[cite:cb27-rcahmw-cresswell]] Mae Gatehouse, gasetïr cenedlaethol y cestyll, yn cytuno mai cartref oedd y tŷ diweddarach yn amlwg, ond cred fod gan y tŷ cynharach rai nodweddion a godwyd i’w amddiffyn yn ôl pob tebyg.[[cite:cb27-gh-cresswell]] Y tyrau crwn ym mhob un o bedair cornel y cwrt yw’r arwydd cliriaf o’r diben hŷn hwnnw.[[cite:cb27-gh-cresswell,cb27-rcahmw-cresswell]]",
        "## Yr Ardd a’r Pwll Pysgod",
        "I’r gogledd o’r cwrt roedd gardd bleser, bron yn sgwâr, gyda ffrynt dymunol ar yr afon, wedi’i chau gan fur castellog.[[cite:cb27-rcahmw-cresswell,cb27-cadw-cresswell]] Mae chwe chwpwrdd bach yn ochr orllewinol y mur hwnnw.[[cite:cb27-cadw-cresswell]]",
        "Codai ffynnon y tu allan i’r tŵr gogledd-orllewinol i bydew, a bwydai ei gorlif bwll pysgod yng nghanol yr ardd.[[cite:cb27-rcahmw-cresswell]] Mae Cadw yn nodi olion y pwll hwn o hyd, a chafwyd teils llawr canoloesol a swllt arian o 1644 yn yr ardd.[[cite:cb27-cadw-cresswell]] Cafwyd y swllt yn 1920 a’i gadw yn amgueddfa Cymdeithas Hynafiaethau Sir Gaerfyrddin.[[cite:cb27-rcahmw-cresswell]]",
        "## Christ’s Well",
        "Tua 300 llath i’r gorllewin o’r tŷ saif adfeilion capel bach, 20 troedfedd wrth 10, gyda drws yn ei fur gogleddol a mainc garreg ar hyd ei ben gorllewinol. Syrthiodd ei fur dwyreiniol yn 1921.[[cite:cb27-rcahmw-cresswell]]",
        "Enwir y capel yn Christ’s Well yn y rhodd gan y Goron o’r tir i Thomas a Roger Barlow, a chredai’r Comisiwn Brenhinol iddo gael ei godi gyntaf yn gapel i’r ffynnon sanctaidd wrth y tŷ.[[cite:cb27-rcahmw-cresswell]] Aeth Richard Fenton, hanesydd Sir Benfro, ymhellach. Ysgrifennodd am ‘Gresswell, neu, fel y dylid ei alw’n iawn, Christ’s Well’, ac am ‘gapel o’r enw Capel Christ’s Well’ a safai yma gynt.[[cite:cb27-fenton-cresswell]] Yng ngolwg Fenton, felly, cadwai enw Cresswell ei hun y cof am y ffynnon sanctaidd honno a’i chapel.[[cite:cb27-fenton-cresswell]]",
        "## Y Priordy a’r Barlowiaid",
        "Cred Cadw i’r adeiladau cyntaf yma gael eu codi yn y drydedd ganrif ar ddeg gan ganoniaid Awstinaidd priordy Hwlffordd, yn ganolfan gaerog i’w maenor, wedi’i gosod lle roedd yr afon yn ddigon dwfn i gychod o hyd.[[cite:cb27-cadw-cresswell]] Pan ddiddymwyd y tai crefydd dan Harri VIII, aeth y tir i’r Goron a’i brynu gan Thomas a Roger Barlow.[[cite:cb27-rcahmw-cresswell,cb27-fenton-cresswell]]",
        "Trodd Barlowiaid Slebets yr hen faenor yn dŷ i fyw ynddo, gyda stablau, gerddi a phyllau pysgod, ac mae’r adeiladau sy’n sefyll heddiw o’r unfed ganrif ar bymtheg ymlaen.[[cite:cb27-cadw-cresswell]] Yn 1633 rhoddodd ‘William Barlow, o Creswell, ysw., 65 oed’ dystiolaeth mewn anghydfod am Gastell Caeriw, gan gofio sut y bu Syr John Carew yn byw yno rhyw bymtheng mlynedd ynghynt.[[cite:cb27-rcahmw-carew-barlow]]",
        "Yn yr ail ganrif ar bymtheg gadawodd y teulu Gresswell am eu plasty cyfagos yn Lawrenni, a gadawyd yr hen dŷ i adfeilio.[[cite:cb27-rcahmw-cresswell,cb27-cadw-cresswell]] Erbyn diwedd y ganrif honno nid oedd neb yn byw ynddo.[[cite:cb27-gh-cresswell]]",
        "## Lawrenni a’r Barlowiaid",
        "Saif Lawrenni ar dafod o dir rhwng Garron Pill ac aber Cresswell.[[cite:cb27-fenton-cresswell]] Credai Samuel Lewis fod ei enw’n dod o Lan-yr-ynys, ‘yr eglwys ar yr ynys’, am fod yr eglwys yn sefyll ar wddf o dir bron wedi’i amgylchu gan ddŵr.[[cite:cb27-lewis-lawrenny]]",
        "Yn nyddiau Fenton Lawrenni oedd cartref Hugh Barlow, a eisteddai yn y Senedd dros Benfro, ac o’i ffenestri roedd golygfa wych i lawr yr afon tua Chastell Caeriw.[[cite:cb27-fenton-cresswell]] Ysgrifennodd Lewis i Hugh Barlow gynrychioli Penfro mewn wyth senedd o’r bron, ac erbyn 1849 fod ei neuadd yn adfail, er bod ei gofeb yn eglwys Sant Caradog.[[cite:cb27-lewis-lawrenny]]",
        "Disgrifiodd Lewis y plwyf yn gorwedd rhwng Aberdaugleddau a chilfach lydan sy’n rhedeg i’r gogledd-ddwyrain tua Chei Cresswell.[[cite:cb27-lewis-lawrenny]] Bwydai’r dyfroedd hynny’r bobl mewn ffordd arall hefyd. Carthid wystrys yno yn y gaeaf a’u cludo i farchnad Llundain mewn cychod o Chatham a Rochester.[[cite:cb27-lewis-lawrenny]] Felly gwasanaethodd y gilfach islaw’r hen dŷ y canoniaid yn gyntaf, yna lo’r Barlowiaid, ac yna’r cychod wystrys ar eu ffordd i Lundain.[[cite:cb27-cadw-cresswell,cb27-cadw-cresswellquay,cb27-lewis-lawrenny]]",
        "## Glo a’r Cei",
        "Yn ddiweddarach cariai’r afon a ddygai gychod y canoniaid i Gresswell lo. Ysgrifennodd Fenton fod glo o weithfeydd Mr Barlow yn cael ei lwytho yn Cresswell i longau bach ac i ysgraffau, a âi ag ef i lawr at y llongau mwy yn Lawrenni.[[cite:cb27-fenton-cresswell]] ‘Cymeraf gwch yn Cresswell,’ ysgrifennodd, ‘lle mae cei i lwytho glo’; eiddo Mr Barlow a Mr Allen oedd y lofa gan mwyaf.[[cite:cb27-fenton-cresswell]]",
        "Mae Cei Cresswell ei hun yn heneb gofrestredig. Gellir gweld pedwar cei o hyd o gwmpas tro yn yr afon, a enwyd ar gynllun ystad 1755: Cei Bartlet Allen, cei Owen, H Barlow a Powell, Cei Wogan a Chei G Barlow.[[cite:cb27-cadw-cresswellquay]] Wrth yr olaf mae iard gwlm â mur o ddechrau’r ddeunawfed ganrif, a chariai ysgraffau bas y glo carreg i lawr yr afon i borthladdoedd mwy fel Aberdaugleddau.[[cite:cb27-cadw-cresswellquay]] Roedd gan Gei G Barlow ei swyddfa ei hun hefyd wrth yr iard.[[cite:cb27-cadw-cresswellquay]]",
        "Roedd y fasnach wedi dechrau pylu erbyn 1818, a daeth y llongau o Gresswell i ben cyn 1835 yn ôl pob tebyg.[[cite:cb27-cadw-cresswellquay]] Cred Cadw fod goroesiad y ceiau hyn yn unigryw, darlun prin o fasnach lo gynnar Sir Benfro.[[cite:cb27-cadw-cresswellquay]]",
        "## Ei Weld Heddiw",
        "Saif yr adfail ychydig i fyny’r afon o’r cei, ymhlith coed ger y dŵr.[[cite:cb27-cadw-cresswell]] Pan fyddaf yn ei ddychmygu, rwy’n gweld cychod y canoniaid yn dod i fyny ar y llanw, tŵr y colomendy ar fin y dŵr, a’r ardd â mur a’i phwll pysgod wedi’i fwydo gan Christ’s Well.[[cite:cb27-cadw-cresswell,cb27-rcahmw-cresswell]] Mae’r tŷ, ei ardd, y capel a’r cei i gyd yn agos at ei gilydd, felly mae un daith fer yn cynnwys maenor y canoniaid, cartref y Barlowiaid a’r fasnach lo a’u dilynodd.[[cite:cb27-cadw-cresswell,cb27-rcahmw-cresswell,cb27-cadw-cresswellquay]]",
        "## Rhagor i’w Ddarllen",
        "-> place-carew-castle.html | Castell Caeriw",
        "-> place-picton-castle.html | Castell Pictwn",
        "-> place-haverfordwest-castle.html | Castell Hwlffordd",
        "-> place-benton-castle.html | Castell Benton",
        "-> story-vaulted-halls-pembrokeshire.html | Neuaddau cromennog Sir Benfro",
    ],
)

LONG["cymer-castle"] = dict(
    en=[
        "Cymer Castle is a castle mound on a hilltop near Llanelltyd in Meirionnydd, looking down the valley that leads to the Mawddach estuary.[[cite:cb27-cadw-cymer]] Cadw calls it ‘of considerable importance as the earliest surviving example of a castle mound constructed by a Welsh Lord’, for Brut y Tywysogion records that Uchdryd ab Edwin built it, in the year historians date to 1116.[[cite:cb27-cadw-cymer]]",
        "|| Stands | On a hill north of Dolgellau, in the community of Llanelltyd, near Cymer Abbey[[cite:cb27-cadw-lb-cymer,cb27-cadw-cymer]]",
        "|| Kind | A castle mound, with a later stone tower on top[[cite:cb27-cadw-cymer]]",
        "|| Built | 1116, by Uchdryd ab Edwin, lord of Meirionnydd[[cite:cb27-cadw-cymer,cb27-lloyd-cymer]]",
        "|| Size | Mound about 40 metres across and 5 to 8 metres high, flat top about 14 metres across[[cite:cb27-cadw-cymer]]",
        "|| Protected | Scheduled monument ME150, since 26 September 1994; the tower is a listed building, Grade II, since 17 June 1966[[cite:cb27-cadw-cymer,cb27-cadw-lb-cymer]]",
        "## The Meeting of Two Rivers",
        "The name Cymer means a confluence, a meeting of rivers. Here the Wnion flows into the Mawddach, and J. E. Lloyd, the great historian of medieval Wales, placed Uchdryd’s castle at ‘the “confluence” of the Wnion and the Mawddach’.[[cite:cb27-lloyd-cymer]]",
        "Samuel Lewis described Llanelltyd as standing 2 miles north-west of Dolgellau on the road to Barmouth, on the eastern bank of the Mawddach near its meeting with the Wnion.[[cite:cb27-lewis-llanelltyd]] In his day the tide sometimes flowed up as far as the bridge of Llanelltyd, and vessels of up to twenty tons could sail up the Mawddach as far as Maesygarnedd.[[cite:cb27-lewis-llanelltyd]]",
        "The hill gives wide views towards Cadair Idris and down the estuary, so a lord who held it could watch the whole valley below.[[cite:cb27-cadw-lb-cymer,cb27-cadw-cymer]]",
        "## Uchdryd ab Edwin",
        "Uchdryd was a son of Edwin, and the chronicle explains his family with care. His mother Iweryd and King Bleddyn ap Cynfyn were sister and brother by the same father, so Uchdryd was close kin to the royal house of Powys.[[cite:cb27-brut-cymer]]",
        "He was a fighting lord long before he built at Cymer. In 1096 Uchdryd ab Edwin and Hywel ap Gronw, with the war band of Cadwgan ap Bleddyn, laid siege to the Norman castle of Pembroke.[[cite:f25a-lloyd2-gerald]] The siege failed in the end, but it shows Uchdryd in the front rank of the Welsh fight against the newcomers in the south-west.[[cite:f25a-lloyd2-gerald]]",
        "## Lord of Meirionnydd",
        "Cadwgan ap Bleddyn, prince of Powys, gave Meirionnydd and Cyfeiliog to Uchdryd, ‘under an agreement that he should be faithful to him and to his sons’.[[cite:cb27-brut-cymer]] Lloyd explains that Meirionnydd was to be held as a vassal state of Powys, under Cadwgan’s overlordship.[[cite:cb27-lloyd-cymer]]",
        "So Uchdryd ruled a wide country of mountains and river valleys, but he ruled it as the man of another prince.[[cite:cb27-brut-cymer,cb27-lloyd-cymer]]",
        "## Building the Castle in 1116",
        "In 1116 Owain ap Cadwgan died. Lloyd writes that Uchdryd then resolved to be free, and began to build a castle at Cymer to guarantee his independence.[[cite:cb27-lloyd-cymer]]",
        "The chronicle tells the same story: ‘the castle, of which we have spoken, was at Cymmer in Meirionydd’, and Uchdryd made it after the death of Owain.[[cite:cb27-brut-cymer]] Brut y Tywysogion sets these events under the year it numbers 1113, but Lloyd and Cadw both give the true year as 1116.[[cite:cb27-brut-cymer,cb27-lloyd-cymer,cb27-cadw-cymer]]",
        "Cadw’s listing of the tower on the mound calls this ‘the first recorded mention of a Welsh castle which has survived to the present day’.[[cite:cb27-cadw-lb-cymer]] That makes Cymer a landmark: a castle raised by a Welsh lord, for a Welsh lord’s purposes, at a time when the castle was still a new kind of stronghold in Wales.[[cite:cb27-cadw-cymer,cb27-cadw-lb-cymer]]",
        "## The Castle Is Taken",
        "Uchdryd’s bid for freedom drew a quick answer. Einion, son of Cadwgan ap Bleddyn, and Gruffudd, son of Maredudd ap Bleddyn, joined their forces and attacked the new castle.[[cite:cb27-brut-cymer]]",
        "They burned it. Some of its garrison fled, and others came over to the attackers in peace.[[cite:cb27-brut-cymer]] The victors then shared out Uchdryd’s lands: Cyfeiliog, with Mawddwy and half of Penllyn, went to Gruffudd ap Maredudd, and Meirionnydd with the other half of Penllyn went to the sons of Cadwgan.[[cite:cb27-brut-cymer]]",
        "Uchdryd himself lived on, Lloyd says, without lands of his own, among his nephews in Dyffryn Clwyd.[[cite:cb27-lloyd-cymer]]",
        "## Meirionnydd Joins Gwynedd",
        "Einion ap Cadwgan governed Meirionnydd for seven years.[[cite:cb27-lloyd-cymer]] When he died in 1123, Cadwallon and Owain, the sons of Gruffudd ap Cynan, marched into the cantref in the interests of Gwynedd.[[cite:cb27-lloyd-cymer]]",
        "That Owain was the future Owain Gwynedd, and so Meirionnydd was won for Gwynedd.[[cite:cb27-lloyd-cymer]] The short life of the castle at Cymer thus stands at a turning point, when the valley passed from Powys to Gwynedd.[[cite:cb27-lloyd-cymer,cb27-brut-cymer]]",
        "## The Monks of Cymer",
        "Some eighty years later the place found a new purpose. In 1198 or 1199 the Cistercian abbey of Cwm Hir in Radnorshire sent out a colony of monks to Meirionnydd.[[cite:cb27-lloyd-cymer]] Land was given to them, probably by Maredudd ap Cynan, ‘at that “cymer” or confluence of the Mawddach and the Wnion where once had stood the castle of Uchtryd ab Edwin’.[[cite:cb27-lloyd-cymer]]",
        "Maredudd and his brother Gruffudd gave the new abbey ‘many a grassy vale between Trawsfynydd and Machynlleth’.[[cite:cb27-lloyd-cymer]] The Royal Commission noted that Cymer Abbey was the only monastic house in the county.[[cite:cb27-rcahmw-cymer]]",
        "Lewis wrote that ‘the venerable remains of Cymmer Abbey, nearly opposite to the church, on the other side of the river, form an interesting feature in the village’ of Llanelltyd.[[cite:cb27-lewis-llanelltyd]]",
        "## Finding the Castle Mound",
        "The antiquary Robert Vaughan recorded where the castle had stood, near the abbey the monks had built: ‘Upon a little bank near the monastery, called Y Pentre, once stood Castell Cymmer’.[[cite:cb27-lloyd-cymer]] Lloyd adds that a mound still marks the spot.[[cite:cb27-lloyd-cymer]]",
        "The Royal Commission visited on 20 September 1913. It found ‘a flat-topped mound about 15 feet in average height, and a summit diameter of 43 feet’, with no sign of a bailey or a moat.[[cite:cb27-rcahmw-cymer]] It judged the mound ‘probably the site of the castle of Cymmer’, standing in the township of Pentre, ‘of which it, doubtless, was the caput’, its chief seat.[[cite:cb27-rcahmw-cymer]]",
        "Cadw describes a steep-sided mound about 40 metres across and 5 to 8 metres high, with a flat top about 14 metres across.[[cite:cb27-cadw-cymer]] The record kept by Coflein shows that it is built on a natural outcrop, roughly D-shaped, about 46 metres by 40, rising 5.2 metres on the west but under a metre on the east.[[cite:cb27-gh-cymer]] A gentler ramp on the east side was probably made later.[[cite:cb27-cadw-cymer]]",
        "## The Tower on the Mound",
        "On top of the mound stands a ruined stone tower, about 6.5 metres by 7.5, which has disturbed the centre of the old castle mound.[[cite:cb27-cadw-cymer]] It had three floors: a cellar sunk partly into the mound, a main room with a fireplace in the corner, and an attic above.[[cite:cb27-cadw-cymer]]",
        "Its story is not certain. Cadw’s listing suggests it may have begun as a hunting lodge or a viewing platform for the later abbots of Cymer, for it stands in their old deer park, ‘perhaps originally an early C16 lodge associated with Cymer abbey’.[[cite:cb27-cadw-lb-cymer]] Others have taken it for a summer house or gazebo of the eighteenth century, linked with the Nannau or Hengwrt estates.[[cite:cb27-rcahmw-cymer,cb27-cadw-cymer,cb27-gh-cymer]]",
        "Cadw also records a livelier chapter: the tower was ‘apparently used in the C18 as a clandestine gaming house’, and ‘it has long been ruinous’.[[cite:cb27-cadw-lb-cymer]]",
        "## Seeing It Today",
        "The mound is reached across fields from a lane running east from Llanelltyd bridge towards Llanfachreth.[[cite:cb27-cadw-lb-cymer]] When I stand there, I think of Uchdryd raising his castle here in 1116, of the monks who came to the meeting of the rivers eighty years later, and of the long line of Welsh lords who ruled this valley.[[cite:cb27-cadw-cymer,cb27-lloyd-cymer]]",
        "## More to Read",
        "-> place-cymer.html | Cymer Abbey",
        "-> place-cwmhir.html | Abbey Cwmhir",
        "-> person-bleddyn-ap-cynfyn.html | Bleddyn ap Cynfyn",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> place-ybere.html | Castell y Bere",
    ],
    cy=[
        "Twmpath castell ar ben bryn ger Llanelltyd ym Meirionnydd yw Castell Cymer, yn edrych i lawr y dyffryn sy’n arwain at aber y Fawddach.[[cite:cb27-cadw-cymer]] Dywed Cadw ei fod ‘o bwys mawr fel yr enghraifft gynharaf sydd wedi goroesi o fwnt castell a godwyd gan arglwydd Cymreig’, gan fod Brut y Tywysogion yn cofnodi mai Uchdryd ab Edwin a’i cododd, yn y flwyddyn y mae haneswyr yn ei dyddio i 1116.[[cite:cb27-cadw-cymer]]",
        "|| Lleoliad | Ar fryn i’r gogledd o Ddolgellau, yng nghymuned Llanelltyd, ger Abaty Cymer[[cite:cb27-cadw-lb-cymer,cb27-cadw-cymer]]",
        "|| Math | Twmpath castell, gyda thŵr carreg diweddarach ar ei ben[[cite:cb27-cadw-cymer]]",
        "|| Codwyd | 1116, gan Uchdryd ab Edwin, arglwydd Meirionnydd[[cite:cb27-cadw-cymer,cb27-lloyd-cymer]]",
        "|| Maint | Twmpath tua 40 metr ar draws a 5 i 8 metr o uchder, pen gwastad tua 14 metr ar draws[[cite:cb27-cadw-cymer]]",
        "|| Gwarchodaeth | Heneb gofrestredig ME150, ers 26 Medi 1994; mae’r tŵr yn adeilad rhestredig, Gradd II, ers 17 Mehefin 1966[[cite:cb27-cadw-cymer,cb27-cadw-lb-cymer]]",
        "## Cymer y Ddwy Afon",
        "Ystyr Cymer yw cymer afonydd, lle mae afonydd yn cyfarfod. Yma mae’r Wnion yn llifo i’r Fawddach, a gosododd J. E. Lloyd, hanesydd mawr Cymru’r Oesoedd Canol, gastell Uchdryd yn ‘“cymer” Wnion a Mawddach’.[[cite:cb27-lloyd-cymer]]",
        "Disgrifiodd Samuel Lewis Lanelltyd yn sefyll 2 filltir i’r gogledd-orllewin o Ddolgellau ar y ffordd i’r Bermo, ar lan ddwyreiniol y Fawddach ger ei chymer â’r Wnion.[[cite:cb27-lewis-llanelltyd]] Yn ei ddydd deuai’r llanw weithiau cyn belled â phont Llanelltyd, a gallai llongau hyd at ugain tunnell hwylio i fyny’r Fawddach cyn belled â Maesygarnedd.[[cite:cb27-lewis-llanelltyd]]",
        "Mae’r bryn yn rhoi golygfeydd eang tua Chadair Idris ac i lawr yr aber, felly gallai arglwydd a’i daliai wylio’r holl ddyffryn islaw.[[cite:cb27-cadw-lb-cymer,cb27-cadw-cymer]]",
        "## Uchdryd ab Edwin",
        "Mab i Edwin oedd Uchdryd, ac mae’r cronicl yn egluro’i deulu’n ofalus. Roedd ei fam Iweryd a’r Brenin Bleddyn ap Cynfyn yn chwaer a brawd o’r un tad, felly roedd Uchdryd yn perthyn yn agos i dŷ brenhinol Powys.[[cite:cb27-brut-cymer]]",
        "Roedd yn arglwydd ymladdgar ymhell cyn iddo godi yng Nghymer. Yn 1096 gwarchaeodd Uchdryd ab Edwin a Hywel ap Gronw, gyda theulu Cadwgan ap Bleddyn, ar gastell Normanaidd Penfro.[[cite:f25a-lloyd2-gerald]] Methodd y gwarchae yn y diwedd, ond mae’n dangos Uchdryd yn rheng flaen brwydr y Cymry yn erbyn y newydd-ddyfodiaid yn y de-orllewin.[[cite:f25a-lloyd2-gerald]]",
        "## Arglwydd Meirionnydd",
        "Rhoddodd Cadwgan ap Bleddyn, tywysog Powys, Feirionnydd a Chyfeiliog i Uchdryd, ‘dan amod iddo fod yn ffyddlon iddo ef ac i’w feibion’.[[cite:cb27-brut-cymer]] Eglura Lloyd fod Meirionnydd i’w dal yn wladwriaeth ddeiliadol i Bowys, dan arglwyddiaeth Cadwgan.[[cite:cb27-lloyd-cymer]]",
        "Felly rheolai Uchdryd wlad eang o fynyddoedd a dyffrynnoedd afonydd, ond fe’i rheolai fel gŵr i dywysog arall.[[cite:cb27-brut-cymer,cb27-lloyd-cymer]]",
        "## Codi’r Castell yn 1116",
        "Yn 1116 bu farw Owain ap Cadwgan. Ysgrifenna Lloyd fod Uchdryd wedyn wedi penderfynu bod yn rhydd, a dechrau codi castell yng Nghymer i sicrhau ei annibyniaeth.[[cite:cb27-lloyd-cymer]]",
        "Mae’r cronicl yn adrodd yr un hanes: ‘y castell y soniasom amdano oedd yng Nghymer ym Meirionnydd’, ac fe’i gwnaeth Uchdryd wedi marw Owain.[[cite:cb27-brut-cymer]] Gosoda Brut y Tywysogion y digwyddiadau hyn dan y flwyddyn a rifa’n 1113, ond rhydd Lloyd a Cadw ill dau 1116 fel y flwyddyn gywir.[[cite:cb27-brut-cymer,cb27-lloyd-cymer,cb27-cadw-cymer]]",
        "Dywed rhestriad Cadw o’r tŵr ar y twmpath mai dyma ‘y cyfeiriad cofnodedig cyntaf at gastell Cymreig sydd wedi goroesi hyd heddiw’.[[cite:cb27-cadw-lb-cymer]] Mae hynny’n gwneud Cymer yn garreg filltir: castell a godwyd gan arglwydd Cymreig, at ddibenion arglwydd Cymreig, pan oedd y castell yn fath newydd o amddiffynfa yng Nghymru o hyd.[[cite:cb27-cadw-cymer,cb27-cadw-lb-cymer]]",
        "## Cipio’r Castell",
        "Cafodd cais Uchdryd am ryddid ateb buan. Unodd Einion, mab Cadwgan ap Bleddyn, a Gruffudd, mab Maredudd ap Bleddyn, eu lluoedd ac ymosod ar y castell newydd.[[cite:cb27-brut-cymer]]",
        "Llosgasant ef. Ffodd rhai o’i warchodlu, a daeth eraill drosodd at yr ymosodwyr mewn heddwch.[[cite:cb27-brut-cymer]] Yna rhannodd y buddugwyr diroedd Uchdryd: aeth Cyfeiliog, gyda Mawddwy a hanner Penllyn, i Ruffudd ap Maredudd, ac aeth Meirionnydd a’r hanner arall o Benllyn i feibion Cadwgan.[[cite:cb27-brut-cymer]]",
        "Bu Uchdryd ei hun fyw, medd Lloyd, heb diroedd ei hun, ymhlith ei neiaint yn Nyffryn Clwyd.[[cite:cb27-lloyd-cymer]]",
        "## Meirionnydd yn Ymuno â Gwynedd",
        "Llywodraethodd Einion ap Cadwgan Feirionnydd am saith mlynedd.[[cite:cb27-lloyd-cymer]] Pan fu farw yn 1123, gorymdeithiodd Cadwallon ac Owain, meibion Gruffudd ap Cynan, i’r cantref er budd Gwynedd.[[cite:cb27-lloyd-cymer]]",
        "Yr Owain hwnnw oedd Owain Gwynedd yn y dyfodol, ac felly enillwyd Meirionnydd i Wynedd.[[cite:cb27-lloyd-cymer]] Saif oes fer y castell yng Nghymer, felly, ar drobwynt, pan aeth y dyffryn o Bowys i Wynedd.[[cite:cb27-lloyd-cymer,cb27-brut-cymer]]",
        "## Mynachod Cymer",
        "Rhyw bedwar ugain mlynedd yn ddiweddarach cafodd y lle ddiben newydd. Yn 1198 neu 1199 anfonodd abaty Sistersaidd Cwm Hir yn Sir Faesyfed nythaid o fynachod i Feirionnydd.[[cite:cb27-lloyd-cymer]] Rhoddwyd tir iddynt, gan Faredudd ap Cynan yn ôl pob tebyg, ‘yn y “cymer” hwnnw o Fawddach a Wnion lle safai castell Uchdryd ab Edwin gynt’.[[cite:cb27-lloyd-cymer]]",
        "Rhoddodd Maredudd a’i frawd Gruffudd ‘lawer cwm glaswelltog rhwng Trawsfynydd a Machynlleth’ i’r abaty newydd.[[cite:cb27-lloyd-cymer]] Nododd y Comisiwn Brenhinol mai Abaty Cymer oedd yr unig dŷ mynachaidd yn y sir.[[cite:cb27-rcahmw-cymer]]",
        "Ysgrifennodd Lewis fod ‘olion hybarch Abaty Cymer, bron gyferbyn â’r eglwys, yr ochr arall i’r afon, yn nodwedd ddiddorol’ ym mhentref Llanelltyd.[[cite:cb27-lewis-llanelltyd]]",
        "## Dod o Hyd i Dwmpath y Castell",
        "Cofnododd yr hynafiaethydd Robert Vaughan lle y safai’r castell, ger yr abaty a gododd y mynachod: ‘Ar dwmpath bach ger y fynachlog, a elwir Y Pentre, y safai Castell Cymer gynt’.[[cite:cb27-lloyd-cymer]] Ychwanega Lloyd fod tomen yn nodi’r fan o hyd.[[cite:cb27-lloyd-cymer]]",
        "Ymwelodd y Comisiwn Brenhinol ar 20 Medi 1913. Cafodd ‘dwmpath pen-gwastad tua 15 troedfedd o uchder ar gyfartaledd, a chopa 43 troedfedd ar draws’, heb ddim arwydd o feili na ffos.[[cite:cb27-rcahmw-cymer]] Barnodd mai’r twmpath oedd ‘safle castell Cymer yn ôl pob tebyg’, yn sefyll yn nhrefgordd Pentre, ‘y bu’n ddiau yn ben arni’, ei phrif sedd.[[cite:cb27-rcahmw-cymer]]",
        "Disgrifia Cadw dwmpath serth tua 40 metr ar draws a 5 i 8 metr o uchder, gyda phen gwastad tua 14 metr ar draws.[[cite:cb27-cadw-cymer]] Dengys cofnod Coflein ei fod wedi’i godi ar graig naturiol, ar ffurf D yn fras, tua 46 metr wrth 40, yn codi 5.2 metr ar y gorllewin ond llai na metr ar y dwyrain.[[cite:cb27-gh-cymer]] Gwnaed llethr esmwythach ar yr ochr ddwyreiniol yn ddiweddarach yn ôl pob tebyg.[[cite:cb27-cadw-cymer]]",
        "## Y Tŵr ar y Twmpath",
        "Ar ben y twmpath saif tŵr carreg adfeiliedig, tua 6.5 metr wrth 7.5, sydd wedi tarfu ar ganol hen dwmpath y castell.[[cite:cb27-cadw-cymer]] Roedd iddo dri llawr: seler wedi’i suddo’n rhannol i’r twmpath, prif ystafell gyda lle tân yn y gornel, a chroglofft uwchben.[[cite:cb27-cadw-cymer]]",
        "Nid yw ei hanes yn sicr. Awgryma rhestriad Cadw y gallai fod wedi dechrau’n borthdy hela neu’n llwyfan gwylio i abadau diweddarach Cymer, gan ei fod yn sefyll yn eu hen barc ceirw, ‘efallai’n borthdy o ddechrau’r unfed ganrif ar bymtheg yn perthyn i abaty Cymer’.[[cite:cb27-cadw-lb-cymer]] Mae eraill wedi’i gymryd yn dŷ haf neu’n gasebo o’r ddeunawfed ganrif, yn perthyn i ystadau Nannau neu Hengwrt.[[cite:cb27-rcahmw-cymer,cb27-cadw-cymer,cb27-gh-cymer]]",
        "Mae Cadw hefyd yn cofnodi pennod fywiocach: defnyddiwyd y tŵr ‘yn ôl pob golwg yn y ddeunawfed ganrif yn dŷ gamblo dirgel’, ac ‘mae wedi bod yn adfail ers tro byd’.[[cite:cb27-cadw-lb-cymer]]",
        "## Ei Weld Heddiw",
        "Cyrhaeddir y twmpath ar draws caeau o lôn sy’n rhedeg i’r dwyrain o bont Llanelltyd tua Llanfachreth.[[cite:cb27-cadw-lb-cymer]] Pan fyddaf yn sefyll yno, rwy’n meddwl am Uchdryd yn codi ei gastell yma yn 1116, am y mynachod a ddaeth i gymer yr afonydd bedwar ugain mlynedd yn ddiweddarach, ac am y llinach hir o arglwyddi Cymreig a reolodd y dyffryn hwn.[[cite:cb27-cadw-cymer,cb27-lloyd-cymer]]",
        "## Rhagor i’w Ddarllen",
        "-> place-cymer.html | Abaty Cymer",
        "-> place-cwmhir.html | Abaty Cwm Hir",
        "-> person-bleddyn-ap-cynfyn.html | Bleddyn ap Cynfyn",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> place-ybere.html | Castell y Bere",
    ],
)

LONG["dale-castle"] = dict(
    en=[
        "Dale Castle is a castellated mansion on rising ground just west of the village of Dale, near the mouth of Milford Haven, with the small remains of a medieval castle or tower house beside it.[[cite:cb27-cadw-lb-dale,cb27-cadw-lb-daleold]] Cadw records that the old castle belonged to the de Vale family from about 1131 to about 1300, ‘and then to ancestors of the Tudor dynasty’.[[cite:cb27-cadw-lb-daleold]]",
        "|| Stands | On rising ground west of Dale village, facing south, on the northern shore of the entrance to Milford Haven[[cite:cb27-cadw-lb-dale,g39-evans-bosworth]]",
        "|| Kind | A medieval castle or tower house, now part of the forecourt of a later mansion[[cite:cb27-cadw-lb-daleold]]",
        "|| Lords | The de Vale family, about 1131 to about 1300; later the Walters, Paynters, Allens and Lloyds[[cite:cb27-cadw-lb-daleold,cb27-cadw-lb-dale]]",
        "|| Protected | The mansion and the old castle remains are both listed buildings, Grade II[[cite:cb27-cadw-lb-dale,cb27-cadw-lb-daleold]]",
        "## The Lords of Vale",
        "The Royal Commission thought that the place was first called Vale, not Dale, after a knightly family of medieval Pembrokeshire.[[cite:cb27-rcahmw-dale]] Samuel Lewis agreed that Dale was thought to take its name from De Vale, one of its old lords.[[cite:f24b-lewis-dale]]",
        "The family reached beyond Wales. An earlier member, Robert fitz Richard de Valle, was one of Strongbow’s followers and founded a nunnery at Timolin in County Kildare about 1200.[[cite:cb27-rcahmw-dale]]",
        "Richard Fenton, the historian of Pembrokeshire, owned ‘a very ancient deed’ in which ‘Robert de Vale, Lord of Dale, where in his castle he resided’, granted lands in Angle to Stephen, son of Alexander.[[cite:cb27-fenton-dale]] Fenton also recorded that Sir William de Filbatch married Sarah, daughter of Robert de Vale of Dale.[[cite:cb27-fenton-dale]]",
        "## A Borough by the Haven",
        "Under the de Vales, Dale was more than a village. Fenton wrote that ‘in the time of De Vale, the ancient lord of the place, where he resided in his castle, it had the title of a borough, had a market and other privileges’.[[cite:cb27-fenton-dale]]",
        "The Royal Commission found the record behind this: in 1293 Robert de Vale received a grant of a weekly market and a yearly fair at his manor of Vale.[[cite:cb27-rcahmw-dale]] Lewis added that the holders of the old burgage plots kept the right to graze cattle on Dale Meadow after the lord had taken the hay.[[cite:f24b-lewis-dale]]",
        "## Dale Roads",
        "The castle looked over one of the best anchorages in the haven. George Owen, the Elizabethan historian of Pembrokeshire, wrote in 1595 that ‘Dale rode is a goodlye bay and a faire rode of great receipte, and one of the best rodes and bayes of all Milforde’.[[cite:cb27-fenton-dale]]",
        "Lewis said the same in his own day: Dale Roads gave good anchorage for small vessels, in two or three fathoms of water at low tide.[[cite:f24b-lewis-dale]] In the reign of Elizabeth blockhouses were built to guard the haven, and a chain is said to have been drawn across it from St Ann’s to Angle Point against the Armada.[[cite:f24b-lewis-dale]]",
        "## Henry Tudor Comes Home",
        "That fine anchorage brought the greatest day in Dale’s history. Henry Tudor sailed from the mouth of the Seine on 1 August 1485 with a few ships and about 2,000 men.[[cite:g39-evans-bosworth]] On 7 August he reached Milford Haven and landed at Dale, on the northern shore of the entrance to the haven.[[cite:g39-evans-bosworth]]",
        "He was 28 years old, and he was coming home to the land of his fathers.[[cite:g26-pcnp-millbay]] Henry knew that his descent from Cadwaladr and the kings of old would win him support in Wales, and he carried the red dragon on his banner.[[cite:g39-evans-bosworth]]",
        "From Dale he marched to Haverfordwest without meeting any resistance, gaining men on the way.[[cite:g39-evans-bosworth,g26-pcnp-millbay]] George Owen recorded that Henry built a chapel near the place where he landed.[[cite:cb27-fenton-dale]]",
        "Lewis wrote that Henry VII granted the burgesses of Dale their right to pasture on Dale Meadow, a gift from the king to the place where he had first set foot.[[cite:f24b-lewis-dale]]",
        "## Rhys ap Thomas and Mullock Bridge",
        "The man Henry most needed was Rhys ap Thomas of Carew: Fenton wrote that it was chiefly to the help of Sir Rhys and the leading men who joined him that Henry owed the crown.[[cite:cb27-fenton-dale,f24b-lewis-dale]] Rhys had sworn loyalty to Richard III and promised that Henry would land in Wales only ‘over my belly’.[[cite:g26-pcnp-millbay]]",
        "So the story goes that, to ease his conscience, Rhys lay down under Mullock bridge and let Henry and his men march over him.[[cite:g26-pcnp-millbay]] Fenton told it a little differently: ‘the gallant Sir Rhys ap Thomas, in order to fulfil an old prophecy importing that Henry must go to the crown over this illustrious Welshman’s back, condescended to crouch’ under the bridge’s arch.[[cite:cb27-fenton-dale]]",
        "Rhys then joined Henry with a well-trained band, and he helped him with his influence, his valour and his good sense at Bosworth.[[cite:f24b-lewis-dale,g26-pcnp-millbay]] Fenton wrote that many of the leading men of the country went with Sir Rhys and Henry to that battle.[[cite:cb27-fenton-dale]]",
        "## The Walters and Lucy Walter",
        "The de Vales were followed at Dale by the Walters of Roch and Rosemarket.[[cite:cb27-rcahmw-dale]] Cadw records that the Walter family owned Dale from about 1500 until 1669.[[cite:cb27-cadw-lb-dale]]",
        "Lucy Walter, the mother of the Duke of Monmouth, was one of that family.[[cite:cb27-rcahmw-dale]] Her portrait hung at Dale and passed with the house to the Paynters, who later took it to Portclew near Lamphey.[[cite:cb27-rcahmw-dale]]",
        "## Paynters, Allens and Lloyds",
        "In 1669 the Walters sold Dale to David Paynter of Broomhill. In 1705 it passed to his son-in-law William Allen of Gelliswick, and in 1767 to John Lloyd of Mabws in Cardiganshire, whose descendants, the Lloyd-Philipps family, have held it since.[[cite:cb27-cadw-lb-dale]]",
        "Fenton called the house ‘a handsome mansion belonging to John Lloyd of Mabus in Cardiganshire, Esq. by marriage with Miss Allen, the heiress of this house’.[[cite:cb27-fenton-dale]] A William Allen also first raised the lighthouses on St Ann’s Head in 1712, under a Crown lease of ninety-nine years.[[cite:f24b-lewis-dale]] Fenton noted the church beside the castle as ‘a neat building close to it’, and Lewis recorded that St James’s church was rebuilt in 1761 at the sole cost of John Allen, who also gave it a marble font.[[cite:cb27-fenton-dale,f24b-lewis-dale]]",
        "By 1849 Lewis could call Dale Castle an embattled house with two wings joined by round towers, ‘one of the finest castellated mansions in the county’.[[cite:f24b-lewis-dale]] A view by John Fenton of about 1810 shows a square block with battlements and small domes at the corners.[[cite:cb27-cadw-lb-dale]] About 1910 Rhodri Lloyd-Philipps remodelled the house, apparently to his own designs.[[cite:cb27-cadw-lb-dale]]",
        "## The Old Castle",
        "The remains of the medieval castle stand just south-west of the present house.[[cite:cb27-cadw-lb-daleold]] When the Royal Commission came on 21 September 1920 it found that ‘the only ancient portion is the south wing’, and that ‘the lower storey has a plain vault’.[[cite:cb27-rcahmw-dale]]",
        "Old pictures show how it changed. A view of about 1810 shows a small rectangular tower with battlements; by 1857 a range with a hipped roof had been added to the west; and in the 1880s it was still complete.[[cite:cb27-cadw-lb-daleold]]",
        "About 1910, when the main house was remodelled, the old castle seems to have been lowered and unroofed, its back walls taken away, and the rest made part of the forecourt walls.[[cite:cb27-cadw-lb-daleold]] It still keeps a whole basement under a large curved stone vault, with three recesses in its south wall, and part of its ground floor.[[cite:cb27-cadw-lb-daleold]]",
        "## Great Castle Head",
        "Close by stands another stronghold of a very different kind. Great Castle Head is a promontory fort defended by two ramparts and three ditches, where flints have been found.[[cite:cb27-rcahmw-dale]]",
        "## Seeing It Today",
        "The house still stands on its rise above the village, facing south over the bay.[[cite:cb27-cadw-lb-dale]] When I stand on the shore at Dale, I picture Henry Tudor’s few ships coming in that August day in 1485, and the march from here to Bosworth that put a Welshman on the throne.[[cite:g39-evans-bosworth,g26-pcnp-millbay]]",
        "## More to Read",
        "-> place-dale.html | Mill Bay, where Henry Tudor landed",
        "-> person-harri-tudur.html | Henry Tudor",
        "-> person-rhys-ap-thomas.html | Rhys ap Thomas",
        "-> event-victory-at-bosworth.html | The victory at Bosworth",
        "-> place-carew-castle.html | Carew Castle",
        "-> place-cresswell-castle.html | Cresswell Castle",
    ],
    cy=[
        "Plasty castellog ar dir yn codi ychydig i’r gorllewin o bentref Dale, ger ceg aber Aberdaugleddau, yw Castell Dale, gydag olion bach castell neu dŵr-dŷ canoloesol wrth ei ochr.[[cite:cb27-cadw-lb-dale,cb27-cadw-lb-daleold]] Mae Cadw yn cofnodi bod yr hen gastell yn eiddo i deulu de Vale o tua 1131 hyd tua 1300, ‘ac yna i hynafiaid llinach y Tuduriaid’.[[cite:cb27-cadw-lb-daleold]]",
        "|| Lleoliad | Ar dir yn codi i’r gorllewin o bentref Dale, yn wynebu’r de, ar lan ogleddol ceg Aberdaugleddau[[cite:cb27-cadw-lb-dale,g39-evans-bosworth]]",
        "|| Math | Castell neu dŵr-dŷ canoloesol, yn rhan o flaengwrt plasty diweddarach erbyn hyn[[cite:cb27-cadw-lb-daleold]]",
        "|| Arglwyddi | Teulu de Vale, tua 1131 hyd tua 1300; wedyn teuluoedd Walter, Paynter, Allen a Lloyd[[cite:cb27-cadw-lb-daleold,cb27-cadw-lb-dale]]",
        "|| Gwarchodaeth | Mae’r plasty ac olion yr hen gastell ill dau’n adeiladau rhestredig, Gradd II[[cite:cb27-cadw-lb-dale,cb27-cadw-lb-daleold]]",
        "## Arglwyddi Vale",
        "Credai’r Comisiwn Brenhinol mai Vale, nid Dale, oedd enw cyntaf y lle, ar ôl teulu marchogol yn Sir Benfro’r Oesoedd Canol.[[cite:cb27-rcahmw-dale]] Cytunai Samuel Lewis y credid bod Dale yn cael ei enw gan De Vale, un o’i hen arglwyddi.[[cite:f24b-lewis-dale]]",
        "Estynnai’r teulu y tu hwnt i Gymru. Roedd aelod cynharach, Robert fitz Richard de Valle, yn un o ddilynwyr Strongbow a sefydlodd leiandy yn Timolin yn Swydd Kildare tua 1200.[[cite:cb27-rcahmw-dale]]",
        "Roedd Richard Fenton, hanesydd Sir Benfro, yn berchen ar ‘weithred hynafol iawn’ lle rhoddodd ‘Robert de Vale, Arglwydd Dale, lle y trigai yn ei gastell’, diroedd yn Angle i Stephen, mab Alexander.[[cite:cb27-fenton-dale]] Cofnododd Fenton hefyd i Syr William de Filbatch briodi Sarah, merch Robert de Vale o Dale.[[cite:cb27-fenton-dale]]",
        "## Bwrdeistref ar Lan yr Aber",
        "Dan y de Valeiaid, roedd Dale yn fwy na phentref. Ysgrifennodd Fenton fod iddo ‘yn amser De Vale, hen arglwydd y lle, lle y trigai yn ei gastell, deitl bwrdeistref, marchnad a breintiau eraill’.[[cite:cb27-fenton-dale]]",
        "Cafodd y Comisiwn Brenhinol y cofnod y tu ôl i hyn: yn 1293 cafodd Robert de Vale hawl i farchnad wythnosol a ffair flynyddol yn ei faenor yn Vale.[[cite:cb27-rcahmw-dale]] Ychwanegodd Lewis fod deiliaid yr hen leiniau bwrdais yn cadw’r hawl i bori gwartheg ar Dale Meadow wedi i’r arglwydd gymryd y gwair.[[cite:f24b-lewis-dale]]",
        "## Dale Roads",
        "Edrychai’r castell dros un o’r angorfeydd gorau yn yr aber. Ysgrifennodd George Owen, hanesydd Sir Benfro yn oes Elisabeth, yn 1595 fod ‘Dale rode is a goodlye bay and a faire rode of great receipte, and one of the best rodes and bayes of all Milforde’.[[cite:cb27-fenton-dale]]",
        "Dywedai Lewis yr un peth yn ei ddydd ei hun: rhoddai Dale Roads angorfa dda i longau bychain, mewn dwy neu dri gwryd o ddŵr ar drai.[[cite:f24b-lewis-dale]] Yn oes Elisabeth codwyd blocdai i warchod yr aber, a dywedir i gadwyn gael ei thynnu ar ei thraws o St Ann’s i Angle Point rhag yr Armada.[[cite:f24b-lewis-dale]]",
        "## Harri Tudur yn Dod Adref",
        "Daeth yr angorfa wych honno â’r dydd mwyaf yn hanes Dale. Hwyliodd Harri Tudur o geg afon Seine ar 1 Awst 1485 gydag ychydig longau a thua 2,000 o wŷr.[[cite:g39-evans-bosworth]] Ar 7 Awst cyrhaeddodd Aberdaugleddau a glanio yn Dale, ar lan ogleddol ceg yr aber.[[cite:g39-evans-bosworth]]",
        "Roedd yn 28 oed, ac roedd yn dod adref i wlad ei dadau.[[cite:g26-pcnp-millbay]] Gwyddai Harri y byddai ei dras o Gadwaladr a’r hen frenhinoedd yn ennill cefnogaeth iddo yng Nghymru, a chariai’r ddraig goch ar ei faner.[[cite:g39-evans-bosworth]]",
        "O Dale gorymdeithiodd i Hwlffordd heb gyfarfod â dim gwrthwynebiad, gan ennill gwŷr ar y ffordd.[[cite:g39-evans-bosworth,g26-pcnp-millbay]] Cofnododd George Owen i Harri godi capel ger y man lle glaniodd.[[cite:cb27-fenton-dale]]",
        "Ysgrifennodd Lewis mai Harri VII a roddodd i fwrdeisiaid Dale eu hawl i bori ar Dale Meadow, rhodd gan y brenin i’r lle y rhoes ei droed arno gyntaf.[[cite:f24b-lewis-dale]]",
        "## Rhys ap Thomas a Phont Mullock",
        "Y gŵr yr oedd ar Harri ei angen fwyaf oedd Rhys ap Thomas o Gaeriw: ysgrifennodd Fenton mai i gymorth Syr Rhys a’r prif wŷr a ymunodd ag ef yn bennaf y bu Harri’n ddyledus am y goron.[[cite:cb27-fenton-dale,f24b-lewis-dale]] Roedd Rhys wedi tyngu llw i Richard III ac addo na laniai Harri yng Nghymru ond ‘dros fy mol’.[[cite:g26-pcnp-millbay]]",
        "Felly, medd yr hanes, i esmwytho’i gydwybod, gorweddodd Rhys dan bont Mullock a gadael i Harri a’i wŷr gerdded drosto.[[cite:g26-pcnp-millbay]] Adroddodd Fenton yr hanes ychydig yn wahanol: ‘i’r dewr Syr Rhys ap Thomas, er mwyn cyflawni hen broffwydoliaeth y byddai Harri’n mynd at y goron dros gefn y Cymro enwog hwn, ymostwng i gyrcydu’ dan fwa’r bont.[[cite:cb27-fenton-dale]]",
        "Yna ymunodd Rhys â Harri gyda mintai ddisgybledig, a’i helpu â’i ddylanwad, ei ddewrder a’i ddoethineb yn Bosworth.[[cite:f24b-lewis-dale,g26-pcnp-millbay]] Ysgrifennodd Fenton fod llawer o brif wŷr y wlad wedi mynd gyda Syr Rhys a Harri i’r frwydr honno.[[cite:cb27-fenton-dale]]",
        "## Teulu Walter a Lucy Walter",
        "Dilynwyd y de Valeiaid yn Dale gan deulu Walter o’r Garn a Rhosmarch.[[cite:cb27-rcahmw-dale]] Mae Cadw yn cofnodi bod teulu Walter yn berchen ar Dale o tua 1500 hyd 1669.[[cite:cb27-cadw-lb-dale]]",
        "Roedd Lucy Walter, mam Dug Mynwy, yn un o’r teulu hwnnw.[[cite:cb27-rcahmw-dale]] Crogai ei phortread yn Dale ac aeth gyda’r tŷ i’r Paynteriaid, a aeth ag ef yn ddiweddarach i Portclew ger Llandyfái.[[cite:cb27-rcahmw-dale]]",
        "## Paynter, Allen a Lloyd",
        "Yn 1669 gwerthodd teulu Walter Dale i David Paynter o Broomhill. Yn 1705 aeth i’w fab-yng-nghyfraith William Allen o Gelliswick, ac yn 1767 i John Lloyd o Fabws yng Ngheredigion, ac mae ei ddisgynyddion, teulu Lloyd-Philipps, wedi’i ddal byth oddi ar hynny.[[cite:cb27-cadw-lb-dale]]",
        "Galwodd Fenton y tŷ yn ‘blasty hardd sy’n eiddo i John Lloyd o Fabws yng Ngheredigion, Ysw., drwy briodas â Miss Allen, aeres y tŷ hwn’.[[cite:cb27-fenton-dale]] William Allen hefyd a gododd y goleudai cyntaf ar Benrhyn St Ann’s yn 1712, dan brydles gan y Goron am naw deg naw o flynyddoedd.[[cite:f24b-lewis-dale]] Nododd Fenton yr eglwys wrth y castell fel ‘adeilad taclus yn agos ato’, a chofnododd Lewis i eglwys Sant Iago gael ei hailgodi yn 1761 ar gost John Allen yn unig, a roddodd fedyddfaen marmor iddi hefyd.[[cite:cb27-fenton-dale,f24b-lewis-dale]]",
        "Erbyn 1849 gallai Lewis alw Castell Dale yn dŷ â bylchfuriau a dwy adain wedi’u cysylltu gan dyrau crwn, ‘un o’r plastai castellog gorau yn y sir’.[[cite:f24b-lewis-dale]] Mae llun gan John Fenton tua 1810 yn dangos bloc sgwâr â bylchfuriau a chromennau bach ar y corneli.[[cite:cb27-cadw-lb-dale]] Tua 1910 ailwampiodd Rhodri Lloyd-Philipps y tŷ, i’w gynlluniau ei hun yn ôl pob golwg.[[cite:cb27-cadw-lb-dale]]",
        "## Yr Hen Gastell",
        "Saif olion y castell canoloesol ychydig i’r de-orllewin o’r tŷ presennol.[[cite:cb27-cadw-lb-daleold]] Pan ddaeth y Comisiwn Brenhinol ar 21 Medi 1920 cafodd mai ‘yr adain ddeheuol yw’r unig ran hynafol’, a bod ‘cromen blaen i’r llawr isaf’.[[cite:cb27-rcahmw-dale]]",
        "Dengys hen luniau sut y newidiodd. Mae llun tua 1810 yn dangos tŵr petryal bach â bylchfuriau; erbyn 1857 roedd rhes â tho talcen-clun wedi’i hychwanegu i’r gorllewin; ac yn yr 1880au roedd yn gyflawn o hyd.[[cite:cb27-cadw-lb-daleold]]",
        "Tua 1910, pan ailwampiwyd y prif dŷ, ymddengys i’r hen gastell gael ei ostwng a cholli ei do, ei furiau cefn eu tynnu ymaith, a’r gweddill ei wneud yn rhan o furiau’r blaengwrt.[[cite:cb27-cadw-lb-daleold]] Mae’n cadw islawr cyfan dan gromen garreg fawr grom o hyd, gyda thair cilfach yn ei fur deheuol, a rhan o’i lawr daear.[[cite:cb27-cadw-lb-daleold]]",
        "## Great Castle Head",
        "Gerllaw saif amddiffynfa o fath gwahanol iawn. Caer bentir yw Great Castle Head, wedi’i hamddiffyn gan ddau ragfur a thair ffos, lle cafwyd callestr.[[cite:cb27-rcahmw-dale]]",
        "## Ei Weld Heddiw",
        "Saif y tŷ o hyd ar ei godiad uwchben y pentref, yn wynebu’r de dros y bae.[[cite:cb27-cadw-lb-dale]] Pan fyddaf yn sefyll ar y lan yn Dale, rwy’n dychmygu ychydig longau Harri Tudur yn dod i mewn y diwrnod hwnnw ym mis Awst 1485, a’r ymdaith oddi yma i Bosworth a roes Gymro ar yr orsedd.[[cite:g39-evans-bosworth,g26-pcnp-millbay]]",
        "## Rhagor i’w Ddarllen",
        "-> place-dale.html | Mill Bay, lle glaniodd Harri Tudur",
        "-> person-harri-tudur.html | Harri Tudur",
        "-> person-rhys-ap-thomas.html | Rhys ap Thomas",
        "-> event-victory-at-bosworth.html | Y fuddugoliaeth yn Bosworth",
        "-> place-carew-castle.html | Castell Caeriw",
        "-> place-cresswell-castle.html | Castell Cresswell",
    ],
)

LONG["dinerth-castle"] = dict(
    en=[
        "Dinerth Castle, now called Castell Allt Craig-Arth, is an earthwork castle on a narrow, steep-sided ridge above the meeting of the Arth and Erthig streams in Ceredigion.[[cite:cb27-cadw-dinerth,cb27-gh-dinerth]] For a hundred years it changed hands again and again, as the princes of Gwynedd and of Deheubarth fought to win Ceredigion back from the Normans and then to hold it.[[cite:cb27-brut-dinerth,cb27-lloyd-dinerth]]",
        "|| Stands | In a wood in the community of Dyffryn Arth, inland from Aberarth[[cite:cb27-cadw-dinerth,cb27-lewis-arth]]",
        "|| Kind | A motte and bailey castle on a promontory[[cite:cb27-cadw-dinerth,cb27-gh-dinerth]]",
        "|| Recorded | 1136, 1158, 1199, 1203 and 1207 in Brut y Tywysogion[[cite:cb27-brut-dinerth]]",
        "|| Size | About 90 metres east to west and at most 24 metres wide; the main mound about 8 metres high[[cite:cb27-gh-dinerth,cb27-cadw-dinerth]]",
        "|| Protected | Scheduled monument CD092, since 16 September 1949[[cite:cb27-cadw-dinerth]]",
        "## A Stronghold Above the Arth",
        "The castle sits on a promontory with steep slopes falling to the streams on three sides.[[cite:cb27-cadw-dinerth]] An older account by the castle historian D. J. C. King, quoted by Gatehouse, calls it ‘a strong confluence site, a type very common in Cardiganshire’.[[cite:cb27-gh-dinerth]]",
        "The same account says the Arth valley here is ‘exceptionally formidable, with a headlong scarp about 60 ft. high, almost a cliff’, and that the narrow ridge is about 30 yards across on top.[[cite:cb27-gh-dinerth]] Only on the east, where the ridge opens onto a small plain, could an enemy come near on level ground.[[cite:cb27-gh-dinerth]]",
        "## The Mounds and the Ramparts",
        "That open east side was closed by a double bank and ditch. Cadw measured the inner bank at about 6.5 metres above the ditch and 3.5 metres above the ground inside.[[cite:cb27-cadw-dinerth]] The entrance runs straight through the two banks at their north end, and there may have been a second way in at the west.[[cite:cb27-cadw-dinerth]]",
        "Inside, two steep, flat-topped mounds rise on the north side.[[cite:cb27-gh-dinerth]] Cadw describes the motte as partly natural, oval, about 8 metres high and about 11 metres across at its widest, with a second mound to the west.[[cite:cb27-cadw-dinerth]] Coflein’s survey found a near-rectangular summit about 10 metres across on the first mound, presumably for a tower.[[cite:cb27-gh-dinerth]]",
        "South of the mounds are ledges or platforms, probably the sites of the buildings of the castle court, a hall among them.[[cite:cb27-gh-dinerth]]",
        "## Ceredigion and the Normans",
        "In 1110 Gilbert fitz Richard took the whole of the four cantrefs of Ceredigion and built castles to secure them.[[cite:cb27-lloyd-dinerth]] In the years after his conquest the land filled with castles: Walter de Bec had one in Geneu’r Glyn, Richard de la Mare another in the centre of the county, and others were raised at Ystrad Meurig, Peithyll and Blaen Porth.[[cite:cb24-lloyd-caerwedros]] Lloyd judged that in the quarter of a century after Gilbert’s conquest no part of Wales more truly earned the title ‘a land of castles’ than Ceredigion.[[cite:cb24-lloyd-caerwedros]]",
        "Dinerth was one of these strongholds. Lloyd thought it stood ‘possibly near Llanbadarn Trefeglwys’, the parish on the river Arth.[[cite:cb27-lloyd-dinerth,cb27-lewis-arth]]",
        "## Two Brave Lions, 1136",
        "King Henry I died in Normandy on 1 December 1135, and Stephen took the crown.[[cite:b3f-brut-1136]] In 1136 Owain and Cadwaladr, the sons of Gruffudd ap Cynan, led a great army into Ceredigion.[[cite:b3f-brut-1136,f5c-lloyd2-1136]]",
        "The chronicler of Llanbadarn hailed them as ‘two bold lions, virtuous, fearless and wise, who guard the churches and their indwellers, defend the poor and overcome their enemies’.[[cite:f5c-lloyd2-1136]]",
        "With Hywel ap Maredudd and Madog ab Idnerth, they ‘burned the castle of Rickert de la Mere, and the castle of Dinerth, and the castle of Caerwedros; and afterwards they returned home’.[[cite:cb27-brut-dinerth]]",
        "## Crug Mawr",
        "About Michaelmas they came again, joined by Gruffudd ap Rhys of Deheubarth and many hundreds of well-armed horsemen.[[cite:f5c-lloyd2-1136]] At Crug Mawr, two miles out of Cardigan, they won ‘a signal victory’; the enemy were chased to the Teifi, the bridge broke, and many were drowned.[[cite:f5c-lloyd2-1136]] The chronicle puts the Welsh host at about six thousand foot and two thousand one hundred mailed horsemen, and says the Flemings, Normans and marchers lost about three thousand men.[[cite:b3f-brut-1136]]",
        "The burning of Dinerth was part of that great year, when the Normans’ hold on Ceredigion was broken.[[cite:b3f-brut-1136,f5c-lloyd2-1136]]",
        "## Earl Roger’s Garrisons, 1158",
        "In the 1150s Dinerth was one of the castles of Rhys ap Gruffudd, the Lord Rhys.[[cite:cb27-lloyd-dinerth]] But in June 1158 Earl Roger of Hertford, of the Clare family, came to claim his father’s inheritance after twenty-two years.[[cite:g1b-ein-lloyd506]]",
        "The chronicle says that ‘the day following the calends of June, he stored that castle’ of Ystrad Meurig, ‘the castle of Humfrey, the castle of Aberdovey, the castle of Dineir, and the castle of Rhystud’.[[cite:cb27-brut-dinerth]] Lloyd calls these the castles ‘so lately held by Rhys’.[[cite:cb27-lloyd-dinerth]]",
        "The new order was not readily accepted. Rhys’s nephew Einion ab Anarawd destroyed Castell Hywel and slew its garrison.[[cite:g1b-ein-lloyd506]] Rhys himself took up arms again against Walter Clifford and Earl Roger, until King Henry II came west with banners flying and Rhys made peace; the king crossed to the Continent on 14 August.[[cite:g1b-ein-lloyd506]]",
        "## The Lord Rhys Wins It Back",
        "In 1163, when Rhys saw that King Henry kept none of his promises, ‘he manfully entered the territory of Roger, earl of Clare’.[[cite:cb27-brut-1163]] He burned the castles of Aber Rheidol and of the son of Gwynion, ‘and reconquered a second time the whole of Ceredigion’.[[cite:cb27-brut-1163]] From then on Dinerth lay in the lands of the Lord Rhys.[[cite:cb27-brut-1163,cb27-lloyd-dinerth]]",
        "## The Sons of the Lord Rhys",
        "The Lord Rhys died in 1197. His son Gruffudd ap Rhys then won from his brother Maelgwn all Ceredigion except the castles of Cardigan and Ystrad Meurig.[[cite:cb27-lloyd-dinerth]]",
        "The chronicle shows that Gruffudd had built a castle at Dinerth, for in 1199 ‘Maelgwn, son of Rhys, got possession of the castle of Dineirth, which Gruffudd, son of Rhys, had built’.[[cite:cb27-brut-dinerth]] Lloyd called it Maelgwn’s ‘solitary triumph at Dineirth in Ceredigion’ in that year.[[cite:cb27-lloyd-dinerth]]",
        "Maelgwn then made the castle his own. Under 1203 the chronicle says: ‘At the same time Maelgwn, son of Rhys, completed the castle of Dinerth’.[[cite:cb27-brut-dinerth]] So the castle that one son of the Lord Rhys had built, another son finished.[[cite:cb27-brut-dinerth]]",
        "## Llywelyn Comes South",
        "In 1208 Llywelyn ab Iorwerth, prince of Gwynedd, took southern Powys and turned towards Ceredigion.[[cite:cb27-lloyd-dinerth]] Maelgwn razed the castle of Ystrad Meurig to the ground, ‘and burned Dineirth and Aberystwyth’.[[cite:cb27-brut-dinerth]]",
        "‘But Llywelyn did not desist from his purpose; for he came to Aberystwyth and repaired it.’[[cite:cb27-brut-dinerth]] He held the land as far as the Ystwyth and gave the country between the Ystwyth and the Aeron to the sons of Gruffudd ap Rhys.[[cite:cb27-lloyd-dinerth]]",
        "That is the last that the chronicle tells of Dinerth. Coflein’s record notes its end in 1207–8.[[cite:cb27-brut-dinerth,cb27-gh-dinerth]]",
        "## The Valley of the Arth",
        "Samuel Lewis described Llanbadarn Trefeglwys as lying on the river Arth and on the road from Aberystwyth to Lampeter, with 1,045 inhabitants and ‘a very old plain building’ for its church of St Padarn.[[cite:cb27-lewis-arth]] Its church had been one of the prebends of the old collegiate church of Llanddewi Brefi.[[cite:cb27-lewis-arth]]",
        "Downstream, Llanddewi Aberarth takes its name from its church of St David and from its place at the mouth of the little river Arth, ‘which here discharges its waters into the bay of Cardigan’, and its higher ground gives wide views across the open bay.[[cite:cb27-lewis-arth]]",
        "## Seeing It Today",
        "The castle lies in a wood, and its banks and mounds lie among the trees.[[cite:cb27-cadw-dinerth,cb27-gh-dinerth]] When I picture it, I see Owain and Cadwaladr’s men at its gate in 1136, Earl Roger’s garrison in 1158, and the sons of the Lord Rhys building and holding it for Deheubarth.[[cite:cb27-brut-dinerth,cb27-lloyd-dinerth]]",
        "## More to Read",
        "-> place-castell-caer-wedros.html | Castell Caer Wedros",
        "-> battle-crug-mawr.html | The battle of Crug Mawr",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "-> place-aberystwyth-castle.html | Aberystwyth Castle",
        "-> battle-einion-ab-anarawd-takes-humphreys-castle.html | Einion ab Anarawd takes Humphrey’s Castle",
    ],
    cy=[
        "Castell pridd ar grib gul, serth uwchben cymer nentydd Arth ac Erthig yng Ngheredigion yw Castell Dinerth, a elwir heddiw yn Gastell Allt Craig Arth.[[cite:cb27-cadw-dinerth,cb27-gh-dinerth]] Am gan mlynedd newidiodd ddwylo dro ar ôl tro, wrth i dywysogion Gwynedd a Deheubarth ymladd i ennill Ceredigion yn ôl oddi ar y Normaniaid ac yna i’w dal.[[cite:cb27-brut-dinerth,cb27-lloyd-dinerth]]",
        "|| Lleoliad | Mewn coedwig yng nghymuned Dyffryn Arth, i’r tir o Aberarth[[cite:cb27-cadw-dinerth,cb27-lewis-arth]]",
        "|| Math | Castell mwnt a beili ar bentir[[cite:cb27-cadw-dinerth,cb27-gh-dinerth]]",
        "|| Cofnodwyd | 1136, 1158, 1199, 1203 a 1207 ym Mrut y Tywysogion[[cite:cb27-brut-dinerth]]",
        "|| Maint | Tua 90 metr o’r dwyrain i’r gorllewin a 24 metr o led ar y mwyaf; y prif dwmpath tua 8 metr o uchder[[cite:cb27-gh-dinerth,cb27-cadw-dinerth]]",
        "|| Gwarchodaeth | Heneb gofrestredig CD092, ers 16 Medi 1949[[cite:cb27-cadw-dinerth]]",
        "## Amddiffynfa uwchben yr Arth",
        "Saif y castell ar bentir gyda llethrau serth yn disgyn at y nentydd ar dair ochr.[[cite:cb27-cadw-dinerth]] Mae disgrifiad hŷn gan hanesydd y cestyll D. J. C. King, a ddyfynnir gan Gatehouse, yn ei alw’n ‘safle cymer cryf, math cyffredin iawn yng Ngheredigion’.[[cite:cb27-gh-dinerth]]",
        "Dywed yr un disgrifiad fod dyffryn Arth yma ‘yn arbennig o arswydus, gyda llethr syth tua 60 troedfedd o uchder, bron yn glogwyn’, a bod y grib gul tua 30 llath ar draws ar ei phen.[[cite:cb27-gh-dinerth]] Dim ond ar y dwyrain, lle mae’r grib yn agor ar wastad bach, y gallai gelyn ddod yn agos ar dir gwastad.[[cite:cb27-gh-dinerth]]",
        "## Y Twmpathau a’r Rhagfuriau",
        "Caewyd yr ochr ddwyreiniol agored honno gan glawdd a ffos ddwbl. Mesurodd Cadw y clawdd mewnol yn tua 6.5 metr uwchlaw’r ffos a 3.5 metr uwchlaw’r tir y tu mewn.[[cite:cb27-cadw-dinerth]] Mae’r fynedfa’n rhedeg yn syth drwy’r ddau glawdd yn eu pen gogleddol, ac efallai bod ail ffordd i mewn yn y gorllewin.[[cite:cb27-cadw-dinerth]]",
        "Y tu mewn, mae dau dwmpath serth pen-gwastad yn codi ar yr ochr ogleddol.[[cite:cb27-gh-dinerth]] Disgrifia Cadw y mwnt yn rhannol naturiol, yn hirgrwn, tua 8 metr o uchder a thua 11 metr ar draws ar ei letaf, gydag ail dwmpath i’r gorllewin.[[cite:cb27-cadw-dinerth]] Cafodd arolwg Coflein gopa bron yn betryal tua 10 metr ar draws ar y twmpath cyntaf, i dŵr mae’n debyg.[[cite:cb27-gh-dinerth]]",
        "I’r de o’r twmpathau mae silffoedd neu lwyfannau, safleoedd adeiladau cwrt y castell yn ôl pob tebyg, a neuadd yn eu plith.[[cite:cb27-gh-dinerth]]",
        "## Ceredigion a’r Normaniaid",
        "Yn 1110 cymerodd Gilbert fitz Richard holl bedwar cantref Ceredigion a chodi cestyll i’w diogelu.[[cite:cb27-lloyd-dinerth]] Yn y blynyddoedd wedi ei oresgyniad llanwyd y wlad â chestyll: roedd gan Walter de Bec un yng Ngenau’r Glyn, Richard de la Mare un arall yng nghanol y sir, a chodwyd eraill yn Ystrad Meurig, Peithyll a Blaen-porth.[[cite:cb24-lloyd-caerwedros]] Barnai Lloyd nad oedd unrhyw ran o Gymru, yn y chwarter canrif wedi goresgyniad Gilbert, yn haeddu’r teitl ‘gwlad y cestyll’ yn well na Cheredigion.[[cite:cb24-lloyd-caerwedros]]",
        "Roedd Dinerth yn un o’r amddiffynfeydd hyn. Credai Lloyd ei fod yn sefyll ‘ger Llanbadarn Trefeglwys efallai’, y plwyf ar afon Arth.[[cite:cb27-lloyd-dinerth,cb27-lewis-arth]]",
        "## Dau Lew Dewr, 1136",
        "Bu farw’r Brenin Harri I yn Normandi ar 1 Rhagfyr 1135, a chymerodd Steffan y goron.[[cite:b3f-brut-1136]] Yn 1136 arweiniodd Owain a Chadwaladr, meibion Gruffudd ap Cynan, fyddin fawr i Geredigion.[[cite:b3f-brut-1136,f5c-lloyd2-1136]]",
        "Canmolodd croniclydd Llanbadarn hwy fel ‘dau lew beiddgar, rhinweddol, di-ofn a doeth, sy’n gwarchod yr eglwysi a’u trigolion, yn amddiffyn y tlodion ac yn gorchfygu eu gelynion’.[[cite:f5c-lloyd2-1136]]",
        "Gyda Hywel ap Maredudd a Madog ab Idnerth, ‘llosgasant gastell Richard de la Mare, a chastell Dinerth, a chastell Caerwedros; ac wedi hynny dychwelasant adref’.[[cite:cb27-brut-dinerth]]",
        "## Crug Mawr",
        "Tua Gŵyl Fihangel daethant eto, gyda Gruffudd ap Rhys o Ddeheubarth a channoedd lawer o farchogion arfog.[[cite:f5c-lloyd2-1136]] Yng Nghrug Mawr, ddwy filltir o Aberteifi, enillasant ‘fuddugoliaeth nodedig’; ymlidiwyd y gelyn at y Teifi, torrodd y bont, a boddwyd llawer.[[cite:f5c-lloyd2-1136]] Rhydd y cronicl lu’r Cymry yn tua chwe mil o wŷr traed a dwy fil a chant o farchogion mewn llurigau, a dywed i’r Fflemingiaid, y Normaniaid a’r Mers golli tua thair mil o wŷr.[[cite:b3f-brut-1136]]",
        "Roedd llosgi Dinerth yn rhan o’r flwyddyn fawr honno, pan dorrwyd gafael y Normaniaid ar Geredigion.[[cite:b3f-brut-1136,f5c-lloyd2-1136]]",
        "## Gwarchodluoedd yr Iarll Roger, 1158",
        "Yn y 1150au roedd Dinerth yn un o gestyll Rhys ap Gruffudd, yr Arglwydd Rhys.[[cite:cb27-lloyd-dinerth]] Ond ym Mehefin 1158 daeth yr Iarll Roger o Hertford, o deulu Clare, i hawlio etifeddiaeth ei dad ar ôl dwy flynedd ar hugain.[[cite:g1b-ein-lloyd506]]",
        "Dywed y cronicl iddo ‘drannoeth wedi calan Mehefin’ gadarnhau castell Ystrad Meurig, ‘castell Hwmffre, castell Aberdyfi, castell Dineir a chastell Rhystud’.[[cite:cb27-brut-dinerth]] Geilw Lloyd y rhain yn gestyll ‘a ddaliasai Rhys mor ddiweddar’.[[cite:cb27-lloyd-dinerth]]",
        "Ni dderbyniwyd y drefn newydd yn rhwydd. Dinistriodd nai Rhys, Einion ab Anarawd, Gastell Hywel a lladd ei warchodlu.[[cite:g1b-ein-lloyd506]] Cododd Rhys ei hun arfau eto yn erbyn Walter Clifford a’r Iarll Roger, nes i’r Brenin Harri II ddod i’r gorllewin â’i faneri’n chwifio ac i Rhys wneud heddwch; croesodd y brenin i’r Cyfandir ar 14 Awst.[[cite:g1b-ein-lloyd506]]",
        "## Yr Arglwydd Rhys yn ei Ennill yn Ôl",
        "Yn 1163, pan welodd Rhys nad oedd y Brenin Harri yn cadw dim o’i addewidion, ‘aeth yn wrol i diriogaeth Roger, iarll Clare’.[[cite:cb27-brut-1163]] Llosgodd gestyll Aberrheidol a mab Gwynion, ‘ac ailoresgyn yr ail waith holl Geredigion’.[[cite:cb27-brut-1163]] O hynny ymlaen gorweddai Dinerth yn nhiroedd yr Arglwydd Rhys.[[cite:cb27-brut-1163,cb27-lloyd-dinerth]]",
        "## Meibion yr Arglwydd Rhys",
        "Bu farw’r Arglwydd Rhys yn 1197. Yna enillodd ei fab Gruffudd ap Rhys oddi ar ei frawd Maelgwn holl Geredigion ac eithrio cestyll Aberteifi ac Ystrad Meurig.[[cite:cb27-lloyd-dinerth]]",
        "Dengys y cronicl i Ruffudd fod wedi codi castell yn Ninerth, oherwydd yn 1199 ‘goresgynnodd Maelgwn ap Rhys gastell Dineirth, a adeiladasai Gruffudd ap Rhys’.[[cite:cb27-brut-dinerth]] Galwodd Lloyd hyn yn ‘fuddugoliaeth unig’ Maelgwn ‘yn Ninerth yng Ngheredigion’ y flwyddyn honno.[[cite:cb27-lloyd-dinerth]]",
        "Yna gwnaeth Maelgwn y castell yn eiddo iddo’i hun. Dan 1203 dywed y cronicl: ‘Yr un amser y gorffennodd Maelgwn ap Rhys gastell Dinerth’.[[cite:cb27-brut-dinerth]] Felly gorffennodd un o feibion yr Arglwydd Rhys y castell a gododd mab arall iddo.[[cite:cb27-brut-dinerth]]",
        "## Llywelyn yn Dod i’r De",
        "Yn 1208 cymerodd Llywelyn ab Iorwerth, tywysog Gwynedd, dde Powys a throi tua Cheredigion.[[cite:cb27-lloyd-dinerth]] Bwriodd Maelgwn gastell Ystrad Meurig i’r llawr, ‘a llosgi Dineirth ac Aberystwyth’.[[cite:cb27-brut-dinerth]]",
        "‘Ac nid ymataliodd Llywelyn; canys daeth i Aberystwyth a’i hatgyweirio.’[[cite:cb27-brut-dinerth]] Daliodd y tir hyd afon Ystwyth a rhoi’r wlad rhwng Ystwyth ac Aeron i feibion Gruffudd ap Rhys.[[cite:cb27-lloyd-dinerth]]",
        "Dyna’r olaf a ddywed y cronicl am Ddinerth. Mae cofnod Coflein yn nodi ei ddiwedd yn 1207–8.[[cite:cb27-brut-dinerth,cb27-gh-dinerth]]",
        "## Dyffryn Arth",
        "Disgrifiodd Samuel Lewis Lanbadarn Trefeglwys yn gorwedd ar afon Arth ac ar y ffordd o Aberystwyth i Lanbedr Pont Steffan, gyda 1,045 o drigolion ac ‘adeilad plaen hen iawn’ yn eglwys i Sant Padarn.[[cite:cb27-lewis-arth]] Bu ei heglwys yn un o brebendau hen eglwys golegol Llanddewi Brefi.[[cite:cb27-lewis-arth]]",
        "I lawr yr afon, cymer Llanddewi Aberarth ei enw o’i eglwys i Ddewi Sant ac o’i safle wrth aber afon fach Arth, ‘sy’n arllwys ei dyfroedd yma i fae Ceredigion’, ac mae ei thir uwch yn rhoi golygfeydd eang dros y bae agored.[[cite:cb27-lewis-arth]]",
        "## Ei Weld Heddiw",
        "Saif y castell mewn coedwig, ac mae ei gloddiau a’i dwmpathau’n gorwedd ymhlith y coed.[[cite:cb27-cadw-dinerth,cb27-gh-dinerth]] Pan fyddaf yn ei ddychmygu, rwy’n gweld gwŷr Owain a Chadwaladr wrth ei borth yn 1136, gwarchodlu’r Iarll Roger yn 1158, a meibion yr Arglwydd Rhys yn ei godi a’i ddal dros Ddeheubarth.[[cite:cb27-brut-dinerth,cb27-lloyd-dinerth]]",
        "## Rhagor i’w Ddarllen",
        "-> place-castell-caer-wedros.html | Castell Caer Wedros",
        "-> battle-crug-mawr.html | Brwydr Crug Mawr",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> place-aberystwyth-castle.html | Castell Aberystwyth",
        "-> battle-einion-ab-anarawd-takes-humphreys-castle.html | Einion ab Anarawd yn cipio Castell Hwmffre",
    ],
)


PLACES = [
    ("crug-eryr-castle", "Crug Eryr Castle", "Castell Crugerydd", "medieval", 52.22544, -3.23478, "by 1188", "castle", "",
     "A mound-and-bailey castle of the Welsh lords of Maelienydd on a high spur west of New Radnor, named by Gerald of Wales in 1188.",
     "Castell mwnt a beili arglwyddi Cymreig Maelienydd ar grib uchel i’r gorllewin o Faesyfed Newydd, a enwyd gan Gerallt Gymro yn 1188."),
    ("castle-nimble", "Castle Nimble", "Castle Nimble", "medieval", 52.22791, -3.1027, "medieval", "castle", "",
     "A small, well-kept mound-and-bailey castle beside a stream in the parish of Old Radnor, in the Walton basin east of New Radnor.",
     "Castell mwnt a beili bach, wedi’i gadw’n dda, wrth nant ym mhlwyf Pencraig, ym masn Walton i’r dwyrain o Faesyfed Newydd."),
    ("cilwhybert-motte", "Cilwhybert Motte", "Mwnt Cilwhybert", "medieval", 51.93087, -3.43473, "medieval", "castle", "",
     "A steep castle mound of river boulders in the Tarell valley just west of Brecon, its moat still holding water.",
     "Twmpath castell serth o glogfeini afon yn nyffryn Tarell ychydig i’r gorllewin o Aberhonddu, a dŵr yn ei ffos o hyd."),
    ("cresswell-castle", "Cresswell Castle", "Castell Cresswell", "medieval", 51.72812, -4.82595, "1200s", "castle", "",
     "A fortified manor of Haverfordwest priory with four round corner towers at the head of the tidal Cresswell river, later a Barlow mansion.",
     "Maenor gaerog priordy Hwlffordd â phedwar tŵr crwn ar y corneli ym mhen llanw afon Cresswell, plasty’r Barlowiaid wedyn."),
    ("cymer-castle", "Cymer Castle", "Castell Cymer", "medieval", 52.75852, -3.8808, "1116", "castle", "",
     "The castle mound that Uchdryd ab Edwin raised in 1116 where the Wnion meets the Mawddach, the earliest surviving castle mound built by a Welsh lord.",
     "Y twmpath castell a gododd Uchdryd ab Edwin yn 1116 lle mae’r Wnion yn cwrdd â’r Fawddach, y twmpath castell cynharaf sydd wedi goroesi a godwyd gan arglwydd Cymreig."),
    ("dale-castle", "Dale Castle", "Castell Dale", "medieval", 51.70807, -5.17827, "c. 1131", "castle", "",
     "The de Vales’ castle by the mouth of Milford Haven, now part of a later mansion, near where Henry Tudor landed in 1485.",
     "Castell y de Valeiaid ger ceg Aberdaugleddau, yn rhan o blasty diweddarach bellach, ger y fan lle glaniodd Harri Tudur yn 1485."),
    ("dinerth-castle", "Dinerth Castle", "Castell Dinerth", "medieval", 52.23891, -4.20578, "before 1136", "castle", "",
     "A castle on a ridge above the Arth, burned by Owain and Cadwaladr in 1136, garrisoned by Earl Roger in 1158 and held by the sons of the Lord Rhys.",
     "Castell ar grib uwchben afon Arth, a losgwyd gan Owain a Chadwaladr yn 1136, a gafodd warchodlu’r Iarll Roger yn 1158 ac a ddaliwyd gan feibion yr Arglwydd Rhys."),
]

PHOTOS = {
    "crug-eryr-castle": ("Castell Crugerydd - geograph.org.uk - 3140009.jpg", "Castell Crugerydd, the castle of the lords of Maelienydd",
                         "Castell Crugerydd, castell arglwyddi Maelienydd", "Bill Nicholls, CC BY-SA 2.0"),
    "castle-nimble": ("Church of St Stephen, Old Radnor (geograph 4933463).jpg", "St Stephen’s church, Old Radnor, the parish of Castle Nimble",
                      "Eglwys Sant Steffan, Pencraig, plwyf Castle Nimble", "Alan Murray-Rust, CC BY-SA 2.0"),
    "cilwhybert-motte": ("Cilwhybert Motte - geograph.org.uk - 6840540.jpg", "Cilwhybert Motte in the Tarell valley",
                         "Mwnt Cilwhybert yn nyffryn Tarell", "Alan Hughes, CC BY-SA 2.0"),
    "cresswell-castle": ("Cresswell Castle in Pembrokeshire.jpg", "The ruins of Cresswell Castle by the Cresswell river",
                         "Adfeilion Castell Cresswell ger afon Cresswell", "Rob Lowe, CC BY-SA 2.0"),
    "cymer-castle": ("The Ruins of Cymer Abbey - geograph.org.uk - 3795241.jpg", "Cymer Abbey, built near the mound of Uchdryd’s castle",
                     "Abaty Cymer, a godwyd ger twmpath castell Uchdryd", "Jeff Buck, CC BY-SA 2.0"),
    "dale-castle": ("Dale Castle and village, Pembrokeshire - geograph.org.uk - 1841551.jpg", "Dale Castle and village",
                    "Castell a phentref Dale", "Jeremy Bolwell, CC BY-SA 2.0"),
    "dinerth-castle": ("St Padarn Church, Llanbadarn Trefeglwys - geograph.org.uk - 210027.jpg", "St Padarn’s church, Llanbadarn Trefeglwys, in the valley of the Arth",
                       "Eglwys Sant Padarn, Llanbadarn Trefeglwys, yn nyffryn Arth", "OLU, CC BY-SA 2.0"),
}
