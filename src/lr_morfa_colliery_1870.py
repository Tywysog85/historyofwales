"""The Morfa Colliery explosion, Port Talbot, 14 February 1870: a long read (story-morfa-colliery-explosion-1870.html,
/en/long-reads/morfa-colliery-explosion-1870, /cy/erthyglau/tanchwa-glofa-morfa-1870).

Every source cited here was opened and read; no Wikipedia. Refused and left alone: Papers Past, Museum Wales, Coflein, Welsh Journals (Gareth Phillips,
"Paternalism on Trial: The Morfa Colliery Strike and the Cornish Disaster, 1869-72"), inkl, Spooky Isles, Strange History, Left Horizons.
1870: the NMRS account of the explosion, from the Inspector’s report and the Colliery Guardian, says 29 killed and names 25; its page on the colliery says 30.
The second explosion of 1870 is dated 21 and 25 February on the same page: the text says a week or so.
1863: 38 on the NMRS list, and a son of Nathaniel Williams who died later; its page on the colliery says 39. The Times of 1890 said 30.
1890: 87 with Daniel Brownsell, one of the rescuers (The Times, 13 March; Hansard, 13 March). 86 in the pit (The Times, 30 July).
Bodies left below when the pit was flooded: 43 (The Times, 17 March and 30 July); the coroner said 44.
"""
from lrkit import SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("mo-")

_N = "https://nmrs.org.uk/mines-map/"
_N70 = _N + "accidents-disasters/glamorganshire/morfa-colliery-explosion-port-talbot-1870/"
_N63 = _N + "accidents-disasters/glamorganshire/morfa-colliery-explosion-port-talbot-1863/"
_NC = _N + "coal-mining-in-the-british-isles/swales/llanelli-area/morfa-colliery/"
_N58 = _NC + "morfa-pit-explosion-inquest/"
_T = "https://web.mit.edu/people/dfm/genealogy/morfa-times.html"
_HAN = "https://api.parliament.uk/historic-hansard/commons/1890/mar/13/the-mining-accidents-in-wales"
_CH = "https://www.peoplescollection.wales/items/1600846"
_MEM = "https://www.peoplescollection.wales/items/1571026"
_F = "https://miningfolklore.blogspot.com/2017/01/"
_WR = _F + "morfa-colliery-disaster.html"
_WM = _F + "strange-sounds-smells-and-sights-at.html"
_MC = _F + "morfa-colliery-swansea.html"
_NOG = "https://theatr-nanog.co.uk/node/63"

FIGS = {
    "mo-sands": fig("Margam Sands and Port Talbot Steelworks - geograph.org.uk - 2313915.jpg", "Gareth James", SA2,
        "Margam Sands and the Port Talbot steelworks. Morfa Colliery stood by this shore, and its workings ran out under the sea",
        "Traeth Margam a gwaith dur Port Talbot. Ger y lan hon yr oedd Glofa Morfa, ac âi ei gweithfeydd allan dan y môr", 1280, 960),
    "mo-taibach": fig("Margam steelworks from Prince Street, Taibach - geograph.org.uk - 451887.jpg", "Alan Murray-Rust", SA2,
        "The steelworks from Prince Street, Taibach. Many of the men of Morfa had their homes in Taibach",
        "Y gwaith dur o Stryd y Tywysog, Tai-bach. Yn Nhai-bach yr oedd cartrefi llawer o ddynion Morfa", 640, 463),
    "mo-chapel": fig("Taibach Methodist Church, Port Talbot - geograph.org.uk - 2949328.jpg", "Jaggery", SA2,
        "The Methodist church in Incline Row, Taibach. Its people dug the foundations themselves after work",
        "Yr eglwys Fethodistaidd yn Incline Row, Tai-bach. Ei phobl ei hun a gloddiodd y sylfeini ar ôl eu gwaith", 640, 553),
}

