"""The Nos Galan races of Mountain Ash: a long read (story-nos-galan-races.html, /en/long-reads/nos-galan-races, /cy/erthyglau/rasys-nos-galan).
For New Year's Eve, 31 December 2026.

It tells the race; Guto's parish, church and Glanffrwd's book are on story-llanwonno.html (src/lr_llanwonno.py), whose sources are cited here
by their own keys (lwn-…). Read for this page (no Wikipedia): Peter Radford, "Searching for Guto Nythbran" (Athlos, 2017: he ran in the first
race); Rhondda Cynon Taf Council's Nos Galan pages (history, Lillian Board Cup, Bernard Baldwin Cup, news 2015-2025); RCT Libraries heritage
trail; the 2017 tribute to Bernard Baldwin on "Britain is no country for old men"; Fast Running, 1 January 2019; the Dictionary of Welsh Biography.
Choices: the list of mystery runners follows RCT Libraries (Ann Packer 1965, Stan Eldon 1964). Prince is "a runner named Prince" (sources differ).
"""
from lrkit import SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-galan-")
_RCT = "https://www.rctcbc.gov.uk/EN/Events/NosGalan/"
_RAD = "https://athletics-archive.com/media/4jspnkfr/searching-for-guto-nythbran.pdf"
_TRAIL = "https://webapps.rctcbc.gov.uk/heritagetrail/english/cynon/mountain_ash.html"
_OLD = "https://britainisnocountryforoldmen.blogspot.com/2017/01/britain-is-country-and-wales-nation.html"
_FAST = "https://fastrunning.com/?p=22003"
_JCD = "https://www.gutenberg.org/ebooks/53915"
_NOR = "https://www.wales247.co.uk/?p=145435"
_67 = "https://www.wales247.co.uk/nos-galan-road-races-return-for-67th-year-with-staged-entry-release"
_BY = ("Rhondda Cynon Taf Council", "Cyngor Rhondda Cynon Taf")

BY4 = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/")

FIGS = {
    "ng-bedwas": fig("St Barrwg Church, Bedwas, Rhondda Cynon Taf. Guto Nyth Bran died here in 1737.jpg", "Rosser1954", BY4,
        "St Barrwg’s church at Bedwas, the end of the twelve miles that Guto Nyth Brân ran from Newport in 1737",
        "Eglwys Sant Barrwg ym Medwas, pen draw’r deuddeng milltir a redodd Guto Nyth Brân o Gasnewydd yn 1737", 960, 654),
    "ng-church": fig("Llanwonno Church - geograph.org.uk - 6743894.jpg", "Alan Hughes", SA2,
        "St Gwynno’s, Llanwonno, where the New Year’s Eve torch is lit beside the grave of Guto Nyth Brân",
        "Eglwys Sant Gwynno, Llanwynno, lle cynheuir ffagl Nos Galan wrth fedd Guto Nyth Brân", 750, 1000),
}

CITES = dict([
    _src("board", "RCT Council, Lillian Board Memorial Cup", "Cyngor RhCT, Cwpan Coffa Lillian Board", "Lillian Board Memorial Cup", *_BY,
         "Mystery runner of 1969 at twenty-one; the cup goes to the first Rhondda Cynon Taf woman home in the elite race.",
         "Rhedwraig ddirgel 1969 yn un ar hugain oed; rhoddir y cwpan i’r fenyw gyntaf o Rondda Cynon Taf yn y ras elît.", _RCT + "EventInfo/LillianBoardMemorialCup.aspx"),
    _src("bald", "RCT Council, Bernard Baldwin Memorial Cup", "Cyngor RhCT, Cwpan Coffa Bernard Baldwin", "Bernard Baldwin Memorial Cup", *_BY,
         "The founder died at Ysbyty Cwm Cynon on 3 January 2017, aged ninety-one; his daughter is patron.",
         "Bu farw’r sylfaenydd yn Ysbyty Cwm Cynon ar 3 Ionawr 2017 yn un ar ddeg a phedwar ugain; ei ferch yw’r noddwr.", _RCT + "EventInfo/BernardBaldwinMemorialCup.aspx"),
    _src("news", "RCT Council, Nos Galan news", "Cyngor RhCT, newyddion Nos Galan", "Nos Galan Road Races: News", *_BY,
         "The mystery runners of 2022 to 2025, the virtual races of the pandemic and the records of 2015.",
         "Rhedwyr dirgel 2022 i 2025, rasys rhithwir y pandemig a recordiau 2015.", _RCT + "News"),
    _src("old", "Tribute to Bernard Baldwin, January 2017", "Teyrnged i Bernard Baldwin, Ionawr 2017", "Goodbye to an old athlete called Bernard Baldwin",
         "Britain is no country for old men, 5 January 2017", "Britain is no country for old men, 5 Ionawr 2017",
         "His boyhood in Barry, his own running, the talk with Ken Norris, the first Midnight Race with its 101 runners, and his other races in the valleys.",
         "Ei fachgendod yn y Barri, ei redeg ei hun, y sgwrs â Ken Norris, y Ras Hanner Nos gyntaf a’i 101 o redwyr, a’i rasys eraill yn y cymoedd.", _OLD),
    _src("fast", "Fast Running, Nos Galan 2018", "Fast Running, Nos Galan 2018", "New Year’s Eve wins for Kris Jones and Jenny Nesbitt at Nos Galan", "Fast Running, 2019", "Fast Running, 2019",
         "The sixtieth anniversary races, their winners and their three mystery runners.", "Rasys y trigain mlwyddiant, eu henillwyr a’u tri rhedwr dirgel.", _FAST),
    _src("jcd", "J. Ceredig Davies, Folk-Lore of West and Mid-Wales (1911)", "J. Ceredig Davies, Folk-Lore of West and Mid-Wales (1911)", "Folk-Lore of West and Mid-Wales: New Year’s Day, and the mountain ash",
         "Jonathan Ceredig Davies, Aberystwyth, 1911, Project Gutenberg", "Jonathan Ceredig Davies, Aberystwyth, 1911, Project Gutenberg",
         "Old Year’s Night danced, drunk or walked out; the calennig; and the children sent for mountain ash on the last day of December.",
         "Dawnsio, yfed neu gerdded yr hen flwyddyn allan; y calennig; a’r plant yn mynd i nôl criafol ar ddiwrnod olaf Rhagfyr.", _JCD),
    _src("nor", "Wales 247, Nos Galan 2022", "Wales 247, Nos Galan 2022", "George North is the Nos Galan 2022 mystery runner", "Wales 247, 31 December 2022", "Wales 247, 31 Rhagfyr 2022",
         "The torch lit for the first time since 2019.", "Cynnau’r ffagl am y tro cyntaf ers 2019.", _NOR),
    _src("s67", "Wales 247, the 67th year", "Wales 247, y 67ain flwyddyn", "Nos Galan Road Races return for 67th year", "Wales 247, 2025", "Wales 247, 2025",
         "The order of the evening, the sheep and the kettle, and more than 2,000 runners.", "Trefn y noson, y defaid a’r tegell, a mwy na 2,000 o redwyr.", _67),
])

