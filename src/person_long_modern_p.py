"""The fuller pages of two Welsh bands of the Modern age: the Manic Street Preachers of Blackwood and Stereophonics of
Cwmaman. Each is a 10-minute read. Every source in CITES (prefix mu4-) was opened and read on 1 December 2026; chips from
other files (f12a-, g60-, g67-, f15b-, t3c-, f7c-) are shared across the site and were checked against their notes.
House rules as in EDITORIAL.md: nothing negative about the people of Welsh history; Richey Edwards and Stuart Cable are
written of with honour only; Cymraeg for the language and the Cymry for the people; English place names on English pages.
"""
from person_long_common import src

CITES = {}
LONG = {}
ROWS = {}

# ================================================================ sources: Manic Street Preachers
CITES["mu4-occ-30facts"] = src("Official Charts, 2022", "Official Charts, 2022",
    "Manic Street Preachers: 30 Interesting Facts You (Probably) Didn’t Know (February 2022)",
    "Official Charts Company", "Official Charts Company",
    "Written for the 30th anniversary of Generation Terrorists: the band formed in Blackwood in 1986, cousins James Dean "
    "Bradfield and Sean Moore with Nicky Wire, joined by Richey Edwards in 1988; Suicide Alley was pressed in 300 copies and "
    "made Single of the Week in the NME; Motown Junk, on Heavenly in 1991, was their first chart entry, at Number 94; "
    "Generation Terrorists came out on 10 February 1992; Everything Must Go sold 1.07 million and won Best British Album "
    "and Group at the 1997 Brit Awards; A Design for Life reached Number 2 in 1996 and James said it ‘saved the band’; This "
    "Is My Truth Tell Me Yours was their first Number 1 album, and If You Tolerate This Your Children Will Be Next their first "
    "Number 1 single that September, beating Steps; The Ultra Vivid Lament went to Number 1 in 2021, ‘back at Number 1 "
    "after 23 years’; in 1999 they were the first band to win Best British Band and Album twice; The Masses Against the "
    "Classes was a second Number 1 single though deleted on the day of release; in 2001 they were the first popular Western "
    "rock band to play in Cuba, at the Karl Marx Theater, and met Fidel Castro; James and Nicky wrote The Girl from Tiger "
    "Bay for Shirley Bassey’s 2009 album and the band wrote Kylie Minogue’s Some Kind of Bliss (1997); Journal for Plague "
    "Lovers (2009) used Richey’s lyrics, ‘as close to him being in the room again as possible’; 41 Top 75 singles, 15 in "
    "the Top 10, and 18 Top 75 albums.",
    "Wedi’i ysgrifennu ar gyfer pen-blwydd Generation Terrorists yn 30: ffurfiwyd y band yn y Coed-duon yn 1986, y cefndryd "
    "James Dean Bradfield a Sean Moore gyda Nicky Wire, ac ymunodd Richey Edwards yn 1988; gwasgwyd 300 copi o Suicide Alley "
    "a’i gwnaeth yn Sengl yr Wythnos yn yr NME; Motown Junk, ar Heavenly yn 1991, oedd eu cân gyntaf yn y siartiau, yn Rhif "
    "94; daeth Generation Terrorists allan ar 10 Chwefror 1992; gwerthodd Everything Must Go 1.07 miliwn ac enillodd y "
    "Grŵp a’r Albwm Prydeinig Gorau yng Ngwobrau Brit 1997; cyrhaeddodd A Design for Life Rif 2 yn 1996 a dywedodd James "
    "iddi ‘achub y band’; This Is My Truth Tell Me Yours oedd eu halbwm Rhif 1 cyntaf, ac If You Tolerate This Your Children "
    "Will Be Next eu sengl Rhif 1 gyntaf y mis Medi hwnnw, gan guro Steps; aeth The Ultra Vivid Lament i Rif 1 yn 2021, "
    "‘yn ôl yn Rhif 1 wedi 23 mlynedd’; yn 1999 hwy oedd y band cyntaf i ennill y Band a’r Albwm Prydeinig Gorau ddwywaith; "
    "bu The Masses Against the Classes yn ail sengl Rhif 1 er ei dileu ar ddiwrnod ei rhyddhau; yn 2001 hwy oedd y band roc "
    "poblogaidd Gorllewinol cyntaf i chwarae yng Nghiwba, yn Theatr Karl Marx, a chwrdd â Fidel Castro; ysgrifennodd James "
    "a Nicky The Girl from Tiger Bay ar gyfer albwm Shirley Bassey yn 2009 ac ysgrifennodd y band Some Kind of Bliss i Kylie "
    "Minogue (1997); defnyddiodd Journal for Plague Lovers (2009) eiriau Richey, ‘mor agos ag y gallai fod at ei gael yn yr "
    "ystafell eto’; 41 sengl yn y 75 Uchaf, 15 yn y 10 Uchaf, a 18 albwm yn y 75 Uchaf.",
    url="https://officialcharts.com/chart-news/manic-street-preachers-30-interesting-facts-you-probably-didnt-know__35196")
CITES["mu4-occ-top10"] = src("Official Charts, 2021", "Official Charts, 2021",
    "Manic Street Preachers’ Official Top 10 biggest albums revealed (10 September 2021)", "Official Charts Company",
    "Official Charts Company",
    "Formed in Blackwood in the South Wales Valleys in 1986, the band were a core part of Cool Cymru; two UK Number 1 singles, "
    "If You Tolerate This Your Children Will Be Next and The Masses Against the Classes; The Ultra Vivid Lament, their "
    "fourteenth album, released on 10 September 2021; This Is My Truth Tell Me Yours was the first album with all the lyrics "
    "by Nicky Wire; Everything Must Go is their most successful album in the UK, with chart sales of more than 1.12 million, "
    "nominated for the 1996 Mercury Prize and winner of Best British Album and Best British Group at the 1997 Brit Awards; "
    "Forever Delayed is their most-streamed album.",
    "Wedi’u ffurfio yn y Coed-duon yng Nghymoedd y De yn 1986, roedd y band yn rhan graidd o Cŵl Cymru; dwy sengl Rhif 1 yn "
    "y DU, If You Tolerate This Your Children Will Be Next a The Masses Against the Classes; rhyddhawyd The Ultra Vivid "
    "Lament, eu pedwerydd albwm ar ddeg, ar 10 Medi 2021; This Is My Truth Tell Me Yours oedd yr albwm cyntaf â’r holl eiriau "
    "gan Nicky Wire; Everything Must Go yw eu halbwm mwyaf llwyddiannus yn y DU, â gwerthiant siart o fwy na 1.12 miliwn, a "
    "enwebwyd am Wobr Mercury 1996 ac a enillodd yr Albwm a’r Grŵp Prydeinig Gorau yng Ngwobrau Brit 1997; Forever Delayed yw "
    "eu halbwm a ffrydiwyd fwyaf.",
    url="https://officialcharts.com/chart-news/manic-street-preachers-official-top-10-biggest-albums-revealed__33965")
CITES["mu4-bbc-nicky"] = src("BBC Wales Music", "BBC Cymru Cerddoriaeth", "Manic Street Preachers – Nicky Wire",
    "BBC Wales Music", "BBC Cymru Cerddoriaeth",
    "Born in Blackwood and brought up a short walk from Richey Edwards, Nicky was a gifted footballer who had a trial at "
    "Arsenal, and a great reader of Larkin and Shakespeare; his politics were shaped by an area still marked by the miners’ "
    "strike, and the handwritten poems of his elder brother Patrick Jones about post-industrial Wales inspired his early "
    "lyrics; by 1996 live shows saw him play with a Welsh flag draped over his amplifier, and on Ready for Drowning (1998) he "
    "paid tribute to Welsh heroes like Dylan Thomas and Richard Burton; his favourite journey was ‘coming home over the "
    "Severn Bridge’; he lives in Blackwood and said ‘I’d be happy if I never left Wales again’.",
    "Ganed Nicky yn y Coed-duon a’i fagu dafliad carreg oddi wrth Richey Edwards; roedd yn bêl-droediwr dawnus a gafodd brawf "
    "gydag Arsenal, ac yn ddarllenwr mawr ar Larkin a Shakespeare; lluniwyd ei wleidyddiaeth gan ardal a ddaliai ôl streic y "
    "glowyr, ac ysbrydolwyd ei eiriau cynnar gan gerddi llawysgrif ei frawd hŷn Patrick Jones am Gymru wedi’r diwydiant; erbyn "
    "1996 chwaraeai ar lwyfan â baner Cymru dros ei amp, ac ar Ready for Drowning (1998) talodd deyrnged i arwyr Cymreig fel "
    "Dylan Thomas a Richard Burton; ei hoff daith oedd ‘dod adref dros Bont Hafren’; mae’n byw yn y Coed-duon a dywedodd y "
    "byddai’n hapus pe na bai byth yn gadael Cymru eto.",
    url="https://www.bbc.co.uk/wales/music/sites/manic-street-preachers/pages/nicky.shtml")
CITES["mu4-bbc-sean"] = src("BBC Wales Music", "BBC Cymru Cerddoriaeth", "Manic Street Preachers – Sean Moore",
    "BBC Wales Music", "BBC Cymru Cerddoriaeth",
    "Sean grew up with his cousin James in the Bradfield household, where they shared books, records and a bunk bed and "
    "bought their first guitars on the same day; classically trained, he is the youngest trumpet player ever to play in the "
    "South Wales jazz orchestra, and as a boy he played on marches of the National Union of Mineworkers; in the early days his "
    "civil service wage kept the band going, Richey saying ‘He funded us, basically… He’s more dedicated than any of us’.",
    "Tyfodd Sean gyda’i gefnder James ar aelwyd y Bradfields, lle rhannent lyfrau, recordiau a gwely bync a phrynu eu gitarau "
    "cyntaf ar yr un diwrnod; wedi’i hyfforddi’n glasurol, ef yw’r trwmpedwr ieuengaf erioed i chwarae yng ngherddorfa jazz De "
    "Cymru, ac yn fachgen chwaraeai ar orymdeithiau Undeb Cenedlaethol y Glowyr; yn y dyddiau cynnar ei gyflog yn y gwasanaeth "
    "sifil a gadwodd y band i fynd, a dywedodd Richey mai ef a’u hariannodd ac mai ef oedd y mwyaf ymroddedig ohonynt i gyd.",
    url="https://www.bbc.co.uk/wales/music/sites/manic-street-preachers/pages/sean.shtml")
CITES["mu4-bbc-james"] = src("BBC Wales Music", "BBC Cymru Cerddoriaeth", "Manic Street Preachers – James Dean Bradfield",
    "BBC Wales Music", "BBC Cymru Cerddoriaeth",
    "James was born in Newport, the only child of Monty and Sue Bradfield, his father a carpenter and trade unionist; the "
    "family moved to a terraced house in Pontllanfraith, where he shared a bunk bed with his cousin Sean; a reader of "
    "Kerouac, Sartre and Emily Dickinson, he taught himself the guitar by playing along to the Rolling Stones; the musical "
    "force of the band, he writes the music, which he works out with Sean in the studio, while Nicky writes the words.",
    "Ganed James yng Nghasnewydd, unig blentyn Monty a Sue Bradfield, a’i dad yn saer ac yn undebwr llafur; symudodd y teulu i "
    "dŷ teras ym Mhontllan-fraith, lle rhannai wely bync â’i gefnder Sean; yn ddarllenwr Kerouac, Sartre ac Emily Dickinson, "
    "dysgodd ei hun i ganu’r gitâr drwy chwarae gyda’r Rolling Stones; ef yw grym cerddorol y band, yn ysgrifennu’r gerddoriaeth "
    "y mae’n ei gweithio gyda Sean yn y stiwdio, tra bo Nicky’n ysgrifennu’r geiriau.",
    url="https://www.bbc.co.uk/wales/music/sites/manic-street-preachers/pages/james.shtml")
CITES["mu4-nation-millennium"] = src("Nation.Cymru, 2024", "Nation.Cymru, 2024",
    "Leaving the 20th Century: remembering Manic Millennium 25 years on (31 December 2024)",
    "Neil Collins, extract from International Velvet: How Wales Conquered the ’90s Charts (Calon), in Nation.Cymru",
    "Neil Collins, detholiad o International Velvet: How Wales Conquered the ’90s Charts (Calon), yn Nation.Cymru",
    "On 31 December 1999 the Manics played to 57,000 at the Millennium Stadium, the first non-rugby event at the new national "
    "stadium; with the roof shut it was the largest indoor gig in Europe, tickets were £30 and it was Britain’s fastest-selling "
    "millennium event; the night opened with Patrick Jones’s The Guerilla Tapestry read by young Welsh actors including Ioan "
    "Gruffudd, Matthew Rhys, Andrew Howard and Rakie Ayola, then Shack, Feeder and Super Furry Animals; NME wrote that ‘The red "
    "dragons are, of course, everywhere… everyone’s invited’; the BBC carried it to a global audience of 2 billion, and James "
    "called Cardiff ‘the most beautiful place on earth… tonight at least’; The Masses Against the Classes, released on 10 "
    "January 2000, was the first new entry at Number 1 of the millennium, deleted on the day after 35,000 sales; the band met "
    "Fidel Castro in February 2001.",
    "Ar 31 Rhagfyr 1999 chwaraeodd y Manics i 57,000 yn Stadiwm y Mileniwm, y digwyddiad cyntaf heblaw rygbi yn y stadiwm "
    "genedlaethol newydd; â’r to ar gau dyma’r gig dan do mwyaf yn Ewrop, £30 oedd y tocynnau a dyma ddigwyddiad milflwyddol "
    "cyflymaf ei werthiant ym Mhrydain; agorwyd y noson â The Guerilla Tapestry gan Patrick Jones, a ddarllenwyd gan actorion "
    "ifanc o Gymru gan gynnwys Ioan Gruffudd, Matthew Rhys, Andrew Howard a Rakie Ayola, yna Shack, Feeder a Super Furry "
    "Animals; ysgrifennodd yr NME fod y dreigiau coch ym mhobman a bod pawb yn cael dod; darlledodd y BBC y noson i "
    "gynulleidfa fyd-eang o 2 biliwn, a galwodd James Gaerdydd ‘the most beautiful place on earth… tonight at least’; The "
    "Masses Against the Classes, a ryddhawyd ar 10 Ionawr 2000, oedd y cofnod newydd cyntaf yn Rhif 1 yn y mileniwm, a’i "
    "dileu ar y diwrnod wedi gwerthu 35,000; cwrddodd y band â Fidel Castro ym mis Chwefror 2001.",
    url="https://nation.cymru/culture/leaving-the-20th-century-remembering-manic-millennium-25-years-on")
