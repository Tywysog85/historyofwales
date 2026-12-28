"""The Cymry and New Zealand: a long read (story-wales-new-zealand.html, /en/long-reads/wales-new-zealand, /cy/erthyglau/cymru-seland-newydd).
For Waitangi Day, 6 February.

Read for this page (no Wikipedia): Heritage New Zealand list entries 3207 (Cambrians), 9259 (Hughes' Cottage); Nation.Cymru, 23 April 2023,
30 May 2017, 26 November 2024 and 19 July 2025; Otago Daily Times, 6 January 2022; Dictionary of Welsh Biography (Samwell, W. M. Evans, J. H. Howell);
Waitangi Tribunal; Stats NZ, 2023 Census; NZ Herald, 14 December 2022; RNZ, 5 July 2018; Scoop, October 2016; Southern Discoveries and
milford-sound.co.nz (Milford Sound). Refused, so not used and not listed: Te Ara and the Dictionary of New Zealand Biography, Papers Past, NZHistory,
Early New Zealand Books, the Grono family site, the Australian Dictionary of Biography, Welsh Newspapers Online.
Sources differ on the year Grono named Milford Haven (1823 or 1812): the two used here give 1823. Owen Owens died in 1911 (Heritage New Zealand).
"""
from lrkit import SA2, SA4, PD, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-nz-")
_HNZ = "https://www.heritage.org.nz/list-details/3207/Cambrians-Historic-Area"
_HUG = "https://www.heritage.org.nz/list-details/9259/Listing"
_NAT = "https://nation.cymru/culture/letter-from-cambrians-otago-new-zealand"
_ODT = "https://www.odt.co.nz/lifestyle/summer-times/quiet-settlement-under-dunstans"
_SAM = "https://biography.wales/article/s-SAMW-DAV-1751.html"
_WME = "https://biography.wales/article/s-EVAN-MEI-1826.html"
_HOW = "https://biography.wales/article/s2-HOWE-HEN-1869.html"
_TRI = "https://waitangitribunal.govt.nz/en/about/the-treaty/about-the-treaty"
_SDI = "https://www.southerndiscoveries.co.nz/milford-sound-history/"
_MIL = "https://www.milford-sound.co.nz/about/milford-sound-history/"
_STA = "https://tools.summaries.stats.govt.nz/ethnic-group/welsh"
_RNZ = "https://www.rnz.co.nz/national/programmes/afternoons/audio/2018652324/the-history-of-the-welsh-in-new-zealand"
_SCO = "https://www.scoop.co.nz/stories/CU1610/S00211/welsh-born-mari-morgan-to-conduct-cymanfa-ganu-in-nz.htm"
_LLA = "https://nation.cymru/culture/conductor-reflects-on-new-zealand-youth-choirs-triumphant-visit-to-wales"
_HAK = "https://nation.cymru/news/maori-activists-stun-eisteddfod-onlookers"
_URD = "https://www.nzherald.co.nz/kahu/young-welsh-language-champions-here-to-experience-te-ao-maori-and-rugby/6KFZQMD6YJDUNF5JMIOE6H557I/"
_WAI = "https://nation.cymru/feature/welsh-speaking-students-bond-on-trip-exploring-maori-culture"

FIGS = {
    "nz-milford": fig("Milford Haven town - geograph.org.uk - 3558574.jpg", "Jonathan Billinger", SA2,
        "Milford Haven in Pembrokeshire, whose name went to the far side of the world",
        "Aberdaugleddau yn Sir Benfro, yr aeth ei enw Saesneg, Milford Haven, i ben draw’r byd", 800, 451),
    "nz-dinorwig": fig("Chwarel Dinorwig World Heritage Site, from a drone 02.jpg", "Llywelyn2000", SA4,
        "The old Dinorwig slate quarry at Llanberis: Owen Owens worked in the Llanberis quarries from the age of twelve",
        "Hen chwarel lechi Dinorwig yn Llanberis: bu Owen Owens yn gweithio yn chwareli Llanberis o’i ddeuddeg oed", 1280, 960),
    "nz-programme": fig("The official programme. New Zealand v Wales. Cardiff Arms Park, December 16th, 1905. Printed and published by Rees' Electric Press, Plymouth Street, Cardiff, in conjunction with the Welsh Football (21311280700).jpg",
        "National Library NZ on The Commons", PD,
        "The programme for the match of 16 December 1905: a red dragon, and two silver ferns",
        "Rhaglen gêm 16 Rhagfyr 1905: draig goch, a dwy redynen arian", 614, 1000),
}

