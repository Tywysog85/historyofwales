"""Ken Rees of Wrexham and Ruabon, digger of tunnel Harry: a long read (story-ken-rees-great-escape.html, /en/long-reads/ken-rees-great-escape,
/cy/erthyglau/ken-rees-y-dihangiad-mawr). For 2 February 2027.

Born 2 February 1921 (Daily Post, 2 September 2014); died August 2014, aged 93.
Read for this page (no Wikipedia): Daily Post, his two-part interview with Jill Tunstall, 13 and 14 October 2004, its report of 17 March 2004 and its
obituary of 2 September 2014; PBS NOVA, Great Escape, transcript (his own words); the WRU, 2018 and 2021 (with Gwyn Martin's Up and Under, 1989);
History News Network; The Rugby Paper; Alan Wilson's notes on the wreck of BK309; Student News Daily, carrying the obituary of September 2014;
GOV.UK, 2014; RAF Benevolent Fund; Swansea Bay News, 2021.
The sources differ on: how long he had been married (three days, a few days, two weeks: the page says days); his place in the queue; the length of Harry
(330 to 350 feet; the page says more than 300, as GOV.UK); flanker or hooker (the page says in the pack). The WRU's 2018 piece says he was born at
Rhosneigr: he was born in Wrexham, brought up at Ruabon and retired to Rhosneigr.
Left out: a night in the cells after a street fight in 1942 (WRU, 2021). Not used: the flight under the Menai bridge for a bet, no open source read in full.
"""
from lrkit import SA2, SA4, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-kr-")
_D1 = "https://www.dailypost.co.uk/news/north-wales-news/the-real-great-escape-2921749"
_D2 = "https://www.dailypost.co.uk/news/north-wales-news/murderous-end-to-great-escape-2921858"
_D3 = "https://www.dailypost.co.uk/news/north-wales-news/hollywood-meets-reality-great-escape-2932086"
_D4 = "https://www.dailypost.co.uk/news/north-wales-news/wrexham-hero-real-great-escape-7709946"
_NO = "https://www.pbs.org/wgbh/nova/transcripts/3117_greatesc.html"
_W1 = "https://www.wru.wales/2021/02/celts-band-together-for-great-escape/"
_W2 = "https://www.wru.wales/2018/04/wru-salutes-raf-on-100th-birthday/"
_HN = "https://www.historynewsnetwork.org/article/122706"
_RP = "https://www.therugbypaper.co.uk/all/columnists/brendan-gallagher/22021/brendan-gallaghers-feature-how-the-raf-revived-spirit-of-bader-and-cooler-king/"
_FL = "https://www.flickr.com/photos/ajw1970/42397998030"
_SN = "https://www.studentnewsdaily.com/?p=28137"
_GV = "https://www.gov.uk/government/news/the-great-escape-70-years-on"
_BF = "https://rafbf.org/news-and-stories/raf-history/remembering-airmen-great-escape-0"
_SB = "https://swanseabaynews.com/welsh-pilot-who-dug-tunnel-in-the-great-escape-has-train-named-in-his-honour-by-gwr/"

FIGS = {
    "kr-ruabon": fig("Eglwys gron Rhiwabon - St Mary's (formerly St Mabon) Church, Ruabon, nr Wrexham - July 2026 04.jpg", "Llywelyn2000", SA4,
        "St Mary’s Church at Ruabon, the village where Ken Rees grew up", "Eglwys y Santes Fair yn Rhiwabon, y pentref lle y magwyd Ken Rees", 1280, 960),
    "kr-wreck": fig("Wreckage of Vickers Wellington B.III -BK309 JN-N- (42397998030).jpg", "Alan Wilson", SA2,
        "The wreck of Wellington BK309, Ken Rees’s aircraft, at the Flyhistorisk Museum, Sola, in Norway", "Gweddillion Wellington BK309, awyren Ken Rees, yn y Flyhistorisk Museum, Sola, yn Norwy", 960, 640),
    "kr-bangor": fig("St Dunawd's Church, Bangor-on-Dee - geograph.org.uk - 3812916.jpg", "Jeff Buck", SA2,
        "St Dunawd’s Church at Bangor-on-Dee, the village where Ken and Mary Rees kept the post office", "Eglwys Dunawd ym Mangor Is-coed, y pentref lle y cadwai Ken a Mary Rees y swyddfa bost", 1280, 853),
}

