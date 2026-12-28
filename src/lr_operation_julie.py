"""Operation Julie, mid Wales, 1976-77: a long read (story-operation-julie.html, /en/long-reads/operation-julie, /cy/erthyglau/operation-julie-tregaron).

Every source cited here was opened and read; no Wikipedia. Refused and left alone: Coflein, Y Lolfa, AmeriCymru, the BBC Mid Wales page of 2010, the Spectator
archive, the North Wales Chronicle. Lyn Ebenezer’s book was not read: Ebenezer speaks here only as quoted by the BBC and Vice.
17 February 1976: the meeting of chief constables at Brecon (Cambrian News). S4C dates the launch to March 1976.
Differences between the sources: ten forces (Daily Post, BBC 2016) or eleven (Cambrian News, BBC Hampshire); 87 addresses (BBC, Cambrian News) or 70 (S4C);
five o’clock (Vice) or six (S4C). The totals are the ones most of them print: 87 addresses, 120 arrests, 15 sentenced, 120 years.
No drug-making detail is given, on purpose. Living people: only what stands in the court record, in Parliament, or in interviews they gave for print.
"""
from lrkit import SA2, SA4, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("oj-")

_CAM = "https://cambrian-news.co.uk/news/inside-the-work-of-the-detective-who-cracked-a-massive-1970s-lsd-operation-656168"
_B16 = "https://www.bbc.co.uk/news/uk-wales-35963741"
_B11 = "https://www.bbc.co.uk/news/magazine-14052153"
_BH = "https://www.bbc.co.uk/news/uk-england-hampshire-37439797"
_DP = "https://www.dailypost.co.uk/news/north-wales-news/crime-files-reopened-how-machynlleth-11154033"
_S4C = "https://www.dailypost.co.uk/special-features/living-lie-accepted-y-ditectif-13050476"
_VI = "https://www.vice.com/en/article/a-fateful-hunt-for-a-buried-stash-of-the-greatest-lsd-ever-made/"
_TEL = "https://archive.org/details/cia-readingroom-document-cia-rdp82-00850r000100100015-3"
_HAN = "https://api.parliament.uk/historic-hansard/written-answers/1985/nov/11/operation-julie-sentences"
_WIL = "https://www.narpo-wilts.org.uk/files/History-Wilts-Const.pdf"
_CAD = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=17573"
_PCW = "https://www.peoplescollection.wales/items/1595236"
_DIS = "https://www.discoverceredigion.wales/areas-of-ceredigion/cambrian-mountains/communities-of-the-cambrian-mountains/llanddewi-brefi/"
_NAT = "https://nation.cymru/culture/inside-rock-musical-operation-julie-the-worlds-greatest-drug-bust"
_TOUR = "https://www.cambrian-news.co.uk/news/entertainment/operation-julie-to-return-to-aberystwyth-on-new-uk-tour-647407"
_TIW = "http://www.theatre-wales.co.uk/reviews/reviews_details.asp?offset=25&reviewID=5125"
_BLK = "https://blackd.substack.com/p/flashback-the-lsd-in-the-water-supply"
_HER = "https://www.herald.wales/?p=36121"

FIGS = {
    "oj-newinn": fig("Llanddewi-Brefi Village - The New Inn.jpg", "Roger Kidd", SA2,
        "The New Inn at Llanddewi Brefi, with the tower of St David’s church beyond. The villagers, the dealer and the undercover officers all drank here",
        "Y New Inn yn Llanddewi Brefi, a thŵr eglwys Dewi Sant y tu hwnt. Yma yr yfai’r pentrefwyr, y gwerthwr a’r heddlu cudd", 640, 453),
    "oj-tregaron": fig("Tregaron - geograph.org.uk - 210555.jpg", "Stephen McKay", SA2,
        "The square at Tregaron, with the statue of Henry Richard. The cottage that the police watched was near the town",
        "Y sgwâr yn Nhregaron, a’r cerflun o Henry Richard. Ger y dref yr oedd y bwthyn y bu’r heddlu’n ei wylio", 480, 640),
    "oj-mach": fig("Central Machynlleth, June 2016.jpg", "Celuici", SA4,
        "The clock tower at Machynlleth. A road accident near the town in 1975 gave the police their first clue",
        "Tŵr y cloc ym Machynlleth. Damwain ffordd ger y dref yn 1975 a roddodd ei gliw cyntaf i’r heddlu", 1280, 853),
}

