"""The Rev. Leslie Hardman of Glynneath, the first Jewish chaplain at Bergen-Belsen: a long read (story-leslie-hardman-belsen.html,
/en/long-reads/leslie-hardman-belsen, /cy/erthyglau/leslie-hardman-belsen). For 18 February, his birthday.

Read for this page (no Wikipedia, nor belsen.co.uk, whose page copies it): Jerusalem Post obituary, 16 October 2008, and Shavuot 2025; People’s Collection
Wales and the Imperial War Museums interview of 1997; the English Historical Review article on the chaplains at Belsen (open copy at UCL), which
quotes his book; 70 Voices (Holocaust Educational Trust); the US Holocaust Memorial Museum (films and encyclopedia); National Army Museum;
Daniel Sonabend, 2020; JCR-UK on Neath and Aberdare; Michael Wallach, 1975; Geoffrey Alderman, 1975; Martyn J. Griffiths, 2022; JTA.
Refused, so left alone: Jewish Chronicle, IWM, Holocaust Memorial Day Trust, Jewish Historical Studies, Geni, Coflein.
Sources differ. Birth: 18 February in the Jerusalem Post, which prints 1918 but has him 95 in October 2008; JCR-UK and People’s Collection have 1913.
Belsen: 17 April (Sonabend: two days before Dimbleby’s broadcast of 19 April); 70 Voices has the 16th. The family’s move: Liverpool
(Jerusalem Post) or Manchester (People’s Collection): the page follows the obituary, with schooling in both.
"""
from lrkit import SA2, SA4, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lh-")
_JP = "https://www.jpost.com/jewish-world/jewish-news/article-117408"
_SV = "https://jpost.com/judaism/jewish-holidays/article-855962"
_PC = "https://www.peoplescollection.wales/items/1896846"
_EH = "https://discovery.ucl.ac.uk/id/eprint/10184226/1/cead101.pdf"
_VO = "http://www.70voices.org.uk/content/day76"
_BE = "https://encyclopedia.ushmm.org/content/en/article/bergen-belsen"
_DP = "https://encyclopedia.ushmm.org/content/en/article/bergen-belsen-displaced-persons-camp"
_ST = "https://encyclopedia.ushmm.org/content/en/film/british-army-chaplain-describes-bergen-belsen-upon-liberation"
_F1 = "https://collections.ushmm.org/search/catalog/irn1000206"
_F2 = "https://collections.ushmm.org/search/catalog/irn1000235"
_NA = "https://www.nam.ac.uk/explore/liberation-belsen"
_SO = "https://uk.news.yahoo.com/holocaust-memorial-day-lets-remember-145254187.html"
_NE = "https://www.jewishgen.org/JCR-uk/community/neath"
_AB = "https://jewishgen.org/jcr-uk/community/val2_aberdare/index.htm"
_WA = "https://www.jewishgen.org/JCR-UK/community/wales/How_Greeners_came_to_the_valley.htm"
_AL = "https://jewishgen.org/jcr-uk/community/wales/south_wales-vic.htm"
_GR = "https://www.neathantiquariansociety.co.uk/news/the-jews-of-neath-30-jan-2022"
_JT = "https://www.jta.org/?p=1814478"
_HA = "https://jpost.com/diaspora/the-fight-to-preserve-south-wales-jewish-history-596589"

FIGS = {
    "hardman-neath": fig("A rooftop view of Neath - geograph.org.uk - 1618067.jpg", "Robert Davies", SA2,
        "Neath from the rooftops. Lazarus Samuel built the town a synagogue in 1867. Glynneath, where Leslie Hardman was born, is about eleven miles up the valley",
        "Castell-nedd o’r toeau. Cododd Lazarus Samuel synagog i’r dref yn 1867. Mae Glyn-nedd, lle ganed Leslie Hardman, ryw un filltir ar ddeg i fyny’r cwm", 640, 480),
    "hardman-aberdare": fig("Aberdare town centre, (2) 8.15.jpg", "G-13114", SA4,
        "Victoria Square, Aberdare. The Jews of the town held services in Seymour Street from about 1889 until 1957",
        "Sgwâr Victoria, Aberdâr. Cynhaliai Iddewon y dref oedfaon yn Seymour Street o tua 1889 hyd 1957", 1280, 842),
    "hardman-tredegar": fig("Tredegar Clock and Former Town Hall - geograph.org.uk - 5487889.jpg", "Chris Andrews", SA2,
        "Tredegar, with its town clock. It had 160 Jewish people in 1914, and a synagogue founded in 1870",
        "Tredegar, gyda’i chloc. Roedd yno 160 o Iddewon yn 1914, a synagog a sefydlwyd yn 1870", 1280, 960),
}