CITES = dict([
    _src("dpa", "Daily Post, 13 October 2004", "Daily Post, 13 Hydref 2004", "The real great escape", "Jill Tunstall, Daily Post: interview with Ken Rees, part one", "Jill Tunstall, Daily Post: cyfweliad â Ken Rees, rhan un",
         "Ruabon, enlisting, the lake, speaking Welsh to the Germans, and the building of the tunnels.", "Rhiwabon, ymrestru, y llyn, siarad Cymraeg â’r Almaenwyr, ac adeiladu’r twneli.", _D1),
    _src("dpb", "Daily Post, 14 October 2004", "Daily Post, 14 Hydref 2004", "Murderous end to Great Escape", "Jill Tunstall, Daily Post: interview with Ken Rees, part two", "Jill Tunstall, Daily Post: cyfweliad â Ken Rees, rhan dau",
         "The night of the escape, the revolver, the fifty, the march and Bangor-on-Dee.", "Noson y dianc, y llawddryll, yr hanner cant, yr orymdaith a Bangor Is-coed.", _D2),
    _src("dpc", "Daily Post, 17 March 2004", "Daily Post, 17 Mawrth 2004", "Hollywood meets reality at Great Escape reunion", "Daily Post", "Daily Post",
         "The reunion at the Imperial War Museum and the filming near Capel Curig.", "Yr aduniad yn yr Imperial War Museum a’r ffilmio ger Capel Curig.", _D3),
    _src("obit", "Daily Post, 2 September 2014", "Daily Post, 2 Medi 2014", "Wrexham hero of the real Great Escape Ken Rees dies", "Daily Post", "Daily Post",
         "Born in Wrexham on 2 February 1921; Ruabon Grammar School; what he said of the film.", "Ganed yn Wrecsam ar 2 Chwefror 1921; Ysgol Ramadeg Rhiwabon; yr hyn a ddywedodd am y ffilm.", _D4),
    _src("nova", "PBS, NOVA: Great Escape", "PBS, NOVA: Great Escape", "Great Escape, programme transcript", "NOVA, PBS (United States)", "NOVA, PBS (Unol Daleithiau)",
         "Ken Rees and other prisoners, in their own words, and the digging up of tunnel Dick.", "Ken Rees a charcharorion eraill, yn eu geiriau eu hunain, a chloddio twnnel Dick i’r golwg.", _NO),
    _src("wruc", "Welsh Rugby Union, 2021", "Undeb Rygbi Cymru, 2021", "Celts band together for great escape", "Welsh Rugby Union, February 2021", "Undeb Rygbi Cymru, Chwefror 2021",
         "Gwyn Martin’s own account, from his book Up and Under (1989): the last flight, and rugby in the camp.", "Hanes Gwyn Martin ei hun, o’i lyfr Up and Under (1989): yr hediad olaf, a rygbi yn y gwersyll.", _W1),
    _src("wrur", "Welsh Rugby Union, 2018", "Undeb Rygbi Cymru, 2018", "WRU salutes RAF on 100th birthday", "Welsh Rugby Union, April 2018", "Undeb Rygbi Cymru, Ebrill 2018",
         "His 56 missions, his rugby, Marham and Gan.", "Ei 56 o gyrchoedd, ei rygbi, Marham a Gan.", _W2),
    _src("hnn", "History News Network", "History News Network", "I owe my life to the Nazis who foiled the Great Escape", "History News Network, from the Daily Mail", "History News Network, o’r Daily Mail",
         "What he thought of the escape in old age.", "Ei farn am y dianc yn ei henaint.", _HN),
    _src("rugby", "The Rugby Paper, 14 May 2015", "The Rugby Paper, 14 Mai 2015", "How the RAF revived spirit of Bader and Cooler King", "Brendan Gallagher, The Rugby Paper", "Brendan Gallagher, The Rugby Paper",
         "Cheshire’s championship of 1950, London Welsh, and the Valiant squadron.", "Pencampwriaeth Swydd Gaer yn 1950, Cymry Llundain, a’r sgwadron Valiant.", _RP),
    _src("wreck", "Alan Wilson, notes on BK309", "Alan Wilson, nodiadau ar BK309", "Wreckage of Vickers Wellington B.III BK309", "Alan Wilson, photographer’s notes", "Alan Wilson, nodiadau’r ffotograffydd",
         "150 Squadron at Snaith, 23 October 1942; the return of 1964; the museum at Sola.", "Sgwadron 150 yn Snaith, 23 Hydref 1942; dychwelyd yn 1964; yr amgueddfa yn Sola.", _FL),
    _src("snd", "Student News Daily, 2014", "Student News Daily, 2014", "Last surviving member of the Great Escape digging team dies", "Student News Daily, carrying a newspaper obituary, September 2014", "Student News Daily, yn cario teyrnged bapur newydd, Medi 2014",
         "Hut 104 on the night, the crawl back, the march and 2 May 1945.", "Caban 104 ar y noson, y cropian yn ôl, yr orymdaith a 2 Mai 1945.", _SN),
    _src("gov", "GOV.UK, 24 March 2014", "GOV.UK, 24 Mawrth 2014", "The Great Escape: 70 years on", "Ministry of Defence", "Y Weinyddiaeth Amddiffyn",
         "Roger Bushell, the three tunnels, the 76, the 73 and the 50.", "Roger Bushell, y tri thwnnel, y 76, y 73 a’r 50.", _GV),
    _src("rafbf", "RAF Benevolent Fund", "Cronfa Les yr RAF", "Remembering the airmen of the Great Escape", "RAF Benevolent Fund", "Cronfa Les yr RAF",
         "What the prisoners used, and the three who reached home.", "Yr hyn a ddefnyddiodd y carcharorion, a’r tri a gyrhaeddodd adref.", _BF),
    _src("train", "Swansea Bay News, 8 May 2021", "Swansea Bay News, 8 Mai 2021", "Welsh pilot who dug tunnel in the Great Escape has train named in his honour", "Swansea Bay News", "Swansea Bay News",
         "The train at Swansea, his brother-in-law, and Steve McQueen.", "Y trên yn Abertawe, ei frawd yng nghyfraith, a Steve McQueen.", _SB),
])

TITLE = "Ken Rees of Wrexham: Last Man Back in the Great Escape Tunnel"
TITLE_CY = "Ken Rees o Wrecsam: Yr Olaf yn Nhwnnel y Dihangiad Mawr"