CITES = dict([
    _src("camnews", "Cambrian News, DS Richie Parry", "Cambrian News, DS Richie Parry", "Daughter of detective who cracked 1970s LSD ring speaks about Operation Julie", "Cambrian News, interview with Lydia Jones", "Cambrian News, cyfweliad â Lydia Jones",
         "Richie Parry of Aberystwyth, the crash, the meeting at Brecon on 17 February 1976, the raids and the second search.",
         "Richie Parry o Aberystwyth, y ddamwain, y cyfarfod yn Aberhonddu ar 17 Chwefror 1976, y cyrchoedd a’r ail chwilio.", _CAM),
    _src("bbcwales", "BBC News Wales, 2016", "BBC News Wales, 2016", "Operation Julie: Forty years since mid Wales LSD bust", "Neil Prior, BBC News, 10 April 2016", "Neil Prior, BBC News, 10 Ebrill 2016",
         "Lyn Ebenezer’s memories, the sheep and the cable, Plas Llysyn, and the totals.", "Atgofion Lyn Ebenezer, y defaid a’r wifren, Plas Llysyn, a’r cyfansymiau.", _B16),
    _src("bbcmag", "BBC News Magazine, 2011", "BBC News Magazine, 2011", "Operation Julie: How an LSD raid began the war on drugs", "Jon Kelly, BBC News Magazine, 12 July 2011", "Jon Kelly, BBC News Magazine, 12 Gorffennaf 2011",
         "Dai Rees of Dyfed-Powys Police, the newcomers and their neighbours, and the sentences.", "Dai Rees o Heddlu Dyfed-Powys, y newydd-ddyfodiaid a’u cymdogion, a’r dedfrydau.", _B11),
    _src("bbcsolent", "BBC News, Stephen Bentley, 2016", "BBC News, Stephen Bentley, 2016", "Operation Julie: How I infiltrated a drugs gang", "Dominic Blake, BBC Radio Solent, 2 October 2016", "Dominic Blake, BBC Radio Solent, 2 Hydref 2016",
         "An undercover officer on Carno, Llanddewi Brefi and the price of the work.", "Heddwas cudd ar Garno, Llanddewi Brefi a phris y gwaith.", _BH),
    _src("dailypost", "Daily Post, 2016", "Daily Post, 2016", "Crime Files Reopened: How Machynlleth car crash led police to smash a world-wide drugs ring", "Eryl Crump, Daily Post, 10 April 2016", "Eryl Crump, Daily Post, 10 Ebrill 2016",
         "The training in Wiltshire, the farmhouse, the caravan at Carno, and the trial.", "Yr hyfforddi yn Wiltshire, y ffermdy, y garafán yng Ngharno, a’r achos llys.", _DP),
    _src("ditectif", "Y Ditectif, S4C, 2017", "Y Ditectif, S4C, 2017", "Y Ditectif: Operation Julie", "Daily Post, on the S4C programme of 23 May 2017, in Cymraeg and English", "Daily Post, ar raglen S4C, 23 Mai 2017, yn Gymraeg a Saesneg",
         "Dai Rees and David Redrup on the strain and the pride, and what was found.", "Dai Rees a David Redrup ar y straen a’r balchder, a’r hyn a gafwyd.", _S4C),
    _src("zadeh", "Joe Zadeh, Vice, 2017", "Joe Zadeh, Vice, 2017", "Llanddewi Brefi forty years on", "Joe Zadeh, Vice, 3 October 2017", "Joe Zadeh, Vice, 3 Hydref 2017",
         "The New Inn, the villagers’ memories, and Lyn Ebenezer on the morning of the raid.", "Y New Inn, atgofion y pentrefwyr, a Lyn Ebenezer ar fore’r cyrch.", _VI),
    _src("telegraph", "Daily Telegraph, 1979", "Daily Telegraph, 1979", "Hidden Cache of ‘Operation Julie’ Drugs Located", "Charles Nevin, The Daily Telegraph, 12 September 1979, page 1, reprinted in a report now in the CIA Reading Room, Internet Archive", "Charles Nevin, The Daily Telegraph, 12 Medi 1979, tudalen 1, a ailargraffwyd mewn adroddiad sydd bellach yn Ystafell Ddarllen y CIA, Internet Archive",
         "The million tablets in a Bedfordshire wood, and the sentences of March 1978.", "Y miliwn o dabledi mewn coedwig yn Swydd Bedford, a dedfrydau Mawrth 1978.", _TEL),
    _src("hansard", "Hansard, 11 November 1985", "Hansard, 11 Tachwedd 1985", "Operation Julie (Sentences)", "House of Commons written answers, vol 86 c32W", "Atebion ysgrifenedig Tŷ’r Cyffredin, cyf. 86 c32W",
         "The Government on the sentences, parole and the change in the law.", "Y Llywodraeth ar y dedfrydau, parôl a’r newid yn y gyfraith.", _HAN),
    _src("wiltshire", "Paul Sample, Wiltshire Constabulary", "Paul Sample, Heddlu Wiltshire", "The History of Wiltshire Constabulary 1839-2003", "Paul Sample, second edition, pages 51 and 76", "Paul Sample, ail argraffiad, tudalennau 51 a 76",
         "The operations room at Swindon, and women officers after the Act of 1975.", "Yr ystafell reoli yn Swindon, a’r heddweision benywaidd ar ôl Deddf 1975.", _WIL),
    _src("cadw", "Cadw, Plas Llysyn", "Cadw, Plas Llysyn", "Plas Llysyn, Carno", "Cadw, listed building 17573", "Cadw, adeilad rhestredig 17573",
         "The house, its rebuilding and its dividing in 1977.", "Y tŷ, ei ailadeiladu a’i rannu yn 1977.", _CAD),
    _src("carno", "People’s Collection Wales, Carno", "Casgliad y Werin Cymru, Carno", "Trefeglwys, Llawryglyn, and Carno", "People’s Collection Wales", "Casgliad y Werin Cymru",
         "Laura Ashley and the factory at Carno.", "Laura Ashley a’r ffatri yng Ngharno.", _PCW),
    _src("discover", "Discover Ceredigion", "Darganfod Ceredigion", "Llanddewi Brefi", "Discover Ceredigion, Ceredigion County Council", "Darganfod Ceredigion, Cyngor Sir Ceredigion",
         "The church, the drovers, the inns, and Operation Julie in the village’s own story.", "Yr eglwys, y porthmyn, y tafarnau, ac Operation Julie yn hanes y pentref.", _DIS),
    _src("nation", "Nation.Cymru, 2022", "Nation.Cymru, 2022", "Inside rock musical Operation Julie", "Nation.Cymru, 30 July 2022", "Nation.Cymru, 30 Gorffennaf 2022",
         "How Geinor Styles gathered the memories of both sides.", "Sut y casglodd Geinor Styles atgofion y ddwy ochr.", _NAT),
    _src("tour", "Cambrian News, the tour of 2024", "Cambrian News, taith 2024", "Operation Julie to return to Aberystwyth on new UK tour", "Cambrian News, 2023", "Cambrian News, 2023",
         "The sold-out summer of 2022 and the dates of 2024.", "Haf llawn 2022 a dyddiadau 2024.", _TOUR),
    _src("theatre", "Theatre in Wales, 2022", "Theatre in Wales, 2022", "Audience on Its Feet in Applause & Cheering", "Theatre in Wales, review from Aberystwyth, 4 August 2022", "Theatre in Wales, adolygiad o Aberystwyth, 4 Awst 2022",
         "The show, its three strands and its first audiences.", "Y sioe, ei thri edefyn a’i chynulleidfaoedd cyntaf.", _TIW),
    _src("obrien", "Patrick O’Brien, Cambrian News reporter", "Patrick O’Brien, gohebydd y Cambrian News", "The LSD in the Water Supply Myth", "David Black, with a letter from Patrick O’Brien", "David Black, gyda llythyr oddi wrth Patrick O’Brien",
         "The newspaper stories of 1978, and what a local reporter thought of it all.", "Straeon papur newydd 1978, a barn gohebydd lleol am y cyfan.", _BLK),
    _src("herald", "Herald.Wales, 2017", "Herald.Wales, 2017", "Increased police patrols in village following drug stash claim", "Tom Sinclair, Herald.Wales, June 2017", "Tom Sinclair, Herald.Wales, Mehefin 2017",
         "Dyfed-Powys Police on Carno.", "Heddlu Dyfed-Powys ar Garno.", _HER),
])

TITLE = "Operation Julie: The Secret Police Watch on Tregaron, 1976–77"
TITLE_CY = "Operation Julie: Gwylio Cudd yr Heddlu yn Nhregaron, 1976–77"

