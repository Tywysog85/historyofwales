"""Ten-minute top-ups, batch tenp3c (30 November 2026: Owain Glyndŵr and Llywelyn the Last pages to a 10-minute read).
Garth Celyn, Pennal, Tretower, Brecon, Dolgellau, Knighton, Machynlleth and Ruthin."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LLOYD = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (1911)",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (1911)")
_L1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_L2 = "https://archive.org/details/historyofwalesfr02lloyuoft"
_BRAD = ("A. G. Bradley, Owen Glyndwr and the Last Struggle for Welsh Independence (1901)",
         "A. G. Bradley, Owen Glyndwr and the Last Struggle for Welsh Independence (1901)")
_BU = "https://archive.org/details/owenglyndwrlasts00brad"
_EV = ("H. T. Evans, Wales and the Wars of the Roses (1915)", "H. T. Evans, Wales and the Wars of the Roses (1915)")
_EU = "https://archive.org/details/cu31924028052441"
_LH = ("Lloyd", "Lloyd")
_BH = ("Bradley", "Bradley")

# ---- J. E. Lloyd
_c("t3pc-lloyd1-yaer", _LH, "A History of Wales, vol. I, p. 79: the Roman road up the Usk and Y Gaer near Tretower", _LLOYD,
   ("The road east from the fort by Brecon followed the Usk to another ‘Y Gaer’ in the vale of the Rhiangoll, not far from "
    "Tretower, first shown to be Roman by Theophilus Jones; its ramparts are well marked, tiles and coins have been found, and "
    "two stones at Tretower bearing the names of the centurions Valens and Peregrinus were surely taken from it.",
    "Dilynai’r ffordd tua’r dwyrain o’r gaer ger Aberhonddu afon Wysg at ‘Y Gaer’ arall yn nyffryn y Rhiangoll, heb fod "
    "ymhell o Dretŵr, a Theophilus Jones a ddangosodd gyntaf ei bod yn Rhufeinig; mae ei rhagfuriau i’w gweld yn glir, "
    "cafwyd teils a darnau arian yno, ac mae’n siŵr mai ohoni y daeth y ddwy garreg yn Nhretŵr ag enwau’r canwriaid "
    "Valens a Peregrinus arnynt."), _L1)
_c("t3pc-lloyd1-offa", _LH, "A History of Wales, vol. I, pp. 198–200: Offa’s Dyke", _LLOYD,
   ("Offa, king of Mercia from AD 757 to AD 796, raised the dyke along the Welsh border; Asser, a Welshman writing less than a "
    "century after Offa’s death, says it ran from sea to sea. Its ditch is always on the western side. Its course runs by "
    "Knighton, ‘the Welsh name of which is Tref y Clawdd, the Town on the Dyke’, and its main purpose was to mark the "
    "frontier between the two peoples. No trace is found south of Bridge Sollers on the Wye; the supposed northern end at "
    "Basingwerk is Wat’s Dyke, and Offa’s probably reached the sea near Prestatyn.",
    "Offa, brenin Mersia o 757 OC hyd 796 OC, a gododd y clawdd ar hyd y ffin; dywed Asser, Cymro a ysgrifennai lai na "
    "chanrif wedi marw Offa, ei fod yn rhedeg o fôr i fôr. Mae’r ffos bob amser ar yr ochr orllewinol. Mae’n mynd heibio "
    "i Dref-y-clawdd, a’i brif bwrpas oedd nodi’r ffin rhwng y ddwy genedl. Ni cheir olion i’r de o Bridge Sollers ar Wy; "
    "Clawdd Wat yw’r pen gogleddol tybiedig yn Ninas Basing, ac mae’n debyg i glawdd Offa gyrraedd y môr ger Prestatyn."), _L1)
_c("t3pc-lloyd2-picard", _LH, "A History of Wales, vol. II, p. 437: Picard and Tretower", _LLOYD,
   ("Picard’s name is in the earliest of all the Brecon charters; his share of the lordship was the commote of Ystrad Yw "
    "Uchaf, and he made his home at Tretower in the vale of the Rhiangoll, building in all likelihood the four-square stone "
    "keep that gave its name to ‘the hamlet of the tower’. Picards dwelt there for many generations and were generous "
    "patrons of Brecon priory.",
    "Mae enw Picard yn y gynharaf o holl siarteri Aberhonddu; ei ran ef o’r arglwyddiaeth oedd cwmwd Ystrad Yw Uchaf, a "
    "gwnaeth ei gartref yn Nhretŵr yn nyffryn y Rhiangoll, gan godi, yn ôl pob tebyg, y gorthwr sgwâr o gerrig a roes ei "
    "enw i ‘dref y tŵr’. Bu Picardiaid yno am genedlaethau lawer, yn noddwyr hael i briordy Aberhonddu."), _L2)
_c("t3pc-lloyd2-maesmaen", _LH, "A History of Wales, vol. II, pp. 465–466: the battle of Maes Maen Cymro", _LLOYD,
   ("Hywel ab Ithel, ruler of Rhos and Rhufoniog, made war on the sons of Owain ab Edwin, lords of Dyffryn Clwyd, and "
    "brought Maredudd ap Bleddyn with 400 men of Powys; the battle was fought at Maes Maen Cymro, a mile north-west of "
    "Ruthin. Hywel won the day and Llywarch ab Owain was slain, but Hywel was badly wounded and died six weeks later, and the "
    "two cantrefs fell to the sons of Gruffudd ap Cynan. Dyffryn Clwyd held three commotes: Dogfeiling or Rhuthun, "
    "Llannerch and Coleion.",
    "Rhyfelodd Hywel ab Ithel, arglwydd Rhos a Rhufoniog, yn erbyn meibion Owain ab Edwin, arglwyddi Dyffryn Clwyd, gan "
    "ddod â Maredudd ap Bleddyn a 400 o wŷr Powys; ymladdwyd ym Maes Maen Cymro, filltir i’r gogledd-orllewin o Ruthun. "
    "Enillodd Hywel y dydd a lladdwyd Llywarch ab Owain, ond clwyfwyd Hywel yn drwm a bu farw chwe wythnos wedyn, a syrthiodd "
    "y ddau gantref i feibion Gruffudd ap Cynan. Roedd tri chwmwd yn Nyffryn Clwyd: Dogfeiling neu Ruthun, Llannerch a "
    "Choleion."), _L2)
_c("t3pc-lloyd2-cymer1116", _LH, "A History of Wales, vol. II, p. 466: Uchtryd ab Edwin’s castle at Cymer", _LLOYD,
   ("Meirionnydd had been given by Cadwgan ap Bleddyn to Uchtryd ab Edwin. On the death of Owain in 1116 Uchtryd began a "
    "castle at Cymer, the confluence of the Wnion and the Mawddach; Einion ap Cadwgan and Gruffudd ap Maredudd destroyed it. "
    "Meirionnydd became part of Powys, ruled seven years by Einion, and on his death in 1123 Cadwallon and Owain, sons of "
    "Gruffudd ap Cynan, invaded it for Gwynedd.",
    "Roedd Cadwgan ap Bleddyn wedi rhoi Meirionnydd i Uchtryd ab Edwin. Wedi marw Owain yn 1116 dechreuodd Uchtryd godi "
    "castell yng Nghymer, cymer Wnion a Mawddach; dinistriwyd ef gan Einion ap Cadwgan a Gruffudd ap Maredudd. Aeth "
    "Meirionnydd yn rhan o Bowys, dan Einion am saith mlynedd, ac wedi ei farw yn 1123 goresgynnodd Cadwallon ac Owain, "
    "meibion Gruffudd ap Cynan, y cantref dros Wynedd."), _L2)
_c("t3pc-lloyd2-cymerabbey", _LH, "A History of Wales, vol. II, pp. 602 and 690: the abbey of Cymer", _LLOYD,
   ("In 1198 or 1199 Cwm-hir sent out a house to Meirionnydd, on land probably given by Maredudd ap Cynan at the confluence "
    "of the Mawddach and the Wnion, where Uchtryd’s castle had stood; Maredudd and his brother Gruffudd soon gave it many a "
    "grassy vale between Trawsfynydd and Machynlleth. Llywelyn the Great issued charters to Cymer and Aberconwy confirming "
    "their lands in Gwynedd.",
    "Yn 1198 neu 1199 anfonodd Cwm-hir dŷ i Feirionnydd, ar dir a roddwyd yn ôl pob tebyg gan Faredudd ap Cynan yng "
    "nghymer Mawddach a Wnion, lle bu castell Uchtryd; buan y rhoes Maredudd a’i frawd Gruffudd iddo lawer cwm glaswelltog "
    "rhwng Trawsfynydd a Machynlleth. Rhoes Llywelyn Fawr siarteri i Gymer ac Aberconwy yn cadarnhau eu tiroedd yng Ngwynedd."),
   _L2)
_c("t3pc-lloyd2-1245", _LH, "A History of Wales, vol. II, pp. 703–705: Henry III at Degannwy, 1245", _LLOYD,
   ("A letter from Henry III’s camp at Degannwy tells of the English living in watching and fasting, in cold and nakedness, "
    "for fear of the night raids of the Welsh, the halfpenny loaf costing fivepence; the Welsh carried off most of the sixty "
    "casks of wine from an Irish ship stranded on their side of the Conwy. Dafydd would not yield, and on 26 October the king "
    "withdrew, leaving the new castle of Degannwy, in Matthew Paris’s phrase, a ‘thorn in the eye’.",
    "Mae llythyr o wersyll Harri III yn Negannwy yn sôn am y Saeson yn byw mewn gwylio ac ympryd, mewn oerni a noethni, rhag "
    "cyrchoedd nos y Cymry, a’r dorth ddimai yn costio pum ceiniog; dygodd y Cymry y rhan fwyaf o drigain casgen o win o long "
    "Wyddelig a aeth ar y traeth ar eu hochr hwy i afon Conwy. Ni ildiai Dafydd, ac ar 26 Hydref ciliodd y brenin, gan adael "
    "castell newydd Degannwy yn ‘ddraenen yn y llygad’, yng ngeiriau Matthew Paris."), _L2)
_c("t3pc-lloyd2-1246", _LH, "A History of Wales, vol. II, pp. 705–706: the death of Dafydd ap Llywelyn at Aber, 1246", _LLOYD,
   ("On Sunday 25 February 1246 Dafydd died at his court of Aber in Arllechwedd, leaving no son or daughter, and was buried "
    "with his father at Aberconwy. In his brief reign, Lloyd writes, he showed himself in courage, prudence and leadership "
    "no unworthy son of the great Llywelyn; the chronicler mourned the ‘buckler of Wales’, and Lloyd gives lines of Dafydd "
    "Benfras’s elegy in English translation.",
    "Ddydd Sul 25 Chwefror 1246 bu farw Dafydd yn ei lys yn Aber yn Arllechwedd, heb fab na merch, a chladdwyd ef gyda’i dad "
    "yn Aberconwy. Yn ei deyrnasiad byr, medd Lloyd, dangosodd ei fod, o ran dewrder, doethineb ac arweiniad, yn fab teilwng "
    "i Lywelyn Fawr; galarodd y croniclydd am ‘darian Cymru’, ac mae Lloyd yn rhoi llinellau o farwnad Dafydd Benfras mewn "
    "cyfieithiad Saesneg."), _L2)
_c("t3pc-lloyd2-1263", _LH, "A History of Wales, vol. II, pp. 730–731: Llywelyn’s campaign in the March, 1262–1263", _LLOYD,
   ("On 29 November 1262 the men of Maelienydd took Roger Mortimer’s new castle at Cefnllys by stratagem; Llywelyn beset "
    "Mortimer and Humphrey de Bohun in the ruined fortress and let them pass out across the border, and before Christmas had "
    "taken Bleddfa, Knucklas, Knighton, Norton and Presteigne. His men raided Herefordshire as far as Weobley and Eardisley, "
    "the Bishop of Hereford fled to Gloucester, and Llywelyn took the whole lordship of Brecknock; even in Ystrad Yw his "
    "banner was triumphant, until his border was a few miles from Abergavenny. Roger Pichard was then lord of Ystrad Yw, "
    "with a castle at Tretower. Early in 1263 Peter of Montfort held Abergavenny against a Welsh host under Gronw ab Ednyfed "
    "and the princes of the south.",
    "Ar 29 Tachwedd 1262 cipiodd gwŷr Maelienydd gastell newydd Roger Mortimer yng Nghefnllys drwy ystryw; amgylchynodd "
    "Llywelyn Mortimer a Humphrey de Bohun yn y gaer ddrylliedig a’u gadael i fynd dros y ffin, a chyn y Nadolig cipiodd "
    "Fleddfa, Cnwclas, Trefyclawdd, Norton a Llanandras. Ysbeiliodd ei wŷr swydd Henffordd hyd Weobley ac Eardisley, ffodd "
    "Esgob Henffordd i Gaerloyw, ac enillodd Llywelyn holl arglwyddiaeth Brycheiniog; hyd yn oed yn Ystrad Yw roedd ei faner "
    "yn fuddugol, nes bod ei ffin o fewn ychydig filltiroedd i’r Fenni. Roger Pichard oedd arglwydd Ystrad Yw bryd hynny, "
    "a chastell ganddo yn Nhretŵr. Yn gynnar yn 1263 daliodd Peter de Montfort y Fenni yn erbyn llu Cymreig dan Gronw ab "
    "Ednyfed a thywysogion y de."), _L2)
_c("t3pc-lloyd2-1277", _LH, "A History of Wales, vol. II, p. 760: Dafydd ap Gruffudd and Dyffryn Clwyd, 1277", _LLOYD,
   ("After the peace of 1277 the king himself provided for Dafydd ap Gruffudd, giving him two of the Four Cantrefs, "
    "Rhufoniog and Dyffryn Clwyd, with the lordship of Hope, and the hand of Elizabeth, daughter of the Earl of Derby.",
    "Wedi heddwch 1277 rhoddodd y brenin ei hun ddarpariaeth i Ddafydd ap Gruffudd, sef dau o’r Pedwar Cantref, Rhufoniog a "
    "Dyffryn Clwyd, gydag arglwyddiaeth yr Hob, a llaw Elizabeth, merch Iarll Derby."), _L2)
_c("t3pc-lloyd2-1282", _LH, "A History of Wales, vol. II, pp. 762–763: the Menai, the march south and the Irfon, 1282", _LLOYD,
   ("Edward took Anglesey with the sailors of the Cinque Ports; on 6 November 1282 some sixteen knights crossing his bridge "
    "of boats over the Menai near Bangor were set upon by the Welsh and overwhelmed, and Llywelyn brushed aside Archbishop "
    "Pecham’s offer of an English estate worth £1,000 a year. To relieve Gwynedd he went south, appearing in the highlands of "
    "Builth in November, and on 11 December he fell, almost alone, as he hastened back to his troops holding the north bank of "
    "the Irfon. ‘Only Llywelyn ap Gruffydd could give life to the cause.’",
    "Cipiodd Edward Fôn gyda morwyr y Cinque Ports; ar 6 Tachwedd 1282 ymosododd y Cymry ar ryw un ar bymtheg o farchogion a "
    "groesai ei bont gychod dros y Fenai ger Bangor a’u trechu, a gwrthododd Llywelyn gynnig yr Archesgob Pecham o stad yn "
    "Lloegr gwerth £1,000 y flwyddyn. Er mwyn lleddfu’r pwysau ar Wynedd aeth i’r de, i ucheldir Buellt ym mis Tachwedd, ac "
    "ar 11 Rhagfyr syrthiodd, bron ar ei ben ei hun, wrth frysio’n ôl at ei filwyr a ddaliai lan ogleddol Irfon. Dim ond "
    "Llywelyn ap Gruffudd, medd Lloyd, a allai roi bywyd i’r achos."), _L2)

# ---- Bradley
_c("t3pc-brad-assize", _BH, "Owen Glyndwr, pp. 106–108: Glyndyfrdwy and its neighbours", _BRAD,
   ("Glyndyfrdwy lay in Meirionnydd, touching the lordships of Ruthin and Denbigh; Glyndŵr held his estates direct from the "
    "king, with manor courts of his own, going in weightier matters to the assize towns of Dolgellau and Harlech. His "
    "rent-roll of about two hundred pounds a year made him probably one of the richest men of Welsh birth in his day, and all "
    "the bards of his time praise his hospitality.",
    "Roedd Glyndyfrdwy ym Meirionnydd, yn ffinio ag arglwyddiaethau Rhuthun a Dinbych; daliai Glyndŵr ei stadau yn "
    "uniongyrchol gan y brenin, gyda’i lysoedd maenor ei hun, gan droi at drefi’r brawdlys, Dolgellau a Harlech, mewn "
    "materion pwysicach. Gyda rhenti o tua dau gant o bunnoedd y flwyddyn roedd, yn ôl pob tebyg, ymhlith y cyfoethocaf o "
    "Gymry brodorol ei ddydd, ac mae holl feirdd ei oes yn canmol ei letygarwch."), _BU)
_c("t3pc-brad-grey", _BH, "Owen Glyndwr, chapter III, pp. 108–117: Glyndŵr and Lord Grey of Ruthin", _BRAD,
   ("Grey took the common of Croesau from Owain’s estate of Glyndyfrdwy; Owain won his case in the king’s court in "
    "London, but under Henry IV Grey seized it again and Owain’s suit to the Parliament of 1400 was dismissed, though the "
    "Bishop of St Asaph warned against it. Grey kept back the king’s summons to the Scottish war until too late, and got "
    "leave to act against Owain.",
    "Cymerodd Grey gomin Croesau oddi ar stad Glyndyfrdwy; enillodd Owain ei achos yn llys y brenin yn Llundain, ond dan "
    "Harri IV cipiodd Grey y tir eto a gwrthodwyd cais Owain i Senedd 1400, er i Esgob Llanelwy rybuddio yn ei erbyn. Daliodd "
    "Grey wŷs y brenin i’r rhyfel yn yr Alban yn ôl nes ei bod yn rhy hwyr, a chafodd ganiatâd i weithredu yn erbyn Owain."),
   _BU)
_c("t3pc-brad-ruthin1400", _BH, "Owen Glyndwr, chapter III, pp. 120–125: the rising of 1400", _BRAD,
   ("Grey and Lord Talbot of Chirk came on Owain’s house so suddenly that he barely escaped to the woods. Declared Prince "
    "of Wales, with Iolo Goch beside him, Owain fell on Ruthin on a fair day, then went east into Shropshire; the king was at "
    "Shrewsbury about 24 September.",
    "Daeth Grey a’r Arglwydd Talbot o’r Waun ar dŷ Owain mor sydyn nes mai prin y dihangodd i’r coed. Wedi ei gyhoeddi’n "
    "Dywysog Cymru, ac Iolo Goch wrth ei ochr, ymosododd Owain ar Ruthun ar ddydd ffair, yna aeth i’r dwyrain i swydd "
    "Amwythig; roedd y brenin yn Amwythig tua 24 Medi."), _BU)
_c("t3pc-brad-greytaken", _BH, "Owen Glyndwr, pp. 156–159: the capture and ransom of Lord Grey", _BRAD,
   ("On the last day of January, says Adam of Usk, Owain appeared before Ruthin, drew Grey out and took him, near Ruthin "
    "or at Bryn Saith Marchog by one tradition, and held him at Dolbadarn. The ransom was ten thousand marks; after nearly a "
    "year a royal commission agreed six thousand within a month, with hostages including Grey’s eldest son for the rest; "
    "the manor of Hertleigh in Kent was to be sold, Grey swore never to bear arms against Owain, and Hardyng wrote that it "
    "left him poor all his life.",
    "Ar ddiwrnod olaf Ionawr, medd Adda o Frynbuga, daeth Owain gerbron Rhuthun, denodd Grey allan a’i ddal, ger Rhuthun neu "
    "ym Mryn Saith Marchog yn ôl un traddodiad, a’i gadw yn Nolbadarn. Deng mil o farciau oedd y pridwerth; wedi bron i "
    "flwyddyn cytunodd comisiwn y brenin ar chwe mil o fewn mis, a gwystlon, gan gynnwys mab hynaf Grey, am y gweddill; "
    "roedd maenor Hertleigh yng Nghaint i’w gwerthu, tyngodd Grey na ddygai arfau yn erbyn Owain byth eto, ac ysgrifennodd "
    "Hardyng iddo fod yn dlawd weddill ei oes."), _BU)
_c("t3pc-brad-hotspur", _BH, "Owen Glyndwr, pp. 141–142: Hotspur at Cadair Idris", _BRAD,
   ("At the end of May Hotspur, with the Earl of Arundel and Sir Hugh Browe, went against a force of Glyndŵr’s men in arms "
    "around Dolgellau; an indecisive action was fought at the foot of Cadair Idris, and Percy soon gave up his Welsh "
    "appointments and left for the Scottish border. On 17 May he had written from Denbigh that without money he must resign and "
    "leave the country by the end of the month.",
    "Ar ddiwedd Mai aeth Hotspur, gydag Iarll Arundel a Syr Hugh Browe, yn erbyn llu o wŷr Glyndŵr dan arfau o amgylch "
    "Dolgellau; ymladdwyd brwydr ddiderfyn wrth droed Cadair Idris, ac yn fuan rhoes Percy ei swyddi yng Nghymru heibio a "
    "mynd i ffin yr Alban. Ar 17 Mai roedd wedi ysgrifennu o Ddinbych y byddai’n rhaid iddo, heb arian, ymddiswyddo a gadael "
    "y wlad erbyn diwedd y mis."), _BU)
_c("t3pc-brad-hyddgen", _BH, "Owen Glyndwr, pp. 144–145: Mynydd Hyddgant", _BRAD,
   ("About fifteen hundred Flemings from the south surprised Owain encamped on Mynydd Hyddgant, a hill of the Pumlumon "
    "group, with fewer than five hundred men; he attacked so fiercely that he and most of his band broke out, leaving two "
    "hundred of the enemy dead. Bradley calls the feat worth five thousand men to Owain.",
    "Daeth tua mil a hanner o Fflemiaid o’r de ar warthaf Owain yn ei wersyll ar Fynydd Hyddgant, un o fryniau Pumlumon, a "
    "llai na phum cant o wŷr ganddo; ymosododd mor ffyrnig nes iddo ef a’r rhan fwyaf o’i fintai dorri allan, gan adael dau "
    "gant o’r gelyn yn farw. Dywed Bradley fod y gamp yn werth pum mil o wŷr i Owain."), _BU)
_c("t3pc-brad-pilleth", _BH, "Owen Glyndwr, pp. 170–172: the battle at Pilleth", _BRAD,
   ("Late in May Glyndŵr led a large force through Montgomery and Radnor to the Herefordshire border; Mortimer met the "
    "Welsh in a narrow valley at Pilleth near Knighton, where, led by Rhys Gethin, they drove his army down the valley of the "
    "Lugg below Pilleth hill, and Mortimer was taken. In a footnote Bradley tells of farmers finding masses of bones on the "
    "slope of Bryn Glas, after which the spot was left unploughed and a grove of trees planted on it.",
    "Ddiwedd Mai arweiniodd Glyndŵr lu mawr drwy Drefaldwyn a Maesyfed i ffin swydd Henffordd; cyfarfu Mortimer â’r Cymry "
    "mewn cwm cul ym Mhilalau ger Trefyclawdd, lle, dan Rys Gethin, y gyrasant ei fyddin i lawr dyffryn Llugwy islaw bryn "
    "Pilalau, a daliwyd Mortimer. Mewn troednodyn mae Bradley yn sôn am ffermwyr yn dod o hyd i bentyrrau o esgyrn ar lethr "
    "Bryn Glas, ac wedi hynny gadawyd y llecyn heb ei aredig a phlannu llwyn o goed arno."), _BU)
_c("t3pc-brad-mortimer", _BH, "Owen Glyndwr, pp. 172–173 and 182–184: Mortimer, his ransom and his alliance", _BRAD,
   ("Henry would not allow Mortimer to be ransomed, and Hotspur quarrelled with him over it. Towards the end of November, "
    "the monk of Evesham says, Mortimer married Glyndŵr’s fourth daughter, Jane, and on 13 December he wrote in French, "
    "‘at Melenyth’, to his tenants of Radnor and Presteigne that he had joined Owain’s quarrel, which he thought good and "
    "reasonable.",
    "Ni chaniatâi Harri i Fortimer gael ei ryddhau am bridwerth, a ffraeodd Hotspur ag ef ynghylch hynny. Tua diwedd "
    "Tachwedd, medd mynach Evesham, priododd Mortimer â phedwaredd ferch Glyndŵr, Jane, ac ar 13 Rhagfyr ysgrifennodd yn "
    "Ffrangeg, ‘ym Melenyth’, at ei denantiaid ym Maesyfed a Llanandras ei fod wedi ymuno â chweryl Owain, a’i fod yn ei "
    "gyfrif yn dda ac yn rhesymol."), _BU)
_c("t3pc-brad-brecon", _BH, "Owen Glyndwr, pp. 190–195: Brecon in the summer of 1403", _BRAD,
   ("The Constable of Dinefwr wrote to his brother, Constable of Brecon, that Glyndŵr held the country with 8,240 spears and "
    "that his garrison would gladly steal away to Brecon, whose castle was better able to hold out. John Faireford, Receiver "
    "of Brecon, wrote that Owain was at Llandovery and marching on Brecon, that ‘all the Welsh nation’ was with him, and "
    "that the men of the lordship lay near the town; the sheriff of Hereford was ordered to relieve the siege, and reported "
    "that the Welsh meant to come again with a great multitude.",
    "Ysgrifennodd Cwnstabl Dinefwr at ei frawd, Cwnstabl Aberhonddu, fod Glyndŵr yn dal y wlad â 8,240 o waywffyn a bod ei "
    "garsiwn yn barod i sleifio i Aberhonddu, lle’r oedd y castell yn gryfach. Ysgrifennodd John Faireford, Derbynnydd "
    "Aberhonddu, fod Owain yn Llanymddyfri ac ar ei ffordd i Aberhonddu, fod ‘holl genedl Cymru’ gydag ef, a bod gwŷr yr "
    "arglwyddiaeth yn gorwedd ger y dref; gorchmynnwyd siryf Henffordd i godi’r gwarchae, ac adroddodd fod y Cymry am ddod "
    "eto â thyrfa fawr."), _BU)
_c("t3pc-brad-castles", _BH, "Owen Glyndwr, pp. 212 and 216–217: the castles of the south held against Owain", _BRAD,
   ("After his fourth expedition Henry, at Hereford, ordered stores from Bristol for the hard-pressed castles of south Wales, "
    "among them Llandovery, Crickhowell, Tretower, Abergavenny, Brecon, Caerphilly and Pembroke; Lady Despenser kept Caerphilly, "
    "a Beauchamp Abergavenny, Lord Audley held Llandovery, John Pauncefote "
    "Crickhowell and James Berkeley Tretower.",
    "Wedi ei bedwaredd ymgyrch gorchmynnodd Harri, yn Henffordd, gyflenwadau o Fryste i gestyll caeth y de, yn eu plith "
    "Llanymddyfri, Crucywel, Tretŵr, y Fenni ac Aberhonddu; daliai’r Arglwydd Audley Lanymddyfri, John Pauncefote Grucywel a "
    "James Berkeley Dretŵr."), _BU)
_c("t3pc-brad-mach", _BH, "Owen Glyndwr, pp. 220–221 and 223: the parliament at Machynlleth", _BRAD,
   ("The first of Owain’s parliaments met at Machynlleth as the more convenient meeting place for the Welsh: four persons "
    "of consequence came from each cantref to gather round the throne of a crowned prince of their own race. Tradition "
    "points to a long, low, thick-walled house nearly opposite the gates of Plas Machynlleth as the place where it met.",
    "Cyfarfu’r gyntaf o seneddau Owain ym Machynlleth fel y man cyfleusaf i’r Cymry: daeth pedwar gŵr o bwys o bob cantref "
    "i ymgasglu o amgylch gorsedd tywysog coronog o’u cenedl eu hunain. Mae traddodiad yn dangos tŷ hir, isel, trwchus ei "
    "furiau, bron gyferbyn â phyrth Plas Machynlleth, fel y lle y cyfarfu."), _BU)
_c("t3pc-brad-france", _BH, "Owen Glyndwr, pp. 223–225: Dolgellau and the treaty with France, 1404", _BRAD,
   ("After the parliament Owain moved with his councillors to Dolgellau and sent Gruffudd Yonge, doctor of laws, his "
    "chancellor, and John Hanmer, his brother-in-law, to France; they were received in friendly fashion in Paris and the "
    "treaty was signed on 14 July at the house of the Chancellor of France, and ratified on 12 January following at "
    "Llanbadarn. Owain’s seal showed him seated with sceptre and globe and had recently been taken as the arms of "
    "Machynlleth; he sent Charles a list of the harbours and roads of Wales, and Charles sent him a gilded helmet, a cuirass "
    "and a sword. The treaty letter is dated at Dolgellau, 10 May 1404, ‘in the fourth year of our principality’, and begins "
    "‘Owen by the grace of God, Prince of Wales’. Owain wrote to Henry Dwnn that victory was coming, and the Bishop of St "
    "Asaph came over to his side.",
    "Wedi’r senedd symudodd Owain gyda’i gynghorwyr i Ddolgellau ac anfon Gruffudd Yonge, doethur yn y gyfraith, ei "
    "ganghellor, a John Hanmer, ei frawd-yng-nghyfraith, i Ffrainc; fe’u croesawyd yn gyfeillgar ym Mharis a llofnodwyd y "
    "cytundeb ar 14 Gorffennaf yn nhŷ Canghellor Ffrainc, a’i gadarnhau ar 12 Ionawr wedyn yn Llanbadarn. Dangosai sêl Owain "
    "ef yn eistedd â theyrnwialen a phelen, a mabwysiadwyd hi’n ddiweddar yn arfau Machynlleth; anfonodd at Siarl restr o "
    "borthladdoedd a ffyrdd Cymru, a rhoes Siarl iddo helm euraid, llurig a chleddyf. Ysgrifennodd Owain at Harri Dwnn fod y "
    "fuddugoliaeth yn dod, a daeth Esgob Llanelwy drosodd ato."), _BU)
_c("t3pc-brad-indenture", _BH, "Owen Glyndwr, pp. 265–268: the Tripartite Indenture", _BRAD,
   ("The indenture between Owain, the Earl of Northumberland and Edmund Mortimer gave Owain and his heirs all Wales, bounded "
    "by the Severn to the north gate of Worcester, then to the ash tree called in Welsh Onnen Meigion on the road from "
    "Bridgnorth to Kinver, and so by the old way to the sources of the Trent and the Mersey. Who framed it is not known; "
    "perhaps Glyndŵr himself, Bradley thinks. The three lords swore on the holy body of the Lord and the gospels, set their "
    "seals to it, and agreed that the third should settle any quarrel between the other two.",
    "Rhoddai’r cytundeb rhwng Owain, Iarll Northumberland ac Edmund Mortimer Gymru gyfan i Owain a’i etifeddion, a’i ffin ar "
    "hyd Hafren hyd borth gogleddol Caerwrangon, yna at yr onnen a elwir yn Gymraeg Onnen Meigion ar y ffordd o Bridgnorth i "
    "Kinver, ac felly ar hyd yr hen ffordd at darddiad Trent a Merswy. Nid yw’n hysbys pwy a’i lluniodd; Glyndŵr ei hun, "
    "efallai, medd Bradley. Tyngodd y tri arglwydd ar gorff sanctaidd yr Arglwydd a’r efengylau, gosod eu seliau arni, a "
    "chytuno mai’r trydydd a setlai unrhyw ffrae rhwng y ddau arall."), _BU)
_c("t3pc-brad-pennal", _BH, "Owen Glyndwr, pp. 269–275: the Pennal letter of 1406", _BRAD,
   ("In the spring of 1406 Owain’s headquarters seem to have been at Machynlleth, and the letter was written from Pennal, "
    "about four miles away, as the last of the French were leaving Wales. In the papal schism, after a council of the "
    "princes of his race, prelates and clergy, Owain chose the pope of Avignon and asked for many favours for the Church of "
    "Wales; the letter, kept in the French archives at Paris, bears an imperfect yellow seal on a double string inscribed "
    "‘Owenus Dei Gratia princeps Walliae’, and is dated the last day of March 1406, ‘the sixth of our reign’. Owain also asked the pope to sanction a crusade against Henry of Lancaster for burning churches and putting Welsh clergy, friars among them, to death. France had never recognised Henry as a brother king, but troubles at home now eased its quarrel with England, and Owain’s hope of French help grew fainter.",
    "Yng ngwanwyn 1406 ymddengys mai ym Machynlleth yr oedd pencadlys Owain, ac ysgrifennwyd y llythyr o Bennal, tua phedair "
    "milltir i ffwrdd, wrth i’r olaf o’r Ffrancod adael Cymru. Yn yr ymraniad rhwng y pabau, wedi cyngor o dywysogion ei "
    "genedl, prelatiaid a chlerigwyr, dewisodd Owain bab Avignon a gofyn am lawer ffafr i Eglwys Cymru; mae’r llythyr, a "
    "gedwir yn archifau Ffrainc ym Mharis, yn dwyn sêl felen anghyflawn ar linyn dwbl ac arni ‘Owenus Dei Gratia princeps "
    "Walliae’, ac fe’i dyddiwyd ddiwrnod olaf Mawrth 1406, ‘chweched flwyddyn ein teyrnasiad’."), _BU)
_c("t3pc-brad-shires", _BH, "Owen Glyndwr, pp. 315–317: the Acts of Union and the new shires", _BRAD,
   ("By an Act of 1535 the Lordship Marcher system was swept away and the counties of Denbigh, Montgomery, Monmouth, "
    "Glamorgan, Brecon and Radnor were formed; the Welsh people had petitioned Henry VIII to end the disorders and grant "
    "them representation in Parliament. Brecon took its name from the old lordship of Brycheiniog.",
    "Drwy Ddeddf 1535 diddymwyd trefn arglwyddiaethau’r Mers a ffurfiwyd siroedd Dinbych, Trefaldwyn, Mynwy, Morgannwg, "
    "Brycheiniog a Maesyfed; roedd pobl Cymru wedi deisebu Harri VIII i roi terfyn ar yr anhrefn a rhoi iddynt gynrychiolaeth "
    "yn y Senedd. Cymerodd Brycheiniog ei henw o hen arglwyddiaeth Brycheiniog."), _BU)

# ---- Evans and Lewis
_c("t3pc-evans-tretower", ("Evans", "Evans"),
   "Wales and the Wars of the Roses, pp. 4, 147, 152–155, 204–205 and 209–210: the Vaughans of Tretower", _EV,
   ("Lewis Glyn Cothi was intimate with the Vaughans of Tretower. Roger Vaughan of Tretower received lands in Somerset, "
    "Devon and Dorset, and his son Thomas became receiver of Brecknock, Hay and Huntington; Crickhowell and Tretower were "
    "held by William Herbert. Lewis Glyn Cothi’s ode tells how Vaughan, having given valiant support to Edward, would help "
    "Richard to keep the Rose; Buckingham’s power in Wales threatened the Vaughans in Brecknock and Gower, and after his fall "
    "Thomas Vaughan became steward of Brecknock and Roger Vaughan received Penkelly and Bronllys. Evans values the poets, "
    "welcome guests of the gentry, as witnesses of their age.",
    "Roedd Lewys Glyn Cothi yn gyfeillgar â Fychaniaid Tretŵr. Cafodd Roger Vaughan o Dretŵr diroedd yng Ngwlad yr Haf, "
    "Dyfnaint a Dorset, a daeth ei fab Thomas yn dderbynnydd Brycheiniog, y Gelli a Huntington; William Herbert a ddaliai "
    "Grucywel a Thretŵr. Dywed awdl Lewys Glyn Cothi fod Vaughan, wedi rhoi cymorth dewr i Edward, am helpu Rhisiart i gadw’r "
    "Rhosyn; roedd grym Buckingham yng Nghymru yn fygythiad i’r Fychaniaid ym Mrycheiniog a Gŵyr, ac wedi ei gwymp daeth "
    "Thomas Vaughan yn stiward Brycheiniog a chafodd Roger Vaughan Bencelli a Brynllys. Mae Evans yn gwerthfawrogi’r beirdd, "
    "gwesteion croesawus y bonedd, fel tystion i’w hoes."), _EU)
_c("t3pc-lewis-brecknock", ("Lewis 1849", "Lewis 1849"), "Brecknock, in A Topographical Dictionary of Wales (1849), pp. 92–125",
   ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online"),
   ("In 1404 Lord Audley and the Earl of Warwick were commissioned to defend the castle, town and lordship of Brecknock for a "
    "year with 100 men-at-arms and 300 mounted bowmen; Henry IV gave the burgesses their first royal charter. The Duke of "
    "Buckingham’s charter of 1448 limited the privileges to English burgesses; in 1483 Richard III ordered Sir Thomas "
    "Vaughan of Tretower to attack Brecknock Castle. Christ College grew from Bishop Beck’s plan of 1283 and Bishop Gower’s "
    "college at Abergwili of 1331, moved to the Dominican friary at Brecon by Henry VIII in 1531; Bishop Lucy rebuilt part of "
    "its church after the Restoration, and a worn stone there remembered the father of Sir Dafydd Gam.",
    "Yn 1404 comisiynwyd yr Arglwydd Audley ac Iarll Warwick i amddiffyn castell, tref ac arglwyddiaeth Aberhonddu am "
    "flwyddyn gyda 100 o wŷr arfog a 300 o saethwyr bwa hir ar geffylau; rhoddodd Harri IV eu siarter frenhinol gyntaf i’r "
    "bwrdeisiaid. Cyfyngodd siarter Dug Buckingham yn 1448 y breintiau i fwrdeisiaid o Saeson; yn 1483 gorchmynnodd "
    "Rhisiart III i Syr Thomas Vaughan o Dretŵr ymosod ar gastell Aberhonddu. Tyfodd Coleg Crist o gynllun yr Esgob Beck yn "
    "1283 a choleg yr Esgob Gower yn Abergwili yn 1331, a symudwyd gan Harri VIII i frodordy’r Dominiciaid yn Aberhonddu yn "
    "1531; ailgododd yr Esgob Lucy ran o’i eglwys wedi’r Adferiad, ac roedd carreg dreuliedig yno yn coffáu tad Syr Dafydd "
    "Gam."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp92-125")

_c("t3pc-lewis-mach", ("Lewis 1849", "Lewis 1849"), "Machynlleth (Machynllaeth), in A Topographical Dictionary of Wales (1849), pp. 179–186",
   ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online"),
   ("The parish had three townships, Machynlleth or Y Dre, Is-y-Garreg and Uwch-y-Garreg, and 9,876 acres, 4,799 of them common "
    "or waste grazed by sheep, with peat in many parts. Lewis repeats the old view that the town was Maglona, where a captain "
    "of the Numerus Solensium was posted under Honorius, with Cefn Caer as its outwork, and says that in 1402 Owain "
    "assembled the estates of the principality here, where a parliament acknowledged his title and he was invested with the "
    "crown; Cefn Caer, ‘the ridge of the city’, about four miles off, had yielded Roman coins. At Uwch-y-Garreg was Pistyll Rhaiadr, a waterfall not surpassed in grandeur.",
    "Roedd tair trefgordd yn y plwyf, Machynlleth neu’r Dre, Is-y-Garreg ac Uwch-y-Garreg, a 9,876 erw, 4,799 ohonynt yn "
    "gomin neu dir gwyllt a borid gan ddefaid, a mawn mewn sawl man. Mae Lewis yn ailadrodd yr hen farn mai Maglona oedd y "
    "dref, lle gosodwyd capten y Numerus Solensium dan Honorius, a Chefn Caer yn allfa iddi, a dywed i Owain yn 1402 gynnull "
    "ystadau’r dywysogaeth yma, lle cydnabu senedd ei deitl a’i arwisgo â’r goron. Yn Uwch-y-Garreg roedd Pistyll Rhaeadr, "
    "rhaeadr heb ei hail o ran mawredd."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp179-186")
_c("t3pc-lloyd1-mach", _LH, "A History of Wales, vol. I, pp. 70–71 and p. 247, note 102: Cefn Caer and the name Machynlleth", _LLOYD,
   ("Camden’s suggestion that Machynlleth was the Roman Maglona ‘will not hold water for a moment’: Machynlleth is easily "
    "explained as the Plain of Cynllaith, and Maglona must be sought in the north of England. The first part of the name, "
    "from an old word for a field or plain, is seen also in Mathafarn, Mathrafal and Mallwyd.",
    "Nid yw awgrym Camden mai Maglona Rufeinig oedd Machynlleth yn dal dŵr o gwbl: hawdd egluro Machynlleth fel Maes "
    "Cynllaith, a rhaid chwilio am Maglona yng ngogledd Lloegr. Gwelir rhan gyntaf yr enw, o hen air am faes neu wastad, "
    "hefyd ym Mathafarn, Mathrafal a Mallwyd."), _L1)

_c("t3pc-brad-nannau", _BH, "Owen Glyndwr, pp. 165–166 and the list of illustrations: Nannau", _BRAD,
   ("Nannau, where Vaughans had lived for many centuries, was the most elevated country seat in Wales, some eight hundred "
    "feet above Dolgellau, which lies at the foot of its grounds; it was famous for the surpassing beauty of its outlook, which thousands "
    "came every year to enjoy: Cadair Idris to the south, the Barmouth estuary to the west, the valley of the Mawddach to the "
    "north and the twin peaks of the Arans to the east. Among the book’s pictures is one of ‘Owen’s Council House, Dolgelly’.",
    "Nannau, lle bu Fychaniaid yn byw ers canrifoedd lawer, oedd y plasty uchaf yng Nghymru, rhyw wyth gan troedfedd uwchben "
    "Dolgellau, sydd wrth droed ei dir; roedd yn enwog am harddwch eithriadol ei olygfa, y deuai miloedd bob blwyddyn i’w "
    "mwynhau: Cadair Idris i’r de, aber y Bermo i’r gorllewin, dyffryn Mawddach i’r gogledd a dau gopa’r Aran i’r dwyrain. "
    "Ymhlith lluniau’r llyfr mae un o ‘Owen’s Council House, Dolgelly’."), _BU)


# ---------------------------------------------------------------- Garth Celyn
ADD["place:garthcelyn"] = dict(
    en=[
        "## Dafydd’s Last Winter at Aber",
        "From the falls and the church of Bodfan the story turns back to the court in its own day, and to the son of Llywelyn the Great who died there. In 1245 King Henry III brought an army to the mouth of the Conwy and sat at Degannwy, facing Prince Dafydd ap Llywelyn across the river. J. E. Lloyd quotes a letter written from the king’s camp: the English, it said, lived ‘in watchings and fastings, in prayer, in cold and nakedness’, for fear of the sudden raids of the Cymry by night, and a halfpenny loaf could not be had for less than fivepence.[[cite:t3pc-lloyd2-1245]]",
        "When an Irish ship carrying wine ran onto a sandbank on the Welsh side of the Conwy, Dafydd’s men fought over it for some twenty-four hours and carried off most of its sixty casks. Behind the great wall of Eryri Dafydd would not yield, and on 26 October the king drew off. He left behind only his new castle at Degannwy, which was, in Matthew Paris’s words, a thorn in Dafydd’s eye.[[cite:t3pc-lloyd2-1245]]",
        "## The Buckler of Wales",
        "Before the war could begin again, Dafydd died at his court of Aber in Arllechwedd, on Sunday 25 February 1246. He left no son or daughter, and he was buried beside his father at Aberconwy, the abbey that had suffered for its loyalty to him. Lloyd judged that in his short reign Dafydd showed himself, in courage, prudence and leadership, no unworthy son of the great Llywelyn.[[cite:t3pc-lloyd2-1246]]",
        "The chronicler mourned him as the ‘buckler of Wales’, and the poet Dafydd Benfras sang his elegy. In Lloyd’s translation the poet calls him ‘a man who sowed the seed of joy for his people, of the right royal lineage of kings’, and grieves that ‘ashen of hue this day is the hand of bounty, the hand that last year kept the pass of Aberconwy’.[[cite:t3pc-lloyd2-1246]]",
        "## The Bridge of Boats, 1282",
        "In the last year of the princes the war came again to the water in front of Aber. Edward I took Anglesey with the help of the sailors of the Cinque Ports and threw a bridge of boats across the Menai near Bangor, so that he could shut Llywelyn ap Gruffudd and his brother Dafydd inside Eryri. On 6 November 1282 some sixteen knights and their followers tried to cross it, and the Cymry fell on them and overwhelmed them. Lloyd thought it no wonder that Llywelyn then brushed aside Archbishop Pecham’s offer of an English estate worth £1,000 a year.[[cite:t3pc-lloyd2-1282]]",
        "## From Aber to the Irfon",
        "Llywelyn knew that Edward meant to close the mountains in, as he had done in 1277. So he resolved to go south, where he could stir the country and draw the English away from Gwynedd, and in November he appeared in the uplands of Builth. There, on 11 December 1282, he fell beside the Irfon, almost alone, as he hurried back to the men who held the north bank of the river. Lloyd wrote that his death decided the struggle, for only Llywelyn ap Gruffudd could give life to the cause.[[cite:t3pc-lloyd2-1282]]",
        "So the court where Gwenllian was born in June, and where the answer to Canterbury was written in November, stands at the heart of the prince’s last year. The hall by the river, the sands and the falls are the same ground that Llywelyn rode out from on his last journey south.",
    ],
    cy=[
        "## Gaeaf olaf Dafydd yn Aber",
        "O’r rhaeadrau ac eglwys Bodfan mae’r hanes yn troi’n ôl at y llys yn ei ddydd ei hun, ac at fab Llywelyn Fawr a fu farw yno. Yn 1245 daeth y Brenin Harri III â byddin i aber afon Conwy ac eistedd yn Negannwy, gyferbyn â’r Tywysog Dafydd ap Llywelyn ar draws yr afon. Mae J. E. Lloyd yn dyfynnu llythyr o wersyll y brenin: roedd y Saeson, meddai, yn byw mewn gwylio ac ympryd, mewn gweddi, oerni a noethni, rhag cyrchoedd sydyn y Cymry liw nos, ac ni ellid cael torth ddimai am lai na phum ceiniog.[[cite:t3pc-lloyd2-1245]]",
        "Pan aeth llong Wyddelig yn cario gwin ar fanc tywod ar ochr Gymreig afon Conwy, bu gwŷr Dafydd yn ymladd amdani am ryw bedair awr ar hugain a dwyn y rhan fwyaf o’i thrigain casgen. Y tu ôl i fur mawr Eryri ni ildiai Dafydd, ac ar 26 Hydref ciliodd y brenin. Gadawodd ar ei ôl ei gastell newydd yn Negannwy yn unig, a hwnnw, yng ngeiriau Matthew Paris, yn ddraenen yn llygad Dafydd.[[cite:t3pc-lloyd2-1245]]",
        "## Tarian Cymru",
        "Cyn i’r rhyfel ailgychwyn bu farw Dafydd yn ei lys yn Aber yn Arllechwedd, ddydd Sul 25 Chwefror 1246. Ni adawodd fab na merch, a chladdwyd ef wrth ochr ei dad yn Aberconwy, yr abaty a ddioddefodd am ei ffyddlondeb iddo. Barnodd Lloyd fod Dafydd, yn ei deyrnasiad byr, wedi dangos ei fod, o ran dewrder, doethineb ac arweiniad, yn fab teilwng i Lywelyn Fawr.[[cite:t3pc-lloyd2-1246]]",
        "Galarodd y croniclydd amdano fel ‘tarian Cymru’, a chanodd y bardd Dafydd Benfras ei farwnad. Yng nghyfieithiad Saesneg Lloyd mae’r bardd yn ei alw’n ŵr a heuodd had llawenydd i’w bobl, o wir linach frenhinol, ac yn galaru bod llaw haelioni yn welw heddiw, y llaw a gadwodd fwlch Aberconwy y flwyddyn cynt.[[cite:t3pc-lloyd2-1246]]",
        "## Y bont gychod, 1282",
        "Ym mlwyddyn olaf y tywysogion daeth y rhyfel eto at y dŵr o flaen Aber. Cipiodd Edward I Fôn gyda chymorth morwyr y Cinque Ports a gosod pont o gychod ar draws y Fenai ger Bangor, er mwyn cau Llywelyn ap Gruffudd a’i frawd Dafydd i mewn yn Eryri. Ar 6 Tachwedd 1282 ceisiodd rhyw un ar bymtheg o farchogion a’u gwŷr ei chroesi, ac ymosododd y Cymry arnynt a’u trechu. Nid rhyfedd, ym marn Lloyd, i Lywelyn wedyn wrthod cynnig yr Archesgob Pecham o stad yn Lloegr gwerth £1,000 y flwyddyn.[[cite:t3pc-lloyd2-1282]]",
        "## O Aber i lan Irfon",
        "Gwyddai Llywelyn fod Edward am gau’r mynyddoedd i mewn, fel y gwnaeth yn 1277. Felly penderfynodd fynd i’r de, lle gallai godi’r wlad a thynnu’r Saeson oddi wrth Wynedd, ac ym mis Tachwedd ymddangosodd yn ucheldir Buellt. Yno, ar 11 Rhagfyr 1282, syrthiodd ar lan Irfon, bron ar ei ben ei hun, wrth frysio’n ôl at y gwŷr a ddaliai lan ogleddol yr afon. Ysgrifennodd Lloyd mai ei farw a benderfynodd y frwydr, oherwydd dim ond Llywelyn ap Gruffudd a allai roi bywyd i’r achos.[[cite:t3pc-lloyd2-1282]]",
        "Felly mae’r llys lle ganed Gwenllian ym mis Mehefin, a lle ysgrifennwyd yr ateb i Gaergaint ym mis Tachwedd, wrth galon blwyddyn olaf y tywysog. Y neuadd ger yr afon, y traeth a’r rhaeadrau yw’r un tir ag y marchogodd Llywelyn ohono ar ei daith olaf i’r de.",
    ],
)


# ---------------------------------------------------------------- Ruthin
ADD["town:town-ruthin"] = dict(
    en=[
        "## The Vale Before the Castle",
        "Long before the red castle, the Vale of Clwyd round Ruthin was the ground of Welsh lords. J. E. Lloyd tells that the cantref of Dyffryn Clwyd held three commotes, Dogfeiling or Rhuthun, Llannerch and Coleion. In 1118 Hywel ab Ithel, who ruled Rhos and Rhufoniog under Powys, made war on its lords, the sons of Owain ab Edwin, and brought Maredudd ap Bleddyn with four hundred men of Powys to help him. The battle was fought at Maes Maen Cymro, a mile north-west of Ruthin.[[cite:t3pc-lloyd2-maesmaen]]",
        "Hywel won the day, and Llywarch ab Owain fell, but Hywel himself was badly wounded and died six weeks later. No one of his line was left to take his place, and in time the two cantrefs passed into the hands of the sons of Gruffudd ap Cynan, the house of Gwynedd.[[cite:t3pc-lloyd2-maesmaen]] So Ruthin came into the land of the princes, and after the peace of 1277 the king himself gave Dafydd ap Gruffudd two of the Four Cantrefs, Rhufoniog and Dyffryn Clwyd, with the lordship of Hope.[[cite:t3pc-lloyd2-1277]] That is how the new castle came to be Dafydd’s, and after 1282 the Greys’.",
        "## The Quarrel Over Croesau",
        "A century later the Greys were still lords of Ruthin, and their castle became the place where the last great war of the Middle Ages in Wales began. A. G. Bradley, writing in 1901, tells that Owain Glyndŵr’s lands of Glyndyfrdwy, on the upper Dee, touched the lordship of Ruthin, held by Reginald, Lord Grey. Between them lay the upland common of Croesau, which had belonged to Owain’s estate. In Richard II’s time Grey took it for himself, and Owain carried the dispute peacefully to the king’s court in London, where his claim was found just and Grey was made to withdraw.[[cite:t3pc-brad-grey]]",
        "Owain was no small neighbour. His rents came to about two hundred pounds a year, and Bradley counts him probably one of the richest men of Welsh birth in his day. He held his lands straight from the king, with his own manor courts, and all the bards of his time praise the open-handed welcome of his halls. Few men in the north, Bradley thought, could show so clearly the generous hospitality of a Welsh lord beside the stiff solemnity of a Norman fortress such as Ruthin, and Owain had a gift for winning the love of the people of the upper Dee.[[cite:t3pc-brad-assize]]",
        "When Henry IV took the throne, Grey seized the land again. Once more Owain went to law and laid his case before the Parliament of spring 1400, but it was dismissed without a hearing. The Bishop of St Asaph, who knew his own country, warned the king’s council against provoking a man so powerful and so popular among his own people, but he was answered with scorn.[[cite:t3pc-brad-grey]]",
        "## The Summons That Never Came",
        "That summer Henry called his lords and gentry to march against the Scots, and Owain was among those summoned. Bradley tells that the summons was sent through Grey, as chief Marcher of north Wales, and that Grey kept it from Owain until it was too late for him either to join the army or to send word. Owain was then spoken of at court as a man who had failed the king, and Grey won leave to act against him.[[cite:t3pc-brad-grey]]",
        "Grey, with Lord Talbot of Chirk, then came so suddenly on Owain’s house that Owain only just had time to escape into the woods. For Bradley this was the last straw, and an evil day for Grey and for King Henry, for it gave Wales the hero she most cherishes.[[cite:t3pc-brad-ruthin1400]]",
        "## The Fair Day",
        "That year Owain was declared Prince of Wales by a strong body of followers, with his friend and poet, Iolo Goch, at his side. His first move was on Ruthin. He fell on the little town on a fair day and carried off the stock and goods gathered there, and from Ruthin he went east, crossing into western Shropshire and spreading alarm as far as Shrewsbury. King Henry, hurrying back from the north, reached Shrewsbury about 24 September.[[cite:t3pc-brad-ruthin1400]]",
        "## Grey Taken Prisoner",
        "Ruthin had not seen the last of Owain. On the last day of January, according to Adam of Usk, he crossed the hills from his own country, came down into the Vale of Clwyd and appeared before Ruthin. Every account agrees that he drew Grey out of his stronghold with a small force and then fell on him with far greater numbers. One old account says that Owain’s men hung their helmets on stakes in a wood to look like a small band, while they lay hidden on either side.[[cite:t3pc-brad-greytaken]]",
        "One tradition puts the fight close to Ruthin, another at Bryn Saith Marchog, ‘the hill of the seven knights’, half way to Corwen. Grey’s force was surrounded, and Grey himself was taken and carried off into the mountains of Eryri, where he was held in the castle of Dolbadarn. The king was greatly troubled, but rescue was out of the question, for the heart of Eryri, the natural fortress of the nation, was then, in Bradley’s words, almost as far beyond the reach of his arm as Greenland.[[cite:t3pc-brad-greytaken]]",
        "## Ten Thousand Marks",
        "Owain set Grey’s ransom at ten thousand marks, a sum hard to raise even for the greatest barons of the age. Grey’s captivity lasted nearly a year, and in October the king named a commission to treat with Owain for his release. Owain agreed to free him for six thousand marks paid within a month, with hostages, Grey’s eldest son among them, as surety for the other four thousand. To find the money the manor of Hertleigh in Kent was ordered to be sold, and Grey had to promise never again to bear arms against Owain.[[cite:t3pc-brad-greytaken]]",
        "The chronicler John Hardyng wrote that the ransom left Grey so poor all his life ‘that no power he had to werr ne strife’.[[cite:t3pc-brad-greytaken]] The lord who had taken Owain’s land had lost far more than a strip of upland common. The town he ruled was rebuilt, and in the years after the war, as the guilds and the market show, Ruthin grew again around the same castle, church and market place.",
    ],
    cy=[
        "## Y dyffryn cyn y castell",
        "Ymhell cyn y castell coch, tir arglwyddi Cymreig oedd Dyffryn Clwyd o amgylch Rhuthun. Dywed J. E. Lloyd fod tri chwmwd yng nghantref Dyffryn Clwyd: Dogfeiling neu Ruthun, Llannerch a Choleion. Yn 1118 rhyfelodd Hywel ab Ithel, a reolai Ros a Rhufoniog dan Bowys, yn erbyn ei arglwyddi, meibion Owain ab Edwin, gan ddod â Maredudd ap Bleddyn a phedwar cant o wŷr Powys i’w helpu. Ymladdwyd y frwydr ym Maes Maen Cymro, filltir i’r gogledd-orllewin o Ruthun.[[cite:t3pc-lloyd2-maesmaen]]",
        "Enillodd Hywel y dydd, a syrthiodd Llywarch ab Owain, ond clwyfwyd Hywel ei hun yn drwm a bu farw chwe wythnos wedyn. Nid oedd neb o’i linach ar ôl i gymryd ei le, a chyn hir aeth y ddau gantref i ddwylo meibion Gruffudd ap Cynan, tŷ Gwynedd.[[cite:t3pc-lloyd2-maesmaen]] Felly daeth Rhuthun i dir y tywysogion, ac wedi heddwch 1277 rhoddodd y brenin ei hun i Ddafydd ap Gruffudd ddau o’r Pedwar Cantref, Rhufoniog a Dyffryn Clwyd, gydag arglwyddiaeth yr Hob.[[cite:t3pc-lloyd2-1277]] Dyna sut y daeth y castell newydd yn eiddo i Ddafydd, ac wedi 1282 i’r Greys.",
        "## Y ffrae am Groesau",
        "Ganrif yn ddiweddarach roedd y Greys yn dal yn arglwyddi Rhuthun, a daeth eu castell yn fan cychwyn rhyfel mawr olaf yr Oesoedd Canol yng Nghymru. Dywed A. G. Bradley, yn 1901, fod tiroedd Owain Glyndŵr yng Nglyndyfrdwy, ar ran uchaf afon Dyfrdwy, yn ffinio ag arglwyddiaeth Rhuthun, a ddelid gan Reginald, Arglwydd Grey. Rhyngddynt gorweddai comin mynydd Croesau, a fu’n rhan o stad Owain. Yn nyddiau Rhisiart II cymerodd Grey y tir iddo’i hun, ac aeth Owain â’r ddadl yn heddychlon i lys y brenin yn Llundain, lle cafwyd bod ei hawl yn gyfiawn a gorfodwyd Grey i dynnu’n ôl.[[cite:t3pc-brad-grey]]",
        "Nid cymydog bach oedd Owain. Deuai ei renti i tua dau gant o bunnoedd y flwyddyn, ac mae Bradley yn ei gyfrif, yn ôl pob tebyg, ymhlith y cyfoethocaf o Gymry brodorol ei ddydd. Daliai ei diroedd yn syth gan y brenin, gyda’i lysoedd maenor ei hun, ac mae holl feirdd ei oes yn canmol croeso hael ei neuaddau. Ychydig o wŷr yn y gogledd, ym marn Bradley, a allai ddangos mor eglur letygarwch hael arglwydd Cymreig wrth ymyl difrifoldeb anystwyth caer Normanaidd fel Rhuthun, ac roedd gan Owain ddawn i ennill serch pobl blaenau Dyfrdwy.[[cite:t3pc-brad-assize]]",
        "Pan ddaeth Harri IV i’r orsedd, cipiodd Grey y tir eto. Unwaith eto aeth Owain at y gyfraith a gosod ei achos gerbron Senedd gwanwyn 1400, ond fe’i gwrthodwyd heb wrandawiad. Rhybuddiodd Esgob Llanelwy, a adwaenai ei wlad ei hun, gyngor y brenin rhag cythruddo gŵr mor bwerus ac mor boblogaidd ymhlith ei bobl ei hun, ond cafodd ateb dirmygus.[[cite:t3pc-brad-grey]]",
        "## Y wŷs na ddaeth",
        "Yr haf hwnnw galwodd Harri ei arglwyddi a’i fonheddwyr i ymgyrchu yn erbyn yr Albanwyr, ac roedd Owain ymhlith y rhai a wysiwyd. Dywed Bradley i’r wŷs gael ei hanfon drwy Grey, fel prif arglwydd y Mers yn y gogledd, ac i Grey ei chadw rhag Owain nes ei bod yn rhy hwyr iddo ymuno â’r fyddin nac anfon gair. Yna soniwyd am Owain yn y llys fel gŵr a fethodd y brenin, a chafodd Grey ganiatâd i weithredu yn ei erbyn.[[cite:t3pc-brad-grey]]",
        "Yna daeth Grey, gyda’r Arglwydd Talbot o’r Waun, ar dŷ Owain mor sydyn fel mai prin y cafodd Owain amser i ddianc i’r coed. I Bradley dyma’r gwelltyn olaf, a diwrnod drwg i Grey ac i’r Brenin Harri, oherwydd rhoddodd i Gymru yr arwr a drysora fwyaf.[[cite:t3pc-brad-ruthin1400]]",
        "## Dydd y ffair",
        "Y flwyddyn honno cyhoeddwyd Owain yn Dywysog Cymru gan gorff cryf o ddilynwyr, a’i gyfaill a’i fardd, Iolo Goch, wrth ei ochr. Ar Ruthun y bu ei ymosodiad cyntaf. Disgynnodd ar y dref fach ar ddydd ffair a dwyn ymaith y stoc a’r nwyddau a gasglwyd yno, ac o Ruthun aeth tua’r dwyrain, gan groesi i orllewin swydd Amwythig a chodi braw hyd Amwythig ei hun. Cyrhaeddodd y Brenin Harri, ar frys o’r gogledd, Amwythig tua 24 Medi.[[cite:t3pc-brad-ruthin1400]]",
        "## Dal Grey",
        "Nid dyna’r olaf a welodd Rhuthun o Owain. Ar ddiwrnod olaf Ionawr, yn ôl Adda o Frynbuga, croesodd y bryniau o’i wlad ei hun, disgyn i Ddyffryn Clwyd a dod gerbron Rhuthun. Cytuna pob hanes iddo ddenu Grey allan o’i gaer â llu bychan ac yna ymosod arno â niferoedd llawer mwy. Dywed un hen hanes i wŷr Owain hongian eu helmau ar bolion mewn coed i edrych fel mintai fach, tra cuddient hwy ar y naill ochr a’r llall.[[cite:t3pc-brad-greytaken]]",
        "Mae un traddodiad yn gosod yr ymladd yn ymyl Rhuthun, ac un arall ym Mryn Saith Marchog, hanner ffordd i Gorwen. Amgylchynwyd llu Grey, a daliwyd Grey ei hun a’i gludo i fynyddoedd Eryri, lle cadwyd ef yng nghastell Dolbadarn. Roedd y brenin yn ofidus iawn, ond nid oedd modd ei achub, oherwydd roedd calon Eryri, caer naturiol y genedl, bron mor bell o gyrraedd ei fraich bryd hynny, yng ngeiriau Bradley, â’r Ynys Las.[[cite:t3pc-brad-greytaken]]",
        "## Deng mil o farciau",
        "Gosododd Owain bridwerth Grey yn ddeng mil o farciau, swm anodd ei godi hyd yn oed i farwniaid mwyaf yr oes. Parhaodd caethiwed Grey bron i flwyddyn, ac ym mis Hydref enwodd y brenin gomisiwn i drafod ag Owain am ei ryddhau. Cytunodd Owain i’w ollwng yn rhydd am chwe mil o farciau o fewn mis, gyda gwystlon, mab hynaf Grey yn eu plith, yn feichiau am y pedair mil arall. I gael yr arian gorchmynnwyd gwerthu maenor Hertleigh yng Nghaint, a bu’n rhaid i Grey addo na ddygai arfau yn erbyn Owain byth eto.[[cite:t3pc-brad-greytaken]]",
        "Ysgrifennodd y croniclydd John Hardyng i’r pridwerth adael Grey mor dlawd weddill ei oes fel nad oedd ganddo nerth i ryfela nac ymryson.[[cite:t3pc-brad-greytaken]] Collodd yr arglwydd a gymerodd dir Owain lawer mwy na llain o gomin mynydd. Ailgodwyd y dref a reolai, ac yn y blynyddoedd wedi’r rhyfel, fel y dengys yr urddau a’r farchnad, tyfodd Rhuthun eto o amgylch yr un castell, eglwys a marchnadfa.",
    ],
)


# ---------------------------------------------------------------- Pennal
ADD["place:pennal"] = dict(
    en=[
        "## The Prince at Machynlleth, 1406",
        "The letter that brought the poet’s village into the great story was written in the spring of 1406. A. G. Bradley tells that Owain’s headquarters at that time seem to have been at Machynlleth, and that the letter was written from Pennal, about four miles from that old outpost of Powys. The last of the French soldiers who had landed the year before were just leaving Wales, and Owain, though disappointed in the help the King of France had sent, still looked to France for stronger support.[[cite:t3pc-brad-pennal]]",
        "Owain had lately returned from a meeting with the Earl of Northumberland and Lord Bardolph. Bradley sets beside it the agreement called the Tripartite Indenture, made between Owain, the Earl and Edmund Mortimer. By it Owain and his heirs were to have the whole of Wales, with a border running up the Severn to the north gate of Worcester, then to the ash tree called in Cymraeg Onnen Meigion, on the road from Bridgnorth to Kinver, and on by the old road to the sources of the Trent and the Mersey. Who drew it up is not known; Bradley thought it might have been Owain himself, who had studied law in his youth and was a ready writer. The three lords, the chronicler says, swore on the holy body of the Lord and on the gospels to keep every article, and set their seals to it; and they promised to settle any quarrel between two of them by the judgement of the third.[[cite:t3pc-brad-indenture]]",
        "## Two Popes",
        "The letter of Pennal belongs to the years of the great split in the Church. For nearly thirty years there had been two rival popes, one at Rome and one at Avignon, and Catholic Europe was divided between them. France and Spain held to the pope of Avignon and England to the pope of Rome, while Scotland, as Bradley puts it, took the side opposite to England as a matter of course. Owain now offered to bring Wales over to Avignon, to bind the King of France more firmly to his cause.[[cite:t3pc-brad-pennal]]",
        "In the letter he goes over the elections of the rival popes, the details of which the French king had sent him, and explains that Wales had followed the English lead in the past only because it had not been rightly told the facts. He tells Charles that he had held a council of the princes of his race, with the prelates and other clergy, and that they had decided to acknowledge Benedict XIII.[[cite:t3pc-brad-pennal]]",
        "## The Favours Owain Asked",
        "Then Owain set out the favours he hoped the King of France would win for Wales from the pope. The church censures laid on Wales, on himself and on his people were to be lifted, and they were to be released from the oaths sworn to the popes of Rome; the ordinations and appointments of their clergy were to be confirmed. St Davids was to be restored as a metropolitan church, as it had been from the time of Dewi himself, and the letter names twenty-four archbishops who had followed him there. Owain wrote that St Davids had once had under it the sees of Exeter, Bath, Hereford, Worcester, Leicester, Lichfield, St Asaph, Bangor and Llandaff.[[cite:t3pc-brad-pennal]]",
        "He asked that only clergy who could speak Cymraeg should be appointed, from the archbishop down to the curate; that the Welsh parish churches granted to English monasteries and colleges should be given back; that his own chapel should keep all the freedoms it had enjoyed under his forefathers; and that he might found two universities, one for the north and one for the south. Last of all he asked for full pardon of sins for himself, his heirs, his subjects and his men of whatever nation, for as long as the war lasted.[[cite:t3pc-brad-pennal]]",
        "## The Yellow Seal",
        "The letter is a long one, covering many folio pages of Latin, and when Bradley wrote in 1901 it had never been printed. It is kept in Paris among the archives of the French state, and Bradley worked from a copy at the Record Office in London. From it, by a double string, hangs an imperfect yellow seal bearing the words ‘Owenus Dei Gratia princeps Walliae’, Owain by the grace of God Prince of Wales.[[cite:t3pc-brad-pennal]]",
        "It is dated the last day of March in the year 1406, ‘the sixth of our reign’. On the back a note in Latin records that this is the letter in which Owain, Prince of Wales, acknowledged obedience to ‘our Pope’, the pope of the French king.[[cite:t3pc-brad-pennal]]",
        "## A Crusade Against the Usurper",
        "The letter was not only about the Church. Owain called on Benedict to proclaim a crusade, in the usual form, against Henry of Lancaster, whom he named a usurper, for burning churches and cathedrals and for beheading, hanging and quartering the clergy of Wales, the mendicant friars among them. In Owain’s eyes Henry was a schismatic too, for he held to the pope of Rome.[[cite:t3pc-brad-pennal]]",
        "Yet the help Owain hoped for was slipping away. France had never recognised Henry as a brother king, and for years there had been fighting in the Channel and raids on either coast. But troubles inside France now began to ease its quarrel with England, and, as Bradley writes, Owain’s chances of help from France grew fainter.[[cite:t3pc-brad-pennal]] The plan he wrote at Pennal, for a free Church and a free nation, was all the bolder for being made in such a year.",
        "## A Statesman’s Plan",
        "For Bradley the plan for two universities was one of many signs that Owain was not only a hero of the battlefield and an enemy of tyrants, but a man who had the gift of building a state, had he been given the chance to prove it. He noted that the Wales of his own day, proud of its zeal for learning, liked to point to Glyndŵr as the first to call for a national university, a hope that had only lately been fulfilled.[[cite:t3pc-brad-pennal]]",
        "So the letter written in this small village by the Dyfi reached far beyond it: to the King of France, to the pope at Avignon, and to the colleges that Wales would build centuries later. The church of St Peter ad Vincula, where Owain’s clergy gathered in Lent 1406, keeps a copy of it today, sealed with a cast of the seal that Owain set upon the original.",
    ],
    cy=[
        "## Y tywysog ym Machynlleth, 1406",
        "Yng ngwanwyn 1406 yr ysgrifennwyd y llythyr a ddaeth â phentref y bardd i’r hanes mawr. Dywed A. G. Bradley ei bod yn ymddangos mai ym Machynlleth yr oedd pencadlys Owain bryd hynny, ac i’r llythyr gael ei ysgrifennu o Bennal, tua phedair milltir o’r hen allbost hwnnw o Bowys. Roedd yr olaf o’r milwyr Ffrengig a laniodd y flwyddyn cynt newydd adael Cymru, ac er ei siomi yn y cymorth a anfonodd Brenin Ffrainc, roedd Owain yn dal i edrych at Ffrainc am gefnogaeth gryfach.[[cite:t3pc-brad-pennal]]",
        "Roedd Owain newydd ddychwelyd o gyfarfod ag Iarll Northumberland a’r Arglwydd Bardolph. Gesyd Bradley wrth ei ymyl y cytundeb a elwir y Cytundeb Tridarn, rhwng Owain, yr Iarll ac Edmund Mortimer. Drwyddo roedd Owain a’i etifeddion i gael Cymru gyfan, a’i ffin yn rhedeg i fyny Hafren hyd borth gogleddol Caerwrangon, yna at yr onnen a elwir yn Gymraeg Onnen Meigion, ar y ffordd o Bridgnorth i Kinver, ac ymlaen ar hyd yr hen ffordd at darddiad Trent a Merswy. Nid yw’n hysbys pwy a’i lluniodd; tybiai Bradley mai Owain ei hun, efallai, a fu’n astudio’r gyfraith yn ei ieuenctid ac a oedd yn ysgrifennwr parod. Tyngodd y tri arglwydd, medd y croniclydd, ar gorff sanctaidd yr Arglwydd ac ar yr efengylau i gadw pob erthygl, a gosod eu seliau arni; ac addawsant setlo unrhyw ffrae rhwng dau ohonynt drwy farn y trydydd.[[cite:t3pc-brad-indenture]]",
        "## Dau bab",
        "Perthyn llythyr Pennal i flynyddoedd yr hollt fawr yn yr Eglwys. Ers bron i ddeng mlynedd ar hugain bu dau bab yn cystadlu, un yn Rhufain ac un yn Avignon, a Chatholigion Ewrop wedi eu rhannu rhyngddynt. Glynai Ffrainc a Sbaen wrth bab Avignon a Lloegr wrth bab Rhufain, a chymerai’r Alban, fel y dywed Bradley, yr ochr groes i Loegr fel peth naturiol. Cynigiodd Owain yn awr ddod â Chymru drosodd at Avignon, er mwyn clymu Brenin Ffrainc yn dynnach wrth ei achos.[[cite:t3pc-brad-pennal]]",
        "Yn y llythyr mae’n mynd dros etholiadau’r pabau, y manylion a anfonodd brenin Ffrainc ato, ac yn egluro i Gymru ddilyn arweiniad Lloegr yn y gorffennol dim ond am na chafodd wybod y ffeithiau’n iawn. Dywed wrth Siarl iddo gynnal cyngor o dywysogion ei genedl, gyda’r prelatiaid a chlerigwyr eraill, ac iddynt benderfynu cydnabod Bened XIII.[[cite:t3pc-brad-pennal]]",
        "## Y ffafrau a geisiodd Owain",
        "Yna rhestrodd Owain y ffafrau y gobeithiai y byddai Brenin Ffrainc yn eu hennill i Gymru gan y pab. Roedd y ceryddon eglwysig a osodwyd ar Gymru, arno ef ac ar ei bobl i’w codi, a hwythau i’w rhyddhau o’r llwon a dyngwyd i babau Rhufain; roedd urddau a phenodiadau eu clerigwyr i’w cadarnhau. Roedd Tyddewi i’w hadfer yn eglwys fetropolitan, fel y bu er amser Dewi ei hun, ac mae’r llythyr yn enwi pedwar archesgob ar hugain a’i dilynodd yno. Ysgrifennodd Owain fod gan Dyddewi gynt dan ei hawdurdod esgobaethau Caerwysg, Caerfaddon, Henffordd, Caerwrangon, Caerlŷr, Caerlwytgoed, Llanelwy, Bangor a Llandaf.[[cite:t3pc-brad-pennal]]",
        "Gofynnodd mai dim ond clerigwyr a fedrai’r Gymraeg a benodid, o’r archesgob i lawr at y curad; fod eglwysi plwyf Cymru a roddwyd i fynachlogydd a cholegau yn Lloegr i’w rhoi’n ôl; fod ei gapel ei hun i gadw’r holl ryddid a fu ganddo dan ei hynafiaid; a’i fod yn cael sefydlu dwy brifysgol, un i’r gogledd ac un i’r de. Yn olaf gofynnodd am faddeuant pechodau iddo ef ei hun, i’w etifeddion, i’w ddeiliaid ac i’w wŷr o ba genedl bynnag, tra parhâi’r rhyfel.[[cite:t3pc-brad-pennal]]",
        "## Y sêl felen",
        "Mae’r llythyr yn un hir, yn llenwi llawer tudalen ffolio o Ladin, a phan ysgrifennai Bradley yn 1901 nid oedd erioed wedi ei argraffu. Fe’i cedwir ym Mharis ymhlith archifau gwladwriaeth Ffrainc, a gweithiodd Bradley o gopi yn y Swyddfa Gofnodion yn Llundain. Wrtho, ar linyn dwbl, mae sêl felen anghyflawn yn hongian, ac arni’r geiriau ‘Owenus Dei Gratia princeps Walliae’, Owain trwy ras Duw Tywysog Cymru.[[cite:t3pc-brad-pennal]]",
        "Fe’i dyddiwyd ddiwrnod olaf Mawrth yn y flwyddyn 1406, ‘chweched flwyddyn ein teyrnasiad’. Ar ei gefn mae nodyn yn Lladin yn cofnodi mai hwn yw’r llythyr y cydnabu Owain, Tywysog Cymru, ufudd-dod ynddo i ‘ein Pab’, sef pab brenin Ffrainc.[[cite:t3pc-brad-pennal]]",
        "## Croesgad yn erbyn y trawsfeddiannwr",
        "Nid am yr Eglwys yn unig yr oedd y llythyr. Galwodd Owain ar Fened i gyhoeddi croesgad, yn y dull arferol, yn erbyn Harri o Lancaster, a alwai’n drawsfeddiannwr, am losgi eglwysi a chadeirlannau ac am dorri pennau, crogi a chwarteru clerigwyr Cymru, y brodyr cardod yn eu plith. Yng ngolwg Owain roedd Harri hefyd yn rhwygwr, am ei fod yn glynu wrth bab Rhufain.[[cite:t3pc-brad-pennal]]",
        "Eto roedd y cymorth y gobeithiai Owain amdano yn llithro ymaith. Nid oedd Ffrainc erioed wedi cydnabod Harri yn frenin cyfartal, a bu ymladd yn y Môr Udd a chyrchoedd ar y ddwy lan ers blynyddoedd. Ond dechreuodd helyntion o fewn Ffrainc leddfu ei ffrae â Lloegr, ac, fel yr ysgrifenna Bradley, gwanhaodd gobeithion Owain am gymorth o Ffrainc.[[cite:t3pc-brad-pennal]] Roedd y cynllun a ysgrifennodd ym Mhennal, am Eglwys rydd a chenedl rydd, yn fwy beiddgar fyth am iddo gael ei wneud mewn blwyddyn felly.",
        "## Cynllun gwladweinydd",
        "I Bradley roedd y cynllun am ddwy brifysgol yn un o lawer arwydd nad arwr maes y gad a gelyn gormeswyr yn unig oedd Owain, ond gŵr a chanddo’r ddawn i adeiladu gwladwriaeth, pe câi’r cyfle i’w phrofi. Nododd fod Cymru ei ddydd ef, yn falch o’i sêl dros addysg, yn hoff o gyfeirio at Glyndŵr fel y cyntaf i alw am brifysgol genedlaethol, gobaith na chyflawnwyd ond yn ddiweddar.[[cite:t3pc-brad-pennal]]",
        "Felly cyrhaeddodd y llythyr a ysgrifennwyd yn y pentref bach hwn ar lan Dyfi ymhell y tu hwnt iddo: at Frenin Ffrainc, at y pab yn Avignon, ac at y colegau a godai Cymru ganrifoedd wedyn. Mae eglwys Sant Pedr ad Vincula, lle casglodd clerigwyr Owain yng Ngrawys 1406, yn cadw copi ohono heddiw, wedi ei selio â chast o’r sêl a osododd Owain ar y gwreiddiol.",
    ],
)


# ---------------------------------------------------------------- Machynlleth
ADD["town:town-machynlleth"] = dict(
    en=[
        "## Four Men From Every Cantref",
        "That working town grew up around a memory older than any of its mills. A. G. Bradley tells that in 1404 Owain Glyndŵr took Harlech, and that there is good reason to think he settled his family there and made it his headquarters. Yet the first of his parliaments met not at Harlech but at Machynlleth, as the more convenient meeting place for the people of all Wales.[[cite:t3pc-brad-mach]]",
        "To it came four persons of standing out of each cantref, the old unit by which the land was divided, to take counsel for what was to come and to gather round the throne on which they had now seated a crowned prince of their own race.[[cite:t3pc-brad-mach]] The men of the cantrefs of Gwynedd, Powys and the south met in this valley as one country under one prince.",
        "## The House on the Street",
        "Writing in 1901, Bradley says that tradition still pointed out the house where Owain’s parliament met. It stood nearly opposite the gates of Plas Machynlleth, a long, low building partly turned into a private house, with nothing to mark it out but the thickness of its walls. He called that gathering the first, and almost the only, approach to a parliament that ever met in Wales.[[cite:t3pc-brad-mach]] The thick-walled house he saw is the building that was restored and opened again in 1912, and that tells Owain’s story today.",
        "## The Seal of the Prince",
        "From Machynlleth Owain went on with his councillors to Dolgellau, and from there sent envoys to make a treaty with the King of France. The seal that Owain now used on all his acts showed him seated on a chair, with a forked beard, holding a sceptre in his right hand and a globe in his left. Bradley tells that this seal had lately been taken as the arms of the town of Machynlleth, so that the town took for its own the likeness of the prince who had held his parliament in its street.[[cite:t3pc-brad-france]]",
        "In the same months Owain wrote to Henry Dwnn, urging him to join the cause, and ended his letter: ‘Their sway is ending and victory coming to us, as from the first, none could doubt God had so ordered.’ Among the signs of his growing power that year, the Bishop of St Asaph, who had once warned the king’s council not to scorn Owain’s plea for justice, came over to his side.[[cite:t3pc-brad-france]]",
        "## The Fight on Hyddgen",
        "The road to that parliament had been opened in the hills above the town. At the start of the campaign of 1401, Bradley tells, about fifteen hundred Flemings from the south marched north into the mountains and surprised Owain encamped on Mynydd Hyddgant, a hill of the Pumlumon group, with fewer than five hundred men about him.[[cite:t3pc-brad-hyddgen]]",
        "Surrounded by three times his own number, Owain chose to fight. He put himself at the head of his men and attacked with such fury that he and most of his band broke through, leaving two hundred of the enemy dead on the mountain slope. Bradley judged that this feat of arms was worth five thousand men to Owain: it crowned his name and decided every wavering man in Wales in his favour, and it did more, perhaps, to rouse the country for Glyndŵr than even the songs of the poets.[[cite:t3pc-brad-hyddgen]] That is why a mural of Hyddgen hangs in the parliament house today.",
        "## Crowned Before the Estates",
        "The writers of the past told the story of the parliament in their own ways. Samuel Lewis, writing in 1849, put it in 1402, when Owain, after many victories, assembled the estates of the principality in the town. There, he wrote, a parliament solemnly acknowledged Owain’s title to rule Wales, and Owain was formally invested with the crown of that kingdom.[[cite:t3pc-lewis-mach]] Bradley, half a century later, set the gathering in 1404, after the fall of Harlech. Both agree on what mattered most: that in this valley the Cymry gathered to own a prince of their own.[[cite:t3pc-brad-mach]]",
        "## Maglona or the Plain of Cynllaith",
        "Lewis also repeated an older belief about the town’s beginnings. Some held that Machynlleth was Maglona, the Roman station where, in the reign of the Emperor Honorius, the captain of the Numerus Solensium was posted under the Duke of the Britains, with the fort of Cefn Caer, near Pennal, as its outwork. Lewis gave the name Cefn Caer as ‘the ridge of the city’, about four miles from the town, where remains of the outwork had once stood and Roman coins had been found from time to time.[[cite:t3pc-lewis-mach]] J. E. Lloyd would have none of it. Camden’s guess, he wrote, ‘will not hold water for a moment’: Machynlleth is easily explained as the Plain of Cynllaith, and Maglona must be looked for in the north of England. The first part of the name, an old word for a field or plain, is found also in Mathafarn, Mathrafal and Mallwyd.[[cite:t3pc-lloyd1-mach]]",
        "## The Hills of the Parish",
        "The plain lay in a ring of hills. In Lewis’s day the parish held three townships, Machynlleth itself, known as Y Dre, with Is-y-Garreg and Uwch-y-Garreg, and covered 9,876 acres. More than four thousand seven hundred of them were common or waste, grazed by great flocks of sheep on the slopes of the hills, while the lower ground was rich and fertile and peat was dug in many places. At Uwch-y-Garreg was Pistyll Rhaiadr, a waterfall that Lewis thought not surpassed in grandeur by any in Wales.[[cite:t3pc-lewis-mach]] It was from these hills and this plain that the four men of each cantref of Owain’s land looked down on the town in the year of the parliament.",
        "## The Ancient Capital",
        "So Machynlleth’s claim to be the ancient capital of Wales rests on real things: a victory in its hills, a parliament of the whole country in its street, and the seal of a prince in its arms. Two years after the parliament Owain was here again, with his headquarters in the town, when the letter of Pennal was sent to France from the village four miles down the Dyfi.[[cite:t3pc-brad-pennal]] The weavers, boatmen and chapel folk of later centuries lived their lives in the town where Wales had once gathered round its own prince.",
    ],
    cy=[
        "## Pedwar gŵr o bob cantref",
        "Tyfodd y dref brysur honno o amgylch cof hŷn nag unrhyw un o’i melinau. Dywed A. G. Bradley i Owain Glyndŵr gipio Harlech yn 1404, a bod rheswm da dros feddwl iddo osod ei deulu yno a gwneud ei bencadlys yno. Eto nid yn Harlech y cyfarfu’r gyntaf o’i seneddau ond ym Machynlleth, fel y man cyfarfod cyfleusaf i bobl Cymru gyfan.[[cite:t3pc-brad-mach]]",
        "Iddi daeth pedwar gŵr o bwys o bob cantref, yr hen uned y rhennid y wlad wrthi, i gymryd cyngor am yr hyn oedd i ddod ac i ymgasglu o amgylch yr orsedd lle roeddent bellach wedi gosod tywysog coronog o’u cenedl eu hunain.[[cite:t3pc-brad-mach]] Cyfarfu gwŷr cantrefi Gwynedd, Powys a’r de yn y dyffryn hwn fel un wlad dan un tywysog.",
        "## Y tŷ ar y stryd",
        "Yn 1901 dywed Bradley fod traddodiad yn dal i ddangos y tŷ lle cyfarfu senedd Owain. Safai bron gyferbyn â phyrth Plas Machynlleth, adeilad hir, isel, wedi ei droi’n rhannol yn dŷ preifat, heb ddim i’w nodi ond trwch ei furiau. Galwodd y cynulliad hwnnw y cyntaf, a bron yr unig, beth tebyg i senedd a gyfarfu erioed yng Nghymru.[[cite:t3pc-brad-mach]] Y tŷ trwchus ei furiau a welodd ef yw’r adeilad a adferwyd ac a agorwyd eto yn 1912, ac sy’n adrodd hanes Owain heddiw.",
        "## Sêl y tywysog",
        "O Fachynlleth aeth Owain ymlaen gyda’i gynghorwyr i Ddolgellau, ac oddi yno anfon cenhadon i wneud cytundeb â Brenin Ffrainc. Dangosai’r sêl a ddefnyddiai Owain bellach ar ei holl weithredoedd ef yn eistedd mewn cadair, a’i farf yn fforchog, yn dal teyrnwialen yn ei law dde a phelen yn ei law chwith. Dywed Bradley i’r sêl hon gael ei mabwysiadu’n ddiweddar yn arfau tref Machynlleth, fel y cymerodd y dref yn eiddo iddi ei hun lun y tywysog a gynhaliodd ei senedd yn ei stryd.[[cite:t3pc-brad-france]]",
        "Yn yr un misoedd ysgrifennodd Owain at Harri Dwnn yn ei annog i ymuno â’r achos, a gorffen ei lythyr drwy ddweud bod eu teyrnasiad hwy yn dod i ben a’r fuddugoliaeth yn dod atynt, fel na allai neb amau, o’r dechrau, mai felly yr ordeiniodd Duw. Ymhlith arwyddion ei rym cynyddol y flwyddyn honno, daeth Esgob Llanelwy, a rybuddiodd gyngor y brenin unwaith rhag dirmygu cais Owain am gyfiawnder, drosodd ato.[[cite:t3pc-brad-france]]",
        "## Yr ymladd ar Hyddgen",
        "Agorwyd y ffordd i’r senedd honno yn y bryniau uwchben y dref. Ar ddechrau ymgyrch 1401, medd Bradley, gorymdeithiodd tua mil a hanner o Fflemiaid o’r de i’r mynyddoedd a dod ar warthaf Owain yn ei wersyll ar Fynydd Hyddgant, un o fryniau Pumlumon, a llai na phum cant o wŷr o’i gwmpas.[[cite:t3pc-brad-hyddgen]]",
        "Ac yntau wedi ei amgylchynu gan deirgwaith ei nifer ei hun, dewisodd Owain ymladd. Rhoes ei hun ar flaen ei wŷr ac ymosod mor ffyrnig nes iddo ef a’r rhan fwyaf o’i fintai dorri drwodd, gan adael dau gant o’r gelyn yn farw ar lethr y mynydd. Barnai Bradley fod y gamp hon yn werth pum mil o wŷr i Owain: coronodd ei enw a throi pob gŵr petrus yng Nghymru o’i blaid, a gwnaeth fwy, efallai, i gynhyrfu’r wlad dros Glyndŵr na hyd yn oed caneuon y beirdd.[[cite:t3pc-brad-hyddgen]] Dyna pam mae murlun o Hyddgen yn nhŷ’r senedd heddiw.",
        "## Ei goroni gerbron yr ystadau",
        "Adroddodd awduron y gorffennol hanes y senedd yn eu ffyrdd eu hunain. Rhoddodd Samuel Lewis, yn 1849, hi yn 1402, pan gynullodd Owain, wedi llawer buddugoliaeth, ystadau’r dywysogaeth yn y dref. Yno, meddai, cydnabu senedd yn ddifrifol hawl Owain i reoli Cymru, ac arwisgwyd Owain yn ffurfiol â choron y deyrnas honno.[[cite:t3pc-lewis-mach]] Gosododd Bradley, hanner canrif yn ddiweddarach, y cynulliad yn 1404, wedi cwymp Harlech. Cytuna’r ddau ar yr hyn oedd bwysicaf: mai yn y dyffryn hwn yr ymgasglodd y Cymry i arddel tywysog o’u heiddo eu hunain.[[cite:t3pc-brad-mach]]",
        "## Maglona neu Faes Cynllaith",
        "Ailadroddodd Lewis hefyd hen gred am ddechreuadau’r dref. Daliai rhai mai Maglona oedd Machynlleth, yr orsaf Rufeinig lle gosodwyd capten y Numerus Solensium, yn nheyrnasiad yr Ymerawdwr Honorius, dan Ddug y Brythoniaid, a chaer Cefn Caer, ger Pennal, yn allfa iddi. Eglurodd Lewis yr enw Cefn Caer fel ‘cefn y ddinas’, tua phedair milltir o’r dref, lle bu olion yr allfa ar un adeg a lle cafwyd darnau arian Rhufeinig o bryd i’w gilydd.[[cite:t3pc-lewis-mach]] Ni fynnai J. E. Lloyd ddim o hyn. Nid yw dyfaliad Camden, meddai, yn dal dŵr o gwbl: hawdd egluro Machynlleth fel Maes Cynllaith, a rhaid chwilio am Maglona yng ngogledd Lloegr. Gwelir rhan gyntaf yr enw, hen air am faes neu wastad, hefyd ym Mathafarn, Mathrafal a Mallwyd.[[cite:t3pc-lloyd1-mach]]",
        "## Bryniau’r plwyf",
        "Gorweddai’r maes mewn cylch o fryniau. Yn nyddiau Lewis roedd tair trefgordd yn y plwyf, Machynlleth ei hun, a elwid y Dre, gydag Is-y-Garreg ac Uwch-y-Garreg, a 9,876 erw ynddo. Roedd dros bedair mil saith cant ohonynt yn gomin neu dir gwyllt, a phorai heidiau mawr o ddefaid ar lethrau’r bryniau, tra oedd y tir isel yn gyfoethog a ffrwythlon a mawn yn cael ei gloddio mewn sawl man. Yn Uwch-y-Garreg roedd Pistyll Rhaeadr, rhaeadr na thybiai Lewis fod yr un yng Nghymru yn rhagori arni o ran mawredd.[[cite:t3pc-lewis-mach]] O’r bryniau hyn a’r maes hwn yr edrychodd pedwar gŵr pob cantref o wlad Owain i lawr ar y dref ym mlwyddyn y senedd.",
        "## Yr hen brifddinas",
        "Felly mae hawl Machynlleth i fod yn hen brifddinas Cymru yn gorffwys ar bethau real: buddugoliaeth yn ei bryniau, senedd y wlad gyfan yn ei stryd, a sêl tywysog yn ei harfau. Ddwy flynedd wedi’r senedd roedd Owain yma eto, a’i bencadlys yn y dref, pan anfonwyd llythyr Pennal i Ffrainc o’r pentref bedair milltir i lawr Dyfi.[[cite:t3pc-brad-pennal]] Bu gwehyddion, cychwyr a phobl y capeli yn y canrifoedd wedyn yn byw eu bywydau yn y dref lle bu Cymru unwaith yn ymgasglu o amgylch ei thywysog ei hun.",
    ],
)


# ---------------------------------------------------------------- Dolgellau
ADD["town:town-dolgellau"] = dict(
    en=[
        "## Uchtryd’s Castle at Cymer",
        "Long before the visitors came for the mountains, the meeting of the rivers below the town had been fought over by princes. J. E. Lloyd tells that Cadwgan ap Bleddyn, in the years of his power in Powys, gave the cantref of Meirionnydd to Uchtryd ab Edwin to hold under him. When Owain ap Cadwgan died in 1116, Uchtryd resolved to be free, and began to build a castle at Cymer, the confluence of the Wnion and the Mawddach, to make sure of it. Einion ap Cadwgan and Gruffudd ap Maredudd took up the challenge at once, attacked Meirionnydd, destroyed the new castle and drove Uchtryd out.[[cite:t3pc-lloyd2-cymer1116]]",
        "Meirionnydd was then made part of the kingdom of Powys and ruled for seven years by Einion ap Cadwgan. When Einion died in 1123 his kinsmen quarrelled over who should follow him, and Cadwallon and Owain, the sons of Gruffudd ap Cynan, saw their chance and came into the cantref for Gwynedd.[[cite:t3pc-lloyd2-cymer1116]] From then on the vale of the Wnion was Gwynedd’s, and it was a grandson of that same Owain who gave the monks their land on the spot where Uchtryd’s castle had stood.",
        "## The Monks of Cymer",
        "In 1198 or 1199 the abbey of Cwm-hir sent out a new house to Meirionnydd. The land was given, probably by Maredudd ap Cynan, at the very confluence of the Mawddach and the Wnion where Uchtryd’s castle had once stood. Meirionnydd and Ardudwy were rich in the upland pastures the Cistercians loved, and Maredudd and his brother Gruffudd soon gave the abbey many a grassy vale between Trawsfynydd and Machynlleth, where, in Lloyd’s words, ‘little but the lowing of their herds and the bleating of their flocks broke the august silence of the mountains’.[[cite:t3pc-lloyd2-cymerabbey]]",
        "Llywelyn the Great, the friend of the Cistercians, gave charters to Cymer and to Aberconwy confirming to both houses their wide lands in Gwynedd.[[cite:t3pc-lloyd2-cymerabbey]] So the town grew up beside an abbey whose flocks covered the hills between the Wnion and the Dyfi.",
        "## Owain’s Assize Town",
        "By the fourteenth century Dolgellau was a town of the king’s law in the new county of Meirionnydd. A. G. Bradley tells that Owain Glyndŵr’s lands of Glyndyfrdwy lay in that county, and that Owain held them straight from the king, with manor courts of his own, going in weightier matters to the assize towns of Dolgellau and Harlech.[[cite:t3pc-brad-assize]] So Dolgellau was part of Owain’s world long before the rising.",
        "In the first years of the war the country round the town was with him. Bradley tells that at the end of May Henry Percy, the famous Hotspur, with the Earl of Arundel and Sir Hugh Browe, went at his own risk and cost against a force of Glyndŵr’s men in arms around Dolgellau. They fought at the foot of Cadair Idris, but the action settled nothing, and Hotspur went back to Denbigh. Finding no answer there to his calls for money and men, he soon gave up all his posts in Wales and left for the more familiar country of the Scottish border, where he and his father were wardens of the Eastern March. A few weeks before, on 17 May, he had written from Denbigh that unless money came soon he must give up his post and leave the country by the end of the month.[[cite:t3pc-brad-hotspur]]",
        "## Envoys to Paris",
        "In 1404 Owain came back to Dolgellau as Prince of Wales. Bradley tells that after dismissing his parliament at Machynlleth he moved with his chief councillors to the town, and that the main fruit of their meeting was a far more formal approach to the King of France than his letters of 1402. Owain had now put on the full mantle of royalty, and he wrote to Charles VI as a brother and an equal, offering an alliance to defend each other and to make war together. The letter is in Latin, dated at Dolgellau on 10 May 1404, ‘in the fourth year of our principality’, and it begins: ‘Owen by the grace of God, Prince of Wales’.[[cite:t3pc-brad-france]]",
        "His envoys were Gruffudd Yonge, doctor of laws and Owain’s chancellor, and John Hanmer, Owain’s brother-in-law. They crossed the sea safely and were received in the friendliest way in Paris. On 14 July, at the house of the Chancellor of France, the Count de la Marche signed the treaty for the French king together with Hanmer and Yonge, with several bishops looking on, and the two envoys signed for ‘our illustrious and most dread Lord, Owen, Prince of Wales’. The treaty was ratified on 12 January following at Llanbadarn, near Aberystwyth.[[cite:t3pc-brad-france]]",
        "Owain sent Charles a list of all the chief harbours and roads of Wales, and Charles sent back by the envoys gifts for their master, a gilded helmet, a cuirass and a sword, as a pledge of the help he had promised.[[cite:t3pc-brad-france]]",
        "## Nannau Above the Town",
        "Above the town, on the hill where the Vaughans of Nannau had lived for many centuries, stood the house that Bradley called the most elevated country seat in Wales, some eight hundred feet above Dolgellau, which lies at the foot of its grounds. It was famous, even in a land so rich in beauty, for the surpassing loveliness of its outlook, which people from every part of Britain came in thousands every year to enjoy. To the south the great mass of Cadair Idris rose straight above it; to the west the Barmouth estuary gleamed towards the sea through woods and mountains; to the north the valley of the rushing Mawddach opened deep into the hills; and to the east the twin peaks of the Arans filled the sky, above the woods through which the Wnion came tumbling down to the sea.[[cite:t3pc-brad-nannau]] When Bradley wrote his life of Owain in 1901, he also put in it a picture of ‘Owen’s Council House, Dolgelly’, the old building in the town where the prince was believed to have met his councillors.[[cite:t3pc-brad-nannau]] The family of Meurig Fychan, whose stone figure lies in the church below, looked out from there over the vale where Owain’s envoys had set out for France. So the letters that left Dolgellau ‘in the fourth year of our principality’ brought a prince of Wales into alliance with one of the great kings of Europe, and the town in the meadow of the hazel grove keeps its own place in that story.",
    ],
    cy=[
        "## Castell Uchtryd yng Nghymer",
        "Ymhell cyn i’r ymwelwyr ddod am y mynyddoedd, bu tywysogion yn ymladd am gymer yr afonydd islaw’r dref. Dywed J. E. Lloyd i Gadwgan ap Bleddyn, ym mlynyddoedd ei rym ym Mhowys, roi cantref Meirionnydd i Uchtryd ab Edwin i’w ddal dano. Pan fu farw Owain ap Cadwgan yn 1116, penderfynodd Uchtryd fod yn rhydd, a dechrau codi castell yng Nghymer, cymer Wnion a Mawddach, i sicrhau hynny. Derbyniodd Einion ap Cadwgan a Gruffudd ap Maredudd yr her ar unwaith, ymosod ar Feirionnydd, dinistrio’r castell newydd a gyrru Uchtryd ymaith.[[cite:t3pc-lloyd2-cymer1116]]",
        "Yna gwnaed Meirionnydd yn rhan o deyrnas Powys a’i reoli am saith mlynedd gan Einion ap Cadwgan. Pan fu farw Einion yn 1123 ffraeodd ei geraint ynghylch pwy a’i dilynai, a gwelodd Cadwallon ac Owain, meibion Gruffudd ap Cynan, eu cyfle a dod i’r cantref dros Wynedd.[[cite:t3pc-lloyd2-cymer1116]] O hynny ymlaen eiddo Gwynedd oedd dyffryn Wnion, ac ŵyr i’r un Owain hwnnw a roes i’r mynachod eu tir yn y fan lle bu castell Uchtryd.",
        "## Mynachod Cymer",
        "Yn 1198 neu 1199 anfonodd abaty Cwm-hir dŷ newydd i Feirionnydd. Rhoddwyd y tir, yn ôl pob tebyg gan Faredudd ap Cynan, yn union yng nghymer Mawddach a Wnion lle bu castell Uchtryd gynt. Roedd Meirionnydd ac Ardudwy yn gyfoethog yn y porfeydd mynydd yr oedd y Sistersiaid yn eu caru, a buan y rhoes Maredudd a’i frawd Gruffudd i’r abaty lawer cwm glaswelltog rhwng Trawsfynydd a Machynlleth, lle, yn ôl Lloyd, nad oedd fawr ddim ond brefu eu gwartheg a bref eu defaid yn torri ar ddistawrwydd urddasol y mynyddoedd.[[cite:t3pc-lloyd2-cymerabbey]]",
        "Rhoes Llywelyn Fawr, cyfaill y Sistersiaid, siarteri i Gymer ac i Aberconwy yn cadarnhau i’r ddau dŷ eu tiroedd eang yng Ngwynedd.[[cite:t3pc-lloyd2-cymerabbey]] Felly tyfodd y dref wrth ymyl abaty yr oedd ei ddiadelloedd yn gorchuddio’r bryniau rhwng Wnion a Dyfi.",
        "## Tref brawdlys Owain",
        "Erbyn y bedwaredd ganrif ar ddeg roedd Dolgellau yn dref cyfraith y brenin yn sir newydd Meirionnydd. Dywed A. G. Bradley fod tiroedd Owain Glyndŵr yng Nglyndyfrdwy yn y sir honno, a bod Owain yn eu dal yn syth gan y brenin, gyda’i lysoedd maenor ei hun, gan droi mewn materion pwysicach at drefi’r brawdlys, Dolgellau a Harlech.[[cite:t3pc-brad-assize]] Felly roedd Dolgellau yn rhan o fyd Owain ymhell cyn y gwrthryfel.",
        "Ym mlynyddoedd cyntaf y rhyfel roedd y wlad o amgylch y dref gydag ef. Dywed Bradley i Henry Percy, yr enwog Hotspur, ar ddiwedd Mai, gydag Iarll Arundel a Syr Hugh Browe, fynd ar ei fenter a’i draul ei hun yn erbyn llu o wŷr Glyndŵr dan arfau o amgylch Dolgellau. Ymladdwyd wrth droed Cadair Idris, ond ni setlodd y frwydr ddim, ac aeth Hotspur yn ôl i Ddinbych. Heb gael ateb yno i’w alwadau am arian a gwŷr, rhoes heibio ei holl swyddi yng Nghymru yn fuan a mynd i wlad fwy cyfarwydd ffin yr Alban, lle’r oedd ef a’i dad yn wardeiniaid y Mers Dwyreiniol. Ychydig wythnosau ynghynt, ar 17 Mai, roedd wedi ysgrifennu o Ddinbych y byddai’n rhaid iddo, oni ddôi arian yn fuan, roi’r gorau i’w swydd a gadael y wlad erbyn diwedd y mis.[[cite:t3pc-brad-hotspur]]",
        "## Cenhadon i Baris",
        "Yn 1404 daeth Owain yn ôl i Ddolgellau yn Dywysog Cymru. Dywed Bradley iddo, wedi gollwng ei senedd ym Machynlleth, symud gyda’i brif gynghorwyr i’r dref, ac mai prif ffrwyth eu cyfarfod oedd agwedd lawer mwy ffurfiol at Frenin Ffrainc na’i lythyrau yn 1402. Roedd Owain bellach wedi gwisgo mantell lawn brenhiniaeth, ac ysgrifennodd at Siarl VI fel brawd ac fel cydradd, gan gynnig cynghrair i amddiffyn ei gilydd ac i ryfela gyda’i gilydd. Mae’r llythyr yn Lladin, wedi ei ddyddio yn Nolgellau ar 10 Mai 1404, ym mhedwaredd flwyddyn ei dywysogaeth, ac mae’n dechrau: Owain, trwy ras Duw, Tywysog Cymru.[[cite:t3pc-brad-france]]",
        "Ei genhadon oedd Gruffudd Yonge, doethur yn y gyfraith a changhellor Owain, a John Hanmer, brawd-yng-nghyfraith Owain. Croesasant y môr yn ddiogel a chael croeso cyfeillgar iawn ym Mharis. Ar 14 Gorffennaf, yn nhŷ Canghellor Ffrainc, llofnododd Iarll de la Marche y cytundeb dros frenin Ffrainc ynghyd â Hanmer ac Yonge, a sawl esgob yn gwylio, a llofnododd y ddau genhadwr dros eu harglwydd enwog a mawr ei arswyd, Owain, Tywysog Cymru. Cadarnhawyd y cytundeb ar 12 Ionawr wedyn yn Llanbadarn, ger Aberystwyth.[[cite:t3pc-brad-france]]",
        "Anfonodd Owain at Siarl restr o holl brif borthladdoedd a ffyrdd Cymru, ac anfonodd Siarl yn ôl gyda’r cenhadon roddion i’w meistr, helm euraid, llurig a chleddyf, yn wystl o’r cymorth a addawodd.[[cite:t3pc-brad-france]]",
        "## Nannau uwchben y dref",
        "Uwchben y dref, ar y bryn lle bu Fychaniaid Nannau yn byw ers canrifoedd lawer, safai’r tŷ a alwodd Bradley y plasty uchaf yng Nghymru, rhyw wyth gan troedfedd uwchben Dolgellau, sydd wrth droed ei dir. Roedd yn enwog, hyd yn oed mewn gwlad mor gyfoethog ei harddwch, am hyfrydwch eithriadol ei olygfa, y deuai pobl o bob rhan o Brydain yn eu miloedd bob blwyddyn i’w mwynhau. I’r de codai crynswth mawr Cadair Idris yn syth uwch ei ben; i’r gorllewin disgleiriai aber y Bermo tua’r môr drwy goed a mynyddoedd; i’r gogledd agorai dyffryn Mawddach wyllt yn ddwfn i’r bryniau; ac i’r dwyrain llenwai dau gopa’r Aran yr awyr, uwchben y coed y deuai Wnion yn byrlymu drwyddynt i lawr i’r môr.[[cite:t3pc-brad-nannau]] Pan ysgrifennodd Bradley ei fywyd Owain yn 1901, rhoes ynddo hefyd lun o ‘Owen’s Council House, Dolgelly’, yr hen adeilad yn y dref lle credid i’r tywysog gyfarfod â’i gynghorwyr.[[cite:t3pc-brad-nannau]] Edrychai teulu Meurig Fychan, y mae ei ddelw garreg yn gorwedd yn yr eglwys islaw, oddi yno dros y dyffryn lle cychwynnodd cenhadon Owain am Ffrainc. Felly daeth y llythyrau a adawodd Ddolgellau ‘ym mhedwaredd flwyddyn ein tywysogaeth’ â thywysog Cymru i gynghrair ag un o frenhinoedd mawr Ewrop, ac mae’r dref yn nôl y gelli yn cadw ei lle ei hun yn yr hanes hwnnw.",
    ],
)


# ---------------------------------------------------------------- Brecon
ADD["town:town-brecon"] = dict(
    en=[
        "## Owain on the Road to Brecon, 1403",
        "The lordship that passed to the crown in 1399 was soon tested. In the summer of 1403 Owain Glyndŵr swept through the south, and Brecon lay in his path. A. G. Bradley prints the letters that came out of the castles in those weeks. The Constable of Dinefwr wrote to his brother, the Constable of Brecon, that Owain held the whole country round with 8,240 spears at his back, with Rhys Gethin, the victor of Pilleth, and Henry Dwnn among his captains, and that his own hungry garrison would gladly steal away to Brecon, where the castle was better able to hold out.[[cite:t3pc-brad-brecon]]",
        "Then John Faireford, the Receiver of Brecon, wrote in haste to the men of Herefordshire. Owain, he said, was at Llandovery, where the men of the castle were with him and the Welsh soldiers lay round it at their ease, and he was marching on Brecon itself. ‘And you will know,’ Faireford wrote, ‘that all the Welsh nation’ was joining the rising, and he begged them to send horsemen first of all to the lordships of Brecon and Cantref Selyf.[[cite:t3pc-brad-brecon]]",
        "## The Town Besieged",
        "Within a few days Faireford wrote to the king himself. The men of the lordship of Brecon, he said, with all who held with them, were lying near the town and meant to burn everything that belonged to the English in those parts. The whole of the Welsh nation, he wrote, was of one mind in the rising and, in his own words, ‘with good will consent together, as only appears from day to day’.[[cite:t3pc-brad-brecon]]",
        "The king ordered the sheriff of Hereford to raise the forces of his county and relieve the siege. The sheriff reported that he had done so with some success, but he warned that the Cymry meant to come again in haste ‘with a great multitude’ to take the town, and that the March could not hold them without the king’s help.[[cite:t3pc-brad-brecon]] The letters show a town that the whole country round had risen to win back.",
        "## Held for a Year, 1404",
        "The danger did not pass. Samuel Lewis tells that in 1404, during Owain’s war, Lord Audley and Richard Beauchamp, Earl of Warwick, were named by the king to defend the castle, town and lordship of Brecon for one whole year. For that purpose a hundred men-at-arms and three hundred mounted longbowmen were put under them, with pay for their keep.[[cite:t3pc-lewis-brecknock]]",
        "In the fourteenth year of his reign Henry IV gave the burgesses the first royal charter they had ever had, and his son Henry V confirmed it and added to it.[[cite:t3pc-lewis-brecknock]] So the town walls that had faced Owain’s army were followed by a charter that tied the town more closely to the crown.",
        "## The Burgesses and the Cymry",
        "The new freedoms were not for everyone. Lewis tells that Anne, widow of the Earl of Stafford, took away the borough’s charters when the lordship came to her, and that her son, the first Duke of Buckingham, gave the burgesses a new charter in 1448. It named about seventy-five of them and kept the privileges for ‘English people, and their heirs, being English both by the father’s and mother’s side’. Lewis saw in it the policy of that age, to shut the Cymry out of any share in ruling the town, and he wrote that the duke was a hard master to his Welsh tenants, loading them with heavy charges.[[cite:t3pc-lewis-brecknock]]",
        "His grandson, Henry, Duke of Buckingham, held John Morton, Bishop of Ely, prisoner in Brecon Castle for Richard III. In 1483 the duke turned against the king, and Lewis tells that Richard sent orders to Sir Thomas Vaughan of Tretower to raise the country and attack Brecon Castle. Buckingham marched out of Brecon with a large but ill-ordered army, and his rising failed.[[cite:t3pc-lewis-brecknock]]",
        "## Christ College",
        "In the next century the town gained a school that still bears the name given it then. Lewis tells that its roots lay in a plan of Thomas Beck, Bishop of St Davids, who in 1283 hoped to found a college at Llangadog. His successor, Bishop Gower, made the church of Abergwili a college in 1331, and there it stayed until 1531, when Henry VIII moved it to Brecon. The king gave it the house of the Dominican friars of St Nicholas in the suburb of Llan-faes, with that friary’s income, and ordered that it be called ‘the College of Christ in Brecknock’.[[cite:t3pc-lewis-brecknock]]",
        "The king’s charter gave as one reason for the move that the people of that part of south Wales did not know English, so that they could not understand the laws of the realm: in the sixteenth century the country round Brecon still spoke Cymraeg. The Bishops of St Davids were made deans of the college, and appointed a schoolmaster, an usher, a lecturer in divinity and a preacher. Young men from its grammar school were long admitted into holy orders without a university degree, until St David’s College at Lampeter was founded.[[cite:t3pc-lewis-brecknock]]",
        "Its church had suffered in the Civil War, but after the Restoration Bishop William Lucy rebuilt part of it. In Lewis’s day there remained a choir sixty-eight feet long, with a great east window of five lancets and a row of ten more along the north side, and at the east end stood a fine stone cross, brought there in 1806 from the ruins of the Aubrey chapel. Bishop Bull was buried in the church, and the oldest stone, worn smooth on the threshold, remembered the father of Sir Dafydd Gam, who lived at Newton in the parish and was buried here in the reign of Henry V.[[cite:t3pc-lewis-brecknock]]",
        "## The Shire of Brecknock",
        "In the same years Brecon became the chief town of a new shire. Bradley tells that by the Act of 1535 the whole system of the Marcher lordships was swept away and the counties of Denbigh, Montgomery, Monmouth, Glamorgan, Brecon and Radnor were made from the pieces. The people of Wales had asked Henry VIII to end the disorders of the March and to give them a voice in Parliament. Brecon, he notes, took its name from the old lordship of Brycheiniog that Bernard de Neufmarché had founded.[[cite:t3pc-brad-shires]] So the land that bore Brychan’s name kept it, as a shire, with the old town at the meeting of the Honddu and the Usk as its heart.",
    ],
    cy=[
        "## Owain ar y ffordd i Aberhonddu, 1403",
        "Buan y profwyd yr arglwyddiaeth a aeth i’r goron yn 1399. Yn haf 1403 ysgubodd Owain Glyndŵr drwy’r de, ac roedd Aberhonddu ar ei lwybr. Mae A. G. Bradley yn argraffu’r llythyrau a ddaeth o’r cestyll yn yr wythnosau hynny. Ysgrifennodd Cwnstabl Dinefwr at ei frawd, Cwnstabl Aberhonddu, fod Owain yn dal yr holl wlad o amgylch gydag 8,240 o waywffyn y tu ôl iddo, a Rhys Gethin, buddugwr Pilalau, a Harri Dwnn ymhlith ei gapteiniaid, ac y byddai ei garsiwn newynog ei hun yn falch o sleifio i Aberhonddu, lle’r oedd y castell yn gryfach i ddal allan.[[cite:t3pc-brad-brecon]]",
        "Yna ysgrifennodd John Faireford, Derbynnydd Aberhonddu, ar frys at wŷr swydd Henffordd. Roedd Owain, meddai, yn Llanymddyfri, lle’r oedd gwŷr y castell gydag ef a’r milwyr Cymreig yn gorwedd o’i amgylch yn gysurus, ac roedd ar ei ffordd i Aberhonddu ei hun. Ysgrifennodd Faireford fod holl genedl Cymru yn ymuno â’r gwrthryfel, ac erfyniodd arnynt i anfon marchogion yn gyntaf oll i arglwyddiaethau Aberhonddu a Chantref Selyf.[[cite:t3pc-brad-brecon]]",
        "## Y dref dan warchae",
        "O fewn ychydig ddyddiau ysgrifennodd Faireford at y brenin ei hun. Roedd gwŷr arglwyddiaeth Aberhonddu, meddai, gyda phawb a safai gyda hwy, yn gorwedd ger y dref ac yn bwriadu llosgi popeth a berthynai i’r Saeson yn y parthau hynny. Roedd holl genedl Cymru, meddai, o’r un meddwl yn y gwrthryfel, ac yn cytuno â’i gilydd o ewyllys da, fel y gwelid o ddydd i ddydd.[[cite:t3pc-brad-brecon]]",
        "Gorchmynnodd y brenin i siryf Henffordd godi lluoedd ei sir a chodi’r gwarchae. Adroddodd y siryf iddo wneud hynny gyda pheth llwyddiant, ond rhybuddiodd fod y Cymry am ddod eto ar frys gyda thyrfa fawr i gipio’r dref, ac na allai’r Mers eu dal heb gymorth y brenin.[[cite:t3pc-brad-brecon]] Dengys y llythyrau dref yr oedd yr holl wlad o’i chwmpas wedi codi i’w hennill yn ôl.",
        "## Ei dal am flwyddyn, 1404",
        "Ni chiliodd y perygl. Dywed Samuel Lewis i’r Arglwydd Audley a Richard Beauchamp, Iarll Warwick, gael eu henwi gan y brenin yn 1404, yn ystod rhyfel Owain, i amddiffyn castell, tref ac arglwyddiaeth Aberhonddu am flwyddyn gyfan. I’r diben hwnnw rhoddwyd dan eu gofal gant o wŷr arfog a thri chant o saethwyr bwa hir ar geffylau, gyda thâl i’w cynnal.[[cite:t3pc-lewis-brecknock]]",
        "Ym mhedwaredd flwyddyn ar ddeg ei deyrnasiad rhoddodd Harri IV i’r bwrdeisiaid y siarter frenhinol gyntaf a fu ganddynt erioed, a chadarnhaodd ei fab Harri V hi gan ychwanegu ati.[[cite:t3pc-lewis-brecknock]] Felly dilynwyd y muriau a wynebodd fyddin Owain gan siarter a glymai’r dref yn dynnach wrth y goron.",
        "## Y bwrdeisiaid a’r Cymry",
        "Nid i bawb yr oedd y rhyddid newydd. Dywed Lewis i Anne, gweddw Iarll Stafford, ddiddymu siarteri’r fwrdeistref pan ddaeth yr arglwyddiaeth iddi, ac i’w mab, Dug cyntaf Buckingham, roi siarter newydd i’r bwrdeisiaid yn 1448. Enwai tua saith deg pump ohonynt a chadwai’r breintiau i Saeson a’u hetifeddion, yn Saeson o du tad a mam. Gwelai Lewis ynddi bolisi’r oes honno, i gau’r Cymry allan o bob rhan yn llywodraeth y dref, ac ysgrifennodd fod y dug yn feistr caled ar ei denantiaid Cymreig, gan eu llwytho â thaliadau trwm.[[cite:t3pc-lewis-brecknock]]",
        "Cadwai ei ŵyr, Harri, Dug Buckingham, John Morton, Esgob Ely, yn garcharor yng nghastell Aberhonddu dros Risiart III. Yn 1483 trodd y dug yn erbyn y brenin, a dywed Lewis i Risiart anfon gorchymyn at Syr Thomas Vaughan o Dretŵr i godi’r wlad ac ymosod ar gastell Aberhonddu. Gorymdeithiodd Buckingham allan o Aberhonddu gyda byddin fawr ond anhrefnus, a methodd ei wrthryfel.[[cite:t3pc-lewis-brecknock]]",
        "## Coleg Crist",
        "Yn y ganrif nesaf cafodd y dref ysgol sy’n dal i ddwyn yr enw a roddwyd iddi bryd hynny. Dywed Lewis fod ei gwreiddiau mewn cynllun gan Thomas Beck, Esgob Tyddewi, a obeithiai yn 1283 sefydlu coleg yn Llangadog. Gwnaeth ei olynydd, yr Esgob Gower, eglwys Abergwili yn goleg yn 1331, ac yno y bu hyd 1531, pan symudodd Harri VIII ef i Aberhonddu. Rhoes y brenin iddo dŷ brodyr Dominicaidd Sant Nicolas ym maestref Llan-faes, gydag incwm y brodordy hwnnw, a gorchymyn ei alw yn Goleg Crist yn Aberhonddu.[[cite:t3pc-lewis-brecknock]]",
        "Rhoddai siarter y brenin fel un rheswm dros y symud nad oedd pobl y rhan honno o dde Cymru yn medru Saesneg, fel na allent ddeall cyfreithiau’r deyrnas: yn yr unfed ganrif ar bymtheg roedd y wlad o amgylch Aberhonddu yn dal i siarad Cymraeg. Gwnaed Esgobion Tyddewi yn ddeoniaid y coleg, a phenodent ysgolfeistr, is-athro, darlithydd diwinyddiaeth a phregethwr. Am amser hir câi gwŷr ifanc o’i ysgol ramadeg eu derbyn i urddau eglwysig heb radd prifysgol, nes sefydlu Coleg Dewi Sant yn Llanbedr Pont Steffan.[[cite:t3pc-lewis-brecknock]]",
        "Dioddefodd ei eglwys yn y Rhyfel Cartref, ond wedi’r Adferiad ailgododd yr Esgob William Lucy ran ohoni. Yn nyddiau Lewis roedd côr chwe deg wyth troedfedd o hyd yn aros, a ffenestr ddwyreiniol fawr o bum lansed a rhes o ddeg arall ar hyd yr ochr ogleddol, ac yn y pen dwyreiniol safai croes garreg hardd, a ddygwyd yno yn 1806 o adfeilion capel Aubrey. Claddwyd yr Esgob Bull yn yr eglwys, ac roedd y garreg hynaf, wedi treulio’n llyfn ar y trothwy, yn coffáu tad Syr Dafydd Gam, a drigai yn Newton yn y plwyf ac a gladdwyd yma yn nheyrnasiad Harri V.[[cite:t3pc-lewis-brecknock]]",
        "## Sir Frycheiniog",
        "Yn yr un blynyddoedd daeth Aberhonddu yn brif dref sir newydd. Dywed Bradley i Ddeddf 1535 ysgubo ymaith holl drefn arglwyddiaethau’r Mers a llunio siroedd Dinbych, Trefaldwyn, Mynwy, Morgannwg, Brycheiniog a Maesyfed o’r darnau. Roedd pobl Cymru wedi gofyn i Harri VIII roi terfyn ar anhrefn y Mers a rhoi llais iddynt yn y Senedd. Cymerodd Brycheiniog, meddai, ei henw o’r hen arglwyddiaeth a sefydlodd Bernard de Neufmarché.[[cite:t3pc-brad-shires]] Felly cadwodd y tir a ddygai enw Brychan yr enw hwnnw, yn sir, a’r hen dref yng nghymer Honddu ac Wysg yn galon iddi.",
    ],
)


# ---------------------------------------------------------------- Tretower
ADD["place:tretower"] = dict(
    en=[
        "## The Fort in the Vale of the Rhiangoll",
        "The house that Charles Vaughan remodelled stands in a valley that was a highway long before any castle rose in it. J. E. Lloyd tells that the Roman road east from the fort near Brecon followed the Usk, in a line still easy to trace, to another fort also called Y Gaer, in the vale of the Rhiangoll not far from Tretower. Theophilus Jones, the historian of Brecknock, was the first to show that it was Roman, and how it broke the long stretch of road between the Ysgir and the Gafenni.[[cite:t3pc-lloyd1-yaer]]",
        "Its ramparts, of the usual four-sided Roman shape, are well marked, and tiles, coins and pieces of building stone show that the Romans lived there. Two stones found at Tretower bear the names of the centurions Valens and Peregrinus, and Lloyd had little doubt that they were carried there from the ruins of Y Gaer.[[cite:t3pc-lloyd1-yaer]] So the stones of Tretower were old long before the Picards came.",
        "## Picard’s Tower",
        "When Bernard de Neufmarché won Brycheiniog, he shared the land among his chief men. Lloyd tells that the name of Picard is found in the very earliest of the Brecon charters, and that his share of the lordship was the commote of Ystrad Yw Uchaf. He made his home at Tretower, in the vale of the Rhiangoll, building in all likelihood the four-square stone keep whose lowest courses still remain, and which gave its name to ‘the hamlet of the tower’.[[cite:t3pc-lloyd2-picard]]",
        "Picards lived here for many generations, and they were generous friends of the priory that their lord had founded at Brecon.[[cite:t3pc-lloyd2-picard]] It was a later Roger Picard who raised the great round tower inside the older walls.",
        "## Llywelyn’s Banner in Ystrad Yw",
        "In the winter of 1262 the war came to the vale. Lloyd tells that after the men of Maelienydd took Roger Mortimer’s castle at Cefnllys, Llywelyn ap Gruffudd swept through the March, and then pushed on into Brycheiniog and soon had the whole lordship at his feet. Even in its furthest corner, Ystrad Yw, his banner was triumphant, until the border of his land was only a few miles from Abergavenny. King Henry III, just back from France in feeble health, wearily set about defending the March, and ordered troops to gather at Ludlow and Hereford in February 1263.[[cite:t3pc-lloyd2-1263]]",
        "At that time Roger Pichard was lord of Ystrad Yw, with his castle at Tretower.[[cite:t3pc-lloyd2-1263]] For a while the country round the round tower looked to the Prince of Wales. Early in 1263, Lloyd adds, a Welsh host led by Gronw ab Ednyfed and the princes of the south came down towards Abergavenny, and only the stout defence of Peter of Montfort there kept it from sweeping over the fair fields of Gwent.[[cite:t3pc-lloyd2-1263]]",
        "## Stores From Bristol",
        "Owain Glyndŵr’s war brought new danger. After the king’s fourth march into Wales in 1403 had achieved little, A. G. Bradley tells, Henry spent some days at Hereford ordering stores to be sent from the port of Bristol to the hard-pressed castles of south Wales. Among those named were Llandovery, Crickhowell, Tretower, Abergavenny and Brecon, with Caerleon, Usk, Caerphilly, Kidwelly, Cardiff, Newport, Haverfordwest, Pembroke and Tenby. Bradley thought the names might interest the people of Wales.[[cite:t3pc-brad-castles]]",
        "Bradley lists the men who held them for the king: Lord Audley at Llandovery, John Pauncefote at Crickhowell, and James Berkeley at Tretower, while a Beauchamp held Abergavenny and Lady Despenser kept the great castle of Caerphilly, all behind walls that only hunger could break. Their crumbling shells on many a Welsh headland and hilltop, Bradley wrote, still wake memories of the past and stir the imagination.[[cite:t3pc-brad-castles]] The next year Owain himself was fighting at Mynydd Cwm-du, above this very valley.",
        "## The Poets’ Welcome",
        "When peace returned, Tretower became famous for its welcome. H. T. Evans, the historian of Wales in the Wars of the Roses, tells that the poet Lewis Glyn Cothi, whose patrons included every man of note in Wales in his day, was a close friend of the Vaughans of Tretower. Evans values the poets as witnesses to their times: a Welsh poet was a welcome guest in the homes of the gentry, visiting them at regular times, and his close friendship with the leading men of the day let him learn the news from the actors themselves.[[cite:t3pc-evans-tretower]]",
        "The Vaughans rose high under Edward IV. Roger Vaughan of Tretower was given wide lands in Somerset, Devon and Dorset, and his son Thomas became receiver of the lordships of Brecknock, Hay and Huntington; the castles and lordships of Crickhowell and Tretower were held by William Herbert, Sir Roger’s half-brother. Lewis Glyn Cothi sang an ode telling how Vaughan, having given valiant support to King Edward, would help Richard to keep the Rose.[[cite:t3pc-evans-tretower]]",
        "## Sir Thomas Vaughan and the Duke",
        "That loyalty was tested in 1483. Evans explains that the great powers Richard III had given the Duke of Buckingham in Wales were a threat to the smaller gentry, and above all to the Vaughans, both in Brycheiniog and in Gower, where Thomas Vaughan was lord of Oxwich. Men like William Herbert and Jasper Tudor, he writes, could appeal to a strong national feeling; Buckingham could not.[[cite:t3pc-evans-tretower]]",
        "When the duke turned against the king, Samuel Lewis tells, Richard sent orders to Sir Thomas Vaughan of Tretower to raise the country and attack Brecon Castle.[[cite:t3pc-lewis-brecknock]] After Buckingham’s fall Thomas Vaughan became steward of Brecknock.[[cite:t3pc-evans-tretower]] His brother Roger received Penkelly in Brycheiniog and Bronllys in Radnor.[[cite:t3pc-evans-tretower]] The Sir Thomas who rode out against the duke was the man who, about 1480, had closed the courtyard at Tretower with its gatehouse and wall walk, the court that still stands across the green from Picard’s tower.",
    ],
    cy=[
        "## Y gaer yn nyffryn y Rhiangoll",
        "Saif y tŷ a ailwampiodd Charles Vaughan mewn dyffryn a fu’n briffordd ymhell cyn codi unrhyw gastell ynddo. Dywed J. E. Lloyd fod y ffordd Rufeinig tua’r dwyrain o’r gaer ger Aberhonddu yn dilyn afon Wysg, ar linell sy’n dal yn hawdd ei holrhain, at gaer arall a elwir hefyd Y Gaer, yn nyffryn y Rhiangoll heb fod ymhell o Dretŵr. Theophilus Jones, hanesydd Brycheiniog, a ddangosodd gyntaf ei bod yn Rufeinig, a sut y torrai’r darn hir o ffordd rhwng Ysgir a Gafenni.[[cite:t3pc-lloyd1-yaer]]",
        "Mae ei rhagfuriau, o’r siâp pedair ochr Rufeinig arferol, i’w gweld yn glir, a dengys teils, darnau arian a darnau o gerrig adeiladu i’r Rhufeiniaid fyw yno. Mae enwau’r canwriaid Valens a Peregrinus ar ddwy garreg a gafwyd yn Nhretŵr, ac nid oedd gan Lloyd fawr o amheuaeth iddynt gael eu cario yno o adfeilion Y Gaer.[[cite:t3pc-lloyd1-yaer]] Felly roedd cerrig Tretŵr yn hen ymhell cyn i’r Picardiaid ddod.",
        "## Tŵr Picard",
        "Pan enillodd Bernard de Neufmarché Frycheiniog, rhannodd y tir rhwng ei brif wŷr. Dywed Lloyd fod enw Picard i’w gael yn y gynharaf un o siarteri Aberhonddu, ac mai ei ran ef o’r arglwyddiaeth oedd cwmwd Ystrad Yw Uchaf. Gwnaeth ei gartref yn Nhretŵr, yn nyffryn y Rhiangoll, gan godi, yn ôl pob tebyg, y gorthwr sgwâr o gerrig y mae ei gyrsiau isaf yn dal i aros, ac a roes ei enw i ‘dref y tŵr’.[[cite:t3pc-lloyd2-picard]]",
        "Bu Picardiaid yn byw yma am genedlaethau lawer, ac roeddent yn gyfeillion hael i’r priordy a sefydlodd eu harglwydd yn Aberhonddu.[[cite:t3pc-lloyd2-picard]] Roger Picard diweddarach a gododd y tŵr crwn mawr o fewn y muriau hŷn.",
        "## Baner Llywelyn yn Ystrad Yw",
        "Yng ngaeaf 1262 daeth y rhyfel i’r dyffryn. Dywed Lloyd i Lywelyn ap Gruffudd, wedi i wŷr Maelienydd gipio castell Roger Mortimer yng Nghefnllys, ysgubo drwy’r Mers, ac yna gwthio ymlaen i Frycheiniog a chael yr arglwyddiaeth gyfan wrth ei draed yn fuan. Hyd yn oed yn ei chornel bellaf, Ystrad Yw, roedd ei faner yn fuddugol, nes bod ffin ei dir o fewn ychydig filltiroedd i’r Fenni. Aeth y Brenin Harri III, newydd ddychwelyd o Ffrainc yn wan ei iechyd, ati’n flinedig i amddiffyn y Mers, a gorchymyn i filwyr ymgynnull yn Llwydlo a Henffordd ym mis Chwefror 1263.[[cite:t3pc-lloyd2-1263]]",
        "Bryd hynny Roger Pichard oedd arglwydd Ystrad Yw, a’i gastell yn Nhretŵr.[[cite:t3pc-lloyd2-1263]] Am gyfnod edrychai’r wlad o amgylch y tŵr crwn at Dywysog Cymru. Yn gynnar yn 1263, ychwanega Lloyd, daeth llu Cymreig dan Gronw ab Ednyfed a thywysogion y de i lawr tua’r Fenni, a dim ond amddiffyn cadarn Peter de Montfort yno a’i rhwystrodd rhag ysgubo dros feysydd teg Gwent.[[cite:t3pc-lloyd2-1263]]",
        "## Cyflenwadau o Fryste",
        "Daeth rhyfel Owain Glyndŵr â pherygl newydd. Wedi i bedwaredd ymgyrch y brenin i Gymru yn 1403 gyflawni fawr ddim, medd A. G. Bradley, treuliodd Harri rai dyddiau yn Henffordd yn gorchymyn anfon cyflenwadau o borthladd Bryste i gestyll caeth de Cymru. Yn eu plith enwyd Llanymddyfri, Crucywel, Tretŵr, y Fenni ac Aberhonddu, gyda Chaerllion, Brynbuga, Caerffili, Cydweli, Caerdydd, Casnewydd, Hwlffordd, Penfro a Dinbych-y-pysgod. Tybiai Bradley y gallai’r enwau fod o ddiddordeb i bobl Cymru.[[cite:t3pc-brad-castles]]",
        "Mae Bradley yn rhestru’r gwŷr a’u daliai dros y brenin: yr Arglwydd Audley yn Llanymddyfri, John Pauncefote yng Nghrucywel, a James Berkeley yn Nhretŵr, tra daliai un o’r Beauchamps y Fenni a’r Arglwyddes Despenser gastell mawr Caerffili, pob un y tu ôl i furiau na allai dim ond newyn eu torri. Mae eu cregyn adfeiliedig ar lawer pentir a bryn yng Nghymru, ysgrifennodd Bradley, yn dal i ddeffro atgofion am y gorffennol a chynhyrfu’r dychymyg.[[cite:t3pc-brad-castles]] Y flwyddyn ganlynol roedd Owain ei hun yn ymladd ar Fynydd Cwm-du, uwchben yr union ddyffryn hwn.",
        "## Croeso’r beirdd",
        "Pan ddaeth heddwch, daeth Tretŵr yn enwog am ei chroeso. Dywed H. T. Evans, hanesydd Cymru yn Rhyfeloedd y Rhosynnau, fod y bardd Lewys Glyn Cothi, yr oedd pob Cymro o bwys yn ei ddydd ymhlith ei noddwyr, yn gyfaill agos i Fychaniaid Tretŵr. Mae Evans yn gwerthfawrogi’r beirdd fel tystion i’w hoes: roedd bardd Cymraeg yn westai croesawus yng nghartrefi’r bonedd, gan ymweld â hwy’n gyson, a’i gyfeillgarwch agos â gwŷr blaenllaw’r dydd yn gadael iddo gael y newyddion gan y rhai a fu’n gweithredu.[[cite:t3pc-evans-tretower]]",
        "Codai’r Fychaniaid yn uchel dan Edward IV. Rhoddwyd tiroedd eang yng Ngwlad yr Haf, Dyfnaint a Dorset i Roger Vaughan o Dretŵr, a daeth ei fab Thomas yn dderbynnydd arglwyddiaethau Brycheiniog, y Gelli a Huntington; William Herbert, hanner brawd Syr Roger, a ddaliai gestyll ac arglwyddiaethau Crucywel a Thretŵr. Canodd Lewys Glyn Cothi awdl yn dweud sut y byddai Vaughan, wedi rhoi cymorth dewr i’r Brenin Edward, yn helpu Rhisiart i gadw’r Rhosyn.[[cite:t3pc-evans-tretower]]",
        "## Syr Thomas Vaughan a’r dug",
        "Profwyd y ffyddlondeb hwnnw yn 1483. Eglura Evans fod y grym mawr a roddodd Rhisiart III i Ddug Buckingham yng Nghymru yn fygythiad i’r mân fonheddwyr, ac yn anad neb i’r Fychaniaid, ym Mrycheiniog ac yng Ngŵyr, lle’r oedd Thomas Vaughan yn arglwydd Oxwich. Gallai gwŷr fel William Herbert a Siasbar Tudur, meddai, apelio at deimlad cenedlaethol cryf; ni allai Buckingham.[[cite:t3pc-evans-tretower]]",
        "Pan drodd y dug yn erbyn y brenin, medd Samuel Lewis, anfonodd Rhisiart orchymyn at Syr Thomas Vaughan o Dretŵr i godi’r wlad ac ymosod ar gastell Aberhonddu.[[cite:t3pc-lewis-brecknock]] Wedi cwymp Buckingham daeth Thomas Vaughan yn stiward Brycheiniog.[[cite:t3pc-evans-tretower]] Cafodd ei frawd Roger Bencelli ym Mrycheiniog a Brynllys ym Maesyfed.[[cite:t3pc-evans-tretower]] Y Syr Thomas a farchogodd allan yn erbyn y dug oedd y gŵr a gaeodd, tua 1480, y cwrt yn Nhretŵr â’i borthdy a’i rodfa fur, y llys sy’n dal i sefyll ar draws y lawnt o dŵr Picard.",
    ],
)


# ---------------------------------------------------------------- Knighton
ADD["town:town-knighton"] = dict(
    en=[
        "## The Dyke That Named the Town",
        "Both trails begin with the earthwork that gave Tref-y-clawdd its name. J. E. Lloyd tells that Offa, king of Mercia from AD 757 to AD 796, was one of the most powerful kings of early England, and that the great work tied to his name is the boundary dyke he caused to be raised along the Welsh border. Some had tried to show that the dyke was far older, but Lloyd thought they had failed: Asser, a man of Wales who knew England and wrote less than a century after Offa’s death, says plainly that Offa ordered a great rampart made between Wales and Mercia from sea to sea.[[cite:t3pc-lloyd1-offa]]",
        "The shape of the dyke shows that it was thrown up by a people of the east against those of the west, for its ditch is always on the western side. Lloyd traced its line from near Treuddyn through Adwy’r Clawdd, Ruabon, Chirk and Llanymynech to the Severn, and on again from Buttington by Forden, Montgomery and Mainstone to Knighton, ‘the Welsh name of which is Tref y Clawdd, the Town on the Dyke’, and so to Knill near Kington. Both its ends are hard to trace. No sign of it has been found south of Bridge Sollers on the Wye, about six miles above Hereford, and the old belief that it ended at Basingwerk was shown by Pennant in 1773 to rest on Wat’s Dyke, a second earthwork a few miles to the east; Offa’s line, Lloyd thought, probably met the sea not far from Prestatyn.[[cite:t3pc-lloyd1-offa]]",
        "A power with no standing army, Lloyd wrote, could use such a dyke only as a boundary. Its main purpose was to mark the frontier between the two peoples, to show the Cymry how far they might come, and to show that no further taking of their land was meant.[[cite:t3pc-lloyd1-offa]]",
        "## Llywelyn in Maelienydd, 1262",
        "Five centuries later the princes of Wales came back over that line. Lloyd tells that at the end of 1262 the March was set alight. On 29 November the men of Maelienydd took Roger Mortimer’s new castle at Cefnllys by a stratagem and began to pull it down. When Mortimer and young Humphrey de Bohun came with an army to repair the walls, Llywelyn ap Gruffudd came down on them with a still larger force, shut them up in the broken fortress, and then let them go home across the border.[[cite:t3pc-lloyd2-1263]]",
        "Llywelyn wanted Maelienydd, and before Christmas he had taken the castles of Bleddfa, Knucklas, Knighton, Norton and Presteigne, and added a wide country to the lands under his rule. His men rode down into the Herefordshire lowlands as far as Weobley and Eardisley, and the Bishop of Hereford left his see in alarm and went to Gloucester.[[cite:t3pc-lloyd2-1263]] For a time the town on the dyke was in the Prince of Wales’s country.",
        "## The Day at Bryn Glas",
        "In 1402 the border saw the greatest battle of Owain Glyndŵr’s war. A. G. Bradley tells that late in May Owain left north Wales with a large force, made his way through the lands now called Montgomeryshire and Radnorshire, and came down on the border of Herefordshire. Among the lands that suffered were those of the young Earl of March, the rightful heir to the throne, whom King Henry kept under lock and key; his estates were run by his uncle, Sir Edmund Mortimer, a young man of some fame as a soldier.[[cite:t3pc-brad-pilleth]]",
        "Mortimer raised the forces of the border counties and marched out to meet the Cymry. The two armies met in a narrow valley at Pilleth, near Knighton. Bradley writes that the Cymry were led that day by Rhys Gethin, one of Owain’s most formidable captains, and that they utterly overthrew Mortimer’s army, driving it down the narrow valley of the Lugg below Pilleth hill, where there was little way of escape. Many knights and gentlemen fell, and Mortimer himself was taken prisoner.[[cite:t3pc-brad-pilleth]]",
        "## The Grove on the Hillside",
        "The hillside kept the memory of that day. Bradley tells in a note that some thirty years before he wrote, farmers ploughing the old turf on the long, steep slope of Pilleth hill, Bryn Glas, came upon great masses of human bones, all gathered in one place, which showed beyond doubt the burial place of the battle of 1402.[[cite:t3pc-brad-pilleth]]",
        "The ground was taken out of cultivation and a grove of trees was planted over it. By 1901 the trees had grown large, and the grove stood out clearly in the valley.[[cite:t3pc-brad-pilleth]] So the battlefield up the valley from Knighton was marked not by a stone but by a wood.",
        "## Mortimer Joins Owain",
        "The prisoner of Bryn Glas became Owain’s ally. Bradley tells that King Henry would not let Mortimer be ransomed, though he had worked hard to free Grey of Ruthin, and that this was one of the causes of the angry quarrel between the king and Mortimer’s brother-in-law, Hotspur.[[cite:t3pc-brad-mortimer]] Towards the end of November, the monk of Evesham says, Mortimer married Owain’s fourth daughter, Jane, with great solemnity.[[cite:t3pc-brad-mortimer]] Bradley thought the alliance of immense value to Owain. Mortimer was the guardian of the rightful heir to the throne, and he held wide lands and castles in the March of south Wales and in the Vale of Clwyd, whose people were now bound to the Welsh cause.[[cite:t3pc-brad-mortimer]]",
        "A fortnight later Mortimer wrote in French to John Greyndor, Hywel Fychan and ‘all the gentles and commons’ of Radnor and Presteigne, the neighbours of Knighton. Owain, he told them, had raised a quarrel to restore King Richard if he lived, and if not, to make Mortimer’s nephew king of England, while Owain would assert his right in Wales; and he, ‘seeing and considering that the said quarrel is good and reasonable’, had joined it. The lordships of Maelienydd, Gwerthrynion, Rhaeadr, Arwystli, Cyfeiliog and Caereinion, with others, had lately come into his hands, and he begged his tenants not to raid those lands or harm his people there, but to sell them food at a fair price, as they would wish him to treat them. The letter was dated at Maelienydd, the 13th day of December.[[cite:t3pc-brad-mortimer]]",
        "So the country round Knighton, which Llywelyn had won in 1262, came again under the banner of a Prince of Wales. Glyndŵr’s Way, which sets out from the Town Clock, leads the walker into the very hills of Maelienydd from which that letter was sent.",
    ],
    cy=[
        "## Y clawdd a roes ei enw i’r dref",
        "Mae’r ddau lwybr yn dechrau gyda’r gwrthglawdd a roes ei enw i Dref-y-clawdd. Dywed J. E. Lloyd fod Offa, brenin Mersia o 757 OC hyd 796 OC, yn un o frenhinoedd grymusaf Lloegr gynnar, ac mai’r gwaith mawr sy’n gysylltiedig â’i enw yw’r clawdd terfyn a gododd ar hyd ffin Cymru. Ceisiodd rhai ddangos fod y clawdd yn llawer hŷn, ond barnai Lloyd iddynt fethu: dywed Asser, Cymro a adwaenai Loegr ac a ysgrifennai lai na chanrif wedi marw Offa, yn blaen i Offa orchymyn codi rhagfur mawr rhwng Cymru a Mersia o fôr i fôr.[[cite:t3pc-lloyd1-offa]]",
        "Dengys ffurf y clawdd iddo gael ei godi gan bobl o’r dwyrain yn erbyn rhai’r gorllewin, oherwydd mae ei ffos bob amser ar yr ochr orllewinol. Olrheiniodd Lloyd ei linell o ymyl Treuddyn drwy Adwy’r Clawdd, Rhiwabon, y Waun a Llanymynech hyd Hafren, ac ymlaen eto o Gaerfachell heibio i Ffordun, Trefaldwyn a Mainstone i Dref-y-clawdd, tref ar y clawdd, ac felly i Knill ger Ceintun. Mae’n anodd olrhain ei ddau ben. Ni chafwyd olion ohono i’r de o Bridge Sollers ar afon Gwy, tua chwe milltir uwchlaw Henffordd, a dangosodd Pennant yn 1773 fod yr hen gred iddo orffen yn Ninas Basing yn gorffwys ar Glawdd Wat, gwrthglawdd arall ychydig filltiroedd i’r dwyrain; tybiai Lloyd fod llinell Offa yn cyrraedd y môr, yn ôl pob tebyg, heb fod ymhell o Brestatyn.[[cite:t3pc-lloyd1-offa]]",
        "Ni allai gallu heb fyddin sefydlog, meddai Lloyd, ddefnyddio clawdd o’r fath ond fel terfyn. Ei brif bwrpas oedd nodi’r ffin rhwng y ddwy genedl, i ddangos i’r Cymry pa mor bell y caent ddod, ac i ddangos na fwriedid cymryd rhagor o’u tir.[[cite:t3pc-lloyd1-offa]]",
        "## Llywelyn ym Maelienydd, 1262",
        "Bum canrif yn ddiweddarach daeth tywysogion Cymru yn ôl dros y llinell honno. Dywed Lloyd fod y Mers ar dân ar ddiwedd 1262. Ar 29 Tachwedd cipiodd gwŷr Maelienydd gastell newydd Roger Mortimer yng Nghefnllys drwy ystryw a dechrau ei dynnu i lawr. Pan ddaeth Mortimer a’r Humphrey de Bohun ifanc â byddin i drwsio’r muriau, disgynnodd Llywelyn ap Gruffudd arnynt â llu mwy fyth, eu cau i mewn yn y gaer ddrylliedig, ac yna eu gadael i fynd adref dros y ffin.[[cite:t3pc-lloyd2-1263]]",
        "Mynnai Llywelyn gael Maelienydd, a chyn y Nadolig roedd wedi cipio cestyll Bleddfa, Cnwclas, Trefyclawdd, Norton a Llanandras, ac ychwanegu gwlad eang at y tiroedd dan ei reolaeth. Marchogodd ei wŷr i lawr i iseldir swydd Henffordd hyd Weobley ac Eardisley, a gadawodd Esgob Henffordd ei esgobaeth mewn braw a mynd i Gaerloyw.[[cite:t3pc-lloyd2-1263]] Am gyfnod roedd y dref ar y clawdd yng ngwlad Tywysog Cymru.",
        "## Y dydd ar Fryn Glas",
        "Yn 1402 gwelodd y ffin frwydr fwyaf rhyfel Owain Glyndŵr. Dywed A. G. Bradley i Owain, ddiwedd Mai, adael gogledd Cymru gyda llu mawr, teithio drwy’r tiroedd a elwir heddiw yn sir Drefaldwyn a sir Faesyfed, a disgyn ar ffin swydd Henffordd. Ymhlith y tiroedd a ddioddefodd roedd rhai Iarll ifanc y Mers, gwir etifedd yr orsedd, a gadwai’r Brenin Harri dan glo; rheolid ei stadau gan ei ewythr, Syr Edmund Mortimer, gŵr ifanc ag iddo beth enw fel milwr.[[cite:t3pc-brad-pilleth]]",
        "Cododd Mortimer luoedd siroedd y ffin a gorymdeithio allan i gwrdd â’r Cymry. Cyfarfu’r ddwy fyddin mewn cwm cul ym Mhilalau, ger Trefyclawdd. Ysgrifenna Bradley mai Rhys Gethin, un o gapteiniaid mwyaf arswydus Owain, a arweiniai’r Cymry y diwrnod hwnnw, ac iddynt orchfygu byddin Mortimer yn llwyr, gan ei gyrru i lawr dyffryn cul Llugwy islaw bryn Pilalau, lle nad oedd fawr o ffordd i ddianc. Syrthiodd llawer o farchogion a boneddigion, a daliwyd Mortimer ei hun yn garcharor.[[cite:t3pc-brad-pilleth]]",
        "## Y llwyn ar y llethr",
        "Cadwodd y llethr gof am y dydd hwnnw. Dywed Bradley mewn nodyn i ffermwyr, ryw ddeng mlynedd ar hugain cyn iddo ysgrifennu, wrth aredig yr hen dywarchen ar lethr hir, serth bryn Pilalau, Bryn Glas, ddod o hyd i bentyrrau mawr o esgyrn dynol, i gyd wedi eu casglu mewn un man, a ddangosai y tu hwnt i amheuaeth fan claddu brwydr 1402.[[cite:t3pc-brad-pilleth]]",
        "Tynnwyd y tir allan o’i drin a phlannwyd llwyn o goed drosto. Erbyn 1901 roedd y coed wedi tyfu’n fawr, a safai’r llwyn allan yn amlwg yn y dyffryn.[[cite:t3pc-brad-pilleth]] Felly nodwyd maes y gad i fyny’r dyffryn o Drefyclawdd nid â charreg ond â choedwig.",
        "## Mortimer yn ymuno ag Owain",
        "Daeth carcharor Bryn Glas yn gynghreiriad i Owain. Dywed Bradley na adawai’r Brenin Harri i Fortimer gael ei ryddhau am bridwerth, er iddo weithio’n galed i ryddhau Grey o Ruthun, a bod hyn yn un o achosion y ffrae chwerw rhwng y brenin a brawd-yng-nghyfraith Mortimer, Hotspur.[[cite:t3pc-brad-mortimer]] Tua diwedd Tachwedd, medd mynach Evesham, priododd Mortimer â phedwaredd ferch Owain, Jane, gyda rhwysg mawr.[[cite:t3pc-brad-mortimer]] Barnai Bradley fod y gynghrair o werth aruthrol i Owain. Mortimer oedd gwarcheidwad gwir etifedd yr orsedd, a daliai diroedd a chestyll eang ym Mers de Cymru ac yn Nyffryn Clwyd, a’u pobl bellach wedi eu clymu wrth achos Cymru.[[cite:t3pc-brad-mortimer]]",
        "Bythefnos wedyn ysgrifennodd Mortimer yn Ffrangeg at John Greyndor, Hywel Fychan a holl fonheddwyr a gwerin Maesyfed a Llanandras, cymdogion Trefyclawdd. Roedd Owain, meddai wrthynt, wedi codi cweryl i adfer y Brenin Rhisiart os oedd yn fyw, ac os nad oedd, i wneud nai Mortimer yn frenin Lloegr, tra hawliai Owain ei hawl yng Nghymru; ac yntau, o weld ac ystyried fod y cweryl yn dda ac yn rhesymol, wedi ymuno ag ef. Roedd arglwyddiaethau Maelienydd, Gwerthrynion, Rhaeadr, Arwystli, Cyfeiliog a Chaereinion, gydag eraill, newydd ddod i’w ddwylo, ac erfyniodd ar ei denantiaid beidio ag ymosod ar y tiroedd hynny na niweidio ei bobl yno, ond gwerthu bwyd iddynt am bris teg, fel y dymunent iddo ef eu trin hwythau. Dyddiwyd y llythyr ym Maelienydd, y trydydd dydd ar ddeg o Ragfyr.[[cite:t3pc-brad-mortimer]]",
        "Felly daeth y wlad o amgylch Trefyclawdd, a enillodd Llywelyn yn 1262, unwaith eto dan faner Tywysog Cymru. Mae Llwybr Glyndŵr, sy’n cychwyn o Gloc y Dref, yn arwain y cerddwr i union fryniau Maelienydd yr anfonwyd y llythyr hwnnw ohonynt.",
    ],
)