CITES = dict([
    _src("jp", "Jerusalem Post, 2008", "Jerusalem Post, 2008", "Obituary: Leslie Hardman dies at 95", "Jonny Paul, The Jerusalem Post, 16 October 2008", "Jonny Paul, The Jerusalem Post, 16 Hydref 2008",
         "His parents, his schooling, the war, Hendon, and the words of his book. It prints the year of birth as 1918; he was 95 in 2008.", "Ei rieni, ei addysg, y rhyfel, Hendon, a geiriau ei lyfr. Mae’n argraffu 1918 fel blwyddyn ei eni; roedd yn 95 yn 2008.", _JP),
    _src("sv", "Jerusalem Post, 2025", "Jerusalem Post, 2025", "Shavuot 2025: looking back at Shavuot after Nazi Germany’s fall", "The Jerusalem Post, 2025", "The Jerusalem Post, 2025",
         "The candles at Eindhoven, the Kaddish, the man with the tefillin, and the service of May 1945, from his interview of 1997.", "Y canhwyllau yn Eindhoven, y Kaddish, y dyn a’r tefillin, ac oedfa Mai 1945, o’i gyfweliad yn 1997.", _SV),
    _src("pc", "People’s Collection Wales", "Casgliad y Werin Cymru", "Leslie Hardman: entering Bergen-Belsen Concentration Camp, 22 September 1997", "Imperial War Museums; Jewish History Association of Wales, People’s Collection Wales", "Imperial War Museums; Cymdeithas Hanes Iddewig Cymru, Casgliad y Werin Cymru",
         "His own voice at the gate, and a short life of him.", "Ei lais ei hun wrth y giât, a hanes byr ei fywyd.", _PC),
    _src("eh", "English Historical Review, 2023", "English Historical Review, 2023", "‘The True Physicians Here are the Padres’: British Christian Army Chaplains and the Liberation of Bergen-Belsen", "The English Historical Review, 2023 (open copy, University College London)", "The English Historical Review, 2023 (copi agored, Coleg Prifysgol Llundain)",
         "The chaplains at Belsen, with long quotations from The Survivors.", "Y caplaniaid yn Belsen, gyda dyfyniadau hir o The Survivors.", _EH),
    _src("vo", "70 Voices", "70 Voices", "Remembering Belsen: ‘We’ll all be dead if help doesn’t come quickly’", "70 Voices, Holocaust Educational Trust", "70 Voices, Holocaust Educational Trust",
         "Senior Jewish Chaplain; several weeks in the camp; the service of 19 May 1945.", "Uwch-gaplan Iddewig; sawl wythnos yn y gwersyll; oedfa 19 Mai 1945.", _VO),
    _src("be", "Holocaust Encyclopedia, Bergen-Belsen", "Holocaust Encyclopedia, Bergen-Belsen", "Bergen-Belsen", "United States Holocaust Memorial Museum", "United States Holocaust Memorial Museum",
         "The camp from 1940 to 1945, the numbers, and the trial.", "Y gwersyll o 1940 i 1945, y niferoedd, a’r achos llys.", _BE),
    _src("dp", "Holocaust Encyclopedia, displaced persons", "Holocaust Encyclopedia, pobl ddigartref", "Bergen-Belsen Displaced Persons Camp", "United States Holocaust Memorial Museum", "United States Holocaust Memorial Museum",
         "The weddings, the children and the schools after the war.", "Y priodasau, y plant a’r ysgolion wedi’r rhyfel.", _DP),
    _src("st", "Holocaust Encyclopedia, film of T. J. Stretch", "Holocaust Encyclopedia, ffilm o T. J. Stretch", "British army chaplain describes Bergen-Belsen upon liberation", "United States Holocaust Memorial Museum", "United States Holocaust Memorial Museum",
         "The words of the chaplain from Fishguard, on film.", "Geiriau’r caplan o Abergwaun, ar ffilm.", _ST),
    _src("fa", "Film of the burials, April 1945", "Ffilm o’r claddu, Ebrill 1945", "Belsen, film RG-60.0057", "United States Holocaust Memorial Museum, courtesy of Imperial War Museums", "United States Holocaust Memorial Museum, drwy Imperial War Museums",
         "Hardman at the graveside, and leading a hymn.", "Hardman wrth y bedd, ac yn arwain emyn.", _F1),
    _src("fb", "Film of the outdoor service, 1945", "Ffilm o’r oedfa awyr agored, 1945", "Jewish Service at Belsen, film RG-60.0066", "United States Holocaust Memorial Museum, courtesy of Imperial War Museums", "United States Holocaust Memorial Museum, drwy Imperial War Museums",
         "The circle of people, the children, and the two rabbis who had been prisoners.", "Y cylch o bobl, y plant, a’r ddau rabi a fu’n garcharorion.", _F2),
    _src("na", "National Army Museum", "National Army Museum", "The liberation of Belsen", "National Army Museum", "National Army Museum",
         "The truce, the first troops, the numbers and the burning of the huts.", "Y cadoediad, y milwyr cyntaf, y niferoedd a llosgi’r cytiau.", _NA),
    _src("so", "Daniel Sonabend, 2020", "Daniel Sonabend, 2020", "The fight against fascism didn’t end with the Nazis", "Daniel Sonabend, Yahoo News UK, 27 January 2020", "Daniel Sonabend, Yahoo News UK, 27 Ionawr 2020",
         "17 April 1945, the bulldozers, and the 43 Group.", "17 Ebrill 1945, y peiriannau, a’r 43 Group.", _SO),
    _src("ne", "JCR-UK, Neath", "JCR-UK, Castell-nedd", "Neath Synagogue and Jewish Community", "JCR-UK, JewishGen", "JCR-UK, JewishGen",
         "The synagogue of 1867, and Leslie Hardman among the notable Jews of the district.", "Synagog 1867, a Leslie Hardman ymhlith Iddewon nodedig yr ardal.", _NE),
    _src("ab", "JCR-UK, Aberdare", "JCR-UK, Aberdâr", "Aberdare and Aberaman Hebrew Congregation", "JCR-UK, JewishGen", "JCR-UK, JewishGen",
         "Seymour Street, from about 1889 to 1957.", "Seymour Street, o tua 1889 hyd 1957.", _AB),
    _src("wa", "Michael Wallach, 1975", "Michael Wallach, 1975", "How ‘Greeners’ Came to the Valley", "Michael Wallach, Jewish Chronicle Colour Magazine, 28 November 1975, on JCR-UK", "Michael Wallach, Jewish Chronicle Colour Magazine, 28 Tachwedd 1975, ar JCR-UK",
         "The packmen, the Sabbath, the long walks, and what was left in 1975.", "Y pacmyn, y Saboth, y teithiau cerdded hir, a’r hyn oedd ar ôl yn 1975.", _WA),
    _src("al", "Geoffrey Alderman, 1975", "Geoffrey Alderman, 1975", "Into the Vortex: South Wales Jewry Before 1914", "Geoffrey Alderman, on JCR-UK", "Geoffrey Alderman, ar JCR-UK",
         "The numbers in each town, and August 1911.", "Y niferoedd ym mhob tref, ac Awst 1911.", _AL),
    _src("gr", "Neath Antiquarian Society, 2022", "Cymdeithas Hynafiaethwyr Castell-nedd, 2022", "The Jews of Neath", "Martyn J. Griffiths, Neath Antiquarian Society, 30 January 2022", "Martyn J. Griffiths, Cymdeithas Hynafiaethwyr Castell-nedd, 30 Ionawr 2022",
         "The families, the shops, the synagogue and the two soldiers.", "Y teuluoedd, y siopau, y synagog a’r ddau filwr.", _GR),
    _src("jt", "Jewish Telegraphic Agency", "Jewish Telegraphic Agency", "The Merthyr Tydfil synagogue, to reopen as a cultural centre", "Jewish Telegraphic Agency", "Jewish Telegraphic Agency",
         "The Merthyr synagogue of 1877 and the plan for it.", "Synagog Merthyr, 1877, a’r cynllun ar ei chyfer.", _JT),
    _src("ha", "Jerusalem Post, 2019", "Jerusalem Post, 2019", "The fight to preserve South Wales’ Jewish history", "Ilanit Chernick, The Jerusalem Post, 23 July 2019", "Ilanit Chernick, The Jerusalem Post, 23 Gorffennaf 2019",
         "The Jews of Merthyr, year by year, and the seventy-two voices recorded.", "Iddewon Merthyr, fesul blwyddyn, a’r deuddeg llais a thrigain a recordiwyd.", _HA),
])

