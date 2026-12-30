"""The Pentre Colliery explosion, Rhondda, 24 February 1871: a long read (story-pentre-colliery-explosion-1871.html,
/en/long-reads/pentre-colliery-explosion-1871, /cy/erthyglau/tanchwa-glofa-pentre-1871).

Every source cited here was opened and read; no Wikipedia. Refused and left alone: Welsh Newspapers Online, Welsh Coal Mines, WikiTree,
Historic Place Names, Durham Mining Museum (bad certificate), three of the Heneb Rhondda pages. The NMRS page would not come through curl
(the connection dropped) and was read through the ordinary page reader, so its few quoted words should be looked at again by the checker.
The dead: 38 (NMRS, Heneb, the village's own history site), two of them rescuers. The Western Mail's first figure was 41.
How many were below: NMRS says forty; the copy of the Western Mail says "30" and, two pages on, one husband and "the other 38".
Mr Kelly (Western Mail: Kelley and Kelly): NMRS has him at the pit in minutes; the Western Mail says that he was sent for from Cardiff. The paper of the day is followed.
Young Rosser: 21 on both lists of the dead, 23 in the NMRS text. John Ray (Western Mail) is John Rae in NMRS.
William Lewis: 68 in the Western Mail, 38 in NMRS, so no age is given. The names: 22 on the NMRS list, and John Griffiths only in the Western Mail.
The Corys: Heneb says that Cory Brothers bought the colliery in 1861; the Western Mail names two Corys among four partners in 1871.
NMRS prints a shaft of "4 feet": left out. "An abundance of wind" and the lamps are given there to "the Inspector".
"""
from lrkit import SA2, BY2, PD, fig, sources

BY4 = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0")
_O, _B, _W = "p", "b", "w"
_src, _own = sources("ptr-")

_N = "https://nmrs.org.uk/mines-map/accidents-disasters/glamorganshire/"
_N71 = _N + "pentre-colliery-explosion-rhondda-valley-1871/"
_N69 = _N + "ferndale-colliery-explosion-rhondda-valley-1869/"
_WM = "https://www.pentre-rhondda.org.uk/pentre-colliery-disaster-1871/"
_SNIP = "https://www.pentre-rhondda.org.uk/history-snippets/"
_RCT = "https://webapps.rctcbc.gov.uk/heritagetrail/english/rhondda/pentre.html"
_TON = "https://webapps.rctcbc.gov.uk/heritagetrail/english/rhondda/tonpentre.html"
_HEN = "https://heneb.org.uk/archive/ggat/cadw/historic_landscape/Rhondda/English/Rhondda_009.htm"
_H71 = "https://api.parliament.uk/historic-hansard/commons/1871/feb/13/leave-first-reading"
_H72 = "https://api.parliament.uk/historic-hansard/commons/1872/feb/12/leave-first-reading"
_ACT = "https://www.legislation.gov.uk/ukpga/Vict/35-36/76/pdfs/ukpga_18720076_en.pdf"
_DWB = "https://biography.wales/article/s-BRUC-AUS-1815"
_CADW = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13126"

FIGS = {
    "ptr-valley": fig("View of the Rhondda from Penrhys, Rhondda Cynon Taf, Wales.jpg", "Rosser1954", BY4,
        "The Rhondda Fawr from Penrhys. Pentre is one of the villages that run together along the floor of this valley",
        "Y Rhondda Fawr o Benrhys. Mae Pentre’n un o’r pentrefi sy’n rhedeg i’w gilydd ar hyd llawr y cwm hwn", 960, 506),
    "ptr-ynysfeio": fig("Ynysfeio Colliery (4786034).jpg", "Martin Ridley Collection", PD,
        "Ynysfeio Colliery at Treherbert, in the same valley as Pentre: the stack, the winding gear and the houses beside them",
        "Glofa Ynysfeio yn Nhreherbert, yn yr un cwm â Phentre: y simnai, y gêr weindio a’r tai yn eu hymyl", 994, 713),
    "ptr-treorchy": fig("Treorchy-6760698615 o.jpg", "Ben Salter", BY2,
        "Treorchy, which took the place of Pentre as the shopping town when Pentre Colliery closed",
        "Treorci, a gymerodd le Pentre fel y dref siopa pan gaeodd Glofa Pentre", 1280, 853),
}

