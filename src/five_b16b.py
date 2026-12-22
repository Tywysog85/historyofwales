"""Five-minute top-ups, batch b16b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_DW = ("DWB", "Y Bywgraffiadur")
_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_SL = ("Lewis (1849)", "Lewis (1849)")
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"

# ---------- sources ----------
_c("f16b-dwb-valentine", _DW, "Valentine, Lewis Edward (1893–1986), Baptist minister, author and Welsh nationalist", _DWB,
   ("Born 1 June 1893 at Llanddulas, son of a quarryman and Baptist lay preacher; Bethesda chapel his ideal of a spiritual "
    "community; Bangor 1913, Semitic languages and Welsh under John Morris-Jones; RAMC 1916, gassed at Passchendaele on "
    "23 October 1917; his nationalism and pacifism a direct result of the war; first in Semitic languages 1919; minister of "
    "Tabernacl, Llandudno, 1921; founded Y Deyrnas 1923; at the Queen’s Café meetings of 1924; first president 1925; "
    "vice-president 1935–38; first candidate 1929, the 609 voters; the ‘Mr X’ of the Penyberth campaign; burning of the "
    "Bombing School with Saunders Lewis and D. J. Williams on 8 September 1936; speeches at Caernarfon, October 1936; the "
    "jury failed to agree; at the Old Bailey nine months, Wormwood Scrubs 20 January to 26 August 1937; ‘Beddau’r byw’ in "
    "Y Ddraig Goch; his chapel stood by him; Penuel, Rhosllannerchrugog, 1947–70; editor of Seren Gomer 1951–75, over 900 "
    "books reviewed; ‘Gweddi dros Gymru’ (1962) to Sibelius’s Finlandia, a kind of second national anthem; 1962 address on "
    "saving the language; died at Llandrillo-yn-Rhos 5 March 1986.",
    "Ganwyd 1 Mehefin 1893 yn Llanddulas, yn fab i chwarelwr a phregethwr cynorthwyol gyda’r Bedyddwyr; capel Bethesda yn "
    "ddelfryd o gymdeithas ysbrydol iddo; Bangor 1913, ieithoedd Semitaidd a Chymraeg dan John Morris-Jones; yr RAMC 1916, "
    "ei nwyo yn Passchendaele ar 23 Hydref 1917; ei genedlaetholdeb a’i heddychiaeth yn ffrwyth uniongyrchol y rhyfel; "
    "gradd dosbarth cyntaf 1919; gweinidog y Tabernacl, Llandudno, 1921; sefydlu Y Deyrnas 1923; yng nghyfarfodydd Caffi’r "
    "Queen’s 1924; llywydd cyntaf 1925; is-lywydd 1935–38; ymgeisydd cyntaf 1929, y 609; ‘Mr X’ ymgyrch Penyberth; llosgi’r "
    "Ysgol Fomio gyda Saunders Lewis a D. J. Williams ar 8 Medi 1936; areithiau Caernarfon, Hydref 1936; y rheithgor yn "
    "methu cytuno; naw mis yn yr Old Bailey, Wormwood Scrubs 20 Ionawr hyd 26 Awst 1937; ‘Beddau’r byw’ yn Y Ddraig Goch; "
    "ei gapel yn driw iddo; Penuel, Rhosllannerchrugog, 1947–70; golygydd Seren Gomer 1951–75, dros 900 o lyfrau; ‘Gweddi "
    "dros Gymru’ (1962) ar Finlandia Sibelius, math o ail anthem genedlaethol; anerchiad 1962 ar achub yr iaith; bu farw "
    "yn Llandrillo-yn-Rhos 5 Mawrth 1986."),
   "https://biography.wales/article/s11-VALE-EDW-1893")

_c("f16b-dwb-stanley", _DW, "Stanley, Sir Henry Morton (1841–1904), explorer", _DWB,
   ("At about fifteen he left the St Asaph workhouse, was an assistant at a school at Brynford near Holywell where a cousin "
    "was master, and lived for a time at Tremeirchion; he stayed with an aunt in Liverpool and shipped for New Orleans as a "
    "cabin-boy; served in the Confederate army and later the American navy; after the Livingstone journey there was much "
    "debate about his origins: North Wales claimed him (Hanes Bywyd Henry M. Stanley, Denbigh, 1890; Cadwalader Rowlands, "
    "1872), some Americans said he was born in Missouri, and Thomas George (1895) claimed him for Cenarth, a claim Lady "
    "Stanley did not accept; the Autobiography describes his first sixteen years and a visit to his mother; he lectured in "
    "Britain, Germany, America and Australia; books include The Congo and the Founding of its Free State (1885) and My Early "
    "Travels and Adventures (1895); Lady Stanley prepared the Autobiography (1909); he wished to be buried in Westminster "
    "Abbey near Livingstone, but was buried at Pirbright near his home, Furze Hill; a 2001 correction confirms his birth on "
    "28 January 1841 and that the Rowlands biography has greater value than once thought.",
    "Tua phymtheg oed gadawodd wyrcws Llanelwy, bu’n gynorthwywr mewn ysgol ym Mryn-ffordd ger Treffynnon lle’r oedd cefnder "
    "yn feistr, a bu’n byw am gyfnod yn Nhremeirchion; arhosodd gyda modryb yn Lerpwl a hwylio i New Orleans yn fachgen caban; "
    "bu ym myddin y Taleithiau Cydffederal ac yn llynges America; wedi taith Livingstone bu dadlau mawr am ei dras: hawliodd "
    "y Gogledd ef (Hanes Bywyd Henry M. Stanley, Dinbych, 1890; Cadwalader Rowlands, 1872), dywedodd rhai Americanwyr iddo ei "
    "eni ym Missouri, a hawliodd Thomas George (1895) ef i Genarth, honiad na dderbyniodd Lady Stanley; mae’r Hunangofiant yn "
    "disgrifio’i un mlynedd ar bymtheg cyntaf ac ymweliad â’i fam; darlithiodd ym Mhrydain, yr Almaen, America ac Awstralia; "
    "ymhlith ei lyfrau mae The Congo and the Founding of its Free State (1885) a My Early Travels and Adventures (1895); "
    "paratôdd Lady Stanley yr Hunangofiant (1909); dymunai gael ei gladdu yn Abaty Westminster ger Livingstone, ond fe’i "
    "claddwyd yn Pirbright ger ei gartref, Furze Hill; cywiriad 2001 yn cadarnhau ei eni ar 28 Ionawr 1841 a bod gwerth "
    "mwy i gofiant Rowlands nag a dybiwyd."),
   "https://biography.wales/article/s-STAN-MOR-1841")

_c("f16b-lewis-eglwysrhos", _SL, "Eglwys-Rhôs, Llan-Rhôs, or Llanvair-yn-Rhôs", _LEWIS,
   ("The parish held the ancient royal palace of Deganwy, a mile west of the church; some say the castle was built in 550 by "
    "Caswallon Lawhir, who left his son Maelgwn there; Maelgwn’s successors lived at Deganwy or Caer Seiont, and the city is "
    "said to have been destroyed by lightning in 810; in 1088 Gruffudd ap Cynan came into the Conwy with three ships, and "
    "Robert of Rhuddlan, coming down with a single soldier, was overwhelmed and slain and his head fixed to a ship’s mast; "
    "Henry III spent ten weeks rebuilding the castle in 1245, his army in linen tents short of food and harried night and day "
    "by the Welsh; Llywelyn ap Gruffudd besieged it in 1257 and Henry relieved it with a Cinque Ports fleet; it commanded a "
    "chief pass into Snowdonia; Bodysgallen and Gloddaeth, seats of the Mostyns, the great hall of Gloddaeth built in "
    "Elizabeth’s reign; the view from Gloddaeth over Conwy, Moel Siabod, the Carneddau, the Great Orme and Penmaen Mawr.",
    "Yn y plwyf yr oedd hen lys brenhinol Degannwy, filltir i’r gorllewin o’r eglwys; dywed rhai i’r castell gael ei godi yn "
    "550 gan Gaswallon Lawhir, a adawodd ei fab Maelgwn yno; bu olynwyr Maelgwn yn byw yn Negannwy neu yng Nghaer Seiont, a "
    "dywedir i’r ddinas gael ei dinistrio gan fellten yn 810; yn 1088 daeth Gruffudd ap Cynan i’r Gonwy gyda thair llong, a "
    "lladdwyd Robert o Ruddlan wedi iddo ddod i lawr gydag un milwr, a gosodwyd ei ben ar hwylbren; treuliodd Harri III ddeg "
    "wythnos yn ailgodi’r castell yn 1245, ei fyddin mewn pebyll lliain yn brin o fwyd a’r Cymry yn ymosod nos a dydd; "
    "gwarchaeodd Llywelyn ap Gruffudd arno yn 1257 a rhyddhawyd ef gan Harri gyda llynges y Cinque Ports; rheolai un o "
    "brif fylchau Eryri; Bodysgallen a Gloddaeth, cartrefi’r Mostyniaid, a neuadd fawr Gloddaeth o oes Elisabeth; yr olygfa "
    "o Loddaeth dros Gonwy, Moel Siabod, y Carneddau, y Gogarth a Phenmaen-mawr."),
   _BHO + "pp320-328")

_c("f16b-gov-jenkins", ("Welsh Government", "Llywodraeth Cymru"), "Sir Karl Jenkins B.Mus. FRAM LRAM (St David Awards, nominated for the Culture award)",
   ("Gwobrau Dewi Sant, GOV.WALES, 2017", "Gwobrau Dewi Sant, LLYW.CYMRU, 2017"),
   ("A 2011 global survey showed him the most performed living composer in the world; The Armed Man performed over 1,700 "
    "times since its millennium premiere, including in New York on the tenth anniversary of 9/11; 17 gold and platinum discs; "
    "a Kiefer Sutherland film score, Desert Island Discs, the South Bank Show, the Freedom of the City of London; music for "
    "the Prince of Wales, Bryn Terfel, Kiri Te Kanawa, Evelyn Glennie and the LSO; fellowships at five universities or "
    "conservatoires, a room at the RAM named for him; the highest placed living composer in the Classic FM Hall of Fame since "
    "2004; the Hopkins Medal of the St David’s Society of New York; Hungary’s Order of Merit, Knight’s Cross; president of the "
    "Friends of the NYOW; CBE 2010; in 2014 he set up The Arts Club Karl Jenkins Award for young musicians.",
    "Dangosodd arolwg byd-eang yn 2011 mai ef oedd y cyfansoddwr byw a berfformir amlaf yn y byd; perfformiwyd The Armed Man "
    "dros 1,700 o weithiau ers y perfformiad cyntaf adeg y mileniwm, gan gynnwys yn Efrog Newydd ar ddegfed pen-blwydd 9/11; "
    "17 o ddisgiau aur a phlatinwm; sgôr ffilm i Kiefer Sutherland, Desert Island Discs, y South Bank Show, Rhyddid Dinas "
    "Llundain; cerddoriaeth i Dywysog Cymru, Bryn Terfel, Kiri Te Kanawa, Evelyn Glennie a’r LSO; cymrodoriaethau mewn pum "
    "prifysgol neu goleg cerdd, ac ystafell yn yr Academi Frenhinol wedi’i henwi ar ei ôl; y cyfansoddwr byw uchaf yn Oriel "
    "Anfarwolion Classic FM ers 2004; Medal Hopkins Cymdeithas Dewi Sant Efrog Newydd; Urdd Teilyngdod Hwngari, Croes y "
    "Marchog; llywydd Cyfeillion Cerddorfa Genedlaethol Ieuenctid Cymru; CBE 2010; yn 2014 sefydlodd wobr The Arts Club "
    "Karl Jenkins i gerddorion ifanc."),
   "https://gov.wales/node/963")

_c("f16b-cfm-jenkins", ("Classic FM", "Classic FM"), "Karl Jenkins: composer profile", ("Classic FM", "Classic FM"),
   ("Nucleus co-founded in 1969, regulars at Ronnie Scott’s, three albums and first prize at Montreux; Adiemus commissioned "
    "for a television commercial and topped classical charts round the globe; advertising credits for Levi’s, British Airways, "
    "Renault, Volvo and Pepsi; the double harp concerto Over the Stone commissioned by the Prince of Wales in 2002 for Catrin "
    "Finch and Elinor Bennett with the BBC National Orchestra of Wales; the concertante Quirk commissioned by the LSO and "
    "premiered under Sir Colin Davis in February 2005 in its centenary season; confirmed in 2015 as the most popular living "
    "composer in Classic FM’s Ultimate Hall of Fame; the Classic FM Red f award; knighted 2015 ‘for services to composing "
    "and crossing musical genres’; published by Boosey & Hawkes.",
    "Sefydlu Nucleus yn 1969, chwarae’n gyson yn Ronnie Scott’s, tri albwm a’r wobr gyntaf ym Montreux; comisiynwyd Adiemus ar "
    "gyfer hysbyseb deledu ac aeth i frig siartiau clasurol ledled y byd; cerddoriaeth hysbysebion i Levi’s, British Airways, "
    "Renault, Volvo a Pepsi; comisiynwyd y concerto i ddwy delyn Over the Stone gan Dywysog Cymru yn 2002 i Catrin Finch ac "
    "Elinor Bennett gyda Cherddorfa Genedlaethol Gymreig y BBC; comisiynwyd Quirk gan yr LSO a’i berfformio gyntaf dan Syr "
    "Colin Davis ym mis Chwefror 2005 ym mlwyddyn ei chanmlwyddiant; yn 2015 cadarnhawyd mai ef oedd y cyfansoddwr byw mwyaf "
    "poblogaidd yn Oriel Anfarwolion Classic FM; gwobr Red f Classic FM; urddo’n farchog yn 2015 am wasanaeth i gyfansoddi "
    "ac i bontio genres cerddorol; cyhoeddir ei waith gan Boosey & Hawkes."),
   "https://www.classicfm.com/composers/jenkins/")

_c("f16b-pcw-dwygyfylchi", ("People’s Collection Wales", "Casgliad y Werin Cymru"),
   "The growth of Dwygyfylchi Parish (Penmaenmawr) in relation to improvements in communication",
   ("People’s Collection Wales", "Casgliad y Werin Cymru"),
   ("Thirty-six families (about 180 people) in 1749; the Coytmor family of Ty Mawr; the headlands forced travellers along "
    "the sand at low tide, and Penmaen Mawr was known to London society for its fearsome track; the Caernarvonshire Turnpike "
    "Trust of 1769 chose the Sychnant route and cut a walled road at Penyclip; inns at Capelulo (Red Lion, Cross Keys, "
    "Horseshoe) and the Jolly Herring and Pickled Herring at the western end; the Smiths of Burnhall built Pendyffryn Hall; "
    "Telford’s road round Penmaen Bach (1826/7) and the decline of Capelulo, the Ship inn; pebbles taken for the streets "
    "of Cheshire and Lancashire, scree blocks sold to ship captains, two businessmen of Runcorn began quarrying, the stone "
    "carried by sea; the village of Penmaenan grew along Telford’s road, its High Street; the station opened in 1849 and was "
    "named Penmaenmawr as Dwygyfylchi was thought too hard for visitors; W. E. Gladstone’s frequent visits after 1855, "
    "staying at Plas Mariandir (Bryn Hedd); quarrymen built boarding houses; the Darbishires bought Pendyffryn in the 1850s; "
    "Penmaenmawr Urban District Council after 1895.",
    "Tri deg chwech o deuluoedd (tua 180 o bobl) yn 1749; teulu Coytmor o’r Tŷ Mawr; gorfodai’r pentiroedd deithwyr ar hyd "
    "y tywod ar drai, ac yr oedd Penmaen-mawr yn hysbys i gymdeithas Llundain am ei lwybr ofnadwy; dewisodd Ymddiriedolaeth "
    "Dyrpeg Sir Gaernarfon (1769) ffordd Sychnant a thorri ffordd â wal ym Mhenyclip; tafarnau yng Nghapelulo (y Red Lion, "
    "y Cross Keys, yr Horseshoe) a’r Jolly Herring a’r Pickled Herring yn y pen gorllewinol; codwyd Plas Pendyffryn gan "
    "deulu Smith o Burnhall; ffordd Telford o amgylch Penmaen Bach (1826/7) a dirywiad Capelulo, tafarn y Ship; cerrig "
    "mân y traeth i strydoedd Swydd Gaer a Swydd Gaerhirfryn, blociau o’r sgri yn cael eu gwerthu i gapteiniaid llongau, "
    "dau ddyn busnes o Runcorn yn dechrau chwarela, a’r cerrig yn mynd ar y môr; tyfodd pentref Penmaenan ar hyd ffordd "
    "Telford, ei Stryd Fawr; agorwyd yr orsaf yn 1849 a’i henwi’n Benmaen-mawr gan y tybid bod Dwygyfylchi yn rhy anodd "
    "i ymwelwyr; ymweliadau mynych W. E. Gladstone wedi 1855, yn aros ym Mhlas Mariandir (Bryn Hedd); chwarelwyr yn codi "
    "tai lojin; prynodd y Darbishires Bendyffryn yn y 1850au; Cyngor Dosbarth Trefol Penmaen-mawr wedi 1895."),
   "https://www.peoplescollection.wales/sites/default/files/The%20growth%20of%20Dwygyfylchi%20Parish.pdf")

_c("f16b-lewis-llandaf", _SL, "Llandaf", _LEWIS,
   ("Llan ar Dâf, ‘the church on the Tâf’; Dubricius, Dyfrig, consecrated by Germanus and Lupus; the first endowment from "
    "Meurig son of Tewdrig; Teilo succeeded and set up a college called Bangor Teilo, and the church was called Llan "
    "Deilaw; Bishop Godwin’s story of the three bodies of Teilo for Penally, Llandeilo Fawr and Llandaf; Marchlwys, chosen "
    "by Hywel Dda among those who compiled his laws; the cathedral burned by Danes in 987; Bledri (993–1022), ‘Bledri the "
    "Wise’, most eminent scholar of his time, who set up schools in every church of his diocese; Joseph, who bade the clergy "
    "teach the people to read the scriptures without payment; Urban found the old church only 28 feet long and went to "
    "Pope Calixtus II at Rheims in 1119; Gerald of Wales elected in 1191 and refused; William Morgan bishop from 1595 until "
    "translated to St Asaph in 1601; the eighteenth-century church inside the old walls about 1751; the storm of 1703 threw "
    "down the south-west tower; in 1849 the city was two short streets and a square, the canal with a wharf at Gabalfa; "
    "fairs on 9 February, St Teilo’s, and on Whit Monday.",
    "Llan ar Dâf, ‘yr eglwys ar y Taf’; Dyfrig, a gysegrwyd gan Garmon a Lupus; y gwaddol cyntaf gan Feurig fab Tewdrig; "
    "olynwyd ef gan Deilo, a sefydlodd goleg o’r enw Bangor Teilo, a gelwid yr eglwys yn Llan Deilaw; stori’r Esgob Godwin "
    "am dri chorff Teilo i Benalun, Llandeilo Fawr a Llandaf; Marchlwys, a ddewiswyd gan Hywel Dda ymhlith y rhai a luniodd "
    "ei gyfreithiau; llosgwyd yr eglwys gan y Daniaid yn 987; Bledri (993–1022), ‘Bledri Ddoeth’, ysgolhaig mwyaf ei oes, "
    "a sefydlodd ysgolion ym mhob eglwys yn ei esgobaeth; Joseff, a orchmynnodd i’r clerigwyr ddysgu’r bobl i ddarllen yr "
    "ysgrythurau yn rhad; cafodd Urban yr hen eglwys yn ddim ond 28 troedfedd o hyd ac aeth at y Pab Calixtus II yn Reims "
    "yn 1119; etholwyd Gerallt Gymro yn 1191 a gwrthododd; William Morgan yn esgob o 1595 hyd ei symud i Lanelwy yn 1601; "
    "eglwys y ddeunawfed ganrif o fewn yr hen furiau tua 1751; storm 1703 yn bwrw’r tŵr de-orllewinol i lawr; yn 1849 nid "
    "oedd y ddinas ond dwy stryd fer a sgwâr, a’r gamlas â glanfa yng Ngabalfa; ffeiriau ar 9 Chwefror, Gŵyl Teilo, ac ar "
    "Lun y Sulgwyn."),
   _BHO + "pp493-505")

_c("f16b-lewis-maentwrog", _SL, "Maentwrog (Maen-Twrog)", _LEWIS,
   ("Named from a large upright stone at one angle of the church, erected to the memory of Twrog, who flourished at the end "
    "of the fifth and beginning of the sixth centuries; the village in the Vale of Ffestiniog on the south bank of the Dwyryd, "
    "which is navigable to the village; the falls of Rhaeadr Du and Llyn y Gwynryn on the Felenrhyd; flannel making and "
    "stocking knitting; fairs on 3 March, 14 April, 15 May, 15 August, 19 September and 10 November; the church rebuilt in "
    "1814 with a square embattled tower; a school built by Mrs Oakeley of Tan-y-bwlch; Edmund Prys, archdeacon of Merioneth, "
    "was rector for many years, is said to have versified a psalm each time he held a service here, and was buried under "
    "the communion table.",
    "Ei enw o garreg fawr unionsyth ar un gongl i’r eglwys, a godwyd er cof am Dwrog, a flodeuai ddiwedd y bumed ganrif a "
    "dechrau’r chweched; y pentref yn Nyffryn Ffestiniog ar lan ddeheuol y Ddwyryd, sy’n fordwyol hyd y pentref; rhaeadrau "
    "Rhaeadr Du a Llyn y Gwynryn ar y Felenrhyd; gwneud gwlanen a gwau hosanau; ffeiriau ar 3 Mawrth, 14 Ebrill, 15 Mai, 15 "
    "Awst, 19 Medi a 10 Tachwedd; ailgodwyd yr eglwys yn 1814 gyda thŵr sgwâr bylchog; ysgol a godwyd gan Mrs Oakeley o "
    "Dan-y-bwlch; bu Edmwnd Prys, archddiacon Meirionnydd, yn rheithor am flynyddoedd, dywedir iddo fydryddu salm bob tro y "
    "cynhaliai wasanaeth yma, ac fe’i claddwyd dan fwrdd y cymun."),
   _BHO + "pp179-186")

_c("f16b-dwb-prys", _DW, "Prys, Edmwnd (1544–1623), archdeacon of Merioneth, and poet", _DWB,
   ("Educated at St Asaph and St John’s College, Cambridge; inducted in 1572 into the living of Ffestiniog and Maentwrog; "
    "archdeacon of Merioneth from 6 November 1576, and from then until his death he lived at Tyddyn-du, Maentwrog; he "
    "assisted William Morgan, probably by reading over and checking his work; in 1621 he published Salmau Cân with the Book "
    "of Common Prayer, in a metre better suited to music than earlier versions, and with tunes, ‘the first Welsh book in "
    "which music was printed’; it was republished very many times; a contemplative poet in the strict metres; died 1623.",
    "Addysgwyd yn Llanelwy ac yng Ngholeg Sant Ioan, Caergrawnt; ei sefydlu yn 1572 ym mywoliaeth Ffestiniog a Maentwrog; "
    "archddiacon Meirionnydd o 6 Tachwedd 1576, ac o hynny hyd ei farw bu’n byw yn Nhyddyn-du, Maentwrog; cynorthwyodd "
    "William Morgan, gan ddarllen a gwirio’i waith, mae’n debyg; yn 1621 cyhoeddodd y Salmau Cân gyda’r Llyfr Gweddi Gyffredin, "
    "mewn mesur gwell i’w ganu na’r fersiynau cynt, a chyda thonau, ‘y llyfr Cymraeg cyntaf y printiwyd cerddoriaeth ynddo’; "
    "fe’i hailgyhoeddwyd lawer gwaith; bardd myfyrgar yn y mesurau caeth; bu farw 1623."),
   "https://biography.wales/article/s-PRYS-EDM-1544")

_c("f16b-lewis-llandwrog", _SL, "Llandwrog (Llan-Durog)", _LEWIS,
   ("A parish five miles south-west of Caernarfon on the road to Pwllheli, with 2,688 people; in the ninth century the home "
    "of Cilmin Troed-ddu, one of the fifteen tribes of North Wales, at Glynllifon, from whom the Glynnes and Lord Newborough "
    "descended; seven to eight miles long, on Caernarfon Bay, with part of Morfa Dinlle; most people worked in the copper "
    "mines of Drws-y-coed and the slate quarries of Cloddfa’r Lôn, Tal-y-sarn, Pen-yr-orsedd and Cilgwyn, the last worked "
    "for more than three centuries, employing over 700 men; the church, dedicated to St Twrog and supposed to have been "
    "founded by him in the sixth century, sixty-six feet long, with 450 sittings; a chapel of St Thomas built in 1847–8.",
    "Plwyf bum milltir i’r de-orllewin o Gaernarfon ar y ffordd i Bwllheli, gyda 2,688 o bobl; yn y nawfed ganrif cartref "
    "Cilmin Troed-ddu, un o bymtheg llwyth Gwynedd, yng Nglynllifon, ac oddi wrtho y disgynnodd y Glynniaid ac Arglwydd "
    "Newborough; saith i wyth milltir o hyd, ar Fae Caernarfon, gyda rhan o Forfa Dinlle; gweithiai’r rhan fwyaf yng "
    "ngweithfeydd copr Drws-y-coed ac yn chwareli llechi Cloddfa’r Lôn, Tal-y-sarn, Pen-yr-orsedd a Chilgwyn, yr olaf wedi’i "
    "gweithio am dros dair canrif, gyda dros 700 o ddynion; yr eglwys, a gysegrwyd i Sant Twrog ac y tybir iddo ei sefydlu "
    "yn y chweched ganrif, yn chwe throedfedd a thrigain o hyd, gyda 450 o seddau; codwyd capel Sant Tomos yn 1847–8."),
   _BHO + "pp536-559")

_c("f16b-lewis-cilybebyll", _SL, "Kîlybebill (Cîl-Pebyll)", _LEWIS,
   ("The name said to mean ‘the retreat of the tents’; the parish between the Vale of Neath and the Vale of Tawe; the Tawe "
    "is crossed by a handsome one-arched stone bridge, Pont-ar-Dawe, built by the self-taught architect of Pontypridd, its "
    "span about eighty feet, smaller than Pontypridd but finer in its architecture; along it ran the road from Neath to "
    "Llandeilo Fawr and Llandovery; Cilybebyll Place, ancient seat of the Herberts; a lady of the family was mistress of the "
    "robes to Catherine of Braganza, who gave her a portrait by Sir Peter Lely still kept in the house; coal sent in large "
    "quantities to Swansea; the church of St John the Evangelist.",
    "Dywedir mai ystyr yr enw yw ‘encil y pebyll’; y plwyf rhwng Cwm Nedd a Chwm Tawe; croesir y Tawe gan bont garreg "
    "hardd un bwa, Pont-ar-Dawe, a godwyd gan bensaer hunanddysgedig Pontypridd, ei rhychwant tua phedwar ugain troedfedd, "
    "yn llai na Phontypridd ond yn harddach ei phensaernïaeth; ar ei hyd yr âi’r ffordd o Gastell-nedd i Landeilo Fawr a "
    "Llanymddyfri; Plas Cilybebyll, hen gartref yr Herbertiaid; bu un o foneddigesau’r teulu yn feistres y gwisgoedd i "
    "Catherine o Braganza, a roddodd iddi bortread gan Syr Peter Lely a gedwir yn y tŷ o hyd; anfonid glo yn helaeth i "
    "Abertawe; eglwys Sant Ioan yr Efengylwr."),
   _BHO + "pp456-459")

_c("f16b-lewis-llangiwg", _SL, "Llanguicke, or Llanguic (Llan-Gîwg)", _LEWIS,
   ("A parish of 2,813 people on the road from Neath to Llandeilo and Llandovery, the Tawe on its south-east side; about "
    "12,000 acres, much of it common; anthracite, culm and iron ore worked on a large scale, with large ironworks at "
    "Ystalyfera, six collieries and brickworks at Ynysmeudwy; the Swansea canal carried its produce to the port of Swansea; "
    "the church, dedicated to St Ciwg, built about five centuries before, with 500 sittings; chapels of the Independents "
    "and Wesleyans and seven Sunday schools.",
    "Plwyf o 2,813 o bobl ar y ffordd o Gastell-nedd i Landeilo a Llanymddyfri, a’r Tawe ar ei ochr dde-ddwyreiniol; tua "
    "12,000 o erwau, llawer ohono’n dir comin; gweithid glo carreg, glo mân a mwyn haearn yn helaeth, gyda gwaith haearn "
    "mawr yn Ystalyfera, chwe glofa a gwaith brics yn Ynysmeudwy; cariai camlas Abertawe ei gynnyrch i borthladd Abertawe; "
    "yr eglwys, a gysegrwyd i Sant Ciwg, a godwyd tua phum canrif ynghynt, gyda 500 o seddau; capeli’r Annibynwyr a’r "
    "Wesleaid a saith ysgol Sul."),
   _BHO + "pp47-55")

_c("f16b-dwb-gwenallt", _DW, "Jones, David James (‘Gwenallt’; 1899–1968), poet, critic and scholar", _DWB,
   ("Born at Pontardawe 18 May 1899, eldest child of Thomas (‘Ehedydd’) Jones and Mary, both from Carmarthenshire; the "
    "family moved to Allt-wen; educated at local schools and Ystalyfera County School, where Kate Roberts was briefly his "
    "teacher; a pupil-teacher in 1916–17 between Pontardawe elementary school and the sixth form; Aberystwyth from 1919, "
    "lecturer in Welsh there from 1927; his father was his first teacher in poetry and he served his apprenticeship in local "
    "eisteddfodau; ‘Y Mynach’ won the chair at Swansea (1926), ‘Breuddwyd y Bardd’ at Bangor (1931); collections Ysgubau’r "
    "Awen (1939), Cnoi Cil, Eples (1951), Gwreiddiau (1959), Y Coed (1969); the novel Ffwrneisiau (1982) draws on his "
    "boyhood in the Swansea valley; one of the early members of Plaid Cymru; died at Aberystwyth 24 December 1968.",
    "Ganwyd ym Mhontardawe 18 Mai 1899, plentyn hynaf Thomas (‘Ehedydd’) Jones a Mary, y ddau o Sir Gaerfyrddin; symudodd "
    "y teulu i’r Allt-wen; addysgwyd mewn ysgolion lleol ac yn Ysgol Sir Ystalyfera, lle bu Kate Roberts yn athrawes iddo am "
    "gyfnod byr; disgybl-athro yn 1916–17 rhwng ysgol elfennol Pontardawe a’r chweched dosbarth; Aberystwyth o 1919, "
    "darlithydd yn y Gymraeg yno o 1927; ei dad oedd ei athro barddol cyntaf a bwriodd ei brentisiaeth mewn eisteddfodau "
    "lleol; ‘Y Mynach’ yn ennill y gadair yn Abertawe (1926), ‘Breuddwyd y Bardd’ ym Mangor (1931); y casgliadau Ysgubau’r "
    "Awen (1939), Cnoi Cil, Eples (1951), Gwreiddiau (1959), Y Coed (1969); mae’r nofel Ffwrneisiau (1982) yn tynnu ar ei "
    "fachgendod yng Nghwm Tawe; un o aelodau cynnar Plaid Cymru; bu farw yn Aberystwyth 24 Rhagfyr 1968."),
   "https://biography.wales/article/s2-JONE-JAM-1899")

_c("f16b-lewis-llandyrnog", _SL, "Llandyrnog (Llan-Dyrnog)", _LEWIS,
   ("A parish three miles east of Denbigh with 645 people, in the fertile Vale of Clwyd, with a large mountain common "
    "covered with heath; the river Clwyd at its lower end; the living held by the Bishop of Bangor, given at the Reformation "
    "in place of the mortuaries once paid throughout the deanery of Dyffryn Clwyd; the church, dedicated to St Tyrnog, "
    "from whom the parish takes its name, an ancient building in the later English style, thought to date from the time of "
    "Henry VII; a Church school set up in 1834 for this parish and Llangwyfan; the place linked with a chain of British "
    "posts, where families retreated with their flocks; the chief of them, Bryn-y-Cloddiau, ‘the hill of ditches’, on a "
    "summit of the Clwydian hills, a mile and three-quarters round, with up to five ditches on the north, hollows now pools "
    "of water, and a large mound at its centre.",
    "Plwyf dair milltir i’r dwyrain o Ddinbych gyda 645 o bobl, yn Nyffryn Clwyd ffrwythlon, gyda chomin mynydd mawr dan "
    "rug; afon Clwyd ar ei waelod; daliai Esgob Bangor y fywoliaeth, a roddwyd adeg y Diwygiad yn lle’r mortuaries a delid "
    "gynt drwy ddeoniaeth Dyffryn Clwyd; yr eglwys, a gysegrwyd i Sant Tyrnog, y daw enw’r plwyf ohono, yn adeilad hynafol "
    "yn null diweddar Lloegr, y tybir ei fod o oes Harri VII; ysgol Eglwys a sefydlwyd yn 1834 i’r plwyf hwn a Llangwyfan; "
    "cysylltir y lle â chadwyn o wylfeydd y Brythoniaid, lle ciliai teuluoedd gyda’u preiddiau; y pennaf, Bryn-y-Cloddiau, "
    "ar un o gopaon Bryniau Clwyd, milltir a thri chwarter o’i amgylch, gyda hyd at bum ffos ar y gogledd, pantiau sy’n "
    "byllau dŵr erbyn hyn, a thwmpath mawr yn ei ganol."),
   _BHO + "pp536-559")

_c("f16b-genuki-swansea", ("GENUKI", "GENUKI"),
   "The Economic Development of Swansea and of the Swansea District to 1921",
   ("GENUKI, Glamorgan, based on D. Trevor Williams, University College of Swansea pamphlet 4 (1940)",
    "GENUKI, Morgannwg, ar sail D. Trevor Williams, pamffled 4 Coleg Prifysgol Abertawe (1940)"),
   ("The Penclawdd copper works, before 1798, brought the Vivian family to South Wales; the Vivians of Cornwall entered the "
    "smelting trade at Penclawdd and at the Hafod; Penclawdd, before 1797, heads the Burry estuary group of copper works, "
    "with Llanelli (1805), Spitty (1809) and Pembrey; many works stood beside the coal pits, Penclawdd among them; Starling "
    "Benson a coal owner at Penclawdd; the coastal bituminous coal region of the Llanelli syncline and of the south crop "
    "ran from Penclawdd to Killay and the Clyne valley, and produced for its own metallurgical, factory and household needs.",
    "Daeth gwaith copr Penclawdd, cyn 1798, â theulu Vivian i Dde Cymru; aeth y Vivianiaid o Gernyw i’r fasnach doddi ym "
    "Mhenclawdd ac yn yr Hafod; Penclawdd, cyn 1797, sydd gyntaf yng ngrŵp gweithfeydd copr aber Llwchwr, gyda Llanelli "
    "(1805), Spitty (1809) a Phen-bre; safai llawer o’r gweithfeydd yn ymyl y pyllau glo, Penclawdd yn eu plith; Starling "
    "Benson yn berchennog glo ym Mhenclawdd; rhedai maes glo ager arfordirol cafn Llanelli a’r brigiad deheuol o Benclawdd i "
    "Gilâ a Chwm Clun, gan gynhyrchu at ei anghenion metelegol, ffatri a thŷ ei hun."),
   "https://www.genuki.org.uk/big/wal/GHP/HelpPagepearlsSwansea4")

_c("f16b-lewis-llanrhidian", _SL, "Llanrhidian, or Llanridian (Llan-Rhidian)", _LEWIS,
   ("A Gower parish of 1,760 people in a Higher and a Lower division; woollen cloth made on a small scale; at Penclawdd, in "
    "the Higher division, the copper works of the Cheadle Copper Company, now neglected; a fair on Palm Monday; the church "
    "of St Illtud; the ruins of Weobley Castle by the estuary, next to Oystermouth the most interesting Norman building in "
    "Gower; on the hill just above the village an entrenchment thought to have been raised by Ifor ap Cadifor about 1110 in "
    "his wars with the English, called Cil Ifor, ‘Ifor’s retreat’; on Cefn Bryn the great stone called Arthur’s Stone, its "
    "capstone fourteen feet long, thought to be named in the triads as one of the three great labours; the Holy Well on Cefn "
    "Bryn, visited on summer Sunday evenings, where people drank the water and dropped in a pin.",
    "Plwyf yng Ngŵyr o 1,760 o bobl mewn rhan Uchaf a rhan Isaf; gwneid brethyn gwlân ar raddfa fach; ym Mhenclawdd, yn y "
    "rhan Uchaf, gweithfeydd copr y Cheadle Copper Company, a esgeuluswyd bellach; ffair ar Lun y Blodau; eglwys Sant "
    "Illtud; adfeilion Castell Weble ger yr aber, y mwyaf diddorol o adeiladau Normanaidd Gŵyr wedi Ystumllwynarth; ar y "
    "bryn uwchben y pentref wersyll y tybir i Ifor ap Cadifor ei godi tua 1110 yn ei ryfeloedd â’r Saeson, a elwir Cil "
    "Ifor, ‘encil Ifor’; ar Gefn Bryn y maen mawr a elwir Maen Arthur, ei gapfaen yn bedair troedfedd ar ddeg o hyd, y "
    "tybir ei enwi yn y trioedd yn un o’r tri gwaith mawr; y Ffynnon Sanctaidd ar Gefn Bryn, yr ymwelid â hi ar nosweithiau "
    "Sul yr haf, lle’r yfai pobl y dŵr a gollwng pin iddi."),
   _BHO + "pp75-85")

_c("f16b-lewis-pennant", _SL, "Pennant, or Pennant-Melangell", _LEWIS,
   ("Pennant, ‘the head of the brook’, near the source of the Tanat, which falls into the Vyrnwy near Llanymynech; 795 "
    "people and 5,000 acres; the village only the church and four or five houses, in a valley enclosed by hills; below the "
    "church the vale divides about Moel Dimmor, with a torrent falling down each precipice; Iorwerth Drwyndwn, eldest son of "
    "Owain Gwynedd, fled here for shelter, and died not far away at Bwlch Croes Iorwerth; the church walls three feet thick, "
    "Norman capitals built upside down into the south wall; the carved woodwork of the saint’s story in front of the west "
    "gallery; two worn effigies in the churchyard, by local tradition Iorwerth and Melangell, the male figure perhaps of the "
    "thirteenth century.",
    "Pennant, ‘pen y nant’, ger tarddiad afon Tanat, sy’n llifo i’r Efyrnwy ger Llanymynech; 795 o bobl a 5,000 o erwau; nid "
    "oedd y pentref ond yr eglwys a phedwar neu bump o dai, mewn cwm a gaeid gan fryniau; islaw’r eglwys rhennir y cwm o "
    "boptu Moel Dimmor, gyda llifeiriant yn disgyn dros bob clogwyn; ffodd Iorwerth Drwyndwn, mab hynaf Owain Gwynedd, yma "
    "am loches, a bu farw heb fod ymhell, ym Mwlch Croes Iorwerth; muriau’r eglwys yn dair troedfedd o drwch, a chapanau "
    "Normanaidd wedi’u gosod â’u pen i lawr yn y mur deheuol; y gwaith pren cerfiedig o stori’r santes o flaen yr oriel "
    "orllewinol; dwy ddelw treuliedig yn y fynwent, yn ôl traddodiad lleol Iorwerth a Melangell, a’r ffigur gwrywaidd o’r "
    "drydedd ganrif ar ddeg efallai."),
   _BHO + "pp308-318")

_c("f16b-cadw-melangell", ("Cadw", "Cadw"), "Church of St Melangell, Pennant Melangell (listed building 7634)",
   ("Cadw, full report for listed buildings", "Cadw, adroddiad llawn ar adeiladau rhestredig"),
   ("A tower and belfry probably added in the seventeenth century; a stone of about 1635 records the rebuilding of the north "
    "wall; the porch dated 1737; the cell-y-bedd of 1751, entered from the churchyard, used as a vestry until the 1830s and "
    "as a schoolroom until the village school at Llangynog replaced it shortly after 1870; the nave roof and the screen of "
    "the fifteenth century; Glynne visited in 1848; restored in 1876–7 by Benjamin Lay of Welshpool, with the tower rebuilt; "
    "in 1951 the cell-y-bedd was refloored and the foundations of the earlier apse found; in 1989–92, after threats of "
    "demolition, a programme of research and restoration costing £130,000, reordered by R. B. Heaton, with a small apse in "
    "place of the cell-y-bedd, the screen moved west, a bronze Corpus Christi by Katherine Fuller, and the shrine rebuilt in "
    "the centre of the chancel.",
    "Tŵr a chlochdy a ychwanegwyd yn yr ail ganrif ar bymtheg, mae’n debyg; carreg o tua 1635 yn cofnodi ailgodi’r mur "
    "gogleddol; dyddiad 1737 ar y porth; cell-y-bedd 1751, a’i drws o’r fynwent, yn festri hyd y 1830au ac yn ystafell "
    "ysgol nes i ysgol y pentref yn Llangynog gymryd ei lle yn fuan wedi 1870; to corff yr eglwys a’r sgrin o’r bymthegfed "
    "ganrif; ymwelodd Glynne yn 1848; adferwyd yn 1876–7 gan Benjamin Lay o’r Trallwng, gan ailgodi’r tŵr; yn 1951 rhoddwyd "
    "llawr newydd yn y gell-y-bedd a chafwyd sylfeini’r gangell gron gynharach; yn 1989–92, wedi bygythiad i’w dymchwel, "
    "rhaglen ymchwil ac adfer a gostiodd £130,000, ac ad-drefnu gan R. B. Heaton, gyda changell gron fechan yn lle’r "
    "gell-y-bedd, symud y sgrin tua’r gorllewin, Corpus Christi efydd gan Katherine Fuller, ac ailgodi’r gysegrfa yng "
    "nghanol y gangell."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=7634")

_c("f16b-dwb-rdavies", _DW, "Davies, Richard (1501?–1581), bishop and biblical translator", _DWB,
   ("Son of Dafydd ap Gronw, curate of Gyffin, and Jonet; New Inn Hall, Oxford, M.A. 1530 and B.D. 1536; rector of Maids "
    "Moreton 1549 and vicar of Burnham 1550; married Dorothy Woodforde; deprived under Mary, in exile at Frankfurt "
    "1555–58; headed a royal commission for Hereford, Worcester and the Welsh dioceses in 1559; bishop of St Asaph, "
    "consecrated 21 January 1560; bishop of St Davids from 1561; a member of the Council of the Marches; to speed the "
    "translation after the Act of 1563 he invited Salesbury to Abergwili; their Prayer Book (Lliver gweddi Gyffredin) and "
    "New Testament (Testament Newydd ein Arglwydd Iesu Christ) of 1567; the Prayer Book usually attributed to Davies, but "
    "its style much more Salesbury’s; Davies wrote the Epistol at y Cembru and translated 1 Timothy and Hebrews to 2 Peter; "
    "their promised Old Testament was never completed, but he left manuscript proof of further work on the New Testament; "
    "died 7 November 1581.",
    "Mab Dafydd ap Gronw, curad Gyffin, a Jonet; New Inn Hall, Rhydychen, M.A. 1530 a B.D. 1536; rheithor Maids Moreton "
    "1549 a ficer Burnham 1550; priododd Dorothy Woodforde; ei ddifreinio dan Mari, yn alltud yn Frankfurt 1555–58; yn "
    "bennaeth comisiwn brenhinol i Henffordd, Caerwrangon a’r esgobaethau Cymreig yn 1559; esgob Llanelwy, ei gysegru 21 "
    "Ionawr 1560; esgob Tyddewi o 1561; aelod o Gyngor y Mers; i hwyluso’r cyfieithu wedi Deddf 1563 gwahoddodd Salesbury i "
    "Abergwili; eu Llyfr Gweddi (Lliver gweddi Gyffredin) a’u Testament Newydd (Testament Newydd ein Arglwydd Iesu Christ) "
    "yn 1567; priodolir y Llyfr Gweddi fel rheol i Davies, ond mae ei arddull yn llawer mwy nodweddiadol o Salesbury; "
    "ysgrifennodd Davies yr Epistol at y Cembru a chyfieithu 1 Timotheus a’r Hebreaid hyd 2 Pedr; ni orffennwyd yr Hen "
    "Destament a addawsant, ond gadawodd brawf mewn llawysgrif o waith pellach ar y Testament Newydd; bu farw 7 Tachwedd 1581."),
   "https://biography.wales/article/s-DAVI-RIC-1501")

_c("f16b-lewis-loughor", _SL, "Loughor, or Castell-Llychwr", _LEWIS,
   ("‘The fortification on the Llychwr’; a coin of Trajan found in the river bed about 200 yards west of the town; the Roman "
    "road from Nidus at Neath passed westward through the town, near a place called Câdle, ‘the field of battle’; the river "
    "fordable for two hours either side of low water; an Act for a bridge and a turnpike road to Carmarthen; the South Wales "
    "railway in progress; coal veins worked to between twenty and forty fathoms; chemical and zinc works formerly; the Spytty "
    "copper works across the river re-opened; the river below the bridge called Burry River, navigable at high tide for "
    "vessels of 200 tons, with eleven to fourteen feet of water at the wharfs at spring tides; trade chiefly with Ireland, "
    "Devon and Cornwall and France; fairs on the first Monday in June and 10 October; a borough by prescription, governed "
    "by a steward, portreeve, recorder, twelve aldermen and burgesses, with two serjeants-at-mace, a layer-keeper, an "
    "ale-taster and two haywards; the steward and recorder appointed by the Duke of Beaufort; the portreeve chosen each "
    "Michaelmas and able to act as a magistrate; once a contributory borough with Cardiff, and from 1832 in the Swansea "
    "district of boroughs with Aberavon, Kenfig and Neath.",
    "‘Y gaer ar y Llwchwr’; cafwyd darn arian o oes Trajan yng ngwely’r afon tua 200 llath i’r gorllewin o’r dref; âi’r ffordd "
    "Rufeinig o Nidum yng Nghastell-nedd tua’r gorllewin drwy’r dref, ger lle a elwir Câdle, ‘maes y frwydr’; gellid rhydio’r "
    "afon am ddwy awr bob ochr i’r distyll; Deddf i godi pont a ffordd dyrpeg i Gaerfyrddin; rheilffordd De Cymru ar y gweill; "
    "gweithid gwythiennau glo hyd ddyfnder o ugain i ddeugain gwryd; gweithfeydd cemegol a sinc gynt; ailagorwyd gwaith copr "
    "yr Ysbyty dros yr afon; gelwid yr afon islaw’r bont yn Burry River, yn fordwyol ar benllanw i longau o 200 tunnell, gydag "
    "unarddeg i bedair troedfedd ar ddeg o ddŵr wrth y glanfeydd ar orllanw; masnach yn bennaf ag Iwerddon, Dyfnaint a Chernyw "
    "a Ffrainc; ffeiriau ar y Llun cyntaf o Fehefin a 10 Hydref; bwrdeistref drwy arfer, dan stiward, porthfaer, cofiadur, "
    "deuddeg henadur a bwrdeisiaid, gyda dau sarsiant byrllysg, ceidwad y lloc, profwr cwrw a dau feili’r caeau; penodid y "
    "stiward a’r cofiadur gan Ddug Beaufort; dewisid y porthfaer bob Gŵyl Fihangel a gallai weithredu fel ynad; bu’n "
    "fwrdeistref gyfrannol gyda Chaerdydd, ac o 1832 yn rhan o ddosbarth bwrdeistrefi Abertawe gydag Aberafan, Cynffig a "
    "Chastell-nedd."),
   _BHO + "pp172-179")

_c("f16b-crew-abse", ("Hughes, CREW", "Hughes, CREW"), "Dannie Abse, Welsh Retrospective (Seren): resources for teachers",
   ("Dr Daniel Hughes, CREW, Swansea University, for the WJEC A level", "Dr Daniel Hughes, CREW, Prifysgol Abertawe, ar gyfer Safon Uwch CBAC"),
   ("In 1943 Abse moved to London to study at Westminster Hospital Medical School and King’s College; in 1944 he met "
    "Edmund Blunden after a lecture and Blunden praised his poems; his father said ‘I don’t care if he’s Homer. He’s got to "
    "earn a living’; he lived at 38 Aberdare Gardens, Swiss Cottage, volunteered as a firefighter and played football for "
    "King’s; Hutchinson accepted After Every Green Thing in June 1946, its title from the Book of Job; Poems, Golders Green "
    "was the Poetry Book Society Choice of 1962, judged by Ted Hughes and Anthony Thwaite; in 1972 he bought a second home at "
    "Ogmore-by-Sea; writer-in-residence and Senior Fellow in the Humanities at Princeton, 1973–74; White Coat, Purple Coat "
    "(1989), its title from his two professions, and his view that medicine and poetry both need precision; Welsh "
    "Retrospective (1997); the Second Flowering of Welsh writing in English, with Gillian Clarke, Tony Curtis, John Tripp, "
    "John Ormond, Sally Roberts Jones and Tony Conran, several of whom spent years in London; ‘The Game’, a poem of the "
    "Bluebirds at Ninian Park, opening ‘Follow to where the turnstiles click’.",
    "Yn 1943 symudodd Abse i Lundain i astudio yn Ysgol Feddygol Ysbyty Westminster a Choleg y Brenin; yn 1944 cyfarfu ag "
    "Edmund Blunden wedi darlith a chanmolodd Blunden ei gerddi; meddai ei dad, ‘Does dim ots gen i os yw e’n Homer. Rhaid "
    "iddo ennill bywoliaeth’; bu’n byw yn 38 Aberdare Gardens, Swiss Cottage, yn ddyn tân gwirfoddol ac yn chwarae pêl-droed "
    "i Goleg y Brenin; derbyniodd Hutchinson After Every Green Thing ym Mehefin 1946, ei theitl o Lyfr Job; Poems, Golders "
    "Green oedd Dewis Cymdeithas y Llyfr Barddoniaeth yn 1962, a Ted Hughes ac Anthony Thwaite yn beirniadu; yn 1972 prynodd "
    "ail gartref yn Aberogwr; awdur preswyl ac Uwch Gymrawd yn y Dyniaethau yn Princeton, 1973–74; White Coat, Purple Coat "
    "(1989), ei theitl o’i ddwy alwedigaeth, a’i farn fod meddygaeth a barddoniaeth yn gofyn manylder; Welsh Retrospective "
    "(1997); yr Ail Flodeuo yn llên Saesneg Cymru, gyda Gillian Clarke, Tony Curtis, John Tripp, John Ormond, Sally Roberts "
    "Jones a Tony Conran, a threuliodd sawl un ohonynt flynyddoedd yn Llundain; ‘The Game’, cerdd am yr Adar Gleision ym "
    "Mharc Ninian, sy’n agor ‘Follow to where the turnstiles click’."),
   "https://iss-www-00.swansea.ac.uk/media/Dannie-Abse.pdf")


# ---------- Plaid Cymru founded ----------
ADD["event:Plaid Cymru founded"] = dict(
    en=[
        "## The Minister from Llanddulas",
        "The road that ran from Pwllheli to the Senedd began with the men of 1925, and with none more than the party’s first president. Lewis Valentine was born on 1 June 1893 at Llanddulas, the son of a quarryman who was a Baptist lay preacher, and the little congregation of Bethesda chapel in his village stayed his ideal of a spiritual community for the rest of his life.[[cite:f16b-dwb-valentine]]",
        "He went to Bangor in 1913 to study Semitic languages, and Cymraeg under John Morris-Jones, but the First World War broke into his studies. He joined the Royal Army Medical Corps in 1916, and he served on the front line in France until 23 October 1917, when he was gassed while treating the wounded at Passchendaele. His biographer writes that his nationalist and pacifist beliefs grew directly out of the war.[[cite:f16b-dwb-valentine]]",
        "Back at Bangor he took a first in Semitic languages in 1919, and in 1921 he became minister of Tabernacl chapel in Llandudno. There, in 1923, he began a monthly paper, Y Deyrnas, the Kingdom, and it was as the young minister of Llandudno that he came to the meetings in the Queen’s Café that gave birth to the party.[[cite:f16b-dwb-valentine]]",
        "## The Fire in Llŷn",
        "Valentine served the party again as vice-president from 1935 to 1938, and in those years he came to feel that the time had come to act for his principles. The government planned an RAF bombing school at Porth Neigwl in Llŷn, on the old Penyberth estate, and Valentine was the ‘Mr X’ who first brought the matter to the press.[[cite:f16b-dwb-valentine]]",
        "On 8 September 1936 he, Saunders Lewis and D. J. Williams set fire to the buildings of the bombing school. It was meant as a sign, to win a hearing for the cause of Wales, and it inspired many in the decades that followed. At Caernarfon in October 1936 Valentine and Saunders Lewis both spoke at their trial, and the party printed their speeches as a pamphlet.[[cite:f16b-dwb-valentine]]",
        "The jury there could not agree, so the case was moved to the Old Bailey in London, where the three were given nine months. They served them in Wormwood Scrubs from 20 January to 26 August 1937, and Valentine later wrote of those months in Y Ddraig Goch, with humour and with sympathy for his fellow prisoners. His chapel stood by him the whole time, and welcomed him back to his pulpit.[[cite:f16b-dwb-valentine]]",
        "## A Prayer for Wales",
        "In 1947 Valentine moved from Llandudno to Penuel chapel in Rhosllannerchrugog, the mining village near Wrexham, and he served there until he retired in 1970. From 1951 to 1975 he edited the Baptists’ national quarterly, Seren Gomer, and reviewed more than nine hundred books in its pages.[[cite:f16b-dwb-valentine]]",
        "His best-known words are a hymn, ‘Gweddi dros Gymru’, a prayer for Wales, first printed in Seren Gomer in 1962 and sung to Sibelius’s tune Finlandia. It has become a kind of second national anthem. In the same year, stirred by Saunders Lewis’s radio lecture on the fate of the language, he told his denomination that the great call on the Cymraeg-speaking Christians of Wales was to save the language. He died at Llandrillo-yn-Rhos on 5 March 1986.[[cite:f16b-dwb-valentine]]",
        "## From Six to a Nation",
        "So the life of the first president runs beside the life of the party. The six who met at Pwllheli in 1925, the 609 who voted for Valentine in 1929 and the three who stood trial in 1936 each carried the cause of Wales a step further, until the party born at an Eisteddfod came to lead the government of Wales.[[cite:f16b-dwb-valentine]]",
    ],
    cy=[
        "## Y gweinidog o Landdulas",
        "Dechreuodd y ffordd o Bwllheli i’r Senedd gyda gwŷr 1925, a chyda neb yn fwy na llywydd cyntaf y blaid. Ganwyd Lewis Valentine ar 1 Mehefin 1893 yn Llanddulas, yn fab i chwarelwr a oedd yn bregethwr cynorthwyol gyda’r Bedyddwyr, a chynulleidfa fach capel Bethesda yn ei bentref fu ei ddelfryd o gymdeithas ysbrydol weddill ei oes.[[cite:f16b-dwb-valentine]]",
        "Aeth i Fangor yn 1913 i astudio ieithoedd Semitaidd, a’r Gymraeg dan John Morris-Jones, ond torrodd y Rhyfel Byd Cyntaf ar draws ei astudiaethau. Ymunodd â’r Royal Army Medical Corps yn 1916, a gwasanaethodd ar y rheng flaen yn Ffrainc hyd 23 Hydref 1917, pan gafodd ei nwyo wrth ymgeleddu’r clwyfedigion yn Passchendaele. Dywed ei gofiannydd fod ei gredoau cenedlaethol a heddychol wedi tyfu’n uniongyrchol o’r rhyfel.[[cite:f16b-dwb-valentine]]",
        "Yn ôl ym Mangor enillodd radd dosbarth cyntaf mewn ieithoedd Semitaidd yn 1919, ac yn 1921 daeth yn weinidog capel y Tabernacl yn Llandudno. Yno, yn 1923, dechreuodd bapur misol, Y Deyrnas, ac fel gweinidog ifanc Llandudno y daeth i’r cyfarfodydd yng Nghaffi’r Queen’s a esgorodd ar y blaid.[[cite:f16b-dwb-valentine]]",
        "## Y tân yn Llŷn",
        "Bu Valentine yn is-lywydd y blaid o 1935 hyd 1938, ac yn y blynyddoedd hynny daeth i deimlo bod yr amser wedi dod i weithredu dros ei egwyddorion. Bwriadai’r llywodraeth godi ysgol fomio’r Awyrlu ym Mhorth Neigwl yn Llŷn, ar hen ystad Penyberth, a Valentine oedd y ‘Mr X’ a ddaeth â’r mater gyntaf i sylw’r wasg.[[cite:f16b-dwb-valentine]]",
        "Ar 8 Medi 1936 rhoddodd ef, Saunders Lewis a D. J. Williams adeiladau’r ysgol fomio ar dân. Arwydd ydoedd, i ennill gwrandawiad i achos Cymru, ac fe ysbrydolodd lawer yn y degawdau a ddilynodd. Yng Nghaernarfon ym mis Hydref 1936 siaradodd Valentine a Saunders Lewis ill dau yn eu prawf, ac argraffodd y blaid eu hareithiau yn bamffled.[[cite:f16b-dwb-valentine]]",
        "Methodd y rheithgor yno â chytuno, felly symudwyd yr achos i’r Old Bailey yn Llundain, lle cafodd y tri naw mis. Treuliasant hwy yn Wormwood Scrubs o 20 Ionawr hyd 26 Awst 1937, ac ysgrifennodd Valentine wedyn am y misoedd hynny yn Y Ddraig Goch, gyda hiwmor a chydymdeimlad â’i gyd-garcharorion. Safodd ei gapel yn driw iddo drwy’r cyfan, a’i groesawu’n ôl i’w bulpud.[[cite:f16b-dwb-valentine]]",
        "## Gweddi dros Gymru",
        "Yn 1947 symudodd Valentine o Landudno i gapel Penuel yn Rhosllannerchrugog, y pentref glofaol ger Wrecsam, a gwasanaethodd yno nes ymddeol yn 1970. O 1951 hyd 1975 golygodd gylchgrawn chwarterol cenedlaethol y Bedyddwyr, Seren Gomer, gan adolygu dros naw cant o lyfrau ar ei dudalennau.[[cite:f16b-dwb-valentine]]",
        "Ei eiriau enwocaf yw emyn, ‘Gweddi dros Gymru’, a argraffwyd gyntaf yn Seren Gomer yn 1962 ac a genir ar dôn Sibelius, Finlandia. Daeth yn fath o ail anthem genedlaethol. Yr un flwyddyn, wedi’i gyffroi gan ddarlith radio Saunders Lewis ar dynged yr iaith, dywedodd wrth ei enwad mai galwad fawr Cristnogion Cymraeg Cymru oedd achub yr iaith. Bu farw yn Llandrillo-yn-Rhos ar 5 Mawrth 1986.[[cite:f16b-dwb-valentine]]",
        "## O chwech i genedl",
        "Felly mae bywyd y llywydd cyntaf yn rhedeg ochr yn ochr â bywyd y blaid. Cariodd y chwech a gyfarfu ym Mhwllheli yn 1925, y 609 a bleidleisiodd i Valentine yn 1929 a’r tri a safodd eu prawf yn 1936 achos Cymru gam ymhellach bob un, nes i’r blaid a aned mewn Eisteddfod ddod i arwain llywodraeth Cymru.[[cite:f16b-dwb-valentine]]",
    ],
)

# ---------- Henry Morton Stanley ----------
ADD["person:henry-morton-stanley"] = dict(
    en=[
        "## The Road from St Asaph",
        "The bronze figure at Denbigh looks out over the streets of his first years, and Stanley himself wrote of those years at length in his Autobiography. When he was about fifteen he left the workhouse at St Asaph, and for a time he worked as an assistant in a school at Brynford, near Holywell, where a cousin of his was master. He also lived for a short while at Tremeirchion, in the house of that cousin’s mother.[[cite:f16b-dwb-stanley]]",
        "From there he went to Liverpool and stayed with an aunt, before he shipped for New Orleans as a cabin boy. It was in America that he met the merchant whose name he took, and in the Civil War he served in the Confederate army and later in the American navy, before newspaper work opened the road to Africa.[[cite:f16b-dwb-stanley]]",
        "## Claimed by Wales",
        "The meeting with Livingstone made him famous almost overnight, and people on both sides of the Atlantic began to argue about where he came from. Stanley was then an American citizen, and some Americans claimed that he had been born in Missouri. The people of North Wales were sure that he was one of their own.[[cite:f16b-dwb-stanley]]",
        "Cadwalader Rowlands told his story, from his birth in 1841 to the finding of Livingstone in 1871, in a book published in London in 1872, and a life of him in Cymraeg, Hanes Bywyd Henry M. Stanley, was printed at Denbigh in 1890. In 1895 Thomas George, who called himself an old playmate, even claimed him for the south, as a boy of Cenarth in the Teifi valley, but Lady Stanley did not accept that claim.[[cite:f16b-dwb-stanley]]",
        "Stanley’s own Autobiography tells of his first sixteen years at Denbigh, St Asaph, Tremeirchion, Brynford and Liverpool, and of a visit that he paid to his mother soon after he came home from his first stay in America. The Dictionary of Welsh Biography, in a note of 2001, confirms his birth on 28 January 1841, and adds that the book by Cadwalader Rowlands is worth more than was once thought.[[cite:f16b-dwb-stanley]]",
        "## Lecturer and Writer",
        "Stanley went on travelling overseas almost to the end of his life, and he lectured often and widely, in Britain, Germany, America and Australia. Besides the books of his three great journeys he wrote The Congo and the Founding of its Free State in 1885, and My Early Travels and Adventures in America and Asia in 1895. For a short time, from 1895 to 1900, he sat in Parliament for North Lambeth, but parliamentary life held little appeal for him; his heart stayed with travel.[[cite:f16b-dwb-stanley]]",
        "After his death it was Lady Stanley, Dorothy Tennant of Cadoxton Lodge near Neath, who prepared The Autobiography of Sir Henry Morton Stanley for the press. It came out in 1909, and its title page lists the many honours that he had received from learned bodies around the world.[[cite:f16b-dwb-stanley]]",
        "## Resting at Pirbright",
        "He had hoped to lie in Westminster Abbey, near David Livingstone, the man whose name will always be joined with his own, but the dean did not grant it. So he was buried in the churchyard at Pirbright in Surrey, close to his last home, Furze Hill.[[cite:f16b-dwb-stanley]] Yet the boy from Denbigh had already won his place in the story of the world, and the town that once argued over him with America and with the south now keeps his statue at its heart.",
    ],
    cy=[
        "## Y ffordd o Lanelwy",
        "Mae’r ffigur efydd yn Ninbych yn edrych dros strydoedd ei flynyddoedd cyntaf, ac ysgrifennodd Stanley ei hun yn helaeth am y blynyddoedd hynny yn ei Hunangofiant. Pan oedd tua phymtheg oed gadawodd y wyrcws yn Llanelwy, a bu am gyfnod yn gynorthwywr mewn ysgol ym Mryn-ffordd, ger Treffynnon, lle’r oedd ei gefnder yn feistr. Bu hefyd yn byw am ychydig yn Nhremeirchion, yn nhŷ mam y cefnder hwnnw.[[cite:f16b-dwb-stanley]]",
        "Oddi yno aeth i Lerpwl ac aros gyda modryb, cyn hwylio i New Orleans yn fachgen caban. Yn America y cyfarfu â’r masnachwr y cymerodd ei enw, ac yn y Rhyfel Cartref bu ym myddin y Taleithiau Cydffederal ac yn ddiweddarach yn llynges America, cyn i waith papur newydd agor y ffordd i Affrica.[[cite:f16b-dwb-stanley]]",
        "## Hawlio Cymro",
        "Gwnaeth y cyfarfod â Livingstone ef yn enwog bron dros nos, a dechreuodd pobl ar ddwy ochr yr Iwerydd ddadlau o ble y daethai. Roedd Stanley yn ddinesydd Americanaidd bryd hynny, a honnai rhai Americanwyr iddo gael ei eni ym Missouri. Roedd pobl y Gogledd yn sicr mai un ohonynt hwy ydoedd.[[cite:f16b-dwb-stanley]]",
        "Adroddodd Cadwalader Rowlands ei hanes, o’i eni yn 1841 hyd ddod o hyd i Livingstone yn 1871, mewn llyfr a gyhoeddwyd yn Llundain yn 1872, ac argraffwyd hanes ei fywyd yn Gymraeg, Hanes Bywyd Henry M. Stanley, yn Ninbych yn 1890. Yn 1895 hawliodd Thomas George, a’i galwai ei hun yn hen gyfaill chwarae, ef hyd yn oed i’r De, yn fachgen o Genarth yn Nyffryn Teifi, ond ni dderbyniodd Lady Stanley yr honiad hwnnw.[[cite:f16b-dwb-stanley]]",
        "Mae Hunangofiant Stanley ei hun yn adrodd am ei un mlynedd ar bymtheg cyntaf yn Ninbych, Llanelwy, Tremeirchion, Bryn-ffordd a Lerpwl, ac am ymweliad a dalodd â’i fam yn fuan wedi iddo ddod adref o’i arhosiad cyntaf yn America. Mae’r Bywgraffiadur Cymreig, mewn nodyn yn 2001, yn cadarnhau iddo gael ei eni ar 28 Ionawr 1841, ac yn ychwanegu bod llyfr Cadwalader Rowlands yn werth mwy nag a dybiwyd unwaith.[[cite:f16b-dwb-stanley]]",
        "## Darlithydd ac awdur",
        "Daliodd Stanley i deithio dramor bron hyd ddiwedd ei oes, a darlithiodd yn aml ac yn eang, ym Mhrydain, yr Almaen, America ac Awstralia. Heblaw llyfrau ei dair taith fawr ysgrifennodd The Congo and the Founding of its Free State yn 1885, a My Early Travels and Adventures in America and Asia yn 1895. Am gyfnod byr, o 1895 hyd 1900, bu’n aelod seneddol dros Ogledd Lambeth, ond ni chafodd fawr o flas ar fywyd y Senedd; gyda theithio yr arhosodd ei galon.[[cite:f16b-dwb-stanley]]",
        "Wedi ei farw Lady Stanley, Dorothy Tennant o Cadoxton Lodge ger Castell-nedd, a baratôdd The Autobiography of Sir Henry Morton Stanley i’r wasg. Daeth allan yn 1909, ac mae ei wynebddalen yn rhestru’r anrhydeddau lu a gafodd gan gymdeithasau dysgedig ledled y byd.[[cite:f16b-dwb-stanley]]",
        "## Gorffwys yn Pirbright",
        "Gobeithiai gael gorwedd yn Abaty Westminster, ger David Livingstone, y gŵr y bydd ei enw ynghlwm wrth ei enw ef am byth, ond ni chaniataodd y deon hynny. Felly fe’i claddwyd ym mynwent Pirbright yn Surrey, yn ymyl ei gartref olaf, Furze Hill.[[cite:f16b-dwb-stanley]] Eto roedd y bachgen o Ddinbych eisoes wedi ennill ei le yn hanes y byd, ac mae’r dref a fu unwaith yn dadlau drosto ag America ac â’r De yn cadw ei gerflun yn ei chalon heddiw.",
    ],
)

# ---------- Deganwy ----------
ADD["town:town-deganwy"] = dict(
    en=[
        "## The Seat of the Kings",
        "King John’s retreat was only one turn in a long struggle for the twin hills, and Samuel Lewis, writing in 1849, gathered the whole story from the old Welsh writers. The parish of Eglwys Rhos, he wrote, was famous as the home of the kings of North Wales from a very early time, and its royal palace of Deganwy, which the English called Gannock, stood on a hill about a mile west of the church, above the river Conwy.[[cite:f16b-lewis-eglwysrhos]]",
        "Some said that the castle was raised in 550 by Caswallon Lawhir, who made it his seat of government before he moved his court to Aberffraw in Môn, and left his son Maelgwn Gwynedd at Deganwy. The kings who came after Maelgwn lived either here or at Caer Seiont, beside the later Caernarfon, until, it is said, the city was struck by lightning in 810 and ceased to be a royal home. Even then the Cymry kept a fortress here, to guard the great rampart of Eryri.[[cite:f16b-lewis-eglwysrhos]]",
        "## Gruffudd ap Cynan Under the Castle",
        "In 1088 Robert of Rhuddlan, whose castle stood on the hill, had a large army camped beneath its walls. That year Gruffudd ap Cynan came into the Conwy with three ships, landed under the castle at high water, and drove off a great booty of men and cattle towards his ships.[[cite:f16b-lewis-eglwysrhos]]",
        "Robert came down from his fortress in anger with a single soldier, and with no armour but his shield. Gruffudd’s men filled his shield so full of darts that it fell from his arm, and they overcame him there on the shore and sailed away in triumph with their booty.[[cite:f16b-lewis-eglwysrhos]] It was a foretaste of the rising of 1094, when every Norman castle west of the Conwy fell to the men of Gwynedd.",
        "## Henry III’s Ten Weeks",
        "In 1245 Henry III came to the eastern bank of the Conwy and did not dare to cross into the mountains, while the Cymry watched him from every side. He set his army to raise the castle again, and for ten weeks his men worked and camped in the open field, in thin clothes and tents of linen, as the autumn turned cold and their food came only now and then by sea from Chester and Ireland.[[cite:f16b-lewis-eglwysrhos]]",
        "Night after night the Cymry struck at their camp and their foraging parties. When the king at last went home, he left a strong garrison behind him, but his army returned to England a wasted remnant.[[cite:f16b-lewis-eglwysrhos]]",
        "Lewis saw why both sides wanted the hill so badly. On the coast, it could be supplied by sea, and it commanded one of the chief passes into Eryri across the Conwy estuary. In 1257 Llywelyn ap Gruffudd laid siege to it, and Henry had to come again in person, kept alive there by a fleet of the Cinque Ports, until Llywelyn took the castle in the end and destroyed it for good.[[cite:f16b-lewis-eglwysrhos]]",
        "## The Parish of Eglwys Rhos",
        "In Lewis’s day the old parish around the hills was a quiet place of oak woods. Close by stood Bodysgallen, an ancient house of the Mostyn family looking out over Conwy, and Gloddaeth, another Mostyn house, whose great hall had been built in the reign of Elizabeth.[[cite:f16b-lewis-eglwysrhos]]",
        "From the high grounds of Gloddaeth the view took in the windings of the Conwy towards Llanrwst, the towers and walls of Conwy, and the mountains of Moel Siabod and the Carneddau, with the Great Orme on one side and Penmaen Mawr on the other.[[cite:f16b-lewis-eglwysrhos]] It is the same view that Maelgwn’s watchmen had from the twin hills, the one that made Deganwy the key of Gwynedd for a thousand years.",
    ],
    cy=[
        "## Llys y brenhinoedd",
        "Un tro yn unig mewn brwydr hir am y ddau fryn oedd encil y Brenin John, a chasglodd Samuel Lewis, yn ysgrifennu yn 1849, yr holl hanes gan yr hen awduron Cymraeg. Roedd plwyf Eglwys Rhos, meddai, yn enwog fel cartref brenhinoedd Gwynedd o’r cyfnod cynharaf, a’i lys brenhinol, Degannwy, a elwid yn Gannock gan y Saeson, yn sefyll ar fryn tua milltir i’r gorllewin o’r eglwys, uwchben afon Conwy.[[cite:f16b-lewis-eglwysrhos]]",
        "Dywedai rhai i’r castell gael ei godi yn 550 gan Gaswallon Lawhir, a’i gwnaeth yn sedd ei lywodraeth cyn symud ei lys i Aberffraw ym Môn, gan adael ei fab Maelgwn Gwynedd yn Negannwy. Bu’r brenhinoedd a ddaeth ar ôl Maelgwn yn byw naill ai yma neu yng Nghaer Seiont, ger Caernarfon ddiweddarach, nes, meddir, i fellten daro’r ddinas yn 810, ac iddi beidio â bod yn gartref brenhinol. Hyd yn oed wedyn cadwai’r Cymry gaer yma, i warchod mur mawr Eryri.[[cite:f16b-lewis-eglwysrhos]]",
        "## Gruffudd ap Cynan dan y castell",
        "Yn 1088 roedd gan Robert o Ruddlan, a’i gastell ar y bryn, fyddin fawr yn gwersyllu dan ei furiau. Y flwyddyn honno daeth Gruffudd ap Cynan i’r Gonwy gyda thair llong, glanio dan y castell ar benllanw, a gyrru ysbail fawr o ddynion a gwartheg tua’i longau.[[cite:f16b-lewis-eglwysrhos]]",
        "Daeth Robert i lawr o’i gaer yn ei ddicter gydag un milwr yn unig, a heb arfwisg ond ei darian. Llanwodd gwŷr Gruffudd ei darian mor llawn o bicellau nes iddi syrthio o’i fraich, a’i drechu yno ar y lan, a hwylio ymaith yn fuddugoliaethus gyda’u hysbail.[[cite:f16b-lewis-eglwysrhos]] Rhagflas ydoedd o wrthryfel 1094, pan syrthiodd pob castell Normanaidd i’r gorllewin o’r Gonwy i wŷr Gwynedd.",
        "## Deg wythnos Harri III",
        "Yn 1245 daeth Harri III i lan ddwyreiniol y Gonwy ac ni feiddiai groesi i’r mynyddoedd, a’r Cymry yn ei wylio o bob tu. Rhoddodd ei fyddin ar waith i godi’r castell eto, ac am ddeg wythnos bu ei wŷr yn gweithio ac yn gwersyllu yn y maes agored, mewn dillad tenau a phebyll lliain, wrth i’r hydref oeri ac i’w bwyd ddod yn achlysurol yn unig dros y môr o Gaer ac Iwerddon.[[cite:f16b-lewis-eglwysrhos]]",
        "Nos ar ôl nos trawai’r Cymry at eu gwersyll a’u minteioedd chwilota. Pan aeth y brenin adref o’r diwedd, gadawodd gadarnle cryf ar ei ôl, ond gweddillion blinedig oedd ei fyddin a ddychwelodd i Loegr.[[cite:f16b-lewis-eglwysrhos]]",
        "Gwelai Lewis pam yr oedd y ddwy ochr mor awyddus am y bryn. Ar y glannau, gellid ei gyflenwi dros y môr, ac roedd yn rheoli un o brif fylchau Eryri ar draws aber y Gonwy. Yn 1257 gwarchaeodd Llywelyn ap Gruffudd arno, a bu’n rhaid i Harri ddod eto ei hun, a’i gadw’n fyw yno gan lynges y Cinque Ports, nes i Lywelyn gipio’r castell yn y diwedd a’i ddinistrio am byth.[[cite:f16b-lewis-eglwysrhos]]",
        "## Plwyf Eglwys Rhos",
        "Yn nyddiau Lewis roedd yr hen blwyf o amgylch y bryniau yn lle tawel o goed derw. Gerllaw safai Bodysgallen, hen dŷ teulu Mostyn yn edrych dros Gonwy, a Gloddaeth, tŷ arall i’r Mostyniaid, a godwyd ei neuadd fawr yn oes Elisabeth.[[cite:f16b-lewis-eglwysrhos]]",
        "O diroedd uchel Gloddaeth gwelid troeon y Gonwy tua Llanrwst, tyrau a muriau Conwy, a mynyddoedd Moel Siabod a’r Carneddau, gyda’r Gogarth ar un ochr a Phenmaen-mawr ar y llall.[[cite:f16b-lewis-eglwysrhos]] Dyma’r un olygfa a gâi gwylwyr Maelgwn o’r ddau fryn, yr olygfa a wnaeth Ddegannwy yn allwedd Gwynedd am fil o flynyddoedd.",
    ],
)

# ---------- Karl Jenkins ----------
ADD["person:karl-jenkins"] = dict(
    en=[
        "## Over the Stone",
        "From Gowerton and Penclawdd his music went out to the world, and in the years after The Armed Man it was asked for by royalty and by the great orchestras. In 2002 the Prince of Wales commissioned from him a double harp concerto, Over the Stone, for the Royal Harpist Catrin Finch and for Elinor Bennett, with the BBC National Orchestra of Wales.[[cite:f16b-cfm-jenkins]]",
        "The London Symphony Orchestra commissioned his concertante Quirk for its centenary season, and it was first played in February 2005 under Sir Colin Davis. He also wrote for Bryn Terfel, Dame Kiri Te Kanawa and Dame Evelyn Glennie, and scored a film for Kiefer Sutherland.[[cite:f16b-cfm-jenkins,f16b-gov-jenkins]]",
        "His early music for advertising had been just as wide, with credits for Levi’s, British Airways, Renault, Volvo and Pepsi. Classic FM notes, though, that it is for his concert works that he has won the praise of the critics, and his music is published by Boosey & Hawkes.[[cite:f16b-cfm-jenkins]]",
        "## The Most Performed Living Composer",
        "By the second decade of this century the boy from Penclawdd had become, by one measure, the most performed living composer anywhere. A world-wide survey in 2011 found that no living composer was played more often, and The Armed Man alone had then been performed more than 1,700 times since its first performance at the millennium, among them a performance in New York on the tenth anniversary of 11 September.[[cite:f16b-gov-jenkins]]",
        "His recordings have won seventeen gold and platinum discs, several of them reaching number one in the classical chart. Since 2004 he has been the highest placed living composer in the Classic FM Hall of Fame every year, and in 2015 the station confirmed him as the most popular living composer in its Ultimate Hall of Fame.[[cite:f16b-gov-jenkins,f16b-cfm-jenkins]]",
        "He was a castaway on Desert Island Discs, and Melvyn Bragg gave him a programme of the South Bank Show. His recordings of these years include the Requiem, the Stabat Mater, the Gloria, the Te Deum and The Peacemakers, as well as Quirk, each of them a work for the concert hall that found its way onto record.[[cite:f16b-gov-jenkins]]",
        "## Honours at Home and Abroad",
        "Honours came from far and wide. He holds fellowships, doctorates and professorships at five universities and conservatoires, and the Royal Academy of Music, where he once studied, has named a room after him. He was given the Freedom of the City of London, and the St David’s Society of the State of New York gave him its Hopkins Medal.[[cite:f16b-gov-jenkins]]",
        "The President of Hungary made him a Knight’s Cross of the Order of Merit, and Classic FM gave him its Red f award for outstanding service to classical music. He was made a CBE in 2010, five years before his knighthood, which was given ‘for services to composing and crossing musical genres’.[[cite:f16b-gov-jenkins,f16b-cfm-jenkins]]",
        "## Giving Back",
        "He has always remembered where he began. He is president of the Friends of the National Youth Orchestra of Wales, the orchestra in which he once played the oboe as a Gowerton schoolboy, and in 2014 he set up The Arts Club Karl Jenkins Award to help young musicians who are just starting out in their working careers.[[cite:f16b-gov-jenkins]] In 2017 he was nominated for the Culture award of the St David Awards, Wales’s own honours, a tribute from his own nation to the cockle village’s most famous son.[[cite:f16b-gov-jenkins]]",
    ],
    cy=[
        "## Over the Stone",
        "O Dre-gŵyr a Phenclawdd aeth ei gerddoriaeth allan i’r byd, ac yn y blynyddoedd wedi The Armed Man fe’i ceisiwyd gan y teulu brenhinol a chan y cerddorfeydd mawr. Yn 2002 comisiynodd Tywysog Cymru goncerto i ddwy delyn ganddo, Over the Stone, i’r Delynores Frenhinol Catrin Finch ac i Elinor Bennett, gyda Cherddorfa Genedlaethol Gymreig y BBC.[[cite:f16b-cfm-jenkins]]",
        "Comisiynodd Cerddorfa Symffoni Llundain ei waith concertante Quirk ar gyfer blwyddyn ei chanmlwyddiant, ac fe’i chwaraewyd gyntaf ym mis Chwefror 2005 dan Syr Colin Davis. Ysgrifennodd hefyd i Bryn Terfel, y Fonesig Kiri Te Kanawa a’r Fonesig Evelyn Glennie, a chyfansoddi sgôr ffilm i Kiefer Sutherland.[[cite:f16b-cfm-jenkins,f16b-gov-jenkins]]",
        "Roedd ei gerddoriaeth gynnar i hysbysebion yr un mor eang, gyda gwaith i Levi’s, British Airways, Renault, Volvo a Pepsi. Noda Classic FM, serch hynny, mai am ei weithiau cyngerdd y cafodd glod y beirniaid, a chyhoeddir ei gerddoriaeth gan Boosey & Hawkes.[[cite:f16b-cfm-jenkins]]",
        "## Y cyfansoddwr byw a berfformir amlaf",
        "Erbyn ail ddegawd y ganrif hon roedd y bachgen o Benclawdd, yn ôl un mesur, wedi dod yn gyfansoddwr byw a berfformir amlaf yn unman. Canfu arolwg byd-eang yn 2011 nad oedd yr un cyfansoddwr byw yn cael ei chwarae’n amlach, ac roedd The Armed Man ar ei phen ei hun wedi’i pherfformio dros 1,700 o weithiau erbyn hynny ers ei pherfformiad cyntaf adeg y mileniwm, yn eu plith berfformiad yn Efrog Newydd ar ddegfed pen-blwydd 11 Medi.[[cite:f16b-gov-jenkins]]",
        "Mae ei recordiau wedi ennill dau ar bymtheg o ddisgiau aur a phlatinwm, a sawl un wedi cyrraedd rhif un yn y siart glasurol. Er 2004 ef fu’r cyfansoddwr byw uchaf yn Oriel Anfarwolion Classic FM bob blwyddyn, ac yn 2015 cadarnhaodd yr orsaf mai ef oedd y cyfansoddwr byw mwyaf poblogaidd yn ei Horiel Anfarwolion Eithaf.[[cite:f16b-gov-jenkins,f16b-cfm-jenkins]]",
        "Bu’n westai ar ynys bellennig Desert Island Discs, a rhoddodd Melvyn Bragg raglen gyfan o’r South Bank Show iddo. Ymhlith ei recordiau o’r blynyddoedd hyn mae’r Requiem, y Stabat Mater, y Gloria, y Te Deum a The Peacemakers, yn ogystal â Quirk, pob un yn waith i’r neuadd gyngerdd a gafodd ei le ar record.[[cite:f16b-gov-jenkins]]",
        "## Anrhydeddau gartref a thramor",
        "Daeth anrhydeddau o bell ac agos. Mae ganddo gymrodoriaethau, doethuriaethau a chadeiriau athro mewn pum prifysgol a choleg cerdd, ac mae’r Academi Gerdd Frenhinol, lle bu’n astudio unwaith, wedi enwi ystafell ar ei ôl. Cafodd Ryddid Dinas Llundain, a rhoddodd Cymdeithas Dewi Sant Talaith Efrog Newydd ei Medal Hopkins iddo.[[cite:f16b-gov-jenkins]]",
        "Gwnaeth Arlywydd Hwngari ef yn Farchog Croes Urdd Teilyngdod, a rhoddodd Classic FM ei gwobr Red f iddo am wasanaeth eithriadol i gerddoriaeth glasurol. Fe’i gwnaed yn CBE yn 2010, bum mlynedd cyn ei urddo’n farchog, a hynny am wasanaeth i gyfansoddi ac i bontio genres cerddorol.[[cite:f16b-gov-jenkins,f16b-cfm-jenkins]]",
        "## Rhoi yn ôl",
        "Mae wedi cofio erioed o ble y dechreuodd. Mae’n llywydd Cyfeillion Cerddorfa Genedlaethol Ieuenctid Cymru, y gerddorfa y bu’n canu’r obo ynddi yn fachgen ysgol yn Nhre-gŵyr, ac yn 2014 sefydlodd wobr The Arts Club Karl Jenkins i helpu cerddorion ifanc ar ddechrau eu gyrfa.[[cite:f16b-gov-jenkins]] Yn 2017 fe’i henwebwyd ar gyfer gwobr Diwylliant Gwobrau Dewi Sant, anrhydeddau Cymru ei hun, teyrnged gan ei genedl i fab enwocaf pentref y cocos.[[cite:f16b-gov-jenkins]]",
    ],
)

# ---------- Penmaenmawr ----------
ADD["town:town-penmaenmawr"] = dict(
    en=[
        "## A Parish Shut In by Its Headlands",
        "The quarry town of Bonc Jolly and the inclines grew from a parish that had long been small and hard to reach. Before the last quarter of the eighteenth century Dwygyfylchi was a poor country parish of scattered farms and smallholdings; the church visitation returns of 1749 count thirty-six families, about 180 people, and the chief landowners were the Coytmor family of Ty Mawr.[[cite:f16b-pcw-dwygyfylchi]]",
        "The two headlands of Penmaen Bach and Penmaen Mawr stood across the coast road like walls. Travellers had to go along the sand when the tide was out, or climb the hills behind them, and Penmaen Mawr was known even to London society, where those facing the road to Dublin by Chester and Holyhead trembled at the thought of its narrow track above the sea.[[cite:f16b-pcw-dwygyfylchi]]",
        "## Turnpikes, Inns and Telford’s Road",
        "Change came with the turnpikes. In 1769 the Caernarvonshire Turnpike Trust was set up to mend the road from Llanrwst to Bangor by Conwy, and it chose the Sychnant Pass to avoid Penmaen Bach. It also cut a narrow road along the edge of Penyclip, with a wall to keep travellers from falling into the sea.[[cite:f16b-pcw-dwygyfylchi]]",
        "Coach travel was hard on man and beast, so a village grew up at the foot of the Sychnant Pass, at Capelulo, with inns called the Red Lion, the Cross Keys and the Horseshoe. At the western end of the parish two more inns, the Jolly Herring and the Pickled Herring, stood at the foot of the climb to Penyclip. Around this time the Coytmor estate was sold to the Smith family of Burnhall in County Durham, who built Pendyffryn Hall.[[cite:f16b-pcw-dwygyfylchi]]",
        "In the 1820s Thomas Telford carried a new road round the lower edge of Penmaen Bach and improved the road at Penmaen Mawr. After 1826 or 1827 few travellers used the Sychnant road, and Capelulo declined: the Cross Keys and the Red Lion closed, and a new inn, the Ship, was built where Telford’s road met the old track at Glanrafon.[[cite:f16b-pcw-dwygyfylchi]]",
        "## Stone by Sea",
        "The quarries began in a small way. Pebbles from the beach had long been carried off to pave the streets of the growing towns of Cheshire and Lancashire, and local men began to shape rough blocks from the scree of Penmaen Mawr and Graiglwyd and to sell them to the captains of trading ships, who did not want to sail back to Merseyside empty.[[cite:f16b-pcw-dwygyfylchi]]",
        "Two businessmen of Runcorn saw the worth of the stone and came to see where it came from, and within a few months quarrying began on the slopes of Penmaen Mawr, with the stone carried away by sea rather than by road. Others soon opened workings at Graiglwyd. The quarrymen and their families needed homes, and a new village grew up below the quarries at Penmaenan, with terraced cottages along Telford’s road, which became its High Street, and then shops, chapels and a school up the steep slope.[[cite:f16b-pcw-dwygyfylchi]]",
        "## Gladstone’s Resort",
        "The railway came after 1847, and the station opened in 1849 on a narrow strip near the shore. It was named Penmaenmawr after the famous mountain, because Dwygyfylchi was thought too hard for visitors to say, and so the resort of Penmaenmawr was born.[[cite:f16b-pcw-dwygyfylchi]]",
        "Visitors were slow to come at first, but trade picked up quickly with the frequent visits of W. E. Gladstone after 1855. He and his family stayed at Plas Mariandir, later Bryn Hedd, built by a Chester doctor, and doctors and clergy built large summer houses above the station. Local quarrymen put their savings into boarding houses, and the Darbishire family, who bought the Pendyffryn estate in the 1850s, did much to build up both the resort and the quarries.[[cite:f16b-pcw-dwygyfylchi]]",
        "By the mid-1890s the name of the new town had replaced the old name of the parish, and from 1895 Penmaenmawr had its own urban district council, while Dwygyfylchi came to mean the quiet country around the church of St Gwynan.[[cite:f16b-pcw-dwygyfylchi]] It was on that mountain, in those same years, that the great statesman carried an old woman’s basket to her door.",
    ],
    cy=[
        "## Plwyf a gaewyd gan ei bentiroedd",
        "Tyfodd tref chwarel Bonc Jolly a’r incleins o blwyf a fu’n fach ac yn anodd ei gyrraedd ers tro byd. Cyn chwarter olaf y ddeunawfed ganrif plwyf gwledig tlawd o ffermydd a thyddynnod gwasgaredig oedd Dwygyfylchi; mae adroddiadau ymweliad eglwysig 1749 yn cyfrif tri deg chwech o deuluoedd, tua 180 o bobl, a’r prif dirfeddianwyr oedd teulu Coytmor o’r Tŷ Mawr.[[cite:f16b-pcw-dwygyfylchi]]",
        "Safai dau bentir Penmaen Bach a Phenmaen-mawr ar draws ffordd yr arfordir fel muriau. Rhaid oedd i deithwyr fynd ar hyd y tywod ar drai, neu ddringo’r bryniau y tu ôl iddynt, ac roedd Penmaen-mawr yn hysbys hyd yn oed i gymdeithas Llundain, lle crynai’r rhai a wynebai’r ffordd i Ddulyn drwy Gaer a Chaergybi wrth feddwl am ei lwybr cul uwchben y môr.[[cite:f16b-pcw-dwygyfylchi]]",
        "## Tyrpegau, tafarnau a ffordd Telford",
        "Daeth newid gyda’r tyrpegau. Yn 1769 sefydlwyd Ymddiriedolaeth Dyrpeg Sir Gaernarfon i wella’r ffordd o Lanrwst i Fangor drwy Gonwy, a dewisodd fwlch Sychnant i osgoi Penmaen Bach. Torrodd hefyd ffordd gul ar hyd ymyl Penyclip, gyda wal i gadw teithwyr rhag syrthio i’r môr.[[cite:f16b-pcw-dwygyfylchi]]",
        "Roedd teithio mewn coets yn galed ar ddyn ac anifail, felly tyfodd pentref wrth droed bwlch Sychnant, yng Nghapelulo, gyda thafarnau o’r enw’r Red Lion, y Cross Keys a’r Horseshoe. Ym mhen gorllewinol y plwyf safai dwy dafarn arall, y Jolly Herring a’r Pickled Herring, wrth droed y dringo i Benyclip. Tua’r adeg hon gwerthwyd ystad Coytmor i deulu Smith o Burnhall yn Swydd Durham, a gododd Blas Pendyffryn.[[cite:f16b-pcw-dwygyfylchi]]",
        "Yn y 1820au aeth Thomas Telford â ffordd newydd o amgylch ymyl isaf Penmaen Bach a gwella’r ffordd ym Mhenmaen-mawr. Wedi 1826 neu 1827 ychydig o deithwyr a ddefnyddiai ffordd Sychnant, a dirywiodd Capelulo: caeodd y Cross Keys a’r Red Lion, a chodwyd tafarn newydd, y Ship, lle cyfarfu ffordd Telford â’r hen lwybr yng Nglanrafon.[[cite:f16b-pcw-dwygyfylchi]]",
        "## Cerrig dros y môr",
        "Dechreuodd y chwareli mewn ffordd fach. Ers tro cludid cerrig mân y traeth i balmantu strydoedd trefi tyfiannus Swydd Gaer a Swydd Gaerhirfryn, a dechreuodd dynion lleol naddu blociau garw o sgri Penmaen-mawr a’r Graiglwyd a’u gwerthu i gapteiniaid llongau masnach nad oeddent am hwylio’n ôl i lannau Merswy yn wag.[[cite:f16b-pcw-dwygyfylchi]]",
        "Gwelodd dau ddyn busnes o Runcorn werth y garreg a dod i weld o ble y deuai, ac o fewn ychydig fisoedd dechreuwyd chwarela ar lethrau Penmaen-mawr, a’r cerrig yn mynd ymaith ar y môr yn hytrach nag ar y ffordd. Agorodd eraill weithfeydd yn y Graiglwyd yn fuan. Roedd ar y chwarelwyr a’u teuluoedd angen cartrefi, a thyfodd pentref newydd islaw’r chwareli ym Mhenmaenan, gyda rhesi o fythynnod ar hyd ffordd Telford, a ddaeth yn Stryd Fawr iddo, ac yna siopau, capeli ac ysgol i fyny’r llethr serth.[[cite:f16b-pcw-dwygyfylchi]]",
        "## Cyrchfan Gladstone",
        "Daeth y rheilffordd wedi 1847, ac agorwyd yr orsaf yn 1849 ar lain gul ger y lan. Fe’i henwyd yn Benmaen-mawr ar ôl y mynydd enwog, gan y tybid bod Dwygyfylchi yn rhy anodd i ymwelwyr ei ddweud, ac felly y ganed cyrchfan Penmaen-mawr.[[cite:f16b-pcw-dwygyfylchi]]",
        "Araf y daeth ymwelwyr ar y dechrau, ond cyflymodd y fasnach gydag ymweliadau mynych W. E. Gladstone wedi 1855. Arhosai ef a’i deulu ym Mhlas Mariandir, Bryn Hedd yn ddiweddarach, a godwyd gan feddyg o Gaer, a chododd meddygon a chlerigwyr dai haf mawr uwchben yr orsaf. Rhoddodd chwarelwyr lleol eu cynilion mewn tai lojin, a gwnaeth teulu Darbishire, a brynodd ystad Pendyffryn yn y 1850au, lawer i godi’r gyrchfan a’r chwareli fel ei gilydd.[[cite:f16b-pcw-dwygyfylchi]]",
        "Erbyn canol y 1890au roedd enw’r dref newydd wedi disodli hen enw’r plwyf, ac o 1895 roedd gan Benmaen-mawr ei chyngor dosbarth trefol ei hun, a daeth Dwygyfylchi i olygu’r wlad dawel o amgylch eglwys Sant Gwynan.[[cite:f16b-pcw-dwygyfylchi]] Ar y mynydd hwnnw, yn yr un blynyddoedd, y cariodd y gwladweinydd mawr fasged hen wraig at ei drws.",
    ],
)

# ---------- Llandaff ----------
ADD["town:town-llandaff"] = dict(
    en=[
        "## The First Bishops",
        "Each rebuilding at Llandaff added to a story far older than its stones, and Samuel Lewis, writing in 1849 before Prichard’s work was done, gathered that story from the old records. The name, he wrote, is a shortening of Llan ar Dâf, ‘the church on the Taf’, and a branch of the river still flowed under the churchyard walls.[[cite:f16b-lewis-llandaf]]",
        "The first bishop named in history, Lewis wrote, was Dubricius, Dyfrig, consecrated, it was said, by Germanus of Auxerre and Lupus of Troyes, and the first gift of land to the see came from Meurig son of Tewdrig, king of Gwent, before a council of his people. After Dyfrig came Teilo, who with Dyfrig’s help set up a college here called Bangor Teilo, and the church was often called by his name, Llan Deilaw.[[cite:f16b-lewis-llandaf]]",
        "Lewis also told, from Bishop Godwin, how three places, Penally, Llandeilo Fawr and Llandaff, each claimed the right to bury Teilo. When they could not agree, three bodies of the saint appeared, exactly alike, and each place took one home, though Llandaff, Godwin added, had the true body, as the wonders at his tomb showed.[[cite:f16b-lewis-llandaf]]",
        "## Bledri the Wise",
        "The bishops of the tenth and eleventh centuries were men of learning. Marchlwys, bishop in the reign of Hywel Dda, was chosen by that king among those who drew up his famous laws. In 987 the cathedral was burned by a great band of Danes who raided the coasts.[[cite:f16b-lewis-llandaf]]",
        "Bledri, consecrated in 993, who died in 1022, was the most eminent scholar of his time, and was called Bledri the Wise. He set up schools in every church of his diocese, where the priests were to teach the people. His successor Joseph told the clergy to teach the people to read the scriptures without payment, and laid down rules for keeping Sunday and the holy days.[[cite:f16b-lewis-llandaf]]",
        "When Urban became bishop in 1107 he found the old cathedral of St Peter only twenty-eight feet long, fifteen wide and twenty high, and much decayed. In 1119 he went to Pope Calixtus II at Rheims and came home with letters asking for help, and with the money he raised he pulled down the little church and began the great one in April 1120.[[cite:f16b-lewis-llandaf]]",
        "## Bishops and Builders",
        "Gerald of Wales passed through Llandaff in 1188, preaching the crusade with Archbishop Baldwin, and when the see fell vacant in 1191 Gerald himself was elected, but he refused it. William Morgan, the great translator, was bishop of Llandaff from 1595 until he was moved to St Asaph in 1601.[[cite:f16b-lewis-llandaf]]",
        "By the 1700s the cathedral had fallen into decay. A violent storm in 1703 threw down the south-west tower of the west front and damaged the pinnacles of Jasper’s tower, and about 1751 a new church in the Grecian style was built within the old walls, with the ruined west end of the nave left standing as a kind of open porch.[[cite:f16b-lewis-llandaf]]",
        "## The Little City",
        "In 1849 Llandaff, for all its cathedral, was a city in name only. Lewis found little more than two short streets of cottages, neither lit nor paved, ending in a square where the great gateway of the old bishop’s palace once opened, and where a few good houses stood.[[cite:f16b-lewis-llandaf]]",
        "The Glamorganshire canal ran through the parish, with a wharf at Gabalfa, and the new South Wales railway passed on its south-west side. Two fairs were held each year: St Teilo’s fair on 9 February, and a very large cattle fair on Whit Monday which went on as a pleasure fair into the Tuesday.[[cite:f16b-lewis-llandaf]] So the village that Roald Dahl knew still kept, in the date of its fair, the name of the saint whose church it is.",
    ],
    cy=[
        "## Yr esgobion cyntaf",
        "Ychwanegodd pob ailgodi yn Llandaf at stori lawer hŷn na’i cherrig, a chasglodd Samuel Lewis, yn ysgrifennu yn 1849 cyn gwneud gwaith Prichard, y stori honno o’r hen gofnodion. Byrhad yw’r enw, meddai, o Llan ar Dâf, ‘yr eglwys ar y Taf’, ac roedd cangen o’r afon yn dal i lifo dan furiau’r fynwent.[[cite:f16b-lewis-llandaf]]",
        "Yr esgob cyntaf a enwir mewn hanes, meddai Lewis, oedd Dyfrig, a gysegrwyd, meddid, gan Garmon o Auxerre a Lupus o Troyes, a daeth y rhodd gyntaf o dir i’r esgobaeth gan Feurig fab Tewdrig, brenin Gwent, gerbron cyngor ei bobl. Ar ôl Dyfrig daeth Teilo, a sefydlodd yma, gyda chymorth Dyfrig, goleg a elwid Bangor Teilo, a gelwid yr eglwys yn aml ar ei enw, Llan Deilaw.[[cite:f16b-lewis-llandaf]]",
        "Adroddodd Lewis hefyd, ar sail yr Esgob Godwin, sut yr hawliai tri lle, Penalun, Llandeilo Fawr a Llandaf, yr hawl i gladdu Teilo. Pan na allent gytuno, ymddangosodd tri chorff y sant, yn union yr un fath, ac aeth pob lle ag un adref, er mai gan Landaf, ychwanegodd Godwin, yr oedd y gwir gorff, fel y dangosai’r rhyfeddodau wrth ei fedd.[[cite:f16b-lewis-llandaf]]",
        "## Bledri Ddoeth",
        "Gwŷr dysgedig oedd esgobion y ddegfed a’r unfed ganrif ar ddeg. Dewiswyd Marchlwys, esgob yn nheyrnasiad Hywel Dda, gan y brenin hwnnw ymhlith y rhai a luniodd ei gyfreithiau enwog. Yn 987 llosgwyd yr eglwys gadeiriol gan fintai fawr o Ddaniaid a ysbeiliai’r glannau.[[cite:f16b-lewis-llandaf]]",
        "Bledri, a gysegrwyd yn 993 ac a fu farw yn 1022, oedd ysgolhaig mwyaf ei oes, a gelwid ef yn Bledri Ddoeth. Sefydlodd ysgolion ym mhob eglwys yn ei esgobaeth, lle’r oedd yr offeiriaid i ddysgu’r bobl. Gorchmynnodd ei olynydd Joseff i’r clerigwyr ddysgu’r bobl i ddarllen yr ysgrythurau yn rhad, a gosododd reolau ar gyfer cadw’r Sul a’r gwyliau sanctaidd.[[cite:f16b-lewis-llandaf]]",
        "Pan ddaeth Urban yn esgob yn 1107 cafodd hen eglwys gadeiriol Sant Pedr yn ddim ond wyth troedfedd ar hugain o hyd, pymtheg o led ac ugain o uchder, ac yn adfeiliedig iawn. Yn 1119 aeth at y Pab Calixtus II yn Reims a dod adref â llythyrau yn gofyn am gymorth, a chyda’r arian a gasglodd tynnodd yr eglwys fach i lawr a dechrau’r un fawr ym mis Ebrill 1120.[[cite:f16b-lewis-llandaf]]",
        "## Esgobion ac adeiladwyr",
        "Aeth Gerallt Gymro drwy Landaf yn 1188, yn pregethu’r groesgad gyda’r Archesgob Baldwin, a phan aeth yr esgobaeth yn wag yn 1191 etholwyd Gerallt ei hun, ond gwrthododd hi. Bu William Morgan, y cyfieithydd mawr, yn esgob Llandaf o 1595 nes ei symud i Lanelwy yn 1601.[[cite:f16b-lewis-llandaf]]",
        "Erbyn y 1700au roedd yr eglwys gadeiriol wedi dadfeilio. Yn 1703 bwriodd storm ffyrnig dŵr de-orllewinol y ffrynt gorllewinol i lawr a niweidio pinaclau tŵr Siasbar, a thua 1751 codwyd eglwys newydd yn y dull Groegaidd o fewn yr hen furiau, gan adael pen gorllewinol adfeiliedig corff yr eglwys yn sefyll fel math o gyntedd agored.[[cite:f16b-lewis-llandaf]]",
        "## Y ddinas fach",
        "Yn 1849 dinas mewn enw’n unig oedd Llandaf, er gwaethaf ei heglwys gadeiriol. Ni chafodd Lewis fawr mwy na dwy stryd fer o fythynnod, heb olau na phalmant, yn gorffen mewn sgwâr lle’r agorai porth mawr hen balas yr esgob gynt, a lle safai ambell dŷ da.[[cite:f16b-lewis-llandaf]]",
        "Rhedai camlas Morgannwg drwy’r plwyf, gyda glanfa yng Ngabalfa, ac âi rheilffordd newydd De Cymru heibio ar ei ochr dde-orllewinol. Cynhelid dwy ffair bob blwyddyn: ffair Teilo ar 9 Chwefror, a ffair wartheg fawr iawn ar Lun y Sulgwyn a barhâi’n ffair bleser hyd y dydd Mawrth.[[cite:f16b-lewis-llandaf]] Felly cadwai’r pentref a adnabu Roald Dahl, yn nyddiad ei ffair, enw’r sant y mae’r eglwys yn eiddo iddo.",
    ],
)

# ---------- Twrog ----------
ADD["person:twrog"] = dict(
    en=[
        "## Maentwrog in the Vale",
        "The wake moved from his day to the Virgin’s, but the village never let go of Twrog’s name or of his stone. Samuel Lewis, writing in 1849, said that Maentwrog takes its name from the large upright stone still standing at one angle of the church, set up, he wrote, to the memory of Twrog, ‘an eminent British saint’, who flourished at the end of the fifth century and the beginning of the sixth, and to whom the church is dedicated.[[cite:f16b-lewis-maentwrog]]",
        "The village lay in what Lewis thought the most romantic part of the Vale of Ffestiniog, on the south bank of the Dwyryd, which boats could sail up as far as the village. About a mile away were two fine waterfalls on the little river Felenrhyd, Rhaeadr Du, ‘the black fall’, and Llyn y Gwynryn, a fall of six steps of about thirty feet each.[[cite:f16b-lewis-maentwrog]]",
        "The people made flannel and knitted stockings, and fairs were held six times a year, one of them on 15 August, the day of the parish wake. The church had been rebuilt in 1814, a neat stone building with a square embattled tower, and Mrs Oakeley of Tan-y-bwlch Hall had built a school where she taught fifty or sixty children at her own cost.[[cite:f16b-lewis-maentwrog]]",
        "## Edmwnd Prys, Rector of Maentwrog",
        "Twrog’s church at Maentwrog had one of the great figures of the Welsh Bible as its priest. Edmwnd Prys, schooled at St Asaph and at St John’s College, Cambridge, was given the living of Ffestiniog and Maentwrog in 1572, and became archdeacon of Merioneth in 1576. From then until his death he lived at Tyddyn-du in the parish of Maentwrog.[[cite:f16b-dwb-prys]]",
        "He helped Bishop William Morgan with the translation of the Bible, most likely by reading over and checking his work. In 1621 he published his Salmau Cân, the psalms in Welsh verse, printed with the Book of Common Prayer. They were set in a metre better suited to singing than earlier versions, and the book carried tunes too, the first Welsh book in which music was printed. It was printed again very many times.[[cite:f16b-dwb-prys]]",
        "Lewis gave the tradition of Maentwrog that Prys turned a psalm into verse every time he held a service in this church, so that the whole book was sung here before it was ever printed. He died in 1623, and he was buried, Lewis wrote, under the communion table of Twrog’s church.[[cite:f16b-lewis-maentwrog,f16b-dwb-prys]]",
        "## Llandwrog by the Sea",
        "Twrog’s other church, far away in Arfon, also stands in a place with a long history. Llandwrog lies five miles south-west of Caernarfon on the road to Pwllheli, on the shore of Caernarfon Bay, and part of the great sandy marsh of Morfa Dinlle lies within it.[[cite:f16b-lewis-llandwrog]]",
        "In the ninth century, Lewis wrote, it was the home of Cilmin Troed-ddu, one of the fifteen tribes of North Wales, whose palace stood at Glynllifon. In his day most of the people worked high in the mountains, in the copper mines of Drws-y-coed and in the slate quarries of Cloddfa’r Lôn, Tal-y-sarn, Pen-yr-orsedd and Cilgwyn, the last worked for more than three centuries, which gave work to more than seven hundred men.[[cite:f16b-lewis-llandwrog]]",
        "The church, dedicated to St Twrog and thought to have been founded by him in the sixth century, was a large and ancient building sixty-six feet long, with room for 450 people, and a new chapel of St Thomas had just been built at Cefn in 1847–8.[[cite:f16b-lewis-llandwrog]] So the scribe of Beuno is remembered still in two parishes, by the Dwyryd and by the sea, the stone of the one and the church of the other both bearing his name.",
    ],
    cy=[
        "## Maentwrog yn y dyffryn",
        "Symudodd y wylmabsant o’i ddydd ef i ddydd y Forwyn, ond ni ollyngodd y pentref erioed enw Twrog na’i faen. Dywedodd Samuel Lewis, yn ysgrifennu yn 1849, fod Maentwrog yn cael ei enw o’r garreg fawr unionsyth sy’n dal i sefyll ar un gongl i’r eglwys, a godwyd, meddai, er cof am Dwrog, ‘sant Brythonig nodedig’, a flodeuai ddiwedd y bumed ganrif a dechrau’r chweched, ac y cysegrwyd yr eglwys iddo.[[cite:f16b-lewis-maentwrog]]",
        "Safai’r pentref yn yr hyn a dybiai Lewis oedd rhan fwyaf rhamantus Dyffryn Ffestiniog, ar lan ddeheuol y Ddwyryd, y gallai cychod ei hwylio hyd y pentref. Tua milltir i ffwrdd roedd dwy raeadr hardd ar afon fach Felenrhyd, Rhaeadr Du, a Llyn y Gwynryn, rhaeadr o chwe gris o ryw ddeg troedfedd ar hugain yr un.[[cite:f16b-lewis-maentwrog]]",
        "Gwnâi’r bobl wlanen a gwau hosanau, a chynhelid ffeiriau chwe gwaith y flwyddyn, un ohonynt ar 15 Awst, dydd gwylmabsant y plwyf. Ailgodwyd yr eglwys yn 1814, adeilad carreg twt gyda thŵr sgwâr bylchog, ac roedd Mrs Oakeley o Blas Tan-y-bwlch wedi codi ysgol lle dysgai hanner cant neu drigain o blant ar ei chost ei hun.[[cite:f16b-lewis-maentwrog]]",
        "## Edmwnd Prys, rheithor Maentwrog",
        "Roedd un o ffigurau mawr y Beibl Cymraeg yn offeiriad yn eglwys Twrog ym Maentwrog. Cafodd Edmwnd Prys, a addysgwyd yn Llanelwy ac yng Ngholeg Sant Ioan, Caergrawnt, fywoliaeth Ffestiniog a Maentwrog yn 1572, a daeth yn archddiacon Meirionnydd yn 1576. O hynny hyd ei farw bu’n byw yn Nhyddyn-du ym mhlwyf Maentwrog.[[cite:f16b-dwb-prys]]",
        "Cynorthwyodd yr Esgob William Morgan gyda chyfieithu’r Beibl, gan ddarllen a gwirio’i waith, mae’n debyg. Yn 1621 cyhoeddodd ei Salmau Cân, y salmau ar fydr Cymraeg, a argraffwyd gyda’r Llyfr Gweddi Gyffredin. Roeddent ar fesur gwell i’w ganu na’r fersiynau cynt, ac roedd tonau yn y llyfr hefyd, y llyfr Cymraeg cyntaf y printiwyd cerddoriaeth ynddo. Fe’i hargraffwyd eto lawer iawn o weithiau.[[cite:f16b-dwb-prys]]",
        "Rhoddodd Lewis draddodiad Maentwrog i Brys fydryddu salm bob tro y cynhaliai wasanaeth yn yr eglwys hon, fel y canwyd y llyfr cyfan yma cyn ei argraffu erioed. Bu farw yn 1623, ac fe’i claddwyd, meddai Lewis, dan fwrdd y cymun yn eglwys Twrog.[[cite:f16b-lewis-maentwrog,f16b-dwb-prys]]",
        "## Llandwrog ger y môr",
        "Mae eglwys arall Twrog, ymhell i ffwrdd yn Arfon, hefyd yn sefyll mewn lle â hanes hir. Saif Llandwrog bum milltir i’r de-orllewin o Gaernarfon ar y ffordd i Bwllheli, ar lan Bae Caernarfon, ac mae rhan o gors dywodlyd fawr Morfa Dinlle o’i fewn.[[cite:f16b-lewis-llandwrog]]",
        "Yn y nawfed ganrif, meddai Lewis, cartref Cilmin Troed-ddu ydoedd, un o bymtheg llwyth Gwynedd, a safai ei lys yng Nglynllifon. Yn ei ddydd ef gweithiai’r rhan fwyaf o’r bobl yn uchel yn y mynyddoedd, yng ngweithfeydd copr Drws-y-coed ac yn chwareli llechi Cloddfa’r Lôn, Tal-y-sarn, Pen-yr-orsedd a Chilgwyn, yr olaf wedi’i gweithio am dros dair canrif, a roddai waith i dros saith gant o ddynion.[[cite:f16b-lewis-llandwrog]]",
        "Roedd yr eglwys, a gysegrwyd i Sant Twrog ac y tybir iddo ef ei sefydlu yn y chweched ganrif, yn adeilad mawr a hynafol chwe throedfedd a thrigain o hyd, gyda lle i 450 o bobl, ac roedd capel newydd Sant Tomos newydd ei godi yn y Cefn yn 1847–8.[[cite:f16b-lewis-llandwrog]] Felly cofir ysgrifennydd Beuno o hyd mewn dau blwyf, ger y Ddwyryd a ger y môr, a maen y naill ac eglwys y llall yn dwyn ei enw.",
    ],
)

# ---------- Pontardawe ----------
ADD["town:town-pontardawe"] = dict(
    en=[
        "## The Bridge Lewis Saw",
        "Long before the folk clubs and the tinplate works, the town was known for the bridge that gave it its name. Samuel Lewis, writing in 1849, described it as a handsome stone bridge of one arch, called Pont-ar-Dawe, built by the self-taught architect of Pontypridd. Its span was about eighty feet, and although it was smaller than the bridge at Pontypridd, he thought it finer in its architecture.[[cite:f16b-lewis-cilybebyll]]",
        "Over it ran the road from Neath to Llandeilo Fawr and Llandovery in Carmarthenshire, so that the crossing joined the vale of the Tawe to the old roads of the west.[[cite:f16b-lewis-cilybebyll]]",
        "## Two Parishes by the Tawe",
        "The bridge joined two parishes. On the east bank lay Cilybebyll, whose name Lewis took to mean ‘the retreat of the tents’, in a pleasant glen opening onto the Vale of Neath and the Vale of Tawe. Cilybebyll Place had been the old seat of the Herberts, and a lady of the family, mistress of the robes to Queen Catherine of Braganza, had been given by the queen one of only two portraits of her by Sir Peter Lely, which was still kept in the house. Coal from the parish went in large amounts to the port of Swansea.[[cite:f16b-lewis-cilybebyll]]",
        "On the west bank lay the great parish of Llangiwg, of about 12,000 acres, with 2,813 people in Lewis’s day. Its anthracite, culm and iron ore were worked on a large scale: there were six collieries, brickworks at Ynysmeudwy and the large ironworks at Ystalyfera, and the Swansea canal carried the produce down to the port.[[cite:f16b-lewis-llangiwg]]",
        "Llangiwg’s church, dedicated to St Ciwg, was already about five centuries old, with room for 500 people, and the parish had chapels for the Independents and the Wesleyans and seven Sunday schools.[[cite:f16b-lewis-llangiwg]] From these scattered farms, pits and works beside the river the town of Pontardawe would grow.",
        "## Gwenallt’s Valley",
        "It was into this valley of works and chapels that Gwenallt was born in 1899, the eldest of three children of Thomas Jones, called ‘Ehedydd’, and his wife Mary, who had both come from Carmarthenshire. The family moved to Allt-wen, and he went to the local schools and to the county school at Ystalyfera, where for a short time Kate Roberts was his teacher.[[cite:f16b-dwb-gwenallt]]",
        "In 1916–17 he was a pupil-teacher, dividing his time between the elementary school at Pontardawe and the sixth form at Ystalyfera. His father was his first teacher in poetry, and he learnt his craft in the eisteddfodau of the valley before he went on to Aberystwyth, where he later taught Welsh literature for almost forty years.[[cite:f16b-dwb-gwenallt]]",
        "His ode ‘Y Mynach’ won the chair at the Swansea National Eisteddfod of 1926, and ‘Breuddwyd y Bardd’ won it again at Bangor in 1931. Through his books of poems, from Ysgubau’r Awen in 1939 to Y Coed in 1969, run his love of Wales and its culture, and his novel Ffwrneisiau, published in 1982, draws on his boyhood in the Swansea valley. He was also one of the early members of Plaid Cymru, and among the first members of Yr Academi Gymraeg, whose periodical Taliesin he edited in its early years.[[cite:f16b-dwb-gwenallt]]",
        "So the bridge on the Tawe, the parishes it joined and the works that grew beside the canal all live again in the poems of the boy from Pontardawe.[[cite:f16b-dwb-gwenallt]]",
    ],
    cy=[
        "## Y bont a welodd Lewis",
        "Ymhell cyn y clybiau gwerin a’r gweithfeydd tunplat, roedd y dref yn adnabyddus am y bont a roddodd ei henw iddi. Disgrifiodd Samuel Lewis, yn ysgrifennu yn 1849, bont garreg hardd un bwa, o’r enw Pont-ar-Dawe, a godwyd gan bensaer hunanddysgedig Pontypridd. Roedd ei rhychwant tua phedwar ugain troedfedd, ac er ei bod yn llai na’r bont ym Mhontypridd, tybiai ei bod yn harddach ei phensaernïaeth.[[cite:f16b-lewis-cilybebyll]]",
        "Drosti yr âi’r ffordd o Gastell-nedd i Landeilo Fawr a Llanymddyfri yn Sir Gaerfyrddin, fel bod y groesfan yn cysylltu Cwm Tawe â hen ffyrdd y gorllewin.[[cite:f16b-lewis-cilybebyll]]",
        "## Dau blwyf ger y Tawe",
        "Cysylltai’r bont ddau blwyf. Ar y lan ddwyreiniol roedd Cilybebyll, a deallai Lewis mai ystyr ei enw oedd ‘encil y pebyll’, mewn glyn dymunol yn agor i Gwm Nedd a Chwm Tawe. Plas Cilybebyll fu hen gartref yr Herbertiaid, ac roedd un o foneddigesau’r teulu, meistres y gwisgoedd i’r Frenhines Catherine o Braganza, wedi cael gan y frenhines un o ddim ond dau bortread ohoni gan Syr Peter Lely, a gedwid yn y tŷ o hyd. Âi glo o’r plwyf yn helaeth i borthladd Abertawe.[[cite:f16b-lewis-cilybebyll]]",
        "Ar y lan orllewinol roedd plwyf mawr Llangiwg, o ryw 12,000 o erwau, gyda 2,813 o bobl yn nyddiau Lewis. Gweithid ei lo carreg, ei lo mân a’i fwyn haearn ar raddfa fawr: roedd yno chwe glofa, gwaith brics yn Ynysmeudwy a’r gwaith haearn mawr yn Ystalyfera, a chariai camlas Abertawe y cynnyrch i lawr i’r porthladd.[[cite:f16b-lewis-llangiwg]]",
        "Roedd eglwys Llangiwg, a gysegrwyd i Sant Ciwg, eisoes tua phum canrif oed, gyda lle i 500 o bobl, ac roedd gan y plwyf gapeli i’r Annibynwyr a’r Wesleaid a saith ysgol Sul.[[cite:f16b-lewis-llangiwg]] O’r ffermydd, y pyllau a’r gweithfeydd gwasgaredig hyn ger yr afon y tyfai tref Pontardawe.",
        "## Cwm Gwenallt",
        "I’r cwm hwn o weithfeydd a chapeli y ganed Gwenallt yn 1899, yr hynaf o dri phlentyn Thomas Jones, ‘Ehedydd’, a’i wraig Mary, a ddaethai ill dau o Sir Gaerfyrddin. Symudodd y teulu i’r Allt-wen, ac aeth ef i’r ysgolion lleol ac i ysgol sir Ystalyfera, lle bu Kate Roberts yn athrawes iddo am gyfnod byr.[[cite:f16b-dwb-gwenallt]]",
        "Yn 1916–17 bu’n ddisgybl-athro, gan rannu ei amser rhwng yr ysgol elfennol ym Mhontardawe a’r chweched dosbarth yn Ystalyfera. Ei dad oedd ei athro barddol cyntaf, a dysgodd ei grefft yn eisteddfodau’r cwm cyn mynd ymlaen i Aberystwyth, lle bu wedyn yn dysgu llenyddiaeth Gymraeg am bron i ddeugain mlynedd.[[cite:f16b-dwb-gwenallt]]",
        "Enillodd ei awdl ‘Y Mynach’ y gadair yn Eisteddfod Genedlaethol Abertawe yn 1926, ac enillodd ‘Breuddwyd y Bardd’ hi eto ym Mangor yn 1931. Drwy ei gyfrolau o gerddi, o Ysgubau’r Awen yn 1939 hyd Y Coed yn 1969, rhed ei gariad at Gymru a’i diwylliant, ac mae ei nofel Ffwrneisiau, a gyhoeddwyd yn 1982, yn tynnu ar ei fachgendod yng Nghwm Tawe. Roedd hefyd yn un o aelodau cynnar Plaid Cymru, ac ymhlith aelodau cyntaf yr Academi Gymreig, a golygodd ei chylchgrawn Taliesin yn ei flynyddoedd cynnar.[[cite:f16b-dwb-gwenallt]]",
        "Felly mae’r bont ar y Tawe, y plwyfi a gysylltai a’r gweithfeydd a dyfodd ger y gamlas oll yn byw eto yng ngherddi’r bachgen o Bontardawe.[[cite:f16b-dwb-gwenallt]]",
    ],
)

# ---------- Teyrnog ----------
ADD["person:teyrnog"] = dict(
    en=[
        "## Llandyrnog in 1849",
        "Whether or not the saint of Clones and the saint of the Vale of Clwyd were one man, it is in Dyffryn Clwyd that Teyrnog’s name has been kept alive longest, in the parish that bears it. Samuel Lewis, writing in 1849, described Llandyrnog as a parish three miles east of Denbigh, with 645 people (from the census of 1841), beautifully placed in the fertile and picturesque Vale of Clwyd.[[cite:f16b-lewis-llandyrnog]]",
        "The parish ran about three and a half miles one way and three the other. Much of it was a mountain common with heather on its summit, while the hills and lower ground were divided into fields of corn and meadow, and the river Clwyd passed along its lower end. The soil was mostly sand and clay, swampy in places, and wheat and barley were the chief crops. In 1748 Henry Powell left a hundred pounds to apprentice one or two boys of the parish each year.[[cite:f16b-lewis-llandyrnog]]",
        "The living was held by the Bishop of Bangor. It had been given to the bishops at the Reformation, Lewis explained, in place of the mortuaries, the old payments made at a death, which had been paid to them throughout the deanery of Dyffryn Clwyd.[[cite:f16b-lewis-llandyrnog]]",
        "## A Church of the Time of Henry VII",
        "The church, dedicated to St Tyrnog, from whom the parish takes its name, was an ancient building in the later English style, which Lewis thought had been built in the time of Henry VII.[[cite:f16b-lewis-llandyrnog]] It is a fitting date, for it was in an ode to that same king that a poet called down ‘nawdd Dyrnog’, the protection of Teyrnog, upon him, so that the saint was honoured in verse and in stone in the same years.[[cite:sp-teyrnog-lbs]]",
        "Around the church the life of the parish went on. There were chapels for the Baptists and for the Calvinistic and Wesleyan Methodists, two Sunday schools, and a Church school set up in 1834 for Llandyrnog and the neighbouring parish of Llangwyfan, kept in a building put up for the purpose.[[cite:f16b-lewis-llandyrnog]]",
        "Close by stood Glan-y-wern, a large modern stone house in a spacious park, the home of Mrs Madocks, widow of J. Madocks, member of Parliament for the Denbigh boroughs.[[cite:f16b-lewis-llandyrnog]]",
        "## The Hill of Ditches",
        "Lewis believed that Llandyrnog had been a place of some importance in the earliest times of Welsh history. It was linked, he wrote, with a chain of British posts, set up both as look-outs to watch for an enemy and as strongholds where, in time of danger, the families of the country around fled with their flocks and herds.[[cite:f16b-lewis-llandyrnog]]",
        "The greatest of them stood on a summit of the Clwydian hills, and from its strong defences it was called Bryn-y-Cloddiau, ‘the hill of ditches’. Its ramparts follow the shape of the hill and enclose an area a mile and three-quarters round, guarded by one, two, three or four ditches as the ground needed, with five on the north side where the hill was easiest to climb.[[cite:f16b-lewis-llandyrnog]]",
        "The main entrance was on the west, and inside were hollows, perhaps for men on guard, which had filled with pools of water, and a large mound at the centre of the camp.[[cite:f16b-lewis-llandyrnog]] So Teyrnog’s church stands in a land that the Britons had guarded long before him, below the hills where their families once took refuge.",
    ],
    cy=[
        "## Llandyrnog yn 1849",
        "Pa un bynnag ai’r un gŵr oedd sant Clones a sant Dyffryn Clwyd ai peidio, yn Nyffryn Clwyd y cadwyd enw Teyrnog yn fyw hwyaf, yn y plwyf sy’n ei ddwyn. Disgrifiodd Samuel Lewis, yn ysgrifennu yn 1849, Landyrnog fel plwyf dair milltir i’r dwyrain o Ddinbych, gyda 645 o bobl (yn ôl cyfrifiad 1841), mewn lle hyfryd yn Nyffryn Clwyd ffrwythlon a hardd.[[cite:f16b-lewis-llandyrnog]]",
        "Ymestynnai’r plwyf tua thair milltir a hanner un ffordd a thair y ffordd arall. Comin mynydd oedd llawer ohono gyda grug ar ei gopa, tra rhennid y bryniau a’r tir isel yn gaeau ŷd a dolydd, a llifai afon Clwyd ar hyd ei waelod. Tywod a chlai oedd y pridd gan mwyaf, yn gorsiog mewn mannau, a gwenith a haidd oedd y prif gnydau. Yn 1748 gadawodd Henry Powell gan punt i brentisio un neu ddau o fechgyn y plwyf bob blwyddyn.[[cite:f16b-lewis-llandyrnog]]",
        "Esgob Bangor a ddaliai’r fywoliaeth. Fe’i rhoddwyd i’r esgobion adeg y Diwygiad, eglurodd Lewis, yn lle’r mortuaries, yr hen daliadau a wneid adeg marwolaeth, a delid iddynt drwy holl ddeoniaeth Dyffryn Clwyd.[[cite:f16b-lewis-llandyrnog]]",
        "## Eglwys o oes Harri VII",
        "Roedd yr eglwys, a gysegrwyd i Sant Tyrnog, y daw enw’r plwyf ohono, yn adeilad hynafol yn null diweddar Lloegr, a thybiai Lewis iddi gael ei chodi yn oes Harri VII.[[cite:f16b-lewis-llandyrnog]] Dyddiad addas ydyw, oherwydd mewn awdl i’r un brenin hwnnw y galwodd bardd ‘nawdd Dyrnog’ arno, fel yr anrhydeddwyd y sant ar gân ac mewn carreg yn yr un blynyddoedd.[[cite:sp-teyrnog-lbs]]",
        "O gwmpas yr eglwys âi bywyd y plwyf yn ei flaen. Roedd capeli i’r Bedyddwyr ac i’r Methodistiaid Calfinaidd a Wesleaidd, dwy ysgol Sul, ac ysgol Eglwys a sefydlwyd yn 1834 i Landyrnog a phlwyf cyfagos Llangwyfan, a gedwid mewn adeilad a godwyd i’r diben.[[cite:f16b-lewis-llandyrnog]]",
        "Gerllaw safai Glan-y-wern, tŷ carreg mawr modern mewn parc eang, cartref Mrs Madocks, gweddw J. Madocks, aelod seneddol bwrdeistrefi Dinbych.[[cite:f16b-lewis-llandyrnog]]",
        "## Bryn y cloddiau",
        "Credai Lewis fod Llandyrnog yn lle o gryn bwys yng nghyfnodau cynharaf hanes Cymru. Roedd yn gysylltiedig, meddai, â chadwyn o wylfeydd y Brythoniaid, a godwyd yn wylfeydd i weld gelyn yn nesáu ac yn gadarnleoedd lle, ar adeg perygl, y ffoai teuluoedd y wlad o amgylch gyda’u preiddiau a’u gyrroedd.[[cite:f16b-lewis-llandyrnog]]",
        "Safai’r mwyaf ohonynt ar un o gopaon Bryniau Clwyd, ac oherwydd ei amddiffynfeydd cryfion fe’i gelwid Bryn-y-Cloddiau. Dilyn ei ragfuriau ffurf y bryn gan amgáu darn o dir filltir a thri chwarter o’i amgylch, a’i warchod gan un, dwy, tair neu bedair ffos fel y gofynnai’r tir, gyda phump ar yr ochr ogleddol lle’r oedd y bryn hawsaf i’w ddringo.[[cite:f16b-lewis-llandyrnog]]",
        "Roedd y brif fynedfa ar y gorllewin, ac oddi mewn roedd pantiau, i wylwyr efallai, a lanwyd â phyllau dŵr, a thwmpath mawr yng nghanol y gwersyll.[[cite:f16b-lewis-llandyrnog]] Felly saif eglwys Teyrnog mewn gwlad a warchodwyd gan y Brythoniaid ymhell o’i flaen, islaw’r bryniau lle cafodd eu teuluoedd loches unwaith.",
    ],
)

# ---------- Penclawdd ----------
ADD["town:town-penclawdd"] = dict(
    en=[
        "## Copper on the Burry",
        "The copper works that stood beside the cockle sands were among the oldest of their kind in the Swansea district. Penclawdd’s works, at work before 1798, head the list of the Burry estuary group of copper works, older than those at Llanelli, Spytty and Pembrey, and like many works in the district they stood close beside the coal pits that fed their furnaces.[[cite:f16b-genuki-swansea]]",
        "The works at Penclawdd had a further claim to fame: it was here that the Vivian family of Cornwall first came into the smelting trade in South Wales, and the same family went on to smelt copper at the Hafod works beside the Tawe at Swansea. Many of the smelters who came to the district, the historian noted, came from Cornwall, Bristol, London and the Midlands, but the Vivians first set foot in the trade here, on the Gower shore.[[cite:f16b-genuki-swansea]]",
        "By 1849, Samuel Lewis wrote, the works of the Cheadle Copper Company at Penclawdd had fallen out of use, because the company had others in more convenient places. The Penclawdd canal still ran with its short tramroads, linking the coal districts of Swansea, Loughor and Llangyfelach with the Burry River at Aberkeddy.[[cite:f16b-lewis-llanrhidian]]",
        "## Coal of the South Crop",
        "Coal and copper went together on this shore. Among the coal owners of the coastal belt the historian D. Trevor Williams named Starling Benson at Penclawdd, and the coal that ran beneath the village belonged to the coastal field of the Llanelli syncline and the south crop, which stretched from Penclawdd to Killay and the Clyne valley. That coastal coal was used close at hand, for the furnaces, factories and hearths of the district itself.[[cite:f16b-genuki-swansea]]",
        "## Ifor’s Retreat and Arthur’s Stone",
        "Penclawdd lay in the old parish of Llanrhidian, which Lewis found rich in ancient remains. On the summit of a high hill just above the village was an entrenchment thought to have been raised by Ifor ap Cadifor, a lord of Morgannwg, in about 1110, during his wars with the English, and from him it took the name Cil Ifor, ‘Ifor’s retreat’.[[cite:f16b-lewis-llanrhidian]]",
        "On Cefn Bryn stood the great stone called Arthur’s Stone, its capstone fourteen feet long, which some thought was named in the triads of Wales as one of the three great labours. Near the western end of the parish, above the estuary, were the ruins of Weobley Castle, which Lewis counted, after Oystermouth, the most interesting Norman building in Gower.[[cite:f16b-lewis-llanrhidian]]",
        "On Cefn Bryn too was the Holy Well. In summer, on Sunday evenings, many people went up to drink its water, and by an old custom each dropped in a pin as a token of thanks.[[cite:f16b-lewis-llanrhidian]]",
        "## The Parish of Llanrhidian",
        "In Lewis’s day the parish had 1,760 people, in a Higher and a Lower division, and Penclawdd was the busiest part of the Higher division. Woollen cloth was still woven, though only six or eight people were at work at it, and a fair was held each year on Palm Monday.[[cite:f16b-lewis-llanrhidian]]",
        "The chapel of ease in the Higher division stood four miles from the mother church of St Illtud, so a curate held services there every Sunday and took the marriages, christenings and burials of the Higher division there too.[[cite:f16b-lewis-llanrhidian]] Copper works and coal pits came and went, but the tide still went out over the sands each day, and the women of Penclawdd still went out after it.",
    ],
    cy=[
        "## Copr ar aber Llwchwr",
        "Roedd y gweithfeydd copr a safai ger traethau’r cocos ymhlith yr hynaf o’u bath yn ardal Abertawe. Mae gwaith Penclawdd, ar waith cyn 1798, ar flaen rhestr grŵp gweithfeydd copr aber Llwchwr, yn hŷn na’r rhai yn Llanelli, yr Ysbyty a Phen-bre, ac fel llawer o weithfeydd yr ardal safai yn ymyl y pyllau glo a fwydai ei ffwrneisi.[[cite:f16b-genuki-swansea]]",
        "Roedd gan waith Penclawdd hawl arall i enwogrwydd: yma y daeth teulu Vivian o Gernyw i’r fasnach doddi yn Ne Cymru gyntaf, ac aeth yr un teulu ymlaen i doddi copr yng ngwaith yr Hafod ger y Tawe yn Abertawe. Daeth llawer o’r toddwyr a ddaeth i’r ardal, nododd yr hanesydd, o Gernyw, Bryste, Llundain a Chanolbarth Lloegr, ond yma, ar lan Gŵyr, y rhoddodd y Vivianiaid eu troed yn y fasnach gyntaf.[[cite:f16b-genuki-swansea]]",
        "Erbyn 1849, ysgrifennodd Samuel Lewis, roedd gweithfeydd y Cheadle Copper Company ym Mhenclawdd wedi mynd yn segur, gan fod gan y cwmni rai eraill mewn lleoedd mwy cyfleus. Rhedai camlas Penclawdd o hyd gyda’i thramffyrdd byr, gan gysylltu ardaloedd glo Abertawe, Casllwchwr a Llangyfelach â’r afon ger Aberceti.[[cite:f16b-lewis-llanrhidian]]",
        "## Glo’r brigiad deheuol",
        "Âi glo a chopr gyda’i gilydd ar y lan hon. Ymhlith perchnogion glo y llain arfordirol enwodd yr hanesydd D. Trevor Williams Starling Benson ym Mhenclawdd, ac roedd y glo a redai dan y pentref yn perthyn i faes arfordirol cafn Llanelli a’r brigiad deheuol, a ymestynnai o Benclawdd i Gilâ a Chwm Clun. Defnyddid y glo arfordirol hwnnw wrth law, i ffwrneisi, ffatrïoedd ac aelwydydd yr ardal ei hun.[[cite:f16b-genuki-swansea]]",
        "## Encil Ifor a Maen Arthur",
        "Roedd Penclawdd yn hen blwyf Llanrhidian, a gafodd Lewis yn llawn olion hynafol. Ar gopa bryn uchel uwchben y pentref roedd gwersyll y tybid i Ifor ap Cadifor, arglwydd ym Morgannwg, ei godi tua 1110, yn ystod ei ryfeloedd â’r Saeson, ac ohono ef y cafodd yr enw Cil Ifor, ‘encil Ifor’.[[cite:f16b-lewis-llanrhidian]]",
        "Ar Gefn Bryn safai’r maen mawr a elwir Maen Arthur, ei gapfaen yn bedair troedfedd ar ddeg o hyd, y tybiai rhai ei fod yn cael ei enwi yn nhrioedd Cymru yn un o’r tri gwaith mawr. Ger pen gorllewinol y plwyf, uwchben yr aber, roedd adfeilion Castell Weble, a gyfrifai Lewis, wedi Ystumllwynarth, yr adeilad Normanaidd mwyaf diddorol yng Ngŵyr.[[cite:f16b-lewis-llanrhidian]]",
        "Ar Gefn Bryn hefyd roedd y Ffynnon Sanctaidd. Yn yr haf, ar nosweithiau Sul, âi llawer i fyny i yfed ei dŵr, ac yn ôl hen arfer gollyngai pob un bin iddi yn arwydd o ddiolch.[[cite:f16b-lewis-llanrhidian]]",
        "## Plwyf Llanrhidian",
        "Yn nyddiau Lewis roedd gan y plwyf 1,760 o bobl, mewn rhan Uchaf a rhan Isaf, a Phenclawdd oedd rhan brysuraf y rhan Uchaf. Gwehyddid brethyn gwlân o hyd, er mai dim ond chwech neu wyth o bobl oedd wrth y gwaith, a chynhelid ffair bob blwyddyn ar Lun y Blodau.[[cite:f16b-lewis-llanrhidian]]",
        "Safai’r capel anwes yn y rhan Uchaf bedair milltir o fam-eglwys Sant Illtud, felly cynhaliai curad wasanaethau yno bob Sul a chymryd priodasau, bedyddiadau a chladdedigaethau’r rhan Uchaf yno hefyd.[[cite:f16b-lewis-llanrhidian]] Daeth gweithfeydd copr a phyllau glo, ac aethant, ond âi’r llanw allan dros y traethau bob dydd o hyd, ac âi gwragedd Penclawdd allan ar ei ôl.",
    ],
)

# ---------- The Northmen in Brycheiniog, 895 ----------
ADD["battle:brycheiniog895"] = dict(
    en=[
        "## A Friend in Wessex",
        "If the three lands outlasted the great army, it was partly because their kings had already found a strong friend. Asser, writing in these very years, tells how all the kings of the south of Wales had turned to Alfred. Elise son of Tewdwr, king of Brycheiniog, pressed hard by the sons of Rhodri Mawr in the north, sought Alfred’s lordship of his own accord.[[cite:b3b-asser-80]]",
        "So did Hywel son of Rhys, king of Glywysing, and Brochwel and Ffernfael, sons of Meurig, kings of Gwent, who were pressed by Ealdorman Æthelred and the Mercians on their eastern border. Hyfaidd of Dyfed had done the same, and at last Anarawd son of Rhodri himself came to Alfred, who received him with honour as his son at confirmation and gave him many gifts.[[cite:b3b-asser-80,asser-giles]]",
        "Asser adds that none of these kings sought Alfred’s friendship in vain. Those who wished for power gained it, and those who wished for wealth gained wealth, but all of them gained his love, his guardianship and his defence on every side.[[cite:asser-giles]] When the Danes swept through Brycheiniog, Gwent and Gwynllŵg, those kingdoms were not standing alone.",
        "## Asser of St Davids",
        "The man who tells this story was himself a Cymro. Asser came, as he says, ‘out of the furthest coasts of Western Wales’, from St Davids, to Alfred’s court in Wessex. Alfred begged him to give up everything he had west of the Severn and stay, but Asser would not leave the holy places in which he had been brought up and taught.[[cite:lr2-asser]]",
        "In the end they agreed that he would spend six months of every year with the king, on the condition that Alfred should be helpful to St Davids in every way he could.[[cite:lr2-asser,b3b-asser-79]] Asser wrote his Life of Alfred in 893, in the years when Haesten’s army was crossing southern Britain, so his book comes from the very time of the raid, written by a Welshman who knew both sides of the Severn.[[cite:lr2-asser]]",
        "## Anarawd and the South",
        "The Welsh Annals set the raid of 895 among other troubles. In 892 they record the death of Hyfaidd, king of Dyfed. In 894 they say that Anarawd came with the English into Ceredigion and Ystrad Tywi, the year before the Northmen came to Brycheiniog.[[cite:b3b-ac-890s]]",
        "J. E. Lloyd read this as a sign that Anarawd, now Alfred’s ally, had English troops at his command. Lloyd also wrote that after the great army broke up in the summer of 896, the last years of Alfred’s reign were comparatively peaceful, but that his death, in or about 901, began another time of struggle.[[cite:td2611b-lloyd-330]]",
        "## After the Great Army",
        "The next blow fell in the north. In 902 the Norse were driven out of Dublin, and many of them, under a leader called Ingimund, came to Anglesey, meaning no doubt to make a new home there. The people of the island resisted them stoutly and forced them to look elsewhere.[[cite:td2611b-lloyd-330]]",
        "Lloyd saw this as the pattern of the whole age of the sea-rovers in Wales. The raids fell hardest on the houses of prayer, such as Ynys Seiriol, Caer Gybi and Bangor, and did real harm to the work of learning there. Yet there were only raids without number, never a lasting Norse settlement such as grew up in East Anglia, the Hebrides and around Dublin and York.[[cite:b3b-lloyd-sea]]",
        "So the story of 895 is not one of defeat. Brycheiniog, Gwent and Gwynllŵg bore the last great raid of Haesten’s army, held to their friendship with Wessex, and lived on as kingdoms of the Cymry long after the Danish host had broken up and gone.[[cite:b3b-lloyd-sea,b3b-asser-80]]",
    ],
    cy=[
        "## Cyfaill yn Wessex",
        "Os goroesodd y tair gwlad y fyddin fawr, roedd hynny’n rhannol am fod eu brenhinoedd eisoes wedi cael cyfaill cryf. Mae Asser, yn ysgrifennu yn yr union flynyddoedd hyn, yn adrodd sut yr oedd holl frenhinoedd de Cymru wedi troi at Alffred. Ceisiodd Elise fab Tewdwr, brenin Brycheiniog, dan bwysau trwm gan feibion Rhodri Mawr yn y gogledd, arglwyddiaeth Alffred o’i wirfodd.[[cite:b3b-asser-80]]",
        "Felly hefyd Hywel fab Rhys, brenin Glywysing, a Brochwel a Ffernfael, meibion Meurig, brenhinoedd Gwent, a oedd dan bwysau gan yr Ealdorman Æthelred a’r Mersiaid ar eu ffin ddwyreiniol. Gwnaethai Hyfaidd o Ddyfed yr un peth, ac o’r diwedd daeth Anarawd fab Rhodri ei hun at Alffred, a’i derbyniodd yn anrhydeddus yn fab iddo yn ei fedydd esgob a rhoi llawer o roddion iddo.[[cite:b3b-asser-80,asser-giles]]",
        "Ychwanega Asser na cheisiodd yr un o’r brenhinoedd hyn gyfeillgarwch Alffred yn ofer. Cafodd y rhai a chwenychai rym ef, a’r rhai a chwenychai gyfoeth gyfoeth, ond cafodd pob un ohonynt ei gariad, ei nawdd a’i amddiffyn ar bob tu.[[cite:asser-giles]] Pan ysgubodd y Daniaid drwy Frycheiniog, Gwent a Gwynllŵg, nid ar eu pennau eu hunain y safai’r teyrnasoedd hynny.",
        "## Asser o Dyddewi",
        "Cymro oedd y gŵr sy’n adrodd y stori hon. Daeth Asser, fel y dywed, ‘o arfordiroedd pellaf Gorllewin Cymru’, o Dyddewi, i lys Alffred yn Wessex. Erfyniodd Alffred arno i roi’r gorau i bopeth a feddai i’r gorllewin o Hafren ac aros, ond ni adawai Asser y lleoedd sanctaidd lle cawsai ei fagu a’i ddysgu.[[cite:lr2-asser]]",
        "Yn y diwedd cytunasant y treuliai chwe mis o bob blwyddyn gyda’r brenin, ar yr amod y byddai Alffred yn helpu Tyddewi ym mhob ffordd y gallai.[[cite:lr2-asser,b3b-asser-79]] Ysgrifennodd Asser ei Fuchedd Alffred yn 893, yn y blynyddoedd pan oedd byddin Haesten yn croesi de Prydain, felly daw ei lyfr o union gyfnod y cyrch, gan Gymro a adwaenai ddwy ochr Hafren.[[cite:lr2-asser]]",
        "## Anarawd a’r De",
        "Mae Annales Cambriae yn gosod cyrch 895 ymhlith helyntion eraill. Yn 892 maent yn cofnodi marw Hyfaidd, brenin Dyfed. Yn 894 dywedant i Anarawd ddod gyda’r Saeson i Geredigion ac Ystrad Tywi, y flwyddyn cyn i’r Llychlynwyr ddod i Frycheiniog.[[cite:b3b-ac-890s]]",
        "Darllenodd J. E. Lloyd hyn yn arwydd fod gan Anarawd, cynghreiriad Alffred bellach, filwyr Seisnig at ei alwad. Ysgrifennodd Lloyd hefyd, wedi i’r fyddin fawr chwalu yn haf 896, fod blynyddoedd olaf teyrnasiad Alffred yn gymharol heddychlon, ond i’w farw, yn 901 neu tua hynny, ddechrau cyfnod arall o ymdrech.[[cite:td2611b-lloyd-330]]",
        "## Wedi’r fyddin fawr",
        "Disgynnodd yr ergyd nesaf yn y gogledd. Yn 902 gyrrwyd y Llychlynwyr o Ddulyn, a daeth llawer ohonynt, dan arweinydd o’r enw Ingimund, i Fôn, gan fwriadu, yn ddiau, wneud cartref newydd yno. Gwrthwynebodd pobl yr ynys hwy’n gadarn a’u gorfodi i chwilio mewn man arall.[[cite:td2611b-lloyd-330]]",
        "Gwelai Lloyd yn hyn batrwm holl oes y môr-ladron yng Nghymru. Disgynnai’r cyrchoedd drymaf ar dai gweddi, megis Ynys Seiriol, Caer Gybi a Bangor, gan wneud niwed gwirioneddol i waith dysg yno. Eto ni chafwyd ond cyrchoedd dirifedi, byth wladychfa Lychlynnaidd barhaol fel a dyfodd yn East Anglia, Ynysoedd Heledd ac o amgylch Dulyn a Chaerefrog.[[cite:b3b-lloyd-sea]]",
        "Felly nid stori trechu yw stori 895. Dygodd Brycheiniog, Gwent a Gwynllŵg gyrch mawr olaf byddin Haesten, glynu wrth eu cyfeillgarwch â Wessex, a byw ymlaen yn deyrnasoedd y Cymry ymhell wedi i lu’r Daniaid chwalu a mynd.[[cite:b3b-lloyd-sea,b3b-asser-80]]",
    ],
)

# ---------- Melangell ----------
ADD["legend:melangell"] = dict(
    en=[
        "## The Head of the Brook",
        "The pilgrims’ path ends in a valley that has changed little since Melangell first came to it. Samuel Lewis, writing in 1849, explained that Pennant means ‘the head of the brook’, for the village stands near the source of the river Tanat, which rises in the parish and runs down to meet the Vyrnwy near Llanymynech, on the border of Shropshire.[[cite:f16b-lewis-pennant]]",
        "In his day the village was only the church and four or five houses, set in a valley shut in by hills on every side except its entrance. Half a mile below the church the valley parts in two around a great rugged spur called Moel Dimmor, and down the precipice at the head of each branch, at certain times, a torrent pours in a fine waterfall. The parish had 795 people, and of its 5,000 acres more than half was common or waste.[[cite:f16b-lewis-pennant]]",
        "## A Prince in the Sanctuary",
        "The sanctuary that Brochwel gave Melangell was remembered long after her time. Lewis writes that Iorwerth Drwyndwn, eldest son of Owain Gwynedd, fled to Pennant for shelter, and that he died not long afterwards at Bwlch Croes Iorwerth, not far from the valley.[[cite:f16b-lewis-pennant]]",
        "In the churchyard Lewis saw two worn stone figures lying side by side. By the common tradition of the place one was Iorwerth and the other Melangell; the man’s figure might be of the thirteenth century, and the woman’s seemed later, but both were so weathered that he could not be sure what they had been.[[cite:f16b-lewis-pennant]]",
        "Inside the church Lewis found Norman capitals built upside down into the south wall around a window, fragments of the first stone church, like the font. The carved woodwork of Melangell’s story was then fixed to the front of a gallery at the west end, and Lewis thought it had once been part of a rood loft.[[cite:f16b-lewis-pennant]]",
        "## The Church Through the Centuries",
        "Cadw’s record follows the church through its later changes. A tower and belfry were probably added in the seventeenth century, a stone of about 1635 marks the rebuilding of the north wall, and the porch is dated 1737. The cell-y-bedd of 1751, entered straight from the churchyard, served as a vestry until the 1830s and then as a schoolroom, until the village school at Llangynog took its place soon after 1870.[[cite:f16b-cadw-melangell]]",
        "The nave roof and the carved screen are of the fifteenth century. The church was restored in 1876–7 by Benjamin Lay of Welshpool, who rebuilt the tower, and in 1951 the floor of the cell-y-bedd was renewed and the foundations of the older apse were found beneath it.[[cite:f16b-cadw-melangell]]",
        "Then came the greatest change of all. After the church had been threatened with demolition, a programme of research and restoration was carried out in 1989–92 at a cost of £130,000, under R. B. Heaton. The cell-y-bedd gave way to a small apse like the Norman one, the screen was moved west onto a stone base, and a bronze Corpus Christi by the artist Katherine Fuller was set above it.[[cite:f16b-cadw-melangell]]",
        "Most important of all, the shrine was raised again in the centre of the chancel from every piece of the old carving that could be found.[[cite:f16b-cadw-melangell]] So the place that Brochwel gave as a refuge for ever is a refuge still, and pilgrims come once more to the saint who sheltered the hare.",
    ],
    cy=[
        "## Pen y nant",
        "Mae llwybr y pererinion yn gorffen mewn cwm na newidiodd fawr ers i Felangell ddod iddo gyntaf. Eglurodd Samuel Lewis, yn ysgrifennu yn 1849, mai ystyr Pennant yw ‘pen y nant’, gan fod y pentref yn sefyll ger tarddiad afon Tanat, sy’n codi yn y plwyf ac yn llifo i lawr i gwrdd â’r Efyrnwy ger Llanymynech, ar ffin Swydd Amwythig.[[cite:f16b-lewis-pennant]]",
        "Yn ei ddydd ef nid oedd y pentref ond yr eglwys a phedwar neu bump o dai, mewn cwm a gaeid gan fryniau ar bob tu ond ei fynedfa. Hanner milltir islaw’r eglwys rhennir y cwm yn ddau o amgylch trwyn mawr garw o’r enw Moel Dimmor, ac i lawr y clogwyn ym mhen pob cangen, ar adegau, tywallt llifeiriant yn rhaeadr hardd. Roedd gan y plwyf 795 o bobl, ac o’i 5,000 o erwau roedd dros eu hanner yn dir comin neu ddiffaith.[[cite:f16b-lewis-pennant]]",
        "## Tywysog yn y noddfa",
        "Cofiwyd y noddfa a roddodd Brochwel i Felangell ymhell wedi ei hamser hi. Dywed Lewis i Iorwerth Drwyndwn, mab hynaf Owain Gwynedd, ffoi i Bennant am loches, ac iddo farw yn fuan wedyn ym Mwlch Croes Iorwerth, heb fod ymhell o’r cwm.[[cite:f16b-lewis-pennant]]",
        "Yn y fynwent gwelodd Lewis ddwy ddelw carreg treuliedig yn gorwedd ochr yn ochr. Yn ôl traddodiad cyffredin y lle Iorwerth oedd un a Melangell y llall; gallai ffigur y gŵr fod o’r drydedd ganrif ar ddeg, ac ymddangosai ffigur y wraig yn ddiweddarach, ond roedd y ddau wedi treulio cymaint fel na allai fod yn sicr beth oeddent.[[cite:f16b-lewis-pennant]]",
        "Y tu mewn i’r eglwys cafodd Lewis gapanau Normanaidd wedi’u gosod â’u pen i lawr yn y mur deheuol o amgylch ffenestr, darnau o’r eglwys garreg gyntaf, fel y bedyddfaen. Roedd gwaith pren cerfiedig stori Melangell bryd hynny ar flaen oriel yn y pen gorllewinol, a thybiai Lewis iddo fod unwaith yn rhan o groglofft.[[cite:f16b-lewis-pennant]]",
        "## Yr eglwys ar hyd y canrifoedd",
        "Mae cofnod Cadw yn dilyn yr eglwys drwy ei newidiadau diweddarach. Ychwanegwyd tŵr a chlochdy yn yr ail ganrif ar bymtheg, mae’n debyg, mae carreg o tua 1635 yn nodi ailgodi’r mur gogleddol, ac mae dyddiad 1737 ar y porth. Gwasanaethodd cell-y-bedd 1751, a’i drws yn syth o’r fynwent, yn festri hyd y 1830au ac yna’n ystafell ysgol, nes i ysgol y pentref yn Llangynog gymryd ei lle yn fuan wedi 1870.[[cite:f16b-cadw-melangell]]",
        "Mae to corff yr eglwys a’r sgrin gerfiedig o’r bymthegfed ganrif. Adferwyd yr eglwys yn 1876–7 gan Benjamin Lay o’r Trallwng, a ailgododd y tŵr, ac yn 1951 adnewyddwyd llawr y gell-y-bedd a chafwyd sylfeini’r gangell gron hŷn odano.[[cite:f16b-cadw-melangell]]",
        "Yna daeth y newid mwyaf oll. Wedi i’r eglwys gael ei bygwth â’i dymchwel, cynhaliwyd rhaglen ymchwil ac adfer yn 1989–92 a gostiodd £130,000, dan R. B. Heaton. Rhoddodd y gell-y-bedd le i gangell gron fechan fel yr un Normanaidd, symudwyd y sgrin tua’r gorllewin ar sylfaen garreg, a gosodwyd Corpus Christi efydd gan yr artist Katherine Fuller uwch ei phen.[[cite:f16b-cadw-melangell]]",
        "Yn bwysicaf oll, codwyd y gysegrfa eto yng nghanol y gangell o bob darn o’r hen gerfiadau y gellid ei gael.[[cite:f16b-cadw-melangell]] Felly mae’r lle a roddodd Brochwel yn noddfa am byth yn noddfa o hyd, a daw pererinion unwaith eto at y santes a gysgododd yr ysgyfarnog.",
    ],
)

# ---------- Testament ----------
ADD["book:testament"] = dict(
    en=[
        "## Richard Davies of Gyffin",
        "The Testament crowned Salesbury’s life, but it could not have been made without the bishop who brought him to Abergwili. Richard Davies was the son of Dafydd ap Gronw, curate of Gyffin, and his wife Jonet, both of gentle family. He studied at New Inn Hall, Oxford, where he became a Master of Arts in 1530 and a Bachelor of Divinity in 1536, and where he was probably drawn to the Protestant faith.[[cite:f16b-dwb-rdavies]]",
        "In 1549 he became rector of Maids Moreton in Buckinghamshire, and in 1550 vicar of Burnham, and he married Dorothy Woodforde of Burnham. When Mary came to the throne he lost his livings, and from 1555 to 1558 he and his family lived in exile at Frankfurt.[[cite:f16b-dwb-rdavies]]",
        "On Elizabeth’s accession he came home. In 1559 he led a royal commission to visit the dioceses of Hereford and Worcester and the dioceses of Wales, and in January 1560 he was consecrated bishop of St Asaph. A year later he was chosen bishop of St Davids, and he also served on the Council of the Marches.[[cite:f16b-dwb-rdavies]]",
        "## Two Books of 1567",
        "To speed the work after the Act of 1563, it was Davies who invited Salesbury to his palace at Abergwili, and their partnership gave Wales two books in one year. The Prayer Book, Lliver gweddi Gyffredin, came out on 6 May 1567, and the New Testament, Testament Newydd ein Arglwydd Iesu Christ, on 7 October 1567. The New Testament was published by Humphrey Toy and printed in London by Henry Denham.[[cite:f16b-dwb-rdavies,tu-nt-nlw]]",
        "The Prayer Book has often been credited to Davies, but Sir Glanmor Williams, writing in the Dictionary of Welsh Biography, judged its style much more like Salesbury’s. Davies’s own part in the Testament was the Epistol at y Cembru, and the five letters that he translated: the First Letter to Timothy, and Hebrews, James and the two Letters of Peter.[[cite:f16b-dwb-rdavies]]",
        "## Learning and Hospitality at Abergwili",
        "Davies kept a learned and open house. He kept up learning and hospitality at his palace, was a generous patron of the poets, and wrote verses of his own. His reports on his diocese, of 1563, 1570 and 1577, and the funeral sermon that he preached in 1577 on the death of the Earl of Essex are still valuable sources for the church of his day.[[cite:f16b-dwb-rdavies]]",
        "## The Work Left for William Morgan",
        "The two men had hoped to go on and give Wales the Old Testament too, but that work was never finished by them. Davies left manuscript proof that he went on working at parts of the New Testament, and he died on 7 November 1581. Salesbury died a few years later, about 1584.[[cite:f16b-dwb-rdavies,pt-sales-dwb]]",
        "Their Testament became the ground on which William Morgan built his Bible of 1588, and the Dictionary of Welsh Biography says that Morgan’s debt to Salesbury is great.[[cite:lt-nlw-nt,lt-dwb-salesbury]] Salesbury’s figure stands today on the Translators’ Memorial at St Asaph, in honour of the Testament he turned from the Greek.[[cite:lt-hunter-salesbury]] So the book of 1567 stands at the head of a line that runs from Abergwili to every Welsh Bible since: the first time the Cymry could hear the whole New Testament in their own tongue, and the work of a man who, the Dictionary of Welsh Biography says, laid the foundations of modern Welsh prose.[[cite:lt-dwb-salesbury]]",
    ],
    cy=[
        "## Richard Davies o Gyffin",
        "Y Testament oedd coron bywyd Salesbury, ond ni ellid bod wedi’i wneud heb yr esgob a’i dug i Abergwili. Roedd Richard Davies yn fab i Ddafydd ap Gronw, curad Gyffin, a’i wraig Jonet, y ddau o deulu bonheddig. Astudiodd yn New Inn Hall, Rhydychen, lle daeth yn Feistr yn y Celfyddydau yn 1530 ac yn Faglor mewn Diwinyddiaeth yn 1536, a lle y’i denwyd at y ffydd Brotestannaidd, mae’n debyg.[[cite:f16b-dwb-rdavies]]",
        "Yn 1549 daeth yn rheithor Maids Moreton yn Swydd Buckingham, ac yn 1550 yn ficer Burnham, a phriododd Dorothy Woodforde o Burnham. Pan ddaeth Mari i’r orsedd collodd ei fywiolaethau, ac o 1555 hyd 1558 bu ef a’i deulu’n byw’n alltud yn Frankfurt.[[cite:f16b-dwb-rdavies]]",
        "Pan esgynnodd Elisabeth i’r orsedd daeth adref. Yn 1559 arweiniodd gomisiwn brenhinol i ymweld ag esgobaethau Henffordd a Chaerwrangon ac esgobaethau Cymru, ac ym mis Ionawr 1560 fe’i cysegrwyd yn esgob Llanelwy. Flwyddyn yn ddiweddarach fe’i dewiswyd yn esgob Tyddewi, a gwasanaethodd hefyd ar Gyngor y Mers.[[cite:f16b-dwb-rdavies]]",
        "## Dau lyfr 1567",
        "I hwyluso’r gwaith wedi Deddf 1563, Davies a wahoddodd Salesbury i’w balas yn Abergwili, a rhoddodd eu partneriaeth ddau lyfr i Gymru mewn un flwyddyn. Daeth y Llyfr Gweddi, Lliver gweddi Gyffredin, allan ar 6 Mai 1567, a’r Testament Newydd, Testament Newydd ein Arglwydd Iesu Christ, ar 7 Hydref 1567. Cyhoeddwyd y Testament Newydd gan Humphrey Toy a’i argraffu yn Llundain gan Henry Denham.[[cite:f16b-dwb-rdavies,tu-nt-nlw]]",
        "Priodolwyd y Llyfr Gweddi yn aml i Davies, ond barnodd Syr Glanmor Williams, yn ysgrifennu yn y Bywgraffiadur Cymreig, fod ei arddull yn llawer tebycach i un Salesbury. Rhan Davies ei hun yn y Testament oedd yr Epistol at y Cembru, a’r pum llythyr a gyfieithodd: Llythyr Cyntaf Paul at Timotheus, a’r Hebreaid, Iago a dau Lythyr Pedr.[[cite:f16b-dwb-rdavies]]",
        "## Dysg a lletygarwch yn Abergwili",
        "Cadwai Davies dŷ dysgedig ac agored. Cynhaliai ddysg a lletygarwch yn ei balas, roedd yn noddwr hael i’r beirdd, ac ysgrifennai benillion ei hun. Mae ei adroddiadau ar ei esgobaeth, o 1563, 1570 a 1577, a’r bregeth angladd a draddododd yn 1577 ar farw Iarll Essex, yn ffynonellau gwerthfawr o hyd i eglwys ei ddydd.[[cite:f16b-dwb-rdavies]]",
        "## Y gwaith a adawyd i William Morgan",
        "Gobeithiai’r ddau fynd ymlaen i roi’r Hen Destament i Gymru hefyd, ond ni orffennwyd y gwaith hwnnw ganddynt. Gadawodd Davies brawf mewn llawysgrif iddo ddal i weithio ar rannau o’r Testament Newydd, a bu farw ar 7 Tachwedd 1581. Bu farw Salesbury ychydig flynyddoedd yn ddiweddarach, tua 1584.[[cite:f16b-dwb-rdavies,pt-sales-dwb]]",
        "Daeth eu Testament yn sylfaen i William Morgan adeiladu ei Feibl 1588 arni, a dywed y Bywgraffiadur Cymreig fod dyled Morgan i Salesbury yn fawr.[[cite:lt-nlw-nt,lt-dwb-salesbury]] Saif ffigur Salesbury heddiw ar Gofeb y Cyfieithwyr yn Llanelwy, i anrhydeddu’r Testament a drodd o’r Roeg.[[cite:lt-hunter-salesbury]] Felly saif llyfr 1567 ar ben llinach sy’n rhedeg o Abergwili i bob Beibl Cymraeg wedi hynny: y tro cyntaf y gallai’r Cymry glywed y Testament Newydd cyfan yn eu hiaith eu hunain, a gwaith gŵr a osododd, medd y Bywgraffiadur Cymreig, sylfeini rhyddiaith Gymraeg fodern.[[cite:lt-dwb-salesbury]]",
    ],
)

# ---------- Loughor ----------
ADD["town:town-loughor"] = dict(
    en=[
        "## The Road and the Ford",
        "Evan Roberts’s town was already very old when he was born in it, and Samuel Lewis, writing in 1849, gathered the signs of its long past. Many believed, he wrote, that Loughor was the Leucarum of the Roman road-books, and a coin of the Emperor Trajan had been found in the bed of the river, about two hundred yards west of the town.[[cite:f16b-lewis-loughor]]",
        "The Roman road from Nidum, at Neath, ran westward through the town, near a place still called Câdle, ‘the field of battle’, where some fight of long ago was thought to have been fought. The river could be forded for two hours before and two hours after low water.[[cite:f16b-lewis-loughor]]",
        "## A Borough of Portreeve and Aldermen",
        "Small as it was, Loughor was a borough by long custom, styled ‘the Portreeve, Aldermen, and Burgesses of the borough of Loughor’. It was governed by a steward, a portreeve, a recorder and twelve aldermen, with as many burgesses as there might be, and its officers included two serjeants-at-mace, an ale-taster and two haywards.[[cite:f16b-lewis-loughor]]",
        "The steward and the recorder were appointed by the Duke of Beaufort, lord of the borough. Each Michaelmas the portreeve was chosen from among the aldermen, and once he had qualified at the county quarter sessions he could act as a magistrate within the borough.[[cite:f16b-lewis-loughor]]",
        "Loughor had once been one of the boroughs that, together with Cardiff, sent a member to Parliament. Under the Reform Act of 1832 it became part of a new group of boroughs, with Swansea, Aberavon, Kenfig and Neath, which returned a member of its own.[[cite:f16b-lewis-loughor]]",
        "The town itself, Lewis admitted, was mostly plain to look at, but it had a few good houses. One of them, called the Sanctuary, was thought to have been part of the manor of Millwood, or St John, near Swansea, once the property of the Knights of St John of Jerusalem. The Loughor flowed on the north side of the town and the little Llyw on the south, and as the tide filled and emptied both rivers twice a day, the town was thought to be a remarkably healthy place.[[cite:f16b-lewis-loughor]]",
        "## A Port on the Burry River",
        "Below the bridge, for twelve miles to the sea, the river was called the Burry River. It could take ships of two hundred tons at high tide, and at spring tides there were eleven to fourteen feet of water at the wharfs, so the town traded chiefly with Ireland, with Devon and Cornwall, and with France. Fairs for livestock were held on the first Monday in June and on 10 October.[[cite:f16b-lewis-loughor]]",
        "The whole parish was rich in minerals. Several veins of good coal ran right through it from east to west, and they had been worked to depths of twenty to forty fathoms. There had once been chemical works and a zinc works, and across the river the Spytty copper works had lately opened again and were busier every year.[[cite:f16b-lewis-loughor]]",
        "An Act of some years before had brought a bridge over the Loughor and a turnpike road to Carmarthen, and the South Wales railway was then being built past the town, to cross the river just below the old bridge, where Brunel’s timber viaduct still stands.[[cite:f16b-lewis-loughor]] So the coal under the parish, the river at its door and the railway on its edge made the town where, a generation later, the young collier Evan Roberts grew up.",
    ],
    cy=[
        "## Y ffordd a’r rhyd",
        "Roedd tref Evan Roberts yn hen iawn eisoes pan ganed ef ynddi, a chasglodd Samuel Lewis, yn ysgrifennu yn 1849, arwyddion ei gorffennol hir. Credai llawer, meddai, mai Casllwchwr oedd Leucarum llyfrau ffyrdd y Rhufeiniaid, ac roedd darn arian o oes yr Ymerawdwr Trajan wedi’i gael yng ngwely’r afon, tua dau gan llath i’r gorllewin o’r dref.[[cite:f16b-lewis-loughor]]",
        "Âi’r ffordd Rufeinig o Nidum, yng Nghastell-nedd, tua’r gorllewin drwy’r dref, ger lle a elwir o hyd yn Câdle, ‘maes y frwydr’, lle tybid i ryw frwydr ers talwm gael ei hymladd. Gellid rhydio’r afon am ddwy awr cyn a dwy awr wedi’r distyll.[[cite:f16b-lewis-loughor]]",
        "## Bwrdeistref y porthfaer a’r henaduriaid",
        "Er mor fach ydoedd, roedd Casllwchwr yn fwrdeistref drwy hen arfer, a’i theitl oedd ‘Porthfaer, Henaduriaid a Bwrdeisiaid bwrdeistref Casllwchwr’. Fe’i llywodraethid gan stiward, porthfaer, cofiadur a deuddeg henadur, gyda chynifer o fwrdeisiaid ag a fyddai, ac ymhlith ei swyddogion roedd dau sarsiant byrllysg, profwr cwrw a dau feili’r caeau.[[cite:f16b-lewis-loughor]]",
        "Penodid y stiward a’r cofiadur gan Ddug Beaufort, arglwydd y fwrdeistref. Bob Gŵyl Fihangel dewisid y porthfaer o blith yr henaduriaid, ac wedi iddo gymhwyso yn sesiwn chwarter y sir gallai weithredu fel ynad o fewn y fwrdeistref.[[cite:f16b-lewis-loughor]]",
        "Bu Casllwchwr unwaith yn un o’r bwrdeistrefi a anfonai, ynghyd â Chaerdydd, aelod i’r Senedd. Dan Ddeddf Diwygio 1832 daeth yn rhan o grŵp newydd o fwrdeistrefi, gydag Abertawe, Aberafan, Cynffig a Chastell-nedd, a ddychwelai ei aelod ei hun.[[cite:f16b-lewis-loughor]]",
        "Plaen at ei gilydd oedd golwg y dref ei hun, cyfaddefodd Lewis, ond roedd ynddi ambell dŷ da. Tybid bod un ohonynt, o’r enw’r Sanctuary, wedi bod yn rhan o faenor Millwood, neu Sant Ioan, ger Abertawe, a fu unwaith yn eiddo i Farchogion Sant Ioan o Jerwsalem. Llifai’r Llwchwr ar ochr ogleddol y dref a’r Llyw fach ar y de, a chan fod y llanw’n llenwi ac yn gwagio’r ddwy afon ddwywaith y dydd, tybid bod y dref yn lle eithriadol o iach.[[cite:f16b-lewis-loughor]]",
        "## Porthladd ar yr afon",
        "Islaw’r bont, am ddeuddeng milltir hyd y môr, gelwid yr afon yn Burry River. Gallai gymryd llongau o ddau gant o dunelli ar benllanw, ac ar orllanw roedd unarddeg i bedair troedfedd ar ddeg o ddŵr wrth y glanfeydd, felly masnachai’r dref yn bennaf ag Iwerddon, â Dyfnaint a Chernyw, ac â Ffrainc. Cynhelid ffeiriau anifeiliaid ar y Llun cyntaf o Fehefin ac ar 10 Hydref.[[cite:f16b-lewis-loughor]]",
        "Roedd y plwyf cyfan yn gyfoethog mewn mwynau. Rhedai sawl gwythïen o lo da drwyddo o’r dwyrain i’r gorllewin, ac fe’u gweithiwyd hyd ddyfnder o ugain i ddeugain gwryd. Bu yno weithfeydd cemegol a gwaith sinc unwaith, a thros yr afon roedd gwaith copr yr Ysbyty newydd ailagor ac yn prysuro bob blwyddyn.[[cite:f16b-lewis-loughor]]",
        "Roedd Deddf rai blynyddoedd ynghynt wedi dod â phont dros y Llwchwr a ffordd dyrpeg i Gaerfyrddin, ac roedd rheilffordd De Cymru wrthi’n cael ei hadeiladu heibio i’r dref, i groesi’r afon ychydig islaw’r hen bont, lle saif traphont bren Brunel o hyd.[[cite:f16b-lewis-loughor]] Felly y glo dan y plwyf, yr afon wrth ei drws a’r rheilffordd ar ei hymyl a wnaeth y dref lle tyfodd y glöwr ifanc Evan Roberts, genhedlaeth yn ddiweddarach.",
    ],
)

# ---------- Dannie Abse ----------
ADD["person:dannie-abse"] = dict(
    en=[
        "## The Game",
        "Ninian Park gave Dannie Abse one of his best-loved poems. ‘The Game’ tells the story of a match of his Bluebirds there, and it opens with an invitation to the reader to join the crowd: ‘Follow to where the turnstiles click’. Through it run the memories of old games and old seasons, as the band at half-time plays the same tunes it played when the Bluebirds were once champions.[[cite:f16b-crew-abse]]",
        "## The Young Poet in London",
        "That boyhood in Cardiff stayed with him all his life, though it was in London that he became a poet. In 1943 he moved there to go on with his medical studies, at Westminster Hospital Medical School and later at King’s College, and he lived at 38 Aberdare Gardens in Swiss Cottage. Besides his studies and his writing he volunteered as a firefighter and played football for the King’s College team.[[cite:f16b-crew-abse]]",
        "In 1944 he went to a lecture by the poet Edmund Blunden, joined him for a drink afterwards and showed him his poems, and Blunden praised them. For the first time Dannie read his poems to his parents. His father was less moved than Blunden: ‘I don’t care if he’s Homer. He’s got to earn a living.’[[cite:f16b-crew-abse]]",
        "In June 1946 the publisher Hutchinson accepted his first book, After Every Green Thing, which took its title from the Book of Job. It did not appear until 1949, by which time he had revised it.[[cite:f16b-crew-abse]]",
        "## Golders Green and Ogmore",
        "From 1955 the Abses made their home in Golders Green, and the London suburb gave its name to one of his best books. Poems, Golders Green was chosen as the Poetry Book Society’s Choice in 1962, by judges who were the poets Ted Hughes and Anthony Thwaite.[[cite:f16b-crew-abse]]",
        "But Wales was never far away. Cardiff and Ogmore-by-Sea, where his parents had taken their holidays, were always especially dear to him, and in 1972 he bought a second home at Ogmore, which became the setting of many poems. In 1973–74 he spent a year at Princeton University in America as writer-in-residence and Senior Fellow in the Humanities.[[cite:f16b-crew-abse]]",
        "## White Coat, Purple Coat",
        "In 1989 he gathered poems from across his career into White Coat, Purple Coat. The title speaks of his two callings, the doctor’s white coat and the poet’s purple, and most of the poems in it are about medicine. Abse saw the two crafts as close kin: medicine, he said, asks for precision and clear definition, and so does poetry.[[cite:f16b-crew-abse]]",
        "In 1997 came Welsh Retrospective, a choice of his poems of Wales, which includes ‘The Game’ and his poems of Ogmore and Caerleon, and which is still read in Welsh schools for the A level.[[cite:f16b-crew-abse]]",
        "## The Second Flowering",
        "Abse belonged to the generation that critics call the Second Flowering of Welsh writing in English, following the first, of Dylan Thomas’s day. With him stand Gillian Clarke, Tony Curtis, John Tripp, John Ormond, Sally Roberts Jones and Tony Conran.[[cite:f16b-crew-abse]]",
        "Several of them, Abse, Conran, Roberts Jones, Ormond and Tripp, spent years of their lives in London, for there was little work in Wales just after the Second World War.[[cite:f16b-crew-abse]] Yet like Abse, with his chest clinic in London and his heart in Cardiff and Ogmore, they wrote of Wales all their lives, and the boy from Whitchurch Road who once followed the Bluebirds through the turnstiles became one of its finest voices.",
    ],
    cy=[
        "## The Game",
        "Rhoddodd Parc Ninian un o’i gerddi mwyaf annwyl i Dannie Abse. Mae ‘The Game’ yn adrodd hanes gêm gan ei Adar Gleision yno, ac mae’n agor drwy wahodd y darllenydd i ymuno â’r dorf: ‘Follow to where the turnstiles click’. Drwyddi rhed atgofion am hen gêmau a hen dymhorau, wrth i’r band ar hanner amser chwarae’r un alawon ag a chwaraeai pan oedd yr Adar Gleision yn bencampwyr unwaith.[[cite:f16b-crew-abse]]",
        "## Y bardd ifanc yn Llundain",
        "Arhosodd y bachgendod hwnnw yng Nghaerdydd gydag ef ar hyd ei oes, er mai yn Llundain y daeth yn fardd. Yn 1943 symudodd yno i barhau â’i astudiaethau meddygol, yn Ysgol Feddygol Ysbyty Westminster ac yn ddiweddarach yng Ngholeg y Brenin, a bu’n byw yn 38 Aberdare Gardens yn Swiss Cottage. Heblaw ei astudiaethau a’i ysgrifennu bu’n ddyn tân gwirfoddol ac yn chwarae pêl-droed i dîm Coleg y Brenin.[[cite:f16b-crew-abse]]",
        "Yn 1944 aeth i ddarlith gan y bardd Edmund Blunden, ymuno ag ef am ddiod wedyn a dangos ei gerddi iddo, a chanmolodd Blunden hwy. Am y tro cyntaf darllenodd Dannie ei gerddi i’w rieni. Roedd ei dad yn llai brwd na Blunden: ‘Does dim ots gen i os yw e’n Homer. Rhaid iddo ennill bywoliaeth.’[[cite:f16b-crew-abse]]",
        "Ym Mehefin 1946 derbyniodd y cyhoeddwr Hutchinson ei lyfr cyntaf, After Every Green Thing, a gymerodd ei deitl o Lyfr Job. Ni ymddangosodd tan 1949, ac erbyn hynny roedd wedi’i ddiwygio.[[cite:f16b-crew-abse]]",
        "## Golders Green ac Aberogwr",
        "O 1955 gwnaeth teulu Abse eu cartref yn Golders Green, a rhoddodd y faestref honno yn Llundain ei henw i un o’i lyfrau gorau. Dewiswyd Poems, Golders Green yn Ddewis Cymdeithas y Llyfr Barddoniaeth yn 1962, gan feirniaid a oedd yn neb llai na’r beirdd Ted Hughes ac Anthony Thwaite.[[cite:f16b-crew-abse]]",
        "Ond nid oedd Cymru byth ymhell. Roedd Caerdydd ac Aberogwr, lle bu ei rieni’n treulio’u gwyliau, yn arbennig o annwyl iddo bob amser, ac yn 1972 prynodd ail gartref yn Aberogwr, a ddaeth yn gefndir i lawer o gerddi. Yn 1973–74 treuliodd flwyddyn ym Mhrifysgol Princeton yn America yn awdur preswyl ac yn Uwch Gymrawd yn y Dyniaethau.[[cite:f16b-crew-abse]]",
        "## White Coat, Purple Coat",
        "Yn 1989 casglodd gerddi o bob rhan o’i yrfa yn White Coat, Purple Coat. Mae’r teitl yn sôn am ei ddwy alwedigaeth, côt wen y meddyg a phorffor y bardd, ac am feddygaeth y mae’r rhan fwyaf o’r cerddi ynddi. Gwelai Abse y ddwy grefft yn perthyn yn agos: mae meddygaeth, meddai, yn gofyn manylder a diffinio clir, a barddoniaeth hefyd.[[cite:f16b-crew-abse]]",
        "Yn 1997 daeth Welsh Retrospective, detholiad o’i gerddi am Gymru, sy’n cynnwys ‘The Game’ a’i gerddi am Aberogwr a Chaerllion, ac a ddarllenir o hyd yn ysgolion Cymru ar gyfer Safon Uwch.[[cite:f16b-crew-abse]]",
        "## Yr Ail Flodeuo",
        "Perthynai Abse i’r genhedlaeth a eilw beirniaid yn Ail Flodeuo llên Saesneg Cymru, yn dilyn y cyntaf, yn nydd Dylan Thomas. Gydag ef saif Gillian Clarke, Tony Curtis, John Tripp, John Ormond, Sally Roberts Jones a Tony Conran.[[cite:f16b-crew-abse]]",
        "Treuliodd sawl un ohonynt, Abse, Conran, Roberts Jones, Ormond a Tripp, flynyddoedd o’u bywydau yn Llundain, gan nad oedd fawr o waith yng Nghymru yn union wedi’r Ail Ryfel Byd.[[cite:f16b-crew-abse]] Eto fel Abse, a’i glinig yn Llundain a’i galon yng Nghaerdydd ac Aberogwr, ysgrifennent am Gymru ar hyd eu hoes, a daeth y bachgen o Heol yr Eglwys Newydd a ddilynai’r Adar Gleision drwy’r gatiau tro yn un o’i lleisiau gorau.",
    ],
)