TITLE = "Leslie Hardman of Glynneath: The Rabbi at the Gates of Belsen"
TITLE_CY = "Leslie Hardman o Lyn-nedd: Y Rabi wrth Byrth Belsen"

P_EN = _own([
    "On 17 April 1945 a captain in the British Army came to the gates of a camp in the north of Germany, and the soldiers on guard would not let him in.[[so,pc]] They were terrified, he said afterwards, and full of nerves. He was a rabbi. He wore the Star of David on his uniform where another chaplain wore the cross.[[pc,eh]]",
    "In the end they let him through. A young woman was standing inside. She saw the star, and she ran forward to put her arms round him. She was so starved and so ill that he stepped back, and then he saw that she would fall, and he held her up.[[pc,vo]]",
    "They walked a few yards, and there were eight or ten people lying on the ground. He asked her why they were not in their huts. ‘They’re dead,’ she said. ‘And so, we’ll all be dead if more help doesn’t come quickly.’[[pc]]",
    "The camp was Bergen-Belsen, and it had been free for two days. The chaplain was the Reverend Leslie Hardman. He was the first Jewish chaplain to go into it, and he was born at Glynneath, at the top of the Vale of Neath.[[so,eh,pc,ne]]",
    "|| Born | Glynneath, 18 February 1913",
    "|| Parents | A father from Poland and a mother from Russia",
    "|| Education | Yeshiva in Liverpool and Manchester; two degrees from Leeds",
    "|| War | Army chaplain from 1942; Belsen, April 1945",
    "|| Book | The Survivors: The Story of the Belsen Remnant, 1958, with Cecily Goodman",
    "|| Work | Minister of Hendon Synagogue, London, until 1982",
    "|| Honour | MBE, 1998",
    "|| Died | October 2008, aged 95",
    "## The Man with the Pack",
    "There were Jewish people in Swansea in the 1730s, and in Neath before 1800.[[al,ne]] Most of the families of the valleys came later, in the last years of the nineteenth century. They came from Russia and Poland and Lithuania. Life had grown very hard for Jews there, and after the Tsar was killed in 1881 it grew harder.[[gr,wa]] South Wales was sinking pits, and wherever a pit was sunk there were people who needed boots and clothes and clocks.[[al,gr]]",
    "A man with no money and very little English could begin with a pack on his back. He walked from village to village with it and knocked at the doors. The children used to shout that the packman had come.[[wa]] Many of the pedlars learned Cymraeg (Welsh), the language of the people they sold to.[[al]]",
    "On Friday he had to be home before dark, because the Sabbath began then, and on the Sabbath a Jew may not work or carry money. Sometimes the dark caught him on the road. Then he would go into the house of a miner that he knew, and put down his pack, and lay his little pile of money on the table. On Sunday he went back for it. It was always there, and nobody had touched it.[[wa]]",
    "!! hardman-neath",
    "Neath had a synagogue in 1867. A jeweller from Warsaw, Lazarus Samuel, paid for all of it himself, so that his neighbours would not have to travel to Swansea to pray. It held thirty people. It had a reading desk of polished mahogany and two windows of stained glass, and there were flowers and fruit trees round it.[[gr,ne]] There were never more than a handful of Jewish families in the town. Two of their sons, Moses Zeiler and Herman Leitz, were killed in France and Flanders in 1917 with the Royal Fusiliers.[[gr]]",
    "-> town-neath.html | Neath, the town at the foot of the valley",
    "Over the mountain at Aberdare they had a house in Seymour Street for a synagogue.[[ab]] Tredegar founded one in 1870, and Merthyr built a fine one in 1877.[[al,jt]] In 1914 there were 300 Jews in Merthyr, 160 in Tredegar and 135 in Brynmawr. There were about two thousand in Cardiff, and hardly five thousand in the whole of south Wales.[[al]]",
    "!! hardman-aberdare",
    "Where they were too few to keep a teacher the children walked over the hill to the next town for their Hebrew, four or five miles, three or four times a week, in all weathers.[[wa]] Those small places sent out half a dozen rabbis and ministers and more.[[al]]",
    "-> town-aberdare.html | Aberdare and its valley",
    "## Glynneath",
    "One of the families was at Glynneath. The father was from Poland and the mother was from Russia, and their son was born there on 18 February 1913.[[jp,ne]] He was in Wales for only two years.",
    "Something had happened in the valleys not long before. It was the summer of 1911. A great strike in the Rhondda had ended in defeat after eleven months, and then the railwaymen had stopped work all over the country.[[al]] One Saturday night in August a crowd broke the windows of the Jewish shops in Tredegar, and it went on in other towns of Monmouthshire. It was said that the Jews had put up the rents and the price of food. When this was looked into it was found to be false in almost every case.[[al,wa]]",
    "!! hardman-tredegar",
    "Nobody was hurt at Tredegar. At Brynmawr a police sergeant faced the crowd himself, and turned it back.[[wa]] Families went to Aberdare and Merthyr, to Newport and Cardiff, and they were safe there, and in time they came home.[[al]] But it was not forgotten. Leslie Hardman’s obituary says that attacks on the Jews of the valleys were the reason that his parents left, when he was two, and took him to Liverpool.[[jp]]",
    "He grew up there, and studied at the Jewish colleges of Liverpool and Manchester. He took two degrees at Leeds, in Hebrew and the languages that belong with it. In 1936 he married Josi, and in the same year he became a minister in Leeds.[[jp,pc]] She died in 2007, the year before him.[[jp]]",
    "## Holland",
    "In 1942 he joined the Army as a chaplain.[[jp]] In the autumn of 1944 he was in the Netherlands.[[so,jp]]",
    "It was there that he began to learn what had been done. In Eindhoven he met Jews who had been in hiding for about three years. He saw to it that they had candles to light for Hanukkah, the feast of lights, and they kept it openly again.[[sv]]",
    "In the spring his unit crossed into Germany.[[pc]] He was thirty-two. He was with the Eighth Corps of the Second Army, and the Eighth Corps was coming up through the woods and the heather towards a place called Belsen.[[sv,na,jp]]",
    "## Belsen",
    "It had been a camp for prisoners of war, and then the SS took part of it over in 1943.[[be]] When the Russians came near to the camps in the east, the prisoners there were marched west through the winter, and tens of thousands of them were brought to Belsen and left. In July 1944 there were about 7,300 people in it. On the first of March there were more than 41,000.[[be]] There was hardly any food, and sometimes for days there was none. There was typhus.[[be]] Anne Frank died there in February or March, and her sister Margot too.[[be]]",
    "The British came in on 15 April. They found about 55,000 people alive, and many of them were dying. Thousands of the dead lay on the ground.[[be]] One of the first chaplains in was a Welshman too. The Reverend T. J. Stretch came from Fishguard, and his parish was Holy Trinity at Aberystwyth. He stood beside a grave and spoke to the camera. ‘This morning we buried over five thousand bodies,’ he said. ‘We don’t know who they are.’[[st,eh]]",
    "Wynford Vaughan-Thomas of Swansea, who was with the BBC, was one of the first to go in as well.[[cite:d12a-wvt]]",
    "-> person-wynford-vaughan-thomas.html | Wynford Vaughan-Thomas, who went into Belsen for the BBC",
    "Leslie Hardman wrote down later what he saw in those first hours. ‘Towards me came what seemed to be the remnants of a holocaust,’ he wrote, ‘a staggering mass of blackened skin and bones, held together somehow with filthy rags.’ ‘My God, the dead walk,’ he cried aloud, and he did not know his own voice.[[jp]]",
    "He spoke to them in Yiddish, the language of the Jews of eastern Europe. At first it meant nothing to them. Then a girl pointed to the star on his tunic. They came up to him one at a time, carefully, and looked at it, and slowly they understood.[[eh]]",
    "## The Dead",
    "The burying had to be done quickly, because of the disease. The Army used bulldozers to push the dead into pits. Hardman stopped them. He told them that these people must have a proper burial.[[so]]",
    "He could not give each of them a grave. There were five thousand in one pit, and five thousand in the next.[[eh,st]] What he could do was to say the Kaddish, the prayer that a Jewish family says for its dead. So many of them had nobody there to say it. He said it, and went on saying it. ‘We tried to do it for every single one,’ he told the Imperial War Museum when he was an old man.[[sv]] He oversaw the burial of about twenty thousand people there.[[pc]]",
    "At the first of the graves there was a Protestant chaplain beside him. Hardman asked if he would like to pray first. The other man said no. It was more fitting that Hardman should do it, he said, as most of the dead were Jewish. So he said the prayers, with the tears running down his face, and then the other man said his. When they were walking away the Protestant turned to him. ‘You are needed,’ he said, ‘you must stay.’[[eh]]",
    "Some of the people of the camp came and stood by him at the graves, and comforted one another. It was a comfort to them, he thought, only to hear that there was going to be a service.[[sv]] There is Army film of those days, and Stretch of Fishguard is in it, beside an open grave. Then Hardman is there, putting earth into the grave with a shovel. In another piece of it he is standing in a small ring of people, and he is leading them in a hymn, and the women are singing.[[fa]]",
    "Richard Dimbleby made a report from the camp for the BBC, and it was broadcast on 19 April. Hardman was in it.[[so,jp]]",
    "## The Living",
    "He stayed for several weeks.[[vo]] They gave him a small room for an office, and hundreds of people came to him there. They wanted him to help them find the people that they had lost.[[eh]]",
    "He sat with them for hours. ‘Smoking, talking, listening,’ he said. He talked to them about Jewish life. Once somebody tried to sing him a song in Hebrew, and he put his head down on the table and wept. ‘And then they comforted me,’ he said.[[jp]]",
    "Some of the officers could not understand why the people in the camp behaved as they did. ‘Be patient,’ he told them. They were not getting over an illness, he said. They had seen their whole people marked down to be destroyed.[[eh]]",
    "He did not find it easy to go on believing. For a time he hardly could. Then one Friday a sick man came to his room to ask for a little more food. It was for the Sabbath that evening. It was the first Sabbath, the man said, that he had felt free.[[sv,jp]]",
    "Hardman started to take down tins of sardines for him. ‘Stop, Rabbeinu, stop,’ said the man. He had seen a plush bag with Hebrew letters on it. In it were the tefillin, the small leather boxes with words of Scripture in them that a Jewish man ties on his arm and his forehead when he prays. He asked if he could put them on. He had not worn them for nearly three years.[[sv]]",
    "Hardman thought that he might have forgotten how it was done, and he helped him with the straps. The man said his prayers. ‘The whole of his face lit up,’ Hardman remembered. Then he went back into the camp. ‘He’d forgotten his sardines.’[[sv]] It was that man, he said, who had brought him back.[[sv]]",
    "## The Feast of Weeks",
    "On 19 May they held a service out of doors. It was Shavuot, the Feast of Weeks, when Jews remember how the Law was given to Moses on the mountain.[[vo,sv]] About two hundred people stood round in a ring, most of them women and children. Some of them got up on stools and chairs to see. A line of small children came and joined on to the circle.[[sv,fb]]",
    "Two rabbis helped him. One was from Poland and one was from Yugoslavia, and they had been prisoners themselves. He had his prayer shawl on over his uniform. He lifted up the scroll of the Torah for everybody to see, and some of them were crying.[[sv,fb]]",
    "Two days later the last of the huts was burned to the ground, because of the typhus.[[na,be]] More than thirteen thousand people had died there after the British came, for they were too ill to be saved. About fifty thousand had died in that place altogether.[[be]] The commandant, Josef Kramer, was tried that autumn, and hanged in December.[[be]]",
    "And there were others who lived. They were moved to the barracks close by. They started a school there in July. In the months that came after there were about twenty weddings a day, and two thousand children were born.[[dp]]",
    "## Hendon",
    "After the war he became the minister of the synagogue at Hendon, in London.[[jp,pc]] There were men on the streets of London at that time who had been Mosley’s Fascists, and they were holding meetings again and stirring up hatred of the Jews. Some young Jews who had come home from the Army got together to break the meetings up. They called themselves the 43 Group, and many of the leaders of their own community did not like it at all. Hardman did not fight, but he stood by them. They came to him for advice and for comfort.[[so]]",
    "In 1958 he told the whole story in a book, with Cecily Goodman to help him with the writing. He called it The Survivors.[[eh,jp]] The makers of The Relief of Belsen, a film of 2007, worked from it.[[jp]]",
    "He was at Hendon until he retired in 1982. Then he went on teaching about the Holocaust.[[jp]] He was made an MBE in 1998. A year before that, when he was eighty-four, Lyn Smith had recorded him for the Imperial War Museum, and he had talked about the gate, and the young woman, and the sardines.[[jp,pc,sv]]",
    "He was ninety-five when he died in October 2008.[[jp]] One of the people he had looked after in the camp later called him ‘our Messiah’.[[jp]]",
    "## The Valleys Afterwards",
    "The Jewish families have nearly all gone from the valleys now. The pits closed, and the young ones went away to college and did not come back.[[ha,wa]] The last service at Aberdare was in 1957.[[ab]] There were four hundred Jews in Merthyr in 1919, and forty in 1959. George Black, whom they called the last Jew in Merthyr, died in 1999.[[ha]]",
    "They left some great names to Wales. The Abse brothers came out of Jewish Cardiff, Dannie the poet, and Leo, who sat in Parliament for Pontypool.[[cite:lh-wa,g56-guardian-abse]]",
    "-> person-dannie-abse.html | Dannie Abse, the poet from Jewish Cardiff",
    "The synagogue at Merthyr is still standing. The Foundation for Jewish Heritage bought it in 2019, to make it into a museum of the Jews of Wales.[[jt]] Other people have gone round with recorders and taken down the memories of seventy-two people, before it was too late.[[ha]] And Leslie Hardman’s own voice, telling of the gates of Belsen, is kept among the treasures of Wales, in the People’s Collection.[[pc]]",
    "He left Glynneath too young to remember it. His mother and father had crossed Europe to get there, and thirty years later he went back across it in a British uniform, with a star on his coat. He stood at the graves in Belsen and said the prayer that a family says for its own. Then he stayed for weeks, to help the living.[[jp,vo,sv]]",
])

