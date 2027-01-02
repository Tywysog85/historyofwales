# More famous Welsh people (Nov 2026): gathers parts A–D, adds a field for every person on the site,
# and the Welsh firsts. data.py adds PEOPLE_NEW to the people list, long.py adds PEOPLE_LONG,
# build.py uses FIELDS, FIELD, FIRSTS and OTHER_FIRSTS for the people filter, person badges and firsts.html.
import people2a as _A, people2b as _B, people2c as _C, people2d as _D, people2e as _E, people2f as _F, people2g as _G, people2h as _H, people2i as _I
import arthur_circle as _AC, sixth_century as _SC

import christianity as _CH  # Brân Fendigaid and King Lleurwg (src/christianity.py)
import mac as _MAC  # John Jenkins and Dennis Coslett (src/mac.py)
import princes as _PRN  # the kings and princes of Wales (src/princes.py)
import mabinogi_people as _MBP  # the people of the Mabinogi and those who kept the stories (src/mabinogi_people.py)
import writers as _WRT  # the writers who recorded early Wales (src/writers.py)
import hen_ogledd as _HO  # the Men of the North (src/hen_ogledd.py)

ALL = _A.PEOPLE + _B.PEOPLE + _C.PEOPLE + _D.PEOPLE + _E.PEOPLE + _F.PEOPLE + _AC.PEOPLE + _CH.PEOPLE + _SC.PEOPLE + _G.PEOPLE + _MAC.PEOPLE + _H.PEOPLE + _I.PEOPLE
ALL = ALL + _PRN.PEOPLE  # the kings and princes of Wales (src/princes.py)
ALL = ALL + _MBP.PEOPLE  # the people of the Mabinogi (src/mabinogi_people.py)
ALL = ALL + _WRT.PEOPLE  # the writers who recorded early Wales (src/writers.py)
ALL = ALL + _HO.PEOPLE  # the Men of the North (src/hen_ogledd.py)
import brittany as _BZH
ALL = ALL + _BZH.PEOPLE  # Riothamus and Gwenole (src/brittany.py)
import merthyr as _MRP
ALL = ALL + _MRP.PEOPLE  # William Crawshay II, the Iron King (src/merthyr.py)
import penrhyn_dispute as _PDS
ALL = ALL + _PDS.PEOPLE  # William John Parry of Coetmor (src/penrhyn_dispute.py)
import slate as _SLP
ALL = ALL + _SLP.PEOPLE  # Richard Pennant, the second Lord Penrhyn and Arafon (src/slate.py)
import silver as _SVP
ALL = ALL + _SVP.PEOPLE  # Thomas Bushell and Sir Carbery Pryse (src/silver.py)
import copper as _CUP
ALL = ALL + _CUP.PEOPLE  # Jonathan Roose and John Henry Vivian (src/copper.py)
import drowned as _DRVPE
ALL = ALL + _DRVPE.PEOPLE  # James Mansergh and Meic Stephens (src/drowned.py)
import wool as _WOOLPE
ALL = ALL + _WOOLPE.PEOPLE  # J. Geraint Jenkins (src/wool.py)
import blackox as _BOXPE
ALL = ALL + _BOXPE.PEOPLE  # David Jones of Llandovery (src/blackox.py)
import iron as _IRONPE
ALL = ALL + _IRONPE.PEOPLE  # Richard Crawshay, John Hanbury (src/iron.py)
import bluebooks as _BBPE
ALL = ALL + _BBPE.PEOPLE  # Ieuan Gwynedd, Jane Williams (Ysgafell), R. J. Derfel (src/bluebooks.py)
import rowlandjones as _RJPE
ALL = ALL + _RJPE.PEOPLE  # Rowland Jones of Llŷn, scholar of the first language (src/rowlandjones.py)
import fivepeople as _FIVEPE
ALL = ALL + _FIVEPE.PEOPLE  # Lord Davies, Gwilym Davies, Thomas Jones (Khasi), Geraint H. Jenkins (src/fivepeople.py)
import eightpeople as _EIGHTPE
ALL = ALL + _EIGHTPE.PEOPLE  # the eight new people of the week of 30 Nov 2026 (src/eightpeople.py)
import eight_a as _E8A, eight_b as _E8B, eight_c as _E8C  # the other eight new people, 30 Nov 2026 (src/eight_a.py, _b, _c)
ALL = ALL + _E8A.PEOPLE + _E8B.PEOPLE + _E8C.PEOPLE
import maredudd_rg as _MRG
ALL = ALL + _MRG.PEOPLE  # Maredudd ap Rhys Gryg, 2 Dec 2026 (src/maredudd_rg.py)
import singers_a as _SGA, singers_b as _SGB, singers_c as _SGC
ALL = ALL + _SGA.PEOPLE + _SGB.PEOPLE + _SGC.PEOPLE  # six singers, 14 Dec 2026 (src/singers_a.py, _b, _c)
import civilwar as _CWPE
ALL = ALL + _CWPE.PEOPLE  # Laugharne, Poyer, Sir John Owen, Worcester, Archbishop Williams, Carbery (src/civilwar.py)
import ww2 as _WW2PE
ALL = ALL + _WW2PE.PEOPLE  # Lynette Roberts (src/ww2.py)
import figures as _FIG
ALL = ALL + _FIG.PEOPLE  # major figures found missing in the November 2026 audit (src/figures.py)
import saintpages as _SPG
ALL = ALL + _SPG.PEOPLE  # every Welsh saint with a page of their own (src/saintpages.py)
import constantine as _CON
ALL = ALL + _CON.PEOPLE  # Constantine the Great and Saint Helena (src/constantine.py)
import people2j as _J
ALL = ALL + _J.PEOPLE  # rulers and statesmen from the Dictionary research of 23 November 2026 (src/people2j.py)
import people2k as _K
ALL = ALL + _K.PEOPLE  # poets from the Dictionary research of 23 November 2026 (src/people2k.py)
import people2l as _L
ALL = ALL + _L.PEOPLE  # Glyndwr and Wars of the Roses leaders, Dictionary research of 30 November 2026 (src/people2l.py)
import people2m as _M
ALL = ALL + _M.PEOPLE  # poets, Dictionary research of 30 November 2026 (src/people2m.py)
import people2n as _N
ALL = ALL + _N.PEOPLE  # Tudor and Stuart lives, Dictionary research of 1 December 2026 (src/people2n.py)
import people2o as _O
ALL = ALL + _O.PEOPLE  # Tudor and Stuart historians and writers, Dictionary research of 1 December 2026 (src/people2o.py)
import people2p as _PP
ALL = ALL + _PP.PEOPLE  # Stuart-age lives, Dictionary research of 2 December 2026 (src/people2p.py)
import people2q as _Q
ALL = ALL + _Q.PEOPLE  # eighteenth-century awakening, Dictionary research of 2 December 2026 (src/people2q.py)
import people2r as _R
ALL = ALL + _R.PEOPLE  # age of revival lives, Dictionary research of 3 December 2026 (src/people2r.py)
import people2s as _S
ALL = ALL + _S.PEOPLE  # poets of the Gwyneddigion age, Dictionary research of 3 December 2026 (src/people2s.py)
import people2v as _V
ALL = ALL + _V.PEOPLE  # poets of the north, Dictionary research of 4 December 2026 (src/people2v.py)
import people2u as _U
ALL = ALL + _U.PEOPLE  # Gwilym Hiraethog, Taliesin ab Iolo, Maria Jane Williams, Dictionary research of 4 December 2026 (src/people2u.py)
import people2x as _X
ALL = ALL + _X.PEOPLE  # Angharad Llwyd, John Guest, Benjamin Hall, John Dillwyn Llewelyn, Dictionary research of 7 December 2026 (src/people2x.py)
import people2y as _Y
ALL = ALL + _Y.PEOPLE  # Lewis Edwards, S.R., Pencerdd Gwalia, Brinley Richards, Dictionary research of 7 December 2026 (src/people2y.py)
import people2zb as _ZB
ALL = ALL + _ZB.PEOPLE  # Griffith John, Timothy Richard, D. A. Thomas, Viriamu Jones, Henry Jones, Margaret Lloyd George, Dictionary research of 7 December 2026 (src/people2zb.py)
import people2zc as _ZC
ALL = ALL + _ZC.PEOPLE  # A. G. Edwards, Goscombe John, Walford Davies, Dictionary research of 8 December 2026 (src/people2zc.py)
import people2zd as _ZD
ALL = ALL + _ZD.PEOPLE  # Arthur Machen, Caradoc Evans, Edward Thomas, Dictionary research of 8 December 2026 (src/people2zd.py)
import people2ze as _ZE
ALL = ALL + _ZE.PEOPLE  # W. J. Gruffydd, Elfed, Gwyn Nicholls, Clement Davies, 9 December 2026 (src/people2ze.py)
import people2zf as _ZF
ALL = ALL + _ZF.PEOPLE  # James Cowles Prichard, Huw T. Edwards, 9 December 2026 (src/people2zf.py)
import people2zg as _ZG
ALL = ALL + _ZG.PEOPLE  # Thomas Jones CH, Thomas Parry, R. T. Jenkins, Percy Thomas, 14 December 2026 (src/people2zg.py)
import people2zh as _ZH
ALL = ALL + _ZH.PEOPLE  # Cledwyn Hughes, Nansi Richards, Wynford Vaughan-Thomas, Owain ap Cadwgan, 16 December 2026 (src/people2zh.py)
import people2zi as _ZI
ALL = ALL + _ZI.PEOPLE  # Meredith Lloyd of Welshpool, 21 December 2026 (src/people2zi.py)
import people2zj as _ZJ
ALL = ALL + _ZJ.PEOPLE  # Iorwerth Drwyndwn, Rhodri ab Owain Gwynedd, Morgan ab Owain, 21 December 2026 (src/people2zj.py)
import people2zk as _ZK
ALL = ALL + _ZK.PEOPLE  # Hywel ap Goronwy, 21 December 2026 (src/people2zk.py)
import people2zl as _ZL
ALL = ALL + _ZL.PEOPLE  # Dafydd ab Owain Gwynedd, Owain Brogyntyn, Gruffudd ap Madog, Einion ap Gwalchmai, 23 December 2026 (src/people2zl.py)
import people2zm as _ZM
ALL = ALL + _ZM.PEOPLE  # Elidir Sais, Llygad Gŵr, Bleddyn Fardd, Anian bishop of Bangor, 25 December 2026 (src/people2zm.py)
import people2zn as _ZN
ALL = ALL + _ZN.PEOPLE  # Goronwy ab Ednyfed, Morgan ap Maredudd, John of Wales, Einion Offeiriad, 28 December 2026 (src/people2zn.py)
import people2zo as _ZO
ALL = ALL + _ZO.PEOPLE  # Dafydd Ddu Athro o Hiraddug, Gruffudd Gryg, Llywelyn Goch ap Meurig Hen, Gruffudd Llwyd the poet, 30 December 2026 (src/people2zo.py)
import people2am1a as _AM1A
ALL = ALL + _AM1A.PEOPLE  # Amlawdd Wledig and Gwrfoddw Hen, 22 December 2026 (src/people2am1a.py)
import people2am1b as _AM1B
ALL = ALL + _AM1B.PEOPLE  # Llygadrudd Emys and Gwyar, 22 December 2026 (src/people2am1b.py)
import people2am2a as _AM2A
ALL = ALL + _AM2A.PEOPLE  # Gwythyr ap Greidiol and Gogfran Gawr, 22 December 2026 (src/people2am2a.py)
import people2am2b as _AM2B
ALL = ALL + _AM2B.PEOPLE  # Cywryd Gwent, 22 December 2026 (src/people2am2b.py)
import people2am3a as _AM3A
ALL = ALL + _AM3A.PEOPLE  # Gormant son of Rica and the Sons of Iaen, 22 December 2026 (src/people2am3a.py)
import people2am3b as _AM3B
ALL = ALL + _AM3B.PEOPLE  # Duran son of Arthur and Cydfan son of Arthur, 22 December 2026 (src/people2am3b.py)
import people2am4a as _AM4A
ALL = ALL + _AM4A.PEOPLE  # Cador of Cornwall and March ap Meirchion, 23 December 2026 (src/people2am4a.py)
import people2am4b as _AM4B
ALL = ALL + _AM4B.PEOPLE  # Stater, king of Dyfed, and Arthur ap Pedr, 23 December 2026 (src/people2am4b.py)
import people2am5a as _AM5A
ALL = ALL + _AM5A.PEOPLE  # Cynlas Goch and Owain Ddantgwyn, kings of Rhos, 23 December 2026 (src/people2am5a.py)
import people2am5b as _AM5B
ALL = ALL + _AM5B.PEOPLE  # Arthwys ap Mar, king of the Old North, 23 December 2026 (src/people2am5b.py)
import people2rf as _RF
ALL = ALL + _RF.PEOPLE  # Rhirid Flaidd, lord in Penllyn, patron of Cynddelw, 23 December 2026 (src/people2rf.py)
import people2gr as _GR
ALL = ALL + _GR.PEOPLE  # Gwenllian ferch Rhys, wife of Ednyfed Fychan, 23 December 2026 (src/people2gr.py)
import people2md as _MD
ALL = ALL + _MD.PEOPLE  # Mared ferch Gruffudd, sister of Llywelyn ap Gruffudd, 28 December 2026 (src/people2md.py)
import people2edm as _EDM
ALL = ALL + _EDM.PEOPLE  # Sir Edmund Mortimer, Owain Glyndŵr's son-in-law, 29 December 2026 (src/people2edm.py)
import people2mhan as _MHAN
ALL = ALL + _MHAN.PEOPLE  # Margaret Hanmer, Owain Glyndŵr's wife, 30 December 2026 (src/people2mhan.py)
import people2dsi as _DSI
ALL = ALL + _DSI.PEOPLE  # Dafydd ap Siencyn, outlaw and poet of Nant Conwy, 31 December 2026 (src/people2dsi.py)
import people2z as _Z
ALL = ALL + _Z.PEOPLE  # Thomas Stephens, Ieuan Gwyllt, Talhaiarn, Allen Raine, Abraham Matthews, David Jones, Dictionary research of 7 December 2026 (src/people2z.py)
import people2t as _T
ALL = ALL + _T.PEOPLE  # Theophilus Jones, historian of Brecknockshire, 4 December 2026 (src/people2t.py)
import people2w as _W
ALL = ALL + _W.PEOPLE  # ab Ithel and W. Llewelyn Williams, defenders of Iolo, 5 December 2026 (src/people2w.py)

