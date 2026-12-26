"""Three-minute battle write-ups, batch j (Ifan, 18 November 2026: every page at least a 3-minute read). See src/battle_long.py.

The Welsh at Mametz Wood, the Cambrian Combine strike at Tonypandy, the Llanelli railway strike, the Sir Galahad at Fitzroy,
the tithe war and Isandlwana. Every sentence rests on a source already in the site's library (Royal Welsh Museum, Dictionary
of Welsh Biography, BBC Wales History, RCT heritage trail, Llanelli Community Heritage, the Records of the 24th and others).
"""
from battle_long_chron1 import REFS

CITES = {}
LONG = {}

CITES["b3j-ashcroft-galahad"] = dict(
    short=("Lord Ashcroft, 2021", "Yr Arglwydd Ashcroft, 2021"),
    t="‘I’m the luckiest guy alive’: Simon Weston, terribly burned in the Falklands",
    by=("Lord Ashcroft, Lord Ashcroft on Bravery, 2021", "Yr Arglwydd Ashcroft, Lord Ashcroft on Bravery, 2021"),
    note=("After Argentina invaded on 2 April 1982 the Welsh Guards were assigned to the Task Force sailing 8,000 miles south; "
          "Weston left Southampton on the QE2 on 12 May; on 28 May the Guards cross-decked to the Canberra and next day reached "
          "San Carlos Water; on the morning of 8 June they were moved towards Bluff Cove aboard the unarmed landing ship Sir Galahad; "
          "it was a bright, sunny day and they had been ordered to load their gear on to pallets; about mid-afternoon came the air "
          "raid warning; 48 men died aboard and 94 more were badly injured; he was lifted off by helicopter and spent three weeks on "
          "the hospital ship Uganda; ‘I can never thank the doctors and nurses enough’; ‘There were 48 men on my ship who would have "
          "wanted my luck’; a decade later he met the Argentine pilot Carlos Cachon.",
          "Wedi i’r Ariannin oresgyn ar 2 Ebrill 1982 neilltuwyd y Gwarchodlu Cymreig i’r Llu a hwyliodd 8,000 o filltiroedd tua’r de; "
          "gadawodd Weston Southampton ar y QE2 ar 12 Mai; ar 28 Mai symudodd y Gwarchodlu i’r Canberra a chyrraedd San Carlos Water "
          "drannoeth; fore 8 Mehefin symudwyd hwy tua Bluff Cove ar y llong lanio ddiarfau Sir Galahad; roedd yn ddiwrnod heulog a "
          "chawsant orchymyn i lwytho’u hoffer ar baledi; tua chanol y prynhawn daeth y rhybudd cyrch awyr; bu farw 48 o wŷr ar y llong "
          "a chlwyfwyd 94 arall yn ddrwg; codwyd ef gan hofrennydd a bu dair wythnos ar y llong ysbyty Uganda; ni allai fyth ddiolch "
          "digon i’r meddygon a’r nyrsys; ymhen degawd cyfarfu â’r peilot o’r Ariannin, Carlos Cachon."),
    url="https://www.lordashcroftonbravery.com/press/terribly-burned-in-the-falklands",
    lang="en")