CITES["mu4-irish-cuba"] = src("The Irish Times, 2001", "The Irish Times, 2001",
    "Preachers’ concert helps convert Castro to rock (February 2001)", "Brian Boyd, The Irish Times",
    "Brian Boyd, The Irish Times",
    "Fidel Castro led the standing ovation when the Manic Street Preachers played Havana’s Karl Marx Theatre, and invited the "
    "band to a private dinner the next day; James Dean Bradfield: ‘It was the most wonderful night of our career’; the show in "
    "the 6,000-seat theatre sold out; the band premiered the songs of their new album Know Your Enemy there and played "
    "Paul Robeson, a tribute to the singer; Cuban radio had played their songs for weeks before the concert.",
    "Arweiniodd Fidel Castro y gymeradwyaeth ar eu traed pan chwaraeodd y Manic Street Preachers Theatr Karl Marx yn Havana, "
    "a gwahoddodd y band i ginio preifat drannoeth; James Dean Bradfield: ‘Dyna noson fwyaf rhyfeddol ein gyrfa’; gwerthwyd "
    "pob tocyn yn y theatr 6,000 sedd; cyflwynodd y band ganeuon eu halbwm newydd Know Your Enemy yno am y tro cyntaf a "
    "chanu Paul Robeson, teyrnged i’r canwr; bu radio Ciwba’n chwarae eu caneuon am wythnosau cyn y cyngerdd.",
    url="https://www.irishtimes.com/news/preachers-concert-helps-convert-castro-to-rock-1.282291")
CITES["mu4-cvm-robeson"] = src("Cynon Valley Museum, 2021", "Amgueddfa Cwm Cynon, 2021",
    "The connection between Paul Robeson, the Cwmbach Male Choir, and the South Wales NUM (6 October 2021)",
    "Cynon Valley Museum", "Amgueddfa Cwm Cynon",
    "The writer first came to Paul Robeson through the Manic Street Preachers’ 2001 single from Know Your Enemy; when the "
    "American state took Robeson’s passport in the Cold War, the Welsh miners reached out to him as he had reached out to "
    "them, and it was this that the Manics told in Let Robeson Sing; each year from 1950 to 1957 the Miners’ Eisteddfod at "
    "Porthcawl invited him, and in 1957 he sang to it by the new transatlantic telephone cable.",
    "Daeth yr awdur at Paul Robeson gyntaf drwy sengl y Manic Street Preachers o Know Your Enemy yn 2001; pan gymerodd "
    "gwladwriaeth America basbort Robeson yn y Rhyfel Oer, estynnodd glowyr Cymru law ato fel yr estynnodd ef law atynt hwy, a "
    "dyma a adroddodd y Manics yn Let Robeson Sing; bob blwyddyn o 1950 i 1957 gwahoddodd Eisteddfod y Glowyr ym Mhorthcawl "
    "ef, ac yn 1957 canodd iddi drwy’r cebl ffôn newydd dros yr Iwerydd.",
    url="https://cynonvalleymuseum.wales/?p=4913")
CITES["mu4-ct-drowning"] = src("Cornish Times, 2023", "Cornish Times, 2023",
    "NCB Radio: An ode to Capel Celyn, the drowned village (10 October 2023)", "Cornish Times", "Cornish Times",
    "A look back at Ready for Drowning, from the 1998 album This Is My Truth Tell Me Yours: the fate of Capel Celyn, the "
    "village in the Tryweryn valley drowned in 1965 for a reservoir, is the subject of the song, which also samples John Hurt "
    "in the 1984 film of Orwell’s Nineteen Eighty-Four; almost every Welsh MP voted against the scheme.",
    "Golwg yn ôl ar Ready for Drowning, o albwm 1998 This Is My Truth Tell Me Yours: tynged Capel Celyn, y pentref yng Nghwm "
    "Tryweryn a foddwyd yn 1965 i greu cronfa ddŵr, yw testun y gân, sydd hefyd yn defnyddio llais John Hurt yn ffilm 1984 o "
    "Nineteen Eighty-Four gan Orwell; pleidleisiodd bron bob AS o Gymru yn erbyn y cynllun.",
    url="https://www.cornish-times.co.uk/news/ncb-radio-an-ode-to-capel-celyn-the-drowned-village-643310")
CITES["mu4-nation-spain"] = src("Nation.Cymru, 2021", "Nation.Cymru, 2021",
    "How a Basque refugee football team overcame tragedy to take Wales by storm (21 November 2021)",
    "Christopher Evans, Nation.Cymru", "Christopher Evans, Nation.Cymru",
    "In 1998 the Manic Street Preachers had their first number one single with a song inspired by the Spanish Civil War; its "
    "title came from a Spanish Republican poster, and its theme was influenced by the nearly 200 Welsh volunteers, most of "
    "them from the South Wales coalfield, who went to Spain with the International Brigades; 35 did not come home.",
    "Yn 1998 cafodd y Manic Street Preachers eu sengl rhif un gyntaf â chân a ysbrydolwyd gan Ryfel Cartref Sbaen; daeth ei "
    "theitl o boster Gweriniaethol o Sbaen, a dylanwadwyd ar ei thema gan y bron i 200 o wirfoddolwyr o Gymru, y rhan fwyaf o "
    "faes glo’r De, a aeth i Sbaen gyda’r Brigadau Rhyngwladol; ni ddaeth 35 adref.",
    url="https://nation.cymru/sport/how-a-basque-refugee-football-team-overcame-tragedy-to-take-wales-by-storm")
CITES["mu4-bbc-together"] = src("BBC News, 2016", "BBC News, 2016", "Together Stronger: Manics’ unveil Wales Euro 2016 anthem (May 2016)",
    "BBC News", "BBC News",
    "Fans heard the Manic Street Preachers’ official anthem for Wales at Euro 2016 for the first time; Together Stronger "
    "(C’mon Wales) celebrates the team reaching a major championship for the first time in more than 50 years; all profits "
    "went to the Princes Gate Trust and Tenovus Cancer Care; the Wales manager Chris Coleman called it ‘fantastic’ to work "
    "with ‘such an iconic Welsh band’.",
    "Clywodd y cefnogwyr anthem swyddogol y Manic Street Preachers i Gymru yn Ewro 2016 am y tro cyntaf; mae Together "
    "Stronger (C’mon Wales) yn dathlu’r tîm yn cyrraedd pencampwriaeth fawr am y tro cyntaf ers mwy na 50 mlynedd; aeth yr "
    "holl elw i Ymddiriedolaeth Princes Gate a Tenovus Cancer Care; dywedodd rheolwr Cymru, Chris Coleman, ei bod yn ‘wych’ "
    "cael gweithio gyda ‘band mor eiconig o Gymru’.",
    url="https://www.bbc.com/news/uk-wales-36273371")
CITES["mu4-nation-critical"] = src("Nation.Cymru, 2025", "Nation.Cymru, 2025",
    "Manic Street Preachers lose out to Sabrina Carpenter in number one album race (21 February 2025)", "Nation.Cymru",
    "Nation.Cymru",
    "Critical Thinking, the band’s fifteenth studio album in a career of 34 years, led the midweek chart and was the week’s "
    "highest new entry, at number two, and it went to number one on the Official Vinyl Albums Chart; the band’s earlier "
    "number one albums were This Is My Truth Tell Me Yours (1998) and The Ultra Vivid Lament (2021).",
    "Arweiniodd Critical Thinking, pymthegfed albwm stiwdio’r band mewn gyrfa o 34 mlynedd, siart canol yr wythnos a hi "
    "oedd y cofnod newydd uchaf yr wythnos, yn rhif dau, ac aeth i rif un yn Siart Albymau Feinyl Swyddogol; albymau rhif un "
    "cynharach y band oedd This Is My Truth Tell Me Yours (1998) a The Ultra Vivid Lament (2021).",
    url="https://nation.cymru/culture/manic-street-preachers-lose-out-to-sabrina-carpenter-in-number-one-album-race")

# ================================================================ sources: Stereophonics
CITES["mu4-bbc-rjones"] = src("BBC Wales Music", "BBC Cymru Cerddoriaeth", "Stereophonics – Richard Jones",
    "BBC Wales Music", "BBC Cymru Cerddoriaeth",
    "Like Kelly and Stuart, Richard was born in the old mining village of Cwmaman; eleven days older than Kelly and no "
    "relation, he met him at primary school, where they shared a love of AC/DC and went to a fancy-dress party as Angus and "
    "Malcolm Young; he chose the bass because everyone else in the village played guitar, bought a fretless copy and taught "
    "himself; Stuart remembered him arriving at his first practice with hair down to his waist and looking ‘ice cool’.",
    "Fel Kelly a Stuart, ganed Richard yn hen bentref glofaol Cwmaman; un diwrnod ar ddeg yn hŷn na Kelly a dim perthynas "
    "iddo, cwrddodd ag ef yn yr ysgol gynradd, lle rhannent gariad at AC/DC a mynd i barti gwisg ffansi fel Angus a Malcolm "
    "Young; dewisodd y bas am fod pawb arall yn y pentref yn canu’r gitâr, prynodd gopi heb farrau a dysgodd ei hun; cofiai "
    "Stuart ef yn cyrraedd ei ymarfer cyntaf â gwallt hyd ei ganol ac yn edrych yn cŵl dros ben.",
    url="https://www.bbc.co.uk/wales/music/sites/stereophonics/pages/richard_jones.shtml")
CITES["mu4-bbc-cable"] = src("BBC Wales Music", "BBC Cymru Cerddoriaeth", "Stereophonics – Stuart Cable",
    "BBC Wales Music", "BBC Cymru Cerddoriaeth",
    "The joker of the band, the man with the big personality, Stuart was born in Cwmaman and grew up in the same street as "
    "Kelly Jones; the two began playing in bands in their early teens in the working men’s clubs; it was Stuart who coined "
    "the name Stereophonics, from the marking on his antique radio set; The Times said that his drumming breathed life into "
    "the songs; he hosted Cable TV, a chat show for BBC Wales, and presented Saturday Night Cable in 2010; his home was near "
    "Aberdare, and in June 2010 he died at his house in Llwydcoed in the Cynon Valley.",
    "Cellweiriwr y band, y dyn â’r bersonoliaeth fawr, ganed Stuart yng Nghwmaman a’i fagu yn yr un stryd â Kelly Jones; "
    "dechreuodd y ddau chwarae mewn bandiau yn eu harddegau cynnar yng nghlybiau’r gweithwyr; Stuart a fathodd yr enw "
    "Stereophonics, o’r marc ar ei hen set radio; dywedodd The Times fod ei ddrymio’n rhoi bywyd yn y caneuon; cyflwynodd "
    "Cable TV, sioe sgwrsio i BBC Cymru, a Saturday Night Cable yn 2010; roedd ei gartref ger Aberdâr, ac ym mis Mehefin 2010 "
    "bu farw yn ei dŷ yn Llwydcoed yng Nghwm Cynon.",
    url="https://www.bbc.co.uk/wales/music/sites/stereophonics/pages/stuart_cable.shtml")
CITES["mu4-abs-stereo"] = src("Absolute Radio, 2025", "Absolute Radio, 2025",
    "Stereophonics: All your questions answered (14 May 2025)", "Absolute Radio (Planet Radio)", "Absolute Radio (Planet Radio)",
    "The band come from Cwmaman in the Cynon Valley and began performing in 1992 as Tragic Love Company, a name taken from "
    "the Tragically Hip, Mother Love Bone and Bad Company; the promoter Wayne Coleman would not book them under it and spotted "
    "a gramophone made by Falcon Stereophonic; after a show with Catatonia at the Coliseum in Aberdare John Brand became their "
    "manager, and two months later they were the first artists to sign to V2, dropping the ‘The’; Word Gets Around came out "
    "in August 1997; they won the Best New Group Brit Award in 1998; Performance and Cocktails came out in March 1999 and "
    "that year they played to 50,000 at the Morfa Stadium in Swansea; in 2001 came Just Enough Education to Perform, with "
    "Have a Nice Day, and the two-day A Day at the Races at Donington Park and the Millennium Stadium; they headlined "
    "Glastonbury in 2002; Dakota, their first UK number one, was certified four times platinum in March 2025; they played "
    "Live 8 in 2005, the Vancouver Winter Olympics in 2010 and the Olympic opening ceremony concert in Hyde Park in 2012; "
    "Keep the Village Alive (2015) and Kind (2019) went to number one; Stuart Cable died in June 2010, and the band released "
    "Before Anyone Knew Our Name in his memory in 2017, Kelly saying ‘we were like brothers’; in June 2023 Kelly sang Dakota "
    "with Coldplay at their Cardiff show.",
    "Daw’r band o Gwmaman yng Nghwm Cynon a dechreusant berfformio yn 1992 fel Tragic Love Company, enw a gymerwyd o’r "
    "Tragically Hip, Mother Love Bone a Bad Company; ni fynnai’r hyrwyddwr Wayne Coleman eu llogi dan yr enw hwnnw a sylwodd ar "
    "gramoffon a wnaed gan Falcon Stereophonic; wedi sioe gyda Catatonia yn y Coliseum yn Aberdâr daeth John Brand yn "
    "rheolwr arnynt, a deufis yn ddiweddarach hwy oedd yr artistiaid cyntaf i arwyddo i V2, gan ollwng y ‘The’; daeth Word "
    "Gets Around allan yn Awst 1997; enillasant Wobr Brit y Grŵp Newydd Gorau yn 1998; daeth Performance and Cocktails allan "
    "ym Mawrth 1999 a’r flwyddyn honno chwaraeon nhw i 50,000 yn Stadiwm Morfa yn Abertawe; yn 2001 daeth Just Enough "
    "Education to Perform, gyda Have a Nice Day, a’r ŵyl ddeuddydd A Day at the Races yn Donington Park a Stadiwm y Mileniwm; "
    "buont ar frig Glastonbury yn 2002; ardystiwyd Dakota, eu rhif un cyntaf yn y DU, yn bedair gwaith platinwm ym Mawrth "
    "2025; chwaraeon nhw Live 8 yn 2005, Gemau Olympaidd y Gaeaf Vancouver yn 2010 a chyngerdd seremoni agoriadol y Gemau "
    "Olympaidd yn Hyde Park yn 2012; aeth Keep the Village Alive (2015) a Kind (2019) i rif un; bu farw Stuart Cable ym "
    "Mehefin 2010, a rhyddhaodd y band Before Anyone Knew Our Name er cof amdano yn 2017, a Kelly’n dweud ‘roedden ni fel "
    "brodyr’; ym Mehefin 2023 canodd Kelly Dakota gyda Coldplay yn eu sioe yng Nghaerdydd.",
    url="https://planetradio.co.uk/absolute-radio/music/news/stereophonics/")