CITES = dict([
    _src("mail", "Western Mail, February 1871", "Western Mail, Chwefror 1871", "Explosion at the Pentre Colliery in the Rhondda Valley", "Western Mail, February 1871, copied out on the Pentre village history site", "Western Mail, Chwefror 1871, wedi’i gopïo ar wefan hanes pentref Pentre",
         "The night at the pit, the rescuers, the first names, and the opening of the inquest.", "Y noson wrth y pwll, yr achubwyr, yr enwau cyntaf, ac agor y cwest.", _WM),
    _src("nmrs", "NMRS, Pentre Colliery, 1871", "NMRS, Glofa Pentre, 1871", "Pentre Colliery Explosion, Rhondda Valley, 1871", "Northern Mine Research Society, from the Mines Inspector’s report for 1871 and the Colliery Guardian, March 1871", "Northern Mine Research Society, o adroddiad Arolygydd y Glofeydd am 1871 a’r Colliery Guardian, Mawrth 1871",
         "The names, the findings of the inspectors, the verdict and the families.", "Yr enwau, casgliadau’r arolygwyr, y rheithfarn a’r teuluoedd.", _N71),
    _src("ferndale", "NMRS, Ferndale Colliery, 1869", "NMRS, Glofa Ferndale, 1869", "Ferndale Colliery Explosion, Rhondda Valley, 1869", "Northern Mine Research Society, from the Colliery Guardian, June to October 1869", "Northern Mine Research Society, o’r Colliery Guardian, Mehefin hyd Hydref 1869",
         "The two explosions over the mountain, and what the jury asked for.", "Y ddwy danchwa dros y mynydd, a’r hyn y gofynnodd y rheithgor amdano.", _N69),
    _src("trail", "Rhondda Cynon Taf Libraries, Pentre", "Llyfrgelloedd Rhondda Cynon Taf, Pentre", "Heritage Trail: Pentre", "Rhondda Cynon Taf Libraries", "Llyfrgelloedd Rhondda Cynon Taf",
         "The farm, the lease of 1857, the shops, the Engine Works and the landslide.", "Y fferm, prydles 1857, y siopau, y Rhondda Engine Works a’r tirlithriad.", _RCT),
    _src("ton", "Rhondda Cynon Taf Libraries, Ton Pentre", "Llyfrgelloedd Rhondda Cynon Taf, Ton Pentre", "Heritage Trail: Ton Pentre", "Rhondda Cynon Taf Libraries", "Llyfrgelloedd Rhondda Cynon Taf",
         "The old parish church and the farm at Ton.", "Hen eglwys y plwyf a’r fferm yn y Ton.", _TON),
    _src("heneb", "Heneb, Ystrad and Pentre", "Heneb, Ystrad a Phentre", "Historic Landscape Characterisation, the Rhondda: 009 Ystrad and Pentre", "Glamorgan-Gwent Archaeological Trust, now part of Heneb", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, rhan o Heneb bellach",
         "The growth of the village, the railway, the output and the closing of the pit.", "Twf y pentref, y rheilffordd, y cynnyrch a chau’r pwll.", _HEN),
    _src("bill", "Hansard, 13 February 1871", "Hansard, 13 Chwefror 1871", "Mines Regulation Bill: Leave, First Reading", "House of Commons, vol 204 cc193-7", "Tŷ’r Cyffredin, cyf. 204 cc193-7",
         "The Home Secretary’s Bill, eleven days before the explosion.", "Mesur yr Ysgrifennydd Cartref, un diwrnod ar ddeg cyn y danchwa.", _H71),
    _src("second", "Hansard, 12 February 1872", "Hansard, 12 Chwefror 1872", "Mines Regulation Bill: Leave, First Reading", "House of Commons, vol 209 cc232-50", "Tŷ’r Cyffredin, cyf. 209 cc232-50",
         "The thousand deaths a year, the managers, and the man at the shaft.", "Y mil o farwolaethau’r flwyddyn, y rheolwyr, a’r dyn wrth y siafft.", _H72),
    _src("act", "Coal Mines Regulation Act 1872", "Deddf Rheoleiddio Glofeydd 1872", "Coal Mines Regulation Act 1872", "35 & 36 Vict. c. 76, legislation.gov.uk", "35 a 36 Vict. p. 76, legislation.gov.uk",
         "Section 26 on managers, and general rules 2, 18 and 30.", "Adran 26 ar reolwyr, a rheolau cyffredinol 2, 18 a 30.", _ACT),
    _src("bruce", "Dictionary of Welsh Biography, Henry Austin Bruce", "Y Bywgraffiadur Cymreig, Henry Austin Bruce", "Bruce, Henry Austin (1815–1895), 1st baron Aberdare", "James Frederick Rees, Dictionary of Welsh Biography", "James Frederick Rees, Y Bywgraffiadur Cymreig",
         "The Home Secretary who was born at Duffryn, Aberdare.", "Yr Ysgrifennydd Cartref a aned yn Nyffryn, Aberdâr.", _DWB),
    _src("cadw", "Cadw, St Peter’s, Pentre", "Cadw, Sant Pedr, Pentre", "St Peter’s Parish Church, Pentre (listed building 13126)", "Cadw", "Cadw",
         "Who built the church, what it cost, and when it was consecrated.", "Pwy a gododd yr eglwys, ei chost, a phryd y cysegrwyd hi.", _CADW),
    _src("snippets", "Pentre village history", "Hanes pentref Pentre", "History: Snippets", "pentre-rhondda.org.uk", "pentre-rhondda.org.uk",
         "The street names, the glee singers, Mabon, and the film of 1937.", "Enwau’r strydoedd, y cantorion glee, Mabon, a ffilm 1937.", _SNIP),
])

TITLE = "Pentre, 1871: The Night the Rescuers Went Down for 36 Men"
TITLE_CY = "Pentre, 1871: Y Noson yr Aeth yr Achubwyr at 36 o Ddynion"

