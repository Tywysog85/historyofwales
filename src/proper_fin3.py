"""Proper sources replacing the old Wikipedia chips (Ifan, 17 Nov 2026), group fin3: place_grow_tudor, place_grow_saints, place_grow_saints_b, place_grow_today, place_grow_industrial, place_grow_industrial_b, place_grow_glyndwr, place_grow_glyndwr_b, place_grow_medieval, place_grow_medieval_c, place_grow_britons, place_grow_kings, place_grow_ancient, welshtexts_b/c/g/h/i/j, slate_en, slate_cy, trail_rich."""
CITES = {}

_DWB_BY = lambda en, cy=None: (en + ", Dictionary of Welsh Biography, National Library of Wales", (cy or en) + ", Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")

CITES["fin3-act-1994"] = dict(short=("Local Government (Wales) Act 1994", "Deddf Llywodraeth Leol (Cymru) 1994"),
    t="Local Government (Wales) Act 1994, Schedule 1: The New Principal Areas",
    by=("UK Parliament, legislation.gov.uk (The National Archives)", "Senedd y DU, legislation.gov.uk (Yr Archifau Cenedlaethol)"),
    note=("Schedule 1 of the Act sets out the new counties of Wales: Powys is the districts of Montgomeryshire, Radnorshire and Brecknock, together with the communities of Llanrhaeadr-ym-Mochnant, Llansilin and Llangedwyn taken from the district of Glyndŵr in Clwyd.",
          "Mae Atodlen 1 y Ddeddf yn gosod siroedd newydd Cymru: Powys yw dosbarthau Maldwyn, Maesyfed a Brycheiniog, ynghyd â chymunedau Llanrhaeadr-ym-Mochnant, Llansilin a Llangedwyn a gymerwyd o ddosbarth Glyndŵr yng Nghlwyd."),
    url="https://www.legislation.gov.uk/ukpga/1994/19/schedule/1", lang="en")

CITES["fin3-dwb-isaacthomas"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="THOMAS, ISAAC (1911-2004), minister (Independents) and college lecturer",
    by=_DWB_BY("John Tudno Williams"),
    note=("Isaac Thomas became the prime authority on the history of the translation of the Scriptures into Welsh; he wrote Y Testament Newydd Cymraeg 1551-1620 (1976) and Yr Hen Destament Cymraeg 1551-1620 (1988), and for the four hundredth anniversary of William Morgan’s translation in 1988 the bilingual William Morgan and His Bible.",
          "Daeth Isaac Thomas yn brif awdurdod ar hanes cyfieithu’r Ysgrythurau i’r Gymraeg; ysgrifennodd Y Testament Newydd Cymraeg 1551-1620 (1976) ac Yr Hen Destament Cymraeg 1551-1620 (1988), ac ar gyfer pedwar canmlwyddiant cyfieithiad William Morgan yn 1988 y gyfrol ddwyieithog William Morgan and His Bible."),
    url="https://biography.wales/article/s8-THOM-ISA-1911", url_cy="https://bywgraffiadur.cymru/article/s8-THOM-ISA-1911")

CITES["fin3-dwb-symonds"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="SYMONDS, RICHARD (1609 - ?), Puritan preacher",
    by=_DWB_BY("Thomas Richards"),
    note=("In 1646 Parliament resolved to evangelize South Wales and sent three missionaries there, Henry Walter, Walter Cradock and Richard Symonds, all three to preach in Welsh and each to have £100 a year from the lands of the disendowed dean and chapter.",
          "Yn 1646 penderfynodd y Senedd efengylu De Cymru ac anfonodd dri chenhadwr yno, Henry Walter, Walter Cradock a Richard Symonds, y tri i bregethu yn Gymraeg a phob un i gael £100 y flwyddyn o diroedd y deon a’r cabidwl a ddadwaddolwyd."),
    url="https://biography.wales/article/s-SYMO-RIC-1609", url_cy="https://bywgraffiadur.cymru/article/s-SYMO-RIC-1609")

