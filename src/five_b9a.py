"""Five-minute top-ups, batch b9a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


# ---------------------------------------------------------------- sources
_c("f9a-sky-hughes", ("Sky Sports", "Sky Sports"), "Hughes factfile",
   ("Sky Sports", "Sky Sports"),
   ("A year-by-year factfile: Chelsea for £1.5 million in 1995; a fourth FA Cup in 1997 as Chelsea beat Middlesbrough "
    "2–0; a second Cup Winners’ Cup in 1998; Southampton in 1998, Everton in March 2000 and Blackburn in October 2000, "
    "helping them to promotion; the Worthington Cup with Blackburn and retirement at 38 in May 2002; Wales manager in "
    "1999, a four-and-a-half-year contract on 25 November 1999, the first 18 months part-time; Wales beat Italy 2–1 on "
    "16 October 2002, drew 1–1 with Finland in 2003 to reach the Euro 2004 play-off and lost it to Russia on 20 November "
    "2003; OBE on 12 June 2004; Blackburn manager from 15 September 2004, an FA Cup semi-final in 2005, sixth place and "
    "the UEFA Cup in 2005–06 and again in 2007; Manchester City manager from 4 June 2008, Robinho signed for a British "
    "record £32.5 million, tenth place and a UEFA Cup quarter-final against Hamburg in 2009; Fulham manager from 29 July "
    "2010, eighth place and the Europa League in 2011.",
    "Ffeil ffeithiau flwyddyn wrth flwyddyn: Chelsea am £1.5 miliwn yn 1995; pedwaredd Gwpan FA yn 1997 wrth i Chelsea "
    "guro Middlesbrough 2–0; ail Gwpan Enillwyr Cwpanau yn 1998; Southampton yn 1998, Everton ym mis Mawrth 2000 a "
    "Blackburn ym mis Hydref 2000, gan eu helpu i ddyrchafiad; Cwpan Worthington gyda Blackburn ac ymddeol yn 38 ym mis "
    "Mai 2002; rheolwr Cymru yn 1999, cytundeb pedair blynedd a hanner ar 25 Tachwedd 1999, y 18 mis cyntaf yn rhan-amser; "
    "Cymru’n curo’r Eidal 2–1 ar 16 Hydref 2002, yn cael gêm gyfartal 1–1 â’r Ffindir yn 2003 i gyrraedd gemau ail gyfle "
    "Ewro 2004 ac yn colli i Rwsia ar 20 Tachwedd 2003; OBE ar 12 Mehefin 2004; rheolwr Blackburn o 15 Medi 2004, "
    "rownd gynderfynol Cwpan FA yn 2005, y chweched safle a Chwpan UEFA yn 2005–06 ac eto yn 2007; rheolwr Manchester "
    "City o 4 Mehefin 2008, Robinho am record Brydeinig o £32.5 miliwn, y degfed safle a rownd wyth olaf Cwpan UEFA yn "
    "erbyn Hamburg yn 2009; rheolwr Fulham o 29 Gorffennaf 2010, yr wythfed safle a Chynghrair Europa yn 2011."),
   "https://www.skysports.com/football/news/6963869/hughes-factfile")

_c("f9a-lloyd-954", ("Lloyd", "Lloyd"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 344–349",
   ("J. E. Lloyd, A History of Wales (Longmans, 1911)", "J. E. Lloyd, A History of Wales (Longmans, 1911)"),
   ("After Llanrwst the south left the house of Idwal alone; in 969 Ieuaf was taken by his brother Iago and seems to "
    "have been held until 988; Iago was taken in 979 by Hywel ab Ieuaf, king of Gwynedd until his death in 985, when "
    "his brother Cadwallon followed him; in 986 Maredudd ab Owain took Gwynedd; Cynan ap Hywel ab Ieuaf won it back and "
    "ruled 999–1005. The chronicle and genealogies of Harleian MS 3859 were compiled in Owain ap Hywel’s reign, the "
    "chronicle from the annals of St Davids; Owain’s pedigree runs back to Cunedda, Maelgwn and Rhodri, his mother’s to "
    "Voteporix of Dyfed and Agricola of the Long Hand; none of the other lists is brought down to Owain’s day. Owain took "
    "no steps after Llanrwst to win Gwynedd; he and his son Einion turned on Morgannwg: Gorfynydd in 960, Gower in 970 "
    "and 977; Einion fell in Gwent in 984; Owain ruled until 988. Maredudd is called by the Bruts ‘clotuorussaf vrenhin "
    "y brytanyeit’. In 973 the kings of Britain met Edgar at Chester, and Iago ab Idwal is the one Welsh name tradition "
    "keeps among them.",
    "Wedi Llanrwst gadawodd y de dŷ Idwal yn llonydd; yn 969 daliwyd Ieuaf gan ei frawd Iago, a’i gadw, mae’n debyg, "
    "hyd 988; daliwyd Iago yn 979 gan Hywel ab Ieuaf, brenin Gwynedd hyd ei farw yn 985, pan ddilynwyd ef gan ei frawd "
    "Cadwallon; yn 986 cymerodd Maredudd ab Owain Wynedd; enillodd Cynan ap Hywel ab Ieuaf hi’n ôl a theyrnasu 999–1005. "
    "Lluniwyd cronicl ac achau Harleian MS 3859 yn nheyrnasiad Owain ap Hywel, y cronicl o gofnodion Tyddewi; mae ach "
    "Owain yn mynd yn ôl i Gunedda, Maelgwn a Rhodri, ach ei fam i Voteporix o Ddyfed ac Agricola Law Hir; ni ddygir yr "
    "un o’r rhestrau eraill i lawr i ddyddiau Owain. Ni cheisiodd Owain ennill Gwynedd wedi Llanrwst; trodd ef a’i fab "
    "Einion ar Forgannwg: Gorfynydd yn 960, Gŵyr yn 970 a 977; syrthiodd Einion yng Ngwent yn 984; teyrnasodd Owain hyd "
    "988. Geilw’r Brutiau Faredudd yn ‘clotuorussaf vrenhin y brytanyeit’. Yn 973 cyfarfu brenhinoedd Prydain ag Edgar "
    "yng Nghaer, ac Iago ab Idwal yw’r unig enw Cymreig a gadwodd traddodiad yn eu plith."),
   "https://archive.org/details/historyofwalesfr01lloyuoft")

_c("f9a-lewis-bala", ("Lewis", "Lewis"), "Bala, in A Topographical Dictionary of Wales (1849)",
   ("Samuel Lewis, British History Online", "Samuel Lewis, British History Online"),
   ("The Welsh used Tomen y Bala as one of a chain of forts; a branch of a Roman road passed near the town, and the "
    "Roman station of Caer Gai lies at the head of the lake; Llywelyn ab Iorwerth built a castle here in 1202, perhaps "
    "near an older castle called Castell Gronw Befr o Benllyn, whose traces lay on the east side of the Dee; a charter "
    "of Edward II, dated at Windsor on 18 February 1311, granted the town to its burgesses in fee-farm for £10 a year, "
    "and a charter of Edward II made it a free borough with a mayor and two bailiffs, a guild merchant, a Saturday "
    "market and two fairs; the borough customs had lapsed by 1849; the Bala Association, the great yearly meeting of "
    "the Calvinistic Methodists, met in the town; their college was founded in 1837, with about twenty students taught "
    "free; the Independent College was set up at Llanuwchllyn in 1842 and moved to Bala that November, helped by the "
    "profits of the Dysgedydd.",
    "Defnyddiodd y Cymry Domen y Bala yn un o gadwyn o amddiffynfeydd; âi cangen o ffordd Rufeinig heibio i’r dref, a "
    "saif gorsaf Rufeinig Caer Gai ym mhen uchaf y llyn; cododd Llywelyn ab Iorwerth gastell yma yn 1202, efallai ger "
    "castell hŷn o’r enw Castell Gronw Befr o Benllyn, yr oedd ei olion ar ochr ddwyreiniol Dyfrdwy; rhoddodd siarter "
    "Edward II, dyddiedig yn Windsor 18 Chwefror 1311, y dref i’w bwrdeisiaid am £10 y flwyddyn, a gwnaeth siarter Edward "
    "II hi’n fwrdeistref rydd gyda maer a dau feili, urdd marsiandïwyr, marchnad ddydd Sadwrn a dwy ffair; roedd arferion "
    "y fwrdeistref wedi darfod erbyn 1849; cynhelid Cymdeithasfa’r Bala, cyfarfod mawr blynyddol y Methodistiaid "
    "Calfinaidd, yn y dref; sefydlwyd eu coleg yn 1837, gyda thua ugain o fyfyrwyr yn cael eu dysgu’n rhad; sefydlwyd "
    "Coleg yr Annibynwyr yn Llanuwchllyn yn 1842 a’i symud i’r Bala y mis Tachwedd hwnnw, gyda help elw’r Dysgedydd."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp52-68")

_c("f9a-bradley-letter", ("Bradley", "Bradley"),
   "Owen Glyndwr and the Last Struggle for Welsh Independence (1901), pp. 183–184, 233 and 295–296",
   ("A. G. Bradley, Internet Archive", "A. G. Bradley, Internet Archive"),
   ("Mortimer, guardian of the rightful heir, his nephew, held lands and castles in the March and the Vale of Clwyd; a "
    "fortnight after the wedding he wrote in French, from Maelienydd on 13 December, to John Greyndor, Hywel Vaughan and "
    "the gentles and commons of Radnor and Presteigne: Owain’s quarrel was to restore King Richard if alive, and if not, "
    "to make his nephew, the right heir, king, while Owain would assert his right in Wales; he judged the quarrel good "
    "and reasonable, and named the lordships lately come into their hands, among them Maelienydd, Gwerthrynion, Rhaeadr, "
    "Arwystli, Cyfeiliog and Caereinion. In the winter of 1404 Owain gathered bards, warriors, priests and counsellors at "
    "Harlech, with his wife, Catrin and Mortimer, his sons Gruffudd and Maredudd, his brother Tudur and John Hanmer; the "
    "husbands of his three married daughters, Herefordshire men, were on the other side. In 1408–1409 Gilbert and John "
    "Talbot besieged Harlech with a thousand men and a great siege train; the sea then reached the foot of the rock, and "
    "the defenders held out with singular valour, attacking the supply boats from Bristol.",
    "Roedd Mortimer, gwarcheidwad yr etifedd cyfiawn, ei nai, yn dal tiroedd a chestyll yn y Mers ac yn Nyffryn Clwyd; "
    "bythefnos wedi’r briodas ysgrifennodd yn Ffrangeg, o Faelienydd ar 13 Rhagfyr, at John Greyndor, Hywel Fychan a "
    "bonedd a gwrêng Maesyfed a Llanandras: amcan cweryl Owain oedd adfer y Brenin Rhisiart os oedd yn fyw, ac os nad "
    "oedd, gwneud ei nai, yr etifedd cyfiawn, yn frenin, tra byddai Owain yn hawlio ei hawl yng Nghymru; barnai fod y "
    "cweryl yn dda a rhesymol, ac enwodd yr arglwyddiaethau a ddaethai i’w dwylo, yn eu plith Maelienydd, Gwerthrynion, "
    "Rhaeadr, Arwystli, Cyfeiliog a Chaereinion. Yng ngaeaf 1404 casglodd Owain feirdd, milwyr, offeiriaid a chynghorwyr "
    "yn Harlech, gyda’i wraig, Catrin a Mortimer, ei feibion Gruffudd a Maredudd, ei frawd Tudur a John Hanmer; roedd gwŷr "
    "ei dair merch briod, gwŷr o swydd Henffordd, ar yr ochr arall. Yn 1408–1409 gwarchaeodd Gilbert a John Talbot ar "
    "Harlech â mil o wŷr a pheiriannau gwarchae mawr; cyrhaeddai’r môr droed y graig bryd hynny, a daliodd yr amddiffynwyr "
    "allan yn hynod ddewr, gan ymosod ar y cychod cyflenwi o Fryste."),
   "https://archive.org/stream/owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt")

_c("f9a-leg-1994sch1", ("legislation.gov.uk", "legislation.gov.uk"),
   "Local Government (Wales) Act 1994, Schedule 1: The New Principal Areas",
   ("The National Archives, legislation.gov.uk", "Yr Archifau Cenedlaethol, legislation.gov.uk"),
   ("Lists each new county and county borough with its English and Welsh names and the 1974 districts it was made "
    "from: Anglesey, Sir Fôn, from Ynys Môn; Caernarfonshire and Merionethshire from Arfon, Dwyfor and Meirionnydd; "
    "Cardiganshire, Sir Aberteifi, from Ceredigion; Carmarthenshire from Carmarthen, Llanelli and Dinefwr; Denbighshire "
    "from Rhuddlan and parts of Glyndŵr and Colwyn; Flintshire from Alyn and Deeside and Delyn; Monmouthshire, Sir "
    "Fynwy, from Monmouth with Llanelly; Pembrokeshire from Preseli Pembrokeshire and South Pembrokeshire; Powys from "
    "Montgomeryshire, Radnorshire and Brecknock, with Llanrhaeadr-ym-Mochnant, Llansilin and Llangedwyn from Glyndŵr; "
    "Swansea, Abertawe; Bridgend, Pen-y-bont ar Ogwr, from Ogwr; Caerphilly from Islwyn and Rhymney Valley; Torfaen, "
    "Tor-faen; the Vale of Glamorgan, Bro Morgannwg; Wrexham, Wrecsam, from Wrexham Maelor. Part III lists the "
    "preserved counties: Clwyd, Dyfed, Gwent, Gwynedd, Mid Glamorgan (Morgannwg Ganol), Powys, South Glamorgan (De "
    "Morgannwg) and West Glamorgan (Gorllewin Morgannwg).",
    "Mae’n rhestru pob sir a bwrdeistref sirol newydd gyda’i henwau Saesneg a Chymraeg a’r dosbarthau o 1974 y’i "
    "gwnaed ohonynt: Sir Fôn o Ynys Môn; Sir Gaernarfon a Meirionnydd o Arfon, Dwyfor a Meirionnydd; Sir Aberteifi o "
    "Geredigion; Sir Gaerfyrddin o Gaerfyrddin, Llanelli a Dinefwr; Sir Ddinbych o Ruddlan a rhannau o Lyndŵr a Cholwyn; "
    "Sir y Fflint o Alun a Glannau Dyfrdwy a Delyn; Sir Fynwy o Fynwy gyda Llanelly; Sir Benfro o Breseli Penfro a De "
    "Penfro; Powys o Drefaldwyn, Maesyfed a Brycheiniog, gyda Llanrhaeadr-ym-Mochnant, Llansilin a Llangedwyn o Lyndŵr; "
    "Abertawe; Pen-y-bont ar Ogwr o Ogwr; Caerffili o Islwyn a Chwm Rhymni; Tor-faen; Bro Morgannwg; Wrecsam o Wrecsam "
    "Maelor. Mae Rhan III yn rhestru’r siroedd cadwedig: Clwyd, Dyfed, Gwent, Gwynedd, Morgannwg Ganol, Powys, De "
    "Morgannwg a Gorllewin Morgannwg."),
   "https://www.legislation.gov.uk/ukpga/1994/19/schedule/1")

_c("f9a-leg-1994s64", ("legislation.gov.uk", "legislation.gov.uk"),
   "Local Government (Wales) Act 1994, section 64: Interpretation",
   ("The National Archives, legislation.gov.uk", "Yr Archifau Cenedlaethol, legislation.gov.uk"),
   ("Defines a ‘preserved county’ as any county created by the 1972 Act as a county in Wales, as it stood immediately "
    "before the passing of the 1994 Act, subject to any redrawing of its boundaries.",
    "Mae’n diffinio ‘sir gadwedig’ fel unrhyw sir a grëwyd gan Ddeddf 1972 yn sir yng Nghymru, fel yr oedd yn union cyn "
    "pasio Deddf 1994, yn amodol ar unrhyw ailosod ar ei ffiniau."),
   "https://www.legislation.gov.uk/ukpga/1994/19/section/64")

_c("f9a-leg-1997", ("legislation.gov.uk", "legislation.gov.uk"),
   "Lieutenancies Act 1997, section 1 and Schedule 1",
   ("The National Archives, legislation.gov.uk", "Yr Archifau Cenedlaethol, legislation.gov.uk"),
   ("A lord-lieutenant is appointed for each county in Wales, and the counties in Wales for this purpose are the "
    "preserved counties, the counties as they stood before the Local Government (Wales) Act 1994.",
    "Penodir arglwydd raglaw ar gyfer pob sir yng Nghymru, a’r siroedd yng Nghymru at y diben hwn yw’r siroedd cadwedig, "
    "y siroedd fel yr oeddent cyn Deddf Llywodraeth Leol (Cymru) 1994."),
   "https://www.legislation.gov.uk/ukpga/1997/23/schedule/1")

_c("f9a-cm-grace", ("BBC Music Magazine", "BBC Music Magazine"),
   "Grace Williams: the Welsh composer with steel in her soul",
   ("Geraint Lewis, classical-music.com", "Geraint Lewis, classical-music.com"),
   ("BBC cameras filmed one of her daily walks on the Barry coast to Cold Knapp, where she came each day to measure her "
    "music against the waves; Barry held the National Eisteddfod in 1920; Elizabeth Maconchy was her closest friend at "
    "the Royal College; her school was evacuated to Grantham in 1939, where the Fantasia of 1940 was written, recorded by "
    "the LSO in 1949; Sea Sketches is dedicated to her parents ‘who had the good sense to set up home on the coast of "
    "Glamorganshire’; she declined Britten’s offer to be his full-time assistant at Aldeburgh; her Violin Concerto, for "
    "Granville Jones of the Delmé Quartet, was first played by the BBC in 1950; her Second Symphony was written in 1956 "
    "for the Hallé to play at the Swansea Festival; in the 1960s she was the doyenne of Welsh musicians; the Missa "
    "Cambrensis was commissioned by the Llandaff Festival for her 65th birthday and has the Beatitudes read from William "
    "Morgan’s Bible of 1588; players called her ‘Williams the Trumpet’; the BBC recorded her revised Second Symphony for "
    "her 70th birthday in 1976, and it was played at her memorial concert in Cardiff City Hall in 1977; Rhiannon "
    "Mathias’s book of 2012 began a full revival.",
    "Ffilmiodd camerâu’r BBC un o’i theithiau cerdded beunyddiol ar arfordir y Barri at Cold Knapp, lle deuai bob dydd i "
    "fesur ei cherddoriaeth yn erbyn y tonnau; cynhaliodd y Barri’r Eisteddfod Genedlaethol yn 1920; Elizabeth Maconchy "
    "oedd ei ffrind pennaf yn y Coleg Brenhinol; symudwyd ei hysgol i Grantham yn 1939, lle ysgrifennwyd Fantasia 1940, "
    "a recordiwyd gan yr LSO yn 1949; cyflwynir Sea Sketches i’w rhieni; gwrthododd gynnig Britten i fod yn gynorthwy-ydd "
    "llawn amser iddo yn Aldeburgh; chwaraewyd ei Choncerto Ffidil, i Granville Jones o Bedwarawd Delmé, gyntaf gan y BBC "
    "yn 1950; ysgrifennwyd ei hail symffoni yn 1956 i’r Hallé ei chwarae yng Ngŵyl Abertawe; yn y 1960au hi oedd prif "
    "gerddor benywaidd Cymru; comisiynwyd y Missa Cambrensis gan Ŵyl Llandaf ar gyfer ei phen-blwydd yn 65, a darllenir "
    "y Gwynfydau ynddi o Feibl William Morgan 1588; galwai’r cerddorion hi’n ‘Williams the Trumpet’; recordiodd y BBC ei "
    "hail symffoni ddiwygiedig ar gyfer ei phen-blwydd yn 70 yn 1976, a chwaraewyd hi yn ei chyngerdd coffa yn Neuadd y "
    "Ddinas, Caerdydd, yn 1977; dechreuodd llyfr Rhiannon Mathias yn 2012 adfywiad llawn."),
   "https://classical-music.com/features/composers/grace-williams-2")

_c("f9a-tycerdd-grace", ("Tŷ Cerdd", "Tŷ Cerdd"), "Grace Williams 1906–77",
   ("Tŷ Cerdd, Music Centre Wales", "Tŷ Cerdd, Canolfan Gerdd Cymru"),
   ("In her later years she wrote more choral and vocal music: the choral suite The Dancers (1951), Ave Maris Stella "
    "(1973) and the aria Fairest of Stars (1973) for soprano and orchestra.",
    "Yn ei blynyddoedd olaf ysgrifennodd ragor o gerddoriaeth gorawl a lleisiol: y gyfres gorawl The Dancers (1951), Ave "
    "Maris Stella (1973) a’r aria Fairest of Stars (1973) i soprano a cherddorfa."),
   "https://www.tycerdd.org/grace-williams")

_c("f9a-nation-gracefest", ("Nation.Cymru", "Nation.Cymru"),
   "Festival to celebrate pioneering Welsh composer Grace Williams",
   ("Nation.Cymru", "Nation.Cymru"),
   ("A Grace Williams Festival is to be held in Barry in February 2027, with concerts, recitals, talks, heritage walks, "
    "art workshops and film screenings, exploring her bond with Barry and the Vale of Glamorgan; among her best-known "
    "works is The Ballad of the Mari Lwyd.",
    "Cynhelir Gŵyl Grace Williams yn y Barri ym mis Chwefror 2027, gyda chyngherddau, datganiadau, sgyrsiau, teithiau "
    "treftadaeth, gweithdai celf a ffilmiau, yn archwilio ei pherthynas â’r Barri a Bro Morgannwg; ymhlith ei gweithiau "
    "mwyaf adnabyddus mae The Ballad of the Mari Lwyd."),
   "https://nation.cymru/culture/festival-to-celebrate-pioneering-welsh-composer-grace-williams/")

_c("f9a-codecs-armes", ("CODECS", "CODECS"),
   "Williams 1972: Armes Prydein. The Prophecy of Britain from the Book of Taliesin",
   ("CODECS, online database and e-resources for Celtic studies", "CODECS, cronfa ddata ar-lein"),
   ("Ifor Williams’s Welsh edition of 1955 was given an English version by Rachel Bromwich, published by the Dublin "
    "Institute for Advanced Studies in 1972 as volume 6 of its Mediaeval and Modern Welsh Series.",
    "Cafodd golygiad Cymraeg Ifor Williams o 1955 fersiwn Saesneg gan Rachel Bromwich, a gyhoeddwyd gan Sefydliad Astudiaethau "
    "Uwch Dulyn yn 1972 yn chweched gyfrol ei Mediaeval and Modern Welsh Series."),
   "https://codecs.vanhamel.nl/Williams_1972")

_c("f9a-dp-humphries", ("Daily Post", "Daily Post"), "Prince bomb Martyrs ‘also blasted club’, book claims",
   ("Daily Post (North Wales Live)", "Daily Post (North Wales Live)"),
   ("From John Humphries’s book Freedom Fighters: Wales’s Forgotten ‘War’ 1963–1993: MAC had five active cells in "
    "north Wales and three in the south, with John Jenkins the only contact between them; only Jenkins knew who they "
    "were, which Humphries says is why he changed his plea at his trial and went to prison for ten years; papers show "
    "Harold Wilson asked for decoy trains to run before the royal train.",
    "O lyfr John Humphries, Freedom Fighters: Wales’s Forgotten ‘War’ 1963–1993: roedd gan MAC bum cell weithredol yn y "
    "gogledd a thair yn y de, gyda John Jenkins yr unig gyswllt rhyngddynt; dim ond Jenkins a wyddai pwy oeddent, a dyna "
    "pam, medd Humphries, y newidiodd ei ble yn ei achos a mynd i’r carchar am ddeng mlynedd; dengys papurau i Harold "
    "Wilson ofyn am drenau gau i redeg o flaen y trên brenhinol."),
   "https://www.dailypost.co.uk/news/north-wales-news/prince-bomb-martyrs-also-blasted-2803874")

_c("f9a-dp-2019", ("Daily Post", "Daily Post"),
   "Royal investiture bombers: memorial bid rejected (2019)",
   ("Daily Post (North Wales Live)", "Daily Post (North Wales Live)"),
   ("A parade is held through Abergele each year in memory of Alwyn Jones and George Taylor, organised by Balchder "
    "Cymru, re-introduced in 2009 as Aberth Abergele, the Abergele Sacrifice; John Jenkins laid a wreath at the "
    "gravestone of William Alwyn Jones in St Michael’s church cemetery; in 2019 the organisers asked the town council "
    "to support a plaque reading ‘Cofiwch 1/7/69 Aberth Abergele Alwyn Jones, George Taylor’, and the councillors did not "
    "support it; the organiser wrote that what happened ‘will never go away and will never be forgotten’.",
    "Cynhelir gorymdaith drwy Abergele bob blwyddyn er cof am Alwyn Jones a George Taylor, wedi’i threfnu gan Balchder "
    "Cymru, a ailgychwynnwyd yn 2009 fel Aberth Abergele; gosododd John Jenkins dorch ar fedd William Alwyn Jones ym "
    "mynwent eglwys San Mihangel; yn 2019 gofynnodd y trefnwyr i gyngor y dref gefnogi plac yn dweud ‘Cofiwch 1/7/69 "
    "Aberth Abergele Alwyn Jones, George Taylor’, ac ni chefnogodd y cynghorwyr ef; ysgrifennodd y trefnydd na fyddai’r "
    "hyn a ddigwyddodd byth yn mynd ymaith nac yn cael ei anghofio."),
   "https://www.dailypost.co.uk/news/north-wales-news/prince-charles-royal-investiture-bombers-16012578")

_c("f9a-dp-2020", ("Daily Post", "Daily Post"),
   "Investiture bomb campaign plotter remembered as ‘one of Wales’ greatest patriots’ (2020)",
   ("Daily Post (North Wales Live)", "Daily Post (North Wales Live)"),
   ("John Barnard Jenkins died at Wrexham Maelor Hospital aged 87; his biographer Dr Wyn Thomas wrote John Jenkins: The "
    "Reluctant Revolutionary?; Owain Williams, one of the founders of MAC, said Jenkins valued human life and was very "
    "disturbed by the death of two of his comrades, and called him ‘a very unassuming and quiet person’.",
    "Bu farw John Barnard Jenkins yn Ysbyty Maelor Wrecsam yn 87 oed; ysgrifennodd ei gofiannydd, Dr Wyn Thomas, John "
    "Jenkins: The Reluctant Revolutionary?; dywedodd Owain Williams, un o sefydlwyr MAC, fod Jenkins yn rhoi gwerth ar "
    "fywyd dynol a’i fod wedi ei gythryblu’n fawr gan farwolaeth dau o’i gymrodyr, a’i alw’n ddyn diymhongar a thawel."),
   "https://www.dailypost.co.uk/news/north-wales-news/prince-charles-investiture-bomb-campaign-19485643")

_c("f9a-mt-recorde", ("MacTutor", "MacTutor"), "Robert Recorde",
   ("MacTutor History of Mathematics, University of St Andrews", "MacTutor History of Mathematics, Prifysgol St Andrews"),
   ("The title of The Whetstone of Witte is a pun: cosa, ‘thing’, stood for the unknown in early algebra, algebraists "
    "were called cossists and Rudolff’s first German algebra of 1525 was called Coss, while cos is Latin for a whetstone; "
    "the book was dedicated to the Muscovy Company, founded in 1555 and seeking the North-east Passage, which Recorde "
    "seems to have advised on navigation; it was the second part of his arithmetic, after The Grounde of Artes, and "
    "covers roots, equations and surds; B. Hughes argues that Scheubel’s Algebrae compendiosa (Paris, 1551) was its "
    "chief source; the sign = was not at once popular, and ae, from aequalis, was widely used into the 1700s.",
    "Mae teitl The Whetstone of Witte yn chwarae ar eiriau: cosa, ‘peth’, oedd yr anhysbys mewn algebra cynnar, gelwid "
    "algebrwyr yn cossists ac enw algebra Almaeneg gyntaf Rudolff yn 1525 oedd Coss, tra bo cos yn Lladin am hogfaen; "
    "cyflwynwyd y llyfr i Gwmni Muscovy, a sefydlwyd yn 1555 ac a chwiliai am y Llwybr Gogledd-ddwyreiniol, ac mae’n "
    "debyg i Recorde ei gynghori ar fordwyo; ail ran ei rifyddeg ydoedd, ar ôl The Grounde of Artes, ac mae’n trafod "
    "ail israddau, hafaliadau a swrdiau; dadleua B. Hughes mai Algebrae compendiosa Scheubel (Paris, 1551) oedd ei brif "
    "ffynhonnell; ni fu’r arwydd = yn boblogaidd ar unwaith, a defnyddiwyd ae, o aequalis, yn eang hyd y 1700au."),
   "https://mathshistory.st-andrews.ac.uk/Biographies/Recorde/")

_c("f9a-mt-equal", ("Miller", "Miller"), "Earliest Uses of Symbols of Relation",
   ("Jeff Miller, MacTutor History of Mathematics", "Jeff Miller, MacTutor History of Mathematics"),
   ("Before Recorde, equality was written with a word such as aequales or gleich; Recorde wrote of ‘a paire of "
    "parralles, or Gemowe lines of one lengthe’ and drew a longer sign than today’s; it did not appear in print again "
    "until 1618, in an anonymous appendix, very probably by Oughtred, to Edward Wright’s English translation of Napier’s "
    "Descriptio, and it came back in 1631 in the work of Thomas Harriot and William Oughtred; a manuscript at Bologna "
    "suggests the sign was also developed there on its own.",
    "Cyn Recorde, ysgrifennid cydraddoldeb â gair megis aequales neu gleich; ysgrifennodd Recorde am ‘a paire of "
    "parralles, or Gemowe lines of one lengthe’ a thynnu arwydd hwy na’r un heddiw; ni welwyd ef mewn print eto hyd 1618, "
    "mewn atodiad dienw, gan Oughtred yn ôl pob tebyg, i gyfieithiad Saesneg Edward Wright o Descriptio Napier, a daeth "
    "yn ôl yn 1631 yng ngwaith Thomas Harriot a William Oughtred; awgryma llawysgrif yn Bologna i’r arwydd gael ei "
    "ddatblygu yno hefyd ar ei ben ei hun."),
   "https://mathshistory.st-andrews.ac.uk/Miller/mathsym/relation/")

_c("f9a-dwb-recorde", ("DWB", "Y Bywgraffiadur"), "Recorde, Robert (c. 1512–1558), mathematician and physician",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("The older article says his family seems to have lived at the Maudlins, a medieval foundation just outside the walls "
    "of Tenby; he was the pioneer of mathematical writers in England, the first to write on arithmetic, algebra and "
    "geometry, and his books ran through many editions in the sixteenth and seventeenth centuries; he explained eclipses "
    "of the sun and moon on the Copernican system, which he was one of the first in England to adopt. The newer article "
    "lists Jack Williams’s Robert Recorde: Tudor Polymath (2011), Gareth Roberts and Fenny Smith’s Robert Recorde: The "
    "Life and Times of a Tudor Mathematician (Cardiff, 2012), and facsimiles of all his books (2009–2011).",
    "Dywed yr erthygl hŷn i’w deulu fyw, mae’n debyg, yn y Maudlins, sefydliad canoloesol ychydig y tu allan i furiau "
    "Dinbych-y-pysgod; ef oedd arloeswr yr awduron mathemategol yn Lloegr, y cyntaf i ysgrifennu ar rifyddeg, algebra a "
    "geometreg, ac aeth ei lyfrau drwy lawer argraffiad yn yr unfed a’r ail ganrif ar bymtheg; esboniodd ddiffyg ar yr "
    "haul a’r lleuad ar gyfundrefn Copernicus, ac roedd ymhlith y cyntaf yn Lloegr i’w derbyn. Mae’r erthygl newydd yn "
    "rhestru Robert Recorde: Tudor Polymath gan Jack Williams (2011), Robert Recorde: The Life and Times of a Tudor "
    "Mathematician gan Gareth Roberts a Fenny Smith (Caerdydd, 2012), a ffacsimilïau o’i holl lyfrau (2009–2011)."),
   "https://biography.wales/article/s11-RECO-ROB-1558")

_c("f9a-pcw-tenby", ("People’s Collection Wales", "Casgliad y Werin Cymru"), "St Mary’s Church, Tenby, Pembrokeshire",
   ("People’s Collection Wales", "Casgliad y Werin Cymru"),
   ("St Mary’s is the largest medieval parish church in Wales, a witness to the wealth of late medieval Tenby; its "
    "spire rises to about 45 metres; inside is a memorial to the mathematician Robert Recorde, inventor of the equals "
    "sign.",
    "Eglwys y Santes Fair yw’r eglwys blwyf ganoloesol fwyaf yng Nghymru, yn dyst i gyfoeth Dinbych-y-pysgod ar ddiwedd "
    "yr Oesoedd Canol; mae ei meindwr yn codi i tua 45 metr; y tu mewn mae cofeb i’r mathemategydd Robert Recorde, "
    "dyfeisiwr yr arwydd hafal."),
   "https://www.peoplescollection.wales/items/1607806")


# ---------------------------------------------------------------- Mark Hughes
ADD["person:mark-hughes"] = dict(
    en=[
        "## Chelsea and the Last Years as a Player",
        "From the village where the Football Association of Wales was given its name, Mark Hughes went on to the great "
        "grounds of Europe, and he was still winning trophies long after most forwards have stopped. In 1995 he joined "
        "Chelsea for £1.5 million. In 1997 he won his fourth FA Cup winner’s medal, as Chelsea beat Middlesbrough 2–0, "
        "and in 1998 he won a second European Cup Winners’ Cup.[[cite:f9a-sky-hughes]]",
        "Before the 1998–99 season he moved to Southampton. In March 2000 he joined Everton, and that October he went "
        "on a free transfer to Blackburn Rovers, where he helped the club win promotion to the Premiership. In the next "
        "season Blackburn kept their place, won the Worthington Cup and earned a place in Europe. In May 2002, at the "
        "age of 38, he retired as a player.[[cite:f9a-sky-hughes]]",
        "## Manager of Wales",
        "By then he had already taken charge of his country. In 1999, while he was still playing, he was appointed "
        "Wales manager for the last two qualifying games of the European Championship. On 25 November 1999 he agreed a "
        "contract of four and a half years, the first eighteen months of it part-time, so that he could manage Wales "
        "and play at the same time.[[cite:f9a-sky-hughes]]",
        "The finest night of his years in charge came on 16 October 2002, when Wales beat Italy 2–1 in a European "
        "Championship qualifier. In 2003 a 1–1 draw with Finland made sure of a play-off place for Euro 2004, and Wales "
        "stood one tie away from the finals. Russia won the play-off on 20 November 2003, and Hughes said straight away "
        "that he wanted to stay on. On 12 June 2004 he was made an OBE in the Queen’s Birthday Honours.[[cite:f9a-sky-hughes]]",
        "## From Blackburn to Craven Cottage",
        "On 15 September 2004 he went back to Blackburn, this time as manager. In his first season he kept the club safe "
        "and took them to an FA Cup semi-final, lost to Arsenal. In 2005–06 Blackburn finished sixth and qualified for "
        "the UEFA Cup, and in 2007 they were in the UEFA Cup again.[[cite:f9a-sky-hughes]]",
        "On 4 June 2008 he was appointed manager of Manchester City. That September the club was bought by new owners "
        "from Abu Dhabi, and City signed Robinho from Real Madrid for a British record fee of £32.5 million. In his "
        "first season City finished tenth and reached the quarter-final of the UEFA Cup, where Hamburg beat them 4–3 on "
        "aggregate. His time at City ended in December 2009, and on 29 July 2010 he became manager of Fulham. In May "
        "2011 Fulham finished eighth in the Premier League and won a place in the Europa League through the fair play "
        "table.[[cite:f9a-sky-hughes]]",
        "## Sparky’s Place in Welsh Football",
        "The boy from Ruabon who chose his own nickname from a comic became one of the great names of the Welsh game. "
        "The Welsh Sports Hall of Fame counts him among its members: he won league, European and FA Cup medals with "
        "Manchester United, Chelsea and Blackburn, played for Everton, Southampton, Barcelona and Bayern Munich, won 72 "
        "caps and scored 16 goals for Wales, and went on to manage his country.[[cite:g60-wshof-hughes]] He is still "
        "remembered as the first player ever to be voted the players’ Player of the Year twice.[[cite:g60-fft-pfa]]",
    ],
    cy=[
        "## Chelsea a’r blynyddoedd olaf fel chwaraewr",
        "O’r pentref lle cafodd Cymdeithas Bêl-droed Cymru ei henw, aeth Mark Hughes ymlaen i feysydd mawr Ewrop, ac "
        "roedd yn dal i ennill tlysau ymhell wedi i’r rhan fwyaf o flaenwyr roi’r gorau iddi. Yn 1995 ymunodd â Chelsea "
        "am £1.5 miliwn. Yn 1997 enillodd ei bedwaredd fedal enillydd Cwpan FA, wrth i Chelsea guro Middlesbrough 2–0, "
        "ac yn 1998 enillodd ail Gwpan Enillwyr Cwpanau Ewrop.[[cite:f9a-sky-hughes]]",
        "Cyn tymor 1998–99 symudodd i Southampton. Ym mis Mawrth 2000 ymunodd ag Everton, a’r mis Hydref hwnnw aeth i "
        "Blackburn Rovers heb ffi, lle helpodd y clwb i ennill dyrchafiad i’r Uwch Gynghrair. Y tymor wedyn cadwodd "
        "Blackburn eu lle, enillwyd Cwpan Worthington a lle yn Ewrop. Ym mis Mai 2002, yn 38 oed, ymddeolodd fel "
        "chwaraewr.[[cite:f9a-sky-hughes]]",
        "## Rheolwr Cymru",
        "Erbyn hynny roedd eisoes wedi cymryd yr awenau dros ei wlad. Yn 1999, ac yntau’n dal i chwarae, fe’i penodwyd "
        "yn rheolwr Cymru ar gyfer dwy gêm ragbrofol olaf Pencampwriaeth Ewrop. Ar 25 Tachwedd 1999 cytunodd ar gytundeb "
        "pedair blynedd a hanner, y deunaw mis cyntaf ohono’n rhan-amser, er mwyn iddo allu rheoli Cymru a chwarae yr un "
        "pryd.[[cite:f9a-sky-hughes]]",
        "Daeth noson orau ei gyfnod wrth y llyw ar 16 Hydref 2002, pan gurodd Cymru’r Eidal 2–1 mewn gêm ragbrofol ym "
        "Mhencampwriaeth Ewrop. Yn 2003 sicrhaodd gêm gyfartal 1–1 â’r Ffindir le yng ngemau ail gyfle Ewro 2004, a "
        "safai Cymru un rownd o’r rowndiau terfynol. Rwsia a enillodd y gemau ail gyfle ar 20 Tachwedd 2003, a dywedodd "
        "Hughes ar unwaith ei fod am aros. Ar 12 Mehefin 2004 fe’i gwnaed yn OBE yn Anrhydeddau Pen-blwydd y "
        "Frenhines.[[cite:f9a-sky-hughes]]",
        "## O Blackburn i Craven Cottage",
        "Ar 15 Medi 2004 aeth yn ôl i Blackburn, y tro hwn yn rheolwr. Yn ei dymor cyntaf cadwodd y clwb yn ddiogel a’u "
        "harwain i rownd gynderfynol Cwpan FA, a gollwyd i Arsenal. Yn 2005–06 gorffennodd Blackburn yn chweched ac "
        "ennill lle yng Nghwpan UEFA, ac yn 2007 roeddent yng Nghwpan UEFA eto.[[cite:f9a-sky-hughes]]",
        "Ar 4 Mehefin 2008 fe’i penodwyd yn rheolwr Manchester City. Y mis Medi hwnnw prynwyd y clwb gan berchnogion "
        "newydd o Abu Dhabi, ac arwyddodd City Robinho o Real Madrid am ffi record Brydeinig o £32.5 miliwn. Yn ei dymor "
        "cyntaf gorffennodd City yn ddegfed a chyrraedd rownd wyth olaf Cwpan UEFA, lle curodd Hamburg hwy 4–3 dros ddwy "
        "gêm. Daeth ei gyfnod yn City i ben ym mis Rhagfyr 2009, ac ar 29 Gorffennaf 2010 daeth yn rheolwr Fulham. Ym mis "
        "Mai 2011 gorffennodd Fulham yn wythfed yn yr Uwch Gynghrair ac ennill lle yng Nghynghrair Europa drwy’r tabl "
        "chwarae teg.[[cite:f9a-sky-hughes]]",
        "## Lle Sparky ym mhêl-droed Cymru",
        "Daeth y bachgen o Riwabon a ddewisodd ei lysenw ei hun o gomic yn un o enwau mawr y gêm yng Nghymru. Mae Oriel "
        "Anfarwolion Chwaraeon Cymru yn ei gyfrif ymhlith ei haelodau: enillodd fedalau’r gynghrair, Ewrop a Chwpan FA "
        "gyda Manchester United, Chelsea a Blackburn, chwaraeodd i Everton, Southampton, Barcelona a Bayern Munich, "
        "enillodd 72 o gapiau a sgorio 16 gôl dros Gymru, ac aeth ymlaen i reoli ei wlad.[[cite:g60-wshof-hughes]] Fe’i "
        "cofir o hyd fel y chwaraewr cyntaf erioed i gael ei ddewis yn Chwaraewr y Flwyddyn y chwaraewyr "
        "ddwywaith.[[cite:g60-fft-pfa]]",
    ],
)

# ---------------------------------------------------------------- Gwrgystu and Llanrwst
ADD["battle:gwrgystu"] = dict(
    en=[
        "## Owain’s Book of Kings",
        "With the north left in peace after Llanrwst, Owain ap Hywel turned to a different kind of work: setting down "
        "in writing the rights of his house. Lloyd shows that the chronicle and the royal pedigrees kept in Harleian MS "
        "3859 were both put together in Owain’s reign, though the copy that survives is later. The chronicle was based "
        "on the annals kept at St Davids.[[cite:f9a-lloyd-954]]",
        "The first pedigree is Owain’s own, tracing his line back through Rhodri the Great to Maelgwn and Cunedda. The "
        "second is his mother’s, going back to Voteporix of Dyfed and to his father, Agricola of the Long Hand. Then "
        "come the lines of the old kings of Powys, Strathclyde, Morgannwg, Ceredigion and Meirionnydd, but not one of "
        "them is brought down to Owain’s own day, and there is no word of Idwal and his sons. Lloyd thought that Owain "
        "wished to show himself the one rightful heir of the ancient royal lines, north and south alike.[[cite:f9a-lloyd-954]]",
        "## Owain and Einion Turn South",
        "Yet Owain never again marched on Gwynedd. Lloyd notes that he took no steps after the battle of Llanrwst to "
        "press his claim there. He and his son Einion turned their strength towards Morgannwg instead. In 960 Owain "
        "crossed the Tawe into the border cantref of Gorfynydd, and in 970 and again in 977 Einion carried war into "
        "Gower.[[cite:f9a-lloyd-954]]",
        "Einion fell in Gwent in 984, and as Owain grew old his place in the field was taken by another son, Maredudd. "
        "Owain himself ruled Deheubarth until his death in 988, the sole heir of Cadell ap Rhodri and of the old line of "
        "Dyfed.[[cite:f9a-lloyd-954]]",
        "## The Sons of Idwal in Gwynedd",
        "In the north the victors of Llanrwst held Gwynedd, but the two brothers could not share it for long. In 969 "
        "Ieuaf was taken prisoner by his brother Iago, and he seems to have stayed a captive until 988. In 973, when the "
        "kings of Britain met the English king Edgar at Chester, Iago ab Idwal is the one Welsh name that tradition keeps "
        "among them.[[cite:f9a-lloyd-954]]",
        "Then the wheel turned again. In 979 Iago was taken captive by his nephew, Hywel ab Ieuaf, the same Hywel whom "
        "the triad remembers being fetched from Maen Gwynedd. Hywel ruled Gwynedd for six years, and on his death in 985 "
        "his brother Cadwallon followed him. In 986 Maredudd ab Owain came north, Cadwallon fell, and for a time "
        "north and south were joined under one king. When Maredudd died, Cynan ap Hywel ab Ieuaf won Gwynedd back for "
        "the house of Idwal and ruled it from 999 to 1005.[[cite:f9a-lloyd-954]]",
        "## What Llanrwst Decided",
        "So the fight by the Conwy settled the question for a generation. The house of Idwal kept Gwynedd, and when a "
        "king of the south ruled the north again, it was not Owain but his son Maredudd, thirty-two years after "
        "Llanrwst. The Bruts call Maredudd ‘clotuorussaf vrenhin y brytanyeit’, the most famous king of the Britons. "
        "The two houses that had met in the Conwy valley in 954 went on, between them, to give Wales its kings for "
        "the rest of the age.[[cite:f9a-lloyd-954]]",
    ],
    cy=[
        "## Llyfr brenhinoedd Owain",
        "Gyda’r gogledd yn cael llonydd wedi Llanrwst, trodd Owain ap Hywel at waith o fath arall: cofnodi hawliau ei dŷ "
        "ar glawr. Dengys Lloyd i’r cronicl a’r achau brenhinol a gedwir yn Harleian MS 3859 gael eu llunio ill dau yn "
        "nheyrnasiad Owain, er bod y copi sydd wedi goroesi yn ddiweddarach. Seiliwyd y cronicl ar y cofnodion a gedwid "
        "yn Nhyddewi.[[cite:f9a-lloyd-954]]",
        "Ach Owain ei hun yw’r gyntaf, yn olrhain ei linach yn ôl drwy Rodri Mawr i Faelgwn a Chunedda. Ach ei fam yw’r "
        "ail, yn mynd yn ôl i Voteporix o Ddyfed ac at ei dad yntau, Agricola Law Hir. Yna daw llinachau hen frenhinoedd "
        "Powys, Ystrad Clud, Morgannwg, Ceredigion a Meirionnydd, ond ni ddygir yr un ohonynt i lawr i ddyddiau Owain ei "
        "hun, ac nid oes sôn am Idwal a’i feibion. Credai Lloyd fod Owain am ddangos mai ef oedd unig etifedd cyfiawn yr "
        "hen linachau brenhinol, yn y gogledd a’r de fel ei gilydd.[[cite:f9a-lloyd-954]]",
        "## Owain ac Einion yn troi tua’r de",
        "Eto ni orymdeithiodd Owain ar Wynedd byth wedyn. Noda Lloyd na wnaeth ddim wedi brwydr Llanrwst i bwyso ei hawl "
        "yno. Trodd ef a’i fab Einion eu nerth tuag at Forgannwg yn hytrach. Yn 960 croesodd Owain afon Tawe i gantref "
        "Gorfynydd ar y ffin, ac yn 970 ac eto yn 977 dug Einion ryfel i Ŵyr.[[cite:f9a-lloyd-954]]",
        "Syrthiodd Einion yng Ngwent yn 984, ac wrth i Owain heneiddio cymerwyd ei le ar faes y gad gan fab arall, "
        "Maredudd. Teyrnasodd Owain ei hun ar Ddeheubarth hyd ei farw yn 988, unig etifedd Cadell ap Rhodri a hen linach "
        "Dyfed.[[cite:f9a-lloyd-954]]",
        "## Meibion Idwal yng Ngwynedd",
        "Yn y gogledd daliai buddugwyr Llanrwst Wynedd, ond ni allai’r ddau frawd ei rhannu’n hir. Yn 969 daliwyd Ieuaf "
        "yn garcharor gan ei frawd Iago, ac mae’n debyg iddo aros yn gaeth hyd 988. Yn 973, pan gyfarfu brenhinoedd "
        "Prydain â’r brenin Seisnig Edgar yng Nghaer, Iago ab Idwal yw’r unig enw Cymreig a gadwodd traddodiad yn eu "
        "plith.[[cite:f9a-lloyd-954]]",
        "Yna trodd y rhod eto. Yn 979 daliwyd Iago gan ei nai, Hywel ab Ieuaf, yr un Hywel y mae’r triawd yn cofio ei "
        "gyrchu o Faen Gwynedd. Teyrnasodd Hywel ar Wynedd am chwe blynedd, ac ar ei farw yn 985 dilynwyd ef gan ei frawd "
        "Cadwallon. Yn 986 daeth Maredudd ab Owain i’r gogledd, syrthiodd Cadwallon, ac am gyfnod unwyd y gogledd a’r de "
        "dan un brenin. Pan fu farw Maredudd, enillodd Cynan ap Hywel ab Ieuaf Wynedd yn ôl i dŷ Idwal a’i rheoli o 999 "
        "hyd 1005.[[cite:f9a-lloyd-954]]",
        "## Yr hyn a benderfynodd Llanrwst",
        "Felly setlodd yr ymladd ger Conwy y cwestiwn am genhedlaeth. Cadwodd tŷ Idwal Wynedd, a phan reolodd brenin o’r "
        "de y gogledd eto, nid Owain ydoedd ond ei fab Maredudd, ddeuddeng mlynedd ar hugain wedi Llanrwst. Geilw’r "
        "Brutiau Faredudd yn ‘clotuorussaf vrenhin y brytanyeit’, brenin enwocaf y Brytaniaid. Aeth y ddau dŷ a "
        "gyfarfu yn nyffryn Conwy yn 954 ymlaen, rhyngddynt, i roi i Gymru ei brenhinoedd am weddill yr oes.[[cite:f9a-lloyd-954]]",
    ],
)

# ---------------------------------------------------------------- Y Bala
ADD["place:ybala"] = dict(
    en=[
        "## A Castle by the Lake",
        "Long before anyone counted the gwyniad, the place where the Dee runs out of Llyn Tegid was a place worth "
        "guarding. Samuel Lewis wrote in 1849 that the Cymry used the great mound of Tomen y Bala as one of a chain of "
        "forts across this part of the country. A branch of a Roman road passed through or very near the town, and at "
        "the head of the lake stood the Roman station now called Caer Gai.[[cite:f9a-lewis-bala]]",
        "In 1202 Llywelyn ab Iorwerth, Prince of North Wales, built a castle here, probably on or near the site of an "
        "older stronghold called Castell Gronw Befr o Benllyn. In Lewis’s day its remains could still be traced on the "
        "eastern side of the Dee, close to the point where the river leaves the lake.[[cite:f9a-lewis-bala]]",
        "## The Borough of 1311",
        "The town that grew up beside the lake soon had its own rights. The oldest surviving charter, given by Edward II "
        "at Windsor on 18 February 1311, granted the town to its burgesses for ever, for a rent of £10 a year paid to the "
        "Exchequer at Caernarfon. A charter of Edward II made Bala a free borough, with a mayor and two bailiffs, freedom "
        "from tolls, a guild of merchants, a market every Saturday and two fairs a year.[[cite:f9a-lewis-bala]]",
        "Those old borough customs had lapsed by 1849, but Bala was still the place where the spring assizes and the "
        "quarter sessions for Meirionnydd were held. The Saturday market was well attended, and Lewis noted that the "
        "fair in July was a great fair for lambs.[[cite:f9a-lewis-bala]]",
        "## The Colleges of Bala",
        "The town of Thomas Charles became, in the generation after him, a town of colleges. The great yearly meeting "
        "of the Calvinistic Methodists of Wales, the Bala Association, was held here, and in 1837 the Methodists "
        "founded a college at Bala to train ministers and schoolmasters. Lewis counted about twenty students, taught "
        "free of charge.[[cite:f9a-lewis-bala]]",
        "The man behind it was Lewis Edwards. On 30 December 1836 he married Jane Charles, a granddaughter of Thomas "
        "Charles, and the next year he and his brother-in-law David Charles opened a school at Bala that was soon "
        "adopted as the training school for Methodist ministers. He was its principal for fifty years and convinced his "
        "denomination of the worth of an educated ministry, and he was buried at Llanycil, near the grave of Thomas "
        "Charles.[[cite:g12-dwb-ledwards]]",
        "The Independents followed. Their college was set up at Llanuwchllyn in 1842 and moved to Bala that November, "
        "paid for by gifts and by the profits of the magazine Y Dysgedydd, ‘the Instructor’.[[cite:f9a-lewis-bala]] Its "
        "later principal, Michael D. Jones, was the man who led the way to Patagonia.[[cite:pi-mdj-dwb]] So the small "
        "town at the end of the lake, where a girl once walked to buy a Bible, became a place where Wales trained the "
        "men who would preach and teach across the whole country.",
    ],
    cy=[
        "## Castell ger y llyn",
        "Ymhell cyn i neb gyfrif y gwyniad, roedd y fan lle llifa Dyfrdwy allan o Lyn Tegid yn werth ei gwarchod. "
        "Ysgrifennodd Samuel Lewis yn 1849 i’r Cymry ddefnyddio twmpath mawr Tomen y Bala yn un o gadwyn o amddiffynfeydd "
        "ar draws y rhan hon o’r wlad. Âi cangen o ffordd Rufeinig drwy’r dref neu’n agos iawn ati, ac ym mhen uchaf y "
        "llyn safai’r orsaf Rufeinig a elwir heddiw yn Gaer Gai.[[cite:f9a-lewis-bala]]",
        "Yn 1202 cododd Llywelyn ab Iorwerth, Tywysog Gogledd Cymru, gastell yma, ar safle neu ger safle amddiffynfa hŷn, "
        "yn ôl pob tebyg, o’r enw Castell Gronw Befr o Benllyn. Yn nyddiau Lewis gellid olrhain ei olion o hyd ar ochr "
        "ddwyreiniol Dyfrdwy, yn agos i’r fan lle gadawa’r afon y llyn.[[cite:f9a-lewis-bala]]",
        "## Bwrdeistref 1311",
        "Cyn hir roedd gan y dref a dyfodd ger y llyn ei hawliau ei hun. Rhoddodd y siarter hynaf sydd wedi goroesi, gan "
        "Edward II yn Windsor ar 18 Chwefror 1311, y dref i’w bwrdeisiaid am byth, am rent o £10 y flwyddyn i’r Trysorlys "
        "yng Nghaernarfon. Gwnaeth siarter gan Edward II y Bala’n fwrdeistref rydd, gyda maer a dau feili, rhyddid rhag "
        "tollau, urdd o farsiandïwyr, marchnad bob dydd Sadwrn a dwy ffair y flwyddyn.[[cite:f9a-lewis-bala]]",
        "Roedd yr hen arferion bwrdeistrefol hynny wedi darfod erbyn 1849, ond y Bala oedd y fan o hyd lle cynhelid "
        "brawdlys y gwanwyn a’r sesiwn chwarter ar gyfer Meirionnydd. Roedd y farchnad ddydd Sadwrn yn llawn, a nododd "
        "Lewis fod ffair mis Gorffennaf yn ffair fawr i ŵyn.[[cite:f9a-lewis-bala]]",
        "## Colegau’r Bala",
        "Daeth tref Thomas Charles, yn y genhedlaeth ar ei ôl, yn dref colegau. Yma y cynhelid cyfarfod mawr blynyddol "
        "Methodistiaid Calfinaidd Cymru, Cymdeithasfa’r Bala, ac yn 1837 sefydlodd y Methodistiaid goleg yn y Bala i "
        "hyfforddi gweinidogion ac ysgolfeistri. Cyfrifodd Lewis tua ugain o fyfyrwyr, yn cael eu dysgu’n "
        "rhad.[[cite:f9a-lewis-bala]]",
        "Y dyn y tu ôl iddo oedd Lewis Edwards. Ar 30 Rhagfyr 1836 priododd Jane Charles, wyres i Thomas Charles, a’r "
        "flwyddyn wedyn agorodd ef a’i frawd-yng-nghyfraith David Charles ysgol yn y Bala a fabwysiadwyd cyn hir yn ysgol "
        "hyfforddi i weinidogion y Methodistiaid. Bu’n brifathro arni am hanner can mlynedd ac argyhoeddodd ei enwad o "
        "werth gweinidogaeth addysgedig, a chladdwyd ef yn Llanycil, ger bedd Thomas Charles.[[cite:g12-dwb-ledwards]]",
        "Dilynodd yr Annibynwyr. Sefydlwyd eu coleg hwy yn Llanuwchllyn yn 1842 a’i symud i’r Bala y mis Tachwedd hwnnw, "
        "wedi’i dalu gan roddion a chan elw’r cylchgrawn Y Dysgedydd.[[cite:f9a-lewis-bala]] Ei brifathro diweddarach, "
        "Michael D. Jones, oedd y dyn a arweiniodd y ffordd i Batagonia.[[cite:pi-mdj-dwb]] Felly daeth y dref fach ym "
        "mhen y llyn, lle cerddodd merch unwaith i brynu Beibl, yn lle i Gymru hyfforddi’r dynion a fyddai’n pregethu ac "
        "yn dysgu drwy’r wlad i gyd.",
    ],
)

# ---------------------------------------------------------------- Catrin Glyndŵr
ADD["person:catrin-glyndwr"] = dict(
    en=[
        "## A Letter From Maelienydd",
        "Catrin’s marriage is best understood through the words her husband wrote in its first weeks. A fortnight "
        "after the wedding, Edmund Mortimer wrote a letter in French to the people of his lands in Radnor, and it has "
        "survived. It was written at Maelienydd on 13 December and sent to John Greyndor, Hywel Vaughan, and all the "
        "gentles and commons of Radnor and Presteigne.[[cite:f9a-bradley-letter]]",
        "In it he told them that Owain Glyndŵr had raised a quarrel whose aim was to restore King Richard to his crown "
        "if he was still alive, and if not, to make Mortimer’s nephew, the right heir, King of England, while Owain "
        "would assert his own right in Wales. Mortimer wrote that he found the quarrel ‘good and reasonable’ and had "
        "joined it. He added that the lordships of Maelienydd, Gwerthrynion, Rhaeadr, Arwystli, Cyfeiliog and "
        "Caereinion had lately come into their hands.[[cite:f9a-bradley-letter]]",
        "## Married Near the Throne",
        "The letter shows why Catrin’s marriage mattered so much. Her husband was the guardian of the rightful heir to "
        "the English crown, his young nephew, and he held great lands and castles in the March of south Wales and in "
        "the Vale of Clwyd, whose people were now bound to the Welsh cause. Bradley wrote of Catrin as the woman ‘who "
        "had married so near the throne of England’.[[cite:f9a-bradley-letter]]",
        "Her family was divided by the war, as so many were. The husbands of her three married sisters, the "
        "Scudamores, Monningtons and Crofts, were Herefordshire men, and they stood on the other side.[[cite:f9a-bradley-letter]]",
        "## The Court at Harlech",
        "Catrin’s own place was with her father’s court. In the winter of 1404, perhaps the high tide of Owain’s "
        "renown, he gathered his bards, his warriors, his priests and his counsellors at Harlech. His wife was there, "
        "and Catrin with her, and Edmund Mortimer too. So were Owain’s two elder sons, Gruffudd and Maredudd, his "
        "younger brother Tudur, and his brother-in-law John Hanmer.[[cite:f9a-bradley-letter]]",
        "## The Siege of 1408–1409",
        "Harlech was home to that household for years, and it was at Harlech that it made its last stand. In 1408 "
        "Gilbert and John Talbot came against the castle with a thousand well-armed men and a great siege train. In "
        "those days the sea beat against the foot of the rock, where there is now half a mile of sand, and the "
        "defenders used it. They held out, Bradley wrote, ‘with singular valour and tenacity’, attacking the supply "
        "boats that came from Bristol for the besieging army.[[cite:f9a-bradley-letter]]",
        "When Harlech fell at last in 1409, Catrin, her children and her mother were taken to London. So the marriage "
        "that began with a letter from Maelienydd ended with a long siege by the sea, and the daughter who shared every "
        "step of her father’s war is the one member of his family whose resting place is known.[[cite:g46-parks-stswithin]]",
    ],
    cy=[
        "## Llythyr o Faelienydd",
        "Mae’n well deall priodas Catrin drwy’r geiriau a ysgrifennodd ei gŵr yn ei hwythnosau cyntaf. Bythefnos wedi’r "
        "briodas, ysgrifennodd Edmund Mortimer lythyr yn Ffrangeg at bobl ei diroedd ym Maesyfed, ac mae wedi goroesi. "
        "Fe’i hysgrifennwyd ym Maelienydd ar 13 Rhagfyr a’i anfon at John Greyndor, Hywel Fychan, a holl fonedd a "
        "gwrêng Maesyfed a Llanandras.[[cite:f9a-bradley-letter]]",
        "Ynddo dywedodd wrthynt fod Owain Glyndŵr wedi codi cweryl a’i nod oedd adfer y Brenin Rhisiart i’w goron os oedd "
        "yn dal yn fyw, ac os nad oedd, gwneud nai Mortimer, yr etifedd cyfiawn, yn Frenin Lloegr, tra byddai Owain yn "
        "hawlio ei hawl ei hun yng Nghymru. Ysgrifennodd Mortimer ei fod yn barnu’r cweryl yn dda a rhesymol a’i fod wedi "
        "ymuno ag ef. Ychwanegodd fod arglwyddiaethau Maelienydd, Gwerthrynion, Rhaeadr, Arwystli, Cyfeiliog a Chaereinion "
        "wedi dod i’w dwylo yn ddiweddar.[[cite:f9a-bradley-letter]]",
        "## Priodi’n agos at yr orsedd",
        "Dengys y llythyr pam yr oedd priodas Catrin mor bwysig. Ei gŵr oedd gwarcheidwad etifedd cyfiawn coron Lloegr, "
        "ei nai ifanc, a daliai diroedd a chestyll mawr ym Mers de Cymru ac yn Nyffryn Clwyd, a’u pobl bellach wedi’u "
        "rhwymo wrth achos Cymru. Ysgrifennodd Bradley am Gatrin fel y wraig a briododd mor agos at orsedd "
        "Lloegr.[[cite:f9a-bradley-letter]]",
        "Rhannwyd ei theulu gan y rhyfel, fel cynifer o deuluoedd. Roedd gwŷr ei thair chwaer briod, y Scudamoriaid, y "
        "Monningtoniaid a’r Croftiaid, yn wŷr o swydd Henffordd, a safent ar yr ochr arall.[[cite:f9a-bradley-letter]]",
        "## Y llys yn Harlech",
        "Gyda llys ei thad yr oedd lle Catrin ei hun. Yng ngaeaf 1404, penllanw bri Owain efallai, casglodd ei feirdd, ei "
        "filwyr, ei offeiriaid a’i gynghorwyr yn Harlech. Roedd ei wraig yno, a Chatrin gyda hi, ac Edmund Mortimer hefyd. "
        "Felly hefyd ddau fab hynaf Owain, Gruffudd a Maredudd, ei frawd iau Tudur, a’i frawd-yng-nghyfraith John "
        "Hanmer.[[cite:f9a-bradley-letter]]",
        "## Gwarchae 1408–1409",
        "Harlech oedd cartref y teulu hwnnw am flynyddoedd, ac yn Harlech y safodd am y tro olaf. Yn 1408 daeth Gilbert a "
        "John Talbot yn erbyn y castell â mil o wŷr arfog a pheiriannau gwarchae mawr. Bryd hynny curai’r môr yn erbyn "
        "troed y graig, lle mae hanner milltir o dywod heddiw, a defnyddiodd yr amddiffynwyr ef. Daliasant allan, meddai "
        "Bradley, yn hynod ddewr a dyfal, gan ymosod ar y cychod cyflenwi a ddeuai o Fryste i’r fyddin a "
        "warchaeai.[[cite:f9a-bradley-letter]]",
        "Pan syrthiodd Harlech o’r diwedd yn 1409, aethpwyd â Chatrin, ei phlant a’i mam i Lundain. Felly daeth y briodas "
        "a ddechreuodd â llythyr o Faelienydd i ben â gwarchae hir ger y môr, a’r ferch a rannodd bob cam o ryfel ei thad "
        "yw’r unig aelod o’i deulu y gwyddys ble mae ei bedd.[[cite:g46-parks-stswithin]]",
    ],
)

# ---------------------------------------------------------------- Counties with Welsh names
ADD["event:Counties with Welsh names"] = dict(
    en=[
        "## Districts With Welsh Names Too",
        "The old names did not stop at the counties. Beneath the eight new counties, many of the 37 districts of 1974 "
        "carried Welsh names as well. In Gwynedd there were Ynys Môn, Arfon, Dwyfor and Meirionnydd. In Dyfed there "
        "were Ceredigion, Dinefwr and Preseli, and in Clwyd there were Delyn and Glyndŵr, named after Owain himself. In "
        "the south there were Ogwr, Islwyn and Torfaen.[[cite:f9a-leg-1994sch1]]",
        "## Twenty-Two Councils",
        "The map of 1974 lasted twenty-two years. In 1996 the Local Government (Wales) Act 1994 replaced the eight "
        "counties and 37 districts with 22 unitary authorities, each doing all the work of local government in its own "
        "area.[[cite:g16-senedd-lgtimeline]]",
        "The Act gave every new council a Welsh name beside its English one, and it set out which of the old districts "
        "each was made from. Anglesey, Sir Fôn, was made from Ynys Môn, and Cardiganshire, Sir Aberteifi, from the "
        "district of Ceredigion. Swansea became Abertawe, the Vale of Glamorgan Bro Morgannwg, and Wrexham, Wrecsam, was "
        "made from Wrexham Maelor. Monmouthshire, Sir Fynwy, came back on to the map.[[cite:f9a-leg-1994sch1]]",
        "The old shires of the west returned in the same way. Pembrokeshire, Sir Benfro, was made from the districts of "
        "Preseli Pembrokeshire and South Pembrokeshire, and Carmarthenshire, Sir Gaerfyrddin, from Carmarthen, Llanelli "
        "and Dinefwr. In the south-east, Bridgend took the Welsh name Pen-y-bont ar Ogwr and was made from the district "
        "of Ogwr.[[cite:f9a-leg-1994sch1]]",
        "Of the eight names of 1974, only one went straight into the new list of councils: Powys. The new Powys was made "
        "of the old districts of Montgomeryshire, Radnorshire and Brecknock, together with three communities taken from "
        "Glyndŵr: Llanrhaeadr-ym-Mochnant, Llansilin and Llangedwyn.[[cite:f9a-leg-1994sch1]]",
        "## The Preserved Counties",
        "The other names were not lost. The 1994 Act kept the counties of 1974 alive in law as ‘preserved counties’: "
        "each county made by the 1972 Act, as it stood just before the new Act was passed.[[cite:f9a-leg-1994s64]] The "
        "Act names all eight: Clwyd, Dyfed, Gwent, Gwynedd, Mid Glamorgan, or Morgannwg Ganol, Powys, South Glamorgan, "
        "or De Morgannwg, and West Glamorgan, or Gorllewin Morgannwg. Only small changes were made at the edges, so that "
        "the three communities of Mochnant passed from Clwyd to Powys.[[cite:f9a-leg-1994sch1]]",
        "The preserved counties still have work to do. Under the Lieutenancies Act 1997 a lord-lieutenant is appointed "
        "for each county in Wales, and the counties in Wales for that purpose are the preserved counties. So Gwynedd, "
        "Clwyd, Dyfed, Gwent and Powys each still have a lord-lieutenant of their own.[[cite:f9a-leg-1997]]",
        "## Names That Stayed",
        "So the names that Lord Ogmore praised in 1971 never left the map of Wales. Powys is still a council, and "
        "Gwynedd, Clwyd, Dyfed and Gwent live on in law, in the lieutenancies and in the everyday speech of the people "
        "who live there. Above all, the territory of Wales itself is still defined as the combined area of the counties "
        "first made in 1974, so the old kingdoms brought back to the map that April still mark where Wales begins and "
        "ends.[[cite:g16-senedd-qg-wales]]",
    ],
    cy=[
        "## Dosbarthau ag enwau Cymraeg hefyd",
        "Nid wrth y siroedd y daeth yr hen enwau i ben. O dan yr wyth sir newydd, roedd enwau Cymraeg ar lawer o 37 "
        "dosbarth 1974 hefyd. Yng Ngwynedd roedd Ynys Môn, Arfon, Dwyfor a Meirionnydd. Yn Nyfed roedd Ceredigion, "
        "Dinefwr a Phreseli, ac yng Nghlwyd roedd Delyn a Glyndŵr, ar ôl Owain ei hun. Yn y de roedd Ogwr, Islwyn a "
        "Thor-faen.[[cite:f9a-leg-1994sch1]]",
        "## Dau gyngor ar hugain",
        "Parhaodd map 1974 am ddwy flynedd ar hugain. Yn 1996 disodlodd Deddf Llywodraeth Leol (Cymru) 1994 yr wyth sir "
        "a’r 37 dosbarth â 22 o awdurdodau unedol, pob un yn gwneud holl waith llywodraeth leol yn ei ardal ei "
        "hun.[[cite:g16-senedd-lgtimeline]]",
        "Rhoddodd y Ddeddf enw Cymraeg i bob cyngor newydd wrth ochr ei enw Saesneg, a nododd o ba hen ddosbarthau y "
        "gwnaed pob un. Gwnaed Sir Fôn o Ynys Môn, a Sir Aberteifi o ddosbarth Ceredigion. Daeth Swansea yn Abertawe, y "
        "Vale of Glamorgan yn Fro Morgannwg, a gwnaed Wrecsam o Wrecsam Maelor. Daeth Sir Fynwy yn ôl ar y "
        "map.[[cite:f9a-leg-1994sch1]]",
        "Daeth hen siroedd y gorllewin yn ôl yn yr un modd. Gwnaed Sir Benfro o ddosbarthau Preseli Penfro a De Penfro, a "
        "Sir Gaerfyrddin o Gaerfyrddin, Llanelli a Dinefwr. Yn y de-ddwyrain, cymerodd Bridgend yr enw Cymraeg Pen-y-bont "
        "ar Ogwr, ac fe’i gwnaed o ddosbarth Ogwr.[[cite:f9a-leg-1994sch1]]",
        "O wyth enw 1974, dim ond un a aeth yn syth i’r rhestr newydd o gynghorau: Powys. Gwnaed y Bowys newydd o hen "
        "ddosbarthau Trefaldwyn, Maesyfed a Brycheiniog, ynghyd â thair cymuned a gymerwyd o Lyndŵr: "
        "Llanrhaeadr-ym-Mochnant, Llansilin a Llangedwyn.[[cite:f9a-leg-1994sch1]]",
        "## Y siroedd cadwedig",
        "Ni chollwyd yr enwau eraill. Cadwodd Deddf 1994 siroedd 1974 yn fyw mewn cyfraith fel ‘siroedd cadwedig’: pob "
        "sir a wnaed gan Ddeddf 1972, fel yr oedd yn union cyn pasio’r Ddeddf newydd.[[cite:f9a-leg-1994s64]] Mae’r Ddeddf "
        "yn enwi’r wyth: Clwyd, Dyfed, Gwent, Gwynedd, Morgannwg Ganol, Powys, De Morgannwg a Gorllewin Morgannwg. Dim "
        "ond mân newidiadau a wnaed ar yr ymylon, fel bod tair cymuned Mochnant wedi symud o Glwyd i "
        "Bowys.[[cite:f9a-leg-1994sch1]]",
        "Mae gwaith i’r siroedd cadwedig o hyd. Dan Ddeddf Rhaglawiaethau 1997 penodir arglwydd raglaw ar gyfer pob sir "
        "yng Nghymru, a’r siroedd yng Nghymru at y diben hwnnw yw’r siroedd cadwedig. Felly mae gan Wynedd, Clwyd, Dyfed, "
        "Gwent a Phowys bob un arglwydd raglaw eu hunain o hyd.[[cite:f9a-leg-1997]]",
        "## Enwau a arhosodd",
        "Felly ni adawodd yr enwau a ganmolodd yr Arglwydd Ogmore yn 1971 fap Cymru erioed. Mae Powys yn gyngor o hyd, "
        "ac mae Gwynedd, Clwyd, Dyfed a Gwent yn byw mewn cyfraith, yn y rhaglawiaethau ac yn iaith bob dydd y bobl sy’n "
        "byw yno. Yn anad dim, diffinnir tiriogaeth Cymru ei hun o hyd fel holl arwynebedd y siroedd a wnaed gyntaf yn "
        "1974, felly mae’r hen deyrnasoedd a ddaeth yn ôl i’r map y mis Ebrill hwnnw yn dal i nodi ble mae Cymru’n "
        "dechrau ac yn gorffen.[[cite:g16-senedd-qg-wales]]",
    ],
)

# ---------------------------------------------------------------- Grace Williams
ADD["person:grace-williams"] = dict(
    en=[
        "## The Sea at Cold Knapp",
        "Barry gave Grace Williams more than a home: it gave her the sea. In later life BBC television filmed one of "
        "her daily morning walks along the Barry coast. She did not head for the sands of Barry Island but for the "
        "grey pebbles of Cold Knapp, where she came every day to measure her music and weigh its proportions against "
        "the regular splash of the waves.[[cite:f9a-cm-grace]]",
        "The town shaped her from the start. Barry held the National Eisteddfod in 1920, when she was a girl in her "
        "teens, and the experience stayed with her. At the Royal College of Music her closest friend was the composer "
        "Elizabeth Maconchy. She dedicated her Sea Sketches to her parents, ‘who had the good sense to set up home on "
        "the coast of Glamorganshire’.[[cite:f9a-cm-grace]]",
        "## A Composer’s Choice",
        "When war came in 1939 her London school was evacuated to Grantham in Lincolnshire, and there, in 1940, she "
        "wrote the Fantasia on Welsh Nursery Tunes, which was soon broadcast again and again and was recorded by the "
        "London Symphony Orchestra in 1949.[[cite:f9a-cm-grace]]",
        "Within a few years of her return to Barry she was offered a great honour: to become Benjamin Britten’s "
        "full-time composition assistant at Aldeburgh. She knew that to accept would mean the end of her own work as a "
        "composer, and she said no.[[cite:f9a-cm-grace]] Her choice to stay in Wales and write her own music bore fruit "
        "at once. Her Violin Concerto, written for Granville Jones, leader of the Delmé String Quartet, was first played "
        "by the BBC in 1950, and in 1956 she wrote her Second Symphony for the Hallé Orchestra to play at the Swansea "
        "Festival the following year.[[cite:f9a-cm-grace]]",
        "## Williams the Trumpet",
        "By the 1960s she was the acknowledged leading figure among the musicians of Wales, held in great respect and "
        "affection. She traced her love of the trumpet to her childhood memories of bands playing in the First World "
        "War, and its sound runs through so many of her scores that orchestral players called her ‘Williams the "
        "Trumpet’.[[cite:f9a-cm-grace]]",
        "Her voice also grew in her later choral and vocal music: the choral suite The Dancers of 1951, and the aria "
        "Fairest of Stars for soprano and orchestra in 1973.[[cite:f9a-tycerdd-grace]] The Llandaff Festival "
        "commissioned the Missa Cambrensis for her sixty-fifth birthday in 1971, and in it a Welsh minister reads the "
        "Beatitudes from William Morgan’s great Bible of 1588. Her last project was a revision of her Second Symphony, "
        "which the BBC recorded for her seventieth birthday in 1976, and it was played at her memorial concert in "
        "Cardiff City Hall in 1977.[[cite:f9a-cm-grace]]",
        "## Her Music Heard Again",
        "In the years since, her music has come back into the light. Rhiannon Mathias’s book of 2012 gave her life and "
        "work a full scholarly study, and most of her major works have since been newly published, performed, "
        "broadcast and recorded.[[cite:f9a-cm-grace]] And the town where she walked by the sea is honouring her again: a "
        "Grace Williams Festival is to be held in Barry in February 2027, with concerts, recitals, talks and heritage "
        "walks that explore the places and Welsh traditions of Barry and the Vale of Glamorgan that shaped her "
        "music.[[cite:f9a-nation-gracefest]]",
    ],
    cy=[
        "## Y môr yn Cold Knapp",
        "Rhoddodd y Barri fwy na chartref i Grace Williams: rhoddodd iddi’r môr. Yn ddiweddarach yn ei bywyd ffilmiodd "
        "teledu’r BBC un o’i theithiau cerdded boreol beunyddiol ar hyd arfordir y Barri. Nid am draeth tywodlyd Ynys y "
        "Barri yr anelai ond am gerrig llwyd Cold Knapp, lle deuai bob dydd i fesur ei cherddoriaeth a phwyso ei "
        "chyfrannau yn erbyn sŵn cyson y tonnau.[[cite:f9a-cm-grace]]",
        "Lluniodd y dref hi o’r dechrau. Cynhaliodd y Barri’r Eisteddfod Genedlaethol yn 1920, pan oedd hi’n ferch yn ei "
        "harddegau, ac arhosodd y profiad gyda hi. Yn y Coleg Cerdd Brenhinol ei ffrind pennaf oedd y gyfansoddwraig "
        "Elizabeth Maconchy. Cyflwynodd ei Sea Sketches i’w rhieni, am fod ganddynt y synnwyr da i wneud eu cartref ar "
        "arfordir Morgannwg.[[cite:f9a-cm-grace]]",
        "## Dewis cyfansoddwraig",
        "Pan ddaeth y rhyfel yn 1939 symudwyd ei hysgol yn Llundain i Grantham yn swydd Lincoln, ac yno, yn 1940, "
        "ysgrifennodd y Fantasia on Welsh Nursery Tunes, a ddarlledwyd dro ar ôl tro cyn hir ac a recordiwyd gan "
        "Gerddorfa Symffoni Llundain yn 1949.[[cite:f9a-cm-grace]]",
        "O fewn ychydig flynyddoedd i’w dychwelyd i’r Barri cynigiwyd anrhydedd fawr iddi: dod yn gynorthwy-ydd "
        "cyfansoddi llawn amser i Benjamin Britten yn Aldeburgh. Gwyddai y byddai derbyn yn golygu diwedd ar ei gwaith ei "
        "hun fel cyfansoddwraig, a gwrthododd.[[cite:f9a-cm-grace]] Dygodd ei dewis i aros yng Nghymru ac ysgrifennu ei "
        "cherddoriaeth ei hun ffrwyth ar unwaith. Chwaraewyd ei Choncerto Ffidil, a ysgrifennwyd i Granville Jones, "
        "blaenwr Pedwarawd Llinynnol Delmé, gyntaf gan y BBC yn 1950, ac yn 1956 ysgrifennodd ei hail symffoni i "
        "Gerddorfa’r Hallé ei chwarae yng Ngŵyl Abertawe y flwyddyn ganlynol.[[cite:f9a-cm-grace]]",
        "## Williams the Trumpet",
        "Erbyn y 1960au hi oedd prif ffigwr cydnabyddedig cerddorion Cymru, a châi barch ac anwyldeb mawr. Olrheiniai ei "
        "chariad at y trwmped i’w hatgofion plentyndod o fandiau’n chwarae yn y Rhyfel Byd Cyntaf, ac mae ei sain yn "
        "rhedeg drwy gynifer o’i sgorau nes i gerddorion y cerddorfeydd ei galw’n ‘Williams the "
        "Trumpet’.[[cite:f9a-cm-grace]]",
        "Tyfodd ei llais hefyd yn ei cherddoriaeth gorawl a lleisiol ddiweddarach: y gyfres gorawl The Dancers yn 1951, "
        "a’r aria Fairest of Stars i soprano a cherddorfa yn 1973.[[cite:f9a-tycerdd-grace]] Comisiynodd Gŵyl Llandaf y "
        "Missa Cambrensis ar gyfer ei phen-blwydd yn drigain a phump yn 1971, ac ynddi mae gweinidog o Gymro yn darllen y "
        "Gwynfydau o Feibl mawr William Morgan 1588. Ei gwaith olaf oedd diwygio ei hail symffoni, a recordiodd y BBC ar "
        "gyfer ei phen-blwydd yn ddeg a thrigain yn 1976, a chwaraewyd hi yn ei chyngerdd coffa yn Neuadd y Ddinas, "
        "Caerdydd, yn 1977.[[cite:f9a-cm-grace]]",
        "## Clywed ei cherddoriaeth eto",
        "Yn y blynyddoedd ers hynny mae ei cherddoriaeth wedi dod yn ôl i’r golau. Rhoddodd llyfr Rhiannon Mathias yn "
        "2012 astudiaeth ysgolheigaidd lawn i’w bywyd a’i gwaith, ac ers hynny mae’r rhan fwyaf o’i phrif weithiau wedi’u "
        "cyhoeddi, eu perfformio, eu darlledu a’u recordio o’r newydd.[[cite:f9a-cm-grace]] Ac mae’r dref lle cerddai ger "
        "y môr yn ei hanrhydeddu eto: cynhelir Gŵyl Grace Williams yn y Barri ym mis Chwefror 2027, gyda chyngherddau, "
        "datganiadau, sgyrsiau a theithiau treftadaeth sy’n archwilio lleoedd a thraddodiadau Cymreig y Barri a Bro "
        "Morgannwg a luniodd ei cherddoriaeth.[[cite:f9a-nation-gracefest]]",
    ],
)

# ---------------------------------------------------------------- The Gorsedd joins the Eisteddfod
ADD["event:The Gorsedd joins the Eisteddfod"] = dict(
    en=[
        "## From Primrose Hill to Stalling Down",
        "The little circle that Iolo laid out on the lawn of the Ivy Bush already had a history of twenty-seven years. "
        "The first Gorsedd was held on midsummer’s day, 21 June 1792, on Primrose Hill in London, and a second followed "
        "on 22 September, which the Morning Chronicle called ‘a Solemn Bardic Day’.[[cite:sn-museum-gorsedd]] At that "
        "first Gorsedd the bards came barefoot and bareheaded, wearing white, green or blue armbands, which is why "
        "those who entered the circle at Carmarthen took off their shoes.[[cite:g12-mw-robes]]",
        "The first Gorsedd on Welsh soil was held on Alban Eilir, 21 March 1795, on Stalling Down near Cowbridge, in "
        "Iolo’s own Vale of Glamorgan. Two hundred years later, in 1995, another Gorsedd was held there to mark the "
        "anniversary.[[cite:g08-pcw-iolo]]",
        "## Robes, Banner and Circle",
        "After Carmarthen the Gorsedd grew in dignity with every generation. It has three orders: the Ovates in green, "
        "the Bards in blue and the Druids in white. At Liverpool in 1884 its members wore light blue sashes bearing the "
        "Mystic Mark, and in the 1890s the painter Hubert Herkomer designed new robes.[[cite:g12-mw-robes]] T. H. Thomas, "
        "Arlunydd Pen-y-garn, Herald Bard from 1895, designed the Gorsedd Banner and the stone circle, and Cynan, "
        "Recorder from 1935 and twice Archdruid, created the Floral Dance in 1936 and brought the Gorsedd and the "
        "Eisteddfod Council together in one body, the Court of the Eisteddfod.[[cite:ei-gorsedd-museum]]",
        "The Archdruid is elected for three years from among the Prifeirdd, the winners of the Chair and the Crown, and "
        "the winners of the Prose Medal. Ovates come in by the first Gorsedd examinations or as honorary members for "
        "their service to Wales, Bards by the final examination, and Druids are honoured for a great contribution.[[cite:g12-bbc-gorsedd]]",
        "## Sister Gorseddau",
        "The idea Iolo brought to Carmarthen travelled beyond Wales. Representatives from Brittany came to the Cardiff "
        "Eisteddfod in 1899, and the next year the Breton Gorsedd was founded, with Ar Fusteg as Grand Druid and Taldir "
        "as Herald Bard; it held its first public ceremony at Brignogan in 1903.[[cite:ic-gorseddau-museum]] At the "
        "Treorchy Eisteddfod in 1928 eight Cornishmen were received into the Gorsedd, and that September the first "
        "Cornish Gorsedh met at Boscawen Un, where Henry Jenner was made the first Grand Bard of Cornwall.[[cite:t3c-mw-gorseddau]] "
        "The Archdruid of Wales is counted the supreme head of them all.[[cite:g21-mw-gorseddau]]",
        "## Gorsedd Cymru",
        "Two hundred years after Carmarthen, the Gorsedd took a new public name. At the chairing ceremony of the 2019 "
        "National Eisteddfod at Llanrwst, his first as Archdruid, Myrddin ap Dafydd announced that it would be known as "
        "Gorsedd Cymru, though its constitution still speaks of Gorsedd Beirdd Ynys Prydain.[[cite:g12-bbc-gorseddcymru]] "
        "Its members are poets, writers, musicians, artists and others who have given distinguished service to the Welsh "
        "nation, its language and its culture.[[cite:g12-bbc-gorsedd]] Every one of them stands in the line that began "
        "when an old stonemason from Glamorgan took a handful of pebbles from his pocket at the Ivy Bush in 1819.[[cite:ei-mw-pebbles]]",
    ],
    cy=[
        "## O Fryn y Briallu i Fryn Owain",
        "Roedd gan y cylch bach a osododd Iolo ar lawnt yr Ivy Bush hanes saith mlynedd ar hugain eisoes. Cynhaliwyd yr "
        "Orsedd gyntaf ar ddydd canol haf, 21 Mehefin 1792, ar Fryn y Briallu yn Llundain, a dilynodd ail ar 22 Medi, a "
        "alwodd y Morning Chronicle yn ‘a Solemn Bardic Day’.[[cite:sn-museum-gorsedd]] Yn yr Orsedd gyntaf honno daeth "
        "y beirdd yn droednoeth a phennoeth, yn gwisgo rhwymynnau braich gwyn, gwyrdd neu las, a dyna pam y tynnodd y rhai "
        "a aeth i’r cylch yng Nghaerfyrddin eu hesgidiau.[[cite:g12-mw-robes]]",
        "Cynhaliwyd yr Orsedd gyntaf ar ddaear Cymru ar Alban Eilir, 21 Mawrth 1795, ar Fryn Owain ger y Bont-faen, ym "
        "Mro Morgannwg Iolo ei hun. Ddau gan mlynedd yn ddiweddarach, yn 1995, cynhaliwyd Gorsedd arall yno i nodi’r "
        "daucanmlwyddiant.[[cite:g08-pcw-iolo]]",
        "## Gwisgoedd, baner a chylch",
        "Wedi Caerfyrddin tyfodd urddas yr Orsedd gyda phob cenhedlaeth. Mae iddi dair urdd: yr Ofyddion mewn gwyrdd, y "
        "Beirdd mewn glas a’r Derwyddon mewn gwyn. Yn Lerpwl yn 1884 gwisgai’r aelodau sasau glas golau â’r Nod Cyfrin "
        "arnynt, ac yn y 1890au cynlluniodd yr arlunydd Hubert Herkomer wisgoedd newydd.[[cite:g12-mw-robes]] Cynlluniodd "
        "T. H. Thomas, Arlunydd Pen-y-garn, Arwyddfardd o 1895, Faner yr Orsedd a’r cylch cerrig, a chreodd Cynan, "
        "Cofiadur o 1935 a dwywaith yn Archdderwydd, y Ddawns Flodau yn 1936 a dod â’r Orsedd a Chyngor yr Eisteddfod "
        "ynghyd yn un corff, Llys yr Eisteddfod.[[cite:ei-gorsedd-museum]]",
        "Etholir yr Archdderwydd am dair blynedd o blith y Prifeirdd, enillwyr y Gadair a’r Goron, ac enillwyr y Fedal "
        "Ryddiaith. Daw Ofyddion i mewn drwy arholiadau cyntaf yr Orsedd neu fel aelodau er anrhydedd am eu gwasanaeth i "
        "Gymru, Beirdd drwy’r arholiad terfynol, ac anrhydeddir Derwyddon am gyfraniad mawr.[[cite:g12-bbc-gorsedd]]",
        "## Gorseddau chwaer",
        "Teithiodd y syniad a ddug Iolo i Gaerfyrddin y tu hwnt i Gymru. Daeth cynrychiolwyr o Lydaw i Eisteddfod Caerdydd "
        "yn 1899, a’r flwyddyn wedyn sefydlwyd Gorsedd Llydaw, gydag Ar Fusteg yn Archdderwydd a Taldir yn Arwyddfardd; "
        "cynhaliodd ei seremoni gyhoeddus gyntaf yn Brignogan yn 1903.[[cite:ic-gorseddau-museum]] Yn Eisteddfod Treorci "
        "yn 1928 derbyniwyd wyth o Gernywiaid i’r Orsedd, a’r mis Medi hwnnw cyfarfu Gorsedh gyntaf Cernyw yn Boscawen "
        "Un, lle gwnaed Henry Jenner yn Archfardd cyntaf Cernyw.[[cite:t3c-mw-gorseddau]] Cyfrifir Archdderwydd Cymru "
        "yn ben ar y cyfan ohonynt.[[cite:g21-mw-gorseddau]]",
        "## Gorsedd Cymru",
        "Ddau gan mlynedd wedi Caerfyrddin, cymerodd yr Orsedd enw cyhoeddus newydd. Yn seremoni’r cadeirio yn Eisteddfod "
        "Genedlaethol 2019 yn Llanrwst, ei gyntaf fel Archdderwydd, cyhoeddodd Myrddin ap Dafydd mai Gorsedd Cymru fyddai "
        "ei henw, er bod ei chyfansoddiad yn dal i sôn am Orsedd Beirdd Ynys Prydain.[[cite:g12-bbc-gorseddcymru]] Ei "
        "haelodau yw beirdd, llenorion, cerddorion, arlunwyr ac eraill a roddodd wasanaeth nodedig i genedl y Cymry, ei "
        "hiaith a’i diwylliant.[[cite:g12-bbc-gorsedd]] Saif pob un ohonynt yn y llinach a ddechreuodd pan dynnodd hen "
        "saer maen o Forgannwg lond llaw o gerrig mân o’i boced yn yr Ivy Bush yn 1819.[[cite:ei-mw-pebbles]]",
    ],
)

# ---------------------------------------------------------------- Armes Prydein
ADD["event:Armes Prydein"] = dict(
    en=[
        "## The Tribute of Hereford",
        "The poet’s anger about taxes had a real history behind it. About 926 or 927 Æthelstan summoned the leading "
        "Welsh princes to Hereford. There he laid on them a yearly tribute of gold, silver, cattle, hunting dogs and "
        "hawks, and he fixed the Wye as the boundary. He also called his under-kings to the meetings of his council, "
        "and the names of Welsh princes stand among the witnesses of his charters.[[cite:g50-lloyd1-idwal]]",
        "Armes Prydein is the voice of those who paid. Where the kings had made their peace at Hereford, the poet "
        "looked for the day when the men of the South would no longer pay and the whole island would be free.[[cite:g10-mj-armes]]",
        "## Myrddin Foretells",
        "The poem names its own prophet. ‘Dysgogan Myrdin kyueruyd hyn’, it says: Myrddin foretells that these will "
        "meet, at Aber Peryddon, the stewards of the kings.[[cite:g29-mj-armes-myrddin]] The poet sees the holy banner "
        "of David raised over the Cymry and their allies as they march.[[cite:g10-mj-armes]]",
        "He sees the end of the war too. In his words, Cynan and Cadwaladr will be two who overcome the Saxons with the "
        "aid of the Lord, ‘two exalters of Prydein’, and the news will be heard as far as Aber Santwic, Sandwich in "
        "Kent, that the Allmyn, the foreigners, are about to leave the island.[[cite:g64-mj-armes]]",
        "In the poet’s picture the English are driven back on every side: ‘Saxons on all sides into disgrace will "
        "come’, as the translation has it. There is no doubt in his voice. He speaks of what will happen, not of what "
        "might, and that certainty is the heart of the whole poem.[[cite:g64-mj-armes]]",
        "## Allies From Every Shore",
        "The call of the poem goes out across the sea. From Llydaw, Brittany, it looks for a seasonable ally, and from "
        "Alclud, Dumbarton, for men who will help to drive the bright armies of the English out of Prydein. Beside them "
        "stand the men of Dublin, the Gwyddyl of Ireland, Môn and Prydyn, and the men of Cornwall and of the Clyde: "
        "every people of the old Britain and its neighbours, reconciled with the Cymry.[[cite:g64-mj-armes]]",
        "## The Poem in Print",
        "For centuries the poem lived only in the Book of Taliesin. In the nineteenth century W. F. Skene printed the "
        "Welsh text from the manuscript in The Four Ancient Books of Wales,[[cite:tl-skene2]] with an English "
        "translation made by Robert Williams of Rhydycroesau.[[cite:tl-skene1]] Sir Ifor Williams’s Welsh edition of "
        "1955 was given an English version by Rachel Bromwich, published by the Dublin Institute for Advanced Studies "
        "in 1972.[[cite:f9a-codecs-armes]]",
        "So a poem made in the years after Hereford, when Hywel Dda kept the peace, is still read today in Welsh and in "
        "English. It remains one of the boldest calls ever made for the freedom of the Island of Britain.[[cite:armes-williams]]",
    ],
    cy=[
        "## Teyrnged Henffordd",
        "Roedd hanes go iawn y tu ôl i ddicter y bardd am drethi. Tua 926 neu 927 galwodd Æthelstan brif dywysogion "
        "Cymru i Henffordd. Yno gosododd arnynt deyrnged flynyddol o aur, arian, gwartheg, cŵn hela a hebogau, a gosododd "
        "afon Gwy yn ffin. Galwodd hefyd ei is-frenhinoedd i gyfarfodydd ei gyngor, a saif enwau tywysogion Cymru ymhlith "
        "tystion ei siarteri.[[cite:g50-lloyd1-idwal]]",
        "Llais y rhai a dalodd yw Armes Prydein. Lle gwnaeth y brenhinoedd eu heddwch yn Henffordd, edrychai’r bardd am y "
        "dydd pan na fyddai gwŷr y De yn talu mwyach ac y byddai’r ynys gyfan yn rhydd.[[cite:g10-mj-armes]]",
        "## Myrddin yn darogan",
        "Mae’r gerdd yn enwi ei phroffwyd ei hun. ‘Dysgogan Myrdin kyueruyd hyn’, medd hi: mae Myrddin yn darogan y bydd "
        "y rhain yn cyfarfod, yn Aber Peryddon, sef meiri’r brenhinoedd.[[cite:g29-mj-armes-myrddin]] Gwêl y bardd faner "
        "sanctaidd Dewi wedi’i chodi uwchben y Cymry a’u cynghreiriaid wrth iddynt orymdeithio.[[cite:g10-mj-armes]]",
        "Gwêl ddiwedd y rhyfel hefyd. Yn ôl y gerdd, Cynan a Chadwaladr fydd y ddau a orchfyga’r Saeson gyda chymorth yr "
        "Arglwydd, dau ddyrchafwr Prydain, a chlywir y newydd cyn belled ag Aber Santwic, Sandwich yng Nghaint, fod yr "
        "Allmyn, y dieithriaid, ar fin gadael yr ynys.[[cite:g64-mj-armes]]",
        "Yn narlun y bardd gyrrir y Saeson yn ôl ar bob ochr: daw’r Saeson i warth o bob tu, yn ôl y cyfieithiad. Nid oes "
        "amheuaeth yn ei lais. Sôn y mae am yr hyn a ddigwydd, nid am yr hyn a allai ddigwydd, a’r sicrwydd hwnnw yw "
        "calon y gerdd gyfan.[[cite:g64-mj-armes]]",
        "## Cynghreiriaid o bob glan",
        "Aiff galwad y gerdd allan dros y môr. O Lydaw mae’n disgwyl cynghreiriad amserol, ac o Alclud, Dumbarton, wŷr a "
        "fydd yn helpu i yrru byddinoedd disglair y Saeson allan o Brydain. Wrth eu hochr saif gwŷr Dulyn, Gwyddyl "
        "Iwerddon, Môn a Phrydyn, a gwŷr Cernyw ac Ystrad Clud: pob un o bobloedd yr hen Brydain a’i chymdogion, wedi’u "
        "cymodi â’r Cymry.[[cite:g64-mj-armes]]",
        "## Y gerdd mewn print",
        "Am ganrifoedd ni bu’r gerdd yn byw ond yn Llyfr Taliesin. Yn y bedwaredd ganrif ar bymtheg argraffodd W. F. "
        "Skene y testun Cymraeg o’r llawysgrif yn The Four Ancient Books of Wales,[[cite:tl-skene2]] gyda chyfieithiad "
        "Saesneg gan Robert Williams o Ryd-y-croesau.[[cite:tl-skene1]] Cafodd golygiad Cymraeg Syr Ifor Williams o 1955 "
        "fersiwn Saesneg gan Rachel Bromwich, a gyhoeddwyd gan Sefydliad Astudiaethau Uwch Dulyn yn 1972.[[cite:f9a-codecs-armes]]",
        "Felly mae cerdd a luniwyd yn y blynyddoedd wedi Henffordd, pan gadwai Hywel Dda yr heddwch, yn dal i gael ei "
        "darllen heddiw yn Gymraeg ac yn Saesneg. Erys yn un o’r galwadau dewraf a wnaed erioed dros ryddid Ynys "
        "Prydain.[[cite:armes-williams]]",
    ],
)

# ---------------------------------------------------------------- The Abergele Martyrs
ADD["event:The Abergele Martyrs"] = dict(
    en=[
        "## The Grave at St Michael’s",
        "The two men lie among their own people. Abergele is an old place of faith: it was once the mother church of a "
        "wide district of Rhos.[[cite:r3a-lloyd1-rhos]] Alwyn Jones, William Alwyn Jones in full, is buried in the "
        "cemetery of St Michael’s Church in the town. The parades that remember the two men have gathered at his grave, "
        "and John Jenkins himself laid a wreath on it.[[cite:f9a-dp-2019]]",
        "## Aberth Abergele",
        "After the fortieth anniversary the yearly march came back. Since 2009 it has been held as Aberth Abergele, the "
        "Abergele Sacrifice, organised by Balchder Cymru, Pride of Wales, with the banner of Mudiad Amddiffyn Cymru "
        "carried among the others.[[cite:f9a-dp-2019]]",
        "In 2019, fifty years after the deaths, the organisers asked the town council to support a plaque in the men’s "
        "memory. It would have read: ‘Cofiwch 1/7/69 Aberth Abergele Alwyn Jones, George Taylor’. The councillors did "
        "not support it, but the organiser’s words stand: what happened in Abergele, he wrote, ‘will never go away and "
        "will never be forgotten’.[[cite:f9a-dp-2019]]",
        "## The Man Who Kept the Secret",
        "The deaths at Abergele were the only deaths among the members of MAC, and the movement itself was never "
        "broken open. The journalist John Humphries, a former editor of the Western Mail, found that MAC had five "
        "active cells in north Wales and three in the south, and that John Jenkins was the only link between them.[[cite:f9a-dp-humphries]]",
        "Only Jenkins knew who the others were. That, Humphries wrote, is why he changed his plea at his trial and went "
        "to prison for ten years, so that no one else would be named. Government papers also show how seriously the "
        "threat was taken: the Prime Minister, Harold Wilson, asked for decoy trains to run ahead of the royal train.[[cite:f9a-dp-humphries]]",
        "## Remembered in Words",
        "John Jenkins died at Wrexham Maelor Hospital in 2020, at the age of 87. His biographer, Dr Wyn Thomas, wrote "
        "his life as John Jenkins: The Reluctant Revolutionary? Owain Williams, one of the founders of MAC, said that "
        "Jenkins valued human life and was deeply troubled by the death of his two comrades, and remembered him as ‘a "
        "very unassuming and quiet person’.[[cite:f9a-dp-2020]]",
        "Wyn Thomas’s study grew from his doctoral thesis at Swansea, and for it he talked to Jenkins six times. He holds "
        "that neither the Free Wales Army nor MAC would ever have been formed but for the drowning of Cwm Tryweryn.[[cite:jc-iwa-handsoff]] "
        "So the names of two council men from Abergele stay bound up with the story of Tryweryn and of 1969, and every "
        "summer their town remembers them.",
    ],
    cy=[
        "## Y bedd yn San Mihangel",
        "Gorwedd y ddau ddyn ymhlith eu pobl eu hunain. Mae Abergele yn hen le ffydd: bu unwaith yn fam-eglwys i ardal "
        "eang yn Rhos.[[cite:r3a-lloyd1-rhos]] Claddwyd Alwyn Jones, William Alwyn Jones yn llawn, ym mynwent Eglwys San "
        "Mihangel yn y dref. Mae’r gorymdeithiau sy’n cofio’r ddau wedi ymgasglu wrth ei fedd, a gosododd John Jenkins ei "
        "hun dorch arno.[[cite:f9a-dp-2019]]",
        "## Aberth Abergele",
        "Wedi’r deugeinfed pen-blwydd daeth yr orymdaith flynyddol yn ôl. Er 2009 fe’i cynhelir fel Aberth Abergele, wedi’i "
        "threfnu gan Balchder Cymru, gyda baner Mudiad Amddiffyn Cymru yn cael ei chario ymhlith y lleill.[[cite:f9a-dp-2019]]",
        "Yn 2019, hanner can mlynedd wedi’r marwolaethau, gofynnodd y trefnwyr i gyngor y dref gefnogi plac er cof am y "
        "ddau. Byddai wedi dweud: ‘Cofiwch 1/7/69 Aberth Abergele Alwyn Jones, George Taylor’. Ni chefnogodd y cynghorwyr "
        "ef, ond saif geiriau’r trefnydd: ni fydd yr hyn a ddigwyddodd yn Abergele, meddai, byth yn mynd ymaith nac yn "
        "cael ei anghofio.[[cite:f9a-dp-2019]]",
        "## Y dyn a gadwodd y gyfrinach",
        "Y marwolaethau yn Abergele oedd yr unig farwolaethau ymhlith aelodau MAC, ac ni ddatgelwyd y mudiad ei hun "
        "erioed. Canfu’r newyddiadurwr John Humphries, cyn-olygydd y Western Mail, fod gan MAC bum cell weithredol yn y "
        "gogledd a thair yn y de, ac mai John Jenkins oedd yr unig gyswllt rhyngddynt.[[cite:f9a-dp-humphries]]",
        "Dim ond Jenkins a wyddai pwy oedd y lleill. Dyna pam, ysgrifennodd Humphries, y newidiodd ei ble yn ei achos a "
        "mynd i’r carchar am ddeng mlynedd, fel na fyddai neb arall yn cael ei enwi. Dengys papurau’r llywodraeth hefyd mor "
        "ddifrifol yr ystyrid y bygythiad: gofynnodd y Prif Weinidog, Harold Wilson, am drenau gau i redeg o flaen y trên "
        "brenhinol.[[cite:f9a-dp-humphries]]",
        "## Cofio mewn geiriau",
        "Bu farw John Jenkins yn Ysbyty Maelor Wrecsam yn 2020, yn 87 oed. Ysgrifennodd ei gofiannydd, Dr Wyn Thomas, ei "
        "hanes fel John Jenkins: The Reluctant Revolutionary? Dywedodd Owain Williams, un o sefydlwyr MAC, fod Jenkins yn "
        "rhoi gwerth ar fywyd dynol a’i fod wedi ei gythryblu’n ddwys gan farwolaeth ei ddau gymrawd, a chofiai amdano fel "
        "dyn diymhongar a thawel iawn.[[cite:f9a-dp-2020]]",
        "Tyfodd astudiaeth Wyn Thomas o’i draethawd doethuriaeth yn Abertawe, ac ar ei chyfer siaradodd â Jenkins chwe "
        "gwaith. Deil na fyddai Byddin Rhyddid Cymru na MAC erioed wedi’u ffurfio oni bai am foddi Cwm "
        "Tryweryn.[[cite:jc-iwa-handsoff]] Felly mae enwau dau o weithwyr y cyngor o Abergele yn aros ynghlwm wrth hanes "
        "Tryweryn ac 1969, a bob haf mae eu tref yn eu cofio.",
    ],
)

# ---------------------------------------------------------------- The equals sign
ADD["event:The equals sign"] = dict(
    en=[
        "## A Pun on a Whetstone",
        "Even the title of the book that gave the world its equals sign hides a joke in it. In early algebra the "
        "unknown was called cosa, ‘the thing’, algebraists were called cossists, and the first German algebra, printed "
        "by Rudolff in 1525, was simply called Coss. But cos is also the Latin word for a whetstone, the stone used to "
        "sharpen tools. So The Whetstone of Witte was an algebra book on which to sharpen your wits.[[cite:f9a-mt-recorde]]",
        "Recorde dedicated the book to the Muscovy Company, the merchant adventurers founded in 1555 who held the trade "
        "with Russia and were searching for the North-east Passage, and it seems that he advised them on navigation. "
        "The book was the second part of his arithmetic, following The Grounde of Artes, and it covers roots, the "
        "theory of equations and the reckoning of surds.[[cite:f9a-mt-recorde]]",
        "## Copernicus in English",
        "The Whetstone crowned a lifetime of firsts. Recorde was the pioneer of mathematical writing in England, the "
        "first to write books there on arithmetic, algebra and geometry, and his books ran through many editions in the "
        "sixteenth and seventeenth centuries. He explained the eclipses of the sun and the moon by the system of "
        "Copernicus, and he was one of the first in England to accept it.[[cite:f9a-dwb-recorde]]",
        "His roots stayed in Tenby. His family seems to have lived at the Maudlins, a medieval foundation just outside "
        "the walls of the town.[[cite:f9a-dwb-recorde]]",
        "## How the Sign Spread",
        "Before Recorde, equality was always written out in words, such as aequales in Latin or gleich in German. He "
        "chose instead ‘a paire of parralles, or Gemowe lines of one lengthe’, that is, a pair of twin lines, and he drew "
        "them much longer than the sign used today.[[cite:f9a-mt-equal]]",
        "The world took its time. The sign did not appear in print again until 1618, in an appendix, very probably by "
        "William Oughtred, to Edward Wright’s English translation of Napier’s book on logarithms. In 1631 it returned in "
        "the work of Thomas Harriot and of Oughtred, and from England it spread.[[cite:f9a-mt-equal]] Even so, some "
        "writers went on using the letters ae, from aequalis, into the 1700s, before Recorde’s twin lines won "
        "everywhere.[[cite:f9a-mt-recorde]]",
        "## Remembered in Tenby",
        "Tenby has not forgotten its son. Inside St Mary’s, the largest medieval parish church in Wales, a memorial "
        "honours Robert Recorde, the inventor of the equals sign.[[cite:f9a-pcw-tenby]] In recent years his whole work "
        "has been studied afresh: Jack Williams wrote of him as a Tudor polymath in 2011, Gareth Roberts and Fenny "
        "Smith edited Robert Recorde: The Life and Times of a Tudor Mathematician in Cardiff in 2012, and every one of "
        "his books has been printed again in facsimile.[[cite:f9a-dwb-recorde]] So two short lines drawn by a doctor "
        "from Tenby in 1557 are written today by every child who learns to count.",
    ],
    cy=[
        "## Chwarae ar eiriau am hogfaen",
        "Mae hyd yn oed teitl y llyfr a roddodd ei harwydd hafal i’r byd yn cuddio jôc. Mewn algebra cynnar gelwid yr "
        "anhysbys yn cosa, ‘y peth’, gelwid algebrwyr yn cossists, ac enw’r algebra Almaeneg gyntaf, a argraffwyd gan "
        "Rudolff yn 1525, oedd Coss yn syml. Ond cos hefyd yw’r gair Lladin am hogfaen, y garreg a ddefnyddir i hogi "
        "offer. Felly llyfr algebra i hogi’r meddwl arno oedd The Whetstone of Witte.[[cite:f9a-mt-recorde]]",
        "Cyflwynodd Recorde y llyfr i Gwmni Muscovy, y marsiandwyr anturus a sefydlwyd yn 1555, a ddaliai’r fasnach â "
        "Rwsia ac a chwiliai am y Llwybr Gogledd-ddwyreiniol, ac mae’n debyg iddo eu cynghori ar fordwyo. Ail ran ei "
        "rifyddeg oedd y llyfr, yn dilyn The Grounde of Artes, ac mae’n trafod ail israddau, damcaniaeth hafaliadau a "
        "chyfrif swrdiau.[[cite:f9a-mt-recorde]]",
        "## Copernicus yn Saesneg",
        "Coronodd y Whetstone oes o bethau cyntaf. Recorde oedd arloeswr ysgrifennu mathemategol yn Lloegr, y cyntaf i "
        "ysgrifennu llyfrau yno ar rifyddeg, algebra a geometreg, ac aeth ei lyfrau drwy lawer argraffiad yn yr unfed "
        "a’r ail ganrif ar bymtheg. Esboniodd ddiffyg ar yr haul a’r lleuad drwy gyfundrefn Copernicus, ac roedd ymhlith "
        "y cyntaf yn Lloegr i’w derbyn.[[cite:f9a-dwb-recorde]]",
        "Arhosodd ei wreiddiau yn Ninbych-y-pysgod. Mae’n debyg i’w deulu fyw yn y Maudlins, sefydliad canoloesol ychydig "
        "y tu allan i furiau’r dref.[[cite:f9a-dwb-recorde]]",
        "## Sut y lledodd yr arwydd",
        "Cyn Recorde, ysgrifennid cydraddoldeb mewn geiriau bob amser, megis aequales yn Lladin neu gleich yn Almaeneg. "
        "Dewisodd ef yn hytrach ‘a paire of parralles, or Gemowe lines of one lengthe’, sef pâr o linellau gefeilliaid, a "
        "thynnodd hwy’n llawer hwy na’r arwydd a ddefnyddir heddiw.[[cite:f9a-mt-equal]]",
        "Cymerodd y byd ei amser. Ni welwyd yr arwydd mewn print eto hyd 1618, mewn atodiad, gan William Oughtred yn ôl "
        "pob tebyg, i gyfieithiad Saesneg Edward Wright o lyfr Napier ar logarithmau. Yn 1631 daeth yn ôl yng ngwaith "
        "Thomas Harriot ac Oughtred, ac o Loegr fe ledodd.[[cite:f9a-mt-equal]] Er hynny, daliodd rhai awduron i "
        "ddefnyddio’r llythrennau ae, o aequalis, hyd y 1700au, cyn i linellau gefeilliaid Recorde ennill ym mhob "
        "man.[[cite:f9a-mt-recorde]]",
        "## Cofio yn Ninbych-y-pysgod",
        "Nid yw Dinbych-y-pysgod wedi anghofio ei mab. Y tu mewn i Eglwys y Santes Fair, yr eglwys blwyf ganoloesol fwyaf "
        "yng Nghymru, mae cofeb yn anrhydeddu Robert Recorde, dyfeisiwr yr arwydd hafal.[[cite:f9a-pcw-tenby]] Yn y "
        "blynyddoedd diwethaf astudiwyd ei holl waith o’r newydd: ysgrifennodd Jack Williams amdano fel amlathrylith o "
        "oes y Tuduriaid yn 2011, golygodd Gareth Roberts a Fenny Smith Robert Recorde: The Life and Times of a Tudor "
        "Mathematician yng Nghaerdydd yn 2012, ac mae pob un o’i lyfrau wedi’i argraffu eto mewn "
        "ffacsimili.[[cite:f9a-dwb-recorde]] Felly mae dwy linell fer a dynnodd meddyg o Ddinbych-y-pysgod yn 1557 yn cael "
        "eu hysgrifennu heddiw gan bob plentyn sy’n dysgu cyfrif.",
    ],
)
