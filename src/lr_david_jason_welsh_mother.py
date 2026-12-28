"""David Jason and his mother from Merthyr: a long read (story-david-jason-welsh-mother.html, /en/long-reads/david-jason-welsh-mother,
/cy/erthyglau/david-jason-mam-o-gymru). For 2 February (born 2 February 1940, Edmonton, London).

He is living: only his public work, and what he has himself said in public about his mother, are used. Left out on purpose: his relationships,
his children, his twin, and recent news about him. Read for this page (no Wikipedia): Nation.Cymru, 2023; Welsh Histories; Dylan Thomas News
(Susan Penhaligon, 2013); Nostalgia Central; Open Plaques; Smooth Radio; Shady Old Lady's Guide to London; Penguin Books; TVmaze's guide to
David Jason: My Life on Screen; British Comedy Guide; Teesside Gazette, 2005; the show's own site; the London Welsh Centre; GENUKI; the Farmers'
Union of Wales; The Conversation; Four Nations History; A. J. Chandler; Hansard, 1938; Agor/CWM.
Refused, and left alone: a Wales on Sunday piece of 2013 on The Free Library (403), so nothing that rests on it alone is here. No open source gives
the year his mother left Merthyr, so no year is given.
"""
from lrkit import SA2, SA3, PD, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-dj-")
_NAT = "https://nation.cymru/culture/watch-del-boys-welsh-accent-in-only-fools-and-horses-is-a-hit-online-2/"
_WH = "https://welshhistories.co.uk/david-jason-welsh-roots/"
_DTN = "https://dylanthomasnews.com/2013/02/10/susan-penhaligon-talks-about-the-filming-of-under-milk-wood/"
_NOS = "https://nostalgiacentral.com/movies/movies-l-to-z/movies-u/under-milk-wood-1971/"
_OPL = "https://openplaques.org/people/23974"
_SMO = "https://smoothradio.com/news/entertainment/david-jason-age-wife-children-height-facts"
_SHO = "http://www.shadyoldlady.com/location/2871"
_PEN = "https://www.penguin.co.uk/books/417099/david-jason-my-life-by-david-jason/9780099581161"
_TVM = "https://www.tvmaze.com/shows/31431/david-jason-my-life-on-screen/episodeguide"
_BCG = "https://comedy.co.uk/people/david_jason"
_GAZ = "https://www.gazettelive.co.uk/news/local-news/knighthoods-for-del-and-tel-3796425.amp"
_EVE = "https://www.aneveningwithsirdavidjason.com/"
_LWC = "https://londonwelsh.org/discover/history/"
_GEN = "https://www.genuki.org.uk/big/wal/Bibliography/Welshlondon"
_FUW = "https://fuw.org.uk/news/13205-treading-the-golden-path-to-london"
_CON = "https://theconversation.com/women-in-wales-didnt-fare-as-well-as-other-female-workers-after-world-war-i-86864"
_FOU = "https://fournationshistory.wordpress.com/2018/03/20/from-bridget-to-mary-ann-historical-perceptions-of-domestic-servants-from-the-four-nations/"
_CHA = "https://chandlerozconsultants.wordpress.com/tag/little-moscow-maerdy/"
_HAN = "https://api.parliament.uk/historic-hansard/commons/1938/may/26/merthyr-tydfil"
_CWM = "http://www.agor.org.uk/cwm/themes/Life/economy/default.asp"

FIGS = {
    "dj-merthyr": fig("Hen Neuadd y Dref Merthyr.jpg", "Robin Drayton", SA2,
        "The old Town Hall of Merthyr Tydfil, the town that David Jason’s mother came from",
        "Hen Neuadd y Dref Merthyr Tudful, y dref yr hanai mam David Jason ohoni", 640, 480),
    "dj-dowlais": fig("Dowlais Works Blast Engine House - Wide.jpg", "Varitek", SA3,
        "The blast engine house at Dowlais, still standing where the great works closed in 1930",
        "Tŷ’r injan chwyth yn Nowlais, yn dal ar ei draed lle caeodd y gwaith mawr yn 1930", 1280, 850),
    "dj-fishguard": fig("Fishguard Harbour.JPG", "Tim A Lee", PD,
        "The old harbour at Fishguard, where Under Milk Wood was filmed",
        "Yr hen harbwr yn Abergwaun, lle ffilmiwyd Under Milk Wood", 1024, 768),
}