CITES["fin3-cadw-gwydiruchaf"] = dict(short=("Cadw", "Cadw"), t="Capel Gwydir Uchaf",
    by=("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
    note=("Sir Richard Wynn of Gwydir built the chapel as his private place of worship; begun in 1673, it blends Gothic and Renaissance styles, with a pulpit carved with figures and a painted ceiling of angels, doves, cherubs and the sun, moon and stars.",
          "Cododd Syr Richard Wynn o Wydir y capel yn addoldy preifat iddo’i hun; fe’i dechreuwyd yn 1673, ac mae’n cyfuno arddulliau Gothig a Dadeni, â phulpud wedi’i gerfio â ffigurau a nenfwd wedi’i baentio ag angylion, colomennod, cerwbiaid a’r haul, y lleuad a’r sêr."),
    url="https://cadw.gov.wales/visit/places-to-visit/capel-gwydir-uchaf", lang="en")

CITES["fin3-star-erddig"] = dict(short=("Shropshire Star", "Shropshire Star"), t="Retiring head gardener honoured to join pantheon of ‘household names’ at Welsh country house",
    by=("Megan Jones, Shropshire Star (1 May 2024)", "Megan Jones, Shropshire Star (1 Mai 2024)"),
    note=("For nearly 200 years the household staff at Erddig were recorded in a unique collection of portraits, photographs and verses: the Yorke family began in 1791 to commemorate them with painted portraits, photographs and poems hung in the servants’ hall and corridor; the last before 2024 was the gamekeeper Alfred Thomas, with a poem written in 1920 by Philip Yorke II.",
          "Am bron i 200 mlynedd cofnodwyd staff y tŷ yn Erddig mewn casgliad unigryw o bortreadau, ffotograffau a phenillion: dechreuodd teulu Yorke yn 1791 eu coffáu â phortreadau wedi’u paentio, ffotograffau a cherddi a grogwyd yn neuadd a choridor y gweision; yr olaf cyn 2024 oedd y cipar Alfred Thomas, â cherdd a ysgrifennodd Philip Yorke II yn 1920."),
    url="https://www.shropshirestar.com/entertainment/attractions/2024/05/01/retiring-head-gardener-honoured-to-join-pantheon-of-household-names-at-welsh-country-house", lang="en")

CITES["fin3-cadw-croeslwyd"] = dict(short=("Cadw scheduled monument", "Heneb gofrestredig Cadw"), t="Cross on Croes Lwyd Farm, Raglan (scheduled monument MM156)",
    by=("Cadw scheduled monument description, as published by Ancient Monuments UK", "Disgrifiad Cadw o’r heneb gofrestredig, fel y’i cyhoeddwyd gan Ancient Monuments UK"),
    note=("A free-standing medieval cross in a cottage garden on Broom Lane, Raglan, scheduled in 1962: an octagonal shaft 1.2 m high and a worn, short-armed cross head about 0.5 m high, carved from one stone; one of the few crosses in south-east Wales whose shaft and head survived the Reformation.",
          "Croes ganoloesol ar ei phen ei hun mewn gardd bwthyn ar Broom Lane, Rhaglan, a gofrestrwyd yn 1962: coes wythochrog 1.2 m o uchder a phen croes treuliedig â breichiau byr tua 0.5 m o uchder, wedi’u cerfio o un garreg; un o’r ychydig groesau yn ne-ddwyrain Cymru y goroesodd eu coes a’u pen y Diwygiad."),
    url="https://ancientmonuments.uk/129165-cross-on-croes-lwyd-farm-raglan", lang="en")

CITES["fin3-nwpw-site"] = dict(short=("North Wales Pilgrim’s Way", "Taith Pererin Gogledd Cymru"), t="Taith Pererin Gogledd Cymru ~ North Wales Pilgrim’s Way",
    by=("The North Wales Pilgrim’s Way (the trail’s own website)", "Taith Pererin Gogledd Cymru (gwefan y daith ei hun)"),
    note=("The trail’s own website, in Welsh and English: its patron is Dr Rowan Williams, Lord Williams of Oystermouth, former Archbishop of Canterbury; it offers routes and maps, guide books and a pilgrim passport.",
          "Gwefan y daith ei hun, yn Gymraeg ac yn Saesneg: ei noddwr yw Dr Rowan Williams, yr Arglwydd Williams o Ystumllwynarth, cyn-Archesgob Caergaint; mae’n cynnig llwybrau a mapiau, llyfrau tywys a phasbort pererin."),
    url="https://www.pilgrims-way-north-wales.org/index.html")

CITES["fin3-tes-glasshouse"] = dict(short=("Tes Magazine", "Tes Magazine"), t="Norman’s greenhouse effect",
    by=("Carolyn O’Grady, Tes Magazine (22 September 2000)", "Carolyn O’Grady, Tes Magazine (22 Medi 2000)"),
    note=("The garden, open since May 2000 and built for £43.3 million, has the world’s largest single-span glasshouse, designed by Norman Foster: an elliptical canopy of 4,800 square metres, tilted by seven degrees to the sun, with 785 glass panes; it is dedicated to plants of Mediterranean climates, from parts of Europe, North and South Africa, the Canaries, Australia, California and Chile, and a biomass furnace burning wood heats it.",
          "Mae gan yr ardd, a agorodd ym Mai 2000 ac a godwyd am £43.3 miliwn, dŷ gwydr un rhychwant mwyaf y byd, wedi’i gynllunio gan Norman Foster: canopi eliptig o 4,800 metr sgwâr, wedi’i ogwyddo saith gradd at yr haul, â 785 o baenau gwydr; fe’i cysegrwyd i blanhigion hinsawdd y Môr Canoldir, o rannau o Ewrop, Gogledd a De Affrica, yr Ynysoedd Dedwydd, Awstralia, California a Chile, ac mae ffwrnais fiomas sy’n llosgi pren yn ei wresogi."),
    url="https://www.tes.com/magazine/archive/normans-greenhouse-effect", lang="en")

CITES["fin3-dp-enlli"] = dict(short=("Daily Post", "Daily Post"), t="North Wales Hidden Histories: Is Bardsey Island home to remains of 20,000 saints?",
    by=("Steve Bagnall, Daily Post / North Wales Live (8 April 2017)", "Steve Bagnall, Daily Post / North Wales Live (8 Ebrill 2017)"),
    note=("Bardsey lies two miles off Llŷn; Saint Cadfan founded its monastery in the sixth century, and three pilgrimages to Bardsey were said to equal one to Rome; after the dissolution in 1537 the island was left to ‘pirates and marauders’ until farming and fishing communities settled there in the mid-18th century; in the 19th and early 20th centuries the small community had its own line of ‘kings of Enlli’, among them John Williams II and Love Pritchard; the Bardsey Bird and Field Observatory works on the island.",
          "Mae Enlli ddwy filltir oddi ar Lŷn; sefydlodd Sant Cadfan ei fynachlog yn y chweched ganrif, a dywedid bod tair pererindod i Enlli gyfwerth ag un i Rufain; wedi’r diddymu yn 1537 gadawyd yr ynys i ‘fôr-ladron ac ysbeilwyr’ nes i gymunedau ffermio a physgota ymsefydlu yno yng nghanol y ddeunawfed ganrif; yn y bedwaredd ganrif ar bymtheg a dechrau’r ugeinfed roedd gan y gymuned fach ei llinach ei hun o ‘frenhinoedd Enlli’, yn eu plith John Williams II a Love Pritchard; mae Gwylfa Adar a Maes Enlli yn gweithio ar yr ynys."),
    url="https://www.dailypost.co.uk/news/north-wales-hidden-histories-bardsey-12856837", lang="en")

CITES["fin3-heneb-bardsey"] = dict(short=("Gwynedd Archaeological Trust", "Ymddiriedolaeth Archaeolegol Gwynedd"), t="Bardsey/Ynys Enlli (Llŷn historic landscape characterisation)",
    by=("Gwynedd Archaeological Trust (now Heneb), archived 2010", "Ymddiriedolaeth Archaeolegol Gwynedd (Heneb bellach), archif 2010"),
    note=("Among the island’s key historic landscape features it lists ‘a comprehensive exercise in Victorian estate management’, the neat enclosed fields and farmhouses of the western plain; the Bodfel family held Bardsey until 1722, and thirty years later Sir John Wynn of Glynllifon acquired it, and it stayed in his family for some two hundred years.",
          "Ymhlith nodweddion pwysicaf tirwedd hanesyddol yr ynys mae’n rhestru ‘ymarfer cynhwysfawr mewn rheoli ystad yn oes Fictoria’, caeau taclus caeedig a ffermdai’r gwastadedd gorllewinol; daliodd teulu Bodfel Enlli hyd 1722, a deng mlynedd ar hugain yn ddiweddarach daeth i feddiant Syr John Wynn o Lynllifon, ac arhosodd yn ei deulu am ryw ddau gan mlynedd."),
    url="https://web.archive.org/web/20100216010832/http://www.heneb.co.uk/llynhlc/llynhlcareasenglish/Bardsey1.html", lang="en")

CITES["fin3-dp-llanfair"] = dict(short=("Daily Post", "Daily Post"), t="The ‘real’ story behind the Welsh village with the longest place name in Europe",
    by=("Daily Post / North Wales Live (17 September 2022)", "Daily Post / North Wales Live (17 Medi 2022)"),
    note=("According to Sir John Morris-Jones, the Welsh grammarian, academic and poet, a clever local tailor made up the long name for the village’s railway station in 1869 to bring visitors to the village; Sir John never revealed the tailor’s name; a directory of a few years earlier gives the shorter form Llanfairpwllgwyngyllgogerbwlltysiliogogo.",
          "Yn ôl Syr John Morris-Jones, y gramadegydd, yr ysgolhaig a’r bardd, teiliwr lleol clyfar a luniodd yr enw hir ar gyfer gorsaf reilffordd y pentref yn 1869 i ddenu ymwelwyr; ni ddatgelodd Syr John enw’r teiliwr erioed; mae cyfeiriadur o ychydig flynyddoedd ynghynt yn rhoi’r ffurf fyrrach Llanfairpwllgwyngyllgogerbwlltysiliogogo."),
    url="https://www.dailypost.co.uk/news/nostalgia/real-story-behind-welsh-village-25033598", lang="en")

CITES["fin3-pcw-bowles"] = dict(short=("People’s Collection Wales", "Casgliad y Werin Cymru"), t="‘The depositions, arguments and judgement in the cause of the church-wardens of Trefdraeth …’ (1773)",
    by=("National Library of Wales item on People’s Collection Wales, after Geraint H. Jenkins, Cadw Tŷ Mewn Cwmwl Tystion (1990)", "Eitem Llyfrgell Genedlaethol Cymru ar Gasgliad y Werin Cymru, ar sail Geraint H. Jenkins, Cadw Tŷ Mewn Cwmwl Tystion (1990)"),
    note=("The pamphlet published by the Honourable Society of Cymmrodorion in 1773 on the case of Thomas Bowles, an elderly Englishman who spoke only English, made priest of Trefdraeth and Llangwyfan in Anglesey in 1766, when only five of the 500 parishioners could speak or understand English; the parishioners petitioned against him, and in 1773 the case came to the Court of Arches in London, where the judge, Dr George Hay, found the appointment against the Act of 1563 for translating the Bible, the Act of Uniformity of 1662 and the twenty-fourth article of the Church of England; Bowles kept his post, but it was a symbolic victory for the parishioners; he died in August 1773, and in November the Welsh-speaking Richard Griffith was made their priest.",
          "Y llyfryn a gyhoeddodd Anrhydeddus Gymdeithas y Cymmrodorion yn 1773 am achos Thomas Bowles, Sais uniaith oedrannus a benodwyd yn offeiriad Trefdraeth a Llangwyfan, Môn, yn 1766, pan nad oedd ond pump o’r 500 o blwyfolion yn medru siarad neu ddeall Saesneg; deisebodd y plwyfolion yn ei erbyn, ac yn 1773 daeth yr achos i Lys y Bwâu yn Llundain, lle barnodd Dr George Hay fod y penodiad yn groes i Ddeddf Cyfieithu’r Beibl 1563, Deddf Unffurfiaeth 1662 a phedwaredd erthygl ar hugain Eglwys Loegr; cadwodd Bowles ei swydd, ond roedd yn fuddugoliaeth symbolaidd i’r plwyfolion; bu farw ym mis Awst 1773, ac ym mis Tachwedd penodwyd y Cymro Cymraeg Richard Griffith yn offeiriad iddynt."),
    url="https://www.casgliadywerin.cymru/items/9086", url_cy="https://www.casgliadywerin.cymru/items/9086")

CITES["fin3-argus-chepstow"] = dict(short=("South Wales Argus", "South Wales Argus"), t="Dr Who past and present, Matt Smith and David Tennant, film at Chepstow Castle",
    by=("South Wales Argus (2013)", "South Wales Argus (2013)"),
    note=("The Doctor Who cast and crew, David Tennant and Matt Smith among them, filmed at Chepstow Castle for the show’s fiftieth anniversary special, while the castle stayed open to visitors.",
          "Bu cast a chriw Doctor Who, David Tennant a Matt Smith yn eu plith, yn ffilmio yng Nghastell Cas-gwent ar gyfer rhaglen arbennig hanner canmlwyddiant y gyfres, a’r castell yn dal ar agor i ymwelwyr."),
    url="https://www.southwalesargus.co.uk/news/10367245.Dr_Who_past_and_present_film_at_Chepstow_Castle/", lang="en")

CITES["fin3-rowing1958"] = dict(short=("History of Australian Rowing", "Hanes Rhwyfo Awstralia"), t="1958 Cardiff British Empire and Commonwealth Games",
    by=("History of Australian Rowing (rowinghistory-aus.info)", "Hanes Rhwyfo Awstralia (rowinghistory-aus.info)"),
    note=("The rowing of the 1958 British Empire and Commonwealth Games at Cardiff was raced on Lake Padarn in Wales in July 1958, the finals in rough water; the Games were the largest sporting event ever held in Wales.",
          "Rhwyfwyd rasys Gemau’r Ymerodraeth Brydeinig a’r Gymanwlad 1958 yng Nghaerdydd ar Lyn Padarn yng Nghymru ym mis Gorffennaf 1958, a’r rowndiau terfynol ar ddŵr garw; y Gemau oedd y digwyddiad chwaraeon mwyaf a gynhaliwyd erioed yng Nghymru."),
    url="https://www.rowinghistory-aus.info/commonwealth-games/1958-cardiff", lang="en")

CITES["fin3-dp-snowdonpaths"] = dict(short=("Daily Post", "Daily Post"), t="What to expect on the five top routes to the summit of Snowdon",
    by=("Eryl Crump, Daily Post / North Wales Live (15 April 2022)", "Eryl Crump, Daily Post / North Wales Live (15 Ebrill 2022)"),
    note=("The Llanberis Path is the longest and most gradual of the main paths to the summit of Yr Wyddfa, with views of Cwm Brwynog, Llanberis and across the Menai Strait to Anglesey.",
          "Llwybr Llanberis yw’r hiraf a’r mwyaf graddol o’r prif lwybrau i gopa’r Wyddfa, â golygfeydd o Gwm Brwynog, Llanberis a thros y Fenai i Fôn."),
    url="https://www.dailypost.co.uk/news/north-wales-news/five-best-routes-summit-snowdon-23523098", lang="en")

CITES["fin3-gutorglyn-soldiers"] = dict(short=("Guto’r Glyn’s Wales", "Cymru Guto’r Glyn"), t="Welsh soldiers",
    by=("Guto’r Glyn’s Wales (gutorglyn.net)", "Cymru Guto’r Glyn (gutorglyn.net)"),
    note=("Sir Hywel ap Gruffudd won praise and renown at Poitiers, and there is a tradition that it was he who captured the king of France there; he gained the nickname ‘Sir Hywel of the Axe’ and is said to have been rewarded with, among other things, a special ration of food for his axe; he was made constable of Cricieth castle in 1359, and Iolo Goch’s poem praising him says he was present when the French king was captured: ‘he was a barber like Erbin’s son with spear and sword’.",
          "Enillodd Syr Hywel ap Gruffudd glod yn Poitiers, ac mae traddodiad mai ef a ddaliodd frenin Ffrainc yno; cafodd yr enw ‘Syr Hywel y Fwyall’, a dywedir iddo gael, ymhlith pethau eraill, ddogn arbennig o fwyd i’w fwyell; gwnaed ef yn gwnstabl castell Cricieth yn 1359, ac mae cerdd Iolo Goch i’w foli’n dweud ei fod yno pan ddaliwyd brenin Ffrainc: ‘Barbwr fu fal mab Erbin / Â gwayw a chledd’."),
    url="https://www.gutorglyn.net/gutoswales/ygad-100mlynedd-milwyr.php", lang="en")

CITES["fin3-gutorglyn-dafydd"] = dict(short=("Guto’r Glyn.net", "Guto’r Glyn.net"), t="Abbot Dafydd ab Owain of Strata Marcella, fl. c. 1480/5–d. 1513",
    by=("Guto’r Glyn.net, patrons and poets", "Guto’r Glyn.net, noddwyr a beirdd"),
    note=("Abbot Dafydd ab Owain was the ecclesiastical patron par excellence: twenty-three poems to him survive by at least fourteen poets, and the great number asking for horses suggests he was a notable breeder; Tudur Aled composed more poems to him than any other poet, among them several to request a horse, and probably one on behalf of Lewys ap Madog (TA poem CVI).",
          "Yr Abad Dafydd ab Owain oedd y noddwr eglwysig pennaf: mae tair cerdd ar hugain iddo wedi goroesi gan o leiaf bedwar bardd ar ddeg, ac mae nifer mawr y cerddi i ofyn meirch yn awgrymu ei fod yn fridiwr nodedig; canodd Tudur Aled fwy o gerddi iddo nag unrhyw fardd arall, yn eu plith sawl un i ofyn march, ac yn ôl pob tebyg un ar ran Lewys ap Madog (TA cerdd CVI)."),
    url="https://www.gutorglyn.net/gutorglyn/name/?n=na02&lang=eng", lang="en")

CITES["fin3-chester-eos"] = dict(short=("Mapping Medieval Chester", "Mapping Medieval Chester"), t="Elegy for a Poet killed near Chester",
    by=("Helen Fulton (ed.), Mapping Medieval Chester", "Helen Fulton (gol.), Mapping Medieval Chester"),
    note=("Notes on a Welsh elegy compare it with a similar poem by Dafydd ab Edmwnd (fl. c. 1450–1498) lamenting the death of a harpist, Siôn Eos, who was hanged at Chirk for killing a man in a pub brawl.",
          "Mae’r nodiadau ar farwnad Gymraeg yn ei chymharu â cherdd debyg gan Dafydd ab Edmwnd (fl. c. 1450–1498) yn galaru am y telynor Siôn Eos, a grogwyd yn y Waun am ladd dyn mewn ffrwgwd mewn tafarn."),
    url="https://medievalchester.ac.uk/texts/facing/wp_04.html", lang="en")

CITES["fin3-parry-eos"] = dict(short=("Gwynedd Parry", "Gwynedd Parry"), t="Concepts of Law and Justice in Medieval Welsh Poetry: reflections on Dafydd ab Edmwnd’s elegy to Siôn Eos",
    by=("Gwynedd Parry, Proceedings of the Harvard Celtic Colloquium 40 (2021), pp. 344–375", "Gwynedd Parry, Proceedings of the Harvard Celtic Colloquium 40 (2021), tt. 344–375"),
    note=("A study by Gwynedd Parry of Swansea University of the ideas of law and justice in Dafydd ab Edmwnd’s elegy for Siôn Eos (record in Swansea University’s Cronfa repository).",
          "Astudiaeth gan Gwynedd Parry o Brifysgol Abertawe o syniadau am gyfraith a chyfiawnder ym marwnad Dafydd ab Edmwnd i Siôn Eos (cofnod yn ystorfa Cronfa Prifysgol Abertawe)."),
    url="https://cronfa.swansea.ac.uk/Record/cronfa63182/Details", lang="en")

CITES["fin3-nlw-colan"] = dict(short=("National Library of Wales", "Llyfrgell Genedlaethol Cymru"), t="Llyfr Colan (Peniarth MS 30)",
    by=("National Library of Wales Archives and Manuscripts catalogue", "Catalog Archifau a Llawysgrifau Llyfrgell Genedlaethol Cymru"),
    note=("Peniarth MS 30, Llyfr Colan, mid-thirteenth century: a version of the Laws of Hywel Dda in Welsh by a single scribe; 90 leaves of vellum, formerly Hengwrt MS 12; a digital copy is available.",
          "Llawysgrif Peniarth 30, Llyfr Colan, canol y drydedd ganrif ar ddeg: fersiwn o Gyfreithiau Hywel Dda yn Gymraeg gan un ysgrifydd; 90 dalen o femrwn, gynt Llawysgrif Hengwrt 12; mae copi digidol ar gael."),
    url="https://archives.library.wales/index.php/llyfr-colan", lang="en")

CITES["fin3-swwell-museum"] = dict(short=("St Winefride’s Well", "Ffynnon Gwenfrewi"), t="Museum & Library",
    by=("St Winefride’s Well, Holywell (stwinefrideswell.org.uk)", "Ffynnon Gwenfrewi, Treffynnon (stwinefrideswell.org.uk)"),
    note=("The museum at the well keeps a significant portion of a wooden reliquary casket of about 800, the Arch Gwenfrewi, ‘St Winefride’s Shrine’: the only such survival from early medieval Wales, it appears to be the earliest surviving material witness to the cult of a native saint in Wales; with it is a dug-out oak chest from Gwytherin, perhaps of the thirteenth century, apparently made to hold the Arch.",
          "Mae amgueddfa’r ffynnon yn cadw rhan sylweddol o greirfa bren o tua 800, Arch Gwenfrewi: yr unig un o’i bath sydd wedi goroesi o Gymru’r Oesoedd Canol cynnar, ac mae’n ymddangos mai hi yw’r tyst materol cynharaf i gwlt sant brodorol yng Nghymru; gyda hi mae cist dderw o Wytherin, o’r drydedd ganrif ar ddeg efallai, a wnaed, mae’n debyg, i ddal yr Arch."),
    url="https://www.stwinefrideswell.org.uk/museum--library.html", lang="en")

CITES["fin3-wc-blaenau"] = dict(short=("Welsh Country", "Welsh Country"), t="Blaenau Ffestiniog – The Town That Roofed The World – Part 1",
    by=("Welsh Country magazine (22 August 2024)", "cylchgrawn Welsh Country (22 Awst 2024)"),
    note=("Slate begins as mud on the seabed, changed by pressure, heat and upheaval over more than 500 million years; Welsh slate comes from three geological ages, the Cambrian, the Ordovician and the Silurian; in the spring of 1842 a great fire swept through Hamburg, beginning in the Deichstrasse in the early hours of 5 May and burning until 8 May, and the rebuilding of the city created an unprecedented demand for Welsh slate.",
          "Mae llechfaen yn dechrau’n llaid ar wely’r môr, wedi’i newid gan bwysau, gwres a chynnwrf dros fwy na 500 miliwn o flynyddoedd; daw llechi Cymru o dri chyfnod daearegol, y Cambriaidd, yr Ordofigaidd a’r Silwraidd; yng ngwanwyn 1842 ysgubodd tân mawr drwy Hamburg, gan ddechrau yn y Deichstrasse yn oriau mân 5 Mai a llosgi hyd 8 Mai, a chreodd ailgodi’r ddinas alw digynsail am lechi Cymru."),
    url="https://www.welshcountry.co.uk/blaenau-ffestiniog-the-town-that-roofed-the-world-part-1/", lang="en")

CITES["fin3-pritchard-slate"] = dict(short=("Pritchard, Welsh slate industry", "Pritchard, y diwydiant llechi"), t="Historical aspects of the Welsh slate industry: the expansionist period",
    by=("D. Dylan Pritchard, Quarry Managers’ Journal (March 1944), on slateroof.co.uk", "D. Dylan Pritchard, Quarry Managers’ Journal (Mawrth 1944), ar slateroof.co.uk"),
    note=("British slate output is estimated at 45,000 tons in 1793; in 1794 a 20 per cent ad valorem tax was laid on all slate carried coastwise, while slate shipped to Ireland went free; Penrhyn and Dinorwig, which made 57 per cent of the output of North Wales in 1793 and shipped 63 per cent of it coastwise, bore the brunt, and Caernarfonshire’s output fell from 23,130 tons in 1793 to 18,440 three years later; in 1831 the duty on sea-borne coal was repealed and the slate tax with it, after which the use of slate for roofing grew greatly.",
          "Amcangyfrifir bod Prydain yn cynhyrchu 45,000 tunnell o lechi yn 1793; yn 1794 gosodwyd treth o 20 y cant ar werth yr holl lechi a gludid ar hyd yr arfordir, ond âi llechi i Iwerddon yn ddi-dreth; y Penrhyn a Dinorwig, a wnâi 57 y cant o gynnyrch Gogledd Cymru yn 1793 ac a anfonai 63 y cant ohono ar hyd yr arfordir, a ddioddefodd waethaf, a syrthiodd cynnyrch Sir Gaernarfon o 23,130 tunnell yn 1793 i 18,440 dair blynedd yn ddiweddarach; yn 1831 diddymwyd y doll ar lo a gludid ar y môr a’r dreth ar lechi gyda hi, ac wedi hynny tyfodd y defnydd o lechi ar doeau’n fawr."),
    url="http://www.slateroof.co.uk/Expansion_1.html", lang="en")

CITES["fin3-coflein-penrhyn-work"] = dict(short=("Coflein", "Coflein"), t="Chwarel y Penrhyn (NPRN 40564), site description",
    by=("Coflein, the online catalogue of the Royal Commission on the Ancient and Historical Monuments of Wales", "Coflein, catalog ar-lein Comisiwn Brenhinol Henebion Cymru"),
    note=("Conditions in the quarries were life-threatening: the quarrymen were suspended from ropes along the rock face and used explosives to remove large slabs of rock, and many who escaped loss of limb or life developed silicosis, as tiny particles of dust from splitting slates settled in their lungs.",
          "Roedd yr amodau yn y chwareli’n beryglus i fywyd: crogai’r chwarelwyr ar raffau ar hyd wyneb y graig a defnyddio ffrwydron i ryddhau slabiau mawr o graig, a chafodd llawer a ddihangodd rhag colli aelod neu fywyd y silicosis, wrth i ronynnau mân o lwch hollti llechi setlo yn eu hysgyfaint."),
    url="https://coflein.gov.uk/en/site/40564/details", lang="en")

CITES["fin3-heneb-ordovician"] = dict(short=("Gwynedd Archaeological Trust", "Ymddiriedolaeth Archaeolegol Gwynedd"),
    t="Ffestiniog and the Dwyryd: Historic Landscape Characterisation, historic themes",
    by=("Gwynedd Archaeological Trust (heneb.co.uk), archived 2012", "Ymddiriedolaeth Archaeolegol Gwynedd (heneb.co.uk), archifwyd 2012"),
    note=("Blaenau Ffestiniog was the third most productive slate area in Wales, after Penrhyn and Dinorwig; its Ordovician veins lie at about 30° to the horizontal, which shaped the whole industrial landscape; the grey Ordovician slate of Ffestiniog is almost universal there as a roofing material.",
          "Blaenau Ffestiniog oedd y drydedd ardal lechi fwyaf cynhyrchiol yng Nghymru, ar ôl y Penrhyn a Dinorwig; gorwedd ei gwythiennau Ordofigaidd ar ongl o tua 30° i’r gorwel, a luniodd y dirwedd ddiwydiannol gyfan; mae llechfaen Ordofigaidd llwyd Ffestiniog bron yn gyffredinol yno fel deunydd toi."),
    url="https://web.archive.org/web/20121018111405/http://www.heneb.co.uk/ffestiniogcharacter/ffeshisteng.html", lang="en")

CITES["fin3-nms-traprain"] = dict(short=("National Museums Scotland", "Amgueddfeydd Cenedlaethol yr Alban"), t="The Romans in Scotland in five objects",
    by=("National Museums Scotland", "Amgueddfeydd Cenedlaethol yr Alban"),
    note=("The Traprain Treasure, over 23 kg of silver, is the biggest hoard of Roman hacksilver, crushed and chopped-up silver, from anywhere in the Roman world; it was found on the hillfort of Traprain Law in East Lothian, beyond the edge of the Empire, where it was buried in the early fifth century AD; recent research suggests it came north as diplomatic gifts or payment for military service.",
          "Trysor Traprain, dros 23 kg o arian, yw’r celc mwyaf o arian Rhufeinig wedi’i dorri a’i falu o unrhyw ran o’r byd Rhufeinig; cafwyd ef ar fryngaer Traprain Law yn Nwyrain Lothian, y tu hwnt i ffin yr Ymerodraeth, lle’i claddwyd ddechrau’r bumed ganrif OC; mae ymchwil diweddar yn awgrymu iddo ddod i’r gogledd fel rhoddion diplomyddol neu dâl am wasanaeth milwrol."),
    url="https://www.nms.ac.uk/discover-catalogue/the-romans-in-scotland-in-five-objects", lang="en")
