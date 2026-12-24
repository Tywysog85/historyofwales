"""Old Bill Williams, William Sherley Williams (1787-1849), mountain man of the American West: a long read
(story-old-bill-williams-mountain-man.html, /en/long-reads/old-bill-williams-mountain-man, /cy/erthyglau/old-bill-williams-mountain-man).

Read for this page (no Wikipedia): Alpheus H. Favour, Old Bill Williams, Mountain Man (University of North Carolina Press, 1936), whole book on
archive.org; Albert Pike, Prose Sketches and Poems (Boston, 1834), who travelled with him; George Ruxton, Life in the Far West (1849); the North
Carolina highway marker O-52; Sharlot Hall Museum, Prescott; the Harmony Mission marker (State Historical Society of Missouri, 1955); the William
Sherley Williams marker at Williams, Arizona; the town of Williams on the mountain's names; the Oklahoma Historical Society on John Joseph Mathews.
Birth: 3 January 1787, from the family Bible as Favour printed it (one website has 3 June). Death: 14 March 1849 in Favour and at Sharlot Hall; the
Arizona marker has 24 March. The Welsh line is Favour's note 2 to chapter II, from the family Bible and the Lewis family history.
Left out: a charge made against him after the winter of 1848, which Favour shows to have nothing behind it; gossip about drink; the horse raids.
The Oklahoma encyclopedia calls Mathews his grandson; the dates do not fit, so the page says descendant.
"""
from lrkit import PD, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-obw-")
_FAV = "https://archive.org/details/oldbillwilliamsm00favo"
_PIK = "https://archive.org/details/prosesketchespoe00pike"
_RUX = "https://www.gutenberg.org/ebooks/55093"
_NC = "https://www.dncr.nc.gov/blog/2024/01/19/old-bill-williams-o-52"
_SHA = "https://archives.sharlothallmuseum.org/articles/days-past-articles/1/how-arizona-got-on-the-map-part-10-a-mountain-a-river-and-a-town-old-bill-williams-american-frontiersman"
_HAR = "https://www.hmdb.org/m.asp?m=121349"
_MON = "https://www.hmdb.org/m.asp?m=26456"
_HOP = "https://experiencewilliams.com/?p=1178"
_OKH = "https://www.okhistory.org/publications/enc/entry?entry=MA037"
_MW = "https://www.measuringworth.com/datasets/exchangepound/"

FIGS = {
    "obw-mountain": fig("Bill Williams' Mountain (Boston Public Library).jpg", "Alexander Gardner, 1867–68", PD,
        "Bill Williams Mountain, Arizona, photographed by Alexander Gardner in 1867–68, fewer than twenty years after it was put on the map",
        "Mynydd Bill Williams, Arizona, mewn ffotograff gan Alexander Gardner yn 1867–68, lai nag ugain mlynedd ar ôl ei roi ar y map", 1500, 1006),
    "obw-dunes": fig("Alpenglow on Snowy Star Dune and Crestone Peaks (31601451293).jpg", "National Park Service, Patrick Myers", PD,
        "Snow on the Great Sand Dunes and the Sangre de Cristo mountains, Colorado, today a national park",
        "Eira ar y Twyni Tywod Mawr a mynyddoedd Sangre de Cristo, Colorado, sydd heddiw’n barc cenedlaethol", 4608, 3456),
}

CITES = dict([
    _src("fav", "Favour, Old Bill Williams, 1936", "Favour, Old Bill Williams, 1936", "Old Bill Williams, Mountain Man",
         "Alpheus H. Favour, University of North Carolina Press, 1936", "Alpheus H. Favour, Gwasg Prifysgol Gogledd Carolina, 1936",
         "The full life, from the family Bible, government papers and the men who knew him, with the Welsh family line in the notes.",
         "Yr hanes llawn, o Feibl y teulu, papurau’r llywodraeth a’r dynion a’i hadnabu, gyda’r llinach Gymreig yn y nodiadau.", _FAV),
    _src("pike", "Albert Pike, Prose Sketches, 1834", "Albert Pike, Prose Sketches, 1834", "Prose Sketches and Poems, Written in the Western Country",
         "Albert Pike, Boston, 1834", "Albert Pike, Boston, 1834",
         "The writer travelled with him in the autumn of 1832 and described him.", "Teithiodd yr awdur gydag ef yn hydref 1832 a’i ddisgrifio.", _PIK),
    _src("rux", "George Ruxton, Life in the Far West", "George Ruxton, Life in the Far West", "Life in the Far West",
         "George Frederick Ruxton, 1849", "George Frederick Ruxton, 1849",
         "How he rode, his rifle across his saddle.", "Sut y marchogai, a’i reiffl ar draws ei gyfrwy.", _RUX),
    _src("nc", "North Carolina highway marker O-52", "Arwydd hanes Gogledd Carolina O-52", "Old Bill Williams, O-52",
         "North Carolina Department of Natural and Cultural Resources", "Adran Adnoddau Naturiol a Diwylliannol Gogledd Carolina",
         "His birth in 1787 and his parents, both of Welsh descent.", "Ei eni yn 1787 a’i rieni, y ddau o dras Gymreig.", _NC),
    _src("sha", "Sharlot Hall Museum, Days Past", "Amgueddfa Sharlot Hall, Days Past", "A Mountain, a River and a Town: Old Bill Williams, American Frontiersman",
         "Sharlot Hall Museum, Prescott, Arizona", "Amgueddfa Sharlot Hall, Prescott, Arizona",
         "His birthday, his Osage wife and the name the Osage gave him.", "Dydd ei eni, ei wraig o blith yr Osage a’r enw a gafodd gan yr Osage.", _SHA),
    _src("har", "Harmony Mission marker, Missouri", "Arwydd Cenhadaeth Harmony, Missouri", "Harmony Mission",
         "State Historical Society of Missouri, 1955", "Cymdeithas Hanes Talaith Missouri, 1955",
         "The Wazhazhe, called Osage by the French; the mission of 1821 and the dictionary.", "Y Wazhazhe, a elwid yn Osage gan y Ffrancwyr; cenhadaeth 1821 a’r geiriadur.", _HAR),
    _src("mon", "Marker at Williams, Arizona", "Arwydd yn Williams, Arizona", "William Sherley Williams",
         "Monument at Williams, Arizona, 1980", "Cofeb yn Williams, Arizona, 1980",
         "The monument of 1980 and the Bill Williams Mountain Men.", "Cofeb 1980 a’r Bill Williams Mountain Men.", _MON),
    _src("hop", "Williams, Arizona, on its name", "Williams, Arizona, ar ei henw", "How Did Williams Get Its Name?",
         "The town of Williams, Arizona", "Tref Williams, Arizona",
         "The mountain’s Hopi name and the peoples who know it.", "Enw’r Hopi ar y mynydd a’r bobloedd sy’n ei adnabod.", _HOP),
    _src("okh", "Oklahoma Historical Society: Mathews", "Cymdeithas Hanes Oklahoma: Mathews", "Mathews, John Joseph",
         "The Encyclopedia of Oklahoma History and Culture", "The Encyclopedia of Oklahoma History and Culture",
         "The Osage historian who came of Bill Williams’s family.", "Hanesydd yr Osage a hanai o deulu Bill Williams.", _OKH),
    _src("mw", "MeasuringWorth: dollar and pound, 1825", "MeasuringWorth: y ddoler a’r bunt, 1825", "Exchange Rates Between the US Dollar and the British Pound",
         "MeasuringWorth", "MeasuringWorth",
         "The rate for 1825, 4.83 dollars to the pound.", "Cyfradd 1825, 4.83 doler i’r bunt.", _MW),
])