P_EN = _own([
    "On 17 February 1976 a number of chief constables met at Brecon, with senior officers of the drug squads. They agreed to put their men together in one force.[[camnews]] There had never been a combined drugs operation in Britain before.[[camnews,dailypost]]",
    "It had no name yet. For the next thirteen months its officers lived on the hills of mid Wales with their hair growing long, and hardly anybody knew who they were.[[bbcmag,bbcwales]] The people of Tregaron, Llanddewi Brefi and Carno met them on the road and in the pub. They heard the truth one Saturday in March 1977, with the rest of the world.",
    "|| Began | 17 February 1976, at a meeting in Brecon",
    "|| Places | Tregaron and Llanddewi Brefi in Ceredigion, and Carno in Powys",
    "|| Named after | Sergeant Julie Taylor of Wiltshire",
    "|| The raids | 26 March 1977, with about 800 officers",
    "|| The trial | Bristol Crown Court, 1978: fifteen people, about 120 years in prison",
    "|| On the stage | Theatr na nÓg and Aberystwyth Arts Centre, 2022 and 2024",
    "## The Red Range Rover",
    "The clue came from an Aberystwyth man. Detective Sergeant Richie Parry was born in the town, and in 1975 he was watching for a red Range Rover. He had asked Don Evans, who used to be in the drugs squad with him and was now a traffic inspector with Dyfed-Powys, to tell him at once if a car like that was ever in any kind of incident.[[camnews]]",
    "Then the control room rang. There had been an accident near Machynlleth between a red Range Rover and a Mini estate. A woman in the Mini had been killed, and a minister was badly hurt.[[camnews,dailypost]]",
    "!! oj-mach",
    "The Range Rover belonged to Richard Kemp, a chemist, who lived in a cottage near Tregaron. Parry searched the car. In it were six torn pieces of paper, and when they were put together they made the name of a chemical. It was one that was used in making the drug LSD.[[camnews,dailypost]]",
    "Kemp was already known to the police in the Thames Valley. He had made the drug in Cambridge with an American writer, David Solomon. Then the group quarrelled, and in 1973 the two of them moved to west Wales.[[dailypost,bbcmag]] The others stayed in London and carried on there. So there were two gangs now, and the police had to find both.[[bbcwales]]",
    "## Why the Hills",
    "Ceredigion was cheap and it was beautiful, and a good many young people from the cities had come to live there. A few more did not stand out.[[bbcmag]] Llanddewi Brefi had been used to visitors for a very long time. The drovers used to gather there, and their cattle were shod in the village before they went over the mountain to market. There were twelve inns for them once. Two are left.[[discover]]",
    "It is quiet country. Cwm Brefi was one of the last valleys to have electricity, and the parish is one of the largest in Wales, with very few people per square mile.[[discover]] The county’s own guide to the village says that it must have seemed the perfect place to hide an illicit business.[[discover]]",
    "The newcomers had jobs, and they talked to their neighbours, and in the pub they paid for their round.[[bbcmag]] Kemp’s partner, Christine Bott, was a doctor, and she bred goats.[[nation]] Patrick O’Brien, who was a reporter on the Cambrian News, knew the two of them. He had not ‘the faintest clue about their secret life’, he wrote afterwards.[[obrien]]",
    "## The Bird-Watchers",
    "Twenty-eight officers were picked from ten forces. In April 1976 they were sent to Wiltshire and taught how to watch without being seen.[[dailypost]] The man in charge was Dick Lee, of the Thames Valley drugs squad.[[camnews]] He told as few people as he could. He was afraid of corruption in the Metropolitan Police, and he was afraid of loose talk in the country police stations too.[[bbcsolent]] So the local constables were not told.[[bbcwales]]",
    "Within a month some of them had moved into a farmhouse at Tregaron. Kemp’s cottage could be seen from the windows.[[camnews]] The neighbours noticed them, of course. They thought that they were bird-watchers.[[dailypost]]",
    "!! oj-tregaron",
    "Dai Rees was thirty-five, and an inspector in the drugs squad of Dyfed-Powys. ‘We grew long hair, we wore jeans, we looked quite scruffy,’ he said. ‘To have worn a stiff collar and tie would have been impossible.’[[bbcmag,ditectif]]",
    "Listening devices were hidden at Kemp’s house. One day all that the officers could hear on them was Radio Cymru, and it went on for the whole of the day. Sheep had been at the equipment and gnawed it through.[[bbcwales]]",
    "There was a different trouble at Llanddewi Brefi. The officers there were a group of men keeping company together, and people had begun to talk.[[bbcwales]] So women officers were brought in. One was a sergeant from Wiltshire, Julie Taylor, and it was her name that was given to the operation.[[bbcwales,dailypost]] It was still a new thing for a policewoman to do such work. It was only after the Sex Discrimination Act of 1975 that the women of the Wiltshire force had been put on duty at all hours with the men.[[wiltshire]]",
    "## The Old House at Carno",
    "Kemp was often on the road. From Tregaron he drove fifty miles to Carno, and he did it so regularly that the officers began to write it down.[[bbcwales,dailypost]]",
    "Carno is a village on the road between Newtown and Machynlleth. Laura Ashley had come to live in mid Wales in 1961, and the main factory for her fabrics was at Carno, where the railway station had been.[[carno]] On the south side of the road a private drive goes up to Plas Llysyn. It is a stone house with gables, which was built again before 1849 out of an older one, and the kitchen has beams that are probably from the house that was there before.[[cadw]] An American had bought it.[[dailypost]]",
    "The police put an old caravan near it and wrote down who came and who went.[[dailypost]] Most of it was ‘utterly boring’, said Stephen Bentley, who was one of them. At last it was decided to go in. They had nothing to do it with, and so they went to Woolworths and bought hammers, screwdrivers and rubber gloves.[[bbcsolent]]",
    "They took a little water from the cellar and sent it to be tested. It matched the LSD that the police had seized before.[[dailypost,bbcwales]]",
    "So there was proof about one house. It was not the end of the work. There were still the people who sold the drug, and there was another laboratory, in Greater London, that belonged to the other side of the quarrel.[[bbcsolent,dailypost]]",
    "## Two Strangers at the New Inn",
    "In June 1976 Bentley and another detective, Eric Wright, came to Llanddewi Brefi in a Transit van with flowers painted on it. They had stopped shaving. They called themselves Steve Jackson and Eric Walker, and they said that they dealt in second-hand cars and were looking for a brother who had run away from court.[[bbcsolent]]",
    "The man they had been sent to watch lived in the main street. Alston Hughes had bought a cottage there in 1971. Everybody called him Smiles, and he played for the darts team.[[zadeh]] He was one of the chief sellers, and he was sent to prison for eight years in the end.[[dailypost]]",
    "!! oj-newinn",
    "They all met at the New Inn. On a busy night there would be the people of the village, and the dealer and his friends, and the two detectives playing darts with him.[[zadeh]] Bentley and Wright made themselves useful. Wright could handle a chainsaw, so they cleared trees for people, and they moved furniture in the van. Once a piano went flying out of the back of it.[[bbcsolent]]",
    "The village constable knew nothing. Once Bentley shouted abuse at him, so that the others would think the better of him for it. The constable drew his truncheon and chased the whole company out of the pub.[[bbcsolent]]",
    "It lasted for months, and it was hard. They hardly heard from their families.[[bbcsolent]] David Redrup, a detective sergeant from Barry who was on the same operation, told nobody about it but his wife, and forty years went by before he spoke of it in public. What he remembered was the ‘pure stress’ of it.[[ditectif]] Bentley liked the man whom he was deceiving, and it cost him dearly. He did not stay in the police.[[bbcsolent]]",
    "They were called out of the village in February 1977. There was evidence enough.[[bbcsolent]]",
    "## A Saturday in March",
    "The nerve centre was the operations room at Swindon police headquarters.[[wiltshire]] The day was 26 March 1977. Before dawn about eight hundred officers went out to houses all over Wales and England, and within minutes there were people under arrest.[[ditectif,camnews,bbcmag]]",
    "In Llanddewi Brefi a door was kicked in on the main street at that hour of the morning.[[zadeh]] The police found £14,000 there in a cereal box, and a million tablets in a rubbish heap.[[ditectif]] At the cottage near Tregaron there was a package with £11,000 in it. At Carno the equipment of a laboratory was dug out of a well.[[camnews,dailypost]]",
    "Lyn Ebenezer was a freelance journalist in the district, and he was one of the first reporters to get there. It was about eleven o’clock, and cold. The neighbours were on their doorsteps watching, and they told him that they had known all along that something was going on. They hadn’t known a thing, he said, laughing, forty years afterwards.[[zadeh,bbcwales]]",
    "He had been as blind as they were. ‘The dealers and the police would all be drinking in the pub together …’, he told the BBC, ‘so when the raids finally came we all had one hell of a shock.’ If anybody had looked like a drug dealer to him, it was the policemen.[[bbcwales]]",
    "By the end of the year 87 addresses had been searched, in Wales and London and Cambridge and France, and 120 people had been arrested.[[bbcwales]] And the officers were not done with Tregaron. On 1 December they went back to the cottage and dug, and they brought up a large plastic box. It held enough of the drug for six and a half million doses.[[camnews]] The reports have never agreed on what the whole of it was worth. One says six and a half million pounds, and another says a hundred million.[[dailypost,nation]]",
    "## The Court at Bristol",
    "Fifteen people came before the Crown Court at Bristol in 1978. It took the prosecution a month to set out what the police had found.[[dailypost]] Kemp pleaded guilty. In March he was sentenced to thirteen years, and so was the man who had run the London side. Christine Bott was given nine. The shortest sentence was two years, and between them the fifteen had about a hundred and twenty.[[telegraph,bbcmag,dailypost]]",
    "Dai Rees looked back on it with pride. It was a team of lads who had done it, he said, and he felt as if he had won the Triple Crown.[[ditectif]] He had no doubt that they were right. Every force in the country knew of people who had ended up in mental hospitals because of LSD. But they were clever people, and it was a waste. When you see them going down the stairs from the dock, he said, ‘you don’t leap around with joy’.[[bbcmag]]",
    "The two chief networks were gone, and between them they had been thought to supply up to nine-tenths of the LSD in Britain.[[bbcwales]] The police forces had seen what they could do if they worked as one, and later inquiries were run in the same way.[[bbcmag]] Parliament had not forgotten it. In November 1985 a member asked how long the prisoners had really served, and the Home Office minister answered him. The most that a judge could give at the time of the trial was fourteen years, he said. For the same crime it was now life.[[hansard]]",
    "## A Wood in Bedfordshire",
    "Something was still missing. A million tablets had never been found. Then detectives who were working on another case were told of them, and in September 1979 the police dug them up in a wood in Bedfordshire.[[telegraph]]",
    "But a story like that does not stop. In June 2017 a former detective said that there might be more of it hidden near Carno. Dyfed-Powys Police sent extra patrols to the village, told the people who live at Plas Llysyn to expect strangers, and gave warning that anybody who went looking for drugs to sell would be dealt with firmly.[[herald]] The old house had been divided into three homes in 1977, the year of the raid.[[cadw]] It was only a place where people lived.",
    "## What the Villages Say",
    "They do not all say the same. A woman who was a teenager in Llanddewi Brefi at the time told a reporter in 2017 that they had been quite naive. An Englishman in a velvet jacket called Smiles ought to have made them wonder, but the village was a melting pot in those days, and nobody asked. She said, too, that not everyone there likes to hear people talk about it.[[zadeh]]",
    "Ebenezer wrote a book on it, and there is an edition in Cymraeg as well. He was not sure that so much good had been done, for the dealers who came afterwards were a nastier breed, he said.[[bbcwales]] Patrick O’Brien thought differently. He had known Kemp and Bott, and he had printed some of what Kemp wrote in prison, and still he said that everyone who made and sold the drug was ‘potentially dicing with people’s lives’. That people should make a glamorous story of it he found pretty crass.[[obrien]]",
    "There have been songs and plays about it all the same. The Clash had a song about Julie who had been working for the drug squad.[[bbcmag]] And on 30 July 2022 a musical play called Operation Julie opened at Aberystwyth Arts Centre. Theatr na nÓg had made it with the Arts Centre, with parts of it in Cymraeg, and before she wrote it Geinor Styles went to talk to people from both sides. One was the man called Smiles. Another was Anne Parry, the widow of the sergeant who had searched the Range Rover.[[nation]]",
    "The New Inn was on the stage, and the old house at Carno, and Aberystwyth police station. When it was over the audience got to its feet.[[theatre]] The seats were sold out that summer, and in April 2024 it came back to Aberystwyth and then went on to Newport, Carmarthen, Brecon, Bangor and Crewe.[[tour]]",
    "## A Need to Know",
    "Richie Parry did not live to see himself played by an actor. He never said much about his work at home. He kept to a ‘need to know basis’, and it was on the day of his funeral that his daughters learned about some of the things that he had done.[[camnews]] They were nervous when they took their seats in the theatre. It was ‘a joy from start to finish’, his daughter Lydia said, and he would have loved the music.[[camnews]]",
    "In Brecon the play had four nights, in the first week of May.[[tour]] Forty-eight years earlier, in that same town, the chief constables had sat down and agreed to share their men. The secret was kept for thirteen months. In Tregaron and Llanddewi Brefi and Carno people have been talking about it ever since.",
])