CITES = dict([
    _src("hnz", "Heritage New Zealand, Cambrians", "Heritage New Zealand, Cambrians", "Cambrians Historic Area, List No. 3207", "Heather Bauchop, Heritage New Zealand Pouhere Taonga", "Heather Bauchop, Heritage New Zealand Pouhere Taonga",
         "The full history of Welshman’s Gully: the families, Owen Owens, the hotel, the school, St David’s Day and the change of name.",
         "Hanes llawn Welshman’s Gully: y teuluoedd, Owen Owens, y gwesty, yr ysgol, Dydd Gŵyl Dewi a newid yr enw.", _HNZ),
    _src("hug", "Heritage New Zealand, Hughes’ Cottage", "Heritage New Zealand, bwthyn Hughes", "Hughes’ Cottage (Former), List No. 9259", "Heritage New Zealand Pouhere Taonga", "Heritage New Zealand Pouhere Taonga",
         "Thomas Hughes of Carmarthenshire, and how Vinegar Hill got its name.", "Thomas Hughes o Sir Gaerfyrddin, a sut y cafodd Vinegar Hill ei enw.", _HUG),
    _src("nat", "Nation.Cymru, 23 April 2023", "Nation.Cymru, 23 Ebrill 2023", "Letter from Cambrians (Otago, New Zealand)", "Nation.Cymru", "Nation.Cymru",
         "John Morgan of Nantyglo, the calico chapel and the words on Owen Owens’s stone.", "John Morgan o Nant-y-glo, y capel calico a’r geiriau ar garreg Owen Owens.", _NAT),
    _src("odt", "Otago Daily Times, 6 January 2022", "Otago Daily Times, 6 Ionawr 2022", "Quiet settlement under Dunstans", "Hamish MacLean, Otago Daily Times", "Hamish MacLean, Otago Daily Times",
         "Cambrians today.", "Cambrians heddiw.", _ODT),
    _src("sam", "Dictionary of Welsh Biography, David Samwell", "Y Bywgraffiadur Cymreig, David Samwell", "SAMWELL, DAVID (1751–1798), naval surgeon and poet", "W. Ll. Davies, Dictionary of Welsh Biography", "W. Ll. Davies, Y Bywgraffiadur Cymreig",
         "The verses of St David’s Day 1777, written on Cook’s ship between New Zealand and Tahiti.", "Penillion Gŵyl Ddewi 1777, a luniwyd ar long Cook rhwng Seland Newydd a Tahiti.", _SAM),
    _src("wme", "Dictionary of Welsh Biography, William Meirion Evans", "Y Bywgraffiadur Cymreig, William Meirion Evans", "EVANS, WILLIAM MEIRION (1826–1883), miner, minister and editor", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Yr Ymwelydd, the Welsh monthly for Victoria and New Zealand.", "Yr Ymwelydd, y misolyn Cymraeg i Victoria a Seland Newydd.", _WME),
    _src("how", "Dictionary of Welsh Biography, John Henry Howell", "Y Bywgraffiadur Cymreig, John Henry Howell", "HOWELL, JOHN HENRY (1869–1944), pioneer of technical education in New Zealand", "E. D. Jones, Dictionary of Welsh Biography", "E. D. Jones, Y Bywgraffiadur Cymreig",
         "From Aberystwyth to the technical colleges of Christchurch and Wellington.", "O Aberystwyth i golegau technegol Christchurch a Wellington.", _HOW),
    _src("tri", "Waitangi Tribunal, About the Treaty", "Tribiwnlys Waitangi, Am y Cytundeb", "About the Treaty", "Waitangi Tribunal, Te Rōpū Whakamana i te Tiriti o Waitangi", "Tribiwnlys Waitangi, Te Rōpū Whakamana i te Tiriti o Waitangi",
         "The signing of 6 February 1840, and the two texts, Māori and English.", "Arwyddo 6 Chwefror 1840, a’r ddau destun, Māori a Saesneg.", _TRI),
    _src("sdi", "Southern Discoveries, Milford Sound", "Southern Discoveries, Milford Sound", "Piopiotahi: The history of Milford Sound", "Southern Discoveries", "Southern Discoveries",
         "Piopiotahi, the greenstone, John Grono in 1823 and John Lort Stokes in 1851.", "Piopiotahi, y garreg werdd, John Grono yn 1823 a John Lort Stokes yn 1851.", _SDI),
    _src("mil", "Milford Sound, history", "Milford Sound, hanes", "Milford Sound history", "milford-sound.co.nz", "milford-sound.co.nz",
         "The Māori paths to the fiord, Grono, and the Cleddau valley.", "Llwybrau’r Māori i’r ffiord, Grono, a dyffryn Cleddau.", _MIL),
    _src("sta", "Stats NZ, 2023 Census", "Stats NZ, Cyfrifiad 2023", "Welsh ethnic group, place and ethnic group summaries", "Stats NZ Tatauranga Aotearoa", "Stats NZ Tatauranga Aotearoa",
         "The number who gave Welsh as an ethnic group in 2013, 2018 and 2023, where they live and where they were born.", "Y nifer a roddodd Welsh yn grŵp ethnig yn 2013, 2018 a 2023, ble maent yn byw a ble y’u ganed.", _STA),
    _src("rnz", "RNZ, 5 July 2018", "RNZ, 5 Gorffennaf 2018", "The history of the Welsh in New Zealand", "RNZ, Afternoons, programme page", "RNZ, Afternoons, tudalen y rhaglen",
         "Canterbury and Auckland, and the national cymanfa ganu every two years.", "Canterbury ac Auckland, a’r gymanfa ganu genedlaethol bob dwy flynedd.", _RNZ),
    _src("sco", "Scoop, October 2016", "Scoop, Hydref 2016", "Welsh born Mari Morgan to conduct Cymanfa Ganu in NZ", "Welsh Society of Wellington, on Scoop", "Cymdeithas Gymraeg Wellington, ar Scoop",
         "The cymanfa ganu at Wellington Cathedral.", "Y gymanfa ganu yng Nghadeirlan Wellington.", _SCO),
    _src("lla", "Nation.Cymru, 19 July 2025", "Nation.Cymru, 19 Gorffennaf 2025", "Conductor reflects on New Zealand Youth Choir’s triumphant visit to Wales", "Nation.Cymru", "Nation.Cymru",
         "The New Zealand Youth Choir, Choir of the World at Llangollen in 2025.", "Côr Ieuenctid Seland Newydd, Côr y Byd yn Llangollen yn 2025.", _LLA),
    _src("hak", "Nation.Cymru, 30 May 2017", "Nation.Cymru, 30 Mai 2017", "Māori activists stun Eisteddfod onlookers", "Nation.Cymru", "Nation.Cymru",
         "The haka at the Urdd Eisteddfod in Bridgend, and Tīmoti Kāretu’s words.", "Yr haka yn Eisteddfod yr Urdd ym Mhen-y-bont, a geiriau Tīmoti Kāretu.", _HAK),
    _src("urd", "New Zealand Herald, 14 December 2022", "New Zealand Herald, 14 Rhagfyr 2022", "Young Welsh language champions here to experience te ao Māori and rugby", "New Zealand Herald", "New Zealand Herald",
         "The Urdd in Auckland, and its Peace Message in te reo Māori.", "Yr Urdd yn Auckland, a’i Neges Heddwch yn te reo Māori.", _URD),
    _src("wai", "Nation.Cymru, 26 November 2024", "Nation.Cymru, 26 Tachwedd 2024", "Welsh speaking students bond on trip exploring Māori culture", "Nation.Cymru", "Nation.Cymru",
         "Ten Cardiff students at the University of Waikato.", "Deg o fyfyrwyr Caerdydd ym Mhrifysgol Waikato.", _WAI),
])

TITLE = "The Cymry in New Zealand: Gold, Chapels and Milford Sound"
TITLE_CY = "Y Cymry yn Seland Newydd: Aur, Capeli a Milford Sound"

P_EN = _own([
    "There is a graveyard at St Bathans, in the dry hill country of Otago, where one of the stones is cut in Cymraeg. It says that the man under it died ‘mewn tangnefydd’, in peace. It says too that he was a native of Caernarfonshire.[[nat]]",
    "His name was Owen Owens. At twelve years old he was at work in the slate quarries of Llanberis. He went to Australia, and then for gold to New Zealand, and he lived out his long life in a little iron house in a village that was called, because of him and his neighbours, Welshman’s Gully.[[hnz]]",
    "Few of the Cymry went so far. Those who did left Welsh names on the map, a chapel in a tent, two great colleges, and a habit of singing hymns together that has not died out yet.",
    "|| Welsh name on the map | Milford Haven, now Milford Sound / Piopiotahi",
    "|| Best known Welsh village | Cambrians in Otago, first called Welshman’s Gully",
    "|| Settled | 1863, by gold miners",
    "|| Welsh in the 2023 census | 5,724 people",
    "|| Waitangi Day | 6 February, for the treaty signed in 1840",
    "## A Verse for St David at Sea",
    "New Zealand has an older name, Aotearoa, and an older people. The Māori were there for centuries before any ship from Europe. In the far south-west of the South Island there is a fiord with walls of rock that go straight down into the water, and Māori knew it as Piopiotahi, after a bird, the piopio. They crossed the mountains to it on foot, to fish and to gather pounamu, the precious green stone.[[sdi,mil]]",
    "Captain Cook sailed by the mouth of it twice and never saw that it was there.[[sdi,mil]] One of the men who came to New Zealand with him on his last voyage was a clergyman’s son from Nantglyn in Denbighshire. David Samwell was a surgeon’s mate on the Resolution. He was a poet too, in Cymraeg and in English, and he read Horace on the voyage. On St David’s Day 1777, somewhere on the ocean between New Zealand and Tahiti, he wrote penillion, verses in the old Welsh style.[[sam]]",
    "## Milford Haven at the End of the World",
    "After Cook came the sealers. One of them was John Grono, a Pembrokeshire man. In 1823 he passed the mouth of that same fiord, and he gave it a name from home. He called it Milford Haven.[[sdi,mil]]",
    "!! nz-milford",
    "In 1851 a naval ship, HMS Acheron, dropped anchor inside. Her captain was John Lort Stokes, who was a Welshman as well. He changed the name to Milford Sound. Strictly it is a fiord and not a sound, but the name stuck.[[sdi]] The road that brings the visitors down to it today comes by way of the Cleddau valley, and Cleddau is the name of the river that runs down through Haverfordwest to Milford Haven.[[mil]]",
    "-> town-milford-haven.html | Milford Haven, the Pembrokeshire town that gave its name",
    "It is one of the famous sights of the world. The Māori name has come back to stand beside the Welsh one, and the two are written together: Milford Sound / Piopiotahi. The bird itself is gone. The South Island piopio is extinct.[[sdi]]",
    "## The Sixth of February",
    "On 6 February 1840 a treaty was signed at Waitangi in the Bay of Islands. Captain William Hobson signed for the British Crown. Between forty-three and forty-six Māori rangatira, or chiefs, signed on that first day, and by the end of the year more than five hundred had put their names or their marks to it. Thirteen of them were women.[[tri]]",
    "There were two texts, and they did not say the same thing. In the English one Māori gave up sovereignty. The Māori one, te Tiriti o Waitangi, speaks of kawanatanga, which is governing, and it promises that the tribes will keep their full authority over their lands and their treasures. Almost everybody who signed put a hand to the Māori text.[[tri]]",
    "It has been argued over ever since. Since 1975 there has been a Waitangi Tribunal to look into Māori claims, and to weigh what the two texts mean where they differ.[[tri]] The day of the signing is kept every year as Waitangi Day. The Cymry who came for gold twenty years later came into a country where that promise had already been made.",
    "## Gold",
    "In 1861 gold was found at Gabriel’s Gully in Otago, and men came over from the diggings in Australia as fast as ships could bring them. Some were Cymry. The historian Terry Hearn calls the Welsh Britain’s ‘stay-at-homes’, for not many of them came to New Zealand. The gold brought some. On the west coast of the South Island nearly four in every hundred of the miners were from Wales.[[hnz]]",
    "Owen Owens was one of the first. He was born in Caernarfonshire in 1830. He had worked in the Llanberis quarries, married Ann Jones of Bangor, and sailed with her to Melbourne. When the news came he left her there and crossed to Otago with the rest, and she followed him.[[hnz]]",
    "!! nz-dinorwig",
    "Thomas Hughes was a farmer’s son from Carmarthenshire who had worked in an ironworks. He went to Victoria in 1860 and on to Otago in 1861.[[hug]] John Morgan was a collier, born at Garn Fach near Nantyglo.[[nat]] So a quarryman, an ironworker and a collier found themselves in the same high valley, under the Dunstan Range. Between them they knew most of what Wales could teach about getting things out of the ground.",
    "-> town-llanberis.html | Llanberis, the slate and the lakes",
    "They were not the first people there. Māori had camps all over that country, where they hunted the moa and quarried stone for tools. Some Māori joined the gold rush too, though little is known of them.[[hnz]]",
    "## Welshman’s Gully",
    "The first party of prospectors went up at the end of 1861. A sheep farmer refused them food, because he did not want diggers on his run, and they went three days with nothing to eat. They found the gold, and they found coal close by. By August 1862 they had built themselves ‘a comfortable mud hut’.[[hnz]]",
    "The Cymry settled there in 1863, Morgans and Owens and Williamses, and the place was called after them.[[hnz,odt]] They drove tunnels into the hill. Then they brought down water and washed the hill away.",
    "A newspaper man who went up in 1866 reported ‘a very prosperous community’. They had come on a splendid seam of coal, he said, so that the poorest man in the place could pass his evening ‘before a comfortable blazing fire’. Another wrote that the miners were nearly all Welshmen, ‘of a quiet turn of mind, hard working and sober’.[[hnz]]",
    "Owen Owens held regular services in Cymraeg. The chapel was a big tent of calico. In the 1870s they built one of wood.[[nat]] A school opened in 1873, and the money from the St David’s Day picnic helped to pay for it.[[hnz]]",
    "St David’s Day was the great day. There were sports, and a picnic. Four miles down the road the people of St Bathans, who were Irish and Catholic, did the same for St Patrick. The two villages were rivals, and fond of one another.[[hnz,nat]]",
    "There was a public house, of course, and it was called the Welsh Harp. It burned down in 1875 and was built again, and by 1904 it had sixteen rooms for guests.[[hnz]]",
    "## What to Call It",
    "When a post office came in 1875 there was trouble about the name. There was another Welshman’s Gully, near Switzers, and the letters would go astray. So it became Cambrian, or Cambrians, from Cambria, the Latin for Wales. One paper thought it ‘euphonious’. Another was cross. Cambrians, it said, was neither an adjective nor a noun, and one might as well call the town of Oamaru ‘Oamaruanians’.[[hnz]]",
    "Cambrians it stayed. The same names go on through the years: Morgan, Williams, Davies, Owens, Hughes.[[hnz]]",
    "Thomas Hughes and the Morgans did well. In 1874 they brought water to a claim near by and struck it rich. The men who had found the spot and sold it went to law to get a share, and fought so long that a neighbour said it put him in mind of the battle of Vinegar Hill in Ireland. It has been Vinegar Hill ever since. By 1899 it had given up more than £20,000 in gold.[[hug]]",
    "There was even a paper for them. William Meirion Evans had been a quarryman at Ffestiniog, and he had dug for gold at Bendigo. In October 1874 he brought out a new monthly in Cymraeg, in Australia. It was called Yr Ymwelydd, the visitor, and under the name it said that it was for the service of the Cymry in Victoria and New Zealand. It lasted for two years.[[wme]]",
    "## The Ghosts Are Welsh",
    "Gold does not last. The Welsh Harp shut in 1918 and was sold off in lots, down to the skylights and the sausage machine. The school closed in 1954, and was carted away to Becks to be a Sunday school. When the old hall was sold, a reporter called the place one of Central Otago’s ghost towns, ‘but its ghosts are Welsh’, and they sang.[[hnz]]",
    "It did not quite die. People from Dunedin took the mud-brick cottages for the summer.[[hnz,odt]] In 2006 a village trust bought the school, brought it home, and put it back where it had stood. It is open to anyone, and the story of the families is kept in it.[[hnz]] The old houses are on the national list of historic places now, and a cairn tells the traveller that this was once Welshman’s Gully.[[hnz,odt]]",
    "## A Man from Aberystwyth",
    "John Henry Howell was born near Bristol, where his father, a native of Narberth, was a minister. Howell went to Aberystwyth in 1889 with a scholarship of £30, and it was not enough to live on. Principal Thomas Charles Edwards offered to lend him the rest. By taking private pupils he found that he did not have to borrow, but he never forgot the offer.[[how]]",
    "-> place-aberystwyth-university.html | Aberystwyth, the college by the sea",
    "His health was poor, and in 1901 he went out to teach science in Auckland. In Christchurch he took a set of night classes and made them, by 1907, into the first of New Zealand’s higher technical schools. He began with fifty-six students. By 1919 there were over six hundred full-time and thirteen hundred part-time. He cared a good deal about schooling for girls, and Sir Ernest Shackleton gave him half the takings of a lecture to help with it.[[how]]",
    "He was a Quaker, and would have nothing to do with the war of 1914. There were people in Christchurch who wanted him out for that. Wellington asked him to come and build another college there, and he did.[[how]]",
    "He died in 1944. He left a third of what remained of his money to Aberystwyth, in memory of the principal who had once offered him a loan.[[how]]",
    "Another Aberystwyth man, William Davies, went out in 1929 to work on grasses at Palmerston North, and the grasses that New Zealand chose to grow were based on what he found.[[cite:uni-frm-dwb-wdavies]]",
    "## Singing, and the Other Thing",
    "The Welsh of the nineteenth century settled most of all in Canterbury, and those of the twentieth in Auckland. Every two years they come together from all over the country for a national cymanfa ganu, where everybody in the building is in the choir.[[rnz]] In 2016 it was in Wellington Cathedral, with Mari Morgan, who was born near Llanelli, as the guest conductor.[[sco]]",
    "It goes the other way as well. In July 2025 the New Zealand Youth Choir came to the International Eisteddfod at Llangollen. They meet only three times a year, and they did not expect much. They went home as Choir of the World.[[lla]]",
    "-> event-the-llangollen-international-eisteddfod.html | The International Eisteddfod at Llangollen",
    "Then there is rugby. Wales beat the first All Blacks by one try on 16 December 1905, and when the haka was done the Welsh answered it with Hen Wlad Fy Nhadau.[[cite:g22-bbc-teddytry,g22-wru-tarw]]",
    "!! nz-programme",
    "-> event-wales-beat-the-all-blacks.html | The day Wales beat the All Blacks, 1905",
    "Carwyn James of Cefneithin took the Lions there in 1971 and brought them home winners, the only Lions who have won a Test series in New Zealand.[[cite:sp-cj-lions,sp-cj-dwb]] And in November 2026, after seventy-three years, Wales beat them once more in Cardiff.[[cite:nz26-sky,nz26-flo]]",
    "The two countries have even fought over a hill. In 2019 Ffordd Pen Llech in Harlech was measured and named the steepest street in the world, and Dunedin lost the title to it. Dunedin had it back in a few months, when the rules were changed.[[cite:g72-bbc-penllech,g72-guardian-penllech]]",
    "## Two Languages",
    "The best of the friendship now is over something that Owen Owens would have understood. Both peoples have a language that was nearly lost, and both have set about getting it back.",
    "In May 2017 forty Māori came to the Urdd Eisteddfod at Bridgend. They were from a school for the finest speakers of te reo Māori, and they had made a haka for the visit. ‘Welsh language campaigners have long been in the vanguard of the movement of which we are a part,’ said Tīmoti Kāretu, who had brought them. They had come, he said, to watch and to take ideas home.[[hak]]",
    "In 2022 the Urdd’s girls went to play rugby in Auckland. On Maungawhau they talked with the people of Ngāti Whātua Ōrākei, and learned from them what the land means to Māori. That year, for the first time in its hundred years, the Urdd’s Message of Peace and Goodwill went out in te reo Māori.[[urd]]",
    "And in 2024 ten students from Cardiff University crossed the world to the University of Waikato. They were asked to speak at the Kīngitanga Day about how Cymraeg is being brought back. The exchange went both ways. In July 2025 Māori students from Waikato came to Cardiff for a two-week course called Cymraeg: Living in our Language.[[wai]]",
    "In the 2023 census, 5,724 people in New Zealand identified with the Welsh ethnic group. In 2013 it had been 3,708. About two in three of them were born in Britain or Ireland, and nearly one in three in New Zealand.[[sta]]",
    "The Welsh Harp is a ruin of mud brick now. The harbour of rock in the south-west still has its Pembrokeshire name, and its Māori name beside it. Up at St Bathans, on a still day in summer, you can hear nothing much but the birds. The pines stand at the foot of the slope, and the old quarryman’s stone says in Cymraeg that he died in peace.[[hnz,nat]]",
])

P_CY = _own([
    "Mae mynwent yn St Bathans, yng ngwlad sych bryniau Otago, lle y torrwyd un o’r cerrig yn Gymraeg. Dywed fod y gŵr sydd dani wedi marw ‘mewn tangnefydd’. Dywed hefyd mai brodor o Sir Gaernarfon ydoedd.[[nat]]",
    "Owen Owens oedd ei enw. Yn ddeuddeg oed roedd yn gweithio yn chwareli llechi Llanberis. Aeth i Awstralia, ac yna i Seland Newydd i chwilio am aur, a bu fyw ei oes hir mewn tŷ bach haearn mewn pentref a alwyd, o’i achos ef a’i gymdogion, yn Welshman’s Gully, sef ceunant y Cymro.[[hnz]]",
    "Ychydig o’r Cymry a aeth mor bell. Gadawodd y rhai a aeth enwau o Gymru ar y map, capel mewn pabell, dau goleg mawr, ac arfer o gydganu emynau sydd heb ddarfod eto.",
    "|| Enw o Gymru ar y map | Milford Haven, Milford Sound / Piopiotahi heddiw",
    "|| Y pentref Cymreig enwocaf | Cambrians yn Otago, Welshman’s Gully gynt",
    "|| Ymsefydlu | 1863, gan gloddwyr aur",
    "|| Y Cymry yng nghyfrifiad 2023 | 5,724 o bobl",
    "|| Diwrnod Waitangi | 6 Chwefror, er cof am gytundeb 1840",
    "## Pennill Gŵyl Ddewi ar y Môr",
    "Mae gan Seland Newydd enw hŷn, Aotearoa, a phobl hŷn. Bu’r Māori yno am ganrifoedd cyn i’r un llong ddod o Ewrop. Ym mhen de-orllewinol Ynys y De mae ffiord a’i muriau o graig yn mynd ar eu pen i’r dŵr, a Piopiotahi oedd hi i’r Māori, ar ôl aderyn, y piopio. Croesent y mynyddoedd iddi ar droed, i bysgota ac i gasglu pounamu, y garreg werdd werthfawr.[[sdi,mil]]",
    "Hwyliodd Capten Cook heibio i’w cheg ddwywaith heb weld ei bod yno.[[sdi,mil]] Un o’r dynion a ddaeth i Seland Newydd gydag ef ar ei fordaith olaf oedd mab i glerigwr o Nantglyn yn Sir Ddinbych. Cynorthwyydd i’r llawfeddyg ar y Resolution oedd David Samwell. Roedd yn fardd hefyd, yn Gymraeg ac yn Saesneg, a darllenai Horas ar y fordaith. Ddydd Gŵyl Dewi 1777, rywle ar y cefnfor rhwng Seland Newydd a Tahiti, lluniodd benillion.[[sam]]",
    "## Milford Haven ym Mhen Draw’r Byd",
    "Ar ôl Cook daeth yr helwyr morloi. Un ohonynt oedd John Grono, gŵr o Sir Benfro. Yn 1823 aeth heibio i geg yr un ffiord, a rhoes iddi enw o’i hen gartref. Milford Haven a’i galwodd, sef enw Saesneg Aberdaugleddau.[[sdi,mil]]",
    "!! nz-milford",
    "Yn 1851 bwriodd un o longau’r llynges, HMS Acheron, ei hangor y tu mewn. Ei chapten oedd John Lort Stokes, Cymro yntau. Newidiodd ef yr enw yn Milford Sound. A bod yn fanwl, ffiord ydyw ac nid swnt, ond glynodd yr enw.[[sdi]] Drwy ddyffryn Cleddau y daw’r ffordd â’r ymwelwyr i lawr ati heddiw, a Chleddau yw enw’r afon sy’n rhedeg drwy Hwlffordd i lawr at Aberdaugleddau.[[mil]]",
    "-> town-milford-haven.html | Aberdaugleddau, y dref yn Sir Benfro a roddodd ei henw",
    "Mae’n un o olygfeydd enwog y byd. Daeth yr enw Māori yn ei ôl i sefyll wrth ochr yr un o Gymru, ac ysgrifennir y ddau gyda’i gilydd: Milford Sound / Piopiotahi. Mae’r aderyn ei hun wedi mynd. Darfu am biopio Ynys y De.[[sdi]]",
    "## Y Chweched o Chwefror",
    "Ar 6 Chwefror 1840 arwyddwyd cytundeb yn Waitangi ym Mae’r Ynysoedd. Capten William Hobson a arwyddodd dros Goron Prydain. Arwyddodd rhwng tri a deugain a chwech a deugain o rangatira’r Māori, sef eu harweinwyr, ar y diwrnod cyntaf hwnnw, ac erbyn diwedd y flwyddyn roedd mwy na phum cant wedi rhoi eu henwau neu eu marciau wrtho. Menywod oedd tair ar ddeg ohonynt.[[tri]]",
    "Roedd dau destun, ac nid yr un peth a ddywedent. Yn yr un Saesneg ildiai’r Māori eu sofraniaeth. Sôn am kawanatanga, sef llywodraethu, y mae’r un Māori, te Tiriti o Waitangi, ac mae’n addo y ceidw’r llwythau eu hawdurdod llawn dros eu tiroedd a’u trysorau. Wrth y testun Māori y rhoes bron pawb a arwyddodd ei law.[[tri]]",
    "Bu dadlau amdano byth ers hynny. Er 1975 mae Tribiwnlys Waitangi yn edrych i mewn i hawliadau’r Māori, ac yn pwyso beth yw ystyr y ddau destun lle maent yn gwahaniaethu.[[tri]] Cedwir dydd yr arwyddo bob blwyddyn yn Ddiwrnod Waitangi. I wlad lle’r oedd yr addewid hwnnw eisoes wedi’i wneud y daeth y Cymry a geisiai aur ugain mlynedd yn ddiweddarach.",
    "## Aur",
    "Yn 1861 cafwyd hyd i aur yn Gabriel’s Gully yn Otago, a daeth dynion drosodd o’r cloddfeydd yn Awstralia cyn gynted ag y gallai llongau eu cludo. Roedd rhai ohonynt yn Gymry. ‘Stay-at-homes’ Prydain, y rhai a arhosai gartref, yw’r Cymry yng ngeiriau’r hanesydd Terry Hearn, gan mai ychydig ohonynt a ddaeth i Seland Newydd. Yr aur a ddaeth â rhai. Ar arfordir gorllewinol Ynys y De roedd bron pedwar o bob cant o’r cloddwyr yn dod o Gymru.[[hnz]]",
    "Owen Owens oedd un o’r rhai cyntaf. Ganed ef yn Sir Gaernarfon yn 1830. Roedd wedi gweithio yn chwareli Llanberis, wedi priodi Ann Jones o Fangor, ac wedi hwylio gyda hi i Melbourne. Pan ddaeth y newydd gadawodd hi yno a chroesi i Otago gyda’r lleill, a daeth hithau ar ei ôl.[[hnz]]",
    "!! nz-dinorwig",
    "Mab fferm o Sir Gaerfyrddin a fu’n gweithio mewn gwaith haearn oedd Thomas Hughes. Aeth i Victoria yn 1860 ac ymlaen i Otago yn 1861.[[hug]] Glöwr oedd John Morgan, a aned yn y Garn Fach ger Nant-y-glo.[[nat]] Felly cafodd chwarelwr, gweithiwr haearn a glöwr eu hunain yn yr un dyffryn uchel, wrth droed mynyddoedd Dunstan. Rhyngddynt gwyddent y rhan fwyaf o’r hyn y gallai Cymru ei ddysgu am godi pethau o’r ddaear.",
    "-> town-llanberis.html | Llanberis, y llechi a’r llynnoedd",
    "Nid hwy oedd y bobl gyntaf yno. Bu gan y Māori wersylloedd dros y wlad honno i gyd, lle yr helient y moa a chloddio carreg i wneud offer. Ymunodd rhai Māori â’r rhuthr am aur hefyd, er mai ychydig a wyddys amdanynt.[[hnz]]",
    "## Welshman’s Gully",
    "Aeth y fintai gyntaf o chwilwyr i fyny ddiwedd 1861. Gwrthododd ffermwr defaid fwyd iddynt, am nad oedd eisiau cloddwyr ar ei dir, a buont dridiau heb ddim i’w fwyta. Cawsant yr aur, a chawsant lo gerllaw. Erbyn Awst 1862 roeddent wedi codi ‘a comfortable mud hut’, caban pridd cysurus, iddynt eu hunain.[[hnz]]",
    "Yn 1863 yr ymsefydlodd y Cymry yno, yn Forganiaid ac Oweniaid a Williamsiaid, ac ar eu hôl hwy yr enwyd y lle.[[hnz,odt]] Gyrasant dwneli i’r bryn. Yna daethant â dŵr i lawr a golchi’r bryn i ffwrdd.",
    "Cymuned lewyrchus iawn a welodd gŵr papur newydd a aeth i fyny yn 1866. Roeddent wedi taro ar wythïen ardderchog o lo, meddai, fel y gallai’r tlotaf yn y lle dreulio’i noson o flaen tanllwyth cysurus. Cymry oedd y cloddwyr bron i gyd, ysgrifennodd un arall, a’r rheini’n dawel eu natur, yn weithgar ac yn sobr.[[hnz]]",
    "Cynhaliai Owen Owens wasanaethau cyson yn Gymraeg. Pabell fawr o galico oedd y capel. Yn y 1870au codasant un o bren.[[nat]] Agorodd ysgol yn 1873, a bu arian picnic Gŵyl Ddewi yn help i dalu amdani.[[hnz]]",
    "Dydd Gŵyl Dewi oedd y diwrnod mawr. Roedd mabolgampau, a phicnic. Bedair milltir i lawr y ffordd gwnâi pobl St Bathans, a oedd yn Wyddelod ac yn Gatholigion, yr un peth i Sant Padrig. Cystadlai’r ddau bentref â’i gilydd, ac roeddent yn hoff o’i gilydd.[[hnz,nat]]",
    "Roedd yno dafarn, wrth gwrs, a’r Welsh Harp, y delyn Gymreig, oedd ei henw. Llosgodd yn 1875 a chodwyd hi eto, ac erbyn 1904 roedd ganddi un ystafell ar bymtheg i westeion.[[hnz]]",
    "## Beth i’w Alw",
    "Pan ddaeth swyddfa bost yn 1875 bu helynt ynghylch yr enw. Roedd Welshman’s Gully arall, ger Switzers, a byddai’r llythyrau’n mynd ar goll. Felly aeth yn Cambrian, neu Cambrians, o Cambria, enw’r Lladin ar Gymru. Barnai un papur ei fod yn enw persain. Roedd un arall yn flin. Nid oedd Cambrians yn ansoddair nac yn enw, meddai, ac ni fyddai waeth galw tref Oamaru yn ‘Oamaruanians’.[[hnz]]",
    "Cambrians y bu. Â’r un enwau ymlaen drwy’r blynyddoedd: Morgan, Williams, Davies, Owens, Hughes.[[hnz]]",
    "Gwnaeth Thomas Hughes a’r Morganiaid yn dda. Yn 1874 daethant â dŵr i ddarn o dir gerllaw a tharo ar gyfoeth. Aeth y dynion a gafodd hyd i’r fan, ac a’i gwerthodd, i gyfraith i gael cyfran, ac ymladd mor hir nes i gymydog ddweud ei fod yn ei atgoffa o frwydr Vinegar Hill yn Iwerddon. Vinegar Hill fu’r lle byth wedyn. Erbyn 1899 roedd wedi rhoi gwerth mwy na £20,000 o aur.[[hug]]",
    "Roedd hyd yn oed bapur ar eu cyfer. Bu William Meirion Evans yn chwarelwr yn Ffestiniog, a bu’n cloddio am aur yn Bendigo. Ym mis Hydref 1874 cyhoeddodd fisolyn Cymraeg newydd yn Awstralia. Yr Ymwelydd oedd ei enw, a dywedid dan yr enw ei fod at wasanaeth y Cymry yn Victoria a Seland Newydd. Parhaodd am ddwy flynedd.[[wme]]",
    "## Cymry yw’r Ysbrydion",
    "Nid yw aur yn para. Caeodd y Welsh Harp yn 1918 a gwerthwyd hi’n ddarnau, hyd at y ffenestri to a’r peiriant selsig. Caeodd yr ysgol yn 1954, a’i chludwyd i Becks i fod yn ysgol Sul. Pan werthwyd yr hen neuadd galwodd gohebydd y lle’n un o drefi ysbrydion Canol Otago, ond Cymry oedd ei ysbrydion, meddai, ac roeddent yn canu.[[hnz]]",
    "Ni bu farw’n llwyr. Cymerodd pobl o Dunedin y bythynnod bric mwd dros yr haf.[[hnz,odt]] Yn 2006 prynodd ymddiriedolaeth y pentref yr ysgol, dod â hi adref, a’i gosod yn ôl lle y safai gynt. Mae ar agor i bawb, a chedwir hanes y teuluoedd ynddi.[[hnz]] Mae’r hen dai ar y rhestr genedlaethol o leoedd hanesyddol bellach, a charnedd yn dweud wrth y teithiwr mai Welshman’s Gully fu’r lle gynt.[[hnz,odt]]",
    "## Gŵr o Aberystwyth",
    "Ganed John Henry Howell ger Bryste, lle’r oedd ei dad, brodor o Arberth, yn weinidog. Aeth Howell i Aberystwyth yn 1889 ag ysgoloriaeth o £30, ac nid oedd yn ddigon i fyw arni. Cynigiodd y Prifathro Thomas Charles Edwards fenthyg y gweddill iddo. Drwy gymryd disgyblion preifat ni bu raid iddo fenthyca, ond nid anghofiodd y cynnig byth.[[how]]",
    "-> place-aberystwyth-university.html | Aberystwyth, y coleg ger y lli",
    "Gwael oedd ei iechyd, ac yn 1901 aeth allan i ddysgu gwyddoniaeth yn Auckland. Yn Christchurch cymerodd ddosbarthiadau nos a’u gwneud, erbyn 1907, yn ysgol dechnegol uwch gyntaf Seland Newydd. Dechreuodd gyda chwech a hanner cant o fyfyrwyr. Erbyn 1919 roedd dros chwe chant yno’n llawn amser a thri chant ar ddeg yn rhan-amser. Roedd addysg merched yn bwysig iawn iddo, a rhoddodd Syr Ernest Shackleton hanner arian darlith iddo i’w helpu gyda hynny.[[how]]",
    "Crynwr oedd ef, ac ni fynnai ddim i’w wneud â rhyfel 1914. Roedd pobl yn Christchurch a fynnai gael gwared arno am hynny. Gofynnodd Wellington iddo ddod i godi coleg arall yno, ac fe wnaeth.[[how]]",
    "Bu farw yn 1944. Gadawodd draean o weddill ei arian i Aberystwyth, er cof am y prifathro a gynigiodd fenthyciad iddo gynt.[[how]]",
    "Aeth gŵr arall o Aberystwyth, William Davies, allan yn 1929 i weithio ar weiriau yn Palmerston North, a’r hyn a ganfu ef oedd sail y gweiriau y dewisodd Seland Newydd eu tyfu.[[cite:uni-frm-dwb-wdavies]]",
    "## Canu, a’r Peth Arall",
    "Yn Canterbury yn bennaf yr ymsefydlodd Cymry’r bedwaredd ganrif ar bymtheg, ac yn Auckland rai’r ugeinfed. Bob dwy flynedd dônt ynghyd o bob cwr o’r wlad i gymanfa ganu genedlaethol, lle mae pawb yn yr adeilad yn y côr.[[rnz]] Yn 2016 yng Nghadeirlan Wellington yr oedd hi, a Mari Morgan, a aned ger Llanelli, yn arweinydd gwadd.[[sco]]",
    "Mae’n gweithio’r ffordd arall hefyd. Ym mis Gorffennaf 2025 daeth Côr Ieuenctid Seland Newydd i’r Eisteddfod Gydwladol yn Llangollen. Dim ond tair gwaith y flwyddyn y maent yn cwrdd, ac nid oeddent yn disgwyl llawer. Aethant adref yn Gôr y Byd.[[lla]]",
    "-> event-the-llangollen-international-eisteddfod.html | Yr Eisteddfod Gydwladol yn Llangollen",
    "Yna mae rygbi. Curodd Cymru’r Crysau Duon cyntaf o un cais ar 16 Rhagfyr 1905, ac wedi i’r haka orffen atebodd y Cymry hi â Hen Wlad Fy Nhadau.[[cite:g22-bbc-teddytry,g22-wru-tarw]]",
    "!! nz-programme",
    "-> event-wales-beat-the-all-blacks.html | Y diwrnod y curodd Cymru’r Crysau Duon, 1905",
    "Aeth Carwyn James o Gefneithin â’r Llewod yno yn 1971 a dod â nhw adref yn fuddugol, yr unig Lewod i ennill cyfres brawf yn Seland Newydd.[[cite:sp-cj-lions,sp-cj-dwb]] Ac ym mis Tachwedd 2026, ar ôl tair blynedd ar ddeg a thrigain, curodd Cymru hwy unwaith eto yng Nghaerdydd.[[cite:nz26-sky,nz26-flo]]",
    "Bu’r ddwy wlad yn ymryson dros riw hyd yn oed. Yn 2019 mesurwyd Ffordd Pen Llech yn Harlech a’i henwi’n stryd serthaf y byd, a Dunedin a gollodd y teitl iddi. Cafodd Dunedin ef yn ôl ymhen ychydig fisoedd, pan newidiwyd y rheolau.[[cite:g72-bbc-penllech,g72-guardian-penllech]]",
    "## Dwy Iaith",
    "Dros rywbeth y buasai Owen Owens yn ei ddeall y mae’r cyfeillgarwch ar ei orau bellach. Mae gan y ddwy genedl iaith a fu bron â mynd ar goll, ac mae’r ddwy wedi mynd ati i’w chael yn ôl.",
    "Ym mis Mai 2017 daeth deugain o Māori i Eisteddfod yr Urdd ym Mhen-y-bont ar Ogwr. O ysgol i siaradwyr gorau te reo Māori y daethant, ac roeddent wedi llunio haka at yr ymweliad. Bu ymgyrchwyr y Gymraeg ers amser maith ar flaen y gad yn y mudiad y maent hwythau’n rhan ohono, meddai Tīmoti Kāretu, a ddaeth â nhw. Dod i wylio a wnaethant, meddai, a mynd â syniadau adref.[[hak]]",
    "Yn 2022 aeth merched yr Urdd i chwarae rygbi yn Auckland. Ar Maungawhau buont yn sgwrsio â phobl Ngāti Whātua Ōrākei, a dysgu ganddynt beth yw ystyr y tir i’r Māori. Y flwyddyn honno, am y tro cyntaf yn ei chan mlynedd, aeth Neges Heddwch ac Ewyllys Da yr Urdd allan yn te reo Māori.[[urd]]",
    "Ac yn 2024 croesodd deg o fyfyrwyr Prifysgol Caerdydd y byd i Brifysgol Waikato. Gofynnwyd iddynt siarad ar Ddiwrnod y Kīngitanga am y modd yr adferir y Gymraeg. Aeth y cyfnewid y ddwy ffordd. Ym mis Gorffennaf 2025 daeth myfyrwyr Māori o Waikato i Gaerdydd ar gyfer cwrs pythefnos o’r enw Cymraeg: Living in our Language.[[wai]]",
    "Yng Nghyfrifiad 2023, nododd 5,724 o bobl yn Seland Newydd eu bod yn perthyn i’r grŵp ethnig Cymreig. 3,708 oedd y nifer yn 2013. Ganed tua dau o bob tri ohonynt ym Mhrydain neu Iwerddon, a bron un o bob tri yn Seland Newydd.[[sta]]",
    "Adfail o frics mwd yw’r Welsh Harp bellach. Mae’r harbwr craig yn y de-orllewin yn dal i arddel ei enw o Sir Benfro, a’i enw Māori wrth ei ochr. I fyny yn St Bathans, ar ddiwrnod llonydd o haf, ni chlywch fawr ddim ond yr adar. Saif y pinwydd wrth droed y llethr, a dywed carreg yr hen chwarelwr yn Gymraeg iddo farw mewn tangnefedd.[[hnz,nat]]",
])

STORY = dict(id="wales-new-zealand", era="industrial", art="ship", mins=11, figs=FIGS, people=[], places=[],
  links=[("event-wales-beat-the-all-blacks.html", "Wales beat the All Blacks, 1905", "Cymru’n curo’r Crysau Duon, 1905"), ("town-milford-haven.html", "Milford Haven", "Aberdaugleddau")],
  en=TITLE, cy=TITLE_CY,
  sumEn="A quarryman from Llanberis who held chapel in a tent on the goldfields of Otago, a Pembrokeshire sealer who named Milford Sound, and two peoples bringing back their languages: the story of the Cymry in New Zealand.",
  sumCy="Chwarelwr o Lanberis a gynhaliai gapel mewn pabell ar feysydd aur Otago, heliwr morloi o Sir Benfro a enwodd Milford Sound, a dwy genedl yn adfer eu hieithoedd: hanes y Cymry yn Seland Newydd.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"wales-new-zealand": dict(cy_slug="cymru-seland-newydd", picture="c:The official programme. New Zealand v Wales. Cardiff Arms Park, December 16th, 1905. Printed and published by Rees' Electric Press, Plymouth Street, Cardiff, in conjunction with the Welsh Football (21311280700).jpg",
    related=[], subjects=["industry", "modern"], dwb=[],
    refs=[
      (_O, "Heather Bauchop", "Cambrians Historic Area, List No. 3207", "Heritage New Zealand Pouhere Taonga",
       "Welshman’s Gully from 1861 to 2014.", "Welshman’s Gully o 1861 hyd 2014.", _HNZ),
      (_O, "Heritage New Zealand", "Hughes’ Cottage (Former), List No. 9259", "Heritage New Zealand Pouhere Taonga",
       "Thomas Hughes and Vinegar Hill.", "Thomas Hughes a Vinegar Hill.", _HUG),
      (_O, "Nation.Cymru", "Letter from Cambrians (Otago, New Zealand)", "23 April 2023",
       "The chapel and the graves.", "Y capel a’r beddau.", _NAT),
      (_O, "Waitangi Tribunal", "About the Treaty", "Wellington",
       "The treaty of 1840 and its two texts.", "Cytundeb 1840 a’i ddau destun.", _TRI),
      (_O, "E. D. Jones", "Howell, John Henry (1869–1944)", "Dictionary of Welsh Biography",
       "The builder of two colleges.", "Adeiladydd dau goleg.", _HOW),
      (_O, "W. Ll. Davies", "Samwell, David (1751–1798)", "Dictionary of Welsh Biography",
       "The poet on Cook’s ship.", "Y bardd ar long Cook.", _SAM),
      (_O, "Stats NZ", "Welsh ethnic group", "2023 Census",
       "The Welsh of New Zealand in figures.", "Cymry Seland Newydd mewn ffigurau.", _STA),
    ])}