CITES = dict([
    _src("seventy", "NMRS, Morfa Colliery, 1870", "NMRS, Glofa Morfa, 1870", "Morfa Colliery Explosion, Port Talbot, 1870", "Northern Mine Research Society, from the Mines Inspector’s report for 1870 and the Colliery Guardian, February to July 1870", "Northern Mine Research Society, o adroddiad Arolygydd y Glofeydd am 1870 a’r Colliery Guardian, Chwefror hyd Orffennaf 1870",
         "The explosion, the names of the dead, the witnesses, and the inspector’s findings.", "Y danchwa, enwau’r meirw, y tystion, a chasgliadau’r arolygydd.", _N70),
    _src("sixtythree", "NMRS, Morfa Colliery, 1863", "NMRS, Glofa Morfa, 1863", "Morfa Colliery Explosion, Port Talbot, 1863", "Northern Mine Research Society, from the Mines Inspector’s report for 1863 and the Colliery Guardian, October to December 1863", "Northern Mine Research Society, o adroddiad Arolygydd y Glofeydd am 1863 a’r Colliery Guardian, Hydref hyd Ragfyr 1863",
         "The rescue, the manager’s own words, and the list of the dead.", "Yr achub, geiriau’r rheolwr ei hun, a rhestr y meirw.", _N63),
    _src("pit", "NMRS, history of Morfa Colliery", "NMRS, hanes Glofa Morfa", "Morfa Colliery, Port Talbot (SS 7752 8640)", "Northern Mine Research Society, from the books of Ray Lawrence", "Northern Mine Research Society, o lyfrau Ray Lawrence",
         "The sinking, the seams, the shafts, the work under the sea, and the closing.", "Y suddo, y gwythiennau, y siafftiau, y gwaith dan y môr, a’r cau.", _NC),
    _src("fiftyeight", "The Cambrian, inquest of 1858", "The Cambrian, cwest 1858", "Morfa Pit Explosion: the inquest", "The Cambrian, 1858, printed by the Northern Mine Research Society", "The Cambrian, 1858, a argraffwyd gan y Northern Mine Research Society",
         "The four men who died in November 1858.", "Y pedwar a fu farw ym mis Tachwedd 1858.", _N58),
    _src("times", "The Times, March to July 1890", "The Times, Mawrth hyd Orffennaf 1890", "The 1890 Morfa Colliery Disaster: Reports in The Times", "The Times, 11 March to 30 July 1890, copied out by a family historian", "The Times, 11 Mawrth hyd 30 Gorffennaf 1890, wedi’u copïo gan hanesydd teulu",
         "The rescue day by day, the inquest, and the reports to Parliament.", "Yr achub ddydd ar ôl dydd, y cwest, a’r adroddiadau i’r Senedd.", _T),
    _src("commons", "Hansard, 13 March 1890", "Hansard, 13 Mawrth 1890", "The Mining Accidents in Wales", "House of Commons, vol 342 cc711-2", "Tŷ’r Cyffredin, cyf. 342 cc711-2",
         "The 87, and the Home Secretary on Daniel Brownsell.", "Yr 87, a’r Ysgrifennydd Cartref ar Daniel Brownsell.", _HAN),
    _src("harding", "Wrexham Advertiser, 26 April 1890", "Wrexham Advertiser, 26 Ebrill 1890", "The Morfa Colliery disaster: the inquiry", "Wrexham and Denbighshire Advertiser, 26 April 1890, printed on Miners’ Superstitions in Wales and England", "Wrexham and Denbighshire Advertiser, 26 Ebrill 1890, ar Miners’ Superstitions in Wales and England",
         "William Harding’s evidence about the noises.", "Tystiolaeth William Harding am y synau.", _WR),
    _src("mail", "Western Mail, 10 December 1895", "Western Mail, 10 Rhagfyr 1895", "Lingering Remnants of Welsh Superstition", "Western Mail, 10 December 1895, printed on Miners’ Superstitions in Wales and England", "Western Mail, 10 Rhagfyr 1895, ar Miners’ Superstitions in Wales and England",
         "The red dog and the scent of roses.", "Y ci coch ac arogl y rhosod.", _WM),
    _src("courier", "Manchester Courier, 13 December 1895", "Manchester Courier, 13 Rhagfyr 1895", "A Haunted Pit", "Manchester Courier, 13 December, and South Wales Daily News, 11 December 1895, printed on Miners’ Superstitions in Wales and England", "Manchester Courier, 13 Rhagfyr, a South Wales Daily News, 11 Rhagfyr 1895, ar Miners’ Superstitions in Wales and England",
         "The week the men would not go down.", "Yr wythnos na fynnai’r dynion fynd i lawr.", _MC),
    _src("chapel", "People’s Collection Wales, Taibach Wesley", "Casgliad y Werin Cymru, Wesley Tai-bach", "Wesley Chapel, Incline Row, Taibach", "John Ball, People’s Collection Wales, from the chapel’s centenary history of 1993", "John Ball, Casgliad y Werin Cymru, o hanes canmlwyddiant y capel, 1993",
         "The Vivians, the copper works, and the chapel built after 1890.", "Teulu Vivian, y gwaith copr, a’r capel a godwyd ar ôl 1890.", _CH),
    _src("stone", "People’s Collection Wales, the Morfa memorial", "Casgliad y Werin Cymru, cofeb Morfa", "Morfa Colliery memorial", "Lynne Rees, People’s Collection Wales", "Lynne Rees, Casgliad y Werin Cymru",
         "The memorial on the site of the Grange Pit.", "Y gofeb ar safle Pwll y Grange.", _MEM),
    _src("nog", "Theatr na nÓg", "Theatr na nÓg", "The Ghost of Morfa Colliery / Ysbryd y Pwll", "Theatr na nÓg", "Theatr na nÓg",
         "The play about the pit.", "Y ddrama am y pwll.", _NOG),
])

TITLE = "Morfa, 1870: The Pit Under the Sea That Took 29 Men and Boys"
TITLE_CY = "Morfa, 1870: Y Pwll dan y Môr a’r 29 na Ddaeth Adref"