# ---------------------------------------------------------------- Mametz Wood, 1916
LONG["mametz"] = dict(
    people=["hedd-wyn", "lloyd-george", "david-jones-artist"],
    refs=REFS,
    en=[
        "At first light on 10 July 1916 the men of the 38th (Welsh) Division moved towards Mametz Wood under a screen of smoke. In five days of fighting, from 7 to 12 July, they took the largest wood on the Somme, at a cost of nearly 4,000 men killed or wounded.[[cite:g14-rwm-mametz,bt2-38th-hist,g35-pcw-warmemorial]]",
        "## A division raised in Wales",
        "The division was born of a call made at Cardiff on 28 September 1914, when Lloyd George, then Chancellor of the Exchequer, explained the aims of forming a Welsh Army Corps. Its men were raised in Wales and Monmouthshire and among the Welsh of London, Liverpool and Manchester, in new battalions of the Royal Welsh Fusiliers, the South Wales Borderers and the Welsh Regiment. The division’s own history says it was born of ‘a spontaneous desire on the part of the people of Wales to take part in the Great War’. The 14th Welsh began at the Swansea Cricket and Football Club.[[cite:bt2-38th-hist]]",
        "Among the volunteers was the artist David Jones, whose father came from Holywell. He joined the 15th, the London Welsh Battalion of the Royal Welsh Fusiliers, in January 1915, and served as a private at the front from December that year.[[cite:g14-dwb-davidjones]] From 1915 the division was commanded by Ivor Philipps.[[cite:bt2-ivor-dwb]]",
        "## The wood",
        "Mametz Wood was a forest of roughly a square mile, about 20 miles north-east of Amiens, and taking it was one of the opening moves of the great Somme offensive of July 1916.[[cite:g14-gu-mametz2014]] The first attack went in on 7 July. On 9 July Philipps was relieved of command, though, as the Dictionary of Welsh Biography says, ‘in fact, Philipps had no freedom of action’.[[cite:bt2-ivor-dwb]]",
        "Major-General Watts, who had taken the village of Mametz the week before, now made his own plan. The Welshmen would go in at first light on 10 July, reach the edge of the wood at 4.15 in the morning under a smoke screen, and then advance behind a rolling barrage of artillery.[[cite:g14-rwm-mametz]]",
        "## Into the trees",
        "This time the Welsh battalions reached the edge of the wood. Inside, thick undergrowth and trees brought down by shelling blocked the paths. John Daniels, a signaller of the 38th, remembered that ‘it was in semi darkness and only stumps of wood we could see in front of us’. German snipers picked out officers by their uniforms, yet by about twenty to six in the evening, after hand-to-hand fighting, the Welsh had fought their way to the north of the wood.[[cite:g14-rwm-mametz]]",
        "When they turned towards the western side they found the Germans reinforced, and they fell back to a line through the middle of the wood, which they held through the night under shell and sniper fire. On 11 July, weary and short of supplies, they pushed on to the northern edge and held it by nightfall. That night the 21st Division relieved them, and by the morning of 12 July the Germans had left the wood.[[cite:g14-rwm-mametz]]",
        "The division took some 400 prisoners.[[cite:bt2-38th-hist]] In the words of the Dictionary of Welsh Biography, it had forced ‘in hard and difficult circumstances, highly experienced German soldiers to retreat for a mile’.[[cite:bt2-ivor-dwb]]",
        "## Poets and painters",
        "Mametz Wood lives on in the writing of the men who were there. Siegfried Sassoon of the Royal Welch Fusiliers made a one-man assault, Robert Graves wrote that ‘not a single tree in the wood remains unbroken’, and Llewelyn Wyn Griffith wrote the memoir Up to Mametz.[[cite:g14-gu-mametz2014]] David Jones was wounded in the leg in the wood. His great poem of the war, In Parenthesis, came out in 1937, and each of its seven parts opens with lines from Y Gododdin.[[cite:g53-en-dilworth,g53-pf-djones]]",
        "For Lloyd George, Christopher Williams of Maesteg painted the Charge of the Welsh Division at Mametz Wood. It was given to the national collection in 1920.[[cite:g08-bbc-cwilliams,g14-amgueddfa-mametz]] In our own time Owen Sheers wrote of the fallen whom the farmers found ‘for years afterwards’ under their ploughs.[[cite:g14-pa-sheers]]",
        "## The red dragon",
        "On 11 July 1987 a memorial by the Welsh sculptor David Petersen was unveiled just north of the village of Mametz, on the Chemin des Gallois, the Welshman’s Path: a red dragon tearing through barbed wire, facing the wood. It was renewed and unveiled again in July 2016.[[cite:g35-rwm-mametzmemorial]] It stands for the whole division and the nearly 4,000 men it lost there, for many of whom Mametz was their first battle.[[cite:g35-pcw-warmemorial]]",
    ],
    cy=[
        "Gyda’r wawr ar 10 Gorffennaf 1916 symudodd gwŷr yr 38ain Adran (Gymreig) tua Choed Mametz dan len o fwg. Mewn pum diwrnod o ymladd, o 7 hyd 12 Gorffennaf, cipiwyd y coed mwyaf ar y Somme, ar gost o bron i 4,000 o wŷr wedi’u lladd neu eu clwyfo.[[cite:g14-rwm-mametz,bt2-38th-hist,g35-pcw-warmemorial]]",
        "## Adran a godwyd yng Nghymru",
        "Ganed yr adran o alwad yng Nghaerdydd ar 28 Medi 1914, pan esboniodd Lloyd George, Canghellor y Trysorlys ar y pryd, amcanion ffurfio Corfflu Byddin Gymreig. Codwyd ei gwŷr yng Nghymru a Sir Fynwy ac ymhlith Cymry Llundain, Lerpwl a Manceinion, mewn bataliynau newydd o’r Ffiwsilwyr Cymreig Brenhinol, Cyffinwyr De Cymru a’r Gatrawd Gymreig. Dywed hanes yr adran ei hun iddi gael ei geni o awydd digymell pobl Cymru i gymryd rhan yn y Rhyfel Mawr. Dechreuodd y 14eg Cymreig yng Nghlwb Criced a Phêl-droed Abertawe.[[cite:bt2-38th-hist]]",
        "Ymhlith y gwirfoddolwyr roedd yr artist David Jones, a’i dad o Dreffynnon. Ymunodd â’r 15fed, Bataliwn Cymry Llundain y Ffiwsilwyr Cymreig Brenhinol, yn Ionawr 1915, a gwasanaethodd fel milwr cyffredin yn y rheng flaen o Ragfyr y flwyddyn honno.[[cite:g14-dwb-davidjones]] O 1915 Ivor Philipps oedd yn bennaeth ar yr adran.[[cite:bt2-ivor-dwb]]",
        "## Y coed",
        "Coedwig o tua milltir sgwâr oedd Coed Mametz, tua 20 milltir i’r gogledd-ddwyrain o Amiens, a’i chipio oedd un o symudiadau cyntaf ymgyrch fawr y Somme yng Ngorffennaf 1916.[[cite:g14-gu-mametz2014]] Aeth yr ymosodiad cyntaf i mewn ar 7 Gorffennaf. Ar 9 Gorffennaf symudwyd Philipps o’i swydd, er, fel y dywed y Bywgraffiadur, nad oedd ganddo mewn gwirionedd ddim rhyddid i weithredu.[[cite:bt2-ivor-dwb]]",
        "Lluniodd yr Uwchfrigadydd Watts, a oedd wedi cipio pentref Mametz yr wythnos cynt, ei gynllun ei hun. Byddai’r Cymry’n mynd i mewn gyda’r wawr ar 10 Gorffennaf, yn cyrraedd ymyl y coed am 4.15 y bore dan len o fwg, ac yna’n symud ymlaen y tu ôl i lif o dân magnelau.[[cite:g14-rwm-mametz]]",
        "## I mewn i’r coed",
        "Y tro hwn cyrhaeddodd y bataliynau Cymreig ymyl y coed. Y tu mewn roedd prysgwydd trwchus a choed a dorrwyd gan y sielio yn cau’r llwybrau. Cofiai John Daniels, signalwr gyda’r 38ain, ei bod yn hanner tywyll a dim ond bonion coed i’w gweld o’u blaen. Dewisai saethwyr cudd yr Almaen y swyddogion wrth eu lifrai, ac eto erbyn tua ugain munud i chwech yr hwyr, wedi ymladd law yn llaw, roedd y Cymry wedi brwydro’u ffordd i ogledd y coed.[[cite:g14-rwm-mametz]]",
        "Pan droesant tua’r ochr orllewinol cawsant fod yr Almaenwyr wedi’u hatgyfnerthu, a chiliasant i linell drwy ganol y coed, a’i dal drwy’r nos dan dân sieliau a saethwyr cudd. Ar 11 Gorffennaf, yn flinedig ac yn brin o gyflenwadau, gwthiasant ymlaen i ymyl ogleddol y coed a’i dal erbyn iddi nosi. Y noson honno daeth yr 21ain Adran i gymryd eu lle, ac erbyn bore 12 Gorffennaf roedd yr Almaenwyr wedi gadael y coed.[[cite:g14-rwm-mametz]]",
        "Cymerodd yr adran tua 400 o garcharorion.[[cite:bt2-38th-hist]] Yng ngeiriau’r Bywgraffiadur, roedd wedi gorfodi milwyr Almaenig profiadol iawn i gilio filltir, a hynny dan amgylchiadau caled ac anodd.[[cite:bt2-ivor-dwb]]",
        "## Beirdd ac arlunwyr",
        "Mae Coed Mametz yn fyw yng ngwaith y gwŷr a fu yno. Gwnaeth Siegfried Sassoon o’r Ffiwsilwyr Cymreig Brenhinol ymosodiad ar ei ben ei hun, ysgrifennodd Robert Graves nad oedd yr un goeden yn y coed heb ei thorri, ac ysgrifennodd Llewelyn Wyn Griffith yr atgofion Up to Mametz.[[cite:g14-gu-mametz2014]] Clwyfwyd David Jones yn ei goes yn y coed. Cyhoeddwyd ei gerdd fawr am y rhyfel, In Parenthesis, yn 1937, ac mae pob un o’i saith rhan yn agor â llinellau o’r Gododdin.[[cite:g53-en-dilworth,g53-pf-djones]]",
        "I Lloyd George peintiodd Christopher Williams o Faesteg ruthr yr Adran Gymreig yng Nghoed Mametz (Charge of the Welsh Division at Mametz Wood). Fe’i rhoddwyd i’r casgliad cenedlaethol yn 1920.[[cite:g08-bbc-cwilliams,g14-amgueddfa-mametz]] Yn ein hoes ni ysgrifennodd Owen Sheers am y meirw a gafodd y ffermwyr am flynyddoedd wedyn dan eu horadrau.[[cite:g14-pa-sheers]]",
        "## Y ddraig goch",
        "Ar 11 Gorffennaf 1987 dadorchuddiwyd cofeb gan y cerflunydd o Gymro David Petersen ychydig i’r gogledd o bentref Mametz, ar y Chemin des Gallois, Llwybr y Cymry: draig goch yn rhwygo drwy weiren bigog, yn wynebu’r coed. Fe’i hadnewyddwyd a’i dadorchuddio eto yng Ngorffennaf 2016.[[cite:g35-rwm-mametzmemorial]] Saif dros yr adran gyfan a’r bron i 4,000 o wŷr a gollodd yno, a Mametz yn frwydr gyntaf i lawer ohonynt.[[cite:g35-pcw-warmemorial]]",
    ],
)

