"""Five-minute top-ups, batch b6b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_c("f6b-irishtimes-13", ("Irish Times", "Irish Times"),
   "Gatland hopes Ospreys prove to be a lucky 13 (30 January 2008)",
   ("The Irish Times", "The Irish Times"),
   ("Warren Gatland named 13 Ospreys in his starting line-up for Twickenham, the most from one club ever chosen for "
    "Wales; the old record was set in 1948, when Wales took 10 Cardiff players to Twickenham; the others were the "
    "Llanelli wing Mark Jones and the Cardiff flanker Martyn Williams; Gatland: ‘The side for Twickenham is not about "
    "where players are based but form’; Shaun Edwards gave special defence sessions to Shane Williams, the smallest "
    "player in the side; Gatland was the fifth Wales coach to start a Six Nations in seven seasons; the Ospreys were "
    "the only Welsh team to use the blitz defence favoured by Edwards.",
    "Enwodd Warren Gatland 13 o chwaraewyr y Gweilch yn ei dîm cychwynnol ar gyfer Twickenham, y nifer mwyaf o un "
    "clwb a ddewiswyd erioed i Gymru; gosodwyd yr hen record yn 1948, pan aeth Cymru â 10 o chwaraewyr Caerdydd i "
    "Twickenham; y ddau arall oedd asgellwr Llanelli Mark Jones a blaenasgellwr Caerdydd Martyn Williams; dywedodd "
    "Gatland mai hwyl y chwaraewyr, nid eu clwb, oedd yn cyfrif; rhoddodd Shaun Edwards sesiynau amddiffyn arbennig i "
    "Shane Williams, y chwaraewr lleiaf yn y tîm; Gatland oedd y pumed hyfforddwr Cymru i ddechrau’r Chwe Gwlad mewn "
    "saith tymor; y Gweilch oedd yr unig dîm yng Nghymru a ddefnyddiai’r amddiffyn rhuthro a ffafriai Edwards."),
   "https://www.irishtimes.com/sport/gatland-hopes-ospreys-prove-to-be-a-lucky-13-1.933373")

_c("f6b-wru-slams", ("WRU", "Undeb Rygbi Cymru"),
   "Wales Grand Slam history",
   ("Welsh Rugby Union", "Undeb Rygbi Cymru"),
   ("1908: England 28–18, Scotland 6–5, France 36–4, Ireland 11–5 in Belfast, with a different captain in each "
    "match, unique in Welsh history; Reggie Gibbs scored four tries against France, and late tries from Gibbs and "
    "Johnnie Williams won in Belfast; further Grand Slams in 1909 and 1911, in 1950 and 1952 (captain J. A. "
    "Gwilliam), 1971 (S. J. Dawes), 1976 (T. M. Davies) and 1978 (P. Bennett), when Wales came back from 7–0 down "
    "to beat France 16–7 and Bennett and Gareth Edwards retired from international rugby.",
    "1908: Lloegr 28–18, yr Alban 6–5, Ffrainc 36–4, Iwerddon 11–5 ym Melffast, gyda chapten gwahanol ym mhob gêm, "
    "peth unigryw yn hanes Cymru; sgoriodd Reggie Gibbs bedwar cais yn erbyn Ffrainc, ac enillodd ceisiau hwyr gan "
    "Gibbs a Johnnie Williams ym Melffast; Campau Llawn eraill yn 1909 a 1911, 1950 a 1952 (capten J. A. Gwilliam), "
    "1971 (S. J. Dawes), 1976 (T. M. Davies) a 1978 (P. Bennett), pan ddaeth Cymru yn ôl o 7–0 i guro Ffrainc 16–7 "
    "ac yr ymddeolodd Bennett a Gareth Edwards o rygbi rhyngwladol."),
   "https://www.wru.wales/2005/03/wales-grand-slam-history")

_c("f6b-officialcharts-2021", ("Official Charts", "Official Charts"),
   "Tom Jones scores record-breaking Number 1 album with Surrounded By Time",
   ("Official Charts Company", "Official Charts Company"),
   ("Surrounded By Time debuted at Number 1 on the Official Albums Chart; at 80 years and 10 months Tom Jones became "
    "the oldest male to claim a Number 1 album and the oldest artist to do so with an album of new material, "
    "overtaking Bob Dylan, who topped the chart at 79; it was his fourth Number 1 album and his first since Reload "
    "(1999); he was the first Welsh soloist to top the chart in nine years.",
    "Aeth Surrounded By Time yn syth i Rif 1 yn y Siart Albymau Swyddogol; yn 80 oed a 10 mis daeth Tom Jones y dyn "
    "hynaf i gael albwm Rhif 1 a’r artist hynaf i wneud hynny ag albwm o ddeunydd newydd, gan basio Bob Dylan, a oedd "
    "yn 79; hwn oedd ei bedwerydd albwm Rhif 1 a’r cyntaf ers Reload (1999); ef oedd yr unawdydd cyntaf o Gymru ar "
    "frig y siart ers naw mlynedd."),
   "https://www.officialcharts.com/chart-news/tom-jones-scores-record-breaking-number-1-album-with-surrounded-by-time-i-am-forever-grateful-__33043/")

_c("f6b-udiscover-2021", ("uDiscover Music", "uDiscover Music"),
   "Tom Jones, 80, breaks chart record with UK No.1 ‘Surrounded By Time’",
   ("uDiscover Music", "uDiscover Music"),
   ("The album, co-produced by Ethan Johns, topped the chart dated 30 April 2021; it was his fourth UK No.1 album, "
    "spanning 53 years, after Delilah (1968), 20 Greatest Hits (1975) and Reload (1999); Jones: ‘I am thrilled "  # feelings-ok (quotation)
    "beyond words with the reception for Surrounded By Time’, and it was wonderful to be allowed to be ‘musically "
    "expressive at my time of life’.",
    "Cyd-gynhyrchwyd yr albwm gan Ethan Johns, ac roedd ar frig siart 30 Ebrill 2021; hwn oedd ei bedwerydd albwm "
    "Rhif 1 ym Mhrydain, ar draws 53 o flynyddoedd, ar ôl Delilah (1968), 20 Greatest Hits (1975) a Reload (1999); "
    "dywedodd ei fod wrth ei fodd y tu hwnt i eiriau, a’i bod yn hyfryd cael bod yn fynegiannol yn gerddorol yr adeg "
    "hon o’i fywyd."),
   "https://www.udiscovermusic.com/news/tom-jones-uk-no-1-surrounded-by-time")

_c("f6b-cadw-hafod", ("Cadw", "Cadw"),
   "Hafod and the Lower Swansea Valley: Understanding Urban Character",
   ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
   ("The last ore was smelted in 1924, when the Hafod and Morfa works were amalgamated; later under ICI and from 1957 "
    "Yorkshire Imperial Metals, they worked until 1980; surviving on the Hafod site are the rebuilt river quay of "
    "1810, the canal wall with blocked dock entrances of 1810 and 1820, the Vivian engine house of 1860, the "
    "Musgrave engine house of about 1910 with its rope drive and a set of rolls, and a tramroad pier and abutment of "
    "copper slag, probably the best surviving examples of slag used in building; at Morfa the rolling mill of about "
    "1840, the power house and laboratory, and the bascule bridge of 1909 that carried waste to the tips. Trevivian "
    "was begun around 1837 by the Vivians on a grid of streets; its houses were two-up two-down or had a parlour, "
    "kitchen and passage below and three rooms above; 94 houses in 1861, when about 59 per cent of its people worked "
    "in the copperworks; the Vivians built a large school in 1847–48 for boys, girls and infants, with teachers’ "
    "houses, and paid much of the cost of St John’s church, 1878–80.",
    "Toddwyd y mwyn olaf yn 1924, pan unwyd gweithfeydd yr Hafod a Morfa; yn ddiweddarach dan ICI ac o 1957 dan "
    "Yorkshire Imperial Metals, buont yn gweithio tan 1980; ar safle’r Hafod erys cei’r afon o 1810, wal y gamlas â "
    "mynedfeydd dociau o 1810 a 1820, tŷ injan Vivian o 1860, tŷ injan Musgrave o tua 1910 â’i yriant rhaff a set o "
    "roliau, a philer tramffordd ac ateg o slag copr; ym Morfa y felin rolio o tua 1840, y pwerdy a’r labordy, a "
    "phont godi 1909. Dechreuwyd Trevivian tua 1837 gan y Vivians ar grid o strydoedd; 94 o dai yn 1861, pan weithiai "
    "tua 59 y cant o’r bobl yn y gweithfeydd copr; codwyd ysgol fawr yn 1847–48 a thalodd y Vivians ran fawr o gost "
    "eglwys Sant Ioan, 1878–80."),
   "https://cadw.gov.wales/sites/default/files/2019-05/Hafod%20and%20the%20Lower%20Swansea%20Valley-%20Understanding%20Urban%20Character_0.pdf")


# ---------------------------------------------------------------- Llanddowror
ADD["place:llanddowror"] = dict(
    en=[
        "## The church of the water-men",
        "The village where Griffith Jones trained his teachers had been holy ground since the age of the saints, and "
        "its name still tells why.[[cite:t3b-lbs-dyfrwyr]]",
        "The Life of Teilo, kept in the Book of Llandaf, records that the saint found the seven sons of Cynwayw of "
        "Deugleddyf half alive in the river Taf. He baptised them, brought them up and set them on his estate of "
        "Llandeilo, which came to be called Llanddowror, the church of the water-men, because the brothers lived on "
        "fish.[[cite:t3b-teilo-dyfrwyr]]",
        "Each day God sent them seven fish on a rock in the Taf called Llech Meneich, the Monks’ Stone, and when "
        "Teilo came to visit them they found eight. In time the brothers went on to Mathry, where they were "
        "remembered as the Seven Saints of Mathry.[[cite:t3b-teilo-dyfrwyr]]",
        "In the Book of Llandaf the full name is Lannteliau Lanndibrguir, which in modern Welsh would be Llandeilo "
        "Llanddyfrwyr, and Llanddowror is the second name worn smooth by time. Dyfrwr, the water-man, was also a "
        "name of Saint David himself, Dewi Ddyfrwr.[[cite:t3b-lbs-dyfrwyr]]",
        "## The preacher of the mountains",
        "Teilo’s old church was given a new kind of fame by its eighteenth-century rector. Before he came to "
        "Llanddowror, Griffith Jones had been curate of Penbryn, Penrieth and Laugharne, where he was also master of "
        "an S.P.C.K. school, and he preached on weekdays in churches and churchyards, and sometimes on the mountains "
        "to hundreds.[[cite:pv-gjones-dwb]]",
        "In 1713 he was a candidate for the post of schoolmaster and missionary at Tranquebar in India, but he turned "
        "it down and stayed in Wales.[[cite:pv-gjones-dwb]] In 1718, two years after coming to Llanddowror, he "
        "toured Wales, England and Scotland, preaching with his patron, Sir John Philipps.[[cite:pv-gjones-dwb]]",
        "His preaching changed lives. About 1735 a young curate from Cardiganshire, Daniel Rowland, was deeply "
        "stirred under his ministry, and Rowland went on to make Llangeitho the centre of the Methodist revival in "
        "Wales, where thousands came to hear him.[[cite:ag-dwb-rowland,g36-bbc-hymnwriters]]",
        "For this Griffith Jones is remembered as a forerunner of the revival, and William Williams Pantycelyn, who "
        "wrote nearly a thousand hymns, wrote an elegy for him.[[cite:g61-bbc-gjones,g12-bbc-pantycelyn]]",
        "## A school the world came to see",
        "The schools that went out from Llanddowror were soon known far beyond Wales. In 1764, three years after "
        "Griffith Jones’s death, Catherine II of Russia had a report made on them.[[cite:g61-bbc-gjones]]",
        "Their method was simple and cheap: a teacher trained at Llanddowror went to a parish for about three "
        "months, taught whoever came, by day or in the evening, and moved on, leaving behind people who could "
        "read.[[cite:g12-bbc-circulating,pv-gjones-dwb]]",
        "The work left its mark on the whole nation. As one account of his life puts it, Griffith Jones, ‘arguably "
        "more than anyone else, helped to make Wales into a literate and literary nation’, and his schools made a "
        "people for whom education mattered, ‘a stance that has never left the Welsh "
        "people’.[[cite:g12-bbc-circulating,g61-bbc-gjones]]",
        "So the small village by the Taf, once the home of seven brothers who lived by the river, became the place "
        "from which a whole people learned to read, and it is fitting that the man who began it all lies in Teilo’s "
        "church.[[cite:g36-dwb-gjones]]",
    ],
    cy=[
        "## Llan y dyfrwyr",
        "Roedd y pentref lle hyfforddodd Griffith Jones ei athrawon yn dir sanctaidd ers oes y saint, ac mae ei enw’n "
        "dal i ddweud pam.[[cite:t3b-lbs-dyfrwyr]]",
        "Mae Buchedd Teilo, a gedwir yn Llyfr Llandaf, yn adrodd i’r sant gael saith mab Cynwayw o Ddaugleddau yn "
        "hanner byw yn afon Taf. Bedyddiodd hwy, a’u magu, a’u gosod ar ei ystad yn Llandeilo, a ddaeth i’w galw’n "
        "Llanddowror, llan y dyfrwyr, am fod y brodyr yn byw ar bysgod.[[cite:t3b-teilo-dyfrwyr]]",
        "Bob dydd anfonai Duw saith pysgodyn iddynt ar graig yn afon Taf o’r enw Llech Meneich, Carreg y Mynaich, a "
        "phan ddaeth Teilo i ymweld â hwy cawsant wyth. Ymhen amser aeth y brodyr ymlaen i Fathri, lle y’u cofid fel "
        "Saith Sant Mathri.[[cite:t3b-teilo-dyfrwyr]]",
        "Yn Llyfr Llandaf yr enw llawn yw Lannteliau Lanndibrguir, sef Llandeilo Llanddyfrwyr yn Gymraeg heddiw, a "
        "Llanddowror yw’r ail enw wedi ei lyfnhau gan amser. Roedd Dyfrwr, gŵr y dŵr, hefyd yn enw ar Ddewi Sant ei "
        "hun, Dewi Ddyfrwr.[[cite:t3b-lbs-dyfrwyr]]",
        "## Pregethwr y mynyddoedd",
        "Rhoddodd rheithor y ddeunawfed ganrif fath newydd o enwogrwydd i hen eglwys Teilo. Cyn dod i Landdowror bu "
        "Griffith Jones yn gurad Penbryn, Penrhydd a Thalacharn, lle’r oedd hefyd yn feistr ar ysgol yr S.P.C.K., a "
        "phregethai ar ddyddiau gwaith mewn eglwysi a mynwentydd, ac weithiau ar y mynyddoedd i "
        "gannoedd.[[cite:pv-gjones-dwb]]",
        "Yn 1713 bu’n ymgeisydd am swydd ysgolfeistr a chenhadwr yn Tranquebar yn India, ond gwrthododd hi ac aros "
        "yng Nghymru.[[cite:pv-gjones-dwb]] Yn 1718, ddwy flynedd ar ôl dod i Landdowror, teithiodd trwy Gymru, "
        "Lloegr a’r Alban yn pregethu gyda’i noddwr, Syr John Philipps.[[cite:pv-gjones-dwb]]",
        "Newidiodd ei bregethu fywydau. Tua 1735 cafodd curad ifanc o Geredigion, Daniel Rowland, ei gyffroi’n ddwfn "
        "dan ei weinidogaeth, ac aeth Rowland ymlaen i wneud Llangeitho yn ganolfan y diwygiad Methodistaidd yng "
        "Nghymru, lle deuai miloedd i’w glywed.[[cite:ag-dwb-rowland,g36-bbc-hymnwriters]]",
        "Am hynny cofir Griffith Jones fel rhagredegydd y diwygiad, ac ysgrifennodd William Williams Pantycelyn, "
        "awdur bron i fil o emynau, farwnad iddo.[[cite:g61-bbc-gjones,g12-bbc-pantycelyn]]",
        "## Ysgol y daeth y byd i’w gweld",
        "Buan y daeth yr ysgolion a aeth allan o Landdowror yn hysbys ymhell y tu hwnt i Gymru. Yn 1764, dair "
        "blynedd ar ôl marw Griffith Jones, comisiynodd Catrin II, ymerodres Rwsia, adroddiad "
        "arnynt.[[cite:g61-bbc-gjones]]",
        "Roedd eu dull yn syml a rhad: âi athro a hyfforddwyd yn Llanddowror i blwyf am tua thri mis, dysgu pwy "
        "bynnag a ddeuai, liw dydd neu gyda’r nos, a symud ymlaen, gan adael ar ei ôl bobl a allai "
        "ddarllen.[[cite:g12-bbc-circulating,pv-gjones-dwb]]",
        "Gadawodd y gwaith ei ôl ar y genedl gyfan. Fel y dywed un hanes am ei fywyd, gwnaeth Griffith Jones, ‘yn "
        "fwy na neb arall efallai’, Gymru yn genedl lythrennog a llenyddol, a chreodd ei ysgolion bobl yr oedd "
        "addysg yn bwysig iddynt, ‘safbwynt na adawodd bobl Cymru erioed’.[[cite:g12-bbc-circulating,g61-bbc-gjones]]",
        "Felly daeth y pentref bach ar lan Taf, cartref saith brawd a fu’n byw ar yr afon gynt, yn fan y dysgodd "
        "cenedl gyfan ddarllen ohono, ac mae’n addas fod y gŵr a ddechreuodd y cyfan yn gorwedd yn eglwys "
        "Teilo.[[cite:g36-dwb-gjones]]",
    ],
)


# ---------------------------------------------------------------- Riothamus
ADD["event:Riothamus, king of the Britons, crosses to Gaul"] = dict(
    en=[
        "## The high king",
        "The man who led the Britons into Gaul is known to history by a single word, and that word may tell more "
        "than any chronicle. Jordanes calls him Riotimus, and Sidonius wrote to him as "
        "Riothamus.[[cite:jordanes-mierow,g38-sidonius-3-9]]",
        "The historian Geoffrey Ashe, and at the same time the French historian Fleuriot, came to see that "
        "Riothamus is not a name at all but a title: the Latin form of a British word, Rigotamus, meaning the "
        "supreme king, the high king.[[cite:g65-ashe-riothamus]]",
        "Brittany, too, remembers the princes of the Britons. In the Lives of its saints a Riatham son of Deroch is "
        "named among the princes of Domnonée, and his father bears the same name as the father of "
        "Riwal.[[cite:g65-wcd-riothamus,g28-bg-fracan]]",
        "## Betrayed in Gaul",
        "The Britons did not fail for want of courage. A Roman official had betrayed them before they ever "
        "fought.[[cite:g65-wiseman-riothamus]]",
        "In 469 Arvandus, the praetorian prefect of Gaul, was accused of treason. Sidonius records that he had urged "
        "Euric to attack ‘the Britons situated beyond the Loire’, and he was found guilty of "
        "it.[[cite:g65-wcd-riothamus,g65-wiseman-riothamus]]",
        "So when Riothamus marched into Berry to wait for the Roman army, the enemy knew where to find him. While "
        "the Britons waited for their allies, Euric fell on them with a great army.[[cite:g65-wiseman-riothamus]]",
        "Riothamus had reached Bourges and stayed there for some time, long enough for Sidonius to write letters to "
        "him.[[cite:g65-wcd-riothamus]] One of them survives. In it Sidonius asks the king to hear fairly the case "
        "of the humble man who carried the letter.[[cite:g38-sidonius-3-9]]",
        "## Britain over the sea",
        "Whether Riothamus sailed from the island of Britain or from Armorica is still argued. His ships, coming ‘by "
        "way of the Ocean’, made some, such as the historian Gibbon, take him for a king of the island, while the "
        "letter of Arvandus placed his Britons north of the Loire.[[cite:g65-wcd-riothamus,g65-wiseman-riothamus]]",
        "Either way, he belonged to one people on both sides of the sea. Eight years before his crossing, "
        "Mansuetus, ‘bishop of the Britons’, had signed the acts of the Council of Tours, which is taken as proof "
        "that the Britons’ settlement in Armorica was well under way by then.[[cite:g38-wiseman-tours]]",
        "The Britons gave their new land the name Litavia, which in Welsh is still Llydaw. Places with names "
        "beginning ‘Bret-’ and churches of the saints of Britain are found right across "
        "Armorica.[[cite:g38-wiseman-tours]]",
        "After Déols Riothamus passes out of the record, but his countrymen stayed in "
        "Armorica.[[cite:g65-wcd-riothamus]] The high king who crossed the sea for Rome was one of the first kings "
        "of the Britons in Gaul whose names are known, and the Britons of Armorica stayed free under their own kings "
        "for generations after him.[[cite:g28-bg-cadfan]]",
    ],
    cy=[
        "## Yr uchel frenin",
        "Mae’r gŵr a arweiniodd y Brythoniaid i Gâl yn hysbys i hanes trwy un gair yn unig, ac efallai fod y gair "
        "hwnnw’n dweud mwy nag unrhyw gronicl. Riotimus yw ei enw gan Jordanes, ac fel Riothamus yr ysgrifennodd "
        "Sidonius ato.[[cite:jordanes-mierow,g38-sidonius-3-9]]",
        "Daeth yr hanesydd Geoffrey Ashe, ac ar yr un pryd yr hanesydd Ffrengig Fleuriot, i weld nad enw o gwbl yw "
        "Riothamus ond teitl: ffurf Ladin ar air Brythoneg, Rigotamus, sy’n golygu’r brenin pennaf, yr uchel "
        "frenin.[[cite:g65-ashe-riothamus]]",
        "Mae Llydaw hefyd yn cofio tywysogion y Brythoniaid. Ym Mucheddau ei saint enwir Riatham fab Deroch ymhlith "
        "tywysogion Domnonée, ac mae enw ei dad yr un fath ag enw tad Riwal.[[cite:g65-wcd-riothamus,g28-bg-fracan]]",
        "## Brad yng Ngâl",
        "Nid o ddiffyg dewrder y methodd y Brythoniaid. Roedd swyddog Rhufeinig wedi eu bradychu cyn iddynt erioed "
        "ymladd.[[cite:g65-wiseman-riothamus]]",
        "Yn 469 cyhuddwyd Arvandus, rhaglaw praetoraidd Gâl, o deyrnfradwriaeth. Mae Sidonius yn cofnodi iddo annog "
        "Euric i ymosod ar ‘y Brythoniaid sydd y tu hwnt i’r Loire’, a chafwyd ef yn "
        "euog.[[cite:g65-wcd-riothamus,g65-wiseman-riothamus]]",
        "Felly pan aeth Riothamus i Berry i ddisgwyl byddin Rhufain, gwyddai’r gelyn ble i’w gael. Tra oedd y "
        "Brythoniaid yn aros am eu cynghreiriaid, disgynnodd Euric arnynt â byddin "
        "fawr.[[cite:g65-wiseman-riothamus]]",
        "Roedd Riothamus wedi cyrraedd Bourges ac wedi aros yno am beth amser, digon i Sidonius ysgrifennu llythyrau "
        "ato.[[cite:g65-wcd-riothamus]] Mae un ohonynt wedi goroesi. Ynddo mae Sidonius yn gofyn i’r brenin wrando’n "
        "deg ar achos y gŵr gostyngedig a gludai’r llythyr.[[cite:g38-sidonius-3-9]]",
        "## Prydain dros y môr",
        "Mae’n dal yn destun dadl ai o ynys Prydain ynteu o Armorica yr hwyliodd Riothamus. Gwnaeth ei longau, a "
        "ddaeth ‘ar hyd yr Eigion’, i rai, megis yr hanesydd Gibbon, ei gyfrif yn frenin ar yr ynys, tra bo llythyr "
        "Arvandus yn gosod ei Frythoniaid i’r gogledd o’r Loire.[[cite:g65-wcd-riothamus,g65-wiseman-riothamus]]",
        "Y naill ffordd neu’r llall, perthynai i un bobl ar ddwy lan y môr. Wyth mlynedd cyn iddo groesi, roedd "
        "Mansuetus, ‘esgob y Brythoniaid’, wedi llofnodi gweithredoedd Cyngor Tours, a chymerir hynny’n brawf fod "
        "gwladychu’r Brythoniaid yn Armorica ymhell ar y gweill erbyn hynny.[[cite:g38-wiseman-tours]]",
        "Rhoddodd y Brythoniaid yr enw Litavia ar eu gwlad newydd, a Llydaw yw hi o hyd yn Gymraeg. Ceir lleoedd ag "
        "enwau’n dechrau â ‘Bret-’ ac eglwysi i saint Prydain ar draws Armorica gyfan.[[cite:g38-wiseman-tours]]",
        "Ar ôl Déols mae Riothamus yn diflannu o’r cofnod, ond arhosodd ei gydwladwyr yn "
        "Armorica.[[cite:g65-wcd-riothamus]] Roedd yr uchel frenin a groesodd y môr dros Rufain yn un o’r "
        "brenhinoedd cyntaf o’r Brythoniaid yng Ngâl y gwyddys eu henwau, ac arhosodd Brythoniaid Armorica yn rhydd "
        "dan eu brenhinoedd eu hunain am genedlaethau ar ei ôl.[[cite:g28-bg-cadfan]]",
    ],
)


# ---------------------------------------------------------------- Thomas Williams of Llanidan
ADD["person:thomas-williams-llanidan"] = dict(
    en=[
        "## The Great Lode",
        "The copper age that Thomas Williams led had begun on the mountain itself, only a few years before he came "
        "into the story. By 1764 Sir Nicholas Bayly had almost given up hope of copper and had leased the eastern "
        "end of the mountain to Roe and Company of Macclesfield.[[cite:cx-pm-history]]",
        "One last search was begun in February 1768 under the mine captain Jonathan Roose, who split his men into "
        "crews and set each to dig close to a stream. On 2 March 1768 a local miner, Rowland Pugh, struck the Great "
        "Lode, and he was rewarded with a bottle of brandy, a yearly chairing and a cottage free of rent for "
        "life.[[cite:cx-pm-history,cu-roose]]",
        "By 1770 the vein ran into the land of Parys farm, half of it owned by the Revd Edward Hughes, and it is in "
        "the bitter legal fight that followed that Thomas Williams first comes into the "
        "story.[[cite:cx-pm-history]]",
        "In 1778 a London banker, John Dawes, took a lease of Bayly’s share and joined Hughes and Williams in the "
        "Parys Mine Company.[[cite:cu-parys-timeline]]",
        "## Breaking the smelters’ ring",
        "Owning the ore was not enough, for the smelters who bought it worked together as a ring to keep the price "
        "down. In 1782 and 1783 Thomas Williams broke their ring by building his own works, at Ravenhead in "
        "Lancashire and at Middle Bank and Upper Bank in Swansea.[[cite:cu-graces]]",
        "In 1785 he became the active partner in the Mona mine on the other half of the mountain, and the Cornish "
        "Metal Company agreed with him not to compete. When that company failed in 1787 he took over its running as "
        "well, and so held the copper of Cornwall as well as of Anglesey until his power waned in "
        "1792.[[cite:cu-graces]]",
        "Old Jonathan Roose stayed on at Parys for many years, supervising the great opencast under Thomas "
        "Williams, and his gravestone is in Amlwch parish church.[[cite:cu-roose]]",
        "## Copper for Nelson’s navy",
        "The greatest customer of all was the Royal Navy. From 1761 it had begun to sheath its ships in copper, but "
        "the iron bolts corroded where they met the copper and rotted the timbers.[[cite:cu-bolts]]",
        "Thomas Williams set Westwood to work on hardening copper bolts with grooved rollers and Collins on making "
        "them, and after trials from August 1783 the Admiralty ordered in 1784 that every new ship should use them, "
        "and that the iron bolts of old ships should be replaced.[[cite:cu-bolts]]",
        "Nelson’s Victory was one of the ships sheathed in copper, and the Parys ore that went to Swansea to be "
        "smelted was famous for sheathing the hulls of Nelson’s ships.[[cite:cu-bolts,cx-parys-coflein]]",
        "At Greenfield the Meadow Mill, built in 1788, made rollers for printing cloth and had the machinery that "
        "stamped the Parys Mine Company’s Druid tokens, his own pennies.[[cite:cx-greenfield-cadw]]",
        "## The Copper King’s people",
        "The family of the Copper King went on to serve Wales in other ways. Among his descendants was the painter "
        "Sir Kyffin Williams, born at Llangefni in 1918, who was proud that his roots lay deep in "
        "Anglesey.[[cite:pm-kyff-dwb]]",
        "And the mountain’s own people still remember it. The Copper Kingdom trust, whose museum stood for more "
        "than a decade at Amlwch Port, is planning a new visitor and learning centre on Parys Mountain itself, where "
        "mining goes back 4,000 years, so that the story of Twm Chwarae Teg can be told on the mountain where it "
        "began.[[cite:cu-copperkingdom]]",
    ],
    cy=[
        "## Y Wythïen Fawr",
        "Roedd yr oes gopr a arweiniodd Thomas Williams wedi dechrau ar y mynydd ei hun, ychydig flynyddoedd yn unig "
        "cyn iddo ddod i’r hanes. Erbyn 1764 roedd Syr Nicholas Bayly bron wedi rhoi’r gorau i obeithio am gopr, ac "
        "wedi prydlesu pen dwyreiniol y mynydd i Roe a’i Gwmni o Macclesfield.[[cite:cx-pm-history]]",
        "Dechreuwyd un chwiliad olaf ym mis Chwefror 1768 dan gapten y gwaith, Jonathan Roose, a rannodd ei ddynion "
        "yn griwiau a gosod pob un i gloddio’n agos at nant. Ar 2 Mawrth 1768 trawodd mwynwr lleol, Rowland Pugh, ar "
        "y Wythïen Fawr, a chafodd yn wobr botelaid o frandi, ei gadeirio bob blwyddyn a bwthyn yn ddi-rent am ei "
        "oes.[[cite:cx-pm-history,cu-roose]]",
        "Erbyn 1770 rhedai’r wythïen i dir fferm Parys, a hanner y fferm yn eiddo i’r Parchedig Edward Hughes, ac yn "
        "yr ymrafael chwerw yn y llys a ddilynodd y daw Thomas Williams i’r hanes gyntaf.[[cite:cx-pm-history]]",
        "Yn 1778 cymerodd bancer o Lundain, John Dawes, brydles ar gyfran Bayly ac ymuno â Hughes a Williams yng "
        "Nghwmni Mwyngloddio Parys.[[cite:cu-parys-timeline]]",
        "## Torri cylch y toddwyr",
        "Nid oedd perchen y mwyn yn ddigon, oherwydd cydweithiai’r toddwyr a’i prynai fel cylch i gadw’r pris i "
        "lawr. Yn 1782 a 1783 torrodd Thomas Williams eu cylch trwy godi ei weithfeydd ei hun, yn Ravenhead yn "
        "Swydd Gaerhirfryn ac yn Middle Bank ac Upper Bank yn Abertawe.[[cite:cu-graces]]",
        "Yn 1785 daeth yn bartner gweithredol yng ngwaith Mona ar hanner arall y mynydd, a chytunodd Cwmni Metel "
        "Cernyw ag ef i beidio â chystadlu. Pan fethodd y cwmni hwnnw yn 1787 cymerodd ei redeg yntau, ac felly "
        "daliodd gopr Cernyw yn ogystal â chopr Môn nes i’w rym wanhau yn 1792.[[cite:cu-graces]]",
        "Arhosodd yr hen Jonathan Roose ym Mharys am flynyddoedd lawer, yn goruchwylio’r gwaith agored mawr dan "
        "Thomas Williams, ac mae ei garreg fedd yn eglwys blwyf Amlwch.[[cite:cu-roose]]",
        "## Copr i lynges Nelson",
        "Y cwsmer mwyaf oll oedd y Llynges Frenhinol. O 1761 dechreuodd orchuddio ei llongau â chopr, ond rhydai’r "
        "bolltau haearn lle y cyffyrddent â’r copr, a phydru’r coed.[[cite:cu-bolts]]",
        "Gosododd Thomas Williams Westwood i weithio ar galedu bolltau copr â rholeri rhychog, a Collins i’w gwneud, "
        "ac ar ôl profion o Awst 1783 gorchmynnodd y Morlys yn 1784 fod pob llong newydd i’w defnyddio, a bod "
        "bolltau haearn yr hen longau i’w newid.[[cite:cu-bolts]]",
        "Roedd y Victory, llong Nelson, yn un o’r llongau a orchuddiwyd â chopr, ac roedd mwyn Parys a âi i Abertawe "
        "i’w doddi yn enwog am orchuddio cyrff llongau Nelson.[[cite:cu-bolts,cx-parys-coflein]]",
        "Yn Greenfield gwnâi’r Meadow Mill, a godwyd yn 1788, roleri i argraffu brethyn, ac ynddi roedd y peiriannau "
        "a fathai docynnau Derwydd Cwmni Mwyngloddio Parys, ei geiniogau ei hun.[[cite:cx-greenfield-cadw]]",
        "## Pobl Brenin y Copr",
        "Aeth teulu Brenin y Copr ymlaen i wasanaethu Cymru mewn ffyrdd eraill. Ymhlith ei ddisgynyddion roedd yr "
        "arlunydd Syr Kyffin Williams, a aned yn Llangefni yn 1918, ac a oedd yn falch fod ei wreiddiau’n ddwfn ym "
        "Môn.[[cite:pm-kyff-dwb]]",
        "Ac mae pobl y mynydd yn dal i’w gofio. Mae ymddiriedolaeth y Deyrnas Gopr, y bu ei hamgueddfa am fwy na "
        "degawd ym Mhorth Amlwch, yn cynllunio canolfan ymwelwyr a dysgu newydd ar Fynydd Parys ei hun, lle mae’r "
        "mwyngloddio’n mynd yn ôl 4,000 o flynyddoedd, fel y gellir adrodd hanes Twm Chwarae Teg ar y mynydd lle y "
        "dechreuodd.[[cite:cu-copperkingdom]]",
    ],
)


# ---------------------------------------------------------------- Grand Slam 2008
ADD["event:Grand Slam 2008"] = dict(
    en=[
        "## Thirteen Ospreys",
        "Gatland’s boldness showed from his very first team. For the opening game at Twickenham he named thirteen "
        "Ospreys in his starting line-up, the greatest number from one club ever picked for "
        "Wales.[[cite:f6b-irishtimes-13]]",
        "The old record had stood for sixty years, since 1948, when Wales took ten Cardiff players to Twickenham. "
        "Gatland explained it simply: ‘The side for Twickenham is not about where players are based but "
        "form.’[[cite:f6b-irishtimes-13]]",
        "Only two men in that fifteen came from other clubs: the Llanelli wing Mark Jones and the Cardiff flanker "
        "Martyn Williams. Shaun Edwards gave special defence sessions to Shane Williams, the smallest man in the "
        "side, to ready him for England’s physical game. The Ospreys fly-half James Hook said that the new coach’s training sessions brought a sharp focus.[[cite:f6b-irishtimes-13]]",
        "Gatland was the fifth Wales coach to start a Six Nations in seven seasons, and the Ospreys were the only "
        "Welsh team that had used the rush defence Edwards favoured.[[cite:f6b-irishtimes-13]]",
        "## A century of Grand Slams",
        "The win over France came a hundred years after the first Welsh Grand Slam. In 1908 Wales beat England "
        "28–18, Scotland 6–5, France 36–4 and Ireland 11–5 in Belfast, with a different captain in every match, "
        "something unique in Welsh history.[[cite:f6b-wru-slams]]",
        "Reggie Gibbs scored four tries against France that year, and in Belfast late tries from Gibbs and Johnnie "
        "Williams won the day.[[cite:f6b-wru-slams]]",
        "The great sides followed: in 1909 and 1911, in 1950 and 1952 under John Gwilliam, in 1971 under John "
        "Dawes, in 1976 under Mervyn Davies and in 1978 under Phil Bennett, when Wales came back from 7–0 down to "
        "beat France, and Bennett and Gareth Edwards bowed out of international rugby.[[cite:f6b-wru-slams]]",
        "After 1978 Wales waited twenty-seven years for another, until Mike Ruddock’s side won it in "
        "2005.[[cite:ta-05-nzherald]]",
        "## Gatland’s long reign",
        "The spring of 2008 began the longest and most successful time any coach of Wales has known. Gatland stayed "
        "for twelve years and won three Grand Slams, and he came back to lead Wales again in the 2023 Six Nations "
        "and World Cup.[[cite:g18-bbc-gatland-back]]",
        "His last Slam came in 2019, in his fiftieth and final Six Nations match, when Wales beat Ireland in Cardiff "
        "with an early try from Hadleigh Parkes and a conversion and six penalties from Gareth Anscombe, in a "
        "record-breaking run of fourteen Test wins.[[cite:g18-bbc-slam19]]",
        "It had all begun on a March day in 2008, with a team built on thirteen Ospreys, a new defence and a "
        "captain who said simply that they had defended superbly. Wales’s tenth Grand Slam came exactly a hundred "
        "years after the first.[[cite:tx-08-mg,f6b-wru-slams]]",
    ],
    cy=[
        "## Tri ar ddeg o Weilch",
        "Dangosodd Gatland ei hyfdra o’i dîm cyntaf un. Ar gyfer y gêm agoriadol yn Twickenham enwodd dri ar ddeg o "
        "chwaraewyr y Gweilch yn ei dîm cychwynnol, y nifer mwyaf o un clwb a ddewiswyd erioed i "
        "Gymru.[[cite:f6b-irishtimes-13]]",
        "Roedd yr hen record wedi sefyll am drigain mlynedd, ers 1948, pan aeth Cymru â deg o chwaraewyr Caerdydd i "
        "Twickenham. Esboniodd Gatland yn syml: ‘Nid lle mae’r chwaraewyr yn chwarae sy’n cyfrif i’r tîm ar gyfer "
        "Twickenham, ond eu hwyl ar y pryd.’[[cite:f6b-irishtimes-13]]",
        "Dim ond dau yn y pymtheg a ddaeth o glybiau eraill: asgellwr Llanelli, Mark Jones, a blaenasgellwr "
        "Caerdydd, Martyn Williams. Rhoddodd Shaun Edwards sesiynau amddiffyn arbennig i Shane Williams, y dyn "
        "lleiaf yn y tîm, i’w baratoi at chwarae corfforol Lloegr. Dywedodd maswr y Gweilch, James Hook, fod sesiynau ymarfer yr hyfforddwr newydd yn hogi’r meddwl.[[cite:f6b-irishtimes-13]]",
        "Gatland oedd y pumed hyfforddwr Cymru i ddechrau’r Chwe Gwlad mewn saith tymor, a’r Gweilch oedd yr unig "
        "dîm yng Nghymru a oedd wedi defnyddio’r amddiffyn rhuthro a ffafriai Edwards.[[cite:f6b-irishtimes-13]]",
        "## Canrif o Gampau Llawn",
        "Daeth y fuddugoliaeth dros Ffrainc gan mlynedd ar ôl Camp Lawn gyntaf Cymru. Yn 1908 curodd Cymru Loegr "
        "28–18, yr Alban 6–5, Ffrainc 36–4 ac Iwerddon 11–5 ym Melffast, gyda chapten gwahanol ym mhob gêm, peth "
        "unigryw yn hanes Cymru.[[cite:f6b-wru-slams]]",
        "Sgoriodd Reggie Gibbs bedwar cais yn erbyn Ffrainc y flwyddyn honno, ac ym Melffast ceisiau hwyr gan Gibbs "
        "a Johnnie Williams a enillodd y dydd.[[cite:f6b-wru-slams]]",
        "Dilynodd y timau mawr: yn 1909 a 1911, yn 1950 a 1952 dan John Gwilliam, yn 1971 dan John Dawes, yn 1976 "
        "dan Mervyn Davies ac yn 1978 dan Phil Bennett, pan ddaeth Cymru yn ôl o 7–0 ar ei hôl hi i guro Ffrainc, a "
        "Bennett a Gareth Edwards yn ffarwelio â rygbi rhyngwladol.[[cite:f6b-wru-slams]]",
        "Ar ôl 1978 bu Cymru’n aros saith mlynedd ar hugain am un arall, nes i dîm Mike Ruddock ei hennill yn "
        "2005.[[cite:ta-05-nzherald]]",
        "## Teyrnasiad hir Gatland",
        "Gwanwyn 2008 oedd dechrau’r cyfnod hwyaf a mwyaf llwyddiannus a gafodd unrhyw hyfforddwr ar Gymru. "
        "Arhosodd Gatland am ddeuddeng mlynedd ac ennill tair Camp Lawn, a daeth yn ôl i arwain Cymru eto yn y Chwe "
        "Gwlad a Chwpan y Byd 2023.[[cite:g18-bbc-gatland-back]]",
        "Daeth ei Gamp Lawn olaf yn 2019, yn ei hanner canfed gêm a’r olaf yn y Chwe Gwlad, pan gurodd Cymru "
        "Iwerddon yng Nghaerdydd gyda chais cynnar gan Hadleigh Parkes a throsiad a chwe chic gosb gan Gareth "
        "Anscombe, mewn rhediad o bedair buddugoliaeth brawf ar ddeg a dorrodd bob record.[[cite:g18-bbc-slam19]]",
        "Roedd y cyfan wedi dechrau ar ddiwrnod ym mis Mawrth 2008, gyda thîm a adeiladwyd ar dri ar ddeg o Weilch, "
        "amddiffyn newydd a chapten a ddywedodd yn syml iddynt amddiffyn yn wych. Daeth degfed Gamp Lawn Cymru union "
        "gan mlynedd ar ôl y gyntaf.[[cite:tx-08-mg,f6b-wru-slams]]",
    ],
)


# ---------------------------------------------------------------- Joseph Parry
ADD["person:joseph-parry"] = dict(
    en=[
        "## The cottage at Chapel Row",
        "The house where Joseph Parry was born still stands, and it tells much about the world that shaped him. "
        "Chapel Row in Georgetown was built about 1825 for skilled workers of the Cyfarthfa ironworks, facing the "
        "canal, and his childhood home there is furnished today as it would have been in the "
        "1840s.[[cite:te-cadw-housing]]",
        "The Wales he wrote for was a land of choirs. In 1863, the year he first sent pieces home to the National "
        "Eisteddfod at Swansea, two choirs of miners and their families met there, and the critic H. F. Chorley of "
        "the Athenaeum could think of no more than six choral societies in England to match "
        "them.[[cite:ei-mw-national,pi-jpar-dwb]]",
        "The National Eisteddfod itself was young. It had been set up at Denbigh in 1860, to be held in north and "
        "south in turn, and each year it raised a pavilion for eight to ten thousand people. Its prizes were the "
        "ladder that the boy from the ironworks climbed.[[cite:ei-mw-national,pi-jpar-dwb]]",
        "## The words of Mynyddog",
        "His best-loved song brought together two of the great names of Victorian Wales. The words of Myfanwy were "
        "written by Richard Davies, Mynyddog, born at Dôl Lydan in Llanbrynmair in 1833, whose tuneful, simple songs "
        "about the joys and hardships of ordinary people were sung at concerts across "
        "Wales.[[cite:otd-mynyddog,g33-tycerdd-parry]]",
        "The song looked back to the Middle Ages, to the story of Myfanwy Fychan of Castell Dinas Brân and the poet "
        "Hywel ab Einion.[[cite:g33-tycerdd-parry]] The same story had made John Ceiriog Hughes famous when his poem "
        "‘Myfanwy Fychan of Dinas Brân’ took the prize at the Llangollen eisteddfod of 1858 and became an instant "
        "hit.[[cite:ei-mw-national]]",
        "Mynyddog was much in demand as a conductor of eisteddfodau, the same stages on which Parry adjudicated and "
        "conducted, and between them they gave Wales one of its best-loved songs.[[cite:otd-mynyddog,pi-jpar-dwb]]",
        "## Oratorios for a nation of choirs",
        "Parry wrote for the choirs he knew. Beside his operas he wrote the oratorios Emmanuel in 1880 and Saul in "
        "1892, the cantata Nebuchadnezzar in 1884, and a great many songs, choruses, anthems and "
        "hymns.[[cite:pi-jpar-dwb]]",
        "He taught as well as wrote. In Danville he had set up a musical institute of his own, and at Swansea he "
        "founded a college of music, teaching others as he himself had been taught.[[cite:pi-jpar-dwb]]",
        "His career, his industry, his talent and his training made him the leading figure in the musical life of "
        "Wales in his day, and his hymn tune Aberystwyth has become a classic.[[cite:pi-jpar-dwb]] From the cottage "
        "by the Cyfarthfa canal to the first chair of music at Aberystwyth, his life showed how far a boy from the "
        "ironworks could go.[[cite:te-cadw-housing,g33-tycerdd-parry]]",
    ],
    cy=[
        "## Y bwthyn yn Chapel Row",
        "Mae’r tŷ lle ganed Joseph Parry yn sefyll o hyd, ac mae’n dweud llawer am y byd a’i lluniodd. Codwyd Chapel "
        "Row yn Georgetown tua 1825 i weithwyr medrus gwaith haearn Cyfarthfa, yn wynebu’r gamlas, ac mae cartref ei "
        "blentyndod yno wedi ei ddodrefnu heddiw fel y byddai yn y 1840au.[[cite:te-cadw-housing]]",
        "Gwlad y corau oedd y Gymru y cyfansoddai ar ei chyfer. Yn 1863, y flwyddyn yr anfonodd ei ddarnau cyntaf "
        "adref i’r Eisteddfod Genedlaethol yn Abertawe, cyfarfu dau gôr o lowyr a’u teuluoedd yno, ac ni allai’r "
        "beirniad H. F. Chorley o’r Athenaeum feddwl am fwy na chwe chymdeithas gorawl yn Lloegr i’w cymharu â "
        "hwy.[[cite:ei-mw-national,pi-jpar-dwb]]",
        "Roedd yr Eisteddfod Genedlaethol ei hun yn ifanc. Fe’i sefydlwyd yn Ninbych yn 1860, i’w chynnal yn y "
        "gogledd a’r de bob yn ail, a bob blwyddyn codai bafiliwn i wyth i ddeng mil o bobl. Ei gwobrau hi oedd yr "
        "ysgol a ddringodd y bachgen o’r gwaith haearn.[[cite:ei-mw-national,pi-jpar-dwb]]",
        "## Geiriau Mynyddog",
        "Daeth ei gân fwyaf annwyl â dau o enwau mawr Cymru oes Victoria at ei gilydd. Ysgrifennwyd geiriau Myfanwy "
        "gan Richard Davies, Mynyddog, a aned yn Nôl Lydan, Llanbrynmair, yn 1833, ac y cenid ei ganeuon swynol, "
        "syml am lawenydd a chaledi pobl gyffredin mewn cyngherddau ledled Cymru.[[cite:otd-mynyddog,g33-tycerdd-parry]]",
        "Edrychai’r gân yn ôl i’r Oesoedd Canol, at hanes Myfanwy Fychan o Gastell Dinas Brân a’r bardd Hywel ab "
        "Einion.[[cite:g33-tycerdd-parry]] Roedd yr un hanes wedi gwneud John Ceiriog Hughes yn enwog pan enillodd "
        "ei gerdd ‘Myfanwy Fychan o Ddinas Brân’ y wobr yn eisteddfod Llangollen yn 1858 a dod yn boblogaidd ar "
        "unwaith.[[cite:ei-mw-national]]",
        "Roedd galw mawr am Fynyddog fel arweinydd eisteddfodau, yr un llwyfannau lle’r oedd Parry yn beirniadu ac "
        "yn arwain, a rhyngddynt rhoesant i Gymru un o’i chaneuon mwyaf annwyl.[[cite:otd-mynyddog,pi-jpar-dwb]]",
        "## Oratorios i genedl o gorau",
        "Cyfansoddai Parry ar gyfer y corau a adwaenai. Yn ogystal â’i operâu ysgrifennodd yr oratorios Emmanuel yn "
        "1880 a Saul yn 1892, y gantawd Nebuchadnezzar yn 1884, a llu mawr o ganeuon, corawdau, anthemau ac "
        "emynau.[[cite:pi-jpar-dwb]]",
        "Roedd yn athro yn ogystal â chyfansoddwr. Yn Danville roedd wedi sefydlu athrofa gerddorol ei hun, ac yn "
        "Abertawe sefydlodd goleg cerdd, gan ddysgu eraill fel y dysgwyd yntau.[[cite:pi-jpar-dwb]]",
        "Ei yrfa, ei ddiwydrwydd, ei ddawn a’i hyfforddiant a’i gwnaeth yn brif ffigur bywyd cerddorol Cymru yn ei "
        "ddydd, a daeth ei emyndôn Aberystwyth yn glasur.[[cite:pi-jpar-dwb]] O’r bwthyn ger camlas Cyfarthfa i "
        "gadair gerdd gyntaf Aberystwyth, dangosodd ei fywyd mor bell y gallai bachgen o’r gwaith haearn "
        "fynd.[[cite:te-cadw-housing,g33-tycerdd-parry]]",
    ],
)


# ---------------------------------------------------------------- Tom Jones
ADD["person:tom-jones"] = dict(
    en=[
        "## The town of the anthem",
        "Treforest lies at the edge of Pontypridd, and it was in Pontypridd, one day in January 1856, that the "
        "harpist James James composed the tune Glan Rhondda by the river. By the next day his father, Evan James, "
        "had written three verses for it, and the song became Hen Wlad fy Nhadau, the national anthem of "
        "Wales.[[cite:g08-bbc-anthem]]",
        "A memorial to father and son by Sir William Goscombe John was unveiled in 1930 in Ynysangharad Park, the "
        "same park where Tom Jones came home to sing in 2005.[[cite:g08-bbc-anthem]]",
        "That night in the park was his first concert in his home town since 1964, more than forty years after he "
        "had left to make his name.[[cite:g08-bbc-tomjones]]",
        "The park has kept its place in the life of Wales. In August 2024 the National Eisteddfod set up its maes "
        "there, the first time the festival had come to Rhondda Cynon Taf since 1956.[[cite:g08-bbc-eist2024]]",
        "## Four number ones in fifty years",
        "Far from slowing down, Tom Jones found new ways to sing in his later years. In April 2021 his album "
        "Surrounded by Time, made with the producer Ethan Johns, went straight to number one in "
        "Britain.[[cite:f6b-udiscover-2021]]",
        "At eighty years and ten months he became the oldest man ever to top the British album chart, and the "
        "oldest artist of all to do it with new songs, passing Bob Dylan, who had been "
        "seventy-nine.[[cite:f6b-officialcharts-2021]]",
        "It was his fourth number one album, spread across fifty-three years: Delilah in 1968, 20 Greatest Hits in "
        "1975, Reload in 1999 and now Surrounded by Time.[[cite:f6b-udiscover-2021]] He was also the first Welsh "
        "solo singer to top the chart in nine years.[[cite:f6b-officialcharts-2021]]",
        "‘I am thrilled beyond words,’ he said, and he thanked the public for letting him be ‘musically expressive "
        "at my time of life’.[[cite:f6b-udiscover-2021]]",
        "## The voice of a miner’s son",
        "His voice has changed with the years, and he has never hidden it. ‘I used to be able to hit a top C when I "
        "was young,’ he has said; ‘now it’s a B flat.’[[cite:g15-bbc-tjvoice]]",
        "Yet the power that filled Las Vegas has stayed, and in a career of more than fifty years he has sold 150 "
        "million albums.[[cite:g15-bbc-tjdid]] It is a long way from Laura Street, where a miner’s only son was "
        "expected to follow his father underground.[[cite:g15-bbc-tjdid]]",
        "The boy from Treforest who sang at weddings and in the school choir became one of the great voices of the "
        "world, and when he came home to Pontypridd to sing, his own people came out in their thousands to hear "
        "him.[[cite:g08-bbc-tomjones]]",
    ],
    cy=[
        "## Tref yr anthem",
        "Mae Trefforest ar gyrion Pontypridd, ac ym Mhontypridd, un diwrnod ym mis Ionawr 1856, y cyfansoddodd y "
        "telynor James James yr alaw Glan Rhondda ar lan yr afon. Erbyn trannoeth roedd ei dad, Evan James, wedi "
        "ysgrifennu tri phennill iddi, a daeth y gân yn Hen Wlad fy Nhadau, anthem genedlaethol "
        "Cymru.[[cite:g08-bbc-anthem]]",
        "Dadorchuddiwyd cofeb i’r tad a’r mab gan Syr William Goscombe John yn 1930 ym Mharc Ynysangharad, yr un "
        "parc lle daeth Tom Jones adref i ganu yn 2005.[[cite:g08-bbc-anthem]]",
        "Y noson honno yn y parc oedd ei gyngerdd cyntaf yn ei dref ei hun ers 1964, fwy na deugain mlynedd ar ôl "
        "iddo adael i wneud ei enw.[[cite:g08-bbc-tomjones]]",
        "Mae’r parc wedi cadw ei le ym mywyd Cymru. Ym mis Awst 2024 codwyd maes yr Eisteddfod Genedlaethol yno, y "
        "tro cyntaf i’r ŵyl ddod i Rondda Cynon Taf ers 1956.[[cite:g08-bbc-eist2024]]",
        "## Pedwar rhif un mewn hanner canrif",
        "Ymhell o arafu, cafodd Tom Jones ffyrdd newydd o ganu yn ei flynyddoedd diweddarach. Ym mis Ebrill 2021 aeth "
        "ei albwm Surrounded by Time, a wnaed gyda’r cynhyrchydd Ethan Johns, yn syth i rif un ym "
        "Mhrydain.[[cite:f6b-udiscover-2021]]",
        "Yn wyth deg oed a deg mis daeth y dyn hynaf erioed i fod ar frig siart albymau Prydain, a’r artist hynaf "
        "oll i wneud hynny â chaneuon newydd, gan basio Bob Dylan, a oedd yn saith deg "
        "naw.[[cite:f6b-officialcharts-2021]]",
        "Hwn oedd ei bedwerydd albwm rhif un, ar draws tair blynedd a hanner cant: Delilah yn 1968, 20 Greatest Hits "
        "yn 1975, Reload yn 1999 a Surrounded by Time yn awr.[[cite:f6b-udiscover-2021]] Ef hefyd oedd yr unawdydd "
        "cyntaf o Gymru i gyrraedd brig y siart ers naw mlynedd.[[cite:f6b-officialcharts-2021]]",
        "‘Rwyf wrth fy modd y tu hwnt i eiriau,’ meddai, a diolchodd i’r cyhoedd am adael iddo fod yn ‘fynegiannol "
        "yn gerddorol yr adeg hon o’m bywyd’.[[cite:f6b-udiscover-2021]]",
        "## Llais mab y glöwr",
        "Mae ei lais wedi newid gyda’r blynyddoedd, ac nid yw erioed wedi cuddio hynny. ‘Roeddwn i’n gallu taro C "
        "uchaf pan oeddwn i’n ifanc,’ meddai; ‘nawr B fflat yw hi.’[[cite:g15-bbc-tjvoice]]",
        "Eto mae’r grym a lanwodd Las Vegas wedi aros, ac mewn gyrfa o fwy na hanner canrif mae wedi gwerthu 150 "
        "miliwn o albymau.[[cite:g15-bbc-tjdid]] Mae’n bell o Laura Street, lle disgwylid i unig fab glöwr ddilyn "
        "ei dad dan ddaear.[[cite:g15-bbc-tjdid]]",
        "Daeth y bachgen o Drefforest a ganai mewn priodasau ac yng nghôr yr ysgol yn un o leisiau mawr y byd, a "
        "phan ddaeth adref i Bontypridd i ganu, daeth ei bobl ei hun allan yn eu miloedd i’w "
        "glywed.[[cite:g08-bbc-tomjones]]",
    ],
)


# ---------------------------------------------------------------- Saints of Llydaw
ADD["saints:llydaw"] = dict(
    en=[
        "## A family across the sea",
        "Many of the saints who crossed to Llydaw were kin to one another, and the old Breton Lives tell of whole "
        "families making the voyage. The Life of Saint Winwaloe, kept at the abbey of Landévennec, writes that after "
        "the ravages of the Saxons and a great plague in Britain, Fracan, cousin of Cado, king of Dumnonia, crossed "
        "the sea with his wife Gwen and their twin sons and landed by the bay of Saint-Brieuc about "
        "460.[[cite:g28-bg-fracan]]",
        "He settled the plou that still carries his name, Ploufragan. Their third son, Winwaloe, was born soon "
        "after, and he was taught on the island of Lavret before he founded the abbey of Landévennec, where he died, "
        "probably in 532.[[cite:g28-bg-fracan,g63-wcd-winwaloe]]",
        "Gwen, remembered in Wales as Gwen Teirbron, was the sister of Amwn Ddu, the father of Samson, and of "
        "Pedrwn, the father of Padarn, and a first cousin of Illtud.[[cite:g28-bg-fracan]] Malo belonged to the same "
        "family, for his mother Derwela was another sister of Amwn Ddu, and he was born near Llancarfan, the "
        "monastery of Cadog.[[cite:g63-lbs-malo]]",
        "## Paul in Léon",
        "Of all the saints from Wales, Paul Aurelian left one of the deepest marks on the land. His Life, written in "
        "884 by Wormonoc of Landévennec, says that he was born in Penychen about 480 and was taught by Illtud, "
        "alongside David, Samson and Gildas.[[cite:g62-lbs-paul]]",
        "In Brittany he built a monastery on the island of Ouessant, and his cousin Count Withur gave him the ruined "
        "Roman town of Ocismor, the island of Batz, his own copy of the Gospels and a bell called "
        "Hirglas.[[cite:g62-lbs-paul]]",
        "The town that grew among the ruins is Saint-Pol-de-Léon. Its cathedral, built from the thirteenth to the "
        "sixteenth centuries, is dedicated to him as the first of some sixty bishops of Léon, and his bell is still "
        "kept there.[[cite:g70-ib-stpol,g62-lbs-paul]]",
        "## The road of the seven saints",
        "The memory of these founders still shapes Brittany. Seven saints are honoured as the founders of its seven "
        "old cities: Paul at Saint-Pol-de-Léon, Tudwal at Tréguier, Malo at Saint-Malo, Brioc at Saint-Brieuc, "
        "Samson at Dol, Corentin at Quimper and Padarn at Vannes.[[cite:g62-pilgrimaps-seven]]",
        "The Tro Breizh, the Tour of Brittany, is the pilgrim road that links all seven, and in recent years it has "
        "seen a revival, with pilgrims walking from shrine to shrine.[[cite:g62-pilgrimaps-seven]]",
        "Wherever they walk they meet the mark of Britain, for places with names beginning ‘Bret-’ and churches of "
        "the saints of Britain are found right across the old Armorica.[[cite:g38-wiseman-tours]] Those who came "
        "over the western sea gave Llydaw its saints and its cities, and their names still stand on its "
        "map.[[cite:g62-pilgrimaps-seven]]",
    ],
    cy=[
        "## Teulu dros y môr",
        "Roedd llawer o’r saint a groesodd i Lydaw yn perthyn i’w gilydd, ac mae hen Fucheddau Llydaw yn sôn am "
        "deuluoedd cyfan yn mentro’r fordaith. Mae Buchedd Sant Gwenole, a gedwid yn abaty Landévennec, yn adrodd i "
        "Fracan, cefnder Cado, brenin Dumnonia, groesi’r môr gyda’i wraig Gwen a’u meibion efeilliaid ar ôl difrod y "
        "Saeson a phla mawr ym Mhrydain, a glanio wrth fae Saint-Brieuc tua 460.[[cite:g28-bg-fracan]]",
        "Ymsefydlodd yn y plou sy’n dal i ddwyn ei enw, Ploufragan. Ganed eu trydydd mab, Gwenole, yn fuan wedyn, a "
        "chafodd ei ddysgu ar ynys Lavret cyn sefydlu abaty Landévennec, lle bu farw, yn 532 mae’n "
        "debyg.[[cite:g28-bg-fracan,g63-wcd-winwaloe]]",
        "Roedd Gwen, a gofir yng Nghymru fel Gwen Teirbron, yn chwaer i Amwn Ddu, tad Samson, ac i Bedrwn, tad "
        "Padarn, ac yn gyfnither i Illtud.[[cite:g28-bg-fracan]] Perthynai Malo i’r un teulu, oherwydd roedd ei fam "
        "Derwela yn chwaer arall i Amwn Ddu, ac fe’i ganed ger Llancarfan, mynachlog Cadog.[[cite:g63-lbs-malo]]",
        "## Paul yn Léon",
        "O’r holl saint o Gymru, gadawodd Paul Aurelian un o’r olion dyfnaf ar y wlad. Mae ei Fuchedd, a "
        "ysgrifennwyd yn 884 gan Wormonoc o Landévennec, yn dweud iddo gael ei eni ym Mhenychen tua 480 a’i ddysgu "
        "gan Illtud, ochr yn ochr â Dewi, Samson a Gildas.[[cite:g62-lbs-paul]]",
        "Yn Llydaw cododd fynachlog ar ynys Ouessant, a rhoddodd ei gefnder, y Cownt Withur, iddo hen dref Rufeinig "
        "adfeiliedig Ocismor, ynys Batz, ei gopi ei hun o’r Efengylau a chloch o’r enw Hirglas.[[cite:g62-lbs-paul]]",
        "Y dref a dyfodd ymhlith yr adfeilion yw Saint-Pol-de-Léon. Mae ei heglwys gadeiriol, a godwyd rhwng y "
        "drydedd ganrif ar ddeg a’r unfed ganrif ar bymtheg, wedi ei chysegru iddo fel y cyntaf o ryw drigain o "
        "esgobion Léon, ac mae ei gloch yn cael ei chadw yno o hyd.[[cite:g70-ib-stpol,g62-lbs-paul]]",
        "## Ffordd y saith sant",
        "Mae cof y sefydlwyr hyn yn dal i lunio Llydaw. Anrhydeddir saith sant fel sefydlwyr ei saith hen ddinas: "
        "Paul yn Saint-Pol-de-Léon, Tudwal yn Tréguier, Malo yn Saint-Malo, Brioc yn Saint-Brieuc, Samson yn Dol, "
        "Corentin yn Quimper a Phadarn yn Vannes.[[cite:g62-pilgrimaps-seven]]",
        "Y Tro Breizh, Taith Llydaw, yw’r ffordd bererindod sy’n cysylltu’r saith, ac yn y blynyddoedd diwethaf "
        "cafodd adfywiad, gyda phererinion yn cerdded o greirfa i greirfa.[[cite:g62-pilgrimaps-seven]]",
        "Lle bynnag y cerddant, gwelant ôl Prydain, oherwydd ceir lleoedd ag enwau’n dechrau â ‘Bret-’ ac eglwysi i "
        "saint Prydain ar draws yr hen Armorica.[[cite:g38-wiseman-tours]] Rhoddodd y rhai a ddaeth dros y môr "
        "gorllewinol ei saint a’i dinasoedd i Lydaw, ac mae eu henwau’n dal ar ei map.[[cite:g62-pilgrimaps-seven]]",
    ],
)


# ---------------------------------------------------------------- The march to Liverpool
ADD["event:The march to Liverpool"] = dict(
    en=[
        "## The bill in Parliament",
        "The fight that the marchers had carried to Liverpool now moved to Westminster. Liverpool brought a special "
        "Act before Parliament, so that it would not need the consent of any authority in "
        "Wales.[[cite:mx-celyn-nlw2]]",
        "On 3 July 1957 the bill came before the House of Commons. T. W. Jones, the member for Merioneth, moved that "
        "the House decline to give a second reading ‘to a Bill which proposes to uproot an entire community’, and he "
        "told the House that the people of Wales had never felt so intensely on any subject that "
        "century.[[cite:hansard-tryweryn]]",
        "When he said that protests had come from hundreds of people, Desmond Donnelly, the member for Pembroke, "
        "called out: ‘Thousands.’[[cite:mx-tryweryn-hansard]]",
        "The second reading was carried by 166 votes to 117, but not one of the thirty-six members for Wales voted "
        "for the bill.[[cite:dw-dailypost-1957]] On 31 July 1957 it passed its third reading by a majority of "
        "ninety-six.[[cite:nlw-tryweryn]]",
        "## The valley under water",
        "Work on the dam began on 2 August 1960. In June 1964 the chapel of Capel Celyn was taken down, and on 21 "
        "October 1965 the reservoir was opened.[[cite:nlw-tryweryn]]",
        "The two who had led the committee did not live to see that day. Elizabeth Watkin Jones died on 21 June "
        "1965, and Dafydd Roberts, the postman who had been its chairman to the end, died on 11 October 1965, ten "
        "days before the opening, and was buried at Llanycil.[[cite:dwb-watkin-jones,dwb-dafydd-roberts]]",
        "## Cofiwch Dryweryn",
        "The march was not forgotten. In 1963 the poet Meic Stephens and his friends painted the words Cofiwch "
        "Dryweryn, Remember Tryweryn, on a wall, and he called it his most important political "
        "act.[[cite:tx-cof-nation]]",
        "When the wall was damaged early in 2019, young men from around Aberystwyth repainted it, and that year the "
        "words appeared in more than thirty places, from Monmouth to Anglesey. Among those remembered in the book "
        "that tells the story is Eurgain Prysor, who was three years old when she marched through "
        "Liverpool.[[cite:tx-cof-nation]]",
        "In 2005 Liverpool City Council voted to apologise for the drowning of the valley, and its leader, Mike "
        "Storey, said: ‘Apologising is the first step towards reconciliation.’[[cite:tx-lpool-bbc,bbc-tryweryn-2005]]",
        "The journalist Vaughan Roderick said it would be no exaggeration to say that the road to the National "
        "Assembly for Wales began in Tryweryn, and it was a road that the people of Capel Celyn first walked through "
        "the streets of Liverpool in November 1956.[[cite:bbc-tryweryn-roderick]]",
    ],
    cy=[
        "## Y mesur yn y Senedd",
        "Symudodd y frwydr a gariwyd gan yr orymdaith i Lerpwl i San Steffan yn awr. Dygodd Lerpwl Ddeddf arbennig "
        "gerbron y Senedd, fel na fyddai angen caniatâd unrhyw awdurdod yng Nghymru.[[cite:mx-celyn-nlw2]]",
        "Ar 3 Gorffennaf 1957 daeth y mesur gerbron Tŷ’r Cyffredin. Cynigiodd T. W. Jones, yr aelod dros "
        "Feirionnydd, fod y Tŷ yn gwrthod rhoi ail ddarlleniad ‘i Fesur sy’n bwriadu diwreiddio cymuned gyfan’, a "
        "dywedodd wrth y Tŷ na fu pobl Cymru erioed mor gryf eu teimlad ar unrhyw bwnc yn y ganrif "
        "honno.[[cite:hansard-tryweryn]]",
        "Pan ddywedodd fod protestiadau wedi dod gan gannoedd o bobl, galwodd Desmond Donnelly, yr aelod dros Benfro: "
        "‘Miloedd.’[[cite:mx-tryweryn-hansard]]",
        "Cariwyd yr ail ddarlleniad o 166 pleidlais i 117, ond ni phleidleisiodd yr un o’r tri deg chwech o aelodau "
        "dros Gymru o blaid y mesur.[[cite:dw-dailypost-1957]] Ar 31 Gorffennaf 1957 pasiodd ei drydydd darlleniad â "
        "mwyafrif o naw deg chwech.[[cite:nlw-tryweryn]]",
        "## Y cwm dan y dŵr",
        "Dechreuwyd y gwaith ar yr argae ar 2 Awst 1960. Ym mis Mehefin 1964 tynnwyd capel Capel Celyn i lawr, ac ar "
        "21 Hydref 1965 agorwyd y gronfa ddŵr.[[cite:nlw-tryweryn]]",
        "Ni fu’r ddau a arweiniodd y pwyllgor fyw i weld y diwrnod hwnnw. Bu farw Elizabeth Watkin Jones ar 21 "
        "Mehefin 1965, a bu farw Dafydd Roberts, y postmon a fu’n gadeirydd hyd y diwedd, ar 11 Hydref 1965, ddeng "
        "niwrnod cyn yr agoriad, a’i gladdu yn Llanycil.[[cite:dwb-watkin-jones,dwb-dafydd-roberts]]",
        "## Cofiwch Dryweryn",
        "Nid anghofiwyd yr orymdaith. Yn 1963 peintiodd y bardd Meic Stephens a’i gyfeillion y geiriau Cofiwch "
        "Dryweryn ar wal, a galwodd hynny ei weithred wleidyddol bwysicaf.[[cite:tx-cof-nation]]",
        "Pan ddifrodwyd y wal yn gynnar yn 2019, ail-baentiodd dynion ifanc o ardal Aberystwyth hi, a’r flwyddyn "
        "honno ymddangosodd y geiriau mewn mwy na deg ar hugain o leoedd, o Fynwy i Fôn. Ymhlith y rhai a gofir yn y "
        "llyfr sy’n adrodd yr hanes mae Eurgain Prysor, a oedd yn dair oed pan orymdeithiodd trwy "
        "Lerpwl.[[cite:tx-cof-nation]]",
        "Yn 2005 pleidleisiodd Cyngor Dinas Lerpwl i ymddiheuro am foddi’r cwm, a dywedodd ei arweinydd, Mike "
        "Storey: ‘Ymddiheuro yw’r cam cyntaf tuag at gymodi.’[[cite:tx-lpool-bbc,bbc-tryweryn-2005]]",
        "Dywedodd y newyddiadurwr Vaughan Roderick na fyddai’n ormodiaith dweud i’r ffordd i Gynulliad Cenedlaethol "
        "Cymru ddechrau yn Nhryweryn, a ffordd oedd hi a gerddodd pobl Capel Celyn gyntaf trwy strydoedd Lerpwl ym "
        "mis Tachwedd 1956.[[cite:bbc-tryweryn-roderick]]",
    ],
)


# ---------------------------------------------------------------- Hafod copperworks
ADD["place:hafod"] = dict(
    en=[
        "## What still stands",
        "The laboratory and power house are only two of the buildings that remain from more than a century and a "
        "half of work. The Hafod and Morfa works were joined in 1924, the year the last ore was smelted, and they "
        "worked on as one, later under ICI and from 1957 under Yorkshire Imperial Metals, until the end came in "
        "1980.[[cite:f6b-cadw-hafod]]",
        "On the Hafod side the river quay of 1810, rebuilt, still marks where ore came in and finished copper went "
        "out, and the blocked dock entrances of 1810 and 1820 in the canal wall show where the coal "
        "arrived.[[cite:f6b-cadw-hafod]]",
        "The Vivian engine house of 1860 drove the rolls, and the Musgrave engine house of about 1910 still keeps "
        "its rope drive and a set of rolls. Even the waste was put to use: a tramroad pier and an abutment built of "
        "copper slag are probably the best surviving examples of slag used for building.[[cite:f6b-cadw-hafod]]",
        "Across the old boundary, the Morfa works keeps its rolling mill of about 1840, and the bascule bridge of "
        "1909 still crosses the river where waste was once carried to the tips.[[cite:f6b-cadw-hafod]]",
        "## Trevivian",
        "The people who worked here needed homes, and the Vivians built a whole new town for them. Trevivian, west "
        "of the river, was begun around 1837 and laid out on a grid of streets.[[cite:f6b-cadw-hafod]]",
        "Its houses were of two kinds, some two rooms up and two down, others with a parlour, kitchen and passage "
        "below and three rooms above. There were 94 houses by 1861, when about 59 per cent of its people worked in "
        "the copperworks.[[cite:f6b-cadw-hafod]]",
        "The Vivians gave a large school, built in 1847–48, with rooms for boys, girls and infants and houses for "
        "the teachers, and they paid much of the cost of St John’s church, built in 1878–80.[[cite:f6b-cadw-hafod]]",
        "## A scientist at the furnaces",
        "The Hafod drew the eyes of science as well. The great scientist Michael Faraday visited the works in "
        "1819.[[cite:cu-faraday-1819]] In 1826 he wrote to John Henry Vivian that he was particularly anxious to see "
        "his ‘magnificent flue’, and asked for his printed account of the measures taken at the Hafod against copper "
        "smoke.[[cite:cu-faraday-letter]]",
        "The works that once drew Faraday to the banks of the Tawe are now being brought back to life, so that the "
        "story of the world’s greatest copper works can still be told where it happened.[[cite:op-swanuni]]",
    ],
    cy=[
        "## Yr hyn sy’n sefyll o hyd",
        "Dim ond dau o’r adeiladau sy’n aros o fwy na chanrif a hanner o waith yw’r labordy a’r pwerdy. Unwyd "
        "gweithfeydd yr Hafod a Morfa yn 1924, y flwyddyn y toddwyd y mwyn olaf, a buont yn gweithio ymlaen fel un, "
        "yn ddiweddarach dan ICI ac o 1957 dan Yorkshire Imperial Metals, nes daeth y diwedd yn "
        "1980.[[cite:f6b-cadw-hafod]]",
        "Ar ochr yr Hafod mae cei’r afon o 1810, wedi ei ailadeiladu, yn dal i ddangos lle deuai’r mwyn i mewn ac yr "
        "âi’r copr gorffenedig allan, ac mae mynedfeydd caeedig y dociau o 1810 a 1820 yn wal y gamlas yn dangos lle "
        "cyrhaeddai’r glo.[[cite:f6b-cadw-hafod]]",
        "Gyrrai tŷ injan Vivian o 1860 y rholiau, ac mae tŷ injan Musgrave o tua 1910 yn dal i gadw ei yriant rhaff "
        "a set o roliau. Defnyddiwyd hyd yn oed y gwastraff: mae piler tramffordd ac ateg wedi eu codi o slag copr, "
        "yr enghreifftiau gorau sydd wedi goroesi, mae’n debyg, o slag wedi ei ddefnyddio i "
        "adeiladu.[[cite:f6b-cadw-hafod]]",
        "Y tu draw i’r hen ffin, mae gwaith Morfa yn cadw ei felin rolio o tua 1840, ac mae pont godi 1909 yn dal i "
        "groesi’r afon lle cludid gwastraff gynt i’r tomenni.[[cite:f6b-cadw-hafod]]",
        "## Trevivian",
        "Roedd angen cartrefi ar y bobl a weithiai yma, a chododd y Vivians dref newydd gyfan iddynt. Dechreuwyd "
        "Trevivian, i’r gorllewin o’r afon, tua 1837, a’i gosod allan ar grid o strydoedd.[[cite:f6b-cadw-hafod]]",
        "Roedd ei thai o ddau fath, rhai â dwy ystafell i fyny a dwy i lawr, eraill â pharlwr, cegin a phasej islaw "
        "a thair ystafell uwchben. Roedd 94 o dai erbyn 1861, pan weithiai tua 59 y cant o’i phobl yn y gweithfeydd "
        "copr.[[cite:f6b-cadw-hafod]]",
        "Rhoddodd y Vivians ysgol fawr, a godwyd yn 1847–48, gydag ystafelloedd i fechgyn, merched a babanod a thai i’r "
        "athrawon, a thalasant ran fawr o gost eglwys Sant Ioan, a godwyd yn 1878–80.[[cite:f6b-cadw-hafod]]",
        "## Gwyddonydd wrth y ffwrneisi",
        "Denodd yr Hafod lygaid gwyddoniaeth hefyd. Ymwelodd y gwyddonydd mawr Michael Faraday â’r gwaith yn "
        "1819.[[cite:cu-faraday-1819]] Yn 1826 ysgrifennodd at John Henry Vivian ei fod yn arbennig o awyddus i weld "
        "ei ‘ffliw godidog’, a gofynnodd am ei adroddiad printiedig ar y camau a gymerwyd yn yr Hafod yn erbyn mwg "
        "copr.[[cite:cu-faraday-letter]]",
        "Mae’r gwaith a ddenodd Faraday i lannau Tawe yn cael ei adfywio yn awr, fel y gellir adrodd hanes gwaith "
        "copr mwyaf y byd yn y fan lle digwyddodd.[[cite:op-swanuni]]",
    ],
)


# ---------------------------------------------------------------- Owain Lawgoch sails
ADD["event:Owain Lawgoch sails"] = dict(
    en=[
        "## The battle on Guernsey",
        "Guernsey remembered him because of one hard-fought day in 1372. Froissart writes that the French king gave "
        "Yvain of Wales four thousand fighting men, and that he took ship at Harfleur and came to the "
        "island.[[cite:b3h-owen-guernsey]]",
        "Its captain, Aymon Rose, a squire of the king of England, gathered his own men and the islanders, about "
        "eight hundred, and met him in a battle that lasted a long while, until the English were beaten and more "
        "than four hundred of them were slain. Aymon escaped into the little castle of Cornet, which he had well "
        "fortified, and Owain besieged it with many assaults.[[cite:b3h-owen-guernsey]]",
        "## The night attack at Soubise",
        "After he had brought the fleet of Castile to La Rochelle, Owain struck again. He put four hundred men into "
        "barges and had them rowed by night to Soubise, a strong fortress at the mouth of the Charente, where he "
        "took the English by surprise.[[cite:g81-cymm-lawgoch]]",
        "The whole garrison was killed or taken, and among the prisoners were their leaders, the Captal de Buch and "
        "Sir Thomas Percy.[[cite:g81-cymm-lawgoch]] In October 1375 he joined the Count of Soissons to fight the Duke "
        "of Austria, and over his life he led soldiers in France, Lombardy, Brittany, Alsace and "
        "Switzerland.[[cite:g81-bbc-cofeb,g05-dwb-lawgoch]]",
        "## The heir still to come",
        "His death did not end the hope he had carried. A bard lamented ‘the son from Aberffraw’, but said that "
        "‘there is another Owen who is his heir’, and that the deliverer had not yet come.[[cite:g80-owen-lawgoch]]",
        "Such prophecies of an Owain who would free his nation ‘prepared the way for the gallant enterprises of "
        "Welshmen like Owen Glyndwr and Henry VII’.[[cite:g80-owen-lawgoch]] Less than thirty years after Mortagne, "
        "on 14 July 1404, Owain Glyndŵr made his own treaty with France, and in 1405 a French army sailed from Brest "
        "to fight beside the Welsh.[[cite:k5-ogs-statesman]]",
        "The heir of the princes of Gwynedd had shown that France would fight for Wales, and the memorial raised at "
        "Mortagne by the Owain Lawgoch Society, founded by the Brecon historian Brian Davies, keeps his name alive "
        "in both lands.[[cite:g84-bbccy-lawgoch]]",
    ],
    cy=[
        "## Y frwydr ar Guernsey",
        "Cofiai Guernsey amdano oherwydd un diwrnod caled yn 1372. Mae Froissart yn adrodd i frenin Ffrainc roi "
        "pedair mil o wŷr ymladd i Yvain o Gymru, ac iddo fynd ar long yn Harfleur a dod i’r "
        "ynys.[[cite:b3h-owen-guernsey]]",
        "Casglodd ei chapten, Aymon Rose, yswain i frenin Lloegr, ei wŷr ei hun a phobl yr ynys, tua wyth cant, a’i "
        "gyfarfod mewn brwydr a barhaodd am amser hir, nes curo’r Saeson a lladd mwy na phedwar cant ohonynt. "
        "Dihangodd Aymon i gastell bach Cornet, a oedd wedi ei gryfhau’n dda, a gwarchaeodd Owain arno gan ymosod "
        "lawer gwaith.[[cite:b3h-owen-guernsey]]",
        "## Ymosodiad y nos yn Soubise",
        "Wedi iddo ddod â llynges Castilia i La Rochelle, trawodd Owain eto. Rhoddodd bedwar cant o wŷr mewn badau "
        "a’u rhwyfo liw nos i Soubise, caer gref wrth aber y Charente, lle daliodd y Saeson yn "
        "ddiarwybod.[[cite:g81-cymm-lawgoch]]",
        "Lladdwyd neu daliwyd y fintai gyfan, ac ymhlith y carcharorion roedd eu harweinwyr, y Captal de Buch a Syr "
        "Thomas Percy.[[cite:g81-cymm-lawgoch]] Ym mis Hydref 1375 ymunodd â Chownt Soissons i ymladd yn erbyn Dug "
        "Awstria, a thrwy ei oes arweiniodd filwyr yn Ffrainc, Lombardi, Llydaw, Alsace a’r "
        "Swistir.[[cite:g81-bbc-cofeb,g05-dwb-lawgoch]]",
        "## Yr etifedd sydd eto i ddod",
        "Ni ddaeth ei farwolaeth â’r gobaith a gariodd i ben. Galarodd bardd am ‘y mab o Aberffraw’, ond dywedodd fod "
        "‘Owain arall sy’n etifedd iddo’, ac nad oedd y gwaredwr wedi dod eto.[[cite:g80-owen-lawgoch]]",
        "Paratôdd proffwydoliaethau o’r fath am Owain a fyddai’n rhyddhau ei genedl ‘y ffordd i fentrau dewr Cymry "
        "fel Owain Glyndŵr a Harri VII’.[[cite:g80-owen-lawgoch]] Lai na deng mlynedd ar hugain ar ôl Mortagne, ar 14 "
        "Gorffennaf 1404, gwnaeth Owain Glyndŵr ei gytundeb ei hun â Ffrainc, ac yn 1405 hwyliodd byddin Ffrengig o "
        "Brest i ymladd ochr yn ochr â’r Cymry.[[cite:k5-ogs-statesman]]",
        "Roedd etifedd tywysogion Gwynedd wedi dangos y byddai Ffrainc yn ymladd dros Gymru, ac mae’r gofeb a godwyd "
        "ym Mortagne gan Gymdeithas Owain Lawgoch, a sefydlwyd gan yr hanesydd o Aberhonddu Brian Davies, yn cadw ei "
        "enw’n fyw yn y ddwy wlad.[[cite:g84-bbccy-lawgoch]]",
    ],
)
