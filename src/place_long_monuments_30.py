"""The fuller place pages, monuments of Wales, batch 16, part 30 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): TWO shared Pembrokeshire pages.
Page 1, "bedd-yr-afanc-and-mountain-tombs", pinned at Bedd yr Afanc: Bedd yr Afanc Burial Chamber, Eglwyswrw (PE122)
and Mountain Burial Chamber, Mynachlog-ddu (PE039), in the Preseli hills.
Page 2, "tombs-of-dewisland", pinned at the Solva (St Elvis) chambers: Burial Chamber, Solva (PE043), Lower Tregennis
Burial Chamber, St Davids (PE421), Lecha Burial Chamber (PE028), White House Burial Chamber, Llanrhian (PE159) and
Tre-Ffynnon Burial Chamber, Brawdy (PE027).
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night16.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and old printed accounts read on
archive.org: the Royal Commission's Inventory of the Ancient Monuments in Wales and Monmouthshire, VII, County of
Pembroke (1925; scan bwb_KV-186-425): pp. xxxiii-xxxv (H. H. Thomas on the Prescelly stones), p. 157 (Tre-ffynnon
Cromlech, parish of Llandeloy), pp. 171-172 (Lecha Cromlech and the moat, parish of Llanhywel), p. 242 (Mountain
Cromlech and the Stones of the Sons of Arthur, parish of Mynachlog Ddu), p. 320 (Carn Llidi), pp. 337-338
(Llandrudion), p. 368 (the St Elvies cromlechs and church); Richard Fenton, A Historical Tour through Pembrokeshire
(1811; Wellcome copy b22013179), p. 18 note (the word cromlech), p. 134 (Llandridion), p. 137 (Solva) and pp. 140-142 (St Elwys and
Llechvaen); Samuel Lewis, A Topographical Dictionary of Wales (1834), vol. 1 'Elvis (St.)' and 'Eglwys Wrw', vol. 2
'Mynachlog-ddu'; S. Baring-Gould and John Fisher, The Lives of the British Saints, vol. 1 (1907), pp. 128-132
(S. Ailbe); Geiriadur Prifysgol Cymru for afanc, bedd, llech, llechfaen, ffynnon and tref. Reused keys, checked
by earlier threads: g44-bbc-afanc and lg-gerald-teifi (the afanc and the beaver), pm-wald-dwb (Waldo Williams),
m29-gpc-parc.
Care taken: the 1939 dig at Bedd yr Afanc is given as Cadw gives it (a date only; no finds invented). The Inventory
and Cadw count the Mountain stones differently (five supporters in 1914; one side stone under the capstone and three
to the west today): each is given as its own source has it. Fenton's 'Llechvaen' cromlech is given in his words and
not said to be the same stones as the St Elvies cromlechs; the Inventory lists only those two cromlechs in the
parish. The Inventory's St Elvies figures were read on the page image (n573): 10½ feet broad, both capstones 2½ feet thick,
visited 13 April 1921; the page uses Cadw's thicknesses.
The Inventory's OCR text reads 1928 for Thomas's paper; the page image (scan leaf n50, p. xxxiii) reads 19th April,
1923, and the page gives that date. Baring-Gould's own doubts about the Irish Life are not repeated;
the baptism of Dewi by Ailbe is given as the Life tells it. No tradition is tied to a tomb unless a source ties it.
Distances from lat/lon (Cadw records; Pentre Ifan 51.999, -4.770; Carn Menyn 51.960, -4.703; Gors Fawr 51.931,
-4.715; Carreg Coetan Arthur 52.019, -4.828; Cerrig y Gof 52.01367, -4.86266; St Davids 51.881, -5.266; Coetan Arthur
51.90448, -5.30815; Carreg Samson 51.960, -5.135; Haverfordwest 51.801, -4.969): Bedd yr Afanc to Mountain 3.7 miles
ESE; Pentre Ifan 1.6 miles NNW of Bedd yr Afanc; Carn Menyn 2.6 miles ESE of Bedd yr Afanc and 1.4 miles W of
Mountain; Gors Fawr 3.7 miles SSE of Bedd yr Afanc and 2.9 miles SW of Mountain; Carreg Coetan Arthur 4.2 miles NW and
Cerrig y Gof 5.2 miles WNW of Bedd yr Afanc. St Davids to Solva chambers 3.7 miles E; to Lower Tregennis 2.4 miles
WSW; to Lecha 3.8 miles ENE; to White House 4.9 miles ENE; to Tre-ffynnon 6.6 miles ENE; Solva chambers to Lecha 2.0
miles N; Lecha to White House 1.2 miles NE; White House to Tre-ffynnon 1.7 miles E; Lower Tregennis to Coetan Arthur
2.8 miles N; Tre-ffynnon to Carreg Samson 3.2 miles N; White House to Carreg Samson 3.5 miles NNE; Solva chambers to
Haverfordwest 10.2 miles ESE.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres and feet only for
sizes; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix
m30-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_GPC = ("Geiriadur Prifysgol Cymru, the University of Wales Dictionary of the Welsh Language", "Geiriadur Prifysgol Cymru")
_GPCU = "https://geiriadur.ac.uk/gpc/servlet?func=entry&id="
_INVT = "Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire, An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII: County of Pembroke (London: HMSO, 1925)"
_INV = ("Royal Commission on Ancient Monuments in Wales (scan on the Internet Archive)",
        "Comisiwn Brenhinol Henebion Cymru (sgan ar yr Internet Archive)")
_INVU = _IA + "bwb_KV-186-425"
_FENT = "Richard Fenton, A Historical Tour through Pembrokeshire (London, 1811)"
_FEN = ("Richard Fenton (Wellcome Collection copy on the Internet Archive)", "Richard Fenton (copi Casgliad Wellcome ar yr Internet Archive)")
_FENU = _IA + "b22013179"
_LEW = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")

# page 1 keys
_BA = "m30-cadw-afanc"
_MO = "m30-cadw-mountain"
_IM = "m30-inv-mountain"
_TH = "m30-inv-thomas"
_LM = "m30-lewis-mynachlog"
_LE = "m30-lewis-eglwyswrw"
_GA = "m30-gpc-afanc"
_GB = "m30-gpc-bedd"
_BBC = "g44-bbc-afanc"
_GER = "lg-gerald-teifi"
_WAL = "pm-wald-dwb"
_P1 = _BA + "," + _MO
# page 2 keys
_SO = "m30-cadw-solva"
_TR = "m30-cadw-tregennis"
_LC = "m30-cadw-lecha"
_WH = "m30-cadw-whitehouse"
_TF = "m30-cadw-treffynnon"
_ISE = "m30-inv-stelvies"
_ILC = "m30-inv-lecha"
_ITF = "m30-inv-treffynnon"
_ILL = "m30-inv-llandrudion"
_ICL = "m30-inv-carnllidi"
_ITG = "m30-inv-treginnis"
_FSE = "m30-fenton-stelwys"
_FLL = "m30-fenton-llandridion"
_FCR = "m30-fenton-cromlech"
_LSE = "m30-lewis-elvis"
_LBS = "m30-lbs-ailbe"
_GL = "m30-gpc-llech"
_GLF = "m30-gpc-llechfaen"
_GF = "m30-gpc-ffynnon"
_GT = "m30-gpc-tref"
_GP = "m29-gpc-parc"
_P2 = _SO + "," + _TR + "," + _LC + "," + _WH + "," + _TF


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources: Cadw ----------
CITES[_BA] = src(
    "Cadw: PE122", "Cadw: PE122", "Bedd yr Afanc Burial Chamber, Eglwyswrw, scheduled monument PE122", *_CADW,
    "Cadw’s description: a chambered tomb of the Neolithic (c. 4,400–2,900 BC). A long, low cairn about 18 m long, 10.6 m wide and 0.5 m high, oriented east–west. Within it is a ‘gallery grave’, a long, simple, parallel-sided structure open at one short end. The passage has its entrance on the east and is made of about 10 pairs of upright stones, 1 m wide and up to 0.5 m high. It leads to a small circular chamber at the west end, marked out by seven boulders of roughly similar size, c. 2 m by 1.8 m. No capstones survive. The name translates as ‘the grave of the monster’; the site was excavated in 1939.",
    "Disgrifiad Cadw: beddrod siambr o’r cyfnod Neolithig (tua 4,400–2,900 CC). Carnedd hir, isel tua 18 m o hyd, 10.6 m o led a 0.5 m o uchder, yn rhedeg o’r dwyrain i’r gorllewin. Ynddi mae ‘bedd oriel’, adeiladwaith hir, syml ag ochrau cyfochrog, yn agored ar un pen byr. Mae mynedfa’r cyntedd ar y dwyrain ac mae wedi’i wneud o tua 10 pâr o feini unionsyth, 1 m o led a hyd at 0.5 m o uchder. Mae’n arwain at siambr gron fach ar y pen gorllewinol, wedi’i nodi gan saith clogfaen o faint tebyg, tua 2 m wrth 1.8 m. Nid oes maen capan wedi goroesi. Ystyr yr enw yw ‘bedd yr anghenfil’; cloddiwyd y safle yn 1939.",
    url=_AM + "128126-bedd-yr-afanc-burial-chamber-eglwyswrw")
CITES[_MO] = src(
    "Cadw: PE039", "Cadw: PE039", "Mountain Burial Chamber, Mynachlog-ddu, scheduled monument PE039", *_CADW,
    "Cadw’s description: a Neolithic burial chamber, now ruined. A large capstone lies mainly on the ground of a hedge bank, but is held up at its northern end by one side stone, with three further side stones to the west of the capstone and the hedge bank. The capstone runs through the hedge bank into a second field and measures 4 m square. The mound round it is at least partly natural, with two stones that seem to be outcrop within its structure.",
    "Disgrifiad Cadw: siambr gladdu Neolithig, sydd bellach yn adfail. Mae maen capan mawr yn gorwedd ar y ddaear yn bennaf mewn clawdd, ond fe’i delir i fyny ar ei ben gogleddol gan un maen ochr, a thri maen ochr arall i’r gorllewin o’r maen capan a’r clawdd. Mae’r maen capan yn rhedeg drwy’r clawdd i ail gae ac mae’n 4 m wrth 4 m. Mae’r twmpath o’i gwmpas yn naturiol o leiaf yn rhannol, a dau faen ynddo sy’n ymddangos yn frigiad craig.",
    url=_AM + "130580-mountain-burial-chamber-mynachlog-ddu")
CITES[_SO] = src(
    "Cadw: PE043", "Cadw: PE043", "Burial Chamber, Solva, scheduled monument PE043", *_CADW,
    "Cadw’s description: on flat ground 400 m from the sea, where two paths meet on the National Park footpath. A large capstone 3.3 m long, 2.4 m wide and 0.7 m thick, held up on the south by a small side stone 0.7 m high. The chamber is about 4 m square inside and at most 1 m high; it is open on the east, and its other sides are closed by several small boulders at ground level. A group of small boulders lies in a mound all round this chamber and joins it to a second group of massive stones: two large side stones with a massive probable capstone between them. The easternmost side stone has been used as a gatepost and has an iron rod in it; it is 2 m long, 0.7 m wide and 1.5 m high. That capstone is 2.7 m square and 0.6 m thick. The westernmost side stone is 1 m high, 2 m wide and 0.6 m thick.",
    "Disgrifiad Cadw: ar dir gwastad 400 m o’r môr, lle mae dau lwybr yn cyfarfod ar lwybr y Parc Cenedlaethol. Maen capan mawr 3.3 m o hyd, 2.4 m o led a 0.7 m o drwch, wedi’i gynnal ar y de gan faen ochr bach 0.7 m o uchder. Mae’r siambr tua 4 m wrth 4 m y tu mewn ac 1 m o uchder ar y mwyaf; mae’n agored ar y dwyrain, a’i hochrau eraill wedi’u cau gan sawl clogfaen bach ar lefel y ddaear. Mae grŵp o glogfeini bach yn gorwedd mewn twmpath o gwmpas y siambr hon ac yn ei chysylltu ag ail grŵp o feini anferth: dau faen ochr mawr a maen capan anferth tebygol rhyngddynt. Defnyddiwyd y maen ochr mwyaf dwyreiniol yn bostyn llidiart ac mae rhoden haearn ynddo; mae’n 2 m o hyd, 0.7 m o led ac 1.5 m o uchder. Mae’r maen capan hwnnw’n 2.7 m wrth 2.7 m a 0.6 m o drwch. Mae’r maen ochr mwyaf gorllewinol yn 1 m o uchder, 2 m o led a 0.6 m o drwch.",
    url=_AM + "128329-burial-chamber-solva")
CITES[_TR] = src(
    "Cadw: PE421", "Cadw: PE421", "Lower Tregennis Burial Chamber, St Davids, scheduled monument PE421", *_CADW,
    "Cadw’s description: a Neolithic burial chamber on a headland overlooking Ramsey Sound, in a disturbed area that may be the result of quarrying. Two upright stones 1.1 m and 0.8 m high, a probable fallen side stone 0.7 by 0.7 by 0.3 m and a displaced capstone about 1.4 by 1.3 m, with other stones which may mark a ruined chamber or passage to the south.",
    "Disgrifiad Cadw: siambr gladdu Neolithig ar bentir uwchben Swnt Dewi, mewn llecyn wedi’i aflonyddu a allai fod yn ganlyniad cloddio cerrig. Dau faen unionsyth 1.1 m a 0.8 m o uchder, maen ochr tebygol sydd wedi syrthio, 0.7 wrth 0.7 wrth 0.3 m, a maen capan wedi’i symud tua 1.4 wrth 1.3 m, a meini eraill a allai nodi siambr neu gyntedd adfeiliedig i’r de.",
    url=_AM + "130396-lower-tregennis-burial-chamber-st-davids-and-the-cathedral-close")
CITES[_LC] = src(
    "Cadw: PE028", "Cadw: PE028", "Lecha Burial Chamber, Solva, scheduled monument PE028", *_CADW,
    "Cadw’s description: an enormous capstone 5.3 m long, 3.7 m wide and at most 1.3 m thick, resting on two small side boulders, with another boulder against the capstone. The chamber is 0.1 m high. A large natural lump of rock lies a little uphill.",
    "Disgrifiad Cadw: maen capan anferth 5.3 m o hyd, 3.7 m o led ac 1.3 m o drwch ar y mwyaf, yn gorffwys ar ddau glogfaen ochr bach, a chlogfaen arall yn erbyn y maen capan. Mae’r siambr yn 0.1 m o uchder. Mae talp mawr naturiol o graig ychydig i fyny’r llethr.",
    url=_AM + "130189-lecha-burial-chamber-solva")
CITES[_WH] = src(
    "Cadw: PE159", "Cadw: PE159", "White House Burial Chamber, Llanrhian, scheduled monument PE159", *_CADW,
    "Cadw’s description: in the middle of a field, a large collapsed capstone and at least two uprights, on a low mound about 0.1 m above the ground round it.",
    "Disgrifiad Cadw: yng nghanol cae, maen capan mawr wedi cwympo ac o leiaf ddau faen unionsyth, ar dwmpath isel tua 0.1 m uwchlaw’r tir o’i gwmpas.",
    url=_AM + "132107-white-house-burial-chamber-llanrhian")
CITES[_TF] = src(
    "Cadw: PE027", "Cadw: PE027", "Tre-Ffynnon Burial Chamber, Brawdy, scheduled monument PE027", *_CADW,
    "Cadw’s description: a burial chamber open on its northern side, with a base 2 m square formed by three large uprights, each about 0.7 m high. The displaced capstone rests on the eastern upright and on the ground at its northern end.",
    "Disgrifiad Cadw: siambr gladdu sy’n agored ar ei hochr ogleddol, â sylfaen 2 m wrth 2 m wedi’i ffurfio gan dri maen unionsyth mawr, pob un tua 0.7 m o uchder. Mae’r maen capan, sydd wedi’i symud, yn gorffwys ar y maen unionsyth dwyreiniol ac ar y ddaear wrth ei ben gogleddol.",
    url=_AM + "131842-tre-ffynnon-burial-chamber-brawdy")

# ---------- the sources: the 1925 Inventory ----------
CITES[_IM] = src(
    "RCAHMW Inventory, 1925, p. 242", "Rhestr CBHC, 1925, t. 242", _INVT + ", p. 242, nos. 728–729", *_INV,
    "No. 728, Mountain Cromlech (parish of Mynachlog Ddu): ‘When perfect this cromlech must have been a fine example of its class. Five supporters remain, four being prostrate and one leaning slightly over. The capstone is about 12 feet in length; it is partially concealed by a hedge which is carried over it. The remains stand in the centre of a low mound having a base circumference of some 270 feet; but it is not clear whether the cromlech was wholly or partially covered or merely stood upon the mound’. ‘It is asserted that this object of antiquity, which is locally known as Mountain Cromlech from the farm of that name, was deliberately destroyed.’ Visited 22 September 1914. No. 729, The Stones of the Sons of Arthur: two erect stones 30 feet apart, about 150 yards south-east of Ty newydd farmhouse in Cwm Cerwyn, 75 and 80 inches high, visited 24 September 1914; the note ties the name to the hunting of the Twrch Trwyth, ‘where four of Arthur’s champions were killed’; the name ‘Cerrig meibion Arthur’ ‘seems to point to a group of distinct monoliths erected to commemorate some tragic event, rather than to a cromlech’.",
    "Rhif 728, Mountain Cromlech (plwyf Mynachlog-ddu): ‘When perfect this cromlech must have been a fine example of its class. Five supporters remain, four being prostrate and one leaning slightly over. The capstone is about 12 feet in length; it is partially concealed by a hedge which is carried over it. The remains stand in the centre of a low mound having a base circumference of some 270 feet; but it is not clear whether the cromlech was wholly or partially covered or merely stood upon the mound’. ‘It is asserted that this object of antiquity, which is locally known as Mountain Cromlech from the farm of that name, was deliberately destroyed.’ Ymwelwyd 22 Medi 1914. Rhif 729, Cerrig Meibion Arthur: dau faen unionsyth 30 troedfedd oddi wrth ei gilydd, tua 150 llath i’r de-ddwyrain o ffermdy Tŷ Newydd yng Nghwm Cerwyn, 75 ac 80 modfedd o uchder, ymwelwyd 24 Medi 1914; mae’r nodyn yn cysylltu’r enw â hela’r Twrch Trwyth, ‘where four of Arthur’s champions were killed’; the name ‘Cerrig meibion Arthur’ ‘seems to point to a group of distinct monoliths erected to commemorate some tragic event, rather than to a cromlech’.",
    url=_INVU)
CITES[_TH] = src(
    "RCAHMW Inventory, 1925, pp. xxxiii–xxxv", "Rhestr CBHC, 1925, tt. xxxiii–xxxv", _INVT + ", Introduction, pp. xxxiii–xxxv", *_INV,
    "Extracts from the paper read on 19 April 1923 by H. H. Thomas, petrologist to the Geological Survey, before the Society of Antiquaries of London: the Prescelly Mountains ‘form a linear elevated tract of country, with an east-and-west extension of about seven miles’; ‘They lie near the northern coast of Pembrokeshire’; ‘from Crymmych Arms on the East to Rosebush on the West, and along their crests runs that most ancient of western ways now known as the Ffordd Fflemming’; the dolerites of Stonehenge ‘are to be matched in all their macroscopic and microscopic details with the dolerites that outcrop along the Prescelly Range, especially in the outcrops of Carn Meini and Cerrig Marchogion’, and its rhyolites with those ‘at Carn Alw’; the late Rev. W. Done Bushell called Prescelly ‘a “prehistoric Westminster”’; ‘Dolmens and the remains of stone-circles are extremely numerous—dolmens more particularly on the northern side of the range, and circles to the south and south-east.’ The Prescelly dolerite is marked by ‘irregularly bounded circular or ovoid opaque white or pinkish patches’; of the ice-carried boulders, ‘when an envelope was drawn around the occurrences it was found that the axis of the envelope pointed directly to the Prescelly Mountains’, and ‘Subsequently, on visiting the Prescelly Mountains, it was satisfactory to find the rock in situ’. The stones came from a small area ‘to the immediate south and south-east of Carn Meini and Carn Alw’; ‘It is probably more than a coincidence that this area, clearly indicated by geological evidence as the source of the Stonehenge Foreign Stones, should contain one of the richest collections of megalithic remains in Britain’; ‘It is my settled opinion that the facts and motives can only be explained by postulating the removal of a venerated stone-circle from the eastern end of the Prescelly Mountains to Salisbury Plain.’",
    "Dyfyniadau o’r papur a ddarllenwyd ar 19 Ebrill 1923 gan H. H. Thomas, petrolegydd yr Arolwg Daearegol, gerbron Cymdeithas Hynafiaethwyr Llundain: mae Mynyddoedd y Preseli ‘form a linear elevated tract of country, with an east-and-west extension of about seven miles’; ‘They lie near the northern coast of Pembrokeshire’; ‘from Crymmych Arms on the East to Rosebush on the West, and along their crests runs that most ancient of western ways now known as the Ffordd Fflemming’; mae doleritau Côr y Cewri ‘are to be matched in all their macroscopic and microscopic details with the dolerites that outcrop along the Prescelly Range, especially in the outcrops of Carn Meini and Cerrig Marchogion’, a’i rhyolitau â’r rhai ‘at Carn Alw’; galwodd y diweddar Barch. W. Done Bushell y Preseli yn ‘a “prehistoric Westminster”’; ‘Dolmens and the remains of stone-circles are extremely numerous—dolmens more particularly on the northern side of the range, and circles to the south and south-east.’ Mae dolerit y Preseli wedi’i nodi gan ‘irregularly bounded circular or ovoid opaque white or pinkish patches’; am y clogfeini a gludwyd gan yr iâ, ‘when an envelope was drawn around the occurrences it was found that the axis of the envelope pointed directly to the Prescelly Mountains’, a ‘Subsequently, on visiting the Prescelly Mountains, it was satisfactory to find the rock in situ’. Daeth y meini o ardal fach ‘to the immediate south and south-east of Carn Meini and Carn Alw’; ‘It is probably more than a coincidence that this area, clearly indicated by geological evidence as the source of the Stonehenge Foreign Stones, should contain one of the richest collections of megalithic remains in Britain’; ‘It is my settled opinion that the facts and motives can only be explained by postulating the removal of a venerated stone-circle from the eastern end of the Prescelly Mountains to Salisbury Plain.’",
    url=_INVU)
CITES[_ISE] = src(
    "RCAHMW Inventory, 1925, p. 368", "Rhestr CBHC, 1925, t. 368", _INVT + ", p. 368, nos. 1030–1034 (parish of St Elvies)", *_INV,
    "No. 1030, Cromlechs: ‘A few yards south-west of the ruined church of St. Teilo (No. 1034), are the remains of two cromlechs. Until about the year 1890 they were intact; the tenant then blasted and carted away two of the supporters of the eastern cromlech after he had succeeded in dislodging the capstones of both.’ The larger capstone 12 feet long and 10½ feet broad, the other 8 feet by 5 feet, both 2½ feet thick; supports 3 to 4 feet high; ‘several of the plinth stones, about 3 feet high, are still in situ to the east of the ruined structures, which themselves stand upon a slight and roughly circular elevation.’ Visited 13 April 1921. No. 1034, Site of Parish Church: in the Taxatio of 1291 ‘the church of Llanelvech is entered’; ‘Though the parish is called after St. Ailvyw (anglicised into Elvie), the church was dedicated to St. Teilo’; its foundations lie in the yard of St Elvies farm, about 35 feet by 17; its font is now in the church of St Aidan, Solva; the last marriage in the church took place about 1822. No. 1031, Dinas Fawr, a promontory in the south of the parish, once cut off from the mainland by a rampart. No. 1032, Ffynnon Dogfael, now covered over; the field south-west of it is called Parc Ffynnon Dogvael. No. 1033: according to the Pem. Arch. Survey a stone with an incised cross within a circle was on the western gatepost in the second gateway on the road from St Elvies farmhouse to Solva; a footnote says a cross-incised stone, probably that one, was discovered in the neighbourhood in July 1925.",
    "Rhif 1030, Cromlechi: ‘A few yards south-west of the ruined church of St. Teilo (No. 1034), are the remains of two cromlechs. Until about the year 1890 they were intact; the tenant then blasted and carted away two of the supporters of the eastern cromlech after he had succeeded in dislodging the capstones of both.’ Y maen capan mwyaf yn 12 troedfedd o hyd a 10½ troedfedd o led, y llall yn 8 troedfedd wrth 5, y ddau’n 2½ troedfedd o drwch; y cynheiliaid yn 3 i 4 troedfedd o uchder; ‘several of the plinth stones, about 3 feet high, are still in situ to the east of the ruined structures, which themselves stand upon a slight and roughly circular elevation.’ Ymwelwyd 13 Ebrill 1921. Rhif 1034, Safle Eglwys y Plwyf: yn Nhaxatio 1291 ‘the church of Llanelvech is entered’; ‘Though the parish is called after St. Ailvyw (anglicised into Elvie), the church was dedicated to St. Teilo’; mae ei sylfeini yn iard fferm Llaneilfyw, tua 35 troedfedd wrth 17; mae ei bedyddfaen bellach yn eglwys Sant Aidan, Solfach; bu’r briodas olaf yn yr eglwys tua 1822. Rhif 1031, Dinas Fawr, pentir yn ne’r plwyf, a dorrwyd unwaith oddi wrth y tir mawr gan ragfur. Rhif 1032, Ffynnon Dogfael, wedi’i gorchuddio bellach; gelwir y cae i’r de-orllewin ohoni yn Parc Ffynnon Dogvael. Rhif 1033: yn ôl y Pem. Arch. Survey roedd carreg â chroes wedi’i thorri o fewn cylch ar bostyn gorllewinol yr ail lidiart ar y ffordd o ffermdy Llaneilfyw i Solfach; dywed troednodyn i garreg â chroes arni, honno yn ôl pob tebyg, gael ei darganfod yn y gymdogaeth ym mis Gorffennaf 1925.",
    url=_INVU)
CITES[_ILC] = src(
    "RCAHMW Inventory, 1925, pp. 171–172", "Rhestr CBHC, 1925, tt. 171–172", _INVT + ", pp. 171–172, nos. 500–501 (parish of Llanhywel)", *_INV,
    "No. 500, Lecha Cromlech: ‘On the farm of Lecha [Lleché or Llechau, the stones] are the remains of a cromlech which would appear to have sunk into the soft soil from the weight of the superincumbent capstone’; ‘The capstone measures some 15 feet by 11 feet, and about 4 feet in thickness. The Pem. Arch. Survey speaks of two mounds here, but only one exists at present.’ Visited 19 April 1921. No. 501: about 200 yards south of the cromlech is a homestead moat, 10 feet wide and still holding water, the outside measurements of the work being 25 yards by 24; its water flows into the river Solva, which there forms the boundary between the parishes of Llanhywel and Whitchurch.",
    "Rhif 500, Cromlech Lecha: ‘On the farm of Lecha [Lleché or Llechau, the stones] are the remains of a cromlech which would appear to have sunk into the soft soil from the weight of the superincumbent capstone’; ‘The capstone measures some 15 feet by 11 feet, and about 4 feet in thickness. The Pem. Arch. Survey speaks of two mounds here, but only one exists at present.’ Ymwelwyd 19 Ebrill 1921. Rhif 501: tua 200 llath i’r de o’r gromlech mae ffos amgylchynol hen dyddyn, 10 troedfedd o led ac yn dal dŵr o hyd, a’r gwaith yn 25 llath wrth 24 o’r tu allan; mae ei dŵr yn llifo i afon Solfach, sydd yno’n ffin rhwng plwyfi Llanhywel a Thregroes.",
    url=_INVU)
CITES[_ITF] = src(
    "RCAHMW Inventory, 1925, p. 157", "Rhestr CBHC, 1925, t. 157", _INVT + ", p. 157, no. 435 (parish of Llandeloy)", *_INV,
    "No. 435, the Tre-ffynnon cromlech, about 500 yards east of the hamlet of Tre-ffynnon: ‘a partly ruined structure standing conspicuously 400 feet above sea level’. ‘It consists of a capstone 8½ feet by 6 feet, now partially fallen, and three massive supporting boulders so arranged as to form the three sides of an enclosure or chamber, 6 feet by 5 feet. The supporters have an average height of 3 feet. The grave lies open to the north side, but there can be no doubt that it was originally closed up like the other sides’; ‘When perfect the exterior must have had the appearance of a low and square stone chest. The interior has been filled with field-gathered stones’; ‘Some years ago several flagstones were met with in the course of ploughing a few yards from the cromlech. There are no traces of a mound’. Visited 27 April 1921.",
    "Rhif 435, cromlech Tre-ffynnon, tua 500 llath i’r dwyrain o bentrefan Tre-ffynnon: ‘a partly ruined structure standing conspicuously 400 feet above sea level’. ‘It consists of a capstone 8½ feet by 6 feet, now partially fallen, and three massive supporting boulders so arranged as to form the three sides of an enclosure or chamber, 6 feet by 5 feet. The supporters have an average height of 3 feet. The grave lies open to the north side, but there can be no doubt that it was originally closed up like the other sides’; ‘When perfect the exterior must have had the appearance of a low and square stone chest. The interior has been filled with field-gathered stones’; ‘Some years ago several flagstones were met with in the course of ploughing a few yards from the cromlech. There are no traces of a mound’. Ymwelwyd 27 Ebrill 1921.",
    url=_INVU)
CITES[_ILL] = src(
    "RCAHMW Inventory, 1925, pp. 337–338", "Rhestr CBHC, 1925, tt. 337–338", _INVT + ", pp. 337–338, no. 985 (parish of St Davids)", *_INV,
    "No. 985, Llandrudion Cromlech: ‘This cromlech does not now exist, and it is only known by Fenton’s account (Tour, p. 134) which runs, “a large cromlech in a field adjoining the road”’; Manby (1801) says it was standing in his day; the site was probably a rise in the field at the village of Nine Wells; a note says the proper form of the name is Llandrudion and ‘It has nothing to do with Druids.’",
    "Rhif 985, Cromlech Llandrudion: ‘This cromlech does not now exist, and it is only known by Fenton’s account (Tour, p. 134) which runs, “a large cromlech in a field adjoining the road”’; dywed Manby (1801) ei bod yn sefyll yn ei ddydd ef; mae’n debyg mai codiad yn y cae ym mhentref Nine Wells oedd y safle; dywed nodyn mai Llandrudion yw ffurf gywir yr enw ac ‘It has nothing to do with Druids.’",
    url=_INVU)
CITES[_ICL] = src(
    "RCAHMW Inventory, 1925, p. 320", "Rhestr CBHC, 1925, t. 320", _INVT + ", p. 320, no. 935 (parish of St Davids)", *_INV,
    "No. 935, Carn Llidi Cromlechs: ‘Two ruined cromlechs’ among the loose rocks of Carn Llidi; one capstone 70 inches long, 60 broad and 20 thick, still held by a single pillar 40 inches above the ground; the second capstone, 60 by 40 by 12 inches, standing on two pillars. Visited 7 October 1921.",
    "Rhif 935, Cromlechi Carn Llidi: ‘Two ruined cromlechs’ ymysg creigiau rhydd Carn Llidi; un maen capan 70 modfedd o hyd, 60 o led ac 20 o drwch, yn dal ar un piler 40 modfedd uwchlaw’r ddaear; yr ail faen capan, 60 wrth 40 wrth 12 modfedd, yn sefyll ar ddau biler. Ymwelwyd 7 Hydref 1921.",
    url=_INVU)
CITES[_ITG] = src(
    "RCAHMW Inventory, 1925, p. 332", "Rhestr CBHC, 1925, t. 332", _INVT + ", p. 332, field names of the parish of St Davids", *_INV,
    "In the list of field names of St Davids parish: ‘(xxvi) Parc y garreg (20 N.W.; lat. 51° 52’ 3”, long. 5° 18’ 40”). On Treginnis issa. Tithe Schedule, 2220.’",
    "Yn rhestr enwau caeau plwyf Tyddewi: ‘(xxvi) Parc y garreg (20 N.W.; lat. 51° 52’ 3”, long. 5° 18’ 40”). On Treginnis issa. Tithe Schedule, 2220.’",
    url=_INVU)

# ---------- the sources: Fenton, Lewis, the saints ----------
CITES[_FSE] = src(
    "Fenton, 1811, pp. 140–142", "Fenton, 1811, tt. 140–142", _FENT + ", pp. 140–142", *_FEN,
    "Beyond Solva: ‘A little beyond to the right of the road lies the small church of St. Elwys, a parish consisting of only two or three farms. Here on a point of land projecting into the sea, part of the tenement called after the church, there are several adits and other evidence of works once carried on there in search of silver mines, Temp. Eliz.’ ‘In this small parish on the farm of Llechvaen there is a large druidical monument of the Cromlech kind’; he adds that he scarce ever recollects ‘to have seen a Cromlech, if in a practicable or accessible situation, without a church not far off’.",
    "Y tu hwnt i Solfach: ‘A little beyond to the right of the road lies the small church of St. Elwys, a parish consisting of only two or three farms. Here on a point of land projecting into the sea, part of the tenement called after the church, there are several adits and other evidence of works once carried on there in search of silver mines, Temp. Eliz.’ ‘In this small parish on the farm of Llechvaen there is a large druidical monument of the Cromlech kind’; ychwanega mai prin y cofiai ‘to have seen a Cromlech, if in a practicable or accessible situation, without a church not far off’.",
    url=_FENU)
CITES["m30-fenton-solva"] = src(
    "Fenton, 1811, p. 137", "Fenton, 1811, t. 137", _FENT + ", p. 137", *_FEN,
    "‘Taking leave of my friend and Lanunwas, I descend to the little port of Solva, where within these twenty years a new town has sprung up, and the number of the shipping greatly increased. The estuary forms a curious inlet between two high hills, where a clear trout stream discharges itself’.",
    "‘Taking leave of my friend and Lanunwas, I descend to the little port of Solva, where within these twenty years a new town has sprung up, and the number of the shipping greatly increased. The estuary forms a curious inlet between two high hills, where a clear trout stream discharges itself’.",
    url=_FENU)
CITES[_FLL] = src(
    "Fenton, 1811, p. 134", "Fenton, 1811, t. 134", _FENT + ", p. 134", *_FEN,
    "On the road to Solva: ‘Hence for two miles through a good corn country to Llandridion, whose name implies its relationship to the Druids, a connexion farther proved by a large Cromlech having existed in a field adjoining the road’; then past ‘that conflux of springs, called in all maps and books of roads, “the Nine Wells”’.",
    "Ar y ffordd i Solfach: ‘Hence for two miles through a good corn country to Llandridion, whose name implies its relationship to the Druids, a connexion farther proved by a large Cromlech having existed in a field adjoining the road’; yna heibio i ‘that conflux of springs, called in all maps and books of roads, “the Nine Wells”’.",
    url=_FENU)
CITES[_FCR] = src(
    "Fenton, 1811, p. 18", "Fenton, 1811, t. 18", _FENT + ", p. 18, note (g)", *_FEN,
    "On the word: ‘As the recurrence of the term Cromlech will be frequent and unavoidable in the course of this work, my English readers may expect some explanation of it; the word literally means a stone that inclines or bends downwards’; ‘the Cromlech resting on one, two, three, or more supporters, is open, and the incumbent stone almost always with a considerable inclination.’",
    "Am y gair: ‘As the recurrence of the term Cromlech will be frequent and unavoidable in the course of this work, my English readers may expect some explanation of it; the word literally means a stone that inclines or bends downwards’; ‘the Cromlech resting on one, two, three, or more supporters, is open, and the incumbent stone almost always with a considerable inclination.’",
    url=_FENU)
CITES[_LSE] = src(
    "Lewis, 1834, ‘Elvis (St.)’", "Lewis, 1834, ‘Elvis (St.)’",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 1, ‘Elvis (St.)’", *_LEW,
    "‘ELVIS (ST.), a parish in the hundred of Dewisland, county of Pembroke, South Wales, 4 miles (E. by S.) from St. David’s, containing 44 inhabitants. This parish, which is situated on the shore of St. Bride’s bay’, ‘is one of the smallest in the principality, containing only two farms, which do not comprise together more than two hundred acres. An attempt to procure silver was once made here’; ‘The church, dedicated to St. Teilaw, is a small edifice’; ‘there is no enclosed churchyard, the funerals of deceased inhabitants being generally solemnized in the adjoining parishes of Brawdy and Whitchurch’.",
    "‘ELVIS (ST.), a parish in the hundred of Dewisland, county of Pembroke, South Wales, 4 miles (E. by S.) from St. David’s, containing 44 inhabitants. This parish, which is situated on the shore of St. Bride’s bay’, ‘is one of the smallest in the principality, containing only two farms, which do not comprise together more than two hundred acres. An attempt to procure silver was once made here’; ‘The church, dedicated to St. Teilaw, is a small edifice’; ‘there is no enclosed churchyard, the funerals of deceased inhabitants being generally solemnized in the adjoining parishes of Brawdy and Whitchurch’.",
    url=_IA + "topographicaldic11lewi")
CITES[_LM] = src(
    "Lewis, 1834, ‘Mynachlog-ddu’", "Lewis, 1834, ‘Mynachlog-ddu’",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 2, ‘Mynachlog-ddu’", *_LEW,
    "A parish in the hundred of Kemmes, 10 miles north by east of Narberth, with 447 inhabitants; ‘This parish is situated near the eastern extremity of the county, bordering upon Carmarthenshire, and comprises a large extent of land, of which a great portion is occupied by the Precelly mountain, but the remainder is enclosed and in a good state of cultivation’; ‘the river called the Eastern Cleddy has its source within its limits’; ‘The church, dedicated to St. Dogmael’.",
    "Plwyf yng nghantref Cemais, 10 milltir i’r gogledd wrth y dwyrain o Arberth, â 447 o drigolion; ‘This parish is situated near the eastern extremity of the county, bordering upon Carmarthenshire, and comprises a large extent of land, of which a great portion is occupied by the Precelly mountain, but the remainder is enclosed and in a good state of cultivation’; ‘the river called the Eastern Cleddy has its source within its limits’; ‘The church, dedicated to St. Dogmael’.",
    url=_IA + "topographicaldic12lewi")
CITES[_LE] = src(
    "Lewis, 1834, ‘Eglwys Wrw’", "Lewis, 1834, ‘Eglwys Wrw’",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 1, ‘Eglwys Wrw’", *_LEW,
    "A parish in the hundred of Kemmes, 6 miles south-south-west of Cardigan, with 563 inhabitants; ‘This parish anciently formed an inferior lordship, dependent on the superior one of Kemmes: it is intersected by the river Nevern, and is included in a very mountainous district, of which the most remarkable summit is that called Percelly’, ‘forming the centre of a long range extending across the county in a direction from east to west’; ‘The church is dedicated to St. Eirw; and in the time of Elizabeth there was a chantry chapel in the churchyard, said to have contained the tomb of this saint. Near the church is a large tumulus.’",
    "Plwyf yng nghantref Cemais, 6 milltir i’r de-dde-orllewin o Aberteifi, â 563 o drigolion; ‘This parish anciently formed an inferior lordship, dependent on the superior one of Kemmes: it is intersected by the river Nevern, and is included in a very mountainous district, of which the most remarkable summit is that called Percelly’, ‘forming the centre of a long range extending across the county in a direction from east to west’; ‘The church is dedicated to St. Eirw; and in the time of Elizabeth there was a chantry chapel in the churchyard, said to have contained the tomb of this saint. Near the church is a large tumulus.’",
    url=_IA + "topographicaldic11lewi")
CITES[_LBS] = src(
    "Lives of the British Saints, vol. I, pp. 128–132", "Lives of the British Saints, cyf. I, tt. 128–132",
    "S. Baring-Gould and John Fisher, The Lives of the British Saints, vol. I (Honourable Society of Cymmrodorion, 1907), pp. 128–132: S. Ailbe",
    "S. Baring-Gould and John Fisher (scan on the Internet Archive)", "S. Baring-Gould a John Fisher (sgan ar yr Internet Archive)",
    "‘According to the Welsh genealogies Ailbe or Elfyw was a son of Dirdan’; ‘His mother was Banhadlen, or Danadlwen, daughter of Cynyr of Caergawch, and sister of S. Non. This would make him belong to the same generation as S. David.’ Their table makes him Bishop of Emly. ‘He is known in Wales as Ailfyw or Elfyw, who founded a church, now a ruin, called S. Elvis, in Welsh Llanailfyw, or -elfyw, near S. David’s, consequently near where lived his aunt, S. Non.’ In the Irish Life, Ailbe ‘remained in Menevia till David was born, his cousin if we accept the Welsh genealogies, and it was he who baptised and fostered him’; ‘In the Vita S. David he is called Heluus.’",
    "‘According to the Welsh genealogies Ailbe or Elfyw was a son of Dirdan’; ‘His mother was Banhadlen, or Danadlwen, daughter of Cynyr of Caergawch, and sister of S. Non. This would make him belong to the same generation as S. David.’ Mae eu tabl yn ei wneud yn Esgob Emly. ‘He is known in Wales as Ailfyw or Elfyw, who founded a church, now a ruin, called S. Elvis, in Welsh Llanailfyw, or -elfyw, near S. David’s, consequently near where lived his aunt, S. Non.’ Yn y Fuchedd Wyddelig, arhosodd Ailbe ‘in Menevia till David was born, his cousin if we accept the Welsh genealogies, and it was he who baptised and fostered him’; ‘In the Vita S. David he is called Heluus.’",
    url=_IA + "livesofbritishsa01bariuoft")

# ---------- the sources: Geiriadur Prifysgol Cymru ----------
CITES[_GA] = src(
    "GPC: afanc", "GPC: afanc", "Geiriadur Prifysgol Cymru, ‘afanc’", *_GPC,
    "afanc, masculine noun, plural afancod: ‘beaver’, and a water monster; also crocodile or alligator; older form addanc. Among the examples: the Peredur story in the White Book of Rhydderch (14th century), ‘vot adanc ymy[w]n gogof’, that an addanc was in a cave; and Theophilus Evans, Drych y Prif Oesoedd (1740): ‘Y mae llawer o Sôn am Afangc y Llynn, a’r ychen bannog’, with the common opinion that it was a large water-dog, ‘a elwir y Befer’, called the beaver.",
    "afanc, enw gwrywaidd, lluosog afancod: llostlydan, befer; anghenfil dŵr; hefyd crocodil neu aligator; hen ffurf addanc. Ymhlith yr enghreifftiau: Peredur yn Llyfr Gwyn Rhydderch (14g.), ‘vot adanc ymy[w]n gogof’; a Theophilus Evans, Drych y Prif Oesoedd (1740): ‘Y mae llawer o Sôn am Afangc y Llynn, a’r ychen bannog’, a’r dyb gyffredin mai math o ddwfr-gi go fawr llostlydan ydoedd, ‘a elwir y Befer’.",
    url=_GPCU + "2111", lang="cy")
CITES[_GB] = src(
    "GPC: bedd", "GPC: bedd", "Geiriadur Prifysgol Cymru, ‘bedd’", *_GPC,
    "bedd, masculine noun, plural beddau: a place of burial, a hole dug in the earth to receive a coffin or a dead body, ‘grave, tomb, gravestone, tombstone’; from a root meaning ‘to dig’.",
    "bedd, enw gwrywaidd, lluosog beddau: ‘Man claddu, twll wedi ei gloddio yn y ddaear i dderbyn arch neu gorff marw’, beddrod; o wreiddyn yn golygu ‘cloddio’.",
    url=_GPCU + "13688", lang="cy")
CITES[_GL] = src(
    "GPC: llech", "GPC: llech", "Geiriadur Prifysgol Cymru, ‘llech’ (1)", *_GPC,
    "llech, feminine noun, plural llechi, llechau: from a root meaning ‘broad and flat’; a flat stone, slab, slate.",
    "llech, enw benywaidd, lluosog llechi, llechau: o wreiddyn yn golygu ‘llydan a gwastad’; carreg wastad, llechfaen, llechen.",
    url=_GPCU + "68449", lang="cy")
CITES[_GLF] = src(
    "GPC: llechfaen", "GPC: llechfaen", "Geiriadur Prifysgol Cymru, ‘llechfaen, llech faen’", *_GPC,
    "llechfaen, from llech and maen: a flat piece of rock, ‘slate, slab, flag, tablet, table (of stone)’.",
    "llechfaen, o llech a maen: darn gwastad o graig, fflag, llech.",
    url=_GPCU + "68463", lang="cy")
CITES[_GF] = src(
    "GPC: ffynnon", "GPC: ffynnon", "Geiriadur Prifysgol Cymru, ‘ffynnon’", *_GPC,
    "ffynnon, feminine noun, from Latin fontana: water flowing from the ground, ‘spring, fountain, well; source, origin’.",
    "ffynnon, enw benywaidd, benthyg o’r Lladin fontana: ‘Llifiad neu rediad o ddŵr yn tarddu o’r ddaear’, tarddell, pydew.",
    url=_GPCU + "46925", lang="cy")
CITES[_GT] = src(
    "GPC: tref", "GPC: tref", "Geiriadur Prifysgol Cymru, ‘tref, tre’", *_GPC,
    "tref, tre: a settlement, township or town; in older use also a homestead or dwelling, and very common as the first part of farm and place names.",
    "tref, tre: anheddiad, trefgordd neu dref; mewn hen ddefnydd hefyd cartref neu annedd, ac yn gyffredin iawn yn rhan gyntaf enwau ffermydd a lleoedd.",
    url=_GPCU + "100895", lang="cy")


# ---------- page 1 ----------
LONG["bedd-yr-afanc-and-mountain-tombs"] = _page([
    ("Under the Preseli hills of north Pembrokeshire stand two Neolithic tombs that look nothing alike. Bedd yr Afanc, in the parish of Eglwyswrw, is a long, low cairn with a passage of paired upright stones running into it from the east, a gallery grave with no capstone at all. Mountain, 3.7 miles to the east-south-east in the parish of Mynachlog-ddu, is a single great capstone four metres square, lying mostly on the ground in a hedge bank, with its side stones beside it. Both are protected by law as scheduled monuments, and both lie in the hills whose stone was matched with the bluestones of Stonehenge.[[cite:" + _P1 + "," + _TH + "]]",
     "Dan fryniau’r Preseli yng ngogledd Sir Benfro mae dau feddrod Neolithig nad ydynt yn debyg i’w gilydd o gwbl. Carnedd hir, isel yw Bedd yr Afanc, ym mhlwyf Eglwyswrw, a chyntedd o feini unionsyth mewn parau yn rhedeg iddi o’r dwyrain, bedd oriel heb faen capan o gwbl. Un maen capan mawr pedwar metr sgwâr yw Mountain, 3.7 milltir i’r dwyrain-de-ddwyrain ym mhlwyf Mynachlog-ddu, yn gorwedd ar y ddaear yn bennaf mewn clawdd, a’i feini ochr yn ei ymyl. Mae’r ddau wedi’u gwarchod gan y gyfraith fel henebion cofrestredig, ac mae’r ddau yn y bryniau y cyfatebwyd eu carreg i gerrig gleision Côr y Cewri.[[cite:" + _P1 + "," + _TH + "]]"),
    ("|| Kind | Two Neolithic burial chambers: a gallery grave in a long cairn, and a capstone tomb[[cite:" + _P1 + "]]",
     "|| Math | Dwy siambr gladdu Neolithig: bedd oriel mewn carnedd hir, a beddrod maen capan[[cite:" + _P1 + "]]"),
    ("|| Monuments | Bedd yr Afanc Burial Chamber, Eglwyswrw (PE122); Mountain Burial Chamber, Mynachlog-ddu (PE039)[[cite:" + _P1 + "]]",
     "|| Henebion | Siambr Gladdu Bedd yr Afanc, Eglwyswrw (PE122); Siambr Gladdu Mountain, Mynachlog-ddu (PE039)[[cite:" + _P1 + "]]"),
    ("|| Where | The Preseli hills, north Pembrokeshire; 3.7 miles apart[[cite:" + _P1 + "]]",
     "|| Ble | Bryniau’r Preseli, gogledd Sir Benfro; 3.7 milltir oddi wrth ei gilydd[[cite:" + _P1 + "]]"),
    ("|| Date | Neolithic: Cadw gives c. 4,400–2,900 BC for Bedd yr Afanc[[cite:" + _BA + "]]",
     "|| Dyddiad | Neolithig: mae Cadw yn rhoi tua 4,400–2,900 CC i Fedd yr Afanc[[cite:" + _BA + "]]"),
    ("|| Name | Bedd yr Afanc, ‘the grave of the monster’[[cite:" + _BA + "," + _GB + "," + _GA + "]]",
     "|| Enw | Bedd yr Afanc, ‘bedd yr anghenfil’[[cite:" + _BA + "," + _GB + "," + _GA + "]]"),
    ("|| Dug | Bedd yr Afanc, 1939[[cite:" + _BA + "]]",
     "|| Cloddio | Bedd yr Afanc, 1939[[cite:" + _BA + "]]"),
    ("## Where Are Bedd yr Afanc and Mountain?",
     "## Ble Mae Bedd yr Afanc a Mountain?"),
    ("Bedd yr Afanc lies 1.6 miles south-south-east of Pentre Ifan, and 2.6 miles west-north-west of Carn Menyn, the crag of spotted stone on the ridge of the Preseli. Mountain lies further east, 1.4 miles east of Carn Menyn, on the land of the farm whose name it carries. South of them, 3.7 miles south-south-east of Bedd yr Afanc and 2.9 miles south-west of Mountain, is the stone circle of Gors Fawr.[[cite:" + _P1 + "," + _IM + "," + _TH + "]]",
     "Mae Bedd yr Afanc 1.6 milltir i’r de-dde-ddwyrain o Bentre Ifan, a 2.6 milltir i’r gorllewin-gogledd-orllewin o Garn Menyn, y graig o garreg frith ar gefn y Preseli. Mae Mountain ymhellach i’r dwyrain, 1.4 milltir i’r dwyrain o Garn Menyn, ar dir y fferm y mae’n dwyn ei henw. I’r de ohonynt, 3.7 milltir i’r de-dde-ddwyrain o Fedd yr Afanc a 2.9 milltir i’r de-orllewin o Mountain, mae cylch cerrig Gors Fawr.[[cite:" + _P1 + "," + _IM + "," + _TH + "]]"),
    ("The hills themselves were described in the Royal Commission’s Inventory of Pembrokeshire in 1925, quoting the geologist H. H. Thomas: the Prescelly Mountains ‘form a linear elevated tract of country, with an east-and-west extension of about seven miles’, running ‘from Crymmych Arms on the East to Rosebush on the West, and along their crests runs that most ancient of western ways now known as the Ffordd Fflemming’. They lie, he wrote, ‘near the northern coast of Pembrokeshire’.[[cite:" + _TH + "]]",
     "Disgrifiwyd y bryniau eu hunain yn Rhestr Sir Benfro y Comisiwn Brenhinol yn 1925, gan ddyfynnu’r daearegwr H. H. Thomas: mae Mynyddoedd y Preseli yn ‘form a linear elevated tract of country, with an east-and-west extension of about seven miles’, yn rhedeg ‘from Crymmych Arms on the East to Rosebush on the West, and along their crests runs that most ancient of western ways now known as the Ffordd Fflemming’, sef rhwng Crymych a Rhosybwlch, a’r hen ffordd ar hyd eu cribau. Maent yn gorwedd, meddai, yn agos at arfordir gogleddol Sir Benfro.[[cite:" + _TH + "]]"),
    ("Samuel Lewis, in his Topographical Dictionary of Wales of 1834, wrote of Eglwyswrw that it ‘is intersected by the river Nevern, and is included in a very mountainous district, of which the most remarkable summit is that called Percelly’, and that the parish had once been a lordship under the greater lordship of Cemaes. Its church, he wrote, is dedicated to St Eirw. Percelly itself, he added, formed ‘the centre of a long range extending across the county in a direction from east to west’.[[cite:" + _LE + "]]",
     "Ysgrifennodd Samuel Lewis, yn ei Topographical Dictionary of Wales yn 1834, am Eglwyswrw ei fod ‘is intersected by the river Nevern, and is included in a very mountainous district, of which the most remarkable summit is that called Percelly’, a bod y plwyf unwaith yn arglwyddiaeth dan arglwyddiaeth fwy Cemais. Mae ei eglwys, meddai, wedi’i chysegru i Sant Eirw. Roedd Percelly ei hun, ychwanegodd, yn ganol cadwyn hir o fryniau a ymestynnai ar draws y sir o’r dwyrain i’r gorllewin.[[cite:" + _LE + "]]"),
    ('In the time of Elizabeth, Lewis added, there was a chantry chapel in the churchyard, ‘said to have contained the tomb of this saint’, and ‘near the church is a large tumulus’.[[cite:m30-lewis-eglwyswrw]]',
     'Yn amser Elisabeth, ychwanegodd Lewis, roedd capel siantri yn y fynwent y dywedid ei fod yn cynnwys bedd Eirw, ac roedd twmpath mawr ger yr eglwys.[[cite:m30-lewis-eglwyswrw]]'),
    ("Of Mynachlog-ddu he wrote that it lies ‘near the eastern extremity of the county, bordering upon Carmarthenshire’, and that ‘a great portion is occupied by the Precelly mountain’. The Eastern Cleddau, he added, ‘has its source within its limits’, and the church is dedicated to St Dogmael. The rest of the parish beyond the mountain, he wrote, was ‘enclosed and in a good state of cultivation’.[[cite:" + _LM + "]]",
     "Am Fynachlog-ddu ysgrifennodd ei fod ‘near the eastern extremity of the county, bordering upon Carmarthenshire’, a bod ‘a great portion is occupied by the Precelly mountain’. Mae’r Gleddau Ddu, ychwanegodd, yn tarddu o fewn ei ffiniau, ac mae’r eglwys wedi’i chysegru i Sant Dogfael. Roedd gweddill y plwyf y tu hwnt i’r mynydd, meddai, wedi’i gau ac mewn cyflwr da o amaethu.[[cite:" + _LM + "]]"),
    ("## What Is Bedd yr Afanc?",
     "## Beth Yw Bedd yr Afanc?"),
    ("Bedd yr Afanc is a long, low cairn of stones, about 18 metres long, 10.6 metres wide and only half a metre high, lying east to west. Inside it is what Cadw calls a ‘gallery grave’: a long, simple structure with parallel sides, open at one short end.[[cite:" + _BA + "]]",
     "Carnedd hir, isel o gerrig yw Bedd yr Afanc, tua 18 metr o hyd, 10.6 metr o led a dim ond hanner metr o uchder, yn gorwedd o’r dwyrain i’r gorllewin. Y tu mewn iddi mae’r hyn a elwir gan Cadw yn ‘fedd oriel’: adeiladwaith hir, syml ag ochrau cyfochrog, yn agored ar un pen byr.[[cite:" + _BA + "]]"),
    ("The open end is on the east. From there a passage runs into the cairn, built of about ten pairs of upright stones set a metre apart, none of them more than half a metre high. At the western end the passage opens into a small round chamber, marked out by seven boulders of much the same size, about 2 metres by 1.8 metres across.[[cite:" + _BA + "]]",
     "Mae’r pen agored ar y dwyrain. Oddi yno mae cyntedd yn rhedeg i’r garnedd, wedi’i adeiladu o tua deg pâr o feini unionsyth fetr oddi wrth ei gilydd, a’r un ohonynt yn fwy na hanner metr o uchder. Ar y pen gorllewinol mae’r cyntedd yn agor i siambr fach gron, wedi’i nodi gan saith clogfaen o faint tebyg, tua 2 fetr wrth 1.8 metr ar draws.[[cite:" + _BA + "]]"),
    ("No capstone survives. So the shape of the tomb lies close to the ground: a line of low stones in pairs, running from the eastern entrance to a ring of boulders at the far end, all held within the long mound of the cairn.[[cite:" + _BA + "]]",
     "Nid oes maen capan wedi goroesi. Felly mae siâp y beddrod yn agos at y ddaear: llinell o feini isel mewn parau, yn rhedeg o’r fynedfa ddwyreiniol i gylch o glogfeini yn y pen pellaf, y cyfan o fewn twmpath hir y garnedd.[[cite:" + _BA + "]]"),
    ("## How Is It Different from Pentre Ifan?",
     "## Sut Mae’n Wahanol i Bentre Ifan?"),
    ("Pentre Ifan, only 1.6 miles away, is a tomb of the other kind: a capstone raised high on tall uprights. Bedd yr Afanc has no great raised stone. Its builders made a long, narrow way of paired stones leading to a small chamber, and covered it with a long, low cairn. Two neighbouring tombs of the same first farmers show two different ways of honouring the dead.[[cite:" + _BA + "]]",
     "Mae Pentre Ifan, dim ond 1.6 milltir i ffwrdd, yn feddrod o’r math arall: maen capan wedi’i godi’n uchel ar feini unionsyth tal. Nid oes gan Fedd yr Afanc faen mawr wedi’i godi. Gwnaeth ei adeiladwyr ffordd hir, gul o feini mewn parau yn arwain at siambr fach, a’i gorchuddio â charnedd hir, isel. Mae dau feddrod cyfagos gan yr un ffermwyr cyntaf yn dangos dwy ffordd wahanol o anrhydeddu’r meirw.[[cite:" + _BA + "]]"),
    ("Thomas, drawing on the writings of the late Rev. W. Done Bushell, records the same pattern across the hills: ‘Dolmens and the remains of stone-circles are extremely numerous—dolmens more particularly on the northern side of the range, and circles to the south and south-east.’ Bushell called the Preseli ‘a “prehistoric Westminster”’.[[cite:" + _TH + "]]",
     "Mae Thomas, gan bwyso ar ysgrifeniadau’r diweddar Barch. W. Done Bushell, yn cofnodi’r un patrwm ar draws y bryniau: ‘Dolmens and the remains of stone-circles are extremely numerous—dolmens more particularly on the northern side of the range, and circles to the south and south-east.’ Galwodd Bushell y Preseli yn ‘a “prehistoric Westminster”’, sef Westminster gynhanesyddol.[[cite:" + _TH + "]]"),
    ("## What Does Bedd yr Afanc Mean?",
     "## Beth Yw Ystyr Bedd yr Afanc?"),
    ("Cadw translates the name as ‘the grave of the monster’. Bedd is the Cymraeg (Welsh) word for a grave or tomb, from a root that means to dig. Afanc is the water monster of Welsh tradition, and it is also the old name of the beaver.[[cite:" + _BA + "," + _GB + "," + _GA + "]]",
     "Mae Cadw yn cyfieithu’r enw fel ‘bedd yr anghenfil’. Bedd yw’r gair Cymraeg am fan claddu neu feddrod, o wreiddyn sy’n golygu cloddio. Afanc yw anghenfil dŵr traddodiad Cymru, ac mae hefyd yn hen enw ar y llostlydan, y befer.[[cite:" + _BA + "," + _GB + "," + _GA + "]]"),
    ("The afanc is a lake monster that devoured anyone who entered its waters. It is described as a crocodile, a giant beaver or a dwarf, and its lakes include Llyn Llion, Llyn Barfog above Aberdyfi and Llyn yr Afanc at Betws-y-Coed. At Llyn Barfog it is Arthur who drags the beast from the water, and the hoof print of his horse is left in the stone at Carn March Arthur.[[cite:" + _BBC + "]]",
     "Anghenfil llyn yw’r afanc a lyncai bawb a âi i’w ddyfroedd. Fe’i disgrifir fel crocodeil, afanc anferth neu gorrach, ac ymhlith ei lynnoedd mae Llyn Llion, Llyn Barfog uwchlaw Aberdyfi a Llyn yr Afanc ym Metws-y-Coed. Yn Llyn Barfog Arthur sy’n llusgo’r bwystfil o’r dŵr, ac mae ôl carn ei geffyl yn y garreg ar Garn March Arthur.[[cite:" + _BBC + "]]"),
    ("In the version Iolo Morganwg made known, the two long-horned oxen of Hu Gadarn drew the afanc out of the lake so that it could be killed. In the story of Peredur, written down in the White Book of Rhydderch in the fourteenth century, the addanc lives in a cave.[[cite:" + _BBC + "," + _GA + "]]",
     "Yn y fersiwn a wnaeth Iolo Morganwg yn hysbys, dau ych hirgorn Hu Gadarn a dynnodd yr afanc o’r llyn er mwyn ei ladd. Yn stori Peredur, a ysgrifennwyd yn Llyfr Gwyn Rhydderch yn y bedwaredd ganrif ar ddeg, mae’r addanc yn byw mewn ogof.[[cite:" + _BBC + "," + _GA + "]]"),
    ("Theophilus Evans, in Drych y Prif Oesoedd of 1740, wrote: ‘Y mae llawer o Sôn am Afangc y Llynn, a’r ychen bannog’, there is much talk of the Afanc of the Lake and the long-horned oxen. The common opinion, he added, was that the afanc was a large water-dog with a broad tail, ‘a elwir y Befer’, which is called the beaver.[[cite:" + _GA + "]]",
     "Ysgrifennodd Theophilus Evans, yn Drych y Prif Oesoedd yn 1740: ‘Y mae llawer o Sôn am Afangc y Llynn, a’r ychen bannog’. Y dyb gyffredin, ychwanegodd, oedd mai math o ddwfr-gi go fawr llostlydan oedd yr afanc, ‘a elwir y Befer’.[[cite:" + _GA + "]]"),
    ("The beaver itself was still in Wales in the Middle Ages. Gerald of Wales, who crossed the country in 1188, wrote that the Teifi was ‘the only river in Wales, or even in England, which has beavers’.[[cite:" + _GER + "]] So the name of the tomb carries both the creature of the old stories and the real animal of the Welsh rivers, and it joins a Neolithic grave under the Preseli to the story of the afanc told across Wales.",
     "Roedd yr afanc ei hun, y llostlydan, yng Nghymru o hyd yn yr Oesoedd Canol. Ysgrifennodd Gerallt Gymro, a groesodd y wlad yn 1188, mai Teifi oedd yr unig afon yng Nghymru, neu hyd yn oed yn Lloegr, lle’r oedd afancod.[[cite:" + _GER + "]] Felly mae enw’r beddrod yn cario creadur yr hen storïau ac anifail go iawn afonydd Cymru, ac mae’n cysylltu bedd Neolithig dan y Preseli â stori’r afanc a adroddir ar draws Cymru."),
    ("## When Was Bedd yr Afanc Built and Dug?",
     "## Pryd y Codwyd a’r Cloddiwyd Bedd yr Afanc?"),
    ("Cadw dates the tomb to the Neolithic, about 4,400 to 2,900 BC, the age of the first farmers in Wales, who raised stone tombs for their dead.[[cite:" + _BA + "]]",
     "Mae Cadw yn dyddio’r beddrod i’r cyfnod Neolithig, tua 4,400 i 2,900 CC, oes ffermwyr cyntaf Cymru, a gododd feddrodau cerrig i’w meirw.[[cite:" + _BA + "]]"),
    ("The site was excavated in 1939, the year the Second World War began. Today the long cairn, the passage of paired stones and the ring of seven boulders at its western end are what Cadw records on the ground.[[cite:" + _BA + "]]",
     "Cloddiwyd y safle yn 1939, y flwyddyn y dechreuodd yr Ail Ryfel Byd. Heddiw y garnedd hir, y cyntedd o feini mewn parau a’r cylch o saith clogfaen ar ei ben gorllewinol yw’r hyn a gofnodir gan Cadw ar y ddaear.[[cite:" + _BA + "]]"),
    ("## What Is the Mountain Burial Chamber?",
     "## Beth Yw Siambr Gladdu Mountain?"),
    ("Mountain is a ruined Neolithic burial chamber in the parish of Mynachlog-ddu. Its great capstone, four metres square, now lies mostly on the ground inside a hedge bank. At its northern end it is still held up by one side stone, and three more side stones lie to the west of the capstone and the bank.[[cite:" + _MO + "]]",
     "Siambr gladdu Neolithig adfeiliedig ym mhlwyf Mynachlog-ddu yw Mountain. Mae ei maen capan mawr, pedwar metr sgwâr, bellach yn gorwedd ar y ddaear gan mwyaf y tu mewn i glawdd. Ar ei ben gogleddol mae un maen ochr yn ei ddal i fyny o hyd, ac mae tri maen ochr arall i’r gorllewin o’r maen capan a’r clawdd.[[cite:" + _MO + "]]"),
    ("The hedge bank was built across the tomb, and the capstone runs right through it, so that part of the stone lies in one field and part in the next. The mound round the chamber is at least partly natural ground, with two stones in it that seem to be outcrop.[[cite:" + _MO + "]]",
     "Codwyd y clawdd ar draws y beddrod, ac mae’r maen capan yn rhedeg yn syth drwyddo, fel bod rhan o’r maen mewn un cae a rhan yn y nesaf. Mae’r twmpath o gwmpas y siambr yn dir naturiol o leiaf yn rhannol, a dau faen ynddo sy’n ymddangos yn frigiad craig.[[cite:" + _MO + "]]"),
    ("## What Did the Royal Commission Record at Mountain?",
     "## Beth a Gofnododd y Comisiwn Brenhinol yn Mountain?"),
    ("The Royal Commission’s surveyor came to Mountain on 22 September 1914. The Inventory says that the tomb ‘is locally known as Mountain Cromlech from the farm of that name’, and that ‘when perfect this cromlech must have been a fine example of its class’.[[cite:" + _IM + "]]",
     "Daeth arolygwr y Comisiwn Brenhinol i Mountain ar 22 Medi 1914. Dywed y Rhestr fod y beddrod yn cael ei adnabod yn lleol fel Mountain Cromlech ar ôl y fferm o’r un enw, ac y bu’n enghraifft wych o’i bath pan oedd yn gyfan.[[cite:" + _IM + "]]"),
    ("He counted five supporters, ‘four being prostrate and one leaning slightly over’, and gave the capstone as about 12 feet long, ‘partially concealed by a hedge which is carried over it’. The stones stood in the centre of a low mound with a base about 270 feet round, though ‘it is not clear whether the cromlech was wholly or partially covered or merely stood upon the mound’. ‘It is asserted’, the entry ends, ‘that this object of antiquity … was deliberately destroyed.’[[cite:" + _IM + "]]",
     "Cyfrifodd bum cynhaliwr, pedwar ohonynt wedi syrthio ac un yn gwyro ychydig, a rhoddodd y maen capan yn tua 12 troedfedd o hyd, wedi’i guddio’n rhannol gan glawdd sy’n rhedeg drosto. Safai’r meini yng nghanol twmpath isel â’i sylfaen tua 270 troedfedd o amgylch, er nad oedd yn eglur, meddai, a oedd y gromlech wedi’i gorchuddio’n llwyr neu’n rhannol ynteu’n sefyll ar y twmpath yn unig. Daw’r cofnod i ben drwy ddweud yr honnid i’r hen gofadail hon gael ei dinistrio’n fwriadol.[[cite:" + _IM + "]]"),
    ("The two records set side by side show the tomb across a century. In 1914 the Commission counted five supporters round the capstone; Cadw’s record today describes one side stone under its northern end and three more to the west. The capstone and the hedge over it are in both.[[cite:" + _IM + "," + _MO + "]]",
     "O’u gosod ochr yn ochr, mae’r ddau gofnod yn dangos y beddrod dros ganrif. Yn 1914 cyfrifodd y Comisiwn bum cynhaliwr o gwmpas y maen capan; mae cofnod Cadw heddiw yn disgrifio un maen ochr dan ei ben gogleddol a thri arall i’r gorllewin. Mae’r maen capan a’r clawdd drosto yn y ddau.[[cite:" + _IM + "," + _MO + "]]"),
    ("## The Sons of Arthur in Cwm Cerwyn",
     "## Meibion Arthur yng Nghwm Cerwyn"),
    ("On the same page of the Inventory, in the same parish, are the Stones of the Sons of Arthur: two upright stones 30 feet apart, about 150 yards south-east of Tŷ Newydd farmhouse in Cwm Cerwyn, 75 and 80 inches high. The Commission tied their name to the hunting of the Twrch Trwyth, the great boar of Culhwch and Olwen, in the episode ‘where four of Arthur’s champions were killed’ in Cwm Cerwyn. Its surveyor recorded the two stones on 24 September 1914, two days after his visit to Mountain. The Commission’s note adds that the name ‘Cerrig meibion Arthur’ ‘seems to point to a group of distinct monoliths erected to commemorate some tragic event, rather than to a cromlech’.[[cite:" + _IM + "]]",
     "Ar yr un dudalen o’r Rhestr, yn yr un plwyf, mae Cerrig Meibion Arthur: dau faen unionsyth 30 troedfedd oddi wrth ei gilydd, tua 150 llath i’r de-ddwyrain o ffermdy Tŷ Newydd yng Nghwm Cerwyn, 75 ac 80 modfedd o uchder. Cysylltodd y Comisiwn eu henw â hela’r Twrch Trwyth, baedd mawr Culhwch ac Olwen, yn yr hanes lle lladdwyd pedwar o ryfelwyr Arthur yng Nghwm Cerwyn. Cofnododd ei arolygwr y ddau faen ar 24 Medi 1914, ddeuddydd wedi ei ymweliad â Mountain. Ychwanega nodyn y Comisiwn fod yr enw ‘Cerrig meibion Arthur’ fel petai’n cyfeirio at grŵp o feini hirion ar wahân a godwyd i goffáu rhyw ddigwyddiad trist, yn hytrach nag at gromlech.[[cite:" + _IM + "]]"),
    ("So the Preseli hold Arthur in their names as Llyn Barfog holds him in the story of the afanc. The name remembers Arthur and his men on the hunt across these hills, a few miles from the tomb that remembers the afanc.[[cite:" + _IM + "," + _BBC + "]]",
     "Felly mae’r Preseli yn cadw Arthur yn eu henwau fel y mae Llyn Barfog yn ei gadw yn stori’r afanc. Mae’r enw yn cofio Arthur a’i wŷr ar yr helfa ar draws y bryniau hyn, ychydig filltiroedd o’r beddrod sy’n cofio’r afanc.[[cite:" + _IM + "," + _BBC + "]]"),
    ('Arthur is on the ridge itself. Thomas, listing the rocky crags along the range, named ‘the rocky prominences of Bedd Arthur, Cerrig Marchogion, Carn Meini, Foel Trigarn, and Carn Alw’. Bedd Arthur, Arthur’s grave, and Cerrig Marchogion stand in the same line of hills as the crag that gave the bluestones, so that the grave of the afanc below the hills and the grave of Arthur on their crest share one landscape.[[cite:m30-inv-thomas,m30-gpc-bedd]]',
     'Mae Arthur ar y grib ei hun. Wrth restru’r creigiau ar hyd y gadwyn, enwodd Thomas ‘the rocky prominences of Bedd Arthur, Cerrig Marchogion, Carn Meini, Foel Trigarn, and Carn Alw’. Saif Bedd Arthur a Cherrig Marchogion yn yr un rhes o fryniau â’r graig a roddodd y cerrig gleision, fel bod bedd yr afanc islaw’r bryniau a bedd Arthur ar eu crib yn rhannu’r un dirwedd.[[cite:m30-inv-thomas,m30-gpc-bedd]]'),
    ("## The Bluestone Hills",
     "## Bryniau’r Cerrig Gleision"),
    ("These are the hills that gave Stonehenge its bluestones. Thomas told the Society of Antiquaries of London that the dolerites of Stonehenge ‘are to be matched in all their macroscopic and microscopic details with the dolerites that outcrop along the Prescelly Range, especially in the outcrops of Carn Meini and Cerrig Marchogion’, and its rhyolites with those ‘at Carn Alw’.[[cite:" + _TH + "]]",
     "Dyma’r bryniau a roddodd ei gerrig gleision i Gôr y Cewri. Dywedodd Thomas wrth Gymdeithas Hynafiaethwyr Llundain fod doleritau Côr y Cewri yn cyfateb ym mhob manylyn, i’r llygad ac o dan y meicrosgop, i’r doleritau sy’n brigo ar hyd cadwyn y Preseli, yn enwedig ar Garn Meini (Carn Menyn) a Cherrig Marchogion, a’i rhyolitau i’r rhai ar Garn Alw.[[cite:" + _TH + "]]"),
    ('What marks the Preseli dolerite, Thomas explained, is its spots: ‘irregularly bounded circular or ovoid opaque white or pinkish patches’ scattered through the rock. The Geological Survey had met it in boulders carried south by the ice, and ‘when an envelope was drawn around the occurrences it was found that the axis of the envelope pointed directly to the Prescelly Mountains’. ‘Subsequently, on visiting the Prescelly Mountains, it was satisfactory to find the rock in situ.’[[cite:m30-inv-thomas]]',
     'Yr hyn sy’n nodweddu dolerit y Preseli, esboniodd Thomas, yw ei smotiau: clytiau gwyn neu binc afloyw, crwn neu hirgrwn ac afreolaidd eu hymyl, wedi’u gwasgaru drwy’r graig. Roedd yr Arolwg Daearegol wedi dod ar ei draws mewn clogfeini a gludwyd tua’r de gan yr iâ, a phan dynnwyd llinell o amgylch y mannau lle’u cafwyd, roedd echel y llinell honno’n pwyntio’n syth at Fynyddoedd y Preseli. Wedi ymweld â’r Preseli, cafwyd y graig yn ei lle.[[cite:m30-inv-thomas]]'),
    ('He traced the stones to a small area ‘to the immediate south and south-east of Carn Meini and Carn Alw’, and wrote that ‘it is probably more than a coincidence that this area, clearly indicated by geological evidence as the source of the Stonehenge Foreign Stones, should contain one of the richest collections of megalithic remains in Britain’. His own conclusion was ‘the removal of a venerated stone-circle from the eastern end of the Prescelly Mountains to Salisbury Plain’.[[cite:m30-inv-thomas]]',
     'Olrheiniodd y meini i ardal fach yn union i’r de a’r de-ddwyrain o Garn Meini a Charn Alw, ac ysgrifennodd ei bod yn debyg yn fwy na chyd-ddigwyddiad fod yr ardal hon, a ddangosir yn glir gan y dystiolaeth ddaearegol fel ffynhonnell meini estron Côr y Cewri, yn cynnwys un o’r casgliadau cyfoethocaf o olion megalithig ym Mhrydain. Ei gasgliad ei hun oedd i gylch cerrig a berchid gael ei symud o ben dwyreiniol Mynyddoedd y Preseli i Wastadedd Caersallog.[[cite:m30-inv-thomas]]'),
    ("Thomas read his paper on 19 April 1923, and the Inventory printed long extracts from it at the front of its account of Pembrokeshire. Carn Menyn, the Carn Meini of his paper, is 1.4 miles west of the Mountain chamber and 2.6 miles from Bedd yr Afanc, so both tombs were raised close to the crags whose stone was carried to Salisbury Plain.[[cite:" + _TH + "," + _P1 + "]]",
     "Darllenodd Thomas ei bapur ar 19 Ebrill 1923, ac argraffodd y Rhestr ddarnau hir ohono ar flaen ei hadroddiad am Sir Benfro. Mae Carn Menyn, Carn Meini ei bapur ef, 1.4 milltir i’r gorllewin o siambr Mountain a 2.6 milltir o Fedd yr Afanc, felly codwyd y ddau feddrod yn agos at y creigiau y cludwyd eu carreg i Wastadedd Caersallog.[[cite:" + _TH + "," + _P1 + "]]"),
    ("## Mynachlog-ddu and Waldo Williams",
     "## Mynachlog-ddu a Waldo Williams"),
    ("Mynachlog-ddu, the parish of the Mountain chamber, is the village where the poet Waldo Williams learned his Cymraeg. In 1911 his father became headmaster of the school there, in a Cymraeg-speaking community in the shadow of the Preseli, and Waldo said he learnt the language playing in the schoolyard, as he set down in his early poem ‘Yr Iaith a Garaf’.[[cite:" + _WAL + "]]",
     "Mynachlog-ddu, plwyf siambr Mountain, yw’r pentref lle dysgodd y bardd Waldo Williams ei Gymraeg. Yn 1911 daeth ei dad yn brifathro’r ysgol yno, mewn cymuned Gymraeg yng nghysgod y Preseli, a dywedodd Waldo iddo ddysgu’r iaith yn chwarae ar iard yr ysgol, fel y nododd yn ei gerdd gynnar ‘Yr Iaith a Garaf’.[[cite:" + _WAL + "]]"),
    ("The tomb on the farm called Mountain, the stones of the Sons of Arthur in Cwm Cerwyn and the school where Waldo learned the language all lie in the one parish under the same hills.[[cite:" + _IM + "," + _WAL + "]]",
     "Mae’r beddrod ar y fferm o’r enw Mountain, Cerrig Meibion Arthur yng Nghwm Cerwyn a’r ysgol lle dysgodd Waldo’r iaith i gyd yn yr un plwyf dan yr un bryniau.[[cite:" + _IM + "," + _WAL + "]]"),
    ("## The Family of Tombs Round the Preseli",
     "## Teulu’r Beddrodau o Gwmpas y Preseli"),
    ("Bedd yr Afanc and Mountain are two of many. Pentre Ifan stands 1.6 miles north-north-west of Bedd yr Afanc; Carreg Coetan Arthur at Newport is 4.2 miles to the north-west, and Cerrig y Gof 5.2 miles to the west-north-west. To the south, Gors Fawr keeps its circle of stones. The tombs were raised by the people who farmed this corner of Wales five thousand years ago and more.[[cite:" + _P1 + "]]",
     "Dau o lawer yw Bedd yr Afanc a Mountain. Saif Pentre Ifan 1.6 milltir i’r gogledd-gogledd-orllewin o Fedd yr Afanc; mae Carreg Coetan Arthur yn Nhrefdraeth 4.2 milltir i’r gogledd-orllewin, a Cherrig y Gof 5.2 milltir i’r gorllewin-gogledd-orllewin. I’r de, mae Gors Fawr yn cadw ei chylch o feini. Codwyd y beddrodau gan y bobl a ffermiai’r gornel hon o Gymru bum mil o flynyddoedd yn ôl a mwy.[[cite:" + _P1 + "]]"),
    ("The tombs of the Preseli come in more than one shape. There are capstones raised high, as at Pentre Ifan; there is a ring of chambers, as at Cerrig y Gof; and there is the long, low gallery of Bedd yr Afanc, its paired stones running in from the east. The great capstone at Mountain, lying now in its hedge bank, belongs to the raised kind, brought low.[[cite:" + _P1 + "," + _IM + ",m29-daniel1937]]",
     "Mae beddrodau’r Preseli o fwy nag un siâp. Mae meini capan wedi’u codi’n uchel, fel ym Mhentre Ifan; mae cylch o siambrau, fel yng Ngherrig y Gof; ac mae oriel hir, isel Bedd yr Afanc, a’i meini mewn parau yn rhedeg i mewn o’r dwyrain. Mae maen capan mawr Mountain, sy’n gorwedd bellach yn ei glawdd, yn perthyn i’r math uchel, wedi’i ddwyn yn isel.[[cite:" + _P1 + "," + _IM + ",m29-daniel1937]]"),
    ("## Two Tombs, One Range of Hills",
     "## Dau Feddrod, Un Gadwyn o Fryniau"),
    ("Bedd yr Afanc and the Mountain chamber tell the story of the Preseli from both ends. The first farmers raised them in the Neolithic, one as a long gallery of paired stones under a low cairn, the other as a great capstone four metres square. One carries the name of the afanc of the lakes, and the other the name of the farm it stands on. The Royal Commission measured Mountain in 1914, Bedd yr Afanc was dug in 1939, and Thomas traced the bluestones of Stonehenge to the crags between them. Today the passage stones of Bedd yr Afanc still run in from the east, the Mountain capstone still lies across its hedge, and Carn Menyn still stands on the ridge above them both: two tombs of the first farmers of Wales, in the hills that gave Stonehenge its stone.[[cite:" + _P1 + "," + _IM + "," + _TH + "]]",
     "Mae Bedd yr Afanc a siambr Mountain yn adrodd hanes y Preseli o’r ddau ben. Ffermwyr cyntaf Cymru a’u cododd yn y cyfnod Neolithig, un fel oriel hir o feini mewn parau dan garnedd isel, a’r llall fel maen capan mawr pedwar metr sgwâr. Mae un yn dwyn enw afanc y llynnoedd, a’r llall enw’r fferm y saif arni. Mesurodd y Comisiwn Brenhinol Mountain yn 1914, cloddiwyd Bedd yr Afanc yn 1939, ac olrheiniodd Thomas gerrig gleision Côr y Cewri i’r creigiau rhyngddynt. Heddiw mae meini cyntedd Bedd yr Afanc yn dal i redeg i mewn o’r dwyrain, mae maen capan Mountain yn dal i orwedd ar draws ei glawdd, ac mae Carn Menyn yn dal i sefyll ar y grib uwchben y ddau: dau feddrod ffermwyr cyntaf Cymru, yn y bryniau a roddodd ei garreg i Gôr y Cewri.[[cite:" + _P1 + "," + _IM + "," + _TH + "]]"),
    ("-> place-pentreifan.html | Pentre Ifan",
     "-> place-pentreifan.html | Pentre Ifan"),
    ("-> place-carn-menyn-bluestones.html | Carn Menyn and the Bluestones",
     "-> place-carn-menyn-bluestones.html | Carn Menyn a’r Cerrig Gleision"),
    ("-> place-gors-fawr-stone-circle.html | Gors Fawr Stone Circle",
     "-> place-gors-fawr-stone-circle.html | Cylch Cerrig Gors Fawr"),
    ("-> place-dyffryn-circle-and-the-stones-of-puncheston.html | Dyffryn Stone Circle and the Stones of Puncheston",
     "-> place-dyffryn-circle-and-the-stones-of-puncheston.html | Cylch Cerrig Dyffryn a Meini Cas-mael"),
    ("-> place-standing-stones-of-maenclochog.html | The Standing Stones of Maenclochog",
     "-> place-standing-stones-of-maenclochog.html | Meini Hirion Maenclochog"),
    ("-> place-carreg-coetan-arthur-chambered-tomb.html | Carreg Coetan Arthur, Newport",
     "-> place-carreg-coetan-arthur-chambered-tomb.html | Carreg Coetan Arthur, Trefdraeth"),
    ("-> place-cerrig-y-gof-newport.html | Cerrig y Gof, Newport",
     "-> place-cerrig-y-gof-newport.html | Cerrig y Gof, Trefdraeth"),
    ("-> legend-afanc.html | The Afanc of the Lakes",
     "-> legend-afanc.html | Afanc y Llynnoedd"),
    ("-> story-hu-gadarn.html | Hu Gadarn and His Oxen",
     "-> story-hu-gadarn.html | Hu Gadarn a’i Ychen"),
    ("-> legend-culhwch.html | Culhwch and Olwen",
     "-> legend-culhwch.html | Culhwch ac Olwen"),
    ("-> place-standing-stones-of-mynachlog-ddu.html | The Standing Stones of Mynachlog-ddu",
     "-> place-standing-stones-of-mynachlog-ddu.html | Meini Hirion Mynachlog-ddu"),
    ("-> place-waun-mawn-and-the-stones-of-tafarn-y-bwlch.html | Waun Mawn and the Stones of Tafarn-y-Bwlch",
     "-> place-waun-mawn-and-the-stones-of-tafarn-y-bwlch.html | Waun Mawn a Meini Tafarn-y-Bwlch"),
    ("-> person-waldo-williams.html | Waldo Williams, Poet",
     "-> person-waldo-williams.html | Waldo Williams, Bardd"),
    ("-> town-mynachlog-ddu.html | Mynachlog-ddu",
     "-> town-mynachlog-ddu.html | Mynachlog-ddu"),
    ("-> town-crymych.html | Crymych",
     "-> town-crymych.html | Crymych"),
    ("-> town-newport-pembrokeshire.html | Newport, Pembrokeshire",
     "-> town-newport-pembrokeshire.html | Trefdraeth"),
    ("-> story-great-stone-tombs-of-wales.html | The Great Stone Tombs of Wales",
     "-> story-great-stone-tombs-of-wales.html | Beddrodau Cerrig Mawr Cymru"),
])


# ---------- page 2 ----------
LONG["tombs-of-dewisland"] = _page([
    ("Dewisland, the land of St Davids at the western end of Wales, holds a family of Neolithic burial chambers scattered between the sea and the farms. Five of them are scheduled monuments: the two chambers at St Elvis, by the coast east of Solva; the great sunken capstone at Lecha; the fallen chamber at White House in Llanrhian; the small square chamber at Tre-ffynnon in Brawdy; and the ruined stones of Lower Tregennis on a headland above Ramsey Sound.[[cite:" + _P2 + "]]",
     "Mae Pebidiog, gwlad Tyddewi ym mhen gorllewinol Cymru, yn cadw teulu o siambrau claddu Neolithig wedi’u gwasgaru rhwng y môr a’r ffermydd. Mae pump ohonynt yn henebion cofrestredig: y ddwy siambr yn Llaneilfyw, ar yr arfordir i’r dwyrain o Solfach; y maen capan mawr sydd wedi suddo yn Lecha; y siambr sydd wedi cwympo yn White House yn Llanrhian; y siambr fach sgwâr yn Nhre-ffynnon ym Mreudeth; a meini adfeiliedig Tregennis Isaf ar bentir uwchben Swnt Dewi.[[cite:" + _P2 + "]]"),
    ("|| Kind | Five Neolithic burial chambers[[cite:" + _P2 + "]]",
     "|| Math | Pum siambr gladdu Neolithig[[cite:" + _P2 + "]]"),
    ("|| Monuments | Burial Chamber, Solva (St Elvis) (PE043); Lower Tregennis Burial Chamber, St Davids (PE421); Lecha Burial Chamber (PE028); White House Burial Chamber, Llanrhian (PE159); Tre-Ffynnon Burial Chamber, Brawdy (PE027)[[cite:" + _P2 + "]]",
     "|| Henebion | Siambr Gladdu, Solfach (Llaneilfyw) (PE043); Siambr Gladdu Tregennis Isaf, Tyddewi (PE421); Siambr Gladdu Lecha (PE028); Siambr Gladdu White House, Llanrhian (PE159); Siambr Gladdu Tre-ffynnon, Breudeth (PE027)[[cite:" + _P2 + "]]"),
    ("|| Where | Dewisland, the St Davids peninsula, Pembrokeshire[[cite:" + _P2 + "]]",
     "|| Ble | Pebidiog, penrhyn Tyddewi, Sir Benfro[[cite:" + _P2 + "]]"),
    ("|| Date | Neolithic[[cite:" + _TR + "]]",
     "|| Dyddiad | Neolithig[[cite:" + _TR + "]]"),
    ("|| Greatest measured capstone | Lecha, 5.3 m by 3.7 m and up to 1.3 m thick[[cite:" + _LC + "]]",
     "|| Maen capan mwyaf a fesurwyd | Lecha, 5.3 m wrth 3.7 m a hyd at 1.3 m o drwch[[cite:" + _LC + "]]"),
    ("|| Surveyed | Royal Commission, April 1921[[cite:" + _ISE + "," + _ILC + "," + _ITF + "]]",
     "|| Arolwg | Y Comisiwn Brenhinol, Ebrill 1921[[cite:" + _ISE + "," + _ILC + "," + _ITF + "]]"),
    ("## Where Are the Tombs of Dewisland?",
     "## Ble Mae Beddrodau Pebidiog?"),
    ("The five tombs lie in a loose arc round the city of St Davids. The St Elvis chambers are 3.7 miles east of the city, by the coast of St Brides Bay; Lecha is 2.0 miles north of them, 3.8 miles east-north-east of St Davids; White House is 1.2 miles north-east of Lecha; and Tre-ffynnon is 1.7 miles east of White House, 6.6 miles from the city. Lower Tregennis lies the other way, 2.4 miles west-south-west of St Davids, out on the headland facing Ramsey Island.[[cite:" + _P2 + "]]",
     "Mae’r pum beddrod mewn bwa llac o gwmpas dinas Tyddewi. Mae siambrau Llaneilfyw 3.7 milltir i’r dwyrain o’r ddinas, ar arfordir Bae Sain Ffraid; mae Lecha 2.0 filltir i’r gogledd ohonynt, 3.8 milltir i’r dwyrain-gogledd-ddwyrain o Dyddewi; mae White House 1.2 milltir i’r gogledd-ddwyrain o Lecha; ac mae Tre-ffynnon 1.7 milltir i’r dwyrain o White House, 6.6 milltir o’r ddinas. Mae Tregennis Isaf y ffordd arall, 2.4 milltir i’r gorllewin-de-orllewin o Dyddewi, allan ar y pentir sy’n wynebu Ynys Dewi.[[cite:" + _P2 + "]]"),
    ("This was the hundred of Dewisland, the old cantref of Pebidiog, the land of the bishops of St Davids. Samuel Lewis in 1834 placed the parish of St Elvis ‘in the hundred of Dewisland’, ‘4 miles (E. by S.) from St. David’s’, ‘on the shore of St. Bride’s bay’.[[cite:" + _LSE + "]]",
     "Dyma gantref Pebidiog, gwlad esgobion Tyddewi, a elwid yn Saesneg yn Dewisland. Yn 1834 gosododd Samuel Lewis blwyf Llaneilfyw ‘in the hundred of Dewisland’, bedair milltir i’r dwyrain o Dyddewi, ar lan Bae Sain Ffraid.[[cite:" + _LSE + "]]"),
    ('Solva itself was growing when Fenton came. He found ‘the little port of Solva, where within these twenty years a new town has sprung up, and the number of the shipping greatly increased’, in an inlet ‘between two high hills, where a clear trout stream discharges itself’.[[cite:m30-fenton-solva]]',
     'Roedd Solfach ei hun yn tyfu pan ddaeth Fenton. Cafodd ‘the little port of Solva, where within these twenty years a new town has sprung up, and the number of the shipping greatly increased’, mewn cilfach rhwng dau fryn uchel, lle mae nant frithyll glir yn llifo i’r môr.[[cite:m30-fenton-solva]]'),
    ("## What Did Fenton Mean by a Cromlech?",
     "## Beth Oedd Ystyr Cromlech i Fenton?"),
    ("Richard Fenton, whose Historical Tour through Pembrokeshire came out in 1811, explained the word for his English readers: cromlech ‘literally means a stone that inclines or bends downwards’, and ‘the Cromlech resting on one, two, three, or more supporters, is open, and the incumbent stone almost always with a considerable inclination’.[[cite:" + _FCR + "]] The Dewisland tombs fit his words: capstones on low supporters, tilted or fallen.",
     "Esboniodd Richard Fenton, y daeth ei Historical Tour through Pembrokeshire allan yn 1811, y gair i’w ddarllenwyr Saesneg: ystyr cromlech yn llythrennol, meddai, yw maen sy’n gwyro neu’n plygu tuag i lawr, a bod y gromlech, yn gorffwys ar un, dau, tri neu ragor o gynheiliaid, yn agored, a’r maen uchaf bron bob amser ar oledd sylweddol.[[cite:" + _FCR + "]] Mae beddrodau Pebidiog yn ateb ei eiriau: meini capan ar gynheiliaid isel, ar ogwydd neu wedi syrthio."),
    ("## The Two Chambers at St Elvis",
     "## Y Ddwy Siambr yn Llaneilfyw"),
    ("The St Elvis tomb, recorded by Cadw as the Burial Chamber at Solva, lies on flat ground 400 metres from the sea, where two paths meet on a National Park footpath. Its first chamber has a large capstone 3.3 metres long, 2.4 metres wide and 0.7 metres thick, held up on the south by a small side stone 0.7 metres high.[[cite:" + _SO + "]]",
     "Mae beddrod Llaneilfyw, a gofnodir gan Cadw fel y Siambr Gladdu yn Solfach, ar dir gwastad 400 metr o’r môr, lle mae dau lwybr yn cyfarfod ar un o lwybrau’r Parc Cenedlaethol. Mae gan ei siambr gyntaf faen capan mawr 3.3 metr o hyd, 2.4 metr o led a 0.7 metr o drwch, wedi’i gynnal ar y de gan faen ochr bach 0.7 metr o uchder.[[cite:" + _SO + "]]"),
    ("Inside, the chamber is about 4 metres square and at most a metre high. It is open on the east, and its other sides are closed by small boulders at ground level.[[cite:" + _SO + "]]",
     "Y tu mewn, mae’r siambr tua 4 metr wrth 4 metr ac 1 metr o uchder ar y mwyaf. Mae’n agored ar y dwyrain, a’i hochrau eraill wedi’u cau gan glogfeini bach ar lefel y ddaear.[[cite:" + _SO + "]]"),
    ("A mound of small boulders runs all round this chamber and joins it to a second group of massive stones: two large side stones with a probable capstone between them, 2.7 metres square and 0.6 metres thick. The westernmost side stone is a metre high, 2 metres wide and 0.6 metres thick. The easternmost, 2 metres long, 0.7 metres wide and 1.5 metres high, has been used as a gatepost, and an iron rod is still set in it.[[cite:" + _SO + "]]",
     "Mae twmpath o glogfeini bach yn rhedeg o gwmpas y siambr hon ac yn ei chysylltu ag ail grŵp o feini anferth: dau faen ochr mawr a maen capan tebygol rhyngddynt, 2.7 metr wrth 2.7 metr a 0.6 metr o drwch. Mae’r maen ochr mwyaf gorllewinol yn fetr o uchder, 2 fetr o led a 0.6 metr o drwch. Defnyddiwyd yr un mwyaf dwyreiniol, 2 fetr o hyd, 0.7 metr o led ac 1.5 metr o uchder, yn bostyn llidiart, ac mae rhoden haearn ynddo o hyd.[[cite:" + _SO + "]]"),
    ("## What Happened to the St Elvis Cromlechs?",
     "## Beth Ddigwyddodd i Gromlechi Llaneilfyw?"),
    ("The Royal Commission came on 13 April 1921 and set down their story. ‘A few yards south-west of the ruined church of St. Teilo’, the Inventory says, ‘are the remains of two cromlechs. Until about the year 1890 they were intact; the tenant then blasted and carted away two of the supporters of the eastern cromlech after he had succeeded in dislodging the capstones of both.’[[cite:" + _ISE + "]]",
     "Daeth y Comisiwn Brenhinol ar 13 Ebrill 1921 a chofnodi eu hanes. Ychydig lathenni i’r de-orllewin o eglwys adfeiliedig Sant Teilo, medd y Rhestr, mae olion dwy gromlech. Hyd tua’r flwyddyn 1890 roeddent yn gyfan; yna chwythodd y tenant ddau o gynheiliaid y gromlech ddwyreiniol â ffrwydron a’u cario ymaith, wedi iddo lwyddo i daflu meini capan y ddwy oddi ar eu lle.[[cite:" + _ISE + "]]"),
    ("The Commission measured the larger capstone at 12 feet long and 10½ feet broad, and the smaller at 8 feet by 5, both 2½ feet thick, with supports 3 to 4 feet high. It noted plinth stones about 3 feet high still in place to the east, and that the tombs ‘stand upon a slight and roughly circular elevation’; the two chambers, it judged, might once have been covered by a mound.[[cite:" + _ISE + "]]",
     "Mesurodd y Comisiwn y maen capan mwyaf yn 12 troedfedd o hyd a 10½ troedfedd o led, a’r lleiaf yn 8 troedfedd wrth 5, y ddau’n 2½ troedfedd o drwch, a’r cynheiliaid yn 3 i 4 troedfedd o uchder. Nododd fod meini sylfaen tua 3 troedfedd o uchder yn dal yn eu lle i’r dwyrain, a bod y beddrodau’n sefyll ar godiad bach, crwn yn fras; barnodd y gallai twmpath fod wedi gorchuddio’r ddwy siambr unwaith.[[cite:" + _ISE + "]]"),
    ("The Inventory’s map position for the two cromlechs matches Cadw’s record of the Solva chamber, and Cadw’s two groups of stones, the chamber with its capstone on the south side stone and the second group with its probable capstone between two great side stones, are the two cromlechs of 1921, still joined by their low mound of boulders.[[cite:" + _SO + "," + _ISE + "]]",
     "Mae lleoliad y ddwy gromlech ar fap y Rhestr yn cyfateb i gofnod Cadw o siambr Solfach, a dau grŵp o feini Cadw, y siambr â’i maen capan ar y maen ochr deheuol a’r ail grŵp â’i maen capan tebygol rhwng dau faen ochr mawr, yw dwy gromlech 1921, yn dal wedi’u cysylltu gan eu twmpath isel o glogfeini.[[cite:" + _SO + "," + _ISE + "]]"),
    ("## The Smallest Parish: St Elvis",
     "## Y Plwyf Lleiaf: Llaneilfyw"),
    ("St Elvis was a parish of its own. Fenton found ‘the small church of St. Elwys, a parish consisting of only two or three farms’, and on a point of land running into the sea ‘several adits and other evidence of works once carried on there in search of silver mines’ in the time of Elizabeth.[[cite:" + _FSE + "]]",
     "Roedd Llaneilfyw yn blwyf ar ei ben ei hun. Cafodd Fenton ‘the small church of St. Elwys, a parish consisting of only two or three farms’, ac ar bentir yn rhedeg i’r môr sawl ceuffordd ac olion eraill o waith a fu yno yn chwilio am fwynfeydd arian yn amser Elisabeth.[[cite:" + _FSE + "]]"),
    ("Lewis in 1834 called it ‘one of the smallest in the principality, containing only two farms, which do not comprise together more than two hundred acres’, with 44 people living in it. ‘An attempt to procure silver was once made here’, he wrote, and the church was ‘dedicated to St. Teilaw’, with ‘no enclosed churchyard’. Its funerals, he added, were mostly held ‘in the adjoining parishes of Brawdy and Whitchurch’.[[cite:" + _LSE + "]]",
     "Yn 1834 galwodd Lewis ef yn un o’r lleiaf yn y dywysogaeth, â dim ond dwy fferm nad oeddent gyda’i gilydd yn fwy na dau gant o erwau, a 44 o bobl yn byw ynddo. Ceisiwyd cael arian yma unwaith, meddai, ac roedd yr eglwys wedi’i chysegru i Sant Teilo, heb fynwent gaeedig. Cynhelid ei angladdau, ychwanegodd, gan amlaf ym mhlwyfi cyfagos Breudeth a Thregroes.[[cite:" + _LSE + "]]"),
    ("By 1921 the church was gone. The Royal Commission found only ‘a few bramble-grown foundations in the yard of St. Elvies farm’, about 35 feet by 17. Its font had gone to the church of St Aidan in Solva, and the last wedding in the old church was held about 1822. In the Taxatio of 1291, the great valuation of church lands, it was entered as the church of Llanelvech.[[cite:" + _ISE + "]]",
     "Erbyn 1921 roedd yr eglwys wedi mynd. Dim ond ychydig o sylfeini dan fieri yn iard fferm Llaneilfyw a gafodd y Comisiwn Brenhinol, tua 35 troedfedd wrth 17. Aethai ei bedyddfaen i eglwys Sant Aidan yn Solfach, a chynhaliwyd y briodas olaf yn yr hen eglwys tua 1822. Yn Nhaxatio 1291, prisiad mawr tiroedd yr eglwys, fe’i cofnodwyd fel eglwys Llanelvech.[[cite:" + _ISE + "]]"),
    ('The same small parish held more. Its southern point is Dinas Fawr, a promontory once cut off from the mainland by a rampart; its well, Ffynnon Dogfael, was covered over by 1921, with a field beside it still called Parc Ffynnon Dogvael. An earlier survey had seen a stone with a cross cut inside a circle on a gatepost by the road from St Elvis farm to Solva, and in July 1925 a cross-incised stone, probably the same one, was found again near the spot.[[cite:m30-inv-stelvies]]',
     'Roedd mwy yn y plwyf bach hwn. Ei bwynt deheuol yw Dinas Fawr, pentir a dorrwyd unwaith oddi wrth y tir mawr gan ragfur; roedd ei ffynnon, Ffynnon Dogfael, wedi’i gorchuddio erbyn 1921, a chae wrth ei hymyl yn dal i gael ei alw’n Barc Ffynnon Dogfael. Roedd arolwg cynharach wedi gweld carreg â chroes wedi’i thorri y tu mewn i gylch ar bostyn llidiart ger y ffordd o fferm Llaneilfyw i Solfach, ac ym mis Gorffennaf 1925 cafwyd carreg â chroes wedi’i thorri arni, yr un un yn ôl pob tebyg, gerllaw’r fan.[[cite:m30-inv-stelvies]]'),
    ("Fenton also wrote: ‘In this small parish on the farm of Llechvaen there is a large druidical monument of the Cromlech kind.’ Llechfaen means a slab or flat stone. He added that he scarce ever recollected ‘to have seen a Cromlech, if in a practicable or accessible situation, without a church not far off’. At St Elvis the Royal Commission’s two cromlechs, the only ones it listed in the parish, lie a few yards from the site of the church.[[cite:" + _FSE + "," + _GLF + "," + _ISE + "]]",
     "Ysgrifennodd Fenton hefyd: ‘In this small parish on the farm of Llechvaen there is a large druidical monument of the Cromlech kind.’ Ystyr llechfaen yw slab neu garreg wastad. Ychwanegodd mai prin y cofiai iddo weld cromlech, mewn man y gellid mynd ato, heb eglwys heb fod ymhell. Yn Llaneilfyw mae dwy gromlech y Comisiwn Brenhinol, yr unig rai a restrodd yn y plwyf, ychydig lathenni o safle’r eglwys.[[cite:" + _FSE + "," + _GLF + "," + _ISE + "]]"),
    ("## Who Was St Elvis?",
     "## Pwy Oedd Eilfyw Sant?"),
    ("The parish took its name from a saint. ‘Though the parish is called after St. Ailvyw (anglicised into Elvie)’, the Royal Commission wrote, ‘the church was dedicated to St. Teilo.’[[cite:" + _ISE + "]] Ailfyw or Elfyw is the name the Cymry (the Welsh) gave to Ailbe, the Irish bishop of Emly in Munster.[[cite:" + _LBS + "]]",
     "Cafodd y plwyf ei enw gan sant. Er bod y plwyf wedi’i enwi ar ôl Sant Ailfyw (Elvie yn Saesneg), meddai’r Comisiwn Brenhinol, roedd yr eglwys wedi’i chysegru i Sant Teilo.[[cite:" + _ISE + "]] Ailfyw neu Elfyw yw’r enw a roddodd y Cymry ar Ailbe, esgob Emly ym Munster yn Iwerddon.[[cite:" + _LBS + "]]"),
    ("In The Lives of the British Saints, Baring-Gould and Fisher set out the Welsh genealogies: ‘Ailbe or Elfyw was a son of Dirdan’, and his mother was Banhadlen, ‘daughter of Cynyr of Caergawch, and sister of S. Non’. That made him a cousin of Dewi, of the same generation. ‘He is known in Wales as Ailfyw or Elfyw’, they wrote, ‘who founded a church, now a ruin, called S. Elvis, in Welsh Llanailfyw, or -elfyw, near S. David’s, consequently near where lived his aunt, S. Non.’[[cite:" + _LBS + "]]",
     "Yn The Lives of the British Saints, gosododd Baring-Gould a Fisher yr achau Cymreig: roedd Ailbe neu Elfyw yn fab i Dirdan, a’i fam oedd Banhadlen, merch Cynyr o Gaer Gawch a chwaer Non Sant. Roedd hynny’n ei wneud yn gefnder i Ddewi, o’r un genhedlaeth. Fe’i hadwaenir yng Nghymru, meddent, fel Ailfyw neu Elfyw, a sefydlodd eglwys, sydd bellach yn adfail, o’r enw Llaneilfyw ger Tyddewi, yn agos felly at gartref ei fodryb, Non Sant.[[cite:" + _LBS + "]]"),
    ("His Irish Life tells that he was in Menevia, the old name of St Davids, when Dewi was born: Ailbe ‘remained in Menevia till David was born’, ‘and it was he who baptised and fostered him’. In the Latin Life of Dewi he appears as Heluus.[[cite:" + _LBS + "]] So the little parish beside the cromlechs carries the name of the saint who, in the Life, baptised the patron saint of Wales.",
     "Mae ei Fuchedd Wyddelig yn adrodd ei fod ym Mynyw, hen enw Tyddewi, pan anwyd Dewi: arhosodd Ailbe ym Mynyw nes geni Dewi, ac ef a’i bedyddiodd ac a’i maethodd. Ym Muchedd Ladin Dewi mae’n ymddangos fel Heluus.[[cite:" + _LBS + "]] Felly mae’r plwyf bach wrth ymyl y cromlechi yn dwyn enw’r sant a fedyddiodd nawddsant Cymru, yn ôl y Fuchedd."),
    ("## Lecha: The Stones",
     "## Lecha: Y Llechau"),
    ("Two miles north of St Elvis lies Lecha, with the greatest of the capstones Cadw measures here: an enormous stone 5.3 metres long, 3.7 metres wide and up to 1.3 metres thick. It now rests on two small side boulders, with another boulder against it, and the chamber beneath is only 0.1 metres high. A large natural lump of rock lies a little uphill.[[cite:" + _LC + "]]",
     "Ddwy filltir i’r gogledd o Laneilfyw mae Lecha, â’r mwyaf o’r meini capan a fesurir gan Cadw yma: maen anferth 5.3 metr o hyd, 3.7 metr o led a hyd at 1.3 metr o drwch. Mae bellach yn gorffwys ar ddau glogfaen ochr bach, a chlogfaen arall yn ei erbyn, a dim ond 0.1 metr o uchder yw’r siambr oddi tano. Mae talp mawr naturiol o graig ychydig i fyny’r llethr.[[cite:" + _LC + "]]"),
    ("The Royal Commission came on 19 April 1921 and gave the name its meaning: ‘On the farm of Lecha [Lleché or Llechau, the stones] are the remains of a cromlech which would appear to have sunk into the soft soil from the weight of the superincumbent capstone.’ It measured the capstone at some 15 feet by 11 and about 4 feet thick, and noted that an earlier survey spoke of two mounds here, ‘but only one exists at present’.[[cite:" + _ILC + "]]",
     "Daeth y Comisiwn Brenhinol ar 19 Ebrill 1921 a rhoi ystyr yr enw: ar fferm Lecha, sef Llechau, ‘y meini’, mae olion cromlech sydd fel petai wedi suddo i’r pridd meddal dan bwysau’r maen capan arni. Mesurodd y maen capan yn tua 15 troedfedd wrth 11 a thua 4 troedfedd o drwch, a nododd fod arolwg cynharach yn sôn am ddau dwmpath yma, ond mai dim ond un oedd yno bellach.[[cite:" + _ILC + "]]"),
    ("Llech is a flat stone or slab, from a root meaning broad and flat, and llechau is one of its plurals. The farm’s name means ‘the stones’.[[cite:" + _GL + "," + _ILC + "]]",
     "Carreg wastad neu slab yw llech, o wreiddyn sy’n golygu llydan a gwastad, a llechau yw un o’i lluosogion. Ystyr enw’r fferm yw ‘y meini’.[[cite:" + _GL + "," + _ILC + "]]"),
    ("About 200 yards south of the cromlech the Commission found a homestead moat, 10 feet wide and still full of water; the work measured 25 yards by 24 outside. Its water runs into the river Solva, which there forms the boundary between the parishes of Llanhywel and Whitchurch.[[cite:" + _ILC + "]]",
     "Tua 200 llath i’r de o’r gromlech cafodd y Comisiwn ffos amgylchynol hen dyddyn, 10 troedfedd o led ac yn llawn dŵr o hyd; roedd y gwaith yn 25 llath wrth 24 o’r tu allan. Mae ei dŵr yn rhedeg i afon Solfach, sydd yno’n ffin rhwng plwyfi Llanhywel a Thregroes.[[cite:" + _ILC + "]]"),
    ("## White House",
     "## White House"),
    ("White House lies 1.2 miles north-east of Lecha, in the parish of Llanrhian. Cadw records it in the middle of a field: a large capstone that has collapsed, and at least two uprights beneath it, on a low mound that rises only about 0.1 metres above the ground round it.[[cite:" + _WH + "]]",
     "Mae White House 1.2 milltir i’r gogledd-ddwyrain o Lecha, ym mhlwyf Llanrhian. Mae Cadw yn ei chofnodi yng nghanol cae: maen capan mawr sydd wedi cwympo, ac o leiaf ddau faen unionsyth oddi tano, ar dwmpath isel sy’n codi dim ond tua 0.1 metr uwchlaw’r tir o’i gwmpas.[[cite:" + _WH + "]]"),
    ("Like Lecha, it is a tomb brought low, its capstone down among its supporters. Carreg Samson stands 3.5 miles to its north-north-east.[[cite:" + _WH + "]]",
     "Fel Lecha, mae’n feddrod sydd wedi’i ddwyn yn isel, a’i faen capan i lawr ymysg ei gynheiliaid. Saif Carreg Samson 3.5 milltir i’r gogledd-gogledd-ddwyrain ohono.[[cite:" + _WH + "]]"),
    ("## Tre-ffynnon: The Stone Chest",
     "## Tre-ffynnon: Y Gist Garreg"),
    ("Tre-ffynnon lies 1.7 miles east of White House, in Brawdy. Cadw describes a chamber with a base 2 metres square, formed by three large uprights, each about 0.7 metres high, and open on its northern side. The capstone has slipped: it rests on the eastern upright and, at its northern end, on the ground.[[cite:" + _TF + "]]",
     "Mae Tre-ffynnon 1.7 milltir i’r dwyrain o White House, ym Mreudeth. Mae Cadw yn disgrifio siambr â sylfaen 2 fetr sgwâr, wedi’i ffurfio gan dri maen unionsyth mawr, pob un tua 0.7 metr o uchder, ac yn agored ar ei hochr ogleddol. Mae’r maen capan wedi llithro: mae’n gorffwys ar y maen unionsyth dwyreiniol ac, wrth ei ben gogleddol, ar y ddaear.[[cite:" + _TF + "]]"),
    ("The Royal Commission, which listed it in 1921 under the parish of Llandeloy, found it ‘standing conspicuously 400 feet above sea level’, about 500 yards east of the hamlet of Tre-ffynnon. It gave the capstone as 8½ feet by 6, ‘now partially fallen’, on ‘three massive supporting boulders so arranged as to form the three sides of an enclosure or chamber, 6 feet by 5 feet’, about 3 feet high.[[cite:" + _ITF + "]]",
     "Cafodd y Comisiwn Brenhinol, a’i rhestrodd yn 1921 dan blwyf Llan-lwy, ei bod yn sefyll yn amlwg 400 troedfedd uwchlaw lefel y môr tua 500 llath i’r dwyrain o bentrefan Tre-ffynnon. Rhoddodd y maen capan yn 8½ troedfedd wrth 6, wedi syrthio’n rhannol, ar dri chlogfaen cynnal anferth wedi’u gosod i ffurfio tair ochr lloc neu siambr, 6 troedfedd wrth 5, tua 3 troedfedd o uchder.[[cite:" + _ITF + "]]"),
    ("‘When perfect’, the Commission wrote, ‘the exterior must have had the appearance of a low and square stone chest.’ The inside had been filled with stones gathered from the field, and some years before, ‘several flagstones were met with in the course of ploughing a few yards from the cromlech’. It found no trace of a mound. Of the open north side it wrote that ‘there can be no doubt that it was originally closed up like the other sides’.[[cite:" + _ITF + "]]",
     "Pan oedd yn gyfan, ysgrifennodd y Comisiwn, mae’n rhaid bod iddi olwg cist garreg isel a sgwâr o’r tu allan. Roedd y tu mewn wedi’i lenwi â cherrig a gasglwyd o’r cae, a rai blynyddoedd ynghynt daethpwyd ar draws sawl llechfaen wrth aredig ychydig lathenni o’r gromlech. Ni chafodd unrhyw olion twmpath. Am yr ochr ogleddol agored, ysgrifennodd nad oedd amheuaeth iddi gael ei chau yn wreiddiol fel yr ochrau eraill.[[cite:" + _ITF + "]]"),
    ("The name is plain Cymraeg (Welsh): tref, a homestead or settlement, and ffynnon, a spring or well.[[cite:" + _GT + "," + _GF + "]] The tomb takes its name from the hamlet of Tre-ffynnon, 500 yards to its west.[[cite:" + _ITF + "]]",
     "Mae’r enw’n Gymraeg plaen: tref, cartref neu anheddiad, a ffynnon, tarddell neu bydew.[[cite:" + _GT + "," + _GF + "]] Mae’r beddrod yn cymryd ei enw o bentrefan Tre-ffynnon, 500 llath i’r gorllewin ohono.[[cite:" + _ITF + "]]"),
    ("## Lower Tregennis Above Ramsey Sound",
     "## Tregennis Isaf Uwchben Swnt Dewi"),
    ("At the western end of the peninsula, Lower Tregennis stands on a headland overlooking Ramsey Sound, the strait between the mainland and Ramsey Island. The ground round it has been disturbed, perhaps by quarrying. Two upright stones still stand, 1.1 metres and 0.8 metres high; beside them lie a probable fallen side stone, 0.7 by 0.7 by 0.3 metres, and a displaced capstone about 1.4 by 1.3 metres.[[cite:" + _TR + "]]",
     "Ym mhen gorllewinol y penrhyn, saif Tregennis Isaf ar bentir uwchben Swnt Dewi, y culfor rhwng y tir mawr ac Ynys Dewi. Mae’r tir o’i gwmpas wedi’i aflonyddu, efallai gan gloddio cerrig. Mae dau faen unionsyth yn dal i sefyll, 1.1 metr a 0.8 metr o uchder; wrth eu hymyl gorwedd maen ochr tebygol sydd wedi syrthio, 0.7 wrth 0.7 wrth 0.3 metr, a maen capan wedi’i symud tua 1.4 wrth 1.3 metr.[[cite:" + _TR + "]]"),
    ("Other stones to the south may mark a ruined chamber or passage. Cadw records the tomb as Neolithic, the work of the same first farmers who raised the chambers inland.[[cite:" + _TR + "]]",
     "Gallai meini eraill i’r de nodi siambr neu gyntedd adfeiliedig. Mae Cadw yn cofnodi’r beddrod fel un Neolithig, gwaith yr un ffermwyr cyntaf a gododd y siambrau yn y tir.[[cite:" + _TR + "]]"),
    ("The tomb carries the name of the farm of Tregennis, spelt Treginnis in the Royal Commission’s papers. In its list of the field names of St Davids parish is a Parc y garreg on Treginnis Issa, from the tithe schedule: parc is a field, and carreg a stone.[[cite:" + _ITG + "," + _GP + "]]",
     "Mae’r beddrod yn dwyn enw fferm Tregennis, a sillefir Treginnis ym mhapurau’r Comisiwn Brenhinol. Yn ei restr o enwau caeau plwyf Tyddewi mae Parc y garreg ar Dregennis Isaf, o’r rhestr degwm: cae yw parc, a maen yw carreg.[[cite:" + _ITG + "," + _GP + "]]"),
    ("## Lost Tombs and Neighbours",
     "## Beddrodau Coll a Chymdogion"),
    ("Not every tomb of Dewisland has survived. On the road from St Davids to Solva, Fenton passed through Llandridion, where ‘a large Cromlech’ had ‘existed in a field adjoining the road’, and on past ‘the Nine Wells’.[[cite:" + _FLL + "]] The Royal Commission found in 1921 that the cromlech no longer existed and was known only from Fenton’s account; it gave the proper form of the name as Llandrudion and noted that ‘it has nothing to do with Druids’.[[cite:" + _ILL + "]]",
     "Nid yw pob beddrod ym Mhebidiog wedi goroesi. Ar y ffordd o Dyddewi i Solfach, aeth Fenton drwy Landridion, lle bu cromlech fawr mewn cae wrth ymyl y ffordd, ac ymlaen heibio i Nine Wells.[[cite:" + _FLL + "]] Cafodd y Comisiwn Brenhinol yn 1921 nad oedd y gromlech yn bod mwyach a’i bod yn hysbys o adroddiad Fenton yn unig; rhoddodd Llandrudion fel ffurf gywir yr enw a nododd nad oes a wnelo ddim â derwyddon.[[cite:" + _ILL + "]]"),
    ("Out on St Davids Head, 2.8 miles north of Lower Tregennis, Coetan Arthur leans its capstone on a single upright, and on Carn Llidi the Commission recorded ‘two ruined cromlechs’ among the loose rocks in 1921.[[cite:m02-cadw-ca," + _ICL + "," + _TR + "]] North of Tre-ffynnon, 3.2 miles away above Abercastle, stands Carreg Samson.[[cite:" + _TF + "]]",
     "Allan ar Benmaen Dewi, 2.8 milltir i’r gogledd o Dregennis Isaf, mae Coetan Arthur yn pwyso’i faen capan ar un maen unionsyth, ac ar Garn Llidi cofnododd y Comisiwn ddwy gromlech adfeiliedig ymysg y creigiau rhydd yn 1921.[[cite:m02-cadw-ca," + _ICL + "," + _TR + "]] I’r gogledd o Dre-ffynnon, 3.2 milltir i ffwrdd uwchben Abercastell, saif Carreg Samson.[[cite:" + _TF + "]]"),
    ("Together they make a ring of tombs round the city of Dewi, from the headlands of the west to the farms of Brawdy, all within a few miles of one another.[[cite:" + _P2 + "]]",
     "Gyda’i gilydd maent yn gwneud cylch o feddrodau o gwmpas dinas Dewi, o bentiroedd y gorllewin i ffermydd Breudeth, i gyd o fewn ychydig filltiroedd i’w gilydd.[[cite:" + _P2 + "]]"),
    ("## Five Tombs, One Land",
     "## Pum Beddrod, Un Wlad"),
    ("The tombs of Dewisland carry the story of this corner of Wales from the first farmers to the saints. In the Neolithic, people who farmed between St Brides Bay and Ramsey Sound raised chambers under great capstones: the two at St Elvis by the sea, Lecha with its enormous sunken stone, the fallen chamber at White House, the square stone chest of Tre-ffynnon and the headland tomb of Lower Tregennis. Thousands of years later a little church rose a few yards from the St Elvis cromlechs, in a parish named for Elfyw, the saint who, in his Life, baptised Dewi. Fenton described the parish in 1811, the Royal Commission measured the stones in April 1921, and Cadw records them today. The farms still carry their names, Lecha for the stones and Tre-ffynnon for the spring, and the capstones still lie where the first farmers of Wales set them, round the city of Dewi.[[cite:" + _P2 + "," + _ISE + "," + _ILC + "," + _ITF + "," + _LBS + "," + _FSE + "]]",
     "Mae beddrodau Pebidiog yn cario hanes y gornel hon o Gymru o’r ffermwyr cyntaf i’r saint. Yn y cyfnod Neolithig cododd y bobl a ffermiai rhwng Bae Sain Ffraid a Swnt Dewi siambrau dan feini capan mawr: y ddwy yn Llaneilfyw wrth y môr, Lecha â’i maen anferth sydd wedi suddo, y siambr sydd wedi cwympo yn White House, cist garreg sgwâr Tre-ffynnon a beddrod pentir Tregennis Isaf. Filoedd o flynyddoedd wedyn cododd eglwys fach ychydig lathenni o gromlechi Llaneilfyw, mewn plwyf a enwyd ar ôl Elfyw, y sant a fedyddiodd Ddewi yn ôl ei Fuchedd. Disgrifiodd Fenton y plwyf yn 1811, mesurodd y Comisiwn Brenhinol y meini ym mis Ebrill 1921, ac mae Cadw yn eu cofnodi heddiw. Mae’r ffermydd yn dal i gario’u henwau, Lecha am y meini a Thre-ffynnon am y ffynnon, ac mae’r meini capan yn dal i orwedd lle gosododd ffermwyr cyntaf Cymru hwy, o gwmpas dinas Dewi.[[cite:" + _P2 + "," + _ISE + "," + _ILC + "," + _ITF + "," + _LBS + "," + _FSE + "]]"),
    ("-> place-cantref-pebidiog.html | The Cantref of Pebidiog",
     "-> place-cantref-pebidiog.html | Cantref Pebidiog"),
    ("-> town-st-davids.html | St Davids",
     "-> town-st-davids.html | Tyddewi"),
    ("-> person-dewi-sant.html | Dewi Sant, Saint David",
     "-> person-dewi-sant.html | Dewi Sant"),
    ("-> place-coetan-arthur-st-davids-head.html | Coetan Arthur, St Davids Head",
     "-> place-coetan-arthur-st-davids-head.html | Coetan Arthur, Penmaen Dewi"),
    ("-> place-standing-stones-and-crosses-of-dewisland.html | Standing Stones, Crosses and the Well of Dewisland",
     "-> place-standing-stones-and-crosses-of-dewisland.html | Meini Hirion, Croesau a Ffynnon Pebidiog"),
    ("-> place-carregsamson.html | Carreg Samson, Abercastle",
     "-> place-carregsamson.html | Carreg Samson, Abercastell"),
    ("-> place-tre-wallter-llwyd-and-the-tombs-of-mathry.html | Tre-Wallter Llwyd and the Tombs of Mathry",
     "-> place-tre-wallter-llwyd-and-the-tombs-of-mathry.html | Tre-Wallter Llwyd a Beddrodau Mathri"),
    ("-> place-garn-wen-and-pen-rhiw-tombs-of-goodwick.html | Garn Wen and Pen-rhiw, Goodwick",
     "-> place-garn-wen-and-pen-rhiw-tombs-of-goodwick.html | Garn Wen a Phen-rhiw, Wdig"),
    ("-> place-garn-turne-and-the-tombs-of-wolfscastle.html | Garn Turne and the Tombs of Wolfscastle",
     "-> place-garn-turne-and-the-tombs-of-wolfscastle.html | Garn Turne a Beddrodau Cas-blaidd"),
    ("-> town-haverfordwest.html | Haverfordwest",
     "-> town-haverfordwest.html | Hwlffordd"),
    ("-> story-great-stone-tombs-of-wales.html | The Great Stone Tombs of Wales",
     "-> story-great-stone-tombs-of-wales.html | Beddrodau Cerrig Mawr Cymru"),
])

PLACES = [
    ("bedd-yr-afanc-and-mountain-tombs", "Bedd yr Afanc and the Mountain Burial Chamber", "Bedd yr Afanc a Siambr Gladdu Mountain", "ancient", 51.97748, -4.75626,
     "Neolithic", "dolmen", "",
     "Two Neolithic tombs under the Preseli hills: Bedd yr Afanc, a gallery grave of paired stones in a long cairn, and the Mountain burial chamber with its capstone four metres square.",
     "Dau feddrod Neolithig dan fryniau’r Preseli: Bedd yr Afanc, bedd oriel o feini mewn parau mewn carnedd hir, a siambr gladdu Mountain â’i maen capan pedwar metr sgwâr."),
    ("tombs-of-dewisland", "Tombs of Dewisland: St Elvis, Lecha and Tregennis", "Beddrodau Pebidiog: Llaneilfyw, Lecha a Thregennis", "ancient", 51.87101, -5.17974,
     "Neolithic", "dolmen", "",
     "Five Neolithic burial chambers round St Davids: the two St Elvis chambers by Solva, Lecha, White House, Tre-ffynnon and Lower Tregennis above Ramsey Sound.",
     "Pum siambr gladdu Neolithig o gwmpas Tyddewi: dwy siambr Llaneilfyw ger Solfach, Lecha, White House, Tre-ffynnon a Thregennis Isaf uwchben Swnt Dewi."),
]

PHOTOS = {
 "bedd-yr-afanc-and-mountain-tombs": ("Bedd yr Afanc - geograph.org.uk - 7863657.jpg", "The paired stones of the Bedd yr Afanc passage on the moor below Mynydd Preseli", "Meini pâr llwybr Bedd yr Afanc ar y rhos islaw Mynydd Preseli", "Alan Richards, CC BY-SA 2.0"),
 "tombs-of-dewisland": ("Siamber Gladdu St Elvis Burial Chamber - geograph.org.uk - 4437988.jpg", "The St Elvis burial chamber near Solva", "Siambr gladdu Llaneilfyw ger Solfach", "Alan Richards, CC BY-SA 2.0"),
}