# ---------------------------------------------------------------- Tonypandy, 1910
LONG["tonypandy"] = dict(
    people=["idris-davies"],
    refs=REFS,
    en=[
        "In the autumn of 1910 twelve thousand miners of the Cambrian Combine in the Rhondda stood together for a fair price for their work. On the evenings of 7 and 8 November their stand brought clashes with the police at Llwynypia and in the square at Tonypandy, and the next morning soldiers came into the valley. The men stayed out for almost a year.[[cite:g08-bbc-tonypandyblog,g33-bbc-tonypandy]]",
        "## The Ely Pit",
        "The dispute began at the Ely Pit in Penygraig, a colliery of the Naval Colliery Company within the Combine, whose head was D. A. Thomas. In 1910 the company opened a new seam there, the Upper Five Foot or Bute seam. The men said it was hard to work, with many ‘abnormal places’, and asked for 2s 9d a ton; the management offered 1s 9d.[[cite:g22-rct-tonypandy]]",
        "After a test of seventy men the owners said they had worked too slowly, and locked out all the workers of the colliery.[[cite:g08-bbc-tonypandyblog]] By the BBC’s account the lock-out began on 1 August 1910.[[cite:g08-bbc-tonypandy100]] Mabon, the miners’ leader, won an offer of 2s 1.3d a ton, but the Cambrian Lodge turned it down.[[cite:g22-rct-tonypandy]]",
        "## All out together",
        "The South Wales Miners’ Federation balloted on 1 November, and within days 12,000 men from all the Cambrian pits were out in support of their comrades.[[cite:g08-bbc-tonypandyblog,g22-rct-tonypandy]] The Federation had been formed only in 1898, and the coalfield was then near the height of its strength: by 1913 it would employ 232,800 men.[[cite:ic-agor-time]]",
        "## Llwynypia, 7 and 8 November",
        "By 6 November extra police had been brought into the Rhondda from the Glamorgan force, with men from Bristol and London. The one pit still working was the Glamorgan Colliery at Llwynypia, where the manager, Leonard Llewellyn, and about sixty officials kept the machinery going and the mine free of water.[[cite:g33-bbc-tonypandy,g22-rct-tonypandy]]",
        "On the evening of 7 November the strikers gathered round the colliery. The crowd listened to Will John’s appeal for calm, and miners’ wives and children joined the pickets.[[cite:g22-rct-tonypandy]] That evening and the next there were hard clashes with the police at the colliery and in the square at Tonypandy.[[cite:g08-bbc-tonypandyblog]] One miner died, it was said, of injuries from a police baton.[[cite:g33-bbc-tonypandy]]",
        "On 8 November the magistrate Lleufer Thomas read out a message from the Home Secretary, Winston Churchill, who meant at first to hold the soldiers back and send only police. Soldiers arrived on the morning of 9 November and patrolled Tonypandy and Llwynypia.[[cite:g22-rct-tonypandy,g33-bbc-tonypandy]]",
        "## A year of standing together",
        "In December thirteen miners from Gilfach Goch were tried at Pontypridd, and up to 10,000 men marched down from the valleys to stand by them.[[cite:g22-rct-tonypandy,g22-bbc-churchilllines]] The strike went on through the winter and the summer. It ended in August 1911, a year after the lock-out, when the men accepted the 2s 1.3d that Mabon had won, and they went back on the first Monday in September.[[cite:g22-rct-tonypandy,g08-bbc-tonypandy100]]",
        "## Remembered in the valleys",
        "Tonypandy was never forgotten. Lewis Jones of Clydach Vale, who worked at the coal face in the Cambrian Colliery from 1911, told the story of the strike in his novel Cwmardy.[[cite:g22-dwb-lewisjones]] The poet Idris Davies called one of his books Tonypandy and other poems (1945).[[cite:pm-idav-dwb]]",
        "Forty years on, at Ninian Park in 1950, Churchill still spoke of ‘the true story of Tonypandy’.[[cite:g22-ics-tonypandy]] In the Commons in 1978 the Prime Minister, James Callaghan, called his actions there ‘a matter of historical dispute’, and in 2010 Llanmaes Community Council opposed naming a camp at St Athan after him, remembering 1910.[[cite:g22-hansard-1978,g22-bbc-churchilllines]] The strike is still remembered across the coalfield as the year the Rhondda stood together.",
    ],
    cy=[
        "Yn hydref 1910 safodd deuddeng mil o lowyr y Cambrian Combine yn y Rhondda gyda’i gilydd dros bris teg am eu gwaith. Ar nosweithiau 7 ac 8 Tachwedd arweiniodd eu safiad at wrthdaro â’r heddlu yn Llwynypia ac yn sgwâr Tonypandy, a’r bore wedyn daeth milwyr i’r cwm. Arhosodd y dynion allan am bron i flwyddyn.[[cite:g08-bbc-tonypandyblog,g33-bbc-tonypandy]]",
        "## Pwll yr Ely",
        "Dechreuodd yr anghydfod ym Mhwll yr Ely ym Mhenygraig, glofa’r Naval Colliery Company o fewn y Combine, a D. A. Thomas yn ben arno. Yn 1910 agorodd y cwmni wythïen newydd yno, yr Upper Five Foot neu wythïen Bute. Dywedai’r dynion ei bod yn anodd ei gweithio, gyda llawer o ‘leoedd annormal’, a gofynasant am 2s 9c y dunnell; cynigiodd y rheolwyr 1s 9c.[[cite:g22-rct-tonypandy]]",
        "Wedi prawf ar saith deg o ddynion dywedodd y perchnogion eu bod wedi gweithio’n rhy araf, a chloi holl weithwyr y lofa allan.[[cite:g08-bbc-tonypandyblog]] Yn ôl y BBC dechreuodd y cloi allan ar 1 Awst 1910.[[cite:g08-bbc-tonypandy100]] Enillodd Mabon, arweinydd y glowyr, gynnig o 2s 1.3c y dunnell, ond gwrthododd Cyfrinfa’r Cambrian ef.[[cite:g22-rct-tonypandy]]",
        "## Pawb allan gyda’i gilydd",
        "Pleidleisiodd Ffederasiwn Glowyr De Cymru ar 1 Tachwedd, ac o fewn dyddiau roedd 12,000 o ddynion o holl byllau’r Cambrian allan i gefnogi eu cyd-weithwyr.[[cite:g08-bbc-tonypandyblog,g22-rct-tonypandy]] Dim ond yn 1898 y ffurfiwyd y Ffederasiwn, ac roedd maes y glo bryd hynny ar ei gryfaf bron: erbyn 1913 byddai’n cyflogi 232,800 o ddynion.[[cite:ic-agor-time]]",
        "## Llwynypia, 7 ac 8 Tachwedd",
        "Erbyn 6 Tachwedd roedd heddlu ychwanegol wedi’u dwyn i’r Rhondda o heddlu Morgannwg, gyda dynion o Fryste a Llundain. Yr unig bwll a oedd yn dal i weithio oedd Glofa Morgannwg yn Llwynypia, lle cadwai’r rheolwr, Leonard Llewellyn, a thua thrigain o swyddogion y peiriannau i fynd a’r pwll yn rhydd o ddŵr.[[cite:g33-bbc-tonypandy,g22-rct-tonypandy]]",
        "Ar noson 7 Tachwedd ymgasglodd y streicwyr o gwmpas y lofa. Gwrandawodd y dorf ar apêl Will John am heddwch, ac ymunodd gwragedd a phlant y glowyr â’r picedwyr.[[cite:g22-rct-tonypandy]] Y noson honno a’r nesaf bu gwrthdaro caled â’r heddlu wrth y lofa ac yn sgwâr Tonypandy.[[cite:g08-bbc-tonypandyblog]] Bu farw un glöwr, meddid, o anafiadau gan bastwn heddwas.[[cite:g33-bbc-tonypandy]]",
        "Ar 8 Tachwedd darllenodd yr ynad Lleufer Thomas neges gan yr Ysgrifennydd Cartref, Winston Churchill, a fwriadai ar y dechrau ddal y milwyr yn ôl ac anfon heddlu yn unig. Cyrhaeddodd milwyr fore 9 Tachwedd a phatrolio Tonypandy a Llwynypia.[[cite:g22-rct-tonypandy,g33-bbc-tonypandy]]",
        "## Blwyddyn o sefyll gyda’i gilydd",
        "Ym mis Rhagfyr rhoddwyd tri ar ddeg o lowyr Gilfach Goch ar brawf ym Mhontypridd, a gorymdeithiodd hyd at 10,000 o ddynion i lawr o’r cymoedd i sefyll gyda hwy.[[cite:g22-rct-tonypandy,g22-bbc-churchilllines]] Aeth y streic yn ei blaen drwy’r gaeaf a’r haf. Daeth i ben yn Awst 1911, flwyddyn wedi’r cloi allan, pan dderbyniodd y dynion y 2s 1.3c a enillodd Mabon, ac aethant yn ôl ar y dydd Llun cyntaf o Fedi.[[cite:g22-rct-tonypandy,g08-bbc-tonypandy100]]",
        "## Yn y cof yn y cymoedd",
        "Nid anghofiwyd Tonypandy. Adroddodd Lewis Jones o Gwm Clydach, a weithiai ar y ffas yng Nglofa’r Cambrian o 1911, hanes y streic yn ei nofel Cwmardy.[[cite:g22-dwb-lewisjones]] Galwodd y bardd Idris Davies un o’i lyfrau yn Tonypandy and other poems (1945).[[cite:pm-idav-dwb]]",
        "Ddeugain mlynedd yn ddiweddarach, ym Mharc Ninian yn 1950, roedd Churchill yn dal i sôn am ‘wir hanes Tonypandy’.[[cite:g22-ics-tonypandy]] Yn Nhŷ’r Cyffredin yn 1978 galwodd y Prif Weinidog, James Callaghan, ei weithredoedd yno yn fater o ddadl hanesyddol, ac yn 2010 gwrthwynebodd Cyngor Cymuned Llan-faes enwi gwersyll yn Sain Tathan ar ei ôl, gan gofio 1910.[[cite:g22-hansard-1978,g22-bbc-churchilllines]] Cofir y streic o hyd ar draws maes y glo fel y flwyddyn y safodd y Rhondda gyda’i gilydd.",
    ],
)