_T = [
    ("At five in the morning on 25 March 1944 a short, broad man from Ruabon was lying at the bottom of a shaft by the edge of a German wood, waiting to go up. He was next. There was a ladder in front of him, and at the top of it, thirty feet up, there was the open air.[[nova,snd]]",
     "Am bump o’r gloch y bore, ar 25 Mawrth 1944, roedd dyn byr, llydan o Riwabon yn gorwedd wrth waelod siafft ar gwr coedwig yn yr Almaen, yn aros i fynd i fyny. Ef oedd y nesaf. Roedd ysgol o’i flaen, ac ar ei phen, ddeg troedfedd ar hugain uwchlaw, roedd yr awyr agored.[[nova,snd]]"),
    ("‘I heard the shot and realized straightaway what had happened,’ said Ken Rees. He could not turn round, because there was no room to. He went back the way that he had come, a hundred yards and more under the wire and under the guards, on his hands and knees and feet first.[[nova,dpb]]",
     "Yna clywodd ergyd. Deallodd Ken Rees ar unwaith, meddai, beth a ddigwyddasai. Ni allai droi, gan nad oedd lle i wneud hynny. Aeth yn ôl y ffordd y daethai, ganllath a mwy o dan y weiren ac o dan y gwarchodwyr, ar ei bedwar ac wysg ei draed.[[nova,dpb]]"),
    ("|| Who | Wing Commander Henry Kenneth Rees, bomber pilot, tunneller and rugby player", "|| Pwy | Yr Asgell-gomander Henry Kenneth Rees, peilot awyrennau bomio, twnelwr a chwaraewr rygbi"),
    ("|| Born | 2 February 1921, in Wrexham", "|| Ganed | 2 Chwefror 1921, yn Wrecsam"),
    ("|| Brought up at | Ruabon", "|| Magwyd yn | Rhiwabon"),
    ("|| Shot down | 23 October 1942, over Norway, after 56 missions", "|| Saethwyd i lawr | 23 Hydref 1942, dros Norwy, wedi 56 o gyrchoedd"),
    ("|| Prisoner at | Stalag Luft III, Sagan; a digger of the tunnel called Harry", "|| Carcharor yn | Stalag Luft III, Sagan; un o gloddwyr y twnnel o’r enw Harry"),
    ("|| Rugby | Captain of London Welsh, 1953", "|| Rygbi | Capten Cymry Llundain, 1953"),
    ("|| Died | August 2014, aged 93", "|| Bu farw | Awst 2014, yn 93 oed"),
    ("## A Draper from Ruabon", "## Dilledydd o Riwabon"),
    ("He was born in Wrexham on 2 February 1921, and went to Ruabon Grammar School.[[obit]] The family were drapers. He was put into the shop, and after that on a farm, but his brother was a pilot, and that was what he wanted.[[dpa,obit]]",
     "Yn Wrecsam y ganed ef, ar 2 Chwefror 1921, ac i Ysgol Ramadeg Rhiwabon yr aeth.[[obit]] Dilledyddion oedd y teulu. Rhoddwyd ef yn y siop, ac wedyn ar fferm, ond peilot oedd ei frawd, a dyna oedd ar Ken ei eisiau.[[dpa,obit]]"),
    ("!! kr-ruabon", "!! kr-ruabon"),
    ("-> town-ruabon.html | Ruabon, the village of Wynnstay and the old church", "-> town-ruabon.html | Rhiwabon, pentref Wynnstay a’r hen eglwys"),
    ("War was declared on 3 September 1939, and he went off at once to join up. At Liverpool they had too many. At Chester they tore up his form, because farmers were not allowed to fight. So the next day he tried Shrewsbury. There he was a draper again, and a year older than he really was, and they took him. ‘To be honest I was very worried the war would finish before I got into it,’ he said.[[dpa]]",
     "Cyhoeddwyd rhyfel ar 3 Medi 1939, ac aeth ar unwaith i ymuno. Yn Lerpwl roedd ganddynt ormod. Yng Nghaer rhwygwyd ei ffurflen, am na châi ffermwyr ymladd. Felly drannoeth rhoddodd gynnig ar Amwythig. Dilledydd oedd ef eto yno, a blwyddyn yn hŷn nag yr oedd mewn gwirionedd, a chymerasant ef. Ei ofn mawr, meddai, oedd y byddai’r rhyfel ar ben cyn iddo gael bod ynddo.[[dpa]]"),
    ("They gave him a Wellington, with two engines and a crew who were boys like himself. The old man among them was twenty-three. Before they flew there were bacon and eggs, which was the best thing about it. Over Cologne he saw the searchlights and the guns for the first time, and he wondered how he was going to get through. He never stopped being frightened, he said, but you got used to it.[[dpa]]",
     "Cafodd Wellington, a dau beiriant ganddi a chriw o fechgyn fel ef ei hun. Tair ar hugain oedd yr hen ddyn yn eu plith. Cyn hedfan caent gig moch ac wyau, a dyna’r peth gorau am y cyfan. Uwchben Cwlen gwelodd y chwiloleuadau a’r gynnau am y tro cyntaf, a meddwl sut yn y byd y dôi drwyddi. Ni pheidiodd erioed ag ofni, meddai, ond deuai dyn i arfer.[[dpa]]"),
    ("He flew over Germany and in the Middle East, and came home from there with jaundice.[[wruc]] By the autumn of 1942 he had done fifty-six missions.[[wrur]]",
     "Hedfanodd dros yr Almaen ac yn y Dwyrain Canol, a daeth adref oddi yno â’r clefyd melyn.[[wruc]] Erbyn hydref 1942 roedd wedi hedfan ar hanner cant a chwech o gyrchoedd.[[wrur]]"),
    ("## Gwyn", "## Gwyn"),
    ("At Chipping Warden he met another Welshman. Gwyn Martin, of Penygraig in the Rhondda, was a navigator with thirty missions behind him and the Distinguished Flying Medal. Both of them played rugby, and they became the best of friends. They fell off a motorbike together and both ended up in hospital. When they got leave, Ken took him home to Wrexham.[[wruc]]",
     "Yn Chipping Warden cwrddodd â Chymro arall. Llywiwr oedd Gwyn Martin, o Ben-y-graig yn y Rhondda, a deg cyrch ar hugain y tu cefn iddo a’r Distinguished Flying Medal ganddo. Roedd y ddau’n chwarae rygbi, a daethant yn gyfeillion pennaf. Syrthiasant oddi ar feic modur gyda’i gilydd, a glanio ill dau yn yr ysbyty. Pan gawsant wyliau, aeth Ken ag ef adref i Wrecsam.[[wruc]]"),
    ("They joined 150 Squadron at Snaith in Yorkshire.[[wreck,wruc]] That October Ken married Mary. He had only days with her. They called him back from his honeymoon to fly to Norway, and it was two and a half years before he saw her again.[[dpa,snd]]",
     "Ymunodd y ddau â Sgwadron 150 yn Snaith yn Swydd Efrog.[[wreck,wruc]] Ym mis Hydref priododd Ken â Mary. Ychydig ddyddiau’n unig a gafodd gyda hi. Galwyd ef yn ôl o’i fis mêl i hedfan i Norwy, a bu’n ddwy flynedd a hanner cyn iddo’i gweld eto.[[dpa,snd]]"),
    ("The night before, Gwyn had flown over Germany on his twenty-first birthday, and they had celebrated until late.[[wruc]] Now they were to drop two big mines in the narrows at Karmsund, where the battleship Tirpitz might come. The crews had a name for that work. They called it gardening. There was a dance in the mess that night, and they meant to be back for it.[[wruc]]",
     "Y noson cynt hedfanasai Gwyn dros yr Almaen ar ei ben-blwydd yn un ar hugain, a buont yn dathlu tan yn hwyr.[[wruc]] Yn awr roeddent i ollwng dau ffrwydryn mawr yng nghulfor Karmsund, lle y gallai’r llong ryfel Tirpitz ddod. Roedd gan y criwiau enw ar y gwaith hwnnw. Garddio y’i galwent. Roedd dawns yn y mess y noson honno, ac roeddent am fod yn ôl mewn pryd.[[wruc]]"),
    ("## The Lake", "## Y Llyn"),
    ("There was a full moon. They came in over the coast of Norway at 600 feet, slowly, and the searchlights found them.[[dpa]] The first shell went into the starboard engine, and the next hit them in the middle. Don Taylor, the rear gunner, was killed. Their own ammunition caught fire and began to go off inside the aircraft. ‘We were on fire from nose to tail,’ Gwyn Martin wrote. Ken was running out of ‘time, luck and airspace, everything except courage’.[[wruc,wreck]]",
     "Roedd lleuad lawn. Daethant i mewn dros arfordir Norwy ar 600 troedfedd, yn araf, a chafodd y chwiloleuadau hyd iddynt.[[dpa]] Aeth y ffrwydryn cyntaf i mewn i’r peiriant de, a thrawodd y nesaf hwy yn y canol. Lladdwyd Don Taylor, y gynnwr ôl. Aeth eu bwledi eu hunain ar dân a dechrau ffrwydro y tu mewn i’r awyren. Roeddent yn wenfflam o’r trwyn i’r gynffon, ysgrifennodd Gwyn Martin. Roedd amser, lwc ac awyr yn mynd yn brin i Ken, popeth ond dewrder.[[wruc,wreck]]"),
    ("By the light of his own burning aircraft he could see houses down there, and rocks. ‘Our only hope was to land on water,’ he said. He had no instruments left. Then he saw a lake, pointed the Wellington at it, and put her down.[[dpa]] It was called Langavatnet.[[wruc]]",
     "Yng ngolau ei awyren ei hun yn llosgi gallai weld tai islaw, a chreigiau. Glanio ar ddŵr oedd yr unig obaith, meddai. Nid oedd ganddo offer ar ôl. Yna gwelodd lyn, anelodd y Wellington ato, a’i rhoi hi i lawr.[[dpa]] Langavatnet oedd ei enw.[[wruc]]"),
    ("Two of the crew were dead and others were hurt. Ken and Gwyn got a man ashore in the rubber boat and carried him to a farmhouse. Ken had no boots on, and Gwyn had one.[[dpa,wruc]] The farmer’s people took them in, and a doctor came. The Germans came with the doctor.[[wruc]]",
     "Roedd dau o’r criw wedi marw ac eraill wedi’u hanafu. Cafodd Ken a Gwyn un dyn i’r lan yn y cwch rwber a’i gario i ffermdy. Nid oedd esgidiau am draed Ken, ac un oedd gan Gwyn.[[dpa,wruc]] Cymerodd pobl y fferm hwy i mewn, a daeth meddyg. Daeth yr Almaenwyr gyda’r meddyg.[[wruc]]"),
    ("!! kr-wreck", "!! kr-wreck"),
    ("For you the war is over, they were told. Then an officer began to question them, and the two of them had an idea. They answered him in Welsh. Gwyn was fluent. Ken’s was a schoolboy sort, ‘Llandudno, Betws-y-Coed style’, as he put it himself, but it was quite good enough to baffle a German. At the headquarters of the Gestapo they thought it wiser not to try it twice.[[dpa]]",
     "Mae’r rhyfel ar ben i chi, meddwyd wrthynt. Yna dechreuodd swyddog eu holi, a chafodd y ddau syniad. Atebasant ef yn Gymraeg. Roedd Gwyn yn rhugl. Cymraeg clapiog oedd gan Ken, rhyw Gymraeg Llandudno a Betws-y-coed yn ei eiriau ef ei hun, ond roedd yn hen ddigon da i ddrysu Almaenwr. Ym mhencadlys y Gestapo barnasant mai doethach oedd peidio â rhoi ail gynnig arni.[[dpa]]"),
    ("## Because He Was a Welshman", "## Am ei Fod yn Gymro"),
    ("They took him to Stalag Luft III, a camp for airmen in the forest at Sagan, which is now Żagań in Poland.[[dpa,gov]] He had shrapnel in his neck and leg, and went straight into the camp hospital. When he came out they put him in a room full of men who thought of nothing but getting out.[[dpa]]",
     "Aethpwyd ag ef i Stalag Luft III, gwersyll i awyrenwyr yn y goedwig yn Sagan, sef Żagań yng Ngwlad Pwyl heddiw.[[dpa,gov]] Roedd darnau o fetel yn ei wddf a’i goes, ac i ysbyty’r gwersyll yr aeth ar ei union. Pan ddaeth allan rhoddwyd ef mewn ystafell yn llawn o ddynion na feddylient am ddim ond dianc.[[dpa]]"),
    ("They were going to dig. And here was a man from Wales, short and very strong, so of course he must have been a miner. He was a draper. Johnny Bull, who led one of the digging teams and became his greatest friend there, took him on.[[nova,dpa,rugby]]",
     "Roeddent am gloddio. A dyma ddyn o Gymru, un byr a chryf iawn, felly rhaid mai glöwr ydoedd. Dilledydd oedd ef. Johnny Bull, arweinydd un o’r timau cloddio a’r cyfaill pennaf a gafodd Ken yno, a’i cymerodd i’w dîm.[[nova,dpa,rugby]]"),
    ("He had his own quarrel with the men who guarded him. His brother-in-law, Squadron Leader Harold Starr, had been shot as he hung under his parachute in the Battle of Britain.[[train,wrur]] Ken annoyed the Germans whenever he could, and spent long spells by himself in the punishment cells for it. The prisoners called them the cooler.[[wrur]]",
     "Roedd ganddo’i gweryl ei hun â’r dynion a’i gwarchodai. Saethwyd ei frawd yng nghyfraith, yr Arweinydd Sgwadron Harold Starr, ac yntau’n hongian o dan ei barasiwt ym Mrwydr Prydain.[[train,wrur]] Byddai Ken yn cythruddo’r Almaenwyr bob cyfle a gâi, a threuliodd gyfnodau hir ar ei ben ei hun yn y celloedd cosb o’r herwydd. Y cooler oedd enw’r carcharorion arnynt.[[wrur]]"),
    ("## Wales against England, behind the Wire", "## Cymru yn erbyn Lloegr, y Tu Ôl i’r Weiren"),
    ("Gwyn was there as well, and so there was rugby. The field was the black sand of the forest. In summer it went to dust, and they had to water it before a match. Even so, once a scrum was formed nobody could see the ball, and the outside half had to pick it out of a cloud. One side played in shirts and the other in their underclothes.[[wruc]]",
     "Roedd Gwyn yno hefyd, ac felly roedd rygbi. Tywod du’r goedwig oedd y cae. Yn yr haf âi’n llwch, ac roedd yn rhaid ei ddyfrio cyn gêm. Er hynny, unwaith y ffurfid sgrym ni allai neb weld y bêl, ac o ganol cwmwl y câi’r maswr hi. Chwaraeai un ochr mewn crysau a’r llall yn eu dillad isaf.[[wruc]]"),
    ("They held internationals, against England, Scotland, Ireland, New Zealand and South Africa. Ken looked after the Welsh forwards and Gwyn the backs. They had six or seven good men, and were always five or six short. So Wales joined with Ireland, and that was a strong side. Only the South Africans beat it, and only by a try. The Irish hooker was called Mike Casey.[[wruc]]",
     "Cynhaliwyd gemau rhyngwladol, yn erbyn Lloegr, yr Alban, Iwerddon, Seland Newydd a De Affrica. Gofalai Ken am flaenwyr Cymru a Gwyn am yr olwyr. Roedd ganddynt chwech neu saith o ddynion da, ac roeddent bum neu chwe dyn yn brin bob amser. Felly ymunodd Cymru ag Iwerddon, ac roedd hwnnw’n dîm cryf. Dim ond y De Affricanwyr a’i curodd, a hynny o un cais yn unig. Mike Casey oedd enw’r bachwr o Wyddel.[[wruc]]"),
    ("## Harry", "## Harry"),
    ("Squadron Leader Roger Bushell was in charge of the escape. He had ordered three tunnels, so that if the Germans found one there would still be two. They were called Tom, Dick and Harry.[[gov,dpa]] Tom was found in September 1943. Dick was given up, and used as a cupboard. That left Harry.[[gov]]",
     "Yr Arweinydd Sgwadron Roger Bushell oedd yng ngofal y dianc. Gorchmynnodd dri thwnnel, fel y byddai dau ar ôl pe câi’r Almaenwyr hyd i un. Tom, Dick a Harry oedd eu henwau.[[gov,dpa]] Cafwyd hyd i Tom ym mis Medi 1943. Rhoddwyd y gorau i Dick, a’i ddefnyddio’n gwpwrdd. Harry oedd ar ôl.[[gov]]"),
    ("Harry began under a stove. The stove was on a frame, and could be lifted aside with the fire still burning in it. Below that a shaft went straight down through the sand for about thirty feet, so that the microphones round the wire should not hear them. Then the tunnel set off for the woods.[[dpa,nova,gov]]",
     "O dan stof y cychwynnai Harry. Roedd y stof ar ffrâm, a gellid ei symud o’r neilltu a’r tân yn dal i losgi ynddi. Oddi tani âi siafft yn syth i lawr drwy’r tywod am ryw ddeg troedfedd ar hugain, rhag i’r meicroffonau o amgylch y weiren eu clywed. Yna cychwynnai’r twnnel am y coed.[[dpa,nova,gov]]"),
    ("It was two feet square, because the boards from their beds were two feet long, and it was the bed boards that held up the roof.[[nova,dpa]] Two men worked at the face. ‘You’d go up the tunnel to him, backwards,’ Ken said, ‘so that you were feet to feet.’ They dug naked or in wet long underwear, by the light of lamps that burned mutton fat.[[nova,dpb]] Friends pumped air to them down a pipe made of milk tins. A little railway took the sand away.[[nova]]",
     "Dwy droedfedd o uchder a dwy droedfedd o led ydoedd, gan mai dwy droedfedd oedd hyd ystyllod eu gwelyau, a’r ystyllod hynny a ddaliai’r to.[[nova,dpa]] Gweithiai dau ddyn wrth y ffas. Âi’r ail i fyny’r twnnel wysg ei gefn, meddai Ken, nes bod y ddau draed wrth draed. Cloddient yn noeth neu mewn dillad isaf hir, gwlyb, yng ngolau lampau a losgai fraster dafad.[[nova,dpb]] Pwmpiai cyfeillion awyr iddynt drwy bibell o duniau llaeth. Âi rheilffordd fach â’r tywod oddi yno.[[nova]]"),
    ("Sand falls. Once it came down on Ken’s head, and the man behind him pulled him out. ‘If there’d ever been any nasty fall,’ he said, ‘you realized that you’d just about had it.’[[nova]]",
     "Mae tywod yn cwympo. Unwaith daeth i lawr am ben Ken, a thynnodd y dyn y tu ôl iddo ef allan. Pe bai cwymp drwg wedi bod, meddai, gwyddai pawb y byddai ar ben arno.[[nova]]"),
    ("There were 250 tons of it to hide, and it was bright, on a camp that was grey. Men went about with it in bags down their trousers, and let it out as they walked. If a man took too much he waddled, and so they were called penguins. By the end 4,000 bed boards had gone, and some men were sleeping in hammocks.[[dpa,nova]]",
     "Roedd 250 tunnell ohono i’w guddio, ac roedd yn llachar, ar wersyll llwyd. Âi dynion o gwmpas ag ef mewn bagiau i lawr eu trowsusau, a’i ollwng wrth gerdded. Honcian a wnâi’r sawl a gymerai ormod, ac felly pengwiniaid y’u galwyd. Erbyn y diwedd roedd 4,000 o ystyllod gwely wedi mynd, a rhai dynion yn cysgu mewn hamogau.[[dpa,nova]]"),
    ("Above ground, others were making maps, passes and suits of clothes. Ken and his friend Joe Noble were to go as Norwegian workmen. Joe had ginger hair and Ken was dark. They boiled the black covers off some books to dye their uniforms, and when they tried them on the whole room fell about laughing.[[dpa,dpb]]",
     "Uwchben y ddaear roedd eraill yn gwneud mapiau, trwyddedau a siwtiau. Fel gweithwyr o Norwy yr oedd Ken a’i gyfaill Joe Noble i fynd. Gwallt coch oedd gan Joe, a gwallt tywyll oedd gan Ken. Berwasant gloriau duon llyfrau i liwio’u lifrai, a phan wisgasant hwy chwarddodd yr ystafell i gyd nes ei bod yn ei dyblau.[[dpa,dpb]]"),
    ("## The Twenty-Fourth of March", "## Y Pedwerydd ar Hugain o Fawrth"),
    ("Two hundred men were to go. They came to Hut 104 as it got dark. Waiting there, Ken said, was worse than waiting for a bombing raid. Then the door opened and a German officer walked in, and it was one of their own men in fancy dress.[[snd]]",
     "Roedd dau gant o ddynion i fynd. Daethant i Gaban 104 wrth iddi dywyllu. Roedd aros yno, meddai Ken, yn waeth nag aros am gyrch bomio. Yna agorodd y drws a cherddodd swyddog o Almaenwr i mewn, ac un o’u dynion eu hunain ydoedd mewn gwisg ffug.[[snd]]"),
    ("Johnny Bull cut the last of the earth away at the top of the shaft at half past ten, and put his head out. The tunnel was short. It had passed the wire but it had not reached the trees, and the guard walked by every few minutes. So they ran a rope from the hole to the edge of the wood. Two tugs meant come.[[nova]]",
     "Torrodd Johnny Bull y pridd olaf o ben y siafft am hanner awr wedi deg, a rhoi ei ben allan. Roedd y twnnel yn fyr. Aethai heibio i’r weiren ond nid oedd wedi cyrraedd y coed, a cherddai’r gwarchodwr heibio bob ychydig funudau. Felly rhedwyd rhaff o’r twll i ymyl y goedwig. Dau blwc a olygai dewch.[[nova]]"),
    ("Ken went down as number 56, to pull others through on the trolley before his own turn came. At midnight the RAF raided Berlin, and all the lights went out. There were falls of sand. Some of the men had never been in a tunnel before, and could not bear it.[[dpb,nova]] By five o’clock it was nearly day, and it was plain that two hundred would never get out. They were going to close the tunnel after Ken and Joe. Then came the shot.[[dpb]]",
     "Aeth Ken i lawr yn rhif 56, i dynnu eraill drwodd ar y troli cyn i’w dro ei hun ddod. Am hanner nos cyrchodd yr RAF Berlin, a diffoddodd y goleuadau i gyd. Cwympodd tywod. Roedd yno ddynion na fuont mewn twnnel erioed o’r blaen ac na allent ei oddef.[[dpb,nova]] Erbyn pump o’r gloch roedd bron yn ddydd, ac roedd yn amlwg na châi dau gant byth fynd allan. Roeddent am gau’r twnnel ar ôl Ken a Joe. Yna daeth yr ergyd.[[dpb]]"),
    ("All the way back he kicked at the boards, to bring the roof down behind him, for he was afraid that a German would get in at the far end and shoot along the tunnel. And of course it held. ‘It was sod’s law that nothing would move when I wanted it to.’[[dpb]] He was the last man out of Harry.[[nova,snd]]",
     "Yr holl ffordd yn ôl ciciai’r ystyllod, i ddod â’r to i lawr ar ei ôl, am ei fod yn ofni y dôi Almaenwr i mewn yn y pen pellaf a saethu ar hyd y twnnel. A dal a wnaeth, wrth gwrs. Fel yna y mae hi bob tro, meddai: ni syflai dim pan oedd arno ef eisiau iddo syflyd.[[dpb]] Ef oedd yr olaf allan o Harry.[[nova,snd]]"),
    ("In the hut they were burning maps and eating their rations as fast as they could. A guard burst in with a dog, screaming. People gave the dog chocolate and biscuits, and it had a whale of a time.[[dpb]] Then they were driven outside to be searched. Ken was so bitterly disappointed that he pushed the guard away, and found himself looking down the barrel of a revolver. At that moment the commandant came out of his hut and shouted something. That was all that saved him.[[dpb]]",
     "Yn y caban roeddent yn llosgi mapiau ac yn bwyta’u bwyd cyn gynted ag y gallent. Rhuthrodd gwarchodwr i mewn gyda chi, dan weiddi. Rhoddodd pobl siocled a bisgedi i’r ci, a chafodd hwnnw amser wrth ei fodd.[[dpb]] Yna gyrrwyd hwy allan i’w chwilio. Roedd siom Ken mor chwerw nes iddo wthio’r gwarchodwr i ffwrdd, a’i gael ei hun yn edrych i lawr baril llawddryll. Yr eiliad honno daeth y comandant allan o’i gaban a gweiddi rhywbeth. Dyna’r cyfan a’i hachubodd.[[dpb]]"),
    ("## The Fifty", "## Yr Hanner Cant"),
    ("Seventy-six had got away. Three of them reached home, two Norwegians and a Dutchman. The other seventy-three were caught, and the Gestapo shot fifty.[[gov,rafbf]]",
     "Roedd saith deg a chwech wedi dianc. Cyrhaeddodd tri ohonynt adref, dau o Norwy ac un o’r Iseldiroedd. Daliwyd y saith deg a thri arall, a saethodd y Gestapo hanner cant.[[gov,rafbf]]"),
    ("Ken was in the cooler when somebody shouted the news in from outside.[[dpb]] Roger Bushell was dead. So was Mike Casey, the hooker.[[wruc,snd]] So was Johnny Bull, who had a baby at home that he had never seen. ‘When I was back in my bunk,’ Ken said, ‘I would look across to his bunk.’ He could not get over it.[[nova]]",
     "Yn y cooler yr oedd Ken pan waeddodd rhywun y newydd i mewn o’r tu allan.[[dpb]] Roedd Roger Bushell wedi marw. Felly hefyd Mike Casey, y bachwr.[[wruc,snd]] Felly hefyd Johnny Bull, a chanddo faban gartref na welsai erioed mohono. O’i wely ei hun byddai Ken yn edrych draw ar ei wely ef, meddai, ac ni allai ddod drosto.[[nova]]"),
    ("The tunnel had cost him his freedom, and it had saved his life, and he knew it. With his record, he said, he would have been one of the fifty, for certain. When he was nearly ninety he looked back at the boys who thought that they would jump on a train and get home. ‘There wasn’t the slightest hope of us getting anywhere,’ he said. ‘It was just the thought of freedom, even if it was only for a couple of nights.’[[hnn]]",
     "Costiodd y twnnel ei ryddid iddo, ac achubodd ei fywyd, a gwyddai yntau hynny. Gyda’i record ef, meddai, buasai’n un o’r hanner cant, yn sicr. Ac yntau bron yn ddeg a phedwar ugain, edrychodd yn ôl ar y bechgyn a gredai y gallent neidio ar drên a mynd adref. Nid oedd y gobaith lleiaf, meddai, y caent fynd i unman. Dim ond y syniad o ryddid oedd yno, hyd yn oed am ddwy noson.[[hnn]]"),
    ("He was digging another tunnel by the winter. In January 1945 the Russians were coming, and the prisoners had an hour to pack. They were marched west across Germany through deep snow. Men dropped out sick and frostbitten, and British aircraft fired on them by mistake. He called it the worst time of the whole war. On 2 May the British army came up, and he went home to Mary.[[snd,dpb]]",
     "Roedd yn cloddio twnnel arall erbyn y gaeaf. Ym mis Ionawr 1945 roedd y Rwsiaid yn dod, a chafodd y carcharorion awr i bacio. Gorfodwyd hwy i gerdded tua’r gorllewin ar draws yr Almaen drwy eira trwm. Syrthiai dynion o’r rhengoedd yn glaf ac wedi’u brathu gan rew, a thaniodd awyrennau Prydain arnynt ar gam. Hwnnw oedd cyfnod gwaethaf y rhyfel i gyd, meddai. Ar 2 Mai daeth byddin Prydain, ac aeth adref at Mary.[[snd,dpb]]"),
    ("## Captain of London Welsh", "## Capten Cymry Llundain"),
    ("He tried farming again, and could not settle to it. Within months he was back in the RAF.[[dpb]] And he had not finished with rugby. He played in the pack for Birkenhead Park, for the RAF and for the Combined Services, and in 1950 he was in the Cheshire side that won the County Championship.[[wrur,rugby]] He had a trial for Wales, but he injured his thumb, and the cap never came.[[wrur]]",
     "Rhoddodd gynnig arall ar ffermio, ac ni allai setlo. O fewn misoedd roedd yn ôl yn yr RAF.[[dpb]] Ac nid oedd wedi gorffen â rygbi. Chwaraeodd ymhlith y blaenwyr i Birkenhead Park, i’r RAF ac i’r Lluoedd Cyfunol, ac yn 1950 roedd yn nhîm Swydd Gaer a enillodd Bencampwriaeth y Siroedd.[[wrur,rugby]] Cafodd gêm brawf dros Gymru, ond anafodd ei fawd, ac ni ddaeth y cap.[[wrur]]"),
    ("In 1953 London Welsh made him their captain.[[wruc]] He was the first man from the north of Wales ever to lead the club. He went at the other side, it was said, as he had gone at the Germans.[[wrur]]",
     "Yn 1953 gwnaeth Cymry Llundain ef yn gapten.[[wruc]] Ef oedd y gogleddwr cyntaf erioed i arwain y clwb. Âi at y tîm arall, meddid, fel yr aethai at yr Almaenwyr.[[wrur]]"),
    ("He rose to be a wing commander. He had a squadron of Valiants, the big jet bombers, and in 1967 he was put in command of Gan, a speck of an island in the Indian Ocean where the RAF had a landing ground.[[rugby,wrur]] The next year he retired. The commander of bombers went home to the Dee, and he and Mary took the little post office at Bangor-on-Dee.[[wrur,dpb]]",
     "Cododd i fod yn asgell-gomander. Bu ganddo sgwadron o awyrennau Valiant, y jetiau bomio mawr, ac yn 1967 rhoddwyd ef yn bennaeth ar Gan, dotyn o ynys yng Nghefnfor India lle’r oedd gan yr RAF faes glanio.[[rugby,wrur]] Y flwyddyn wedyn ymddeolodd. Aeth pennaeth yr awyrennau bomio adref i lannau Dyfrdwy, a chymerodd ef a Mary y swyddfa bost fach ym Mangor Is-coed.[[wrur,dpb]]"),
    ("!! kr-bangor", "!! kr-bangor"),
    ("## A Welshman Who Could Not Ride a Motorbike", "## Cymro na Fedrai Reidio Beic Modur"),
    ("In 1963 the film came out. Steve McQueen is Hilts, who is always in the cooler, throwing a baseball at the wall, and who makes a dash for it at last on a motorcycle. A good many people who knew Ken Rees thought that they knew where Hilts came from.[[dpc,wrur]]",
     "Yn 1963 daeth y ffilm. Steve McQueen yw Hilts, sydd yn y cooler o hyd, yn taflu pêl fas at y wal, ac sy’n rhoi cynnig arni o’r diwedd ar feic modur. Tybiai llawer a adwaenai Ken Rees eu bod yn gwybod o ble y daethai Hilts.[[dpc,wrur]]"),
    ("He would have none of it. ‘It’s always said that he was based on me,’ he said, ‘apart from him being a 6ft tall American and me a Welshman of about 4ft 3in who can’t ride a motorbike.’[[wrur]] The only thing they had in common, he said another time, was that they both annoyed the Germans and ended up in the cooler.[[obit]]",
     "Ni fynnai ddim o’r peth. Dywedid o hyd mai ar ei sail ef y lluniwyd Hilts, meddai, ond bod hwnnw’n Americanwr chwe throedfedd ac yntau’n Gymro tua phedair troedfedd a thair modfedd na fedrai reidio beic modur.[[wrur]] Yr unig beth a oedd yn gyffredin rhyngddynt, meddai dro arall, oedd bod y ddau wedi cythruddo’r Almaenwyr a glanio yn y cooler.[[obit]]"),
    ("The camp in the film was right. But the real tunnel was far smaller, the Americans had been moved to another camp before the escape, and nobody had a motorbike.[[dpa]] The cooler was not much fun either. What he remembered of the camp was being hungry and ‘bored to tears’.[[obit]]",
     "Roedd y gwersyll yn y ffilm yn iawn. Ond roedd y twnnel go iawn yn llai o lawer, symudasid yr Americanwyr i wersyll arall cyn y dianc, ac nid oedd gan neb feic modur.[[dpa]] Nid oedd fawr o hwyl yn y cooler chwaith. Yr hyn a gofiai ef am y gwersyll oedd bod ar lwgu ac wedi diflasu’n lân.[[obit]]"),
    ("In 2003 the escape was staged again near Capel Curig for a documentary, with officers from RAF Valley taking part, and Ken helped them.[[dpc]]",
     "Yn 2003 ail-grewyd y dianc ger Capel Curig ar gyfer rhaglen ddogfen, a swyddogion o RAF y Fali yn cymryd rhan, ac roedd Ken yno i’w helpu.[[dpc]]"),
    ("## The House by the Sea", "## Y Tŷ ar Lan y Môr"),
    ("He had gone back to the lake in 1964, with others of the crew who were still alive. Don Taylor was found at last, and buried with full military honours. The tail of the aircraft is in the museum at Sola.[[wreck]]",
     "Aethai’n ôl at y llyn yn 1964, gydag aelodau eraill o’r criw a oedd yn fyw. Cafwyd hyd i weddillion Don Taylor o’r diwedd, a’i gladdu â phob anrhydedd filwrol. Mae cynffon yr awyren yn yr amgueddfa yn Sola.[[wreck]]"),
    ("Gwyn Martin settled at Aberystwyth, captained the rugby club there and became its president. He died in 2001.[[wruc]] Ken went to live at Rhosneigr in Anglesey, close to the sea and under the jets from Valley. He wrote his own book, Lie in the Dark and Listen. In the house he had a picture of the fifty.[[dpa,dpb]]",
     "Yn Aberystwyth yr ymgartrefodd Gwyn Martin. Bu’n gapten y clwb rygbi yno ac yn llywydd arno. Bu farw yn 2001.[[wruc]] I Rosneigr ym Môn yr aeth Ken i fyw, yn ymyl y môr ac o dan jetiau’r Fali. Ysgrifennodd ei lyfr ei hun, Lie in the Dark and Listen. Yn y tŷ roedd ganddo lun o’r hanner cant.[[dpa,dpb]]"),
    ("He died in August 2014, at ninety-three, the last of the men who dug Harry.[[obit,wruc]] In May 2021 they named a train after him at Swansea station, and it pulled out as the 11.22 to Paddington.[[train]]",
     "Bu farw ym mis Awst 2014, yn dair ar ddeg a phedwar ugain, yr olaf o’r dynion a gloddiodd Harry.[[obit,wruc]] Ym mis Mai 2021 enwyd trên ar ei ôl yng ngorsaf Abertawe, a chychwynnodd am Paddington am 11.22.[[train]]"),
    ("So the Welshman who never got out has his name on a train that goes to London through a tunnel under the Severn, with the lights on. ‘I was lucky,’ he said. ‘I was lucky to have run across bad shots.’[[dpb]] They picked him because they thought that all Welshmen were miners. He was a draper’s boy from Ruabon, and he dug as well as any of them.",
     "Felly mae gan y Cymro na chafodd fynd allan ei enw ar drên sy’n mynd i Lundain drwy dwnnel o dan afon Hafren, a’r goleuadau ynghynn. Bu’n lwcus, meddai: lwcus o gwrdd â saethwyr sâl.[[dpb]] Dewiswyd ef am y tybid bod pob Cymro’n löwr. Mab i deulu o ddilledyddion o Riwabon ydoedd, a chloddiodd gystal â’r un ohonynt."),
]
P_EN = _own([a for a, b in _T])
P_CY = _own([b for a, b in _T])