P_CY = _own([
    "Ar 17 Ebrill 1945 daeth capten yn y Fyddin Brydeinig at byrth gwersyll yng ngogledd yr Almaen, ac ni adawai’r milwyr ar warchod iddo fynd i mewn.[[so,pc]] Roeddent wedi dychryn, meddai wedyn, a’u nerfau’n chwilfriw. Rabi oedd ef. Gwisgai Seren Dafydd ar ei lifrai lle gwisgai caplan arall y groes.[[pc,eh]]",
    "Yn y diwedd gadawsant iddo fynd drwodd. Roedd gwraig ifanc yn sefyll y tu mewn. Gwelodd hi’r seren, a rhedodd ymlaen i roi ei breichiau amdano. Roedd hi mor newynog ac mor wael nes iddo gamu’n ôl, ac yna gwelodd y byddai’n syrthio, a daliodd hi ar ei thraed.[[pc,vo]]",
    "Cerddasant ychydig lathenni, ac roedd wyth neu ddeg o bobl yn gorwedd ar y ddaear. Gofynnodd iddi pam nad oeddent yn eu cytiau. Wedi marw y maent, meddai hi, a byddwn ninnau i gyd wedi marw os na ddaw rhagor o gymorth yn gyflym.[[pc]]",
    "Bergen-Belsen oedd y gwersyll, a bu’n rhydd ers deuddydd. Y Parchedig Leslie Hardman oedd y caplan. Ef oedd y caplan Iddewig cyntaf i fynd i mewn iddo, ac yng Nglyn-nedd, ym mhen uchaf Cwm Nedd, y ganed ef.[[so,eh,pc,ne]]",
    "|| Ganed | Glyn-nedd, 18 Chwefror 1913",
    "|| Rhieni | Tad o Wlad Pwyl a mam o Rwsia",
    "|| Addysg | Ieshifa yn Lerpwl a Manceinion; dwy radd o Leeds",
    "|| Rhyfel | Caplan yn y Fyddin o 1942; Belsen, Ebrill 1945",
    "|| Llyfr | The Survivors: The Story of the Belsen Remnant, 1958, gyda Cecily Goodman",
    "|| Gwaith | Gweinidog Synagog Hendon, Llundain, hyd 1982",
    "|| Anrhydedd | MBE, 1998",
    "|| Bu farw | Hydref 2008, yn 95 oed",
    "## Y Dyn â’r Pac",
    "Roedd Iddewon yn Abertawe yn y 1730au, ac yng Nghastell-nedd cyn 1800.[[al,ne]] Yn ddiweddarach y daeth y rhan fwyaf o deuluoedd y cymoedd, ym mlynyddoedd olaf y bedwaredd ganrif ar bymtheg. O Rwsia a Gwlad Pwyl a Lithwania y daethant. Roedd bywyd wedi mynd yn galed iawn i Iddewon yno, ac wedi lladd y Tsar yn 1881 aeth yn galetach.[[gr,wa]] Roedd de Cymru’n suddo pyllau, a lle bynnag y suddid pwll roedd pobl ag angen esgidiau a dillad a chlociau.[[al,gr]]",
    "Gallai dyn heb arian ac ychydig iawn o Saesneg ddechrau â phac ar ei gefn. Cerddai o bentref i bentref gydag ef a churo ar y drysau. Byddai’r plant yn gweiddi bod y pacmon wedi dod.[[wa]] Dysgodd llawer o’r pedleriaid Gymraeg, iaith y bobl y gwerthent iddynt.[[al]]",
    "Ar ddydd Gwener roedd yn rhaid iddo fod gartref cyn nos, gan mai bryd hynny y dechreuai’r Saboth, ac ar y Saboth ni chaiff Iddew weithio na chario arian. Weithiau daliai’r nos ef ar y ffordd. Yna âi i dŷ glöwr yr oedd yn ei adnabod, a rhoi ei bac i lawr, a gosod ei bentwr bach o arian ar y bwrdd. Ddydd Sul âi yn ôl amdano. Yno y byddai bob tro, a neb wedi cyffwrdd ynddo.[[wa]]",
    "!! hardman-neath",
    "Cafodd Castell-nedd synagog yn 1867. Gemydd o Warsaw, Lazarus Samuel, a dalodd amdani i gyd ei hun, fel na fyddai’n rhaid i’w gymdogion deithio i Abertawe i weddïo. Roedd lle ynddi i ddeg ar hugain. Roedd ynddi ddesg ddarllen o fahogani gloyw a dwy ffenestr o wydr lliw, ac roedd blodau a choed ffrwythau o’i chwmpas.[[gr,ne]] Ni bu erioed fwy na dyrnaid o deuluoedd Iddewig yn y dref. Lladdwyd dau o’u meibion, Moses Zeiler a Herman Leitz, yn Ffrainc a Fflandrys yn 1917 gyda’r Royal Fusiliers.[[gr]]",
    "-> town-neath.html | Castell-nedd, y dref wrth droed y cwm",
    "Dros y mynydd yn Aberdâr tŷ yn Seymour Street oedd eu synagog.[[ab]] Sefydlodd Tredegar un yn 1870, a chododd Merthyr un hardd yn 1877.[[al,jt]] Yn 1914 roedd 300 o Iddewon ym Merthyr, 160 yn Nhredegar a 135 ym Mryn-mawr. Roedd tua dwy fil yng Nghaerdydd, a phrin bum mil yn ne Cymru i gyd.[[al]]",
    "!! hardman-aberdare",
    "Lle’r oeddent yn rhy ychydig i gadw athro cerddai’r plant dros y mynydd i’r dref nesaf i ddysgu eu Hebraeg, bedair neu bum milltir, dair neu bedair gwaith yr wythnos, ym mhob tywydd.[[wa]] Anfonodd y lleoedd bach hynny hanner dwsin a mwy o rabïaid a gweinidogion i’r byd.[[al]]",
    "-> town-aberdare.html | Aberdâr a’i chwm",
    "## Glyn-nedd",
    "Yng Nglyn-nedd yr oedd un o’r teuluoedd. O Wlad Pwyl y dôi’r tad ac o Rwsia y dôi’r fam, ac yno y ganed eu mab ar 18 Chwefror 1913.[[jp,ne]] Am ddwy flynedd yn unig y bu yng Nghymru.",
    "Roedd rhywbeth wedi digwydd yn y cymoedd ychydig cyn hynny. Haf 1911 oedd hi. Roedd streic fawr yn y Rhondda wedi colli’r dydd wedi un mis ar ddeg, ac yna roedd dynion y rheilffyrdd wedi rhoi’r gorau i weithio dros y wlad i gyd.[[al]] Un nos Sadwrn ym mis Awst torrodd tyrfa ffenestri’r siopau Iddewig yn Nhredegar, ac aeth ymlaen mewn trefi eraill yn Sir Fynwy. Dywedid bod yr Iddewon wedi codi’r rhenti a phris bwyd. Pan edrychwyd i mewn i hyn cafwyd ei fod yn anwir ym mhob achos bron.[[al,wa]]",
    "!! hardman-tredegar",
    "Ni chafodd neb niwed yn Nhredegar. Ym Mryn-mawr wynebodd rhingyll yr heddlu’r dyrfa ei hun, a’i throi’n ôl.[[wa]] Aeth teuluoedd i Aberdâr a Merthyr, i Gasnewydd a Chaerdydd, ac roeddent yn ddiogel yno, ac ymhen amser daethant adref.[[al]] Ond nid anghofiwyd y peth. Yn ôl ysgrif goffa Leslie Hardman, ymosodiadau ar Iddewon y cymoedd oedd y rheswm i’w rieni adael, pan oedd ef yn ddwy oed, a mynd ag ef i Lerpwl.[[jp]]",
    "Yno y magwyd ef, ac astudiodd yng ngholegau Iddewig Lerpwl a Manceinion. Cymerodd ddwy radd yn Leeds, mewn Hebraeg a’r ieithoedd sy’n perthyn iddi. Yn 1936 priododd Josi, ac yn yr un flwyddyn daeth yn weinidog yn Leeds.[[jp,pc]] Bu hi farw yn 2007, y flwyddyn o’i flaen ef.[[jp]]",
    "## Yr Iseldiroedd",
    "Yn 1942 ymunodd â’r Fyddin yn gaplan.[[jp]] Yn hydref 1944 roedd yn yr Iseldiroedd.[[so,jp]]",
    "Yno y dechreuodd ddysgu beth a wnaed. Yn Eindhoven cyfarfu ag Iddewon a fu’n cuddio ers rhyw dair blynedd. Gofalodd fod ganddynt ganhwyllau i’w goleuo ar gyfer Hanukkah, gŵyl y goleuadau, a chadwasant hi’n agored eto.[[sv]]",
    "Yn y gwanwyn croesodd ei uned i’r Almaen.[[pc]] Deuddeg ar hugain oed oedd ef. Roedd gyda’r Wythfed Gorfflu yn yr Ail Fyddin, a dôi’r Wythfed Gorfflu i fyny drwy’r coed a’r grug tuag at le o’r enw Belsen.[[sv,na,jp]]",
    "## Belsen",
    "Bu’n wersyll i garcharorion rhyfel, ac yna yn 1943 cymerodd yr SS ran ohono drosodd.[[be]] Pan ddaeth y Rwsiaid yn agos at y gwersylloedd yn y dwyrain, gorfodwyd y carcharorion yno i gerdded tua’r gorllewin drwy’r gaeaf, a daethpwyd â degau o filoedd ohonynt i Belsen a’u gadael. Ym mis Gorffennaf 1944 roedd tua 7,300 o bobl ynddo. Ar y cyntaf o Fawrth roedd dros 41,000.[[be]] Prin fod yno ddim bwyd, ac weithiau am ddyddiau nid oedd dim. Roedd teiffws yno.[[be]] Bu farw Anne Frank yno ym mis Chwefror neu fis Mawrth, a’i chwaer Margot hefyd.[[be]]",
    "Daeth y Prydeinwyr i mewn ar 15 Ebrill. Cawsant tua 55,000 o bobl yn fyw, a llawer ohonynt yn marw. Gorweddai miloedd o’r meirw ar y ddaear.[[be]] Roedd un o’r caplaniaid cyntaf i mewn yn Gymro hefyd. O Abergwaun y dôi’r Parchedig T. J. Stretch, a’r Drindod Sanctaidd yn Aberystwyth oedd ei blwyf. Safodd wrth ymyl bedd a siarad â’r camera. Y bore hwnnw, meddai, roeddent wedi claddu dros bum mil o gyrff, ac ni wyddent pwy oeddent.[[st,eh]]",
    "Roedd Wynford Vaughan-Thomas o Abertawe, a oedd gyda’r BBC, yn un o’r rhai cyntaf i fynd i mewn hefyd.[[cite:d12a-wvt]]",
    "-> person-wynford-vaughan-thomas.html | Wynford Vaughan-Thomas, a aeth i mewn i Belsen dros y BBC",
    "Ysgrifennodd Leslie Hardman yn ddiweddarach yr hyn a welodd yn yr oriau cyntaf hynny. Daeth tuag ato, meddai, weddillion pobl, yn groen wedi duo ac esgyrn yn gwegian, a charpiau budr yn eu dal ynghyd rywsut. Gwaeddodd yn uchel fod y meirw’n cerdded, ac nid adnabu ei lais ei hun.[[jp]]",
    "Siaradodd â hwy mewn Iddeweg, iaith Iddewon dwyrain Ewrop. Ar y dechrau ni olygai ddim iddynt. Yna pwyntiodd merch at y seren ar ei diwnig. Daethant ato fesul un, yn ofalus, ac edrych arni, ac yn araf deallasant.[[eh]]",
    "## Y Meirw",
    "Roedd yn rhaid claddu’n gyflym, oherwydd yr afiechyd. Defnyddiai’r Fyddin beiriannau mawr i wthio’r meirw i byllau. Ataliodd Hardman hwy. Dywedodd wrthynt fod yn rhaid i’r bobl hyn gael claddedigaeth deilwng.[[so]]",
    "Ni allai roi bedd i bob un ohonynt. Roedd pum mil mewn un pwll, a phum mil yn y nesaf.[[eh,st]] Yr hyn a allai ei wneud oedd dweud y Kaddish, y weddi y mae teulu Iddewig yn ei dweud dros ei feirw. Roedd cynifer ohonynt heb neb yno i’w dweud. Dywedodd ef hi, a dal i’w dweud. Ceisiasant wneud hynny dros bob un, meddai wrth yr Imperial War Museum pan oedd yn hen ŵr.[[sv]] Claddwyd tuag ugain mil o bobl yno dan ei ofal.[[pc]]",
    "Wrth y cyntaf o’r beddau roedd caplan Protestannaidd wrth ei ochr. Gofynnodd Hardman a hoffai ef weddïo gyntaf. Na, meddai’r llall. Roedd yn fwy gweddus i Hardman wneud, meddai, gan mai Iddewon oedd y rhan fwyaf o’r meirw. Felly dywedodd ef y gweddïau, a’r dagrau’n rhedeg i lawr ei wyneb, ac yna dywedodd y llall ei rai yntau. Wrth iddynt gerdded i ffwrdd trodd y Protestant ato. Roedd ei angen yno, meddai, a rhaid iddo aros.[[eh]]",
    "Dôi rhai o bobl y gwersyll i sefyll wrth ei ymyl wrth y beddau, a chysuro ei gilydd. Roedd yn gysur iddynt, yn ei farn ef, dim ond clywed y byddai oedfa.[[sv]] Mae ffilm y Fyddin o’r dyddiau hynny ar gael, a Stretch o Abergwaun sydd ynddi, wrth ymyl bedd agored. Yna mae Hardman yno, yn rhoi pridd yn y bedd â rhaw. Mewn darn arall ohoni mae’n sefyll mewn cylch bach o bobl, ac yn eu harwain mewn emyn, a’r gwragedd yn canu.[[fa]]",
    "Gwnaeth Richard Dimbleby adroddiad o’r gwersyll i’r BBC, a darlledwyd ef ar 19 Ebrill. Roedd Hardman ynddo.[[so,jp]]",
    "## Y Byw",
    "Arhosodd am rai wythnosau.[[vo]] Cafodd ystafell fach yn swyddfa, a daeth cannoedd o bobl ato yno. Roeddent am iddo eu helpu i ddod o hyd i’r bobl a gollasant.[[eh]]",
    "Eisteddai gyda hwy am oriau, yn smygu, yn siarad, yn gwrando. Siaradai â hwy am fywyd yr Iddewon. Unwaith ceisiodd rhywun ganu cân Hebraeg iddo, a rhoddodd ei ben i lawr ar y bwrdd ac wylo. Ac yna, meddai, hwy a’i cysurodd ef.[[jp]]",
    "Ni allai rhai o’r swyddogion ddeall pam yr ymddygai pobl y gwersyll fel y gwnaent. Byddwch yn amyneddgar, meddai wrthynt. Nid gwella o afiechyd yr oeddent. Roeddent wedi gweld eu holl bobl yn cael eu nodi i’w difa.[[eh]]",
    "Nid oedd yn hawdd iddo ddal i gredu. Am gyfnod prin y gallai. Yna un dydd Gwener daeth dyn claf i’w ystafell i ofyn am ychydig yn rhagor o fwyd. Ar gyfer y Saboth y noson honno yr oedd. Hwn oedd y Saboth cyntaf, meddai’r dyn, iddo deimlo’n rhydd.[[sv,jp]]",
    "Dechreuodd Hardman estyn tuniau o sardîns iddo. Dywedodd y dyn wrtho am beidio. Roedd wedi gweld bag plwsh a llythrennau Hebraeg arno. Ynddo roedd y tefillin, y blychau lledr bach â geiriau o’r Ysgrythur ynddynt y mae Iddew yn eu clymu ar ei fraich a’i dalcen wrth weddïo. Gofynnodd a gâi eu gwisgo. Nid oedd wedi’u gwisgo ers bron tair blynedd.[[sv]]",
    "Tybiai Hardman y gallai fod wedi anghofio sut i’w gwisgo, a helpodd ef gyda’r strapiau. Dywedodd y dyn ei weddïau. Goleuodd ei wyneb i gyd, cofiai Hardman. Yna aeth yn ôl i’r gwersyll, ac anghofio’i sardîns.[[sv]] Y dyn hwnnw, meddai, a ddaeth ag ef yn ôl.[[sv]]",
    "## Gŵyl yr Wythnosau",
    "Ar 19 Mai cynhaliwyd oedfa yn yr awyr agored. Shavuot oedd hi, Gŵyl yr Wythnosau, pan fydd Iddewon yn cofio sut y rhoddwyd y Gyfraith i Moses ar y mynydd.[[vo,sv]] Safai rhyw ddau gant o bobl mewn cylch, gwragedd a phlant gan mwyaf. Dringodd rhai ohonynt ar stolion a chadeiriau i weld. Daeth rhes o blant bach ac ymuno â’r cylch.[[sv,fb]]",
    "Helpodd dau rabi ef. O Wlad Pwyl y dôi un ac o Iwgoslafia y llall, a buont hwythau’n garcharorion. Gwisgai ei siôl weddi dros ei lifrai. Cododd sgrôl y Torah i bawb ei gweld, ac roedd rhai ohonynt yn wylo.[[sv,fb]]",
    "Ddeuddydd wedyn llosgwyd yr olaf o’r cytiau i’r llawr, oherwydd y teiffws.[[na,be]] Roedd dros dair mil ar ddeg o bobl wedi marw yno ar ôl i’r Prydeinwyr ddod, gan eu bod yn rhy wael i’w hachub. Bu farw tua hanner can mil yn y lle hwnnw i gyd.[[be]] Rhoddwyd y pennaeth, Josef Kramer, ar brawf yr hydref hwnnw, a’i grogi ym mis Rhagfyr.[[be]]",
    "Ac roedd eraill a fu fyw. Symudwyd hwy i’r barics gerllaw. Dechreuasant ysgol yno ym mis Gorffennaf. Yn y misoedd a ddilynodd roedd tuag ugain o briodasau’r dydd, a ganed dwy fil o blant.[[dp]]",
    "## Hendon",
    "Wedi’r rhyfel daeth yn weinidog y synagog yn Hendon, Llundain.[[jp,pc]] Roedd dynion ar strydoedd Llundain bryd hynny a fu’n Ffasgwyr i Mosley, ac roeddent yn cynnal cyfarfodydd eto ac yn codi casineb at yr Iddewon. Daeth Iddewon ifanc a oedd wedi dod adref o’r Fyddin at ei gilydd i dorri’r cyfarfodydd. Y 43 Group oedd eu henw arnynt eu hunain, ac nid oedd llawer o arweinwyr eu cymuned eu hunain yn hoffi’r peth o gwbl. Ni fu Hardman yn ymladd, ond safodd gyda hwy. Ato ef y dôi’r rhain am gyngor ac am gysur.[[so]]",
    "Yn 1958 adroddodd yr hanes i gyd mewn llyfr, gyda Cecily Goodman yn ei helpu â’r ysgrifennu. The Survivors oedd ei deitl.[[eh,jp]] Gweithiodd gwneuthurwyr The Relief of Belsen, ffilm o 2007, ohono.[[jp]]",
    "Bu yn Hendon nes iddo ymddeol yn 1982. Yna daliodd ati i ddysgu am yr Holocost.[[jp]] Cafodd yr MBE yn 1998. Flwyddyn cyn hynny, ac yntau’n bedair a phedwar ugain, recordiodd Lyn Smith ef ar gyfer yr Imperial War Museum, a siaradodd am y giât, a’r wraig ifanc, a’r sardîns.[[jp,pc,sv]]",
    "Pymtheg a phedwar ugain oed oedd ef pan fu farw ym mis Hydref 2008.[[jp]] Galwodd un o’r bobl y bu’n gofalu amdanynt yn y gwersyll ef yn ddiweddarach yn Feseia iddynt.[[jp]]",
    "## Y Cymoedd Wedyn",
    "Mae’r teuluoedd Iddewig bron i gyd wedi mynd o’r cymoedd erbyn hyn. Caeodd y pyllau, ac aeth y rhai ifanc i ffwrdd i’r coleg heb ddod yn ôl.[[ha,wa]] Yn 1957 y bu’r oedfa olaf yn Aberdâr.[[ab]] Roedd pedwar cant o Iddewon ym Merthyr yn 1919, a deugain yn 1959. Bu farw George Black, a elwid yn Iddew olaf Merthyr, yn 1999.[[ha]]",
    "Gadawsant rai enwau mawr i Gymru. O blith Iddewon Caerdydd y daeth y brodyr Abse, Dannie’r bardd, a Leo, a fu’n Aelod Seneddol dros Bont-y-pŵl.[[cite:lh-wa,g56-guardian-abse]]",
    "-> person-dannie-abse.html | Dannie Abse, y bardd o blith Iddewon Caerdydd",
    "Mae’r synagog ym Merthyr yn dal i sefyll. Prynodd y Foundation for Jewish Heritage hi yn 2019, i’w gwneud yn amgueddfa Iddewon Cymru.[[jt]] Aeth eraill o gwmpas â recordyddion a chofnodi atgofion deuddeg a thrigain o bobl, cyn iddi fynd yn rhy hwyr.[[ha]] Ac mae llais Leslie Hardman ei hun, yn sôn am byrth Belsen, yn cael ei gadw ymhlith trysorau Cymru, yng Nghasgliad y Werin.[[pc]]",
    "Roedd yn rhy ifanc i gofio Glyn-nedd pan adawodd. Roedd ei fam a’i dad wedi croesi Ewrop i gyrraedd yno, a deng mlynedd ar hugain yn ddiweddarach aeth yntau’n ôl ar ei thraws mewn lifrai Prydeinig, a seren ar ei gôt. Safodd wrth y beddau yn Belsen a dweud y weddi y mae teulu’n ei dweud dros ei feirw ei hun. Yna arhosodd am wythnosau, i helpu’r byw.[[jp,vo,sv]]",
])

