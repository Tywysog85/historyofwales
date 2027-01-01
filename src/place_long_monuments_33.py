"""The fuller place pages, monuments of Wales, batch 17, part 33 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for three scheduled prehistoric monuments of Pencaer, the rocky
peninsula west of Fishguard in north Pembrokeshire: Trefflys Burial Chamber, known locally as Ffyst Samson (PE044),
Ffynnon Druidion Standing Stone (PE259) and Parc Hen Standing Stone (PE518). Page id
"ffyst-samson-and-the-stones-of-pencaer", pinned at Ffyst Samson.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night17.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given), and old printed accounts read on
archive.org, every figure checked against the page image: Richard Fenton, A Historical Tour through Pembrokeshire
(London, 1811), pp. 27-28; Samuel Lewis, A Topographical Dictionary of Wales (1834), vol. 2, 'Nicholas' (St.)';
E. L. Barnwell, 'Notes on some South Wales Cromlechs', Archaeologia Cambrensis, 4th series, vol. 3 (1872), p. 139;
the Royal Commission's Inventory of the Ancient Monuments in Wales and Monmouthshire, VII, County of Pembroke (1925),
nos. 549, 1063, 1064, 1065 and 1067; Geiriadur Prifysgol Cymru, 'ffust'; the site's cites m04-fenton-llanwnda,
m04-fenton-pencaer, m04-barnwell-gilfach, m04-cadw-wnda, m04-cadw-gilfach, ps-samson and g40-ca-dolmen.
Care taken: Barnwell's St Nicholas dolmen is given as Ffyst Samson on the Inventory's word (its entry no. 1064 cites
Arch. Camb. 1872, p. 139). The Inventory prints the two supporters as '9 feet the other 5 feet high' (checked on the
page image); that clashes with Barnwell's and Cadw's figures, so those two heights are left out and only its other
figures are given. Cadw's, Barnwell's and the Inventory's figures are each given as their own. The Inventory's
standing stone on Ffynnon Drudian farm (no. 1063) is given as the stone Cadw now records under the farm's name; the
Inventory's view that it 'probably served as a pointer to the cromlech' is quoted as its own. Fenton's Druids and the
names Llan Druidion and Ffynnon Druidion are told on the Garn Gilfach page (file 04), so they are only touched here.
Distances from lat/lon (Cadw records; Carn Wnda 52.01291, -5.01324; Garn Gilfach 52.00983, -5.0483; Garn Wen
52.01167, -4.99093; Carreg Samson 51.960, -5.135; Carreg Coetan Arthur 52.019, -4.828; Pentre Ifan 51.999, -4.770;
Fishguard 51.9938, -4.9763; Goodwick 52.0040, -4.9940; Carreg Wastad 52.015, -4.986): Ffyst Samson to Ffynnon Druidion
1.4 miles NE, to Parc Hen 3.0 NNE, to Garn Gilfach 2.5 N, to Carn Wnda 3.2 NNE, to Goodwick 3.2 NE, to Fishguard
3.4 ENE, to Carreg Samson 3.7 WSW, to Carreg Coetan Arthur 10.0 ENE, to Pentre Ifan 12.1 E; Ffynnon Druidion to
Parc Hen 1.7 NNE, to Garn Gilfach 1.7 NNW; Parc Hen to Carn Wnda 0.1 N, to Goodwick 1.0 ESE, to Carreg Wastad 1.2 ENE,
to Garn Gilfach 1.5 W.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix m33-.
No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_SCAN = ("scan on the Internet Archive", "sgan ar yr Internet Archive")
_AC = ("Archaeologia Cambrensis, journal of the Cambrian Archaeological Association (scan on the Internet Archive)",
       "Archaeologia Cambrensis, cylchgrawn Cymdeithas Hynafiaethau Cymru (sgan ar yr Internet Archive)")
_FEN = ("Richard Fenton (Wellcome Collection copy on the Internet Archive)",
        "Richard Fenton (copi Casgliad Wellcome ar yr Internet Archive)")
_INVBY = ("Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire (" + _SCAN[0] + ")",
          "Comisiwn Brenhinol Henebion Cymru a Mynwy (" + _SCAN[1] + ")")
_FS = "m33-cadw-ffyst"
_FD = "m33-cadw-druidion"
_PH = "m33-cadw-parchen"
_ALL = _FS + "," + _FD + "," + _PH
_IT = "m33-inv-trellys"
_ID = "m33-inv-druidion"
_IP = "m33-inv-parchen"
_IN = "m33-inv-stnicholas"
_FN = "m33-fenton-stnicholas"
_LN = "m33-lewis-stnicholas"
_BN = "m33-barnwell-stnicholas"
_GPC = "m33-gpc-ffust"
_F4L = "m04-fenton-llanwnda"
_F4P = "m04-fenton-pencaer"
_B4G = "m04-barnwell-gilfach"
_CWN = "m04-cadw-wnda"
_CGG = "m04-cadw-gilfach"
_CR = "g40-ca-dolmen"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_FS] = src(
    "Cadw: PE044", "Cadw: PE044", "Trefflys Burial Chamber, Pencaer, scheduled monument PE044", *_CADW,
    "Cadw’s description: the burial chamber, known locally as Ffyst Samson, lies in open moorland near rock outcrops, beside an old disused field wall. Its capstone, 2.25 m long, 1.35 m wide and 0.45 m thick, is balanced on two tall sidestones with pointed tops, standing opposite each other 2 m apart; the northern sidestone is 1.05 m tall and 1.2 m wide, the other 1.2 m tall and 1.2 m wide. Round the chamber is a low stone platform of boulders, 10 m along its north-west to south-east axis, 6.2 m wide and at most 0.4 m high, with a clearly defined eastern edge; the north-west edge of the mound is concave. Inside the chamber the ground forms a hollow 0.3 m deep compared with the cairn round it. Cadw dates the Neolithic chambered tombs to about 4,400–2,900 BC.",
    "Disgrifiad Cadw: mae’r siambr gladdu, a elwir yn lleol yn Ffyst Samson, ar rostir agored ger brigiadau o graig, wrth hen glawdd cae nas defnyddir mwyach. Mae ei maen capan, 2.25 m o hyd, 1.35 m o led a 0.45 m o drwch, wedi’i gydbwyso ar ddau faen ochr tal â blaenau pigfain, yn sefyll gyferbyn â’i gilydd 2 m ar wahân; mae’r maen ochr gogleddol yn 1.05 m o uchder ac 1.2 m o led, a’r llall yn 1.2 m o uchder ac 1.2 m o led. O amgylch y siambr mae llwyfan carreg isel o glogfeini, 10 m ar hyd ei hechel o’r gogledd-orllewin i’r de-ddwyrain, 6.2 m o led a 0.4 m o uchder ar y mwyaf, ag ymyl ddwyreiniol eglur; mae ymyl ogledd-orllewinol y twmpath yn geugrwm. Y tu mewn i’r siambr mae’r ddaear yn ffurfio pant 0.3 m o ddyfnder o’i gymharu â’r garnedd o’i hamgylch. Mae Cadw yn dyddio’r beddrodau siambr Neolithig i tua 4,400–2,900 CC.",
    url=_AM + "131841-trefflys-burial-chamber-pencaer")
CITES[_FD] = src(
    "Cadw: PE259", "Cadw: PE259", "Ffynnon Druidion Standing Stone, Pencaer, scheduled monument PE259", *_CADW,
    "Cadw’s description: a standing stone, probably of the Bronze Age (about 2300–800 BC), 2.25 m high, 1.3 m wide and 0.7 m deep, with a fissured appearance.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), 2.25 m o uchder, 1.3 m o led a 0.7 m o ddyfnder, a golwg holltog arno.",
    url=_AM + "129604-ffynnon-druidion-standing-stone-pencaer")
CITES[_PH] = src(
    "Cadw: PE518", "Cadw: PE518", "Parc Hen Standing Stone, Pencaer, scheduled monument PE518", *_CADW,
    "Cadw’s description: a standing stone 2.15 m tall, 1.4 m wide and 0.8 m deep, oriented north-east to south-west and roughly diamond-shaped on plan; earthfast, with a flattened ridge-like top. Standing stones are thought to be of religious or ceremonial significance and are dated to the Bronze Age (about 2300–800 BC); the stone is an important local landmark. The scheduled area is a circle 10 m across.",
    "Disgrifiad Cadw: maen hir 2.15 m o uchder, 1.4 m o led a 0.8 m o ddyfnder, yn wynebu o’r gogledd-ddwyrain i’r de-orllewin ac yn fras ar ffurf diemwnt ar gynllun; mae’n sownd yn y ddaear, a’i frig yn wastad fel crib. Credir bod meini hirion o arwyddocâd crefyddol neu seremonïol, ac fe’u dyddir i’r Oes Efydd (tua 2300–800 CC); mae’r maen yn dirnod lleol pwysig. Cylch 10 m ar draws yw’r ardal gofrestredig.",
    url=_AM + "130878-parc-hen-standing-stone-pencaer")
CITES[_IT] = src(
    "RCAHMW Inventory, Pembroke, 1925, no. 1064", "Rhestr CBHC, Penfro, 1925, rhif 1064",
    "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII, County of Pembroke (London, 1925), p. 378, no. 1064, ‘Trellys Cromlech’, with fig. 315", *_INVBY,
    "Parish of St Nicholas, cromlechau: ‘This cromlech is locally known as “Ffyst Samson.” It stands 400 feet above sea-level, and commands a wide view of sea and land. The capstone (7 feet by 6 feet, 2 feet thick, and slightly leaning to the east) stands upon two supporters’, with a space between them of 7 feet. ‘Distinct traces of the base of a tumulus (20 feet in diameter) are to be seen around the cromlech, and some of the foundation stones are yet in situ. The exposed spot on which the structure stands is known as “Garn dole” (Tithe Schedule, No. 102). Close to the south hedge of the next field west of the cromlech is an erect stone, somewhat pointed, with a height of 3 feet above the ground, which may have been connected with the cromlech.—Visited, 29th April, 1920.’ It cites Arch. Camb., 1872, IV, iii, 139.",
    "Plwyf Sain Nicolas, cromlechau: ‘This cromlech is locally known as “Ffyst Samson.” It stands 400 feet above sea-level, and commands a wide view of sea and land. The capstone (7 feet by 6 feet, 2 feet thick, and slightly leaning to the east) stands upon two supporters’, a lle o 7 troedfedd rhyngddynt. ‘Distinct traces of the base of a tumulus (20 feet in diameter) are to be seen around the cromlech, and some of the foundation stones are yet in situ. The exposed spot on which the structure stands is known as “Garn dole” (Tithe Schedule, No. 102). Close to the south hedge of the next field west of the cromlech is an erect stone, somewhat pointed, with a height of 3 feet above the ground, which may have been connected with the cromlech.—Visited, 29th April, 1920.’ Mae’n cyfeirio at Arch. Camb., 1872, IV, iii, 139.",
    url=_IA + "bwb_KV-186-425/page/n584")
CITES[_ID] = src(
    "RCAHMW Inventory, Pembroke, 1925, no. 1063", "Rhestr CBHC, Penfro, 1925, rhif 1063",
    "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII, County of Pembroke (London, 1925), pp. 377–378, no. 1063, ‘Ffynnon Drudian Cromlech and Standing Stone’, with fig. 314", *_INVBY,
    "Parish of St Nicholas: ‘In a field on Ffynnon Drudian Farm are the remains of a small cromlech. The capstone, 5½ feet in length, 3½ feet in breadth, and 1 foot thick, lies north-west to south-east; so far as observation is possible, it appears to be supported by two stout pillars. The immediate surface for some yards around is much strewn with rough stone. About 600 yards due south, and within sight of the cromlech, is an erect stone standing 8 feet clear of the soil, and having a circumference of 10 feet, which probably served as a pointer to the cromlech. The field adjoining is known as Parc garn bach (Tithe Schedule, No. 186); and the field next the pointer stone is Parc y garreg.’ Fenton (Tour, p. 24) states that five flint tools were found near this cromlech. Visited 29 April 1920; cites Arch. Camb., 1872, IV, iii, 139.",
    "Plwyf Sain Nicolas: ‘In a field on Ffynnon Drudian Farm are the remains of a small cromlech. The capstone, 5½ feet in length, 3½ feet in breadth, and 1 foot thick, lies north-west to south-east; so far as observation is possible, it appears to be supported by two stout pillars. The immediate surface for some yards around is much strewn with rough stone. About 600 yards due south, and within sight of the cromlech, is an erect stone standing 8 feet clear of the soil, and having a circumference of 10 feet, which probably served as a pointer to the cromlech. The field adjoining is known as Parc garn bach (Tithe Schedule, No. 186); and the field next the pointer stone is Parc y garreg.’ Dywed Fenton (Tour, t. 24) i bum bwyell gallestr gael eu darganfod ger y gromlech hon. Ymwelwyd 29 Ebrill 1920; cyfeirir at Arch. Camb., 1872, IV, iii, 139.",
    url=_IA + "bwb_KV-186-425/page/n583")
CITES[_IP] = src(
    "RCAHMW Inventory, Pembroke, 1925, no. 549", "Rhestr CBHC, Penfro, 1925, rhif 549",
    "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII, County of Pembroke (London, 1925), p. 185, no. 549 (i), ‘Parc Hen Stone’", *_INVBY,
    "Parish of Llanwnda, meini hirion: ‘An erect stone in the field next to and north-east of Henner school-house. It stands 80 inches clear of the soil, is somewhat square in form, with a breadth to the north-east of 53 inches. It is not marked on the 6 in. sheet.—Visited, 18 May, 1921.’",
    "Plwyf Llanwnda, meini hirion: ‘An erect stone in the field next to and north-east of Henner school-house. It stands 80 inches clear of the soil, is somewhat square in form, with a breadth to the north-east of 53 inches. It is not marked on the 6 in. sheet.—Visited, 18 May, 1921.’",
    url=_IA + "bwb_KV-186-425/page/n321")
CITES[_IN] = src(
    "RCAHMW Inventory, Pembroke, 1925, nos. 1065, 1067", "Rhestr CBHC, Penfro, 1925, rhifau 1065, 1067",
    "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII, County of Pembroke (London, 1925), pp. 378–380, no. 1065, ‘Rhos y Clegyrn Circle and Standing Stone’, and no. 1067, ‘The Parish Church’ and its inscribed stones", *_INVBY,
    "No. 1065: three-quarters of a mile east of the parish church the Ordnance Survey marks ‘Remains of Circle’, said in the Pembrokeshire Archaeological Survey to have been ‘a circle of stones 27 yards by 22 yards’; ‘All that is visible to-day is the faint outline of a circle, from which every stone has disappeared’; ‘Immediately north of the circle, and distant some 10 yards from it, is a fine erect stone, 9 feet above the surface, with a girth of 12 feet 6 inches’. No. 1067, note: ‘In 1287 this church, under its ancient name of “Ecclesia de Villa Camerarii,” was appropriated by bishop Beck to the sub-chanter of St. David’s Cathedral’; ‘The Welsh name, “Trefarchog,” is still freely used by the older parishioners.’ Inscribed stones: (i) formerly in the churchyard wall (Lhuyd says ‘on the east side of the porch’), now fixed against the chancel wall, a rude stone 30 inches by 12, ‘inscribed with a plain cross and the characters: TVNCCETACE VXSOR DAARI HIC IACIT’, the cross carved at a later date; ‘Leaning against the chancel wall are two other pillar stones, which formerly served as gateposts on the farm of Llandrudian’: (ii) a stone 4 feet high and 1¼ feet wide, inscribed + PAAN…; (iii) a stone 4 feet high and 1¼ feet wide, inscribed WES…, with a hanger hole cut between the W and the E; drawn by Lhuyd about 1700.",
    "Rhif 1065: dri chwarter milltir i’r dwyrain o eglwys y plwyf mae’r Arolwg Ordnans yn nodi ‘Remains of Circle’, y dywedir yn Arolwg Archaeolegol Sir Benfro iddo fod yn ‘a circle of stones 27 yards by 22 yards’; ‘All that is visible to-day is the faint outline of a circle, from which every stone has disappeared’; ‘Immediately north of the circle, and distant some 10 yards from it, is a fine erect stone, 9 feet above the surface, with a girth of 12 feet 6 inches’. Rhif 1067, nodyn: ‘In 1287 this church, under its ancient name of “Ecclesia de Villa Camerarii,” was appropriated by bishop Beck to the sub-chanter of St. David’s Cathedral’; ‘The Welsh name, “Trefarchog,” is still freely used by the older parishioners.’ Meini arysgrifedig: (i) gynt ym mur y fynwent (dywed Lhuyd ‘on the east side of the porch’), bellach wedi’i osod yn erbyn mur y gangell, maen garw 30 modfedd wrth 12, ‘inscribed with a plain cross and the characters: TVNCCETACE VXSOR DAARI HIC IACIT’, a’r groes wedi’i naddu’n ddiweddarach; ‘Leaning against the chancel wall are two other pillar stones, which formerly served as gateposts on the farm of Llandrudian’: (ii) maen 4 troedfedd o uchder ac 1¼ troedfedd o led, ag arno + PAAN…; (iii) maen 4 troedfedd o uchder ac 1¼ troedfedd o led, ag arno WES…, a thwll colfach wedi’i dorri rhwng yr W a’r E; fe’u lluniwyd gan Lhuyd tua 1700.",
    url=_IA + "bwb_KV-186-425/page/n584")
CITES[_FN] = src(
    "Fenton, 1811, pp. 27–28", "Fenton, 1811, tt. 27–28",
    "Richard Fenton, A Historical Tour through Pembrokeshire (London, 1811), pp. 27–28", *_FEN,
    "‘Leave Llanwnda parish, and enter that of St. Nicholas, which gives name to a prebendal stall in the cathedral of St. David’s, the prebendary owning the rectorial tithes. It is called St. Nicholas Penfoyst, corruptly for Penyfoes, and Villa Camerarii, or Chamberlain’s town’. Fixed in the hedge of the churchyard, and serving as a stile into it, is ‘a coarse unchiselled flattish stone, of an oblong form, about a yard and a half long, and three quarters of a yard broad’, bearing an inscription; in Edward Llwyd’s time it stood on the east side of the church porch, and he copied it about the year 1695. ‘Not far from the church, on high ground, just above the village of Trellys, is a Cromlech, and, what is not commonly seen in a stone of such size, of whitish spar almost horizontally placed, and resting on two supporters only.’",
    "‘Leave Llanwnda parish, and enter that of St. Nicholas, which gives name to a prebendal stall in the cathedral of St. David’s, the prebendary owning the rectorial tithes. It is called St. Nicholas Penfoyst, corruptly for Penyfoes, and Villa Camerarii, or Chamberlain’s town’. Wedi’i osod yng nghlawdd y fynwent, ac yn gamfa iddi, mae ‘a coarse unchiselled flattish stone, of an oblong form, about a yard and a half long, and three quarters of a yard broad’, ag arysgrif arno; yn amser Edward Llwyd safai ar ochr ddwyreiniol porth yr eglwys, a chopïodd ef yr arysgrif tua’r flwyddyn 1695. ‘Not far from the church, on high ground, just above the village of Trellys, is a Cromlech, and, what is not commonly seen in a stone of such size, of whitish spar almost horizontally placed, and resting on two supporters only.’",
    url=_IA + "b22013179/page/n47")
CITES[_LN] = src(
    "Lewis, 1834: St Nicholas", "Lewis, 1834: Sain Nicolas",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Nicholas’ (St.)’, in the hundred of Dewisland",
    "Samuel Lewis (" + _SCAN[0] + ")", "Samuel Lewis (" + _SCAN[1] + ")",
    "A parish in the hundred of Dewisland, 5 miles west by south from Fishguard, in the north-western part of the county, ‘at no great distance from St. George’s channel’; ‘from the high grounds in the north and south parts of it some fine views are obtained of St. George’s channel.’ It constitutes a prebend in the cathedral of St David’s, ‘usually called St. Nicholas Pen y Voes’. In the fence of the churchyard is a stone about a yard and a half long and three-quarters of a yard broad, with an inscription. ‘At no great distance from the church, just above the village of Trellys, are the remains of an ancient cromlech, the table stone of which rests only upon two supporters.’",
    "Plwyf yng nghantref Pebidiog, 5 milltir i’r gorllewin wrth y de o Abergwaun, yn rhan ogledd-orllewinol y sir, ‘at no great distance from St. George’s channel’; ‘from the high grounds in the north and south parts of it some fine views are obtained of St. George’s channel.’ Mae’n brebend yn eglwys gadeiriol Tyddewi, ‘usually called St. Nicholas Pen y Voes’. Yng nghlawdd y fynwent mae maen tua llathen a hanner o hyd a thri chwarter llathen o led, ag arysgrif arno. ‘At no great distance from the church, just above the village of Trellys, are the remains of an ancient cromlech, the table stone of which rests only upon two supporters.’",
    url=_IA + "topographicaldic12lewi")
CITES[_BN] = src(
    "Barnwell, 1872, p. 139", "Barnwell, 1872, t. 139",
    "E. L. Barnwell, ‘Notes on some South Wales Cromlechs’, Archaeologia Cambrensis, 4th series, vol. 3 (1872), p. 139", *_AC,
    "‘In the adjoining parish of St. Nicholas is a dolmen which might pass for one of the free-standing or tripod ones, as all that is left of the original chamber are two supporters and the capstone, the latter resting on two separate points of one of the supporters. It is 7 ft. 9 ins. long by 6 ft. 7. ins.: measurements which do not agree with those given by Sir Gardner, who gives the breadth only 3 ft. 10 ins., and which is probably an error of the printer. The highest of the two supporters is 5 ft. 8 ins., being 2 ft. more than the other. The thickness of the capstone is a little under 2 ft. The chamber must have been small. Slight remains of the cairn still lie around. The situation is very conspicuous. At a short distance, in the lower ground, stand some pillar-stones; portions, in all probability, of a stone circle.’ (On p. 140 Barnwell names Sir Gardner Wilkinson.)",
    "‘In the adjoining parish of St. Nicholas is a dolmen which might pass for one of the free-standing or tripod ones, as all that is left of the original chamber are two supporters and the capstone, the latter resting on two separate points of one of the supporters. It is 7 ft. 9 ins. long by 6 ft. 7. ins.: measurements which do not agree with those given by Sir Gardner, who gives the breadth only 3 ft. 10 ins., and which is probably an error of the printer. The highest of the two supporters is 5 ft. 8 ins., being 2 ft. more than the other. The thickness of the capstone is a little under 2 ft. The chamber must have been small. Slight remains of the cairn still lie around. The situation is very conspicuous. At a short distance, in the lower ground, stand some pillar-stones; portions, in all probability, of a stone circle.’ (Ar d. 140 mae Barnwell yn enwi Syr Gardner Wilkinson.)",
    url=_IA + "sim_archaeologia-cambrensis_1872-04_3_10/page/n60")
CITES[_GPC] = src(
    "Geiriadur Prifysgol Cymru: ffust", "Geiriadur Prifysgol Cymru: ffust",
    "Geiriadur Prifysgol Cymru (University of Wales Dictionary), ‘ffust’",
    "Geiriadur Prifysgol Cymru, University of Wales", "Geiriadur Prifysgol Cymru, Prifysgol Cymru",
    "ffust, feminine noun, plural ffustiau, ffustau: an instrument once used to thresh corn by hand, two staves joined by a thong or a coupling of supple leather, and later by an iron loop; the part held was the troetffust and the part swung the ffustwial: ‘flail’. Also a rod, club, staff or scourge. Recorded from the thirteenth century; William Salesbury’s dictionary of 1547 gives ‘Fust A flayle’.",
    "ffust, enw benywaidd, lluosog ffustiau, ffustau: offeryn a ddefnyddid gynt i ddyrnu ŷd â llaw, dau bastwn wedi eu cysylltu ynghyd â charrai neu gwplws o ledr ystwyth, ac yn ddiweddarach â dolen haearn; y droetffust oedd y rhan y gafaelid ynddi a’r ffustwial y rhan a chwyfid: ‘flail’. Hefyd gwialen, ffon glwpa, pastwn neu fflangell. Wedi’i gofnodi o’r drydedd ganrif ar ddeg; mae geiriadur William Salesbury yn 1547 yn rhoi ‘Fust A flayle’.",
    url="https://geiriadur.ac.uk/gpc/servlet?func=entry&id=46720")


# ---------- the page ----------
LONG["ffyst-samson-and-the-stones-of-pencaer"] = _page([
    ("On the high moorland of Pencaer, the rocky peninsula west of Fishguard that runs out to Strumble Head, three prehistoric monuments are protected by law. Ffyst Samson, which Cadw records as Trefflys Burial Chamber, balances a capstone on two tall pointed stones among the rock outcrops above St Nicholas. A mile and a half to the north-east stands the Ffynnon Druidion standing stone, and three miles to the north-north-east, close under the crags of Carn Wnda, the Parc Hen standing stone. One is a tomb of the first farmers; the other two are single stones raised later, in the Bronze Age.[[cite:" + _ALL + "]]",
     "Ar rostir uchel Pen-caer, y penrhyn creigiog i’r gorllewin o Abergwaun sy’n ymestyn allan at Ben Strwmbl, mae tair heneb gynhanesyddol wedi’u gwarchod gan y gyfraith. Mae Ffyst Samson, a gofnodir gan Cadw fel Siambr Gladdu Trefflys, yn cydbwyso maen capan ar ddau faen tal pigfain ymysg y brigiadau o graig uwchben Sain Nicolas. Filltir a hanner i’r gogledd-ddwyrain saif maen hir Ffynnon Druidion, a thair milltir i’r gogledd-gogledd-ddwyrain, yn dynn dan greigiau Carn Wnda, maen hir Parc Hen. Bedd y ffermwyr cyntaf yw un; mae’r ddau arall yn feini unigol a godwyd yn ddiweddarach, yn yr Oes Efydd.[[cite:" + _ALL + "]]"),
    ("|| Kind | A Neolithic burial chamber and two Bronze Age standing stones[[cite:" + _ALL + "]]",
     "|| Math | Siambr gladdu Neolithig a dau faen hir o’r Oes Efydd[[cite:" + _ALL + "]]"),
    ("|| Monuments | Trefflys Burial Chamber, Ffyst Samson (PE044); Ffynnon Druidion Standing Stone (PE259); Parc Hen Standing Stone (PE518)[[cite:" + _ALL + "]]",
     "|| Henebion | Siambr Gladdu Trefflys, Ffyst Samson (PE044); Maen Hir Ffynnon Druidion (PE259); Maen Hir Parc Hen (PE518)[[cite:" + _ALL + "]]"),
    ("|| Where | Pencaer, west of Fishguard and Goodwick, north Pembrokeshire[[cite:" + _ALL + "]]",
     "|| Ble | Pen-caer, i’r gorllewin o Abergwaun ac Wdig, gogledd Sir Benfro[[cite:" + _ALL + "]]"),
    ("|| Date | Ffyst Samson Neolithic (Cadw: about 4,400–2,900 BC); the standing stones Bronze Age (about 2300–800 BC)[[cite:" + _ALL + "]]",
     "|| Dyddiad | Ffyst Samson yn Neolithig (Cadw: tua 4,400–2,900 CC); y meini hirion o’r Oes Efydd (tua 2300–800 CC)[[cite:" + _ALL + "]]"),
    ("|| Ffyst Samson capstone | 2.25 m long, 1.35 m wide, 0.45 m thick (Cadw)[[cite:" + _FS + "]]",
     "|| Maen capan Ffyst Samson | 2.25 m o hyd, 1.35 m o led, 0.45 m o drwch (Cadw)[[cite:" + _FS + "]]"),
    ("|| Other names | Trellys Cromlech (Royal Commission, 1925); the cromlech above Trellys (Fenton, 1811)[[cite:" + _IT + "," + _FN + "]]",
     "|| Enwau eraill | Cromlech Trellys (y Comisiwn Brenhinol, 1925); y gromlech uwchben Trellys (Fenton, 1811)[[cite:" + _IT + "," + _FN + "]]"),

    ("## Where Are the Stones of Pencaer?",
     "## Ble Mae Meini Pen-caer?"),
    ("Pencaer is one of the old divisions of this corner of Wales. Richard Fenton, in the opening pages of his Historical Tour through Pembrokeshire of 1811, wrote that the hundred of Dewisland was divided into three commotes, and that Pencaer ‘includes the line of coast from Abercastle to Goodwick’.[[cite:" + _F4L + "]] Samuel Lewis described the coast of its parish of Llanwnda as ‘forming a promontory with a bold and precipitous shore, and indented by several small bays’.[[cite:m04-lewis-llanwnda]]",
     "Pen-caer yw un o hen raniadau’r gornel hon o Gymru. Ysgrifennodd Richard Fenton, ar dudalennau cyntaf ei Historical Tour through Pembrokeshire yn 1811, fod cantref Pebidiog wedi’i rannu’n dri chwmwd, a bod Pen-caer ‘includes the line of coast from Abercastle to Goodwick’.[[cite:" + _F4L + "]] Disgrifiodd Samuel Lewis arfordir ei phlwyf, Llanwnda, fel ‘forming a promontory with a bold and precipitous shore, and indented by several small bays’.[[cite:m04-lewis-llanwnda]]"),
    ("Ffyst Samson stands at the southern end of the three, 3.4 miles west-south-west of Fishguard and 3.2 miles south-west of Goodwick. The Ffynnon Druidion stone lies 1.4 miles to its north-east. Parc Hen is 3.0 miles from Ffyst Samson, to the north-north-east, and 1.7 miles beyond the Ffynnon Druidion stone in the same direction; it stands only a tenth of a mile south of the Carn Wnda burial chamber, 1.0 mile west-north-west of Goodwick.[[cite:" + _ALL + "," + _CWN + "]]",
     "Saif Ffyst Samson ym mhen deheuol y tair, 3.4 milltir i’r gorllewin-de-orllewin o Abergwaun a 3.2 milltir i’r de-orllewin o Wdig. Mae maen Ffynnon Druidion 1.4 milltir i’r gogledd-ddwyrain ohoni. Mae Parc Hen 3.0 milltir o Ffyst Samson, i’r gogledd-gogledd-ddwyrain, ac 1.7 milltir y tu hwnt i faen Ffynnon Druidion i’r un cyfeiriad; saif ddegfed ran o filltir yn unig i’r de o siambr gladdu Carn Wnda, 1.0 milltir i’r gorllewin-gogledd-orllewin o Wdig.[[cite:" + _ALL + "," + _CWN + "]]"),
    ("Ffyst Samson belongs to the parish of St Nicholas. Samuel Lewis, in his Topographical Dictionary of Wales of 1834, placed the parish five miles west by south of Fishguard, ‘at no great distance from St. George’s channel’, and wrote that ‘from the high grounds in the north and south parts of it some fine views are obtained of St. George’s channel.’[[cite:" + _LN + "]] The tomb stands on one of those high grounds.",
     "Mae Ffyst Samson yn perthyn i blwyf Sain Nicolas. Gosododd Samuel Lewis, yn ei Topographical Dictionary of Wales yn 1834, y plwyf bum milltir i’r gorllewin wrth y de o Abergwaun, ‘at no great distance from St. George’s channel’, ac ysgrifennodd fod ‘from the high grounds in the north and south parts of it some fine views are obtained of St. George’s channel.’[[cite:" + _LN + "]] Saif y bedd ar un o’r tiroedd uchel hynny."),

    ("## What Is Ffyst Samson?",
     "## Beth Yw Ffyst Samson?"),
    ("Cadw describes the tomb in open moorland near rock outcrops, beside an old field wall that is no longer used. Its capstone is 2.25 metres long, 1.35 metres wide and 0.45 metres thick. It is balanced on two tall sidestones with pointed tops, which stand opposite each other 2 metres apart.[[cite:" + _FS + "]]",
     "Mae Cadw yn disgrifio’r bedd ar rostir agored ger brigiadau o graig, wrth hen glawdd cae nas defnyddir mwyach. Mae ei faen capan yn 2.25 metr o hyd, 1.35 metr o led a 0.45 metr o drwch. Mae wedi’i gydbwyso ar ddau faen ochr tal â blaenau pigfain, sy’n sefyll gyferbyn â’i gilydd 2 fetr ar wahân.[[cite:" + _FS + "]]"),
    ("The northern sidestone is 1.05 metres tall and 1.2 metres wide; the other is 1.2 metres tall and 1.2 metres wide.[[cite:" + _FS + "]] So the whole weight of the slab rests on those two stones.",
     "Mae’r maen ochr gogleddol yn 1.05 metr o uchder ac 1.2 metr o led; mae’r llall yn 1.2 metr o uchder ac 1.2 metr o led.[[cite:" + _FS + "]] Felly mae holl bwysau’r slab yn gorffwys ar y ddau faen hynny."),
    ("Round the chamber Cadw records a low platform of stone boulders. It runs 10 metres along its north-west to south-east axis, is 6.2 metres wide and is at most 0.4 metres high. Its eastern edge is clearly defined, and the north-west edge of the mound curves inwards. Inside the chamber the ground forms a hollow 0.3 metres deep compared with the cairn around it.[[cite:" + _FS + "]]",
     "O amgylch y siambr mae Cadw yn cofnodi llwyfan isel o glogfeini. Mae’n rhedeg 10 metr ar hyd ei hechel o’r gogledd-orllewin i’r de-ddwyrain, yn 6.2 metr o led ac yn 0.4 metr o uchder ar y mwyaf. Mae ei hymyl ddwyreiniol yn eglur, ac mae ymyl ogledd-orllewinol y twmpath yn crymu i mewn. Y tu mewn i’r siambr mae’r ddaear yn ffurfio pant 0.3 metr o ddyfnder o’i gymharu â’r garnedd o’i hamgylch.[[cite:" + _FS + "]]"),
    ("That platform is what is left of the cairn that once rose around the chamber. The two pointed stones are the last of its walls, and the low ring of boulders is the base of the heap of stones that held them.[[cite:" + _FS + "," + _IT + "]]",
     "Y llwyfan hwnnw yw’r hyn sy’n weddill o’r garnedd a godai unwaith o amgylch y siambr. Y ddau faen pigfain yw’r olaf o’i muriau, a’r cylch isel o glogfeini yw sylfaen y pentwr cerrig a’u daliai.[[cite:" + _FS + "," + _IT + "]]"),

    ("## What Did Fenton and Lewis Write?",
     "## Beth Ysgrifennodd Fenton a Lewis?"),
    ("Fenton came this way from Llanwnda. ‘Leave Llanwnda parish, and enter that of St. Nicholas,’ he wrote, ‘which gives name to a prebendal stall in the cathedral of St. David’s, the prebendary owning the rectorial tithes.’[[cite:" + _FN + "]] He then looked at the old inscribed stone in the churchyard hedge, and went on to the tomb.",
     "Daeth Fenton y ffordd hon o Lanwnda. ‘Leave Llanwnda parish, and enter that of St. Nicholas,’ ysgrifennodd, ‘which gives name to a prebendal stall in the cathedral of St. David’s, the prebendary owning the rectorial tithes.’[[cite:" + _FN + "]] Yna edrychodd ar yr hen faen arysgrifedig yng nghlawdd y fynwent, ac aeth ymlaen at y bedd."),
    ("‘Not far from the church, on high ground, just above the village of Trellys, is a Cromlech,’ he wrote, ‘and, what is not commonly seen in a stone of such size, of whitish spar almost horizontally placed, and resting on two supporters only.’[[cite:" + _FN + "]] His two supporters are the two pointed sidestones of Cadw’s record.[[cite:" + _FS + "]]",
     "‘Not far from the church, on high ground, just above the village of Trellys, is a Cromlech,’ ysgrifennodd, ‘and, what is not commonly seen in a stone of such size, of whitish spar almost horizontally placed, and resting on two supporters only.’[[cite:" + _FN + "]] Ei ddau gynhalydd ef yw dau faen ochr pigfain cofnod Cadw.[[cite:" + _FS + "]]"),
    ("Lewis followed him in 1834: ‘At no great distance from the church, just above the village of Trellys, are the remains of an ancient cromlech, the table stone of which rests only upon two supporters.’[[cite:" + _LN + "]] Trellys is the farm and hamlet that Cadw now spells Trefflys, and both old writers named the tomb from it.[[cite:" + _FS + "," + _FN + "," + _LN + "]]",
     "Dilynodd Lewis ef yn 1834: ‘At no great distance from the church, just above the village of Trellys, are the remains of an ancient cromlech, the table stone of which rests only upon two supporters.’[[cite:" + _LN + "]] Trellys yw’r fferm a’r pentrefan y mae Cadw bellach yn ei sillafu’n Trefflys, ac enwodd y ddau hen awdur y bedd ar ei ôl.[[cite:" + _FS + "," + _FN + "," + _LN + "]]"),

    ("## How Did Barnwell Measure It?",
     "## Sut y Mesurodd Barnwell Hi?"),
    ("In 1872 E. L. Barnwell described the cromlechs of south Wales for the Cambrian Archaeological Association. After the tombs of Llanwnda he came to this one: ‘In the adjoining parish of St. Nicholas is a dolmen which might pass for one of the free-standing or tripod ones, as all that is left of the original chamber are two supporters and the capstone, the latter resting on two separate points of one of the supporters.’[[cite:" + _BN + "]] The Royal Commission’s Inventory of 1925 cites this page of Barnwell in its entry for Ffyst Samson.[[cite:" + _IT + "]]",
     "Yn 1872 disgrifiodd E. L. Barnwell gromlechi de Cymru ar gyfer Cymdeithas Hynafiaethau Cymru. Ar ôl beddau Llanwnda daeth at hon: ‘In the adjoining parish of St. Nicholas is a dolmen which might pass for one of the free-standing or tripod ones, as all that is left of the original chamber are two supporters and the capstone, the latter resting on two separate points of one of the supporters.’[[cite:" + _BN + "]] Mae Rhestr y Comisiwn Brenhinol yn 1925 yn cyfeirio at y dudalen hon o Barnwell yn ei chofnod am Ffyst Samson.[[cite:" + _IT + "]]"),
    ("He took his own measurements. The capstone, he wrote, ‘is 7 ft. 9 ins. long by 6 ft. 7. ins.’, and he noted that Sir Gardner Wilkinson had given the breadth as only 3 feet 10 inches, ‘probably an error of the printer’. ‘The highest of the two supporters is 5 ft. 8 ins., being 2 ft. more than the other. The thickness of the capstone is a little under 2 ft.’[[cite:" + _BN + "]]",
     "Cymerodd ei fesuriadau ei hun. Roedd y maen capan, ysgrifennodd, ‘is 7 ft. 9 ins. long by 6 ft. 7. ins.’, a nododd fod Syr Gardner Wilkinson wedi rhoi’r lled yn ddim ond 3 troedfedd 10 modfedd, ‘probably an error of the printer’. ‘The highest of the two supporters is 5 ft. 8 ins., being 2 ft. more than the other. The thickness of the capstone is a little under 2 ft.’[[cite:" + _BN + "]]"),
    ("Then he read the ground. ‘The chamber must have been small. Slight remains of the cairn still lie around. The situation is very conspicuous.’ Below it he saw more stones: ‘At a short distance, in the lower ground, stand some pillar-stones; portions, in all probability, of a stone circle.’[[cite:" + _BN + "]]",
     "Yna darllenodd y tir. ‘The chamber must have been small. Slight remains of the cairn still lie around. The situation is very conspicuous.’ Islaw iddi gwelodd ragor o feini: ‘At a short distance, in the lower ground, stand some pillar-stones; portions, in all probability, of a stone circle.’[[cite:" + _BN + "]]"),

    ("## What Did the Royal Commission Record?",
     "## Beth a Gofnododd y Comisiwn Brenhinol?"),
    ("The Royal Commission’s visitor came on 29 April 1920 and entered the tomb as ‘Trellys Cromlech’. ‘This cromlech is locally known as “Ffyst Samson.” It stands 400 feet above sea-level, and commands a wide view of sea and land.’[[cite:" + _IT + "]] It printed a photograph of the tomb, the slab held high on its two legs.[[cite:" + _IT + "]]",
     "Daeth ymwelydd y Comisiwn Brenhinol ar 29 Ebrill 1920 a chofnodi’r bedd fel ‘Trellys Cromlech’. ‘This cromlech is locally known as “Ffyst Samson.” It stands 400 feet above sea-level, and commands a wide view of sea and land.’[[cite:" + _IT + "]] Argraffodd ffotograff o’r bedd, a’r slab wedi’i ddal yn uchel ar ei ddwy goes.[[cite:" + _IT + "]]"),
    ("The visitor gave the capstone as 7 feet by 6 feet and 2 feet thick, ‘slightly leaning to the east’, standing upon two supporters with a space of 7 feet between them. ‘Distinct traces of the base of a tumulus (20 feet in diameter) are to be seen around the cromlech, and some of the foundation stones are yet in situ.’[[cite:" + _IT + "]]",
     "Rhoddodd yr ymwelydd y maen capan yn 7 troedfedd wrth 6 troedfedd a 2 droedfedd o drwch, ‘slightly leaning to the east’, yn sefyll ar ddau gynhalydd a lle o 7 troedfedd rhyngddynt. ‘Distinct traces of the base of a tumulus (20 feet in diameter) are to be seen around the cromlech, and some of the foundation stones are yet in situ.’[[cite:" + _IT + "]]"),
    ("The field names were written down too. ‘The exposed spot on which the structure stands is known as “Garn dole”’, number 102 in the tithe schedule. Close to the south hedge of the next field to the west stood ‘an erect stone, somewhat pointed, with a height of 3 feet above the ground, which may have been connected with the cromlech.’[[cite:" + _IT + "]]",
     "Cofnodwyd enwau’r caeau hefyd. ‘The exposed spot on which the structure stands is known as “Garn dole”’, rhif 102 yn rhestr y degwm. Yn ymyl clawdd deheuol y cae nesaf i’r gorllewin safai ‘an erect stone, somewhat pointed, with a height of 3 feet above the ground, which may have been connected with the cromlech.’[[cite:" + _IT + "]]"),
    ("Each record measured a rough, unshaped slab in its own way. Barnwell gave the capstone as 7 feet 9 inches by 6 feet 7 inches, the Royal Commission as 7 feet by 6, and Cadw today as 2.25 by 1.35 metres; Barnwell found it a little under 2 feet thick, the Royal Commission 2 feet and Cadw 0.45 metres. I give each record’s figures as its own. All of them describe the same tomb: one slab, two tall stones, and the base of a cairn around them.[[cite:" + _BN + "," + _IT + "," + _FS + "]]",
     "Mesurodd pob cofnod slab garw, heb ei naddu, yn ei ffordd ei hun. Rhoddodd Barnwell y maen capan yn 7 troedfedd 9 modfedd wrth 6 troedfedd 7 modfedd, y Comisiwn Brenhinol yn 7 troedfedd wrth 6, a Cadw heddiw yn 2.25 wrth 1.35 metr; cafodd Barnwell ef ychydig dan 2 droedfedd o drwch, y Comisiwn Brenhinol 2 droedfedd a Cadw 0.45 metr. Rhoddaf ffigurau pob cofnod fel ei rai ei hun. Mae pob un yn disgrifio’r un bedd: un slab, dau faen tal, a sylfaen carnedd o’u hamgylch.[[cite:" + _BN + "," + _IT + "," + _FS + "]]"),

    ("## What Does the Name Mean?",
     "## Beth Yw Ystyr yr Enw?"),
    ("The tomb’s name comes from the people of the parish. The Royal Commission heard it in 1920 as ‘Ffyst Samson’, and Cadw records it still as the local name.[[cite:" + _IT + "," + _FS + "]] Ffyst carries the Cymraeg (Welsh) word ffust, a flail. The Geiriadur Prifysgol Cymru describes the ffust as the tool once used to thresh corn by hand: two staves joined by a thong of supple leather, and later by an iron loop, one held in the hands and the other swung down on the corn.[[cite:" + _GPC + "]] So the name means Samson’s flail.",
     "Daw enw’r bedd gan bobl y plwyf. Clywodd y Comisiwn Brenhinol ef yn 1920 fel ‘Ffyst Samson’, ac mae Cadw yn ei gofnodi o hyd fel yr enw lleol.[[cite:" + _IT + "," + _FS + "]] Mae Ffyst yn cario’r gair Cymraeg ffust. Mae Geiriadur Prifysgol Cymru yn disgrifio’r ffust fel yr offeryn a ddefnyddid gynt i ddyrnu ŷd â llaw: dau bastwn wedi’u cysylltu â charrai o ledr ystwyth, ac yn ddiweddarach â dolen haearn, un yn cael ei ddal yn y dwylo a’r llall yn cael ei chwifio i lawr ar yr ŷd.[[cite:" + _GPC + "]] Felly ffust Samson yw ystyr yr enw."),
    ("Samson’s name belongs to other tombs on this coast. Carreg Samson, the great cromlech above Abercastle, stands 3.7 miles to the west-south-west, and the Royal Commission files the Carn Wnda burial chamber above Llanwnda under the name Carreg Samson as well. The cromlech at Abercastle bears the name of Saint Samson, son of Amwn of Dyfed, who was taught by Illtud and became a bishop in Brittany, at Dol.[[cite:ps-samson,m04-coflein-wnda]] Ffyst Samson keeps the same name on the high ground between them.",
     "Mae enw Samson yn perthyn i feddau eraill ar yr arfordir hwn. Saif Carreg Samson, y gromlech fawr uwchben Abercastell, 3.7 milltir i’r gorllewin-de-orllewin, ac mae’r Comisiwn Brenhinol yn ffeilio siambr gladdu Carn Wnda uwchben Llanwnda dan yr enw Carreg Samson hefyd. Mae’r gromlech yn Abercastell yn dwyn enw Samson Sant, mab Amwn o Ddyfed, a ddysgwyd gan Illtud ac a ddaeth yn esgob yn Llydaw, yn Dol.[[cite:ps-samson,m04-coflein-wnda]] Mae Ffyst Samson yn cadw’r un enw ar y tir uchel rhyngddynt."),

    ("## Who Raised the Tomb?",
     "## Pwy a Gododd y Bedd?"),
    ("Ffyst Samson belongs to the Neolithic, the New Stone Age, which Cadw dates for these tombs to about 4,400 to 2,900 BC.[[cite:" + _FS + "]] Its builders were among the first farmers of Wales, and they raised houses of stone for their dead.",
     "Mae Ffyst Samson yn perthyn i’r Oes Neolithig, Oes Newydd y Cerrig, y mae Cadw yn ei dyddio ar gyfer y beddau hyn i tua 4,400 i 2,900 CC.[[cite:" + _FS + "]] Roedd ei hadeiladwyr ymysg ffermwyr cyntaf Cymru, a chodasant dai o garreg i’w meirw."),
    ("Vicki Cummings and Colin Richards, who dug at Garn Turne near Wolfscastle in 2011 and 2012, explained how such tombs were raised. The builders found or prised loose a great slab, built the monument where the capstone lay, and lifted it with levers and chocks a few inches at a time, setting the uprights beneath it as it rose.[[cite:" + _CR + "]] On Pencaer, where loose rock lies everywhere, the stone was close at hand.[[cite:" + _FS + "]]",
     "Esboniodd Vicki Cummings a Colin Richards, a fu’n cloddio yng Ngharn Turne ger Cas-blaidd yn 2011 a 2012, sut y codwyd beddau o’r fath. Byddai’r adeiladwyr yn dod o hyd i slab mawr neu’n ei hollti’n rhydd, yn codi’r heneb lle gorweddai’r maen capan, ac yn ei godi â throsolion a blociau ychydig fodfeddi ar y tro, gan osod y meini unionsyth oddi tano wrth iddo godi.[[cite:" + _CR + "]] Ar Ben-caer, lle mae craig rydd ym mhobman, roedd y garreg wrth law.[[cite:" + _FS + "]]"),
    ("They chose a high, open place. The Royal Commission found that the tomb ‘commands a wide view of sea and land’, and Barnwell called its situation ‘very conspicuous’.[[cite:" + _IT + "," + _BN + "]]",
     "Dewisasant le uchel, agored. Cafodd y Comisiwn Brenhinol fod y bedd yn ‘commands a wide view of sea and land’, a galwodd Barnwell ei safle yn ‘very conspicuous’.[[cite:" + _IT + "," + _BN + "]]"),

    ("## St Nicholas and Its Old Stones",
     "## Sain Nicolas a’i Hen Feini"),
    ("The parish around the tomb has a long written past. Fenton gave its old names: ‘It is called St. Nicholas Penfoyst, corruptly for Penyfoes, and Villa Camerarii, or Chamberlain’s town’.[[cite:" + _FN + "]] Lewis called it ‘St. Nicholas Pen y Voes’, a prebend in the cathedral of St Davids.[[cite:" + _LN + "]]",
     "Mae gan y plwyf o amgylch y bedd orffennol ysgrifenedig hir. Rhoddodd Fenton ei hen enwau: ‘It is called St. Nicholas Penfoyst, corruptly for Penyfoes, and Villa Camerarii, or Chamberlain’s town’.[[cite:" + _FN + "]] Galwodd Lewis ef yn ‘St. Nicholas Pen y Voes’, prebend yn eglwys gadeiriol Tyddewi.[[cite:" + _LN + "]]"),
    ("The Royal Commission added the date. ‘In 1287 this church, under its ancient name of “Ecclesia de Villa Camerarii,” was appropriated by bishop Beck to the sub-chanter of St. David’s Cathedral.’ And it noted that ‘The Welsh name, “Trefarchog,” is still freely used by the older parishioners.’[[cite:" + _IN + "]]",
     "Ychwanegodd y Comisiwn Brenhinol y dyddiad. ‘In 1287 this church, under its ancient name of “Ecclesia de Villa Camerarii,” was appropriated by bishop Beck to the sub-chanter of St. David’s Cathedral.’ A nododd fod ‘The Welsh name, “Trefarchog,” is still freely used by the older parishioners.’[[cite:" + _IN + "]]"),
    ("The church keeps an old inscribed stone. Fenton found it in 1811 fixed in the churchyard hedge as a stile, ‘a coarse unchiselled flattish stone, of an oblong form, about a yard and a half long, and three quarters of a yard broad’; in Edward Llwyd’s time it had stood on the east side of the church porch, and Llwyd copied its words about 1695.[[cite:" + _FN + "]] By 1920 it was fixed against the chancel wall. Its letters read TVNCCETACE VXSOR DAARI HIC IACIT, Tunccetace, wife of Daari, lies here, and a plain cross was carved on it later.[[cite:" + _IN + "]]",
     "Mae’r eglwys yn cadw hen faen arysgrifedig. Cafodd Fenton ef yn 1811 wedi’i osod yng nghlawdd y fynwent yn gamfa, ‘a coarse unchiselled flattish stone, of an oblong form, about a yard and a half long, and three quarters of a yard broad’; yn amser Edward Llwyd safai ar ochr ddwyreiniol porth yr eglwys, a chopïodd Llwyd ei eiriau tua 1695.[[cite:" + _FN + "]] Erbyn 1920 roedd wedi’i osod yn erbyn mur y gangell. Darllen ei lythrennau TVNCCETACE VXSOR DAARI HIC IACIT, yma y gorwedd Tunccetace, gwraig Daari, a naddwyd croes blaen arno’n ddiweddarach.[[cite:" + _IN + "]]"),
    ("Beside it lean two more pillar stones, ‘which formerly served as gateposts on the farm of Llandrudian’. Each is 4 feet high; one is inscribed with a cross and the letters PAAN, the other with the letters WES, partly cut away by a hole made to hang a gate.[[cite:" + _IN + "]] Llandrudian is the Llan Druidion that Barnwell named together with Ffynnon Druidion.[[cite:" + _IN + "," + _B4G + "]]",
     "Wrth ei ymyl mae dau faen piler arall yn pwyso, ‘which formerly served as gateposts on the farm of Llandrudian’. Mae pob un yn 4 troedfedd o uchder; mae croes a’r llythrennau PAAN ar un, a’r llythrennau WES ar y llall, wedi’u torri’n rhannol gan dwll a wnaed i hongian llidiart.[[cite:" + _IN + "]] Llandrudian yw’r Llan Druidion a enwodd Barnwell ynghyd â Ffynnon Druidion.[[cite:" + _IN + "," + _B4G + "]]"),
    ("The parish has older stones as well. Three-quarters of a mile east of the church, at Rhos y Clegyrn, an earlier survey had recorded ‘a circle of stones 27 yards by 22 yards’. By 1920 the Royal Commission found only its faint outline, ‘from which every stone has disappeared’, and beside it ‘a fine erect stone, 9 feet above the surface, with a girth of 12 feet 6 inches’.[[cite:" + _IN + "]]",
     "Mae gan y plwyf feini hŷn hefyd. Dri chwarter milltir i’r dwyrain o’r eglwys, yn Rhos y Clegyrn, roedd arolwg cynharach wedi cofnodi ‘a circle of stones 27 yards by 22 yards’. Erbyn 1920 dim ond ei amlinell wan a gafodd y Comisiwn Brenhinol, ‘from which every stone has disappeared’, ac wrth ei ymyl ‘a fine erect stone, 9 feet above the surface, with a girth of 12 feet 6 inches’.[[cite:" + _IN + "]]"),

    ("## The Ffynnon Druidion Standing Stone",
     "## Maen Hir Ffynnon Druidion"),
    ("A mile and a half north-east of Ffyst Samson stands the stone that Cadw records under the name of Ffynnon Druidion. It is 2.25 metres high, 1.3 metres wide and 0.7 metres deep, and its surface has a fissured, split look. Cadw dates it, probably, to the Bronze Age, about 2300 to 800 BC.[[cite:" + _FD + "]]",
     "Filltir a hanner i’r gogledd-ddwyrain o Ffyst Samson saif y maen y mae Cadw yn ei gofnodi dan enw Ffynnon Druidion. Mae’n 2.25 metr o uchder, 1.3 metr o led a 0.7 metr o ddyfnder, ac mae golwg holltog, hollt ar ei wyneb. Mae Cadw yn ei ddyddio, yn ôl pob tebyg, i’r Oes Efydd, tua 2300 i 800 CC.[[cite:" + _FD + "]]"),
    ("!! mon-ffynnon-druidion", "!! mon-ffynnon-druidion"),
    ("The Royal Commission came to the farm on 29 April 1920, the same day as its visit to Ffyst Samson, and entered a ‘Ffynnon Drudian Cromlech and Standing Stone’. In a field on the farm lay ‘the remains of a small cromlech’, its capstone 5½ feet long, 3½ feet broad and 1 foot thick, lying north-west to south-east and seemingly held up by two stout pillars, with rough stone strewn for some yards around.[[cite:" + _ID + "]]",
     "Daeth y Comisiwn Brenhinol i’r fferm ar 29 Ebrill 1920, yr un diwrnod â’i ymweliad â Ffyst Samson, a chofnodi ‘Ffynnon Drudian Cromlech and Standing Stone’. Mewn cae ar y fferm gorweddai ‘the remains of a small cromlech’, ei maen capan yn 5½ troedfedd o hyd, 3½ troedfedd o led ac 1 droedfedd o drwch, yn gorwedd o’r gogledd-orllewin i’r de-ddwyrain ac fel petai wedi’i ddal i fyny gan ddau biler cadarn, a cherrig garw ar wasgar am rai llathenni o’i amgylch.[[cite:" + _ID + "]]"),
    ("‘About 600 yards due south, and within sight of the cromlech,’ the record goes on, ‘is an erect stone standing 8 feet clear of the soil, and having a circumference of 10 feet, which probably served as a pointer to the cromlech.’ The field next to it was called Parc y garreg, the field of the stone, and the field beside the cromlech Parc garn bach, the field of the little cairn.[[cite:" + _ID + "]]",
     "‘About 600 yards due south, and within sight of the cromlech,’ meddai’r cofnod, ‘is an erect stone standing 8 feet clear of the soil, and having a circumference of 10 feet, which probably served as a pointer to the cromlech.’ Parc y garreg oedd enw’r cae nesaf ato, a Parc garn bach oedd enw’r cae wrth y gromlech.[[cite:" + _ID + "]]"),
    ("The little cromlech is the one near which, Fenton wrote, five flint tools were found; the Royal Commission repeated his words in its entry.[[cite:" + _ID + "]] The story of the names Llan Druidion and Ffynnon Druidion, and Barnwell’s answer that ‘“Drudion” means “heroes” or “brave men”’, is told on the page for Garn Gilfach.[[cite:" + _B4G + "]] The standing stone carries the farm’s name, a stone of the heroes’ well.",
     "Y gromlech fach yw’r un, yn ôl Fenton, y cafwyd pum offeryn callestr yn ei hymyl; ailadroddodd y Comisiwn Brenhinol ei eiriau yn ei gofnod.[[cite:" + _ID + "]] Adroddir hanes yr enwau Llan Druidion a Ffynnon Druidion, ac ateb Barnwell fod ‘“Drudion” means “heroes” or “brave men”’, ar y dudalen am Garn Gilfach.[[cite:" + _B4G + "]] Mae’r maen hir yn dwyn enw’r fferm, maen ffynnon y dewrion."),

    ("## The Parc Hen Standing Stone",
     "## Maen Hir Parc Hen"),
    ("Parc Hen, the old field, lies at the eastern end of Pencaer, a tenth of a mile south of the Carn Wnda burial chamber. Cadw’s record for Carn Wnda names the Parc Hen standing stone first among its neighbours, together with the Ffynnon Druidion stone.[[cite:" + _CWN + "," + _PH + "]]",
     "Mae Parc Hen, yr hen gae, ym mhen dwyreiniol Pen-caer, ddegfed ran o filltir i’r de o siambr gladdu Carn Wnda. Mae cofnod Cadw ar gyfer Carn Wnda yn enwi maen hir Parc Hen yn gyntaf ymysg ei chymdogion, ynghyd â maen Ffynnon Druidion.[[cite:" + _CWN + "," + _PH + "]]"),
    ("Cadw describes a stone 2.15 metres tall, 1.4 metres wide and 0.8 metres deep. It is set north-east to south-west, roughly diamond-shaped in plan, firmly fixed in the earth, with a flattened top like a ridge. Cadw calls it an important local landmark, and protects a circle 10 metres across around it.[[cite:" + _PH + "]]",
     "Mae Cadw yn disgrifio maen 2.15 metr o uchder, 1.4 metr o led a 0.8 metr o ddyfnder. Mae wedi’i osod o’r gogledd-ddwyrain i’r de-orllewin, yn fras ar ffurf diemwnt ar gynllun, yn sownd yn y ddaear, â brig gwastad fel crib. Mae Cadw yn ei alw’n dirnod lleol pwysig, ac yn gwarchod cylch 10 metr ar draws o’i amgylch.[[cite:" + _PH + "]]"),
    ("The Royal Commission’s visitor measured it on 18 May 1921, ‘An erect stone in the field next to and north-east of Henner school-house. It stands 80 inches clear of the soil, is somewhat square in form, with a breadth to the north-east of 53 inches.’ At that time it was ‘not marked on the 6 in. sheet’ of the Ordnance Survey.[[cite:" + _IP + "]]",
     "Mesurodd ymwelydd y Comisiwn Brenhinol ef ar 18 Mai 1921, ‘An erect stone in the field next to and north-east of Henner school-house. It stands 80 inches clear of the soil, is somewhat square in form, with a breadth to the north-east of 53 inches.’ Bryd hynny nid oedd ‘marked on the 6 in. sheet’ yr Arolwg Ordnans.[[cite:" + _IP + "]]"),
    ("Carreg Wastad, the point where the French came ashore in February 1797, lies 1.2 miles to the east-north-east, and Goodwick a mile to the east-south-east.[[cite:" + _PH + "," + _F4L + "]]",
     "Mae Carreg Wastad, y pentir lle glaniodd y Ffrancwyr ym mis Chwefror 1797, 1.2 milltir i’r dwyrain-gogledd-ddwyrain, ac Wdig filltir i’r dwyrain-de-ddwyrain.[[cite:" + _PH + "," + _F4L + "]]"),

    ("## Who Raised the Standing Stones?",
     "## Pwy a Gododd y Meini Hirion?"),
    ("Cadw dates the standing stones of Wales to the Bronze Age, about 2300 to 800 BC, and records that they are thought to be of religious or ceremonial significance.[[cite:" + _PH + "," + _FD + "]] So the two stones on Pencaer were raised long after Ffyst Samson, in a land where the old tombs already stood.[[cite:" + _ALL + "]]",
     "Mae Cadw yn dyddio meini hirion Cymru i’r Oes Efydd, tua 2300 i 800 CC, ac yn cofnodi y credir eu bod o arwyddocâd crefyddol neu seremonïol.[[cite:" + _PH + "," + _FD + "]] Felly codwyd y ddau faen ar Ben-caer ymhell ar ôl Ffyst Samson, mewn gwlad lle safai’r hen feddau eisoes.[[cite:" + _ALL + "]]"),
    ("Each was a single great stone, chosen, moved and set upright in the earth. Parc Hen still stands firmly earthfast, and the Ffynnon Druidion stone rises 2.25 metres from the ground.[[cite:" + _PH + "," + _FD + "]]",
     "Un maen mawr oedd pob un, wedi’i ddewis, ei symud a’i osod ar ei sefyll yn y ddaear. Mae Parc Hen yn dal yn sownd yn y ddaear, ac mae maen Ffynnon Druidion yn codi 2.25 metr o’r tir.[[cite:" + _PH + "," + _FD + "]]"),

    ("## Neighbours on Pencaer",
     "## Cymdogion ar Ben-caer"),
    ("The three monuments share the peninsula with other tombs. Garn Gilfach, its huge slab laid low over a chamber in the ground, lies 2.5 miles north of Ffyst Samson and 1.7 miles north-north-west of the Ffynnon Druidion stone. The Carn Wnda chamber lies beside Parc Hen, and the Garn Wen chambers stand above Goodwick, 3.7 miles north-east of Ffyst Samson.[[cite:" + _CGG + "," + _CWN + "," + _ALL + "]]",
     "Mae’r tair heneb yn rhannu’r penrhyn â beddau eraill. Mae Garn Gilfach, a’i slab anferth wedi’i osod yn isel dros siambr yn y ddaear, 2.5 milltir i’r gogledd o Ffyst Samson ac 1.7 milltir i’r gogledd-gogledd-orllewin o faen Ffynnon Druidion. Mae siambr Carn Wnda wrth ymyl Parc Hen, a saif siambrau Garn Wen uwchben Wdig, 3.7 milltir i’r gogledd-ddwyrain o Ffyst Samson.[[cite:" + _CGG + "," + _CWN + "," + _ALL + "]]"),
    ("The crags above them carry the forts of the Britons. Fenton traced a chain of strongholds from Garn Fawr eastwards, and described ‘The British post on Garnvawr’ with its vast ramparts of loose stones in four or five lines on the landward side.[[cite:" + _F4P + "]] Cadw’s record for Garn Gilfach names the camps on Garn Fawr, Garn Fechan and Dinas Mawr among its neighbours.[[cite:" + _CGG + "]]",
     "Mae’r creigiau uwch eu pennau yn cario caerau’r Brythoniaid. Olrheiniodd Fenton gadwyn o amddiffynfeydd o Garn Fawr tua’r dwyrain, a disgrifiodd ‘The British post on Garnvawr’ a’i ragfuriau anferth o gerrig rhydd mewn pedair neu bum llinell ar ochr y tir.[[cite:" + _F4P + "]] Mae cofnod Cadw ar gyfer Garn Gilfach yn enwi’r gwersylloedd ar Garn Fawr, Garn Fechan a Dinas Mawr ymysg ei chymdogion.[[cite:" + _CGG + "]]"),

    ("## The Family of Tombs in Wales",
     "## Teulu’r Beddau yng Nghymru"),
    ("Ffyst Samson belongs to the great family of stone tombs of north Pembrokeshire. Carreg Samson above Abercastle lies 3.7 miles to the west-south-west; Carreg Coetan Arthur at Newport is 10.0 miles to the east-north-east, and Pentre Ifan, under the Preseli hills, 12.1 miles to the east.[[cite:" + _FS + ",ps-samson]]",
     "Mae Ffyst Samson yn perthyn i deulu mawr beddau carreg gogledd Sir Benfro. Mae Carreg Samson uwchben Abercastell 3.7 milltir i’r gorllewin-de-orllewin; mae Carreg Coetan Arthur yn Nhrefdraeth 10.0 milltir i’r dwyrain-gogledd-ddwyrain, a Phentre Ifan, dan fryniau’r Preseli, 12.1 milltir i’r dwyrain.[[cite:" + _FS + ",ps-samson]]"),
    ("The Pencaer tombs show two ways of building. Garn Gilfach and Carn Wnda lay their slabs low over hollows in the ground and the rock; Ffyst Samson raises its slab high on two legs, so that, as Barnwell saw, it ‘might pass for one of the free-standing or tripod ones’.[[cite:" + _CGG + "," + _CWN + "," + _BN + "]]",
     "Mae beddau Pen-caer yn dangos dwy ffordd o adeiladu. Mae Garn Gilfach a Charn Wnda yn gosod eu slabiau’n isel dros bantiau yn y ddaear a’r graig; mae Ffyst Samson yn codi ei slab yn uchel ar ddwy goes, fel y gallai, fel y gwelodd Barnwell, ‘might pass for one of the free-standing or tripod ones’.[[cite:" + _CGG + "," + _CWN + "," + _BN + "]]"),

    ("## Why Cadw Protects Them",
     "## Pam Mae Cadw yn Eu Gwarchod"),
    ("All three are scheduled monuments, protected by law: Ffyst Samson as PE044, the Ffynnon Druidion stone as PE259 and Parc Hen as PE518.[[cite:" + _ALL + "]] The platform round Ffyst Samson still holds the base of its cairn, and the ground inside the chamber still lies 0.3 metres below it.[[cite:" + _FS + "]]",
     "Mae’r tair yn henebion cofrestredig, wedi’u gwarchod gan y gyfraith: Ffyst Samson fel PE044, maen Ffynnon Druidion fel PE259 a Pharc Hen fel PE518.[[cite:" + _ALL + "]] Mae’r llwyfan o amgylch Ffyst Samson yn dal sylfaen ei charnedd, ac mae’r ddaear y tu mewn i’r siambr yn dal 0.3 metr yn is na hi.[[cite:" + _FS + "]]"),
    ("Please never climb on the balanced capstone or the standing stones, and leave every stone of the cairn where it lies.",
     "Peidiwch byth â dringo ar y maen capan cytbwys na’r meini hirion, a gadewch bob carreg o’r garnedd lle mae’n gorwedd."),

    ("## Samson’s Flail on the High Ground",
     "## Ffust Samson ar y Tir Uchel"),
    ("Across Pencaer the stones tell the story of this corner of Wales from its first farmers onwards. On the high ground above St Nicholas the people of the New Stone Age raised a slab on two pointed stones over a small chamber and heaped a cairn around it; in the Bronze Age people set up tall single stones at Ffynnon Druidion and Parc Hen; an old stone at the parish church carries the name of Tunccetace. Fenton and Lewis wrote down the cromlech above Trellys, Barnwell measured it, and the Royal Commission heard its name from the people of the parish. They called it Ffyst Samson, Samson’s flail, and it stands on the moor under that name still.[[cite:" + _ALL + "," + _IN + "," + _IT + "]]",
     "Ar draws Pen-caer mae’r meini yn adrodd hanes y gornel hon o Gymru o’i ffermwyr cyntaf ymlaen. Ar y tir uchel uwchben Sain Nicolas cododd pobl Oes Newydd y Cerrig slab ar ddau faen pigfain dros siambr fach a phentyrru carnedd o’i hamgylch; yn yr Oes Efydd cododd pobl feini unigol tal yn Ffynnon Druidion a Pharc Hen; mae hen faen yn eglwys y plwyf yn dwyn enw Tunccetace. Cofnododd Fenton a Lewis y gromlech uwchben Trellys, mesurodd Barnwell hi, a chlywodd y Comisiwn Brenhinol ei henw gan bobl y plwyf. Ffyst Samson, ffust Samson, oedd eu henw arni, ac mae’n sefyll ar y rhos dan yr enw hwnnw o hyd.[[cite:" + _ALL + "," + _IN + "," + _IT + "]]"),

    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-garn-gilfach-pencaer.html | Garn Gilfach, Pencaer",
     "-> place-garn-gilfach-pencaer.html | Garn Gilfach, Pen-caer"),
    ("-> place-carn-wnda-llanwnda.html | Carn Wnda, Llanwnda",
     "-> place-carn-wnda-llanwnda.html | Carn Wnda, Llanwnda"),
    ("-> place-garn-wen-and-pen-rhiw-tombs-of-goodwick.html | Garn Wen and Pen-rhiw, Goodwick",
     "-> place-garn-wen-and-pen-rhiw-tombs-of-goodwick.html | Garn Wen a Phen-rhiw, Wdig"),
    ("-> place-carregsamson.html | Carreg Samson, Abercastle",
     "-> place-carregsamson.html | Carreg Samson, Abercastell"),
    ("-> person-samson.html | Saint Samson of Dol",
     "-> person-samson.html | Samson Sant o Dol"),
    ("-> place-carreg-coetan-arthur-chambered-tomb.html | Carreg Coetan Arthur, Newport",
     "-> place-carreg-coetan-arthur-chambered-tomb.html | Carreg Coetan Arthur, Trefdraeth"),
    ("-> place-pentreifan.html | Pentre Ifan",
     "-> place-pentreifan.html | Pentre Ifan"),
    ("-> place-rhos-y-clegyrn-and-the-crosses-of-pencaer.html | Rhos y Clegyrn and the Crosses of Pencaer",
     "-> place-rhos-y-clegyrn-and-the-crosses-of-pencaer.html | Rhos y Clegyrn a Chroesau Pen-caer"),
    ("-> place-fishguard.html | Carreg Wastad",
     "-> place-fishguard.html | Carreg Wastad"),
    ("-> event-the-last-invasion-of-britain.html | The Last Invasion of Britain, 1797",
     "-> event-the-last-invasion-of-britain.html | Y Goresgyniad Olaf, 1797"),
    ("-> town-fishguard.html | Fishguard",
     "-> town-fishguard.html | Abergwaun"),
    ("-> town-goodwick.html | Goodwick",
     "-> town-goodwick.html | Wdig"),
    ("-> story-great-stone-tombs-of-wales.html | The Great Stone Tombs of Wales",
     "-> story-great-stone-tombs-of-wales.html | Beddau Mawr Carreg Cymru"),
    ("-> place-stones-of-llygad-y-cleddau-summerton-and-tre-seisyllt.html | Standing Stones of Llygad-y-Cleddau, Summerton and Tre-Seisyllt",
     "-> place-stones-of-llygad-y-cleddau-summerton-and-tre-seisyllt.html | Meini Hirion Llygad-y-Cleddau, Summerton a Thre-Seisyllt"),
])

PLACES = [
    ("ffyst-samson-and-the-stones-of-pencaer", "Ffyst Samson and the Standing Stones of Pencaer", "Ffyst Samson a Meini Hirion Pencaer", "ancient", 51.97320, -5.05009,
     "Neolithic", "dolmen", "",
     "Three scheduled monuments on Pencaer west of Fishguard: the Ffyst Samson (Trefflys) burial chamber, its capstone balanced on two pointed stones, and the Ffynnon Druidion and Parc Hen standing stones.",
     "Tair heneb gofrestredig ar Ben-caer i’r gorllewin o Abergwaun: siambr gladdu Ffyst Samson (Trefflys), a’i maen capan wedi’i gydbwyso ar ddau faen pigfain, a meini hirion Ffynnon Druidion a Pharc Hen."),
]

PHOTOS = {
 "ffyst-samson-and-the-stones-of-pencaer": ("Cromlech Ffyst Samson - Ffyst Samson cromlech - geograph.org.uk - 7560851.jpg", "Ffyst Samson, the burial chamber at Trefflys on Pencaer, its capstone on two pointed uprights", "Ffyst Samson, y siambr gladdu yn Nhrefflys ar Ben-caer, a’i maen capan ar ddau faen pigfain", "Alan Richards, CC BY-SA 2.0"),
}
