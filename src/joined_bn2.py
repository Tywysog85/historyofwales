"""Thin sections joined, group n2 (31 Dec 2026): plans as in src/joined.py."""
JOIN = {}
MOVE = {}
FIX = {}

JOIN["event:Radio Cymru"] = (21, [(None, [0]), (1, [1, 3, 4]), (13, [13, 14]), (15, [15, 16]), (19, [8, 19, 11]), (12, [12, 17]),
                                  (5, [5, 9, 10, 18]), (2, [2, 7, 6]), (20, [20])])
MOVE["event:Radio Cymru"] = [
    ("Gwyn Llewelyn read the news in those first hours", "after", "The station opened on VHF"),
    ("Dei Tomos came back on its fortieth", "after", "Dei Tomos and Richard Rees"),
    ("For the birthday the station tried", "before", "After a trial with"),
    ("Poetry has its place too", "after", "Radio Cymru made room too"),
    ("The argument over who should decide", "before", "In December 2022"),
]
FIX["event:Radio Cymru"] = [
    ("Gwyn Llewelyn read the news in those first hours, between seven and nine, with a fifteen-minute", "Gwyn Llewelyn read the news all through those first hours, between seven and nine, with a fifteen-minute"),
    ("Gwyn Llewelyn a ddarllenai’r newyddion yn yr oriau cyntaf hynny", "Gwyn Llewelyn a ddarllenai’r newyddion drwy’r oriau cyntaf hynny"),
    ("Dei Tomos came back on its fortieth birthday to talk over", "Dei Tomos came back too on that fortieth birthday, to talk over"),
    ("Daeth Dei Tomos yn ôl ar ei phen-blwydd yn ddeugain i sôn", "Daeth Dei Tomos yntau yn ôl ar y pen-blwydd hwnnw i sôn"),
    ("Before Radio Cymru, ever since the 1930s, Welsh programmes had been broadcast on medium wave, side by side with programmes in English.[[cite:g16-bbc-rc30]]", ""),
    ("Cyn Radio Cymru, ers y 1930au, roedd rhaglenni Cymraeg wedi’u darlledu ar y donfedd ganol, ochr yn ochr â rhaglenni Saesneg.[[cite:g16-bbc-rc30]]", ""),
    ("From then on there was a Welsh service on the BBC, but it still shared its wavelength with programmes in English, as it would until 1977.", "From then on there was a Welsh service on the BBC, but its programmes went out on medium wave, side by side with programmes in English, as they would until 1977.[[cite:g16-bbc-rc30]]"),
    ("O hynny ymlaen roedd gwasanaeth Cymreig ar y BBC, ond rhannai ei donfedd o hyd â rhaglenni Saesneg, fel y gwnâi hyd 1977.", "O hynny ymlaen roedd gwasanaeth Cymreig ar y BBC, ond ar y donfedd ganol y darlledid ei raglenni, ochr yn ochr â rhaglenni Saesneg, fel y gwneid hyd 1977.[[cite:g16-bbc-rc30]]"),
    ("The second station grew from the first, and the first had been a long time coming.", "Radio Cymru had been a long time coming."),
    ("Tyfodd yr ail orsaf o’r gyntaf, a bu’r gyntaf yn hir yn dod.", "Bu Radio Cymru yn hir yn dod."),
    ("When the new station broke free of that world, Betsan Powys recalled on its fortieth birthday, not everyone", "When the new station broke free of that world, Betsan Powys recalled, not everyone"),
    ("o’r byd hwnnw, cofiai Betsan Powys ar ei phen-blwydd yn ddeugain, nid oedd", "o’r byd hwnnw, cofiai Betsan Powys, nid oedd"),
    ("from programmes still made every weekday in Cardiff, Bangor, Carmarthen and Aberystwyth so that the whole country is served.", "from programmes made so that the whole country is served."),
    ("o raglenni a wneir o hyd bob dydd o’r wythnos yng Nghaerdydd, Bangor, Caerfyrddin ac Aberystwyth fel bod y wlad gyfan yn cael ei gwasanaethu.", "o raglenni a wneir fel bod y wlad gyfan yn cael ei gwasanaethu."),
    ("Every weekday it broadcasts from", "Every weekday it still broadcasts from"),
    ("Bob dydd o’r wythnos mae’n darlledu o", "Bob dydd o’r wythnos mae’n dal i ddarlledu o"),
    ("## A home for Welsh music", "## Music, sport and the Talwrn"),
    ("## Cartref i gerddoriaeth Cymru", "## Cerddoriaeth, chwaraeon a’r Talwrn"),
    ("Sport was part of the station", "Sport too was part of the station"),
    ("Roedd chwaraeon yn rhan o’r orsaf", "Roedd chwaraeon hefyd yn rhan o’r orsaf"),
    (" The poet of the month who wrote a poem for the fortieth birthday stood in that same tradition.", ""),
    (" Safai bardd y mis a ysgrifennodd gerdd ar gyfer y pen-blwydd yn ddeugain yn yr un traddodiad.", ""),
    ("Poetry has its place too. For the fortieth birthday the poet of the month, Iestyn Tyne, wrote a poem in the station’s honour,", "In that same tradition the poet of the month, Iestyn Tyne, wrote a poem in the station’s honour for its fortieth birthday,"),
    ("Mae lle i farddoniaeth hefyd. Ar gyfer y pen-blwydd yn ddeugain ysgrifennodd bardd y mis, Iestyn Tyne, gerdd er anrhydedd i’r orsaf,", "Yn yr un traddodiad ysgrifennodd bardd y mis, Iestyn Tyne, gerdd er anrhydedd i’r orsaf ar ei phen-blwydd yn ddeugain,"),
    (" Since January 2018 Radio Cymru 2 has been on the air beside it.[[cite:g16-bbc-rc30,g16-bbc-rc2-2018]]", "[[cite:g16-bbc-rc30]]"),
    (" Ers Ionawr 2018 mae Radio Cymru 2 ar yr awyr wrth ei hochr.[[cite:g16-bbc-rc30,g16-bbc-rc2-2018]]", "[[cite:g16-bbc-rc30]]"),
    ("For the birthday the station tried something new, RC Mwy, a pop-up digital station, for the fortieth year of the station.", "For its fortieth year, in 2017, the station tried something new, Radio Cymru Mwy, or RC Mwy, a pop-up digital station."),
    ("Ar gyfer y pen-blwydd rhoddodd yr orsaf gynnig ar rywbeth newydd, RC Mwy, gorsaf ddigidol dros dro, ar gyfer deugeinfed flwyddyn yr orsaf.", "Ar gyfer ei deugeinfed flwyddyn, yn 2017, rhoddodd yr orsaf gynnig ar rywbeth newydd, Radio Cymru Mwy, neu RC Mwy, gorsaf ddigidol dros dro."),
    ("After a trial with a temporary station, Radio Cymru Mwy, Radio Cymru 2 began on Monday 29 January 2018 with", "After that trial a second station, Radio Cymru 2, came on the air beside the first on Monday 29 January 2018, with"),
    ("Ar ôl arbrawf gyda gorsaf dros dro, Radio Cymru Mwy, dechreuodd Radio Cymru 2 ddydd Llun 29 Ionawr 2018 gyda", "Ar ôl yr arbrawf hwnnw daeth ail orsaf, Radio Cymru 2, ar yr awyr wrth ochr y gyntaf ddydd Llun 29 Ionawr 2018, gyda"),
    ("Its editor in 2017, Betsan Powys, called the birthday an important milestone", "Betsan Powys called the fortieth birthday an important milestone"),
    ("Galwodd ei golygydd yn 2017, Betsan Powys, y pen-blwydd yn garreg", "Galwodd Betsan Powys y pen-blwydd yn ddeugain yn garreg"),
    ("In January 2005 the BBC’s new Radio Player brought", "It was in January 2005 that the BBC’s new Radio Player first brought"),
    ("Ym mis Ionawr 2005 daeth Chwaraewr Radio newydd y BBC â Radio Cymru", "Ym mis Ionawr 2005 y daeth Chwaraewr Radio newydd y BBC gyntaf â Radio Cymru"),
]

JOIN["person:taliesin"] = (7, [(None, [0]), (1, [1, 2]), (3, [3, 4]), (6, [5, 6])])
FIX["person:taliesin"] = [
    ("## The poet of Urien", "## The poet of Urien and his book"),
    ("## Bardd Urien", "## Bardd Urien a’i lyfr"),
    ("His poems were copied, together", "Taliesin’s poems were copied, together"),
    ("Copïwyd ei gerddi, ynghyd", "Copïwyd cerddi Taliesin, ynghyd"),
]