P_CY = _own([
    "Ar 17 Chwefror 1976 cyfarfu nifer o brif gwnstabliaid yn Aberhonddu, gydag uwch swyddogion y sgwadiau cyffuriau. Cytunwyd i roi eu dynion at ei gilydd yn un llu.[[camnews]] Ni fu ymgyrch gyffuriau ar y cyd ym Mhrydain erioed o’r blaen.[[camnews,dailypost]]",
    "Nid oedd iddi enw eto. Am y tri mis ar ddeg nesaf bu ei swyddogion yn byw ar fryniau canolbarth Cymru a’u gwallt yn tyfu’n hir, a phrin fod neb yn gwybod pwy oeddent.[[bbcmag,bbcwales]] Byddai pobl Tregaron, Llanddewi Brefi a Charno yn eu cyfarfod ar y ffordd ac yn y dafarn. Clywsant y gwir un dydd Sadwrn ym mis Mawrth 1977, yr un pryd â gweddill y byd.",
    "|| Dechrau | 17 Chwefror 1976, mewn cyfarfod yn Aberhonddu",
    "|| Lleoedd | Tregaron a Llanddewi Brefi yng Ngheredigion, a Charno ym Mhowys",
    "|| Enwyd ar ôl | Y Rhingyll Julie Taylor o Wiltshire",
    "|| Y cyrchoedd | 26 Mawrth 1977, gyda thua 800 o heddweision",
    "|| Yr achos llys | Llys y Goron Bryste, 1978: pymtheg o bobl, tua 120 mlynedd o garchar",
    "|| Ar y llwyfan | Theatr na nÓg a Chanolfan y Celfyddydau Aberystwyth, 2022 a 2024",
    "## Y Range Rover Coch",
    "Gŵr o Aberystwyth a gafodd y cliw. Yn y dref y ganed y Ditectif Ringyll Richie Parry, ac yn 1975 roedd yn cadw llygad am Range Rover coch. Roedd wedi gofyn i Don Evans, a fu yn y sgwad gyffuriau gydag ef ac a oedd bellach yn arolygydd traffig gyda Dyfed-Powys, roi gwybod iddo ar unwaith os byddai car felly mewn unrhyw fath o ddigwyddiad.[[camnews]]",
    "Yna ffoniodd yr ystafell reoli. Bu damwain ger Machynlleth rhwng Range Rover coch a Mini estate. Roedd menyw yn y Mini wedi’i lladd, a gweinidog wedi’i anafu’n ddrwg.[[camnews,dailypost]]",
    "!! oj-mach",
    "Richard Kemp oedd biau’r Range Rover, cemegydd a oedd yn byw mewn bwthyn ger Tregaron. Chwiliodd Parry’r car. Ynddo roedd chwe darn o bapur wedi’u rhwygo, ac o’u rhoi at ei gilydd rhoddent enw cemegyn. Un a ddefnyddid i wneud y cyffur LSD ydoedd.[[camnews,dailypost]]",
    "Roedd heddlu Dyffryn Tafwys yn gwybod am Kemp yn barod. Roedd wedi gwneud y cyffur yng Nghaergrawnt gydag awdur o America, David Solomon. Yna aeth yn ffrae yn y grŵp, ac yn 1973 symudodd y ddau i orllewin Cymru.[[dailypost,bbcmag]] Arhosodd y lleill yn Llundain a dal ati yno. Felly roedd dau griw bellach, a rhaid oedd i’r heddlu gael hyd i’r ddau.[[bbcwales]]",
    "## Pam y Bryniau",
    "Roedd Ceredigion yn rhad ac yn hardd, ac roedd cryn nifer o bobl ifanc o’r dinasoedd wedi dod yno i fyw. Nid oedd ychydig rhagor yn tynnu sylw.[[bbcmag]] Roedd Llanddewi Brefi wedi hen arfer ag ymwelwyr. Yno y byddai’r porthmyn yn ymgasglu, a phedolid eu gwartheg yn y pentref cyn mynd dros y mynydd i’r farchnad. Bu yno ddeuddeg tafarn ar eu cyfer unwaith. Mae dwy ar ôl.[[discover]]",
    "Gwlad dawel ydyw. Cwm Brefi oedd un o’r cymoedd olaf i gael trydan, ac mae’r plwyf ymhlith y mwyaf yng Nghymru, gydag ychydig iawn o bobl i bob milltir sgwâr.[[discover]] Mae’n rhaid ei fod yn ymddangos yn lle perffaith i guddio busnes anghyfreithlon, medd tudalen y sir ei hun am y pentref.[[discover]]",
    "Roedd gan y newydd-ddyfodiaid swyddi, a byddent yn siarad â’u cymdogion, ac yn y dafarn yn talu am eu rownd.[[bbcmag]] Meddyg oedd partner Kemp, Christine Bott, ac roedd yn magu geifr.[[nation]] Roedd Patrick O’Brien, a oedd yn ohebydd ar y Cambrian News, yn adnabod y ddau. Ysgrifennodd wedyn nad oedd ganddo’r syniad lleiaf am eu bywyd cudd.[[obrien]]",
    "## Y Gwylwyr Adar",
    "Dewiswyd wyth ar hugain o swyddogion o ddeg heddlu. Ym mis Ebrill 1976 anfonwyd hwy i Wiltshire a’u dysgu sut i wylio heb gael eu gweld.[[dailypost]] Dick Lee, o sgwad gyffuriau Dyffryn Tafwys, oedd wrth y llyw.[[camnews]] Dywedodd wrth gyn lleied o bobl ag y gallai. Roedd arno ofn llygredd yn Heddlu Llundain, ac roedd arno ofn siarad gwag yng ngorsafoedd heddlu’r wlad hefyd.[[bbcsolent]] Felly ni ddywedwyd dim wrth y cwnstabliaid lleol.[[bbcwales]]",
    "O fewn mis roedd rhai ohonynt wedi symud i ffermdy yn Nhregaron. Gellid gweld bwthyn Kemp o’r ffenestri.[[camnews]] Sylwodd y cymdogion arnynt, wrth gwrs. Gwylwyr adar oeddent, yn eu tyb hwy.[[dailypost]]",
    "!! oj-tregaron",
    "Roedd Dai Rees yn dri deg pump, ac yn arolygydd yn sgwad gyffuriau Dyfed-Powys. Tyfodd y dynion eu gwallt yn hir, meddai, a gwisgo jîns, ac roedd golwg ddigon blêr arnynt. Amhosibl fyddai gwisgo coler galed a thei.[[bbcmag,ditectif]]",
    "Cuddiwyd dyfeisiau clustfeinio yn nhŷ Kemp. Un diwrnod y cwbl a glywai’r swyddogion arnynt oedd Radio Cymru, ac felly y bu hi drwy’r dydd. Roedd defaid wedi bod wrth yr offer ac wedi’i gnoi drwodd.[[bbcwales]]",
    "Helynt arall oedd yn Llanddewi Brefi. Criw o ddynion yn cadw cwmni i’w gilydd oedd y swyddogion yno, ac roedd pobl wedi dechrau siarad.[[bbcwales]] Felly daethpwyd â merched o’r heddlu i mewn. Un ohonynt oedd rhingyll o Wiltshire, Julie Taylor, a’i henw hi a roddwyd ar yr ymgyrch.[[bbcwales,dailypost]] Peth newydd o hyd oedd i blismones wneud gwaith o’r fath. Dim ond ar ôl Deddf Gwahaniaethu ar sail Rhyw 1975 y rhoddwyd merched heddlu Wiltshire ar ddyletswydd bob awr o’r dydd gyda’r dynion.[[wiltshire]]",
    "## Yr Hen Dŷ yng Ngharno",
    "Roedd Kemp ar y ffordd yn aml. O Dregaron gyrrai hanner can milltir i Garno, a gwnâi hynny mor gyson nes i’r swyddogion ddechrau ei nodi.[[bbcwales,dailypost]]",
    "Pentref ar y ffordd rhwng y Drenewydd a Machynlleth yw Carno. Roedd Laura Ashley wedi dod i fyw i’r canolbarth yn 1961, ac yng Ngharno, lle bu’r orsaf reilffordd, yr oedd y brif ffatri i’w defnyddiau.[[carno]] Ar ochr ddeheuol y ffordd mae lôn breifat yn arwain i Blas Llysyn. Tŷ carreg â thalcenni ydyw, a ailgodwyd cyn 1849 o dŷ hŷn, ac mae trawstiau yn y gegin sy’n dod, yn ôl pob tebyg, o’r tŷ a oedd yno o’r blaen.[[cadw]] Americanwr oedd wedi’i brynu.[[dailypost]]",
    "Gosododd yr heddlu hen garafán gerllaw a nodi pwy a ddôi a phwy a âi.[[dailypost]] Roedd y rhan fwyaf o’r gwaith yn gwbl ddiflas, meddai Stephen Bentley, a oedd yn un ohonynt. O’r diwedd penderfynwyd mynd i mewn. Nid oedd ganddynt ddim at y gwaith, ac felly aethant i Woolworths a phrynu morthwylion, sgriwdreifers a menig rwber.[[bbcsolent]]",
    "Cymerasant ychydig ddŵr o’r seler a’i anfon i’w brofi. Roedd yn cyfateb i’r LSD yr oedd yr heddlu wedi’i gipio o’r blaen.[[dailypost,bbcwales]]",
    "Felly roedd prawf am un tŷ. Nid dyna ddiwedd y gwaith. Roedd y bobl a werthai’r cyffur ar ôl o hyd, ac roedd labordy arall, yn Llundain Fwyaf, a berthynai i ochr arall y ffrae.[[bbcsolent,dailypost]]",
    "## Dau Ddieithryn yn y New Inn",
    "Ym mis Mehefin 1976 daeth Bentley a ditectif arall, Eric Wright, i Landdewi Brefi mewn fan Transit â blodau wedi’u peintio arni. Roeddent wedi rhoi’r gorau i eillio. Steve Jackson ac Eric Walker oedd eu henwau, meddent, ac roeddent yn gwerthu ceir ail-law ac yn chwilio am frawd a oedd wedi ffoi o’r llys.[[bbcsolent]]",
    "Yn y brif stryd yr oedd y dyn yr anfonwyd hwy i’w wylio yn byw. Roedd Alston Hughes wedi prynu bwthyn yno yn 1971. Smiles oedd enw pawb arno, a chwaraeai i’r tîm dartiau.[[zadeh]] Roedd yn un o’r prif werthwyr, ac yn y diwedd anfonwyd ef i’r carchar am wyth mlynedd.[[dailypost]]",
    "!! oj-newinn",
    "Yn y New Inn y byddai pawb yn cyfarfod. Ar noson brysur byddai pobl y pentref yno, a’r gwerthwr a’i ffrindiau, a’r ddau dditectif yn chwarae dartiau gydag ef.[[zadeh]] Gwnaeth Bentley a Wright eu hunain yn ddefnyddiol. Gallai Wright drin llif gadwyn, ac felly byddent yn clirio coed i bobl, ac yn symud dodrefn yn y fan. Unwaith saethodd piano allan drwy’r cefn.[[bbcsolent]]",
    "Ni wyddai cwnstabl y pentref ddim. Unwaith gwaeddodd Bentley eiriau cas arno, er mwyn i’r lleill feddwl yn well ohono. Tynnodd y cwnstabl ei bastwn ac erlid y cwmni i gyd o’r dafarn.[[bbcsolent]]",
    "Parhaodd am fisoedd, ac roedd yn galed. Prin y clywent gan eu teuluoedd.[[bbcsolent]] Ni ddywedodd David Redrup, ditectif ringyll o’r Barri a oedd ar yr un ymgyrch, air wrth neb ond ei wraig, ac aeth deugain mlynedd heibio cyn iddo sôn am y peth yn gyhoeddus. Pwysau’r ymgyrch a gofiai.[[ditectif]] Roedd Bentley’n hoff o’r dyn yr oedd yn ei dwyllo, a thalodd yn ddrud. Nid arhosodd yn yr heddlu.[[bbcsolent]]",
    "Galwyd hwy o’r pentref ym mis Chwefror 1977. Roedd digon o dystiolaeth.[[bbcsolent]]",
    "## Dydd Sadwrn ym Mis Mawrth",
    "Y ganolfan oedd yr ystafell reoli ym mhencadlys yr heddlu yn Swindon.[[wiltshire]] Y diwrnod oedd 26 Mawrth 1977. Cyn y wawr aeth tua wyth gant o heddweision allan i dai ledled Cymru a Lloegr, ac o fewn munudau roedd pobl wedi’u harestio.[[ditectif,camnews,bbcmag]]",
    "Yn Llanddewi Brefi ciciwyd drws i mewn yn y brif stryd yr awr honno o’r bore.[[zadeh]] Yno cafodd yr heddlu £14,000 mewn bocs grawnfwyd, a miliwn o dabledi mewn tomen.[[ditectif]] Yn y bwthyn ger Tregaron roedd pecyn ac £11,000 ynddo. Yng Ngharno cloddiwyd offer labordy allan o ffynnon.[[camnews,dailypost]]",
    "Newyddiadurwr ar ei liwt ei hun yn y cylch oedd Lyn Ebenezer, ac roedd ymhlith y gohebwyr cyntaf i gyrraedd. Tuag un ar ddeg o’r gloch oedd hi, ac yn oer. Roedd y cymdogion ar garreg y drws yn gwylio, a dywedasant wrtho eu bod yn gwybod o’r dechrau fod rhywbeth ar droed. Ni wyddent ddim byd o gwbl, meddai dan chwerthin, ddeugain mlynedd wedyn.[[zadeh,bbcwales]]",
    "Bu yntau mor ddall â hwythau. Byddai’r gwerthwyr a’r heddlu i gyd yn yfed gyda’i gilydd yn y dafarn, meddai wrth y BBC, ac felly pan ddaeth y cyrchoedd o’r diwedd cafodd pawb andros o sioc. Os oedd golwg gwerthwr cyffuriau ar neb, yn ei farn ef, y plismyn oedd y rheini.[[bbcwales]]",
    "Erbyn diwedd y flwyddyn roedd 87 o gyfeiriadau wedi’u chwilio, yng Nghymru a Llundain a Chaergrawnt a Ffrainc, a 120 o bobl wedi’u harestio.[[bbcwales]] Ac nid oedd y swyddogion wedi gorffen â Thregaron. Ar 1 Rhagfyr aethant yn ôl i’r bwthyn a chloddio, a chodi blwch plastig mawr. Roedd ynddo ddigon o’r cyffur ar gyfer chwe miliwn a hanner o ddognau.[[camnews]] Nid yw’r adroddiadau erioed wedi cytuno faint oedd gwerth y cyfan. Chwe miliwn a hanner o bunnoedd, medd un, a chan miliwn, medd un arall.[[dailypost,nation]]",
    "## Y Llys ym Mryste",
    "Daeth pymtheg o bobl gerbron Llys y Goron ym Mryste yn 1978. Cymerodd yr erlyniad fis i osod allan yr hyn yr oedd yr heddlu wedi’i gael.[[dailypost]] Plediodd Kemp yn euog. Ym mis Mawrth dedfrydwyd ef i dair blynedd ar ddeg, a’r un fath i’r dyn a fu’n rhedeg yr ochr yn Llundain. Cafodd Christine Bott naw. Dwy flynedd oedd y ddedfryd fyrraf, a rhyngddynt cafodd y pymtheg tua chant ac ugain.[[telegraph,bbcmag,dailypost]]",
    "Â balchder yr edrychai Dai Rees yn ôl. Tîm o fechgyn a’i gwnaeth, meddai, ac roedd fel pe bai wedi ennill y Goron Driphlyg.[[ditectif]] Nid oedd ganddo amheuaeth nad oeddent yn iawn. Gwyddai pob heddlu yn y wlad am bobl a oedd wedi mynd i ysbytai meddwl o achos LSD. Ond pobl alluog oeddent, a gwastraff ydoedd. Nid neidio o lawenydd a wna neb, meddai, wrth eu gweld yn mynd i lawr y grisiau o’r doc.[[bbcmag]]",
    "Roedd y ddau brif rwydwaith wedi mynd, a’r gred oedd eu bod rhyngddynt yn cyflenwi hyd at naw rhan o ddeg o’r LSD ym Mhrydain.[[bbcwales]] Roedd yr heddluoedd wedi gweld beth y gallent ei wneud o weithio fel un, a chynhaliwyd ymchwiliadau diweddarach yn yr un modd.[[bbcmag]] Nid oedd y Senedd yn Llundain wedi anghofio. Ym mis Tachwedd 1985 gofynnodd aelod am faint yr oedd y carcharorion wedi bod dan glo mewn gwirionedd, ac atebodd gweinidog y Swyddfa Gartref ef. Pedair blynedd ar ddeg oedd y mwyaf y gallai barnwr ei roi adeg yr achos, meddai. Carchar am oes ydoedd bellach am yr un drosedd.[[hansard]]",
    "## Coedwig yn Swydd Bedford",
    "Roedd rhywbeth ar goll o hyd. Ni chafwyd hyd i filiwn o dabledi. Yna cafodd ditectifs a oedd yn gweithio ar achos arall wybod amdanynt, ac ym mis Medi 1979 cloddiodd yr heddlu hwy o’r ddaear mewn coedwig yn Swydd Bedford.[[telegraph]]",
    "Ond nid yw stori fel honno’n peidio. Ym mis Mehefin 2017 dywedodd cyn-dditectif y gallai fod rhagor wedi’i guddio ger Carno. Anfonodd Heddlu Dyfed-Powys batrolau ychwanegol i’r pentref, dweud wrth y bobl sy’n byw ym Mhlas Llysyn am ddisgwyl dieithriaid, a rhybuddio y byddent yn llym â phwy bynnag a âi i chwilio am gyffuriau i’w gwerthu.[[herald]] Roedd yr hen dŷ wedi’i rannu’n dri chartref yn 1977, blwyddyn y cyrch.[[cadw]] Dim ond lle i bobl fyw ydoedd.",
    "## Barn y Pentrefi",
    "Nid yr un peth a ddywed pawb. Dywedodd menyw a oedd yn ei harddegau yn Llanddewi Brefi ar y pryd wrth ohebydd yn 2017 eu bod wedi bod yn eithaf diniwed. Dylai Sais mewn siaced felfed o’r enw Smiles fod wedi peri iddynt feddwl, ond roedd pobl o bob math yn y pentref y dyddiau hynny, ac ni holodd neb. Dywedodd hefyd nad yw pawb yno’n hoffi clywed sôn am y peth.[[zadeh]]",
    "Ysgrifennodd Ebenezer lyfr ar yr hanes, ac mae argraffiad Cymraeg hefyd. Nid oedd yn siŵr fod cymaint o les wedi’i wneud, oherwydd rhai casach o lawer oedd y gwerthwyr a ddaeth wedyn, meddai.[[bbcwales]] Barn wahanol oedd gan Patrick O’Brien. Roedd wedi adnabod Kemp a Bott, ac wedi argraffu rhai o’r pethau a ysgrifennodd Kemp yn y carchar, ac eto dywedodd fod pawb a wnaeth ac a werthodd y cyffur yn chwarae â bywydau pobl. Peth digon di-chwaeth, yn ei farn ef, oedd gwneud stori ddeniadol ohono.[[obrien]]",
    "Bu caneuon a dramâu amdano yr un fath. Roedd gan The Clash gân am Julie a fu’n gweithio i’r sgwad gyffuriau.[[bbcmag]] Ac ar 30 Gorffennaf 2022 agorodd drama gerdd o’r enw Operation Julie yng Nghanolfan y Celfyddydau Aberystwyth. Theatr na nÓg oedd wedi’i gwneud gyda’r Ganolfan, a rhannau ohoni yn Gymraeg, a chyn ei hysgrifennu aeth Geinor Styles i siarad â phobl o’r ddwy ochr. Un oedd y dyn o’r enw Smiles. Un arall oedd Anne Parry, gweddw’r rhingyll a chwiliodd y Range Rover.[[nation]]",
    "Roedd y New Inn ar y llwyfan, a’r hen dŷ yng Ngharno, a gorsaf heddlu Aberystwyth. Pan ddaeth i ben cododd y gynulleidfa ar ei thraed.[[theatre]] Gwerthwyd pob sedd yr haf hwnnw, ac ym mis Ebrill 2024 daeth yn ôl i Aberystwyth, a mynd ymlaen wedyn i Gasnewydd, Caerfyrddin, Aberhonddu, Bangor a Crewe.[[tour]]",
    "## Dim Ond i’r Rhai Sydd Angen Gwybod",
    "Ni chafodd Richie Parry fyw i weld actor yn ei bortreadu. Ni ddywedai lawer gartref am ei waith. Dim ond y rhai yr oedd angen iddynt wybod a gâi wybod, ac ar ddydd ei angladd y clywodd ei ferched am rai o’r pethau yr oedd wedi’u gwneud.[[camnews]] Roeddent yn nerfus wrth eistedd yn y theatr. Roedd yn bleser o’r dechrau i’r diwedd, meddai ei ferch Lydia, a byddai yntau wedi dwlu ar y gerddoriaeth.[[camnews]]",
    "Yn Aberhonddu cafodd y ddrama bedair noson, yn wythnos gyntaf mis Mai.[[tour]] Wyth mlynedd a deugain ynghynt, yn yr un dref, roedd y prif gwnstabliaid wedi eistedd i lawr a chytuno i rannu eu dynion. Cadwyd y gyfrinach am dri mis ar ddeg. Yn Nhregaron a Llanddewi Brefi a Charno mae pobl wedi bod yn siarad am yr hanes byth oddi ar hynny.",
])

