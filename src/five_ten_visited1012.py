# -*- coding: utf-8 -*-
"""Ten-minute top-ups for four pages people were reading on 10 December 2026 (Ifan, 10 Dec: grow the visited short
pages now): Shirley Bassey, Sir Henry Morgan, Morriston and Neath. Each list carries on after the page's earlier
top-up, in date order where it can, so the page still reads as one story."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_BBCW = ("BBC Wales Music", "BBC Wales Music")
_c("tv-bbc-bassey-bio", ("BBC Wales Music", "BBC Wales Music"), "Shirley Bassey: biography", _BBCW,
   ("Born on 8 January 1937 in Tiger Bay, the seventh child of Henry and Eliza Bassey; her father a seaman from Nigeria, "
    "her mother from the north of England; left school in 1952 to work in a factory and began singing the next year; left "
    "Cardiff for London in 1955 after being discovered by the bandleader Jack Hylton; The Banana Boat Song reached the top "
    "ten early in 1957, followed by Kiss Me, Honey Honey, Kiss Me; Goldfinger in October 1964 was a hit on both sides of "
    "the Atlantic; later hits I (Who Have Nothing), Big Spender, No Regrets, Something; songs by Andrew Lloyd Webber, Janis "
    "Ian and Stephen Sondheim; History Repeating (1997) with the Propellerheads of Bath brought her a new generation of "
    "dance fans as she turned sixty; Diamonds Are Forever: The Remix Album (2000) with Groove Armada, Nightmares on Wax "
    "and Mantronix; she topped the bill at the opening of the Welsh Assembly in 1999; in 2007 The Living Tree entered the "
    "singles chart at 37, fifty years, two months and eighteen days after her first chart single, the longest chart "
    "career in history.",
    "Ganed 8 Ionawr 1937 yn Tiger Bay, seithfed plentyn Henry ac Eliza Bassey; ei thad yn forwr o Nigeria, ei mam o "
    "ogledd Lloegr; gadawodd yr ysgol yn 1952 i weithio mewn ffatri a dechrau canu’r flwyddyn wedyn; gadawodd Gaerdydd am "
    "Lundain yn 1955 wedi i’r arweinydd band Jack Hylton ei darganfod; cyrhaeddodd The Banana Boat Song y deg uchaf yn "
    "gynnar yn 1957, ac yna Kiss Me, Honey Honey, Kiss Me; bu Goldfinger ym mis Hydref 1964 yn llwyddiant ar ddwy ochr "
    "yr Iwerydd; llwyddiannau wedyn: I (Who Have Nothing), Big Spender, No Regrets, Something; caneuon gan Andrew Lloyd "
    "Webber, Janis Ian a Stephen Sondheim; daeth History Repeating (1997) gyda’r Propellerheads o Gaerfaddon â chenhedlaeth "
    "newydd o ddawnswyr ati pan oedd yn troi’n drigain; Diamonds Are Forever: The Remix Album (2000) gyda Groove Armada, "
    "Nightmares on Wax a Mantronix; hi oedd prif artist agoriad y Cynulliad yn 1999; yn 2007 aeth The Living Tree i’r "
    "siart senglau yn rhif 37, hanner can mlynedd, dau fis a deunaw diwrnod wedi ei sengl siart gyntaf, yr yrfa siart "
    "hwyaf erioed."),
   "https://www.bbc.co.uk/wales/music/sites/shirley-bassey/pages/biography.shtml")
_c("tv-bbc-bassey-aily", ("BBC Wales Music", "BBC Wales Music"), "As I Love You", _BBCW,
   ("As I Love You, recorded with Wally Stott and His Orchestra, was first the other side of Hands Across the Sea, which "
    "was thought the likelier hit; it became the more popular, helped by an appearance at the London Palladium; it "
    "charted first in December 1958, stayed at number one for four weeks and was the very first number one by a Welsh "
    "artist.",
    "Roedd As I Love You, a recordiwyd gyda Wally Stott a’i Gerddorfa, ar ochr arall Hands Across the Sea i ddechrau, a "
    "honno a gredid fyddai’n llwyddo; As I Love You a ddaeth yn fwy poblogaidd, gyda help ymddangosiad yn y London "
    "Palladium; aeth i’r siart gyntaf ym mis Rhagfyr 1958, bu ar y brig am bedair wythnos, a hi oedd y rhif un cyntaf "
    "erioed gan artist o Gymru."),
   "https://www.bbc.co.uk/wales/music/sites/shirley-bassey/pages/as-i-love-you.shtml")
_c("tv-exq-maracaibo", ("Exquemelin", "Exquemelin"),
   "The Buccaneers of America (part II, the chapters on Maracaibo, 1669)",
   ("John Esquemeling (Alexandre Exquemelin), The Buccaneers of America, English translation of 1684, edition of 1914",
    "John Esquemeling (Alexandre Exquemelin), The Buccaneers of America, cyfieithiad Saesneg 1684, argraffiad 1914"),
   ("Don Alonso del Campo y Espinosa wrote from the royal ship Magdalen at the entry of the lake of Maracaibo on 24 April "
    "1669, offering to let Morgan pass if he gave up all he had taken; Morgan read the letter to his men in the "
    "market-place in French and English, and they answered that they would rather fight to the last drop of blood; one "
    "offered to destroy the biggest ship with twelve men in a fire-ship, its decks set with logs dressed as men in hats "
    "and caps and its port-holes filled with counterfeit cannon, English colours at the stern; on 30 April they found "
    "the Spanish fleet at anchor in the entry of the lake; at dawn the fire-ship grappled the great ship, which burned; "
    "the second was sunk by her own men near the castle, the third was taken; later, the day before they left, canoes "
    "rowed to the shore again and again as if landing men, who lay hidden in the boats on the way back, so that the "
    "castle moved its great guns to the land side; at night they drifted down on the ebb tide by moonlight without sail, "
    "spread their sails when level with the castle and were almost past before the guns could be brought round; they "
    "lost few men; before the battle Morgan made all his men swear to defend themselves to the last drop of blood without asking quarter; a captured pilot said the Supreme Council of State in Spain had sent six men-of-war into those seas to root out the English privateers; Morgan fired seven great guns at the castle as a farewell, and no shot answered; next day a great tempest forced them to anchor in five or six fathoms and then to put to sea in great danger, until it was spent; their companions who had gone to Cumaná with Captain Hansel failed and came home to Jamaica to be mocked by the men of Maracaibo.",
    "Ysgrifennodd Don Alonso del Campo y Espinosa o’r llong frenhinol Magdalen wrth fynedfa llyn Maracaibo ar 24 Ebrill "
    "1669, yn cynnig gadael i Morgan fynd heibio pe rhoddai’r cyfan a gymerodd yn ôl; darllenodd Morgan y llythyr i’w "
    "ddynion yn y farchnadfa yn Ffrangeg a Saesneg, ac atebasant y byddai’n well ganddynt ymladd hyd y diferyn olaf o "
    "waed; cynigiodd un ddinistrio’r llong fwyaf gyda deuddeg dyn mewn llong dân, a’i deciau’n llawn boncyffion wedi’u "
    "gwisgo fel dynion mewn hetiau a chapiau a’i thyllau gynnau’n llawn gynnau ffug, a lliwiau Lloegr ar y starn; ar 30 "
    "Ebrill cawsant lynges Sbaen wrth angor ym mynedfa’r llyn; ar doriad gwawr bachodd y llong dân yn y llong fawr, a "
    "losgodd; suddwyd yr ail gan ei dynion ei hun ger y castell, a chymerwyd y drydedd; yn ddiweddarach, y diwrnod cyn "
    "iddynt adael, rhwyfodd canŵod i’r lan dro ar ôl tro fel pe baent yn glanio dynion, a orweddai ynghudd yn y cychod "
    "ar y ffordd yn ôl, fel y symudodd y castell ei ynnau mawr i ochr y tir; yn y nos llithrasant i lawr ar drai yng "
    "ngolau’r lleuad heb hwyl, gan godi hwyliau pan oeddent gyferbyn â’r castell, a bron â bod heibio cyn y gellid troi’r "
    "gynnau; collasant ychydig o ddynion; cyn y frwydr gwnaeth Morgan i’w holl ddynion dyngu i amddiffyn eu hunain hyd y diferyn olaf o waed heb ofyn am drugaredd; dywedodd peilot a ddaliwyd fod Cyngor Gwladol Sbaen wedi anfon chwe llong ryfel i’r moroedd hynny i ddileu preifatîriaid Lloegr; taniodd Morgan saith gwn mawr at y castell i ffarwelio, ac nid atebodd un ergyd; drannoeth gorfododd tymestl fawr hwy i angori mewn pump neu chwe gwryd ac yna i fynd i’r môr mewn perygl mawr, nes iddi ostegu; methodd eu cymdeithion a aeth i Cumaná gyda’r Capten Hansel, a dod adref i Jamaica i gael eu gwawdio gan wŷr Maracaibo."),
   "https://archive.org/details/piratesofpanamao00exquuoft")
_c("tv-exq-bar", ("Exquemelin", "Exquemelin"),
   "The Buccaneers of America (part II, chapter 7: Morgan takes Maracaibo)",
   ("John Esquemeling (Alexandre Exquemelin), The Buccaneers of America, English translation of 1684, edition of 1914",
    "John Esquemeling (Alexandre Exquemelin), The Buccaneers of America, cyfieithiad Saesneg 1684, argraffiad 1914"),
   ("With seven ships missing, Morgan reviewed his men and found only about five hundred in eight ships, most of them "
    "small; a French captain who had been with Lolonois at Maracaibo knew all its entries and forces, and Morgan resolved "
    "on it; at Aruba, about twelve leagues west of Curaçao, he bought sheep, lambs and wood and sailed by night; at the "
    "bar of the lake the Spaniards fired from a new fort from morning till dark; that night Morgan found the fort "
    "deserted, with a lighted match left by a train of powder to blow it up, and snatched away the match within a "
    "quarter of an hour, saving his own and his companions’ lives; they nailed sixteen guns of twelve to twenty-four "
    "pounds; the water being low over a bank at the entry of the lake, they went on in canoes and small boats.",
    "Gyda saith llong ar goll, adolygodd Morgan ei ddynion a chael dim ond tua phum cant mewn wyth llong, y rhan fwyaf yn "
    "fychain; roedd capten o Ffrancwr a fu gyda Lolonois ym Maracaibo yn gwybod ei holl fynedfeydd a’i lluoedd, a "
    "phenderfynodd Morgan arni; yn Aruba, tua deuddeg league i’r gorllewin o Curaçao, prynodd ddefaid, ŵyn a choed a "
    "hwylio liw nos; wrth far y llyn taniodd y Sbaenwyr o gaer newydd o’r bore hyd y nos; y noson honno cafodd Morgan y "
    "gaer yn wag, a matsien wedi’i chynnau ger llinell o bowdr i’w chwythu i fyny, a chipiodd y fatsien ymaith o fewn "
    "chwarter awr, gan achub ei fywyd ef a’i gymdeithion; hoeliasant un ar bymtheg o ynnau o ddeuddeg i bedwar pwys ar "
    "hugain; a’r dŵr yn isel dros fanc wrth fynedfa’r llyn, aethant ymlaen mewn canŵod a chychod bach."),
   "https://archive.org/details/piratesofpanamao00exquuoft")
_c("tv-wo-bassey-freedom", ("WalesOnline", "WalesOnline"), "Dame Shirley Bassey returns to Cardiff to receive freedom of the city",
   ("WalesOnline", "WalesOnline"),
   ("The 82-year-old became the first musician given the freedom of Cardiff, at City Hall, joining Nelson Mandela, four "
    "prime ministers, ten members of the royal family and Pope John Paul II; she said the honour was ‘up there with "
    "becoming a Dame. It’s probably more so because not many people get freedom of the city’; council leader Huw Thomas: "
    "‘Her voice has provided the soundtrack to key moments in the life of our city and of our nation’, and she was the "
    "first person from the arts to receive it; Adrian Robson: ‘You have never forgotten your Tiger Bay background. You’ve "
    "taken those roots with pride around the world’; praised for her charity work for the Royal Welsh College of Music "
    "and Drama and Noah’s Ark Children’s Hospital; she said: ‘I said I wasn’t going to cry and I did … I was like “did I do all that?”’; Huw Thomas: ‘I’m sure it won’t be the last.’",
    "Daeth y gantores 82 oed y cerddor cyntaf i gael rhyddid Caerdydd, yn Neuadd y Ddinas, gan ymuno â Nelson Mandela, "
    "pedwar prif weinidog, deg aelod o’r teulu brenhinol a’r Pab Ioan Pawl II; dywedodd fod yr anrhydedd ‘i fyny yno gyda "
    "dod yn Fonesig’, ac efallai’n fwy; dywedodd arweinydd y cyngor Huw Thomas fod ei llais wedi rhoi trac sain i "
    "eiliadau allweddol ym mywyd y ddinas a’r genedl, a hi oedd y person cyntaf o’r celfyddydau i’w gael; dywedodd Adrian "
    "Robson nad anghofiodd hi erioed ei chefndir yn Tiger Bay, a’i bod wedi mynd â’r gwreiddiau hynny gyda balchder o "
    "gwmpas y byd; canmolwyd ei gwaith elusennol dros Goleg Brenhinol Cerdd a Drama Cymru ac Ysbyty Plant Arch Noa."),
   "https://www.walesonline.co.uk/lifestyle/showbiz/shirley-bassey-cardiff-freedom-dame-16294322")
_c("tv-bbc-bassey-stamps", ("BBC News", "BBC News"), "Stamps honour Dame Shirley Bassey’s 70-year career (7 September 2023)",
   ("BBC News", "BBC News"),
   ("Royal Mail released a set of twelve stamps, the first set for a female solo singer: eight show her performances over "
    "seventy years and four, in black and white, her recording and rehearsal sessions; she said she ‘would never have "
    "dreamed that one day my face would be on a stamp’; she toured theatres and revues until she signed with Philips and "
    "had the number one As I Love You in 1959; CBE in 1994 and DBE in 1999; David Gold of Royal Mail: ‘For seven decades Dame Shirley Bassey has captivated fans across the world with her distinctive and powerful voice.’",
    "Cyhoeddodd y Post Brenhinol set o ddeuddeg stamp, y set gyntaf i gantores unigol: mae wyth yn dangos ei "
    "pherfformiadau dros saith deg mlynedd a phedwar, mewn du a gwyn, ei sesiynau recordio ac ymarfer; dywedodd na "
    "freuddwydiodd erioed y byddai ei hwyneb ar stamp un diwrnod; teithiodd theatrau a sioeau nes arwyddo gyda Philips a "
    "chael y rhif un As I Love You yn 1959; CBE yn 1994 a DBE yn 1999."),
   "https://www.bbc.com/news/articles/c8v5yl6p23zo")
_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_c("tv-lewis-llangyfelach", ("Lewis, 1849", "Lewis, 1849"), "Llangyvelach (Llan-gyfelach)", _LEWIS,
   ("A parish partly within the borough of Swansea, 9,394 people; about the year 990 Hywel, prince of south Wales, and "
    "his nephew Edwin ravaged the lands of Ithel, prince of Glamorgan, and on their way home were met at Cors Einion in "
    "this parish by Hywel, Ithel’s brother, who raised the country behind them, routed them and won back the plunder; "
    "the parish runs more than ten miles and covers 27,305 acres, taking in the western side of the Swansea valley up to "
    "Pontardawe; on that base-line lie Morriston, Clydach and Pontardawe, Morriston having ‘the aspect of a "
    "manufacturing population’; Clasemont had been taken down; the copper works gave work to more than 1,500 men and the "
    "collieries to 2,000; the Swansea canal runs up the western bank of the Tawe; an act of 1847 for the Swansea and "
    "Amman Junction Railway; townships of Higher and Lower Clâs, Upper and Lower Mawr, Upper and Lower Pen Derwi and Upper and Lower Rhwngdwy Clydach; an elegant black marble cenotaph in the Penlle’rgaer family chapel of the church; a fair on 1 March in the village of Llangyfelach; the church of St Cyfelach, with its old "
    "tower standing apart from the nave; a separate incumbency at Morriston; chapels of the Independents, Baptists, "
    "Calvinistic Methodists and Unitarians; eighteen Sunday schools in the parish; Penlle’rgaer the one seat worth notice; the Pontardawe tin works, built about fourteen years before, employed about 140 people, made about 2,000 boxes of tinplates a month, and paid all wages in cash, over £500 a month; Lewis Thomas in 1642 left Tir Bach and £20 for the poor at Christmas Eve; Mary Williams in 1733 left £2 a year for a free school in Rhwngdwy Clydach, paid to a schoolmaster at Gellionnen until 1808; Mary Rogers in 1789 gave £500 to clothe six men and six women at Christmas.",
    "Plwyf yn rhannol o fewn bwrdeistref Abertawe, 9,394 o bobl; tua’r flwyddyn 990 anrheithiodd Hywel, tywysog y de, "
    "a’i nai Edwin diroedd Ithel, tywysog Morgannwg, ac ar eu ffordd adref fe’u cyfarfuwyd yng Nghors Einion yn y plwyf "
    "hwn gan Hywel, brawd Ithel, a gododd y wlad y tu ôl iddynt, a’u trechu ac ennill yr ysbail yn ôl; mae’r plwyf dros "
    "ddeng milltir o hyd ac yn 27,305 erw, gan gynnwys ochr orllewinol Cwm Tawe hyd Bontardawe; ar y llinell honno mae "
    "Treforys, Clydach a Phontardawe, a golwg ‘poblogaeth weithfaol’ ar Dreforys; roedd Clasemont wedi’i dynnu i lawr; "
    "rhoddai’r gweithiau copr waith i dros 1,500 o ddynion a’r glofeydd i 2,000; mae camlas Abertawe’n rhedeg ar hyd "
    "glan orllewinol Tawe; deddf 1847 ar gyfer Rheilffordd Gyswllt Abertawe ac Aman; trefgorddau’r Clâs Uchaf ac Isaf, y Mawr Uchaf ac Isaf, Pen-derwi Uchaf ac Isaf a Rhwng-dwy-Clydach Uchaf ac Isaf; cofeb gain o farmor du yng nghapel teulu Penlle’rgaer yn yr eglwys; ffair ar 1 Mawrth ym mhentref "
    "Llangyfelach; eglwys Sant Cyfelach, a’i hen dŵr yn sefyll ar wahân i’r corff; bywoliaeth ar wahân yn Nhreforys; "
    "capeli’r Annibynwyr, y Bedyddwyr, y Methodistiaid Calfinaidd a’r Undodiaid; deunaw ysgol Sul yn y plwyf; Penlle’rgaer yr unig blasty gwerth sôn amdano; gwaith tun Pontardawe, a godwyd tua phedair blynedd ar ddeg ynghynt, yn cyflogi tua 140, yn gwneud tua 2,000 o focsys tunplat y mis, ac yn talu’r holl gyflogau mewn arian parod, dros £500 y mis; gadawodd Lewis Thomas yn 1642 Dir Bach a £20 i’r tlodion ar noswyl Nadolig; gadawodd Mary Williams yn 1733 £2 y flwyddyn at ysgol rydd yn Rhwng-dwy-Clydach, a delid i ysgolfeistr yng Ngellionnen hyd 1808; rhoddodd Mary Rogers yn 1789 £500 i ddilladu chwe dyn a chwe gwraig adeg y Nadolig."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp56-69")
_c("tv-lewis-swansea", ("Lewis, 1849", "Lewis, 1849"), "Swansea", _LEWIS,
   ("The Swansea canal, under an act of 1794, was completed in 1798; it runs seventeen miles up the Tawe valley, past "
    "Landore and the copper works at Morriston, crosses the Twrch by an aqueduct of four arches and ends at Hen Neuadd in "
    "Ystradgynlais; works built one after another: Landore, then the Forest, White Rock, Middle Bank, Upper Bank, Ynis, Rose and Hafod; "
    "in full operation in 1849: the Rose, Landore, Upper Bank, Hafod, Middle Bank, Morfa and White Rock; the Swansea valley the chief seat of the copper trade of Great Britain; ore mainly from Cornwall and South "
    "America; foreign ore first imported in 1827, the first cargo of Australian ore in 1846; in 1847 Cornwall and Devon "
    "produced 155,985 tons of ore, most of it smelted at Swansea, and the eight copper companies bought 47,611 tons of "
    "Irish, Welsh and foreign ore; villages arose near all these works; besides these there were copper furnaces at or near Neath, Llanelli and Aberavon, all within twelve miles of Swansea; the town with its copper district had between 35,000 and 40,000 people.",
    "Cwblhawyd camlas Abertawe, dan ddeddf 1794, yn 1798; rhed am ddwy filltir ar bymtheg i fyny Cwm Tawe, heibio i "
    "Landŵr a’r gweithiau copr yn Nhreforys, croesi’r Twrch ar draphont o bedwar bwa a gorffen yn Hen Neuadd, "
    "Ystradgynlais; gweithiau a godwyd y naill ar ôl y llall: Glandŵr, yna’r Fforest, White Rock, Middle Bank, Upper Bank, Ynys, Rose a’r Hafod; "
    "yn llawn waith yn 1849: Rose, Glandŵr, Upper Bank, yr Hafod, Middle Bank, Morfa a White Rock; Cwm Tawe oedd prif gartref masnach gopr Prydain Fawr; mwyn yn bennaf o Gernyw a De America; "
    "mewnforiwyd mwyn tramor gyntaf yn 1827, y llwyth cyntaf o fwyn Awstralia yn 1846; yn 1847 cynhyrchodd Cernyw a "
    "Dyfnaint 155,985 tunnell o fwyn, y rhan fwyaf wedi’i doddi yn Abertawe, a phrynodd yr wyth cwmni copr 47,611 "
    "tunnell o fwyn Gwyddelig, Cymreig a thramor; codwyd pentrefi ger yr holl weithiau hyn; heblaw’r rhain roedd ffwrneisi copr yng Nghastell-nedd neu’n agos ati, yn Llanelli ac yn Aberafan, i gyd o fewn deuddeng milltir i Abertawe; roedd gan y dref a’i hardal gopr rhwng 35,000 a 40,000 o bobl."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp374-384")
_c("tv-dwb-morris", ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"),
   "Morris, Robert (died 1768), industrialist",
   ("Robert Thomas Jenkins, Dictionary of Welsh Biography, National Library of Wales",
    "Robert Thomas Jenkins, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("In 1727 Robert Morris joined Richard Lockwood and Edward Gibbon in buying a copper works at Landore (Glandŵr), "
    "Swansea; they had works afterwards at Llangyfelach and Forest, with brass-wire mills and collieries; he lived at "
    "Clasemont; his son Sir John Morris (1745–1819) is credited with building the village of Morriston, planned by "
    "William Edwards of Eglwysilan.",
    "Yn 1727 ymunodd Robert Morris â Richard Lockwood ac Edward Gibbon i brynu gwaith copr yng Nglandŵr, Abertawe; "
    "wedyn bu ganddynt weithiau yn Llangyfelach a’r Fforest, gyda melinau gwifren bres a glofeydd; trigai yn Clasemont; "
    "priodolir codi pentref Treforys i’w fab Syr John Morris (1745–1819), a’i gynllunio i William Edwards o Eglwysilan."),
   "https://biography.wales/article/s-MORR-ROB-1768")
_c("tv-dwb-mackworth", ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"),
   "Mackworth, Sir Humphrey (1657 – 1727), industrialist and politician",
   ("David Williams, Dictionary of Welsh Biography, National Library of Wales",
    "David Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Born January 1657 at Betton Grange, Shropshire; knighted 15 January 1683; in 1686 married Mary, daughter and heiress "
    "of Sir Herbert Evans of the Gnoll, Neath, and settled at Neath; her grandfather David Evans and her father had leases "
    "that gave them almost a monopoly of coal working there, which Mackworth developed; copper had been smelted at Neath "
    "in the late sixteenth century, with local coal; he may have smelted there by 1695; in 1698 he bought Sir Carbery "
    "Pryse’s mining interests in Cardiganshire for £16,440 and formed the Company of Mine Adventurers, chartered 1704; "
    "smelting grew fast at Neath, between the ores of Cardiganshire and Cornwall; the company failed in 1709; smelting "
    "continued at Neath until his death; member for Cardiganshire 1701–1705 and 1710–1713; one of the four laymen who "
    "helped Dr Thomas Bray found the SPCK on 8 March 1699; in 1706 his company paid £20 a year towards a charity school at Neath (and one at Esgair Hir); on 17 September 1719, finding it hard to get a schoolmaster at Neath, he suggested to the SPCK an ‘itinerant master’ to start new schools and train ushers; died 25 August 1727; his son Herbert (1687–1765) sat for Cardiff 1739–1765 and his grandson Sir Herbert (1737–1791) 1765–1790, fifty-one years between them.",
    "Ganed Ionawr 1657 yn Betton Grange, swydd Amwythig; urddwyd yn farchog 15 Ionawr 1683; yn 1686 priododd Mary, merch "
    "ac aeres Syr Herbert Evans o’r Gnoll, Castell-nedd, ac ymsefydlu yng Nghastell-nedd; roedd gan ei thaid David Evans "
    "a’i thad brydlesi a roddai iddynt bron fonopoli ar weithio glo yno, a datblygodd Mackworth hwy; toddwyd copr yng "
    "Nghastell-nedd ddiwedd yr unfed ganrif ar bymtheg, â glo lleol; efallai iddo doddi yno erbyn 1695; yn 1698 prynodd "
    "fuddiannau mwyngloddio Syr Carbery Pryse yng Ngheredigion am £16,440 a ffurfio Cwmni’r Mine Adventurers, a gafodd "
    "siarter yn 1704; tyfodd y toddi’n gyflym yng Nghastell-nedd, rhwng mwynau Ceredigion a Chernyw; methodd y cwmni yn "
    "1709; parhaodd y toddi yng Nghastell-nedd hyd ei farw; aelod dros Geredigion 1701–1705 a 1710–1713; un o’r pedwar "
    "lleygwr a helpodd Dr Thomas Bray i sefydlu’r SPCK ar 8 Mawrth 1699; yn 1706 talai ei gwmni £20 y flwyddyn at ysgol elusennol yng Nghastell-nedd (ac un yn Esgair Hir); ar 17 Medi 1719, gan ei bod yn anodd cael ysgolfeistr yng Nghastell-nedd, awgrymodd i’r SPCK ‘feistr teithiol’ i gychwyn ysgolion newydd a hyfforddi athrawon cynorthwyol; bu farw 25 Awst 1727; eisteddodd ei fab Herbert (1687–1765) dros Gaerdydd 1739–1765 a’i ŵyr Syr Herbert (1737–1791) 1765–1790, un mlynedd ar ddeg a deugain rhyngddynt."),
   "https://biography.wales/article/s-MACK-HUM-1657")


# ================================================================ people/shirley-bassey
ADD["person:shirley-bassey"] = dict(
    en=[
        "## Who Discovered Shirley Bassey?",
        "The girl from the Bay was born on 8 January 1937, the seventh child of Henry and Eliza Bassey. Her father was a "
        "seaman from Nigeria and her mother came from the north of England. She left school in 1952 to work in a factory, "
        "and the next year she began to sing for a living.[[cite:tv-bbc-bassey-bio]]",
        "The man who saw what she could become was the bandleader Jack Hylton. He discovered her in 1955, and that year she "
        "left Cardiff for London.[[cite:tv-bbc-bassey-bio]] The Banana Boat Song took her into the top ten early in 1957, "
        "and Kiss Me, Honey Honey, Kiss Me followed it.[[cite:tv-bbc-bassey-bio]]",
        "## The Other Side of the Record",
        "Her first number one very nearly never happened. As I Love You, recorded with Wally Stott and His Orchestra, was "
        "put out on the other side of a song called Hands Across the Sea, which everyone expected to be the hit. The "
        "public chose otherwise. After she sang at the London Palladium, it was As I Love You that people asked for. It "
        "entered the chart in December 1958, climbed to the top and stayed there for four weeks: the very first number "
        "one by a singer from Wales.[[cite:tv-bbc-bassey-aily]]",
        "## Goldfinger Across the Atlantic",
        "In America she was already filling cabaret rooms, but the charts there were harder to win. Goldfinger changed "
        "that. In October 1964 the theme of the third James Bond film became a hit on both sides of the Atlantic, her "
        "voice riding over John Barry’s great brass score.[[cite:tv-bbc-bassey-bio]] I (Who Have Nothing), Big Spender and "
        "No Regrets kept her in the charts through the 1960s, and in the 1970s she sang songs by Andrew Lloyd Webber, "
        "Janis Ian and Stephen Sondheim, and made her own the Beatles’ Something.[[cite:tv-bbc-bassey-bio]]",
        "## History Repeating",
        "In 1997, as she turned sixty, she came back in style. History Repeating, made with the Propellerheads of Bath, "
        "brought her to a new generation of dance fans. In 2000 her old hits were remade by Groove Armada, Nightmares on "
        "Wax and Mantronix for Diamonds Are Forever: The Remix Album, and the club crowds who had never heard As I Love You "
        "learned the voice of Tiger Bay.[[cite:tv-bbc-bassey-bio]]",
        "## Opening the Assembly, 1999",
        "She never forgot the country that made her. When the National Assembly for Wales was opened in 1999, Shirley "
        "Bassey topped the bill.[[cite:tv-bbc-bassey-bio]] The same year she stood in the middle of the new stadium in "
        "Cardiff in red, white and green,[[cite:g57-wo-bassey-freedom]] so the girl from the docks was there at both of the great Welsh occasions of "
        "1999.",
        "## Where Does the Voice Come From?",
        "She has always known that the voice was something rare. ‘Nobody’s doing what I do,’ she once said. ‘And the "
        "voice, sometimes it even takes me by surprise. I think, God, where does it come from?’[[cite:tv-bbc-bassey-bio]] "
        "The answer begins in the streets round the Cardiff docks, where a girl who sang instead of crying learned to fill "
        "a room with sound, in the pubs and working men’s clubs of the Bay, long before any orchestra played behind her.",
        "That voice has carried songs of every kind: the ballads of the musicals, the brass of the Bond films, the jazz, "
        "funk and soul she mixed into her records of the 1960s and 1970s, and the beats of the dance clubs.[[cite:"
        "tv-bbc-bassey-bio]] Through all of them it is the same voice, and Wales has heard in it the sound of Tiger Bay.",
        "## The Freedom of Cardiff",
        "Her own city gave her its highest honour. At a ceremony at City Hall, Shirley Bassey, then eighty-two, became the "
        "first musician, and the first person from the arts, to receive the freedom of Cardiff. She joined a roll that "
        "holds Nelson Mandela, four prime ministers, ten members of the royal family and Pope John Paul II.[[cite:"
        "tv-wo-bassey-freedom]]",
        "The leader of the council, Huw Thomas, said that her voice had ‘provided the soundtrack to key moments in the life "
        "of our city and of our nation’. The leader of the opposition, Adrian Robson, told her: ‘You "
        "have never forgotten your Tiger Bay background. You’ve taken those roots with pride around the world during your "
        "extraordinary career.’ For her, "
        "the honour stood beside her damehood, and perhaps above it, because not many people are given the freedom of the "
        "city. Her work for the Royal Welsh College of Music and Drama and for Noah’s Ark Children’s Hospital was praised "
        "that day as well. ‘I said I wasn’t going to cry and I did,’ she said afterwards. "
        "‘When they were reading (my achievements) all out that was it. I was like “did I do all that?”’[[cite:tv-wo-bassey-freedom]]",
        "## Her Face on a Stamp",
        "In September 2023 Royal Mail issued twelve stamps in her honour, the first set ever given to a female solo singer. "
        "Eight of them show her performing across seventy years, and four, in black and white, show her at work in the "
        "recording studio and in rehearsal. She said she ‘would never have dreamed that one day my face would be on a "
        "stamp’. For Royal Mail, David Gold said that for seven decades she had ‘captivated fans across the world with her "
        "distinctive and powerful voice’.[[cite:tv-bbc-bassey-stamps]] She had been made a CBE in 1994 and a Dame in 1999.[[cite:tv-bbc-bassey-stamps]]",
        "## Two Chart Records",
        "In 2007 her single The Living Tree entered the singles chart at number 37. Her first chart single had entered the chart "
        "fifty years, two months and eighteen days before, and with that she set a record in 2007: top forty singles in Britain "
        "across fifty years, from 1957 to 2007.[[cite:tv-bbc-bassey-bio]] A second record came in 2020, when her album I Owe It "
        "All To You made her the first female artist with a top forty album in seven consecutive decades.[[cite:g57-oc-bassey2020]] From the clubs of Cardiff to the "
        "Palladium, from Goldfinger to the dance floors of the 1990s, the voice of Tiger Bay has kept Wales in the charts "
        "for longer than anyone.",
    ],
    cy=[
        "## Pwy a Ddarganfu Shirley Bassey?",
        "Ganed y ferch o’r Bae ar 8 Ionawr 1937, seithfed plentyn Henry ac Eliza Bassey. Morwr o Nigeria oedd ei thad, a "
        "daeth ei mam o ogledd Lloegr. Gadawodd yr ysgol yn 1952 i weithio mewn ffatri, a’r flwyddyn wedyn dechreuodd ganu "
        "am ei bywoliaeth.[[cite:tv-bbc-bassey-bio]]",
        "Y gŵr a welodd beth y gallai hi fod oedd yr arweinydd band Jack Hylton. Fe’i darganfu yn 1955, a’r flwyddyn honno "
        "gadawodd Gaerdydd am Lundain.[[cite:tv-bbc-bassey-bio]] Aeth The Banana Boat Song â hi i’r deg uchaf yn gynnar yn "
        "1957, a dilynodd Kiss Me, Honey Honey, Kiss Me.[[cite:tv-bbc-bassey-bio]]",
        "## Ochr Arall y Record",
        "Bu bron i’w rhif un cyntaf beidio â digwydd o gwbl. Cyhoeddwyd As I Love You, a recordiwyd gyda Wally Stott a’i "
        "Gerddorfa, ar ochr arall cân o’r enw Hands Across the Sea, a phawb yn disgwyl mai honno fyddai’r llwyddiant. "
        "Dewisodd y cyhoedd yn wahanol. Wedi iddi ganu yn y London Palladium, As I Love You a ofynnai pobl amdani. Aeth i’r "
        "siart ym mis Rhagfyr 1958, dringo i’r brig ac aros yno am bedair wythnos: y rhif un cyntaf erioed gan gantores o "
        "Gymru.[[cite:tv-bbc-bassey-aily]]",
        "## Goldfinger ar Draws yr Iwerydd",
        "Yn America roedd hi eisoes yn llenwi ystafelloedd cabaret, ond roedd y siartiau yno’n anos eu hennill. Newidiodd "
        "Goldfinger hynny. Ym mis Hydref 1964 daeth thema trydedd ffilm James Bond yn llwyddiant ar ddwy ochr yr Iwerydd, "
        "a’i llais yn marchogaeth dros sgôr bres fawr John Barry.[[cite:tv-bbc-bassey-bio]] Cadwodd I (Who Have Nothing), "
        "Big Spender a No Regrets hi yn y siartiau drwy’r 1960au, ac yn y 1970au canodd ganeuon gan Andrew Lloyd Webber, "
        "Janis Ian a Stephen Sondheim, a gwneud Something y Beatles yn eiddo iddi hi ei hun.[[cite:tv-bbc-bassey-bio]]",
        "## History Repeating",
        "Yn 1997, a hithau’n troi’n drigain, daeth yn ôl mewn steil. Daeth History Repeating, a wnaed gyda’r Propellerheads "
        "o Gaerfaddon, â hi at genhedlaeth newydd o ddawnswyr. Yn 2000 ail-luniwyd ei hen ganeuon gan Groove Armada, "
        "Nightmares on Wax a Mantronix ar gyfer Diamonds Are Forever: The Remix Album, a dysgodd tyrfaoedd y clybiau na "
        "chlywsent erioed As I Love You lais Tiger Bay.[[cite:tv-bbc-bassey-bio]]",
        "## Agor y Cynulliad, 1999",
        "Nid anghofiodd hi erioed y wlad a’i gwnaeth. Pan agorwyd Cynulliad Cenedlaethol Cymru yn 1999, Shirley Bassey oedd "
        "prif artist y noson.[[cite:tv-bbc-bassey-bio]] Yr un flwyddyn safodd yng nghanol y stadiwm newydd yng Nghaerdydd "
        "mewn coch, gwyn a gwyrdd,[[cite:g57-wo-bassey-freedom]] felly roedd y ferch o’r dociau yno ar ddau achlysur mawr Cymreig 1999.",
        "## O Ble Daw’r Llais?",
        "Mae hi wedi gwybod erioed fod y llais yn rhywbeth prin. ‘Does neb yn gwneud yr hyn rydw i’n ei wneud,’ meddai unwaith. "
        "‘A’r llais, weithiau mae hyd yn oed yn fy synnu i. Rwy’n meddwl, Dduw, o ble mae’n dod?’[[cite:tv-bbc-bassey-bio]] "
        "Mae’r ateb yn dechrau yn y strydoedd o gwmpas dociau Caerdydd, lle dysgodd merch a ganai yn lle crio lenwi ystafell "
        "â sain, yn nhafarnau a chlybiau gweithwyr y Bae, ymhell cyn i unrhyw gerddorfa chwarae y tu ôl iddi.",
        "Mae’r llais hwnnw wedi cario caneuon o bob math: baledi’r sioeau cerdd, pres ffilmiau Bond, y jazz, y ffync a’r soul "
        "a gymysgodd yn ei recordiau yn y 1960au a’r 1970au, a curiadau’r clybiau dawns.[[cite:tv-bbc-bassey-bio]] Drwyddynt "
        "i gyd yr un llais ydyw, a chlywodd Cymru ynddo sŵn Tiger Bay.",
        "## Rhyddid Caerdydd",
        "Rhoddodd ei dinas ei hun ei hanrhydedd uchaf iddi. Mewn seremoni yn Neuadd y Ddinas, daeth Shirley Bassey, a "
        "hithau’n wyth deg dwy, y cerddor cyntaf, a’r person cyntaf o’r celfyddydau, i gael rhyddid Caerdydd. Ymunodd â "
        "rhestr sy’n cynnwys Nelson Mandela, pedwar prif weinidog, deg aelod o’r teulu brenhinol a’r Pab Ioan Pawl II.[[cite:"
        "tv-wo-bassey-freedom]]",
        "Dywedodd arweinydd y cyngor, Huw Thomas, fod ei llais wedi rhoi trac sain i eiliadau allweddol ym mywyd y ddinas a’r "
        "genedl. Dywedodd arweinydd yr wrthblaid, Adrian Robson, wrthi: ‘You have never forgotten your Tiger "
        "Bay background. You’ve taken those roots with pride around the world during your extraordinary career.’ Iddi hi, safai’r anrhydedd ochr yn ochr â’i "
        "theitl Bonesig, ac efallai uwch ei ben, am mai ychydig o bobl a gaiff ryddid y ddinas. Canmolwyd hefyd y diwrnod "
        "hwnnw ei gwaith dros Goleg Brenhinol Cerdd a Drama Cymru ac Ysbyty Plant Arch Noa. ‘I said I wasn’t going to cry and I did,’ meddai wedyn. "
        "‘When they were reading (my achievements) all out that was it. I was like “did I do all that?”’[[cite:tv-wo-bassey-freedom]]",
        "## Ei Hwyneb ar Stamp",
        "Ym mis Medi 2023 cyhoeddodd y Post Brenhinol ddeuddeg stamp er anrhydedd iddi, y set gyntaf erioed i gantores "
        "unigol. Mae wyth ohonynt yn ei dangos yn perfformio dros saith deg mlynedd, a phedwar, mewn du a gwyn, yn ei dangos "
        "wrth ei gwaith yn y stiwdio recordio ac mewn ymarfer. Dywedodd na freuddwydiodd erioed y byddai ei hwyneb ar stamp "
        "un diwrnod. Dros y Post Brenhinol, dywedodd David Gold ei bod hi ers saith degawd wedi swyno cefnogwyr ledled y byd "
        "â’i llais nodedig a phwerus.[[cite:tv-bbc-bassey-stamps]] Fe’i gwnaed yn CBE yn 1994 ac yn Fonesig yn 1999.[[cite:"
        "tv-bbc-bassey-stamps]]",
        "## Dwy Record Siart",
        "Yn 2007 aeth ei sengl The Living Tree i’r siart senglau yn rhif 37. Roedd ei sengl siart gyntaf wedi mynd i’r siart "
        "hanner can mlynedd, dau fis a deunaw diwrnod cyn hynny, a chyda hynny gosododd record yn 2007: senglau yn neugain uchaf "
        "Prydain dros hanner can mlynedd, o 1957 hyd 2007.[[cite:tv-bbc-bassey-bio]] Daeth ail record yn 2020, pan wnaeth ei "
        "halbwm I Owe It All To You hi’r artist benywaidd gyntaf i gael albwm yn y deugain uchaf mewn saith degawd yn olynol.[[cite:g57-oc-bassey2020]] O glybiau Caerdydd i’r Palladium, o "
        "Goldfinger i loriau dawns y 1990au, mae llais Tiger Bay wedi cadw Cymru yn y siartiau yn hwy na neb.",
    ],
)


# ================================================================ people/henry-morgan
ADD["person:henry-morgan"] = dict(
    en=[
        "## The Lit Match at the Bar",
        "Two years before Panama, Morgan had already shown the daring that made his name. Early in 1669 he found himself "
        "with only eight ships, most of them small, and about five hundred men, for seven of his fleet had failed to join "
        "him. A French captain who had been at Maracaibo before knew every entry, passage and fort of the place, and on his "
        "advice Morgan set his course for it. He stopped at Aruba, west of Curaçao, to buy sheep, lambs and wood for the "
        "fleet, and sailed on by night so that no one could see which way he went.[[cite:tv-exq-bar]]",
        "At the bar of the lake the Spaniards had built a new fort, and they fired on his boats from morning till dark. "
        "That night Morgan crept up to it and found it empty. The garrison had gone, and had left a lighted match burning "
        "beside a train of powder, to blow up the fort and everyone in it. Morgan found it within a quarter of an hour and "
        "snatched the match away, saving his own life and the lives of his men. They took the powder and muskets, nailed "
        "the sixteen great guns, and, as the water over the bank was too low for the ships, went on into the lake in canoes "
        "and small boats.[[cite:tv-exq-bar]]",
        "## What Happened at Maracaibo?",
        "So Morgan’s men came into the great lake of Maracaibo, on the coast of what is now Venezuela, and took the town. "
        "But while they were "
        "there, three Spanish men-of-war came up and anchored in the narrow entry of the lake, under a castle whose guns had "
        "been mounted again. He was shut in.[[cite:tv-exq-maracaibo]]",
        "On 24 April 1669 the Spanish admiral, Don Alonso del Campo y Espinosa, wrote to him from the royal ship Magdalen. "
        "If Morgan gave up everything he had taken, he would be let go home; if not, every man would be put to the sword. "
        "Morgan called his men together in the market-place and read them the letter in French and in English, and asked "
        "what they would do. They answered with one voice that they would rather fight to the last drop of blood than give "
        "up what they had won.[[cite:tv-exq-maracaibo]]",
        "## The Fire-Ship",
        "One of the men offered a plan. He would destroy the biggest Spanish ship with only twelve men, using a fire-ship "
        "made from a vessel they had taken. So that the Spaniards would not know her for what she was, her decks were set "
        "with logs of wood dressed as men, in hats and caps and armed with swords and muskets. Her gun-ports were filled "
        "with counterfeit cannon, and English colours were hung at her stern, so that she looked like one of Morgan’s best "
        "men-of-war going in to fight. They packed her with pitch, tar and brimstone, and laid powder under every false "
        "gun.[[cite:tv-exq-maracaibo]]",
        "On 30 April they found the Spanish fleet at anchor in the middle of the entry, and waited through the night almost "
        "within shot. At dawn the fire-ship sailed in ahead of the rest and grappled the great ship. The Spaniards saw the "
        "trick too late. The flames took her timbers and rigging, and she burned and sank. The second ship ran for the "
        "castle and was sunk by her own crew, and the third was taken.[[cite:tv-exq-maracaibo]]",
        "Before they sailed, Morgan had made every man swear to fight to the last drop of blood and never ask for quarter. "
        "From a pilot taken out of the water after the battle he learned how great the danger had been: the Supreme Council "
        "of State in Spain had sent six men-of-war into those seas for no other purpose than to root out the English "
        "privateers.[[cite:tv-exq-maracaibo]]",
        "## Out Past the Castle by Moonlight",
        "The castle still held the way out, so Morgan used a trick of a different kind. On the day before he meant to "
        "leave, his canoes rowed to the shore again and again, as if landing men for an attack. On the way back the men lay "
        "hidden in the bottom of the boats, and only two or three could be seen rowing. The garrison was sure an assault "
        "was coming from the land, and moved its great guns to that side.[[cite:tv-exq-maracaibo]]",
        "That night Morgan’s ships weighed anchor and, without a sail set, let the ebbing tide carry them quietly down by "
        "moonlight. When they were level with the castle they spread every sail at once. The Spaniards dragged their guns "
        "back across the walls, but with a good wind behind them the ships were almost past before the guns could hurt "
        "them, and few men were lost. As he went, Morgan fired seven great guns at the castle by way of farewell. Not a "
        "single shot answered.[[cite:tv-exq-maracaibo]]",
        "Even then the sea was not finished with them. The next day a great storm forced the fleet to anchor in five or six "
        "fathoms of water, and as it grew worse they had to weigh again and put out to sea, in great danger of being driven "
        "ashore. At last the storm blew itself out. Other crews who had parted from Morgan and tried their luck at Cumaná "
        "came home to Jamaica with nothing, and Morgan’s men, back from Maracaibo, laughed at them.[[cite:tv-exq-maracaibo]]",
        "## A Prisoner, Then a Knight",
        "Panama made Morgan famous, but it also embarrassed the government in London, which was making peace with Spain. "
        "Governor Modyford was recalled, and his successor turned against the use of privateers to defend Jamaica. Morgan "
        "soon followed Modyford to England as a prisoner.[[cite:pt-hmorgan-dwb]]",
        "He did not stay one for long. The man from Llanrhymni soon won the favour of King Charles II, and on 23 January "
        "1674 he was made deputy governor of the island he had defended.[[cite:pt-hmorgan-dwb]] The prisoner had come home "
        "a knight, and the Welsh admiral of the Caribbean went back to Jamaica to govern it.",
    ],
    cy=[
        "## Y Fatsien Gynnau wrth y Bar",
        "Ddwy flynedd cyn Panama, roedd Morgan eisoes wedi dangos y beiddgarwch a wnaeth ei enw. Yn gynnar yn 1669 nid oedd "
        "ganddo ond wyth llong, y rhan fwyaf yn fychain, a thua phum cant o ddynion, oherwydd methodd saith o’i lynges ag "
        "ymuno ag ef. Roedd capten o Ffrancwr a fu ym Maracaibo o’r blaen yn gwybod pob mynedfa, llwybr a chaer yno, ac ar ei "
        "gyngor ef troes Morgan ei gwrs tuag yno. Arhosodd yn Aruba, i’r gorllewin o Curaçao, i brynu defaid, ŵyn a choed i’r "
        "llynges, a hwylio ymlaen liw nos fel na allai neb weld pa ffordd yr âi.[[cite:tv-exq-bar]]",
        "Wrth far y llyn roedd y Sbaenwyr wedi codi caer newydd, a thaniasant at ei gychod o’r bore hyd y nos. Y noson honno "
        "sleifiodd Morgan ati a’i chael yn wag. Roedd y garsiwn wedi mynd, a gadael matsien ynghyn wrth linell o bowdr, i "
        "chwythu’r gaer a phawb ynddi i fyny. Cafodd Morgan hyd iddi o fewn chwarter awr a chipio’r fatsien ymaith, gan "
        "achub ei fywyd ei hun a bywydau ei ddynion. Cymerasant y powdr a’r mysgedi, hoelio’r un ar bymtheg o ynnau mawr, "
        "ac, am fod y dŵr dros y banc yn rhy isel i’r llongau, aethant ymlaen i’r llyn mewn canŵod a chychod bach.[[cite:"
        "tv-exq-bar]]",
        "## Beth Ddigwyddodd ym Maracaibo?",
        "Felly daeth dynion Morgan i lyn mawr Maracaibo, ar arfordir yr hyn sy’n Venezuela heddiw, a chipio’r dref. Ond tra "
        "oeddent yno, daeth "
        "tair llong ryfel Sbaenaidd i fyny a bwrw angor ym mynedfa gul y llyn, dan gastell yr oedd ei ynnau wedi’u gosod yn "
        "ôl. Roedd wedi’i gau i mewn.[[cite:tv-exq-maracaibo]]",
        "Ar 24 Ebrill 1669 ysgrifennodd y llyngesydd Sbaenaidd, Don Alonso del Campo y Espinosa, ato o’r llong frenhinol "
        "Magdalen. Pe rhoddai Morgan bopeth a gymerodd yn ôl, câi fynd adref; os na, rhoddid pob dyn i’r cleddyf. Galwodd "
        "Morgan ei ddynion ynghyd yn y farchnadfa a darllen y llythyr iddynt yn Ffrangeg ac yn Saesneg, a gofyn beth a "
        "wnaent. Atebasant ag un llais y byddai’n well ganddynt ymladd hyd y diferyn olaf o waed na rhoi’r gorau i’r hyn a "
        "enillwyd.[[cite:tv-exq-maracaibo]]",
        "## Y Llong Dân",
        "Cynigiodd un o’r dynion gynllun. Dinistriai’r llong Sbaenaidd fwyaf gyda dim ond deuddeg dyn, gan ddefnyddio llong "
        "dân wedi’i gwneud o long a gipiwyd ganddynt. Fel na fyddai’r Sbaenwyr yn ei hadnabod am yr hyn oedd hi, gosodwyd "
        "boncyffion pren ar ei deciau wedi’u gwisgo fel dynion, mewn hetiau a chapiau ac yn cario cleddyfau a mysgedi. "
        "Llanwyd tyllau ei gynnau â gynnau ffug, a chrogwyd lliwiau Lloegr wrth ei starn, fel yr edrychai fel un o longau "
        "rhyfel gorau Morgan yn mynd i ymladd. Llwythwyd hi â phyg, tar a brwmstan, a gosodwyd powdr dan bob gwn ffug.[[cite:"
        "tv-exq-maracaibo]]",
        "Ar 30 Ebrill cawsant lynges Sbaen wrth angor yng nghanol y fynedfa, ac aros drwy’r nos bron o fewn ergyd. Ar doriad "
        "gwawr hwyliodd y llong dân i mewn o flaen y lleill a bachu yn y llong fawr. Gwelodd y Sbaenwyr y tric yn rhy hwyr. "
        "Cydiodd y fflamau yn ei choed a’i rhaffau, a llosgodd a suddo. Rhedodd yr ail long am y castell a’i suddo gan ei "
        "chriw ei hun, a chipiwyd y drydedd.[[cite:tv-exq-maracaibo]]",
        "Cyn hwylio, roedd Morgan wedi gwneud i bob dyn dyngu y byddai’n ymladd hyd y diferyn olaf o waed heb ofyn byth am "
        "drugaredd. Gan beilot a dynnwyd o’r dŵr wedi’r frwydr dysgodd mor fawr fu’r perygl: roedd Cyngor Gwladol Sbaen "
        "wedi anfon chwe llong ryfel i’r moroedd hynny i ddim pwrpas arall ond dileu preifatîriaid Lloegr.[[cite:"
        "tv-exq-maracaibo]]",
        "## Heibio’r Castell yng Ngolau’r Lleuad",
        "Daliai’r castell y ffordd allan o hyd, felly defnyddiodd Morgan dric o fath arall. Y diwrnod cyn iddo fwriadu "
        "gadael, rhwyfodd ei ganŵod at y lan dro ar ôl tro, fel pe baent yn glanio dynion ar gyfer ymosodiad. Ar y ffordd yn "
        "ôl gorweddai’r dynion ynghudd yng ngwaelod y cychod, a dim ond dau neu dri i’w gweld yn rhwyfo. Roedd y garsiwn yn "
        "siŵr fod ymosodiad yn dod o’r tir, a symudodd ei ynnau mawr i’r ochr honno.[[cite:tv-exq-maracaibo]]",
        "Y noson honno cododd llongau Morgan eu hangorau ac, heb hwyl i fyny, gadael i’r trai eu cario’n dawel i lawr yng "
        "ngolau’r lleuad. Pan oeddent gyferbyn â’r castell taenwyd pob hwyl ar unwaith. Llusgodd y Sbaenwyr eu gynnau’n ôl "
        "ar draws y muriau, ond gyda gwynt da o’r tu ôl roedd y llongau bron heibio cyn y gallai’r gynnau eu niweidio, ac "
        "ychydig o ddynion a gollwyd. Wrth fynd, taniodd Morgan saith gwn mawr at y castell i ffarwelio. Nid atebodd yr un "
        "ergyd.[[cite:tv-exq-maracaibo]]",
        "Hyd yn oed wedyn nid oedd y môr wedi gorffen â hwy. Drannoeth gorfododd storm fawr y llynges i angori mewn pump neu "
        "chwe gwryd o ddŵr, ac wrth iddi waethygu bu’n rhaid codi angor eto a mynd allan i’r môr, mewn perygl mawr o gael eu "
        "gyrru i’r lan. O’r diwedd gostegodd y storm. Daeth criwiau eraill a oedd wedi gwahanu oddi wrth Morgan a rhoi cynnig "
        "ar Cumaná adref i Jamaica heb ddim, a chwarddodd dynion Morgan, yn ôl o Maracaibo, am eu pennau.[[cite:"
        "tv-exq-maracaibo]]",
        "## Carcharor, Yna Marchog",
        "Gwnaeth Panama Morgan yn enwog, ond codi cywilydd ar y llywodraeth yn Llundain hefyd, a oedd yn gwneud heddwch â "
        "Sbaen. Galwyd y Llywodraethwr Modyford yn ôl, a throdd ei olynydd yn erbyn defnyddio preifatîriaid i amddiffyn "
        "Jamaica. Cyn hir dilynodd Morgan Modyford i Loegr yn garcharor.[[cite:pt-hmorgan-dwb]]",
        "Nid felly y bu’n hir. Enillodd y gŵr o Lanrhymni ffafr y Brenin Siarl II yn fuan, ac ar 23 Ionawr 1674 fe’i gwnaed "
        "yn ddirprwy lywodraethwr yr ynys a amddiffynnodd.[[cite:pt-hmorgan-dwb]] Roedd y carcharor wedi dod adref yn "
        "farchog, ac aeth llyngesydd Cymreig y Caribî yn ôl i Jamaica i’w llywodraethu.",
    ],
)


# ================================================================ towns/morriston
ADD["town:town-morriston"] = dict(
    en=[
        "## Which Parish Was Morriston In?",
        "Morriston grew up inside a very large parish. When Samuel Lewis wrote in 1849, the parish of "
        "Llangyfelach ran for more than ten miles and covered 27,305 acres, from the western side of the Swansea valley "
        "away to the borders of Carmarthenshire, and it held 9,394 people. Along the valley floor lay three places in a row: "
        "Morriston, Clydach and Pontardawe. The parish was "
        "made up of old townships with Welsh names, Higher and Lower Clâs, Upper and Lower Mawr, Upper and Lower Pen-derwi, "
        "and Upper and Lower Rhwng-dwy-Clydach, the land between the two Clydach rivers.[[cite:tv-lewis-llangyfelach]] "
        "Clydach and Pontardawe still looked like country villages, but Morriston, Lewis "
        "wrote, had ‘the aspect of a manufacturing population’.[[cite:tv-lewis-llangyfelach]]",
        "The work was on a huge scale. The copper works of the parish, smelting ore brought in by sea, gave work to more "
        "than 1,500 men, and the collieries to another 2,000. Coal was the great wealth of the district. The Swansea canal "
        "ran up the western bank of the Tawe through the parish, and in 1847 an act had been passed for a new railway, the "
        "Swansea and Amman Junction. By then the Morris family’s great house of Clasemont had already been taken down.[[cite:"
        "tv-lewis-llangyfelach]]",
        "## The Mother Church of Saint Cyfelach",
        "The parish took its name from its old church, Llangyfelach, the church of Saint Cyfelach, which stood in the "
        "village west of the valley. Its old tower stood apart from the nave, as it always had, a short distance away. Inside, in the chapel of the "
        "family of Penlle’rgaer, the finest house left in the parish, stood an elegant memorial of black marble. A "
        "fair was held in the village every year on 1 March, Saint David’s Day, and the petty sessions of the hundred met "
        "there too.[[cite:tv-lewis-llangyfelach]] So every spring, on the feast of the patron saint of Wales, the people of "
        "the copper town and of the farms round about came together at their old mother church.",
        "As the copper town grew, it needed a church of its own, and Morriston became a separate incumbency within the "
        "parish. The people of the valley were great chapel-goers as well: Lewis counted places of worship for the "
        "Independents, Baptists, Calvinistic Methodists and Unitarians, and eighteen Sunday schools across the parish.[[cite:"
        "tv-lewis-llangyfelach]] From that world of chapels and Sunday schools came the congregation that would build the "
        "Tabernacl.",
        "## Who Looked After the Poor of the Parish?",
        "Not all the work up the valley was copper and coal. At Pontardawe, Lewis found a tinplate works built about "
        "fourteen years before, employing about 140 people and making about 2,000 boxes of tinplates a month. Its wages, "
        "more than £500 a month, were all paid in cash, not in tokens for the company shop.[[cite:tv-lewis-llangyfelach]]",
        "The people of the parish had long looked after their own. In 1642 Lewis Thomas left a small farm called Tir Bach "
        "and £20, the income to be shared among the poor on Christmas Eve. In 1733 Mary Williams left £2 a year for a free "
        "school in Rhwng-dwy-Clydach, which was paid to a schoolmaster at Gellionnen until 1808. In 1789 Mary Rogers gave "
        "£500 to clothe six poor men and six poor women of the parish every Christmas.[[cite:tv-lewis-llangyfelach]] Those "
        "gifts were still remembered in 1849, when the copper town of Morriston stood at the heart of the parish.",
        "## The Canal and the Copper Valley",
        "The copper of Morriston went down to the sea by water. The Swansea canal, begun under an act of 1794, was finished "
        "in 1798. It ran for seventeen miles up the valley of the Tawe, past Landore and the copper works at Morriston, "
        "crossed the Twrch by an aqueduct of four arches, and ended at Hen Neuadd in Ystradgynlais.[[cite:tv-lewis-swansea]]",
        "By 1849 the Swansea valley was the chief seat of the copper trade of Great Britain. After Landore came the Forest "
        "works, where Robert Morris and his partners worked copper, and in 1849 the Rose, Landore, Upper Bank, Hafod, "
        "Middle Bank, Morfa and White Rock works were in full operation.[[cite:tv-lewis-swansea,tv-dwb-morris]] The ore came by sea, mainly from Cornwall and South America; foreign ore was first brought in "
        "in 1827, and the first cargo from Australia arrived in 1846. In 1847 Cornwall and Devon raised 155,985 tons of "
        "ore, most of it smelted at Swansea, and the eight copper companies bought another 47,611 tons from Ireland, Wales "
        "and abroad. Swansea and its copper district then held between 35,000 and 40,000 people.[[cite:tv-lewis-swansea]]",
        "Villages grew up beside every one of those works,[[cite:tv-lewis-swansea]] and Morriston, the village the "
        "Morris family built for their workpeople, was laid out as a planned town.[[cite:tv-dwb-morris]] Its straight streets, laid out for a town before there was a town to fill them, were filled "
        "within a lifetime by the families of the smelters, colliers and boatmen of the Tawe, and their chapels, schools and "
        "choirs grew with them.",
        "## The Battle of Cors Einion",
        "The land round Morriston remembers a much older story. About the year 990, Lewis tells, Hywel, prince of south "
        "Wales, and his nephew Edwin rode into the lands of Ithel, prince of Glamorgan, and laid them waste. On their way "
        "home with the plunder they were met at a place called Cors Einion, in this parish, by Ithel’s brother, also named "
        "Hywel. He had raised the whole country behind them, and a great host came out armed with whatever weapons they "
        "could find. At Cors Einion they routed the raiders and won back everything that had been taken.[[cite:"
        "tv-lewis-llangyfelach]]",
        "So the men of Glamorgan defended their own land here seven centuries before the copper smoke rose over the Tawe. "
        "The marsh of Einion and the church of Cyfelach were old names when Robert Morris came to the valley in 1727, and "
        "the town that his son built has kept its place in that long story as Treforys, the Morris town, in the old parish "
        "of Saint Cyfelach.",
    ],
    cy=[
        "## Ym Mha Blwyf Roedd Treforys?",
        "Tyfodd Treforys o fewn plwyf mawr iawn. Pan ysgrifennodd Samuel Lewis yn 1849, ymestynnai plwyf "
        "Llangyfelach am dros ddeng milltir a chynnwys 27,305 erw, o ochr orllewinol Cwm Tawe hyd at ffiniau Sir Gaerfyrddin, "
        "a 9,394 o bobl yn byw ynddo. Ar hyd llawr y cwm roedd tri lle yn un rhes: Treforys, Clydach a Phontardawe. "
        "Roedd y plwyf wedi’i wneud o hen drefgorddau ag enwau Cymraeg, y Clâs Uchaf ac Isaf, y Mawr Uchaf ac Isaf, "
        "Pen-derwi Uchaf ac Isaf, a Rhwng-dwy-Clydach Uchaf ac Isaf, y tir rhwng y ddwy afon Clydach.[[cite:"
        "tv-lewis-llangyfelach]] Edrychai "
        "Clydach a Phontardawe fel pentrefi gwledig o hyd, ond roedd golwg ‘poblogaeth weithfaol’ ar Dreforys, meddai "
        "Lewis.[[cite:tv-lewis-llangyfelach]]",
        "Roedd y gwaith ar raddfa enfawr. Rhoddai gweithiau copr y plwyf, a doddai fwyn a ddygid i mewn dros y môr, waith i "
        "dros 1,500 o ddynion, a’r glofeydd i 2,000 arall. Glo oedd cyfoeth mawr yr ardal. Rhedai camlas Abertawe i fyny "
        "glan orllewinol Tawe drwy’r plwyf, ac yn 1847 pasiwyd deddf ar gyfer rheilffordd newydd, Rheilffordd Gyswllt "
        "Abertawe ac Aman. Erbyn hynny roedd plasty mawr teulu Morris, Clasemont, eisoes wedi’i dynnu i lawr.[[cite:"
        "tv-lewis-llangyfelach]]",
        "## Mam-eglwys Sant Cyfelach",
        "Cymerodd y plwyf ei enw o’i hen eglwys, Llangyfelach, eglwys Sant Cyfelach, a safai yn y pentref i’r gorllewin o’r "
        "cwm. Safai ei hen dŵr ar wahân i gorff yr eglwys, fel y gwnaethai erioed, ychydig bellter i ffwrdd. Y tu mewn, yng nghapel "
        "teulu Penlle’rgaer, y plasty gorau a oedd ar ôl yn y plwyf, safai cofeb gain o farmor du. Cynhelid ffair "
        "yn y pentref bob blwyddyn ar 1 Mawrth, Gŵyl Dewi, a chyfarfyddai llys bach y cwmwd yno hefyd.[[cite:"
        "tv-lewis-llangyfelach]] Felly bob gwanwyn, ar ŵyl nawddsant Cymru, deuai pobl y dref gopr a’r ffermydd o gwmpas "
        "ynghyd wrth eu hen fam-eglwys.",
        "Wrth i’r dref gopr dyfu, roedd angen eglwys ei hun arni, a daeth Treforys yn fywoliaeth ar wahân o fewn y plwyf. "
        "Roedd pobl y cwm yn gapelwyr mawr hefyd: cyfrifodd Lewis addoldai’r Annibynwyr, y Bedyddwyr, y Methodistiaid "
        "Calfinaidd a’r Undodiaid, a deunaw ysgol Sul drwy’r plwyf.[[cite:tv-lewis-llangyfelach]] O’r byd hwnnw o gapeli ac "
        "ysgolion Sul y daeth y gynulleidfa a fyddai’n codi’r Tabernacl.",
        "## Pwy a Ofalai am Dlodion y Plwyf?",
        "Nid copr a glo oedd yr holl waith i fyny’r cwm. Ym Mhontardawe cafodd Lewis waith tunplat a godwyd tua phedair "
        "blynedd ar ddeg ynghynt, yn cyflogi tua 140 o bobl ac yn gwneud tua 2,000 o focsys tunplat y mis. Telid ei gyflogau, "
        "dros £500 y mis, i gyd mewn arian parod, nid mewn tocynnau i siop y cwmni.[[cite:tv-lewis-llangyfelach]]",
        "Roedd pobl y plwyf wedi gofalu am eu pobl eu hunain ers tro. Yn 1642 gadawodd Lewis Thomas fferm fechan o’r enw Tir "
        "Bach a £20, a’r incwm i’w rannu ymhlith y tlodion ar noswyl Nadolig. Yn 1733 gadawodd Mary Williams £2 y flwyddyn at "
        "ysgol rydd yn Rhwng-dwy-Clydach, a delid i ysgolfeistr yng Ngellionnen hyd 1808. Yn 1789 rhoddodd Mary Rogers £500 i "
        "ddilladu chwe dyn tlawd a chwe gwraig dlawd o’r plwyf bob Nadolig.[[cite:tv-lewis-llangyfelach]] Roedd y rhoddion "
        "hynny’n dal i’w cofio yn 1849, pan safai tref gopr Treforys yng nghanol y plwyf.",
        "## Y Gamlas a’r Cwm Copr",
        "Âi copr Treforys i lawr i’r môr ar ddŵr. Cwblhawyd camlas Abertawe, a ddechreuwyd dan ddeddf 1794, yn 1798. Rhedai "
        "am ddwy filltir ar bymtheg i fyny Cwm Tawe, heibio i Landŵr a’r gweithiau copr yn Nhreforys, croesi’r Twrch ar "
        "draphont o bedwar bwa, a gorffen yn Hen Neuadd, Ystradgynlais.[[cite:tv-lewis-swansea]]",
        "Erbyn 1849 Cwm Tawe oedd prif gartref masnach gopr Prydain Fawr. Ar ôl Glandŵr daeth gwaith y Fforest, lle bu Robert "
        "Morris a’i bartneriaid yn gweithio copr, ac yn 1849 roedd gweithiau Rose, Glandŵr, Upper Bank, yr Hafod, Middle "
        "Bank, Morfa a White Rock yn llawn waith.[[cite:tv-lewis-swansea,tv-dwb-morris]] Deuai’r mwyn dros y môr, yn bennaf o Gernyw a De America; daethpwyd â mwyn tramor i mewn gyntaf yn 1827, a "
        "chyrhaeddodd y llwyth cyntaf o Awstralia yn 1846. Yn 1847 cododd Cernyw a Dyfnaint 155,985 tunnell o fwyn, y rhan "
        "fwyaf wedi’i doddi yn Abertawe, a phrynodd yr wyth cwmni copr 47,611 tunnell arall o Iwerddon, Cymru a thramor. "
        "Roedd gan Abertawe a’i hardal gopr bryd hynny rhwng 35,000 a 40,000 o bobl.[[cite:tv-lewis-swansea]]",
        "Tyfodd pentrefi ger pob un o’r gweithiau hynny,[[cite:tv-lewis-swansea]] a gosodwyd Treforys, y pentref a "
        "gododd teulu Morris i’w gweithwyr, allan fel tref gynlluniedig.[[cite:tv-dwb-morris]] Llanwyd ei strydoedd syth, a osodwyd allan ar gyfer tref cyn bod tref i’w llenwi, o fewn oes gan "
        "deuluoedd toddwyr, glowyr a chychwyr Tawe, a thyfodd eu capeli, eu hysgolion a’u corau gyda hwy.",
        "## Brwydr Cors Einion",
        "Mae’r tir o gwmpas Treforys yn cofio stori lawer hŷn. Tua’r flwyddyn 990, medd Lewis, marchogodd Hywel, tywysog y "
        "de, a’i nai Edwin i diroedd Ithel, tywysog Morgannwg, a’u hanrheithio. Ar eu ffordd adref gyda’r ysbail fe’u "
        "cyfarfuwyd mewn lle o’r enw Cors Einion, yn y plwyf hwn, gan frawd Ithel, a elwid hefyd yn Hywel. Roedd wedi codi’r "
        "wlad gyfan y tu ôl iddynt, a daeth llu mawr allan yn cario pa arfau bynnag a gaent. Yng Nghors Einion trechwyd yr "
        "ysbeilwyr ac ennill yn ôl bopeth a gymerwyd.[[cite:tv-lewis-llangyfelach]]",
        "Felly amddiffynnodd gwŷr Morgannwg eu tir eu hunain yma saith canrif cyn i fwg y copr godi dros Dawe. Roedd Cors "
        "Einion ac eglwys Cyfelach yn hen enwau pan ddaeth Robert Morris i’r cwm yn 1727, ac mae’r dref a gododd ei fab wedi "
        "cadw’i lle yn y stori hir honno fel Treforys, tref Morys, yn hen blwyf Sant Cyfelach.",
    ],
)


# ================================================================ towns/neath
ADD["town:town-neath"] = dict(
    en=[
        "## Why Did a King Hide at Neath Abbey?",
        "The abbey that Richard de Granville founded sheltered a king in his last free days. In the autumn of 1326 Edward "
        "II, driven from power by his queen, Isabella, and Roger Mortimer, fled west into Glamorgan. From 5 to 10 November "
        "his letters are dated at Neath.[[cite:cp-cpr-1326]] Adam Murimuth, a clerk of the time, says that he went to ‘the "
        "abbey and castle of Neath’ and hid there, trusting the promise of the Welsh.[[cite:e2-murimuth]] Geoffrey le Baker "
        "says more: the Welsh, he writes, ‘promised that they would share life and death with him’.[[cite:e2-baker]]",
        "The queen sent men who knew the country to find him, among them Master Rhys ap Hywel. On 16 November, in the hills "
        "between Neath and Llantrisant, the king was taken.[[cite:e2-murimuth,e2-baker,e2-notes,e2-plaque]] For one week a king of England had "
        "put his life in the hands of the Cymry of Glamorgan and the monks of Neath.",
        "Another chronicle of the time, the Annals of St Paul’s, says the king was taken by the Welsh and led to the castle "
        "of Llantrisant, ‘near Neath in Wales’; the younger Despenser and the chancellor, Robert de Baldock, were taken close "
        "by in a wood.[[cite:e2-notes]] In 1909 a marble stone was set in a wall on the old road between Tonyrefail and "
        "Llantrisant to mark Pant-y-Brâd, the hollow where the king was captured on 16 November 1326.[[cite:e2-plaque]]",
        "## The Gnoll and the Copper",
        "Three centuries later the wealth of Neath was coal, and the family who held it was Welsh. David Evans and his son, "
        "Sir Herbert Evans of the Gnoll, had leases that gave them almost the whole working of coal round the town. In 1686 "
        "Sir Herbert’s daughter and heiress, Mary, married Humphrey Mackworth, a Shropshire lawyer who had been knighted in "
        "1683, and he came to live at Neath.[[cite:tv-dwb-mackworth]]",
        "Mackworth built on what the Evans family had begun. Copper had already been smelted at Neath in the late sixteenth "
        "century, using the coal of the district, and he may have been smelting there himself by 1695. In 1698 he bought "
        "the Cardiganshire mines of Sir Carbery Pryse of Gogerddan for £16,440 and formed the Company of Mine Adventurers, "
        "which won its charter in 1704. Neath lay between the ores of Cardiganshire and those of Cornwall, and smelting "
        "grew fast there.[[cite:tv-dwb-mackworth]]",
        "The company failed in 1709, but smelting went on at Neath until Mackworth died, and he sat for Cardiganshire in "
        "Parliament. He was also one of the four laymen who helped Dr Thomas Bray found the Society for Promoting Christian "
        "Knowledge on 8 March 1699.[[cite:tv-dwb-mackworth]] The copper works and engines that Lewis saw at Neath in 1849 "
        "grew from that start on the coal of the Gnoll.",
        "He cared about schooling too. In 1706 his company paid £20 a year towards a charity school at Neath. Masters were "
        "hard to find, and on 17 September 1719 he suggested to the Society a new way: an ‘itinerant master’ who would go "
        "from place to place, starting new schools and training helpers to carry them on.[[cite:tv-dwb-mackworth]] It was "
        "the same way of teaching that Griffith Jones of Llanddowror would later use in his circulating schools, which "
        "moved from place to place and taught a great part of Wales to read.[[cite:pv-gjones-dwb]] Mackworth died on 25 August 1727, and his son and grandson, both named Herbert, sat in Parliament for "
        "Cardiff for fifty-one years between them.[[cite:tv-dwb-mackworth]]",
        "By 1849 the copper trade had made the Swansea valley the chief seat of copper smelting in Great Britain, and Neath "
        "had its own furnaces too, one of the ring of copper towns, with Llanelli and Aberavon, that lay within twelve miles "
        "of Swansea.[[cite:tv-lewis-swansea]] The smoke of the Neath works, the ships at Briton Ferry and the canal boats on "
        "the Nedd all carried on the work that the coal of the Gnoll had begun a century and a half before.",
        "## Where Was the Welsh Rugby Union Founded?",
        "On 12 March 1881 eleven clubs met at the Castle Hotel in Neath and founded the Welsh Rugby Football Union, the "
        "Welsh Rugby Union of today. They were Swansea, Lampeter, Llandeilo, Cardiff, Newport, Llanelli, Merthyr, "
        "Llandovery, Brecon, Pontypool and Bangor.[[cite:g21-wru-about,g08-castlehotel-wru]]",
        "The Castle Hotel was already an old building then, for it had been built in 1695. The meeting was held in its "
        "Nelson Room. A hundred years later the room was renamed the Centenary Room, a plaque outside marks the union’s "
        "hundredth year, and the plaques of the eleven first clubs are still shown inside.[[cite:g08-castlehotel-wru]]",
        "Neath itself is not recorded as being there, though the meeting was held in its own town. Its officials were "
        "probably busy that day with the final of the South Wales Challenge Cup, played in Neath. A year before, in 1880, "
        "Neath’s representatives had gone to a meeting in Swansea to plan how the game in Wales should be organised.[[cite:"
        "g21-neathrfc]] Five years later, in 1886, the new Welsh union joined those of Scotland and Ireland to found the "
        "International Rugby Football Board, the World Rugby of today, to agree the laws of the game.[[cite:g21-worldrugby]] "
        "So the union that has led the national game for more than a century was born in Neath, in the "
        "town of the Roman fort, the fairest abbey and the copper works, beside the river Nedd.",
    ],
    cy=[
        "## Pam Cuddiodd Brenin yn Abaty Nedd?",
        "Rhoddodd yr abaty a sefydlodd Richard de Granville loches i frenin yn ei ddyddiau rhydd olaf. Yn hydref 1326 ffodd "
        "Edward II, wedi’i yrru o rym gan ei frenhines, Isabella, a Roger Mortimer, tua’r gorllewin i Forgannwg. O 5 hyd 10 "
        "Tachwedd mae ei lythyrau wedi’u dyddio yng Nghastell-nedd.[[cite:cp-cpr-1326]] Dywed Adam Murimuth, clerc o’r cyfnod, "
        "iddo fynd i ‘abaty a chastell Nedd’ a chuddio yno, gan ymddiried yn addewid y Cymry.[[cite:e2-murimuth]] Dywed "
        "Geoffrey le Baker fwy: addawodd y Cymry, meddai, ‘rannu bywyd a marwolaeth gydag ef’.[[cite:e2-baker]]",
        "Anfonodd y frenhines ddynion a adwaenai’r wlad i’w ganfod, yn eu plith Meistr Rhys ap Hywel. Ar 16 Tachwedd, yn y "
        "bryniau rhwng Castell-nedd a Llantrisant, daliwyd y brenin.[[cite:e2-murimuth,e2-baker,e2-notes,e2-plaque]] Am wythnos roedd brenin "
        "Lloegr wedi rhoi ei fywyd yn nwylo Cymry Morgannwg a mynaich Nedd.",
        "Dywed cronicl arall o’r cyfnod, Annales Paulini, i’r brenin gael ei ddal gan y Cymry a’i arwain i gastell "
        "Llantrisant, ‘ger Castell-nedd yng Nghymru’; daliwyd y Despenser ieuengaf a’r canghellor, Robert de Baldock, gerllaw "
        "mewn coedwig.[[cite:e2-notes]] Yn 1909 gosodwyd carreg farmor mewn wal ar yr hen ffordd rhwng Tonyrefail a "
        "Llantrisant i nodi Pant-y-Brâd, y pant lle daliwyd y brenin ar 16 Tachwedd 1326.[[cite:e2-plaque]]",
        "## Y Gnoll a’r Copr",
        "Dair canrif yn ddiweddarach glo oedd cyfoeth Castell-nedd, a theulu Cymreig a’i daliai. Roedd gan David Evans a’i "
        "fab, Syr Herbert Evans o’r Gnoll, brydlesi a roddai iddynt bron y cyfan o waith glo o gwmpas y dref. Yn 1686 "
        "priododd Mary, merch ac aeres Syr Herbert, â Humphrey Mackworth, cyfreithiwr o swydd Amwythig a urddwyd yn farchog "
        "yn 1683, a daeth ef i fyw i Gastell-nedd.[[cite:tv-dwb-mackworth]]",
        "Adeiladodd Mackworth ar yr hyn a ddechreuodd teulu Evans. Toddwyd copr yng Nghastell-nedd eisoes ddiwedd yr unfed "
        "ganrif ar bymtheg, â glo’r ardal, ac efallai ei fod yn toddi yno ei hun erbyn 1695. Yn 1698 prynodd fwyngloddiau "
        "Syr Carbery Pryse o Gogerddan yng Ngheredigion am £16,440 a ffurfio Cwmni’r Mine Adventurers, a gafodd ei siarter "
        "yn 1704. Safai Castell-nedd rhwng mwynau Ceredigion a rhai Cernyw, a thyfodd y toddi’n gyflym yno.[[cite:"
        "tv-dwb-mackworth]]",
        "Methodd y cwmni yn 1709, ond parhaodd y toddi yng Nghastell-nedd hyd farw Mackworth, ac eisteddodd dros Geredigion "
        "yn y Senedd. Roedd hefyd yn un o’r pedwar lleygwr a helpodd Dr Thomas Bray i sefydlu’r Gymdeithas er Taenu "
        "Gwybodaeth Gristnogol ar 8 Mawrth 1699.[[cite:tv-dwb-mackworth]] O’r dechrau hwnnw ar lo’r Gnoll y tyfodd y "
        "gweithiau copr a’r peiriannau a welodd Lewis yng Nghastell-nedd yn 1849.",
        "Roedd yn malio am addysg hefyd. Yn 1706 talai ei gwmni £20 y flwyddyn at ysgol elusennol yng Nghastell-nedd. Roedd "
        "yn anodd cael athrawon, ac ar 17 Medi 1719 awgrymodd ffordd newydd i’r Gymdeithas: ‘meistr teithiol’ a âi o le i "
        "le, gan gychwyn ysgolion newydd a hyfforddi cynorthwywyr i’w cynnal.[[cite:tv-dwb-mackworth]] Dyma’r un ffordd o "
        "ddysgu ag a ddefnyddiodd Griffith Jones, Llanddowror, yn ddiweddarach yn ei ysgolion cylchynol, a symudai o le i le "
        "a dysgu rhan fawr o Gymru i ddarllen.[[cite:pv-gjones-dwb]] Bu farw Mackworth ar 25 Awst "
        "1727, ac eisteddodd ei fab a’i ŵyr, y ddau’n Herbert, dros Gaerdydd yn y Senedd am un mlynedd ar ddeg a deugain "
        "rhyngddynt.[[cite:tv-dwb-mackworth]]",
        "Erbyn 1849 roedd y fasnach gopr wedi gwneud Cwm Tawe yn brif gartref toddi copr ym Mhrydain Fawr, ac roedd gan "
        "Gastell-nedd ei ffwrneisi ei hun hefyd, yn un o’r cylch o drefi copr, gyda Llanelli ac Aberafan, a orweddai o fewn "
        "deuddeng milltir i Abertawe.[[cite:tv-lewis-swansea]] Roedd mwg gweithiau Castell-nedd, y llongau yn Llansawel a "
        "chychod y gamlas ar Nedd i gyd yn parhau’r gwaith a ddechreuodd glo’r Gnoll ganrif a hanner ynghynt.",
        "## Ble Sefydlwyd Undeb Rygbi Cymru?",
        "Ar 12 Mawrth 1881 cyfarfu un clwb ar ddeg yng Ngwesty’r Castell yng Nghastell-nedd a sefydlu Undeb Pêl-droed Rygbi "
        "Cymru, Undeb Rygbi Cymru heddiw. Y clybiau oedd Abertawe, Llanbedr Pont Steffan, Llandeilo, Caerdydd, Casnewydd, "
        "Llanelli, Merthyr, Llanymddyfri, Aberhonddu, Pont-y-pŵl a Bangor.[[cite:g21-wru-about,g08-castlehotel-wru]]",
        "Roedd Gwesty’r Castell yn hen adeilad eisoes, oherwydd fe’i codwyd yn 1695. Cynhaliwyd y cyfarfod yn Ystafell "
        "Nelson. Ganrif yn ddiweddarach ailenwyd yr ystafell yn Ystafell y Canmlwyddiant, mae plac y tu allan yn nodi "
        "canmlwyddiant yr undeb, ac mae placiau’r un clwb ar ddeg cyntaf i’w gweld y tu mewn o hyd.[[cite:g08-castlehotel-wru]]",
        "Ni chofnodwyd bod Castell-nedd ei hun yno, er i’r cyfarfod gael ei gynnal yn ei thref ei hun. Mae’n debyg fod ei "
        "swyddogion yn brysur y diwrnod hwnnw gyda rownd derfynol Cwpan Her De Cymru, a chwaraewyd yng Nghastell-nedd. "
        "Flwyddyn ynghynt, yn 1880, aeth cynrychiolwyr Castell-nedd i gyfarfod yn Abertawe i gynllunio sut y dylid trefnu’r "
        "gêm yng Nghymru.[[cite:g21-neathrfc]] Bum mlynedd yn ddiweddarach, yn 1886, "
        "ymunodd yr undeb Cymreig newydd ag undebau’r Alban ac Iwerddon i sefydlu’r Bwrdd Rygbi Rhyngwladol, World Rugby "
        "heddiw, i gytuno ar reolau’r gêm.[[cite:g21-worldrugby]] Felly ganed yr undeb sydd wedi arwain y gêm genedlaethol ers dros ganrif yng "
        "Nghastell-nedd, tref y gaer Rufeinig, yr abaty tecaf a’r gweithiau copr, ar lan afon Nedd.",
    ],
)