CITES = dict([
    _src("nat", "Nation.Cymru on Del Boy’s Welsh accent", "Nation.Cymru ar acen Gymreig Del Boy", "Watch: Del Boy’s Welsh accent in Only Fools and Horses is a hit online", "Nation.Cymru", "Nation.Cymru",
         "Olwen Jones of Merthyr; Ivor Hardy in ‘Modern Men’, 1996; Nogood Boyo; a play in Cardiff in 1977.",
         "Olwen Jones o Ferthyr; Ivor Hardy yn ‘Modern Men’, 1996; Nogood Boyo; drama yng Nghaerdydd yn 1977.", _NAT),
    _src("wh", "Welsh Histories, David Jason", "Welsh Histories, David Jason", "David Jason & the Welsh Connection", "Welsh Histories", "Welsh Histories",
         "His own words about his mother, Olwen Jones of Merthyr Tydfil.", "Ei eiriau ef ei hun am ei fam, Olwen Jones o Ferthyr Tudful.", _WH),
    _src("dtn", "Dylan Thomas News, 2013", "Dylan Thomas News, 2013", "Susan Penhaligon talks about the filming of Under Milk Wood", "Dylan Thomas News, 10 February 2013", "Dylan Thomas News, 10 Chwefror 2013",
         "Fishguard in February, the cast, the young David Jason in the hotel bar, and the gift of the film to Wales.",
         "Abergwaun ym mis Chwefror, y cast, David Jason ifanc ym mar y gwesty, a rhoi’r ffilm yn rhodd i Gymru.", _DTN),
    _src("nos", "Nostalgia Central, Under Milk Wood", "Nostalgia Central, Under Milk Wood", "Under Milk Wood (1971)", "Nostalgia Central", "Nostalgia Central",
         "Richard Burton’s backing, the fee of the three stars, and the harbour at Lower Town.", "Cefnogaeth Richard Burton, tâl y tair seren, a’r harbwr yn y Cwm.", _NOS),
    _src("opl", "Open Plaques, Fishguard", "Open Plaques, Abergwaun", "Under Milk Wood plaque, Lower Town Quayside, Fishguard", "Open Plaques", "Open Plaques",
         "The plaque at the quay gives the year of filming as 1971.", "Mae’r plac wrth y cei yn rhoi 1971 yn flwyddyn y ffilmio.", _OPL),
    _src("smo", "Smooth Radio, David Jason facts", "Smooth Radio, ffeithiau David Jason", "David Jason facts", "Smooth Radio", "Smooth Radio",
         "His parents and their work, his brother Arthur White, and the stage name.", "Ei rieni a’u gwaith, ei frawd Arthur White, a’r enw llwyfan.", _SMO),
    _src("sho", "Shady Old Lady’s Guide to London", "Shady Old Lady’s Guide to London", "David Jason’s Childhood Home", "Shady Old Lady’s Guide to London", "Shady Old Lady’s Guide to London",
         "The lost terraced house in Lodge Lane, and what his mother said about the bombs, from his autobiography.",
         "Y tŷ teras coll yn Lodge Lane, a’r hyn a ddywedodd ei fam am y bomiau, o’i hunangofiant.", _SHO),
    _src("pen", "Penguin Books, David Jason: My Life", "Penguin Books, David Jason: My Life", "David Jason: My Life", "Penguin Books, publisher’s page", "Penguin Books, tudalen y cyhoeddwr",
         "The market porter’s son, the electrician, the parts, and 24.35 million viewers in 1996.", "Mab y porthor marchnad, y trydanwr, y rhannau, a 24.35 miliwn o wylwyr yn 1996.", _PEN),
    _src("tvm", "TVmaze, David Jason: My Life on Screen", "TVmaze, David Jason: My Life on Screen", "David Jason: My Life on Screen, episode guide", "TVmaze", "TVmaze",
         "Bournemouth Pier, Michael Palin, Edgar Briggs, Pop Larkin, and Catherine Zeta-Jones on the screen from New York.",
         "Pier Bournemouth, Michael Palin, Edgar Briggs, Pop Larkin, a Catherine Zeta-Jones ar y sgrin o Efrog Newydd.", _TVM),
    _src("bcg", "British Comedy Guide, David Jason", "British Comedy Guide, David Jason", "Sir David Jason", "British Comedy Guide", "British Comedy Guide",
         "Born David John White in Edmonton, north London; trained and worked as an electrician.", "Ganed yn David John White yn Edmonton, gogledd Llundain; hyfforddodd a gweithiodd yn drydanwr.", _BCG),
    _src("btg", "British Theatre Guide, listing", "British Theatre Guide, rhestr", "An Evening with Sir David Jason", "British Theatre Guide", "British Theatre Guide",
         "His early days in amateur dramatics.", "Ei ddyddiau cynnar ym myd y ddrama amatur.", "https://www.britishtheatreguide.info/listings/6851"),
    _src("gaz", "Teesside Gazette, June 2005", "Teesside Gazette, Mehefin 2005", "Knighthoods for Del and Tel", "Teesside Gazette, 11 June 2005", "Teesside Gazette, 11 Mehefin 2005",
         "The knighthood in the Queen’s Birthday Honours.", "Ei urddo’n farchog yn Anrhydeddau Pen-blwydd y Frenhines.", _GAZ),
    _src("eve", "An Evening with Sir David Jason", "An Evening with Sir David Jason", "An Evening with Sir David Jason", "The show’s own site, tour dates", "Gwefan y sioe ei hun, dyddiadau’r daith",
         "The theatres on the tour, the Arena at Swansea among them.", "Theatrau’r daith, a’r Arena yn Abertawe yn eu plith.", _EVE),
    _src("lwc", "London Welsh Centre, history", "Canolfan Cymry Llundain, hanes", "History", "London Welsh Centre, Gray’s Inn Road", "Canolfan Cymry Llundain, Gray’s Inn Road",
         "The Young Wales Association of 1920, the building of 1930 and 1937, and the wartime club.", "Y Young Wales Association, 1920, adeilad 1930 a 1937, a’r clwb adeg y rhyfel.", _LWC),
    _src("gen", "GENUKI, The Welsh in London", "GENUKI, Y Cymry yn Llundain", "The Welsh in London, 1500–2000", "GENUKI, notes on the book edited by Emrys Jones", "GENUKI, nodiadau ar y llyfr a olygwyd gan Emrys Jones",
         "Dairymen, drapers and chapels, then shopworkers, industrial workers and servants in the Depression.", "Gwŷr llaeth, dilledyddion a chapeli, yna gweithwyr siop, gweithwyr diwydiant a morynion yn y Dirwasgiad.", _GEN),
    _src("fuw", "Farmers’ Union of Wales, 2018", "Undeb Amaethwyr Cymru, 2018", "Treading the golden path to London", "Angharad Evans, Farmers’ Union of Wales", "Angharad Evans, Undeb Amaethwyr Cymru",
         "The milk trade of the Cardiganshire Welsh in London, and nine of twelve children from one farm.", "Masnach laeth y Cardis yn Llundain, a naw o ddeuddeg plentyn o’r un fferm.", _FUW),
    _src("con", "The Conversation, women after the First World War", "The Conversation, menywod wedi’r Rhyfel Byd Cyntaf", "Women in Wales didn’t fare as well as other female workers after World War I", "The Conversation, 2017", "The Conversation, 2017",
         "At least 10,000 young women from Wales in service in London by 1931, and the training centres in the valleys.", "O leiaf 10,000 o fenywod ifanc o Gymru’n gweini yn Llundain erbyn 1931, a’r canolfannau hyfforddi yn y cymoedd.", _CON),
    _src("fou", "Four Nations History, 2018", "Four Nations History, 2018", "From Bridget to Mary Ann: Historical Perceptions of Domestic Servants from the Four Nations", "Four Nations History Network", "Rhwydwaith Four Nations History",
         "The Welsh girls who came to London in the early 1930s, after Mari A. Williams.", "Y merched o Gymru a ddaeth i Lundain ar ddechrau’r 1930au, ar ôl Mari A. Williams.", _FOU),
    _src("cha", "A. J. Chandler on the valleys and migration", "A. J. Chandler ar y cymoedd ac ymfudo", "Little Moscow (Maerdy)", "A. J. Chandler, history of migration from the south Wales coalfield", "A. J. Chandler, hanes ymfudo o faes glo’r de",
         "The Merthyr school-leavers of 1934, the 256 girls of 1935–37, the servants of London, Haydn Roberts’s bus, and Slough.",
         "Merthyr a’i merched ysgol yn 1934, y 256 o ferched 1935–37, morynion Llundain, bws Haydn Roberts, a Slough.", _CHA),
    _src("han", "Hansard, 26 May 1938", "Hansard, 26 Mai 1938", "Merthyr Tydfil, House of Commons, 26 May 1938", "Hansard, volume 336", "Hansard, cyfrol 336",
         "The number out of work in Merthyr Tydfil on 4 April 1938.", "Nifer y di-waith ym Merthyr Tudful ar 4 Ebrill 1938.", _HAN),
    _src("cwm", "Coalfield Web Materials, the economy", "Coalfield Web Materials, yr economi", "Economy", "Coalfield Web Materials, Swansea University", "Coalfield Web Materials, Prifysgol Abertawe",
         "Merthyr Tydfil the largest town in Wales, with 40 per cent of Britain’s iron made in its area by 1850.", "Merthyr Tudful yn dref fwyaf Cymru, a 40 y cant o haearn Prydain yn cael ei wneud yn ei hardal erbyn 1850.", _CWM),
])