STORY = dict(id="ken-rees-great-escape", era="modern", art="book", mins=12, figs=FIGS, people=[], places=[],
  links=[("story-jonathan-rogers-gc.html", "Jonathan Rogers GC of Froncysyllte", "Jonathan Rogers GC o Froncysyllte"),
         ("town-ruabon.html", "Ruabon", "Rhiwabon"), ("town-wrexham.html", "Wrexham", "Wrecsam"),
         ("story-prisoners-of-war-in-wales.html", "The prisoner of war camps of Wales", "Gwersylloedd carcharorion rhyfel Cymru")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Ken Rees of Wrexham landed a burning bomber on a lake in Norway, baffled the Germans with his Welsh, dug the tunnel called Harry and was the last man back through it. Then he captained London Welsh. The story of the Great Escape, much of it in his own words.",
  sumCy="Glaniodd Ken Rees o Wrecsam awyren fomio ar dân ar lyn yn Norwy, drysodd yr Almaenwyr â’i Gymraeg, cloddiodd y twnnel o’r enw Harry, ac ef oedd yr olaf yn ôl drwyddo. Yna bu’n gapten Cymry Llundain. Hanes y Dihangiad Mawr, a llawer ohono yn ei eiriau ef.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"ken-rees-great-escape": dict(cy_slug="ken-rees-y-dihangiad-mawr", picture="c:Wreckage of Vickers Wellington B.III -BK309 JN-N- (42397998030).jpg",
    related=["prisoners-of-war-in-wales"], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Jill Tunstall", "The real great escape", "Daily Post, 13 October 2004",
       "Interview with Ken Rees, part one.", "Cyfweliad â Ken Rees, rhan un.", _D1),
      (_O, "Jill Tunstall", "Murderous end to Great Escape", "Daily Post, 14 October 2004",
       "Interview with Ken Rees, part two.", "Cyfweliad â Ken Rees, rhan dau.", _D2),
      (_O, "NOVA", "Great Escape: programme transcript", "PBS",
       "Ken Rees and his fellow prisoners in their own words.", "Ken Rees a’i gyd-garcharorion yn eu geiriau eu hunain.", _NO),
      (_O, "Welsh Rugby Union", "Celts band together for great escape", "February 2021",
       "Gwyn Martin on the last flight and the rugby of the camp.", "Gwyn Martin ar yr hediad olaf a rygbi’r gwersyll.", _W1),
      (_O, "Daily Post", "Wrexham hero of the real Great Escape Ken Rees dies", "2 September 2014",
       "His birth, his school and his life.", "Ei eni, ei ysgol a’i fywyd.", _D4),
      (_O, "Ministry of Defence", "The Great Escape: 70 years on", "GOV.UK, 24 March 2014",
       "The tunnels and the numbers.", "Y twneli a’r niferoedd.", _GV),
      (_W, "Welsh Rugby Union", "WRU salutes RAF on 100th birthday", "April 2018",
       "His rugby and his later service.", "Ei rygbi a’i wasanaeth diweddarach.", _W2),
      (_W, "Brendan Gallagher", "How the RAF revived spirit of Bader and Cooler King", "The Rugby Paper, 14 May 2015",
       "Cheshire, London Welsh and the Valiants.", "Swydd Gaer, Cymry Llundain a’r awyrennau Valiant.", _RP),
      (_B, "Ken Rees and Karen Arrandale", "Lie in the Dark and Listen", "Grub Street, London, 2004",
       "His own book.", "Ei lyfr ei hun.", None),
    ])}