P_EN = _own([
    "At twenty past nine on a Friday night in winter the crockery began to rattle in the cottages of Pentre. The furniture moved. A brick came through the roof of one of the houses. People went out into the dark to see what had happened, and most of them thought that a boiler had burst.[[mail]]",
    "It was 24 February 1871, and it was the pit that had exploded. Thirty-eight men and boys were killed at Pentre Colliery in the Rhondda. Thirty-six of them were at work on the night shift. The other two had been safe on the surface, and went down to look for them.[[nmrs,mail]]",
    "|| Date | Friday 24 February 1871, twenty past nine at night",
    "|| Place | Pentre Colliery, in the parish of Ystradyfodwg, Rhondda Fawr",
    "|| Lives lost | 38, two of them rescuers",
    "|| Left behind | 20 widows and 70 children",
    "|| Cause | A sudden rush of gas, probably lit at the furnace, the jury found",
    "|| The pit closed | 1929",
    "## A Farm Called the Village",
    "There was a Pentre before there was a village. Y Pentref was the name of a farm, a large one with its buildings about it, and in Cymraeg (Welsh) the word means a village or a homestead.[[trail]] The parish church stood close by at Ton, by another farm and a few cottages. People had worshipped on that spot since perhaps the sixth or seventh century.[[ton]]",
    "In 1857 Edward Curteis of Llandaff took a lease of the coal under Tyr-y-Pentre from the owner, Griffith Llewellyn of Baglan. Two levels were opened at once, the Pentre and the Church, driven straight into the hillside.[[trail]] The railway came up after them. The Taff Vale Railway decided in 1858 to build a station at Ystrad, and by 1861 it was carrying passengers.[[heneb]]",
    "The best coal lay deeper. By the beginning of 1864 shafts had been sunk to reach the steam coal, and now there was a village as well as a colliery.[[trail]] It ran in one long line beside the road, and then in rows of terraces behind it. A map surveyed in 1875 shows two schools, two Methodist chapels, a vicarage, a brickworks, and at least five inns.[[heneb]] The landlord’s family is still there in the names of the streets. There is a Llewellyn Street, and a Baglan Street, and a Madeline Street for his wife.[[snippets]]",
    "!! ptr-valley",
    "By 1871 there were twenty-one pits in the parish of Ystradyfodwg, and between them they raised nearly a million and a half tons of coal a year.[[mail]] Pentre was one of the smaller ones. It had about two hundred men, and in 1870 it raised 50,791 tons. It belonged to four partners: John Cory, Richard Cory the younger, James Ware, and Mr Kelly, who was the general manager.[[mail]]",
    "## A Seam That Nobody Feared",
    "The shaft was 212 yards deep. It passed through the Two Feet Nine Inch seam on its way down to the Four Feet, and coal from the upper seam was brought down sloping roads to the bottom of the pit and wound up from there.[[nmrs]]",
    "A pit has to breathe. At Pentre fresh air went down two of the shafts and came back up a third, and a furnace burning underground kept it moving, because hot air rises.[[nmrs]] Many collieries were aired in this way. The danger was plain enough. If gas ever came out of the coal faster than the air could thin it, the draught that carried it away would carry it to a fire.",
    "People in the Rhondda knew what gas could do. Just over the mountain was Ferndale Colliery, which had exploded in 1867, and again in June 1869, when fifty-three were killed.[[mail,ferndale]] The second jury at Ferndale said that the windways were too small and the air not properly shared out. It asked for a Government inspector to visit the pit every three months.[[ferndale]]",
    "But Pentre was not Ferndale. It had never had a serious accident of any kind.[[mail]] No explosion had been recorded in the Two Feet Nine Inch seam in the Rhondda or in the valley of Aberdare, and it was not thought to be a fiery one.[[nmrs]]",
    "!! ptr-ynysfeio",
    "## Twenty Past Nine",
    "Most of the men worked by day. A smaller number went down at night, and there were about forty that Friday.[[mail,nmrs]]",
    "The blast went along the workings and came up the shafts. It threw the cage of the winding shaft up into the headgear and broke the headgear to pieces.[[nmrs]] The tall stack near the mouth of the pit was split from top to bottom. Bricks came down on cottages hundreds of yards away, and for several minutes the air was thick with dust.[[mail,nmrs]]",
    "Men, women and children ran to the pit as they were, half dressed. The Western Mail’s man was told that they were almost cheerful at first. There were two boilers at the colliery, and a burst boiler was not such a terrible thing. Then word went round that it was the gas.[[mail]]",
    "One woman, whose husband was below, went to the edge of the shaft and called down to him. She thought that she heard an answer. Others thought so too, and everybody stood still to listen. A collier shouted down, and waited, and shouted again, and then a third time. There was only the echo.[[mail]]",
    "For some time nobody was in charge. There were plenty of strong and willing men, and no one to tell them what to do. A messenger was sent to Cardiff for Mr Kelly, who drove hard and came in a few hours. A doctor was sent for.[[mail]] Then William Rosser arrived. He was the underground agent, the man who had the running of the pit below ground, and when he came there was some order.[[mail]]",
    "They cleared the wreckage from the mouth of the pit. The ropes of both cages were wound on one great drum, so they took one of them off to let the other cage work by itself.[[mail]]",
    "## Two O’Clock in the Morning",
    "The bad air that is left after an explosion is called afterdamp. It could not be seen, but the people at the top of the pit knew that it was there, and that it killed.[[mail]]",
    "The first party went down at two o’clock. There were six of them: John Edwards, Morgan Morgans, John Johns, David Evans the carpenter, Joseph Thomas, and William Rosser’s son, who was called William Rosser too.[[mail,nmrs]] He was twenty-one and unmarried. Joseph Thomas was thirty, and he was unmarried as well. They were both colliers.[[mail]]",
    "The father had meant to go himself, and the son would not let him.[[nmrs]] The father tried to stop the son from going, and could not do that either.[[mail]]",
    "Those at the top waited, and nobody came back. At last they signalled to the hitcher, the man who loaded the cage at the bottom, and wound it up. It was empty.[[mail]] So William Rosser went down after all, and a collier named John Ray went with him.[[mail,nmrs]]",
    "A quarter of an hour later the cage brought up Morgan Morgans, unconscious. He had felt the gas overcoming him and had just managed to get back to the shaft, and there the hitcher had helped him into the cage.[[mail]] A third party went down now, and it was no longer the night shift that they were looking for. They were looking for the men who had gone to find the night shift.[[mail]]",
    "William Rosser had found his son. He had gone some way into the workings, and there he was, still alive. The father took hold of him and tried to drag him back towards the shaft. But the gas was in his own lungs by then, and he had not the strength. In the end he had to leave him, or die there beside him. He reached the shaft more dead than alive.[[mail]]",
    "Nearly every man of the first two parties was brought out unconscious. Joseph Thomas and the younger William Rosser were dead.[[mail]]",
    "The father had come round, and was standing at the top watching the cage. Somebody touched him on the shoulder. ‘It’s your son they are bringing, Mr. Rosser.’ He looked for a moment at the young man’s face. Then he went into the weigh-house, and the crowd moved aside to let him through.[[mail]]",
    "## A Thought of Glory",
    "Dr Phillips was the first of the doctors to come. He went down without hesitating, and he stayed there for hours, as far in as the fresh air reached, and treated the rescuers as they were carried out to him.[[mail]]",
    "By the early morning engineers and agents had come from other collieries, up the valley and down it: Mr Joseph from Cwmparc, Mr Dalglish from Llwynypia, Thomas Curnew from the Bute Colliery, John Williams from Abergorki, Thomas David from Blaencwm, Henry Lewis from Tynewydd, Jacob Ray from the Ton.[[mail]] Nobody could say how the news of a pit accident travelled, the Western Mail wrote, but it flew across the country, and brought help with it.[[mail]]",
    "They worked in relays through the night and the next day, and mended the air as they went.[[mail]] ‘There were men on Saturday morning in the little colliery village of Pentre who did as heroic deeds as ever immortalised a soldier,’ the paper said, ‘and did them without a thought of glory, and without a hope of reward.’[[mail]]",
    "None of the night shift was found alive.[[mail]] By one o’clock on Saturday afternoon six of the dead had been brought up and named.[[mail]] All of them were brought up in the end, and so were the three horses.[[nmrs]]",
    "## The Names",
    "The six were John Miles, George Day, John Griffiths, William Lewis the flueman, and the two rescuers, Joseph Thomas and William Rosser.[[mail]]",
    "Then came the others. Henry Backer was thirty-six, and left a wife and five children. George Coburn left a wife and two. Thomas Griffiths was forty-eight, with a wife and eight children. Morgan Jones was sixty-five, and had seven. Henry Haines and William Meredith were seventeen.[[nmrs]]",
    "There were Enoch Davies and Robert Davies, Samuel Evans, William Howells, John Hughes, James Jones, John Michael, Daniel Morgan and David Morgan, John Sullivan and Walter Williams.[[nmrs]] That is twenty-three names, from two lists. Fifteen more were killed whose names are on neither.",
    "The first reports said that forty-one had died.[[mail]] The number was settled later at thirty-eight.[[nmrs,heneb]] They left twenty widows, seventy children without a father, and several others who had depended on them.[[nmrs]]",
    "## The Pentre Inn",
    "The coroner, George Overton, came up by the 12.32 train that Saturday, with John Cory and James Ware. He looked at what was left of the pit top and opened the inquest straight away at the Pentre Inn.[[mail]]",
    "Eighteen men were sworn on the jury, with John Jones as foreman. Overton said that he was glad to see good, practical colliers among them. He wanted only one thing done that day. The jury would go round and see the six who had been found, and he would sign the papers, so that their families could bury them. The rest could wait for a fortnight, until people were calmer and the Government inspector, Mr Wales, had been able to go through the pit.[[mail]]",
    "Thomas Wales went down with another inspector, Mr Brough. They examined the north side of the workings, to the end of a road called the No. 3 heading, where a man named Elias Thomas had his place.[[nmrs]] That was where the gas had come out, Wales believed. The current of air had taken it down Gravell’s heading and along the incline until it reached the furnace, and there it caught fire. The flame ran back through the pit, and lit more gas as it went.[[nmrs]]",
    "The jury agreed, every one of them. The explosion was caused by ‘a sudden discharge of gas’, which had probably been lit at the furnace. None of the officials of the colliery was to blame.[[nmrs]]",
    "But the jury wanted something done. There ought to be a night banksman at the colliery, they said, a man at the top of the shaft all through the night.[[nmrs]] They asked too for the inspector’s advice to be carried out. Wales had found the air of the pit satisfactory, but he did not like its narrow shafts. ‘I do not approve of these small pits,’ he said. His advice was to sink a new shaft for the bad air, twelve to fourteen feet across, and in place of the furnaces to have a fan at the top that would draw from 80,000 to 100,000 cubic feet of air a minute.[[nmrs]] A fan has no flame.",
    "In a new valley, the report said, the only safeguard for human life was ‘an abundance of wind’.[[nmrs]]",
    "## A Man at the Shaft",
    "There was already a Bill before Parliament. Henry Austin Bruce, the Home Secretary, had brought it in on 13 February, eleven days before the explosion at Pentre.[[bill]] He knew about coal. He had been born at Aberdare, over the mountain from the Rhondda, and had been the magistrate for Merthyr and Aberdare and then the Member for Merthyr.[[bruce]] But the session ended, and it was not law. In February 1872 he had to begin again.[[second]]",
    "A thousand people were killed every year in the mines, he told the House of Commons. The Bill was a stronger one now. Every colliery must have a manager whose name was registered, and the new ones must pass an examination. And there must always be somebody in attendance at the shaft, for there had been accidents when nobody was at the pit-head, and men below had been left in danger when they might have been brought out sooner.[[second]]",
    "The jury at the Pentre Inn had asked for a man like that. A rule about it became law that year, in the Coal Mines Regulation Act. For as long as anybody was below ground, by day or by night, a competent man had to be there to work the winding engine.[[act]] The places where men worked had to be inspected with a safety lamp before each shift, if gas had been found in the pit in the past year. And the miners could choose two of their own number to go through every part of the pit once a month and write down what they saw.[[act]]",
    "## The Cathedral of the Rhondda",
    "Pentre went on growing. The output of the colliery rose from 59,000 tons in 1874 to 159,000 in 1884, under Cory Brothers of Cardiff.[[heneb]] Griffith Llewellyn and William Cubitt opened the Rhondda Engine Works in the village in 1874, and for forty years most of the new pits of the valley had their steel headgear and their cages from Pentre.[[trail]] The Rhondda Welsh Glee Singers were formed there in 1877.[[snippets]] The Rhondda’s first Member of Parliament, the miners’ leader William Abraham, whom everybody called Mabon, came to live in Llewellyn Street.[[snippets]]",
    "Llewellyn gave the village a church, St Peter’s, with a great tower that stands over the main street. He died before it was finished, and his wife Madelina paid for the rest. It cost £20,000, and was consecrated on 28 July 1890. People call it the Cathedral of the Rhondda.[[cadw,trail]]",
    "The colliery closed in 1929.[[heneb]] The shops of Pentre had served the whole of the upper valley, and now the trade went to Treorchy.[[trail]] In 1937 a film was made about places where there was no work, and it showed the colliers of Pentre putting up a building for themselves, where they could learn carpentry and how to mend shoes.[[snippets]]",
    "!! ptr-treorchy",
    "The pit has gone, and the ground is used for recreation.[[heneb]] A hundred and fifty years after the explosion the village’s own history site printed the Western Mail’s report again, from the brick through the roof to the opening of the inquest. Its author had searched the records for the thirty-eight, and believed that some of their descendants were living in the district still. There was one, he knew, in Australia.[[mail]]",
    "Edwards, Morgans, Johns, Evans, Thomas and Rosser: those were the six who got into the cage at two o’clock in the morning. The headgear lay in pieces around them, and nobody had answered from the shaft. But there were men at the bottom of it, and so they went.",
    "-> story-dinas-colliery-explosion-1879.html | Dinas, 1879, lower down the same valley",
    "-> story-tynewydd-inundation-1877.html | Tynewydd, 1877, when the rescuers brought men out alive",
])