JOIN["person:thomas-pennant"] = (20, [(None, [0]), (1, [1, 2]), (15, [15]), (3, [3, 13, 4, 16]), (17, [5, 17]), (18, [18]),
                                      (6, [6, 7, 9, 10]), (11, [11, 12]), (14, [14, 8]), (19, [19])])
MOVE["person:thomas-pennant"] = [
    ("Pennant’s last great book, The History", "after", "Thomas was born in Flintshire"),
]
FIX["person:thomas-pennant"] = [
    ("His greatest gift to his own country came", "Pennant’s greatest gift to his own country came"),
    ("Daeth ei rodd fwyaf i’w wlad ei hun o’i", "Daeth rhodd fwyaf Pennant i’w wlad ei hun o’i"),
    ("; a Pennant had married the heiress of Downing, in the same parish, in 1626, and", "; John Pennant, of a younger branch of that house, had married the heiress of Downing, in the same parish, in 1626, and"),
    ("; priododd un o’r Penantiaid aeres Downing, yn yr un plwyf, yn 1626, a daeth", "; priododd John Pennant, o gangen iau’r tŷ hwnnw, aeres Downing, yn yr un plwyf, yn 1626, a daeth"),
    ("Downing was built in 1627 by John Pennant, of a younger branch of the house of Bychton, who married the heiress; its name", "The house was built in 1627 by the John Pennant who had married the heiress; its name"),
    ("Codwyd Downing yn 1627 gan John Pennant, o gangen iau tŷ Bychton, a briododd yr aeres; llygriad", "Codwyd y tŷ yn 1627 gan y John Pennant a briodasai’r aeres; llygriad"),
    ("and the house was raised in the form", "and it was raised in the form"),
    ("a chodwyd y tŷ ar ffurf H", "ac fe’i codwyd ar ffurf H"),
    ("He was born there, he wrote,", "Thomas was born there, he wrote,"),
    ("Yno y ganed ef, meddai,", "Yno y ganed Thomas, meddai,"),
    ("## Friend of Linnaeus", "## The naturalist and his friends"),
    ("## Cyfaill Linnaeus", "## Y naturiaethwr a’i gyfeillion"),
    ("In 1757 he was elected to the Royal Society of Uppsala in Sweden, the honour Pennant valued above all others. Among those who wrote to him were the great Swedish naturalist Carl Linnaeus, Buffon,",
     "From Downing Pennant made his name among the naturalists of Europe. His letters with the great Swedish naturalist Carl Linnaeus began in 1755, and it was Linnaeus himself who told him in 1757 of his election to the Royal Society of Uppsala in Sweden, the honour Pennant valued above all others.[[cite:td2611k-litlife]] Among the others who wrote to him were Buffon,"),
    ("Yn 1757 fe’i hetholwyd i Gymdeithas Frenhinol Uppsala yn Sweden, yr anrhydedd a werthfawrogai Pennant uwchlaw pob un. Ymhlith y rhai a ohebai ag ef roedd y naturiaethwr mawr o Sweden Carl Linnaeus, Buffon,",
     "O Downing y gwnaeth Pennant ei enw ymhlith naturiaethwyr Ewrop. Dechreuodd ei lythyrau â’r naturiaethwr mawr o Sweden, Carl Linnaeus, yn 1755, a Linnaeus ei hun a ddywedodd wrtho yn 1757 am ei ethol i Gymdeithas Frenhinol Uppsala yn Sweden, yr anrhydedd a werthfawrogai Pennant uwchlaw pob un.[[cite:td2611k-litlife]] Ymhlith y lleill a ohebai ag ef roedd Buffon,"),
    ("From that house went out the work that first made his name among the naturalists of Europe. His letters with Linnaeus began in 1755, and it was the great Swede himself who told him of his election to the Royal Society of Uppsala. About 1761 Pennant began his British Zoology, which grew",
     "It was the British Zoology that first made his name. He began it about 1761, and it grew"),
    ("O’r tŷ hwnnw yr aeth allan y gwaith a wnaeth ei enw gyntaf ymhlith naturiaethwyr Ewrop. Dechreuodd ei lythyrau â Linnaeus yn 1755, a’r Swediad mawr ei hun a ddywedodd wrtho am ei ethol i Gymdeithas Frenhinol Uppsala. Tua 1761 dechreuodd Pennant ei British Zoology, a dyfodd",
     "Y British Zoology a wnaeth ei enw gyntaf. Dechreuodd arni tua 1761, a thyfodd"),
    ("Scotland gave him the freedom of Edinburgh, and his published tours woke", "His published tours woke"),
    ("Rhoes yr Alban ryddid Caeredin iddo, a deffrôdd ei deithiau", "Deffrôdd ei deithiau"),
    ("The year 1769 also took Pennant far beyond Wales, on what", "The year 1769 took him far beyond Wales, on what"),
    ("Aeth y flwyddyn 1769 â Pennant ymhell y tu hwnt i Gymru hefyd, ar", "Aeth y flwyddyn 1769 ag ef ymhell y tu hwnt i Gymru, ar"),
    ("but he took early to his pencil.", "but he took early to his pencil and became a self-taught artist."),
    ("ond troes yn gynnar at ei bensil.", "ond troes yn gynnar at ei bensil a dod yn arlunydd hunanddysgedig."),
    ("Moses went with him on his tours from 1769 to 1790, drawing", "Moses travelled with him almost everywhere, and illustrated his books.[[cite:pv-pennant-dwb]] He went on the tours from 1769 to 1790, drawing"),
    ("Aeth Moses gydag ef ar ei deithiau o 1769 i 1790, gan", "Teithiai Moses gydag ef bron i bobman, a darluniodd ei lyfrau.[[cite:pv-pennant-dwb]] Aeth ar y teithiau o 1769 i 1790, gan"),
    ("His faithful servant Moses Griffith, a self-taught artist from Bryncroes in Llŷn, travelled with him almost everywhere, and illustrated his books. Pennant also drew", "Pennant also drew"),
    ("Teithiai ei was ffyddlon Moses Griffith, arlunydd hunanddysgedig o Fryncroes yn Llŷn, gydag ef bron i bobman, a darluniodd ei lyfrau. Cafodd Pennant hefyd", "Cafodd Pennant hefyd"),
    (" A century after his death the scholar John Rhys edited the Tours in Wales again, in three volumes, in 1883, so that a new age of readers could follow Pennant along the roads of Wales.", ""),
    (" Ganrif wedi ei farw golygodd yr ysgolhaig John Rhŷs y Tours in Wales eto, mewn tair cyfrol, yn 1883, fel y gallai oes newydd o ddarllenwyr ddilyn Pennant ar hyd ffyrdd Cymru.", ""),
    ("are at the National Maritime Museum, Greenwich.[[cite:pv-pennant-dwb]]", "are at the National Maritime Museum, Greenwich.[[cite:pv-pennant-dwb]] A century after his death the scholar John Rhys edited the Tours in Wales again, in three volumes, in 1883, so that a new age of readers could follow Pennant along the roads of Wales.[[cite:h5a-pen-dwb]]"),
    ("Amgueddfa Forwrol Genedlaethol yn Greenwich.[[cite:pv-pennant-dwb]]", "Amgueddfa Forwrol Genedlaethol yn Greenwich.[[cite:pv-pennant-dwb]] Ganrif wedi ei farw golygodd yr ysgolhaig John Rhŷs y Tours in Wales eto, mewn tair cyfrol, yn 1883, fel y gallai oes newydd o ddarllenwyr ddilyn Pennant ar hyd ffyrdd Cymru.[[cite:h5a-pen-dwb]]"),
]

JOIN["legend:gwenffrewi"] = (19, [(None, [0]), (11, [3, 11]), (12, [12, 4]), (5, [5, 6, 9, 10]), (8, [8, 7, 2, 1]), (14, [14]), (15, [15]),
                                  (16, [16]), (17, [17, 13]), (18, [18])])