TITLE = "Nos Galan: The Mountain Ash Race That Ran into the New Year"
TITLE_CY = "Rasys Nos Galan: Aberpennar, Guto a’r Ras Hanner Nos"

P_EN = _own([
    "Late on the last night of 1958 a hundred and one runners stood in a street in Mountain Ash, in vests and shorts, waiting for the start. It came at 11.46 p.m. They had four miles to go, and they would finish next year.[[old]]",
    "Up on the mountain earlier that evening a dozen people had gathered in the dark round a grave. One of them was Peter Radford, a sprinter, who had come to run that night. Somebody read out the words on the headstone. Then the party sang Calon Lân, all but those who had no Cymraeg (Welsh), and they stood and wished that they had.[[cite:lwn-radford-search]]",
    "The man in the grave had been dead for 221 years. His name was Griffith Morgan, and he was the best runner in Wales. The race was for him.",
    "|| When | Every 31 December since 1958, with a break from 1974 to 1983",
    "|| Where | Mountain Ash (Aberpennar), in the Cynon valley",
    "|| Founder | Bernard Baldwin, a schoolteacher from Barry",
    "|| In honour of | Guto Nyth Brân, Griffith Morgan (1700–1737)",
    "|| Nos Galan | The Cymraeg for New Year’s Eve",
    "## The Boy in the Playground",
    "Bernard Baldwin was one of seven children from Barry. He could run. He had won the Welsh junior mile while he was still at school, and in 1947 he had worn the vest of Wales in the international cross-country championship near Paris.[[old]] In 1950 he came up to Pontypridd to teach games and music at Mill Street school, and the head introduced him to the boys as a former international athlete.[[cite:lwn-radford-search]] He made his home in Mountain Ash.[[old]]",
    "At playtime a boy named Rod Isaac came up to him. ‘Sir,’ he said, ‘there’s a famous runner, lying buried in Llanwynno Churchyard.’[[cite:lwn-radford-search]]",
    "A good teacher does not let a thing like that go. Baldwin got about ten of them together and they went up on their bikes to look. They could not find the grave. They tried the pub beside the church, and nobody there could help. He tried one library after another. In the end it was Mr Davies, the librarian at Pontypridd, who gave him a name to go on: Griffith Morgan.[[cite:lwn-radford-search]]",
    "Then he had some luck. He put on some road races for children, and an old couple called Morgan asked him in afterwards for a cup of tea. Johnnie Morgan was well over eighty and spoke Cymraeg, and he knew all about Guto. So did another old man, William T. Bowen of Mountain Ash. He had put the T in himself, to tell him from the other William Bowen. Baldwin listened to them, and wrote it down.[[cite:lwn-radford-search]]",
    "What they gave him had been told in Cymraeg for two hundred years. A cleric and poet called Glanffrwd had it from old people whose fathers had run with Guto, and he set it down in a book in 1888. Baldwin did not know of the book. He had the story from the old men.[[cite:lwn-radford-search]]",
    "-> story-llanwonno.html | Llanwonno: Guto’s parish, his grave and Glanffrwd’s book",
    "## Guto",
    "He was born in 1700 and grew up on a farm called Nyth Brân, the crow’s nest, above Porth. That is where he got his name: Guto is short for Gruffudd.[[cite:lwn-dwb-guto]] He minded his father’s sheep, and he could fetch them down off the mountain faster than any sheepdog.[[s67]] He caught a hare on foot, and a bird on the wing. One morning his mother put the kettle on and sent him to Pontypridd on an errand. It was seven miles there and back, and he was home before it boiled.[[cite:lwn-radford-search,lwn-rct-mtnash]]",
    "To keep his legs warm and supple before a race, he slept in the midden. A heap of rotting straw is a good deal warmer than a Glamorgan bedroom in the 1730s.[[cite:lwn-radford-search]]",
    "Running was a business in those days. There were wagers, and Guto had a manager, Siân o’r Siop, Siân of the Shop. Nobody could beat him. In 1737 a match was made with a runner named Prince, twelve miles from Newport to the church at Bedwas, and Siân put an apronful of gold on Guto.[[cite:lwn-radford-search,lwn-radford-1730s]]",
    "Prince was well ahead at first. Guto took his time, and passed him on the last hill. He had run the twelve miles in fifty-three minutes.[[cite:lwn-radford-1730s,lwn-dwb-guto]] Everybody was shouting. Siân came running up and gave him a great slap on the back, and he fell down dead at her feet. He was thirty-seven.[[cite:lwn-radford-search]]",
    "!! ng-bedwas",
    "They carried him home over the hills to Llanwonno. In 1866 his countrymen put up a new stone beside the old one, and carved on it, in Cymraeg, that he was a great runner, who he had beaten, how far it was, and the time.[[cite:lwn-radford-search]] It must be one of the few graves anywhere with a race result on it.",
    "!! ng-church",
    "## The Last Night of the Year",
    "Nos Galan was always a night for being out of doors. In the days of the old customs, wrote Jonathan Ceredig Davies in 1911, some people in south Pembrokeshire danced the old year out, some drank it out, and many walked it out.[[jcd]] In Glamorgan the Mari Lwyd, the grey mare with her ribbons and her white sheet, went from door to door in the dark, with a noisy party of singers behind her. By the morning the children were up and off round the houses with their verses, asking for calennig, the New Year’s gift.[[jcd]]",
    "-> story-mari-lwyd.html | The Mari Lwyd, the grey mare at the door",
    "-> story-calennig.html | Calennig, the New Year’s gift",
    "The mountain ash came into it too. That is the rowan tree, criafolen, and its wood was the best thing there was against witches. One woman told Ceredig Davies what her mother used to say to the children on the last day of December: go out and fetch plenty of mountain ash. They stuck the branches in the wall by the door and the windows, and the house was safe for New Year’s Day.[[jcd]]",
    "So a runner with a flame, coming down in the dark on Nos Galan to a town called Mountain Ash, was not as strange as he may have looked. He was only a good deal faster than the Mari Lwyd.",
    "## The Midnight Idea",
    "By 1958 Bernard Baldwin had known the story for seven or eight years, and it bothered him that so few people did. He had run small races for the children. He wanted something bigger.",
    "The idea came out of a dinner. Merthyr athletics club had invited Ken Norris to speak, an English champion who had won the great midnight race at São Paulo in Brazil, which starts in one year and finishes in the next. The two of them got talking.[[old]] São Paulo is a very large city, and warm at the end of December. Mountain Ash was a mining town in the Cynon valley, with rain coming down off the mountain. Baldwin could not see that it made any difference.",
    "That summer the Empire and Commonwealth Games were held in Cardiff, and Baldwin was press officer.[[old]] He was a hard man to refuse. When New Year’s Eve came, the list of sprinters read like a who’s who of British athletics.[[old]]",
    "First there was a sprint, a hundred yards down Oxford Street, the main shopping street. Peter Radford won it, and two years later he took a bronze medal at the Olympic Games in Rome. Dave Segal was second. In third place was Ron Jones, who had been born only a mile or so from Mountain Ash.[[old]]",
    "And then the torch. Somebody had been given it at Guto’s grave, on the mountain, and had run down with it through the forest in the dark. Nobody was told who it was until he came in under the street lamps. It was Tom Richards, a runner from south Wales, who had won the silver medal in the marathon at the London Olympics ten years before.[[cite:lwn-radford-search,lwn-rct-mtnash]] He was the first mystery runner. For one night, says Radford, he was Guto.[[cite:lwn-radford-search]]",
    "At 11.46 the four-mile race went off. Midnight came while they were still going round, and Stan Eldon, the best distance man in Britain, came home first in 1959. Frank Salvat was second. John Merriman, who had won a silver medal over six miles at the Cardiff Games that summer, was fifth. Ken Norris, whose idea it had partly been, was tenth. The two sprinters had been talked into the long race as well. Segal was eighty-second. Of Radford, Baldwin said the next day that he was still out on the course somewhere.[[old]]",
    "## A Thousand Runners and Grandstand",
    "It caught on at once. The athletes liked the welcome, and the newspapers liked the notion of Olympic runners pounding through a mining town at midnight. By the 1960s there were more than a thousand of them, and the BBC’s Grandstand brought its cameras.[[cite:lwn-rct-mtnash]] The town turned out and stayed out. In 1960 the streets were packed until the small hours of New Year’s Day.[[cite:lwn-rct-mtnash]]",
    "Who would it be this time? That was half the fun. Ken Norris himself carried the torch in 1959, Derek Ibbotson in 1960, and John Merriman, the Welsh runner, in 1961. Ann Packer was the first woman, in 1965, the year after she won gold in Tokyo. Mary Rand followed her in 1966, Ron Jones in 1967 and Lynn Davies in 1968.[[cite:lwn-rct-mtnash]] Mary Rand was a long jumper. The torch was heavy and it was four miles down from the church, and Baldwin had talked her into it.[[old]]",
    "In 1969 it was Lillian Board. She was twenty-one, and that year she had won gold at the European Championships in Athens. She died of cancer on 26 December 1970, not quite a year after her run, and her funeral was on New Year’s Day.[[board]] Mountain Ash has kept her name. The Lillian Board Memorial Cup goes every year to the first woman from Rhondda Cynon Taf to finish in the elite race.[[board]]",
    "Baldwin, meanwhile, had got the taste for it. He put on a mile at Penrhiwceiber, a dash along Taff Street in Pontypridd and a relay from Cardiff up to Mountain Ash.[[old]] He was made an MBE in 1971.[[old]]",
    "## Ten Quiet New Years",
    "Berwyn Price, the hurdler, had the torch in 1973.[[cite:lwn-rct-mtnash]] The police were worried by then about the delay to traffic, and after that the races were stopped.[[cite:lwn-rct-nosgalan]] For ten years New Year’s Eve in Mountain Ash was only New Year’s Eve.",
    "It came back in 1984, in a small way. There were fourteen runners, and they ran one mile. But there were three mystery runners that night instead of one, for the past, the present and the future: David Bedford, who had won the race in 1969; Steve Jones; and young Lisa Hopkins.[[cite:lwn-rct-nosgalan,lwn-rct-mtnash]][[old]]",
    "After that it grew year by year. Kirsty Wade carried the torch in 1986, Steve Robinson in 1994, Neil Jenkins in 1995 and Iwan Thomas in 1997.[[cite:lwn-rct-mtnash]] The time was moved, so that families with small children could come, and now it is all over by about half past nine.[[cite:lwn-rct-nosgalan]] The finish is in Oxford Street, beside the statue of Guto.[[cite:lwn-rct-nosgalan]]",
    "-> person-steve-jones-runner.html | Steve Jones, the airman who ran the marathon",
    "Baldwin saw it all. In the early 1990s, when he was well past sixty, he had thought the headstone looked shabby, so he and a friend called Phil Jones went up the mountain five or six afternoons running and put it right themselves. In 1996 he set down all that he knew about Guto in long letters to Radford. ‘Only I know it all (I think),’ he wrote.[[cite:lwn-radford-search]] In 2014 he was given the freedom of Rhondda Cynon Taf.[[old]] He died on 3 January 2017, aged ninety-one, three days after the race.[[bald]]",
    "Peter Radford came back to Mountain Ash for the funeral.[[cite:lwn-radford-search]] It was fifty-eight years since he had stood on the mountain and listened to the singing. He went home, got out Baldwin’s letters, and set about finding where Guto’s story came from. He found Glanffrwd’s book, the source that Baldwin had never come upon in all those libraries.[[cite:lwn-radford-search]]",
    "## The Night Now",
    "It begins where it always did. There is a service in St Gwynno’s church on New Year’s Eve, and a wreath is laid on Guto’s grave. The torch is lit, and brought down to the town.[[cite:lwn-rct-nosgalan]] The children run first. Then the mystery runner comes in with the flame, the beacon is lit, and there are fireworks. The elite men and women are off next, and after them comes the great crowd of the fun run, some of them in fancy dress.[[s67]]",
    "The course has changed many times. For years now it has been laps of the town centre, a little over three miles in all.[[cite:lwn-rct-nosgalan]] At the sixtieth anniversary, in 2018, Kris Jones of Swansea Harriers led from start to finish and won in 14 minutes 19 seconds. There were three mystery runners again: David Bedford, the rugby captain Sam Warburton and the Paralympic sprinter Rhys Jones.[[fast]]",
    "The pandemic kept the streets empty for two winters, and people ran their Nos Galan alone and sent in the result.[[news]] The torch was not lit between 2019, when Nigel Owens carried it, and 2022, when George North brought it back.[[nor]] Gareth Thomas and Laura McAllister had it in 2023, Lauren Price in 2024 and Jess Fishlock, who has more caps and more goals than anyone in Wales, in 2025.[[news]]",
    "The places go almost as soon as they are offered. More than 2,000 people run, and they come from every part of Britain.[[s67]] In 2017 there were 10,000 watching them.[[cite:lwn-rct-nosgalan]] It is a very good crowd for a town that size. Most of Wales sees the New Year in by staying up. In Mountain Ash they line Oxford Street, waiting to see who comes round the corner with the torch.",
    "And every one of those runners, when the time is read out, has something to measure it by. Twelve miles in fifty-three minutes, up and down hill, on the roads of 1737. It is cut in stone at the top of the mountain, and nobody in Mountain Ash has ever thought of asking for a recount.",
])