CITES["mu4-gig-cable"] = src("Gigwise, 2010", "Gigwise, 2010",
    "Stereophonics’ Kelly Jones Attends Drummer Stuart Cable’s Funeral (22 June 2010)", "Gigwise", "Gigwise",
    "Kelly Jones was at the funeral of Stuart Cable in Wales on 21 June 2010, with Rob Brydon and Rhys Ifans among the "
    "mourners, while thousands of fans lined the streets nearby; the band High Voltage played AC/DC’s Back in Black, and "
    "Kelly said that ‘no one else could get a send off like that’; Stuart was born in Aberdare on 19 May 1970 and lived on "
    "the same street as Kelly, with whom he formed Stereophonics in 1992.",
    "Roedd Kelly Jones yn angladd Stuart Cable yng Nghymru ar 21 Mehefin 2010, gyda Rob Brydon a Rhys Ifans ymhlith y "
    "galarwyr, tra safai miloedd o gefnogwyr ar y strydoedd gerllaw; chwaraeodd y band High Voltage Back in Black gan AC/DC, "
    "a dywedodd Kelly na allai neb arall gael ffarwél fel honno; ganed Stuart yn Aberdâr ar 19 Mai 1970 a bu’n byw ar yr un "
    "stryd â Kelly, a ffurfiodd Stereophonics gydag ef yn 1992.",
    url="https://gigwise.com/news/56974/Stereophonics-Kelly-Jones-Attends-Drummer-Stuart-Cables-Funeral")
CITES["mu4-nmrs-cwmaman"] = src("Northern Mine Research Society", "Northern Mine Research Society", "Cwmaman Colliery",
    "Northern Mine Research Society", "Northern Mine Research Society",
    "Cwmaman Colliery, known locally as Pwll Shepherd, was sunk by Thomas Shepherd with H. J. Evans, and the coal was found in "
    "December 1849; its dry steam coals were burnt in the boilers of ships, locomotives and power stations; the Cwmaman Coal "
    "Company was formed in 1882 and sank Fforchwen in 1900 and Trewen in 1910; in 1935 the three pits together employed 200 "
    "men on the surface and 1,670 underground.",
    "Suddwyd Glofa Cwmaman, a elwid yn lleol yn Bwll Shepherd, gan Thomas Shepherd gyda H. J. Evans, a chafwyd y glo ym mis "
    "Rhagfyr 1849; llosgid ei glo ager sych ym moeleri llongau, locomotifau a gorsafoedd pŵer; ffurfiwyd Cwmni Glo Cwmaman yn "
    "1882 a suddodd Fforchwen yn 1900 a Threwen yn 1910; yn 1935 cyflogai’r tri phwll gyda’i gilydd 200 o ddynion ar yr wyneb "
    "a 1,670 dan ddaear.",
    url="https://nmrs.org.uk/mines-map/coal-mining-in-the-british-isles/swales/aberdare/cwmaman-colliery/")

CITES["mu4-mw-word"] = src("Music Week, 2017", "Music Week, 2017",
    "Word got around: How Stereophonics became one of the UK’s biggest rock bands (5 December 2017)", "Music Week",
    "Music Week",
    "Interview with Kelly Jones: in 1996, at the peak of Britpop, Richard Branson rang the Jones house to sign the band, and "
    "Kelly’s mother nearly put an end to it; Kelly was living at his mother’s house, where many people were ringing with "
    "offers of record deals: ‘35 A&R people came across the bridge to Wales’.",
    "Cyfweliad â Kelly Jones: yn 1996, ar anterth Britpop, ffoniodd Richard Branson dŷ’r teulu Jones i arwyddo’r band, a bu "
    "bron i fam Kelly roi terfyn ar y cyfan; roedd Kelly’n byw yn nhŷ ei fam, lle’r oedd llawer yn ffonio â chynigion am "
    "gytundebau recordio: daeth 35 o sgowtiaid talent dros y bont i Gymru.",
    url="https://www.musicweek.com/interviews/read/word-got-around-how-stereophonics-became-one-of-the-uk-s-biggest-rock-bands/070728")
CITES["mu4-bbc-ccs"] = src("BBC Wales Music, 2010", "BBC Cymru Cerddoriaeth, 2010", "Stereophonics: Cardiff City Stadium announcement",
    "BBC Wales Music", "BBC Cymru Cerddoriaeth",
    "On 20 January 2010 Stereophonics announced a special concert at the Cardiff City Stadium, the first concert at the new "
    "stadium.",
    "Ar 20 Ionawr 2010 cyhoeddodd Stereophonics gyngerdd arbennig yn Stadiwm Dinas Caerdydd, y cyngerdd cyntaf yn y stadiwm "
    "newydd.",
    url="https://www.bbc.co.uk/wales/music/sites/stereophonics/pages/cardiff-city-stadium-gig.shtml")

