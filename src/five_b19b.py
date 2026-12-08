"""Five-minute top-ups, batch b19b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_LLOYD = ("J. E. Lloyd, A History of Wales (Longmans, 1911)", "J. E. Lloyd, A History of Wales (Longmans, 1911)")
_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_CADW = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_WA = ("World Athletics (IAAF) news", "Newyddion World Athletics (IAAF)")
_L1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_L2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"

# ================================================================ sources
_c("f19b-lbs1-brioc", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. I, pp. 288–299: S. Brioc, Bishop, Confessor",
   ("S. Baring-Gould and J. Fisher (1907)", "S. Baring-Gould a J. Fisher (1907)"),
   ("From the first Latin Life: Brioc came home at twenty-five with one boy and found his family at their winter feast; his mother "
    "covered him with kisses and his father could hardly keep his feet for joy; he built Landa Magna, probably Llandyfriog, and pupils "
    "flocked to him; his name Briomaglus became Briafael (St Briavel’s; ‘Briamail Flou’ on the Llandefaelog stone; Kelli Uriauael in "
    "the Verses of the Graves); he sailed with 168 followers in one vessel, struck a whale, was saved from wolves by Conan and "
    "baptised him; Rhiwal hailed him as ‘my cousin Briocius, best of leaders from over the sea’, gave him the Champ de Rouvre and on "
    "his deathbed his lands at Lishillon; he withdrew to a cave with a spring, now a chapel, and died at ninety; Marcan and Sivanus "
    "saw visions of his death.",
    "O’r Fuchedd Ladin gyntaf: daeth Brioc adref yn bump ar hugain gydag un bachgen a chael ei deulu yn eu gwledd aeaf; cusanodd ei "
    "fam ef a phrin y gallai ei dad sefyll gan lawenydd; cododd Landa Magna, Llandyfrïog mae’n debyg, a heidiodd disgyblion ato; aeth "
    "ei enw Briomaglus yn Briafael (St Briavel’s; ‘Briamail Flou’ ar garreg Llandyfaelog; Kelli Uriauael yn Englynion y Beddau); "
    "hwyliodd gyda 168 o ddilynwyr mewn un llong, trawodd forfil, fe’i hachubwyd rhag bleiddiaid gan Conan a bedyddiodd ef; cyfarchodd "
    "Rhiwal ef yn ‘fy nghefnder Briocius’, rhoes iddo’r Champ de Rouvre ac ar ei wely angau ei diroedd yn Lishillon; ciliodd i ogof "
    "â ffynnon, sy’n gapel heddiw, a bu farw yn ddeg a phedwar ugain; gwelodd Marcan a Sivanus weledigaethau o’i farw."),
   "https://archive.org/details/livesofbritishsa01bariuoft")

_c("f19b-wa-cj-preview", ("World Athletics", "World Athletics"),
   "Time rather than rivals, prepares to catch up with Jackson (10 March 2003)", _WA,
   ("Simon Turnbull’s preview of Colin Jackson’s last championships: silver at the 1985 European Juniors in Cottbus behind Jon "
    "Ridgeon; 18 years at the top; Olympic silver in 1988 his only Games medal, seventh in 1992, fourth in 1996, fifth in 2000; 1994 "
    "his high point; 12.91 the longest-surviving single performance in the event; more major championship medals than any other "
    "British athlete; his 71st vest, as captain, in Birmingham; 25 medals given to his parents and over 70 watches.",
    "Rhagolwg Simon Turnbull o bencampwriaeth olaf Colin Jackson: arian ym Mhencampwriaethau Iau Ewrop yn Cottbus yn 1985 y tu ôl i "
    "Jon Ridgeon; 18 mlynedd ar y brig; arian Olympaidd 1988 ei unig fedal yn y Gemau, seithfed yn 1992, pedwerydd yn 1996, pumed yn "
    "2000; 1994 ei uchafbwynt; 12.91 y perfformiad unigol hynaf yn hanes y ras; mwy o fedalau pencampwriaethau mawr nag unrhyw "
    "athletwr arall o Brydain; ei 71ain crys, yn gapten, yn Birmingham; 25 medal i’w rieni a dros 70 o watshis."),
   "https://worldathletics.org/news/news/time-rather-than-rivals-prepares-to-catch-up")
_c("f19b-wa-cj-erfurt", ("World Athletics", "World Athletics"),
   "Jackson launches ‘Farewell Tour’ with win in Erfurt (1 February 2003)", _WA,
   ("Jackson began his farewell season by winning the 60 metres hurdles in Erfurt on 31 January 2003 in 7.58, shared with Maurice "
    "Wignall, a time he had bettered 95 times indoors; 3,000 fans came out after a snowstorm, and he said he wished he could go on longer.",
    "Dechreuodd Jackson ei dymor ffarwel drwy ennill y 60 metr dros y clwydi yn Erfurt ar 31 Ionawr 2003 mewn 7.58, yn gyfartal â "
    "Maurice Wignall, amser yr oedd wedi ei guro 95 gwaith dan do; daeth 3,000 allan ar ôl storm eira, a dywedodd y carai fynd yn ei flaen."),
   "https://worldathletics.org/news/news/colin-jackson-launches-farewell-tour-with-win")
_c("f19b-wa-cj-cbe", ("World Athletics", "World Athletics"), "Jackson receives CBE (11 December 2003)", _WA,
   ("Jackson retired after the 60 metres hurdles at the World Indoor Championships in Birmingham on 16 March 2003, where he was fifth, "
    "and received the CBE at Buckingham Palace on 10 December, after the MBE of 1990 and OBE of 1999; his words on the day are quoted.",
    "Ymddeolodd Jackson ar ôl y 60 metr dros y clwydi ym Mhencampwriaethau Dan Do’r Byd yn Birmingham ar 16 Mawrth 2003, lle daeth "
    "yn bumed, a derbyniodd y CBE ym Mhalas Buckingham ar 10 Rhagfyr, ar ôl MBE 1990 ac OBE 1999; dyfynnir ei eiriau ar y dydd."),
   "https://worldathletics.org/news/news/jackson-receives-cbe")

_c("f19b-lloyd2-abertywi", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, pp. 357–361: Gruffudd ap Llywelyn and Deheubarth", _LLOYD,
   ("The return to the old lines (Iago in Gwynedd; Hywel and Maredudd, grandsons of Einion ab Owain who fell in 984, in Deheubarth); "
    "Maredudd slain 1035; Rhyd y Groes 1039; the invasion of Ceredigion; Pwll Dyfach 1042, ‘some 5 miles north-west of Carmarthen’; "
    "Aber Tywi 1044; Gruffudd ap Rhydderch’s rising, Swegen’s help in 1046, and the uchelwyr of Ystrad Tywi slaying 140 of the teulu in 1047.",
    "Y dychwelyd at yr hen linachau (Iago yng Ngwynedd; Hywel a Maredudd, wyrion Einion ab Owain a laddwyd yn 984, yn Neheubarth); "
    "lladd Maredudd 1035; Rhyd y Groes 1039; goresgyn Ceredigion; Pwll Dyfach 1042, tua 5 milltir i’r gogledd-orllewin o Gaerfyrddin; "
    "Aber Tywi 1044; gwrthryfel Gruffudd ap Rhydderch, help Swegen yn 1046, a’r uchelwyr yn Ystrad Tywi yn lladd 140 o’r teulu yn 1047."),
   _L2)
_c("f19b-lloyd1-searovers", ("Lloyd", "Lloyd"), "A History of Wales, vol. I, pp. 350–351: the age of the sea-rovers", _LLOYD,
   ("In 1022 Eilaf, a Dane in Cnut’s service, laid waste Dyfed and Mynyw; the Life of Cadog says he invaded Morgannwg with English "
    "and Danes, and the clergy of Llancarfan carried their saint’s shrine to Mamheilad.",
    "Yn 1022 anrheithiodd Eilaf, Daniad yng ngwasanaeth Cnut, Ddyfed a Mynyw; dywed Buchedd Cadog iddo oresgyn Morgannwg gyda Saeson "
    "a Daniaid, a chariodd clerigwyr Llancarfan greirfa eu sant i Famheilad."),
   _L1)
_c("f19b-lloyd1-cadwallon", ("Lloyd", "Lloyd"), "A History of Wales, vol. I, pp. 182–188: Cadwallon and Edwin", _LLOYD,
   ("Edwin’s was the first English invasion of Wales; Belyn of Llŷn fought him at Bryn Edwin in Rhos and Erethlyn (Triads), and "
    "‘Belin moritur’ is entered at 627; Cadwallon’s alliance with Penda was the first time Briton and Englishman made common cause; "
    "some pedigrees say he married Penda’s sister; Bede’s Haethfelth and the ‘bellum Meicen’ of the Historia Brittonum; every bold "
    "defender of Wales was hailed a new Cadwallon, and Gwalchmai called himself ‘a foe to Edwin’; Penda slew Oswald at Maserfeld in 642.",
    "Ymosodiad Edwin oedd goresgyniad Seisnig cyntaf Cymru; ymladdodd Belyn o Lŷn ag ef ym Mryn Edwin yn Rhos ac yn Erethlyn (y "
    "Trioedd), a cheir ‘Belin moritur’ dan 627; cynghrair Cadwallon â Phenda oedd y tro cyntaf i Frython a Sais wneud achos cyffredin; "
    "dywed rhai achau iddo briodi chwaer Penda; Haethfelth Beda a ‘bellum Meicen’ yr Historia Brittonum; galwyd pob amddiffynnwr "
    "dewr ar Gymru yn Gadwallon newydd, a galwodd Gwalchmai ei hun yn ‘gâl Edwin’; lladdodd Penda Oswald ym Maserfeld yn 642."),
   _L1)
_c("f19b-lloyd2-gwaederw", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, pp. 378–382: Gruffudd ap Cynan’s first campaign, 1075", _LLOYD,
   ("Gruffudd was born in Dublin in 1054 or 1055 to Cynan ab Iago and Ragnhildr, granddaughter of Sitric Silkbeard, and fostered at "
    "Swords; his Life is the only biography of a Welsh prince; he landed at Aber Menai, won Robert of Rhuddlan’s help, and 60 men of "
    "Tegeingl and 80 of Anglesey under the sons of Merwydd slew Cynwrig; Chester since 1070, Earl Hugh, and Robert’s castle at "
    "Rhuddlan built in 1073.",
    "Ganed Gruffudd yn Nulyn yn 1054 neu 1055 i Gynan ab Iago a Ragnhildr, wyres Sitric Farf Sidan, a’i fagu ar faeth yn Swords; ei "
    "Fuchedd yw’r unig gofiant i dywysog o Gymro; glaniodd yn Abermenai, cafodd help Robert o Ruddlan, a lladdodd 60 o wŷr Tegeingl "
    "ac 80 o Fôn dan feibion Merwydd Gynwrig; Caer er 1070, Iarll Hugh, a chastell Robert yn Rhuddlan a godwyd yn 1073."),
   _L2)
_c("f19b-lloyd2-bronyrerw", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, pp. 383–385: Trahaearn’s rule and Mynydd Carn", _LLOYD,
   ("Trahaearn ruled Gwynedd 1075–1081 on ‘most insecure foundations’, leading an expedition into Dyfed in 1078; the Norman raid on "
    "Llŷn guided by Gwrgenau; Robert of Rhuddlan seized Rhos and Rhufoniog from Hywel ab Ithel and built Degannwy; in 1081 Gruffudd "
    "sailed from Waterford with Danes, Irish and his own men, joined Rhys at Porth Clais, was blessed by Bishop Sulien, and at Mynydd "
    "Carn Trahaearn, Meilyr and Caradog fell; Meilyr Brydydd’s poem is the earliest datable Welsh verse.",
    "Rheolodd Trahaearn Wynedd 1075–1081 ar ‘sylfeini ansicr iawn’, gan arwain cyrch i Ddyfed yn 1078; cyrch y Normaniaid ar Lŷn dan "
    "arweiniad Gwrgenau; cipiodd Robert o Ruddlan Ros a Rhufoniog oddi ar Hywel ab Ithel a chodi Degannwy; yn 1081 hwyliodd Gruffudd "
    "o Waterford gyda Daniaid, Gwyddyl a’i wŷr ei hun, ymunodd â Rhys ym Mhorth Clais, cafodd fendith yr Esgob Sulien, ac ym Mynydd "
    "Carn syrthiodd Trahaearn, Meilyr a Charadog; cerdd Meilyr Brydydd yw’r farddoniaeth Gymraeg gynharaf y gellir ei dyddio."),
   _L2)

_c("f19b-gac-bigpit", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Underground at Big Pit National Coal Museum",
   ("Amgueddfa Cymru – National Museum Wales, on Google Arts & Culture", "Amgueddfa Cymru, ar Google Arts & Culture"),
   ("Big Pit was part of the Blaenavon Iron and Coal Company’s workings and the town’s most important colliery; over 1,000 worked there "
    "in 1910 and over 1,300 at its peak, raising over a quarter of a million tons a year; the Coity Tip; the kit visitors are given; "
    "contraband; canaries; parties of up to 18 in the cage; a 50-minute walk led by a former miner; women and children pushed drams before the 1840s.",
    "Roedd y Pwll Mawr yn rhan o weithfeydd Cwmni Haearn a Glo Blaenafon a dyma bwll pwysicaf y dref; gweithiai dros 1,000 yno yn 1910 "
    "a thros 1,300 ar ei anterth, yn codi dros chwarter miliwn tunnell y flwyddyn; Tomen Coity; y cyfarpar a roddir i ymwelwyr; "
    "contraband; caneris; hyd at 18 yn y caets; taith 50 munud dan arweiniad cyn-löwr; menywod a phlant yn gwthio’r dramiau cyn y 1840au."),
   "https://artsandculture.google.com/story/RAVBWlMD58yUIg")
_c("f19b-nmw-horses", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Welsh colliery horses (Ceri Thompson, curator of coal)",
   ("Amgueddfa Cymru – Museum Wales blog", "Blog Amgueddfa Cymru"),
   ("Colliery horses were about 15 hands, mostly Welsh Cobs, at least four years old; holidays from 1938 and 1948; 8,000 in Wales in 1947 "
    "and 417 in 1967; about 300 in Blaenafon’s mines and 72 at Big Pit at the start of the 20th century; the last underground horse at "
    "Big Pit came up in 1972 and two worked on the surface to 1974; Gremlin and Robbie retired from Pant y Gasseg in 1999.",
    "Roedd ceffylau’r pyllau tua 15 dyrnfedd, Cobiau Cymreig gan mwyaf, o leiaf yn bedair oed; gwyliau o 1938 a 1948; 8,000 yng Nghymru "
    "yn 1947 a 417 yn 1967; tua 300 ym mhyllau Blaenafon a 72 yn y Pwll Mawr ar ddechrau’r 20fed ganrif; daeth y ceffyl tanddaearol olaf "
    "i fyny o’r Pwll Mawr yn 1972 a gweithiodd dau ar yr wyneb tan 1974; ymddeolodd Gremlin a Robbie o Bant y Gaseg yn 1999."),
   "https://museum.wales/blog/1298/Welsh-colliery-horses/")

_c("f19b-smiles-myddelton", ("Smiles", "Smiles"), "Lives of the Engineers, vol. I, chapters III–IV: Sir Hugh Myddelton",
   ("Samuel Smiles, Lives of the Engineers (John Murray, popular edition, 1904)", "Samuel Smiles, Lives of the Engineers (John Murray, 1904)"),
   ("The opening of the New River on Michaelmas Day 1613, with Thomas Middleton’s verses and the print ‘Sir Hugh Myddelton’s Glory’; "
    "the Mines Royal of Cardiganshire at Cwmsymlog, the Darren and Talybont, ‘Sir Hugh’s Level’, Bushell’s figures; the cup at "
    "Gwaenynog; Lodge near the Dyfi, home of the Pryses of Gogerddan; Sir John Wynn’s letter of 1 September 1625 about Traeth Mawr "
    "and Hugh’s reply of 2 September; Madocks’s later embankment.",
    "Agor yr Afon Newydd ar Ŵyl Fihangel 1613, gyda phenillion Thomas Middleton a’r print ‘Sir Hugh Myddelton’s Glory’; Mwynfeydd "
    "Brenhinol Ceredigion yng Nghwmsymlog, y Darren a Thal-y-bont, ‘Lefel Syr Hugh’, ffigurau Bushell; y cwpan yng Ngwaenynog; Lodge "
    "ger y Ddyfi, cartref Prysiaid Gogerddan; llythyr Syr John Wynn, 1 Medi 1625, am y Traeth Mawr ac ateb Hugh, 2 Medi; morglawdd diweddarach Madocks."),
   "https://archive.org/details/livesengineers02smilgoog")
_c("f19b-dwb-myddelton-family", ("DWB", "Y Bywgraffiadur"), "MYDDELTON family, of Gwaenynog, Denbigh, Chirk and Ruthin", _DWB,
   ("Hugh, youngest son of Richard Myddelton of Denbigh, first sought coal in the Vale of Clwyd; he leased the Cardiganshire mines in "
    "1617; in 1625 he declined Sir John Wynn of Gwydir’s invitation to undertake reclamation work on Traeth Mawr.",
    "Chwiliodd Hugh, mab ieuengaf Richard Myddelton o Ddinbych, am lo yn Nyffryn Clwyd gyntaf; cymerodd brydles ar fwynfeydd "
    "Ceredigion yn 1617; yn 1625 gwrthododd wahoddiad Syr John Wynn o Wydir i adennill tir ar y Traeth Mawr."),
   "https://biography.wales/article/s-MYDD-ELT-1207")

_c("f19b-machin-lg", ("Journal of Liberal History", "Journal of Liberal History"),
   "David Lloyd George, nonconformity and radicalism, c.1890–1906",
   ("Ian Machin, Journal of Liberal History 77 (Winter 2012–13)", "Ian Machin, Journal of Liberal History 77 (Gaeaf 2012–13)"),
   ("Lloyd George spoke 160 times in the five months of committee on the 1902 bill and Balfour called him ‘an eminent "
    "parliamentarian’; the councils refused rate aid, the government answered the ‘Welsh Revolt’ with the Default Bill of 1904, "
    "passive resistance went on, the revival of 1904–05 added 82,000 chapel members; the dispute reunited the Liberals and was "
    "‘of pivotal significance’ in his career.",
    "Siaradodd Lloyd George 160 o weithiau ym mhum mis pwyllgor mesur 1902 a galwodd Balfour ef yn ‘seneddwr o fri’; gwrthododd y "
    "cynghorau gymorth o’r trethi, atebodd y llywodraeth y ‘Gwrthryfel Cymreig’ â Mesur Diffyg 1904, parhaodd y gwrthwynebiad goddefol, "
    "ychwanegodd diwygiad 1904–05 82,000 o aelodau i’r capeli; unodd yr helynt y Rhyddfrydwyr ac roedd yn allweddol yn ei yrfa."),
   "https://liberalhistory.org.uk/wp-content/uploads/2014/10/77_Machin_LG_nonconformity_and_radicalism_1890-1906.pdf")
_c("f19b-hans-merioneth-1905", ("Hansard", "Hansard"),
   "Education (Local Authority Default) Act, 1904 (Merioneth), HC Deb 15 May 1905 vol 146 cc363–401",
   ("Hansard, House of Commons, UK Parliament", "Hansard, Tŷ’r Cyffredin, Senedd y Deyrnas Unedig"),
   ("Osmond Williams, member for Merionethshire, moved the adjournment over the use of the Default Act against Merioneth: the "
    "committee held that managers must first repair their schools; £2,400 had been withheld when only £400 was due; ‘Wales did not "
    "seek disorder. She was a law-abiding nationality’; Sir Alfred Thomas seconded.",
    "Cynigiodd Osmond Williams, aelod Meirionnydd, ohirio’r Tŷ ynghylch defnyddio’r Ddeddf Diffyg yn erbyn Meirionnydd: daliai’r "
    "pwyllgor fod rhaid i’r rheolwyr atgyweirio eu hysgolion yn gyntaf; ataliwyd £2,400 pan nad oedd ond £400 yn ddyledus; ‘Wales did "
    "not seek disorder’; eiliodd Syr Alfred Thomas."),
   "https://api.parliament.uk/historic-hansard/commons/1905/may/15/education-local-authority-default-act")

_c("f19b-lewis-gelligaer", ("Lewis 1849", "Lewis 1849"), "Gellygaer (Gelli-Gaer), in ‘Gelly – Glyn’", _LEWIS,
   ("The Welsh defeat of the Normans at Gellygaer about the close of the eleventh century; the parish nearly fourteen miles by four, "
    "about 30,000 acres, 3,215 people, sheep, commons and peat; the Bute Ironworks at Brithdir (£80,000, 300 men, 400–500 in the "
    "mines), two tramroads; Edward Lewis’s school bequest of 1715; the church of St Cadocus with an eleventh-century font.",
    "Buddugoliaeth y Cymry ar y Normaniaid yng Ngelli-gaer tua diwedd yr unfed ganrif ar ddeg; y plwyf bron yn bedair milltir ar "
    "ddeg wrth bedair, tua 30,000 erw, 3,215 o bobl, defaid, tir comin a mawn; Gwaith Haearn Bute ym Mrithdir (£80,000, 300 o ddynion, "
    "400–500 yn y pyllau), dwy dramffordd; cymynrodd ysgol Edward Lewis yn 1715; eglwys Sant Catwg a’i bedyddfaen o’r unfed ganrif ar ddeg."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp358-385")
_c("f19b-lewis-pwllheli", ("Lewis 1849", "Lewis 1849"), "Pwllheli, in ‘Prestatyn – Pyle’", _LEWIS,
   ("The borough’s government before and after the Municipal Act; a contributory borough with Caernarfon since Henry VIII; about 80 "
    "ten-pound houses; the courts; the Great Marsh lost under the inclosure act for the Gimlet rock; chapels; the poor-law union of "
    "3 June 1837, 32 parishes and 21,609 people.",
    "Llywodraeth y fwrdeistref cyn ac wedi’r Ddeddf Fwrdeistrefol; bwrdeistref gyfrannol gyda Chaernarfon er Harri VIII; tua 80 o "
    "dai deg punt; y llysoedd; colli’r Gors Fawr dan y ddeddf cau tiroedd am graig y Gimbill; capeli; undeb y tlodion, 3 Mehefin 1837, "
    "32 o blwyfi a 21,609 o bobl."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp324-330")
_c("f19b-lewis-denio", ("Lewis 1849", "Lewis 1849"), "Denio (Deneio), in ‘Denio – Donatt’s, Welsh St’", _LEWIS,
   ("The parish of Denio, including Pwllheli, had 2,367 people; its church of St Beuno, L-shaped, half a mile north of the town; the "
    "charities of Grace Stoddart, Lowry Bodvile, Mary Lewis (1811) and Griffith Humphrey’s gift for psalm-singing.",
    "Roedd 2,367 o bobl ym mhlwyf Denio, gan gynnwys Pwllheli; ei eglwys i Feuno, ar ffurf L, hanner milltir i’r gogledd o’r dref; "
    "elusennau Grace Stoddart, Lowry Bodvile, Mary Lewis (1811) a rhodd Griffith Humphrey at ganu salmau."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp304-317")
_c("f19b-lewis-denbigh", ("Lewis 1849", "Lewis 1849"), "Denbigh, in ‘Denbigh – Denbighshire’", _LEWIS,
   ("The old parish church of St Marcellus at Whitchurch, about a mile from Denbigh; services moved to St Hilary’s but funerals stayed "
    "at Whitchurch; brasses of Richard Myddelton and Jane; monuments of Humphrey Llwyd, Sir John Salusbury and Twm o’r Nant.",
    "Hen eglwys blwyf Marchell yn yr Eglwys Wen, tua milltir o Ddinbych; symudodd y gwasanaethau i Eglwys Hilari ond arhosodd yr "
    "angladdau yn yr Eglwys Wen; pres Richard Myddelton a Jane; cofebau Humphrey Llwyd, Syr John Salusbury a Thwm o’r Nant."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp288-304")
_c("f19b-cadw-whitchurch", ("Cadw", "Cadw"), "Parish Church of St Marcella (also known as Whitchurch), Denbigh (listed building 952)", _CADW,
   ("Site of the seventh-century cell of St Marchell; parish church of Denbigh after Henry de Lacy’s town and castle, almost a mile "
    "from the walls like Ruthin and Caernarfon; a twin-naved Vale of Clwyd church remodelled about 1500 with a west tower; porch of "
    "1722; hammerbeam roofs; font of 1640, pulpit of 1683, screen of 1908; Salusbury arms on a window; render that gave the name Whitchurch.",
    "Safle cell Marchell o’r seithfed ganrif; eglwys blwyf Dinbych wedi tref a chastell Henry de Lacy, bron filltir o’r muriau fel "
    "Rhuthun a Chaernarfon; eglwys ddeugorff Dyffryn Clwyd a ailwampiwyd tua 1500 gyda thŵr gorllewinol; cyntedd 1722; toeau "
    "trawstiau gordd; bedyddfaen 1640, pulpud 1683, sgrin 1908; arfau’r Salbriaid ar ffenestr; y gwyngalch a roes yr enw Eglwys Wen."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=952")
_c("f19b-cadw-marchwiel", ("Cadw", "Cadw"), "Church of SS Marcella and Deiniol, Marchwiel (listed building 1614)", _CADW,
   ("A church recorded from 1254; rebuilt by subscription in 1774; tower of 1789 by James Wyatt for Philip Yorke of Erddig; Eginton "
    "window of 1788 with Edisbury, Yorke and Cust arms; monuments of John Meller (Scheemakers) and Philip Yorke (Westmacott); Grade II*.",
    "Eglwys a gofnodir o 1254; ailgodwyd drwy danysgrifiad yn 1774; tŵr 1789 gan James Wyatt i Philip Yorke o Erddig; ffenestr "
    "Eginton 1788 ag arfau Edisbury, Yorke a Cust; cofebau John Meller (Scheemakers) a Philip Yorke (Westmacott); Gradd II*."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1614")

_c("f19b-cadw-ysgwrn", ("Cadw", "Cadw"), "Yr Ysgwrn Farmhouse, stable and cartshed (listed building 5217)", _CADW,
   ("An early nineteenth-century farmhouse built in 1830; in the tithe of 1849 a farm of over 168 acres owned by Anne Jones and "
    "farmed by Griffith Williams; kitchen range and crane, slate pantry, flagged floors; five of Hedd Wyn’s chairs in the parlour; Grade II*.",
    "Ffermdy o ddechrau’r bedwaredd ganrif ar bymtheg a godwyd yn 1830; yn rhestr degwm 1849 fferm o dros 168 erw yn eiddo i Anne "
    "Jones a’i ffermio gan Griffith Williams; grât a chraen y gegin, pantri llechi, lloriau llechfaen; pump o gadeiriau Hedd Wyn yn y parlwr; Gradd II*."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=5217")
_c("f19b-dwb-heddwyn", ("DWB", "Y Bywgraffiadur"), "EVANS, ELLIS HUMPHREY (Hedd Wyn; 1887–1917), poet", _DWB,
   ("Educated at the elementary and Sunday school, self-taught; his father and maternal grandfather were poets; second at Aberystwyth "
    "in 1916 with his awdl on Strata Florida; enlisted early in 1917 in the 15th battalion, Royal Welch Fusiliers; Yr Arwr half written "
    "at Trawsfynydd, finished at Litherland; Cerddi’r Bugail (1918) paid with subscriptions for Merrifield’s statue; second edition 1931.",
    "Addysg yr ysgol elfennol a’r ysgol Sul, a hunanaddysg; beirdd oedd ei dad a’i daid ar ochr ei fam; ail yn Aberystwyth yn 1916 "
    "ag awdl Ystrad Fflur; ymunodd yn gynnar yn 1917 â 15fed bataliwn y Ffiwsilwyr Cymreig; hanner Yr Arwr wedi ei ysgrifennu yn "
    "Nhrawsfynydd a’i gorffen yn Litherland; talodd Cerddi’r Bugail (1918), gyda thanysgrifiadau, am gerflun Merrifield; ail argraffiad 1931."),
   "https://biography.wales/article/s-EVAN-HUM-1887")
_c("f19b-cwgc-artillerywood", ("CWGC", "CWGC"), "Artillery Wood Cemetery (visitor guide)",
   ("Commonwealth War Graves Commission with Westtoer", "Comisiwn Beddau Rhyfel y Gymanwlad gyda Westtoer"),
   ("The ground was captured by the Guards Division on 31 July 1917, the first day of the Third Ypres offensive; Hedd Wyn and Francis "
    "Ledwidge, killed by shellfire that day, were laid to rest there after the war, Evans in Plot II, Row F, Grave 11.",
    "Cipiwyd y tir gan Adran y Gwarchodlu ar 31 Gorffennaf 1917, diwrnod cyntaf trydedd frwydr Ypres; claddwyd Hedd Wyn a Francis "
    "Ledwidge, a laddwyd gan sieliau y diwrnod hwnnw, yno wedi’r rhyfel, Evans yn Llain II, Rhes F, Bedd 11."),
   "https://admin.cwgc.org/media/xovlbmjr/artillery-wood-cemetery-westtoer-en.pdf")

_c("f19b-dwb-yorke-philip", ("DWB", "Y Bywgraffiadur"), "YORKE, PHILIP (1743–1804), of Erddig, antiquary", _DWB,
   ("Born at Erddig 29 July 1743, Hardwicke’s godson; Eton, Benet College, Lincoln’s Inn; Society of Antiquaries 1768; an "
    "enlightened landlord; married Diana Wynn of Dyffryn Aled in 1782; Tracts of Powys (1795) expanded into The Royal Tribes of Wales, "
    "printed by John Painter of Wrexham; arms of North Wales families in the hall; died 19 March 1804, buried at Marchwiel.",
    "Ganed yn Erddig 29 Gorffennaf 1743, mab bedydd Hardwicke; Eton, Coleg Benet, Lincoln’s Inn; Cymdeithas yr Hynafiaethwyr 1768; "
    "landlord goleuedig; priododd Diana Wynn o Ddyffryn Aled yn 1782; ehangwyd Tracts of Powys (1795) yn The Royal Tribes of Wales, "
    "a argraffwyd gan John Painter o Wrecsam; arfau teuluoedd y Gogledd yn y neuadd; bu farw 19 Mawrth 1804, a’i gladdu ym Marchwiail."),
   "https://biography.wales/article/s-YORK-PHI-1743")
_c("f19b-dwb-yorke-scott", ("DWB", "Y Bywgraffiadur"), "YORKE, PHILIP SCOTT (1905–1976), Squire of Erddig", _DWB,
   ("Born at Erddig 23 March 1905; Shrewsbury and Corpus Christi, Cambridge; actor at Northampton from 1930 and with his own London and "
    "County Players; the Education Corps in the war; preached in chapels, rode a penny-farthing, lectured with a magic lantern; over "
    "15,000 documents went to the Clwyd Record Office; his ashes buried at Marchwiel.",
    "Ganed yn Erddig 23 Mawrth 1905; Amwythig a Corpus Christi, Caergrawnt; actor yn Northampton o 1930 a chyda’i London and County "
    "Players ei hun; Corfflu Addysg yn y rhyfel; pregethai yn y capeli, marchogai feic ceiniog a ffyrling, darlithiai â llusern hud; "
    "aeth dros 15,000 o ddogfennau i Archifdy Clwyd; claddwyd ei lwch ym Marchwiail."),
   "https://biography.wales/article/s6-YORK-SCO-1905")

_c("f19b-griffith-mjr", ("Griffith 1899", "Griffith 1899"),
   "Rev. Morgan John Rhys, ‘The Welsh Baptist hero of civil and religious liberty of the 18th century’",
   ("John T. Griffith (Lansford, Pa., 1899), with a chapter on Beulah by J. F. Barnes", "John T. Griffith (Lansford, Pa., 1899), gyda phennod ar Beulah gan J. F. Barnes"),
   ("Describes Rhys’s 1793 Guide to Sunday schools in Welsh (48 pages, printed at Carmarthen); Beulah on the Frankstown Road, its plan "
    "copied from Philadelphia, its log houses, people, library of about 600 books, and the first schools of Cambria County; the choice "
    "of Ebensburg as county seat in 1805 and Beulah’s decline to a few heaps of stones and a graveyard.",
    "Disgrifia Arweinydd Rhys i’r ysgolion Sul yn Gymraeg, 1793 (48 tudalen, a argraffwyd yng Nghaerfyrddin); Beulah ar Ffordd "
    "Frankstown, ei chynllun ar batrwm Philadelphia, ei thai coed, ei phobl, llyfrgell o tua 600 o lyfrau, ac ysgolion cyntaf Swydd "
    "Cambria; dewis Ebensburg yn dref sirol yn 1805 a dirywiad Beulah yn ychydig domenni cerrig a mynwent."),
   "https://archive.org/details/revmorganjohnrhy00grif")

# ================================================================ briog
ADD["person:briog"] = dict(
    en=[
        "## Home for the Winter Feast",
        "Of all Briog’s years in Wales, the Latin Life lingers longest over one day: the day he came home from Paris. He was twenty-five, "
        "and he travelled with a single boy for company. He reached his father’s house while the family were keeping their great winter "
        "feast, with drinking, games and the singing of ballads.[[cite:f19b-lbs1-brioc]]",
        "His mother ran to him the moment she saw him and covered him with kisses, and she led him to his father, who wept for joy and "
        "could hardly keep his feet. Briog spoke to them of the faith, and they bore it gladly, forgiving him much in their happiness at "
        "having their son home again.[[cite:f19b-lbs1-brioc]]",
        "Then he set to work among his own people. He built a church that the Life calls Landa Magna, the great llan, which the Lives "
        "of the British Saints takes to be Llandyfrïog, and pupils flocked to him. His mother, Eldruda, longed so deeply for the life "
        "of religion that she wished to leave her home and take the veil, though her family would not let her go.[[cite:f19b-lbs1-brioc]]",
        "## The Name on the Stones",
        "From Ceredigion the story of Briog runs on into the names he left behind. His first name, Briomaglus, would in time have become "
        "Briafael, and that is the form kept at St Briavel’s in Gloucestershire. An inscribed stone at Llandyfaelog near Brecon reads "
        "‘Briamail Flou’, the cross of Briomaglus the Fair, and a wood called Kelli Uriauael, Briafael’s grove, is named in the Stanzas "
        "of the Graves.[[cite:f19b-lbs1-brioc]]",
        "The name Llandyfrïog carries a mark of honour too. The ‘ty’ set before his name is a word of respect and esteem, found also in "
        "Tysul and in Teilo, and in Brittany the saints were often given a second name ending in ‘oc’, with ‘to’ before it. The name Brioc "
        "itself, the same scholars say, comes from the same root as Brychan.[[cite:f19b-lbs1-brioc]]",
        "## The Voyage of the Hundred and Sixty-Eight",
        "When he was well on in years, Briog resolved to cross the sea for good. He gathered a great company of followers, a hundred and "
        "sixty-eight of them, the Life says, and they all sailed in one vessel. On the voyage the ship struck a whale and was nearly "
        "wrecked, and they put into harbour to mend it. The Lives of the British Saints places that landing at the head of Padstow "
        "harbour in Cornwall, close to his church of St Breock.[[cite:f19b-lbs1-brioc]]",
        "By now he was an old man, and on land his monks drew him along in a cart while he sang the psalms. One evening, as he chanted "
        "vespers, a pack of wolves came upon them. The brothers fled and left their abbot in the cart, and the wolves stood all round it, "
        "but not one of them touched him. Then the lord of that country, Conan, came up and drove the beasts away. Conan received Briog "
        "with great kindness, and after a fast of seven days the saint baptised him. From Cornwall Briog sailed on to Brittany and came "
        "ashore at the Port d’Ach, in Finistère.[[cite:f19b-lbs1-brioc]]",
        "## The Spring Beside the Gouet",
        "His last journey ended on the Gouet, where Briog camped beside a spring with eighty-four of his monks. Rhiwal, lord of the Britons "
        "who had settled that coast, came to see who these strangers were, and in Briog he found one of his own family. ‘This is my "
        "cousin Briocius,’ the Life has him say, ‘the best of leaders from over the sea.’ Rhiwal gave him the land called the Champ de "
        "Rouvre, the oak field, and on his deathbed he left him all his lands at Lishillon.[[cite:f19b-lbs1-brioc]]",
        "As he grew very old, Briog would go apart into a cave where a spring rose and never failed, to be alone with God. That cave is "
        "now a chapel beneath a larger chapel, and the spring is covered by a stone fountain-house of the same age. There he died at "
        "ninety. A priest named Marcan saw angels bearing his soul to heaven, and a monk named Sivanus, far away over the sea, dreamt that "
        "he saw Briog climb a ladder into the heavenly land; he took ship at once and, after seven days at sea, reached the monastery in "
        "time for the burial. So the son of Ceredigion was laid to rest among the Britons over the sea, in the place that still bears "
        "his name.[[cite:f19b-lbs1-brioc]]",
    ],
    cy=[
        "## Adref at y wledd aeaf",
        "O’r holl flynyddoedd a dreuliodd Briog yng Nghymru, ar un diwrnod yr oeda’r Fuchedd Ladin hiraf: y diwrnod y daeth adref o "
        "Baris. Roedd yn bump ar hugain oed, a dim ond un bachgen yn gwmni iddo. Cyrhaeddodd dŷ ei dad pan oedd y teulu’n cadw eu gwledd "
        "aeaf fawr, gydag yfed, chwaraeon a chanu baledi.[[cite:f19b-lbs1-brioc]]",
        "Rhedodd ei fam ato cyn gynted ag y gwelodd ef a’i gusanu drosodd a throsodd, a’i arwain at ei dad, a wylodd gan lawenydd ac na "
        "allai prin sefyll ar ei draed. Soniodd Briog wrthynt am y ffydd, a goddefasant hynny’n llawen, gan faddau llawer iddo yn eu "
        "hapusrwydd o gael eu mab adref eto.[[cite:f19b-lbs1-brioc]]",
        "Yna aeth ati i weithio ymhlith ei bobl ei hun. Cododd eglwys a eilw’r Fuchedd yn Landa Magna, y llan fawr, sef Llandyfrïog "
        "ym marn y Lives of the British Saints, a heidiodd disgyblion ato. Hiraethai ei fam, Eldruda, mor ddwys am fywyd crefydd nes "
        "dymuno gadael ei chartref a chymryd y wisg, ond ni fynnai ei theulu ei gollwng.[[cite:f19b-lbs1-brioc]]",
        "## Yr enw ar y meini",
        "O Geredigion mae hanes Briog yn ymestyn i’r enwau a adawodd ar ei ôl. Byddai ei enw cyntaf, Briomaglus, wedi troi ymhen amser "
        "yn Briafael, a dyna’r ffurf a gadwyd yn St Briavel’s yn swydd Gaerloyw. Ar garreg arysgrifedig yn Llandyfaelog ger Aberhonddu "
        "ceir ‘Briamail Flou’, croes Briomaglus Felyn, ac enwir coed o’r enw Kelli Uriauael, celli Briafael, yn Englynion y "
        "Beddau.[[cite:f19b-lbs1-brioc]]",
        "Mae arwydd o anrhydedd yn yr enw Llandyfrïog hefyd. Gair o barch yw’r ‘ty’ o flaen ei enw, a geir hefyd yn Nhysul ac yn Nheilo, "
        "ac yn Llydaw rhoddid yn aml ail enw i’r saint yn diweddu ag ‘oc’, a ‘to’ o’i flaen. Daw’r enw Brioc ei hun, medd yr un "
        "ysgolheigion, o’r un gwreiddyn â Brychan.[[cite:f19b-lbs1-brioc]]",
        "## Mordaith yr wyth a thrigain a chant",
        "Pan oedd ymhell mewn oed, penderfynodd Briog groesi’r môr am byth. Casglodd gwmni mawr o ddilynwyr, cant chwe deg ac wyth "
        "ohonynt, medd y Fuchedd, a hwyliodd pob un ohonynt mewn un llong. Ar y fordaith trawodd y llong yn erbyn morfil a bu bron â "
        "dryllio, ac aethant i harbwr i’w thrwsio. Gesyd y Lives of the British Saints y glanio hwnnw ym mhen harbwr Padstow yng "
        "Nghernyw, yn ymyl ei eglwys yn St Breock.[[cite:f19b-lbs1-brioc]]",
        "Roedd yn hen ŵr erbyn hyn, ac ar y tir tynnai ei fynaich ef mewn cert tra canai yntau’r salmau. Un hwyr, ac yntau’n llafarganu’r "
        "gosber, daeth haid o fleiddiaid arnynt. Ffodd y brodyr a gadael eu habad yn y cert, a safodd y bleiddiaid o’i amgylch, ond ni "
        "chyffyrddodd yr un ohonynt ag ef. Yna daeth arglwydd y wlad honno, Conan, a gyrru’r bwystfilod ymaith. Croesawodd Conan Friog yn "
        "garedig iawn, ac ar ôl ympryd o saith niwrnod bedyddiodd y sant ef. O Gernyw hwyliodd Briog ymlaen i Lydaw a glanio ym Mhorth "
        "Ach, yn Finistère.[[cite:f19b-lbs1-brioc]]",
        "## Y ffynnon ar lan y Gouet",
        "Daeth ei daith olaf i ben ar y Gouet, lle gwersyllodd Briog wrth ffynnon gyda phedwar ar bymtheg a thrigain o’i fynaich. Daeth "
        "Rhiwal, arglwydd y Brythoniaid a oedd wedi ymsefydlu ar y glannau hynny, i weld pwy oedd y dieithriaid, a chafodd yn Briog un o’i "
        "deulu ei hun. ‘Dyma fy nghefnder Briocius,’ medd y Fuchedd ar ei wefusau, ‘y gorau o arweinwyr dros y môr.’ Rhoes Rhiwal iddo’r "
        "tir a elwid y Champ de Rouvre, maes y derw, ac ar ei wely angau gadawodd iddo ei holl diroedd yn Lishillon.[[cite:f19b-lbs1-brioc]]",
        "Wrth heneiddio’n fawr, âi Briog o’r neilltu i ogof lle tarddai ffynnon nad oedd byth yn sychu, i fod ar ei ben ei hun gyda Duw. "
        "Capel dan gapel mwy yw’r ogof honno heddiw, a thŷ ffynnon o garreg o’r un oes dros y ffynnon. Yno y bu farw yn ddeg a phedwar "
        "ugain. Gwelodd offeiriad o’r enw Marcan angylion yn dwyn ei enaid i’r nefoedd, a breuddwydiodd mynach o’r enw Sivanus, ymhell dros "
        "y môr, iddo weld Briog yn dringo ysgol i wlad nef; cymerodd long ar unwaith ac, ar ôl saith niwrnod ar y môr, cyrhaeddodd y "
        "fynachlog mewn pryd i’r angladd. Felly y rhoddwyd mab Ceredigion i orffwys ymhlith y Brythoniaid dros y môr, yn y lle sy’n dwyn "
        "ei enw o hyd.[[cite:f19b-lbs1-brioc]]",
    ],
)

# ================================================================ colin-jackson
ADD["person:colin-jackson"] = dict(
    en=[
        "## First Steps in Cottbus",
        "Colin’s first medal for his country came long before Stuttgart. At the European Junior Championships in Cottbus in 1985 he "
        "took silver in the 110 metres hurdles behind his British team-mate Jon Ridgeon, and from that day he spent eighteen years in the "
        "fast lane of world athletics.[[cite:f19b-wa-cj-preview]]",
        "Nearly two decades later, in February 2003, Ridgeon was master of ceremonies at a Grand Prix meeting in Birmingham, and before "
        "Colin went to his marks in the 60 metres hurdles his old rival played the film of the Stuttgart world record on the arena’s giant "
        "screen. A television crew followed Colin round that night, making a tribute commissioned by another former rival, Nigel Walker, "
        "by then Head of Sport at BBC Wales.[[cite:f19b-wa-cj-preview]]",
        "## The Olympic Story",
        "The one prize that never came his way was Olympic gold. The silver he won behind Roger Kingdom in Seoul in 1988 remained his "
        "only Olympic medal: he was seventh in Barcelona in 1992, fourth in Atlanta in 1996 and fifth in Sydney in 2000.[[cite:f19b-wa-cj-preview]]",
        "Barcelona hurt the most, he said, ‘because I was most probably in the best shape of my life in 1992.’ His answer came a year "
        "later: in 1993 he won his first world title and broke Kingdom’s world record, and in 1994 he was unbeaten. ‘Of course I enjoyed "
        "that World record race in Stuttgart in 1993,’ he said, ‘but I have to say the whole of 1994 was the high point for me. It was "
        "just a great feeling: training, competing and not losing.’[[cite:f19b-wa-cj-preview]]",
        "## A Record for the Ages",
        "By 2003 his 12.91 seconds was already the longest-standing single performance in the history of the event. Renaldo Nehemiah had "
        "held the record for longer in all, but with three different times, and Colin pointed out that only two hundredths of a second "
        "separated Nehemiah’s mark of 1981 from his own of 1993: ‘it’s obviously a difficult thing to hit through that ceiling, otherwise "
        "people would have done it.’[[cite:f19b-wa-cj-preview]]",
        "No British athlete had won more major championship medals, and no British man had worn his country’s vest more often. In "
        "Birmingham he pulled it on for the seventy-first time, as captain of the Great Britain team. He had given all twenty-five of his "
        "championship medals to his parents; what he kept for himself was a collection of more than seventy wrist-watches. ‘Some people "
        "like cuckoo clocks. Some people like trains. I like watches,’ he said.[[cite:f19b-wa-cj-preview]]",
        "## The Farewell Tour",
        "His last season was a farewell tour. It began in Erfurt on 31 January 2003 with a win in 7.58 seconds, shared with Maurice "
        "Wignall of Jamaica when the photograph could not part them, a time Colin had bettered ninety-five times indoors. Three thousand "
        "people had come out after a day of snow to see him. ‘It’s inspiring,’ he said. ‘I wish I could go on longer.’[[cite:f19b-wa-cj-erfurt]]",
        "The final curtain fell at the World Indoor Championships in Birmingham on Sunday 16 March 2003, where he ran his last 60 metres "
        "hurdles and finished fifth. That December he went to Buckingham Palace to receive the CBE. ‘I thought I would be quite cool,’ he "
        "said, ‘but it is just amazing how the emotions kick in. I’d been at the top in athletics for 18 years, so it’s a whole new "
        "lifestyle for me now.’ It was the third honour the boy from Cardiff had received, and both his world records still "
        "stood.[[cite:f19b-wa-cj-cbe]]",
    ],
    cy=[
        "## Camau cyntaf yn Cottbus",
        "Daeth medal gyntaf Colin dros ei wlad ymhell cyn Stuttgart. Ym Mhencampwriaethau Iau Ewrop yn Cottbus yn 1985 enillodd arian "
        "yn y 110 metr dros y clwydi y tu ôl i’w gyd-aelod o dîm Prydain, Jon Ridgeon, ac o’r diwrnod hwnnw treuliodd ddeunaw mlynedd yn "
        "lôn gyflym athletau’r byd.[[cite:f19b-wa-cj-preview]]",
        "Bron ugain mlynedd yn ddiweddarach, ym mis Chwefror 2003, Ridgeon oedd yn arwain y seremonïau mewn cyfarfod Grand Prix yn "
        "Birmingham, a chyn i Colin fynd at y llinell yn y 60 metr dros y clwydi dangosodd ei hen wrthwynebydd ffilm record byd Stuttgart "
        "ar sgrin enfawr yr arena. Dilynodd criw teledu Colin y noson honno, yn gwneud teyrnged a gomisiynwyd gan hen wrthwynebydd arall, "
        "Nigel Walker, Pennaeth Chwaraeon BBC Cymru erbyn hynny.[[cite:f19b-wa-cj-preview]]",
        "## Yr hanes Olympaidd",
        "Yr un wobr na ddaeth i’w ran oedd aur Olympaidd. Yr arian a enillodd y tu ôl i Roger Kingdom yn Seoul yn 1988 oedd ei unig fedal "
        "Olympaidd: bu’n seithfed yn Barcelona yn 1992, yn bedwerydd yn Atlanta yn 1996 ac yn bumed yn Sydney yn 2000.[[cite:f19b-wa-cj-preview]]",
        "Barcelona a frifodd fwyaf, meddai, ‘because I was most probably in the best shape of my life in 1992.’ Daeth ei ateb flwyddyn yn "
        "ddiweddarach: yn 1993 enillodd ei deitl byd cyntaf a thorri record byd Kingdom, ac yn 1994 ni chafodd ei guro. ‘Of course I "
        "enjoyed that World record race in Stuttgart in 1993,’ meddai, ‘but I have to say the whole of 1994 was the high point for me. It "
        "was just a great feeling: training, competing and not losing.’[[cite:f19b-wa-cj-preview]]",
        "## Record i’r oesoedd",
        "Erbyn 2003 ei 12.91 eiliad oedd y perfformiad unigol a safodd hiraf yn hanes y ras. Roedd Renaldo Nehemiah wedi dal y record yn "
        "hwy at ei gilydd, ond â thri amser gwahanol, a nododd Colin mai dim ond dau ganfed ran o eiliad oedd rhwng marc Nehemiah yn 1981 "
        "a’i farc ef yn 1993: ‘it’s obviously a difficult thing to hit through that ceiling, otherwise people would have done it.’[[cite:f19b-wa-cj-preview]]",
        "Nid oedd yr un athletwr o Brydain wedi ennill mwy o fedalau mewn pencampwriaethau mawr, a’r un dyn o Brydain wedi gwisgo crys ei "
        "wlad yn amlach. Yn Birmingham fe’i gwisgodd am yr unfed tro ar ddeg a thrigain, yn gapten tîm Prydain Fawr. Roedd wedi rhoi pob un "
        "o’i bum medal ar hugain i’w rieni; yr hyn a gadwodd iddo’i hun oedd casgliad o fwy na saith deg o watshis. ‘Some people like "
        "cuckoo clocks. Some people like trains. I like watches,’ meddai.[[cite:f19b-wa-cj-preview]]",
        "## Y daith ffarwel",
        "Taith ffarwel oedd ei dymor olaf. Dechreuodd yn Erfurt ar 31 Ionawr 2003 â buddugoliaeth mewn 7.58 eiliad, yn gyfartal â Maurice "
        "Wignall o Jamaica pan na allai’r llun eu gwahanu, amser yr oedd Colin wedi ei guro bum gwaith a phedwar ugain dan do. Roedd tair "
        "mil o bobl wedi dod allan ar ôl diwrnod o eira i’w weld. ‘It’s inspiring,’ meddai. ‘I wish I could go on longer.’[[cite:f19b-wa-cj-erfurt]]",
        "Disgynnodd y llen ym Mhencampwriaethau Dan Do’r Byd yn Birmingham ddydd Sul 16 Mawrth 2003, lle rhedodd ei 60 metr olaf dros y "
        "clwydi a dod yn bumed. Y mis Rhagfyr hwnnw aeth i Balas Buckingham i dderbyn y CBE. ‘I thought I would be quite cool,’ meddai, "
        "‘but it is just amazing how the emotions kick in. I’d been at the top in athletics for 18 years, so it’s a whole new lifestyle for "
        "me now.’ Dyna’r drydedd anrhydedd i’r bachgen o Gaerdydd, ac roedd ei ddwy record byd yn sefyll o hyd.[[cite:f19b-wa-cj-cbe]]",
    ],
)

# ================================================================ aber-tywi
ADD["battle:abertywi1044"] = dict(
    en=[
        "## The Grandsons of Einion",
        "To see why Hywel ab Edwin fought so long for the south, the story must go back a generation. After the bold reigns of Llywelyn "
        "ap Seisyll and Rhydderch ab Iestyn, Lloyd explains, both north and south went back to their ancient royal lines. Iago ab Idwal "
        "was chosen to rule Gwynedd, and Deheubarth took as its lords Hywel and Maredudd, grandsons of Einion ab Owain, who had fallen in "
        "AD 984.[[cite:f19b-lloyd2-abertywi]]",
        "It did not last. Maredudd ab Edwin was slain in 1035, and in 1039, after a reign of six years, Iago fell in Gwynedd, and the only "
        "son of Llywelyn ap Seisyll, Gruffudd, stepped into the place his father had once filled. From then on Hywel stood alone as the "
        "heir of the old line of the south.[[cite:f19b-lloyd2-abertywi]]",
        "## The Victory at Rhyd y Groes",
        "Gruffudd made his name in his very first year. At Rhyd y Groes, a ford on the Severn near Welshpool, he fell suddenly on a Mercian "
        "army that had no warning of his coming and crushed it. Its leader Edwin, brother of Earl Leofric of Mercia, was killed with other "
        "men of note, and the victory raised Gruffudd at once, in Lloyd’s words, to be ‘the terror of the border, portentous and "
        "invincible’.[[cite:f19b-lloyd2-abertywi]]",
        "With the border safe, Gruffudd turned south. In that same year he invaded Ceredigion, and so began the long struggle with Hywel "
        "that would run through Pencader and Pwlldyfach and end, five years later, at the mouth of the Tywi.[[cite:f19b-lloyd2-abertywi]]",
        "## Sea-Rovers on the Coast of Dyfed",
        "The Norse fleet that Hywel brought to the Tywi came from a world the people of Dyfed knew only too well. For generations the "
        "sea-rovers had raided the coasts of Wales. In 1022 a Dane named Eilaf, in the service of King Cnut, laid waste Dyfed and Mynyw, "
        "St Davids, and the Life of Cadog tells how he came into Morgannwg with a mixed force of English and Danes, so that the clergy of "
        "Llancarfan carried the shrine of their saint up to the hills of Mamheilad for safety.[[cite:f19b-lloyd1-searovers]]",
        "Hywel himself had beaten such raiders. In 1042 he met a host of Danish marauders at Pwlldyfach, some five miles north-west of "
        "Carmarthen, and overthrew them. Two years later, an exile, he came back to the same country with the help of a Danish fleet, so "
        "that the men of the northern seas whom he had fought in 1042 sailed with him in 1044.[[cite:f19b-lloyd2-abertywi]]",
        "## The South Still Unbowed",
        "Aber Tywi gave Gruffudd the crown of the south, but the south did not yet take him to its heart. The son of Rhydderch, Lloyd "
        "notes, was able to stir the provincial feeling of Deheubarth against the man from the north, and so strong was the movement that "
        "in 1046 Gruffudd ap Llywelyn sought English help, and Earl Swegen, son of Godwine, went with him through South "
        "Wales.[[cite:f19b-lloyd2-abertywi]]",
        "The next year the uchelwyr of Ystrad Tywi, ‘now as ever untamable in their independence’, fell suddenly on Gruffudd’s teulu, his "
        "household guard, and killed a hundred and forty of them. For the next eight years it was Gruffudd ap Rhydderch who reigned as "
        "king of Deheubarth. The crown won beside the Tywi had to be won again, and only in 1055 did Gruffudd ap Llywelyn make it his for "
        "good.[[cite:f19b-lloyd2-abertywi]]",
    ],
    cy=[
        "## Wyrion Einion",
        "I weld pam y brwydrodd Hywel ab Edwin mor hir dros y de, rhaid mynd yn ôl genhedlaeth. Wedi teyrnasiadau beiddgar Llywelyn ap "
        "Seisyll a Rhydderch ab Iestyn, eglura Lloyd, dychwelodd y gogledd a’r de at eu hen linachau brenhinol. Dewiswyd Iago ab Idwal i "
        "reoli Gwynedd, a chymerodd Deheubarth yn arglwyddi Hywel a Maredudd, wyrion Einion ab Owain, a gwympodd yn 984 OC.[[cite:f19b-lloyd2-abertywi]]",
        "Ni pharhaodd hynny. Lladdwyd Maredudd ab Edwin yn 1035, ac yn 1039, wedi teyrnasu chwe blynedd, cwympodd Iago yng Ngwynedd, a "
        "chamodd unig fab Llywelyn ap Seisyll, Gruffudd, i’r lle a lanwodd ei dad gynt. O hynny ymlaen safai Hywel ar ei ben ei hun yn "
        "etifedd hen linach y de.[[cite:f19b-lloyd2-abertywi]]",
        "## Y fuddugoliaeth yn Rhyd y Groes",
        "Gwnaeth Gruffudd ei enw yn ei flwyddyn gyntaf un. Yn Rhyd y Groes, rhyd ar afon Hafren ger y Trallwng, disgynnodd yn ddirybudd ar "
        "fyddin o Fersia nad oedd yn disgwyl dim a’i dryllio. Lladdwyd ei harweinydd Edwin, brawd yr Iarll Leofric o Fersia, gyda gwŷr "
        "blaenllaw eraill, a chododd y fuddugoliaeth Ruffudd ar unwaith, yng ngeiriau Lloyd, i fod yn ‘the terror of the border, "
        "portentous and invincible’.[[cite:f19b-lloyd2-abertywi]]",
        "A’r ffin yn ddiogel, trodd Gruffudd tua’r de. Yr un flwyddyn goresgynnodd Geredigion, ac felly y dechreuodd yr ymdrech hir â "
        "Hywel a fyddai’n mynd drwy Bencader a Phwll Dyfach ac yn gorffen, bum mlynedd yn ddiweddarach, yn aber Tywi.[[cite:f19b-lloyd2-abertywi]]",
        "## Môr-ladron ar arfordir Dyfed",
        "Daeth y llynges Norsaidd a ddygodd Hywel i’r Tywi o fyd yr oedd pobl Dyfed yn ei adnabod yn rhy dda. Ers cenedlaethau bu’r "
        "môr-ladron yn ysbeilio glannau Cymru. Yn 1022 anrheithiodd Daniad o’r enw Eilaf, yng ngwasanaeth y Brenin Cnut, Ddyfed a Mynyw, "
        "Tyddewi, a dywed Buchedd Cadog iddo ddod i Forgannwg gyda llu cymysg o Saeson a Daniaid, fel y cariodd clerigwyr Llancarfan "
        "greirfa eu sant i fryniau Mamheilad o’r ffordd.[[cite:f19b-lloyd1-searovers]]",
        "Roedd Hywel ei hun wedi trechu ysbeilwyr o’r fath. Yn 1042 cyfarfu â llu o anrheithwyr Danaidd ym Mhwll Dyfach, tua phum milltir "
        "i’r gogledd-orllewin o Gaerfyrddin, a’u gorchfygu. Ddwy flynedd yn ddiweddarach, ac yntau’n alltud, daeth yn ôl i’r un wlad gyda "
        "help llynges Ddanaidd, fel yr hwyliodd gwŷr y moroedd gogleddol a ymladdodd ag ef yn 1042 gydag ef yn 1044.[[cite:f19b-lloyd2-abertywi]]",
        "## Y de heb blygu",
        "Rhoes Aber Tywi goron y de i Ruffudd, ond nid oedd y de eto wedi ei gofleidio. Gallodd mab Rhydderch, noda Lloyd, gynhyrfu "
        "teimlad taleithiol Deheubarth yn erbyn y gŵr o’r gogledd, a chymaint oedd y mudiad nes i Ruffudd ap Llywelyn yn 1046 geisio help "
        "o Loegr, ac aeth yr Iarll Swegen, mab Godwine, gydag ef drwy’r De.[[cite:f19b-lloyd2-abertywi]]",
        "Y flwyddyn wedyn disgynnodd uchelwyr Ystrad Tywi, ‘now as ever untamable in their independence’, yn sydyn ar deulu Gruffudd, ei "
        "osgordd, a lladd cant a deugain ohonynt. Am yr wyth mlynedd nesaf Gruffudd ap Rhydderch a deyrnasai’n frenin Deheubarth. Bu rhaid "
        "ennill eto’r goron a enillwyd ar lan Tywi, a dim ond yn 1055 y’i gwnaeth Gruffudd ap Llywelyn yn eiddo iddo am byth.[[cite:f19b-lloyd2-abertywi]]",
    ],
)

# ================================================================ cadwallon
ADD["person:cadwallon"] = dict(
    en=[
        "## Belyn of Llŷn and the Hill of Edwin",
        "Cadwallon’s narrow escape on Ynys Lannog came at the end of a long war. Edwin’s attack on Gwynedd, Lloyd writes, was the first "
        "English invasion of Wales, and he came with every advantage: a fleet on the Irish Sea, probably fitted out at Chester, an army "
        "fresh from its victory over the Britons of Elmet, and a name great enough to keep his own borders safe.[[cite:f19b-lloyd1-cadwallon]]",
        "There was no lack of spirit in the defence. The Triads remember Belyn of Llŷn, who fought Edwin with his teulu, his war band, at "
        "Bryn Edwin in Rhos, and again at Erethlyn near Eglwys-fach. Rhos, between the Clwyd and the Conwy, was the very ground on which to "
        "stop an army marching on Anglesey, and Lloyd thought the Hill of Edwin might be the place now called Bryn yr Odyn, near "
        "Llanelian. That Belyn was a real man the Welsh Annals show, for they record his death in AD 627.[[cite:f19b-lloyd1-cadwallon]]",
        "## An Alliance Never Seen Before",
        "When Cadwallon came back from Ireland, he did something new. He made an alliance with Penda, leader of the Mercians, the English "
        "settlers of the upper Trent. Never before, so far as Lloyd could see, had Briton and Englishman made common cause in any quarrel "
        "in the island.[[cite:f19b-lloyd1-cadwallon]]",
        "Penda had his own reasons, for as a Mercian he resented the power of Northumbria. Cadwallon had learnt in hard years that his "
        "first task was to break Edwin, and he had nothing to fear from Mercia, still a young kingdom. Some Welsh pedigrees even say that "
        "Cadwallon married Penda’s sister.[[cite:f19b-lloyd1-cadwallon]]",
        "## Where Was Meigen?",
        "Where the great battle of AD 633 was fought is still not settled. Bede calls the place Haethfelth and gives the impression that "
        "it lay in or near Deira, so Hatfield near Doncaster has long been the favourite choice. The Saxon Genealogies in the Historia "
        "Brittonum call it ‘bellum Meicen’, the battle of Meigen, and later Welsh poems place a Meigen near the Breiddin, on the borders of "
        "Montgomeryshire and Shropshire.[[cite:f19b-lloyd1-cadwallon]]",
        "Lloyd’s judgement was that the battle was most likely fought in the north, at a place the Cymry called Meigen, and that it was "
        "later confused in Welsh poetry with the better-known Meigen on the edge of Powys. Of the last battle there is less doubt: Bede and "
        "Adomnán agree that Oswald, with a much smaller army, came by a night march and fell on Cadwallon’s camp at dawn, and Lloyd places "
        "that camp some ten miles south of Heavenfield, by the stream now called Rowley Water.[[cite:f19b-lloyd1-cadwallon]]",
        "## A New Cadwallon",
        "Cadwallon fell, but his name did not. The memory of his long duel with Edwin, Lloyd writes, ‘deeply impressed itself on the "
        "minds of his fellow-countrymen’, so that Edwin became the very type of the English enemy, and every bold defender of the freedom "
        "of Wales was hailed as a new Cadwallon.[[cite:f19b-lloyd1-cadwallon]]",
        "In the twelfth century the court poet Gwalchmai could still sing ‘Gwalchmai y’m gelwir, gal Edwin ac Eingl’, ‘Gwalchmai am I "
        "called, a foe to Edwin and every Englishman’, and a poem in the Book of Taliesin looks to the day ‘when Cadwallon returns o’er the "
        "Irish sea’.[[cite:f19b-lloyd1-cadwallon]]",
        "Nor did the alliance with Mercia end at Hexham. Penda carried on the struggle against Northumbria, and in AD 642 he attacked and "
        "slew Oswald himself in the battle of Maserfeld. Cadwallon, in Lloyd’s words, holds ‘a place in the forefront of those who have "
        "earned the grateful remembrance of the Welsh race by vigorous championship of the national cause’.[[cite:f19b-lloyd1-cadwallon]]",
    ],
    cy=[
        "## Belyn o Lŷn a Bryn Edwin",
        "Daeth dihangfa gyfyng Cadwallon ar Ynys Lannog ar ddiwedd rhyfel hir. Ymosodiad Edwin ar Wynedd, medd Lloyd, oedd y goresgyniad "
        "Seisnig cyntaf ar Gymru, a daeth â phob mantais o’i blaid: llynges ar Fôr Iwerddon, a baratowyd yng Nghaer mae’n debyg, byddin yn "
        "newydd o’i buddugoliaeth ar Frythoniaid Elfed, ac enw digon mawr i gadw ei ffiniau ei hun yn ddiogel.[[cite:f19b-lloyd1-cadwallon]]",
        "Nid oedd prinder ysbryd yn yr amddiffyn. Cofia’r Trioedd am Felyn o Lŷn, a ymladdodd ag Edwin gyda’i deulu, ei osgordd, ym Mryn "
        "Edwin yn Rhos, ac eto yn Erethlyn ger Eglwys-fach. Rhos, rhwng Clwyd a Chonwy, oedd yr union dir i atal byddin ar ei ffordd i "
        "Fôn, a thybiai Lloyd mai Bryn Edwin efallai yw’r lle a elwir heddiw Bryn yr Odyn, ger Llanelian. Dengys Annales Cambriae fod Belyn "
        "yn ŵr o gig a gwaed, oherwydd cofnodant ei farw yn 627 OC.[[cite:f19b-lloyd1-cadwallon]]",
        "## Cynghrair na welwyd ei bath",
        "Pan ddaeth Cadwallon yn ôl o Iwerddon, gwnaeth rywbeth newydd. Gwnaeth gynghrair â Phenda, arweinydd y Mersiaid, Saeson blaenau "
        "Trent. Erioed o’r blaen, hyd y gallai Lloyd weld, nid oedd Brython a Sais wedi gwneud achos cyffredin mewn unrhyw ffrae yn yr "
        "ynys.[[cite:f19b-lloyd1-cadwallon]]",
        "Roedd gan Penda ei resymau ei hun, oherwydd fel Mersiad digiai at nerth Northumbria. Roedd Cadwallon wedi dysgu mewn blynyddoedd "
        "caled mai ei waith cyntaf oedd torri Edwin, ac nid oedd ganddo ddim i’w ofni gan Fersia, teyrnas ifanc o hyd. Dywed rhai achau "
        "Cymreig hyd yn oed i Gadwallon briodi chwaer Penda.[[cite:f19b-lloyd1-cadwallon]]",
        "## Ble roedd Meigen?",
        "Nid yw’n sicr o hyd ble yr ymladdwyd brwydr fawr 633 OC. Geilw Beda y lle yn Haethfelth gan roi’r argraff ei fod yn Deifr neu’n "
        "agos ati, felly Hatfield ger Doncaster fu’r dewis poblogaidd ers tro. Geilw’r Achau Seisnig yn yr Historia Brittonum hi yn "
        "‘bellum Meicen’, brwydr Meigen, a rhydd cerddi Cymraeg diweddarach Feigen ger y Breiddin, ar ffin sir Drefaldwyn a swydd "
        "Amwythig.[[cite:f19b-lloyd1-cadwallon]]",
        "Barn Lloyd oedd mai yn y gogledd yr ymladdwyd y frwydr yn fwyaf tebyg, mewn lle a alwai’r Cymry yn Meigen, a’i chymysgu wedyn yn "
        "y farddoniaeth â’r Feigen fwy adnabyddus ar ffin Powys. Am y frwydr olaf mae llai o amheuaeth: cytuna Beda ac Adomnán i Oswald, â "
        "byddin lawer llai, ddod ar ymdaith nos a tharo ar wersyll Cadwallon gyda’r wawr, a gesyd Lloyd y gwersyll hwnnw tua deng milltir "
        "i’r de o Heavenfield, ar lan y nant a elwir heddiw Rowley Water.[[cite:f19b-lloyd1-cadwallon]]",
        "## Cadwallon newydd",
        "Cwympodd Cadwallon, ond nid ei enw. Gwnaeth y cof am ei ornest hir ag Edwin, medd Lloyd, argraff ddofn ar feddwl ei gyd-wladwyr, "
        "fel yr aeth Edwin yn batrwm o’r gelyn Seisnig, a chyfarchwyd pob amddiffynnwr dewr ar ryddid Cymru yn Gadwallon "
        "newydd.[[cite:f19b-lloyd1-cadwallon]]",
        "Yn y ddeuddegfed ganrif gallai’r bardd llys Gwalchmai ganu o hyd ‘Gwalchmai y’m gelwir, gal Edwin ac Eingl’, ac edrych y mae "
        "cerdd yn Llyfr Taliesin at y dydd ‘Pan dyfu gatwallawn dros eigyawn iwerdon’.[[cite:f19b-lloyd1-cadwallon]]",
        "Ni ddaeth y gynghrair â Mersia i ben yn Hexham chwaith. Daliodd Penda ati yn erbyn Northumbria, ac yn 642 OC ymosododd ar Oswald "
        "ei hun a’i ladd ym mrwydr Maserfeld. Saif Cadwallon, yng ngeiriau Lloyd, ‘in the forefront of those who have earned the grateful "
        "remembrance of the Welsh race by vigorous championship of the national cause’.[[cite:f19b-lloyd1-cadwallon]]",
    ],
)

# ================================================================ bigpit
ADD["place:bigpit"] = dict(
    en=[
        "## At Its Peak",
        "Behind the museum of today lies a great working pit. Big Pit was part of a wider network of coal workings set up by the Blaenavon "
        "Iron and Coal Company, and it was the most important colliery in the town. In 1910 it employed more than a thousand people, and "
        "at its peak more than 1,300 worked there, raising over a quarter of a million tons of coal a year.[[cite:f19b-gac-bigpit]]",
        "Its waste was tipped on the hillside to make the Coity Tip, a great heap of spoil that has since been made firm so that it is "
        "unlikely to slide. Big Pit closed in 1980 and reopened three years later as a museum. Its winding engine, more than fifty years old, has been fully modernised with safety systems and computers, and at the pit top the timekeeper’s office has been restored and the officials’ lodge made into a first aid room.[[cite:f19b-gac-bigpit]]",
        "## Into the Cage",
        "A visit still begins where every shift began. At the pit top visitors are given helmets, cap lamps, belts, batteries and "
        "self-rescuers, the same kit the miners carried; the self-rescuer is a breathing set that gives a miner time to reach the surface "
        "if there is gas underground. Nothing that could cause an explosion may go down: naked flames and the wrong kind of battery are "
        "‘contraband’. In the early days the only light came from candles, and canaries were taken below to give warning of "
        "gas.[[cite:f19b-gac-bigpit]]",
        "The cage carries parties of up to eighteen visitors down the shaft, though far more were crammed into it when the pit was "
        "working. At the bottom a former miner leads the way on a walk of some fifty minutes past the coal faces, the engine houses and the "
        "stables, explaining how the coal was won and carried. Before the 1840s it was women and children who pushed or pulled the drams of "
        "coal to the pit bottom, hundreds of times a day.[[cite:f19b-gac-bigpit]]",
        "## The Horses of Big Pit",
        "For many visitors the stables, underground and on the surface, are the part they remember best, for they still bear the names of "
        "the horses that worked there. At the start of the twentieth century some 300 horses worked in the coal mines of Blaenafon, 72 of "
        "them at Big Pit alone.[[cite:f19b-nmw-horses]]",
        "They were not little ponies. Welsh colliery horses stood about fifteen hands high, mostly of the Welsh Cob type, and they had to "
        "be at least four years old before they went to work, hauling the drams from the coal face to the shaft. In 1938, when the colliers "
        "won a week’s paid holiday, the horses were usually brought up to the surface for theirs too, and by 1948 men and horses both had a "
        "fortnight.[[cite:f19b-nmw-horses]]",
        "In 1947 there were some 8,000 colliery horses in Wales, and by 1967 only 417. The last underground horse at Big Pit was brought "
        "up in 1972, though two went on working on the surface until 1974. The last Welsh colliery horses of all, Gremlin and Robbie, "
        "retired from Pant y Gasseg mine near Pontypool in 1999. They shared the miners’ conditions and dangers, the museum’s curator of "
        "coal writes, and the success of the industrial revolution was owed in good part to them; their names still hang above the stalls "
        "where they rested.[[cite:f19b-nmw-horses]]",
    ],
    cy=[
        "## Ar ei anterth",
        "Y tu ôl i’r amgueddfa heddiw mae pwll glo mawr a fu’n gweithio. Roedd y Pwll Mawr yn rhan o rwydwaith ehangach o weithfeydd glo "
        "a sefydlodd Cwmni Haearn a Glo Blaenafon, a dyma bwll pwysicaf y dref. Yn 1910 cyflogai fwy na mil o bobl, ac ar ei anterth "
        "gweithiai mwy na 1,300 yno, yn codi dros chwarter miliwn tunnell o lo bob blwyddyn.[[cite:f19b-gac-bigpit]]",
        "Taflwyd ei wastraff ar ochr y bryn i wneud Tomen Coity, tomen fawr o rwbel a sefydlogwyd ers hynny fel nad yw’n debyg o lithro. "
        "Caeodd y Pwll Mawr yn 1980 ac ailagor yn amgueddfa dair blynedd yn ddiweddarach. Mae ei injan weindio, sy’n hŷn na hanner can mlwydd oed, wedi ei moderneiddio’n llwyr â systemau diogelwch a chyfrifiaduron, ac ar ben y pwll adferwyd swyddfa’r ceidwad amser a throi porthdy’r swyddogion yn ystafell cymorth cyntaf.[[cite:f19b-gac-bigpit]]",
        "## I mewn i’r caets",
        "Mae ymweliad yn dechrau o hyd lle dechreuai pob shifft. Ar ben y pwll rhoddir i ymwelwyr helmedau, lampau cap, gwregysau, "
        "batrïau a ‘self-rescuers’, yr un cyfarpar a gariai’r glowyr; offer anadlu yw’r ‘self-rescuer’ sy’n rhoi amser i löwr gyrraedd yr "
        "wyneb os oes nwy dan ddaear. Ni chaiff dim a allai achosi ffrwydrad fynd i lawr: ‘contraband’ yw fflamau noeth a’r math anghywir "
        "o fatri. Yn y dyddiau cynnar canhwyllau oedd yr unig olau, ac âi caneris i lawr i rybuddio am nwy.[[cite:f19b-gac-bigpit]]",
        "Mae’r caets yn cludo hyd at ddeunaw o ymwelwyr ar y tro i lawr y siafft, er bod llawer mwy wedi eu gwasgu iddo pan oedd y pwll "
        "yn gweithio. Ar y gwaelod mae cyn-löwr yn arwain taith o ryw hanner can munud heibio i’r wynebau glo, y tai injan a’r stablau, gan "
        "egluro sut y cloddid ac y cludid y glo. Cyn y 1840au menywod a phlant a wthiai neu a dynnai’r dramiau glo at waelod y pwll, "
        "gannoedd o weithiau’r dydd.[[cite:f19b-gac-bigpit]]",
        "## Ceffylau’r Pwll Mawr",
        "I lawer o ymwelwyr y stablau, dan ddaear ac ar yr wyneb, yw’r rhan a gofiant orau, oherwydd mae enwau’r ceffylau a weithiai yno "
        "arnynt o hyd. Ar ddechrau’r ugeinfed ganrif gweithiai tua 300 o geffylau ym mhyllau glo Blaenafon, 72 ohonynt yn y Pwll Mawr ei "
        "hun.[[cite:f19b-nmw-horses]]",
        "Nid merlod bach oeddynt. Safai ceffylau pyllau Cymru tua phymtheg dyrnfedd, Cobiau Cymreig gan mwyaf, a rhaid oedd iddynt fod "
        "yn bedair oed o leiaf cyn mynd i weithio, yn tynnu’r dramiau o’r wyneb glo at y siafft. Yn 1938, pan enillodd y glowyr wythnos o "
        "wyliau â thâl, dygid y ceffylau i’r wyneb am eu gwyliau hwythau fel arfer, ac erbyn 1948 câi dynion a cheffylau bythefnos.[[cite:f19b-nmw-horses]]",
        "Yn 1947 roedd tua 8,000 o geffylau yn y pyllau yng Nghymru, ac erbyn 1967 dim ond 417. Dygwyd y ceffyl tanddaearol olaf i fyny "
        "o’r Pwll Mawr yn 1972, er i ddau barhau i weithio ar yr wyneb tan 1974. Ymddeolodd ceffylau olaf pyllau Cymru, Gremlin a Robbie, o "
        "bwll Pant y Gaseg ger Pont-y-pŵl yn 1999. Rhannent amodau a pheryglon y glowyr, medd curadur glo’r amgueddfa, ac roedd llwyddiant "
        "y chwyldro diwydiannol yn ddyledus iddynt i raddau helaeth; mae eu henwau yn dal uwchben y stalau lle y gorffwysent.[[cite:f19b-nmw-horses]]",
    ],
)

# ================================================================ gwaed-erw
ADD["battle:gwaederw"] = dict(
    en=[
        "## Born in Dublin",
        "The young man who won at Gwaed Erw had grown up far from Gwynedd. His father, Cynan ab Iago, had found a safe refuge in the Danish "
        "kingdom of Dublin while Gruffudd ap Llywelyn ruled Wales, and there he married Ragnhildr, a granddaughter of King Sitric of the "
        "Silken Beard. Gruffudd was born in Dublin in 1054 or 1055 and, in the Irish way, was fostered, brought up by a family at Swords, a "
        "few miles north of the city.[[cite:f19b-lloyd2-gwaederw]]",
        "As he grew to manhood and learnt the history of his house, Lloyd writes, his eyes turned more and more to Wales and the kingdom of "
        "which he was the rightful heir. No great career was open to him in Ireland, for his mother’s family had ceased to rule in Dublin, "
        "and when news came of the death of Bleddyn ap Cynfyn he judged that the hour had come ‘to strike a blow for legitimacy and ancient "
        "blood’.[[cite:f19b-lloyd2-gwaederw]]",
        "## The Landing at Abermenai",
        "He knew where his strength lay: in the pride of Môn, Arfon and Llŷn, which would not take orders from Powys. So he landed at "
        "Abermenai, the port and ferry at the western mouth of the Menai Strait, and the leading men of the district gladly welcomed "
        "him.[[cite:f19b-lloyd2-gwaederw]]",
        "Help from any quarter was welcome. Gruffudd sailed to Rhuddlan and won the aid of Robert of Rhuddlan, and a small, chosen band, "
        "sixty men from Robert’s lordship of Tegeingl and eighty from Anglesey, was sent into Llŷn under the three sons of Merwydd, men of "
        "that cantref who had taken shelter from Cynwrig’s followers in the sanctuary of Beuno at Clynnog Fawr. The attack was so sudden "
        "that Cynwrig was surprised and slain, and the sons of Merwydd won back their old place. From there the host marched south into "
        "Meirionnydd.[[cite:f19b-lloyd2-gwaederw]]",
        "## The Only Life of a Welsh Prince",
        "Almost all of this is known from one book. Gruffudd, Lloyd notes, has ‘the unique distinction among Welsh princes of being the "
        "subject of a biography’. It was not written in his lifetime but in the reign of his son Owain, near enough to his day to be a "
        "valuable witness; the Welsh Annals and the Brut do no more than mention his seizing of Anglesey, the death of Cynwrig and the "
        "battle of Bron yr Erw.[[cite:f19b-lloyd2-gwaederw]]",
        "Lloyd allowed for the biographer’s wish to make the most of his hero, yet he judged that the story agrees in general with all that "
        "is known of the time, and he used it ‘without hesitation’. Arthur Jones published its text with a translation and historical "
        "notes at Manchester in 1910.[[cite:f19b-lloyd2-gwaederw]]",
        "## Normans on the Northern Coast",
        "Why did Gruffudd turn on Rhuddlan so soon after Gwaed Erw? Because the Normans on the northern coast were, in Lloyd’s words, ‘a "
        "most dangerous menace to Welsh independence’. Since 1070 Chester had been the centre of a power that never rested in its efforts "
        "to win land from the Welsh, held first by Gherbod of Flanders and then by Hugh of Avranches, who for thirty years dominated the "
        "northern March.[[cite:f19b-lloyd2-gwaederw]]",
        "Earl Hugh’s chief lieutenant was his cousin Robert, trained in arms at the court of Edward the Confessor. In 1073, at King "
        "William’s command, a castle was built for him on the site of Gruffudd ap Llywelyn’s old stronghold at Rhuddlan, as a base against "
        "Rhos and Rhufoniog and later against Anglesey and Eryri, and Robert had already tried to take King Bleddyn by surprise. It was "
        "against these invaders that Gruffudd would in the end win the successes that, Lloyd wrote, ‘for ever defeated their ambitions in "
        "this part of the country’.[[cite:f19b-lloyd2-gwaederw]]",
    ],
    cy=[
        "## Ganed yn Nulyn",
        "Ymhell o Wynedd y magwyd y llanc a enillodd yng Ngwaed Erw. Roedd ei dad, Cynan ab Iago, wedi cael lloches ddiogel yn nheyrnas "
        "Ddanaidd Dulyn tra rheolai Gruffudd ap Llywelyn Gymru, ac yno priododd Ragnhildr, wyres y Brenin Sitric Farf Sidan. Ganed Gruffudd "
        "yn Nulyn yn 1054 neu 1055 ac, yn null y Gwyddyl, fe’i rhoddwyd ar faeth gyda theulu yn Swords, rai milltiroedd i’r gogledd o’r "
        "ddinas.[[cite:f19b-lloyd2-gwaederw]]",
        "Wrth dyfu’n ddyn a dysgu hanes ei dylwyth, medd Lloyd, trôi ei lygaid fwyfwy at Gymru a’r deyrnas yr oedd yn etifedd cyfreithlon "
        "iddi. Nid oedd gyrfa fawr yn ei aros yn Iwerddon, oherwydd roedd teulu ei fam wedi peidio â rheoli yn Nulyn, a phan ddaeth y "
        "newydd am farw Bleddyn ap Cynfyn barnodd fod yr awr wedi dod ‘to strike a blow for legitimacy and ancient blood’.[[cite:f19b-lloyd2-gwaederw]]",
        "## Glanio yn Abermenai",
        "Gwyddai ble roedd ei nerth: ym malchder Môn, Arfon a Llŷn, na fynnent gymryd gorchmynion gan Bowys. Felly glaniodd yn Abermenai, "
        "y porthladd a’r fferi ym mhen gorllewinol Afon Menai, a chroesawodd gwŷr blaenllaw’r fro ef yn llawen.[[cite:f19b-lloyd2-gwaederw]]",
        "Croeso i help o unrhyw gyfeiriad. Hwyliodd Gruffudd i Ruddlan a chael cymorth Robert o Ruddlan, ac anfonwyd mintai fechan "
        "ddethol, trigain o wŷr o arglwyddiaeth Robert yn Nhegeingl a phedwar ugain o Fôn, i Lŷn dan dri mab Merwydd, gwŷr o’r cantref "
        "hwnnw a gafodd loches rhag dilynwyr Cynwrig yn noddfa Beuno yng Nghlynnog Fawr. Mor sydyn oedd yr ymosodiad nes y daliwyd Cynwrig "
        "yn ddiarwybod a’i ladd, ac adenillodd meibion Merwydd eu hen safle. Oddi yno ymdeithiodd y llu tua’r de i Feirionnydd.[[cite:f19b-lloyd2-gwaederw]]",
        "## Unig fuchedd tywysog o Gymro",
        "O un llyfr y gwyddys bron y cyfan o hyn. Mae gan Ruffudd, noda Lloyd, ‘the unique distinction among Welsh princes of being the "
        "subject of a biography’. Nid yn ei oes ef yr ysgrifennwyd hi ond yn nheyrnasiad ei fab Owain, yn ddigon agos at ei ddydd i fod yn "
        "dyst gwerthfawr; nid yw Annales Cambriae a’r Brut yn gwneud mwy na sôn am gipio Môn, marw Cynwrig a brwydr Bron yr Erw.[[cite:f19b-lloyd2-gwaederw]]",
        "Caniatâi Lloyd am awydd y cofiannydd i wneud y gorau o’i arwr, ond barnai fod yr hanes yn cytuno at ei gilydd â’r cyfan a wyddys "
        "am yr oes, a defnyddiodd ef ‘without hesitation’. Cyhoeddodd Arthur Jones ei destun gyda chyfieithiad a nodiadau hanesyddol ym "
        "Manceinion yn 1910.[[cite:f19b-lloyd2-gwaederw]]",
        "## Normaniaid ar arfordir y gogledd",
        "Pam y trodd Gruffudd ar Ruddlan mor fuan wedi Gwaed Erw? Am fod y Normaniaid ar arfordir y gogledd, yng ngeiriau Lloyd, yn ‘a "
        "most dangerous menace to Welsh independence’. Er 1070 bu Caer yn ganolfan nerth na orffwysai byth yn ei ymdrech i ennill tir "
        "gan y Cymry, yn nwylo Gherbod o Fflandrys yn gyntaf ac yna Hugh o Avranches, a fu’n tra-arglwyddiaethu ar y Mers gogleddol am "
        "ddeng mlynedd ar hugain.[[cite:f19b-lloyd2-gwaederw]]",
        "Prif raglaw’r Iarll Hugh oedd ei gefnder Robert, a hyfforddwyd mewn arfau yn llys Edward y Cyffeswr. Yn 1073, ar orchymyn y "
        "Brenin Wiliam, codwyd castell iddo ar safle hen gadarnle Gruffudd ap Llywelyn yn Rhuddlan, yn ganolfan yn erbyn Rhos a Rhufoniog "
        "ac wedyn yn erbyn Môn ac Eryri, ac roedd Robert eisoes wedi ceisio dal y Brenin Bleddyn yn ddiarwybod. Yn erbyn y goresgynwyr hyn "
        "yr enillai Gruffudd yn y diwedd y llwyddiannau a fu, medd Lloyd, yn ‘for ever defeated their ambitions in this part of the "
        "country’.[[cite:f19b-lloyd2-gwaederw]]",
    ],
)

# ================================================================ bron-yr-erw
ADD["battle:bronyrerw"] = dict(
    en=[
        "## Six Years of Trahaearn",
        "Bron yr Erw made Trahaearn ap Caradog master of Gwynedd, but his power, Lloyd writes, ‘rested on most insecure foundations’. He "
        "was strong enough in 1078 to lead an army into Dyfed, yet he was menaced on two sides: by Gruffudd, who never ceased harrying him "
        "from the sea, and by the Normans, who saw in the divided state of the country the best of reasons to push on with their "
        "conquest.[[cite:f19b-lloyd2-bronyrerw]]",
        "## The Normans in Llŷn",
        "The Life of Gruffudd tells of a great Norman raid on Llŷn in these years. Earl Hugh of Chester, Robert of Rhuddlan, Warin of "
        "Shrewsbury and one Walter led a host of knights and foot soldiers across the passes of Eryri, with Gwrgenau ap Seisyll and the men "
        "of Powys, who had fought against Gruffudd at Bron yr Erw, as their guides, and they camped for a week in the "
        "cantref.[[cite:f19b-lloyd2-bronyrerw]]",
        "More dangerous still, Lloyd thought, was the slow but steady advance along the northern coast. Robert of Rhuddlan seized Rhos and "
        "Rhufoniog from their lord, Hywel ab Ithel, made him a prisoner, and built a new castle at Degannwy, on the site of an ancient "
        "British fortress above the Conwy, to be the starting point for the conquest of Gwynedd. Neither Trahaearn nor Hywel could stop "
        "him, and it would, Lloyd judged, have fallen to Trahaearn to be the next victim, had not Gruffudd ap Cynan come back.[[cite:f19b-lloyd2-bronyrerw]]",
        "## The Road from Waterford",
        "Gruffudd’s answer came in 1081. He sailed from Waterford harbour with a strong force from Ireland: Danes wielding two-edged axes, "
        "Irish foot soldiers with darts and war-flails that swung spiked balls of iron, and his own warriors with shield and glaive. At "
        "Porth Clais near St Davids he joined Rhys ap Tewdwr of Deheubarth, who had taken sanctuary there, and the two kings marched out of "
        "St Davids with the blessing of Bishop Sulien and his clergy.[[cite:f19b-lloyd2-bronyrerw]]",
        "At the close of the day they came upon the enemy’s camp at Mynydd Carn, a place never identified for certain, though it cannot "
        "have been far from the borders of Dyfed. Rhys, the Life says, wished to wait until morning, but Gruffudd would brook no delay and "
        "charged in the fading light. Trahaearn fell there, with Meilyr ap Rhiwallon and Caradog ap Gruffudd, lord of Morgannwg, and "
        "Gruffudd went on to enter into possession of his own. Gwrgenau of Powys, who had led the men of Powys at Bron yr Erw, was slain soon after by the sons of Rhys Sais. Yet the hour of Gruffudd’s final triumph, Lloyd warns, had not yet come, for the tide of Norman invasion was then at its height in North Wales.[[cite:f19b-lloyd2-bronyrerw]]",
        "## The First Dated Welsh Poem",
        "The poet Meilyr Brydydd sang of that campaign, speaking as a prophet of what was to come, and his poem, Lloyd notes, is the "
        "earliest piece of Welsh verse whose date can be fixed from its own historical allusions. So the defeat at Bron yr Erw stands at "
        "the head of a story that ends in poetry: the king who had been carried unwilling from the field above Clynnog, and borne away to "
        "Wexford, came back after six years to be king of Gwynedd once more.[[cite:f19b-lloyd2-bronyrerw]]",
    ],
    cy=[
        "## Chwe blynedd Trahaearn",
        "Gwnaeth Bron yr Erw Drahaearn ap Caradog yn feistr ar Wynedd, ond gorffwysai ei nerth, medd Lloyd, ‘on most insecure "
        "foundations’. Roedd yn ddigon cryf yn 1078 i arwain byddin i Ddyfed, ond roedd dan fygythiad o ddwy ochr: gan Ruffudd, nad "
        "ataliodd byth ei boeni o’r môr, a chan y Normaniaid, a welai yng nghyflwr rhanedig y wlad y rheswm gorau dros fwrw ymlaen â’u "
        "concwest.[[cite:f19b-lloyd2-bronyrerw]]",
        "## Y Normaniaid yn Llŷn",
        "Sonia Buchedd Gruffudd am gyrch mawr gan y Normaniaid ar Lŷn yn y blynyddoedd hyn. Arweiniodd yr Iarll Hugh o Gaer, Robert o "
        "Ruddlan, Warin o’r Amwythig ac un Walter lu o farchogion a gwŷr traed dros fylchau Eryri, gyda Gwrgenau ap Seisyll a gwŷr Powys, a "
        "ymladdodd yn erbyn Gruffudd ym Mron yr Erw, yn dywyswyr iddynt, a gwersyllasant am wythnos yn y cantref.[[cite:f19b-lloyd2-bronyrerw]]",
        "Mwy peryglus fyth, ym marn Lloyd, oedd y symud araf ond cyson ar hyd arfordir y gogledd. Cipiodd Robert o Ruddlan Ros a "
        "Rhufoniog oddi ar eu harglwydd, Hywel ab Ithel, ei garcharu, a chodi castell newydd yn Negannwy, ar safle hen gaer Frythonig uwch "
        "afon Conwy, yn fan cychwyn i goncwest Gwynedd. Ni allai Trahaearn na Hywel ei atal, a Thrahaearn, barnai Lloyd, a fyddai’r nesaf "
        "i syrthio, oni bai i Ruffudd ap Cynan ddod yn ôl.[[cite:f19b-lloyd2-bronyrerw]]",
        "## Y ffordd o Waterford",
        "Daeth ateb Gruffudd yn 1081. Hwyliodd o harbwr Waterford gyda llu cryf o Iwerddon: Daniaid yn chwifio bwyeill daufiniog, gwŷr "
        "traed Gwyddelig â gwaywffyn bychain a ffustiau rhyfel yn chwyrlïo peli haearn pigog, a’i ryfelwyr ei hun â tharian a chleddyf "
        "hir. Ym Mhorth Clais ger Tyddewi ymunodd â Rhys ap Tewdwr o Ddeheubarth, a oedd wedi ceisio noddfa yno, ac ymdeithiodd y ddau "
        "frenin allan o Dyddewi gyda bendith yr Esgob Sulien a’i glerigwyr.[[cite:f19b-lloyd2-bronyrerw]]",
        "Ar derfyn y dydd daethant ar wersyll y gelyn ym Mynydd Carn, lle na wyddys i sicrwydd ble y mae, er na all fod ymhell o derfynau "
        "Dyfed. Dymunai Rhys, medd y Fuchedd, aros tan y bore, ond ni oddefai Gruffudd oedi a rhuthrodd yn y gwyll. Cwympodd Trahaearn "
        "yno, gyda Meilyr ap Rhiwallon a Charadog ap Gruffudd, arglwydd Morgannwg, ac aeth Gruffudd rhagddo i feddiannu’r hyn a oedd yn "
        "eiddo iddo. Lladdwyd Gwrgenau o Bowys, a arweiniodd wŷr Powys ym Mron yr Erw, yn fuan wedyn gan feibion Rhys Sais. Ac eto nid oedd awr buddugoliaeth derfynol Gruffudd wedi dod, rhybuddia Lloyd, oherwydd roedd llanw’r goresgyniad Normanaidd ar ei uchaf yng Ngogledd Cymru bryd hynny.[[cite:f19b-lloyd2-bronyrerw]]",
        "## Y gerdd Gymraeg ddyddiedig gyntaf",
        "Canodd y bardd Meilyr Brydydd am yr ymgyrch honno, gan lefaru fel proffwyd am yr hyn oedd i ddod, a’i gerdd ef, noda Lloyd, yw’r "
        "darn cynharaf o farddoniaeth Gymraeg y gellir pennu ei ddyddiad o’i gyfeiriadau hanesyddol ei hun. Felly saif y gorchfygiad ym Mron "
        "yr Erw ar ddechrau hanes sy’n gorffen mewn barddoniaeth: daeth y brenin a ddygwyd yn groes i’w ewyllys o’r maes uwchben Clynnog, ac "
        "a gludwyd i Wexford, yn ôl ymhen chwe blynedd i fod yn frenin Gwynedd unwaith eto.[[cite:f19b-lloyd2-bronyrerw]]",
    ],
)

# ================================================================ hugh-myddelton
ADD["person:hugh-myddelton"] = dict(
    en=[
        "## Michaelmas Day, 1613",
        "The opening of the New River was one of the great days of London. The Corporation had chosen Hugh’s brother Thomas as Lord Mayor "
        "for the coming year, and on Michaelmas Day 1613 the citizens gathered in great numbers at the new cistern at Islington, with the "
        "Lord Mayor, the aldermen and the Common Council, to see the water let in.[[cite:f19b-smiles-myddelton]]",
        "Some three score labourers in green Monmouth caps, carrying the spades and mattocks they had dug with, marched round the cistern "
        "to drums and trumpets, and a speech in verse by Thomas Middleton was read for them. It named the men who had made the river, from "
        "the overseer, ‘an antient souldier and an artizan’, the clerk and the mathematician, to the bricklayer, the borer, the labourers "
        "and the keeper of Amwell Head, ‘yet these but parcels of six hundred more’. Then the floodgates were thrown open and the water "
        "rushed in, amid cheers, the firing of mortars and the pealing of bells. A print of the day was later published under the title "
        "‘Sir Hugh Myddelton’s Glory’.[[cite:f19b-smiles-myddelton]]",
        "## Sir Hugh’s Level",
        "Hugh’s great Welsh venture was the silver of north Cardiganshire. Elizabeth I incorporated the Company of Mines Royal in 1568. "
        "Myddelton leased the company’s Cardiganshire lead and silver mines in 1617, including Cwmsymlog and the Darren mines, between "
        "Aberystwyth and Pumlumon; the mines had been so drowned by water that little had come of them.[[cite:f19b-dwb-myddelton-family,f19b-smiles-myddelton]]",
        "Hugh and his partners worked them with profit for about sixteen years. An engine was used at Cwmsymlog, and one of the levels there "
        "is still called ‘Sir Hugh’s Level’. Thomas Bushell later said that Sir Hugh had sent a hundred pounds’ weight of pure silver to the "
        "Mint every week, and that his profits had been at least two thousand pounds a month. On the cup he presented to "
        "the head of his family at Gwaenynog he set the words ‘Mentem non munus — Omnia a Deo’: the mind, not the gift; all things from "
        "God.[[cite:f19b-smiles-myddelton]]",
        "## A Letter from Gwydir",
        "While he was at the mines Hugh lived at Lodge, now Lodge Park, a house on a wooded hill above the Dyfi estuary and the great bog "
        "of Cors Fochno. It belonged to Sir John Pryse of Gogerddan, whose son Richard married Hugh’s daughter Hester.[[cite:f19b-smiles-myddelton]]",
        "There, in September 1625, a letter reached him from his cousin Sir John Wynn of Gwydir. Hailing him as ‘one of the great honours "
        "of the nation’, Sir John asked him to win back the great sandy marshes of Traeth Mawr and Traeth Bach, where Caernarfonshire meets "
        "Meirionnydd, urging him to ‘doe now somewhat in thine own country’, and he offered to venture two hundred pounds in the work "
        "himself.[[cite:f19b-smiles-myddelton]]",
        "Hugh answered the next day with great modesty: ‘Few are the things done by me; for which I give God the glory.’ His first public "
        "work, he wrote, had been among his own kindred, less than a mile from the place where he was born, searching for coal for the town "
        "of Denbigh. But the great work in hand left him hardly an hour to spare in a day, and his wife was with him, so that he could not "
        "leave her in a strange place. He declined.[[cite:f19b-smiles-myddelton,f19b-dwb-myddelton-family]]",
        "Two centuries passed before the work was done. William Alexander Madocks built his embankment across the estuary at Traeth Mawr, "
        "and on the land won from the sea grew Tremadog and Porthmadog. The dream that Sir John Wynn had laid before the Cymro who gave "
        "London its water came true at last.[[cite:f19b-smiles-myddelton]]",
    ],
    cy=[
        "## Gŵyl Fihangel 1613",
        "Roedd agor yr Afon Newydd yn un o ddyddiau mawr Llundain. Roedd y Gorfforaeth wedi dewis Thomas, brawd Hugh, yn Arglwydd Faer "
        "am y flwyddyn i ddod, ac ar Ŵyl Fihangel 1613 ymgasglodd y dinasyddion yn eu miloedd wrth y gronfa newydd yn Islington, gyda’r "
        "Arglwydd Faer, yr henaduriaid a’r Cyngor Cyffredin, i weld y dŵr yn cael ei ollwng i mewn.[[cite:f19b-smiles-myddelton]]",
        "Gorymdeithiodd tua thrigain o labrwyr mewn capiau Mynwy gwyrdd, yn cario’r rhawiau a’r ceibiau y buont yn cloddio â hwy, o "
        "amgylch y gronfa i sŵn drymiau ac utgyrn, a darllenwyd araith ar gân gan Thomas Middleton ar eu rhan. Enwai’r dynion a wnaeth yr "
        "afon, o’r goruchwyliwr, ‘an antient souldier and an artizan’, y clerc a’r mathemategydd, hyd at y briciwr, y tyllwr, y labrwyr a "
        "cheidwad Amwell Head, ‘yet these but parcels of six hundred more’. Yna agorwyd y llifddorau a rhuthrodd y dŵr i mewn, ynghanol "
        "bloeddio, tanio morterau a chanu clychau. Cyhoeddwyd print o’r dydd wedyn dan y teitl ‘Sir Hugh Myddelton’s Glory’.[[cite:f19b-smiles-myddelton]]",
        "## Lefel Syr Hugh",
        "Menter fawr Hugh yng Nghymru oedd arian gogledd Ceredigion. Corfforodd Elisabeth I Gwmni’r Mwynfeydd Brenhinol yn 1568. "
        "Yn 1617 cymerodd Myddelton brydles ar fwyngloddiau plwm ac arian y cwmni yng Ngheredigion, gan gynnwys Cwmsymlog a mwyngloddiau’r "
        "Darren, rhwng Aberystwyth a Phumlumon; roedd y mwynfeydd wedi bod mor llawn o ddŵr fel na ddaethai fawr ddim ohonynt.[[cite:f19b-dwb-myddelton-family,f19b-smiles-myddelton]]",
        "Gweithiodd Hugh a’i bartneriaid hwy gydag elw am tua un mlynedd ar bymtheg. Defnyddid injan yng Nghwmsymlog, a gelwir un o’r "
        "lefelau yno o hyd yn ‘Sir Hugh’s Level’. Dywedodd Thomas Bushell wedyn fod Syr Hugh wedi anfon can pwys o arian pur i’r Bathdy "
        "bob wythnos, a bod ei elw o leiaf ddwy fil o bunnoedd y mis. Ar y cwpan a gyflwynodd i ben ei deulu yng Ngwaenynog "
        "gosododd y geiriau ‘Mentem non munus — Omnia a Deo’: y meddwl, nid y rhodd; pob peth oddi wrth Dduw.[[cite:f19b-smiles-myddelton]]",
        "## Llythyr o Wydir",
        "Tra oedd wrth y mwynfeydd trigai Hugh yn Lodge, Lodge Park heddiw, tŷ ar fryn coediog uwchben aber y Ddyfi a chors fawr Cors "
        "Fochno. Eiddo Syr John Pryse o Gogerddan ydoedd, a phriododd ei fab Richard Hester, merch Hugh.[[cite:f19b-smiles-myddelton]]",
        "Yno, ym mis Medi 1625, cyrhaeddodd llythyr ato oddi wrth ei gefnder Syr John Wynn o Wydir. Gan ei gyfarch yn ‘one of the great "
        "honours of the nation’, gofynnodd Syr John iddo adennill corsydd tywodlyd mawr y Traeth Mawr a’r Traeth Bach, lle mae sir "
        "Gaernarfon yn cwrdd â Meirionnydd, gan ei annog i ‘doe now somewhat in thine own country’, a chynigiodd fentro dau gan punt ar y "
        "gwaith ei hun.[[cite:f19b-smiles-myddelton]]",
        "Atebodd Hugh drannoeth yn wylaidd iawn: ‘Few are the things done by me; for which I give God the glory.’ Ei waith cyhoeddus "
        "cyntaf, meddai, fu ymhlith ei dylwyth ei hun, lai na milltir o’r lle y’i ganed, yn chwilio am lo i dref Dinbych. Ond prin y gadawai "
        "’r gwaith mawr oedd ar droed awr iddo’r dydd, ac roedd ei wraig gydag ef, fel na allai ei gadael mewn lle dieithr. Gwrthododd.[[cite:f19b-smiles-myddelton,f19b-dwb-myddelton-family]]",
        "Aeth dwy ganrif heibio cyn gwneud y gwaith. Cododd William Alexander Madocks ei forglawdd ar draws yr aber ar y Traeth Mawr, ac ar y "
        "tir a enillwyd o’r môr tyfodd Tremadog a Phorthmadog. Daeth y freuddwyd a osododd Syr John Wynn gerbron y Cymro a roes ddŵr i "
        "Lundain yn wir o’r diwedd.[[cite:f19b-smiles-myddelton]]",
    ],
)

# ================================================================ the-welsh-revolt
ADD["event:The Welsh revolt"] = dict(
    en=[
        "## A Hundred and Sixty Speeches",
        "The fight began in the House of Commons. The Education Bill was debated in committee for more than five months, from June to "
        "December 1902, and Lloyd George, its leading opponent, spoke 160 times. He could not see why, in a time of danger, the country "
        "should ‘put the chaplain on the bridge’ for the sake of teaching dogmas to children who could not understand them.[[cite:f19b-machin-lg]]",
        "His bulldog determination won a tribute from Arthur Balfour himself, who called him ‘an eminent parliamentarian’. The bill became "
        "law on 18 December 1902, and straight away the councils with Nonconformist majorities, most of them in Wales, began to refuse to "
        "support the denominational schools out of the rates.[[cite:f19b-machin-lg]]",
        "## Passive Resistance and the Revival",
        "The government’s answer to this ‘Welsh Revolt’ was the Default Bill of 1904, which allowed it to cut the grant to any council that "
        "would not pay what was due to the church schools. Yet many people went on refusing, one by one, to pay their rates, a protest "
        "known as passive resistance.[[cite:f19b-machin-lg]]",
        "Then came the revival of 1904 and 1905, led by Evan Roberts, which added 82,000 members to the chapels of Wales. As long as it "
        "lasted, Ian Machin writes, it strengthened the will to resist the new education law, and lent fresh force to the cause of "
        "disestablishment.[[cite:f19b-machin-lg]]",
        "## Merioneth in Default",
        "Merioneth was the county where the Default Act was first put to work. On 15 May 1905 its member, Osmond Williams, rose in the "
        "Commons to protest. The Merioneth education committee held that it owed nothing to the managers of church schools until they had "
        "first carried out the repairs it required, and at one school near Dolgellau it had called for a new building on a proper site. "
        "Even so, he said, the Board of Education had held back £2,400 from the county when only £400 was due. He pointed to Holywell in Flintshire, where the local authority had demanded a new school on an entirely new site and the Board had upheld it, leaving the church managers to find about £5,000, and he warned that there were scores of schools in Wales in the same position.[[cite:f19b-hans-merioneth-1905]]",
        "He spoke for a nation. ‘Wales did not seek disorder. She was a law-abiding nationality’, but if her liberties were pressed upon, "
        "who would blame her for defending them to the utmost of her power? To set the Act in force against Merioneth, he warned, ‘would "
        "produce an exhibition of national unity such as Wales had never shown before’. Sir Alfred Thomas, member for East Glamorgan, "
        "seconded him.[[cite:f19b-hans-merioneth-1905]]",
        "## The Road to 1906",
        "The quarrel over the schools did more than unite Wales. Machin shows that it helped to bring the Liberals back together after their "
        "divisions over the Boer War, and when the Unionist government resigned in December 1905, Lloyd George entered the Cabinet. His "
        "part in the fight over the 1902 Act and its aftermath, Machin judges, was ‘of pivotal significance’ in his career: he came out of "
        "the education dispute in a far more prominent position than he had gone into it, carried there by the councils of Wales that had "
        "refused to obey.[[cite:f19b-machin-lg]]",
    ],
    cy=[
        "## Cant a thrigain o areithiau",
        "Yn Nhŷ’r Cyffredin y dechreuodd yr ymladd. Dadleuwyd y Mesur Addysg mewn pwyllgor am fwy na phum mis, o fis Mehefin hyd fis "
        "Rhagfyr 1902, a siaradodd Lloyd George, ei brif wrthwynebydd, 160 o weithiau. Ni allai weld pam, mewn cyfnod o berygl, y dylai’r "
        "wlad ‘put the chaplain on the bridge’ er mwyn dysgu dogmâu i blant na allent eu deall.[[cite:f19b-machin-lg]]",
        "Enillodd ei benderfyniad di-ildio deyrnged gan Arthur Balfour ei hun, a’i galwodd yn ‘an eminent parliamentarian’. Daeth y mesur "
        "yn gyfraith ar 18 Rhagfyr 1902, ac yn syth dechreuodd y cynghorau â mwyafrif Anghydffurfiol, y rhan fwyaf ohonynt yng Nghymru, "
        "wrthod cynnal yr ysgolion enwadol o’r trethi.[[cite:f19b-machin-lg]]",
        "## Gwrthwynebiad goddefol a’r diwygiad",
        "Ateb y llywodraeth i’r ‘Gwrthryfel Cymreig’ hwn oedd Mesur Diffyg 1904, a ganiatâi iddi dorri grant unrhyw gyngor na thalai’r "
        "hyn oedd yn ddyledus i ysgolion yr eglwys. Ond daliodd llawer i wrthod, fesul un, dalu eu trethi, protest a elwid yn wrthwynebiad "
        "goddefol.[[cite:f19b-machin-lg]]",
        "Yna daeth diwygiad 1904 a 1905, dan arweiniad Evan Roberts, a ychwanegodd 82,000 o aelodau at gapeli Cymru. Tra parhaodd, medd "
        "Ian Machin, cryfhaodd yr ewyllys i wrthsefyll y gyfraith addysg newydd, a rhoi nerth newydd i achos datgysylltu.[[cite:f19b-machin-lg]]",
        "## Meirionnydd mewn diffyg",
        "Meirionnydd oedd y sir lle y rhoddwyd y Ddeddf Diffyg ar waith gyntaf. Ar 15 Mai 1905 cododd ei haelod, Osmond Williams, yn Nhŷ’r "
        "Cyffredin i brotestio. Daliai pwyllgor addysg Meirionnydd nad oedd arno ddim i reolwyr ysgolion yr eglwys nes iddynt wneud yr "
        "atgyweiriadau a fynnai yn gyntaf, ac mewn un ysgol ger Dolgellau roedd wedi galw am adeilad newydd ar safle addas. Er hynny, "
        "meddai, roedd y Bwrdd Addysg wedi atal £2,400 rhag y sir pan nad oedd ond £400 yn ddyledus. Cyfeiriodd at Dreffynnon yn sir y Fflint, lle mynnodd yr awdurdod lleol ysgol newydd ar safle cwbl newydd a’r Bwrdd yn cadarnhau hynny, gan adael i reolwyr yr eglwys ddod o hyd i tua £5,000, a rhybuddiodd fod ugeiniau o ysgolion yng Nghymru yn yr un sefyllfa.[[cite:f19b-hans-merioneth-1905]]",
        "Siaradai dros genedl. ‘Wales did not seek disorder. She was a law-abiding nationality’, ond pe pwysid ar ei rhyddid, pwy a’i beiai "
        "am ei amddiffyn hyd eithaf ei gallu? Byddai gosod y Ddeddf ar waith yn erbyn Meirionnydd, rhybuddiodd, ‘produce an exhibition of "
        "national unity such as Wales had never shown before’. Eiliodd Syr Alfred Thomas, aelod Dwyrain Morgannwg, ef.[[cite:f19b-hans-merioneth-1905]]",
        "## Y ffordd i 1906",
        "Gwnaeth y ffrae am yr ysgolion fwy nag uno Cymru. Dengys Machin iddi helpu i ddwyn y Rhyddfrydwyr ynghyd eto wedi eu rhaniadau "
        "dros Ryfel y Boer, a phan ymddiswyddodd y llywodraeth Unoliaethol ym mis Rhagfyr 1905, aeth Lloyd George i’r Cabinet. Roedd ei ran "
        "yn y frwydr dros Ddeddf 1902 a’r hyn a’i dilynodd, barna Machin, ‘of pivotal significance’ yn ei yrfa: daeth allan o’r helynt "
        "addysg mewn safle llawer amlycach nag yr aeth i mewn iddo, wedi ei gario yno gan gynghorau Cymru a wrthododd ufuddhau.[[cite:f19b-machin-lg]]",
    ],
)

# ================================================================ gelligaer
ADD["town:town-gelligaer"] = dict(
    en=[
        "## The Battle in the Hills",
        "Samuel Lewis’s Topographical Dictionary of 1849 adds a story of war to the hill of the forts. Soon after the Normans came, it "
        "says, the settlers to whom Robert Fitzhamon had given the lands he took from the Welsh tried to push further, and about the close "
        "of the eleventh century they invaded Gower, expecting an easy conquest. The Welsh rose in great force and defeated "
        "them.[[cite:f19b-lewis-gelligaer]]",
        "The Normans sent to England for help and came back with Roger de Montgomery, Earl of Shrewsbury. This time the Welsh feigned a "
        "retreat and drew them into the mountains, where the broken ground gave the Welsh every advantage, and then turned on them at "
        "Gelligaer and routed them, so that the few who escaped had to shelter in their castles.[[cite:f19b-lewis-gelligaer]]",
        "## A Parish of Hill and Common",
        "The parish Lewis describes was a big one: nearly fourteen miles long and almost four broad, some 30,000 acres, with the Rhymni on "
        "its eastern side parting it from Brecknockshire and Monmouthshire, and the Bargoed Taf and the Clydach dividing it from Merthyr "
        "Tudful on the west. Its hills rose steeply, skirted with fine woods, and it had 3,215 people.[[cite:f19b-lewis-gelligaer]]",
        "Little of it was ploughed. The farmers lived more by their sheep and cattle than by tillage, grazing their flocks on thousands of "
        "acres of common land shared by the parishioners, and they cut peat on the hills for their fires.[[cite:f19b-lewis-gelligaer]]",
        "## Iron, Coal and Tramroads",
        "Under the hills lay iron ore, coal and slate. In the hamlet of Brithdir stood the Bute Ironworks, named after the estate of the "
        "Marquess of Bute, whose buildings were thought superior to any of their kind in Europe: the furnaces and engine houses were faced "
        "with finely dressed stone, the works had cost some £80,000, and some 300 men worked there, with 400 to 500 more in the mines of "
        "iron and coal behind them.[[cite:f19b-lewis-gelligaer]]",
        "Two tramroads carried the produce away, one down the Rhymni valley to the sea at Newport, the other nearly three miles from the "
        "collieries on the west of the parish to the Glamorganshire Canal and the Taff Vale Railway. Many of the colliers, Lewis notes, "
        "lived over the boundary in the parish of Llanfabon.[[cite:f19b-lewis-gelligaer]]",
        "## Edward Lewis’s School",
        "Not all the wealth under Gelligaer went away by tramroad. In 1715 Edward Lewis of Gilfach Fargoed, in the parish, left a bequest "
        "to found a school for twenty boys, who were to be taught, clothed and then apprenticed, and to help the poor. Coal was later found "
        "in abundance under the lands he gave, so that the gift grew in value, and by 1849 the school had an income of about £140 a "
        "year.[[cite:f19b-lewis-gelligaer]]",
        "The parish church, dedicated to St Cadog, had a square tower and a font of the eleventh century, and there were chapels for the "
        "Particular Baptists and other Nonconformists. So the hill where the Romans built their fort, where Cadwallon ab Ifor kept his hall "
        "and where, Lewis says, the Welsh turned on the Normans, became in the age of iron a parish of furnaces, farms and "
        "schools.[[cite:f19b-lewis-gelligaer]]",
    ],
    cy=[
        "## Y frwydr yn y bryniau",
        "Ychwanega Topographical Dictionary Samuel Lewis yn 1849 hanes rhyfel at fryn y caerau. Yn fuan wedi dyfodiad y Normaniaid, "
        "meddai, ceisiodd y gwladychwyr y rhoesai Robert Fitzhamon iddynt y tiroedd a gipiodd gan y Cymry wthio ymhellach, a thua diwedd "
        "yr unfed ganrif ar ddeg goresgynasant Ŵyr, gan ddisgwyl concwest hawdd. Cododd y Cymry yn llu mawr a’u trechu.[[cite:f19b-lewis-gelligaer]]",
        "Anfonodd y Normaniaid i Loegr am help a dod yn ôl gyda Roger de Montgomery, Iarll Amwythig. Y tro hwn cymerodd y Cymry arnynt encilio "
        "a’u denu i’r mynyddoedd, lle rhoddai’r tir garw bob mantais i’r Cymry, ac yna troi arnynt yng Ngelli-gaer a’u gyrru ar ffo, fel y "
        "bu rhaid i’r ychydig a ddihangodd lochesu yn eu cestyll.[[cite:f19b-lewis-gelligaer]]",
        "## Plwyf o fryniau a thir comin",
        "Plwyf mawr yw’r un a ddisgrifia Lewis: bron yn bedair milltir ar ddeg o hyd a bron yn bedair o led, tua 30,000 erw, gyda’r Rhymni "
        "ar ei ochr ddwyreiniol yn ei wahanu oddi wrth sir Frycheiniog a sir Fynwy, a’r Bargod Taf a’r Clydach yn ei wahanu oddi wrth "
        "Ferthyr Tudful i’r gorllewin. Codai ei fryniau’n serth, gyda choedwigoedd braf o’u hamgylch, ac roedd ynddo 3,215 o bobl.[[cite:f19b-lewis-gelligaer]]",
        "Ychydig ohono a arddwyd. Byw ar eu defaid a’u gwartheg yn fwy nag ar drin tir a wnâi’r ffermwyr, gan bori eu praidd ar filoedd o "
        "erwau o dir comin a rennid gan y plwyfolion, a thorrent fawn ar y bryniau i’w tanau.[[cite:f19b-lewis-gelligaer]]",
        "## Haearn, glo a thramffyrdd",
        "Dan y bryniau gorweddai mwyn haearn, glo a llechi. Ym mhentref Brithdir safai Gwaith Haearn Bute, a enwyd ar ôl ystad Ardalydd "
        "Bute, y tybid bod ei adeiladau yn rhagori ar bob un o’u bath yn Ewrop: wynebid y ffwrneisi a’r tai injan â cherrig wedi eu naddu’n "
        "gain, costiodd y gwaith tua £80,000, a gweithiai tua 300 o ddynion yno, gyda 400 i 500 yn rhagor ym mhyllau haearn a glo y tu ôl "
        "iddo.[[cite:f19b-lewis-gelligaer]]",
        "Cariai dwy dramffordd y cynnyrch ymaith, un i lawr cwm Rhymni i’r môr yng Nghasnewydd, a’r llall bron dair milltir o’r glofeydd "
        "yng ngorllewin y plwyf at Gamlas Morgannwg a Rheilffordd Cwm Taf. Trigai llawer o’r glowyr, noda Lewis, dros y ffin ym mhlwyf "
        "Llanfabon.[[cite:f19b-lewis-gelligaer]]",
        "## Ysgol Edward Lewis",
        "Nid aeth holl gyfoeth Gelli-gaer ymaith ar y dramffordd. Yn 1715 gadawodd Edward Lewis o Gilfach Fargoed, yn y plwyf, gymynrodd i "
        "sefydlu ysgol i ugain o fechgyn, i’w dysgu, eu dilladu a’u prentisio wedyn, ac i helpu’r tlodion. Cafwyd glo yn helaeth wedyn dan "
        "y tiroedd a roddodd, fel y tyfodd gwerth y rhodd, ac erbyn 1849 roedd gan yr ysgol incwm o tua £140 y flwyddyn.[[cite:f19b-lewis-gelligaer]]",
        "Roedd gan eglwys y plwyf, a gysegrwyd i Gatwg, dŵr sgwâr a bedyddfaen o’r unfed ganrif ar ddeg, ac roedd capeli i’r Bedyddwyr "
        "Neilltuol ac Anghydffurfwyr eraill. Felly aeth y bryn lle y cododd y Rhufeiniaid eu caer, lle cadwai Cadwallon ab Ifor ei neuadd, a "
        "lle, medd Lewis, y troes y Cymry ar y Normaniaid, yn oes yr haearn yn blwyf o ffwrneisi, ffermydd ac ysgolion.[[cite:f19b-lewis-gelligaer]]",
    ],
)

# ================================================================ marchell
ADD["person:marchell"] = dict(
    en=[
        "## The White Church of Denbigh",
        "In time Marchell’s cell became the mother church of a new town. When Henry de Lacy, Earl of Lincoln, built the castle and walled "
        "town of Denbigh at the turn of the thirteenth and fourteenth centuries, the church on the site of the saint’s seventh-century cell "
        "became the parish church of Denbigh, almost a mile from the walls, just as the parish churches of Ruthin and Caernarfon stand "
        "apart from their towns.[[cite:f19b-cadw-whitchurch]]",
        "It is a classic double-naved church of the Vale of Clwyd, with two parallel chambers of equal size and no division between nave "
        "and chancel, and most of what stands today comes from a remodelling of about 1500, with a tall west tower. Both chambers have "
        "exceptionally fine hammerbeam roofs of ten bays, carved with human and animal figures, and the name Whitchurch comes from the white "
        "render that once covered the walls, traces of which remain on the tower. Between the two chambers runs an elegant arcade of five bays, its arches carved at every division with beasts and shield-bearing angels, and the slate-flagged floors are laid with many gravestones of the seventeenth and eighteenth centuries.[[cite:f19b-cadw-whitchurch]]",
        "Each age has left its mark. A porch was added in 1722, its plaque naming the wardens Robert Price and Robert Evans; the font is "
        "dated 1640 and the pulpit 1683; and the carved oak screen of 1908, by C. Hodgson Fowler, keeps pieces of an early Tudor rood "
        "screen. On one window the arms of the Salusburys of Lleweni are carved in stone.[[cite:f19b-cadw-whitchurch]]",
        "## Those Who Rest at Llanfarchell",
        "By 1849 the parish services had moved inside the town walls, to the chapel of St Hilary, but funerals were still held at "
        "Whitchurch, for the town chapel had no burial ground. And so the old church of Marchell holds the memorials of many of Denbigh’s "
        "great.[[cite:f19b-lewis-denbigh]]",
        "In its porch are brasses of Richard Myddelton of Gwaenynog, governor of Denbigh Castle under Edward VI, Mary and Elizabeth, kneeling "
        "with his wife Jane, who died in 1565; he was the father of Sir Hugh Myddelton, who gave London its New River. Inside is the "
        "monument of Humphrey Llwyd of Denbigh, born in 1527, skilled in physic and music and a profound antiquary, who sat in parliament "
        "for his native town and was buried here in 1568; he is shown kneeling at an altar.[[cite:f19b-lewis-denbigh,f19b-dwb-myddelton-family]]",
        "There is a large altar tomb of Sir John Salusbury, who died in 1578, and his lady. In the churchyard lies Thomas Edwards, Twm o’r "
        "Nant, the poet, who died on 3 April 1810 at the age of seventy-one, and the Gwyneddigion Society of London raised a memorial to "
        "him on the church’s west wall.[[cite:f19b-lewis-denbigh]]",
        "## Marcella at Marchwiel",
        "The name Marcella, the form in the fifteenth-century glass at Llandyrnog, is found again near Wrexham, at Marchwiel, where the "
        "church is dedicated to SS Marcella and Deiniol. A church is recorded there from 1254, and the present building, raised by public "
        "subscription in 1774, has a tower of 1789 by James Wyatt. From the cell between Denbigh and the Clwyd to the great double church "
        "that grew on it, Marchell’s place has stood at the heart of Denbigh’s parish for centuries.[[cite:f19b-cadw-marchwiel,f19b-cadw-whitchurch]]",
    ],
    cy=[
        "## Eglwys Wen Dinbych",
        "Ymhen amser aeth cell Marchell yn fam eglwys i dref newydd. Pan gododd Henry de Lacy, Iarll Lincoln, gastell a thref furiog "
        "Dinbych ar droad y drydedd ganrif ar ddeg a’r bedwaredd ganrif ar ddeg, aeth yr eglwys ar safle cell y santes o’r seithfed ganrif "
        "yn eglwys blwyf Dinbych, bron filltir o’r muriau, yn union fel y saif eglwysi plwyf Rhuthun a Chaernarfon ar wahân i’w "
        "trefi.[[cite:f19b-cadw-whitchurch]]",
        "Mae’n enghraifft glasurol o eglwys ddeugorff Dyffryn Clwyd, â dwy siambr gyfochrog o’r un maint a dim rhaniad rhwng corff a "
        "changell, a daw’r rhan fwyaf o’r hyn sy’n sefyll heddiw o ailwampio tua 1500, gyda thŵr gorllewinol uchel. Mae gan y ddwy siambr "
        "doeau trawstiau gordd eithriadol o gain o ddeg pâr, wedi eu cerfio â ffigurau dynion ac anifeiliaid, a daw’r enw Eglwys Wen o’r "
        "gwyngalch a orchuddiai’r muriau gynt, y mae olion ohono ar y tŵr o hyd. Rhwng y ddwy siambr rhed arcêd gain o bum bwa, wedi ei cherfio wrth bob rhaniad ag anifeiliaid ac angylion yn dal tarianau, ac mae’r lloriau llechi yn frith o feddfeini o’r ail ganrif ar bymtheg a’r ddeunawfed.[[cite:f19b-cadw-whitchurch]]",
        "Gadawodd pob oes ei hôl. Ychwanegwyd cyntedd yn 1722, a’i lechen yn enwi’r wardeiniaid Robert Price a Robert Evans; dyddiad y "
        "bedyddfaen yw 1640 a’r pulpud 1683; ac mae sgrin dderw gerfiedig 1908, gan C. Hodgson Fowler, yn cadw darnau o groglen o ddechrau "
        "oes y Tuduriaid. Ar un ffenestr mae arfau Salbriaid Lleweni wedi eu cerfio mewn carreg.[[cite:f19b-cadw-whitchurch]]",
        "## Y rhai sy’n gorffwys yn Llanfarchell",
        "Erbyn 1849 roedd gwasanaethau’r plwyf wedi symud i mewn i furiau’r dref, i gapel Hilari, ond cynhelid angladdau o hyd yn yr "
        "Eglwys Wen, gan nad oedd mynwent gan gapel y dref. Ac felly mae hen eglwys Marchell yn cadw cofebau llawer o fawrion "
        "Dinbych.[[cite:f19b-lewis-denbigh]]",
        "Yn ei chyntedd mae pres Richard Myddelton o Waenynog, llywodraethwr Castell Dinbych dan Edward VI, Mari ac Elisabeth, yn penlinio "
        "gyda’i wraig Jane, a fu farw yn 1565; ef oedd tad Syr Hugh Myddelton, a roes yr Afon Newydd i Lundain. Y tu mewn mae cofeb Humphrey "
        "Llwyd o Ddinbych, a aned yn 1527, meddyg a cherddor medrus a hynafiaethydd dwys, a fu’n aelod seneddol dros ei dref enedigol ac a "
        "gladdwyd yma yn 1568; fe’i dangosir yn penlinio wrth allor.[[cite:f19b-lewis-denbigh,f19b-dwb-myddelton-family]]",
        "Mae beddrod allor mawr i Syr John Salusbury, a fu farw yn 1578, a’i wraig. Yn y fynwent gorwedd Thomas Edwards, Twm o’r Nant, y "
        "bardd, a fu farw ar 3 Ebrill 1810 yn un ar ddeg a thrigain oed, a chododd Cymdeithas y Gwyneddigion yn Llundain gofeb iddo ar fur "
        "gorllewinol yr eglwys.[[cite:f19b-lewis-denbigh]]",
        "## Marcella ym Marchwiail",
        "Ceir yr enw Marcella, y ffurf yng ngwydr y bymthegfed ganrif yn Llandyrnog, eto ger Wrecsam, ym Marchwiail, lle mae’r eglwys wedi "
        "ei chysegru i Farcella a Deiniol. Cofnodir eglwys yno o 1254, ac mae gan yr adeilad presennol, a godwyd drwy danysgrifiad "
        "cyhoeddus yn 1774, dŵr o 1789 gan James Wyatt. O’r gell rhwng Dinbych a Chlwyd i’r eglwys ddwbl fawr a dyfodd arni, bu lle Marchell "
        "wrth galon plwyf Dinbych ers canrifoedd.[[cite:f19b-cadw-marchwiel,f19b-cadw-whitchurch]]",
    ],
)

# ================================================================ yrysgwrn
ADD["place:yrysgwrn"] = dict(
    en=[
        "## The House of 1830",
        "The house the family kept for Wales is itself a piece of history. Cadw dates Yr Ysgwrn to 1830: a farmhouse of two storeys and "
        "three windows, built of coursed, squared rubble, with a stable and cart shed joined to it in one long range. The tithe survey of "
        "1849 records it as a farm of over 168 acres, owned by Anne Jones and farmed by Griffith Williams. Small sash windows of sixteen panes sit under the eaves, a half-glazed door stands between the larger windows below, and stone gateposts flank the flagged path to the door through a forecourt wall that was once whitewashed.[[cite:f19b-cadw-ysgwrn]]",
        "Inside, the kitchen keeps its broad fireplace with a cast-iron range and a good iron crane, the pantry is partitioned off with "
        "upright slabs of slate, and the floors are of stone flags. In the parlour stand five of Hedd Wyn’s bardic chairs. Cadw lists the "
        "house at Grade II* for its strong links with the poet and for keeping the very features that show them.[[cite:f19b-cadw-ysgwrn]]",
        "## The Shepherd’s Schooling",
        "Hedd Wyn’s schooling went no further than the elementary school and the Sunday school, but, the Dictionary of Welsh Biography "
        "says, his self-education went on unceasingly. Poetry ran in the family: his father was something of a home-spun poet, as his "
        "mother’s father had been, and the boy was given every encouragement at home.[[cite:f19b-dwb-heddwyn]]",
        "It was by competing that he perfected his craft. After his first chair at Bala in 1907 came others, and in 1916 his awdl on Ystrad "
        "Fflur, Strata Florida, was placed second at the National Eisteddfod at Aberystwyth. The next year he would reach the "
        "summit.[[cite:f19b-dwb-heddwyn]]",
        "## From Cwm Prysor to Flanders",
        "Early in 1917 Hedd Wyn enlisted in the 15th Battalion of the Royal Welch Fusiliers. He had already begun Yr Arwr, and half of it "
        "was written at Trawsfynydd; he finished it in camp at Litherland and posted it from France.[[cite:f19b-dwb-heddwyn]]",
        "On 31 July 1917, the first day of the Third Battle of Ypres, the Guards Division took the ground where Artillery Wood Cemetery "
        "now lies, near Boezinge. Hedd Wyn was killed by shellfire that day, and after the war he was laid to rest in that cemetery, in "
        "Plot II, Row F, Grave 11. Not far from him lies the Irish poet Francis Ledwidge, killed on the same day. The cemetery was begun in 1917, when 141 men were buried in what is now Plot I; after the armistice more than 1,100 more were brought in from the battlefields around, and its low red-brick wall was designed by Sir Reginald Blomfield and Major George Goldsmith.[[cite:f19b-cwgc-artillerywood]]",
        "## Cerddi’r Bugail",
        "At home his friends gathered his poems. A volume, Cerddi’r Bugail, the Shepherd’s Poems, came out in 1918, and with its profits, "
        "and the subscriptions of many others, the statue by L. S. Merrifield was raised to him in Trawsfynydd. A second edition followed "
        "in 1931.[[cite:f19b-dwb-heddwyn]]",
        "So the farm, the chairs and the poems have come down together. The book that paid for the shepherd’s statue in the village and "
        "the house that keeps his chairs in the parlour tell the same story, for Hedd Wyn’s chief delight, his biographer wrote, was in "
        "poetry.[[cite:f19b-dwb-heddwyn,f19b-cadw-ysgwrn]]",
    ],
    cy=[
        "## Tŷ 1830",
        "Mae’r tŷ a gadwodd y teulu i Gymru yn ddarn o hanes ynddo’i hun. Dyddia Cadw’r Ysgwrn i 1830: ffermdy deulawr â thair ffenestr, "
        "wedi ei godi o rwbel sgwâr mewn rhesi, gyda stabl a chartws ynghlwm wrtho mewn un rhes hir. Cofnoda arolwg degwm 1849 ef yn fferm "
        "o dros 168 erw, yn eiddo i Anne Jones a’i ffermio gan Griffith Williams. Mae ffenestri codi bach o un cwarel ar bymtheg dan y bondo, drws hanner gwydr rhwng y ffenestri mwy islaw, a philerau giât o gerrig o boptu’r llwybr llechfaen at y drws drwy wal y buarth a fu unwaith wedi ei gwyngalchu.[[cite:f19b-cadw-ysgwrn]]",
        "Y tu mewn, ceir yn y gegin ei lle tân llydan gyda grât haearn bwrw a chraen haearn da, mae’r pantri wedi ei wahanu â slabiau "
        "llechi unionsyth, a llechfeini yw’r lloriau. Yn y parlwr saif pump o gadeiriau barddol Hedd Wyn. Rhestra Cadw’r tŷ yn Radd II* am "
        "ei gysylltiad cryf â’r bardd ac am gadw’r union nodweddion sy’n dangos hynny.[[cite:f19b-cadw-ysgwrn]]",
        "## Addysg y bugail",
        "Nid aeth addysg Hedd Wyn ymhellach na’r ysgol elfennol a’r ysgol Sul, ond, medd y Bywgraffiadur, âi ei hunanaddysg rhagddi’n "
        "ddi-baid. Roedd barddoniaeth yn y teulu: roedd ei dad yn dipyn o fardd gwlad, fel y bu tad ei fam, a chafodd y bachgen bob "
        "anogaeth gartref.[[cite:f19b-dwb-heddwyn]]",
        "Drwy gystadlu y perffeithiodd ei grefft. Wedi ei gadair gyntaf yn y Bala yn 1907 daeth eraill, ac yn 1916 daeth ei awdl ar Ystrad "
        "Fflur yn ail yn yr Eisteddfod Genedlaethol yn Aberystwyth. Y flwyddyn wedyn cyrhaeddai’r brig.[[cite:f19b-dwb-heddwyn]]",
        "## O Gwm Prysor i Fflandrys",
        "Yn gynnar yn 1917 ymunodd Hedd Wyn â 15fed Bataliwn y Ffiwsilwyr Cymreig. Roedd eisoes wedi dechrau Yr Arwr, ac ysgrifennwyd "
        "hanner yr awdl yn Nhrawsfynydd; fe’i gorffennodd yn y gwersyll yn Litherland a’i phostio o Ffrainc.[[cite:f19b-dwb-heddwyn]]",
        "Ar 31 Gorffennaf 1917, diwrnod cyntaf trydedd frwydr Ypres, cipiodd Adran y Gwarchodlu y tir lle mae Mynwent Artillery Wood heddiw, "
        "ger Boezinge. Lladdwyd Hedd Wyn gan sieliau’r diwrnod hwnnw, ac wedi’r rhyfel fe’i rhoddwyd i orffwys yn y fynwent honno, yn Llain "
        "II, Rhes F, Bedd 11. Heb fod ymhell oddi wrtho gorwedd y bardd Gwyddelig Francis Ledwidge, a laddwyd yr un diwrnod. Dechreuwyd y fynwent yn 1917, pan gladdwyd 141 o ddynion yn yr hyn sydd heddiw’n Llain I; wedi’r cadoediad dygwyd dros 1,100 yn rhagor yno o’r meysydd brwydr o amgylch, a chynlluniwyd ei mur isel o frics coch gan Syr Reginald Blomfield a’r Uwchgapten George Goldsmith.[[cite:f19b-cwgc-artillerywood]]",
        "## Cerddi’r Bugail",
        "Gartref casglodd ei gyfeillion ei gerddi. Cyhoeddwyd cyfrol, Cerddi’r Bugail, yn 1918, a chyda’i helw, a thanysgrifiadau llawer "
        "eraill, codwyd cerflun L. S. Merrifield iddo yn Nhrawsfynydd. Dilynodd ail argraffiad yn 1931.[[cite:f19b-dwb-heddwyn]]",
        "Felly daeth y fferm, y cadeiriau a’r cerddi i lawr gyda’i gilydd. Mae’r llyfr a dalodd am gerflun y bugail yn y pentref a’r tŷ sy’n "
        "cadw ei gadeiriau yn y parlwr yn adrodd yr un hanes, oherwydd mewn barddoniaeth, medd ei gofiannydd, yr oedd prif hyfrydwch Hedd "
        "Wyn.[[cite:f19b-dwb-heddwyn,f19b-cadw-ysgwrn]]",
    ],
)

# ================================================================ pwllheli
ADD["town:town-pwllheli"] = dict(
    en=[
        "## The Borough Reformed",
        "The old government by a mayor for life came to an end with the Municipal Act of the reign of William IV. From then on the borough "
        "was ruled by a mayor, four aldermen and twelve councillors; the council chose the mayor each year on 9 November, and every alderman "
        "and councillor had to hold property worth £500. The burgesses were the householders and shopkeepers who had paid the poor rate for "
        "three years.[[cite:f19b-lewis-pwllheli]]",
        "Pwllheli also had a voice in Parliament. Since the reign of Henry VIII it had been one of the contributory boroughs which, with "
        "Caernarfon, returned a member, and after the Reform Act about eighty houses in the town were of the ten-pound value that gave "
        "their occupiers the vote. A court for small debts sat every other Saturday, the county magistrates held petty sessions in the town, "
        "and the county debt court of Pwllheli was set up in 1847. The borough and county prison, with two cells, cost about £240, of which the shire gave £200 and the corporation £40. Besides the Wednesday market, well stocked with fish, poultry, eggs and butchers’ meat, six fairs were held each year, on 5 March, 13 May, 28 June, 19 August, 24 September and 11 November.[[cite:f19b-lewis-pwllheli]]",
        "## The Great Marsh",
        "The embankments that won 3,000 acres from the sea came at a cost to the townspeople. Before the inclosure the corporation owned a "
        "valuable tract of waste called the Great Marsh, where the people of the town grazed their sheep, cows and horses, much to the good "
        "of the poorer families; old leases in the town books showed that it was the borough’s own.[[cite:f19b-lewis-pwllheli]]",
        "Under the inclosure act, Lewis records, the commissioners took the marsh and sold it, and the borough received in its place only a "
        "trifling allotment: the Gimlet rock, Carreg yr Imbill, at the harbour mouth. The embankments, he adds, had also done some harm to "
        "the harbour, which was nearly choked up.[[cite:f19b-lewis-pwllheli]]",
        "## Old Denio",
        "Pwllheli has never been a parish of its own: it lies in the parish of Denio, which in 1849 had 2,367 people. The old church, "
        "dedicated to St Beuno, stands about half a mile north of the town, built in the shape of the letter L, and when a new church was "
        "built in the town the dead were still buried at the old.[[cite:f19b-lewis-denio]]",
        "Its benefactors were remembered on a table in the church, dated 1767. Grace Stoddart gave land whose rent, with that of six small "
        "cottages, was shared among ten poor widows each year; Lowry Bodvile left a garden and a piece of land for the poor; Mary Lewis in "
        "1811 left £20, the interest to be given at Christmas to eight widows; and Griffith Humphrey gave £20 for the encouragement of "
        "psalm-singing.[[cite:f19b-lewis-denio]]",
        "By then the town had chapels for the Independents, the Calvinistic and Wesleyan Methodists and the Baptists. And when the poor-law "
        "union was formed on 3 June 1837, Pwllheli became its head for thirty-two parishes, from Aberdaron to Tudweiliog, with 21,609 "
        "people: still, as it had been since the Black Prince’s charter, the town to which all Llŷn came.[[cite:f19b-lewis-pwllheli]]",
    ],
    cy=[
        "## Diwygio’r fwrdeistref",
        "Daeth yr hen lywodraeth dan faer am oes i ben gyda Deddf Fwrdeistrefol teyrnasiad Wiliam IV. O hynny ymlaen rheolid y "
        "fwrdeistref gan faer, pedwar henadur a deuddeg cynghorydd; dewisai’r cyngor y maer bob blwyddyn ar 9 Tachwedd, a rhaid oedd i bob "
        "henadur a chynghorydd ddal eiddo gwerth £500. Y bwrdeisiaid oedd y deiliaid tai a’r siopwyr a dalasai dreth y tlodion am dair "
        "blynedd.[[cite:f19b-lewis-pwllheli]]",
        "Roedd gan Bwllheli lais yn y Senedd hefyd. Er teyrnasiad Harri VIII bu’n un o’r bwrdeistrefi cyfrannol a anfonai aelod, gyda "
        "Chaernarfon, ac wedi’r Ddeddf Ddiwygio roedd tua phedwar ugain o dai yn y dref o’r gwerth deg punt a roddai bleidlais i’w "
        "deiliaid. Eisteddai llys mân ddyledion bob yn ail ddydd Sadwrn, cynhaliai ynadon y sir y llys bach yn y dref, a sefydlwyd llys "
        "dyledion sirol Pwllheli yn 1847. Costiodd carchar y fwrdeistref a’r sir, â dwy gell, tua £240, a’r sir yn rhoi £200 a’r gorfforaeth £40. Heblaw’r farchnad ddydd Mercher, a’i digonedd o bysgod, dofednod, wyau a chig, cynhelid chwe ffair bob blwyddyn, ar 5 Mawrth, 13 Mai, 28 Mehefin, 19 Awst, 24 Medi ac 11 Tachwedd.[[cite:f19b-lewis-pwllheli]]",
        "## Y Gors Fawr",
        "Bu cost i bobl y dref am y morgloddiau a enillodd 3,000 erw o’r môr. Cyn cau’r tiroedd roedd gan y gorfforaeth ddarn gwerthfawr o "
        "dir diffaith o’r enw y Gors Fawr, lle porai pobl y dref eu defaid, eu gwartheg a’u ceffylau, er lles mawr i’r teuluoedd tlotaf; "
        "dangosai hen brydlesi yn llyfrau’r dref mai eiddo’r fwrdeistref ydoedd.[[cite:f19b-lewis-pwllheli]]",
        "Dan y ddeddf cau tiroedd, cofnoda Lewis, cymerodd y comisiynwyr y gors a’i gwerthu, a’r cyfan a gafodd y fwrdeistref yn ei lle "
        "oedd rhandir bitw: craig y Gimbill, Carreg yr Imbill, yng ngheg yr harbwr. Ychwanega fod y morgloddiau hefyd wedi niweidio’r "
        "harbwr, a oedd bron wedi tagu.[[cite:f19b-lewis-pwllheli]]",
        "## Hen Ddenio",
        "Ni fu Pwllheli erioed yn blwyf ar ei ben ei hun: mae ym mhlwyf Denio, lle roedd 2,367 o bobl yn 1849. Saif yr hen eglwys, a "
        "gysegrwyd i Feuno, tua hanner milltir i’r gogledd o’r dref, wedi ei chodi ar ffurf y llythyren L, a phan godwyd eglwys newydd yn "
        "y dref, yn yr hen un y cleddid y meirw o hyd.[[cite:f19b-lewis-denio]]",
        "Cofid ei chymwynaswyr ar fwrdd yn yr eglwys, dyddiedig 1767. Rhoes Grace Stoddart dir y rhennid ei rent, gyda rhent chwe bwthyn "
        "bach, rhwng deg o weddwon tlawd bob blwyddyn; gadawodd Lowry Bodvile ardd a darn o dir i’r tlodion; gadawodd Mary Lewis yn 1811 "
        "£20, y llog i’w roi adeg y Nadolig i wyth o weddwon; a rhoes Griffith Humphrey £20 i hybu canu salmau.[[cite:f19b-lewis-denio]]",
        "Erbyn hynny roedd gan y dref gapeli i’r Annibynwyr, y Methodistiaid Calfinaidd a Wesleaidd a’r Bedyddwyr. A phan ffurfiwyd undeb "
        "deddf y tlodion ar 3 Mehefin 1837, daeth Pwllheli yn ben arno dros ddau blwyf ar bymtheg ar hugain, o Aberdaron i Dudweiliog, gyda "
        "21,609 o bobl: o hyd, fel y bu er siarter y Tywysog Du, y dref y deuai Llŷn i gyd iddi.[[cite:f19b-lewis-pwllheli]]",
    ],
)

# ================================================================ erddig
ADD["place:erddig"] = dict(
    en=[
        "## The Antiquary of Erddig",
        "Of all the Yorkes, it was Philip Yorke I who bound Erddig to the history of Wales. Born at Erddig on 29 July 1743, the godson of "
        "the Lord Chancellor Hardwicke, he was schooled at Eton, at Benet College, Cambridge, and at Lincoln’s Inn, and came home with a "
        "love of the classics, above all Virgil, and a bent for antiquities that won him election to the Society of Antiquaries in "
        "1768.[[cite:f19b-dwb-yorke-philip]]",
        "He proved an enlightened landlord, spending his income on the hall and grounds, on buying neighbouring land, on mining and on "
        "scientific farming. In 1782 he married Diana, daughter of Piers Wynn of Dyffryn Aled, and her descent from Marchudd, lord of "
        "Uwchdulas, opened to him the past of the land of his birth: by 1795 he had come to ‘think the race of Cadwallon more glorious than "
        "the breed of Gimcrack’.[[cite:f19b-dwb-yorke-philip]]",
        "## The Royal Tribes of Wales",
        "In 1795 Richard Marsh of Wrexham printed for him his Tracts of Powys, dedicated to Thomas Pennant and written with the help of "
        "Gwallter Mechain and other scholars. It traced the descendants of Bleddyn ap Cynfyn, answered Polydore Vergil’s criticism of the "
        "ancient Britons, and printed letters of Goronwy Owen and Lewis Morris.[[cite:f19b-dwb-yorke-philip]]",
        "Four years later he expanded it into his classic, The Royal Tribes of Wales, printed by John Painter of Wrexham. He adorned the "
        "entrance hall of Erddig with the arms of the chief families of North Wales, and he planned a companion work on the Fifteen Common "
        "Tribes, but he died on 19 March 1804 before it could be written, and was buried at Marchwiel. He had a gift for company too, and "
        "acted with some success in the theatre at Wynnstay.[[cite:f19b-dwb-yorke-philip]]",
        "## The Yorkes at Marchwiel",
        "Marchwiel church is full of the family. The church of SS Marcella and Deiniol was rebuilt by public subscription in 1774, and its "
        "elegant tower, balustraded and crowned with urns and cockerel weather vanes, was designed in 1789 by James Wyatt for Philip Yorke of "
        "Erddig.[[cite:f19b-cadw-marchwiel]]",
        "A window signed by Francis Eginton and dated 1788 has twenty-one panels with the arms of the Edisbury, Yorke and Cust families. On "
        "the walls are the monuments of John Meller, who died in 1733, by Scheemakers, and of Philip Yorke himself, a grieving figure beside "
        "a broken column by Westmacott. Cadw lists the church at Grade II* for its links with the Yorkes and for monuments and glass by "
        "artists of national standing.[[cite:f19b-cadw-marchwiel]]",
        "## A Squire on a Penny-Farthing",
        "The last squire, Philip Scott Yorke, was born at Erddig on 23 March 1905, the son of Philip Yorke II. After Shrewsbury School and "
        "Corpus Christi College, Cambridge, where he rowed, he went on the stage: he joined the Northampton Repertory Theatre in 1930, and "
        "later formed the London and County Players, touring halls in an old bus he had bought.[[cite:f19b-dwb-yorke-scott]]",
        "In the Second World War he served with the Education Corps, mostly in Northern Ireland as a sergeant instructor. Back at Erddig he "
        "preached in local chapels, rode about on a penny-farthing bicycle and gave humorous lectures with an ancient magic lantern. The "
        "Yorkes never threw anything away: when the cupboards of the house were cleared, more than 15,000 documents went to the Clwyd Record "
        "Office. His ashes lie at Marchwiel, where Philip Yorke the antiquary had been buried before him.[[cite:f19b-dwb-yorke-scott,f19b-dwb-yorke-philip]]",
    ],
    cy=[
        "## Hynafiaethydd Erddig",
        "O’r holl Yorkes, Philip Yorke I a glymodd Erddig wrth hanes Cymru. Fe’i ganed yn Erddig ar 29 Gorffennaf 1743, yn fab bedydd i’r "
        "Arglwydd Ganghellor Hardwicke, a chafodd ei addysg yn Eton, yng Ngholeg Benet, Caergrawnt, ac yn Lincoln’s Inn, a dod adref â "
        "chariad at y clasuron, Fyrsil yn anad neb, a thuedd at hynafiaethau a’i gwnaeth yn aelod o Gymdeithas yr Hynafiaethwyr yn "
        "1768.[[cite:f19b-dwb-yorke-philip]]",
        "Bu’n landlord goleuedig, yn gwario’i incwm ar y plas a’r tiroedd, ar brynu tir cyfagos, ar fwyngloddio ac ar ffermio gwyddonol. "
        "Yn 1782 priododd Diana, merch Piers Wynn o Ddyffryn Aled, ac agorodd ei hach hi o Farchudd, arglwydd Uwchdulas, orffennol gwlad ei "
        "eni iddo: erbyn 1795 roedd wedi dod i ‘think the race of Cadwallon more glorious than the breed of Gimcrack’.[[cite:f19b-dwb-yorke-philip]]",
        "## The Royal Tribes of Wales",
        "Yn 1795 argraffodd Richard Marsh o Wrecsam ei Tracts of Powys iddo, a gyflwynwyd i Thomas Pennant ac a luniwyd gyda help "
        "Gwallter Mechain ac ysgolheigion eraill. Olrheiniai ddisgynyddion Bleddyn ap Cynfyn, atebai feirniadaeth Polydore Vergil ar yr hen "
        "Frythoniaid, a chyhoeddai lythyrau Goronwy Owen a Lewis Morris.[[cite:f19b-dwb-yorke-philip]]",
        "Bedair blynedd yn ddiweddarach ehangodd ef yn ei waith clasurol, The Royal Tribes of Wales, a argraffwyd gan John Painter o "
        "Wrecsam. Addurnodd neuadd fynediad Erddig ag arfau prif deuluoedd Gogledd Cymru, a chynlluniodd waith cydymaith ar y Pymtheg Llwyth "
        "Cyffredin, ond bu farw ar 19 Mawrth 1804 cyn ei ysgrifennu, a’i gladdu ym Marchwiail. Roedd ganddo ddawn cwmnïaeth hefyd, ac actiai "
        "gyda pheth llwyddiant yn y theatr yn Wynnstay.[[cite:f19b-dwb-yorke-philip]]",
        "## Y Yorkes ym Marchwiail",
        "Mae eglwys Marchwiail yn llawn o’r teulu. Ailgodwyd eglwys Marcella a Deiniol drwy danysgrifiad cyhoeddus yn 1774, a chynlluniwyd "
        "ei thŵr cain, â chanllaw ac wrnau a cheiliogod gwynt ar ei ben, yn 1789 gan James Wyatt i Philip Yorke o Erddig.[[cite:f19b-cadw-marchwiel]]",
        "Mae gan ffenestr a lofnodwyd gan Francis Eginton ac a ddyddiwyd 1788 un panel ar hugain ag arfau teuluoedd Edisbury, Yorke a Cust. "
        "Ar y muriau mae cofebau John Meller, a fu farw yn 1733, gan Scheemakers, a Philip Yorke ei hun, ffigur galarus wrth golofn doredig "
        "gan Westmacott. Rhestra Cadw’r eglwys yn Radd II* am ei chysylltiad â’r Yorkes ac am gofebau a gwydr gan artistiaid o fri "
        "cenedlaethol.[[cite:f19b-cadw-marchwiel]]",
        "## Sgweier ar feic ceiniog a ffyrling",
        "Ganed y sgweier olaf, Philip Scott Yorke, yn Erddig ar 23 Mawrth 1905, mab Philip Yorke II. Wedi Ysgol Amwythig a Choleg Corpus "
        "Christi, Caergrawnt, lle bu’n rhwyfo, aeth ar y llwyfan: ymunodd â Theatr Repertori Northampton yn 1930, ac yn ddiweddarach "
        "ffurfiodd y London and County Players, gan deithio neuaddau mewn hen fws a brynodd.[[cite:f19b-dwb-yorke-scott]]",
        "Yn yr Ail Ryfel Byd gwasanaethodd gyda’r Corfflu Addysg, yng Ngogledd Iwerddon gan mwyaf, yn rhingyll hyfforddi. Yn ôl yn Erddig "
        "pregethai yng nghapeli’r ardal, marchogai feic ceiniog a ffyrling a rhoddai ddarlithiau digrif â hen lusern hud. Ni thaflai’r "
        "Yorkes ddim i ffwrdd: pan gliriwyd cypyrddau’r tŷ, aeth mwy na 15,000 o ddogfennau i Archifdy Clwyd. Gorwedd ei lwch ym Marchwiail, "
        "lle claddwyd Philip Yorke yr hynafiaethydd o’i flaen.[[cite:f19b-dwb-yorke-scott,f19b-dwb-yorke-philip]]",
    ],
)

# ================================================================ morgan-john-rhys
ADD["person:morgan-john-rhys"] = dict(
    en=[
        "## A Guide for the Sunday Schools",
        "Morgan John Rhys did not only call for Sunday schools; he wrote the book for them. In 1793 he published at Carmarthen ‘A Guide and "
        "Encouragement to Establish Sunday Schools and Weekly, in the Welsh Language through Wales’, sold also at Machynlleth and by "
        "ministers of the Gospel and others who wished the cause well.[[cite:f19b-griffith-mjr]]",
        "Its forty-eight pages set out the order of the Sunday schools, how to run them and how teachers should teach good reading. Then "
        "came the alphabet and twenty-four pages of spelling lessons, parts of Dr Watts’s catechism, some of his hymns for children, a few "
        "prayers, and lessons on punctuation, arithmetic and the counting of time.[[cite:f19b-griffith-mjr]]",
        "## The Mountain City of Beulah",
        "Across the Atlantic he planned on a grand scale. Beulah lay on the Frankstown Road, the main highway over the Allegheny Mountains "
        "between central Pennsylvania and Pittsburgh, along which wagons carried iron and salt west and settlers travelled to Ohio. Rhys, "
        "encouraged by his friend Dr Benjamin Rush of Philadelphia, bought the land and called it Cambria in honour of his native "
        "Wales.[[cite:f19b-griffith-mjr]]",
        "The plan of the town was an exact copy of the first plan of Philadelphia, four miles square, with streets crossing at right "
        "angles, among them Milk Street, Lamb Street, Joy Street and Hope Street. Rhys brought a good number of Welsh families with him from "
        "Philadelphia; some sixty or seventy solid log houses went up in the centre, and at its height Beulah had more than 300 people, two "
        "hotels, a store, a church, a mill, a school and the Cambrian Library of about 600 books, headed by the Bible and including Greek, "
        "Latin and French Testaments.[[cite:f19b-griffith-mjr]]",
        "## The First Schools of Cambria County",
        "Rhys had cared for the schooling of the young in Wales, and he did the same in his new country. A Sabbath school was set up at "
        "Beulah in 1797 and a day school soon after, and in 1802 a Baptist minister from Wales, Henry George, opened a subscription school "
        "in the meeting-house to raise the money to bring over the family he had had to leave behind.[[cite:f19b-griffith-mjr]]",
        "Children came to it from five or six miles away along old trails through the thick forest, and on the way home in the evenings "
        "they could hear the wolves howl and the bears growl. The schools of Beulah, Griffith’s book records, were the first in what became "
        "Cambria County.[[cite:f19b-griffith-mjr]]",
        "## Ebensburg and the County Seat",
        "Beulah’s hopes rested on becoming the seat of the new county. In 1805 it was decided that whichever town lay nearest the centre "
        "of Cambria County should be chosen, and a survey showed that Ebensburg stood exactly in the middle. So Ebensburg became the county "
        "seat, though Beulah, in its valley with its stream, its cool springs and its hills full of coal, had many natural advantages that "
        "Ebensburg lacked.[[cite:f19b-griffith-mjr]]",
        "With its founder dead and new turnpikes taking the traffic elsewhere, Beulah declined. By the time Griffith wrote, a few mossy "
        "heaps of stones in a valley about three miles west of Ebensburg, and a graveyard on the plateau beside them, marked the site of the "
        "town. But the county still bears the name Morgan John Rhys gave his land: Cambria, in honour of Wales.[[cite:f19b-griffith-mjr]]",
    ],
    cy=[
        "## Arweinydd i’r ysgolion Sul",
        "Ni wnaeth Morgan John Rhys ddim ond galw am ysgolion Sul; ysgrifennodd y llyfr ar eu cyfer. Yn 1793 cyhoeddodd yng Nghaerfyrddin "
        "arweinydd ‘to Establish Sunday Schools and Weekly, in the Welsh Language through Wales’, a werthid hefyd ym Machynlleth a chan "
        "weinidogion yr Efengyl ac eraill a ddymunai’n dda i’r achos.[[cite:f19b-griffith-mjr]]",
        "Gosodai ei wyth tudalen a deugain drefn yr ysgolion Sul, sut i’w cynnal a sut y dylai athrawon ddysgu darllen yn dda. Yna deuai’r "
        "wyddor a phedair tudalen ar hugain o wersi sillafu, rhannau o gatecism Dr Watts, rhai o’i emynau i blant, ychydig o weddïau, a "
        "gwersi ar atalnodi, rhifyddeg a chyfrif amser.[[cite:f19b-griffith-mjr]]",
        "## Dinas fynyddig Beulah",
        "Dros yr Iwerydd cynlluniai’n fawr. Safai Beulah ar Ffordd Frankstown, y briffordd dros Fynyddoedd Allegheny rhwng canol Pennsylvania "
        "a Pittsburgh, lle cariai wagenni haearn a halen tua’r gorllewin ac y teithiai ymsefydlwyr i Ohio. Prynodd Rhys, gydag anogaeth ei "
        "gyfaill Dr Benjamin Rush o Philadelphia, y tir a’i alw’n Cambria er anrhydedd i Gymru, gwlad ei eni.[[cite:f19b-griffith-mjr]]",
        "Roedd cynllun y dref yn gopi union o gynllun cyntaf Philadelphia, pedair milltir sgwâr, a’r strydoedd yn croesi ar ongl sgwâr, yn "
        "eu plith Milk Street, Lamb Street, Joy Street a Hope Street. Daeth Rhys â chryn nifer o deuluoedd Cymreig gydag ef o Philadelphia; "
        "codwyd tua thrigain neu ddeg a thrigain o dai coed cadarn yn y canol, ac ar ei hanterth roedd gan Beulah fwy na 300 o bobl, dau "
        "westy, siop, eglwys, melin, ysgol a’r Cambrian Library o tua 600 o lyfrau, a’r Beibl ar ben y rhestr, gan gynnwys Testamentau "
        "Groeg, Lladin a Ffrangeg.[[cite:f19b-griffith-mjr]]",
        "## Ysgolion cyntaf Swydd Cambria",
        "Roedd Rhys wedi gofalu am addysg yr ifanc yng Nghymru, a gwnaeth yr un peth yn ei wlad newydd. Sefydlwyd ysgol Sabath yn Beulah "
        "yn 1797 ac ysgol ddyddiol yn fuan wedyn, ac yn 1802 agorodd gweinidog gyda’r Bedyddwyr o Gymru, Henry George, ysgol dalu yn y tŷ "
        "cwrdd i godi’r arian i ddod â’r teulu y bu rhaid iddo ei adael ar ôl drosodd.[[cite:f19b-griffith-mjr]]",
        "Deuai plant iddi o bump neu chwe milltir i ffwrdd ar hyd hen lwybrau drwy’r goedwig drwchus, ac ar y ffordd adref gyda’r hwyr "
        "clywent y bleiddiaid yn udo a’r eirth yn chwyrnu. Ysgolion Beulah, cofnoda llyfr Griffith, oedd y cyntaf yn yr hyn a ddaeth yn "
        "Swydd Cambria.[[cite:f19b-griffith-mjr]]",
        "## Ebensburg a’r dref sirol",
        "Gobaith Beulah oedd dod yn brif dref y sir newydd. Yn 1805 penderfynwyd dewis pa dref bynnag oedd agosaf at ganol Swydd Cambria, a "
        "dangosodd arolwg fod Ebensburg yn union yn y canol. Felly Ebensburg a ddaeth yn dref sirol, er bod gan Beulah, yn ei chwm gyda’i "
        "nant, ei ffynhonnau oer a’i bryniau llawn glo, lawer o fanteision naturiol nad oedd gan Ebensburg.[[cite:f19b-griffith-mjr]]",
        "A’i sylfaenydd wedi marw a thyrpegau newydd yn mynd â’r drafnidiaeth i rywle arall, dirywiodd Beulah. Erbyn i Griffith ysgrifennu, "
        "ychydig domenni cerrig mwsoglyd mewn cwm tua thair milltir i’r gorllewin o Ebensburg, a mynwent ar y llwyfandir wrth eu hymyl, a "
        "nodai safle’r dref. Ond mae’r sir yn dwyn o hyd yr enw a roes Morgan John Rhys ar ei dir: Cambria, er anrhydedd i "
        "Gymru.[[cite:f19b-griffith-mjr]]",
    ],
)