FIX["legend:gwenffrewi"] = [
    ("The chapel over the well is itself a book in stone", "The chapel is itself a book in stone"),
    ("Llyfr mewn carreg yw’r capel dros y ffynnon ei hun", "Llyfr mewn carreg yw’r capel ei hun"),
    ("one stone shows the profile of Margaret, mother of Henry VII, beside", "one stone shows the profile of Lady Margaret beside"),
    ("proffil Margaret, mam Harri VII, wrth ochr", "proffil yr Arglwyddes Margaret wrth ochr"),
    ("## The Greatest Spring in Wales", "## The greatest spring and its pilgrims"),
    ("## Y Ffynnon Fwyaf yng Nghymru", "## Y ffynnon fwyaf a’i phererinion"),
    ("it turned nineteen mills.", "it turned nineteen mills. Even the plants of the well were her own: the sweet-scented moss on its stones was called St Winefred’s Hair."),
    ("yn troi pedair melin ar bymtheg.", "yn troi pedair melin ar bymtheg. Roedd hyd yn oed planhigion y ffynnon yn eiddo iddi: gelwid y mwsogl peraroglus ar ei cherrig yn Wallt Gwenffrewi."),
    ("Even the plants of the well were her own. The sweet-scented moss on its stones was called St Winefred’s Hair. Her honour followed", "Her honour followed"),
    ("Roedd hyd yn oed planhigion y ffynnon yn eiddo iddi. Gelwid y mwsogl peraroglus ar ei cherrig yn Wallt Gwenffrewi. Dilynodd", "Dilynodd"),
    ("The same Life records that she", "The Latin Life records that she"),
    ("Mae’r un Fuchedd yn adrodd iddi", "Mae’r Fuchedd Ladin yn adrodd iddi"),
    ("In her later years she lived with Saint Eleri at Gwytherin, and she was first buried there; in 1138", "There, where she had lived her later years with Saint Eleri, she was first buried; in 1138"),
    ("Yn ei blynyddoedd olaf bu’n byw gyda Sant Eleri yng Ngwytherin, ac yno y’i claddwyd gyntaf; yn 1138", "Yno, lle bu’n byw yn ei blynyddoedd olaf gyda Sant Eleri, y’i claddwyd gyntaf; yn 1138"),
    ("was once kept at Gwytherin, where she was buried, and shows", "was once kept at Gwytherin, by her first grave, and shows"),
    ("yng Ngwytherin, lle’i claddwyd, ac mae’n dangos", "yng Ngwytherin, lle’r oedd ei bedd cyntaf, ac mae’n dangos"),
    ("Before her body ever set out on that road into England, it had rested", "Before her body was carried into England, it had rested"),
    ("Cyn i’w chorff gychwyn erioed ar y ffordd honno i Loegr, bu’n gorffwys", "Cyn cludo ei chorff i Loegr, bu’n gorffwys"),
]

JOIN["place:cwmhir"] = (20, [(None, [0, 6]), (7, [7, 1, 11]), (2, [2, 8, 12, 3]), (18, [18]), (15, [13, 15, 16]), (17, [17, 4]),
                             (14, [5, 14, 9]), (19, [10, 19])])
FIX["place:cwmhir"] = [
    ("the community was restored to its old seat, most likely by", "monks of Hendy-gwyn were settled here again and the community was restored to its old seat, most likely by"),
    ("Ar 1 Awst 1176 adferwyd y gymuned i’w hen gartref, gan", "Ar 1 Awst 1176 ymsefydlodd mynaich Hendy-gwyn yma eto ac adferwyd y gymuned i’w hen gartref, gan"),
    ("On 1 August 1176 monks of Hendy-gwyn were settled here again under Cadwallon ap Madog, lord of Maelienydd, and the abbey was built for sixty monks. Later, in 1198,", "The new abbey was built for sixty monks. Later, in 1198,"),
    ("Ar 1 Awst 1176 ymsefydlodd mynaich Hendy-gwyn yma eto dan Gadwallon ap Madog, arglwydd Maelienydd, a chodwyd yr abaty i drigain o fynaich. Yn ddiweddarach,", "Codwyd yr abaty newydd i drigain o fynaich. Yn ddiweddarach,"),
    ("## The church of Llywelyn the Great", "## The abbey in Llywelyn the Great’s day"),
    ("## Eglwys Llywelyn Fawr", "## Yr abaty yn oes Llywelyn Fawr"),
    ("its size reflected Llywelyn the Great’s own ambitions.", "its size reflected Llywelyn the Great’s own political ambitions."),
    ("adlewyrchu uchelgais Llywelyn Fawr ei hun.", "adlewyrchu uchelgais wleidyddol Llywelyn Fawr ei hun."),
    ("The fourteen bays of the nave give some idea of the ambition of the Welsh princes here. Had the church ever been finished it would have been the largest in Wales, and it has been argued that its size reflected the political ambitions of Llywelyn the Great; work on it stopped after his death in 1240.", "Those fourteen bays give some idea of the ambition of the Welsh princes here. Work on the church stopped after Llywelyn’s death in 1240."),
    ("Mae pedwar bwa ar ddeg y corff yn rhoi syniad o uchelgais tywysogion Cymru yma. Pe bai’r eglwys wedi’i gorffen erioed hi fyddai’r fwyaf yng Nghymru, a dadleuwyd bod ei maint yn adlewyrchu uchelgais wleidyddol Llywelyn Fawr; daeth y gwaith arni i ben wedi ei farw yn 1240.", "Mae’r pedair cilfach ar ddeg hynny yn rhoi syniad o uchelgais tywysogion Cymru yma. Daeth y gwaith ar yr eglwys i ben wedi marw Llywelyn yn 1240."),
    ("Those carved stones in the grass are the last witnesses", "The carved stones of the abbey, lying in the grass, are the last witnesses"),
    ("Y meini cerfiedig hynny yn y glaswellt yw tystion", "Meini cerfiedig yr abaty, yn y glaswellt, yw tystion"),
    ("After Llywelyn ap Gruffudd was killed on the banks of the Irfon in December 1282, his body was buried here by the monks of Cwm-hir. A modern memorial in the ruined church now marks his memory.[[cite:g07-dwb-llywg,g05-cadw-cwmhir]]", ""),
    ("are the ones remembered as giving him his resting place.", "are the ones remembered as giving him his resting place, and a modern memorial in the ruined church now marks his memory.[[cite:g07-dwb-llywg,g05-cadw-cwmhir]]"),
    ("Wedi lladd Llywelyn ap Gruffudd ar lannau Irfon yn Rhagfyr 1282, claddwyd ei gorff yma gan fynaich Cwm-hir. Mae cofeb fodern yn yr eglwys adfeiliedig yn ei goffáu bellach.[[cite:g07-dwb-llywg,g05-cadw-cwmhir]]", ""),
    ("yw’r rhai a gofir fel y rhai a roes iddo’i orffwysfa.", "yw’r rhai a gofir fel y rhai a roes iddo’i orffwysfa, ac mae cofeb fodern yn yr eglwys adfeiliedig yn ei goffáu bellach.[[cite:g07-dwb-llywg,g05-cadw-cwmhir]]"),
    ("His body, Lloyd wrote, was buried in the abbey of Cwm Hir once", "He was buried in the abbey, Lloyd wrote, once"),
    ("Claddwyd ei gorff, meddai Lloyd, yn abaty Cwm-hir wedi", "Fe’i claddwyd yn yr abaty, meddai Lloyd, wedi"),
    ("## The Ruins in 1849", "## After the Dissolution"),
    ("## Yr adfeilion yn 1849", "## Wedi’r Diddymu"),
    ("Llywelyn is remembered here still, more than", "His name is honoured here still, more than"),
    ("Cofir am Lywelyn yma o hyd, dros", "Anrhydeddir ei enw yma o hyd, dros"),
]

JOIN["legend:branwen"] = (20, [(None, [0]), (1, [1, 8, 9]), (11, [10, 11]), (15, [15, 5]), (16, [16, 12, 14]), (13, [13, 17, 6]),
                               (18, [18, 4]), (19, [19, 7]), (3, [2, 3])])