P_EN = _own([
    "The firemen had been round the workings of Morfa Colliery before daylight, and they came back and said that all was safe. Between six and seven in the morning the day men began to go down.[[seventy]]",
    "It was Monday 14 February 1870, near Taibach in Port Talbot, at a pit so close to the shore that some of its workings went out under the sea.[[seventy,times]] Fifty or sixty men had been let down the shaft when the explosion came. Twenty-nine men and boys were killed.[[seventy]] It was the third time that Morfa had taken lives in this way, and it would not be the last.[[pit]]",
    "|| Date | Monday 14 February 1870, between six and seven in the morning",
    "|| Place | Morfa Colliery, near Taibach, Port Talbot",
    "|| Lives lost | 29 men and boys",
    "|| Cause | Gas from old workings, lit by an open light, the inspector found",
    "|| Before and after | Explosions in 1858, 1863 and 1890",
    "|| The pit closed | 10 October 1913",
    "## Coal for the Copper Works",
    "Morfa was sunk to make copper. The Vivians were a family from Cornwall who had made their name in the copper trade at Swansea, and the works at Taibach came into their hands after 1838.[[chapel]] A copper works burns coal by the ton. So between 1847 and 1849 Vivian and Sons sank a pit of their own to feed it.[[pit]]",
    "It grew into the largest colliery in that part of the coalfield. In 1863 it raised about 190,000 tons.[[pit]] It did more than feed the furnaces, for hundreds of tons a day were sent to be shipped at Port Talbot, Neath, Briton Ferry or Swansea.[[pit]] The seams had names that the men used like the names of streets: the Nine Feet, the Cribbwr, the Clay, the North Fawr and the South Fawr. It was one of the few collieries in south Wales to go out beneath the sea.[[pit]]",
    "!! mo-sands",
    "But Morfa was what colliers call a fiery pit. The seams lay at a steep angle, and gas came out of them in large quantities.[[seventy,pit]] In November 1858 it caught fire in the night. Aaron Charlton, David Hughes, Isaac Griffiths and John Williams were killed, and they were not found until the end of the shift.[[fiftyeight,pit]]",
    "## A Saturday in October",
    "On Saturday 17 October 1863 there were about four hundred men and boys below. Shortly after ten in the morning there was a loud report, and the manager, William Grey, who was in the pit himself, was knocked off his feet. He got up and went towards it.[[sixtythree]]",
    "About a hundred yards on he came to a great fall of the roof. The men who were with him made a hole, and he crawled through. William Barrass, the under-manager, had been up for his breakfast. On his way back down he had felt the cage shake and the air turn round. He went in after Grey with a lamp, and found him. They went from level to level, through the broken doors, until the bad air made them all ill, and Grey collapsed. ‘I was so far gone that I could scarcely crawl,’ he said. He was ill in bed until the Monday, and went on giving his orders from there.[[sixtythree]]",
    "Colliers came over from Cwmavon to help. The inspector gave them a special word in his report, for they had risked their lives to save one man.[[sixtythree]]",
    "An old man named Stephens had been knocked almost flat by the blast. His son was somewhere farther in. The boy was twelve. Stephens tried to get to him, and the bad air drove him back, and he tried again, and went on trying until he reached the place where the boy had been at work. He was dead. His father carried him out.[[sixtythree]]",
    "Most of the four hundred came up alive, and some of them said ‘Thank God’ aloud when they saw their families at the top.[[sixtythree]] But thirty-nine died.[[pit]] The dead were taken home on biers. The last of them was not found until the end of November. Talbot of Margam, who owned the land, and Vivian, who worked the coal, made provision for the widows and the orphans.[[sixtythree]]",
    "After that, powder was hardly ever used to bring down the coal at Morfa.[[times]] The men had locked lamps.[[seventy]]",
    "## St Valentine’s Day",
    "By 1870 the pit had two shafts. One was two hundred yards deep, with a great furnace near the bottom, and it was there only to draw the air through the workings. The other was a hundred and fifty yards deep, and the men and the coal went up and down it.[[seventy]] The pit was being sunk deeper, and the sinkers used a great deal of gunpowder. They kept a store of it down there, close to the bottom of the shaft.[[seventy]]",
    "There was gaslight there as well. The gas was made on the surface and brought down in a pipe.[[seventy]] In the workings a naked flame was forbidden, but near the bottom of the shaft there were open lights.[[seventy]]",
    "This was the place that blew up on St Valentine’s Day. The blast broke the shaft and the gear above it, and the cages would not move. Those who were below could not be brought up that way, and nobody could go down to them. Another way in had to be found.[[seventy]] Mr Wales, the Government’s inspector, came within a few hours, and he went down himself to advise on bringing out the injured.[[seventy]]",
    "Henry Williams, who was from Abercarn, had gone in that morning to the Nine Feet with Samuel Francis, William Thomas and Henry James. They were three or four hundred yards from the shaft. He heard nothing at all. He saw a mass of flames coming at him out of the drift, and after that he knew nothing. When he came to himself his light was out. He could hear somebody groaning. He put out his hand and felt a body. The air was too bad to stay, and he made his way in the dark to the bottom of the pit.[[seventy]]",
    "## Twenty-Nine",
    "There is a list of the dead. Twenty-two of the names on it were married men, and three were single.[[seventy]] There are two Vanstones, Thomas and John. There are two of the name of Francis, Henry and Thomas. Andrew Manning was married, and John Manning was not. There are Thomas Williams and John Williams, William Harris and William Bennett, Jeremiah Crocker, Mike Grace, Daniel Hicks and Thomas Pargoe.[[seventy]] That is twenty-five names in all, and the number of the dead is twenty-nine, so there were four whom the list leaves out.",
    "John Dyer had lost his brother. He had been hit in the face himself, on the right side. When he came to give his evidence he was in bandages, with a patch over one eye.[[seventy]]",
    "Three of the men could not be found. The inquest opened without them. The sinkers went back to work, and the shaft went down and down, and it was July before the three were discovered, in the water and debris at the bottom.[[seventy]]",
    "There was one that lived. A horse had been left in the pit, and nobody could get to it for three weeks. When they did it was still alive. It had eaten the wood of its manger. A man who had been at work that day was still telling people about it twenty years afterwards.[[times]]",
    "## Powder or Gas?",
    "What had done it? The manager went down and found that the gunpowder was gone. It had all exploded. He was sure that this was the answer, and the damage seemed to bear him out, for nearly all of it was close to the shaft.[[seventy]]",
    "Then, a week or so after the first explosion, there was another. Ten men were at the bottom of the shaft making repairs. James Page, who had come through the first one, was mending the water pump. Several of them were burned, but only slightly. There was no powder there by this time. This was gas.[[seventy]]",
    "It threw some light on the first one, Mr Wales wrote. Behind the workings there were forty acres from which the coal had been taken, and they had been shut up for months with the gas inside. It had crept out through the drifts, he decided, until it reached an open light near the shaft. John Davies looked after the lights in the Cribbwr drift. The last man out was supposed to turn off the gas at the bottom of the shaft, he told the inquest, ‘and sometimes this was not done’.[[seventy]] To shut gas up was ‘highly dangerous’, the inspector wrote. Sooner or later it would find a way out somewhere.[[seventy]]",
    "The jury did not all agree. Fifteen of them found that there had been ‘an explosion of firedamp in the west stables’, and that nobody was to blame. Two of them did not agree.[[seventy]]",
    "The shaft was finished, at four hundred yards.[[seventy,pit]] In 1873 the pit was on fire, and they had to let in water to put it out. It stood idle for several years, and it cost £40,000 to pump it dry.[[times]] Then the men of Taibach and Aberavon went down again.",
    "!! mo-taibach",
    "## The Noises",
    "In the winter of 1890 they began to hear things.",
    "About a fortnight before it happened, William Harding and his mate took a tram of rubbish to an old heading in the four-foot seam. They emptied it, and they knelt down to rest. Neither of them had said a word. Then they looked at each other. ‘What is that?’ said Harding. ‘There are some people walking there.’ As he spoke a door above them opened, and clapped shut against its frame. There was nobody there, and nobody had been sent there that day. They pushed the tram back at once.[[harding,times]]",
    "He told Tom Barrass about it. Barrass said that he could not doubt it, and that a thing like this made him believe that all he had ever heard was true.[[harding]] For it was well known at Morfa that there had been sounds and signs before the explosion of 1863. Harding said on his oath that he had proof of it.[[harding]] There was a miner who had heard the noises in 1870, and now he was hearing them again. Three weeks before the end he refused to go underground, and nothing that anybody said could move him.[[times]] People talked afterwards of a red dog, and of a scent of roses in the workings.[[mail]]",
    "The Times had an explanation. The workings went out under the sea, and when the sea was rough the men could hear it rumbling over their heads.[[times]]",
    "The men did the sensible thing. They asked for the whole pit to be examined, and on 5 and 6 March it was done. Harding was one of those whom they chose to do it. He looked into every manhole in the Cribbwr from the top to the bottom. In No. 9 he found gas, and he told the men to keep away from it.[[times]]",
    "## The Tenth of March",
    "It exploded on the Monday, 10 March 1890, at about half past twelve. There were about 250 men below. There would have been more, but many had stayed away from work that day, as men often did on a Monday.[[times]]",
    "Thomas Gray, the manager, was writing letters. He heard a dull sound, and saw the smoke, and ran. The men of the Nine Feet were brought out through a hole in the fall. Beyond it was the Cribbwr.[[times]] In the early hours the rescuers saw a hand come over the top of the stones, and an arm, and a face. It was Rees Oates, the boy who greased the trams, and four men came crawling behind him. ‘Oh, my, what a lot of rubbish we have got through,’ he said, in Cymraeg.[[times]] In the windows of Taibach and Aberavon and Port Talbot candles were burning until the morning.[[times]]",
    "Three of the rescuers, Handford, Williams and Brownsell, had heard voices, and had gone on through the bad air until they reached them. Daniel Brownsell was thirty. The others were dragged away, but he would not stop. He went on alone, out of sight. They found him the next morning, still breathing, and he died that night.[[times]] ‘In disasters of this kind noble efforts to rescue are made by volunteers,’ the Home Secretary told the House of Commons.[[commons]]",
    "An elderly collier named John Francis had been working on his own. When his lamp went out he felt his way back to where the air was good, and lay down, and waited. He had been in several explosions before. He was there for the best part of a day, until he heard them coming and shouted ‘Halloa’.[[times]]",
    "Eighty-seven were lost, and Brownsell was one of the eighty-seven. They left 178 children.[[times]] Then the pit took fire again. On 17 March the water was let in, with forty-three of the dead still below. The women had walked to the pit every day in the hope of seeing their husbands brought up. Now they were persuaded to go home.[[times]]",
    "The inquest lasted for seven days. A shot had been fired in the hard coal of the Cribbwr, the jury thought, and had lit the gas. They blamed nobody.[[times]] Vivian and Sons gave £2,000 to the fund, and Miss Talbot of Margam gave £2,500. A widow was to have five shillings a week, and half a crown for each child.[[times]]",
    "## Two Shillings and Sixpence",
    "The Wesleyans of Taibach had been worshipping in the copper works school, and they had made up their minds to build a chapel. An old lady named Mrs Clatworthy was living on 3s. 6d. a week from the parish. She came up to the schoolmaster and said that she would give a shilling of it. That left her with half a crown. They had the lease, but they had not started to build when the pit exploded.[[chapel]]",
    "They built it all the same. The men came from their work and dug out the foundations themselves, ten feet deep. It was opened on 2 May 1893, with seats for 650, and it was said that 750 got in.[[chapel]]",
    "!! mo-chapel",
    "Some of the men who had been left under the water were brought out five years after the explosion, and some were never found.[[chapel]] In December 1895 there were noises again: cries, and groans, and a ‘twittering music’. A dove was seen sitting on a coal truck. The men came up and would not go back. The newspapers laughed at them.[[courier,mail]] But the inspector went down with their agent, Isaac Evans, to go carefully over the workings, which were so large that it would take them several days.[[courier]] This time there was no explosion.",
    "Morfa closed on 10 October 1913. By then the workings were a long way out under the sea.[[pit]]",
    "## The Grange Pit",
    "The steelworks lies on top of it now.[[pit]] But there is a memorial, on the steel company’s own land, where the Grange Pit used to be. The Port Talbot Historical Society saw to that. It was unveiled in 1990, a hundred years after the last explosion, and it is for all the men and boys who died at Morfa from 1849 until 1913.[[stone]] Theatr na nÓg has put the story on the stage as well, and ‘The Ghost of Morfa Colliery’ has been one of its most popular plays.[[nog]]",
    "So the four who are missing from the list of 1870 are remembered with the rest. They were at Morfa on the morning of St Valentine’s Day, when the firemen came back and said that all was safe, and they went down to their work with John Vanstone and Thomas Vanstone and the others.",
    "-> story-llanerch-colliery-explosion-1890.html | Llanerch, a month before the 1890 Morfa explosion",
    "-> town-port-talbot.html | Port Talbot and its story",
])