# ================================================================ Manic Street Preachers
LONG["manic-street-preachers"] = dict(
    en=[
        "Four friends from Blackwood in the Sirhowy Valley set out in 1986 to make the most important band of their age, and they very nearly did. The Manic Street Preachers took two singles and two albums to number one, won the top Brit Awards twice over, filled the Millennium Stadium on the last night of the 20th century and carried the red dragon, the miners and the drowned village of Capel Celyn into the charts.[[cite:mu4-occ-30facts,mu4-occ-top10,mu4-nation-millennium]]",
        "|| Formed | 1986, Blackwood[[cite:mu4-occ-30facts,mu4-occ-top10]]",
        "|| Members | James Dean Bradfield, Nicky Wire, Sean Moore and Richey Edwards[[cite:mu4-occ-30facts,g60-bbcw-richey]]",
        "|| Number one singles | If You Tolerate This Your Children Will Be Next (1998); The Masses Against the Classes (2000)[[cite:mu4-occ-top10]]",
        "|| Number one albums | This Is My Truth Tell Me Yours (1998); The Ultra Vivid Lament (2021)[[cite:mu4-nation-critical,mu4-occ-30facts]]",
        "|| Brit Awards | Best British Group and Best British Album, 1997 and 1999[[cite:mu4-occ-30facts]]",
        "## Coed-duon",
        "Blackwood has a plain Welsh name, Coed-duon, the black woods. A local gentleman once tried to give the town his own name, Moggridgeton, but the people kept the old one.[[cite:t3c-morgan-blackwood]] It had a habit of standing up to be counted. In November 1839 the Chartists of the valleys met in secret at the Coach and Horses in Blackwood to plan their march on Newport, and John Frost’s column set off from the town.[[cite:f7c-dwb-frost]]",
        "A century and a half later the boys who would become the Manics grew up in the same streets. James Dean Bradfield was born in Newport, the only child of Monty Bradfield, a carpenter and trade unionist, and his wife Sue. The family moved to a terraced house in Pontllanfraith, where James shared a bunk bed with his cousin, Sean Moore.[[cite:mu4-bbc-james]]",
        "The two cousins shared books and records too, and bought their first guitars on the same day. Sean was the trained musician of the pair. He became the youngest trumpet player ever to play in the South Wales jazz orchestra, and as a boy he blew his trumpet on the marches of the miners’ union.[[cite:mu4-bbc-sean]]",
        "Nicky Wire was born in Blackwood itself and grew up a short walk from Richey Edwards. He was a fine footballer, good enough for a trial with Arsenal, and a great reader: by sixteen he said he had read the whole of Larkin and Shakespeare. His elder brother, the poet Patrick Jones, wrote verse about life in the valleys after the pits, and it lit a fire in the young Nicky.[[cite:mu4-bbc-nicky]]",
        "James was the reader of the family. He loved Kerouac, Sartre and Emily Dickinson, and he taught himself the guitar by playing along to the Rolling Stones. In the band he would become its musical force, working out the music with Sean in the studio while Nicky wrote the words.[[cite:mu4-bbc-james]]",
        "Richey Edwards was the son of Graham and Sherry Edwards, who kept a hairdresser’s on Blackwood High Street. He made his own reading list of Orwell, Camus and Plath, and he went to Oakdale Comprehensive School with the other three.[[cite:g60-bbcw-richey,g60-bbc-richey-2008]] I have written his own story on a page of its own.",
        "## Four Friends from Oakdale",
        "The band began in 1986 as the two cousins and Nicky. They grew up in a valley still marked by the great miners’ strike, and the BBC wrote that they were stirred by the defeat of the miners and fired by the passion of the Clash.[[cite:mu4-occ-30facts,f12a-bbc-manics,mu4-bbc-nicky]]",
        "Their first single, Suicide Alley, came out in 1988. They paid for it themselves and pressed only 300 copies, yet it was made Single of the Week in the NME.[[cite:mu4-occ-30facts,f12a-bbc-manics]] Richey had designed its cover, and he drove the band’s van and sent out its press releases as its ‘Minister of Information’ before he joined as the fourth member, writing words and playing rhythm guitar.[[cite:g60-bbc-richey-2008,g60-bbcw-richey]]",
        "In those lean years it was Sean’s wage from a job in the civil service that kept them going. ‘He funded us, basically,’ Richey said. ‘He’s more dedicated than any of us.’[[cite:mu4-bbc-sean]]",
        "The four moved to London to try their fortune. Bob Stanley, then writing for Melody Maker, put out their demos as the New Art Riot EP in June 1990, and Philip Hall became their publicist and co-manager.[[cite:f12a-bbc-manics]]",
        "## Motown Junk and Generation Terrorists",
        "Early in 1991 the Heavenly label released Motown Junk, a three-minute blast that became their first entry in the Official Chart, at number 94. Nicky was delighted: ‘We were at Number 94 in the charts, but everyone had an opinion on us.’[[cite:mu4-occ-30facts]]",
        "In May 1991 they signed to Sony. The band promised the world a debut that would sell in its millions. Richey said they wanted to sign to the biggest record label in the world and make an album to sell twenty million, and James said they would make one double album that went to number one everywhere and then stop.[[cite:f12a-bbc-manics,mu4-occ-30facts]]",
        "Generation Terrorists came out on 10 February 1992. It did not sell twenty million, but it sold a quarter of a million copies around the world, and happily the band decided to carry on.[[cite:mu4-occ-30facts,f12a-bbc-manics]] They set off on their first tour of America, and singles such as Slash ’N’ Burn and Motorcycle Emptiness climbed the charts. Motorcycle Emptiness is still one of the songs their fans love best.[[cite:f12a-bbc-manics,mu4-nation-millennium]]",
        "## Gold Against the Soul and The Holy Bible",
        "The second album, Gold Against the Soul, followed in June 1993, with La Tristesse Durera (Scream to a Sigh) and From Despair to Where.[[cite:f12a-bbc-manics]] The third, The Holy Bible, released in October 1994, carried Richey’s words above all. Its lyrics are searching and intelligent, and to the band’s devoted fans he was an inspired and inspiring poet.[[cite:g60-bbc-richey-2005,g60-bbcw-richey]]",
        "In December 1994 the four played a run of shows at the London Astoria. ‘We’ll never be that good again,’ Nicky said afterwards. Those nights were the last time the four friends from Blackwood played live together.[[cite:f12a-bbc-manics]]",
        "## A Place Kept for Richey",
        "In February 1995 Richey Edwards went missing. His friends never closed the door on him. For many years James, Nicky and Sean paid a quarter of the band’s royalties into an account in his name, and they kept his place in the band and in their hearts.[[cite:g60-bbc-richey-2005,g60-gdn-richey]]",
        "They decided to go on as three, and they carried his words with them. Some of the songs on their next album had been written with him, and years later they would build a whole album from the lyrics he had left in his notebooks.[[cite:mu4-occ-top10,mu4-occ-30facts]]",
        "## A Design for Life",
        "The first music they released after that, A Design for Life, reached number two in May 1996. James said that it saved the band, and it became their great anthem.[[cite:g60-bbc-richey-2005,mu4-occ-30facts]]",
        "The album that followed, Everything Must Go, gave them four top ten singles and is still their most successful record in Britain, with chart sales of more than 1.12 million. It was nominated for the Mercury Prize in 1996, and at the Brit Awards of 1997 it won Best British Album while the band took Best British Group.[[cite:f12a-bbc-manics,mu4-occ-top10]]",
        "Nicky said that the band had never been only about the music, but about the books, the lyrical references and the way they looked, and that this was why their fans had stayed with them.[[cite:f12a-bbc-manics]]",
        "Their success opened the doors for a new wave of guitar bands from Wales. In the London press they had to live with tired jokes about the Welsh, but by taking those old clichés on themselves they made it easier for the bands of Cool Cymru who came after them to be taken seriously.[[cite:f12a-bbc-manics,mu4-occ-top10]]",
        "## If You Tolerate This",
        "Their fifth album, This Is My Truth Tell Me Yours, came out in 1998. It was the first with all the words written by Nicky, and it became their first number one album.[[cite:mu4-occ-top10,mu4-occ-30facts]]",
        "Its lead single, If You Tolerate This Your Children Will Be Next, went to number one in September 1998, beating Steps to the top.[[cite:mu4-occ-30facts]] The title came from a poster of the Spanish Republic, and the song grew from a memory the valleys had never lost: the nearly 200 Welsh volunteers, most of them from the South Wales coalfield, who went to fight fascism with the International Brigades in Spain. Thirty-five of them never came home.[[cite:mu4-nation-spain]]",
        "At the Brit Awards of 1999 the album won Best British Album and the Manics were named Best British Band. They were the first band ever to win both of those awards twice.[[cite:mu4-occ-30facts]]",
        "## Ready for Drowning",
        "On the same album was Ready for Drowning. Its subject is Capel Celyn, the village in the Tryweryn valley that was drowned in 1965 to make a reservoir for Liverpool, against the votes of almost every Welsh member of Parliament.[[cite:mu4-ct-drowning]] In the song Nicky paid tribute to Welsh heroes such as Dylan Thomas and Richard Burton.[[cite:mu4-bbc-nicky]]",
        "By then the red dragon went everywhere with them. From 1996 Nicky played with a Welsh flag draped over his amplifier, and asked once what his favourite journey was, he answered: ‘Coming home over the Severn Bridge.’ He made his home in Blackwood. ‘I’d be happy if I never left Wales again,’ he said.[[cite:mu4-bbc-nicky]]",
        "## Manic Millennium",
        "On 31 December 1999, ten years after they had played to almost nobody in a small Cardiff club, the Manics played to 57,000 people at the new Millennium Stadium in Cardiff. It was the first event at the national stadium that was not a rugby match, and with its roof closed it was the largest indoor concert in Europe. True to their roots, they kept the tickets at £30, and it became the fastest-selling millennium event in Britain.[[cite:mu4-nation-millennium]]",
        "The night was a Welsh celebration from first to last. It opened with Patrick Jones’s poem The Guerilla Tapestry, read by young Welsh actors including Ioan Gruffudd and Matthew Rhys, and Super Furry Animals played before the Manics came on.[[cite:mu4-nation-millennium]] The NME wrote: ‘The red dragons are, of course, everywhere… It might be their victory and vindication, but everyone’s invited.’[[cite:mu4-nation-millennium]]",
        "The BBC carried the countdown to midnight to a global audience of 2 billion, and James greeted the new century with a smile: ‘Cardiff – the most beautiful place on earth… tonight at least.’ The night ended with A Design for Life.[[cite:mu4-nation-millennium]]",
        "Ten days later, on 10 January 2000, The Masses Against the Classes went straight to number one, the first new number one of the new millennium, though it was deleted on the very day it came out.[[cite:mu4-nation-millennium,mu4-occ-top10]]",
        "The single took its title from the 19th-century prime minister William Gladstone, and it began and ended with words of Noam Chomsky and Albert Camus. Books were in the band’s songs from the start.[[cite:mu4-nation-millennium]]",
        "## Havana and Paul Robeson",
        "In February 2001 the band flew to Cuba and played the Karl Marx Theatre in Havana, the first popular Western rock band to play in Cuba. Every one of the 6,000 seats was sold, and Cuban radio had played their songs for weeks before.[[cite:mu4-occ-30facts,mu4-irish-cuba]]",
        "There they played the songs of their new album, Know Your Enemy, for the first time. At the end Fidel Castro led the standing ovation and asked the band to dinner the next day. ‘It was the most wonderful night of our career,’ James said.[[cite:mu4-irish-cuba]]",
        "Among the crowd that night were two of Cuba’s sporting heroes, the boxer Félix Savón and the great runner Alberto Juantorena, and the band had decided to give the new songs to Cuba first, as James said, as a gesture of solidarity with the Cuban people.[[cite:mu4-irish-cuba]]",
        "One of the new songs was Let Robeson Sing, a tribute to Paul Robeson, the great American singer who loved the miners of south Wales. When the American government took away his passport in the Cold War, the Welsh miners reached out to him as he had once reached out to them, and that is the story the song tells.[[cite:mu4-irish-cuba,mu4-cvm-robeson]]",
        "The bond was an old one. Every year from 1950 to 1957 the Miners’ Eisteddfod at Porthcawl invited Robeson to come, and in 1957, still forbidden to travel, he sang to it from New York down the new telephone cable under the Atlantic.[[cite:mu4-cvm-robeson]]",
        "## Words Left in a Notebook",
        "The new century brought the greatest hits Forever Delayed in 2002, and in 2007 Send Away the Tigers, hailed as their best album in more than ten years. In 2008 the NME gave the band its Godlike Genius award.[[cite:f12a-bbc-manics]]",
        "In 2009 they did something only true friends could do. Their ninth album, Journal for Plague Lovers, released on 18 May 2009, was made from lyrics Richey had left them.[[cite:g60-bbcw-journal]] ‘There was a sense of responsibility to do his words justice,’ the band said. In the studio ‘it almost felt as if we were a full band; it was as close to him being in the room again as possible.’[[cite:mu4-occ-30facts]]",
        "That same year James and Nicky wrote The Girl from Tiger Bay for Shirley Bassey, a song for the great singer from Cardiff’s docklands. They had long written for others too, among them Kylie Minogue’s Some Kind of Bliss in 1997.[[cite:mu4-occ-30facts]]",
        "## Together Stronger",
        "In 2016 the Wales football team reached a major championship for the first time in more than fifty years, and the Manics wrote its official anthem for Euro 2016, Together Stronger (C’mon Wales). Every penny of profit went to the Princes Gate Trust and Tenovus Cancer Care. The Wales manager Chris Coleman said it was ‘fantastic’ to work with ‘such an iconic Welsh band’.[[cite:mu4-bbc-together]]",
        "## Still Here",
        "On 10 September 2021 the band released their fourteenth album, The Ultra Vivid Lament, and it went to number one, again beating Steps to the top. ‘It’s amazing to be back at Number 1 after 23 years,’ they said.[[cite:mu4-occ-top10,mu4-occ-30facts]]",
        "In February 2025 their fifteenth studio album, Critical Thinking, led the chart at midweek and finished as the week’s highest new entry, at number two, and at number one on the vinyl albums chart, thirty-four years into their recording career.[[cite:mu4-nation-critical]]",
        "By then they had placed forty-one singles in the top seventy-five, fifteen of them in the top ten, and eighteen albums.[[cite:mu4-occ-30facts]] More than that, they had given Wales a voice that was clever, angry and proud. The town that sent John Frost’s Chartists down the valley in 1839 had sent out four friends who sang of the miners, the Brigaders and Capel Celyn to the whole world, and three of them are singing still.[[cite:f7c-dwb-frost,mu4-occ-30facts]]",
    ],
    cy=[
        "Yn 1986 aeth pedwar ffrind o’r Coed-duon yng Nghwm Sirhywi ati i greu band pwysicaf eu hoes, a bu bron iddynt lwyddo. Aeth y Manic Street Preachers â dwy sengl a dau albwm i rif un, ennill prif Wobrau Brit ddwywaith drosodd, llenwi Stadiwm y Mileniwm ar noson olaf yr ugeinfed ganrif a chario’r ddraig goch, y glowyr a phentref boddedig Capel Celyn i’r siartiau.[[cite:mu4-occ-30facts,mu4-occ-top10,mu4-nation-millennium]]",
        "|| Ffurfiwyd | 1986, y Coed-duon[[cite:mu4-occ-30facts,mu4-occ-top10]]",
        "|| Aelodau | James Dean Bradfield, Nicky Wire, Sean Moore a Richey Edwards[[cite:mu4-occ-30facts,g60-bbcw-richey]]",
        "|| Senglau rhif un | If You Tolerate This Your Children Will Be Next (1998); The Masses Against the Classes (2000)[[cite:mu4-occ-top10]]",
        "|| Albymau rhif un | This Is My Truth Tell Me Yours (1998); The Ultra Vivid Lament (2021)[[cite:mu4-nation-critical,mu4-occ-30facts]]",
        "|| Gwobrau Brit | Y Grŵp Prydeinig Gorau a’r Albwm Prydeinig Gorau, 1997 a 1999[[cite:mu4-occ-30facts]]",
        "## Coed-duon",
        "Mae gan y dref enw Cymraeg plaen, Coed-duon. Unwaith ceisiodd bonheddwr lleol roi ei enw ei hun arni, Moggridgeton, ond cadwodd y bobl yr hen enw.[[cite:t3c-morgan-blackwood]] Roedd gan y lle arfer o sefyll dros ei gred. Ym mis Tachwedd 1839 cyfarfu Siartwyr y cymoedd yn gudd yn y Coach and Horses yng Nghoed-duon i gynllunio eu gorymdaith ar Gasnewydd, a chychwynnodd colofn John Frost o’r dref.[[cite:f7c-dwb-frost]]",
        "Ganrif a hanner yn ddiweddarach tyfodd y bechgyn a fyddai’n Manics yn yr un strydoedd. Ganed James Dean Bradfield yng Nghasnewydd, unig blentyn Monty Bradfield, saer ac undebwr llafur, a’i wraig Sue. Symudodd y teulu i dŷ teras ym Mhontllan-fraith, lle rhannai James wely bync â’i gefnder, Sean Moore.[[cite:mu4-bbc-james]]",
        "Rhannai’r ddau gefnder lyfrau a recordiau hefyd, a phrynu eu gitarau cyntaf ar yr un diwrnod. Sean oedd y cerddor hyfforddedig o’r ddau. Daeth yn drwmpedwr ieuengaf erioed i chwarae yng ngherddorfa jazz De Cymru, ac yn fachgen chwythai ei drwmped ar orymdeithiau undeb y glowyr.[[cite:mu4-bbc-sean]]",
        "Ganed Nicky Wire yn y Coed-duon ei hun a’i fagu dafliad carreg oddi wrth Richey Edwards. Roedd yn bêl-droediwr da, digon da i gael prawf gydag Arsenal, ac yn ddarllenwr mawr: erbyn ei fod yn un ar bymtheg, meddai, roedd wedi darllen holl waith Larkin a Shakespeare. Ysgrifennai ei frawd hŷn, y bardd Patrick Jones, gerddi am fywyd yn y cymoedd wedi’r pyllau, a chyneuodd hynny dân yn y Nicky ifanc.[[cite:mu4-bbc-nicky]]",
        "James oedd darllenwr y teulu. Carai Kerouac, Sartre ac Emily Dickinson, a dysgodd ei hun i ganu’r gitâr drwy chwarae gyda’r Rolling Stones. Yn y band ef fyddai’r grym cerddorol, yn gweithio’r gerddoriaeth gyda Sean yn y stiwdio tra ysgrifennai Nicky’r geiriau.[[cite:mu4-bbc-james]]",
        "Mab Graham a Sherry Edwards oedd Richey Edwards, a gadwai siop trin gwallt ar Stryd Fawr y Coed-duon. Lluniodd ei restr ddarllen ei hun o Orwell, Camus a Plath, ac aeth i Ysgol Gyfun Oakdale gyda’r tri arall.[[cite:g60-bbcw-richey,g60-bbc-richey-2008]] Rwyf wedi ysgrifennu ei hanes ef ei hun ar dudalen ar wahân.",
        "## Pedwar ffrind o Oakdale",
        "Dechreuodd y band yn 1986 gyda’r ddau gefnder a Nicky. Tyfasant mewn cwm a ddaliai ôl streic fawr y glowyr, ac ysgrifennodd y BBC iddynt gael eu cynhyrfu gan drechu’r glowyr a’u tanio gan angerdd y Clash.[[cite:mu4-occ-30facts,f12a-bbc-manics,mu4-bbc-nicky]]",
        "Daeth eu sengl gyntaf, Suicide Alley, allan yn 1988. Talasant amdani eu hunain a gwasgu 300 copi yn unig, ac eto fe’i gwnaed yn Sengl yr Wythnos yn yr NME.[[cite:mu4-occ-30facts,f12a-bbc-manics]] Richey oedd wedi cynllunio’r clawr, a bu’n gyrru fan y band ac yn anfon ei ddatganiadau i’r wasg fel ei ‘Weinidog Gwybodaeth’ cyn ymuno fel y pedwerydd aelod, yn ysgrifennu geiriau ac yn canu’r gitâr rythm.[[cite:g60-bbc-richey-2008,g60-bbcw-richey]]",
        "Yn y blynyddoedd main hynny cyflog Sean o swydd yn y gwasanaeth sifil a’u cadwodd i fynd. ‘He funded us, basically,’ meddai Richey. ‘He’s more dedicated than any of us.’[[cite:mu4-bbc-sean]]",
        "Symudodd y pedwar i Lundain i geisio’u ffortiwn. Rhyddhaodd Bob Stanley, a ysgrifennai i Melody Maker bryd hynny, eu tapiau demo fel yr EP New Art Riot ym mis Mehefin 1990, a daeth Philip Hall yn swyddog cyhoeddusrwydd ac yn gyd-reolwr iddynt.[[cite:f12a-bbc-manics]]",
        "## Motown Junk a Generation Terrorists",
        "Yn gynnar yn 1991 rhyddhaodd label Heavenly Motown Junk, ffrwydrad tri munud a ddaeth yn gân gyntaf iddynt yn y Siart Swyddogol, yn rhif 94. Roedd Nicky wrth ei fodd: ‘We were at Number 94 in the charts, but everyone had an opinion on us.’[[cite:mu4-occ-30facts]]",
        "Ym mis Mai 1991 arwyddasant gyda Sony. Addawodd y band i’r byd albwm cyntaf a fyddai’n gwerthu yn ei filiynau. Dywedodd Richey eu bod am arwyddo i label recordiau mwyaf y byd a gwneud albwm a werthai ugain miliwn, a dywedodd James y byddent yn gwneud un albwm dwbl a âi i rif un ym mhobman ac yna’n rhoi’r gorau iddi.[[cite:f12a-bbc-manics,mu4-occ-30facts]]",
        "Daeth Generation Terrorists allan ar 10 Chwefror 1992. Ni werthodd ugain miliwn, ond gwerthodd chwarter miliwn o gopïau ar draws y byd, ac yn ffodus penderfynodd y band ddal ati.[[cite:mu4-occ-30facts,f12a-bbc-manics]] Aethant ar eu taith gyntaf yn America, a dringodd senglau fel Slash ’N’ Burn a Motorcycle Emptiness y siartiau. Mae Motorcycle Emptiness yn dal yn un o’r caneuon y mae eu dilynwyr yn eu caru fwyaf.[[cite:f12a-bbc-manics,mu4-nation-millennium]]",
        "## Gold Against the Soul a The Holy Bible",
        "Dilynodd yr ail albwm, Gold Against the Soul, ym mis Mehefin 1993, gyda La Tristesse Durera (Scream to a Sigh) a From Despair to Where.[[cite:f12a-bbc-manics]] Geiriau Richey yn anad dim a gariai’r trydydd, The Holy Bible, a ryddhawyd ym mis Hydref 1994. Mae ei eiriau’n chwilgar ac yn ddeallus, ac i ddilynwyr selog y band roedd yn fardd ysbrydoledig ac yn ysbrydoliaeth.[[cite:g60-bbc-richey-2005,g60-bbcw-richey]]",
        "Ym mis Rhagfyr 1994 chwaraeodd y pedwar gyfres o sioeau yn yr Astoria yn Llundain. ‘We’ll never be that good again,’ meddai Nicky wedyn. Y nosweithiau hynny oedd y tro olaf i’r pedwar ffrind o’r Coed-duon chwarae’n fyw gyda’i gilydd.[[cite:f12a-bbc-manics]]",
        "## Lle wedi’i gadw i Richey",
        "Ym mis Chwefror 1995 aeth Richey Edwards ar goll. Ni chaeodd ei ffrindiau’r drws arno erioed. Am flynyddoedd lawer talodd James, Nicky a Sean chwarter breindaliadau’r band i gyfrif yn ei enw, a chadwasant ei le yn y band ac yn eu calonnau.[[cite:g60-bbc-richey-2005,g60-gdn-richey]]",
        "Penderfynasant fynd yn eu blaen yn dri, a chariasant ei eiriau gyda hwy. Roedd rhai o ganeuon eu halbwm nesaf wedi’u hysgrifennu gydag ef, a blynyddoedd yn ddiweddarach byddent yn adeiladu albwm cyfan o’r geiriau a adawodd yn ei lyfrau nodiadau.[[cite:mu4-occ-top10,mu4-occ-30facts]]",
        "## A Design for Life",
        "Cyrhaeddodd y gerddoriaeth gyntaf a ryddhawyd ganddynt wedi hynny, A Design for Life, rif dau ym mis Mai 1996. Dywedodd James iddi achub y band, a daeth yn anthem fawr iddynt.[[cite:g60-bbc-richey-2005,mu4-occ-30facts]]",
        "Rhoddodd yr albwm a ddilynodd, Everything Must Go, bedair sengl yn y deg uchaf iddynt, a hi o hyd yw eu record fwyaf llwyddiannus ym Mhrydain, â gwerthiant siart o fwy na 1.12 miliwn. Fe’i henwebwyd am Wobr Mercury yn 1996, ac yng Ngwobrau Brit 1997 enillodd yr Albwm Prydeinig Gorau tra cipiodd y band wobr y Grŵp Prydeinig Gorau.[[cite:f12a-bbc-manics,mu4-occ-top10]]",
        "Dywedodd Nicky nad oedd y band erioed wedi ymwneud â’r gerddoriaeth yn unig, ond â’r llyfrau, y cyfeiriadau yn y geiriau a’r ffordd yr edrychent, ac mai dyna pam yr arhosodd eu dilynwyr gyda hwy.[[cite:f12a-bbc-manics]]",
        "Agorodd eu llwyddiant y drysau i don newydd o fandiau gitâr o Gymru. Yn y wasg yn Llundain bu’n rhaid iddynt fyw gyda hen jôcs blinedig am y Cymry, ond drwy gymryd yr hen ystrydebau hynny arnynt eu hunain gwnaethant hi’n haws i fandiau Cŵl Cymru a ddaeth ar eu hôl gael eu cymryd o ddifrif.[[cite:f12a-bbc-manics,mu4-occ-top10]]",
        "## If You Tolerate This",
        "Daeth eu pumed albwm, This Is My Truth Tell Me Yours, allan yn 1998. Hwn oedd y cyntaf â’r holl eiriau gan Nicky, a daeth yn albwm rhif un cyntaf iddynt.[[cite:mu4-occ-top10,mu4-occ-30facts]]",
        "Aeth ei brif sengl, If You Tolerate This Your Children Will Be Next, i rif un ym mis Medi 1998, gan guro Steps i’r brig.[[cite:mu4-occ-30facts]] Daeth y teitl o boster gan Weriniaeth Sbaen, a thyfodd y gân o gof na chollodd y cymoedd erioed: y bron i 200 o wirfoddolwyr o Gymru, y rhan fwyaf ohonynt o faes glo’r De, a aeth i ymladd ffasgaeth gyda’r Brigadau Rhyngwladol yn Sbaen. Ni ddaeth pymtheg ar hugain ohonynt adref.[[cite:mu4-nation-spain]]",
        "Yng Ngwobrau Brit 1999 enillodd yr albwm yr Albwm Prydeinig Gorau ac enwyd y Manics yn Fand Prydeinig Gorau. Hwy oedd y band cyntaf erioed i ennill y ddwy wobr hynny ddwywaith.[[cite:mu4-occ-30facts]]",
        "## Ready for Drowning",
        "Ar yr un albwm roedd Ready for Drowning. Ei thestun yw Capel Celyn, y pentref yng Nghwm Tryweryn a foddwyd yn 1965 i greu cronfa ddŵr i Lerpwl, yn erbyn pleidleisiau bron bob aelod seneddol o Gymru.[[cite:mu4-ct-drowning]] Yn y gân talodd Nicky deyrnged i arwyr Cymreig fel Dylan Thomas a Richard Burton.[[cite:mu4-bbc-nicky]]",
        "Erbyn hynny âi’r ddraig goch i bobman gyda hwy. O 1996 ymlaen chwaraeai Nicky â baner Cymru dros ei amp, a phan ofynnwyd iddo unwaith beth oedd ei hoff daith, atebodd: ‘Coming home over the Severn Bridge.’ Gwnaeth ei gartref yn y Coed-duon. Byddai’n hapus, meddai, pe na bai byth yn gadael Cymru eto.[[cite:mu4-bbc-nicky]]",
        "## Manic Millennium",
        "Ar 31 Rhagfyr 1999, ddeng mlynedd wedi iddynt chwarae i bron neb mewn clwb bach yng Nghaerdydd, chwaraeodd y Manics i 57,000 o bobl yn Stadiwm y Mileniwm newydd yng Nghaerdydd. Dyma’r digwyddiad cyntaf yn y stadiwm genedlaethol nad oedd yn gêm rygbi, ac â’r to ar gau dyma’r cyngerdd dan do mwyaf yn Ewrop. Yn driw i’w gwreiddiau, cadwasant y tocynnau ar £30, a daeth yn ddigwyddiad milflwyddol cyflymaf ei werthiant ym Mhrydain.[[cite:mu4-nation-millennium]]",
        "Dathliad Cymreig oedd y noson o’r dechrau i’r diwedd. Agorodd â cherdd Patrick Jones, The Guerilla Tapestry, a ddarllenwyd gan actorion ifanc o Gymru gan gynnwys Ioan Gruffudd a Matthew Rhys, a chwaraeodd y Super Furry Animals cyn i’r Manics ddod i’r llwyfan.[[cite:mu4-nation-millennium]] Ysgrifennodd yr NME: ‘The red dragons are, of course, everywhere… It might be their victory and vindication, but everyone’s invited.’[[cite:mu4-nation-millennium]]",
        "Darlledodd y BBC y cyfrif tuag at hanner nos i gynulleidfa fyd-eang o 2 biliwn, a chyfarchodd James y ganrif newydd â gwên: ‘Cardiff – the most beautiful place on earth… tonight at least.’ Daeth y noson i ben ag A Design for Life.[[cite:mu4-nation-millennium]]",
        "Ddeng niwrnod yn ddiweddarach, ar 10 Ionawr 2000, aeth The Masses Against the Classes yn syth i rif un, y rhif un newydd cyntaf yn y mileniwm newydd, er iddi gael ei dileu ar yr union ddiwrnod y daeth allan.[[cite:mu4-nation-millennium,mu4-occ-top10]]",
        "Daeth teitl y sengl gan y prif weinidog o’r 19eg ganrif William Gladstone, a dechreuai a gorffennai â geiriau Noam Chomsky ac Albert Camus. Roedd llyfrau yng nghaneuon y band o’r dechrau.[[cite:mu4-nation-millennium]]",
        "## Havana a Paul Robeson",
        "Ym mis Chwefror 2001 hedfanodd y band i Giwba a chwarae Theatr Karl Marx yn Havana, y band roc poblogaidd Gorllewinol cyntaf i chwarae yng Nghiwba. Gwerthwyd pob un o’r 6,000 o seddau, a bu radio Ciwba’n chwarae eu caneuon am wythnosau ymlaen llaw.[[cite:mu4-occ-30facts,mu4-irish-cuba]]",
        "Yno chwaraeon nhw ganeuon eu halbwm newydd, Know Your Enemy, am y tro cyntaf. Ar y diwedd arweiniodd Fidel Castro y gymeradwyaeth ar eu traed a gwahodd y band i ginio drannoeth. ‘It was the most wonderful night of our career,’ meddai James.[[cite:mu4-irish-cuba]]",
        "Ymhlith y dyrfa y noson honno roedd dau o arwyr chwaraeon Ciwba, y paffiwr Félix Savón a’r rhedwr mawr Alberto Juantorena, ac roedd y band wedi penderfynu rhoi’r caneuon newydd i Giwba yn gyntaf, fel y dywedodd James, yn arwydd o undod â phobl Ciwba.[[cite:mu4-irish-cuba]]",
        "Un o’r caneuon newydd oedd Let Robeson Sing, teyrnged i Paul Robeson, y canwr mawr o America a garai lowyr De Cymru. Pan gymerodd llywodraeth America ei basbort yn y Rhyfel Oer, estynnodd glowyr Cymru law ato fel yr estynnodd ef law atynt hwy gynt, a dyna’r hanes y mae’r gân yn ei adrodd.[[cite:mu4-irish-cuba,mu4-cvm-robeson]]",
        "Roedd y cwlwm yn hen. Bob blwyddyn o 1950 i 1957 gwahoddodd Eisteddfod y Glowyr ym Mhorthcawl Robeson i ddod, ac yn 1957, ac yntau’n dal wedi’i wahardd rhag teithio, canodd iddi o Efrog Newydd ar hyd y cebl ffôn newydd dan yr Iwerydd.[[cite:mu4-cvm-robeson]]",
        "## Geiriau mewn llyfr nodiadau",
        "Daeth y ganrif newydd â’r casgliad o’u caneuon gorau, Forever Delayed, yn 2002, ac yn 2007 Send Away the Tigers, a ganmolwyd fel eu halbwm gorau ers dros ddeng mlynedd. Yn 2008 rhoddodd yr NME ei wobr Godlike Genius i’r band.[[cite:f12a-bbc-manics]]",
        "Yn 2009 gwnaethant rywbeth na allai neb ond gwir ffrindiau ei wneud. Gwnaed eu nawfed albwm, Journal for Plague Lovers, a ryddhawyd ar 18 Mai 2009, o eiriau a adawodd Richey iddynt.[[cite:g60-bbcw-journal]] ‘There was a sense of responsibility to do his words justice,’ meddai’r band. Yn y stiwdio ‘it almost felt as if we were a full band; it was as close to him being in the room again as possible.’[[cite:mu4-occ-30facts]]",
        "Yr un flwyddyn ysgrifennodd James a Nicky The Girl from Tiger Bay i Shirley Bassey, cân i’r gantores fawr o ddociau Caerdydd. Buont yn ysgrifennu i eraill ers tro hefyd, yn eu plith Some Kind of Bliss i Kylie Minogue yn 1997.[[cite:mu4-occ-30facts]]",
        "## Together Stronger",
        "Yn 2016 cyrhaeddodd tîm pêl-droed Cymru bencampwriaeth fawr am y tro cyntaf ers mwy na hanner can mlynedd, ac ysgrifennodd y Manics ei anthem swyddogol ar gyfer Ewro 2016, Together Stronger (C’mon Wales). Aeth pob ceiniog o’r elw i Ymddiriedolaeth Princes Gate a Tenovus Cancer Care. Dywedodd rheolwr Cymru, Chris Coleman, ei bod yn ‘wych’ cael gweithio gyda ‘band mor eiconig o Gymru’.[[cite:mu4-bbc-together]]",
        "## Yma o hyd",
        "Ar 10 Medi 2021 rhyddhaodd y band eu pedwerydd albwm ar ddeg, The Ultra Vivid Lament, ac aeth i rif un, gan guro Steps i’r brig unwaith eto. ‘It’s amazing to be back at Number 1 after 23 years,’ meddent.[[cite:mu4-occ-top10,mu4-occ-30facts]]",
        "Ym mis Chwefror 2025 arweiniodd eu pymthegfed albwm stiwdio, Critical Thinking, y siart ganol yr wythnos a gorffen fel cofnod newydd uchaf yr wythnos, yn rhif dau, ac yn rhif un yn siart yr albymau feinyl, bedair blynedd ar ddeg ar hugain i mewn i’w gyrfa recordio.[[cite:mu4-nation-critical]]",
        "Erbyn hynny roedd ganddynt un sengl a deugain yn y saith deg pump uchaf, pymtheg ohonynt yn y deg uchaf, a deunaw albwm.[[cite:mu4-occ-30facts]] Yn fwy na hynny, roeddent wedi rhoi i Gymru lais a oedd yn glyfar, yn ddig ac yn falch. Anfonodd y dref a anfonodd Siartwyr John Frost i lawr y cwm yn 1839 bedwar ffrind allan a ganodd am y glowyr, y Brigadwyr a Chapel Celyn i’r byd i gyd, ac mae tri ohonynt yn dal i ganu.[[cite:f7c-dwb-frost,mu4-occ-30facts]]",
    ],
)

