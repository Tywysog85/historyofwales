"""Five-minute top-ups, batch b2b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


# ---------------------------------------------------------------- sources
_c("f2b-skene-gododin", ("Skene, 1868", "Skene, 1868"),
   "The Four Ancient Books of Wales, vol. I: the Gododin poems (Book of Aneurin) and the poems of Taliesin",
   ("William F. Skene, Edmonston and Douglas, Edinburgh, 1868 (Internet Archive)",
    "William F. Skene, Edmonston a Douglas, Caeredin, 1868 (Internet Archive)"),
   ("Skene’s English version opens ‘This is the Gododin. Aneurin composed it’, with the youth who was ‘beloved friend "
    "of Owain’ and ‘the only son of Marro’; ‘The men went to Catraeth, fed with mead’; ‘A better man than Cynon’; "
    "‘Out of three hundred but one man returned’; one warrior ‘was an Arthur in the midst of the exhausting "
    "conflict’; in the Gwarchan of Cynvelyn three only returned, ‘Cynon, and Cadreith, and Cadlew of Cadnant’, and the "
    "poet’s ransom was paid ‘of pure gold, and steel, and silver’; the coat of Dinogad ‘made of the speckled skins of "
    "young wolves’; and in the Book of Taliesin the poet names ‘Aneurin the poet with the flowing song’.",
    "Mae fersiwn Saesneg Skene yn agor ‘This is the Gododin. Aneurin composed it’, gyda’r llanc oedd yn ‘gyfaill annwyl "
    "i Owain’ ac ‘unig fab Marro’; ‘Gwŷr a aeth Gatraeth, yn fedd eu porthant’; ‘gŵr gwell na Chynon’; ‘o drichant "
    "dim ond un gŵr a ddychwelodd’; roedd un rhyfelwr ‘yn Arthur yng nghanol y frwydr flinedig’; yng Ngwarchan "
    "Cynfelyn dim ond tri a ddaeth yn ôl, ‘Cynon a Chadreith a Chadlew o Gadnant’, a thalwyd pridwerth y bardd ‘o aur "
    "pur, a dur, ac arian’; pais Dinogad ‘o grwyn bleiddiaid ifainc brith’; ac yn Llyfr Taliesin mae’r bardd yn enwi "
    "‘Aneirin Gwawdrydd’."),
   "https://archive.org/details/fourancientbooks01skenuoft")

_c("f2b-seren-gwyn", ("Seren Books", "Seren Books"), "Gwyn Thomas (1913–1981)",
   ("Seren, the publisher of his Selected Short Stories", "Seren, cyhoeddwr ei Selected Short Stories"),
   ("A novelist, playwright, broadcaster and raconteur, widely admired as all of these by his death and a much-loved "
    "columnist in Punch; once called ‘the greatest talker in the world’, the veteran entertainer of The Brains Trust and "
    "Tonight, and a moving commentator on the Aberfan disaster; his friends included Richard Burton, Stanley Baker and "
    "Donald Houston; Seren publishes his Selected Short Stories, edited by Michael Parnell.",
    "Nofelydd, dramodydd, darlledwr a storïwr, a edmygid yn fawr am y cyfan erbyn ei farw, a cholofnydd hoff yn Punch; "
    "galwyd ef unwaith yn ‘siaradwr gorau’r byd’, diddanwr profiadol The Brains Trust a Tonight, a sylwebydd teimladwy "
    "ar drychineb Aberfan; ymhlith ei gyfeillion roedd Richard Burton, Stanley Baker a Donald Houston; Seren sy’n "
    "cyhoeddi ei Selected Short Stories, dan olygyddiaeth Michael Parnell."),
   "https://www.serenbooks.com/?p=11657")

_c("f2b-parthian-atbt", ("Parthian, Library of Wales", "Parthian, Llyfrgell Cymru"), "All Things Betray Thee",
   ("Parthian Books, Library of Wales series, with a foreword by Raymond Williams",
    "Parthian Books, cyfres Library of Wales, gyda rhagair gan Raymond Williams"),
   ("The novel captures South Wales in the 1830s, the years of the Merthyr and Newport risings: as the new foundries "
    "enter their first decline, a travelling harpist from the rural north comes to one of the new towns and finds his "
    "friends caught in a hard-fought industrial dispute; the New York Times called it ‘a remarkable achievement’.",
    "Mae’r nofel yn darlunio De Cymru yn y 1830au, blynyddoedd gwrthryfeloedd Merthyr a Chasnewydd: wrth i’r ffowndrïau "
    "newydd ddechrau dirywio, daw telynor crwydrol o gefn gwlad y gogledd i un o’r trefi newydd a chael ei ffrindiau yng "
    "nghanol anghydfod diwydiannol caled; galwodd y New York Times hi’n ‘gamp ryfeddol’."),
   "https://www.parthianbooks.com/products/all-things-betray-thee")

_c("f2b-parthian-dp", ("Parthian, Library of Wales", "Parthian, Llyfrgell Cymru"), "The Dark Philosophers",
   ("Parthian Books, Library of Wales series", "Parthian Books, cyfres Library of Wales"),
   ("Three novellas written in 1946, Oscar, Simeon and The Dark Philosophers, in which the philosophers gather in an "
    "Italian café; the New York Herald Tribune wrote in 1947 that ‘Thomas Hardy met Damon Runyon over a loving cup of "
    "small beer’.",
    "Tair nofelig a ysgrifennwyd yn 1946, Oscar, Simeon a The Dark Philosophers, lle mae’r athronwyr yn ymgynnull "
    "mewn caffi Eidalaidd; ysgrifennodd y New York Herald Tribune yn 1947 fod ‘Thomas Hardy wedi cwrdd â Damon Runyon "
    "dros gwpan cariad o gwrw bach’."),
   "https://www.parthianbooks.com/products/the-dark-philosophers")

_c("f2b-ifd-milland", ("International Dictionary of Films", "International Dictionary of Films"), "Milland, Ray",
   ("International Dictionary of Films and Filmmakers (Gale), via Encyclopedia.com",
    "International Dictionary of Films and Filmmakers (Gale), drwy Encyclopedia.com"),
   ("Born in Neath on 3 January 1907; Household Cavalry 1925–28; film debut 1929; Paramount contract 1934–53, "
    "averaging five features a year through the 1930s, most often with Mitchell Leisen and John Farrow; entertained "
    "the troops in the South Pacific in 1944; Best Actor at the Academy Awards, the New York Film Critics and Cannes "
    "for The Lost Weekend; over sixty feature films before that Oscar; The Uninvited and Ministry of Fear (1944), The "
    "Big Clock (1948), Alias Nick Beale (1949); television in Meet Mr. McNutley (1953–54, later The Ray Milland Show), "
    "Trails West (1958), Markham (1959–60) and Rich Man, Poor Man (1976); Roger Corman’s Premature Burial (1962) and "
    "The Man with the X-Ray Eyes (1963); directed A Man Alone, Lisbon, The Safecracker, Panic in Year Zero and "
    "Hostile Witness (1967); later films include Love Story (1970), Escape to Witch Mountain (1975), The Last Tycoon "
    "(1976) and Oliver’s Story (1978).",
    "Ganed yng Nghastell-nedd ar 3 Ionawr 1907; y Household Cavalry 1925–28; ei ffilm gyntaf 1929; cytundeb â "
    "Paramount 1934–53, gan wneud pum ffilm y flwyddyn ar gyfartaledd drwy’r 1930au, yn amlaf gyda Mitchell Leisen a "
    "John Farrow; diddanodd y milwyr yn Ne’r Môr Tawel yn 1944; Actor Gorau yng Ngwobrau’r Academi, gan Feirniaid "
    "Ffilm Efrog Newydd ac yn Cannes am The Lost Weekend; dros drigain o ffilmiau cyn yr Oscar hwnnw; The Uninvited a "
    "Ministry of Fear (1944), The Big Clock (1948), Alias Nick Beale (1949); teledu yn Meet Mr. McNutley (1953–54, "
    "wedyn The Ray Milland Show), Trails West (1958), Markham (1959–60) a Rich Man, Poor Man (1976); Premature Burial "
    "(1962) a The Man with the X-Ray Eyes (1963) Roger Corman; cyfarwyddodd A Man Alone, Lisbon, The Safecracker, "
    "Panic in Year Zero a Hostile Witness (1967); ymhlith ei ffilmiau diweddarach mae Love Story (1970), Escape to "
    "Witch Mountain (1975), The Last Tycoon (1976) ac Oliver’s Story (1978)."),
   "https://www.encyclopedia.com/movies/dictionaries-thesauruses-pictures-and-press-releases/milland-ray")

_c("f2b-bcg-brydon", ("British Comedy Guide", "British Comedy Guide"), "Rob Brydon: credits",
   ("British Comedy Guide", "British Comedy Guide"),
   ("Welsh actor, writer, executive producer, stand-up comedian and presenter, director of Small Man Productions; "
    "credits include Supernova (2005), A Cock and Bull Story (2006, as Toby Shandy), Rob Brydon’s Annually Retentive "
    "(2006–07, creator and writer), Gavin & Stacey from series 1 (2007) to The Finale (2024), The Rob Brydon Show "
    "(2010–12, host and writer, with guests such as Sir Tom Jones), the stand-up show Rob Brydon: I Am Standing Up "
    "(2017), guest spots on I’m Sorry I Haven’t a Clue (2007, 2012) and QI (2012), host of an episode of Tonight at the London Palladium (2014), Max Boyce at 80 (2023), My Lady Jane (2024, Lord Dudley), Barry Humphries: Gloriously Uncut (2024, host), "
    "Would I Lie to You? to series 19 (2026) and The Trip to the Northern Lights (2026).",
    "Actor, awdur, cynhyrchydd gweithredol, digrifwr stand-yp a chyflwynydd o Gymro, cyfarwyddwr Small Man Productions; "
    "ymhlith ei waith mae Supernova (2005), A Cock and Bull Story (2006, fel Toby Shandy), Rob Brydon’s Annually "
    "Retentive (2006–07, crëwr ac awdur), Gavin & Stacey o’r gyfres gyntaf (2007) hyd The Finale (2024), The Rob "
    "Brydon Show (2010–12, cyflwynydd ac awdur, gyda gwesteion fel Syr Tom Jones), y sioe stand-yp Rob Brydon: I Am "
    "Standing Up (2017), gwestai ar I’m Sorry I Haven’t a Clue (2007, 2012) a QI (2012), cyflwynydd un rhaglen o Tonight at the London Palladium (2014), Max Boyce at 80 (2023), My Lady Jane (2024, Arglwydd Dudley), Barry Humphries: Gloriously "
    "Uncut (2024, cyflwynydd), Would I Lie to You? hyd y bedwaredd gyfres ar bymtheg (2026) a The Trip to the "
    "Northern Lights (2026)."),
   "https://www.comedy.co.uk/people/rob_brydon/")

_c("f2b-lyte-silex", ("Lyte, 1847", "Lyte, 1847"),
   "Silex Scintillans: Sacred Poems and Private Ejaculations, with a memoir by H. F. Lyte",
   ("Henry Vaughan, ed. H. F. Lyte, William Pickering, London, 1847 (Internet Archive)",
    "Henry Vaughan, gol. H. F. Lyte, William Pickering, Llundain, 1847 (Internet Archive)"),
   ("Lyte’s memoir: Silex Scintillans, ‘Sparks from the flintstone’, was printed in London in 1650 and held only the "
    "first of the two parts later published together; the volume of 1655 added a second part almost equal to the first "
    "and a preface. In the preface Vaughan names ‘Mr. George Herbert, whose holy life and verse gained many pious "
    "Converts, of whom I am the least’. The poems include The Retreate (‘Happy those early dayes, when I / Shin’d in my "
    "Angell-infancy’, with its ‘shadows of eternity’), Peace (‘My Soul, there is a Countrie / Afar beyond the stars’) "
    "and ‘They are all gone into the world of light!’",
    "Cofiant Lyte: argraffwyd Silex Scintillans, ‘Gwreichion o’r gallestr’, yn Llundain yn 1650, ac nid oedd ynddo ond "
    "y gyntaf o’r ddwy ran a gyhoeddwyd ynghyd wedyn; ychwanegodd cyfrol 1655 ail ran bron cyhyd â’r gyntaf, a "
    "rhagair. Yn y rhagair mae Vaughan yn enwi George Herbert, ‘y bu ei fuchedd sanctaidd a’i ganu yn fodd i droi "
    "llawer, a minnau’r lleiaf ohonynt’. Ymhlith y cerddi mae The Retreate, Peace a ‘They are all gone into the world "
    "of light!’"),
   "https://archive.org/details/silexscintillans00vau")

_c("f2b-dwb-vaughan", ("DWB", "Y Bywgraffiadur"), "Vaughan, Henry (1621–1695), poet",
   ("Herbert Gladstone Wright, Dictionary of Welsh Biography, National Library of Wales",
    "Herbert Gladstone Wright, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Lists his chief works, Poems 1646, Silex Scintillans 1650, Olor Iscanus 1651, The Mount of Olives 1652, Flores "
    "Solitudinis 1654 and Thalia Rediviva 1678; there is reason to think he fought for the king; he anticipates "
    "Wordsworth; his twin Thomas entered Jesus College, Oxford, in 1638, published some eight books as Eugenius "
    "Philalethes, and wrote poetry in Latin and in Welsh.",
    "Rhestra ei brif weithiau, Poems 1646, Silex Scintillans 1650, Olor Iscanus 1651, The Mount of Olives 1652, Flores "
    "Solitudinis 1654 a Thalia Rediviva 1678; mae lle i gredu iddo ymladd dros y brenin; mae’n rhagflaenu Wordsworth; "
    "aeth ei efell Thomas i Goleg Iesu, Rhydychen, yn 1638, cyhoeddodd ryw wyth llyfr dan yr enw Eugenius "
    "Philalethes, ac ysgrifennodd farddoniaeth yn Lladin ac yn Gymraeg."),
   "https://biography.wales/article/s-VAUG-HEN-1621")

_c("f2b-dwb-harris", ("DWB", "Y Bywgraffiadur"), "Harris, Howell (1714–1773), religious reformer",
   ("Gomer Morgan Roberts, Dictionary of Welsh Biography, National Library of Wales",
    "Gomer Morgan Roberts, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("In 1742 the Welsh reformers and their societies formed an Association, in alliance with the Methodist movement "
    "in England; on 18 May 1744 Harris married Anne, daughter of John Williams of Ysgrîn, Radnorshire; in 1752 he "
    "settled at Trefeca and founded the ‘Family’, with buildings on a large scale and many trades; he was one of the "
    "founders of the Brecknockshire Agricultural Society (1755), the first of its kind in Wales; in 1762 he went back "
    "to the Associations; he supported the countess of Huntingdon, who in 1768 built a college at Trefeca-isaf for "
    "training preachers; his hymns appear in Llyfr o Hymneu o Waith Amryw Awdwyr (1740); the Trefeca press printed his "
    "last testimony in 1774 and the ‘Family’ made his autobiography from his diaries (1791; Welsh 1792).",
    "Yn 1742 ffurfiodd y diwygwyr Cymreig a’u seiadau Gymdeithasfa, mewn cynghrair â’r mudiad Methodistaidd yn "
    "Lloegr; ar 18 Mai 1744 priododd Harris ag Anne, merch John Williams o Ysgrîn, sir Faesyfed; yn 1752 ymsefydlodd "
    "yn Nhrefeca a sefydlu’r ‘Teulu’, gydag adeiladau helaeth a llawer o grefftau; roedd yn un o sylfaenwyr "
    "Cymdeithas Amaethyddol Brycheiniog (1755), y gyntaf o’i bath yng Nghymru; yn 1762 dychwelodd i’r "
    "Cymdeithasfaoedd; cefnogodd iarlles Huntingdon, a gododd goleg yn Nhrefeca-isaf yn 1768 i hyfforddi "
    "pregethwyr; mae ei emynau yn Llyfr o Hymneu o Waith Amryw Awdwyr (1740); argraffodd gwasg Trefeca ei dystiolaeth "
    "olaf yn 1774, a lluniodd y ‘Teulu’ ei hunangofiant o’i ddyddiaduron (1791; Cymraeg 1792)."),
   "https://biography.wales/article/s-HARR-HOW-1714")

_c("f2b-pcw-blitz", ("People’s Collection Wales", "Casgliad y Werin Cymru"), "Swansea’s ‘Three Day Blitz’",
   ("People’s Collection Wales (Gathering the Jewels)", "Casgliad y Werin Cymru (Casglu’r Tlysau)"),
   ("In Wales it was Swansea that was worst hit; hundreds of people lost their homes in the raid and several important "
    "buildings were destroyed, among them a number of schools; afterwards Swansea was declared an evacuation area and "
    "its children were sent to the countryside; after the war the town centre was rebuilt, and though some pre-war "
    "buildings can still be seen, the centre is mainly of post-war buildings.",
    "Yng Nghymru, Abertawe a gafodd y gwaethaf; collodd cannoedd o bobl eu cartrefi yn y cyrch a dinistriwyd sawl adeilad "
    "pwysig, yn eu plith nifer o ysgolion; wedyn cyhoeddwyd Abertawe yn ardal wacáu ac anfonwyd ei phlant i gefn "
    "gwlad; ar ôl y rhyfel ailadeiladwyd canol y dref, ac er bod rhai adeiladau o cyn y rhyfel i’w gweld o hyd, "
    "adeiladau wedi’r rhyfel yw’r canol yn bennaf."),
   "https://peoplescollection.wales/content/swanseas-three-day-blitz")

_c("f2b-nation-market", ("Nation.Cymru", "Nation.Cymru"), "Postcard from Swansea Market",
   ("Sarah Morgan Jones, Nation.Cymru", "Sarah Morgan Jones, Nation.Cymru"),
   ("The market stands on a site of market trading for nearly two hundred years, rebuilt and reborn after the blitz "
    "of 1941; some stalls have been there since its post-war rebuilding in 1961, and cockles and laverbread are still "
    "sold there.",
    "Saif y farchnad ar safle lle bu masnachu ers bron i ddau gan mlynedd, wedi’i hailadeiladu a’i haileni ar ôl blitz "
    "1941; mae rhai stondinau yno ers ei hailadeiladu wedi’r rhyfel yn 1961, a gwerthir cocos a bara lawr yno o hyd."),
   "https://nation.cymru/feature/postcard-from-swansea-market")

_c("f2b-lewis-kenvig", ("Lewis, 1849", "Lewis, 1849"), "Kenvig (Cefn-y-figyn), Lower",
   ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online"),
   ("Lewis derives the name from its place on a ridge above a bog; Fitz-Hamon kept Kenfig for himself; the younger "
    "Despenser won it a new charter under Edward II; its charter was confirmed by Thomas le Despencer in 1360 and "
    "renewed in 1396 and 1423; the Annales Marganenses record a Welsh attack in 1232; in 1849 it was governed by a "
    "constable of the castle, a portreeve, aldermen, a recorder, a hayward, two ale-tasters and burgesses, who had "
    "common pasture on the wastes; two fairs of eight days each, from Whit-Tuesday and from the eve of St James; before "
    "1832 it shared a member of Parliament with Cardiff, Aberavon, Cowbridge, Llantrisant, Loughor, Neath and Swansea, "
    "with 230 burgess voters, and afterwards with Swansea, Aberavon, Loughor and Neath; the town hall, built about 1800 "
    "for £400, had a public house below; the lake is nearly two miles round and never salt; tenants gave a day’s "
    "labour a year to plant the sandbanks with marram; the road from Cardiff to Swansea once ran through the town, and "
    "of the castle only part of one tower rose about twelve feet above the sand.",
    "Mae Lewis yn tarddu’r enw o’i safle ar gefn uwchben cors; cadwodd Fitz-Hamon Gynffig iddo’i hun; cafodd y "
    "Despenser ieuengaf siarter newydd iddi dan Edward II; cadarnhawyd ei siarter gan Thomas le Despencer yn 1360 a’i "
    "hadnewyddu yn 1396 a 1423; mae Annales Marganenses yn cofnodi ymosodiad Cymreig yn 1232; yn 1849 fe’i "
    "llywodraethid gan gwnstabl y castell, porthfaer, henaduriaid, cofiadur, heiward, dau brofwr cwrw a "
    "bwrdeisiaid, a chanddynt borfa gyffredin ar y tiroedd gwyllt; dwy ffair o wyth niwrnod, o ddydd Mawrth y Sulgwyn "
    "ac o noswyl Sant Iago; cyn 1832 rhannai aelod seneddol â Chaerdydd, Aberafan, y Bont-faen, Llantrisant, "
    "Casllwchwr, Castell-nedd ac Abertawe, gyda 230 o bleidleiswyr bwrdais, ac wedyn ag Abertawe, Aberafan, Casllwchwr "
    "a Chastell-nedd; codwyd neuadd y dref tua 1800 am £400, gyda thafarn oddi tani; mae’r llyn bron i ddwy filltir o "
    "amgylch a byth yn hallt; rhoddai tenantiaid ddiwrnod o lafur bob blwyddyn i blannu moresg ar y twyni; rhedai’r "
    "ffordd o Gaerdydd i Abertawe drwy’r dref gynt, ac o’r castell dim ond rhan o un tŵr a godai ryw ddeuddeg troedfedd "
    "uwchben y tywod."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp445-456")

_c("f2b-hendon-williams", ("David Hendon, RKG Snooker", "David Hendon, RKG Snooker"),
   "Mark Williams: a genuine people’s champion",
   ("David Hendon, snooker commentator and journalist, RKG Snooker", "David Hendon, sylwebydd a newyddiadurwr snwcer, RKG Snooker"),
   ("In 1975 Cwm was a mining village a few miles from Ebbw Vale, and his father was a miner; as a boy he had sixteen "
    "boxing bouts and won them all, then chose snooker; he learned on the full-sized tables of the Emporium in Bargoed; "
    "his first major title was the 1996 Welsh Open, a few weeks before his twenty-first birthday, then the Grand Prix "
    "and the British Open, where he beat Stephen Hendry 9–2; he won the 1998 Masters on a re-spotted black; in the "
    "2000 semi-final he came back from 14–10 down to beat John Higgins 17–15, and in the final from 13–7 down to beat "
    "Matthew Stevens 18–16, champion at twenty-five, and celebrated with a glass of milk; in 2017, at forty-two, his "
    "wife Joanne persuaded him to carry on, and with the SightRight technique, through his friend Lee Walker, he won "
    "the 2017 Northern Ireland Open and the German Masters before his third world title.",
    "Yn 1975 pentref glofaol oedd Cwm ychydig filltiroedd o Lynebwy, a glöwr oedd ei dad; yn fachgen bu mewn un "
    "ornest focsio ar bymtheg a’u hennill i gyd, cyn dewis snwcer; dysgodd ar fyrddau llawn maint yr Emporium ym "
    "Margod; ei deitl mawr cyntaf oedd Agored Cymru 1996, ychydig wythnosau cyn ei ben-blwydd yn un ar hugain, wedyn y "
    "Grand Prix a’r British Open, lle curodd Stephen Hendry 9–2; enillodd y Masters yn 1998 ar ddu a ailosodwyd; yn "
    "rownd gynderfynol 2000 daeth yn ôl o 14–10 i lawr i guro John Higgins 17–15, ac yn y rownd derfynol o 13–7 i "
    "lawr i guro Matthew Stevens 18–16, yn bencampwr yn bump ar hugain, a dathlodd â gwydraid o laeth; yn 2017, yn "
    "bedwar deg dau, perswadiodd ei wraig Joanne ef i ddal ati, a chyda thechneg SightRight, drwy ei gyfaill Lee "
    "Walker, enillodd Agored Gogledd Iwerddon 2017 a’r German Masters cyn ei drydydd teitl byd."),
   "https://www.rkgsnooker.com/news/mark-williams-a-genuine-people-s-champion/news-1665")

_c("f2b-snookerorg-williams", ("Snooker.org", "Snooker.org"), "Mark J Williams, MBE (Wales)",
   ("Snooker.org player profile", "Proffil chwaraewr Snooker.org"),
   ("Nicknamed ‘Sprog’; turned professional in 1992; world number one in 2000–01, 2003 and 2011; 27 ranking titles, "
    "among them the Welsh Open in 1996 and 1999, the Thailand Masters in 1999, 2000 and 2002, the China Open in 2002, "
    "2006 and 2010, the British Open in 1997, 2021 and 2023, the Tour Championship in 2024 and the Xi’an Grand Prix in "
    "2025; in 1998–99 he won three ranking titles in one season, the fourth player ever to do so; maximum breaks at the "
    "2005 World Championship and in 2010; he shares the record of sixteen centuries in one tournament, made at the 2022 "
    "World Championship; he also won the Seniors World Championship in 2015 and the Champion of Champions in 2024.",
    "Y llysenw ‘Sprog’; troes yn broffesiynol yn 1992; rhif un y byd yn 2000–01, 2003 a 2011; 27 o deitlau detholion, "
    "yn eu plith Agored Cymru yn 1996 a 1999, Meistri Gwlad Thai yn 1999, 2000 a 2002, Agored Tsieina yn 2002, 2006 a "
    "2010, y British Open yn 1997, 2021 a 2023, y Tour Championship yn 2024 a Grand Prix Xi’an yn 2025; yn 1998–99 "
    "enillodd dri theitl detholion mewn un tymor, y pedwerydd chwaraewr erioed i wneud hynny; brêc uchaf posibl ym "
    "Mhencampwriaeth y Byd 2005 ac yn 2010; mae’n rhannu’r record o un cant ar bymtheg mewn un twrnamaint, a wnaed ym "
    "Mhencampwriaeth y Byd 2022; enillodd hefyd Bencampwriaeth y Byd i’r Hŷn yn 2015 a Champion of Champions yn 2024."),
   "https://www.snooker.org/plr/bio/mwilliams.shtml")


# ---------------------------------------------------------------- the Book of Aneirin
ADD["book:aneirin"] = dict(
    en=[
        "## The men who rode to Catraeth",
        "Its owners prized the book for the sake of the poem inside it. That poem is not one long story but a chain of stanzas, each one an elegy for a man of the war band. The very first, as William Skene put it into English in 1868, praises a young warrior on a swift, thick-maned horse, with a light broad shield, a bright blue sword, golden spurs and ermine, the ‘beloved friend of Owain’ and ‘the only son of Marro’. ‘Sooner hadst thou gone to the bloody bier than to the nuptial feast,’ the poet tells him, and promises to celebrate him in praise instead.[[cite:f2b-skene-gododin]]",
        "Stanza after stanza takes up the same refrain: ‘The men went to Catraeth, fed with mead.’ The feast in the hall of Mynyddog was their pledge, and the poem counts the cost of it again and again. One stanza asks whether there ever came from the Britons ‘a better man than Cynon’; another mourns that ‘out of three hundred but one man returned’.[[cite:f2b-skene-gododin]] The men are named one by one, so that their names have lived for fourteen centuries in the mouths of the Welsh.",
        "## A warrior and Arthur",
        "In one stanza the poet praises a warrior who pierced more than three hundred of the foe, who was worthy to lead an army and who fed his horses on barley in winter. Then he gives him the highest praise he knows. In Skene’s English: ‘He was an Arthur in the midst of the exhausting conflict.’[[cite:f2b-skene-gododin]] So, in a poem of the Old North that this book has kept, King Arthur is already the measure against which the bravest of the Britons were judged.",
        "## The three who came home",
        "The Gwarchan of Cynfelyn, one of the songs the second scribe copied after the Gododin, tells the end of the story. Of all who hastened to Catraeth from the mead of the cup-bearers, ‘three only returned, Cynon, and Cadreith, and Cadlew of Cadnant’. The poet was spared too, and his ransom, the song says, was paid ‘of pure gold, and steel, and silver’.[[cite:f2b-skene-gododin]] It is this survivor’s voice, grieving and proud, that runs through every page of the book.",
        "Beside these songs of war the book keeps Pais Dinogad, where the coat of the child Dinogad is ‘made of the speckled skins of young wolves’, and his father goes out to hunt with his spear on his shoulder and calls to his dogs.[[cite:f2b-skene-gododin]] It is a gentle picture of home among the elegies for the fallen.",
        "## Aneirin among the first poets",
        "Aneirin was remembered as one of the first great poets of the Britons. The History of the Britons, written in Wales in the ninth century, names Neirin with Talhaearn, Taliesin, Bluchbard and Cian among the poets who were famed in the age of Ida of Bernicia.[[cite:ho-hb]] Taliesin himself names him: in a poem to Urien of Rheged in the Book of Taliesin, the poet speaks of ‘Aneurin the poet with the flowing song’.[[cite:f2b-skene-gododin]] The two great poets of the Old North are joined in the books of Wales, as they are in the Triads.",
        "## Skene and the Four Ancient Books",
        "It was the Scottish historian William Forbes Skene who first set this book beside the Black Book of Carmarthen, the Book of Taliesin and the Red Book of Hergest and called them together the Four Ancient Books of Wales. His two volumes of 1868 printed the Welsh text of the Gododin with an English version by the Welsh scholars who worked with him, opening with the book’s own first line, ‘This is the Gododin. Aneurin composed it.’[[cite:f2b-skene-gododin]] From then on the Book of Aneirin, still in private hands, was known to readers far beyond Wales, until it came home to Cardiff in 1896.[[cite:nlw-aneirin]]",
    ],
    cy=[
        "## Y gwŷr a aeth i Gatraeth",
        "Trysorai ei berchnogion y llyfr er mwyn y gerdd oedd ynddo. Nid un stori hir yw’r gerdd honno ond cadwyn o benillion, pob un yn farwnad i un o wŷr y fintai. Mae’r cyntaf oll, fel y rhoddodd William Skene ef yn Saesneg yn 1868, yn moli rhyfelwr ifanc ar farch cyflym, myngus, gyda tharian ysgafn lydan, cleddyf glas disglair, ysbardunau aur ac ermin, ‘cyfaill annwyl Owain’ ac ‘unig fab Marro’. ‘Cynt yr aethost i elor waedlyd nag i wledd briodas,’ medd y bardd wrtho, ac mae’n addo ei glodfori ar gân yn hytrach.[[cite:f2b-skene-gododin]]",
        "Mae pennill ar ôl pennill yn codi’r un byrdwn: ‘Gwŷr a aeth Gatraeth, yn fedd eu porthant.’ Y wledd yn neuadd Mynyddog oedd eu gwystl, ac mae’r gerdd yn cyfrif ei chost dro ar ôl tro. Mae un pennill yn gofyn a ddaeth erioed o blith y Brythoniaid ‘ŵr gwell na Chynon’; mae un arall yn galaru ‘o drichant, dim ond un gŵr a ddychwelodd’.[[cite:f2b-skene-gododin]] Enwir y gwŷr fesul un, fel bod eu henwau wedi byw am bedair canrif ar ddeg ar wefusau’r Cymry.",
        "## Rhyfelwr ac Arthur",
        "Mewn un pennill mae’r bardd yn moli rhyfelwr a drywanodd fwy na thrichant o’r gelyn, a oedd yn deilwng i arwain byddin ac a borthai ei feirch ar haidd yn y gaeaf. Yna mae’n rhoi iddo’r clod uchaf a wyddai. Yn Saesneg Skene: ‘Roedd yn Arthur yng nghanol y frwydr flinedig.’[[cite:f2b-skene-gododin]] Felly, mewn cerdd o’r Hen Ogledd a gadwyd gan y llyfr hwn, mae’r Brenin Arthur eisoes yn llinyn mesur i ddewraf y Brythoniaid.",
        "## Y tri a ddaeth adref",
        "Mae Gwarchan Cynfelyn, un o’r caneuon a gopïodd yr ail gopïydd ar ôl y Gododdin, yn adrodd diwedd yr hanes. O bawb a frysiodd i Gatraeth o fedd y gweinyddion, ‘dim ond tri a ddychwelodd, Cynon a Chadreith a Chadlew o Gadnant’. Arbedwyd y bardd hefyd, a thalwyd ei bridwerth, medd y gân, ‘o aur pur, a dur, ac arian’.[[cite:f2b-skene-gododin]] Llais y goroeswr hwn, yn galaru ac yn falch, sy’n rhedeg drwy bob tudalen o’r llyfr.",
        "Ochr yn ochr â’r caneuon rhyfel hyn mae’r llyfr yn cadw Pais Dinogad, lle mae pais y plentyn Dinogad ‘o grwyn bleiddiaid ifainc brith’, a’i dad yn mynd allan i hela â’i waywffon ar ei ysgwydd ac yn galw ar ei gŵn.[[cite:f2b-skene-gododin]] Darlun tyner o’r cartref yw hwn ymhlith y marwnadau i’r rhai a laddwyd.",
        "## Aneirin ymhlith y beirdd cyntaf",
        "Cofid Aneirin fel un o feirdd mawr cyntaf y Brythoniaid. Mae Hanes y Brythoniaid, a ysgrifennwyd yng Nghymru yn y nawfed ganrif, yn enwi Neirin gyda Thalhaearn, Taliesin, Bluchbard a Chian ymhlith y beirdd a oedd yn enwog yn oes Ida o Fryneich.[[cite:ho-hb]] Mae Taliesin ei hun yn ei enwi: mewn cerdd i Urien Rheged yn Llyfr Taliesin, mae’r bardd yn sôn am ‘Aneirin Gwawdrydd’, y bardd â’r gân lifeiriol.[[cite:f2b-skene-gododin]] Mae dau fardd mawr yr Hen Ogledd ynghyd yn llyfrau Cymru, fel y maent yn y Trioedd.",
        "## Skene a’r Pedwar Llyfr Hynafol",
        "Yr hanesydd o Albanwr William Forbes Skene a osododd y llyfr hwn gyntaf ochr yn ochr â Llyfr Du Caerfyrddin, Llyfr Taliesin a Llyfr Coch Hergest a’u galw gyda’i gilydd yn Bedwar Llyfr Hynafol Cymru. Argraffodd ei ddwy gyfrol yn 1868 destun Cymraeg y Gododdin gyda fersiwn Saesneg gan yr ysgolheigion Cymreig a fu’n gweithio gydag ef, gan agor â llinell gyntaf y llyfr ei hun, ‘Hwn yw y Gododdin. Aneirin a’i canodd.’[[cite:f2b-skene-gododin]] O hynny ymlaen roedd Llyfr Aneirin, a oedd o hyd mewn dwylo preifat, yn hysbys i ddarllenwyr ymhell y tu hwnt i Gymru, nes iddo ddod adref i Gaerdydd yn 1896.[[cite:nlw-aneirin]]",
    ],
)


# ---------------------------------------------------------------- Gwyn Thomas
ADD["person:gwyn-thomas"] = dict(
    en=[
        "## The Dark Philosophers",
        "Long before the stage, the radio and the chat shows, there was the schoolmaster who wrote in the evenings. Gwyn Thomas wrote his first great book in 1946, while he was still teaching. The Dark Philosophers is made of three short novels, Oscar, Simeon and The Dark Philosophers itself, in which a group of valley men gather in an Italian café to talk and plan and tell their story. It crossed the Atlantic at once. In 1947 the New York Herald Tribune summed up its mix of tragedy and comedy in a single line: ‘Thomas Hardy met Damon Runyon over a loving cup of small beer.’[[cite:f2b-parthian-dp]]",
        "That mix was his gift. He wrote of the hardest years of the coalfield, years he had grown up in, and yet his pages are full of jokes, long rolling sentences and the backchat of men on street corners. The café of the philosophers belongs to the Rhondda of his boyhood, where the Italian cafés were a warm meeting place for people who had little money and a great deal to say.",
        "## All Things Betray Thee",
        "If The Dark Philosophers was the valleys of his own day, his next great book looked back to how those valleys began. In 1949 he went back a century, to the birth of the industrial valleys. All Things Betray Thee is set in South Wales in the 1830s, the years of the Merthyr and Newport risings. As the newly built foundries enter their first decline, a travelling harpist from the rural north comes to one of the new iron towns and finds his old friends caught up in a bitter dispute with the masters, a struggle that soon runs out of control.[[cite:f2b-parthian-atbt]]",
        "The harpist is the old Wales of the hills, and the ironworks are the new Wales of the furnace, and the book is about what happens when the two meet. The New York Times called it ‘a remarkable achievement’. Many years later it was chosen for the Library of Wales, the series that keeps the great Welsh books in English in print, with a foreword by Raymond Williams of Pandy.[[cite:f2b-parthian-atbt]]",
        "## The greatest talker in the world",
        "The same gift for talk that filled his novels made him a star when he turned to broadcasting. A former schoolmaster turned novelist turned programme maker, by the end of his life Gwyn Thomas was admired as a novelist, a playwright, a broadcaster and a storyteller all at once, and he was a much-loved columnist in Punch. He was once described as ‘the greatest talker in the world’. On television he was a veteran of The Brains Trust and of Tonight, where his quick mind and Rhondda wit made him a favourite with viewers all over Britain.[[cite:f2b-seren-gwyn]]",
        "He could be serious too. When the disaster struck Aberfan in October 1966, he was among those who spoke for Wales on the air, and he was remembered as a moving commentator on that terrible day.[[cite:f2b-seren-gwyn]] His friends came from the stage and screen of the valleys he loved: Richard Burton, Stanley Baker and Donald Houston, all sons of the South Wales coalfield.[[cite:f2b-seren-gwyn]]",
        "## His voice lives on",
        "Gwyn Thomas died in 1981, but the talker did not fall silent. After his death his friend and biographer Michael Parnell gathered his best short stories into a book, still published today by Seren of Bridgend.[[cite:f2b-seren-gwyn]] With The Dark Philosophers and All Things Betray Thee in the Library of Wales, readers can still hear the voice of the boy from Cymmer who turned the talk of the valleys into literature.[[cite:f2b-parthian-dp,f2b-parthian-atbt]]",
    ],
    cy=[
        "## The Dark Philosophers",
        "Ymhell cyn y llwyfan, y radio a’r sioeau sgwrsio, roedd yr ysgolfeistr a ysgrifennai gyda’r nos. Ysgrifennodd Gwyn Thomas ei lyfr mawr cyntaf yn 1946, pan oedd yn dal i ddysgu. Tair nofel fer yw The Dark Philosophers, Oscar, Simeon a The Dark Philosophers ei hun, lle mae criw o ddynion y cwm yn ymgynnull mewn caffi Eidalaidd i siarad a chynllunio ac adrodd eu hanes. Croesodd yr Iwerydd ar unwaith. Yn 1947 crynhodd y New York Herald Tribune ei gymysgedd o drasiedi a chomedi mewn un llinell: ‘Cyfarfu Thomas Hardy â Damon Runyon dros gwpan cariad o gwrw bach.’[[cite:f2b-parthian-dp]]",
        "Y cymysgedd hwnnw oedd ei ddawn. Ysgrifennodd am flynyddoedd caletaf maes y glo, blynyddoedd ei fagwraeth ei hun, ac eto mae ei dudalennau’n llawn jôcs, brawddegau hir treiglol a thynnu coes dynion ar gorneli’r strydoedd. Mae caffi’r athronwyr yn perthyn i Rondda ei blentyndod, lle roedd y caffis Eidalaidd yn fan cyfarfod cynnes i bobl heb fawr o arian a llawer iawn i’w ddweud.",
        "## All Things Betray Thee",
        "Os cymoedd ei oes ei hun oedd The Dark Philosophers, edrychodd ei lyfr mawr nesaf yn ôl at sut y dechreuodd y cymoedd hynny. Yn 1949 aeth yn ôl ganrif, at eni’r cymoedd diwydiannol. Mae All Things Betray Thee wedi’i gosod yn Ne Cymru yn y 1830au, blynyddoedd gwrthryfeloedd Merthyr a Chasnewydd. Wrth i’r ffowndrïau newydd ddechrau dirywio am y tro cyntaf, daw telynor crwydrol o gefn gwlad y gogledd i un o’r trefi haearn newydd a chael ei hen ffrindiau ynghanol anghydfod chwerw â’r meistri, brwydr sy’n mynd yn fuan y tu hwnt i bob rheolaeth.[[cite:f2b-parthian-atbt]]",
        "Y telynor yw hen Gymru’r bryniau, a’r gweithfeydd haearn yw Cymru newydd y ffwrnais, ac mae’r llyfr yn sôn am yr hyn sy’n digwydd pan fo’r ddwy’n cwrdd. Galwodd y New York Times hi’n ‘gamp ryfeddol’. Flynyddoedd lawer wedyn fe’i dewiswyd ar gyfer Llyfrgell Cymru, y gyfres sy’n cadw llyfrau Saesneg mawr Cymru mewn print, gyda rhagair gan Raymond Williams o Bandy.[[cite:f2b-parthian-atbt]]",
        "## Siaradwr gorau’r byd",
        "Gwnaeth yr un ddawn siarad a lanwai ei nofelau ef yn seren pan drodd at ddarlledu. Yn gyn-ysgolfeistr a droes yn nofelydd ac yna’n wneuthurwr rhaglenni, erbyn diwedd ei oes roedd Gwyn Thomas yn cael ei edmygu fel nofelydd, dramodydd, darlledwr a storïwr ar yr un pryd, ac roedd yn golofnydd hoff iawn yn Punch. Fe’i disgrifiwyd unwaith fel ‘siaradwr gorau’r byd’. Ar y teledu roedd yn hen law ar The Brains Trust ac ar Tonight, lle gwnaeth ei feddwl chwim a’i ffraethineb Rhonddaidd ef yn ffefryn gyda gwylwyr ledled Prydain.[[cite:f2b-seren-gwyn]]",
        "Gallai fod yn ddifrifol hefyd. Pan drawodd y drychineb Aberfan ym mis Hydref 1966, roedd ymhlith y rhai a siaradodd dros Gymru ar yr awyr, a chofir amdano fel sylwebydd teimladwy ar y diwrnod ofnadwy hwnnw.[[cite:f2b-seren-gwyn]] Daeth ei gyfeillion o lwyfan a sgrin y cymoedd a garai: Richard Burton, Stanley Baker a Donald Houston, pob un yn fab i faes glo’r De.[[cite:f2b-seren-gwyn]]",
        "## Mae ei lais yn fyw",
        "Bu farw Gwyn Thomas yn 1981, ond ni thawodd y siaradwr. Ar ôl ei farw casglodd ei gyfaill a’i gofiannydd Michael Parnell ei straeon byrion gorau yn llyfr, a gyhoeddir hyd heddiw gan Seren o Ben-y-bont ar Ogwr.[[cite:f2b-seren-gwyn]] Gyda The Dark Philosophers ac All Things Betray Thee yn Llyfrgell Cymru, gall darllenwyr glywed o hyd lais y bachgen o’r Cymer a drodd siarad y cymoedd yn llenyddiaeth.[[cite:f2b-parthian-dp,f2b-parthian-atbt]]",
    ],
)


# ---------------------------------------------------------------- Ray Milland
ADD["person:ray-milland"] = dict(
    en=[
        "## Five films a year",
        "Neath remembers the Oscar, but the road to it was a long one, and it went on long after. Ray Milland’s first film part came in 1929, after three years in the Household Cavalry from 1925 to 1928. Paramount signed him in 1934 and kept him for almost twenty years, until 1953, and the studio kept him busy: through the 1930s he made five feature films a year on average.[[cite:f2b-ifd-milland]] He played in comedies such as Easy Living, musicals such as Three Smart Girls, adventures such as Beau Geste and romances in the jungle with Dorothy Lamour. Two directors above all brought out his best, Mitchell Leisen and John Farrow.[[cite:f2b-ifd-milland]]",
        "By the time The Lost Weekend made him the most talked-about actor in America, he had already made more than sixty feature films. The critics who were surprised by that performance had simply not been watching closely, for he had built a large and fine body of work, and he would go on to give performances of growing depth and variety.[[cite:f2b-ifd-milland]]",
        "## The war years",
        "That growing depth showed first in the war years, and 1944 was one of his busiest. He starred in The Uninvited, a ghost story set in a house on the Cornish cliffs, in Lady in the Dark with Ginger Rogers, and as Stephen Neale in Fritz Lang’s Ministry of Fear. That same year he went out to entertain the troops in the South Pacific.[[cite:f2b-ifd-milland]] For The Lost Weekend, as Don Birnam, he was named best actor not only at the Oscars and at Cannes but also by the New York Film Critics.[[cite:f2b-ifd-milland]]",
        "## John Farrow and the thrillers",
        "The Oscar opened every door, and with John Farrow he made some of his strongest films after the war. In The Big Clock of 1948 he plays George Stroud, a magazine editor who is put in charge of hunting for a wanted man, only to find that every clue leads back to himself. In Alias Nick Beale, in 1949, he took the title role. He went on to play the smooth Tom Wendice opposite Grace Kelly in Hitchcock’s Dial M for Murder in 1954. The next year he played the architect Stanford White in The Girl in the Red Velvet Swing, and in 1956 he was Commander David Rudge in High Flight, a film of the young pilots of the RAF.[[cite:f2b-ifd-milland]]",
        "## A star of the small screen",
        "Even while the big films were still coming, he was looking ahead to a new screen. Ray Milland was one of the first great film stars to take television seriously. From 1953 he had his own comedy series, Meet Mr. McNutley, which became The Ray Milland Show. He hosted the western series Trails West in 1958, starred as the investigator Markham in 1959 and 1960, and much later played in the famous mini-series Rich Man, Poor Man in 1976.[[cite:f2b-ifd-milland]]",
        "He directed five films himself, from A Man Alone in 1955 to Hostile Witness in 1967, playing a part in each of them.[[cite:f2b-ifd-milland]] In the 1960s he worked with Roger Corman in Premature Burial and as the scientist of The Man with the X-Ray Eyes. In the 1970s a new generation knew him as Oliver Barrett III, the stern father in Love Story and Oliver’s Story, and from Disney’s Escape to Witch Mountain and Elia Kazan’s The Last Tycoon.[[cite:f2b-ifd-milland]]",
        "From his first part in 1929 to the 1980s he worked for more than half a century, and the boy from Neath ended as one of the longest-serving stars Hollywood ever had.[[cite:f2b-ifd-milland]]",
    ],
    cy=[
        "## Pum ffilm y flwyddyn",
        "Mae Castell-nedd yn cofio’r Oscar, ond hir fu’r ffordd ato, ac aeth yn ei blaen ymhell wedyn. Daeth rhan ffilm gyntaf Ray Milland yn 1929, ar ôl tair blynedd yn y Household Cavalry o 1925 i 1928. Arwyddodd Paramount ef yn 1934 a’i gadw am bron i ugain mlynedd, hyd 1953, ac fe’i cadwyd yn brysur gan y stiwdio: drwy’r 1930au gwnaeth bum ffilm hir y flwyddyn ar gyfartaledd.[[cite:f2b-ifd-milland]] Chwaraeodd mewn comedïau fel Easy Living, sioeau cerdd fel Three Smart Girls, anturiaethau fel Beau Geste a rhamantau yn y jyngl gyda Dorothy Lamour. Dau gyfarwyddwr yn anad neb a ddaeth â’r gorau ohono, Mitchell Leisen a John Farrow.[[cite:f2b-ifd-milland]]",
        "Erbyn i The Lost Weekend ei wneud yr actor y siaradai America fwyaf amdano, roedd eisoes wedi gwneud dros drigain o ffilmiau hir. Nid oedd y beirniaid a synnwyd gan y perfformiad hwnnw wedi bod yn gwylio’n ddigon manwl, oherwydd roedd wedi codi corff mawr a chain o waith, ac âi yn ei flaen i roi perfformiadau o ddyfnder ac amrywiaeth cynyddol.[[cite:f2b-ifd-milland]]",
        "## Blynyddoedd y rhyfel",
        "Yn ystod blynyddoedd y rhyfel y dangoswyd y dyfnder cynyddol hwnnw gyntaf, ac roedd 1944 yn un o’i flynyddoedd prysuraf. Bu’n serennu yn The Uninvited, stori ysbryd wedi’i gosod mewn tŷ ar glogwyni Cernyw, yn Lady in the Dark gyda Ginger Rogers, ac fel Stephen Neale yn Ministry of Fear Fritz Lang. Yr un flwyddyn aeth allan i ddiddanu’r milwyr yn Ne’r Môr Tawel.[[cite:f2b-ifd-milland]] Am The Lost Weekend, fel Don Birnam, fe’i henwyd yn actor gorau nid yn unig yn yr Oscars ac yn Cannes ond hefyd gan Feirniaid Ffilm Efrog Newydd.[[cite:f2b-ifd-milland]]",
        "## John Farrow a’r ffilmiau ias",
        "Agorodd yr Oscar bob drws, a chyda John Farrow gwnaeth rai o’i ffilmiau cryfaf ar ôl y rhyfel. Yn The Big Clock yn 1948 mae’n chwarae George Stroud, golygydd cylchgrawn a roddir yn gyfrifol am chwilio am ddyn y mae’r heddlu ei eisiau, dim ond i ganfod bod pob cliw yn arwain yn ôl ato ef ei hun. Yn Alias Nick Beale, yn 1949, cymerodd y brif ran. Aeth yn ei flaen i chwarae’r llyfn Tom Wendice gyferbyn â Grace Kelly yn Dial M for Murder Hitchcock yn 1954. Y flwyddyn wedyn chwaraeodd y pensaer Stanford White yn The Girl in the Red Velvet Swing, ac yn 1956 ef oedd y Comander David Rudge yn High Flight, ffilm am beilotiaid ifainc yr RAF.[[cite:f2b-ifd-milland]]",
        "## Seren y sgrin fach",
        "Hyd yn oed tra oedd y ffilmiau mawr yn dal i ddod, roedd yn edrych ymlaen at sgrin newydd. Roedd Ray Milland yn un o’r sêr ffilm mawr cyntaf i gymryd y teledu o ddifrif. O 1953 roedd ganddo ei gyfres gomedi ei hun, Meet Mr. McNutley, a ddaeth yn The Ray Milland Show. Cyflwynodd y gyfres gowbois Trails West yn 1958, serennodd fel yr ymchwilydd Markham yn 1959 a 1960, a llawer yn ddiweddarach chwaraeodd yn y gyfres fer enwog Rich Man, Poor Man yn 1976.[[cite:f2b-ifd-milland]]",
        "Cyfarwyddodd bum ffilm ei hun, o A Man Alone yn 1955 hyd Hostile Witness yn 1967, gan chwarae rhan ym mhob un.[[cite:f2b-ifd-milland]] Yn y 1960au bu’n gweithio gyda Roger Corman yn Premature Burial ac fel gwyddonydd The Man with the X-Ray Eyes. Yn y 1970au roedd cenhedlaeth newydd yn ei adnabod fel Oliver Barrett III, y tad llym yn Love Story ac Oliver’s Story, ac o Escape to Witch Mountain Disney a The Last Tycoon Elia Kazan.[[cite:f2b-ifd-milland]]",
        "O’i ran gyntaf yn 1929 hyd y 1980au bu’n gweithio am fwy na hanner canrif, a gorffennodd y bachgen o Gastell-nedd yn un o’r sêr a wasanaethodd Hollywood hiraf erioed.[[cite:f2b-ifd-milland]]",
    ],
)


# ---------------------------------------------------------------- Silex Scintillans
ADD["event:Silex Scintillans"] = dict(
    en=[
        "## Sparks from the flint",
        "Of all the books Vaughan wrote in his quiet valley, the one readers have loved best is the one this page is named for. The title is Latin, and it means ‘the sparkling flint’, or as Vaughan’s Victorian editor put it, ‘sparks from the flintstone’: the hard stone of the heart, struck by God, gives out light. The book was printed in London in 1650, and at first it held only the first of the two parts that were later published together.[[cite:f2b-lyte-silex]] It was the second of his chief books, coming between his Poems of 1646 and Olor Iscanus, ‘the swan of Usk’, of 1651.[[cite:f2b-dwb-vaughan]]",
        "## The Retreate",
        "The light the flint gives out is often the light of memory. Among the first poems in the book is The Retreate, in which Vaughan looks back to his childhood in the Usk valley. ‘Happy those early dayes, when I / Shin’d in my Angell-infancy!’ he begins, and remembers how, as a child, he would gaze on some gilded cloud or flower for an hour and see in it ‘some shadows of eternity’.[[cite:f2b-lyte-silex]] It is this poem above all that shows how Vaughan, with his love of nature and his memories of childhood, came before Wordsworth by a century and a half.[[cite:f2b-dwb-vaughan]]",
        "## A country beyond the stars",
        "If The Retreate looks back to the light of childhood, other poems look forward to the light beyond this life, and they have been loved and sung ever since. Peace begins ‘My Soul, there is a Countrie / Afar beyond the stars’, where sweet peace sits crowned with smiles. In another, ‘They are all gone into the world of light!’, the poet thinks of the friends and family he has lost and sees them shining in the light beyond death.[[cite:f2b-lyte-silex]] Written in the quiet of Llansantffraed in the years after the Civil War, these poems turned loss into hope.",
        "## The book of 1655",
        "Those poems found readers, and five years later the book grew. In 1655 a new edition appeared, and with it a second part almost as long as the first, and a preface by the poet.[[cite:f2b-lyte-silex]] In that preface Vaughan named the man who had shown him the way, ‘Mr. George Herbert, whose holy life and verse gained many pious Converts, of whom I am the least’.[[cite:f2b-lyte-silex]] Herbert, too, was of a Welsh family, the Herberts of Montgomery, and in Vaughan’s hands his gift was carried back into the hills of Brecknock.",
        "Vaughan went on writing for many years after, and Thalia Rediviva followed in 1678. His twin Thomas, meanwhile, published some eight books of his own under the name Eugenius Philalethes, and wrote poetry in Latin and in Welsh.[[cite:f2b-dwb-vaughan]] But it is Silex Scintillans, the sparks struck from the flint of the Usk valley, that has kept the name of the Silurist alive among readers of poetry across the world.",
    ],
    cy=[
        "## Gwreichion o’r gallestr",
        "O’r holl lyfrau a ysgrifennodd Vaughan yn ei ddyffryn tawel, yr un a garwyd fwyaf gan ddarllenwyr yw’r un a roddodd ei enw i’r dudalen hon. Lladin yw’r teitl, ac mae’n golygu ‘y gallestr wreichionog’, neu fel y dywedodd golygydd Fictoraidd Vaughan, ‘gwreichion o’r garreg fflint’: mae carreg galed y galon, wedi’i tharo gan Dduw, yn rhoi goleuni. Argraffwyd y llyfr yn Llundain yn 1650, ac ar y dechrau nid oedd ynddo ond y gyntaf o’r ddwy ran a gyhoeddwyd ynghyd wedyn.[[cite:f2b-lyte-silex]] Hwn oedd yr ail o’i brif lyfrau, rhwng ei Poems yn 1646 ac Olor Iscanus, ‘alarch Wysg’, yn 1651.[[cite:f2b-dwb-vaughan]]",
        "## The Retreate",
        "Goleuni’r cof yw’r goleuni a ddaw o’r gallestr yn aml. Ymhlith cerddi cyntaf y llyfr mae The Retreate, lle mae Vaughan yn edrych yn ôl ar ei blentyndod yn nyffryn Wysg. ‘Gwyn fyd y dyddiau cynnar, pan / Disgleiriwn yn fy maboed angel!’ medd ar y dechrau, ac mae’n cofio sut, yn blentyn, y syllai ar ryw gwmwl euraid neu flodyn am awr a gweld ynddo ‘rai o gysgodion tragwyddoldeb’.[[cite:f2b-lyte-silex]] Y gerdd hon yn anad yr un sy’n dangos sut y daeth Vaughan, gyda’i gariad at natur a’i atgofion o’i blentyndod, o flaen Wordsworth o ganrif a hanner.[[cite:f2b-dwb-vaughan]]",
        "## Gwlad y tu hwnt i’r sêr",
        "Os yw The Retreate yn edrych yn ôl at oleuni plentyndod, mae cerddi eraill yn edrych ymlaen at y goleuni y tu hwnt i’r bywyd hwn, ac maent wedi eu caru a’u canu byth oddi ar hynny. Mae Peace yn dechrau ‘Fy enaid, mae yna wlad / Ymhell y tu hwnt i’r sêr’, lle mae hedd melys yn eistedd wedi’i choroni â gwenau. Mewn un arall, ‘They are all gone into the world of light!’, mae’r bardd yn meddwl am y cyfeillion a’r teulu a gollodd ac yn eu gweld yn disgleirio yn y goleuni y tu hwnt i angau.[[cite:f2b-lyte-silex]] Wedi’u hysgrifennu yn nhawelwch Llansanffraid yn y blynyddoedd ar ôl y Rhyfel Cartref, troes y cerddi hyn golled yn obaith.",
        "## Llyfr 1655",
        "Cafodd y cerddi hynny ddarllenwyr, a phum mlynedd wedyn tyfodd y llyfr. Yn 1655 ymddangosodd argraffiad newydd, a chydag ef ail ran bron cyhyd â’r gyntaf, a rhagair gan y bardd.[[cite:f2b-lyte-silex]] Yn y rhagair hwnnw enwodd Vaughan y gŵr a ddangosodd y ffordd iddo, ‘Mr. George Herbert, y bu ei fuchedd sanctaidd a’i ganu yn fodd i droi llawer, a minnau’r lleiaf ohonynt’.[[cite:f2b-lyte-silex]] O deulu Cymreig yr oedd Herbert hefyd, Herbertiaid Trefaldwyn, ac yn nwylo Vaughan dygwyd ei ddawn yn ôl i fryniau Brycheiniog.",
        "Daliodd Vaughan i ysgrifennu am flynyddoedd lawer wedyn, a dilynodd Thalia Rediviva yn 1678. Yn y cyfamser cyhoeddodd ei efell Thomas ryw wyth llyfr ei hun dan yr enw Eugenius Philalethes, ac ysgrifennodd farddoniaeth yn Lladin ac yn Gymraeg.[[cite:f2b-dwb-vaughan]] Ond Silex Scintillans, y gwreichion a drawyd o allestr dyffryn Wysg, sydd wedi cadw enw’r Silurydd yn fyw ymhlith darllenwyr barddoniaeth ledled y byd.",
    ],
)


# ---------------------------------------------------------------- Rob Brydon
ADD["person:rob-brydon"] = dict(
    en=[
        "## Annually Retentive",
        "Those heroes of his boyhood were never far away as his own career grew, and after Marion and Geoff, Rob Brydon began to make programmes of his own through his company, Small Man Productions. In 2006 and 2007 he created and wrote Rob Brydon’s Annually Retentive, a comedy about the making of a television panel show, in which he played a version of himself.[[cite:f2b-bcg-brydon]] It was a sharp look behind the scenes of the kind of programme he would one day host for real.",
        "The same years brought him to the cinema. In 2006, in A Cock and Bull Story, he played Toby Shandy beside Steve Coogan, in a film about the attempt to film Laurence Sterne’s Tristram Shandy. It was the first time the two men played versions of themselves side by side, trading impressions and arguing about who was the bigger star, and it led straight to The Trip.[[cite:f2b-bcg-brydon]]",
        "## Bryn from Barry",
        "While he was making films with Coogan, his old schoolfriend was writing a part for him. In 2007 the first series of Gavin & Stacey began, and Uncle Bryn of Barry Island, with his love of his nephew Jason’s family and his careful plans for every outing, became a favourite across Britain.[[cite:f2b-bcg-brydon]] Ruth Jones, his old schoolfriend from Porthcawl, had written a part that let him show his warmth as well as his timing. When the story came back for The Finale on Christmas Day 2024, Bryn was there again.[[cite:f2b-bcg-brydon]]",
        "## A chat show of his own",
        "Bryn made him a household name, and a show of his own soon followed. From 2010 to 2012 he hosted and wrote The Rob Brydon Show, a chat show in which guests often ended up singing with him. Among them, in the third series in 2012, was Sir Tom Jones, the singer Rob had been impersonating since his schooldays.[[cite:f2b-bcg-brydon]] In 2017 he took to the stage alone with his stand-up show Rob Brydon: I Am Standing Up.[[cite:f2b-bcg-brydon]]",
        "He was a welcome guest on the great panel shows of radio and television too, on I’m Sorry I Haven’t a Clue on Radio 4 and on QI, and in 2014 he hosted an evening of Tonight at the London Palladium, standing on the most famous variety stage in Britain, where the stars he had copied as a boy had stood before him.[[cite:f2b-bcg-brydon]]",
        "## Would I Lie to You?",
        "Of all his programmes, the one with the longest run is the panel show he hosts himself. As host of Would I Lie to You? he has kept the show going for more than fifteen years and nineteen series, to 2026, sitting between the teams of David Mitchell and Lee Mack as they try to catch each other out.[[cite:f2b-bcg-brydon]] His gift for keeping a straight face, and for bursting into laughter at just the right moment, has made it one of the best-loved panel shows on British television.",
        "## Honouring his heroes",
        "For all his success, he has always honoured the people who inspired him. In 2023 he took part in Max Boyce at 80, the tribute to the singer and storyteller of Glynneath, and in 2024 he presented Barry Humphries: Gloriously Uncut, in memory of the comedian he had admired since boyhood.[[cite:f2b-bcg-brydon]] The same year he played Lord Dudley in the historical drama My Lady Jane, and in 2026 he and Steve Coogan set out once more, on The Trip to the Northern Lights.[[cite:f2b-bcg-brydon]] The boy from Baglan who did silly voices has become one of the best-loved Welsh faces on British screens.",
    ],
    cy=[
        "## Annually Retentive",
        "Ni fu arwyr ei blentyndod erioed ymhell wrth i’w yrfa ei hun dyfu, ac ar ôl Marion and Geoff, dechreuodd Rob Brydon wneud rhaglenni ei hun drwy ei gwmni, Small Man Productions. Yn 2006 a 2007 creodd ac ysgrifennodd Rob Brydon’s Annually Retentive, comedi am wneud sioe banel deledu, lle chwaraeodd fersiwn ohono’i hun.[[cite:f2b-bcg-brydon]] Golwg graff oedd hi y tu ôl i’r llenni ar y math o raglen y byddai ef ei hun yn ei chyflwyno o ddifrif un diwrnod.",
        "Daeth yr un blynyddoedd ag ef i’r sinema. Yn 2006, yn A Cock and Bull Story, chwaraeodd Toby Shandy ochr yn ochr â Steve Coogan, mewn ffilm am yr ymgais i ffilmio Tristram Shandy Laurence Sterne. Dyma’r tro cyntaf i’r ddau chwarae fersiynau ohonynt eu hunain gyda’i gilydd, gan ffeirio dynwarediadau a dadlau pwy oedd y seren fwyaf, ac arweiniodd yn syth at The Trip.[[cite:f2b-bcg-brydon]]",
        "## Bryn o’r Barri",
        "Tra oedd yn gwneud ffilmiau gyda Coogan, roedd ei hen ffrind ysgol yn ysgrifennu rhan iddo. Yn 2007 dechreuodd cyfres gyntaf Gavin & Stacey, a daeth Wncwl Bryn o Ynys y Barri, gyda’i gariad at deulu ei nai Jason a’i gynlluniau gofalus ar gyfer pob gwibdaith, yn ffefryn ledled Prydain.[[cite:f2b-bcg-brydon]] Roedd Ruth Jones, ei hen ffrind ysgol o Borthcawl, wedi ysgrifennu rhan a roddodd gyfle iddo ddangos ei gynhesrwydd yn ogystal â’i amseru. Pan ddaeth y stori’n ôl ar gyfer The Finale ar ddydd Nadolig 2024, roedd Bryn yno eto.[[cite:f2b-bcg-brydon]]",
        "## Sioe sgwrsio ei hun",
        "Gwnaeth Bryn ef yn enw cyfarwydd ar aelwydydd, a daeth sioe ei hun yn fuan wedyn. O 2010 hyd 2012 bu’n cyflwyno ac yn ysgrifennu The Rob Brydon Show, sioe sgwrsio lle byddai’r gwesteion yn aml yn canu gydag ef yn y diwedd. Yn eu plith, yn y drydedd gyfres yn 2012, roedd Syr Tom Jones, y canwr y bu Rob yn ei ddynwared ers ei ddyddiau ysgol.[[cite:f2b-bcg-brydon]] Yn 2017 aeth ar y llwyfan ar ei ben ei hun gyda’i sioe stand-yp Rob Brydon: I Am Standing Up.[[cite:f2b-bcg-brydon]]",
        "Roedd yn westai croesawus ar sioeau panel mawr y radio a’r teledu hefyd, ar I’m Sorry I Haven’t a Clue ar Radio 4 ac ar QI, ac yn 2014 cyflwynodd noson o Tonight at the London Palladium, gan sefyll ar lwyfan amrywiaeth enwocaf Prydain, lle safodd o’i flaen y sêr a ddynwaredai yn fachgen.[[cite:f2b-bcg-brydon]]",
        "## Would I Lie to You?",
        "O’i holl raglenni, yr un a fu’n rhedeg hiraf yw’r sioe banel y mae’n ei chyflwyno ei hun. Fel cyflwynydd Would I Lie to You? mae wedi cadw’r sioe i fynd am dros bymtheng mlynedd a phedair cyfres ar bymtheg, hyd 2026, gan eistedd rhwng timau David Mitchell a Lee Mack wrth iddynt geisio dal ei gilydd allan.[[cite:f2b-bcg-brydon]] Mae ei ddawn i gadw wyneb syth, ac i ffrwydro chwerthin ar yr union eiliad iawn, wedi’i gwneud yn un o’r sioeau panel mwyaf poblogaidd ar deledu Prydain.",
        "## Anrhydeddu ei arwyr",
        "Er ei holl lwyddiant, mae wedi anrhydeddu bob amser y bobl a’i hysbrydolodd. Yn 2023 cymerodd ran yn Max Boyce at 80, y deyrnged i ganwr a storïwr Glyn-nedd, ac yn 2024 cyflwynodd Barry Humphries: Gloriously Uncut, er cof am y digrifwr a edmygai ers ei blentyndod.[[cite:f2b-bcg-brydon]] Yr un flwyddyn chwaraeodd Arglwydd Dudley yn y ddrama hanes My Lady Jane, ac yn 2026 aeth ef a Steve Coogan allan unwaith eto, ar The Trip to the Northern Lights.[[cite:f2b-bcg-brydon]] Mae’r bachgen o Faglan a wnâi leisiau dwl wedi dod yn un o’r wynebau Cymreig mwyaf annwyl ar sgriniau Prydain.",
    ],
)


# ---------------------------------------------------------------- The Methodist revival
ADD["event:The Methodist revival"] = dict(
    en=[
        "## The Family at Trefeca",
        "The greatest Welshman of his age did not rest once the first fire had spread. In 1752 Howell Harris went home to Trefeca and gathered around him a community of believers, the ‘Family’, with buildings on a large scale and trades and crafts to support them.[[cite:f2b-dwb-harris]] Between 1752 and 1759 a chapel, an infirmary, a bathhouse, a dovecote and a fishpond rose there in a ‘Modern Gothick’ style, and at its height about 120 people lived at Trefeca, working at up to sixty crafts. A woollen school with eight looms opened in 1756, and from 1758 to 1806 Trefeca had its own printing press.[[cite:ag-cadw-trefeca]] John Wesley came to see it in 1756, 1763 and 1769.[[cite:ag-cadw-trefeca]]",
        "## Farming and learning",
        "The looms and the press of Trefeca show that the revival reached beyond the chapel. Harris loved the land, and he was one of the founders of the Brecknockshire Agricultural Society, the first society of its kind in Wales.[[cite:f2b-dwb-harris]] In 1768 the countess of Huntingdon, a friend of the movement, built a college at Trefeca-isaf to train young preachers, and Harris gave it his support.[[cite:f2b-dwb-harris]] Much later, from 1842 to 1906, Trefeca itself became a college of the Calvinistic Methodists, and today it is the lay training centre of the Presbyterian Church of Wales, with a museum.[[cite:ag-cadw-trefeca]]",
        "## The hymns of the revival",
        "The preachers trained at Trefeca carried songs as well as sermons, for the revival sang. Harris wrote hymns himself, which appeared in the small books of the time, among them Llyfr o Hymneu o Waith Amryw Awdwyr in 1740.[[cite:f2b-dwb-harris]] But it was William Williams of Pantycelyn, one of the first converts of Harris and Rowland, who became the chief hymn-writer of the awakening. From Aleluia in 1744 to his last books in the 1780s his name stands on nearly ninety books, among them the long poems Golwg ar Deyrnas Crist and Theomemphus, and he wrote elegies for both Howell Harris and Daniel Rowland.[[cite:g12-dwb-pantycelyn]]",
        "## The Sunday schools",
        "To sing the hymns and read the Bible, the people had to learn to read, and that work went on into the next generation. When the circulating schools of Griffith Jones and Bridget Bevan came to an end, Thomas Charles of Bala trained group after group of travelling teachers, and later the schools met each week on Sundays. It was Charles, by his gift for organising and his energy, who set the Welsh Sunday schools on a firm foundation, and the British and Foreign Bible Society made one of its first tasks a Welsh Bible under his care.[[cite:lr2-dwb-charles]]",
        "So the fire lit at Talgarth and Llangeitho in 1735 became, within two generations, a nation of readers and singers, with a chapel in every valley and a Bible in Welsh in every home.",
    ],
    cy=[
        "## Y Teulu yn Nhrefeca",
        "Ni orffwysodd Cymro mwyaf ei oes wedi i’r tân cyntaf ledu. Yn 1752 aeth Howell Harris adref i Drefeca a chasglu o’i gwmpas gymuned o gredinwyr, y ‘Teulu’, gydag adeiladau helaeth a chrefftau a galwedigaethau i’w cynnal.[[cite:f2b-dwb-harris]] Rhwng 1752 a 1759 codwyd yno gapel, clafdy, baddondy, colomendy a phwll pysgod mewn arddull ‘Gothig Modern’, ac ar ei anterth roedd tua 120 o bobl yn byw yn Nhrefeca, yn gweithio wrth hyd at drigain o grefftau. Agorodd ysgol wlân ag wyth gwŷdd yn 1756, ac o 1758 hyd 1806 roedd gan Drefeca ei gwasg argraffu ei hun.[[cite:ag-cadw-trefeca]] Daeth John Wesley i’w gweld yn 1756, 1763 a 1769.[[cite:ag-cadw-trefeca]]",
        "## Amaeth a dysg",
        "Mae gwyddiau a gwasg Trefeca yn dangos i’r diwygiad gyrraedd y tu hwnt i’r capel. Roedd Harris yn caru’r tir, ac roedd yn un o sylfaenwyr Cymdeithas Amaethyddol Brycheiniog, y gymdeithas gyntaf o’i bath yng Nghymru.[[cite:f2b-dwb-harris]] Yn 1768 cododd iarlles Huntingdon, un o gyfeillion y mudiad, goleg yn Nhrefeca-isaf i hyfforddi pregethwyr ifainc, a rhoddodd Harris ei gefnogaeth iddo.[[cite:f2b-dwb-harris]] Lawer yn ddiweddarach, o 1842 hyd 1906, daeth Trefeca ei hun yn goleg i’r Methodistiaid Calfinaidd, a heddiw dyma ganolfan hyfforddi lleygwyr Eglwys Bresbyteraidd Cymru, gydag amgueddfa.[[cite:ag-cadw-trefeca]]",
        "## Emynau’r diwygiad",
        "Cariai’r pregethwyr a hyfforddwyd yn Nhrefeca ganeuon yn ogystal â phregethau, oherwydd canodd y diwygiad. Ysgrifennodd Harris emynau ei hun, a ymddangosodd yn llyfrau bychain y cyfnod, yn eu plith Llyfr o Hymneu o Waith Amryw Awdwyr yn 1740.[[cite:f2b-dwb-harris]] Ond William Williams Pantycelyn, un o droedigion cyntaf Harris a Rowland, a ddaeth yn brif emynydd y deffroad. O Aleluia yn 1744 hyd ei lyfrau olaf yn y 1780au mae ei enw ar bron i naw deg o lyfrau, yn eu plith y cerddi hir Golwg ar Deyrnas Crist a Theomemphus, ac ysgrifennodd farwnadau i Howell Harris a Daniel Rowland ill dau.[[cite:g12-dwb-pantycelyn]]",
        "## Yr Ysgolion Sul",
        "I ganu’r emynau a darllen y Beibl, roedd yn rhaid i’r bobl ddysgu darllen, ac aeth y gwaith hwnnw yn ei flaen i’r genhedlaeth nesaf. Pan ddaeth ysgolion cylchynol Griffith Jones a Bridget Bevan i ben, hyfforddodd Thomas Charles o’r Bala fintai ar ôl mintai o athrawon teithiol, ac yn ddiweddarach cyfarfu’r ysgolion bob wythnos ar y Sul. Charles, drwy ei ddawn i drefnu a’i egni, a osododd Ysgolion Sul Cymru ar sylfaen gadarn, a gwnaeth y Gymdeithas Feiblau Frytanaidd a Thramor Feibl Cymraeg dan ei ofal yn un o’i thasgau cyntaf.[[cite:lr2-dwb-charles]]",
        "Felly daeth y tân a gyneuwyd yn Nhalgarth a Llangeitho yn 1735, o fewn dwy genhedlaeth, yn genedl o ddarllenwyr a chantorion, gyda chapel ym mhob cwm a Beibl Cymraeg ym mhob cartref.",
    ],
)


# ---------------------------------------------------------------- The Swansea Blitz
ADD["event:The Swansea Blitz"] = dict(
    en=[
        "## Forty-one acres",
        "Dylan Thomas mourned a town that had died, but for the people who lived there the work of counting the loss, and then of starting again, began at once. When the smoke cleared, forty-one acres of the town centre had been destroyed, and more than 630 people had been killed or hurt. Swansea had been chosen as a target for its port and docks and for the oil refinery beyond them, yet most of the bombs fell on the heart of the town, on its shops and homes and chapels.[[cite:ww-swansea-blitz80]] Of all the towns of Wales, Swansea was the worst hit.[[cite:f2b-pcw-blitz]]",
        "## The children sent away",
        "The loss was counted in homes as well as acres. Hundreds of families lost their homes in the three nights, and a number of schools were among the buildings destroyed. So great was the damage that Swansea was declared an evacuation area, and its children were sent out to the countryside for their safety.[[cite:f2b-pcw-blitz]] Farms and villages across West Wales took in the children of the bombed town, and many of them grew up speaking of the kindness of the families who sheltered them.",
        "## A new town centre",
        "When the children came home at last, they came back to a town that had to be built again. After the war Swansea set about building a new town on the ruins of the old. The centre was rebuilt, and though some of the pre-war buildings can still be seen, most of what stands there today went up in the years after 1945.[[cite:f2b-pcw-blitz]] The rebuilding was argued over at the time, as every great change is, but it gave the people of Swansea their town back.[[cite:f2b-pcw-blitz]]",
        "## The market reborn",
        "Among all the new buildings, one mattered more than most. The heart of the town for many was its market, which had stood on a site of trading for nearly two hundred years. Destroyed in the blitz of 1941, it was rebuilt and opened again in 1961, and some of its stalls have traded there ever since.[[cite:f2b-nation-market]] Today, as in the days before the bombs, people come to Swansea Market for Gower cockles and laverbread, the taste of the town that the three nights could not destroy.[[cite:f2b-nation-market]]",
    ],
    cy=[
        "## Un erw a deugain",
        "Galarodd Dylan Thomas am dref a fu farw, ond i’r bobl a oedd yn byw yno dechreuodd y gwaith o gyfrif y golled, ac yna o ddechrau eto, ar unwaith. Pan gliriodd y mwg, roedd un erw a deugain o ganol y dref wedi’u dinistrio, a dros 630 o bobl wedi’u lladd neu eu hanafu. Dewiswyd Abertawe yn darged oherwydd ei phorthladd a’i dociau a’r burfa olew y tu hwnt iddynt, ac eto syrthiodd y rhan fwyaf o’r bomiau ar galon y dref, ar ei siopau a’i chartrefi a’i chapeli.[[cite:ww-swansea-blitz80]] O holl drefi Cymru, Abertawe a gafodd y gwaethaf.[[cite:f2b-pcw-blitz]]",
        "## Anfon y plant i ffwrdd",
        "Cyfrifid y golled mewn cartrefi yn ogystal ag erwau. Collodd cannoedd o deuluoedd eu cartrefi yn y tair noson, ac roedd nifer o ysgolion ymhlith yr adeiladau a ddinistriwyd. Cymaint oedd y difrod fel y cyhoeddwyd Abertawe yn ardal wacáu, ac anfonwyd ei phlant allan i gefn gwlad er eu diogelwch.[[cite:f2b-pcw-blitz]] Croesawodd ffermydd a phentrefi ledled Gorllewin Cymru blant y dref a fomiwyd, a thyfodd llawer ohonynt i sôn am garedigrwydd y teuluoedd a roddodd loches iddynt.",
        "## Canol tref newydd",
        "Pan ddaeth y plant adref o’r diwedd, daethant yn ôl i dref yr oedd yn rhaid ei chodi o’r newydd. Ar ôl y rhyfel aeth Abertawe ati i godi tref newydd ar adfeilion yr hen. Ailadeiladwyd y canol, ac er bod rhai o’r adeiladau o cyn y rhyfel i’w gweld o hyd, codwyd y rhan fwyaf o’r hyn sy’n sefyll yno heddiw yn y blynyddoedd ar ôl 1945.[[cite:f2b-pcw-blitz]] Bu dadlau am yr ailadeiladu ar y pryd, fel y bydd am bob newid mawr, ond rhoddodd i bobl Abertawe eu tref yn ôl.[[cite:f2b-pcw-blitz]]",
        "## Aileni’r farchnad",
        "Ymhlith yr holl adeiladau newydd, roedd un yn bwysicach na’r rhan fwyaf. Calon y dref i lawer oedd ei marchnad, a safai ar safle masnachu ers bron i ddau gan mlynedd. Fe’i dinistriwyd ym mlitz 1941, ac fe’i hailadeiladwyd a’i hailagor yn 1961, ac mae rhai o’i stondinau wedi masnachu yno byth ers hynny.[[cite:f2b-nation-market]] Heddiw, fel yn y dyddiau cyn y bomiau, daw pobl i Farchnad Abertawe am gocos Gŵyr a bara lawr, blas y dref na allai’r tair noson ei ddinistrio.[[cite:f2b-nation-market]]",
    ],
)


# ---------------------------------------------------------------- The Laws in Wales Acts
ADD["event:The Laws in Wales Acts"] = dict(
    en=[
        "## The Bible answers the Act",
        "Long before 1993, Wales had found its own answer to the language clause. The Act had made English the language of the law, but within a generation Welsh had become the language of the Bible. William Salesbury’s Welsh New Testament came out in 1567, and his work laid the foundations of modern Welsh prose.[[cite:lt-dwb-salesbury]] Then in 1588 William Morgan’s whole Bible in Welsh was printed in London, joining the strength and purity of the old poets to a new ease of language.[[cite:lt-dwb-morgan]] Through the churches and later the chapels, the language that had been shut out of the courts was heard by every congregation in Wales every Sunday.",
        "## Welsh in the courts at last",
        "The Bible kept Welsh alive in the churches, but it took four hundred years to undo the language clause itself. In 1942 the Welsh Courts Act repealed section seventeen of the Act of 1535 and declared that Welsh might be used in any court in Wales by any party or witness who would otherwise be at a disadvantage.[[cite:wn-courts1942]] It was the first step on the road that led to the Welsh Language Act of 1993, which repealed what was left of the Act of 1535.[[cite:wn-act1536]]",
    ],
    cy=[
        "## Y Beibl yn ateb y Ddeddf",
        "Ymhell cyn 1993, roedd Cymru wedi cael ei hateb ei hun i’r cymal iaith. Roedd y Ddeddf wedi gwneud y Saesneg yn iaith y gyfraith, ond o fewn cenhedlaeth roedd y Gymraeg wedi dod yn iaith y Beibl. Daeth Testament Newydd Cymraeg William Salesbury allan yn 1567, a gosododd ei waith sylfeini rhyddiaith Gymraeg fodern.[[cite:lt-dwb-salesbury]] Yna yn 1588 argraffwyd Beibl cyfan William Morgan yn Gymraeg yn Llundain, gan uno grym a phurdeb yr hen feirdd ag ystwythder newydd yn yr iaith.[[cite:lt-dwb-morgan]] Drwy’r eglwysi ac yn ddiweddarach y capeli, clywid yr iaith a gaewyd allan o’r llysoedd gan bob cynulleidfa yng Nghymru bob Sul.",
        "## Y Gymraeg yn y llysoedd o’r diwedd",
        "Cadwodd y Beibl y Gymraeg yn fyw yn yr eglwysi, ond cymerodd bedwar can mlynedd i ddadwneud y cymal iaith ei hun. Yn 1942 diddymodd Deddf Llysoedd Cymru adran dau ar bymtheg o Ddeddf 1535 a datgan y gallai unrhyw barti neu dyst a fyddai fel arall dan anfantais ddefnyddio’r Gymraeg mewn unrhyw lys yng Nghymru.[[cite:wn-courts1942]] Dyna’r cam cyntaf ar y ffordd a arweiniodd at Ddeddf yr Iaith Gymraeg 1993, a ddiddymodd yr hyn a oedd yn weddill o Ddeddf 1535.[[cite:wn-act1536]]",
    ],
)


# ---------------------------------------------------------------- Kenfig
ADD["town:town-kenfig"] = dict(
    en=[
        "## The charters of Kenfig",
        "The people who farmed those strips were the burgesses of a borough far older than its ruins, and its story begins with the Normans. When Robert Fitz-Hamon took the lowlands of Glamorgan from Iestyn ap Gwrgant, he kept Kenfig for himself and did not share it among his followers, and under his successors the town grew in importance.[[cite:f2b-lewis-kenvig]] In the reign of Edward II the younger Despenser, lord of Glamorgan, won it a new charter, and its privileges as a borough were confirmed by Thomas le Despenser in 1360 and renewed in 1396 and again in 1423.[[cite:f2b-lewis-kenvig]] The chronicle of Margam Abbey, its neighbour, records one more Welsh attack on the town, in 1232.[[cite:f2b-lewis-kenvig]]",
        "## Portreeve and aldermen",
        "Those charters gave the burgesses rights that outlived the town itself. Long after the sand had taken the old streets, the borough of Kenfig went on governing itself in the old way. In Samuel Lewis’s day, in 1849, it still had a constable of the castle, named by the lord of the manor, and a portreeve chosen each Michaelmas from three burgesses put forward by the aldermen. Below them served a recorder, a hayward, a sergeant-at-mace and two ale-tasters, and the burgesses held common pasture without limit on the wide wastes of the borough.[[cite:f2b-lewis-kenvig]] Two fairs had once been held each year, each lasting eight days, one from Whit Tuesday and one from the eve of St James.[[cite:f2b-lewis-kenvig]]",
        "By an old rule of the borough the freedom could be claimed only by the sons of burgesses born after their fathers had been admitted, though the portreeve and a jury of eight burgesses could make new burgesses whenever they wished. The borough was a lordship of its own, with rights over North Cornelly and South Cornelly, and its income was about £25 a year.[[cite:f2b-lewis-kenvig]]",
        "## A borough in Parliament",
        "The burgesses had a voice far beyond their own wastes, for Kenfig was counted one of the most ancient boroughs in Wales. Before the Reform Act of 1832 it joined with Cardiff, Aberavon, Cowbridge, Llantrisant, Loughor, Neath and Swansea in returning a member to Parliament, and every one of its 230 burgesses, living there or not, had a vote. After 1832 it shared a member with Swansea, Aberavon, Loughor and Neath.[[cite:f2b-lewis-kenvig]] Its town hall, built about 1800 for £400, had a public house on the ground floor, and that hall is the Prince of Wales Inn that still stands beside the dunes.[[cite:f2b-lewis-kenvig]]",
        "## The lake and the sand",
        "All this went on in a place the sand had all but swallowed. In 1849 Lower Kenfig had 297 people, with about 750 acres of enclosed land and 800 acres of waste, most of it sandbanks and rabbit warrens.[[cite:f2b-lewis-kenvig]] Lewis tells how people explained the ruin of the old town: a great inroad of the sea, which had buried a long stretch of the coast in sand. The sand hills ran for some twelve miles, from the Sker rocks to Briton Ferry, and to hold them still they were planted with marram grass. Any tenant who took a farm on the moor nearby promised in his lease to give a day or more of his labour each year to the planting.[[cite:f2b-lewis-kenvig]]",
        "Kenfig Pool, nearly two miles round, lay close to the shore and was surrounded by sand, yet its water never turned salt.[[cite:f2b-lewis-kenvig]] The old road from Cardiff to Swansea and Carmarthen had once run through the middle of the town, but it was moved a mile and a half to the north, and by 1849 all that could be seen of the castle was part of one tower, rising about twelve feet out of the sand, with traces of its moat.[[cite:f2b-lewis-kenvig]] Under that sand, the Pompeii of Britain still keeps its streets.",
    ],
    cy=[
        "## Siarteri Cynffig",
        "Bwrdeisiaid bwrdeistref llawer hŷn na’i hadfeilion oedd y bobl a ffermiai’r lleiniau hynny, ac mae ei hanes yn dechrau gyda’r Normaniaid. Pan gipiodd Robert Fitz-Hamon fro Morgannwg oddi ar Iestyn ap Gwrgant, cadwodd Gynffig iddo’i hun heb ei rhannu ymhlith ei ddilynwyr, a than ei olynwyr tyfodd y dref mewn pwysigrwydd.[[cite:f2b-lewis-kenvig]] Yn nheyrnasiad Edward II enillodd y Despenser ieuengaf, arglwydd Morgannwg, siarter newydd iddi, a chadarnhawyd ei breintiau fel bwrdeistref gan Thomas le Despenser yn 1360 a’u hadnewyddu yn 1396 ac eto yn 1423.[[cite:f2b-lewis-kenvig]] Mae cronicl Abaty Margam, ei chymydog, yn cofnodi un ymosodiad Cymreig arall ar y dref, yn 1232.[[cite:f2b-lewis-kenvig]]",
        "## Porthfaer a henaduriaid",
        "Rhoddodd y siarteri hynny hawliau i’r bwrdeisiaid a barhaodd yn hwy na’r dref ei hun. Ymhell wedi i’r tywod gymryd yr hen strydoedd, daliodd bwrdeistref Cynffig i’w llywodraethu ei hun yn yr hen ffordd. Yn nyddiau Samuel Lewis, yn 1849, roedd ganddi o hyd gwnstabl y castell, a enwid gan arglwydd y faenor, a phorthfaer a ddewisid bob Gŵyl Fihangel o blith tri bwrdais a gynigid gan yr henaduriaid. Oddi tanynt gwasanaethai cofiadur, heiward, rhingyll y byrllysg a dau brofwr cwrw, a daliai’r bwrdeisiaid borfa gyffredin ddiderfyn ar diroedd gwyllt eang y fwrdeistref.[[cite:f2b-lewis-kenvig]] Cynhelid dwy ffair bob blwyddyn gynt, pob un yn para wyth niwrnod, un o ddydd Mawrth y Sulgwyn ac un o noswyl Sant Iago.[[cite:f2b-lewis-kenvig]]",
        "Yn ôl hen reol y fwrdeistref, dim ond meibion bwrdeisiaid a aned ar ôl derbyn eu tadau a allai hawlio’r rhyddfraint, er y gallai’r porthfaer a rheithgor o wyth bwrdais wneud bwrdeisiaid newydd pryd bynnag y mynnent. Roedd y fwrdeistref yn arglwyddiaeth ynddi’i hun, gyda hawliau dros Gorneli Uchaf a Chorneli Isaf, ac roedd ei hincwm tua £25 y flwyddyn.[[cite:f2b-lewis-kenvig]]",
        "## Bwrdeistref yn y Senedd",
        "Roedd gan y bwrdeisiaid lais ymhell y tu hwnt i’w tiroedd gwyllt eu hunain, oherwydd cyfrifid Cynffig yn un o fwrdeistrefi hynaf Cymru. Cyn Deddf Diwygio 1832 ymunai â Chaerdydd, Aberafan, y Bont-faen, Llantrisant, Casllwchwr, Castell-nedd ac Abertawe i ddanfon aelod i’r Senedd, ac roedd gan bob un o’i 230 o fwrdeisiaid, yn byw yno neu beidio, bleidlais. Ar ôl 1832 rhannai aelod ag Abertawe, Aberafan, Casllwchwr a Chastell-nedd.[[cite:f2b-lewis-kenvig]] Roedd gan neuadd y dref, a godwyd tua 1800 am £400, dafarn ar y llawr isaf, a’r neuadd honno yw tafarn y Prince of Wales sy’n dal i sefyll wrth y twyni.[[cite:f2b-lewis-kenvig]]",
        "## Y llyn a’r tywod",
        "Digwyddai hyn oll mewn lle yr oedd y tywod bron â’i lyncu. Yn 1849 roedd 297 o bobl yng Nghynffig Isaf, gyda thua 750 erw o dir caeedig ac 800 erw o dir gwyllt, y rhan fwyaf ohono’n dwyni tywod a chwningaroedd.[[cite:f2b-lewis-kenvig]] Mae Lewis yn adrodd sut yr eglurai pobl adfail yr hen dref: rhuthr mawr gan y môr, a gladdodd ddarn hir o’r arfordir dan dywod. Ymestynnai’r twyni am ryw ddeuddeng milltir, o greigiau Sgêr hyd Lansawel, ac i’w dal yn llonydd plannwyd moresg arnynt. Byddai pob tenant a gymerai fferm ar y rhos gerllaw yn addo yn ei brydles roi diwrnod neu fwy o’i lafur bob blwyddyn at y plannu.[[cite:f2b-lewis-kenvig]]",
        "Gorweddai Pwll Cynffig, bron i ddwy filltir o amgylch, yn agos at y lan ac roedd tywod o’i gwmpas, ac eto nid aeth ei ddŵr byth yn hallt.[[cite:f2b-lewis-kenvig]] Roedd yr hen ffordd o Gaerdydd i Abertawe a Chaerfyrddin unwaith yn rhedeg drwy ganol y dref, ond fe’i symudwyd filltir a hanner i’r gogledd, ac erbyn 1849 y cyfan a welid o’r castell oedd rhan o un tŵr, yn codi ryw ddeuddeg troedfedd o’r tywod, gydag olion ei ffos.[[cite:f2b-lewis-kenvig]] Dan y tywod hwnnw, mae Pompeii Prydain yn dal i gadw ei strydoedd.",
    ],
)


# ---------------------------------------------------------------- Mark Williams
ADD["person:mark-williams-snooker"] = dict(
    en=[
        "## A miner’s son",
        "Every one of those titles began in a village at the head of the valley. When Mark Williams was born, in 1975, Cwm was still a mining village a few miles from Ebbw Vale, and his father was a miner. Snooker in Wales had long belonged to the working men of the pits and the steelworks: Ray Reardon had been a miner and Cliff Wilson a steelworker, and the men played in leagues in the clubs and institutes after their shifts.[[cite:f2b-hendon-williams]] Mark grew up in that world, and he never left it behind.",
        "As a boy he loved boxing too. He had sixteen bouts and won every one of them, until the day he was put in the ring against a much heavier boy and woke up the next morning bruised and sore. From then on, he decided, it would be snooker.[[cite:f2b-hendon-williams]] He went to play on the full-sized tables of the Emporium in Bargoed, where the grown men played to a very high standard and gave him no quarter, until he was beating them all.[[cite:f2b-hendon-williams]]",
        "## The first titles",
        "The boy who had beaten the men of Bargoed was soon beating the best players in the world. His first great title came on home ground, at the Welsh Open of 1996, a few weeks before his twenty-first birthday. Later that year he won the Grand Prix, and then he beat Stephen Hendry 9–2 to take the British Open. ‘I’m gutted,’ he said afterwards, with a straight face, ‘I wanted to beat him 9–1.’[[cite:f2b-hendon-williams]] In 1998 he won the Masters against Hendry in a final that went all the way to a re-spotted black.[[cite:f2b-hendon-williams]] In the season of 1998–99 he won three ranking titles, the Irish Open, the Welsh Open and the Thailand Masters, only the fourth player in history to do so.[[cite:f2b-snookerorg-williams]]",
        "## The Crucible, 2000",
        "Those wins made him one of the favourites at the Crucible in 2000, and his first world title was won the hard way. On the afternoon before the last session of his semi-final he was in the press room, cheerful as ever, with a novelty dancing fish that sang ‘Don’t Worry, Be Happy’ over and over. In the semi-final John Higgins led him 14–10 going into the last session, but Williams came back to win 17–15. In the final against his fellow Welshman Matthew Stevens he trailed 13–7, five frames from defeat, yet he won four frames in a row, drew ahead at 16–15 and won 18–16. At twenty-five he was champion of the world, and he celebrated with a glass of milk before going to bed.[[cite:f2b-hendon-williams]]",
        "## The road back",
        "A second world title followed in 2003, and then came years of ups and downs. In 2017, at forty-two, he did not even qualify for the Crucible, and he told his wife Joanne that it might be time to stop. She persuaded him to think again. Through his friend Lee Walker he took up SightRight, a new way of lining up the shot, and the results came almost at once: the Northern Ireland Open in 2017, the German Masters, and then his third world title in 2018.[[cite:f2b-hendon-williams]]",
        "He has gone on winning ever since. He has won the China Open three times and the Thailand Masters three times, he took the British Open again in 2021 and 2023 and the Tour Championship in 2024, and at the World Championship of 2022 he made sixteen centuries in one tournament, sharing the record.[[cite:f2b-snookerorg-williams]] With twenty-seven ranking titles, three times world number one, he is one of the greatest players Wales has ever produced, and still the boy from Cwm.[[cite:f2b-snookerorg-williams]]",
    ],
    cy=[
        "## Mab i löwr",
        "Dechreuodd pob un o’r teitlau hynny mewn pentref ym mhen ucha’r cwm. Pan aned Mark Williams, yn 1975, roedd Cwm yn dal yn bentref glofaol ychydig filltiroedd o Lynebwy, a glöwr oedd ei dad. Bu snwcer yng Nghymru ers tro yn perthyn i weithwyr y pyllau a’r gweithfeydd dur: glöwr fu Ray Reardon a gweithiwr dur fu Cliff Wilson, a chwaraeai’r dynion mewn cynghreiriau yn y clybiau a’r neuaddau gweithwyr ar ôl eu shifftiau.[[cite:f2b-hendon-williams]] Yn y byd hwnnw y magwyd Mark, ac ni adawodd ef erioed.",
        "Yn fachgen roedd yn hoff o focsio hefyd. Bu mewn un ornest ar bymtheg ac enillodd bob un ohonynt, hyd y dydd y rhoddwyd ef yn y cylch yn erbyn bachgen llawer trymach a deffro’r bore wedyn yn gleisiau i gyd. O hynny ymlaen, penderfynodd, snwcer amdani.[[cite:f2b-hendon-williams]] Aeth i chwarae ar fyrddau llawn maint yr Emporium ym Margod, lle chwaraeai’r dynion mewn oed i safon uchel iawn heb ddangos dim trugaredd iddo, nes ei fod yn eu curo i gyd.[[cite:f2b-hendon-williams]]",
        "## Y teitlau cyntaf",
        "Cyn hir roedd y bachgen a fu’n curo dynion Bargod yn curo chwaraewyr gorau’r byd. Daeth ei deitl mawr cyntaf ar dir cartref, ym Mhencampwriaeth Agored Cymru 1996, ychydig wythnosau cyn ei ben-blwydd yn un ar hugain. Yn ddiweddarach y flwyddyn honno enillodd y Grand Prix, ac yna curodd Stephen Hendry 9–2 i gipio’r British Open. ‘Rwy’n siomedig,’ meddai wedyn, heb wên, ‘ro’n i eisiau ei guro 9–1.’[[cite:f2b-hendon-williams]] Yn 1998 enillodd y Masters yn erbyn Hendry mewn rownd derfynol a aeth yr holl ffordd at ddu a ailosodwyd.[[cite:f2b-hendon-williams]] Yn nhymor 1998–99 enillodd dri theitl detholion, Agored Iwerddon, Agored Cymru a Meistri Gwlad Thai, dim ond y pedwerydd chwaraewr mewn hanes i wneud hynny.[[cite:f2b-snookerorg-williams]]",
        "## Y Crucible, 2000",
        "Gwnaeth y buddugoliaethau hynny ef yn un o’r ffefrynnau yn y Crucible yn 2000, ac enillwyd ei deitl byd cyntaf y ffordd galed. Ar y prynhawn cyn sesiwn olaf ei rownd gynderfynol roedd yn ystafell y wasg, mor siriol ag erioed, gyda physgodyn tegan a ddawnsiai gan ganu ‘Don’t Worry, Be Happy’ drosodd a throsodd. Yn y rownd gynderfynol roedd John Higgins ar y blaen 14–10 cyn y sesiwn olaf, ond daeth Williams yn ôl i ennill 17–15. Yn y rownd derfynol yn erbyn ei gyd-Gymro Matthew Stevens roedd ar ei hôl hi 13–7, bum ffrâm o golli, ac eto enillodd bedair ffrâm yn olynol, aeth ar y blaen 16–15 ac ennill 18–16. Yn bump ar hugain roedd yn bencampwr y byd, a dathlodd â gwydraid o laeth cyn mynd i’w wely.[[cite:f2b-hendon-williams]]",
        "## Y ffordd yn ôl",
        "Daeth ail deitl byd yn 2003, ac yna flynyddoedd o lanw a thrai. Yn 2017, yn bedwar deg dau, ni chyrhaeddodd y Crucible hyd yn oed, a dywedodd wrth ei wraig Joanne efallai ei bod yn bryd rhoi’r gorau iddi. Perswadiodd hi ef i ailfeddwl. Drwy ei gyfaill Lee Walker dechreuodd ddefnyddio SightRight, ffordd newydd o anelu’r ergyd, a daeth y canlyniadau bron ar unwaith: Agored Gogledd Iwerddon yn 2017, y German Masters, ac yna ei drydydd teitl byd yn 2018.[[cite:f2b-hendon-williams]]",
        "Mae wedi dal i ennill byth ers hynny. Mae wedi ennill Agored Tsieina dair gwaith a Meistri Gwlad Thai dair gwaith, cipiodd y British Open eto yn 2021 a 2023 a’r Tour Championship yn 2024, ac ym Mhencampwriaeth y Byd 2022 gwnaeth un cant ar bymtheg mewn un twrnamaint, gan rannu’r record.[[cite:f2b-snookerorg-williams]] Gyda saith ar hugain o deitlau detholion, a thair gwaith yn rhif un y byd, mae’n un o’r chwaraewyr gorau a gynhyrchodd Cymru erioed, ac yn dal yn fachgen o Gwm.[[cite:f2b-snookerorg-williams]]",
    ],
)