import people2sp_gerald_davies as _SP_GERALD_DAVIES
ALL = ALL + _SP_GERALD_DAVIES.PEOPLE  # sport pages night 1, 15 December 2026 (src/people2sp_gerald_davies.py)
import people2sp_liza_burgess as _SP_LIZA_BURGESS
ALL = ALL + _SP_LIZA_BURGESS.PEOPLE  # sport pages night 1, 15 December 2026 (src/people2sp_liza_burgess.py)
import people2sp_billy_boston as _SP_BILLY_BOSTON
ALL = ALL + _SP_BILLY_BOSTON.PEOPLE  # sport pages night 1, 15 December 2026 (src/people2sp_billy_boston.py)
for _sp in ("ryan_giggs", "sophie_ingle", "maurice_turnbull", "percy_jones", "steve_jones_runner", "arthur_linton", "mervyn_davies", "jonathan_davies", "gareth_thomas_rugby", "ieuan_evans", "neil_jenkins", "arthur_gould", "leigh_halfpenny", "phil_woosnam", "jim_sullivan", "scott_gibbs", "george_north", "jasmine_joyce", "carwyn_james", "bleddyn_williams", "jj_williams", "gus_risman", "dan_biggar", "colin_charvis", "jonathan_thomas_rugby", "rob_howley", "adam_jones_rugby", "lewis_jones_rugby", "jamie_roberts", "gethin_jenkins", "haydn_tanner", "non_evans", "john_dawes", "dominic_dale", "graham_price", "ken_jones_rugby", "clive_rowlands", "david_watkins", "sioned_harries", "martyn_williams", "mike_phillips", "trevor_foster"):  # sport pages nights 2-4, 17, 19 and 22 December 2026
    ALL = ALL + __import__("people2sp_" + _sp).PEOPLE