# ================================================================ Stereophonics
LONG["stereophonics"] = dict(
    en=[
        "Three boys from one street in Cwmaman, an old mining village above Aberdare, became one of the biggest rock bands in Britain. Stereophonics have taken nine albums to number one, more than all but a handful of acts in the history of the charts, and their song Dakota has passed three million chart sales in Britain alone.[[cite:f15b-mw-stereo,f15b-occ-stereo,mu4-abs-stereo]]",
        "|| Formed | 1992, Cwmaman, as Tragic Love Company[[cite:g67-bbcw-stereo,mu4-abs-stereo]]",
        "|| First members | Kelly Jones, Richard Jones and Stuart Cable[[cite:g67-bbcw-stereo]]",
        "|| First record deal | The first band signed to V2, 1996[[cite:mu4-abs-stereo]]",
        "|| Number one albums | Nine, from Performance and Cocktails (1999) to Make ’Em Laugh, Make ’Em Cry, Make ’Em Wait (2025)[[cite:f15b-occ-stereo,f15b-mw-stereo]]",
        "|| Number one single | Dakota (2005)[[cite:f15b-occ-stereo]]",
        "## A Village Built on Steam Coal",
        "Cwmaman lies in a side valley of the Cynon, south of Aberdare. Its pit, known to everyone as Pwll Shepherd, was sunk by Thomas Shepherd, and the coal was found there in December 1849.[[cite:mu4-nmrs-cwmaman]]",
        "It was dry steam coal of the best kind, burnt in the boilers of ships, railway engines and power stations all over the world. The Cwmaman Coal Company, formed in 1882, sank two more pits, Fforchwen in 1900 and Trewen in 1910, and in 1935 the three together still gave work to 1,870 men, 1,670 of them underground. By 1930 the pit belonged to the Bwllfa and Cwmaman Collieries company of Sir D. R. Llewellyn, whose six collieries raised 2,400,000 tons of coal.[[cite:mu4-nmrs-cwmaman]]",
        "By the time the boys of Stereophonics were growing up, the pits were gone. The BBC called Cwmaman a tiny ex-mining village, and it was the life of that village, its pubs, its market and its characters, that Kelly Jones would turn into songs.[[cite:g67-bbcw-kjones,g67-bbcw-stereo]]",
        "It was a valley of song as well as coal. The cymanfa ganu, the great festival of hymn singing, began its unbroken history at Aberdare in 1859, with singing festivals at Bethania chapel and the Temperance Hall, and the first Co-operative society and shop in Wales opened at Cwmbach, just down the valley, in 1860.[[cite:t3c-cvhs-chapels,t3c-cvhs-firsts]]",
        "## Three Boys from One Street",
        "Kelly Jones and Stuart Cable grew up in the same street. Stuart was four years the elder, but the gap did not stop them becoming fast friends, and before long they were playing in a covers band together.[[cite:g67-bbcw-kjones,mu4-bbc-cable]]",
        "Kelly had two older brothers, Kevin and Lee, who followed Leeds United, and so Kelly has been a Leeds fan all his life.[[cite:g67-observer-kjns]]",
        "Richard Jones was no relation to Kelly, though he was only eleven days older. The two met at primary school, where they shared a love of AC/DC; at eight they went to a fancy-dress party as Angus and Malcolm Young. Every other boy in the village who played an instrument played the guitar, so Richard bought a fretless bass and taught himself.[[cite:mu4-bbc-rjones]]",
        "Stuart never forgot Richard’s first practice. ‘He turned up with his hair down to his waist,’ he said, ‘and he looked ice cool.’ He and Kelly looked at each other and agreed that here was a bass player.[[cite:mu4-bbc-rjones]]",
        "Kelly trained as a boxer as a young man, and in his teens he worked on a market stall in Cwmaman. He had a gift for telling stories, and he thought of becoming a scriptwriter, with the BBC showing an interest in his early work. In the end he brought that gift to his songs, building them from snatches of conversation and small sights of everyday life.[[cite:g67-bbcw-kjones]]",
        "Music ran in the family. Kelly’s father was a singer too, who supported Roy Orbison in the 1970s, and a life-size photograph of the two of them hangs in the band’s studio beside a great panorama of Cwmaman that shows the house where Kelly grew up. His uncle was a boxing referee, and in the ring Kelly had five fights, won all five and retired unbeaten.[[cite:g67-bi-kjns,g67-wo-kjns-boxer]]",
        "One of his first songs, A Thousand Trees, began with a phrase he read on the back of a matchbox when he was ten. He made up a story around it, and at college he turned it into an animation before it became a song.[[cite:g67-bbcw-kjones]] To start his career in music in the early 1990s he won three grants from the Prince’s Trust.[[cite:g67-bi-kjns]]",
        "## Tragic Love Company",
        "In 1992 the three schoolmates began playing the working men’s clubs of the valleys as a covers band called Tragic Love Company, a name made from three of their favourite bands, the Tragically Hip, Mother Love Bone and Bad Company.[[cite:g67-bbcw-stereo,mu4-abs-stereo]]",
        "After long days putting up scaffolding or wiring houses, they would load the van and drive to play a club somewhere deep in the valleys.[[cite:mu4-bbc-rjones]] Little by little Kelly began to write their songs, and the covers band became a band with something of its own to say.[[cite:g67-bbcw-kjones]]",
        "The name changed too. A promoter, Wayne Coleman, refused to book them as Tragic Love Company, and the new name came from an old record player made by Falcon Stereophonic. The BBC gave the credit to Stuart, who coined the name Stereophonics from the marking on his own antique set.[[cite:mu4-abs-stereo,mu4-bbc-cable]]",
        "## The First Band on V2",
        "In 1996 they played the Coliseum Theatre in Aberdare with Catatonia, and afterwards John Brand offered to manage them. Two months later they became the first artists to sign to V2, the new record label of Richard Branson, and they dropped the ‘The’ to become simply Stereophonics.[[cite:mu4-abs-stereo,mu4-mw-word]] Their first big chance was nearly lost before it began, Kelly remembered, when Richard Branson himself rang the house where he lived with his mother to win them. It was a time when, as he recalled, thirty-five talent scouts from record companies had come across the bridge to Wales.[[cite:mu4-mw-word]]",
        "In November 1996 V2 released their first single, Looks Like Chaplin, with More Life in a Tramp’s Vest. Tramp’s Vest told of Kelly’s days on the market stall in Cwmaman.[[cite:g67-bbcw-stereo,g67-bbcw-kjones]]",
        "## Word Gets Around",
        "In March 1997 Local Boy in the Photograph became the band’s first entry in the Official Singles Chart, at number 51. Their first album, Word Gets Around, came out that August and entered the albums chart at number 6 in September. It has since passed a million chart sales in Britain.[[cite:f15b-occ-stereo,mu4-abs-stereo]]",
        "The songs on it were small stories of the valleys. Alongside A Thousand Trees and Local Boy in the Photograph came Traffic, in which, as the BBC put it, Kelly’s sharp eye roved over the small details of everyday life.[[cite:g67-bbcw-stereo,mu4-abs-stereo]]",
        "The BBC wrote that the humble stories of Word Gets Around made Stereophonics the toast of Wales. It was hard work that broke them: in 1997 they played more than a hundred concerts, and the year ended with the Brit Award for Best New Group, presented in 1998.[[cite:g67-bbcw-stereo,mu4-abs-stereo]]",
        "## Cardiff Castle",
        "In 1998 the band came of age with a concert at Cardiff Castle, in the heart of the capital.[[cite:g67-bbcw-stereo]] For three friends who had been playing the working men’s clubs of the valleys only a few years before, it was a homecoming to remember. That year Local Boy in the Photograph was released again and climbed to number 14, and The Bartender and the Thief reached number 3, their first top ten single.[[cite:f15b-occ-stereo]]",
        "Eleven years later they would return to the castle to launch another album, a sign of how much that first great night at home had meant to them.[[cite:g67-bbcw-stereo]]",
        "## Performance and Cocktails",
        "Their second album, Performance and Cocktails, came out in March 1999 and went straight to number one. The BBC said that if Word Gets Around had made them the toast of Wales, Performance and Cocktails made them household names.[[cite:f15b-occ-stereo,g67-bbcw-stereo,mu4-abs-stereo]]",
        "That summer came the first of their truly huge homecomings. Their show at the Morfa Stadium in Swansea, for 50,000 people, sold out before a single support band had been added to the bill.[[cite:g67-bbcw-stereo,mu4-abs-stereo]]",
        "In March 2000 Kelly sang with his fellow Cymro Tom Jones on Mama Told Me Not to Come, which reached number 4, two great Welsh voices on the same record.[[cite:f15b-occ-stereo,g67-bbcw-stereo]]",
        "## Just Enough Education to Perform",
        "The third album, Just Enough Education to Perform, came out in 2001 and spent five weeks at number one. Kelly had tried out many of its songs alone on an acoustic tour late in 2000, and the BBC heard in them the gentler craft of Neil Young.[[cite:f15b-occ-stereo,g67-bbcw-stereo]]",
        "It gave them two of their best-loved songs, Have a Nice Day and their cover of Handbags and Gladrags, which climbed the charts in December 2001.[[cite:mu4-abs-stereo,g67-bbcw-stereo]] Both have since passed a million chart sales in Britain.[[cite:f15b-occ-stereo]] To mark the album they staged a two-day festival, A Day at the Races, at Donington Park and the Millennium Stadium in Cardiff, and in 2002 they headlined Glastonbury.[[cite:mu4-abs-stereo]]",
        "## Maybe Tomorrow",
        "Their fourth album, You Gotta Go There to Come Back, came out in June 2003, produced by Kelly himself.[[cite:g67-bbcw-stereo]] He wrote its songs in the manner of the old professional songwriters, going into the studio from ten in the morning until six at night and aiming to come out each day with a finished song. He had heard of writers working that way, John Fogerty and the songwriters of New York’s Brill Building, and it gave the record its direction and its sound.[[cite:g67-bbcw-kjones]]",
        "From it came Maybe Tomorrow, one of four Stereophonics songs to pass a million chart sales in Britain, with Dakota, Have a Nice Day and Handbags and Gladrags. Over the years the band have had eleven top ten singles and twenty-six in the top forty.[[cite:f15b-occ-stereo,mu4-abs-stereo]] In 2004 they headlined the Isle of Wight Festival for the first time, and they returned to top the bill again in 2009.[[cite:mu4-abs-stereo]]",
        "## Dakota",
        "In 2005 came the album Language. Sex. Violence. Other?, and with it Dakota. In March 2005 it became their first number one single, eight years after their first chart entry.[[cite:g67-bbcw-stereo,f15b-occ-stereo]]",
        "Dakota stayed on the chart for thirty-seven weeks and is by far their biggest song, with more than 3.2 million chart sales in Britain, more than 280 million streams and more than 450,000 downloads. In March 2025 it was certified four times platinum, and a twentieth-anniversary reissue topped the vinyl singles chart.[[cite:f15b-occ-stereo,mu4-abs-stereo]]",
        "That summer they played Live 8 in Hyde Park. Their next album, Pull the Pin, went to number one in 2007, the fifth number one studio album in a row, and the collection Decade in the Sun, in 2008, became the biggest album they have ever made, with 1.94 million chart sales and 181 weeks on the albums chart.[[cite:mu4-abs-stereo,f15b-occ-stereo]]",
        "## Stuart Cable, Remembered with Love",
        "Stuart Cable was the joker of the band, the man with the big personality and the hair to match. He was there from the very beginning, from the street in Cwmaman to the stages of the world, and The Times said that his drumming breathed life into the songs.[[cite:mu4-bbc-cable]]",
        "He loved his own valley. He made his home near Aberdare, a mile or so from Cwmaman, and in later years he became a much-loved broadcaster, with his own chat show for BBC Wales, Cable TV, and Saturday Night Cable on the radio in 2010.[[cite:mu4-bbc-cable]]",
        "Stuart died at his home in Llwydcoed, near Aberdare, in June 2010, aged forty.[[cite:mu4-bbc-cable,mu4-gig-cable]] On 21 June thousands of people lined the streets for his funeral, and a band played AC/DC’s Back in Black. ‘No one else could get a send off like that,’ Kelly said.[[cite:mu4-gig-cable]]",
        "In 2017 the band released Before Anyone Knew Our Name in his memory. ‘We were like brothers,’ Kelly said.[[cite:mu4-abs-stereo]]",
        "## Homecomings",
        "Wales was always where the band came back to. Keep Calm and Carry On came out on 16 November 2009 together with a concert at Cardiff Castle, eleven years after their first night there.[[cite:g67-bbcw-stereo]]",
        "In June 2010 they gave the very first concert at the new Cardiff City Stadium.[[cite:mu4-bbc-ccs]] The same year they played at the Winter Olympics in Vancouver, and in 2012 at the concert in Hyde Park that celebrated the opening of the London Olympic Games.[[cite:mu4-abs-stereo]]",
        "They had announced it in January, and the homecoming came on a June night in 2010. When the band set out on the tour for their album Kind ten years later, it began in Liverpool on 18 January 2020 and ended, where it belonged, in Cardiff on 15 March.[[cite:mu4-bbc-ccs,mu4-abs-stereo]]",
        "## Keeping the Village Alive",
        "The band carried on with Kelly and Richard at its heart, joined by Adam Zindani on guitar and Jamie Morrison on drums.[[cite:f15b-occ-stereo,mu4-abs-stereo]] In 2015 their album Keep the Village Alive went to number one, and so in 2019 did Kind.[[cite:mu4-abs-stereo]]",
        "Oochya! became their eighth number one album in 2022. In 2025 Make ’Em Laugh, Make ’Em Cry, Make ’Em Wait, their thirteenth studio album, went straight to number one with 31,195 copies sold in its first week, most of them on CD and vinyl.[[cite:f15b-occ-stereo,f15b-mw-stereo]]",
        "Between those records the band kept busy. Graffiti on the Train came out in 2013, and in 2017 Scream Above the Sounds made Kelly’s wish come true: rather than a greatest hits, a tenth studio album in the twentieth year since their first.[[cite:mu4-abs-stereo]] Kelly made solo records too, Only the Names Have Been Changed in 2007 and Inevitable Incredible, which reached number six in 2024, and in 2023 he formed Far From Saints with the Texan singers Patty Lynn and Dwight Baker, who played Glastonbury that summer.[[cite:g67-oc-kjones,mu4-abs-stereo]]",
        "With nine number one albums, Stereophonics are only the twentieth act in British chart history to reach nine, level with Take That and Bob Dylan. The only groups with more are the Beatles, the Rolling Stones, U2, ABBA, Queen and Coldplay. The head of their record label called them ‘one of the crown jewels in British music’.[[cite:f15b-mw-stereo]]",
        "## Thirty Years On",
        "In June 2023 Kelly stood on stage with Coldplay in Cardiff and sang Dakota with them, the boy from Cwmaman leading a stadium in his own capital.[[cite:mu4-abs-stereo]]",
        "In November 2026, thirty years after their first single, the band marked the anniversary with Tune! Ultimate Collection 96-26, thirty songs they chose themselves. ‘I wanted all the big songs in one place,’ Kelly said.[[cite:f15b-occ-stereo]]",
        "Kelly and Richard, the two boys who met at primary school in Cwmaman and dressed up as Angus and Malcolm Young, are still at the heart of the band. The pits of Cwmaman closed long ago, but the village still sends its voice around the world. The band end their messages to their fans with words from home: ‘Bant â ni!’, let’s go.[[cite:f15b-occ-stereo,mu4-nmrs-cwmaman,mu4-bbc-rjones]]",
    ],
    cy=[
        "Daeth tri bachgen o un stryd yng Nghwmaman, hen bentref glofaol uwchben Aberdâr, yn un o fandiau roc mwyaf Prydain. Mae Stereophonics wedi mynd â naw albwm i rif un, mwy na phob un ond llond llaw o artistiaid yn hanes y siartiau, ac mae eu cân Dakota wedi pasio tair miliwn o werthiant siart ym Mhrydain yn unig.[[cite:f15b-mw-stereo,f15b-occ-stereo,mu4-abs-stereo]]",
        "|| Ffurfiwyd | 1992, Cwmaman, fel Tragic Love Company[[cite:g67-bbcw-stereo,mu4-abs-stereo]]",
        "|| Aelodau cyntaf | Kelly Jones, Richard Jones a Stuart Cable[[cite:g67-bbcw-stereo]]",
        "|| Cytundeb recordio cyntaf | Y band cyntaf i arwyddo i V2, 1996[[cite:mu4-abs-stereo]]",
        "|| Albymau rhif un | Naw, o Performance and Cocktails (1999) i Make ’Em Laugh, Make ’Em Cry, Make ’Em Wait (2025)[[cite:f15b-occ-stereo,f15b-mw-stereo]]",
        "|| Sengl rhif un | Dakota (2005)[[cite:f15b-occ-stereo]]",
        "## Pentref a godwyd ar lo ager",
        "Mae Cwmaman mewn cwm ochr i Gwm Cynon, i’r de o Aberdâr. Suddwyd ei bwll, a adwaenai pawb fel Pwll Shepherd, gan Thomas Shepherd, a chafwyd y glo yno ym mis Rhagfyr 1849.[[cite:mu4-nmrs-cwmaman]]",
        "Glo ager sych o’r math gorau ydoedd, a losgid ym moeleri llongau, peiriannau rheilffordd a gorsafoedd pŵer ar draws y byd. Suddodd Cwmni Glo Cwmaman, a ffurfiwyd yn 1882, ddau bwll arall, Fforchwen yn 1900 a Threwen yn 1910, ac yn 1935 roedd y tri gyda’i gilydd yn dal i roi gwaith i 1,870 o ddynion, 1,670 ohonynt dan ddaear. Erbyn 1930 roedd y pwll yn eiddo i gwmni Bwllfa and Cwmaman Collieries Syr D. R. Llewellyn, y codai ei chwe glofa 2,400,000 tunnell o lo.[[cite:mu4-nmrs-cwmaman]]",
        "Erbyn i fechgyn Stereophonics dyfu, roedd y pyllau wedi mynd. Galwodd y BBC Gwmaman yn bentref bach a fu’n bentref glofaol, a bywyd y pentref hwnnw, ei dafarnau, ei farchnad a’i gymeriadau, a droes Kelly Jones yn ganeuon.[[cite:g67-bbcw-kjones,g67-bbcw-stereo]]",
        "Cwm cân yn ogystal â chwm glo ydoedd. Dechreuodd y gymanfa ganu, gŵyl fawr canu emynau, ei hanes di-dor yn Aberdâr yn 1859, gyda gwyliau canu yng nghapel Bethania a Neuadd y Dirwest, ac agorodd y gymdeithas a’r siop Gydweithredol gyntaf yng Nghymru yng Nghwm-bach, ychydig i lawr y cwm, yn 1860.[[cite:t3c-cvhs-chapels,t3c-cvhs-firsts]]",
        "## Tri bachgen o un stryd",
        "Tyfodd Kelly Jones a Stuart Cable yn yr un stryd. Roedd Stuart bedair blynedd yn hŷn, ond ni rwystrodd hynny hwy rhag dod yn ffrindiau mawr, a chyn hir roeddent yn chwarae gyda’i gilydd mewn band cyfyrs.[[cite:g67-bbcw-kjones,mu4-bbc-cable]]",
        "Roedd gan Kelly ddau frawd hŷn, Kevin a Lee, a ddilynai Leeds United, ac felly bu Kelly’n gefnogwr Leeds ar hyd ei oes.[[cite:g67-observer-kjns]]",
        "Nid oedd Richard Jones yn perthyn i Kelly, er mai dim ond un diwrnod ar ddeg oedd rhyngddynt. Cwrddodd y ddau yn yr ysgol gynradd, lle rhannent gariad at AC/DC; yn wyth oed aethant i barti gwisg ffansi fel Angus a Malcolm Young. Roedd pob bachgen arall yn y pentref a ganai offeryn yn canu’r gitâr, felly prynodd Richard fas heb farrau a dysgu ei hun.[[cite:mu4-bbc-rjones]]",
        "Ni anghofiodd Stuart ymarfer cyntaf Richard. ‘He turned up with his hair down to his waist,’ meddai, ‘and he looked ice cool.’ Edrychodd ef a Kelly ar ei gilydd a chytuno mai dyma faswr.[[cite:mu4-bbc-rjones]]",
        "Hyfforddodd Kelly fel paffiwr yn ddyn ifanc, ac yn ei arddegau gweithiai ar stondin farchnad yng Nghwmaman. Roedd ganddo ddawn i adrodd straeon, ac ystyriodd fod yn sgriptiwr, a’r BBC yn dangos diddordeb yn ei waith cynnar. Yn y diwedd daeth â’r ddawn honno i’w ganeuon, gan eu hadeiladu o ddarnau o sgwrs a phethau bach bywyd bob dydd.[[cite:g67-bbcw-kjones]]",
        "Roedd cerddoriaeth yn y teulu. Roedd tad Kelly yntau’n ganwr, a fu’n cefnogi Roy Orbison yn y 1970au, ac mae ffotograff maint llawn o’r ddau yn hongian yn stiwdio’r band wrth ymyl panorama mawr o Gwmaman sy’n dangos y tŷ lle tyfodd Kelly. Dyfarnwr bocsio oedd ei ewythr, ac yn y cylch cafodd Kelly bum gornest, enillodd y pump ac ymddeolodd yn ddiguro.[[cite:g67-bi-kjns,g67-wo-kjns-boxer]]",
        "Dechreuodd un o’i ganeuon cyntaf, A Thousand Trees, ag ymadrodd a ddarllenodd ar gefn bocs matsys pan oedd yn ddeg oed. Lluniodd stori o’i gwmpas, ac yn y coleg gwnaeth animeiddiad ohoni cyn iddi ddod yn gân.[[cite:g67-bbcw-kjones]] I gychwyn ei yrfa gerddorol yn gynnar yn y 1990au enillodd dri grant gan Ymddiriedolaeth y Tywysog.[[cite:g67-bi-kjns]]",
        "## Tragic Love Company",
        "Yn 1992 dechreuodd y tri chyd-ddisgybl chwarae clybiau’r gweithwyr yn y cymoedd fel band cyfyrs o’r enw Tragic Love Company, enw a wnaed o dri o’u hoff fandiau, y Tragically Hip, Mother Love Bone a Bad Company.[[cite:g67-bbcw-stereo,mu4-abs-stereo]]",
        "Wedi diwrnodau hir yn codi sgaffaldiau neu’n gwifro tai, llwythent y fan a gyrru i chwarae mewn clwb rywle yn nyfnder y cymoedd.[[cite:mu4-bbc-rjones]] Fesul tipyn dechreuodd Kelly ysgrifennu eu caneuon, a daeth y band cyfyrs yn fand a chanddo rywbeth ei hun i’w ddweud.[[cite:g67-bbcw-kjones]]",
        "Newidiodd yr enw hefyd. Gwrthododd hyrwyddwr, Wayne Coleman, eu llogi fel Tragic Love Company, a daeth yr enw newydd o hen chwaraewr recordiau a wnaed gan Falcon Stereophonic. Rhoddodd y BBC y clod i Stuart, a fathodd yr enw Stereophonics o’r marc ar ei hen set ei hun.[[cite:mu4-abs-stereo,mu4-bbc-cable]]",
        "## Y band cyntaf ar V2",
        "Yn 1996 chwaraeon nhw Theatr y Coliseum yn Aberdâr gyda Catatonia, ac wedyn cynigiodd John Brand fod yn rheolwr arnynt. Deufis yn ddiweddarach hwy oedd yr artistiaid cyntaf i arwyddo i V2, label recordiau newydd Richard Branson, a gollyngasant y ‘The’ i fod yn Stereophonics yn unig.[[cite:mu4-abs-stereo,mu4-mw-word]] Bu bron i’w cyfle mawr cyntaf gael ei golli cyn iddo ddechrau, fel y cofiai Kelly, pan ffoniodd Richard Branson ei hun y tŷ lle’r oedd yn byw gyda’i fam i’w hennill. Roedd hynny ar adeg pan oedd pymtheg ar hugain o sgowtiaid talent cwmnïau recordiau, fel y cofiai Kelly, wedi dod dros y bont i Gymru.[[cite:mu4-mw-word]]",
        "Ym mis Tachwedd 1996 rhyddhaodd V2 eu sengl gyntaf, Looks Like Chaplin, gyda More Life in a Tramp’s Vest. Soniai Tramp’s Vest am ddyddiau Kelly ar y stondin farchnad yng Nghwmaman.[[cite:g67-bbcw-stereo,g67-bbcw-kjones]]",
        "## Word Gets Around",
        "Ym mis Mawrth 1997 daeth Local Boy in the Photograph yn gân gyntaf y band yn y Siart Senglau Swyddogol, yn rhif 51. Daeth eu halbwm cyntaf, Word Gets Around, allan y mis Awst hwnnw a mynd i siart yr albymau yn rhif 6 ym mis Medi. Mae wedi pasio miliwn o werthiant siart ym Mhrydain ers hynny.[[cite:f15b-occ-stereo,mu4-abs-stereo]]",
        "Straeon bach am y cymoedd oedd y caneuon arno. Gydag A Thousand Trees a Local Boy in the Photograph daeth Traffic, lle, chwedl y BBC, y crwydrai llygad craff Kelly dros fanylion bach bywyd bob dydd.[[cite:g67-bbcw-stereo,mu4-abs-stereo]]",
        "Ysgrifennodd y BBC mai straeon diymhongar Word Gets Around a wnaeth Stereophonics yn arwyr Cymru. Gwaith caled a’u gwnaeth: yn 1997 chwaraeon nhw fwy na chant o gyngherddau, a daeth y flwyddyn i ben â Gwobr Brit y Grŵp Newydd Gorau, a gyflwynwyd yn 1998.[[cite:g67-bbcw-stereo,mu4-abs-stereo]]",
        "## Castell Caerdydd",
        "Yn 1998 daeth y band i oed gyda chyngerdd yng Nghastell Caerdydd, yng nghanol y brifddinas.[[cite:g67-bbcw-stereo]] I dri ffrind a fu’n chwarae clybiau’r gweithwyr yn y cymoedd ychydig flynyddoedd ynghynt, roedd yn ddychweliad adref i’w gofio. Y flwyddyn honno rhyddhawyd Local Boy in the Photograph eto a dringodd i rif 14, a chyrhaeddodd The Bartender and the Thief rif 3, eu sengl gyntaf yn y deg uchaf.[[cite:f15b-occ-stereo]]",
        "Un mlynedd ar ddeg yn ddiweddarach byddent yn dychwelyd i’r castell i lansio albwm arall, arwydd o gymaint yr oedd y noson fawr gyntaf honno gartref wedi’i olygu iddynt.[[cite:g67-bbcw-stereo]]",
        "## Performance and Cocktails",
        "Daeth eu hail albwm, Performance and Cocktails, allan ym mis Mawrth 1999 ac aeth yn syth i rif un. Dywedodd y BBC, os oedd Word Gets Around wedi’u gwneud yn arwyr Cymru, fod Performance and Cocktails wedi gwneud eu henwau’n gyfarwydd ar bob aelwyd.[[cite:f15b-occ-stereo,g67-bbcw-stereo,mu4-abs-stereo]]",
        "Yr haf hwnnw daeth y gyntaf o’u dychweliadau gwirioneddol fawr. Gwerthwyd pob tocyn i’w sioe yn Stadiwm Morfa yn Abertawe, i 50,000 o bobl, cyn ychwanegu un band cefnogi at y rhaglen.[[cite:g67-bbcw-stereo,mu4-abs-stereo]]",
        "Ym mis Mawrth 2000 canodd Kelly gyda’i gyd-Gymro Tom Jones ar Mama Told Me Not to Come, a gyrhaeddodd rif 4, dau o leisiau mawr Cymru ar yr un record.[[cite:f15b-occ-stereo,g67-bbcw-stereo]]",
        "## Just Enough Education to Perform",
        "Daeth y trydydd albwm, Just Enough Education to Perform, allan yn 2001 a threuliodd bum wythnos yn rhif un. Roedd Kelly wedi rhoi cynnig ar lawer o’i ganeuon ar ei ben ei hun ar daith acwstig yn hwyr yn 2000, a chlywodd y BBC ynddynt grefft dynerach Neil Young.[[cite:f15b-occ-stereo,g67-bbcw-stereo]]",
        "Rhoddodd ddwy o’u caneuon mwyaf annwyl iddynt, Have a Nice Day a’u fersiwn o Handbags and Gladrags, a ddringodd y siartiau ym mis Rhagfyr 2001.[[cite:mu4-abs-stereo,g67-bbcw-stereo]] Mae’r ddwy wedi pasio miliwn o werthiant siart ym Mhrydain ers hynny.[[cite:f15b-occ-stereo]] I nodi’r albwm cynhaliwyd gŵyl ddeuddydd, A Day at the Races, yn Donington Park ac yn Stadiwm y Mileniwm yng Nghaerdydd, ac yn 2002 buont ar frig Glastonbury.[[cite:mu4-abs-stereo]]",
        "## Maybe Tomorrow",
        "Daeth eu pedwerydd albwm, You Gotta Go There to Come Back, allan ym mis Mehefin 2003, wedi’i gynhyrchu gan Kelly ei hun.[[cite:g67-bbcw-stereo]] Ysgrifennodd ei ganeuon yn null yr hen gyfansoddwyr proffesiynol, gan fynd i’r stiwdio o ddeg y bore tan chwech y nos a cheisio dod allan bob dydd â chân orffenedig. Roedd wedi clywed am awduron yn gweithio felly, John Fogerty a chyfansoddwyr y Brill Building yn Efrog Newydd, a rhoddodd hynny ei gyfeiriad a’i sain i’r record.[[cite:g67-bbcw-kjones]]",
        "Ohono daeth Maybe Tomorrow, un o bedair cân gan Stereophonics i basio miliwn o werthiant siart ym Mhrydain, gyda Dakota, Have a Nice Day a Handbags and Gladrags. Dros y blynyddoedd mae’r band wedi cael un sengl ar ddeg yn y deg uchaf a chwech ar hugain yn y deugain uchaf.[[cite:f15b-occ-stereo,mu4-abs-stereo]] Yn 2004 buont ar frig Gŵyl Ynys Wyth am y tro cyntaf, a dychwelyd i frig y rhaglen eto yn 2009.[[cite:mu4-abs-stereo]]",
        "## Dakota",
        "Yn 2005 daeth yr albwm Language. Sex. Violence. Other?, a chydag ef Dakota. Ym mis Mawrth 2005 daeth yn sengl rhif un gyntaf iddynt, wyth mlynedd wedi eu cân gyntaf yn y siartiau.[[cite:g67-bbcw-stereo,f15b-occ-stereo]]",
        "Arhosodd Dakota yn y siart am ddwy wythnos ar bymtheg ar hugain a hi o bell ffordd yw eu cân fwyaf, â mwy na 3.2 miliwn o werthiant siart ym Mhrydain, mwy na 280 miliwn o ffrydiau a mwy na 450,000 o lawrlwythiadau. Ym mis Mawrth 2025 fe’i hardystiwyd yn bedair gwaith platinwm, ac aeth ailgyhoeddiad ugain mlynedd i frig siart y senglau feinyl.[[cite:f15b-occ-stereo,mu4-abs-stereo]]",
        "Yr haf hwnnw chwaraeon nhw Live 8 yn Hyde Park. Aeth eu halbwm nesaf, Pull the Pin, i rif un yn 2007, y pumed albwm stiwdio rhif un yn olynol, a daeth y casgliad Decade in the Sun, yn 2008, yn albwm mwyaf a wnaethant erioed, â 1.94 miliwn o werthiant siart a 181 wythnos yn siart yr albymau.[[cite:mu4-abs-stereo,f15b-occ-stereo]]",
        "## Cofio Stuart Cable â chariad",
        "Stuart Cable oedd cellweiriwr y band, y dyn â’r bersonoliaeth fawr a’r gwallt i gyd-fynd. Roedd yno o’r cychwyn cyntaf, o’r stryd yng Nghwmaman i lwyfannau’r byd, a dywedodd The Times fod ei ddrymio’n rhoi bywyd yn y caneuon.[[cite:mu4-bbc-cable]]",
        "Carai ei gwm ei hun. Gwnaeth ei gartref ger Aberdâr, ryw filltir o Gwmaman, ac yn y blynyddoedd diweddarach daeth yn ddarlledwr annwyl, â’i sioe sgwrsio ei hun i BBC Cymru, Cable TV, a Saturday Night Cable ar y radio yn 2010.[[cite:mu4-bbc-cable]]",
        "Bu farw Stuart yn ei gartref yn Llwydcoed, ger Aberdâr, ym mis Mehefin 2010, yn ddeugain oed.[[cite:mu4-bbc-cable,mu4-gig-cable]] Ar 21 Mehefin safodd miloedd o bobl ar y strydoedd ar gyfer ei angladd, a chwaraeodd band Back in Black gan AC/DC. ‘No one else could get a send off like that,’ meddai Kelly.[[cite:mu4-gig-cable]]",
        "Yn 2017 rhyddhaodd y band Before Anyone Knew Our Name er cof amdano. ‘We were like brothers,’ meddai Kelly.[[cite:mu4-abs-stereo]]",
        "## Dod adref",
        "Cymru oedd y lle y dôi’r band yn ôl iddo bob amser. Daeth Keep Calm and Carry On allan ar 16 Tachwedd 2009 ynghyd â chyngerdd yng Nghastell Caerdydd, un mlynedd ar ddeg wedi eu noson gyntaf yno.[[cite:g67-bbcw-stereo]]",
        "Ym mis Mehefin 2010 rhoesant y cyngerdd cyntaf un yn Stadiwm newydd Dinas Caerdydd.[[cite:mu4-bbc-ccs]] Yr un flwyddyn chwaraeon nhw yng Ngemau Olympaidd y Gaeaf yn Vancouver, ac yn 2012 yn y cyngerdd yn Hyde Park a ddathlai agor Gemau Olympaidd Llundain.[[cite:mu4-abs-stereo]]",
        "Roeddent wedi’i gyhoeddi ym mis Ionawr, a daeth y dychweliad adref ar noson ym mis Mehefin 2010. Pan aeth y band ar daith ar gyfer eu halbwm Kind ddeng mlynedd yn ddiweddarach, dechreuodd yn Lerpwl ar 18 Ionawr 2020 a gorffen, lle’r oedd yn perthyn, yng Nghaerdydd ar 15 Mawrth.[[cite:mu4-bbc-ccs,mu4-abs-stereo]]",
        "## Cadw’r pentref yn fyw",
        "Aeth y band yn ei flaen â Kelly a Richard wrth ei galon, gydag Adam Zindani ar y gitâr a Jamie Morrison ar y drymiau.[[cite:f15b-occ-stereo,mu4-abs-stereo]] Yn 2015 aeth eu halbwm Keep the Village Alive i rif un, ac felly hefyd Kind yn 2019.[[cite:mu4-abs-stereo]]",
        "Daeth Oochya! yn wythfed albwm rhif un iddynt yn 2022. Yn 2025 aeth Make ’Em Laugh, Make ’Em Cry, Make ’Em Wait, eu trydydd albwm stiwdio ar ddeg, yn syth i rif un â 31,195 o gopïau wedi’u gwerthu yn ei wythnos gyntaf, y rhan fwyaf ar CD a feinyl.[[cite:f15b-occ-stereo,f15b-mw-stereo]]",
        "Rhwng y recordiau hynny roedd y band yn brysur. Daeth Graffiti on the Train allan yn 2013, ac yn 2017 gwireddodd Scream Above the Sounds ddymuniad Kelly: yn lle casgliad o’r caneuon gorau, degfed albwm stiwdio yn yr ugeinfed flwyddyn ers eu cyntaf.[[cite:mu4-abs-stereo]] Gwnaeth Kelly recordiau ar ei ben ei hun hefyd, Only the Names Have Been Changed yn 2007 ac Inevitable Incredible, a gyrhaeddodd rif chwech yn 2024, ac yn 2023 ffurfiodd Far From Saints gyda’r cantorion o Decsas Patty Lynn a Dwight Baker, a chwaraeodd yn Glastonbury yr haf hwnnw.[[cite:g67-oc-kjones,mu4-abs-stereo]]",
        "Gyda naw albwm rhif un, Stereophonics yw’r ugeinfed act yn unig yn hanes siartiau Prydain i gyrraedd naw, yn gyfartal â Take That a Bob Dylan. Yr unig grwpiau â mwy yw’r Beatles, y Rolling Stones, U2, ABBA, Queen a Coldplay. Galwodd pennaeth eu label recordiau hwy yn ‘one of the crown jewels in British music’.[[cite:f15b-mw-stereo]]",
        "## Deng mlynedd ar hugain yn ddiweddarach",
        "Ym mis Mehefin 2023 safodd Kelly ar y llwyfan gyda Coldplay yng Nghaerdydd a chanu Dakota gyda hwy, y bachgen o Gwmaman yn arwain stadiwm yn ei brifddinas ei hun.[[cite:mu4-abs-stereo]]",
        "Ym mis Tachwedd 2026, deng mlynedd ar hugain wedi eu sengl gyntaf, nododd y band y pen-blwydd â Tune! Ultimate Collection 96-26, deg ar hugain o ganeuon a ddewiswyd ganddynt hwy eu hunain. ‘I wanted all the big songs in one place,’ meddai Kelly.[[cite:f15b-occ-stereo]]",
        "Mae Kelly a Richard, y ddau fachgen a gwrddodd yn yr ysgol gynradd yng Nghwmaman a gwisgo fel Angus a Malcolm Young, yn dal wrth galon y band. Caeodd pyllau Cwmaman ers talwm, ond mae’r pentref yn dal i anfon ei lais o gwmpas y byd. Mae’r band yn gorffen eu negeseuon i’w dilynwyr â geiriau o gartref: ‘Bant â ni!’[[cite:f15b-occ-stereo,mu4-nmrs-cwmaman,mu4-bbc-rjones]]",
    ],
)