# ---------------------------------------------------------------- The Llanelli railway strike, 1911
LONG["llanelli1911"] = dict(
    people=["lloyd-george"],
    refs=REFS,
    en=[
        "On Saturday 19 August 1911, in the third day of the first national railway strike, soldiers opened fire in Llanelli. Two young men, John John and Leonard Worsell, were killed in the garden of 6 High Street. The town has never forgotten them.[[cite:k8-llanch-1911,g33-histuk-llanelli]]",
        "## Tinopolis",
        "Llanelli, on the Loughor estuary, had grown greatly in the eighteenth and nineteenth centuries with coal mining and then tinplate and steel, served by the Llanelly and Mynydd Mawr Railway of 1803. It made so much tin that by the later nineteenth century it was called Tinopolis.[[cite:g33-coflein-llanelli]]",
        "## The great unrest",
        "The years from 1910 to 1914 are known as the Great Unrest, and in them came the very first railway strikes in Britain. Troops were stationed in Cardiff through those years.[[cite:g22-bbc-llanelli,g33-histuk-llanelli]] The railwaymen’s strike began on 17 August 1911. The Great Western line through Carmarthenshire was the main route to and from Ireland, and so Llanelli mattered greatly.[[cite:g22-bbc-llanelli]]",
        "On the eve of the strike, Thursday 17 August, about 500 Llanelli railwaymen held up trains at a level crossing, and the tinplate and colliery workers of the town came out to join them. The Riot Act was read.[[cite:g33-histuk-llanelli,k8-hist-uk-llan]]",
        "## Saturday 19 August",
        "By the Saturday there were 370 soldiers in the town. At half past two a train moved off, followed by a crowd of at least 250 who had gathered at the Heolfawr crossing. It stopped within 200 yards of Union Bridge, because the gates of the Old Castle crossing were shut, and railwaymen climbed on to the footplate and raked out the fire.[[cite:k8-llanch-1911]]",
        "Major Stuart came with 80 soldiers of the Worcester Regiment, who cleared the line at the point of the bayonet. The soldiers then fired at young men sitting on a low wall in the garden of 6 High Street, and killed John John and Leonard Worsell. Three hundred more soldiers of the Sussex Regiment came later, bringing the number in the town to over 700.[[cite:k8-llanch-1911,g33-histuk-llanelli]]",
        "By then the strike had already been settled, for David Lloyd George had brokered a better pay deal for the railwaymen.[[cite:g22-bbc-llanelli]] He had a rare gift for settling industrial disputes, and had averted a railway stoppage once before, in 1907.[[cite:pm-dlg-dwb]] That afternoon railway trucks loaded with detonators were set alight; one man was killed outright in the explosion and three more died of their injuries.[[cite:g33-histuk-llanelli]]",
        "## Two young men",
        "John ‘Jac’ John was 21, a tinplate worker who played rugby for the Llanelli Oriental Stars. He ‘had joined the picket line to support his less fortunate townsmen’.[[cite:g22-bbc-llanelli,k8-hist-uk-llan]]",
        "Leonard Worsell was 19, a labourer from Penge. He was being treated for tuberculosis at the Allt-y-Mynydd sanatorium near Llanelli and was home on weekend leave, and he had left the house halfway through shaving to see what the noise was.[[cite:k8-hist-uk-llan,g33-histuk-llanelli]]",
        "## The town remembers",
        "For decades many families in the town found it hard to speak of that day; the local historian John Edwards recalls that his own family was still reluctant to talk about it.[[cite:g22-bbc-llanelli]] He told the full story in his book Remembrance of a Riot. A blue plaque for the Railway Riots of 1911 stands at Union Bridge, on Queen Victoria Road.[[cite:k8-llanch-1911]]",
        "In 2012 Llanelli Trades Council led a procession in their memory. It set out from the station, stood in silence outside 6 High Street, where the two men were shot, and went on to the cemetery, where wreaths were laid on the graves of Leonard Worsell and John John.[[cite:k8-nia-1911]]",
    ],
    cy=[
        "Ddydd Sadwrn 19 Awst 1911, ar drydydd diwrnod streic genedlaethol gyntaf y rheilffyrdd, agorodd milwyr dân yn Llanelli. Lladdwyd dau ddyn ifanc, John John a Leonard Worsell, yng ngardd 6 High Street. Nid yw’r dref erioed wedi’u hanghofio.[[cite:k8-llanch-1911,g33-histuk-llanelli]]",
        "## Tinopolis",
        "Roedd Llanelli, ar aber Llwchwr, wedi tyfu’n fawr yn y ddeunawfed a’r bedwaredd ganrif ar bymtheg gyda chloddio glo ac yna tunplat a dur, a Rheilffordd Llanelli a Mynydd Mawr (1803) yn eu gwasanaethu. Gwnâi gymaint o dun nes ei galw’n Tinopolis erbyn diwedd y bedwaredd ganrif ar bymtheg.[[cite:g33-coflein-llanelli]]",
        "## Yr aflonyddwch mawr",
        "Gelwir y blynyddoedd o 1910 hyd 1914 yn Aflonyddwch Mawr, a’r adeg honno y daeth streiciau rheilffordd cyntaf oll Prydain. Roedd milwyr wedi’u lleoli yng Nghaerdydd drwy’r blynyddoedd hynny.[[cite:g22-bbc-llanelli,g33-histuk-llanelli]] Dechreuodd streic y gweithwyr rheilffordd ar 17 Awst 1911. Lein y Great Western drwy Sir Gaerfyrddin oedd y brif ffordd i Iwerddon ac oddi yno, ac felly roedd Llanelli’n bwysig iawn.[[cite:g22-bbc-llanelli]]",
        "Ar noswyl y streic, ddydd Iau 17 Awst, ataliodd tua 500 o weithwyr rheilffordd Llanelli drenau wrth groesfan, a daeth gweithwyr tunplat a glofeydd y dref allan i ymuno â hwy. Darllenwyd y Ddeddf Terfysg.[[cite:g33-histuk-llanelli,k8-hist-uk-llan]]",
        "## Dydd Sadwrn 19 Awst",
        "Erbyn y dydd Sadwrn roedd 370 o filwyr yn y dref. Am hanner awr wedi dau symudodd trên ymaith, a thorf o 250 o leiaf a oedd wedi ymgasglu wrth groesfan Heol-fawr yn ei ddilyn. Arhosodd o fewn 200 llath i Bont yr Undeb, am fod gatiau croesfan yr Hen Gastell ar gau, a dringodd gweithwyr rheilffordd ar y plât troed a chribinio’r tân allan.[[cite:k8-llanch-1911]]",
        "Daeth yr Uwchgapten Stuart gydag 80 o filwyr Catrawd Caerwrangon, a gliriodd y lein â blaen y bidog. Yna taniodd y milwyr at ddynion ifanc a eisteddai ar fur isel yng ngardd 6 High Street, a lladd John John a Leonard Worsell. Daeth tri chant yn rhagor o filwyr Catrawd Sussex yn nes ymlaen, gan ddod â’r nifer yn y dref i dros 700.[[cite:k8-llanch-1911,g33-histuk-llanelli]]",
        "Erbyn hynny roedd y streic eisoes wedi’i setlo, oherwydd roedd David Lloyd George wedi trefnu cytundeb cyflog gwell i’r gweithwyr rheilffordd.[[cite:g22-bbc-llanelli]] Roedd ganddo ddawn brin i setlo anghydfodau diwydiannol, ac roedd wedi atal streic ar y rheilffyrdd unwaith o’r blaen, yn 1907.[[cite:pm-dlg-dwb]] Y prynhawn hwnnw rhoddwyd wagenni rheilffordd yn llawn ffrwydron ar dân; lladdwyd un dyn yn y fan yn y ffrwydrad a bu farw tri arall o’u hanafiadau.[[cite:g33-histuk-llanelli]]",
        "## Dau ddyn ifanc",
        "Roedd John ‘Jac’ John yn 21 oed, yn weithiwr tunplat a chwaraeai rygbi i’r Llanelli Oriental Stars. Roedd wedi ymuno â’r llinell biced i gefnogi’r rhai llai ffodus o’i gyd-drefwyr.[[cite:g22-bbc-llanelli,k8-hist-uk-llan]]",
        "Roedd Leonard Worsell yn 19 oed, yn labrwr o Penge. Câi driniaeth am y diciâu yn sanatoriwm Allt-y-Mynydd ger Llanelli ac roedd adref ar wyliau dros y Sul, ac roedd wedi gadael y tŷ hanner ffordd drwy eillio i weld beth oedd y sŵn.[[cite:k8-hist-uk-llan,g33-histuk-llanelli]]",
        "## Y dref yn cofio",
        "Am ddegawdau roedd yn anodd i lawer o deuluoedd y dref sôn am y diwrnod hwnnw; cofia’r hanesydd lleol John Edwards fod ei deulu ei hun yn dal yn gyndyn i siarad amdano.[[cite:g22-bbc-llanelli]] Adroddodd yr hanes yn llawn yn ei lyfr Remembrance of a Riot. Saif plac glas i Derfysgoedd y Rheilffordd 1911 wrth Bont yr Undeb, ar Heol y Frenhines Fictoria.[[cite:k8-llanch-1911]]",
        "Yn 2012 arweiniodd Cyngor Undebau Llafur Llanelli orymdaith er cof amdanynt. Cychwynnodd o’r orsaf, safodd mewn tawelwch y tu allan i 6 High Street, lle saethwyd y ddau, ac aeth ymlaen i’r fynwent, lle gosodwyd torchau ar feddau Leonard Worsell a John John.[[cite:k8-nia-1911]]",
    ],
)