MOVE["legend:branwen"] = [
    ("In the war the Irish cast their dead", "before", "Then came the battle"),
    ("The Branch is also a map of Wales", "after", "When the mound was dug in 1967"),
]
FIX["legend:branwen"] = [
    ("Branwen’s son was Gwern. To make peace, Matholwch promised the kingship of Ireland to the boy, and Brân accepted it, but the war broke out again, and of the host of the Britons only seven came home.[[cite:lg3-wcd-matholwch]]", ""),
    ("Gwern oedd mab Branwen. I wneud heddwch, addawodd Matholwch frenhiniaeth Iwerddon i’r bachgen, a derbyniodd Brân hynny, ond torrodd y rhyfel allan eto, ac o lu’r Brytaniaid dim ond saith a ddaeth adref.[[cite:lg3-wcd-matholwch]]", ""),
    ("and the kingship was given to the boy.", "and the kingship was given to the boy.[[cite:lg3-wcd-matholwch]]"),
    ("a rhoddwyd y frenhiniaeth i’r bachgen.", "a rhoddwyd y frenhiniaeth i’r bachgen.[[cite:lg3-wcd-matholwch]]"),
    ("In the war the Irish cast their dead into the cauldron each night, and the dead rose again to fight.", "Then came the battle. The Irish cast their dead into the cauldron of rebirth each night, and each morning the dead rose again to fight."),
    ("Yn y rhyfel taflai’r Gwyddyl eu meirw i’r pair bob nos, a chodai’r meirw eto i ymladd.", "Yna daeth y frwydr. Taflai’r Gwyddyl eu meirw i’r pair dadeni bob nos, a chodai’r meirw eto bob bore i ymladd."),
    ("Then came the battle, with the Irish dead rising each morning from the cauldron of rebirth, until Efnysien broke it in the last deed told above. So the men of the Island of the Mighty won such success as they had, but only seven escaped,", "Even so, of all the host of the Island of the Mighty only seven escaped,"),
    ("Yna daeth y frwydr, a meirw’r Gwyddyl yn codi bob bore o’r pair dadeni, nes i Efnysien ei dorri yn y weithred olaf a adroddwyd uchod. Felly y cafodd gwŷr Ynys y Cedyrn y llwyddiant a gawsant, ond dim ond saith a ddihangodd,", "Er hynny, o holl lu Ynys y Cedyrn dim ond saith a ddihangodd,"),
    ("The seven who came home with the head of Brân were", "Brân told the seven to cut off his head and carry it to the White Mount in London, to be buried with its face towards France.[[cite:lg3-guest-head]] The seven were"),
    ("Y saith a ddaeth adref gyda phen Brân oedd", "Dywedodd Brân wrth y saith am dorri ei ben a’i gario i’r Gwynfryn yn Llundain, i’w gladdu a’i wyneb tua Ffrainc.[[cite:lg3-guest-head]] Y saith oedd"),
    ("When the seven came home with the head of Brân, news met them on the road to Harlech.", "As the seven carried the head of Brân home, news met them on the road to Harlech."),
    ("Pan ddaeth y saith adref gyda phen Brân, cyfarfu newyddion â hwy", "Wrth i’r saith gludo pen Brân adref, cyfarfu newyddion â hwy"),
    ("Brân told the seven to cut off his head and carry it to the White Mount in London, to be buried with its face towards France. On the way they feasted seven years at Harlech while the birds of Rhiannon sang to them, and fourscore years at Gwales in Penfro, in a hall", "From Harlech they went on to Gwales in Penfro, and feasted there fourscore years in a hall"),
    ("Dywedodd Brân wrth y saith am dorri ei ben a’i gario i’r Gwynfryn yn Llundain, i’w gladdu a’i wyneb tua Ffrainc. Ar y ffordd buont yn gwledda saith mlynedd yn Harlech tra canai adar Rhiannon iddynt, a phedwar ugain mlynedd yng Ngwales ym Mhenfro, mewn neuadd", "O Harlech aethant ymlaen, a buont yn gwledda am bedwar ugain mlynedd yng Ngwales ym Mhenfro, mewn neuadd"),
    ("## The Three Fortunate Concealments", "## Brân and Branwen in the Triads"),
    ("## Tri Mad Guddiad", "## Brân a Branwen yn y Trioedd"),
    ("The Welsh Triads remember Brân, son of Llŷr, as the man", "The Triads remember Brân too as the man"),
    ("Mae’r Trioedd yn cofio Brân fab Llŷr fel y gŵr", "Mae’r Trioedd yn cofio Brân hefyd fel y gŵr"),
    ("## The dig of 1967", "## Bedd Branwen and the lands of the Branch"),
    ("## Cloddio 1967", "## Bedd Branwen a thiroedd y Gainc"),
    ("The Branch is also a map of Wales.", "The Branch is itself a map of Wales."),
    ("Mae’r Gainc hefyd yn fap o Gymru.", "Mae’r Gainc ei hun yn fap o Gymru."),
]

JOIN["event:Richard Gwyn executed"] = (23, [(None, [0]), (11, [11]), (1, [1, 15, 5, 4]), (16, [16, 6]), (18, [7, 2, 18, 8]), (19, [19, 20]),
                                            (21, [12, 21]), (22, [22, 9]), (13, [13, 17]), (10, [3, 10, 14])])