TITLE = "Old Bill Williams: Mountain Man of a Welsh Family"
TITLE_CY = "Old Bill Williams: Gŵr y Mynyddoedd o Deulu Cymreig"

P_EN = _own([
    "In the autumn of 1832 a young man from Boston, Albert Pike, rode out of Taos on to the plains with a party of trappers. One of them was forty-five years old, and Pike made sure that he would be remembered. He was six feet one, gaunt and red-headed, with a face beaten hard by the weather.[[pike,fav]]",
    "‘He is all muscle and sinew,’ Pike wrote. Nothing tired him, ‘not even running all day with six traps on his back’. He had no glory except in the woods. He was shrewd and original, and ‘far from illiterate’. He had been a preacher once.[[pike]]",
    "His name was William Sherley Williams. The mountains knew him as Old Bill. His father’s father was born in Wales, and so were men on his mother’s side.[[fav]] A mountain in Arizona, a river and a town have his name today.[[hop,sha]]",
    "|| Who | William Sherley Williams, ‘Old Bill’",
    "|| Born | 3 January 1787, Horse Creek, North Carolina",
    "|| Family | Welsh on both sides: Williams, Lewis and Musick",
    "|| Work | Preacher, interpreter, trapper and guide",
    "|| Died | 14 March 1849, in the mountains of the upper Rio Grande",
    "|| Named after him | Bill Williams Mountain, the Bill Williams River and the town of Williams, Arizona",
    "## A Boy Called George",
    "The family kept its history in a Bible. A great-grandson of Bill’s parents still had it in Missouri in the 1930s, when Alpheus Favour, a lawyer in Arizona, was writing the life of Old Bill.[[fav]]",
    "On the father’s side it was short. Joseph Williams of North Carolina was the son of John Williams, who was born in Wales.[[fav]]",
    "On the mother’s side there was more. John Lewis was born in Wales and lived for a time in Denbighshire. In 1675 he crossed the Atlantic with the Mostyn family and settled in Hanover County, Virginia. His son David lived to be ninety-three, and died after chopping down a tree.[[fav]]",
    "Then there was a foundling. He was picked up in Wales as a small child, and he knew nothing about his people, only that his name was George. He was a very smart boy, the family remembered, ‘and extremely fond of music, so they called him George Musick’. He stood for King Charles in the Civil War, and when Cromwell came to power he left for Virginia.[[fav]]",
    "A Musick married a Lewis. Their daughter Sarah was Bill’s mother.[[fav]] So the blood of the Cymry (the Welsh) came down to him from three sides, and one of the three had been named for a love of music.",
    "Joseph Williams fought for seven years in the American War of Independence, and was wounded. He and Sarah Musick were married about 1777, while the war was still on. She named a daughter Mary after Mary, Queen of Scots, and another Arabella after Arabella Stuart. William was the fourth of nine children. He was born on Horse Creek, in the mountains of North Carolina, on 3 January 1787.[[fav,nc]] He had red hair.[[fav,sha]]",
    "## Across the Mississippi",
    "In July 1794 Joseph and Sarah sold the farm, said goodbye to everybody, and joined the great movement west with four small boys. They came to the Mississippi that autumn or early the next spring. The far bank belonged to Spain. St Louis was a village of fewer than a thousand people, and most of them spoke French.[[fav]]",
    "One Welshman was there before them. John Evans of Waunfawr had walked to St Louis to look for the people of Prince Madog. He went up the Missouri in 1795, and he was back in St Louis in July 1797, with the river on his map.[[cite:f25a-ilm-jevans,f25a-dwb-jevans]] Bill was ten that summer. The Williams farm was twelve miles off.[[fav]]",
    "-> person-john-evans-waunfawr.html | John Evans of Waunfawr, who went up the Missouri",
    "They had 680 acres on the south bank of the Missouri, beside the road that led to the west, and a house of logs. Sarah knew her Bible, and she taught it to her children. By law everybody in Spanish country had to be Catholic. But a Baptist preacher, John Clark, used to slip across the river in secret to hold his meetings, and the lieutenant governor, Zenon Trudeau, was a kind man. He would wait until Clark’s visit was nearly over, and then send word that he must be gone in three days.[[fav]]",
    "The Osage lived up the river, and they came and went past the farm. Bill played with their children. He learned to use a bow, and he learned to speak as they did.[[fav]]",
    "## Parson Williams",
    "In 1804 the American flag went up over St Louis. Bill was seventeen, and it was now lawful to preach. He left home and rode from farm to farm, a Baptist preacher with no chapel and no wage except his dinner.[[fav]]",
    "He told the joke himself afterwards. He was so well known on his round, he said, that the very chickens would see him and call out: ‘Here comes Parson Williams! One of us must be ready for dinner.’[[fav]]",
    "After some years of this he went to the Osage as a missionary. They were a tall people, and their own name for themselves was Wazhazhe.[[fav,har]] They had a faith of their own, and they kept to it. His mother said that before long he was two-thirds Osage, and the Osage were only a very small part Christian.[[fav]]",
    "They called him Pah-hah-soo-gee-ah, the Red-headed Shooter.[[fav,sha]] It is said that they had songs about him.[[fav]]",
    "About 1813 he married a young woman of the Big Hill band of the Great Osage, by the custom of her people. Her name was Wind Blossom, and he called her Naomi. They had two daughters, Mary and Sarah. Mary was born in September 1814, with red hair like her father’s.[[fav,sha]] It was a marriage of real affection.[[fav]] She died young.[[sha]]",
    "## Two Thousand Words",
    "He made his living by languages. In 1817 he was interpreter at Fort Osage, the government’s trading post on the Missouri. By 1821 he was at another post, at Marais des Cygnes, and was thought to be the best interpreter of Osage and English there was.[[fav]]",
    "That year missionaries came from the east and built a village called Harmony, with a school. They could not speak to the people they had come to teach. Williams helped them to put together a dictionary of about two thousand words, and to turn hymns and parts of the Bible into Osage. It was printed.[[fav,har]] Cymraeg (Welsh) had had its whole Bible since 1588, from the hand of Bishop William Morgan.[[cite:tu-1588-nlw]]",
    "He knew his neighbours too. Once the minister said that he would preach on Jonah and the whale. Williams advised him not to. The minister insisted, and so Williams translated it, every word. An old Osage chief stood up at the end. ‘We have heard several of the white people talk and lie,’ he said; ‘we know they will lie, but that is the biggest lie we ever heard.’ Then he wrapped his blanket round him and went out.[[fav]]",
    "In 1824 a group of Osage men led by Mad Buffalo were to be tried for their lives, after a killing on the Blue River. By Osage law a death in battle had to be answered with another. Williams was the interpreter when they gave themselves up, in peace. He went to see them in prison, and helped to prepare their defence. In March 1825 President John Quincy Adams pardoned them.[[fav]]",
    "That June the Osage signed away the last of their lands in Missouri and Arkansas, for very little.[[fav]] The country that Bill Williams had grown up beside was closing.",
    "## The Road to Santa Fe",
    "In the same summer the government sent out surveyors to mark a road from Missouri to Santa Fe, in Mexico. Williams went as interpreter. On 10 August 1825, at Council Grove, the Osage agreed to let the road go through, and his name is on the treaty: ‘W. S. Williams, interpreter’.[[fav]]",
    "The party reached Taos on 30 November. The surveyors had measured 747 miles from Fort Osage. Williams was paid about £27 (a hundred and thirty-two dollars and sixty-seven cents).[[fav,mw]] He was thirty-eight, and he had seen the mountains. He did not go back to live among the farms.",
    "He became a trapper of beaver, and he was so good at it that he signed his name ‘Bill Williams, Master Trapper’.[[fav,sha]] Often he went alone, for months, and nobody knew where. He spoke several of the languages of the mountains. When he aimed his rifle it swayed about in what he called a double wobble, and it hit the mark just the same.[[fav,sha]]",
    "He did once try to settle down. He opened a shop in Taos, and the women of the town came in and argued with him about the price of calico. One day he had had enough. He carried all his cloth out into the street, took hold of the ends, and threw the bolts as far as they would go. They could have it for nothing, he said. That was the end of the shop.[[fav]]",
    "On the plains with Pike he brought down an antelope, and it was shared among the whole hungry camp.[[pike]] George Ruxton, an English traveller, described how he rode: always in front, bent over his saddle, a long rifle across it, and ‘his keen gray eyes peering from under the slouched brim’ of his hat.[[rux]]",
    "He wrote, too. He put down on paper what he knew of the Apache, the Navajo and the Pueblo peoples, among whom he had lived. The trapper Bill Hamilton had charge of the manuscript, and it was lost when a building burned down in 1872.[[fav]] An early history of the peoples of the south-west, by a man who spoke with them, went in that fire.",
    "## Will",
    "About 1841 he went home. It was a long time since he had been there. His brother John did not know him until he pulled off his buckskin shirt and pointed to the initials tattooed on his arm, which had been put there when they were boys. He would not sleep in a bed. He rolled himself in his blankets outside, in the snow.[[fav]]",
    "His mother was eighty-six, and lived with his sister Arabella. She had never lost faith in him. To everybody else he was Wild Bill or Old Bill, but she called him Will. He came in at the door in his buckskins, with his long hair and his beard, and she ran to him.[[fav]]",
    "He held her off, and spoke, and the words came out in one of the languages of the mountains. It was easier to him now than English. He stayed for a while. Then he went back to the west, and they never saw him again.[[fav]]",
    "## The Snow",
    "In the autumn of 1848 John Charles Frémont set out to find a way for a railway over the Rocky Mountains, and to find it in winter, to prove that trains could run all the year. The snow came early. One guide, Dick Wootton, looked at the mountains and turned back. ‘There is too much snow ahead for me,’ he said.[[fav]]",
    "Old Bill was at Pueblo, on the Arkansas River. He was sixty-one. He had been wounded that summer, when he rode with the army against the Utes and the Apache. He had lived among the Utes, and now he could not go back to them.[[fav,sha]] He hesitated over Frémont’s plan. But few men knew the mountains as he did, and in the end he said that he would go.[[fav]]",
    "They crossed the Sangre de Cristo mountains at the beginning of December, and came down by the great sand hills into the valley of the Rio Grande. The thermometer fell to seventeen below zero Fahrenheit.[[fav]]",
    "!! obw-dunes",
    "Now Williams told Frémont to go round. There was a good trail to the south, below the San Juan Mountains. Frémont wanted to go straight on. He put another man in front.[[fav]] An army man at Taos saw Old Bill’s notebook afterwards, and in it he had written: ‘I wanted to go one way and Fremont will go another, and right here our troubles will commence.’[[fav]]",
    "They did. On 17 December they were stuck in the snow at twelve thousand feet, and the mules were dying. On Christmas Day Frémont sent four men for help, and Old Bill was one. It was a hundred and sixty miles to the settlements. They had a blanket each, some frozen meat, a pound of sugar and a few candles. One of them, Henry King, died on the way.[[fav]] Of the thirty-two men who had been in those mountains, eleven never came out.[[fav]]",
    "Frémont put the blame on his guide. The men of the mountains did not. Antoine Leroux, a famous guide himself, said that Williams’s knowledge of that country was perfect. Dick Wootton had sat with him at a hundred camp fires. Williams knew every pass, he said, and if Frémont had taken his advice ‘he would never have run into the death trap’.[[fav]]",
    "## The Fourteenth of March",
    "There was still baggage up in the snow: instruments, drawings, a doctor’s collections. In the spring Old Bill went back for them with Dr Benjamin Kern and some Mexican helpers.[[fav]]",
    "They did not know what had happened lower down. On 12 March a troop of soldiers under Lieutenant Whittlesey had come upon a camp of Utes. The leading men came out to meet them and to ask what they wanted. ‘I came to fight,’ said the lieutenant. His soldiers killed ten people and destroyed most of the food and goods of a village of more than fifty lodges.[[fav]]",
    "Some of the Utes who got away came on Williams and Kern in the mountains, and shot them both. They did no harm to the Mexicans. That was on 14 March 1849. The Utes told the government’s agent plainly how they saw it: their own people had been killed first, and the account was now balanced.[[fav]]",
    "They had not known who he was. When they found out, it is said, they buried him with the honours of a chief.[[fav]]",
    "## On the Map",
    "In 1851 the army made a map of the south-west, and it gives its source for the upper Rio Grande: ‘from a map by Old Bill Williams’.[[fav]] In the same year it sent Captain Sitgreaves to explore northern Arizona. Two of his party had known Old Bill. One was Antoine Leroux, who had met him in those parts in 1837, all alone, beside a stream. The other was Richard Kern, the dead doctor’s brother, and he drew the map. On it he wrote ‘Bill Williams Mt.’ and ‘Bill Williams Fork’.[[fav]]",
    "!! obw-mountain",
    "The mountain had a name before. To the Hopi it is Tusaq’tsomo, the Grassy Hill, and it stands on the edge of their old lands. The Havasupai, the Hualapai and the Yavapai know it too.[[hop]] The town of Williams grew up below it, on the road to the Grand Canyon.[[hop]] In 1980 a monument to the old trapper was put up there. Since 1954 a company of riders in buckskin and fur has kept his name, the Bill Williams Mountain Men.[[mon]]",
    "He has a better memorial among the Osage. John Joseph Mathews, who was descended from Bill Williams and his Osage wife, was born at Pawhuska in Oklahoma. He wrote the great history of his nation, The Osages, which came out in 1961.[[okh]]",
    "So the red-headed preacher’s family did in the end write down the history of the people he had lived among. The manuscript that burned had an heir. And at the beginning of it all is a small boy in Wales with no parents and only half a name, who was so fond of music that they called him after it.",
])