# ---------------------------------------------------------------- Fitzroy and the Sir Galahad, 1982
LONG["falklands"] = dict(
    people=["simon-weston"],
    refs=REFS,
    en=[
        "On the afternoon of 8 June 1982, off Fitzroy in the Falkland Islands, the landing ship Sir Galahad was hit by three Argentine bombs. Forty-eight men died aboard her, and more than thirty of them were Welsh Guardsmen. I tell their story here in their honour.[[cite:g60-ashcroft-weston,b3j-ashcroft-galahad]]",
        "## To the South Atlantic",
        "Argentina invaded the Falkland Islands on 2 April 1982, and the Welsh Guards were assigned to the Task Force that sailed 8,000 miles to the South Atlantic. The Guardsmen left Southampton aboard the liner QE2 on 12 May; Simon Weston of Nelson was waved off by his mother, his stepfather and his grandfather.[[cite:b3j-ashcroft-galahad]]",
        "On 28 May they moved across to the Canberra, a cruise liner turned troopship. By then the fighting was at its height. The next day they arrived off the islands and were sent to San Carlos Water, to wait for orders to support the 2nd and 3rd Battalions of the Parachute Regiment.[[cite:b3j-ashcroft-galahad]]",
        "## 8 June",
        "On the morning of 8 June the Welsh Guards were moved from San Carlos Water towards Bluff Cove aboard the Sir Galahad, an unarmed landing ship of the Royal Fleet Auxiliary. It was a bright, sunny day. The men had been kept aboard a long while, and they had just been ordered to load their gear on to pallets to be lifted ashore.[[cite:b3j-ashcroft-galahad,g60-sw-about]]",
        "About the middle of the afternoon the air raid warning sounded. Three bombs struck the ship, and her fuel caught fire. Forty-eight men died aboard the Sir Galahad, more than thirty of them from the Welsh Guards, and 94 more were badly injured.[[cite:b3j-ashcroft-galahad,g60-ashcroft-weston]] Helicopters lifted the wounded off the burning ship, and many of them were cared for aboard the hospital ship Uganda.[[cite:b3j-ashcroft-galahad]]",
        "The Guardsmen who fell that day had sailed south together, and the regiment and Wales honour their names to this day.",
        "## Simon Weston",
        "The most seriously injured man to survive was Guardsman Simon Weston of Nelson. He was born in the Miners’ Hospital at Caerphilly on 8 August 1961, because his mother wanted him born in Wales, and he joined the Welsh Guards at sixteen in 1978. He played prop for the Army’s under-21 rugby team and served in Berlin, Northern Ireland and Kenya.[[cite:g60-ashcroft-weston,g60-bbc-weston-film]]",
        "On the Sir Galahad he suffered burns to 46 per cent of his body, and over the next four years he went through more than ninety operations.[[cite:g60-ashcroft-weston,g60-sw-about]] In his own words, of the 97 who survived he was the worst injured; he has said that his family and friends were his support, and that their strength and love pushed him forward.[[cite:g60-scarfree-weston]]",
        "He has always thought of the men who did not come home. ‘There were 48 men on my ship who would have wanted my luck,’ he said, and of those who cared for him, ‘I can never thank the doctors and nurses enough’.[[cite:b3j-ashcroft-galahad]]",
        "## A life given to others",
        "Early in his recovery he saw the problems faced by young people in his own Valleys community, and in 1988 he founded the youth charity Weston Spirit, based in Liverpool, with centres in Merthyr Tydfil and Cardiff among others.[[cite:g60-bbc-weston-film,g60-bbc-weston-liverpool]] He was made OBE in 1992 and CBE in 2016, and in 2002 he was given the Freedom of the City of Liverpool.[[cite:g60-sw-about,g60-bbc-weston-liverpool]]",
        "He is patron of the Falkland Veterans Foundation and has been Lead Ambassador of the Scar Free Foundation since it began in 1999.[[cite:g60-sw-about,g60-scarfree-weston]] A decade after the war he asked to meet the Argentine pilot, Carlos Cachon, who had bombed the Sir Galahad, and the two men met in Buenos Aires and got on well.[[cite:g60-ashcroft-weston,b3j-ashcroft-galahad]]",
        "The Guardsmen of the Sir Galahad gave their lives for their comrades and their regiment. Simon Weston’s courage, and the work he has done for others since, have made him a national hero in Wales.",
    ],
    cy=[
        "Brynhawn 8 Mehefin 1982, ger Fitzroy yn Ynysoedd Malvinas, trawyd y llong lanio Sir Galahad gan dri bom o’r Ariannin. Bu farw wyth a deugain o wŷr arni, a mwy na deg ar hugain ohonynt yn filwyr y Gwarchodlu Cymreig. Adroddaf eu hanes yma er anrhydedd iddynt.[[cite:g60-ashcroft-weston,b3j-ashcroft-galahad]]",
        "## I Dde’r Iwerydd",
        "Goresgynnodd yr Ariannin Ynysoedd Malvinas ar 2 Ebrill 1982, a neilltuwyd y Gwarchodlu Cymreig i’r Llu a hwyliodd 8,000 o filltiroedd i Dde’r Iwerydd. Gadawodd y Gwarchodlu Southampton ar y llong QE2 ar 12 Mai; codwyd llaw ar Simon Weston o Nelson gan ei fam, ei lystad a’i dad-cu.[[cite:b3j-ashcroft-galahad]]",
        "Ar 28 Mai symudasant i’r Canberra, llong bleser a drowyd yn llong filwyr. Erbyn hynny roedd yr ymladd ar ei anterth. Drannoeth cyraeddasant yr ynysoedd a’u hanfon i San Carlos Water, i ddisgwyl gorchymyn i gefnogi 2il a 3ydd Bataliwn y Gatrawd Barasiwt.[[cite:b3j-ashcroft-galahad]]",
        "## 8 Mehefin",
        "Fore 8 Mehefin symudwyd y Gwarchodlu Cymreig o San Carlos Water tua Bluff Cove ar y Sir Galahad, llong lanio ddiarfau o’r Llynges Ategol Frenhinol. Roedd yn ddiwrnod heulog, braf. Roedd y dynion wedi’u cadw ar y llong yn hir, a newydd gael gorchymyn i lwytho’u hoffer ar baledi i’w codi i’r lan.[[cite:b3j-ashcroft-galahad,g60-sw-about]]",
        "Tua chanol y prynhawn canodd y rhybudd cyrch awyr. Trawodd tri bom y llong, ac aeth ei thanwydd ar dân. Bu farw wyth a deugain o wŷr ar y Sir Galahad, mwy na deg ar hugain ohonynt o’r Gwarchodlu Cymreig, a chlwyfwyd 94 arall yn ddrwg.[[cite:b3j-ashcroft-galahad,g60-ashcroft-weston]] Cododd hofrenyddion y clwyfedigion oddi ar y llong a oedd ar dân, a chafodd llawer ohonynt ofal ar y llong ysbyty Uganda.[[cite:b3j-ashcroft-galahad]]",
        "Roedd y Gwarchodlu a syrthiodd y diwrnod hwnnw wedi hwylio tua’r de gyda’i gilydd, ac mae’r gatrawd a Chymru yn anrhydeddu eu henwau hyd heddiw.",
        "## Simon Weston",
        "Y gŵr a anafwyd waethaf o’r rhai a oroesodd oedd y Gwarchodwr Simon Weston o Nelson. Fe’i ganed yn Ysbyty’r Glowyr yng Nghaerffili ar 8 Awst 1961, am fod ei fam am iddo gael ei eni yng Nghymru, ac ymunodd â’r Gwarchodlu Cymreig yn un ar bymtheg oed yn 1978. Chwaraeai fel prop i dîm rygbi dan 21 y Fyddin a gwasanaethodd yn Berlin, Gogledd Iwerddon a Kenya.[[cite:g60-ashcroft-weston,g60-bbc-weston-film]]",
        "Ar y Sir Galahad llosgwyd 46 y cant o’i gorff, a thros y pedair blynedd nesaf cafodd fwy na naw deg o lawdriniaethau.[[cite:g60-ashcroft-weston,g60-sw-about]] Yn ei eiriau ei hun, o’r 97 a oroesodd, ef a anafwyd waethaf; mae wedi dweud mai ei deulu a’i ffrindiau oedd ei gynhaliaeth, a bod eu cryfder a’u cariad wedi’i wthio ymlaen.[[cite:g60-scarfree-weston]]",
        "Mae bob amser wedi meddwl am y gwŷr na ddaeth adref. Byddai 48 o wŷr ar ei long wedi dymuno cael ei lwc ef, meddai, ac am y rhai a ofalodd amdano, ni allai fyth ddiolch digon i’r meddygon a’r nyrsys.[[cite:b3j-ashcroft-galahad]]",
        "## Bywyd wedi’i roi i eraill",
        "Yn gynnar yn ei adferiad gwelodd y problemau a wynebai bobl ifanc yn ei gymuned ei hun yn y Cymoedd, ac yn 1988 sefydlodd yr elusen ieuenctid Weston Spirit, â’i chartref yn Lerpwl, gyda chanolfannau ym Merthyr Tudful a Chaerdydd ymhlith eraill.[[cite:g60-bbc-weston-film,g60-bbc-weston-liverpool]] Fe’i gwnaed yn OBE yn 1992 ac yn CBE yn 2016, ac yn 2002 cafodd Ryddid Dinas Lerpwl.[[cite:g60-sw-about,g60-bbc-weston-liverpool]]",
        "Mae’n noddwr Sefydliad Cyn-filwyr y Falklands ac yn Brif Lysgennad y Scar Free Foundation ers ei sefydlu yn 1999.[[cite:g60-sw-about,g60-scarfree-weston]] Ddegawd wedi’r rhyfel gofynnodd am gael cyfarfod â’r peilot o’r Ariannin, Carlos Cachon, a fomiodd y Sir Galahad, a chyfarfu’r ddau yn Buenos Aires a dod ymlaen yn dda.[[cite:g60-ashcroft-weston,b3j-ashcroft-galahad]]",
        "Rhoddodd Gwarchodlu’r Sir Galahad eu bywydau dros eu cyd-filwyr a’u catrawd. Gwnaeth dewrder Simon Weston, a’r gwaith a wnaeth dros eraill ers hynny, ef yn arwr cenedlaethol yng Nghymru.",
    ],
)