MOVE["event:Richard Gwyn executed"] = [
    ("The English Life of the martyr was written", "after", "What is known of Richard Gwyn"),
    ("!! place-treffynnon", "after", "The English Life of the martyr was written"),
    ("Five carols and a funeral ode that he wrote", "after", "## The Carols Found Again"),
    ("At his trial his life was offered", "after", "At the trial at Wrexham on 9 October"),
]
FIX["event:Richard Gwyn executed"] = [
    ("He was beatified on 15 December 1929", "Richard Gwyn was beatified on 15 December 1929"),
    ("Fe’i gwynfydwyd ar 15 Rhagfyr 1929", "Gwynfydwyd Richard Gwyn ar 15 Rhagfyr 1929"),
    # the two Lives
    ("The Rambler printed it in 1860 from a manuscript of that age which had been found in the mission house of the Catholic chapel at Holywell, under the title", "Its manuscript had been found in the mission house of the Catholic chapel at Holywell, and it was printed under the title"),
    ("Argraffodd The Rambler hi yn 1860 o lawysgrif o’r oes honno a gafwyd yn nhŷ cenhadaeth y capel Catholig yn Nhreffynnon, dan y teitl", "Cafwyd ei llawysgrif yn nhŷ cenhadaeth y capel Catholig yn Nhreffynnon, ac argraffwyd hi dan y teitl"),
    # the schoolmaster
    ("He went first to Oxford and then to St John’s College, Cambridge, where the master, Dr Bullock, supported him. In 1562 he came home to Wales and turned to teaching, keeping school at Overton, Wrexham and other places, and later at Erbistock.", "He was descended from Bleddyn, who ruled Powys in the eleventh century.[[cite:g27-nce-gwyn]] In 1562, after Oxford and Cambridge, he turned to teaching, and kept school at Overton, Wrexham and other places, and later at Erbistock."),
    ("Aeth yn gyntaf i Rydychen ac yna i Goleg Sant Ioan, Caergrawnt, lle cafodd gymorth y meistr, Dr Bullock. Yn 1562 daeth adref i Gymru a throi at ddysgu, gan gadw ysgol yn Owrtyn, Wrecsam a mannau eraill, ac yn ddiweddarach yn Erbistog.", "Roedd yn disgyn o Fleddyn, a reolodd Bowys yn yr unfed ganrif ar ddeg.[[cite:g27-nce-gwyn]] Yn 1562, ar ôl Rhydychen a Chaergrawnt, trodd at ddysgu, a chadwodd ysgol yn Owrtyn, Wrecsam a mannau eraill, ac yn ddiweddarach yn Erbistog."),
    ("Its writer begins with his name. Richard was born at Llanidloes, he says, of honest parents", "The friend who wrote the English Life begins with his name. Richard was born, he says, of honest parents"),
    ("Mae’r awdur yn dechrau gyda’i enw. Ganed Richard yn Llanidloes, meddai, o rieni", "Mae’r cyfaill a ysgrifennodd y Fuchedd Saesneg yn dechrau gyda’i enw. Ganed Richard, meddai, o rieni"),
    ("and by that name he was known ever after.", "and by that name he was known ever after. In English records he appears as Richard White, the English form of his name.[[cite:g27-cathenc-gwyn,g27-nce-gwyn]]"),
    ("ac wrth yr enw hwnnw yr adwaenid ef byth wedyn.", "ac wrth yr enw hwnnw yr adwaenid ef byth wedyn. Yn y cofnodion Saesneg mae’n ymddangos fel Richard White, ffurf Saesneg ei enw.[[cite:g27-cathenc-gwyn,g27-nce-gwyn]]"),
    ("first to Oxford and then to St John’s College, Cambridge, where he lived on the charity of the college and of its head, Dr Bullock. When Bullock left, need made", "first to Oxford, for a short stay at nineteen or twenty, and then to St John’s College, Cambridge, where he lived on the charity of the college and of its master, Dr George Bullock. When Bullock was pressed to resign, Gwyn left Cambridge too.[[cite:g27-nce-gwyn,g27-lms-wrexham]] Need made"),
    ("yn gyntaf i Rydychen ac yna i Goleg Sant Ioan, Caergrawnt, lle bu’n byw ar gardod y coleg a’i bennaeth, Dr Bullock. Pan ymadawodd Bullock, gwnaeth angen", "yn gyntaf i Rydychen, am arhosiad byr yn bedair ar bymtheg neu’n ugain oed, ac yna i Goleg Sant Ioan, Caergrawnt, lle bu’n byw ar gardod y coleg a’i feistr, Dr George Bullock. Pan bwyswyd ar Bullock i ymddiswyddo, gadawodd Gwyn Gaergrawnt hefyd.[[cite:g27-nce-gwyn,g27-lms-wrexham]] Gwnaeth angen"),
    ("His stay at Oxford was short, at nineteen or twenty, and when the Master of St John’s, Dr George Bullock, was pressed to resign, Gwyn left Cambridge too.[[cite:g27-nce-gwyn,g27-lms-wrexham]] In English records he appears as Richard White, the English form of his name.[[cite:g27-cathenc-gwyn,g27-nce-gwyn]]", ""),
    ("Byr fu ei arhosiad yn Rhydychen, yn bedair ar bymtheg neu’n ugain oed, a phan bwyswyd ar Feistr Coleg Sant Ioan, Dr George Bullock, i ymddiswyddo, gadawodd Gwyn Gaergrawnt hefyd.[[cite:g27-nce-gwyn,g27-lms-wrexham]] Yn y cofnodion Saesneg mae’n ymddangos fel Richard White, ffurf Saesneg ei enw.[[cite:g27-cathenc-gwyn,g27-nce-gwyn]]", ""),
    (" He was descended from Bleddyn, who ruled Powys in the eleventh century.[[cite:g27-nce-gwyn]] He called his poems carols, and five of his carols and a funeral ode in Welsh were found and published early in the twentieth century.[[cite:pt-gwyn-dwb,g27-cathenc-gwyn]]", ""),
    (" Roedd yn disgyn o Fleddyn, a reolodd Bowys yn yr unfed ganrif ar ddeg.[[cite:g27-nce-gwyn]] Carolau y galwai ei gerddi, a chafwyd hyd i bump o’i garolau a marwnad yn Gymraeg a’u cyhoeddi ar ddechrau’r ugeinfed ganrif.[[cite:pt-gwyn-dwb,g27-cathenc-gwyn]]", ""),
    # Maelor
    ("the other three he left with their mother.", "the other three he left with their mother.[[cite:g27-cathenc-gwyn,g27-lms-wrexham]]"),
    ("y tri arall a adawodd gyda’u mam.", "y tri arall a adawodd gyda’u mam.[[cite:g27-cathenc-gwyn,g27-lms-wrexham]]"),
    ("He married Catherine, and they had six children, three of whom outlived him.[[cite:g27-cathenc-gwyn,g27-lms-wrexham]] Leaving", "Leaving"),
    ("Priododd Catherine, a chawsant chwech o blant, a thri ohonynt wedi goroesi ar ei ôl.[[cite:g27-cathenc-gwyn,g27-lms-wrexham]] Wedi gadael", "Wedi gadael"),
    # prison
    ("he was seized again and held in Ruthin Castle.[[cite:g27-wrexhamhist-gwyn,g27-nce-gwyn,pt-gwyn-dwb]]", "he was seized again and held in Ruthin Castle.[[cite:g27-wrexhamhist-gwyn,g27-nce-gwyn,pt-gwyn-dwb]] For four years he was held in prison at Ruthin and Wrexham and brought from assize to assize.[[cite:pt-gwyn-dwb,g24-rlhb-gwyn,g27-cathenc-gwyn]]"),
    ("fe’i daliwyd eto a’i gadw yng Nghastell Rhuthun.[[cite:g27-wrexhamhist-gwyn,g27-nce-gwyn,pt-gwyn-dwb]]", "fe’i daliwyd eto a’i gadw yng Nghastell Rhuthun.[[cite:g27-wrexhamhist-gwyn,g27-nce-gwyn,pt-gwyn-dwb]] Am bedair blynedd fe’i cadwyd yng ngharchar yn Rhuthun a Wrecsam a’i ddwyn o frawdlys i frawdlys.[[cite:pt-gwyn-dwb,g24-rlhb-gwyn,g27-cathenc-gwyn]]"),
    ("He was taken at Wrexham in 1579 and escaped, but was arrested again in 1580. For four years he was held in prison at Ruthin and Wrexham and brought from assize to assize. In October 1584 he was tried at Wrexham and condemned.[[cite:pt-gwyn-dwb,g24-rlhb-gwyn,g27-cathenc-gwyn]]", ""),
    ("Fe’i daliwyd yn Wrecsam yn 1579 a dihangodd, ond fe’i restiwyd eto yn 1580. Am bedair blynedd fe’i cadwyd yng ngharchar yn Rhuthun a Wrecsam a’i ddwyn o frawdlys i frawdlys. Ym mis Hydref 1584 fe’i profwyd yn Wrecsam a’i gondemnio.[[cite:pt-gwyn-dwb,g24-rlhb-gwyn,g27-cathenc-gwyn]]", ""),
    ("Six men carried him in on their shoulders, and when the noise of his irons drowned the preacher he was set in the stocks", "Six men carried him in his chains into the church on their shoulders to hear a sermon, and he rattled them so loudly that the preacher could not be heard.[[cite:g27-nce-gwyn,g27-wrexhamhist-gwyn]] For that he was set in the stocks"),
    ("Cariodd chwech o wŷr ef i mewn ar eu hysgwyddau, a phan foddodd sŵn ei heyrn y pregethwr rhoddwyd ef yn y cyffion", "Cariodd chwech o wŷr ef yn ei gadwynau i’r eglwys ar eu hysgwyddau i wrando pregeth, a siglodd hwy mor uchel nes na ellid clywed y pregethwr.[[cite:g27-nce-gwyn,g27-wrexhamhist-gwyn]] Am hynny rhoddwyd ef yn y cyffion"),
    ("Once he was carried in chains into the church at Wrexham to hear a sermon, and he rattled his chains so loudly that the preacher could not be heard.[[cite:g27-nce-gwyn,g27-wrexhamhist-gwyn]] When", "When"),
    ("Unwaith fe’i cariwyd mewn cadwynau i’r eglwys yn Wrecsam i wrando pregeth, a siglodd ei gadwynau mor uchel nes na ellid clywed y pregethwr.[[cite:g27-nce-gwyn,g27-wrexhamhist-gwyn]] Pan", "Pan"),
    ("## Sixpence Towards the Debt", "## Sixpence and three voices"),
    ("## Chwecheiniog at y Ddyled", "## Chwecheiniog a thri llais"),
    # before the Council
    ("a prisoner until the autumn assizes. He was brought to trial on 9 October 1584, found guilty, and sentenced on the following day. Through it all his wife Catherine consoled and encouraged him to the last.", "a prisoner until the autumn assizes of 1584."),
    ("’n garcharor hyd frawdlys yr hydref. Dygwyd ef i brawf ar 9 Hydref 1584, fe’i cafwyd yn euog, a’i ddedfrydu drannoeth. Trwy’r cyfan cysurodd ac anogodd ei wraig Catherine ef hyd y diwedd.", "’n garcharor hyd frawdlys hydref 1584."),
    ("In 1583 the prisoners were sent to the Council in the Marches, and in November, at Bewdley, they were examined", "On that journey, in November 1583, at Bewdley, the prisoners were examined"),
    ("Yn 1583 anfonwyd y carcharorion at Gyngor y Gororau, ac yn Nhachwedd, yn Bewdley, fe’u holwyd", "Ar y daith honno, yn Nhachwedd 1583, yn Bewdley, holwyd y carcharorion"),
    # the last days
    ("When the sentence was read to Richard he did not", "When the sentence was read to Richard on the following day he did not"),
    ("Pan ddarllenwyd y ddedfryd i Richard ni", "Pan ddarllenwyd y ddedfryd i Richard drannoeth ni"),
    ("At his trial his life was offered to him once more", "His life had been offered to him once more at the trial"),
    ("Yn ei brawf cynigiwyd ei fywyd iddo unwaith eto", "Yn y prawf roedd ei fywyd wedi’i gynnig iddo unwaith eto"),
    ("His wife Catherine, brought into court", "Catherine, brought into court"),
    ("Atebodd ei wraig Catherine, a ddygwyd", "Atebodd Catrin, a ddygwyd"),
    (" Going out to his death, he said: ‘Weep not for me, I do but pay the rent before the rent-day.’ His last words were in Welsh: ‘Iesu, trugarha wrthyf’, Jesus, have mercy on me.[[cite:g27-nce-gwyn,g27-wrexhamhist-gwyn]]", " Through it all she consoled and encouraged him to the last.[[cite:f15c-ce-gwyn]]"),
    (" Ar ei ffordd i’w farw, dywedodd: ‘Peidiwch ag wylo drosof, nid wyf ond yn talu’r rhent cyn dydd y rhent.’ Yn Gymraeg y bu ei eiriau olaf: ‘Iesu, trugarha wrthyf.’[[cite:g27-nce-gwyn,g27-wrexhamhist-gwyn]]", " Trwy’r cyfan cysurodd ac anogodd hi ef hyd y diwedd.[[cite:f15c-ce-gwyn]]"),
    ("before the rent-day.’", "before the rent-day.’[[cite:g27-nce-gwyn]]"),
    ("cyn dydd y rhent.’", "cyn dydd y rhent.’[[cite:g27-nce-gwyn]]"),
    ("no more harm than I wish mine own heart.’", "no more harm than I wish mine own heart.’ His last words were in Welsh: ‘Iesu, trugarha wrthyf’, Jesus, have mercy on me.[[cite:g27-nce-gwyn,g27-wrexhamhist-gwyn]]"),
    ("mwy o niwed iti nag i’m calon fy hun.’", "mwy o niwed iti nag i’m calon fy hun.’ Yn Gymraeg y bu ei eiriau olaf: ‘Iesu, trugarha wrthyf.’[[cite:g27-nce-gwyn,g27-wrexhamhist-gwyn]]"),
    # the carols
    ("Five carols and a funeral ode that he wrote in Welsh survive, poems", "Gwyn called his poems carols. Five carols and a funeral ode that he wrote in Welsh survive, poems"),
    ("Mae pum carol a marwnad a ysgrifennodd yn Gymraeg wedi goroesi, cerddi", "Carolau y galwai Gwyn ei gerddi. Mae pum carol a marwnad a ysgrifennodd yn Gymraeg wedi goroesi, cerddi"),
    ("His poems, the ‘eternal monuments’", "These poems, the ‘eternal monuments’"),
    ("Collwyd golwg ar ei gerddi, ‘eternal", "Collwyd golwg ar y cerddi hyn, ‘eternal"),
    ("The first of his carols, on the oneness of the Church, ends with the poet’s own signature in verse, and its last lines", "The first carol closes with a signature in verse, and its last lines"),
    ("Mae’r gyntaf o’i garolau, ar undod yr Eglwys, yn gorffen â llofnod y bardd ei hun ar gân, ac mae ei llinellau olaf", "Mae’r garol gyntaf yn cloi â llofnod ar gân, ac mae ei llinellau olaf"),
    ("In 1931 the poet and scholar T. H. Parry-Williams brought out Carolau Richard White, an edition of the poems, and with his other books on the early free-metre verse it added much to the understanding of Welsh poetry outside the strict metres.[[cite:pm-thpw-dwb]] So the", "So the"),
    ("Yn 1931 cyhoeddodd y bardd a’r ysgolhaig T. H. Parry-Williams Carolau Richard White, golygiad o’r cerddi, a chyda’i lyfrau eraill ar y canu rhydd cynnar ychwanegodd lawer at ddeall barddoniaeth Gymraeg y tu allan i’r mesurau caeth.[[cite:pm-thpw-dwb]] Felly", "Felly"),
    ("to bring the Faith to Wales.[[cite:tg3011a-crs]]", "to bring the Faith to Wales.[[cite:tg3011a-crs]] In 1931 the poet and scholar T. H. Parry-Williams brought out Carolau Richard White, an edition of the poems, and with his other books on the early free-metre verse it added much to the understanding of Welsh poetry outside the strict metres.[[cite:pm-thpw-dwb]]"),
    ("Ar ddwyn Ffydd i Gymru’.[[cite:tg3011a-crs]]", "Ar ddwyn Ffydd i Gymru’.[[cite:tg3011a-crs]] Yn 1931 cyhoeddodd y bardd a’r ysgolhaig T. H. Parry-Williams Carolau Richard White, golygiad o’r cerddi, a chyda’i lyfrau eraill ar y canu rhydd cynnar ychwanegodd lawer at ddeall barddoniaeth Gymraeg y tu allan i’r mesurau caeth.[[cite:pm-thpw-dwb]]"),
    # remembered
    ("to the Beast Market at Wrexham in his memory,", "to the Beast Market at Wrexham, where he died, in his memory,"),
    ("yn gorymdeithio i’r Farchnad Anifeiliaid yn Wrecsam er cof", "yn gorymdeithio i’r Farchnad Anifeiliaid yn Wrecsam, lle bu farw, er cof"),
    ("Saint Richard Gwyn in 1959, and each year Catholics walk in procession to the Beast Market in Wrexham, where he died.", "Saint Richard Gwyn in 1959."),
    ("Sant Richard Gwyn yn 1959, a bob blwyddyn â Catholigion mewn gorymdaith i Farchnad yr Anifeiliaid yn Wrecsam, lle bu farw.", "Sant Richard Gwyn yn 1959."),
]