P_CY = _own([
    "Yn hydref 1832 marchogodd gŵr ifanc o Boston, Albert Pike, allan o Taos i’r gwastadeddau gyda chwmni o drapwyr. Roedd un ohonynt yn bump a deugain oed, a gofalodd Pike y câi ei gofio. Safai chwe throedfedd ac un fodfedd, yn denau a’i wallt yn goch, a’i wyneb wedi’i galedu gan y tywydd.[[pike,fav]]",
    "Cyhyrau a gewynnau oedd i gyd, ysgrifennodd Pike. Ni flinai dim ef, dim hyd yn oed rhedeg drwy’r dydd a chwe thrap ar ei gefn. Nid oedd gogoniant iddo ond yn y coed. Gŵr craff a gwreiddiol oedd, ac ymhell o fod yn anllythrennog. Bu’n bregethwr unwaith.[[pike]]",
    "William Sherley Williams oedd ei enw. Fel Old Bill yr adwaenai’r mynyddoedd ef. Yng Nghymru y ganed tad ei dad, a dynion ar ochr ei fam hefyd.[[fav]] Mae ei enw heddiw ar fynydd yn Arizona, ar afon ac ar dref.[[hop,sha]]",
    "|| Pwy | William Sherley Williams, ‘Old Bill’",
    "|| Ganed | 3 Ionawr 1787, Horse Creek, Gogledd Carolina",
    "|| Teulu | Cymry ar y ddwy ochr: Williams, Lewis a Musick",
    "|| Gwaith | Pregethwr, cyfieithydd, trapiwr a thywysydd",
    "|| Bu farw | 14 Mawrth 1849, ym mynyddoedd y Rio Grande uchaf",
    "|| Enwyd ar ei ôl | Mynydd Bill Williams, Afon Bill Williams a thref Williams, Arizona",
    "## Bachgen o’r Enw George",
    "Mewn Beibl y cadwai’r teulu ei hanes. Roedd yn dal ym meddiant gor-ŵyr i rieni Bill ym Missouri yn y 1930au, pan oedd Alpheus Favour, cyfreithiwr yn Arizona, yn ysgrifennu bywyd Old Bill.[[fav]]",
    "Ar ochr y tad roedd yn fyr. Mab oedd Joseph Williams o Ogledd Carolina i John Williams, a aned yng Nghymru.[[fav]]",
    "Ar ochr y fam roedd mwy. Yng Nghymru y ganed John Lewis, a bu’n byw am gyfnod yn Sir Ddinbych. Yn 1675 croesodd yr Iwerydd gyda theulu Mostyn ac ymsefydlu yn Hanover County, Virginia. Bu ei fab David fyw nes ei fod yn dair ar ddeg a phedwar ugain, a bu farw ar ôl torri coeden i lawr.[[fav]]",
    "Wedyn roedd plentyn a gafwyd heb deulu. Codwyd ef yng Nghymru yn blentyn bach, ac ni wyddai ddim am ei bobl, dim ond mai George oedd ei enw. Bachgen craff iawn ydoedd, cofiai’r teulu, ac mor hoff o gerddoriaeth nes iddynt ei alw’n George Musick. Safodd dros y Brenin Siarl yn y Rhyfel Cartref, a phan ddaeth Cromwell i rym gadawodd am Virginia.[[fav]]",
    "Priododd un o deulu Musick ag un o deulu Lewis. Eu merch Sarah oedd mam Bill.[[fav]] Felly daeth gwaed y Cymry i lawr iddo o dair ochr, a chawsai un o’r tair ei henw o gariad at gerddoriaeth.",
    "Ymladdodd Joseph Williams am saith mlynedd yn Rhyfel Annibyniaeth America, ac fe’i clwyfwyd. Priodwyd ef a Sarah Musick tua 1777, a’r rhyfel heb orffen. Enwodd hi un ferch yn Mary ar ôl Mari, Brenhines yr Alban, ac un arall yn Arabella ar ôl Arabella Stuart. William oedd y pedwerydd o naw o blant. Fe’i ganed ar lan Horse Creek, ym mynyddoedd Gogledd Carolina, ar 3 Ionawr 1787.[[fav,nc]] Gwallt coch oedd ganddo.[[fav,sha]]",
    "## Dros y Mississippi",
    "Ym mis Gorffennaf 1794 gwerthodd Joseph a Sarah y fferm, ffarwelio â phawb, ac ymuno â’r symud mawr tua’r gorllewin gyda phedwar o fechgyn bach. Daethant at y Mississippi yr hydref hwnnw neu’n gynnar y gwanwyn wedyn. Sbaen oedd biau’r lan bellaf. Pentref o lai na mil o bobl oedd St Louis, a Ffrangeg a siaradai’r rhan fwyaf ohonynt.[[fav]]",
    "Roedd un Cymro yno o’u blaen. Roedd John Evans o’r Waunfawr wedi cerdded i St Louis i chwilio am bobl y Tywysog Madog. Aeth i fyny’r Missouri yn 1795, ac roedd yn ôl yn St Louis ym mis Gorffennaf 1797, a’r afon ar ei fap.[[cite:f25a-ilm-jevans,f25a-dwb-jevans]] Deg oed oedd Bill yr haf hwnnw. Deuddeng milltir i ffwrdd yr oedd fferm y teulu Williams.[[fav]]",
    "-> person-john-evans-waunfawr.html | John Evans o’r Waunfawr, a aeth i fyny’r Missouri",
    "Roedd ganddynt 680 o erwau ar lan ddeheuol y Missouri, wrth y ffordd a arweiniai i’r gorllewin, a thŷ o foncyffion. Gwyddai Sarah ei Beibl, a dysgodd ef i’w phlant. Yn ôl y gyfraith roedd yn rhaid i bawb ar dir Sbaen fod yn Gatholig. Ond byddai pregethwr gyda’r Bedyddwyr, John Clark, yn llithro’n ddirgel dros yr afon i gynnal ei gyfarfodydd, a gŵr caredig oedd y dirprwy lywodraethwr, Zenon Trudeau. Arhosai nes bod ymweliad Clark bron ar ben, ac yna anfon gair fod yn rhaid iddo fynd o fewn tridiau.[[fav]]",
    "I fyny’r afon roedd yr Osage yn byw, a deuent ac aent heibio i’r fferm. Chwaraeai Bill gyda’u plant. Dysgodd drin bwa, a dysgodd siarad fel hwythau.[[fav]]",
    "## Y Parson Williams",
    "Yn 1804 codwyd baner America uwchben St Louis. Roedd Bill yn ddwy ar bymtheg, ac roedd pregethu’n gyfreithlon bellach. Gadawodd ei gartref a marchogaeth o fferm i fferm, yn bregethwr gyda’r Bedyddwyr heb gapel na chyflog heblaw ei ginio.[[fav]]",
    "Ef ei hun a adroddai’r jôc wedyn. Roedd mor adnabyddus ar ei gylch, meddai, nes bod yr ieir eu hunain yn ei weld ac yn galw: dyma’r Parson Williams yn dod, rhaid i un ohonom fod yn barod at ginio.[[fav]]",
    "Ar ôl rhai blynyddoedd o hyn aeth at yr Osage yn genhadwr. Pobl dal oeddent, a Wazhazhe oedd eu henw hwy arnynt eu hunain.[[fav,har]] Roedd ganddynt eu ffydd eu hunain, a glynasant wrthi. Dywedai ei fam ei fod cyn hir yn ddwy ran o dair yn Osage, ac nad oedd yr Osage ond yn rhan fach iawn yn Gristnogion.[[fav]]",
    "Galwent ef yn Pah-hah-soo-gee-ah, y Saethwr Pengoch.[[fav,sha]] Dywedir bod ganddynt ganeuon amdano.[[fav]]",
    "Tua 1813 priododd ferch ifanc o fand Big Hill yr Osage Mawr, yn ôl arfer ei phobl hi. Wind Blossom oedd ei henw, a Naomi y galwai ef hi. Cawsant ddwy ferch, Mary a Sarah. Ganed Mary ym mis Medi 1814, a’i gwallt yn goch fel gwallt ei thad.[[fav,sha]] Priodas o wir serch oedd hi.[[fav]] Bu hi farw’n ifanc.[[sha]]",
    "## Dwy Fil o Eiriau",
    "Wrth ieithoedd yr enillai ei fywoliaeth. Yn 1817 ef oedd y cyfieithydd yn Fort Osage, gorsaf fasnachu’r llywodraeth ar y Missouri. Erbyn 1821 roedd mewn gorsaf arall, ym Marais des Cygnes, a’r farn oedd mai ef oedd y cyfieithydd gorau ar Osage a Saesneg a gaed.[[fav]]",
    "Y flwyddyn honno daeth cenhadon o’r dwyrain a chodi pentref o’r enw Harmony, ac ysgol ynddo. Ni fedrent siarad â’r bobl y daethant i’w dysgu. Helpodd Williams hwy i lunio geiriadur o ryw ddwy fil o eiriau, ac i droi emynau a rhannau o’r Beibl i iaith yr Osage. Fe’i hargraffwyd.[[fav,har]] Er 1588 bu gan y Gymraeg ei Beibl cyfan hithau, o law’r Esgob William Morgan.[[cite:tu-1588-nlw]]",
    "Adwaenai ei gymdogion hefyd. Un tro dywedodd y gweinidog y byddai’n pregethu ar Jona a’r morfil. Cynghorodd Williams ef i beidio. Mynnodd y gweinidog, ac felly cyfieithodd Williams y cyfan, bob gair. Ar y diwedd cododd hen bennaeth o’r Osage ar ei draed. Clywsent sawl un o’r bobl wynion yn siarad ac yn dweud celwydd, meddai, a gwyddent mai dweud celwydd a wnaent, ond dyna’r celwydd mwyaf a glywsent erioed. Yna lapiodd ei flanced amdano a mynd allan.[[fav]]",
    "Yn 1824 roedd criw o ddynion yr Osage dan arweiniad Mad Buffalo i sefyll eu prawf am eu bywydau, ar ôl lladd ar lan Afon Blue. Yn ôl cyfraith yr Osage roedd yn rhaid ateb marwolaeth mewn brwydr â marwolaeth arall. Williams oedd y cyfieithydd pan ildiasant, mewn heddwch. Aeth i’w gweld yn y carchar, a helpu i baratoi eu hamddiffyniad. Ym mis Mawrth 1825 rhoddodd yr Arlywydd John Quincy Adams bardwn iddynt.[[fav]]",
    "Y mis Mehefin hwnnw llofnododd yr Osage y gweddill o’u tiroedd ym Missouri ac Arkansas i ffwrdd, am ychydig iawn.[[fav]] Roedd y wlad y magwyd Bill Williams wrth ei hymyl yn cau.",
    "## Y Ffordd i Santa Fe",
    "Yr un haf anfonodd y llywodraeth fesurwyr allan i nodi ffordd o Missouri i Santa Fe, ym Mecsico. Aeth Williams yn gyfieithydd. Ar 10 Awst 1825, yn Council Grove, cytunodd yr Osage i adael i’r ffordd fynd drwodd, ac mae ei enw ar y cytundeb: ‘W. S. Williams, interpreter’.[[fav]]",
    "Cyrhaeddodd y cwmni Taos ar 30 Tachwedd. Roedd y mesurwyr wedi mesur 747 o filltiroedd o Fort Osage. Talwyd tua £27 (cant tri deg dau o ddoleri a chwe deg saith sent) i Williams.[[fav,mw]] Roedd yn ddeunaw ar hugain oed, ac roedd wedi gweld y mynyddoedd. Nid aeth yn ôl i fyw ymysg y ffermydd.",
    "Daeth yn drapiwr afancod, ac roedd mor dda wrth y gwaith nes ei fod yn llofnodi ei enw ‘Bill Williams, Master Trapper’, Bill Williams, y Prif Drapiwr.[[fav,sha]] Yn aml âi ar ei ben ei hun, am fisoedd, ac ni wyddai neb i ble. Siaradai sawl un o ieithoedd y mynyddoedd. Pan anelai ei reiffl siglai’r gwn yn ôl ac ymlaen, siglad dwbl yn ei eiriau ef, a tharo’r nod yr un fath.[[fav,sha]]",
    "Ceisiodd ymsefydlu unwaith. Agorodd siop yn Taos, a deuai gwragedd y dref i mewn a dadlau ag ef am bris calico. Un diwrnod roedd wedi cael digon. Cariodd ei frethyn i gyd allan i’r stryd, gafael yn y pennau, a thaflu’r rholiau mor bell ag yr aent. Caent ef am ddim, meddai. Dyna ddiwedd y siop.[[fav]]",
    "Ar y gwastadeddau gyda Pike saethodd antelop, ac fe’i rhannwyd rhwng yr holl wersyll newynog.[[pike]] Disgrifiodd George Ruxton, teithiwr o Loegr, sut y marchogai: bob amser ar y blaen, yn ei blyg dros ei gyfrwy, a reiffl hir ar ei draws, a’i lygaid llwyd craff yn syllu o dan gantel llipa ei het.[[rux]]",
    "Ysgrifennai hefyd. Rhoddodd ar bapur yr hyn a wyddai am bobloedd yr Apache, y Navajo a’r Pueblo, y bu’n byw yn eu plith. Yng ngofal y trapiwr Bill Hamilton yr oedd y llawysgrif, ac fe’i collwyd pan losgodd adeilad yn 1872.[[fav]] Yn y tân hwnnw yr aeth hanes cynnar o bobloedd y de-orllewin, gan ddyn a siaradai â hwy.",
    "## Will",
    "Tua 1841 aeth adref. Roedd amser maith er pan fu yno. Ni wyddai ei frawd John pwy ydoedd nes iddo dynnu ei grys croen carw a dangos y llythrennau a datŵiwyd ar ei fraich, a roddwyd yno pan oeddent yn fechgyn. Ni fynnai gysgu mewn gwely. Rholiai ei hun yn ei flancedi y tu allan, yn yr eira.[[fav]]",
    "Roedd ei fam yn chwech a phedwar ugain, ac yn byw gyda’i chwaer Arabella. Ni chollodd ei ffydd ynddo erioed. Wild Bill neu Old Bill oedd ef i bawb arall, ond Will y galwai hi ef. Daeth i mewn drwy’r drws yn ei ddillad croen carw, â’i wallt hir a’i farf, a rhedodd hithau ato.[[fav]]",
    "Daliodd hi draw, a siarad, a daeth y geiriau allan yn un o ieithoedd y mynyddoedd. Roedd yn haws iddo bellach na Saesneg. Arhosodd am ychydig. Yna aeth yn ôl i’r gorllewin, ac ni welsant ef byth eto.[[fav]]",
    "## Yr Eira",
    "Yn hydref 1848 cychwynnodd John Charles Frémont i chwilio am ffordd i reilffordd dros y Mynyddoedd Creigiog, a hynny yn y gaeaf, i brofi y gallai trenau redeg drwy’r flwyddyn. Daeth yr eira’n gynnar. Edrychodd un tywysydd, Dick Wootton, ar y mynyddoedd a throi’n ôl. Roedd gormod o eira o’i flaen iddo ef, meddai.[[fav]]",
    "Yn Pueblo, ar lan Afon Arkansas, yr oedd Old Bill. Roedd yn un a thrigain oed. Cawsai ei glwyfo yr haf hwnnw, wrth farchogaeth gyda’r fyddin yn erbyn yr Ute a’r Apache. Bu’n byw ymhlith yr Ute, ac yn awr ni allai fynd yn ôl atynt.[[fav,sha]] Petrusodd ynghylch cynllun Frémont. Ond ychydig a adwaenai’r mynyddoedd fel ef, ac yn y diwedd dywedodd yr âi.[[fav]]",
    "Croesasant fynyddoedd Sangre de Cristo ddechrau Rhagfyr, a dod i lawr heibio i’r bryniau tywod mawr i ddyffryn y Rio Grande. Disgynnodd y thermomedr i ddwy ar bymtheg o raddau Fahrenheit o dan sero.[[fav]]",
    "!! obw-dunes",
    "Yn awr dywedodd Williams wrth Frémont am fynd o amgylch. Roedd llwybr da i’r de, islaw Mynyddoedd San Juan. Mynnai Frémont fynd yn syth ymlaen. Rhoddodd ddyn arall ar y blaen.[[fav]] Gwelodd un o ddynion y fyddin yn Taos lyfr nodiadau Old Bill wedyn, ac ynddo roedd wedi ysgrifennu ei fod ef am fynd un ffordd ac y byddai Fremont yn mynd ffordd arall, ac mai yn y fan honno y dechreuai eu trafferthion.[[fav]]",
    "Felly y bu. Ar 17 Rhagfyr roeddent yn sownd yn yr eira ddeuddeng mil o droedfeddi i fyny, a’r mulod yn marw. Ddydd Nadolig anfonodd Frémont bedwar dyn am gymorth, ac Old Bill yn un ohonynt. Roedd cant a thrigain o filltiroedd i’r trefi agosaf. Roedd ganddynt flanced yr un, ychydig gig wedi rhewi, pwys o siwgr ac ychydig ganhwyllau. Bu farw un ohonynt, Henry King, ar y ffordd.[[fav]] O’r deuddeg ar hugain o ddynion a fu yn y mynyddoedd hynny, ni ddaeth un ar ddeg allan byth.[[fav]]",
    "Rhoddodd Frémont y bai ar ei dywysydd. Nid felly gwŷr y mynyddoedd. Dywedodd Antoine Leroux, tywysydd enwog ei hun, fod gwybodaeth Williams o’r wlad honno’n berffaith. Bu Dick Wootton yn eistedd gydag ef wrth gant o danau gwersyll. Adwaenai Williams bob bwlch, meddai, a phe bai Frémont wedi derbyn ei gyngor ni fuasai byth wedi rhedeg i’r fagl angau honno.[[fav]]",
    "## Y Pedwerydd ar Ddeg o Fawrth",
    "Roedd offer yn dal i fyny yn yr eira: offerynnau, lluniau, casgliadau meddyg. Yn y gwanwyn aeth Old Bill yn ôl i’w nôl gyda Dr Benjamin Kern a rhai cynorthwywyr o Fecsico.[[fav]]",
    "Ni wyddent beth a ddigwyddasai’n is i lawr. Ar 12 Mawrth roedd mintai o filwyr dan yr Is-gapten Whittlesey wedi dod ar draws gwersyll o’r Ute. Daeth y prif ddynion allan i’w cyfarfod ac i ofyn beth a geisient. Dod i ymladd a wnaeth, meddai’r is-gapten. Lladdodd ei filwyr ddeg o bobl a dinistrio’r rhan fwyaf o fwyd ac eiddo pentref o fwy na hanner cant o bebyll.[[fav]]",
    "Daeth rhai o’r Ute a ddihangodd ar draws Williams a Kern yn y mynyddoedd, a saethu’r ddau. Ni wnaethant ddim niwed i’r Mecsicaniaid. Ar 14 Mawrth 1849 y bu hynny. Dywedodd yr Ute yn blaen wrth swyddog y llywodraeth sut y gwelent hwy’r peth: eu pobl hwy a laddwyd gyntaf, ac roedd y cyfrif bellach yn wastad.[[fav]]",
    "Ni wyddent pwy ydoedd. Pan gawsant wybod, meddir, claddasant ef ag anrhydedd pennaeth.[[fav]]",
    "## Ar y Map",
    "Yn 1851 gwnaeth y fyddin fap o’r de-orllewin, ac mae’n enwi ei ffynhonnell ar gyfer y Rio Grande uchaf: map gan Old Bill Williams.[[fav]] Yr un flwyddyn anfonodd y Capten Sitgreaves i archwilio gogledd Arizona. Roedd dau o’i gwmni wedi adnabod Old Bill. Antoine Leroux oedd un, a’i cyfarfu yn y parthau hynny yn 1837, ar ei ben ei hun, wrth ymyl nant. Richard Kern, brawd y meddyg a laddwyd, oedd y llall, ac ef a luniodd y map. Arno ysgrifennodd ‘Bill Williams Mt.’ a ‘Bill Williams Fork’.[[fav]]",
    "!! obw-mountain",
    "Roedd gan y mynydd enw o’r blaen. Tusaq’tsomo, y Bryn Glaswelltog, ydyw i’r Hopi, a saif ar ymyl eu hen diroedd. Mae’r Havasupai, yr Hualapai a’r Yavapai yn ei adnabod hefyd.[[hop]] Tyfodd tref Williams oddi tano, ar y ffordd i’r Grand Canyon.[[hop]] Yn 1980 codwyd cofeb i’r hen drapiwr yno. Er 1954 mae cwmni o farchogion mewn croen carw a ffwr wedi cadw ei enw, y Bill Williams Mountain Men.[[mon]]",
    "Mae iddo gofeb well ymhlith yr Osage. Yn Pawhuska, Oklahoma, y ganed John Joseph Mathews, a oedd yn ddisgynnydd i Bill Williams a’i wraig o blith yr Osage. Ysgrifennodd hanes mawr ei genedl, The Osages, a ddaeth allan yn 1961.[[okh]]",
    "Felly fe ysgrifennodd teulu’r pregethwr pengoch, yn y diwedd, hanes y bobl y bu’n byw yn eu plith. Roedd etifedd i’r llawysgrif a losgwyd. Ac yn nechrau’r cwbl mae bachgen bach yng Nghymru, heb rieni a chanddo ddim ond hanner enw, a oedd mor hoff o gerddoriaeth nes iddynt ei enwi ar ei hôl.",
])