# ================================================================ rows for the lead to wire in
ROWS["manic-street-preachers"] = dict(dates="formed 1986", en="Manic Street Preachers", cy="Manic Street Preachers",
    eEn="The band from Blackwood", eCy="Y band o’r Coed-duon",
    bEn="The Manic Street Preachers, formed in Blackwood in 1986, took two singles and two albums to number one and won the "
        "top Brit Awards twice. They sang of the Welsh volunteers in Spain, of Paul Robeson and of drowned Capel Celyn, and "
        "filled the Millennium Stadium on the last night of the 20th century.",
    bCy="Aeth y Manic Street Preachers, a ffurfiwyd yn y Coed-duon yn 1986, â dwy sengl a dau albwm i rif un ac ennill prif "
        "Wobrau Brit ddwywaith. Canasant am wirfoddolwyr Cymru yn Sbaen, am Paul Robeson ac am Gapel Celyn a foddwyd, a "
        "llenwi Stadiwm y Mileniwm ar noson olaf yr ugeinfed ganrif.",
    lEn=["James Dean Bradfield, Nicky Wire, Sean Moore and Richey Edwards grew up together in Blackwood and Pontllanfraith "
         "and went to Oakdale Comprehensive. A Design for Life (1996), If You Tolerate This Your Children Will Be Next (1998) "
         "and the Manic Millennium concert of 1999 made them one of the great bands of Wales.",
         "In 2001 they became the first popular Western rock band to play in Cuba, and in 2016 they wrote Wales’s anthem for "
         "Euro 2016, Together Stronger. Their fifteenth studio album, Critical Thinking, came out in 2025."],
    lCy=["Tyfodd James Dean Bradfield, Nicky Wire, Sean Moore a Richey Edwards gyda’i gilydd yn y Coed-duon a "
         "Phontllan-fraith ac aethant i Ysgol Gyfun Oakdale. Gwnaeth A Design for Life (1996), If You Tolerate This Your "
         "Children Will Be Next (1998) a chyngerdd Manic Millennium 1999 hwy’n un o fandiau mawr Cymru.",
         "Yn 2001 hwy oedd y band roc poblogaidd Gorllewinol cyntaf i chwarae yng Nghiwba, ac yn 2016 ysgrifennwyd ganddynt "
         "anthem Cymru ar gyfer Ewro 2016, Together Stronger. Daeth eu pymthegfed albwm stiwdio, Critical Thinking, allan "
         "yn 2025."],
    photo=("Manic_Street_Preachers_-_Cardiff_June_2010.jpg", "The Manic Street Preachers playing in Cardiff, June 2010",
           "Y Manic Street Preachers yn chwarae yng Nghaerdydd, Mehefin 2010", "Andrew King, CC BY-SA 2.0"),
    town="blackwood",
    links=[("person-richey-edwards.html", "Richey Edwards", "Richey Edwards"),
           ("person-james-dean-bradfield.html", "James Dean Bradfield", "James Dean Bradfield"),
           ("town-blackwood.html", "Blackwood", "Coed-duon"),
           ("story-tryweryn.html", "Tryweryn and Capel Celyn", "Tryweryn a Chapel Celyn"),
           ("person-paul-robeson.html", "Paul Robeson", "Paul Robeson"),
           ("person-shirley-bassey.html", "Shirley Bassey", "Shirley Bassey")])

