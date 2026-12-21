"""Five-minute top-ups, batch b7b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_DWB = ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig")

_c("f7b-dwb-salesbury", _DWB, "SALESBURY, WILLIAM (1520? – 1584?), scholar and chief translator of the first Welsh New Testament",
   ("W. Alun Mathias, Dictionary of Welsh Biography, National Library of Wales",
    "W. Alun Mathias, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Born at Llansannan; Sir John Wynn of Gwydir and others suggest he lived to about the end of the century, but it is "
    "practically certain that he died about 1584; of the 1567 New Testament, Revelation was translated by Thomas Huet, "
    "precentor of St Davids, and 1 Timothy, Hebrews, James and 1 and 2 Peter by Richard Davies; Salesbury and Davies "
    "probably began the Old Testament, but the work stopped, according to Sir John Wynn because they disagreed about the "
    "meaning and derivation of a word, and there was no Welsh Old Testament until William Morgan’s Bible of 1588; in 1552 "
    "he translated a Latin treatise on rhetoric, which he did not publish.",
    "Ganed yn Llansannan; awgryma Syr John Wynn o Wydir ac eraill iddo fyw hyd tua diwedd y ganrif, ond mae bron yn sicr "
    "iddo farw tua 1584; o Destament Newydd 1567, Thomas Huet, cantor Tyddewi, a gyfieithodd Ddatguddiad, a Richard Davies "
    "1 Timotheus, Hebreaid, Iago ac 1 a 2 Pedr; mae’n debyg i Salesbury a Davies ddechrau ar yr Hen Destament, ond "
    "peidiodd y gwaith, yn ôl Syr John Wynn am iddynt anghytuno ynghylch ystyr a tharddiad un gair, ac ni chafwyd Hen "
    "Destament Cymraeg hyd Feibl William Morgan yn 1588; yn 1552 cyfieithodd draethawd Lladin ar rethreg, na chyhoeddodd "
    "mohono."),
   "https://biography.wales/article/s-SALE-WIL-1520")

_c("f7b-dwb-ifan", _DWB, "EDWARDS, Sir IFAN ab OWEN (1895 – 1970), lecturer, founder of Urdd Gobaith Cymru",
   ("Mary Auronwy James, Dictionary of Welsh Biography, National Library of Wales",
    "Mary Auronwy James, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("He edited Cymru’r Plant with Cronicl yr Urdd as an appendix (1928–33) and began the magazine Y Capten (1931–32) for "
    "young people; he wrote Llyfr y bobl bach (1924) with E. Tegla Davies, Yr Urdd 1922–43 (1943) and a short "
    "autobiography, Clych atgof (1961); in 1949 Pantyfedwen at Borth, Cardiganshire, opened as a residential centre where "
    "thousands came to courses; he was a J.P. from 1941 to 1958; he married Eirys Phillips on 18 July 1923 and lived at "
    "Neuadd Wen, Llanuwchllyn, until 1930 and then at Aberystwyth, where he died at his home, Bryneithin.",
    "Golygodd Cymru’r Plant gyda Cronicl yr Urdd yn atodiad (1928–33) a dechreuodd y cylchgrawn Y Capten (1931–32) i bobl "
    "ifanc; ysgrifennodd Llyfr y bobl bach (1924) gydag E. Tegla Davies, Yr Urdd 1922–43 (1943) a hunangofiant byr, Clych "
    "atgof (1961); yn 1949 agorwyd Pantyfedwen yn y Borth, Ceredigion, yn ganolfan breswyl lle daeth miloedd i gyrsiau; bu’n "
    "ynad heddwch o 1941 hyd 1958; priododd Eirys Phillips ar 18 Gorffennaf 1923 a buont yn byw yn Neuadd Wen, "
    "Llanuwchllyn, hyd 1930 ac wedyn yn Aberystwyth, lle bu farw yn ei gartref, Bryneithin."),
   "https://biography.wales/article/s2-EDWA-OWE-1895")

_c("f7b-dwb-aled", _DWB, "TUDUR ALED (fl. 1480 – 1526), poet",
   ("J. E. Caerwyn Williams, Dictionary of Welsh Biography, National Library of Wales",
    "J. E. Caerwyn Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("He claimed kinship with Dafydd ab Edmwnd and with Gwenhwyfar, daughter of Rhys ab Einion and wife of Robert Salusbury "
    "of Llanrwst, and was probably a kinsman of Gruffudd ap Dafydd ap Maredudd, mayor of Ruthin; Huw ap Dafydd’s elegy "
    "calls him ‘Ail Iolo’; he refers plainly to the battle of Blackheath (1497), and his editor saw a reference to Bosworth "
    "(1485) in his cywydd to Sir William Gruffudd the Chamberlain, so he probably began shortly before, his first cywyddau "
    "by custom being in praise of ladies; Dafydd ab Edmwnd lived in Flintshire and had property at Pwll Gwepra; Lewys Môn’s "
    "elegy says ‘Dug ar i wn, fel dau grair, Diwedd gwawd, y ddwy gadair’; Raff ap Robert’s elegy begins ‘Mae’n brudd llu "
    "am un bardd llwyd, O bur addysg, a briddwyd’.",
    "Hawliai berthynas â Dafydd ab Edmwnd ac â Gwenhwyfar, merch Rhys ab Einion a gwraig Robert Salusbury o Lanrwst, ac "
    "mae’n debyg ei fod yn perthyn i Ruffudd ap Dafydd ap Maredudd, maer Rhuthun; geilw marwnad Huw ap Dafydd ef yn ‘Ail "
    "Iolo’; cyfeiria’n eglur at frwydr Blackheath (1497), a gwelodd ei olygydd gyfeiriad at Bosworth (1485) yn ei gywydd i "
    "Syr William Gruffudd y Siambrlen, felly mae’n debyg iddo ddechrau ychydig cyn hynny, a’i gywyddau cyntaf yn ôl yr arfer "
    "i ferched; trigai Dafydd ab Edmwnd yn sir y Fflint ac roedd ganddo eiddo ym Mhwll Gwepra; dywed marwnad Lewys Môn ‘Dug "
    "ar i wn, fel dau grair, Diwedd gwawd, y ddwy gadair’; dechreua marwnad Raff ap Robert ‘Mae’n brudd llu am un bardd "
    "llwyd, O bur addysg, a briddwyd’."),
   "https://biography.wales/article/s-TUDU-ALE-1480")

_c("f7b-dwb-roy", _DWB, "JENKINS, ROY HARRIS, Baron Jenkins of Hillhead (1920 – 2003), politician and author",
   ("Marc Collinson, Dictionary of Welsh Biography, National Library of Wales",
    "Marc Collinson, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("His father, Arthur Jenkins (1882–1946), trade unionist and politician, was MP for Pontypool from 1935 to 1946 and served as Clement Attlee’s parliamentary aide, and the son’s early career was often helped by his father’s connections in the labour movement; at Oxford he was active in student politics; in 1945 he fought Solihull and cut the Conservative majority to 5,049; after his father’s death in 1946 he sought the "
    "Labour candidacy at the Pontypool by-election but lost to the local solicitor Granville West, his only real attempt "
    "to stand in Wales; he worked as an economist for the Industrial and Commercial Finance Corporation and as a "
    "journalist, edited Attlee’s speeches and wrote an ‘interim biography’ of Attlee; a firm supporter of Hugh Gaitskell, "
    "he wrote on legal reform in The Labour Case (1959); in 1971 he led 69 Labour MPs to support Edward Heath’s "
    "application to join the Common Market, and resigned as Deputy Leader in 1972 over the referendum policy; with "
    "Shirley Williams, David Owen and Bill Rodgers he issued the Limehouse Declaration; he negotiated the alliance with "
    "David Steel’s Liberals and was its ‘Prime Minister Designate’ in 1983, when the Alliance won 25.4 per cent of the "
    "vote to Labour’s 27.6; he led the SDP from 1982 to 1983 and was succeeded by David Owen; Tony Blair appointed him to lead a commission on the voting system; his funeral was held on "
    "10 January 2003 at the village church in East Hendred.",
    "Bu ei dad, Arthur Jenkins (1882–1946), undebwr llafur a gwleidydd, yn AS Pont-y-pŵl o 1935 hyd 1946 ac yn gynorthwyydd seneddol i Clement Attlee, a chafodd y mab help yn aml yn nechrau ei yrfa gan gysylltiadau ei dad yn y mudiad llafur; yn Rhydychen bu’n weithgar yng ngwleidyddiaeth y myfyrwyr; yn 1945 ymladdodd Solihull a chwtogi mwyafrif y Ceidwadwyr i 5,049; wedi marw ei dad yn 1946 ceisiodd fod yn "
    "ymgeisydd Llafur yn isetholiad Pont-y-pŵl ond collodd i’r cyfreithiwr lleol Granville West, ei unig ymgais go iawn i "
    "sefyll yng Nghymru; bu’n economegydd i’r Industrial and Commercial Finance Corporation ac yn newyddiadurwr, golygodd "
    "areithiau Attlee ac ysgrifennu ‘bywgraffiad interim’ ohono; yn gefnogwr cadarn i Hugh Gaitskell, ysgrifennodd ar "
    "ddiwygio’r gyfraith yn The Labour Case (1959); yn 1971 arweiniodd 69 o ASau Llafur i gefnogi cais Edward Heath i "
    "ymuno â’r Farchnad Gyffredin, ac ymddiswyddodd yn Ddirprwy Arweinydd yn 1972 dros bolisi’r refferendwm; gyda Shirley "
    "Williams, David Owen a Bill Rodgers cyhoeddodd Ddatganiad Limehouse; trafododd y gynghrair â Rhyddfrydwyr David Steel "
    "a bu’n ‘Brif Weinidog arfaethedig’ iddi yn 1983, pan enillodd y Gynghrair 25.4 y cant o’r bleidlais a Llafur 27.6; arweiniodd y SDP o 1982 hyd 1983 a’i olynu gan David Owen; "
    "penododd Tony Blair ef i arwain comisiwn ar y drefn bleidleisio; cynhaliwyd ei angladd ar 10 Ionawr 2003 yn eglwys "
    "pentref East Hendred."),
   "https://biography.wales/article/s14-JENK-HAR-1920")

_c("f7b-dwb-elen", _DWB, "JONES, ELEN ROGER (1908 – 1999), actress and teacher",
   ("Gwen Saunders Jones, Dictionary of Welsh Biography, National Library of Wales",
    "Gwen Saunders Jones, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Daughter of William Griffith (1873–1935), Anglesey Education Committee Secretary, and Mary (née Williams), whose "
    "first husband, a sea captain, was lost in a storm months before their son Thomas was born; the family home was "
    "Angorfa, Marian-glas, and the children went to Llanallgo school; the Old School in the village held concerts, plays "
    "and competitive meetings, and there Elen saw her first play, The Hunchback of Notre Dame; music mattered in the home, "
    "where the parents bought a piano; Elen acted for forty years at Theatr Fach, Llangefni, played Lady Grey in the S4C "
    "film Owain Glyndŵr in 1983, was received into the Gorsedd with the white robe at Caernarfon in 1979 and was given the "
    "Garmon prize as best actress of the year at the Anglesey Eisteddfod of 1983; after her seventieth birthday she became a more regular face on television, and on S4C she became well known as ‘Hannah Hallelujah’ in Minafon.",
    "Merch William Griffith (1873–1935), ysgrifennydd Pwyllgor Addysg Môn, a Mary (née Williams), y collwyd ei gŵr cyntaf, "
    "capten llong, mewn storm fisoedd cyn geni eu mab Thomas; cartref y teulu oedd Angorfa, Marian-glas, ac aeth y plant i "
    "ysgol Llanallgo; yn yr Hen Ysgol yn y pentref cynhelid cyngherddau, dramâu a chyfarfodydd cystadleuol, ac yno y "
    "gwelodd Elen ei drama gyntaf, The Hunchback of Notre Dame; roedd cerddoriaeth yn bwysig yn y cartref, lle prynodd y "
    "rhieni biano; actiodd Elen am ddeugain mlynedd yn Theatr Fach Llangefni, chwaraeodd ran Lady Grey yn y ffilm Owain "
    "Glyndŵr ar S4C yn 1983, fe’i derbyniwyd i’r Orsedd â’r wisg wen yng Nghaernarfon yn 1979 a chafodd wobr Garmon yn "
    "actores orau’r flwyddyn yn Eisteddfod Môn 1983; wedi ei phen-blwydd yn saith deg daeth yn wyneb mwy cyson ar y teledu, ac ar S4C daeth yn adnabyddus fel ‘Hannah Hallelujah’ yn Minafon."),
   "https://biography.wales/article/s11-JONE-ROG-1908")

_c("f7b-lewis-llan", ("Lewis, 1849", "Lewis, 1849"), "Llanrhychwyn – Llansawel, in A Topographical Dictionary of Wales",
   ("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), British History Online"),
   ("Llansantfraid-Glàn-Conway, otherwise Diserth: 1,286 inhabitants; in the Vale of Conwy, bounded west by the river, east by Llandrillo-yn-Rhôs and Llanelian-yn-Rhôs, south by Bettws-yn-Rhôs, Llangerniew and Eglwys-Bâch, and north by Eglwys-Rhôs and Llangystennin; the living a discharged rectory in the patronage of the Bishop of St Asaph, the tithes commuted for £366 5s 1d to the bishop, £273 12s 7d to the rector, £18 15s 6d to the parish clerk and £75 18s to the vicar of Llandrillo-yn-Rhôs, with a glebe of 17 acres worth £35 a year and a glebe-house; "
    "5,047 acres, chiefly arable, growing wheat and barley, with oak timber, and fine views from the higher ground; "
    "Hendre-waelod, an ancient mansion on the river bank, Plâs-ucha, once the home of a landowner named Holland, and "
    "Bryn-’steddvod, the family home of Archdeacon Hugh Chambres Jones; the village on the east bank, on the road from "
    "Abergele to Llanrwst; the church rebuilt in 1839, chiefly at the archdeacon’s cost, with old stained glass kept, and a "
    "coin of Canute found in the walls of the old church; chapels of the Calvinistic and Wesleyan Methodists, Baptists and "
    "Independents, two day schools and seven Sunday schools; a schoolroom built in 1773 on waste land called Brynrhŷs, and "
    "Thomas Roberts’s gift for teaching poor children until about 1813; a large cromlech in a wood near Bryn-y-Pobty, "
    "and there a saline spring and a chalybeate spring that leaves sulphur on the well. Under Llanrhychwyn: the Conwy is "
    "navigable from its mouth below Conwy up to Trefriw. Under Llansannan: the village at the head of the narrow vale of "
    "the Aled, which rises in Llyn Aled and forms cascades; the church dedicated to St Sannan, friend of the father of St "
    "Winifred; Dyffryn Aled, a mansion built by Mrs Yorke, opposite the old house that was for generations a seat of the Wynne family; 1,406 inhabitants and four yearly fairs.",
    "Llansanffraid Glan Conwy, neu Ddiserth: 1,286 o drigolion; yn Nyffryn Conwy, a’r afon yn ffin iddo i’r gorllewin, Llandrillo-yn-Rhos a Llanelian-yn-Rhos i’r dwyrain, Betws-yn-Rhos, Llangernyw ac Eglwys-bach i’r de, ac Eglwys-rhos a Llangystennin i’r gogledd; y fywoliaeth yn rheithoriaeth ryddedig yn nawdd Esgob Llanelwy, a’r degwm wedi’i gyfnewid am £366 5s 1c i’r esgob, £273 12s 7c i’r rheithor, £18 15s 6c i glerc y plwyf a £75 18s i ficer Llandrillo-yn-Rhos, gyda llain glebe o 17 erw gwerth £35 y flwyddyn a thŷ glebe; "
    "5,047 o erwau, tir âr gan mwyaf, yn tyfu gwenith a haidd, a choed derw, a golygfeydd braf o’r tir uchel; Hendre "
    "Waelod, plasty hynafol ar lan yr afon, Plas Ucha, cartref tirfeddiannwr o’r enw Holland gynt, a Bryn Eisteddfod, "
    "cartref teulu’r archddiacon Hugh Chambres Jones; y pentref ar y lan ddwyreiniol, ar y ffordd o Abergele i Lanrwst; "
    "ailadeiladwyd yr eglwys yn 1839, ar draul yr archddiacon gan mwyaf, gan gadw hen wydr lliw, a chafwyd darn arian Cnut "
    "ym muriau’r hen eglwys; capeli’r Methodistiaid Calfinaidd a Wesleaidd, y Bedyddwyr a’r Annibynwyr, dwy ysgol ddyddiol "
    "a saith ysgol Sul; ystafell ysgol a godwyd yn 1773 ar dir comin o’r enw Brynrhys, a rhodd Thomas Roberts i ddysgu "
    "plant tlawd hyd tua 1813; cromlech fawr mewn coedwig ger Bryn-y-Pobty, a ffynnon hallt a ffynnon haearn sy’n gadael "
    "sylffwr ar y ffynnon. Dan Lanrhychwyn: mae’r Conwy yn fordwyol o’i haber islaw Conwy hyd Drefriw. Dan Lansannan: y "
    "pentref ym mhen uchaf dyffryn cul Aled, sy’n tarddu yn Llyn Aled ac yn ffurfio rhaeadrau; yr eglwys wedi’i chysegru "
    "i Sant Sannan, cyfaill tad Santes Gwenfrewi; Dyffryn Aled, plasty a godwyd gan Mrs Yorke, gyferbyn â’r hen dŷ a fu am genedlaethau’n gartref i deulu Wynne; 1,406 o drigolion a phedair "
    "ffair y flwyddyn."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp85-98")

_c("f7b-lewis-llantarnam", ("Lewis, 1848", "Lewis, 1848"), "Llanvaches – Load, in A Topographical Dictionary of England",
   ("Samuel Lewis (ed.), A Topographical Dictionary of England (London, 1848), British History Online",
    "Samuel Lewis (gol.), A Topographical Dictionary of England (Llundain, 1848), British History Online"),
   ("Llanvihangel-Llantarnam (St Michael), a parish in the union of Newport, hundred of Usk, Monmouthshire, two miles "
    "from Caerleon, with 780 inhabitants; the living a perpetual curacy in the patronage of E. Blewitt; here was a "
    "Cistercian abbey, valued at the Dissolution at £71 3s 2d a year.",
    "Llanfihangel Llantarnam (Sant Mihangel), plwyf yn undeb Casnewydd, cantref Brynbuga, sir Fynwy, ddwy filltir o Gaerllion, "
    "â 780 o drigolion; y fywoliaeth yn guradiaeth barhaol yn nawdd E. Blewitt; yma bu abaty Sistersaidd, a brisiwyd adeg y "
    "Diddymu yn £71 3s 2c y flwyddyn."),
   "https://www.british-history.ac.uk/topographical-dict/england/pp124-126")

_c("f7b-grace-pnb", ("Grace’s Guide", "Grace’s Guide"), "Patent Nut and Bolt Co",
   ("Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History"),
   ("The Patent Nut and Bolt Company of Smethwick, founded in 1853 by Francis Watkins and Arthur Keen, became a joint-stock "
    "company in 1864 and that year took over Weston and Grice of West Bromwich and Cwmbran; in 1866 it was negotiating for "
    "the two blast furnaces of Roper and Co, where it already owned the forge; its 1869 advertisements list the Cwmbran "
    "Works, Newport, South Wales; its products won medals at the exhibitions of London 1862, Paris 1867, Vienna 1873, Philadelphia 1876, Paris 1878 and Sydney 1880; in 1900 Arthur Keen proposed joining with the Dowlais Iron Co and Guest and Co, to give "
    "the firm its own coal and iron, as Guest, Keen and Co.",
    "Daeth y Patent Nut and Bolt Company o Smethwick, a sefydlwyd yn 1853 gan Francis Watkins ac Arthur Keen, yn gwmni "
    "cyd-stoc yn 1864 a’r flwyddyn honno cymerodd Weston and Grice o West Bromwich a Chwmbrân drosodd; yn 1866 roedd yn "
    "bargeinio am ddwy ffwrnais chwyth Roper and Co, lle roedd eisoes yn berchen ar yr efail; rhestra’i hysbysebion yn 1869 "
    "y Cwmbran Works, Casnewydd, De Cymru; enillodd ei nwyddau fedalau yn arddangosfeydd Llundain 1862, Paris 1867, Fienna 1873, Philadelphia 1876, Paris 1878 a Sydney 1880; yn 1900 cynigiodd Arthur Keen uno â chwmni haearn Dowlais a Guest and Co, i roi "
    "i’r cwmni ei lo a’i haearn ei hun, dan yr enw Guest, Keen and Co."),
   "https://www.gracesguide.co.uk/Patent_Nut_and_Bolt_Co")

_c("f7b-tcpa-cwmbran", ("Town and Country Planning Association", "Town and Country Planning Association"), "Cwmbran",
   ("Town and Country Planning Association, New Towns", "Town and Country Planning Association, Trefi Newydd"),
   ("Cwmbran, the first New Town designated in Wales, followed Lewis Silkin’s proposals of 1948 for two Welsh New Towns; it "
    "took in existing housing and industry, hemmed in by railways and a canal, and was unusual in being built to give "
    "homes, not jobs, to people already working in local industry who travelled in from the valleys; about 12,000 people "
    "lived in the area at designation and the intended population was 55,000; the Development Corporation was wound up on "
    "31 March 1988; Cwmbran is today the largest settlement in Torfaen, with 48,535 people in 20,495 households in 2011, "
    "and its planners count it successful and popular.",
    "Cwmbrân, y Dref Newydd gyntaf i’w dynodi yng Nghymru, oedd ffrwyth cynigion Lewis Silkin yn 1948 am ddwy Dref Newydd "
    "yng Nghymru; cymerodd i mewn dai a diwydiant oedd yno eisoes, a rheilffyrdd a chamlas o’i hamgylch, ac roedd yn "
    "anarferol am iddi gael ei chodi i roi cartrefi, nid gwaith, i bobl oedd eisoes yn gweithio yn y diwydiant lleol ac yn "
    "teithio yno o’r cymoedd; roedd tua 12,000 yn byw yn yr ardal adeg ei dynodi a’r nod oedd 55,000; dirwynwyd y "
    "Gorfforaeth Ddatblygu i ben ar 31 Mawrth 1988; Cwmbrân heddiw yw anheddiad mwyaf Torfaen, â 48,535 o bobl mewn 20,495 "
    "o aelwydydd yn 2011, a’i chynllunwyr yn ei chyfrif yn llwyddiannus a phoblogaidd."),
   "https://www.tcpa.org.uk/cwmbran")

_c("f7b-lfc-rush", ("Liverpool FC", "Liverpool FC"), "Past players: Ian Rush",
   ("Liverpool Football Club, official website", "Clwb Pêl-droed Lerpwl, gwefan swyddogol"),
   ("Simply the greatest goalscorer in Anfield history, with 346 goals in 660 appearances, a record that could stand for eternity; quick, agile, very fit and hard-working, good in the air and capable of the spectacular, the first line of defence "
    "with his ceaseless running; his partnership with Kenny Dalglish arguably the finest Liverpool supporters have seen; "
    "nine games and no goals in his first season, but Bob Paisley would not sell him; 31 goals in 1982–83; 40 goals in "
    "1986–87 before his move to Juventus, which left the Kop heartbroken, and back at Liverpool a year later; two goals beat Everton again in the 1989 FA "
    "Cup final; his fifth title in 1990; a goal in the 2–0 win over Sunderland in the 1992 FA Cup final, his fifth in "
    "finals; in October 1992 at Old Trafford he passed Roger Hunt as Liverpool’s record scorer; made captain by Graeme "
    "Souness, he lifted the League Cup in 1995, his fifth; he helped to bring on Robbie Fowler, scored his 346th and last "
    "Liverpool goal against Manchester City in May 1996, and left for Leeds United.",
    "Yn syml y sgoriwr gorau yn hanes Anfield, â 346 gôl mewn 660 gêm, record a allai sefyll am byth; cyflym, heini, ffit iawn a gweithgar, yn gryf yn yr awyr ac yn gallu’r syfrdanol, y llinell amddiffyn gyntaf gyda’i "
    "redeg di-baid; ei bartneriaeth â Kenny Dalglish efallai’r orau a welodd cefnogwyr Lerpwl; naw gêm a dim gôl yn ei "
    "dymor cyntaf, ond ni fynnai Bob Paisley ei werthu; 31 gôl yn 1982–83; 40 gôl yn 1986–87 cyn symud i Juventus, a dorrodd galon y Kop, ac yn ôl "
    "yn Lerpwl flwyddyn wedyn; curodd dwy gôl Everton eto yn rownd derfynol Cwpan FA 1989; ei bumed bencampwriaeth yn 1990; "
    "gôl yn y fuddugoliaeth 2–0 dros Sunderland yn rownd derfynol 1992, ei bumed mewn rowndiau terfynol; ym mis Hydref "
    "1992 yn Old Trafford pasiodd Roger Hunt yn brif sgoriwr Lerpwl; yn gapten dan Graeme Souness, cododd Gwpan y Gynghrair "
    "yn 1995, ei bumed; helpodd i feithrin Robbie Fowler, sgoriodd ei 346fed gôl a’i olaf i Lerpwl yn erbyn Manchester City "
    "ym mis Mai 1996, ac aeth i Leeds United."),
   "https://www.liverpoolfc.com/info/ian-rush")


ADD["person:william-salesbury"] = dict(
    en=[
        "## The Old Testament that had to wait",
        "That great debt was owed for a reason. Salesbury did not finish the New Testament of 1567 alone: Thomas Huet, precentor of St Davids, put the Book of Revelation into Welsh, and Bishop Richard Davies translated 1 Timothy, Hebrews, James and the two letters of Peter.[[cite:f7b-dwb-salesbury]] The two friends then probably began on the Old Testament. The work stopped, and Sir John Wynn of Gwydir wrote that they had disagreed about the meaning and the root of a single word. So Wales waited twenty years more, until William Morgan gave it the whole Bible in 1588.[[cite:f7b-dwb-salesbury]]",
        "## A scholar to the end",
        "Salesbury’s mind never rested. In 1552 he put a Latin book on rhetoric, the old art of fine and persuasive speaking, into Welsh, though he never published it, and in his last years came the herbal.[[cite:f7b-dwb-salesbury]] Sir John Wynn and others thought that he lived on almost to the end of the century, but it is all but certain that he died about 1584.[[cite:f7b-dwb-salesbury]] He had been born at Llansannan, in the hills of Denbighshire, and from that small parish he gave his whole nation, in its own tongue, its first printed scriptures.[[cite:f7b-dwb-salesbury]]",
    ],
    cy=[
        "## Yr Hen Destament a fu’n rhaid aros amdano",
        "Roedd rheswm dros y ddyled fawr honno. Nid ar ei ben ei hun y gorffennodd Salesbury Destament Newydd 1567: Thomas Huet, cantor Tyddewi, a roddodd Lyfr y Datguddiad yn Gymraeg, a’r Esgob Richard Davies a gyfieithodd 1 Timotheus, yr Hebreaid, Iago a dau lythyr Pedr.[[cite:f7b-dwb-salesbury]] Mae’n debyg i’r ddau gyfaill wedyn ddechrau ar yr Hen Destament. Peidiodd y gwaith, ac ysgrifennodd Syr John Wynn o Wydir eu bod wedi anghytuno ynghylch ystyr a tharddiad un gair. Felly bu’n rhaid i Gymru aros ugain mlynedd arall, nes i William Morgan roi’r Beibl cyfan iddi yn 1588.[[cite:f7b-dwb-salesbury]]",
        "## Ysgolhaig hyd y diwedd",
        "Ni orffwysodd meddwl Salesbury erioed. Yn 1552 rhoddodd lyfr Lladin ar rethreg, yr hen gelfyddyd o lefaru’n gain ac yn argyhoeddiadol, yn Gymraeg, er na chyhoeddodd mohono, ac yn ei flynyddoedd olaf daeth y llysieulyfr.[[cite:f7b-dwb-salesbury]] Tybiai Syr John Wynn ac eraill iddo fyw bron hyd ddiwedd y ganrif, ond mae bron yn sicr iddo farw tua 1584.[[cite:f7b-dwb-salesbury]] Yn Llansannan y’i ganed, ym mryniau sir Ddinbych, ac o’r plwyf bychan hwnnw rhoddodd i’w genedl gyfan, yn ei hiaith ei hun, ei hysgrythurau printiedig cyntaf.[[cite:f7b-dwb-salesbury]]",
    ],
)

ADD["person:ifan-ab-owen-edwards"] = dict(
    en=[
        "## The pen of the Urdd",
        "Like his father before him, Sir Ifan built with the written word as well as with camps and clubs. For six years Cymru’r Plant carried Cronicl yr Urdd as an extra part, and in 1931 he began Y Capten, a magazine for older boys and girls. With E. Tegla Davies he wrote Llyfr y bobl bach, a book for little children, in 1924, and he told the movement’s own story in Yr Urdd 1922–43. In 1961 he looked back on his life in a short book of memories, Clych atgof.[[cite:f7b-dwb-ifan]]",
        "## From Neuadd Wen to Bryneithin",
        "His home followed his work. He married Eirys Phillips on 18 July 1923, and they lived at Neuadd Wen in Llanuwchllyn until 1930, then at Aberystwyth, close to the college and the Urdd’s offices.[[cite:f7b-dwb-ifan]] In 1949 the Urdd opened Pantyfedwen, at Borth, as a centre where thousands of young people and grown-ups came for courses of every kind. He served too as a magistrate from 1941 to 1958, and it was at Bryneithin, his house in Aberystwyth, that he died in 1970, with the movement he had begun in a single letter grown to serve all Wales.[[cite:f7b-dwb-ifan]]",
    ],
    cy=[
        "## Pin ysgrifennu’r Urdd",
        "Fel ei dad o’i flaen, adeiladodd Syr Ifan â’r gair ysgrifenedig yn ogystal ag â gwersylloedd a chlybiau. Am chwe blynedd cariodd Cymru’r Plant Cronicl yr Urdd yn rhan ychwanegol, ac yn 1931 dechreuodd Y Capten, cylchgrawn i fechgyn a merched hŷn. Gydag E. Tegla Davies ysgrifennodd Llyfr y bobl bach, llyfr i blant bychain, yn 1924, ac adroddodd hanes y mudiad ei hun yn Yr Urdd 1922–43. Yn 1961 edrychodd yn ôl ar ei fywyd mewn llyfr byr o atgofion, Clych atgof.[[cite:f7b-dwb-ifan]]",
        "## O Neuadd Wen i Fryneithin",
        "Dilynodd ei gartref ei waith. Priododd Eirys Phillips ar 18 Gorffennaf 1923, a buont yn byw yn Neuadd Wen, Llanuwchllyn, hyd 1930, ac wedyn yn Aberystwyth, yn agos at y coleg a swyddfeydd yr Urdd.[[cite:f7b-dwb-ifan]] Yn 1949 agorodd yr Urdd Bantyfedwen, yn y Borth, yn ganolfan lle daeth miloedd o bobl ifanc ac oedolion i gyrsiau o bob math. Bu hefyd yn ynad heddwch o 1941 hyd 1958, ac ym Mryneithin, ei dŷ yn Aberystwyth, y bu farw yn 1970, a’r mudiad a ddechreuodd mewn un llythyr wedi tyfu i wasanaethu Cymru gyfan.[[cite:f7b-dwb-ifan]]",
    ],
)

ADD["book:llandaf"] = dict(
    en=[
        "## The first state of the church",
        "Open Evans’s printed text, and the book does not begin with Bishop Urban or his quarrels at all. It begins far further back, with the coming of the faith to the Britons. In the year AD 156, it says, Lucius, King of the Britons, sent two messengers, Elfan and Medwy, to Eleutherius, the twelfth pope. The pope gave thanks that a people heathen since Brutus first settled the island should so long for the faith. Elfan was made a bishop and Medwy a teacher, and through their preaching Lucius and the nobles of all Britain were baptised.[[cite:lr2-llandaf-lucius]]",
        "The faith was kept, the book goes on, until Germanus and Lupus came to Britain, and they made Dyfrig archbishop, with his see at Llandaf.[[cite:lr2-llandaf-lucius]] So from its first page the Book of Llandaf sets its church in a line that runs back, without a break, to the first Christian king of the Britons.",
        "## Dyfrig, Teilo and Euddogwy",
        "From Lucius the book passes to the three saints of its church, and to each it gives a Life. The Life of Dyfrig in the Book of Llandaf is the earliest of the three Lives of that saint. It makes him the grandson of Pepiau, king of Ergyng, born at Madley, west of Hereford, a great teacher who founded the monastery of Hentland on the Wye, where disciples came to him from far and wide, and then Moccas.[[cite:ps-dyfrig]] Among the grants of his time is one by King Pebiau son of Erb, who gave the manor of Garthbenni ‘to God, and Dubricius, Archbishop of the see of Llandaff’.[[cite:sp-custennin-gorneu-llandaf]]",
        "Teilo, the second saint, went to learn the hard places of scripture from a famous teacher named Paulinus, and there he had for a companion St David, to whom he was bound by so much love that the two were of one mind in all they did.[[cite:sp-peulin-teilo]] When Teilo died, his Life says, three churches claimed his body: Penally, where his fathers lay, Llandeilo Fawr, where he had lived and ended his days by the Tywi, and Llandaf, his see. They fasted and prayed through the night, and in the morning they found three bodies, alike in size and in the beauty of the face, so that each church carried one home.[[cite:t3b-teilo-threebodies]]",
        "The charters keep the kings beside the saints. About AD 577, when the Saxons crossed the Wye and marched towards Abergavenny, Iddon son of Ynyr, king of Gwent, barred their way at what is now Llantilio Crossenny. Teilo went with him to bless his men and watched the fight from the little hill where the White Castle now stands; Iddon won the day, and in thanks he gave the saint the land about the hill, where Teilo built a church.[[cite:b3a-lbs-teilo]]",
        "## Elgar of Bardsey and the return of Dyfrig",
        "The book’s first chapter tells of a later holy man, and through him it explains how Llandaf came to hold Dyfrig once more. Elgar was born in Devon and carried off as a child to Ireland, where he lived as a slave. Set free at last, he became a sailor, was shipwrecked on Bardsey, ‘the Rome of Britain’, where twenty thousand saints were said to lie buried, and stayed there as a hermit.[[cite:sp-elgar-llandaf]]",
        "Dyfrig himself lay buried on that holy island, and about 1120 Bishop Urban, a Welshman, brought his remains from Bardsey to Llandaf.[[cite:t3c-llandaff-history]] That same year Urban began to rebuild his cathedral on a far greater scale, and the first church of his building was finished about 1170.[[cite:g04-cadw-llandaf]] The book, the relics and the new stone church were all parts of one great work: to show that Llandaf was the church of Dyfrig and Teilo, and to keep what was theirs.",
        "## The Book of St Chad",
        "Llandaf once held an even older book than its own. The gospel book now called the Book of St Chad, kept at Lichfield, has in its margins notes showing that in the ninth century Teilo was still honoured in south Wales as the founder of a monastery, almost certainly Llandeilo Fawr.[[cite:ps-teilo]] Its text is the Old Latin gospels as they stood before Jerome’s Vulgate took its settled form, and it was at Lichfield by the time of Bishop Wynsi, between 974 and 992. Gwenogvryn Evans, who printed its margins, thought it might be the very gospel book on which the kings of Gwent and Morgannwg swore their solemn oaths in the ninth century.[[cite:bk3b-evans-llandav]] If he was right, the kings who stand at the head of the Llandaf charters once laid their hands on it, and the two books together carry the story of their church from the first Christian king of the Britons to Urban’s day.",
    ],
    cy=[
        "## Cyflwr cyntaf yr eglwys",
        "Agorwch destun printiedig Evans, ac nid â’r Esgob Urban na’i ymrafaelion y mae’r llyfr yn dechrau o gwbl. Mae’n dechrau ymhell ynghynt, gyda dyfodiad y ffydd at y Brythoniaid. Yn y flwyddyn 156 OC, meddai, anfonodd Lles, Brenin y Brythoniaid, ddau gennad, Elfan a Medwy, at Eleutherius, y deuddegfed pab. Diolchodd y pab fod pobl a fu’n baganiaid er pan ymsefydlodd Brutus gyntaf ar yr ynys yn dyheu cymaint am y ffydd. Gwnaed Elfan yn esgob a Medwy yn athro, a thrwy eu pregethu bedyddiwyd Lles a phendefigion Prydain gyfan.[[cite:lr2-llandaf-lucius]]",
        "Cadwyd y ffydd, medd y llyfr wedyn, nes i Garmon a Lupus ddod i Brydain, a gwnaethant Ddyfrig yn archesgob, a’i esgobaeth yn Llandaf.[[cite:lr2-llandaf-lucius]] Felly o’i dudalen gyntaf mae Llyfr Llandaf yn gosod ei eglwys mewn llinach sy’n rhedeg yn ôl, heb fwlch, at frenin Cristnogol cyntaf y Brythoniaid.",
        "## Dyfrig, Teilo ac Euddogwy",
        "O Les mae’r llyfr yn symud at dri sant ei eglwys, a rhydd Fuchedd i bob un. Buchedd Dyfrig yn Llyfr Llandaf yw’r gynharaf o dair Buchedd y sant hwnnw. Mae’n ei wneud yn ŵyr i Bebiau, brenin Ergyng, wedi’i eni ym Madle, i’r gorllewin o Henffordd, yn athro mawr a sefydlodd fynachlog Henllan ar Wy, lle daeth disgyblion ato o bell ac agos, ac wedyn Mochros.[[cite:ps-dyfrig]] Ymhlith rhoddion ei gyfnod mae un gan y Brenin Pebiau fab Erb, a roddodd faenor Garthbenni ‘i Dduw, ac i Ddyfrig, Archesgob esgobaeth Llandaf’.[[cite:sp-custennin-gorneu-llandaf]]",
        "Aeth Teilo, yr ail sant, i ddysgu mannau anodd yr ysgrythur gan athro enwog o’r enw Peulin, ac yno cafodd yn gydymaith Dewi Sant, a’r fath gariad rhyngddynt nes eu bod o’r un meddwl ym mhopeth a wnaent.[[cite:sp-peulin-teilo]] Pan fu farw Teilo, medd ei Fuchedd, hawliodd tair eglwys ei gorff: Penalun, lle gorweddai ei dadau, Llandeilo Fawr, lle bu’n byw ac y gorffennodd ei ddyddiau ar lan Tywi, a Llandaf, ei esgobaeth. Ymprydiasant a gweddïo drwy’r nos, ac yn y bore cawsant dri chorff, yr un faint a’r un mor deg eu gwedd, fel y cludodd pob eglwys un adref.[[cite:t3b-teilo-threebodies]]",
        "Mae’r siarteri’n cadw’r brenhinoedd ochr yn ochr â’r saint. Tua 577 OC, pan groesodd y Saeson afon Gwy a gorymdeithio tua’r Fenni, safodd Iddon fab Ynyr, brenin Gwent, yn eu ffordd yn y fan a elwir heddiw Llandeilo Gresynni. Aeth Teilo gydag ef i fendithio’i wŷr a gwyliodd y frwydr o’r bryn bach lle saif y Castell Gwyn heddiw; enillodd Iddon y dydd, ac i ddiolch rhoddodd i’r sant y tir o amgylch y bryn, lle cododd Teilo eglwys.[[cite:b3a-lbs-teilo]]",
        "## Elgar o Enlli a dychweliad Dyfrig",
        "Mae pennod gyntaf y llyfr yn sôn am ŵr sanctaidd diweddarach, a thrwyddo mae’n egluro sut y daeth Dyfrig yn ôl i Landaf. Ganed Elgar yn Nyfnaint a’i gipio’n blentyn i Iwerddon, lle bu’n gaethwas. Wedi ei ryddhau o’r diwedd aeth yn llongwr, drylliwyd ef ar Ynys Enlli, ‘Rhufain Prydain’, lle dywedid bod ugain mil o saint wedi’u claddu, ac arhosodd yno’n feudwy.[[cite:sp-elgar-llandaf]]",
        "Ar yr ynys sanctaidd honno y gorweddai Dyfrig ei hun, a thua 1120 daeth yr Esgob Urban, Cymro, â’i weddillion o Enlli i Landaf.[[cite:t3c-llandaff-history]] Yr un flwyddyn dechreuodd Urban ailgodi ei eglwys gadeiriol ar raddfa lawer mwy, a gorffennwyd yr eglwys gyntaf o’i waith tua 1170.[[cite:g04-cadw-llandaf]] Rhannau o’r un gwaith mawr oedd y llyfr, y creiriau a’r eglwys garreg newydd: dangos mai eglwys Dyfrig a Theilo oedd Llandaf, a chadw’r hyn oedd yn eiddo iddynt.",
        "## Llyfr Sant Chad",
        "Bu gan Landaf unwaith lyfr hŷn hyd yn oed na’i lyfr ei hun. Mae ymylon yr efengylau a elwir heddiw yn Llyfr Sant Chad, a gedwir yng Nghaerlwytgoed, yn dangos bod Teilo yn y nawfed ganrif yn dal i gael ei anrhydeddu yn ne Cymru fel sylfaenydd mynachlog, Llandeilo Fawr bron yn sicr.[[cite:ps-teilo]] Ei destun yw’r hen efengylau Lladin fel yr oeddent cyn i Fwlgat Jerôm gael ei ffurf sefydlog, ac roedd yng Nghaerlwytgoed erbyn dyddiau’r Esgob Wynsi, rhwng 974 a 992. Tybiai Gwenogvryn Evans, a brintiodd ei ymylon, mai hwn efallai oedd yr union lyfr efengylau y tyngodd brenhinoedd Gwent a Morgannwg eu llwon difrifol arno yn y nawfed ganrif.[[cite:bk3b-evans-llandav]] Os oedd yn iawn, gosododd y brenhinoedd sy’n sefyll ar ben siarteri Llandaf eu dwylo arno unwaith, ac mae’r ddau lyfr gyda’i gilydd yn cario hanes eu heglwys o frenin Cristnogol cyntaf y Brythoniaid hyd ddyddiau Urban.",
    ],
)

ADD["town:town-llansanffraid-glan-conwy"] = dict(
    en=[
        "## The parish of Diserth",
        "Ffraid’s church gave the parish its name, but the place had another name too. When Samuel Lewis described it in 1849, he called it Llansantfraid Glan Conway, ‘otherwise Diserth’, a parish of 1,286 people (from the census of 1841) in the pleasant Vale of Conwy, with the river as its western bound.[[cite:f7b-lewis-llan]] It covered some 5,047 acres, most of it ploughland. The farmers grew wheat and barley, the woods were chiefly of oak, and from the higher ground there was a fine view out to sea.[[cite:f7b-lewis-llan]]",
        "The village stood, as it stands now, on the east bank of the river, on the road from Abergele to Llanrwst.[[cite:f7b-lewis-llan]] The Conwy beside it was a working river: ships could sail up it from its mouth below Conwy as far as Trefriw, higher up the valley.[[cite:f7b-lewis-llan]]",
        "Its neighbours ring it round. To the east lay Llandrillo-yn-Rhos and Llanelian-yn-Rhos, to the south Betws-yn-Rhos, Llangernyw and Eglwys-bach, and to the north Eglwys-rhos and Llangystennin, so that the parish filled the hilly ground between the river and the uplands of Rhos.[[cite:f7b-lewis-llan]]",
        "## The living of St Ffraid",
        "The church was served by a rector, and the Bishop of St Asaph chose who he should be.[[cite:f7b-lewis-llan]] Like every parish, it was paid for by tithes, a tenth of the produce of the land, and by 1849 these had been turned into fixed payments of money. The bishop took £366 5s 1d, the rector £273 12s 7d, the parish clerk £18 15s 6d, and the vicar of Llandrillo-yn-Rhos £75 18s. The rector also had a glebe, his own farmland of some seventeen acres worth £35 a year, and a house to go with it.[[cite:f7b-lewis-llan]] So the farms of the parish, with their wheat and barley and their oak woods, kept its church and its clergy, as they had done for many centuries before.",
        "## Old houses of the vale",
        "Besides the rectory, three houses stood out in the parish. Hendre Waelod, an ancient family mansion, looked over the Conwy from its bank. Plas Ucha, another fine old house, had once been the home of a landowner named Holland, and by Lewis’s day a farmer lived there. Bryn Eisteddfod was the family home of the Venerable Hugh Chambres Jones, Archdeacon of Essex.[[cite:f7b-lewis-llan]]",
        "It was the archdeacon who paid for most of the new church of 1839, a neat, plain building in the Norman style, in which the old stained glass was kept. When the walls of the old church came down, a coin of King Cnut was found in them, a sign of how long people had worshipped on this spot.[[cite:f7b-lewis-llan]]",
        "## Chapels and schools",
        "Beside the church, the parish of 1849 had chapels for the Calvinistic Methodists, the Wesleyan Methodists, the Baptists and the Independents, two day schools and no fewer than seven Sunday schools.[[cite:f7b-lewis-llan]] Learning had deep roots here, and the people of the parish valued it. In 1773 a schoolroom was built with gifts from several people on a piece of open land called Brynrhys, and a Mr Thomas Roberts gave a small sum whose interest paid for the teaching of poor children until about 1813.[[cite:f7b-lewis-llan]]",
        "## The cromlech and the springs",
        "Older than any of this were the stones and the waters. In a wood near Bryn-y-Pobty stood a large cromlech, a stone burial chamber, then still whole. In the farmyard there rose a strong spring of salty water, and only a few feet from it a second spring, rich in iron, that left a crust of sulphur on the sides of its well.[[cite:f7b-lewis-llan]] So the parish keeps every age of its past close together: the cromlech of its first farmers, the coin of Cnut, the glass of the old church, and the river where, the people of the valley said, Ffraid threw her rushes and made the fish that still carry her name.",
    ],
    cy=[
        "## Plwyf Diserth",
        "Eglwys Ffraid a roddodd ei enw i’r plwyf, ond roedd enw arall ar y lle hefyd. Pan ddisgrifiodd Samuel Lewis ef yn 1849, galwodd ef yn Llansantfraid Glan Conway, ‘neu Ddiserth’, plwyf o 1,286 o bobl (yn ôl cyfrifiad 1841) yn Nyffryn Conwy hyfryd, a’r afon yn ffin iddo i’r gorllewin.[[cite:f7b-lewis-llan]] Ymestynnai dros ryw 5,047 o erwau, y rhan fwyaf yn dir âr. Tyfai’r ffermwyr wenith a haidd, derw oedd y coed gan mwyaf, ac o’r tir uchel roedd golygfa braf allan i’r môr.[[cite:f7b-lewis-llan]]",
        "Safai’r pentref, fel y saif heddiw, ar lan ddwyreiniol yr afon, ar y ffordd o Abergele i Lanrwst.[[cite:f7b-lewis-llan]] Afon waith oedd y Conwy wrth ei ymyl: gallai llongau hwylio i fyny o’i haber islaw Conwy hyd at Drefriw, yn uwch i fyny’r dyffryn.[[cite:f7b-lewis-llan]]",
        "Mae ei gymdogion yn gylch o’i amgylch. I’r dwyrain roedd Llandrillo-yn-Rhos a Llanelian-yn-Rhos, i’r de Betws-yn-Rhos, Llangernyw ac Eglwys-bach, ac i’r gogledd Eglwys-rhos a Llangystennin, fel bod y plwyf yn llenwi’r tir bryniog rhwng yr afon ac ucheldir Rhos.[[cite:f7b-lewis-llan]]",
        "## Bywoliaeth Sant Ffraid",
        "Rheithor a wasanaethai’r eglwys, ac Esgob Llanelwy a ddewisai pwy fyddai.[[cite:f7b-lewis-llan]] Fel pob plwyf, telid amdani gan y degwm, degfed ran o gynnyrch y tir, ac erbyn 1849 roedd hwnnw wedi’i droi’n daliadau sefydlog o arian. Cymerai’r esgob £366 5s 1c, y rheithor £273 12s 7c, clerc y plwyf £18 15s 6c, a ficer Llandrillo-yn-Rhos £75 18s. Roedd gan y rheithor hefyd glebe, ei dir fferm ei hun o ryw ddwy erw ar bymtheg gwerth £35 y flwyddyn, a thŷ gydag ef.[[cite:f7b-lewis-llan]] Felly roedd ffermydd y plwyf, â’u gwenith a’u haidd a’u coedwigoedd derw, yn cynnal ei eglwys a’i glerigwyr, fel y gwnaethent am ganrifoedd lawer cynt.",
        "## Hen dai’r dyffryn",
        "Ar wahân i’r rheithordy, roedd tri thŷ amlwg yn y plwyf. Edrychai Hendre Waelod, hen blasty teuluol, dros y Conwy o’i glan. Bu Plas Ucha, hen dŷ braf arall, unwaith yn gartref i dirfeddiannwr o’r enw Holland, ac erbyn dyddiau Lewis ffermwr oedd yn byw yno. Bryn Eisteddfod oedd cartref teulu’r Hybarch Hugh Chambres Jones, Archddiacon Essex.[[cite:f7b-lewis-llan]]",
        "Yr archddiacon a dalodd am y rhan fwyaf o eglwys newydd 1839, adeilad taclus, plaen yn null y Normaniaid, lle cadwyd yr hen wydr lliw. Pan dynnwyd muriau’r hen eglwys i lawr, cafwyd ynddynt ddarn arian o eiddo’r Brenin Cnut, arwydd o ba mor hir y bu pobl yn addoli yn y fan hon.[[cite:f7b-lewis-llan]]",
        "## Capeli ac ysgolion",
        "Yn ogystal â’r eglwys, roedd gan blwyf 1849 gapeli i’r Methodistiaid Calfinaidd, y Methodistiaid Wesleaidd, y Bedyddwyr a’r Annibynwyr, dwy ysgol ddyddiol a dim llai na saith ysgol Sul.[[cite:f7b-lewis-llan]] Roedd gwreiddiau dwfn i ddysg yma, a phobl y plwyf yn ei thrysori. Yn 1773 codwyd ystafell ysgol â rhoddion sawl un ar ddarn o dir agored o’r enw Brynrhys, a rhoddodd un Thomas Roberts swm bach y talai ei log am ddysgu plant tlawd hyd tua 1813.[[cite:f7b-lewis-llan]]",
        "## Y gromlech a’r ffynhonnau",
        "Hŷn na hyn oll oedd y meini a’r dyfroedd. Mewn coedwig ger Bryn-y-Pobty safai cromlech fawr, siambr gladdu o gerrig, yn gyfan bryd hynny. Yn y buarth yno codai ffynnon gref o ddŵr hallt, a dim ond ychydig droedfeddi oddi wrthi ail ffynnon, yn llawn haearn, a adawai gramen o sylffwr ar furiau ei ffynnon.[[cite:f7b-lewis-llan]] Felly mae’r plwyf yn cadw pob oes o’i orffennol yn agos at ei gilydd: cromlech ei ffermwyr cyntaf, darn arian Cnut, gwydr yr hen eglwys, a’r afon lle, meddai pobl y dyffryn, y taflodd Ffraid ei brwyn a gwneud y pysgod sy’n dal i gario’i henw.",
    ],
)

ADD["person:isaac-carter"] = dict(
    en=[
        "## Before the press came to Wales",
        "To see why Carter’s press mattered so much, it helps to go back to the first Welsh book of all. That was Yny lhyvyr hwnn, by Sir John Price of Brecon, and it was printed not in Wales but in London, by Edward Whitchurch, in 1546. It held the alphabet, a guide to reading Welsh, a calendar, the Creed and the Lord’s Prayer.[[cite:g49-pcw-ylh]]",
        "For the next century and a half, Welsh books were still printed across the border. In Carter’s own day the almanacs of John Rhydderch came out year after year, nearly all of them from Shrewsbury, from the one for 1715 onwards.[[cite:q5-dwb-rhydderch]] Shrewsbury too printed Morgan Llwyd’s Llyfr y Tri Aderyn in 1714, for Nicholas Thomas and Lewis Thomas, a travelling bookseller of Llangrannog.[[cite:q5-dwb-nthomas]]",
        "## The friends of Newcastle Emlyn",
        "Carter did not set up his press alone. Nicholas Thomas belonged to a group of men, most of them from around Newcastle Emlyn, who longed to see Welsh books printed and spread among the people. Together they persuaded Isaac Carter to start printing at Trefhedyn, and they stood by him in the first years.[[cite:q5-dwb-nthomas]]",
        "One of that circle was the poet Alban Thomas, born at Rhos in Blaen-porth and later curate of Blaen-porth and Tremain. He was a leading figure in the revival of letters around Newcastle Emlyn, and his song of scorn to Old Master Tobacco was one of the two ballads with which Carter’s press began in 1718.[[cite:k7-alban-dwb]] He also put into Welsh Dwysfawr Rym Buchedd Grefyddol, which Carter printed in 1722, and Llythyr Bugeilaidd, which Carter printed at Carmarthen in 1729. His son, also called Alban Thomas, became a physician and librarian of the Ashmolean Museum at Oxford, and in 1719 he gathered subscribers for Moses Williams’s planned collection of the early writings of Wales.[[cite:k7-alban-dwb]] Alban Thomas the father wrote poems in both the free and the strict metres, and they survive in the manuscripts.[[cite:k7-alban-dwb]]",
        "## The borough of Adpar",
        "The spot the friends chose was no mere village. Adpar, Samuel Lewis wrote, had once been a borough in its own right, governed by a portreeve, a recorder and two bailiffs, and it joined with Cardigan and other towns of the county in sending a member to Parliament. It lies on the north bank of the Teifi, joined to Newcastle Emlyn by a stone bridge, ‘the two places forming one town’.[[cite:g12-lewis-atpar]] From one side of that bridge to the other, books and buyers could pass with ease.",
        "## Carmarthen, town of printers",
        "When Carter moved to Carmarthen, he found a friend already at work there. Nicholas Thomas, who had been learning the printer’s craft at Shrewsbury in 1718, set up his own press at Carmarthen in 1721, the first in that town. It was there, with John Williams, that he printed John Rhydderch’s almanac for 1734, and so one of the great Shrewsbury series came home to Wales.[[cite:q5-dwb-nthomas]] Rhydderch himself had come down to Carmarthen by the end of 1733 to see it done.[[cite:q5-dwb-rhydderch]] Wales, which had once sent its books away to be printed, now printed them in its own towns.",
        "The two pioneers ended their days together. Nicholas Thomas was buried at St Peter’s, Carmarthen, on 30 June 1741, less than two months after Carter was laid to rest in the same church.[[cite:q5-dwb-nthomas]] Their work went on. In 1760 Rhys Thomas, one of the best Welsh printers of the century, set up at Carmarthen, and he later printed at Llandovery and Cowbridge. At Cowbridge, for some twenty years, he worked with the scholar John Walters, whose great English and Welsh dictionary came out in parts from 1770 to 1783.[[cite:q5-dwb-rthomas]] The press that Isaac Carter first brought to the bank of the Teifi in 1718 had become a lasting craft of Wales.",
    ],
    cy=[
        "## Cyn i’r wasg ddod i Gymru",
        "I weld pam roedd gwasg Carter mor bwysig, rhaid mynd yn ôl at y llyfr Cymraeg cyntaf oll. Hwnnw oedd Yny lhyvyr hwnn, gan Syr John Prys o Aberhonddu, ac fe’i printiwyd nid yng Nghymru ond yn Llundain, gan Edward Whitchurch, yn 1546. Roedd ynddo’r wyddor, cyfarwyddyd i ddarllen Cymraeg, calendr, y Credo a Gweddi’r Arglwydd.[[cite:g49-pcw-ylh]]",
        "Am ganrif a hanner wedyn, dros y ffin y printid llyfrau Cymraeg o hyd. Yn nyddiau Carter ei hun deuai almanaciau John Rhydderch allan flwyddyn ar ôl blwyddyn, bron bob un o’r Amwythig, o’r un am 1715 ymlaen.[[cite:q5-dwb-rhydderch]] Yn yr Amwythig hefyd y printiwyd Llyfr y Tri Aderyn Morgan Llwyd yn 1714, i Nicholas Thomas a Lewis Thomas, llyfrwerthwr teithiol o Langrannog.[[cite:q5-dwb-nthomas]]",
        "## Cyfeillion Castellnewydd Emlyn",
        "Nid ar ei ben ei hun y sefydlodd Carter ei wasg. Roedd Nicholas Thomas yn un o gylch o ddynion, y rhan fwyaf o gylch Castellnewydd Emlyn, a ddyheai am weld llyfrau Cymraeg yn cael eu printio a’u lledaenu ymhlith y bobl. Gyda’i gilydd darbwyllasant Isaac Carter i ddechrau printio yn Nhrefhedyn, a safasant gydag ef yn y blynyddoedd cyntaf.[[cite:q5-dwb-nthomas]]",
        "Un o’r cylch hwnnw oedd y bardd Alban Thomas, a aned yn y Rhos ym Mlaen-porth ac a fu wedyn yn gurad Blaen-porth a Thremain. Roedd yn ffigwr blaenllaw yn adfywiad llên ardal Castellnewydd Emlyn, a’i gân o senn i’w hen feistr tybaco oedd un o’r ddwy faled y dechreuodd gwasg Carter â hwy yn 1718.[[cite:k7-alban-dwb]] Rhoddodd hefyd yn Gymraeg Dwysfawr Rym Buchedd Grefyddol, a brintiodd Carter yn 1722, a Llythyr Bugeilaidd, a brintiodd Carter yng Nghaerfyrddin yn 1729. Daeth ei fab, Alban Thomas yntau, yn feddyg ac yn llyfrgellydd Amgueddfa Ashmole yn Rhydychen, ac yn 1719 casglodd danysgrifwyr i gasgliad arfaethedig Moses Williams o hen ysgrifeniadau Cymru.[[cite:k7-alban-dwb]] Canodd Alban Thomas y tad gerddi yn y mesurau rhydd a chaeth, ac maent ar glawr yn y llawysgrifau.[[cite:k7-alban-dwb]]",
        "## Bwrdeistref Atpar",
        "Nid pentref cyffredin oedd y fan a ddewisodd y cyfeillion. Bu Atpar, ysgrifennodd Samuel Lewis, unwaith yn fwrdeistref yn ei hawl ei hun, dan borthfaer, cofiadur a dau feili, ac ymunai ag Aberteifi a threfi eraill y sir i anfon aelod i’r Senedd. Saif ar lan ogleddol Teifi, wedi’i chysylltu â Chastellnewydd Emlyn gan bont garreg, ‘y ddau le yn ffurfio un dref’.[[cite:g12-lewis-atpar]] O un ochr y bont honno i’r llall, gallai llyfrau a phrynwyr groesi’n rhwydd.",
        "## Caerfyrddin, tref yr argraffwyr",
        "Pan symudodd Carter i Gaerfyrddin, cafodd gyfaill eisoes wrth ei waith yno. Sefydlodd Nicholas Thomas, a fu’n dysgu crefft yr argraffydd yn yr Amwythig yn 1718, ei wasg ei hun yng Nghaerfyrddin yn 1721, y gyntaf yn y dref honno. Yno, gyda John Williams, y printiodd almanac John Rhydderch am 1734, ac felly daeth un o gyfresi mawr yr Amwythig adref i Gymru.[[cite:q5-dwb-nthomas]] Roedd Rhydderch ei hun wedi dod i lawr i Gaerfyrddin erbyn diwedd 1733 i weld y gwaith.[[cite:q5-dwb-rhydderch]] Roedd Cymru, a fu unwaith yn anfon ei llyfrau i ffwrdd i’w printio, bellach yn eu printio yn ei threfi ei hun.",
        "Gorffennodd y ddau arloeswr eu dyddiau gyda’i gilydd. Claddwyd Nicholas Thomas yn eglwys San Pedr, Caerfyrddin, ar 30 Mehefin 1741, lai na deufis wedi rhoi Carter i orffwys yn yr un eglwys.[[cite:q5-dwb-nthomas]] Aeth eu gwaith yn ei flaen. Yn 1760 sefydlodd Rhys Thomas, un o argraffwyr Cymreig gorau’r ganrif, yng Nghaerfyrddin, a phrintiodd wedyn yn Llanymddyfri a’r Bont-faen. Yn y Bont-faen, am ryw ugain mlynedd, bu’n cydweithio â’r ysgolhaig John Walters, y daeth ei eiriadur Saesneg a Chymraeg mawr allan yn rhannau o 1770 hyd 1783.[[cite:q5-dwb-rthomas]] Roedd y wasg a ddaeth Isaac Carter gyntaf i lan Teifi yn 1718 wedi dod yn grefft barhaol yng Nghymru.",
    ],
)

ADD["town:town-cwmbran"] = dict(
    en=[
        "## The parish before the town",
        "Long before anyone spoke of a new town, Cwmbran lay in the old parish of Llanfihangel Llantarnam, the church of St Michael by the abbey. In 1848 Samuel Lewis described it as a parish in the hundred of Usk, two miles from Caerleon, with just 780 people. The living was in the gift of E. Blewitt, and Lewis still recalled the Cistercian abbey, valued at £71 3s 2d a year when it was closed.[[cite:f7b-lewis-llantarnam]]",
        "Yet the valley was not to stay quiet. Along its floor grew up the works of the industries that stretched between Newport and Pontypool, and it was mainly for the people employed in them that the new town would one day be built.[[cite:mb-cwmbran-council]]",
        "## Nuts and bolts at Cwm Bran",
        "One of the greatest of those works belonged to a firm from the Midlands. The Patent Nut and Bolt Company, founded at Smethwick in 1853 by Francis Watkins and Arthur Keen, became a company with shareholders in 1864, and in that same year it took over the business of Weston and Grice, with its works at Cwmbran.[[cite:f7b-grace-pnb]] By 1866 the firm was bargaining for the two blast furnaces beside the forge it already owned there, and its advertisements of 1869 named the Cwmbran Works, Newport, South Wales, among its three great works.[[cite:f7b-grace-pnb]]",
        "The firm’s bolts were known far beyond Wales. They won medals at the great exhibitions of London in 1862, Paris in 1867, Vienna in 1873, Philadelphia in 1876, Paris again in 1878 and Sydney in 1880, so that the work of Cwmbran’s furnaces went out across the world.[[cite:f7b-grace-pnb]]",
        "In 1900 Arthur Keen proposed that the company join with the Dowlais Iron Company and Guest and Company, to give it its own coal and iron. The new firm was to be called Guest, Keen and Company, and so the bolts of Cwmbran were to become part of Guest, Keen and Company, the great firm of iron and coal.[[cite:f7b-grace-pnb]]",
        "## Homes for the workers of the valley",
        "It was for the people of those works that the new town was made. Lewis Silkin put forward plans in 1948 for two new towns in Wales, and Cwmbran was the first of them to be named.[[cite:f7b-tcpa-cwmbran]] Most new towns of that time were built to bring in new jobs. Cwmbran was different. Its works were already there, and many of the men and women who worked in them travelled in each day from the valleys. The new town was built to give them homes close by.[[cite:f7b-tcpa-cwmbran]]",
        "About 12,000 people lived in the area when it was named, and the planners hoped it would one day hold 55,000. They had to fit the new streets around what was already there, for the land was hemmed in by railway lines and the canal.[[cite:f7b-tcpa-cwmbran]] The challenge was great: old buildings, worked-out clay pits, a river, a canal and railways all had to be brought into the plan, but the fine scenery of the valley gave room for bold and pleasing work.[[cite:mb-cwmbran-council]] The master plan was drawn by Anthony Minoprio, who had already planned the new town of Crawley.[[cite:mb-cwmbran-tcpa]]",
        "## The town grown up",
        "The Development Corporation that built the town did its work for almost forty years, and it was wound up on 31 March 1988.[[cite:f7b-tcpa-cwmbran]] By then Cwmbran had become the largest town in Torfaen. In 2011 it was home to 48,535 people in 20,495 households, and those who plan it today count it a success and a popular place to live.[[cite:f7b-tcpa-cwmbran]] The parish where the monks of Llantarnam once prayed, and where the bolt works later rang, is now the home of a whole Welsh town, just as Huxley Turner hoped: a happy, friendly and pleasing place.",
    ],
    cy=[
        "## Y plwyf cyn y dref",
        "Ymhell cyn i neb sôn am dref newydd, roedd Cwmbrân yn hen blwyf Llanfihangel Llantarnam, eglwys Sant Mihangel ger yr abaty. Yn 1848 disgrifiodd Samuel Lewis ef yn blwyf yng nghantref Brynbuga, ddwy filltir o Gaerllion, â dim ond 780 o bobl. Roedd y fywoliaeth yn rhodd E. Blewitt, a chofiai Lewis o hyd am yr abaty Sistersaidd, a brisiwyd yn £71 3s 2c y flwyddyn pan gaewyd ef.[[cite:f7b-lewis-llantarnam]]",
        "Eto nid tawel fu’r cwm am byth. Ar hyd ei lawr tyfodd gweithfeydd y diwydiannau a ymestynnai rhwng Casnewydd a Phont-y-pŵl, ac yn bennaf i’r bobl a weithiai ynddynt y codid y dref newydd ryw ddydd.[[cite:mb-cwmbran-council]]",
        "## Nytiau a bolltau yng Nghwm Brân",
        "Roedd un o’r mwyaf o’r gweithfeydd hynny yn eiddo i gwmni o ganolbarth Lloegr. Daeth y Patent Nut and Bolt Company, a sefydlwyd yn Smethwick yn 1853 gan Francis Watkins ac Arthur Keen, yn gwmni â chyfranddalwyr yn 1864, a’r un flwyddyn cymerodd fusnes Weston and Grice drosodd, a’i waith yng Nghwmbrân.[[cite:f7b-grace-pnb]] Erbyn 1866 roedd y cwmni’n bargeinio am y ddwy ffwrnais chwyth ger yr efail oedd eisoes yn eiddo iddo yno, ac enwai ei hysbysebion yn 1869 y Cwmbran Works, Casnewydd, De Cymru, ymhlith ei dri gwaith mawr.[[cite:f7b-grace-pnb]]",
        "Roedd bolltau’r cwmni’n adnabyddus ymhell y tu hwnt i Gymru. Enillasant fedalau yn arddangosfeydd mawr Llundain yn 1862, Paris yn 1867, Fienna yn 1873, Philadelphia yn 1876, Paris eto yn 1878 a Sydney yn 1880, fel bod gwaith ffwrneisi Cwmbrân yn mynd allan ar draws y byd.[[cite:f7b-grace-pnb]]",
        "Yn 1900 cynigiodd Arthur Keen y dylai’r cwmni uno â Chwmni Haearn Dowlais a Guest and Company, i roi iddo ei lo a’i haearn ei hun. Guest, Keen and Company fyddai enw’r cwmni newydd, ac felly roedd bolltau Cwmbrân i ddod yn rhan o Guest, Keen and Company, y cwmni mawr haearn a glo.[[cite:f7b-grace-pnb]]",
        "## Cartrefi i weithwyr y cwm",
        "I bobl y gweithfeydd hynny y codwyd y dref newydd. Cyflwynodd Lewis Silkin gynlluniau yn 1948 am ddwy dref newydd yng Nghymru, a Chwmbrân oedd y gyntaf ohonynt i’w henwi.[[cite:f7b-tcpa-cwmbran]] Codwyd y rhan fwyaf o drefi newydd y cyfnod i ddenu gwaith newydd. Roedd Cwmbrân yn wahanol. Roedd ei gweithfeydd yno eisoes, a llawer o’r dynion a’r menywod a weithiai ynddynt yn teithio yno bob dydd o’r cymoedd. Codwyd y dref newydd i roi cartrefi iddynt gerllaw.[[cite:f7b-tcpa-cwmbran]]",
        "Roedd tua 12,000 o bobl yn byw yn yr ardal pan enwyd hi, a gobeithiai’r cynllunwyr y byddai’n dal 55,000 ryw ddydd. Bu’n rhaid iddynt osod y strydoedd newydd o gwmpas yr hyn oedd yno eisoes, gan fod rheilffyrdd a’r gamlas yn cau am y tir.[[cite:f7b-tcpa-cwmbran]] Roedd yr her yn fawr: rhaid oedd dwyn hen adeiladau, hen byllau clai, afon, camlas a rheilffyrdd i mewn i’r cynllun, ond rhoddai golygfeydd braf y cwm le i waith beiddgar a dymunol.[[cite:mb-cwmbran-council]] Anthony Minoprio a luniodd y prif gynllun, ac yntau eisoes wedi cynllunio tref newydd Crawley.[[cite:mb-cwmbran-tcpa]]",
        "## Y dref wedi tyfu",
        "Gwnaeth y Gorfforaeth Ddatblygu a gododd y dref ei gwaith am bron i ddeugain mlynedd, a dirwynwyd hi i ben ar 31 Mawrth 1988.[[cite:f7b-tcpa-cwmbran]] Erbyn hynny Cwmbrân oedd tref fwyaf Torfaen. Yn 2011 roedd yn gartref i 48,535 o bobl mewn 20,495 o aelwydydd, ac mae’r rhai sy’n ei chynllunio heddiw yn ei chyfrif yn llwyddiant ac yn lle poblogaidd i fyw.[[cite:f7b-tcpa-cwmbran]] Mae’r plwyf lle bu mynaich Llantarnam unwaith yn gweddïo, a lle canodd y gwaith bolltau wedyn, bellach yn gartref i dref Gymreig gyfan, yn union fel y gobeithiodd Huxley Turner: lle hapus, cyfeillgar a dymunol.",
    ],
)

ADD["person:hugh-griffith"] = dict(
    en=[
        "## Angorfa, Marian-glas",
        "The plaque on the Old School brings the story back to where it began. Hugh grew up at Angorfa, the family home in Marian-glas, the youngest of the family. His father, William Griffith, served Anglesey as secretary of its Education Committee, and his mother Mary had a son, Thomas, from her first marriage to a sea captain lost in a storm. Then came Elen in 1908, Siarlot two years later, and Hugh two years after her.[[cite:f7b-dwb-elen]]",
        "It was a home full of music, for the family bought a piano, and the children went to school at Llanallgo nearby. The Old School in the village held concerts, plays and competitive meetings, and it was there that Elen saw her first play, The Hunchback of Notre Dame.[[cite:f7b-dwb-elen]] The love of the stage that took hold of the sister took hold of the brother too.",
        "## A family of players",
        "Elen Roger Jones went on to give a lifetime to Welsh drama. She acted for forty years at Theatr Fach in Llangefni, played Lady Grey in the S4C film Owain Glyndŵr in 1983, and was received into the Gorsedd with the white robe in 1979. At the Anglesey Eisteddfod of 1983 she was given the Garmon prize as the best actress of the year.[[cite:f7b-dwb-elen]] To a whole generation watching S4C she was ‘Hannah Hallelujah’ in Minafon,[[cite:g55-dwb-elenroger]] and after her seventieth birthday she was seen more often on television than ever before.[[cite:f7b-dwb-elen]] Brother and sister, one in Hollywood and one in the theatres of Wales, both carried the gift of Marian-glas to the world.",
        "## Dolwyn and Stratford",
        "Hugh’s first great film part came in a story of Wales. The Last Days of Dolwyn was written by the Welsh actor and playwright Emlyn Williams, who wrote into it the first film part of a young Richard Burton.[[cite:pm-rbur-dwb]] Emlyn Williams, from Mostyn in Flintshire, wrote, directed and acted in the film himself, and its story was the story of a Welsh village threatened by a dam that would drown it under a lake.[[cite:g54-latimes-emwi]][[cite:pm-emwi-nlw]] The film came out in 1949, and for Hugh Griffith it was the start of a long and famous road on the screen.[[cite:pm-emwi-nlw]] On stage he took the greatest parts, and in 1949 he played King Lear at the Grand Theatre in Swansea.[[cite:g55-bbc-hgri]]",
        "Two years later, in the summer of 1951, Burton made his name at Stratford as Prince Hal and King Henry V, and Hugh Griffith played alongside him.[[cite:pm-rbur-dwb]] In those years the two Welshmen shared stages on both sides of the Atlantic.",
        "## Squire Hugh",
        "Fame did not change the farmer in him. He had trained in the end at the Royal Academy of Dramatic Art, and his career was broken only by the war.[[cite:g55-time-hgri]] In 1963, when he played Squire Western in Tom Jones, Hugh Griffith was living on thirteen acres in Warwickshire with his wife, keeping dogs, making hay and looking after a cow and some donkeys. He was then getting ready to play Falstaff the next spring, for the four hundredth birthday of Shakespeare.[[cite:g55-time-hgri]] On Broadway he had played Thomas Wolfe’s own father in Look Homeward, Angel, and in Ben-Hur the Sheik Ilderim.[[cite:g55-time-hgri]]",
        "At the Academy Awards of 1960 his Oscar for that part was one of the many won by Ben-Hur, beside Charlton Heston’s award as best actor.[[cite:g55-oscars-1960]] He went on working to the end, and in 1971 he appeared in The Abominable Dr Phibes.[[cite:pm-hgri-brit]] Yet for all the glory of Hollywood, Wales keeps him closest as the undertaker of Grand Slam, and as the bank clerk from Marian-glas whose name is on the wall of his village’s Old School.",
    ],
    cy=[
        "## Angorfa, Marian-glas",
        "Mae’r plac ar yr Hen Ysgol yn dwyn y stori’n ôl i’r man lle dechreuodd. Magwyd Hugh yn Angorfa, cartref y teulu ym Marian-glas, yr ieuengaf o’r teulu. Gwasanaethodd ei dad, William Griffith, Fôn yn ysgrifennydd ei Phwyllgor Addysg, ac roedd gan ei fam Mary fab, Thomas, o’i phriodas gyntaf â chapten llong a gollwyd mewn storm. Yna daeth Elen yn 1908, Siarlot ddwy flynedd wedyn, a Hugh ddwy flynedd ar ei hôl hi.[[cite:f7b-dwb-elen]]",
        "Roedd yn gartref llawn cerddoriaeth, gan i’r teulu brynu piano, ac aeth y plant i’r ysgol yn Llanallgo gerllaw. Yn yr Hen Ysgol yn y pentref cynhelid cyngherddau, dramâu a chyfarfodydd cystadleuol, ac yno y gwelodd Elen ei drama gyntaf, The Hunchback of Notre Dame.[[cite:f7b-dwb-elen]] Gafaelodd y cariad at y llwyfan a gydiodd yn y chwaer yn y brawd hefyd.",
        "## Teulu o actorion",
        "Rhoddodd Elen Roger Jones oes gyfan i’r ddrama Gymraeg. Actiodd am ddeugain mlynedd yn Theatr Fach Llangefni, chwaraeodd ran Lady Grey yn y ffilm Owain Glyndŵr ar S4C yn 1983, ac fe’i derbyniwyd i’r Orsedd â’r wisg wen yn 1979. Yn Eisteddfod Môn 1983 cafodd wobr Garmon yn actores orau’r flwyddyn.[[cite:f7b-dwb-elen]] I genhedlaeth gyfan o wylwyr S4C hi oedd ‘Hannah Hallelujah’ yn Minafon,[[cite:g55-dwb-elenroger]] ac wedi ei phen-blwydd yn saith deg fe’i gwelid ar y teledu yn amlach nag erioed.[[cite:f7b-dwb-elen]] Brawd a chwaer, un yn Hollywood a’r llall yn theatrau Cymru, a’r ddau’n cario dawn Marian-glas i’r byd.",
        "## Dolwyn a Stratford",
        "Mewn stori am Gymru y daeth rhan fawr gyntaf Hugh mewn ffilm. Ysgrifennwyd The Last Days of Dolwyn gan yr actor a’r dramodydd o Gymro Emlyn Williams, a ysgrifennodd iddi ran ffilm gyntaf Richard Burton ifanc.[[cite:pm-rbur-dwb]] Ysgrifennodd Emlyn Williams, o Fostyn yn sir y Fflint, y ffilm, ei chyfarwyddo ac actio ynddi ei hun, a’i stori oedd stori pentref yng Nghymru dan fygythiad argae a fyddai’n ei foddi dan lyn.[[cite:g54-latimes-emwi]][[cite:pm-emwi-nlw]] Daeth y ffilm allan yn 1949, ac i Hugh Griffith dyna ddechrau ffordd hir ac enwog ar y sgrin.[[cite:pm-emwi-nlw]] Ar y llwyfan cymerodd y rhannau mwyaf, ac yn 1949 chwaraeodd y Brenin Llŷr yn y Grand Theatre yn Abertawe.[[cite:g55-bbc-hgri]]",
        "Ddwy flynedd yn ddiweddarach, yn haf 1951, gwnaeth Burton ei enw yn Stratford fel y Tywysog Hal a’r Brenin Harri V, a Hugh Griffith yn actio wrth ei ochr.[[cite:pm-rbur-dwb]] Yn y blynyddoedd hynny rhannodd y ddau Gymro lwyfannau ar ddwy ochr Môr Iwerydd.",
        "## Y sgweier Hugh",
        "Ni newidiodd enwogrwydd y ffermwr ynddo. Cafodd ei hyfforddi yn y diwedd yn yr Academi Frenhinol Celfyddyd Ddramatig, a dim ond y rhyfel a dorrodd ar ei yrfa.[[cite:g55-time-hgri]] Yn 1963, pan chwaraeodd Squire Western yn Tom Jones, roedd Hugh Griffith yn byw ar dair erw ar ddeg yn swydd Warwick gyda’i wraig, yn cadw cŵn, yn cynaeafu gwair ac yn gofalu am fuwch ac ychydig asynnod. Roedd bryd hynny’n paratoi i chwarae Falstaff y gwanwyn canlynol, ar bedwar canmlwyddiant geni Shakespeare.[[cite:g55-time-hgri]] Ar Broadway bu’n chwarae tad Thomas Wolfe ei hun yn Look Homeward, Angel, ac yn Ben-Hur y Sheikh Ilderim.[[cite:g55-time-hgri]]",
        "Yng Ngwobrau’r Academi yn 1960 roedd ei Oscar am y rhan honno yn un o’r llu a enillodd Ben-Hur, ochr yn ochr â gwobr Charlton Heston yn actor gorau.[[cite:g55-oscars-1960]] Daliodd ati i weithio hyd y diwedd, ac yn 1971 ymddangosodd yn The Abominable Dr Phibes.[[cite:pm-hgri-brit]] Eto er holl ogoniant Hollywood, mae Cymru’n ei gadw agosaf fel ymgymerwr Grand Slam, ac fel y clerc banc o Farian-glas y mae ei enw ar wal Hen Ysgol ei bentref.",
    ],
)

ADD["person:roy-jenkins"] = dict(
    en=[
        "## First steps to Westminster",
        "He was laid to rest far from Abersychan, yet his road to Westminster had begun with a choice about Wales. At twenty-four, just home from the war, he fought Solihull in 1945, in a mainly Conservative area, and cut the majority to 5,049.[[cite:f7b-dwb-roy]] Months later his father, the member for Pontypool, died, and Roy sought the Labour nomination to follow him. The local party chose instead the Pontypool solicitor Granville West. It was the only time Roy Jenkins really tried to stand for a seat in Wales.[[cite:f7b-dwb-roy]]",
        "He had learnt his politics at his father’s side. Arthur Jenkins had been a trade unionist before he went to Parliament, sat for Pontypool from 1935 until his death in 1946, and served Clement Attlee as his parliamentary aide. The friends Arthur had made in the labour movement often helped his son in the early years of his career, so that the son’s road to power began in the coalfield of Gwent.[[cite:f7b-dwb-roy]]",
        "While he waited for another chance, he worked as an economist for the Industrial and Commercial Finance Corporation and as a journalist. He gathered the speeches of Clement Attlee into a book and wrote a first life of Attlee, his first political biography, before he won Southwark Central in 1948.[[cite:f7b-dwb-roy]]",
        "## Gaitskell’s man",
        "He had thrown himself into student politics at Oxford, and in the Labour Party of the 1950s he stood firmly with Hugh Gaitskell, the moderate former Chancellor. When Gaitskell became leader in 1955, Jenkins stayed close to him, though the two differed over Europe in the early 1960s.[[cite:f7b-dwb-roy]] In 1959 he set out his hopes for the reform of the law in an essay in The Labour Case, the plans he would later carry out at the Home Office.[[cite:f7b-dwb-roy]]",
        "## For Europe",
        "Europe was the cause that shaped the rest of his life. In 1971, when the Conservative government of Edward Heath applied to join the Common Market, Jenkins led sixty-nine Labour members of Parliament into the lobby to support it, against the wishes of most of his party.[[cite:f7b-dwb-roy]] He backed the party line as the law went through, but when Labour decided to call a referendum on membership, he would not support the policy, and in 1972 he resigned as Deputy Leader.[[cite:f7b-dwb-roy]] It cost him the hope of leading his party, but it led him to the Yes campaign of 1975 and to Brussels.",
        "## Breaking the mould",
        "In Brussels he had time to think about the future of British politics. In 1981, with Shirley Williams, David Owen and Bill Rodgers, he issued the Limehouse Declaration, which set out the aims of the new Social Democratic Party.[[cite:f7b-dwb-roy]] He made an alliance with David Steel’s Liberals, and in the election of 1983 he was the Alliance’s ‘Prime Minister Designate’, as the two parties set out to ‘break the mould’ of British politics. They won 25.4 per cent of the vote, very close to Labour’s 27.6.[[cite:f7b-dwb-roy]] He led the new party until 1983, when David Owen took his place.[[cite:f7b-dwb-roy]]",
        "Even in his last years his advice was sought. He counselled Paddy Ashdown and Tony Blair, and Blair asked him to lead a commission on how Britain should vote.[[cite:f7b-dwb-roy]] His funeral was held on 10 January 2003 in the village church at East Hendred.[[cite:f7b-dwb-roy]] From a miner’s home in Abersychan, Roy Jenkins had risen to change the laws, the money and the politics of a whole kingdom, and to help keep it in Europe.",
    ],
    cy=[
        "## Y camau cyntaf i San Steffan",
        "Ymhell o Abersychan y rhoddwyd ef i orffwys, ond dechreuodd ei ffordd i San Steffan gyda dewis ynghylch Cymru. Yn bedair ar hugain, newydd ddod adref o’r rhyfel, ymladdodd Solihull yn 1945, mewn ardal Geidwadol gan mwyaf, a chwtogi’r mwyafrif i 5,049.[[cite:f7b-dwb-roy]] Fisoedd wedyn bu farw ei dad, yr aelod dros Bont-y-pŵl, a cheisiodd Roy enwebiad Llafur i’w ddilyn. Dewisodd y blaid leol yn hytrach gyfreithiwr o Bont-y-pŵl, Granville West. Dyna’r unig dro y ceisiodd Roy Jenkins o ddifrif sefyll am sedd yng Nghymru.[[cite:f7b-dwb-roy]]",
        "Wrth ochr ei dad y dysgodd ei wleidyddiaeth. Bu Arthur Jenkins yn undebwr llafur cyn mynd i’r Senedd, eisteddodd dros Bont-y-pŵl o 1935 hyd ei farw yn 1946, a gwasanaethodd Clement Attlee yn gynorthwyydd seneddol iddo. Byddai’r cyfeillion a wnaeth Arthur yn y mudiad llafur yn aml yn helpu ei fab ym mlynyddoedd cynnar ei yrfa, fel bod ffordd y mab i rym wedi dechrau ym maes glo Gwent.[[cite:f7b-dwb-roy]]",
        "Tra arhosai am gyfle arall, bu’n gweithio’n economegydd i’r Industrial and Commercial Finance Corporation ac yn newyddiadurwr. Casglodd areithiau Clement Attlee yn llyfr ac ysgrifennodd fywyd cyntaf Attlee, ei fywgraffiad gwleidyddol cyntaf, cyn ennill Southwark Central yn 1948.[[cite:f7b-dwb-roy]]",
        "## Dyn Gaitskell",
        "Roedd wedi ymdaflu i wleidyddiaeth y myfyrwyr yn Rhydychen, ac ym Mhlaid Lafur y 1950au safodd yn gadarn gyda Hugh Gaitskell, y cyn-Ganghellor cymedrol. Pan ddaeth Gaitskell yn arweinydd yn 1955, arhosodd Jenkins yn agos ato, er i’r ddau anghytuno dros Ewrop yn y 1960au cynnar.[[cite:f7b-dwb-roy]] Yn 1959 gosododd ei obeithion am ddiwygio’r gyfraith mewn ysgrif yn The Labour Case, y cynlluniau a weithredai wedyn yn y Swyddfa Gartref.[[cite:f7b-dwb-roy]]",
        "## Dros Ewrop",
        "Ewrop oedd yr achos a luniodd weddill ei fywyd. Yn 1971, pan wnaeth llywodraeth Geidwadol Edward Heath gais i ymuno â’r Farchnad Gyffredin, arweiniodd Jenkins chwe deg naw o aelodau seneddol Llafur i’r lobi i’w gefnogi, yn groes i ddymuniad y rhan fwyaf o’i blaid.[[cite:f7b-dwb-roy]] Cefnogodd linell y blaid wrth i’r ddeddf fynd drwodd, ond pan benderfynodd Llafur alw refferendwm ar aelodaeth, ni fynnai gefnogi’r polisi, ac yn 1972 ymddiswyddodd yn Ddirprwy Arweinydd.[[cite:f7b-dwb-roy]] Costiodd hynny iddo’r gobaith o arwain ei blaid, ond arweiniodd ef at ymgyrch Ie 1975 ac i Frwsel.",
        "## Torri’r mowld",
        "Ym Mrwsel cafodd amser i feddwl am ddyfodol gwleidyddiaeth Prydain. Yn 1981, gyda Shirley Williams, David Owen a Bill Rodgers, cyhoeddodd Ddatganiad Limehouse, a osododd nodau’r Blaid Ddemocrataidd Gymdeithasol newydd.[[cite:f7b-dwb-roy]] Gwnaeth gynghrair â Rhyddfrydwyr David Steel, ac yn etholiad 1983 ef oedd ‘Prif Weinidog arfaethedig’ y Gynghrair, wrth i’r ddwy blaid geisio ‘torri mowld’ gwleidyddiaeth Prydain. Enillasant 25.4 y cant o’r bleidlais, yn agos iawn at 27.6 Llafur.[[cite:f7b-dwb-roy]] Arweiniodd y blaid newydd hyd 1983, pan gymerodd David Owen ei le.[[cite:f7b-dwb-roy]]",
        "Hyd yn oed yn ei flynyddoedd olaf ceisid ei gyngor. Cynghorodd Paddy Ashdown a Tony Blair, a gofynnodd Blair iddo arwain comisiwn ar sut y dylai Prydain bleidleisio.[[cite:f7b-dwb-roy]] Cynhaliwyd ei angladd ar 10 Ionawr 2003 yn eglwys y pentref yn East Hendred.[[cite:f7b-dwb-roy]] O gartref glöwr yn Abersychan, cododd Roy Jenkins i newid cyfreithiau, arian a gwleidyddiaeth teyrnas gyfan, a’i helpu i aros yn Ewrop.",
    ],
)

ADD["person:ian-rush"] = dict(
    en=[
        "## A slow start at Anfield",
        "From the cathedral city on the Elwy, the boy who would become Liverpool’s greatest goalscorer set out with no promise of glory. His first season at Anfield brought him just nine games and not a single goal. He was unhappy, but Bob Paisley had no wish to sell him, and the decision proved a wise one for them both.[[cite:f7b-lfc-rush]] Once he was in the first team, the goals came in floods: 30 in 1981–82 and 31 the season after, with two more trophies to show for them.[[cite:f7b-lfc-rush]] In 1983 his fellow professionals made him the PFA Young Player of the Year.[[cite:g60-wshof-rush]]",
        "Those were the years when Liverpool won trophies almost every spring. Rush’s medals from that time include four League Cups in a row, from 1981 to 1984, and league titles in 1982, 1983 and 1984, with the European Cup won in 1981 and again in 1984.[[cite:f7b-lfc-rush]] In the treble season of 1983–84, 32 of his 47 goals came in the league, and they made him the first British winner of the European Golden Shoe.[[cite:g60-uefa-rush]] For Wales, too, he had been a man to trust since the day in May 1980 when he first played for his country at the age of eighteen.[[cite:g60-uefa-rush]]",
        "## Partner of Dalglish",
        "Rush was not only a scorer. He was quick, nimble and wonderfully fit, strong in the air and able to strike the ball from any angle, though his special gift was lurking in the penalty area. With Kenny Dalglish he made a partnership that many Liverpool supporters count the finest they have ever seen.[[cite:f7b-lfc-rush]] He was also the team’s first line of defence, chasing and harrying the other side into mistakes with his tireless running, as Liverpool ruled English and European football through the whole of the 1980s.[[cite:f7b-lfc-rush]]",
        "## Turin and home again",
        "In 1987 he agreed to join Juventus, the great club of Turin. He said goodbye to Anfield with 40 goals in 1986–87, and the Kop was heartbroken to see him go. Yet within a year he was back, taking up exactly where he had left off.[[cite:f7b-lfc-rush]] Everton felt it most. In the 1989 FA Cup final, another all-Merseyside final, his two goals beat them once again. He won his fifth league title in 1990, and in 1992 he scored in the 2–0 win over Sunderland in the FA Cup final, his fifth goal in FA Cup finals.[[cite:f7b-lfc-rush]]",
        "## Captain and record-breaker",
        "In October 1992, with a goal against Manchester United at Old Trafford, he passed Roger Hunt, a World Cup winner, to become the highest scorer in Liverpool’s history.[[cite:f7b-lfc-rush]] Graeme Souness made him captain, and in 1995 he climbed the Wembley steps to lift the League Cup, his fifth win in that competition and his last trophy with the club.[[cite:f7b-lfc-rush]]",
        "He also helped to shape the man who would follow him, the young Robbie Fowler. In May 1996 he scored his 346th and last goal for Liverpool, against Manchester City, and then left for Leeds United, knowing that his record might never be beaten.[[cite:f7b-lfc-rush]] The club itself calls him simply the greatest goalscorer in Anfield history: 346 goals in 660 games, a record that could stand for ever.[[cite:f7b-lfc-rush]] Through all those years he wore the red of Wales too, and the boy from St Asaph who began with nine games and no goals ended as the greatest scorer that Liverpool and, for a generation, Wales had ever known.[[cite:g60-wshof-rush]]",
    ],
    cy=[
        "## Dechrau araf yn Anfield",
        "O’r ddinas gadeiriol ar lan Elwy, cychwynnodd y bachgen a fyddai’n brif sgoriwr Lerpwl heb unrhyw addewid o ogoniant. Dim ond naw gêm a dim un gôl a gafodd yn ei dymor cyntaf yn Anfield. Roedd yn anhapus, ond nid oedd Bob Paisley am ei werthu, a bu’r penderfyniad yn un doeth i’r ddau.[[cite:f7b-lfc-rush]] Wedi iddo gyrraedd y tîm cyntaf, llifodd y goliau: 30 yn 1981–82 a 31 y tymor wedyn, a dau dlws arall i ddangos amdanynt.[[cite:f7b-lfc-rush]] Yn 1983 gwnaeth ei gyd-chwaraewyr proffesiynol ef yn Chwaraewr Ifanc y Flwyddyn y PFA.[[cite:g60-wshof-rush]]",
        "Dyna’r blynyddoedd pan enillai Lerpwl dlysau bron bob gwanwyn. Ymhlith medalau Rush o’r cyfnod hwnnw mae pedwar Cwpan y Gynghrair o’r bron, o 1981 hyd 1984, a phencampwriaethau’r gynghrair yn 1982, 1983 a 1984, a Chwpan Ewrop wedi’i ennill yn 1981 ac eto yn 1984.[[cite:f7b-lfc-rush]] Yn nhymor y trebl, 1983–84, daeth 32 o’i 47 gôl yn y gynghrair, a’i wneud yr enillydd Prydeinig cyntaf ar Esgid Aur Ewrop.[[cite:g60-uefa-rush]] I Gymru hefyd bu’n ddyn i ymddiried ynddo er y diwrnod ym mis Mai 1980 pan chwaraeodd dros ei wlad gyntaf yn ddeunaw oed.[[cite:g60-uefa-rush]]",
        "## Partner Dalglish",
        "Nid sgoriwr yn unig oedd Rush. Roedd yn gyflym, yn heini ac yn rhyfeddol o ffit, yn gryf yn yr awyr ac yn gallu taro’r bêl o unrhyw ongl, er mai ei ddawn arbennig oedd llechu yn y cwrt cosbi. Gyda Kenny Dalglish ffurfiodd bartneriaeth y mae llawer o gefnogwyr Lerpwl yn ei chyfrif yr orau a welsant erioed.[[cite:f7b-lfc-rush]] Ef hefyd oedd llinell amddiffyn gyntaf y tîm, yn erlid a phoeni’r gwrthwynebwyr i gamgymeriadau gyda’i redeg di-flino, wrth i Lerpwl deyrnasu dros bêl-droed Lloegr ac Ewrop drwy gydol y 1980au.[[cite:f7b-lfc-rush]]",
        "## Turin ac adref eto",
        "Yn 1987 cytunodd i ymuno â Juventus, clwb mawr Turin. Ffarweliodd ag Anfield â 40 gôl yn 1986–87, a thorrodd y Kop eu calonnau o’i weld yn mynd. Eto o fewn blwyddyn roedd yn ôl, yn ailgydio yn union lle y gadawodd.[[cite:f7b-lfc-rush]] Everton a’i teimlodd fwyaf. Yn rownd derfynol Cwpan FA 1989, rownd derfynol arall rhwng dau glwb Glannau Mersi, curodd ei ddwy gôl hwy unwaith eto. Enillodd ei bumed bencampwriaeth yn 1990, ac yn 1992 sgoriodd yn y fuddugoliaeth 2–0 dros Sunderland yn rownd derfynol Cwpan FA, ei bumed gôl mewn rowndiau terfynol y Cwpan.[[cite:f7b-lfc-rush]]",
        "## Capten a thorrwr record",
        "Ym mis Hydref 1992, â gôl yn erbyn Manchester United yn Old Trafford, pasiodd Roger Hunt, enillydd Cwpan y Byd, i ddod yn brif sgoriwr hanes Lerpwl.[[cite:f7b-lfc-rush]] Gwnaeth Graeme Souness ef yn gapten, ac yn 1995 dringodd risiau Wembley i godi Cwpan y Gynghrair, ei bumed fuddugoliaeth yn y gystadleuaeth honno a’i dlws olaf gyda’r clwb.[[cite:f7b-lfc-rush]]",
        "Helpodd hefyd i lunio’r gŵr a fyddai’n ei ddilyn, y Robbie Fowler ifanc. Ym mis Mai 1996 sgoriodd ei 346fed gôl a’i olaf i Lerpwl, yn erbyn Manchester City, ac yna aeth i Leeds United, gan wybod efallai na fyddai neb byth yn curo’i record.[[cite:f7b-lfc-rush]] Mae’r clwb ei hun yn ei alw’n syml y sgoriwr gorau yn hanes Anfield: 346 gôl mewn 660 gêm, record a allai sefyll am byth.[[cite:f7b-lfc-rush]] Drwy’r holl flynyddoedd hynny gwisgodd goch Cymru hefyd, a gorffennodd y bachgen o Lanelwy a ddechreuodd â naw gêm a dim gôl yn sgoriwr mwyaf a welodd Lerpwl erioed, ac am genhedlaeth gyfan, Cymru hithau.[[cite:g60-wshof-rush]]",
    ],
)

ADD["person:tudur-aled"] = dict(
    en=[
        "## The vale of the Aled",
        "Tudur was laid to rest among the friars of Carmarthen, far from the hills where he was born. His name, Aled, was the name of the river of his home. Llansannan stands at the head of the narrow vale of the Aled, which rises in Llyn Aled not far away and falls through a run of small waterfalls as it goes down the valley.[[cite:f7b-lewis-llan]] The parish church is dedicated to St Sannan, who, it was said, was a close friend of the father of St Winifred and lived there in a life of prayer.[[cite:f7b-lewis-llan]]",
        "It was a parish of wide moors and hill farms, with some 1,400 people in 1841 and four fairs a year for cattle, horses, sheep and wool. In the little vale near the village stood the old house of Dyffryn Aled, for generations a seat of the Wynne family, and opposite it a grand new mansion.[[cite:f7b-lewis-llan]] The same small parish gave Wales William Salesbury, born there some fifty years after Tudur, who translated the New Testament into Welsh.[[cite:f7b-dwb-salesbury]]",
        "## Kin and country",
        "From that upland home Tudur was linked by blood to many of the great houses of the north. Besides his uncle Dafydd ab Edmwnd, he claimed kin with Gwenhwyfar, daughter of Rhys ab Einion and wife of Robert Salusbury of Llanrwst, and he was probably a kinsman of Gruffudd ap Dafydd ap Maredudd, mayor of Ruthin, for both came of the line of Llywelyn Chwith.[[cite:f7b-dwb-aled]] Dafydd ab Edmwnd lived in Flintshire, where he had land at Pwll Gwepra, so the young poet would not have far to go to learn from him.[[cite:f7b-dwb-aled]]",
        "## The young poet",
        "No one knows for certain when Tudur began to sing. He wrote plainly of the battle of Blackheath, fought in 1497, and his editor thought he heard an echo of Bosworth, in 1485, in his cywydd to Sir William Gruffudd the Chamberlain.[[cite:f7b-dwb-aled]] By the custom of the bards a young poet’s first cywyddau were in praise of ladies, so Tudur probably began a little before Bosworth, and his song ran on for some forty years after.[[cite:f7b-dwb-aled]]",
        "## The town of the summons",
        "His crowning day came at Caerwys, and the town was a fitting place for it. Its name is thought to come from caer, a fort, and gwys, a summons, and before the conquest it was, with Rhuddlan and Trefedwen, one of the chief courts of that part of Wales.[[cite:t3a-lewis-caerwys]] The men of Tegeingl held the right to be tried under Welsh law at Caerwys, and the county’s courts of assize still met there until 1672.[[cite:t3a-lewis-caerwys]]",
        "The town kept its link with music and verse. Samuel Lewis, writing of Caerwys, told of the little silver harp kept at Mostyn, about six inches long, with silver strings to match the number of the Muses, and in 1798 the Gwyneddigion Society held an eisteddfod in the town hall, carrying on the work that Tudur and his fellow masters had begun.[[cite:t3a-lewis-caerwys]]",
        "## The elegies",
        "When he died, the poets of Wales mourned him as one of their own masters. Huw ap Dafydd called him ‘Ail Iolo’, a second Iolo, of the line of Llywelyn Chwith.[[cite:f7b-dwb-aled]] Lewys Môn sang that he carried off ‘y ddwy gadair’, the two chairs, ‘fel dau grair’, like two treasures. Raff ap Robert began his lament: ‘Mae’n brudd llu am un bardd llwyd, O bur addysg, a briddwyd’, a host is sad for one grey bard of pure learning, laid in the earth.[[cite:f7b-dwb-aled]] So the boy from the vale of the Aled, who learnt his craft from his uncle, ended as the chaired poet whom the whole order of bards honoured, and his cywyddau are read still.",
    ],
    cy=[
        "## Dyffryn Aled",
        "Rhoddwyd Tudur i orffwys ymhlith brodyr llwydion Caerfyrddin, ymhell o’r bryniau lle’i ganed. Ei enw, Aled, oedd enw afon ei gartref. Saif Llansannan ym mhen uchaf dyffryn cul Aled, sy’n tarddu yn Llyn Aled heb fod nepell ac yn disgyn dros gyfres o raeadrau bychain wrth fynd i lawr y dyffryn.[[cite:f7b-lewis-llan]] Mae eglwys y plwyf wedi’i chysegru i Sant Sannan, a fu, meddid, yn gyfaill agos i dad Santes Gwenfrewi ac a fu’n byw yno mewn bywyd o weddi.[[cite:f7b-lewis-llan]]",
        "Plwyf o rostiroedd eang a ffermydd mynydd ydoedd, â rhyw 1,400 o bobl yn 1841 a phedair ffair y flwyddyn i wartheg, ceffylau, defaid a gwlân. Yn y dyffryn bach ger y pentref safai hen dŷ Dyffryn Aled, am genedlaethau’n gartref i deulu Wynne, a gyferbyn ag ef blasty newydd crand.[[cite:f7b-lewis-llan]] Rhoddodd yr un plwyf bychan William Salesbury i Gymru, a aned yno ryw hanner can mlynedd ar ôl Tudur, ac a gyfieithodd y Testament Newydd i’r Gymraeg.[[cite:f7b-dwb-salesbury]]",
        "## Tylwyth a bro",
        "O’r cartref mynyddig hwnnw roedd Tudur ynghlwm drwy waed wrth lawer o dai mawr y gogledd. Yn ogystal â’i ewythr Dafydd ab Edmwnd, hawliai berthynas â Gwenhwyfar, merch Rhys ab Einion a gwraig Robert Salusbury o Lanrwst, ac mae’n debyg ei fod yn perthyn i Ruffudd ap Dafydd ap Maredudd, maer Rhuthun, gan fod y ddau o linach Llywelyn Chwith.[[cite:f7b-dwb-aled]] Trigai Dafydd ab Edmwnd yn sir y Fflint, lle roedd ganddo dir ym Mhwll Gwepra, felly nid oedd ymhell i’r bardd ifanc fynd i ddysgu ganddo.[[cite:f7b-dwb-aled]]",
        "## Y bardd ifanc",
        "Ni ŵyr neb i sicrwydd pryd y dechreuodd Tudur ganu. Ysgrifennodd yn eglur am frwydr Blackheath, a ymladdwyd yn 1497, a thybiai ei olygydd iddo glywed adlais o Bosworth, yn 1485, yn ei gywydd i Syr William Gruffudd y Siambrlen.[[cite:f7b-dwb-aled]] Yn ôl arfer y beirdd i ferched y canai bardd ifanc ei gywyddau cyntaf, felly mae’n debyg i Tudur ddechrau ychydig cyn Bosworth, a pharhaodd ei gân am ryw ddeugain mlynedd wedyn.[[cite:f7b-dwb-aled]]",
        "## Tref y wŷs",
        "Yng Nghaerwys y daeth ei ddiwrnod mawr, ac roedd y dref yn lle teilwng iddo. Credir bod ei henw’n dod o caer a gwŷs, a chyn y goresgyniad roedd hi, gyda Rhuddlan a Threfedwen, yn un o brif lysoedd y rhan honno o Gymru.[[cite:t3a-lewis-caerwys]] Roedd gan wŷr Tegeingl hawl i’w barnu dan gyfraith Cymru yng Nghaerwys, a pharhaodd brawdlysoedd y sir i gyfarfod yno hyd 1672.[[cite:t3a-lewis-caerwys]]",
        "Cadwodd y dref ei chysylltiad â cherdd a chân. Soniodd Samuel Lewis, wrth ysgrifennu am Gaerwys, am y delyn fach arian a gedwir ym Mostyn, tua chwe modfedd o hyd, a’i thannau arian yn cyfateb i nifer yr Awenau, ac yn 1798 cynhaliodd Cymdeithas y Gwyneddigion eisteddfod yn neuadd y dref, gan barhau’r gwaith a ddechreuodd Tudur a’i gyd-feistri.[[cite:t3a-lewis-caerwys]]",
        "## Y marwnadau",
        "Pan fu farw, galarodd beirdd Cymru amdano fel un o’u meistri eu hunain. Galwodd Huw ap Dafydd ef yn ‘Ail Iolo’, o linach Llywelyn Chwith.[[cite:f7b-dwb-aled]] Canodd Lewys Môn iddo ddwyn ‘y ddwy gadair’, ‘fel dau grair’. Dechreuodd Raff ap Robert ei alarnad: ‘Mae’n brudd llu am un bardd llwyd, O bur addysg, a briddwyd’.[[cite:f7b-dwb-aled]] Felly gorffennodd y bachgen o ddyffryn Aled, a ddysgodd ei grefft gan ei ewythr, yn fardd cadeiriog a anrhydeddwyd gan holl urdd y beirdd, ac mae ei gywyddau’n cael eu darllen o hyd.",
    ],
)