TITLE = "David Jason: The Merthyr Mother Behind Del Boy"
TITLE_CY = "David Jason: Y Fam o Ferthyr y Tu Ôl i Del Boy"

_BOTH = [
    ("It was February in Fishguard, and it was raining. A film company had come to the harbour to make Under Milk Wood, and the actors were staying at an hotel. Susan Penhaligon, who had a part in it, walked into the bar on her first night and heard them talking. They were talking in Cymraeg.[[dtn]]",
     "Mis Chwefror oedd hi yn Abergwaun, ac roedd hi’n bwrw glaw. Daethai cwmni ffilm i’r harbwr i wneud Under Milk Wood, ac roedd yr actorion yn aros mewn gwesty. Cerddodd Susan Penhaligon, a oedd â rhan ynddi, i mewn i’r bar ar ei noson gyntaf a’u clywed yn siarad. Cymraeg yr oeddent yn ei siarad.[[dtn]]"),
    ("One of the young men in that bar was not known to anybody yet. He was fooling about and making the others laugh. She thought, she said, that he was going to be successful one day.[[dtn]]",
     "Roedd un o’r dynion ifanc yn y bar hwnnw heb fod yn adnabyddus i neb eto. Chwarae’r ffŵl yr oedd, a gwneud i’r lleill chwerthin. Meddyliodd hithau, meddai, y byddai’n llwyddo ryw ddydd.[[dtn]]"),
    ("He was David Jason, and he was a Londoner. But the part he had been given was Nogood Boyo, the idlest young man in Dylan Thomas’s Welsh town, and he had a better claim to it than most Londoners.[[dtn,nat]] His mother was Olwen Jones, and she came from Merthyr Tydfil.[[nat,wh]]",
     "David Jason oedd hwn, a Llundeiniwr ydoedd. Ond y rhan a gawsai oedd Nogood Boyo, y llanc diocaf yn nhref Gymreig Dylan Thomas, ac roedd ganddo well hawl iddi na’r rhan fwyaf o Lundeinwyr.[[dtn,nat]] Olwen Jones oedd ei fam, ac un o Ferthyr Tudful oedd hi.[[nat,wh]]"),
    ("|| Who | Sir David Jason, actor, born David John White", "|| Pwy | Syr David Jason, actor, a aned yn David John White"),
    ("|| Born | 2 February 1940, at Edmonton in north London", "|| Ganed | 2 Chwefror 1940, yn Edmonton, gogledd Llundain"),
    ("|| His mother | Olwen Jones, from Merthyr Tydfil", "|| Ei fam | Olwen Jones, o Ferthyr Tudful"),
    ("|| His father | Arthur White, a porter at Billingsgate fish market", "|| Ei dad | Arthur White, porthor ym marchnad bysgod Billingsgate"),
    ("|| In Wales | Nogood Boyo in Under Milk Wood, filmed at Fishguard", "|| Yng Nghymru | Nogood Boyo yn Under Milk Wood, a ffilmiwyd yn Abergwaun"),
    ("|| Best known for | Del Boy in Only Fools and Horses", "|| Enwocaf am | Del Boy yn Only Fools and Horses"),
    ("## And She Was Welsh, So She Sang", "## Cymraes Oedd Hi, Felly Canai"),
    ("He has often talked about her. ‘My mum, Olwen, was a bright and talkative woman who loved a gossip and a story,’ he has said. She got a word wrong now and again. ‘And she was Welsh, so, of course, she sang.’[[wh]]",
     "Mae wedi siarad amdani’n aml. Menyw fywiog a siaradus oedd ei fam, meddai, un a oedd yn hoff iawn o glonc ac o stori. Byddai’n cael gair yn anghywir weithiau. A chan mai Cymraes oedd hi, meddai wedyn, roedd hi’n canu, wrth gwrs.[[wh]]"),
    ("A woman who tells stories, and sings about the house, and now and then says a word that is nearly the right one: anybody who has watched the Trotters round their table at Peckham will feel that they have met some of this before. Del Boy never could leave a grand word alone. Her son played him for more than twenty years.[[nat,pen]]",
     "Menyw sy’n adrodd straeon, ac yn canu o gwmpas y tŷ, ac yn dweud ambell air sydd bron yn iawn: bydd unrhyw un a wyliodd y Trotters o gwmpas eu bwrdd yn Peckham wedi cwrdd â rhywfaint o hyn o’r blaen. Ni fedrai Del Boy erioed adael llonydd i air mawr. Bu ei mab yn ei chwarae am fwy nag ugain mlynedd.[[nat,pen]]"),
    ("Olwen is a very old name in Wales. It is the name of the giant’s daughter in Culhwch and Olwen, whom Arthur’s men went out to find. White trefoils grew up behind her wherever she trod.",
     "Hen enw iawn yng Nghymru yw Olwen. Dyna enw merch y cawr yn Culhwch ac Olwen, yr aeth gwŷr Arthur allan i chwilio amdani. Tyfai meillion gwynion ar ei hôl ble bynnag y sangai."),
    ("-> library-mabinogion-culhwch.html | Culhwch and Olwen, in the Library", "-> library-mabinogion-culhwch.html | Culhwch ac Olwen, yn y Llyfrgell"),
    ("## The Town She Came From", "## Y Dref y Daeth Ohoni"),
    ("Merthyr Tydfil was once the place that people went to. When iron took over from copper as the chief metal of Wales, Merthyr became the largest town in the country. By 1850 two-fifths of all the iron made in Britain was made there and round about.[[cwm]]",
     "Lle yr âi pobl iddo oedd Merthyr Tudful ar un adeg. Pan ddaeth haearn i gymryd lle copr yn brif fetel Cymru, Merthyr oedd tref fwyaf y wlad. Erbyn 1850 yno ac yn y cyffiniau y gwneid dwy ran o bump o holl haearn Prydain.[[cwm]]"),
    ("!! dj-merthyr", "!! dj-merthyr"),
    ("-> town-merthyr-tydfil.html | Merthyr Tydfil, the iron town", "-> town-merthyr-tydfil.html | Merthyr Tudful, tref yr haearn"),
    ("Then the iron and the steel went down to the sea. Dowlais, which had once been the biggest ironworks in the world, built its new steelworks on the shore at Cardiff in 1891, and in 1930 the old works above Merthyr stopped.[[cite:g4c-dow-hlc]] In the coal valleys all round men were out of work by the thousand.",
     "Yna aeth yr haearn a’r dur i lawr at y môr. Adeiladodd Dowlais, a fu unwaith yn waith haearn mwyaf y byd, ei gwaith dur newydd ar y lan yng Nghaerdydd yn 1891, ac yn 1930 peidiodd yr hen waith uwchlaw Merthyr.[[cite:g4c-dow-hlc]] Yn y cymoedd glo o gwmpas roedd dynion yn ddi-waith wrth y miloedd."),
    ("!! dj-dowlais", "!! dj-dowlais"),
    ("S. O. Davies, who sat for Merthyr, asked in the House of Commons in May 1938 how many there were. The Minister of Labour had counted them on one day in April. There were 8,298 people on the books at the Merthyr exchanges, and some of them were only fourteen or fifteen years old.[[han]]",
     "Gofynnodd S. O. Davies, yr aelod dros Ferthyr, yn Nhŷ’r Cyffredin ym mis Mai 1938 faint ohonynt oedd yno. Roedd y Gweinidog Llafur wedi’u cyfrif ar un diwrnod ym mis Ebrill. Roedd 8,298 o bobl ar y llyfrau yng nghyfnewidfeydd Merthyr, a rhai ohonynt heb fod ond yn bedair ar ddeg neu’n bymtheg oed.[[han]]"),
    ("So the road began to run the other way. It ran to Slough and Oxford, where there were new factories, and to London, where there was a bit of everything.[[cha]] When marchers from south Wales came through Slough on their way to London in 1936 there were eleven thousand people out to cheer them. The place had filled up with people from the valleys, and was a little Wales.[[cha]]",
     "Felly dechreuodd y ffordd redeg i’r cyfeiriad arall. Rhedai i Slough a Rhydychen, lle’r oedd ffatrïoedd newydd, ac i Lundain, lle’r oedd ychydig o bopeth.[[cha]] Pan ddaeth gorymdeithwyr o’r de drwy Slough ar eu ffordd i Lundain yn 1936 roedd un fil ar ddeg o bobl allan i’w cymeradwyo. Roedd y lle wedi llenwi â phobl o’r cymoedd, ac yn Gymru fach.[[cha]]"),
    ("The government had a scheme to move the young out of the valleys, and there were people who fought against it. In May 1936 it was argued over for two days at Barry. Aneurin Bevan said that there was no sense in putting new industries round London when they could be put in the Rhondda. One speaker thought that no great harm was being done, for the people of his part had only been incomers themselves. Elfan Rees, of the council for social service, got up and answered him. ‘It is not only the young, it is not only the best, it is also the Welsh who are going,’ he said. ‘It is the people with the roots who are going.’[[cha]]",
     "Roedd gan y llywodraeth gynllun i symud yr ifanc o’r cymoedd, ac roedd rhai’n ymladd yn ei erbyn. Ym mis Mai 1936 bu dau ddiwrnod o ddadlau amdano yn y Barri. Dywedodd Aneurin Bevan nad oedd synnwyr mewn rhoi diwydiannau newydd o gwmpas Llundain pan ellid eu rhoi yn y Rhondda. Credai un siaradwr nad oedd llawer o niwed yn cael ei wneud, gan mai pobl ddŵad oedd pobl ei ardal ef. Cododd Elfan Rees, o’r cyngor gwasanaeth cymdeithasol, a’i ateb. Nid yr ifanc yn unig oedd yn mynd, meddai, na’r goreuon yn unig, ond y Cymry hefyd, a’r bobl â’r gwreiddiau oedd y rhai a âi.[[cha]]"),
    ("## The Girls Went First", "## Y Merched a Aeth Gyntaf"),
    ("People remember the men who went. But in the late 1920s and early 1930s more women than men were leaving the south Wales coalfield.[[cha]] There was very little paid work at home for a girl. In London there were big houses, and somebody had to light the fires in them.",
     "Y dynion a aeth yw’r rhai a gofir. Ond ar ddiwedd y 1920au a dechrau’r 1930au roedd mwy o fenywod nag o ddynion yn gadael maes glo’r de.[[cha]] Ychydig iawn o waith cyflog oedd gartref i ferch. Yn Llundain roedd tai mawr, ac roedd yn rhaid i rywun gynnau’r tanau ynddynt."),
    ("The Welsh had a good name there. Mistresses thought them honest, and put it down to the chapel. They could also be had more cheaply.[[con]] The Ministry of Labour opened training centres in the valley towns to get girls ready for the work, and by 1931 at least ten thousand young women from Wales were in service in London alone.[[con]] About one in twelve of all the servants in London had been born in Wales.[[cha]]",
     "Roedd gair da i’r Cymry yno. Credai’r meistresi eu bod yn onest, a’r capel, yn eu barn hwy, oedd yn cyfrif am hynny. Gellid eu cael yn rhatach hefyd.[[con]] Agorodd y Weinyddiaeth Lafur ganolfannau hyfforddi yn nhrefi’r cymoedd i baratoi merched at y gwaith, ac erbyn 1931 roedd o leiaf ddeng mil o fenywod ifanc o Gymru’n gweini yn Llundain yn unig.[[con]] Yng Nghymru y ganed tua un o bob deuddeg o holl forynion Llundain.[[cha]]"),
    ("In Merthyr it was what girls expected. In 1934 the ones who were about to leave school were asked what they would like to do, and two out of three said domestic service. Between 1935 and 1937 the town found places in other districts for 256 girls. Nineteen of them went into factories.[[cha]] Their mothers did not care for the idea of a factory, and the girls themselves could not picture what they would do there in the evenings.[[cha]]",
     "Ym Merthyr dyna a ddisgwyliai merched. Yn 1934 gofynnwyd i’r rhai a oedd ar fin gadael yr ysgol beth yr hoffent ei wneud, a dywedodd dwy o bob tair mai gweini. Rhwng 1935 ac 1937 cafodd y dref leoedd i 256 o ferched mewn ardaloedd eraill. Aeth pedair ar bymtheg ohonynt i ffatrïoedd.[[cha]] Nid oedd eu mamau’n hoffi’r syniad o ffatri, ac ni allai’r merched eu hunain ddychmygu beth a wnaent yno gyda’r nos.[[cha]]"),
    ("It was a lonely life to begin with. They were very young, a long way from home, and in another person’s house. When they did find each other they talked Cymraeg together.[[fou]] Many only meant to stay for a year or two. They would go home and marry, or look after a mother who was failing.[[cha]]",
     "Bywyd unig oedd hwn i ddechrau. Roeddent yn ifanc iawn, ymhell o gartref, ac yn nhŷ rhywun arall. Pan gaent hyd i’w gilydd siaradent Gymraeg â’i gilydd.[[fou]] Am flwyddyn neu ddwy’n unig y bwriadai llawer aros. Aent adref a phriodi, neu ofalu am fam yr oedd ei hiechyd yn dirywio.[[cha]]"),
    ("Boys went too. Haydn Roberts of the Rhondda was a butcher’s boy, and he knew that he would be put off as soon as he turned sixteen. In 1932 a daily bus had started to run overnight to London, and the fare to Uxbridge was fourteen shillings, or seventy pence. He saved it up. He told his mother on the night that he was going.[[cha]]",
     "Âi bechgyn hefyd. Gwas cigydd yn y Rhondda oedd Haydn Roberts, a gwyddai y câi ei droi allan cyn gynted ag y byddai’n un ar bymtheg. Yn 1932 roedd bws dyddiol wedi dechrau rhedeg dros nos i Lundain, a phedwar swllt ar ddeg, neu saith deg ceiniog, oedd y tâl i Uxbridge. Cynilodd yr arian. Dywedodd wrth ei fam ar y noson yr oedd yn mynd.[[cha]]"),
    ("## The Other Capital of Wales", "## Prifddinas Arall Cymru"),
    ("There had been Welsh people in London for hundreds of years. The dairymen and the drapers came in the nineteenth century, and they built chapels.[[gen]] A great deal of the milk trade came from Cardiganshire. They kept the cows in the middle of the city, and sold the milk over the counter and from door to door. Nine of the twelve children of one farm near Llanddewi Brefi went into it.[[fuw]]",
     "Bu Cymry yn Llundain ers cannoedd o flynyddoedd. Yn y bedwaredd ganrif ar bymtheg y daeth y gwŷr llaeth a’r dilledyddion, a chodi capeli.[[gen]] O Geredigion y deuai llawer iawn o’r fasnach laeth. Cadwent y gwartheg yng nghanol y ddinas, a gwerthu’r llaeth dros y cownter ac o ddrws i ddrws. Aeth naw o ddeuddeg plentyn un fferm ger Llanddewibrefi iddi.[[fuw]]"),
    ("The young ones who came after the First World War wanted somewhere to go that was not a chapel. In October 1920 more than four hundred of them met in Baker Street, with Margaret Lloyd George in the chair, and started a Young Wales Association. For ten years it had no home. It met in a little café in Villiers Street, and then in rooms, and then in a hotel.[[lwc]]",
     "Roedd ar y rhai ifanc a ddaeth wedi’r Rhyfel Byd Cyntaf eisiau lle i fynd iddo nad oedd yn gapel. Ym mis Hydref 1920 cyfarfu mwy na phedwar cant ohonynt yn Baker Street, a Margaret Lloyd George yn y gadair, a sefydlu’r Young Wales Association. Am ddeng mlynedd ni fu ganddi gartref. Cyfarfyddai mewn caffi bach yn Villiers Street, yna mewn ystafelloedd, ac yna mewn gwesty.[[lwc]]"),
    ("Then Sir Howell Williams, who was a builder, bought a piece of ground off Gray’s Inn Road and gave it to them. Margaret Lloyd George opened the first part of the house on 29 November 1930. The front was finished in 1937, with a lounge and a tea-room in oak, and a gymnasium and a billiard room upstairs. It was dedicated to those who had been lost in the war.[[lwc]] In the next war it gave beds and meals to Welsh men and women in uniform who were passing through.[[lwc]] It is still there, with three choirs, and you can still go in off Gray’s Inn Road and learn Cymraeg.[[lwc]]",
     "Yna prynodd Syr Howell Williams, adeiladwr, ddarn o dir ger Gray’s Inn Road a’i roi iddynt. Agorodd Margaret Lloyd George ran gyntaf y tŷ ar 29 Tachwedd 1930. Gorffennwyd y tu blaen yn 1937, gyda lolfa ac ystafell de mewn derw, a champfa ac ystafell filiards i fyny’r grisiau. Cyflwynwyd ef er cof am y rhai a gollwyd yn y rhyfel.[[lwc]] Yn y rhyfel nesaf rhoddodd welyau a phrydau i Gymry mewn lifrai a oedd yn mynd drwy’r ddinas.[[lwc]] Mae yno o hyd, a thri chôr ganddo, a gellwch ddal i droi i mewn o Gray’s Inn Road a dysgu Cymraeg.[[lwc]]"),
    ("That was the Welsh London of the years when Olwen Jones of Merthyr made her home in the city. She married a man from the fish market.", "Dyna Lundain y Cymry yn y blynyddoedd pan wnaeth Olwen Jones o Ferthyr ei chartref yn y ddinas. Priododd ddyn o’r farchnad bysgod."),
    ("## God Moving His Furniture", "## Duw yn Symud ei Ddodrefn"),
    ("Arthur White was a porter at Billingsgate, and she went out cleaning.[[smo]] They lived in Lodge Lane at Finchley, in a very small terraced house. Their son Arthur was born in 1933, and David came in the first winter of the war.[[smo,sho,bcg]] The house has gone. It is the way in to a car park now.[[sho]]",
     "Porthor yn Billingsgate oedd Arthur White, ac âi hithau allan i lanhau.[[smo]] Yn Lodge Lane, Finchley, yr oeddent yn byw, mewn tŷ teras bach iawn. Ganed eu mab Arthur yn 1933, a daeth David yng ngaeaf cyntaf y rhyfel.[[smo,sho,bcg]] Mae’r tŷ wedi mynd. Y ffordd i mewn i faes parcio ydyw bellach.[[sho]]"),
    ("The first thing that he can remember is a noise like thunder. The walls shook, and the floor. He asked his mother what it was. She held him close, he wrote in his autobiography, and told him that it was nothing to worry about. ‘It’s just God moving his furniture around.’[[sho]]",
     "Y peth cyntaf y mae’n ei gofio yw sŵn fel taranau. Crynai’r waliau, a’r llawr. Gofynnodd i’w fam beth ydoedd. Daliodd hi ef yn dynn, ysgrifennodd yn ei hunangofiant, a dweud wrtho nad oedd dim i boeni amdano. Dim ond Duw oedd yno, yn symud ei ddodrefn.[[sho]]"),
    ("It was the German air force. He put it more neatly than that when he came to write the book: it was Hitler, moving London around.[[sho]]",
     "Awyrlu’r Almaen oedd yno. Rhoddodd ef y peth yn daclusach pan ddaeth i ysgrifennu’r llyfr: Hitler oedd wrthi, yn symud Llundain.[[sho]]"),
    ("That is as good a line as any that were written for him later. She said it with a frightened child in her arms and the bombs coming down on London.",
     "Mae honno gystal llinell â dim a ysgrifennwyd ar ei gyfer wedyn. A phlentyn ofnus yn ei breichiau y dywedodd hi hynny, a’r bomiau’n disgyn ar Lundain."),
    ("Arthur and David both became actors. Years afterwards, when David was Detective Inspector Frost, Arthur turned up at the police station as Ernie Trigg, the man who kept the files.[[smo]]",
     "Aeth Arthur a David ill dau yn actorion. Flynyddoedd wedyn, pan oedd David yn Dditectif Arolygydd Frost, ymddangosodd Arthur yng ngorsaf yr heddlu yn Ernie Trigg, y dyn a gadwai’r ffeiliau.[[smo]]"),
    ("## The Electrician", "## Y Trydanwr"),
    ("He did not start as an actor. He trained as an electrician, and worked at it, and he learned to act among amateurs.[[bcg,pen,btg]] When he did go professional there was already a David White on the books. So he took Jason, from Jason and the Argonauts.[[smo]]",
     "Nid actor ydoedd i ddechrau. Hyfforddodd yn drydanwr, a gweithio wrth hynny, a dysgodd actio ymhlith amaturiaid.[[bcg,pen,btg]] Pan aeth yn actor wrth ei alwedigaeth roedd David White ar y llyfrau’n barod. Felly cymerodd Jason, o hanes Jason a’r Argonawtiaid.[[smo]]"),
    ("Somebody saw him in a show on Bournemouth Pier, and that got him on television, in a children’s programme with Michael Palin.[[tvm]] Ronnie Barker became his guide in the trade, and he was with Barker in Porridge and then in Open All Hours, as Granville, the errand boy who never got away from the shop.[[pen,gaz]] The others from the children’s show went off and made Monty Python. He went off and played a hopeless spy called Edgar Briggs, and threw himself about so bravely that the TV Times called him ‘TV’s man of action’.[[tvm]]",
     "Gwelodd rhywun ef mewn sioe ar Bier Bournemouth, a chafodd hynny ef ar y teledu, mewn rhaglen blant gyda Michael Palin.[[tvm]] Daeth Ronnie Barker yn athro iddo yn y grefft, a bu gyda Barker yn Porridge ac yna yn Open All Hours, yn Granville, y gwas siop na châi byth ddianc.[[pen,gaz]] Aeth y lleill o’r rhaglen blant ymlaen i wneud Monty Python. Aeth yntau i chwarae ysbïwr anobeithiol o’r enw Edgar Briggs, a’i daflu ei hun o gwmpas mor ddewr nes i’r TV Times ei alw’n ddyn mentrus y teledu.[[tvm]]"),
    ("## Nogood Boyo", "## Nogood Boyo"),
    ("The film came before most of that. Richard Burton wanted it made so much that he backed it himself. He and Elizabeth Taylor and Peter O’Toole did it for ten thousand pounds each, which was very little for them.[[nos]] The cast was mostly Welsh, with Siân Phillips and Victor Spinetti and Angharad Rees in it, and Ruth Madoc, whom everybody would know later in a yellow coat.[[dtn,nos]]",
     "Cyn y rhan fwyaf o hynny y daeth y ffilm. Roedd ar Richard Burton gymaint o eisiau ei gweld nes iddo ei chefnogi ei hun. Gwnaeth ef ac Elizabeth Taylor a Peter O’Toole hi am ddeng mil o bunnoedd yr un, ac ychydig iawn oedd hynny iddynt hwy.[[nos]] Cymry oedd y rhan fwyaf o’r cast, gyda Siân Phillips a Victor Spinetti ac Angharad Rees ynddo, a Ruth Madoc, y byddai pawb yn ei hadnabod wedyn mewn cot felen.[[dtn,nos]]"),
    ("!! dj-fishguard", "!! dj-fishguard"),
    ("-> town-fishguard.html | Fishguard, the town that saw the last invasion", "-> town-fishguard.html | Abergwaun, y dref a welodd y goresgyniad olaf"),
    ("They used the old harbour at Lower Town for the little seaside place where the play happens. There is a plaque on the quay that says 1971.[[nos,opl]] It is always spring in Under Milk Wood. It was not spring at Fishguard. There was mud everywhere, Susan Penhaligon said, and they stood about in the street at night for hours in the wind.[[dtn]]",
     "Yr hen harbwr yn y Cwm oedd y lle bach glan môr y digwydd y ddrama ynddo. Mae plac ar y cei sy’n dweud 1971.[[nos,opl]] Mae hi wastad yn wanwyn yn Under Milk Wood. Nid oedd hi’n wanwyn yn Abergwaun. Roedd mwd ym mhobman, meddai Susan Penhaligon, a safent yn y stryd gyda’r nos am oriau yn y gwynt.[[dtn]]"),
    ("Nogood Boyo is the young fisherman who lies in his boat doing nothing. It was David Jason’s first part in a film.[[nat]] He was a man from north London, playing a Welshman in the middle of a company of Welsh actors. But he had been listening to a Welsh mother since before he could talk.",
     "Nogood Boyo yw’r pysgotwr ifanc sy’n gorwedd yn ei gwch heb wneud dim. Dyna ran gyntaf David Jason mewn ffilm.[[nat]] Dyn o ogledd Llundain ydoedd, yn chwarae Cymro yng nghanol cwmni o actorion o Gymru. Ond buasai’n gwrando ar fam o Gymraes ers cyn iddo fedru siarad."),
    ("In 2012 the director, Andrew Sinclair, gave the film to the people of Wales. What it earns goes to the arts here, and the papers and things that he had kept from the making of it are in the National Library at Aberystwyth.[[dtn]] So David Jason’s first film belongs to his mother’s country.",
     "Yn 2012 rhoddodd y cyfarwyddwr, Andrew Sinclair, y ffilm i bobl Cymru. Mae’r hyn a enilla’n mynd at y celfyddydau yma, ac mae’r papurau a’r pethau a gadwodd o’r gwaith yn y Llyfrgell Genedlaethol yn Aberystwyth.[[dtn]] Felly gwlad ei fam biau ffilm gyntaf David Jason."),
    ("-> person-dylan-thomas.html | Dylan Thomas, the poet of Cwmdonkin Drive", "-> person-dylan-thomas.html | Dylan Thomas, bardd Cwmdonkin Drive"),
    ("## Ivor Hardy", "## Ivor Hardy"),
    ("He was back in Wales in 1977, touring in a play, and at Cardiff a friend from the film came to see him in it. She was Olwen Rees, who had been Gwennie in Under Milk Wood, so there was an Olwen in the house.[[nat]] Four years after that he put on a sheepskin coat and a flat cap, and got into a worn-out three-wheeled van, and that was that.[[pen]]",
     "Roedd yn ôl yng Nghymru yn 1977, ar daith gyda drama, ac yng Nghaerdydd daeth cyfaill o’r ffilm i’w weld ynddi. Olwen Rees oedd hi, a fu’n Gwennie yn Under Milk Wood, ac felly roedd Olwen yn y gynulleidfa.[[nat]] Bedair blynedd wedyn gwisgodd got groen dafad a chap fflat, a mynd i mewn i hen fan dair olwyn, a dyna ni.[[pen]]"),
    ("Only Fools and Horses began in 1981. It was about two brothers from a tower block in Peckham who were going to be millionaires this time next year. At Christmas in 1996, when they did become millionaires, 24.35 million people watched it, and no comedy in Britain has ever had so many.[[pen]]",
     "Yn 1981 y dechreuodd Only Fools and Horses. Hanes dau frawd o floc o fflatiau yn Peckham ydoedd, a oedd yn mynd i fod yn filiwnyddion yr adeg hon y flwyddyn nesaf. Adeg y Nadolig 1996, pan ddaethant yn filiwnyddion, gwyliodd 24.35 miliwn o bobl y rhaglen, ac ni fu gan yr un gomedi ym Mhrydain gymaint erioed.[[pen]]"),
    ("In the same set of three that Christmas there is a scene that has come round again. Rodney is trying for a new job, and has a talk with a Welsh businessman called Ivor Hardy. He is Del, of course, putting on the voice, and he winds his brother up for all that he is worth.[[nat]]",
     "Yn yr un set o dair y Nadolig hwnnw mae golygfa sydd wedi dod yn ôl i’r golwg. Mae Rodney’n gwneud cais am swydd newydd, a chaiff sgwrs â dyn busnes o Gymru o’r enw Ivor Hardy. Del sydd yno, wrth gwrs, yn gwneud y llais, ac yn tynnu coes ei frawd i’r eithaf.[[nat]]"),
    ("People who were not born in 1996 have been passing it round on their telephones.[[nat]] It is a Welsh voice, and he did not have to go far to find it.",
     "Mae pobl nad oeddent wedi’u geni yn 1996 wedi bod yn ei phasio o ffôn i ffôn.[[nat]] Llais Cymro yw’r llais, ac nid oedd raid iddo fynd ymhell i gael hyd iddo."),
    ("## Pop Larkin’s Welsh Daughter", "## Merch Gymreig Pop Larkin"),
    ("In 1991 he was Pop Larkin in The Darling Buds of May. It was set on a farm in Kent. The part of Mariette, the eldest girl, went to a young actress from Swansea. Her name was Catherine Zeta-Jones, and it made her known all over Britain almost overnight.[[cite:tp3-bbcw-czj-bio,g67-bbc-czj-2003]]",
     "Yn 1991 ef oedd Pop Larkin yn The Darling Buds of May. Ar fferm yng Nghaint yr oedd honno. Aeth rhan Mariette, y ferch hynaf, i actores ifanc o Abertawe. Catherine Zeta-Jones oedd ei henw, a daeth yn adnabyddus ledled Prydain bron dros nos.[[cite:tp3-bbcw-czj-bio,g67-bbc-czj-2003]]"),
    ("-> person-catherine-zeta-jones.html | Catherine Zeta-Jones, from Swansea to Hollywood", "-> person-catherine-zeta-jones.html | Catherine Zeta-Jones, o Abertawe i Hollywood"),
    ("So for a time one of the best-known families on British television had a father whose mother was from Merthyr and a daughter from Mumbles. When he went back to the farm many years later to make a programme about his life, she came up on a screen from New York to talk to him.[[tvm]]",
     "Felly am gyfnod roedd gan un o deuluoedd enwocaf teledu Prydain dad yr oedd ei fam o Ferthyr a merch o’r Mwmbwls. Pan aeth yn ôl i’r fferm flynyddoedd wedyn i wneud rhaglen am ei fywyd, daeth hithau ar sgrin o Efrog Newydd i siarad ag ef.[[tvm]]"),
    ("The parts kept coming. He was Danger Mouse, and Mr Toad, and the BFG, all done with nothing but his voice. He was Jack Frost, the detective.[[pen,smo]] In June 2005 he was made a knight, and a newspaper said, as it was bound to, ‘Arise Sir Del Boy!’[[gaz]]",
     "Daliai’r rhannau i ddod. Ef oedd Danger Mouse, a Mr Toad, a’r BFG, a’r cwbl â’i lais yn unig. Ef oedd Jack Frost, y ditectif.[[pen,smo]] Ym mis Mehefin 2005 fe’i gwnaed yn farchog, a chyfarchodd y papur newydd ef, fel yr oedd yn rhwym o wneud, yn Syr Del Boy.[[gaz]]"),
    ("## A Terraced House in Finchley", "## Tŷ Teras yn Finchley"),
    ("In his eighties he is still going round the theatres, telling the stories himself, and the list of towns for the tour has Swansea in it.[[eve]]",
     "Ac yntau yn ei wythdegau mae’n dal i fynd o gwmpas y theatrau, yn adrodd y straeon ei hun, ac mae Abertawe ar restr trefi’r daith.[[eve]]"),
    ("The women who went to London from Wales are in the records as a number, ten thousand or so.[[con]] They lit fires and cleaned houses in other people’s homes. When they found each other they talked Cymraeg together.[[fou]]",
     "Rhif yw’r menywod a aeth i Lundain o Gymru yn y cofnodion, rhyw ddeng mil.[[con]] Buont yn cynnau tanau ac yn glanhau tai pobl eraill. Pan gaent hyd i’w gilydd siaradent Gymraeg â’i gilydd.[[fou]]"),
    ("One boy with a Welsh mother grew up to make more people laugh in one night than anybody else in Britain ever has.[[pen]] He got a joke from his mother before he was old enough to know that it was one. The house was shaking, and a woman from Merthyr told him that it was only the furniture.[[sho]]",
     "Tyfodd un bachgen â mam o Gymraes i wneud i fwy o bobl chwerthin mewn un noson na neb arall ym Mhrydain erioed.[[pen]] Cafodd jôc gan ei fam cyn ei fod yn ddigon hen i wybod mai jôc oedd hi. Roedd y tŷ yn crynu, a dywedodd menyw o Ferthyr nad oedd yno ddim ond y dodrefn.[[sho]]"),
]
P_EN = _own([a for a, _ in _BOTH])
P_CY = _own([b for _, b in _BOTH])