# tuples in the site's people format: (slug, era, dates, nameEn, nameCy, epithetEn, epithetCy, bioEn, bioCy, wikipediaTitle)
PEOPLE_NEW = [(p["id"], p["era"], p["d"], p["en"], p["cy"], p["eEn"], p["eCy"], p["bEn"], p["bCy"], p["w"]) for p in ALL]
PEOPLE_LONG = {p["id"]: (p["lEn"], p["lCy"]) for p in ALL}
PEOPLE_LONG.update(_SC.LONG)  # full pages for Illtud and Dewi Sant (src/sixth_century.py)

# What each person is famous for. Order here is the order of the chips.
FIELDS = [
 ("rulers", "Kings, princes and rulers", "Brenhinoedd, tywysogion a rheolwyr"),
 ("faith", "Saints and faith", "Saint a ffydd"),
 ("words", "Poets and writers", "Beirdd ac awduron"),
 ("learning", "Scholars and teachers", "Ysgolheigion ac athrawon"),
 ("science", "Science, medicine and invention", "Gwyddoniaeth, meddygaeth a dyfeisio"),
 ("explore", "Explorers and adventurers", "Fforwyr ac anturiaethwyr"),
 ("heroes", "Folk heroes", "Arwyr gwerin"),
 ("mabinogi", "Heroes of the Mabinogi", "Arwyr y Mabinogi"),
 ("politics", "Politics and campaigns", "Gwleidyddiaeth ac ymgyrchu"),
 ("enterprise", "Industry and enterprise", "Diwydiant a menter"),
 ("art", "Art and design", "Celf a chynllunio"),
 ("music", "Music", "Cerddoriaeth"),
 ("stage", "Stage and screen", "Llwyfan a sgrin"),
 ("sport", "Sport", "Chwaraeon"),
]

