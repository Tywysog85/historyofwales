"""Five-minute top-ups, batch b25b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_DS = ("DWB", "Y Bywgraffiadur")
_LLOYD1 = ("J. E. Lloyd, A History of Wales, vol. I (1911)", "J. E. Lloyd, A History of Wales, cyf. I (1911)")
_LLOYD2 = ("J. E. Lloyd, A History of Wales, vol. II (1911)", "J. E. Lloyd, A History of Wales, cyf. II (1911)")
_LS = ("Lloyd, History of Wales", "Lloyd, History of Wales")
_L1URL = "https://archive.org/details/historyofwalesfr01lloyuoft"
_L2URL = "https://archive.org/details/historyofwalesfr02lloyuoft"
_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales, 4th edition (S. Lewis and Co., London)",
          "Samuel Lewis, A Topographical Dictionary of Wales, 4ydd argraffiad (S. Lewis and Co., Llundain)")
_LEWS = ("Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary")
_LW1 = "https://archive.org/details/b33522418_0001"
_LW2 = "https://archive.org/details/b33522418_0002"
_LBS = ("S. Baring-Gould and J. Fisher, The Lives of the British Saints (1907–13)",
        "S. Baring-Gould a J. Fisher, The Lives of the British Saints (1907–13)")
_LBSS = ("Lives of the British Saints", "Lives of the British Saints")
_CADW = ("Cadw listed building record, via British Listed Buildings", "Cofnod adeilad rhestredig Cadw, drwy British Listed Buildings")
_CS = ("Cadw", "Cadw")

# ================================================================ sources
# --- Samuel Lewis
_c("f25b-lewis-wrexham", _LEWS, "A Topographical Dictionary of Wales, vol. II: Wrexham", _LEWIS,
   ("The steeple of St Giles’ blew down in 1331 and the church burned in 1457; an indulgence of forty days for five years "
    "helped rebuild it about 1472, with glass from Normandy, and the tower was finished about 1506; the brass eagle bought "
    "in 1524 by John ab Gruffudd ab Dafydd and still in use; the tomb of Elihu Yale and its epitaph; the March fair, the greatest in North Wales, began on the 23rd and "
    "lasted fourteen days, with flannels, linsey-woolseys, linens, horses, cattle and sheep brought by the Welsh; coal, lead "
    "and iron in the parish, paper mills on the Clywedog, John Wilkinson’s iron works at Brymbo and the Wilkinsons’ cannon "
    "foundry at Bersham, which supplied the government and Russia; the free grammar school founded in 1603 by Valentine "
    "Broughton, alderman of Chester; a free school for boys and girls endowed in 1728 under the will of Lady Dorothy Jeffreys; "
    "places of worship for Wesleyans, Baptists, Independents, Welsh Methodists and Presbyterians and a Roman Catholic chapel.",
    "Chwythwyd tŵr San Silyn i lawr yn 1331 a llosgodd yr eglwys yn 1457; helpodd maddeueb o ddeugain niwrnod am bum "
    "mlynedd i’w hailgodi tua 1472, gyda gwydr o Normandi, a gorffennwyd y tŵr tua 1506; yr eryr pres a brynwyd yn 1524; "
    "ffair fis Mawrth, y fwyaf yng Ngogledd Cymru, a barhâi bedwar diwrnod ar ddeg; glo, plwm a haearn yn y plwyf, melinau "
    "papur ar y Clywedog, gweithfeydd haearn John Wilkinson ym Mrymbo a ffowndri ganonau Bersham; ysgol ramadeg 1603."),
   _LW2)
_c("f25b-lewis-kidwelly", _LEWS, "A Topographical Dictionary of Wales, vol. I: Kidwelly", _LEWIS,
   ("The town on the Gwendraeth Fach, in two parts, the Old and the New Town, joined by a stone bridge; its navigable river "
    "half a mile from Carmarthen Bay was choked by a bar of sand and its trade passed largely to Llanelli; docks and a short "
    "canal made about 1766 by Mr Kymer to carry coal from the pits to the ships; iron works abandoned and tin works carried on "
    "only on a very limited scale; exports of coal across the Bristol Channel and of corn and cheese to Bristol; the governing "
    "charter of James I, 7 August 1618; the castle ruins on a bold rocky height on the west side of the Gwendraeth Fach, better "
    "preserved than any other of their kind in Wales, a square of strong walls with round towers at the angles and a great west "
    "gateway between two round towers, with state rooms almost entire; the Benedictine priory at Penallt, founded about 1130 by Roger, "
    "bishop of Salisbury, dedicated to St Mary and made a cell of Sherborne, with a revenue of £38 at the dissolution.",
    "Y dref ar y Gwendraeth Fach, yn ddwy ran, yr Hen Dref a’r Dref Newydd, a phont garreg rhyngddynt; tagwyd ei hafon gan "
    "far tywod ac aeth ei masnach i Lanelli; dociau a chamlas fer a wnaed tua 1766 gan Mr Kymer i gludo glo; gwaith haearn "
    "wedi’i adael a gwaith tun ar raddfa fach iawn; allforio glo, ŷd a chaws; siarter Iago I, 7 Awst 1618."),
   _LW1)
_c("f25b-lewis-darowen", _LEWS, "A Topographical Dictionary of Wales, vol. I: Darowen", _LEWIS,
   ("Darowen, ‘Owain’s oak’, bounded by the Dyfi and the Twymyn, about nine thousand acres, most of them sheepwalks, with "
    "peat, small lead mines and flannel making; the church of St Tudur stands in the township of Noddfa, ‘a place of refuge’, "
    "its bounds probably marked by three stones, one called Carreg Noddfa; one of Griffith Jones’s Welsh circulating schools "
    "had lately been held there; such schools were held a year or two in one place, long enough to teach the scholars to read, "
    "and then moved, and after Griffith Jones’s death were continued by Mrs Bevan of Laugharne, who left £10,000 for their support; "
    "the vicarage was instituted in 1545 by Bishop Robert Warton at the request of Richard ap Gruffudd, rector; chapels of "
    "Independents and Calvinistic and Wesleyan Methodists, with Sunday schools teaching about 200 children.",
    "Darowen, ‘derwen Owain’, rhwng y Ddyfi a’r Twymyn, tua naw mil o erwau, defaid ar y rhan fwyaf; mawn, mwyngloddiau "
    "plwm bach a gwneud gwlanen; mae eglwys Sant Tudur yn nhreflan Noddfa, ‘man nawdd’, a’i ffiniau wedi’u nodi gan dair "
    "carreg, un o’r enw Carreg Noddfa; bu un o ysgolion cylchynol Griffith Jones yno, a barhawyd gan Mrs Bevan."),
   _LW1)
_c("f25b-lewis-carno", _LEWS, "A Topographical Dictionary of Wales, vol. I: Carno", _LEWIS,
   ("Lewis records the battle for the sovereignty of North Wales between the sons of Idwal Foel and the sons of Hywel Dda "
    "(which he dates 948); notes that some placed the battle of Mynydd Carn here, named from a great carnedd on a hill; the "
    "parish of nearly 5,000 acres, 3,000 of them mountain, a land of cattle and sheep, of ravines and cascades, watered by the "
    "Afon, Garno, Cleddon and Llwyd; the church of St John the Baptist, rebuilt in 1807, which once belonged to the Knights of "
    "St John of Jerusalem, said to have had a house near it.",
    "Mae Lewis yn cofnodi’r frwydr am frenhiniaeth Gogledd Cymru rhwng meibion Idwal Foel a meibion Hywel Dda; bod rhai’n "
    "gosod brwydr Mynydd Carn yma; plwyf o bron 5,000 o erwau, 3,000 ohonynt yn fynydd, gwlad gwartheg a defaid, ceunentydd "
    "a rhaeadrau; eglwys Sant Ioan Fedyddiwr, a ailgodwyd yn 1807, a fu’n eiddo i Farchogion Sant Ioan o Jerwsalem."),
   _LW1)
_c("f25b-lewis-holyhead", _LEWS, "A Topographical Dictionary of Wales, vol. I: Holyhead", _LEWIS,
   ("Caer Gybi, ‘the fortified place of Cybi’; Irish raiders under Serigi landed in the fifth century and were defeated by "
    "Caswallon Lawhir, son of Einion Yrth, who killed their leader with his own hand, near a place still called Carreg y "
    "Gwyddel; the collegiate church of a provost and twelve prebendaries, said on better authority to have been founded by "
    "Hwfa ap Cynddelw in the reign of Owain Gwynedd, who came to the throne in 1137, lasting until the dissolution; Holyhead as the station of the post-office "
    "packets to Dublin, mail boats known from the reign of William III, the new pier and its lighthouse; the South Stack "
    "lighthouse on its rock about five miles west of the town, before which seventy-three vessels were lost in the forty years to 1808, and only four in the forty years after.",
    "Caer Gybi, ‘lle caerog Cybi’; trechwyd ymosodwyr o Iwerddon dan Serigi gan Gaswallon Law Hir, a laddodd eu harweinydd "
    "â’i law ei hun, ger Carreg y Gwyddel; yr eglwys golegol o brofost a deuddeg prebendari, a sefydlwyd, meddir, gan Hwfa ap "
    "Cynddelw yn oes Owain Gwynedd; Caergybi’n orsaf y llongau post i Ddulyn; goleudy Ynys Lawd, a chyn ei godi collwyd "
    "saith deg tair o longau mewn deugain mlynedd hyd 1808, a dim ond pedair yn y deugain mlynedd wedyn."),
   _LW1)
_c("f25b-lewis-meifod", _LEWS, "A Topographical Dictionary of Wales, vol. II: Meifod", _LEWIS,
   ("Meifod, ‘a lowland champaign dwelling’, on the Efyrnwy, the burial place of several princes of Powys; the first church in "
    "honour of St Gwyddfarch, the anchorite of Gallt yr Ancr, whose warning voice at midnight, ‘Ym a i fod’, is said by some to "
    "have given the parish its name; the second church of Tysilio, where Madog ap Maredudd, prince of Powys, was buried in "
    "1159 (Lewis’s date), and Gruffudd Maelor in 1190; St Mary’s consecrated in 1155; Tysilio’s church the burial place of Madog’s ancestors and of most of "
    "the princes of the lines of Merfyn and Cynfyn; ruins of two older churches seen by Mr Pryce of Llanfyllin, as he wrote to "
    "Mr Babington on 12 April 1701; others derive the name from a ‘lowland champaign dwelling’; traces of an old British "
    "fortification, of unknown history, on the summit of Gallt yr Ancr; the village become one of the handsomest of the smaller "
    "towns of Wales, its houses of stone roofed with slate, on the road by which lime and coal were carried to the west.",
    "Meifod ar yr Efyrnwy, man claddu sawl un o dywysogion Powys; yr eglwys gyntaf er anrhydedd Sant Gwyddfarch, ancr Gallt yr "
    "Ancr, a’i lais rhybudd ganol nos, ‘Ym a i fod’, yn rhoi ei enw i’r plwyf, medd rhai; ail eglwys Tysilio, lle claddwyd "
    "Madog ap Maredudd a Gruffudd Maelor; cysegru eglwys Fair yn 1155; olion hen gaer ar gopa Gallt yr Ancr."),
   _LW2)
_c("f25b-lewis-llangynhafal", _LEWS, "A Topographical Dictionary of Wales, vol. II: Llangynhafal", _LEWIS,
   ("The parish named from its church of St Cynhafal, who flourished about the beginning of the seventh century, in the Vale of "
    "Clwyd beneath the hills; about 2,300 acres; the church a neat whitewashed building, 60 feet by 42, in the centre of the "
    "parish with a wide view of the vale; Plas Draw, the most beautiful of the seats in the Vale of Clwyd; Moel Famau, the highest "
    "of the hills to the east, crowned with a column for the fiftieth year of the reign of George III; a National school begun in 1833 with about 50 children, and a "
    "Sunday school of the Calvinistic Methodists teaching 240 from five parishes.",
    "Y plwyf a enwyd ar ôl eglwys Sant Cynhafal, a flodeuai tua dechrau’r seithfed ganrif, yn Nyffryn Clwyd dan y bryniau; tua "
    "2,300 o erwau; eglwys wyngalchog, 60 troedfedd wrth 42, yng nghanol y plwyf; Plas Draw, y harddaf o blasau’r dyffryn; "
    "Moel Famau a’i cholofn i nodi hanner canfed flwyddyn teyrnasiad Siôr III."),
   _LW2)
_c("f25b-lewis-llansilin", _LEWS, "A Topographical Dictionary of Wales, vol. II: Llansilin", _LEWIS,
   ("Sycharth, an old residence of Owain Glyndŵr on an eminence in a park with fishponds and deer, described by Iolo Goch, and "
    "lived in by him before his removal to Glyndyfrdwy, where Sycharth had wrongly been supposed to stand; the court of the "
    "manor of Cynllaith Owain was kept in the parlour of the mansion until towards the close of the eighteenth century; above the "
    "house the ruins of a keep with a high mound and deep ditch; a fulling mill on the Cynllaith preparing flannel for the "
    "Montgomeryshire markets and another small mill spinning yarn for the makers at Oswestry; the lands enclosed and well cultivated; "
    "fairs for livestock in April, July and September; Glasgoed, old seat of the Kyffins, which passed to Sir William "
    "Williams, Speaker of the House of Commons.",
    "Sycharth, hen gartref Owain Glyndŵr ar fryn mewn parc â phyllau pysgod a cheirw, a ddisgrifiwyd gan Iolo Goch; cynhelid "
    "llys maenor Cynllaith Owain ym mharlwr y plas hyd tua diwedd y ddeunawfed ganrif; uwchlaw’r tŷ, olion gorthwr ar domen "
    "uchel â ffos ddofn; pandy ar y Cynllaith yn trin gwlanen; ffeiriau; Glasgoed, hen gartref y Cyffiniaid, a aeth i Syr "
    "William Williams, Llefarydd Tŷ’r Cyffredin."),
   _LW2)
# --- Lloyd
_c("f25b-lloyd1-942", _LS, "A History of Wales, vol. I, pp. 336–338: Idwal Foel and Hywel Dda", _LLOYD1,
   ("Idwal Foel and Hywel ruled north and south under Athelstan; in 942 Idwal and his brother Elisedd met the English of King "
    "Edmund in battle and both were killed; Ieuaf was called so (‘junior’) to tell him from his father; Hywel made himself master "
    "of Gwynedd, uniting Wales almost as completely as any movement in its history; the coin struck for Hywel, the only one known "
    "to have been struck for a Welsh prince; the codes call him ‘by the grace of God ruler of all Wales’.",
    "Yn 942 lladdwyd Idwal Foel a’i frawd Elisedd mewn brwydr â Saeson y brenin Edmund; galwyd Ieuaf felly i’w wahaniaethu "
    "oddi wrth ei dad; daeth Hywel yn feistr ar Wynedd; y geiniog a fathwyd i Hywel, yr unig un y gwyddys ei bathu i dywysog "
    "o Gymro; geilw’r cyfreithiau ef yn ‘frenin Cymry oll’."),
   _L1URL)
_c("f25b-lloyd1-345", _LS, "A History of Wales, vol. I, pp. 344–346: Gwynedd, Owain ap Hywel and Maredudd", _LLOYD1,
   ("After 954 the rule of Gwynedd passed between Iago, Ieuaf and their sons: Ieuaf taken by Iago in 969, Iago taken in 979, "
    "Hywel ab Ieuaf king until 985, then Cadwallon, until Maredudd ab Owain won Gwynedd in 986; the chronicle and genealogies "
    "of Harleian MS 3859 were compiled in the reign of Owain ap Hywel Dda, from annals kept at St Davids, meant to reach 977, "
    "with Owain’s pedigree back to Cunedda, Maelgwn and Rhodri and his mother’s to Voteporix and Agricola of the Long Hand; "
    "Maredudd’s raid into Maes Hyfaidd, his ransom of captives from the Norse, and his title ‘most famous king of the Britons’.",
    "Wedi 954 aeth llywodraeth Gwynedd rhwng Iago, Ieuaf a’u meibion hyd nes i Faredudd ab Owain ennill Gwynedd yn 986; "
    "lluniwyd cronicl ac achau Llawysgrif Harley 3859 yn oes Owain ap Hywel Dda, o gofnodion Tyddewi, gydag ach Owain yn ôl "
    "at Gunedda, Maelgwn a Rhodri; cyrch Maredudd i Faes Hyfaidd, ei bridwerth am gaethion, a’i deitl ‘clotfawrusaf frenin y "
    "Brytaniaid’."),
   _L1URL)
_c("f25b-lloyd1-clas", _LS, "A History of Wales, vol. I, chs. VI and VIII: the clas of Cybi", _LLOYD1,
   ("The head of the body of clergy at Caergybi was styled ‘penclas’; the clas of Cybi had out-stations that became chapels, at "
    "Bodedern, Llandrygarn and Bodwrog; Cybi’s clas and Seiriol’s at Penmon flank Anglesey on west and east, and the founders "
    "were said to meet weekly at the wells of Clorach, so that Cybi, facing the sun, became Cybi Felyn and Seiriol stayed "
    "Seiriol Wyn; the monastic communities of Anglesey, among them Caer Gybi, bore the brunt of the first Viking attacks at the "
    "end of the eighth century; the heathen are first recorded in the Welsh annals in 850; traces of the supremacy of Meifod, the old ecclesiastical metropolis of its "
    "district, are found as far afield as Llanfair Caereinion and Alberbury.",
    "Gelwid pennaeth clerigwyr Caergybi yn ‘penclas’; roedd gan glas Cybi gapeli ym Modedern, Llandrygarn a Bodwrog; clas "
    "Cybi a chlas Seiriol ym Mhenmon ar ddwy ochr Môn, a’r ddau sant yn cyfarfod bob wythnos wrth ffynhonnau Clorach, nes "
    "i Gybi droi’n Gybi Felyn a Seiriol aros yn Seiriol Wyn; cymunedau Môn a ddioddefodd gyrchoedd cyntaf y Llychlynwyr."),
   _L1URL)
_c("f25b-lloyd2-1098", _LS, "A History of Wales, vol. II, pp. 408–411: Anglesey, 1098–1099", _LLOYD2,
   ("In the summer of 1098 the earls of Chester and Shrewsbury marched to the Menai; Gruffudd ap Cynan and Cadwgan ap Bleddyn "
    "withdrew into Anglesey ‘as in a fortress girt by the ocean’ with a hired fleet, which went over to the Normans, and the two "
    "princes crossed to Ireland; Magnus Barefoot, king of Norway, came to Anglesey Sound, his poet Gisl Illugisson told how ‘the "
    "king shot with both hands’, and Hugh of Shrewsbury, ‘Hugh the Proud’ to the Norsemen, fell, struck in the eye by an arrow, his body found only when the tide left it; the captives were carried off across the Conwy but no substantial body of troops was left; Gerald said English power in "
    "Anglesey ceased from that hour; in 1099 Gruffudd recovered Môn and Cadwgan received Ceredigion and his share of Powys.",
    "Yn haf 1098 daeth ieirll Caer ac Amwythig at y Fenai; ciliodd Gruffudd ap Cynan a Chadwgan ap Bleddyn i Fôn ‘fel i "
    "gaer a’r môr o’i hamgylch’, aeth y llynges a gyflogwyd drosodd at y Normaniaid, a chroesodd y ddau i Iwerddon; daeth "
    "Magnus Droednoeth i Swnt Môn a syrthiodd Huw o Amwythig, saeth yn ei lygad; yn 1099 adferodd Gruffudd Fôn a chafodd "
    "Cadwgan Geredigion."),
   _L2URL)
_c("f25b-lloyd2-gower", _LS, "A History of Wales, vol. II: Gower under the Normans", _LLOYD2,
   ("Henry I granted Gower to Earl Henry of Warwick, who fixed the centre of the lordship at the mouth of the Tawe and so founded "
    "Swansea; English settlers came into the southern half, and the distinction between Welsh and English Gower began; on 1 "
    "January 1136 Hywel ap Maredudd of Brycheiniog won a battle between Loughor and Swansea, the signal for a general rising; "
    "about 1151 the brothers Maredudd and Rhys ap Gruffudd crossed the Loughor into Gower and destroyed the castle that guarded "
    "the passage of the river; Earl Henry died in 1119 and was succeeded in his earldom and in Gower by his son Roger.",
    "Rhoddodd Harri I Ŵyr i Iarll Harri o Warwick, a osododd ganol yr arglwyddiaeth wrth aber Tawe a sefydlu Abertawe; daeth "
    "Saeson i ran ddeheuol Gŵyr a dechreuodd y gwahaniaeth rhwng Gŵyr Gymraeg a Gŵyr Saesneg; ar 1 Ionawr 1136 enillodd Hywel "
    "ap Maredudd frwydr rhwng Casllwchwr ac Abertawe; tua 1151 croesodd Maredudd a Rhys ap Gruffudd y Llwchwr a dinistrio’r "
    "castell."),
   _L2URL)
_c("f25b-lloyd2-joan", _LS, "A History of Wales, vol. II, chs. XVII–XIX: Joan, Llywelyn’s envoy", _LLOYD2,
   ("Llywelyn, no doubt with Joan, spent Easter 1212 with John at Cambridge; letters, one of them from Joan, warned John of a plot "
    "among his barons, and he called off his muster, so that the great onslaught became an order to the fleet at Chester to sail round the North Wales coast; in December 1214, at Monmouth, John ordered four of Llywelyn’s hostages "
    "released in answer to the petition of his daughter Joan; after her meeting with Henry III at Worcester she was given the "
    "manor of Rothley in Leicestershire in February 1225, and at Shrewsbury in 1226 the manor of Condover; the conference of Shrewsbury in September 1224 for which she prepared the way; Llywelyn sent the king "
    "goshawks, falcons and sparrowhawks; Lloyd judged Llywelyn much indebted to Joan ‘both as advocate and counsellor’; he died "
    "on 11 April 1240 with his principality ready to pass to the son of Joan.",
    "Treuliodd Llywelyn, gyda Siwan, Basg 1212 gyda John yng Nghaergrawnt; rhybuddiodd llythyrau, un gan Siwan, John am "
    "gynllwyn ei farwniaid; ym mis Rhagfyr 1214 rhyddhawyd pedwar o wystlon Llywelyn ar ddeisyfiad Siwan; cafodd faenor "
    "Rothley yn 1225 a Condover yn 1226; anfonodd Llywelyn hebogiaid at y brenin; barnai Lloyd fod Llywelyn yn ddyledus iawn "
    "iddi ‘fel eiriolwr a chynghorwr’; bu farw 11 Ebrill 1240."),
   _L2URL)
# --- Lives of the British Saints
_c("f25b-lbs-cadfarch", _LBSS, "The Lives of the British Saints, vol. II: S. Cadfarch; S. Elgud", _LBS,
   ("Cadfarch was a son of Caradog Freichfras by Tegau Eurfron, daughter of Nudd Hael, praised in the Triads; a saint of Bangor on "
    "Dee, once patron of Abererch, and patron of Penegoes, also called Llangadfarch, where his well on the glebe was still "
    "esteemed for rheumatism; his festival 24 October in the Prymers of 1618 and 1633; a field on the Meifod glebe is also called "
    "Ffynnon Gadfarch; Ffynnon Gadfarch at Penegoes is named in the terrier of 1687; his son Elgud married Tubrawst and was father of Cynhafal, with no church of his own.",
    "Mab i Garadog Freichfras a Thegau Eurfron, merch Nudd Hael, oedd Cadfarch; sant ym Mangor Is-coed, nawddsant Penegoes "
    "neu Langadfarch, lle câi ei ffynnon ei pharchu at gryd cymalau; ei ŵyl 24 Hydref; ei fab Elgud, gŵr Tubrawst a thad "
    "Cynhafal."),
   "https://archive.org/details/livesofbritishsa02bariuoft")
_c("f25b-lbs-marchell", _LBSS, "The Lives of the British Saints, vol. III: S. Marchell, Virgin", _LBS,
   ("Marchell, daughter of Hawystl Gloff, sister of Teyrnog, Deifer, Tyfrydog and Tudur; patroness of the old church of Denbigh, "
    "Llanfarchell; she and two brothers settled in the Vale of Clwyd, the other two in Anglesey and Montgomeryshire; a figure of "
    "‘Sca Marcella’ in fifteenth-century glass in the chancel window of Llandyrnog, holding a closed book and a palm branch; "
    "Ffynnon Farchell near Whitchurch noted by Edward Lhuyd in 1699.",
    "Marchell, merch Hawystl Gloff, chwaer i Deyrnog, Deifer, Tyfrydog a Thudur; nawddsantes Llanfarchell; ymsefydlodd hi a "
    "dau frawd yn Nyffryn Clwyd a’r ddau arall ym Môn a Maldwyn; ei llun mewn gwydr o’r bymthegfed ganrif yn ffenestr "
    "Llandyrnog, â llyfr a phalmwydden; Ffynnon Farchell."),
   "https://archive.org/details/livesofbritishsa03bariuoft")
_c("f25b-lbs-tyfrydog", _LBSS, "The Lives of the British Saints, vol. IV: S. Tyfrydog", _LBS,
   ("Tyfrydog ‘in Môn’, son of Hawystl Gloff, brother of Tudur, said to have been a saint of Bardsey, patron of Llandyfrydog; near "
    "the wells of Cybi and Seiriol on Clorach farm stands a maen hir a little over four feet high called Lleidr Tyfrydog; local "
    "tradition says a man who stole the church books was turned into the stone by the saint; his festival 1 January, in the Prymer "
    "of 1618 and Allwydd Paradwys of 1670.",
    "Tyfrydog ‘ym Môn’, mab Hawystl Gloff a brawd Tudur, nawddsant Llandyfrydog; ger ffynhonnau Cybi a Seiriol ar fferm Clorach "
    "mae maen hir o’r enw Lleidr Tyfrydog; yn ôl traddodiad lleol, troes y sant ŵr a ddygodd lyfrau’r eglwys yn garreg; ei ŵyl "
    "1 Ionawr."),
   "https://archive.org/details/livesofbritishsa04bariuoft")
_c("f25b-lbs-cywydd", _LBSS, "The Lives of the British Saints, vol. IV, appendix: Cywydd Cynhafal Sant", _LBS,
   ("The cywydd to Cynhafal printed from British Library Additional MS 31,055 (1594–6), fo. 400, beginning ‘Y Ceidwad rhag gwaew "
    "adwyth’, and naming Benlli Gawr.",
    "Y cywydd i Gynhafal wedi’i argraffu o Lawysgrif Ychwanegol 31,055 (1594–6), ffolio 400, yn dechrau ‘Y Ceidwad rhag gwaew "
    "adwyth’, ac yn enwi Benlli Gawr."),
   "https://archive.org/details/livesofbritishsa04bariuoft")
# --- Geoffrey
_c("f25b-geoffrey-lud", ("Geoffrey of Monmouth", "Sieffre o Fynwy"),
   "History of the Kings of Britain, Book I ch. 17 and Book III ch. 20, translated by Sebastian Evans (1904)",
   ("Geoffrey of Monmouth, translated by Sebastian Evans", "Sieffre o Fynwy, cyfieithiad Sebastian Evans"),
   ("Hely ruled forty years and had three sons, Lud, Cassibelaunus and Nennius; Lud renewed the walls of Trinovantum with "
    "innumerable towers, bade the citizens build fair houses, was a man of war and bountiful in feasts, and the city was named "
    "Kaerlud after him, then Kaerlondon; Nennius took it ill that the name of Troy should be done away; Lud was buried by the gate "
    "called Porthlud in British and Ludgate in Saxon; his sons Androgeus and Tenuantius were too young to rule, so their uncle "
    "Cassibelaunus was raised to the throne, and gave Trinovantum with Kent to Androgeus and Cornwall to Tenuantius.",
    "Teyrnasodd Heli ddeugain mlynedd a chafodd dri mab, Lludd, Caswallon a Nyniaw; adnewyddodd Lludd furiau Trinovantum â "
    "thyrau dirifedi, a galwyd y ddinas yn Gaerludd; digiodd Nyniaw o weld dileu enw Caerdroea; claddwyd Lludd wrth Borth Ludd; "
    "roedd ei feibion yn rhy ifanc i deyrnasu, a chododd eu hewythr Caswallon i’r orsedd a rhoi Caint a Chernyw iddynt."),
   "https://archive.org/details/geoffreyofmonmou00geofuoft")
# --- Dictionary of Welsh Biography
_c("f25b-dwb-zephaniah", _DS, "WILLIAMS, ZEPHANIAH (1795–1874), Chartist", _DWB,
   ("Born at Argoed, Bedwellty; a master collier at Blaina who kept the Royal Oak Inn there; the local Working Men’s Association "
    "met at his house; led the column that met near Nant-y-glo on 3 November 1839; arrested on board ship at Cardiff on 23 "
    "November; sentence changed to transportation for life; in Tasmania he found coal and in time made a considerable fortune; "
    "his wife Joan and daughter Rhoda joined him in 1854; he died at Launceston on 8 May 1874; his son Llewellyn (1822–1872), who "
    "stayed in Wales, was a harpist known as ‘Pencerdd y De’ and ‘Alawydd y De’, whose life is in M. O. Jones, Bywgraffiaeth Cerddorion Cymreig, and R. Griffith, Llyfr Cerdd "
    "Dannau; the article is by David Williams, author of John Frost, A Study in Chartism (1939).",
    "Brodor o Argoed, Bedwellte; meistr glo yn Nantyglo a gadwai’r Royal Oak; cyfarfu Cymdeithas y Gweithwyr yn ei dŷ; arweiniodd "
    "y fintai o Nantyglo; ei ddal ar fwrdd llong yng Nghaerdydd 23 Tachwedd; ei alltudio am oes; cafodd lo yn Tasmania a gwneud "
    "ffortiwn; ymunodd ei wraig Joan a’i ferch Rhoda ag ef yn 1854; bu farw yn Launceston 8 Mai 1874; ei fab Llewellyn, telynor, "
    "‘Pencerdd y De’."),
   "https://biography.wales/article/s-WILL-ZEP-1795")
_c("f25b-dwb-lewys", _DS, "LEWIS GLYN COTHI or LLYWELYN Y GLYN (fl. 1447–1486)", _DWB,
   ("Early in life an outlaw in North Wales with Owain ap Gruffudd ap Nicolas, perhaps as early as 1443; about 230 poems survive, "
    "154 printed in The Poetical Works of Lewis Glyn Cothi (Cymmrodorion, 1837) edited by Walter Davies (Gwallter Mechain) and "
    "John Jones (Tegid); his entire works issued in three volumes from 1953 by the National Library and the University of Wales "
    "Press; sources include Peniarth MS 40 (Llyfr Calan), Peniarth MS 70, Peniarth MS 109 and Llanstephan MS 7.",
    "Yn ifanc bu’n herwr yn y Gogledd gydag Owain ap Gruffudd ap Nicolas; tua 230 o gerddi wedi goroesi, 154 wedi’u hargraffu "
    "yn 1837 dan olygyddiaeth Gwallter Mechain a Thegid; ei waith cyfan mewn tair cyfrol o 1953; llawysgrifau Peniarth 40, 70 a "
    "109 a Llanstephan 7."),
   "https://biography.wales/article/s-LEWI-GLY-1447")
_c("f25b-dwb-philipps", _DS, "PHILIPPS family, of Picton, Pembrokeshire", _DWB,
   ("Sir Thomas Philipps of Cilsant, Carmarthenshire, who married Joan Dwnn before 1491, was esquire of the body to Henry VII, "
    "steward of Llanstephan and Oysterlowe in 1509, knighted in the French war of 1513, sheriff of Pembrokeshire in 1516, and a "
    "patron of the bard Lewis Glyn Cothi.",
    "Syr Thomas Philipps o Gilsant, a briododd Joan Dwnn cyn 1491, yswain corff i Harri VII, stiward Llansteffan yn 1509, "
    "urddwyd yn farchog yn 1513, siryf Penfro yn 1516, a noddwr i’r bardd Lewys Glyn Cothi."),
   "https://biography.wales/article/s-PHIL-PIC-1491")
_c("f25b-dwb-blayney", _DS, "BLAYNEY family, of Gregynog, Montgomeryshire", _DWB,
   ("The family claimed descent from Brochwel Ysgythrog; Evan Blayney ‘of Tregynon’ was a burgess in the Welshpool charter of "
    "1406, and his son Griffith ap Evan Blayney is mentioned by the poet Lewis Glyn Cothi.",
    "Hawliai’r teulu ach o Frochwel Ysgythrog; roedd Ieuan Blayney ‘o Dregynon’ yn fwrdais yn siarter y Trallwng, 1406, ac "
    "mae Lewys Glyn Cothi yn crybwyll ei fab Gruffudd ap Ieuan Blayney."),
   "https://biography.wales/article/s-BLAY-NEY-1400")
_c("f25b-dwb-ddavies", _DS, "DAVIES, DONALD WATTS (1924–2000), pioneer of digital computing and of packet switching", _DWB,
   ("On the ACE pilot model at the NPL he made numerous contributions, particularly to electromechanical components for input and "
    "output by Hollerith punched cards; a Harkness Fellowship in 1954 took him to MIT, and he went to India for the United Nations to look into a request from the "
    "Indian Statistical Institute; from 1955 at the NPL he worked on cryotrons, switching elements using superconductivity, and "
    "led a small team on programs to translate Russian; in 1969 he gave nine three-hour lectures in Japan and received the John "
    "Player Award of the British Computer Society; Distinguished Fellow of the BCS 1975, the John von Neumann Society’s award in "
    "Budapest 1985, honorary DSc of Salford 1989; books Digital Techniques (1963), Communication Networks for Computers (1973), "
    "Computer Networks and their Protocols (1979), Security for Computer Networks (1984); work on translation, retrieval, speech "
    "recognition, pattern recognition and automated reasoning; designed a basic security scheme and tamper-resistant modules for "
    "cryptographic keys.",
    "Aeth i MIT ar Gymrodoriaeth Harkness yn 1954, ac i India dros y Cenhedloedd Unedig; o 1955 bu’n gweithio ar gryotronau ac "
    "ar raglenni i gyfieithu Rwseg; yn 1969 rhoddodd naw darlith yn Japan ac enillodd Wobr John Player Cymdeithas Gyfrifiadurol "
    "Prydain; anrhydeddau 1975, 1985 a 1989; ei lyfrau; cynllun diogelwch a modiwlau i gadw allweddi cryptograffig."),
   "https://biography.wales/article/s8-DAVI-WAT-1924")
_c("f25b-dwb-stennett", _DS, "STENNETT, STANLEY LLEWELLYN (Stan) (1925–2013), musician, comedian, actor", _DWB,
   ("Stennett joined the cast of Welsh Rarebit, with other regulars such as Sir Harry Secombe, Wyn Calvin, Eynon Evans, Gladys "
    "Morgan and Maudie Edwards.",
    "Ymunodd Stennett â chast Welsh Rarebit, gyda Syr Harry Secombe, Wyn Calvin, Eynon Evans, Gladys Morgan a Maudie Edwards."),
   "https://biography.wales/article/s14-STEN-LLE-1925")
_c("f25b-dwb-harlech", _DS, "ORMSBY-GORE, WILLIAM DAVID, 5th Baron Harlech (1918–1985)", _DWB,
   ("In 1968 Harlech Television (later HTV), the consortium Lord Harlech chaired, won the ITV contract for Wales and the West of "
    "England; its board included Richard Burton and Elizabeth Taylor, Geraint Evans, Harry Secombe and Wynford Vaughan-Thomas; "
    "HTV covered the investiture at Caernarfon in 1969.",
    "Yn 1968 enillodd Teledu Harlech (HTV yn ddiweddarach) gytundeb ITV i Gymru a Gorllewin Lloegr; ar ei fwrdd roedd Richard "
    "Burton ac Elizabeth Taylor, Geraint Evans, Harry Secombe a Wynford Vaughan-Thomas; darlledodd HTV yr arwisgo yn 1969."),
   "https://biography.wales/article/s14-ORMS-DAV-1918")
_c("f25b-dwb-vicari", _DS, "VICARI, ANDREW (1932–2016), painter", _DWB,
   ("In 1960 Vicari painted a ‘Last Supper’ with the former Wales rugby captain Clem Thomas as Jesus, and Stanley Baker, Richard "
    "Harris and Harry Secombe as Thomas, Judas and Matthew.",
    "Yn 1960 peintiodd Vicari ‘Swper Olaf’ gyda Clem Thomas, cyn-gapten rygbi Cymru, yn Iesu, a Stanley Baker, Richard Harris a "
    "Harry Secombe yn Tomos, Jwdas a Mathew."),
   "https://biography.wales/article/s15-VACC-GIO-1932")
_c("f25b-dwb-viriamu", _DS, "JONES, JOHN VIRIAMU (1856–1901), first principal of the University College, Cardiff", _DWB,
   ("Born 2 January 1856 at Pentre-poeth, Swansea, son of the preacher Thomas Jones; his middle name the Erromanga form of "
    "‘William’, after the missionary John Williams; London BSc at 19; Balliol, firsts in mathematics and physics; principal of "
    "Firth College, Sheffield, in 1881 at 25, which he revived; principal at Cardiff from June 1883; helped by his wife Katherine "
    "Wills; first vice-chancellor of the University of Wales 1895–6; first vice-chairman of the Central Welsh Board; research on "
    "physical measurements such as the ohm, FRS 1894; died at Geneva on 1 June 1901, buried at St Thomas’s cemetery, Swansea.",
    "Ganed 2 Ionawr 1856 ym Mhentre-poeth, Abertawe, mab y pregethwr Thomas Jones; ei enw canol yn ffurf Erromanga ar ‘William’; "
    "gradd Llundain yn 19; Balliol; prifathro Coleg Firth, Sheffield, yn 25 oed; prifathro Caerdydd o 1883; is-ganghellor cyntaf "
    "Prifysgol Cymru 1895–6; ymchwil ar yr ohm, FRS 1894; bu farw yng Ngenefa 1 Mehefin 1901."),
   "https://biography.wales/article/s-JONE-VIR-1856")
_c("f25b-dwb-reichel", _DS, "REICHEL, Sir HARRY (HENRY RUDOLF) (1856–1931), first principal of University College, Bangor", _DWB,
   ("Born at Belfast on 11 October 1856; Christ’s Hospital and Balliol, fellow of All Souls; first principal at Bangor from 1884 "
    "to 1927; gathered young scholars such as Henry Jones and W. Rhys Roberts; prized the schools of agriculture and forestry, the "
    "department of music and the school of theology; with Viriamu Jones led the founding of the University of Wales in 1893, "
    "vice-chancellor six times; championed a university for teaching and research rather than examining; knighted in 1907 when "
    "Edward VII laid the foundation stone of the new buildings; Moseley Commission to the USA 1903, Australia 1914, New Zealand "
    "1925; acquired a very fair knowledge of Welsh; died at Biarritz on 22 June 1931.",
    "Ganed ym Melffast 11 Hydref 1856; prifathro cyntaf Bangor 1884–1927; casglodd ysgolheigion ifanc fel Henry Jones a W. Rhys "
    "Roberts; ysgolion amaeth a choedwigaeth, cerddoriaeth a diwinyddiaeth; sefydlu Prifysgol Cymru yn 1893; prifysgol i ddysgu "
    "ac ymchwilio; ei urddo’n farchog yn 1907; teithiau i UDA, Awstralia a Seland Newydd; dysgodd Gymraeg yn dda."),
   "https://biography.wales/article/s-REIC-HAR-1856")
_c("f25b-dwb-djwilliams", _DS, "WILLIAMS, DAVID JOHN (1885–1970), writer", _DWB,
   ("Born at Pen-rhiw, Llansawel, 26 June 1885; a coal miner 1902–6; Aberystwyth and Jesus College, Oxford; taught at Fishguard "
    "Grammar School 1919–45; one of the founders of Plaid Cymru in 1925; nine months in Wormwood Scrubs with Saunders Lewis and "
    "Lewis Valentine for setting fire to huts of the Bombing School at Penyberth; with Kate Roberts he brought distinction to the "
    "Welsh short story; Hen Dŷ Ffarm (1953), translated by Waldo Williams as The Old Farmhouse (1961); honorary DLitt 1957; died "
    "on 4 January 1970 after giving a patriotic address at Rhydcymerau chapel.",
    "Ganed ym Mhen-rhiw, Llansawel, 26 Mehefin 1885; glöwr 1902–6; athro yn Abergwaun 1919–45; un o sylfaenwyr Plaid Cymru yn "
    "1925; naw mis yn Wormwood Scrubs; rhoes fri ar y stori fer Gymraeg gyda Kate Roberts; Hen Dŷ Ffarm (1953), a gyfieithwyd "
    "gan Waldo Williams; D.Litt. 1957; bu farw 4 Ionawr 1970 yn Rhydcymerau."),
   "https://biography.wales/article/s2-WILL-JOH-1885")
_c("f25b-dwb-valentine", _DS, "VALENTINE, LEWIS EDWARD (1893–1986), Baptist minister, author and Welsh nationalist", _DWB,
   ("Valentine was at the meetings in the Queen’s café, Caernarfon, in 1924 that led to the National Party, launched at the "
    "Pwllheli Eisteddfod in August 1925 with him as president; its first parliamentary candidate, Caernarfonshire 1929, with "
    "609 votes; he was the ‘Mr X’ who brought the bombing school to the press in December 1935; his article ‘Bedydd tân y Blaid "
    "Genedlaethol’ in Y Ddraig Goch, June 1936; the plans were for Porth Neigwl on the former Penyberth estate; his and Saunders "
    "Lewis’s speeches at Caernarfon were published by the party; in Wormwood Scrubs from 20 January 1937; his prison articles "
    "‘Beddau’r byw’ in Y Ddraig Goch, November 1937 to February 1939, full of humour and sympathy; his chapel supported him and "
    "welcomed him back.",
    "Roedd Valentine yng nghyfarfodydd caffi’r Queen’s, Caernarfon, yn 1924; lansiwyd y Blaid yn Eisteddfod Pwllheli, Awst 1925, "
    "ac ef yn llywydd; ymgeisydd seneddol cyntaf, Arfon 1929, 609 o bleidleisiau; ef oedd ‘Mr X’ a ddaeth â’r ysgol fomio i sylw’r "
    "wasg; ‘Bedydd tân y Blaid Genedlaethol’; Porth Neigwl; ‘Beddau’r byw’; croeso’n ôl gan ei gapel."),
   "https://biography.wales/article/s11-VALE-EDW-1893")
_c("f25b-dwb-ddllandinam", _DS, "DAVIES, DAVID, Llandinam (1818–1890), industrialist and Member of Parliament", _DWB,
   ("Born at Llandinam on 18 December 1818; left school at 11 and was proud to be ‘top sawyer’; a contractor from 1846, he built "
    "railways from the Llanidloes and Newtown onwards; in 1864 he leased coal in the upper Rhondda and sank the Parc and Maendy "
    "pits; David Davies and Co. (1867) worked the ‘Ocean Merthyr’ pits, with Dare (1868), Western and Eastern (1872), Garw (1884) "
    "and Lady Windsor (1885), and in 1887 the Ocean Coal Company Ltd was formed; because the Taff Vale railway and the Bute docks "
    "could not cope with the Ocean traffic he promoted a new dock at Barry, carried through after a hard parliamentary fight and "
    "finished in 1889; MP for Cardigan district from 1874; one of the first governors of the University College of Wales at "
    "Aberystwyth and its treasurer from 1875 to 1887; generous to religious and educational causes; died 20 July 1890.",
    "Ganed yn Llandinam 18 Rhagfyr 1818; ‘top sawyer’; contractwr rheilffyrdd; yn 1864 suddodd byllau’r Parc a’r Maendy yn y "
    "Rhondda; glofeydd yr ‘Ocean’ a Chwmni Glo’r Ocean (1887); hyrwyddodd ddoc newydd yn y Barri, a orffennwyd yn 1889; hael i "
    "achosion crefydd ac addysg; bu farw 20 Gorffennaf 1890."),
   "https://biography.wales/article/s-DAVI-DAV-1818")
_c("f25b-dwb-iolo", _DS, "IOLO GOCH (c. 1325–c. 1400), poet", _DWB,
   ("A poet of the Vale of Clwyd, whose family’s holding was at Lleweni near Denbigh, later ‘Iolo Goch of Llechryd’; probably educated as a chorister at St Asaph; his patrons "
    "included two bishops of St Asaph, the Penmynydd family, Sir Hywel y Fwyall and Owain Glyndŵr; one of the first poets of the "
    "cywydd, he established it as the measure for praise poetry; the stability of the social order is an ideal in his poetry, "
    "seen in his picture of Owain’s court at Sycharth and in ‘Cywydd y Llafurwr’; his career ran for fifty years and more, until "
    "1397 at least; 39 poems in the modern canon.",
    "Bardd o Ddyffryn Clwyd, ‘Iolo Goch o Lechryd’; corydd yn Llanelwy, mae’n debyg; ei noddwyr yn cynnwys esgobion Llanelwy, "
    "teulu Penmynydd, Syr Hywel y Fwyall ac Owain Glyndŵr; un o feirdd cyntaf y cywydd; trefn sefydlog cymdeithas yn ddelfryd "
    "yn ei gerdd i Sycharth ac yng Nghywydd y Llafurwr; gyrfa o hanner can mlynedd; 39 o gerddi."),
   "https://biography.wales/article/s14-IOLO-GOC-1320")
_c("f25b-dwb-gwallter", _DS, "DAVIES, WALTER (Gwallter Mechain; 1761–1849), cleric, poet, antiquary and literary critic", _DWB,
   ("Born 15 July 1761 at Y Wern, Llanfechain; left school at 12 and learned the craft of a cooper; his eisteddfod successes brought "
    "him to the notice of Owain Myfyr and William Owen Pughe, and with Owain Myfyr’s support he went to Oxford in 1791; curate of "
    "Meifod, later rector of Manafon and from 1837 of Llanrhaeadr-ym-Mochnant; he sent an awdl to the Aberffraw eisteddfod of 1849 "
    "at 88; he edited the works of Huw Morys (1823) and of Lewis Glyn Cothi (1837) with John Jones (Tegid); a man of extraordinarily "
    "wide interests and a great book-collector.",
    "Ganed 15 Gorffennaf 1761 yn Y Wern, Llanfechain; cowper; aeth i Rydychen yn 1791 gyda chymorth Owain Myfyr; curad Meifod, "
    "rheithor Manafon a Llanrhaeadr-ym-Mochnant; anfonodd awdl i eisteddfod Aberffraw 1849 yn 88 oed; golygodd waith Huw Morys "
    "(1823) a Lewys Glyn Cothi (1837) gyda Thegid; gŵr o ddiddordebau eang a chasglwr llyfrau mawr."),
   "https://biography.wales/article/s-DAVI-WAL-1761")
_c("f25b-dwb-tegid", _DS, "JONES, JOHN (Tegid; 1792–1852), cleric and man of letters", _DWB,
   ("Born at Bala on 10 February 1792; Jesus College, Oxford; chaplain and then precentor of Christ Church, Oxford; a good "
    "Hebraist; he transcribed the Red Book of Hergest stories for Lady Charlotte Guest and helped with her translation; with "
    "Gwallter Mechain he edited the poems of Lewis Glyn Cothi for the Cymmrodorion (1837–9) and wrote the historical introduction; "
    "vicar of Nevern from 1842, canon of St Davids 1848; an exceptionally kindly and likeable man; died 2 May 1852, buried at Nevern.",
    "Ganed yn y Bala 10 Chwefror 1792; Coleg Iesu, Rhydychen; cantor Eglwys Crist; Hebreigydd da; copïodd storïau Llyfr Coch "
    "Hergest i’r Arglwyddes Charlotte Guest; gyda Gwallter Mechain golygodd gerddi Lewys Glyn Cothi (1837–9) ac ysgrifennu’r "
    "rhagymadrodd hanesyddol; ficer Nanhyfer o 1842; gŵr caredig a hoffus; bu farw 2 Mai 1852."),
   "https://biography.wales/article/s-JONE-JOH-1792")
# --- Cadw listings and others
_c("f25b-cadw-exchange", _CS, "Cardiff Exchange Building (Y Gyfnewidfa Lo), Mount Stuart Square, Grade II*, Cadw ref. 14015", _CADW,
   ("Built 1884–86 by Seward and Thomas on the site of the central gardens of Mount Stuart Square, the hall reworked 1911–12; "
    "Corsham stone, French Renaissance style, the Royal Arms over the pediment; Barclays Bank in the building since it opened; "
    "the central Coal and Shipping Hall with its exchange floor ringed by galleried tiers of offices in dark wood, carved dolphins "
    "alternating with trophies of pick, shovel and miner’s lamp, corbels of dragon and lion heads, a barometer to the east and to "
    "the west a clock flanked by dragons with the words ‘Tempus Fugit’; an inserted coved ceiling of the 1970s hides the glazed roof; Baltic House fills most of the "
    "south side of the square opposite the main entrance; graded II* as one of the most historically important "
    "commercial buildings in Wales, showing the region’s immense commercial power in the late 1800s and early 1900s.",
    "Codwyd 1884–86 gan Seward a Thomas ar safle gerddi canol Sgwâr Mount Stuart; carreg Corsham; Banc Barclays yno ers yr "
    "agor; Neuadd y Glo a’r Llongau â swyddfeydd mewn orielau; dolffiniaid a thlysau o gaib, rhaw a lamp glöwr; pennau dreigiau "
    "a llewod; cloc rhwng dreigiau a’r geiriau ‘Tempus Fugit’; Gradd II* fel un o adeiladau masnachol pwysicaf Cymru."),
   "https://britishlistedbuildings.co.uk/300014015-cardiff-exchange-building-butetown")
_c("f25b-cadw-mountstuart", _CS, "Mount Stuart House, Mount Stuart Square, Grade II, Cadw ref. 14004", _CADW,
   ("Built in 1898 for John Cory and Sons Ltd, shipowners, by H. Tudor Thornley, also architect of Beynon House in the square, and "
    "still occupied by the same company in the 1990s; red brick and Bath stone in a free classical style with Dutch touches; a "
    "board room on the first floor with a late-1600s style plaster ceiling of fruit and garlands.",
    "Codwyd yn 1898 i John Cory a’i Feibion, perchnogion llongau, gan H. Tudor Thornley, ac roedd y cwmni yno o hyd yn y 1990au; "
    "brics coch a charreg Caerfaddon; ystafell fwrdd a nenfwd plastr o ffrwythau a garlantau."),
   "https://britishlistedbuildings.co.uk/300014004-mount-stuart-house-butetown")
_c("f25b-dynevor-secombe", ("Dynevor Revisited", "Dynevor Revisited"), "In Memoriam: Sir Harry Donald Secombe CBE, 1932–1937",
   ("Dynevor Revisited, the history site of Dynevor School, Swansea", "Dynevor Revisited, gwefan hanes Ysgol Dynevor, Abertawe"),
   ("Secombe went to Dynevor School from the age of 11; his first radio broadcast was in May 1944, on a variety show for the "
    "services; he sang a duet from Bizet’s The Pearl Fishers with Sir Geraint Evans; he presented the BBC’s Songs of Praise and ITV’s Stars on Sunday "
    "and Highway; he wrote two comic novels, Twice Brightly (1974) and Welsh Fargo (1981), two volumes of autobiography and "
    "stories for children; his brother Fred became a prebendary of St Paul’s; Lady Myra Secombe was made an honorary member of the "
    "Old Dy’vorians’ Association in 2011; as a shy boy he found that if he took off his glasses he could not see the audience, or fear them.",
    "Aeth Secombe i Ysgol Dynevor yn 11 oed; ei ddarllediad radio cyntaf ym Mai 1944; deuawd o The Pearl Fishers gyda Syr Geraint "
    "Evans; Songs of Praise, Stars on Sunday a Highway; dwy nofel ddigrif, Twice Brightly (1974) a Welsh Fargo (1981), dwy gyfrol "
    "o hunangofiant a straeon i blant; ei frawd Fred; y Fonesig Myra’n aelod anrhydeddus o Gymdeithas yr Hen Ddyforiaid yn 2011."),
   "https://www.dynevorrevisited.org.uk/?p=383")

# ================================================================ pages
ADD["town:town-wrexham"] = dict(
    en=[
        "## Fire and Rebuilding",
        "The old buildings of Wrexham all stand in the shadow of St Giles’, and behind that church lies a story of loss and renewal. In the 1840s Samuel Lewis set down what was known of it: the steeple of the first church was blown down in 1331, and in 1457 the whole church was burnt.[[cite:f25b-lewis-wrexham]] To raise it again, an indulgence of forty days, to last for five years, was granted to everyone who gave to the work, and the new church went up about 1472, with glass for its windows brought from Normandy.[[cite:f25b-lewis-wrexham]] The tower was not finished until about 1506, as a date on the building showed.[[cite:f25b-lewis-wrexham]]",
        "Lewis counted St Giles’ among the finest churches in Wales. He noted the brass eagle used as a reading desk, bought for the parish in 1524 by John ab Gruffudd ab Dafydd and still in use in his day, and in the churchyard the tomb of Elihu Yale, whose epitaph tells that he was born in America, bred in Europe, travelled in Africa and married in Asia.[[cite:f25b-lewis-wrexham]]",
        "## The Great March Fair",
        "The church rose above a busy market. In Lewis’s time markets were held on Monday and Thursday, and of the town’s many fairs the March fair was the greatest in North Wales: it began on 23 March and lasted fourteen days.[[cite:f25b-lewis-wrexham]] Five large areas were fitted up with shops and booths for the dealers, who came not only from the country round about but from distant parts of the kingdom.[[cite:f25b-lewis-wrexham]]",
        "Welsh traders brought flannels of many kinds, linsey-woolseys, coarse linens, horses, cattle and sheep. The dealers from afar laid out Irish linens, Yorkshire woollens and the goods of Birmingham, Sheffield and Manchester, and for a long time much of North Wales bought its supply of such things for the rest of the year at Wrexham.[[cite:f25b-lewis-wrexham]]",
        "## Coal, Iron and Cannon",
        "Around the market town lay a parish rich in minerals. Lewis described a parish some twelve miles long, with paper mills on the Clywedog at Esclusham, lead mines and collieries at Minera, more collieries at Broughton and Brymbo, and at Brymbo the iron works set up by John Wilkinson.[[cite:f25b-lewis-wrexham]] The pits went down a hundred yards and more, some as deep as two hundred, and the seams of coal ran from eighteen inches to fifteen feet thick.[[cite:f25b-lewis-wrexham]]",
        "At Bersham John and William Wilkinson had cast cannon, supplying not only the British government but states overseas, Russia among them. By Lewis’s day those works stood in ruins, and part of them had been turned into a corn mill, but the ores of lead and iron were still rich, and Lewis expected the works to rise again when trade allowed.[[cite:f25b-lewis-wrexham]]",
        "## Schools and Chapels",
        "Learning grew beside trade. The free grammar school was founded in 1603 by Valentine Broughton, an alderman of Chester, and in 1728 a free school for boys and girls was endowed under the will of Lady Dorothy Jeffreys.[[cite:f25b-lewis-wrexham]] Lewis also counted places of worship in the parish for Wesleyans, Baptists, Independents, Welsh Methodists and Presbyterians, and a Roman Catholic chapel.[[cite:f25b-lewis-wrexham]]",
        "From the rebuilt church of St Giles to the chapels, the schools, the pits and the great March fair, the Wrexham of the 1840s was already the busy capital of the north-east, the market town of Bromfield and Yale on its way to becoming the seventh city of Wales.",
    ],
    cy=[
        "## Tân ac ailgodi",
        "Mae hen adeiladau Wrecsam i gyd yng nghysgod San Silyn, a thu ôl i’r eglwys honno mae hanes o golled ac adfer. Yn y 1840au cofnododd Samuel Lewis yr hyn a wyddid amdani: chwythwyd tŵr yr eglwys gyntaf i lawr yn 1331, ac yn 1457 llosgwyd yr eglwys gyfan.[[cite:f25b-lewis-wrexham]] I’w chodi eto, rhoddwyd maddeueb o ddeugain niwrnod, i bara am bum mlynedd, i bawb a gyfrannai at y gwaith, a chodwyd yr eglwys newydd tua 1472, gyda gwydr i’w ffenestri o Normandi.[[cite:f25b-lewis-wrexham]] Ni orffennwyd y tŵr tan tua 1506, fel y dangosai dyddiad ar yr adeilad.[[cite:f25b-lewis-wrexham]]",
        "Cyfrifai Lewis San Silyn ymhlith eglwysi gorau Cymru. Nododd yr eryr pres a ddefnyddid fel darllenfa, a brynwyd i’r plwyf yn 1524 gan John ab Gruffudd ab Dafydd ac a oedd yn dal ar waith yn ei ddydd ef, ac yn y fynwent fedd Elihu Yale, y mae ei feddargraff yn dweud iddo gael ei eni yn America, ei fagu yn Ewrop, teithio yn Affrica a phriodi yn Asia.[[cite:f25b-lewis-wrexham]]",
        "## Ffair fawr mis Mawrth",
        "Codai’r eglwys uwchben marchnad brysur. Yn oes Lewis cynhelid marchnad ar ddydd Llun a dydd Iau, ac o holl ffeiriau’r dref ffair mis Mawrth oedd y fwyaf yng Ngogledd Cymru: dechreuai ar 23 Mawrth a phara bedwar diwrnod ar ddeg.[[cite:f25b-lewis-wrexham]] Paratowyd pum llain fawr â siopau a stondinau i’r masnachwyr, a ddeuai nid yn unig o’r wlad o gwmpas ond o bellafoedd y deyrnas.[[cite:f25b-lewis-wrexham]]",
        "Deuai masnachwyr Cymreig â gwlanenni o bob math, brethyn cymysg, lliain bras, ceffylau, gwartheg a defaid. Gosodai’r masnachwyr o bell liain o Iwerddon, brethyn o Swydd Efrog a nwyddau Birmingham, Sheffield a Manceinion, ac am amser maith prynai llawer o Ogledd Cymru ei gyflenwad o’r pethau hynny am weddill y flwyddyn yn Wrecsam.[[cite:f25b-lewis-wrexham]]",
        "## Glo, haearn a chanonau",
        "O amgylch y dref farchnad roedd plwyf cyfoethog o fwynau. Disgrifiodd Lewis blwyf tua deuddeng milltir o hyd, gyda melinau papur ar y Clywedog yn Esclys, mwyngloddiau plwm a glofeydd yn y Mwynglawdd, rhagor o lofeydd ym Mrychdyn a Brymbo, ac ym Mrymbo y gweithfeydd haearn a sefydlodd John Wilkinson.[[cite:f25b-lewis-wrexham]] Âi’r pyllau i lawr gan llath a mwy, rhai cyn ddyfned â dau gant, ac roedd y gwythiennau glo rhwng deunaw modfedd a phymtheg troedfedd o drwch.[[cite:f25b-lewis-wrexham]]",
        "Ym Mersham bu John a William Wilkinson yn bwrw canonau, nid yn unig i lywodraeth Prydain ond i wledydd tramor, Rwsia yn eu plith. Erbyn dydd Lewis roedd y gweithfeydd hynny’n adfail, a rhan ohonynt wedi’i throi’n felin ŷd, ond roedd mwynau plwm a haearn yn gyfoethog o hyd, a disgwyliai Lewis i’r gwaith godi eto pan fyddai masnach yn caniatáu.[[cite:f25b-lewis-wrexham]]",
        "## Ysgolion a chapeli",
        "Tyfodd dysg ochr yn ochr â masnach. Sefydlwyd yr ysgol ramadeg rad yn 1603 gan Valentine Broughton, henadur o Gaer, ac yn 1728 gwaddolwyd ysgol rad i fechgyn a merched dan ewyllys y Fonesig Dorothy Jeffreys.[[cite:f25b-lewis-wrexham]] Cyfrifodd Lewis hefyd addoldai yn y plwyf i’r Wesleaid, y Bedyddwyr, yr Annibynwyr, y Methodistiaid Calfinaidd a’r Presbyteriaid, a chapel Catholig.[[cite:f25b-lewis-wrexham]]",
        "O eglwys San Silyn a ailgodwyd i’r capeli, yr ysgolion, y pyllau a ffair fawr mis Mawrth, roedd Wrecsam y 1840au eisoes yn brifddinas brysur y gogledd-ddwyrain, tref farchnad Maelor Gymraeg ac Iâl ar ei ffordd i fod yn seithfed ddinas Cymru.",
    ],
)

ADD["event:The Coal Exchange opens"] = dict(
    en=[
        "## A Square Built on Gardens",
        "The building that has passed through so many changes stands where there was once a garden. Cadw’s record tells that the Exchange was built in 1884–86 to the design of Seward and Thomas on the site of the central gardens of Mount Stuart Square, and that it fills the whole middle of the square.[[cite:f25b-cadw-exchange]] Its main front faces south, of pale cream Corsham stone in a style drawn from the French Renaissance, with the Royal Arms crowning the pediment over the entrance.[[cite:f25b-cadw-exchange]] At the north-east corner steps rise to the porch of Barclays Bank, which has been in the building since it opened.[[cite:f25b-cadw-exchange]]",
        "## The Coal and Shipping Hall",
        "Beyond the entrance hall, with its panelled walls and the two lions that tell the tides, lies the heart of the building, the Coal and Shipping Hall. Its exchange floor is sunk in the middle and ringed by galleried tiers of offices in dark wood.[[cite:f25b-cadw-exchange]] The carving tells the story of the trade: dolphins alternate with trophies of pick, shovel and miner’s lamp, and the gallery rests on corbels of dragon and lion heads.[[cite:f25b-cadw-exchange]]",
        "At one end of the hall hangs a barometer, and at the other a clock flanked by dragons, with the words ‘Tempus Fugit’, time flies.[[cite:f25b-cadw-exchange]] A coved ceiling put in during the 1970s now hides the glazed roof that once lit the floor, but the gallery fronts with their swags, garlands and gilded columns can still be seen.[[cite:f25b-cadw-exchange]]",
        "## The Shipowners’ Square",
        "The square around the Exchange filled with the offices of the coal and shipping trade. Mount Stuart House, on the corner of James Street, was built in 1898 for John Cory and Sons Ltd, shipowners, to the design of H. Tudor Thornley, who also designed Beynon House in the square.[[cite:f25b-cadw-mountstuart]] It is of red brick with Bath stone dressings, and its first-floor board room has a plaster ceiling of fruit and garlands in the style of the late 1600s.[[cite:f25b-cadw-mountstuart]] The Cory company was still there in the 1990s, almost a century after the house was built.[[cite:f25b-cadw-mountstuart]]",
        "Opposite the Exchange’s main door, Baltic House fills most of the south side of the square.[[cite:f25b-cadw-exchange]] The names alone, Baltic and Mount Stuart, tell of a trade that reached across the seas and of the Bute family whose docks lay a short walk away.",
        "## One of the Great Buildings of Wales",
        "For all that it has seen, from the busiest coal floor in the world to closure in 1958 and new life as a hotel and hall, the Exchange has kept its place among the great buildings of the nation. Cadw gives it the high grade of II* as one of the most historically important commercial buildings in Wales, a building that shows the immense commercial power of the region in the late 1800s and early 1900s.[[cite:f25b-cadw-exchange]]",
        "The cheque for a million pounds, the telephone bells and the thousands who crossed its floor each day are gone, but the dragons, the lions and the miner’s lamps carved in its hall still tell whose labour built it: the colliers of the valleys, whose coal passed through this square on its way to the world.",
    ],
    cy=[
        "## Sgwâr a godwyd ar erddi",
        "Saif yr adeilad a welodd gymaint o newid lle bu gardd ar un adeg. Dywed cofnod Cadw i’r Gyfnewidfa gael ei chodi yn 1884–86 i gynllun Seward a Thomas ar safle gerddi canol Sgwâr Mount Stuart, a’i bod yn llenwi canol y sgwâr i gyd.[[cite:f25b-cadw-exchange]] Mae ei phrif wyneb yn wynebu’r de, o garreg Corsham hufen golau mewn arddull a dynnwyd o Ddadeni Ffrainc, ac Arfbais y Brenin yn coroni’r talcen uwchben y fynedfa.[[cite:f25b-cadw-exchange]] Yn y gornel ogledd-ddwyreiniol mae grisiau’n codi at gyntedd Banc Barclays, sydd wedi bod yn yr adeilad ers ei agor.[[cite:f25b-cadw-exchange]]",
        "## Neuadd y Glo a’r Llongau",
        "Y tu hwnt i’r cyntedd, gyda’i furiau paneli a’r ddau lew sy’n dangos y llanw, mae calon yr adeilad, Neuadd y Glo a’r Llongau. Mae llawr y gyfnewidfa wedi’i suddo yn y canol, a rhesi o swyddfeydd mewn orielau o bren tywyll o’i amgylch.[[cite:f25b-cadw-exchange]] Mae’r cerfiadau’n adrodd hanes y fasnach: dolffiniaid bob yn ail â thlysau o gaib, rhaw a lamp glöwr, a’r oriel yn gorffwys ar gorbelau o bennau dreigiau a llewod.[[cite:f25b-cadw-exchange]]",
        "Ar un pen i’r neuadd mae baromedr, ac ar y llall gloc rhwng dreigiau, gyda’r geiriau ‘Tempus Fugit’, mae amser yn hedfan.[[cite:f25b-cadw-exchange]] Mae nenfwd crwm a osodwyd yn y 1970au bellach yn cuddio’r to gwydr a fu’n goleuo’r llawr, ond gellir gweld o hyd flaenau’r orielau gyda’u plethau, eu garlantau a’u colofnau euraid.[[cite:f25b-cadw-exchange]]",
        "## Sgwâr y perchnogion llongau",
        "Llanwodd y sgwâr o amgylch y Gyfnewidfa â swyddfeydd masnach y glo a’r llongau. Codwyd Tŷ Mount Stuart, ar gornel Stryd James, yn 1898 i John Cory a’i Feibion, perchnogion llongau, i gynllun H. Tudor Thornley, a gynlluniodd Dŷ Beynon yn y sgwâr hefyd.[[cite:f25b-cadw-mountstuart]] Mae o frics coch gyda cherrig nadd o Gaerfaddon, ac mae gan yr ystafell fwrdd ar y llawr cyntaf nenfwd plastr o ffrwythau a garlantau yn arddull diwedd y 1600au.[[cite:f25b-cadw-mountstuart]] Roedd cwmni Cory yno o hyd yn y 1990au, bron ganrif wedi codi’r tŷ.[[cite:f25b-cadw-mountstuart]]",
        "Gyferbyn â phrif ddrws y Gyfnewidfa, mae Tŷ Baltic yn llenwi’r rhan fwyaf o ochr ddeheuol y sgwâr.[[cite:f25b-cadw-exchange]] Mae’r enwau eu hunain, Baltic a Mount Stuart, yn sôn am fasnach a gyrhaeddai dros y moroedd ac am deulu Bute, yr oedd eu dociau dafliad carreg i ffwrdd.",
        "## Un o adeiladau mawr Cymru",
        "Er gwaethaf popeth a welodd, o lawr glo prysuraf y byd i’w chau yn 1958 a bywyd newydd fel gwesty a neuadd, mae’r Gyfnewidfa wedi cadw ei lle ymhlith adeiladau mawr y genedl. Rhydd Cadw radd uchel II* iddi fel un o’r adeiladau masnachol pwysicaf yn hanes Cymru, adeilad sy’n dangos grym masnachol aruthrol y rhanbarth ar ddiwedd y 1800au a dechrau’r 1900au.[[cite:f25b-cadw-exchange]]",
        "Mae’r siec am filiwn o bunnau, y clychau ffôn a’r miloedd a groesai ei llawr bob dydd wedi mynd, ond mae’r dreigiau, y llewod a’r lampau glöwr a gerfiwyd yn ei neuadd yn dal i ddweud llafur pwy a’i cododd: glowyr y cymoedd, yr âi eu glo drwy’r sgwâr hwn ar ei ffordd i’r byd.",
    ],
)

ADD["battle:caergybi961"] = dict(
    en=[
        "## The Clas of Cybi",
        "The church that outlasted the fleets was more than a parish church. It was a clas, a community of clergy, and its head was styled the penclas.[[cite:f25b-lloyd1-clas]] Like every important clas it had out-stations, each served by its members, which in time became chapels of the mother church: Cybi’s had chapels at Bodedern, Llandrygarn and Bodwrog.[[cite:f25b-lloyd1-clas]]",
        "Samuel Lewis recorded that the church was later made collegiate, with a provost and twelve prebendaries, and that on the better authority it was founded in that form by Hwfa ap Cynddelw in the reign of Owain Gwynedd, who came to the throne in 1137. The college lasted until the dissolution of the monasteries.[[cite:f25b-lewis-holyhead]]",
        "## Cybi and Seiriol",
        "Cybi’s house at the western tip of Môn had a partner at its eastern end, Seiriol’s clas at Penmon, with its offshoot on the island of Ynys Seiriol.[[cite:f25b-lloyd1-clas]] Lloyd recalls the story told of the two founders: that they journeyed once a week to meet each other at the wells of Clorach, in the middle of Anglesey, so that Cybi, always facing the sun on his way, became Cybi Felyn, Cybi the Swarthy, while Seiriol, with the sun on his back, stayed Seiriol Wyn, Seiriol the Fair.[[cite:f25b-lloyd1-clas]]",
        "It was these communities, Lloyd notes, that bore the brunt of the first attacks from the sea at the end of the eighth century, and the heathen are first recorded in the Welsh annals in 850. The raid of 961 was far from the first that Caer Gybi had seen.[[cite:f25b-lloyd1-clas]]",
        "## Caswallon and the Irish",
        "Holyhead also remembered an older victory over raiders from the west. Samuel Lewis tells that in the fifth century a fleet from Ireland under a leader named Serigi landed on the coast of Môn and took up a fortified station there.[[cite:f25b-lewis-holyhead]] Einion Yrth, who then ruled in the west, sent his eldest son, Caswallon Lawhir, Caswallon of the Long Hand, who drew the raiders into battle, drove them from the island and killed their leader with his own hand.[[cite:f25b-lewis-holyhead]] A place near the town is still called Carreg y Gwyddel, the Irishman’s Rock.[[cite:f25b-lewis-holyhead]]",
        "## The Road to Dublin",
        "In later centuries the sea that had brought raiders brought trade and travellers instead. Lewis records that packets sailed from Holyhead to Dublin in the reign of William III, and that by his day it was the chief station of the post-office packets carrying the mails to Ireland, with a new pier and one of the finest lighthouses in the kingdom at its end.[[cite:f25b-lewis-holyhead]]",
        "Out on its rock some five miles west of the town, the South Stack lighthouse had changed the coast. In the forty years before 1808 seventy-three ships were lost there, and in the forty years after it was built, only four.[[cite:f25b-lewis-holyhead]] From Roman fort to clas, college and mail port, Caer Gybi has looked across the water to Ireland in every age, just as it did on the day the sons of Olaf came.",
    ],
    cy=[
        "## Clas Cybi",
        "Roedd yr eglwys a oroesodd y llyngesau yn fwy nag eglwys blwyf. Clas ydoedd, cymuned o glerigwyr, a gelwid ei phennaeth yn benclas.[[cite:f25b-lloyd1-clas]] Fel pob clas pwysig roedd ganddi allorsafoedd, pob un dan ofal ei haelodau, a ddaeth ymhen amser yn gapeli i’r fam-eglwys: roedd gan glas Cybi gapeli ym Modedern, Llandrygarn a Bodwrog.[[cite:f25b-lloyd1-clas]]",
        "Cofnododd Samuel Lewis i’r eglwys gael ei gwneud yn golegol yn ddiweddarach, gyda phrofost a deuddeg prebendari, ac mai Hwfa ap Cynddelw a’i sefydlodd felly, yn ôl yr awdurdod gorau, yn oes Owain Gwynedd, a ddaeth i’r orsedd yn 1137. Parhaodd y coleg hyd at ddiddymu’r mynachlogydd.[[cite:f25b-lewis-holyhead]]",
        "## Cybi a Seiriol",
        "Roedd gan dŷ Cybi ym mhen gorllewinol Môn gymar yn y pen dwyreiniol, clas Seiriol ym Mhenmon, gyda’i gangen ar Ynys Seiriol.[[cite:f25b-lloyd1-clas]] Mae Lloyd yn cofio’r hanes a adroddir am y ddau sefydlydd: eu bod yn teithio unwaith yr wythnos i gyfarfod â’i gilydd wrth ffynhonnau Clorach, yng nghanol Môn, fel y daeth Cybi, a’i wyneb at yr haul bob tro, yn Gybi Felyn, tra arhosodd Seiriol, a’r haul ar ei gefn, yn Seiriol Wyn.[[cite:f25b-lloyd1-clas]]",
        "Y cymunedau hyn, medd Lloyd, a ddioddefodd waethaf yn yr ymosodiadau cyntaf o’r môr ar ddiwedd yr wythfed ganrif, a chofnodir y paganiaid gyntaf yn yr annalau Cymreig yn 850. Roedd cyrch 961 ymhell o fod y cyntaf a welodd Caer Gybi.[[cite:f25b-lloyd1-clas]]",
        "## Caswallon a’r Gwyddyl",
        "Cofiai Caergybi hefyd fuddugoliaeth hŷn ar ymosodwyr o’r gorllewin. Dywed Samuel Lewis i lynges o Iwerddon dan arweinydd o’r enw Serigi lanio ar arfordir Môn yn y bumed ganrif a chodi gwersyll caerog yno.[[cite:f25b-lewis-holyhead]] Anfonodd Einion Yrth, a deyrnasai yn y gorllewin bryd hynny, ei fab hynaf, Caswallon Law Hir, a dynnodd yr ymosodwyr i frwydr, eu gyrru o’r ynys a lladd eu harweinydd â’i law ei hun.[[cite:f25b-lewis-holyhead]] Gelwir lle ger y dref o hyd yn Garreg y Gwyddel.[[cite:f25b-lewis-holyhead]]",
        "## Y ffordd i Ddulyn",
        "Mewn canrifoedd diweddarach daeth y môr a fu’n dwyn ymosodwyr â masnach a theithwyr yn eu lle. Cofnoda Lewis fod llongau post yn hwylio o Gaergybi i Ddulyn yn oes Wiliam III, ac mai erbyn ei ddydd ef hi oedd prif orsaf llongau’r post a gludai’r llythyrau i Iwerddon, gyda morglawdd newydd ac un o oleudai gorau’r deyrnas ar ei ben.[[cite:f25b-lewis-holyhead]]",
        "Ar ei graig tua phum milltir i’r gorllewin o’r dref, roedd goleudy Ynys Lawd wedi newid yr arfordir. Yn y deugain mlynedd cyn 1808 collwyd saith deg tair o longau yno, ac yn y deugain mlynedd wedi ei godi, dim ond pedair.[[cite:f25b-lewis-holyhead]] O gaer Rufeinig i glas, coleg a phorthladd y post, mae Caer Gybi wedi edrych dros y dŵr at Iwerddon ym mhob oes, yn union fel y gwnaeth ar y dydd y daeth meibion Abloec.",
    ],
)

ADD["battle:gower970"] = dict(
    en=[
        "## The Chronicle of Owain’s Court",
        "Einion’s father took care that the record of his house would last. Lloyd shows that both the chronicle and the genealogies in Harleian MS 3859, the oldest copy of the Welsh annals, were compiled in the reign of Owain ap Hywel Dda.[[cite:f25b-lloyd1-345]] The chronicle was based on the annals kept at St Davids, and it was meant to reach the year 977, the year of Einion’s second raid into Gower.[[cite:f25b-lloyd1-345]]",
        "After the chronicle came the pedigrees: first Owain’s own, tracing his line from Cunedda, Maelgwn and Rhodri the Great, then his mother’s, going back to Voteporix of Dyfed and his father, Agricola of the Long Hand.[[cite:f25b-lloyd1-345]] Lloyd thought Owain wished to show himself the one lawful heir of the ancient royal lines of north and south alike.[[cite:f25b-lloyd1-345]]",
        "## Maredudd, Einion’s Brother",
        "When Einion fell in 984, his place at his father’s side passed to his brother. Owain was now growing too old for war, and Maredudd ab Owain proved his mettle at the very start by winning Gwynedd from Cadwallon ab Ieuaf in 986.[[cite:f25b-lloyd1-345]] He held both north and south, led a raid into Maes Hyfaidd, the plain of Radnor, and redeemed captives from the Norse by paying a large ransom, and the Bruts call him ‘most famous king of the Britons’.[[cite:f25b-lloyd1-345]] Through his reign there were movements in favour of his nephew, Edwin ab Einion, Einion’s son.[[cite:f25b-lloyd1-345]]",
        "## Gower After the Normans",
        "A century later the land that Einion had twice crossed fell to newcomers. Henry I gave the lordship of Gower to his friend Earl Henry of Warwick, who fixed its centre at the mouth of the Tawe and so became the founder of Swansea.[[cite:f25b-lloyd2-gower]] English settlers came into the southern, peninsular half of the commote, and so began the distinction between Welsh and English Gower, which Lloyd saw still alive in his own day.[[cite:f25b-lloyd2-gower]] Earl Henry died in 1119, and his son Roger followed him in the earldom and in the lordship of Gower.[[cite:f25b-lloyd2-gower]]",
        "## Back Across the Loughor",
        "The Cymry did not give Gower up. On 1 January 1136 Hywel ap Maredudd of Brycheiniog came down on the plains of Gower and won a battle between Loughor and Swansea, in which the Cymry had their first taste of victory, and which was the signal for a rising across the whole of the south.[[cite:f25b-lloyd2-gower]]",
        "About 1151 the brothers Maredudd and Rhys, sons of Gruffudd ap Rhys and so of the line of Einion, crossed the Loughor into Gower and destroyed the castle that guarded the river crossing.[[cite:f25b-lloyd2-gower]] Rhys was the future Lord Rhys. The road that Einion ab Owain had taken in the 970s was taken again, nearly two hundred years later, by princes of his own blood.",
    ],
    cy=[
        "## Cronicl llys Owain",
        "Gofalodd tad Einion y byddai cofnod ei dŷ yn para. Dengys Lloyd mai yn oes Owain ap Hywel Dda y lluniwyd y cronicl a’r achau yn Llawysgrif Harley 3859, y copi hynaf o’r annalau Cymreig.[[cite:f25b-lloyd1-345]] Seiliwyd y cronicl ar yr annalau a gedwid yn Nhyddewi, a’r bwriad oedd iddo gyrraedd y flwyddyn 977, blwyddyn ail gyrch Einion i Ŵyr.[[cite:f25b-lloyd1-345]]",
        "Ar ôl y cronicl daeth yr achau: yn gyntaf ach Owain ei hun, yn olrhain ei linach o Gunedda, Maelgwn a Rhodri Mawr, yna ach ei fam, yn mynd yn ôl at Wortepir o Ddyfed a’i dad, Agricola Lawhir.[[cite:f25b-lloyd1-345]] Credai Lloyd fod Owain am ddangos mai ef oedd unig etifedd cyfreithlon hen linachau brenhinol y gogledd a’r de fel ei gilydd.[[cite:f25b-lloyd1-345]]",
        "## Maredudd, brawd Einion",
        "Pan syrthiodd Einion yn 984, aeth ei le wrth ochr ei dad i’w frawd. Roedd Owain bellach yn heneiddio’n ormodol i ryfel, a phrofodd Maredudd ab Owain ei werth o’r cychwyn drwy ennill Gwynedd oddi ar Gadwallon ab Ieuaf yn 986.[[cite:f25b-lloyd1-345]] Daliodd y gogledd a’r de, arweiniodd gyrch i Faes Hyfaidd, gwastadedd Maesyfed, a phrynodd gaethion yn ôl oddi wrth y Llychlynwyr am bridwerth mawr, a geilw’r Brutiau ef yn ‘glotfawrusaf frenin y Brytaniaid’.[[cite:f25b-lloyd1-345]] Drwy ei deyrnasiad bu symudiadau o blaid ei nai, Edwin ab Einion, mab Einion.[[cite:f25b-lloyd1-345]]",
        "## Gŵyr wedi’r Normaniaid",
        "Ganrif yn ddiweddarach syrthiodd y wlad y bu Einion yn ei chroesi ddwywaith i ddwylo newydd-ddyfodiaid. Rhoddodd Harri I arglwyddiaeth Gŵyr i’w gyfaill Iarll Harri o Warwick, a osododd ei chanol wrth aber Tawe a thrwy hynny sefydlu Abertawe.[[cite:f25b-lloyd2-gower]] Daeth gwladychwyr o Saeson i hanner deheuol y cwmwd, y penrhyn, ac felly y dechreuodd y gwahaniaeth rhwng Gŵyr Gymraeg a Gŵyr Saesneg, a welai Lloyd yn fyw o hyd yn ei ddydd ei hun.[[cite:f25b-lloyd2-gower]] Bu farw Iarll Harri yn 1119, a dilynodd ei fab Roger ef yn yr iarllaeth ac yn arglwyddiaeth Gŵyr.[[cite:f25b-lloyd2-gower]]",
        "## Yn ôl dros y Llwchwr",
        "Ni roddodd y Cymry Ŵyr i fyny. Ar 1 Ionawr 1136 daeth Hywel ap Maredudd o Frycheiniog i lawr ar wastadeddau Gŵyr ac ennill brwydr rhwng Casllwchwr ac Abertawe, lle cafodd y Cymry flas cyntaf ar fuddugoliaeth, a hynny’n arwydd i’r de i gyd godi.[[cite:f25b-lloyd2-gower]]",
        "Tua 1151 croesodd y brodyr Maredudd a Rhys, meibion Gruffudd ap Rhys ac felly o linach Einion, afon Llwchwr i Ŵyr a dinistrio’r castell a warchodai’r rhyd.[[cite:f25b-lloyd2-gower]] Rhys oedd yr Arglwydd Rhys yn y dyfodol. Cerddwyd y ffordd a gymerodd Einion ab Owain yn y 970au eto, bron ddau gan mlynedd yn ddiweddarach, gan dywysogion o’i waed ei hun.",
    ],
)

ADD["place:kidwelly-tinplate"] = dict(
    en=[
        "## Kidwelly in Lewis’s Day",
        "The works and the castle share a town, and a century after Charles Gwynn began, Samuel Lewis described it. Kidwelly lay low on the banks of the Gwendraeth Fach, which divided it into two parts, the Old Town on the western side and the New Town, joined by a handsome stone bridge.[[cite:f25b-lewis-kidwelly]] It was an incorporated market town with its own mayor, still governed by the charter that James I had granted on 7 August 1618.[[cite:f25b-lewis-kidwelly]]",
        "## The Castle Above the River",
        "Above the Old Town, on a bold rocky height on the western side of the river, stood the castle. Lewis thought its remains better preserved than any other of their kind in Wales: a square of strong walls with massive round towers at the corners, bastions between, and a magnificent gateway between two round towers on the west, with many of the state rooms almost entire.[[cite:f25b-lewis-kidwelly]] The works by the Gwendraeth grew up in the shadow of that fortress.",
        "The town had a church history as long as its castle’s. Lewis records that at Penallt, near Kidwelly, a small priory of Benedictine monks was founded about 1130 by Roger, bishop of Salisbury, who dedicated it to St Mary and made it a cell of Sherborne Abbey in Dorset; it lasted until the dissolution, when its revenue was £38.[[cite:f25b-lewis-kidwelly]]",
        "## A Harbour Lost to Sand",
        "Kidwelly had once owed its importance to its river, navigable to within half a mile of the great bay of Carmarthen. But sand built up a dangerous bar across its mouth, the navigation was choked, and the town’s once flourishing commerce declined.[[cite:f25b-lewis-kidwelly]] The opening of collieries and copper works at Llanelli, to which Kidwelly was a creek, drew much of its trade away.[[cite:f25b-lewis-kidwelly]] In the 1840s the only exports were coal, shipped across the Bristol Channel, and corn, cheese and other farm produce sent to Bristol.[[cite:f25b-lewis-kidwelly]]",
        "## Kymer’s Canal",
        "Coal had long been the hope of the district. About 1766 a private man, Mr Kymer, made docks half a mile from the town and a short canal to carry coal from the mouths of the neighbouring pits to the ships in the harbour.[[cite:f25b-lewis-kidwelly]]",
        "Lewis noted too that iron and tin had both been worked at Kidwelly. By his day the iron works had been given up altogether, and the tin works were carried on only on a very limited scale.[[cite:f25b-lewis-kidwelly]] That was not the end of the story. The chimney of 1912 and the cold roll engine house of 1919 that still stand belong to the years long after Lewis wrote, when the works rolled plate again in the great age of Welsh tinplate, and the oldest tinplate works left standing in Britain carried the craft of Kidwelly into the twentieth century.",
    ],
    cy=[
        "## Cydweli yn oes Lewis",
        "Mae’r gwaith a’r castell yn rhannu tref, a chanrif wedi i Charles Gwynn ddechrau, disgrifiodd Samuel Lewis hi. Gorweddai Cydweli’n isel ar lannau’r Gwendraeth Fach, a’i rhannai’n ddwy ran, yr Hen Dref ar yr ochr orllewinol a’r Dref Newydd, a phont garreg hardd rhyngddynt.[[cite:f25b-lewis-kidwelly]] Roedd yn dref farchnad gorfforedig â’i maer ei hun, a’i llywodraethu o hyd dan y siarter a roddodd Iago I ar 7 Awst 1618.[[cite:f25b-lewis-kidwelly]]",
        "## Y castell uwchben yr afon",
        "Uwchben yr Hen Dref, ar graig uchel ar ochr orllewinol yr afon, safai’r castell. Credai Lewis fod ei olion mewn gwell cyflwr nag unrhyw un arall o’u math yng Nghymru: sgwâr o furiau cryfion gyda thyrau crwn enfawr ar y corneli, cadarnleoedd rhyngddynt, a phorth godidog rhwng dau dŵr crwn ar y gorllewin, a llawer o’r ystafelloedd mawr bron yn gyfan.[[cite:f25b-lewis-kidwelly]] Tyfodd y gwaith ar lan y Gwendraeth yng nghysgod y gaer honno.",
        "Roedd hanes eglwysig y dref cyn hyned â hanes ei chastell. Cofnoda Lewis i briordy bach o fynaich Benedictaidd gael ei sefydlu ym Mhenallt, ger Cydweli, tua 1130 gan Roger, esgob Salisbury, a’i cysegrodd i Fair a’i wneud yn gell i Abaty Sherborne yn Dorset; parhaodd hyd y diddymu, pan oedd ei incwm yn £38.[[cite:f25b-lewis-kidwelly]]",
        "## Harbwr a gollwyd i’r tywod",
        "Bu Cydweli unwaith yn ddyledus am ei phwysigrwydd i’w hafon, y gellid hwylio arni hyd at hanner milltir o fae mawr Caerfyrddin. Ond cododd tywod far peryglus ar draws ei haber, tagwyd y fordwyaeth, a dirywiodd masnach y dref a fu unwaith yn ffynnu.[[cite:f25b-lewis-kidwelly]] Tynnodd agor glofeydd a gweithfeydd copr yn Llanelli, yr oedd Cydweli’n gilfach iddi, lawer o’i masnach i ffwrdd.[[cite:f25b-lewis-kidwelly]] Yn y 1840au yr unig allforion oedd glo, a gludid dros Fôr Hafren, ac ŷd, caws a chynnyrch fferm arall a anfonid i Fryste.[[cite:f25b-lewis-kidwelly]]",
        "## Camlas Kymer",
        "Glo fu gobaith yr ardal ers tro. Tua 1766 gwnaeth gŵr preifat, Mr Kymer, ddociau hanner milltir o’r dref a chamlas fer i gludo glo o enau’r pyllau cyfagos i’r llongau yn yr harbwr.[[cite:f25b-lewis-kidwelly]]",
        "Nododd Lewis hefyd fod haearn a thun ill dau wedi’u gweithio yng Nghydweli. Erbyn ei ddydd ef roedd y gwaith haearn wedi’i roi heibio’n llwyr, a’r gwaith tun yn cael ei gynnal ar raddfa fach iawn yn unig.[[cite:f25b-lewis-kidwelly]] Nid dyna ddiwedd yr hanes. Mae simnai 1912 a thŷ injan y rholiau oer o 1919 sy’n sefyll o hyd yn perthyn i’r blynyddoedd ymhell wedi i Lewis ysgrifennu, pan oedd y gwaith yn rholio plât eto yn oes fawr tunplat Cymru, a’r gwaith tunplat hynaf sy’n sefyll ym Mhrydain yn cario crefft Cydweli i’r ugeinfed ganrif.",
    ],
)

ADD["person:tudur-sant"] = dict(
    en=[
        "## Darowen, Owain’s Oak",
        "The hills of Montgomeryshire where Tudur’s name lives on were described by Samuel Lewis in the 1840s. The name Darowen, he wrote, means Owain’s oak, or Owain’s forest, and the parish is bounded on the north-west by the Dyfi and on the north-east by the Twymyn, which flows into the Dyfi at its northern end.[[cite:f25b-lewis-darowen]] Of its nine thousand acres only about four thousand were enclosed and farmed; the rest were commons used as sheepwalks. Peat was cut for the neighbourhood, there were three small lead mines, and flannel was made.[[cite:f25b-lewis-darowen]]",
        "## Noddfa, the Place of Refuge",
        "Tudur’s church stands in the township of Noddfa, and Lewis explained that the name means a place of refuge.[[cite:f25b-lewis-darowen]] Its bounds seem to have been marked by three stones: one called Carreg Noddfa, about a mile to the east; another large stone, rising nearly three yards above the ground, about a mile to the south; and a smaller one about the same distance to the north-east.[[cite:f25b-lewis-darowen]] The saint’s church was a sanctuary, and Lewis could still name the stones that marked its refuge.",
        "The vicarage of Darowen was founded in 1545 by Bishop Robert Warton, at the request of Richard ap Gruffudd, the rector.[[cite:f25b-lewis-darowen]]",
        "## A School in Tudur’s Parish",
        "Darowen also had its place in the great story of Welsh learning. One of the Welsh circulating schools of Griffith Jones, rector of Llanddowror, had lately been held there.[[cite:f25b-lewis-darowen]] Lewis explained how those schools worked: each was held for a year or two in one place, long enough to teach its scholars to read, and then moved on, and after Griffith Jones’s death they were carried on by Mrs Bevan of Laugharne, who left £10,000 for their support.[[cite:f25b-lewis-darowen]] In Lewis’s day the parish had chapels of the Independents and the Calvinistic and Wesleyan Methodists, whose Sunday schools taught about two hundred children.[[cite:f25b-lewis-darowen]]",
        "## Marchell in the Glass of Llandyrnog",
        "Tudur’s family is remembered far beyond Cyfeiliog. Baring-Gould and Fisher thought that his sister Marchell and two of the brothers, Teyrnog and Deifer, settled in the Vale of Clwyd to lead the life of hermits, with their cells on the very spots where their churches stand today, while the other two brothers settled in Anglesey and Montgomeryshire.[[cite:f25b-lbs-marchell]] In the chancel window of Llandyrnog church a figure of ‘Sca Marcella’ in fifteenth-century glass holds a closed book in her right hand and a palm branch in her left.[[cite:f25b-lbs-marchell]]",
        "## Tyfrydog’s Stone",
        "In Anglesey their brother Tyfrydog is the patron of Llandyfrydog, and, like Tudur, he is said to have been a saint of Bardsey.[[cite:f25b-lbs-tyfrydog]] Near the holy wells of Cybi and Seiriol on Clorach farm stands a standing stone a little over four feet high called Lleidr Tyfrydog, Tyfrydog’s Thief. Local tradition tells that a man who stole the books of the church was turned into the stone by the saint as he carried them away.[[cite:f25b-lbs-tyfrydog]]",
        "From Clorach in Môn to Llandyrnog in the Vale of Clwyd and Darowen in the hills, the children of Hawystl Gloff left their names on the land of Wales, and in the township of the refuge, Tudur’s church still keeps his.",
    ],
    cy=[
        "## Darowen, derwen Owain",
        "Disgrifiwyd bryniau Maldwyn lle mae enw Tudur yn fyw o hyd gan Samuel Lewis yn y 1840au. Ystyr yr enw Darowen, meddai, yw derwen Owain, neu goedwig Owain, ac mae’r plwyf yn ffinio â’r Ddyfi ar y gogledd-orllewin ac â’r Twymyn ar y gogledd-ddwyrain, sy’n llifo i’r Ddyfi yn ei ben gogleddol.[[cite:f25b-lewis-darowen]] O’i naw mil o erwau dim ond tua phedair mil a oedd wedi’u cau a’u ffermio; tir comin i ddefaid oedd y gweddill. Torrid mawn i’r gymdogaeth, roedd tri mwynglawdd plwm bach, a gwneid gwlanen.[[cite:f25b-lewis-darowen]]",
        "## Noddfa, y man nawdd",
        "Saif eglwys Tudur yn nhreflan Noddfa, ac esboniodd Lewis mai man nawdd yw ystyr yr enw.[[cite:f25b-lewis-darowen]] Mae’n debyg i’w ffiniau gael eu nodi gan dair carreg: un o’r enw Carreg Noddfa, tua milltir i’r dwyrain; carreg fawr arall, bron dair llath uwchben y ddaear, tua milltir i’r de; ac un lai tua’r un pellter i’r gogledd-ddwyrain.[[cite:f25b-lewis-darowen]] Noddfa oedd eglwys y sant, a gallai Lewis enwi’r cerrig a nodai ei nawdd o hyd.",
        "Sefydlwyd ficeriaeth Darowen yn 1545 gan yr Esgob Robert Warton, ar gais Richard ap Gruffudd, y rheithor.[[cite:f25b-lewis-darowen]]",
        "## Ysgol ym mhlwyf Tudur",
        "Mae gan Darowen hefyd ei lle yn hanes mawr dysg yng Nghymru. Bu un o ysgolion cylchynol Griffith Jones, rheithor Llanddowror, yno yn ddiweddar.[[cite:f25b-lewis-darowen]] Esboniodd Lewis sut y gweithiai’r ysgolion hynny: cynhelid pob un am flwyddyn neu ddwy mewn un lle, yn ddigon hir i ddysgu’r disgyblion i ddarllen, ac yna symud ymlaen, ac wedi marw Griffith Jones fe’u cynhaliwyd gan Mrs Bevan o Dalacharn, a adawodd £10,000 i’w cynnal.[[cite:f25b-lewis-darowen]] Yn oes Lewis roedd gan y plwyf gapeli’r Annibynwyr a’r Methodistiaid Calfinaidd a Wesleaidd, ac roedd eu hysgolion Sul yn dysgu tua dau gant o blant.[[cite:f25b-lewis-darowen]]",
        "## Marchell yng ngwydr Llandyrnog",
        "Cofir teulu Tudur ymhell y tu hwnt i Gyfeiliog. Credai Baring-Gould a Fisher i’w chwaer Marchell a dau o’r brodyr, Teyrnog a Deifer, ymsefydlu yn Nyffryn Clwyd i fyw bywyd meudwyaid, a’u celloedd ar yr union fannau lle saif eu heglwysi heddiw, tra ymsefydlodd y ddau frawd arall ym Môn ac ym Maldwyn.[[cite:f25b-lbs-marchell]] Yn ffenestr cangell eglwys Llandyrnog mae llun o ‘Sca Marcella’ mewn gwydr o’r bymthegfed ganrif yn dal llyfr caeedig yn ei llaw dde a changen palmwydd yn ei llaw chwith.[[cite:f25b-lbs-marchell]]",
        "## Carreg Tyfrydog",
        "Ym Môn mae eu brawd Tyfrydog yn nawddsant Llandyfrydog, ac fel Tudur dywedir iddo fod yn un o saint Enlli.[[cite:f25b-lbs-tyfrydog]] Ger ffynhonnau sanctaidd Cybi a Seiriol ar fferm Clorach saif maen hir ychydig dros bedair troedfedd o uchder o’r enw Lleidr Tyfrydog. Yn ôl traddodiad lleol, troes y sant ŵr a ddygodd lyfrau’r eglwys yn garreg wrth iddo eu cario ymaith.[[cite:f25b-lbs-tyfrydog]]",
        "O Glorach ym Môn i Landyrnog yn Nyffryn Clwyd a Darowen yn y bryniau, gadawodd plant Hawystl Gloff eu henwau ar dir Cymru, ac yn nhreflan y nawdd mae eglwys Tudur yn dal i gadw ei enw ef.",
    ],
)

ADD["event:Llywelyn marries Siwan"] = dict(
    en=[
        "## Easter at Cambridge",
        "Behind the novel and the play lies the record of a real working life, and the historian J. E. Lloyd traced it through the royal rolls. After the war of 1211, Llywelyn, no doubt with Joan beside him, was persuaded to spend the Easter of 1212 with King John at Cambridge.[[cite:f25b-lloyd2-joan]]",
        "Later that summer, when John had gathered a great army against Wales, letters from more than one quarter, one of them written by Joan, warned him of a plot among his barons to betray him or take him prisoner during the campaign, and on the 16th of the month he called off all the preparations for the muster.[[cite:f25b-lloyd2-joan]] Lloyd thought she had the safety of her husband, as well as of her father, in mind.[[cite:f25b-lloyd2-joan]] The great onslaught on Llywelyn shrank to an order for the fleet gathered at Chester to sail round the coast of North Wales.[[cite:f25b-lloyd2-joan]]",
        "## Hostages Brought Home",
        "Her pleading brought Welsh hostages home. In December 1214, at Monmouth, John ordered four of Llywelyn’s hostages to be handed back, in answer, as the king himself said, to the petition of his daughter Joan.[[cite:f25b-lloyd2-joan]] It was a small mercy in a hard time, and it came through her.",
        "## The Manors of Rothley and Condover",
        "Under the young Henry III her work went on. Joan prepared the way for a conference at Shrewsbury in September 1224 by meeting the king at Worcester, and in February 1225 she was rewarded with the royal manor of Rothley in Leicestershire.[[cite:f25b-lloyd2-joan]] Llywelyn in turn sent the king a gift of goshawks, falcons and sparrowhawks, which Lloyd called a fit compliment from the lord of the crags of Eryri.[[cite:f25b-lloyd2-joan]]",
        "At the end of August 1226 Joan and Llywelyn came with their son Dafydd to meet the king at Shrewsbury, and there she was given a second manor, Condover in Shropshire.[[cite:f25b-lloyd2-joan]] Husband and wife, Lloyd wrote, stood well with the English government and received many marks of its favour, while in Wales itself the power of Llywelyn grew.[[cite:f25b-lloyd2-joan]]",
        "## Advocate and Counsellor",
        "Lloyd’s judgement on her was plain. To the help of his wife Joan, both as advocate and counsellor, he wrote, there could be no doubt that Llywelyn was much indebted.[[cite:f25b-lloyd2-joan]] Her son Dafydd was the heir to whom Llywelyn meant to leave all his lands, and when the prince died on 11 April 1240 he left, in Lloyd’s words, a strong and prosperous principality ready to be handed on to the son of Joan.[[cite:f25b-lloyd2-joan]]",
        "The king’s daughter who came to Wales as a bride in 1205 had become Siwan, Lady of Wales, and through many years of peacemaking at Worcester, Shrewsbury and Westminster she had helped her husband build that principality.",
    ],
    cy=[
        "## Y Pasg yng Nghaergrawnt",
        "Y tu ôl i’r nofel a’r ddrama mae cofnod bywyd gwaith go iawn, ac olrheiniodd yr hanesydd J. E. Lloyd ef drwy roliau’r brenin. Wedi rhyfel 1211, perswadiwyd Llywelyn, a Siwan wrth ei ochr yn ddiau, i dreulio Pasg 1212 gyda’r Brenin John yng Nghaergrawnt.[[cite:f25b-lloyd2-joan]]",
        "Yn ddiweddarach yr haf hwnnw, pan oedd John wedi casglu byddin fawr yn erbyn Cymru, rhybuddiodd llythyrau o fwy nag un cyfeiriad, un ohonynt gan Siwan, ef am gynllwyn ymhlith ei farwniaid i’w fradychu neu ei ddal yn garcharor yn ystod yr ymgyrch, ac ar yr 16eg o’r mis galwodd yn ôl yr holl baratoadau i’r fyddin ymgynnull.[[cite:f25b-lloyd2-joan]] Credai Lloyd fod diogelwch ei gŵr, yn ogystal â’i thad, ar ei meddwl.[[cite:f25b-lloyd2-joan]] Crebachodd yr ymosodiad mawr ar Lywelyn yn orchymyn i’r llynges a gasglwyd yng Nghaer hwylio o amgylch arfordir Gogledd Cymru.[[cite:f25b-lloyd2-joan]]",
        "## Dwyn y gwystlon adref",
        "Daeth ei deisyfiad â gwystlon Cymreig adref. Ym mis Rhagfyr 1214, yn Nhrefynwy, gorchmynnodd John fod pedwar o wystlon Llywelyn i’w rhoi’n ôl, mewn ateb, fel y dywedodd y brenin ei hun, i ddeisyfiad ei ferch Siwan.[[cite:f25b-lloyd2-joan]] Trugaredd fechan mewn cyfnod caled oedd hi, a thrwyddi hi y daeth.",
        "## Maenorau Rothley a Condover",
        "Dan Harri III ifanc aeth ei gwaith yn ei flaen. Paratôdd Siwan y ffordd at gynhadledd yn Amwythig ym Medi 1224 drwy gyfarfod â’r brenin yng Nghaerwrangon, ac ym mis Chwefror 1225 fe’i gwobrwywyd â maenor frenhinol Rothley yn Swydd Gaerlŷr.[[cite:f25b-lloyd2-joan]] Anfonodd Llywelyn yntau rodd o hebogiaid, gweilch a chudyllod at y brenin, rhodd addas, meddai Lloyd, gan arglwydd creigiau Eryri.[[cite:f25b-lloyd2-joan]]",
        "Ar ddiwedd Awst 1226 daeth Siwan a Llywelyn gyda’u mab Dafydd i gyfarfod â’r brenin yn Amwythig, a chafodd hi yno ail faenor, Condover yn Swydd Amwythig.[[cite:f25b-lloyd2-joan]] Safai’r gŵr a’r wraig yn dda gyda llywodraeth Lloegr, ysgrifennodd Lloyd, gan dderbyn llawer arwydd o’i ffafr, tra tyfai grym Llywelyn yng Nghymru ei hun.[[cite:f25b-lloyd2-joan]]",
        "## Eiriolwr a chynghorwr",
        "Roedd barn Lloyd amdani’n eglur. Nid oedd amheuaeth, meddai, fod Llywelyn yn ddyledus iawn i gymorth ei wraig Siwan, fel eiriolwr a chynghorwr.[[cite:f25b-lloyd2-joan]] Ei mab Dafydd oedd yr etifedd y bwriadai Llywelyn adael ei holl diroedd iddo, a phan fu farw’r tywysog ar 11 Ebrill 1240 gadawodd, yng ngeiriau Lloyd, dywysogaeth gref a llewyrchus yn barod i’w throsglwyddo i fab Siwan.[[cite:f25b-lloyd2-joan]]",
        "Roedd merch y brenin a ddaeth i Gymru’n briodferch yn 1205 wedi dod yn Siwan, Arglwyddes Cymru, a thrwy flynyddoedd lawer o gymodi yng Nghaerwrangon, Amwythig a San Steffan roedd wedi helpu ei gŵr i adeiladu’r dywysogaeth honno.",
    ],
)

ADD["person:gwyddfarch"] = dict(
    en=[
        "## The Name of Meifod",
        "The memory of the anchorite reaches even into the name of his parish. Samuel Lewis wrote that some derived the name Meifod from Gwyddfarch’s warning voice, heard again and again in the valley at midnight by the workmen who had chosen a wrong site for the church, uttering the words ‘Ym a i fod’.[[cite:f25b-lewis-meifod]] Others took the name to mean a dwelling in open lowland, from the wide tract of fine open country in which the village lies, on the Efyrnwy.[[cite:f25b-lewis-meifod]]",
        "## The Churches of Meifod",
        "Lewis knew that the history of the churches was not simple. Besides the present church there had been two others: the first in honour of Gwyddfarch, and the second, beside it, dedicated to Tysilio.[[cite:f25b-lewis-meifod]] As late as 1701 Mr Pryce of Llanfyllin, writing to Mr Babington on 12 April of that year, said that he had seen their ruins.[[cite:f25b-lewis-meifod]] The third church, St Mary’s, the only one still standing, was consecrated in 1155.[[cite:f25b-lewis-meifod]]",
        "## Resting Place of the Princes of Powys",
        "The ground Gwyddfarch chose became the resting place of kings. Lewis records that Meifod was the burial place of several princes of Powys. Madog ap Maredudd, prince of Powys, was laid in the church of Tysilio at Meifod, and Gruffudd Maelor, Madog’s eldest son and lord of the lower half of Powys, was buried there in 1190.[[cite:f25b-lewis-meifod]] The church of Tysilio, Lewis explained, had been the burial place not only of Madog’s forefathers but of most of the princes of the lines of Merfyn and Cynfyn.[[cite:f25b-lewis-meifod]]",
        "## The Mother Church of Powys",
        "Meifod was more than a burial ground. J. E. Lloyd saw it as the old ecclesiastical metropolis of its district, the mother church whose authority could be traced as far afield as Llanfair Caereinion and Alberbury.[[cite:f25b-lloyd1-clas]] Every important clas, Lloyd explained, had its out-stations, served by its members, which in time became chapels of the mother church, and so the little oratory of the anchorite grew into the head church of a wide country.[[cite:f25b-lloyd1-clas]]",
        "## Gallt yr Ancr Today",
        "On the summit of Gallt yr Ancr, on whose brow Gwyddfarch had his cell, Lewis noted traces of an old British fortification, whose history is not known.[[cite:f25b-lewis-meifod]] In his day the village below had become one of the handsomest of the smaller towns of Wales, its houses built of stone and roofed with slate, on the road by which lime and coal were carried to the west.[[cite:f25b-lewis-meifod]]",
        "From the anchorite’s bed on the hill to the churches and the graves of princes in the valley, the story of Meifod still begins with Gwyddfarch, the holy man who settled where the church should stand and taught Tysilio to follow him.",
    ],
    cy=[
        "## Enw Meifod",
        "Mae cof am yr ancr yn cyrraedd hyd yn oed i enw ei blwyf. Ysgrifennodd Samuel Lewis fod rhai’n tarddu’r enw Meifod o lais rhybudd Gwyddfarch, a glywyd dro ar ôl tro yn y dyffryn ganol nos gan y gweithwyr a oedd wedi dewis safle anghywir i’r eglwys, yn llefaru’r geiriau ‘Ym a i fod’.[[cite:f25b-lewis-meifod]] Cymerai eraill fod yr enw’n golygu annedd ar dir isel agored, o’r tir eang, teg ac agored lle saif y pentref, ar yr Efyrnwy.[[cite:f25b-lewis-meifod]]",
        "## Eglwysi Meifod",
        "Gwyddai Lewis nad oedd hanes yr eglwysi’n syml. Heblaw’r eglwys bresennol bu dwy arall: y gyntaf er anrhydedd Gwyddfarch, a’r ail, wrth ei hochr, wedi’i chysegru i Dysilio.[[cite:f25b-lewis-meifod]] Mor ddiweddar ag 1701 dywedodd Mr Pryce o Lanfyllin, mewn llythyr at Mr Babington ar 12 Ebrill y flwyddyn honno, ei fod wedi gweld eu hadfeilion.[[cite:f25b-lewis-meifod]] Cysegrwyd y drydedd eglwys, eglwys Fair, yr unig un sy’n sefyll o hyd, yn 1155.[[cite:f25b-lewis-meifod]]",
        "## Gorffwysfa tywysogion Powys",
        "Daeth y tir a ddewisodd Gwyddfarch yn orffwysfa brenhinoedd. Cofnoda Lewis mai Meifod oedd man claddu sawl un o dywysogion Powys. Rhoddwyd Madog ap Maredudd, tywysog Powys, i orwedd yn eglwys Tysilio ym Meifod, a chladdwyd Gruffudd Maelor, mab hynaf Madog ac arglwydd hanner isaf Powys, yno yn 1190.[[cite:f25b-lewis-meifod]] Eglwys Tysilio, esboniodd Lewis, fu man claddu nid yn unig hynafiaid Madog ond y rhan fwyaf o dywysogion llinachau Merfyn a Chynfyn.[[cite:f25b-lewis-meifod]]",
        "## Mam-eglwys Powys",
        "Roedd Meifod yn fwy na mynwent. Gwelai J. E. Lloyd hi fel hen brifddinas eglwysig ei bro, y fam-eglwys y gellid olrhain ei hawdurdod mor bell â Llanfair Caereinion ac Alberbury.[[cite:f25b-lloyd1-clas]] Roedd gan bob clas pwysig, esboniodd Lloyd, ei allorsafoedd dan ofal ei aelodau, a ddaeth ymhen amser yn gapeli i’r fam-eglwys, ac felly y tyfodd capel bach yr ancr yn brif eglwys gwlad eang.[[cite:f25b-lloyd1-clas]]",
        "## Gallt yr Ancr heddiw",
        "Ar gopa Gallt yr Ancr, lle’r oedd cell Gwyddfarch ar ei ael, nododd Lewis olion hen gaer Frythonig nad oes neb yn gwybod ei hanes.[[cite:f25b-lewis-meifod]] Yn ei ddydd ef roedd y pentref islaw wedi dod yn un o drefi bach harddaf Cymru, ei dai o gerrig a tho llechi, ar y ffordd y cludid calch a glo ar hyd-ddi i’r gorllewin.[[cite:f25b-lewis-meifod]]",
        "O wely’r ancr ar y bryn i’r eglwysi a beddau’r tywysogion yn y dyffryn, mae hanes Meifod yn dal i ddechrau gyda Gwyddfarch, y gŵr sanctaidd a benderfynodd ble y dylai’r eglwys sefyll ac a ddysgodd Dysilio i’w ddilyn.",
    ],
)

ADD["person:cynhafal"] = dict(
    en=[
        "## Cadfarch, His Grandfather",
        "Cynhafal came of a line of saints, and the stories of his kin run beside his own. His grandfather Cadfarch was a son of Caradog Freichfras by Tegau Eurfron, daughter of Nudd Hael, whom the Triads praise for her beauty and her virtue.[[cite:f25b-lbs-cadfarch]] Cadfarch was a saint of Bangor on the Dee and the patron of Penegoes in Montgomeryshire, which was sometimes called Llangadfarch, and his festival, 24 October, is kept in the calendars of the Welsh Prymers of 1618 and 1633.[[cite:f25b-lbs-cadfarch]] His son Elgud, Cynhafal’s father, married Tubrawst; no church or festival is given for Elgud himself.[[cite:f25b-lbs-cadfarch]]",
        "## Two Healing Wells",
        "Healing ran in the family. On the glebe at Penegoes is Ffynnon Gadfarch, named in the church terrier of 1687, and in Baring-Gould and Fisher’s time it was still valued for its power against rheumatism.[[cite:f25b-lbs-cadfarch]] A field on the glebe of Meifod is also called Ffynnon Gadfarch.[[cite:f25b-lbs-cadfarch]] Centuries later, the Denbighshire poet would pray to Cynhafal for the same relief from the pains in his leg, and praise his well beside Plas Dolben.",
        "## The Poem in the Manuscripts",
        "The cywydd that tells of Benlli survives in manuscript. Baring-Gould and Fisher printed it from Additional MS 31,055 a manuscript written in 1594–6, where it stands at folio 400 under the heading ‘Cywydd Cynhafal Sant’.[[cite:f25b-lbs-cywydd]] It opens with the line ‘Y Ceidwad rhag gwaew adwyth’, and the poet names the giant in it as ‘Benlli gawr’.[[cite:f25b-lbs-cywydd]] In it the poet reminds the saint of the wonders of his life, and above all of his power over the giant of Moel Fenlli.",
        "## A Parish Under the Hills",
        "Samuel Lewis gives a picture of the parish in the 1840s. Llangynhafal, named from its church of St Cynhafal, who flourished, he wrote, about the beginning of the seventh century, lay in the rich and fertile Vale of Clwyd, sheltered by the range of hills to the east, and covered about 2,300 acres.[[cite:f25b-lewis-llangynhafal]] The church was a neat whitewashed building sixty feet long and forty-two wide, standing in the centre of the parish with a wide and beautiful view of the vale.[[cite:f25b-lewis-llangynhafal]] A National school begun in 1833 taught about fifty children, and a Sunday school of the Calvinistic Methodists taught 240 people from five parishes.[[cite:f25b-lewis-llangynhafal]]",
        "Among the many houses of the gentry in the Vale of Clwyd, Plas Draw in this parish was counted the most beautiful, and the highest of the hills above, Moel Famau, was crowned with a column built for the fiftieth year of the reign of George III.[[cite:f25b-lewis-llangynhafal]] Between Moel Famau and Moel Fenlli, Cynhafal’s church still looks out over the vale, as it has since the saint of the line of Caradog Freichfras first settled beneath the hill of Benlli.",
    ],
    cy=[
        "## Cadfarch, ei daid",
        "Hanai Cynhafal o linach o saint, ac mae hanesion ei deulu’n rhedeg ochr yn ochr â’i hanes ei hun. Roedd ei daid Cadfarch yn fab i Garadog Freichfras a Thegau Eurfron, merch Nudd Hael, a folir yn y Trioedd am ei harddwch a’i rhinwedd.[[cite:f25b-lbs-cadfarch]] Roedd Cadfarch yn sant ym Mangor Is-coed ac yn nawddsant Penegoes ym Maldwyn, a elwid weithiau’n Llangadfarch, a cheidw calendrau Prymerau Cymraeg 1618 a 1633 ei ŵyl ar 24 Hydref.[[cite:f25b-lbs-cadfarch]] Priododd ei fab Elgud, tad Cynhafal, â Thubrawst; ni roddir eglwys na gŵyl i Elgud ei hun.[[cite:f25b-lbs-cadfarch]]",
        "## Dwy ffynnon iachau",
        "Roedd iachau yn y teulu. Ar dir llan Penegoes mae Ffynnon Gadfarch, a enwir yn rhestr eiddo’r eglwys yn 1687, ac yn amser Baring-Gould a Fisher fe’i perchid o hyd am ei grym yn erbyn cryd cymalau.[[cite:f25b-lbs-cadfarch]] Gelwir cae ar dir llan Meifod hefyd yn Ffynnon Gadfarch.[[cite:f25b-lbs-cadfarch]] Ganrifoedd yn ddiweddarach byddai’r bardd o Sir Ddinbych yn gweddïo ar Gynhafal am yr un rhyddhad rhag y poenau yn ei goes, ac yn moli ei ffynnon ger Plas Dolben.",
        "## Y gerdd yn y llawysgrifau",
        "Mae’r cywydd sy’n sôn am Benlli wedi goroesi mewn llawysgrif. Argraffodd Baring-Gould a Fisher ef o Lawysgrif Ychwanegol 31,055 llawysgrif a ysgrifennwyd yn 1594–6, lle saif ar ffolio 400 dan y pennawd ‘Cywydd Cynhafal Sant’.[[cite:f25b-lbs-cywydd]] Mae’n agor â’r llinell ‘Y Ceidwad rhag gwaew adwyth’, ac mae’r bardd yn enwi’r cawr ynddo fel ‘Benlli gawr’.[[cite:f25b-lbs-cywydd]] Ynddo mae’r bardd yn atgoffa’r sant o ryfeddodau ei fywyd, ac yn anad dim o’i rym dros gawr Moel Fenlli.",
        "## Plwyf dan y bryniau",
        "Rhydd Samuel Lewis ddarlun o’r plwyf yn y 1840au. Gorweddai Llangynhafal, a enwyd ar ôl ei eglwys i Sant Cynhafal, a flodeuai, meddai, tua dechrau’r seithfed ganrif, yn Nyffryn Clwyd cyfoethog a ffrwythlon, yng nghysgod y gadwyn o fryniau i’r dwyrain, a chynhwysai tua 2,300 o erwau.[[cite:f25b-lewis-llangynhafal]] Adeilad wyngalchog taclus oedd yr eglwys, trigain troedfedd o hyd a deugain a dwy o led, yng nghanol y plwyf gyda golygfa eang a hardd dros y dyffryn.[[cite:f25b-lewis-llangynhafal]] Dysgai ysgol Genedlaethol a ddechreuwyd yn 1833 tua hanner cant o blant, a dysgai ysgol Sul y Methodistiaid Calfinaidd 240 o bobl o bum plwyf.[[cite:f25b-lewis-llangynhafal]]",
        "O’r holl blasau ym Mro Clwyd, cyfrifid Plas Draw yn y plwyf hwn y harddaf, ac roedd yr uchaf o’r bryniau uwchben, Moel Famau, wedi’i choroni â cholofn a godwyd i nodi hanner canfed flwyddyn teyrnasiad Siôr III.[[cite:f25b-lewis-llangynhafal]] Rhwng Moel Famau a Moel Fenlli, mae eglwys Cynhafal yn dal i edrych dros y dyffryn, fel y gwnaeth ers i sant o linach Caradog Freichfras ymsefydlu gyntaf dan fryn Benlli.",
    ],
)

ADD["place:sycharth"] = dict(
    en=[
        "## Iolo Goch, Poet of the Court",
        "The poem that keeps Sycharth alive, and that guided the reconstruction, was the work of one of the great poets of the age. Iolo Goch came from the Vale of Clwyd, where his family’s holding was at Lleweni near Denbigh, and he was later known as Iolo Goch of Llechryd; he was probably educated as a chorister at St Asaph.[[cite:f25b-dwb-iolo]] His patrons included two bishops of St Asaph, the Penmynydd family in Anglesey, Sir Hywel y Fwyall and Owain Glyndŵr.[[cite:f25b-dwb-iolo]]",
        "He was one of the first poets to use the cywydd, and he made it the measure for praise poetry. A settled and well-ordered society was an ideal in his work, seen in his picture of Owain’s court at Sycharth and in Cywydd y Llafurwr, his poem to the ploughman.[[cite:f25b-dwb-iolo]] His career as a poet ran for fifty years and more, until 1397 at least, and the modern edition of his work holds thirty-nine poems.[[cite:f25b-dwb-iolo]]",
        "## The Court in the Parlour",
        "Long after Owain’s day, Sycharth kept a small part of its old dignity. Samuel Lewis wrote in the 1840s that the court of the manor of Cynllaith Owain had been held in the parlour of the mansion until towards the close of the eighteenth century, though by his own time hardly any remains of the building were left.[[cite:f25b-lewis-llansilin]] Above the house, he noted, were the ruins of a keep, or castellet, surrounded by a high mound and a deep ditch, and around the old residence had been a park with fishponds and deer, just as the poet described.[[cite:f25b-lewis-llansilin]]",
        "Lewis also set right an old mistake. Sycharth had commonly been thought to stand at Glyndyfrdwy, in the valley of the Dee between Llangollen and Corwen, but it was here in the Cynllaith valley, and Owain lived here before he moved to Glyndyfrdwy.[[cite:f25b-lewis-llansilin]]",
        "## A Valley of Flannel and Fairs",
        "In Lewis’s day the parish of Llansilin was good farming country, its lands enclosed and well cultivated. A fulling mill on the Cynllaith prepared flannel for the Montgomeryshire markets, another small mill spun yarn for the makers at Oswestry, and fairs for livestock were held in the village in April, July and September.[[cite:f25b-lewis-llansilin]] Nearby stood Glasgoed, an old seat of the Kyffin family, which passed by marriage to Sir William Williams, Speaker of the House of Commons.[[cite:f25b-lewis-llansilin]]",
        "Through all those changes the name of Owain clung to the valley. The manor was still Cynllaith Owain, its court had sat in his old home within living memory, and the mound above the farm still marked the court that Iolo Goch had praised, the place that Owain Glyndŵr called home before he raised the standard of Wales.",
    ],
    cy=[
        "## Iolo Goch, bardd y llys",
        "Gwaith un o feirdd mawr yr oes oedd y gerdd sy’n cadw Sycharth yn fyw, ac a dywysodd yr ail-greu. Hanai Iolo Goch o Ddyffryn Clwyd, lle’r oedd daliad ei deulu yn Lleweni ger Dinbych, a’i adnabod yn ddiweddarach fel Iolo Goch o Lechryd; cafodd ei addysg yn gorydd yn Llanelwy, mae’n debyg.[[cite:f25b-dwb-iolo]] Ymhlith ei noddwyr roedd dau o esgobion Llanelwy, teulu Penmynydd ym Môn, Syr Hywel y Fwyall ac Owain Glyndŵr.[[cite:f25b-dwb-iolo]]",
        "Roedd yn un o’r beirdd cyntaf i ganu ar y cywydd, a gwnaeth ef yn fesur i ganu mawl. Roedd cymdeithas sefydlog a threfnus yn ddelfryd yn ei waith, i’w gweld yn ei ddarlun o lys Owain yn Sycharth ac yng Nghywydd y Llafurwr, ei gerdd i’r aradrwr.[[cite:f25b-dwb-iolo]] Parhaodd ei yrfa fel bardd am hanner can mlynedd a mwy, hyd 1397 o leiaf, ac mae’r golygiad modern o’i waith yn cynnwys tri deg naw o gerddi.[[cite:f25b-dwb-iolo]]",
        "## Y llys yn y parlwr",
        "Ymhell wedi dydd Owain, cadwodd Sycharth ran fach o’i hen urddas. Ysgrifennodd Samuel Lewis yn y 1840au fod llys maenor Cynllaith Owain wedi’i gynnal ym mharlwr y plas hyd tua diwedd y ddeunawfed ganrif, er mai prin oedd olion yr adeilad erbyn ei amser ef.[[cite:f25b-lewis-llansilin]] Uwchben y tŷ, nododd, roedd adfeilion gorthwr, neu gastell bach, gyda thomen uchel a ffos ddofn o’i amgylch, ac o gylch yr hen gartref bu parc â phyllau pysgod a cheirw, yn union fel y disgrifiodd y bardd.[[cite:f25b-lewis-llansilin]]",
        "Cywirodd Lewis hen gamgymeriad hefyd. Credid yn gyffredin fod Sycharth yng Nglyndyfrdwy, yn nyffryn Dyfrdwy rhwng Llangollen a Chorwen, ond yma yr oedd, yn nyffryn Cynllaith, a bu Owain yn byw yma cyn symud i Lyndyfrdwy.[[cite:f25b-lewis-llansilin]]",
        "## Dyffryn gwlanen a ffeiriau",
        "Yn nydd Lewis roedd plwyf Llansilin yn dir ffermio da, ei diroedd wedi’u cau a’u trin yn dda. Paratoai pandy ar y Cynllaith wlanen i farchnadoedd Maldwyn, nyddai melin fach arall edafedd i’r gwneuthurwyr yng Nghroesoswallt, a chynhelid ffeiriau anifeiliaid yn y pentref ym mis Ebrill, mis Gorffennaf a mis Medi.[[cite:f25b-lewis-llansilin]] Gerllaw safai Glasgoed, hen gartref teulu’r Cyffiniaid, a aeth drwy briodas i Syr William Williams, Llefarydd Tŷ’r Cyffredin.[[cite:f25b-lewis-llansilin]]",
        "Drwy’r holl newidiadau hynny glynodd enw Owain wrth y dyffryn. Cynllaith Owain oedd y faenor o hyd, bu ei llys yn eistedd yn ei hen gartref o fewn cof, ac roedd y domen uwchben y fferm yn dal i nodi’r llys a ganmolodd Iolo Goch, y lle a alwai Owain Glyndŵr yn gartref cyn iddo godi baner Cymru.",
    ],
)

ADD["event:The peak of coal"] = dict(
    en=[
        "## The Ocean Pits",
        "Behind the figures of 1913 stood the men who had opened the valleys, and few did more than David Davies of Llandinam. Born at Llandinam on 18 December 1818, he left the village school at eleven to help his father with farming and sawing timber, and in later life he was proud to say that he had always been ‘top sawyer’.[[cite:f25b-dwb-ddllandinam]] He became a contractor and a builder of railways, beginning with the Llanidloes and Newtown line.[[cite:f25b-dwb-ddllandinam]]",
        "In 1864 he took a lease of coal in the upper Rhondda and sank the Parc and Maendy pits. David Davies and Company was formed in 1867 to work these ‘Ocean Merthyr’ pits, and new collieries followed: Dare in 1868, Western and Eastern in 1872, Garw in 1884 and Lady Windsor in 1885.[[cite:f25b-dwb-ddllandinam]] By 1887 output had grown so much that the Ocean Coal Company Limited was formed.[[cite:f25b-dwb-ddllandinam]]",
        "## The Dock at Barry",
        "The coal needed a road to the sea. The Taff Vale Railway and the Bute docks at Cardiff could not cope with the Ocean traffic, so Davies promoted a new dock at Barry, with its own railway from the Rhondda.[[cite:f25b-dwb-ddllandinam]] The scheme was carried through after a hard fight in Parliament and completed in 1889.[[cite:f25b-dwb-ddllandinam]] By 1913, as the figures above show, Barry had become the busiest coal port in the world.",
        "Davies did not live to see that day. He died on 20 July 1890. He had been Member of Parliament for the Cardigan boroughs from 1874, one of the first governors of the University College of Wales at Aberystwyth and its treasurer from 1875 to 1887, and he gave generously from his wealth to religious and educational causes.[[cite:f25b-dwb-ddllandinam]]",
        "## The Floor Where Coal Was Sold",
        "In Cardiff the business of the trade was done on the floor of the Coal Exchange in Mount Stuart Square, built in 1884–86 on the old gardens of the square. Its hall was carved with dolphins and with trophies of pick, shovel and miner’s lamp, and its gallery rested on the heads of dragons and lions.[[cite:f25b-cadw-exchange]] Cadw counts it among the most historically important commercial buildings in Wales, a building that shows the immense commercial power of the region in the late 1800s and early 1900s.[[cite:f25b-cadw-exchange]]",
        "## A Collier Who Became a Writer",
        "Many of the men who raised the coal came from the farms of rural Wales, and some carried the coalfield with them into the literature of the nation. D. J. Williams was born at Pen-rhiw, a farmhouse in the parish of Llansawel in Carmarthenshire, on 26 June 1885.[[cite:f25b-dwb-djwilliams]] Between 1902 and 1906 he worked as a coal miner at Ferndale in the Rhondda, at Betws near Ammanford and at Blaendulais, before going back to school, then on to Aberystwyth and Oxford.[[cite:f25b-dwb-djwilliams]]",
        "He became, in the words of the Dictionary of Welsh Biography, at his best one of the finest of Welsh storytellers.[[cite:f25b-dwb-djwilliams]] The coal of 1913 was raised by men like him, from the hill farms and the valleys alike, and carried to the world by the railways and docks that men like David Davies had built.",
    ],
    cy=[
        "## Pyllau’r Ocean",
        "Y tu ôl i ffigurau 1913 safai’r dynion a agorodd y cymoedd, ac ychydig a wnaeth fwy na David Davies o Landinam. Ganed ef yn Llandinam ar 18 Rhagfyr 1818, gadawodd ysgol y pentref yn un ar ddeg oed i helpu ei dad gyda’r ffermio a llifio coed, ac yn ddiweddarach yn ei fywyd roedd yn falch o ddweud mai ef oedd y ‘top sawyer’ bob amser.[[cite:f25b-dwb-ddllandinam]] Daeth yn gontractwr ac yn adeiladwr rheilffyrdd, gan ddechrau gyda lein Llanidloes a’r Drenewydd.[[cite:f25b-dwb-ddllandinam]]",
        "Yn 1864 cymerodd brydles ar lo yn y Rhondda uchaf a suddo pyllau’r Parc a’r Maendy. Ffurfiwyd David Davies a’i Gwmni yn 1867 i weithio’r pyllau ‘Ocean Merthyr’ hyn, a dilynodd glofeydd newydd: y Dâr yn 1868, y Western a’r Eastern yn 1872, y Garw yn 1884 a’r Lady Windsor yn 1885.[[cite:f25b-dwb-ddllandinam]] Erbyn 1887 roedd y cynnyrch wedi tyfu cymaint nes ffurfio Cwmni Glo’r Ocean Cyfyngedig.[[cite:f25b-dwb-ddllandinam]]",
        "## Y doc yn y Barri",
        "Roedd ar y glo angen ffordd i’r môr. Ni allai Rheilffordd Cwm Taf a dociau Bute yng Nghaerdydd ymdopi â thraffig yr Ocean, felly hyrwyddodd Davies ddoc newydd yn y Barri, gyda’i reilffordd ei hun o’r Rhondda.[[cite:f25b-dwb-ddllandinam]] Cariwyd y cynllun drwodd wedi brwydr galed yn y Senedd a’i orffen yn 1889.[[cite:f25b-dwb-ddllandinam]] Erbyn 1913, fel y dengys y ffigurau uchod, roedd y Barri wedi dod yn borthladd glo prysuraf y byd.",
        "Ni fu Davies fyw i weld y dydd hwnnw. Bu farw ar 20 Gorffennaf 1890. Bu’n Aelod Seneddol dros fwrdeistrefi Aberteifi o 1874, yn un o lywodraethwyr cyntaf Coleg Prifysgol Cymru yn Aberystwyth a’i drysorydd o 1875 hyd 1887, a rhoddodd yn hael o’i gyfoeth i achosion crefyddol ac addysgol.[[cite:f25b-dwb-ddllandinam]]",
        "## Y llawr lle gwerthid y glo",
        "Yng Nghaerdydd gwneid busnes y fasnach ar lawr y Gyfnewidfa Lo yn Sgwâr Mount Stuart, a godwyd yn 1884–86 ar hen erddi’r sgwâr. Roedd ei neuadd wedi’i cherfio â dolffiniaid ac â thlysau o gaib, rhaw a lamp glöwr, a’i horiel yn gorffwys ar bennau dreigiau a llewod.[[cite:f25b-cadw-exchange]] Mae Cadw’n ei chyfrif ymhlith yr adeiladau masnachol pwysicaf yn hanes Cymru, adeilad sy’n dangos grym masnachol aruthrol y rhanbarth ar ddiwedd y 1800au a dechrau’r 1900au.[[cite:f25b-cadw-exchange]]",
        "## Glöwr a ddaeth yn llenor",
        "Deuai llawer o’r dynion a gododd y glo o ffermydd cefn gwlad Cymru, ac aeth rhai â’r maes glo gyda hwy i lenyddiaeth y genedl. Ganed D. J. Williams ym Mhen-rhiw, ffermdy ym mhlwyf Llansawel yn Sir Gaerfyrddin, ar 26 Mehefin 1885.[[cite:f25b-dwb-djwilliams]] Rhwng 1902 a 1906 bu’n gweithio fel glöwr yn Ferndale yn y Rhondda, yn y Betws ger Rhydaman ac ym Mlaendulais, cyn mynd yn ôl i’r ysgol, ac ymlaen i Aberystwyth a Rhydychen.[[cite:f25b-dwb-djwilliams]]",
        "Daeth, yng ngeiriau’r Bywgraffiadur, ar ei orau yn un o storïwyr gorau Cymru.[[cite:f25b-dwb-djwilliams]] Codwyd glo 1913 gan ddynion fel ef, o ffermydd y bryniau a’r cymoedd fel ei gilydd, a’i gludo i’r byd ar y rheilffyrdd a’r dociau a adeiladodd dynion fel David Davies.",
    ],
)

ADD["person:lewys-glyn-cothi"] = dict(
    en=[
        "## Patrons of the South and of Powys",
        "The poems that Lewys wrote out in his own hand carry the names of the families he sang to, and the Dictionary of Welsh Biography follows some of them. One was Sir Thomas Philipps of Cilsant in Carmarthenshire, who married Joan Dwnn before 1491 and founded the line of the Philipps family of Picton.[[cite:f25b-dwb-philipps]] He was esquire of the body to Henry VII, became steward of Llanstephan and Oysterlowe in 1509, was knighted in the French war of 1513 and was sheriff of Pembrokeshire in 1516, and he was a patron of the bard Lewis Glyn Cothi.[[cite:f25b-dwb-philipps]]",
        "In Powys he sang to the house of Gregynog. The Blayney family claimed descent from Brochwel Ysgythrog; Evan Blayney ‘of Tregynon’ was a burgess named in the charter of Welshpool of 1406, and his son, Griffith ap Evan Blayney, is named by the poet Lewis Glyn Cothi.[[cite:f25b-dwb-blayney]] From Picton to Gregynog, his praise really did reach across Wales.",
        "## The Manuscripts at Aberystwyth",
        "The National Library of Wales keeps the books in which his work survives. Among the sources the Dictionary of Welsh Biography names are Peniarth MS 40, known as Llyfr Calan, Peniarth MS 70 and Peniarth MS 109, both called the poetry of Lewys Glyn Cothi, and Llanstephan MS 7, with the poetical works of Lewis Glyn Cothi, Ieuan Brechfa and others.[[cite:f25b-dwb-lewys]]",
        "## The Editors of 1837",
        "The first printed book of his poems was the work of two remarkable men. Walter Davies, Gwallter Mechain, was born at Llanfechain in Montgomeryshire on 15 July 1761, left school at twelve and learned the craft of a cooper, and won his way through the eisteddfod to Oxford in 1791 with the support of Owain Myfyr.[[cite:f25b-dwb-gwallter]] He became curate of Meifod and later rector of Manafon and of Llanrhaeadr-ym-Mochnant, and he edited the works of Huw Morys in 1823 before the poems of Lewys Glyn Cothi in 1837.[[cite:f25b-dwb-gwallter]] He was still sending an awdl to the eisteddfod at Aberffraw at the age of eighty-eight.[[cite:f25b-dwb-gwallter]]",
        "His fellow editor was John Jones, Tegid, born at Bala on 10 February 1792, a scholar of Jesus College, Oxford, and precentor of Christ Church, who transcribed the stories of the Red Book of Hergest for Lady Charlotte Guest and helped with her translation.[[cite:f25b-dwb-tegid]] For the Cymmrodorion edition of 1837–9 he wrote the historical introduction, and he was remembered as an exceptionally kindly and likeable man.[[cite:f25b-dwb-tegid]]",
        "Through Gwallter Mechain and Tegid, and through the National Library’s complete edition a century later, the poet who stood by Jasper Tudor and lived to see Henry Tudor crowned speaks again to every reader of Cymraeg.",
    ],
    cy=[
        "## Noddwyr y de a Phowys",
        "Mae’r cerddi a ysgrifennodd Lewys yn ei law ei hun yn dwyn enwau’r teuluoedd y canodd iddynt, ac mae’r Bywgraffiadur yn dilyn rhai ohonynt. Un oedd Syr Thomas Philipps o Gilsant yn Sir Gaerfyrddin, a briododd Joan Dwnn cyn 1491 ac a sefydlodd linach teulu Philipps o Picton.[[cite:f25b-dwb-philipps]] Bu’n yswain corff i Harri VII, daeth yn stiward Llansteffan ac Ystlwyf yn 1509, fe’i hurddwyd yn farchog yn rhyfel Ffrainc yn 1513 a bu’n siryf Sir Benfro yn 1516, ac roedd yn noddwr i’r bardd Lewys Glyn Cothi.[[cite:f25b-dwb-philipps]]",
        "Ym Mhowys canodd i dŷ Gregynog. Hawliai teulu Blayney eu bod yn disgyn o Frochwel Ysgythrog; enwir Ieuan Blayney ‘o Dregynon’ yn fwrdais yn siarter y Trallwng yn 1406, ac mae’r bardd Lewys Glyn Cothi yn enwi ei fab, Gruffudd ap Ieuan Blayney.[[cite:f25b-dwb-blayney]] O Picton i Gregynog, cyrhaeddodd ei fawl ar draws Cymru yn wir.",
        "## Y llawysgrifau yn Aberystwyth",
        "Mae Llyfrgell Genedlaethol Cymru yn cadw’r llyfrau y goroesodd ei waith ynddynt. Ymhlith y ffynonellau a enwir gan y Bywgraffiadur mae Llawysgrif Peniarth 40, a elwir yn Llyfr Calan, Llawysgrifau Peniarth 70 a 109, a elwir ill dwy yn farddoniaeth Lewys Glyn Cothi, a Llawysgrif Llanstephan 7, gyda gwaith barddol Lewys Glyn Cothi, Ieuan Brechfa ac eraill.[[cite:f25b-dwb-lewys]]",
        "## Golygyddion 1837",
        "Gwaith dau ŵr nodedig oedd y llyfr printiedig cyntaf o’i gerddi. Ganed Walter Davies, Gwallter Mechain, yn Llanfechain ym Maldwyn ar 15 Gorffennaf 1761, gadawodd yr ysgol yn ddeuddeg oed a dysgu crefft cowper, ac enillodd ei ffordd drwy’r eisteddfod i Rydychen yn 1791 gyda chymorth Owain Myfyr.[[cite:f25b-dwb-gwallter]] Daeth yn gurad Meifod ac yn ddiweddarach yn rheithor Manafon a Llanrhaeadr-ym-Mochnant, a golygodd waith Huw Morys yn 1823 cyn cerddi Lewys Glyn Cothi yn 1837.[[cite:f25b-dwb-gwallter]] Roedd yn dal i anfon awdl i’r eisteddfod yn Aberffraw yn wyth deg ac wyth oed.[[cite:f25b-dwb-gwallter]]",
        "Ei gyd-olygydd oedd John Jones, Tegid, a aned yn y Bala ar 10 Chwefror 1792, ysgolhaig o Goleg Iesu, Rhydychen, a chantor Eglwys Crist, a gopïodd storïau Llyfr Coch Hergest i’r Arglwyddes Charlotte Guest a’i helpu gyda’i chyfieithiad.[[cite:f25b-dwb-tegid]] I argraffiad y Cymmrodorion yn 1837–9 ysgrifennodd y rhagymadrodd hanesyddol, a chofid amdano fel gŵr eithriadol o garedig a hoffus.[[cite:f25b-dwb-tegid]]",
        "Drwy Wallter Mechain a Thegid, a thrwy argraffiad cyflawn y Llyfrgell Genedlaethol ganrif yn ddiweddarach, mae’r bardd a safodd gyda Siasbar Tudur ac a fu fyw i weld coroni Harri Tudur yn siarad eto â phob darllenydd Cymraeg.",
    ],
)

ADD["person:harry-secombe"] = dict(
    en=[
        "## Among the Stars of Wales",
        "The great service at Westminster Abbey honoured a man who never lost his place among the entertainers of Wales. His first radio broadcast came in May 1944, while he was still in the army, on a variety show for the services.[[cite:f25b-dynevor-secombe]] After the war he was one of the regulars of the BBC’s Welsh variety show Welsh Rarebit, alongside Stan Stennett, Wyn Calvin, Eynon Evans, Gladys Morgan and Maudie Edwards.[[cite:f25b-dwb-stennett]]",
        "## A Duet with Geraint Evans",
        "He loved the company of serious singers, and he sang a duet from Bizet’s The Pearl Fishers with Sir Geraint Evans.[[cite:f25b-dynevor-secombe]] The two Welshmen sat together again in 1968, when Harlech Television, the new company chaired by Lord Harlech, won the ITV contract for Wales and the West of England.[[cite:f25b-dwb-harlech]] Its board included a number of the best-known Welsh figures of the day: Richard Burton and Elizabeth Taylor, the opera singer Geraint Evans, the broadcaster Wynford Vaughan-Thomas and the comedian Harry Secombe.[[cite:f25b-dwb-harlech]] The next year the new company covered the investiture at Caernarfon.[[cite:f25b-dwb-harlech]]",
        "## At the Last Supper",
        "The painter Andrew Vicari gave him a place in one of his most talked-of pictures. In 1960 Vicari painted a ‘Last Supper’ with the former Wales rugby captain Clem Thomas as Jesus, and the actors Stanley Baker and Richard Harris and Harry Secombe as the apostles Thomas, Judas and Matthew.[[cite:f25b-dwb-vicari]] To be painted beside Clem Thomas and Stanley Baker was to be counted among the famous sons of Wales.",
        "## The Writer",
        "He was a writer as well as a singer and a clown. He wrote two comic novels, Twice Brightly in 1974 and Welsh Fargo in 1981, two volumes of autobiography and stories for children.[[cite:f25b-dynevor-secombe]] On television he presented Stars on Sunday and Highway for ITV, as well as Songs of Praise for the BBC.[[cite:f25b-dynevor-secombe]]",
        "## Remembered at Dynevor",
        "His old school has kept his memory. He went to Dynevor School in Swansea from the age of eleven, and his brother Fred, another old boy of the school, became a prebendary of St Paul’s Cathedral in London.[[cite:f25b-dynevor-secombe]] The school remembers too that the boy who became a great entertainer was very shy, and that he found that if he took off his glasses he could not see the audience, or fear them.[[cite:f25b-dynevor-secombe]] In 2011 Lady Myra Secombe was made an honorary member of the Old Dy’vorians’ Association.[[cite:f25b-dynevor-secombe]]",
        "From the choir of his boyhood church to the Goons, the Palladium, Welsh Rarebit and the board of Harlech Television, Harry Secombe carried Swansea with him all his life, and Swansea has proudly kept him as one of its own.",
    ],
    cy=[
        "## Ymhlith sêr Cymru",
        "Anrhydeddodd y gwasanaeth mawr yn Abaty Westminster ŵr na chollodd erioed ei le ymhlith diddanwyr Cymru. Daeth ei ddarllediad radio cyntaf ym mis Mai 1944, ac yntau yn y fyddin o hyd, ar sioe amrywiaeth i’r lluoedd arfog.[[cite:f25b-dynevor-secombe]] Wedi’r rhyfel roedd yn un o hoelion wyth sioe amrywiaeth Gymreig y BBC, Welsh Rarebit, ochr yn ochr â Stan Stennett, Wyn Calvin, Eynon Evans, Gladys Morgan a Maudie Edwards.[[cite:f25b-dwb-stennett]]",
        "## Deuawd gyda Geraint Evans",
        "Carai gwmni cantorion o ddifrif, a chanodd ddeuawd o The Pearl Fishers gan Bizet gyda Syr Geraint Evans.[[cite:f25b-dynevor-secombe]] Eisteddodd y ddau Gymro gyda’i gilydd eto yn 1968, pan enillodd Teledu Harlech, y cwmni newydd dan gadeiryddiaeth yr Arglwydd Harlech, gytundeb ITV i Gymru a Gorllewin Lloegr.[[cite:f25b-dwb-harlech]] Ar ei fwrdd roedd nifer o Gymry amlycaf y dydd: Richard Burton ac Elizabeth Taylor, y canwr opera Geraint Evans, y darlledwr Wynford Vaughan-Thomas a’r digrifwr Harry Secombe.[[cite:f25b-dwb-harlech]] Y flwyddyn ganlynol darlledodd y cwmni newydd yr arwisgo yng Nghaernarfon.[[cite:f25b-dwb-harlech]]",
        "## Wrth y Swper Olaf",
        "Rhoddodd yr arlunydd Andrew Vicari le iddo yn un o’i luniau mwyaf trafodedig. Yn 1960 peintiodd Vicari ‘Swper Olaf’ gyda chyn-gapten rygbi Cymru, Clem Thomas, yn Iesu, a’r actorion Stanley Baker a Richard Harris a Harry Secombe yn yr apostolion Tomos, Jwdas a Mathew.[[cite:f25b-dwb-vicari]] Cael eich peintio wrth ochr Clem Thomas a Stanley Baker oedd cael eich cyfrif ymhlith meibion enwog Cymru.",
        "## Yr awdur",
        "Roedd yn awdur yn ogystal â chanwr a chlown. Ysgrifennodd ddwy nofel ddigrif, Twice Brightly yn 1974 a Welsh Fargo yn 1981, dwy gyfrol o hunangofiant a storïau i blant.[[cite:f25b-dynevor-secombe]] Ar y teledu cyflwynodd Stars on Sunday a Highway i ITV, yn ogystal â Songs of Praise i’r BBC.[[cite:f25b-dynevor-secombe]]",
        "## Cofio yn Dynevor",
        "Mae ei hen ysgol wedi cadw’i goffadwriaeth. Aeth i Ysgol Dynevor yn Abertawe o un ar ddeg oed, a daeth ei frawd Fred, un arall o hen fechgyn yr ysgol, yn brebendari yn Eglwys Gadeiriol Sant Paul yn Llundain.[[cite:f25b-dynevor-secombe]] Cofia’r ysgol hefyd fod y bachgen a ddaeth yn ddiddanwr mawr yn swil iawn, a’i fod wedi canfod, o dynnu ei sbectol, na allai weld y gynulleidfa, na’i hofni.[[cite:f25b-dynevor-secombe]] Yn 2011 gwnaed y Fonesig Myra Secombe yn aelod anrhydeddus o Gymdeithas yr Hen Ddyforiaid.[[cite:f25b-dynevor-secombe]]",
        "O gôr eglwys ei blentyndod i’r Goons, y Palladium, Welsh Rarebit a bwrdd Teledu Harlech, cariodd Harry Secombe Abertawe gydag ef ar hyd ei oes, ac mae Abertawe wedi’i gadw’n falch fel un o’i phlant ei hun.",
    ],
)

ADD["battle:rufus1097"] = dict(
    en=[
        "## The Earls Come to the Menai, 1098",
        "Lloyd’s judgement was borne out within a year of the king’s second march. In the summer of 1098 Earl Hugh of Chester resolved to make a serious effort to win back what he had lost in Môn and Arfon, and Earl Hugh of Shrewsbury joined forces with him; their army made for the shores of the Menai Strait.[[cite:f25b-lloyd2-1098]] Gruffudd ap Cynan and Cadwgan ap Bleddyn, the leaders of the Welsh resistance, withdrew with all their people into Anglesey, to defend themselves there, in the words of Gruffudd’s biographer, ‘as in a fortress girt by the ocean’, with the help of a fleet hired from across the Irish Sea.[[cite:f25b-lloyd2-1098]]",
        "The hired fleet was open to a higher offer. It went over to the earls, the Normans poured into the island, and Gruffudd and Cadwgan crossed to Ireland to wait for better days.[[cite:f25b-lloyd2-1098]]",
        "## Magnus in Anglesey Sound",
        "Then a strange fleet appeared off Ynys Seiriol. It was that of Magnus Barefoot, king of Norway, who in a great voyage round the islands of the west had reached Man and was now making for Anglesey.[[cite:f25b-lloyd2-1098]] He attacked the force he found there, and the battle of Anglesey Sound began. His poet, Gisl Illugisson, told how ‘the king shot with both hands’.[[cite:f25b-lloyd2-1098]] Earl Hugh of Shrewsbury, riding to and fro in full armour in the shallows, fell, struck in the eye by an arrow. The Norsemen knew him as Hugh the Proud, and the sea closed over his body, which was found only when the tide went out.[[cite:f25b-lloyd2-1098]]",
        "Magnus sailed away as suddenly as he had come, and the earls carried their captives off across the Conwy, but no substantial body of troops was left behind to hold the island, and the blow was decisive. Gerald of Wales wrote that the power of the English in Anglesey ceased from the hour of Earl Hugh’s death, and Lloyd explained why: without command of the sea, any Norman holder of Anglesey was at the mercy of countless foes.[[cite:f25b-lloyd2-1098]]",
        "## Home from Ireland, 1099",
        "The next year Gruffudd and Cadwgan, learning that the skies had cleared, came home to Wales. Gruffudd recovered Môn, and Cadwgan was given Ceredigion and his share of the inheritance of Powys.[[cite:f25b-lloyd2-1098]] The Normans had learned, Lloyd wrote, that there were lands such as Anglesey, Powys and Ceredigion which they could not hold without serious risk of disaster.[[cite:f25b-lloyd2-1098]]",
        "So the work of 1095 and 1097 was completed. The king who had twice marched into the mountains and twice gone home with nothing had seen his earls follow him to the Menai and fail as well, and Gwynedd came out of the crisis with its own princes and its freedom.",
    ],
    cy=[
        "## Yr ieirll yn dod at y Fenai, 1098",
        "Profwyd barn Lloyd o fewn blwyddyn i ail ymgyrch y brenin. Yn haf 1098 penderfynodd Iarll Huw o Gaer wneud ymdrech o ddifrif i adennill yr hyn a gollodd ym Môn ac Arfon, ac ymunodd Iarll Huw o Amwythig ag ef; anelodd eu byddin am lannau afon Menai.[[cite:f25b-lloyd2-1098]] Ciliodd Gruffudd ap Cynan a Chadwgan ap Bleddyn, arweinwyr y gwrthsafiad Cymreig, gyda’u holl bobl i Fôn, i’w hamddiffyn eu hunain yno, yng ngeiriau cofiannydd Gruffudd, ‘fel mewn caer a’r môr o’i hamgylch’, gyda chymorth llynges a gyflogwyd o’r tu draw i Fôr Iwerddon.[[cite:f25b-lloyd2-1098]]",
        "Roedd y llynges gyflogedig yn agored i gynnig uwch. Aeth drosodd at yr ieirll, llifodd y Normaniaid i’r ynys, a chroesodd Gruffudd a Chadwgan i Iwerddon i aros am ddyddiau gwell.[[cite:f25b-lloyd2-1098]]",
        "## Magnus yn Swnt Môn",
        "Yna ymddangosodd llynges ddieithr ger Ynys Seiriol. Llynges Magnus Droednoeth, brenin Norwy, ydoedd, a oedd ar fordaith fawr o amgylch ynysoedd y gorllewin wedi cyrraedd Manaw ac yn awr yn anelu am Fôn.[[cite:f25b-lloyd2-1098]] Ymosododd ar y llu a gafodd yno, a dechreuodd brwydr Swnt Môn. Adroddodd ei fardd, Gisl Illugisson, sut y saethai’r brenin â’i ddwy law.[[cite:f25b-lloyd2-1098]] Syrthiodd Iarll Huw o Amwythig, a oedd yn marchogaeth yn ôl ac ymlaen mewn arfwisg lawn yn y bas, wedi’i daro yn ei lygad gan saeth. Huw y Balch oedd ei enw gan y Llychlynwyr, a chaeodd y môr dros ei gorff, na chafwyd hyd iddo nes i’r llanw fynd allan.[[cite:f25b-lloyd2-1098]]",
        "Hwyliodd Magnus ymaith mor sydyn ag y daeth, a chariodd yr ieirll eu caethion dros afon Conwy, ond ni adawyd llu sylweddol ar ôl i ddal yr ynys, ac roedd yr ergyd yn derfynol. Ysgrifennodd Gerallt Gymro i rym y Saeson ym Môn ddarfod o awr marw Iarll Huw, ac esboniodd Lloyd pam: heb reolaeth ar y môr, roedd unrhyw Norman a ddaliai Fôn ar drugaredd gelynion dirifedi.[[cite:f25b-lloyd2-1098]]",
        "## Adref o Iwerddon, 1099",
        "Y flwyddyn ganlynol daeth Gruffudd a Chadwgan, wedi clywed bod yr awyr wedi clirio, adref i Gymru. Adferodd Gruffudd Fôn, a chafodd Cadwgan Geredigion a’i ran o etifeddiaeth Powys.[[cite:f25b-lloyd2-1098]] Roedd y Normaniaid wedi dysgu, ysgrifennodd Lloyd, fod tiroedd fel Môn, Powys a Cheredigion na allent eu dal heb berygl difrifol o drychineb.[[cite:f25b-lloyd2-1098]]",
        "Felly y cwblhawyd gwaith 1095 a 1097. Roedd y brenin a fu ddwywaith yn y mynyddoedd ac a aeth adref ddwywaith heb ddim wedi gweld ei ieirll yn ei ddilyn at y Fenai ac yn methu hefyd, a daeth Gwynedd drwy’r argyfwng gyda’i thywysogion ei hun a’i rhyddid.",
    ],
)

ADD["place:westgate"] = dict(
    en=[
        "## The Master Collier of Blaina",
        "The bronze figures before the hotel stand for the thousands who marched, and the men who led them each had a story of their own. Zephaniah Williams, who led the column from the north of the county, was a native of Argoed in the parish of Bedwellty.[[cite:f25b-dwb-zephaniah]] He became a master collier at Blaina, and, as men in his work commonly paid their men in public houses, he kept the Royal Oak Inn there.[[cite:f25b-dwb-zephaniah]] He was a thinker who defended his views in print, and the local Working Men’s Association met at his house; he became one of the most active of the Chartist leaders.[[cite:f25b-dwb-zephaniah]]",
        "## The Road from Nant-y-glo",
        "When it was decided to march on Newport on the night of 3 November 1839, Zephaniah Williams was given the leadership of the contingent that gathered near Nant-y-glo.[[cite:f25b-dwb-zephaniah]] After the rising he was arrested on board a ship at Cardiff on 23 November, tried and condemned to death, and then, like Frost and Jones, had his sentence changed to transportation for life.[[cite:f25b-dwb-zephaniah]]",
        "## Coal in Van Diemen’s Land",
        "On the far side of the world the collier of Blaina found his old trade waiting for him. In Tasmania he obtained a ticket of leave, and then discovered coal on the island, and in time he made a considerable fortune from it.[[cite:f25b-dwb-zephaniah]] His wife Joan and his daughter Rhoda went out to join him in 1854, and he died at Launceston, Tasmania, on 8 May 1874.[[cite:f25b-dwb-zephaniah]]",
        "## Pencerdd y De",
        "His son stayed in Wales and won a different fame. Llewellyn Williams, born in 1822, became a harpist of repute, known as ‘Pencerdd y De’ and ‘Alawydd y De’, the chief musician and the melodist of the South, and he died in 1872. His life is told in M. O. Jones’s Bywgraffiaeth Cerddorion Cymreig and in R. Griffith’s Llyfr Cerdd Dannau.[[cite:f25b-dwb-zephaniah]] While his father dug coal in Tasmania, the son played the old music of Wales at home.",
        "The story of the father was told by the historian David Williams, who wrote the Dictionary of Welsh Biography’s life of Zephaniah and whose book John Frost: A Study in Chartism, published in 1939, follows the rising from the valleys to the Westgate.[[cite:f25b-dwb-zephaniah]]",
        "So the night at the Westgate reached from Newport across the world and back again. The men who marched in the rain asked for the vote for every man, and the leaders who paid for it with exile, Frost in Van Diemen’s Land and America, Zephaniah Williams in Tasmania, are remembered today in the city where their column stopped, in bronze, in mosaic and in the bullet holes in the hotel’s pillars.",
    ],
    cy=[
        "## Meistr glo Blaenau",
        "Mae’r ffigurau efydd o flaen y gwesty’n cynrychioli miloedd o orymdeithwyr, ac roedd gan bob un o’r dynion a’u harweiniodd ei stori ei hun. Brodor o Argoed ym mhlwyf Bedwellte oedd Zephaniah Williams, a arweiniodd y fintai o ogledd y sir.[[cite:f25b-dwb-zephaniah]] Daeth yn feistr glo ym Mlaenau, ac, fel y talai dynion o’i alwedigaeth eu gweithwyr mewn tafarnau’n gyffredin, cadwai dafarn y Royal Oak yno.[[cite:f25b-dwb-zephaniah]] Roedd yn feddyliwr a amddiffynnodd ei farn mewn print, a chyfarfu Cymdeithas y Gweithwyr leol yn ei dŷ; daeth yn un o arweinwyr mwyaf gweithgar y Siartwyr.[[cite:f25b-dwb-zephaniah]]",
        "## Y ffordd o Nantyglo",
        "Pan benderfynwyd gorymdeithio ar Gasnewydd ar noson 3 Tachwedd 1839, rhoddwyd i Zephaniah Williams arweinyddiaeth y fintai a ymgasglodd ger Nantyglo.[[cite:f25b-dwb-zephaniah]] Wedi’r gwrthryfel fe’i daliwyd ar fwrdd llong yng Nghaerdydd ar 23 Tachwedd, fe’i profwyd a’i ddedfrydu i farwolaeth, ac yna, fel Frost a Jones, newidiwyd ei ddedfryd i alltudiaeth am oes.[[cite:f25b-dwb-zephaniah]]",
        "## Glo yn Nhir Van Diemen",
        "Ar ochr draw’r byd cafodd meistr glo Blaenau ei hen grefft yn ei aros. Yn Tasmania cafodd drwydded rhyddid amodol, ac yna darganfu lo ar yr ynys, ac ymhen amser gwnaeth ffortiwn sylweddol ohono.[[cite:f25b-dwb-zephaniah]] Aeth ei wraig Joan a’i ferch Rhoda allan ato yn 1854, a bu farw yn Launceston, Tasmania, ar 8 Mai 1874.[[cite:f25b-dwb-zephaniah]]",
        "## Pencerdd y De",
        "Arhosodd ei fab yng Nghymru ac ennill clod o fath arall. Daeth Llewellyn Williams, a aned yn 1822, yn delynor o fri, a’i adnabod fel ‘Pencerdd y De’ ac ‘Alawydd y De’, a bu farw yn 1872. Adroddir ei hanes yn Bywgraffiaeth Cerddorion Cymreig M. O. Jones ac yn Llyfr Cerdd Dannau R. Griffith.[[cite:f25b-dwb-zephaniah]] Tra cloddiai ei dad lo yn Tasmania, canai’r mab hen gerddoriaeth Cymru gartref.",
        "Adroddwyd hanes y tad gan yr hanesydd David Williams, a ysgrifennodd fywgraffiad Zephaniah i’r Bywgraffiadur ac y mae ei lyfr John Frost: A Study in Chartism, a gyhoeddwyd yn 1939, yn dilyn y gwrthryfel o’r cymoedd i’r Westgate.[[cite:f25b-dwb-zephaniah]]",
        "Felly yr estynnodd y noson wrth y Westgate o Gasnewydd ar draws y byd ac yn ôl. Gofynnodd y dynion a orymdeithiodd yn y glaw am bleidlais i bob dyn, a chofir heddiw yr arweinwyr a dalodd am hynny ag alltudiaeth, Frost yn Nhir Van Diemen ac America, Zephaniah Williams yn Tasmania, yn y ddinas lle safodd eu mintai, mewn efydd, mewn brithwaith ac yn nhyllau’r bwledi ym mhileri’r gwesty.",
    ],
)

ADD["person:lludd"] = dict(
    en=[
        "## Lud in the Line of Kings",
        "Beside the Welsh account of Lludd and Llefelys stands another, in Geoffrey of Monmouth’s History of the Kings of Britain, where Lludd appears in the long line of British kings under the name Lud. In Geoffrey’s telling his father was Hely, who ruled the kingdom for forty years, and Hely had three sons, Lud, Cassibelaunus and Nennius; Lud, the eldest, took the kingdom when his father died.[[cite:f25b-geoffrey-lud]] Two of those brothers are the Caswallon and Nynnio of the Welsh account, and Geoffrey’s king, like the Lludd of the Welsh, is a builder and a host.",
        "## The City of Lud",
        "Geoffrey praises Lud as a glorious builder of cities. He renewed the walls of Trinovantum and girdled it with innumerable towers, and he bade the citizens build houses and stately buildings there, so that no city in far-off kingdoms should have fairer palaces.[[cite:f25b-geoffrey-lud]] He was a man of war and bountiful in the giving of feasts, and though he had many cities in his realm, he loved this one above all and lived there for the greater part of every year.[[cite:f25b-geoffrey-lud]] So it was named Kaerlud after him, and later, by a change of the name, Kaerlondon.[[cite:f25b-geoffrey-lud]]",
        "## A Quarrel Over a Name",
        "In an earlier book Geoffrey tells of the city founded by Brutus, which by a change of its name had come to be called Trinovantum, until Lud surrounded it with noble walls and towers built with marvellous art and commanded that it be called Kaerlud, the City of Lud.[[cite:f25b-geoffrey-lud]] His brother Nennius took it ill that Lud should do away with the name of Troy in his own country, and a contention arose between them; Geoffrey passes over it, saying that Gildas had already told it at length.[[cite:f25b-geoffrey-lud]]",
        "## His Sons and Caswallon",
        "When Lud died he was buried in his city beside the gate that was still called Porthlud in the British tongue and Ludgate in English.[[cite:f25b-geoffrey-lud]] He left two sons, Androgeus and Tenuantius, but they were too young to rule, and so their uncle Cassibelaunus, Caswallon, was raised to the throne in their place.[[cite:f25b-geoffrey-lud]]",
        "Caswallon’s bounty and prowess, Geoffrey says, were famous even in far-off kingdoms, and the kingship of the whole realm fell to him and not to his nephews. Yet he would not leave the young men without kingdoms of their own: he gave the city of Trinovantum with the duchy of Kent to Androgeus, and the duchy of Cornwall to Tenuantius.[[cite:f25b-geoffrey-lud]]",
        "Geoffrey’s Cassibelaunus is the brother of Lud ‘who fought with Julius Caesar’.[[cite:f25b-geoffrey-lud]] So in both the Welsh and the Latin histories, the reign of Lludd stands at the last threshold before Rome came: a king who rebuilt London, delivered his people, and handed on the Island of Britain to the brother who would face the legions.",
    ],
    cy=[
        "## Lludd yn llinach y brenhinoedd",
        "Ochr yn ochr â’r hanes Cymraeg am Ludd a Llefelys mae hanes arall, yn Historia Regum Britanniae Sieffre o Fynwy, lle mae Lludd yn ymddangos yn llinach hir brenhinoedd y Brytaniaid dan yr enw Lud. Yn ôl Sieffre ei dad oedd Heli, a deyrnasodd am ddeugain mlynedd, a chafodd Heli dri mab, Lud, Cassibelaunus a Nennius; Lud, yr hynaf, a gymerodd y deyrnas pan fu farw ei dad.[[cite:f25b-geoffrey-lud]] Dau o’r brodyr hynny yw Caswallon a Nynnio yr hanes Cymraeg, ac mae brenin Sieffre, fel Lludd y Cymry, yn adeiladydd ac yn groesawydd.",
        "## Dinas Lludd",
        "Mae Sieffre’n canmol Lud fel adeiladydd dinasoedd gogoneddus. Adnewyddodd furiau Trinovantum a’i hamgylchynu â thyrau dirifedi, a gorchmynnodd i’r dinasyddion godi tai ac adeiladau gwych yno, fel na fyddai gan unrhyw ddinas mewn teyrnasoedd pell balasau tecach.[[cite:f25b-geoffrey-lud]] Roedd yn ŵr rhyfel ac yn hael wrth roi gwleddoedd, ac er bod ganddo lawer o ddinasoedd yn ei deyrnas, carai hon yn fwy na’r un a thrigai ynddi am y rhan fwyaf o bob blwyddyn.[[cite:f25b-geoffrey-lud]] Felly fe’i henwyd yn Gaerludd ar ei ôl, ac yn ddiweddarach, wrth i’r enw newid, yn Gaerlundain.[[cite:f25b-geoffrey-lud]]",
        "## Ffrae am enw",
        "Mewn llyfr cynharach mae Sieffre’n sôn am y ddinas a sefydlodd Brutus, a elwid erbyn hynny, wedi i’w henw newid, yn Trinovantum, nes i Lud ei hamgylchynu â muriau ardderchog a thyrau a godwyd â chelfyddyd ryfeddol, a gorchymyn ei galw’n Gaerludd, dinas Lludd.[[cite:f25b-geoffrey-lud]] Digiodd ei frawd Nennius o weld Lud yn dileu enw Caerdroea yn ei wlad ei hun, a chododd ymryson rhyngddynt; mae Sieffre’n mynd heibio iddo, gan ddweud fod Gildas eisoes wedi’i adrodd yn helaeth.[[cite:f25b-geoffrey-lud]]",
        "## Ei feibion a Chaswallon",
        "Pan fu farw Lud fe’i claddwyd yn ei ddinas wrth y porth a elwid o hyd yn Borth Ludd yn y Frythoneg a Ludgate yn Saesneg.[[cite:f25b-geoffrey-lud]] Gadawodd ddau fab, Androgeus a Tenuantius, ond roeddent yn rhy ifanc i deyrnasu, ac felly codwyd eu hewythr Cassibelaunus, Caswallon, i’r orsedd yn eu lle.[[cite:f25b-geoffrey-lud]]",
        "Roedd haelioni a gwrhydri Caswallon, medd Sieffre, yn enwog hyd yn oed mewn teyrnasoedd pell, a syrthiodd brenhiniaeth yr holl deyrnas iddo ef ac nid i’w neiaint. Eto ni fynnai adael y gwŷr ifanc heb deyrnasoedd eu hunain: rhoddodd ddinas Trinovantum gyda dugiaeth Caint i Androgeus, a dugiaeth Cernyw i Tenuantius.[[cite:f25b-geoffrey-lud]]",
        "Cassibelaunus Sieffre yw brawd Lud ‘a ymladdodd â Iŵl Cesar’.[[cite:f25b-geoffrey-lud]] Felly yn yr hanes Cymraeg a’r hanes Lladin fel ei gilydd, saif teyrnasiad Lludd ar y trothwy olaf cyn dyfod Rhufain: brenin a ailgododd Lundain, a waredodd ei bobl, ac a drosglwyddodd Ynys Prydain i’r brawd a fyddai’n wynebu’r llengoedd.",
    ],
)

ADD["event:Colleges at Cardiff and Bangor"] = dict(
    en=[
        "## Viriamu Jones of Swansea",
        "The new buildings at Bangor and Cathays Park were the work of many hands, but the two colleges were shaped above all by their first principals. John Viriamu Jones was born on 2 January 1856 at Pentre-poeth, Swansea, one of several distinguished sons of the Congregational preacher Thomas Jones. His middle name was the Erromanga way of saying ‘William’, given in his father’s admiration for the missionary John Williams.[[cite:f25b-dwb-viriamu]]",
        "His university career was brilliant. He took his London BSc at nineteen, and at Balliol College, Oxford, he won firsts in mathematics and in physics.[[cite:f25b-dwb-viriamu]] In May 1881, at only twenty-five, he became principal of Firth College, Sheffield, and in two years revived it and made possible its growth into the University of Sheffield.[[cite:f25b-dwb-viriamu]]",
        "## The Scientist Principal",
        "At Cardiff, helped by his wife Katherine Wills and by a band of able scholars, he made the college a great centre of learning.[[cite:f25b-dwb-viriamu]] He saw early two great needs of Wales, a Welsh university and a system of secondary schools, and worked for both; he became the first vice-chancellor of the University of Wales in 1895–6 and the first vice-chairman of the Central Welsh Board.[[cite:f25b-dwb-viriamu]] In every spare hour he worked at science, on exact physical measurements such as the determination of the ohm, and in 1894 he was made a Fellow of the Royal Society. He died at Geneva on 1 June 1901 and was buried near his father in St Thomas’s cemetery, Swansea.[[cite:f25b-dwb-viriamu]]",
        "## Reichel and His Scholars",
        "At Bangor, Harry Reichel, born at Belfast on 11 October 1856 and a fellow of All Souls, Oxford, was principal from 1884 until he retired in 1927.[[cite:f25b-dwb-reichel]] He gathered round him a band of young scholars of high distinction, among them Henry Jones and W. Rhys Roberts, and the work he prized most was the founding of the schools of agriculture and forestry, the department of music, and a school of theology that joined the teachers of the college and of the denominational colleges of Bangor in a single faculty.[[cite:f25b-dwb-reichel]]",
        "## A Teaching University",
        "With Viriamu Jones, Reichel took a leading part in founding the University of Wales in 1893, and he was its vice-chancellor six times. He fought successfully for a university whose first work would be teaching and research rather than examining.[[cite:f25b-dwb-reichel]] He was knighted in 1907, when King Edward VII laid the foundation stone of the fine new college buildings, and he went abroad to advise others, to the United States with the Moseley Commission in 1903, to Australia in 1914, and to New Zealand in 1925.[[cite:f25b-dwb-reichel]] He came to know Cymraeg very fairly well.[[cite:f25b-dwb-reichel]]",
        "The gifts of the quarrymen and the bells of Cardiff had founded two colleges; their first principals made them into the pillars of a national university, one that has taught the Cymry and the world ever since.",
    ],
    cy=[
        "## Viriamu Jones o Abertawe",
        "Gwaith llawer llaw oedd yr adeiladau newydd ym Mangor a Pharc Cathays, ond eu prifathrawon cyntaf yn anad neb a luniodd y ddau goleg. Ganed John Viriamu Jones ar 2 Ionawr 1856 ym Mhentre-poeth, Abertawe, un o sawl mab nodedig i’r pregethwr Annibynnol Thomas Jones. Ei enw canol oedd ffordd pobl Erromanga o ddweud ‘William’, a roddwyd o edmygedd ei dad o’r cenhadwr John Williams.[[cite:f25b-dwb-viriamu]]",
        "Roedd ei yrfa brifysgol yn ddisglair. Enillodd radd BSc Llundain yn bedair ar bymtheg oed, ac yng Ngholeg Balliol, Rhydychen, cafodd ddosbarth cyntaf mewn mathemateg ac mewn ffiseg.[[cite:f25b-dwb-viriamu]] Ym mis Mai 1881, yn ddim ond pump ar hugain oed, daeth yn brifathro Coleg Firth, Sheffield, ac mewn dwy flynedd adfywiodd ef a gwneud yn bosibl ei dwf yn Brifysgol Sheffield.[[cite:f25b-dwb-viriamu]]",
        "## Y prifathro gwyddonydd",
        "Yng Nghaerdydd, gyda chymorth ei wraig Katherine Wills a mintai o ysgolheigion galluog, gwnaeth y coleg yn ganolfan ddysg fawr.[[cite:f25b-dwb-viriamu]] Gwelodd yn gynnar ddau angen mawr Cymru, prifysgol Gymreig a chyfundrefn o ysgolion uwchradd, a gweithiodd dros y ddau; daeth yn is-ganghellor cyntaf Prifysgol Cymru yn 1895–6 ac yn is-gadeirydd cyntaf y Bwrdd Canol Cymreig.[[cite:f25b-dwb-viriamu]] Ym mhob awr hamdden gweithiai ar wyddoniaeth, ar fesuriadau ffisegol manwl megis pennu’r ohm, ac yn 1894 fe’i gwnaed yn Gymrawd o’r Gymdeithas Frenhinol. Bu farw yng Ngenefa ar 1 Mehefin 1901 a’i gladdu ger ei dad ym mynwent San Thomas, Abertawe.[[cite:f25b-dwb-viriamu]]",
        "## Reichel a’i ysgolheigion",
        "Ym Mangor, Harry Reichel, a aned ym Melffast ar 11 Hydref 1856 ac a fu’n gymrawd yng Ngholeg All Souls, Rhydychen, oedd y prifathro o 1884 hyd ei ymddeoliad yn 1927.[[cite:f25b-dwb-reichel]] Casglodd o’i gwmpas fintai o ysgolheigion ifanc o fri, Henry Jones a W. Rhys Roberts yn eu plith, a’r gwaith a drysorai fwyaf oedd sefydlu’r ysgolion amaeth a choedwigaeth, yr adran gerddoriaeth, ac ysgol ddiwinyddiaeth a unodd athrawon y coleg a cholegau enwadol Bangor mewn un gyfadran.[[cite:f25b-dwb-reichel]]",
        "## Prifysgol i ddysgu",
        "Gyda Viriamu Jones, chwaraeodd Reichel ran flaenllaw yn sefydlu Prifysgol Cymru yn 1893, a bu’n is-ganghellor arni chwe gwaith. Ymladdodd yn llwyddiannus dros brifysgol a fyddai’n dysgu ac yn ymchwilio yn gyntaf, yn hytrach nag arholi.[[cite:f25b-dwb-reichel]] Fe’i hurddwyd yn farchog yn 1907, pan osododd y Brenin Edward VII garreg sylfaen adeiladau newydd gwych y coleg, ac aeth dramor i gynghori eraill, i’r Unol Daleithiau gyda Chomisiwn Moseley yn 1903, i Awstralia yn 1914, ac i Seland Newydd yn 1925.[[cite:f25b-dwb-reichel]] Daeth i wybod Cymraeg yn dda iawn.[[cite:f25b-dwb-reichel]]",
        "Roedd rhoddion y chwarelwyr a chlychau Caerdydd wedi sefydlu dau goleg; gwnaeth eu prifathrawon cyntaf hwy’n golofnau prifysgol genedlaethol, un sydd wedi dysgu’r Cymry a’r byd byth oddi ar hynny.",
    ],
)

ADD["person:donald-davies"] = dict(
    en=[
        "## America and India",
        "The plaque at Treorchy remembers the idea of packets, but Davies’s working life ranged far wider. In his first years at the National Physical Laboratory, on the Pilot ACE, he made many contributions, above all to the electromechanical parts that fed the computer and took its results by means of Hollerith punched cards.[[cite:f25b-dwb-ddavies]] In 1954 he was awarded a Harkness Fellowship to study in the United States, and chose the Massachusetts Institute of Technology. There he found he was not allowed to attend the secret computer work, so instead he went to India for the United Nations, to look into a request from the Indian Statistical Institute for money to buy equipment from the Soviet Union.[[cite:f25b-dwb-ddavies]]",
        "## Cryotrons and Russian",
        "He came back to the National Physical Laboratory in 1955 to work on cryotrons, switching elements that used superconductivity, with which it was hoped to build very fast computers; the work foundered on problems of engineering.[[cite:f25b-dwb-ddavies]] He also led a small team writing programs to translate Russian. Texts were not then available in a form a machine could read, and it cost more to punch them on to cards than to translate them directly.[[cite:f25b-dwb-ddavies]]",
        "## Lectures in Japan",
        "His work on networks soon took him round the world. In 1969, the year the NPL network began to work, he gave a series of nine three-hour lectures in Japan, and he received the John Player Award of the British Computer Society for his work on the project.[[cite:f25b-dwb-ddavies]] The Society made him a Distinguished Fellow in 1975, the John von Neumann Society in Budapest honoured him in 1985, and the University of Salford made him an honorary Doctor of Science in 1989.[[cite:f25b-dwb-ddavies]]",
        "## Books for the Network Age",
        "He wrote the books from which others learned. Digital Techniques came out in 1963, Communication Networks for Computers, with Derek Barber, in 1973, and Computer Networks and their Protocols, with Barber, Price and Solomonides, in 1979, which the Dictionary of Welsh Biography calls a major contribution in its field.[[cite:f25b-dwb-ddavies]] Security for Computer Networks followed in 1984. He designed the basic security scheme and worked on tamper-resistant modules to store and carry the keys of cryptography.[[cite:f25b-dwb-ddavies]]",
        "## The Mechanising of Thought",
        "In all, the Dictionary says, he made important contributions to the mechanising of thought: to translation, retrieval, speech recognition, learning theory, pattern recognition, cybernetics and automated reasoning.[[cite:f25b-dwb-ddavies]] The twin born at Treorchy in 1924 had worked on nearly every question of the computer age, and in the end it was the plainest of all his ideas, the humble packet, that changed the whole world.",
    ],
    cy=[
        "## America ac India",
        "Mae’r plac yn Nhreorci’n cofio syniad y pecynnau, ond ymestynnodd bywyd gwaith Davies yn llawer ehangach. Yn ei flynyddoedd cyntaf yn y Labordy Ffisegol Cenedlaethol, ar y Pilot ACE, gwnaeth gyfraniadau lawer, yn bennaf i’r rhannau electromecanyddol a fwydai’r cyfrifiadur ac a gymerai ei ganlyniadau drwy gardiau pwnio Hollerith.[[cite:f25b-dwb-ddavies]] Yn 1954 dyfarnwyd Cymrodoriaeth Harkness iddo i astudio yn yr Unol Daleithiau, a dewisodd Sefydliad Technoleg Massachusetts. Yno cafodd na châi fynd at y gwaith cyfrifiadurol cyfrinachol, ac felly aeth i India dros y Cenhedloedd Unedig, i ymchwilio i gais gan Sefydliad Ystadegol India am arian i brynu offer o’r Undeb Sofietaidd.[[cite:f25b-dwb-ddavies]]",
        "## Cryotronau a Rwseg",
        "Daeth yn ôl i’r Labordy Ffisegol Cenedlaethol yn 1955 i weithio ar gryotronau, elfennau switsio a ddefnyddiai uwchddargludedd, y gobeithid adeiladu cyfrifiaduron cyflym iawn â hwy; methodd y gwaith ar broblemau peirianyddol.[[cite:f25b-dwb-ddavies]] Arweiniodd hefyd dîm bach yn ysgrifennu rhaglenni i gyfieithu Rwseg. Nid oedd testunau ar gael bryd hynny mewn ffurf y gallai peiriant ei darllen, ac roedd yn costio mwy i’w pwnio ar gardiau na’u cyfieithu’n uniongyrchol.[[cite:f25b-dwb-ddavies]]",
        "## Darlithiau yn Japan",
        "Cyn hir aeth ei waith ar rwydweithiau ag ef o amgylch y byd. Yn 1969, y flwyddyn y dechreuodd rhwydwaith y Labordy weithio, rhoddodd gyfres o naw darlith tair awr yn Japan, a derbyniodd Wobr John Player Cymdeithas Gyfrifiadurol Prydain am ei waith ar y prosiect.[[cite:f25b-dwb-ddavies]] Gwnaeth y Gymdeithas ef yn Gymrawd Nodedig yn 1975, anrhydeddodd Cymdeithas John von Neumann yn Budapest ef yn 1985, a gwnaeth Prifysgol Salford ef yn Ddoethur Gwyddoniaeth er anrhydedd yn 1989.[[cite:f25b-dwb-ddavies]]",
        "## Llyfrau i oes y rhwydwaith",
        "Ysgrifennodd y llyfrau y dysgodd eraill ohonynt. Daeth Digital Techniques allan yn 1963, Communication Networks for Computers, gyda Derek Barber, yn 1973, a Computer Networks and their Protocols, gyda Barber, Price a Solomonides, yn 1979, a eilw’r Bywgraffiadur yn gyfraniad mawr yn ei faes.[[cite:f25b-dwb-ddavies]] Dilynodd Security for Computer Networks yn 1984. Cynlluniodd y drefn ddiogelwch sylfaenol a gweithiodd ar fodiwlau na ellid ymyrryd â hwy i gadw a chludo allweddi cryptograffeg.[[cite:f25b-dwb-ddavies]]",
        "## Mecaneiddio meddwl",
        "At ei gilydd, medd y Bywgraffiadur, gwnaeth gyfraniadau pwysig i fecaneiddio prosesau meddwl: i gyfieithu, adalw, adnabod lleferydd, damcaniaeth dysgu, adnabod patrymau, seiberneteg a rhesymu awtomatig.[[cite:f25b-dwb-ddavies]] Roedd yr efaill a aned yn Nhreorci yn 1924 wedi gweithio ar bron bob cwestiwn yn oes y cyfrifiadur, ac yn y diwedd y symlaf o’i holl syniadau, y pecyn diymhongar, a newidiodd y byd i gyd.",
    ],
)

ADD["battle:carno"] = dict(
    en=[
        "## The Fall of Idwal Foel",
        "The quarrel settled at Carno had begun in 942, with the death of the father of the victors. J. E. Lloyd shows that Idwal Foel ab Anarawd of Gwynedd and Hywel of Deheubarth had ruled north and south side by side under the overlordship of the English king Athelstan.[[cite:f25b-lloyd1-942]] But in 942 Idwal, never easy under English rule, rose against the new king Edmund, and he and his brother Elisedd met the English in battle and were both killed.[[cite:f25b-lloyd1-942]] His sons were Iago and Idwal, the younger known as Ieuaf, ‘the junior’, to tell him from his father.[[cite:f25b-lloyd1-942]]",
        "## Ruler of All Wales",
        "Hywel then made himself master of Gwynedd, and most probably of Powys too, and in Lloyd’s judgement he united Wales almost as completely as any movement in its history.[[cite:f25b-lloyd1-942]] The law codes call him ‘by the grace of God ruler of all Wales’, and it was at this time, Lloyd thought, that he issued his coin, the only one known to have been struck for a Welsh prince.[[cite:f25b-lloyd1-942]] The events of 942, Lloyd wrote, prepared the way for the crowning work of Hywel’s life, the gathering of the laws of Wales into one written code.[[cite:f25b-lloyd1-942]]",
        "## The Kings of Gwynedd After Carno",
        "The victory at Carno gave Gwynedd back to the line of Idwal Foel, and the rule of the north passed among his sons and grandsons. Iago held the kingdom until 979, and then Ieuaf’s son, Hywel ab Ieuaf, became king of Gwynedd and reigned for six years.[[cite:f25b-lloyd1-345]] On his death in 985 his brother Cadwallon followed him, until in 986 Maredudd ab Owain of Deheubarth won the north and joined it again to the south.[[cite:f25b-lloyd1-345]] Even then the line of Idwal came back: Cynan ap Hywel ab Ieuaf ruled Gwynedd from 999 to 1005.[[cite:f25b-lloyd1-345]]",
        "## The Parish of Carno",
        "The field of the battle lies in a parish that Samuel Lewis described in the 1840s. He too recorded the battle fought there for the sovereignty of North Wales between the sons of Idwal Foel and the sons of Hywel Dda, which ended in favour of the sons of Idwal.[[cite:f25b-lewis-carno]] The parish covered nearly five thousand acres, three thousand of them mountain, a land of cattle and sheep, of ravines and steep slopes where the Afon, the Garno, the Cleddon and the Llwyd ran down in cascades.[[cite:f25b-lewis-carno]]",
        "Its church of St John the Baptist, rebuilt in 1807, had once belonged to the Knights of St John of Jerusalem, who were said to have had a house near it.[[cite:f25b-lewis-carno]] In the quiet valley on the border of north and south, the place where Iago and Ieuaf won back their father’s kingdom became a parish of hill farms, its name still the old name of the cairns.",
    ],
    cy=[
        "## Cwymp Idwal Foel",
        "Roedd y ffrae a setlwyd yng Ngharno wedi dechrau yn 942, gyda marw tad y buddugwyr. Dengys J. E. Lloyd fod Idwal Foel ab Anarawd o Wynedd a Hywel o Ddeheubarth wedi teyrnasu ar y gogledd a’r de ochr yn ochr dan oruchafiaeth Athelstan, brenin Lloegr.[[cite:f25b-lloyd1-942]] Ond yn 942 cododd Idwal, nad oedd byth yn esmwyth dan reolaeth Lloegr, yn erbyn y brenin newydd Edmund, a chyfarfu ef a’i frawd Elisedd â’r Saeson mewn brwydr a lladdwyd y ddau.[[cite:f25b-lloyd1-942]] Ei feibion oedd Iago ac Idwal, a’r ieuengaf yn cael ei alw’n Ieuaf i’w wahaniaethu oddi wrth ei dad.[[cite:f25b-lloyd1-942]]",
        "## Brenin Cymru oll",
        "Yna gwnaeth Hywel ei hun yn feistr ar Wynedd, ac ar Bowys hefyd yn ôl pob tebyg, ac ym marn Lloyd unodd Gymru bron mor llwyr ag unrhyw fudiad yn ei hanes.[[cite:f25b-lloyd1-942]] Geilw’r cyfreithiau ef ‘o rad Duw yn frenin Cymry oll’, a’r adeg hon, dybiai Lloyd, y bathodd ei geiniog, yr unig un y gwyddys iddi gael ei bathu i dywysog o Gymro.[[cite:f25b-lloyd1-942]] Paratôdd digwyddiadau 942, ysgrifennodd Lloyd, y ffordd at goron gwaith bywyd Hywel, casglu cyfreithiau Cymru’n un cod ysgrifenedig.[[cite:f25b-lloyd1-942]]",
        "## Brenhinoedd Gwynedd wedi Carno",
        "Rhoddodd buddugoliaeth Carno Wynedd yn ôl i linach Idwal Foel, ac aeth llywodraeth y gogledd rhwng ei feibion a’i wyrion. Daliodd Iago’r deyrnas hyd 979, ac yna daeth mab Ieuaf, Hywel ab Ieuaf, yn frenin Gwynedd a theyrnasu am chwe blynedd.[[cite:f25b-lloyd1-345]] Ar ei farw yn 985 dilynodd ei frawd Cadwallon ef, nes i Faredudd ab Owain o Ddeheubarth ennill y gogledd yn 986 a’i uno eto â’r de.[[cite:f25b-lloyd1-345]] Hyd yn oed wedyn daeth llinach Idwal yn ôl: teyrnasodd Cynan ap Hywel ab Ieuaf ar Wynedd o 999 hyd 1005.[[cite:f25b-lloyd1-345]]",
        "## Plwyf Carno",
        "Mae maes y frwydr mewn plwyf a ddisgrifiodd Samuel Lewis yn y 1840au. Cofnododd yntau y frwydr a ymladdwyd yno am frenhiniaeth Gogledd Cymru rhwng meibion Idwal Foel a meibion Hywel Dda, a ddaeth i ben o blaid meibion Idwal.[[cite:f25b-lewis-carno]] Cynhwysai’r plwyf bron bum mil o erwau, tair mil ohonynt yn fynydd, gwlad gwartheg a defaid, o geunentydd a llethrau serth lle rhedai’r Afon, y Garno, y Cleddon a’r Llwyd i lawr yn rhaeadrau.[[cite:f25b-lewis-carno]]",
        "Bu ei heglwys i Sant Ioan Fedyddiwr, a ailgodwyd yn 1807, unwaith yn eiddo i Farchogion Sant Ioan o Jerwsalem, y dywedid fod ganddynt dŷ gerllaw.[[cite:f25b-lewis-carno]] Yn y dyffryn tawel ar y ffin rhwng y gogledd a’r de, daeth y lle yr adenillodd Iago ac Ieuaf deyrnas eu tad yn blwyf o ffermydd mynydd, a’i enw’n dal yn hen enw’r carneddau.",
    ],
)

ADD["event:Fire at Penyberth"] = dict(
    en=[
        "## The Founding of the Blaid",
        "The fire in Llŷn grew out of a movement that two of the three had helped to found. Lewis Valentine was at the meetings in the Queen’s café in Caernarfon in 1924 that led to the founding of Plaid Genedlaethol Cymru, the National Party of Wales.[[cite:f25b-dwb-valentine]] The new party was launched at the Pwllheli Eisteddfod in August 1925, with Valentine as its first president, and D. J. Williams was among its founders too.[[cite:f25b-dwb-valentine]][[cite:f25b-dwb-djwilliams]] In the general election of 1929 Valentine was the party’s first parliamentary candidate, in Caernarfonshire, and 609 voters stood by him.[[cite:f25b-dwb-valentine]]",
        "## Mr X",
        "When the Air Ministry announced its plans for Porth Neigwl, on the old Penyberth estate, it was Valentine who acted first. He was the ‘Mr X’ who brought the matter to the notice of the press in December 1935, forcing Saunders Lewis to take a stand on the matter.[[cite:f25b-dwb-valentine]] In June 1936 he described the fierce clashes of the campaign in an article in Y Ddraig Goch called ‘Bedydd tân y Blaid Genedlaethol’, the National Party’s baptism of fire.[[cite:f25b-dwb-valentine]]",
        "## Speeches and Prison Letters",
        "At the hearing in Caernarfon in October 1936 both Valentine and Saunders Lewis made speeches, and the party published them as a pamphlet.[[cite:f25b-dwb-valentine]] After the trial in London the three were in Wormwood Scrubs from 20 January 1937.[[cite:f25b-dwb-valentine]] Valentine wrote of his time in prison in a series of articles called ‘Beddau’r byw’, the graves of the living, in Y Ddraig Goch between November 1937 and February 1939, and they are full of his humour and of his sympathy for his fellow prisoners.[[cite:f25b-dwb-valentine]] His chapel at Llandudno stood by him throughout, and welcomed him back to his ministry when he came home.[[cite:f25b-dwb-valentine]]",
        "## D. J. Williams of Fishguard",
        "The third man went back to his classroom. D. J. Williams, born at Pen-rhiw in Llansawel, had been a coal miner before he went to Aberystwyth and Oxford, and he taught at Fishguard Grammar School from 1919, as Welsh master from 1937 until 1945.[[cite:f25b-dwb-djwilliams]] With Kate Roberts he brought distinction to the Welsh short story, and his Hen Dŷ Ffarm of 1953, which Waldo Williams translated as The Old Farmhouse in 1961, is counted his masterpiece.[[cite:f25b-dwb-djwilliams]]",
        "The University of Wales made him an honorary Doctor of Letters in 1957, and he died on 4 January 1970, just after giving a patriotic address at a concert in Rhydcymerau chapel.[[cite:f25b-dwb-djwilliams]] The three men who gave themselves up at Pwllheli in 1936 gave Wales a minister, a teacher and a writer, and each, in his own way, spent the rest of his life serving the nation they had stood for that night in Llŷn.",
    ],
    cy=[
        "## Sefydlu’r Blaid",
        "Tyfodd y tân yn Llŷn o fudiad yr oedd dau o’r tri wedi helpu i’w sefydlu. Roedd Lewis Valentine yn y cyfarfodydd yng nghaffi’r Queen’s yng Nghaernarfon yn 1924 a arweiniodd at sefydlu Plaid Genedlaethol Cymru.[[cite:f25b-dwb-valentine]] Lansiwyd y blaid newydd yn Eisteddfod Pwllheli ym mis Awst 1925, gyda Valentine yn llywydd cyntaf, ac roedd D. J. Williams hefyd ymhlith ei sylfaenwyr.[[cite:f25b-dwb-valentine]][[cite:f25b-dwb-djwilliams]] Yn etholiad cyffredinol 1929 Valentine oedd ymgeisydd seneddol cyntaf y blaid, yn Sir Gaernarfon, a safodd 609 o bleidleiswyr gydag ef.[[cite:f25b-dwb-valentine]]",
        "## Mr X",
        "Pan gyhoeddodd y Weinyddiaeth Awyr ei chynlluniau ar gyfer Porth Neigwl, ar hen ystad Penyberth, Valentine a weithredodd gyntaf. Ef oedd y ‘Mr X’ a ddaeth â’r mater i sylw’r wasg ym mis Rhagfyr 1935, gan orfodi Saunders Lewis i gymryd safiad ar y mater.[[cite:f25b-dwb-valentine]] Ym mis Mehefin 1936 disgrifiodd wrthdaro ffyrnig yr ymgyrch mewn erthygl yn Y Ddraig Goch o’r enw ‘Bedydd tân y Blaid Genedlaethol’.[[cite:f25b-dwb-valentine]]",
        "## Areithiau a llythyrau carchar",
        "Yn y gwrandawiad yng Nghaernarfon ym mis Hydref 1936 traddododd Valentine a Saunders Lewis ill dau areithiau, a chyhoeddodd y blaid hwy’n bamffled.[[cite:f25b-dwb-valentine]] Wedi’r achos yn Llundain bu’r tri yn Wormwood Scrubs o 20 Ionawr 1937.[[cite:f25b-dwb-valentine]] Ysgrifennodd Valentine am ei amser yn y carchar mewn cyfres o erthyglau o’r enw ‘Beddau’r byw’ yn Y Ddraig Goch rhwng Tachwedd 1937 a Chwefror 1939, ac maent yn llawn o’i hiwmor a’i gydymdeimlad â’i gyd-garcharorion.[[cite:f25b-dwb-valentine]] Safodd ei gapel yn Llandudno gydag ef drwy’r cyfan, a’i groesawu’n ôl i’w weinidogaeth pan ddaeth adref.[[cite:f25b-dwb-valentine]]",
        "## D. J. Williams, Abergwaun",
        "Aeth y trydydd gŵr yn ôl i’w ystafell ddosbarth. Bu D. J. Williams, a aned ym Mhen-rhiw yn Llansawel, yn löwr cyn mynd i Aberystwyth a Rhydychen, a bu’n athro yn Ysgol Ramadeg Abergwaun o 1919, ac yn athro Cymraeg o 1937 hyd 1945.[[cite:f25b-dwb-djwilliams]] Gyda Kate Roberts rhoes fri ar y stori fer Gymraeg, a chyfrifir Hen Dŷ Ffarm, 1953, a gyfieithodd Waldo Williams fel The Old Farmhouse yn 1961, yn gampwaith iddo.[[cite:f25b-dwb-djwilliams]]",
        "Rhoddodd Prifysgol Cymru radd D.Litt. er anrhydedd iddo yn 1957, a bu farw ar 4 Ionawr 1970, yn union wedi traddodi anerchiad gwladgarol mewn cyngerdd yng nghapel Rhydcymerau.[[cite:f25b-dwb-djwilliams]] Rhoddodd y tri gŵr a ildiodd eu hunain ym Mhwllheli yn 1936 weinidog, athro a llenor i Gymru, a threuliodd pob un, yn ei ffordd ei hun, weddill ei oes yn gwasanaethu’r genedl y safasant drosti’r noson honno yn Llŷn.",
    ],
)