JOIN["event:Hen Wlad Fy Nhadau"] = (20, [(None, [0]), (11, [11, 1, 5]), (2, [2, 16, 4]), (15, [15]), (12, [12, 6]), (17, [10, 17]),
                                         (3, [3, 7, 8, 9]), (13, [13, 14]), (18, [18]), (19, [19])])
MOVE["event:Hen Wlad Fy Nhadau"] = [
    ("!! james", "after", "In 1847 the family came to Pontypridd"),
    ("On 11 March 1899 Madge Breese", "before", "When Wales played the All Blacks"),
    ("!! memorial", "after", "On 23 July 1930 a procession"),
    ("Owain Alaw’s own music was sung", "after", "He became organist and choirmaster"),
    ("At the Bangor Eisteddfod of 1874", "before", "At the National Eisteddfod in the Albert Hall"),
]
FIX["event:Hen Wlad Fy Nhadau"] = [
    ("Before it belonged to three nations, the song belonged to one family in Pontypridd.", "Before it belonged to a nation, the song belonged to one family in Pontypridd."),
    ("Cyn iddi berthyn i dair cenedl, perthynai’r gân", "Cyn iddi berthyn i genedl, perthynai’r gân"),
    ("Its first name was Glan Rhondda.", "The song’s first name was Glan Rhondda."),
    ("Glan Rhondda oedd ei henw cyntaf.", "Glan Rhondda oedd enw cyntaf y gân."),
    # Llangollen and the copies
    ("## The song of a nation", "## Llangollen, 1858, and the first copies"),
    ("## Cân cenedl", "## Llangollen, 1858, a’r copïau cyntaf"),
    ("The earliest written copy of the anthem still survives, in a manuscript gathered by James James, and it is kept today at the National Library of Wales.[[cite:g41-bbc-anthembg]]", ""),
    ("Mae’r copi ysgrifenedig cynharaf o’r anthem wedi goroesi, mewn llawysgrif a gasglwyd gan James James, ac fe’i cedwir heddiw yn Llyfrgell Genedlaethol Cymru.[[cite:g41-bbc-anthembg]]", ""),
    ("The earliest copy of the anthem is in a manuscript book", "The earliest written copy of the anthem still survives, and it too is kept today at the National Library of Wales.[[cite:g41-bbc-anthembg]] It is in a manuscript book"),
    ("Mae’r copi cynharaf o’r anthem mewn llyfr llawysgrif", "Mae’r copi ysgrifenedig cynharaf o’r anthem wedi goroesi, ac yn Llyfrgell Genedlaethol Cymru y cedwir hwnnw hefyd heddiw.[[cite:g41-bbc-anthembg]] Mae mewn llyfr llawysgrif"),
    # Owain Alaw
    ("Owain Alaw’s own music was sung in the same chapels.", "His own music was sung in the chapels."),
    ("Canwyd cerddoriaeth Owain Alaw ei hun yn yr un capeli.", "Canwyd ei gerddoriaeth ei hun yn y capeli."),
    ("It was as adjudicator at Llangollen in 1858 that he came upon", "It was as adjudicator at Llangollen in 1858 that Owain Alaw came upon"),
    ("Fel beirniad yn Llangollen yn 1858 y daeth ar draws", "Fel beirniad yn Llangollen yn 1858 y daeth Owain Alaw ar draws"),
    ("Owain Alaw wrote a work of his own, ‘Gŵyl Gwalia’.", "he wrote a work of his own, ‘Gŵyl Gwalia’."),
    ("ysgrifennodd Owain Alaw waith ei hun, ‘Gŵyl Gwalia’.", "ysgrifennodd waith ei hun, ‘Gŵyl Gwalia’."),
    # Chester to the Albert Hall
    ("## Chester, 1866", "## From Chester to the Albert Hall"),
    ("## Caer, 1866", "## O Gaer i’r Albert Hall"),
    (" At Caernarfon in 1880 it was recognised as the Eisteddfod song, and it has been sung at every Gorsedd ceremony since.", ""),
    (" Yng Nghaernarfon yn 1880 fe’i cydnabuwyd yn gân yr Eisteddfod, ac fe’i canwyd ym mhob seremoni’r Orsedd byth oddi ar hynny.", ""),
    ("little by little it became their anthem.[[cite:g41-bbc-anthembg]]", "little by little it became their anthem.[[cite:g41-bbc-anthembg]] At Caernarfon in 1880 it was recognised as the Eisteddfod song, and it has been sung at every Gorsedd ceremony since.[[cite:f8b-rct-anthem]]"),
    ("a fesul tipyn daeth yn anthem iddynt.[[cite:g41-bbc-anthembg]]", "a fesul tipyn daeth yn anthem iddynt.[[cite:g41-bbc-anthembg]] Yng Nghaernarfon yn 1880 fe’i cydnabuwyd yn gân yr Eisteddfod, ac fe’i canwyd ym mhob seremoni’r Orsedd byth oddi ar hynny.[[cite:f8b-rct-anthem]]"),
    (" When the Prince of Wales rose for it at the Albert Hall in 1887, it is said that he stood at the very first chord, as a mark of respect.[[cite:aia-herbert]]", ""),
    (" Pan gododd Tywysog Cymru iddi yn Neuadd Albert yn 1887, dywedir iddo sefyll ar y cord cyntaf un, fel arwydd o barch.[[cite:aia-herbert]]", ""),
    ("while Eos Morlais sang Hen Wlad Fy Nhadau.[[cite:f8b-rct-anthem]]", "while Eos Morlais sang Hen Wlad Fy Nhadau.[[cite:f8b-rct-anthem]] It is said that the Prince stood at the very first chord, as a mark of respect.[[cite:aia-herbert]]"),
    ("tra canai Eos Morlais Hen Wlad Fy Nhadau.[[cite:f8b-rct-anthem]]", "tra canai Eos Morlais Hen Wlad Fy Nhadau.[[cite:f8b-rct-anthem]] Dywedir i’r Tywysog sefyll ar y cord cyntaf un, fel arwydd o barch.[[cite:aia-herbert]]"),
    # on record and at the game
    ("## The first anthem at a game", "## On record, on the field and on the pound"),
    ("## Yr anthem gyntaf mewn gêm", "## Ar record, ar y cae ac ar y bunt"),
    ("On 11 March 1899 Madge Breese recorded it, the first", "On 11 March 1899 Madge Breese recorded the anthem, the first"),
    ("Ar 11 Mawrth 1899 recordiodd Madge Breese hi, y recordiad", "Ar 11 Mawrth 1899 recordiodd Madge Breese yr anthem, y recordiad"),
]

