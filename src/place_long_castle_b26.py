"""Seven group C castles, one shorter (five-minute) page each (Ifan, 7 December 2026: yes to the ~100 group C castles).
File b26: Castell Meurig, the castle of Llangadog (new place "castell-meurig"), Castell Nant y Garan in Llandyfriog (new
place "castell-nant-y-garan"), Castell Nonni in Llanllwni (new place "castell-nonni"), Castell Pencader, the castle of
Mabudryd, perhaps Dinweiler (new place "castell-pencader"; the village keeps its own page, town-pencader), Castell Pistog
at Bangor Teifi (new place "castell-pistog"), Castell Prysor in Cwm Prysor, Trawsfynydd (new place "castell-prysor"; it
also has a short section on the shared page place-gwynedd-commote-courts, which stays) and Castell y Blaidd in
Llanbadarn Fynydd (new place "castell-y-blaidd"). Same format as src/place_long_castle_b01.py and b22.
None of the seven had a place, a LONG, a GROW or a five-minute ADD before, so nothing was taken out of other files.

New sources, prefix cb26-, each opened and read on 8 December 2026: Cadw's scheduled-monument full reports (records 2115
CM099, 1856 CD052, 434 CM102, 2765 CM070, 1873 CD103, 3206 ME045, 1950 RD102); the Gatehouse gazetteer records 202, 144,
205, 207, 146, 509 and 848 (which quote Coflein, the Dyfed and Clwyd-Powys archaeological trusts, D. J. C. King and
Helen Burnham); J. E. Lloyd, A History of Wales (1911), vols. I and II, the Internet Archive text; Brut y Tywysogion, ed.
John Williams ab Ithel (1860), the Internet Archive text; Ella Armitage, The Early Norman Castles of the British Isles
(1912); the Royal Commission's Inventory of Merioneth (1921), Nos. 568 and 572 and the Carndochan entry; Thomas Pennant,
Tours in Wales, ed. John Rhys (1883), vol. II; Jonathan Williams, History of Radnorshire (1859); Samuel Lewis, A
Topographical Dictionary of Wales (1849) on British History Online (Llangadock, Llanvihangel-ar-Arth, Llanllwny,
Llandyvriog, Llanvair-Orllwyn, Bangor (Cardiganshire), Llanbadarn-Vynydd). Older keys reused for what their notes say:
t3e-lloyd-pencader-1146, t3e-lloyd-pencader-1163, bk-gerald-d2, b3d-morgan-pencader, lf-lloyd-caeo, gcc-inv-prysor,
gcc-gh-prysor, g23-lewis-trawsfynydd, ysg-lloyd-ardudwy, ysg-lloyd-cynan, yb-lloyd-1221, g43-lloyd-roads,
q0312e-lloyd-family, cb13-lloyd-maelienydd, t3b-lewis-atpar.

Left out for want of a source that could be opened here: the Royal Commission's inventories of Carmarthenshire (1917) and
Radnorshire (1913) (Google Books only), D. J. C. King's "The Castles of Cardiganshire" (Ceredigion, 1956; Welsh Journals
refused the fetch, so King is quoted only as the Gatehouse record quotes him), Coflein directly, and Paul Remfry's books
(given only as the Gatehouse record reports his view). The Pipe Roll of 1160 that Cadw ties to Castell Meurig is given
with the Gatehouse note that later scholars give it to Llandovery. Jonathan Williams's harsh words about the English at
Bangor Is-coed are left out (house rules); his account of Blaidd is told as his.
House rules (EDITORIAL.md): proud of the princes of Deheubarth and Gwynedd; the Cymry, Cymraeg; English place names on
English pages; miles, not km; evidence labels only "early chronicle", "archaeology", "recorded".
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHOW = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="
_GH = "https://gatehouse-gazetteer.info/Welshsites/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_GHB = ("Philip Davis, The Gatehouse gazetteer of medieval fortifications, quoting Coflein, Cadw and the county Historic Environment Records",
        "Philip Davis, gasetïr Gatehouse o amddiffynfeydd canoloesol, yn dyfynnu Coflein, Cadw a Chofnodion yr Amgylchedd Hanesyddol")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWISW = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_BRUT = ("ed. John Williams ab Ithel (London: Longman, 1860); Internet Archive", "gol. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive")
_ARM = ("Ella S. Armitage (London: John Murray, 1912); Internet Archive", "Ella S. Armitage (Llundain: John Murray, 1912); Internet Archive")
_INV = ("Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire, Inventory VI: County of Merioneth (London: HMSO, 1921); Internet Archive",
        "Comisiwn Brenhinol Henebion Cymru a Mynwy, Rhestr VI: Sir Feirionnydd (Llundain: HMSO, 1921); Internet Archive")
_PEN = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
        "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive")
_WIL = ("Jonathan Williams (Tenby: R. Mason, 1859; written about 1818); Internet Archive",
        "Jonathan Williams (Dinbych-y-pysgod: R. Mason, 1859; ysgrifennwyd tua 1818); Internet Archive")
_L1 = _AO + "historyofwalesfr01lloyuoft"
_L2 = _AO + "historyofwalesfr02lloyuoft"
_BR = _AO + "brutytywysogiono00cara"

# ---------- shared: the lands of Deheubarth ----------
_s("cb26-lloyd-cantrefmawr", "Lloyd, History of Wales, i", "Lloyd, History of Wales, i",
   "Vol. I, pp. 266–268: Emlyn, Cantref Mawr and Cantref Bychan", *_LLOYD,
   "Emlyn, the seventh cantref of Dyfed, lay opposite Ceredigion on the south bank of the Teifi, divided by the Cuch; "
   "Cenarth, the church of St Llawddog, with a remarkable salmon leap ‘said to be the work of the holy man himself’, was its chief church. Cantref Mawr was ‘a broad upland region, bounded by the Tywi, "
   "the Teifi and the Gwili’, mostly covered with dense scrub, ‘a stronghold of Welsh independence’ after the Normans came "
   "(Gerald called it the safest refuge of the people of South Wales); of its seven commotes ‘Mabelfyw and Mabudryd … were "
   "the commotes which lay along the Teifi, the former including Pencarreg, the later Pencader’; Dinefwr in Maenor Deilo was "
   "the ‘principal seat’ of Deheubarth. Cantref Bychan lined the south bank of the Tywi for thirty miles from Ystrad Ffin to "
   "near Carmarthen, in three commotes: Hirfryn, Y Cymwd Perfedd (the Middle Commote, reaching to the Black Mountains) and "
   "Is Cennen; in it was Myddfai, a royal manor, home of a family of hereditary physicians; the modern hundred of Perfedd "
   "represents its two northern commotes.",
   "Emlyn, seithfed cantref Dyfed, a orweddai gyferbyn â Cheredigion ar lan ddeheuol Teifi, wedi’i rannu gan afon Cuch; "
   "Cenarth, eglwys Sant Llawddog, â rhaeadr eogiaid hynod ‘y dywedir mai gwaith y gŵr sanctaidd ei hun ydoedd’, oedd ei phrif eglwys. Roedd y Cantref Mawr yn ‘ardal ucheldirol eang, a’i ffiniau’n Dywi, "
   "Teifi a Gwili’, dan brysgwydd trwchus gan mwyaf, ‘cadarnle annibyniaeth Gymreig’ wedi dyfod y Normaniaid (galwodd "
   "Gerallt ef yn noddfa ddiogelaf pobl De Cymru); o’i saith cwmwd, Mabelfyw a Mabudryd oedd y cymydau ar hyd Teifi, y cyntaf "
   "yn cynnwys Pencarreg a’r ail Bencader; Dinefwr ym Maenor Deilo oedd ‘prif sedd’ Deheubarth. Ymestynnai’r Cantref Bychan "
   "ar hyd glan ddeheuol Tywi am ddeng milltir ar hugain o Ystrad Ffin hyd at ymyl Caerfyrddin, mewn tri chwmwd: Hirfryn, Y "
   "Cymwd Perfedd (yn ymestyn i’r Mynydd Du) ac Is Cennen; ynddo roedd Myddfai, maenor frenhinol, cartref teulu o "
   "feddygon etifeddol; mae cantref modern Perfedd yn cynrychioli ei ddau gwmwd gogleddol.", _L1)
_s("cb26-lloyd-1216", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "Vol. II, p. 649: the partition of Aberdyfi, 1216", *_LLOYD,
   "Early in 1216 at Aberdyfi Llywelyn made a formal partition of the Welsh districts of the south, before an assembly "
   "‘which may be regarded as virtually a Welsh parliament, the first of its kind’, taking no share himself: Maelgwn "
   "received in Dyfed the Uppermost Cantref (with Carmarthen), Cemais and Emlyn (with Cilgerran), in Ystrad Tywi the two commotes of Mallaen "
   "and Hirfryn (with Llandovery) and in Ceredigion the two commotes of Gwinionydd and Mabwnion; to Rhys Gryg were assigned "
   "Cantref Mawr and Cantref Bychan (except the two commotes allotted to Maelgwn), with Cydweli and Carnwyllion; Ceredigion, "
   "with the castle of Cardigan, went to the sons of Gruffudd ap Rhys, except Maelgwn’s commotes, ‘which lay along the "
   "river Teifi’.",
   "Yn gynnar yn 1216 yn Aberdyfi gwnaeth Llywelyn raniad ffurfiol o ardaloedd Cymreig y de, gerbron cynulliad ‘y gellir "
   "ei ystyried i bob pwrpas yn senedd Gymreig, y gyntaf o’i bath’, heb gymryd dim iddo’i hun: cafodd Maelgwn yn Nyfed y "
   "Cantref Uchaf (gyda Chaerfyrddin), Cemais ac Emlyn (gyda Chilgerran), yn Ystrad Tywi ddau gwmwd Mallaen a Hirfryn (gyda Llanymddyfri) ac "
   "yng Ngheredigion ddau gwmwd Gwinionydd a Mabwnion; i Rys Gryg rhoddwyd y Cantref Mawr a’r Cantref Bychan (ac eithrio’r "
   "ddau gwmwd a roddwyd i Faelgwn), gyda Chydweli a Charnwyllion; aeth Ceredigion, gyda chastell Aberteifi, i feibion "
   "Gruffudd ap Rhys, ac eithrio cymydau Maelgwn, ‘a orweddai ar hyd afon Teifi’.", _L2)
_s("cb26-lloyd-ceredigion", "Lloyd, History of Wales, i", "Lloyd, History of Wales, i",
   "Vol. I, p. 193 note and p. 260: Iscoed, Gwinionydd and Bangor on the Teifi", *_LLOYD,
   "P. 260: ‘Iscoed and Gwinionydd, with their southward-sloping valleys and their meadows fringing the Teifi, were the two "
   "most desirable commotes of the land of Ceredig’; in later times the royal residence of Gwinionydd was at Pen Coed y Foel, "
   "near Llandysul, ‘and the bishop of St. David’s had also an important manor in this region of which the ancient church of "
   "Dewi at Bangor was the centre’. P. 193 note: ‘Bangor on the Teifi is an ancient church dedicated to St. David’, but "
   "nothing shows it was ever the seat of an important monastery. P. 260 also: here was Rhuddlan Teifi, ‘the Red Bank on the Teifi’, where Pryderi received Gwydion ap Dôn and his companions; note: ‘Pentre Rhuddlan, near High Mead, indicates the site’.",
   "T. 260: ‘Is-coed a Gwinionydd, â’u dyffrynnoedd yn goleddu tua’r de a’u dolydd ar ymyl Teifi, oedd y ddau gwmwd mwyaf "
   "dymunol yng ngwlad Ceredig’; yn ddiweddarach roedd llys brenhinol Gwinionydd ym Mhen Coed y Foel, ger Llandysul, ‘ac "
   "roedd gan esgob Tyddewi hefyd faenor bwysig yn yr ardal hon, ac eglwys hynafol Dewi ym Mangor oedd ei chanol’. T. 193 "
   "nodyn: ‘mae Bangor ar Deifi yn eglwys hynafol wedi’i chysegru i Ddewi Sant’, ond nid oes dim i ddangos iddi erioed fod yn "
   "sedd mynachlog bwysig. T. 260 hefyd: yma roedd Rhuddlan Teifi, ‘y Lan Goch ar Deifi’, lle croesawodd Pryderi Wydion ap Dôn a’i gymdeithion; nodyn: ‘Mae Pentre Rhuddlan, ger High Mead, yn dangos y safle’.", _L1)
_s("cb26-lloyd-1165", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "Vol. II, p. 519: the Lord Rhys wins Cardigan and Cilgerran, 1165–1166", *_LLOYD,
   "About 1 November 1165 the castle of Cardigan was betrayed to Rhys and razed; soon afterwards Rhys took the Carew "
   "stronghold of Cilgerran ‘and thus had Emlyn within his grasp; his territory now embraced Ceredigion, Ystrad Tywi and a "
   "large part of Dyfed’; in 1166 a Norman and Flemish army devastated the commote of Iscoed and twice tried to retake "
   "Cilgerran, but ‘he was not dislodged from his conquests’.",
   "Tua 1 Tachwedd 1165 bradychwyd castell Aberteifi i Rys a’i chwalu; yn fuan wedyn cipiodd Rhys gadarnle Cilgerran "
   "teulu Carew ‘a thrwy hynny roedd Emlyn yn ei afael; cynhwysai ei diriogaeth yn awr Geredigion, Ystrad Tywi a rhan fawr "
   "o Ddyfed’; yn 1166 anrheithiodd byddin o Normaniaid a Fflemiaid gwmwd Is-coed a cheisio ddwywaith adennill Cilgerran, "
   "ond ‘ni symudwyd ef o’i oresgyniadau’.", _L2)

# ---------- Castell Meurig ----------
_s("cb26-cadw-meurig", "Cadw scheduled monument CM099", "Heneb gofrestredig Cadw CM099", "Castell Meurig: scheduled monument full report", *_CADW,
   "Scheduled on 23 November 1950 in the community of Llangadog: a motte and bailey castle on a natural mound in the broad "
   "valley of the Tywi at the entrance to the side valley of the Afon Sawdde; a motte 10 m high and 15 m across the top in a "
   "ditch 2 m deep; a sub-rectangular bailey about 170 m long and 100 m wide to the south, with a single bank 2–2.3 m high "
   "outside and up to 1 m inside, and traces of the ditch on the west and east; ‘mentioned in the Pipe Rolls for 1160 and "
   "recorded as destroyed in 1209’; of national importance.",
   "Cofrestrwyd 23 Tachwedd 1950 yng nghymuned Llangadog: castell mwnt a beili ar fryncyn naturiol yn nyffryn llydan Tywi "
   "wrth fynedfa cwm ochr afon Sawdde; mwnt 10 m o uchder a 15 m ar draws ei ben mewn ffos 2 m o ddyfnder; beili tua "
   "petryal, tua 170 m o hyd a 100 m o led i’r de, ag un clawdd 2–2.3 m o uchder y tu allan a hyd at 1 m y tu mewn, ac "
   "olion y ffos ar y gorllewin a’r dwyrain; ‘crybwyllir yng Nghofnodion y Siecr am 1160 a chofnodir ei ddinistrio yn "
   "1209’; o bwysigrwydd cenedlaethol.", _SAM + "2115")
_s("cb26-gh-meurig", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Castell Meurig, Llangadog", *_GHB,
   "Also recorded as Castell Meiris, Castell Pridd, Lychewein and Llan Gadoc; scheduled monument CM099. Coflein: the castle "
   "is on an isolated natural knoll with low, damp ground on all sides but the north; a massive ditched mound, rather oval, "
   "about 46 m by 35 m, rising 9.2 m to a summit about 24 m by 14 m, at the north-east end of a pointed oval embanked "
   "bailey about 120 m by 88 m. Dyfed Archaeological Trust: about a mile south-east of Llangadog; captured ‘by catapults "
   "and slings’ by Prince Maelgwn ap Rhys in 1203 (T. Jones, 1952). Comment: the 1160 Pipe Roll payment for ‘Canterbohen’, "
   "which the Royal Commission tied to this castle, is given by later scholars (King 1983; History of the King’s Works) to "
   "Llandovery.",
   "Cofnodir hefyd fel Castell Meiris, Castell Pridd, Lychewein a Llan Gadoc; heneb gofrestredig CM099. Coflein: saif y "
   "castell ar fryncyn naturiol unig â thir isel, gwlyb ar bob ochr ond y gogledd; tomen fawr â ffos, hirgron braidd, tua 46 "
   "m wrth 35 m, yn codi 9.2 m i gopa tua 24 m wrth 14 m, ym mhen gogledd-ddwyreiniol beili hirgrwn pigfain â chlawdd, tua "
   "120 m wrth 88 m. Ymddiriedolaeth Archaeolegol Dyfed: tua milltir i’r de-ddwyrain o Langadog; cipiwyd ‘â chatapwltau a "
   "ffyn tafl’ gan y Tywysog Maelgwn ap Rhys yn 1203 (T. Jones, 1952). Sylw: mae ysgolheigion diweddarach (King 1983; "
   "History of the King’s Works) yn rhoi taliad Cofnod y Siecr 1160 am ‘Canterbohen’, a gysylltodd y Comisiwn Brenhinol â’r "
   "castell hwn, i Lanymddyfri.", _GH + "202.html")
_s("cb26-lewis-llangadog", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Llangadock", *_LEWISW,
   "Llangadock (Llan-Gadog-Fawr), a market town in the Lower division of the hundred of Perveth, named from its church of St "
   "Cadog; the town ‘was distinguished for its castle, of which frequent notice occurs in the Welsh annals’, builder and date "
   "unknown, ‘an object of the greatest importance’ in the struggles of the princes of South Wales; after the conquest it "
   "was probably neglected and fell into decay; Rhys Fychan complained to the archbishop of Canterbury that the English had "
   "plundered the church of Llangadock, wounded the priest before the high altar, stabled their horses in the church and "
   "burned the houses of the town. The town lies between the rivers Brân and Sawdde, near the Tywi. In 1283 Bishop Thomas Beck "
   "planned to make the church collegiate, but died first. ‘Llangadock Castle occupied the area of a large oval intrenchment "
   "on the eastern side of the waste of Carreg-Sawdde, called Castell-Meiris; and the keep was built on the summit of a high "
   "rock, upon the north side, scarped conically all round, and very deeply moated’; the Sawdde defended it on the north-west "
   "and a morass with the waters of the Meiris brook on the south-east; its stones were used to build the farmhouses of "
   "Glan-Sawdde and Caerhên. Near the parish is the great stone rampart of Garn Gôch.",
   "Llangadog (Llan-Gadog-Fawr), tref farchnad yn rhan isaf cantref Perfedd, a enwyd o’i heglwys i Sant Cadog; roedd y dref "
   "‘yn nodedig am ei chastell, y ceir sôn mynych amdano yn yr hen gronicl’, heb wybod pwy a’i cododd na phryd, ‘yn wrthrych "
   "o’r pwys mwyaf’ yn ymrafaelion tywysogion De Cymru; wedi’r goncwest fe’i hesgeuluswyd, mae’n debyg, ac aeth yn adfail; "
   "cwynodd Rhys Fychan wrth archesgob Caergaint fod y Saeson wedi ysbeilio eglwys Llangadog, clwyfo’r offeiriad o flaen yr "
   "allor fawr, troi’r eglwys yn stabl i’w ceffylau a llosgi tai’r dref. Saif y dref rhwng afonydd Brân a Sawdde, ger Tywi. "
   "Yn 1283 bwriadai’r Esgob Thomas Beck wneud yr eglwys yn golegol, ond bu farw cyn hynny. ‘Safai Castell Llangadog o fewn "
   "gwrthglawdd hirgrwn mawr ar ochr ddwyreiniol tir comin Carreg Sawdde, a elwir Castell Meiris; codwyd y gorthwr ar ben "
   "craig uchel, ar yr ochr ogleddol, wedi’i naddu’n gôn o amgylch ac â ffos ddofn iawn’; amddiffynnai Sawdde ef ar y "
   "gogledd-orllewin a chors a dyfroedd nant Meiris ar y de-ddwyrain; defnyddiwyd ei gerrig i godi ffermdai Glan Sawdde a "
   "Chaerhên. Ger y plwyf mae rhagfur carreg mawr Garn Goch.", _BHOW + "pp14-24")
_s("cb26-brut-1203", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, pp. 259–261: 1203 and 1204", *_BRUT,
   "1203: ‘Gwenwynwyn, and Maelgwn, son of Rhys, by devices got possession of the castle of Llanymddyvri, and the castle of "
   "Llangadog; and the castle of Dineirth was completed’ (one manuscript says the two castles were won from them). 1204: "
   "Maelgwn ‘lost the keys of all his dominion, to wit, Llanymddyvri and Dinevwr; for the sons of his brother Gruffudd "
   "manfully won them from him’.",
   "1203: ‘a Gwenwynwyn a Maelgwn ap Rhys drwy ddychymygion a gawsant gastell Llanymddyfri a chastell Llangadog; ac y "
   "cwplawyd castell Dineirth’ (dywed un llawysgrif i’r ddau gastell gael eu hennill arnynt). 1204: collodd Maelgwn "
   "‘allweddau ei holl gyfoeth, nid amgen Llanymddyfri a Dinefwr, canys meibion ei frawd a’u henillodd arno yn wrol’.", _BR)
_s("cb26-brut-1207", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 263: 1207 and 1208", *_BRUT,
   "Under 1207: ‘Rhys the Little, son of the lord Rhys, took possession of the castle of Llangadog’ (the Brut names him so; he "
   "is Rhys Gryg), though he had made an agreement with his nephews when they delivered to him the castle of Dinefwr. Under "
   "1208: ‘Rhys and Owain, sons of Gruffudd, attacked the castle of Llangadog, which they burned, killing some of the "
   "garrison, and imprisoning others.’ (Lloyd shows the Brut is a year behind in these entries.)",
   "Dan 1207: ‘Rhys Fychan ap yr Arglwydd Rhys a gymerth gastell Llangadog’ (dyma enw’r Brut arno; Rhys Gryg ydyw), er "
   "iddo wneud cytundeb â’i neiaint pan roddasant iddo gastell Dinefwr. Dan 1208: ‘Rhys ac Owain, meibion Gruffudd, a "
   "ymosodasant ar gastell Llangadog, a’i losgi, gan ladd rhai o’r gwarchodlu a charcharu eraill.’ (Mae Lloyd yn dangos "
   "bod y Brut flwyddyn ar ei hôl hi yn y cofnodion hyn.)", _BR)
_s("cb26-lloyd-1203", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, p. 619: Maelgwn in Ystrad Tywi, 1203–1204", *_LLOYD,
   "On 2 July 1201 Maredudd ap Rhys, lord of Cantref Bychan and its castle of Llandovery, was killed; his brother Gruffudd "
   "took his lands but died on 25 July, leaving two young sons, Rhys and Owain (p. 618). In 1203 Maelgwn called on the aid "
   "of his old ally Gwenwynwyn ‘and with his help seized Dinefwr in Cantref Mawr and Llandovery and Llangadock in Cantref "
   "Bychan, to the exclusion of his nephews’; in 1204 a compact between the nephews and Rhys Gryg drove him from Ystrad Tywi, "
   "‘under which the former took Cantref Bychan and the latter Cantref Mawr’.",
   "Ar 2 Gorffennaf 1201 lladdwyd Maredudd ap Rhys, arglwydd y Cantref Bychan a’i gastell yn Llanymddyfri; cymerodd ei "
   "frawd Gruffudd ei diroedd ond bu farw ar 25 Gorffennaf, gan adael dau fab ifanc, Rhys ac Owain (t. 618). Yn 1203 galwodd "
   "Maelgwn ar ei hen gynghreiriad Gwenwynwyn ‘a chyda’i help cipio Dinefwr yn y Cantref Mawr a Llanymddyfri a Llangadog yn "
   "y Cantref Bychan, gan gau ei neiaint allan’; yn 1204 gyrrwyd ef o Ystrad Tywi gan gytundeb rhwng y neiaint a Rhys Gryg, "
   "‘a’r cyntaf yn cymryd y Cantref Bychan a’r olaf y Cantref Mawr’.", _L2)
_s("cb26-lloyd-1208", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 621–622: Llangadock and Llywelyn, 1208", *_LLOYD,
   "In 1208 Llywelyn took Southern Powys and occupied Ceredigion as far as the Ystwyth, rebuilt Aberystwyth and gave the land "
   "between the Ystwyth and the Aeron to the sons of Gruffudd ap Rhys; ‘The young Rhys and Owain, established since 1204 in "
   "Cantref Bychan, had of late been hard pressed by their neighbour, Rhys Gryg, who had just destroyed their castle of "
   "Llangadock, but they had now a powerful patron and defender’; note: so the Brut (Welsh text p. 262); Annales Cambriae MS "
   "B names the castle ‘Luchewein’ and puts the deed in 1206; the Brut has dropped the year 1207 and is a year behind from "
   "here to 1212.",
   "Yn 1208 cymerodd Llywelyn Bowys Wenwynwyn a meddiannu Ceredigion hyd at Ystwyth, ailgodi Aberystwyth a rhoi’r tir rhwng "
   "Ystwyth ac Aeron i feibion Gruffudd ap Rhys; ‘Roedd Rhys ac Owain ifanc, a sefydlwyd er 1204 yn y Cantref Bychan, dan "
   "bwysau’n ddiweddar gan eu cymydog, Rhys Gryg, a oedd newydd ddinistrio eu castell yn Llangadog, ond roedd ganddynt yn "
   "awr noddwr ac amddiffynnwr nerthol’; nodyn: felly’r Brut (y testun Cymraeg t. 262); mae Annales Cambriae llsgr. B yn "
   "enwi’r castell yn ‘Luchewein’ ac yn rhoi’r weithred yn 1206; mae’r Brut wedi colli’r flwyddyn 1207 ac mae flwyddyn ar ei "
   "hôl hi o’r fan hon hyd 1212.", _L2)
_s("cb26-armitage-llangadog", "Armitage, Early Norman Castles", "Armitage, Early Norman Castles",
   "The Early Norman Castles of the British Isles, pp. 289–290 and 394–395: Llangadog", *_ARM,
   "‘This castle also does not appear till 1203; it was razed or burnt at least thrice in five years’ (citing Annales "
   "Cambriae 1205 and the Brut 1207, 1208); ‘A mound of earth on the banks of the Sawddwy River, near where the Roman road "
   "from Brecon is supposed to have reached the Towy valley, is all that remains of it’; Lewis says it stands in a large oval "
   "entrenchment and that the motte is of natural rock, scarped conically and deeply moated. Appendix: ‘Luchewein’ should not "
   "be identified with Llangadog; Lloyd thinks it may be a castle at Llwch Owain in Llanarthney.",
   "‘Nid yw’r castell hwn chwaith yn ymddangos tan 1203; fe’i chwalwyd neu’i losgi o leiaf dair gwaith mewn pum mlynedd’ "
   "(gan ddyfynnu Annales Cambriae 1205 a’r Brut 1207, 1208); ‘Tomen o bridd ar lannau afon Sawdde, ger y man lle tybir i’r "
   "ffordd Rufeinig o Aberhonddu gyrraedd dyffryn Tywi, yw’r cyfan sydd ar ôl ohono’; dywed Lewis ei fod o fewn gwrthglawdd "
   "hirgrwn mawr a bod y mwnt o graig naturiol, wedi’i naddu’n gôn ac â ffos ddofn. Atodiad: ni ddylid uniaethu ‘Luchewein’ "
   "â Llangadog; tybia Lloyd y gall fod yn gastell yn Llwch Owain yn Llanarthne.", _AO + "earlynormancastl00armiuoft")

# ---------- Castell Pencader ----------
_s("cb26-cadw-pencader", "Cadw scheduled monument CM070", "Heneb gofrestredig Cadw CM070", "Castle Pencader: scheduled monument full report", *_CADW,
   "A motte and bailey castle in the community of Llanfihangel-ar-Arth, on a level promontory naturally defended by steep "
   "slopes with streams at their foot on the north and east; the motte is a flat-topped mound about 40 m across and 5.5 m "
   "high, with a summit about 24 m across, divided from the bailey to the west by a ditch about 13 m across and 1.2 m deep; "
   "much of the bailey is now under a school building, and what remains is partly marked by scarps; of national importance.",
   "Castell mwnt a beili yng nghymuned Llanfihangel-ar-arth, ar bentir gwastad a amddiffynnir yn naturiol gan lethrau serth "
   "â nentydd wrth eu godre ar y gogledd a’r dwyrain; mae’r mwnt yn domen â phen gwastad tua 40 m ar draws a 5.5 m o uchder, "
   "â chopa tua 24 m ar draws, wedi’i gwahanu oddi wrth y beili i’r gorllewin gan ffos tua 13 m ar draws ac 1.2 m o ddyfnder; "
   "mae llawer o’r beili dan adeilad ysgol bellach, a’r hyn sydd ar ôl wedi’i nodi’n rhannol gan sgarpiau; o bwysigrwydd "
   "cenedlaethol.", _SAM + "2765")
_s("cb26-gh-pencader", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Castell Pencader, Llanfihangel-ar-Arth", *_GHB,
   "Also recorded as Mabudrud, Mabudryd and Dinweiler; scheduled monument CM070. Coflein: a rather irregular flat-topped "
   "mound about 40 m across and up to 5.4 m high at the tip of a level promontory, cut off from the bailey on the west by a "
   "ditch some 13 m across; the bailey took up the rest of the promontory, an irregular figure about 72 m north to south by "
   "48 m, now mostly under school buildings and yards. The scheduling report gives the height of the motte above the bottom "
   "of the ditch as 25–30 ft. Comment: ‘Fine motte and bailey. Suggested site for Castle of Mabudrud mentioned 1145 (which "
   "may be the same as Dinweiler mentioned 1146, 1151, 1159).’",
   "Cofnodir hefyd fel Mabudrud, Mabudryd a Dinweiler; heneb gofrestredig CM070. Coflein: tomen braidd yn afreolaidd â "
   "phen gwastad, tua 40 m ar draws a hyd at 5.4 m o uchder ar flaen pentir gwastad, wedi’i thorri oddi wrth y beili ar y "
   "gorllewin gan ffos tua 13 m ar draws; llenwai’r beili weddill y pentir, ffurf afreolaidd tua 72 m o’r gogledd i’r de wrth "
   "48 m, dan adeiladau ac iardiau ysgol gan mwyaf heddiw. Rhydd yr adroddiad cofrestru uchder y mwnt uwchben gwaelod y ffos "
   "yn 25–30 troedfedd. Sylw: ‘Mwnt a beili gwych. Awgrymir mai safle Castell Mabudrud y sonnir amdano yn 1145 ydyw (a all "
   "fod yr un â Dinweiler y sonnir amdano yn 1146, 1151, 1159).’", _GH + "207.html")
_s("cb26-lloyd-1146", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 501–502: the castle of Mabudryd, 1145–1146", *_LLOYD,
   "As early as 1146, when the elder was about sixteen, Maredudd and Rhys appeared with their brother Cadell at the head of "
   "the armies of Deheubarth, sweeping down ‘from the uplands of Cantref Mawr upon castle and town’. In 1145 Earl Gilbert "
   "came to his earldom, rebuilt Carmarthen and, with a view to recovering Ceredigion, built a castle ‘in the commote of "
   "Mabudryd, at Pencader or in its neighbourhood’; in 1146 Cadell, with the young Maredudd and Rhys, ‘attacked … the new "
   "castle of Mabudryd, took it by storm and slew the garrison’; note: ‘The identity is assumed of the castle in Mabudryd and "
   "“gastell dinweileir yr hwnn awnathoed gilbert Iarll”’. With Hywel ab Owain they then took Carmarthen and Llansteffan, "
   "and young Maredudd held Carmarthen against a far larger force and ‘flung down into the fosse the scaling ladders’.",
   "Mor gynnar ag 1146, pan oedd yr hynaf tua un ar bymtheg oed, ymddangosodd Maredudd a Rhys gyda’u brawd Cadell ar ben "
   "byddinoedd Deheubarth, yn disgyn ‘o ucheldir y Cantref Mawr ar gastell a thref’. Yn 1145 daeth yr Iarll Gilbert i’w "
   "iarllaeth, ailgodi Caerfyrddin ac, er mwyn adennill Ceredigion, codi castell ‘yng nghwmwd Mabudryd, ym Mhencader neu’n "
   "agos ato’; yn 1146 ymosododd Cadell, gyda Maredudd a Rhys ifanc, ‘ar gastell newydd Mabudryd, ei gymryd drwy ruthr a "
   "lladd y gwarchodlu’; nodyn: tybir mai’r un yw’r castell ym Mabudryd a ‘gastell dinweileir yr hwnn awnathoed gilbert "
   "Iarll’. Gyda Hywel ab Owain cipiasant Gaerfyrddin a Llansteffan wedyn, a daliodd Maredudd ifanc Gaerfyrddin yn erbyn "
   "llu llawer mwy a ‘thaflu’r ysgolion dringo i lawr i’r ffos’.", _L2)
_s("cb26-brut-1145", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, pp. 168–169 (the year 1145 in the chronicle)", *_BRUT,
   "‘In that year Cadell, son of Gruffudd, reduced the castle of Dinweileir, which had been erected by earl Gilbert. A little "
   "while afterwards, he and Howel, son of Owain, overcame the castle of Caermarthen in a severe struggle.’ In the same "
   "year’s entry: ‘Meurug, son of Madog, son of Rhirid, who was called Meurug Tybodiad’ was killed, ‘And then Maredudd, son "
   "of Madog, son of Idnerth, was killed by Hugh de Mortimer.’",
   "‘Yn y flwyddyn honno y goresgynnodd Cadell ap Gruffudd gastell Dinweileir, yr hwn a wnaethoedd Gilbert iarll. Ychydig "
   "wedi hynny y gorfu ef a Hywel ab Owain gastell Caerfyrddin drwy gadarn ymryson.’ Yng nghofnod yr un flwyddyn lladdwyd "
   "‘Meurig ap Madog ap Rhirid, yr hwn a elwid Meurig Tybodiad’, ‘Ac yna y llas Maredudd ap Madog ab Idnerth gan Hu o "
   "Mortymer.’", _BR)
_s("cb26-brut-1150", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 181 (the year 1150 in the chronicle)", *_BRUT,
   "Cadell, Maredudd and Rhys repaired the castle of Ystrad Meurig; Maredudd and Rhys entered Gower and burned the castle of "
   "Aberllychwr; ‘In the same year, both of them repaired the castle of Dinweileir’.",
   "Atgyweiriodd Cadell, Maredudd a Rhys gastell Ystrad Meurig; aeth Maredudd a Rhys i Gŵyr a llosgi castell Aberllychwr; "
   "‘Yn yr un flwyddyn atgyweiriodd y ddau ohonynt gastell Dinweileir’.", _BR)
_s("cb26-lloyd-1159", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 510–511: Rhys at Dinweiler, 1159", *_LLOYD,
   "In 1159 Rhys ap Gruffudd was again in arms, attacking the castles of Dyfed and besieging Carmarthen until Earl Reginald "
   "of Cornwall came to its relief; he was forced ‘to retire to the wilds of Cantref Mawr and entrench himself in his castle "
   "of Dinweiler’; five earls, Reginald of Cornwall, William of Gloucester, Roger of Hertford, Richard of Pembroke and "
   "Patrick of Salisbury, marched together ‘to hunt Rhys out of his lair’, but ‘found him too strongly posted to venture "
   "upon an assault against him, and parted company without having effected anything’; the attempt was ‘a notable fiasco, "
   "which only served to bring out the high courage of the prince and the defensive strength of his position’.",
   "Yn 1159 roedd Rhys ap Gruffudd dan arfau eto, yn ymosod ar gestyll Dyfed ac yn gwarchae ar Gaerfyrddin nes i’r Iarll "
   "Reginald o Gernyw ddod i’w hachub; gorfu iddo ‘gilio i anialdir y Cantref Mawr a’i gadarnhau ei hun yn ei gastell yn "
   "Ninweiler’; gorymdeithiodd pum iarll, Reginald o Gernyw, William o Gaerloyw, Roger o Hertford, Richard o Benfro a "
   "Patrick o Salisbury, gyda’i gilydd ‘i hela Rhys o’i ffau’, ond ‘cawsant ef yn rhy gadarn ei safle iddynt fentro ymosod "
   "arno, a gwahanasant heb gyflawni dim’; roedd yr ymgais yn ‘fethiant nodedig, na wnaeth ddim ond dangos dewrder mawr y "
   "tywysog a chryfder amddiffynnol ei safle’.", _L2)
_s("cb26-brut-1162", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 199 (the year 1162 in the chronicle)", *_BRUT,
   "King Henry ‘moved an army against South Wales; and he came to Pencader; and after Rhys had delivered hostages to him, he "
   "returned to England’; then ‘Rhys, son of Gruffudd, took possession of Cantrev Mawr and the castle of Dinevwr’.",
   "Cododd y Brenin Harri ‘lu yn erbyn Deheubarth; a daeth hyd ym Mhencader; ac wedi i Rys roi gwystlon iddo, dychwelodd i "
   "Loegr’; yna ‘cymerodd Rhys ap Gruffudd y Cantref Mawr a chastell Dinefwr’.", _BR)
_s("cb26-brut-1223", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, pp. 313–315 (the year 1223 in the chronicle)", *_BRUT,
   "When William Marshal, earl of Pembroke, came from Ireland and took Cardigan and Carmarthen, Llywelyn sent his son "
   "Gruffudd with a large army, and Rhys Gryg with his men, to Carnwyllion to stop him; ‘And Llywelyn himself, with all his "
   "power, proceeded to Mabudrud; and there he waited for tidings from his men, and as to the advance of the earl.’",
   "Pan ddaeth Wiliam Marsial, iarll Penfro, o Iwerddon a chymryd Aberteifi a Chaerfyrddin, anfonodd Llywelyn ei fab "
   "Gruffudd gyda llu mawr, a Rhys Gryg a’i wŷr, i Garnwyllion i’w atal; ‘A Llywelyn ei hun, â’i holl allu, a aeth i "
   "Fabudryd; ac yno y disgwyliodd am chwedlau gan ei wŷr, ac am ddyfodiad yr iarll.’", _BR)
_s("cb26-lewis-llanfihangel", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llanvihangel-ar-Arth", *_LEWISW,
   "Llanvihangel-ar-Arth or Yeroth, a parish of 1,993 people on the Teifi, nearly eight miles long and seven broad, 12 miles "
   "north of Carmarthen; Gerald, Lewis says, made it the scene of the battle between Hywel and Gruffudd ap Llywelyn; Rhys ap "
   "Gruffudd held an interview here with Henry II and made his submission; the church of St Michael stands on an eminence "
   "on the south bank of the Teifi, with a stone inscribed ‘Hic Jacet Ulcacinus Filius Senomacili’; the chapel of Pencader "
   "had been in ruins for about a century, though its cemetery was still entire; a British school was established at "
   "Pencader in 1846; near the village are the remains of an ancient encampment; on the banks of the Teifi near the "
   "boundary of Llanllwni is ‘a lofty embankment, the history of which is unknown’.",
   "Llanfihangel-ar-arth, plwyf o 1,993 o bobl ar Deifi, bron wyth milltir o hyd a saith o led, 12 milltir i’r gogledd o "
   "Gaerfyrddin; gosododd Gerallt, medd Lewis, y frwydr rhwng Hywel a Gruffudd ap Llywelyn yma; cyfarfu Rhys ap Gruffudd â "
   "Harri II yma a gwneud ei ymostyngiad; saif eglwys Sant Mihangel ar godiad tir ar lan ddeheuol Teifi, â charreg yn dwyn y "
   "geiriau ‘Hic Jacet Ulcacinus Filius Senomacili’; roedd capel Pencader yn adfail ers tua chanrif, er bod ei fynwent yn "
   "gyfan; sefydlwyd Ysgol Frutanaidd ym Mhencader yn 1846; ger y pentref mae olion hen wersyll; ar lannau Teifi ger ffin "
   "Llanllwni mae ‘clawdd uchel nad oes neb yn gwybod ei hanes’.", _BHOW + "pp129-147")

# ---------- Castell Nonni ----------
_s("cb26-cadw-nonni", "Cadw scheduled monument CM102", "Heneb gofrestredig Cadw CM102", "Castell Nonni: scheduled monument full report", *_CADW,
   "Scheduled on 4 July 1951 in the community of Llanllwni: a motte and bailey castle; the motte is a large conical mound "
   "about 28 m across, about 5 m high and 12 m across the top; on the south-east is part of a ditch about 0.5 m deep that "
   "may once have gone all round; east of the motte a low rise may be the bank of a bailey; of national importance.",
   "Cofrestrwyd 4 Gorffennaf 1951 yng nghymuned Llanllwni: castell mwnt a beili; mae’r mwnt yn domen gonigol fawr tua 28 "
   "m ar draws, tua 5 m o uchder a 12 m ar draws ei phen; ar y de-ddwyrain mae rhan o ffos tua 0.5 m o ddyfnder a allai fod "
   "wedi mynd o’i chwmpas i gyd unwaith; i’r dwyrain o’r mwnt gall codiad isel fod yn glawdd beili; o bwysigrwydd "
   "cenedlaethol.", _SAM + "434")
_s("cb26-gh-nonni", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Castell Nonni, Llanllwni", *_GHB,
   "Scheduled monument CM102. Coflein: a steep-sided circular mound on the tip of a gentle spur on north-west-facing "
   "slopes, about 28 m across and rising 3.4 m to 4.0 m to a level summit some 16 m across, with traces of a ditch on the "
   "south-east. Dyfed Archaeological Trust: the motte still stands about 4 m high; the ditch can still be seen on the east, "
   "though only 0.5 m deep; trees planted on the top protect it from erosion; a slight rise to the east may be where the "
   "bailey stood.",
   "Heneb gofrestredig CM102. Coflein: tomen gron â llethrau serth ar flaen trwyn tyner ar lethrau sy’n wynebu’r "
   "gogledd-orllewin, tua 28 m ar draws ac yn codi 3.4 m i 4.0 m i gopa gwastad tua 16 m ar draws, ag olion ffos ar y "
   "de-ddwyrain. Ymddiriedolaeth Archaeolegol Dyfed: mae’r mwnt yn dal tua 4 m o uchder; gellir gweld y ffos ar y dwyrain o "
   "hyd, er mai dim ond 0.5 m o ddyfnder ydyw; mae coed a blannwyd ar ei phen yn ei hamddiffyn rhag erydu; efallai mai lle’r "
   "beili yw codiad bach i’r dwyrain.", _GH + "205.html")
_s("cb26-lewis-llanllwni", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Llanllwny", *_LEWISW,
   "Llanllwny (Llan-Llawnwy), a parish of 908 people in the Higher division of the hundred of Cathinog, 9 miles south-west "
   "of Lampeter; named from its church of St Llonio, ‘one of the congregation of St. Illtyd, an eminent preacher of "
   "Christianity, who flourished in the fifth century’; on the south bank of the Teifi, which divides it from Cardiganshire, "
   "on the road from Carmarthen to Lampeter; 6,624 acres, 1,700 of them common; the church ‘romantically situated on a rocky "
   "eminence’ above the Teifi; ‘On a farm called Maes Nonny, or the “nuns’ field,” in the parish, it is said there was "
   "anciently a nunnery, but nothing is known of its foundation or its history. A tumulus, designated Y Castell, still "
   "remains on this farm; and near it is a spring, termed Fynnon Nonny, or the “nuns’ well.”’ Near the church are traces of "
   "a priory called Hên Briordŷ, said to have been a cell of Strata Florida.",
   "Llanllwni (Llan-Llawnwy), plwyf o 908 o bobl yn rhan uchaf cantref Catheiniog, 9 milltir i’r de-orllewin o Lanbedr Pont "
   "Steffan; a enwyd o’i eglwys i Sant Llonio, ‘un o gynulleidfa Sant Illtud, pregethwr Cristnogaeth nodedig, a flodeuai yn "
   "y bumed ganrif’; ar lan ddeheuol Teifi, sy’n ei wahanu oddi wrth Sir Aberteifi, ar y ffordd o Gaerfyrddin i Lanbedr; "
   "6,624 erw, 1,700 ohonynt yn dir comin; yr eglwys ‘mewn safle rhamantus ar fryncyn creigiog’ uwchben Teifi; ‘Ar fferm o’r "
   "enw Maes Nonni, neu “cae’r lleianod”, yn y plwyf, dywedir bod lleiandy yno gynt, ond ni wyddys dim am ei sefydlu na’i "
   "hanes. Mae twmpath o’r enw Y Castell yn aros ar y fferm hon; a gerllaw mae ffynnon, Ffynnon Nonni, neu “ffynnon y "
   "lleianod”.’ Ger yr eglwys mae olion priordy a elwir yr Hen Briordy, y dywedir ei fod yn gell i Ystrad Fflur.", _BHOW + "pp75-85")

# ---------- Castell Nant y Garan ----------
_s("cb26-cadw-nantygaran", "Cadw scheduled monument CD052", "Heneb gofrestredig Cadw CD052", "Castell Nant-y-Garan: scheduled monument full report", *_CADW,
   "Scheduled on 8 December 1948 in the community of Llandyfriog: the remains of a motte and ditch of the medieval period; a "
   "steep-sided and flat-topped circular mound about 33 m across and about 4 m high; the summit about 20 m across; the ditch, "
   "the northern two-thirds of which is wet, about 7 m wide and 2 m deep; no sign of a bailey; well preserved, of national "
   "importance.",
   "Cofrestrwyd 8 Rhagfyr 1948 yng nghymuned Llandyfrïog: olion mwnt a ffos o’r Oesoedd Canol; tomen gron â llethrau serth "
   "a phen gwastad, tua 33 m ar draws a thua 4 m o uchder; y copa tua 20 m ar draws; y ffos, a’i dwy ran o dair ogleddol yn "
   "wlyb, tua 7 m o led a 2 m o ddyfnder; dim arwydd o feili; mewn cyflwr da, o bwysigrwydd cenedlaethol.", _SAM + "1856")
_s("cb26-gh-nantygaran", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Castell Nant y Garan, Llandyfriog", *_GHB,
   "Also recorded as Nant y Garau, Nant y Carau and Llanfair-Orllwyn; scheduled monument CD052. Coflein: a steep-sided, "
   "flat-topped circular ditched mound some 32–34 m across and 3.6–4.2 m high, with a summit about 17 m across and no sign "
   "of further works. Dyfed Archaeological Trust: a well-preserved motte standing 5 m above the moat, which is 7 m wide and 2 m "
   "deep and partly filled with water; no sign of a bailey, though Helen Burnham (1987) suggested that a kink in the track to "
   "the south may reflect a former boundary. Listed by D. J. C. King, ‘The Castles of Cardiganshire’ (Ceredigion, 1956), no. 18.",
   "Cofnodir hefyd fel Nant y Garau, Nant y Carau a Llanfair Orllwyn; heneb gofrestredig CD052. Coflein: tomen gron â ffos, "
   "llethrau serth a phen gwastad, tua 32–34 m ar draws a 3.6–4.2 m o uchder, â chopa tua 17 m ar draws a dim arwydd o waith "
   "arall. Ymddiriedolaeth Archaeolegol Dyfed: mwnt mewn cyflwr da yn sefyll 5 m uwchben y ffos, sy’n 7 m o led a 2 m o "
   "ddyfnder ac yn rhannol lawn o ddŵr; dim arwydd o feili, er i Helen Burnham (1987) awgrymu y gall tro yn y llwybr i’r de "
   "ddangos hen ffin. Rhestrir gan D. J. C. King, ‘The Castles of Cardiganshire’ (Ceredigion, 1956), rhif 18.", _GH + "144.html")
_s("cb26-lewis-llanfair", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Llanvair-Orllwyn", *_LEWISW,
   "Llanvair-Orllwyn, a parish of 397 people in the Upper division of the hundred of Troedyraur, Cardiganshire, 4 miles east "
   "of Newcastle Emlyn; named from its church of St Mary, ‘and the distinguishing adjunct to its name from its situation in a "
   "richly-wooded district’; the road from Newcastle Emlyn to Lampeter passes through it; nearly all its land enclosed and "
   "well farmed; the views from the higher ground take in the banks of the Teifi.",
   "Llanfair Orllwyn, plwyf o 397 o bobl yn rhan uchaf cantref Troedyraur, Sir Aberteifi, 4 milltir i’r dwyrain o "
   "Gastellnewydd Emlyn; a enwyd o’i eglwys i’r Santes Fair, ‘a’r ychwanegiad at ei enw o’i safle mewn ardal goediog "
   "gyfoethog’; mae’r ffordd o Gastellnewydd Emlyn i Lanbedr yn mynd drwyddo; bron y cyfan o’i dir wedi’i gau a’i ffermio’n "
   "dda; mae’r golygfeydd o’r tir uchel yn cynnwys glannau Teifi.", _BHOW + "pp115-124")
_s("cb26-lewis-llandyfriog", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Llandyvriog", *_LEWISW,
   "Llandyvriog, a parish of 925 people in the hundred of Troedyraur, Cardiganshire, a mile and a half east of Newcastle "
   "Emlyn; named from its church of St Tyfriog, ‘an eminent British saint who lived towards the close of the sixth "
   "century’; on the north bank of the Teifi and on the road from Newcastle Emlyn to Lampeter; the hamlet of Atpar, within "
   "it, forms the part of Newcastle Emlyn that lies in Cardiganshire; 2,615 acres, all enclosed and well farmed, ‘diversified "
   "with well-wooded eminences’; Atpar Hill, ‘an elegant villa’, stands on a rise looking over the town and the banks of the Teifi; the church of St Tyfriog is ‘an ancient edifice’.",
   "Llandyfrïog, plwyf o 925 o bobl yng nghantref Troedyraur, Sir Aberteifi, milltir a hanner i’r dwyrain o Gastellnewydd "
   "Emlyn; a enwyd o’i eglwys i Sant Tyfrïog, ‘sant Brythonig nodedig a fu fyw tua diwedd y chweched ganrif’; ar lan "
   "ogleddol Teifi ac ar y ffordd o Gastellnewydd Emlyn i Lanbedr; mae pentrefan Atpar, sydd o’i fewn, yn ffurfio’r rhan o "
   "Gastellnewydd Emlyn sydd yn Sir Aberteifi; 2,615 erw, i gyd wedi’u cau a’u ffermio’n dda, ‘ag amrywiaeth o fryniau "
   "coediog’; saif Atpar Hill, ‘fila hardd’, ar godiad tir yn edrych dros y dref a glannau Teifi; mae eglwys Sant Tyfrïog yn ‘adeilad hynafol’.", _BHOW + "pp536-559")

# ---------- Castell Pistog ----------
_s("cb26-cadw-pistog", "Cadw scheduled monument CD103", "Heneb gofrestredig Cadw CD103", "Castell Pistog: scheduled monument full report", *_CADW,
   "Scheduled on 19 September 1949 in the community of Llandyfriog: a motte and ditch of the medieval period on the south "
   "slope of a minor stream valley; the motte about 33 m across and about 7 m high, in a well-preserved ditch about 4 m wide, "
   "up to 2 m deep on the south but running out to almost nothing on the steeper slope to the north; the top about 15 m "
   "across and disturbed, with a semicircular piece about 3 m wide and 2 m deep quarried out of the west side; ‘two "
   "outcroppings of worked stone on the northern and southern lip of the motte suggesting a former stone structure’; of "
   "national importance.",
   "Cofrestrwyd 19 Medi 1949 yng nghymuned Llandyfrïog: mwnt a ffos o’r Oesoedd Canol ar lethr deheuol cwm nant fach; y mwnt "
   "tua 33 m ar draws a thua 7 m o uchder, mewn ffos mewn cyflwr da tua 4 m o led, hyd at 2 m o ddyfnder ar y de ond yn "
   "darfod bron yn ddim ar y llethr serthach i’r gogledd; y pen tua 15 m ar draws ac wedi’i aflonyddu, â darn hanner cylch "
   "tua 3 m o led a 2 m o ddyfnder wedi’i gloddio o’r ochr orllewinol; ‘dau frigiad o garreg wedi’i gweithio ar ymyl "
   "ogleddol a deheuol y mwnt sy’n awgrymu adeilad carreg gynt’; o bwysigrwydd cenedlaethol.", _SAM + "1873")
_s("cb26-gh-pistog", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Castell Pistog", *_GHB,
   "Also recorded as Bangor Teifi and Castell Bangor; scheduled monument CD103. Coflein: a steep-sided, rather oval mound "
   "about 34 m north–south by 32 m, ditched except on the north where the ground falls away, with a round summit about 15 m "
   "across, dished up to 1.8 m. D. J. C. King (1956): ‘An agreeable little motte standing on the S. slope of a minor "
   "stream-valley … There is a ditch all round, forming a mere step on the N. side, but elsewhere 6 ft. deep. There is no sign "
   "of a bailey, and I do not believe there ever was one.’ There is a deep hollow in the top, and the north-west side was badly cut, "
   "probably, he thought, by treasure-hunters, fairly recently; the cut showed only earth and a great deal of slaty stone: ‘I doubt if all of this can have been dug out of the rather narrow ditch.’ He adds: ‘It is in no sense backed against any serious obstacle, but the S. is certainly the weakest side.’",
   "Cofnodir hefyd fel Bangor Teifi a Chastell Bangor; heneb gofrestredig CD103. Coflein: tomen hirgron braidd â llethrau "
   "serth, tua 34 m o’r gogledd i’r de wrth 32 m, â ffos ac eithrio ar y gogledd lle mae’r tir yn disgyn, a chopa crwn tua 15 "
   "m ar draws, wedi’i bantio hyd at 1.8 m. D. J. C. King (1956): ‘Mwnt bach dymunol yn sefyll ar lethr deheuol cwm nant fach "
   "… Mae ffos o’i amgylch i gyd, yn ddim ond gris ar yr ochr ogleddol, ond 6 troedfedd o ddyfnder mewn mannau eraill. Nid oes "
   "arwydd o feili, ac ni chredaf fod un erioed.’ Mae pant dwfn ar y pen, a thorrwyd yr ochr ogledd-orllewinol yn ddrwg, gan helwyr "
   "trysor yn ddiweddar yn ôl pob tebyg, yn ei farn ef; ni ddangosodd y toriad ond pridd a llawer o garreg lechog: ‘Amheuaf a ellid bod wedi cloddio hyn i gyd o’r ffos go gul.’ Ychwanega: ‘Nid yw mewn unrhyw ystyr yn pwyso yn erbyn rhwystr difrifol, ond y de yn sicr yw’r ochr wannaf.’", _GH + "146.html")
_s("cb26-lewis-bangor", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Bangor (Cardiganshire)", *_LEWISW,
   "Bangor, a parish of 210 people in the Upper division of the hundred of Troedyraur, Cardiganshire, five and a half miles "
   "east of Newcastle Emlyn, ‘pleasantly situated on the river Teivy, the banks of which, in this part of its course, present "
   "finely varied and beautifully picturesque scenery’; the church, dedicated to St David, ‘a small plain building, "
   "occupying a remarkable situation above a bold reach of the river. Near it is a circular mount surrounded by a moat, "
   "called Castell Pistog, which is said to be the burial-place of the slain in a certain battle supposed to have been "
   "fought here.’ Blaen Dyfryn, the property of John Lloyd Davies, ‘is pleasantly situated here’; a rent-charge of £1 a year, from a bequest by Rees David Morris, was given to the poor at Christmas.",
   "Bangor, plwyf o 210 o bobl yn rhan uchaf cantref Troedyraur, Sir Aberteifi, pum milltir a hanner i’r dwyrain o "
   "Gastellnewydd Emlyn, ‘mewn safle hyfryd ar afon Teifi, y mae ei glannau, yn y rhan hon o’i chwrs, yn dangos golygfeydd "
   "amrywiol a hardd iawn’; yr eglwys, a gysegrwyd i Ddewi Sant, ‘yn adeilad bach plaen, mewn safle nodedig uwchben darn "
   "beiddgar o’r afon. Gerllaw mae twmpath crwn a ffos o’i amgylch, a elwir Castell Pistog, y dywedir mai man claddu’r "
   "lladdedigion mewn rhyw frwydr y tybir iddi gael ei hymladd yma ydyw.’ Saif Blaen Dyfryn, eiddo John Lloyd Davies, ‘mewn safle hyfryd yma’; rhennid rhent-dâl o £1 y flwyddyn, o gymynrodd gan Rees David Morris, i’r tlodion adeg y Nadolig.", _BHOW + "pp52-68")

# ---------- Castell Prysor ----------
_s("cb26-cadw-prysor", "Cadw scheduled monument ME045", "Heneb gofrestredig Cadw ME045", "Castell Prysor: scheduled monument full report", *_CADW,
   "A motte and bailey in the community of Trawsfynydd, with the foundations of rectangular buildings and enclosures to the "
   "north-east and west of the motte; the top of the motte stands some 9 m above the bailey and is 12 m across, badly damaged "
   "by trenches dug across it (the main one 6 m across and nearly 2 m deep); the body of the motte is mainly of stone, and "
   "revetted stonework is still visible on its sides under blackthorn; the bailey makes use of natural outcrops of rock and "
   "is defended on the west by a bank 3 m wide and 0.6 m high; a small rock-cut pool lies in its south-west corner; of "
   "national importance.",
   "Mwnt a beili yng nghymuned Trawsfynydd, â sylfeini adeiladau petryal a llociau i’r gogledd-ddwyrain ac i’r gorllewin o’r "
   "mwnt; saif pen y mwnt tua 9 m uwchben y beili ac mae’n 12 m ar draws, wedi’i ddifrodi’n ddrwg gan ffosydd a gloddiwyd "
   "ar ei draws (y brif un 6 m ar draws a bron 2 m o ddyfnder); carreg yw corff y mwnt gan mwyaf, ac mae gwaith carreg "
   "wynebedig i’w weld o hyd ar ei ochrau dan ddrain duon; mae’r beili’n defnyddio brigiadau craig naturiol ac fe’i "
   "hamddiffynnir ar y gorllewin gan glawdd 3 m o led a 0.6 m o uchder; mae pwll bach wedi’i naddu o’r graig yn ei gornel "
   "dde-orllewinol; o bwysigrwydd cenedlaethol.", _SAM + "3206")
_s("cb26-gh-prysor", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Castell Prysor, Trawsfynydd", *_GHB,
   "Also known as Cwm Prysor; scheduled monument ME045. Coflein (John Wiles, RCAHMW, 2007): a natural rock boss on a spur "
   "above the Prysor valley made into a high, steep-sided mound by a mass of stones set in clay, held by ‘a massive "
   "spiralling wall’, about 40–50 m across and 15–25 m high, with a level summit 8–13 m across; ruins of buildings, "
   "terraces and enclosures to west and east; ‘thought to have been a princely court, or llys’; one of several places in "
   "Merioneth where a court stands by a castle mound, as at Crogen and Rug, and as at Aber, where a 13th-century court was "
   "dug at the foot of a castle mound. Frances Lynch (1995): ‘Edward I wrote a letter from here on 1 July 1284, but it is "
   "obviously an earlier Welsh castle.’ Paul Remfry: it lies high in a steep valley commanding the route from Bala to "
   "Tremadog, and an old print shows it was once a stone tower. Gatehouse’s comment: perhaps a clay-bonded round masonry "
   "tower, probably of the 13th century.",
   "Fe’i gelwir hefyd yn Gwm Prysor; heneb gofrestredig ME045. Coflein (John Wiles, Comisiwn Brenhinol, 2007): crug craig "
   "naturiol ar drwyn uwchben cwm Prysor a wnaed yn domen uchel, serth drwy ychwanegu llwyth o gerrig mewn clai, a ddelir "
   "gan ‘fur troellog anferth’, tua 40–50 m ar draws a 15–25 m o uchder, â chopa gwastad 8–13 m ar draws; olion adeiladau, "
   "terasau a llociau i’r gorllewin a’r dwyrain; ‘credir mai llys tywysogaidd ydoedd’; un o sawl lle ym Meirionnydd lle saif "
   "llys wrth domen castell, fel yng Nghrogen a’r Rug, ac fel yn Abergwyngregyn, lle cloddiwyd llys o’r 13eg ganrif wrth "
   "droed tomen castell. Frances Lynch (1995): ‘Ysgrifennodd Edward I lythyr oddi yma ar 1 Gorffennaf 1284, ond mae’n amlwg "
   "mai castell Cymreig cynharach ydyw.’ Paul Remfry: saif yn uchel mewn cwm serth yn rheoli’r ffordd o’r Bala i Dremadog, "
   "ac mae hen brint yn dangos mai tŵr carreg ydoedd unwaith. Sylw Gatehouse: tŵr carreg crwn wedi’i rwymo â chlai efallai, "
   "o’r 13eg ganrif yn ôl pob tebyg.", _GH + "509.html")
_s("cb26-inv-prysor", "RCAHMW, Merioneth Inventory", "Comisiwn Brenhinol, Rhestr Meirionnydd",
   "Nos. 568 and 572, pp. 179–181: Castell Prysor and Ffordd Elen", *_INV,
   "No. 568: the mound-castle of Cwm Prysor, about 100 yards from the little river Prysor, built of the valley’s stones mixed "
   "with earth and faced ‘with stones of about the size of a man’s head in a manner betokening care and design’; about 25 "
   "feet high and about 40 feet across the top; the top slightly sunken, with a low wall of earth and stone round the edge; "
   "on the north a small court, 50 by 60 feet, raised about 6 feet, and beyond it a rectangular enclosure about 70 by 30 "
   "feet, ‘both of which appear to be coeval with the mound’; visited 2 September 1913. Note: probably the ‘Sinadon’ "
   "(Snowdon) castle of the English records; Gruffudd Hiraethog, about 1560 (Peniarth MS 135), wrongly gave that name to "
   "Castell y Bere; the district of Prysor was part of the Forest of Snowdon, and ‘doubtless the chief forester resided at "
   "the Castle’; probably built by a Welsh ruler, possibly Gruffudd ap Cynan, in reply to William Rufus’s mound at Tomen y "
   "Mur. In 1590 an Exchequer commission marked the bounds of the old holding of Tir Male against the forest of Prysor, "
   "running ‘along y Sarn Brisor over against the castle of Prisor’. No. 572: a road called Ffordd Elen passes the farms of "
   "Dol-belydr, Dol-ddinas and Bryn-celynog and near Castell Prysor, ‘most probably the direct route to that mound-castle’.",
   "Rhif 568: castell tomen Cwm Prysor, tua 100 llath o afon fach Prysor, wedi’i godi o gerrig y cwm yn gymysg â phridd a’i "
   "wynebu ‘â cherrig tua maint pen dyn mewn modd sy’n dangos gofal a chynllun’; tua 25 troedfedd o uchder a thua 40 "
   "troedfedd ar draws y pen; y pen wedi suddo ychydig, â mur isel o bridd a cherrig o amgylch yr ymyl; ar y gogledd cwrt "
   "bach, 50 wrth 60 troedfedd, wedi’i godi tua 6 troedfedd, a thu hwnt iddo gae petryal tua 70 wrth 30 troedfedd, ‘y ddau, "
   "mae’n ymddangos, yn gyfoes â’r domen’; ymwelwyd 2 Medi 1913. Nodyn: ‘Sinadon’ (Snowdon) cofnodion Lloegr yn ôl pob "
   "tebyg; rhoddodd Gruffudd Hiraethog, tua 1560 (Llsgr. Peniarth 135), yr enw hwnnw ar Gastell y Bere ar gam; roedd ardal "
   "Prysor yn rhan o Fforest Eryri, ac ‘yn ddiau trigai’r prif fforestwr yn y castell’; fe’i codwyd, mae’n debyg, gan "
   "reolwr Cymreig, Gruffudd ap Cynan efallai, yn ateb i domen Gwilym Goch yn Nhomen y Mur. Yn 1590 nododd comisiwn o’r "
   "Siecr ffiniau hen ddaliad Tir Male yn erbyn fforest Prysor, yn rhedeg ‘ar hyd y Sarn Brisor gyferbyn â chastell "
   "Prisor’. Rhif 572: mae ffordd a elwir Ffordd Elen yn mynd heibio ffermydd Dôl-belydr, Dôl-ddinas a Bryn-celynog a ger "
   "Castell Prysor, ‘y ffordd uniongyrchol at y castell tomen hwnnw yn ôl pob tebyg’.", _AO + "inventoryofanci06roya")
_s("cb26-inv-lhuyd", "RCAHMW, Merioneth Inventory", "Comisiwn Brenhinol, Rhestr Meirionnydd",
   "P. 140: Edward Lhuyd on Carndochan and Prysor", *_INV,
   "Edward Lhuyd, in Bishop Gibson’s edition of Camden’s Britannia (1695), on Castell Carndochan: ‘It seems probable that "
   "this castle, as also such another (but much less) in Trawsvynydd parish, call’d Castell Prysor, were built by the "
   "Romans, but nothing certain can be affirmed therein.’",
   "Edward Lhuyd, yn argraffiad yr Esgob Gibson o Britannia Camden (1695), am Gastell Carndochan: ‘Mae’n debygol mai’r "
   "Rhufeiniaid a gododd y castell hwn, a’r un tebyg (ond llawer llai) ym mhlwyf Trawsfynydd, a elwir Castell Prysor, ond ni "
   "ellir dweud dim sicr am hynny.’", _AO + "inventoryofanci06roya")
_s("cb26-pennant-prysor", "Pennant, Tours in Wales, ii", "Pennant, Tours in Wales, ii", "Tours in Wales, vol. II, p. 250: Castell Prysor", *_PEN,
   "From Rhiw Goch Pennant went ‘a few miles to Castell Prysor, a very singular little fort, placed in a pass between the "
   "hills, on a natural round rock, appearing, at first sight, like the artificial mounts we had before observed. Around its "
   "summit had been the wall, whose remains are visible in several places; and in one is the appearance of a round tower; "
   "the facings are very regular, but the work is destitute of mortar.’ He took the name to mean a castle made in haste, and "
   "wrote: ‘Around its base are the foundations of several buildings, which were placed there to enjoy its protection.’ "
   "John Rhys’s note: the meaning of the name is ‘harmless, but not likely to be correct; more probably prys has something to "
   "do with woods or thickets’.",
   "O Riw Goch aeth Pennant ‘ychydig filltiroedd i Gastell Prysor, caer fach hynod iawn, mewn bwlch rhwng y bryniau, ar "
   "graig gron naturiol, sy’n edrych ar yr olwg gyntaf fel y tomenni gwneud a welsom o’r blaen. O amgylch ei chopa bu’r mur, "
   "y gwelir ei olion mewn sawl man; ac yn un ohonynt mae golwg tŵr crwn; mae’r wynebau’n rheolaidd iawn, ond nid oes morter "
   "yn y gwaith.’ Credai fod yr enw’n golygu castell a godwyd ar frys, ac ysgrifennodd: ‘O amgylch ei waelod mae sylfeini "
   "sawl adeilad, a godwyd yno i fwynhau ei nawdd.’ Nodyn John Rhys: mae’r esboniad ar yr enw ‘yn ddiniwed, ond nid yw’n "
   "debygol o fod yn gywir; mwy tebygol bod a wnelo prys â choed neu brysgwydd’.", _AO + "toursinwales02penn")
_s("cb26-lloyd-1095", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 405–406: William Rufus at Mur y Castell, 1095", *_LLOYD,
   "In October 1095 William Rufus entered North Wales in great strength, his columns moving along several roads towards "
   "Snowdon while woodcutters cleared the thickets; ‘About 1st November the whole force assembled at Mur y Castell in "
   "northern Ardudwy’; the Cymry had left their homesteads with their cattle and goods for safer quarters in Môn and Eryri, "
   "‘and were now harassing the invaders by a succession of ambushes’; Rufus returned to Chester ‘without having checked in "
   "any degree the violence of the storm’.",
   "Ym mis Hydref 1095 daeth Gwilym Goch i ogledd Cymru yn nerthol, ei golofnau’n symud ar hyd sawl ffordd tua’r Wyddfa tra "
   "cliriai torwyr coed y drysni; ‘Tua 1 Tachwedd ymgasglodd yr holl lu ym Mur y Castell yng ngogledd Ardudwy’; roedd y "
   "Cymry wedi gadael eu cartrefi gyda’u gwartheg a’u heiddo am fannau diogelach ym Môn ac Eryri, ‘ac yn awr yn poeni’r "
   "goresgynwyr â chyfres o gudd-ymosodiadau’; dychwelodd Gwilym Goch i Gaer ‘heb atal dim ar rym y storm’.", _L2)

# ---------- Castell y Blaidd ----------
_s("cb26-cadw-blaidd", "Cadw scheduled monument RD102", "Heneb gofrestredig Cadw RD102", "Castell y Blaidd: scheduled monument full report", *_CADW,
   "An earthwork and stone-built enclosure in the community of Llanbadarn Fynydd, ‘likely to be later prehistoric or "
   "medieval’, at the south-west end of a locally prominent knoll with the ground dropping away to the south; about 45 m "
   "north-west to south-east by about 30 m inside, defended by bank, ditch and counterscarp in a horseshoe; the defences are "
   "missing for about 17 m on the north-west, though air photographs suggest they may once have been there; the bank stands "
   "up to about 4 m above the bottom of the ditch, which is about 1–1.5 m deep; the counterscarp is clearest on the "
   "north-east; of national importance.",
   "Clostir o bridd a cherrig yng nghymuned Llanbadarn Fynydd, ‘o ddiwedd y cyfnod cynhanesyddol neu o’r Oesoedd Canol yn ôl "
   "pob tebyg’, ym mhen de-orllewinol bryncyn amlwg â’r tir yn disgyn i’r de; tua 45 m o’r gogledd-orllewin i’r de-ddwyrain "
   "wrth tua 30 m oddi mewn, wedi’i amddiffyn gan glawdd, ffos a gwrthsgarp ar ffurf pedol; mae’r amddiffynfeydd ar goll am "
   "tua 17 m ar y gogledd-orllewin, er bod awyrluniau’n awgrymu eu bod yno unwaith; saif y clawdd hyd at tua 4 m uwchben "
   "gwaelod y ffos, sydd tua 1–1.5 m o ddyfnder; mae’r gwrthsgarp gliriaf ar y gogledd-ddwyrain; o bwysigrwydd cenedlaethol.",
   _SAM + "1950")
_s("cb26-gh-blaidd", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Castell y Blaidd, Llanbadarn Fynydd", *_GHB,
   "Also called Wolf’s Castle; scheduled monument RD102. Helen Burnham (1995): ‘a strong ringwork, presumably of Norman "
   "date, although no reference to it survives’; it sits ‘unusually high on the hills near a pass leading eastwards where "
   "several tracks still meet’, with wide views except to the east and north-east; the gap on the north-west suggests it was "
   "unfinished or destroyed; the bank stands 3–4 m above the outer ditch; below the path are traces of a settlement with "
   "small enclosures, perhaps a medieval shepherding site, perhaps older. The Clwyd-Powys trust and Coflein record it as an "
   "enclosure 55 m by 35 m, open to the north-west. Comment: Paul Remfry thinks it an early 13th-century castle left "
   "unfinished for the better site at Tinboeth.",
   "Fe’i gelwir hefyd yn Wolf’s Castle; heneb gofrestredig RD102. Helen Burnham (1995): ‘cylchfur cryf, o gyfnod y "
   "Normaniaid yn ôl pob tebyg, er nad oes cyfeiriad ato wedi goroesi’; saif ‘yn anarferol o uchel ar y bryniau ger bwlch tua’r "
   "dwyrain lle mae sawl llwybr yn cwrdd o hyd’, â golygfeydd eang ond tua’r dwyrain a’r gogledd-ddwyrain; mae’r bwlch ar y "
   "gogledd-orllewin yn awgrymu na orffennwyd mohono neu iddo gael ei ddinistrio; saif y clawdd 3–4 m uwchben y ffos allanol; "
   "islaw’r llwybr mae olion anheddiad â llociau bach, safle bugeilio canoloesol efallai, neu hŷn. Mae ymddiriedolaeth "
   "Clwyd-Powys a Coflein yn ei gofnodi’n glostir 55 m wrth 35 m, yn agored i’r gogledd-orllewin. Sylw: tybia Paul Remfry mai "
   "castell o ddechrau’r 13eg ganrif ydyw, a adawyd heb ei orffen am y safle gwell yn Nhinboeth.", _GH + "848.html")
_s("cb26-williams-blaidd", "Williams, History of Radnorshire", "Williams, History of Radnorshire",
   "History of Radnorshire, pp. 186–189: Llanbadarn Fynydd and Castell y Blaidd", *_WIL,
   "‘This mountainous region, forming a chain of natural fortifications, superseded the necessity of constructing for its "
   "defence artificial mounds … There is, however, one large tumulus, bearing at present the denomination of Castell-y-Blaidd, "
   "i.e., the castle of Blaidd, the original proprietor, who was the regulus of this district, subject to his superior lord "
   "or prince’ of Maelienydd; it stands on the left of the road from Llanbadarn Fynydd to Llanfihangel Bugeildy, nearly "
   "equidistant from each; Blaidd was contemporary with Brochwel Ysgythrog, lord of Pengwern, and fought with him after the "
   "destruction of the monastery of Bangor (AD 617, Williams says); Blaidd was ‘the constructor of Castell-y-Blaidd’, and his line ran Rhirid, Madog, Meurig, and Meurig ‘was slain "
   "in battle by Roger Mortimer’, at the battle of Buddugre in 1144, Williams says; Rhirid was first cousin and general to "
   "Madog ap Maredudd, prince of Powys. About a century before Williams wrote, Cymraeg was generally spoken in the parish and "
   "used in the church services; the parish has a sulphur spring, Ffynnon Dafydd y Gof; the church is dedicated to St Padarn.",
   "‘Gwnâi’r ardal fynyddig hon, sy’n gadwyn o amddiffynfeydd naturiol, godi twmpathau gwneud i’w hamddiffyn yn ddiangen … "
   "Mae yno, fodd bynnag, un twmpath mawr, a elwir heddiw yn Gastell y Blaidd, sef castell Blaidd, y perchennog gwreiddiol, a "
   "oedd yn rhaglaw’r ardal hon, dan ei arglwydd neu ei dywysog’ ym Maelienydd; saif ar y chwith i’r ffordd o Lanbadarn "
   "Fynydd i Lanfihangel Bugeildy, bron hanner ffordd rhyngddynt; roedd Blaidd yn gyfoes â Brochwel Ysgythrog, arglwydd "
   "Pengwern, ac ymladdodd gydag ef wedi dinistrio mynachlog Bangor (617 OC, medd Williams); Blaidd oedd ‘adeiladydd Castell y Blaidd’, ac âi ei linach Rhirid, Madog, "
   "Meurig, a ‘lladdwyd Meurig mewn brwydr gan Roger Mortimer’, ym mrwydr Buddugre yn 1144, medd Williams; roedd Rhirid yn "
   "gefnder ac yn gadfridog i Fadog ap Maredudd, tywysog Powys. Tua chanrif cyn i Williams ysgrifennu, siaredid Cymraeg yn "
   "gyffredinol yn y plwyf a’i ddefnyddio yng ngwasanaethau’r eglwys; mae ffynnon sylffwr yn y plwyf, Ffynnon Dafydd y Gof; "
   "cysegrwyd yr eglwys i Sant Padarn.", _AO + "historyradnorsh00willgoog")
_s("cb26-lewis-llanbadarn", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Llanbadarn-Vynydd", *_LEWISW,
   "Llanbadarn-Vynydd, a parish of 610 people in the hundred of Knighton, Radnorshire, 10 miles south of Newtown, on the "
   "banks of the Ithon in a mountainous district; 6,226 acres besides the commons; ‘The mountains, notwithstanding their "
   "appearance of barrenness, afford pasturage to numerous flocks of sheep’; a good inn on the road from Builth to Newtown; "
   "the church of St Padarn has a nave and chancel; a well called Ffynnon Ddewi, ‘David’s well’.",
   "Llanbadarn Fynydd, plwyf o 610 o bobl yng nghantref Trefyclo, Sir Faesyfed, 10 milltir i’r de o’r Drenewydd, ar lannau "
   "Ieithon mewn ardal fynyddig; 6,226 erw heblaw’r tiroedd comin; ‘Er eu golwg ddiffrwyth, mae’r mynyddoedd yn rhoi porfa i "
   "ddiadellau niferus o ddefaid’; tafarn dda ar y ffordd o Lanfair-ym-Muallt i’r Drenewydd; mae gan eglwys Sant Padarn gorff "
   "a changell; ffynnon a elwir Ffynnon Ddewi.", _BHOW + "pp478-493")
_s("cb26-lloyd-maelienydd", "Lloyd, History of Wales, i", "Lloyd, History of Wales, i", "Vol. I, p. 255: the cantref of Maelienydd", *_LLOYD,
   "Maelienydd, ‘extending from the Teme to Radnor Forest and the neighbourhood of Llandrindod’; ‘The Ieithon was its "
   "principal river, winding its way south through miles of gorse-clad moor and upland pasture’; it was divided into three "
   "commotes named from their chief royal residences: Rhiwlallt along the Lug; Buddugre, the northern part, its ‘Hill of "
   "Victory’ on the banks of the Ieithon; and Dinieithon, the southern, whose ‘din’ was no doubt Cefnllys. Note: the name "
   "comes from a personal name, Mailgen; there is no ancient authority for Jonathan Williams’s form ‘Moelynaidd’.",
   "Maelienydd, ‘yn ymestyn o afon Tefeidiad i Fforest Clud a chyffiniau Llandrindod’; ‘Ieithon oedd ei phrif afon, yn "
   "ymdroelli tua’r de drwy filltiroedd o rostir eithinog a phorfa ucheldir’; fe’i rhannwyd yn dri chwmwd a enwyd o’u prif "
   "lysoedd brenhinol: Rhiwlallt ar hyd afon Llugwy; Buddugre, y rhan ogleddol, â’i ‘Bryn Buddugoliaeth’ ar lannau Ieithon; "
   "a Dinieithon, y rhan ddeheuol, a’i ‘din’ yn ddiau yng Nghefnllys. Nodyn: daw’r enw o enw person, Mailgen; nid oes "
   "awdurdod hynafol i ffurf Jonathan Williams, ‘Moelynaidd’.", _L1)


# ======================================================================
LONG["castell-meurig"] = dict(
    en=[
        "Castell Meurig is the castle of Llangadog, in the valley of the Tywi in Carmarthenshire. It stands about a mile south-east of the town, on a natural knoll where the little Sawdde river comes down from the Black Mountain to meet the Tywi.[[cite:cb26-cadw-meurig,cb26-gh-meurig]] Its great mound and its long embanked bailey are still there, and Cadw counts the castle well preserved.[[cite:cb26-cadw-meurig]] For a few short years at the start of the 13th century this was one of the prizes that the sons and grandsons of the Lord Rhys took and held and took again, and the chronicle of the princes names it each time.[[cite:cb26-brut-1203,cb26-brut-1207]]",
        "|| Stands | About a mile south-east of Llangadog, above the Sawdde[[cite:cb26-cadw-meurig,cb26-gh-meurig]]",
        "|| Kind | A castle mound (motte) and bailey[[cite:cb26-cadw-meurig]]",
        "|| Other names | Castell Meiris, Castell Pridd, the castle of Llangadog[[cite:cb26-gh-meurig,cb26-lewis-llangadog]]",
        "|| In the chronicle | 1203, 1207 and 1208 in the Brut’s own years[[cite:cb26-brut-1203,cb26-brut-1207]]",
        "|| Protected | Scheduled monument CM099, since 23 November 1950[[cite:cb26-cadw-meurig]]",
        "## The Mound by the Sawdde",
        "The castle was raised on a knoll that nature had already made strong. Low, damp ground lies round it on every side but the north, and the Sawdde guarded it on the north-west.[[cite:cb26-gh-meurig,cb26-lewis-llangadog]] On the knoll the builders heaped a great mound. Cadw measures it at 10 metres high and 15 metres across the top, in a ditch 2 metres deep.[[cite:cb26-cadw-meurig]] The Royal Commission’s survey, quoted in Coflein, found it rather oval, about 46 metres by 35, rising 9.2 metres to a summit about 24 metres by 14.[[cite:cb26-gh-meurig]]",
        "Below the mound lies the bailey, the yard where the garrison lived and kept its horses. It is long and roughly rectangular, about 170 metres by 100 in Cadw’s measurement, and a single bank runs round it, still 2 metres or more high on the outside. Traces of its ditch can be seen on the west and the east.[[cite:cb26-cadw-meurig]] It is a big enclosure for a castle of earth and timber, big enough to hold a lord’s whole following in time of war.",
        "Samuel Lewis, writing in 1849, described the same place in the words of his day. The castle of Llangadog, he wrote, ‘occupied the area of a large oval intrenchment on the eastern side of the waste of Carreg-Sawdde, called Castell-Meiris; and the keep was built on the summit of a high rock, upon the north side, scarped conically all round, and very deeply moated.’ A marsh and the Meiris brook guarded the south-east side.[[cite:cb26-lewis-llangadog]] Lewis also tells what became of its stones: they were carried off long ago to build the farmhouses of Glan-Sawdde and Caerhên.[[cite:cb26-lewis-llangadog]]",
        "Ella Armitage, who studied the early castles of Britain, wrote about it in 1912. She noted that the mound stands on the banks of the Sawdde near the spot where the Roman road from Brecon is thought to have come down into the Tywi valley.[[cite:cb26-armitage-llangadog]] The castle watched one of the old ways into the heart of Deheubarth.",
        "## Cantref Bychan",
        "Llangadog lay in Cantref Bychan, the Little Cantref, the long strip of land that lined the south bank of the Tywi for thirty miles, from Ystrad Ffin down to near Carmarthen.[[cite:cb26-lloyd-cantrefmawr]] J. E. Lloyd explained that it was little only beside its great neighbour across the river, Cantref Mawr. It was divided into three commotes: Hirfryn in the north, the Middle Commote, Perfedd, which reached up to the Black Mountain, and Is Cennen in the west. In it too was Myddfai, a royal manor and the home of a famous family of physicians.[[cite:cb26-lloyd-cantrefmawr]] Llangadog itself lay in the old hundred of Perfedd, which kept the name of the Middle Commote.[[cite:cb26-lewis-llangadog,cb26-lloyd-cantrefmawr]]",
        "Across the Tywi stood Dinefwr, the chief seat of the kings and princes of Deheubarth, and up the valley stood Llandovery.[[cite:cb26-lloyd-cantrefmawr,cb26-lloyd-1203]] A castle at Llangadog sat between the two. Whoever held it held the crossing of the Tywi and the road over the Black Mountain, and Lewis wrote that in the struggles of the princes of South Wales it was always ‘an object of the greatest importance’.[[cite:cb26-lewis-llangadog]]",
        "## Who Built It",
        "No record names the builder. Lewis said plainly that it was not known by whom or when it was raised.[[cite:cb26-lewis-llangadog]] The Royal Commission once thought it might be the castle of ‘Canterbohen’ on which the English Crown spent £17 5s. in 1160, and Cadw’s report still says it is mentioned in the Pipe Rolls for that year. Later scholars, the Gatehouse record notes, give that payment to Llandovery instead.[[cite:cb26-cadw-meurig,cb26-gh-meurig]] Armitage wrote simply that the castle ‘does not appear till 1203’.[[cite:cb26-armitage-llangadog]] What is certain is that by the start of the 13th century it was in the hands of the princes of Deheubarth, and that they valued it highly.",
        "## The Heirs of the Lord Rhys",
        "The Lord Rhys died in 1197, and his lands passed to his sons. In 1201 Maredudd ap Rhys, lord of Cantref Bychan and its castle of Llandovery, was killed, and that same month his brother Gruffudd died too, leaving two young sons, Rhys and Owain.[[cite:cb26-lloyd-1203]] Their uncle Maelgwn ap Rhys, lord of Ceredigion, now reached for Ystrad Tywi.",
        "In 1203, the Brut says, Gwenwynwyn of Powys and Maelgwn ap Rhys ‘by devices got possession of the castle of Llanymddyvri, and the castle of Llangadog’.[[cite:cb26-brut-1203]] The Dyfed Archaeological Trust, reading a later edition of the chronicle, says the castle was taken ‘by catapults and slings’.[[cite:cb26-gh-meurig]] Lloyd called this the height of Maelgwn’s power: with Gwenwynwyn’s help he held Dinefwr, Llandovery and Llangadog together.[[cite:cb26-lloyd-1203]]",
        "It did not last a year. In 1204 the young Rhys and Owain, sons of Gruffudd, made an agreement with their uncle Rhys Gryg. The Brut says they won Llandovery and Dinefwr ‘manfully’, and Lloyd shows how the land was then shared: the two brothers took Cantref Bychan, with Llangadog, and Rhys Gryg took Cantref Mawr.[[cite:cb26-brut-1203,cb26-lloyd-1203]]",
        "## Taken and Burned",
        "The peace between them was short. Under the year 1207 the Brut records that Rhys Gryg ‘took possession of the castle of Llangadog’, though his nephews had given him the castle of Dinefwr under their agreement.[[cite:cb26-brut-1207]] Under the next year it goes on: ‘Rhys and Owain, sons of Gruffudd, attacked the castle of Llangadog, which they burned, killing some of the garrison, and imprisoning others.’[[cite:cb26-brut-1207]]",
        "Lloyd showed that the Brut runs a year behind in these entries, so these events belong to 1208 and 1209, and Cadw records the castle as destroyed in 1209.[[cite:cb26-lloyd-1208,cb26-cadw-meurig]] Lloyd read the story a little differently: in his telling it was Rhys Gryg who ‘had just destroyed their castle of Llangadock’ when Llywelyn the Great came south in 1208, and the young brothers now had ‘a powerful patron and defender’ in the prince of Gwynedd.[[cite:cb26-lloyd-1208]] Either way, Armitage summed it up: the castle was ‘razed or burnt at least thrice in five years’.[[cite:cb26-armitage-llangadog]]",
        "The great day of the princes in the south came soon after. In 1216, at Aberdyfi, Llywelyn shared out the lands of Deheubarth before an assembly that Lloyd called ‘virtually a Welsh parliament, the first of its kind’. Rhys Gryg received Cantref Mawr and Cantref Bychan, except Hirfryn and Mallaen, which went to Maelgwn.[[cite:cb26-lloyd-1216]] Llangadog was now in the lands of Rhys Gryg and his house of Dinefwr.",
        "## Llangadog After the Castle",
        "The castle does not appear in the chronicle again, and Lewis thought that after the conquest it was simply left to fall into decay.[[cite:cb26-lewis-llangadog]] The town lived on. Lewis tells how, in the last war of Llywelyn ap Gruffudd, Rhys Fychan complained to the archbishop of Canterbury that the English had plundered the church of Llangadog, wounded the priest before the high altar and stabled their horses in the church.[[cite:cb26-lewis-llangadog]] In 1283 Bishop Thomas Beck of St Davids planned to make the church of St Cadog a college of canons, though he died before it was done.[[cite:cb26-lewis-llangadog]]",
        "By Lewis’s day Llangadog was a market town between the Brân and the Sawdde, with a bridge over the Tywi built in 1819 and a road over the Black Mountain to the coal and lime works beyond.[[cite:cb26-lewis-llangadog]] Above it rose the great stone rampart of Garn Goch, far older than any castle.[[cite:cb26-lewis-llangadog]]",
        "## Castell Meurig Today",
        "Castell Meurig is protected by law as a scheduled monument, and Cadw counts it of national importance for what it can still teach about the castles of medieval Wales.[[cite:cb26-cadw-meurig]] It stands on private farmland. The mound is still high and steep, and the long bank of the bailey still runs across the fields above the meeting of the Sawdde and the Tywi. For a few years it was one of the keys of Ystrad Tywi, and the princes of the house of the Lord Rhys fought hard to hold it.",
        "## More to Read",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "-> person-gwenwynwyn.html | Gwenwynwyn of Powys",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "-> place-dinefwr.html | Dinefwr",
        "-> place-llanymddyfri.html | Llandovery",
        "-> event-the-council-at-aberdyfi.html | The council at Aberdyfi, 1216",
    ],
    cy=[
        "Castell Meurig yw castell Llangadog, yn nyffryn Tywi yn Sir Gaerfyrddin. Saif tua milltir i’r de-ddwyrain o’r dref, ar fryncyn naturiol lle daw afon fach Sawdde i lawr o’r Mynydd Du i gwrdd â Thywi.[[cite:cb26-cadw-meurig,cb26-gh-meurig]] Mae ei domen fawr a’i feili hir â chlawdd yno o hyd, ac mae Cadw yn cyfrif y castell mewn cyflwr da.[[cite:cb26-cadw-meurig]] Am ychydig flynyddoedd ar ddechrau’r 13eg ganrif roedd yn un o’r gwobrau a gipiodd ac a ddaliodd ac a gipiodd eto meibion ac wyrion yr Arglwydd Rhys, ac mae cronicl y tywysogion yn ei enwi bob tro.[[cite:cb26-brut-1203,cb26-brut-1207]]",
        "|| Saif | Tua milltir i’r de-ddwyrain o Langadog, uwchlaw Sawdde[[cite:cb26-cadw-meurig,cb26-gh-meurig]]",
        "|| Math | Mwnt a beili[[cite:cb26-cadw-meurig]]",
        "|| Enwau eraill | Castell Meiris, Castell Pridd, castell Llangadog[[cite:cb26-gh-meurig,cb26-lewis-llangadog]]",
        "|| Yn y cronicl | 1203, 1207 ac 1208 ym mlynyddoedd y Brut ei hun[[cite:cb26-brut-1203,cb26-brut-1207]]",
        "|| Gwarchodaeth | Heneb gofrestredig CM099, er 23 Tachwedd 1950[[cite:cb26-cadw-meurig]]",
        "## Y Domen wrth Sawdde",
        "Codwyd y castell ar fryncyn a wnaed yn gadarn gan natur eisoes. Mae tir isel, gwlyb o’i gwmpas ar bob ochr ond y gogledd, ac amddiffynnai Sawdde ef ar y gogledd-orllewin.[[cite:cb26-gh-meurig,cb26-lewis-llangadog]] Ar y bryncyn pentyrrodd yr adeiladwyr domen fawr. Mae Cadw yn ei mesur yn 10 metr o uchder a 15 metr ar draws ei phen, mewn ffos 2 fetr o ddyfnder.[[cite:cb26-cadw-meurig]] Cafodd arolwg y Comisiwn Brenhinol, a ddyfynnir yn Coflein, hi’n hirgron braidd, tua 46 metr wrth 35, yn codi 9.2 metr i gopa tua 24 metr wrth 14.[[cite:cb26-gh-meurig]]",
        "Islaw’r domen mae’r beili, yr iard lle trigai’r gwarchodlu a chadw ei geffylau. Mae’n hir ac yn betryal fras, tua 170 metr wrth 100 ym mesur Cadw, ac mae un clawdd yn rhedeg o’i amgylch, yn dal 2 fetr neu fwy o uchder ar y tu allan. Gellir gweld olion ei ffos ar y gorllewin a’r dwyrain.[[cite:cb26-cadw-meurig]] Mae’n lloc mawr i gastell o bridd a phren, yn ddigon mawr i ddal holl osgordd arglwydd adeg rhyfel.",
        "Disgrifiodd Samuel Lewis, yn ysgrifennu yn 1849, yr un lle yng ngeiriau ei oes. Safai castell Llangadog, meddai, ‘o fewn gwrthglawdd hirgrwn mawr ar ochr ddwyreiniol tir comin Carreg Sawdde, a elwir Castell Meiris; a chodwyd y gorthwr ar ben craig uchel, ar yr ochr ogleddol, wedi’i naddu’n gôn o amgylch, ac â ffos ddofn iawn.’ Gwarchodai cors a nant Meiris yr ochr dde-ddwyreiniol.[[cite:cb26-lewis-llangadog]] Mae Lewis hefyd yn dweud beth a ddaeth o’i gerrig: fe’u cariwyd ymaith ers talwm i godi ffermdai Glan Sawdde a Chaerhên.[[cite:cb26-lewis-llangadog]]",
        "Ysgrifennodd Ella Armitage, a astudiodd gestyll cynnar Prydain, am y lle yn 1912. Nododd fod y domen yn sefyll ar lannau Sawdde ger y man lle tybir i’r ffordd Rufeinig o Aberhonddu ddisgyn i ddyffryn Tywi.[[cite:cb26-armitage-llangadog]] Gwyliai’r castell un o’r hen ffyrdd i galon Deheubarth.",
        "## Y Cantref Bychan",
        "Roedd Llangadog yn y Cantref Bychan, y llain hir o dir a ymestynnai ar hyd glan ddeheuol Tywi am ddeng milltir ar hugain, o Ystrad Ffin hyd at ymyl Caerfyrddin.[[cite:cb26-lloyd-cantrefmawr]] Esboniodd J. E. Lloyd mai bychan ydoedd dim ond o’i gymharu â’i gymydog mawr dros yr afon, y Cantref Mawr. Fe’i rhannwyd yn dri chwmwd: Hirfryn yn y gogledd, y Cwmwd Perfedd, a ymestynnai i fyny i’r Mynydd Du, ac Is Cennen yn y gorllewin. Ynddo hefyd roedd Myddfai, maenor frenhinol a chartref teulu enwog o feddygon.[[cite:cb26-lloyd-cantrefmawr]] Roedd Llangadog ei hun yn hen gantref Perfedd, a gadwai enw’r Cwmwd Perfedd.[[cite:cb26-lewis-llangadog,cb26-lloyd-cantrefmawr]]",
        "Dros Dywi safai Dinefwr, prif sedd brenhinoedd a thywysogion Deheubarth, ac i fyny’r dyffryn safai Llanymddyfri.[[cite:cb26-lloyd-cantrefmawr,cb26-lloyd-1203]] Safai castell yn Llangadog rhwng y ddau. Pwy bynnag a’i daliai a ddaliai’r groesfan dros Dywi a’r ffordd dros y Mynydd Du, ac ysgrifennodd Lewis ei fod bob amser, yn ymrafaelion tywysogion De Cymru, ‘yn wrthrych o’r pwys mwyaf’.[[cite:cb26-lewis-llangadog]]",
        "## Pwy a’i Cododd",
        "Nid oes cofnod yn enwi’r adeiladydd. Dywedodd Lewis yn blaen na wyddys pwy a’i cododd na phryd.[[cite:cb26-lewis-llangadog]] Credai’r Comisiwn Brenhinol unwaith mai castell ‘Canterbohen’ ydoedd, y gwariodd Coron Lloegr £17 5s. arno yn 1160, ac mae adroddiad Cadw yn dal i ddweud y sonnir amdano yng Nghofnodion y Siecr y flwyddyn honno. Mae ysgolheigion diweddarach, medd cofnod Gatehouse, yn rhoi’r taliad hwnnw i Lanymddyfri yn hytrach.[[cite:cb26-cadw-meurig,cb26-gh-meurig]] Ysgrifennodd Armitage yn syml nad yw’r castell ‘yn ymddangos tan 1203’.[[cite:cb26-armitage-llangadog]] Yr hyn sy’n sicr yw ei fod erbyn dechrau’r 13eg ganrif yn nwylo tywysogion Deheubarth, a’u bod yn ei brisio’n fawr.",
        "## Etifeddion yr Arglwydd Rhys",
        "Bu farw’r Arglwydd Rhys yn 1197, ac aeth ei diroedd i’w feibion. Yn 1201 lladdwyd Maredudd ap Rhys, arglwydd y Cantref Bychan a’i gastell yn Llanymddyfri, a’r un mis bu farw ei frawd Gruffudd hefyd, gan adael dau fab ifanc, Rhys ac Owain.[[cite:cb26-lloyd-1203]] Estynnodd eu hewythr Maelgwn ap Rhys, arglwydd Ceredigion, yn awr am Ystrad Tywi.",
        "Yn 1203, medd y Brut, cafodd Gwenwynwyn o Bowys a Maelgwn ap Rhys ‘drwy ddychymygion’ gastell Llanymddyfri a chastell Llangadog.[[cite:cb26-brut-1203]] Dywed Ymddiriedolaeth Archaeolegol Dyfed, gan ddarllen argraffiad diweddarach o’r cronicl, i’r castell gael ei gipio ‘â chatapwltau a ffyn tafl’.[[cite:cb26-gh-meurig]] Galwodd Lloyd hyn yn benllanw grym Maelgwn: gyda help Gwenwynwyn daliai Ddinefwr, Llanymddyfri a Llangadog gyda’i gilydd.[[cite:cb26-lloyd-1203]]",
        "Ni pharhaodd flwyddyn. Yn 1204 gwnaeth Rhys ac Owain ifanc, meibion Gruffudd, gytundeb â’u hewythr Rhys Gryg. Dywed y Brut iddynt ennill Llanymddyfri a Dinefwr ‘yn wrol’, ac mae Lloyd yn dangos sut y rhannwyd y tir wedyn: cymerodd y ddau frawd y Cantref Bychan, gyda Llangadog, a chymerodd Rhys Gryg y Cantref Mawr.[[cite:cb26-brut-1203,cb26-lloyd-1203]]",
        "## Ei Gipio a’i Losgi",
        "Byr fu’r heddwch rhyngddynt. Dan y flwyddyn 1207 mae’r Brut yn cofnodi i Rys Gryg ‘gymryd castell Llangadog’, er bod ei neiaint wedi rhoi castell Dinefwr iddo dan eu cytundeb.[[cite:cb26-brut-1207]] Dan y flwyddyn nesaf mae’n mynd ymlaen: ‘ymosododd Rhys ac Owain, meibion Gruffudd, ar gastell Llangadog, a’i losgi, gan ladd rhai o’r gwarchodlu a charcharu eraill.’[[cite:cb26-brut-1207]]",
        "Dangosodd Lloyd fod y Brut flwyddyn ar ei hôl hi yn y cofnodion hyn, felly perthyn y digwyddiadau hyn i 1208 ac 1209, ac mae Cadw yn cofnodi dinistrio’r castell yn 1209.[[cite:cb26-lloyd-1208,cb26-cadw-meurig]] Darllenodd Lloyd yr hanes ychydig yn wahanol: yn ei fersiwn ef Rhys Gryg ‘a oedd newydd ddinistrio eu castell yn Llangadog’ pan ddaeth Llywelyn Fawr i’r de yn 1208, ac roedd gan y brodyr ifanc yn awr ‘noddwr ac amddiffynnwr nerthol’ yn nhywysog Gwynedd.[[cite:cb26-lloyd-1208]] Y naill ffordd neu’r llall, crynhodd Armitage y cyfan: fe ‘chwalwyd neu losgwyd’ y castell ‘o leiaf dair gwaith mewn pum mlynedd’.[[cite:cb26-armitage-llangadog]]",
        "Daeth dydd mawr y tywysogion yn y de yn fuan wedyn. Yn 1216, yn Aberdyfi, rhannodd Llywelyn diroedd Deheubarth gerbron cynulliad a alwodd Lloyd ‘i bob pwrpas yn senedd Gymreig, y gyntaf o’i bath’. Cafodd Rhys Gryg y Cantref Mawr a’r Cantref Bychan, ac eithrio Hirfryn a Mallaen, a aeth i Faelgwn.[[cite:cb26-lloyd-1216]] Roedd Llangadog yn awr yn nhiroedd Rhys Gryg a’i dŷ yn Ninefwr.",
        "## Llangadog wedi’r Castell",
        "Nid yw’r castell yn ymddangos yn y cronicl eto, a chredai Lewis iddo, wedi’r goncwest, gael ei adael i fynd yn adfail.[[cite:cb26-lewis-llangadog]] Bu’r dref fyw. Mae Lewis yn adrodd sut, yn rhyfel olaf Llywelyn ap Gruffudd, y cwynodd Rhys Fychan wrth archesgob Caergaint fod y Saeson wedi ysbeilio eglwys Llangadog, clwyfo’r offeiriad o flaen yr allor fawr a stablu eu ceffylau yn yr eglwys.[[cite:cb26-lewis-llangadog]] Yn 1283 bwriadai’r Esgob Thomas Beck o Dyddewi wneud eglwys Sant Cadog yn goleg o ganoniaid, er iddo farw cyn ei gwblhau.[[cite:cb26-lewis-llangadog]]",
        "Erbyn dyddiau Lewis roedd Llangadog yn dref farchnad rhwng Brân a Sawdde, â phont dros Dywi a godwyd yn 1819 a ffordd dros y Mynydd Du i’r gweithfeydd glo a chalch y tu hwnt.[[cite:cb26-lewis-llangadog]] Uwch ei phen codai rhagfur carreg mawr Garn Goch, llawer hŷn nag unrhyw gastell.[[cite:cb26-lewis-llangadog]]",
        "## Castell Meurig Heddiw",
        "Gwarchodir Castell Meurig gan y gyfraith yn heneb gofrestredig, ac mae Cadw yn ei gyfrif o bwysigrwydd cenedlaethol am yr hyn y gall ei ddysgu o hyd am gestyll Cymru’r Oesoedd Canol.[[cite:cb26-cadw-meurig]] Saif ar dir fferm preifat. Mae’r domen yn dal yn uchel ac yn serth, ac mae clawdd hir y beili yn dal i redeg ar draws y caeau uwchben cymer Sawdde a Thywi. Am ychydig flynyddoedd roedd yn un o allweddau Ystrad Tywi, ac ymladdodd tywysogion tŷ’r Arglwydd Rhys yn galed i’w ddal.",
        "## Rhagor i’w Ddarllen",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "-> person-gwenwynwyn.html | Gwenwynwyn o Bowys",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> place-dinefwr.html | Dinefwr",
        "-> place-llanymddyfri.html | Llanymddyfri",
        "-> event-the-council-at-aberdyfi.html | Y cyngor yn Aberdyfi, 1216",
    ],
)


# ======================================================================
LONG["castell-pencader"] = dict(
    en=[
        "Castell Pencader is the castle mound of Pencader, in the parish of Llanfihangel-ar-Arth in northern Carmarthenshire. It stands at the tip of a level promontory, with steep slopes and streams below it on the north and the east.[[cite:cb26-cadw-pencader]] It is very probably the castle that Earl Gilbert built in the commote of Mabudryd in 1145, and it may be the castle the chronicle calls Dinweileir.[[cite:cb26-lloyd-1146,cb26-gh-pencader]] Pencader is one of the great names of Welsh history. Here Gruffudd ap Llywelyn won a battle in 1041, here the young sons of Gruffudd ap Rhys won their first castle, and here an old man of the place answered a king of England.[[cite:t3e-lloyd-pencader-1146,cb26-lloyd-1146,bk-gerald-d2]]",
        "|| Stands | At Pencader, in the parish of Llanfihangel-ar-Arth[[cite:cb26-cadw-pencader,cb26-gh-pencader]]",
        "|| Kind | A castle mound (motte) and bailey[[cite:cb26-cadw-pencader]]",
        "|| Commote | Mabudryd, in Cantref Mawr[[cite:cb26-lloyd-cantrefmawr]]",
        "|| Built | Probably by Earl Gilbert, 1145; taken by Cadell, Maredudd and Rhys, 1146[[cite:cb26-lloyd-1146]]",
        "|| Protected | Scheduled monument CM070[[cite:cb26-cadw-pencader]]",
        "## The Mound Above the Streams",
        "The castle makes good use of its ground. The promontory is guarded by nature on two sides, where the land falls steeply to streams, and the builders cut a ditch across it on the south-west and west.[[cite:cb26-cadw-pencader,cb26-gh-pencader]] The mound at its tip is flat-topped, about 40 metres across and 5.5 metres high, with a summit about 24 metres across. A ditch about 13 metres wide divides it from the bailey to the west.[[cite:cb26-cadw-pencader]] The old scheduling report gives the height of the mound above the bottom of that ditch as 25 to 30 feet.[[cite:cb26-gh-pencader]]",
        "The bailey once filled the rest of the promontory, an uneven yard about 72 metres from north to south and 48 metres across.[[cite:cb26-gh-pencader]] Much of it is now covered by a school, and only scarps in the ground mark its edges.[[cite:cb26-cadw-pencader]] Schooling at Pencader is old: Samuel Lewis recorded a British school opened there in 1846.[[cite:cb26-lewis-llanfihangel]] So the children of Pencader learn their lessons in the yard where the garrisons of the 12th century once kept watch.",
        "## Mabudryd and Cantref Mawr",
        "Pencader stands in the hills of Cantref Mawr, the Great Cantref. J. E. Lloyd described it as ‘a broad upland region, bounded by the Tywi, the Teifi and the Gwili’, mostly covered in thick scrub. In the troubled times after the Normans came that cover made Cantref Mawr ‘a stronghold of Welsh independence’.[[cite:cb26-lloyd-cantrefmawr]] Of its seven commotes, two lay along the Teifi: Mabelfyw, which took in Pencarreg, and Mabudryd, which took in Pencader.[[cite:cb26-lloyd-cantrefmawr]]",
        "Pencader also lies close to the place where three of the old lands of the south met: Dyfed, Ceredigion and Ystrad Tywi. That is why so much happened here. In 1041 Gruffudd ap Llywelyn met Hywel ab Edwin of Deheubarth in battle at Pencader and won.[[cite:t3e-lloyd-pencader-1146]] Thomas Morgan, who gathered the meanings of Welsh place names, recorded that some thought the name began as Pencadlys, from ‘cad’, battle, and that near the church was a cairn known as ‘The Castle’.[[cite:b3d-morgan-pencader]]",
        "## Earl Gilbert’s Castle",
        "In 1145 Gilbert de Clare, earl of Pembroke, came to see his lands in the south-west. He rebuilt the castle of Carmarthen, and, hoping to win back Ceredigion for his family, he built a new castle ‘in the commote of Mabudryd, at Pencader or in its neighbourhood’.[[cite:cb26-lloyd-1146]] The mound on the promontory is the site that has been suggested for it.[[cite:cb26-gh-pencader]]",
        "The castle was soon answered. The sons of Gruffudd ap Rhys were growing up in the uplands of Cantref Mawr. In 1146, when Maredudd was about sixteen, he and his younger brother Rhys, the future Lord Rhys, rode out with their elder brother Cadell at the head of the armies of Deheubarth.[[cite:cb26-lloyd-1146]] They attacked the new castle of Mabudryd, ‘took it by storm and slew the garrison’.[[cite:cb26-lloyd-1146]] The Brut says that in that year ‘Cadell, son of Gruffudd, reduced the castle of Dinweileir, which had been erected by earl Gilbert’, and Lloyd took the two to be the same castle.[[cite:cb26-brut-1145,cb26-lloyd-1146]]",
        "It was the start of a great run of victories. With Hywel ab Owain of Gwynedd, Cadell took the castle of Carmarthen ‘in a severe struggle’, and then Llansteffan.[[cite:cb26-brut-1145,cb26-lloyd-1146]] When a far larger army of Normans and Flemings came to win Carmarthen back, the young Maredudd held it, and Lloyd tells how he ‘flung down into the fosse the scaling ladders’ that the enemy set against the walls.[[cite:cb26-lloyd-1146]]",
        "## Dinweiler",
        "Dinweileir appears again in the Brut. In 1150 the two brothers, Maredudd and Rhys, ‘repaired the castle of Dinweileir’, the same year that they burned the castle of Aberllychwr in Gower.[[cite:cb26-brut-1150]] The castle they had taken from Earl Gilbert was now their own.",
        "In 1159 it served Rhys well. That year he rose again, attacked the castles of Dyfed and besieged Carmarthen, until a relieving army came under Earl Reginald of Cornwall. Rhys drew back ‘to the wilds of Cantref Mawr’ and entrenched himself ‘in his castle of Dinweiler’.[[cite:cb26-lloyd-1159]] Five earls, of Cornwall, Gloucester, Hertford, Pembroke and Salisbury, marched together ‘to hunt Rhys out of his lair’. They found him ‘too strongly posted to venture upon an assault against him, and parted company without having effected anything’.[[cite:cb26-lloyd-1159]] Lloyd called it ‘a notable fiasco, which only served to bring out the high courage of the prince and the defensive strength of his position’.[[cite:cb26-lloyd-1159]]",
        "No record says exactly where Dinweiler stood, and Lloyd made his identification ‘in the absence of any other indication’.[[cite:cb26-lloyd-1146]] But if the castle of Mabudryd and Dinweiler were one, as he thought, then the mound at Pencader is the place where Rhys stood off five earls of England.",
        "## The King at Pencader",
        "In 1163 King Henry II came into south Wales with an army. He passed through Carmarthen, crossed the defiles of the Gwili, and found Rhys at Pencader, ‘on the confines of Ceredigion’.[[cite:t3e-lloyd-pencader-1163]] The Brut says only that the king ‘came to Pencader; and after Rhys had delivered hostages to him, he returned to England’.[[cite:cb26-brut-1162]] Lewis wrote that Rhys met the king here and made his submission.[[cite:cb26-lewis-llanfihangel]]",
        "It is Gerald of Wales who made Pencader famous. At the very end of his Description of Wales he tells how the king, on this expedition, asked an old Welshman of Pencader what he thought of the royal army and whether his people could hold out. The old man answered: ‘This nation, O king, may now, as in former times, be harassed, and in a great measure weakened and destroyed by your and other powers, and it will often prevail by its laudable exertions; but it can never be totally subdued through the wrath of man, unless the wrath of God shall concur. Nor do I think, that any other nation than this of Wales, or any other language, whatever may hereafter come to pass, shall, in the day of severe examination before the Supreme Judge, answer for this corner of the earth.’[[cite:bk-gerald-d2]]",
        "Lloyd thought Henry may have taken those words to heart. In the years that followed, England gave up its attempts on Rhys and was content to see him grow strong and rich.[[cite:t3e-lloyd-pencader-1163]]",
        "## Llywelyn at Mabudryd",
        "Mabudryd saw one more prince in arms. In 1223 William Marshal, earl of Pembroke, came from Ireland and took Cardigan and Carmarthen. Llywelyn the Great sent his son Gruffudd and Rhys Gryg with an army to Carnwyllion to stop him, ‘And Llywelyn himself, with all his power, proceeded to Mabudrud; and there he waited for tidings from his men, and as to the advance of the earl.’[[cite:cb26-brut-1223]] The Brut does not name the place where he camped, but the prince of Gwynedd chose the old commote of Pencader as his base in the south.",
        "## Pencader Today",
        "Castell Pencader is protected by law as a scheduled monument, and Cadw counts it well preserved and of national importance.[[cite:cb26-cadw-pencader]] The church of the parish, St Michael’s, stands on a rise above the south bank of the Teifi, and in its churchyard Lewis saw an old stone inscribed ‘Hic Jacet Ulcacinus Filius Senomacili’.[[cite:cb26-lewis-llanfihangel]] The mound itself is a quiet place now, beside the former village school. Yet the words spoken at Pencader are still quoted wherever the story of Wales is told, and the castle above the two streams is part of that story.",
        "## More to Read",
        "-> town-pencader.html | Pencader village",
        "-> battle-pencader.html | The battle of Pencader, 1041",
        "-> battle-dinweiler-and-carmarthen-won-back.html | Dinweiler and Carmarthen won back",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "-> place-castell-nonni.html | Castell Nonni, up the Teifi",
    ],
    cy=[
        "Castell Pencader yw tomen gastell Pencader, ym mhlwyf Llanfihangel-ar-arth yng ngogledd Sir Gaerfyrddin. Saif ar flaen pentir gwastad, â llethrau serth a nentydd islaw iddo ar y gogledd a’r dwyrain.[[cite:cb26-cadw-pencader]] Mae’n debygol iawn mai hwn yw’r castell a gododd yr Iarll Gilbert yng nghwmwd Mabudryd yn 1145, a gall mai hwn yw’r castell a eilw’r cronicl yn Ddinweileir.[[cite:cb26-lloyd-1146,cb26-gh-pencader]] Mae Pencader yn un o enwau mawr hanes Cymru. Yma enillodd Gruffudd ap Llywelyn frwydr yn 1041, yma enillodd meibion ifanc Gruffudd ap Rhys eu castell cyntaf, ac yma atebodd hen ŵr o’r fro frenin Lloegr.[[cite:t3e-lloyd-pencader-1146,cb26-lloyd-1146,bk-gerald-d2]]",
        "|| Saif | Ym Mhencader, ym mhlwyf Llanfihangel-ar-arth[[cite:cb26-cadw-pencader,cb26-gh-pencader]]",
        "|| Math | Mwnt a beili[[cite:cb26-cadw-pencader]]",
        "|| Cwmwd | Mabudryd, yn y Cantref Mawr[[cite:cb26-lloyd-cantrefmawr]]",
        "|| Codwyd | Gan yr Iarll Gilbert yn ôl pob tebyg, 1145; cipiwyd gan Gadell, Maredudd a Rhys, 1146[[cite:cb26-lloyd-1146]]",
        "|| Gwarchodaeth | Heneb gofrestredig CM070[[cite:cb26-cadw-pencader]]",
        "## Y Domen uwchben y Nentydd",
        "Mae’r castell yn gwneud defnydd da o’i dir. Gwarchodir y pentir gan natur ar ddwy ochr, lle mae’r tir yn disgyn yn serth i nentydd, a thorrodd yr adeiladwyr ffos ar ei draws ar y de-orllewin a’r gorllewin.[[cite:cb26-cadw-pencader,cb26-gh-pencader]] Mae’r domen ar ei flaen â phen gwastad, tua 40 metr ar draws a 5.5 metr o uchder, â chopa tua 24 metr ar draws. Mae ffos tua 13 metr o led yn ei gwahanu oddi wrth y beili i’r gorllewin.[[cite:cb26-cadw-pencader]] Rhydd yr hen adroddiad cofrestru uchder y domen uwchben gwaelod y ffos honno yn 25 i 30 troedfedd.[[cite:cb26-gh-pencader]]",
        "Llenwai’r beili weddill y pentir gynt, iard anwastad tua 72 metr o’r gogledd i’r de a 48 metr ar draws.[[cite:cb26-gh-pencader]] Mae ysgol dros lawer ohono heddiw, a dim ond sgarpiau yn y ddaear sy’n nodi ei ymylon.[[cite:cb26-cadw-pencader]] Mae addysg ym Mhencader yn hen: cofnododd Samuel Lewis Ysgol Frutanaidd a agorwyd yno yn 1846.[[cite:cb26-lewis-llanfihangel]] Felly mae plant Pencader yn dysgu eu gwersi yn yr iard lle cadwai gwarchodluoedd y 12fed ganrif wyliadwriaeth gynt.",
        "## Mabudryd a’r Cantref Mawr",
        "Saif Pencader ym mryniau’r Cantref Mawr. Disgrifiodd J. E. Lloyd ef fel ‘ardal ucheldirol eang, a’i ffiniau’n Dywi, Teifi a Gwili’, dan brysgwydd trwchus gan mwyaf. Yn y blynyddoedd cythryblus wedi dyfod y Normaniaid gwnaeth y gorchudd hwnnw’r Cantref Mawr yn ‘gadarnle annibyniaeth Gymreig’.[[cite:cb26-lloyd-cantrefmawr]] O’i saith cwmwd, gorweddai dau ar hyd Teifi: Mabelfyw, a gynhwysai Bencarreg, a Mabudryd, a gynhwysai Bencader.[[cite:cb26-lloyd-cantrefmawr]]",
        "Mae Pencader hefyd yn agos i’r man lle cyfarfyddai tair o hen wledydd y de: Dyfed, Ceredigion ac Ystrad Tywi. Dyna pam y digwyddodd cymaint yma. Yn 1041 cyfarfu Gruffudd ap Llywelyn â Hywel ab Edwin o Ddeheubarth mewn brwydr ym Mhencader ac ennill.[[cite:t3e-lloyd-pencader-1146]] Cofnododd Thomas Morgan, a gasglodd ystyron enwau lleoedd Cymru, i rai dybio mai Pencadlys oedd yr enw ar y dechrau, o ‘cad’, brwydr, a bod carnedd ger yr eglwys a elwid ‘The Castle’.[[cite:b3d-morgan-pencader]]",
        "## Castell yr Iarll Gilbert",
        "Yn 1145 daeth Gilbert de Clare, iarll Penfro, i weld ei diroedd yn y de-orllewin. Ailgododd gastell Caerfyrddin, a chan obeithio ennill Ceredigion yn ôl i’w deulu, cododd gastell newydd ‘yng nghwmwd Mabudryd, ym Mhencader neu’n agos ato’.[[cite:cb26-lloyd-1146]] Y domen ar y pentir yw’r safle a awgrymwyd ar ei gyfer.[[cite:cb26-gh-pencader]]",
        "Cafodd y castell ateb yn fuan. Roedd meibion Gruffudd ap Rhys yn tyfu i fyny yn ucheldir y Cantref Mawr. Yn 1146, pan oedd Maredudd tua un ar bymtheg oed, marchogodd ef a’i frawd iau Rhys, yr Arglwydd Rhys wedyn, gyda’u brawd hŷn Cadell ar ben byddinoedd Deheubarth.[[cite:cb26-lloyd-1146]] Ymosodasant ar gastell newydd Mabudryd, ‘a’i gymryd drwy ruthr a lladd y gwarchodlu’.[[cite:cb26-lloyd-1146]] Dywed y Brut i Gadell ap Gruffudd y flwyddyn honno ‘oresgyn castell Dinweileir, yr hwn a wnaethoedd Gilbert iarll’, a thybiodd Lloyd mai’r un castell oedd y ddau.[[cite:cb26-brut-1145,cb26-lloyd-1146]]",
        "Dechrau cyfres fawr o fuddugoliaethau oedd hyn. Gyda Hywel ab Owain o Wynedd, cipiodd Cadell gastell Caerfyrddin ‘drwy gadarn ymryson’, ac yna Llansteffan.[[cite:cb26-brut-1145,cb26-lloyd-1146]] Pan ddaeth byddin lawer mwy o Normaniaid a Fflemiaid i ennill Caerfyrddin yn ôl, daliodd Maredudd ifanc hi, ac mae Lloyd yn adrodd sut y ‘taflodd i lawr i’r ffos yr ysgolion dringo’ a osododd y gelyn yn erbyn y muriau.[[cite:cb26-lloyd-1146]]",
        "## Dinweiler",
        "Mae Dinweileir yn ymddangos eto yn y Brut. Yn 1150 ‘atgyweiriodd’ y ddau frawd, Maredudd a Rhys, ‘gastell Dinweileir’, yr un flwyddyn ag y llosgasant gastell Aberllychwr yng Ngŵyr.[[cite:cb26-brut-1150]] Roedd y castell a gymerasant oddi ar yr Iarll Gilbert yn eiddo iddynt hwy yn awr.",
        "Yn 1159 bu o les mawr i Rys. Y flwyddyn honno cododd eto, ymosod ar gestyll Dyfed a gwarchae ar Gaerfyrddin, nes i fyddin achub ddod dan yr Iarll Reginald o Gernyw. Ciliodd Rhys ‘i anialdir y Cantref Mawr’ a’i gadarnhau ei hun ‘yn ei gastell yn Ninweiler’.[[cite:cb26-lloyd-1159]] Gorymdeithiodd pum iarll, o Gernyw, Caerloyw, Hertford, Penfro a Salisbury, gyda’i gilydd ‘i hela Rhys o’i ffau’. Cawsant ef ‘yn rhy gadarn ei safle iddynt fentro ymosod arno, a gwahanasant heb gyflawni dim’.[[cite:cb26-lloyd-1159]] Galwodd Lloyd hyn yn ‘fethiant nodedig, na wnaeth ddim ond dangos dewrder mawr y tywysog a chryfder amddiffynnol ei safle’.[[cite:cb26-lloyd-1159]]",
        "Nid oes cofnod yn dweud yn union ble safai Dinweiler, a gwnaeth Lloyd ei uniaethiad ‘yn niffyg unrhyw arwydd arall’.[[cite:cb26-lloyd-1146]] Ond os castell Mabudryd a Dinweiler oedd yr un, fel y tybiai ef, yna’r domen ym Mhencader yw’r lle y safodd Rhys yn erbyn pum iarll o Loegr.",
        "## Y Brenin ym Mhencader",
        "Yn 1163 daeth y Brenin Harri II i Dde Cymru gyda byddin. Aeth drwy Gaerfyrddin, croesi culffyrdd Gwili, a chael Rhys ym Mhencader, ‘ar gyffiniau Ceredigion’.[[cite:t3e-lloyd-pencader-1163]] Dywed y Brut yn unig i’r brenin ‘ddod hyd ym Mhencader; ac wedi i Rys roi gwystlon iddo, dychwelodd i Loegr’.[[cite:cb26-brut-1162]] Ysgrifennodd Lewis i Rys gyfarfod â’r brenin yma a gwneud ei ymostyngiad.[[cite:cb26-lewis-llanfihangel]]",
        "Gerallt Gymro a wnaeth Bencader yn enwog. Ar ddiwedd ei Ddisgrifiad o Gymru mae’n adrodd sut y gofynnodd y brenin, ar y daith hon, i hen Gymro o Bencader beth a feddyliai am y fyddin frenhinol ac a allai ei bobl ddal allan. Atebodd yr hen ŵr: ‘Gellir yn awr, O frenin, fel gynt, flino’r genedl hon, a’i gwanhau a’i dinistrio i raddau helaeth gennych chi a nerthoedd eraill, a bydd yn aml yn trechu drwy ei hymdrechion clodwiw; ond ni chaiff byth ei llwyr orchfygu drwy ddigofaint dyn, oni bai fod digofaint Duw yn cytuno. Ac ni chredaf y bydd unrhyw genedl arall na hon o Gymru, nac unrhyw iaith arall, beth bynnag a ddigwydd wedi hyn, yn ateb dros y gornel hon o’r ddaear yn nydd y prawf mawr gerbron y Barnwr Goruchaf.’[[cite:bk-gerald-d2]]",
        "Credai Lloyd y gallai Harri fod wedi cymryd y geiriau hynny at ei galon. Yn y blynyddoedd wedyn, rhoddodd Lloegr y gorau i’w hymgeisiau yn erbyn Rhys a bodloni ar ei weld yn tyfu’n gryf ac yn gyfoethog.[[cite:t3e-lloyd-pencader-1163]]",
        "## Llywelyn ym Mabudryd",
        "Gwelodd Mabudryd un tywysog arall dan arfau. Yn 1223 daeth Wiliam Marsial, iarll Penfro, o Iwerddon a chymryd Aberteifi a Chaerfyrddin. Anfonodd Llywelyn Fawr ei fab Gruffudd a Rhys Gryg gyda byddin i Garnwyllion i’w atal, ‘A Llywelyn ei hun, â’i holl allu, a aeth i Fabudryd; ac yno y disgwyliodd am chwedlau gan ei wŷr, ac am ddyfodiad yr iarll.’[[cite:cb26-brut-1223]] Nid yw’r Brut yn enwi’r man lle gwersyllodd, ond dewisodd tywysog Gwynedd hen gwmwd Pencader yn ganolfan iddo yn y de.",
        "## Pencader Heddiw",
        "Gwarchodir Castell Pencader gan y gyfraith yn heneb gofrestredig, ac mae Cadw yn ei gyfrif mewn cyflwr da ac o bwysigrwydd cenedlaethol.[[cite:cb26-cadw-pencader]] Saif eglwys y plwyf, eglwys Sant Mihangel, ar godiad tir uwchben glan ddeheuol Teifi, ac yn ei mynwent gwelodd Lewis hen garreg yn dwyn y geiriau ‘Hic Jacet Ulcacinus Filius Senomacili’.[[cite:cb26-lewis-llanfihangel]] Lle tawel yw’r domen ei hun bellach, wrth ymyl hen ysgol y pentref. Eto dyfynnir y geiriau a lefarwyd ym Mhencader o hyd lle bynnag yr adroddir hanes Cymru, ac mae’r castell uwchben y ddwy nant yn rhan o’r hanes hwnnw.",
        "## Rhagor i’w Ddarllen",
        "-> town-pencader.html | Pentref Pencader",
        "-> battle-pencader.html | Brwydr Pencader, 1041",
        "-> battle-dinweiler-and-carmarthen-won-back.html | Ennill Dinweiler a Chaerfyrddin yn ôl",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> place-castell-nonni.html | Castell Nonni, i fyny Teifi",
    ],
)


# ======================================================================
LONG["castell-nonni"] = dict(
    en=[
        "Castell Nonni is a small castle mound in the parish of Llanllwni, in the valley of the Teifi in northern Carmarthenshire. It stands on the tip of a gentle spur, on slopes that look out to the north-west across the river towards Ceredigion.[[cite:cb26-gh-nonni,cb26-lewis-llanllwni]] No chronicle names it and no record tells who raised it. Yet its name ties it to one of the oldest stories of the parish, a field and a well named after nuns, and its place on the Teifi sets it in the heart of the lands that the princes of Deheubarth held so long against the Normans.[[cite:cb26-lewis-llanllwni,cb26-lloyd-cantrefmawr]]",
        "|| Stands | On the farm of Maes Nonni, in the parish of Llanllwni[[cite:cb26-lewis-llanllwni,cb26-cadw-nonni]]",
        "|| Kind | A castle mound (motte), perhaps with a small bailey[[cite:cb26-cadw-nonni]]",
        "|| Size | About 28 metres across and up to 5 metres high[[cite:cb26-cadw-nonni,cb26-gh-nonni]]",
        "|| Cantref | Cantref Mawr, on the Teifi[[cite:cb26-lloyd-cantrefmawr]]",
        "|| Protected | Scheduled monument CM102, since 4 July 1951[[cite:cb26-cadw-nonni]]",
        "## The Mound",
        "The castle is a round, steep-sided mound. Cadw measures it at about 28 metres across, about 5 metres high and 12 metres across the top.[[cite:cb26-cadw-nonni]] The Royal Commission’s survey, quoted in Coflein, found it rising between 3.4 and 4 metres to a level summit some 16 metres across.[[cite:cb26-gh-nonni]] The mound stands on sloping ground, so its height depends on the side it is measured from.",
        "A ditch once ran round it. Part of it can still be seen on the south-east and east, though it is now only about half a metre deep.[[cite:cb26-cadw-nonni,cb26-gh-nonni]] To the east a low rise in the ground may mark the bank of a small bailey, the yard where the men of the castle lived and kept their beasts.[[cite:cb26-cadw-nonni]] Trees have been planted on the top, and the Dyfed Archaeological Trust notes that they help to protect the mound from wearing away.[[cite:cb26-gh-nonni]]",
        "A castle like this was built quickly, of earth heaped up from its own ditch, with a timber tower on the top and a palisade round the edge. Cadw describes how such mottes might be ‘further strengthened with palisades, revetments, and/or a tower on top’.[[cite:cb26-cadw-nonni]] The timber has long gone, but the earth remains.",
        "## Maes Nonni and Ffynnon Nonni",
        "The castle takes its name from the farm on which it stands. Samuel Lewis, writing in 1849, recorded it: ‘On a farm called Maes Nonny, or the “nuns’ field,” in the parish, it is said there was anciently a nunnery, but nothing is known of its foundation or its history. A tumulus, designated Y Castell, still remains on this farm; and near it is a spring, termed Fynnon Nonny, or the “nuns’ well.”’[[cite:cb26-lewis-llanllwni]]",
        "So the people of the parish kept three names together: the field, the well and the castle. Lewis called the mound simply ‘Y Castell’, the castle, the name it bore in the parish.[[cite:cb26-lewis-llanllwni]] Lewis also heard of a second holy place near the parish church, the ruins of a priory that local people called ‘Hên Briordŷ’, the old priory, said to have been a cell of the great abbey of Strata Florida.[[cite:cb26-lewis-llanllwni]]",
        "The church itself is dedicated to St Llonio, whom Lewis called ‘one of the congregation of St. Illtyd, an eminent preacher of Christianity, who flourished in the fifth century’.[[cite:cb26-lewis-llanllwni]] It is ‘romantically situated on a rocky eminence’, Lewis wrote, ‘commanding a fine view, and overlooking the river Teivy, which flows at its base’.[[cite:cb26-lewis-llanllwni]]",
        "## A Parish on the Teifi",
        "Llanllwni lies on the south bank of the Teifi, and the river divides it from Cardiganshire. In Lewis’s day it was a parish of 908 people and 6,624 acres, 1,700 of them common land, on the road from Carmarthen to Lampeter.[[cite:cb26-lewis-llanllwni]] The land was well farmed and the views, he wrote, extended ‘over a country abounding with picturesque beauty’.[[cite:cb26-lewis-llanllwni]]",
        "In the Middle Ages that river was a frontier. North of it lay Ceredigion, and J. E. Lloyd wrote that its two commotes along the Teifi, Iscoed and Gwinionydd, ‘with their southward-sloping valleys and their meadows fringing the Teifi, were the two most desirable commotes of the land of Ceredig’.[[cite:cb26-lloyd-ceredigion]] A castle on the south bank, looking north-west across the water, watched the crossing between the two lands.",
        "## Cantref Mawr",
        "South of the river lay Cantref Mawr, the Great Cantref. Lloyd described it as ‘a broad upland region, bounded by the Tywi, the Teifi and the Gwili’, covered in thick scrub, ‘a stronghold of Welsh independence’ in the troubled years after the Normans came.[[cite:cb26-lloyd-cantrefmawr]] Of its seven commotes, two lay along the Teifi: Mabelfyw, which took in Pencarreg, and Mabudryd, which took in Pencader.[[cite:cb26-lloyd-cantrefmawr]] Llanllwni lies on the banks of the Teifi, a few miles north-east of Pencader, which stands inland in a tributary valley.",
        "Lloyd wrote that in the reign of Henry I Cantref Mawr ‘enjoyed during this period a greater amount of freedom than any other portion of South Wales’, and that its ‘wooded glens and solitary moorlands’ gave room for a life lived in the Welsh way.[[cite:lf-lloyd-caeo]] In its heart, in the commote of Caeo, Gruffudd ap Rhys made his home with his wife Gwenllian, daughter of Gruffudd ap Cynan, and there their sons were born, among them Rhys, ‘who lived long and gloriously’: the Lord Rhys.[[cite:lf-lloyd-caeo]]",
        "## The Struggle for the Teifi",
        "The castles of the Teifi valley were raised in the struggle for these lands. In 1145 Earl Gilbert of Pembroke, hoping to win back Ceredigion, built a castle in Mabudryd, at Pencader or near it. In 1146 Cadell and his young brothers Maredudd and Rhys took it by storm.[[cite:cb26-lloyd-1146]] No record says whether Castell Nonni was raised in those same years, or by whom. It may have been the work of a Norman lord pushing up the river, or of a Welsh lord holding the crossing for the princes. Its builders left no name.",
        "What is certain is that the princes won the valley. In 1159, when five earls of England marched into Cantref Mawr to hunt Rhys out, they found him ‘too strongly posted to venture upon an assault against him’ and went home with nothing done.[[cite:cb26-lloyd-1159]] In 1165 Rhys took Cardigan and then Cilgerran, and Lloyd wrote that ‘his territory now embraced Ceredigion, Ystrad Tywi and a large part of Dyfed’.[[cite:cb26-lloyd-1165]] Both banks of the Teifi at Llanllwni were now in the land of the Lord Rhys, and the old frontier ran through the middle of his realm.",
        "Across the parish boundary, on the banks of the Teifi near Llanllwni, Lewis noted another earthwork, ‘a lofty embankment, the history of which is unknown’.[[cite:cb26-lewis-llanfihangel]] The valley was full of such works, and most of them are known only from the ground.",
        "The river kept its place as a boundary. In 1216, at Aberdyfi, Llywelyn the Great shared out the lands of Deheubarth. Rhys Gryg received Cantref Mawr, with the land on which Castell Nonni stands. Across the Teifi, the two commotes of Gwinionydd and Mabwnion went to his brother Maelgwn.[[cite:cb26-lloyd-1216]] The Teifi at Llanllwni now ran between the lands of two sons of the Lord Rhys.",
        "## Castell Nonni Today",
        "Castell Nonni is protected by law as a scheduled monument, and Cadw counts it well preserved and of national importance, because it ‘may be expected to contain archaeological information relating to chronology, building techniques and functional detail’.[[cite:cb26-cadw-nonni]] It stands on private farmland. The mound is still round and steep under its trees, with the ghost of its ditch on the eastern side.[[cite:cb26-gh-nonni]] Below it the Teifi runs on between Carmarthenshire and Ceredigion, as it did when the princes of Deheubarth rode this way, and the names of the field and the well still keep the memory of the nuns.",
        "## More to Read",
        "-> place-castell-pencader.html | Castell Pencader",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "-> event-the-council-at-aberdyfi.html | The council at Aberdyfi, 1216",
        "-> place-dinefwr.html | Dinefwr",
    ],
    cy=[
        "Tomen gastell fach ym mhlwyf Llanllwni, yn nyffryn Teifi yng ngogledd Sir Gaerfyrddin, yw Castell Nonni. Saif ar flaen trwyn tyner, ar lethrau sy’n edrych allan tua’r gogledd-orllewin dros yr afon tua Cheredigion.[[cite:cb26-gh-nonni,cb26-lewis-llanllwni]] Nid oes cronicl yn ei enwi na chofnod yn dweud pwy a’i cododd. Eto mae ei enw yn ei glymu wrth un o hen hanesion y plwyf, cae a ffynnon a enwyd ar ôl lleianod, ac mae ei le ar Deifi yn ei osod yng nghalon y tiroedd a ddaliodd tywysogion Deheubarth mor hir yn erbyn y Normaniaid.[[cite:cb26-lewis-llanllwni,cb26-lloyd-cantrefmawr]]",
        "|| Saif | Ar fferm Maes Nonni, ym mhlwyf Llanllwni[[cite:cb26-lewis-llanllwni,cb26-cadw-nonni]]",
        "|| Math | Mwnt, efallai â beili bach[[cite:cb26-cadw-nonni]]",
        "|| Maint | Tua 28 metr ar draws a hyd at 5 metr o uchder[[cite:cb26-cadw-nonni,cb26-gh-nonni]]",
        "|| Cantref | Y Cantref Mawr, ar Deifi[[cite:cb26-lloyd-cantrefmawr]]",
        "|| Gwarchodaeth | Heneb gofrestredig CM102, er 4 Gorffennaf 1951[[cite:cb26-cadw-nonni]]",
        "## Y Domen",
        "Tomen gron â llethrau serth yw’r castell. Mae Cadw yn ei mesur yn tua 28 metr ar draws, tua 5 metr o uchder a 12 metr ar draws ei phen.[[cite:cb26-cadw-nonni]] Cafodd arolwg y Comisiwn Brenhinol, a ddyfynnir yn Coflein, hi’n codi rhwng 3.4 a 4 metr i gopa gwastad tua 16 metr ar draws.[[cite:cb26-gh-nonni]] Saif y domen ar dir sy’n goleddu, felly mae ei huchder yn dibynnu o ba ochr y’i mesurir.",
        "Rhedai ffos o’i chwmpas unwaith. Gellir gweld rhan ohoni o hyd ar y de-ddwyrain a’r dwyrain, er mai dim ond tua hanner metr o ddyfnder ydyw bellach.[[cite:cb26-cadw-nonni,cb26-gh-nonni]] I’r dwyrain gall codiad isel yn y tir nodi clawdd beili bach, yr iard lle trigai gwŷr y castell a chadw eu hanifeiliaid.[[cite:cb26-cadw-nonni]] Plannwyd coed ar y pen, a noda Ymddiriedolaeth Archaeolegol Dyfed eu bod yn helpu i ddiogelu’r domen rhag erydu.[[cite:cb26-gh-nonni]]",
        "Codid castell fel hwn yn gyflym, o bridd a bentyrrwyd o’i ffos ei hun, â thŵr pren ar ei ben a phalis o amgylch yr ymyl. Mae Cadw yn disgrifio sut y gellid ‘cryfhau’r cyfryw fwntiau ymhellach â phalisau, muriau cynnal, a/neu dŵr ar y pen’.[[cite:cb26-cadw-nonni]] Mae’r pren wedi hen fynd, ond mae’r pridd yn aros.",
        "## Maes Nonni a Ffynnon Nonni",
        "Mae’r castell yn cymryd ei enw o’r fferm y saif arni. Cofnododd Samuel Lewis, yn ysgrifennu yn 1849, hynny: ‘Ar fferm o’r enw Maes Nonni, neu “cae’r lleianod”, yn y plwyf, dywedir bod lleiandy yno gynt, ond ni wyddys dim am ei sefydlu na’i hanes. Mae twmpath o’r enw Y Castell yn aros ar y fferm hon; a gerllaw mae ffynnon, Ffynnon Nonni, neu “ffynnon y lleianod”.’[[cite:cb26-lewis-llanllwni]]",
        "Felly cadwodd pobl y plwyf dri enw gyda’i gilydd: y cae, y ffynnon a’r castell. Galwodd Lewis y domen yn syml yn ‘Y Castell’, yr enw a oedd arni yn y plwyf.[[cite:cb26-lewis-llanllwni]] Clywodd Lewis hefyd am ail le sanctaidd ger eglwys y plwyf, adfeilion priordy a alwai’r bobl leol yn ‘Hen Briordy’, y dywedid ei fod yn gell i abaty mawr Ystrad Fflur.[[cite:cb26-lewis-llanllwni]]",
        "Cysegrwyd yr eglwys ei hun i Sant Llonio, a alwodd Lewis yn ‘un o gynulleidfa Sant Illtud, pregethwr Cristnogaeth nodedig, a flodeuai yn y bumed ganrif’.[[cite:cb26-lewis-llanllwni]] Saif ‘mewn safle rhamantus ar fryncyn creigiog’, ysgrifennodd Lewis, ‘â golygfa wych, ac yn edrych dros afon Teifi, sy’n llifo wrth ei throed’.[[cite:cb26-lewis-llanllwni]]",
        "## Plwyf ar Deifi",
        "Saif Llanllwni ar lan ddeheuol Teifi, ac mae’r afon yn ei wahanu oddi wrth Sir Aberteifi. Yn nyddiau Lewis roedd yn blwyf o 908 o bobl a 6,624 erw, 1,700 ohonynt yn dir comin, ar y ffordd o Gaerfyrddin i Lanbedr Pont Steffan.[[cite:cb26-lewis-llanllwni]] Roedd y tir wedi’i ffermio’n dda ac ymestynnai’r golygfeydd, meddai, ‘dros wlad yn llawn harddwch’.[[cite:cb26-lewis-llanllwni]]",
        "Yn yr Oesoedd Canol roedd yr afon honno’n ffin. I’r gogledd ohoni roedd Ceredigion, ac ysgrifennodd J. E. Lloyd mai ei dau gwmwd ar hyd Teifi, Is-coed a Gwinionydd, ‘â’u dyffrynnoedd yn goleddu tua’r de a’u dolydd ar ymyl Teifi, oedd y ddau gwmwd mwyaf dymunol yng ngwlad Ceredig’.[[cite:cb26-lloyd-ceredigion]] Gwyliai castell ar y lan ddeheuol, yn edrych tua’r gogledd-orllewin dros y dŵr, y groesfan rhwng y ddwy wlad.",
        "## Y Cantref Mawr",
        "I’r de o’r afon roedd y Cantref Mawr. Disgrifiodd Lloyd ef fel ‘ardal ucheldirol eang, a’i ffiniau’n Dywi, Teifi a Gwili’, dan brysgwydd trwchus, ‘cadarnle annibyniaeth Gymreig’ yn y blynyddoedd cythryblus wedi dyfod y Normaniaid.[[cite:cb26-lloyd-cantrefmawr]] O’i saith cwmwd, gorweddai dau ar hyd Teifi: Mabelfyw, a gynhwysai Bencarreg, a Mabudryd, a gynhwysai Bencader.[[cite:cb26-lloyd-cantrefmawr]] Saif Llanllwni ar lan Teifi, ychydig filltiroedd i’r gogledd-ddwyrain o Bencader, sydd ymhellach o’r afon mewn dyffryn sy’n draenio iddi.",
        "Ysgrifennodd Lloyd i’r Cantref Mawr, yn nheyrnasiad Harri I, ‘fwynhau yn y cyfnod hwn fwy o ryddid nag unrhyw ran arall o Dde Cymru’, ac i’w ‘glynnoedd coediog a’i rhosydd unig’ roi lle i fywyd yn ôl y ffordd Gymreig.[[cite:lf-lloyd-caeo]] Yn ei galon, yng nghwmwd Caeo, gwnaeth Gruffudd ap Rhys ei gartref gyda’i wraig Gwenllian, merch Gruffudd ap Cynan, ac yno y ganed eu meibion, yn eu plith Rhys, ‘a fu fyw yn hir ac yn ogoneddus’: yr Arglwydd Rhys.[[cite:lf-lloyd-caeo]]",
        "## Y Frwydr am Deifi",
        "Codwyd cestyll dyffryn Teifi yn y frwydr am y tiroedd hyn. Yn 1145 cododd yr Iarll Gilbert o Benfro, gan obeithio ennill Ceredigion yn ôl, gastell ym Mabudryd, ym Mhencader neu’n agos ato. Yn 1146 cipiodd Cadell a’i frodyr ifanc Maredudd a Rhys ef drwy ruthr.[[cite:cb26-lloyd-1146]] Nid oes cofnod yn dweud a godwyd Castell Nonni yn yr un blynyddoedd, na chan bwy. Gallai fod yn waith arglwydd Normanaidd yn gwthio i fyny’r afon, neu’n waith arglwydd Cymreig yn dal y groesfan dros y tywysogion. Ni adawodd ei adeiladwyr enw.",
        "Yr hyn sy’n sicr yw mai’r tywysogion a enillodd y dyffryn. Yn 1159, pan orymdeithiodd pum iarll o Loegr i’r Cantref Mawr i hela Rhys allan, cawsant ef ‘yn rhy gadarn ei safle iddynt fentro ymosod arno’ ac aethant adref heb wneud dim.[[cite:cb26-lloyd-1159]] Yn 1165 cymerodd Rhys Aberteifi ac yna Gilgerran, ac ysgrifennodd Lloyd fod ‘ei diriogaeth yn awr yn cynnwys Ceredigion, Ystrad Tywi a rhan fawr o Ddyfed’.[[cite:cb26-lloyd-1165]] Roedd dwy lan Teifi yn Llanllwni yn awr yn nhir yr Arglwydd Rhys, a’r hen ffin yn rhedeg drwy ganol ei deyrnas.",
        "Dros ffin y plwyf, ar lannau Teifi ger Llanllwni, nododd Lewis wrthglawdd arall, ‘clawdd uchel nad oes neb yn gwybod ei hanes’.[[cite:cb26-lewis-llanfihangel]] Roedd y dyffryn yn llawn o weithiau fel hyn, a’r rhan fwyaf ohonynt yn hysbys o’r tir yn unig.",
        "Cadwodd yr afon ei lle fel ffin. Yn 1216, yn Aberdyfi, rhannodd Llywelyn Fawr diroedd Deheubarth. Cafodd Rhys Gryg y Cantref Mawr, gyda’r tir y saif Castell Nonni arno. Dros Deifi, aeth dau gwmwd Gwinionydd a Mabwnion i’w frawd Maelgwn.[[cite:cb26-lloyd-1216]] Rhedai Teifi yn Llanllwni yn awr rhwng tiroedd dau o feibion yr Arglwydd Rhys.",
        "## Castell Nonni Heddiw",
        "Gwarchodir Castell Nonni gan y gyfraith yn heneb gofrestredig, ac mae Cadw yn ei gyfrif mewn cyflwr da ac o bwysigrwydd cenedlaethol, oherwydd ‘gellir disgwyl iddo gynnwys gwybodaeth archaeolegol am ei amseriad, ei ddulliau adeiladu a’i swyddogaeth’.[[cite:cb26-cadw-nonni]] Saif ar dir fferm preifat. Mae’r domen yn dal yn gron ac yn serth dan ei choed, ag ôl ei ffos ar yr ochr ddwyreiniol.[[cite:cb26-gh-nonni]] Islaw iddi mae Teifi’n dal i lifo rhwng Sir Gaerfyrddin a Cheredigion, fel y gwnâi pan farchogai tywysogion Deheubarth y ffordd hon, ac mae enwau’r cae a’r ffynnon yn dal i gadw cof am y lleianod.",
        "## Rhagor i’w Ddarllen",
        "-> place-castell-pencader.html | Castell Pencader",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "-> event-the-council-at-aberdyfi.html | Y cyngor yn Aberdyfi, 1216",
        "-> place-dinefwr.html | Dinefwr",
    ],
)


# ======================================================================
LONG["castell-nant-y-garan"] = dict(
    en=[
        "Castell Nant y Garan is a round castle mound in its own moat, in the green country north of the Teifi in southern Ceredigion. It stands in the community of Llandyfriog, and it is also recorded under the old parish of Llanfair Orllwyn, about four miles east of Newcastle Emlyn.[[cite:cb26-gh-nantygaran,cb26-cadw-nantygaran,cb26-lewis-llanfair]] Its moat still holds water, and Cadw counts it well preserved.[[cite:cb26-cadw-nantygaran]] Less than a mile and a half away stands its neighbour, Castell Pistog, by the church of Bangor on the Teifi.[[cite:cb26-gh-pistog]] No chronicle names either of them, but both stand in lands that the princes of Deheubarth fought for and won.",
        "|| Stands | In the community of Llandyfriog, near Llanfair Orllwyn[[cite:cb26-cadw-nantygaran,cb26-gh-nantygaran]]",
        "|| Kind | A castle mound (motte) in a moat, with no bailey[[cite:cb26-cadw-nantygaran]]",
        "|| Size | About 33 metres across and 4 to 5 metres high[[cite:cb26-cadw-nantygaran,cb26-gh-nantygaran]]",
        "|| Other spellings | Nant y Garau, Nant y Carau[[cite:cb26-gh-nantygaran]]",
        "|| Protected | Scheduled monument CD052, since 8 December 1948[[cite:cb26-cadw-nantygaran]]",
        "## The Moated Mound",
        "The castle is a steep-sided, flat-topped round mound. Cadw measures it at about 33 metres across and about 4 metres high, with a summit about 20 metres across.[[cite:cb26-cadw-nantygaran]] Around it runs a ditch about 7 metres wide and 2 metres deep, and the northern two-thirds of it is still wet.[[cite:cb26-cadw-nantygaran]] The Dyfed Archaeological Trust, measuring from the bottom of the moat, gives the mound a height of 5 metres.[[cite:cb26-gh-nantygaran]]",
        "There is no sign of a bailey, the outer yard that most castles of earth and timber had.[[cite:cb26-cadw-nantygaran]] Helen Burnham, who studied the site in 1987, noticed a kink in the track to the south and suggested it might follow the line of a lost boundary.[[cite:cb26-gh-nantygaran]] For now the mound stands alone in its moat, as it has for centuries.",
        "A castle like this was a strong place for a small company of men. The mound carried a tower of timber or stone, and the wet ditch kept horsemen and ladders away from its slopes.[[cite:cb26-cadw-nantygaran]] D. J. C. King, the great student of castles, listed it as number 18 in his survey of the castles of Cardiganshire in 1956.[[cite:cb26-gh-nantygaran]]",
        "## Llanfair Orllwyn and Llandyfriog",
        "The mound lies on the border of two old parishes. Llanfair Orllwyn takes its name from its church of St Mary, and Samuel Lewis explained the rest of the name by its place ‘in a richly-wooded district’. It was a small parish of 397 people in his day, on the road from Newcastle Emlyn to Lampeter, and the views from its higher ground took in the banks of the Teifi.[[cite:cb26-lewis-llanfair]]",
        "Llandyfriog, to the west, takes its name from St Tyfriog, whom Lewis called ‘an eminent British saint who lived towards the close of the sixth century’. It lies on the north bank of the Teifi, ‘diversified with well-wooded eminences’. Its church of St Tyfriog was, in Lewis’s words, ‘an ancient edifice’, and on a rise above the river stood Atpar Hill, ‘an elegant villa’ with a view over the town and the banks of the Teifi.[[cite:cb26-lewis-llandyfriog]] Within it is Atpar, the part of Newcastle Emlyn on the Cardiganshire side of the river, joined to the town by a stone bridge. Atpar was once a borough with its own portreeve, and it sent a member to Parliament with Cardigan, Aberystwyth and Lampeter.[[cite:t3b-lewis-atpar]]",
        "## The Best Land of Ceredigion",
        "In the Middle Ages these parishes lay in the southern commotes of Ceredigion, along the Teifi. J. E. Lloyd wrote that Iscoed and Gwinionydd, ‘with their southward-sloping valleys and their meadows fringing the Teifi, were the two most desirable commotes of the land of Ceredig’.[[cite:cb26-lloyd-ceredigion]] The royal home of Gwinionydd was at Pen Coed y Foel, near Llandysul, and the bishop of St Davids had a manor here centred on the old church of Dewi at Bangor, close to Castell Pistog.[[cite:cb26-lloyd-ceredigion]]",
        "These meadows are old in story too. Lloyd notes that here was Rhuddlan Teifi, ‘the Red Bank on the Teifi’, where the Mabinogi sets the court at which Pryderi received Gwydion ap Dôn and his companions; the farm of Pentre Rhuddlan, near Highmead, marks the place.[[cite:cb26-lloyd-ceredigion]]",
        "Across the river lay Emlyn, the seventh cantref of Dyfed, divided by the little river Cuch. Its chief church was Cenarth, the church of St Llawddog, where Lloyd notes a remarkable salmon leap ‘said to be the work of the holy man himself’.[[cite:cb26-lloyd-cantrefmawr]] Rich land on both banks, and a river to cross, made this stretch of the Teifi a place worth guarding.",
        "## The Lord Rhys Wins the Teifi",
        "After the Normans came, the lords of Pembroke reached up the Teifi. Lloyd thought Emlyn was probably seized by Gerald of Pembroke, and that the rock of Cilgerran ‘was the perch on which the lords of Emlyn fixed the keep’.[[cite:cb03-lloyd-emlyn]] The Clares held Ceredigion, and its lands along the Teifi were their prize.",
        "The Lord Rhys took it all back. About 1 November 1165 the castle of Cardigan fell to him and was razed. Soon afterwards he took Cilgerran, ‘and thus had Emlyn within his grasp; his territory now embraced Ceredigion, Ystrad Tywi and a large part of Dyfed’.[[cite:cb26-lloyd-1165]] In 1166 a Norman and Flemish army came back, laid waste the commote of Iscoed and twice tried to retake Cilgerran. They failed. In Lloyd’s words, Rhys ‘was not dislodged from his conquests’.[[cite:cb26-lloyd-1165]]",
        "Whether Castell Nant y Garan was raised by the Normans in their years on the Teifi, or by the Welsh lords who won the valley back, no record tells. Both sides built mounds like this, and the earth does not say whose hands heaped it. Its neighbour Castell Pistog, close by to the south-east beside Bangor Teifi church, is a mound of the same kind and the same breadth, about 33 metres across, also in a ditch and also with no bailey.[[cite:cb26-cadw-pistog,cb26-gh-pistog,cb26-cadw-nantygaran]]",
        "## Maelgwn’s Commotes",
        "After the Lord Rhys died, his sons shared his lands. In 1216 Llywelyn the Great made the division at Aberdyfi, before an assembly that Lloyd called ‘virtually a Welsh parliament, the first of its kind’.[[cite:cb26-lloyd-1216]] Maelgwn ap Rhys received Emlyn with Cilgerran, and in Ceredigion the two commotes of Gwinionydd and Mabwnion. The rest of Ceredigion went to his nephews, the sons of Gruffudd ap Rhys, except Maelgwn’s commotes, ‘which lay along the river Teifi’.[[cite:cb26-lloyd-1216]] So the land around Nant y Garan, on both sides of the river, was held by a son of the Lord Rhys.",
        "## Victory in Emlyn, 1258",
        "Emlyn, across the river, saw a famous Welsh victory in the time of Llywelyn ap Gruffudd. Early in September 1258 Dafydd ap Gruffudd, Maredudd ab Owain and Rhys Fychan were in Emlyn, where a meeting at Cilgerran had been proposed with Patrick of Chaworth, the king’s seneschal, who had a large force from all the marcher lordships of west Wales. On the evening of 4 September Patrick attacked them with his whole host. The Welsh were fewer and taken by surprise, yet Lloyd writes that they met the onslaught successfully, and in the rout Patrick, the lord of Kidwelly, was slain.[[cite:t3b-lloyd-emlyn1258]] The Brut says that ‘Patrick was slain, and many knights and infantry along with him’.[[cite:kw-brut-1277]]",
        "## Castell Nant y Garan Today",
        "Castell Nant y Garan has been protected since 1948 as a scheduled monument. Cadw calls it ‘well-preserved and an important relic of the medieval landscape’, with ‘a strong probability of the presence of both structural evidence and intact associated deposits’.[[cite:cb26-cadw-nantygaran]] It stands on private farmland. With its round mound and its wet moat, it is one of the clearest pictures in Ceredigion of what an early castle looked like, in the wooded country above the Teifi that the princes of Deheubarth won back.",
        "## More to Read",
        "-> place-castell-pistog.html | Castell Pistog, its neighbour",
        "-> place-cilgerran-castle.html | Cilgerran Castle",
        "-> place-newcastle-emlyn-castle.html | Newcastle Emlyn Castle",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "-> event-the-council-at-aberdyfi.html | The council at Aberdyfi, 1216",
    ],
    cy=[
        "Tomen gastell gron yn ei ffos ei hun, yn y wlad werdd i’r gogledd o Deifi yn ne Ceredigion, yw Castell Nant y Garan. Saif yng nghymuned Llandyfrïog, a chofnodir ef hefyd dan hen blwyf Llanfair Orllwyn, tua phedair milltir i’r dwyrain o Gastellnewydd Emlyn.[[cite:cb26-gh-nantygaran,cb26-cadw-nantygaran,cb26-lewis-llanfair]] Mae dŵr yn ei ffos o hyd, ac mae Cadw yn ei gyfrif mewn cyflwr da.[[cite:cb26-cadw-nantygaran]] Lai na milltir a hanner i ffwrdd saif ei gymydog, Castell Pistog, wrth eglwys Bangor ar Deifi.[[cite:cb26-gh-pistog]] Nid oes cronicl yn enwi’r naill na’r llall, ond saif y ddau mewn tiroedd yr ymladdodd tywysogion Deheubarth amdanynt a’u hennill.",
        "|| Saif | Yng nghymuned Llandyfrïog, ger Llanfair Orllwyn[[cite:cb26-cadw-nantygaran,cb26-gh-nantygaran]]",
        "|| Math | Mwnt mewn ffos, heb feili[[cite:cb26-cadw-nantygaran]]",
        "|| Maint | Tua 33 metr ar draws a 4 i 5 metr o uchder[[cite:cb26-cadw-nantygaran,cb26-gh-nantygaran]]",
        "|| Sillafiadau eraill | Nant y Garau, Nant y Carau[[cite:cb26-gh-nantygaran]]",
        "|| Gwarchodaeth | Heneb gofrestredig CD052, er 8 Rhagfyr 1948[[cite:cb26-cadw-nantygaran]]",
        "## Y Domen yn ei Ffos",
        "Tomen gron â llethrau serth a phen gwastad yw’r castell. Mae Cadw yn ei mesur yn tua 33 metr ar draws a thua 4 metr o uchder, â chopa tua 20 metr ar draws.[[cite:cb26-cadw-nantygaran]] O’i chwmpas rhed ffos tua 7 metr o led a 2 fetr o ddyfnder, ac mae ei dwy ran o dair ogleddol yn wlyb o hyd.[[cite:cb26-cadw-nantygaran]] Mae Ymddiriedolaeth Archaeolegol Dyfed, gan fesur o waelod y ffos, yn rhoi uchder o 5 metr i’r domen.[[cite:cb26-gh-nantygaran]]",
        "Nid oes arwydd o feili, yr iard allanol a oedd gan y rhan fwyaf o gestyll pridd a phren.[[cite:cb26-cadw-nantygaran]] Sylwodd Helen Burnham, a astudiodd y safle yn 1987, ar dro yn y llwybr i’r de ac awgrymu y gallai ddilyn llinell hen ffin goll.[[cite:cb26-gh-nantygaran]] Am y tro saif y domen ar ei phen ei hun yn ei ffos, fel y bu ers canrifoedd.",
        "Roedd castell fel hwn yn lle cadarn i gwmni bach o wŷr. Cariai’r domen dŵr o bren neu garreg, a chadwai’r ffos wlyb wŷr meirch ac ysgolion oddi wrth ei llethrau.[[cite:cb26-cadw-nantygaran]] Rhestrodd D. J. C. King, yr ysgolhaig mawr ar gestyll, ef yn rhif 18 yn ei arolwg o gestyll Sir Aberteifi yn 1956.[[cite:cb26-gh-nantygaran]]",
        "## Llanfair Orllwyn a Llandyfrïog",
        "Saif y domen ar ffin dau hen blwyf. Mae Llanfair Orllwyn yn cymryd ei enw o’i heglwys i’r Santes Fair, ac esboniodd Samuel Lewis weddill yr enw gan ei safle ‘mewn ardal goediog gyfoethog’. Plwyf bach o 397 o bobl ydoedd yn ei ddydd ef, ar y ffordd o Gastellnewydd Emlyn i Lanbedr Pont Steffan, ac roedd y golygfeydd o’i dir uchel yn cynnwys glannau Teifi.[[cite:cb26-lewis-llanfair]]",
        "Mae Llandyfrïog, i’r gorllewin, yn cymryd ei enw o Sant Tyfrïog, a alwodd Lewis yn ‘sant Brythonig nodedig a fu fyw tua diwedd y chweched ganrif’. Saif ar lan ogleddol Teifi, ‘ag amrywiaeth o fryniau coediog’. Roedd ei eglwys i Sant Tyfrïog, yng ngeiriau Lewis, yn ‘adeilad hynafol’, ac ar godiad tir uwchben yr afon safai Atpar Hill, ‘fila hardd’ â golygfa dros y dref a glannau Teifi.[[cite:cb26-lewis-llandyfriog]] O’i fewn mae Atpar, y rhan o Gastellnewydd Emlyn ar ochr Sir Aberteifi i’r afon, wedi’i chysylltu â’r dref gan bont garreg. Bu Atpar unwaith yn fwrdeistref â’i phorthfaer ei hun, ac anfonai aelod i’r Senedd gydag Aberteifi, Aberystwyth a Llanbedr.[[cite:t3b-lewis-atpar]]",
        "## Tir Gorau Ceredigion",
        "Yn yr Oesoedd Canol gorweddai’r plwyfi hyn yng nghymydau deheuol Ceredigion, ar hyd Teifi. Ysgrifennodd J. E. Lloyd mai Is-coed a Gwinionydd, ‘â’u dyffrynnoedd yn goleddu tua’r de a’u dolydd ar ymyl Teifi, oedd y ddau gwmwd mwyaf dymunol yng ngwlad Ceredig’.[[cite:cb26-lloyd-ceredigion]] Roedd llys brenhinol Gwinionydd ym Mhen Coed y Foel, ger Llandysul, ac roedd gan esgob Tyddewi faenor yma â’i chanol yn hen eglwys Dewi ym Mangor, yn agos at Gastell Pistog.[[cite:cb26-lloyd-ceredigion]]",
        "Mae’r dolydd hyn yn hen yn yr hen straeon hefyd. Noda Lloyd mai yma roedd Rhuddlan Teifi, ‘y Lan Goch ar Deifi’, lle mae’r Mabinogi’n gosod y llys lle croesawodd Pryderi Wydion ap Dôn a’i gymdeithion; mae Pentre Rhuddlan, ger Highmead, yn nodi’r lle.[[cite:cb26-lloyd-ceredigion]]",
        "Dros yr afon roedd Emlyn, seithfed cantref Dyfed, wedi’i rannu gan afon fach Cuch. Ei phrif eglwys oedd Cenarth, eglwys Sant Llawddog, lle mae Lloyd yn nodi rhaeadr eogiaid hynod ‘y dywedir mai gwaith y gŵr sanctaidd ei hun ydoedd’.[[cite:cb26-lloyd-cantrefmawr]] Gwnâi tir cyfoethog ar y ddwy lan, ac afon i’w chroesi, y darn hwn o Deifi yn lle gwerth ei warchod.",
        "## Yr Arglwydd Rhys yn Ennill Teifi",
        "Wedi dyfod y Normaniaid, estynnodd arglwyddi Penfro i fyny Teifi. Credai Lloyd mai Gerallt o Benfro a gipiodd Emlyn, mae’n debyg, ac mai craig Cilgerran ‘oedd y glwyd lle gosododd arglwyddi Emlyn y gorthwr’.[[cite:cb03-lloyd-emlyn]] Daliai’r Clareaid Geredigion, a’i thiroedd ar hyd Teifi oedd eu gwobr.",
        "Enillodd yr Arglwydd Rhys y cyfan yn ôl. Tua 1 Tachwedd 1165 syrthiodd castell Aberteifi iddo a chafodd ei chwalu. Yn fuan wedyn cymerodd Gilgerran, ‘a thrwy hynny roedd Emlyn yn ei afael; cynhwysai ei diriogaeth yn awr Geredigion, Ystrad Tywi a rhan fawr o Ddyfed’.[[cite:cb26-lloyd-1165]] Yn 1166 daeth byddin o Normaniaid a Fflemiaid yn ôl, anrheithio cwmwd Is-coed a cheisio ddwywaith adennill Cilgerran. Methasant. Yng ngeiriau Lloyd, ‘ni symudwyd ef o’i oresgyniadau’.[[cite:cb26-lloyd-1165]]",
        "Ai’r Normaniaid a gododd Gastell Nant y Garan yn eu blynyddoedd ar Deifi, neu’r arglwyddi Cymreig a enillodd y dyffryn yn ôl, nid oes cofnod yn dweud. Codai’r ddwy ochr domenni fel hon, ac nid yw’r pridd yn dweud dwylo pwy a’i pentyrrodd. Mae ei chymydog, Castell Pistog, gerllaw i’r de-ddwyrain wrth eglwys Bangor Teifi, yn domen o’r un math a’r un lled, tua 33 metr ar draws, hithau mewn ffos a hithau heb feili.[[cite:cb26-cadw-pistog,cb26-gh-pistog,cb26-cadw-nantygaran]]",
        "## Cymydau Maelgwn",
        "Wedi marw’r Arglwydd Rhys, rhannodd ei feibion ei diroedd. Yn 1216 gwnaeth Llywelyn Fawr y rhaniad yn Aberdyfi, gerbron cynulliad a alwodd Lloyd ‘i bob pwrpas yn senedd Gymreig, y gyntaf o’i bath’.[[cite:cb26-lloyd-1216]] Cafodd Maelgwn ap Rhys Emlyn gyda Chilgerran, ac yng Ngheredigion ddau gwmwd Gwinionydd a Mabwnion. Aeth gweddill Ceredigion i’w neiaint, meibion Gruffudd ap Rhys, ac eithrio cymydau Maelgwn, ‘a orweddai ar hyd afon Teifi’.[[cite:cb26-lloyd-1216]] Felly daliwyd y tir o gwmpas Nant y Garan, ar ddwy ochr yr afon, gan un o feibion yr Arglwydd Rhys.",
        "## Buddugoliaeth yn Emlyn, 1258",
        "Gwelodd Emlyn, dros yr afon, fuddugoliaeth Gymreig enwog yn nyddiau Llywelyn ap Gruffudd. Yn gynnar ym mis Medi 1258 roedd Dafydd ap Gruffudd, Maredudd ab Owain a Rhys Fychan yn Emlyn, lle cynigiwyd cyfarfod yng Nghilgerran â Patrick de Chaworth, distain y brenin, a oedd â llu mawr o holl arglwyddiaethau’r Mers yng ngorllewin Cymru. Ar noswaith 4 Medi ymosododd Patrick arnynt â’i holl lu. Roedd y Cymry’n llai eu nifer ac fe’u daliwyd yn ddirybudd, ond ysgrifenna Lloyd iddynt wrthsefyll y rhuthr yn llwyddiannus, ac yn y ffoi lladdwyd Patrick, arglwydd Cydweli.[[cite:t3b-lloyd-emlyn1258]] Dywed y Brut ‘y lladdwyd Patrick, a llawer o farchogion a gwŷr traed gydag ef’.[[cite:kw-brut-1277]]",
        "## Castell Nant y Garan Heddiw",
        "Gwarchodwyd Castell Nant y Garan er 1948 yn heneb gofrestredig. Geilw Cadw ef ‘mewn cyflwr da ac yn grair pwysig o dirwedd yr Oesoedd Canol’, â ‘thebygolrwydd cryf o dystiolaeth adeileddol a dyddodion cysylltiedig cyfan’.[[cite:cb26-cadw-nantygaran]] Saif ar dir fferm preifat. Gyda’i domen gron a’i ffos wlyb, mae’n un o’r darluniau cliriaf yng Ngheredigion o sut olwg oedd ar gastell cynnar, yn y wlad goediog uwchben Teifi a enillodd tywysogion Deheubarth yn ôl.",
        "## Rhagor i’w Ddarllen",
        "-> place-castell-pistog.html | Castell Pistog, ei gymydog",
        "-> place-cilgerran-castle.html | Castell Cilgerran",
        "-> place-newcastle-emlyn-castle.html | Castell Castellnewydd Emlyn",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "-> event-the-council-at-aberdyfi.html | Y cyngor yn Aberdyfi, 1216",
    ],
)


# ======================================================================
LONG["castell-pistog"] = dict(
    en=[
        "Castell Pistog is a tall castle mound in its ditch beside the old church of Bangor on the Teifi, in southern Ceredigion. It stands in the community of Llandyfriog, about five and a half miles east of Newcastle Emlyn, on the south slope of a small stream valley that runs down to the Teifi.[[cite:cb26-cadw-pistog,cb26-lewis-bangor]] The people of the parish once told that it was the burial place of men slain in a battle fought here.[[cite:cb26-lewis-bangor]] Its neighbour, Castell Nant y Garan, stands less than a mile and a half away.[[cite:cb26-gh-nantygaran]] Together the two mounds keep watch over some of the finest land in Ceredigion.",
        "|| Stands | Beside Bangor Teifi church, in the community of Llandyfriog[[cite:cb26-cadw-pistog,cb26-lewis-bangor]]",
        "|| Kind | A castle mound (motte) in a ditch, with no bailey[[cite:cb26-cadw-pistog,cb26-gh-pistog]]",
        "|| Size | About 33 metres across and 7 metres high[[cite:cb26-cadw-pistog]]",
        "|| Other names | Castell Bangor, Bangor Teifi[[cite:cb26-gh-pistog]]",
        "|| Protected | Scheduled monument CD103, since 19 September 1949[[cite:cb26-cadw-pistog]]",
        "## The Mound by the Stream",
        "Castell Pistog is a steep mound, about 33 metres across and about 7 metres high in Cadw’s measurement.[[cite:cb26-cadw-pistog]] A well-preserved ditch about 4 metres wide runs round it. On the south it is up to 2 metres deep, but on the north, where the ground falls steeply to the stream, it runs out to almost nothing.[[cite:cb26-cadw-pistog]] The top is about 15 metres across, dished in the middle.[[cite:cb26-cadw-pistog,cb26-gh-pistog]]",
        "D. J. C. King, the great student of Welsh castles, visited it for his survey of Cardiganshire in 1956 and liked it. ‘An agreeable little motte’, he called it, and he wrote: ‘There is a ditch all round, forming a mere step on the N. side, but elsewhere 6 ft. deep. There is no sign of a bailey, and I do not believe there ever was one.’[[cite:cb26-gh-pistog]] There was a deep hollow in the top, and the north-west side had been badly cut, probably, he thought, by treasure-hunters; the cut showed only earth and a great deal of slaty stone. ‘I doubt if all of this can have been dug out of the rather narrow ditch,’ he added, so some of the stone in it may have been brought from elsewhere. He noticed, too, that the mound ‘is in no sense backed against any serious obstacle, but the S. is certainly the weakest side’.[[cite:cb26-gh-pistog]]",
        "Cadw’s report adds a clue to what once stood on the top. A semicircular piece about 3 metres wide and 2 metres deep has been quarried out of the west side, and ‘two outcroppings of worked stone on the northern and southern lip of the motte’ suggest ‘a former stone structure’.[[cite:cb26-cadw-pistog]] Castell Pistog may once have carried more than a timber tower.",
        "## The Battle Remembered",
        "Samuel Lewis, writing in 1849, recorded what the parish said of the mound. Near the church, he wrote, ‘is a circular mount surrounded by a moat, called Castell Pistog, which is said to be the burial-place of the slain in a certain battle supposed to have been fought here’.[[cite:cb26-lewis-bangor]] The name of the battle has not come down, nor the names of those who fell. The tradition kept only the memory that men had fought and died beside the Teifi at Bangor, and that the mound was their resting place.",
        "## Bangor on the Teifi",
        "The church beside the castle is very old. It is dedicated to St David, and J. E. Lloyd called it ‘an ancient church dedicated to St. David’.[[cite:cb26-lloyd-ceredigion]] In the Middle Ages it was the centre of a manor of the bishop of St Davids, which Lloyd placed in the commote of Gwinionydd.[[cite:cb26-lloyd-ceredigion]] Lewis described the church as ‘a small plain building, occupying a remarkable situation above a bold reach of the river’.[[cite:cb26-lewis-bangor]]",
        "Bangor was a small parish of 210 people in Lewis’s day. He wrote that it was ‘pleasantly situated on the river Teivy, the banks of which, in this part of its course, present finely varied and beautifully picturesque scenery’.[[cite:cb26-lewis-bangor]] Lewis noted Blaen Dyfryn, the property of John Lloyd Davies, ‘pleasantly situated’ in the parish, and recorded a bequest by Rees David Morris that gave a pound a year to the poor at Christmas.[[cite:cb26-lewis-bangor]] The castle took one of its other names from the place: the Gatehouse record also lists it as Castell Bangor.[[cite:cb26-gh-pistog]]",
        "## Gwinionydd",
        "Lloyd counted Gwinionydd, with its neighbour Iscoed, among ‘the two most desirable commotes of the land of Ceredig’, with ‘their southward-sloping valleys and their meadows fringing the Teifi’.[[cite:cb26-lloyd-ceredigion]] Its royal home in later times was at Pen Coed y Foel, near Llandysul, and in this country, Lloyd notes, was Rhuddlan Teifi, where the Mabinogi sets the court at which Pryderi received Gwydion ap Dôn.[[cite:cb26-lloyd-ceredigion]] A castle mound by the bishop’s church at Bangor stood in the middle of this good country, close to the river crossings into Emlyn and Cantref Mawr.",
        "Across the Teifi lay Emlyn, the seventh cantref of Dyfed, with its church of St Llawddog at Cenarth.[[cite:cb26-lloyd-cantrefmawr]] After the Normans came, Emlyn was probably seized by Gerald of Pembroke, and his family made Cilgerran its stronghold.[[cite:cb03-lloyd-emlyn]] The Clares held Ceredigion. The meadows of the Teifi were contested ground.",
        "## The Lord Rhys",
        "In 1165 the Lord Rhys won the Teifi back. About 1 November that year the castle of Cardigan fell to him, and soon afterwards he took Cilgerran, ‘and thus had Emlyn within his grasp; his territory now embraced Ceredigion, Ystrad Tywi and a large part of Dyfed’.[[cite:cb26-lloyd-1165]] When a Norman and Flemish army came back in 1166, laid waste the commote of Iscoed and twice attacked Cilgerran, Rhys held firm: he ‘was not dislodged from his conquests’.[[cite:cb26-lloyd-1165]]",
        "No record says who raised Castell Pistog, or when. It may have been built in the years when the Normans held the valley, or by a Welsh lord who held Gwinionydd for the princes. King’s survey and Cadw’s report tell what is in the ground; the chronicles are silent.[[cite:cb26-gh-pistog,cb26-cadw-pistog]] Its neighbour Castell Nant y Garan, close by to the north-west, is a mound of the same breadth, about 33 metres across, in a moat that is still wet on its northern side.[[cite:cb26-cadw-nantygaran]]",
        "## Maelgwn’s Land",
        "After the Lord Rhys died, Llywelyn the Great shared his lands among his heirs at Aberdyfi in 1216. Maelgwn ap Rhys received Emlyn with Cilgerran, and in Ceredigion the two commotes of Gwinionydd and Mabwnion, ‘which lay along the river Teifi’.[[cite:cb26-lloyd-1216]] Bangor, its church and its castle mound were in Maelgwn’s share, held by a son of the Lord Rhys under the overlordship of the prince of Gwynedd.[[cite:cb26-lloyd-1216,cb26-lloyd-ceredigion]]",
        "## The Princes in Emlyn",
        "The lands across the river saw the princes in arms again under Llywelyn ap Gruffudd. In September 1258 Dafydd ap Gruffudd, Maredudd ab Owain and Rhys Fychan were in Emlyn when Patrick of Chaworth, the king’s seneschal, came against them with a large force from the marcher lordships of west Wales. He attacked on the evening of 4 September. The Welsh were fewer and surprised, yet they met the onslaught, and Patrick, lord of Kidwelly, fell in the rout.[[cite:t3b-lloyd-emlyn1258]] ‘Patrick was slain,’ the Brut says, ‘and many knights and infantry along with him.’[[cite:kw-brut-1277]] The meadows of Gwinionydd lay only a few miles upstream.",
        "## Castell Pistog Today",
        "Castell Pistog has been protected since 1949 as a scheduled monument, and Cadw counts it well preserved and of national importance, with ‘a strong probability of the presence of both structural evidence and intact associated deposits’.[[cite:cb26-cadw-pistog]] It stands on private land. The mound still rises steeply above its ditch beside the little church of St David, above a bold bend of the Teifi, where the parish once remembered a battle and its dead.",
        "## More to Read",
        "-> place-castell-nant-y-garan.html | Castell Nant y Garan, its neighbour",
        "-> place-cilgerran-castle.html | Cilgerran Castle",
        "-> place-newcastle-emlyn-castle.html | Newcastle Emlyn Castle",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "-> event-the-council-at-aberdyfi.html | The council at Aberdyfi, 1216",
    ],
    cy=[
        "Tomen gastell uchel yn ei ffos wrth hen eglwys Bangor ar Deifi, yn ne Ceredigion, yw Castell Pistog. Saif yng nghymuned Llandyfrïog, tua phum milltir a hanner i’r dwyrain o Gastellnewydd Emlyn, ar lethr deheuol cwm nant fach sy’n rhedeg i lawr i Deifi.[[cite:cb26-cadw-pistog,cb26-lewis-bangor]] Arferai pobl y plwyf ddweud mai man claddu gwŷr a laddwyd mewn brwydr a ymladdwyd yma ydoedd.[[cite:cb26-lewis-bangor]] Saif ei gymydog, Castell Nant y Garan, lai na milltir a hanner i ffwrdd.[[cite:cb26-gh-nantygaran]] Gyda’i gilydd mae’r ddwy domen yn gwylio peth o dir gorau Ceredigion.",
        "|| Saif | Wrth eglwys Bangor Teifi, yng nghymuned Llandyfrïog[[cite:cb26-cadw-pistog,cb26-lewis-bangor]]",
        "|| Math | Mwnt mewn ffos, heb feili[[cite:cb26-cadw-pistog,cb26-gh-pistog]]",
        "|| Maint | Tua 33 metr ar draws a 7 metr o uchder[[cite:cb26-cadw-pistog]]",
        "|| Enwau eraill | Castell Bangor, Bangor Teifi[[cite:cb26-gh-pistog]]",
        "|| Gwarchodaeth | Heneb gofrestredig CD103, er 19 Medi 1949[[cite:cb26-cadw-pistog]]",
        "## Y Domen wrth y Nant",
        "Tomen serth yw Castell Pistog, tua 33 metr ar draws a thua 7 metr o uchder ym mesur Cadw.[[cite:cb26-cadw-pistog]] Rhed ffos mewn cyflwr da tua 4 metr o led o’i chwmpas. Ar y de mae hyd at 2 fetr o ddyfnder, ond ar y gogledd, lle mae’r tir yn disgyn yn serth i’r nant, mae’n darfod bron yn ddim.[[cite:cb26-cadw-pistog]] Mae’r pen tua 15 metr ar draws, wedi’i bantio yn y canol.[[cite:cb26-cadw-pistog,cb26-gh-pistog]]",
        "Ymwelodd D. J. C. King, yr ysgolhaig mawr ar gestyll Cymru, â hi ar gyfer ei arolwg o Sir Aberteifi yn 1956, a hoffodd hi. ‘Mwnt bach dymunol’, meddai, ac ysgrifennodd: ‘Mae ffos o’i amgylch i gyd, yn ddim ond gris ar yr ochr ogleddol, ond 6 troedfedd o ddyfnder mewn mannau eraill. Nid oes arwydd o feili, ac ni chredaf fod un erioed.’[[cite:cb26-gh-pistog]] Roedd pant dwfn ar y pen, a’r ochr ogledd-orllewinol wedi’i thorri’n ddrwg, gan helwyr trysor yn ôl pob tebyg, yn ei farn ef; ni ddangosodd y toriad ond pridd a llawer o garreg lechog. ‘Amheuaf a ellid bod wedi cloddio hyn i gyd o’r ffos go gul,’ ychwanegodd, felly efallai i rai o’i cherrig ddod o fannau eraill. Sylwodd hefyd nad yw’r domen ‘mewn unrhyw ystyr yn pwyso yn erbyn rhwystr difrifol, ond y de yn sicr yw’r ochr wannaf’.[[cite:cb26-gh-pistog]]",
        "Mae adroddiad Cadw yn ychwanegu cliw am yr hyn a safai ar y pen gynt. Cloddiwyd darn hanner cylch tua 3 metr o led a 2 fetr o ddyfnder o’r ochr orllewinol, ac mae ‘dau frigiad o garreg wedi’i gweithio ar ymyl ogleddol a deheuol y mwnt’ yn awgrymu ‘adeilad carreg gynt’.[[cite:cb26-cadw-pistog]] Efallai fod Castell Pistog unwaith yn cario mwy na thŵr pren.",
        "## Cofio’r Frwydr",
        "Cofnododd Samuel Lewis, yn ysgrifennu yn 1849, yr hyn a ddywedai’r plwyf am y domen. Ger yr eglwys, meddai, ‘mae twmpath crwn a ffos o’i amgylch, a elwir Castell Pistog, y dywedir mai man claddu’r lladdedigion mewn rhyw frwydr y tybir iddi gael ei hymladd yma ydyw’.[[cite:cb26-lewis-bangor]] Ni ddaeth enw’r frwydr i lawr, nac enwau’r rhai a syrthiodd. Cadwodd y traddodiad yn unig y cof i wŷr ymladd a marw wrth Deifi ym Mangor, ac mai’r domen oedd eu gorffwysfa.",
        "## Bangor ar Deifi",
        "Mae’r eglwys wrth y castell yn hen iawn. Fe’i cysegrwyd i Ddewi Sant, a galwodd J. E. Lloyd hi’n ‘eglwys hynafol wedi’i chysegru i Ddewi Sant’.[[cite:cb26-lloyd-ceredigion]] Yn yr Oesoedd Canol hi oedd canol maenor i esgob Tyddewi, a osododd Lloyd yng nghwmwd Gwinionydd.[[cite:cb26-lloyd-ceredigion]] Disgrifiodd Lewis yr eglwys fel ‘adeilad bach plaen, mewn safle nodedig uwchben darn beiddgar o’r afon’.[[cite:cb26-lewis-bangor]]",
        "Plwyf bach o 210 o bobl oedd Bangor yn nyddiau Lewis. Ysgrifennodd ei fod ‘mewn safle hyfryd ar afon Teifi, y mae ei glannau, yn y rhan hon o’i chwrs, yn dangos golygfeydd amrywiol a hardd iawn’.[[cite:cb26-lewis-bangor]] Nododd Lewis Flaen Dyfryn, eiddo John Lloyd Davies, ‘mewn safle hyfryd’ yn y plwyf, a chofnododd gymynrodd gan Rees David Morris a roddai bunt y flwyddyn i’r tlodion adeg y Nadolig.[[cite:cb26-lewis-bangor]] Cymerodd y castell un o’i enwau eraill o’r lle: mae cofnod Gatehouse hefyd yn ei restru fel Castell Bangor.[[cite:cb26-gh-pistog]]",
        "## Gwinionydd",
        "Cyfrifodd Lloyd Wynionydd, gyda’i gymydog Is-coed, ymhlith ‘y ddau gwmwd mwyaf dymunol yng ngwlad Ceredig’, â’u ‘dyffrynnoedd yn goleddu tua’r de a’u dolydd ar ymyl Teifi’.[[cite:cb26-lloyd-ceredigion]] Roedd ei lys brenhinol yn ddiweddarach ym Mhen Coed y Foel, ger Llandysul, ac yn y wlad hon, medd Lloyd, roedd Rhuddlan Teifi, lle mae’r Mabinogi’n gosod y llys lle croesawodd Pryderi Wydion ap Dôn.[[cite:cb26-lloyd-ceredigion]] Safai tomen gastell wrth eglwys yr esgob ym Mangor yng nghanol y wlad dda hon, yn agos at y croesfannau dros yr afon i Emlyn a’r Cantref Mawr.",
        "Dros Deifi roedd Emlyn, seithfed cantref Dyfed, a’i heglwys i Sant Llawddog yng Nghenarth.[[cite:cb26-lloyd-cantrefmawr]] Wedi dyfod y Normaniaid, Gerallt o Benfro a gipiodd Emlyn, mae’n debyg, a gwnaeth ei deulu Gilgerran yn gadarnle iddi.[[cite:cb03-lloyd-emlyn]] Daliai’r Clareaid Geredigion. Roedd dolydd Teifi yn dir y ceid ymladd amdano.",
        "## Yr Arglwydd Rhys",
        "Yn 1165 enillodd yr Arglwydd Rhys Deifi yn ôl. Tua 1 Tachwedd y flwyddyn honno syrthiodd castell Aberteifi iddo, ac yn fuan wedyn cymerodd Gilgerran, ‘a thrwy hynny roedd Emlyn yn ei afael; cynhwysai ei diriogaeth yn awr Geredigion, Ystrad Tywi a rhan fawr o Ddyfed’.[[cite:cb26-lloyd-1165]] Pan ddaeth byddin o Normaniaid a Fflemiaid yn ôl yn 1166, anrheithio cwmwd Is-coed ac ymosod ddwywaith ar Gilgerran, safodd Rhys yn gadarn: ‘ni symudwyd ef o’i oresgyniadau’.[[cite:cb26-lloyd-1165]]",
        "Nid oes cofnod yn dweud pwy a gododd Gastell Pistog, na phryd. Gallai fod wedi’i godi yn y blynyddoedd pan ddaliai’r Normaniaid y dyffryn, neu gan arglwydd Cymreig a ddaliai Wynionydd dros y tywysogion. Mae arolwg King ac adroddiad Cadw yn dweud beth sydd yn y ddaear; mae’r croniclau’n dawel.[[cite:cb26-gh-pistog,cb26-cadw-pistog]] Mae ei chymydog, Castell Nant y Garan, gerllaw i’r gogledd-orllewin, yn domen o’r un lled, tua 33 metr ar draws, mewn ffos sy’n dal yn wlyb ar ei hochr ogleddol.[[cite:cb26-cadw-nantygaran]]",
        "## Tir Maelgwn",
        "Wedi marw’r Arglwydd Rhys, rhannodd Llywelyn Fawr ei diroedd rhwng ei etifeddion yn Aberdyfi yn 1216. Cafodd Maelgwn ap Rhys Emlyn gyda Chilgerran, ac yng Ngheredigion ddau gwmwd Gwinionydd a Mabwnion, ‘a orweddai ar hyd afon Teifi’.[[cite:cb26-lloyd-1216]] Roedd Bangor, ei heglwys a’i thomen gastell yng nghyfran Maelgwn, a ddaliwyd gan un o feibion yr Arglwydd Rhys dan arglwyddiaeth tywysog Gwynedd.[[cite:cb26-lloyd-1216,cb26-lloyd-ceredigion]]",
        "## Y Tywysogion yn Emlyn",
        "Gwelodd y tiroedd dros yr afon y tywysogion dan arfau eto dan Lywelyn ap Gruffudd. Ym mis Medi 1258 roedd Dafydd ap Gruffudd, Maredudd ab Owain a Rhys Fychan yn Emlyn pan ddaeth Patrick de Chaworth, distain y brenin, yn eu herbyn â llu mawr o arglwyddiaethau’r Mers yng ngorllewin Cymru. Ymosododd ar noswaith 4 Medi. Roedd y Cymry’n llai eu nifer ac fe’u daliwyd yn ddirybudd, ond safasant yn erbyn y rhuthr, a syrthiodd Patrick, arglwydd Cydweli, yn y ffoi.[[cite:t3b-lloyd-emlyn1258]] ‘Lladdwyd Patrick,’ medd y Brut, ‘a llawer o farchogion a gwŷr traed gydag ef.’[[cite:kw-brut-1277]] Gorweddai dolydd Gwinionydd ychydig filltiroedd yn unig i fyny’r afon.",
        "## Castell Pistog Heddiw",
        "Gwarchodwyd Castell Pistog er 1949 yn heneb gofrestredig, ac mae Cadw yn ei gyfrif mewn cyflwr da ac o bwysigrwydd cenedlaethol, â ‘thebygolrwydd cryf o dystiolaeth adeileddol a dyddodion cysylltiedig cyfan’.[[cite:cb26-cadw-pistog]] Saif ar dir preifat. Mae’r domen yn dal i godi’n serth uwchben ei ffos wrth eglwys fach Dewi Sant, uwchben tro beiddgar Teifi, lle cofiai’r plwyf gynt am frwydr a’i meirw.",
        "## Rhagor i’w Ddarllen",
        "-> place-castell-nant-y-garan.html | Castell Nant y Garan, ei gymydog",
        "-> place-cilgerran-castle.html | Castell Cilgerran",
        "-> place-newcastle-emlyn-castle.html | Castell Castellnewydd Emlyn",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "-> event-the-council-at-aberdyfi.html | Y cyngor yn Aberdyfi, 1216",
    ],
)


# ======================================================================
LONG["castell-prysor"] = dict(
    en=[
        "Castell Prysor stands high in Cwm Prysor, in the parish of Trawsfynydd in Meirionnydd, on the old way through the mountains between Bala and the coast. Here a knob of natural rock was built up with stone into a tall, steep mound, with the ruins of buildings and enclosures around it.[[cite:cb26-gh-prysor,cb26-cadw-prysor]] It is thought to have been a court of the princes of Gwynedd, a llys in the mountains, and the Royal Commission thought the chief forester of the Forest of Snowdon lived here.[[cite:cb26-gh-prysor,cb26-inv-prysor]] After the fall of Llywelyn ap Gruffudd, Edward I himself stayed here, and on 1 July 1284 he wrote a letter from it.[[cite:cb26-gh-prysor]]",
        "|| Stands | In Cwm Prysor, in the parish of Trawsfynydd[[cite:cb26-cadw-prysor,cb26-inv-prysor]]",
        "|| Kind | A stone-built mound and bailey, with a court beside it[[cite:cb26-cadw-prysor,cb26-inv-prysor]]",
        "|| Built by | Probably a Welsh ruler of Gwynedd[[cite:cb26-inv-prysor,cb26-gh-prysor]]",
        "|| Recorded | Edward I wrote a letter from here on 1 July 1284[[cite:cb26-gh-prysor]]",
        "|| Protected | Scheduled monument ME045[[cite:cb26-cadw-prysor]]",
        "## A Mound of Stone",
        "Most castle mounds in Wales are made of earth. Castell Prysor is made of stone. The valley is very stony, and the builders used that stone, mixed with earth, to raise their mound. They faced the outside ‘with stones of about the size of a man’s head in a manner betokening care and design’, as the Royal Commission wrote after its visit on 2 September 1913.[[cite:cb26-inv-prysor]] It found the mound about 25 feet high and about 40 feet across the top, with a low wall of earth and stone running round the edge.[[cite:cb26-inv-prysor]]",
        "Later surveyors saw how it was done. A natural boss of rock stands on a spur above the valley, and it was made into a high, steep-sided mound by a mass of stones set in clay, held in by ‘a massive spiralling wall’.[[cite:cb26-gh-prysor]] Cadw finds the top of the mound some 9 metres above the bailey and 12 metres across. Its sides still show their stone facing in places, though blackthorn hides much of it, and trenches dug across the top long ago have damaged it badly.[[cite:cb26-cadw-prysor]]",
        "Around the mound lie the remains of the court. On the north the Royal Commission found a small raised court, 50 feet by 60, and beyond it a walled enclosure about 70 feet by 30, ‘both of which appear to be coeval with the mound’.[[cite:cb26-inv-prysor]] Cadw records the foundations of rectangular buildings and enclosures to the north-east and west, a bailey that makes use of outcrops of the rock, a bank on its west side and a small pool cut into the rock in its south-west corner.[[cite:cb26-cadw-prysor]]",
        "## A Court in the Mountains",
        "Castell Prysor is ‘thought to have been a princely court, or llys’, in the words of the Royal Commission’s modern record.[[cite:cb26-gh-prysor]] It is one of several places in Meirionnydd where a court stands beside a castle mound, as at Crogen and at Rug. At Abergwyngregyn, on the coast of Arllechwedd, a court of the 13th century has been dug at the foot of just such a mound.[[cite:cb26-gh-prysor]] The princes of Gwynedd moved from court to court through their lands, and the courts of the mountain commotes were as much a part of their rule as the great halls by the sea.",
        "The Royal Commission of 1921 gave the place a special role. The district of Prysor was part of the Forest of Snowdon, the great royal forest of the princes, and ‘doubtless the chief forester resided at the Castle’.[[cite:cb26-inv-prysor]] The castle kept the forest, and the forest fed the court.",
        "What stood on the top? Thomas Pennant saw ‘the appearance of a round tower’ when he came this way in the 1770s.[[cite:cb26-pennant-prysor]] An old print, Paul Remfry has noted, shows that there was once a stone tower here, now fallen in on itself.[[cite:cb26-gh-prysor]] The Gatehouse record suggests it may have been a round tower of stone bonded with clay, probably of the 13th century.[[cite:cb26-gh-prysor]]",
        "## Pennant’s Visit",
        "Pennant left the best early description. After a night at Rhiw Goch he rode ‘a few miles to Castell Prysor, a very singular little fort, placed in a pass between the hills, on a natural round rock, appearing, at first sight, like the artificial mounts we had before observed. Around its summit had been the wall, whose remains are visible in several places; and in one is the appearance of a round tower; the facings are very regular, but the work is destitute of mortar.’ He added: ‘Around its base are the foundations of several buildings, which were placed there to enjoy its protection.’[[cite:cb26-pennant-prysor]]",
        "Pennant took the name to mean a castle made in haste, too quickly for mortar. His editor, John Rhys, thought that explanation ‘harmless, but not likely to be correct; more probably prys has something to do with woods or thickets’.[[cite:cb26-pennant-prysor]] Earlier writers had thought the place Roman. Edward Lhuyd, about 1695, guessed that both Carndochan and ‘such another (but much less) in Trawsvynydd parish, call’d Castell Prysor’ were built by the Romans, though ‘nothing certain can be affirmed therein’.[[cite:cb26-inv-lhuyd]] Samuel Lewis repeated that urns and coins had been found near it.[[cite:g23-lewis-trawsfynydd]] Modern scholars see it differently. Frances Lynch wrote that it is ‘obviously an earlier Welsh castle’.[[cite:cb26-gh-prysor]]",
        "## Ardudwy and Tomen y Mur",
        "Cwm Prysor lies in the commote of Ardudwy, the land that runs from the Vale of Ffestiniog to the Mawddach. J. E. Lloyd wrote that it was chiefly moor and mountain, ‘a nurturer of warriors’, and that within it lay Harlech and Mur y Castell, where the Mabinogi places the court of Lleu.[[cite:ysg-lloyd-ardudwy]] Mur y Castell is the old Roman fort now called Tomen y Mur, a few miles to the west, where the Roman roads called Sarn Helen met.[[cite:g43-lloyd-roads]]",
        "In 1095 William Rufus led a great army into North Wales, and ‘About 1st November the whole force assembled at Mur y Castell in northern Ardudwy’. The Cymry had moved their cattle and goods to safety in Môn and Eryri and ‘were now harassing the invaders by a succession of ambushes’. Rufus went back to Chester without checking the storm at all.[[cite:cb26-lloyd-1095]] The Royal Commission thought Castell Prysor was probably built by a Welsh ruler, perhaps Gruffudd ap Cynan, as a reply to the mound that Rufus’s men threw up at Tomen y Mur.[[cite:cb26-inv-prysor]] An old road called Ffordd Elen runs past the farms of Dol-belydr, Dol-ddinas and Bryn-celynog and near Castell Prysor, ‘most probably the direct route to that mound-castle’ from the Roman road.[[cite:cb26-inv-prysor]]",
        "## The Princes of Gwynedd",
        "In the 12th century Ardudwy was held by the house of Owain Gwynedd. After the settlement of about 1175 Meirionnydd, Ardudwy and Eifionydd were kept for Gruffudd and Maredudd, the sons of Cynan ab Owain Gwynedd, and when Gerald of Wales rode through in 1188, Gruffudd ap Cynan was lord of Meirionnydd and Ardudwy.[[cite:ysg-lloyd-cynan]] Llywelyn the Great later gave Meirionnydd and Ardudwy to his own son Gruffudd, and took them back into his own hands in 1221.[[cite:yb-lloyd-1221]] The court in Cwm Prysor stood in the heart of these lands.",
        "## The King at Prysor",
        "After the fall of Llywelyn ap Gruffudd in 1282, Edward I toured his new lands in Wales, and he came to Castell Prysor. A letter he wrote here on 1 July 1284 survives.[[cite:cb26-gh-prysor,gcc-gh-prysor]] The Royal Commission thought it was probably the castle called ‘Sinadon’, that is, Snowdon, in the English records.[[cite:cb26-inv-prysor]]",
        "The forest outlived the court. In 1590 a commission of the Exchequer marked out the bounds of the old Welsh holding of Tir Male against ‘the ffrith or forest of Pryssor’. The jurors walked the line along hedges, streams and old stone walls, and one stretch ran ‘along y Sarn Brisor over against the castle of Prisor’.[[cite:cb26-inv-prysor]] Three centuries after the princes, the castle was still a landmark of the valley.",
        "## Castell Prysor Today",
        "Castell Prysor is protected by law as a scheduled monument, and Cadw counts it of national importance for what it can tell about medieval settlement and defence.[[cite:cb26-cadw-prysor]] It stands on private farmland in Cwm Prysor, east of Trawsfynydd. The stone mound still rises above the valley floor, with the ruins of the court about it, a reminder that the princes of Gwynedd ruled from the mountains as well as from the sea.",
        "## More to Read",
        "-> place-gwynedd-commote-courts.html | The commote courts of Gwynedd",
        "-> place-tomenymur.html | Tomen y Mur",
        "-> place-carndochan-castle.html | Castell Carndochan",
        "-> town-trawsfynydd.html | Trawsfynydd",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
    ],
    cy=[
        "Saif Castell Prysor yn uchel yng Nghwm Prysor, ym mhlwyf Trawsfynydd ym Meirionnydd, ar yr hen ffordd drwy’r mynyddoedd rhwng y Bala a’r arfordir. Yma codwyd crug o graig naturiol â cherrig yn domen dal, serth, ag olion adeiladau a llociau o’i chwmpas.[[cite:cb26-gh-prysor,cb26-cadw-prysor]] Credir mai llys tywysogion Gwynedd ydoedd, llys yn y mynyddoedd, a chredai’r Comisiwn Brenhinol mai yma y trigai prif fforestwr Fforest Eryri.[[cite:cb26-gh-prysor,cb26-inv-prysor]] Wedi cwymp Llywelyn ap Gruffudd, arhosodd Edward I ei hun yma, ac ar 1 Gorffennaf 1284 ysgrifennodd lythyr oddi yno.[[cite:cb26-gh-prysor]]",
        "|| Saif | Yng Nghwm Prysor, ym mhlwyf Trawsfynydd[[cite:cb26-cadw-prysor,cb26-inv-prysor]]",
        "|| Math | Tomen a beili o gerrig, â llys wrth ei hymyl[[cite:cb26-cadw-prysor,cb26-inv-prysor]]",
        "|| Codwyd gan | Un o reolwyr Cymreig Gwynedd yn ôl pob tebyg[[cite:cb26-inv-prysor,cb26-gh-prysor]]",
        "|| Cofnodwyd | Ysgrifennodd Edward I lythyr oddi yma ar 1 Gorffennaf 1284[[cite:cb26-gh-prysor]]",
        "|| Gwarchodaeth | Heneb gofrestredig ME045[[cite:cb26-cadw-prysor]]",
        "## Tomen o Gerrig",
        "O bridd y gwnaed y rhan fwyaf o domenni castell yng Nghymru. O gerrig y gwnaed Castell Prysor. Mae’r cwm yn garegog iawn, a defnyddiodd yr adeiladwyr y cerrig hynny, yn gymysg â phridd, i godi eu tomen. Wynebasant y tu allan ‘â cherrig tua maint pen dyn mewn modd sy’n dangos gofal a chynllun’, fel yr ysgrifennodd y Comisiwn Brenhinol wedi ei ymweliad ar 2 Medi 1913.[[cite:cb26-inv-prysor]] Cafodd y domen tua 25 troedfedd o uchder a thua 40 troedfedd ar draws ei phen, â mur isel o bridd a cherrig yn rhedeg o amgylch yr ymyl.[[cite:cb26-inv-prysor]]",
        "Gwelodd arolygwyr diweddarach sut y gwnaed hyn. Saif crug naturiol o graig ar drwyn uwchben y cwm, a gwnaed ef yn domen uchel, serth drwy lwyth o gerrig wedi’u gosod mewn clai, a ddelir gan ‘fur troellog anferth’.[[cite:cb26-gh-prysor]] Mae Cadw yn cael pen y domen tua 9 metr uwchben y beili a 12 metr ar draws. Mae ei hochrau’n dal i ddangos eu hwyneb carreg mewn mannau, er bod drain duon yn cuddio llawer ohono, ac mae ffosydd a gloddiwyd ar draws y pen ers talwm wedi ei difrodi’n ddrwg.[[cite:cb26-cadw-prysor]]",
        "O amgylch y domen gorwedd olion y llys. Ar y gogledd cafodd y Comisiwn Brenhinol gwrt bach wedi’i godi, 50 troedfedd wrth 60, a thu hwnt iddo gae â mur tua 70 troedfedd wrth 30, ‘y ddau, mae’n ymddangos, yn gyfoes â’r domen’.[[cite:cb26-inv-prysor]] Mae Cadw yn cofnodi sylfeini adeiladau petryal a llociau i’r gogledd-ddwyrain ac i’r gorllewin, beili sy’n defnyddio brigiadau’r graig, clawdd ar ei ochr orllewinol a phwll bach wedi’i naddu o’r graig yn ei gornel dde-orllewinol.[[cite:cb26-cadw-prysor]]",
        "## Llys yn y Mynyddoedd",
        "‘Credir mai llys tywysogaidd ydoedd’, yng ngeiriau cofnod modern y Comisiwn Brenhinol.[[cite:cb26-gh-prysor]] Mae’n un o sawl lle ym Meirionnydd lle saif llys wrth domen castell, fel yng Nghrogen ac yn y Rug. Yn Abergwyngregyn, ar arfordir Arllechwedd, cloddiwyd llys o’r 13eg ganrif wrth droed tomen o’r fath.[[cite:cb26-gh-prysor]] Symudai tywysogion Gwynedd o lys i lys drwy eu tiroedd, ac roedd llysoedd cymydau’r mynydd yn gymaint rhan o’u llywodraeth â’r neuaddau mawr ger y môr.",
        "Rhoddodd y Comisiwn Brenhinol yn 1921 swyddogaeth arbennig i’r lle. Roedd ardal Prysor yn rhan o Fforest Eryri, fforest frenhinol fawr y tywysogion, ac ‘yn ddiau trigai’r prif fforestwr yn y castell’.[[cite:cb26-inv-prysor]] Cadwai’r castell y fforest, a bwydai’r fforest y llys.",
        "Beth a safai ar y pen? Gwelodd Thomas Pennant ‘olwg tŵr crwn’ pan ddaeth y ffordd hon yn y 1770au.[[cite:cb26-pennant-prysor]] Mae hen brint, fel y nododd Paul Remfry, yn dangos bod tŵr carreg yma unwaith, wedi syrthio i mewn arno’i hun bellach.[[cite:cb26-gh-prysor]] Mae cofnod Gatehouse yn awgrymu efallai mai tŵr crwn o gerrig wedi’u rhwymo â chlai ydoedd, o’r 13eg ganrif yn ôl pob tebyg.[[cite:cb26-gh-prysor]]",
        "## Ymweliad Pennant",
        "Gadawodd Pennant y disgrifiad cynnar gorau. Wedi noson yn Rhiw Goch marchogodd ‘ychydig filltiroedd i Gastell Prysor, caer fach hynod iawn, mewn bwlch rhwng y bryniau, ar graig gron naturiol, sy’n edrych ar yr olwg gyntaf fel y tomenni gwneud a welsom o’r blaen. O amgylch ei chopa bu’r mur, y gwelir ei olion mewn sawl man; ac yn un ohonynt mae golwg tŵr crwn; mae’r wynebau’n rheolaidd iawn, ond nid oes morter yn y gwaith.’ Ychwanegodd: ‘O amgylch ei waelod mae sylfeini sawl adeilad, a godwyd yno i fwynhau ei nawdd.’[[cite:cb26-pennant-prysor]]",
        "Credai Pennant fod yr enw’n golygu castell a godwyd ar frys, yn rhy gyflym i forter. Tybiai ei olygydd, John Rhys, fod yr esboniad hwnnw ‘yn ddiniwed, ond nid yw’n debygol o fod yn gywir; mwy tebygol bod a wnelo prys â choed neu brysgwydd’.[[cite:cb26-pennant-prysor]] Credai awduron cynharach mai Rhufeinig oedd y lle. Tybiai Edward Lhuyd, tua 1695, mai’r Rhufeiniaid a gododd Garndochan a’r ‘un tebyg (ond llawer llai) ym mhlwyf Trawsfynydd, a elwir Castell Prysor’, er ‘na ellir dweud dim sicr am hynny’.[[cite:cb26-inv-lhuyd]] Ailadroddodd Samuel Lewis i wrnau a darnau arian gael eu darganfod gerllaw.[[cite:g23-lewis-trawsfynydd]] Mae ysgolheigion heddiw yn ei weld yn wahanol. Ysgrifennodd Frances Lynch ei bod ‘yn amlwg mai castell Cymreig cynharach ydyw’.[[cite:cb26-gh-prysor]]",
        "## Ardudwy a Thomen y Mur",
        "Saif Cwm Prysor yng nghwmwd Ardudwy, y wlad sy’n ymestyn o Ddyffryn Ffestiniog i’r Fawddach. Ysgrifennodd J. E. Lloyd mai rhostir a mynydd oedd hi gan mwyaf, ‘magwrfa rhyfelwyr’, ac mai ynddi roedd Harlech a Mur y Castell, lle mae’r Mabinogi’n gosod llys Lleu.[[cite:ysg-lloyd-ardudwy]] Mur y Castell yw’r hen gaer Rufeinig a elwir heddiw yn Domen y Mur, ychydig filltiroedd i’r gorllewin, lle cyfarfyddai’r ffyrdd Rhufeinig a elwir Sarn Helen.[[cite:g43-lloyd-roads]]",
        "Yn 1095 arweiniodd Gwilym Goch fyddin fawr i ogledd Cymru, a ‘Tua 1 Tachwedd ymgasglodd yr holl lu ym Mur y Castell yng ngogledd Ardudwy’. Roedd y Cymry wedi symud eu gwartheg a’u heiddo i ddiogelwch ym Môn ac Eryri ac ‘yn awr yn poeni’r goresgynwyr â chyfres o gudd-ymosodiadau’. Aeth Gwilym Goch yn ôl i Gaer heb atal dim ar y storm.[[cite:cb26-lloyd-1095]] Credai’r Comisiwn Brenhinol mai rheolwr Cymreig a gododd Gastell Prysor, Gruffudd ap Cynan efallai, yn ateb i’r domen a gododd gwŷr Gwilym Goch yn Nhomen y Mur.[[cite:cb26-inv-prysor]] Mae hen ffordd a elwir Ffordd Elen yn rhedeg heibio ffermydd Dôl-belydr, Dôl-ddinas a Bryn-celynog a ger Castell Prysor, ‘y ffordd uniongyrchol at y castell tomen hwnnw yn ôl pob tebyg’ o’r ffordd Rufeinig.[[cite:cb26-inv-prysor]]",
        "## Tywysogion Gwynedd",
        "Yn y 12fed ganrif daliwyd Ardudwy gan dŷ Owain Gwynedd. Wedi’r cytundeb tua 1175 cadwyd Meirionnydd, Ardudwy ac Eifionydd i Ruffudd a Maredudd, meibion Cynan ab Owain Gwynedd, a phan farchogodd Gerallt Gymro drwodd yn 1188, Gruffudd ap Cynan oedd arglwydd Meirionnydd ac Ardudwy.[[cite:ysg-lloyd-cynan]] Yn ddiweddarach rhoddodd Llywelyn Fawr Feirionnydd ac Ardudwy i’w fab ei hun Gruffudd, a’u cymryd yn ôl i’w ddwylo ei hun yn 1221.[[cite:yb-lloyd-1221]] Safai’r llys yng Nghwm Prysor yng nghalon y tiroedd hyn.",
        "## Y Brenin ym Mhrysor",
        "Wedi cwymp Llywelyn ap Gruffudd yn 1282, teithiodd Edward I ei diroedd newydd yng Nghymru, a daeth i Gastell Prysor. Mae llythyr a ysgrifennodd yma ar 1 Gorffennaf 1284 wedi goroesi.[[cite:cb26-gh-prysor,gcc-gh-prysor]] Credai’r Comisiwn Brenhinol mai hwn, yn ôl pob tebyg, oedd y castell a elwir ‘Sinadon’, sef Snowdon, yng nghofnodion Lloegr.[[cite:cb26-inv-prysor]]",
        "Goroesodd y fforest y llys. Yn 1590 nododd comisiwn o’r Siecr ffiniau hen ddaliad Cymreig Tir Male yn erbyn ‘ffridd neu fforest Prysor’. Cerddodd y rheithwyr y llinell ar hyd cloddiau, nentydd a hen furiau cerrig, ac roedd un darn yn rhedeg ‘ar hyd y Sarn Brisor gyferbyn â chastell Prisor’.[[cite:cb26-inv-prysor]] Dair canrif wedi’r tywysogion, roedd y castell yn dal yn nod tir yn y cwm.",
        "## Castell Prysor Heddiw",
        "Gwarchodir Castell Prysor gan y gyfraith yn heneb gofrestredig, ac mae Cadw yn ei gyfrif o bwysigrwydd cenedlaethol am yr hyn y gall ei ddweud am anheddu ac amddiffyn yn yr Oesoedd Canol.[[cite:cb26-cadw-prysor]] Saif ar dir fferm preifat yng Nghwm Prysor, i’r dwyrain o Drawsfynydd. Mae’r domen garreg yn dal i godi uwchben llawr y cwm, ag olion y llys o’i chwmpas, yn atgof bod tywysogion Gwynedd yn llywodraethu o’r mynyddoedd yn ogystal ag o lan y môr.",
        "## Rhagor i’w Ddarllen",
        "-> place-gwynedd-commote-courts.html | Llysoedd cymydau Gwynedd",
        "-> place-tomenymur.html | Tomen y Mur",
        "-> place-carndochan-castle.html | Castell Carndochan",
        "-> town-trawsfynydd.html | Trawsfynydd",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
    ],
)


# ======================================================================
LONG["castell-y-blaidd"] = dict(
    en=[
        "Castell y Blaidd, ‘the castle of the wolf’, is a great horseshoe of bank and ditch high on the hills of Maelienydd, in the parish of Llanbadarn Fynydd in Radnorshire. It stands unusually high, near a pass where several old tracks still meet.[[cite:cb26-gh-blaidd,cb26-cadw-blaidd]] No chronicle names it, and no one knows for certain who raised it. But Jonathan Williams, the historian of Radnorshire, wrote that it bears the name of Blaidd, an early lord of this district under the prince of Maelienydd, and that from Blaidd came a line of Welsh lords who fought for these hills.[[cite:cb26-williams-blaidd]]",
        "|| Stands | In the parish of Llanbadarn Fynydd, Radnorshire[[cite:cb26-cadw-blaidd,cb26-williams-blaidd]]",
        "|| Kind | A strong horseshoe-shaped earthwork, bank, ditch and counterscarp[[cite:cb26-cadw-blaidd,cb26-gh-blaidd]]",
        "|| Size | About 45 by 30 metres inside[[cite:cb26-cadw-blaidd]]",
        "|| Named for | Blaidd, lord of the district, as Jonathan Williams wrote[[cite:cb26-williams-blaidd]]",
        "|| Protected | Scheduled monument RD102[[cite:cb26-cadw-blaidd]]",
        "## The Earthwork on the Hill",
        "Castell y Blaidd lies at the south-west end of a knoll that stands out above the country around, with the ground dropping away to the south.[[cite:cb26-cadw-blaidd]] Its builders cut a ditch and threw up a great bank inside it, with a smaller bank, a counterscarp, on the outer lip of the ditch. Together they make a horseshoe about 45 metres from north-west to south-east and about 30 metres across inside.[[cite:cb26-cadw-blaidd]]",
        "The bank is still strong. Cadw finds it standing up to about 4 metres above the bottom of the ditch, and the ditch itself is about a metre to a metre and a half deep. The counterscarp is clearest on the north-east side.[[cite:cb26-cadw-blaidd]] Helen Burnham, writing in 1995, called it ‘a strong ringwork, presumably of Norman date, although no reference to it survives’.[[cite:cb26-gh-blaidd]] The Clwyd-Powys Archaeological Trust and the Royal Commission record it as an enclosure about 55 metres by 35, open to the north-west.[[cite:cb26-gh-blaidd]]",
        "That opening is the riddle of the place. For about 17 metres on the north-west there is no bank and no ditch. Air photographs suggest the defences may once have run there too.[[cite:cb26-cadw-blaidd]] Burnham thought the gap meant the work was never finished, or else that it was pulled down.[[cite:cb26-gh-blaidd]] Below the path that passes the site are traces of a small settlement with little enclosures. They may be the remains of a medieval shepherds’ settlement, or they may be older.[[cite:cb26-gh-blaidd]]",
        "## Prehistoric or Medieval?",
        "The experts do not agree on the age of Castell y Blaidd. Cadw says only that it is ‘likely to be later prehistoric or medieval’, and it ranks the site of national importance either way, for what it can still tell about the people who built and used it.[[cite:cb26-cadw-blaidd]] Burnham took it for a Norman ringwork. The castle historian Paul Remfry thinks it a castle of the early 13th century, left unfinished when its builders chose the better site at Tinboeth instead.[[cite:cb26-gh-blaidd]]",
        "Jonathan Williams, writing about 1818, saw it differently. The hills of this parish, he wrote, were themselves ‘a chain of natural fortifications’, so the people here had little need to raise mounds. ‘There is, however, one large tumulus, bearing at present the denomination of Castell-y-Blaidd, i.e., the castle of Blaidd, the original proprietor, who was the regulus of this district, subject to his superior lord or prince.’[[cite:cb26-williams-blaidd]] A regulus is a little king: the lord of one district under the prince of the whole land.",
        "## Blaidd and His Line",
        "Williams placed Castell y Blaidd on the left of the road from Llanbadarn Fynydd to Llanfihangel Bugeildy, nearly halfway between the two.[[cite:cb26-williams-blaidd]] He wrote that Blaidd lived in the age of Brochwel Ysgythrog, lord of Pengwern, and fought beside him after the destruction of the monastery of Bangor, which Williams dated to AD 617.[[cite:cb26-williams-blaidd]] That is how Williams told it, and he called Blaidd ‘the constructor of Castell-y-Blaidd’.",
        "Williams traced Blaidd’s descendants down to three men of the 12th century: Rhirid, his son Madog, and Madog’s son Meurig. Rhirid, he wrote, was first cousin and general to Madog ap Maredudd, the prince of Powys.[[cite:cb26-williams-blaidd]] And Meurig, he wrote, ‘was slain in battle by Roger Mortimer’, at the battle of Buddugre in 1144.[[cite:cb26-williams-blaidd]]",
        "The chronicle of the princes remembers this Meurig. Brut y Tywysogion, in its entry for 1145, records the death of ‘Meurug, son of Madog, son of Rhirid, who was called Meurug Tybodiad’. In the same year, it records, Maredudd ap Madog ab Idnerth was killed by Hugh de Mortimer.[[cite:cb26-brut-1145]] Both were Welsh lords of the hill country between Wye and Severn, and both fell in the same year.",
        "## The Cantref of Maelienydd",
        "Castell y Blaidd stands in Maelienydd, one of the cantrefi of the hill country between the Wye and the Severn. J. E. Lloyd described it as ‘extending from the Teme to Radnor Forest and the neighbourhood of Llandrindod’. ‘The Ieithon was its principal river, winding its way south through miles of gorse-clad moor and upland pasture.’[[cite:cb26-lloyd-maelienydd]]",
        "The cantref had three commotes, each named from its chief royal court. Rhiwlallt lay along the Lug. Dinieithon was the southern part, and its ‘din’, its fort, was no doubt Cefnllys. Buddugre was the northern part, named from its ‘Hill of Victory’ on the banks of the Ieithon.[[cite:cb26-lloyd-maelienydd]] Llanbadarn Fynydd lies on the upper Ieithon, so Castell y Blaidd stood in the northern commote, the very land where Williams set Meurig’s last battle.[[cite:cb26-lloyd-maelienydd,cb26-lewis-llanbadarn,cb26-williams-blaidd]] Lloyd added that the name Maelienydd comes from a man’s name, Mailgen.[[cite:cb26-lloyd-maelienydd]]",
        "## The Princes of Maelienydd",
        "The princes of Maelienydd came from the family of Elystan Glodrydd, whose lands were Builth and the country between Wye and Severn, through Madog ab Idnerth, who died in 1140. In Lloyd’s words, ‘from it, through Madog ab Idnerth, sprang the later princes of Maelienydd and of Elfael’.[[cite:q0312e-lloyd-family]] The years after Madog’s death were hard. His sons Hywel and Cadwgan were slain in 1142, and in 1144 Hugh Mortimer won back Maelienydd and Elfael. Another son, Maredudd, fell in 1146.[[cite:q0312e-lloyd-family]]",
        "Yet the family endured. ‘The remaining two, Cadwallon and Einion, lived to rule over Maelienydd and Elfael respectively.’[[cite:q0312e-lloyd-family]] In 1165 Cadwallon ap Madog and his brother Einion Clud came from the lands between the upper Wye and Severn to join Owain Gwynedd’s great muster at Corwen.[[cite:q0312e-lloyd-family]] Cadwallon of Maelienydd was a first cousin of the Lord Rhys, and he stood with him among the princes of the hill country.[[cite:cb13-lloyd-maelienydd]]",
        "In 1176 the abbey of Cwm Hir was truly founded in Maelienydd, a daughter house of Whitland, ‘hidden in a mountain glen in Maelienydd’.[[cite:cb13-lloyd-maelienydd]] An earlier foundation, in 1143, had come to nothing.[[cite:cb13-lloyd-maelienydd]] The monks of Cwm Hir, like the shepherds below Castell y Blaidd, lived from these same uplands of moor and pasture.[[cite:cb26-lloyd-maelienydd,cb26-gh-blaidd]]",
        "## The Parish of Llanbadarn Fynydd",
        "Samuel Lewis, in 1849, found Llanbadarn Fynydd a parish of 610 people (from the census of 1841) in the hundred of Knighton, 10 miles south of Newtown, on the banks of the Ieithon in a mountainous district.[[cite:cb26-lewis-llanbadarn]] ‘The mountains, notwithstanding their appearance of barrenness, afford pasturage to numerous flocks of sheep’, he wrote, and there was a good inn on the road from Builth to Newtown.[[cite:cb26-lewis-llanbadarn]]",
        "The church is dedicated to St Padarn, who gives the parish its name, and Lewis found it a building of nave and chancel. He also noted a well called Ffynnon Ddewi, David’s well.[[cite:cb26-lewis-llanbadarn]] Williams knew of another, a sulphur spring called Ffynnon Dafydd y Gof.[[cite:cb26-williams-blaidd]]",
        "Williams also recorded that about a century before he wrote, Cymraeg (Welsh) was generally spoken in the parish and used in the services of the church.[[cite:cb26-williams-blaidd]] The hills where Blaidd’s castle stands were a Cymraeg-speaking land for many centuries after the princes of Maelienydd were gone.",
        "## Castell y Blaidd Today",
        "Castell y Blaidd is a scheduled monument, protected by law, and Cadw counts it of national importance.[[cite:cb26-cadw-blaidd]] It stands on high hill ground near the old pass, and from the bank there are wide views on every side but the east and north-east.[[cite:cb26-gh-blaidd]] Whether it was raised by a Welsh lord, as Williams believed, or begun and left in the wars of the 13th century, the wolf’s castle still keeps watch over the old tracks of Maelienydd.",
        "## Read More",
        "-> place-cwmhir.html | Cwm Hir Abbey",
        "-> place-cefnllys-castle.html | Cefnllys Castle",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
    ],
    cy=[
        "Mae Castell y Blaidd yn bedol fawr o glawdd a ffos yn uchel ar fryniau Maelienydd, ym mhlwyf Llanbadarn Fynydd yn Sir Faesyfed. Saif yn anarferol o uchel, ger bwlch lle mae sawl hen lwybr yn cwrdd o hyd.[[cite:cb26-gh-blaidd,cb26-cadw-blaidd]] Nid yw’r un cronicl yn ei enwi, ac ni ŵyr neb i sicrwydd pwy a’i cododd. Ond ysgrifennodd Jonathan Williams, hanesydd Sir Faesyfed, ei fod yn dwyn enw Blaidd, un o arglwyddi cynnar yr ardal hon dan dywysog Maelienydd, ac mai o Flaidd y daeth llinach o arglwyddi Cymreig a ymladdodd dros y bryniau hyn.[[cite:cb26-williams-blaidd]]",
        "|| Saif | Ym mhlwyf Llanbadarn Fynydd, Sir Faesyfed[[cite:cb26-cadw-blaidd,cb26-williams-blaidd]]",
        "|| Math | Gwrthglawdd cryf ar ffurf pedol, clawdd, ffos a gwrthsgarp[[cite:cb26-cadw-blaidd,cb26-gh-blaidd]]",
        "|| Maint | Tua 45 wrth 30 metr oddi mewn[[cite:cb26-cadw-blaidd]]",
        "|| Enwyd ar ôl | Blaidd, arglwydd yr ardal, fel yr ysgrifennodd Jonathan Williams[[cite:cb26-williams-blaidd]]",
        "|| Gwarchodaeth | Heneb gofrestredig RD102[[cite:cb26-cadw-blaidd]]",
        "## Y Gwrthglawdd ar y Bryn",
        "Saif Castell y Blaidd ym mhen de-orllewinol bryncyn sy’n amlwg uwchben y wlad o’i amgylch, â’r tir yn disgyn i’r de.[[cite:cb26-cadw-blaidd]] Torrodd ei adeiladwyr ffos a chodi clawdd mawr y tu mewn iddi, â chlawdd llai, gwrthsgarp, ar fin allanol y ffos. Gyda’i gilydd gwnânt bedol tua 45 metr o’r gogledd-orllewin i’r de-ddwyrain a thua 30 metr ar draws oddi mewn.[[cite:cb26-cadw-blaidd]]",
        "Mae’r clawdd yn gryf o hyd. Mae Cadw yn ei gael yn sefyll hyd at tua 4 metr uwchben gwaelod y ffos, a’r ffos ei hun tua metr i fetr a hanner o ddyfnder. Mae’r gwrthsgarp gliriaf ar yr ochr ogledd-ddwyreiniol.[[cite:cb26-cadw-blaidd]] Galwodd Helen Burnham, yn ysgrifennu yn 1995, ef yn ‘gylchfur cryf, o gyfnod y Normaniaid yn ôl pob tebyg, er nad oes cyfeiriad ato wedi goroesi’.[[cite:cb26-gh-blaidd]] Mae Ymddiriedolaeth Archaeolegol Clwyd-Powys a’r Comisiwn Brenhinol yn ei gofnodi’n glostir tua 55 metr wrth 35, yn agored i’r gogledd-orllewin.[[cite:cb26-gh-blaidd]]",
        "Y bwlch hwnnw yw dirgelwch y lle. Am tua 17 metr ar y gogledd-orllewin nid oes na chlawdd na ffos. Mae awyrluniau’n awgrymu efallai fod yr amddiffynfeydd yn rhedeg yno hefyd unwaith.[[cite:cb26-cadw-blaidd]] Tybiai Burnham fod y bwlch yn golygu na orffennwyd y gwaith erioed, neu iddo gael ei dynnu i lawr.[[cite:cb26-gh-blaidd]] Islaw’r llwybr sy’n mynd heibio i’r safle mae olion anheddiad bach â llociau bychain. Gallant fod yn olion anheddiad bugeiliaid o’r Oesoedd Canol, neu gallant fod yn hŷn.[[cite:cb26-gh-blaidd]]",
        "## Cynhanesyddol neu Ganoloesol?",
        "Nid yw’r arbenigwyr yn cytuno ar oed Castell y Blaidd. Dywed Cadw yn unig ei fod ‘o ddiwedd y cyfnod cynhanesyddol neu o’r Oesoedd Canol yn ôl pob tebyg’, ac mae’n cyfrif y safle o bwysigrwydd cenedlaethol y naill ffordd neu’r llall, am yr hyn y gall ei ddweud o hyd am y bobl a’i cododd ac a’i defnyddiodd.[[cite:cb26-cadw-blaidd]] Credai Burnham mai cylchfur Normanaidd ydoedd. Tybia hanesydd y cestyll Paul Remfry mai castell o ddechrau’r 13eg ganrif ydyw, a adawyd heb ei orffen pan ddewisodd ei adeiladwyr y safle gwell yn Nhinboeth yn ei le.[[cite:cb26-gh-blaidd]]",
        "Gwelai Jonathan Williams, yn ysgrifennu tua 1818, bethau’n wahanol. Roedd bryniau’r plwyf hwn, meddai, eu hunain yn ‘gadwyn o amddiffynfeydd naturiol’, felly nid oedd angen mawr i’r bobl yma godi twmpathau. ‘Mae yno, fodd bynnag, un twmpath mawr, a elwir heddiw yn Gastell y Blaidd, sef castell Blaidd, y perchennog gwreiddiol, a oedd yn rhaglaw’r ardal hon, dan ei arglwydd neu ei dywysog.’[[cite:cb26-williams-blaidd]] Brenin bach yw ystyr ‘regulus’, gair Williams: arglwydd un ardal dan dywysog y wlad gyfan.",
        "## Blaidd a’i Linach",
        "Gosododd Williams Gastell y Blaidd ar y chwith i’r ffordd o Lanbadarn Fynydd i Lanfihangel Bugeildy, bron hanner ffordd rhwng y ddau.[[cite:cb26-williams-blaidd]] Ysgrifennodd fod Blaidd yn byw yn oes Brochwel Ysgythrog, arglwydd Pengwern, ac iddo ymladd wrth ei ochr wedi dinistrio mynachlog Bangor, a ddyddiodd Williams i 617 OC.[[cite:cb26-williams-blaidd]] Felly yr adroddodd Williams yr hanes, a galwodd Flaidd yn ‘adeiladydd Castell y Blaidd’.",
        "Olrheiniodd Williams ddisgynyddion Blaidd i lawr i dri gŵr o’r 12fed ganrif: Rhirid, ei fab Madog, a Meurig fab Madog. Roedd Rhirid, meddai, yn gefnder ac yn gadfridog i Fadog ap Maredudd, tywysog Powys.[[cite:cb26-williams-blaidd]] A Meurig, meddai, a ‘laddwyd mewn brwydr gan Roger Mortimer’, ym mrwydr Buddugre yn 1144.[[cite:cb26-williams-blaidd]]",
        "Mae cronicl y tywysogion yn cofio’r Meurig hwn. Mae Brut y Tywysogion, yn ei gofnod am 1145, yn nodi marwolaeth ‘Meurig ap Madog ap Rhirid, yr hwn a elwid Meurig Tybodiad’. Yn yr un flwyddyn, meddai, lladdwyd Maredudd ap Madog ab Idnerth gan Hu o Mortymer.[[cite:cb26-brut-1145]] Arglwyddi Cymreig bryndir Rhwng Gwy a Hafren oedd y ddau, a syrthiodd y ddau yn yr un flwyddyn.",
        "## Cantref Maelienydd",
        "Saif Castell y Blaidd ym Maelienydd, un o gantrefi’r bryndir rhwng Gwy a Hafren. Disgrifiodd J. E. Lloyd ef ‘yn ymestyn o afon Tefeidiad i Fforest Clud a chyffiniau Llandrindod’. ‘Ieithon oedd ei phrif afon, yn ymdroelli tua’r de drwy filltiroedd o rostir eithinog a phorfa ucheldir.’[[cite:cb26-lloyd-maelienydd]]",
        "Roedd gan y cantref dri chwmwd, pob un wedi’i enwi o’i brif lys brenhinol. Gorweddai Rhiwlallt ar hyd afon Llugwy. Dinieithon oedd y rhan ddeheuol, a’i ‘din’, ei gaer, yn ddiau oedd Cefnllys. Buddugre oedd y rhan ogleddol, a enwyd o’i ‘Bryn Buddugoliaeth’ ar lannau Ieithon.[[cite:cb26-lloyd-maelienydd]] Saif Llanbadarn Fynydd ar flaenau Ieithon, felly safai Castell y Blaidd yn y cwmwd gogleddol, yr union wlad lle gosododd Williams frwydr olaf Meurig.[[cite:cb26-lloyd-maelienydd,cb26-lewis-llanbadarn,cb26-williams-blaidd]] Ychwanegodd Lloyd fod yr enw Maelienydd yn dod o enw gŵr, Mailgen.[[cite:cb26-lloyd-maelienydd]]",
        "## Tywysogion Maelienydd",
        "Disgynnai tywysogion Maelienydd o deulu Elystan Glodrydd, a’i diroedd ym Muellt a Rhwng Gwy a Hafren, drwy Fadog ab Idnerth, a fu farw yn 1140. Yng ngeiriau Lloyd, ohono ‘trwy Fadog ab Idnerth, y daeth tywysogion diweddarach Maelienydd ac Elfael’.[[cite:q0312e-lloyd-family]] Roedd y blynyddoedd wedi marw Madog yn rhai caled. Lladdwyd ei feibion Hywel a Chadwgan yn 1142, ac yn 1144 adenillodd Hugh Mortimer Faelienydd ac Elfael. Syrthiodd mab arall, Maredudd, yn 1146.[[cite:q0312e-lloyd-family]]",
        "Ond parhaodd y teulu. ‘Bu’r ddau arall, Cadwallon ac Einion, fyw i lywodraethu Maelienydd ac Elfael.’[[cite:q0312e-lloyd-family]] Yn 1165 daeth Cadwallon ap Madog a’i frawd Einion Clud o’r tiroedd rhwng blaenau Gwy a Hafren i ymuno â llu mawr Owain Gwynedd yng Nghorwen.[[cite:q0312e-lloyd-family]] Roedd Cadwallon o Faelienydd yn gefnder i’r Arglwydd Rhys, a safai gydag ef ymhlith tywysogion y bryndir.[[cite:cb13-lloyd-maelienydd]]",
        "Yn 1176 sefydlwyd abaty Cwm-hir o ddifrif ym Maelienydd, merch-dŷ i’r Hendy-gwyn, ‘ynghudd mewn glyn mynyddig ym Maelienydd’.[[cite:cb13-lloyd-maelienydd]] Methodd sefydliad cynharach, yn 1143.[[cite:cb13-lloyd-maelienydd]] Fel y bugeiliaid islaw Castell y Blaidd, o’r un ucheldir o rostir a phorfa y bu mynaich Cwm-hir yn byw.[[cite:cb26-lloyd-maelienydd,cb26-gh-blaidd]]",
        "## Plwyf Llanbadarn Fynydd",
        "Yn 1849 cafodd Samuel Lewis Lanbadarn Fynydd yn blwyf o 610 o bobl (yn ôl cyfrifiad 1841) yng nghantref Trefyclo, 10 milltir i’r de o’r Drenewydd, ar lannau Ieithon mewn ardal fynyddig.[[cite:cb26-lewis-llanbadarn]] ‘Er eu golwg ddiffrwyth, mae’r mynyddoedd yn rhoi porfa i ddiadellau niferus o ddefaid’, ysgrifennodd, ac roedd tafarn dda ar y ffordd o Lanfair-ym-Muallt i’r Drenewydd.[[cite:cb26-lewis-llanbadarn]]",
        "Cysegrwyd yr eglwys i Sant Padarn, sy’n rhoi ei enw i’r plwyf, a chafodd Lewis hi’n adeilad o gorff a changell. Nododd hefyd ffynnon a elwir Ffynnon Ddewi.[[cite:cb26-lewis-llanbadarn]] Gwyddai Williams am un arall, ffynnon sylffwr o’r enw Ffynnon Dafydd y Gof.[[cite:cb26-williams-blaidd]]",
        "Cofnododd Williams hefyd fod Cymraeg, tua chanrif cyn iddo ysgrifennu, yn cael ei siarad yn gyffredinol yn y plwyf a’i defnyddio yng ngwasanaethau’r eglwys.[[cite:cb26-williams-blaidd]] Bu’r bryniau lle saif castell Blaidd yn wlad Gymraeg am ganrifoedd lawer wedi i dywysogion Maelienydd fynd.",
        "## Castell y Blaidd Heddiw",
        "Mae Castell y Blaidd yn heneb gofrestredig, wedi’i gwarchod gan y gyfraith, ac mae Cadw yn ei gyfrif o bwysigrwydd cenedlaethol.[[cite:cb26-cadw-blaidd]] Saif ar dir uchel y bryn ger yr hen fwlch, ac o’r clawdd mae golygfeydd eang i bob cyfeiriad ond y dwyrain a’r gogledd-ddwyrain.[[cite:cb26-gh-blaidd]] Pa un ai arglwydd Cymreig a’i cododd, fel y credai Williams, neu iddo gael ei ddechrau a’i adael yn rhyfeloedd y 13eg ganrif, mae castell y blaidd yn dal i wylio dros hen lwybrau Maelienydd.",
        "## Rhagor i’w Ddarllen",
        "-> place-cwmhir.html | Abaty Cwm-hir",
        "-> place-cefnllys-castle.html | Castell Cefnllys",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
    ],
)


# ======================================================================
PLACES = [
    ("castell-meurig", "Castell Meurig", "Castell Meurig", "medieval", 51.93145, -3.87881, "by 1203", "castle", "",
     "The castle mound of Llangadog above the Sawdde, fought over by the sons and grandsons of the Lord Rhys in 1203–1209.",
     "Tomen gastell Llangadog uwchlaw Sawdde, yr ymladdodd meibion ac wyrion yr Arglwydd Rhys drosti yn 1203–1209."),
    ("castell-pencader", "Castell Pencader", "Castell Pencader", "medieval", 52.00248, -4.26712, "1145", "castle", "",
     "The castle mound in Pencader, where the old man of Pencader answered Henry II.",
     "Y domen gastell ym Mhencader, lle atebodd hen ŵr Pencader Harri II."),
    ("castell-nonni", "Castell Nonni", "Castell Nonni", "medieval", 52.03666, -4.19582, "medieval", "castle", "",
     "A small castle mound on the farm of Maes Nonni in Llanllwni, above the Teifi in Cantref Mawr.",
     "Tomen gastell fach ar fferm Maes Nonni yn Llanllwni, uwchben Teifi yn y Cantref Mawr."),
    ("castell-nant-y-garan", "Castell Nant y Garan", "Castell Nant y Garan", "medieval", 52.05358, -4.37898, "medieval", "castle", "",
     "A round castle mound in a wet moat near Llanfair Orllwyn, in the Teifi valley of southern Ceredigion.",
     "Tomen gastell gron mewn ffos wlyb ger Llanfair Orllwyn, yn nyffryn Teifi yn ne Ceredigion."),
    ("castell-pistog", "Castell Pistog", "Castell Pistog", "medieval", 52.03811, -4.3597, "medieval", "castle", "",
     "A tall castle mound in its ditch beside the old church of Bangor Teifi in Ceredigion.",
     "Tomen gastell dal yn ei ffos wrth hen eglwys Bangor Teifi yng Ngheredigion."),
    ("castell-prysor", "Castell Prysor", "Castell Prysor", "medieval", 52.91489, -3.84871, "13th century", "castle", "",
     "A stone-built mound in Cwm Prysor, thought to have been a court of the princes of Gwynedd, where Edward I wrote a letter in 1284.",
     "Tomen gerrig yng Nghwm Prysor, y credir iddi fod yn llys i dywysogion Gwynedd, lle ysgrifennodd Edward I lythyr yn 1284."),
    ("castell-y-blaidd", "Castell y Blaidd", "Castell y Blaidd", "medieval", 52.40918, -3.28819, "medieval", "castle", "",
     "A strong horseshoe earthwork high on the hills of Maelienydd near Llanbadarn Fynydd, named by local tradition for Blaidd, lord of the district.",
     "Gwrthglawdd pedol cryf yn uchel ar fryniau Maelienydd ger Llanbadarn Fynydd, a enwyd, yn ôl traddodiad lleol, ar ôl Blaidd, arglwydd yr ardal."),
]

PHOTOS = {
    "castell-meurig": ("Castell Meurig near Llangadog - geograph.org.uk - 2714600.jpg", "Castell Meurig near Llangadog",
                       "Castell Meurig ger Llangadog", "Nigel Davies, CC BY-SA 2.0"),
    "castell-pencader": ("Bro Castell, Pencader - geograph.org.uk - 6226785.jpg", "Bro Castell, the street named for the castle in Pencader",
                         "Bro Castell, y stryd a enwyd ar ôl y castell ym Mhencader", "Jaggery, CC BY-SA 2.0"),
    "castell-nonni": ("Castell Nonni - geograph.org.uk - 2386898.jpg", "Castell Nonni in Llanllwni",
                      "Castell Nonni yn Llanllwni", "Marion Phillips, CC BY-SA 2.0"),
    "castell-nant-y-garan": ("Castell Nant-y-garau - geograph.org.uk - 772359.jpg", "Castell Nant y Garan, its mound now under trees",
                             "Castell Nant y Garan, a’i domen dan goed heddiw", "Marion Phillips, CC BY-SA 2.0"),
    "castell-pistog": ("Castell Pistog - geograph.org.uk - 741614.jpg", "Castell Pistog, the mound in its ditch at Bangor Teifi",
                       "Castell Pistog, y domen yn ei ffos ym Mangor Teifi", "Marion Phillips, CC BY-SA 2.0"),
    "castell-prysor": ("Castell Prysor (1130218).jpg", "Castell Prysor in Cwm Prysor",
                       "Castell Prysor yng Nghwm Prysor", "National Library of Wales, CC0"),
    "castell-y-blaidd": ("Castell-y-Blaidd from Glyndwr's Way - geograph.org.uk - 4008702.jpg", "Castell y Blaidd on the hills of Maelienydd",
                         "Castell y Blaidd ar fryniau Maelienydd", "Jeremy Bolwell, CC BY-SA 2.0"),
}
