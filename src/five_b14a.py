"""Five-minute top-ups, batch b14a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SL = ("Lewis (1849)", "Lewis (1849)")
_LLOYD1 = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I (1911), Internet Archive",
           "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. I (1911), Internet Archive")
_LLOYD2 = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II (1911), Internet Archive",
           "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. II (1911), Internet Archive")
_LS = ("Lloyd (1911)", "Lloyd (1911)")
_LL1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_LL2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"

# ---------- Lloyd ----------
_c("f14a-lloyd1-powys", _LS, "The Tribal Divisions of Wales, vol. I, pp. 243–245", _LLOYD1,
   ("Cadell died king of Powys in 808 and was followed by his son Cyngen; under Cyngen Powys was reduced to sore straits, "
    "being overrun by the English in 822, but this was a passing check, for Cyngen, who set up the stone cross to his "
    "great-grandfather Elise, held Iâl and spoke of the whole realm of Powys as under his sway; after a long reign he died "
    "a pilgrim at Rome about 854, the last king of Powys of the line of Cadell; Iâl, a long strip of upland in the west of "
    "the Alun valley reaching the Dee at the gorges of Llangollen, seems to have been the ancient home of the kings of "
    "Powys in the north, with Elise’s pillar and the church of Llanarmon-yn-Iâl named after St Germanus, and it was the "
    "heart of northern Powys and stayed in Welsh hands as long as the Welsh kept their independence; Edeyrnion took its "
    "name from Edern ap Cunedda, no dynasty from Edern is recorded, and the district probably came early under the rulers "
    "of Powys; its church of Corwen has an ancient cross of the same type as Elise’s pillar.",
    "Bu farw Cadell yn frenin Powys yn 808 a’i fab Cyngen a’i dilynodd; dan Gyngen bu Powys mewn cyfyngder mawr, a’r Saeson "
    "yn ei goresgyn yn 822, ond rhwystr dros dro oedd hynny, oherwydd daliai Cyngen, a gododd y groes faen er cof am ei "
    "hen daid Elise, Iâl, a soniai am deyrnas Powys gyfan fel petai dan ei law; wedi teyrnasiad hir bu farw’n bererin yn "
    "Rhufain tua 854, brenin olaf Powys o linach Cadell; Iâl, llain hir o ucheldir yng ngorllewin dyffryn Alun yn cyrraedd "
    "afon Dyfrdwy wrth geunentydd Llangollen, oedd cartref hynafol brenhinoedd Powys yn y gogledd, gyda philer Elise ac "
    "eglwys Llanarmon-yn-Iâl a enwyd ar ôl Sant Garmon, a hi oedd calon gogledd Powys, a arhosodd yn nwylo’r Cymry tra "
    "buont yn annibynnol; cafodd Edeirnion ei henw oddi wrth Edern ap Cunedda, ni chofnodir llinach o Edern, a daeth y "
    "fro yn gynnar dan reolwyr Powys; mae gan ei heglwys yng Nghorwen groes hynafol o’r un math â philer Elise."),
   _LL1)
_c("f14a-lloyd1-merfyn", _LS, "The Age of the Sea-Rovers: the House of Rhodri the Great, vol. I, pp. 323–327", _LLOYD1,
   ("On the death of Hywel ap Rhodri Molwynog in 825 the male line of Maelgwn Gwynedd seems to have ended, and Merfyn Frych "
    "took the throne of Gwynedd and the royal seat of Aberffraw; he was descended from Llywarch Hen, and his father Gwriad "
    "had married a daughter of Cynan ap Rhodri; bardic tradition says he came ‘from the land of Manaw’, and an inscription "
    "of about the ninth century, ‘Crux Guriat’, found in the Isle of Man in 1896, strengthens the case for the island; he "
    "married Nest, daughter of Cadell ap Brochwel of Powys, held his power for nineteen years against all rivals and the "
    "Danish raids, and died in 844, leaving it to his son Rhodri; Rhodri earned his title by gallant resistance to the "
    "northern marauders and even more by uniting most of Wales in a single realm, and to be of the blood of Rhodri Mawr was "
    "henceforth the first qualification for rule in Gwynedd and Deheubarth; Cyngen, last of the old line of Powys, died a "
    "pilgrim at Rome, and Rhodri, his nephew through Nest, took Powys; in 830 Egbert and in 853 Æthelwulf led armies against "
    "the Welsh, whose victories probably fell chiefly on Powys; after 872, when Gwgon, last king of Ceredigion, was drowned, "
    "Rhodri, married to his sister Angharad, took Seisyllwg; at his death he held all North Wales and much of the South; "
    "the ‘Sunday’s fight’ in Anglesey in 877 must have been against a heathen foe, and the Irish chronicles say Rhodri, "
    "king of the Welsh, sought safety in Ireland that year from the black gentiles; the next year he and his son (or "
    "brother) Gwriad were killed by the English, and a later rout of the English was hailed as ‘God’s vengeance for the "
    "slaughter of Rhodri’; no place-name of Scandinavian origin is found between Bardsey and Fishguard, except perhaps "
    "Harlech.",
    "Wedi marw Hywel ap Rhodri Molwynog yn 825 mae’n debyg i linach wrywaidd Maelgwn Gwynedd ddod i ben, a chipiodd Merfyn "
    "Frych orsedd Gwynedd a llys brenhinol Aberffraw; disgynnai o Lywarch Hen, ac roedd ei dad Gwriad wedi priodi merch i "
    "Gynan ap Rhodri; dywed traddodiad y beirdd iddo ddod ‘o dir Manaw’, ac mae arysgrif o tua’r nawfed ganrif, ‘Crux "
    "Guriat’, a gafwyd yn Ynys Manaw yn 1896, yn cryfhau’r achos dros yr ynys; priododd Nest ferch Cadell ap Brochwel o "
    "Bowys, cadwodd ei rym am bedair blynedd ar bymtheg yn erbyn pob cystadleuydd a chyrchoedd y Daniaid, a bu farw yn 844, "
    "gan ei adael i’w fab Rhodri; enillodd Rhodri ei deitl drwy wrthsefyll y môr-ladron o’r gogledd yn ddewr, a mwy fyth "
    "drwy uno’r rhan fwyaf o Gymru yn un deyrnas, ac o hynny ymlaen bod o waed Rhodri Mawr oedd yr amod cyntaf i reoli yng "
    "Ngwynedd a Deheubarth; bu farw Cyngen, olaf hen linach Powys, yn bererin yn Rhufain, a chymerodd Rhodri, ei nai drwy "
    "Nest, Bowys; yn 830 arweiniodd Egbert ac yn 853 Æthelwulf fyddinoedd yn erbyn y Cymry, a Phowys yn bennaf a ddioddefodd "
    "mae’n debyg; wedi 872, pan foddwyd Gwgon, brenin olaf Ceredigion, cymerodd Rhodri, gŵr ei chwaer Angharad, Seisyllwg; "
    "wrth farw daliai holl Ogledd Cymru a llawer o’r De; ymladdwyd ‘gwaith dyw Sul’ ym Môn yn 877 yn erbyn gelyn paganaidd, "
    "a dywed croniclau Iwerddon i Rodri, brenin y Cymry, ffoi i Iwerddon y flwyddyn honno rhag y paganiaid duon; y flwyddyn "
    "wedyn lladdwyd ef a’i fab (neu ei frawd) Gwriad gan y Saeson, a chyfarchwyd gorchfygu’r Saeson yn ddiweddarach fel "
    "‘dial Duw am ladd Rhodri’; ni cheir enw lle o darddiad Llychlynnaidd rhwng Enlli ac Abergwaun, ac eithrio Harlech "
    "efallai."),
   _LL1)
_c("f14a-lloyd1-cunedda", _LS, "The Sons of Cunedda, vol. I, pp. 117–118", _LLOYD1,
   ("A manuscript of the tenth century names the sons of Cunedda, among them Ceretic, Dunaut, Enniaun Girt and Etern, with "
    "a ninth, Typiaun, who died in Manaw Gododdin before the great expedition and was represented by his son Meriaun; "
    "their bounds were the Dee and the Teifi, and they held very many regions in Western Britain; the districts that kept "
    "the names of Cunedda’s sons and grandson include Rhufoniog, Dunoding, Ceredigion, Dogfeiling, Edeyrnion and "
    "Meirionydd.",
    "Mae llawysgrif o’r ddegfed ganrif yn enwi meibion Cunedda, yn eu plith Ceretic, Dunaut, Enniaun Girt ac Etern, gyda "
    "nawfed, Typiaun, a fu farw ym Manaw Gododdin cyn yr ymgyrch fawr ac a gynrychiolwyd gan ei fab Meriaun; eu terfynau "
    "oedd afon Dyfrdwy ac afon Teifi, a daliasant lawer iawn o diroedd yng Ngorllewin Prydain; mae’r ardaloedd a gadwodd "
    "enwau meibion ac ŵyr Cunedda yn cynnwys Rhufoniog, Dunoding, Ceredigion, Dogfeiling, Edeirnion a Meirionnydd."),
   _LL1)
_c("f14a-lloyd2-ial1086", _LS, "The Norman Conquest: First Stage, vol. II, chap. XI", _LLOYD2,
   ("By 1086 there had been considerable inroads on Welsh land: the commote of Iâl had been seized, and Earl Roger had "
    "granted it to Earl Hugh, because it marched with the hundred of Exestan.",
    "Erbyn 1086 cafwyd cryn dresmasu ar dir Cymru: roedd cwmwd Iâl wedi’i gipio, a’r Iarll Roger wedi’i roi i’r Iarll "
    "Hugh, am ei fod yn ffinio â chantref Exestan."),
   _LL2)
_c("f14a-lloyd2-ial", _LS, "Owain Gwynedd, vol. II, pp. 492–494", _LLOYD2,
   ("Having taken Moldsdale, Owain had Iâl within his grasp, and in 1149 built a castle at Buddugre that commanded the pass "
    "from Dyffryn Clwyd; this was Castell (or Tomen) y Rhodwydd, in the township of Bodigre’r Iarll and the parish of "
    "Llanarmon; in Leland’s day it was a sheepfold, known to him as Castell Cefn Du and said to have belonged to Owain "
    "Glyndŵr, no doubt a popular mistake for Owain Gwynedd; the Rev. John Lloyd of Ruthin visited it in 1693 and sent "
    "Edward Lhuyd an account; ‘Y Rhodwydd’ is explained as ‘the mound’; Buddugre was later divided between the lord of the "
    "commote and Valle Crucis Abbey; Madog’s lands were said to run from Pulford near Chester to the far point of Arwystli, "
    "or as Gwalchmai put it (in Lloyd’s English), ‘From Plynlimmon’s top to the gates of Chester, From the lights of "
    "high-roofed Bangor To the edge of Meirionydd’s limit’, the Bangor being Bangor Is-coed; the commote had for centuries "
    "been reckoned part of Powys.",
    "Wedi cipio Ystrad Alun, roedd Iâl o fewn gafael Owain, ac yn 1149 cododd gastell ym Muddugre a reolai’r bwlch o Ddyffryn "
    "Clwyd; hwn oedd Castell (neu Domen) y Rhodwydd, yn nhreflan Bodigre’r Iarll a phlwyf Llanarmon; yn nyddiau Leland "
    "corlan defaid ydoedd, a adwaenai ef fel Castell Cefn Du gan glywed iddo berthyn i Owain Glyndŵr, camgymeriad am Owain "
    "Gwynedd yn ddiau; ymwelodd y Parch. John Lloyd o Ruthun ag ef yn 1693 ac anfon disgrifiad at Edward Lhuyd; eglurir ‘Y "
    "Rhodwydd’ fel ‘y domen’; rhannwyd Buddugre wedyn rhwng arglwydd y cwmwd ac Abaty Glyn y Groes; dywedid bod tiroedd "
    "Madog yn ymestyn o Pulford ger Caer hyd eithaf Arwystli, neu yng ngeiriau Gwalchmai, o gopa Pumlumon hyd byrth Caer, o "
    "oleuadau Bangor uchel ei tho hyd derfyn Meirionnydd, sef Bangor Is-coed; cyfrifwyd y cwmwd yn rhan o Bowys ers "
    "canrifoedd."),
   _LL2)
_c("f14a-lloyd2-1157", _LS, "Owain Gwynedd, vol. II, pp. 497–500", _LLOYD2,
   ("Henry II had the support against Owain of the other princes of North Wales: Cadwaladr, Madog ap Maredudd, Madog’s "
    "brother Iorwerth the Red, and Hywel of Arwystli; Iorwerth Goch was the son of Maredudd of Powys, and according to "
    "Breuddwyd Rhonabwy he held no land in his brother Madog’s time and was captain of the guard (penteulu); after "
    "Henry’s departure Iorwerth the Red of Powys attacked and destroyed the castle in Iâl built in 1149 in token of the "
    "ascendancy of Gwynedd, and Owain lost his recent gains between the Clwyd and the Dee; Owain’s sun was clouded over, "
    "‘Yet it was but a temporary obscuration; in a few years the clouds which had gathered are seen slowly to disperse and "
    "his career ends as brilliantly as it had begun.’",
    "Cafodd Harri II gefnogaeth tywysogion eraill Gogledd Cymru yn erbyn Owain: Cadwaladr, Madog ap Maredudd, brawd Madog, "
    "Iorwerth Goch, a Hywel o Arwystli; mab Maredudd o Bowys oedd Iorwerth Goch, ac yn ôl Breuddwyd Rhonabwy nid oedd "
    "ganddo dir yn amser ei frawd Madog a bu’n benteulu; wedi i Harri ymadael ymosododd Iorwerth Goch o Bowys ar y castell "
    "yn Iâl a godwyd yn 1149 yn arwydd o oruchafiaeth Gwynedd a’i ddinistrio, a chollodd Owain ei enillion diweddar rhwng "
    "Clwyd a Dyfrdwy; cymylwyd haul Owain, ond dros dro yn unig: o fewn ychydig flynyddoedd gwelir y cymylau’n gwasgaru’n "
    "araf a daw ei yrfa i ben mor ddisglair ag y dechreuodd."),
   _LL2)
_c("f14a-lloyd2-fitz", _LS, "The Norman Conquest: First Stage, vol. II, pp. 374–376", _LLOYD2,
   ("William fitz Osbern guarded his earldom by building castles at Wigmore, Clifford, Ewias Harold, Monmouth and Chepstow, "
    "and made a vigorous attack on Maredudd ab Owain of Deheubarth, his brother Rhys ab Owain and Cadwgan ap Meurig of "
    "Morgannwg; Orderic says he laid low the kings of the Welsh, Rhys, Cadwgan and Maredudd; Gwent fell into his hands, "
    "and from his bases at Monmouth and Chepstow he pushed forward as far as the Usk, though many of its people kept their lands on the easy terms Gruffudd ap Llywelyn had allowed and the Welsh maers "
    "were left in office; he came to terms with Maredudd, giving him lawful possession of English manors such as three "
    "hides at Ley on the Lugg and lands at Kenchester, as a way of protecting the marches; fitz Osbern left England at the end of 1070 and was killed near "
    "Cassel in Flanders on 20 February 1071.",
    "Gwarchododd William fitz Osbern ei iarllaeth drwy godi cestyll yn Wigmore, Clifford, Ewias Harold, Trefynwy a "
    "Chas-gwent, ac ymosododd yn egnïol ar Faredudd ab Owain o Ddeheubarth, ei frawd Rhys ab Owain a Chadwgan ap Meurig o "
    "Forgannwg; dywed Orderic iddo daro i lawr frenhinoedd y Cymry, Rhys, Cadwgan a Maredudd; syrthiodd Gwent i’w ddwylo, "
    "ac o’i ddwy ganolfan yn Nhrefynwy a Chas-gwent gwthiodd ymlaen hyd afon Wysg, er i lawer o’i phobl gadw eu tiroedd ar yr amodau hawdd a ganiataodd Gruffudd ap Llywelyn a gadawyd y meiri Cymreig "
    "yn eu swyddi; daeth i gytundeb â Maredudd, gan roi iddo feddiant cyfreithlon ar faenorau Seisnig megis tair hid yn "
    "Ley ar afon Llugwy a thiroedd yn Kenchester, er mwyn gwarchod y gororau; gadawodd fitz Osbern Loegr ddiwedd 1070 a lladdwyd ef ger Cassel yn "
    "Fflandrys ar 20 Chwefror 1071."),
   _LL2)
_c("f14a-lloyd2-rhys", _LS, "Rhys ap Tewdwr, vol. II, pp. 392–394", _LLOYD2,
   ("After Rhys ab Owain’s death the throne of Deheubarth was claimed by Rhys ap Tewdwr, and for a year or two the claim seems not to have been seriously contested; until his fall in 1093 Rhys ap Tewdwr had considerable success in holding the Normans at arm’s length; Pwllgwdig, "
    "Goodwick near Fishguard, is called ‘brwydr Llanwnda’ in Mostyn MS 116; the correct pedigree, Rhys ap Tewdwr ap Cadell "
    "ab Einon ab Owain ap Hywel Dda, is given by Gerald of Wales and others, and the omission of Cadell by later writers "
    "made Rhys seem to do the deeds of his reign between the ages of eighty-five and a hundred; in 1081 Caradog ap Gruffudd "
    "pressed him so hard that he took refuge in the church of St Davids, where Gruffudd ap Cynan joined him and with him won "
    "Mynydd Carn, which set Rhys firmly on his throne; in 1081 William the Conqueror made his one visit to Wales, as far as "
    "St Davids, a pilgrimage in the Welsh annals (‘causa orationis’) and an armed expedition that freed many hundreds of men "
    "in the English chronicle; he most likely made peace with Rhys, and in 1086 ‘Riset’ of Wales paid the king a yearly rent "
    "of £40, the same sum Robert of Rhuddlan paid for Gwynedd; Domesday shows no effective Norman occupation within the "
    "modern counties of Radnor, Brecknock and Glamorgan.",
    "Wedi marw Rhys ab Owain hawliwyd gorsedd Deheubarth gan Rys ap Tewdwr, ac am flwyddyn neu ddwy mae’n ymddangos na heriwyd yr hawl o ddifrif; hyd ei gwymp yn 1093 llwyddodd Rhys ap Tewdwr yn rhyfeddol i gadw’r Normaniaid hyd braich; gelwir Pwllgwdig, Wdig ger "
    "Abergwaun, yn ‘brwydr Llanwnda’ yn llawysgrif Mostyn 116; rhoddir yr ach gywir, Rhys ap Tewdwr ap Cadell ab Einon ab "
    "Owain ap Hywel Dda, gan Gerallt Gymro ac eraill, a gwnaeth hepgor Cadell gan awduron diweddarach i Rys ymddangos fel "
    "petai’n cyflawni gwaith ei deyrnasiad rhwng pump a phedwar ugain a chant oed; yn 1081 gwasgodd Caradog ap Gruffudd "
    "arno mor galed nes iddo ffoi i eglwys Tyddewi, lle ymunodd Gruffudd ap Cynan ag ef ac ennill gydag ef Fynydd Carn, a "
    "sicrhaodd Rhys ar ei orsedd; yn 1081 daeth Gwilym y Gorchfygwr ar ei unig ymweliad â Chymru, hyd Dyddewi, pererindod "
    "yn ôl yr annalau Cymreig (‘causa orationis’) ac ymgyrch arfog a ryddhaodd gannoedd o ddynion yn ôl y cronicl Saesneg; "
    "mae’n debyg iddo wneud heddwch â Rhys, ac yn 1086 talai ‘Riset’ o Gymru rent blynyddol o £40 i’r brenin, yr un swm ag "
    "a dalai Robert o Ruddlan am Wynedd; nid yw Llyfr Domesday yn dangos meddiannu Normanaidd go iawn yn siroedd modern "
    "Maesyfed, Brycheiniog a Morgannwg."),
   _LL2)

# ---------- The fall of Cyngen ----------
ADD["battle:cyngen850"] = dict(
    en=[
        "## Powys in Cyngen’s Day",
        "The Cyngen who fell in AD 850 shared his name with the king of Powys, and that king’s story shows what Wales faced "
        "from the east while the Northmen came from the sea. Cadell, king of Powys, died in AD 808 and his son Cyngen took "
        "his place. Under Cyngen, Lloyd wrote, the realm was reduced to ‘sore straits’, for in AD 822 the English overran "
        "it. It was only a passing check. Cyngen held Iâl, the old heart of northern Powys, and there he set up the stone "
        "cross to the memory of his great-grandfather Elise, speaking of the whole of Powys as his own.[[cite:f14a-lloyd1-powys]]",
        "The pressure did not stop. In AD 830 Egbert of Wessex, and in AD 853 Æthelwulf, led armies against the Cymry, and "
        "Lloyd believed their blows fell hardest on the border realm of Powys. After a long reign the old king ended his "
        "days as a pilgrim in Rome, the last king of Powys of the line of Cadell.[[cite:f14a-lloyd1-powys,f14a-lloyd1-merfyn]]",
        "## A New House in Gwynedd",
        "While Powys held the east, a new royal house had risen in Gwynedd. When Hywel ap Rhodri Molwynog died in AD 825, "
        "the male line of Maelgwn Gwynedd seems to have come to an end, and Merfyn Frych, Merfyn the Freckled, took the "
        "throne and the royal seat of Aberffraw. He was descended from Llywarch Hen, and his father Gwriad had married a "
        "daughter of Cynan ap Rhodri. Bardic tradition says he came ‘from the land of Manaw’, and a stone found on the Isle "
        "of Man in 1896, carved with the words ‘Crux Guriat’, the Cross of Gwriad, made Lloyd think the island was indeed "
        "his home.[[cite:f14a-lloyd1-merfyn]]",
        "Merfyn married Nest, daughter of Cadell of Powys, and for nineteen years he held his kingdom against every rival "
        "and against the Danish raids. He died in AD 844 and left the kingdom to his son Rhodri.[[cite:f14a-lloyd1-merfyn]] "
        "So when Cyngen was killed by the heathen in AD 850, the man who would answer them was already king.",
        "## Rhodri Joins the Kingdoms",
        "Lloyd held that Rhodri earned the name ‘the Great’ by his gallant fight against the Northmen, and even more by "
        "uniting the greater part of Wales in a single realm. When Cyngen of Powys died at Rome, Rhodri, his nephew through "
        "his mother Nest, took Powys. After AD 872, when Gwgon, the last king of Ceredigion, was drowned, Rhodri, who had "
        "married Gwgon’s sister Angharad, took Seisyllwg too. At his death he held all of North Wales and much of the "
        "South. To be of the blood of Rhodri Mawr was from then on, in Lloyd’s words, ‘the first qualification for rule, "
        "alike in Gwynedd and in Deheubarth’.[[cite:f14a-lloyd1-merfyn]]",
        "## The Fight Goes On",
        "The struggle that opened with Cyngen’s death lasted all through Rhodri’s life. The ‘Sunday’s fight’ in Môn in AD "
        "877 was most likely against a heathen enemy, and the Irish chronicles say that in that year Rhodri, king of the "
        "Cymry, sought safety in Ireland from the ‘black gentiles’. The next year he was back in Wales, and he and his son, "
        "or his brother, Gwriad were killed by the English. When the English were routed some years later, the victory "
        "was hailed as ‘God’s vengeance for the slaughter of Rhodri’.[[cite:f14a-lloyd1-merfyn]]",
        "The Northmen came again and again, but they left few marks on the land. Lloyd noted that between Bardsey and "
        "Fishguard there is not one place-name of Norse origin, unless Harlech is one.[[cite:f14a-lloyd1-merfyn]] The coast "
        "where Cyngen fell stayed in the hands of the Cymry, and the kings who came after him made sure of it.",
    ],
    cy=[
        "## Powys yn nyddiau Cyngen",
        "Rhannai’r Cyngen a gwympodd yn 850 OC ei enw â brenin Powys, ac mae hanes y brenin hwnnw’n dangos beth oedd yn wynebu "
        "Cymru o’r dwyrain tra deuai’r Llychlynwyr o’r môr. Bu farw Cadell, brenin Powys, yn 808 OC a daeth ei fab Cyngen "
        "yn ei le. Dan Gyngen, ysgrifennodd Lloyd, roedd y deyrnas mewn ‘cyfyngder mawr’, oherwydd yn 822 OC fe’i "
        "goresgynnwyd gan y Saeson. Rhwystr dros dro yn unig oedd hynny. Daliai Cyngen Iâl, hen galon gogledd Powys, ac yno "
        "cododd y groes faen er cof am ei hen daid Elise, gan sôn am Bowys gyfan fel ei eiddo ei hun.[[cite:f14a-lloyd1-powys]]",
        "Ni pheidiodd y pwysau. Yn 830 OC arweiniodd Egbert o Wessex, ac yn 853 OC Æthelwulf, fyddinoedd yn erbyn y Cymry, a "
        "chredai Lloyd mai ar deyrnas y ffin, Powys, y disgynnodd eu hergydion trymaf. Wedi teyrnasiad hir gorffennodd yr "
        "hen frenin ei ddyddiau’n bererin yn Rhufain, brenin olaf Powys o linach Cadell.[[cite:f14a-lloyd1-powys,f14a-lloyd1-merfyn]]",
        "## Tŷ newydd yng Ngwynedd",
        "Tra daliai Powys y dwyrain, roedd tŷ brenhinol newydd wedi codi yng Ngwynedd. Pan fu farw Hywel ap Rhodri Molwynog "
        "yn 825 OC, mae’n ymddangos i linach wrywaidd Maelgwn Gwynedd ddod i ben, a chymerodd Merfyn Frych yr orsedd a llys "
        "brenhinol Aberffraw. Disgynnai o Lywarch Hen, ac roedd ei dad Gwriad wedi priodi merch i Gynan ap Rhodri. Dywed "
        "traddodiad y beirdd iddo ddod ‘o dir Manaw’, a gwnaeth carreg a gafwyd yn Ynys Manaw yn 1896, â’r geiriau ‘Crux "
        "Guriat’, Croes Gwriad, arni, i Lloyd gredu mai’r ynys honno oedd ei gartref.[[cite:f14a-lloyd1-merfyn]]",
        "Priododd Merfyn â Nest, merch Cadell o Bowys, ac am bedair blynedd ar bymtheg daliodd ei deyrnas yn erbyn pob "
        "cystadleuydd ac yn erbyn cyrchoedd y Daniaid. Bu farw yn 844 OC a gadael y deyrnas i’w fab Rhodri.[[cite:f14a-lloyd1-merfyn]] "
        "Felly pan laddwyd Cyngen gan y paganiaid yn 850 OC, roedd y gŵr a fyddai’n eu hateb eisoes yn frenin.",
        "## Rhodri’n uno’r teyrnasoedd",
        "Daliai Lloyd i Rodri ennill yr enw ‘Mawr’ drwy ei frwydro dewr yn erbyn y Llychlynwyr, a mwy fyth drwy uno’r rhan "
        "fwyaf o Gymru yn un deyrnas. Pan fu farw Cyngen o Bowys yn Rhufain, cymerodd Rhodri, ei nai drwy ei fam Nest, "
        "Bowys. Wedi 872 OC, pan foddwyd Gwgon, brenin olaf Ceredigion, cymerodd Rhodri, a oedd wedi priodi Angharad chwaer "
        "Gwgon, Seisyllwg hefyd. Wrth farw daliai holl Ogledd Cymru a llawer o’r De. O hynny ymlaen, yng ngeiriau Lloyd, bod "
        "o waed Rhodri Mawr oedd yr amod cyntaf i reoli, yng Ngwynedd ac yn Neheubarth fel ei gilydd.[[cite:f14a-lloyd1-merfyn]]",
        "## Y frwydr yn parhau",
        "Parhaodd y frwydr a ddechreuodd gyda marw Cyngen drwy gydol oes Rhodri. Ymladdwyd ‘gwaith dyw Sul’ ym Môn yn 877 OC "
        "yn erbyn gelyn paganaidd yn ôl pob tebyg, a dywed croniclau Iwerddon i Rodri, brenin y Cymry, geisio lloches yn "
        "Iwerddon y flwyddyn honno rhag y ‘paganiaid duon’. Y flwyddyn ganlynol roedd yn ôl yng Nghymru, a lladdwyd ef a’i "
        "fab, neu ei frawd, Gwriad gan y Saeson. Pan drechwyd y Saeson rai blynyddoedd wedyn, cyfarchwyd y fuddugoliaeth fel "
        "‘dial Duw am ladd Rhodri’.[[cite:f14a-lloyd1-merfyn]]",
        "Daeth y Llychlynwyr dro ar ôl tro, ond prin oedd yr olion a adawsant ar y tir. Nododd Lloyd nad oes yr un enw lle o "
        "darddiad Llychlynnaidd rhwng Enlli ac Abergwaun, oni bai fod Harlech yn un.[[cite:f14a-lloyd1-merfyn]] Arhosodd y "
        "glannau lle cwympodd Cyngen yn nwylo’r Cymry, a gofalodd y brenhinoedd a ddaeth ar ei ôl am hynny.",
    ],
)

# ---------- Iâl castle burned ----------
ADD["battle:ial1157"] = dict(
    en=[
        "## The Old Heart of Powys",
        "Iorwerth was winning back no ordinary piece of land. Lloyd thought Iâl the ancient home of the kings of Powys in "
        "the north: a long strip of upland in the west of the Alun valley, reaching down to the Dee at the gorges of "
        "Llangollen. Here stood the pillar that told of the valour of King Elise, and the old church of Llanarmon-yn-Iâl, "
        "named after St Germanus. Iâl, he wrote, was the heart of northern Powys, and it stayed in the hands of the Cymry as "
        "long as they kept their independence.[[cite:f14a-lloyd1-powys]]",
        "Its place on the border made it a prize for others too. By 1086 the Normans had seized the commote, and Earl Roger "
        "of Montgomery had granted it to Earl Hugh of Chester.[[cite:f14a-lloyd2-ial1086]] Powys won it back, and by the "
        "time the men of Gwynedd came over the hills in 1149, Iâl had for centuries been counted part of Powys.[[cite:f14a-lloyd2-ial]]",
        "## The Mound of Y Rhodwydd",
        "Owain Gwynedd had already taken Moldsdale, and with it Iâl was within his grasp. He built his castle at Buddugre, "
        "where it commanded the pass from Dyffryn Clwyd. It was the well-known Tomen y Rhodwydd, in the township of "
        "Bodigre’r Iarll and the parish of Llanarmon, and ‘Y Rhodwydd’ has been explained as ‘the mound’.[[cite:f14a-lloyd2-ial]]",
        "The castle was remembered long after it fell. In John Leland’s day, in the sixteenth century, the place was used "
        "as a sheepfold; he knew it as Castell Cefn Du and had heard that it belonged to Owain Glyndŵr, no doubt a mistake "
        "for Owain Gwynedd. In 1693 the Rev. John Lloyd of Ruthin visited it and sent Edward Lhuyd an account of it. Later "
        "still, Buddugre was divided between the lord of the commote and the monks of Valle Crucis.[[cite:f14a-lloyd2-ial]]",
        "## Iorwerth the Red",
        "Lloyd gathered what is known of the man who burned it. Iorwerth Goch was the son of Maredudd of Powys, and the "
        "romance Breuddwyd Rhonabwy says that in his brother Madog’s time he held no land of his own but served as "
        "penteulu, the captain of the household guard.[[cite:f14a-lloyd2-1157]]",
        "Madog’s realm was wide. His lands were said to run from Pulford, near Chester, to the far end of Arwystli, or, as "
        "the poet Gwalchmai put it in Lloyd’s English, ‘From Plynlimmon’s top to the gates of Chester, From the lights of "
        "high-roofed Bangor To the edge of Meirionydd’s limit’; the Bangor of the poem is Bangor Is-coed.[[cite:f14a-lloyd2-ial]]",
        "In the summer of 1157 Henry II had on his side the princes of North Wales who stood against Owain: his brother "
        "Cadwaladr, Madog, Madog’s brother Iorwerth the Red, and Hywel of Arwystli. When the king had gone home, Iorwerth "
        "struck at the castle built in 1149 as a sign of Gwynedd’s mastery, and with it Owain lost what he had lately won "
        "between the Clwyd and the Dee.[[cite:f14a-lloyd2-1157]]",
        "## The Clouds Pass",
        "For Owain it was a hard year, but not the end of his story. Lloyd wrote that his sun, which had shone so brightly, "
        "was clouded over in 1157, ‘yet it was but a temporary obscuration; in a few years the clouds which had gathered are "
        "seen slowly to disperse and his career ends as brilliantly as it had begun’.[[cite:f14a-lloyd2-1157]]",
        "So the burning of the castle in Iâl closed one chapter of the long rivalry between Gwynedd and Powys over the "
        "upland between the Clwyd and the Dee. The mound of Y Rhodwydd was left as its marker, and within eight years the "
        "two houses that had fought over it were standing side by side against the king.",
    ],
    cy=[
        "## Hen galon Powys",
        "Nid darn cyffredin o dir yr oedd Iorwerth yn ei ennill yn ôl. Credai Lloyd mai Iâl oedd cartref hynafol brenhinoedd "
        "Powys yn y gogledd: llain hir o ucheldir yng ngorllewin dyffryn Alun, yn cyrraedd i lawr at afon Dyfrdwy wrth "
        "geunentydd Llangollen. Yma safai’r piler a adroddai am wrhydri’r Brenin Elise, a hen eglwys Llanarmon-yn-Iâl, a "
        "enwyd ar ôl Sant Garmon. Iâl, meddai, oedd calon gogledd Powys, ac arhosodd yn nwylo’r Cymry tra buont yn cadw eu "
        "hannibyniaeth.[[cite:f14a-lloyd1-powys]]",
        "Gwnâi ei lle ar y ffin hi’n wobr i eraill hefyd. Erbyn 1086 roedd y Normaniaid wedi cipio’r cwmwd, a’r Iarll Roger "
        "o Drefaldwyn wedi’i roi i’r Iarll Hugh o Gaer.[[cite:f14a-lloyd2-ial1086]] Enillodd Powys hi’n ôl, ac erbyn i wŷr "
        "Gwynedd ddod dros y bryniau yn 1149, roedd Iâl wedi’i chyfrif yn rhan o Bowys ers canrifoedd.[[cite:f14a-lloyd2-ial]]",
        "## Tomen y Rhodwydd",
        "Roedd Owain Gwynedd eisoes wedi cipio Ystrad Alun, a chyda hynny roedd Iâl o fewn ei afael. Cododd ei gastell ym "
        "Muddugre, lle rheolai’r bwlch o Ddyffryn Clwyd. Hwn oedd Tomen y Rhodwydd adnabyddus, yn nhreflan Bodigre’r Iarll a "
        "phlwyf Llanarmon, ac eglurwyd ‘Y Rhodwydd’ fel ‘y domen’.[[cite:f14a-lloyd2-ial]]",
        "Cofiwyd y castell ymhell wedi iddo gwympo. Yn nyddiau John Leland, yn yr unfed ganrif ar bymtheg, corlan defaid "
        "oedd y lle; Castell Cefn Du oedd ei enw iddo, a chlywsai iddo berthyn i Owain Glyndŵr, camgymeriad am Owain Gwynedd "
        "yn ddiau. Yn 1693 ymwelodd y Parch. John Lloyd o Ruthun ag ef ac anfon disgrifiad ohono at Edward Lhuyd. Yn "
        "ddiweddarach eto rhannwyd Buddugre rhwng arglwydd y cwmwd a mynaich Glyn y Groes.[[cite:f14a-lloyd2-ial]]",
        "## Iorwerth Goch",
        "Casglodd Lloyd yr hyn sy’n hysbys am y gŵr a’i llosgodd. Mab Maredudd o Bowys oedd Iorwerth Goch, a dywed y "
        "rhamant Breuddwyd Rhonabwy nad oedd ganddo dir ei hun yn amser ei frawd Madog, ond iddo wasanaethu fel penteulu, "
        "capten gosgordd y llys.[[cite:f14a-lloyd2-1157]]",
        "Roedd teyrnas Madog yn eang. Dywedid bod ei diroedd yn ymestyn o Pulford, ger Caer, hyd eithaf Arwystli, neu, yng "
        "ngeiriau’r bardd Gwalchmai, o gopa Pumlumon hyd byrth Caer, ac o oleuadau Bangor uchel ei tho hyd derfyn "
        "Meirionnydd; Bangor Is-coed yw Bangor y gerdd.[[cite:f14a-lloyd2-ial]]",
        "Yn haf 1157 roedd gan Harri II o’i blaid dywysogion Gogledd Cymru a safai yn erbyn Owain: ei frawd Cadwaladr, "
        "Madog, brawd Madog, Iorwerth Goch, a Hywel o Arwystli. Wedi i’r brenin fynd adref, trawodd Iorwerth y castell a "
        "godwyd yn 1149 yn arwydd o oruchafiaeth Gwynedd, a chyda hynny collodd Owain yr hyn a enillasai’n ddiweddar rhwng "
        "Clwyd a Dyfrdwy.[[cite:f14a-lloyd2-1157]]",
        "## Y cymylau’n cilio",
        "Blwyddyn galed oedd hi i Owain, ond nid diwedd ei hanes. Ysgrifennodd Lloyd i’w haul, a fu’n tywynnu mor llachar, "
        "gael ei gymylu yn 1157, ond mai dros dro yn unig y bu hynny: o fewn ychydig flynyddoedd gwelir y cymylau’n "
        "gwasgaru’n araf, a daw ei yrfa i ben mor ddisglair ag y dechreuodd.[[cite:f14a-lloyd2-1157]]",
        "Felly caeodd llosgi’r castell yn Iâl un bennod yn yr ymryson hir rhwng Gwynedd a Phowys am yr ucheldir rhwng Clwyd "
        "a Dyfrdwy. Gadawyd Tomen y Rhodwydd yn nod iddi, ac o fewn wyth mlynedd roedd y ddau dŷ a fu’n ymladd amdani’n sefyll "
        "ochr yn ochr yn erbyn y brenin.",
    ],
)

# ---------- Gruffudd ab yr Ynad Coch ----------
ADD["person:gruffudd-ab-yr-ynad-coch"] = dict(
    en=[
        "## The Poets of the Princes",
        "Lloyd closed his history with Gruffudd’s lament, and modern readers give it the same place. For Jerry Hunter, ‘No "
        "Welsh poem is more iconic’ than this elegy, and posters of it hang on walls all over Wales. Gruffudd belonged to "
        "the last generation of the Poets of the Princes, whose praise poetry was often strictly bound by convention. His "
        "elegy breaks out of those bounds: Hunter calls it ‘arrestingly passionate and personal’.[[cite:g83-hunter-elegy]] "
        "Gruffudd himself came of a family known for its learning in native Welsh law, the ‘Red Magistrate’ of his name.[[cite:k4-elegy-nation]]",
        "## The War of 1282",
        "To hear the grief in the poem, it helps to know the year that went before it. In March 1282 the war broke out, and "
        "Edward I was taken completely by surprise. Its cause, Lloyd wrote, was the oppressive rule of the royal officials in "
        "the lands taken from Llywelyn, and the prince was drawn in more by the wrongs of his former people than by his own. "
        "On the eve of Palm Sunday his brother Dafydd took Hawarden castle, and in the week after, the leaders of the South "
        "attacked the royal castles of Aberystwyth, Llandovery and Carreg Cennen.[[cite:g05-lloyd-1282]]",
        "The Cymry had real victories that year. On 16 June a force under the Earl of Gloucester was beaten near Llandeilo "
        "Fawr, and on 6 November the knights crossing the bridge of boats over the Menai near Bangor were set upon and "
        "overwhelmed. Llywelyn refused an English estate worth £1,000 a year that was offered to end the war.[[cite:g05-lloyd-1282]] "
        "In November he went south to the highlands of Builth, to draw the king’s strength away from Gwynedd.[[cite:bt-irfon-lloyd]]",
        "## The Killing of the Eighteen",
        "Betrayed near Builth, Llywelyn fell with only a few men about him, away from the main fighting, and Gruffudd’s "
        "elegy speaks of ‘the killing of the eighteen’. The earliest record of his death, sent to the king by Roger "
        "Lestrange, dates it to the Friday after the feast of St Nicholas, which was 11 December.[[cite:g05-stephenson]] His "
        "body was buried in the abbey of Cwm Hir.[[cite:bt-irfon-lloyd]] With no heir to carry on, Lloyd wrote, his followers "
        "felt there was nothing left to live for, and Gruffudd’s lament shows it.[[cite:g05-lloyd-1282]]",
        "## Anger, Truth and the World",
        "The poem does more than mourn. Its rage is open: ‘Ys mau llid wrth Sais am fy nhreisiaw’, mine is anger at an "
        "Englishman for despoiling me. Among the questions about the wind and the oaks comes another: ‘Poni welwch chwi’r "
        "gwir yn ymgweiriaw?’, do you not see the truth preparing itself? The poet cries to God, ‘Och hyd atat ti, Dduw’, "
        "asks for ‘môr dros dir’, sea over land, and wonders ‘Pa beth y’n gedir i ohiriaw?’, why are we left lingering?[[cite:k4-elegy-nation]]",
        "One line holds the whole poem in a few words: ‘Poni welwch chwi’r byd wedi’r bydiaw?’, do you not see the world "
        "after the living? The word byd comes twice, as a noun and as the root of the verb bydiaw, which can mean to exist, "
        "to live, to fare or to flourish.[[cite:k4-elegy-nation]] Hunter calls the line ‘spectacularly simple and complex at "
        "one and the same time’, and the long rhyme in -aw, kept from start to finish, comes to sound like crying.[[cite:g83-hunter-elegy]]",
        "## The Poem’s Book",
        "The elegy has come down in the Red Book of Hergest, where it stands in column 1417 of the edition of its "
        "poetry.[[cite:me-elegy-dwb]] In 1996 Rhian M. Andrews edited Gruffudd’s poems in Gwaith Bleddyn Fardd a beirdd "
        "eraill ail hanner y drydedd ganrif ar ddeg, the collected work of the poets of the second half of the thirteenth "
        "century.[[cite:k4-elegy-nation]] Seven hundred years after it was first sung, the son of the Red Judge still speaks "
        "for Wales on the day it lost its last prince.",
    ],
    cy=[
        "## Beirdd y Tywysogion",
        "Caeodd Lloyd ei hanes â galarnad Gruffudd, ac mae darllenwyr heddiw yn rhoi’r un lle iddi. I Jerry Hunter, nid oes "
        "yr un gerdd Gymraeg yn fwy eiconig na’r farwnad hon, ac mae posteri ohoni ar waliau ledled Cymru. Perthynai Gruffudd "
        "i genhedlaeth olaf Beirdd y Tywysogion, a’u canu mawl yn aml yn gaeth i gonfensiwn. Mae ei farwnad ef yn torri’n "
        "rhydd o’r terfynau hynny: yn ôl Hunter mae’n drawiadol o angerddol a phersonol.[[cite:g83-hunter-elegy]] "
        "Deuai Gruffudd ei hun o deulu a oedd yn adnabyddus am ei ddysg yng nghyfraith Hywel, yr ‘Ynad Coch’ yn ei enw.[[cite:k4-elegy-nation]]",
        "## Rhyfel 1282",
        "I glywed y galar yn y gerdd, mae’n help gwybod am y flwyddyn a aeth o’i blaen. Ym mis Mawrth 1282 torrodd y rhyfel "
        "allan, a synnwyd Edward I yn llwyr. Ei achos, ysgrifennodd Lloyd, oedd gormes swyddogion y brenin yn y tiroedd a "
        "gymerwyd oddi ar Lywelyn, a thynnwyd y tywysog i mewn yn fwy gan gamweddau ei hen bobl na chan ei rai ei hun. Ar nos "
        "Sul y Blodau cipiodd ei frawd Dafydd gastell Penarlâg, ac yn yr wythnos wedyn ymosododd arweinwyr y De ar gestyll y "
        "brenin yn Aberystwyth, Llanymddyfri a Charreg Cennen.[[cite:g05-lloyd-1282]]",
        "Cafodd y Cymry fuddugoliaethau go iawn y flwyddyn honno. Ar 16 Mehefin trechwyd llu dan Iarll Caerloyw ger Llandeilo "
        "Fawr, ac ar 6 Tachwedd ymosodwyd ar y marchogion a groesai’r bont gychod dros y Fenai ger Bangor a’u llethu. "
        "Gwrthododd Llywelyn ystad yn Lloegr gwerth £1,000 y flwyddyn a gynigiwyd i ddod â’r rhyfel i ben.[[cite:g05-lloyd-1282]] "
        "Ym mis Tachwedd aeth i’r de i ucheldir Buellt, i dynnu nerth y brenin oddi wrth Wynedd.[[cite:bt-irfon-lloyd]]",
        "## Lladd y deunaw",
        "Wedi’i fradychu ger Llanfair-ym-Muallt, syrthiodd Llywelyn a dim ond ychydig o wŷr o’i gwmpas, draw o’r prif ymladd, ac mae marwnad Gruffudd "
        "yn sôn am ladd y deunaw. Mae’r cofnod cynharaf o’i farwolaeth, a anfonwyd at y brenin gan Roger Lestrange, yn ei "
        "dyddio i’r dydd Gwener wedi gŵyl Sant Nicolas, sef 11 Rhagfyr.[[cite:g05-stephenson]] Claddwyd ei gorff yn abaty Cwm "
        "Hir.[[cite:bt-irfon-lloyd]] Heb etifedd i gario ymlaen, ysgrifennodd Lloyd, teimlai ei ddilynwyr nad oedd dim ar ôl i "
        "fyw er ei fwyn, ac mae galarnad Gruffudd yn dangos hynny.[[cite:g05-lloyd-1282]]",
        "## Llid, gwirionedd a’r byd",
        "Mae’r gerdd yn gwneud mwy na galaru. Mae ei llid yn agored: ‘Ys mau llid wrth Sais am fy nhreisiaw’. Ymhlith y "
        "cwestiynau am y gwynt a’r deri daw un arall: ‘Poni welwch chwi’r gwir yn ymgweiriaw?’ Mae’r bardd yn gweiddi ar Dduw, "
        "‘Och hyd atat ti, Dduw’, yn gofyn am fôr dros dir, ac yn holi ‘Pa beth y’n gedir i ohiriaw?’[[cite:k4-elegy-nation]]",
        "Mae un llinell yn dal yr holl gerdd mewn ychydig eiriau: ‘Poni welwch chwi’r byd wedi’r bydiaw?’ Daw’r gair byd "
        "ddwywaith, yn enw ac yn wreiddyn y ferf bydiaw, a all olygu bod, byw, ymdaro neu ffynnu.[[cite:k4-elegy-nation]] "
        "Dywed Hunter fod y llinell yn rhyfeddol o syml ac yn gymhleth ar yr un pryd, a bod yr odl hir yn -aw, a gedwir o’r "
        "dechrau i’r diwedd, yn dod i swnio fel wylo.[[cite:g83-hunter-elegy]]",
        "## Llyfr y gerdd",
        "Daeth y farwnad i lawr yn Llyfr Coch Hergest, lle saif yng ngholofn 1417 yn yr argraffiad o’i farddoniaeth.[[cite:me-elegy-dwb]] "
        "Yn 1996 golygodd Rhian M. Andrews gerddi Gruffudd yn Gwaith Bleddyn Fardd a beirdd eraill ail hanner y drydedd ganrif "
        "ar ddeg, gwaith beirdd ail hanner y drydedd ganrif ar ddeg.[[cite:k4-elegy-nation]] Saith gan mlynedd wedi ei chanu "
        "gyntaf, mae mab yr Ynad Coch yn dal i lefaru dros Gymru ar y dydd y collodd ei thywysog olaf.",
    ],
)

# ---------- Gweunytwl ----------
ADD["battle:gweunytwl1077"] = dict(
    en=[
        "## A Prince Who Had Faced the Normans",
        "Rhys ab Owain had fought a greater enemy before he ever met the sons of Cadwgan. After the Norman Conquest William fitz Osbern, "
        "earl of Hereford, guarded his border with new castles at Wigmore, Clifford, Ewias Harold, Monmouth and Chepstow. "
        "He did not stop at defence: he made a vigorous attack on Maredudd ab Owain of Deheubarth, on his brother Rhys ab "
        "Owain, and on Cadwgan ap Meurig of Morgannwg. The Norman writer Orderic says he laid low the kings of the Cymry, "
        "Rhys, Cadwgan and Maredudd.[[cite:f14a-lloyd2-fitz]]",
        "From his two bases at Monmouth and Chepstow the earl pushed forward as far as the Usk, and the whole of Gwent fell into his hands, though many of its people kept their lands on the easy terms Gruffudd ap Llywelyn "
        "had allowed them, and their Welsh maers stayed in office. With Maredudd the earl came to terms, giving him English "
        "manors such as three hides at Ley on the Lugg and lands at Kenchester, so that the prince would guard the border rather than raid it. Then, at the end of 1070, fitz Osbern left "
        "England, and on 20 February 1071 he was killed in battle near Cassel in Flanders.[[cite:f14a-lloyd2-fitz]] The "
        "danger from Hereford eased, and the princes of the South were left to settle Deheubarth among themselves, at "
        "Camddwr and at Gweunytwl.",
        "## The Line of Hywel Dda",
        "When the fighting of the 1070s was over, the man who came out on top was Rhys ap Tewdwr. Gerald of Wales and other "
        "sources give his true descent: Rhys son of Tewdwr son of Cadell son of Einon son of Owain son of Hywel Dda. Later "
        "writers left Cadell out, Lloyd noted, and so made Rhys seem to do the deeds of his reign between the ages of "
        "eighty-five and a hundred. For a year or two, Lloyd wrote, his claim to the throne seems not to have been seriously contested.[[cite:f14a-lloyd2-rhys]]",
        "The battle that ended Rhys ab Owain’s rule, Pwllgwdig at Goodwick near Fishguard, is called ‘brwydr Llanwnda’ in one "
        "of the manuscripts of the chronicle. Three years later, in 1081, Caradog ap Gruffudd pressed Rhys ap Tewdwr so hard "
        "that he took refuge in the church of St Davids. There Gruffudd ap Cynan joined him, and together they won the "
        "victory of Mynydd Carn, which set Rhys firmly on his throne.[[cite:f14a-lloyd2-rhys]]",
        "## A Peace Made at St Davids",
        "The same year William the Conqueror made his only visit to Wales, as far as St Davids. The Welsh annals call it a "
        "pilgrimage, made ‘causa orationis’, for the sake of prayer; the English chronicle says he came with an army and "
        "freed many hundreds of men. Lloyd thought he most likely met the new king of Deheubarth there and made a peace "
        "that lasted the rest of William’s life. In Domesday Book, in 1086, ‘Riset’ of Wales pays the king a yearly rent of "
        "£40, the same sum Robert of Rhuddlan paid for Gwynedd.[[cite:f14a-lloyd2-rhys]]",
        "The peace held the Normans back. Domesday shows no real Norman hold anywhere in the later counties of Radnor, "
        "Brecknock and Glamorgan, and Lloyd judged that Rhys had great success in keeping the Normans at arm’s length until "
        "his fall in 1093.[[cite:f14a-lloyd2-rhys]] So the small fights of the 1070s, Gweunytwl among them, ended with "
        "Deheubarth in the hands of a king of the old line of Hywel Dda, the line that Rhys ab Owain had fought for twice and "
        "won.",
    ],
    cy=[
        "## Tywysog a wynebodd y Normaniaid",
        "Roedd Rhys ab Owain wedi ymladd gelyn mwy cyn iddo erioed gwrdd â meibion Cadwgan. Wedi’r Goncwest Normanaidd gwarchododd William "
        "fitz Osbern, iarll Henffordd, ei ffin â chestyll newydd yn Wigmore, Clifford, Ewias Harold, Trefynwy a Chas-gwent. Nid "
        "amddiffyn yn unig a wnaeth: ymosododd yn egnïol ar Faredudd ab Owain o Ddeheubarth, ar ei frawd Rhys ab Owain, ac ar "
        "Gadwgan ap Meurig o Forgannwg. Dywed yr awdur Normanaidd Orderic iddo daro i lawr frenhinoedd y Cymry, Rhys, Cadwgan "
        "a Maredudd.[[cite:f14a-lloyd2-fitz]]",
        "O’i ddwy ganolfan yn Nhrefynwy a Chas-gwent gwthiodd yr iarll ymlaen hyd afon Wysg, a syrthiodd Gwent gyfan i’w ddwylo, er i lawer o’i phobl gadw eu tiroedd ar yr amodau hawdd a ganiatasai Gruffudd ap "
        "Llywelyn iddynt, ac arhosodd eu meiri Cymreig yn eu swyddi. Daeth yr iarll i gytundeb â Maredudd, gan roi iddo "
        "faenorau yn Lloegr megis tair hid yn Ley ar afon Llugwy a thiroedd yn Kenchester, fel y byddai’r tywysog yn gwarchod y ffin yn hytrach na’i hanrheithio. Yna, ddiwedd 1070, gadawodd fitz "
        "Osbern Loegr, ac ar 20 Chwefror 1071 lladdwyd ef mewn brwydr ger Cassel yn Fflandrys.[[cite:f14a-lloyd2-fitz]] "
        "Llaciodd y perygl o Henffordd, a gadawyd tywysogion y De i benderfynu tynged Deheubarth rhyngddynt eu hunain, yng "
        "Nghamddwr ac yng Ngweunytwl.",
        "## Llinach Hywel Dda",
        "Pan ddaeth ymladd y 1070au i ben, Rhys ap Tewdwr a ddaeth i’r brig. Mae Gerallt Gymro a ffynonellau eraill yn rhoi "
        "ei ach gywir: Rhys ap Tewdwr ap Cadell ab Einon ab Owain ap Hywel Dda. Hepgorodd awduron diweddarach Cadell, nododd "
        "Lloyd, ac felly gwneud i Rys ymddangos fel petai’n cyflawni gwaith ei deyrnasiad rhwng pump a phedwar ugain oed a chant "
        "oed. Am flwyddyn neu ddwy, ysgrifennodd Lloyd, mae’n ymddangos na heriwyd ei hawl i’r orsedd o ddifrif.[[cite:f14a-lloyd2-rhys]]",
        "Gelwir y frwydr a roes ben ar deyrnasiad Rhys ab Owain, Pwllgwdig yn Wdig ger Abergwaun, yn ‘brwydr Llanwnda’ yn un "
        "o lawysgrifau’r cronicl. Dair blynedd wedyn, yn 1081, gwasgodd Caradog ap Gruffudd ar Rys ap Tewdwr mor galed nes "
        "iddo geisio lloches yn eglwys Tyddewi. Yno ymunodd Gruffudd ap Cynan ag ef, a chyda’i gilydd enillasant "
        "fuddugoliaeth Mynydd Carn, a sicrhaodd Rhys yn gadarn ar ei orsedd.[[cite:f14a-lloyd2-rhys]]",
        "## Heddwch a wnaed yn Nhyddewi",
        "Yr un flwyddyn daeth Gwilym y Gorchfygwr ar ei unig ymweliad â Chymru, hyd at Dyddewi. Pererindod oedd hi yn ôl yr "
        "annalau Cymreig, ‘causa orationis’, er mwyn gweddïo; dywed y cronicl Saesneg iddo ddod â byddin a rhyddhau cannoedd o "
        "ddynion. Tybiai Lloyd iddo gwrdd â brenin newydd Deheubarth yno, yn ôl pob tebyg, a gwneud heddwch a barhaodd weddill "
        "oes Gwilym. Yn Llyfr Domesday, yn 1086, mae ‘Riset’ o Gymru yn talu rhent blynyddol o £40 i’r brenin, yr un swm ag a "
        "dalai Robert o Ruddlan am Wynedd.[[cite:f14a-lloyd2-rhys]]",
        "Daliodd yr heddwch y Normaniaid yn ôl. Nid yw Domesday yn dangos gafael Normanaidd go iawn yn unman yn siroedd "
        "diweddarach Maesyfed, Brycheiniog a Morgannwg, a barnai Lloyd i Rys lwyddo’n fawr i gadw’r Normaniaid hyd braich hyd "
        "ei gwymp yn 1093.[[cite:f14a-lloyd2-rhys]] Felly daeth brwydrau bychain y 1070au, Gweunytwl yn eu plith, i ben gyda "
        "Deheubarth yn nwylo brenin o hen linach Hywel Dda, y llinach yr ymladdodd Rhys ab Owain drosti ddwywaith ac ennill.",
    ],
)

# ---------- Lewis (1849) and others: towns and places ----------
_c("f14a-lewis-llanfyllin", _SL, "Llanvyllin (Llan-Fyllin)", _LEWIS,
   ("A borough, market town and parish of 1,955 people, named from its church of St Myllin; in September 1645 Charles I "
    "passed one night here and next day dined at Brithdir, going on through Mochnant and over the mountains to Chirk "
    "Castle; the town lies in a fertile valley on the road from Shrewsbury to Bala and is cut by the river Abel, which joins "
    "the Cain; the trade is chiefly in malt, with several kilns and some tanneries; the market is on Thursday under the town "
    "hall, and fairs for horses, cattle and wares are held six times a year, with sheep and pigs sold the day before most of them; a neat bridge crosses the Abel in the main street; the first charter came from Llywelyn ap Gruffudd ap Gwenwynwyn in the time of Edward I, ratified by Edward de "
    "Charlton, lord of Powys, in the sixth year of Henry V, by Henry Grey in the 26th of Henry VI and by Queen Elizabeth in "
    "her fifth year; it gave the burgesses power to take, imprison and try thieves and to pursue them up to a league from "
    "the town, and a stranger living there a year and paying scot and lot could claim his freedom; Charles II, in the 25th "
    "year of his reign, set the government in two bailiffs, a high steward, a recorder and fifteen capital burgesses; from "
    "the 27th of Henry VIII the town shared with Llanidloes, Machynlleth and Welshpool in returning the member for "
    "Montgomery, lost the right in 1728 when the inhabitants refused to pay 13s. 4d. towards the member’s expenses, and had it "
    "restored by the Act of 1832; the town hall of brick was built in 1789 for £1,500 after the old one burned in 1775, its upper room forty-five feet long, lately fitted up as the court room of the county debt court set up in 1847; the "
    "church of St Myllin, of brick, was built in 1704 on the site of an older one, embattled with pinnacles, its brick tower "
    "holding a peal of six bells; in 1720 Mrs Vaughan of Llangedwin left £1,116 10s. to found charity schools for twenty boys "
    "and ten girls of the town and twelve boys of Llanfihangel, to be clothed every year, and her daughter Mary Strangeways added £400; the schools followed the National "
    "plan from 1820; the poor-law union was formed on 15 February 1837.",
    "Bwrdeistref, tref farchnad a phlwyf o 1,955 o bobl, a enwyd ar ôl ei heglwys i Sant Myllin; ym mis Medi 1645 treuliodd "
    "Siarl I noson yma, a thrannoeth ciniawodd ym Mrithdir, gan fynd ymlaen drwy Fochnant a thros y mynyddoedd i Gastell y "
    "Waun; saif y dref mewn dyffryn ffrwythlon ar y ffordd o Amwythig i’r Bala ac mae afon Abel, sy’n ymuno â’r Cain, yn "
    "rhedeg drwyddi; brag yw’r brif fasnach, gyda sawl odyn a rhai tanerdai; cynhelir y farchnad ar ddydd Iau dan neuadd y "
    "dref, a ffeiriau am geffylau, gwartheg a nwyddau chwe gwaith y flwyddyn, gyda defaid a moch yn cael eu gwerthu’r diwrnod cynt i’r rhan fwyaf ohonynt; mae pont daclus dros yr Abel yn y brif stryd; daeth y siarter gyntaf gan Lywelyn ap Gruffudd ap Gwenwynwyn yn amser Edward I, a’i chadarnhau gan Edward de "
    "Charlton, arglwydd Powys, yn chweched flwyddyn Harri V, gan Harri Grey yn 26ain flwyddyn Harri VI a chan y Frenhines "
    "Elisabeth yn ei phumed flwyddyn; rhoddai hawl i’r bwrdeisiaid ddal, carcharu a barnu lladron a’u hymlid hyd at "
    "gynghrair o’r dref, a gallai dieithryn a fu’n byw yno flwyddyn ac yn talu ei drethi hawlio’i ryddfraint; gosododd Siarl "
    "II, yn 25ain flwyddyn ei deyrnasiad, y llywodraeth mewn dau feili, uchel stiward, cofiadur a phymtheg prif fwrdais; o "
    "27ain flwyddyn Harri VIII rhannai’r dref â Llanidloes, Machynlleth a’r Trallwng yr hawl i ethol aelod Trefaldwyn, a "
    "chollodd hi yn 1728 pan wrthododd y trigolion dalu 13s. 4c. at gostau’r aelod, a’i chael yn ôl gan Ddeddf 1832; "
    "codwyd neuadd y dref o frics yn 1789 am £1,500 wedi i’r hen un losgi yn 1775, a’i hystafell uchaf yn bum troedfedd a deugain o hyd, a addaswyd yn ddiweddar yn ystafell llys i’r llys mân ddyledion sirol a sefydlwyd yn 1847; codwyd eglwys Sant Myllin, o frics, yn "
    "1704 ar safle un hŷn, â murfylchau a phinaclau, a’i thŵr brics yn dal cylch o chwe chloch; yn 1720 gadawodd Mrs "
    "Vaughan o Langedwyn £1,116 10s. i sefydlu ysgolion elusennol i ugain o fechgyn a deg o ferched y dref a deuddeg o "
    "fechgyn Llanfihangel, i’w dilladu bob blwyddyn, ac ychwanegodd ei merch Mary Strangeways £400; dilynai’r ysgolion y cynllun Cenedlaethol o 1820; ffurfiwyd undeb y "
    "tlodion ar 15 Chwefror 1837."),
   _BHO + "pp147-157")
_c("f14a-lewis-llanelli", _SL, "Llanelly (Llan-Elli)", _LEWIS,
   ("An incorporated seaport and market town of 11,155 people on the north bank of the Burry; forty years before it had been "
    "described as a small place, inhabited chiefly by sailors and men of the nearby coal mines, but iron, coal and limestone "
    "and its navigable estuary had raised it to manufacturing and commercial importance; an Act of 1807 enclosed the commons "
    "near the town and vested the land in trustees chosen from the burgesses, producing £500 a year for the town and harbour; "
    "the town was paved, supplied with water from the Lliedi, and an Act for lighting it with gas passed in 1835; the South "
    "Wales railway was in progress and a mechanics’ institute had been formed; the Llanelly Works smelted copper ore, drew "
    "silver from lead and copper and rolled copper, and the Cambrian Works smelted lead, both run by Sims, Willyams, Nevill "
    "and Co. with their own collieries, whose coal went to Cornwall, Ireland and the government steamers; the works had two "
    "pyramid-shaped chimneys 270 and 220 feet high; there were also tinplate works, iron foundries and potteries; the "
    "Llanelly Railway and Dock Company’s Act of 1828 gave a railway from the Llangennech collieries, opened in 1833, and a "
    "floating dock opened in July 1834, the railway later reaching Llanedy, Betws and Llandybie, 26½ miles with branches; the "
    "dock held fifty sail and admitted a ship of 1,000 tons, kept full by lofty stop-gates of African oak, with up to twenty-four feet of water on the sill, an outer tide-basin and a ship canal about half a mile long cut through the beach, and a reservoir filled by the sea to scour out the silt, and sheltered by the Glamorgan coast so that ships could enter or leave in almost any weather; copper worth £300,000 a year was shipped, and more than 230,000 "
    "tons of coal and culm, some to France, Spain, India and the West Indies for steamboats; markets on Thursday and "
    "Saturday, fairs on Holy Thursday and 30 September; a borough by prescription, whose courts leet were held by the "
    "steward of the lordship of Kidwelly, the jury of burgesses nominating a portreeve each spring; joined with Carmarthen "
    "in returning a member under the Act of 1832.",
    "Porthladd corfforedig a thref farchnad o 11,155 o bobl ar lan ogleddol afon Llwchwr; ddeugain mlynedd ynghynt "
    "disgrifiwyd hi fel lle bach, a’i thrigolion yn forwyr a gweithwyr y pyllau glo cyfagos yn bennaf, ond cododd haearn, "
    "glo a chalchfaen a’i haber mordwyol hi’n dref o bwys mewn diwydiant a masnach; caeodd Deddf 1807 y tiroedd comin ger y "
    "dref a’u rhoi i ymddiriedolwyr a ddewiswyd o blith y bwrdeisiaid, gan gynhyrchu £500 y flwyddyn i’r dref a’r harbwr; "
    "palmantwyd y dref, cafodd ddŵr o afon Lliedi, a phasiwyd Deddf i’w goleuo â nwy yn 1835; roedd rheilffordd De Cymru ar "
    "y gweill a sefydlwyd athrofa’r crefftwyr; toddai Gwaith Llanelli fwyn copr, tynnai arian o blwm a chopr a rholiai gopr, "
    "a thoddai’r Gwaith Cambrian blwm, y ddau dan Sims, Willyams, Nevill a’i Gwmni gyda’u glofeydd eu hunain, a âi eu glo i "
    "Gernyw, Iwerddon a llongau ager y llywodraeth; roedd gan y gweithfeydd ddwy simnai ar ffurf pyramid, 270 a 220 troedfedd "
    "o uchder; roedd hefyd weithfeydd tunplat, ffowndrïau haearn a chrochendai; rhoddodd Deddf 1828 Cwmni Rheilffordd a Doc "
    "Llanelli reilffordd o lofeydd Llangennech, a agorwyd yn 1833, a doc arnofio a agorwyd ym mis Gorffennaf 1834, a’r "
    "rheilffordd wedyn yn cyrraedd Llanedi, Betws a Llandybïe, 26½ milltir gyda’i changhennau; daliai’r doc hanner cant o "
    "longau a derbyniai long 1,000 tunnell, a’i gadw’n llawn gan lifddorau uchel o dderw Affrica, hyd at bedair troedfedd ar hugain o ddŵr ar y sil, gyda basn llanw allanol a chamlas longau tua hanner milltir o hyd drwy’r traeth, a chronfa a lenwid gan y môr i garthu’r llaid, ac yng nghysgod arfordir Morgannwg gallai llongau fynd a dod ym mron pob tywydd; allforid copr gwerth £300,000 y flwyddyn, a mwy na 230,000 tunnell o lo a chwlwm, "
    "peth i Ffrainc, Sbaen, India ac India’r Gorllewin i longau ager; marchnadoedd ddydd Iau a dydd Sadwrn, ffeiriau ar Ddydd "
    "Iau Dyrchafael a 30 Medi; bwrdeistref drwy arfer, a chynhelid ei llysoedd lît gan stiward arglwyddiaeth Cydweli, a "
    "rheithgor o fwrdeisiaid yn enwebu portrif bob gwanwyn; ymunodd â Chaerfyrddin i ethol aelod dan Ddeddf 1832."),
   _BHO + "pp1-14")
_c("f14a-lewis-llanybydder", _SL, "Llanybyther (Llan-y-Byddar)", _LEWIS,
   ("A parish of 1,120 people in two divisions, on the road from Lampeter to Carmarthen, with Pencarreg, Llanfihangel Rhos-y-corn, Llansawel and Llanllwni as its neighbours and a road from Llansawel to Llandysul crossing its common, bounded west and north by "
    "Cardiganshire; above 10,000 acres, about 2,000 unenclosed, taking in a large part of the country between the Teifi and "
    "the Cothi; fir and young oak the chief timber, oats and barley the chief crops; a ridge of high common crosses the "
    "parish from east to west, with streams north to the Teifi and south to the Cothi through deep glens, and on the common "
    "several carnau and monumental stones; the village stands on the Teifi, crossed here by a bridge; the parish also holds "
    "the villages of Glanduar and Abergorlech, where the Gorlech meets the Cothi; fairs on 21 June, 17 July and 1 and 21 "
    "November; the church of St Peter, seventy feet long with a chancel rebuilt in 1804, has 162 sittings, nearly all free; "
    "a chapel at Abergorlech; two places of worship for Independents and one each for Baptists and Calvinistic Methodists; a "
    "church school and six Sunday schools; half a mile from the church a camp called the Gaer crowns a high conical hill.",
    "Plwyf o 1,120 o bobl mewn dwy ran, ar y ffordd o Lanbedr Pont Steffan i Gaerfyrddin, Pencarreg, Llanfihangel Rhos-y-corn, Llansawel a Llanllwni yn gymdogion iddo a ffordd o Lansawel i Landysul yn croesi’r comin, a sir Aberteifi’n ffin iddo i’r "
    "gorllewin a’r gogledd; dros 10,000 erw, tua 2,000 heb eu cau, yn cynnwys rhan fawr o’r wlad rhwng Teifi a Chothi; "
    "ffynidwydd a derw ifanc yw’r prif goed, ceirch a haidd y prif gnydau; mae cefnen o dir comin uchel yn croesi’r plwyf o’r "
    "dwyrain i’r gorllewin, a nentydd yn llifo i’r gogledd i Deifi ac i’r de i Gothi drwy gymoedd dwfn, ac ar y comin mae "
    "sawl carn a maen coffa; saif y pentref ar afon Teifi, a groesir yma gan bont; mae’r plwyf hefyd yn cynnwys pentrefi "
    "Glanduar ac Abergorlech, lle cyferfydd Gorlech â Chothi; ffeiriau ar 21 Mehefin, 17 Gorffennaf ac 1 a 21 Tachwedd; mae "
    "eglwys Sant Pedr, saith deg troedfedd o hyd a’i changell wedi’i hailgodi yn 1804, yn dal 162 o seddau, bron i gyd yn "
    "rhydd; capel yn Abergorlech; dau addoldy i’r Annibynwyr ac un yr un i’r Bedyddwyr a’r Methodistiaid Calfinaidd; ysgol "
    "eglwys a chwe ysgol Sul; hanner milltir o’r eglwys mae gwersyll o’r enw’r Gaer ar ben bryn uchel siâp côn."),
   _BHO + "pp157-165")
_c("f14a-lewis-gelligaer", _SL, "Gellygaer (Gelli-Gaer)", _LEWIS,
   ("A parish of 3,215 people in the hundred of Caerphilly, named, Lewis says, ‘the fortress of the hazel grove’ from an "
    "ancient fortification within it, thought by some to be Roman from its form and the Roman masonry near it; bounded on "
    "the north-east and east by the Rhymney and on the west and north-west by the Bargoed Taf and the Clydach; nearly "
    "fourteen miles long and almost four broad, about 30,000 acres; little arable, the farmers relying on sheep; thousands "
    "of acres of common and much peat for fuel; iron ore, coal and slate; at Brithdir the Bute Ironworks, costing about "
    "£80,000, employed some 300 men, with 400 to 500 in its mines, and a slate quarry was worked; two tramroads, one down the "
    "Rhymney valley to the sea at Newport, the other nearly three miles to the Glamorganshire canal and the Taff Vale "
    "railway; most colliers lived in the next parish of Llanfabon; the church of St Cadoc, with a square tower and a font of "
    "the eleventh century; in 1715 Edward Lewis of Cilfach-fargoed left lands to found a school for twenty boys, to be taught, "
    "clothed and apprenticed, to help the poor and to endow a lectureship in Bedwellty and Mynyddislwyn; coal was later "
    "found in great abundance under these lands, so that their value greatly increased; for the school he left Crossvane Isaf and Uchaf, 308 acres producing £80 a year, and the farm of Tir Trosnant, reckoned to hold 84,000 tons of coal; the poor’s farm of Waun yr Eglwys was reckoned to hold 333,000 tons; the school’s whole income was £140 a year.",
    "Plwyf o 3,215 o bobl yng nghwmwd Caerffili, a enwyd, medd Lewis, ‘caer y gelli gyll’ oddi wrth amddiffynfa hynafol o’i "
    "fewn, a dybid gan rai yn Rhufeinig oherwydd ei ffurf a’r gwaith maen Rhufeinig gerllaw; afon Rhymni yn ffin iddo i’r "
    "gogledd-ddwyrain a’r dwyrain, a Thaf Bargod a Chlydach i’r gorllewin a’r gogledd-orllewin; bron pedair milltir ar ddeg o "
    "hyd a bron pedair o led, tua 30,000 erw; ychydig dir âr, a’r ffermwyr yn dibynnu ar ddefaid; miloedd o erwau o gomin a "
    "llawer o fawn yn danwydd; mwyn haearn, glo a llechfaen; ym Mrithdir cyflogai Gwaith Haearn Bute, a gostiodd tua "
    "£80,000, ryw 300 o ddynion, gyda 400 i 500 yn ei byllau, a gweithid chwarel lechi; dwy ffordd dram, un i lawr dyffryn "
    "Rhymni i’r môr yng Nghasnewydd, a’r llall bron dair milltir at gamlas Morgannwg a rheilffordd Dyffryn Taf; trigai’r "
    "rhan fwyaf o’r glowyr ym mhlwyf cyfagos Llanfabon; eglwys Sant Cadog, â thŵr sgwâr a bedyddfaen o’r unfed ganrif ar "
    "ddeg; yn 1715 gadawodd Edward Lewis o Gilfach-fargoed diroedd i sefydlu ysgol i ugain o fechgyn, i’w dysgu, eu dilladu "
    "a’u prentisio, i helpu’r tlodion ac i waddoli darlithyddiaeth ym Medwellte a Mynyddislwyn; cafwyd glo yn helaeth dan y "
    "tiroedd hyn yn ddiweddarach, fel y cynyddodd eu gwerth yn fawr; i’r ysgol gadawodd Crossvane Isaf ac Uchaf, 308 erw yn rhoi £80 y flwyddyn, a fferm Tir Trosnant, y tybid bod 84,000 tunnell o lo ynddi; tybid bod 333,000 tunnell yn fferm y tlodion, Waun yr Eglwys; incwm cyfan yr ysgol oedd £140 y flwyddyn."),
   _BHO + "pp358-385")
_c("f14a-lewis-lavernock", _SL, "Lavernock, otherwise Larnock", _LEWIS,
   ("A parish of 85 people in the union of Cardiff and the hundred of Dinas Powys, 7½ miles from Cardiff, on the shore of "
    "the Bristol Channel; the living a rectory joined with Penarth; the church of St Lawrence stands close to the water’s "
    "edge; lead ore had been worked but the works had stopped; the rock is lias limestone full of the usual fossils, and in "
    "the cliffs beneath it are tripoli and rotten stone in a red marly earth holding blocks of alabaster.",
    "Plwyf o 85 o bobl yn undeb Caerdydd a chantref Dinas Powys, 7½ milltir o Gaerdydd, ar lan Môr Hafren; y fywoliaeth "
    "yn rheithoriaeth wedi’i chyfuno â Phenarth; saif eglwys Sant Lawrens yn agos at fin y dŵr; gweithiwyd mwyn plwm ond "
    "daeth y gwaith i ben; calchfaen lias yw’r graig, yn llawn o’r ffosiliau arferol, ac yn y clogwyni oddi tano ceir tripoli "
    "a charreg bwdr mewn pridd marlaidd coch sy’n dal blociau o alabastr."),
   _BHO + "pp459-473")
_c("f14a-cadw-lavernock", ("Cadw", "Cadw"), "Anti-aircraft and Coastal Battery West of Lavernock Point (GM448)",
   ("Cadw, scheduled monument full report", "Cadw, adroddiad llawn heneb gofrestredig"),
   ("Scheduled on 22 August 1995, in the community of Sully: the remains of a combined heavy anti-aircraft and coastal "
    "battery of the Second World War, with two pairs of gun emplacements, each with a concrete holdfast and ready-use "
    "ammunition lockers, a command post that controlled the guns in their anti-aircraft role, and a five-bay magazine behind "
    "a blast wall; the guns could also be lowered to fire out to sea; a gun house about 150 m to the north-east and a coastal "
    "searchlight emplacement, one of a pair, 275 m to the south-west; of national importance as a relic of the defence of the "
    "Bristol Channel against German attack.",
    "Cofrestrwyd ar 22 Awst 1995, yng nghymuned Sili: olion batri gwrth-awyrennau trwm a batri arfordirol cyfun o’r Ail "
    "Ryfel Byd, gyda dau bâr o safleoedd gynnau, pob un â daliwr concrit a loceri ffrwydron parod, post gorchymyn a reolai’r "
    "gynnau wrth saethu at awyrennau, a storfa ffrwydron pum bae y tu ôl i fur ffrwydrad; gellid hefyd ostwng y gynnau i "
    "saethu allan i’r môr; tŷ gwn tua 150 m i’r gogledd-ddwyrain a safle chwilolau arfordirol, un o bâr, 275 m i’r "
    "de-orllewin; o bwys cenedlaethol fel crair o amddiffyn Môr Hafren rhag ymosodiad o’r Almaen."),
   "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=925")

# ---------- Llanfyllin ----------
ADD["town:town-llanfyllin"] = dict(
    en=[
        "## The King’s Night in 1645",
        "The town of malt and markets saw one night of high history. In September 1645, in the Civil War, Charles I passed a "
        "night at Llanfyllin. The next day he dined at Brithdir and rode on through Mochnant and along the tops of the "
        "mountains to Chirk Castle.[[cite:f14a-lewis-llanfyllin]]",
        "The town he saw lay in a fertile valley on the road from Shrewsbury to Bala, cut through by the little river Abel, "
        "which joins the Cain on its way to the Vyrnwy. When Samuel Lewis described it in 1849 it had 1,955 people (from the census of 1841), a neat "
        "bridge over the Abel in the main street, and a trade chiefly in malt, with several kilns and some tanneries. Six times a year fairs were held for horses, cattle and wares, and sheep and pigs were sold on the day before most of them.[[cite:f14a-lewis-llanfyllin]]",
        "## Charters and Freedoms",
        "The charter of Llywelyn ap Gruffudd ap Gwenwynwyn was kept and renewed for centuries. It was ratified by Edward de "
        "Charlton, lord of Powys, in the reign of Henry V, by Henry Grey in the reign of Henry VI, and by Queen Elizabeth. It "
        "gave the burgesses power to take, imprison and try thieves, and to chase them for up to a league from the town, "
        "and a stranger who lived there for a year and paid his share could claim the freedom of the borough.[[cite:f14a-lewis-llanfyllin]]",
        "Charles II set the borough’s government in two bailiffs, a high steward, a recorder and fifteen capital burgesses. "
        "From the reign of Henry VIII Llanfyllin shared with Llanidloes, Machynlleth and Welshpool in returning the member "
        "for Montgomery. In 1728 it lost that right, when its people refused to pay their 13s. 4d. towards the member’s "
        "costs, and the Reform Act of 1832 gave it back.[[cite:f14a-lewis-llanfyllin]]",
        "## The Brick Church and the Town Hall",
        "The church of St Myllin is built of brick. Lewis dates it to 1704, raised on the site of an older church that had "
        "fallen into decay. Its walls and its brick tower are embattled and topped with pinnacles, and the tower holds a "
        "fine peal of six bells.[[cite:f14a-lewis-llanfyllin]]",
        "The town hall in the main street, where the market met beneath its upper room, was also of brick. It was built in "
        "1789 for £1,500, raised by selling waste land, after the old town hall was destroyed by fire in 1775. Its upper "
        "room was forty-five feet long, and in Lewis’s day it had been fitted up as the court room of the county debt court set up in 1847.[[cite:f14a-lewis-llanfyllin]]",
        "## Schools for Two Parishes",
        "Llanfyllin also taught the children of the hills around it. In 1720 Mrs Vaughan of Llangedwin left £1,116 10s. to "
        "found charity schools for twenty boys and ten girls of the town and twelve boys of the parish of Llanfihangel, all "
        "to be clothed every year. Her daughter, Mary Strangeways, added £400, and from 1820 the schools were run on the "
        "National plan, in rooms near the church.[[cite:f14a-lewis-llanfyllin]]",
        "The Llanfihangel of that bequest is Llanfihangel-yng-Ngwynfa, the parish of Dolwar Fach, where Ann Griffiths was born "
        "in 1776. In 1837 the poor-law union was formed with Llanfyllin at its head, and a year later Y Dolydd rose to serve "
        "it.[[cite:f14a-lewis-llanfyllin]] From Myllin’s church to the charter, the schools and the workhouse, the little "
        "borough on the Cain, in the old cantref of Mechain, has served the valley for more than seven hundred years.",
    ],
    cy=[
        "## Noson y brenin yn 1645",
        "Gwelodd tref y brag a’r marchnadoedd un noson o hanes mawr. Ym mis Medi 1645, yn y Rhyfel Cartref, treuliodd Siarl I "
        "noson yn Llanfyllin. Drannoeth ciniawodd ym Mrithdir a marchogaeth ymlaen drwy Fochnant ac ar hyd pennau’r mynyddoedd "
        "i Gastell y Waun.[[cite:f14a-lewis-llanfyllin]]",
        "Gorweddai’r dref a welodd mewn dyffryn ffrwythlon ar y ffordd o Amwythig i’r Bala, a’r afon fach Abel yn rhedeg "
        "drwyddi cyn ymuno â’r Cain ar ei ffordd i afon Efyrnwy. Pan ddisgrifiodd Samuel Lewis hi yn 1849 roedd ynddi 1,955 o "
        "bobl (yn ôl cyfrifiad 1841), pont daclus dros yr Abel yn y brif stryd, a masnach mewn brag yn bennaf, gyda sawl odyn a rhai tanerdai. Chwe gwaith y flwyddyn cynhelid ffeiriau am geffylau, gwartheg a nwyddau, a gwerthid defaid a moch y diwrnod cyn y rhan fwyaf ohonynt.[[cite:f14a-lewis-llanfyllin]]",
        "## Siarteri a rhyddfreiniau",
        "Cadwyd ac adnewyddwyd siarter Llywelyn ap Gruffudd ap Gwenwynwyn am ganrifoedd. Fe’i cadarnhawyd gan Edward de "
        "Charlton, arglwydd Powys, yn nheyrnasiad Harri V, gan Harri Grey yn nheyrnasiad Harri VI, a chan y Frenhines "
        "Elisabeth. Rhoddai hawl i’r bwrdeisiaid ddal, carcharu a barnu lladron, a’u hymlid hyd at gynghrair o’r dref, a "
        "gallai dieithryn a fu’n byw yno am flwyddyn ac yn talu ei ran hawlio rhyddfraint y fwrdeistref.[[cite:f14a-lewis-llanfyllin]]",
        "Gosododd Siarl II lywodraeth y fwrdeistref mewn dau feili, uchel stiward, cofiadur a phymtheg prif fwrdais. O "
        "deyrnasiad Harri VIII rhannai Llanfyllin â Llanidloes, Machynlleth a’r Trallwng yr hawl i ethol aelod Trefaldwyn. Yn "
        "1728 collodd yr hawl honno, pan wrthododd ei phobl dalu eu 13s. 4c. at gostau’r aelod, a rhoddodd Deddf Diwygio 1832 "
        "hi’n ôl.[[cite:f14a-lewis-llanfyllin]]",
        "## Yr eglwys frics a neuadd y dref",
        "O frics y codwyd eglwys Sant Myllin. Mae Lewis yn ei dyddio i 1704, ar safle eglwys hŷn a oedd wedi dadfeilio. Mae "
        "murfylchau a phinaclau ar ei muriau a’i thŵr brics, ac mae’r tŵr yn dal cylch gwych o chwe chloch.[[cite:f14a-lewis-llanfyllin]]",
        "O frics hefyd yr oedd neuadd y dref yn y brif stryd, lle cyfarfyddai’r farchnad dan ei hystafell uchaf. Fe’i codwyd "
        "yn 1789 am £1,500, a godwyd drwy werthu tir diffaith, wedi i’r hen neuadd gael ei difa gan dân yn 1775. Roedd ei "
        "hystafell uchaf yn bum troedfedd a deugain o hyd, ac yn nyddiau Lewis roedd wedi’i haddasu’n ystafell llys i’r llys mân ddyledion sirol a sefydlwyd yn 1847.[[cite:f14a-lewis-llanfyllin]]",
        "## Ysgolion i ddau blwyf",
        "Dysgai Llanfyllin blant y bryniau o’i chwmpas hefyd. Yn 1720 gadawodd Mrs Vaughan o Langedwyn £1,116 10s. i sefydlu "
        "ysgolion elusennol i ugain o fechgyn a deg o ferched y dref a deuddeg o fechgyn plwyf Llanfihangel, pob un i’w "
        "ddilladu bob blwyddyn. Ychwanegodd ei merch, Mary Strangeways, £400, ac o 1820 rhedid yr ysgolion ar y cynllun "
        "Cenedlaethol, mewn ystafelloedd ger yr eglwys.[[cite:f14a-lewis-llanfyllin]]",
        "Llanfihangel y gymynrodd honno yw Llanfihangel-yng-Ngwynfa, plwyf Dolwar Fach, lle ganed Ann Griffiths yn 1776. Yn "
        "1837 ffurfiwyd undeb y tlodion â Llanfyllin yn ben arno, a blwyddyn wedyn cododd Y Dolydd i’w wasanaethu.[[cite:f14a-lewis-llanfyllin]] "
        "O eglwys Myllin i’r siarter, yr ysgolion a’r wyrcws, mae’r fwrdeistref fach ar lan y Cain, yn hen gantref Mechain, wedi gwasanaethu’r dyffryn "
        "am fwy na saith gan mlynedd.",
    ],
)

# ---------- Llanelli ----------
ADD["town:town-llanelli"] = dict(
    en=[
        "## A Small Port Grows",
        "Before tinplate made Llanelli famous, copper, coal and the sea had already made it a town. When Samuel Lewis wrote in "
        "1849, Llanelli had 11,155 people (from the census of 1841), yet forty years before it had been described as a small place, lived in chiefly by "
        "sailors and by men from the nearby coal pits. Its navigable estuary on the Burry and the iron, coal and limestone "
        "around it had raised it, he wrote, to manufacturing and commercial importance, and it was still growing fast.[[cite:f14a-lewis-llanelli]]",
        "An Act of 1807 enclosed the commons near the town and put the land in the hands of trustees chosen from the "
        "burgesses, who let it and spent the rent, about £500 a year, on the town and the harbour. New houses went up in "
        "almost every direction. The streets were paved, water came from the river Lliedi, an Act to light the town with gas "
        "was passed in 1835, and a mechanics’ institute had lately been founded. The South Wales railway was on its way.[[cite:f14a-lewis-llanelli]]",
        "## Copper, Lead and the Tall Chimneys",
        "The great works of the day were the Llanelly Works, which smelted copper ore, drew silver from lead and copper and "
        "rolled copper, and the Cambrian Works, which smelted lead. Both were run by Sims, Willyams, Nevill and Co., with "
        "their own collieries, whose coal went to Cornwall, to Ireland and to the government’s steamers. Two great "
        "chimneys, shaped like pyramids and 270 and 220 feet high, stood over the town. There were tinplate works too, iron "
        "foundries and potteries.[[cite:f14a-lewis-llanelli]]",
        "## The Dock of 1834",
        "To carry all this to sea, the Llanelly Railway and Dock Company won an Act in 1828. Its railway from the Llangennech "
        "collieries opened in 1833, and its floating dock in July 1834, built in spite of quicksands. The line was later "
        "carried on to Llanedi, Betws and Llandybie, twenty-six and a half miles with its branches. The dock could hold fifty "
        "ships and take in a vessel of 1,000 tons.[[cite:f14a-lewis-llanelli]]",
        "It was kept full by a pair of tall gates of African oak, with up to twenty-four feet of water over the sill at the highest spring tides. Ships reached the sea through an outer basin and a ship canal about half a mile long, cut through the beach, and a reservoir filled by the sea was let out to scour the silt from the entrance. Sheltered by the coast of Glamorgan, ships could come and go in almost any weather.[[cite:f14a-lewis-llanelli]]",
        "Through it went copper worth £300,000 a year, and more than 230,000 tons of coal and culm, some of it, for its fine "
        "quality, shipped to France, Spain, India and the West Indies for steamboats.[[cite:f14a-lewis-llanelli]]",
        "## Portreeve and Parliament",
        "Llanelli was a borough by ancient custom rather than by any known charter. Twice a year the steward of the lordship "
        "of Kidwelly held a court leet, and each spring a jury of burgesses chose one of their number to serve as "
        "portreeve. Under the Reform Act of 1832 the town joined Carmarthen in sending a member to Parliament. Its markets, "
        "on Thursday and Saturday, were well supplied, and its fairs fell on Holy Thursday and 30 September.[[cite:f14a-lewis-llanelli]]",
        "The town spoke two languages even then: in the parish church there were four services on a Sunday, two in Cymraeg "
        "and two in English.[[cite:f11a-lewis-llanelly]] From that busy port of copper and coal grew the Tinopolis of the "
        "years that followed, and the tinplate that Trostre still makes today.",
    ],
    cy=[
        "## Porthladd bach yn tyfu",
        "Cyn i’r tunplat wneud Llanelli’n enwog, roedd copr, glo a’r môr eisoes wedi’i gwneud yn dref. Pan ysgrifennodd Samuel "
        "Lewis yn 1849, roedd gan Lanelli 11,155 o bobl (yn ôl cyfrifiad 1841), ac eto ddeugain mlynedd ynghynt fe’i disgrifiwyd fel lle bach, a’i "
        "drigolion yn forwyr ac yn ddynion o’r pyllau glo cyfagos yn bennaf. Roedd ei haber fordwyol ar afon Llwchwr a’r "
        "haearn, y glo a’r calchfaen o’i chwmpas wedi’i chodi, meddai, yn dref o bwys mewn diwydiant a masnach, ac roedd yn "
        "dal i dyfu’n gyflym.[[cite:f14a-lewis-llanelli]]",
        "Caeodd Deddf 1807 y tiroedd comin ger y dref a’u rhoi yn nwylo ymddiriedolwyr a ddewiswyd o blith y bwrdeisiaid, a "
        "oedd yn eu gosod ac yn gwario’r rhent, tua £500 y flwyddyn, ar y dref a’r harbwr. Codwyd tai newydd ym mron pob "
        "cyfeiriad. Palmantwyd y strydoedd, deuai dŵr o afon Lliedi, pasiwyd Deddf i oleuo’r dref â nwy yn 1835, ac roedd "
        "athrofa’r crefftwyr newydd ei sefydlu. Roedd rheilffordd De Cymru ar ei ffordd.[[cite:f14a-lewis-llanelli]]",
        "## Copr, plwm a’r simneiau tal",
        "Gweithfeydd mawr y dydd oedd Gwaith Llanelli, a doddai fwyn copr, a dynnai arian o blwm a chopr ac a rholiai gopr, a’r "
        "Gwaith Cambrian, a doddai blwm. Rhedid y ddau gan Sims, Willyams, Nevill a’i Gwmni, gyda’u glofeydd eu hunain, a âi "
        "eu glo i Gernyw, i Iwerddon ac i longau ager y llywodraeth. Safai dwy simnai fawr ar ffurf pyramid, 270 a 220 "
        "troedfedd o uchder, uwchben y dref. Roedd yno hefyd weithfeydd tunplat, ffowndrïau haearn a chrochendai.[[cite:f14a-lewis-llanelli]]",
        "## Doc 1834",
        "I gario hyn oll i’r môr, enillodd Cwmni Rheilffordd a Doc Llanelli Ddeddf yn 1828. Agorodd ei reilffordd o lofeydd "
        "Llangennech yn 1833, a’i ddoc arnofio ym mis Gorffennaf 1834, a adeiladwyd er gwaethaf y traeth byw. Estynnwyd y lein "
        "wedyn i Lanedi, Betws a Llandybïe, chwe milltir ar hugain a hanner gyda’i changhennau. Gallai’r doc ddal hanner cant o "
        "longau a derbyn llong o 1,000 tunnell.[[cite:f14a-lewis-llanelli]]",
        "Fe’i cedwid yn llawn gan bâr o lifddorau tal o dderw Affrica, gyda hyd at bedair troedfedd ar hugain o ddŵr dros y sil ar y llanw mawr uchaf. Cyrhaeddai llongau’r môr drwy fasn allanol a chamlas longau tua hanner milltir o hyd, a dorrwyd drwy’r traeth, a gollyngid cronfa a lenwid gan y môr i garthu’r llaid o’r fynedfa. Dan gysgod arfordir Morgannwg, gallai llongau fynd a dod ym mron pob tywydd.[[cite:f14a-lewis-llanelli]]",
        "Drwyddo âi copr gwerth £300,000 y flwyddyn, a mwy na 230,000 tunnell o lo a chwlwm, a pheth ohono, am ei ansawdd "
        "rhagorol, yn cael ei gludo i Ffrainc, Sbaen, India ac India’r Gorllewin i longau ager.[[cite:f14a-lewis-llanelli]]",
        "## Portrif a Senedd",
        "Bwrdeistref drwy hen arfer oedd Llanelli yn hytrach na thrwy unrhyw siarter hysbys. Ddwywaith y flwyddyn cynhaliai "
        "stiward arglwyddiaeth Cydweli lys lît, a phob gwanwyn dewisai rheithgor o fwrdeisiaid un o’u plith i wasanaethu fel "
        "portrif. Dan Ddeddf Diwygio 1832 ymunodd y dref â Chaerfyrddin i anfon aelod i’r Senedd. Roedd digon ar ei "
        "marchnadoedd, ddydd Iau a dydd Sadwrn, a chynhelid ei ffeiriau ar Ddydd Iau Dyrchafael a 30 Medi.[[cite:f14a-lewis-llanelli]]",
        "Siaradai’r dref ddwy iaith hyd yn oed bryd hynny: yn eglwys y plwyf roedd pedwar gwasanaeth ar y Sul, dau yn Gymraeg a "
        "dau yn Saesneg.[[cite:f11a-lewis-llanelly]] O’r porthladd prysur hwnnw o gopr a glo y tyfodd Tinopolis y blynyddoedd "
        "a ddilynodd, a’r tunplat y mae Trostre’n dal i’w wneud heddiw.",
    ],
)

# ---------- Llanybydder ----------
ADD["town:town-llanybydder"] = dict(
    en=[
        "## The Parish Between Teifi and Cothi",
        "The fair and the poets belong to a wide parish of hill and valley. In 1849 Samuel Lewis counted 1,120 people (from the census of 1841) in "
        "Llanybydder, in a parish of more than 10,000 acres that took in a large part of the country between the Teifi and "
        "the Cothi, with Cardiganshire on its west and north. Fir and young oak were its chief trees, oats and barley its "
        "chief crops, and some 2,000 acres were still open land.[[cite:f14a-lewis-llanybydder]]",
        "A ridge of high common crossed the parish from east to west. Streams ran north from it to the Teifi and south to "
        "the Cothi through deep glens, and on the common stood several carnau and old standing stones. Besides the village "
        "on the Teifi, with its bridge, the parish held the villages of Glanduar and Abergorlech, where the Gorlech meets "
        "the Cothi. Half a mile from the church a camp called the Gaer crowned a tall conical hill.[[cite:f14a-lewis-llanybydder]]",
        "Its neighbours show how wide the parish was: Pencarreg to the north-east, Llanfihangel Rhos-y-corn to the south, Llansawel to the south-east and Llanllwni to the south-west, with the road from Llansawel to Llandysul running across its high common.[[cite:f14a-lewis-llanybydder]]",
        "## Church, Chapels and Fairs",
        "The parish church of St Peter was seventy feet long, with a chancel rebuilt in 1804, and had 162 sittings, nearly "
        "all of them free. There was a chapel at Abergorlech, two places of worship for the Independents and one each for "
        "the Baptists and the Calvinistic Methodists, a church school and six Sunday schools.[[cite:f14a-lewis-llanybydder]] "
        "Fairs were held on 21 June, 17 July, and 1 and 21 November; the fair of 1 November was the old Ffair Santesau, kept "
        "on All Saints’ Day.[[cite:f14a-lewis-llanybydder,t3b-lbs-santesau]]",
        "## Lewys the Outlaw Poet",
        "The greatest name of the parish is Lewys Glyn Cothi, and his life was as wide as his praise. Early on he was an "
        "outlaw in North Wales with Owain ap Gruffudd ap Nicolas, and few poets spread their praise so widely over Wales. "
        "Towards the end of his life his love for Jasper Tudor came back strongly, and prophecy grew in his poetry. There is "
        "a tradition that he was buried at Abergwili.[[cite:pg-lewys-dwb]]",
        "He wrote a few columns of the Red Book of Hergest with his own hand, and the White Book of Hergest is said to have "
        "been largely his work.[[cite:pg-lewys-dwb]] That great book belonged to the south-east, to Gwent and Morgannwg, and "
        "it held four of Lewys’s own poems. It was destroyed with other Wynnstay manuscripts in a fire at a bookbinder’s shop "
        "in London in 1810.[[cite:bk3-johnston-dg]]",
        "## Gwenogvryn’s Life’s Work",
        "Four hundred years after Lewys, another son of the parish gave his life to the old books. John Gwenogvryn Evans, "
        "born at Ffynnon-felfed in 1852, was apprenticed at sixteen to his uncle, a grocer in Lampeter, before going back to "
        "school under Gwilym Marles at Llandysul. Besides his Mabinogion from the Red Book of Hergest in 1887, he printed The "
        "Text of the Book of Llan Dav in 1893, and he planned a series of ‘Welsh Classics for the People’.[[cite:t3b-dwb-gwenogvryn]]",
        "So the parish by the Teifi bridge gave Wales both a great poet who wrote in the old manuscripts and a scholar who "
        "printed them for everyone to read, while its fairs carried on, month after month, by the river, where Lewis had counted four fairs a year in 1849.[[cite:f14a-lewis-llanybydder]]",
    ],
    cy=[
        "## Y plwyf rhwng Teifi a Chothi",
        "Perthyn y ffair a’r beirdd i blwyf eang o fryn a dyffryn. Yn 1849 cyfrifodd Samuel Lewis 1,120 o bobl (yn ôl cyfrifiad 1841) yn Llanybydder, "
        "mewn plwyf o fwy na 10,000 erw a gynhwysai ran fawr o’r wlad rhwng Teifi a Chothi, a sir Aberteifi i’r gorllewin ac "
        "i’r gogledd iddo. Ffynidwydd a derw ifanc oedd ei brif goed, ceirch a haidd ei brif gnydau, ac roedd tua 2,000 erw "
        "yn dal yn dir agored.[[cite:f14a-lewis-llanybydder]]",
        "Croesai cefnen o gomin uchel y plwyf o’r dwyrain i’r gorllewin. Rhedai nentydd ohoni tua’r gogledd i Deifi ac i’r de "
        "i Gothi drwy gymoedd dwfn, ac ar y comin safai sawl carn a hen faen hir. Heblaw’r pentref ar lan Teifi, a’i bont, "
        "roedd yn y plwyf bentrefi Glanduar ac Abergorlech, lle cyferfydd Gorlech â Chothi. Hanner milltir o’r eglwys roedd "
        "gwersyll o’r enw’r Gaer ar ben bryn uchel siâp côn.[[cite:f14a-lewis-llanybydder]]",
        "Mae ei gymdogion yn dangos mor eang oedd y plwyf: Pencarreg i’r gogledd-ddwyrain, Llanfihangel Rhos-y-corn i’r de, Llansawel i’r de-ddwyrain a Llanllwni i’r de-orllewin, a’r ffordd o Lansawel i Landysul yn rhedeg ar draws ei gomin uchel.[[cite:f14a-lewis-llanybydder]]",
        "## Eglwys, capeli a ffeiriau",
        "Roedd eglwys y plwyf, Sant Pedr, yn saith deg troedfedd o hyd, a’i changell wedi’i hailgodi yn 1804, a 162 o seddau "
        "ynddi, bron y cyfan yn rhydd. Roedd capel yn Abergorlech, dau addoldy i’r Annibynwyr ac un yr un i’r Bedyddwyr a’r "
        "Methodistiaid Calfinaidd, ysgol eglwys a chwe ysgol Sul.[[cite:f14a-lewis-llanybydder]] Cynhelid ffeiriau ar 21 "
        "Mehefin, 17 Gorffennaf, ac 1 a 21 Tachwedd; ffair 1 Tachwedd oedd yr hen Ffair Santesau, a gedwid ar Ddydd yr Holl "
        "Saint.[[cite:f14a-lewis-llanybydder,t3b-lbs-santesau]]",
        "## Lewys y bardd herwr",
        "Enw mwyaf y plwyf yw Lewys Glyn Cothi, ac roedd ei fywyd mor eang â’i fawl. Yn gynnar bu’n herwr yng Ngogledd Cymru "
        "gydag Owain ap Gruffudd ap Nicolas, a phrin yw’r beirdd a ledodd eu mawl mor eang dros Gymru. Tua diwedd ei oes "
        "adfywiodd ei gariad at Siasbar Tudur yn gryf, a thyfodd y canu darogan yn ei gerddi. Mae traddodiad iddo gael ei "
        "gladdu yn Abergwili.[[cite:pg-lewys-dwb]]",
        "Ysgrifennodd ychydig golofnau o Lyfr Coch Hergest â’i law ei hun, a dywedir mai ef a ysgrifennodd y rhan fwyaf o "
        "Lyfr Gwyn Hergest.[[cite:pg-lewys-dwb]] Perthynai’r llyfr mawr hwnnw i’r de-ddwyrain, i Went a Morgannwg, ac roedd "
        "ynddo bedair o gerddi Lewys ei hun. Fe’i difawyd gyda llawysgrifau eraill Wynnstay mewn tân yn siop rhwymwr llyfrau "
        "yn Llundain yn 1810.[[cite:bk3-johnston-dg]]",
        "## Gwaith oes Gwenogvryn",
        "Bedwar can mlynedd wedi Lewys, rhoddodd un arall o feibion y plwyf ei fywyd i’r hen lyfrau. Prentisiwyd John "
        "Gwenogvryn Evans, a aned yn Ffynnon-felfed yn 1852, yn un ar bymtheg oed gyda’i ewythr, groser yn Llanbedr Pont "
        "Steffan, cyn mynd yn ôl i’r ysgol dan Gwilym Marles yn Llandysul. Heblaw ei Fabinogion o Lyfr Coch Hergest yn 1887, "
        "argraffodd The Text of the Book of Llan Dav yn 1893, a chynlluniodd gyfres o ‘Welsh Classics for the People’.[[cite:t3b-dwb-gwenogvryn]]",
        "Felly rhoddodd y plwyf wrth bont Teifi i Gymru fardd mawr a ysgrifennodd yn yr hen lawysgrifau ac ysgolhaig a’u "
        "hargraffodd i bawb eu darllen, tra parhâi ei ffeiriau, fis ar ôl mis, ar lan yr afon, lle cyfrifasai Lewis bedair ffair y flwyddyn yn 1849.[[cite:f14a-lewis-llanybydder]]",
    ],
)

# ---------- Bargoed ----------
ADD["town:town-bargoed"] = dict(
    en=[
        "## The Parish of Gelligaer",
        "Long before the pit was sunk, Bargoed lay in the great hill parish of Gelligaer, and its river was a boundary then "
        "too. In 1849 Samuel Lewis described a parish of 3,215 people (from the census of 1841), nearly fourteen miles long and almost four broad, "
        "bounded on the east by the Rhymney and on the west by the Bargoed Taf and the Clydach. He took the name to mean "
        "‘the fortress of the hazel grove’, from an ancient camp in the parish that some thought Roman, from its shape and "
        "the Roman masonry found near it.[[cite:f14a-lewis-gelligaer]]",
        "The land rose in steep hills skirted with woods. Little of it was ploughed: the farmers lived by their sheep, "
        "thousands of acres were open common, and many acres of peat gave the people their fuel. The parish church was "
        "St Cadoc’s, a plain building with a square tower and a font of the eleventh century.[[cite:f14a-lewis-gelligaer]]",
        "## Iron, Coal and Tramroads",
        "Under the hills lay iron ore, coal and slate. In the hamlet of Brithdir stood the Bute Ironworks, built at a cost "
        "of about £80,000, with furnaces and engine houses faced in finely dressed stone; some 300 men worked there and 400 to "
        "500 more in its mines. A slate quarry was worked as well. Two tramroads carried the produce away, one down the Vale "
        "of Rhymney to the sea at Newport, the other nearly three miles to the Glamorganshire canal and the Taff Vale "
        "railway.[[cite:f14a-lewis-gelligaer]]",
        "## Edward Lewis of Cilfach-fargoed",
        "The Bargod gave its name to one of the parish’s best friends. In 1715 Edward Lewis of Cilfach-fargoed left lands to "
        "found a school for twenty boys, who were to be taught, clothed and then apprenticed, as well as to help the poor "
        "and to pay for a lecturer in the parishes of Bedwellty and Mynyddislwyn. He could not have known it, but coal was "
        "later found in great plenty under those farms, so that the value of his gift grew many times over.[[cite:f14a-lewis-gelligaer]]",
        "Lewis set out the riches in detail. For the school there were the farms of Crossvane Isaf and Uchaf, 308 acres bringing in £80 a year, and the farm of Tir Trosnant, which was reckoned to hold 84,000 tons of coal. Under Waun yr Eglwys, one of the farms left for the poor, lay an estimated 333,000 tons. In all, the school had £140 a year, a fine endowment for the children of a hill parish.[[cite:f14a-lewis-gelligaer]]",
        "## Alun Hoddinott’s Music",
        "Two centuries later the coal town gave Wales a composer. Alun Hoddinott was born in Bargoed on 11 August 1929, the "
        "son of a schoolteacher, and was one of the first members of the National Youth Orchestra of Wales, formed in 1946. "
        "He came to wide notice in 1954, when his Clarinet Concerto was played at the Cheltenham Festival by Gervase de Peyer "
        "and the Hallé under John Barbirolli.[[cite:pm-ahod-dwb]]",
        "He became a professor at Cardiff in 1967 and founded the Cardiff Festival of twentieth-century music, which brought "
        "composers such as Benjamin Britten and Olivier Messiaen to Wales. He wrote ten symphonies and operas such as The "
        "Beach of Falesá and The Trumpet Major, and he was proud to be called a Welsh composer.[[cite:pm-ahod-dwb]] From the "
        "hazel grove and the iron of Brithdir to the pit and the concert hall, the story of Bargoed is one of a valley that "
        "kept making new things.",
    ],
    cy=[
        "## Plwyf Gelli-gaer",
        "Ymhell cyn suddo’r pwll, gorweddai Bargod ym mhlwyf mynyddig mawr Gelli-gaer, ac roedd ei afon yn ffin bryd hynny "
        "hefyd. Yn 1849 disgrifiodd Samuel Lewis blwyf o 3,215 o bobl (yn ôl cyfrifiad 1841), bron pedair milltir ar ddeg o hyd a bron pedair o led, "
        "ac afon Rhymni’n ffin iddo i’r dwyrain a Thaf Bargod a Chlydach i’r gorllewin. Credai fod yr enw’n golygu ‘caer y "
        "gelli gyll’, oddi wrth wersyll hynafol yn y plwyf a dybid gan rai yn Rhufeinig, oherwydd ei ffurf a’r gwaith maen "
        "Rhufeinig a gafwyd gerllaw.[[cite:f14a-lewis-gelligaer]]",
        "Codai’r tir yn fryniau serth a choed ar eu llethrau. Ychydig ohono a gâi ei aredig: byw ar eu defaid a wnâi’r "
        "ffermwyr, roedd miloedd o erwau’n gomin agored, a rhoddai llawer erw o fawn danwydd i’r bobl. Eglwys y plwyf oedd "
        "eglwys Sant Cadog, adeilad plaen â thŵr sgwâr a bedyddfaen o’r unfed ganrif ar ddeg.[[cite:f14a-lewis-gelligaer]]",
        "## Haearn, glo a ffyrdd tram",
        "Dan y bryniau gorweddai mwyn haearn, glo a llechfaen. Yn nhreflan Brithdir safai Gwaith Haearn Bute, a godwyd am tua "
        "£80,000, â’i ffwrneisi a’i dai injan wedi’u hwynebu â cherrig nadd cain; gweithiai ryw 300 o ddynion yno a 400 i 500 "
        "arall yn ei byllau. Gweithid chwarel lechi hefyd. Cariai dwy ffordd dram y cynnyrch i ffwrdd, un i lawr Dyffryn "
        "Rhymni i’r môr yng Nghasnewydd, a’r llall bron dair milltir at gamlas Morgannwg a rheilffordd Dyffryn Taf.[[cite:f14a-lewis-gelligaer]]",
        "## Edward Lewis o Gilfach-fargoed",
        "Rhoddodd y Bargod ei enw i un o gyfeillion gorau’r plwyf. Yn 1715 gadawodd Edward Lewis o Gilfach-fargoed diroedd i "
        "sefydlu ysgol i ugain o fechgyn, i’w dysgu, eu dilladu ac yna eu prentisio, yn ogystal ag i helpu’r tlodion ac i dalu "
        "am ddarlithydd ym mhlwyfi Bedwellte a Mynyddislwyn. Ni allai fod wedi gwybod, ond cafwyd glo yn helaeth dan y ffermydd "
        "hynny’n ddiweddarach, fel y tyfodd gwerth ei rodd lawer gwaith drosodd.[[cite:f14a-lewis-gelligaer]]",
        "Rhoddodd Lewis y cyfoeth yn fanwl. I’r ysgol roedd ffermydd Crossvane Isaf ac Uchaf, 308 erw yn dod ag £80 y flwyddyn, a fferm Tir Trosnant, y tybid bod 84,000 tunnell o lo ynddi. Dan Waun yr Eglwys, un o’r ffermydd a adawyd i’r tlodion, gorweddai tua 333,000 tunnell yn ôl amcangyfrif. At ei gilydd roedd gan yr ysgol £140 y flwyddyn, gwaddol hael i blant plwyf mynyddig.[[cite:f14a-lewis-gelligaer]]",
        "## Cerddoriaeth Alun Hoddinott",
        "Ddwy ganrif wedyn rhoddodd y dref lo gyfansoddwr i Gymru. Ganed Alun Hoddinott ym Margod ar 11 Awst 1929, yn fab i "
        "athro ysgol, a bu’n un o aelodau cyntaf Cerddorfa Genedlaethol Ieuenctid Cymru, a ffurfiwyd yn 1946. Daeth i sylw "
        "eang yn 1954, pan chwaraewyd ei Goncerto i’r Clarinét yng Ngŵyl Cheltenham gan Gervase de Peyer a’r Hallé dan John "
        "Barbirolli.[[cite:pm-ahod-dwb]]",
        "Daeth yn athro prifysgol yng Nghaerdydd yn 1967 a sefydlodd Ŵyl Caerdydd o gerddoriaeth yr ugeinfed ganrif, a ddaeth â "
        "chyfansoddwyr megis Benjamin Britten ac Olivier Messiaen i Gymru. Ysgrifennodd ddeg symffoni ac operâu megis The Beach "
        "of Falesá a The Trumpet Major, ac roedd yn falch o gael ei alw’n gyfansoddwr Cymreig.[[cite:pm-ahod-dwb]] O’r gelli "
        "gyll a haearn Brithdir i’r pwll a’r neuadd gyngerdd, hanes cwm a ddaliodd i greu pethau newydd yw hanes Bargod.",
    ],
)

# ---------- Lavernock ----------
ADD["place:lavernock"] = dict(
    en=[
        "## The Parish on the Shore",
        "Before the world heard of it, Lavernock was one of the smallest parishes on the Glamorgan coast. When Samuel Lewis "
        "wrote in 1849, it had just 85 people (from the census of 1841). It lay in the hundred of Dinas Powys, seven and a half miles from Cardiff, on "
        "the shore of the Bristol Channel, and its living was joined with that of Penarth. Its church of St Lawrence stood "
        "close to the water’s edge, a few steps from the sea.[[cite:f14a-lewis-lavernock]]",
        "The cliffs themselves drew men of science long before the wireless did. Lewis noted that lead ore had once been "
        "worked here, though the works had stopped. The rock is lias limestone, full of fossils, and in the cliffs beneath "
        "it lie tripoli and rotten stone in a red marly earth, with blocks of alabaster bedded in it.[[cite:f14a-lewis-lavernock]]",
        "## Preece Before Marconi",
        "The Welsh engineer who backed Marconi had been sending messages without wires for years. William Preece, born at "
        "Caernarfon in 1834, spent his whole working life in telegraph and electrical engineering, and the Dictionary of "
        "Welsh Biography remembers him best for his pioneering work on wireless telegraphy. He made his trials across the "
        "Bristol Channel, the Menai Strait and the Solent, from the land to the Skerries lighthouse, and between coal mines.[[cite:pi-wpr-dwb]]",
        "He was a man of the new electric age in every way. He took a great interest in the early telephone and wrote two "
        "volumes on it, and he was elected a Fellow of the Royal Society in 1881.[[cite:pi-wpr-dwb]] Telephones, electric "
        "lighting and traction all engaged his attention, and when Marconi came to England in 1896 he found in Preece a warm "
        "supporter.[[cite:f13c-grace-preece]]",
        "## A Caernarfon Man",
        "Preece never forgot his home town. His father, Richard Matthias Preece, had come to Caernarfon in 1815 as a "
        "schoolmaster, and his mother Jane was a Caernarfon woman.[[cite:pi-wpr-dwb]] Educated at King’s College in London, "
        "he heard Michael Faraday lecture on electricity at the Royal Institution. Between 1862 and 1873 he worked on "
        "signalling for the railways, inventing many devices for the safety of trains, and he led in turn the Society of "
        "Telegraph Engineers, the Institution of Electrical Engineers and the Institution of Civil Engineers.[[cite:g21-graces-preece]]",
        "He was knighted when he left the Post Office in 1899, and the University of Wales made him an honorary Doctor of "
        "Science in 1911. In his last years he went home to Caernarfon, and he died there on 6 November 1913. France had made him an Officer of the Légion d’honneur, and the Dictionary of Welsh Biography remembers him as genial, thorough and industrious to the last degree.[[cite:g21-graces-preece,pi-wpr-dwb]]",
        "## The Guns on the Point",
        "The cliff that carried the first signals over the sea was later armed to guard it. In the Second World War a "
        "combined heavy anti-aircraft and coastal battery was built just west of Lavernock Point. It had two pairs of gun "
        "emplacements, each with a concrete holdfast and lockers for ready ammunition, a command post that aimed the guns at "
        "aircraft, and a five-bay magazine behind a blast wall. The guns could also be lowered to fire out to sea, and a "
        "searchlight stood on the shore below.[[cite:f14a-cadw-lavernock]]",
        "Cadw has scheduled the battery as a monument of national importance, a relic of the defence of the Bristol Channel "
        "against attack from the air and the sea.[[cite:f14a-cadw-lavernock]] So the point that first sent a signal across "
        "open water, ‘Are you ready?’, was ready in its turn half a century later.",
    ],
    cy=[
        "## Y plwyf ar y lan",
        "Cyn i’r byd glywed amdano, roedd Larnog yn un o’r plwyfi lleiaf ar arfordir Morgannwg. Pan ysgrifennodd Samuel Lewis "
        "yn 1849, dim ond 85 o bobl (yn ôl cyfrifiad 1841) oedd ynddo. Gorweddai yng nghantref Dinas Powys, saith milltir a hanner o Gaerdydd, ar lan "
        "Môr Hafren, ac roedd ei fywoliaeth wedi’i chyfuno â Phenarth. Safai ei eglwys, Sant Lawrens, yn agos at fin y dŵr, "
        "ychydig gamau o’r môr.[[cite:f14a-lewis-lavernock]]",
        "Denodd y clogwyni eu hunain wŷr gwyddoniaeth ymhell cyn y diwifr. Nododd Lewis fod mwyn plwm wedi’i weithio yma "
        "unwaith, er bod y gwaith wedi dod i ben. Calchfaen lias yw’r graig, yn llawn ffosiliau, ac yn y clogwyni oddi tano "
        "gorwedd tripoli a charreg bwdr mewn pridd marlaidd coch, a blociau o alabastr ynddo.[[cite:f14a-lewis-lavernock]]",
        "## Preece cyn Marconi",
        "Roedd y peiriannydd o Gymro a gefnogodd Marconi wedi bod yn anfon negeseuon heb wifrau ers blynyddoedd. Treuliodd "
        "William Preece, a aned yng Nghaernarfon yn 1834, ei holl fywyd gwaith ym myd y telegraff a pheirianneg drydanol, ac "
        "mae’r Bywgraffiadur yn ei gofio’n bennaf am ei waith arloesol ar y telegraff diwifr. Gwnaeth ei arbrofion ar draws Môr "
        "Hafren, Afon Menai a’r Solent, o’r tir i oleudy Ynysoedd y Moelrhoniaid, a rhwng pyllau glo.[[cite:pi-wpr-dwb]]",
        "Roedd yn ŵr o’r oes drydan newydd ym mhob ffordd. Cymerai ddiddordeb mawr yn y teleffon cynnar ac ysgrifennodd ddwy "
        "gyfrol amdano, ac fe’i hetholwyd yn Gymrawd o’r Gymdeithas Frenhinol yn 1881.[[cite:pi-wpr-dwb]] Denai teleffonau, "
        "golau trydan a thyniant ei sylw i gyd, a phan ddaeth Marconi i Loegr yn 1896 cafodd gefnogwr brwd yn Preece.[[cite:f13c-grace-preece]]",
        "## Gŵr o Gaernarfon",
        "Nid anghofiodd Preece ei dref enedigol. Roedd ei dad, Richard Matthias Preece, wedi dod i Gaernarfon yn 1815 yn "
        "athro ysgol, ac roedd ei fam Jane yn ferch o Gaernarfon.[[cite:pi-wpr-dwb]] Wedi’i addysgu yng Ngholeg y Brenin yn "
        "Llundain, clywodd Michael Faraday yn darlithio ar drydan yn y Sefydliad Brenhinol. Rhwng 1862 ac 1873 gweithiodd ar "
        "signalau i’r rheilffyrdd, gan ddyfeisio llawer o offer er diogelwch trenau, ac arweiniodd yn ei dro Gymdeithas y "
        "Peirianwyr Telegraff, Sefydliad y Peirianwyr Trydanol a Sefydliad y Peirianwyr Sifil.[[cite:g21-graces-preece]]",
        "Fe’i hurddwyd yn farchog pan adawodd Swyddfa’r Post yn 1899, a rhoddodd Prifysgol Cymru iddo radd Doethur mewn "
        "Gwyddoniaeth er anrhydedd yn 1911. Yn ei flynyddoedd olaf aeth adref i Gaernarfon, a bu farw yno ar 6 Tachwedd 1913. Roedd Ffrainc wedi’i wneud yn Swyddog y Légion d’honneur, ac mae’r Bywgraffiadur yn ei gofio fel gŵr hynaws, trylwyr a diwyd i’r eithaf.[[cite:g21-graces-preece,pi-wpr-dwb]]",
        "## Y gynnau ar y trwyn",
        "Arfogwyd y clogwyn a gariodd yr arwyddion cyntaf dros y môr yn ddiweddarach i’w warchod. Yn yr Ail Ryfel Byd codwyd "
        "batri gwrth-awyrennau trwm a batri arfordirol cyfun ychydig i’r gorllewin o Drwyn Larnog. Roedd ganddo ddau bâr o "
        "safleoedd gynnau, pob un â daliwr concrit a loceri i ffrwydron parod, post gorchymyn a anelai’r gynnau at awyrennau, a "
        "storfa ffrwydron pum bae y tu ôl i fur ffrwydrad. Gellid hefyd ostwng y gynnau i saethu allan i’r môr, a safai "
        "chwilolau ar y lan islaw.[[cite:f14a-cadw-lavernock]]",
        "Mae Cadw wedi cofrestru’r batri fel heneb o bwys cenedlaethol, crair o amddiffyn Môr Hafren rhag ymosodiad o’r awyr "
        "a’r môr.[[cite:f14a-cadw-lavernock]] Felly roedd y trwyn a anfonodd neges gyntaf dros ddŵr agored, ‘Are you ready?’, yn "
        "barod yn ei dro hanner canrif yn ddiweddarach.",
    ],
)

# ---------- Talysarn ----------
ADD["town:town-talysarn"] = dict(
    en=[
        "## A Valley Without One Landlord",
        "The great pit of Dorothea grew out of a valley that worked in a way of its own. The Nantlle valley was not owned by "
        "a single landlord, and so a whole series of small quarries grew up side by side. On "
        "Mynydd Cilgwyn, above the valley, quarrymen built smallholdings and cottages from 1798 onwards, each with its own "
        "strip of land, without any legal permission, and the tips of the Cilgwyn quarry are among the treasures of the "
        "World Heritage Site today.[[cite:g18-llechi-nantlle]]",
        "It was in this crowded valley of small pits that smaller quarries joined together, over the years, into the giant "
        "hole of Dorothea.[[cite:g25-coflein-dorothea]]",
        "## From Dolwyddelan to the Pits",
        "The preacher of Talysarn came to the valley as a quarryman. John Jones was born on 1 March 1796 at Tan-y-castell in "
        "Dolwyddelan. He worked first in a quarry at Trefriw, where the poet Ieuan Glan Geirionydd taught him, and he began "
        "to preach in 1821. Two years later he came to work in the quarry at Talysarn and Llanllyfni, and there he married "
        "Fanny Edwards.[[cite:g25-dwb-johnjones]]",
        "So the man who would become one of the most powerful preachers ever known in Wales had cut slate with his own "
        "hands, and later, with others, he bought the Dorothea quarry itself.[[cite:g25-dwb-johnjones]]",
        "## Learning the Strict Metres",
        "The village that heard John Jones preach also taught a great poet his craft. Robert Williams Parry went to school in "
        "Talysarn, then to the county schools at Caernarfon and Penygroes, and he was a pupil-teacher before he went to "
        "college at Aberystwyth and Bangor. He began as a poet of the strict metres, and he learnt them from two poets of "
        "Talysarn: Owen Edwards, ‘Anant’, a quarryman, and H. E. Jones, ‘Hywel Cefni’, a shopkeeper.[[cite:pm-rwp-dwb]]",
        "He won the chair at the Bangor students’ eisteddfod in 1908 with ‘Cantre’r Gwaelod’, and two years later the chair "
        "of the National Eisteddfod at Colwyn Bay with ‘Yr Haf’.[[cite:pm-rwp-dwb]]",
        "He went on learning all his life. He spent some months in Brittany for his master’s degree of 1912, on the links between Cymraeg and Breton, and he taught at Cefnddwysarn, at Barry and at Cardiff High School for Boys. He served in the army from November 1916 to December 1918, and in 1921 he became headteacher at Oakley Park in Montgomeryshire.[[cite:pm-rwp-dwb]]",
        "## The Poet of Summer and of Winter",
        "In the war years he wrote sonnets such as ‘Mae hiraeth yn y môr’ and ‘Gadael Tir’, and his memorial englynion to "
        "friends who fell, above all the famous sequence to Hedd Wyn. Between the wars he wrote poems of the countryside, "
        "among them ‘Eifionydd’, ‘Tylluanod’, ‘Clychau’r Gog’, ‘Y Llwynog’ and the remarkable ‘Drudwy Branwen’.[[cite:pm-rwp-dwb]]",
        "From 1922 until he retired in 1944 he lectured at Bangor, and he was counted one of the best prose writers of his "
        "day. He was a nationalist by conviction, for a time chairman of the Caernarfonshire branch of Plaid Cymru, and the "
        "burning of the bombing school in Llŷn in 1936 moved him to sonnets of protest. His two books of poems were Yr Haf a "
        "Cherddi Eraill in 1924 and Cerddi’r Gaeaf in 1952, the poems of summer and of winter. He died on 4 January 1956 "
        "and was buried at Coetmor, Bethesda.[[cite:pm-rwp-dwb]]",
        "The valley still speaks the language of its preacher and its poet. At the census of 2021, 69.8 per cent of the "
        "people of Talysarn could speak Cymraeg, and in Penygroes, next door, 83.0 per cent, one of the five highest shares "
        "in Gwynedd.[[cite:g25-gwynedd-census2021]]",
    ],
    cy=[
        "## Dyffryn heb un landlord",
        "Tyfodd pwll mawr Dorothea o ddyffryn a weithiai yn ei ffordd ei hun. Nid oedd Dyffryn Nantlle yn eiddo i un "
        "landlord, ac felly tyfodd cyfres gyfan o chwareli bach ochr yn ochr. Ar Fynydd "
        "Cilgwyn, uwchben y dyffryn, cododd chwarelwyr dyddynnod a bythynnod o 1798 ymlaen, pob un â’i lain ei hun o dir, heb "
        "unrhyw ganiatâd cyfreithiol, ac mae tomenni chwarel Cilgwyn ymhlith trysorau Safle Treftadaeth y Byd heddiw.[[cite:g18-llechi-nantlle]]",
        "Yn y dyffryn llawn chwareli bach hwn yr ymunodd chwareli llai, dros y blynyddoedd, yn dwll anferth Dorothea.[[cite:g25-coflein-dorothea]]",
        "## O Ddolwyddelan i’r pyllau",
        "Daeth pregethwr Tal-y-sarn i’r dyffryn yn chwarelwr. Ganed John Jones ar 1 Mawrth 1796 yn Nhan-y-castell, "
        "Dolwyddelan. Gweithiodd yn gyntaf mewn chwarel yn Nhrefriw, lle cafodd ei ddysgu gan y bardd Ieuan Glan Geirionydd, a "
        "dechreuodd bregethu yn 1821. Ddwy flynedd wedyn daeth i weithio yn chwarel Tal-y-sarn a Llanllyfni, ac yno priododd "
        "Fanny Edwards.[[cite:g25-dwb-johnjones]]",
        "Felly roedd y gŵr a fyddai’n un o’r pregethwyr grymusaf a welodd Cymru erioed wedi hollti llechi â’i ddwylo ei hun, "
        "ac yn ddiweddarach, gydag eraill, prynodd chwarel Dorothea ei hun.[[cite:g25-dwb-johnjones]]",
        "## Dysgu’r mesurau caeth",
        "Dysgodd y pentref a glywodd John Jones yn pregethu ei grefft i fardd mawr hefyd. Aeth Robert Williams Parry i’r ysgol "
        "yn Nhal-y-sarn, yna i ysgolion sir Caernarfon a Phen-y-groes, a bu’n ddisgybl-athro cyn mynd i’r coleg yn Aberystwyth "
        "a Bangor. Dechreuodd fel bardd y mesurau caeth, a’u dysgu gan ddau o feirdd Tal-y-sarn: Owen Edwards, ‘Anant’, "
        "chwarelwr, a H. E. Jones, ‘Hywel Cefni’, siopwr.[[cite:pm-rwp-dwb]]",
        "Enillodd gadair eisteddfod y myfyrwyr ym Mangor yn 1908 â ‘Cantre’r Gwaelod’, a dwy flynedd wedyn gadair yr "
        "Eisteddfod Genedlaethol ym Mae Colwyn â ‘Yr Haf’.[[cite:pm-rwp-dwb]]",
        "Daliodd i ddysgu ar hyd ei oes. Treuliodd rai misoedd yn Llydaw ar gyfer ei radd meistr yn 1912, ar y cysylltiadau rhwng y Gymraeg a’r Llydaweg, a bu’n athro yng Nghefnddwysarn, yn y Barri ac yn Ysgol Uwchradd y Bechgyn, Caerdydd. Bu yn y fyddin o fis Tachwedd 1916 hyd fis Rhagfyr 1918, ac yn 1921 daeth yn brifathro yn Oakley Park, sir Drefaldwyn.[[cite:pm-rwp-dwb]]",
        "## Bardd yr haf a’r gaeaf",
        "Ym mlynyddoedd y rhyfel ysgrifennodd sonedau megis ‘Mae hiraeth yn y môr’ a ‘Gadael Tir’, a’i englynion coffa i "
        "gyfeillion a gwympodd, yn anad dim y gyfres enwog i Hedd Wyn. Rhwng y rhyfeloedd canodd gerddi cefn gwlad, yn eu plith "
        "‘Eifionydd’, ‘Tylluanod’, ‘Clychau’r Gog’, ‘Y Llwynog’ a’r rhyfeddol ‘Drudwy Branwen’.[[cite:pm-rwp-dwb]]",
        "O 1922 hyd ei ymddeoliad yn 1944 bu’n darlithio ym Mangor, a chyfrifid ef yn un o lenorion rhyddiaith gorau ei ddydd. "
        "Roedd yn genedlaetholwr o argyhoeddiad, am gyfnod yn gadeirydd cangen sir Gaernarfon o Blaid Cymru, a symbylodd llosgi’r "
        "ysgol fomio yn Llŷn yn 1936 ef i ganu sonedau o brotest. Ei ddau lyfr o gerddi oedd Yr Haf a Cherddi Eraill yn 1924 a "
        "Cerddi’r Gaeaf yn 1952, cerddi’r haf a’r gaeaf. Bu farw ar 4 Ionawr 1956 a’i gladdu yng Nghoetmor, Bethesda.[[cite:pm-rwp-dwb]]",
        "Mae’r dyffryn yn dal i siarad iaith ei bregethwr a’i fardd. Yng nghyfrifiad 2021 gallai 69.8 y cant o bobl Tal-y-sarn "
        "siarad Cymraeg, ac ym Mhen-y-groes, drws nesaf, 83.0 y cant, un o’r pum cyfran uchaf yng Ngwynedd.[[cite:g25-gwynedd-census2021]]",
    ],
)

# ---------- people and trails ----------
_c("f14a-tnt-reardon", ("TNT Sports", "TNT Sports"),
   "Ray Reardon was a giant who never lost the glint in his eye or his love of snooker",
   ("Dave Hendon, TNT Sports (2024)", "Dave Hendon, TNT Sports (2024)"),
   ("He began playing at six on a small table his uncle Dan bought; at 15 he won a local club handicap and reached the final "
    "of the British Junior Championship; at 18 he lost an exhibition to A. J. Ford, then Welsh amateur champion, and resolved "
    "to improve his style; no World Championship was held from 1957 to 1964; he lost the 1966 English amateur final to John "
    "Spencer and turned professional at the same time as Spencer, the two of them helping to bring in a new era; he pressed "
    "for better venues, tables, lighting and referees, and he understood the tactical side of the game, which O’Sullivan’s father valued; besides six world titles he won the 1976 Masters and 21 other "
    "professional titles, and lost the 1982 world final 18–15 to Alex Higgins; he was the first of only twelve players to be "
    "world number one; he was nicknamed ‘Dracula’ for his black widow’s peak and played up to the cameras, appearing on "
    "Parkinson and light entertainment shows as a household name; after retiring in 1991 he played exhibitions on the "
    "holiday-camp circuit; in 2003 Ronnie O’Sullivan’s father asked him to guide his son; interviewed in 2023 at Churston "
    "Golf Club in Devon, where he was president, he was sharp at 90 and made a century break weeks later; Hendon calls him an "
    "icon and a working-class hero, the last titan of the early 1970s after John Spencer (died 2006) and Alex Higgins (died "
    "2010).",
    "Dechreuodd chwarae yn chwech oed ar fwrdd bach a brynodd ei ewythr Dan; yn 15 oed enillodd gystadleuaeth handicap clwb "
    "lleol a chyrraedd rownd derfynol Pencampwriaeth Iau Prydain; yn 18 oed collodd gêm arddangos i A. J. Ford, pencampwr "
    "amatur Cymru ar y pryd, a phenderfynu gwella’i ddull; ni chynhaliwyd Pencampwriaeth y Byd o 1957 hyd 1964; collodd "
    "rownd derfynol amatur Lloegr 1966 i John Spencer a throi’n broffesiynol yr un pryd â Spencer, a’r ddau’n helpu i agor "
    "oes newydd; pwysodd am well neuaddau, byrddau, goleuo a dyfarnwyr, a deallai ochr dactegol y gêm, a werthfawrogai tad O’Sullivan; heblaw chwe theitl byd enillodd y Meistri yn 1976 ac "
    "21 o deitlau proffesiynol eraill, a cholli rownd derfynol y byd yn 1982 o 18–15 i Alex Higgins; ef oedd y cyntaf o "
    "ddim ond deuddeg chwaraewr i fod yn rhif un y byd; cafodd y llysenw ‘Dracula’ am ei big gweddw du a chwaraeai i’r "
    "camerâu, gan ymddangos ar Parkinson a rhaglenni adloniant ysgafn yn enw cyfarwydd; wedi ymddeol yn 1991 chwaraeai "
    "gemau arddangos yn y gwersylloedd gwyliau; yn 2003 gofynnodd tad Ronnie O’Sullivan iddo arwain ei fab; mewn cyfweliad "
    "yn 2023 yng Nghlwb Golff Churston yn Nyfnaint, lle’r oedd yn llywydd, roedd yn finiog yn 90 oed a gwnaeth rediad o gant "
    "wythnosau wedyn; geilw Hendon ef yn eicon ac yn arwr y dosbarth gweithiol, yr olaf o gewri dechrau’r 1970au wedi John "
    "Spencer (bu farw 2006) ac Alex Higgins (bu farw 2010)."),
   "https://www.tntsports.co.uk/snooker/ray-reardon-dave-hendon_sto20019435/story.shtml")
_c("f14a-lewis-nantglyn", _SL, "Nantglyn (Nant-Glyn)", _LEWIS,
   ("A parish of 391 people in the union of Ruthin and the hundred of Isaled, four miles south-west of Denbigh, on a branch "
    "of the Clwyd near the centre of the county; almost seven miles long and four and a half broad, 5,600 acres, of which "
    "3,460 are common or waste; the views are closed to the south and west by lofty hills; fairs on 6 May and 27 October; the "
    "church is dedicated to St James; places of worship for Calvinistic Methodists and Baptists, each with a Sunday school; "
    "small charities, among them the rents of two tenements bought with parish money, given to the poor at Christmas; David Samwell, who sailed with Captain Cook as surgeon in the Discovery "
    "and saw his death, of which he wrote a narrative, was a native of the parish.",
    "Plwyf o 391 o bobl yn undeb Rhuthun a chantref Isaled, bedair milltir i’r de-orllewin o Ddinbych, ar un o ganghennau "
    "afon Clwyd ger canol y sir; bron saith milltir o hyd a phedair a hanner o led, 5,600 erw, a 3,460 ohonynt yn gomin neu’n "
    "dir diffaith; caeir y golygfeydd i’r de a’r gorllewin gan fryniau uchel; ffeiriau ar 6 Mai a 27 Hydref; cysegrwyd yr "
    "eglwys i Sant Iago; addoldai i’r Methodistiaid Calfinaidd a’r Bedyddwyr, ac ysgol Sul ym mhob un; elusennau bach, yn eu plith renti dau dŷ a brynwyd ag arian y plwyf, a "
    "roddir i’r tlodion adeg y Nadolig; brodor o’r plwyf oedd David Samwell, a hwyliodd gyda’r Capten Cook yn llawfeddyg ar "
    "y Discovery a gweld ei farwolaeth, ac a ysgrifennodd hanes amdani."),
   _BHO + "pp242-255")

# ---------- Ray Reardon ----------
ADD["person:ray-reardon"] = dict(
    en=[
        "## A Boy at the Table",
        "Ray’s road to the Crucible began in the snooker family of Tredegar. He first played at the age of six, on a small "
        "table his uncle Dan bought. At fifteen he won a local club handicap and reached the final of the British Junior "
        "Championship. At eighteen he lost an exhibition match to A. J. Ford, then the Welsh amateur champion, and the "
        "defeat made him resolve to improve his style.[[cite:f14a-tnt-reardon]]",
        "Those were lean years for the game itself. No World Championship was held at all from 1957 to 1964, the years when "
        "Ray went from the pit to the police.[[cite:f14a-tnt-reardon]]",
        "## A New Era",
        "When the professional game came back, Ray helped to remake it. In 1966 he lost the English amateur final to John "
        "Spencer, and the two men turned professional at the same time; together they helped to bring in a new era for "
        "snooker. Ray pressed for better organisation, for proper venues, tables, lighting and referees. He also understood the tactical side of the game as few did, and in later years that was exactly what Ronnie O’Sullivan’s father valued in him.[[cite:f14a-tnt-reardon]]",
        "His record speaks for itself. Besides his six world titles he won the Masters in 1976 and twenty-one other "
        "professional titles. He was the first of only twelve players to reach world number one, and in 1982 he "
        "was in the world final again, losing 18–15 to Alex Higgins.[[cite:f14a-tnt-reardon]] He won Pot Black a second "
        "time in 1979, ten years after the first.[[cite:g56-guardian-reardon]]",
        "## Dracula and the Cameras",
        "His six titles came as snooker turned into a television sport in the 1970s.[[cite:g56-guardian-reardon]] His "
        "black widow’s peak earned him the nickname ‘Dracula’, and he played up to the cameras. He appeared on Parkinson and "
        "on light entertainment shows, and became a household name far beyond the snooker halls.[[cite:f14a-tnt-reardon]] The "
        "BBC remembered the nickname at his death, alongside the six titles that made it famous.[[cite:g56-bbc-reardon-obit]]",
        "## The Last Titan",
        "After he retired from competition in 1991, at fifty-eight,[[cite:g56-bbc-reardon-obit]] he went to live at Brixham in Devon,[[cite:g56-guardian-reardon]] and he "
        "kept playing, taking exhibitions round the holiday camps. In 2003 Ronnie O’Sullivan’s father asked him to guide his "
        "son, and the following year O’Sullivan was world champion again.[[cite:f14a-tnt-reardon]]",
        "The call had come four months before the championship, and Ray gave the younger man advice on the mind as well as on the table; O’Sullivan went on to win his second world title.[[cite:g56-bbc-reardon-2004]] Years later, in 2022, it was O’Sullivan, at forty-six, who at last took from Ray the record of the oldest world champion at the Crucible, which Ray had held since winning his sixth title at forty-five in 1978.[[cite:g56-bbc-osullivan-2022]]",
        "Wales did not forget its champion either. When the Welsh Open snooker trophy was named after him in 2016, Ray, then eighty-three, called it a real honour.[[cite:g56-bbc-reardon-trophy]]",
        "He never lost his touch. When the writer Dave Hendon met him in 2023 at Churston Golf Club in Devon, where Ray was "
        "president, he was sharp at ninety, and a few weeks later he made a century break. Hendon called him an icon and "
        "‘a working class hero’, the last of the great titans of the game in the early 1970s, after John Spencer and Alex Higgins.[[cite:f14a-tnt-reardon]] "
        "The boy from Tredegar who learnt on his uncle’s little table ended his days as one of the giants of the game, and "
        "the Welsh Open trophy carries his name.",
    ],
    cy=[
        "## Bachgen wrth y bwrdd",
        "Dechreuodd ffordd Ray i’r Crucible yn nheulu snwcer Tredegar. Chwaraeodd gyntaf yn chwech oed, ar fwrdd bach a "
        "brynodd ei ewythr Dan. Yn bymtheg oed enillodd gystadleuaeth handicap clwb lleol a chyrraedd rownd derfynol "
        "Pencampwriaeth Iau Prydain. Yn ddeunaw oed collodd gêm arddangos i A. J. Ford, pencampwr amatur Cymru ar y pryd, a "
        "gwnaeth y golled iddo benderfynu gwella’i ddull.[[cite:f14a-tnt-reardon]]",
        "Blynyddoedd main oedd y rheini i’r gêm ei hun. Ni chynhaliwyd Pencampwriaeth y Byd o gwbl o 1957 hyd 1964, y "
        "blynyddoedd pan aeth Ray o’r pwll i’r heddlu.[[cite:f14a-tnt-reardon]]",
        "## Oes newydd",
        "Pan ddaeth y gêm broffesiynol yn ôl, helpodd Ray i’w hail-lunio. Yn 1966 collodd rownd derfynol amatur Lloegr i John "
        "Spencer, a throdd y ddau’n broffesiynol yr un pryd; gyda’i gilydd helpasant i agor oes newydd i snwcer. Pwysodd Ray am "
        "drefn well, am neuaddau, byrddau, goleuo a dyfarnwyr teilwng. Deallai ochr dactegol y gêm hefyd fel ychydig iawn, ac yn y blynyddoedd wedyn dyna’n union a werthfawrogai tad Ronnie O’Sullivan ynddo.[[cite:f14a-tnt-reardon]]",
        "Mae ei record yn siarad drosti’i hun. Heblaw ei chwe theitl byd enillodd y Meistri yn 1976 ac un ar hugain o deitlau "
        "proffesiynol eraill. Ef oedd y cyntaf o ddim ond deuddeg chwaraewr i gyrraedd rhif un y byd, ac yn 1982 "
        "roedd yn rownd derfynol y byd unwaith eto, gan golli o 18–15 i Alex Higgins.[[cite:f14a-tnt-reardon]] "
        "Enillodd Pot Black eilwaith yn 1979, ddeng mlynedd wedi’r tro cyntaf.[[cite:g56-guardian-reardon]]",
        "## Dracula a’r camerâu",
        "Daeth ei chwe theitl wrth i snwcer droi’n gamp deledu yn y 1970au.[[cite:g56-guardian-reardon]] Enillodd "
        "ei big gweddw du y llysenw ‘Dracula’ iddo, a chwaraeai i’r camerâu. Ymddangosodd ar Parkinson ac ar raglenni adloniant "
        "ysgafn, a daeth yn enw cyfarwydd ymhell y tu hwnt i’r neuaddau snwcer.[[cite:f14a-tnt-reardon]] Cofiodd y BBC y "
        "llysenw wrth ei farw, ochr yn ochr â’r chwe theitl a’i gwnaeth yn enwog.[[cite:g56-bbc-reardon-obit]]",
        "## Yr olaf o’r cewri",
        "Wedi iddo ymddeol o gystadlu yn 1991, yn bum deg wyth oed,[[cite:g56-bbc-reardon-obit]] aeth i fyw i Brixham yn Nyfnaint,[[cite:g56-guardian-reardon]] a daliodd i "
        "chwarae, gan fynd â’i gemau arddangos o amgylch y gwersylloedd gwyliau. Yn 2003 gofynnodd tad Ronnie O’Sullivan iddo "
        "arwain ei fab, a’r flwyddyn ganlynol roedd O’Sullivan yn bencampwr y byd eto.[[cite:f14a-tnt-reardon]]",
        "Daethai’r alwad bedwar mis cyn y bencampwriaeth, a rhoddodd Ray gyngor i’r dyn iau ar y meddwl yn ogystal ag ar y bwrdd; aeth O’Sullivan ymlaen i ennill ei ail deitl byd.[[cite:g56-bbc-reardon-2004]] Flynyddoedd wedyn, yn 2022, O’Sullivan, yn bedwar deg chwech oed, a gipiodd o’r diwedd oddi ar Ray y record am bencampwr hynaf y byd yn y Crucible, a fu gan Ray ers ennill ei chweched teitl yn bedwar deg pump oed yn 1978.[[cite:g56-bbc-osullivan-2022]]",
        "Nid anghofiodd Cymru ei phencampwr chwaith. Pan enwyd tlws snwcer Agored Cymru ar ei ôl yn 2016, dywedodd Ray, yn wyth deg tri oed ar y pryd, ei bod yn anrhydedd go iawn.[[cite:g56-bbc-reardon-trophy]]",
        "Ni chollodd ei ddawn erioed. Pan gyfarfu’r awdur Dave Hendon ag ef yn 2023 yng Nghlwb Golff Churston yn Nyfnaint, "
        "lle’r oedd Ray yn llywydd, roedd yn finiog yn naw deg oed, ac ymhen ychydig wythnosau gwnaeth rediad o gant. Galwodd "
        "Hendon ef yn eicon ac yn arwr y dosbarth gweithiol, yr olaf o gewri mawr y gêm ar ddechrau’r 1970au, wedi John Spencer ac Alex "
        "Higgins.[[cite:f14a-tnt-reardon]] Gorffennodd y bachgen o Dredegar a ddysgodd ar fwrdd bach ei ewythr ei ddyddiau’n "
        "un o gewri’r gêm, ac mae tlws Agored Cymru yn dwyn ei enw.",
    ],
)

# ---------- Mordeyrn ----------
ADD["person:mordeyrn"] = dict(
    en=[
        "## Edern and Edeyrnion",
        "The cywydd makes Mordeyrn a son of Edern ap Cunedda, and that name ties him to one of the oldest stories of Wales. "
        "A manuscript of the tenth century lists the sons of Cunedda, among them Ceretic, Dunaut, Enniaun Girt and Etern, "
        "Edern, and says that their bounds ran from the Dee to the Teifi and that they held very many regions in western "
        "Britain. Lloyd traced their names in the lands they were held to have ruled: Rhufoniog, Dunoding, Ceredigion, "
        "Dogfeiling, Meirionnydd, and Edeyrnion.[[cite:f14a-lloyd1-cunedda]]",
        "Edeyrnion, the plain where the Dee valley broadens out above Corwen, took its name from Edern. No record is kept of "
        "any dynasty descended from him, and Lloyd thought the district came early under the rulers of Powys. Its chief "
        "church was Corwen, where an ancient cross stands of the same kind as the Pillar of Eliseg.[[cite:f14a-lloyd1-powys]]",
        "## The Island of the Saints",
        "The cywydd’s great scene is the crossing to Bardsey, and the island’s fame was real long before the poet wrote. In "
        "the twelfth century the poet Llywelyn Fardd told of its founding in the sixth century by Cadfan and Lleuddad. Beuno, "
        "Dyfrig and Padarn are said to lie there, and Gerald of Wales heard that Deiniol of Bangor did too. In the 1180s Gerald "
        "gave an early account of the belief that a vast number of holy men were buried on the island, twenty thousand in "
        "later tellings. Early in the thirteenth century, under pressure from Llywelyn ap Iorwerth, its church became a house of Augustinian canons, and it was taken by the crown in 1537.[[cite:g70-heneb-bardsey]]",
        "In the Middle Ages three pilgrimages to Bardsey were held as good as one to Rome.[[cite:g74-dp-pilgrims]] When the "
        "poet set Mordeyrn among the twenty thousand saints and sent him riding over the sea to them, he was placing the saint "
        "of Nantglyn in the holiest company Wales knew.[[cite:sp-mordeyrn-lbs]]",
        "## Nantglyn in 1849",
        "The vale the saint came home to was still a quiet upland parish when Samuel Lewis described it. Nantglyn had 391 "
        "people and lay four miles south-west of Denbigh, on a branch of the Clwyd near the centre of the county. The parish "
        "was almost seven miles long and four and a half broad, and of its 5,600 acres, 3,460 were common or waste, with "
        "high hills closing the views to the south and west.[[cite:f14a-lewis-nantglyn]]",
        "Its fairs were held on 6 May and 27 October. The church was dedicated to St James, the saint who shares Mordeyrn’s "
        "day, and the Calvinistic Methodists and the Baptists each had a chapel with its own Sunday school. Small gifts of money and the rents of parish houses were shared among its poor at Christmas.[[cite:f14a-lewis-nantglyn,sp-mordeyrn-lbs]]",
        "## A Son of the Parish",
        "Nantglyn gave the world one famous traveller. David Samwell, son of the vicar of Nantglyn, sailed with Captain James "
        "Cook as surgeon’s mate on the Resolution and came home as surgeon of the Discovery.[[cite:g61-dwb-samwell]] He saw "
        "Cook’s death, and wrote an account of it.[[cite:f14a-lewis-nantglyn]] He was an early member of the Gwyneddigion "
        "in London, its secretary in 1788 and its president in 1797, and he supported the society’s eisteddfodau in "
        "Wales, and he was a passionate champion of Twm o’r Nant, whom he idolised.[[cite:g61-dwb-samwell]] So the parish whose saint rode over the sea to Bardsey sent its vicar’s son across "
        "every ocean of the world, and its church, dedicated to St James, still marks the day it once kept as Mordeyrn’s feast.",
    ],
    cy=[
        "## Edern ac Edeirnion",
        "Mae’r cywydd yn gwneud Mordeyrn yn fab i Edern ap Cunedda, ac mae’r enw hwnnw’n ei gysylltu ag un o hanesion hynaf "
        "Cymru. Mae llawysgrif o’r ddegfed ganrif yn rhestru meibion Cunedda, yn eu plith Ceretic, Dunaut, Enniaun Girt ac "
        "Etern, sef Edern, ac yn dweud bod eu terfynau’n ymestyn o Ddyfrdwy i Deifi ac iddynt ddal llawer iawn o diroedd yng "
        "ngorllewin Prydain. Olrheiniodd Lloyd eu henwau yn y tiroedd y credid iddynt eu rheoli: Rhufoniog, Dunoding, "
        "Ceredigion, Dogfeiling, Meirionnydd, ac Edeirnion.[[cite:f14a-lloyd1-cunedda]]",
        "Cafodd Edeirnion, y gwastadedd lle mae dyffryn Dyfrdwy’n lledu uwchben Corwen, ei henw oddi wrth Edern. Ni chedwir "
        "cofnod o unrhyw linach a ddisgynnodd ohono, a thybiai Lloyd i’r fro ddod yn gynnar dan reolwyr Powys. Ei phrif eglwys "
        "oedd Corwen, lle saif croes hynafol o’r un math â Philer Eliseg.[[cite:f14a-lloyd1-powys]]",
        "## Ynys y saint",
        "Golygfa fawr y cywydd yw’r daith i Enlli, ac roedd bri’r ynys yn real ymhell cyn i’r bardd ganu. Yn y ddeuddegfed "
        "ganrif adroddodd y bardd Llywelyn Fardd am ei sefydlu yn y chweched ganrif gan Gadfan a Lleuddad. Dywedir bod Beuno, "
        "Dyfrig a Phadarn yn gorwedd yno, a chlywodd Gerallt Gymro fod Deiniol o Fangor yno hefyd. Yn y 1180au rhoddodd Gerallt "
        "hanes cynnar o’r gred fod nifer fawr iawn o wŷr sanctaidd wedi’u claddu ar yr ynys, ugain mil yn ôl adroddiadau "
        "diweddarach. Yn gynnar yn y drydedd ganrif ar ddeg, dan bwysau gan Lywelyn ab Iorwerth, daeth ei heglwys yn dŷ o ganoniaid Awstinaidd, ac fe’i cymerwyd gan y Goron yn 1537.[[cite:g70-heneb-bardsey]]",
        "Yn yr Oesoedd Canol cyfrifid tair pererindod i Enlli gystal ag un i Rufain.[[cite:g74-dp-pilgrims]] Pan osododd y "
        "bardd Fordeyrn ymhlith yr ugain mil o saint a’i anfon i farchogaeth dros y môr atynt, roedd yn gosod sant Nantglyn yn "
        "y cwmni sancteiddiaf a wyddai Cymru.[[cite:sp-mordeyrn-lbs]]",
        "## Nantglyn yn 1849",
        "Plwyf ucheldir tawel oedd y dyffryn y daeth y sant adref iddo pan ddisgrifiodd Samuel Lewis ef. Roedd gan Nantglyn 391 "
        "o bobl, a gorweddai bedair milltir i’r de-orllewin o Ddinbych, ar un o ganghennau afon Clwyd ger canol y sir. Roedd "
        "y plwyf bron saith milltir o hyd a phedair a hanner o led, ac o’i 5,600 erw, roedd 3,460 yn gomin neu’n dir diffaith, "
        "a bryniau uchel yn cau’r golygfeydd i’r de a’r gorllewin.[[cite:f14a-lewis-nantglyn]]",
        "Cynhelid ei ffeiriau ar 6 Mai a 27 Hydref. Cysegrwyd yr eglwys i Sant Iago, y sant sy’n rhannu dydd Mordeyrn, ac "
        "roedd gan y Methodistiaid Calfinaidd a’r Bedyddwyr gapel yr un a’i ysgol Sul ei hun. Rhennid rhoddion bach o arian a rhenti tai’r plwyf ymhlith ei dlodion adeg y Nadolig.[[cite:f14a-lewis-nantglyn,sp-mordeyrn-lbs]]",
        "## Mab y plwyf",
        "Rhoddodd Nantglyn un teithiwr enwog i’r byd. Hwyliodd David Samwell, mab ficer Nantglyn, gyda’r Capten James Cook yn "
        "ddirprwy lawfeddyg ar y Resolution a dod adref yn llawfeddyg y Discovery.[[cite:g61-dwb-samwell]] Gwelodd farwolaeth "
        "Cook, ac ysgrifennodd hanes amdani.[[cite:f14a-lewis-nantglyn]] Roedd yn un o aelodau cynnar y Gwyneddigion yn "
        "Llundain, yn ysgrifennydd yn 1788 ac yn llywydd yn 1797, a chefnogodd eisteddfodau’r gymdeithas yng Nghymru, ac roedd yn hyrwyddwr brwd i Twm o’r Nant, a edmygai’n fawr.[[cite:g61-dwb-samwell]] "
        "Felly anfonodd y plwyf y marchogodd ei sant dros y môr i Enlli fab ei ficer ar draws holl gefnforoedd y byd, ac mae ei heglwys, a gysegrwyd i Sant Iago, yn dal i nodi’r dydd a gadwai unwaith yn ŵyl "
        "Mordeyrn.",
    ],
)

# ---------- Emrys ap Iwan ----------
ADD["person:emrys-ap-iwan"] = dict(
    en=[
        "## Cymraeg in Every School",
        "Emrys ap Iwan’s fight for Cymraeg went further than the chapels. Twenty-one years after his death, the government’s own "
        "inquiry gave him the credit for starting it. The departmental committee whose report, Welsh in Education and Life, "
        "came out in 1927 wrote that the ‘first definite pronouncement’ of concern about the neglect of Cymraeg came from Emrys "
        "ap Iwan. He had opposed the setting up of English causes in Welsh towns, and he had called for Cymraeg to be taught "
        "in all the schools of Wales.[[cite:k8-1927-report]]",
        "That was a bold demand in its day. The same report goes on to tell of the founding of the Society for Utilising "
        "the Welsh Language in Education, and of D. Isaac Davies’s Tair Miliwn o Gymry Dwyieithog, three million "
        "bilingual Cymry.[[cite:k8-1927-report]]",
        "## Beside Michael D. Jones",
        "Emrys did not stand alone. Michael D. Jones of Bala, whom some call the father of modern Welsh nationalism, argued "
        "that the law, government and economy of the English majority were wearing away Wales and its language, and that "
        "the language lay at the heart of Welsh identity and faith. Others followed him, Emrys ap Iwan among them, and by "
        "1886 Cymru Fydd had been formed, with the support of J. E. Lloyd, O. M. Edwards, T. E. Ellis and Lloyd George.[[cite:ov-mdj-gwleid]]",
        "The historians of Plaid Cymru name the three together: Michael D. Jones, Emrys ap Iwan and later Tom Ellis, who "
        "raised the flag of political freedom beside the fight for the language, and R. Tudur Jones called Michael D. Jones the father of modern political nationalism in Wales.[[cite:ov-mdj-plaidhist]] Simon Brooks, "
        "asking why nineteenth-century Wales did not rise as other small nations of Europe did, found in Michael D. Jones, "
        "Lady Llanover and Emrys ap Iwan the defenders of the integrity and promise of Welsh nationhood.[[cite:g41-iwa-brooks]]",
        "## The Sleeping Bard",
        "Emrys loved the best of the old Welsh prose and wanted others to read it. In 1898 he brought out an edition of Y "
        "Bardd Cwsc,[[cite:pi-emrys-dwb]] Ellis Wynne’s Gweledigaethau y Bardd Cwsc, the Visions of the Sleeping Bard.[[cite:pm-tgj-dwb]] "
        "It is a book of visions in which the narrator, asleep on a Welsh mountain, is taken to a city whose streets are "
        "named for pride, pleasure and profit. Jerry Hunter calls it ‘thoroughly Welsh in nature as well as language’, a book "
        "about sin that is a joy to read.[[cite:g4b-hunter]]",
        "The simplicity and purity of the classical Welsh prose that Ellis Wynne wrote were what Emrys strove to restore. He also translated "
        "Renan’s book on Job, and the manuscript of that translation is kept in the National Library of Wales.[[cite:pi-emrys-dwb]]",
        "## T. Gwynn Jones Carries the Torch",
        "The man who did most to make Emrys known was a younger writer of the north. Thomas Gwynn Jones, born "
        "at Betws yn Rhos in 1871, joined Y Faner under Thomas Gee in 1891, the paper to which Emrys sent so many of his "
        "letters. He was influenced by Emrys ap Iwan, and in 1912 he wrote his life.[[cite:pm-tgj-dwb]]",
        "T. Gwynn Jones went on to win the chair at the Bangor National Eisteddfod of 1902 with ‘Ymadawiad Arthur’, and to "
        "hold the Gregynog Chair of Welsh literature at Aberystwyth from 1919 to 1937.[[cite:pm-tgj-dwb]] Through his book, "
        "and through the generations he taught, the minister of Rhewl reached far beyond his own small flock, and his call to "
        "the Cymry to stand tall in their own language was heard all over Wales.",
    ],
    cy=[
        "## Cymraeg ym mhob ysgol",
        "Aeth brwydr Emrys ap Iwan dros y Gymraeg ymhellach na’r capeli. Un flynedd ar hugain wedi ei farw, rhoddodd ymchwiliad y "
        "llywodraeth ei hun y clod iddo am ei chychwyn. Ysgrifennodd y pwyllgor adrannol y daeth ei adroddiad, Welsh in "
        "Education and Life, allan yn 1927, mai gan Emrys ap Iwan y daeth y datganiad pendant cyntaf o bryder am esgeuluso’r "
        "Gymraeg. Roedd wedi gwrthwynebu sefydlu achosion Saesneg mewn trefi Cymraeg, ac wedi galw am ddysgu’r Gymraeg yn holl "
        "ysgolion Cymru.[[cite:k8-1927-report]]",
        "Roedd hwnnw’n alw beiddgar yn ei ddydd. Mae’r un adroddiad yn mynd ymlaen i adrodd hanes sefydlu’r Gymdeithas er "
        "Defnyddio’r Iaith Gymraeg mewn Addysg, a Tair Miliwn o Gymry Dwyieithog gan D. Isaac Davies.[[cite:k8-1927-report]]",
        "## Ochr yn ochr â Michael D. Jones",
        "Nid safai Emrys ar ei ben ei hun. Dadleuai Michael D. Jones o’r Bala, a elwir gan rai yn dad cenedlaetholdeb Cymreig "
        "modern, fod cyfraith, llywodraeth ac economi’r mwyafrif Seisnig yn erydu Cymru a’i hiaith, a bod yr iaith wrth galon "
        "hunaniaeth a ffydd y Cymry. Dilynodd eraill ef, Emrys ap Iwan yn eu plith, ac erbyn 1886 roedd Cymru Fydd wedi’i "
        "ffurfio, gyda chefnogaeth J. E. Lloyd, O. M. Edwards, T. E. Ellis a Lloyd George.[[cite:ov-mdj-gwleid]]",
        "Mae haneswyr Plaid Cymru yn enwi’r tri gyda’i gilydd: Michael D. Jones, Emrys ap Iwan ac yn ddiweddarach Tom Ellis, a "
        "gododd faner rhyddid gwleidyddol ochr yn ochr â’r frwydr dros yr iaith, a galwodd R. Tudur Jones Michael D. Jones yn dad cenedlaetholdeb gwleidyddol modern yng Nghymru.[[cite:ov-mdj-plaidhist]] Wrth holi pam na "
        "chododd Cymru’r bedwaredd ganrif ar bymtheg fel y gwnaeth cenhedloedd bychain eraill Ewrop, cafodd Simon Brooks ym "
        "Michael D. Jones, Arglwyddes Llanofer ac Emrys ap Iwan amddiffynwyr cyfanrwydd ac addewid cenedligrwydd Cymru.[[cite:g41-iwa-brooks]]",
        "## Y Bardd Cwsg",
        "Carai Emrys orau’r hen ryddiaith Gymraeg a mynnai i eraill ei darllen. Yn 1898 cyhoeddodd argraffiad o’r Bardd "
        "Cwsc,[[cite:pi-emrys-dwb]] sef Gweledigaethau y Bardd Cwsc gan Ellis Wynne.[[cite:pm-tgj-dwb]] Llyfr o weledigaethau "
        "yw, lle caiff yr adroddwr, yn cysgu ar fynydd yng Nghymru, ei gludo i ddinas a’i strydoedd wedi’u henwi ar ôl "
        "balchder, pleser ac elw. Dywed Jerry Hunter ei fod yn drwyadl Gymreig o ran ei natur yn ogystal â’i iaith, llyfr am "
        "bechod sy’n bleser i’w ddarllen.[[cite:g4b-hunter]]",
        "Symlrwydd a phurdeb y rhyddiaith Gymraeg glasurol a ysgrifennodd Ellis Wynne oedd yr hyn y ceisiodd Emrys ei adfer. Cyfieithodd "
        "hefyd lyfr Renan ar Job, a chedwir llawysgrif y cyfieithiad hwnnw yn Llyfrgell Genedlaethol Cymru.[[cite:pi-emrys-dwb]]",
        "## T. Gwynn Jones yn cario’r ffagl",
        "Y gŵr a wnaeth fwyaf i wneud Emrys yn hysbys oedd llenor iau o’r gogledd. Ymunodd Thomas Gwynn Jones, "
        "a aned ym Metws yn Rhos yn 1871, â’r Faner dan Thomas Gee yn 1891, y papur yr anfonodd Emrys gynifer o’i lythyrau "
        "ato. Dylanwadwyd arno gan Emrys ap Iwan, ac yn 1912 ysgrifennodd gofiant iddo.[[cite:pm-tgj-dwb]]",
        "Aeth T. Gwynn Jones ymlaen i ennill y gadair yn Eisteddfod Genedlaethol Bangor 1902 ag ‘Ymadawiad Arthur’, ac i ddal "
        "Cadair Gregynog mewn llenyddiaeth Gymraeg yn Aberystwyth o 1919 hyd 1937.[[cite:pm-tgj-dwb]] Drwy ei lyfr, a thrwy’r "
        "cenedlaethau a ddysgodd, cyrhaeddodd gweinidog y Rhewl ymhell y tu hwnt i’w braidd bach ei hun, a chlywyd ei alwad ar "
        "y Cymry i sefyll yn dalog yn eu hiaith eu hunain ledled Cymru.",
    ],
)

# ---------- Trail: the language ----------
ADD["trail:language"] = dict(
    en=[
        "## The Act That Shut Out a Language",
        "The fight this trail follows began with a law. The Act of 1535 that joined Wales to England gave its reason in its "
        "opening words: the laws and customs of Wales differed from those of England, and its people ‘use a Speech nothing "
        "like’ the mother tongue of the realm, and so, the Act said, discord had grown between the king’s subjects.[[cite:g26-act1535-text]]",
        "From the Acts of Union onwards, English and only English was used in the law courts of Wales, though most people in "
        "Wales in the sixteenth and seventeenth centuries spoke Cymraeg and very few understood English.[[cite:g16-bbc-act1967]] "
        "It took more than four hundred years to undo: that part of the old law was repealed only on 21 December 1993, by the "
        "Welsh Language Act of that year.[[cite:wn-act1536]]",
        "## A Bible for the Cymry",
        "Within two generations of that Act, the language had its greatest book. William Morgan, born at Tŷ Mawr, Wybrnant, "
        "finished his translation of the whole Bible while vicar of Llanrhaeadr-ym-Mochnant. Thanks to the hospitality of "
        "Gabriel Goodman he oversaw the printing in London, begun towards the end of 1587, and the Bible came out between "
        "September and 20 November 1588. In his dedication to the queen he set out the pressing need for it.[[cite:wm-dwb-print]]",
        "He joined the vigour and purity of the medieval classics to a new flexibility and range, and his work marks the "
        "real beginning of the literature of modern Wales. He became bishop of Llandaff in 1595 and of St Asaph in 1601.[[cite:wm-dwb-print,lt-dwb-morgan]] It was the Bible from which Griffith Jones’s "
        "schools would teach a nation to read.",
        "## The Blue Books and the Not",
        "The worst blow came in 1847. The three commissioners, Lingen, Symons and Johnson, who wrote the government’s report on education in Wales were "
        "Anglicans who spoke no Cymraeg, and the fury their report caused named it Brad y Llyfrau Gleision, the Treachery of "
        "the Blue Books. Kenneth O. Morgan called it ‘the Glencoe and the Amritsar of Welsh history’.[[cite:wn-nlw-bluebooks]]",
        "In the schools that followed, the Welsh Not did its work. A Not of 1852 from Pontgarreg School at Llangrannog is "
        "kept in the national collection: a child caught speaking Cymraeg had to wear it round the neck, and the one "
        "wearing it at the end of the day was punished.[[cite:g33-mw-welshnot]] Martin Johnes, in the first full study of "
        "the Not, found that shutting out Cymraeg hindered children even in learning English, the very opposite of its "
        "aim.[[cite:g42-uwp-johnes]]",
        "## The Laws Won Back",
        "The courts were the first ground recovered. After campaigning by members of Plaid Cymru and the Welsh Language "
        "Society, the Welsh Language Act of 27 July 1967 allowed Cymraeg in legal proceedings in Wales, and ended the rule of "
        "1746 that ‘England’ in an Act of Parliament included Wales.[[cite:g17-bbc-blog-1967]] Its first section said plainly "
        "that in any legal proceeding in Wales the language ‘may be spoken by any party, witness or other person who "
        "desires to use it’.[[cite:g16-leg-act1967-enacted]]",
        "The Act of 1993 went further. It set up the Welsh Language Board and made public bodies prepare schemes so that, in "
        "public business and the courts in Wales, ‘the English and Welsh languages should be treated on a basis of "
        "equality’.[[cite:g36-leg-act1993-text]] Eighteen years later came the Measure of 2011 and official status, the last stop "
        "on this trail, more than four and a half centuries after the Act that had tried to shut the language out.",
    ],
    cy=[
        "## Y Ddeddf a gaeodd iaith allan",
        "Dechreuodd y frwydr y mae’r llwybr hwn yn ei dilyn â chyfraith. Rhoddodd Deddf 1535 a unodd Gymru â Lloegr ei rheswm "
        "yn ei geiriau agoriadol: roedd cyfreithiau ac arferion Cymru’n wahanol i rai Lloegr, a’i phobl ‘use a Speech nothing "
        "like’ mamiaith y deyrnas, ac felly, meddai’r Ddeddf, roedd anghydfod wedi tyfu rhwng deiliaid y brenin.[[cite:g26-act1535-text]]",
        "O’r Deddfau Uno ymlaen, Saesneg a dim ond Saesneg a ddefnyddid yn llysoedd barn Cymru, er bod y rhan fwyaf o bobl "
        "Cymru yn yr unfed a’r ail ganrif ar bymtheg yn siarad Cymraeg a phrin neb yn deall Saesneg.[[cite:g16-bbc-act1967]] "
        "Cymerodd fwy na phedwar can mlynedd i’w ddadwneud: dim ond ar 21 Rhagfyr 1993 y diddymwyd y rhan honno o’r hen "
        "gyfraith, gan Ddeddf yr Iaith Gymraeg y flwyddyn honno.[[cite:wn-act1536]]",
        "## Beibl i’r Cymry",
        "O fewn dwy genhedlaeth i’r Ddeddf honno, cafodd yr iaith ei llyfr mwyaf. Gorffennodd William Morgan, a aned yn Nhŷ "
        "Mawr, Wybrnant, ei gyfieithiad o’r Beibl cyfan tra oedd yn ficer Llanrhaeadr-ym-Mochnant. Diolch i letygarwch Gabriel "
        "Goodman goruchwyliodd yr argraffu yn Llundain, a ddechreuodd tua diwedd 1587, a daeth y Beibl allan rhwng mis Medi "
        "ac 20 Tachwedd 1588. Yn ei gyflwyniad i’r frenhines dadleuodd yr angen dybryd amdano.[[cite:wm-dwb-print]]",
        "Unodd egni a phurdeb y clasuron canoloesol â hyblygrwydd ac ystod newydd, ac mae ei waith yn nodi gwir ddechrau "
        "llenyddiaeth y Gymru fodern. Daeth yn esgob Llandaf yn 1595 ac yn esgob Llanelwy yn 1601.[[cite:wm-dwb-print,lt-dwb-morgan]] Hwn oedd y Beibl y byddai ysgolion Griffith Jones yn dysgu cenedl "
        "i ddarllen ohono.",
        "## Y Llyfrau Gleision a’r Not",
        "Daeth yr ergyd waethaf yn 1847. Anglicaniaid na siaradent Gymraeg oedd y tri chomisiynydd, Lingen, Symons a Johnson, a ysgrifennodd adroddiad y "
        "llywodraeth ar addysg yng Nghymru, a rhoddodd y dicter a achosodd eu hadroddiad yr enw Brad y Llyfrau Gleision arno. "
        "Galwodd Kenneth O. Morgan ef yn ‘the Glencoe and the Amritsar of Welsh history’.[[cite:wn-nlw-bluebooks]]",
        "Yn yr ysgolion a ddilynodd, gwnaeth y Welsh Not ei waith. Cedwir Not o 1852 o Ysgol Pontgarreg, Llangrannog, yn y "
        "casgliad cenedlaethol: rhaid i blentyn a ddelid yn siarad Cymraeg ei wisgo am ei wddf, a chosbid yr un a’i gwisgai ar "
        "ddiwedd y dydd.[[cite:g33-mw-welshnot]] Yn yr astudiaeth lawn gyntaf o’r Not, cafodd Martin Johnes fod cau’r Gymraeg "
        "allan yn rhwystro plant hyd yn oed rhag dysgu Saesneg, yr union gwrthwyneb i’w nod.[[cite:g42-uwp-johnes]]",
        "## Y cyfreithiau a enillwyd yn ôl",
        "Y llysoedd oedd y tir cyntaf a adferwyd. Wedi ymgyrchu gan aelodau Plaid Cymru a Chymdeithas yr Iaith, caniataodd "
        "Deddf yr Iaith Gymraeg 27 Gorffennaf 1967 y Gymraeg mewn achosion cyfreithiol yng Nghymru, a rhoddodd ben ar reol "
        "1746 fod ‘England’ mewn Deddf Seneddol yn cynnwys Cymru.[[cite:g17-bbc-blog-1967]] Dywedai ei hadran gyntaf yn blaen y "
        "câi’r iaith ei siarad mewn unrhyw achos cyfreithiol yng Nghymru gan unrhyw barti, tyst neu berson arall a ddymunai ei "
        "defnyddio.[[cite:g16-leg-act1967-enacted]]",
        "Aeth Deddf 1993 ymhellach. Sefydlodd Fwrdd yr Iaith Gymraeg a gorfodi cyrff cyhoeddus i baratoi cynlluniau fel y "
        "byddai’r Gymraeg a’r Saesneg, mewn busnes cyhoeddus ac yn y llysoedd yng Nghymru, yn cael eu trin ar sail "
        "cydraddoldeb.[[cite:g36-leg-act1993-text]] Ddeunaw mlynedd wedyn daeth Mesur 2011 a statws swyddogol, arhosfan olaf y "
        "llwybr hwn, fwy na phedair canrif a hanner wedi’r Ddeddf a geisiodd gau’r iaith allan.",
    ],
)

# ---------- Trail: the poets ----------
ADD["trail:poets"] = dict(
    en=[
        "## The Poets of the Princes",
        "Between the old songs of Taliesin and Aneirin and the elegy of 1282 stand the Poets of the Princes, the court "
        "poets of the twelfth and thirteenth centuries. Gwalchmai ap Meilyr, son of Meilyr, chief poet of Gruffudd ap Cynan, "
        "sang to Owain Gwynedd and his brothers and sons, and to Madog ap Maredudd of Powys. One of his awdlau tells of the "
        "battle of Tal Moelfre in 1157, and his Gorhoffedd, a blend of nature, love and proud boast, is one of the "
        "masterpieces of Welsh poetry of its century.[[cite:g04-dwb-gwalchmai]]",
        "The greatest of them was Cynddelw Brydydd Mawr, the leading court poet of the twelfth century. He was chief poet to "
        "Madog ap Maredudd, then sang to Owain Gwynedd, whose elegy in 1170 is the height of his gifts. Until the end of the "
        "century he sang to the princes of Gwynedd, Powys and Deheubarth, the first known poet to take all Wales as his field, "
        "and his last dated poem praises the rise of Llywelyn ab Iorwerth up to the taking of Mold in January 1199.[[cite:g2a-dwb-cynddelw]]",
        "## Iolo Goch and the Cywydd",
        "When the princes had fallen, the poets found new patrons among the gentry and the Church, and a new measure, the "
        "cywydd. Iolo Goch, of a family from Lleweni near Denbigh, was one of the first to use it, and his great gift to Welsh "
        "poetry was to make the cywydd a measure for praise, carrying on the ways of the Poets of the Princes.[[cite:g1a-dwb-iolo-goch]]",
        "His patrons ranged from the bishop of St Asaph and the Penmynydd family in Môn to Owain Glyndŵr, to whom he made "
        "three cywyddau, one of them on his court at Sycharth. One of his most famous poems is his cywydd to the ploughman, "
        "and he sang elegies for his fellow poets Dafydd ap Gwilym and Llywelyn Goch ap Meurig Hen.[[cite:g1a-dwb-iolo-goch,g83-bywg-iolo]]",
        "## Dafydd and Ifor Hael",
        "Dafydd ap Gwilym, the trail’s poet of love and nature, came of one of the most influential families in South Wales, "
        "and later poets called him ‘nightingale of Dyfed’ and ‘bard of Teifi’s banks’. Thomas Parry judged that he far "
        "exceeded the poets of his day ‘not only in amount but also in inspiration’, and called him the ‘supreme master of "
        "the Welsh language’.[[cite:dg-dwb-parry]]",
        "His most famous patron was Ifor ap Llywelyn of Basaleg in Glamorgan, whom he named Ifor Hael, Ifor the Generous. In "
        "seven highly inventive poems Dafydd shows a very special friendship between them, and Ifor Hael became for later "
        "poets the model of the ideal patron.[[cite:g45-dwb-dafydd-ifor]]",
        "## The Shepherd of Yr Ysgwrn",
        "The same craft lived on into the twentieth century on a hill farm in Meirionnydd. Ellis Humphrey Evans was born on "
        "13 January 1887 at Yr Ysgwrn, Trawsfynydd, and was given the name Hedd Wyn at a concert by Llyn y Morynion. He won "
        "the first of his six chairs at Bala in 1907, and came second at the National Eisteddfod at Aberystwyth in 1916 with "
        "his awdl on Strata Florida.[[cite:g14-dwb-heddwyn]]",
        "Half of his awdl ‘Yr Arwr’ was written at Trawsfynydd; it was finished in camp at Litherland and posted from France. "
        "At Birkenhead on 6 September 1917 it was announced that he was dead, killed at Pilckem Ridge on 31 July.[[cite:g14-dwb-heddwyn]] "
        "The Archdruid said, ‘Yr wyl yn ei dagrau a’r Bardd yn ei fedd’, the festival in tears and the poet in his grave, and "
        "the chair, draped in black, was carried to Yr Ysgwrn.[[cite:g14-bbc-blackchair]] From Taliesin to Hedd Wyn, the poets "
        "of Wales have kept the same strict art alive for fourteen hundred years.",
    ],
    cy=[
        "## Beirdd y Tywysogion",
        "Rhwng hen ganu Taliesin ac Aneirin a marwnad 1282 saif Beirdd y Tywysogion, beirdd llys y ddeuddegfed a’r drydedd "
        "ganrif ar ddeg. Canodd Gwalchmai ap Meilyr, mab Meilyr, pencerdd Gruffudd ap Cynan, i Owain Gwynedd a’i frodyr a’i "
        "feibion, ac i Fadog ap Maredudd o Bowys. Mae un o’i awdlau’n adrodd hanes brwydr Tal Moelfre yn 1157, ac mae ei "
        "Orhoffedd, cymysgedd o natur, serch a bost balch, yn un o gampweithiau barddoniaeth Gymraeg ei ganrif.[[cite:g04-dwb-gwalchmai]]",
        "Y mwyaf ohonynt oedd Cynddelw Brydydd Mawr, prif fardd llys y ddeuddegfed ganrif. Bu’n bencerdd i Fadog ap Maredudd, "
        "yna canodd i Owain Gwynedd, a’i farwnad iddo yn 1170 yw uchafbwynt ei ddawn. Hyd ddiwedd y ganrif canodd i "
        "dywysogion Gwynedd, Powys a Deheubarth, y bardd cyntaf y gwyddys amdano i gymryd Cymru gyfan yn faes iddo, ac mae ei "
        "gerdd ddyddiedig olaf yn moli twf Llywelyn ab Iorwerth hyd at gipio’r Wyddgrug ym mis Ionawr 1199.[[cite:g2a-dwb-cynddelw]]",
        "## Iolo Goch a’r cywydd",
        "Wedi cwymp y tywysogion, cafodd y beirdd noddwyr newydd ymhlith yr uchelwyr a’r Eglwys, a mesur newydd, y cywydd. Roedd "
        "Iolo Goch, o deulu o Leweni ger Dinbych, ymhlith y cyntaf i’w ddefnyddio, a’i rodd fawr i farddoniaeth Gymraeg oedd "
        "gwneud y cywydd yn fesur mawl, gan gario ymlaen ffyrdd Beirdd y Tywysogion.[[cite:g1a-dwb-iolo-goch]]",
        "Amrywiai ei noddwyr o esgob Llanelwy a theulu Penmynydd ym Môn i Owain Glyndŵr, y canodd dri chywydd iddo, un ohonynt "
        "am ei lys yn Sycharth. Un o’i gerddi enwocaf yw ei gywydd i’r llafurwr, a chanodd farwnadau i’w gyd-feirdd Dafydd ap "
        "Gwilym a Llywelyn Goch ap Meurig Hen.[[cite:g1a-dwb-iolo-goch,g83-bywg-iolo]]",
        "## Dafydd ac Ifor Hael",
        "Deuai Dafydd ap Gwilym, bardd serch a natur y llwybr, o un o deuluoedd mwyaf dylanwadol De Cymru, a galwodd beirdd "
        "diweddarach ef yn ‘eos Dyfed’ ac yn ‘fardd glannau Teifi’. Barnai Thomas Parry iddo ragori ymhell ar feirdd ei ddydd, "
        "nid yn unig o ran swm ond hefyd o ran ysbrydoliaeth, a’i alw’n brif feistr yr iaith Gymraeg.[[cite:dg-dwb-parry]]",
        "Ei noddwr enwocaf oedd Ifor ap Llywelyn o Fasaleg ym Morgannwg, a alwodd yn Ifor Hael. Mewn saith cerdd ddyfeisgar "
        "iawn mae Dafydd yn dangos cyfeillgarwch arbennig iawn rhyngddynt, a daeth Ifor Hael yn batrwm o’r noddwr delfrydol i "
        "feirdd diweddarach.[[cite:g45-dwb-dafydd-ifor]]",
        "## Bugail yr Ysgwrn",
        "Parhaodd yr un grefft i’r ugeinfed ganrif ar fferm fynydd ym Meirionnydd. Ganed Ellis Humphrey Evans ar 13 Ionawr 1887 "
        "yn yr Ysgwrn, Trawsfynydd, a rhoddwyd yr enw Hedd Wyn iddo mewn cyngerdd ger Llyn y Morynion. Enillodd y gyntaf o’i "
        "chwe chadair yn y Bala yn 1907, a daeth yn ail yn yr Eisteddfod Genedlaethol yn Aberystwyth yn 1916 â’i awdl ar Ystrad "
        "Fflur.[[cite:g14-dwb-heddwyn]]",
        "Ysgrifennwyd hanner ei awdl ‘Yr Arwr’ yn Nhrawsfynydd; fe’i gorffennwyd yn y gwersyll yn Litherland a’i phostio o "
        "Ffrainc. Ym Mhenbedw ar 6 Medi 1917 cyhoeddwyd ei fod yn farw, wedi’i ladd ar Gefn Pilkem ar 31 Gorffennaf.[[cite:g14-dwb-heddwyn]] "
        "Dywedodd yr Archdderwydd, ‘Yr wyl yn ei dagrau a’r Bardd yn ei fedd’, a chludwyd y gadair, dan orchudd du, i’r "
        "Ysgwrn.[[cite:g14-bbc-blackchair]] O Daliesin i Hedd Wyn, mae beirdd Cymru wedi cadw’r un gelfyddyd gaeth yn fyw am "
        "bedair canrif ar ddeg.",
    ],
)
