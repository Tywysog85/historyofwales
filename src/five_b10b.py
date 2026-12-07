"""Five-minute top-ups, batch b10b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), British History Online")
_LS = ("Lewis, Topographical Dictionary (1849)", "Lewis, Topographical Dictionary (1849)")
_DWB = ("Dictionary of Welsh Biography, National Library of Wales",
        "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_DS = ("DWB", "Y Bywgraffiadur")

# ---------------------------------------------------------------- sources: Samuel Lewis, 1849
_c("f10b-lewis-llancarfan", _LS, "Llancarvan (Llan-Carfan)", _LEWIS,
   ("Llancarfan had 699 people, or 728 with the extra-parochial place of Llanoethin, where an ancient chapel once "
    "stood; the parish is crossed by the Carfan brook and has 4,500 acres, all arable and pasture but 200 acres of "
    "wood of oak, ash and elm; limestone is quarried and burned for manure; the village lies in a retired dell, and "
    "the naturally hollowed stones of its stream are supposed to have given the name Carbani Vallis; a fair on the "
    "Wednesday before Easter; the ancient and spacious church of St Cattwg is said to have been rebuilt in the twelfth "
    "century by Walter de Mapes, chaplain to Henry I, with an elaborate altarpiece, part of the old wooden screen and "
    "a north chancel window eleven feet by twelve; chapels of the Baptists, Wesleyans, Calvinistic Methodists and "
    "Independents; an earthwork called the Castle Ditches and Llancarvan Well, said to cure diseases of the skin; "
    "Caradoc of Llancarvan, historian of Wales from Cadwaladr to his own times and a contemporary of Geoffrey of "
    "Monmouth, was a native of the parish, and his Latin work was put into English by Humphrey Llwyd.",
    "Roedd gan Lancarfan 699 o bobl, neu 728 gyda Llanoethin, lle safai hen gapel unwaith; mae nant Carfan yn croesi’r "
    "plwyf, sydd â 4,500 erw, i gyd yn dir âr a phorfa ond am 200 erw o goed derw, onnen a llwyfen; codir calchfaen a’i "
    "losgi’n wrtaith; mae’r pentref mewn pant diarffordd, a thybir mai cerrig cafnog ei nant a roddodd yr enw Carbani "
    "Vallis; ffair ar y dydd Mercher cyn y Pasg; dywedir i eglwys hynafol ac eang Sant Cattwg gael ei hailadeiladu yn "
    "y ddeuddegfed ganrif gan Walter de Mapes, caplan Harri I, gydag allorlun cywrain, rhan o’r hen sgrîn bren a "
    "ffenestr yn y gangell ogleddol un droedfedd ar ddeg wrth ddeuddeg; capeli’r Bedyddwyr, y Wesleaid, y Methodistiaid "
    "Calfinaidd a’r Annibynwyr; gwrthglawdd o’r enw Castle Ditches a Ffynnon Llancarfan, y dywedir ei bod yn gwella "
    "clefydau’r croen; brodor o’r plwyf oedd Caradog o Lancarfan, hanesydd Cymru o Gadwaladr hyd ei amser ei hun ac un "
    "o gyfoeswyr Sieffre o Fynwy, a throwyd ei waith Lladin i’r Saesneg gan Humphrey Llwyd."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp493-505")

_c("f10b-lewis-llanddona", _LS, "Llanddona (Llan-Ddona)", _LEWIS,
   ("Llanddona had 506 people and takes its name from St Dona; it lies in the east of Anglesey on a peninsula that "
    "separates the bay of Beaumaris from the Irish Sea; its many scattered farmhouses give it an air of cheerfulness; "
    "Cremlyn Mynach, an old house now held by a farmer, has a window showing it was a gentleman’s home in the sixteenth "
    "century; a considerable herring fishery is carried on in season at Red Wharf bay; the church stands on the shore "
    "of Red Wharf bay in a sequestered nook overhung by high hills, and though small has a nave, chancel, transepts "
    "and a southern chapel belonging to the Bulkeley family; it was put into good repair in 1846 by the Rev. Dr Owen, "
    "rural dean; in the north wall of the nave is a stone with a zigzag or chevron pattern, a relic of a much older "
    "building replaced in the fifteenth century by the present one.",
    "Roedd gan Landdona 506 o bobl, ac mae’n cymryd ei henw oddi wrth Sant Dona; saif yn nwyrain Môn ar benrhyn sy’n "
    "gwahanu bae Biwmares oddi wrth Fôr Iwerddon; mae ei ffermdai niferus ar wasgar yn rhoi golwg siriol iddo; mae "
    "ffenestr Cremlyn Mynach, hen dŷ sydd bellach yn nwylo ffermwr, yn dangos iddo fod yn gartref bonheddwr yn yr "
    "unfed ganrif ar bymtheg; ceir pysgota penwaig sylweddol yn ei dymor ym Mae Traeth Coch; saif yr eglwys ar lan Bae "
    "Traeth Coch mewn cilfach dawel dan fryniau uchel, ac er ei bod yn fach mae ganddi gorff, cangell, croesfeydd a "
    "chapel deheuol yn perthyn i deulu Bulkeley; fe’i hatgyweiriwyd yn 1846 gan y Parch. Dr Owen, deon gwlad; yn wal "
    "ogleddol y corff mae carreg â phatrwm igam-ogam, crair o adeilad llawer hŷn a ddisodlwyd yn y bymthegfed ganrif."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp505-511")

_c("f10b-lewis-bangoriscoed", _LS, "Bangor-Iscoed", _LEWIS,
   ("At the battle of Chester some 1,150 of 1,200 monks of Bangor Is-coed, who had gone out to pray for the success of "
    "their countrymen, were slain; from this the monastery never recovered, and its surviving monks were dispersed "
    "through the country, some settling in North Wales and others probably serving the Church in South Wales and in "
    "Armorica.",
    "Ym mrwydr Caer lladdwyd tua 1,150 o’r 1,200 o fynaich Bangor Is-coed a aethai allan i weddïo dros lwyddiant eu "
    "cydwladwyr; ni ddaeth y fynachlog dros hynny, a gwasgarwyd ei mynaich a oroesodd drwy’r wlad, rhai yn ymsefydlu "
    "yng Ngogledd Cymru ac eraill, mae’n debyg, yn gwasanaethu’r Eglwys yn Ne Cymru ac yn Llydaw."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp52-68")

_c("f10b-lewis-bangor", _LS, "Bangor", _LEWIS,
   ("By some authorities Deiniol, son of Dunawd, abbot of Bangor Is-coed, built a college here about 525 for the "
    "instruction of youth and support of the clergy; about 550 Maelgwn Gwynedd endowed it with lands and privileges "
    "and made it a see, Deiniol being consecrated first bishop by Dubricius; he was buried on Ynys Enlli; by another "
    "account the few monks who escaped the slaughter at Chester joined the brethren here and transferred to it the "
    "name of their old monastery; no succession of bishops is recorded for nearly 300 years, the first named being "
    "Elvod, who died in 811 according to the Annales Menevenses; Mordav, bishop of Bangor in 940, went with Hywel Dda "
    "and the bishop of St Asaph to Rome to obtain the pope’s confirmation of his laws; in the rising of Owain Glyndŵr, "
    "Llewelyn Bifort, a Welshman, was made bishop by Owain and was outlawed in 1406; the rising is said to have been "
    "planned chiefly in the house of David Daron, Dean of Bangor, who was outlawed; the cathedral lay in ruins for "
    "nearly ninety years until Bishop Dean rebuilt the choir; Dean Kyffin, instituted about 1480, was an active "
    "partisan of the Earl of Richmond, and as Henry VII the king granted him lands and leave to endow a chantry in "
    "the south transept, at whose entrance he was buried; Telford chose Ynys-y-moch for the suspension bridge, work "
    "began in July 1818, the first stone was laid on 10 August 1819, some 400 men were employed, the sixteen main "
    "chains of hammered iron were made at Shrewsbury, the roadway is 100 feet above spring tides and the pyramids 560 "
    "feet apart; the bridge opened on 30 January 1826, the first vehicle being the London and Holyhead mail at about "
    "half past one in the morning; the Borth fairs at the Menai bridge draw more cattle than any other fairs in North "
    "Wales.",
    "Yn ôl rhai awdurdodau adeiladodd Deiniol, mab Dunawd, abad Bangor Is-coed, goleg yma tua 525 i hyfforddi’r ifanc "
    "a chynnal y clerigwyr; tua 550 gwaddolodd Maelgwn Gwynedd hi â thiroedd a breintiau a’i gwneud yn esgobaeth, a "
    "chysegrwyd Deiniol yn esgob cyntaf gan Ddyfrig; claddwyd ef ar Ynys Enlli; yn ôl hanes arall ymunodd yr ychydig "
    "fynaich a ddihangodd o’r lladdfa yng Nghaer â’r brodyr yma gan drosglwyddo iddi enw eu hen fynachlog; ni chofnodir "
    "olyniaeth esgobion am bron i 300 mlynedd, a’r cyntaf a enwir yw Elfod, a fu farw yn 811 yn ôl yr Annales "
    "Menevenses; aeth Mordaf, esgob Bangor yn 940, gyda Hywel Dda ac esgob Llanelwy i Rufain i gael cadarnhad y pab i’w "
    "gyfreithiau; yng ngwrthryfel Owain Glyndŵr gwnaed Llywelyn Bifort, Cymro, yn esgob gan Owain, a’i wahardd yn "
    "1406; dywedir i’r gwrthryfel gael ei gynllunio’n bennaf yn nhŷ Dafydd Daron, Deon Bangor, a waharddwyd; bu’r "
    "eglwys gadeiriol yn adfail am bron i naw deg mlynedd nes i’r Esgob Dean ailadeiladu’r gangell; roedd y Deon "
    "Kyffin, a sefydlwyd tua 1480, yn gefnogwr brwd i Iarll Richmond, a rhoddodd Harri VII iddo diroedd a chaniatâd i "
    "waddoli siantri yn y groesfa ddeheuol, a chladdwyd ef wrth ei mynedfa; dewisodd Telford Ynys-y-moch i’r bont grog, "
    "dechreuwyd y gwaith ym mis Gorffennaf 1818, gosodwyd y garreg gyntaf ar 10 Awst 1819, cyflogwyd tua 400 o ddynion, "
    "gwnaed yr un gadwyn ar bymtheg o haearn gyr yn Amwythig, mae’r ffordd 100 troedfedd uwchben y llanw mawr a’r "
    "pyramidiau 560 troedfedd ar wahân; agorwyd y bont ar 30 Ionawr 1826, a’r cerbyd cyntaf oedd post Llundain a "
    "Chaergybi tua hanner awr wedi un y bore; mae ffeiriau’r Borth wrth bont y Borth yn denu mwy o wartheg nag unrhyw "
    "ffeiriau eraill yng Ngogledd Cymru."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp52-68")

_c("f10b-lewis-llanrwst", _LS, "Llanrwst (Llan-Rwst)", _LEWIS,
   ("In 952 (Lewis’s date) the sons of Hywel Dda laid waste North Wales as far as the Conwy and were met at Llanrwst by "
    "the sons of Idwal Foel, who won after an obstinate fight in which many men of rank fell on both sides, and "
    "pursued them into South Wales in revenge; the Conwy is navigable to Trefriw for vessels of sixty tons, which bring "
    "coal, lime, timber and groceries and take back slate and ore; coracles are used for salmon and smelts; the "
    "Saturday market serves people up to twenty miles away, corn being sold not by sample but in small quantities "
    "suited to the buyer; at the September and October fairs great numbers of cattle are sold to English drovers; the "
    "old town hall was built by Maurice Wynne of Caer Melwr in 1661, with a clock and cupola holding the market bell, "
    "crowned by a gilt eagle; the church of St Grwst is said to stand on ground given by Rhun son of Nefydd Hardd, and "
    "the present building, of the early fifteenth century, has 743 sittings; the Gwydir chapel, built by Sir Richard "
    "Wynne, is decorated with carved work, has a carved and fretted roof said to come from Maenan Abbey, a white marble "
    "slab tracing the founder’s pedigree to Owain Gwynedd, engraved brasses with portraits of the family and a monument "
    "to Sir John Wynne, the antiquary of the History of the Gwydir Family; Llywelyn the Great’s stone coffin, from "
    "Aberconwy by way of Maenan, was brought to the church at the Dissolution; beside it lies the armed effigy of Hywel "
    "Coetmor, grandson of Dafydd, brother of Llywelyn ap Gruffudd, owner of Gwydir before the Wynns; St Mary’s church, "
    "consecrated in 1842, was built for those who do not understand Welsh, the service in the mother church being "
    "exclusively in Welsh.",
    "Yn 952 (dyddiad Lewis) anrheithiodd meibion Hywel Dda Ogledd Cymru hyd at afon Conwy a chawsant eu cyfarfod yn "
    "Llanrwst gan feibion Idwal Foel, a enillodd wedi brwydr ffyrnig lle syrthiodd llawer o wŷr o dras ar y ddwy ochr, "
    "a’u hymlid i Dde Cymru i ddial; mae’r Conwy yn fordwyol hyd Drefriw i longau trigain tunnell, sy’n dod â glo, "
    "calch, coed a nwyddau ac yn cludo llechi a mwyn yn ôl; defnyddir cyryglau at eogiaid a brwyniaid; mae marchnad y "
    "Sadwrn yn gwasanaethu pobl hyd at ugain milltir i ffwrdd, a gwerthir ŷd nid wrth sampl ond yn feintiau bach yn ôl "
    "gallu’r prynwr; yn ffeiriau Medi a Hydref gwerthir llawer iawn o wartheg i borthmyn o Loegr; codwyd yr hen neuadd "
    "dref gan Maurice Wynne o Gaer Melwr yn 1661, gyda chloc a chwpola’n dal cloch y farchnad, a choron o eryr euraid; "
    "dywedir bod eglwys Sant Grwst ar dir a roddwyd gan Run fab Nefydd Hardd, ac mae gan yr adeilad presennol, o "
    "ddechrau’r bymthegfed ganrif, 743 o seddau; mae capel Gwydir, a godwyd gan Syr Richard Wynne, wedi’i addurno â "
    "gwaith cerfiedig, ac mae ganddo do cerfiedig y dywedir iddo ddod o Abaty Maenan, llechen o farmor gwyn yn olrhain "
    "ach y sylfaenydd at Owain Gwynedd, pres engrafiedig â phortreadau’r teulu a chofeb i Syr John Wynne, hynafiaethydd "
    "History of the Gwydir Family; daethpwyd ag arch garreg Llywelyn Fawr, o Aberconwy drwy Faenan, i’r eglwys adeg y "
    "Diddymu; wrth ei hymyl gorwedd delw arfog Hywel Coetmor, ŵyr Dafydd, brawd Llywelyn ap Gruffudd, perchennog Gwydir "
    "cyn y Wynniaid; codwyd eglwys y Santes Fair, a gysegrwyd yn 1842, i’r rhai nad oeddent yn deall Cymraeg, a’r "
    "gwasanaeth yn y fam eglwys yn gyfan gwbl yn Gymraeg."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp85-98")

_c("f10b-lewis-llanelly", _LS, "Llanelly (Brecknock)", _LEWIS,
   ("The chief hills of the parish are the Gilwern, Disgwilva, Dinas and Brynmawr, ‘on which last is a great number of "
    "houses’; of about fifteen meeting-houses in the parish six are at Brynmawr, where a population of several "
    "thousand people depends on Mr Bailey’s great ironworks at Nant-y-glo in Monmouthshire; at Brynmawr is a school "
    "built by the dissenters and wholly supported by the parents; a free school is greatly needed, and there is "
    "neither school nor chapel of the Established Church.",
    "Prif fryniau’r plwyf yw’r Gilwern, y Disgwylfa, y Dinas a Brynmawr, ‘ac ar yr olaf mae nifer mawr o dai’; o’r tua "
    "phymtheg addoldy yn y plwyf mae chwech ym Mrynmawr, lle mae poblogaeth o rai miloedd yn dibynnu ar waith haearn "
    "mawr Mr Bailey yn Nant-y-glo yn sir Fynwy; ym Mrynmawr mae ysgol a godwyd gan yr anghydffurfwyr ac a gynhelir yn "
    "llwyr gan y rhieni; mae angen mawr am ysgol rad, ac nid oes ysgol na chapel yn perthyn i’r Eglwys Sefydledig."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp1-14")

_c("f10b-lewis-aberffraw", _LS, "Aberfraw (Aber-Fraw)", _LEWIS,
   ("By tradition Caswallon Lawhir built a palace here about the middle of the fifth century, and after his successors moved to Caer Seiont it was re-established in 870 by Rhodri the Great after his defeat of Burhred of Mercia; the parish has between 5,000 and 6,000 acres, about two-thirds arable, with about 300 acres of common, and the Chester and Holyhead railway runs near; by tradition Rhodri the Great fixed his supreme court of judicature at Aberffraw, which until the death of "
    "Llywelyn in 1282 remained the ordinary residence of the Welsh sovereigns; one of the three copies of the laws of "
    "Hywel Dda was kept here; in 966 the palace was destroyed by the Irish but was rebuilt; the parish had 1,336 "
    "people on the shore of Carnarvon bay; the Fraw rises in a lake just above the village and forms at its mouth a "
    "small harbour for vessels of forty tons; great quantities of oats and barley are shipped; black cattle, sheep "
    "and pigs are bred, and the people live by farming and fishing; St Beuno’s church has 800 sittings; the ruined "
    "chapel of Eglwys y Beili was rebuilt for a school in 1729 by Sir Arthur Owen, endowed to teach six poor children, "
    "and now has thirty boys and fifteen girls; blue glass beads called Gleiniau Nadroedd, snake gems, are often found "
    "and used as charms; the eisteddfodau of the bards of the district were held at Aberffraw as long as it was a "
    "royal residence.",
    "Yn ôl traddodiad cododd Caswallon Lawhir lys yma tua chanol y bumed ganrif, ac wedi i’w olynwyr symud i Gaer Seiont fe’i hailsefydlwyd yn 870 gan Rodri Mawr wedi iddo drechu Burhred o Fersia; mae gan y plwyf rhwng 5,000 a 6,000 erw, tua dwy ran o dair yn dir âr, gyda thua 300 erw o gomin, ac mae rheilffordd Caer a Chaergybi yn rhedeg gerllaw; yn ôl traddodiad gosododd Rhodri Mawr ei brif lys barn yn Aberffraw, a fu hyd farwolaeth Llywelyn yn 1282 yn "
    "gartref arferol rheolwyr Cymru; cedwid yma un o dri chopi cyfreithiau Hywel Dda; yn 966 dinistriwyd y llys gan y "
    "Gwyddelod ond fe’i hailadeiladwyd; roedd gan y plwyf 1,336 o bobl ar lan bae Caernarfon; mae’r Ffraw yn codi mewn "
    "llyn ychydig uwchlaw’r pentref ac yn gwneud harbwr bach wrth ei haber i longau deugain tunnell; allforir llawer o "
    "geirch a haidd; megir gwartheg duon, defaid a moch, ac mae’r bobl yn byw ar ffermio a physgota; mae gan eglwys "
    "Sant Beuno 800 o seddau; ailadeiladwyd capel adfeiliedig Eglwys y Beili yn ysgol yn 1729 gan Syr Arthur Owen, a’i "
    "gwaddoli i ddysgu chwech o blant tlawd, ac mae ynddi bellach ddeg ar hugain o fechgyn a phymtheg o ferched; ceir "
    "yn aml fwclis glas o wydr a elwir gleiniau nadroedd, a ddefnyddir fel swynau; cynhelid eisteddfodau beirdd y fro "
    "yn Aberffraw cyhyd ag yr oedd yn llys brenhinol."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp1-12")

_c("f10b-lewis-penmachno", _LS, "Penmachno (Pen-Machno)", _LEWIS,
   ("Penmachno had 1,274 people and 13,000 acres; the Machno rises to the south-west, and the Conwy has its source in "
    "a fine lake within the parish; the surface is mountainous, the valleys fertile and well cultivated and the views "
    "from the high ground picturesque; copper and lead are supposed to lie in the mountains, and in 1784 the Crown "
    "leased the minerals of the common of Llechwedd Oernant to Mrs Anne Robinson for thirty-one years; many of the "
    "people are quarrymen; there are chapels of the Calvinistic and Wesleyan Methodists, a Church day school, another day school and four Sunday schools of the dissenters; fairs on 17 April, 18 August and 20 October; Richard Anwyll left £200 for the poor in "
    "1681; Roderick Lloyd of Middlesex in 1729 left £10 a year for the minister to teach the children of the poor to "
    "read and write English free, and lands of 135 acres in Llanycil for an almshouse for five old men and five old "
    "women, a substantial building of ten rooms a quarter of a mile from the church, each inmate receiving ten "
    "shillings a month; he also left £100 for bread for the poor every Sunday and meat on Christmas Eve.",
    "Roedd gan Benmachno 1,274 o bobl a 13,000 erw; mae’r Machno’n codi i’r de-orllewin, a tharddiad y Conwy mewn llyn "
    "hardd o fewn y plwyf; mae’r tir yn fynyddig, y dyffrynnoedd yn ffrwythlon ac wedi’u trin yn dda a’r golygfeydd o’r "
    "tir uchel yn hardd; tybir bod copr a phlwm yn y mynyddoedd, ac yn 1784 gosododd y Goron fwynau comin Llechwedd "
    "Oernant i Mrs Anne Robinson am un mlynedd ar ddeg ar hugain; chwarelwyr yw llawer o’r bobl; mae capeli’r Methodistiaid Calfinaidd a’r Wesleaid, ysgol ddyddiol yr Eglwys, ysgol ddyddiol arall a phedair ysgol Sul gan yr anghydffurfwyr; ffeiriau ar 17 "
    "Ebrill, 18 Awst a 20 Hydref; gadawodd Richard Anwyll £200 i’r tlodion yn 1681; yn 1729 gadawodd Roderick Lloyd o "
    "Middlesex £10 y flwyddyn i’r gweinidog ddysgu plant y tlodion i ddarllen ac ysgrifennu Saesneg yn rhad, a "
    "thiroedd o 135 erw yn Llanycil i godi elusendy i bum hen ŵr a phum hen wraig, adeilad cadarn o ddeg ystafell "
    "chwarter milltir o’r eglwys, a phob un yn derbyn deg swllt y mis; gadawodd hefyd £100 at fara i’r tlodion bob Sul "
    "a chig ar noswyl Nadolig."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp299-308")

# ---------------------------------------------------------------- Dictionary of Welsh Biography
_c("f10b-dwb-hjones", _DS, "JONES, Sir HENRY (1852–1922), philosopher", _DWB,
   ("Born at Llangernyw on 30 November 1852, a shoemaker’s son; apprenticed to his father at twelve; trained as a "
    "teacher at Bangor Normal College and for two years kept an elementary school at Brynaman; won a Dr Williams "
    "scholarship and in 1875 entered Glasgow University, where Edward Caird shaped his thought; graduated in 1878 and "
    "won the Clark fellowship, four years at Oxford and in Germany; in 1882 he married Annie Walker of Kilbirnie; lecturer at Aberystwyth 1882, professor at Bangor "
    "1884, St Andrews 1891 and Glasgow, as Caird’s successor, 1894; an outstanding teacher, to whom philosophy was a "
    "way of life; the Bible and the great poets fed his thought and style; Browning as a Philosophical and Religious "
    "Teacher (1891), A Faith that Enquires (1922), the Gifford Lectures of 1920–21; founded the Glasgow Civic Society; a "
    "leader of the movement for the Intermediate Education Act of 1889, and author of the plan of a ‘penny rate’ from "
    "the county councils for higher education; F.B.A. 1904, knighted 1912, C.H. and Cymmrodorion medal 1922; died at "
    "Tighnabruaich, Argyll, 4 February 1922; the balance of the 1934 birthplace fund founded a prize in moral and "
    "political philosophy at Aberystwyth, Bangor, Coleg Harlech, St Andrews and Glasgow.",
    "Ganed yn Llangernyw ar 30 Tachwedd 1852, mab crydd; prentisiwyd ef i’w dad yn ddeuddeg oed; hyfforddodd yn athro "
    "yng Ngholeg Normal Bangor a bu am ddwy flynedd yn cadw ysgol elfennol ym Mrynaman; enillodd ysgoloriaeth Dr "
    "Williams ac yn 1875 aeth i Brifysgol Glasgow, lle lluniodd Edward Caird ei feddwl; graddiodd yn 1878 ac enillodd "
    "gymrodoriaeth Clark, pedair blynedd yn Rhydychen ac yn yr Almaen; yn 1882 priododd Annie Walker o Kilbirnie; darlithydd yn Aberystwyth 1882, athro ym Mangor "
    "1884, St Andrews 1891 a Glasgow, yn olynydd i Caird, 1894; athro eithriadol, a athroniaeth iddo’n ffordd o fyw; "
    "porthwyd ei feddwl a’i arddull gan y Beibl a’r beirdd mawr; Browning as a Philosophical and Religious Teacher "
    "(1891), A Faith that Enquires (1922), Darlithoedd Gifford 1920–21; sefydlodd Gymdeithas Ddinesig Glasgow; un o "
    "arweinwyr y mudiad dros Ddeddf Addysg Ganolraddol 1889, ac awdur y cynllun ‘treth geiniog’ gan y cynghorau sir at "
    "addysg uwch; F.B.A. 1904, urddwyd yn farchog 1912, C.H. a medal y Cymmrodorion 1922; bu farw yn Tighnabruaich, "
    "Argyll, 4 Chwefror 1922; sefydlodd gweddill cronfa’r man geni (1934) wobr mewn athroniaeth foesol a gwleidyddol yn "
    "Aberystwyth, Bangor, Coleg Harlech, St Andrews a Glasgow."),
   "https://biography.wales/article/s-JONE-HEN-1852")

_c("f10b-dwb-gibson", _DS, "GIBSON, JOHN (1790–1866), sculptor", _DWB,
   ("Son of William and Jane Gibson of the parish of Gyffin, christened at Conwy 19 June 1790; his parents moved to "
    "Liverpool when he was nine; apprenticed at fourteen to cabinet-makers and wood-carvers, then to Messrs Francis as "
    "a worker in marble; William Roscoe, the historian, was his first patron, and Roscoe’s granddaughter, Mrs Henry "
    "Sandbach of Hafodunos, remained his close friend and probably his only link with Wales in later years; reached "
    "Rome in October 1817 and studied under Canova and Thorwaldsen; worked for the Duke of Devonshire, Sir George "
    "Beaumont and Sir Watkin Williams Wynn; coloured his sculpture after the Greeks, most famously the Tinted Venus; "
    "R.A. 1835; he visited England in 1844 for his statue of Huskisson at Liverpool and in 1850 and 1851 to model the statue of the queen; he exhibited thirty-three works at the Royal Academy between 1816 and 1864; died at Rome 27 January 1866; left the contents of his studio to the Royal Academy; the National Library of Wales has three manuscript volumes of his letters and about a hundred of his original sketches.",
    "Mab William a Jane Gibson o blwyf Gyffin, a fedyddiwyd yng Nghonwy 19 Mehefin 1790; symudodd ei rieni i Lerpwl pan "
    "oedd yn naw oed; prentisiwyd ef yn bedair ar ddeg i wneuthurwyr cypyrddau a cherfwyr coed, wedyn i Messrs Francis "
    "yn weithiwr marmor; William Roscoe, yr hanesydd, oedd ei noddwr cyntaf, a bu wyres Roscoe, Mrs Henry Sandbach o "
    "Hafodunos, yn gyfaill agos iddo ac yn ôl pob tebyg ei unig gysylltiad â Chymru yn ei flynyddoedd olaf; cyrhaeddodd "
    "Rufain ym mis Hydref 1817 ac astudio dan Canova a Thorwaldsen; gweithiodd i Ddug Devonshire, Syr George Beaumont "
    "a Syr Watkin Williams Wynn; lliwiai ei gerfluniau yn null y Groegiaid, yn enwocaf y Tinted Venus; R.A. 1835; ymwelodd â Lloegr yn 1844 ar gyfer ei gerflun o Huskisson yn Lerpwl ac yn 1850 ac 1851 i fodelu cerflun y frenhines; arddangosodd dri gwaith ar ddeg ar hugain yn yr Academi Frenhinol rhwng 1816 ac 1864; bu farw yn Rhufain 27 Ionawr 1866; gadawodd gynnwys ei stiwdio i’r Academi Frenhinol; mae gan Lyfrgell Genedlaethol Cymru dair cyfrol o’i lythyrau a thua chant o’i frasluniau gwreiddiol."),
   "https://biography.wales/article/s-GIBS-JOH-1790")

_c("f10b-dwb-wilson", _DS, "WILSON family, of Trefeglwys; WILSON, RICHARD (1713–1782), landscape painter", _DWB,
   ("Hugh Wilson, rector of Trefeglwys (1674) and Llangurig (1676), was the son of Richard and Joanna Wilson of Bwlch-y-llyn, Trefeglwys; his son John Wilson (1680–1728) was ordained in 1703, was rector of Gwaunysgor 1709–11 and of Penegoes 1711–28, died 31 August 1728 and was buried at his native Trefeglwys; he and his wife Alice had five sons and a daughter, Richard the painter being the third son; in London Richard painted a View of Dover, engraved in 1747, and a View of Westminster Bridge, signed and dated 1746, is at Philadelphia; he exhibited landscapes at the Society of Artists 1760–68; he is represented in most of the chief public collections of Europe and America.",
    "Roedd Hugh Wilson, rheithor Trefeglwys (1674) a Llangurig (1676), yn fab i Richard a Joanna Wilson o Fwlch-y-llyn, Trefeglwys; ordeiniwyd ei fab John Wilson (1680–1728) yn 1703, bu’n rheithor Gwaunysgor 1709–11 a Phenegoes 1711–28, bu farw 31 Awst 1728 a’i gladdu yn Nhrefeglwys, ei fro enedigol; bu i John a’i wraig Alice bum mab a merch, a Richard yr arlunydd oedd y trydydd mab; yn Llundain peintiodd Richard View of Dover, a engrafwyd yn 1747, ac mae View of Westminster Bridge, wedi’i lofnodi a’i ddyddio 1746, yn Philadelphia; arddangosodd dirluniau gyda’r Society of Artists 1760–68; mae ei waith ym mhrif gasgliadau cyhoeddus Ewrop ac America."),
   "https://biography.wales/article/s-WILS-RIC-1713")

_c("f10b-dwb-tjones", _DS, "JONES, THOMAS (1742–1803), painter", _DWB,
   ("Born 26 September 1742, son of Thomas and Hannah Jones of Trefonnen in Cefnllys, Radnorshire, who moved to "
    "Pencerrig near Builth; left Oxford in 1761 to devote himself to painting; in March 1763 became Richard Wilson’s "
    "pupil, agreeing to pay fifty guineas for two years’ tuition; premiums from the Society of Arts for landscape in "
    "1767 and 1768; settled in Rome and moved to Naples in 1780, carrying out many commissions in Italy; high sheriff "
    "of Radnorshire 1791; died at Pencerrig in May 1803; many of his paintings are still owned by the family.",
    "Ganed 26 Medi 1742, mab Thomas a Hannah Jones o Drefonnen yng Nghefnllys, sir Faesyfed, a symudodd i Bencerrig ger "
    "Llanfair-ym-Muallt; gadawodd Rydychen yn 1761 i ymroi i beintio; ym mis Mawrth 1763 daeth yn ddisgybl i Richard "
    "Wilson, gan gytuno i dalu hanner can gini am ddwy flynedd o hyfforddiant; gwobrau gan y Society of Arts am "
    "dirlun yn 1767 ac 1768; ymsefydlodd yn Rhufain a symud i Napoli yn 1780, gan wneud llawer o gomisiynau yn yr "
    "Eidal; uchel siryf sir Faesyfed 1791; bu farw ym Mhencerrig ym mis Mai 1803; mae llawer o’i luniau yn eiddo i’r "
    "teulu o hyd."),
   "https://biography.wales/article/s-JONE-THO-1742")

_c("f10b-dwb-wmorgan", _DS, "MORGAN, WILLIAM (c. 1545–1604), bishop and translator of the Bible", _DWB,
   ("Born at Tŷ Mawr, Wybrnant, Penmachno, son of John ap Morgan ap Llywelyn, a copyholder on the Gwydir estates, and "
    "Lowri, daughter of William ap John ap Madog; reputed to have had his early education from a former monk; entered "
    "St John’s College, Cambridge, as a sub-sizar in 1565; B.A. 1568, M.A. 1571, B.D. 1578, D.D. 1583; unlikely to have been a pupil of Tremellius, but he could have used Tremellius’s Latin Old Testament, published at Frankfurt in 1575 and reprinted in London in 1579–80; in 1579 he first met Archbishop Whitgift, who greatly encouraged him in his work of translation; parson of Pennant Melangell 1588–95; ordained "
    "deacon at Ely on 15 April 1568, aged 23, and priest on 21 December; vicar of Welshpool, sinecure rector of "
    "Denbigh, vicar of Llanrhaeadr-ym-Mochnant, rector of Llanfyllin; he completed the Bible at Llanrhaeadr; with the "
    "hospitality of Gabriel Goodman he supervised its printing in London from late 1587, and it was published between "
    "September and 20 November 1588; in his dedication to the queen he eloquently argued the need for it; he joined "
    "the vigour and purity of the medieval classics with a new flexibility and range, and his work marks the real "
    "beginnings of the literature and Protestantism of modern Wales; his Psalms appeared separately in 1588; "
    "consecrated bishop of Llandaf 30 June 1595, translated to St Asaph 1601, zealous in encouraging preaching and "
    "rebuilding; died 10 September 1604.",
    "Ganed yn Nhŷ Mawr, Wybrnant, Penmachno, mab John ap Morgan ap Llywelyn, deiliad copi ar stadau Gwydir, a Lowri, "
    "merch William ap John ap Madog; dywedir iddo gael ei addysg gynnar gan gyn-fynach; aeth i Goleg Sant Ioan, "
    "Caergrawnt, yn is-sisar yn 1565; B.A. 1568, M.A. 1571, B.D. 1578, D.D. 1583; annhebyg iddo fod yn ddisgybl i Tremellius, ond gallai fod wedi defnyddio Hen Destament Lladin Tremellius, a gyhoeddwyd yn Frankfurt yn 1575 a’i ailargraffu yn Llundain yn 1579–80; yn 1579 cyfarfu gyntaf â’r Archesgob Whitgift, a’i calonogodd yn fawr yn ei waith cyfieithu; person Pennant Melangell 1588–95; ordeiniwyd yn ddiacon yn Ely ar 15 "
    "Ebrill 1568, yn 23 oed, ac yn offeiriad ar 21 Rhagfyr; ficer y Trallwng, rheithor segur Dinbych, ficer "
    "Llanrhaeadr-ym-Mochnant, rheithor Llanfyllin; cwblhaodd y Beibl yn Llanrhaeadr; drwy letygarwch Gabriel Goodman "
    "goruchwyliodd ei argraffu yn Llundain o ddiwedd 1587, a chyhoeddwyd ef rhwng mis Medi ac 20 Tachwedd 1588; yn ei "
    "gyflwyniad i’r frenhines dadleuodd yn huawdl dros yr angen amdano; unodd egni a phurdeb y clasuron canoloesol ag "
    "ystwythder ac ystod newydd, ac mae ei waith yn nodi gwir ddechrau llenyddiaeth a Phrotestaniaeth y Gymru fodern; "
    "ymddangosodd ei Salmau ar wahân yn 1588; cysegrwyd yn esgob Llandaf 30 Mehefin 1595, symudodd i Lanelwy 1601, yn "
    "selog dros annog pregethu ac ailadeiladu; bu farw 10 Medi 1604."),
   "https://biography.wales/article/s-MORG-WIL-1545")

_c("f10b-dwb-gowen", _DS, "OWEN, GEORGE (c. 1552–1613), of Henllys, antiquary", _DWB,
   ("Born about 1552 at Henllys, Nevern, eldest son of William Owen, lord of Cemais; the most influential squire in "
    "north Pembrokeshire; on familiar terms with William Camden, whom he helped, with Lewys Dwnn, Thomas Jones (‘Twm "
    "Sion Cati’) and other antiquaries and genealogists; gave his patronage and the hospitality of Henllys to many "
    "Welsh bards; sheriff of Pembrokeshire in 1587 and 1602, deputy vice-admiral for Pembroke and Cardigan, and active in urging the fortifying of Milford Haven against a feared Spanish invasion; he wrote A Dialogue of the present Government of Wales in 1594 and, in 1602, the work commonly known as the Description of Wales; his most important work is The Description of Penbrockshire, whose First Booke was completed on 18 "
    "May 1603; died 26 August 1613, buried at Nevern.",
    "Ganed tua 1552 yn Henllys, Nanhyfer, mab hynaf William Owen, arglwydd Cemais; y sgweier mwyaf dylanwadol yng "
    "ngogledd sir Benfro; yn gyfeillgar â William Camden, a gynorthwyodd, â Lewys Dwnn, Thomas Jones (‘Twm Siôn Cati’) "
    "a hynafiaethwyr ac achyddion eraill; rhoes ei nawdd a lletygarwch Henllys i lawer o feirdd Cymru; siryf sir Benfro yn 1587 ac 1602, is-lyngesydd dirprwy dros Benfro a Cheredigion, ac yn weithgar yn annog cadarnhau Aberdaugleddau rhag ofn goresgyniad gan Sbaen; ysgrifennodd A Dialogue of the present Government of Wales yn 1594 ac, yn 1602, y gwaith a elwir yn gyffredin y Description of Wales; ei waith pwysicaf "
    "yw The Description of Penbrockshire, y cwblhawyd ei ‘First Booke’ ar 18 Mai 1603; bu farw 26 Awst 1613, a’i gladdu "
    "yn Nanhyfer."),
   "https://biography.wales/article/s-OWEN-GEO-1552")

_c("f10b-dwb-dwnn", _DS, "DWNN, LEWYS (c. 1550–c. 1616), of Betws Cedewain, genealogist", _DWB,
   ("Of Betws Cedewain, Montgomeryshire; Hywel ap Syr Mathew, Wiliam Llŷn and Owain Gwynedd were his teachers; his poems are dated from 1568 to 1616, addressed to leading men all over Wales, among them a panegyric to Cardiff (1601) and cywyddau to Dr John Davies of Mallwyd and Bishop William Morgan (1600); in "
    "February 1585 he became deputy to Robert Cooke, Clarenceux, and William Flower, Norroy, to work ‘as debyt Herawt "
    "at Arms for the three provinces of Kymry’; he went on collecting pedigrees until 1614; his manuscripts are in the "
    "Egerton and Peniarth collections; the whole was published in two volumes at Llandovery in 1846, edited by S. R. "
    "Meyrick.",
    "O Fetws Cedewain, sir Drefaldwyn; Hywel ap Syr Mathew, Wiliam Llŷn ac Owain Gwynedd oedd ei athrawon; dyddiwyd ei gerddi o 1568 hyd 1616, i wŷr blaenllaw drwy Gymru, yn eu plith moliant i Gaerdydd (1601) a chywyddau i Dr John Davies o Fallwyd a’r Esgob William Morgan (1600); ym mis "
    "Chwefror 1585 daeth yn ddirprwy i Robert Cooke, Clarenceux, a William Flower, Norroy, i weithio ‘as debyt Herawt "
    "at Arms for the three provinces of Kymry’; parhaodd i gasglu achau hyd 1614; mae ei lawysgrifau yng nghasgliadau "
    "Egerton a Peniarth; cyhoeddwyd y cyfan mewn dwy gyfrol yn Llanymddyfri yn 1846, dan olygyddiaeth S. R. Meyrick."),
   "https://biography.wales/article/s-DWNN-LEW-1550")

_c("f10b-dwb-price", _DS, "PRICE (or PRYS), Sir JOHN (1502?–1555), of Brecon Priory", _DWB,
   ("Notary public, the king’s principal registrar in causes ecclesiastical and secretary of the Council in Wales and "
    "the Marches; obtained Brecon priory in 1537–38; one of the first collectors of manuscripts of Welsh interest; "
    "according to Bishop Richard Davies he caused the Paternoster, the Creed and the Decalogue to be printed in Welsh, "
    "the primer Yn y Lhyvyr hwnn of 1546/7; he entered the controversy provoked by Polydore Vergil’s attack on Geoffrey "
    "of Monmouth and defended Brutus, the Trojan origin of the Britons and the account of Arthur’s empire; his son "
    "Richard published his defence in 1573 as Historiae Britannicae Defensio; he wrote in Latin a description of "
    "Cambria, translated by Humphrey Llwyd and included by David Powel in his Historie of Cambria, 1584.",
    "Notari cyhoeddus, prif gofrestrydd y brenin mewn achosion eglwysig ac ysgrifennydd Cyngor Cymru a’r Gororau; "
    "cafodd briordy Aberhonddu yn 1537–38; un o’r casglwyr cyntaf o lawysgrifau Cymreig; yn ôl yr Esgob Richard Davies "
    "ef a barodd argraffu Gweddi’r Arglwydd, y Credo a’r Deg Gorchymyn yn Gymraeg, y llyfryn Yn y Lhyvyr hwnn o "
    "1546/7; ymunodd yn y ddadl a gododd ymosodiad Polydore Vergil ar Sieffre o Fynwy gan amddiffyn Brutus, tarddiad "
    "Caerdroeaidd y Brytaniaid a’r hanes am ymerodraeth Arthur; cyhoeddodd ei fab Richard ei amddiffyniad yn 1573 fel "
    "Historiae Britannicae Defensio; ysgrifennodd yn Lladin ddisgrifiad o Gymru, a gyfieithwyd gan Humphrey Llwyd ac a "
    "gynhwyswyd gan David Powel yn ei Historie of Cambria, 1584."),
   "https://biography.wales/article/s-PRIC-JOH-1502")

_c("f10b-dwb-tomjones", _DS, "JONES, THOMAS (1870–1955), civil servant, of Rhymney", _DWB,
   ("Born 27 September 1870 in Rhymney, eldest of the nine children of David Benjamin Jones, a shopkeeper; at 14 a "
    "clerk at the Rhymney Iron and Steel Works; Aberystwyth and Glasgow, where he lectured; professor of economics at "
    "Queen’s University, Belfast, 1909–10; transferred to London in 1916 as Assistant Secretary to the Cabinet, later "
    "Deputy Secretary; Lloyd George, Bonar Law and Stanley Baldwin placed great confidence in his judgement; C.H. 1929; "
    "first editor of The Welsh Outlook (1914–16), a founder of the Gregynog Press in 1922 and principal founder of "
    "Coleg Harlech in 1927; more than any other person responsible for the establishment of the body that became the "
    "Arts Council, in 1939; chairman of the South Wales Coalfield Distress Committee; his books include Rhymney "
    "Memories (1938).",
    "Ganed 27 Medi 1870 yn Rhymni, yr hynaf o naw plentyn David Benjamin Jones, siopwr; yn 14 oed yn glerc yng Ngwaith "
    "Haearn a Dur Rhymni; Aberystwyth a Glasgow, lle bu’n darlithio; athro economeg ym Mhrifysgol y Frenhines, Belfast, "
    "1909–10; symudodd i Lundain yn 1916 yn Is-ysgrifennydd y Cabinet, ac yn ddiweddarach yn Ddirprwy Ysgrifennydd; "
    "roedd Lloyd George, Bonar Law a Stanley Baldwin yn ymddiried yn fawr yn ei farn; C.H. 1929; golygydd cyntaf The "
    "Welsh Outlook (1914–16), un o sefydlwyr Gwasg Gregynog yn 1922 a phrif sefydlydd Coleg Harlech yn 1927; yn fwy "
    "na neb yn gyfrifol am sefydlu’r corff a ddaeth yn Gyngor y Celfyddydau, yn 1939; cadeirydd Pwyllgor Cyni Maes Glo "
    "De Cymru; ymhlith ei lyfrau mae Rhymney Memories (1938)."),
   "https://biography.wales/article/s2-JONE-THO-1870")

_c("f10b-dwb-ajohn", _DS, "JOHN, AUGUSTUS EDWIN (1878–1961), artist", _DWB,
   ("Through his sister Gwen, who joined him at the Slade in 1895, he came to know a group of outstanding women "
    "students; the early period of his work is characterised by exceptional drawings, portraits in oils influenced "
    "by the Old Masters and an experimental series of etchings; his painting in north Wales with J. D. Innes in "
    "1910–13 brought out a more modern impressionistic idiom, also seen in his paintings of the south of France, "
    "where he spent long periods in the 1920s; soon after his marriage in 1901 he was appointed to teach art at the "
    "University of Liverpool, where the University Librarian John Sampson taught him Romany, and he and his family "
    "later spent periods travelling through Wales and England in gypsy caravans, which inspired much of his work before "
    "the First World War; after the war, in which he was briefly a war artist in France for the Canadian government, "
    "he was awarded the Order of Merit in 1942; his personal papers are in the National Library of Wales.",
    "Drwy ei chwaer Gwen, a ymunodd ag ef yn y Slade yn 1895, daeth i adnabod criw o fyfyrwragedd eithriadol; nodweddir "
    "cyfnod cynnar ei waith gan ddarluniau eithriadol, portreadau olew dan ddylanwad yr Hen Feistri a chyfres arbrofol "
    "o ysgythriadau; daeth ei beintio yng ngogledd Cymru gyda J. D. Innes yn 1910–13 ag idiom fwy modern ac "
    "argraffiadol i’r amlwg, a welir hefyd yn ei luniau o dde Ffrainc, lle treuliodd gyfnodau hir yn y 1920au; yn fuan wedi ei briodas yn 1901 penodwyd ef i ddysgu celf ym Mhrifysgol Lerpwl, lle dysgodd Llyfrgellydd y Brifysgol, "
    "John Sampson, Romani iddo, ac yn ddiweddarach treuliodd ef a’i deulu gyfnodau’n teithio drwy Gymru a Lloegr mewn "
    "carafannau sipsiwn, a ysbrydolodd lawer o’i waith cyn y Rhyfel Byd Cyntaf; wedi’r rhyfel, pan fu am gyfnod byr yn "
    "arlunydd rhyfel yn Ffrainc i lywodraeth Canada, dyfarnwyd iddo’r Urdd Teilyngdod yn 1942; mae ei bapurau personol "
    "yn Llyfrgell Genedlaethol Cymru."),
   "https://biography.wales/article/s2-JOHN-EDW-1878")

# ---------------------------------------------------------------- other sources
_c("f10b-lbs-grwst", ("Lives of the British Saints", "Lives of the British Saints"),
   "Lives of the British Saints, vol. III, S. Grwst",
   ("S. Baring-Gould and J. Fisher, The Lives of the British Saints (1911)",
    "S. Baring-Gould a J. Fisher, The Lives of the British Saints (1911)"),
   ("Gwrwst, Gorwst or Grwst was the son of Gwaith Hengaer, descended from Coel Hen through Urien Rheged; his mother "
    "was Euronwy, daughter of Clydno Eiddyn; patron of Llanrwst, where is also his cataract, Rhaiadr Rwst; there was "
    "once a wooden image of him in the rood loft; his festival, Gŵyl Rwst, is on 1 December in many Welsh calendars, "
    "including those of the Welsh Prayer Book and New Testament of 1567 and the Bibles of 1588 and 1620; a fair was "
    "held at Llanrwst on the eve of his festival; ‘Sanctus Grwst’ occurs with Daniel and Trillo among the signatories "
    "to the grant by Maelgwn Gwynedd to Kentigern; in the Taxatio of 1291 the place is Lanwrvst.",
    "Mab Gwaith Hengaer oedd Gwrwst, Gorwst neu Grwst, o linach Coel Hen drwy Urien Rheged; ei fam oedd Euronwy, merch "
    "Clydno Eiddyn; nawddsant Llanrwst, lle mae hefyd ei raeadr, Rhaeadr Rwst; bu unwaith ddelw bren ohono yn y "
    "groglofft; mae ei ŵyl, Gŵyl Rwst, ar 1 Rhagfyr mewn llawer o galendrau Cymreig, gan gynnwys rhai’r Llyfr Gweddi "
    "a’r Testament Newydd Cymraeg 1567 a Beiblau 1588 ac 1620; cynhelid ffair yn Llanrwst ar noswyl ei ŵyl; mae "
    "‘Sanctus Grwst’ gyda Deiniol a Thrillo ymhlith tystion rhodd Maelgwn Gwynedd i Gyndeyrn; yn Nhaxatio 1291 "
    "Lanwrvst yw’r lle."),
   "https://archive.org/details/livesofbritishsa03bariuoft")

_c("f10b-lloyd-llanrwst", ("Lloyd", "Lloyd"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, p. 344",
   ("J. E. Lloyd, A History of Wales (Longmans, 1911)", "J. E. Lloyd, A History of Wales (Longmans, 1911)"),
   ("In 952 Iago and Idwal (Ieuaf), sons of Idwal the Bald, led their men as far south as Dyfed; in 954 the sons of "
    "Hywel retaliated by a march into the Conwy valley, where their progress was checked not far from Llanrwst and a "
    "defeat inflicted upon them which emboldened the men of Gwynedd to pursue them into Ceredigion; after these "
    "reverses the southern folk forbore for a time to harass the house of Idwal.",
    "Yn 952 arweiniodd Iago ac Idwal (Ieuaf), meibion Idwal Foel, eu gwŷr cyn belled i’r de â Dyfed; yn 954 talodd "
    "meibion Hywel y pwyth drwy ymdeithio i ddyffryn Conwy, lle ataliwyd hwy heb fod ymhell o Lanrwst a’u trechu, a "
    "rhoes hynny hyder i wŷr Gwynedd eu hymlid i Geredigion; wedi’r colledion hyn peidiodd y deheuwyr am dro ag aflonyddu "
    "ar dŷ Idwal."),
   "https://archive.org/details/historyofwalesfr01lloyuoft")

_c("f10b-lloyd-aberffraw", ("Lloyd", "Lloyd"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 231, 309, 351",
   ("J. E. Lloyd, A History of Wales (Longmans, 1911)", "J. E. Lloyd, A History of Wales (Longmans, 1911)"),
   ("p. 231: Cadwaladr probably spent the close of his life as a monk, and Eglwys Ael or Llangadwaladr claims him as "
    "patron and founder; its situation two miles from Aberffraw, and Cadfan’s tombstone in the same church, suggest "
    "Aberffraw had already become the chief dwelling place of the family; henceforth Aberffraw, a cluster of dwellings "
    "on the little lift above the sand-flat at the mouth of the Ffraw, was the ‘principal seat’ of Gwynedd, and its "
    "possession conferred a dignity and precedence no other title could supply. p. 309: the ruler might be master of "
    "the fifteen cantrefs of Gwynedd with a principal seat at Aberffraw; the codes make no distinction of title between "
    "great and little chief, all are brenhinoedd and arglwyddi, the rulers of Deheubarth and Gwynedd distinguished only "
    "by the larger compensation due to them for dishonour. p. 351: between 950 and 1000 it was unusual for more than "
    "five years to pass without a Danish attack on Wales; Anglesey especially suffered; the raiders sought the plunder "
    "of the monasteries, and the sack of Aberffraw, the royal seat, in 968 stands alone; Holyhead was despoiled in 961, "
    "Penmon in 971, Clynnog in 978.",
    "t. 231: mae’n debyg i Gadwaladr dreulio diwedd ei oes yn fynach, ac mae Eglwys Ael neu Langadwaladr yn ei hawlio’n "
    "nawddsant a sylfaenydd; mae ei lleoliad ddwy filltir o Aberffraw, a charreg fedd Cadfan yn yr un eglwys, yn awgrymu "
    "bod Aberffraw eisoes yn brif drigfan y teulu; o hynny ymlaen Aberffraw, clwstwr o anheddau ar y codiad bach uwchlaw "
    "gwastad tywod aber y Ffraw, oedd ‘prif lys’ Gwynedd, a rhoddai ei meddiant urddas a blaenoriaeth na allai unrhyw "
    "deitl arall. t. 309: gallai’r rheolwr fod yn feistr ar bymtheg cantref Gwynedd gyda’i brif lys yn Aberffraw; nid "
    "yw’r cyfreithiau’n gwahaniaethu mewn teitl rhwng pennaeth mawr a bach, brenhinoedd ac arglwyddi yw pawb, a dim ond "
    "y sarhaed mwy sy’n ddyledus iddynt sy’n gwahaniaethu rheolwyr Deheubarth a Gwynedd. t. 351: rhwng 950 a 1000 anarferol "
    "oedd i fwy na phum mlynedd fynd heibio heb ymosodiad Danaidd ar Gymru; dioddefodd Môn yn arbennig; anrhaith y "
    "mynachlogydd a geisiai’r ysbeilwyr, ac mae anrheithio Aberffraw, y llys brenhinol, yn 968 yn sefyll ar ei ben ei "
    "hun; ysbeiliwyd Caergybi yn 961, Penmon yn 971, Clynnog yn 978."),
   "https://archive.org/details/historyofwalesfr01lloyuoft")

_c("f10b-cadw-boiler", ("Cadw listed building 1869", "Adeilad rhestredig Cadw 1869"),
   "Former Boiler House at Dunlop Semtex Factory, Brynmawr",
   ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
   ("Designed for Brynmawr Rubber Ltd by the Architects’ Co-operative Partnership with the engineers Ove Arup and "
    "Partners; initiated by Lord Forrester, director of the Brimsdown Rubber Company, to provide large-scale employment "
    "in the depressed Valleys; renowned for its thin-shell concrete vaults and domes; built 1946–53 to make floor "
    "tiles, shoe soles and industrial goods, at a cost of £800,000; taken over by Dunlop Semtex in 1956, which made "
    "synthetic flooring for hospitals and public buildings; closed in 1982; listed 1986; the boiler house, built 1946–8, is a high parabolic vaulted block with diamond-lattice glazing and an elevated concrete railway viaduct to its loading doors, listed as part of a renowned and constructionally pioneering complex, the first work of the Architects’ Co-partnership with Sir Ove Arup.",
    "Fe’i cynlluniwyd i Brynmawr Rubber Ltd gan yr Architects’ Co-operative Partnership gyda’r peirianwyr Ove Arup and "
    "Partners; dechreuwyd gan yr Arglwydd Forrester, cyfarwyddwr cwmni rwber Brimsdown, i roi gwaith ar raddfa fawr yn "
    "y Cymoedd dirwasgedig; enwog am ei gromgelloedd a’i chromenni concrit tenau; codwyd 1946–53 i wneud teils llawr, "
    "gwadnau esgidiau a nwyddau diwydiannol, am £800,000; Dunlop Semtex a’i cymerodd yn 1956, gan wneud lloriau "
    "synthetig i ysbytai ac adeiladau cyhoeddus; caeodd yn 1982; rhestrwyd 1986; mae’r tŷ boeler, a godwyd 1946–8, yn floc cromennog parabolig uchel gyda gwydr dellt diemwnt a thraphont reilffordd goncrit uchel at ei ddrysau llwytho, a’i restru fel rhan o gyfadail enwog ac arloesol ei adeiladwaith, gwaith cyntaf yr Architects’ Co-partnership gyda Syr Ove Arup."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1869")

_c("f10b-c20-rubber", ("C20 Society", "Cymdeithas C20"), "Brynmawr Rubber Factory, Gwent, Wales",
   ("The Twentieth Century Society", "The Twentieth Century Society"),
   ("Planned on egalitarian principles, with managers and workers sharing entrances and canteens; the main roof was "
    "nine concrete shells, each 25.9 m long and 18.9 m wide and less than 90 mm thick, in groups of three, with "
    "circular roof lights; Frank Lloyd Wright travelled to the Valleys to see it; in 1986 it became the very first "
    "post-war building in Britain to be listed, at Grade II*; demolished in 2001, leaving the pump and boiler houses.",
    "Wedi’i gynllunio ar egwyddorion cydradd, gyda rheolwyr a gweithwyr yn rhannu mynedfeydd a ffreuturau; naw cragen "
    "goncrit oedd y prif do, pob un yn 25.9 m o hyd, 18.9 m o led a llai na 90 mm o drwch, yn grwpiau o dri, gyda "
    "ffenestri to crwn; teithiodd Frank Lloyd Wright i’r Cymoedd i’w weld; yn 1986 hwn oedd yr adeilad ôl-ryfel cyntaf "
    "oll ym Mhrydain i’w restru, ar Radd II*; dymchwelwyd yn 2001, gan adael y tai pwmp a boeler."),
   "https://c20society.org.uk/lost-modern/brynmawr-rubber-factory-gwent-wales")

_c("f10b-bhs-francis", ("Brynmawr Museum and Historical Society", "Amgueddfa a Chymdeithas Hanes Brynmawr"),
   "Roy Francis", ("Brynmawr Museum and Historical Society", "Amgueddfa a Chymdeithas Hanes Brynmawr"),
   ("Born in Cardiff in 1919, he moved to Brynmawr to live with his parents, Rebecca and Albert Francis; won prizes "
    "at swimming galas in the town’s baths; in September 1936 the Merthyr Express wrote of the promising wing of "
    "Brynmawr’s young rugby team; by the end of 1936 he went to Wigan, then played for Barrow, as a wartime guest for "
    "Dewsbury, and for Warrington; five caps for Wales and one for Great Britain, the first black player selected in "
    "any British international team; signed for Hull FC in 1949 and became the first black coach in British sport, "
    "winning the Championship in 1956 and 1958 and reaching Wembley in 1959 and 1960; coached Leeds 1963–68, "
    "including the ‘Watersplash’ Cup Final of 1968, and won the Championship with Leeds in 1974/75; died in 1989; a "
    "patriotic Welshman who regarded Brynmawr as home; a memorial was unveiled in Brynmawr on 21 October 2023.",
    "Ganed yng Nghaerdydd yn 1919, a symudodd i Frynmawr i fyw gyda’i rieni, Rebecca ac Albert Francis; enillodd "
    "wobrau mewn galâu nofio ym maddonau’r dref; ym mis Medi 1936 ysgrifennodd y Merthyr Express am asgellwr addawol "
    "tîm rygbi ifanc Brynmawr; erbyn diwedd 1936 aeth i Wigan, yna chwaraeodd i Barrow, fel gwestai adeg y rhyfel i "
    "Dewsbury, ac i Warrington; pum cap i Gymru ac un i Brydain Fawr, y chwaraewr du cyntaf a ddewiswyd mewn unrhyw "
    "dîm rhyngwladol Prydeinig; ymunodd â Hull yn 1949 a daeth yn hyfforddwr du cyntaf chwaraeon Prydain, gan ennill "
    "y Bencampwriaeth yn 1956 ac 1958 a chyrraedd Wembley yn 1959 ac 1960; hyfforddodd Leeds 1963–68, gan gynnwys "
    "rownd derfynol y Cwpan ‘Watersplash’ 1968, ac enillodd y Bencampwriaeth gyda Leeds yn 1974/75; bu farw yn 1989; "
    "Cymro gwlatgar a ystyriai Frynmawr yn gartref; dadorchuddiwyd cofeb iddo ym Mrynmawr ar 21 Hydref 2023."),
   "https://www.brynmawrhistoricalsociety.org.uk/roy-francis")

_c("f10b-tate-nantlle", ("Tate", "Tate"), "J. M. W. Turner, Llyn Nantlle with Snowdon Beyond (catalogue entry)",
   ("Tate Research Publication, J. M. W. Turner: Sketchbooks, Drawings and Watercolours",
    "Tate Research Publication, J. M. W. Turner: Sketchbooks, Drawings and Watercolours"),
   ("Turner’s drawing is of a view that had been made famous by Richard Wilson (1713–1782), who painted two versions "
    "of the composition in the mid-1760s (Walker Art Gallery, Liverpool, and Nottingham Castle Museum and Art "
    "Gallery); another Turner study was taken from a viewpoint not far from this.",
    "Mae llun Turner o olygfa a wnaed yn enwog gan Richard Wilson (1713–1782), a beintiodd ddau fersiwn o’r cyfansoddiad "
    "yng nghanol y 1760au (Oriel Gelf Walker, Lerpwl, ac Amgueddfa ac Oriel Gelf Castell Nottingham); tynnwyd astudiaeth "
    "arall gan Turner o fan gwylio heb fod ymhell o hwn."),
   "https://www.tate.org.uk/art/research-publications/jmw-turner/joseph-mallord-william-turner-llyn-nantlle-with-snowdon-beyond-r1180062")

_c("f10b-tate-llyncau", ("Tate", "Tate"), "Richard Wilson, Llyn-y-Cau, Cader Idris ?exhibited 1774",
   ("Tate Research Publication, The Art of the Sublime (2013)", "Tate Research Publication, The Art of the Sublime (2013)"),
   ("The picture shows Llyn-y-Cau on Cader Idris; the discovery of such rugged, uncultivated scenery was stimulated by "
    "the taste for the sublime, before which it would have seemed raw and disorderly; Wilson was one of the first to "
    "adapt the conventions of landscape painting to such scenery and was a major influence on other artists, including "
    "Turner; he heightened the precipice of Craig-y-Cau to make a simpler, more balanced composition.",
    "Mae’r llun yn dangos Llyn y Cau ar Gadair Idris; ysgogwyd ‘darganfod’ golygfeydd garw, heb eu trin, fel hyn gan y "
    "chwaeth am yr aruchel, a chyn hynny byddent wedi ymddangos yn amrwd ac anhrefnus; Wilson oedd un o’r cyntaf i "
    "addasu confensiynau peintio tirlun i olygfeydd o’r fath, a bu’n ddylanwad mawr ar artistiaid eraill, Turner yn eu "
    "plith; cododd glogwyn Craig y Cau i greu cyfansoddiad symlach a mwy cytbwys."),
   "https://www.tate.org.uk/art/research-publications/the-sublime/richard-wilson-llyn-y-cau-cader-idris-r1105618")

_c("f10b-nmw-caernarfon", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Richard Wilson, Caernarvon Castle",
   ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   ("Children play before the ruins of Caernarfon Castle; at that time Caernarfon was a bustling port, but Wilson made "
    "the scene harmonious and idyllic; the picture glows with a soft Italianate light, and Wilson often painted his "
    "native landscape with a mind full of memories of Italy; the golden light recalls the Roman campagna; Wilson’s "
    "Welsh views are among his most important works, and it was once claimed that he was ‘partial to his native "
    "country’.",
    "Mae plant yn chwarae o flaen adfeilion Castell Caernarfon; porthladd prysur oedd Caernarfon bryd hynny, ond gwnaeth "
    "Wilson yr olygfa’n gytûn a delfrydol; mae’r llun yn tywynnu â golau Eidalaidd tyner, a pheintiai Wilson ei wlad ei "
    "hun yn aml â’i feddwl yn llawn atgofion o’r Eidal; mae’r golau euraid yn galw’r campagna Rhufeinig i gof; mae "
    "golygfeydd Cymreig Wilson ymhlith ei weithiau pwysicaf, a honnwyd unwaith ei fod yn ‘partial to his native "
    "country’."),
   "https://museum.wales/collections/online/object/e3686f2a-5dd8-3d27-87cb-734595ba8bea/")

_c("f10b-nmw-pembroke", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Richard Wilson, Pembroke Town and Castle",
   ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   ("Wilson exaggerates the sweep of the river and the reflections round Pembroke Castle; he did much to popularise "
    "images of Wales, portraying it as a rural idyll dotted with historic ruins; the picture was probably commissioned "
    "by William Vaughan of Corsygedol, a major north Wales landowner and the first president of the Society of "
    "Cymmrodorion.",
    "Mae Wilson yn gorliwio ysgubiad yr afon a’r adlewyrchiadau o gwmpas Castell Penfro; gwnaeth lawer i boblogeiddio "
    "darluniau o Gymru, gan ei dangos yn baradwys wledig a’i hadfeilion hanesyddol; comisiynwyd y llun, mae’n debyg, gan "
    "William Vaughan o Gorsygedol, tirfeddiannwr mawr yng ngogledd Cymru a llywydd cyntaf Cymdeithas y Cymmrodorion."),
   "https://museum.wales/collections/online/object/8f07c009-8857-3b28-90a1-c62ca1a0aec8/")

_c("f10b-nmw-dinasbran", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Richard Wilson, Dinas Bran Castle, near Llangollen II",
   ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   ("The painting includes a view of Dinas Brân near Llangollen; it is closely related to a view of the castle painted "
    "for Sir Watkin Williams-Wynn and exhibited at the Royal Academy in 1771; X-ray suggests it was begun as a view of "
    "Tivoli, abandoned, and completed after 1771 using a study of Dinas Brân.",
    "Mae’r llun yn cynnwys golygfa o Ddinas Brân ger Llangollen; mae’n perthyn yn agos i olygfa o’r castell a beintiwyd "
    "i Syr Watkin Williams-Wynn ac a arddangoswyd yn yr Academi Frenhinol yn 1771; mae pelydr-X yn awgrymu iddo gael ei "
    "ddechrau fel golygfa o Tivoli, ei adael, a’i gwblhau ar ôl 1771 gan ddefnyddio astudiaeth o Ddinas Brân."),
   "https://museum.wales/collections/online/object/d713c6cd-5f92-3a6a-b045-6a544e58c057/")

_c("f10b-mw-evcompany", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "The Ebbw Vale Steel, Iron & Coal Company",
   ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru"),
   ("Established in 1790 by a partnership led by Jeremiah Homfray of Penydarren; sold in 1796 to the Harfords, who "
    "built three more blast furnaces, puddling furnaces and rail mills and bought the Sirhowy furnaces in 1818; in "
    "1844 Abraham Darby IV formed the Ebbw Vale Company, which bought Victoria (1848), Abersychan (1852), Pentwyn "
    "(1858) and Pontypool (1872) and iron mines in Somerset, Gloucestershire and Spain; George Parry, the works "
    "chemist, experimented with steel in 1854–55; Bessemer paid the company £30,000 for its patents, Parry receiving "
    "£10,000; six Bessemer converters in 1866–68, one of the first two such installations in Britain, regular steel "
    "from 1868, when the company was reformed as the Ebbw Vale Steel, Iron & Coal Company Limited; the 750-ton hot metal receiver of 1905–06 was the largest in the world; in 1873 the largest coal "
    "producer in south Wales; sank Waunlwyd (1874–77) and Marine Colliery at Cwm (1889–91); output doubled to 2 million "
    "tons and the workforce rose to nearly 6,000; in 1936–38 the old works was cleared and an integrated iron, steel "
    "and tinplate plant built; Waunlwyd, Cwmcarn and Marine passed to the National Coal Board in 1947 and closed in "
    "1964, 1968 and 1988; the first electrolytic line outside the USA in 1947–48; Britain’s first LD converter in 1960; two more electrolytic tinning lines in 1961 and 1969 and galvanising lines in 1957 and 1969; the steel plant closed in 1978, and until closure in 2002 the works concentrated on tinplating and galvanising and was the largest tinplate producer in Britain; two modern blast furnaces built at Victoria in 1920–23 replaced the four old Ebbw Vale furnaces, and plants were installed for steel railway sleepers and weldless tubes and couplings; as the Marine Colliery grew so did the village of Cwm, where most of its miners lived, and Station Terrace was Cwm’s first major shopping centre, in 1913.",
    "Sefydlwyd yn 1790 gan bartneriaeth dan arweiniad Jeremiah Homfray o Benydarren; gwerthwyd yn 1796 i’r Harfordiaid, "
    "a gododd dair ffwrnais chwyth arall, ffwrneisi pwdlo a melinau rheiliau a phrynu ffwrneisi Sirhywi yn 1818; yn "
    "1844 ffurfiodd Abraham Darby IV Gwmni Glynebwy, a brynodd Victoria (1848), Abersychan (1852), Pentwyn (1858) a "
    "Phont-y-pŵl (1872) a mwyngloddiau haearn yng Ngwlad yr Haf, swydd Gaerloyw a Sbaen; arbrofodd George Parry, "
    "cemegydd y gwaith, â dur yn 1854–55; talodd Bessemer £30,000 i’r cwmni am ei batentau, a Parry’n cael £10,000; "
    "chwe thrawsnewidydd Bessemer yn 1866–68, un o’r ddau gyntaf ym Mhrydain, a dur yn gyson o 1868, pan ailffurfiwyd y cwmni fel yr Ebbw Vale Steel, Iron & Coal Company Limited; derbynnydd metel "
    "poeth 750 tunnell 1905–06 oedd y mwyaf yn y byd; yn 1873 y cynhyrchydd glo mwyaf yn ne Cymru; suddodd Waunlwyd "
    "(1874–77) a Glofa’r Marine yng Nghwm (1889–91); dyblodd y cynnyrch i 2 filiwn tunnell a chododd y gweithlu i bron "
    "6,000; yn 1936–38 cliriwyd yr hen waith a chodi gwaith haearn, dur a thunplat cyfun; aeth Waunlwyd, Cwm-carn a’r "
    "Marine i’r Bwrdd Glo Cenedlaethol yn 1947 a chau yn 1964, 1968 ac 1988; y llinell electrolytig gyntaf y tu allan "
    "i’r Unol Daleithiau yn 1947–48; trawsnewidydd LD cyntaf Prydain yn 1960; dwy linell dunio electrolytig arall yn 1961 ac 1969 a llinellau galfaneiddio yn 1957 ac 1969; caeodd y gwaith dur yn 1978, a hyd at gau yn 2002 canolbwyntiodd y gwaith ar dunplatio a galfaneiddio a dyna’r cynhyrchydd tunplat mwyaf ym Mhrydain; disodlodd dwy ffwrnais chwyth fodern a godwyd yn Victoria yn 1920–23 bedair hen ffwrnais Glynebwy, a gosodwyd offer i wneud trawstiau rheilffordd o ddur a thiwbiau a chyplyddion heb asiad; wrth i Lofa’r Marine dyfu tyfodd pentref Cwm, lle trigai’r rhan fwyaf o’i glowyr, a Station Terrace oedd canolfan siopa fawr gyntaf Cwm, yn 1913."),
   "https://museum.wales/articles/1132/The-Ebbw-Vale-Steel-Iron--Coal-Company/")

_c("f10b-pcw-robeson", ("People’s Collection Wales", "Casgliad y Werin Cymru"),
   "Paul Robeson at the National Eisteddfod, Ebbw Vale, 1958 (photograph by Geoff Charles)",
   ("People’s Collection Wales; Geoff Charles Collection, National Library of Wales",
    "Casgliad y Werin Cymru; Casgliad Geoff Charles, Llyfrgell Genedlaethol Cymru"),
   ("Paul Robeson and his wife Eslanda were invited as special guests to the National Eisteddfod held in Ebbw Vale in "
    "August 1958; he was presented with a Welsh hymn book and spoke of the importance of his Welsh links: ‘You have "
    "shaped my life – I have learned from you.’",
    "Gwahoddwyd Paul Robeson a’i wraig Eslanda yn westeion arbennig i’r Eisteddfod Genedlaethol yng Nglynebwy ym mis "
    "Awst 1958; cyflwynwyd llyfr emynau Cymraeg iddo, a soniodd am bwysigrwydd ei gysylltiadau â Chymru: ‘You have "
    "shaped my life – I have learned from you.’"),
   "https://peoplescollection.wales/items/24249")

_c("f10b-swansea-robeson", ("Swansea University", "Prifysgol Abertawe"), "Paul Robeson and Wales: You Have Shaped My Life",
   ("Swansea University Digital Collections", "Casgliadau Digidol Prifysgol Abertawe"),
   ("In July 1958 Paul and Eslanda Robeson recovered their passports; he made certain that one of his first "
    "appearances was at a reception at the National Eisteddfod, Ebbw Vale, in August 1958, where he was presented with "
    "a Welsh hymn book.",
    "Ym mis Gorffennaf 1958 cafodd Paul ac Eslanda Robeson eu pasbortau’n ôl; gofalodd ef fod un o’i ymddangosiadau "
    "cyntaf mewn derbyniad yn yr Eisteddfod Genedlaethol, Glynebwy, ym mis Awst 1958, lle cyflwynwyd llyfr emynau "
    "Cymraeg iddo."),
   "https://collections.swansea.ac.uk/s/paul-robeson-wales/page/shaped-my-life")

_c("f10b-hansard-foot", ("Hansard", "Hansard"), "Mr Michael Foot (historic Hansard)",
   ("UK Parliament, historic Hansard", "Senedd y Deyrnas Unedig, Hansard hanesyddol"),
   ("Constituencies: Plymouth Devonport 1945–55; Ebbw Vale 17 November 1960 – 9 June 1983; Blaenau Gwent 1983 – 9 April "
    "1992. Offices: Secretary of State for Employment 1974–76; Leader of the House of Commons 1976–79; Leader of the "
    "Opposition 1980–83.",
    "Etholaethau: Plymouth Devonport 1945–55; Glynebwy 17 Tachwedd 1960 – 9 Mehefin 1983; Blaenau Gwent 1983 – 9 Ebrill "
    "1992. Swyddi: Ysgrifennydd Gwladol Cyflogaeth 1974–76; Arweinydd Tŷ’r Cyffredin 1976–79; Arweinydd yr Wrthblaid "
    "1980–83."),
   "https://api.parliament.uk/historic-hansard/people/mr-michael-foot")

_c("f10b-nc-rhymney", ("Nation.Cymru", "Nation.Cymru"), "Making Tracks: Rhymney (Jon Gower)",
   ("Jon Gower, Nation.Cymru", "Jon Gower, Nation.Cymru"),
   ("In 1801 Thomas Williams, a local man, joined Bristol businessmen to open the first works, which became the Union "
    "Iron Works Company, followed two decades later by the Bute Ironworks, built to resemble the Egyptian ruins at "
    "Dendera and known as the Egyptian furnaces; from 1868 the works made rails exported all over the world, employing "
    "5,000 in the furnaces and the coal and iron mines; Butetown, less than a mile north-west of the town, part of a "
    "model village planned by the Marquess of Bute, built on the initiative of R. Johnson, works manager of the Union "
    "Iron Company, has three rows of houses, a pub and a church; the bells Idris Davies heard were those of St David’s; "
    "‘The Bells of Rhymney’ follows the pattern of ‘Oranges and Lemons’; Dylan Thomas read it on the BBC in January "
    "1946 in ‘Welsh Poets’; in 1957 Pete Seeger used verses from Gwalia Deserta in a recording with Sonny Terry; it was "
    "covered by the Byrds, Bob Dylan, Cher, Judy Collins, John Denver and the Alarm, who sang it with the BBC National "
    "Orchestra of Wales in 2014; Davies cited the General Strike and the Senghennydd disaster of 1913, in which 439 "
    "died, as influences; the Rhymney Silurian Male Choir was set up in 1951, once had 96 members, took its name from "
    "the Silures who used the caves at Llechryd near the source of the river, and won at the National Eisteddfod at "
    "Ebbw Vale in 1958 and again in 1988; in his diaries Idris Davies wrote ‘Any subject which has not man at its core is anathema to me’; in ‘The Curlews of Blaen Rhymni’ he recalled walking alone along the mountain way, listening ‘To curlew calling curlew in hollows far away’.",
    "Yn 1801 ymunodd Thomas Williams, gŵr lleol, â dynion busnes o Fryste i agor y gwaith cyntaf, a ddaeth yn Union "
    "Iron Works Company, a dilynwyd ef ddau ddegawd yn ddiweddarach gan Waith Haearn Bute, a godwyd i ymdebygu i "
    "adfeilion Eifftaidd Dendera ac a elwid y ffwrneisi Eifftaidd; o 1868 gwnâi’r gwaith reiliau a allforiwyd drwy’r "
    "byd, gan gyflogi 5,000 yn y ffwrneisi ac yn y pyllau glo a haearn; mae Butetown, llai na milltir i’r gogledd-orllewin "
    "o’r dref, rhan o bentref model a gynlluniwyd gan Ardalydd Bute ac a godwyd ar gais R. Johnson, rheolwr gwaith yr "
    "Union Iron Company, yn dair rhes o dai, tafarn ac eglwys; clychau Dewi Sant oedd y rhai a glywai Idris Davies; "
    "mae ‘The Bells of Rhymney’ yn dilyn patrwm ‘Oranges and Lemons’; darllenodd Dylan Thomas hi ar y BBC ym mis Ionawr "
    "1946 yn ‘Welsh Poets’; yn 1957 defnyddiodd Pete Seeger benillion o Gwalia Deserta mewn recordiad gyda Sonny Terry; "
    "fe’i canwyd gan y Byrds, Bob Dylan, Cher, Judy Collins, John Denver a’r Alarm, a’i canodd gyda Cherddorfa "
    "Genedlaethol Gymreig y BBC yn 2014; nododd Davies y Streic Gyffredinol a thrychineb Senghennydd 1913, pan fu farw "
    "439, ymhlith ei ddylanwadau; sefydlwyd Côr Meibion Silurian Rhymni yn 1951, bu ganddo 96 aelod ar un adeg, "
    "cymerodd ei enw oddi wrth y Silwriaid a ddefnyddiai ogofâu Llechryd ger tarddiad yr afon, ac enillodd yn yr "
    "Eisteddfod Genedlaethol yng Nglynebwy yn 1958 ac eto yn 1988; yn ei ddyddiaduron ysgrifennodd Idris Davies ‘Any subject which has not man at its core is anathema to me’; yn ‘The Curlews of Blaen Rhymni’ cofiodd gerdded ar ei ben ei hun ar hyd ffordd y mynydd yn gwrando ‘To curlew calling curlew in hollows far away’."),
   "https://nation.cymru/feature/making-tracks-rhymney/")

_c("f10b-nobel-bio", ("Nobel Prize", "Gwobr Nobel"), "Sir Martin J. Evans – Biographical",
   ("NobelPrize.org, Nobel Prize Outreach", "NobelPrize.org, Nobel Prize Outreach"),
   ("At University College London he saw two impediments: too little material for biochemical analysis and no "
    "foreseeable genetics; Robin Weiss suggested mouse teratocarcinomas, which Leroy Stevens had shown depended on "
    "‘pluripotent embryonic cells’, and Stevens sent him mice and tumours; at Cambridge Matt Kaufman provided the vital "
    "trick of using delayed blastocysts for isolating ES cells, ‘a very productive collaboration of the best sort’; "
    "his work on cystic fibrosis and breast cancer moved from mouse models to potential therapy; he helped show that "
    "Green Fluorescent Protein and RNAi could be made to work in mammalian cells; with Brigid Hogan he proposed an "
    "institute, the start of the Wellcome/CRC Institute; in 1999 he moved to head the large new School of Biosciences "
    "at Cardiff, pleased ‘to help lead and develop a newly re-energised Welsh University into the 21st century’, which "
    "was hard but extremely rewarding; a Lasker Prize, knighthood and the Nobel Prize; ‘I’m still at heart that small "
    "thoughtful enquiring boy.’ Nearing the salary bar at UCL, he applied for a post in the Genetics department at "
    "Cambridge, and at interview told the whole department that he aimed to use mouse teratocarcinoma stem cells as a "
    "vector to mouse genetics; he did not think they believed it would become possible; months later he was offered "
    "the job and took it.",
    "Yng Ngholeg y Brifysgol Llundain gwelodd ddau rwystr: rhy ychydig o ddeunydd i’w ddadansoddi’n fiocemegol a dim "
    "geneteg yn y golwg; awgrymodd Robin Weiss deratocarsinomâu llygod, y dangosodd Leroy Stevens eu bod yn dibynnu ar "
    "‘pluripotent embryonic cells’, ac anfonodd Stevens lygod a thiwmorau ato; yng Nghaergrawnt rhoes Matt Kaufman y tric "
    "hanfodol o ddefnyddio blastocystau oediog i ynysu bôn-gelloedd embryonig, ‘a very productive collaboration of the "
    "best sort’; symudodd ei waith ar ffibrosis systig a chanser y fron o fodelau llygod tuag at driniaeth bosibl; "
    "helpodd ddangos y gellid gwneud i Green Fluorescent Protein ac RNAi weithio mewn celloedd mamaliaid; gyda Brigid "
    "Hogan cynigiodd sefydliad, dechrau Sefydliad Wellcome/CRC; yn 1999 symudodd i arwain Ysgol Biowyddorau newydd fawr "
    "Caerdydd, yn falch ‘to help lead and develop a newly re-energised Welsh University into the 21st century’, gwaith "
    "caled ond gwerth chweil dros ben; Gwobr Lasker, urdd marchog a Gwobr Nobel; ‘I’m still at heart that small "
    "thoughtful enquiring boy.’ Wrth nesáu at y bar cyflog yng Ngholeg y Brifysgol, ymgeisiodd am swydd yn adran "
    "Geneteg Caergrawnt, ac yn y cyfweliad dywedodd wrth yr adran gyfan mai ei nod oedd defnyddio bôn-gelloedd "
    "teratocarsinoma’r llygoden yn gyfrwng i eneteg y llygoden; ni chredai eu bod yn credu y byddai’n bosibl; fisoedd "
    "wedyn cynigiwyd y swydd iddo a derbyniodd hi."),
   "https://www.nobelprize.org/prizes/medicine/2007/evans/biographical/")

_c("f10b-nobel-press", ("Nobel Prize", "Gwobr Nobel"), "The Nobel Prize in Physiology or Medicine 2007 – Press release",
   ("Nobel Assembly at Karolinska Institutet, NobelPrize.org", "Cynulliad Nobel yn Sefydliad Karolinska, NobelPrize.org"),
   ("Evans had worked with mouse embryonal carcinoma cells, which could give rise to almost any cell type, and had the "
    "vision to use them to carry genetic material into the mouse germ line, but they carried abnormal chromosomes; he "
    "found that chromosomally normal cultures could be established from early mouse embryos, now called embryonic stem "
    "cells; embryos of one strain were injected with ES cells of another, carried to term, and the mosaic offspring "
    "mated, ES-derived genes being found in the pups and inherited by Mendel’s laws; he then modified ES cells with "
    "retroviruses and showed the transfer into the germ line; by 1986 Capecchi and Smithies had shown gene targeting "
    "by homologous recombination in cultured cells and Evans had supplied the vehicle; more than ten thousand mouse "
    "genes, about half of those in the mammalian genome, have been knocked out, and more than five hundred mouse models "
    "of human disorders made, including cardiovascular disease, diabetes and cancer.",
    "Bu Evans yn gweithio â chelloedd carsinoma embryonaidd llygod, a allai roi bod i bron unrhyw fath o gell, a chafodd "
    "y weledigaeth o’u defnyddio i gludo deunydd genetig i linach etifeddol y llygoden, ond roedd ganddynt gromosomau "
    "annormal; darganfu y gellid tyfu meithriniadau â chromosomau normal yn syth o embryonau llygod cynnar, a elwir "
    "bellach yn fôn-gelloedd embryonig; chwistrellwyd embryonau un straen â bôn-gelloedd straen arall, a’u cario i’w "
    "tymor, a phan barwyd yr epil cymysg cafwyd genynnau o’r bôn-gelloedd yn eu rhai bach, i’w hetifeddu yn ôl deddfau "
    "Mendel; wedyn newidiodd fôn-gelloedd â retrofirysau a dangos eu trosglwyddo i’r llinach etifeddol; erbyn 1986 roedd "
    "Capecchi a Smithies wedi dangos targedu genynnau mewn celloedd meithrin ac Evans wedi rhoi’r cyfrwng; mae dros ddeng "
    "mil o enynnau llygod, tua hanner y rhai yn y genom mamalaidd, wedi’u diffodd, a dros bum cant o fodelau llygod o "
    "anhwylderau dynol wedi’u gwneud, gan gynnwys clefyd y galon, diabetes a chanser."),
   "https://www.nobelprize.org/prizes/medicine/2007/press-release/")

_c("f10b-nmw-dylan", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Augustus John, Dylan Thomas (1914–1953)",
   ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   ("The artist met Dylan Thomas at the Fitzroy Tavern, probably in 1935, and introduced him to Caitlin Macnamara, "
    "whom he married in 1937; one of a pair of portraits of the young poet by John, both probably of late 1937 or early "
    "1938, when Thomas and his wife were staying at her mother’s house in Hampshire not far from Fryern Court; John "
    "recalled: ‘I got him to sit for me twice, the second portrait being the more successful: provided with a bottle "
    "of beer he sat very patiently.’",
    "Cyfarfu’r artist â Dylan Thomas yn y Fitzroy Tavern, yn 1935 mae’n debyg, a’i gyflwyno i Caitlin Macnamara, a "
    "briododd yn 1937; un o bâr o bortreadau o’r bardd ifanc gan John, y ddau’n debyg o ddiwedd 1937 neu ddechrau 1938, "
    "pan oedd Thomas a’i wraig yn aros yn nhŷ ei mam yn Hampshire heb fod ymhell o Fryern Court; cofiai John: ‘I got him "
    "to sit for me twice, the second portrait being the more successful: provided with a bottle of beer he sat very "
    "patiently.’"),
   "https://museum.wales/collections/online/object/123fed57-cdea-3673-9ad7-c5241bb3d6eb/")

_c("f10b-artfund-dylan", ("Art Fund", "Art Fund"), "Augustus John, Dylan Thomas", ("Art Fund", "Art Fund"),
   ("The two Welshmen met in the mid-1930s at the Fitzroy Tavern; Thomas sat for John shortly after his marriage, "
    "during visits to Caitlin’s mother, who lived close to the painter’s home in Hampshire; this portrait shows the "
    "youthful Thomas in close-up with his curly hair and a thick-necked jumper and is in the National Portrait Gallery; "
    "John’s second portrait, held by the National Museum Wales, shows the poet wearing a blue scarf; it is not known "
    "which was painted first.",
    "Cyfarfu’r ddau Gymro yng nghanol y 1930au yn y Fitzroy Tavern; eisteddodd Thomas i John yn fuan wedi ei briodas, "
    "wrth ymweld â mam Caitlin, a oedd yn byw yn agos at gartref yr arlunydd yn Hampshire; mae’r portread hwn yn "
    "dangos Thomas ifanc yn agos, â’i wallt cyrliog a siwmper drwchus, ac mae yn yr Oriel Portreadau Genedlaethol; mae "
    "ail bortread John, yn Amgueddfa Cymru, yn dangos y bardd mewn sgarff las; ni wyddys pa un a beintiwyd gyntaf."),
   "https://www.artfund.org/our-purpose/art-funded-by-you/dylan-thomas")

_c("f10b-rca-history", ("Royal Cambrian Academy", "Yr Academi Frenhinol Gymreig"), "History of the RCA",
   ("Royal Cambrian Academy of Art, Conwy", "Yr Academi Frenhinol Gymreig, Conwy"),
   ("Artists drawn by the north Wales landscape came together in 1881, called themselves the Cambrian Academy of Art "
    "and held their first exhibition in Llandudno; in 1885 Lord Mostyn offered them the lease of his neglected "
    "Elizabethan mansion Plas Mawr in Conwy, which they restored; in 1934 Augustus John became the first Welsh "
    "president of the Academy; the roll of presidents gives Augustus Edwin John 1934–1937.",
    "Daeth artistiaid a ddenwyd gan dirlun gogledd Cymru at ei gilydd yn 1881, gan alw eu hunain yn Cambrian Academy of "
    "Art a chynnal eu harddangosfa gyntaf yn Llandudno; yn 1885 cynigiodd yr Arglwydd Mostyn brydles ei blasty "
    "Elisabethaidd esgeulus, Plas Mawr yng Nghonwy, iddynt, a’i adfer a wnaethant; yn 1934 daeth Augustus John yn "
    "llywydd Cymreig cyntaf yr Academi; mae rhestr y llywyddion yn rhoi Augustus Edwin John 1934–1937."),
   "https://rcaconwy.org/about-the-rca/history-of-the-rca")

_c("f10b-hansard-sixbells", ("Hansard", "Hansard"), "Arrael Colliery, Abertillery (Explosion), HC Deb 29 June 1960",
   ("UK Parliament, historic Hansard", "Senedd y Deyrnas Unedig, Hansard hanesyddol"),
   ("Ness Edwards asked the question on behalf of the Member for Abertillery, the Rev. Ll. Williams, who was "
    "ministering to the bereaved; the Minister of Power, Richard Wood, said 45 men lost their lives and two were "
    "slightly injured, the Queen had sent her heartfelt sympathy, and rescue men in breathing apparatus, hampered by "
    "two big falls, had examined almost the whole area; a public inquiry would be held; Ness Edwards: ‘This was the pit "
    "in which I was brought up in the industry. Among the dead are many of my workmates and among the bereaved are "
    "many of my neighbours’; he praised the courage of the rescue teams and recalled that thirty-three years before, "
    "at Cwm, 53 men died; Mr J. Griffiths asked that the inquiry look into the special dangers of working towards old "
    "workings abandoned long ago, and the Minister promised to draw them to the Chief Inspector’s attention.",
    "Gofynnodd Ness Edwards y cwestiwn ar ran yr Aelod dros Abertyleri, y Parch. Ll. Williams, a oedd yn gweinidogaethu "
    "i’r galarus; dywedodd y Gweinidog Pŵer, Richard Wood, i 45 o ddynion golli eu bywydau a dau gael mân anafiadau, "
    "fod y Frenhines wedi anfon ei chydymdeimlad dwys, a bod achubwyr mewn offer anadlu, wedi’u rhwystro gan ddau gwymp "
    "mawr, wedi archwilio bron yr holl ardal; cynhelid ymchwiliad cyhoeddus; Ness Edwards: ‘This was the pit in which I "
    "was brought up in the industry. Among the dead are many of my workmates and among the bereaved are many of my "
    "neighbours’; canmolodd ddewrder y timau achub a chofio i 53 o ddynion farw yng Nghwm dair blynedd ar ddeg ar hugain "
    "ynghynt; gofynnodd Mr J. Griffiths i’r ymchwiliad edrych ar beryglon arbennig gweithio tuag at hen weithfeydd a "
    "adawyd ers talwm, ac addawodd y Gweinidog eu dwyn i sylw’r Prif Arolygydd."),
   "https://api.parliament.uk/historic-hansard/commons/1960/jun/29/arrael-colliery-abertillery-explosion")

_c("f10b-nmrs-sixbells", ("Northern Mine Research Society", "Northern Mine Research Society"),
   "Six Bells Colliery Explosion, 1960",
   ("Northern Mine Research Society, from the report of T. A. Rogers, H.M. Chief Inspector of Mines (1960)",
    "Northern Mine Research Society, o adroddiad T. A. Rogers, Prif Arolygydd Mwyngloddiau (1960)"),
   ("Six Bells Colliery, formerly the Arrael Griffin Nos. 4 and 5, in the No. 6 Area of the NCB’s South Western "
    "Division, some twelve miles north of Newport; three shafts; 1,213 men below ground and 239 at the surface; 1,800 "
    "tons of saleable coal a day; always a safety lamp mine; at about 10.45 a.m. on 28 June men near the haulage "
    "engine heard a noise and the air filled with dust; the deputy S. Holland and the engineer W. Coleman went to "
    "investigate, and the manager, Holland and others went below with a canary; rescue brigades from Porth Central "
    "Rescue Station and Six Bells went down soon after 1 p.m. under the Superintendent of Crumlin Rescue Station, later "
    "supported by two other teams; the air was stagnant and there were no survivors; the inquiry sat in the Civic "
    "Centre, Newport, for eight days from 19 September 1960 under T. A. Rogers; firedamp from a roof fall near the O.10 "
    "intake roadhead was probably ignited by a piece of quartzitic rock falling about six feet onto a steel girder; "
    "the explosion was mainly of coal dust raised on the conveyor roads, and flame swept about 3,000 yards of roadway; "
    "recommendations included further precautions on conveyor roads near the face, effective ventilation of rippings "
    "and cavities and meticulous care in shot-firing.",
    "Glofa Six Bells, gynt Arael Griffin Rhifau 4 a 5, yn Ardal Rhif 6 Adran De-orllewin y Bwrdd Glo, tua deuddeg "
    "milltir i’r gogledd o Gasnewydd; tair siafft; 1,213 o ddynion dan ddaear a 239 ar yr wyneb; 1,800 tunnell o lo "
    "gwerthadwy y dydd; pwll lampau diogel erioed; tua 10.45 y bore ar 28 Mehefin clywodd dynion ger yr injan halio sŵn "
    "a llanwodd yr aer â llwch; aeth y dirprwy S. Holland a’r peiriannydd W. Coleman i ymchwilio, ac aeth y rheolwr, "
    "Holland ac eraill i lawr gyda chaneri; aeth brigadau achub o Orsaf Achub Ganolog y Porth ac o Six Bells i lawr yn "
    "fuan wedi 1 y prynhawn dan Arolygydd Gorsaf Achub Crymlyn, a dau dîm arall yn eu cynorthwyo wedyn; roedd yr aer "
    "yn llonydd ac nid oedd neb yn fyw; eisteddodd yr ymchwiliad yng Nghanolfan Ddinesig Casnewydd am wyth diwrnod o "
    "19 Medi 1960 dan T. A. Rogers; mae’n debyg i nwy taro o gwymp to ger pen ffordd O.10 gael ei danio gan ddarn o graig "
    "gwartsitig yn syrthio tua chwe throedfedd ar drawst dur; llwch glo a godwyd ar ffyrdd y cludfeltiau oedd y ffrwydrad "
    "yn bennaf, ac ysgubodd y fflam tua 3,000 llath o ffyrdd; roedd yr argymhellion yn cynnwys mwy o ragofalon ar ffyrdd "
    "cludfelt ger y wyneb, awyru effeithiol ar y rhwygiadau a’r ceudodau a gofal manwl wrth danio ergydion."),
   "https://nmrs.org.uk/mines-map/accidents-disasters/monmouthshire/six-bells-colliery-explosion-newport-1960/")


# ================================================================ pages
ADD["place:llancarfan"] = dict(
    en=[
        "## Llancarfan in 1849",
        "Long after the canons of Cadog had gone, Llancarfan lived on as a quiet farming parish. Samuel Lewis counted "
        "699 people here in 1849, or 728 with the farms of Llanoethin, where an old chapel had once stood. The Carfan "
        "brook ran through the parish, and its 4,500 acres were nearly all arable and pasture, with 200 acres of oak, "
        "ash and elm. Limestone was quarried and burned for the fields, and a fair was held on the Wednesday before "
        "Easter.[[cite:f10b-lewis-llancarfan]]",
        "Lewis found the village in a retired dell at the heart of the parish, and he noticed the curious hollow stones "
        "of its stream, which some believed had first given the place its old Latin name, Carbani Vallis. Nearby were "
        "the earthworks called the Castle Ditches and a spring, Llancarfan Well, whose water was said to heal diseases "
        "of the skin.[[cite:f10b-lewis-llancarfan]]",
        "## The Old Church and Its Writer",
        "The church of St Cadog, ancient and spacious, was said to have been rebuilt in the twelfth century by Walter "
        "Map, chaplain to Henry I. Its richly carved altarpiece and what was left of its old wooden screen still showed "
        "something of its former grandeur, and in the north chancel was a great window eleven feet by twelve. By 1849 "
        "the Baptists, the Wesleyans, the Calvinistic Methodists and the Independents all had places of worship in the "
        "parish as well.[[cite:f10b-lewis-llancarfan]]",
        "Lewis remembered the parish’s most famous writer too. Caradog of Llancarfan, he wrote, was a native of the "
        "parish, a historian of Wales from the days of Cadwaladr down to his own time and a contemporary of Geoffrey of "
        "Monmouth, and his Latin work was later put into English by Humphrey Llwyd.[[cite:f10b-lewis-llancarfan]] So "
        "the school that Cadog founded went on giving Wales its historians, and the church that keeps his name keeps "
        "also the paintings that bring visitors to it today.",
    ],
    cy=[
        "## Llancarfan yn 1849",
        "Ymhell wedi i ganoniaid Cadog fynd, parhaodd Llancarfan yn blwyf amaethyddol tawel. Cyfrifodd Samuel Lewis "
        "699 o bobl yma yn 1849, neu 728 gyda ffermydd Llanoethin, lle safai hen gapel unwaith. Rhedai nant Carfan drwy’r "
        "plwyf, ac roedd ei 4,500 erw bron i gyd yn dir âr a phorfa, gyda 200 erw o dderw, onnen a llwyfen. Codid "
        "calchfaen a’i losgi i’r caeau, a chynhelid ffair ar y dydd Mercher cyn y Pasg.[[cite:f10b-lewis-llancarfan]]",
        "Cafodd Lewis y pentref mewn pant diarffordd yng nghanol y plwyf, a sylwodd ar gerrig cafnog rhyfedd ei nant, y "
        "credai rhai mai hwy a roddodd i’r lle ei hen enw Lladin, Carbani Vallis. Gerllaw roedd y gwrthgloddiau a elwid "
        "y Castle Ditches, a ffynnon, Ffynnon Llancarfan, y dywedid bod ei dŵr yn gwella clefydau’r "
        "croen.[[cite:f10b-lewis-llancarfan]]",
        "## Yr hen eglwys a’i hawdur",
        "Dywedid i eglwys Sant Cadog, adeilad hynafol ac eang, gael ei hailadeiladu yn y ddeuddegfed ganrif gan Walter "
        "Map, caplan Harri I. Dangosai ei hallorlun cerfiedig cyfoethog a’r hyn a oedd ar ôl o’i hen sgrîn bren rywfaint "
        "o’i hen ogoniant, ac yn y gangell ogleddol roedd ffenestr fawr un droedfedd ar ddeg wrth ddeuddeg. Erbyn 1849 "
        "roedd gan y Bedyddwyr, y Wesleaid, y Methodistiaid Calfinaidd a’r Annibynwyr hefyd addoldai yn y "
        "plwyf.[[cite:f10b-lewis-llancarfan]]",
        "Cofiodd Lewis hefyd am awdur enwocaf y plwyf. Brodor o’r plwyf, meddai, oedd Caradog o Lancarfan, hanesydd "
        "Cymru o ddyddiau Cadwaladr hyd ei amser ei hun ac un o gyfoeswyr Sieffre o Fynwy, a throwyd ei waith Lladin i’r "
        "Saesneg yn ddiweddarach gan Humphrey Llwyd.[[cite:f10b-lewis-llancarfan]] Felly aeth yr ysgol a sefydlodd "
        "Cadog yn ei blaen i roi i Gymru ei haneswyr, ac mae’r eglwys sy’n cadw ei enw yn cadw hefyd y lluniau sy’n "
        "denu ymwelwyr ati heddiw.",
    ],
)

ADD["person:dona"] = dict(
    en=[
        "## The Battle of Chester",
        "Dona’s royal blood carried a proud and painful memory, for his father died defending his people. The Annales "
        "Cambriae record under the year 613 ‘Gueith Cairlegion, et ibi cecidit Selim filius Cinan’, the battle of "
        "Chester, where Selyf son of Cynan fell, and the Irish annals of Tigernach call him ‘Solon mac Conain rex "
        "Bretanorum’, king of the Britons. As heir of the old line of the kings of Powys he was the natural defender of "
        "the valley of the Dee, and he probably led the Welsh forces that day. A triad remembers him as one of the "
        "Three Battle-Leaders of the Island of Britain, and the name of his bard, Arofan, has come down "
        "too.[[cite:b3a-wcd-selyf]]",
        "The battle was probably fought on the Dee near Bangor Is-coed. The monks of that great house, after a fast of "
        "three days, climbed a hill above the field to pray for victory for their countrymen.[[cite:b3a-lbs-tysilio]] "
        "Samuel Lewis, following the old accounts, wrote that some 1,150 of the 1,200 monks who had come to pray were "
        "killed, and that the monastery never recovered: its surviving brothers were scattered through Wales, some to "
        "the north and others, it may be, to the south and to Brittany.[[cite:f10b-lewis-bangoriscoed]]",
        "The Lives of the British Saints quote the historian J. R. Green on what the battle meant: by it the Britons of "
        "what is now Wales were parted from the Britons of Cumbria and Strathclyde.[[cite:b3a-lbs-tysilio]] Dona grew "
        "up, then, in the years when Wales was becoming a land of its own, and like others of his family he gave his "
        "life to the Church.",
        "## Tysilio, the Saint of Meifod",
        "The family already had a great saint to follow. Dona’s great-uncle Tysilio, son of Brochwel Ysgythrog, "
        "resolved young on the religious life. His father meant him for arms, so one day, out hunting, he slipped away "
        "to Meifod and threw himself at the feet of the abbot Gwyddfarch. When his father’s men came to bring him home, "
        "the abbot showed them Tysilio already shaven and dressed as a monk, and they would not break the sanctuary; in "
        "the end his father let him follow his calling.[[cite:p3-lbs-tysilio]]",
        "Meifod became a centre of early Christianity in mid Wales, close to the royal seat of Brochwel’s family, and "
        "its first foundation was probably a clas, a community of clergy.[[cite:g11-cadw-meifod]] In Brittany Tysilio "
        "is honoured as Suliau. On the Rance he built a chapel and cabins for his monks, tilled the soil and hedged his "
        "fields with withies against the cattle, and he died in his monastery on 1 October, perhaps about AD "
        "650.[[cite:p3-lbs-tysilio]] It was his houses there that some of Dona’s kin may later have crossed the sea to "
        "care for.[[cite:sp-dona-lbs]]",
        "## Bangor Deiniol",
        "Before he came to Môn, Dona was, by the Iolo manuscripts, a saint of Bangor Deiniol.[[cite:sp-dona-lbs]] Lewis "
        "writes that Deiniol built a college there about AD 525 to teach the young and keep the clergy of north Wales, "
        "and that about AD 550 Maelgwn Gwynedd endowed it with lands and privileges and made it the seat of a bishop. "
        "By another account he gives, the few monks who escaped from Bangor Is-coed after the battle of Chester came to "
        "Bangor in Arfon and joined the brothers there, bringing with them the name of their old "
        "house.[[cite:f10b-lewis-bangor]] If that is right, Dona, son of the king who fell at Chester, found a home "
        "among the very community whose brothers had prayed for his father.",
        "## The Parish of Llanddona",
        "From Bangor, across the Menai, Dona came to the shore where his parish still bears his name. In 1849 Llanddona "
        "had 506 people, on a headland in the east of Môn that divides the bay of Beaumaris from the Irish Sea. Samuel "
        "Lewis found farmhouses scattered all over the parish, which gave it an air of cheerfulness, and an old house, "
        "Cremlyn Mynach, whose window showed that it had been a gentleman’s home in the sixteenth century. A good "
        "herring fishery was carried on in its season at Red Wharf Bay.[[cite:f10b-lewis-llanddona]]",
        "The church stood on the shore of the bay, in a quiet nook below high hills. Small as it was, it had a nave, a "
        "chancel, transepts and a chapel on the south side belonging to the Bulkeley family, the plan of a much greater "
        "church. In 1846 Dr Owen, the rural dean, had it thoroughly repaired, and in the north wall of the nave Lewis "
        "noticed a stone carved with a zigzag or chevron pattern, the last relic of an older church replaced in the "
        "fifteenth century.[[cite:f10b-lewis-llanddona]] Cadair Dona in the rock above and the hill of Bryn Dona keep "
        "the memory of the prince of Powys who chose a cell by the sea.[[cite:sp-dona-lbs]]",
    ],
    cy=[
        "## Brwydr Caer",
        "Cariai gwaed brenhinol Dona gof balch a phoenus, oherwydd bu farw ei dad yn amddiffyn ei bobl. Mae Annales "
        "Cambriae yn cofnodi dan y flwyddyn 613 ‘Gueith Cairlegion, et ibi cecidit Selim filius Cinan’, brwydr Caer, lle "
        "syrthiodd Selyf fab Cynan, ac mae annalau Gwyddelig Tigernach yn ei alw’n ‘Solon mac Conain rex Bretanorum’, "
        "brenin y Brytaniaid. Fel etifedd hen linach brenhinoedd Powys ef oedd amddiffynnydd naturiol dyffryn Dyfrdwy, ac "
        "mae’n debyg mai ef a arweiniodd luoedd Cymru’r diwrnod hwnnw. Mae triawd yn ei gofio’n un o Dri Arweinydd "
        "Brwydr Ynys Prydain, ac mae enw ei fardd, Arofan, wedi goroesi hefyd.[[cite:b3a-wcd-selyf]]",
        "Mae’n debyg i’r frwydr gael ei hymladd ar lan Dyfrdwy ger Bangor Is-coed. Wedi ympryd o dridiau dringodd "
        "mynaich y tŷ mawr hwnnw fryn uwchlaw’r maes i weddïo am fuddugoliaeth i’w cydwladwyr.[[cite:b3a-lbs-tysilio]] "
        "Ysgrifennodd Samuel Lewis, gan ddilyn yr hen hanesion, i tua 1,150 o’r 1,200 o fynaich a ddaethai i weddïo gael "
        "eu lladd, ac na ddaeth y fynachlog byth dros hynny: gwasgarwyd ei brodyr a oroesodd drwy Gymru, rhai i’r gogledd "
        "ac eraill, efallai, i’r de ac i Lydaw.[[cite:f10b-lewis-bangoriscoed]]",
        "Mae Lives of the British Saints yn dyfynnu’r hanesydd J. R. Green ar ystyr y frwydr: drwyddi gwahanwyd "
        "Brytaniaid yr hyn sydd bellach yn Gymru oddi wrth Frytaniaid Cumbria ac Ystrad Clud.[[cite:b3a-lbs-tysilio]] "
        "Felly fe dyfodd Dona yn y blynyddoedd pan oedd Cymru’n dod yn wlad ar ei phen ei hun, ac fel eraill o’i deulu "
        "rhoddodd ei fywyd i’r Eglwys.",
        "## Tysilio, sant Meifod",
        "Roedd gan y teulu eisoes sant mawr i’w ddilyn. Penderfynodd hen ewythr Dona, Tysilio fab Brochwel Ysgythrog, yn "
        "ifanc ar y bywyd crefyddol. Bwriadai ei dad ef i’r arfau, felly un diwrnod, allan yn hela, sleifiodd i Feifod a "
        "thaflu ei hun wrth draed yr abad Gwyddfarch. Pan ddaeth gwŷr ei dad i’w gyrchu adref, dangosodd yr abad iddynt "
        "Dysilio eisoes wedi’i eillio ac yng ngwisg mynach, ac ni thorrent y nawdd; yn y diwedd gadawodd ei dad iddo "
        "ddilyn ei alwad.[[cite:p3-lbs-tysilio]]",
        "Daeth Meifod yn ganolfan Cristnogaeth gynnar yng nghanolbarth Cymru, yn agos at lys brenhinol teulu Brochwel, "
        "ac mae’n debyg mai clas, cymuned o glerigwyr, oedd ei sefydliad cyntaf.[[cite:g11-cadw-meifod]] Yn Llydaw "
        "anrhydeddir Tysilio fel Suliau. Ar lan y Rance cododd gapel a chabanau i’w fynaich, trin y tir a gwrychu ei "
        "gaeau â gwiail rhag y gwartheg, a bu farw yn ei fynachlog ar 1 Hydref, tua 650 OC efallai.[[cite:p3-lbs-tysilio]] "
        "Ei dai ef yno, efallai, y croesodd rhai o dylwyth Dona y môr yn ddiweddarach i ofalu amdanynt.[[cite:sp-dona-lbs]]",
        "## Bangor Deiniol",
        "Cyn dod i Fôn, roedd Dona, yn ôl llawysgrifau Iolo, yn un o saint Bangor Deiniol.[[cite:sp-dona-lbs]] Dywed "
        "Lewis i Ddeiniol godi coleg yno tua 525 OC i ddysgu’r ifanc a chynnal clerigwyr gogledd Cymru, ac i Faelgwn "
        "Gwynedd tua 550 OC ei waddoli â thiroedd a breintiau a’i wneud yn sedd esgob. Yn ôl hanes arall a rydd, daeth yr "
        "ychydig fynaich a ddihangodd o Fangor Is-coed wedi brwydr Caer i Fangor yn Arfon ac ymuno â’r brodyr yno, gan "
        "ddod ag enw eu hen dŷ gyda hwy.[[cite:f10b-lewis-bangor]] Os felly, cafodd Dona, mab y brenin a syrthiodd yng "
        "Nghaer, gartref ymhlith yr union gymuned y bu ei brodyr yn gweddïo dros ei dad.",
        "## Plwyf Llanddona",
        "O Fangor, dros y Fenai, daeth Dona i’r lan lle mae ei blwyf yn dwyn ei enw o hyd. Yn 1849 roedd gan Landdona 506 "
        "o bobl, ar benrhyn yn nwyrain Môn sy’n gwahanu bae Biwmares oddi wrth Fôr Iwerddon. Cafodd Samuel Lewis ffermdai "
        "ar wasgar drwy’r plwyf i gyd, a roddai olwg siriol iddo, a hen dŷ, Cremlyn Mynach, y dangosai ei ffenestr iddo "
        "fod yn gartref bonheddwr yn yr unfed ganrif ar bymtheg. Ceid pysgota penwaig da yn ei dymor ym Mae Traeth "
        "Coch.[[cite:f10b-lewis-llanddona]]",
        "Safai’r eglwys ar lan y bae, mewn cilfach dawel dan fryniau uchel. Er mor fach oedd hi, roedd ganddi gorff, "
        "cangell, croesfeydd a chapel ar yr ochr ddeheuol yn perthyn i deulu Bulkeley, cynllun eglwys lawer mwy. Yn 1846 "
        "trefnodd Dr Owen, y deon gwlad, ei hatgyweirio’n llwyr, ac yn wal ogleddol y corff sylwodd Lewis ar garreg â "
        "phatrwm igam-ogam arni, crair olaf eglwys hŷn a ddisodlwyd yn y bymthegfed ganrif.[[cite:f10b-lewis-llanddona]] "
        "Mae Cadair Dona yn y graig uwchben a bryn Bryn Dona yn cadw cof am dywysog Powys a ddewisodd gell ar lan y "
        "môr.[[cite:sp-dona-lbs]]",
    ],
)

ADD["town:town-llanrwst"] = dict(
    en=[
        "## Saint Grwst",
        "The town’s story begins with its saint. Grwst, or Gwrwst, was the son of Gwaith Hengaer, of the line of Coel "
        "Hen through Urien Rheged, and his mother was Euronwy, daughter of Clydno Eiddyn. Besides his church he has a "
        "waterfall in the parish, Rhaeadr Rwst, and there was once a wooden image of him in the rood loft. His name, "
        "Sanctus Grwst, appears beside those of Deiniol and Trillo among the witnesses to the grant of Maelgwn Gwynedd to "
        "Saint Kentigern.[[cite:f10b-lbs-grwst]]",
        "His feast, Gŵyl Rwst, falls on 1 December in many Welsh calendars, among them those printed in the Welsh "
        "Prayer Book and New Testament of 1567 and in the Bibles of 1588 and 1620, the very books of Salesbury and "
        "Morgan. A fair was held at Llanrwst on the eve of his feast, and in the Taxatio of 1291 the place is written "
        "Lanwrvst.[[cite:f10b-lbs-grwst]] Samuel Lewis records that the church by the river was said to stand on ground "
        "given by Rhun son of Nefydd Hardd, and that the building he knew, of the early fifteenth century, had 743 "
        "sittings.[[cite:f10b-lewis-llanrwst]]",
        "## The Battle of Llanrwst",
        "The crossing of the Conwy made Llanrwst a place where the fate of Gwynedd could be decided. In AD 952 Iago and "
        "Idwal, also called Ieuaf, the sons of Idwal Foel, had led their men as far south as Dyfed. Two years later the "
        "sons of Hywel Dda struck back with a march into the Conwy valley, but their advance was checked not far from "
        "Llanrwst, and the defeat they suffered there emboldened the men of Gwynedd to follow them all the way into "
        "Ceredigion.[[cite:f10b-lloyd-llanrwst]]",
        "Lewis tells of a stubborn fight in which many men of rank fell on both sides, and of the victors carrying the "
        "war south in return for the harm done to their own land.[[cite:f10b-lewis-llanrwst]] After these reverses, J. "
        "E. Lloyd writes, the men of the south let the house of Idwal alone for a time.[[cite:f10b-lloyd-llanrwst]] "
        "Gwynedd was kept for its own princes, the line that would one day give Wales Llywelyn the Great, whose coffin "
        "now lies in the town.",
        "## The Gwydir Chapel",
        "That coffin rests in the Gwydir Chapel, built by Sir Richard Wynn on the south side of the church as the "
        "burial place of his family. Lewis describes its rich carved work and a carved and fretted roof said to have "
        "come from the abbey church of Maenan. On its east wall a slab of white marble traces the founder’s pedigree "
        "back to Owain Gwynedd, and there are engraved brasses with portraits of the family and a monument to Sir John "
        "Wynn, the learned antiquary of the History of the Gwydir Family.[[cite:f10b-lewis-llanrwst]]",
        "Llywelyn had been buried in the abbey he founded at Aberconwy; his coffin went with the monks to Maenan, and at "
        "the Dissolution it was brought to the church of Llanrwst. Beside it lies the armed effigy of Hywel Coetmor, "
        "grandson of Dafydd, brother of Llywelyn ap Gruffudd, who owned the Gwydir estate before it passed to the "
        "Wynns.[[cite:f10b-lewis-llanrwst]]",
        "## The Market of the Vale",
        "Around church and chapel the town grew into the market of the whole vale. The Conwy carried boats of sixty "
        "tons up to Trefriw, bringing coal, lime, timber and groceries and taking back slate and ore, and on the river "
        "men fished for salmon and smelts from coracles. The Saturday market drew people from as far as twenty miles "
        "away, and corn was sold there not by sample but in small amounts that every buyer could afford. At the "
        "September and October fairs great numbers of cattle were sold to the English drovers.[[cite:f10b-lewis-llanrwst]]",
        "The old town hall, built in 1661 by Maurice Wynn of Caer Melwr, had a clock and a cupola for the market bell, "
        "crowned by a gilt eagle. When the church of St Mary was consecrated in 1842 for those who did not understand "
        "Cymraeg, Lewis noted that the services in the mother church of St Grwst were held entirely in "
        "Cymraeg.[[cite:f10b-lewis-llanrwst]] It was fitting in the town where Salesbury lived, close to the valley "
        "that gave Wales its Bible.",
    ],
    cy=[
        "## Sant Grwst",
        "Gyda’i sant y mae hanes y dref yn dechrau. Mab Gwaith Hengaer oedd Grwst, neu Gwrwst, o linach Coel Hen drwy "
        "Urien Rheged, a’i fam oedd Euronwy, merch Clydno Eiddyn. Yn ogystal â’i eglwys mae ganddo raeadr yn y plwyf, "
        "Rhaeadr Rwst, a bu unwaith ddelw bren ohono yn y groglofft. Mae ei enw, Sanctus Grwst, i’w weld gydag enwau "
        "Deiniol a Thrillo ymhlith tystion rhodd Maelgwn Gwynedd i Sant Cyndeyrn.[[cite:f10b-lbs-grwst]]",
        "Mae ei ŵyl, Gŵyl Rwst, ar 1 Rhagfyr mewn llawer o galendrau Cymreig, yn eu plith y rhai a argraffwyd yn y Llyfr "
        "Gweddi a’r Testament Newydd Cymraeg 1567 ac ym Meiblau 1588 ac 1620, union lyfrau Salesbury a Morgan. Cynhelid "
        "ffair yn Llanrwst ar noswyl ei ŵyl, ac yn Nhaxatio 1291 ysgrifennir y lle Lanwrvst.[[cite:f10b-lbs-grwst]] "
        "Cofnoda Samuel Lewis y dywedid bod yr eglwys ger yr afon ar dir a roddwyd gan Run fab Nefydd Hardd, a bod gan yr "
        "adeilad a adwaenai ef, o ddechrau’r bymthegfed ganrif, 743 o seddau.[[cite:f10b-lewis-llanrwst]]",
        "## Brwydr Llanrwst",
        "Roedd y groesfan dros y Conwy yn gwneud Llanrwst yn lle y gellid penderfynu tynged Gwynedd. Yn 952 OC roedd Iago "
        "ac Idwal, a elwid hefyd Ieuaf, meibion Idwal Foel, wedi arwain eu gwŷr cyn belled i’r de â Dyfed. Ddwy flynedd "
        "wedyn tarodd meibion Hywel Dda yn ôl drwy ymdeithio i ddyffryn Conwy, ond ataliwyd hwy heb fod ymhell o Lanrwst, "
        "a rhoes y gurfa a gawsant yno hyder i wŷr Gwynedd eu dilyn yr holl ffordd i Geredigion.[[cite:f10b-lloyd-llanrwst]]",
        "Mae Lewis yn sôn am frwydr ystyfnig lle syrthiodd llawer o wŷr o dras ar y ddwy ochr, ac am y buddugwyr yn dwyn "
        "y rhyfel i’r de yn dâl am y niwed a wnaed i’w tir eu hunain.[[cite:f10b-lewis-llanrwst]] Wedi’r colledion hyn, "
        "medd J. E. Lloyd, gadawodd gwŷr y de dŷ Idwal yn llonydd am dro.[[cite:f10b-lloyd-llanrwst]] Cadwyd Gwynedd i’w "
        "thywysogion ei hun, y llinach a roddai i Gymru un diwrnod Lywelyn Fawr, y mae ei arch bellach yn y dref.",
        "## Capel Gwydir",
        "Yng Nghapel Gwydir y mae’r arch honno, a godwyd gan Syr Richard Wynn ar ochr ddeheuol yr eglwys yn gladdfa i’w "
        "deulu. Disgrifia Lewis ei waith cerfiedig cyfoethog a tho cerfiedig y dywedid iddo ddod o eglwys abaty Maenan. "
        "Ar ei wal ddwyreiniol mae llechen o farmor gwyn yn olrhain ach y sylfaenydd yn ôl at Owain Gwynedd, ac mae yno "
        "bres engrafiedig â phortreadau’r teulu a chofeb i Syr John Wynn, hynafiaethydd dysgedig History of the Gwydir "
        "Family.[[cite:f10b-lewis-llanrwst]]",
        "Claddwyd Llywelyn yn yr abaty a sefydlodd yn Aberconwy; aeth ei arch gyda’r mynaich i Faenan, ac adeg y Diddymu "
        "daethpwyd â hi i eglwys Llanrwst. Wrth ei hymyl gorwedd delw arfog Hywel Coetmor, ŵyr Dafydd, brawd Llywelyn ap "
        "Gruffudd, a oedd yn berchen ar stad Gwydir cyn iddi fynd i’r Wynniaid.[[cite:f10b-lewis-llanrwst]]",
        "## Marchnad y dyffryn",
        "O gwmpas yr eglwys a’r capel tyfodd y dref yn farchnad i’r dyffryn i gyd. Cariai’r Conwy longau trigain tunnell "
        "hyd Drefriw, gan ddod â glo, calch, coed a nwyddau a chludo llechi a mwyn yn ôl, ac ar yr afon pysgotai dynion am "
        "eogiaid a brwyniaid o gyryglau. Denai marchnad y Sadwrn bobl o gyn belled ag ugain milltir, a gwerthid ŷd yno nid "
        "wrth sampl ond yn feintiau bach y gallai pob prynwr eu fforddio. Yn ffeiriau Medi a Hydref gwerthid llawer iawn "
        "o wartheg i borthmyn o Loegr.[[cite:f10b-lewis-llanrwst]]",
        "Roedd gan yr hen neuadd dref, a godwyd yn 1661 gan Maurice Wynn o Gaer Melwr, gloc a chwpola i gloch y farchnad, "
        "a choron o eryr euraid. Pan gysegrwyd eglwys y Santes Fair yn 1842 i’r rhai nad oeddent yn deall Cymraeg, "
        "nododd Lewis fod y gwasanaethau ym mam eglwys Sant Grwst yn gyfan gwbl yn Gymraeg.[[cite:f10b-lewis-llanrwst]] "
        "Roedd hynny’n gweddu i’r dref lle bu Salesbury’n byw, yn ymyl y dyffryn a roddodd i Gymru ei Beibl.",
    ],
)

ADD["town:town-brynmawr"] = dict(
    en=[
        "## The Big Hill in 1849",
        "Long before the Quakers came, Brynmawr had grown fast on its bare hill. In 1849 Samuel Lewis described the "
        "parish of Llanelly in Brecknockshire, whose chief hills were the Gilwern, the Disgwylfa, the Dinas and "
        "Brynmawr, ‘on which last is a great number of houses’. Several thousand people lived at Brynmawr, in the upper "
        "part of the parish, and most of them depended on Mr Bailey’s great ironworks at Nant-y-glo, just over the "
        "border in Monmouthshire.[[cite:f10b-lewis-llanelly]]",
        "The people built their own places of worship: of the fifteen or so meeting-houses in the parish, six were at "
        "Brynmawr. The dissenters had built a school there too, kept going wholly by the parents of the children, and "
        "Lewis thought a free school was badly needed, for the town had as yet no school or church of the Established "
        "Church.[[cite:f10b-lewis-llanelly]] It was a town that had always had to help itself, and in the hard years "
        "after 1928 it did so again.",
        "## The Rubber Factory",
        "After the Second World War Brynmawr was given a new kind of work. The factory was the idea of Lord Forrester, a "
        "director of the Brimsdown Rubber Company, who wanted to bring work on a large scale to the hard-pressed "
        "Valleys. It was designed for Brynmawr Rubber Ltd by the Architects’ Co-operative Partnership with the "
        "engineers Ove Arup and Partners, and built between 1946 and 1953 at a cost of £800,000, to turn raw rubber into "
        "floor tiles, shoe soles and goods for industry.[[cite:f10b-cadw-boiler]]",
        "Its great roof was the wonder of it: nine thin domed shells of concrete, each 25.9 metres long and 18.9 metres "
        "wide and less than 90 millimetres thick, set in groups of three and lit by round roof lights. It was planned on "
        "equal terms, with managers and workers sharing the same entrances and canteens, and Frank Lloyd Wright "
        "travelled to the Valleys to see it.[[cite:f10b-c20-rubber]] Dunlop Semtex took it over in 1956 and made "
        "flooring there for hospitals and public buildings until 1982.[[cite:f10b-cadw-boiler]] In 1986 it became the "
        "very first building put up after the war to be listed in Britain, at Grade II*. The main factory was taken "
        "down in 2001, but its boiler and pump houses still stand.[[cite:f10b-c20-rubber]]",
        "The boiler house, built in 1946–48, shows the daring of the whole: a high parabolic vault with diamond-lattice glazing, and a concrete railway viaduct on slender piers carried up to its loading doors. Cadw lists it as part of a renowned and pioneering industrial complex, the first work of the Architects’ Co-partnership with Sir Ove Arup, one of Britain’s leading structural engineers.[[cite:f10b-cadw-boiler]]",
        "## Roy Francis",
        "One of the boys who grew up in the Brynmawr of the Quakers became a great man of sport. Roy Francis was born in "
        "Cardiff in 1919 and came to Brynmawr to live with his parents, Rebecca and Albert Francis. He won prizes at "
        "swimming galas in the town’s baths, and in September 1936 the Merthyr Express wrote of the promising wing "
        "playing for Brynmawr’s young rugby team.[[cite:f10b-bhs-francis]]",
        "It was a long road from the hill above the Clydach to the great grounds of the north, but he took it. By the end of 1936 he had gone north to rugby league. He played for Barrow and Warrington, and as a wartime "
        "guest for Dewsbury, and he won five caps for Wales and one for Great Britain, the first black player chosen for "
        "any British international team. In 1949 he joined Hull, and as their coach he became the first black coach in "
        "British sport, winning the Championship in 1956 and 1958 and taking Hull to Wembley in 1959 and 1960. With "
        "Leeds he won the famous ‘Watersplash’ Cup Final of 1968, and the Championship again in "
        "1975.[[cite:f10b-bhs-francis]]",
        "He died in 1989, a proud Welshman who always thought of Brynmawr as home, and on 21 October 2023 a memorial to "
        "him was unveiled in the town.[[cite:f10b-bhs-francis]] The town that built its own swimming pool had given him "
        "his start.",
    ],
    cy=[
        "## Y bryn mawr yn 1849",
        "Ymhell cyn i’r Crynwyr ddod, roedd Brynmawr wedi tyfu’n gyflym ar ei fryn moel. Yn 1849 disgrifiodd Samuel Lewis "
        "blwyf Llanelli yn sir Frycheiniog, a’i brif fryniau oedd y Gilwern, y Disgwylfa, y Dinas a Brynmawr, ‘ac ar yr "
        "olaf mae nifer mawr o dai’. Roedd rhai miloedd o bobl yn byw ym Mrynmawr, yn rhan uchaf y plwyf, a’r rhan fwyaf "
        "ohonynt yn dibynnu ar waith haearn mawr Mr Bailey yn Nant-y-glo, dros y ffin yn sir Fynwy.[[cite:f10b-lewis-llanelly]]",
        "Cododd y bobl eu haddoldai eu hunain: o’r tua phymtheg tŷ cwrdd yn y plwyf, roedd chwech ym Mrynmawr. Roedd yr "
        "anghydffurfwyr wedi codi ysgol yno hefyd, a gynhelid yn llwyr gan rieni’r plant, a chredai Lewis fod angen mawr "
        "am ysgol rad, gan nad oedd gan y dref eto ysgol nac eglwys yn perthyn i’r Eglwys Sefydledig.[[cite:f10b-lewis-llanelly]] "
        "Tref oedd hi a fu erioed yn gorfod ei helpu ei hun, ac yn y blynyddoedd caled wedi 1928 gwnaeth hynny eto.",
        "## Y ffatri rwber",
        "Wedi’r Ail Ryfel Byd cafodd Brynmawr fath newydd o waith. Syniad yr Arglwydd Forrester, cyfarwyddwr cwmni rwber "
        "Brimsdown, oedd y ffatri, gan iddo fod eisiau dod â gwaith ar raddfa fawr i’r Cymoedd a oedd mewn cyni. Fe’i "
        "cynlluniwyd i Brynmawr Rubber Ltd gan yr Architects’ Co-operative Partnership gyda’r peirianwyr Ove Arup and "
        "Partners, a’i chodi rhwng 1946 a 1953 am £800,000, i droi rwber crai yn deils llawr, gwadnau esgidiau a nwyddau "
        "i ddiwydiant.[[cite:f10b-cadw-boiler]]",
        "Ei tho mawr oedd y rhyfeddod: naw cragen gromennog denau o goncrit, pob un yn 25.9 metr o hyd, 18.9 metr o led a "
        "llai na 90 milimetr o drwch, yn grwpiau o dri ac wedi’u goleuo gan ffenestri to crwn. Fe’i cynlluniwyd ar "
        "delerau cyfartal, gyda rheolwyr a gweithwyr yn rhannu’r un mynedfeydd a ffreuturau, a theithiodd Frank Lloyd "
        "Wright i’r Cymoedd i’w gweld.[[cite:f10b-c20-rubber]] Cymerodd Dunlop Semtex hi yn 1956 a gwneud lloriau yno i "
        "ysbytai ac adeiladau cyhoeddus hyd 1982.[[cite:f10b-cadw-boiler]] Yn 1986 hi oedd yr adeilad cyntaf oll a godwyd "
        "wedi’r rhyfel i’w restru ym Mhrydain, ar Radd II*. Tynnwyd y brif ffatri i lawr yn 2001, ond mae ei thai boeler "
        "a phwmp yn sefyll o hyd.[[cite:f10b-c20-rubber]]",
        "Mae’r tŷ boeler, a godwyd yn 1946–48, yn dangos beiddgarwch y cyfan: cromen barabolig uchel gyda gwydr dellt diemwnt, a thraphont reilffordd goncrit ar bileri main yn codi at ei ddrysau llwytho. Mae Cadw yn ei restru fel rhan o gyfadail diwydiannol enwog ac arloesol, gwaith cyntaf yr Architects’ Co-partnership gyda Syr Ove Arup, un o brif beirianwyr adeiladu Prydain.[[cite:f10b-cadw-boiler]]",
        "## Roy Francis",
        "Daeth un o’r bechgyn a dyfodd ym Mrynmawr y Crynwyr yn ŵr mawr ym myd chwaraeon. Ganed Roy Francis yng "
        "Nghaerdydd yn 1919 a daeth i Frynmawr i fyw gyda’i rieni, Rebecca ac Albert Francis. Enillodd wobrau mewn galâu "
        "nofio ym maddonau’r dref, ac ym mis Medi 1936 ysgrifennodd y Merthyr Express am yr asgellwr addawol a chwaraeai "
        "i dîm rygbi ifanc Brynmawr.[[cite:f10b-bhs-francis]]",
        "Ffordd hir oedd hi o’r bryn uwchlaw’r Clydach i feysydd mawr y gogledd, ond fe’i cerddodd. Erbyn diwedd 1936 roedd wedi mynd i’r gogledd i chwarae rygbi’r gynghrair. Chwaraeodd i Barrow a Warrington, ac "
        "fel gwestai adeg y rhyfel i Dewsbury, ac enillodd bum cap i Gymru ac un i Brydain Fawr, y chwaraewr du cyntaf a "
        "ddewiswyd i unrhyw dîm rhyngwladol Prydeinig. Yn 1949 ymunodd â Hull, ac fel eu hyfforddwr daeth yn hyfforddwr "
        "du cyntaf chwaraeon Prydain, gan ennill y Bencampwriaeth yn 1956 ac 1958 a mynd â Hull i Wembley yn 1959 ac 1960. "
        "Gyda Leeds enillodd rownd derfynol enwog y Cwpan ‘Watersplash’ yn 1968, a’r Bencampwriaeth eto yn "
        "1975.[[cite:f10b-bhs-francis]]",
        "Bu farw yn 1989, yn Gymro balch a ystyriai Frynmawr yn gartref bob amser, ac ar 21 Hydref 2023 dadorchuddiwyd "
        "cofeb iddo yn y dref.[[cite:f10b-bhs-francis]] Y dref a gododd ei phwll nofio ei hun a roddodd iddo ei gychwyn.",
    ],
)

ADD["town:town-llangernyw"] = dict(
    en=[
        "## The Shoemaker’s Son",
        "Henry Jones’s road from Llangernyw to Glasgow was long and hard. Apprenticed to his father at twelve, he "
        "worked his way to an education, trained as a teacher at the Normal College in Bangor and for two years kept an "
        "elementary school at Brynaman. Then he set out for the Calvinistic Methodist ministry, won a Dr Williams "
        "scholarship, and in 1875 entered Glasgow University, where Edward Caird shaped his thought and his career. "
        "After graduating in 1878 he won the Clark fellowship, which gave him four years at Oxford and in "
        "Germany.[[cite:f10b-dwb-hjones]]",
        "## Teacher of Philosophy",
        "In 1882 he married Annie Walker of Kilbirnie in Scotland, and in the same year he came back to Wales to teach. He was appointed lecturer in philosophy at Aberystwyth, in 1884 he "
        "became professor at Bangor, in 1891 at St Andrews, and in 1894 at Glasgow as Caird’s successor. He was an "
        "outstanding teacher. For him philosophy was a way of life, a faith to be taught and accepted, and the Bible and "
        "the great poets fed his thought and his style. His books included Browning as a Philosophical and Religious "
        "Teacher (1891) and A Faith that Enquires (1922), from the Gifford Lectures he gave at Glasgow in 1920 and "
        "1921.[[cite:f10b-dwb-hjones]]",
        "## For the Schools of Wales",
        "He always kept faith with the country that had made him. Deeply concerned with the life of the people, he founded the "
        "Glasgow Civic Society, and education in Wales owes much to his tireless work: he was a leader of the movement "
        "that won the Intermediate Education Act of 1889, and once the University of Wales was set up he devised the "
        "plan of a ‘penny rate’ raised by the county councils for higher education. He was made a Fellow of the British "
        "Academy in 1904 and knighted in 1912, and in 1922 he became a Companion of Honour and received the medal of the "
        "Cymmrodorion. He died at Tighnabruaich in Argyll on 4 February 1922.[[cite:f10b-dwb-hjones]]",
        "What was left of the fund raised for his birthplace was used to found a yearly prize in moral and political "
        "philosophy at Aberystwyth, Bangor, Coleg Harlech, St Andrews and Glasgow, so that the shoemaker’s son of "
        "Llangernyw went on helping students long after his death.[[cite:f10b-dwb-hjones]]",
        "## John Gibson and Hafodunos",
        "The great sculptor whose work adorns Hafodunos was another Welshman who rose from little. John Gibson was the "
        "son of William and Jane Gibson of Gyffin, near Conwy, and was christened at Conwy on 19 June 1790. His family "
        "moved to Liverpool when he was nine, and at fourteen he was apprenticed to cabinet-makers and wood-carvers, "
        "until the work of a marble yard drew him to stone. There the historian William Roscoe became his first patron, "
        "and Roscoe’s granddaughter, Mrs Henry Sandbach of Hafodunos, remained his close friend and, in his later years, "
        "probably his only link with Wales.[[cite:f10b-dwb-gibson]]",
        "In October 1817 he reached Rome, where he studied under Canova and Thorwaldsen, and there he spent most of the "
        "rest of his life. He worked for patrons such as the Duke of Devonshire and Sir Watkin Williams Wynn, became a "
        "Royal Academician in 1835, and coloured some of his statues in the manner of the Greeks, most famously the "
        "Tinted Venus. He died in Rome on 27 January 1866 and left the contents of his studio to the Royal "
        "Academy.[[cite:f10b-dwb-gibson]]",
        "He came back to Britain only a few times: in 1844 for his statue of Huskisson at Liverpool, and in 1850 and 1851 to model the statue of the queen. Between 1816 and 1864 he showed thirty-three works at the Royal Academy, and the National Library of Wales keeps three volumes of his letters and about a hundred of his original sketches.[[cite:f10b-dwb-gibson]] The reliefs at Hafodunos are the mark of that friendship, in a parish whose "
        "old yew had already seen thousands of years go by.",
    ],
    cy=[
        "## Mab y crydd",
        "Hir a chaled fu ffordd Henry Jones o Langernyw i Glasgow. Wedi’i brentisio i’w dad yn ddeuddeg oed, gweithiodd ei "
        "ffordd at addysg, hyfforddodd yn athro yn y Coleg Normal ym Mangor a bu am ddwy flynedd yn cadw ysgol elfennol "
        "ym Mrynaman. Yna anelodd at weinidogaeth y Methodistiaid Calfinaidd, enillodd ysgoloriaeth Dr Williams, ac yn "
        "1875 aeth i Brifysgol Glasgow, lle lluniodd Edward Caird ei feddwl a’i yrfa. Wedi graddio yn 1878 enillodd "
        "gymrodoriaeth Clark, a roes iddo bedair blynedd yn Rhydychen ac yn yr Almaen.[[cite:f10b-dwb-hjones]]",
        "## Athro athroniaeth",
        "Yn 1882 priododd Annie Walker o Kilbirnie yn yr Alban, a’r un flwyddyn daeth yn ôl i Gymru i ddysgu. Fe’i penodwyd yn ddarlithydd athroniaeth yn Aberystwyth, yn 1884 daeth yn "
        "athro ym Mangor, yn 1891 yn St Andrews, ac yn 1894 yn Glasgow yn olynydd i Caird. Roedd yn athro eithriadol. "
        "Iddo ef roedd athroniaeth yn ffordd o fyw, yn ffydd i’w dysgu a’i derbyn, a phorthwyd ei feddwl a’i arddull gan "
        "y Beibl a’r beirdd mawr. Ymhlith ei lyfrau roedd Browning as a Philosophical and Religious Teacher (1891) ac A "
        "Faith that Enquires (1922), o’r Darlithoedd Gifford a draddododd yn Glasgow yn 1920 ac 1921.[[cite:f10b-dwb-hjones]]",
        "## Dros ysgolion Cymru",
        "Cadwodd y ffydd bob amser â’r wlad a’i magodd. Â gofal dwfn am fywyd y bobl, sefydlodd Gymdeithas Ddinesig Glasgow, ac "
        "mae addysg yng Nghymru’n ddyledus iawn i’w lafur diflino: roedd yn un o arweinwyr y mudiad a enillodd Ddeddf "
        "Addysg Ganolraddol 1889, ac wedi sefydlu Prifysgol Cymru lluniodd y cynllun ‘treth geiniog’ gan y cynghorau sir "
        "at addysg uwch. Fe’i gwnaed yn Gymrawd o’r Academi Brydeinig yn 1904 a’i urddo’n farchog yn 1912, ac yn 1922 "
        "daeth yn Gydymaith Anrhydedd a derbyn medal y Cymmrodorion. Bu farw yn Tighnabruaich yn Argyll ar 4 Chwefror "
        "1922.[[cite:f10b-dwb-hjones]]",
        "Defnyddiwyd gweddill y gronfa a godwyd i’w fan geni i sefydlu gwobr flynyddol mewn athroniaeth foesol a "
        "gwleidyddol yn Aberystwyth, Bangor, Coleg Harlech, St Andrews a Glasgow, fel bod mab y crydd o Langernyw yn dal i "
        "helpu myfyrwyr ymhell wedi ei farw.[[cite:f10b-dwb-hjones]]",
        "## John Gibson a Hafodunos",
        "Cymro arall a gododd o ddim oedd y cerflunydd mawr y mae ei waith yn harddu Hafodunos. Mab William a Jane Gibson o "
        "Gyffin, ger Conwy, oedd John Gibson, a bedyddiwyd ef yng Nghonwy ar 19 Mehefin 1790. Symudodd ei deulu i Lerpwl "
        "pan oedd yn naw oed, ac yn bedair ar ddeg prentisiwyd ef i wneuthurwyr cypyrddau a cherfwyr coed, nes i waith "
        "iard farmor ei ddenu at y garreg. Yno daeth yr hanesydd William Roscoe yn noddwr cyntaf iddo, a bu wyres Roscoe, "
        "Mrs Henry Sandbach o Hafodunos, yn gyfaill agos iddo ac, yn ei flynyddoedd olaf, yn ôl pob tebyg ei unig "
        "gysylltiad â Chymru.[[cite:f10b-dwb-gibson]]",
        "Ym mis Hydref 1817 cyrhaeddodd Rufain, lle bu’n astudio dan Canova a Thorwaldsen, ac yno y treuliodd y rhan "
        "fwyaf o weddill ei oes. Gweithiodd i noddwyr fel Dug Devonshire a Syr Watkin Williams Wynn, daeth yn aelod o’r "
        "Academi Frenhinol yn 1835, a lliwiodd rai o’i gerfluniau yn null y Groegiaid, yn enwocaf y Tinted Venus. Bu farw "
        "yn Rhufain ar 27 Ionawr 1866 a gadael cynnwys ei stiwdio i’r Academi Frenhinol.[[cite:f10b-dwb-gibson]]",
        "Dim ond ychydig o weithiau y daeth yn ôl i Brydain: yn 1844 ar gyfer ei gerflun o Huskisson yn Lerpwl, ac yn 1850 ac 1851 i fodelu cerflun y frenhines. Rhwng 1816 ac 1864 dangosodd dri gwaith ar ddeg ar hugain yn yr Academi Frenhinol, ac mae Llyfrgell Genedlaethol Cymru yn cadw tair cyfrol o’i lythyrau a thua chant o’i frasluniau gwreiddiol.[[cite:f10b-dwb-gibson]] Mae’r "
        "cerfweddau yn Hafodunos yn nod y cyfeillgarwch hwnnw, mewn plwyf yr oedd ei hen ywen eisoes wedi gweld miloedd o "
        "flynyddoedd yn mynd heibio.",
    ],
)

ADD["person:richard-wilson"] = dict(
    en=[
        "## A Family of Arwystli",
        "Wilson’s roots ran deep in the uplands of Montgomeryshire. His grandfather Hugh Wilson was rector of Trefeglwys and of Llangurig, the son of Richard and Joanna Wilson of Bwlch-y-llyn in Trefeglwys. His father, John, was ordained in 1703 and was rector of Penegoes from 1711 until he died on 31 August 1728, when he was carried home to be buried at Trefeglwys. John and Alice Wilson had five sons and a daughter, and Richard was the third son.[[cite:f10b-dwb-wilson]]",
        "Even in his London years as a portrait painter he was drawn to the view: he painted a View of Dover, engraved in 1747, and a View of Westminster Bridge, signed and dated 1746, which is now in Philadelphia. From 1760 to 1768 he showed his landscapes at the Society of Artists, and today his work hangs in most of the chief public collections of Europe and America.[[cite:f10b-dwb-wilson]] But it was the country of his fathers that gave him his greatest subjects.",
        "## Snowdon from Llyn Nantlle",
        "Among the Welsh scenes that made his name, few became better known than his view of Snowdon from the lakes of "
        "Nantlle. Wilson painted two versions of it in the middle of the 1760s, one now in the Walker Art Gallery in "
        "Liverpool and the other in Nottingham Castle Museum and Art Gallery. He made the view so famous that the young "
        "Turner, a generation later, went to Nantlle and drew it from very nearly the same spot.[[cite:f10b-tate-nantlle]]",
        "## Llyn-y-Cau, Cader Idris",
        "He climbed higher still for Llyn-y-Cau, the lake in the hollow of Cader Idris, a picture probably shown in 1774 "
        "and now in Tate Britain. Before the taste for the sublime, such wild and untilled mountain country had seemed "
        "only raw and disorderly. Wilson was one of the first to bring the ways of landscape painting to scenery like "
        "this, and in it he was a great influence on later artists, Turner among them. He shaped the scene to his "
        "purpose, raising the cliff of Craig-y-Cau behind the lake to give the picture a simpler and more balanced "
        "form.[[cite:f10b-tate-llyncau]]",
        "## The Castles of Wales",
        "The old castles of his country drew him as much as its mountains. In his Caernarvon Castle, now in the National "
        "Museum, children play before the ruins in a soft Italian glow. Caernarfon was then a busy port, but Wilson made "
        "it calm and idyllic, painting Wales with a mind full of memories of Italy, and the golden light recalls the "
        "countryside around Rome. His Welsh views are counted among his most important works, and it was once said that "
        "he was ‘partial to his native country’.[[cite:f10b-nmw-caernarfon]]",
        "In Pembroke Town and Castle he widened the sweep of the river and the reflections around the castle. That "
        "picture was probably commissioned by William Vaughan of Corsygedol, a great landowner of north Wales and the "
        "first president of the Society of Cymmrodorion, and in paintings like it Wilson did much to make the scenes of "
        "Wales known and loved.[[cite:f10b-nmw-pembroke]] For Sir Watkin Williams Wynn he painted Dinas Brân above "
        "Llangollen, a view shown at the Royal Academy in 1771. In another Dinas Brân in the National Museum, X-rays "
        "show that he began the canvas as a view of Tivoli and finished it after 1771 from his study of the Welsh "
        "castle.[[cite:f10b-nmw-dinasbran]]",
        "## Thomas Jones of Pencerrig",
        "Wilson’s eye for Wales passed to a Welsh pupil. Thomas Jones, born in Radnorshire in 1742 and brought up at "
        "Pencerrig near Builth, left Oxford in 1761 to give himself to painting. In March 1763 he became Richard "
        "Wilson’s pupil, agreeing to pay him fifty guineas for two years’ teaching. He won prizes from the Society of "
        "Arts for landscape in 1767 and 1768, and later, as his master had done, he lived and worked in Rome and "
        "Naples, painting many commissions there.[[cite:f10b-dwb-tjones]]",
        "Jones came home to Pencerrig, served as high sheriff of Radnorshire in 1791 and died there in 1803, and many of "
        "his paintings are still kept by his family.[[cite:f10b-dwb-tjones]] Through him, and through all who came after "
        "to paint Snowdon and Cader Idris, the boy from the rectory at Penegoes taught the world to look at Wales.",
    ],
    cy=[
        "## Teulu o Arwystli",
        "Roedd gwreiddiau Wilson yn ddwfn yn ucheldir sir Drefaldwyn. Roedd ei daid Hugh Wilson yn rheithor Trefeglwys a Llangurig, yn fab i Richard a Joanna Wilson o Fwlch-y-llyn yn Nhrefeglwys. Ordeiniwyd ei dad, John, yn 1703 a bu ef yn rheithor Penegoes o 1711 hyd ei farw ar 31 Awst 1728, pan gludwyd ef adref i’w gladdu yn Nhrefeglwys. Bu i John ac Alice Wilson bum mab a merch, a Richard oedd y trydydd mab.[[cite:f10b-dwb-wilson]]",
        "Hyd yn oed yn ei flynyddoedd yn Llundain fel peintiwr portreadau fe’i denid gan yr olygfa: peintiodd View of Dover, a engrafwyd yn 1747, a View of Westminster Bridge, wedi’i lofnodi a’i ddyddio 1746, sydd bellach yn Philadelphia. O 1760 hyd 1768 dangosodd ei dirluniau gyda’r Society of Artists, a heddiw mae ei waith ym mhrif gasgliadau cyhoeddus Ewrop ac America.[[cite:f10b-dwb-wilson]] Ond gwlad ei dadau a roddodd iddo ei bynciau mwyaf.",
        "## Yr Wyddfa o Lyn Nantlle",
        "Ymhlith y golygfeydd Cymreig a wnaeth ei enw, ychydig a ddaeth yn fwy adnabyddus na’i olwg ar yr Wyddfa o lynnoedd "
        "Nantlle. Peintiodd Wilson ddau fersiwn ohoni yng nghanol y 1760au, un bellach yn Oriel Gelf Walker yn Lerpwl a’r "
        "llall yn Amgueddfa ac Oriel Gelf Castell Nottingham. Gwnaeth yr olygfa mor enwog nes i Turner ifanc, genhedlaeth "
        "yn ddiweddarach, fynd i Nantlle a’i darlunio o’r un man bron yn union.[[cite:f10b-tate-nantlle]]",
        "## Llyn y Cau, Cadair Idris",
        "Dringodd yn uwch eto i Lyn y Cau, y llyn ym mhant Cadair Idris, llun a ddangoswyd yn 1774 mae’n debyg ac sydd "
        "bellach yn Tate Britain. Cyn y chwaeth am yr aruchel, roedd gwlad fynyddig wyllt, heb ei thrin, fel hon wedi "
        "ymddangos yn ddim ond amrwd ac anhrefnus. Wilson oedd un o’r cyntaf i ddwyn dulliau peintio tirlun at olygfeydd "
        "fel hyn, ac ynddynt bu’n ddylanwad mawr ar artistiaid diweddarach, Turner yn eu plith. Lluniodd yr olygfa at ei "
        "bwrpas, gan godi clogwyn Craig y Cau y tu ôl i’r llyn i roi ffurf symlach a mwy cytbwys i’r "
        "llun.[[cite:f10b-tate-llyncau]]",
        "## Cestyll Cymru",
        "Denai hen gestyll ei wlad ef gymaint â’i mynyddoedd. Yn ei Caernarvon Castle, sydd bellach yn yr Amgueddfa "
        "Genedlaethol, mae plant yn chwarae o flaen yr adfeilion mewn golau Eidalaidd tyner. Porthladd prysur oedd "
        "Caernarfon bryd hynny, ond gwnaeth Wilson hi’n dawel a delfrydol, gan beintio Cymru â’i feddwl yn llawn atgofion "
        "o’r Eidal, ac mae’r golau euraid yn galw cefn gwlad Rhufain i gof. Cyfrifir ei olygfeydd Cymreig ymhlith ei "
        "weithiau pwysicaf, a dywedwyd unwaith ei fod yn ‘partial to his native country’.[[cite:f10b-nmw-caernarfon]]",
        "Yn Pembroke Town and Castle lledodd ysgubiad yr afon a’r adlewyrchiadau o gwmpas y castell. Comisiynwyd y llun "
        "hwnnw, mae’n debyg, gan William Vaughan o Gorsygedol, tirfeddiannwr mawr yng ngogledd Cymru a llywydd cyntaf "
        "Cymdeithas y Cymmrodorion, ac mewn lluniau tebyg gwnaeth Wilson lawer i wneud golygfeydd Cymru’n hysbys ac yn "
        "annwyl.[[cite:f10b-nmw-pembroke]] I Syr Watkin Williams Wynn peintiodd Ddinas Brân uwchben Llangollen, golygfa a "
        "ddangoswyd yn yr Academi Frenhinol yn 1771. Mewn Dinas Brân arall yn yr Amgueddfa Genedlaethol, mae pelydr-X yn "
        "dangos iddo ddechrau’r cynfas fel golygfa o Tivoli a’i gorffen ar ôl 1771 o’i astudiaeth o’r castell "
        "Cymreig.[[cite:f10b-nmw-dinasbran]]",
        "## Thomas Jones o Bencerrig",
        "Trosglwyddwyd llygad Wilson am Gymru i ddisgybl o Gymro. Gadawodd Thomas Jones, a anwyd yn sir Faesyfed yn 1742 "
        "ac a fagwyd ym Mhencerrig ger Llanfair-ym-Muallt, Rydychen yn 1761 i ymroi i beintio. Ym mis Mawrth 1763 daeth "
        "yn ddisgybl i Richard Wilson, gan gytuno i dalu hanner can gini iddo am ddwy flynedd o hyfforddiant. Enillodd "
        "wobrau gan y Society of Arts am dirlun yn 1767 ac 1768, ac yn ddiweddarach, fel ei feistr, bu’n byw ac yn "
        "gweithio yn Rhufain a Napoli, gan beintio llawer o gomisiynau yno.[[cite:f10b-dwb-tjones]]",
        "Daeth Jones adref i Bencerrig, bu’n uchel siryf sir Faesyfed yn 1791 a bu farw yno yn 1803, ac mae llawer o’i "
        "luniau yng ngofal ei deulu o hyd.[[cite:f10b-dwb-tjones]] Drwyddo ef, a thrwy bawb a ddaeth wedyn i beintio’r "
        "Wyddfa a Chadair Idris, dysgodd y bachgen o reithordy Penegoes i’r byd edrych ar Gymru.",
    ],
)

ADD["town:town-ebbw-vale"] = dict(
    en=[
        "## Homfray, the Harfords and Darby",
        "The works that made the town were begun in 1790 by a partnership led by Jeremiah Homfray, master of the "
        "Penydarren Ironworks at Merthyr Tydfil. In 1796 he sold them to the Harford family, who over the next half "
        "century built three more blast furnaces, puddling furnaces for wrought iron and rolling mills for rails, and in "
        "1818 bought the three furnaces at Sirhowy too. In 1844 Abraham Darby IV, the ironmaster of Coalbrookdale, came "
        "out of semi-retirement to form the Ebbw Vale Company, and it grew fast, buying the Victoria works in 1848, "
        "Abersychan in 1852, Pentwyn in 1858 and Pontypool in 1872, with iron mines in Somerset, Gloucestershire and "
        "Spain.[[cite:f10b-mw-evcompany]]",
        "## George Parry and the Coming of Steel",
        "The town’s own chemist helped to bring in the age of steel. In 1854 and 1855 George Parry, the works chemist, "
        "experimented with making steel, and when Sir Henry Bessemer bought the Ebbw Vale Company’s patents he paid "
        "£30,000 for them, £10,000 of it going to Parry. In 1866–68 the company set up six Bessemer converters, one of "
        "the first two such plants in Britain, and regular steel making began in 1868, the year the company was reformed as the Ebbw Vale Steel, Iron and Coal Company. The 750-ton hot metal receiver "
        "put in at the Bessemer works in 1905–06 was the largest in the world.[[cite:f10b-mw-evcompany]]",
        "## Coal for the World",
        "By 1873 the company was already the largest coal producer in south Wales. As its old collieries ran out it sank "
        "two new ones, Waunlwyd in 1874–77 and the Marine Colliery at Cwm in 1889–91, and Ebbw Vale coal became a "
        "familiar sight all over the world. In twenty years its output doubled to two million tons, and nearly 6,000 "
        "men worked in its pits. As the Marine grew, so did the village of Cwm below it, where most of its miners and their families lived, and by 1913 Station Terrace had become Cwm’s first great shopping street.[[cite:f10b-mw-evcompany]]",
        "The twentieth century brought new plant as well. In 1920–23 two modern blast furnaces built at Victoria replaced the four old Ebbw Vale furnaces, and works were put in to make steel railway sleepers and weldless tubes and couplings.[[cite:f10b-mw-evcompany]] When the strip mill came in 1936–38 the old works was cleared and an integrated iron, steel and tinplate plant "
        "built in its place, and the firsts went on: the first electrolytic tinning line outside the United States in "
        "1947–48, and in 1960 Britain’s first LD converter. Waunlwyd, Cwmcarn and Marine passed to the National Coal "
        "Board in 1947, and the Marine, the last of them, worked until 1988. Two more electrolytic tinning lines followed in 1961 and 1969, with galvanising lines in 1957 and 1969. Steel making ended in 1978, but the works went on tinplating and galvanising, and until it closed in 2002 it was the largest tinplate producer in Britain.[[cite:f10b-mw-evcompany]]",
        "## Robeson and Foot",
        "The town of Bevan’s seat welcomed the world, too. When the National Eisteddfod came to Ebbw Vale in August "
        "1958, Paul Robeson and his wife Eslanda were invited as special guests. They had won back their passports only "
        "that July, and he made sure that one of his first appearances was at Ebbw Vale.[[cite:f10b-swansea-robeson]] "
        "There he was given a Welsh hymn book, and he spoke of how much his Welsh links meant to him: ‘You have shaped "
        "my life – I have learned from you.’[[cite:f10b-pcw-robeson]]",
        "Two years later Bevan’s seat passed to Michael Foot, who sat for Ebbw Vale from 17 November 1960 until 1983 and "
        "then for Blaenau Gwent until 1992, serving as Secretary of State for Employment, Leader of the House of Commons "
        "and, from 1980 to 1983, Leader of the Opposition.[[cite:f10b-hansard-foot]] From Homfray’s first furnace to the "
        "hospital on the old works, Ebbw Vale has kept faith with the people who made it.",
    ],
    cy=[
        "## Homfray, yr Harfordiaid a Darby",
        "Dechreuwyd y gwaith a wnaeth y dref yn 1790 gan bartneriaeth dan arweiniad Jeremiah Homfray, meistr Gwaith Haearn "
        "Penydarren ym Merthyr Tudful. Yn 1796 gwerthodd ef i deulu Harford, a gododd dros yr hanner canrif nesaf dair "
        "ffwrnais chwyth arall, ffwrneisi pwdlo at haearn gyr a melinau rholio at reiliau, ac yn 1818 prynu tair ffwrnais "
        "Sirhywi hefyd. Yn 1844 daeth Abraham Darby IV, meistr haearn Coalbrookdale, allan o hanner ymddeoliad i ffurfio "
        "Cwmni Glynebwy, a thyfodd yn gyflym, gan brynu gwaith Victoria yn 1848, Abersychan yn 1852, Pentwyn yn 1858 a "
        "Phont-y-pŵl yn 1872, gyda mwyngloddiau haearn yng Ngwlad yr Haf, swydd Gaerloyw a Sbaen.[[cite:f10b-mw-evcompany]]",
        "## George Parry a dyfodiad dur",
        "Helpodd cemegydd y dref ei hun i ddwyn oes y dur i mewn. Yn 1854 ac 1855 arbrofodd George Parry, cemegydd y "
        "gwaith, â gwneud dur, a phan brynodd Syr Henry Bessemer batentau Cwmni Glynebwy talodd £30,000 amdanynt, a "
        "£10,000 ohono’n mynd i Parry. Yn 1866–68 gosododd y cwmni chwe thrawsnewidydd Bessemer, un o’r ddau waith cyntaf "
        "o’r fath ym Mhrydain, a dechreuodd gwneud dur yn gyson yn 1868, y flwyddyn yr ailffurfiwyd y cwmni fel yr Ebbw Vale Steel, Iron and Coal Company. Y derbynnydd metel poeth 750 tunnell a osodwyd yn "
        "y gwaith Bessemer yn 1905–06 oedd y mwyaf yn y byd.[[cite:f10b-mw-evcompany]]",
        "## Glo i’r byd",
        "Erbyn 1873 y cwmni oedd y cynhyrchydd glo mwyaf yn ne Cymru eisoes. Wrth i’w hen lofeydd ddod i ben suddodd ddwy "
        "newydd, Waunlwyd yn 1874–77 a Glofa’r Marine yng Nghwm yn 1889–91, a daeth glo Glynebwy yn olygfa gyfarwydd drwy’r "
        "byd. Mewn ugain mlynedd dyblodd ei gynnyrch i ddwy filiwn tunnell, ac roedd bron 6,000 o ddynion yn gweithio yn ei "
        "byllau. Wrth i’r Marine dyfu, tyfodd pentref Cwm islaw, lle trigai’r rhan fwyaf o’i glowyr a’u teuluoedd, ac erbyn 1913 Station Terrace oedd stryd siopa fawr gyntaf Cwm.[[cite:f10b-mw-evcompany]]",
        "Daeth yr ugeinfed ganrif ag offer newydd hefyd. Yn 1920–23 disodlodd dwy ffwrnais chwyth fodern a godwyd yn Victoria bedair hen ffwrnais Glynebwy, a gosodwyd gweithfeydd i wneud trawstiau rheilffordd o ddur a thiwbiau a chyplyddion heb asiad.[[cite:f10b-mw-evcompany]] Pan ddaeth y felin stribed yn 1936–38 cliriwyd yr hen waith a chodi gwaith haearn, dur a thunplat cyfun yn ei le, "
        "a pharhaodd y pethau cyntaf: y llinell dunio electrolytig gyntaf y tu allan i’r Unol Daleithiau yn 1947–48, ac yn "
        "1960 trawsnewidydd LD cyntaf Prydain. Aeth Waunlwyd, Cwm-carn a’r Marine i’r Bwrdd Glo Cenedlaethol yn 1947, a "
        "bu’r Marine, yr olaf ohonynt, yn gweithio hyd 1988. Dilynodd dwy linell dunio electrolytig arall yn 1961 ac 1969, gyda llinellau galfaneiddio yn 1957 ac 1969. Daeth gwneud dur i ben yn 1978, ond aeth y gwaith yn ei flaen i dunplatio a galfaneiddio, a hyd nes iddo gau yn 2002 dyma’r cynhyrchydd tunplat mwyaf ym Mhrydain.[[cite:f10b-mw-evcompany]]",
        "## Robeson a Foot",
        "Croesawodd tref sedd Bevan y byd hefyd. Pan ddaeth yr Eisteddfod Genedlaethol i Lynebwy ym mis Awst 1958, "
        "gwahoddwyd Paul Robeson a’i wraig Eslanda yn westeion arbennig. Dim ond y mis Gorffennaf hwnnw y cawsant eu "
        "pasbortau’n ôl, a gofalodd ef fod un o’i ymddangosiadau cyntaf yng Nglynebwy.[[cite:f10b-swansea-robeson]] Yno "
        "cafodd lyfr emynau Cymraeg, a soniodd am gymaint yr oedd ei gysylltiadau â Chymru’n ei olygu iddo: ‘You have "
        "shaped my life – I have learned from you.’[[cite:f10b-pcw-robeson]]",
        "Ddwy flynedd wedyn aeth sedd Bevan i Michael Foot, a fu’n aelod dros Lynebwy o 17 Tachwedd 1960 hyd 1983 ac yna "
        "dros Flaenau Gwent hyd 1992, gan wasanaethu fel Ysgrifennydd Gwladol Cyflogaeth, Arweinydd Tŷ’r Cyffredin ac, o "
        "1980 i 1983, Arweinydd yr Wrthblaid.[[cite:f10b-hansard-foot]] O ffwrnais gyntaf Homfray i’r ysbyty ar safle’r hen "
        "waith, mae Glynebwy wedi cadw’r ffydd â’r bobl a’i gwnaeth.",
    ],
)

ADD["town:town-aberffraw"] = dict(
    en=[
        "## Cadwaladr and Llangadwaladr",
        "The royal story of Aberffraw reaches back long before Rhodri. Two miles away stands the church of Eglwys Ael, "
        "or Llangadwaladr, which claims as its founder and patron saint Cadwaladr, king of Gwynedd, who probably ended "
        "his days as a monk. The tombstone of his grandfather Cadfan is in the same church. To J. E. Lloyd this showed "
        "that Aberffraw, a cluster of dwellings on the little rise above the sand-flats at the mouth of the Ffraw, had "
        "already become the chief home of the family.[[cite:f10b-lloyd-aberffraw]]",
        "From then on, Lloyd writes, Aberffraw was the ‘principal seat’ of Gwynedd, and to hold it gave a dignity and a "
        "precedence that no other title could give. That is why, centuries later, the greatest of the princes chose to "
        "call themselves after it.[[cite:f10b-lloyd-aberffraw]]",
        "## Seat of the Fifteen Cantrefs",
        "In the Welsh laws the ruler of Gwynedd appears as master of its fifteen cantrefs, with his principal seat at "
        "Aberffraw. The codes made no difference of title between a great king and a small one; all were brenhinoedd "
        "and arglwyddi alike, and the rulers of Gwynedd and Deheubarth stood out only by the greater payment due to them "
        "for any insult to their honour.[[cite:f10b-lloyd-aberffraw]]",
        "Samuel Lewis, writing in 1849, recorded the old tradition that Rhodri the Great set his chief court of justice "
        "here, and that Aberffraw remained the usual home of the Welsh rulers until the death of Llywelyn in 1282. One of "
        "the three copies of the laws of Hywel Dda, he wrote, was kept here, and the gatherings of the poets of the "
        "district were held at Aberffraw for as long as it was a royal home.[[cite:f10b-lewis-aberffraw]]",
        "Lewis gave the older tradition too: that Caswallon Lawhir built a court here in the middle of the fifth century, that his successors moved their seat to Caer Seiont at Caernarfon, and that Rhodri brought it back to Aberffraw in 870, after his victory over Burhred of Mercia. The parish he described was a broad one, of five or six thousand acres, two-thirds of them ploughland, with the new Chester and Holyhead railway running close by.[[cite:f10b-lewis-aberffraw]]",
        "## Raiders from the Sea",
        "A royal seat on the shore was open to the sea. In the second half of the tenth century hardly five years went "
        "by without a Danish raid on some part of Wales, and Anglesey suffered more than most. The raiders came mostly "
        "for the treasures of the churches, so that Holyhead was plundered in 961, Penmon in 971 and Clynnog in 978, and "
        "the sack of Aberffraw in 968 stands alone in the record as an attack on a royal seat.[[cite:f10b-lloyd-aberffraw]] "
        "Lewis adds that the court was destroyed by raiders from Ireland in those years, and rebuilt.[[cite:f10b-lewis-aberffraw]] "
        "Like the line of princes it sheltered, Aberffraw rose again.",
        "## The Village by the Bay",
        "By 1849 Aberffraw was a village of 1,336 people on the shore of Caernarfon Bay. The Ffraw rose in a lake just "
        "above it and made a small harbour at its mouth for boats of forty tons, and great quantities of oats and barley "
        "were shipped from it. Black cattle, sheep and pigs were bred in the parish, and its people lived by farming and "
        "fishing. St Beuno’s church held 800 sittings, and the ruined chapel of Eglwys y Beili had been rebuilt in 1729 "
        "by Sir Arthur Owen as a school for six poor children; by 1849 it taught thirty boys and fifteen "
        "girls.[[cite:f10b-lewis-aberffraw]]",
        "In the parish people often found small beads of rich blue glass, called gleiniau nadroedd, snake stones, which "
        "were still kept as charms.[[cite:f10b-lewis-aberffraw]] They are small things, but like the field north of the "
        "church where old walls were long remembered, they keep the village close to the days when the princes of "
        "Aberffraw ruled Gwynedd from this shore.",
    ],
    cy=[
        "## Cadwaladr a Llangadwaladr",
        "Mae hanes brenhinol Aberffraw yn ymestyn ymhell cyn Rhodri. Ddwy filltir i ffwrdd saif eglwys Eglwys Ael, neu "
        "Langadwaladr, sy’n hawlio’n sylfaenydd a nawddsant Gadwaladr, brenin Gwynedd, a dreuliodd ddiwedd ei oes yn fynach "
        "mae’n debyg. Mae carreg fedd ei daid Cadfan yn yr un eglwys. I J. E. Lloyd dangosai hyn fod Aberffraw, clwstwr o "
        "anheddau ar y codiad bach uwchlaw gwastadeddau tywod aber y Ffraw, eisoes wedi dod yn brif gartref y "
        "teulu.[[cite:f10b-lloyd-aberffraw]]",
        "O hynny ymlaen, medd Lloyd, Aberffraw oedd ‘prif lys’ Gwynedd, a rhoddai ei meddiant urddas a blaenoriaeth na allai "
        "unrhyw deitl arall eu rhoi. Dyna pam, ganrifoedd wedyn, y dewisodd y mwyaf o’r tywysogion eu galw eu hunain ar "
        "ei hôl.[[cite:f10b-lloyd-aberffraw]]",
        "## Llys y pymtheg cantref",
        "Yng nghyfreithiau Cymru mae rheolwr Gwynedd yn feistr ar ei phymtheg cantref, a’i brif lys yn Aberffraw. Ni "
        "wnâi’r cyfreithiau wahaniaeth teitl rhwng brenin mawr a brenin bach; brenhinoedd ac arglwyddi oedd pawb fel ei "
        "gilydd, a dim ond y tâl mwy a oedd yn ddyledus iddynt am unrhyw sarhad ar eu hanrhydedd a wahaniaethai reolwyr "
        "Gwynedd a Deheubarth.[[cite:f10b-lloyd-aberffraw]]",
        "Cofnododd Samuel Lewis, yn ysgrifennu yn 1849, yr hen draddodiad i Rodri Mawr osod ei brif lys barn yma, ac i "
        "Aberffraw aros yn gartref arferol rheolwyr Cymru hyd farwolaeth Llywelyn yn 1282. Cedwid yma, meddai, un o dri "
        "chopi cyfreithiau Hywel Dda, a chynhelid cynulliadau beirdd y fro yn Aberffraw cyhyd ag yr oedd yn gartref "
        "brenhinol.[[cite:f10b-lewis-aberffraw]]",
        "Rhoddodd Lewis yr hen draddodiad hefyd: i Gaswallon Lawhir godi llys yma yng nghanol y bumed ganrif, i’w olynwyr symud eu sedd i Gaer Seiont yng Nghaernarfon, ac i Rodri ddod â hi’n ôl i Aberffraw yn 870, wedi ei fuddugoliaeth dros Burhred o Fersia. Plwyf eang a ddisgrifiodd, o bump neu chwe mil o erwau, dwy ran o dair ohonynt yn dir aredig, gyda rheilffordd newydd Caer a Chaergybi yn rhedeg yn agos.[[cite:f10b-lewis-aberffraw]]",
        "## Ysbeilwyr o’r môr",
        "Roedd llys brenhinol ar y lan yn agored i’r môr. Yn ail hanner y ddegfed ganrif prin yr âi pum mlynedd heibio heb "
        "ymosodiad Danaidd ar ryw ran o Gymru, a dioddefodd Môn yn fwy na’r rhan fwyaf. Am drysorau’r eglwysi y deuai’r "
        "ysbeilwyr gan amlaf, fel yr ysbeiliwyd Caergybi yn 961, Penmon yn 971 a Chlynnog yn 978, ac mae anrheithio "
        "Aberffraw yn 968 yn sefyll ar ei ben ei hun yn y cofnod fel ymosodiad ar lys brenhinol.[[cite:f10b-lloyd-aberffraw]] "
        "Ychwanega Lewis i’r llys gael ei ddinistrio gan ysbeilwyr o Iwerddon yn y blynyddoedd hynny, a’i "
        "ailgodi.[[cite:f10b-lewis-aberffraw]] Fel y llinach o dywysogion a gysgododd, cododd Aberffraw eto.",
        "## Y pentref ger y bae",
        "Erbyn 1849 roedd Aberffraw yn bentref o 1,336 o bobl ar lan Bae Caernarfon. Codai’r Ffraw mewn llyn ychydig "
        "uwchlaw iddo a gwneud harbwr bach wrth ei haber i longau deugain tunnell, ac allforid llawer iawn o geirch a haidd "
        "ohono. Megid gwartheg duon, defaid a moch yn y plwyf, ac roedd ei bobl yn byw ar ffermio a physgota. Roedd gan "
        "eglwys Sant Beuno 800 o seddau, ac roedd capel adfeiliedig Eglwys y Beili wedi’i ailgodi yn 1729 gan Syr Arthur "
        "Owen yn ysgol i chwech o blant tlawd; erbyn 1849 dysgai ddeg ar hugain o fechgyn a phymtheg o "
        "ferched.[[cite:f10b-lewis-aberffraw]]",
        "Yn y plwyf deuai pobl o hyd i fwclis bach o wydr glas cyfoethog, a elwid gleiniau nadroedd, a gedwid o hyd fel "
        "swynau.[[cite:f10b-lewis-aberffraw]] Pethau bach ydynt, ond fel y cae i’r gogledd o’r eglwys lle cofid hen furiau "
        "am amser maith, maent yn cadw’r pentref yn agos at y dyddiau pan reolai tywysogion Aberffraw Wynedd o’r lan hon.",
    ],
)

ADD["town:town-penmachno"] = dict(
    en=[
        "## From Wybrnant to Cambridge",
        "William Morgan’s father, John ap Morgan ap Llywelyn, held his land at Tŷ Mawr as a copyholder on the Gwydir "
        "estates, and his mother was Lowri, daughter of William ap John ap Madog. The boy is said to have had his first "
        "schooling from a former monk. In 1565 he entered St John’s College, Cambridge, as a sub-sizar, and he took his "
        "BA in 1568, his MA in 1571, and later his doctorate in divinity in 1583. He was ordained deacon at Ely on 15 "
        "April 1568, at the age of twenty-three, and priest that December.[[cite:f10b-dwb-wmorgan]]",
        "The Hebrew scholar Tremellius had left Cambridge long before Morgan arrived, but Morgan could well have used Tremellius’s Latin Old Testament, printed at Frankfurt in 1575 and again in London in 1579–80. In 1579 he first met Archbishop Whitgift, who gave him great encouragement in his work of translation, and from 1588 to 1595 he was also parson of Pennant Melangell, deep in the hills of Powys.[[cite:f10b-dwb-wmorgan]]",
        "## The Bible of 1588",
        "After livings at Welshpool, Denbigh and Llanfyllin, he became vicar of Llanrhaeadr-ym-Mochnant, and there he "
        "finished his translation of the whole Bible. With the hospitality of Gabriel Goodman in London he saw it through "
        "the press, which began towards the end of 1587, and it was published between September and 20 November 1588. In "
        "his dedication to the queen he argued with eloquence how great the need for it was. He joined to the strength "
        "and purity of the old masters of Welsh a new freedom and range of expression, and his work marks the real "
        "beginning of the literature and the Protestant faith of modern Wales. In the same year his Psalms appeared on "
        "their own.[[cite:f10b-dwb-wmorgan]]",
        "On 30 June 1595 he was consecrated bishop of Llandaf, and in 1601 he moved to St Asaph, where he worked hard to "
        "encourage preaching and rebuilding. He died on 10 September 1604.[[cite:f10b-dwb-wmorgan]] The boy from "
        "Wybrnant had given his people their Bible, and the parish of Penmachno has been proud of him ever since.",
        "## The Parish in 1849",
        "Two and a half centuries later Samuel Lewis found Penmachno a mountain parish of 1,274 people and 13,000 acres, "
        "with the Machno rising to the south-west and the Conwy itself springing from a fine lake within its bounds. The "
        "valleys were fertile and well farmed, the views from the hills were wide and beautiful, and many of the people "
        "were quarrymen. Copper and lead were thought to lie in the mountains, and in 1784 the Crown had leased the "
        "minerals of the common of Llechwedd Oernant to a Mrs Anne Robinson for thirty-one years. Fairs were held on 17 "
        "April, 18 August and 20 October. The Calvinistic and Wesleyan Methodists had their chapels, and besides a Church school and another day school there were four Sunday schools kept by the chapels.[[cite:f10b-lewis-penmachno]]",
        "## Roderick Lloyd’s Gift",
        "The parish was well remembered by those who had done well in the world. Richard Anwyll left £200 for the poor in "
        "1681, and others followed, but the greatest benefactor was Roderick Lloyd of Middlesex. In 1729 he left £10 a "
        "year for the minister to teach the children of the poor to read and write English free of charge, and lands of "
        "135 acres in Llanycil to build and keep an almshouse for five old men and five old women. The almshouse, a "
        "quarter of a mile from the church, was a solid building of ten rooms with ground behind it for those who lived "
        "there, and each of them received ten shillings a month.[[cite:f10b-lewis-penmachno]]",
        "He also left £100 to buy land whose rent would give bread to the poor every Sunday and meat on Christmas "
        "Eve.[[cite:f10b-lewis-penmachno]] So the valley that sent William Morgan to Cambridge went on caring for the "
        "schooling and the welfare of its own people.",
    ],
    cy=[
        "## O Wybrnant i Gaergrawnt",
        "Daliai tad William Morgan, John ap Morgan ap Llywelyn, ei dir yn Nhŷ Mawr yn ddeiliad copi ar stadau Gwydir, a’i "
        "fam oedd Lowri, merch William ap John ap Madog. Dywedir i’r bachgen gael ei ysgol gyntaf gan gyn-fynach. Yn 1565 "
        "aeth i Goleg Sant Ioan, Caergrawnt, yn is-sisar, a chymerodd ei radd B.A. yn 1568, ei M.A. yn 1571, ac yn "
        "ddiweddarach ei ddoethuriaeth mewn diwinyddiaeth yn 1583. Ordeiniwyd ef yn ddiacon yn Ely ar 15 Ebrill 1568, yn "
        "dair ar hugain oed, ac yn offeiriad y mis Rhagfyr hwnnw.[[cite:f10b-dwb-wmorgan]]",
        "Roedd yr ysgolhaig Hebraeg Tremellius wedi gadael Caergrawnt ymhell cyn i Morgan gyrraedd, ond gallai Morgan yn hawdd fod wedi defnyddio Hen Destament Lladin Tremellius, a argraffwyd yn Frankfurt yn 1575 ac eto yn Llundain yn 1579–80. Yn 1579 cyfarfu gyntaf â’r Archesgob Whitgift, a’i calonogodd yn fawr yn ei waith cyfieithu, ac o 1588 hyd 1595 roedd hefyd yn berson Pennant Melangell, yn nwfn bryniau Powys.[[cite:f10b-dwb-wmorgan]]",
        "## Beibl 1588",
        "Wedi bywoliaethau yn y Trallwng, Dinbych a Llanfyllin, daeth yn ficer Llanrhaeadr-ym-Mochnant, ac yno y "
        "gorffennodd gyfieithu’r Beibl cyfan. Drwy letygarwch Gabriel Goodman yn Llundain gwelodd ef drwy’r wasg, gwaith a "
        "ddechreuodd tua diwedd 1587, a chyhoeddwyd ef rhwng mis Medi ac 20 Tachwedd 1588. Yn ei gyflwyniad i’r frenhines "
        "dadleuodd yn huawdl mor fawr oedd yr angen amdano. Unodd â nerth a phurdeb hen feistri’r Gymraeg ryddid ac ystod "
        "mynegiant newydd, ac mae ei waith yn nodi gwir ddechrau llenyddiaeth a ffydd Brotestannaidd y Gymru fodern. Yr un "
        "flwyddyn ymddangosodd ei Salmau ar eu pennau eu hunain.[[cite:f10b-dwb-wmorgan]]",
        "Ar 30 Mehefin 1595 cysegrwyd ef yn esgob Llandaf, ac yn 1601 symudodd i Lanelwy, lle gweithiodd yn galed i annog "
        "pregethu ac ailadeiladu. Bu farw ar 10 Medi 1604.[[cite:f10b-dwb-wmorgan]] Roedd y bachgen o Wybrnant wedi rhoi i’w "
        "bobl eu Beibl, ac mae plwyf Penmachno wedi bod yn falch ohono byth oddi ar hynny.",
        "## Y plwyf yn 1849",
        "Ddwy ganrif a hanner yn ddiweddarach cafodd Samuel Lewis Benmachno yn blwyf mynyddig o 1,274 o bobl a 13,000 erw, "
        "gyda’r Machno’n codi i’r de-orllewin a’r Conwy ei hun yn tarddu o lyn hardd o fewn ei ffiniau. Roedd y "
        "dyffrynnoedd yn ffrwythlon ac wedi’u ffermio’n dda, y golygfeydd o’r bryniau yn eang a hardd, a llawer o’r bobl "
        "yn chwarelwyr. Tybid bod copr a phlwm yn y mynyddoedd, ac yn 1784 roedd y Goron wedi gosod mwynau comin "
        "Llechwedd Oernant i Mrs Anne Robinson am un mlynedd ar ddeg ar hugain. Cynhelid ffeiriau ar 17 Ebrill, 18 Awst a "
        "20 Hydref. Roedd gan y Methodistiaid Calfinaidd a’r Wesleaid eu capeli, ac yn ogystal ag ysgol yr Eglwys ac ysgol ddyddiol arall roedd pedair ysgol Sul yn cael eu cadw gan y capeli.[[cite:f10b-lewis-penmachno]]",
        "## Rhodd Roderick Lloyd",
        "Cofiwyd y plwyf yn dda gan y rhai a lwyddodd yn y byd. Gadawodd Richard Anwyll £200 i’r tlodion yn 1681, a "
        "dilynodd eraill, ond y cymwynaswr mwyaf oedd Roderick Lloyd o Middlesex. Yn 1729 gadawodd £10 y flwyddyn i’r "
        "gweinidog ddysgu plant y tlodion i ddarllen ac ysgrifennu Saesneg yn rhad ac am ddim, a thiroedd o 135 erw yn "
        "Llanycil i godi a chynnal elusendy i bum hen ŵr a phum hen wraig. Roedd yr elusendy, chwarter milltir o’r eglwys, "
        "yn adeilad cadarn o ddeg ystafell gyda thir y tu ôl iddo i’r rhai a drigai yno, a derbyniai pob un ohonynt ddeg "
        "swllt y mis.[[cite:f10b-lewis-penmachno]]",
        "Gadawodd hefyd £100 i brynu tir y byddai ei rent yn rhoi bara i’r tlodion bob Sul a chig ar noswyl "
        "Nadolig.[[cite:f10b-lewis-penmachno]] Felly aeth y dyffryn a anfonodd William Morgan i Gaergrawnt yn ei flaen i "
        "ofalu am addysg a lles ei bobl ei hun.",
    ],
)

ADD["person:twm-sion-cati"] = dict(
    en=[
        "## A Circle of Scholars",
        "Thomas Jones moved among the finest antiquaries of his age. One of them was George Owen of Henllys, near Nevern, "
        "lord of Cemais and the most influential squire of north Pembrokeshire. Owen was on familiar terms with William "
        "Camden, whom he helped, with Lewys Dwnn and with Thomas Jones, Twm Siôn Cati, and he opened Henllys to many of "
        "the Welsh poets of his day. His most important work is The Description of Penbrockshire, whose first book he "
        "finished on 18 May 1603.[[cite:f10b-dwb-gowen]]",
        "Owen was a man of affairs as well as of books. He served as sheriff of Pembrokeshire in 1587 and 1602 and as deputy vice-admiral for Pembroke and Cardigan, and he pressed the government to fortify Milford Haven against the Spanish invasion that many feared. In 1594 he wrote A Dialogue of the present Government of Wales, and in 1602 the survey of the shires of Wales commonly known as his Description of Wales.[[cite:f10b-dwb-gowen]]",
        "## Lewys Dwnn, Deputy Herald",
        "Another was Lewys Dwnn of Betws Cedewain in Montgomeryshire, who had learned the craft of the poets from masters "
        "such as Wiliam Llŷn. In February 1585 Dwnn became deputy to two of the English kings of arms, Clarenceux and "
        "Norroy, to work, in his own words, ‘as debyt Herawt at Arms for the three provinces of Kymry’. He went on "
        "gathering the pedigrees of the families of Wales until 1614, and the whole of his great work was printed at "
        "Llandovery in two volumes in 1846.[[cite:f10b-dwb-dwnn]] He was a poet too, with poems dated from 1568 to 1616 addressed to leading men in every part of Wales, among them a poem in praise of Cardiff in 1601 and cywyddau of 1600 to Dr John Davies of Mallwyd and to Bishop William Morgan, the translator of the Bible.[[cite:f10b-dwb-dwnn]]",
        "Thomas Jones helped both Owen and Dwnn, and the officers of the College of Arms as well.[[cite:pt-twm-dwb]] It "
        "was through the labour of such men that the family trees of Wales, and with them so much of its history, were "
        "kept for later ages.",
        "## Sir John Price of Brecon",
        "In 1607 Thomas married Joan, daughter of Sir John Price of Brecon Priory, and so joined one of the most learned "
        "families in Wales. Price had been a notary and the king’s principal registrar in church causes, and later "
        "secretary of the Council in Wales and the Marches. He was one of the first collectors of Welsh manuscripts, and "
        "by the word of Bishop Richard Davies it was he who had the Lord’s Prayer, the Creed and the Ten Commandments "
        "printed in Welsh, in the little book Yn y Lhyvyr hwnn of 1546/7.[[cite:f10b-dwb-price]]",
        "He stood up, too, for the old history of Britain. When Polydore Vergil attacked Geoffrey of Monmouth, Price "
        "defended the history of Brutus, the Trojan descent of the Britons and the account of Arthur’s empire, and his son "
        "Richard published his answer in 1573 as Historiae Britannicae Defensio. Price also wrote in Latin a description "
        "of Wales, which Humphrey Llwyd translated and David Powel printed in his Historie of Cambria in "
        "1584.[[cite:f10b-dwb-price]]",
        "## The Cave on Dinas Hill",
        "The cave that bears Twm’s name lies on the north-west side of Dinas Hill near Ystrad-ffin, up a steep climb, "
        "with a narrow entrance between two rocks and a passage like a chimney. He is said to have hidden there while he "
        "was courting the widow of Ystrad-ffin, and T. J. Llewelyn Prichard’s book of 1828 describes the cave at length. "
        "In the nineteenth century it was a favourite outing, and it lies today within the RSPB’s Gwenffrwd-Dinas "
        "reserve.[[cite:lg-twmcave-coflein]]",
        "Samuel Lewis, writing in 1849, still knew the old story that Thomas Jones of Porth-y-ffynnon won the heiress of "
        "Ystrad-ffin by a clever plan.[[cite:lg3-lewis-tregaron]] The scholar and the hero of the fireside meet in that "
        "cave: the gentleman who wrote out the pedigrees of Wales, and the quick-witted Twm whom Ceredigion has never "
        "stopped loving.",
    ],
    cy=[
        "## Cylch o ysgolheigion",
        "Troai Thomas Jones ymhlith hynafiaethwyr gorau ei oes. Un ohonynt oedd George Owen o Henllys, ger Nanhyfer, "
        "arglwydd Cemais a’r sgweier mwyaf dylanwadol yng ngogledd sir Benfro. Roedd Owen yn gyfeillgar â William Camden, "
        "a gynorthwyodd, â Lewys Dwnn ac â Thomas Jones, Twm Siôn Cati, ac agorodd Henllys i lawer o feirdd Cymru ei oes. "
        "Ei waith pwysicaf yw The Description of Penbrockshire, y gorffennodd ei lyfr cyntaf ar 18 Mai "
        "1603.[[cite:f10b-dwb-gowen]]",
        "Gŵr materion cyhoeddus oedd Owen yn ogystal â gŵr llyfrau. Bu’n siryf sir Benfro yn 1587 ac 1602 ac yn is-lyngesydd dirprwy dros Benfro a Cheredigion, a phwysodd ar y llywodraeth i gadarnhau Aberdaugleddau rhag y goresgyniad gan Sbaen yr oedd llawer yn ei ofni. Yn 1594 ysgrifennodd A Dialogue of the present Government of Wales, ac yn 1602 yr arolwg o siroedd Cymru a elwir yn gyffredin ei Description of Wales.[[cite:f10b-dwb-gowen]]",
        "## Lewys Dwnn, dirprwy herodr",
        "Un arall oedd Lewys Dwnn o Fetws Cedewain yn sir Drefaldwyn, a ddysgodd grefft y beirdd gan feistri fel Wiliam "
        "Llŷn. Ym mis Chwefror 1585 daeth Dwnn yn ddirprwy i ddau o frenhinoedd arfau Lloegr, Clarenceux a Norroy, i "
        "weithio, yn ei eiriau ei hun, ‘as debyt Herawt at Arms for the three provinces of Kymry’. Parhaodd i gasglu achau "
        "teuluoedd Cymru hyd 1614, ac argraffwyd ei waith mawr i gyd yn Llanymddyfri mewn dwy gyfrol yn "
        "1846.[[cite:f10b-dwb-dwnn]] Bardd oedd ef hefyd, gyda cherddi wedi’u dyddio o 1568 hyd 1616 i wŷr blaenllaw ym mhob rhan o Gymru, yn eu plith gerdd i foli Caerdydd yn 1601 a chywyddau o 1600 i Dr John Davies o Fallwyd ac i’r Esgob William Morgan, cyfieithydd y Beibl.[[cite:f10b-dwb-dwnn]]",
        "Cynorthwyodd Thomas Jones Owen a Dwnn ill dau, a swyddogion Coleg yr Arfau hefyd.[[cite:pt-twm-dwb]] Drwy lafur "
        "gwŷr fel hyn y cadwyd achau Cymru, a chymaint o’i hanes gyda hwy, i’r oesoedd a ddilynodd.",
        "## Syr John Price o Aberhonddu",
        "Yn 1607 priododd Thomas â Joan, merch Syr John Price o Briordy Aberhonddu, a thrwy hynny ymuno ag un o deuluoedd "
        "mwyaf dysgedig Cymru. Bu Price yn notari ac yn brif gofrestrydd y brenin mewn achosion eglwysig, ac wedyn yn "
        "ysgrifennydd Cyngor Cymru a’r Gororau. Roedd yn un o’r casglwyr cyntaf o lawysgrifau Cymreig, ac yn ôl gair yr "
        "Esgob Richard Davies ef a barodd argraffu Gweddi’r Arglwydd, y Credo a’r Deg Gorchymyn yn Gymraeg, yn y llyfryn "
        "Yn y Lhyvyr hwnn o 1546/7.[[cite:f10b-dwb-price]]",
        "Safodd hefyd dros hen hanes Prydain. Pan ymosododd Polydore Vergil ar Sieffre o Fynwy, amddiffynnodd Price hanes "
        "Brutus, tras Gaerdroeaidd y Brytaniaid a’r hanes am ymerodraeth Arthur, a chyhoeddodd ei fab Richard ei ateb yn "
        "1573 fel Historiae Britannicae Defensio. Ysgrifennodd Price hefyd yn Lladin ddisgrifiad o Gymru, a gyfieithwyd "
        "gan Humphrey Llwyd ac a argraffwyd gan David Powel yn ei Historie of Cambria yn 1584.[[cite:f10b-dwb-price]]",
        "## Yr ogof ar Fryn Dinas",
        "Mae’r ogof sy’n dwyn enw Twm ar ochr ogledd-orllewinol Bryn Dinas ger Ystrad-ffin, i fyny dringfa serth, gyda "
        "mynedfa gul rhwng dwy graig a thramwyfa fel simnai. Dywedir iddo guddio yno tra oedd yn caru gweddw Ystrad-ffin, "
        "ac mae llyfr T. J. Llewelyn Prichard o 1828 yn disgrifio’r ogof yn helaeth. Yn y bedwaredd ganrif ar bymtheg roedd "
        "yn hoff wibdaith, ac mae heddiw o fewn gwarchodfa Gwenffrwd-Dinas yr RSPB.[[cite:lg-twmcave-coflein]]",
        "Roedd Samuel Lewis, yn ysgrifennu yn 1849, yn dal i wybod yr hen stori i Thomas Jones o Borth-y-ffynnon ennill "
        "aeres Ystrad-ffin drwy gynllun cyfrwys.[[cite:lg3-lewis-tregaron]] Mae’r ysgolhaig ac arwr yr aelwyd yn cyfarfod "
        "yn yr ogof honno: y bonheddwr a ysgrifennodd achau Cymru, a’r Twm ffraeth y mae Ceredigion wedi dal i’w garu "
        "erioed.",
    ],
)

ADD["town:town-rhymney"] = dict(
    en=[
        "## The Ironworks and Butetown",
        "Rhymney’s iron began in 1801, when a local man, Thomas Williams, joined businessmen from Bristol to open the "
        "first works, which became the Union Iron Works Company. About twenty years later the Bute Ironworks followed, "
        "built to look like the Egyptian ruins at Dendera and so known as the Egyptian furnaces. From 1868 the works made "
        "rails for the railways of the world, sending them to every corner of the globe, and some 5,000 men worked in "
        "the furnaces and in the coal and iron mines that fed them.[[cite:f10b-nc-rhymney]]",
        "At the top of the valley, less than a mile north-west of the town, stands Butetown, part of a model village "
        "planned under the Marquess of Bute for the workers and built on the initiative of R. Johnson, manager of the "
        "Union Iron Company. It has three rows of houses, a pub and a church, with wide views over the head of the "
        "valley.[[cite:f10b-nc-rhymney]]",
        "## The Bells of Rhymney",
        "Idris Davies made his town’s bells known round the world. The bells he would have heard in the 1920s were those "
        "of St David’s church, and his poem ‘The Bells of Rhymney’, in Gwalia Deserta, follows the pattern of the "
        "nursery rhyme ‘Oranges and Lemons’. Dylan Thomas read it on BBC radio in January 1946 in a programme called "
        "‘Welsh Poets’, and in 1957 the American folk singer Pete Seeger used verses from Gwalia Deserta in a recording "
        "with Sonny Terry.[[cite:f10b-nc-rhymney]]",
        "The song was taken up by the Byrds, Bob Dylan, Judy Collins, John Denver and many more, and in 2014 the Rhyl band "
        "the Alarm sang it with the BBC National Orchestra of Wales. Davies himself named the General Strike, and the "
        "disaster at Senghennydd in 1913, when 439 men and boys died lower down the valley, among the things that moved "
        "him to write.[[cite:f10b-nc-rhymney]] Yet the hills above the town were in his poems too: in ‘The Curlews of Blaen Rhymni’ he remembered walking alone on the mountain way, listening ‘To curlew calling curlew in hollows far away’. ‘Any subject which has not man at its core is anathema to me,’ he wrote in his diary, and the people of Rhymney were always at the heart of his work.[[cite:f10b-nc-rhymney]]",
        "## Thomas Jones, a Son of Rhymney",
        "Rhymney also gave Wales one of its great public servants. Thomas Jones was born in the town on 27 September "
        "1870, the eldest of the nine children of a shopkeeper, and at fourteen he became a clerk at the Rhymney Iron and "
        "Steel Works. From there he went to Aberystwyth and Glasgow, taught economics in Glasgow and Belfast, and in 1916 "
        "joined the Cabinet Office in London, becoming Deputy Secretary to the Cabinet and a trusted adviser of Lloyd "
        "George, Bonar Law and Stanley Baldwin. He was made a Companion of Honour in 1929.[[cite:f10b-dwb-tomjones]]",
        "His heart stayed with Wales. He was the first editor of The Welsh Outlook, a founder of the Gregynog Press in "
        "1922 and the chief founder of Coleg Harlech in 1927, and he did more than anyone to set up the body that became "
        "the Arts Council, in 1939. In the hard years after 1929 he chaired the South Wales Coalfield Distress Committee, "
        "and among his books is Rhymney Memories, published in 1938.[[cite:f10b-dwb-tomjones]]",
        "## A Valley That Sings",
        "Song has always been part of the town’s life. The Rhymney Silurian Male Choir was founded in 1951, and at one "
        "time it had 96 members. Rather than be one more Rhymney Male Voice Choir, its founders named it after the "
        "Silures, who once used the caves at Llechryd near the source of the river. The choir has won at the National "
        "Eisteddfod twice, at Ebbw Vale in 1958 and again in 1988.[[cite:f10b-nc-rhymney]] From the furnaces to the "
        "poet’s bells and the voices of the choir in St David’s, Rhymney’s story has always been carried in song.",
    ],
    cy=[
        "## Y gwaith haearn a Butetown",
        "Dechreuodd haearn Rhymni yn 1801, pan ymunodd gŵr lleol, Thomas Williams, â dynion busnes o Fryste i agor y "
        "gwaith cyntaf, a ddaeth yn Union Iron Works Company. Tua ugain mlynedd yn ddiweddarach dilynodd Gwaith Haearn "
        "Bute, a godwyd i edrych fel adfeilion Eifftaidd Dendera ac a elwid felly’r ffwrneisi Eifftaidd. O 1868 gwnâi’r "
        "gwaith reiliau i reilffyrdd y byd, gan eu hanfon i bob cwr o’r ddaear, ac roedd tua 5,000 o ddynion yn gweithio yn "
        "y ffwrneisi ac yn y pyllau glo a haearn a’u bwydai.[[cite:f10b-nc-rhymney]]",
        "Ym mhen uchaf y cwm, llai na milltir i’r gogledd-orllewin o’r dref, saif Butetown, rhan o bentref model a "
        "gynlluniwyd dan Ardalydd Bute i’r gweithwyr ac a godwyd ar gais R. Johnson, rheolwr yr Union Iron Company. Mae "
        "ynddo dair rhes o dai, tafarn ac eglwys, gyda golygfeydd eang dros ben y cwm.[[cite:f10b-nc-rhymney]]",
        "## Clychau Rhymni",
        "Gwnaeth Idris Davies glychau ei dref yn hysbys drwy’r byd. Clychau eglwys Dewi Sant oedd y rhai a glywai yn y "
        "1920au, ac mae ei gerdd ‘The Bells of Rhymney’, yn Gwalia Deserta, yn dilyn patrwm yr hwiangerdd ‘Oranges and "
        "Lemons’. Darllenodd Dylan Thomas hi ar radio’r BBC ym mis Ionawr 1946 mewn rhaglen o’r enw ‘Welsh Poets’, ac yn "
        "1957 defnyddiodd y canwr gwerin Americanaidd Pete Seeger benillion o Gwalia Deserta mewn recordiad gyda Sonny "
        "Terry.[[cite:f10b-nc-rhymney]]",
        "Canwyd y gân gan y Byrds, Bob Dylan, Judy Collins, John Denver a llawer mwy, ac yn 2014 canodd y band o’r Rhyl, "
        "yr Alarm, hi gyda Cherddorfa Genedlaethol Gymreig y BBC. Enwodd Davies ei hun y Streic Gyffredinol, a thrychineb "
        "Senghennydd yn 1913, pan fu farw 439 o ddynion a bechgyn yn is i lawr y cwm, ymhlith y pethau a’i cymhellodd i "
        "ysgrifennu.[[cite:f10b-nc-rhymney]] Eto roedd y bryniau uwchlaw’r dref yn ei gerddi hefyd: yn ‘The Curlews of Blaen Rhymni’ cofiodd gerdded ar ei ben ei hun ar ffordd y mynydd, yn gwrando ‘To curlew calling curlew in hollows far away’. ‘Any subject which has not man at its core is anathema to me,’ ysgrifennodd yn ei ddyddiadur, ac roedd pobl Rhymni bob amser wrth galon ei waith.[[cite:f10b-nc-rhymney]]",
        "## Thomas Jones, mab Rhymni",
        "Rhoddodd Rhymni hefyd i Gymru un o’i gweision cyhoeddus mawr. Ganed Thomas Jones yn y dref ar 27 Medi 1870, yr "
        "hynaf o naw plentyn siopwr, ac yn bedair ar ddeg daeth yn glerc yng Ngwaith Haearn a Dur Rhymni. Oddi yno aeth i "
        "Aberystwyth a Glasgow, dysgodd economeg yn Glasgow a Belfast, ac yn 1916 ymunodd â Swyddfa’r Cabinet yn Llundain, "
        "gan ddod yn Ddirprwy Ysgrifennydd y Cabinet ac yn gynghorydd y rhoddai Lloyd George, Bonar Law a Stanley Baldwin "
        "eu ffydd ynddo. Fe’i gwnaed yn Gydymaith Anrhydedd yn 1929.[[cite:f10b-dwb-tomjones]]",
        "Arhosodd ei galon gyda Chymru. Ef oedd golygydd cyntaf The Welsh Outlook, un o sefydlwyr Gwasg Gregynog yn 1922 a "
        "phrif sefydlydd Coleg Harlech yn 1927, a gwnaeth fwy na neb i sefydlu’r corff a ddaeth yn Gyngor y Celfyddydau, "
        "yn 1939. Yn y blynyddoedd caled wedi 1929 bu’n gadeirydd Pwyllgor Cyni Maes Glo De Cymru, ac ymhlith ei lyfrau mae "
        "Rhymney Memories, a gyhoeddwyd yn 1938.[[cite:f10b-dwb-tomjones]]",
        "## Cwm sy’n canu",
        "Bu cân erioed yn rhan o fywyd y dref. Sefydlwyd Côr Meibion Silurian Rhymni yn 1951, ac ar un adeg roedd ganddo 96 "
        "o aelodau. Yn hytrach na bod yn un Côr Meibion Rhymni arall, enwodd ei sefydlwyr ef ar ôl y Silwriaid, a "
        "ddefnyddiai unwaith ogofâu Llechryd ger tarddiad yr afon. Mae’r côr wedi ennill yn yr Eisteddfod Genedlaethol "
        "ddwywaith, yng Nglynebwy yn 1958 ac eto yn 1988.[[cite:f10b-nc-rhymney]] O’r ffwrneisi i glychau’r bardd a "
        "lleisiau’r côr yn Eglwys Dewi Sant, cariwyd hanes Rhymni erioed mewn cân.",
    ],
)

ADD["person:martin-evans"] = dict(
    en=[
        "## The Puzzle of the Tumour Cells",
        "The road to the stem cell began with a puzzle. As a young scientist at University College London, Martin Evans "
        "wanted to understand how genes are switched on as an embryo grows, but two things stood in his way: he could not "
        "get enough material to analyse, and there was no way in sight of using genetics. On Robin Weiss’s suggestion he "
        "turned to the mouse teratocarcinoma, a tumour which Leroy Stevens had shown depended on ‘pluripotent embryonic "
        "cells’, and Stevens generously sent him mice and tumours to work with.[[cite:f10b-nobel-bio]]",
        "The tumour cells gave him a goal, and the goal soon took him to a new city. When he applied for a post in the "
        "Genetics department at Cambridge, he told the whole department at his interview that he meant to use these "
        "stem cells as a way into the genetics of the mouse. He did not think they believed it could be done. Months later "
        "he was offered the job, and after a little hesitation he took it.[[cite:f10b-nobel-bio]]",
        "Evans saw that these embryonal carcinoma cells, which could give rise to almost any kind of cell, might carry new "
        "genes into the line of inheritance of the mouse. But they had faulty chromosomes and could not form the cells of "
        "the next generation. Looking for something better, he found that cultures of cells with normal chromosomes could "
        "be grown directly from early mouse embryos: the cells now called embryonic stem cells.[[cite:f10b-nobel-press]] "
        "The vital trick of using delayed blastocysts to isolate them came from Matthew Kaufman at Cambridge, in what Evans "
        "called ‘a very productive collaboration of the best sort’.[[cite:f10b-nobel-bio]]",
        "## Mice That Carry the Change",
        "The next step was to show that the stem cells could pass into the next generation. Embryos of one strain of mouse "
        "were injected with stem cells from another strain and carried to term by foster mothers. When the mixed offspring "
        "were mated, genes from the stem cells were found in their young, and from then on they were inherited by "
        "Mendel’s laws. Evans then changed the cells with retroviruses, and showed that the new genes passed through the "
        "mixed mice into the generations that followed.[[cite:f10b-nobel-press]]",
        "By 1986 all the pieces were in place. Mario Capecchi and Oliver Smithies had shown how a chosen gene could be "
        "altered in cultured cells, and Evans had given them the way into the living mouse. Put together, the two made gene "
        "targeting. By the time of the prize more than ten thousand mouse genes, about half of all those in a mammal, had "
        "been ‘knocked out’ in this way to learn what they do, and more than five hundred mouse models of human illnesses "
        "had been made, among them heart disease, diabetes and cancer.[[cite:f10b-nobel-press]]",
        "## A Welsh University for a New Century",
        "Before he came to Wales, Evans and Brigid Hogan had proposed an institute for the study of how mammals develop, "
        "and their plan helped to start the Wellcome/CRC Institute in Cambridge. In 1999 he left his own research group "
        "there to head the large new School of Biosciences at Cardiff. It was a great change, but he found that his years "
        "on university committees and in business had prepared him well, and he was glad, in his own words, ‘to help lead "
        "and develop a newly re-energised Welsh University into the 21st century’. It was hard, he wrote, but extremely "
        "rewarding.[[cite:f10b-nobel-bio]]",
        "He was proud to see his laboratory’s work on cystic fibrosis and breast cancer move from mouse models towards "
        "possible treatments, and he helped to show that green fluorescent protein and RNA interference could be made to "
        "work in the cells of mammals. Looking back, with a Lasker Prize, his knighthood and the Nobel Prize behind him, he "
        "said that at heart he was still ‘that small thoughtful enquiring boy’.[[cite:f10b-nobel-bio]] That boy’s work, "
        "begun in London and Cambridge and crowned in Cardiff, has made Wales a part of the story of modern medicine.",
    ],
    cy=[
        "## Pos y celloedd tiwmor",
        "Dechreuodd y ffordd at y fôn-gell gyda phos. Fel ymchwilydd ifanc yng Ngholeg y Brifysgol Llundain, roedd Martin "
        "Evans eisiau deall sut y caiff genynnau eu troi ymlaen wrth i embryo dyfu, ond safai dau beth yn ei ffordd: ni allai "
        "gael digon o ddeunydd i’w ddadansoddi, ac nid oedd modd yn y golwg i ddefnyddio geneteg. Ar awgrym Robin Weiss trodd "
        "at deratocarsinoma’r llygoden, tiwmor y dangosodd Leroy Stevens ei fod yn dibynnu ar ‘pluripotent embryonic "
        "cells’, ac anfonodd Stevens yn hael lygod a thiwmorau ato i weithio arnynt.[[cite:f10b-nobel-bio]]",
        "Rhoddodd y celloedd tiwmor nod iddo, ac yn fuan aeth y nod hwnnw ag ef i ddinas newydd. Pan ymgeisiodd am swydd "
        "yn adran Geneteg Caergrawnt, dywedodd wrth yr adran gyfan yn ei gyfweliad ei fod am ddefnyddio’r bôn-gelloedd hyn "
        "yn ffordd i mewn i eneteg y llygoden. Ni chredai eu bod yn credu y gellid ei wneud. Fisoedd wedyn cynigiwyd y "
        "swydd iddo, ac wedi petruso ychydig fe’i derbyniodd.[[cite:f10b-nobel-bio]]",
        "Gwelodd Evans y gallai’r celloedd carsinoma embryonaidd hyn, a allai roi bod i bron unrhyw fath o gell, gludo "
        "genynnau newydd i linach etifeddol y llygoden. Ond roedd ganddynt gromosomau diffygiol ac ni allent ffurfio "
        "celloedd y genhedlaeth nesaf. Wrth chwilio am rywbeth gwell, darganfu y gellid tyfu meithriniadau o gelloedd â "
        "chromosomau normal yn syth o embryonau llygod cynnar: y celloedd a elwir bellach yn fôn-gelloedd "
        "embryonig.[[cite:f10b-nobel-press]] Daeth y tric hanfodol o ddefnyddio blastocystau oediog i’w hynysu gan Matthew "
        "Kaufman yng Nghaergrawnt, mewn cydweithio a alwodd Evans yn ‘a very productive collaboration of the best "
        "sort’.[[cite:f10b-nobel-bio]]",
        "## Llygod sy’n cario’r newid",
        "Y cam nesaf oedd dangos y gallai’r bôn-gelloedd fynd i’r genhedlaeth nesaf. Chwistrellwyd embryonau un straen o "
        "lygod â bôn-gelloedd o straen arall a’u cario i’w tymor gan famau maeth. Pan barwyd yr epil cymysg, cafwyd "
        "genynnau o’r bôn-gelloedd yn eu rhai bach, ac o hynny ymlaen fe’u hetifeddwyd yn ôl deddfau Mendel. Yna newidiodd "
        "Evans y celloedd â retrofirysau, a dangos bod y genynnau newydd yn mynd drwy’r llygod cymysg i’r cenedlaethau a "
        "ddilynodd.[[cite:f10b-nobel-press]]",
        "Erbyn 1986 roedd y darnau i gyd yn eu lle. Roedd Mario Capecchi ac Oliver Smithies wedi dangos sut y gellid newid "
        "genyn dewisedig mewn celloedd meithrin, ac roedd Evans wedi rhoi iddynt y ffordd i mewn i’r llygoden fyw. O’u rhoi "
        "ynghyd, gwnaeth y ddau dargedu genynnau. Erbyn adeg y wobr roedd dros ddeng mil o enynnau llygod, tua hanner y rhai "
        "mewn mamal, wedi’u ‘diffodd’ fel hyn i ddysgu beth a wnânt, a thros bum cant o fodelau llygod o afiechydon dynol "
        "wedi’u gwneud, yn eu plith clefyd y galon, diabetes a chanser.[[cite:f10b-nobel-press]]",
        "## Prifysgol Gymreig i ganrif newydd",
        "Cyn iddo ddod i Gymru, roedd Evans a Brigid Hogan wedi cynnig sefydliad i astudio sut y mae mamaliaid yn datblygu, "
        "a helpodd eu cynllun i gychwyn Sefydliad Wellcome/CRC yng Nghaergrawnt. Yn 1999 gadawodd ei grŵp ymchwil ei hun "
        "yno i arwain Ysgol Biowyddorau newydd fawr Caerdydd. Roedd yn newid mawr, ond cafodd fod ei flynyddoedd ar "
        "bwyllgorau prifysgol ac ym myd busnes wedi’i baratoi’n dda, ac roedd yn falch, yn ei eiriau ei hun, ‘to help lead "
        "and develop a newly re-energised Welsh University into the 21st century’. Roedd yn galed, ysgrifennodd, ond yn werth "
        "chweil dros ben.[[cite:f10b-nobel-bio]]",
        "Roedd yn falch o weld gwaith ei labordy ar ffibrosis systig a chanser y fron yn symud o fodelau llygod tuag at "
        "driniaethau posibl, a helpodd ddangos y gellid gwneud i brotein fflwroleuol gwyrdd ac ymyrraeth RNA weithio yng "
        "nghelloedd mamaliaid. Wrth edrych yn ôl, gyda Gwobr Lasker, ei urdd marchog a Gwobr Nobel y tu ôl iddo, dywedodd "
        "mai yn ei galon roedd yn dal yn ‘that small thoughtful enquiring boy’.[[cite:f10b-nobel-bio]] Mae gwaith y bachgen "
        "hwnnw, a ddechreuwyd yn Llundain a Chaergrawnt ac a goronwyd yng Nghaerdydd, wedi gwneud Cymru’n rhan o stori "
        "meddygaeth fodern.",
    ],
)

ADD["person:augustus-john"] = dict(
    en=[
        "## Brother and Sister",
        "Augustus John’s first and closest companion in art was his sister. Painting and drawing bound the two together "
        "from their childhood on the beach at Tenby. Gwen followed him to the Slade in 1895, and through her he came to "
        "know a group of outstanding women students there.[[cite:f10b-dwb-ajohn]] After the Slade she made her home in "
        "Paris, where she lived for most of the rest of her life. Augustus loved and understood her work, called her "
        "pictures ‘simply staggering’, and foretold that in fifty years he would be known as the brother of Gwen "
        "John.[[cite:g51-tate-johns]]",
        "His own early work shows what the two had learned together. Its first period is marked by exceptional drawings, "
        "many of them of the people closest to him, by portraits in oils that learned from the Old Masters, and by an "
        "experimental series of etchings.[[cite:f10b-dwb-ajohn]]",
        "## On the Road Through Wales",
        "Those years of learning were followed by years of travel. Soon after his marriage in 1901 he was appointed to "
        "teach art at the University of Liverpool. There he met John Sampson, the University Librarian, who taught him "
        "Romany.[[cite:f10b-dwb-ajohn]] The language opened a new world to him. With his family he went on to spend long "
        "spells travelling through Wales and England in gypsy caravans, and the open road and the people he met along it "
        "inspired much of his work before the First World War.[[cite:f10b-dwb-ajohn]]",
        "During that war he was for a short time a war artist in France for the Canadian government, and in 1942 he was "
        "given the Order of Merit for his services to art. His personal papers are kept today in the National Library of "
        "Wales at Aberystwyth.[[cite:f10b-dwb-ajohn]]",
        "## Two Portraits of Dylan Thomas",
        "Of all the people he painted, none is better loved in Wales than Dylan Thomas. The two Welshmen met at the "
        "Fitzroy Tavern in London in the middle of the 1930s, and John introduced Thomas to Caitlin Macnamara, who married "
        "him in 1937.[[cite:f10b-nmw-dylan]] Thomas sat for John soon after the wedding, while the young couple were "
        "visiting Caitlin’s mother, who lived close to the painter’s home and studio in Hampshire.[[cite:f10b-artfund-dylan]]",
        "There are two portraits, both probably painted in late 1937 or early 1938. ‘I got him to sit for me twice, the "
        "second portrait being the more successful,’ John remembered: ‘provided with a bottle of beer he sat very "
        "patiently.’[[cite:f10b-nmw-dylan]] One, which shows the young poet close up, with his mop of curly hair and a "
        "thick-necked jumper, is now in the National Portrait Gallery in London; the other, with a bright blue scarf, is in "
        "the National Museum of Wales. No one knows which of them was painted first.[[cite:f10b-artfund-dylan]]",
        "## President of the Royal Cambrian Academy",
        "His love for Wales showed in the bodies he served. The Royal Cambrian Academy grew from a group of artists drawn "
        "by the landscape of north Wales, who in 1881 called themselves the Cambrian Academy of Art and held their first "
        "exhibition at Llandudno. In 1885 Lord Mostyn offered them the lease of his neglected Elizabethan mansion of Plas "
        "Mawr in Conwy, and they restored it as their home.[[cite:f10b-rca-history]]",
        "In 1934 Augustus John became the first Welsh president of the Academy, and he served until 1937.[[cite:f10b-rca-history]] "
        "For a painter whose fame reached Paris and New York, it was a proud thing to lead the academy of the artists of "
        "his own country, in a house built by a Welsh family of the age of Elizabeth.",
        "## The Light of the South",
        "Between the wars he found new light in the south of France, where he spent long periods in the 1920s. There, as "
        "among the mountains of Arenig before, his work took on a more modern, impressionistic manner, freer in colour and "
        "in touch than the portraits that had made him famous.[[cite:f10b-dwb-ajohn]] He brought that freshness home to "
        "the pictures of his later years, and the National Museum in Cardiff, which holds a major collection of his work, "
        "lets the visitor follow him from the boy of Tenby to the master of his age.",
    ],
    cy=[
        "## Brawd a chwaer",
        "Ei chwaer oedd cydymaith cyntaf ac agosaf Augustus John mewn celfyddyd. Clymodd peintio a darlunio’r ddau ynghyd o’u "
        "plentyndod ar draeth Dinbych-y-pysgod. Dilynodd Gwen ef i’r Slade yn 1895, a thrwyddi hi daeth i adnabod criw o "
        "fyfyrwragedd eithriadol yno.[[cite:f10b-dwb-ajohn]] Wedi’r Slade gwnaeth hi ei chartref ym Mharis, lle bu’n byw am y "
        "rhan fwyaf o weddill ei hoes. Carai Augustus ei gwaith a’i ddeall, galwodd ei lluniau’n ‘simply staggering’, a "
        "rhagwelodd y byddai, ymhen hanner can mlynedd, yn cael ei adnabod fel brawd Gwen John.[[cite:g51-tate-johns]]",
        "Mae ei waith cynnar ei hun yn dangos yr hyn a ddysgodd y ddau gyda’i gilydd. Nodweddir ei gyfnod cyntaf gan "
        "ddarluniau eithriadol, llawer ohonynt o’r bobl agosaf ato, gan bortreadau olew a ddysgodd gan yr Hen Feistri, a "
        "chan gyfres arbrofol o ysgythriadau.[[cite:f10b-dwb-ajohn]]",
        "## Ar y ffordd drwy Gymru",
        "Dilynwyd y blynyddoedd dysgu hynny gan flynyddoedd o deithio. Yn fuan wedi ei briodas yn 1901 penodwyd ef i ddysgu "
        "celf ym Mhrifysgol Lerpwl. Yno cyfarfu â John Sampson, Llyfrgellydd y Brifysgol, a ddysgodd Romani "
        "iddo.[[cite:f10b-dwb-ajohn]] Agorodd yr iaith fyd newydd iddo. Gyda’i deulu treuliodd gyfnodau hir wedyn yn teithio "
        "drwy Gymru a Lloegr mewn carafannau sipsiwn, ac ysbrydolodd y ffordd agored a’r bobl a gyfarfu ar ei hyd lawer o’i "
        "waith cyn y Rhyfel Byd Cyntaf.[[cite:f10b-dwb-ajohn]]",
        "Yn ystod y rhyfel hwnnw bu am gyfnod byr yn arlunydd rhyfel yn Ffrainc i lywodraeth Canada, ac yn 1942 rhoddwyd "
        "iddo’r Urdd Teilyngdod am ei wasanaeth i gelfyddyd. Cedwir ei bapurau personol heddiw yn Llyfrgell Genedlaethol "
        "Cymru yn Aberystwyth.[[cite:f10b-dwb-ajohn]]",
        "## Dau bortread o Dylan Thomas",
        "O’r holl bobl a beintiodd, nid oes neb yn annwylach yng Nghymru na Dylan Thomas. Cyfarfu’r ddau Gymro yn y Fitzroy "
        "Tavern yn Llundain yng nghanol y 1930au, a chyflwynodd John Thomas i Caitlin Macnamara, a’i priododd yn "
        "1937.[[cite:f10b-nmw-dylan]] Eisteddodd Thomas i John yn fuan wedi’r briodas, pan oedd y pâr ifanc yn ymweld â mam "
        "Caitlin, a oedd yn byw yn agos at gartref a stiwdio’r arlunydd yn Hampshire.[[cite:f10b-artfund-dylan]]",
        "Mae dau bortread, y ddau wedi’u peintio ar ddiwedd 1937 neu ddechrau 1938 mae’n debyg. ‘I got him to sit for me "
        "twice, the second portrait being the more successful,’ cofiai John: ‘provided with a bottle of beer he sat very "
        "patiently.’[[cite:f10b-nmw-dylan]] Mae un, sy’n dangos y bardd ifanc yn agos, â’i fop o wallt cyrliog a siwmper "
        "drwchus, bellach yn yr Oriel Portreadau Genedlaethol yn Llundain; mae’r llall, gyda sgarff las lachar, yn Amgueddfa "
        "Genedlaethol Cymru. Ni ŵyr neb pa un a beintiwyd gyntaf.[[cite:f10b-artfund-dylan]]",
        "## Llywydd yr Academi Frenhinol Gymreig",
        "Dangosodd ei gariad at Gymru yn y cyrff a wasanaethodd. Tyfodd yr Academi Frenhinol Gymreig o griw o artistiaid a "
        "ddenwyd gan dirlun gogledd Cymru, a alwodd eu hunain yn 1881 yn Cambrian Academy of Art a chynnal eu harddangosfa "
        "gyntaf yn Llandudno. Yn 1885 cynigiodd yr Arglwydd Mostyn brydles ei blasty Elisabethaidd esgeulus, Plas Mawr yng "
        "Nghonwy, iddynt, ac fe’i hadferwyd ganddynt yn gartref.[[cite:f10b-rca-history]]",
        "Yn 1934 daeth Augustus John yn llywydd Cymreig cyntaf yr Academi, a bu yn y swydd hyd 1937.[[cite:f10b-rca-history]] "
        "I arlunydd yr oedd ei enw wedi cyrraedd Paris ac Efrog Newydd, roedd yn beth balch arwain academi artistiaid ei wlad "
        "ei hun, mewn tŷ a godwyd gan deulu Cymreig yn oes Elisabeth.",
        "## Golau’r de",
        "Rhwng y rhyfeloedd cafodd olau newydd yn ne Ffrainc, lle treuliodd gyfnodau hir yn y 1920au. Yno, fel ymhlith "
        "mynyddoedd Arenig gynt, cymerodd ei waith ddull mwy modern ac argraffiadol, yn rhyddach o ran lliw a chyffyrddiad "
        "na’r portreadau a’i gwnaeth yn enwog.[[cite:f10b-dwb-ajohn]] Daeth â’r ffresni hwnnw adref i luniau ei flynyddoedd "
        "olaf, ac mae’r Amgueddfa Genedlaethol yng Nghaerdydd, sy’n dal casgliad mawr o’i waith, yn gadael i’r ymwelydd ei "
        "ddilyn o fachgen Dinbych-y-pysgod i feistr ei oes.",
    ],
)

ADD["town:town-bangor"] = dict(
    en=[
        "## The Bishops After Deiniol",
        "The cathedral at the heart of the city stands on ground that has been holy since Deiniol’s day, and the story of "
        "its first centuries is the story of the man who began it. By one old account, Deiniol, son of Dunawd, abbot of "
        "Bangor Is-coed, first built a college here about AD 525 for teaching the young and keeping the clergy. Some "
        "twenty-five years later Maelgwn Gwynedd endowed it with lands and privileges and made it the seat of a bishop, "
        "and Deiniol was consecrated its first bishop by Dyfrig. When he died he was buried on Ynys Enlli, the island of "
        "the saints.[[cite:f10b-lewis-bangor]]",
        "For almost three hundred years after him no line of bishops is written down. The first name to come out of the "
        "silence is Elfod.[[cite:f10b-lewis-bangor]] He is the Elfoddw, ‘the man of God’, whose work it was that in AD 768 "
        "‘Easter was altered among the Britons’, a change made from within Wales by the force of a scholar. He lived more "
        "than forty years after it, and died in AD 809 as chief bishop in the land of Gwynedd.[[cite:bk3-lloyd-easter]] "
        "In the next century Mordaf, bishop of Bangor, went with Hywel Dda and the bishop of Llanelwy all the way to Rome, "
        "to win the pope’s blessing for the king’s laws.[[cite:f10b-lewis-bangor]] So the bishops of Bangor stood close "
        "to the great kings of Wales from the very start.",
        "## Glyndŵr’s Bishop",
        "That closeness to the leaders of the nation came back in the greatest rising of the Middle Ages. When Owain "
        "Glyndŵr rose for Wales, he made a Welshman, Llywelyn Bifort, bishop of Bangor, and Llywelyn stayed true to Owain "
        "until he was outlawed by the English crown in 1406. The rising itself, it is said, was planned chiefly in the "
        "house of Dafydd Daron, Dean of Bangor, who was outlawed in his turn for his part in it.[[cite:f10b-lewis-bangor]]",
        "The cathedral paid a heavy price for the long war, and for nearly ninety years it lay in ruins, until Bishop "
        "Dean rebuilt the choir. A new hope came with the Tudors. Kyffin, made Dean of Bangor about 1480, was an "
        "eager friend of Henry, Earl of Richmond, the grandson of Owain Tudur.[[cite:pt-harri-dwb]] When Henry "
        "became king as Henry VII he gave Kyffin lands and leave to endow a chantry in the south transept of the "
        "cathedral, and the dean was buried at its entrance.[[cite:f10b-lewis-bangor]] In Bangor, as across Wales, the "
        "cause of Owain Glyndŵr was carried on by the Welsh who brought Henry Tudor to the throne.",
        "## The Bridge Over the Menai",
        "After the bishops and the kings, Bangor’s next great story was written in iron, on the strait at the foot of the "
        "city. To carry the road from London to Holyhead over the Menai, Thomas Telford chose the narrow place at "
        "Ynys-y-moch, and the work began in July 1818. The first stone was laid on 10 August 1819, and some 400 men were "
        "employed on it. The sixteen great chains, of hammered iron, were made at Shrewsbury, and they hold the road a "
        "hundred feet above the spring tides. The two stone towers stand 560 feet "
        "apart.[[cite:f10b-lewis-bangor]]",
        "The bridge was opened on 30 January 1826, and the first thing to cross it was the London and Holyhead mail, at "
        "about half past one in the morning.[[cite:f10b-lewis-bangor]] It changed the life of the whole coast, and "
        "the fairs held at Borth by the bridge came to draw "
        "more cattle than any other fairs in north Wales.[[cite:f10b-lewis-bangor]]",
        "From Deiniol’s wattle fence to Telford’s chains, Bangor has always been a place where roads meet: a meeting of "
        "saints and kings, of scholars and bishops, and, in the age of iron, of Môn and the mainland. The pier that "
        "reaches out into the strait today looks across the same water that the city’s story has always crossed.",
    ],
    cy=[
        "## Yr esgobion ar ôl Deiniol",
        "Saif yr eglwys gadeiriol yng nghanol y ddinas ar dir a fu’n sanctaidd er dyddiau Deiniol, a stori ei chanrifoedd "
        "cyntaf yw stori’r gŵr a’i cychwynnodd. Yn ôl un hen hanes, adeiladodd Deiniol, mab Dunawd, abad Bangor Is-coed, "
        "goleg yma gyntaf tua 525 OC i ddysgu’r ifanc a chynnal y clerigwyr. Tua phum mlynedd ar hugain wedyn gwaddolodd "
        "Maelgwn Gwynedd hi â thiroedd a breintiau a’i gwneud yn sedd esgob, a chysegrwyd Deiniol yn esgob cyntaf arni gan "
        "Ddyfrig. Pan fu farw claddwyd ef ar Ynys Enlli, ynys y saint.[[cite:f10b-lewis-bangor]]",
        "Am bron i dri chan mlynedd ar ei ôl ni chofnodir olyniaeth o esgobion. Yr enw cyntaf i ddod allan o’r distawrwydd "
        "yw Elfod.[[cite:f10b-lewis-bangor]] Ef yw Elfoddw, ‘gŵr Duw’, a’i waith ef oedd i’r Pasg gael ei ‘newid ymhlith y "
        "Brythoniaid’ yn 768 OC, newid a wnaed o’r tu mewn i Gymru drwy nerth ysgolhaig. Bu fyw dros ddeugain mlynedd wedyn, "
        "a bu farw yn 809 OC yn brif esgob gwlad Gwynedd.[[cite:bk3-lloyd-easter]] Yn y ganrif ddilynol aeth Mordaf, esgob "
        "Bangor, gyda Hywel Dda ac esgob Llanelwy yr holl ffordd i Rufain, i ennill bendith y pab ar gyfreithiau’r "
        "brenin.[[cite:f10b-lewis-bangor]] Felly safodd esgobion Bangor yn agos at frenhinoedd mawr Cymru o’r cychwyn cyntaf.",
        "## Esgob Glyndŵr",
        "Daeth yr agosrwydd hwnnw at arweinwyr y genedl yn ôl yng ngwrthryfel mwyaf yr Oesoedd Canol. Pan gododd Owain "
        "Glyndŵr dros Gymru, gwnaeth Gymro, Llywelyn Bifort, yn esgob Bangor, a bu Llywelyn yn driw i Owain nes i goron "
        "Lloegr ei wahardd yn 1406. Dywedir i’r gwrthryfel ei hun gael ei gynllunio’n bennaf yn nhŷ Dafydd Daron, Deon "
        "Bangor, a waharddwyd yntau yn ei dro am ei ran ynddo.[[cite:f10b-lewis-bangor]]",
        "Talodd yr eglwys gadeiriol yn ddrud am y rhyfel hir, a bu’n adfail am bron i naw deg mlynedd, nes i’r Esgob Dean "
        "ailadeiladu’r gangell. Daeth gobaith newydd gyda’r Tuduriaid. Roedd Kyffin, a wnaed yn Ddeon Bangor tua "
        "1480, yn gyfaill brwd i Harri, Iarll Richmond, ŵyr Owain Tudur.[[cite:pt-harri-dwb]] Pan ddaeth Harri’n frenin fel Harri VII rhoddodd i Kyffin diroedd a chaniatâd i waddoli siantri yng "
        "nghroesfa ddeheuol yr eglwys gadeiriol, a chladdwyd y deon wrth ei mynedfa.[[cite:f10b-lewis-bangor]] Ym Mangor, "
        "fel ar draws Cymru, dygwyd achos Owain Glyndŵr ymlaen gan y Cymry a ddaeth â Harri Tudur i’r orsedd.",
        "## Y bont dros y Fenai",
        "Wedi’r esgobion a’r brenhinoedd, ysgrifennwyd stori fawr nesaf Bangor mewn haearn, ar y culfor wrth droed y ddinas. "
        "I gludo’r ffordd o Lundain i Gaergybi dros y Fenai, dewisodd Thomas Telford y man cul yn Ynys-y-moch, a dechreuodd "
        "y gwaith ym mis Gorffennaf 1818. Gosodwyd y garreg gyntaf ar 10 Awst 1819, a chyflogwyd tua 400 o ddynion arni. "
        "Gwnaed yr un gadwyn fawr ar bymtheg, o haearn gyr, yn Amwythig, ac maent yn dal y ffordd gan troedfedd uwchben y "
        "llanw mawr. Saif y ddau dŵr carreg 560 troedfedd oddi wrth ei "
        "gilydd.[[cite:f10b-lewis-bangor]]",
        "Agorwyd y bont ar 30 Ionawr 1826, a’r peth cyntaf i’w chroesi oedd post Llundain a Chaergybi, tua hanner awr wedi "
        "un y bore.[[cite:f10b-lewis-bangor]] Newidiodd fywyd yr arfordir cyfan, a daeth y ffeiriau a gynhelid yn y Borth wrth y bont i ddenu mwy o wartheg nag "
        "unrhyw ffeiriau eraill yng ngogledd Cymru.[[cite:f10b-lewis-bangor]]",
        "O ffens blethwaith Deiniol i gadwyni Telford, bu Bangor erioed yn fan lle mae ffyrdd yn cwrdd: cwrdd saint a "
        "brenhinoedd, ysgolheigion ac esgobion, ac, yn oes yr haearn, Môn a’r tir mawr. Mae’r pier sy’n ymestyn i’r culfor "
        "heddiw yn edrych dros yr un dŵr ag y bu stori’r ddinas yn ei groesi erioed.",
    ],
)

ADD["town:town-six-bells"] = dict(
    en=[
        "## The Colliery Under the Hill",
        "A poem and a statue keep the memory of the men; the pit itself tells how they lived and worked. Six Bells "
        "Colliery, the Arael Griffin Nos. 4 and 5, lay some twelve miles north of Newport, in the National Coal Board’s "
        "South Western Division. It was a big pit, worked through three shafts. In 1960 it employed 1,213 men below ground "
        "and 239 at the surface, and it raised about 1,800 tons of saleable coal a day.[[cite:f10b-nmrs-sixbells]]",
        "Gas was always a danger in the coal seams of the valleys, and Six Bells had always been worked as a safety lamp "
        "mine, with no naked light allowed underground.[[cite:f10b-nmrs-sixbells]] Generations of men from the village "
        "went down its shafts, and the work bound the families of Six Bells closely together, above ground and below.",
        "## The Morning of 28 June 1960",
        "That close bond was tested on a summer morning in 1960. At about a quarter to eleven on 28 June, men working near "
        "the haulage engine heard a noise, and the air around them filled with dust. The deputy, S. Holland, and the "
        "engineer, W. Coleman, went at once to see what had happened. Then the manager, Holland and others went down into "
        "the workings, carrying a canary to warn them of bad air.[[cite:f10b-nmrs-sixbells]]",
        "Soon after one o’clock rescue brigades from the Porth Central Rescue Station and from Six Bells itself went "
        "underground, led by the Superintendent of the Crumlin Rescue Station, and two more teams came later to help them. "
        "They found the air still and heavy, and they found no one alive.[[cite:f10b-nmrs-sixbells]]",
        "## Voices in Parliament",
        "The next day the loss of the men was heard in the House of Commons. Ness Edwards asked the question on behalf of "
        "the Member for Abertillery, the Reverend Ll. Williams, who was ministering to the bereaved. The Minister of "
        "Power, Richard Wood, told the House that 45 men had lost their lives and two had been slightly hurt. The Queen "
        "had sent her heartfelt sympathy. Rescue men in breathing apparatus, held back by two big falls of roof, had "
        "searched almost the whole area, and a public inquiry would be held.[[cite:f10b-hansard-sixbells]]",
        "For Ness Edwards the loss was close to home. ‘This was the pit in which I was brought up in the industry,’ he "
        "said. ‘Among the dead are many of my workmates and among the bereaved are many of my neighbours.’ He praised the "
        "courage of the rescue teams, and reminded the House that thirty-three years before, 53 men had died at Cwm. Mr J. "
        "Griffiths asked that the inquiry look into the special dangers of working towards old workings abandoned long "
        "ago, and the Minister promised to put them before the Chief Inspector of Mines.[[cite:f10b-hansard-sixbells]]",
        "## What the Inquiry Found",
        "The inquiry the Minister had promised sat in the Civic Centre at Newport for eight days from 19 September 1960, "
        "under T. A. Rogers, the Chief Inspector of Mines. It found that firedamp, the miners’ name for the gas of the "
        "seams, had gathered at a fall of roof near a roadhead, and had most likely been lit when a piece of hard quartz "
        "rock fell about six feet onto a steel girder and struck a spark. The flame then raised the coal dust lying on "
        "the conveyor roads, and the blast of coal dust swept along about 3,000 yards of roadway.[[cite:f10b-nmrs-sixbells]]",
        "Its report called for more precautions on the conveyor roads near the coal face, for good ventilation of the "
        "cavities in the roof, and for the greatest care in firing shots.[[cite:f10b-nmrs-sixbells]] They were lessons for "
        "the safety of the miners who came after, and today the Guardian stands over the ground where the 45 worked, keeping watch for them and for every miner of "
        "the valleys.",
    ],
    cy=[
        "## Y lofa dan y bryn",
        "Mae cerdd a cherflun yn cadw cof y dynion; mae’r pwll ei hun yn dangos sut y buont yn byw ac yn gweithio. Roedd "
        "Glofa Six Bells, Arael Griffin Rhifau 4 a 5, tua deuddeg milltir i’r gogledd o Gasnewydd, yn Adran De-orllewin y "
        "Bwrdd Glo Cenedlaethol. Pwll mawr ydoedd, a weithid drwy dair siafft. Yn 1960 cyflogai 1,213 o ddynion dan ddaear "
        "a 239 ar yr wyneb, a chodai tua 1,800 tunnell o lo gwerthadwy bob dydd.[[cite:f10b-nmrs-sixbells]]",
        "Roedd nwy yn berygl bob amser yng ngwythiennau glo’r cymoedd, a gweithiwyd Six Bells erioed fel pwll lampau "
        "diogel, heb ganiatáu unrhyw fflam agored dan ddaear.[[cite:f10b-nmrs-sixbells]] Aeth cenedlaethau o ddynion y "
        "pentref i lawr ei siafftiau, a chlymodd y gwaith deuluoedd Six Bells yn dynn at ei gilydd, uwchben y ddaear ac "
        "oddi tani.",
        "## Bore 28 Mehefin 1960",
        "Profwyd y cwlwm agos hwnnw ar fore o haf yn 1960. Tua chwarter i un ar ddeg ar 28 Mehefin, clywodd dynion a oedd "
        "yn gweithio ger yr injan halio sŵn, a llanwodd yr aer o’u cwmpas â llwch. Aeth y dirprwy, S. Holland, a’r "
        "peiriannydd, W. Coleman, ar unwaith i weld beth oedd wedi digwydd. Yna aeth y rheolwr, Holland ac eraill i lawr "
        "i’r gweithfeydd, gan gario caneri i’w rhybuddio am aer drwg.[[cite:f10b-nmrs-sixbells]]",
        "Yn fuan wedi un o’r gloch aeth brigadau achub o Orsaf Achub Ganolog y Porth ac o Six Bells ei hun dan ddaear, dan "
        "arweiniad Arolygydd Gorsaf Achub Crymlyn, a daeth dau dîm arall yn nes ymlaen i’w helpu. Cawsant yr aer yn llonydd "
        "ac yn drwm, ac ni chawsant neb yn fyw.[[cite:f10b-nmrs-sixbells]]",
        "## Lleisiau yn y Senedd",
        "Drannoeth clywyd am golli’r dynion yn Nhŷ’r Cyffredin. Gofynnodd Ness Edwards y cwestiwn ar ran yr Aelod dros "
        "Abertyleri, y Parchedig Ll. Williams, a oedd yn gweinidogaethu i’r galarus. Dywedodd y Gweinidog Pŵer, Richard Wood, "
        "wrth y Tŷ fod 45 o ddynion wedi colli eu bywydau a dau wedi cael mân anafiadau. Roedd y Frenhines wedi anfon ei "
        "chydymdeimlad dwys. Roedd achubwyr mewn offer anadlu, wedi’u rhwystro gan ddau gwymp mawr o’r to, wedi chwilio "
        "bron yr holl ardal, a chynhelid ymchwiliad cyhoeddus.[[cite:f10b-hansard-sixbells]]",
        "I Ness Edwards roedd y golled yn agos at adref. ‘This was the pit in which I was brought up in the industry,’ "
        "meddai. ‘Among the dead are many of my workmates and among the bereaved are many of my neighbours.’ Canmolodd "
        "ddewrder y timau achub, ac atgoffodd y Tŷ fod 53 o ddynion wedi marw yng Nghwm dair blynedd ar ddeg ar hugain "
        "ynghynt. Gofynnodd Mr J. Griffiths i’r ymchwiliad edrych ar beryglon arbennig gweithio tuag at hen weithfeydd a "
        "adawyd ers talwm, ac addawodd y Gweinidog eu rhoi gerbron Prif Arolygydd y Mwyngloddiau.[[cite:f10b-hansard-sixbells]]",
        "## Yr hyn a gafodd yr ymchwiliad",
        "Eisteddodd yr ymchwiliad a addawyd gan y Gweinidog yng Nghanolfan Ddinesig Casnewydd am wyth diwrnod o 19 Medi "
        "1960, dan T. A. Rogers, Prif Arolygydd y Mwyngloddiau. Cafodd fod nwy taro, nwy’r gwythiennau, wedi casglu wrth "
        "gwymp o’r to ger pen ffordd, a’i fod wedi’i danio, mae’n debyg, pan syrthiodd darn o graig cwarts galed tua chwe "
        "throedfedd ar drawst dur gan daro gwreichionen. Yna cododd y fflam y llwch glo a orweddai ar y ffyrdd cludo, ac "
        "ysgubodd y ffrwydrad llwch glo ar hyd tua 3,000 llath o ffordd.[[cite:f10b-nmrs-sixbells]]",
        "Galwodd ei adroddiad am ragor o ragofalon ar y ffyrdd cludo ger y talcen glo, am awyru da ar y ceudodau yn y to, "
        "ac am y gofal mwyaf wrth danio ergydion.[[cite:f10b-nmrs-sixbells]] Gwersi oeddynt er diogelwch y glowyr a "
        "ddaeth wedyn, a heddiw saif y Gwarcheidwad uwch y "
        "tir lle bu’r 45 yn gweithio, yn gwylio drostynt a thros bob glöwr yn y cymoedd.",
    ],
)