# Extra groups a person belongs to as well as their own field (Ifan, 4 Dec 2026): nobody leaves their own field or age.
# "Heroes of the Mabinogi": the people of the Four Branches (src/mabinogi_people.py GROUPS, first four).
EXTRA = {"mabinogi": [s for _, _, ids in _MBP.GROUPS[:4] for s in ids if s not in ("caratacus", "caswallon")]}
EXTRA["mabinogi"] = list(dict.fromkeys(EXTRA["mabinogi"]))
EXTRA_OF = {}
for _k, _ids in EXTRA.items():
    for _s in _ids:
        EXTRA_OF.setdefault(_s, []).append(_k)

FIELD = {p["id"]: p["f"] for p in ALL}
FIELD.update({
 "caratacus": "rulers", "cadog": "faith", "maelgwn-gwynedd": "rulers", "illtud": "faith", "dewi-sant": "faith", "aneirin": "words",
 "taliesin": "words", "arthur": "rulers", "rhodri-mawr": "rulers", "asser": "learning", "hywel-dda": "rulers", "gruffudd-ap-llywelyn": "rulers",
 "gruffudd-ap-cynan": "rulers", "nest": "rulers", "gwenllian": "rulers", "owain-gwynedd": "rulers", "yr-arglwydd-rhys": "rulers",
 "gerallt-gymro": "words", "llywelyn-fawr": "rulers", "siwan": "rulers", "llywelyn-ap-gruffudd": "rulers", "dafydd-ap-gwilym": "words",
 "owain-lawgoch": "rulers", "owain-glyndwr": "rulers", "guto-r-glyn": "words", "harri-tudur": "rulers", "robert-recorde": "science",
 "william-morgan": "faith", "edward-lhuyd": "learning", "william-jones": "science", "griffith-jones": "learning", "howell-harris": "faith",
 "pantycelyn": "faith", "iolo-morganwg": "words", "jemima-nicholas": "heroes", "robert-owen": "politics", "ann-griffiths": "faith",
 "mary-jones": "faith", "betsi-cadwaladr": "science", "william-price": "science", "lady-llanover": "art", "dic-penderyn": "heroes",
 "william-grove": "science", "henry-richard": "politics", "michael-d-jones": "politics", "alfred-russel-wallace": "science",
 "cranogwen": "words", "joseph-parry": "music", "evan-roberts": "faith", "lloyd-george": "politics", "gwen-john": "art",
 "hedd-wyn": "words", "jim-griffiths": "politics", "kate-roberts": "words", "saunders-lewis": "words", "ifan-ab-owen-edwards": "learning",
 "aneurin-bevan": "politics", "megan-lloyd-george": "politics", "gwynfor-evans": "politics", "r-s-thomas": "words", "dylan-thomas": "words",
 "elaine-morgan": "words", "richard-burton": "stage", "john-charles": "sport", "betty-campbell": "learning", "shirley-bassey": "music",
 "anthony-hopkins": "stage", "tom-jones": "music", "gareth-edwards": "sport", "rhodri-morgan": "politics", "tanni-grey-thompson": "sport",
 "twm-sion-cati": "heroes",
})