# ---------------------------------------------------------------- The tithe war, 1886–1891
LONG["tithe1887"] = dict(
    people=["thomas-gee", "lloyd-george", "tom-ellis", "john-rhys"],
    refs=REFS,
    en=[
        "The tithe war was the stand of the farmers of Wales, most of them chapel people, against paying tithes to a Church that was not their own. Its leading voice was Thomas Gee of Denbigh, who urged the farmers to refuse to pay and reported every injustice in his paper, Y Faner.[[cite:g48-ruthin-gee]]",
        "## An old burden",
        "Tithes had long weighed on the small farmers of Wales. In the hard years before the Rebecca riots of the 1840s they were still paying high rents, tithes, poor rates and turnpike tolls, though their harvests had failed and prices had fallen.[[cite:g41-pcw-rebecca]] By the 1860s the nonconformist churches of Wales, led by men such as Thomas Gee and Henry Richard, were campaigning for the disestablishment of the Church.[[cite:g48-nlw-ymgyrchu-gee]]",
        "## Thomas Gee and Y Faner",
        "Thomas Gee was born at Denbigh in 1815, a printer’s son, and became a Calvinistic Methodist preacher as well as a printer and publisher. In 1859 he joined his new paper Baner Cymru with Yr Amserau to make Baner ac Amserau Cymru, and through Y Faner he had a great influence on the political, social and religious life of Wales for many years.[[cite:pi-gee-dwb]]",
        "Gee stood with the tenant farmers. In the election of 1868 he sent a correspondent round Wales to expose landlords who turned out tenants for voting against them, and he pressed for the secret ballot, which came in 1872. In the tithe war he urged the farmers to refuse to pay, and in 1886 he founded the Welsh Land League to fight for their rights.[[cite:g48-ruthin-gee]]",
        "## A tenth for a Church not their own",
        "The tithe gave the Church a tenth of each year’s produce, paid at first in crops, wool and milk. The Tithe Commutation Act of 1836 turned it into a payment in money. It was demanded whether or not a farmer went to the parish church, though most Welsh farmers by then were Nonconformists who kept their own chapels from their own pockets. When farming fell into depression in the 1870s, many refused to pay, and in the 1880s the authorities made enforced sales of their goods to collect it.[[cite:b3l-pcw-tithe]]",
        "## Llangwm, Mochdre and Llanefydd",
        "Denbigh, the home of Thomas Gee, was the headquarters of the Welsh Land League, and the stand was strongest in Denbighshire. Crowds turned out against the sales at Llangwm in May 1887, at Mochdre in June 1887 and at Llanefydd in May 1888. After Llangwm thirty-one people were sent to court; at Mochdre eighty-four were hurt, thirty-five of them police. The people sang their own Caneuon y Degwm, the songs of the tithe, printed in 1887, and in 1888 troops were sent into the county and police camped at Llanfair Talhaearn.[[cite:b3l-pcw-tithe]] A list printed that summer named more than forty local men hurt at Mochdre on 16 June 1887: farmers, masons, a painter, a shoemaker, a builder, from Mochdre, Colwyn Bay, Llangwstenin, Llandrillo-yn-Rhos and Glan Conwy.[[cite:b3l-rhyl-tithe]]",
        "## The inquiry",
        "In July 1887 the Home Secretary sent Mr Bridge, an experienced police magistrate, to inquire on the spot into the disturbances at Mochdre and other places in north Wales. Tom Ellis, member for Merioneth, asked that a lay commissioner sit with him, and the Home Secretary promised a secretary ‘thoroughly conversant with the Welsh language’.[[cite:b3l-hansard-mochdre]] That secretary was Professor John Rhŷs of Oxford. At the hearing in Rhyl, Thomas Jones, a corn dealer of St Asaph, said that it was hard to make him support ‘a Church the doors of which he never darkened’. David Evans of Tygwyn said the bailiffs had come to his farm with sixty or seventy policemen, and that he would pay if he were given a fair reduction now that corn was so cheap. The chief constable of Flintshire told the court that in thirty years no duty had been so painful to him.[[cite:b3l-rhyl-tithe]]",
        "The farmers won their point. The Tithe Act of 1891 moved the payment from the tenant to the landlord, and the tithe war came to an end.[[cite:b3l-pcw-tithe]]",
        "## A cause for a new generation",
        "The farmers’ cause became the cause of a new generation of Welsh members of Parliament. When David Lloyd George was elected for Caernarfon Boroughs in 1890, at twenty-seven, his first causes were the disestablishment of the Church and the reform of the land.[[cite:pm-dlg-dwb,g21-lh-onthisday]] Tom Ellis, member for Merioneth, did much as a government whip from 1892 to win a royal commission on land in Wales and to bring forward measures for disestablishment.[[cite:pi-tell-dwb]]",
        "## Disestablishment",
        "Thomas Gee died at Denbigh on 28 September 1898, and huge crowds came to his funeral.[[cite:pi-gee-dwb,g48-ruthin-gee]] The Welsh Church Act became law on 18 September 1914, and because of the war it took effect on 31 March 1920. On that day the four old dioceses of Llandaff, St Davids, Bangor and St Asaph left the Church of England, and the Church in Wales became a province of its own, with its own archbishop.[[cite:g35-watkin-disestablishment]]",
    ],
    cy=[
        "Rhyfel y degwm oedd safiad ffermwyr Cymru, pobl y capel y rhan fwyaf ohonynt, yn erbyn talu degwm i Eglwys nad oedd yn eglwys iddynt hwy. Ei brif lais oedd Thomas Gee o Ddinbych, a anogodd y ffermwyr i wrthod talu ac a adroddodd bob anghyfiawnder yn ei bapur, Y Faner.[[cite:g48-ruthin-gee]]",
        "## Hen faich",
        "Roedd y degwm wedi pwyso’n hir ar ffermwyr bychain Cymru. Yn y blynyddoedd caled cyn helyntion Beca yn y 1840au roeddent yn dal i dalu rhenti uchel, degwm, trethi’r tlodion a thollau’r tyrpeg, er i’w cynhaeaf fethu ac i brisiau gwympo.[[cite:g41-pcw-rebecca]] Erbyn y 1860au roedd eglwysi anghydffurfiol Cymru, dan arweiniad gwŷr fel Thomas Gee a Henry Richard, yn ymgyrchu dros ddatgysylltu’r Eglwys.[[cite:g48-nlw-ymgyrchu-gee]]",
        "## Thomas Gee a’r Faner",
        "Ganed Thomas Gee yn Ninbych yn 1815, yn fab i argraffydd, a daeth yn bregethwr gyda’r Methodistiaid Calfinaidd yn ogystal ag yn argraffydd a chyhoeddwr. Yn 1859 unodd ei bapur newydd Baner Cymru â’r Amserau i wneud Baner ac Amserau Cymru, a thrwy’r Faner bu ganddo ddylanwad mawr ar fywyd gwleidyddol, cymdeithasol a chrefyddol Cymru am flynyddoedd lawer.[[cite:pi-gee-dwb]]",
        "Safai Gee gyda’r ffermwyr tenant. Yn etholiad 1868 anfonodd ohebydd o gwmpas Cymru i ddinoethi meistri tir a drôi denantiaid allan am bleidleisio yn eu herbyn, a phwysodd am y bleidlais gudd, a ddaeth yn 1872. Yn rhyfel y degwm anogodd y ffermwyr i wrthod talu, ac yn 1886 sefydlodd Gynghrair Tir Cymru i ymladd dros eu hawliau.[[cite:g48-ruthin-gee]]",
        "## Degfed ran i Eglwys nad oedd yn eiddo iddynt",
        "Rhoddai’r degwm ddegfed ran o gynnyrch pob blwyddyn i’r Eglwys, a delid ef ar y dechrau mewn cnydau, gwlân a llaeth. Trodd Deddf Cyfnewid y Degwm 1836 ef yn daliad mewn arian. Gofynnid amdano p’un a âi’r ffermwr i eglwys y plwyf ai peidio, er mai Anghydffurfwyr oedd y rhan fwyaf o ffermwyr Cymru erbyn hynny, yn cynnal eu capeli eu hunain o’u pocedi eu hunain. Pan aeth ffermio i ddirwasgiad yn y 1870au gwrthododd llawer dalu, ac yn y 1880au cynhaliodd yr awdurdodau arwerthiannau gorfodol ar eu heiddo i’w gasglu.[[cite:b3l-pcw-tithe]]",
        "## Llangwm, Mochdre a Llanefydd",
        "Dinbych, cartref Thomas Gee, oedd pencadlys Cynghrair Tir Cymru, ac yn Sir Ddinbych yr oedd y safiad ar ei gryfaf. Daeth torfeydd allan yn erbyn yr arwerthiannau yn Llangwm ym Mai 1887, ym Mochdre ym Mehefin 1887 ac yn Llanefydd ym Mai 1888. Wedi Llangwm anfonwyd un ar ddeg ar hugain o bobl gerbron llys; ym Mochdre anafwyd pedwar ar hugain a thrigain, pymtheg ar hugain ohonynt yn blismyn. Canai’r bobl eu Caneuon y Degwm eu hunain, a argraffwyd yn 1887, ac yn 1888 anfonwyd milwyr i’r sir a gwersyllodd yr heddlu yn Llanfair Talhaearn.[[cite:b3l-pcw-tithe]] Enwodd rhestr a argraffwyd yr haf hwnnw fwy na deugain o ddynion lleol a anafwyd ym Mochdre ar 16 Mehefin 1887: ffermwyr, seiri maen, paentiwr, crydd, adeiladydd, o Fochdre, Bae Colwyn, Llangwstenin, Llandrillo-yn-Rhos a Glan Conwy.[[cite:b3l-rhyl-tithe]]",
        "## Yr ymchwiliad",
        "Ym mis Gorffennaf 1887 anfonodd yr Ysgrifennydd Cartref Mr Bridge, ynad heddlu profiadol, i holi yn y fan a’r lle am yr helyntion ym Mochdre a mannau eraill yng Ngogledd Cymru. Gofynnodd Tom Ellis, aelod Meirionnydd, am gomisiynydd lleyg i eistedd gydag ef, ac addawodd yr Ysgrifennydd Cartref ysgrifennydd a fedrai’r Gymraeg yn drwyadl.[[cite:b3l-hansard-mochdre]] Yr ysgrifennydd hwnnw oedd yr Athro John Rhŷs o Rydychen. Yn y gwrandawiad yn y Rhyl dywedodd Thomas Jones, masnachwr ŷd o Lanelwy, ei bod yn galed ei orfodi i gynnal Eglwys na thywyllodd ei drws erioed. Dywedodd David Evans o Dygwyn fod y beilïaid wedi dod i’w fferm gyda thrigain neu ddeg a thrigain o heddlu, ac y talai pe câi ostyngiad teg, a’r ŷd mor rhad. Dywedodd prif gwnstabl Sir y Fflint wrth y llys na fu unrhyw ddyletswydd mor boenus iddo mewn deng mlynedd ar hugain.[[cite:b3l-rhyl-tithe]]",
        "Enillodd y ffermwyr eu pwynt. Symudodd Deddf y Degwm 1891 y taliad oddi ar y tenant i’r meistr tir, a daeth rhyfel y degwm i ben.[[cite:b3l-pcw-tithe]]",
        "## Achos i genhedlaeth newydd",
        "Daeth achos y ffermwyr yn achos cenhedlaeth newydd o aelodau seneddol Cymreig. Pan etholwyd David Lloyd George dros Fwrdeistrefi Caernarfon yn 1890, yn saith ar hugain oed, ei achosion cyntaf oedd datgysylltu’r Eglwys a diwygio’r tir.[[cite:pm-dlg-dwb,g21-lh-onthisday]] Gwnaeth Tom Ellis, aelod Meirionnydd, lawer fel chwip y llywodraeth o 1892 i ennill comisiwn brenhinol ar y tir yng Nghymru ac i ddwyn mesurau datgysylltu ymlaen.[[cite:pi-tell-dwb]]",
        "## Datgysylltu",
        "Bu farw Thomas Gee yn Ninbych ar 28 Medi 1898, a daeth torfeydd enfawr i’w angladd.[[cite:pi-gee-dwb,g48-ruthin-gee]] Daeth Deddf yr Eglwys yng Nghymru yn gyfraith ar 18 Medi 1914, ac oherwydd y rhyfel daeth i rym ar 31 Mawrth 1920. Y diwrnod hwnnw gadawodd pedair hen esgobaeth Llandaf, Tyddewi, Bangor a Llanelwy Eglwys Loegr, a daeth yr Eglwys yng Nghymru yn dalaith ei hun, gyda’i harchesgob ei hun.[[cite:g35-watkin-disestablishment]]",
    ],
)