P_CY = _own([
    "Roedd y tanwyr wedi bod o gwmpas gweithfeydd Glofa Morfa cyn iddi ddyddio, a daethant yn ôl a dweud bod popeth yn ddiogel. Rhwng chwech a saith y bore dechreuodd dynion y dydd fynd i lawr.[[seventy]]",
    "Dydd Llun 14 Chwefror 1870 oedd hi, ger Tai-bach ym Mhort Talbot, mewn pwll mor agos i’r lan nes bod rhai o’i weithfeydd yn mynd allan dan y môr.[[seventy,times]] Roedd hanner cant neu drigain o ddynion wedi’u gollwng i lawr y siafft pan ddaeth y danchwa. Lladdwyd dau ddeg naw o ddynion a bechgyn.[[seventy]] Hwn oedd y trydydd tro i Forfa ddwyn bywydau fel hyn, ac nid hwn fyddai’r olaf.[[pit]]",
    "|| Dyddiad | Dydd Llun 14 Chwefror 1870, rhwng chwech a saith y bore",
    "|| Lle | Glofa Morfa, ger Tai-bach, Port Talbot",
    "|| Bywydau a gollwyd | 29 o ddynion a bechgyn",
    "|| Achos | Nwy o hen weithfeydd, a daniwyd gan olau agored, yn ôl yr arolygydd",
    "|| Cyn ac ar ôl | Tanchwaoedd yn 1858, 1863 ac 1890",
    "|| Cau’r pwll | 10 Hydref 1913",
    "## Glo i’r Gwaith Copr",
    "Er mwyn gwneud copr y suddwyd Morfa. Teulu o Gernyw oedd y Vivians, a wnaethai eu henw yn y fasnach gopr yn Abertawe, a daeth y gwaith yn Nhai-bach i’w dwylo ar ôl 1838.[[chapel]] Mae gwaith copr yn llosgi glo wrth y dunnell. Felly rhwng 1847 ac 1849 suddodd Vivian a’i Feibion eu pwll eu hunain i’w fwydo.[[pit]]",
    "Tyfodd yn lofa fwyaf y rhan honno o’r maes glo. Yn 1863 cododd tua 190,000 o dunelli.[[pit]] Gwnâi fwy na bwydo’r ffwrneisi, oherwydd anfonid cannoedd o dunelli’r dydd i’w rhoi ar longau ym Mhort Talbot, Castell-nedd, Llansawel neu Abertawe.[[pit]] Roedd gan y gwythiennau enwau a arferai’r dynion fel enwau strydoedd: y Nine Feet, y Cribbwr, y Clay, y North Fawr a’r South Fawr. Roedd yn un o’r ychydig lofeydd yn ne Cymru i fynd allan dan y môr.[[pit]]",
    "!! mo-sands",
    "Ond pwll tanllyd, chwedl y glowyr, oedd Morfa. Gorweddai’r gwythiennau ar oledd serth, a deuai nwy ohonynt yn helaeth.[[seventy,pit]] Ym mis Tachwedd 1858 aeth y nwy ar dân yn y nos. Lladdwyd Aaron Charlton, David Hughes, Isaac Griffiths a John Williams, ac ni chafwyd hyd iddynt tan ddiwedd y sifft.[[fiftyeight,pit]]",
    "## Dydd Sadwrn ym Mis Hydref",
    "Ddydd Sadwrn 17 Hydref 1863 roedd tua phedwar cant o ddynion a bechgyn i lawr. Ychydig wedi deg y bore bu ergyd uchel, a thaflwyd y rheolwr, William Grey, a oedd yn y pwll ei hun, oddi ar ei draed. Cododd a mynd tuag ati.[[sixtythree]]",
    "Ryw ganllath ymlaen daeth at gwymp mawr o’r to. Gwnaeth y dynion a oedd gydag ef dwll, a chropiodd drwyddo. Roedd William Barrass, yr is-reolwr, wedi bod i fyny’n cael ei frecwast. Ar ei ffordd yn ôl i lawr teimlasai’r caets yn ysgwyd a’r awyr yn troi. Aeth i mewn ar ôl Grey gyda lamp, a chael hyd iddo. Aethant o lefel i lefel, drwy’r drysau drylliedig, nes i’r awyr ddrwg eu gwneud i gyd yn sâl, a llewygodd Grey. Roedd mor wan, meddai, fel mai prin y gallai gropian. Bu’n sâl yn ei wely tan y dydd Llun, ac oddi yno y daliai i roi ei orchmynion.[[sixtythree]]",
    "Daeth glowyr draw o Gwmafan i helpu. Rhoddodd yr arolygydd air arbennig iddynt yn ei adroddiad, gan iddynt fentro’u bywydau i achub un dyn.[[sixtythree]]",
    "Roedd hen ŵr o’r enw Stephens wedi’i fwrw bron yn wastad gan y chwythiad. Roedd ei fab yn rhywle ymhellach i mewn. Deuddeg oed oedd y bachgen. Ceisiodd Stephens fynd ato, a gyrrodd yr awyr ddrwg ef yn ôl, a cheisiodd eto, a dal i geisio nes cyrraedd y fan lle bu’r bachgen yn gweithio. Roedd wedi marw. Ei dad a’i cariodd allan.[[sixtythree]]",
    "Daeth y rhan fwyaf o’r pedwar cant i fyny’n fyw, a dywedodd rhai ohonynt ‘Diolch i Dduw’ yn uchel pan welsant eu teuluoedd ar y top.[[sixtythree]] Ond bu farw tri deg naw.[[pit]] Aed â’r meirw adref ar elorau. Ni chafwyd hyd i’r olaf ohonynt tan ddiwedd mis Tachwedd. Darparodd Talbot o Fargam, perchennog y tir, a Vivian, a weithiai’r glo, ar gyfer y gweddwon a’r plant amddifad.[[sixtythree]]",
    "Ar ôl hynny, prin y defnyddid powdr i ddod â’r glo i lawr ym Morfa.[[times]] Roedd lampau dan glo gan y dynion.[[seventy]]",
    "## Dydd Sant Ffolant",
    "Erbyn 1870 roedd dwy siafft i’r pwll. Roedd un yn ddau ganllath o ddyfnder, a ffwrnais fawr yn agos i’w gwaelod, a’i hunig waith oedd tynnu’r awyr drwy’r gweithfeydd. Roedd y llall yn gant a hanner o lathenni o ddyfnder, ac ar hyd honno yr âi’r dynion a’r glo i fyny ac i lawr.[[seventy]] Roedd y pwll yn cael ei suddo’n ddyfnach, a defnyddiai’r suddwyr lawer iawn o bowdr gwn. Cadwent stôr ohono i lawr yno, yn agos i waelod y siafft.[[seventy]]",
    "Roedd golau nwy yno hefyd. Ar yr wyneb y gwneid y nwy, a deuai i lawr mewn pibell.[[seventy]] Yn y gweithfeydd roedd fflam noeth wedi’i gwahardd, ond yn agos i waelod y siafft roedd goleuadau agored.[[seventy]]",
    "Dyma’r fan a ffrwydrodd ar Ddydd Sant Ffolant. Torrodd y chwythiad y siafft a’r gêr uwch ei phen, ac ni symudai’r cewyll. Ni ellid codi’r rhai a oedd i lawr y ffordd honno, ac ni allai neb fynd i lawr atynt. Bu’n rhaid cael ffordd arall i mewn.[[seventy]] Daeth Mr Wales, arolygydd y Llywodraeth, o fewn ychydig oriau, ac aeth i lawr ei hun i roi cyngor ar ddod â’r rhai a anafwyd allan.[[seventy]]",
    "Roedd Henry Williams, a oedd o Aber-carn, wedi mynd i mewn y bore hwnnw i’r Nine Feet gyda Samuel Francis, William Thomas a Henry James. Roeddent dri neu bedwar canllath o’r siafft. Ni chlywodd ddim o gwbl. Gwelodd grynswth o fflamau’n dod ato o’r drifft, ac ni wyddai ddim ar ôl hynny. Pan ddaeth ato’i hun roedd ei olau wedi diffodd. Clywai rywun yn griddfan. Estynnodd ei law a theimlo corff. Roedd yr awyr yn rhy ddrwg i aros, a gwnaeth ei ffordd yn y tywyllwch i waelod y pwll.[[seventy]]",
    "## Dau Ddeg Naw",
    "Mae rhestr o’r meirw. Gwŷr priod oedd dau ddeg dau o’r enwau sydd arni, a dynion sengl oedd tri.[[seventy]] Mae dau Vanstone, Thomas a John. Mae dau o’r enw Francis, Henry a Thomas. Roedd Andrew Manning yn briod, ac nid oedd John Manning. Mae Thomas Williams a John Williams, William Harris a William Bennett, Jeremiah Crocker, Mike Grace, Daniel Hicks a Thomas Pargoe.[[seventy]] Dau ddeg pump o enwau yw hynny i gyd, a dau ddeg naw yw nifer y meirw, felly roedd pedwar nad yw’r rhestr yn eu henwi.",
    "Roedd John Dyer wedi colli ei frawd. Cawsai yntau ei daro yn ei wyneb, ar yr ochr dde. Pan ddaeth i roi ei dystiolaeth roedd mewn rhwymynnau, a chlwt dros un llygad.[[seventy]]",
    "Ni ellid cael hyd i dri o’r dynion. Agorodd y cwest hebddynt. Aeth y suddwyr yn ôl at eu gwaith, ac aeth y siafft i lawr ac i lawr, a mis Gorffennaf oedd hi cyn darganfod y tri, yn y dŵr a’r rwbel ar y gwaelod.[[seventy]]",
    "Bu un fyw. Roedd ceffyl wedi’i adael yn y pwll, ac ni allai neb fynd ato am dair wythnos. Pan aed ato roedd yn dal yn fyw. Roedd wedi bwyta pren ei breseb. Ugain mlynedd wedyn roedd dyn a fu wrth ei waith y diwrnod hwnnw yn dal i adrodd yr hanes.[[times]]",
    "## Powdr neu Nwy?",
    "Beth oedd wedi’i achosi? Aeth y rheolwr i lawr a gweld bod y powdr gwn wedi mynd. Roedd y cyfan wedi ffrwydro. Roedd yn siŵr mai dyna’r ateb, ac ymddangosai fod y difrod yn ategu hynny, gan fod bron y cyfan ohono yn agos i’r siafft.[[seventy]]",
    "Yna, ryw wythnos ar ôl y danchwa gyntaf, bu un arall. Roedd deg o ddynion ar waelod y siafft yn atgyweirio. Roedd James Page, a ddaethai drwy’r gyntaf, yn trwsio’r pwmp dŵr. Llosgwyd nifer ohonynt, ond dim ond ychydig. Nid oedd powdr yno erbyn hynny. Nwy oedd hwn.[[seventy]]",
    "Taflodd hyn beth goleuni ar y gyntaf, ysgrifennodd Mr Wales. Y tu ôl i’r gweithfeydd roedd deugain erw y tynnwyd y glo ohonynt, a buont ar gau am fisoedd a’r nwy y tu mewn. Roedd wedi ymlusgo allan drwy’r drifftiau, yn ei farn ef, nes cyrraedd golau agored yn agos i’r siafft. John Davies a ofalai am y goleuadau yn nrifft y Cribbwr. Roedd yr olaf i fynd allan i fod i ddiffodd y nwy ar waelod y siafft, meddai wrth y cwest, ac weithiau ni wneid hynny.[[seventy]] Peth peryglus iawn oedd cau nwy i mewn, ysgrifennodd yr arolygydd. Yn hwyr neu’n hwyrach byddai’n cael ffordd allan yn rhywle.[[seventy]]",
    "Nid oedd y rheithgor i gyd yn gytûn. Barnodd pymtheg ohonynt mai tanchwa llosgnwy yn y stablau gorllewinol oedd hi, ac nad oedd bai ar neb. Nid oedd dau ohonynt yn cytuno.[[seventy]]",
    "Gorffennwyd y siafft, yn bedwar canllath.[[seventy,pit]] Yn 1873 roedd y pwll ar dân, a bu’n rhaid gollwng dŵr i mewn i’w ddiffodd. Safodd yn segur am nifer o flynyddoedd, a chostiodd £40,000 i’w bwmpio’n sych.[[times]] Yna aeth dynion Tai-bach ac Aberafan i lawr eto.",
    "!! mo-taibach",
    "## Y Synau",
    "Yng ngaeaf 1890 dechreuasant glywed pethau.",
    "Ryw bythefnos cyn y danchwa aeth William Harding a’i bartner â thram o rwbel i hen dalcen yn y wythïen bedair troedfedd. Gwagiasant hi, a phenlinio i orffwys. Nid oedd yr un ohonynt wedi dweud gair. Yna edrychodd y naill ar y llall. ‘Beth yw hwnna?’ meddai Harding. ‘Mae pobl yn cerdded fan’na.’ Ac yntau’n siarad agorodd drws uwch eu pennau, a chau’n glep yn erbyn ei ffrâm. Nid oedd neb yno, ac ni chawsai neb ei anfon yno y diwrnod hwnnw. Gwthiasant y dram yn ôl ar unwaith.[[harding,times]]",
    "Dywedodd yr hanes wrth Tom Barrass. Ni allai ei amau, meddai Barrass, ac roedd peth fel hyn yn gwneud iddo gredu bod popeth a glywsai erioed yn wir.[[harding]] Oherwydd roedd yn hysbys ym Morfa y bu synau ac arwyddion cyn tanchwa 1863. Dywedodd Harding ar ei lw fod ganddo brawf o hynny.[[harding]] Roedd un glöwr a glywsai’r synau yn 1870, ac yn awr roedd yn eu clywed eto. Dair wythnos cyn y diwedd gwrthododd fynd dan ddaear, ac ni allai dim a ddywedai neb ei symud.[[times]] Soniai pobl wedyn am gi coch, ac am arogl rhosod yn y gweithfeydd.[[mail]]",
    "Roedd gan The Times esboniad. Âi’r gweithfeydd allan dan y môr, a phan fyddai’r môr yn arw gallai’r dynion ei glywed yn rhuo uwch eu pennau.[[times]]",
    "Gwnaeth y dynion y peth call. Gofynasant am archwilio’r pwll cyfan, ac ar 5 a 6 Mawrth fe’i gwnaed. Roedd Harding yn un o’r rhai a ddewiswyd ganddynt i’w wneud. Edrychodd ym mhob twll ymochel yn y Cribbwr o’r top i’r gwaelod. Yn Rhif 9 cafodd nwy, a dywedodd wrth y dynion am gadw draw oddi wrtho.[[times]]",
    "## Y Degfed o Fawrth",
    "Ffrwydrodd ar y dydd Llun, 10 Mawrth 1890, tua hanner awr wedi deuddeg. Roedd tua 250 o ddynion i lawr. Byddai mwy wedi bod yno, ond roedd llawer wedi aros gartref y diwrnod hwnnw, fel y gwnâi dynion yn aml ar ddydd Llun.[[times]]",
    "Roedd Thomas Gray, y rheolwr, yn ysgrifennu llythyrau. Clywodd sŵn trwm, a gwelodd y mwg, a rhedodd. Daethpwyd â dynion y Nine Feet allan drwy dwll yn y cwymp. Y tu hwnt iddo yr oedd y Cribbwr.[[times]] Yn yr oriau mân gwelodd yr achubwyr law’n dod dros ben y cerrig, a braich, ac wyneb. Rees Oates ydoedd, y bachgen a irai’r tramiau, a daeth pedwar dyn dan gropian ar ei ôl. Y fath lwyth o rwbel y daethant drwyddo, meddai, yn Gymraeg.[[times]] Yn ffenestri Tai-bach ac Aberafan a Phort Talbot llosgai canhwyllau tan y bore.[[times]]",
    "Roedd tri o’r achubwyr, Handford, Williams a Brownsell, wedi clywed lleisiau, ac wedi mynd ymlaen drwy’r awyr ddrwg nes eu cyrraedd. Tri deg oed oedd Daniel Brownsell. Llusgwyd y lleill ymaith, ond ni fynnai ef aros. Aeth yn ei flaen ar ei ben ei hun, o’r golwg. Cafwyd hyd iddo fore trannoeth, yn dal i anadlu, a bu farw’r noson honno.[[times]] Mewn trychinebau o’r fath, meddai’r Ysgrifennydd Cartref wrth Dŷ’r Cyffredin, gwirfoddolwyr sy’n gwneud ymdrechion nobl i achub.[[commons]]",
    "Roedd glöwr oedrannus o’r enw John Francis wedi bod yn gweithio ar ei ben ei hun. Pan ddiffoddodd ei lamp teimlodd ei ffordd yn ôl i’r fan lle’r oedd yr awyr yn dda, a gorwedd, a disgwyl. Roedd wedi bod mewn nifer o danchwaoedd o’r blaen. Bu yno am y rhan orau o ddiwrnod, nes eu clywed yn dod a gweiddi ‘Halo’.[[times]]",
    "Collwyd wyth deg saith, ac roedd Brownsell yn un o’r wyth deg saith. Gadawsant 178 o blant.[[times]] Yna aeth y pwll ar dân eto. Ar 17 Mawrth gollyngwyd y dŵr i mewn, a phedwar deg tri o’r meirw’n dal i lawr. Roedd y gwragedd wedi cerdded i’r pwll bob dydd yn y gobaith o weld codi eu gwŷr. Yn awr perswadiwyd hwy i fynd adref.[[times]]",
    "Parhaodd y cwest am saith diwrnod. Roedd ergyd wedi’i thanio yng nglo caled y Cribbwr, ym marn y rheithgor, ac wedi cynnau’r nwy. Ni welent fai ar neb.[[times]] Rhoddodd Vivian a’i Feibion £2,000 i’r gronfa, a rhoddodd Miss Talbot o Fargam £2,500. Câi gweddw bum swllt yr wythnos, a hanner coron am bob plentyn.[[times]]",
    "## Dau Swllt a Chwe Cheiniog",
    "Yn ysgol y gwaith copr yr oedd Wesleaid Tai-bach wedi bod yn addoli, ac roeddent wedi penderfynu codi capel. Roedd hen wraig o’r enw Mrs Clatworthy yn byw ar 3s. 6d. yr wythnos o’r plwyf. Daeth at yr ysgolfeistr a dweud y rhoddai swllt ohono. Hanner coron a adawai hynny iddi. Roedd y brydles ganddynt, ond nid oeddent wedi dechrau adeiladu pan ffrwydrodd y pwll.[[chapel]]",
    "Ei godi a wnaethant serch hynny. Daeth y dynion o’u gwaith a chloddio’r sylfeini eu hunain, ddeg troedfedd o ddyfnder. Agorwyd ef ar 2 Mai 1893, a seddau i 650, a dywedid bod 750 wedi mynd i mewn.[[chapel]]",
    "!! mo-chapel",
    "Daethpwyd â rhai o’r dynion a adawyd dan y dŵr allan bum mlynedd ar ôl y danchwa, ac ni chafwyd hyd i rai byth.[[chapel]] Ym mis Rhagfyr 1895 bu synau eto: llefain, a griddfan, a rhyw drydar o gerddoriaeth. Gwelwyd colomen yn eistedd ar wagen lo. Daeth y dynion i fyny ac ni fynnent fynd yn ôl. Chwerthin am eu pennau a wnaeth y papurau newydd.[[courier,mail]] Ond aeth yr arolygydd i lawr gyda’u hasiant, Isaac Evans, i fynd yn ofalus dros y gweithfeydd, a oedd mor fawr nes y cymerai nifer o ddyddiau iddynt.[[courier]] Y tro hwn ni fu tanchwa.",
    "Caeodd Morfa ar 10 Hydref 1913. Erbyn hynny roedd y gweithfeydd ymhell allan dan y môr.[[pit]]",
    "## Pwll y Grange",
    "Mae’r gwaith dur yn gorwedd ar ei ben erbyn hyn.[[pit]] Ond mae cofeb, ar dir y cwmni dur ei hun, lle bu Pwll y Grange. Cymdeithas Hanes Port Talbot a fynnodd hynny. Dadorchuddiwyd hi yn 1990, gan mlynedd ar ôl y danchwa olaf, ac mae hi i’r holl ddynion a bechgyn a fu farw ym Morfa o 1849 hyd 1913.[[stone]] Mae Theatr na nÓg wedi rhoi’r hanes ar lwyfan hefyd, a bu ‘Ysbryd y Pwll’ yn un o’i dramâu mwyaf poblogaidd.[[nog]]",
    "Felly mae’r pedwar sydd ar goll o restr 1870 yn cael eu cofio gyda’r lleill. Roeddent ym Morfa fore Dydd Sant Ffolant, pan ddaeth y tanwyr yn ôl a dweud bod popeth yn ddiogel, ac aethant i lawr at eu gwaith gyda John Vanstone a Thomas Vanstone a’r lleill.",
    "-> story-llanerch-colliery-explosion-1890.html | Llanerch, fis cyn tanchwa Morfa yn 1890",
    "-> town-port-talbot.html | Port Talbot a’i hanes",
])