JOIN["place:cilmeri"] = (19, [(None, [0, 9]), (1, [1, 5, 6]), (14, [14]), (10, [10, 7, 11]), (12, [12, 15]), (13, [2, 13]), (16, [8, 16]),
                              (17, [17]), (18, [18, 3, 4])])
MOVE["place:cilmeri"] = [("Cadw lists the stone of 1956", "after", "Every year in December")]
FIX["place:cilmeri"] = [
    ("Lloyd gives two lines of the elegy of Gruffudd ab yr Ynad Coch in English", "Lloyd gives two lines of the elegy in English"),
    ("dwy linell o farwnad Gruffudd ab yr Ynad Coch mewn cyfieithiad", "dwy linell o’r farwnad mewn cyfieithiad"),
    ("Cilmeri, by the river Irfon west of Builth, is where", "Cilmeri, by the river Irfon some 2 miles west of Builth Wells, is where"),
    ("Cilmeri, ger afon Irfon i’r gorllewin o Lanfair-ym-Muallt, yw’r lle", "Cilmeri, ger afon Irfon ryw 2 filltir i’r gorllewin o Lanfair-ym-Muallt, yw’r lle"),
    ("many come here to remember him.[[cite:g05-dwb-llew2,", "many come here to remember him.[[cite:g02-coflein-cilmeri,g02-cadw-cilmeri,g05-dwb-llew2,"),
    ("daw llawer yma i’w gofio.[[cite:g05-dwb-llew2,", "daw llawer yma i’w gofio.[[cite:g02-coflein-cilmeri,g02-cadw-cilmeri,g05-dwb-llew2,"),
    ("Cilmeri lies some 2 miles west of Builth Wells.[[cite:g02-coflein-cilmeri,g02-cadw-cilmeri]]", ""),
    ("Mae Cilmeri ryw 2 filltir i’r gorllewin o Lanfair-ym-Muallt.[[cite:g02-coflein-cilmeri,g02-cadw-cilmeri]]", ""),
    ("In December 1282 he came south into Buellt, and on 11 December he fell on the banks of the Irfon, near where", "He fell on the banks of the Irfon, near where"),
    ("Ym mis Rhagfyr 1282 daeth i’r de i Fuellt, ac ar 11 Rhagfyr syrthiodd ar lan Afon Irfon,", "Syrthiodd ar lan Afon Irfon,"),
    ("## The Summer of 1282", "## The war of 1282"),
    ("## Haf 1282", "## Rhyfel 1282"),
    ("In November 1282 Archbishop Peckham offered to make peace, and Llywelyn was offered an estate in England if he would give up Wales. He refused", "The archbishop had come forward in November to make peace, and the estate was offered to Llywelyn if he would give up Wales. He refused"),
    ("Ym mis Tachwedd 1282 cynigiodd yr Archesgob Peckham wneud heddwch, a chynigiwyd ystad yn Lloegr i Lywelyn pe ildiai Gymru.", "Ym mis Tachwedd y cynigiodd yr archesgob wneud heddwch, a chynigiwyd y stad i Lywelyn pe ildiai Gymru."),
    ("The place where he fell, on 11 December 1282, is also called", "The place where Llywelyn fell is also called"),
    ("Gelwir y fan lle syrthiodd, ar 11 Rhagfyr 1282, hefyd yn", "Gelwir y fan lle syrthiodd Llywelyn hefyd yn"),
    ("The spot was first marked by an obelisk in 1902. In 1956 the present memorial was raised, a rough block of granite", "The present memorial is a rough block of granite"),
    ("Nodwyd y fan gyntaf gan golofn yn 1902. Yn 1956 codwyd y gofeb bresennol, bloc garw", "Bloc garw"),
    ("Sir Gaernarfon, sir Llywelyn ei hun, ar dwmpath isel.", "Sir Gaernarfon, sir Llywelyn ei hun, ar dwmpath isel yw’r gofeb bresennol."),
    ("The stones of the first memorial are built into its approach, and its engraved stones say", "Its engraved stones say"),
    ("Mae cerrig y gofeb gyntaf wedi’u gosod yn y ffordd ati, ac mae ei meini arysgrifedig", "Mae ei meini arysgrifedig"),
]

JOIN["event:Victory at Cadfan"] = (25, [(None, [0, 1]), (4, [4, 10, 11, 12]), (5, [5, 13, 6, 14]), (15, [7, 15, 8, 2]), (16, [3, 16, 17, 9]),
                                        (20, [20, 21, 22]), (18, [18, 19]), (24, [23, 24])])