STORY = dict(id="david-jason-welsh-mother", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-merthyr-tydfil.html", "Merthyr Tydfil", "Merthyr Tudful"), ("town-fishguard.html", "Fishguard", "Abergwaun")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The mother of the man who played Del Boy was Olwen Jones of Merthyr Tydfil. She belonged to the great company of Welsh women who made their lives in London, and her son made his first film at Fishguard, as Nogood Boyo in Under Milk Wood.",
  sumCy="Olwen Jones o Ferthyr Tudful oedd mam y dyn a chwaraeodd Del Boy. Roedd yn un o’r llu mawr o fenywod o Gymru a wnaeth eu bywyd yn Llundain, ac yn Abergwaun y gwnaeth ei mab ei ffilm gyntaf, yn Nogood Boyo yn Under Milk Wood.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"david-jason-welsh-mother": dict(cy_slug="david-jason-mam-o-gymru", picture="c:Hen Neuadd y Dref Merthyr.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Dylan Thomas News", "Susan Penhaligon talks about the filming of Under Milk Wood", "10 February 2013",
       "Fishguard, the cast and the gift of the film to Wales.", "Abergwaun, y cast a rhoi’r ffilm yn rhodd i Gymru.", _DTN),
      (_O, "Nation.Cymru", "Del Boy’s Welsh accent in Only Fools and Horses is a hit online", "Nation.Cymru",
       "Olwen Jones of Merthyr, and Ivor Hardy.", "Olwen Jones o Ferthyr, ac Ivor Hardy.", _NAT),
      (_O, "Welsh Histories", "David Jason & the Welsh Connection", "Welsh Histories",
       "What he has said about his mother.", "Yr hyn a ddywedodd am ei fam.", _WH),
      (_O, "A. J. Chandler", "Little Moscow (Maerdy)", "history of migration from the south Wales coalfield",
       "The girls of Merthyr and the servants of London.", "Merched Merthyr a morynion Llundain.", _CHA),
      (_O, "The Conversation", "Women in Wales didn’t fare as well as other female workers after World War I", "2017",
       "Ten thousand young women in service in London.", "Deng mil o fenywod ifanc yn gweini yn Llundain.", _CON),
      (_O, "London Welsh Centre", "History", "Gray’s Inn Road, London",
       "The meeting place of the London Welsh.", "Man cyfarfod Cymry Llundain.", _LWC),
      (_O, "Hansard", "Merthyr Tydfil", "House of Commons, 26 May 1938",
       "The number out of work.", "Nifer y di-waith.", _HAN),
      (_W, "David Jason", "David Jason: My Life", "Century, London, 2013",
       "His own account.", "Ei hanes ganddo ef ei hun.", _PEN),
    ])}