STORY = dict(id="morfa-colliery-explosion-1870", era="industrial", art="pit", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-lower-duffryn-colliery-explosion-1858.html", "The Lower Duffryn Colliery explosion, 1858", "Tanchwa Glofa Lower Duffryn, 1858"),
         ("story-pentre-colliery-explosion-1871.html", "The Pentre Colliery explosion, 1871", "Tanchwa Glofa Pentre, 1871"),
         ("story-llanerch-colliery-explosion-1890.html", "Llanerch, 1890", "Llanerch, 1890"), ("town-port-talbot.html", "Port Talbot", "Port Talbot"),
         ("story-kenfig-under-the-sand.html", "Kenfig Under the Sand", "Cynffig dan y Tywod"), ("story-lords-of-afan.html", "The Lords of Afan", "Arglwyddi Afan"),
         ("event-senghenydd.html", "Senghenydd, 1913", "Senghennydd, 1913")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On 14 February 1870 an explosion at Morfa Colliery, Port Talbot, killed 29 men and boys. There were others in 1863 and 1890. The story of a pit under the sea, the noises that the men heard, and the rescuers who went in after them.",
  sumCy="Ar 14 Chwefror 1870 lladdodd tanchwa yng Nglofa Morfa, Port Talbot, 29 o ddynion a bechgyn. Bu rhai eraill yn 1863 ac 1890. Hanes pwll dan y môr, y synau a glywai’r dynion, a’r achubwyr a aeth i mewn ar eu hôl.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"morfa-colliery-explosion-1870": dict(cy_slug="tanchwa-glofa-morfa-1870", picture="c:Margam Sands and Port Talbot Steelworks - geograph.org.uk - 2313915.jpg",
    related=["llanerch-colliery-explosion-1890", "dinas-colliery-explosion-1879"], subjects=["industry"], dwb=[],
    refs=[
      (_O, "The Times", "The 1890 Morfa Colliery Disaster: Reports in The Times", "11 March to 30 July 1890", "The rescue, the inquest and the two reports to Parliament.", "Yr achub, y cwest a’r ddau adroddiad i’r Senedd.", _T),
      (_O, "House of Commons", "The Mining Accidents in Wales", "Hansard, 13 March 1890, vol 342 cc711-2", "The Home Secretary’s answers three days after.", "Atebion yr Ysgrifennydd Cartref dridiau wedyn.", _HAN),
      (_O, "The Cambrian", "Morfa Pit Explosion: the inquest", "1858, printed by the Northern Mine Research Society", "The four men of November 1858.", "Pedwar dyn Tachwedd 1858.", _N58),
      (_O, "Wrexham and Denbighshire Advertiser", "The Morfa Colliery disaster: the inquiry", "26 April 1890", "William Harding’s evidence.", "Tystiolaeth William Harding.", _WR),
      (_O, "Manchester Courier and South Wales Daily News", "A Haunted Pit", "11 and 13 December 1895", "The stoppage of December 1895.", "Atal y gwaith yn Rhagfyr 1895.", _MC),
      (_W, "Northern Mine Research Society", "Morfa Colliery Explosion, Port Talbot, 1870", "from the Inspector’s report and the Colliery Guardian", "The explosion of 14 February 1870, with the names.", "Tanchwa 14 Chwefror 1870, gyda’r enwau.", _N70),
      (_W, "Northern Mine Research Society", "Morfa Colliery Explosion, Port Talbot, 1863", "from the Inspector’s report and the Colliery Guardian", "The explosion of 17 October 1863, with the names.", "Tanchwa 17 Hydref 1863, gyda’r enwau.", _N63),
      (_W, "Northern Mine Research Society", "Morfa Colliery, Port Talbot", "from the books of Ray Lawrence", "The pit from 1847 to 1913.", "Y pwll o 1847 hyd 1913.", _NC),
      (_W, "John Ball", "Wesley Chapel, Incline Row, Taibach", "People’s Collection Wales", "The chapel and the copper works.", "Y capel a’r gwaith copr.", _CH),
      (_W, "Lynne Rees", "Morfa Colliery memorial", "People’s Collection Wales", "The memorial of 1990.", "Cofeb 1990.", _MEM),
    ])}