STORY = dict(id="old-bill-williams-mountain-man", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("person-john-evans-waunfawr.html", "John Evans of Waunfawr", "John Evans o’r Waunfawr"), ("story-madog.html", "Prince Madog", "Y Tywysog Madog")],
  en=TITLE, cy=TITLE_CY,
  sumEn="William Sherley Williams came of Welsh families on both sides. He was a preacher whom the chickens knew by name, a son-in-law of the Osage, and a trapper who signed himself Master Trapper. A mountain, a river and a town in Arizona are named after him.",
  sumCy="O deuluoedd Cymreig ar y ddwy ochr yr hanai William Sherley Williams. Pregethwr a adwaenid gan yr ieir oedd ef, mab-yng-nghyfraith i’r Osage, a thrapiwr a’i galwai ei hun yn Brif Drapiwr. Mae mynydd, afon a thref yn Arizona wedi’u henwi ar ei ôl.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"old-bill-williams-mountain-man": dict(cy_slug="old-bill-williams-mountain-man", picture="c:Bill Williams' Mountain (Boston Public Library).jpg",
    related=["madog"], subjects=["modern", "overseas"], dwb=[],
    refs=[
      (_B, "Alpheus H. Favour", "Old Bill Williams, Mountain Man", "University of North Carolina Press, Chapel Hill, 1936",
       "The full life, with the Welsh family line.", "Yr hanes llawn, gyda’r llinach Gymreig.", _FAV),
      (_B, "Albert Pike", "Prose Sketches and Poems, Written in the Western Country", "Boston, 1834",
       "By a man who travelled with him.", "Gan ddyn a deithiodd gydag ef.", _PIK),
      (_B, "George Frederick Ruxton", "Life in the Far West", "1849",
       "How he looked on the trail.", "Sut yr edrychai ar y daith.", _RUX),
      (_O, "North Carolina Department of Natural and Cultural Resources", "Old Bill Williams, O-52", "highway marker",
       "His birthplace and his Welsh parents.", "Man ei eni a’i rieni o dras Gymreig.", _NC),
      (_O, "Sharlot Hall Museum", "Old Bill Williams, American Frontiersman", "Days Past, Prescott, Arizona",
       "His life and the names on the map.", "Ei fywyd a’r enwau ar y map.", _SHA),
      (_O, "State Historical Society of Missouri", "Harmony Mission", "marker, 1955",
       "The Osage country, the mission and the dictionary.", "Gwlad yr Osage, y genhadaeth a’r geiriadur.", _HAR),
      (_O, "Oklahoma Historical Society", "Mathews, John Joseph", "The Encyclopedia of Oklahoma History and Culture",
       "The Osage historian descended from him.", "Hanesydd yr Osage a oedd yn ddisgynnydd iddo.", _OKH),
    ])}
