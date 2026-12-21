"""Five-minute top-ups, batch b21a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LLOYD1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_LLOYD2 = "https://archive.org/details/historyofwalesfr02lloyuoft"
_LLOYD_BY = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, Longmans, Green and Co., 1911",
             "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, Longmans, Green and Co., 1911")
_L1 = ("Lloyd, History of Wales I", "Lloyd, History of Wales I")
_L2 = ("Lloyd, History of Wales II", "Lloyd, History of Wales II")
_WCD = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"
_WCD_S = ("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary")
_WCD_BY = ("P. C. Bartrum, A Welsh Classical Dictionary, National Library of Wales, 1993",
           "P. C. Bartrum, A Welsh Classical Dictionary, Llyfrgell Genedlaethol Cymru, 1993")
_MORRIS = "https://archive.org/details/welshwarsofedwar00morr"
_MORRIS_S = ("Morris, Welsh Wars of Edward I", "Morris, Welsh Wars of Edward I")
_MORRIS_BY = ("J. E. Morris, The Welsh Wars of Edward I, Clarendon Press, Oxford, 1901",
              "J. E. Morris, The Welsh Wars of Edward I, Clarendon Press, Rhydychen, 1901")
_LEWIS_S = ("Lewis, 1849", "Lewis, 1849")
_LEWIS_BY = ("Samuel Lewis, A Topographical Dictionary of Wales, London, 1849, British History Online",
             "Samuel Lewis, A Topographical Dictionary of Wales, Llundain, 1849, British History Online")
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_LBS_BY = ("S. Baring-Gould and J. Fisher, The Lives of the British Saints, Honourable Society of Cymmrodorion, 1907–1913",
           "S. Baring-Gould a J. Fisher, The Lives of the British Saints, Anrhydeddus Gymdeithas y Cymmrodorion, 1907–1913")
_LBS_S = ("Lives of the British Saints", "Lives of the British Saints")

# ---- Newcastle Emlyn
_c("f21a-lloyd1-emlyn", _L1, "A History of Wales, vol. I, chapter VIII, p. 266: the cantrefs of Dyfed", _LLOYD_BY,
   ("The seventh cantref of Dyfed was Emlyn, lying opposite Ceredigion on the south bank of the Teifi; the river Cuch "
    "divided it into the commotes of Uwch Cuch and Is Cuch, which fell into different counties, so that the Cuch forms "
    "the boundary between Pembrokeshire and Carmarthenshire; its most notable church was Cenarth on the Teifi, the church "
    "of St Llawddog, with a remarkable salmon-leap said to be the work of the holy man himself.",
    "Seithfed cantref Dyfed oedd Emlyn, gyferbyn â Cheredigion ar lan ddeheuol Teifi; rhannai afon Cuch ef yn gymydau "
    "Uwch Cuch ac Is Cuch, a syrthiodd i siroedd gwahanol, fel mai Cuch yw’r ffin rhwng Sir Benfro a Sir Gaerfyrddin; ei "
    "eglwys enwocaf oedd Cenarth ar Deifi, eglwys Sant Llawddog, gyda naid eogiaid ryfeddol y dywedid mai gwaith y gŵr "
    "sanctaidd ei hun ydoedd."), _LLOYD1)
_c("f21a-lloyd2-newcastle", _L2, "A History of Wales, vol. II, chapters XII and XX, notes on Emlyn and Castell Newydd", _LLOYD_BY,
   ("Emlyn was probably seized by Gerald of Pembroke, whose heirs held the lordship later in the twelfth century, and the "
    "rock of Cilgerran was where the lords of Emlyn set their keep; ‘Castelh Nowid’ makes its first appearance in the "
    "Welsh annals in 1257; it was built by Maredudd (‘Novum Castrum de Emlyn supra Cuth’) about 1240, and its name "
    "suggests the site was a new one, the ‘old’ castle of Emlyn being Cilgerran; Maredudd held the commote first of "
    "Gilbert Marshal and then of the Cantilupes.",
    "Mae’n debyg i Gerallt o Benfro gipio Emlyn, a’i etifeddion a ddaliai’r arglwyddiaeth yn ddiweddarach yn y ddeuddegfed "
    "ganrif, ac ar graig Cilgerran y gosododd arglwyddi Emlyn eu gorthwr; ymddengys ‘Castelh Nowid’ gyntaf yn yr annalau "
    "Cymreig yn 1257; fe’i codwyd gan Faredudd (‘Novum Castrum de Emlyn supra Cuth’) tua 1240, ac awgryma’r enw mai safle "
    "newydd ydoedd, gan mai Cilgerran oedd ‘hen’ gastell Emlyn; daliai Maredudd y cwmwd gan Gilbert Marshal yn gyntaf ac "
    "yna gan y Cantilupes."), _LLOYD2)
_c("f21a-morris-emlyn", _MORRIS_S, "The Welsh Wars of Edward I, chapter on Rhys’s rising, pp. 214–217: the siege of Emlyn", _MORRIS_BY,
   ("Early in November 1287 Rhys broke out again and seized the ‘new castle’ of Emlyn, which had formed part of the dower "
    "of Ada de Hastings on her marriage with him, and Roger Mortimer, who held it, was kept captive; the justiciar Robert "
    "Tibetot relieved Dinefwr and retook Emlyn by siege; on 1 January 1288 William de Braose’s men were already "
    "blockading the castle; the engine used at Dryslwyn was hauled to Cardigan by St Clears and Cilgerran with forty "
    "oxen and four wains, repaired, and drawn by sixty oxen into the camp before Emlyn by 10 January; 480 stones were "
    "gathered on the beach below Cardigan, taken by boat to Llechryd and carried on 120 packhorses to the camp; ten Welsh "
    "mechanics and twenty-four woodcutters made a bridge and hurdles for an assault; by 10 January there were sixteen "
    "heavy and thirty-eight light horse, twenty-one crossbows and 923 foot in pay, with the Cardigan volunteers; by "
    "20 January the castle fell, and since not one paid man was missing the surrender seems to have been peaceable.",
    "Yn gynnar ym mis Tachwedd 1287 torrodd Rhys allan eto a chipio ‘castell newydd’ Emlyn, a fu’n rhan o waddol Ada de "
    "Hastings pan briododd ag ef, a chadwyd Roger Mortimer, a’i daliai, yn garcharor; achubodd yr ustus Robert Tibetot "
    "Ddinefwr ac adennill Emlyn drwy warchae; ar 1 Ionawr 1288 roedd gwŷr William de Braose eisoes yn cau’r castell i "
    "mewn; tynnwyd yr injan a ddefnyddiwyd yn Nryslwyn i Aberteifi drwy Sanclêr a Chilgerran gan ddeugain o ychen a "
    "phedair men, ei thrwsio, a’i llusgo gan drigain o ychen i’r gwersyll o flaen Emlyn erbyn 10 Ionawr; casglwyd 480 o "
    "gerrig ar y traeth islaw Aberteifi, eu cludo mewn cwch i Lechryd a’u cario ar 120 o geffylau pwn i’r gwersyll; "
    "gwnaeth deg crefftwr Cymreig a phedwar ar hugain o gymynwyr bont a chlwydi ar gyfer ymosodiad; erbyn 10 Ionawr roedd "
    "un ar bymtheg o farchogion trwm a deunaw ar hugain o rai ysgafn, un ar hugain o fwasau croes a 923 o wŷr traed ar "
    "gyflog, gyda gwirfoddolwyr Aberteifi; erbyn 20 Ionawr syrthiodd y castell, a chan nad oedd yr un gŵr cyflog ar goll "
    "ymddengys mai ildio’n heddychlon a wnaed."), _MORRIS)
_c("f21a-morris-1295", _MORRIS_S, "The Welsh Wars of Edward I, chapter ‘The Last Rising: 1295’, p. 263", _MORRIS_BY,
   ("However closely the Welsh had pressed upon Llanbadarn in the spring, they melted away before the English army; on "
    "2 and 3 June 1295 Edward was at Cardigan, then at Emlyn, and another week took him across Carmarthenshire towards "
    "Brecknock.",
    "Pa mor agos bynnag y gwasgasai’r Cymry ar Lanbadarn yn y gwanwyn, ciliasant o flaen y fyddin Seisnig; ar 2 a 3 "
    "Mehefin 1295 roedd Edward yn Aberteifi, yna yn Emlyn, ac aeth wythnos arall ag ef ar draws Sir Gaerfyrddin tua "
    "Brycheiniog."), _MORRIS)

ADD["town:town-newcastle-emlyn"] = dict(
    en=[
        "## The Cantref of Emlyn",
        "The story of the town reaches back further than its castle or its press, to the old land of Emlyn itself. J. E. Lloyd counted Emlyn as the seventh cantref of Dyfed, lying opposite Ceredigion on the south bank of the Teifi. The little river Cuch divided it into two commotes, Uwch Cuch and Is Cuch, and in time the Cuch became the boundary between Pembrokeshire and Carmarthenshire.[[cite:f21a-lloyd1-emlyn]]",
        "The most notable church of Emlyn was Cenarth on the Teifi, the church of St Llawddog, where there was a remarkable salmon-leap that people said the holy man had made himself.[[cite:f21a-lloyd1-emlyn]]",
        "Lloyd found that the ‘new castle’ is first named in the Welsh annals as Castell Nowid. Maredudd built it about 1240, and a document of the time calls it the new castle of Emlyn above the Cuch. The name, Lloyd thought, shows that the site was a new one, for the ‘old’ castle of Emlyn was Cilgerran, on its rock above the gorge of the Teifi, where the first Norman lords of Emlyn had set their keep. Maredudd held the commote first of Gilbert Marshal and then of the Cantilupes.[[cite:f21a-lloyd2-newcastle]]",
        "## The Siege of 1288",
        "The castle Maredudd built was tested hardest in the time of his son. Early in November 1287 Rhys ap Maredudd broke out once more and seized the new castle of Emlyn, which had been part of the dower of his wife, Ada de Hastings, and he took its keeper, Roger Mortimer, prisoner.[[cite:f21a-morris-emlyn]]",
        "The king’s justiciar, Robert Tibetot, gathered a great force against him. By 1 January 1288 William de Braose’s men were already blockading the castle so that none could come out. The siege engine that had battered Dryslwyn was dragged by way of St Clears and Cilgerran to Cardigan by forty oxen and four wagons, repaired there, and hauled by sixty oxen into the camp before Emlyn by 10 January.[[cite:f21a-morris-emlyn]]",
        "Men gathered 480 stones on the beach below Cardigan, sent them by boat up the river to Llechryd, and carried them on 120 packhorses to the camp. Ten Welsh craftsmen and twenty-four woodcutters made a bridge and hurdles for an assault. By then 923 paid foot soldiers and fifty-four horsemen lay before the walls, with the men of Cardigan beside them. The castle fell by 20 January. J. E. Morris, who found all this in the pay rolls, thought the surrender was a peaceful one, since not one paid man was missing.[[cite:f21a-morris-emlyn]]",
        "## The King in Emlyn",
        "Seven years later Emlyn saw a king pass through. In the rising of 1295, after the Welsh had pressed hard on Llanbadarn in the spring, Edward I came south through Cardiganshire, and on 2 and 3 June he was at Cardigan, then at Emlyn, before he crossed Carmarthenshire towards Brecknock.[[cite:f21a-morris-1295]]",
        "So the little town on the clinging river carries a long story in one bend of the Teifi: the cantref of Dyfed, the new castle of Maredudd ap Rhys Gryg, the last stand of his son Rhys, and later the first lasting printing press in Wales.",
    ],
    cy=[
        "## Cantref Emlyn",
        "Mae stori’r dref yn mynd yn ôl ymhellach na’i chastell na’i gwasg, i hen wlad Emlyn ei hun. Cyfrifai J. E. Lloyd Emlyn yn seithfed cantref Dyfed, gyferbyn â Cheredigion ar lan ddeheuol Teifi. Rhannai afon fach Cuch hi’n ddau gwmwd, Uwch Cuch ac Is Cuch, ac ymhen amser daeth Cuch yn ffin rhwng Sir Benfro a Sir Gaerfyrddin.[[cite:f21a-lloyd1-emlyn]]",
        "Eglwys enwocaf Emlyn oedd Cenarth ar Deifi, eglwys Sant Llawddog, lle’r oedd naid eogiaid ryfeddol y dywedai pobl mai’r gŵr sanctaidd ei hun a’i gwnaeth.[[cite:f21a-lloyd1-emlyn]]",
        "Cafodd Lloyd mai fel Castell Nowid yr enwir y ‘castell newydd’ gyntaf yn yr annalau Cymreig. Maredudd a’i cododd tua 1240, a geilw dogfen o’r cyfnod ef yn gastell newydd Emlyn uwchben Cuch. Dengys yr enw, ym marn Lloyd, mai safle newydd ydoedd, oherwydd ‘hen’ gastell Emlyn oedd Cilgerran, ar ei graig uwchben ceunant Teifi, lle gosododd arglwyddi Normanaidd cyntaf Emlyn eu gorthwr. Daliai Maredudd y cwmwd gan Gilbert Marshal yn gyntaf ac yna gan y Cantilupes.[[cite:f21a-lloyd2-newcastle]]",
        "## Gwarchae 1288",
        "Yn amser ei fab y profwyd castell Maredudd galetaf. Yn gynnar ym mis Tachwedd 1287 torrodd Rhys ap Maredudd allan unwaith eto a chipio castell newydd Emlyn, a fu’n rhan o waddol ei wraig, Ada de Hastings, a chymerodd ei geidwad, Roger Mortimer, yn garcharor.[[cite:f21a-morris-emlyn]]",
        "Casglodd ustus y brenin, Robert Tibetot, lu mawr yn ei erbyn. Erbyn 1 Ionawr 1288 roedd gwŷr William de Braose eisoes yn cau’r castell i mewn fel na allai neb ddod allan. Llusgwyd yr injan warchae a fu’n pwnio Dryslwyn drwy Sanclêr a Chilgerran i Aberteifi gan ddeugain o ychen a phedair wagen, ei thrwsio yno, a’i thynnu gan drigain o ychen i’r gwersyll o flaen Emlyn erbyn 10 Ionawr.[[cite:f21a-morris-emlyn]]",
        "Casglodd dynion 480 o gerrig ar y traeth islaw Aberteifi, eu hanfon mewn cwch i fyny’r afon i Lechryd, a’u cario ar 120 o geffylau pwn i’r gwersyll. Gwnaeth deg crefftwr Cymreig a phedwar ar hugain o gymynwyr bont a chlwydi ar gyfer ymosodiad. Erbyn hynny roedd 923 o wŷr traed ar gyflog a phedwar marchog ar hanner cant o flaen y muriau, a gwŷr Aberteifi wrth eu hochr. Syrthiodd y castell erbyn 20 Ionawr. Credai J. E. Morris, a gafodd hyn oll yn y rholiau cyflog, mai ildio’n heddychlon a wnaed, gan nad oedd yr un gŵr cyflog ar goll.[[cite:f21a-morris-emlyn]]",
        "## Y brenin yn Emlyn",
        "Saith mlynedd yn ddiweddarach gwelodd Emlyn frenin yn mynd heibio. Yng ngwrthryfel 1295, wedi i’r Cymry wasgu’n galed ar Lanbadarn yn y gwanwyn, daeth Edward I i’r de drwy Sir Aberteifi, ac ar 2 a 3 Mehefin roedd yn Aberteifi, yna yn Emlyn, cyn croesi Sir Gaerfyrddin tua Brycheiniog.[[cite:f21a-morris-1295]]",
        "Felly mae’r dref fach ar yr afon sy’n glynu yn cario stori hir mewn un dolen o Deifi: cantref Dyfed, castell newydd Maredudd ap Rhys Gryg, safiad olaf ei fab Rhys, ac yn ddiweddarach y wasg argraffu barhaol gyntaf yng Nghymru.",
    ],
)

# ---- Llanbadarn laid waste
_c("f21a-lloyd1-penweddig", _L1, "A History of Wales, vol. I, chapter VIII, pp. 257–258: Penweddig and Llanbadarn Fawr", _LLOYD_BY,
   ("Penweddig had ecclesiastical no less than military importance, for there was in it a clas of the first rank, that of "
    "Llanbadarn Fawr, founded by Padarn or Paternus of Brittany, once the seat of a bishop and still keeping its abbot in "
    "the twelfth century; Llanbadarn was the mother church of the whole of Penweddig, and the community held as church "
    "land that part of the commote of Perfedd next the sea; a slender cross over eight feet high still stands in the "
    "churchyard as a memorial of the pre-Norman glories of the place.",
    "Roedd gan Benweddig bwysigrwydd eglwysig yn ogystal â milwrol, oherwydd roedd ynddo glas o’r radd flaenaf, sef "
    "Llanbadarn Fawr, a sefydlwyd gan Badarn o Lydaw, a fu unwaith yn sedd esgob ac a gadwai ei abad yn y ddeuddegfed "
    "ganrif; Llanbadarn oedd mam-eglwys Penweddig gyfan, a daliai’r gymuned yn dir eglwys y rhan honno o gwmwd Perfedd "
    "a oedd nesaf at y môr; saif croes fain dros wyth troedfedd o uchder yn y fynwent o hyd yn gofeb i ogoniant y lle cyn "
    "y Normaniaid."), _LLOYD1)
_c("f21a-lloyd2-sulien", _L2, "A History of Wales, vol. II, note to chapter XII, ‘Bishop Sulien and his Family’, pp. 459–461", _LLOYD_BY,
   ("Sulien was a native of Llanbadarn Fawr; after study in Welsh schools he sailed for Ireland but was driven by contrary "
    "winds to Scotland, where he studied for five years, then went on to Ireland and stayed many years before returning "
    "to Ceredigion as a famous teacher; his four sons were Rhygyfarch, Arthen, Daniel and Ieuan; Ieuan copied Augustine’s "
    "De Trinitate at his father’s request and wrote a Latin poem on his life on its fly-leaves, the manuscript now at "
    "Corpus Christi College, Cambridge; a psalter from the same school at Trinity College, Dublin, was illuminated by "
    "Ieuan, with Latin verses by Rhygyfarch; Rhygyfarch’s son Sulien, orphaned young, was brought up by the clergy of "
    "Llanbadarn (‘mab maeth eglwys Llanbadarn’), was much in request as a peacemaker and a judge, and died on 22 "
    "September 1147; Ieuan died on 30 March 1137 and can scarcely be other than the ‘archpresbyter of Llanbadarn’ and "
    "‘wisest of the wise’; Henry ab Arthen, ‘foremost scholar in Wales in his time’, died in 1163.",
    "Brodor o Lanbadarn Fawr oedd Sulien; wedi astudio yn ysgolion Cymru hwyliodd am Iwerddon ond gyrrwyd ef gan "
    "wyntoedd croes i’r Alban, lle bu’n astudio am bum mlynedd, yna aeth ymlaen i Iwerddon ac aros flynyddoedd lawer cyn "
    "dychwelyd i Geredigion yn athro enwog; ei bedwar mab oedd Rhygyfarch, Arthen, Daniel ac Ieuan; copïodd Ieuan De "
    "Trinitate Awstin ar gais ei dad ac ysgrifennu cerdd Ladin ar ei fywyd ar y dalennau gwag, a’r llawysgrif bellach yng "
    "Ngholeg Corpus Christi, Caergrawnt; addurnwyd sallwyr o’r un ysgol, yng Ngholeg y Drindod, Dulyn, gan Ieuan, gyda "
    "phenillion Lladin gan Rygyfarch; magwyd Sulien fab Rhygyfarch, yn amddifad yn ifanc, gan glerigwyr Llanbadarn (‘mab "
    "maeth eglwys Llanbadarn’), roedd galw mawr amdano’n heddychwr ac yn farnwr, a bu farw ar 22 Medi 1147; bu farw "
    "Ieuan ar 30 Mawrth 1137 ac ni all fod yn neb ond ‘archoffeiriad Llanbadarn’ a ‘doethaf y doethion’; bu farw Henri ab "
    "Arthen, ‘pennaf ysgolhaig Cymru yn ei ddydd’, yn 1163."), _LLOYD2)
_c("f21a-lloyd2-bleddyn", _L2, "A History of Wales, vol. II, chapters XI and XIII: the Llanbadarn chronicler and Bleddyn ap Cynfyn (p. 377)", _LLOYD_BY,
   ("The house of Bleddyn had a chronicler, the cleric of Llanbadarn Fawr who kept the record now embodied in Brut y "
    "Tywysogion, a man with a particular kindness for the family and a special pride in its achievements; the Chronicle "
    "of the Princes, preserving no doubt a contemporary Llanbadarn record, says of Bleddyn: ‘He was the mildest and most "
    "clement of kings, and did injury to none, save when insulted … to his kinsmen he was gentle; widows and orphans and "
    "the weak he defended; he was the support of the wise, the glory and corner-stone of the Church, the delight of all "
    "lands, open-handed to all, terrible in war, but in peace beloved.’",
    "Roedd gan dŷ Bleddyn groniclydd, clerigwr Llanbadarn Fawr a gadwai’r cofnod sydd bellach yn rhan o Frut y "
    "Tywysogion, gŵr a chanddo garedigrwydd arbennig at y teulu a balchder neilltuol yn ei gampau; dywed Brut y "
    "Tywysogion, gan gadw’n ddiau gofnod cyfoes o Lanbadarn, am Fleddyn mai ef oedd y tirionaf a’r trugarocaf o "
    "frenhinoedd, na wnâi niwed i neb ond pan sarheid ef, ei fod yn addfwyn wrth ei geraint, yn amddiffyn gweddwon, "
    "amddifaid a’r gwan, yn gynhaliaeth i’r doethion, yn ogoniant a chonglfaen i’r Eglwys, yn hyfrydwch pob gwlad, yn "
    "hael wrth bawb, yn arswydus mewn rhyfel ond yn annwyl mewn heddwch."), _LLOYD2)

ADD["battle:llanbadarn1039"] = dict(
    en=[
        "## The Clas of Llanbadarn",
        "To understand what Gruffudd struck at in 1039, it helps to see what Llanbadarn was in his day. J. E. Lloyd described it as a clas of the first rank, a community of clergy founded by Padarn of Brittany, once the seat of a bishop and still keeping its abbot in the twelfth century.[[cite:f21a-lloyd1-penweddig]]",
        "It stood in Penweddig, the northernmost cantref of Ceredigion, and it was the mother church of the whole of Penweddig. Its community held as church land the part of the commote of Perfedd that lay next to the sea. A slender stone cross more than eight feet high, which Lloyd saw in the churchyard, still stood as a memorial of the glories of the place before the Normans came.[[cite:f21a-lloyd1-penweddig]]",
        "## The School of Sulien",
        "The church recovered, and within a generation it had a scholar famous across Wales. Sulien was a native of Llanbadarn Fawr. After study in the schools of Wales he set sail for Ireland, but contrary winds drove him to Scotland, where he studied for five years; then he went on to Ireland and stayed many years more, before he came home to Ceredigion and won great renown as a teacher.[[cite:f21a-lloyd2-sulien]]",
        "He had four sons, Rhygyfarch, Arthen, Daniel and Ieuan, and made their education his special care. Ieuan copied St Augustine’s work On the Trinity at his father’s request, and on its fly-leaves wrote a Latin poem on Sulien’s life; the book is now at Corpus Christi College, Cambridge. A psalter from the same school, now at Trinity College, Dublin, was illuminated by Ieuan, with Latin verses by Rhygyfarch.[[cite:f21a-lloyd2-sulien]]",
        "The learning lasted. Rhygyfarch’s son, another Sulien, left an orphan young, was brought up by the clergy of the church, ‘mab maeth eglwys Llanbadarn’, the foster son of Llanbadarn, and was much sought after as a peacemaker and a judge; he died on 22 September 1147. Ieuan, the ‘archpresbyter of Llanbadarn’ and ‘wisest of the wise’, died in 1137, and Henry ab Arthen, the foremost scholar in Wales in his time, in 1163.[[cite:f21a-lloyd2-sulien]]",
        "## The Chronicle Kept at Llanbadarn",
        "Llanbadarn did more than teach; it kept the memory of the age. Lloyd held that the record now embodied in Brut y Tywysogion was for a time kept by a cleric of Llanbadarn Fawr, a man with a particular kindness for the house of Bleddyn ap Cynfyn and a special pride in its deeds.[[cite:f21a-lloyd2-bleddyn]]",
        "That writer left a fine picture of how Bleddyn was remembered: ‘the mildest and most clement of kings’, who ‘did injury to none, save when insulted’; ‘widows and orphans and the weak he defended’. He was ‘the support of the wise, the glory and corner-stone of the Church, the delight of all lands, open-handed to all’, and ‘terrible in war, but in peace beloved’.[[cite:f21a-lloyd2-bleddyn]]",
        "So the church whose lands Gruffudd ap Llywelyn laid waste in 1039 became, within two generations, a home of the learning of Wales and of the chronicle now kept in the Brut, the same book that records the raid of 1039.",
    ],
    cy=[
        "## Clas Llanbadarn",
        "I ddeall beth a drawodd Gruffudd yn 1039, mae’n help gweld beth oedd Llanbadarn yn ei ddydd ef. Disgrifiodd J. E. Lloyd hi fel clas o’r radd flaenaf, cymuned o glerigwyr a sefydlwyd gan Badarn o Lydaw, a fu unwaith yn sedd esgob ac a gadwai ei abad o hyd yn y ddeuddegfed ganrif.[[cite:f21a-lloyd1-penweddig]]",
        "Safai ym Mhenweddig, cantref mwyaf gogleddol Ceredigion, a hi oedd mam-eglwys Penweddig gyfan. Daliai ei chymuned yn dir eglwys y rhan honno o gwmwd Perfedd a oedd nesaf at y môr. Safai croes garreg fain dros wyth troedfedd o uchder, a welodd Lloyd yn y fynwent, yn gofeb o hyd i ogoniant y lle cyn dyfodiad y Normaniaid.[[cite:f21a-lloyd1-penweddig]]",
        "## Ysgol Sulien",
        "Daeth yr eglwys ati ei hun, ac ymhen cenhedlaeth roedd ganddi ysgolhaig enwog drwy Gymru. Brodor o Lanbadarn Fawr oedd Sulien. Wedi astudio yn ysgolion Cymru hwyliodd am Iwerddon, ond gyrrodd gwyntoedd croes ef i’r Alban, lle bu’n astudio am bum mlynedd; yna aeth ymlaen i Iwerddon ac aros flynyddoedd lawer eto, cyn dod adref i Geredigion ac ennill bri mawr yn athro.[[cite:f21a-lloyd2-sulien]]",
        "Roedd ganddo bedwar mab, Rhygyfarch, Arthen, Daniel ac Ieuan, a rhoes ofal arbennig i’w haddysg. Copïodd Ieuan waith Awstin Sant ar y Drindod ar gais ei dad, ac ar ei ddalennau gwag ysgrifennodd gerdd Ladin ar fywyd Sulien; mae’r llyfr bellach yng Ngholeg Corpus Christi, Caergrawnt. Addurnwyd sallwyr o’r un ysgol, sydd bellach yng Ngholeg y Drindod, Dulyn, gan Ieuan, gyda phenillion Lladin gan Rygyfarch.[[cite:f21a-lloyd2-sulien]]",
        "Parhaodd y dysg. Magwyd mab Rhygyfarch, Sulien arall, a adawyd yn amddifad yn ifanc, gan glerigwyr yr eglwys, ‘mab maeth eglwys Llanbadarn’, a bu galw mawr amdano’n heddychwr ac yn farnwr; bu farw ar 22 Medi 1147. Bu farw Ieuan, ‘archoffeiriad Llanbadarn’ a ‘doethaf y doethion’, yn 1137, a Henri ab Arthen, pennaf ysgolhaig Cymru yn ei ddydd, yn 1163.[[cite:f21a-lloyd2-sulien]]",
        "## Y cronicl a gadwyd yn Llanbadarn",
        "Gwnaeth Llanbadarn fwy na dysgu; cadwodd gof yr oes. Credai Lloyd mai clerigwr o Lanbadarn Fawr a gadwodd am gyfnod y cofnod sydd bellach yn rhan o Frut y Tywysogion, gŵr a chanddo garedigrwydd arbennig at dŷ Bleddyn ap Cynfyn a balchder neilltuol yn ei gampau.[[cite:f21a-lloyd2-bleddyn]]",
        "Gadawodd yr awdur hwnnw ddarlun hardd o’r modd y cofid Bleddyn: y tirionaf a’r trugarocaf o frenhinoedd, na wnâi niwed i neb ond pan sarheid ef; amddiffynnwr gweddwon, amddifaid a’r gwan. Ef oedd cynhaliaeth y doethion, gogoniant a chonglfaen yr Eglwys, hyfrydwch pob gwlad, hael wrth bawb, ac arswydus mewn rhyfel, ond annwyl mewn heddwch.[[cite:f21a-lloyd2-bleddyn]]",
        "Felly daeth yr eglwys yr anrheithiodd Gruffudd ap Llywelyn ei thiroedd yn 1039, ymhen dwy genhedlaeth, yn gartref i ddysg Cymru ac i’r cronicl a gedwir bellach yn y Brut, yr un llyfr sy’n cofnodi cyrch 1039.",
    ],
)

# ---- Elffin
_c("f21a-wcd-elffin", _WCD_S, "A Welsh Classical Dictionary: Elffin ap Gwyddno Garanhir", _WCD_BY,
   ("Elphin is frequently mentioned in the Book of Taliesin in poems that refer to his story, namely Angar Kyfyndawt, "
    "Kadeir Teyrnon and particularly Golychafi gulwyd, with the lines (in Sir John Morris-Jones’s translation) ‘I came "
    "to Degannwy to contend / With Maelgwn of greatest prerogatives; / I set free my lord in the presence of goodmen, / "
    "Elphin, chief of nobles’; several of the Gogynfeirdd refer to Taliesin’s contest with Maelgwn’s bards and the "
    "liberation of Elffin; Elphin took the boy home and nurtured him for thirteen or fourteen years, during which he "
    "increased in riches every day and in favour with the king; sixteenth-century pedigrees make Elffin ap Gwyddno "
    "Garanhir the ancestor of two tribal patriarchs, Cynddelw ab Einion ab Elffin of Gwidigada and Gwaithfoed ab Elffin "
    "of Meirionydd.",
    "Sonnir yn aml am Elffin yn Llyfr Taliesin mewn cerddi sy’n cyfeirio at ei stori, sef Angar Kyfyndawt, Kadeir Teyrnon "
    "ac yn arbennig Golychafi gulwyd, lle mae’r bardd yn sôn am ddod i Ddegannwy i ymryson â Maelgwn ac am ryddhau ei "
    "arglwydd, Elffin, gerbron gwŷr da; cyfeiria nifer o’r Gogynfeirdd at ymryson Taliesin â beirdd Maelgwn a rhyddhau "
    "Elffin; aeth Elffin â’r bachgen adref a’i fagu am dair neu bedair blynedd ar ddeg, ac yn y cyfnod hwnnw cynyddodd "
    "mewn cyfoeth bob dydd ac mewn ffafr gyda’r brenin; gwna achau’r unfed ganrif ar bymtheg Elffin ap Gwyddno Garanhir "
    "yn gyndad i ddau bennaeth llwyth, Cynddelw ab Einion ab Elffin o Widigada a Gwaithfoed ab Elffin o Feirionnydd."), _WCD)
_c("f21a-wcd-gwyddno", _WCD_S, "A Welsh Classical Dictionary: Gwyddno Garanhir", _WCD_BY,
   ("The earliest extant version of Hanes Taliesin is by Elis Gruffydd in his Chronicle (mid sixteenth century), which "
    "puts Gwyddno’s weir on the river Conwy near the sea, yielding ten pounds’ worth of salmon every eve of All Hallows; "
    "Peniarth MS 111, followed by Lady Guest, puts it on the strand between Dyfi and Aberystwyth near Gwyddno’s castle, "
    "with a hundred pounds’ worth every May night; Lewis Morris said Cored Wyddno was at the mouth of the Conwy, but on "
    "his own map gave the name Cored Faelgwn to the weir there; Hanes Taliesin says nothing of Gwyddno’s lands being "
    "submerged, and it may be inferred the story was supposed to take place after the flooding; the earliest mention of "
    "Gwyddno is in the Black Book of Carmarthen, where another poem laments ‘Stand forth, Seithenhin, and look upon the "
    "fury of the sea; it has covered Maes Gwyddneu’ (Rachel Bromwich’s translation); Guto’r Glyn, in a poem to Rhys, "
    "abbot of Ystrad Fflur: ‘Cwynfan Gwyddno Garanir / Y troes Duw’r môr tros ei dir’; John Leland, between 1536 and "
    "1539, mentioned lost lands between Aberdyfi and Tywyn that the sea ‘many a year since hath clean devoured’.",
    "Y fersiwn cynharaf o Hanes Taliesin sydd ar glawr yw un Elis Gruffydd yn ei Gronicl (canol yr unfed ganrif ar "
    "bymtheg), sy’n rhoi cored Gwyddno ar afon Conwy ger y môr, gyda gwerth deg punt o eogiaid bob nos Galan Gaeaf; "
    "rhydd Llawysgrif Peniarth 111, a ddilynwyd gan Arglwyddes Guest, hi ar y traeth rhwng Dyfi ac Aberystwyth ger castell "
    "Gwyddno, gyda gwerth can punt bob nos Galan Mai; dywedodd Lewis Morris fod Cored Wyddno yn aber Conwy, ond ar ei fap "
    "ei hun rhoes yr enw Cored Faelgwn i’r gored yno; ni ddywed Hanes Taliesin ddim am foddi tiroedd Gwyddno, a gellir "
    "casglu y tybid i’r stori ddigwydd wedi’r boddi; ceir y sôn cyntaf am Wyddno yn Llyfr Du Caerfyrddin, lle mae cerdd "
    "arall yn galw ar Seithenhin i sefyll allan ac edrych ar ddicter y môr a orchuddiodd Faes Gwyddneu; Guto’r Glyn, mewn "
    "cerdd i Rys, abad Ystrad Fflur: ‘Cwynfan Gwyddno Garanir / Y troes Duw’r môr tros ei dir’; soniodd John Leland, "
    "rhwng 1536 a 1539, am diroedd coll rhwng Aberdyfi a Thywyn a lyncwyd gan y môr ers llawer blwyddyn."), _WCD)

ADD["person:elffin"] = dict(
    en=[
        "## Elffin in the Book of Taliesin",
        "Elffin’s story is far older than the written Hanes Taliesin. His name comes again and again in the Book of Taliesin, in poems that know what befell him: Angar Kyfyndawt, Kadeir Teyrnon, and above all Golychafi gulwyd. In Sir John Morris-Jones’s English, Taliesin says there: ‘I came to Degannwy to contend / With Maelgwn of greatest prerogatives; / I set free my lord in the presence of goodmen, / Elphin, chief of nobles’.[[cite:f21a-wcd-elffin]]",
        "The poets of the princes remembered it too. Several of the Gogynfeirdd, who sang between the twelfth and the fourteenth centuries, speak of Taliesin’s contest with Maelgwn’s bards and of the freeing of Elffin.[[cite:f21a-wcd-elffin]]",
        "## Two Weirs",
        "The oldest written version of Hanes Taliesin that survives is the one Elis Gruffydd set down in his Chronicle in the middle of the sixteenth century, and it puts the weir in another place. In Elis’s telling Gwyddno’s weir stood on the river Conwy near the sea, and every eve of All Hallows it yielded ten pounds’ worth of salmon. The version in Peniarth MS 111, which Lady Charlotte Guest followed, sets it on the strand between Dyfi and Aberystwyth, near Gwyddno’s own castle, and makes the haul a hundred pounds’ worth every May eve.[[cite:f21a-wcd-gwyddno]]",
        "Lewis Morris of Anglesey also placed Cored Wyddno at the mouth of the Conwy, yet on his own map he gave the weir there the name Cored Faelgwn.[[cite:f21a-wcd-gwyddno]] So the shores of the north and of the west of Wales each kept a claim to the weir where the child Taliesin was found.",
        "Wherever the weir stood, the story agrees on what followed. Elffin took the boy home and reared him for thirteen or fourteen years, and in that time he grew richer every day, and rose in favour with the king.[[cite:f21a-wcd-elffin]]",
        "## The Drowned Land of Gwyddno",
        "Hanes Taliesin says nothing of Gwyddno’s lands being lost to the sea, and Bartrum thought the story was meant to take place after the flood. But the poets remembered both. Gwyddno himself is first named in the Black Book of Carmarthen, and another poem there laments the sea that covered his plain: ‘Stand forth, Seithenhin, and look upon the fury of the sea; it has covered Maes Gwyddneu’, in Rachel Bromwich’s English.[[cite:f21a-wcd-gwyddno]]",
        "Guto’r Glyn, in a poem to Rhys, abbot of Ystrad Fflur, recalled ‘Cwynfan Gwyddno Garanir / Y troes Duw’r môr tros ei dir’, the lament of Gwyddno Garanhir when God rolled the sea over his land. Between 1536 and 1539 John Leland heard of lost lands between Aberdyfi and Tywyn which the sea had swallowed many a year before.[[cite:f21a-wcd-gwyddno]]",
        "Elffin’s own line was not forgotten either. Sixteenth-century pedigrees make Elffin son of Gwyddno Garanhir the forefather of two founders of old noble houses, Cynddelw ab Einion ab Elffin of Gwidigada and Gwaithfoed ab Elffin of Meirionnydd. So the son of Gwyddno who found nothing in the weir but a child was remembered at last as the father of famous lines.[[cite:f21a-wcd-elffin]]",
    ],
    cy=[
        "## Elffin yn Llyfr Taliesin",
        "Mae stori Elffin yn llawer hŷn na Hanes Taliesin ysgrifenedig. Daw ei enw dro ar ôl tro yn Llyfr Taliesin, mewn cerddi sy’n gwybod beth a ddigwyddodd iddo: Angar Kyfyndawt, Kadeir Teyrnon, ac yn anad dim Golychafi gulwyd. Yn ôl cyfieithiad Saesneg Syr John Morris-Jones, mae Taliesin yn dweud yno iddo ddod i Ddegannwy i ymryson â Maelgwn o’r breintiau mwyaf, ac iddo ryddhau ei arglwydd gerbron gwŷr da: Elffin, pennaeth y bonedd.[[cite:f21a-wcd-elffin]]",
        "Cofiai beirdd y tywysogion hyn hefyd. Mae nifer o’r Gogynfeirdd, a ganai rhwng y ddeuddegfed a’r bedwaredd ganrif ar ddeg, yn sôn am ymryson Taliesin â beirdd Maelgwn ac am ryddhau Elffin.[[cite:f21a-wcd-elffin]]",
        "## Dwy gored",
        "Y fersiwn ysgrifenedig hynaf o Hanes Taliesin sydd wedi goroesi yw’r un a gofnododd Elis Gruffydd yn ei Gronicl yng nghanol yr unfed ganrif ar bymtheg, ac mae’n rhoi’r gored mewn lle arall. Yn ôl Elis safai cored Gwyddno ar afon Conwy ger y môr, a bob nos Galan Gaeaf rhoddai werth deg punt o eogiaid. Mae’r fersiwn yn Llawysgrif Peniarth 111, a ddilynodd Arglwyddes Charlotte Guest, yn ei gosod ar y traeth rhwng Dyfi ac Aberystwyth, ger castell Gwyddno ei hun, ac yn gwneud y dalfa’n werth can punt bob nos Galan Mai.[[cite:f21a-wcd-gwyddno]]",
        "Rhoddodd Lewis Morris o Fôn hefyd Gored Wyddno yn aber Conwy, ac eto ar ei fap ei hun rhoes yr enw Cored Faelgwn i’r gored yno.[[cite:f21a-wcd-gwyddno]] Felly cadwodd glannau’r gogledd a glannau’r gorllewin hawl ill dau ar y gored lle cafwyd y plentyn Taliesin.",
        "Lle bynnag y safai’r gored, mae’r stori’n cytuno ar yr hyn a ddilynodd. Aeth Elffin â’r bachgen adref a’i fagu am dair neu bedair blynedd ar ddeg, ac yn y cyfnod hwnnw aeth yn gyfoethocach bob dydd, a chododd mewn ffafr gyda’r brenin.[[cite:f21a-wcd-elffin]]",
        "## Tir boddedig Gwyddno",
        "Ni ddywed Hanes Taliesin ddim am golli tiroedd Gwyddno i’r môr, a thybiai Bartrum fod y stori i fod i ddigwydd wedi’r boddi. Ond cofiai’r beirdd y ddau. Enwir Gwyddno ei hun gyntaf yn Llyfr Du Caerfyrddin, ac mae cerdd arall yno’n galaru am y môr a orchuddiodd ei faes, gan alw ar Seithenhin i sefyll allan ac edrych ar ddicter y môr a orchuddiodd Faes Gwyddneu, yn Saesneg Rachel Bromwich.[[cite:f21a-wcd-gwyddno]]",
        "Cofiodd Guto’r Glyn, mewn cerdd i Rys, abad Ystrad Fflur, ‘Cwynfan Gwyddno Garanir / Y troes Duw’r môr tros ei dir’. Rhwng 1536 a 1539 clywodd John Leland am diroedd coll rhwng Aberdyfi a Thywyn a lyncwyd gan y môr ers llawer blwyddyn.[[cite:f21a-wcd-gwyddno]]",
        "Nid anghofiwyd llinach Elffin chwaith. Gwna achau’r unfed ganrif ar bymtheg Elffin fab Gwyddno Garanhir yn gyndad i ddau sylfaenydd hen dai bonheddig, Cynddelw ab Einion ab Elffin o Widigada a Gwaithfoed ab Elffin o Feirionnydd. Felly cofiwyd mab Gwyddno, na chafodd ddim yn y gored ond plentyn, yn y diwedd yn dad i linachau enwog.[[cite:f21a-wcd-elffin]]",
    ],
)

# ---- Law-making powers
ADD["event:Law-making powers"] = dict(
    en=[
        "## The Long Road",
        "The vote of 2011 came at the end of a long road. The Laws in Wales Acts of 1535 and 1542 had made English the language of the law. Four centuries later the Welsh Language Act 1967 widened the use of Cymraeg in public life, and the Welsh Language Act 1993 gave it equal standing with English in law.[[cite:g17-senedd-history]]",
        "In 1997 Wales voted for an Assembly by just 6,721 votes. The Government of Wales Act 1998 set it up as a single corporate body, and from 2002 the name Welsh Assembly Government came into use. The proposals of the Richard Commission were largely carried into the Government of Wales Act 2006, and on St David’s Day 2006 the Queen opened the new Senedd building.[[cite:g17-senedd-history]]",
        "The referendum of 2011 opened the part of that Act that had waited for the people’s word, and from then on Wales could write its own laws.",
        "## The First Welsh Acts",
        "With the new powers in force, the Assembly began to pass Acts of its own. The Act numbered first of all, 2012 anaw 1, was the National Assembly for Wales (Official Languages) Act of 12 November 2012. It made the Assembly keep an Official Languages Scheme, with simultaneous interpretation between Cymraeg and English in all its proceedings, its documents published in both languages, and the public free to deal with it in either.[[cite:g39-leg-offlang]]",
        "Other Acts made Wales a leader. The Human Transplantation (Wales) Act 2013 came into full force on 1 December 2015, and Wales became the first country in the United Kingdom with an opt-out system of organ and tissue donation: a person who does nothing is deemed to have no objection. Before, donation had relied on express consent, and in 2011–12 only 67 of some 250 people who died in Wales as potential donors became donors.[[cite:f7c-sr-organ]]",
        "In 2015 came the Well-being of Future Generations (Wales) Act, which laid a duty of sustainable development and well-being on public bodies, created a Future Generations Commissioner for Wales and set up public services boards.[[cite:g18-leg-fgact]] Wales became the first country in the world to make law in the interests of future generations, and Nikhil Seth, then an Assistant Secretary General of the United Nations, said: “What Wales is doing today, the world will do tomorrow.”[[cite:tb-fg-commissioner]]",
        "## From Assembly to Senedd",
        "The road did not stop there. The Wales Act 2017 gave Wales a new settlement, a reserved powers model: instead of listing what the Assembly might do, the law lists what is kept for the UK Parliament, and the Senedd may make laws on matters that are not reserved.[[cite:g18-senedd-powers]]",
        "On 6 May 2020 the National Assembly for Wales became Senedd Cymru, the Welsh Parliament, a national parliament with full law-making powers and the power to vary taxes, and its 60 Members became Members of the Senedd. The same Act gave the vote to 16- and 17-year-olds, the largest widening of the vote in Wales since 1969.[[cite:g18-senedd-names]]",
        "All of it grew from the Yes of 3 March 2011, the day when, as Carwyn Jones told his supporters in the Senedd, an old nation came of age.[[cite:g17-bbc-ref2011]]",
    ],
    cy=[
        "## Y ffordd hir",
        "Daeth pleidlais 2011 ar ddiwedd ffordd hir. Roedd Deddfau Cyfreithiau yng Nghymru 1535 a 1542 wedi gwneud Saesneg yn iaith y gyfraith. Bedair canrif yn ddiweddarach ehangodd Deddf yr Iaith Gymraeg 1967 y defnydd o’r Gymraeg mewn bywyd cyhoeddus, a rhoddodd Deddf yr Iaith Gymraeg 1993 statws cyfartal iddi â’r Saesneg yn y gyfraith.[[cite:g17-senedd-history]]",
        "Yn 1997 pleidleisiodd Cymru dros Gynulliad o ddim ond 6,721 o bleidleisiau. Sefydlodd Deddf Llywodraeth Cymru 1998 ef yn un corff corfforaethol, ac o 2002 daeth yr enw Llywodraeth Cynulliad Cymru i ddefnydd. Rhoddwyd cynigion Comisiwn Richard i raddau helaeth yn Neddf Llywodraeth Cymru 2006, ac ar Ddydd Gŵyl Dewi 2006 agorodd y Frenhines adeilad newydd y Senedd.[[cite:g17-senedd-history]]",
        "Agorodd refferendwm 2011 y rhan honno o’r Ddeddf a fu’n aros am air y bobl, ac o hynny ymlaen gallai Cymru ysgrifennu ei chyfreithiau ei hun.",
        "## Y Deddfau Cymreig cyntaf",
        "Gyda’r pwerau newydd mewn grym, dechreuodd y Cynulliad basio Deddfau ei hun. Y Ddeddf a rifwyd gyntaf oll, 2012 dccc 1, oedd Deddf Cynulliad Cenedlaethol Cymru (Ieithoedd Swyddogol) 12 Tachwedd 2012. Gwnaeth i’r Cynulliad gadw Cynllun Ieithoedd Swyddogol, gyda chyfieithu ar y pryd rhwng y Gymraeg a’r Saesneg yn ei holl drafodion, ei ddogfennau wedi’u cyhoeddi yn y ddwy iaith, a’r cyhoedd yn rhydd i ymwneud ag ef yn y naill neu’r llall.[[cite:g39-leg-offlang]]",
        "Gwnaeth Deddfau eraill Gymru’n arweinydd. Daeth Deddf Trawsblannu Dynol (Cymru) 2013 i rym yn llawn ar 1 Rhagfyr 2015, a daeth Cymru’n wlad gyntaf y Deyrnas Unedig â system optio allan ar gyfer rhoi organau a meinweoedd: tybir nad oes gan berson nad yw’n gwneud dim wrthwynebiad. Cyn hynny dibynnai rhoi ar gydsyniad penodol, ac yn 2011–12 dim ond 67 o ryw 250 o bobl a fu farw yng Nghymru yn ddarpar roddwyr a ddaeth yn rhoddwyr.[[cite:f7c-sr-organ]]",
        "Yn 2015 daeth Deddf Llesiant Cenedlaethau’r Dyfodol (Cymru), a osododd ddyletswydd datblygu cynaliadwy a llesiant ar gyrff cyhoeddus, a greodd Gomisiynydd Cenedlaethau’r Dyfodol i Gymru ac a sefydlodd fyrddau gwasanaethau cyhoeddus.[[cite:g18-leg-fgact]] Daeth Cymru’n wlad gyntaf y byd i ddeddfu er budd cenedlaethau’r dyfodol, a dywedodd Nikhil Seth, a oedd ar y pryd yn Is-Ysgrifennydd Cyffredinol y Cenhedloedd Unedig: “Yr hyn y mae Cymru’n ei wneud heddiw, bydd y byd yn ei wneud yfory.”[[cite:tb-fg-commissioner]]",
        "## O Gynulliad i Senedd",
        "Ni ddaeth y ffordd i ben yno. Rhoddodd Deddf Cymru 2017 setliad newydd i Gymru, model cadw pwerau: yn lle rhestru’r hyn y câi’r Cynulliad ei wneud, mae’r gyfraith yn rhestru’r hyn a gedwir i Senedd y Deyrnas Unedig, a chaiff y Senedd ddeddfu ar faterion nad ydynt wedi’u cadw.[[cite:g18-senedd-powers]]",
        "Ar 6 Mai 2020 daeth Cynulliad Cenedlaethol Cymru yn Senedd Cymru, senedd genedlaethol â phwerau deddfu llawn a’r gallu i amrywio trethi, a daeth ei 60 Aelod yn Aelodau o’r Senedd. Rhoddodd yr un Ddeddf y bleidlais i bobl 16 ac 17 oed, yr ehangu mwyaf ar y bleidlais yng Nghymru ers 1969.[[cite:g18-senedd-names]]",
        "Tyfodd y cyfan o’r Ie ar 3 Mawrth 2011, y diwrnod pan ddaeth hen genedl i’w hoed, fel y dywedodd Carwyn Jones wrth ei gefnogwyr yn y Senedd.[[cite:g17-bbc-ref2011]]",
    ],
)

# ---- Suvla Bay
_c("f21a-53div-winter", ("Ward, History of the 53rd (Welsh) Division", "Ward, History of the 53rd (Welsh) Division"),
   "History of the 53rd (Welsh) Division (T.F.), 1914–1918, chapter on Gallipoli, pp. 46–50, and Egypt",
   ("C. H. Dudley Ward, History of the 53rd (Welsh) Division, Western Mail, Cardiff, 1927",
    "C. H. Dudley Ward, History of the 53rd (Welsh) Division, Western Mail, Caerdydd, 1927"),
   ("On 31 October the 158th Brigade left the Karakol Dagh camp and was attached to the 2nd Mounted Division; cold and wet "
    "set in towards the end of November; the Herefords held a trench running into the Azmak Dere, barricaded by both "
    "sides; after very heavy rain the dammed water burst through, ‘a solid river, 20 yards wide and 8 or 9 feet deep’, "
    "filling the trenches waist deep and carrying away the engineers’ two wooden bridges; a little Turkish ammunition pony "
    "was rescued from a bush and ‘continued his career in the British army’; about 10 p.m. troops on both sides were "
    "wandering ‘on top’ and not a shot was fired; about 6 a.m. it began to freeze; relieved by the Fife and Forfar about "
    "9 p.m., the Herefords bivouacked in the sand dunes about Lala Baba in ‘a regular blizzard’; dawn on Sunday 28 November "
    "found it still snowing; Lieutenant-Colonel Drage, in hospital, insisted on rejoining, ‘wearing his uniform on top of "
    "his hospital pyjamas’ (‘denied by the Colonel’), ‘a real triumph of the spirit over the flesh’; on 27 November the "
    "division numbered 217 officers and 4,522 other ranks, fit for very little; the first suggestion was that the 53rd "
    "should have the honour of being the last to leave, but General Marshall asked that ‘these gallant but unfortunate "
    "troops’ be sent to a healthy climate to recover, be brought up to strength, given artillery and trained; ‘Reason "
    "prevailed’, and the division began to embark on 11 December; a Hereford officer left from the same beach where he "
    "had landed 18 weeks before, first ashore and last to leave, the battalion 750 strong in August and under 100 that "
    "December night: ‘And yet, I was sorry to go’; the division went to Egypt to refit and reorganise.",
    "Ar 31 Hydref gadawodd y 158fed Frigâd wersyll y Karakol Dagh a’i chysylltu â’r 2il Adran Farchogol; daeth oerni a "
    "gwlybaniaeth tua diwedd Tachwedd; daliai’r Herefords ffos yn rhedeg i’r Azmak Dere, a rwystrwyd gan y ddwy ochr; wedi "
    "glaw trwm iawn torrodd y dŵr a gronnwyd drwodd, ‘afon solet, 20 llath o led ac 8 neu 9 troedfedd o ddyfnder’, gan "
    "lenwi’r ffosydd at y canol a sgubo ymaith ddwy bont bren y peirianwyr; achubwyd merlen arfau fach Dyrcaidd o lwyn a "
    "pharhaodd ‘ei gyrfa yn y fyddin Brydeinig’; tua 10 y nos roedd milwyr y ddwy ochr yn crwydro ‘ar y top’ ac ni "
    "thaniwyd ergyd; tua 6 y bore dechreuodd rewi; wedi i’r Fife and Forfar eu rhyddhau tua 9 y nos, gwersyllodd yr "
    "Herefords yn y twyni tywod ger Lala Baba mewn ‘storm eira go iawn’; cafodd y wawr ddydd Sul 28 Tachwedd hi’n bwrw "
    "eira o hyd; mynnodd yr Is-gyrnol Drage, yn yr ysbyty, ailymuno, ‘yn gwisgo’i lifrai dros ei byjamas ysbyty’ (‘a "
    "wadwyd gan y Cyrnol’), ‘buddugoliaeth wirioneddol yr ysbryd dros y cnawd’; ar 27 Tachwedd roedd yr adran yn 217 o "
    "swyddogion a 4,522 o rengoedd eraill, heb fod yn ffit i fawr ddim; awgrymwyd gyntaf y câi’r 53ain yr anrhydedd o "
    "adael yn olaf, ond gofynnodd y Cadfridog Marshall am anfon ‘y milwyr dewr ond anffodus hyn’ i hinsawdd iach i "
    "ymadfer, eu codi i’w llawn nerth, rhoi magnelau iddynt a’u hyfforddi; ‘Trechodd rheswm’, a dechreuodd yr adran "
    "fynd ar y llongau ar 11 Rhagfyr; gadawodd un o swyddogion yr Herefords o’r un traeth lle glaniodd 18 wythnos ynghynt, "
    "y cyntaf i’r lan a’r olaf i adael, y fataliwn yn 750 yn Awst a than 100 y noson honno ym mis Rhagfyr: ‘Ac eto, roedd "
    "yn ddrwg gennyf fynd’; aeth yr adran i’r Aifft i ailarfogi ac ad-drefnu."),
   "https://archive.org/details/history-53rddiv")

ADD["battle:gallipoli1915"] = dict(
    en=[
        "## The Flood in the Azmak Dere",
        "After the heat and the flies came the cold. On 31 October the 158th Brigade left its camp on the Karakol Dagh and was attached to the 2nd Mounted Division, and towards the end of November the whole division had to face cold and wet.[[cite:f21a-53div-winter]]",
        "The Herefords had a particularly bad time. They held a trench running into the Azmak Dere, not far from where they had first fought after landing, and both Turks and British had barricaded its dry bed. After very heavy rain the water held back behind the Turkish barricade burst through and swept down the watercourse, ‘a solid river, 20 yards wide and 8 or 9 feet deep’, as one of their officers wrote, filling the trenches waist deep and carrying away the engineers’ two wooden bridges.[[cite:f21a-53div-winter]]",
        "About ten o’clock that night men on both sides were out of their flooded trenches and wandering ‘on top’, and not a shot was fired. Amid the wreckage the Herefords even rescued a little Turkish ammunition pony caught in a bush, and it went on to serve in the British army.[[cite:f21a-53div-winter]]",
        "## The Blizzard",
        "Then the wind changed. About six in the morning it began to freeze, and it went on freezing all the next day. When the Fife and Forfar Yeomanry came up to relieve the Herefords about nine that night, it was blowing hard and snowing, ‘a regular blizzard’, and the battalion had to bivouac among the open sand dunes about Lala Baba.[[cite:f21a-53div-winter]]",
        "Dawn on Sunday 28 November found it still snowing, and many men could not get up at all. Lieutenant-Colonel Drage had been in hospital, but when he heard what had happened he insisted on joining his battalion, and came staggering in, his officer wrote, wearing his uniform over his hospital pyjamas: ‘For a real triumph of the spirit over the flesh it was magnificent.’ The colonel himself denied the pyjamas.[[cite:f21a-53div-winter]]",
        "On 27 November the whole division numbered 217 officers and 4,522 other ranks, and they were fit for very little.[[cite:f21a-53div-winter]]",
        "## Leaving Suvla",
        "It had first been suggested that the 53rd Division should have the honour of being the last to leave the peninsula. But General Marshall asked instead that the men be sent to a healthy climate to recover, be brought up to strength, given their artillery and trained, for these ‘gallant but unfortunate troops’ had been given such small chances. Reason prevailed, and the division began to embark on 11 December.[[cite:f21a-53div-winter]]",
        "A Hereford officer left from the very same stretch of beach where he had landed eighteen weeks before. He had been the first ashore and was the last to leave, and he remembered the contrast between that brilliant August morning, the battalion 750 strong and full of fight, and the dark, cold December night, with fewer than a hundred left. ‘And yet,’ he wrote, ‘I was sorry to go.’[[cite:f21a-53div-winter]]",
        "From Gallipoli the division went to Egypt to refit and reorganise, and there the territorials of Wales and the border began the next part of their long war.[[cite:f21a-53div-winter]]",
    ],
    cy=[
        "## Y llifogydd yn yr Azmak Dere",
        "Wedi’r gwres a’r pryfed daeth yr oerni. Ar 31 Hydref gadawodd y 158fed Frigâd ei gwersyll ar y Karakol Dagh a’i chysylltu â’r 2il Adran Farchogol, a thua diwedd Tachwedd bu’n rhaid i’r adran gyfan wynebu oerni a gwlybaniaeth.[[cite:f21a-53div-winter]]",
        "Cafodd yr Herefords amser arbennig o galed. Daliient ffos a redai i’r Azmak Dere, heb fod ymhell o’r man lle buont yn ymladd gyntaf wedi glanio, ac roedd y Tyrciaid a’r Prydeinwyr ill dau wedi rhwystro’i gwely sych. Wedi glaw trwm iawn torrodd y dŵr a gronnwyd y tu ôl i rwystr y Tyrciaid drwodd a rhuthro i lawr y ffrwd, ‘afon solet, 20 llath o led ac 8 neu 9 troedfedd o ddyfnder’, fel yr ysgrifennodd un o’u swyddogion, gan lenwi’r ffosydd at y canol a sgubo ymaith ddwy bont bren y peirianwyr.[[cite:f21a-53div-winter]]",
        "Tua deg o’r gloch y noson honno roedd dynion y ddwy ochr allan o’u ffosydd dan ddŵr ac yn crwydro ‘ar y top’, ac ni thaniwyd yr un ergyd. Ynghanol y llanast achubodd yr Herefords hyd yn oed ferlen arfau fach Dyrcaidd a oedd wedi’i dal mewn llwyn, ac aeth honno ymlaen i wasanaethu yn y fyddin Brydeinig.[[cite:f21a-53div-winter]]",
        "## Y storm eira",
        "Yna newidiodd y gwynt. Tua chwech y bore dechreuodd rewi, a daliodd i rewi drwy’r dydd canlynol. Pan ddaeth Iwmyn Fife and Forfar i ryddhau’r Herefords tua naw y noson honno, roedd yn chwythu’n galed ac yn bwrw eira, ‘storm eira go iawn’, a bu’n rhaid i’r fataliwn wersylla ymysg twyni tywod agored Lala Baba.[[cite:f21a-53div-winter]]",
        "Cafodd y wawr ddydd Sul 28 Tachwedd hi’n bwrw eira o hyd, ac ni allai llawer o ddynion godi o gwbl. Bu’r Is-gyrnol Drage yn yr ysbyty, ond pan glywodd beth a ddigwyddodd mynnodd ailymuno â’i fataliwn, a daeth i mewn dan simsanu, meddai ei swyddog, yn gwisgo’i lifrai dros ei byjamas ysbyty: ‘Fel buddugoliaeth wirioneddol yr ysbryd dros y cnawd roedd yn odidog.’ Gwadodd y cyrnol ei hun y pyjamas.[[cite:f21a-53div-winter]]",
        "Ar 27 Tachwedd roedd yr adran gyfan yn 217 o swyddogion a 4,522 o rengoedd eraill, a phrin yn ffit i ddim.[[cite:f21a-53div-winter]]",
        "## Gadael Suvla",
        "Awgrymwyd gyntaf y câi’r 53ain Adran yr anrhydedd o fod yr olaf i adael y penrhyn. Ond gofynnodd y Cadfridog Marshall yn hytrach am anfon y dynion i hinsawdd iach i ymadfer, eu codi i’w llawn nerth, rhoi eu magnelau iddynt a’u hyfforddi, oherwydd cawsai’r ‘milwyr dewr ond anffodus hyn’ gyn lleied o gyfle. Trechodd rheswm, a dechreuodd yr adran fynd ar y llongau ar 11 Rhagfyr.[[cite:f21a-53div-winter]]",
        "Gadawodd un o swyddogion yr Herefords o’r union lain o draeth lle glaniodd ddeunaw wythnos ynghynt. Ef oedd y cyntaf i’r lan a’r olaf i adael, a chofiai’r gwrthgyferbyniad rhwng y bore disglair hwnnw ym mis Awst, y fataliwn yn 750 o gryfder ac yn llawn ymladd, a’r noson dywyll, oer ym mis Rhagfyr, gyda llai na chant ar ôl. ‘Ac eto,’ ysgrifennodd, ‘roedd yn ddrwg gennyf fynd.’[[cite:f21a-53div-winter]]",
        "O Gallipoli aeth yr adran i’r Aifft i ailarfogi ac ad-drefnu, ac yno y dechreuodd tiriogaethwyr Cymru a’r gororau ran nesaf eu rhyfel hir.[[cite:f21a-53div-winter]]",
    ],
)

# ---- Carreg Samson
_c("f21a-lbs-samson", _LBS_S, "The Lives of the British Saints, vol. IV, pp. 130–171: S. Samson, Bishop, Confessor", _LBS_BY,
   ("On leaving Ynys Bŷr for the mainland Samson turned west into the peninsula now the hundred of Castlemartin, one of "
    "the wildest parts of Dyfed, deeply cut into by the Stackpole inlet; boating up it he found a headland with an old "
    "camp and a clear spring, settled his disciples there and built a chapel of timber, then found for himself a cave "
    "facing the east, which the authors place near Bosherston in the rock called Rock Point; explored by Edward Laws of "
    "Tenby, it yielded part of the bronze handle of a sword; a mile to the north are Samson’s Farm, Samson’s Cross and "
    "Samson’s Bridge; he visited his companions only on Sundays to celebrate the Eucharist. Marcross in Glamorgan was "
    "formerly under his patronage, now the Holy Trinity; there is a holy well, Ffynnon Samson, in Llangolman, "
    "Pembrokeshire; as a disciple of Padarn he was one of four set over the churches of Ceredigion; he is commemorated by "
    "a stone called Carreg Samson near the entrance to Llanbadarn church and another on the mountain near Llanddewi "
    "Brefi; the Llanbadarn stone is a very thin, tall cross of grey granite about eight feet high, with interlaced ribbon "
    "ornament and figures, and the other, about four feet high, is of local stone; it was said the two formed Samson’s "
    "flail, which broke as he threshed on Pendinas, the granite part flying towards the church and Samson sending the "
    "other after it.",
    "Wrth adael Ynys Bŷr am y tir mawr trodd Samson tua’r gorllewin i’r penrhyn sydd bellach yn gantref Castellmartin, un "
    "o rannau gwylltaf Dyfed, wedi’i dorri’n ddwfn gan gilfach Ystagbwll; wrth rwyfo i fyny iddi cafodd bentir â hen "
    "wersyll a ffynnon glir, gosododd ei ddisgyblion yno ac adeiladu capel pren, yna cafodd iddo’i hun ogof yn wynebu’r "
    "dwyrain, a rydd yr awduron ger Bosherston yn y graig a elwir Rock Point; pan chwiliwyd hi gan Edward Laws o Ddinbych-"
    "y-pysgod, cafwyd rhan o garn efydd cleddyf; filltir i’r gogledd mae Samson’s Farm, Samson’s Cross a Samson’s Bridge; "
    "ymwelai â’i gymdeithion ar y Suliau yn unig i weinyddu’r Cymun. Bu Marcroes ym Morgannwg dan ei nawdd gynt, y Drindod "
    "Sanctaidd bellach; mae ffynnon sanctaidd, Ffynnon Samson, yn Llangolman, Sir Benfro; fel disgybl i Badarn roedd yn un "
    "o bedwar a osodwyd dros eglwysi Ceredigion; cofir amdano gan faen a elwir Carreg Samson ger mynedfa eglwys Llanbadarn "
    "ac un arall ar y mynydd ger Llanddewi Brefi; croes denau, dal o wenithfaen llwyd tua wyth troedfedd yw maen Llanbadarn, "
    "gydag addurn rhuban plethog a ffigurau, a’r llall, tua phedair troedfedd, o garreg leol; dywedid mai’r ddau oedd ffust "
    "Samson, a dorrodd pan oedd yn dyrnu ar Bendinas, y rhan wenithfaen yn hedfan tua’r eglwys a Samson yn anfon y llall "
    "ar ei hôl."),
   "https://archive.org/details/livesofbritishsa04bariuoft")

ADD["place:carregsamson"] = dict(
    en=[
        "## The Stone and Its Cairn",
        "Carreg Samson was not always the open table of stone that stands above the sea today. Coflein records slight traces of a covering cairn to the south of the tomb. The capstone itself is about 4.7 metres long, 2.7 metres wide and a metre thick, and it rests on three of six stones between 1.1 and 2.2 metres high.[[cite:lp-carregsamson-coflein]]",
        "The tomb was raised over a pit at least 5.25 metres by 8 metres, filled with clay and stones, and the digging of 1968 found four more stone-holes, one for another stone of the chamber and the rest pointing to a passage that ran off to the north-west.[[cite:lp-carregsamson-coflein]]",
        "## Samson’s Stones Across Wales",
        "The cromlech by Abercastle is not the only stone that bears the saint’s name. Samson, as a disciple of Padarn, was with him at Llanbadarn Fawr, and was one of four whom Padarn set over the churches of Ceredigion. No church there bears his name, but a stone called Carreg Samson stands near the entrance to Llanbadarn church, and another of the same name on the mountain near Llanddewi Brefi.[[cite:f21a-lbs-samson]]",
        "The one at Llanbadarn is a very thin, tall cross of grey granite, about eight feet high, with panels of interlaced ribbon work and some figures; a second cross by the porch, about four feet high, is of local stone. The people of the parish said that the two together were once Samson’s flail: as he threshed corn on Pendinas across the valley the flail broke, the granite half flew towards the church, and Samson sent the other after it.[[cite:f21a-lbs-samson]]",
        "There is a holy well, Ffynnon Samson, in the parish of Llangolman in Pembrokeshire, and the church of Marcross in Glamorgan was once under his patronage, though it is now dedicated to the Holy Trinity.[[cite:f21a-lbs-samson]]",
        "## The Cave at Stackpole",
        "Baring-Gould and Fisher traced the saint’s steps along this same coast of Dyfed. When Samson left Ynys Bŷr for the mainland, they wrote, he turned west into the peninsula that is now the hundred of Castlemartin, one of the wildest parts of Dyfed, deeply cut by the inlet of Stackpole. Boating up it he found a headland with an old camp and a clear spring, settled his followers there and built a chapel of timber.[[cite:f21a-lbs-samson]]",
        "For himself he sought a lonelier place, and found a cave facing the east. They placed it near Bosherston, in the rock called Rock Point; when Edward Laws of Tenby explored it, it gave up part of the bronze handle of a sword. A mile to the north are Samson’s Farm, Samson’s Cross and Samson’s Bridge. From the cave, they wrote, Samson came to his companions only on Sundays, to celebrate the Eucharist.[[cite:f21a-lbs-samson]]",
        "So from the cave at Stackpole to the churchyard at Llanbadarn and the well at Llangolman, the name of the son of Amwn is set in the stones and springs of the land where he was born, and nowhere more grandly than on the great tomb above Abercastle.",
    ],
    cy=[
        "## Y maen a’i garnedd",
        "Nid bwrdd agored o garreg fel yr un sy’n sefyll uwchben y môr heddiw fu Carreg Samson erioed. Mae Coflein yn cofnodi olion bach o garnedd a’i gorchuddiai i’r de o’r beddrod. Mae’r maen capan ei hun tua 4.7 metr o hyd, 2.7 metr o led a metr o drwch, ac mae’n gorffwys ar dri o chwe maen rhwng 1.1 a 2.2 metr o uchder.[[cite:lp-carregsamson-coflein]]",
        "Codwyd y beddrod dros bwll o leiaf 5.25 metr wrth 8 metr, wedi’i lenwi â chlai a cherrig, a chafodd cloddio 1968 bedwar twll maen arall, un i faen arall yn y siambr a’r lleill yn dangos cyntedd a redai tua’r gogledd-orllewin.[[cite:lp-carregsamson-coflein]]",
        "## Meini Samson ar draws Cymru",
        "Nid y gromlech ger Abercastell yw’r unig faen sy’n dwyn enw’r sant. Roedd Samson, yn ddisgybl i Badarn, gydag ef yn Llanbadarn Fawr, ac yn un o bedwar a osododd Padarn dros eglwysi Ceredigion. Nid oes eglwys yno yn dwyn ei enw, ond saif maen o’r enw Carreg Samson ger mynedfa eglwys Llanbadarn, ac un arall o’r un enw ar y mynydd ger Llanddewi Brefi.[[cite:f21a-lbs-samson]]",
        "Croes denau, dal iawn o wenithfaen llwyd yw’r un yn Llanbadarn, tua wyth troedfedd o uchder, gyda phaneli o waith rhuban plethog a rhai ffigurau; mae ail groes ger y porth, tua phedair troedfedd o uchder, o garreg leol. Dywedai pobl y plwyf mai ffust Samson oedd y ddwy gynt: wrth iddo ddyrnu ŷd ar Bendinas yr ochr draw i’r dyffryn torrodd y ffust, hedfanodd yr hanner gwenithfaen tua’r eglwys, ac anfonodd Samson y llall ar ei ôl.[[cite:f21a-lbs-samson]]",
        "Mae ffynnon sanctaidd, Ffynnon Samson, ym mhlwyf Llangolman yn Sir Benfro, a bu eglwys Marcroes ym Morgannwg unwaith dan ei nawdd, er ei bod bellach wedi’i chysegru i’r Drindod Sanctaidd.[[cite:f21a-lbs-samson]]",
        "## Yr ogof yn Ystagbwll",
        "Dilynodd Baring-Gould a Fisher gamau’r sant ar hyd yr un arfordir hwn yn Nyfed. Pan adawodd Samson Ynys Bŷr am y tir mawr, meddent, trodd i’r gorllewin i’r penrhyn sydd bellach yn gantref Castellmartin, un o rannau gwylltaf Dyfed, wedi’i dorri’n ddwfn gan gilfach Ystagbwll. Wrth rwyfo i fyny iddi cafodd bentir â hen wersyll a ffynnon glir, gosododd ei ddilynwyr yno ac adeiladu capel pren.[[cite:f21a-lbs-samson]]",
        "Iddo’i hun ceisiodd le unicach, a chafodd ogof yn wynebu’r dwyrain. Rhoesant hi ger Bosherston, yn y graig a elwir Rock Point; pan chwiliodd Edward Laws o Ddinbych-y-pysgod hi, cafwyd ynddi ran o garn efydd cleddyf. Filltir i’r gogledd mae Samson’s Farm, Samson’s Cross a Samson’s Bridge. O’r ogof, meddent, deuai Samson at ei gymdeithion ar y Suliau yn unig, i weinyddu’r Cymun.[[cite:f21a-lbs-samson]]",
        "Felly o’r ogof yn Ystagbwll i fynwent Llanbadarn a’r ffynnon yn Llangolman, mae enw mab Amwn wedi’i osod ym meini a ffynhonnau’r wlad lle’i ganed, ac yn unman yn fwy mawreddog nag ar y beddrod mawr uwchben Abercastell.",
    ],
)

# ---- Julia Gillard
ADD["person:julia-gillard"] = dict(
    en=[
        "## Welsh by Birth",
        "Wales did not forget the girl who left Barry at four. Aberystwyth University made her a Fellow, and in honouring her it called her ‘Welsh by birth and Australian by upbringing’. It recalled that in her three years as Prime Minister her government reformed education, improved health care and greatly widened access to the internet.[[cite:g66-aber-gillard]]",
        "Writers in Britain saw the Welsh roots in her politics too. The Spectator wrote that old South Wales socialism made her who she is, and that Australia’s twenty-seventh Prime Minister was, like Billy Hughes before her, Welsh.[[cite:g66-spectator-gillard]]",
        "## Billy Hughes, the Other Welsh Prime Minister",
        "Billy Hughes was born in London in 1862, the only child of Welsh parents, William and Jane Hughes. After his mother died he was sent, at the age of seven, to live with his Aunt Mary in Llandudno, where he went to the Ffordd Cwlach primary school; the old school is now a private house with a sign to mark it.[[cite:f18b-nation-hughes,g51-bbc-bhughes]]",
        "In 1884 he emigrated to Australia. He worked on farms and as a labourer, became a trade union organiser, and after Labor’s victory of 1908 Andrew Fisher made him Attorney-General, an office he held through three Labor governments.[[cite:f18b-portrait-hughes]] He was Prime Minister from 1915 to 1923, and he sat in the federal parliament from 1901 to 1952, longer than anyone else. In 1916 he went to Britain to discuss the war. There he spoke Cymraeg with Lloyd George, who became Prime Minister of Britain that December.[[cite:f18b-nation-hughes]]",
        "Called the Little Digger for his leadership in the war, he took the salute at Sydney’s Anzac Day parade in a slouch hat given to him by veterans of Gallipoli. On 27 August 1921 he made his last visit to his boyhood home, Bryn Rosa, in Abbey Road, Llandudno, and on the same journey he unveiled the statue of Lloyd George on the Maes at Caernarfon.[[cite:f18b-nation-hughes]] He died at his home on 28 October 1952, just over a month after his ninetieth birthday, and was given a state funeral at St Andrew’s Cathedral, Sydney.[[cite:f18b-portrait-hughes]] After his death a chair was kept for him in the Commonwealth Bank, with his hat upon it, until 1974, and in 1972 his face appeared on an Australian stamp.[[cite:f18b-nation-hughes]]",
        "## Honours and New Work",
        "Long after Hughes, a girl born in Barry followed him to the head of the Australian government, and her work was honoured at home: in 2017 she was made a Companion of the Order of Australia.[[cite:g66-moad-gillard]]",
        "When she lost the leadership of her party in June 2013, Kevin Rudd praised her as a woman of extraordinary intelligence, with great strength and energy, who had achieved much in a minority government, and she said that leading the party and the country had been ‘a privilege’.[[cite:g66-bbc-gillard-2013]]",
        "In May 2020 she was appointed to chair the Wellcome Trust from April 2021, succeeding Baroness Manningham-Buller, while she went on chairing the Global Partnership for Education, as she had done since February 2014.[[cite:g66-legalwales-gillard,g66-wellcome-gillard]]",
        "So the daughter of a bright boy from a mining family of Cwmgwrach, who shared her father’s hero Aneurin Bevan, stands beside the boy from Llandudno as one of the two Prime Ministers of Australia whom Wales can call its own.",
    ],
    cy=[
        "## Cymraes o’i geni",
        "Nid anghofiodd Cymru y ferch a adawodd y Barri yn bedair oed. Gwnaeth Prifysgol Aberystwyth hi’n Gymrawd, ac wrth ei hanrhydeddu galwodd hi’n ‘Gymraes o’i geni ac yn Awstraliad o’i magwraeth’. Cofiodd i’w llywodraeth, yn ei thair blynedd yn Brif Weinidog, ddiwygio addysg, gwella gofal iechyd ac ehangu mynediad i’r rhyngrwyd yn fawr.[[cite:g66-aber-gillard]]",
        "Gwelodd awduron ym Mhrydain y gwreiddiau Cymreig yn ei gwleidyddiaeth hefyd. Ysgrifennodd y Spectator mai hen sosialaeth De Cymru a’i gwnaeth yr hyn ydyw, a bod seithfed Prif Weinidog ar hugain Awstralia, fel Billy Hughes o’i blaen, yn Gymraes.[[cite:g66-spectator-gillard]]",
        "## Billy Hughes, y Prif Weinidog Cymreig arall",
        "Ganed Billy Hughes yn Llundain yn 1862, unig blentyn i rieni Cymreig, William a Jane Hughes. Wedi marw ei fam anfonwyd ef, yn saith oed, i fyw gyda’i fodryb Mary yn Llandudno, lle’r aeth i ysgol gynradd Ffordd Cwlach; mae’r hen ysgol bellach yn dŷ preifat ag arwydd i’w nodi.[[cite:f18b-nation-hughes,g51-bbc-bhughes]]",
        "Yn 1884 ymfudodd i Awstralia. Gweithiodd ar ffermydd ac yn labrwr, daeth yn drefnydd undeb llafur, ac wedi buddugoliaeth Llafur yn 1908 gwnaeth Andrew Fisher ef yn Dwrnai Cyffredinol, swydd a ddaliodd drwy dair llywodraeth Lafur.[[cite:f18b-portrait-hughes]] Bu’n Brif Weinidog o 1915 hyd 1923, ac eisteddodd yn y senedd ffederal o 1901 hyd 1952, yn hwy na neb arall. Yn 1916 aeth i Brydain i drafod y rhyfel. Yno siaradodd Gymraeg â Lloyd George, a ddaeth yn Brif Weinidog Prydain ym mis Rhagfyr y flwyddyn honno.[[cite:f18b-nation-hughes]]",
        "Galwyd ef y Little Digger am ei arweiniad yn y rhyfel, a chymerai’r saliwt ym mharêd Dydd Anzac Sydney mewn het lipa a roddwyd iddo gan gyn-filwyr Gallipoli. Ar 27 Awst 1921 ymwelodd am y tro olaf â chartref ei fachgendod, Bryn Rosa, yn Abbey Road, Llandudno, ac ar yr un daith dadorchuddiodd gerflun Lloyd George ar y Maes yng Nghaernarfon.[[cite:f18b-nation-hughes]] Bu farw yn ei gartref ar 28 Hydref 1952, ychydig dros fis wedi ei ben-blwydd yn naw deg, a chafodd angladd gwladol yn Eglwys Gadeiriol Sant Andreas, Sydney.[[cite:f18b-portrait-hughes]] Wedi ei farw cadwyd cadair iddo yn y Commonwealth Bank, a’i het arni, hyd 1974, ac yn 1972 ymddangosodd ei wyneb ar stamp yn Awstralia.[[cite:f18b-nation-hughes]]",
        "## Anrhydeddau a gwaith newydd",
        "Ymhell ar ôl Hughes, dilynodd merch a aned yn y Barri ef i ben llywodraeth Awstralia, ac anrhydeddwyd ei gwaith gartref: yn 2017 fe’i gwnaed yn Gydymaith Urdd Awstralia.[[cite:g66-moad-gillard]]",
        "Pan gollodd arweinyddiaeth ei phlaid ym mis Mehefin 2013, canmolodd Kevin Rudd hi fel menyw o ddeallusrwydd eithriadol, â nerth ac egni mawr, a gyflawnodd lawer mewn llywodraeth leiafrifol, a dywedodd hithau i arwain y blaid a’r wlad fod yn ‘fraint’.[[cite:g66-bbc-gillard-2013]]",
        "Ym mis Mai 2020 fe’i penodwyd i gadeirio Ymddiriedolaeth Wellcome o fis Ebrill 2021, yn olynydd i’r Farwnes Manningham-Buller, a daliodd ati i gadeirio’r Bartneriaeth Fyd-eang dros Addysg, fel y gwnaethai ers mis Chwefror 2014.[[cite:g66-legalwales-gillard,g66-wellcome-gillard]]",
        "Felly saif merch y bachgen disglair o deulu glofaol Cwmgwrach, a rannai arwr ei thad, Aneurin Bevan, wrth ochr y bachgen o Landudno yn un o’r ddau Brif Weinidog ar Awstralia y gall Cymru eu galw’n eiddo iddi.",
    ],
)

# ---- Anarawd 894
_c("f21a-lloyd1-seisyllwg", _L1, "A History of Wales, vol. I, chapter VIII, pp. 257 and 266–267: Ceredigion and Ystrad Tywi", _LLOYD_BY,
   ("Ceredigion is always spoken of as a land of four cantrefs, but the well-known divisions were the ten commotes into "
    "which they were divided; Penweddig, the uppermost cantref, with the Ystwyth as its southern border, was a clearly "
    "defined and well-known area; the three cantrefs annexed by Seisyll were known together as Ystrad Tywi, a convenient "
    "geographical description which shows that the district had no ancient bond of union; Y Cantref Mawr was a broad "
    "upland bounded by the Tywi, the Teifi and the Gwili, with good land by the rivers but mostly dense scrub, cover for "
    "fugitives or irregular troops, and so a stronghold of Welsh independence after the coming of the Normans; it held "
    "seven commotes, Caeo in the upper Cothi valley forming its heart; Y Cantref Bychan lay between the Tywi and "
    "Brycheiniog, and Cantref Eginog was made up of the three commotes between the Tywi and the Tawe.",
    "Sonnir bob amser am Geredigion fel gwlad pedwar cantref, ond y rhaniadau adnabyddus oedd y deg cwmwd y rhannwyd hwy "
    "iddynt; roedd Penweddig, y cantref uchaf, ag Ystwyth yn ffin ddeheuol iddo, yn ardal glir ac adnabyddus; gelwid y tri "
    "chantref a gyfeddiannodd Seisyll gyda’i gilydd yn Ystrad Tywi, disgrifiad daearyddol hwylus sy’n dangos nad oedd gan "
    "yr ardal hen rwymyn undod; ucheldir eang oedd y Cantref Mawr rhwng Tywi, Teifi a Gwili, â thir da ger yr afonydd ond "
    "prysgwydd trwchus gan mwyaf, cysgod i ffoaduriaid neu filwyr afreolaidd, ac felly’n gadarnle annibyniaeth Gymreig "
    "wedi dyfodiad y Normaniaid; roedd ynddo saith cwmwd, a Chaeo yn nyffryn uchaf Cothi yn galon iddo; gorweddai’r "
    "Cantref Bychan rhwng Tywi a Brycheiniog, ac roedd Cantref Eginog yn cynnwys y tri chwmwd rhwng Tywi a Thawe."), _LLOYD1)
_c("f21a-lloyd1-danes", _L1, "A History of Wales, vol. I, chapter X, pp. 329–330: the Danish raids of 893–896", _LLOYD_BY,
   ("During most of 894 and 895 the Danes were busy near London; at the end of 895 they were again in the Severn valley, "
    "wintering at Quatbridge, not far from the modern Bridgnorth; from there came the last great raid, in the spring of "
    "896, which devastated the adjacent parts of Mercia and the Welsh districts of Brycheiniog, Gwent and Gwynllwg; in "
    "the summer the great confederacy was dissolved, the men of Deira and East Anglia going home and the wandering "
    "pirates turning once more to the Seine.",
    "Yn ystod y rhan fwyaf o 894 a 895 roedd y Daniaid yn brysur ger Llundain; ar ddiwedd 895 roeddynt eto yn nyffryn "
    "Hafren, yn gaeafu yn Quatbridge, heb fod ymhell o Bridgnorth heddiw; oddi yno daeth y cyrch mawr olaf, yng ngwanwyn "
    "896, a anrheithiodd y rhannau cyfagos o Fersia a thiroedd Cymreig Brycheiniog, Gwent a Gwynllŵg; yn yr haf "
    "chwalwyd y cynghrair mawr, aeth gwŷr Deifr ac East Anglia adref a throdd y môr-ladron crwydrol eto at afon Seine."), _LLOYD1)
_c("f21a-lloyd1-sons", _L1, "A History of Wales, vol. I, chapter X, pp. 326–327 and 332–333: the sons of Rhodri", _LLOYD_BY,
   ("Only three of the six sons of Rhodri, Anarawd, Cadell and Merfyn, are named in contemporary records; Jesus College "
    "MS 20 gives the other three as Aidan, Meurig and Morgant; Anarawd is described by an editor of Nennius writing in "
    "912 as ‘regis Moniae … qui regit modo regnum Wenedotiae’, king of Môn, who now rules the kingdom of Gwynedd; "
    "Merfyn died in 904, Cadell in 909 (or 910), Anarawd in 916; Idwal the Bald, son of Anarawd, then ruled Gwynedd, "
    "and Hywel and Clydog, the sons of Cadell, the south.",
    "Dim ond tri o chwe mab Rhodri, Anarawd, Cadell a Merfyn, a enwir mewn cofnodion cyfoes; rhydd Llawysgrif Coleg Iesu "
    "20 y tri arall fel Aidan, Meurig a Morgant; disgrifir Anarawd gan olygydd Nennius a ysgrifennai yn 912 fel ‘regis "
    "Moniae … qui regit modo regnum Wenedotiae’, brenin Môn, sydd yn awr yn llywodraethu teyrnas Gwynedd; bu farw Merfyn "
    "yn 904, Cadell yn 909 (neu 910), Anarawd yn 916; yna Idwal Foel fab Anarawd a lywodraethai Wynedd, a Hywel a Chlydog, "
    "meibion Cadell, y de."), _LLOYD1)

ADD["battle:anarawd894"] = dict(
    en=[
        "## The Lands of Seisyllwg",
        "To see what the raid of AD 894 struck at, it helps to look at the land itself. Ceredigion was always spoken of as a land of four cantrefs, but its well-known divisions were the ten commotes into which those cantrefs were split; only the northernmost cantref, Penweddig, bounded on the south by the Ystwyth, was a clearly marked and well-known area.[[cite:f21a-lloyd1-seisyllwg]]",
        "Ystrad Tywi, the three cantrefs Seisyll had joined to Ceredigion, was a name for the valley rather than an old kingdom, and Lloyd saw in it no ancient bond of union. Y Cantref Mawr, the Great Cantref, was a broad upland between the Tywi, the Teifi and the Gwili, with good land by the rivers but mostly covered with dense scrub, fine cover for fugitives, so that in later ages it became a stronghold of Welsh independence. It held seven commotes, with Caeo in the upper valley of the Cothi at its heart.[[cite:f21a-lloyd1-seisyllwg]]",
        "Y Cantref Bychan, the Little Cantref, lay between the Tywi and Brycheiniog, and Cantref Eginog took in the three commotes between the Tywi and the Tawe. These were the lands Anarawd laid waste, the inheritance that Cadell and his sons would hold.[[cite:f21a-lloyd1-seisyllwg]]",
        "## The Danes in the Severn Valley",
        "The danger that had brought English troops to Anarawd’s side did not pass at once. Through most of AD 894 and AD 895 the Danish army was busy near London, but at the end of AD 895 it was in the Severn valley again, wintering at Quatbridge, not far from the modern Bridgnorth.[[cite:f21a-lloyd1-danes]]",
        "From there, in the spring of AD 896, it made its last great raid, which laid waste the nearby parts of Mercia and the Welsh lands of Brycheiniog, Gwent and Gwynllwg. That summer the great league broke up; the men of Deira and East Anglia went home, and the wandering raiders turned once more to the Seine.[[cite:f21a-lloyd1-danes]]",
        "## King of Môn",
        "Anarawd lived on to rule for many years. A writer who edited the History of the Britons in AD 912 called him in Latin ‘regis Moniae … qui regit modo regnum Wenedotiae’, king of Môn, who now rules the kingdom of Gwynedd. Of Rhodri’s six sons only three, Anarawd, Cadell and Merfyn, are named in records of their own day; a later manuscript at Jesus College gives the other three as Aidan, Meurig and Morgant.[[cite:f21a-lloyd1-sons]]",
        "Merfyn died in AD 904, Cadell in AD 909 or 910, and Anarawd in AD 916. After them Idwal the Bald, son of Anarawd, ruled Gwynedd, and Hywel and Clydog, the sons of Cadell, ruled in the south. So, whatever passed between the brothers in AD 894, their sons between them held the north and the south of Wales.[[cite:f21a-lloyd1-sons]] Idwal became ruler of Gwynedd in AD 916, and after his death in 942 authority passed to his cousin Hywel; Idwal’s blood came down to the chief royal line of medieval Gwynedd through a younger son, Meurig.[[cite:pk-idwal-dwb]] Of all the rulers of medieval Wales, only Hywel was honoured by later ages with the name ‘the Good’, Hywel Dda, and so the grandsons of Rhodri gave Wales both its great line of kings and its lawgiver.[[cite:dn-lloyd1-hywel]]",
    ],
    cy=[
        "## Tiroedd Seisyllwg",
        "I weld beth a drawodd cyrch 894 OC, mae’n help edrych ar y wlad ei hun. Sonnid bob amser am Geredigion fel gwlad pedwar cantref, ond ei rhaniadau adnabyddus oedd y deg cwmwd y rhannwyd y cantrefi hynny iddynt; dim ond y cantref mwyaf gogleddol, Penweddig, ag Ystwyth yn ffin iddo i’r de, a oedd yn ardal glir ac adnabyddus.[[cite:f21a-lloyd1-seisyllwg]]",
        "Enw ar y dyffryn yn hytrach na hen deyrnas oedd Ystrad Tywi, y tri chantref a unodd Seisyll â Cheredigion, ac ni welai Lloyd ynddo hen rwymyn undod. Ucheldir eang oedd y Cantref Mawr rhwng Tywi, Teifi a Gwili, â thir da ger yr afonydd ond wedi’i orchuddio gan mwyaf â phrysgwydd trwchus, cysgod da i ffoaduriaid, fel y daeth mewn oesoedd diweddarach yn gadarnle annibyniaeth Gymreig. Roedd ynddo saith cwmwd, a Chaeo yn nyffryn uchaf Cothi yn galon iddo.[[cite:f21a-lloyd1-seisyllwg]]",
        "Gorweddai’r Cantref Bychan rhwng Tywi a Brycheiniog, ac roedd Cantref Eginog yn cynnwys y tri chwmwd rhwng Tywi a Thawe. Dyma’r tiroedd a anrheithiodd Anarawd, yr etifeddiaeth a ddaliai Cadell a’i feibion.[[cite:f21a-lloyd1-seisyllwg]]",
        "## Y Daniaid yn nyffryn Hafren",
        "Ni chiliodd y perygl a ddaeth â milwyr Seisnig at ochr Anarawd ar unwaith. Drwy’r rhan fwyaf o 894 OC a 895 OC roedd byddin y Daniaid yn brysur ger Llundain, ond ar ddiwedd 895 OC roedd yn nyffryn Hafren eto, yn gaeafu yn Quatbridge, heb fod ymhell o Bridgnorth heddiw.[[cite:f21a-lloyd1-danes]]",
        "Oddi yno, yng ngwanwyn 896 OC, gwnaeth ei chyrch mawr olaf, a anrheithiodd y rhannau cyfagos o Fersia a thiroedd Cymreig Brycheiniog, Gwent a Gwynllŵg. Yr haf hwnnw chwalodd y cynghrair mawr; aeth gwŷr Deifr ac East Anglia adref, a throdd yr ysbeilwyr crwydrol eto at afon Seine.[[cite:f21a-lloyd1-danes]]",
        "## Brenin Môn",
        "Bu Anarawd fyw i lywodraethu am flynyddoedd lawer. Galwodd awdur a olygodd Hanes y Brytaniaid yn 912 OC ef yn Lladin yn ‘regis Moniae … qui regit modo regnum Wenedotiae’, brenin Môn, sydd yn awr yn llywodraethu teyrnas Gwynedd. O chwe mab Rhodri dim ond tri, Anarawd, Cadell a Merfyn, a enwir mewn cofnodion o’u dydd eu hunain; rhydd llawysgrif ddiweddarach yng Ngholeg Iesu y tri arall fel Aidan, Meurig a Morgant.[[cite:f21a-lloyd1-sons]]",
        "Bu farw Merfyn yn 904 OC, Cadell yn 909 neu 910 OC, ac Anarawd yn 916 OC. Ar eu hôl llywodraethai Idwal Foel, mab Anarawd, Wynedd, a Hywel a Chlydog, meibion Cadell, y de. Felly, beth bynnag a fu rhwng y brodyr yn 894 OC, daliai eu meibion rhyngddynt ogledd a de Cymru.[[cite:f21a-lloyd1-sons]] Daeth Idwal yn rheolwr Gwynedd yn 916 OC, ac wedi ei farw yn 942 aeth yr awdurdod i’w gefnder Hywel; daeth gwaed Idwal i lawr i brif linach frenhinol Gwynedd yr Oesoedd Canol drwy fab iau, Meurig.[[cite:pk-idwal-dwb]] O holl reolwyr Cymru’r Oesoedd Canol, dim ond Hywel a anrhydeddwyd gan oesoedd diweddarach â’r enw ‘Da’, Hywel Dda, ac felly rhoes wyrion Rhodri i Gymru ei llinach fawr o frenhinoedd a’i deddfwr hefyd.[[cite:dn-lloyd1-hywel]]",
    ],
)

# ---- Guto'r Glyn
ADD["person:guto-r-glyn"] = dict(
    en=[
        "## Raglan, the Vineyard of the Nation",
        "Of all the houses Guto visited, none meant more to him than Raglan. In the years 1439 to 1445 he praised Sir William ap Thomas there as ‘Cymru walch, Cymro o Went’, the hawk of Wales, a Welshman of Gwent, and sang of his court: ‘Uchel yw’r llys uwchlaw’r llaill, / A’ch tŵr uwch y tai eraill’, the court rising above any other and the tower above the other buildings.[[cite:rg-gg19]]",
        "Before Sir William’s son, William Herbert, Guto held a bardic debate at Raglan with Hywel Dafi. Hywel would stay at Raglan as a kind of court poet; Guto held that a true poet travels from house to house. Raglan, he said, was as good as a mine whose precious metal the poet need not dig for, and he went there at the festivals.[[cite:rg-gg20]]",
        "When Herbert fell in 1469, Guto made what is probably his most famous and most moving poem, the elegy: ‘Gwinllan fu Raglan i’r iaith, / Gwae ni wŷl ei gwin eilwaith!’, Raglan was a vineyard for the nation, woe to him who shall never see its wine again. ‘Iarll oedd, Cymru oll eiddo’, he was an earl, and all Wales was his.[[cite:rg-gg24,gl-herbert-dwb]]",
        "## The Bull of the Mortimers",
        "Guto sang to the king as well. In a poem urging Edward IV to restore order in Wales he called him ‘the great bull of the Mortimers’, and reminded him of his Welsh blood, for Edward’s grandmother, Anne Mortimer, came down from Gwladus Ddu, daughter of Llywelyn the Great: ‘A Gwladus Du galw dy stil’.[[cite:fin1-guto-wars]]",
        "He remembered his own soldiering in the same proud way. In a poem to Sieffrai Cyffin of Oswestry and his wife Siân he likened himself to Hywel of the Axe, who was given one dish at Windsor and another for his great axe: ‘Fal Hywel yn rhyfelu, / Felly ’dd wyf, â’r fwyall ddu’, like Hywel waging war with the black axe, so am I.[[cite:b3h-gutorglyn-axe]]",
        "## Slates and the Sea",
        "Guto’s poems are full of the life of his Wales. In one he asked Rhisiart Cyffin, dean of Bangor, for roof slates quarried near the river Ogwen, on behalf of Sir Gruffudd ab Einion of Henllan near Denbigh, who wanted slates instead of thatch because ‘stones last better’. He called them ‘Gwynedd’s stones, a rock’s grey mantle’ and ‘jewels from the slope’, and the slates went by sea from Aberogwen along the coast to the mouth of the Clwyd.[[cite:g13-guto-slate]]",
        "In a poem to Rhys, abbot of Ystrad Fflur, he recalled the old sorrow of the coast of Ceredigion: ‘Cwynfan Gwyddno Garanir / Y troes Duw’r môr tros ei dir’, the lament of Gwyddno Garanhir when God rolled the sea over his land.[[cite:f21a-wcd-gwyddno]]",
        "At the last he came to Valle Crucis, the abbey that Madog ap Gruffudd, king of Powys Fadog, had founded in 1201. Guto, Lewys Môn and Gutun Owain are among the famous poets linked with the house, and there the soldier-poet who had sung all Wales, from Raglan to Gwynedd, ended his days near the valley that gave him his name.[[cite:g70-cadw-lb-vallecrucis]]",
    ],
    cy=[
        "## Rhaglan, gwinllan y genedl",
        "O’r holl dai yr ymwelai Guto â hwy, nid oedd yr un yn golygu mwy iddo na Rhaglan. Yn y blynyddoedd 1439 hyd 1445 canmolodd Syr Wiliam ap Tomas yno fel ‘Cymru walch, Cymro o Went’, a chanodd i’w lys: ‘Uchel yw’r llys uwchlaw’r llaill, / A’ch tŵr uwch y tai eraill’.[[cite:rg-gg19]]",
        "Gerbron mab Syr Wiliam, Wiliam Herbert, cynhaliodd Guto ymryson barddol yn Rhaglan â Hywel Dafi. Arhosai Hywel yn Rhaglan fel rhyw fath o fardd llys; daliai Guto fod gwir fardd yn teithio o dŷ i dŷ. Roedd Rhaglan, meddai, cystal â mwynglawdd nad oes rhaid i’r bardd gloddio am ei fetel gwerthfawr, ac âi yno ar y gwyliau.[[cite:rg-gg20]]",
        "Pan syrthiodd Herbert yn 1469, lluniodd Guto yr hyn sydd, mae’n debyg, ei gerdd enwocaf a mwyaf teimladwy, y farwnad: ‘Gwinllan fu Raglan i’r iaith, / Gwae ni wŷl ei gwin eilwaith!’ ‘Iarll oedd, Cymru oll eiddo’.[[cite:rg-gg24,gl-herbert-dwb]]",
        "## Tarw’r Mortimeriaid",
        "Canodd Guto i’r brenin hefyd. Mewn cerdd yn annog Edward IV i adfer trefn yng Nghymru galwodd ef yn darw mawr y Mortimeriaid, a’i atgoffa o’i waed Cymreig, oherwydd disgynnai nain Edward, Anne Mortimer, o Wladus Ddu, merch Llywelyn Fawr: ‘A Gwladus Du galw dy stil’.[[cite:fin1-guto-wars]]",
        "Cofiai ei filwriaeth ei hun yn yr un modd balch. Mewn cerdd i Sieffrai Cyffin o Groesoswallt a’i wraig Siân cymharodd ei hun â Hywel y Fwyall, a gafodd un saig yn Windsor ac un arall i’w fwyall fawr: ‘Fal Hywel yn rhyfelu, / Felly ’dd wyf, â’r fwyall ddu’.[[cite:b3h-gutorglyn-axe]]",
        "## Llechi a’r môr",
        "Mae cerddi Guto’n llawn o fywyd ei Gymru. Mewn un gofynnodd i Risiart Cyffin, deon Bangor, am lechi to a gloddiwyd ger afon Ogwen, ar ran Syr Gruffudd ab Einion o Henllan ger Dinbych, a fynnai lechi yn lle gwellt am fod cerrig yn para’n well. Galwodd hwy’n feini Gwynedd, yn fantell lwyd y graig ac yn emau o’r llethr, ac aeth y llechi ar y môr o Aberogwen ar hyd yr arfordir i aber Clwyd.[[cite:g13-guto-slate]]",
        "Mewn cerdd i Rys, abad Ystrad Fflur, cofiodd hen alar arfordir Ceredigion: ‘Cwynfan Gwyddno Garanir / Y troes Duw’r môr tros ei dir’.[[cite:f21a-wcd-gwyddno]]",
        "Yn y diwedd daeth i Lyn y Groes, yr abaty a sefydlodd Madog ap Gruffudd, brenin Powys Fadog, yn 1201. Mae Guto, Lewys Môn a Gutun Owain ymhlith y beirdd enwog a gysylltir â’r tŷ, ac yno y gorffennodd y milwr-fardd a ganodd i Gymru gyfan, o Raglan i Wynedd, ei ddyddiau ger y dyffryn a roes iddo’i enw.[[cite:g70-cadw-lb-vallecrucis]]",
    ],
)

# ---- Maen Ceti
_c("f21a-lewis-llanrhidian", _LEWIS_S, "Llanrhidian, in A Topographical Dictionary of Wales (Llanlluan – Llanrhwydrus)", _LEWIS_BY,
   ("On the summit of Cefn Bryn is a large cromlech called Arthur’s Stone, which Camden and others describe as of a stone "
    "found nowhere else in the district, but which is the common pudding-stone, or millstone grit, of the country; almost "
    "within living memory a huge fragment, broken off with great labour by wedges for a millstone, proved unfit because "
    "of the cavities left by the pebbles falling out; by some accounts it was only partly broken by wedges and fell where "
    "it lies after a severe frost and rapid thaw; the covering stone is fourteen feet long and six and a half feet at its "
    "greatest breadth, resting on several supporters for which the earth was dug away; a supposed miraculous well beneath "
    "it, said to ebb and flow with the sea, is only rainwater in the hollow made for the supporters, often dry in hot "
    "summers; the cromlech is thought to be named in the triads as one of the three great labours; Holy Well on Cefn "
    "Bryn was visited on Sunday evenings in summer by numbers of people, who drank the water and threw in a pin.",
    "Ar gopa Cefn Bryn mae cromlech fawr a elwir Arthur’s Stone, a ddisgrifia Camden ac eraill fel carreg na cheir mo’i "
    "bath yn yr ardal, ond sy’n garreg bwdin gyffredin, neu grut melinfaen, y wlad; bron o fewn cof roedd darn anferth, a "
    "dorrwyd â llafur mawr â lletemau i wneud maen melin, yn anaddas am fod y cerrig mân yn syrthio allan gan adael tyllau; "
    "yn ôl rhai roedd y lletemau wedi’i hanner hollti yn unig, a syrthiodd lle mae wedi rhew caled a dadmer sydyn; mae’r "
    "maen gorchudd yn bedair troedfedd ar ddeg o hyd a chwe throedfedd a hanner ar ei letaf, yn gorffwys ar sawl cynhaliwr "
    "y cloddiwyd y ddaear ar eu cyfer; nid yw’r ffynnon wyrthiol dybiedig oddi tani, y dywedid ei bod yn trai a llanw "
    "gyda’r môr, ond dŵr glaw yn y pant a wnaed i’r cynhalwyr, yn aml yn sych mewn hafau poeth; credir mai at y gromlech y "
    "cyfeiria’r trioedd fel un o’r tri champ mawr; ymwelai llawer â Holy Well ar Gefn Bryn ar nosweithiau Sul yn yr haf, i "
    "yfed y dŵr a thaflu pin i mewn."),
   _BHO + "pp75-85")
_c("f21a-lbs-maenceti", _LBS_S, "The Lives of the British Saints, vol. II: S. Cenydd and S. David (from the Iolo manuscripts)", _LBS_BY,
   ("Of the Maen Cetti on Cefn y Bryn in Gower, split by the sword of S. David, the Iolo MSS relate: ‘There is a church "
    "near, called Llanddewi, where they say the Saint was confessor, before he was consecrated bishop; and it is the "
    "oldest church in Gower. When, moreover, he became a bishop in Caerleon on Usk, he placed a man named Cenydd ab "
    "Aneurin ab y Caw in his stead at Llanddewi, and that Cenydd erected a church called Llangennydd’; and again, Maen "
    "Cetti ‘was, according to ancient tradition, worshipped by the pagans; but Dewi split it with a sword, in proof that "
    "it was not divine; and he commanded a well to spring from under it, which flowed accordingly’.",
    "Am Faen Ceti ar Gefn y Bryn yng Ngŵyr, a holltwyd gan gleddyf Dewi Sant, dywed Llawysgrifau Iolo fod eglwys gerllaw a "
    "elwir Llanddewi, lle dywedant y bu’r Sant yn gyffeswr cyn ei gysegru’n esgob, ac mai hi yw’r eglwys hynaf yng Ngŵyr; "
    "a phan ddaeth yn esgob yng Nghaerllion ar Wysg, gosododd ŵr o’r enw Cenydd ab Aneurin ab y Caw yn ei le yn Llanddewi, "
    "a chododd Cenydd eglwys a elwir Llangennydd; a thrachefn, yn ôl hen draddodiad, addolid Maen Ceti gan y paganiaid, "
    "ond holltodd Dewi ef â chleddyf i brofi nad oedd yn ddwyfol, a gorchymyn i ffynnon darddu oddi tano, a llifodd."),
   "https://archive.org/details/livesofbritishsa02bariuoft")

ADD["place:maenceti"] = dict(
    en=[
        "## The Stone That Would Not Be a Millstone",
        "Samuel Lewis, writing in 1849, described the great stone on the summit of Cefn Bryn with care. Camden and other writers had said that it was of a stone found nowhere else in the district, but Lewis showed that it was the common pudding-stone, or millstone grit, of the country. Its covering stone, he wrote, was fourteen feet long and six and a half feet at its broadest, resting on several supporters for which the earth had been dug away.[[cite:f21a-lewis-llanrhidian]] He wrote of it under Llanrhidian, a Gower parish of 1,760 people with a church of St Illtud and the ruins of Weobley Castle by the estuary. On the hill just above the village he noted an earthwork called Cil Ifor, ‘Ifor’s retreat’, thought to have been raised by Ifor ap Cadifor about 1110 in his wars with the English.[[cite:f16b-lewis-llanrhidian]]",
        "Almost within living memory, Lewis was told, a huge piece had been broken off with great labour, by wedges, to make a millstone, but it was useless, because the pebbles fell out of its face and left it full of holes. By other accounts the wedges only partly split it, and it fell where it now lies after a hard frost and a sudden thaw.[[cite:f21a-lewis-llanrhidian]]",
        "## The Well Beneath the Stone",
        "A well beneath the cromlech was said to ebb and flow with the sea. Lewis thought it nothing more than rainwater gathered in the hollow dug for the supporters, rising and falling with the weather and often dry in a hot summer.[[cite:f21a-lewis-llanrhidian]]",
        "The Iolo manuscripts tell how the well came to be. By an old tradition, they say, the stone had once been honoured as divine, but Dewi split it with a sword, in proof that it was not, and commanded a well to spring from beneath it, and it flowed. Near it stood a church called Llanddewi, the oldest church in Gower, where the saint was said to have been confessor before he became a bishop; and when he was made bishop at Caerleon he left Cenydd ab Aneurin in his place, and Cenydd built the church of Llangennydd.[[cite:f21a-lbs-maenceti]]",
        "Cefn Bryn had its holy well too. In former times many people climbed to Holy Well on the mountain on Sunday evenings in summer, drank its water, and by an old custom threw in a pin.[[cite:f21a-lewis-llanrhidian]]",
        "## Facing the Sky",
        "Many of the tombs of the first farmers in the south were built to face the sky. A survey of eleven chambered tombs in Glamorgan and Gwent found that six face sunrise points, most of them near the spring and autumn, and that the builders avoided the western half of the horizon. For Maen Ceti, and for three others, no target was found.[[cite:sn-powell]]",
        "So the great stone keeps some of its secrets. It is a boulder that was never moved, raised where it lay, split by frost or by Dewi’s sword, remembered in the triads as one of the mighty feats of the isle of Britain, and still the crown of Cefn Bryn.",
    ],
    cy=[
        "## Y maen na fynnai fod yn faen melin",
        "Disgrifiodd Samuel Lewis, yn ysgrifennu yn 1849, y maen mawr ar gopa Cefn Bryn yn ofalus. Roedd Camden ac awduron eraill wedi dweud ei fod o garreg na cheid mo’i bath yn unman arall yn yr ardal, ond dangosodd Lewis mai carreg bwdin gyffredin, neu grut melinfaen, y wlad ydoedd. Roedd ei faen gorchudd, meddai, yn bedair troedfedd ar ddeg o hyd a chwe throedfedd a hanner ar ei letaf, yn gorffwys ar sawl cynhaliwr y cloddiwyd y ddaear ymaith ar eu cyfer.[[cite:f21a-lewis-llanrhidian]] Ysgrifennodd amdano dan Lanrhidian, plwyf yng Ngŵyr o 1,760 o bobl ag eglwys Illtud Sant ac adfeilion Castell Weble ger yr aber. Ar y bryn ychydig uwchben y pentref nododd wrthglawdd o’r enw Cil Ifor, sef encil Ifor, y credid i Ifor ap Cadifor ei godi tua 1110 yn ei ryfeloedd yn erbyn y Saeson.[[cite:f16b-lewis-llanrhidian]]",
        "Bron o fewn cof, dywedwyd wrth Lewis, torrwyd darn anferth i ffwrdd â llafur mawr, â lletemau, i wneud maen melin, ond roedd yn ddiwerth, am fod y cerrig mân yn syrthio o’i wyneb gan ei adael yn llawn tyllau. Yn ôl hanesion eraill dim ond hanner ei hollti a wnaeth y lletemau, a syrthiodd lle mae’n awr wedi rhew caled a dadmer sydyn.[[cite:f21a-lewis-llanrhidian]]",
        "## Y ffynnon dan y maen",
        "Dywedid bod ffynnon dan y gromlech yn trai a llanw gyda’r môr. Credai Lewis nad oedd yn ddim ond dŵr glaw wedi casglu yn y pant a gloddiwyd i’r cynhalwyr, yn codi a gostwng gyda’r tywydd ac yn aml yn sych mewn haf poeth.[[cite:f21a-lewis-llanrhidian]]",
        "Mae Llawysgrifau Iolo yn adrodd sut y daeth y ffynnon. Yn ôl hen draddodiad, meddant, bu’r maen unwaith yn cael ei barchu fel peth dwyfol, ond holltodd Dewi ef â chleddyf, i brofi nad oedd, a gorchymyn i ffynnon darddu oddi tano, a llifodd. Gerllaw safai eglwys o’r enw Llanddewi, yr eglwys hynaf yng Ngŵyr, lle dywedid y bu’r sant yn gyffeswr cyn iddo ddod yn esgob; a phan wnaed ef yn esgob yng Nghaerllion gadawodd Genydd ab Aneurin yn ei le, a chododd Cenydd eglwys Llangennydd.[[cite:f21a-lbs-maenceti]]",
        "Roedd gan Gefn Bryn ei ffynnon sanctaidd hefyd. Gynt dringai llawer o bobl i Holy Well ar y mynydd ar nosweithiau Sul yn yr haf, yfed ei dŵr, a thaflu pin i mewn yn ôl hen arfer.[[cite:f21a-lewis-llanrhidian]]",
        "## Yn wynebu’r wybren",
        "Codwyd llawer o feddrodau’r ffermwyr cyntaf yn y de i wynebu’r wybren. Cafodd arolwg o un ar ddeg o feddrodau siambr ym Morgannwg a Gwent fod chwech yn wynebu mannau codiad haul, y rhan fwyaf ger y gwanwyn a’r hydref, a bod yr adeiladwyr yn osgoi hanner gorllewinol y gorwel. I Faen Ceti, ac i dri arall, ni chafwyd targed.[[cite:sn-powell]]",
        "Felly mae’r maen mawr yn cadw rhai o’i gyfrinachau. Clogfaen ydyw na symudwyd erioed, a godwyd lle gorweddai, a holltwyd gan rew neu gan gleddyf Dewi, a gofir yn y trioedd fel un o gampau mawr Ynys Prydain, ac sy’n goron ar Gefn Bryn o hyd.",
    ],
)

# ---- Dolforwyn
_c("f21a-lloyd1-cydewain", _L1, "A History of Wales, vol. I, chapter VIII, p. 249: Cydewain", _LLOYD_BY,
   ("In the cantref of Cydewain, which lay between the Rhiw and the Severn, was the church of Aberriw (now Berriew), "
    "where St Beuno fled from before the invading English, and the fortified steep of Dolforwyn, held by some to have "
    "witnessed the drowning of Sabrina, whose story Geoffrey of Monmouth told.",
    "Yng nghantref Cydewain, rhwng Rhiw a Hafren, roedd eglwys Aberriw, lle ffodd Beuno Sant o flaen y Saeson a oresgynnai, "
    "a llethr caerog Dolforwyn, y tybiai rhai iddo weld boddi Hafren, y rhoes Sieffre o Fynwy ei stori."), _LLOYD1)
_c("f21a-lloyd2-kerry", _L2, "A History of Wales, vol. II, chapter XX, notes on Kerry and Cydewain", _LLOYD_BY,
   ("Llywelyn had probably taken possession of Cydewain on the death of Owain ap Maredudd in 1261; Kerry and Cydewain, "
    "originally in no way connected and until 1849 in different dioceses, came into his hands about 1262 and were "
    "thereafter usually coupled together in royal grants.",
    "Mae’n debyg i Lywelyn feddiannu Cydewain pan fu farw Owain ap Maredudd yn 1261; daeth Ceri a Chydewain, nad oedd "
    "cysylltiad rhyngddynt yn wreiddiol ac a fu mewn esgobaethau gwahanol hyd 1849, i’w ddwylo tua 1262, ac wedyn fe’u "
    "cyplysid fel arfer mewn grantiau brenhinol."), _LLOYD2)
_c("f21a-geof-sabrina", ("Geoffrey of Monmouth", "Sieffre o Fynwy"), "Histories of the Kings of Britain, book II, chapter 5",
   ("Geoffrey of Monmouth, translated by Sebastian Evans (Temple Classics, 1904)",
    "Sieffre o Fynwy, cyfieithiad Sebastian Evans (Temple Classics, 1904)"),
   ("Estrildis and Sabrina her daughter were flung into the river now called Severn, and an edict went out through all "
    "Britain that the river should be called by the damsel’s name, ‘whereby it cometh to pass that even unto this day "
    "the river in the British tongue is called Sabren, which by corruption in other speech is called Severn’.",
    "Taflwyd Estrildis a Sabrina ei merch i’r afon a elwir yn awr yn Hafren, ac aeth gorchymyn drwy Brydain gyfan fod yr "
    "afon i’w galw ar enw’r llances, fel mai Sabren y gelwir yr afon yn iaith y Brytaniaid hyd heddiw, a Severn trwy "
    "lygriad mewn iaith arall."),
   "https://archive.org/details/geoffreyofmonmou00geofuoft")
_c("f21a-morris-dolforwyn", _MORRIS_S, "The Welsh Wars of Edward I, chapter on the settlement after 1277, pp. 146–147", _MORRIS_BY,
   ("On the central march Roger de Mortimer held four castles, Radnor, Cefnllys, Dinbod and Dolforwyn, the last restored "
    "to him by the king; Mortimer had lost Builth, castle and lands, to Llywelyn long before, the Earl of Lincoln had "
    "reoccupied the site with his paid forces, and the crown claimed and kept it, restoring Dolforwyn probably by way of "
    "recompense; as Llywelyn had destroyed the old castle, an entirely new one had to be built from the foundations, the "
    "work beginning in 1277 under Hywel ap Meurig.",
    "Ar y Mers canol daliai Roger de Mortimer bedwar castell, Maesyfed, Cefnllys, Dinbod a Dolforwyn, a’r olaf wedi’i "
    "adfer iddo gan y brenin; collasai Mortimer Lanfair-ym-Muallt, castell a thiroedd, i Lywelyn ymhell cyn hynny, "
    "ailfeddiannodd Iarll Lincoln y safle â’i luoedd cyflog, a hawliodd y goron ef a’i gadw, gan adfer Dolforwyn, mae’n "
    "debyg, yn iawndal; gan fod Llywelyn wedi dinistrio’r hen gastell, bu’n rhaid codi un cwbl newydd o’i sylfeini, a "
    "dechreuodd y gwaith yn 1277 dan Hywel ap Meurig."), _MORRIS)

ADD["battle:dolforwyn1277"] = dict(
    en=[
        "## The Land of Cydewain",
        "Dolforwyn stood in the cantref of Cydewain, which lay between the Rhiw and the Severn. Its best-known church was Aberriw, now Berriew, where St Beuno was said to have fled before the invading English, and some writers placed at Dolforwyn, the Maiden’s Meadow, the drowning of the maiden Sabrina, whose story Geoffrey of Monmouth told.[[cite:f21a-lloyd1-cydewain]]",
        "In Geoffrey’s account Estrildis and her daughter Sabrina were thrown into the river now called the Severn, and an order went out through all Britain that the river should bear the maiden’s name, so that ‘even unto this day the river in the British tongue is called Sabren, which by corruption in other speech is called Severn’.[[cite:f21a-geof-sabrina]]",
        "Llywelyn had probably taken Cydewain into his own hands on the death of its lord, Owain ap Maredudd, in 1261. Kerry and Cydewain were at first quite separate, and until 1849 they lay in different dioceses, but once they came to Llywelyn, about 1262, they were usually joined together in royal grants.[[cite:f21a-lloyd2-kerry]]",
        "## Inside the Walls",
        "Within its walls Dolforwyn was a prince’s house as well as a fortress. Between the round tower at the east end and the rectangular keep at the west ran a long courtyard, divided by a deep ditch cut in the rock and crossed by a bridge of masonry, with ranges of rooms and an aisled hall, and a room at the south-west with two round ovens.[[cite:g05-cadw-dolforwyn]]",
        "The keep, on the highest part of the ridge, came first, probably built by Llywelyn between 1273 and 1277, and the round tower and the curtain walls followed quite quickly.[[cite:g05-cadw-dolforwyn]] The rock-cut ditch may have made two courts, each with its own great tower, as at Ewloe and Criccieth.[[cite:t3e-coflein-dolforwyn-plan]]",
        "In 1321–22 the castle was in the king’s hands and its contents were listed. By 1381 it was in poor repair, and by 1398 it was ‘ruinous and worth nothing’. The borough Llywelyn had founded beside it was moved away and replaced by Newtown.[[cite:t3e-coflein-dolforwyn-plan]] Lawrence Butler began to excavate the castle in 1981.[[cite:g06-cadw-lb-dolforwyn]]",
        "## A Castle for a Castle",
        "After 1277 the castle went back to Roger Mortimer, and J. E. Morris found the reason in the fate of Builth. Mortimer had lost Builth, castle and lands, to Llywelyn long before; the Earl of Lincoln’s paid troops took the site again in 1277, and the Crown kept it, giving Dolforwyn to Mortimer, probably by way of recompense.[[cite:f21a-morris-dolforwyn]]",
        "So Mortimer held four castles on the central March, Radnor, Cefnllys, Dinbod and Dolforwyn, while at Builth an entirely new castle had to be built from the foundations, because Llywelyn had destroyed the old one. The work began in 1277 under Hywel ap Meurig.[[cite:f21a-morris-dolforwyn]]",
        "Yet the ridge above Abermule still speaks for the prince who built there. When he was told to stop, Llywelyn answered that he did not need the king’s leave to build on his own land, and the walls he raised in the Maiden’s Meadow still stand as his answer.[[cite:g06-cadw-dolforwyn]]",
    ],
    cy=[
        "## Gwlad Cydewain",
        "Safai Dolforwyn yng nghantref Cydewain, a orweddai rhwng Rhiw a Hafren. Ei eglwys enwocaf oedd Aberriw, lle dywedid i Feuno Sant ffoi o flaen y Saeson a oresgynnai, a gosododd rhai awduron yn Nolforwyn, Dôl y Forwyn, foddi’r forwyn Hafren, y rhoes Sieffre o Fynwy ei stori.[[cite:f21a-lloyd1-cydewain]]",
        "Yn hanes Sieffre taflwyd Estrildis a’i merch Sabrina i’r afon a elwir yn awr yn Hafren, ac aeth gorchymyn drwy Brydain gyfan fod yr afon i ddwyn enw’r forwyn, fel mai Sabren y gelwir yr afon yn iaith y Brytaniaid hyd heddiw, a Severn trwy lygriad mewn iaith arall.[[cite:f21a-geof-sabrina]]",
        "Mae’n debyg i Lywelyn gymryd Cydewain i’w ddwylo ei hun pan fu farw ei harglwydd, Owain ap Maredudd, yn 1261. Roedd Ceri a Chydewain ar wahân yn llwyr ar y dechrau, a hyd 1849 gorweddent mewn esgobaethau gwahanol, ond wedi iddynt ddod i Lywelyn, tua 1262, fe’u cyplysid fel arfer mewn grantiau brenhinol.[[cite:f21a-lloyd2-kerry]]",
        "## Oddi mewn i’r muriau",
        "Oddi mewn i’w furiau roedd Dolforwyn yn llys tywysog yn ogystal â chaer. Rhwng y tŵr crwn yn y pen dwyreiniol a’r gorthwr petryal yn y gorllewin rhedai cwrt hir, wedi’i rannu gan ffos ddofn a naddwyd yn y graig a’i chroesi gan bont o waith maen, gyda rhesi o ystafelloedd a neuadd ag eiliau, ac ystafell yn y de-orllewin â dwy ffwrn gron.[[cite:g05-cadw-dolforwyn]]",
        "Daeth y gorthwr, ar ran uchaf y grib, yn gyntaf, wedi’i godi gan Lywelyn rhwng 1273 a 1277 mae’n debyg, a dilynodd y tŵr crwn a’r llenfuriau yn weddol fuan.[[cite:g05-cadw-dolforwyn]] Efallai i’r ffos yn y graig wneud dau gwrt, pob un â’i dŵr mawr ei hun, fel yn Ewlo a Chricieth.[[cite:t3e-coflein-dolforwyn-plan]]",
        "Yn 1321–22 roedd y castell yn nwylo’r brenin a rhestrwyd ei gynnwys. Erbyn 1381 roedd mewn cyflwr gwael, ac erbyn 1398 roedd yn adfail ac yn werth dim. Symudwyd y fwrdeistref a sefydlodd Llywelyn wrth ei ymyl a daeth y Drenewydd yn ei lle.[[cite:t3e-coflein-dolforwyn-plan]] Dechreuodd Lawrence Butler gloddio’r castell yn 1981.[[cite:g06-cadw-lb-dolforwyn]]",
        "## Castell am gastell",
        "Wedi 1277 aeth y castell yn ôl i Roger Mortimer, a chafodd J. E. Morris y rheswm yn hanes Llanfair-ym-Muallt. Collasai Mortimer Lanfair-ym-Muallt, castell a thiroedd, i Lywelyn ymhell cyn hynny; cipiodd milwyr cyflog Iarll Lincoln y safle eto yn 1277, a chadwodd y Goron ef, gan roi Dolforwyn i Mortimer, mae’n debyg yn iawndal.[[cite:f21a-morris-dolforwyn]]",
        "Felly daliai Mortimer bedwar castell ar y Mers canol, Maesyfed, Cefnllys, Dinbod a Dolforwyn, tra bu’n rhaid codi castell cwbl newydd o’i sylfeini yn Llanfair-ym-Muallt, am fod Llywelyn wedi dinistrio’r hen un. Dechreuodd y gwaith yn 1277 dan Hywel ap Meurig.[[cite:f21a-morris-dolforwyn]]",
        "Ac eto mae’r grib uwchben Aber-miwl yn dal i siarad dros y tywysog a adeiladodd yno. Pan ddywedwyd wrtho am roi’r gorau iddi, atebodd Llywelyn nad oedd arno angen caniatâd y brenin i adeiladu ar ei dir ei hun, ac mae’r muriau a gododd yn Nôl y Forwyn yn sefyll o hyd yn ateb iddo.[[cite:g06-cadw-dolforwyn]]",
    ],
)

# ---- Cewydd
_c("f21a-lewis-aberedw", _LEWIS_S, "Aberedw, in A Topographical Dictionary of Wales (Abbey – Aberfraw)", _LEWIS_BY,
   ("A parish in the union of Builth, Radnorshire, 5 miles south-east of Builth, with 345 inhabitants, named from its place "
    "at the mouth of the Edw, which empties into the Wye, the Wye here forming the boundary of Radnor and Brecknock; the "
    "churchyard is bounded by a steep precipice washed by the Edw, which winds through a narrow defile of rocks rising "
    "nearly 300 feet, of naked rock and green sward among hanging woods; among the rocks a rude cave about six feet "
    "square, called Llewelyn’s Cave, is said to have been used at times as an asylum by Llywelyn ap Gruffudd; a short "
    "distance north-west of the church, at the head of the dingle, Llywelyn had a castle, of which a fragment of a tower "
    "and part of a wall remain on the banks of the Wye; Mr Jones, the historian of Brecknockshire, says that in the war "
    "against Edward I Llywelyn marched to Aberedw, and rode from there towards Builth, ordering the shoes of his horse "
    "to be reversed, there being snow on the ground.",
    "Plwyf yn undeb Llanfair-ym-Muallt, Sir Faesyfed, 5 milltir i’r de-ddwyrain o Lanfair-ym-Muallt, â 345 o drigolion, a "
    "enwyd am ei fod yn aber Edw, sy’n llifo i Wy, ac Wy yma’n ffin rhwng Maesyfed a Brycheiniog; ffinnir y fynwent gan "
    "ddibyn serth a olchir gan Edw, sy’n ymdroelli drwy geunant cul o greigiau’n codi bron 300 troedfedd, o graig noeth a "
    "thywarch werdd ymysg coedydd crog; ymysg y creigiau dywedir y defnyddiwyd ogof arw tua chwe throedfedd sgwâr, a elwir "
    "Ogof Llywelyn, weithiau’n lloches gan Lywelyn ap Gruffudd; ychydig i’r gogledd-orllewin o’r eglwys, ym mhen y cwm, "
    "roedd gan Lywelyn gastell, a deil darn o dŵr a rhan o fur ar lan Wy; dywed Mr Jones, hanesydd Brycheiniog, i Lywelyn "
    "yn y rhyfel yn erbyn Edward I fynd i Aberedw, a marchogaeth oddi yno tua Llanfair-ym-Muallt, gan orchymyn troi "
    "pedolau ei farch o chwith, gan fod eira ar y ddaear."),
   _BHO + "pp1-12")
_c("f21a-lewis-disserth", _LEWIS_S, "Disserth (Diserth), in A Topographical Dictionary of Wales (Denio – Dolwyddelan)", _LEWIS_BY,
   ("A parish in the union of Builth, Radnorshire, 2½ miles north of Builth, with 627 inhabitants, on the banks of the "
    "Wye and crossed by the Ithon; a range of hills called Carneddau gives good pasturage to flocks of sheep whose wool is "
    "of very superior quality and highly esteemed; fairs were held on Howey Common before 11 February, 11 May and "
    "11 November, chiefly for live stock, but have fallen into disuse; the church, dedicated to St Cewydd, is a spacious "
    "and venerable structure of nave and chancel, sixty-three feet long and twenty-five broad, with a tower seventy feet "
    "high containing three bells, crowned with turrets, and whitewashed, so that it is a conspicuous object in the "
    "distant view.",
    "Plwyf yn undeb Llanfair-ym-Muallt, Sir Faesyfed, 2½ milltir i’r gogledd o Lanfair-ym-Muallt, â 627 o drigolion, ar "
    "lannau Gwy ac wedi’i groesi gan Ieithon; mae cadwyn o fryniau o’r enw Carneddau yn rhoi porfa dda i ddiadellau o "
    "ddefaid y mae eu gwlân o ansawdd rhagorol ac yn uchel ei barch; cynhelid ffeiriau ar Gomin Howey cyn 11 Chwefror, "
    "11 Mai ac 11 Tachwedd, yn bennaf ar gyfer da byw, ond darfuont; mae’r eglwys, a gysegrwyd i Gewydd Sant, yn adeilad "
    "eang a hybarch o gorff a changell, trigain a thair troedfedd o hyd a phump ar hugain o led, gyda thŵr saith deg "
    "troedfedd o uchder yn dal tair cloch, â thyredau ar ei ben, ac wedi’i wyngalchu, fel ei fod yn amlwg o bell."),
   _BHO + "pp304-317")

ADD["person:cewydd"] = dict(
    en=[
        "## Aberedw, by the Mouth of the Edw",
        "Cewydd’s two churches in Elfael stand in some of the loveliest country in Wales. Aberedw lies at the mouth of the little river Edw, which flows through the parish into the Wye, and the Wye here marks the bounds of Radnorshire and Brecknockshire. In 1849 the parish, five miles south-east of Builth, had 345 people (from the census of 1841), and Samuel Lewis found much to admire there: the churchyard bounded on one side by a steep drop to the Edw, and the river winding away through a narrow defile of rocks nearly three hundred feet high, of bare rock and green turf among hanging woods.[[cite:f21a-lewis-aberedw]]",
        "Among these rocks is a rough cave about six feet square called Llywelyn’s Cave, said to have been used at times as a refuge by Llywelyn ap Gruffudd. A short way north-west of the church, at the head of the dingle, Llywelyn had a castle, of which a fragment of a tower and part of a wall could still be seen on the banks of the Wye.[[cite:f21a-lewis-aberedw]]",
        "Mr Jones, the historian of Brecknockshire, told Lewis’s readers that in his war against Edward I the prince came to Aberedw, and that from there he rode towards Builth with the shoes of his horse turned backwards, because there was snow on the ground. So the church of the rain saint stands beside the last roads of the last prince of Wales.[[cite:f21a-lewis-aberedw]]",
        "## Diserth on the Ithon",
        "Cewydd’s other church in Radnorshire, Diserth, lies two and a half miles north of Builth, in a parish on the banks of the Wye and crossed by the Ithon. In 1841 it had 627 people, and the range of hills called Carneddau gave good pasture to flocks of sheep whose wool was highly prized.[[cite:f21a-lewis-disserth]]",
        "Lewis described the church of St Cewydd there as a spacious and venerable building of nave and chancel, sixty-three feet long and twenty-five broad, with a tower seventy feet high holding three bells, crowned with turrets and whitewashed, so that it could be seen from far away. Fairs were once held on Howey Common in February, May and November, chiefly for livestock, though by Lewis’s day they had fallen out of use.[[cite:f21a-lewis-disserth]]",
        "## The Land of Elfael",
        "Both of Cewydd’s churches here belong to the old land of Elfael, in the south of Radnorshire, a region of grassy highlands that the hills south of Aberedw divided into Uwch Mynydd and Is Mynydd. Its most famous church was Glascwm, one of the great churches of Dewi, believed to have been founded by the saint, where his portable bell, Bangu, was kept; Gwynfardd Brycheiniog called it ‘the church by the green hillside’.[[cite:f3b-lloyd1-gwy]]",
        "In that green upland, among the churches of Dewi and of Cewydd’s brother Meilig at Llowes, the name of the son of Caw lives on in church, farm and mountain track, and every July, when the rain comes, Wales has had reason to remember him.",
    ],
    cy=[
        "## Aberedw, wrth aber Edw",
        "Saif dwy eglwys Cewydd yn Elfael mewn peth o wlad harddaf Cymru. Gorwedd Aberedw yn aber afon fach Edw, sy’n llifo drwy’r plwyf i Wy, ac yma mae Gwy’n nodi ffin Sir Faesyfed a Sir Frycheiniog. Yn 1849 roedd gan y plwyf, bum milltir i’r de-ddwyrain o Lanfair-ym-Muallt, 345 o bobl (yn ôl cyfrifiad 1841), a chafodd Samuel Lewis lawer i’w edmygu yno: y fynwent wedi’i ffinio ar un ochr gan ddibyn serth i Edw, a’r afon yn ymdroelli drwy geunant cul o greigiau bron dri chan troedfedd o uchder, o graig noeth a thywarch werdd ymysg coedydd crog.[[cite:f21a-lewis-aberedw]]",
        "Ymysg y creigiau hyn mae ogof arw tua chwe throedfedd sgwâr o’r enw Ogof Llywelyn, y dywedir i Lywelyn ap Gruffudd ei defnyddio weithiau’n lloches. Ychydig i’r gogledd-orllewin o’r eglwys, ym mhen y cwm, roedd gan Lywelyn gastell, a gellid gweld darn o dŵr a rhan o fur ohono o hyd ar lannau Gwy.[[cite:f21a-lewis-aberedw]]",
        "Dywedodd Mr Jones, hanesydd Brycheiniog, wrth ddarllenwyr Lewis i’r tywysog, yn ei ryfel yn erbyn Edward I, ddod i Aberedw, ac iddo farchogaeth oddi yno tua Llanfair-ym-Muallt â phedolau ei farch wedi’u troi o chwith, am fod eira ar y ddaear. Felly saif eglwys sant y glaw wrth ffyrdd olaf tywysog olaf Cymru.[[cite:f21a-lewis-aberedw]]",
        "## Diserth ar Ieithon",
        "Gorwedd eglwys arall Cewydd yn Sir Faesyfed, Diserth, ddwy filltir a hanner i’r gogledd o Lanfair-ym-Muallt, mewn plwyf ar lannau Gwy a groesir gan Ieithon. Yn 1841 roedd ynddo 627 o bobl, a rhoddai’r gadwyn o fryniau o’r enw Carneddau borfa dda i ddiadellau o ddefaid yr oedd galw mawr am eu gwlân.[[cite:f21a-lewis-disserth]]",
        "Disgrifiodd Lewis eglwys Cewydd Sant yno fel adeilad eang a hybarch o gorff a changell, trigain a thair troedfedd o hyd a phump ar hugain o led, gyda thŵr saith deg troedfedd o uchder yn dal tair cloch, â thyredau ar ei ben ac wedi’i wyngalchu, fel y gellid ei weld o bell. Cynhelid ffeiriau gynt ar Gomin Howey ym mis Chwefror, Mai a Thachwedd, yn bennaf ar gyfer da byw, er eu bod wedi darfod erbyn dyddiau Lewis.[[cite:f21a-lewis-disserth]]",
        "## Gwlad Elfael",
        "Perthyn dwy eglwys Cewydd yma i hen wlad Elfael, yn ne Sir Faesyfed, ardal o ucheldiroedd glaswelltog a rannwyd gan y bryniau i’r de o Aberedw yn Uwch Mynydd ac Is Mynydd. Ei heglwys enwocaf oedd Glasgwm, un o eglwysi mawr Dewi, y credid mai’r sant a’i sefydlodd, lle cedwid ei gloch gludadwy, Bangu; galwodd Gwynfardd Brycheiniog hi’n eglwys wrth y llethr glas.[[cite:f3b-lloyd1-gwy]]",
        "Yn yr ucheldir glas hwnnw, ymysg eglwysi Dewi a Meilig, brawd Cewydd, yn Llowes, mae enw mab Caw yn byw mewn eglwys, fferm a llwybr mynydd, a phob mis Gorffennaf, pan ddaw’r glaw, bu gan Gymru reswm i’w gofio.",
    ],
)

# ---- Caerleon
_c("f21a-gerald-caerleon", ("Gerald of Wales", "Gerallt Gymro"), "The Itinerary through Wales, book I, chapter V: Usk and Caerleon",
   ("Giraldus Cambrensis, The Itinerary through Wales, translated by Sir Richard Colt Hoare (Everyman edition)",
    "Gerallt Gymro, The Itinerary through Wales, cyfieithiad Syr Richard Colt Hoare (argraffiad Everyman)"),
   ("Caerleon means the city of Legions, Caer in the British language signifying a city or camp, for there the Roman "
    "legions used to winter; many vestiges of its former splendour may yet be seen: immense palaces formerly ornamented "
    "with gilded roofs, a tower of prodigious size, remarkable hot baths, relics of temples and theatres, all enclosed "
    "within fine walls, parts of which remain standing; on all sides, within and without the walls, subterraneous "
    "buildings, aqueducts, underground passages, and stoves contrived with wonderful art to transmit the heat through "
    "narrow tubes up the side walls; Julius and Aaron were buried in the city and each had a church, and after Albanus and Amphibalus they were esteemed the chief protomartyrs of Britain; Amphibalus, the instructor of Albanus in the faith, was born there; Julius’s church was graced with "
    "a choir of nuns, Aaron’s with an order of canons, and a third was the metropolitan of Wales; the city is well "
    "situated on the Usk, navigable to the sea, and adorned with woods and meadows; the Roman ambassadors here received their audience at the court of the great king Arthur; here also the archbishop Dubricius ceded "
    "his honours to David of Menevia, the metropolitan see being translated from this place to Menevia.",
    "Ystyr Caerllion yw dinas y Llengoedd, gan fod Caer yn iaith y Brytaniaid yn golygu dinas neu wersyll, oherwydd yno y "
    "gaeafai llengoedd Rhufain; gellir gweld llawer o olion ei hen ysblander o hyd: palasau anferth a fu gynt ag addurn "
    "o doeau euraid, tŵr o faint aruthrol, baddonau poeth rhyfeddol, olion temlau a theatrau, oll o fewn muriau gwych y "
    "saif rhannau ohonynt o hyd; ar bob llaw, o fewn ac oddi allan i’r muriau, adeiladau tanddaearol, dyfrbontydd, "
    "tramwyfeydd dan y ddaear, a ffwrneisi wedi’u llunio’n gelfydd ryfeddol i yrru’r gwres drwy bibellau cul i fyny’r "
    "muriau; claddwyd Julius ac Aaron yn y ddinas ac roedd gan bob un eglwys, ac ar ôl Alban ac Amphibalus fe’u cyfrifid yn brif ferthyron cyntaf Prydain; yno y ganed Amphibalus, athro Alban yn y ffydd; eiddo Julius â chôr o leianod, eiddo Aaron "
    "ag urdd o ganoniaid, a’r drydedd oedd eglwys fetropolitan Cymru; mae’r ddinas mewn lle da ar Wysg, sy’n fordwyol hyd "
    "y môr, ac wedi’i harddu â choedydd a dolydd; yma y derbyniwyd cenhadon Rhufain yn llys y brenin mawr Arthur; yma hefyd yr ildiodd yr archesgob Dyfrig ei anrhydeddau i Ddewi o Fynyw, a "
    "symudwyd yr archesgobaeth oddi yma i Fynyw."),
   "https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt")
_c("f21a-lloyd2-iorwerth", _L2, "A History of Wales, vol. II, chapter XV, pp. 545–546: Iorwerth ab Owain of Caerleon", _LLOYD_BY,
   ("Since the king had taken Caerleon from Iorwerth ab Owain in 1171, he had kept up a constant struggle against the "
    "royal power; on 21 July 1173 Iorwerth regained possession of the keep of Caerleon, and this was followed on 16 "
    "August by a great raid upon Nether Went which carried his son Hywel to the walls of Chepstow; early in 1175 they "
    "lost Caerleon once again.",
    "Er pan gymerodd y brenin Gaerllion oddi ar Iorwerth ab Owain yn 1171, bu’n brwydro’n ddi-baid yn erbyn grym y "
    "brenin; ar 21 Gorffennaf 1173 adfeddiannodd Iorwerth orthwr Caerllion, a dilynwyd hyn ar 16 Awst gan gyrch mawr ar "
    "Went Is Coed a ddug ei fab Hywel at furiau Cas-gwent; yn gynnar yn 1175 collasant Gaerllion unwaith eto."), _LLOYD2)
_c("f21a-lloyd2-llantarnam", _L2, "A History of Wales, vol. II, chapter XVI, p. 600: the abbey of Caerleon or Llantarnam", _LLOYD_BY,
   ("Strata Florida sent out its first colony, which settled at Nant Teyrnon, a couple of miles from Caerleon, and founded "
    "a house known indifferently as the abbey of Caerleon or that of Lantarnam; it would appear to have been set up in "
    "1179 by the bounty of a Welsh prince, Hywel ab Iorwerth of Caerleon, a further witness to the popularity of the "
    "Cistercian movement among the Welsh; Nant Teyrnon perhaps took its name from ‘Teyrnon Twrf Liant’, lord of Gwent Is "
    "Coed in the Mabinogion.",
    "Anfonodd Ystrad Fflur ei threfedigaeth gyntaf allan, a ymsefydlodd yn Nant Teyrnon, ryw ddwy filltir o Gaerllion, a "
    "sefydlu tŷ a elwid naill ai’n abaty Caerllion neu’n abaty Llantarnam; ymddengys iddo gael ei sefydlu yn 1179 trwy "
    "haelioni tywysog Cymreig, Hywel ab Iorwerth o Gaerllion, tystiolaeth bellach i boblogrwydd mudiad y Sistersiaid ymysg "
    "y Cymry; efallai i Nant Teyrnon gael ei enw oddi wrth Deyrnon Twrf Liant, arglwydd Gwent Is Coed yn y Mabinogion."), _LLOYD2)

ADD["town:town-caerleon"] = dict(
    en=[
        "## The City of Legions",
        "When Gerald of Wales passed through Caerleon in 1188, he explained its name. Caer, in the British tongue, means a city or camp, and because the Roman legions sent into the island used to winter there, it was called the city of the legions.[[cite:f21a-gerald-caerleon]]",
        "He found many traces of its old splendour still to be seen: immense palaces that had once had gilded roofs, a tower of great size, remarkable hot baths, the remains of temples and theatres, all within fine walls, parts of which still stood. On every side, within the walls and without, he saw buildings under the ground, aqueducts and passages, and what he thought most worth noting, stoves made with wonderful art to send the heat through narrow tubes up the side walls.[[cite:f21a-gerald-caerleon]]",
        "## Three Churches and a Saint",
        "Gerald wrote of Caerleon’s churches too. Julius and Aaron, after their martyrdom, were buried in the city, and each had a church: that of Julius with a choir of nuns, that of Aaron with an order of canons, while a third was the chief church of all Wales. After Alban and Amphibalus, Julius and Aaron were held to be the chief first martyrs of Britain, and Amphibalus, who taught Alban the faith, was born in Caerleon. Here, Gerald wrote, the ambassadors of Rome were received at the court of the great king Arthur, and here too the archbishop Dubricius gave up his honours to David of Menevia, and the chief see of Wales was moved from Caerleon to St Davids.[[cite:f21a-gerald-caerleon]]",
        "He praised the setting of the city as well: well placed on the Usk, which ships could sail up from the sea, and adorned with woods and meadows.[[cite:f21a-gerald-caerleon]]",
        "## Iorwerth ab Owain and the Keep",
        "In Gerald’s own century Caerleon had a Welsh lord, Iorwerth ab Owain. In 1171 the king took Caerleon from him, and from then on Iorwerth kept up a constant struggle against the royal power. On 21 July 1173 he won back the keep of Caerleon, and on 16 August his son Hywel led a great raid on Nether Went that carried him to the walls of Chepstow. Early in 1175 they lost Caerleon again.[[cite:f21a-lloyd2-iorwerth]]",
        "## The Abbey of Nant Teyrnon",
        "Hywel ab Iorwerth also gave Caerleon an abbey. The first colony of monks sent out from Strata Florida settled at Nant Teyrnon, a couple of miles from the town, and founded the house called both the abbey of Caerleon and Llantarnam; it seems to have been set up in 1179 by the gift of Hywel, a Welsh prince. Lloyd saw it as one more sign of how the Cistercians were loved among the Cymry.[[cite:f21a-lloyd2-llantarnam]]",
        "Nant Teyrnon itself, Lloyd thought, may take its name from Teyrnon Twrf Liant, lord of Gwent Is Coed in the Mabinogi. So the Roman city Gerald saw, the martyrs Julius and Aaron, the court of Arthur and the lords of the Mabinogi all meet in the one town on the Usk.[[cite:f21a-lloyd2-llantarnam]]",
    ],
    cy=[
        "## Dinas y Llengoedd",
        "Pan aeth Gerallt Gymro drwy Gaerllion yn 1188, esboniodd ei henw. Ystyr Caer, yn iaith y Brytaniaid, yw dinas neu wersyll, ac am fod llengoedd Rhufain a anfonwyd i’r ynys yn arfer gaeafu yno, fe’i gelwid yn ddinas y llengoedd.[[cite:f21a-gerald-caerleon]]",
        "Cafodd lawer o olion ei hen ysblander i’w gweld o hyd: palasau anferth a fu unwaith â thoeau euraid, tŵr o faint mawr, baddonau poeth rhyfeddol, olion temlau a theatrau, oll o fewn muriau gwych, y safai rhannau ohonynt o hyd. Ar bob llaw, o fewn y muriau ac oddi allan iddynt, gwelodd adeiladau dan y ddaear, dyfrbontydd a thramwyfeydd, a’r hyn a dybiai’n fwyaf gwerth ei nodi, ffwrneisi wedi’u llunio’n gelfydd ryfeddol i yrru’r gwres drwy bibellau cul i fyny’r muriau.[[cite:f21a-gerald-caerleon]]",
        "## Tair eglwys a sant",
        "Ysgrifennodd Gerallt am eglwysi Caerllion hefyd. Claddwyd Julius ac Aaron, wedi’u merthyrdod, yn y ddinas, ac roedd gan bob un eglwys: eiddo Julius â chôr o leianod, eiddo Aaron ag urdd o ganoniaid, a’r drydedd oedd prif eglwys Cymru gyfan. Ar ôl Alban ac Amphibalus, cyfrifid Julius ac Aaron yn brif ferthyron cyntaf Prydain, ac yng Nghaerllion y ganed Amphibalus, a ddysgodd y ffydd i Alban. Yma, meddai Gerallt, y derbyniwyd cenhadon Rhufain yn llys y brenin mawr Arthur, ac yma hefyd yr ildiodd yr archesgob Dyfrig ei anrhydeddau i Ddewi o Fynyw, a symudwyd prif esgobaeth Cymru o Gaerllion i Dyddewi.[[cite:f21a-gerald-caerleon]]",
        "Canmolodd leoliad y ddinas hefyd: mewn lle da ar Wysg, y gallai llongau hwylio i fyny iddi o’r môr, ac wedi’i harddu â choedydd a dolydd.[[cite:f21a-gerald-caerleon]]",
        "## Iorwerth ab Owain a’r gorthwr",
        "Yng nghanrif Gerallt ei hun roedd gan Gaerllion arglwydd Cymreig, Iorwerth ab Owain. Yn 1171 cymerodd y brenin Gaerllion oddi arno, ac o hynny ymlaen brwydrodd Iorwerth yn ddi-baid yn erbyn grym y brenin. Ar 21 Gorffennaf 1173 enillodd orthwr Caerllion yn ôl, ac ar 16 Awst arweiniodd ei fab Hywel gyrch mawr ar Went Is Coed a’i dug at furiau Cas-gwent. Yn gynnar yn 1175 collasant Gaerllion eto.[[cite:f21a-lloyd2-iorwerth]]",
        "## Abaty Nant Teyrnon",
        "Rhoddodd Hywel ab Iorwerth abaty i Gaerllion hefyd. Ymsefydlodd y drefedigaeth gyntaf o fynaich a anfonwyd allan o Ystrad Fflur yn Nant Teyrnon, ryw ddwy filltir o’r dref, a sefydlu’r tŷ a elwid yn abaty Caerllion ac yn Llantarnam; ymddengys iddo gael ei sefydlu yn 1179 trwy rodd Hywel, tywysog Cymreig. Gwelai Lloyd ynddo un arwydd arall o gymaint y cerid y Sistersiaid ymysg y Cymry.[[cite:f21a-lloyd2-llantarnam]]",
        "Efallai, tybiai Lloyd, fod Nant Teyrnon ei hun yn cael ei enw oddi wrth Deyrnon Twrf Liant, arglwydd Gwent Is Coed yn y Mabinogi. Felly mae’r ddinas Rufeinig a welodd Gerallt, y merthyron Julius ac Aaron, llys Arthur ac arglwyddi’r Mabinogi oll yn cyfarfod yn yr un dref ar Wysg.[[cite:f21a-lloyd2-llantarnam]]",
    ],
)

# ---- Charts of the Welsh coast
ADD["event:Charts of the Welsh coast"] = dict(
    en=[
        "## Amlwch in 1748",
        "The charts show the harbours of Wales as they were before industry changed them. In 1748 Lewis Morris found Amlwch Port little more than a cove between two steep rocks, where a vessel could barely turn. Later, under Thomas Williams, the mines of Parys Mountain became the most important producers of copper in the world, and so many ships used the port that an Act of Parliament of 1793 allowed it to be deepened, widened and regulated.[[cite:g79-bbc-amlwchport]]",
        "A century after the charts, Samuel Lewis remembered their maker as an antiquary, poet and man of science, who surveyed the coast of Wales for the Admiralty and left a great mass of manuscripts, eighty volumes of them in the library of the Welsh Charity School in London.[[cite:t3d-lewis-penrhoslligwy]]",
        "## A Weir on the Map",
        "Morris’s maps carried the old names of Wales as well as its soundings. He wrote that Cored Wyddno, the weir where Elffin found the child Taliesin, was at the mouth of the Conwy, yet on his own map he gave the weir there the name Cored Faelgwn.[[cite:f21a-wcd-gwyddno]]",
        "He copied the old texts too. In 1724, in his copy of the Thirteen Treasures of the Island of Britain, he ended with the words that Myrddin Wyllt went with them all from the city called Caerllion ar Wysg to the Glass House in Ynys Enlli.[[cite:g71-wcd-glasshouse]]",
        "## Keeper of Saints and Songs",
        "The man who wrote down the names on the shore wrote down the saints of the land as well. Lewis Morris left an account of how Curig Lwyd landed at Aberystwyth, rested on the hill above it and had his church in the valley of the Wye.[[cite:sp-curig-lbs]]",
        "In 1760 he compiled an alphabetical Bonedd of the saints, later printed in the Myvyrian Archaiology, and there he named Celert as the patron of Llangeler and Beddgelert.[[cite:sp-celer-lbs]] He also summarised the sixteenth-century cywydd in praise of Mordeyrn, the saint honoured at Nantglyn, which seems to hold all that is known of him.[[cite:sp-mordeyrn-lbs]]",
        "Old books came into his keeping too. A fourteenth-century vellum book that holds Meddygon Myddfai, a Welsh calendar and a Latin and Welsh list of herbs once belonged to him, and it was given with the manuscripts of the Welsh School in London; it is now Add MS 14912.[[cite:bl-14912]] He wrote for singers as well, and Edward Jones printed Welsh verses by Lewis Morris to the old air Morfa Rhuddlan in his Musical and Poetical Relicks of the Welsh Bards.[[cite:rh-jones-relicks]]",
        "## The Gododdin Found",
        "His greatest gift was to those who came after him. Lewis Morris taught the young Evan Evans, Ieuan Fardd, the craft of poetry, kindled his love of Welsh learning and brought him into touch with Richard and William Morris and with Goronwy Owen.[[cite:pv-ieuan-dwb]]",
        "In 1758 he wrote to Edward Richard that he had Ieuan Fardd ‘at my elbow, as happy as ever Alexander thought himself after a conquest’, for Ieuan had found ‘an epic Poem in the British called Gododin’, equal, Morris said, to the Iliad, the Aeneid or Paradise Lost. In 1764 Ieuan printed ten stanzas of it, with Latin translations, in his Specimens.[[cite:tb10-jarman-fame]]",
        "Far away in Virginia, Goronwy Owen wrote only one poem in America, his elegy for Lewis Morris, full of longing for Môn. So the man who had charted the harbours and bays along the coast of Wales was mourned from across the ocean by the poet he had helped to raise.[[cite:g61-bbc-goronwy]]",
    ],
    cy=[
        "## Amlwch yn 1748",
        "Mae’r siartiau’n dangos porthladdoedd Cymru fel yr oeddynt cyn i ddiwydiant eu newid. Yn 1748 cafodd Lewis Morris Borth Amlwch yn fawr mwy na chilfach rhwng dwy graig serth, lle prin y gallai llong droi. Yn ddiweddarach, dan Thomas Williams, daeth gweithfeydd Mynydd Parys yn gynhyrchwyr copr pwysicaf y byd, a defnyddiai cymaint o longau’r porthladd nes i Ddeddf Seneddol yn 1793 ganiatáu ei ddyfnhau, ei ledu a’i reoleiddio.[[cite:g79-bbc-amlwchport]]",
        "Ganrif wedi’r siartiau, cofiodd Samuel Lewis eu gwneuthurwr fel hynafiaethydd, bardd a gwyddonydd, a fesurodd arfordir Cymru i’r Morlys ac a adawodd swm mawr o lawysgrifau, pedwar ugain cyfrol ohonynt yn llyfrgell Ysgol Elusennol y Cymry yn Llundain.[[cite:t3d-lewis-penrhoslligwy]]",
        "## Cored ar y map",
        "Cariai mapiau Morris hen enwau Cymru yn ogystal â’i dyfnderoedd. Ysgrifennodd fod Cored Wyddno, y gored lle cafodd Elffin y plentyn Taliesin, yn aber Conwy, ac eto ar ei fap ei hun rhoes yr enw Cored Faelgwn i’r gored yno.[[cite:f21a-wcd-gwyddno]]",
        "Copïodd yr hen destunau hefyd. Yn 1724, yn ei gopi o Dri Thlws ar Ddeg Ynys Prydain, gorffennodd â’r geiriau i Fyrddin Wyllt fynd â hwy oll o’r ddinas a elwir Caerllion ar Wysg i’r Tŷ Gwydr yn Ynys Enlli.[[cite:g71-wcd-glasshouse]]",
        "## Ceidwad y saint a’r caneuon",
        "Ysgrifennodd y gŵr a gofnododd yr enwau ar y glannau seintiau’r tir hefyd. Gadawodd Lewis Morris hanes am Gurig Lwyd yn glanio yn Aberystwyth, yn gorffwys ar y bryn uwch ei phen ac yn cael ei eglwys yn nyffryn Gwy.[[cite:sp-curig-lbs]]",
        "Yn 1760 lluniodd Fonedd o’r saint yn nhrefn yr wyddor, a argraffwyd wedyn yn y Myvyrian Archaiology, ac yno enwodd Gelert yn nawddsant Llangeler a Beddgelert.[[cite:sp-celer-lbs]] Crynhodd hefyd gywydd o’r unfed ganrif ar bymtheg i foli Mordeyrn, y sant a anrhydeddir yn Nantglyn, sydd fel petai’n cynnwys y cyfan a wyddys amdano.[[cite:sp-mordeyrn-lbs]]",
        "Daeth hen lyfrau i’w ofal hefyd. Bu llyfr memrwn o’r bedwaredd ganrif ar ddeg, sy’n cynnwys Meddygon Myddfai, calendr Cymraeg a geirfa Ladin a Chymraeg o lysiau, yn eiddo iddo, a rhoddwyd ef gyda llawysgrifau’r Ysgol Gymraeg yn Llundain; Add MS 14912 ydyw heddiw.[[cite:bl-14912]] Ysgrifennodd i gantorion hefyd, ac argraffodd Edward Jones benillion Cymraeg gan Lewis Morris ar yr hen alaw Morfa Rhuddlan yn ei Musical and Poetical Relicks of the Welsh Bards.[[cite:rh-jones-relicks]]",
        "## Darganfod y Gododdin",
        "Ei rodd fwyaf oedd i’r rhai a ddaeth ar ei ôl. Dysgodd Lewis Morris grefft barddoniaeth i’r Evan Evans ifanc, Ieuan Fardd, cyneuodd ei gariad at ddysg Gymraeg a’i ddwyn i gysylltiad â Richard a William Morris ac â Goronwy Owen.[[cite:pv-ieuan-dwb]]",
        "Yn 1758 ysgrifennodd at Edward Richard fod Ieuan Fardd ganddo wrth ei benelin, mor hapus ag y tybiodd Alecsander ei hun erioed wedi buddugoliaeth, oherwydd cawsai Ieuan gerdd epig yn yr iaith Frythoneg o’r enw Gododdin, cyfuwch, meddai Morris, â’r Iliad, yr Aeneid neu Paradise Lost. Yn 1764 argraffodd Ieuan ddeg pennill ohoni, gyda chyfieithiadau Lladin, yn ei Specimens.[[cite:tb10-jarman-fame]]",
        "Ymhell yn Virginia, un gerdd yn unig a ysgrifennodd Goronwy Owen yn America, ei farwnad i Lewis Morris, yn llawn hiraeth am Fôn. Felly galarwyd am y gŵr a siartiodd harbyrau a baeau ar hyd arfordir Cymru o’r ochr draw i’r cefnfor gan y bardd y bu’n help i’w godi.[[cite:g61-bbc-goronwy]]",
    ],
)

# ---- Mount Carno
_c("f21a-wcd-rhodri", _WCD_S, "A Welsh Classical Dictionary: Rhodri Molwynog ab Idwal Iwrch", _WCD_BY,
   ("His cognomen appears as maelwynawc, molwynawc and malwynawc in the pedigrees, and Molwynog became the standard form; "
    "Brut y Tywysogion implies that he began to reign in 730, and Annales Cambriae record his death in 754, calling him "
    "‘Rotri rex Brittonum’; David Powel (presumably from Humphrey Llwyd) stated in the Historie of Cambria (1584) that "
    "Rhodri Molwynog began to reign in the West Country in 720 and fought against the West Saxons, ascribing to him the "
    "victory of the Britons at Heilyn among the Cornish, and that later he came ‘to seeke his own inheritance in "
    "Northwales’; this is based on Brenhinedd y Saesson.",
    "Ymddengys ei lysenw fel maelwynawc, molwynawc a malwynawc yn yr achau, a daeth Molwynog yn ffurf safonol; awgryma "
    "Brut y Tywysogion iddo ddechrau teyrnasu yn 730, a chofnoda Annales Cambriae ei farw yn 754, gan ei alw’n ‘Rotri rex "
    "Brittonum’; dywedodd David Powel (o Humphrey Llwyd mae’n debyg) yn yr Historie of Cambria (1584) i Rodri Molwynog "
    "ddechrau teyrnasu yng Ngwlad yr Haf a’r De-orllewin yn 720 ac ymladd yn erbyn Sacsoniaid y Gorllewin, gan briodoli "
    "iddo fuddugoliaeth y Brytaniaid yn Heilyn yng Nghernyw, ac iddo wedyn ddod i geisio’i etifeddiaeth ei hun yng "
    "Ngogledd Cymru; seiliwyd hyn ar Frenhinedd y Saesson."), _WCD)
_c("f21a-lloyd1-aberffraw", _L1, "A History of Wales, vol. I, chapter VII, p. 231: Aberffraw and the line of Cadwaladr", _LLOYD_BY,
   ("The situation of Llangadwaladr, about two miles from Aberffraw, which claims Cadwaladr as patron and founder, and the "
    "tombstone of Cadfan in the same church, suggest that Aberffraw had become the chief dwelling of the family; it was "
    "henceforth the ‘principal seat’ of Gwynedd, a cluster of dwellings on the little rise above the sand-flat at the "
    "mouth of the Ffraw, whose possession conferred a dignity no other title could supply; the death of Rhodri Molwynog, "
    "son of Idwal, son of Cadwaladr, is recorded under 754; early in the ninth century his sons Hywel and Cynan are found "
    "contending for the lordship of Môn; Cynan, whose chief stronghold was in Tindaethwy, died in 816, and Hywel ruled "
    "Anglesey until 825, when the male line of Maelgwn Gwynedd came to an end and its claims passed to another house "
    "through Ethyllt, daughter of Cynan.",
    "Awgryma safle Llangadwaladr, ryw ddwy filltir o Aberffraw, sy’n hawlio Cadwaladr yn nawddsant a sylfaenydd, a "
    "charreg fedd Cadfan yn yr un eglwys, fod Aberffraw wedi dod yn brif drigfan y teulu; o hynny ymlaen hi oedd ‘prif "
    "eisteddfa’ Gwynedd, clwstwr o anheddau ar y codiad bach uwchben y gwastad tywod yn aber Ffraw, a rhoddai ei "
    "meddiannu urddas na allai’r un teitl arall ei roi; cofnodir marw Rhodri Molwynog fab Idwal fab Cadwaladr dan 754; yn "
    "gynnar yn y nawfed ganrif ceir ei feibion Hywel a Chynan yn ymgiprys am arglwyddiaeth Môn; bu farw Cynan, a’i brif "
    "gadarnle yn Nindaethwy, yn 816, a llywodraethodd Hywel Fôn hyd 825, pan ddaeth llinach wrywaidd Maelgwn Gwynedd i ben "
    "ac yr aeth ei hawliau i dŷ arall drwy Ethyllt, merch Cynan."), _LLOYD1)
_c("f21a-lewis-carno", _LEWIS_S, "Carno, in A Topographical Dictionary of Wales (Carngiwch – Ceirchiog)", _LEWIS_BY,
   ("A parish in Montgomeryshire, 11 miles west-north-west of Newtown, with 995 inhabitants; the scene of the battle of "
    "Mynydd Carn is by some fixed at Carno in Brecknockshire, but the event may possibly be confounded with an engagement "
    "that took place there in 728 between Rhodri Molwynog and Ethelbald, King of Mercia; the scenery is singularly "
    "picturesque, of hill and dale, deep ravines and precipitous steeps, through which rapid mountain streams burst in "
    "every direction, forming numerous cascades; the church of St John the Baptist, built in 1807, replaced a structure "
    "that belonged to the Knights of St John of Jerusalem, who are said to have had a house near it.",
    "Plwyf yn Sir Drefaldwyn, 11 milltir i’r gorllewin-ogledd-orllewin o’r Drenewydd, â 995 o drigolion; gosodir maes "
    "brwydr Mynydd Carn gan rai yn Carno yn Sir Frycheiniog, ond efallai y’i cymysgir â brwydr a fu yno yn 728 rhwng "
    "Rhodri Molwynog ac Ethelbald, brenin Mersia; mae’r golygfeydd yn hynod o hardd, o fryn a phant, ceunentydd dyfnion a "
    "llethrau serth, a nentydd mynydd chwim yn torri allan i bob cyfeiriad gan ffurfio rhaeadrau lawer; codwyd eglwys Sant "
    "Ioan Fedyddiwr yn 1807 yn lle adeilad a berthynai i Farchogion Sant Ioan o Jerwsalem, y dywedir bod ganddynt dŷ "
    "gerllaw."),
   _BHO + "pp228-238")
_c("f21a-lloyd1-caersws", _L1, "A History of Wales, vol. I, chapter III: the Roman fort at Caersws", _LLOYD_BY,
   ("The western fort, at the meeting-place of three valleys giving access to the heart of the Plynlimon region, was "
    "Caersws, built of red sandstone on a low-lying site washed on the southern side by the Carno and the Severn; it was "
    "almost a square, with rounded angles, of about 7 acres.",
    "Y gaer orllewinol, lle cyferfydd tri dyffryn sy’n agor i galon ardal Pumlumon, oedd Caersŵs, a godwyd o dywodfaen "
    "coch ar safle isel a olchir ar yr ochr ddeheuol gan Garno a Hafren; roedd bron yn sgwâr, â chorneli crwn, tua 7 "
    "erw."), _LLOYD1)

ADD["battle:carno728"] = dict(
    en=[
        "## Rhodri in the West Country",
        "Later historians tried to fill the silence of the annals. David Powel, following Humphrey Llwyd, wrote in his Historie of Cambria of 1584 that Rhodri Molwynog began to reign in the West Country in AD 720 and fought against the West Saxons, and he gave Rhodri the victory of the Britons at Heilyn in Cornwall. Afterwards, Powel wrote, Rhodri came ‘to seeke his own inheritance in Northwales’. Bartrum showed that Powel drew this from Brenhinedd y Saesson.[[cite:f21a-wcd-rhodri]]",
        "Bartrum also noted how the old pedigrees spell the king’s second name in several ways, maelwynawc, molwynawc and malwynawc, and that Molwynog became the standard form. When the annals record his death in AD 754, they call him ‘Rotri rex Brittonum’, Rhodri king of the Britons.[[cite:f21a-wcd-rhodri]]",
        "## The House of Aberffraw",
        "Rhodri’s seat was in Môn. From the days of Cadwaladr, Aberffraw, a cluster of dwellings on the little rise above the sand-flat at the mouth of the Ffraw, was the principal seat of Gwynedd, and to hold it gave a dignity that no other title could. Llangadwaladr, about two miles away, claims Cadwaladr as its founder, and the tombstone of Cadfan, of the same royal line, is in that church.[[cite:f21a-lloyd1-aberffraw]]",
        "After Rhodri, son of Idwal, son of Cadwaladr, died, his sons Hywel and Cynan contended for the lordship of Môn. Cynan, whose chief stronghold was in the commote of Tindaethwy, died in AD 816, and Hywel ruled Anglesey until AD 825. With him the male line of Maelgwn Gwynedd came to an end, and its claims passed to another house through Ethyllt, daughter of Cynan.[[cite:f21a-lloyd1-aberffraw]]",
        "## Carno in Montgomeryshire",
        "The name Carno lived on in more than one place. Samuel Lewis, writing in 1849 of the parish of Carno in Montgomeryshire, eleven miles west-north-west of Newtown, noted that some placed the later battle of Mynydd Carn at a Carno in Brecknockshire, and that it might be confused with an engagement fought there in AD 728 between Rhodri Molwynog and Ethelbald, King of Mercia. In his day the parish had 995 people.[[cite:f21a-lewis-carno]]",
        "Lewis described the Montgomeryshire parish as a land of hill and dale, deep ravines and steep slopes, with mountain streams bursting out on every side in many cascades. Its church of St John the Baptist, built in 1807, took the place of an older one that had belonged to the Knights of St John of Jerusalem, who were said to have had a house nearby.[[cite:f21a-lewis-carno]]",
        "Lower down, the river Carno meets the Severn by Caersws, where the Romans built a fort of red sandstone at the meeting-place of three valleys that open into the heart of the Plynlimon country. It was almost square, with rounded corners, about seven acres in size, and washed on its southern side by the Carno and the Severn.[[cite:f21a-lloyd1-caersws]] Wherever the battle of AD 728 was fought, its single line in the annals keeps alive a struggle of the Britons in the reign of a king the annals would name king of the Britons.",
    ],
    cy=[
        "## Rhodri yn y De-orllewin",
        "Ceisiodd haneswyr diweddarach lenwi distawrwydd yr annalau. Ysgrifennodd David Powel, gan ddilyn Humphrey Llwyd, yn ei Historie of Cambria yn 1584 i Rodri Molwynog ddechrau teyrnasu yn ne-orllewin Lloegr yn 720 OC ac ymladd yn erbyn Sacsoniaid y Gorllewin, a rhoddodd i Rodri fuddugoliaeth y Brytaniaid yn Heilyn yng Nghernyw. Wedyn, meddai Powel, daeth Rhodri i geisio’i etifeddiaeth ei hun yng Ngogledd Cymru. Dangosodd Bartrum mai o Frenhinedd y Saesson y cafodd Powel hyn.[[cite:f21a-wcd-rhodri]]",
        "Nododd Bartrum hefyd sut mae’r hen achau’n sillafu ail enw’r brenin mewn sawl ffordd, maelwynawc, molwynawc a malwynawc, ac mai Molwynog a ddaeth yn ffurf safonol. Pan gofnoda’r annalau ei farw yn 754 OC, galwant ef yn ‘Rotri rex Brittonum’, Rhodri brenin y Brytaniaid.[[cite:f21a-wcd-rhodri]]",
        "## Tŷ Aberffraw",
        "Ym Môn yr oedd eisteddfa Rhodri. O ddyddiau Cadwaladr, Aberffraw, clwstwr o anheddau ar y codiad bach uwchben y gwastad tywod yn aber Ffraw, oedd prif eisteddfa Gwynedd, a rhoddai ei dal urddas na allai’r un teitl arall ei roi. Mae Llangadwaladr, ryw ddwy filltir i ffwrdd, yn hawlio Cadwaladr yn sylfaenydd, ac mae carreg fedd Cadfan, o’r un llinach frenhinol, yn yr eglwys honno.[[cite:f21a-lloyd1-aberffraw]]",
        "Wedi marw Rhodri fab Idwal fab Cadwaladr, ymgiprysodd ei feibion Hywel a Chynan am arglwyddiaeth Môn. Bu farw Cynan, a’i brif gadarnle yng nghwmwd Tindaethwy, yn 816 OC, a llywodraethodd Hywel Fôn hyd 825 OC. Gydag ef daeth llinach wrywaidd Maelgwn Gwynedd i ben, ac aeth ei hawliau i dŷ arall drwy Ethyllt, merch Cynan.[[cite:f21a-lloyd1-aberffraw]]",
        "## Carno yn Sir Drefaldwyn",
        "Parhaodd yr enw Carno mewn mwy nag un lle. Nododd Samuel Lewis, yn ysgrifennu yn 1849 am blwyf Carno yn Sir Drefaldwyn, un filltir ar ddeg i’r gorllewin-ogledd-orllewin o’r Drenewydd, fod rhai’n gosod brwydr ddiweddarach Mynydd Carn yn Carno yn Sir Frycheiniog, ac y gellid ei chymysgu â brwydr a ymladdwyd yno yn 728 OC rhwng Rhodri Molwynog ac Ethelbald, brenin Mersia. Yn ei ddydd ef roedd 995 o bobl yn y plwyf.[[cite:f21a-lewis-carno]]",
        "Disgrifiodd Lewis y plwyf yn Sir Drefaldwyn fel gwlad o fryn a phant, ceunentydd dyfnion a llethrau serth, a nentydd mynydd yn torri allan ar bob llaw yn rhaeadrau lawer. Codwyd ei eglwys, Sant Ioan Fedyddiwr, yn 1807 yn lle un hŷn a berthynai i Farchogion Sant Ioan o Jerwsalem, y dywedid bod ganddynt dŷ gerllaw.[[cite:f21a-lewis-carno]]",
        "Yn is i lawr, cyferfydd afon Carno â Hafren ger Caersŵs, lle codwyd caer o dywodfaen coch gan y Rhufeiniaid lle cyferfydd tri dyffryn sy’n agor i galon ardal Pumlumon. Roedd bron yn sgwâr, â chorneli crwn, tua saith erw o faint, a’i hochr ddeheuol yn cael ei golchi gan Garno a Hafren.[[cite:f21a-lloyd1-caersws]] Lle bynnag yr ymladdwyd brwydr 728 OC, mae ei hunig linell yn yr annalau yn cadw’n fyw frwydr y Brytaniaid yn nheyrnasiad brenin y byddai’r annalau’n ei alw’n frenin y Brytaniaid.",
    ],
)