# slug -> (kind, textEn, textCy, year). kind "world" = a first (or record) for the whole world; "wales" = a first for Wales, or for Britain, or abroad.
FIRSTS = {p["id"]: p["first"] for p in ALL if p["first"]}
FIRSTS.update({
 "robert-recorde": ("world", "Invented the equals sign, 1557", "Dyfeisiodd yr hafalnod, 1557", 1557),
 "william-jones": ("world", "First to use π for the ratio of a circle’s circumference to its diameter, 1706", "Y cyntaf i ddefnyddio π am gymhareb cylchedd cylch i’w ddiamedr, 1706", 1706),
 "edward-lhuyd": ("world", "First to show that Welsh, Cornish, Breton, Irish and Scottish Gaelic are one family of languages, 1707", "Y cyntaf i ddangos fod y Gymraeg, y Gernyweg, y Llydaweg, y Wyddeleg a Gaeleg yr Alban yn un teulu o ieithoedd, 1707", 1707),
 "william-grove": ("world", "The first fuel cell, 1839, and the gas battery, 1842", "Y gell danwydd gyntaf, 1839, a’r batri nwy, 1842", 1839),
 "alfred-russel-wallace": ("world", "Discovered evolution by natural selection, alongside Darwin, 1858", "Darganfu esblygiad drwy ddethol naturiol, ochr yn ochr â Darwin, 1858", 1858),
 "aneirin": ("world", "Y Gododdin: the oldest poetry of Britain in a language still spoken, c. 600", "Y Gododdin: barddoniaeth hynaf Prydain mewn iaith a siaredir o hyd, tua 600", 600),
 "lloyd-george": ("wales", "Brought in Britain’s first state old-age pensions, 1908", "Cyflwynodd bensiynau henoed cyntaf y wladwriaeth ym Mhrydain, 1908", 1908),
 "aneurin-bevan": ("world", "Founded the NHS, 1948: health care free to everyone at the point of use", "Sefydlodd y Gwasanaeth Iechyd, 1948: gofal iechyd am ddim i bawb pan fo’i angen", 1948),
 "yr-arglwydd-rhys": ("wales", "Held the first recorded eisteddfod, Cardigan 1176", "Cynhaliodd yr eisteddfod gyntaf y gwyddys amdani, Aberteifi 1176", 1176),
 "gruffudd-ap-llywelyn": ("wales", "The only king ever to rule the whole of Wales, from 1055", "Yr unig frenin erioed i reoli Cymru gyfan, o 1055", 1055),
 "william-morgan": ("wales", "The first complete Bible in Welsh, 1588", "Y Beibl Cymraeg cyflawn cyntaf, 1588", 1588),
 "iolo-morganwg": ("wales", "Held the first Gorsedd of the Bards, 1792", "Cynhaliodd Orsedd gyntaf y Beirdd, 1792", 1792),
 "robert-owen": ("wales", "Opened the first infant school in Britain, 1816", "Agorodd yr ysgol fabanod gyntaf ym Mhrydain, 1816", 1816),
 "joseph-parry": ("wales", "Blodwen, the first opera in Welsh, 1878", "Blodwen, yr opera Gymraeg gyntaf, 1878", 1878),
 "william-price": ("wales", "His trial confirmed cremation could be lawful in Britain, 1884", "Cadarnhaodd ei achos llys y gallai amlosgi fod yn gyfreithlon ym Mhrydain, 1884", 1884),
 "megan-lloyd-george": ("wales", "The first woman MP for a Welsh seat, 1929", "Yr AS benywaidd cyntaf dros sedd yng Nghymru, 1929", 1929),
 "ifan-ab-owen-edwards": ("wales", "Opened the first Welsh-medium school, 1939", "Agorodd yr ysgol Gymraeg gyntaf, 1939", 1939),
 "jim-griffiths": ("wales", "The first Secretary of State for Wales, 1964", "Ysgrifennydd Gwladol cyntaf Cymru, 1964", 1964),
 "gwynfor-evans": ("wales", "Plaid Cymru’s first MP, 1966", "AS cyntaf Plaid Cymru, 1966", 1966),
 "betty-campbell": ("wales", "Wales’s first Black head teacher", "Prifathrawes ddu gyntaf Cymru", 1970),
 "rhodri-morgan": ("wales", "The first to hold the title First Minister of Wales, 2000", "Y cyntaf i ddal y teitl Prif Weinidog Cymru, 2000", 2000),
})

