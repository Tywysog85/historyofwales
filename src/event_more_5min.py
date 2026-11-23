"""Five-minute reads for timeline pages that people find on Google (Ifan, 20 November 2026: "Make all the searched for
queries and these sites - 5 plus minutes reads"). ADD[English title] = dict(en=[...], cy=[...]) plus CITES, added after
the write-up and the three-minute top-ups (loaded by src/event_long.py, as "5min"). Cite prefix e5-."""
CITES = {}
ADD = {}

WRU = ("Welsh Rugby Union", "Undeb Rygbi Cymru")
NLW = ("National Library of Wales", "Llyfrgell Genedlaethol Cymru")
DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
GOV = ("Welsh Government", "Llywodraeth Cymru")
GGAT = ("Glamorgan-Gwent Archaeological Trust, for Cadw", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, i Cadw")


def _c(key, short, t, by, en, cy, url):
    CITES[key] = dict(short=short, t=t, by=by, note=(en, cy), url=url, lang="en")


# ---------------------------------------------------------------- Wales beat the All Blacks, 1953 (1953)
_c("e5-wru-bleddyn", WRU, "Tribute to Bleddyn Williams, 1923–2009", WRU,
   "Bleddyn Williams, born in Taff’s Well, captained both Cardiff and Wales to victory over the 1953 All Blacks.",
   "Arweiniodd Bleddyn Williams, a aned yn Ffynnon Taf, Gaerdydd a Chymru i fuddugoliaeth dros Grysau Duon 1953.",
   "https://www.wru.wales/2009/07/tribute-to-bleddyn-williams-1923-2009/")
_c("e5-cardiff-1953", ("Cardiff RFC", "Clwb Rygbi Caerdydd"), "Cardiff RFC Season Review 1953", ("Cardiff RFC", "Clwb Rygbi Caerdydd"),
   "Cardiff beat New Zealand 8–3 at the Arms Park on 21 November 1953, with Bleddyn Williams as captain for the match.",
   "Curodd Caerdydd Seland Newydd 8–3 ar Barc yr Arfau ar 21 Tachwedd 1953, gyda Bleddyn Williams yn gapten am y gêm.",
   "http://cardiffrfc.com/1182-2")
_c("e5-wru-lloyd", WRU, "Obituary: ex-Wales captain Lloyd Williams dies (2017)", WRU,
   "Lloyd Williams, who later captained Wales, was a reserve for Cardiff when they beat the All Blacks in 1953, when his brother Bleddyn was captain.",
   "Roedd Lloyd Williams, a fu’n gapten Cymru yn ddiweddarach, yn eilydd i Gaerdydd pan gurwyd y Crysau Duon yn 1953, a’i frawd Bleddyn yn gapten.",
   "https://www.wru.wales/2017/02/obituary-ex-wales-captain-lloyd-williams-dies/")
_c("e5-wru-legends", WRU, "International legends celebrate WRU landmark (2005)", WRU,
   "Bleddyn Williams is the only man to captain club and country to wins over the All Blacks in the same season; Wales had not repeated the feat in 17 attempts since.",
   "Bleddyn Williams yw’r unig un i arwain clwb a gwlad i fuddugoliaeth dros y Crysau Duon yn yr un tymor; nid oedd Cymru wedi ailadrodd y gamp mewn 17 ymgais wedyn.",
   "https://community.wru.wales/2005/12/15/international-legends-celebrate-wru-landmark-2/")
_c("e5-wru-mbe", WRU, "Williams honoured with MBE (2005)", WRU,
   "Bleddyn Williams was made an MBE in the New Year Honours of 2005 for his services to rugby.",
   "Gwnaed Bleddyn Williams yn MBE yn anrhydeddau’r Flwyddyn Newydd 2005 am ei wasanaeth i rygbi.",
   "https://community.wru.wales/2005/01/04/williams-honoured-with-mbe/")
_c("e5-wru-funeral", WRU, "Hundreds attend Bleddyn Williams funeral (2009)", WRU,
   "Hundreds of mourners, among them many former internationals, came to the funeral of Bleddyn Williams in July 2009.",
   "Daeth cannoedd o alarwyr, yn eu plith lawer o gyn-chwaraewyr rhyngwladol, i angladd Bleddyn Williams ym mis Gorffennaf 2009.",
   "https://community.wru.wales/2009/07/17/hundreds-attend-bleddyn-williams-funeral/")

ADD["Wales beat the All Blacks, 1953"] = dict(en=[
    "## The captain from Taff’s Well",
    "The captain that day was Bleddyn Williams, born in Taff’s Well in 1923, one of the finest centres Wales has ever had. In the season of 1953–54 he led both Cardiff and Wales against Bob Stuart’s tourists, and he won with both. No other player has captained club and country to victory over the All Blacks in the same season.[[cite:e5-wru-bleddyn,e5-wru-legends]]",
    "## Cardiff first, 21 November",
    "The club match came first. On 21 November 1953 Cardiff met New Zealand at the Arms Park, with Bleddyn Williams named captain for the day, and won by 8 points to 3.[[cite:e5-cardiff-1953]] His younger brother Lloyd, who would one day captain Wales himself, sat among the Cardiff reserves that afternoon.[[cite:e5-wru-lloyd]] Four weeks later, on 19 December, five of those Cardiff backs ran out at the same ground in the red of Wales, and the All Blacks were beaten in Cardiff for the second time in a month.[[cite:mb-1953-wru]]",
    "This was rugby played by men who had come through the war. Ken Jones had found his speed as a soldier in India, Bleddyn Williams had served in the Royal Air Force, and the backs of Cardiff and Newport knew each other’s running by heart. When Clem Thomas sent his cross-kick high over the New Zealand defence, he knew the flying Ken Jones would be under it.[[cite:mb-1953-wru,e5-wru-bleddyn]]",
    "## Seventy-three years of waiting",
    "For seventy-three years the win of 1953 stood as the last time Wales beat New Zealand. By 2005 Wales had met the All Blacks seventeen more times without repeating it, and when the Welsh Rugby Union celebrated its own landmark years that December, the men of 1953 were honoured as the last Welsh side to win.[[cite:e5-wru-legends]] That is why the date was searched for and remembered: for more than seventy years it was the high-water mark of the oldest rivalry in Welsh rugby. The wait ended at last on 14 November 2026, when Dewi Lake’s Wales beat New Zealand 35–28 at the Principality Stadium, after thirty-four defeats in a row. I tell that story on its own page, linked below.[[cite:nz26-sky]]",
    "## Bleddyn remembered",
    "Bleddyn Williams gave his life to the game. In the New Year Honours of 2005 he was made an MBE for his services to rugby, and when he died in July 2009, hundreds came to his funeral, among them many who had worn the red jersey after him.[[cite:e5-wru-mbe,e5-wru-funeral]] The Welsh Rugby Union remembered him as the man who led both club and country to beat the 1953 All Blacks, a record that is his alone.[[cite:e5-wru-bleddyn]]",
], cy=[
    "## Y capten o Ffynnon Taf",
    "Y capten y diwrnod hwnnw oedd Bleddyn Williams, a aned yn Ffynnon Taf yn 1923, un o’r canolwyr gorau a fu gan Gymru erioed. Yn nhymor 1953–54 arweiniodd Gaerdydd a Chymru yn erbyn ymwelwyr Bob Stuart, ac enillodd gyda’r ddau. Ni fu chwaraewr arall erioed yn gapten ar glwb a gwlad a gurodd y Crysau Duon yn yr un tymor.[[cite:e5-wru-bleddyn,e5-wru-legends]]",
    "## Caerdydd yn gyntaf, 21 Tachwedd",
    "Gêm y clwb a ddaeth gyntaf. Ar 21 Tachwedd 1953 cyfarfu Caerdydd â Seland Newydd ar Barc yr Arfau, gyda Bleddyn Williams yn gapten am y dydd, ac ennill o 8 pwynt i 3.[[cite:e5-cardiff-1953]] Roedd ei frawd iau Lloyd, a fyddai’n gapten Cymru ei hun ryw ddydd, ymhlith eilyddion Caerdydd y prynhawn hwnnw.[[cite:e5-wru-lloyd]] Bedair wythnos yn ddiweddarach, ar 19 Rhagfyr, rhedodd pump o’r olwyr hynny o Gaerdydd i’r un cae yng nghoch Cymru, a churwyd y Crysau Duon yng Nghaerdydd am yr eildro mewn mis.[[cite:mb-1953-wru]]",
    "Rygbi dynion a ddaethai drwy’r rhyfel oedd hwn. Roedd Ken Jones wedi darganfod ei gyflymder fel milwr yn India, roedd Bleddyn Williams wedi gwasanaethu yn yr Awyrlu, ac roedd olwyr Caerdydd a Chasnewydd yn adnabod rhediad ei gilydd ar eu cof. Pan anfonodd Clem Thomas ei gic uchel ar draws amddiffyn Seland Newydd, fe wyddai y byddai Ken Jones chwim oddi tani.[[cite:mb-1953-wru,e5-wru-bleddyn]]",
    "## Saith deg tair blynedd o aros",
    "Am saith deg tair blynedd buddugoliaeth 1953 oedd y tro olaf i Gymru guro Seland Newydd. Erbyn 2005 roedd Cymru wedi cwrdd â’r Crysau Duon ddwy ar bymtheg o weithiau eto heb ailadrodd y gamp, a phan ddathlodd Undeb Rygbi Cymru ei garreg filltir ei hun y mis Rhagfyr hwnnw, anrhydeddwyd dynion 1953 fel y tîm Cymreig olaf i ennill.[[cite:e5-wru-legends]] Dyna pam y câi’r dyddiad ei chwilio a’i gofio: am fwy na saith deg mlynedd bu’n binacl yr ymryson hynaf yn rygbi Cymru. Daeth yr aros i ben o’r diwedd ar 14 Tachwedd 2026, pan gurodd Cymru Dewi Lake Seland Newydd 35–28 yn Stadiwm Principality, ar ôl tri deg pedwar o golledion yn olynol. Rwy’n adrodd yr hanes hwnnw ar ei dudalen ei hun, a’r ddolen isod.[[cite:nz26-sky]]",
    "## Cofio Bleddyn",
    "Rhoddodd Bleddyn Williams ei oes i’r gêm. Yn anrhydeddau’r Flwyddyn Newydd 2005 fe’i gwnaed yn MBE am ei wasanaeth i rygbi, a phan fu farw ym mis Gorffennaf 2009 daeth cannoedd i’w angladd, yn eu plith lawer a wisgodd y crys coch ar ei ôl.[[cite:e5-wru-mbe,e5-wru-funeral]] Cofiodd Undeb Rygbi Cymru amdano fel y dyn a arweiniodd glwb a gwlad i guro Crysau Duon 1953, record sy’n eiddo iddo ef yn unig.[[cite:e5-wru-bleddyn]]",
])

# ---------------------------------------------------------------- The Book of Aneirin
_c("e5-nlw-llyfraneirin", NLW, "Llyfr Aneirin (Cardiff MS 2.81): catalogue description", ("National Library of Wales, Archives and Manuscripts", "Llyfrgell Genedlaethol Cymru, Archifau a Llawysgrifau"),
   "Written by two scribes: scribe A, pp. 1.1–23.5 and 25.1–30.11; scribe B, pp. 23.6–24.21 and 30.12–38.22; the hand of scribe B is also found in Peniarth MS 14.",
   "Ysgrifennwyd gan ddau gopïydd: copïydd A, tt. 1.1–23.5 a 25.1–30.11; copïydd B, tt. 23.6–24.21 a 30.12–38.22; mae llaw copïydd B i’w chael hefyd yn llawysgrif Peniarth 14.",
   "https://archives.library.wales/index.php/llyfr-aneirin")
_c("e5-nlw-aneirin-exh", NLW, "Book of Aneirin (digital exhibition: the Middle Ages)", NLW,
   "Written in Wales about 1250–1300, probably by monks; one scribe copied an archaic text written between the late 8th and the late 11th centuries, the other a later version, adding four more poems.",
   "Ysgrifennwyd yng Nghymru tua 1250–1300, gan fynachod mae’n debyg; copïodd un copïydd destun hynafol a ysgrifennwyd rhwng diwedd yr 8fed a diwedd yr 11eg ganrif, a’r llall fersiwn diweddarach, gan ychwanegu pedair cerdd arall.",
   "https://www.library.wales/discover-learn/digital-exhibitions/manuscripts/the-middle-ages/book-of-aneirin/")
_c("e5-nlw-cattraeth", NLW, "Cattraeth, Battle of, Catterick, England, ca. 600, in literature (subject heading)", ("National Library of Wales, Archives and Manuscripts", "Llyfrgell Genedlaethol Cymru, Archifau a Llawysgrifau"),
   "The Library’s catalogue enters the battle of the poem as Cattraeth, Battle of, Catterick, about 600.",
   "Mae catalog y Llyfrgell yn cofnodi brwydr y gerdd fel Brwydr Catraeth, Catterick, tua 600.",
   "https://archives.library.wales/index.php/cattraeth-battle-of-catterick-england-ca-600-in-literature")
_c("e5-abithel-1852", ("Internet Archive", "Internet Archive"), "Y Gododin: a poem on the battle of Cattraeth, by Aneurin (Llandovery, 1852)", ("John Williams (ab Ithel), editor and translator", "John Williams (ab Ithel), golygydd a chyfieithydd"),
   "The Welsh text with an English translation and notes, edited by John Williams, ab Ithel, in 1852.",
   "Y testun Cymraeg gyda chyfieithiad Saesneg a nodiadau, wedi’u golygu gan John Williams, ab Ithel, yn 1852.",
   "https://archive.org/details/ygododinpoemonba00anei")
_c("e5-stephens-1888", ("Internet Archive", "Internet Archive"), "The Gododin of Aneurin Gwawdrydd: an English translation, with copious explanatory notes; a life of Aneurin; and several lengthy dissertations (1888)",
   ("Thomas Stephens, edited by Thomas Powel for the Honourable Society of Cymmrodorion", "Thomas Stephens, golygwyd gan Thomas Powel ar ran Anrhydeddus Gymdeithas y Cymmrodorion"),
   "Stephens’s prose translation, with a life of Aneirin and dissertations on the Gododdin and the battle of Catraeth, issued by the Cymmrodorion in parts and completed in 1888.",
   "Cyfieithiad rhyddiaith Stephens, gyda bywyd Aneirin a thraethodau ar y Gododdin a brwydr Catraeth, a gyhoeddwyd gan y Cymmrodorion fesul rhan ac a orffennwyd yn 1888.",
   "https://archive.org/details/cu31924026863666")
_c("e5-dwb-stephens", DWB, "STEPHENS, THOMAS (1821–1875), historian and social reformer", DWB,
   "His English translation of the Gododdin, written in 1853, was published in 1888 by the Society of Cymmrodorion.",
   "Cyhoeddwyd ei gyfieithiad Saesneg o’r Gododdin, a ysgrifennwyd yn 1853, gan Gymdeithas y Cymmrodorion yn 1888.",
   "https://biography.wales/article/s11-STEP-THO-1821.html")
_c("e5-dwb-powel", DWB, "POWEL, THOMAS (1845–1922), scholar", DWB,
   "In 1888 he edited Thomas Stephens’s version of the Gododdin on behalf of the Society of Cymmrodorion.",
   "Yn 1888 golygodd fersiwn Thomas Stephens o’r Gododdin ar ran Cymdeithas y Cymmrodorion.",
   "https://biography.wales/article/s-POWE-THO-1845.html")
_c("e5-dwb-abithel", DWB, "WILLIAMS, JOHN (ab Ithel; 1811–1862), cleric and antiquary", DWB,
   "Among his works was an edition of the Gododdin, with a translation, in 1852.",
   "Ymhlith ei weithiau roedd argraffiad o’r Gododdin, gyda chyfieithiad, yn 1852.",
   "https://biography.wales/article/s-WILL-JOH-1811")

ADD["The Book of Aneirin"] = dict(en=[
    "## Two hands, two ages",
    "Two scribes made the book. The first wrote most of it, pages 1 to 23 and 25 to 30; the second wrote page 24 and the last pages, from 30 to 38, and the same second hand is found in another old manuscript, Peniarth MS 14.[[cite:e5-nlw-llyfraneirin]] The National Library explains what makes this so precious: one of the two was copying an archaic text, first written down at some time between the late eighth and the late eleventh century, while the other copied a later version and added four more poems.[[cite:e5-nlw-aneirin-exh]]",
    "So the little book of about 1265 carries inside it a copy far older than itself. Where the two scribes give the same verse, the older spelling of one sits beside the newer spelling of the other, and scholars can watch the Welsh language changing on a single page.[[cite:e5-nlw-aneirin-exh,pm-ifw-dwb]]",
    "## Catraeth",
    "The battle the poem mourns was fought at Catraeth, and the National Library enters it in its catalogue as the battle of Catterick, in the north of England, about the year 600.[[cite:e5-nlw-cattraeth]] The men of Mynyddog rode a long way south from Din Eidyn to reach it, into the lands the Saxons of Deira and Bernicia were taking from the Britons of the north. Again and again the poem begins its verses with the same proud words, Gwŷr a aeth Gatraeth, ‘Men went to Catraeth’.[[cite:e5-stephens-1888]]",
    "## Into print",
    "For centuries the poem was known only to those who could read the old book. In 1852 John Williams, ab Ithel, published the Welsh text with an English translation and notes, as Y Gododin: a poem on the battle of Cattraeth.[[cite:e5-abithel-1852,e5-dwb-abithel]] Thomas Stephens of Merthyr Tudful, the historian of the literature of the Cymry, had written his own English prose translation in 1853, and it was published at last in 1888 by the Honourable Society of Cymmrodorion, edited by Thomas Powel, as The Gododin of Aneurin Gwawdrydd, with a life of Aneirin and long studies of the battle.[[cite:e5-stephens-1888,e5-dwb-stephens,e5-dwb-powel]]",
    "Half a century later Sir Ifor Williams gave the poem its great scholarly edition, Canu Aneirin, and every reading since has been built on his work.[[cite:pm-ifw-dwb]]",
    "## A Welsh poem from the Old North",
    "The Book of Aneirin is a reminder that Welsh was once spoken far beyond the borders of Wales today. The men it praises were Britons of the Old North, Yr Hen Ogledd, who spoke the language from which Welsh grew, and their poem was kept alive in Wales, copied by Welsh monks and owned by Welsh poets, long after their own kingdom had gone.[[cite:e5-nlw-aneirin-exh,ps-aneirin]] Anyone can now turn its pages online at the National Library in Aberystwyth.[[cite:nlw-aneirin]]",
], cy=[
    "## Dwy law, dau gyfnod",
    "Dau gopïydd a wnaeth y llyfr. Ysgrifennodd y cyntaf y rhan fwyaf ohono, tudalennau 1 i 23 a 25 i 30; ysgrifennodd yr ail dudalen 24 a’r tudalennau olaf, o 30 i 38, ac mae llaw yr ail i’w chael hefyd mewn hen lawysgrif arall, Peniarth 14.[[cite:e5-nlw-llyfraneirin]] Mae’r Llyfrgell Genedlaethol yn egluro beth sy’n ei wneud mor werthfawr: roedd un o’r ddau yn copïo testun hynafol, a ysgrifennwyd gyntaf rywbryd rhwng diwedd yr wythfed a diwedd yr unfed ganrif ar ddeg, a’r llall yn copïo fersiwn diweddarach ac yn ychwanegu pedair cerdd arall.[[cite:e5-nlw-aneirin-exh]]",
    "Felly mae’r llyfr bach o tua 1265 yn cario o’i fewn gopi llawer hŷn nag ef ei hun. Lle mae’r ddau gopïydd yn rhoi’r un pennill, mae sillafu hŷn y naill yn eistedd wrth sillafu mwy diweddar y llall, a gall ysgolheigion wylio’r Gymraeg yn newid ar un dudalen.[[cite:e5-nlw-aneirin-exh,pm-ifw-dwb]]",
    "## Catraeth",
    "Ymladdwyd y frwydr a gofféir yn y gerdd yng Nghatraeth, ac mae’r Llyfrgell Genedlaethol yn ei chofnodi yn ei chatalog fel brwydr Catterick, yng ngogledd Lloegr, tua’r flwyddyn 600.[[cite:e5-nlw-cattraeth]] Marchogodd gwŷr Mynyddog ffordd bell tua’r de o Din Eidyn i’w chyrraedd, i’r tiroedd yr oedd Saeson Deifr a Brynaich yn eu cipio oddi ar Frythoniaid y gogledd. Dro ar ôl tro mae’r gerdd yn agor ei phenillion â’r un geiriau balch, Gwŷr a aeth Gatraeth.[[cite:e5-stephens-1888]]",
    "## I’r wasg",
    "Am ganrifoedd dim ond y rhai a allai ddarllen yr hen lyfr a wyddai am y gerdd. Yn 1852 cyhoeddodd John Williams, ab Ithel, y testun Cymraeg gyda chyfieithiad Saesneg a nodiadau, dan y teitl Y Gododin: a poem on the battle of Cattraeth.[[cite:e5-abithel-1852,e5-dwb-abithel]] Roedd Thomas Stephens o Ferthyr Tudful, hanesydd llenyddiaeth y Cymry, wedi ysgrifennu ei gyfieithiad rhyddiaith Saesneg ei hun yn 1853, ac fe’i cyhoeddwyd o’r diwedd yn 1888 gan Anrhydeddus Gymdeithas y Cymmrodorion, wedi’i olygu gan Thomas Powel, fel The Gododin of Aneurin Gwawdrydd, gyda bywyd Aneirin ac astudiaethau hir o’r frwydr.[[cite:e5-stephens-1888,e5-dwb-stephens,e5-dwb-powel]]",
    "Hanner canrif yn ddiweddarach rhoddodd Syr Ifor Williams i’r gerdd ei golygiad ysgolheigaidd mawr, Canu Aneirin, ac mae pob darlleniad ers hynny wedi’i adeiladu ar ei waith.[[cite:pm-ifw-dwb]]",
    "## Cerdd Gymraeg o’r Hen Ogledd",
    "Mae Llyfr Aneirin yn dangos y bu’r Gymraeg unwaith yn cael ei siarad ymhell y tu hwnt i ffiniau Cymru heddiw. Brythoniaid yr Hen Ogledd oedd y gwŷr a gaiff eu canmol ynddo, a siaradent yr iaith y tyfodd y Gymraeg ohoni, a chadwyd eu cerdd yn fyw yng Nghymru, wedi’i chopïo gan fynachod Cymreig a’i pherchenogi gan feirdd Cymreig, ymhell wedi i’w teyrnas eu hunain ddiflannu.[[cite:e5-nlw-aneirin-exh,ps-aneirin]] Gall unrhyw un droi ei thudalennau ar-lein heddiw yn y Llyfrgell Genedlaethol yn Aberystwyth.[[cite:nlw-aneirin]]",
])

# ---------------------------------------------------------------- The Black Death
_c("e5-rees-records", ("Transactions of the Royal Historical Society", "Transactions of the Royal Historical Society"), "The Black Death in Wales (1920): the extents and accounts of the Welsh lordships", ("William Rees", "William Rees"),
   "The records speak of ‘the pestilence’; holdings fell into the lord’s hands with no heirs left to pay the dues of inheritance; a township in Eifionydd lay vacant since the pestilence; a fall in rent proves little unless the record itself puts it down to the pestilence.",
   "Mae’r cofnodion yn sôn am ‘y pla’; syrthiodd daliadau i ddwylo’r arglwydd heb etifeddion ar ôl i dalu tollau etifeddu; bu tref yn Eifionydd yn wag ers y pla; ychydig a brawf gostyngiad rhent oni bai fod y cofnod ei hun yn ei briodoli i’r pla.",
   "https://www.cambridge.org/core/journals/transactions-of-the-royal-historical-society/article/abs/black-death-in-wales/9D28A0E282A273EC8DBF62FD05DD50B6")
_c("e5-ggat-gower", ("Glamorgan-Gwent Archaeological Trust", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent"), "Gower: historical processes, themes and background (historic landscape characterisation)", GGAT,
   "The desertion of nucleated settlements in Gower may have had its origins in the late medieval period, the result of the Black Death or of the troubles that followed.",
   "Efallai fod gwacáu’r pentrefi clwm yng Ngŵyr wedi dechrau ar ddiwedd yr Oesoedd Canol, o ganlyniad i’r Pla Du neu’r helyntion a ddilynodd.",
   "https://ggat.org.uk/cadw/historic_landscape/gower/english/Gower_Features.htm")
_c("e5-ggat-wye", ("Glamorgan-Gwent Archaeological Trust", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent"), "Lower Wye Valley: historic landscape character area 013 (Tintern)", GGAT,
   "At Tintern decline set in with the Black Death of 1348–9.",
   "Yn Nhyndyrn dechreuodd y dirywiad gyda’r Pla Du yn 1348–9.",
   "https://ggat.org.uk/cadw/historic_landscape/wye_valley/english/wyevalley_013.htm")

ADD["The Black Death"] = dict(en=[
    "## ‘The pestilence’",
    "No one at the time called it the Black Death. To the clerks who kept the accounts of the Welsh lordships it was simply pestilencia, the pestilence, and when William Rees went through their rolls and extents in 1920 he found that word again and again, set down beside a mill that had lost its tenants or a farm that no one would take.[[cite:e5-rees-records,k5-rees-1920]]",
    "## Empty holdings",
    "The records tell the story one holding at a time. Land fell into the lord’s hands because no heir was left alive to pay the dues of inheritance. In Eifionydd, in Gwynedd, a whole township stood empty, and the accounts noted that it had lain vacant ever since the pestilence.[[cite:e5-rees-records]] In Anglesey, at Malltraeth, rents could not be gathered for lack of tenants, and on the border at Whittington the mills earned half of what they had.[[cite:k5-rees-1920]]",
    "## A careful historian",
    "William Rees was careful with his evidence. He warned that a fall in rent proves little on its own, unless the record itself puts it down to the pestilence, and so he built his account only on entries that named the plague. That care is why his study, the first to follow the disease through Wales lordship by lordship, is still the starting point for anyone who wants to know what happened here.[[cite:e5-rees-records]]",
    "## Gower and the Wye",
    "The marks of those years can still be read in the land. In Gower the archaeologists of the Glamorgan-Gwent Archaeological Trust think that the shrinking of some of the old nucleated villages may have begun in the late Middle Ages, in the years of the Black Death and the troubles that followed it.[[cite:e5-ggat-gower]] On the Wye, the same Trust dates the start of Tintern Abbey’s long decline to the plague of 1348–9.[[cite:e5-ggat-wye]]",
    "## The people who carried on",
    "What stands out in the records is how the people of Wales held on. Mills were worked again, empty lands were let to new tenants, and the families who survived took up farms their neighbours had left. Ieuan Gethin did not live to see it, but the Welsh he wrote in, the language of his lament, came through the pestilence with the people, and Iolo Goch and the poets who came after were soon singing in it with new life.[[cite:gl-carlin]]",
], cy=[
    "## ‘Y pla’",
    "Ni alwodd neb ar y pryd ef yn Bla Du. I’r clercod a gadwai gyfrifon arglwyddiaethau Cymru pestilencia ydoedd, y pla, a phan aeth William Rees drwy eu rholiau a’u stentiau yn 1920 cafodd y gair hwnnw dro ar ôl tro, wedi’i nodi wrth ymyl melin a gollodd ei thenantiaid neu fferm na fynnai neb ei chymryd.[[cite:e5-rees-records,k5-rees-1920]]",
    "## Daliadau gwag",
    "Mae’r cofnodion yn adrodd yr hanes fesul daliad. Syrthiodd tir i ddwylo’r arglwydd am nad oedd etifedd ar ôl yn fyw i dalu tollau etifeddu. Yn Eifionydd, yng Ngwynedd, safai tref gyfan yn wag, a nododd y cyfrifon iddi fod yn wag byth ers y pla.[[cite:e5-rees-records]] Ym Môn, ym Malltraeth, ni ellid casglu rhenti o ddiffyg tenantiaid, ac ar y ffin yn Whittington enillai’r melinau hanner yr hyn a enillent gynt.[[cite:k5-rees-1920]]",
    "## Hanesydd gofalus",
    "Roedd William Rees yn ofalus gyda’i dystiolaeth. Rhybuddiodd mai ychydig a brawf gostyngiad mewn rhent ar ei ben ei hun, oni bai fod y cofnod ei hun yn ei briodoli i’r pla, ac felly adeiladodd ei hanes ar gofnodion a enwai’r pla yn unig. Dyna pam mai ei astudiaeth ef, y gyntaf i ddilyn yr haint drwy Gymru fesul arglwyddiaeth, yw’r man cychwyn o hyd i unrhyw un sydd am wybod beth a ddigwyddodd yma.[[cite:e5-rees-records]]",
    "## Gŵyr a’r Gwy",
    "Gellir darllen ôl y blynyddoedd hynny yn y tir o hyd. Yng Ngŵyr mae archaeolegwyr Ymddiriedolaeth Archaeolegol Morgannwg-Gwent yn credu y gallai crebachu rhai o’r hen bentrefi clwm fod wedi dechrau ar ddiwedd yr Oesoedd Canol, ym mlynyddoedd y Pla Du a’r helyntion a’i dilynodd.[[cite:e5-ggat-gower]] Ar lan Gwy, mae’r un Ymddiriedolaeth yn dyddio dechrau dirywiad hir Abaty Tyndyrn i bla 1348–9.[[cite:e5-ggat-wye]]",
    "## Y bobl a ddaliodd ati",
    "Yr hyn sy’n amlwg yn y cofnodion yw sut y daliodd pobl Cymru eu tir. Gweithiwyd y melinau eto, gosodwyd tiroedd gwag i denantiaid newydd, a chymerodd y teuluoedd a oroesodd y ffermydd a adawyd gan eu cymdogion. Ni fu Ieuan Gethin fyw i weld hynny, ond daeth y Gymraeg yr ysgrifennodd ynddi, iaith ei farwnad, drwy’r pla gyda’r bobl, a chyn hir roedd Iolo Goch a’r beirdd a ddaeth ar ei ôl yn canu ynddi â bywyd newydd.[[cite:gl-carlin]]",
])

# ---------------------------------------------------------------- The rising of Rhys ap Maredudd
_c("e5-dwb-rhys", DWB, "RHYS ap MAREDUDD (died 1292), lord of Dryslwyn in Ystrad Tywi", DWB,
   "In 1282 Llywelyn ap Gruffudd raised grievances on Rhys’s behalf against the royal officers in west Wales; later the royal officials of the shire irked him, and he had a feud with the Giffards of Is Cennen; he rose on 8 June 1287.",
   "Yn 1282 cododd Llywelyn ap Gruffudd gwynion ar ran Rhys yn erbyn swyddogion y brenin yng ngorllewin Cymru; wedyn cythruddwyd ef gan swyddogion y sir, ac roedd ganddo gynnen â’r Giffardiaid yn Is Cennen; cododd ar 8 Mehefin 1287.",
   "https://biography.wales/article/s1-RHYS-APM-1291.html")
_c("e5-cadw-gwynedd-plan", ("Cadw", "Cadw"), "Interpretation Plan for the Princes of Gwynedd (May 2010)", ("Cadw", "Cadw"),
   "Edward I was in Gascony when the rising of Rhys ap Maredudd began in 1287.",
   "Roedd Edward I yng Ngasgwyn pan ddechreuodd gwrthryfel Rhys ap Maredudd yn 1287.",
   "https://cadw.gov.wales/sites/default/files/2019-04/InterpplanPrincesGwynedd_EN_0.pdf")
_c("e5-dwb-clare", DWB, "CLARE family", DWB,
   "Gilbert de Clare, earl of Gloucester, was given wide powers to put down the rising of Rhys ap Maredudd; there were whispers that Rhys was to escape, with his connivance, to the Clare lands in Ireland.",
   "Rhoddwyd pwerau eang i Gilbert de Clare, iarll Caerloyw, i ddarostwng gwrthryfel Rhys ap Maredudd; sibrydwyd fod Rhys i ddianc, gyda’i gydsyniad, i diroedd y Clareaid yn Iwerddon.",
   "https://biography.wales/article/s-CLAR-ETU-1050.html")
_c("e5-dwb-mortimer", DWB, "MORTIMER family, of Wigmore", DWB,
   "Edmund de Mortimer was constantly called upon to take measures against the rising of Rhys ap Maredudd of Ystrad Tywi, 1287–88.",
   "Galwyd ar Edmund de Mortimer dro ar ôl tro i weithredu yn erbyn gwrthryfel Rhys ap Maredudd o Ystrad Tywi, 1287–88.",
   "https://biography.wales/article/s-MORT-WIG-1075.html")
_c("e5-cadw-dryslwyn", ("Cadw", "Cadw"), "Castell Dryslwyn (visit page)", ("Cadw", "Cadw"),
   "The siege of 1287 lasted about two weeks, as siege engines and sappers worked at the defences; the king had sent 11,000 men.",
   "Parhaodd gwarchae 1287 tua phythefnos, wrth i beiriannau gwarchae a chloddwyr weithio ar yr amddiffynfeydd; roedd y brenin wedi anfon 11,000 o wŷr.",
   "https://cadw.gov.wales/visit/places-to-visit/castell-dryslwyn")

ADD["The rising of Rhys ap Maredudd"] = dict(en=[
    "## The king across the sea",
    "Rhys chose his moment well. When he rose on 8 June 1287, Edward I was far away in Gascony, his duchy in France, and the kingdom was in the hands of his regent, the earl of Cornwall.[[cite:e5-cadw-gwynedd-plan,e5-dwb-rhys]]",
    "## Old grievances",
    "His quarrel with the Crown was not new. As long ago as 1282 Llywelyn ap Gruffudd, Prince of Wales, had set down Rhys’s grievances against the royal officers of west Wales among the wrongs he laid before the king. After the war the officials of the new shire went on troubling him, and he had a long feud with the Giffards, the English lords of Is Cennen, whose castle he took in the first days of the rising.[[cite:e5-dwb-rhys]]",
    "## The great lords sent against him",
    "It took the greatest lords of the March to face him. Gilbert de Clare, earl of Gloucester, was given wide powers to put the rising down, and Edmund Mortimer of Wigmore was called on again and again to act against Rhys through 1287 and 1288.[[cite:e5-dwb-clare,e5-dwb-mortimer]] Cadw tells how the siege of Dryslwyn itself went on for about two weeks, while the siege engines battered and the sappers dug at the walls.[[cite:e5-cadw-dryslwyn]]",
    "## Whispers of Ireland",
    "Even after Dryslwyn and Newcastle Emlyn had fallen, Rhys was not taken. There were whispers that Gilbert de Clare himself would let him slip away to the Clare lands in Ireland, and for years the lord of Ystrad Tywi stayed free in the land of his fathers.[[cite:e5-dwb-clare]] He was a great-grandson of the Lord Rhys, and he fought for the inheritance of Deheubarth to the end.[[cite:e5-dwb-rhys]]",
], cy=[
    "## Y brenin dros y môr",
    "Dewisodd Rhys ei adeg yn dda. Pan gododd ar 8 Mehefin 1287 roedd Edward I ymhell i ffwrdd yng Ngasgwyn, ei ddugiaeth yn Ffrainc, a’r deyrnas yn nwylo’i raglaw, iarll Cernyw.[[cite:e5-cadw-gwynedd-plan,e5-dwb-rhys]]",
    "## Hen gwynion",
    "Nid oedd ei gweryl â’r Goron yn newydd. Mor bell yn ôl â 1282 roedd Llywelyn ap Gruffudd, Tywysog Cymru, wedi cofnodi cwynion Rhys yn erbyn swyddogion y brenin yng ngorllewin Cymru ymhlith y camweddau a osododd gerbron y brenin. Wedi’r rhyfel aeth swyddogion y sir newydd ati i’w flino o hyd, ac roedd ganddo gynnen hir â’r Giffardiaid, arglwyddi Seisnig Is Cennen, y cipiodd eu castell yn nyddiau cyntaf y gwrthryfel.[[cite:e5-dwb-rhys]]",
    "## Yr arglwyddi mawr a anfonwyd yn ei erbyn",
    "Bu’n rhaid cael arglwyddi mwyaf y Mers i’w wynebu. Rhoddwyd pwerau eang i Gilbert de Clare, iarll Caerloyw, i ddarostwng y gwrthryfel, a galwyd ar Edmund Mortimer o Wigmore dro ar ôl tro i weithredu yn erbyn Rhys drwy 1287 a 1288.[[cite:e5-dwb-clare,e5-dwb-mortimer]] Mae Cadw yn adrodd i warchae Dryslwyn ei hun bara tua phythefnos, tra bu’r peiriannau gwarchae yn pwnio a’r cloddwyr yn tyllu dan y muriau.[[cite:e5-cadw-dryslwyn]]",
    "## Sibrydion am Iwerddon",
    "Hyd yn oed wedi i Ddryslwyn a Chastellnewydd Emlyn syrthio, ni ddaliwyd Rhys. Sibrydwyd y byddai Gilbert de Clare ei hun yn gadael iddo ddianc i diroedd y Clareaid yn Iwerddon, ac am flynyddoedd arhosodd arglwydd Ystrad Tywi yn rhydd yng ngwlad ei dadau.[[cite:e5-dwb-clare]] Roedd yn or-ŵyr i’r Arglwydd Rhys, ac ymladdodd dros etifeddiaeth Deheubarth hyd y diwedd.[[cite:e5-dwb-rhys]]",
])

# ---------------------------------------------------------------- Welsh for every child
_c("e5-carms-dewisant", ("Carmarthenshire County Council", "Cyngor Sir Gâr"), "Scrutiny report on Ysgol Gymraeg Dewi Sant, Llanelli", ("Carmarthenshire County Council, Democratic Services", "Cyngor Sir Gâr, Gwasanaethau Democrataidd"),
   "The school was established on St David’s Day 1947 as the first designated Welsh-medium school supported entirely by a local education authority; it had 34 pupils in 1947 and 449 at the time of the report.",
   "Sefydlwyd yr ysgol ar Ddydd Gŵyl Dewi 1947 fel yr ysgol Gymraeg ddynodedig gyntaf a gefnogwyd yn llwyr gan awdurdod addysg lleol; roedd ganddi 34 o ddisgyblion yn 1947 a 449 adeg yr adroddiad.",
   "https://democracy.carmarthenshire.gov.wales/documents/s3922/Report.pdf")
_c("e5-nlw-hopkin", ("National Library of Wales, Archives and Manuscripts", "Llyfrgell Genedlaethol Cymru, Archifau a Llawysgrifau"), "Deian R. Hopkin Papers: biographical history", NLW,
   "Sir Deian Hopkin was educated at Ysgol Dewi Sant, Llanelli, the first Welsh-medium school established by a local authority.",
   "Addysgwyd Syr Deian Hopkin yn Ysgol Dewi Sant, Llanelli, yr ysgol Gymraeg gyntaf i’w sefydlu gan awdurdod lleol.",
   "https://archives.library.wales/index.php/deian-r-hopkin-papers-2")
_c("e5-gov-review", GOV, "Independent review report to re-define schools according to their Welsh-medium education provision (2020)", GOV,
   "The first designated Welsh-medium school in Llanelli was opened in 1947, and the first Welsh-medium secondary school, Ysgol Glan Clwyd, in Rhyl in 1956.",
   "Agorwyd yr ysgol Gymraeg ddynodedig gyntaf yn Llanelli yn 1947, a’r ysgol uwchradd Gymraeg gyntaf, Ysgol Glan Clwyd, yn y Rhyl yn 1956.",
   "https://www.gov.wales/sites/default/files/publications/2020-12/the-independent-review-report-to-re-define-schools-according-to-their-welsh-medium-education-provision.pdf")
_c("e5-gov-caw2021", GOV, "Curriculum and Assessment (Wales) Act 2021", GOV,
   "The Act sets the framework of a curriculum for learners aged 3 to 16; Welsh and English are mandatory elements, English from the age of 7, so that schools may immerse the youngest learners in Welsh.",
   "Mae’r Ddeddf yn gosod fframwaith cwricwlwm i ddysgwyr 3 i 16 oed; mae’r Gymraeg a’r Saesneg yn elfennau gorfodol, y Saesneg o 7 oed, fel y gall ysgolion drochi’r dysgwyr ieuengaf yn y Gymraeg.",
   "https://www.gov.wales/curriculum-and-assessment-wales-act-2021")
_c("e5-gov-annual2022", GOV, "Curriculum for Wales: annual report 2022", GOV,
   "The Welsh language will be a mandatory subject for all learners aged 3 to 16; the new curriculum reaches every year group by September 2026.",
   "Bydd y Gymraeg yn bwnc gorfodol i bob dysgwr 3 i 16 oed; mae’r cwricwlwm newydd yn cyrraedd pob blwyddyn erbyn Medi 2026.",
   "https://www.gov.wales/curriculum-wales-annual-report-2022-html")
_c("e5-hwb-1416", ("Hwb, Welsh Government", "Hwb, Llywodraeth Cymru"), "14 to 16 learning guidance", GOV,
   "Welsh is a mandatory part of the curriculum in every school year, Years 10 and 11 included; in English-medium schools learners can take the made-for-Wales GCSE Core Cymraeg.",
   "Mae’r Gymraeg yn rhan orfodol o’r cwricwlwm ym mhob blwyddyn ysgol, gan gynnwys Blynyddoedd 10 ac 11; mewn ysgolion cyfrwng Saesneg gall dysgwyr sefyll TGAU Cymraeg Craidd a wnaed i Gymru.",
   "https://hwb.gov.wales/curriculum-for-wales/14-to-16-learning-guidance/")

ADD["Welsh for every child"] = dict(en=[
    "## Llanelli, St David’s Day 1947",
    "Before the Act of 1988 there were the parents and councils who would not wait. On St David’s Day 1947 Ysgol Gymraeg Dewi Sant opened its doors in Llanelli, the first designated Welsh-medium school in Wales supported entirely by a local education authority. It began with 34 pupils; today it has more than 440.[[cite:e5-carms-dewisant,e5-gov-review]]",
    "One of its early pupils was Deian Hopkin, who grew up to be Sir Deian Hopkin, a historian of Wales.[[cite:e5-nlw-hopkin]] Where Aberystwyth had shown in 1939 what a Welsh school could do, Llanelli showed in 1947 that a council could run one, and the authorities of Wales followed one after another.[[cite:e5-gov-review]]",
    "## A curriculum made in Wales",
    "Thirty-three years after the Education Reform Act, the Senedd wrote a curriculum of its own. The Curriculum and Assessment (Wales) Act 2021 set one framework for learners from 3 to 16, and made Welsh and English mandatory elements of it. English is required only from the age of 7, so that schools are free to immerse their youngest learners wholly in Welsh.[[cite:e5-gov-caw2021]]",
    "Welsh is now a mandatory subject for every learner from 3 to 16, and the new curriculum reaches every year group by September 2026.[[cite:e5-gov-annual2022]] It stays compulsory right to the end of school, in Years 10 and 11 as well, and in English-medium schools pupils can take a new qualification made for Wales, GCSE Core Cymraeg.[[cite:e5-hwb-1416]]",
    "## From one law to the next",
    "Put together, the dates tell a story of steady gains. In 1947 a single council school taught through Welsh; in 1988 Welsh was written into the curriculum of every school in Wales; in 1999 it reached the last years of compulsory school; and in 2021 Wales made its own law, with Welsh at the heart of it from the nursery class onward.[[cite:e5-carms-dewisant,mc-era1988,e5-gov-caw2021]] Each step was won by people who believed that every child in Wales had a right to the language of Wales.",
], cy=[
    "## Llanelli, Dydd Gŵyl Dewi 1947",
    "Cyn Deddf 1988 roedd y rhieni a’r cynghorau na fynnent aros. Ar Ddydd Gŵyl Dewi 1947 agorodd Ysgol Gymraeg Dewi Sant ei drysau yn Llanelli, yr ysgol Gymraeg ddynodedig gyntaf yng Nghymru i’w chefnogi’n llwyr gan awdurdod addysg lleol. Dechreuodd gyda 34 o ddisgyblion; heddiw mae ganddi fwy na 440.[[cite:e5-carms-dewisant,e5-gov-review]]",
    "Un o’i disgyblion cynnar oedd Deian Hopkin, a dyfodd yn Syr Deian Hopkin, hanesydd Cymru.[[cite:e5-nlw-hopkin]] Lle dangosodd Aberystwyth yn 1939 beth y gallai ysgol Gymraeg ei wneud, dangosodd Llanelli yn 1947 y gallai cyngor gynnal un, a dilynodd awdurdodau Cymru y naill ar ôl y llall.[[cite:e5-gov-review]]",
    "## Cwricwlwm a wnaed yng Nghymru",
    "Dair blynedd ar ddeg ar hugain wedi Deddf Diwygio Addysg, ysgrifennodd y Senedd gwricwlwm ei hun. Gosododd Deddf Cwricwlwm ac Asesu (Cymru) 2021 un fframwaith i ddysgwyr o 3 i 16 oed, a gwneud y Gymraeg a’r Saesneg yn elfennau gorfodol ohono. Dim ond o 7 oed y mae’r Saesneg yn ofynnol, fel bod ysgolion yn rhydd i drochi eu dysgwyr ieuengaf yn llwyr yn y Gymraeg.[[cite:e5-gov-caw2021]]",
    "Mae’r Gymraeg bellach yn bwnc gorfodol i bob dysgwr o 3 i 16 oed, ac mae’r cwricwlwm newydd yn cyrraedd pob blwyddyn erbyn Medi 2026.[[cite:e5-gov-annual2022]] Mae’n aros yn orfodol hyd ddiwedd yr ysgol, ym Mlynyddoedd 10 ac 11 hefyd, ac mewn ysgolion cyfrwng Saesneg gall disgyblion sefyll cymhwyster newydd a wnaed i Gymru, TGAU Cymraeg Craidd.[[cite:e5-hwb-1416]]",
    "## O un ddeddf i’r nesaf",
    "O’u gosod ochr yn ochr, mae’r dyddiadau’n adrodd hanes o ennill cyson. Yn 1947 un ysgol cyngor a ddysgai drwy’r Gymraeg; yn 1988 ysgrifennwyd y Gymraeg i gwricwlwm pob ysgol yng Nghymru; yn 1999 cyrhaeddodd flynyddoedd olaf yr ysgol orfodol; ac yn 2021 gwnaeth Cymru ei chyfraith ei hun, gyda’r Gymraeg wrth ei chalon o’r dosbarth meithrin ymlaen.[[cite:e5-carms-dewisant,mc-era1988,e5-gov-caw2021]] Enillwyd pob cam gan bobl a gredai fod gan bob plentyn yng Nghymru hawl i iaith Cymru.",
])

# ---------------------------------------------------------------- Strata Florida
_c("e5-nlw-nanteos", NLW, "Discover the ‘Holy Grail’ at the National Library of Wales (press release, 2016)", NLW,
   "The Nanteos Cup, a fragile piece of wood, all that remains of a mazer bowl, is said to have come to the Powell family of Nanteos from Strata Florida at the Dissolution; one story tells of seven monks who fled with it to Nanteos; since the nineteenth century it has been said to heal, and it was lent to the sick against a deposit such as a gold watch; in 2016 it went on display at the Library.",
   "Dywedir i Gwpan Nanteos, darn bregus o bren, y cyfan sydd ar ôl o fasarnen (powlen yfed), ddod i deulu Powell Nanteos o Ystrad Fflur adeg y Diddymiad; mae un stori’n sôn am saith mynach a ffodd ag ef i Nanteos; ers y bedwaredd ganrif ar bymtheg dywedir ei fod yn iacháu, a rhoddid ef ar fenthyg i gleifion am ernes fel oriawr aur; yn 2016 aeth i’w arddangos yn y Llyfrgell.",
   "https://www.library.wales/about-nlw/press-and-news/press-releases/2016-press-releases/discover-the-holy-grail-at-the-national-library-of-wales")
_c("e5-sft-mynachlog", ("Strata Florida Trust", "Ymddiriedolaeth Ystrad Fflur"), "Mynachlog Fawr Restoration Project", ("Strata Florida Trust", "Ymddiriedolaeth Ystrad Fflur"),
   "Part of the Grade II* listed farmhouse was built in the sixteenth century from the remains of the abbey’s refectory and rebuilt as a mansion in 1670–80; the Trust restored the Beudy (2019) and Tŷ Pair with its cart-shed (2021), and in 2026 made interim repairs, conserving the parlour painting.",
   "Codwyd rhan o’r ffermdy rhestredig Gradd II* yn yr unfed ganrif ar bymtheg o weddillion ffreutur yr abaty a’i ailgodi’n blasty yn 1670–80; adferodd yr Ymddiriedolaeth y Beudy (2019) a’r Tŷ Pair a’i gartws (2021), ac yn 2026 gwnaeth atgyweiriadau dros dro, gan warchod paentiad y parlwr.",
   "https://www.strataflorida.org.uk/mynachlog-fawr-restoration-project.html")
_c("e5-cadw-sft", ("Cadw", "Cadw"), "Partnership to revive Strata Florida", ("Cadw", "Cadw"),
   "From 1 April 2025 Cadw and the Strata Florida Trust manage the abbey together for a pilot period, with the visitor centre reopened.",
   "O 1 Ebrill 2025 mae Cadw ac Ymddiriedolaeth Ystrad Fflur yn rheoli’r abaty gyda’i gilydd am gyfnod prawf, a’r ganolfan ymwelwyr wedi ailagor.",
   "https://cadw.gov.wales/about-us/news/partnership-to-revive-strata-florida")

ADD["Strata Florida"] = dict(en=[
    "## The Nanteos Cup",
    "One treasure of Ystrad Fflur is said to have outlived the abbey itself. The Nanteos Cup is a fragile piece of dark wood, all that is left of a mazer, a medieval drinking bowl. Tradition holds that it came from Strata Florida to the Powell family of Nanteos, near Aberystwyth, when the abbey was dissolved, and one story tells of seven monks who fled over the hills with it and found shelter at Nanteos.[[cite:e5-nlw-nanteos]]",
    "Some came to believe it was the cup of the Last Supper itself. From the nineteenth century it was said to heal, and the family lent it to the sick, who left a deposit such as a gold watch to make sure it came home; many, it is said, nibbled the rim in hope of a cure. The cup still belongs to the family, and since 2016 the National Library of Wales in Aberystwyth has cared for it and shown it to the public.[[cite:e5-nlw-nanteos]]",
    "## Mynachlog Fawr",
    "Beside the ruins stands the farmhouse of Mynachlog Fawr, ‘the great monastery’. Part of it was built in the sixteenth century from the remains of the monks’ refectory, and in 1670–80 it was rebuilt as a gentry mansion; it is now listed at Grade II*.[[cite:e5-sft-mynachlog]] The Strata Florida Trust has been bringing the farm back to life: the Beudy, the old cowshed, became a community space and the Trust’s offices in 2019, Tŷ Pair, the detached kitchen, and its cart-shed opened to the public in 2021, and in 2026 the house itself was made safe and its painted parlour conserved.[[cite:e5-sft-mynachlog]]",
    "## A new beginning",
    "Since 1 April 2025 Cadw and the Strata Florida Trust have looked after the abbey together, and the visitor centre beside the ruins has opened again.[[cite:e5-cadw-sft]] More than eight hundred years after the white monks came from Whitland, Ystrad Fflur is once more a place where the people of Ceredigion gather to keep the history of Wales.[[cite:e5-cadw-sft,g07-cadw-strata]]",
], cy=[
    "## Cwpan Nanteos",
    "Dywedir i un o drysorau Ystrad Fflur oroesi’r abaty ei hun. Darn bregus o bren tywyll yw Cwpan Nanteos, y cyfan sydd ar ôl o fasarnen, powlen yfed ganoloesol. Yn ôl traddodiad daeth o Ystrad Fflur i deulu Powell Nanteos, ger Aberystwyth, pan ddiddymwyd yr abaty, ac mae un stori’n sôn am saith mynach a ffodd dros y bryniau ag ef a chael lloches yn Nanteos.[[cite:e5-nlw-nanteos]]",
    "Daeth rhai i gredu mai cwpan y Swper Olaf ei hun ydoedd. O’r bedwaredd ganrif ar bymtheg dywedid ei fod yn iacháu, a rhoddai’r teulu ef ar fenthyg i gleifion, a adawai ernes fel oriawr aur i sicrhau y deuai adref; dywedir i lawer gnoi’r ymyl yn y gobaith o wellhad. Mae’r cwpan yn eiddo i’r teulu o hyd, ac er 2016 mae Llyfrgell Genedlaethol Cymru yn Aberystwyth wedi gofalu amdano a’i ddangos i’r cyhoedd.[[cite:e5-nlw-nanteos]]",
    "## Mynachlog Fawr",
    "Wrth ymyl yr adfeilion saif ffermdy Mynachlog Fawr. Codwyd rhan ohono yn yr unfed ganrif ar bymtheg o weddillion ffreutur y mynachod, ac yn 1670–80 fe’i hailgodwyd yn blasty bonedd; mae bellach wedi’i restru’n Radd II*.[[cite:e5-sft-mynachlog]] Mae Ymddiriedolaeth Ystrad Fflur wedi bod yn dod â’r fferm yn ôl yn fyw: daeth y Beudy yn ofod cymunedol ac yn swyddfeydd yr Ymddiriedolaeth yn 2019, agorodd y Tŷ Pair, y gegin ar wahân, a’i gartws i’r cyhoedd yn 2021, ac yn 2026 gwnaed y tŷ ei hun yn ddiogel a gwarchod ei barlwr paentiedig.[[cite:e5-sft-mynachlog]]",
    "## Dechrau newydd",
    "Er 1 Ebrill 2025 mae Cadw ac Ymddiriedolaeth Ystrad Fflur wedi gofalu am yr abaty gyda’i gilydd, ac mae’r ganolfan ymwelwyr wrth yr adfeilion wedi ailagor.[[cite:e5-cadw-sft]] Fwy nag wyth can mlynedd wedi i’r mynachod gwyn ddod o Hendy-gwyn, mae Ystrad Fflur unwaith eto’n fan lle mae pobl Ceredigion yn ymgynnull i gadw hanes Cymru.[[cite:e5-cadw-sft,g07-cadw-strata]]",
])

# ---------------------------------------------------------------- extra sections to reach a full five minutes on the page's own timer
_c("e5-nlw-4books", NLW, "4 Books: Welsh Icons United (exhibition panels)", NLW,
   "The Black Book of Carmarthen, the Book of Aneirin, the Book of Taliesin and the Red Book of Hergest, the Four Ancient Books of Wales, shown together.",
   "Llyfr Du Caerfyrddin, Llyfr Aneirin, Llyfr Taliesin a Llyfr Coch Hergest, Pedwar Llyfr Hynafol Cymru, wedi’u dangos gyda’i gilydd.",
   "https://www.library.wales/fileadmin/docs_gwefan/ymweld_a_ni/arddangosfeydd/ardd_pan_4llyfr_s.pdf")
_c("e5-coflein-dryslwyn", ("Coflein", "Coflein"), "Dryslwyn Castle (site record)", ("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein"),
   "In the later thirteenth century two further walled courts were added on the north-east slopes, reaching down to the borough on the lower summit; the castle has been excavated and its remains consolidated for public display.",
   "Yn niwedd y drydedd ganrif ar ddeg ychwanegwyd dau gwrt caerog arall ar y llethrau gogledd-ddwyreiniol, yn ymestyn i lawr at y fwrdeistref ar y copa isaf; cloddiwyd y castell a chyfnerthwyd ei weddillion i’w dangos i’r cyhoedd.",
   "https://coflein.gov.uk/en/sites/100682")
_c("e5-carms-newschool", ("Carmarthenshire County Council", "Cyngor Sir Gâr"), "Investigative works for a new Ysgol Gymraeg Dewi Sant building (April 2025)", ("Carmarthenshire County Council newsroom", "Ystafell newyddion Cyngor Sir Gâr"),
   "Work began to test the Llanelli Leisure Centre site for a new building for Ysgol Gymraeg Dewi Sant.",
   "Dechreuwyd gwaith i brofi safle Canolfan Hamdden Llanelli ar gyfer adeilad newydd i Ysgol Gymraeg Dewi Sant.",
   "https://newsroom.carmarthenshire.gov.wales/2025/04/investigative-works-to-commence-to-determine-suitability-of-site-for-new-ysgol-gymraeg-dewi-sant-building/")
_c("e5-sft-about", ("Strata Florida Trust", "Ymddiriedolaeth Ystrad Fflur"), "About the Trust", ("Strata Florida Trust", "Ymddiriedolaeth Ystrad Fflur"),
   "A charity set up in 2006, which bought Mynachlog Fawr in 2016; a continuous programme of archaeological and historical research began in 1999 as part of the training programme of the university at Lampeter; the abbey stands in a landscape of immense spiritual importance to the Welsh people for a thousand years.",
   "Elusen a sefydlwyd yn 2006, a brynodd Fynachlog Fawr yn 2016; dechreuodd rhaglen ddi-dor o ymchwil archaeolegol a hanesyddol yn 1999 yn rhan o raglen hyfforddi’r brifysgol yn Llanbedr Pont Steffan; saif yr abaty mewn tirwedd o bwys ysbrydol aruthrol i’r Cymry ers mil o flynyddoedd.",
   "https://www.strataflorida.org.uk/about.html")
_c("e5-sft-dig", ("Strata Florida Trust", "Ymddiriedolaeth Ystrad Fflur"), "Archaeology Field School", ("Strata Florida Trust", "Ymddiriedolaeth Ystrad Fflur"),
   "Excavations have run at Strata Florida for twenty years, and the Trust now runs a public dig open to all.",
   "Mae cloddio wedi bod yn Ystrad Fflur ers ugain mlynedd, ac mae’r Ymddiriedolaeth bellach yn cynnal cloddfa gyhoeddus sy’n agored i bawb.",
   "https://www.strataflorida.org.uk/archaeology-field-school.html")
_c("e5-uwtsd-austin", ("University of Wales Trinity Saint David", "Prifysgol Cymru Y Drindod Dewi Sant"), "Prof David Austin (staff page)", ("University of Wales Trinity Saint David", "Prifysgol Cymru Y Drindod Dewi Sant"),
   "Senior Research Associate and Director of the Strata Florida Project.",
   "Uwch Gydymaith Ymchwil a Chyfarwyddwr Prosiect Ystrad Fflur.",
   "https://www.uwtsd.ac.uk/staff/david-austin/")

ADD["Wales beat the All Blacks, 1953"]["en"] += [
    "## Forty-eight years on",
    "The men of 1953 knew they were walking in famous footsteps. Forty-eight years earlier, in December 1905, Gwyn Nicholls’s Wales had beaten the first All Blacks on the same ground by a single try, scored by the wing Teddy Morgan after passes from Dicky Owen, Cliff Pritchard and Rhys Gabe.[[cite:g22-bbc-teddytry,g22-wrm-eyewitness]] Both victories came at the Arms Park in December, both before a packed Cardiff crowd, and both are still sung about in the clubs of Wales.",
]
ADD["Wales beat the All Blacks, 1953"]["cy"] += [
    "## Wyth mlynedd a deugain yn ddiweddarach",
    "Gwyddai dynion 1953 eu bod yn cerdded yn ôl traed enwog. Wyth mlynedd a deugain ynghynt, ym mis Rhagfyr 1905, roedd Cymru Gwyn Nicholls wedi curo’r Crysau Duon cyntaf ar yr un cae o un cais, a sgoriwyd gan yr asgellwr Teddy Morgan wedi pasiau gan Dicky Owen, Cliff Pritchard a Rhys Gabe.[[cite:g22-bbc-teddytry,g22-wrm-eyewitness]] Daeth y ddwy fuddugoliaeth ar Barc yr Arfau ym mis Rhagfyr, y ddwy o flaen tyrfa lawn yng Nghaerdydd, a chenir am y ddwy o hyd yng nghlybiau Cymru.",
]

ADD["The Book of Aneirin"]["en"] += [
    "## One of the Four Ancient Books",
    "The Book of Aneirin is one of the Four Ancient Books of Wales, with the Black Book of Carmarthen, the Book of Taliesin and the Red Book of Hergest. Together they hold most of the oldest Welsh poetry that survives, and the National Library has shown the four side by side as icons of the nation.[[cite:e5-nlw-4books]] Of the four, the Book of Aneirin is the smallest, a book that could be slipped into a coat, and yet it keeps the poem that many count the oldest in the Welsh language.[[cite:e5-nlw-aneirin-exh]]",
]
ADD["The Book of Aneirin"]["cy"] += [
    "## Un o’r Pedwar Llyfr Hynafol",
    "Mae Llyfr Aneirin yn un o Bedwar Llyfr Hynafol Cymru, gyda Llyfr Du Caerfyrddin, Llyfr Taliesin a Llyfr Coch Hergest. Gyda’i gilydd maent yn dal y rhan fwyaf o’r farddoniaeth Gymraeg hynaf sydd wedi goroesi, ac mae’r Llyfrgell Genedlaethol wedi dangos y pedwar ochr yn ochr fel eiconau’r genedl.[[cite:e5-nlw-4books]] O’r pedwar, Llyfr Aneirin yw’r lleiaf, llyfr y gellid ei lithro i boced côt, ac eto mae’n cadw’r gerdd y mae llawer yn ei chyfrif yr hynaf yn yr iaith Gymraeg.[[cite:e5-nlw-aneirin-exh]]",
]

ADD["The Black Death"]["en"] += [
    "## The poet’s last lines",
    "Ieuan Gethin wrote while the sickness was all around him, and he died in March or April of 1349. His poem is one of the very few voices from inside Wales in that spring. ‘Woe is me of the shilling in the arm-pit,’ he wrote; ‘it is seething, terrible, wherever it may come.’ He set down what he saw with the exactness of a craftsman, the swelling like an apple or the head of an onion, so that nearly seven centuries later a reader can still see the pestilence through the eyes of a Welsh poet who met it face to face.[[cite:gl-carlin]]",
]
ADD["The Black Death"]["cy"] += [
    "## Llinellau olaf y bardd",
    "Ysgrifennodd Ieuan Gethin tra oedd yr haint o’i gwmpas ym mhobman, a bu farw ym Mawrth neu Ebrill 1349. Mae ei gerdd yn un o’r ychydig iawn o leisiau o’r tu mewn i Gymru yn y gwanwyn hwnnw. Gwae fi o’r swllt yn y gesail, ysgrifennodd; mae’n berwi, yn ofnadwy, lle bynnag y daw. Cofnododd yr hyn a welodd â manylder crefftwr, y chwydd fel afal neu ben nionyn, fel y gall darllenydd, bron saith canrif yn ddiweddarach, weld y pla drwy lygaid bardd o Gymro a’i cyfarfu wyneb yn wyneb.[[cite:gl-carlin]]",
]

ADD["The rising of Rhys ap Maredudd"]["en"] += [
    "## Dryslwyn today",
    "The ruins on the hill still tell the story of Rhys’s lordship. In the later thirteenth century, the Royal Commission records, two more walled courts were added on the north-east slopes, reaching down to the borough on the lower summit, so that castle and town together covered the whole long ridge above the Tywi.[[cite:e5-coflein-dryslwyn]] The castle has been excavated and its walls made safe for visitors, and Cadw now cares for it.[[cite:e5-coflein-dryslwyn,e5-cadw-dryslwyn]] From the top the visitor looks out over the Vale of Tywi, the heart of the old kingdom of Deheubarth, which Rhys ap Maredudd held for the line of the Lord Rhys and for which he fought until he could fight no more.[[cite:e5-dwb-rhys]]",
]
ADD["The rising of Rhys ap Maredudd"]["cy"] += [
    "## Dryslwyn heddiw",
    "Mae’r adfeilion ar y bryn yn dal i adrodd hanes arglwyddiaeth Rhys. Yn niwedd y drydedd ganrif ar ddeg, yn ôl y Comisiwn Brenhinol, ychwanegwyd dau gwrt caerog arall ar y llethrau gogledd-ddwyreiniol, yn ymestyn i lawr at y fwrdeistref ar y copa isaf, fel bod y castell a’r dref gyda’i gilydd yn gorchuddio’r grib hir gyfan uwchben Tywi.[[cite:e5-coflein-dryslwyn]] Cloddiwyd y castell a gwnaed ei furiau’n ddiogel i ymwelwyr, ac mae Cadw yn gofalu amdano heddiw.[[cite:e5-coflein-dryslwyn,e5-cadw-dryslwyn]] O’r copa mae’r ymwelydd yn edrych dros Ddyffryn Tywi, calon hen deyrnas Deheubarth, a ddaliodd Rhys ap Maredudd dros linach yr Arglwydd Rhys ac yr ymladdodd drosti nes na allai ymladd mwy.[[cite:e5-dwb-rhys]]",
]

ADD["Welsh for every child"]["en"] += [
    "## Schools by the Welsh they teach",
    "In 2020 the Welsh Government asked an independent review to look again at how schools are described by the Welsh they teach, and it set down the history in a few lines: the first designated Welsh-medium school in Llanelli in 1947, and the first Welsh-medium secondary school, Ysgol Glan Clwyd, in Rhyl in 1956.[[cite:e5-gov-review]] Its work led on to the three language categories for schools in the law of 2025.[[cite:g16-gov-act2025]]",
    "The school where the council story began is still growing. In April 2025 Carmarthenshire County Council began work to test a site beside Llanelli Leisure Centre for a new building for Ysgol Gymraeg Dewi Sant, nearly eighty years after its first 34 pupils sat down to learn in Welsh.[[cite:e5-carms-newschool,e5-carms-dewisant]]",
]
ADD["Welsh for every child"]["cy"] += [
    "## Ysgolion yn ôl y Gymraeg a ddysgant",
    "Yn 2020 gofynnodd Llywodraeth Cymru i adolygiad annibynnol edrych o’r newydd ar sut y disgrifir ysgolion yn ôl y Gymraeg a ddysgant, a chofnododd yr hanes mewn ychydig linellau: yr ysgol Gymraeg ddynodedig gyntaf yn Llanelli yn 1947, a’r ysgol uwchradd Gymraeg gyntaf, Ysgol Glan Clwyd, yn y Rhyl yn 1956.[[cite:e5-gov-review]] Arweiniodd ei waith at y tri chategori iaith i ysgolion yng nghyfraith 2025.[[cite:g16-gov-act2025]]",
    "Mae’r ysgol lle dechreuodd hanes y cynghorau yn dal i dyfu. Ym mis Ebrill 2025 dechreuodd Cyngor Sir Gâr waith i brofi safle wrth Ganolfan Hamdden Llanelli ar gyfer adeilad newydd i Ysgol Gymraeg Dewi Sant, bron wyth deg mlynedd wedi i’w 34 disgybl cyntaf eistedd i ddysgu yn Gymraeg.[[cite:e5-carms-newschool,e5-carms-dewisant]]",
]

ADD["Strata Florida"]["en"] += [
    "## Digging at Ystrad Fflur",
    "The Strata Florida Trust was set up as a charity in 2006, and in 2016 it bought the farm of Mynachlog Fawr. Its work grew out of a programme of archaeological and historical research that began here in 1999, as part of the training of students at the university in Lampeter.[[cite:e5-sft-about]] Professor David Austin directs the Strata Florida Project, and for twenty years the excavations have gone on, now as a public dig that anyone may join.[[cite:e5-uwtsd-austin,e5-sft-dig]] In the Trust’s own words, the abbey stands in a landscape of immense spiritual importance to the Welsh people for a thousand years.[[cite:e5-sft-about]]",
]
ADD["Strata Florida"]["cy"] += [
    "## Cloddio yn Ystrad Fflur",
    "Sefydlwyd Ymddiriedolaeth Ystrad Fflur yn elusen yn 2006, ac yn 2016 prynodd fferm Mynachlog Fawr. Tyfodd ei gwaith o raglen o ymchwil archaeolegol a hanesyddol a ddechreuodd yma yn 1999, yn rhan o hyfforddiant myfyrwyr y brifysgol yn Llanbedr Pont Steffan.[[cite:e5-sft-about]] Yr Athro David Austin sy’n cyfarwyddo Prosiect Ystrad Fflur, ac ers ugain mlynedd mae’r cloddio wedi mynd yn ei flaen, bellach fel cloddfa gyhoeddus y caiff unrhyw un ymuno â hi.[[cite:e5-uwtsd-austin,e5-sft-dig]] Yng ngeiriau’r Ymddiriedolaeth ei hun, saif yr abaty mewn tirwedd o bwys ysbrydol aruthrol i’r Cymry ers mil o flynyddoedd.[[cite:e5-sft-about]]",
]
