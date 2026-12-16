"""Eglwys Gadeiriol Tyddewi, St Davids Cathedral: the ten-minute page, the first of the cathedrals (Ifan, 27 and 28
November 2026: "add all the cathedrals, abbeys, and churches in Wales"; St Davids first). Same format as
src/place_long.py; the place id is "stdavids" (src/data.py), so the page is place-stdavids.html. The city has its own
page, town-st-davids.html, which is left as it was. This text takes the place of the older LONG["stdavids"]
(place_long_saints.py) and GROW["stdavids"] (place_grow_saints.py), which are folded in here.

New sources, prefix sdc-: Cadw's full listed-building report 12537 (read 28 Nov 2026) and the cathedral history in
Samuel Lewis, A Topographical Dictionary of Wales (1833), British History Online. Older keys (g02-, g10-, g11-, g20-,
g29-, g50-, g74-, g79-, k3-, f23c-, lp-, fin2-) are reused as they were. House rules (EDITORIAL.md): Dewi told proudly;
Britons and Cymry, never "Celts" (Cadw's "Celtic carved fragments" are given as carved stones); nothing negative about
the figures of Welsh history; Lewis's hard words on later Tudor bishops are left out."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["sdc-cadw-full"] = src(
    "Cadw listed building 12537", "Adeilad rhestredig Cadw 12537", "Cathedral of St Davids (listed building 12537), full report",
    "Cadw, Welsh Government, designated 1 March 1963", "Cadw, Llywodraeth Cymru, dynodwyd 1 Mawrth 1963",
    "Situated in the sheltered valley of the River Alun, below the city; Peter de Leia’s work of 1180–1220 comprises the nave "
    "with its arcades, triforium and clerestory, aisles, west tower arch, transept walls and eastern tower piers; round arches "
    "with chevron ornament; the west front is Sir G. G. Scott’s restoration of the Norman original after J. Nash’s rebuilding "
    "of 1793; the fall of the central tower in 1220 demolished choir and transepts, rebuilt to very similar design by 1250; east "
    "lancets of the presbytery repaired after earthquake damage in 1248; the courtyard behind the high altar roofed 1509–22 to "
    "form Holy Trinity or Bishop Vaughan’s Chapel, with a fan-vaulted roof; Lady Chapel added about 1300; fourteenth-century "
    "chapel of St Thomas of Canterbury with the former chapter house above, second stage of the tower, Bishop Gower’s rood "
    "screen and south porch; sixteenth-century top stage of the tower and fine timber nave roof; late fifteenth to early "
    "sixteenth-century choir stalls, sedilia and encaustic tiles; monuments to Bishop Morgan (died 1506) and Bishop Gower "
    "(died 1347), carved stones of the tenth or eleventh century in the south transept, Edmund Tudor (died 1456) in the "
    "presbytery and thirteenth-century effigies in the choir aisles, one said to be Gerald of Wales; Scott’s painted roofs, "
    "Salviati mosaics and Hardman glass at the east end, W. D. Caröe’s Lady Chapel vault of 1897–1903; listed Grade I as the "
    "principal cathedral of Wales and the most important medieval church building in Wales, on the site of the monastery "
    "founded by Saint David about 520.",
    "Saif yng nghwm cysgodol afon Alun, islaw’r ddinas; gwaith Peter de Leia o 1180–1220 yw corff yr eglwys gyda’i arcedau, "
    "ei drifforiwm a’i glerestori, yr eiliau, bwa tŵr y gorllewin, muriau’r croesfeydd a phileri dwyreiniol y tŵr; bwâu crwn "
    "ag addurn igam-ogam; mae ffrynt y gorllewin yn adferiad gan Syr G. G. Scott o’r gwreiddiol Normanaidd wedi ailadeiladu J. "
    "Nash yn 1793; dymchwelodd cwymp y tŵr canol yn 1220 y côr a’r croesfeydd, a ailgodwyd ar gynllun tebyg iawn erbyn 1250; "
    "trwsiwyd ffenestri dwyreiniol y presbyteri wedi difrod daeargryn yn 1248; toiwyd y cwrt y tu ôl i’r allor fawr yn 1509–22 "
    "i wneud Capel y Drindod neu Gapel yr Esgob Vaughan, â tho ffan-gromen; ychwanegwyd Capel Mair tua 1300; o’r bedwaredd ganrif "
    "ar ddeg mae capel Sant Thomas o Gaergaint a’r hen gabidyldy uwch ei ben, ail lawr y tŵr, sgrin y grog a’r porth deheuol gan "
    "yr Esgob Gower; o’r unfed ganrif ar bymtheg mae llawr uchaf y tŵr a tho pren cain corff yr eglwys; seddau’r côr, y sedilia "
    "a’r teils o ddiwedd y bymthegfed ganrif i ddechrau’r unfed ar bymtheg; cofebion i’r Esgob Morgan (bu farw 1506) a’r Esgob "
    "Gower (bu farw 1347), meini cerfiedig o’r ddegfed neu’r unfed ganrif ar ddeg yn y groesfa ddeheuol, Edmwnd Tudur (bu farw "
    "1456) yn y presbyteri a delwau o’r drydedd ganrif ar ddeg yn eiliau’r côr, un y dywedir mai Gerallt Gymro ydyw; toeau "
    "peintiedig Scott, mosaigau Salviati a gwydr Hardman yn y pen dwyreiniol, a chromen Capel Mair gan W. D. Caröe, 1897–1903; "
    "rhestredig Gradd I fel prif eglwys gadeiriol Cymru a’r adeilad eglwysig canoloesol pwysicaf yng Nghymru, ar safle’r "
    "fynachlog a sefydlodd Dewi Sant tua 520.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=12537")

CITES["sdc-lewis-cathedral"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "David’s (St.), city and parish: the see and its bishops, in A Topographical Dictionary of Wales",
    "Samuel Lewis, London, 1833; British History Online", "Samuel Lewis, Llundain, 1833; British History Online",
    "Peter de Leia, finding the church almost in ruins from the assaults of the Danes and other raiders, pulled it down in "
    "1180 and built in its stead a new church, dedicated as the old one had been to St Andrew and St David, the greater part of "
    "the present building; the new tower fell in November 1220; in March 1248 a great part of the cathedral was thrown down by "
    "an earthquake; the precentorships were founded about 1225, the office of treasurer in 1259 by Bishop Carew and that of "
    "chancellor in 1287 by Bishop Thomas Bek; Bishop David Martin built a chapel of St Mary at the east end, where he was "
    "buried; Henry Gower built the palace, died in 1347 and was buried in a chapel of St John which he built for his own tomb "
    "under the rood-loft; Bishop Edward Vaughan was the last to add much to the cathedral, building the chapel of the Holy "
    "Trinity, and died about 1521; St Davids, Lewis wrote, has had the greatest number of bishops of any see in the kingdom.",
    "Wedi i Peter de Leia gael yr eglwys bron yn adfail wedi ymosodiadau’r Daniaid a herwyr eraill, tynnodd hi i lawr yn 1180 "
    "a chodi yn ei lle eglwys newydd, wedi’i chysegru fel yr hen un i Sant Andreas a Dewi Sant, y rhan fwyaf o’r adeilad "
    "presennol; syrthiodd y tŵr newydd ym mis Tachwedd 1220; ym mis Mawrth 1248 taflwyd rhan fawr o’r eglwys gadeiriol i lawr "
    "gan ddaeargryn; sefydlwyd swydd y cantor tua 1225, swydd y trysorydd yn 1259 gan yr Esgob Carew a swydd y canghellor yn "
    "1287 gan yr Esgob Thomas Bek; cododd yr Esgob David Martin gapel Mair yn y pen dwyreiniol, lle’i claddwyd; cododd Henry "
    "Gower y plas, bu farw yn 1347 a’i gladdu mewn capel Sant Ioan a gododd i’w fedd ei hun dan y groglofft; yr Esgob Edward "
    "Vaughan oedd yr olaf i ychwanegu llawer at yr eglwys gadeiriol, gan godi capel y Drindod, a bu farw tua 1521; bu gan "
    "Dyddewi, meddai Lewis, fwy o esgobion nag unrhyw esgobaeth arall yn y deyrnas.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp278-288")

LONG["stdavids"] = dict(
    en=[
        "St Davids Cathedral, Eglwys Gadeiriol Tyddewi, stands where Dewi, the patron saint of Wales, founded his monastery "
        "in the sixth century. It is the chief cathedral of Wales and the most important medieval church in the land, and it "
        "has stood at the heart of the faith of the Cymry (the Welsh) for some fourteen hundred years.[[cite:g02-cadw-stdavidscathedral,g29-dwb-dewi,lp-stdavids-coflein]]",
        "|| Founded | By Dewi, about AD 520[[cite:sdc-cadw-full,g29-dwb-dewi]]",
        "|| The cathedral | Built mostly between 1180 and 1220 by Bishop Peter de Leia[[cite:g11-cadw-stdavids,sdc-lewis-cathedral]]",
        "|| Shrine | Pope Calixtus II: two pilgrimages here equal one to Rome[[cite:g29-stdavids-shrine]]",
        "|| Listed | Grade I, the principal cathedral of Wales[[cite:sdc-cadw-full]]",
        "## Mynyw, the Place of the Small Yews",
        "Before it was ever called St Davids, the place was Mynyw, in Latin Menevia. Samuel Lewis thought the name came from "
        "mân and yw, small yew trees, which once grew thickly round about, and the old Latin name lives on in the title of its "
        "bishops, Episcopi Menevenses. In time the Cymry gave it a new name in memory of its saint: Tŷ Ddewi, the House of "
        "Dewi, and so Tyddewi.[[cite:f23c-lewis-stdavids]]",
        "It is a place at the very end of Wales. Gerald of Wales, writing in 1191, said that it stood ‘in a most remote corner "
        "of land upon the Irish ocean’, and he understood why: the holy men who settled here, he wrote, ‘chose purposely such "
        "a retired habitation’.[[cite:g02-gerald-menevia]] The cathedral does not stand on a hilltop, as you might expect, but "
        "down in the sheltered valley of the little river Alun, below the city, in a great walled close. Walking down the "
        "steps from the city gate, I always feel that the whole church is hidden until the last moment, as if it were keeping "
        "out of sight of raiders at sea.[[cite:sdc-cadw-full,lp-stdavids-coflein]]",
        "## Dewi, Son of Non",
        "Much of what is known of Dewi comes from the Life written by Rhygyfarch, son of Bishop Sulien, here at St Davids "
        "about 1090. Dewi was born to Non, a holy woman, at the place now called Capel Non, just south of the city that bears "
        "his name. He was brought up by his mother at Henfynyw, near Aberaeron, was baptised at Porth Clais close by, and was "
        "taught by Paulinus, one of the great teachers of the Britons.[[cite:g11-bbc-dewi,g29-dwb-dewi]]",
        "When he came back to the far west of Dyfed to found his own house, Dewi made it a community of hard work and plain "
        "living. The Latin Life tells how every monk toiled each day with his own hands. They put the yoke on their own "
        "shoulders and dug the ground with mattocks and spades, for no oxen were brought in to plough: ‘Each to himself and "
        "the brethren is riches, each too an ox’. They refused the gifts of unjust men, and at supper they ate bread and herbs "
        "seasoned with salt.[[cite:g11-wade-dewi]] It was a hard rule, and it made Dewi’s monks famous across the Christian "
        "world of the West.",
        "## The Hill at Brefi and the Little Things",
        "The best-known story of Dewi comes from the great synod at Llanddewi Brefi in Ceredigion. The crowd was so great that "
        "no one could hear the speakers, and Dewi was sent for. He would not climb the hill to preach, but stood on the flat "
        "ground, and as he spoke the ground rose beneath his feet into a high mound, ‘which is yet a high hill visible to "
        "every body’. The Latin Life adds that a white dove came down from heaven and sat on his shoulder as long as he "
        "preached.[[cite:g11-rees-dewi,g11-wade-dewi]] Samuel Lewis recorded the old account that at that synod Dewi was "
        "raised to be archbishop and moved the chief see of Wales from Caerleon to Mynyw.[[cite:f23c-lewis-stdavids]]",
        "On his last Sunday Dewi sang mass and preached to a greater crowd than had ever been seen in one place. Then he "
        "spoke the words that every child in Wales still learns: ‘Lords, brethren, and sisters, be joyful, and keep your faith "
        "and belief, and perform the small things which you have heard and seen with me’. Gwnewch y pethau bychain. He died "
        "on Tuesday, the first day of March, and that day is still Gŵyl Ddewi, the national day of Wales.[[cite:g11-rees-dewi,g29-rees-dewideath,g29-dwb-dewi]]",
        "## The Saint of All the Cymry",
        "Dewi’s fame spread far beyond Dyfed. He is named with Cadog and Gildas in the Catalogue of the Saints of Ireland, "
        "written about AD 730, and the Irish Martyrology of Oengus, about AD 800, already kept his feast on 1 March. Churches "
        "were given his name across South Wales, in Brittany, in Cornwall and in the south-west of England. Early in the tenth "
        "century the great poem Armes Prydein made him the spiritual leader of the Cymry, raising his banner over the men who "
        "would drive the English out of Britain.[[cite:g29-dwb-dewi]] Gwynfardd Brycheiniog sang an awdl to him in the twelfth "
        "century, and Iolo Goch, Lewys Glyn Cothi and many others after them wrote poems in his honour.[[cite:g29-dwb-dewi]]",
        "## A House of Learning",
        "Dewi’s monastery became one of the great schools of the Britons. Latin annals were kept here from the eighth century, "
        "and St Davids was so famous for learning that in 885 King Alfred of Wessex invited Asser of St Davids to join his "
        "circle of scholars and help bring learning back to his kingdom. Asser went, and wrote the Life of Alfred, but he kept "
        "his ties with his own church in the west.[[cite:lp-stdavids-coflein,g10-dwb-asser]]",
        "-> person-asser.html | Asser of St Davids, his whole life",
        "The learning went on long after Asser. Sulien, who had studied in Ireland and taught at Llanbadarn Fawr, became bishop "
        "here in 1073. He laid down the office in 1078, came back to it ‘against his will’ in 1080, and when he died on the "
        "last day of 1091, at the age of eighty, the chronicle called him ‘the most learned of the Britons’. It was his son "
        "Rhygyfarch who wrote the Life of Dewi.[[cite:g11-fasti-stdavids,k3-sulien2-dwb,g29-dwb-dewi]] Nine carved stones of "
        "the early Middle Ages are kept in the cathedral today, among them a grave-marker for Hedd and Isaac, the two sons of "
        "Bishop Abraham.[[cite:lp-stdavids-coflein,g11-fasti-stdavids]]",
        "## Through the Storms",
        "A church at the end of the land, facing the open sea, lay in the path of every raider. The early chronicle tells of "
        "the place being burned again and again. Lewis counted a burning by the West Saxons in 808 and a destruction by the "
        "Danes in 911, and towards the end of the tenth century Bishop Morgeneu was killed by raiders from the sea.[[cite:sdc-lewis-cathedral,f23c-lewis-stdavids]] "
        "Coflein lists eleven Viking attacks between 907 and 1091.[[cite:lp-stdavids-coflein]] In 1078, the Brut says, ‘Menevia "
        "was miserably devastated by the Pagans; and Abraham, bishop of Menevia, died’, and ten years later the shrine of Dewi "
        "itself ‘was taken by stealth out of the church, and was completely despoiled’.[[cite:k3-brut-late11,g11-fasti-stdavids]]",
        "Each time, St Davids rose again. The people came back, the bishops rebuilt, and the pilgrims kept coming. That is the "
        "first great lesson of this place: no raider ever put out the light that Dewi lit here.",
        "## Kings at the Shrine",
        "Even the conquerors came to pray. In 1081 William the Conqueror marched into Wales with an army, but he came to St "
        "Davids as a pilgrim, offered his devotions at the shrine of Dewi, and there met Rhys ap Tewdwr, whom he accepted as "
        "king of Deheubarth.[[cite:g11-brut-rhys,f23c-lewis-stdavids]] Henry II came on Michaelmas Day 1171, while contrary "
        "winds held his fleet at Pembroke on the way to Ireland. He paid a state visit to the shrine, made an offering at the "
        "cathedral altar, and rode back to Pembroke the same night.[[cite:g79-lloyd-henry1171]] In 1284 Edward I and Queen "
        "Eleanor came on pilgrimage too.[[cite:f23c-lewis-stdavids,g11-stdavids-cult]]",
        "## Two Pilgrimages to Equal Rome",
        "In the twelfth century Pope Calixtus II made St Davids a place of pilgrimage for the whole of the West. Two "
        "pilgrimages to St Davids, he held, were worth one to Rome, and three were worth one to Jerusalem.[[cite:g29-stdavids-shrine,g29-dwb-dewi]] "
        "For centuries pilgrims walked the roads of Wales to Dewi’s shrine, and so many gifts were laid there, Lewis heard, "
        "that the clergy shared the offerings out by measure, to save the trouble of counting them.[[cite:f23c-lewis-stdavids]] "
        "In 1398 the Archbishop of Canterbury ordered the feast of Dewi to be kept throughout his whole province.[[cite:g29-dwb-dewi]]",
        "## Peter de Leia Builds Anew",
        "When Peter de Leia became bishop, the old church was almost in ruins after so many attacks. In 1180 he "
        "pulled it down and began a new church, dedicated, as the old one had been, to St Andrew and St David. Most of the "
        "cathedral you see today is his work.[[cite:sdc-lewis-cathedral,g11-cadw-stdavids]]",
        "His nave is the glory of the building. Its round arches are cut with zigzag chevron ornament, and above the arcades "
        "the triforium and the clerestory are joined together in one tall stage, one of the earliest examples of that design "
        "anywhere in Britain.[[cite:sdc-cadw-full,g11-cadw-stdavids]] Built on wet ground in the valley, the church has always "
        "had to fight to stay upright. Stand at the west end and look east, and you can see that the floor climbs uphill "
        "towards the altar and that the great piers of the nave lean outwards.",
        "Twice in the thirteenth century the building was badly hurt. In November 1220 the new central tower fell, bringing "
        "down the choir and the transepts, and the masons rebuilt them to almost the same design by 1250. In March 1248 an "
        "earthquake threw down a great part of the church, and the east windows of the presbytery had to be repaired.[[cite:sdc-lewis-cathedral,sdc-cadw-full]] "
        "Still the building went on.",
        "## Gerald and the Rights of St Davids",
        "One of the greatest men of St Davids never became its bishop. Gerald of Wales, born at Manorbier about 1146 and "
        "grandson of Nest, daughter of Rhys ap Tewdwr, was archdeacon of Brecon in this diocese. He wrote the Journey through "
        "Wales and the Description of Wales, and he loved this church above all others.[[cite:g06-dwb-gerald]] He held that "
        "until Henry I conquered Wales, the bishops of Wales had always been consecrated by the bishop of St Davids, and that "
        "St Davids should stand at the head of the Church in Wales.[[cite:g02-gerald-menevia]]",
        "The canons of St Davids chose Gerald as their bishop twice, once before Peter de Leia and again after his death, when they set his name at the head of a list of four. The king would not have it, and for six years the see "
        "stayed empty while Gerald fought for his consecration.[[cite:f23c-lewis-stdavids]] He never won it, but he never "
        "gave up the cause, and an effigy of the thirteenth century in the choir aisles is said to be his.[[cite:sdc-cadw-full]]",
        "## The Shrine of 1275",
        "The early shrine of Dewi had been lost in the raids of the eleventh century. In 1275 Bishop Richard de Carew built a "
        "new shrine in the presbytery, close to the high altar, and painted it with Dewi, Patrick and a third saint. By then "
        "St Davids was a place of pilgrimage on a European scale.[[cite:g11-stdavids-cult,g29-stdavids-shrine]] The shrine "
        "was stripped at the Reformation, but the stone base survived, and in 2012 it was restored with new painted icons. "
        "Pilgrims never stopped coming, and they still come.[[cite:g11-stdavids-cult,g29-stdavids-shrine]]",
        "The same years saw the church given its officers. Precentors were appointed about 1225, Bishop Carew created the "
        "office of treasurer in 1259, and Bishop Thomas Bek the office of chancellor in 1287.[[cite:sdc-lewis-cathedral]]",
        "## Henry de Gower and the Rood Screen",
        "The fourteenth century belongs to Bishop Henry de Gower, bishop from 1328 to 1347, one of "
        "the great builders of medieval Wales. In the cathedral he raised the stone rood screen that divides the nave from "
        "the choir, and the south porch. He built the second stage of the tower and made changes to the aisles of the nave, "
        "and masons of the Bristol school brought their own fine style to his work.[[cite:sdc-cadw-full]] Under the "
        "rood-loft he made a chapel of St John for his own tomb, and he lies there still, in the screen he built.[[cite:sdc-lewis-cathedral,sdc-cadw-full]]",
        "## The Bishop’s Palace",
        "Across the river Alun from the cathedral stand the walls of the Bishop’s Palace, outstanding among the bishops’ "
        "palaces of Britain. Much of it was built under Bishop Thomas Bek, from 1280: the gatehouse, the Bishop’s Hall and the "
        "solar, his private chamber. Gower added the Great Hall, with a rose window in its east end and a broad flight of "
        "steps up to its door, and the arcaded parapet of chequered stone that crowns the walls.[[cite:g74-gatehouse-sdpalace,g74-coflein-sdpalace]] "
        "Cadw says he turned a building ‘only fit for servants and animals’ into an immense palace, with one range for his "
        "own use and a grander one for feasts and for welcoming distinguished pilgrims.[[cite:g11-cadw-palace]]",
        "By the middle of the sixteenth century the bishops lived mainly at Abergwili, near Carmarthen, and late in the "
        "seventeenth century the palace was given up and fell into ruin. Between 2003 and 2009 Cadw restored its walls, "
        "carvings and floors, work that was shortlisted for a Europa Nostra Grand Prix.[[cite:g74-coflein-sdpalace,g74-bbc-sdpalace,g74-walesonline-sdpalace]]",
        "## Chapels and Colleges",
        "Other bishops added their own chapels. Bishop David Martin built the Lady Chapel at the east end about 1300 and was "
        "buried there.[[cite:sdc-lewis-cathedral,sdc-cadw-full]] Bishop Adam Houghton built St Mary’s College on the north side "
        "of the cathedral, for a master and seven fellows, each with a house of his own, and John of Gaunt and his wife "
        "Blanche gave so much that they were counted its founders with him.[[cite:f23c-lewis-stdavids]]",
        "The last great builder was Bishop Edward Vaughan. Between 1509 and 1522 the open courtyard behind the high altar was "
        "roofed over to make the chapel of the Holy Trinity, Bishop Vaughan’s Chapel, under a beautiful fan vault of stone. "
        "He is also said to have built the chapel of St Justinian, Capel Stinan, on the cliffs about a mile from the city, "
        "and he was laid to rest in his own chapel about 1521.[[cite:sdc-cadw-full,sdc-lewis-cathedral,f23c-lewis-stdavids]] "
        "In the same years the nave was given the splendid timber roof that still hangs over it, and the choir "
        "its carved stalls, sedilia and floor of patterned tiles.[[cite:sdc-cadw-full]]",
        "## Princes at Rest",
        "St Davids is a burial place of princes. The Lord Rhys, Yr Arglwydd Rhys, prince of Deheubarth and patron of the first "
        "recorded eisteddfod, died on 28 April 1197 and was buried here, and his effigy lies in the choir aisle.[[cite:g50-lloyd2-rhys1197]] "
        "At the Dissolution the remains of Edmund Tudor, father of Henry VII, were brought from the Grey Friars at Carmarthen "
        "and laid in the presbytery, in an altar tomb provided by Henry VIII. So the father of the first Tudor king lies "
        "before the high altar of Dewi’s church.[[cite:g20-dwb-edmund,g11-cadw-stdavids]]",
        "Bishops lie here too: Henry de Gower in his screen, Bishop Morgan, who died in 1506, in the nave, and many others "
        "in the aisles and chapels.[[cite:sdc-cadw-full]] Lewis, writing in 1833, believed that St Davids had had more "
        "bishops than any other see in the kingdom.[[cite:sdc-lewis-cathedral]]",
        "## Nash, Scott and the Restorers",
        "In the eighteenth century the old church was in trouble. The vault of the Lady Chapel fell in 1775, and in 1793 the architect John Nash rebuilt the west front in his own style. In the "
        "nineteenth century the cathedral was rescued. Between 1862 and 1878 Sir George Gilbert Scott strengthened the "
        "building, put back a west front in the spirit of the Norman original, and painted the roofs of the crossing and the "
        "presbytery.[[cite:sdc-cadw-full,g11-cadw-stdavids]]",
        "His son John Oldrid Scott carried the work on, and W. D. Caröe gave the Lady Chapel a new stone vault between 1897 "
        "and 1903. Mosaics by Salviati and glass by Hardman were set in the east end, and a new west window was filled with "
        "stained glass about 1920.[[cite:sdc-cadw-full]] Because of their care, the building that Peter de Leia began in 1180 "
        "still stands whole.",
        "## The Smallest City",
        "It is the cathedral that makes St Davids a city. The little place of a few streets had long been called a city, and on 1 June 1995 its city status was restored, and St Davids is once more the smallest city in "
        "Britain.[[cite:g11-stdavids-city,g11-visitwales-stdavids]] In 1982 the Queen came here for the first Royal Maundy "
        "ever held at St Davids, and the Dean presented her with a medal to mark the day.[[cite:fin2-rct-maundy]]",
        "## The Cathedral Today",
        "Today the cathedral is listed Grade I, as the principal cathedral of Wales and the most important medieval church "
        "building in the country.[[cite:sdc-cadw-full]] More than 300,000 people come into the close each year,[[cite:g74-bbc-sdpalace]] "
        "and worship still goes on in the church where Dewi’s monks once worked the fields with their own hands.",
        "When I go down the steps into the valley, past the old bell tower and the gate, and see the long grey "
        "church lying in its hollow with the ruined palace beyond, I think of all who came this way before: Dewi and his "
        "monks, Asser on his way to the court of Alfred, Sulien and Rhygyfarch at their books, the Lord Rhys carried to his "
        "rest, and the long lines of pilgrims walking to the shrine. Through raids and fire, a fallen tower and an "
        "earthquake, St Davids has kept faith. It still does the little things, as Dewi asked, and it still stands at the "
        "heart of Wales.",
    ],
    cy=[
        "Saif Eglwys Gadeiriol Tyddewi lle sefydlodd Dewi, nawddsant Cymru, ei fynachlog yn y chweched ganrif. Hi yw prif "
        "eglwys gadeiriol Cymru a’r eglwys ganoloesol bwysicaf yn y wlad, ac mae wedi sefyll wrth galon ffydd y Cymry ers tua "
        "phedwar can mlynedd ar ddeg.[[cite:g02-cadw-stdavidscathedral,g29-dwb-dewi,lp-stdavids-coflein]]",
        "|| Sefydlwyd | Gan Dewi, tua 520 OC[[cite:sdc-cadw-full,g29-dwb-dewi]]",
        "|| Yr eglwys gadeiriol | Codwyd gan mwyaf rhwng 1180 a 1220 gan yr Esgob Peter de Leia[[cite:g11-cadw-stdavids,sdc-lewis-cathedral]]",
        "|| Creirfa | Y Pab Calistus II: dwy bererindod yma gystal ag un i Rufain[[cite:g29-stdavids-shrine]]",
        "|| Rhestredig | Gradd I, prif eglwys gadeiriol Cymru[[cite:sdc-cadw-full]]",
        "## Mynyw, Lle’r Yw Bychain",
        "Cyn iddo erioed gael ei alw’n Dyddewi, Mynyw oedd enw’r lle, yn Lladin Menevia. Credai Samuel Lewis fod yr enw’n dod "
        "o mân ac yw, coed yw bychain a dyfai’n drwch o gwmpas, ac mae’r hen enw Lladin yn byw yn nheitl ei esgobion, Episcopi "
        "Menevenses. Ymhen amser rhoddodd y Cymry enw newydd iddo er cof am ei sant: Tŷ Ddewi, ac felly Tyddewi.[[cite:f23c-lewis-stdavids]]",
        "Mae’n lle ym mhen draw eithaf Cymru. Dywedodd Gerallt Gymro, yn ysgrifennu yn 1191, ei fod yn sefyll ‘mewn cornel "
        "bellennig iawn o dir ar fôr Iwerddon’, a deallai pam: dewisodd y gwŷr sanctaidd a ymsefydlodd yma, meddai, le mor "
        "ddiarffordd o fwriad.[[cite:g02-gerald-menevia]] Nid ar ben bryn y saif yr eglwys gadeiriol, fel y gellid disgwyl, "
        "ond i lawr yng nghwm cysgodol afon fechan Alun, islaw’r ddinas, mewn clos mawr â mur. Wrth gerdded i lawr y grisiau "
        "o borth y ddinas, rwyf bob amser yn teimlo bod yr eglwys gyfan ynghudd tan yr eiliad olaf, fel petai’n cadw o "
        "olwg herwyr ar y môr.[[cite:sdc-cadw-full,lp-stdavids-coflein]]",
        "## Dewi, Mab Non",
        "Daw llawer o’r hyn a wyddys am Ddewi o’r Fuchedd a ysgrifennodd Rhygyfarch, mab yr Esgob Sulien, yma yn Nhyddewi tua "
        "1090. Ganed Dewi i Non, gwraig sanctaidd, yn y fan a elwir heddiw’n Gapel Non, ychydig i’r de o’r ddinas sy’n dwyn ei "
        "enw. Fe’i magwyd gan ei fam yn Henfynyw, ger Aberaeron, fe’i bedyddiwyd ym Mhorth Clais gerllaw, a chafodd ei "
        "ddysgu gan Bawlinus, un o athrawon mawr y Brythoniaid.[[cite:g11-bbc-dewi,g29-dwb-dewi]]",
        "Pan ddaeth yn ôl i bellafoedd Dyfed i sefydlu ei dŷ ei hun, gwnaeth Dewi ef yn gymuned o waith caled a byw syml. "
        "Mae’r Fuchedd Ladin yn adrodd sut y llafuriai pob mynach bob dydd â’i ddwylo ei hun. Rhoddent yr iau ar eu hysgwyddau "
        "eu hunain a phalu’r tir â cheibiau a rhawiau, oherwydd ni ddygwyd ychen i mewn i aredig: roedd pob un iddo’i hun a’i "
        "frodyr yn gyfoeth, a phob un hefyd yn ych. Gwrthodent roddion dynion anghyfiawn, ac wrth swper bwytaent fara a "
        "llysiau â halen arnynt.[[cite:g11-wade-dewi]] Rheol galed oedd hi, a gwnaeth fynachod Dewi yn enwog drwy holl fyd "
        "Cristnogol y Gorllewin.",
        "## Y Bryn ym Mrefi a’r Pethau Bychain",
        "Daw’r stori enwocaf am Ddewi o’r synod fawr yn Llanddewi Brefi yng Ngheredigion. Roedd y dyrfa mor fawr fel na allai "
        "neb glywed y siaradwyr, ac anfonwyd am Ddewi. Ni fynnai ddringo’r bryn i bregethu, ond safodd ar y tir gwastad, ac "
        "wrth iddo siarad cododd y tir dan ei draed yn fryn uchel, ‘sydd eto’n fryn uchel i’w weld gan bawb’. Ychwanega’r "
        "Fuchedd Ladin i golomen wen ddisgyn o’r nef ac eistedd ar ei ysgwydd tra bu’n pregethu.[[cite:g11-rees-dewi,g11-wade-dewi]] "
        "Cofnododd Samuel Lewis yr hen hanes i Ddewi gael ei ddyrchafu’n archesgob yn y synod honno, ac iddo symud prif "
        "esgobaeth Cymru o Gaerllion i Fynyw.[[cite:f23c-lewis-stdavids]]",
        "Ar ei Sul olaf canodd Dewi offeren a phregethu i dyrfa fwy nag a welwyd erioed mewn un lle. Yna llefarodd y geiriau y "
        "mae pob plentyn yng Nghymru’n dal i’w dysgu: ‘Arglwyddi, frodyr a chwiorydd, byddwch lawen, a chedwch eich ffydd a’ch "
        "cred, a gwnewch y pethau bychain a glywsoch ac a welsoch gennyf i’. Bu farw ddydd Mawrth, y dydd cyntaf o Fawrth, a’r "
        "dydd hwnnw yw Gŵyl Ddewi o hyd, gŵyl genedlaethol Cymru.[[cite:g11-rees-dewi,g29-rees-dewideath,g29-dwb-dewi]]",
        "## Sant yr Holl Gymry",
        "Lledodd bri Dewi ymhell y tu hwnt i Ddyfed. Fe’i henwir gyda Chadog a Gildas yng Nghatalog Saint Iwerddon, a "
        "ysgrifennwyd tua 730 OC, ac roedd Martyroleg Oengus yn Iwerddon, tua 800 OC, eisoes yn cadw ei ŵyl ar 1 Mawrth. "
        "Rhoddwyd ei enw i eglwysi drwy Dde Cymru, yn Llydaw, yng Nghernyw ac yn ne-orllewin Lloegr. Yn gynnar yn y ddegfed "
        "ganrif gwnaeth y gerdd fawr Armes Prydein ef yn arweinydd ysbrydol y Cymry, gan godi ei faner dros y gwŷr a fyddai’n "
        "gyrru’r Saeson o Brydain.[[cite:g29-dwb-dewi]] Canodd Gwynfardd Brycheiniog awdl iddo yn y ddeuddegfed ganrif, ac "
        "ysgrifennodd Iolo Goch, Lewys Glyn Cothi a llawer eraill ar eu hôl gerddi er clod iddo.[[cite:g29-dwb-dewi]]",
        "## Tŷ Dysg",
        "Daeth mynachlog Dewi yn un o ysgolion mawr y Brythoniaid. Cadwyd blwyddnodion Lladin yma o’r wythfed ganrif, ac roedd "
        "Tyddewi mor enwog am ddysg nes i’r Brenin Alfred o Wessex wahodd Asser o Dyddewi yn 885 i ymuno â’i gylch o "
        "ysgolheigion a helpu i ddod â dysg yn ôl i’w deyrnas. Aeth Asser, ac ysgrifennodd Fuchedd Alfred, ond cadwodd ei "
        "gysylltiad â’i eglwys ei hun yn y gorllewin.[[cite:lp-stdavids-coflein,g10-dwb-asser]]",
        "-> person-asser.html | Asser o Dyddewi, ei holl hanes",
        "Parhaodd y dysg ymhell wedi Asser. Daeth Sulien, a fu’n astudio yn Iwerddon ac yn dysgu yn Llanbadarn Fawr, yn esgob "
        "yma yn 1073. Rhoes y swydd heibio yn 1078, daeth yn ôl iddi ‘yn erbyn ei ewyllys’ yn 1080, a phan fu farw ar ddiwrnod "
        "olaf 1091, yn bedwar ugain oed, galwodd y cronicl ef yn ‘ddysgedicaf y Brytaniaid’. Ei fab Rhygyfarch a ysgrifennodd "
        "Fuchedd Dewi.[[cite:g11-fasti-stdavids,k3-sulien2-dwb,g29-dwb-dewi]] Cedwir naw maen cerfiedig o’r Oesoedd Canol "
        "cynnar yn yr eglwys gadeiriol heddiw, ac yn eu plith faen bedd i Hedd ac Isaac, dau fab yr Esgob Abraham.[[cite:lp-stdavids-coflein,g11-fasti-stdavids]]",
        "## Drwy’r Stormydd",
        "Roedd eglwys ym mhen draw’r tir, yn wynebu’r môr agored, yn llwybr pob herwr. Mae’r cronicl cynnar yn sôn am losgi’r "
        "lle dro ar ôl tro. Cyfrifodd Lewis losgi gan Sacsoniaid y Gorllewin yn 808 a dinistr gan y Daniaid yn 911, a thua "
        "diwedd y ddegfed ganrif lladdwyd yr Esgob Morgeneu gan herwyr o’r môr.[[cite:sdc-lewis-cathedral,f23c-lewis-stdavids]] "
        "Mae Coflein yn rhestru un ar ddeg o ymosodiadau gan y Llychlynwyr rhwng 907 a 1091.[[cite:lp-stdavids-coflein]] Yn 1078, "
        "medd y Brut, difrodwyd Mynyw yn druenus gan y Paganiaid, a bu farw Abraham, esgob Mynyw, a deng mlynedd yn "
        "ddiweddarach dygwyd creirfa Dewi ei hun yn lladradaidd o’r eglwys a’i hysbeilio’n llwyr.[[cite:k3-brut-late11,g11-fasti-stdavids]]",
        "Bob tro, cododd Tyddewi eto. Daeth y bobl yn ôl, ailadeiladodd yr esgobion, a daliodd y pererinion i ddod. Dyna wers "
        "fawr gyntaf y lle hwn: ni lwyddodd yr un herwr erioed i ddiffodd y goleuni a gyneuodd Dewi yma.",
        "## Brenhinoedd wrth y Greirfa",
        "Daeth hyd yn oed y gorchfygwyr i weddïo. Yn 1081 gorymdeithiodd Gwilym Goncwerwr i Gymru gyda byddin, ond daeth i "
        "Dyddewi fel pererin, offrymodd ei ddefosiwn wrth greirfa Dewi, a chyfarfod yno â Rhys ap Tewdwr, a gydnabu’n frenin "
        "Deheubarth.[[cite:g11-brut-rhys,f23c-lewis-stdavids]] Daeth Harri II ar Ŵyl Fihangel 1171, tra daliai gwyntoedd croes "
        "ei lynges ym Mhenfro ar y ffordd i Iwerddon. Gwnaeth ymweliad swyddogol â’r greirfa, rhoi offrwm ar allor yr eglwys "
        "gadeiriol, a marchogaeth yn ôl i Benfro yr un noson.[[cite:g79-lloyd-henry1171]] Yn 1284 daeth Edward I a’r Frenhines "
        "Eleanor ar bererindod hefyd.[[cite:f23c-lewis-stdavids,g11-stdavids-cult]]",
        "## Dwy Bererindod Gystal â Rhufain",
        "Yn y ddeuddegfed ganrif gwnaeth y Pab Calistus II Dyddewi yn gyrchfan pererinion i’r holl Orllewin. Roedd dwy "
        "bererindod i Dyddewi, meddai, gystal ag un i Rufain, a thair gystal ag un i Jeriwsalem.[[cite:g29-stdavids-shrine,g29-dwb-dewi]] "
        "Am ganrifoedd cerddodd pererinion ffyrdd Cymru at greirfa Dewi, a gosodwyd cymaint o roddion yno, clywodd Lewis, nes "
        "i’r clerigwyr rannu’r offrymau wrth fesur, i arbed y drafferth o’u cyfrif.[[cite:f23c-lewis-stdavids]] Yn 1398 "
        "gorchmynnodd Archesgob Caergaint gadw gŵyl Dewi drwy ei dalaith gyfan.[[cite:g29-dwb-dewi]]",
        "## Peter de Leia’n Codi o’r Newydd",
        "Pan ddaeth Peter de Leia yn esgob, roedd yr hen eglwys bron yn adfail wedi cynifer o ymosodiadau. Yn 1180 "
        "tynnodd hi i lawr a dechrau eglwys newydd, wedi’i chysegru, fel yr hen un, i Sant Andreas a Dewi Sant. Ei waith ef yw "
        "y rhan fwyaf o’r eglwys gadeiriol a welwch heddiw.[[cite:sdc-lewis-cathedral,g11-cadw-stdavids]]",
        "Corff ei eglwys yw gogoniant yr adeilad. Mae ei fwâu crwn wedi’u torri ag addurn igam-ogam, ac uwchben yr arcedau "
        "mae’r trifforiwm a’r clerestori wedi’u huno mewn un llawr uchel, un o’r enghreifftiau cynharaf o’r cynllun hwnnw "
        "yn unman ym Mhrydain.[[cite:sdc-cadw-full,g11-cadw-stdavids]] Wedi’i chodi ar dir gwlyb yn y cwm, bu’n rhaid i’r "
        "eglwys ymladd erioed i aros ar ei thraed. Sefwch yn y pen gorllewinol ac edrych tua’r dwyrain, a gwelwch fod y llawr "
        "yn dringo i fyny at yr allor a bod pileri mawr corff yr eglwys yn gwyro tuag allan.",
        "Ddwywaith yn y drydedd ganrif ar ddeg cafodd yr adeilad niwed mawr. Ym mis Tachwedd 1220 syrthiodd y tŵr canol "
        "newydd, gan ddymchwel y côr a’r croesfeydd, ac ailgododd y seiri maen hwy ar gynllun bron yr un fath erbyn 1250. Ym "
        "mis Mawrth 1248 taflodd daeargryn ran fawr o’r eglwys i lawr, a bu’n rhaid trwsio ffenestri dwyreiniol y "
        "presbyteri.[[cite:sdc-lewis-cathedral,sdc-cadw-full]] Ac eto aeth y gwaith yn ei flaen.",
        "## Gerallt a Hawliau Tyddewi",
        "Ni ddaeth un o wŷr mwyaf Tyddewi erioed yn esgob arni. Roedd Gerallt Gymro, a aned ym Maenorbŷr tua 1146 ac a oedd "
        "yn ŵyr i Nest, merch Rhys ap Tewdwr, yn archddiacon Brycheiniog yn yr esgobaeth hon. Ysgrifennodd y Daith drwy Gymru "
        "a’r Disgrifiad o Gymru, a charai’r eglwys hon yn fwy na’r un arall.[[cite:g06-dwb-gerald]] Daliai mai esgob Tyddewi a "
        "gysegrai esgobion Cymru bob amser hyd nes i Harri I oresgyn Cymru, ac y dylai Tyddewi sefyll ar ben yr Eglwys yng "
        "Nghymru.[[cite:g02-gerald-menevia]]",
        "Dewisodd canoniaid Tyddewi Gerallt yn esgob iddynt ddwywaith, unwaith cyn Peter de Leia ac eto wedi ei farw, pan osodasant ei enw ar ben rhestr o bedwar. Ni fynnai’r brenin hynny, ac am chwe blynedd bu’r esgobaeth yn wag tra "
        "ymladdai Gerallt am ei gysegru.[[cite:f23c-lewis-stdavids]] Nis enillodd erioed, ond ni roddodd yr achos heibio "
        "chwaith, a dywedir mai ef yw delw o’r drydedd ganrif ar ddeg yn eiliau’r côr.[[cite:sdc-cadw-full]]",
        "## Creirfa 1275",
        "Collwyd creirfa gynnar Dewi yng nghyrchoedd yr unfed ganrif ar ddeg. Yn 1275 cododd yr Esgob Richard de Carew greirfa "
        "newydd yn y presbyteri, yn agos at yr allor fawr, a’i pheintio â Dewi, Padrig a thrydydd sant. Erbyn hynny roedd "
        "Tyddewi’n gyrchfan pererinion ar raddfa Ewropeaidd.[[cite:g11-stdavids-cult,g29-stdavids-shrine]] Ysbeiliwyd y greirfa "
        "adeg y Diwygiad, ond goroesodd y sylfaen garreg, ac yn 2012 fe’i hadferwyd ag eiconau peintiedig newydd. Ni pheidiodd "
        "y pererinion â dod erioed, ac maent yn dal i ddod.[[cite:g11-stdavids-cult,g29-stdavids-shrine]]",
        "Yn yr un blynyddoedd cafodd yr eglwys ei swyddogion. Penodwyd cantoriaid tua 1225, creodd yr Esgob Carew swydd y "
        "trysorydd yn 1259, a’r Esgob Thomas Bek swydd y canghellor yn 1287.[[cite:sdc-lewis-cathedral]]",
        "## Henry de Gower a Sgrin y Grog",
        "Mae’r bedwaredd ganrif ar ddeg yn perthyn i’r Esgob Henry de Gower, esgob o 1328 hyd 1347, un o "
        "adeiladwyr mawr Cymru’r Oesoedd Canol. Yn yr eglwys gadeiriol cododd y sgrin grog garreg sy’n rhannu corff yr eglwys "
        "a’r côr, a’r porth deheuol. Cododd ail lawr y tŵr a newid eiliau corff yr eglwys, a daeth seiri maen ysgol Bryste â’u "
        "dull cain eu hunain i’w waith.[[cite:sdc-cadw-full]] Dan y groglofft gwnaeth gapel Sant Ioan i’w fedd ei hun, ac yno "
        "y gorwedd o hyd, yn y sgrin a gododd.[[cite:sdc-lewis-cathedral,sdc-cadw-full]]",
        "## Plas yr Esgob",
        "Dros afon Alun o’r eglwys gadeiriol saif muriau Plas yr Esgob, un o’r gwychaf ymhlith plasau esgobion Prydain. Codwyd "
        "llawer ohono dan yr Esgob Thomas Bek, o 1280 ymlaen: y porthdy, Neuadd yr Esgob a’r solar, ei ystafell breifat. "
        "Ychwanegodd Gower y Neuadd Fawr, gyda ffenestr rosyn yn ei thalcen dwyreiniol a grisiau llydan at ei drws, a’r "
        "canllaw bwaog o gerrig brith sy’n coroni’r muriau.[[cite:g74-gatehouse-sdpalace,g74-coflein-sdpalace]] Dywed Cadw iddo "
        "droi adeilad ‘nad oedd yn gymwys ond i weision ac anifeiliaid’ yn balas anferth, gydag un rhes at ei ddefnydd ei hun "
        "ac un fwy mawreddog ar gyfer gwleddoedd ac i groesawu pererinion o fri.[[cite:g11-cadw-palace]]",
        "Erbyn canol yr unfed ganrif ar bymtheg roedd yr esgobion yn byw yn bennaf yn Abergwili, ger Caerfyrddin, ac yn hwyr "
        "yn yr ail ganrif ar bymtheg rhoddwyd y plas heibio ac aeth yn adfail. Rhwng 2003 a 2009 adferodd Cadw ei furiau, ei "
        "gerfiadau a’i loriau, gwaith a gyrhaeddodd restr fer Grand Prix Europa Nostra.[[cite:g74-coflein-sdpalace,g74-bbc-sdpalace,g74-walesonline-sdpalace]]",
        "## Capeli a Cholegau",
        "Ychwanegodd esgobion eraill eu capeli eu hunain. Cododd yr Esgob David Martin Gapel Mair yn y pen dwyreiniol tua 1300 "
        "a’i gladdu yno.[[cite:sdc-lewis-cathedral,sdc-cadw-full]] Cododd yr Esgob Adam Houghton Goleg y Santes Fair ar ochr "
        "ogleddol yr eglwys gadeiriol, i feistr a saith cymrawd, pob un â’i dŷ ei hun, a rhoddodd John o Gaunt a’i wraig "
        "Blanche gymaint nes eu cyfrif yn sefydlwyr gydag ef.[[cite:f23c-lewis-stdavids]]",
        "Yr adeiladwr mawr olaf oedd yr Esgob Edward Vaughan. Rhwng 1509 a 1522 toiwyd y cwrt agored y tu ôl i’r allor fawr i "
        "wneud capel y Drindod, Capel yr Esgob Vaughan, dan ffan-gromen hardd o garreg. Dywedir hefyd iddo godi capel Sant "
        "Stinan ar y clogwyni tua milltir o’r ddinas, a rhoddwyd ef i orffwys yn ei gapel ei hun tua 1521.[[cite:sdc-cadw-full,sdc-lewis-cathedral,f23c-lewis-stdavids]] "
        "Yn yr un blynyddoedd cafodd corff yr eglwys y to pren gwych sy’n dal uwch ei ben, a’r côr ei seddau "
        "cerfiedig, ei sedilia a’i lawr o deils patrymog.[[cite:sdc-cadw-full]]",
        "## Tywysogion yn Gorffwys",
        "Mae Tyddewi’n fan claddu tywysogion. Bu farw’r Arglwydd Rhys, tywysog Deheubarth a noddwr yr eisteddfod gyntaf y "
        "gwyddys amdani, ar 28 Ebrill 1197 a’i gladdu yma, ac mae ei ddelw’n gorwedd yn eil y côr.[[cite:g50-lloyd2-rhys1197]] "
        "Adeg diddymu’r mynachlogydd dygwyd gweddillion Edmwnd Tudur, tad Harri VII, o’r Brodyr Llwydion yng Nghaerfyrddin a’u "
        "gosod yn y presbyteri, mewn beddrod allor a ddarparwyd gan Harri VIII. Felly mae tad y brenin Tuduraidd cyntaf yn "
        "gorwedd o flaen allor fawr eglwys Dewi.[[cite:g20-dwb-edmund,g11-cadw-stdavids]]",
        "Mae esgobion yn gorwedd yma hefyd: Henry de Gower yn ei sgrin, yr Esgob Morgan, a fu farw yn 1506, yng nghorff yr "
        "eglwys, a llawer eraill yn yr eiliau a’r capeli.[[cite:sdc-cadw-full]] Credai Lewis, yn ysgrifennu yn 1833, i "
        "Dyddewi gael mwy o esgobion nag unrhyw esgobaeth arall yn y deyrnas.[[cite:sdc-lewis-cathedral]]",
        "## Nash, Scott a’r Adferwyr",
        "Yn y ddeunawfed ganrif roedd yr hen eglwys mewn trafferth. Syrthiodd cromen Capel Mair yn 1775, ac yn 1793 ailgododd y pensaer John Nash y ffrynt gorllewinol yn ei ddull ei "
        "hun. Yn y bedwaredd ganrif ar bymtheg achubwyd yr eglwys gadeiriol. Rhwng 1862 a 1878 cryfhaodd Syr George Gilbert "
        "Scott yr adeilad, rhoi ffrynt gorllewinol yn ôl yn ysbryd y gwreiddiol Normanaidd, a pheintio toeau’r groesfa a’r "
        "presbyteri.[[cite:sdc-cadw-full,g11-cadw-stdavids]]",
        "Aeth ei fab John Oldrid Scott â’r gwaith yn ei flaen, a rhoddodd W. D. Caröe gromen garreg newydd i Gapel Mair rhwng "
        "1897 a 1903. Gosodwyd mosaigau gan Salviati a gwydr gan Hardman yn y pen dwyreiniol, a llanwyd ffenestr orllewinol "
        "newydd â gwydr lliw tua 1920.[[cite:sdc-cadw-full]] Oherwydd eu gofal, mae’r adeilad a ddechreuodd Peter de Leia yn "
        "1180 yn dal i sefyll yn gyfan.",
        "## Y Ddinas Leiaf",
        "Yr eglwys gadeiriol sy’n gwneud Tyddewi’n ddinas. Galwyd y lle bach hwn o ychydig strydoedd yn ddinas ers amser maith, ac ar 1 Mehefin 1995 adferwyd ei statws dinas, ac mae Tyddewi unwaith eto’n "
        "ddinas leiaf Prydain.[[cite:g11-stdavids-city,g11-visitwales-stdavids]] Yn 1982 daeth y Frenhines yma i’r Cablyd "
        "Brenhinol cyntaf erioed a gynhaliwyd yn Nhyddewi, a chyflwynodd y Deon fedal iddi i nodi’r dydd.[[cite:fin2-rct-maundy]]",
        "## Yr Eglwys Gadeiriol Heddiw",
        "Heddiw mae’r eglwys gadeiriol yn rhestredig Gradd I, fel prif eglwys gadeiriol Cymru a’r adeilad eglwysig canoloesol "
        "pwysicaf yn y wlad.[[cite:sdc-cadw-full]] Daw mwy na 300,000 o bobl i’r clos bob blwyddyn,[[cite:g74-bbc-sdpalace]] "
        "ac mae’r addoli’n parhau yn yr eglwys lle bu mynachod Dewi gynt yn trin y caeau â’u dwylo eu hunain.",
        "Pan af i lawr y grisiau i’r cwm, heibio i’r hen dŵr cloch a’r porth, a gweld yr eglwys hir lwyd yn gorwedd "
        "yn ei phant a’r plas adfeiliedig y tu hwnt, meddyliaf am bawb a ddaeth y ffordd hon o’r blaen: Dewi a’i fynachod, "
        "Asser ar ei ffordd i lys Alfred, Sulien a Rhygyfarch wrth eu llyfrau, yr Arglwydd Rhys yn cael ei gludo i’w orffwys, "
        "a’r rhesi hir o bererinion yn cerdded at y greirfa. Drwy gyrchoedd a thân, tŵr a syrthiodd a daeargryn, cadwodd "
        "Tyddewi’r ffydd. Mae’n dal i wneud y pethau bychain, fel y gofynnodd Dewi, ac mae’n dal i sefyll wrth galon Cymru.",
    ],
)