STORY = dict(id="leslie-hardman-belsen", era="modern", art="book", mins=12, figs=FIGS, people=[], places=[],
  links=[("person-wynford-vaughan-thomas.html", "Wynford Vaughan-Thomas", "Wynford Vaughan-Thomas"),
         ("town-neath.html", "Neath", "Castell-nedd"), ("town-aberdare.html", "Aberdare", "Aberdâr")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Leslie Hardman was born at Glynneath in 1913, the son of Jewish parents from Poland and Russia. In April 1945 he was the first Jewish chaplain to go into Bergen-Belsen. He said the prayer for the dead over thousands of its people, and he stayed for weeks to help the living.",
  sumCy="Yng Nglyn-nedd yn 1913 y ganed Leslie Hardman, yn fab i Iddewon o Wlad Pwyl a Rwsia. Ym mis Ebrill 1945 ef oedd y caplan Iddewig cyntaf i fynd i mewn i Bergen-Belsen. Dywedodd weddi’r meirw dros filoedd o’i bobl, ac arhosodd am wythnosau i helpu’r byw.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"leslie-hardman-belsen": dict(cy_slug="leslie-hardman-belsen", picture="c:A rooftop view of Neath - geograph.org.uk - 1618067.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_B, "Leslie H. Hardman and Cecily Goodman", "The Survivors: The Story of the Belsen Remnant", "Vallentine Mitchell, London, 1958",
       "His own account, quoted here from the English Historical Review and the Jerusalem Post.", "Ei hanes ei hun, a ddyfynnir yma o’r English Historical Review a’r Jerusalem Post.", _EH),
      (_O, "Jonny Paul", "Obituary: Leslie Hardman dies at 95", "The Jerusalem Post, 16 October 2008",
       "His life.", "Ei fywyd.", _JP),
      (_O, "Imperial War Museums", "Leslie Hardman: entering Bergen-Belsen, 22 September 1997", "People’s Collection Wales",
       "His voice, to listen to.", "Ei lais, i wrando arno.", _PC),
      (_O, "United States Holocaust Memorial Museum", "Bergen-Belsen", "Holocaust Encyclopedia",
       "The history of the camp.", "Hanes y gwersyll.", _BE),
      (_O, "Michael Wallach", "How ‘Greeners’ Came to the Valley", "Jewish Chronicle Colour Magazine, 28 November 1975",
       "The Jewish people of the valleys.", "Iddewon y cymoedd.", _WA),
      (_O, "Martyn J. Griffiths", "The Jews of Neath", "Neath Antiquarian Society, 30 January 2022",
       "The families and the synagogue.", "Y teuluoedd a’r synagog.", _GR),
    ])}