P_CY = _own([
    "Yn hwyr ar noson olaf 1958 safai cant ac un o redwyr mewn stryd yn Aberpennar, mewn festiau a throwsusau byr, yn disgwyl am y cychwyn. Daeth am 11.46 yr hwyr. Roedd ganddynt bedair milltir i fynd, a’r flwyddyn nesaf y byddent yn gorffen.[[old]]",
    "I fyny ar y mynydd, yn gynharach y noson honno, roedd dwsin o bobl wedi ymgasglu yn y tywyllwch o gwmpas bedd. Un ohonynt oedd Peter Radford, gwibiwr, a ddaethai i redeg y noson honno. Darllenodd rhywun y geiriau ar y garreg fedd. Yna canodd y cwmni Calon Lân, pawb ond y rhai heb Gymraeg, a safodd y rheini gan ddymuno ei bod ganddynt.[[cite:lwn-radford-search]]",
    "Roedd y gŵr yn y bedd wedi marw ers 221 o flynyddoedd. Griffith Morgan oedd ei enw, ac ef oedd rhedwr gorau Cymru. Iddo ef yr oedd y ras.",
    "|| Pryd | Bob 31 Rhagfyr ers 1958, gyda bwlch o 1974 hyd 1983",
    "|| Ble | Aberpennar, yng Nghwm Cynon",
    "|| Y sylfaenydd | Bernard Baldwin, athro ysgol o’r Barri",
    "|| Er anrhydedd i | Guto Nyth Brân, Griffith Morgan (1700–1737)",
    "|| Yn Saesneg | Nos Galan yw’r enw yn y ddwy iaith",
    "## Y Bachgen ar yr Iard",
    "Un o saith o blant o’r Barri oedd Bernard Baldwin. Medrai redeg. Enillodd filltir iau Cymru tra oedd yn dal yn yr ysgol, ac yn 1947 gwisgodd fest Cymru ym mhencampwriaeth draws gwlad y gwledydd ger Paris.[[old]] Yn 1950 daeth i fyny i Bontypridd i ddysgu chwaraeon a cherddoriaeth yn ysgol Mill Street, a chyflwynodd y prifathro ef i’r bechgyn fel cyn-athletwr rhyngwladol.[[cite:lwn-radford-search]] Yn Aberpennar yr ymgartrefodd.[[old]]",
    "Amser chwarae daeth bachgen o’r enw Rod Isaac ato. Roedd rhedwr enwog, meddai wrth ei athro, wedi’i gladdu ym mynwent Llanwynno.[[cite:lwn-radford-search]]",
    "Nid yw athro da yn gadael i beth felly fynd heibio. Casglodd Baldwin ryw ddeg ohonynt ynghyd, ac i fyny â hwy ar eu beiciau i chwilio. Ni fedrent gael hyd i’r bedd. Holwyd yn y dafarn wrth ymyl yr eglwys, ac ni fedrai neb yno helpu. Aeth o’r naill lyfrgell i’r llall. Yn y diwedd Mr Davies, llyfrgellydd Pontypridd, a roddodd enw iddo i fynd ar ei drywydd: Griffith Morgan.[[cite:lwn-radford-search]]",
    "Yna cafodd dipyn o lwc. Trefnodd rasys ffordd i blant, a gwahoddodd hen bâr o’r enw Morgan ef i’r tŷ wedyn am gwpanaid o de. Roedd Johnnie Morgan ymhell dros ei bedwar ugain ac yn Gymro Cymraeg, a gwyddai’r cyfan am Guto. Felly hefyd hen ŵr arall, William T. Bowen o Aberpennar. Ef ei hun a roesai’r T i mewn, i’w wahaniaethu oddi wrth y William Bowen arall. Gwrandawodd Baldwin arnynt, a’i ysgrifennu i lawr.[[cite:lwn-radford-search]]",
    "Yn Gymraeg yr adroddwyd yr hyn a gafodd ganddynt, a hynny am ddau gan mlynedd. Clywodd offeiriad a bardd o’r enw Glanffrwd yr hanes gan hen bobl yr oedd eu tadau wedi rhedeg gyda Guto, a’i gofnodi mewn llyfr yn 1888. Ni wyddai Baldwin am y llyfr. Gan yr hen ddynion y cafodd ef y stori.[[cite:lwn-radford-search]]",
    "-> story-llanwonno.html | Llanwynno: plwyf Guto, ei fedd a llyfr Glanffrwd",
    "## Guto",
    "Ganed ef yn 1700 a’i fagu ar fferm Nyth Brân, uwchlaw’r Porth. Dyna sut y cafodd ei enw: ffurf fer ar Gruffudd yw Guto.[[cite:lwn-dwb-guto]] Bugeiliai ddefaid ei dad, a medrai ddod â hwy i lawr o’r mynydd yn gynt nag unrhyw gi defaid.[[s67]] Daliodd ysgyfarnog ar droed, ac aderyn ar ei adain. Un bore rhoddodd ei fam y tegell ar y tân a’i anfon i Bontypridd ar neges. Saith milltir oedd hi yno ac yn ôl, ac roedd gartref cyn iddo ferwi.[[cite:lwn-radford-search,lwn-rct-mtnash]]",
    "I gadw ei goesau’n gynnes ac ystwyth cyn ras, cysgai yn y domen. Mae tomen o wellt yn pydru yn llawer cynhesach nag ystafell wely ym Morgannwg y 1730au.[[cite:lwn-radford-search]]",
    "Busnes oedd rhedeg yn y dyddiau hynny. Byddai betio, ac roedd gan Guto reolwraig, Siân o’r Siop. Ni fedrai neb ei guro. Yn 1737 trefnwyd gornest â rhedwr o’r enw Prince, deuddeng milltir o Gasnewydd i eglwys Bedwas, a rhoddodd Siân lond ffedog o aur ar Guto.[[cite:lwn-radford-search,lwn-radford-1730s]]",
    "Roedd Prince ymhell ar y blaen i ddechrau. Cymerodd Guto ei amser, a’i basio ar y rhiw olaf. Rhedodd y deuddeng milltir mewn tri munud ar ddeg a deugain.[[cite:lwn-radford-1730s,lwn-dwb-guto]] Roedd pawb yn gweiddi. Rhedodd Siân ato a rhoi clap mawr iddo ar ei gefn, a syrthiodd yn farw wrth ei thraed. Roedd yn ddwy ar bymtheg ar hugain oed.[[cite:lwn-radford-search]]",
    "!! ng-bedwas",
    "Cludwyd ef adref dros y bryniau i Lanwynno. Yn 1866 cododd ei gydwladwyr garreg newydd wrth ochr yr hen un, a thorri arni ei fod yn rhedwr mawr, pwy a gurodd, pa mor bell oedd hi, a’r amser.[[cite:lwn-radford-search]] Ychydig o feddau yn y byd, mae’n rhaid, sydd â chanlyniad ras arnynt.",
    "!! ng-church",
    "## Noson Olaf y Flwyddyn",
    "Noson i fod allan fu Nos Galan erioed. Yn nyddiau’r hen arferion, meddai Jonathan Ceredig Davies yn 1911, dawnsio’r hen flwyddyn allan a wnâi rhai pobl yn ne Sir Benfro, ei hyfed hi allan a wnâi eraill, a’i cherdded hi allan a wnâi llawer.[[jcd]] Ym Morgannwg âi’r Fari Lwyd, y gaseg â’i rhubanau a’i chynfas wen, o ddrws i ddrws yn y tywyllwch, a chriw swnllyd o gantorion ar ei hôl. Erbyn y bore byddai’r plant ar eu traed ac i ffwrdd o gwmpas y tai â’u penillion, yn gofyn am galennig.[[jcd]]",
    "-> story-mari-lwyd.html | Y Fari Lwyd, y gaseg wrth y drws",
    "-> story-calennig.html | Calennig, rhodd y flwyddyn newydd",
    "Roedd a wnelo’r griafolen â hi hefyd, y goeden a roddodd i Aberpennar ei henw Saesneg, Mountain Ash. Nid oedd dim gwell na’i phren yn erbyn gwrachod. Dywedodd un wraig wrth Ceredig Davies beth a ddywedai ei mam wrth y plant ar ddiwrnod olaf Rhagfyr: ewch allan i nôl digon o griafol. Gwthid y canghennau i’r wal wrth y drws a’r ffenestri, a byddai’r tŷ’n ddiogel ar Ddydd Calan.[[jcd]]",
    "Felly nid oedd rhedwr â fflam, yn dod i lawr yn y tywyllwch ar Nos Galan i dref o’r enw Mountain Ash, mor ddieithr ag yr edrychai efallai. Dim ond ei fod gryn dipyn yn gyflymach na’r Fari Lwyd.",
    "## Y Syniad am Hanner Nos",
    "Erbyn 1958 roedd Bernard Baldwin yn gyfarwydd â’r stori ers saith neu wyth mlynedd, a phoenai fod cyn lleied o bobl yn ei gwybod. Roedd wedi cynnal rasys bach i’r plant. Roedd arno eisiau rhywbeth mwy.",
    "O ginio y daeth y syniad. Roedd clwb athletau Merthyr wedi gwahodd Ken Norris i siarad, pencampwr o Loegr a oedd wedi ennill ras fawr hanner nos São Paulo ym Mrasil, sy’n cychwyn yn y naill flwyddyn ac yn gorffen yn y llall. Aeth y ddau i sgwrsio.[[old]] Dinas fawr iawn yw São Paulo, a chynnes ddiwedd Rhagfyr. Tref lofaol yng Nghwm Cynon oedd Aberpennar, a’r glaw’n dod i lawr oddi ar y mynydd. Ni welai Baldwin fod hynny’n gwneud unrhyw wahaniaeth.",
    "Yr haf hwnnw cynhaliwyd Gemau’r Ymerodraeth a’r Gymanwlad yng Nghaerdydd, a Baldwin oedd swyddog y wasg.[[old]] Dyn anodd ei wrthod oedd ef. Pan ddaeth Nos Galan, roedd rhestr y gwibwyr yn cynnwys rhai o enwau mawr athletau Prydain.[[old]]",
    "Yn gyntaf cafwyd gwib, can llath ar hyd Oxford Street, y brif stryd siopa. Peter Radford a’i henillodd, a dwy flynedd wedyn cipiodd fedal efydd yng Ngemau Olympaidd Rhufain. Dave Segal oedd yr ail. Yn y trydydd safle roedd Ron Jones, a aned ryw filltir yn unig o Aberpennar.[[old]]",
    "Ac yna’r ffagl. Roedd wedi’i rhoi i rywun wrth fedd Guto, ar y mynydd, a hwnnw wedi rhedeg i lawr â hi drwy’r goedwig yn y tywyllwch. Ni ddywedwyd wrth neb pwy ydoedd nes iddo ddod i olau lampau’r stryd. Tom Richards ydoedd, rhedwr o’r de a oedd wedi ennill y fedal arian yn y marathon yng Ngemau Olympaidd Llundain ddeng mlynedd ynghynt.[[cite:lwn-radford-search,lwn-rct-mtnash]] Ef oedd y rhedwr dirgel cyntaf. Am un noson, meddai Radford, ef oedd Guto.[[cite:lwn-radford-search]]",
    "Am 11.46 cychwynnodd y ras bedair milltir. Daeth hanner nos a hwythau’n dal i fynd o gwmpas, a Stan Eldon, rhedwr pellter gorau Prydain, a ddaeth adref gyntaf yn 1959. Frank Salvat oedd yr ail. Pumed oedd John Merriman, a oedd wedi ennill medal arian dros chwe milltir yng Ngemau Caerdydd yr haf hwnnw. Degfed oedd Ken Norris, y bu’r syniad yn rhannol yn eiddo iddo. Perswadiwyd y ddau wibiwr i redeg y ras hir hefyd. Segal oedd yr ail a phedwar ugain. Am Radford, dywedodd Baldwin drannoeth ei fod yn dal allan ar y cwrs yn rhywle.[[old]]",
    "## Mil o Redwyr a Grandstand",
    "Cydiodd ar unwaith. Roedd yr athletwyr yn hoffi’r croeso, a’r papurau newydd yn hoffi’r syniad o redwyr Olympaidd yn carlamu drwy dref lofaol am hanner nos. Erbyn y 1960au roedd mwy na mil ohonynt, a daeth Grandstand y BBC â’i gamerâu.[[cite:lwn-rct-mtnash]] Daeth y dref allan ac aros allan. Yn 1960 roedd y strydoedd dan eu sang hyd oriau mân Dydd Calan.[[cite:lwn-rct-mtnash]]",
    "Pwy fyddai hi’r tro hwn? Dyna hanner yr hwyl. Ken Norris ei hun a gludodd y ffagl yn 1959, Derek Ibbotson yn 1960, a John Merriman, y rhedwr o Gymru, yn 1961. Ann Packer oedd y fenyw gyntaf, yn 1965, y flwyddyn ar ôl iddi ennill aur yn Tokyo. Dilynwyd hi gan Mary Rand yn 1966, Ron Jones yn 1967 a Lynn Davies yn 1968.[[cite:lwn-rct-mtnash]] Neidio hir oedd camp Mary Rand. Roedd y ffagl yn drwm ac roedd pedair milltir i lawr o’r eglwys, a Baldwin a’i perswadiodd.[[old]]",
    "Lillian Board oedd hi yn 1969. Un ar hugain oed ydoedd, a’r flwyddyn honno enillodd aur ym Mhencampwriaethau Ewrop yn Athen. Bu farw o ganser ar 26 Rhagfyr 1970, heb fod yn flwyddyn gron ar ôl ei rhediad, ac ar Ddydd Calan y bu ei hangladd.[[board]] Mae Aberpennar wedi cadw ei henw. Rhoddir Cwpan Coffa Lillian Board bob blwyddyn i’r fenyw gyntaf o Rondda Cynon Taf i orffen y ras elît.[[board]]",
    "Yn y cyfamser roedd Baldwin wedi cael blas arni. Trefnodd filltir ym Mhenrhiw-ceibr, gwib ar hyd Taff Street ym Mhontypridd a ras gyfnewid o Gaerdydd i fyny i Aberpennar.[[old]] Cafodd yr MBE yn 1971.[[old]]",
    "## Deng Nos Galan Dawel",
    "Berwyn Price, y rhedwr clwydi, a gafodd y ffagl yn 1973.[[cite:lwn-rct-mtnash]] Erbyn hynny roedd yr heddlu’n poeni am yr oedi i draffig, ac wedi hynny rhoddwyd y gorau i’r rasys.[[cite:lwn-rct-nosgalan]] Am ddeng mlynedd nid oedd Nos Galan yn Aberpennar ond Nos Galan.",
    "Daeth yn ôl yn 1984, ar raddfa fach. Pedwar rhedwr ar ddeg oedd yno, a rhedasant un filltir. Ond roedd tri rhedwr dirgel y noson honno yn lle un, dros y gorffennol, y presennol a’r dyfodol: David Bedford, a oedd wedi ennill y ras yn 1969; Steve Jones; a Lisa Hopkins ifanc.[[cite:lwn-rct-nosgalan,lwn-rct-mtnash]][[old]]",
    "Wedi hynny tyfodd o flwyddyn i flwyddyn. Kirsty Wade a gludodd y ffagl yn 1986, Steve Robinson yn 1994, Neil Jenkins yn 1995 ac Iwan Thomas yn 1997.[[cite:lwn-rct-mtnash]] Symudwyd yr amser, er mwyn i deuluoedd â phlant bach gael dod, ac erbyn hyn mae’r cyfan drosodd tua hanner awr wedi naw.[[cite:lwn-rct-nosgalan]] Mae’r llinell derfyn yn Oxford Street, wrth ymyl y cerflun o Guto.[[cite:lwn-rct-nosgalan]]",
    "-> person-steve-jones-runner.html | Steve Jones, yr awyrennwr a redodd y marathon",
    "Gwelodd Baldwin y cyfan. Yn y 1990au cynnar, ac yntau ymhell dros ei drigain, tybiai fod golwg ddi-raen ar y garreg fedd, felly aeth ef a chyfaill o’r enw Phil Jones i fyny’r mynydd bump neu chwe phrynhawn yn olynol a’i thrwsio eu hunain. Yn 1996 ysgrifennodd y cyfan a wyddai am Guto mewn llythyrau hir at Radford. Ef yn unig a wyddai’r cwbl, meddai, hyd y tybiai.[[cite:lwn-radford-search]] Yn 2014 cafodd ryddfraint Rhondda Cynon Taf.[[old]] Bu farw ar 3 Ionawr 2017, yn un ar ddeg a phedwar ugain oed, dridiau ar ôl y ras.[[bald]]",
    "Daeth Peter Radford yn ôl i Aberpennar i’r angladd.[[cite:lwn-radford-search]] Roedd wyth mlynedd a hanner cant wedi mynd heibio ers iddo sefyll ar y mynydd a gwrando ar y canu. Aeth adref, tynnu llythyrau Baldwin allan, a mynd ati i ddarganfod o ble y daeth stori Guto. Cafodd hyd i lyfr Glanffrwd, y ffynhonnell na ddaeth Baldwin erioed ar ei thraws yn yr holl lyfrgelloedd hynny.[[cite:lwn-radford-search]]",
    "## Y Noson Heddiw",
    "Mae’n dechrau lle y dechreuodd erioed. Cynhelir gwasanaeth yn eglwys Sant Gwynno ar Nos Galan, a gosodir torch ar fedd Guto. Cynheuir y ffagl a’i chludo i lawr i’r dref.[[cite:lwn-rct-nosgalan]] Y plant sy’n rhedeg gyntaf. Yna daw’r rhedwr dirgel i mewn â’r fflam, goleuir y goelcerth, a cheir tân gwyllt. Y dynion a’r menywod elît sydd nesaf, ac ar eu hôl hwy daw tyrfa fawr y ras hwyl, rhai ohonynt mewn gwisg ffansi.[[s67]]",
    "Newidiodd y cwrs lawer gwaith. Ers blynyddoedd bellach lapiau o ganol y dref ydyw, ychydig dros dair milltir i gyd.[[cite:lwn-rct-nosgalan]] Ar y trigain mlwyddiant, yn 2018, Kris Jones o Swansea Harriers oedd ar y blaen o’r dechrau i’r diwedd, ac enillodd mewn 14 munud 19 eiliad. Tri rhedwr dirgel oedd yno eto: David Bedford, y capten rygbi Sam Warburton a’r gwibiwr Paralympaidd Rhys Jones.[[fast]]",
    "Cadwodd y pandemig y strydoedd yn wag am ddau aeaf, a rhedai pobl eu Nos Galan ar eu pennau eu hunain ac anfon y canlyniad.[[news]] Ni chynheuwyd y ffagl rhwng 2019, pan gludodd Nigel Owens hi, a 2022, pan ddaeth George North â hi yn ôl.[[nor]] Gareth Thomas a Laura McAllister a’i cafodd yn 2023, Lauren Price yn 2024, a Jess Fishlock, sydd â mwy o gapiau a mwy o goliau na neb yng Nghymru, yn 2025.[[news]]",
    "Mae’r lleoedd yn mynd bron cyn gynted ag y cynigir hwy. Mae mwy na 2,000 o bobl yn rhedeg, a dônt o bob rhan o Brydain.[[s67]] Yn 2017 roedd 10,000 yn eu gwylio.[[cite:lwn-rct-nosgalan]] Mae’n dyrfa dda iawn i dref o’r maint hwnnw. Aros ar eu traed i groesawu’r flwyddyn newydd y mae’r rhan fwyaf o Gymru. Yn Aberpennar safant ar hyd Oxford Street, yn disgwyl gweld pwy ddaw rownd y gornel â’r ffagl.",
    "Ac mae gan bob un o’r rhedwyr hynny, pan ddarllenir yr amser, rywbeth i’w fesur wrtho. Deuddeng milltir mewn tri munud ar ddeg a deugain, i fyny ac i lawr, ar ffyrdd 1737. Mae wedi’i dorri mewn carreg ar ben y mynydd, ac ni feddyliodd neb yn Aberpennar erioed am ofyn am ailgyfrif.",
])

