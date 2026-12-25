"""Ten-minute top-ups, batch j0112b (1 December 2026): the place pages Ynys Enlli (Bardsey Island) and Pennard Castle.
Lines go after the earlier write-ups (place_long_saints.py, place_grow_saints.py and five_b29c.py for Enlli;
place_long_castle_b05.py for Pennard). Read from the Bardsey Island Trust (enlli.org), the Dictionary of Welsh Biography,
Nation.Cymru, Jonah Jones's afterword to Tide-race (Scene & Word), J. E. Lloyd's History of Wales vol. II (1911),
the Glamorgan-Gwent Archaeological Trust's Gower historic landscape study, and History Points' Pennard pages."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_TRUST = ("Bardsey Island Trust (Ymddiriedolaeth Ynys Enlli)", "Ymddiriedolaeth Ynys Enlli")
_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_LLOYD2 = "https://archive.org/download/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LLOYDBY = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive",
            "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_HP = ("History Points, with the Gower AONB Partnership and Pennard Golf Club",
       "History Points, gyda Phartneriaeth AHNE Gŵyr a Chlwb Golff Pennard")

# ---------------------------------------------------------------- Ynys Enlli
_c("tj0112b-dwb-meilyr", ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"),
   "MEILYR BRYDYDD (fl. c. 1100–1137), chief court-poet (David Myrddin Lloyd)", _DWB,
   ("Chief court-poet to Gruffudd ap Cynan at Aberffraw, counted the earliest of the Gogynfeirdd; Trefeilyr and "
    "Trewalchmai remain as place-names in Anglesey; his surviving poems are the elegy to Gruffudd ap Cynan (1137) and "
    "his own death-bed poem, in which he expresses a wish to be buried on Bardsey; in the elegy, Lloyd observed, is the "
    "earliest expression in Welsh poetry of the spirit of the Welsh re-awakening under the princes of Gwynedd.",
    "Pencerdd llys Gruffudd ap Cynan yn Aberffraw, a’r cynharaf o’r Gogynfeirdd; erys Trefeilyr a Threwalchmai yn "
    "enwau lleoedd ym Môn; ei gerddi sydd ar gael yw’r farwnad i Ruffudd ap Cynan (1137) a’i farwysgafn ei hun, lle "
    "mae’n mynegi ei ddymuniad i’w gladdu yn Enlli; yn y farwnad, meddai Lloyd, ceir y mynegiant cynharaf ym "
    "marddoniaeth Gymraeg o ysbryd y deffroad Cymreig dan dywysogion Gwynedd."),
   "https://biography.wales/article/s-MEIL-BRY-1100")

_c("tj0112b-trust-kings", ("Bardsey Island Trust", "Ymddiriedolaeth Ynys Enlli"),
   "Who were the Kings of Enlli? (8 April 2025)", _TRUST,
   ("Quotes William Bingley, North Wales (1804), on Lord Newborough’s visit about eight years before with some forty "
    "people in fishing smacks from Porthor: marquees, dinner in the open air, Lady Newborough’s caps and ribbons for "
    "the women and hats for the men, the nominal king and queen marked by an additional ribbon. A letter of July 1826 "
    "about the lighthouse design said ‘The poor old King of Bardsey is dead and buried on the island’; within three "
    "weeks Lord Newborough sailed over in the ‘Arvon’ for the new king’s coronation. The Rev. Robert Williams "
    "(1796–1875), Calvinist minister and farmer of Hen Dŷ, was called Esgob Enlli and said in a temperance sermon at "
    "Betws-y-Coed that the island’s king and queen had signed the pledge. John Williams I of Cristin Uchaf, born "
    "1799, crowned August 1826 when the crown was first used; Trinity House agent; in 1833 sailed the barque ‘Lady "
    "Douglas’ to safety at St Tudwal’s Islands; drowned in the Swnt 14 April 1841, buried at Aberdaron. The crown is "
    "in Storiel, Bangor, after many years in Liverpool’s Maritime Museum. John Williams II reigned from the end of the "
    "19th century; Love Pritchard, born at Tŷ Pellaf in 1842, last king from 1918, met by Sir Mortimer Wheeler in an "
    "Aberdaron tavern in 1922.",
    "Dyfynnir William Bingley, North Wales (1804), am ymweliad yr Arglwydd Newborough ryw wyth mlynedd ynghynt gyda "
    "rhyw ddeugain o bobl mewn smaciau pysgota o Borthor: pebyll mawr, cinio yn yr awyr agored, capiau a rhubanau’r "
    "Arglwyddes Newborough i’r gwragedd a hetiau i’r dynion, a’r brenin a’r frenhines mewn enw yn cael rhuban "
    "ychwanegol. Dywedodd llythyr o Orffennaf 1826 am gynllun y goleudy fod ‘hen Frenin Enlli wedi marw a’i gladdu ar "
    "yr ynys’; o fewn tair wythnos hwyliodd yr Arglwydd Newborough draw yn yr ‘Arvon’ i goroni’r brenin newydd. Galwyd y "
    "Parch. Robert Williams (1796–1875), gweinidog Calfinaidd a ffermwr Hen Dŷ, yn Esgob Enlli, a dywedodd mewn "
    "pregeth ddirwest ym Metws-y-Coed fod brenin a brenhines yr ynys wedi arwyddo’r ardystiad. John Williams I, Cristin "
    "Uchaf, ganwyd 1799, coronwyd Awst 1826 pan ddefnyddiwyd y goron am y tro cyntaf; asiant Trinity House; yn 1833 "
    "hwyliodd y barc ‘Lady Douglas’ i ddiogelwch at Ynysoedd Tudwal; boddodd yn y Swnt 14 Ebrill 1841, claddwyd yn "
    "Aberdaron. Mae’r goron yn Storiel, Bangor, wedi blynyddoedd yn Amgueddfa Forwrol Lerpwl. John Williams II yn "
    "frenin o ddiwedd y 19eg ganrif; Love Pritchard, ganwyd yn Nhŷ Pellaf yn 1842, y brenin olaf o 1918, a gyfarfu Syr "
    "Mortimer Wheeler mewn tafarn yn Aberdaron yn 1922."),
   "https://enlli.org/who-were-the-kings-of-enlli/")

_c("tj0112b-nation-coronation", ("Nation.Cymru", "Nation.Cymru"), "Jon Gower, ‘An Island Coronation’ (6 May 2023)",
   ("Nation.Cymru", "Nation.Cymru"),
   ("The crown was of tin, not gold; crowning ceremonies were reputedly held at the Narrows, the isthmus between the two "
    "parts of the island, with a silver snuff box and the king standing on a chair; the first John Williams died in "
    "1841, a day after his son John Williams II was born. Love Pritchard’s reign saw the exodus of 1926, when he "
    "photographed the little flotilla taking people away; he told the Daily Sketch, ‘We have not enough men to row "
    "boats off for us and look after the cattle’. Brenda Chamberlain in Tide-race described his light metal crown "
    "‘chased with a design of seahorses and shells’; Roy Campbell recalled that even in his eighties he ‘could pick up "
    "a sack of flour with one hand’.",
    "Coron o dun oedd hi, nid aur; dywedir y cynhelid y coroni ar y Culdir rhwng dwy ran yr ynys, gyda blwch snisin "
    "arian a’r brenin yn sefyll ar gadair; bu farw’r John Williams cyntaf yn 1841, ddiwrnod wedi geni ei fab John "
    "Williams II. Yn nheyrnasiad Love Pritchard daeth ymadawiad mawr 1926, pan dynnodd ef ei hun luniau o’r fflyd fach "
    "o gychod yn cludo pobl ymaith; dywedodd wrth y Daily Sketch nad oedd digon o ddynion i rwyfo cychod ac i edrych ar "
    "ôl y gwartheg. Disgrifiodd Brenda Chamberlain yn Tide-race ei goron fetel ysgafn wedi’i cherfio â morfeirch a "
    "chregyn; cofiai Roy Campbell y gallai, ac yntau yn ei wythdegau, godi sach o flawd ag un llaw."),
   "https://nation.cymru/culture/an-island-coronation/")

_c("tj0112b-trust-history", ("Bardsey Island Trust", "Ymddiriedolaeth Ynys Enlli"),
   "The history of Ynys Enlli: a brief snapshot", _TRUST,
   ("1821 lighthouse completed on Trwyn Diban at a cost of £5,470; 1856 new lantern, used until 2014; 1870s the houses "
    "seen today built by Lord Newborough, except Carreg Bach; 1875 a school for the twelve children then on the island, "
    "with records of children taught as early as 1771; 1875 chapel built by Lord Newborough at the tenants’ request; "
    "1878 the foghorn, ‘Corn Enlli’; 1927 death of Love Pritchard, buried in Aberdaron cemetery near the beach; 1953 "
    "Bardsey Bird and Field Observatory; 1978 campaign to buy the island from the Hon. Michael Pearson; 1979 the Trust; "
    "1987 the lighthouse automated, ending over a century and a half of keepers; 2014 red LED light, controlled from "
    "Trinity House at Harwich.",
    "1821 cwblhau’r goleudy ar Drwyn Diban am £5,470; 1856 llusern newydd, a ddefnyddiwyd hyd 2014; y 1870au codi’r "
    "tai a welir heddiw gan yr Arglwydd Newborough, ac eithrio Carreg Bach; 1875 ysgol i’r deuddeg plentyn oedd ar yr "
    "ynys, a chofnod o addysgu plant mor gynnar â 1771; 1875 capel a godwyd gan yr Arglwydd Newborough ar gais y "
    "tenantiaid; 1878 y corn niwl, ‘Corn Enlli’; 1927 marw Love Pritchard, a’i gladdu ym mynwent Aberdaron ger y "
    "traeth; 1953 Gwylfa Adar a Maes Enlli; 1978 ymgyrch i brynu’r ynys gan yr Anrh. Michael Pearson; 1979 yr "
    "Ymddiriedolaeth; 1987 awtomeiddio’r goleudy, gan roi terfyn ar ganrif a hanner o geidwaid; 2014 golau LED coch, a "
    "reolir o Trinity House yn Harwich."),
   "https://enlli.org/life-on-enlli/history/")

_c("tj0112b-trust-land", ("Bardsey Island Trust", "Ymddiriedolaeth Ynys Enlli"), "Working the land", _TRUST,
   ("Old field boundaries are clear from the mountain; Cae Gwenyn (bee field), and Cae’r Groes at the north end, said to "
    "have had a large wooden cross for pilgrims to aim at while crossing the Swnt; cattle reintroduced in 2008, and "
    "beetles in their dung feed young choughs; crab and lobster still fished sustainably by two island families; "
    "Risso’s dolphins and grey seals. The Bardsey apple: a birdwatcher at Cristin used apples to draw birds; Ian "
    "Sturrock traced them to the knobbly tree on the south side of Plas Bach; islanders had eaten them for generations; "
    "possibly the last of a monks’ orchard; Dr Joan Morgan of the Brogdale Horticultural Trust declared it the world’s "
    "rarest apple, streaked with pink over cream, ridged, with a high crown, of lemon aroma.",
    "Mae hen gloddiau’r caeau i’w gweld yn glir o’r mynydd; Cae Gwenyn, a Chae’r Groes yn y pen gogleddol, lle dywedir "
    "y safai croes bren fawr i bererinion anelu ati wrth groesi’r Swnt; daeth gwartheg yn ôl yn 2008, a chwilod yn eu "
    "tail yn bwydo cywion y frân goesgoch; pysgotir crancod a chimychiaid gan ddau deulu o’r ynys o hyd; dolffiniaid "
    "Risso a morloi llwyd. Afal Enlli: defnyddiai gwyliwr adar yng Nghristin afalau i ddenu adar; olrheiniodd Ian "
    "Sturrock hwy i’r goeden gnotiog ar ochr ddeheuol Plas Bach; bu’r ynyswyr yn eu bwyta ers cenedlaethau; efallai’r "
    "olaf o berllan y mynaich; datganodd Dr Joan Morgan o Ymddiriedolaeth Arddwriaethol Brogdale mai hwn oedd afal "
    "prinnaf y byd, yn rhesog o binc dros hufen, â choron uchel ac arogl lemwn."),
   "https://enlli.org/natural-environment/working-the-land/")

_c("tj0112b-trust-arts", ("Bardsey Island Trust", "Ymddiriedolaeth Ynys Enlli"), "The Arts: the creative island", _TRUST,
   ("The artist Brenda Chamberlain lived on the island from 1947 to 1962, and the Trust, with Heritage Lottery support, "
    "is working with restorers to protect the murals she made; the Trust has run an artists’ residency programme since "
    "1999.",
    "Bu’r artist Brenda Chamberlain yn byw ar yr ynys o 1947 hyd 1962, ac mae’r Ymddiriedolaeth, gyda chymorth y Loteri "
    "Treftadaeth, yn gweithio gydag adferwyr i warchod y murluniau a wnaeth; mae’r Ymddiriedolaeth wedi cynnal rhaglen "
    "preswyliadau i artistiaid ers 1999."),
   "https://enlli.org/life-on-enlli/the-arts/")

_c("tj0112b-jones-tiderace", ("Jonah Jones", "Jonah Jones"), "Afterword to Tide-race by Brenda Chamberlain",
   ("Scene & Word: Cofio Jonah Jones", "Scene & Word: Cofio Jonah Jones"),
   ("Enlli rises off Braich-y-pwll like a hump-backed whale, hiding its gentler western slopes behind its mountain; "
    "only two miles part it from Llŷn, but the voyage from Aberdaron, round Pen-y-cil and over the Sound, is more like "
    "six; when the tide runs, opposing floods can meet with a wall a foot high between them, and Chamberlain, after "
    "Homer, called the waters ‘wine-dark’; Colby’s first Ordnance Survey map of 1839 shows the island much as it is "
    "today; she wrote of the island’s ‘old people’, ‘men of faded photographs; bearded … more heroic’.",
    "Cyfyd Enlli oddi ar Fraich-y-pwll fel morfil cefngrwm, gan guddio’i llethrau gorllewinol mwyn y tu ôl i’w mynydd; "
    "dwy filltir yn unig sydd rhyngddi a Llŷn, ond mae’r fordaith o Aberdaron, heibio Pen-y-cil a thros y Swnt, yn "
    "nes at chwech; pan fo’r llanw’n rhedeg, gall llifeiriant yn erbyn llifeiriant gyfarfod â mur troedfedd o uchder "
    "rhyngddynt, a galwodd Chamberlain, ar ôl Homer, y dyfroedd yn ‘wine-dark’; dengys map cyntaf yr Arolwg Ordnans gan "
    "Colby yn 1839 yr ynys yn debyg iawn i heddiw; ysgrifennodd hi am ‘hen bobl’ yr ynys, dynion y ffotograffau pŵl."),
   "https://sceneandword.org/jonah-jones-afterword-brenda-chamberlain-tide-race/")

_c("tj0112b-dwb-rsthomas", ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"),
   "THOMAS, RONALD STUART (1913–2000), poet and clergyman", _DWB,
   ("Vicar of Aberdaron 1967–78, on the furthest tip of the Llŷn peninsula, which he described as a bough suspended "
    "between sea and sky; there, crossed by pilgrim paths, the peninsula became for him sacred space and a ‘laboratory "
    "of the spirit’; after leaving the ministry in 1978 he lived at Sarn y Plas above Porth Neigwl and lent practical "
    "support to causes including Welsh-language culture and the heritage of Ynys Enlli (Bardsey) and Llŷn; he died "
    "on 25 September 2000.",
    "Ficer Aberdaron 1967–78, ar flaen eithaf penrhyn Llŷn, a ddisgrifiodd fel cangen yn crogi rhwng môr ac awyr; yno, "
    "a llwybrau’r pererinion yn ei groesi, daeth y penrhyn iddo’n dir cysegredig ac yn ‘labordy’r ysbryd’; wedi gadael "
    "y weinidogaeth yn 1978 bu’n byw yn Sarn y Plas uwchben Porth Neigwl a rhoes gefnogaeth ymarferol i achosion yn "
    "cynnwys diwylliant y Gymraeg a threftadaeth Ynys Enlli a Llŷn; bu farw ar 25 Medi 2000."),
   "https://biography.wales/article/s12-THOM-STU-1913")

_c("tj0112b-trust-spirit", ("Bardsey Island Trust", "Ymddiriedolaeth Ynys Enlli"), "Spirituality", _TRUST,
   ("Fragmentary remains of the thirteenth-century abbey of the Augustinian canons; the roofless tower adapted for "
    "open-air services, and a cross nearby remembering the 20,000 saints; the 1875 chapel open for worship; landing "
    "under Pen Cristin at Cafn; a short pilgrimage route by the lighthouse, the abbey ruins and the holy well; "
    "pilgrim prayers in the oratory; a summer chaplain; quotes R. S. Thomas, ‘Pilgrimages’: ‘Bardsey is an island "
    "there is no going / to but in a small boat the way / the saints went’.",
    "Olion darniog abaty’r canoniaid Awstinaidd o’r drydedd ganrif ar ddeg; addaswyd y tŵr di-do ar gyfer gwasanaethau "
    "yn yr awyr agored, a saif croes gerllaw er cof am yr 20,000 o saint; mae capel 1875 ar agor i addoli; glanio dan "
    "Ben Cristin yn y Cafn; llwybr pererindod byr heibio’r goleudy, adfeilion yr abaty a’r ffynnon sanctaidd; gweddïau "
    "pererinion yn yr oratori; caplan yn yr haf; dyfynnir R. S. Thomas, ‘Pilgrimages’."),
   "https://enlli.org/life-on-enlli/spirituality/")

ADD["place:enlli"] = dict(
    en=[
        "## The Poet Who Asked to Lie on Enlli",
        "The light of 1821 shone on an island whose fame had been sung for seven hundred years before it. The greatest "
        "poets of the princes knew Enlli well. Meilyr Brydydd, chief court poet to Gruffudd ap Cynan at Aberffraw and "
        "the earliest of the Gogynfeirdd, the poets of the princes, sang the elegy of his lord in 1137, and in it, "
        "J. E. Lloyd said, the spirit of the Welsh reawakening under the princes of Gwynedd speaks for the first time in "
        "Welsh poetry. When Meilyr came to make his own death-bed poem, his last wish was to be buried on Enlli, among "
        "the saints.[[cite:tj0112b-dwb-meilyr]] His son Gwalchmai and his grandsons kept the craft after him, and the "
        "Anglesey names Trefeilyr and Trewalchmai still remember the family.[[cite:tj0112b-dwb-meilyr]]",
        "-> person-meilyr-brydydd.html | Meilyr Brydydd",
        "That wish tells us more than any charter could. To the Cymry of the twelfth century, to lie in the ground of "
        "Cadfan’s island was the best end a man could hope for. The poet of the greatest king of his age did not ask to "
        "lie at Aberffraw, beside the court he had served, but across the Swnt, with the twenty thousand.",
        "## Ribbons and a Crown",
        "Long after the canons had gone, the island kept a kingdom of its own. William Bingley, in his book on north Wales of "
        "1804, told of the grandest day the islanders had ever seen. About eight years before, the owner, Lord Newborough, "
        "had come over with Lady Newborough and some forty guests in fishing smacks from Porthor. Marquees were pitched, "
        "the whole company dined in the open air, and then all the islanders were gathered in a circle. Lady Newborough "
        "put caps and ribbons on the women, Lord Newborough gave hats to the men, and ‘the nominal king and queen of the "
        "island were distinguished from the rest by an additional ribbon’.[[cite:tj0112b-trust-kings]]",
        "In July 1826, among letters about the design of the new lighthouse, word reached Lord Newborough that ‘the poor "
        "old King of Bardsey is dead and buried on the island’. Within three weeks he had sailed over in his ship, the "
        "Arvon, with friends following in other boats, to crown a new king.[[cite:tj0112b-trust-kings]] The crown was "
        "not gold but tin, and the crowning, so it is said, took place at the Narrows, the neck of land between the two "
        "halves of the island, with the new king standing on a chair and a little silver snuff box playing its part in the "
        "ceremony.[[cite:tj0112b-nation-coronation]] That crown survives. After many years in Liverpool’s Maritime "
        "Museum it has come home to Wales, and it can be seen today in Storiel in Bangor.[[cite:tj0112b-trust-kings]]",
        "## The Kings of the Island",
        "The king crowned in August 1826 was John Williams of Cristin Uchaf, born in 1799, a farmer and the island’s "
        "agent for Trinity House. He was a seaman of real courage: in 1833 he sailed the barque Lady Douglas to safety "
        "at St Tudwal’s Islands. The sea he knew so well took him in the end, for he was drowned in the Swnt on 14 April "
        "1841, and he lies at Aberdaron.[[cite:tj0112b-trust-kings]] His son, John Williams II, was born the day before "
        "he died, far too young to follow him, and the island waited many years for its next king.[[cite:tj0112b-nation-coronation]]",
        "In the meantime Enlli had its bishop. The Reverend Robert Williams, born in 1796, came to live on the island in "
        "1824 and stayed until his death in 1875. He was a Calvinistic Methodist minister and farmer of Hen Dŷ, so well "
        "loved that he was called Esgob Enlli, the Bishop of Enlli, and some remembered him and his wife Siân as king and "
        "queen. Preaching on temperance at Betws-y-Coed, he told the congregation that on the land where he lived there "
        "was a king and queen who had signed the pledge.[[cite:tj0112b-trust-kings]]",
        "John Williams II took the crown at the end of the nineteenth century, and after him came the last and most "
        "famous of the line, Love Pritchard, born at Tŷ Pellaf in 1842.[[cite:tj0112b-trust-kings]] Brenda Chamberlain "
        "remembered him wearing his light metal crown, ‘chased with a design of seahorses and shells’, a little to one "
        "side, and the poet Roy Campbell recalled that even in his eighties he could pick up a sack of flour with one hand. "
        "Sir Mortimer Wheeler met him in an Aberdaron inn in 1922.[[cite:tj0112b-nation-coronation,tj0112b-trust-kings]]",
        "It was in Love Pritchard’s reign that the island began to empty. In 1926 he himself photographed the little "
        "flotilla of boats carrying families away to the mainland, and he told a newspaper plainly why: ‘We have not "
        "enough men to row boats off for us and look after the cattle.’[[cite:tj0112b-nation-coronation]] He died in "
        "1927 and was buried in Aberdaron churchyard, close to the beach, looking across to his island.[[cite:tj0112b-trust-history]]",
        "## Lord Newborough’s Island",
        "The island those families left behind had been rebuilt only fifty years before. In the 1870s Lord Newborough "
        "built the houses that stand on Enlli today, all except Carreg Bach. In 1875 a proper school was opened for the "
        "twelve children then on the island, though there are records of children being taught here as early as 1771, "
        "and in the same year, at the tenants’ own request, he built the chapel that still stands open for worship. In "
        "1878 came the foghorn, Corn Enlli, to warn ships in the mist.[[cite:tj0112b-trust-history]]",
        "The lighthouse on Trwyn Diban had cost £5,470. It was given a new lantern in 1856 that served until 2014, and "
        "for more than a century and a half its keepers were part of the island’s close community, until the light was "
        "made automatic in 1987. Today a red LED light shines from the tower, watched over from the Trinity House "
        "centre at Harwich.[[cite:tj0112b-trust-history]]",
        "The fields themselves keep older memories. From the mountain the old boundaries can be traced in a close "
        "pattern of small fields. One is Cae Gwenyn, the bee field, where hives once stood. Another, at the north end, is "
        "Cae’r Groes, the field of the cross, where it is said a great wooden cross stood in the Middle Ages for pilgrims "
        "to steer by as they crossed the Swnt.[[cite:tj0112b-trust-land]]",
        "## The Bardsey Apple",
        "Enlli gave the world one more small wonder. A birdwatcher staying at Cristin was using apples to draw birds, "
        "and another visitor, Ian Sturrock, an expert on fruit trees, saw that these were no ordinary apples. He traced "
        "them to an old, knobbly tree growing against the south wall of Plas Bach. The islanders had eaten its fruit for "
        "generations without ever knowing its name.[[cite:tj0112b-trust-land]]",
        "Ian Sturrock took the apples to the Brogdale Horticultural Trust, where Dr Joan Morgan, an authority on British "
        "apples, declared it the rarest apple in the world: streaked with pink over cream, ridged, with a high crown, and "
        "with the scent and taste of lemon. It may well be the last survivor of an orchard planted by the monks, and "
        "today young trees grafted from it are grown for gardens and orchards.[[cite:tj0112b-trust-land]]",
        "## Brenda Chamberlain and the Tide-Race",
        "In 1947 the artist and poet Brenda Chamberlain came to live on Enlli, and she stayed until "
        "1962. The paintings she made on the walls of her home are being restored today with help from the Heritage "
        "Lottery.[[cite:tj0112b-trust-arts]] Out of those years came her book Tide-race, one of the finest ever written "
        "about a Welsh island.[[cite:tj0112b-nation-coronation,tj0112b-jones-tiderace]]",
        "The sculptor Jonah Jones, her friend, described the crossing she knew. From the mainland the island rises off "
        "Braich-y-pwll ‘like a hump-backed whale’, hiding its gentler western slopes behind its mountain. Only two miles "
        "of water separate Enlli from Llŷn, but the voyage from Aberdaron, round Pen y Cil and over the Sound, is "
        "nearer six, and when the tide is running the opposing floods can meet with a wall of water a foot high between "
        "them. Brenda Chamberlain, following Homer, called those waters ‘wine-dark’. She wrote too of the island’s ‘old "
        "people’, bearded men in faded photographs, ‘more heroic’ than men are now.[[cite:tj0112b-jones-tiderace]]",
        "## R. S. Thomas at Aberdaron",
        "!! person-r-s-thomas",
        "From 1967 to 1978 the poet R. S. Thomas was vicar of Aberdaron, the parish where the pilgrims took ship. He "
        "described Llŷn as a bough suspended between sea and sky, and there, on a peninsula crossed by the old pilgrim "
        "paths, he found what he called a ‘laboratory of the spirit’, and wrote the great religious poems of his later "
        "life.[[cite:tj0112b-dwb-rsthomas]] After he left the ministry he gave his time and his voice to the causes he "
        "loved, among them Cymraeg and the heritage of Ynys Enlli and Llŷn.[[cite:tj0112b-dwb-rsthomas]]",
        "-> person-r-s-thomas.html | R. S. Thomas",
        "His poem Pilgrimages begins with the island itself: ‘Bardsey is an island there is no going / to but in a small "
        "boat the way / the saints went’.[[cite:tj0112b-trust-spirit]] No line sums up Enlli better. Every visitor still "
        "comes as Cadfan came, by boat across the Swnt, and lands under Pen Cristin at the Cafn.[[cite:tj0112b-trust-spirit]]",
        "## The Island Kept Alive",
        "When the last king’s people left, Enlli might have been abandoned for good. It was not. In 1953 the Bardsey Bird "
        "and Field Observatory was founded, and in 1978 a campaign was launched to buy the island from the Hon. Michael "
        "Pearson. The Bardsey Island Trust was formed in 1979 and has cared for it ever since.[[cite:tj0112b-trust-history]]",
        "The island is still farmed and fished. Cattle came back in 2008 to graze the heath and wetland, and even the "
        "beetles in their dung help young choughs grow strong. Two island families still catch crab and lobster in the "
        "waters around Enlli, as islanders have for generations, while Risso’s dolphins and grey seals raise their young "
        "close by.[[cite:tj0112b-trust-land]] Artists come to stay and work every summer, as Brenda Chamberlain once did.[[cite:tj0112b-trust-arts]]",
        "And the pilgrims still come. The roofless tower of the Augustinian abbey has been made ready for services in the "
        "open air, and a stone cross beside it remembers the twenty thousand saints. A short pilgrim route leads by the "
        "lighthouse, the abbey ruins and the holy well, a chaplain lives on the island through the summer, and prayers are "
        "said in the oratory each week.[[cite:tj0112b-trust-spirit]] Fourteen centuries after Cadfan and Lleuddad landed "
        "here, Enlli is still what it was to Meilyr: an island of the saints, at the end of the road.",
    ],
    cy=[
        "## Y Bardd a Fynnai Orwedd yn Enlli",
        "Disgleiriodd golau 1821 ar ynys y canwyd ei chlod ers saith gan mlynedd cyn hynny. Roedd beirdd mwyaf y "
        "tywysogion yn adnabod Enlli’n dda. Canodd Meilyr Brydydd, pencerdd Gruffudd ap Cynan yn Aberffraw a’r cynharaf "
        "o’r Gogynfeirdd, feirdd y tywysogion, farwnad ei arglwydd yn 1137, ac ynddi, meddai J. E. Lloyd, mae ysbryd y "
        "deffroad Cymreig dan dywysogion Gwynedd yn llefaru am y tro cyntaf ym marddoniaeth Gymraeg. Pan ddaeth Meilyr i "
        "lunio’i farwysgafn ei hun, ei ddymuniad olaf oedd cael ei gladdu yn Enlli, ymhlith y saint.[[cite:tj0112b-dwb-meilyr]] "
        "Cadwodd ei fab Gwalchmai a’i wyrion y grefft ar ei ôl, ac mae enwau Trefeilyr a Threwalchmai ym Môn yn dal i "
        "gofio’r teulu.[[cite:tj0112b-dwb-meilyr]]",
        "-> person-meilyr-brydydd.html | Meilyr Brydydd",
        "Mae’r dymuniad hwnnw’n dweud mwy wrthym nag y gallai unrhyw siarter. I Gymry’r ddeuddegfed ganrif, gorwedd ym "
        "mhridd ynys Cadfan oedd y diwedd gorau y gallai dyn obeithio amdano. Ni ofynnodd bardd brenin mwyaf ei oes am "
        "gael gorwedd yn Aberffraw, wrth ymyl y llys a wasanaethodd, ond dros y Swnt, gyda’r ugain mil.",
        "## Rhubanau a Choron",
        "Ymhell wedi i’r canoniaid fynd, cadwodd yr ynys deyrnas ei hun. Adroddodd William Bingley, yn ei lyfr ar ogledd Cymru "
        "yn 1804, am y diwrnod mwyaf a welodd yr ynyswyr erioed. Ryw wyth mlynedd ynghynt, roedd y perchennog, yr "
        "Arglwydd Newborough, wedi dod drosodd gyda’r Arglwyddes Newborough a rhyw ddeugain o westeion mewn smaciau "
        "pysgota o Borthor. Codwyd pebyll mawr, ciniawodd y cwmni cyfan yn yr awyr agored, ac yna casglwyd yr holl "
        "ynyswyr mewn cylch. Rhoes yr Arglwyddes Newborough gapiau a rhubanau ar y gwragedd, rhoes yr Arglwydd "
        "Newborough hetiau i’r dynion, a gwahaniaethwyd brenin a brenhines yr ynys oddi wrth y lleill â rhuban "
        "ychwanegol.[[cite:tj0112b-trust-kings]]",
        "Ym mis Gorffennaf 1826, ymhlith llythyrau am gynllun y goleudy newydd, cyrhaeddodd y newydd at yr Arglwydd "
        "Newborough fod hen Frenin Enlli druan wedi marw a’i gladdu ar yr ynys. O fewn tair wythnos roedd wedi hwylio "
        "drosodd yn ei long, yr Arvon, a’i gyfeillion yn dilyn mewn cychod eraill, i goroni brenin newydd.[[cite:tj0112b-trust-kings]] "
        "Nid aur oedd y goron ond tun, ac yn ôl yr hanes cynhelid y coroni ar y Culdir, y gwddf o dir rhwng dau hanner yr "
        "ynys, a’r brenin newydd yn sefyll ar gadair a blwch snisin bach arian yn rhan o’r ddefod.[[cite:tj0112b-nation-coronation]] "
        "Mae’r goron honno wedi goroesi. Wedi blynyddoedd lawer yn Amgueddfa Forwrol Lerpwl daeth adref i Gymru, ac fe’i "
        "gwelir heddiw yn Storiel ym Mangor.[[cite:tj0112b-trust-kings]]",
        "## Brenhinoedd yr Ynys",
        "Y brenin a goronwyd ym mis Awst 1826 oedd John Williams, Cristin Uchaf, a anwyd yn 1799, yn ffermwr ac yn "
        "asiant Trinity House ar yr ynys. Morwr gwirioneddol ddewr ydoedd: yn 1833 hwyliodd y barc Lady Douglas i "
        "ddiogelwch at Ynysoedd Tudwal. Y môr a adwaenai mor dda a’i cymerodd yn y diwedd, oherwydd boddodd yn y Swnt ar "
        "14 Ebrill 1841, ac yn Aberdaron y gorwedd.[[cite:tj0112b-trust-kings]] Ganwyd ei fab, John Williams II, y "
        "diwrnod cyn iddo farw, yn llawer rhy ifanc i’w ddilyn, a bu’r ynys yn aros flynyddoedd lawer am ei brenin "
        "nesaf.[[cite:tj0112b-nation-coronation]]",
        "Yn y cyfamser roedd gan Enlli ei hesgob. Daeth y Parchedig Robert Williams, a anwyd yn 1796, i fyw ar yr ynys yn "
        "1824 ac arhosodd yno hyd ei farw yn 1875. Gweinidog gyda’r Methodistiaid Calfinaidd a ffermwr Hen Dŷ ydoedd, mor "
        "annwyl nes ei alw’n Esgob Enlli, a chofiai rhai amdano ef a’i wraig Siân fel brenin a brenhines. Wrth bregethu "
        "ar ddirwest ym Metws-y-Coed, dywedodd wrth y gynulleidfa fod ar y tir lle’r oedd yn byw frenin a brenhines a oedd "
        "wedi arwyddo’r ardystiad.[[cite:tj0112b-trust-kings]]",
        "Cymerodd John Williams II y goron ar ddiwedd y bedwaredd ganrif ar bymtheg, ac ar ei ôl daeth yr olaf a’r enwocaf "
        "o’r llinach, Love Pritchard, a anwyd yn Nhŷ Pellaf yn 1842.[[cite:tj0112b-trust-kings]] Cofiai Brenda "
        "Chamberlain ef yn gwisgo’i goron fetel ysgafn, wedi’i cherfio â morfeirch a chregyn, ychydig ar osgo, a chofiai’r "
        "bardd Roy Campbell y gallai, ac yntau yn ei wythdegau, godi sach o flawd ag un llaw. Cyfarfu Syr Mortimer Wheeler "
        "ag ef mewn tafarn yn Aberdaron yn 1922.[[cite:tj0112b-nation-coronation,tj0112b-trust-kings]]",
        "Yn nheyrnasiad Love Pritchard y dechreuodd yr ynys wagio. Yn 1926 tynnodd ef ei hun luniau o’r fflyd fach o "
        "gychod yn cludo teuluoedd ymaith i’r tir mawr, a dywedodd wrth bapur newydd yn blaen pam: nid oedd digon o ddynion "
        "i rwyfo’r cychod drostynt ac i edrych ar ôl y gwartheg.[[cite:tj0112b-nation-coronation]] Bu farw yn 1927 a’i "
        "gladdu ym mynwent Aberdaron, yn agos at y traeth, yn edrych draw at ei ynys.[[cite:tj0112b-trust-history]]",
        "## Ynys yr Arglwydd Newborough",
        "Hanner can mlynedd yn unig ynghynt yr ailadeiladwyd yr ynys a adawodd y teuluoedd hynny. Yn y 1870au cododd yr "
        "Arglwydd Newborough y tai sy’n sefyll ar Enlli heddiw, pob un ond Carreg Bach. Yn 1875 agorwyd ysgol iawn i’r "
        "deuddeg plentyn oedd ar yr ynys bryd hynny, er bod cofnod o addysgu plant yma mor gynnar â 1771, ac yn yr un "
        "flwyddyn, ar gais y tenantiaid eu hunain, cododd y capel sy’n dal ar agor i addoli. Yn 1878 daeth y corn niwl, "
        "Corn Enlli, i rybuddio llongau yn y niwl.[[cite:tj0112b-trust-history]]",
        "Roedd y goleudy ar Drwyn Diban wedi costio £5,470. Cafodd lusern newydd yn 1856 a fu’n gwasanaethu hyd 2014, ac am "
        "fwy na chanrif a hanner roedd ei geidwaid yn rhan o gymuned glos yr ynys, nes i’r golau gael ei awtomeiddio yn "
        "1987. Heddiw mae golau LED coch yn disgleirio o’r tŵr, dan ofal canolfan Trinity House yn Harwich.[[cite:tj0112b-trust-history]]",
        "Mae’r caeau eu hunain yn cadw atgofion hŷn. O’r mynydd gellir olrhain yr hen ffiniau mewn patrwm clos o gaeau "
        "bychain. Un yw Cae Gwenyn, lle safai cychod gwenyn gynt. Un arall, yn y pen gogleddol, yw Cae’r Groes, lle "
        "dywedir y safai croes bren fawr yn yr Oesoedd Canol i bererinion lywio tuag ati wrth groesi’r Swnt.[[cite:tj0112b-trust-land]]",
        "## Afal Enlli",
        "Rhoes Enlli un rhyfeddod bach arall i’r byd. Roedd gwyliwr adar a arhosai yng Nghristin yn defnyddio afalau i "
        "ddenu adar, a gwelodd ymwelydd arall, Ian Sturrock, arbenigwr ar goed ffrwythau, nad afalau cyffredin mo’r rhain. "
        "Olrheiniodd hwy i hen goeden gnotiog a dyfai yn erbyn mur deheuol Plas Bach. Bu’r ynyswyr yn bwyta’i ffrwyth ers "
        "cenedlaethau heb wybod erioed beth oedd ei enw.[[cite:tj0112b-trust-land]]",
        "Aeth Ian Sturrock â’r afalau at Ymddiriedolaeth Arddwriaethol Brogdale, lle datganodd Dr Joan Morgan, awdurdod ar "
        "afalau Prydain, mai hwn oedd afal prinnaf y byd: yn rhesog o binc dros hufen, yn grib i gyd, â choron uchel, ac "
        "arogl a blas lemwn arno. Mae’n ddigon posibl mai ef yw’r olaf i oroesi o berllan a blannwyd gan y mynaich, a "
        "heddiw tyfir coed ifanc wedi’u himpio ohono ar gyfer gerddi a pherllannau.[[cite:tj0112b-trust-land]]",
        "## Brenda Chamberlain a’r Tide-Race",
        "Yn 1947 daeth yr artist a’r bardd Brenda Chamberlain i fyw ar Enlli, ac arhosodd hyd 1962. "
        "Mae’r lluniau a beintiodd ar furiau ei chartref yn cael eu hadfer heddiw gyda chymorth y Loteri "
        "Treftadaeth.[[cite:tj0112b-trust-arts]] O’r blynyddoedd hynny y daeth ei llyfr Tide-race, un o’r goreuon a "
        "ysgrifennwyd erioed am ynys yng Nghymru.[[cite:tj0112b-nation-coronation,tj0112b-jones-tiderace]]",
        "Disgrifiodd y cerflunydd Jonah Jones, ei chyfaill, y fordaith a adwaenai hi. O’r tir mawr mae’r ynys yn codi oddi "
        "ar Fraich-y-pwll fel morfil cefngrwm, gan guddio’i llethrau gorllewinol mwyn y tu ôl i’w mynydd. Dwy filltir yn "
        "unig o ddŵr sydd rhwng Enlli a Llŷn, ond mae’r fordaith o Aberdaron, heibio Pen y Cil a thros y Swnt, yn nes at "
        "chwech, a phan fo’r llanw’n rhedeg gall y llifeiriant croes gyfarfod â mur o ddŵr troedfedd o uchder rhyngddynt. "
        "Galwodd Brenda Chamberlain, ar ôl Homer, y dyfroedd hynny’n ‘wine-dark’, yn dywyll fel gwin. Ysgrifennodd hefyd am "
        "‘hen bobl’ yr ynys, dynion barfog mewn hen ffotograffau pŵl, yn fwy arwrol na dynion heddiw.[[cite:tj0112b-jones-tiderace]]",
        "## R. S. Thomas yn Aberdaron",
        "!! person-r-s-thomas",
        "O 1967 hyd 1978 y bardd R. S. Thomas oedd ficer Aberdaron, y plwyf lle’r âi’r pererinion ar fwrdd llong. "
        "Disgrifiodd Lŷn fel cangen yn crogi rhwng môr ac awyr, ac yno, ar benrhyn a groesir gan hen lwybrau’r pererinion, "
        "y cafodd yr hyn a alwodd yn ‘labordy’r ysbryd’, ac yr ysgrifennodd gerddi crefyddol mawr diwedd ei "
        "oes.[[cite:tj0112b-dwb-rsthomas]] Wedi iddo adael y weinidogaeth rhoes ei amser a’i lais i’r achosion a garai, yn "
        "eu plith y Gymraeg a threftadaeth Ynys Enlli a Llŷn.[[cite:tj0112b-dwb-rsthomas]]",
        "-> person-r-s-thomas.html | R. S. Thomas",
        "Mae ei gerdd Pilgrimages yn dechrau gyda’r ynys ei hun: ynys yw Enlli, meddai, nad oes mynd iddi ond mewn cwch "
        "bach, y ffordd yr aeth y saint.[[cite:tj0112b-trust-spirit]] Nid oes llinell sy’n crynhoi Enlli’n well. Mae pob "
        "ymwelydd yn dal i ddod fel y daeth Cadfan, mewn cwch dros y Swnt, ac yn glanio dan Ben Cristin yn y Cafn.[[cite:tj0112b-trust-spirit]]",
        "## Cadw’r Ynys yn Fyw",
        "Pan adawodd pobl y brenin olaf, gallai Enlli fod wedi’i gadael am byth. Nid felly y bu. Yn 1953 sefydlwyd Gwylfa "
        "Adar a Maes Enlli, ac yn 1978 lansiwyd ymgyrch i brynu’r ynys gan yr Anrhydeddus Michael Pearson. Ffurfiwyd "
        "Ymddiriedolaeth Ynys Enlli yn 1979, ac mae wedi gofalu amdani byth oddi ar hynny.[[cite:tj0112b-trust-history]]",
        "Mae’r ynys yn dal i gael ei ffermio a’i physgota. Daeth gwartheg yn ôl yn 2008 i bori’r rhostir a’r gwlyptir, a "
        "hyd yn oed y chwilod yn eu tail sy’n helpu cywion y frân goesgoch i dyfu’n gryf. Mae dau deulu o’r ynys yn dal i "
        "ddal crancod a chimychiaid yn y dyfroedd o amgylch Enlli, fel y gwnaeth ynyswyr ers cenedlaethau, tra bo "
        "dolffiniaid Risso a morloi llwyd yn magu eu rhai bach gerllaw.[[cite:tj0112b-trust-land]] Daw artistiaid i aros "
        "a gweithio bob haf, fel y gwnaeth Brenda Chamberlain gynt.[[cite:tj0112b-trust-arts]]",
        "A daw’r pererinion o hyd. Paratowyd tŵr di-do’r abaty Awstinaidd ar gyfer gwasanaethau yn yr awyr agored, ac mae "
        "croes garreg wrth ei ymyl yn cofio’r ugain mil o saint. Mae llwybr pererindod byr yn arwain heibio’r goleudy, "
        "adfeilion yr abaty a’r ffynnon sanctaidd, mae caplan yn byw ar yr ynys drwy’r haf, a dywedir gweddïau yn yr "
        "oratori bob wythnos.[[cite:tj0112b-trust-spirit]] Bedair canrif ar ddeg wedi i Gadfan a Lleuddad lanio yma, mae "
        "Enlli o hyd yr hyn ydoedd i Feilyr: ynys y saint, ar ddiwedd y ffordd.",
    ],
)

# ---------------------------------------------------------------- Pennard Castle
_c("tj0112b-lloyd-1151", ("Lloyd, History of Wales", "Lloyd, Hanes Cymru"),
   "A History of Wales, vol. II, pp. 502–504: the sons of Gruffudd ap Rhys, 1151", _LLOYDBY,
   ("After Cadell ap Gruffudd was struck down near Tenby in 1151, his young brothers Maredudd and Rhys, now the sole "
    "leaders of the men of South Wales, used their hold on Cydweli to cross the Loughor into Gower, destroyed the "
    "castle which guarded the passage of the river and devastated the region; ‘their conquest of Gower enabled them "
    "to threaten’ Glamorgan.",
    "Wedi i Gadell ap Gruffudd gael ei daro i lawr ger Dinbych-y-pysgod yn 1151, defnyddiodd ei frodyr ifanc Maredudd a "
    "Rhys, yn awr unig arweinwyr gwŷr y De, eu gafael ar Gydweli i groesi’r Llwchwr i Ŵyr, dinistrio’r castell a "
    "warchodai’r rhyd a difrodi’r wlad; galluogodd eu concwest ar Ŵyr hwy i fygwth Morgannwg."),
   _LLOYD2)

_c("tj0112b-lloyd-1189", ("Lloyd, History of Wales", "Lloyd, Hanes Cymru"),
   "A History of Wales, vol. II, pp. 574–576: the Lord Rhys, 1189–1192", _LLOYDBY,
   ("On the death of Henry II in July 1189 the Lord Rhys made a great raid on the foreign colonies in South Wales: "
    "Rhos, Penfro, Gower and Carnwyllion were overrun, Laugharne and Llansteffan taken and Carmarthen besieged; in 1192 "
    "a long siege was laid to the castle of Swansea, whose fall, almost brought about by famine, would have given the "
    "Welsh the whole commote of Gower, but discord arose among the sons of Rhys and, after losing men by drowning, he "
    "withdrew.",
    "Ar farwolaeth Harri II ym mis Gorffennaf 1189 gwnaeth yr Arglwydd Rhys gyrch mawr ar drefedigaethau’r estron yn y "
    "De: goresgynnwyd Rhos, Penfro, Gŵyr a Charnwyllion, cipiwyd Talacharn a Llansteffan a gwarchaewyd Caerfyrddin; yn "
    "1192 gosodwyd gwarchae hir ar gastell Abertawe, a byddai ei gwymp, a fu bron â digwydd drwy newyn, wedi rhoi holl "
    "gwmwd Gŵyr i’r Cymry, ond cododd anghydfod ymhlith meibion Rhys ac, wedi colli gwŷr drwy foddi, ciliodd."),
   _LLOYD2)

_c("tj0112b-lloyd-1257", ("Lloyd, History of Wales", "Lloyd, Hanes Cymru"),
   "A History of Wales, vol. II, pp. 719–720: Llywelyn ap Gruffudd, 1257", _LLOYDBY,
   ("In February and March 1257 the northern army of Llywelyn ap Gruffudd was busy between the Tywi and the Tawe, "
    "‘winning the Welsh of Gower, Kidwelly and Carnwyllion to Llywelyn’s obedience’ and undermining the power of "
    "Patrick of Chaworth and William de Breos.",
    "Ym mis Chwefror a Mawrth 1257 roedd byddin ogleddol Llywelyn ap Gruffudd yn brysur rhwng Tywi a Thawe, yn ennill "
    "Cymry Gŵyr, Cydweli a Charnwyllion i ufudd-dod Llywelyn ac yn tanseilio grym Patrick de Chaworth a William de "
    "Breos."),
   _LLOYD2)

_c("tj0112b-hp-ruins", ("History Points", "History Points"), "Ruins of Pennard Castle, Gower", _HP,
   ("Norman lords built a ringwork here in the early 12th century, later a stone hall inside; by the early 14th century "
    "a curtain wall, a west tower and a twin-towered stone gatehouse on the east; the lordship of Gower held court here "
    "at times; stormy weather in the 13th and 14th centuries; in 1317 William de Braose III gave the castle’s hunting "
    "rights to his huntsman of Hunts Farm; the castle was a ruin by 1650; excavated in 1961, revealing rooms but no "
    "roofing material, suggesting thatch, and the lower ruins reburied; a scheduled monument with Pennard Golf Club as "
    "custodian; yellow whitlowgrass (Draba aizoides) grows on its walls, found in the UK only on Gower.",
    "Cododd arglwyddi Normanaidd gylchfur yma ar ddechrau’r 12fed ganrif, a neuadd gerrig y tu mewn yn ddiweddarach; "
    "erbyn dechrau’r 14eg ganrif llenfur, tŵr gorllewinol a phorthdy carreg â dau dŵr ar yr ochr ddwyreiniol; "
    "cynhaliai arglwyddiaeth Gŵyr lys yma ar adegau; tywydd stormus yn y 13eg a’r 14eg ganrif; yn 1317 rhoes William de "
    "Braose III hawliau hela’r castell i’w heliwr o Hunts Farm; roedd y castell yn adfail erbyn 1650; cloddiwyd yn "
    "1961, gan ddatgelu ystafelloedd ond dim deunydd toi, sy’n awgrymu to gwellt, ac ailgladdwyd rhan isaf yr "
    "adfeilion; heneb gofrestredig a Chlwb Golff Pennard yn geidwad; tyf y llysiau’r-bystwn melyn (Draba aizoides) ar ei "
    "muriau, nas ceir yn y DU ond yng Ngŵyr."),
   "https://historypoints.org/index.php?page=ruins-of-pennard-castle-gower")

_c("tj0112b-hp-village", ("History Points", "History Points"), "Village lost to sand, Pennard, Gower", _HP,
   ("A medieval village stood between here and the castle; its people were forced out by wind-blown sand; a church, "
    "probably of the 13th or 14th century, stood on the demesne; a survey of the manor in 1650 found the demesne lands "
    "‘wholly besanded by meanes of the nearnesse thereof unto the sea and rendered altogether unprofitable, lyeinge open "
    "as common’; the ruined church, now within the golf course, with walls up to 2.5 metres high, was rediscovered by "
    "the rector Edward Knight James about 1860, whose dig revealed an altar and four graves near it, three with one "
    "skeleton each and the fourth with six people; local tradition says the present St Mary’s holds elements taken from "
    "the old church; in 1983 pottery dated a house between church and castle to the 13th century.",
    "Safai pentref canoloesol rhwng y fan hon a’r castell; gyrrwyd ei bobl allan gan dywod a chwythwyd gan y gwynt; "
    "safai eglwys, o’r 13eg neu’r 14eg ganrif fwy na thebyg, ar y demên; cafodd arolwg o’r faenor yn 1650 fod tiroedd y "
    "demên wedi’u llwyr orchuddio â thywod oherwydd agosrwydd y môr ac yn gwbl ddiwerth, yn gorwedd yn agored fel tir "
    "comin; ailddarganfuwyd yr eglwys adfeiliedig, sydd bellach ar y cwrs golff, â muriau hyd at 2.5 metr o uchder, gan y "
    "rheithor Edward Knight James tua 1860, a datgelodd ei gloddio allor a phedwar bedd gerllaw, tri ag un sgerbwd yr un "
    "a’r pedwerydd â chwech o bobl; yn ôl traddodiad lleol mae rhannau o’r hen eglwys yn eglwys bresennol y Santes Fair; "
    "yn 1983 dyddiodd crochenwaith dŷ rhwng yr eglwys a’r castell i’r 13eg ganrif."),
   "https://historypoints.org/index.php?page=village-lost-to-sand-pennard-gower")

_c("tj0112b-ggat-burrows", ("Glamorgan-Gwent Archaeological Trust", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent"),
   "Historic Landscape Characterisation, Gower: HLCA 058 Penmaen and Pennard Burrows",
   ("Glamorgan-Gwent Archaeological Trust for Cadw", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent ar ran Cadw"),
   ("Pennard castle (SAM GM044) was first an earth and timber castle of the early twelfth century, rebuilt in stone in "
    "the late thirteenth; excavation by Alcock in the 1960s showed the remains to be extensive and the site likely the "
    "centre of the early manor of Pennard; St Mary’s church nearby, of the thirteenth century, nave and chancel; a "
    "peasant’s croft excavated in the 1980s by the Trust; by 1316 the burrows already existed, as William de Breos "
    "granted his ‘sandy waste’ to his huntsman; final abandonment some time in the sixteenth century; a rabbit warren "
    "at Pennard about 1320 and a pillow mound thought contemporary with the castle; golf played there since at least 1896.",
    "Castell pridd a phren o ddechrau’r ddeuddegfed ganrif oedd castell Pennard (SAM GM044) i ddechrau, a ailgodwyd mewn "
    "carreg ddiwedd y drydedd ganrif ar ddeg; dangosodd cloddio gan Alcock yn y 1960au fod yr olion yn helaeth a’r safle’n "
    "ganolfan faenor gynnar Pennard yn ôl pob tebyg; eglwys y Santes Fair gerllaw, o’r drydedd ganrif ar ddeg, corff a "
    "changell; cloddiwyd tyddyn gwerinwr yn y 1980au gan yr Ymddiriedolaeth; erbyn 1316 roedd y twyni’n bod eisoes, gan "
    "i William de Breos roi ei ‘dir diffaith tywodlyd’ i’w heliwr; cefnwyd arno’n derfynol rywbryd yn yr unfed ganrif ar "
    "bymtheg; cwningar ym Mhennard tua 1320 a thwmpath cwningod a ystyrir yn gyfoes â’r castell; chwaraewyd golff yno "
    "ers 1896 o leiaf."),
   "https://www.ggat.org.uk/cadw/historic_landscape/gower/english/Gower_058.htm")

_c("tj0112b-hp-myths", ("History Points", "History Points"), "Myths of Pennard Castle, Gower", _HP,
   ("Some legends say the castle took shape on the clifftop in a single night, and was wrecked in one night too, "
    "because its lord reacted nastily to the fair folk making merry within the walls; the fairies cursed it and it was "
    "quickly assailed by sand, and that same night Ireland’s beaches were stripped of their sand; a gwrach, in crow-like "
    "form, appears to families about to lose a loved one; anyone who slept within the ruins would die that night, go mad "
    "or wake up as a poet; a weeping woman is sometimes heard.",
    "Dywed rhai chwedlau i’r castell ymffurfio ar ben y clogwyn mewn un noson, a’i ddryllio mewn un noson hefyd, am i’w "
    "arglwydd ymddwyn yn gas at y tylwyth teg a oedd yn gwneud miri o fewn y muriau; melltithiodd y tylwyth teg ef a "
    "daeth y tywod drosto’n fuan, a’r un noson diosgwyd traethau Iwerddon o’u tywod; gwrach, ar ffurf brân, a ymddengys i "
    "deuluoedd sydd ar fin colli anwyliaid; byddai unrhyw un a gysgai yn yr adfeilion yn marw’r noson honno, yn mynd o’i "
    "gof neu’n deffro’n fardd; clywir weithiau wraig yn wylo."),
   "https://historypoints.org/index.php?page=myths-of-pennard-castle-gower")

_c("tj0112b-gwr-myths", ("GWR travel inspiration", "GWR, syniadau teithio"),
   "Myths and legends of Swansea Bay, Mumbles and Gower", ("Great Western Railway", "Great Western Railway"),
   ("According to the story, the castle’s lord attacked a group of dancing fairies, the Tylwyth Teg, after they "
    "disrupted his wedding feast, and as punishment the fairy queen summoned a powerful sandstorm that buried the castle.",
    "Yn ôl y stori, ymosododd arglwydd y castell ar dyrfa o’r Tylwyth Teg a oedd yn dawnsio wedi iddynt darfu ar wledd "
    "ei briodas, ac yn gosb galwodd brenhines y tylwyth teg storm dywod nerthol a gladdodd y castell."),
   "https://www.gwr.com/stations-and-destinations/travel-inspiration/blogs/myths-and-legends-of-swansea-bay-mumbles-and-gower")

ADD["place:pennard-castle"] = dict(
    en=[
        "## Gower Under the Princes Again",
        "The risings of 1136 and 1215 to 1217 were not the only times the Cymry won Gower back. In 1151 the young sons of "
        "Gruffudd ap Rhys, Maredudd and Rhys, now the leaders of all the men of the south, crossed the Loughor from "
        "Cydweli, destroyed the castle that guarded the river crossing and swept through Gower. Lloyd wrote that their "
        "conquest of Gower let them threaten Glamorgan itself.[[cite:tj0112b-lloyd-1151]]",
        "That younger brother grew up to be the Lord Rhys, and he never forgot Gower. When Henry II died in July 1189, "
        "Rhys made a great raid on the foreign settlements of the south, and Rhos, Penfro, Gower and Carnwyllion were "
        "overrun.[[cite:tj0112b-lloyd-1189]] In 1192 he laid a long siege to Swansea castle. Famine had almost brought "
        "it to surrender, and its fall would have given the whole commote of Gower back to the Cymry, before quarrels "
        "among his sons and the loss of men by drowning made him draw off.[[cite:tj0112b-lloyd-1189]]",
        "!! cast-oystermouth",
        "The last great Welsh advance came in 1257. In February and March of that year the army of Llywelyn ap Gruffudd "
        "was at work between the Tywi and the Tawe, ‘winning the Welsh of Gower, Kidwelly and Carnwyllion to Llywelyn’s "
        "obedience’ and undermining the power of William de Breos.[[cite:tj0112b-lloyd-1257]] The stone walls of Pennard "
        "rose in a land where the prince of Wales had been accepted as lord by the Cymry of the hills only a generation "
        "before.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## From Ringwork to Stone",
        "The first castle here was not of stone at all. Early in the twelfth century the Norman lords threw up a ringwork, "
        "a round enclosure of bank and ditch, and later built a stone hall inside it. By the early fourteenth century the "
        "castle had a curtain wall, a tower on the west and a stone gatehouse with twin towers facing east.[[cite:tj0112b-hp-ruins]] "
        "When Leslie Alcock dug here in 1961 he found the remains extensive, and judged that the site had probably been the "
        "centre of the early manor of Pennard.[[cite:tj0112b-ggat-burrows]] His trenches uncovered several rooms but no "
        "roofing slates or tiles, which suggests the castle was thatched, and the lower parts of the walls were buried "
        "again afterwards to keep them safe.[[cite:tj0112b-hp-ruins]]",
        "The walls are home to something rarer still. Yellow whitlowgrass, a small flowering plant that grows wild nowhere "
        "else in the United Kingdom but Gower, clings to the old stones. The castle is a scheduled monument today, and "
        "Pennard Golf Club, on whose links it stands, is its keeper.[[cite:tj0112b-hp-ruins]]",
        "## The Church Beneath the Sand",
        "The sand that troubled the castle came early. By 1316 there were already burrows at Pennard, for William de "
        "Breos granted his ‘sandy waste’ to his huntsman, and about 1320 there was a rabbit warren here.[[cite:tj0112b-ggat-burrows]] "
        "A village had grown up between the castle and the church of St Mary, a building of the thirteenth century with a "
        "nave and chancel, and in the 1980s archaeologists dug out one of its homes, a peasant’s croft, dated by its "
        "pottery to the thirteenth century.[[cite:tj0112b-ggat-burrows,tj0112b-hp-village]]",
        "Year by year the west wind drove the dunes over the fields. When the manor was surveyed in 1650, its home lands "
        "were found ‘wholly besanded by meanes of the nearnesse thereof unto the sea and rendered altogether unprofitable, "
        "lyeinge open as common’.[[cite:tj0112b-hp-village]] The old church vanished under the sand. About 1860 the "
        "rector, Edward Knight James, found it again and dug down to the altar. Near it lay four graves: three held one "
        "person each, and the fourth held six. Local tradition says that stones from the lost church were carried to the "
        "present St Mary’s, so that something of the old parish still stands.[[cite:tj0112b-hp-village]]",
        "## The Night of the Tylwyth Teg",
        "!! land-three-cliffs",
        "Gower has its own explanation for all this, and it is a fine one. The story says that the castle rose on the "
        "clifftop in a single night. Its lord was to be married, and on the night of his wedding feast the Tylwyth Teg, "
        "the fair folk, came dancing within the walls to share the joy. The lord, angry at the disturbance, attacked "
        "them.[[cite:tj0112b-gwr-myths,tj0112b-hp-myths]] So the queen of the Tylwyth Teg called up a great storm "
        "of sand, and in one night the castle was buried, and the village with it. That same night, the story says, the "
        "beaches of Ireland were stripped bare of their sand.[[cite:tj0112b-gwr-myths,tj0112b-hp-myths]]",
        "The old people of Gower told more besides. A gwrach, a hag in the shape of a crow, was said to appear to families "
        "about to lose someone dear, and a woman is sometimes heard weeping among the ruins. Anyone who dared to sleep "
        "inside the walls, they said, would die that night, go mad, or wake up a poet.[[cite:tj0112b-hp-myths]] It is a "
        "very Welsh curse that holds out poetry as one of its three fates, and on these cliffs, where Vernon Watkins "
        "later made his home, it does not seem so far from the truth.",
    ],
    cy=[
        "## Gŵyr dan y Tywysogion Eto",
        "Nid gwrthryfeloedd 1136 a 1215 i 1217 oedd yr unig adegau i’r Cymry ennill Gŵyr yn ôl. Yn 1151 croesodd meibion "
        "ifanc Gruffudd ap Rhys, Maredudd a Rhys, a oedd erbyn hynny’n arweinwyr holl wŷr y De, y Llwchwr o Gydweli, "
        "dinistrio’r castell a warchodai’r rhyd a sgubo drwy Ŵyr. Ysgrifennodd Lloyd fod eu concwest ar Ŵyr wedi’u galluogi "
        "i fygwth Morgannwg ei hun.[[cite:tj0112b-lloyd-1151]]",
        "Tyfodd y brawd iau hwnnw i fod yn Arglwydd Rhys, ac nid anghofiodd Ŵyr byth. Pan fu farw Harri II ym mis "
        "Gorffennaf 1189, gwnaeth Rhys gyrch mawr ar drefedigaethau’r estron yn y De, a goresgynnwyd Rhos, Penfro, Gŵyr a "
        "Charnwyllion.[[cite:tj0112b-lloyd-1189]] Yn 1192 gosododd warchae hir ar gastell Abertawe. Roedd newyn bron â’i "
        "orfodi i ildio, a byddai ei gwymp wedi rhoi holl gwmwd Gŵyr yn ôl i’r Cymry, cyn i gwerylon ymhlith ei feibion a "
        "cholli gwŷr drwy foddi beri iddo gilio.[[cite:tj0112b-lloyd-1189]]",
        "!! cast-oystermouth",
        "Daeth y cyrch Cymreig mawr olaf yn 1257. Ym mis Chwefror a Mawrth y flwyddyn honno roedd byddin Llywelyn ap "
        "Gruffudd wrthi rhwng Tywi a Thawe, yn ennill Cymry Gŵyr, Cydweli a Charnwyllion i ufudd-dod Llywelyn ac yn "
        "tanseilio grym William de Breos.[[cite:tj0112b-lloyd-1257]] Cododd muriau cerrig Pennard mewn gwlad lle’r oedd "
        "Cymry’r bryniau wedi derbyn tywysog Cymru’n arglwydd genhedlaeth yn unig ynghynt.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## O Gylchfur i Garreg",
        "Nid o garreg yr oedd y castell cyntaf yma o gwbl. Yn gynnar yn y ddeuddegfed ganrif cododd yr arglwyddi "
        "Normanaidd gylchfur, lloc crwn o glawdd a ffos, ac yn ddiweddarach adeiladwyd neuadd gerrig y tu mewn iddo. Erbyn "
        "dechrau’r bedwaredd ganrif ar ddeg roedd gan y castell lenfur, tŵr ar y gorllewin a phorthdy carreg â dau dŵr yn "
        "wynebu’r dwyrain.[[cite:tj0112b-hp-ruins]] Pan gloddiodd Leslie Alcock yma yn 1961 cafodd fod yr olion yn helaeth, "
        "a barnodd mai’r safle hwn oedd canolfan faenor gynnar Pennard yn ôl pob tebyg.[[cite:tj0112b-ggat-burrows]] "
        "Datgelodd ei ffosydd sawl ystafell ond dim llechi na theils to, sy’n awgrymu mai to gwellt oedd ar y castell, ac "
        "ailgladdwyd rhannau isaf y muriau wedyn i’w cadw’n ddiogel.[[cite:tj0112b-hp-ruins]]",
        "Mae’r muriau’n gartref i rywbeth prinnach fyth. Mae llysiau’r-bystwn melyn, planhigyn blodeuog bach nad yw’n tyfu’n "
        "wyllt yn unman arall yn y Deyrnas Unedig ond Gŵyr, yn glynu wrth yr hen gerrig. Heneb gofrestredig yw’r castell "
        "heddiw, a Chlwb Golff Pennard, y saif ar ei gwrs, yw ei geidwad.[[cite:tj0112b-hp-ruins]]",
        "## Yr Eglwys dan y Tywod",
        "Daeth y tywod a boenodd y castell yn gynnar. Erbyn 1316 roedd twyni eisoes ym Mhennard, oherwydd rhoes William de "
        "Breos ei ‘dir diffaith tywodlyd’ i’w heliwr, a thua 1320 roedd cwningar yma.[[cite:tj0112b-ggat-burrows]] Roedd "
        "pentref wedi tyfu rhwng y castell ac eglwys y Santes Fair, adeilad o’r drydedd ganrif ar ddeg â chorff a changell, "
        "ac yn y 1980au cloddiodd archaeolegwyr un o’i gartrefi, tyddyn gwerinwr, a ddyddiwyd gan ei grochenwaith i’r "
        "drydedd ganrif ar ddeg.[[cite:tj0112b-ggat-burrows,tj0112b-hp-village]]",
        "Flwyddyn ar ôl blwyddyn gyrrodd gwynt y gorllewin y twyni dros y caeau. Pan arolygwyd y faenor yn 1650, cafwyd bod "
        "ei thiroedd cartref wedi’u llwyr orchuddio â thywod oherwydd agosrwydd y môr, yn gwbl ddiwerth ac yn gorwedd yn "
        "agored fel tir comin.[[cite:tj0112b-hp-village]] Diflannodd yr hen eglwys dan y tywod. Tua 1860 daeth y rheithor, "
        "Edward Knight James, o hyd iddi eto a chloddio i lawr at yr allor. Gerllaw gorweddai pedwar bedd: roedd un person "
        "ym mhob un o dri ohonynt, a chwech yn y pedwerydd. Yn ôl traddodiad lleol cariwyd cerrig o’r eglwys goll i eglwys "
        "bresennol y Santes Fair, fel bod rhywbeth o’r hen blwyf yn dal i sefyll.[[cite:tj0112b-hp-village]]",
        "## Noson y Tylwyth Teg",
        "!! land-three-cliffs",
        "Mae gan Ŵyr ei hesboniad ei hun am hyn oll, ac un gwych ydyw. Mae’r stori’n dweud i’r castell godi ar ben y "
        "clogwyn mewn un noson. Roedd ei arglwydd i briodi, ac ar noson gwledd y briodas daeth y Tylwyth Teg i ddawnsio o "
        "fewn y muriau i rannu’r llawenydd. Ymosododd yr arglwydd arnynt, yn ddig am y tarfu.[[cite:tj0112b-gwr-myths,tj0112b-hp-myths]] "
        "Felly galwodd brenhines y Tylwyth Teg storm fawr o dywod, ac mewn un noson claddwyd y castell, a’r pentref gydag "
        "ef. Yr un noson, medd y stori, diosgwyd traethau Iwerddon o’u tywod i gyd.[[cite:tj0112b-gwr-myths,tj0112b-hp-myths]]",
        "Roedd gan hen bobl Gŵyr ragor i’w ddweud. Dywedid bod gwrach, ar ffurf brân, yn ymddangos i deuluoedd a oedd ar fin "
        "colli rhywun annwyl, a chlywir weithiau wraig yn wylo ymhlith yr adfeilion. Byddai unrhyw un a feiddiai gysgu o "
        "fewn y muriau, meddent, yn marw’r noson honno, yn mynd o’i gof, neu’n deffro’n fardd.[[cite:tj0112b-hp-myths]] "
        "Melltith Gymreig iawn yw honno sy’n cynnig barddoniaeth yn un o’i thair tynged, ac ar y clogwyni hyn, lle "
        "gwnaeth Vernon Watkins ei gartref yn ddiweddarach, nid yw’n ymddangos mor bell o’r gwir.",
    ],
)