MOVE["event:Victory at Cadfan"] = [
    ("!! place-dinefwr", "after", "Dinefwr stands on a high wooded ridge"),
    ("Lloyd judged that no such disaster", "after", "The chronicle says the barons and noble knights"),
    ("Later in 1257 Henry III led an army", "after", "Then Llywelyn turned north to meet the king"),
]
FIX["event:Victory at Cadfan"] = [
    ("## The two Maredudds", "## The two Maredudds and the Tywi valley"),
    ("## Y ddau Faredudd", "## Y ddau Faredudd a Dyffryn Tywi"),
    ("Against them came an English-led army", "Against the two princes came an English-led army"),
    ("Yn eu herbyn daeth byddin o farchogion", "Yn erbyn y ddau dywysog daeth byddin o farchogion"),
    ("In Whitsun week the army went up the Tywi towards Dinefwr. Rhys Fychan went into the castle, but the garrison seized him.[[cite:g05-brut]]", ""),
    ("Yn wythnos y Sulgwyn aeth y fyddin i fyny’r Tywi tua Dinefwr. Aeth Rhys Fychan i mewn i’r castell, ond daliodd y garsiwn ef.[[cite:g05-brut]]", ""),
    ("When the army reached Dinefwr, it found the hills", "In Whitsun week the army went up the Tywi towards Dinefwr.[[cite:g05-brut]] When it came there, it found the hills"),
    ("Pan gyrhaeddodd y fyddin Ddinefwr, cafodd fod y bryniau o’i chwmpas", "Yn wythnos y Sulgwyn aeth y fyddin i fyny’r Tywi tua Dinefwr.[[cite:g05-brut]] Pan ddaeth yno, cafodd fod y bryniau o’i chwmpas"),
    ("into the shelter of Dinefwr. Now", "into the shelter of Dinefwr; the Brut says that when he went into the castle the garrison seized him.[[cite:g05-brut]] Now"),
    ("i gysgod Dinefwr. Bellach", "i gysgod Dinefwr; dywed y Brut i’r garsiwn ei ddal pan aeth i mewn i’r castell.[[cite:g05-brut]] Bellach"),
    # the battle
    ("## Where the Rivers Meet", "## Coed Llathen and Cymerau"),
    ("## Lle Cyferfydd yr Afonydd", "## Coed Llathen a Chymerau"),
    ("and their palfreys, and the Welsh, says the chronicle, were gladdened.", "and their palfreys, “and the Welsh on account of this were gladdened”, says the chronicle.[[cite:g07-brut-1257,g07-coflein-llathen]]"),
    ("About midday, at Cymerau, the Welsh, ‘with", "The Welsh, ‘with"),
    ("Tua chanol dydd, yng Nghymerau, rhuthrodd y Cymry,", "Rhuthrodd y Cymry,"),
    (" The Brut says that more than two thousand of the army were slain.[[cite:g05-brut]] The English", " The barons and noble knights were taken, the chronicle says, and more than two thousand of the army were slain.[[cite:g07-brut-1257,g05-brut]] The English"),
    (" Dywed y Brut i dros ddwy fil o’r fyddin gael eu lladd.[[cite:g05-brut]]", " Yn ôl y cronicl daliwyd y barwniaid a’r marchogion bonheddig, a lladdwyd dros ddwy fil o’r fyddin.[[cite:g07-brut-1257,g05-brut]]"),
    ("The chronicle says the barons and noble knights were taken, and more than two thousand of the army were slain. At Coed Llathen the English lost all their food and packhorses, “and the Welsh on account of this were gladdened”.[[cite:g07-brut-1257,g07-coflein-llathen]]", ""),
    ("Yn ôl y cronicl daliwyd y barwniaid a’r marchogion bonheddig, a lladdwyd dros ddwy fil o’r fyddin. Yng Nghoed Llathen collodd y Saeson eu holl fwyd a’u pynfeirch, a llawenhaodd y Cymry o’r herwydd.[[cite:g07-brut-1257,g07-coflein-llathen]]", ""),
    ("ac fe lawenhaodd y Cymry, medd y cronicl.", "a llawenhaodd y Cymry o’r herwydd, medd y cronicl.[[cite:g07-brut-1257,g07-coflein-llathen]]"),
    # the summer
    ("After the victory the princes marched into Dyfed and destroyed the castles of Llansteffan, Arberth and Maenclochog, and more besides.[[cite:g07-brut-1257]]", ""),
    ("Wedi’r fuddugoliaeth aeth y tywysogion i Ddyfed a dinistrio cestyll Llansteffan, Arberth a Maenclochog, a rhagor.[[cite:g07-brut-1257]]", ""),
    ("The castles of Laugharne, Llansteffan and Narberth were taken by storm.[[cite:g4b-lloyd-1257]]", "They marched into Dyfed, and the castles of Laugharne, Llansteffan and Narberth were taken by storm.[[cite:g4b-lloyd-1257]] Llansteffan and Narberth they destroyed, with Maenclochog and more besides.[[cite:g07-brut-1257]]"),
    ("Cipiwyd cestyll Talacharn, Llansteffan ac Arberth drwy ymosod.[[cite:g4b-lloyd-1257]]", "Aethant i Ddyfed, a chipiwyd cestyll Talacharn, Llansteffan ac Arberth drwy ymosod.[[cite:g4b-lloyd-1257]] Dinistriwyd Llansteffan ac Arberth, a Maenclochog a rhagor gyda hwy.[[cite:g07-brut-1257]]"),
    ("That rising did not stop when the king went home. A short truce", "The rising of the Cymry had not stopped when the king went home in 1257. A short truce"),
    ("Ni pheidiodd y codiad hwnnw pan aeth y brenin adref. Cariodd", "Ni pheidiasai codiad y Cymry pan aeth y brenin adref yn 1257. Cariodd"),
    ("through the winter of 1257, and Henry III", "through the winter, and Henry III"),
    ("drwy aeaf 1257, ac roedd", "drwy’r gaeaf, ac roedd"),
]

# the reader's mends (31 Dec 2026)
MOVE["person:thomas-pennant"] += [("!! place-maenachwyfan", "after", "In the history of his own parishes")]
MOVE["legend:branwen"] += [("!! place-aberffraw", "after", "The wedding feast of Branwen")]
FIX["event:Radio Cymru"] += [
    ("The presenter of that first Helo Bobol! was Hywel Gwynfryn.[[cite:g16-bbc-rc30]] Forty years later, on the station’s birthday in 2017, he came back to share in the celebrations, and Gwyn Llewelyn returned to read the news once more.[[cite:g16-rt-rc40]]",
     "On the same birthday, in 2017, Hywel Gwynfryn, the presenter of that first Helo Bobol!, came back to share in the celebrations, and Gwyn Llewelyn returned to read the news once more.[[cite:g16-bbc-rc30,g16-rt-rc40]]"),
    ("Cyflwynydd yr Helo Bobol! cyntaf hwnnw oedd Hywel Gwynfryn.[[cite:g16-bbc-rc30]] Ddeugain mlynedd yn ddiweddarach, ar ben-blwydd yr orsaf yn 2017, daeth yn ôl i ymuno yn y dathlu, a dychwelodd Gwyn Llewelyn i ddarllen y newyddion unwaith eto.[[cite:g16-rt-rc40]]",
     "Ar yr un pen-blwydd, yn 2017, daeth Hywel Gwynfryn, cyflwynydd yr Helo Bobol! cyntaf hwnnw, yn ôl i ymuno yn y dathlu, a dychwelodd Gwyn Llewelyn i ddarllen y newyddion unwaith eto.[[cite:g16-bbc-rc30,g16-rt-rc40]]"),
    ("Looking back over those forty years, he said the", "Looking back over those forty years, Hywel said the"),
    ("dros y deugain mlynedd hynny, dywedodd nad oedd", "dros y deugain mlynedd hynny, dywedodd Hywel nad oedd"),
]
FIX["person:thomas-pennant"] += [
    ("When Downing came to him, he found", "When Downing came to Thomas, he found"),
    ("Pan ddaeth Downing iddo, cafodd", "Pan ddaeth Downing i Thomas, cafodd"),
]
FIX["legend:gwenffrewi"] += [
    ("at Gwytherin, by her first grave, and shows", "at Gwytherin, the place of her first grave, and shows"),
]
FIX["event:Richard Gwyn executed"] += [
    ("first to Oxford, for a short stay at nineteen or twenty, and then", "first to Oxford, for a short stay, at nineteen or twenty by other accounts, and then"),
    ("i Rydychen, am arhosiad byr yn bedair ar bymtheg neu’n ugain oed, ac yna", "i Rydychen, am arhosiad byr, yn bedair ar bymtheg neu’n ugain oed yn ôl hanesion eraill, ac yna"),
    ("The first carol closes with a signature in verse", "That first carol itself closes with a signature in verse"),
    ("Mae’r garol gyntaf yn cloi â llofnod", "Mae’r garol gyntaf honno ei hun yn cloi â llofnod"),
]
FIX["place:cilmeri"] += [
    ("his body was buried by the Cistercians of Cwm Hir, an order he held dear.", "his body was buried in the abbey of Cwm Hir by the Cistercians there, an order he held dear."),
    ("a chladdwyd ei gorff gan Sistersiaid Cwm Hir, urdd", "a chladdwyd ei gorff yn abaty Cwm Hir gan y Sistersiaid yno, urdd"),
    ("Lloyd writes that, once some scruples of the churchmen had been set at rest, the prince’s body was buried in the abbey of Cwm Hir.", "Lloyd writes that he was laid there once some scruples of the churchmen had been set at rest."),
    ("Adrodda Lloyd i gorff y tywysog, wedi tawelu rhai amheuon gan wŷr yr eglwys, gael ei gladdu yn abaty Cwm Hir.", "Adrodda Lloyd iddo gael ei gladdu yno wedi tawelu rhai amheuon gan wŷr yr eglwys."),
]
FIX["event:Victory at Cadfan"] += [
    ("Against such a land the king could do little. When he went home,", "When the king went home,"),
    ("Yn erbyn y fath wlad ni allai’r brenin wneud fawr ddim. Pan aeth adref,", "Pan aeth y brenin adref,"),
    ("Later in 1257 Henry III led an army himself", "Against such a land the king could do little. Later in 1257 Henry III led an army himself"),
    ("Yn ddiweddarach yn 1257 arweiniodd Harri III", "Yn erbyn y fath wlad ni allai’r brenin wneud fawr ddim. Yn ddiweddarach yn 1257 arweiniodd Harri III"),
]