STORY = dict(id="nos-galan-races", era="modern", art="book", mins=10, figs=FIGS, people=[], places=[],
  links=[("story-cecil-griffiths-neath.html", "Cecil Griffiths of Neath, Olympic champion in 1920", "Cecil Griffiths o Gastell-nedd, pencampwr Olympaidd 1920"),
         ("story-llanwonno.html", "Llanwonno: The Church on the Mountain", "Llanwynno: Yr Eglwys ar y Mynydd"),
         ("town-mountain-ash.html", "Mountain Ash", "Aberpennar"), ("town-porth.html", "Porth", "Y Porth")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On the last night of 1958 a hundred and one runners set off through Mountain Ash at 11.46 p.m. and finished the next year. The story of the Nos Galan races: Guto Nyth Brân, the schoolboy who knew where he was buried, Bernard Baldwin, and the torch that comes down from the mountain in a stranger’s hand.",
  sumCy="Ar noson olaf 1958 cychwynnodd cant ac un o redwyr drwy Aberpennar am 11.46 yr hwyr, a gorffen y flwyddyn wedyn. Hanes rasys Nos Galan: Guto Nyth Brân, y bachgen ysgol a wyddai lle’r oedd ei fedd, Bernard Baldwin, a’r ffagl a ddaw i lawr o’r mynydd yn llaw rhywun dirgel.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"nos-galan-races": dict(cy_slug="rasys-nos-galan", picture="c:The statue of Guto Nyth Bran aka Gruffydd Morgan. Mountain Ash, Rhondda Cynon Taf.jpg",
    related=["llanwonno", "mari-lwyd", "calennig"], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Peter Radford", "Searching for Guto Nythbran", "Athlos, 2017",
       "The first Nos Galan by a man who ran in it, and Bernard Baldwin’s letters.", "Y Nos Galan gyntaf gan ddyn a redodd ynddi, a llythyrau Bernard Baldwin.", _RAD),
      (_O, "Rhondda Cynon Taf Council", "History of Nos Galan", "rctcbc.gov.uk",
       "The races from 1958, the break and the course today.", "Y rasys o 1958, y bwlch a’r cwrs heddiw.", _RCT + "EventInfo/HistoryofNosGalan.aspx"),
      (_O, "Rhondda Cynon Taf Libraries", "Heritage trail: Mountain Ash", "webapps.rctcbc.gov.uk",
       "The first winners and the mystery runners from 1958 to 2002.", "Yr enillwyr cyntaf a’r rhedwyr dirgel o 1958 hyd 2002.", _TRAIL),
      (_O, "Britain is no country for old men", "Goodbye to an old athlete called Bernard Baldwin", "5 January 2017",
       "Baldwin’s life and the Midnight Race.", "Bywyd Baldwin a’r Ras Hanner Nos.", _OLD),
      (_O, "Fast Running", "New Year’s Eve wins for Kris Jones and Jenny Nesbitt at Nos Galan", "2019",
       "The sixtieth anniversary.", "Y trigain mlwyddiant.", _FAST),
      (_W, "Gary Marsh", "Guto: Story of the Nos Galan Road Races", "Mountain Ash, 2012",
       "The first full history of the races, by a man of the town.", "Hanes llawn cyntaf y rasys, gan ŵr o’r dref.", None),
    ])}