ROWS["stereophonics"] = dict(dates="formed 1992", en="Stereophonics", cy="Stereophonics",
    eEn="The band from Cwmaman", eCy="Y band o Gwmaman",
    bEn="Stereophonics began in 1992 as three friends from one street in Cwmaman, near Aberdare, and became the first band "
        "signed to V2. They have taken nine albums to number one, and Dakota (2005) is one of the best-loved songs ever "
        "made in Wales.",
    bCy="Dechreuodd Stereophonics yn 1992 fel tri ffrind o un stryd yng Nghwmaman, ger Aberdâr, a hwy oedd y band cyntaf i "
        "arwyddo i V2. Maent wedi mynd â naw albwm i rif un, ac mae Dakota (2005) yn un o’r caneuon mwyaf annwyl a wnaed "
        "erioed yng Nghymru.",
    lEn=["Kelly Jones, Richard Jones and Stuart Cable played the working men’s clubs of the valleys as Tragic Love Company "
         "before Word Gets Around (1997) made them the toast of Wales. Their homecomings at Cardiff Castle in 1998 and the "
         "Morfa Stadium in Swansea in 1999 are part of Welsh music history.",
         "Stuart Cable, who named the band, died in 2010 and is remembered with love. In 2025 Make ’Em Laugh, Make ’Em Cry, "
         "Make ’Em Wait became their ninth number one album."],
    lCy=["Chwaraeodd Kelly Jones, Richard Jones a Stuart Cable glybiau’r gweithwyr yn y cymoedd fel Tragic Love Company cyn "
         "i Word Gets Around (1997) eu gwneud yn arwyr Cymru. Mae eu cyngherddau gartref yng Nghastell Caerdydd yn 1998 ac "
         "yn Stadiwm Morfa yn Abertawe yn 1999 yn rhan o hanes cerddoriaeth Cymru.",
         "Bu farw Stuart Cable, a roddodd ei enw i’r band, yn 2010, ac fe’i cofir â chariad. Yn 2025 daeth Make ’Em Laugh, "
         "Make ’Em Cry, Make ’Em Wait yn nawfed albwm rhif un iddynt."],
    photo=("Stereophonics_@_Cardiff_City_Stadium.jpg", "Stereophonics at Cardiff City Stadium, 6 June 2010",
           "Stereophonics yn Stadiwm Dinas Caerdydd, 6 Mehefin 2010", "Andrew King (Watt_Dabney), CC BY-SA 2.0"),
    town="aberdare",
    links=[("person-kelly-jones.html", "Kelly Jones", "Kelly Jones"),
           ("town-aberdare.html", "Aberdare", "Aberdâr"),
           ("place-cardiff-castle.html", "Cardiff Castle", "Castell Caerdydd"),
           ("town-swansea.html", "Swansea", "Abertawe"),
           ("person-tom-jones.html", "Tom Jones", "Tom Jones"),
           ("topic-music.html", "Music in Wales", "Cerddoriaeth yng Nghymru")])