P_CY = _own([
    "Am ugain munud wedi naw ar nos Wener yn y gaeaf dechreuodd y llestri ysgwyd ym mythynnod Pentre. Symudodd y dodrefn. Daeth bricsen drwy do un o’r tai. Aeth pobl allan i’r tywyllwch i weld beth oedd wedi digwydd, a thybiai’r rhan fwyaf ohonynt mai boeler oedd wedi ffrwydro.[[mail]]",
    "24 Chwefror 1871 oedd hi, a’r pwll oedd wedi ffrwydro. Lladdwyd tri deg wyth o ddynion a bechgyn yng Nglofa Pentre yn y Rhondda. Roedd tri deg chwech ohonynt wrth eu gwaith ar y sifft nos. Bu’r ddau arall yn ddiogel ar yr wyneb, ac aethant i lawr i chwilio amdanynt.[[nmrs,mail]]",
    "|| Dyddiad | Nos Wener 24 Chwefror 1871, ugain munud wedi naw",
    "|| Lle | Glofa Pentre, ym mhlwyf Ystradyfodwg, Rhondda Fawr",
    "|| Bywydau a gollwyd | 38, dau ohonynt yn achubwyr",
    "|| Y rhai a adawyd | 20 o weddwon a 70 o blant",
    "|| Achos | Rhuthr sydyn o nwy, a daniwyd yn ôl pob tebyg wrth y ffwrnais, yn ôl y rheithgor",
    "|| Cau’r pwll | 1929",
    "## Fferm o’r enw y Pentref",
    "Roedd yno Bentre cyn bod yno bentref. Y Pentref oedd enw fferm, un fawr a’i hadeiladau o’i chwmpas.[[trail]] Safai eglwys y plwyf gerllaw yn y Ton, wrth fferm arall ac ychydig fythynnod. Bu pobl yn addoli yn y fan honno ers y chweched neu’r seithfed ganrif, efallai.[[ton]]",
    "Yn 1857 cymerodd Edward Curteis o Landaf brydles ar y glo dan Dyr-y-Pentre gan y perchennog, Griffith Llewellyn o Faglan. Agorwyd dwy lefel ar unwaith, y Pentre a’r Church, a’u gyrru’n syth i ochr y bryn.[[trail]] Daeth y rheilffordd i fyny ar eu hôl. Yn 1858 penderfynodd Rheilffordd Cwm Taf godi gorsaf yn Ystrad, ac erbyn 1861 roedd yn cludo teithwyr.[[heneb]]",
    "Yn ddyfnach y gorweddai’r glo gorau. Erbyn dechrau 1864 roedd siafftiau wedi’u suddo i gyrraedd y glo ager, a bellach roedd yno bentref yn ogystal â glofa.[[trail]] Rhedai’n un llinell hir wrth ymyl y ffordd, ac yna’n rhesi o dai teras y tu ôl iddi. Dengys map a fesurwyd yn 1875 ddwy ysgol, dau gapel Methodistaidd, ficerdy, gwaith brics, ac o leiaf bum tafarn.[[heneb]] Mae teulu’r tirfeddiannwr yno o hyd yn enwau’r strydoedd. Mae Llewellyn Street yno, a Baglan Street, a Madeline Street ar ôl ei wraig.[[snippets]]",
    "!! ptr-valley",
    "Erbyn 1871 roedd dau ddeg un o byllau ym mhlwyf Ystradyfodwg, a rhyngddynt codent bron filiwn a hanner o dunelli o lo’r flwyddyn.[[mail]] Un o’r rhai llai oedd Pentre. Roedd ynddo tua dau gant o ddynion, ac yn 1870 cododd 50,791 o dunelli. Pedwar partner oedd piau’r lofa: John Cory, Richard Cory yr ieuengaf, James Ware, a Mr Kelly, y rheolwr cyffredinol.[[mail]]",
    "## Gwythïen nad oedd neb yn ei hofni",
    "Roedd y siafft yn 212 o lathenni o ddyfnder. Âi drwy wythïen y Two Feet Nine Inch ar ei ffordd i lawr i’r Four Feet, a deuai glo’r wythïen uchaf i lawr ffyrdd ar oledd i waelod y pwll, i’w godi oddi yno.[[nmrs]]",
    "Rhaid i bwll anadlu. Ym Mhentre âi awyr iach i lawr dwy o’r siafftiau a deuai’n ôl i fyny’r drydedd, a ffwrnais yn llosgi dan ddaear a’i cadwai i symud, oherwydd mae awyr boeth yn codi.[[nmrs]] Fel hyn yr awyrid llawer o lofeydd. Roedd y perygl yn ddigon amlwg. Pe deuai nwy o’r glo yn gynt nag y gallai’r awyr ei deneuo, byddai’r drafft a’i cludai ymaith yn ei gludo at dân.",
    "Gwyddai pobl y Rhondda beth a allai nwy ei wneud. Yn union dros y mynydd roedd Glofa Ferndale, a ffrwydrodd yn 1867, ac eto ym mis Mehefin 1869, pan laddwyd pum deg tri.[[mail,ferndale]] Dywedodd yr ail reithgor yn Ferndale fod y ffyrdd gwynt yn rhy fach ac nad oedd yr awyr yn cael ei rhannu’n iawn. Gofynnodd i arolygydd y Llywodraeth ymweld â’r pwll bob tri mis.[[ferndale]]",
    "Ond nid Ferndale oedd Pentre. Ni fu yno erioed ddamwain ddifrifol o unrhyw fath.[[mail]] Nid oedd sôn am danchwa yng ngwythïen y Two Feet Nine Inch yn y Rhondda nac yng nghwm Aberdâr, ac nid ystyrid hi’n wythïen danllyd.[[nmrs]]",
    "!! ptr-ynysfeio",
    "## Ugain munud wedi naw",
    "Yn y dydd y gweithiai’r rhan fwyaf o’r dynion. Âi nifer llai i lawr yn y nos, ac roedd tua deugain y nos Wener honno.[[mail,nmrs]]",
    "Aeth y chwythiad ar hyd y gweithfeydd a daeth i fyny’r siafftiau. Taflodd y chwyth gaets y siafft weindio i fyny i’r gêr uwchben a drylliodd y gêr.[[nmrs]] Holltwyd y simnai dal ger ceg y pwll o’i phen i’w gwaelod. Daeth brics i lawr ar fythynnod gannoedd o lathenni i ffwrdd, ac am rai munudau roedd yr awyr yn dew gan lwch.[[mail,nmrs]]",
    "Rhedodd dynion, merched a phlant at y pwll fel yr oeddent, yn hanner gwisgo. Dywedwyd wrth ddyn y Western Mail eu bod bron yn siriol ar y dechrau. Roedd dau foeler yn y lofa, ac nid oedd boeler wedi ffrwydro yn beth mor ofnadwy â hynny. Yna aeth y gair ar led mai’r nwy oedd wedi tanio.[[mail]]",
    "Aeth un wraig, yr oedd ei gŵr i lawr, at ymyl y siafft a galw arno. Tybiodd iddi glywed ateb. Tybiodd eraill hynny hefyd, a safodd pawb yn llonydd i wrando. Gwaeddodd glöwr i lawr, ac aros, a gweiddi eto, ac yna’r drydedd waith. Dim ond yr atsain oedd yno.[[mail]]",
    "Am beth amser nid oedd neb wrth y llyw. Roedd yno ddigon o ddynion cryf a pharod, ac neb i ddweud wrthynt beth i’w wneud. Anfonwyd negesydd i Gaerdydd at Mr Kelly, a yrrodd yn galed a chyrraedd ymhen ychydig oriau. Anfonwyd am feddyg.[[mail]] Yna daeth William Rosser. Ef oedd yr asiant tanddaearol, y dyn a ofalai am redeg y pwll o dan y ddaear, a phan ddaeth ef bu peth trefn.[[mail]]",
    "Cliriwyd y llanast o geg y pwll. Ar un drwm mawr yr oedd rhaffau’r ddau gaets, felly tynnwyd un ohonynt i ffwrdd er mwyn i’r caets arall weithio ar ei ben ei hun.[[mail]]",
    "## Dau o’r gloch y bore",
    "‘Afterdamp’ oedd enw’r glowyr ar yr awyr ddrwg sydd ar ôl wedi tanchwa. Ni ellid ei gweld, ond gwyddai’r bobl ar ben y pwll ei bod yno, a’i bod yn lladd.[[mail]]",
    "Aeth y criw cyntaf i lawr am ddau o’r gloch. Roedd chwech ohonynt: John Edwards, Morgan Morgans, John Johns, David Evans y saer, Joseph Thomas, a William Rosser yr ieuengaf, mab yr asiant tanddaearol.[[mail,nmrs]] Roedd y mab yn un ar hugain oed ac yn ddibriod. Tri deg oed oedd Joseph Thomas, ac roedd yntau’n ddibriod. Glowyr oedd y ddau.[[mail]]",
    "Roedd y tad wedi bwriadu mynd ei hun, ac ni adawai’r mab iddo.[[nmrs]] Ceisiodd y tad rwystro’r mab rhag mynd, ac ni allai wneud hynny ychwaith.[[mail]]",
    "Arhosodd y rhai ar y top, ac ni ddaeth neb yn ôl. O’r diwedd rhoesant arwydd i’r bachwr, y dyn a lwythai’r caets yn y gwaelod, a’i godi. Roedd yn wag.[[mail]] Felly aeth William Rosser i lawr wedi’r cwbl, ac aeth glöwr o’r enw John Ray gydag ef.[[mail,nmrs]]",
    "Chwarter awr yn ddiweddarach daeth y caets â Morgan Morgans i fyny, yn anymwybodol. Roedd wedi teimlo’r nwy yn ei drechu ac wedi llwyddo o’r braidd i gyrraedd y siafft, ac yno roedd y bachwr wedi’i helpu i’r caets.[[mail]] Aeth trydydd criw i lawr yn awr, ac nid am y sifft nos yr oeddent yn chwilio mwyach. Chwilio yr oeddent am y dynion a aethai i chwilio am y sifft nos.[[mail]]",
    "Roedd William Rosser wedi dod o hyd i’w fab. Aethai gryn bellter i mewn i’r gweithfeydd, a dyna lle’r oedd, yn dal yn fyw. Gafaelodd y tad ynddo a cheisio ei lusgo’n ôl tua’r siafft. Ond roedd y nwy yn ei ysgyfaint yntau erbyn hynny, ac nid oedd ganddo’r nerth. Yn y diwedd bu’n rhaid iddo ei adael, neu farw yno wrth ei ochr. Cyrhaeddodd y siafft yn fwy marw na byw.[[mail]]",
    "Yn anymwybodol y daethpwyd â bron bob dyn o’r ddau griw cyntaf allan. Roedd Joseph Thomas a’r William Rosser ieuengaf wedi marw.[[mail]]",
    "Roedd y tad wedi dod ato’i hun, ac yn sefyll ar y top yn gwylio’r caets. Cyffyrddodd rhywun â’i ysgwydd a dweud mai ei fab ef oedd yn dod i fyny. Edrychodd am ennyd ar wyneb y dyn ifanc. Yna aeth i mewn i’r tŷ pwyso, a symudodd y dyrfa o’r neilltu i’w adael drwodd.[[mail]]",
    "## Heb feddwl am ogoniant",
    "Dr Phillips oedd y cyntaf o’r meddygon i gyrraedd. Aeth i lawr heb oedi, ac arhosodd yno am oriau, mor bell i mewn ag y cyrhaeddai’r awyr iach, a thrin yr achubwyr fel y cludid hwy allan ato.[[mail]]",
    "Erbyn y bore bach roedd peirianwyr ac asiantiaid wedi dod o lofeydd eraill, i fyny’r cwm ac i lawr: Mr Joseph o Gwm-parc, Mr Dalglish o Lwynypia, Thomas Curnew o Lofa Bute, John Williams o Abergorci, Thomas David o Flaen-cwm, Henry Lewis o Dynewydd, Jacob Ray o’r Ton.[[mail]] Ni allai neb ddweud sut y teithiai’r newydd am ddamwain mewn pwll, meddai’r Western Mail, ond hedfanai ar draws y wlad, a dod â chymorth gydag ef.[[mail]]",
    "Gweithiasant bob yn griw drwy’r nos a thrwy’r dydd wedyn, gan drwsio’r awyr wrth fynd.[[mail]] Ym mhentref bach glofaol Pentre y bore Sadwrn hwnnw, meddai’r papur, roedd dynion a wnaeth bethau mor arwrol â’r rhai a anfarwolodd unrhyw filwr, a’u gwneud heb feddwl am ogoniant a heb obaith am wobr.[[mail]]",
    "Ni chafwyd neb o’r sifft nos yn fyw.[[mail]] Erbyn un o’r gloch brynhawn Sadwrn roedd chwech o’r meirw wedi’u codi a’u henwi.[[mail]] Codwyd pob un ohonynt yn y diwedd, a’r tri cheffyl hefyd.[[nmrs]]",
    "## Yr enwau",
    "Y chwech oedd John Miles, George Day, John Griffiths, William Lewis, dyn y ffliw, a’r ddau achubwr, Joseph Thomas a William Rosser.[[mail]]",
    "Yna daeth y lleill. Roedd Henry Backer yn dri deg chwech, a gadawodd wraig a phump o blant. Gadawodd George Coburn wraig a dau. Roedd Thomas Griffiths yn bedwar deg wyth, a chanddo wraig ac wyth o blant. Roedd Morgan Jones yn chwe deg pump, a chanddo saith. Dwy ar bymtheg oed oedd Henry Haines a William Meredith.[[nmrs]]",
    "Roedd Enoch Davies a Robert Davies, Samuel Evans, William Howells, John Hughes, James Jones, John Michael, Daniel Morgan a David Morgan, John Sullivan a Walter Williams.[[nmrs]] Dau ddeg tri o enwau yw hynny, o ddwy restr. Lladdwyd pymtheg arall nad yw eu henwau ar y naill na’r llall.",
    "Dywedai’r adroddiadau cyntaf fod pedwar deg un wedi marw.[[mail]] Tri deg wyth oedd y nifer a dderbyniwyd wedyn.[[nmrs,heneb]] Gadawsant ugain o weddwon, saith deg o blant heb dad, ac amryw eraill a fu’n dibynnu arnynt.[[nmrs]]",
    "## Y Pentre Inn",
    "Daeth y crwner, George Overton, i fyny ar y trên 12.32 y dydd Sadwrn hwnnw, gyda John Cory a James Ware. Edrychodd ar yr hyn oedd ar ôl o ben y pwll ac agor y cwest ar unwaith yn y Pentre Inn.[[mail]]",
    "Tyngwyd deunaw o ddynion ar y rheithgor, a John Jones yn flaenor. Dywedodd Overton ei fod yn falch o weld glowyr da, ymarferol yn eu plith. Un peth yn unig yr oedd arno eisiau ei wneud y diwrnod hwnnw. Byddai’r rheithgor yn mynd o gwmpas i weld y chwech a gafwyd, a byddai yntau’n llofnodi’r papurau, fel y gallai eu teuluoedd eu claddu. Gallai’r gweddill aros am bythefnos, nes bod pobl yn dawelach ac arolygydd y Llywodraeth, Mr Wales, wedi gallu mynd drwy’r pwll.[[mail]]",
    "Aeth Thomas Wales i lawr gydag arolygydd arall, Mr Brough. Archwiliasant ochr ogleddol y gweithfeydd, hyd ben ffordd o’r enw’r No. 3 heading, lle’r oedd gan ddyn o’r enw Elias Thomas ei le gwaith.[[nmrs]] Yno y daethai’r nwy allan, ym marn Wales. Roedd y llif awyr wedi mynd ag ef i lawr y Gravell’s heading ac ar hyd yr inclein nes cyrraedd y ffwrnais, ac yno yr aeth ar dân. Rhedodd y fflam yn ôl drwy’r pwll, gan danio rhagor o nwy wrth fynd.[[nmrs]]",
    "Cytunodd y rheithgor, bob un ohonynt. Rhyddhad sydyn o nwy a achosodd y danchwa, a’r nwy hwnnw wedi’i danio, yn ôl pob tebyg, wrth y ffwrnais. Nid oedd bai ar neb o swyddogion y lofa.[[nmrs]]",
    "Ond roedd y rheithgor am weld gwneud rhywbeth. Dylai fod bancwr nos yn y lofa, meddent, dyn ar ben y siafft drwy gydol y nos.[[nmrs]] Gofynasant hefyd am weithredu cyngor yr arolygydd. Barnai Wales fod awyr y pwll yn foddhaol, ond nid oedd yn hoffi ei siafftiau cul. Nid oedd yn cymeradwyo’r pyllau bach hyn, meddai. Ei gyngor oedd suddo siafft newydd i’r awyr ddrwg, deuddeg i bedair troedfedd ar ddeg ar ei thraws, ac yn lle’r ffwrneisi gael ffan ar y top a dynnai rhwng 80,000 a 100,000 o droedfeddi ciwbig o awyr y funud.[[nmrs]] Nid oes fflam mewn ffan.",
    "Mewn cwm newydd, meddai’r adroddiad, digonedd o wynt oedd yr unig beth a ddiogelai fywydau dynion.[[nmrs]]",
    "## Dyn wrth y siafft",
    "Roedd Mesur gerbron y Senedd eisoes. Roedd Henry Austin Bruce, yr Ysgrifennydd Cartref, wedi’i gyflwyno ar 13 Chwefror, un diwrnod ar ddeg cyn y danchwa ym Mhentre.[[bill]] Gwyddai ef am lo. Ganed ef yn Aberdâr, dros y mynydd o’r Rhondda, a bu’n ynad Merthyr ac Aberdâr ac yna’n Aelod dros Ferthyr.[[bruce]] Ond daeth y sesiwn i ben, ac nid oedd yn gyfraith. Ym mis Chwefror 1872 bu’n rhaid iddo ddechrau eto.[[second]]",
    "Lleddid mil o bobl bob blwyddyn yn y mwyngloddiau, meddai wrth Dŷ’r Cyffredin. Roedd y Mesur yn gryfach erbyn hyn. Rhaid i bob glofa gael rheolwr a’i enw ar gofrestr, a rhaid i’r rhai newydd basio arholiad. A rhaid bod rhywun wrth y siafft bob amser, oherwydd bu damweiniau pan nad oedd neb ar ben y pwll, a dynion i lawr wedi’u gadael mewn perygl pan allesid eu codi’n gynt.[[second]]",
    "Am ddyn felly y gofynasai’r rheithgor yn y Pentre Inn. Daeth rheol am hynny’n gyfraith y flwyddyn honno, yn Neddf Rheoleiddio Glofeydd 1872. Tra byddai unrhyw un o dan y ddaear, ddydd neu nos, roedd yn rhaid i ddyn cymwys fod yno i weithio’r peiriant weindio.[[act]] Roedd yn rhaid archwilio’r mannau gwaith â lamp ddiogelwch cyn pob sifft, os cafwyd nwy yn y pwll yn ystod y flwyddyn a aethai heibio. A gallai’r glowyr ddewis dau o’u plith eu hunain i fynd drwy bob rhan o’r pwll unwaith y mis ac ysgrifennu’r hyn a welent.[[act]]",
    "## Eglwys Gadeiriol y Rhondda",
    "Daliodd Pentre i dyfu. Cododd cynnyrch y lofa o 59,000 o dunelli yn 1874 i 159,000 yn 1884, dan Cory Brothers o Gaerdydd.[[heneb]] Agorodd Griffith Llewellyn a William Cubitt y Rhondda Engine Works yn y pentref yn 1874, ac am ddeugain mlynedd o Bentre y câi’r rhan fwyaf o byllau newydd y cwm eu gêr dur a’u cewyll.[[trail]] Yno y ffurfiwyd y Rhondda Welsh Glee Singers yn 1877.[[snippets]] Daeth Aelod Seneddol cyntaf y Rhondda, arweinydd y glowyr William Abraham, neu Mabon i bawb, i fyw yn Llewellyn Street.[[snippets]]",
    "Rhoddodd Llewellyn eglwys i’r pentref, eglwys Sant Pedr, a’i thŵr mawr yn codi uwchben y brif stryd. Bu farw cyn ei gorffen, a’i wraig Madelina a dalodd am y gweddill. Costiodd £20,000, a chysegrwyd hi ar 28 Gorffennaf 1890. Eglwys Gadeiriol y Rhondda y mae pobl yn ei galw.[[cadw,trail]]",
    "Caeodd y lofa yn 1929.[[heneb]] Bu siopau Pentre’n gwasanaethu holl ran uchaf y cwm, ac yn awr aeth y fasnach i Dreorci.[[trail]] Yn 1937 gwnaed ffilm am leoedd lle nad oedd gwaith, a dangosai lowyr Pentre’n codi adeilad iddynt eu hunain, lle gallent ddysgu gwaith saer a sut i drwsio esgidiau.[[snippets]]",
    "!! ptr-treorchy",
    "Mae’r pwll wedi mynd, a lle hamdden yw’r tir.[[heneb]] Gant a hanner o flynyddoedd ar ôl y danchwa argraffodd gwefan hanes y pentref ei hun adroddiad y Western Mail unwaith eto, o’r fricsen drwy’r to hyd agor y cwest. Roedd ei hawdur wedi chwilio’r cofnodion am y tri deg wyth, a chredai fod rhai o’u disgynyddion yn byw yn yr ardal o hyd. Gwyddai fod un yn Awstralia.[[mail]]",
    "Edwards, Morgans, Johns, Evans, Thomas a Rosser: dyna’r chwech a gamodd i’r caets am ddau o’r gloch y bore. Roedd y gêr yn ddarnau o’u cwmpas, ac nid oedd neb wedi ateb o’r siafft. Ond roedd dynion yn ei gwaelod, ac felly aethant.",
    "-> story-dinas-colliery-explosion-1879.html | Dinas, 1879, yn is i lawr yr un cwm",
    "-> story-tynewydd-inundation-1877.html | Tynewydd, 1877, pan ddaeth yr achubwyr â dynion allan yn fyw",
])