# Firsts that belong to a place or to the nation rather than to one person: (kind, year, titleEn, titleCy, textEn, textCy, link)
# a first for western Europe, not the world (audit 21 Dec 2026, E13): its own badge, shown among the firsts for Wales
FIRSTS["red-lady-of-paviland"] = ("europe",) + tuple(FIRSTS["red-lady-of-paviland"][1:])

OTHER_FIRSTS = [
 ("world", 1804, "The first steam railway journey", "Y daith reilffordd stêm gyntaf",
  "At Penydarren in Merthyr Tydfil, Trevithick’s engine hauled ten tons of iron and seventy men to Abercynon: the first time a steam locomotive pulled a load on rails anywhere in the world.[[cite:g09-mw-trevithick]]",
  "Ym Mhenydarren, Merthyr Tudful, tynnodd injan Trevithick ddeg tunnell o haearn a saith deg o ddynion i Abercynon: y tro cyntaf yn y byd i locomotif stêm dynnu llwyth ar gledrau.[[cite:g09-mw-trevithick]]", "place-merthyr.html"),
 ("world", 1807, "The first passenger railway", "Y rheilffordd deithwyr gyntaf",
  "The Swansea and Mumbles Railway carried the first fare-paying railway passengers in the world, along the shore of Swansea Bay.",
  "Cludodd Rheilffordd Abertawe a’r Mwmbwls y teithwyr rheilffordd cyntaf yn y byd i dalu am eu taith, ar hyd glan Bae Abertawe.", "story-firsts.html"),
 ("world", 1826, "The greatest suspension bridge of its day", "Pont grog fwyaf ei hoes",
  "Telford’s bridge over the Menai Strait opened as the largest suspension bridge in the world, carrying the road to Holyhead high enough for tall ships to sail beneath.",
  "Agorwyd pont Telford dros Afon Menai fel y bont grog fwyaf yn y byd, yn cario’r ffordd i Gaergybi’n ddigon uchel i longau tal hwylio oddi tani.", "place-menai.html"),
 ("world", 1863, "Steam on the narrow gauge", "Stêm ar y lein gul",
  "The Ffestiniog Railway, built to carry slate from Blaenau to Porthmadog, proved in 1863 that steam engines could run on rails less than two feet apart, and carried passengers from 1865. Little railways across the world followed its lead.",
  "Profodd Rheilffordd Ffestiniog, a godwyd i gludo llechi o Flaenau i Borthmadog, yn 1863 y gallai injans stêm redeg ar gledrau llai na dwy droedfedd oddi wrth ei gilydd, a chludodd deithwyr o 1865. Dilynodd rheilffyrdd bach ledled y byd ei hesiampl.", "story-firsts.html"),
 ("world", 1894, "The oldest record shop in the world", "Y siop recordiau hynaf yn y byd",
  "Spillers Records in Cardiff opened in 1894, selling phonograph cylinders. It is still trading, the oldest record shop on earth.",
  "Agorodd Spillers Records yng Nghaerdydd yn 1894, yn gwerthu silindrau ffonograff. Mae’n dal i fasnachu, y siop recordiau hynaf ar y ddaear.", "story-firsts.html"),
 ("wales", 2001, "A champion for children", "Llais i blant",
  "Wales appointed the first Children’s Commissioner in the United Kingdom, an independent voice for every child.",
  "Penododd Cymru Gomisiynydd Plant cyntaf y Deyrnas Unedig, llais annibynnol i bob plentyn.", "era-today.html"),
 ("world", 2008, "The first Fair Trade Nation", "Y Genedl Masnach Deg gyntaf",
  "Wales became the first country in the world to be named a Fair Trade Nation.",
  "Cymru oedd y wlad gyntaf yn y byd i’w henwi’n Genedl Masnach Deg.", "story-firsts.html"),
 ("wales", 2011, "Paying for plastic bags", "Talu am fagiau plastig",
  "Wales was the first part of the United Kingdom to charge for carrier bags. Bag use fell by around three-quarters, and the rest of the UK followed.",
  "Cymru oedd y rhan gyntaf o’r Deyrnas Unedig i godi tâl am fagiau siopa. Syrthiodd y defnydd o fagiau tua thri chwarter, a dilynodd gweddill y DU.", "era-today.html"),
 ("world", 2015, "A law for future generations", "Deddf i genedlaethau’r dyfodol",
  "The Well-being of Future Generations Act made Wales the first country in the world to require its public bodies, by law, to think of the people not yet born.[[cite:tb-fg-commissioner]]",
  "Gwnaeth Deddf Llesiant Cenedlaethau’r Dyfodol Gymru’r wlad gyntaf yn y byd i fynnu, drwy gyfraith, fod ei chyrff cyhoeddus yn meddwl am y bobl sydd heb eu geni eto.[[cite:tb-fg-commissioner]]", "story-firsts.html"),
 ("wales", 2015, "Opt-out organ donation", "Rhoi organau drwy optio allan",
  "Wales became the first part of the United Kingdom where everyone is counted as an organ donor unless they say otherwise. England and Scotland followed.",
  "Cymru oedd y rhan gyntaf o’r Deyrnas Unedig lle cyfrifir pawb yn rhoddwr organau oni bai eu bod yn dweud yn wahanol. Dilynodd Lloegr a’r Alban.", "era-today.html"),
]