STORY = dict(id="operation-julie", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-tregaron.html", "Tregaron", "Tregaron"), ("town-llanddewi-brefi.html", "Llanddewi Brefi", "Llanddewi Brefi"),
         ("story-soar-y-mynydd.html", "Soar y Mynydd", "Soar y Mynydd")],
  en=TITLE, cy=TITLE_CY,
  sumEn="In 1976 detectives from across Britain grew their hair and moved to the hills round Tregaron. The neighbours took them for bird-watchers. The story of Operation Julie, told from Tregaron, Llanddewi Brefi and Carno: a torn piece of paper, the watch, the raids of March 1977 and the court at Bristol.",
  sumCy="Yn 1976 tyfodd ditectifs o bob rhan o Brydain eu gwallt a symud i’r bryniau o amgylch Tregaron. Gwylwyr adar oeddent ym marn y cymdogion. Hanes Operation Julie, o Dregaron, Llanddewi Brefi a Charno: darn o bapur wedi’i rwygo, y gwylio, cyrchoedd Mawrth 1977 a’r llys ym Mryste.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"operation-julie": dict(cy_slug="operation-julie-tregaron", picture="c:Llanddewi-Brefi Village - The New Inn.jpg",
    related=["soar-y-mynydd"], subjects=["modern"], dwb=[],
    refs=[
      (_O, "House of Commons", "Operation Julie (Sentences)", "Hansard, 11 November 1985, vol 86 c32W",
       "The Government’s answer on the sentences.", "Ateb y Llywodraeth ar y dedfrydau.", _HAN),
      (_O, "Charles Nevin", "Hidden Cache of ‘Operation Julie’ Drugs Located", "The Daily Telegraph, 12 September 1979, reprinted, Internet Archive",
       "The find in Bedfordshire, and the sentences of 1978.", "Y darganfyddiad yn Swydd Bedford, a dedfrydau 1978.", _TEL),
      (_B, "Paul Sample", "The History of Wiltshire Constabulary 1839-2003", "second edition",
       "The operations room at Swindon.", "Yr ystafell reoli yn Swindon.", _WIL),
      (_W, "Cambrian News", "Daughter of detective who cracked 1970s LSD ring speaks about Operation Julie", "interview with Lydia Jones",
       "Richie Parry, the crash and the meeting at Brecon.", "Richie Parry, y ddamwain a’r cyfarfod yn Aberhonddu.", _CAM),
      (_W, "Neil Prior", "Operation Julie: Forty years since mid Wales LSD bust", "BBC News, 10 April 2016",
       "With the memories of Lyn Ebenezer.", "Gydag atgofion Lyn Ebenezer.", _B16),
      (_W, "Jon Kelly", "Operation Julie: How an LSD raid began the war on drugs", "BBC News Magazine, 12 July 2011",
       "With Dai Rees of Dyfed-Powys Police.", "Gyda Dai Rees o Heddlu Dyfed-Powys.", _B11),
      (_W, "Daily Post", "Y Ditectif: Operation Julie", "on the S4C programme of 23 May 2017",
       "The detectives’ own words, in Cymraeg and English.", "Geiriau’r ditectifs eu hunain, yn Gymraeg a Saesneg.", _S4C),
      (_W, "Cadw", "Plas Llysyn, Carno", "listed building 17573",
       "The history of the house.", "Hanes y tŷ.", _CAD),
      (_W, "Nation.Cymru", "Inside rock musical Operation Julie", "30 July 2022",
       "The making of the musical play.", "Creu’r ddrama gerdd.", _NAT),
    ])}