STORY = dict(id="pentre-colliery-explosion-1871", era="industrial", art="pit", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-dinas-colliery-explosion-1879.html", "Dinas, 1879", "Dinas, 1879"), ("story-tynewydd-inundation-1877.html", "Tynewydd, 1877", "Tynewydd, 1877"),
         ("story-morfa-colliery-explosion-1870.html", "Morfa, 1870", "Morfa, 1870"), ("town-treorchy.html", "Treorchy", "Treorci"), ("town-ferndale.html", "Ferndale", "Ferndale")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On 24 February 1871 an explosion at Pentre Colliery in the Rhondda killed 38 men and boys. Two of them were rescuers. The story of the night, the father who went down for his son, and what the jury asked for.",
  sumCy="Ar 24 Chwefror 1871 lladdodd tanchwa yng Nglofa Pentre yn y Rhondda 38 o ddynion a bechgyn. Achubwyr oedd dau ohonynt. Hanes y noson, y tad a aeth i lawr at ei fab, a’r hyn y gofynnodd y rheithgor amdano.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"pentre-colliery-explosion-1871": dict(cy_slug="tanchwa-glofa-pentre-1871", picture="c:View of the Rhondda from Penrhys, Rhondda Cynon Taf, Wales.jpg",
    related=["dinas-colliery-explosion-1879", "tynewydd-inundation-1877", "morfa-colliery-explosion-1870"], subjects=["industry"], dwb=[],
    refs=[
      (_O, "Western Mail", "Explosion at the Pentre Colliery in the Rhondda Valley", "February 1871, copied out on pentre-rhondda.org.uk", "The night, the rescuers and the opening of the inquest.", "Y noson, yr achubwyr ac agor y cwest.", _WM),
      (_O, "House of Commons", "Mines Regulation Bill", "Hansard, 13 February 1871, vol 204 cc193-7", "The Bill of 1871.", "Mesur 1871.", _H71),
      (_O, "House of Commons", "Mines Regulation Bill", "Hansard, 12 February 1872, vol 209 cc232-50", "Managers, inspection, and somebody always at the shaft.", "Rheolwyr, archwilio, a rhywun wrth y siafft bob amser.", _H72),
      (_O, "Parliament", "Coal Mines Regulation Act 1872", "35 & 36 Vict. c. 76", "The rules that became law.", "Y rheolau a ddaeth yn gyfraith.", _ACT),
      (_W, "Northern Mine Research Society", "Pentre Colliery Explosion, Rhondda Valley, 1871", "from the Inspector’s report and the Colliery Guardian", "The names, the inspectors and the verdict.", "Yr enwau, yr arolygwyr a’r rheithfarn.", _N71),
      (_W, "Northern Mine Research Society", "Ferndale Colliery Explosion, Rhondda Valley, 1869", "from the Colliery Guardian", "The explosions of 1867 and 1869.", "Tanchwaoedd 1867 ac 1869.", _N69),
      (_W, "Glamorgan-Gwent Archaeological Trust", "Historic Landscape Characterisation, the Rhondda: 009 Ystrad and Pentre", "Heneb", "The village and the colliery to 1929.", "Y pentref a’r lofa hyd 1929.", _HEN),
      (_W, "Rhondda Cynon Taf Libraries", "Heritage Trail: Pentre", "Rhondda Cynon Taf County Borough Council", "The farm, the lease and the Engine Works.", "Y fferm, y brydles a’r Engine Works.", _RCT),
      (_W, "Rhondda Cynon Taf Libraries", "Heritage Trail: Ton Pentre", "Rhondda Cynon Taf County Borough Council", "The old parish church.", "Hen eglwys y plwyf.", _TON),
      (_W, "Cadw", "St Peter’s Parish Church, Pentre", "Listed building 13126", "The church of 1888–90.", "Eglwys 1888–90.", _CADW),
      (_W, "James Frederick Rees", "Bruce, Henry Austin (1815–1895), 1st baron Aberdare", "Dictionary of Welsh Biography", "The Home Secretary from Aberdare.", "Yr Ysgrifennydd Cartref o Aberdâr.", _DWB),
      (_W, "pentre-rhondda.org.uk", "History: Snippets", "Pentre village history site", "The streets, the singers and the film.", "Y strydoedd, y cantorion a’r ffilm.", _SNIP),
    ])}