# ---------------------------------------------------------------- Isandlwana, 1879
LONG["isandlwana1879"] = dict(
    people=[],
    refs=REFS,
    en=[
        "On 22 January 1879 the camp of the British column at Isandlwana, in Zululand, was overrun by the Zulu army. Among those who fell were the men of the 24th Regiment of Foot, the regiment whose home depot was at Brecon. That same afternoon men of the same regiment held the mission station at Rorke’s Drift.[[cite:bt2-24th-records,bt2-chard]]",
        "## The regiment of Brecon",
        "When the army was reorganised, on 1 April 1873, the 24th was given a district ‘embracing the counties of Cardigan, Radnor, Brecon, and Monmouth, with a brigade depot at Brecon’.[[cite:bt2-24th-records]]",
        "## The camp below the hill",
        "In January 1879 the 24th marched with No. 3 Column into Zululand. From Rorke’s Drift on the Buffalo River the column went on to Isandlwana Hill, ‘a distance of about nine miles’, and made its camp below the hill.[[cite:bt2-24th-records]] On the morning of 22 January the camp was overwhelmed.[[cite:bt2-24th-records]]",
        "## The morning of 22 January",
        "At four in the morning, on a very dark night, six companies of the 2nd Battalion marched out of the camp with Lord Chelmsford to seek the Zulu army. Left behind were G Company of the 2nd Battalion under Lieutenant Pope, the 1st Battalion, and the colours of the 2nd Battalion.[[cite:b3l-24th-isandhlwana]] Half the force stayed in camp under Lieutenant-Colonel Henry Pulleine of the 1/24th. At five past eight he sent his message to the general: ‘Report just come in that Zulus are advancing in force from the left front of the camp.’ It reached the staff at half past nine.[[cite:b3l-pcw-pulleine]]",
        "## The stand of the 24th",
        "Near noon firing broke out on the heights to the north. The companies of Cavaye, Mostyn and Younghusband held the left, while Wardell’s, Porteous’s and Pope’s faced east in front of the tents. Asked to send tents and supplies on to the general, Pulleine answered: ‘Heavy firing to the left of our camp. Cannot move at present.’[[cite:b3l-24th-isandhlwana]] The Zulu army that came on against the camp was some twenty-five thousand strong.[[cite:b3l-pcw-pulleine]]",
        "By one o’clock the men of the 24th were outnumbered six to one and their ammunition was running out. Younghusband’s company reached a ledge of the hill, and they were found there together, their captain among them. Pope’s company stood until the last cartridge was spent. Behind the officers’ tents seventy men lay together, and Colour-Sergeant Wolf was found among twenty of his men. Where the dead were found, the regiment’s history says, they showed the same thing every time: groups of men fighting back to back until the last cartridge was spent. Zulu witnesses said after the war: ‘At first we could make no way against the soldiers, but suddenly they ceased to fire.’ By one account the last man alive in the camp was a drummer of the 24th.[[cite:b3l-24th-isandhlwana]]",
        "## The colour",
        "Lieutenants Melvill and Coghill rode for the Buffalo River with the colour of their battalion. They crossed it, but lost the colour in the river that they had striven so hard to save, and gave their lives on the Natal bank.[[cite:b3l-24th-isandhlwana]] Of some seventeen hundred men in the camp, about eight hundred and fifty were killed; the 24th lost 596 men that day.[[cite:b3l-pcw-pulleine]] A brass side drum of the 1st Battalion, found on the field by a burial party, is kept in the regimental museum at Brecon. No drummer survived.[[cite:b3l-pcw-drum]]",
        "## Rorke’s Drift",
        "At about a quarter past three that afternoon two men came riding hard from Zululand to Rorke’s Drift with the news of Isandlwana, and a note from the column ordered the little garrison to strengthen the post and ‘hold at all cost’.[[cite:bt2-chard]] Some sixty men of the 2nd Battalion of the 24th under Lieutenant Bromhead, with a few others under Lieutenant Chard, held it for twelve hours against some three thousand Zulus. Lord Chelmsford called it ‘the most gallant resistance I have ever heard of’.[[cite:bt2-chard]] Seven men of the 24th won the Victoria Cross there.[[cite:bt2-gazette-vc]] The defence has its own page.",
        "## The South Wales Borderers",
        "On 1 July 1881 the 24th took the name of the South Wales Borderers.[[cite:bt2-gazette-1881]] The men who fell at Isandlwana are remembered with the regiment at Brecon.",
    ],
    cy=[
        "Ar 22 Ionawr 1879 goresgynnwyd gwersyll colofn Prydain yn Isandlwana, yn Zululand, gan fyddin y Zulu. Ymhlith y rhai a syrthiodd roedd gwŷr y 24ain Gatrawd Droed, y gatrawd a’i chanolfan gartref yn Aberhonddu. Y prynhawn hwnnw daliodd gwŷr o’r un gatrawd yr orsaf genhadol yn Rorke’s Drift.[[cite:bt2-24th-records,bt2-chard]]",
        "## Catrawd Aberhonddu",
        "Pan ad-drefnwyd y fyddin, ar 1 Ebrill 1873, rhoddwyd i’r 24ain ardal yn cynnwys siroedd Aberteifi, Maesyfed, Brycheiniog a Mynwy, a chanolfan frigâd yn Aberhonddu.[[cite:bt2-24th-records]]",
        "## Y gwersyll dan y bryn",
        "Yn Ionawr 1879 gorymdeithiodd y 24ain gyda Cholofn Rhif 3 i mewn i Zululand. O Rorke’s Drift ar afon Buffalo aeth y golofn ymlaen i fryn Isandlwana, tua naw milltir i ffwrdd, a chodi ei gwersyll dan y bryn.[[cite:bt2-24th-records]] Fore 22 Ionawr goresgynnwyd y gwersyll.[[cite:bt2-24th-records]]",
        "## Bore 22 Ionawr",
        "Am bedwar y bore, a’r nos yn dywyll iawn, gorymdeithiodd chwe chwmni o’r 2il Fataliwn allan o’r gwersyll gyda’r Arglwydd Chelmsford i chwilio am fyddin y Zulu. Gadawyd ar ôl Cwmni G o’r 2il Fataliwn dan yr Is-gapten Pope, y 1af Fataliwn, a lliwiau’r 2il Fataliwn.[[cite:b3l-24th-isandhlwana]] Arhosodd hanner y llu yn y gwersyll dan yr Is-gyrnol Henry Pulleine o’r 1/24ain. Am bum munud wedi wyth anfonodd ei neges at y cadfridog: ‘Newydd ddod mae adroddiad fod y Zulu yn dod ymlaen yn gryf o flaen chwith y gwersyll.’ Cyrhaeddodd y staff am hanner awr wedi naw.[[cite:b3l-pcw-pulleine]]",
        "## Safiad y 24ain",
        "Tua chanol dydd dechreuodd saethu ar y bryniau i’r gogledd. Daliai cwmnïau Cavaye, Mostyn a Younghusband y chwith, tra wynebai rhai Wardell, Porteous a Pope y dwyrain o flaen y pebyll. Pan ofynnwyd iddo anfon pebyll a chyflenwadau ymlaen at y cadfridog, atebodd Pulleine: ‘Saethu trwm i’r chwith o’n gwersyll. Methu symud ar hyn o bryd.’[[cite:b3l-24th-isandhlwana]] Roedd byddin y Zulu a ddaeth yn erbyn y gwersyll tua phum mil ar hugain o gryfder.[[cite:b3l-pcw-pulleine]]",
        "Erbyn un o’r gloch roedd gwŷr y 24ain chwe gwaith yn llai na’r gelyn ac roedd eu ffrwydron yn darfod. Cyrhaeddodd cwmni Younghusband silff ar y bryn, a chafwyd hwy yno gyda’i gilydd, eu capten yn eu plith. Safodd cwmni Pope nes darfod y getrisen olaf. Y tu ôl i bebyll y swyddogion gorweddai saith deg o wŷr gyda’i gilydd, a chafwyd Colour-Sergeant Wolf ymhlith ugain o’i wŷr. Adroddai’r meirw, medd hanes y gatrawd, yr un hanes bob tro: mintai o wŷr yn ymladd gefn wrth gefn hyd y diwedd. Dywedodd tystion Zulu wedi’r rhyfel: ‘Ar y dechrau ni allem wneud dim yn erbyn y milwyr, ond yn sydyn peidiasant â thanio.’ Yn ôl un hanes, drymiwr o’r 24ain oedd yr olaf yn fyw yn y gwersyll.[[cite:b3l-24th-isandhlwana]]",
        "## Y lliw",
        "Marchogodd yr Is-gapteiniaid Melvill a Coghill am afon Buffalo gyda lliw eu bataliwn. Croesasant hi, ond collasant yn yr afon y lliw y buont yn ymdrechu mor galed i’w achub, a rhoesant eu bywydau ar lan Natal.[[cite:b3l-24th-isandhlwana]] O tua 1,700 o wŷr yn y gwersyll, lladdwyd tua wyth gant a hanner; collodd y 24ain 596 o wŷr y diwrnod hwnnw.[[cite:b3l-pcw-pulleine]] Cedwir drwm ochr pres o’r 1af Fataliwn, a gafwyd ar y maes gan fintai gladdu, yn amgueddfa’r gatrawd yn Aberhonddu. Ni oroesodd yr un drymiwr.[[cite:b3l-pcw-drum]]",
        "## Rorke’s Drift",
        "Tua chwarter wedi tri y prynhawn hwnnw daeth dau ddyn ar garlam o Zululand i Rorke’s Drift gyda’r newydd am Isandlwana, a gorchmynnodd neges o’r golofn i’r garsiwn bychan gryfhau’r safle a’i ddal ar bob cost.[[cite:bt2-chard]] Daliodd tua thrigain o wŷr 2il Fataliwn y 24ain dan yr Is-gapten Bromhead, gydag ychydig eraill dan yr Is-gapten Chard, y safle am ddeuddeg awr yn erbyn tua thair mil o Zulu. Galwodd yr Arglwydd Chelmsford ef y gwrthsafiad dewraf a glywodd erioed.[[cite:bt2-chard]] Enillodd saith o wŷr y 24ain Groes Victoria yno.[[cite:bt2-gazette-vc]] Mae gan yr amddiffyn ei dudalen ei hun.",
        "## Cyffinwyr De Cymru",
        "Ar 1 Gorffennaf 1881 cymerodd y 24ain yr enw Cyffinwyr De Cymru.[[cite:bt2-gazette-1881]] Cofir y gwŷr a syrthiodd yn Isandlwana gyda’r gatrawd yn Aberhonddu.",
    ],
)
