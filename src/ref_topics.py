"""Topic guides (topics.html and topic-*.html): one page per big theme of Welsh history.

Each topic is T(id, English, Welsh, era colour, picture, one line EN, one line CY, intro EN, intro CY, ...).
The intro is a few short paragraphs in our own words; everything else is gathered from the rest of the site:
  people  = person page slugs (person-<slug>.html)
  reads   = pages to read first (long reads, trails, maps)
  az      = A–Z term ids (a-z.html#az-<id>)
  faq     = quick answer ids (questions.html#q-<id>)
  docs    = key document ids (documents.html#doc-<id>)
  battles = battle ids (battles.html#b-<id>)
  places  = place ids (place-<id>.html)
  ev      = a pattern matched against the English timeline events (title and text) to list them on the page;
  xev     = a pattern for event titles to leave out when `ev` catches something off the subject.
A slug or id that does not exist is skipped, so the lists can be generous.
"""


def T(id, en, cy, era, art, sEn, sCy, iEn, iCy, people=(), reads=(), az=(), faq=(), docs=(), battles=(), places=(), ev=None, xev=None):
    return dict(id=id, en=en, cy=cy, era=era, art=art, sEn=sEn, sCy=sCy, iEn=list(iEn), iCy=list(iCy), people=list(people), reads=list(reads),
                az=list(az), faq=list(faq), docs=list(docs), battles=list(battles), places=list(places), ev=ev, xev=xev)


TOPICS = [
 T("language", "The Welsh language", "Yr iaith Gymraeg", "modern", "book",
   "One of the oldest living languages in Europe, and how it survived.", "Un o ieithoedd byw hynaf Ewrop, a sut y goroesodd.",
   ["Welsh is one of the oldest living languages in Europe. It grew from the Brythonic tongue spoken across Britain before the Romans came, and the poems of Aneirin and Taliesin were made in an early form of it around the year 600.",
    "It has come through everything thrown at it. The Acts of Union of 1535 shut it out of law and government, the Blue Books of 1847 called it a barrier to progress, and children were punished with the Welsh Not for speaking it at school. Yet William Morgan’s Bible of 1588, the circulating schools, the Sunday schools and the chapels kept it a language of reading, worship and song.",
    "In the twentieth century its people fought for it: the Urdd in 1922, Tynged yr Iaith in 1962, Cymdeithas yr Iaith’s campaigns for Welsh road signs and S4C, and Welsh-medium schools across the land. Today Welsh is an official language of Wales, spoken by hundreds of thousands and learned by many more."],
   ["Mae’r Gymraeg yn un o ieithoedd byw hynaf Ewrop. Tyfodd o’r iaith Frythoneg a siaredid ar draws Prydain cyn i’r Rhufeiniaid ddod, a lluniwyd cerddi Aneirin a Thaliesin mewn ffurf gynnar arni tua’r flwyddyn 600.",
    "Mae wedi dod drwy bopeth a daflwyd ati. Caeodd Deddfau Uno 1535 hi allan o’r gyfraith a’r llywodraeth, galwodd y Llyfrau Gleision yn 1847 hi’n rhwystr i gynnydd, a chosbwyd plant â’r Welsh Not am ei siarad yn yr ysgol. Ond cadwodd Beibl William Morgan yn 1588, yr ysgolion cylchynol, yr ysgolion Sul a’r capeli hi’n iaith darllen, addoli a chân.",
    "Yn yr ugeinfed ganrif ymladdodd ei phobl drosti: yr Urdd yn 1922, Tynged yr Iaith yn 1962, ymgyrchoedd Cymdeithas yr Iaith dros arwyddion ffyrdd Cymraeg ac S4C, ac ysgolion Cymraeg ledled y wlad. Heddiw mae’r Gymraeg yn iaith swyddogol yng Nghymru, yn cael ei siarad gan gannoedd o filoedd a’i dysgu gan lawer mwy."],
   people=["william-salesbury", "william-morgan", "john-davies-mallwyd", "edward-lhuyd", "griffith-jones", "thomas-charles", "lady-llanover", "om-edwards", "ifan-ab-owen-edwards", "saunders-lewis", "gwynfor-evans", "dafydd-iwan", "t-llew-jones", "betty-campbell"],
   reads=["story-welsh-not.html", "story-language.html", "welsh.html", "story-protest.html", "story-revival.html", "names.html", "towns.html", "literature.html"],
   az=["cymraeg", "brythonic", "mutations", "welsh-bible", "circulating-schools", "sunday-school", "welsh-not", "blue-books", "urdd", "cymdeithas", "welsh-language-acts", "s4c", "welsh-medium"],
   faq=["how-old", "related", "speakers", "survive", "welsh-not", "official", "road-signs", "tynged", "dydd", "learn-welsh"],
   docs=["pencader", "union", "bible-act", "blue-books", "tynged", "language-acts"], places=["library", "celyn"],
   ev=r"Welsh language|Welsh Bible|Bible in Welsh|New Testament|S4C|Cymdeithas yr Iaith|Welsh Not|\bUrdd\b|Tynged|Welsh-medium|road signs|Blue Books|circulating schools|Language Act|official status"),

 T("faith", "Faith in Wales", "Ffydd yng Nghymru", "saints", "cross",
   "Saints, pilgrims, chapels and revivals: sixteen centuries of faith.", "Seintiau, pererinion, capeli a diwygiadau: un ganrif ar bymtheg o ffydd.",
   ["The Welsh were Christians long before the English. Gildas wrote that the faith of Christ reached this island in the last years of the Emperor Tiberius, before AD 37, and Julius and Aaron died for it at Caerleon around 304. In the Age of the Saints, from the 400s to the 600s, men and women such as Dewi, Illtud, Cadog, Teilo, Beuno and Gwenfrewi founded the llannau whose names still cover the map, and Llanilltud Fawr became one of the great schools of the Christian west.",
    "In the Middle Ages pilgrims walked to St Davids, Bardsey and Holywell, and the Cistercian abbeys of Strata Florida, Tintern and many more kept Welsh learning and history alive. In 1588 William Morgan gave Wales the whole Bible in its own language.",
    "From the 1700s the Methodist revival and the Nonconformist chapels remade Wales: Howell Harris and Williams Pantycelyn, the hymns of Ann Griffiths, Thomas Charles’s Sunday schools and Mary Jones’s walk to Bala for a Bible. The revival of 1904–05 under Evan Roberts was felt around the world, and in 1920 the Church in Wales became a church of its own."],
   ["Roedd y Cymry’n Gristnogion ymhell cyn y Saeson. Ysgrifennodd Gildas i ffydd Crist gyrraedd yr ynys hon ym mlynyddoedd olaf yr Ymerawdwr Tiberius, cyn 37 OC, a bu farw Iŵl ac Aaron drosti yng Nghaerllion tua 304. Yn Oes y Seintiau, o’r 400au i’r 600au, sefydlodd dynion a menywod fel Dewi, Illtud, Cadog, Teilo, Beuno a Gwenfrewi y llannau y mae eu henwau’n dal i orchuddio’r map, a daeth Llanilltud Fawr yn un o ysgolion mawr y gorllewin Cristnogol.",
    "Yn yr Oesoedd Canol cerddodd pererinion i Dyddewi, Enlli a Threffynnon, a chadwodd abatai Sistersaidd Ystrad Fflur, Tyndyrn a llawer mwy ddysg a hanes Cymru’n fyw. Yn 1588 rhoddodd William Morgan y Beibl cyfan i Gymru yn ei hiaith ei hun.",
    "O’r 1700au ymlaen ail-luniodd y diwygiad Methodistaidd a chapeli’r Anghydffurfwyr Gymru: Howell Harris a Williams Pantycelyn, emynau Ann Griffiths, ysgolion Sul Thomas Charles a thaith Mary Jones i’r Bala am Feibl. Teimlwyd diwygiad 1904–05 dan Evan Roberts ar draws y byd, ac yn 1920 daeth yr Eglwys yng Nghymru’n eglwys ar ei phen ei hun."],
   people=["bran-fendigaid", "lleurwg", "julius-and-aaron", "pelagius", "dewi-sant", "non", "illtud", "cadog", "teilo", "padarn", "deiniol", "samson", "beuno", "gwenfrewi", "melangell", "dwynwen", "richard-davies", "william-morgan", "howell-harris", "pantycelyn", "ann-griffiths", "thomas-charles", "mary-jones", "christmas-evans", "evan-roberts", "rowan-williams"],
   reads=["story-christianity.html", "story-joseph.html", "story-lucius.html", "story-bran.html", "story-patrick.html", "saints.html", "trail-song.html", "story-learning.html", "legend-gwenffrewi.html", "legend-melangell.html", "legend-dwynwen.html"],
   az=["age-of-saints", "llan", "clas", "inscribed-stones", "pilgrimage", "holy-well", "cistercians", "welsh-bible", "nonconformity", "methodist-revival", "sunday-school", "revival-1904", "disestablishment", "plygain", "cymanfa", "gwyl-dewi"],
   faq=["patron", "christianity", "chapels", "bible"],
   docs=["bible-act", "sunday-closing", "church-act"],
   places=["stdavids", "llanilltud", "enlli", "treffynnon", "strataflorida", "tintern", "maenachwyfan", "llanfaches", "ybala"],
   ev=r"\bSaint\b|\bSt [A-Z]|abbey|Abbey|monaster|Methodist|chapel|Bible|[Rr]evival|pilgrim|bishop|Cistercian|Christian|Church in Wales|Sunday school|hymn", xev=r"Rhodri gains|Early written|Welsh Not|Annals of Wales"),

 T("law", "Law and government", "Cyfraith a llywodraeth", "kings", "chair",
   "From the Laws of Hywel Dda to the Senedd.", "O Gyfreithiau Hywel Dda i’r Senedd.",
   ["Wales had its own law long before it had English law. Hywel Dda gathered the laws of Wales at Whitland in the 900s, and Cyfraith Hywel shaped Welsh life for six hundred years. It settled killings with payment rather than revenge, gave a wife her share of the household goods if a marriage ended, and spared a hungry traveller who took food to stay alive.",
    "After 1282 the Statute of Rhuddlan brought in English criminal law, but Welsh law lived on for land and family matters until the Acts of Union of 1535 and 1542 ended it. Wales was then governed through thirteen shires, its own Courts of Great Sessions until 1830, and the Council of Wales and the Marches at Ludlow.",
    "From 1881 Parliament began to treat Wales as a nation again: the Sunday Closing Act, the Welsh Church Act, the Welsh Office in 1964, and at last the vote of 1997 that brought a National Assembly in 1999. Today Senedd Cymru makes the laws of Wales, as Owain Glyndŵr’s parliaments at Machynlleth once hoped."],
   ["Roedd gan Gymru ei chyfraith ei hun ymhell cyn iddi gael cyfraith Lloegr. Casglodd Hywel Dda gyfreithiau Cymru yn Hendy-gwyn yn y 900au, a bu Cyfraith Hywel yn llunio bywyd Cymru am chwe chan mlynedd. Setlai lofruddiaethau â thâl yn hytrach na dial, rhoddai i wraig ei chyfran o eiddo’r aelwyd os deuai priodas i ben, ac arbedai deithiwr newynog a gymerai fwyd i gadw’n fyw.",
    "Wedi 1282 daeth Statud Rhuddlan â chyfraith droseddol Lloegr i mewn, ond bu cyfraith Cymru fyw ar gyfer tir a materion teuluol nes i Ddeddfau Uno 1535 a 1542 ddod â hi i ben. Wedyn llywodraethwyd Cymru drwy dair sir ar ddeg, ei Llysoedd y Sesiwn Fawr ei hun hyd 1830, a Chyngor Cymru a’r Gororau yn Llwydlo.",
    "O 1881 ymlaen dechreuodd y Senedd drin Cymru fel cenedl eto: Deddf Cau ar y Sul, Deddf yr Eglwys yng Nghymru, y Swyddfa Gymreig yn 1964, ac yn olaf pleidlais 1997 a ddaeth â Chynulliad Cenedlaethol yn 1999. Heddiw mae Senedd Cymru’n gwneud cyfreithiau Cymru, fel y gobeithiai seneddau Owain Glyndŵr ym Machynlleth gynt."],
   people=["hywel-dda", "llywelyn-fawr", "ednyfed-fychan", "llywelyn-ap-gruffudd", "owain-glyndwr", "harri-tudur", "henry-richard", "lloyd-george", "jim-griffiths", "gwynfor-evans", "ron-davies", "rhodri-morgan", "carwyn-jones", "mark-drakeford", "eluned-morgan"],
   reads=["laws.html", "story-hywel.html", "kings.html", "story-glyndwr.html", "story-revival.html", "maps.html"],
   az=["cyfraith-hywel", "galanas", "sarhaed", "cyfran", "amobr", "llys", "cantref", "cwmwd", "pura-wallia", "march", "principality", "statute-rhuddlan", "acts-of-union", "great-sessions", "council-marches", "shire", "welsh-office", "devolution", "senedd", "first-minister"],
   faq=["hywel", "welsh-law-end", "acts-union", "parliament", "counties", "senedd-powers", "first-minister"],
   docs=["montgomery", "rhuddlan", "pennal", "union", "sunday-closing", "church-act", "language-acts", "devolution"],
   places=["hendygwyn", "machynlleth", "senedd"],
   ev=r"\blaws?\b|\bLaws?\b|\bAct\b|Senedd|Assembly|[Pp]arliament|Welsh Office|Secretary of State|referendum|Great Sessions|Council of Wales|Treaty|Statute", xev=r"Bleddyn|supreme|ring of iron|Keir Hardie|Welsh revolt|Schools for every"),

 T("war", "War and defence", "Rhyfel ac amddiffyn", "medieval", "sword",
   "Two thousand years of Welsh courage, from Caradog to Mametz Wood.", "Dwy fil o flynyddoedd o ddewrder Cymreig, o Garadog i Goed Mametz.",
   ["Wales was the hardest-won land in Britain. The Normans took England in five years; Wales held out for 216. From Caradog against Rome to Llywelyn ap Gruffudd and Owain Glyndŵr, Welsh leaders fought with skill and courage in hills that favoured the defender.",
    "Welsh longbowmen became famous across Europe and fought at Crécy, Poitiers and Agincourt. In 1485 an army that gathered its strength in Wales put Harri Tudur on the throne at Bosworth, and in 1797 Jemima Nicholas and the people of Fishguard saw off the last invasion of Britain.",
    "In the First World War the 38th (Welsh) Division took Mametz Wood, and the poet Hedd Wyn won the chair at the Eisteddfod of 1917 five weeks after he fell at Pilckem. Their memory is kept at Yr Ysgwrn, at Mametz and in the memorials of every town and village in Wales.",
    "In the Second World War the bombers came for the ports of Cardiff, Swansea and Pembroke Dock, two hundred thousand evacuees found homes in Wales, the 2nd South Wales Borderers landed on Gold Beach on D-Day, the Welsh Guards were the first into Brussels, and Lieutenant Tasker Watkins won the Victoria Cross in Normandy."],
   ["Cymru oedd y wlad anoddaf ei hennill ym Mhrydain. Cymerodd y Normaniaid Loegr mewn pum mlynedd; daliodd Cymru allan am 216. O Garadog yn erbyn Rhufain i Lywelyn ap Gruffudd ac Owain Glyndŵr, ymladdodd arweinwyr Cymru’n fedrus a dewr mewn bryniau a ffafriai’r amddiffynnwr.",
    "Daeth bwasaethwyr Cymru’n enwog ar draws Ewrop gan ymladd yn Crécy, Poitiers ac Agincourt. Yn 1485 rhoddodd byddin a gasglodd ei nerth yng Nghymru Harri Tudur ar yr orsedd yn Bosworth, ac yn 1797 gyrrodd Jemima Nicholas a phobl Abergwaun y goresgyniad olaf ar Brydain ymaith.",
    "Yn y Rhyfel Byd Cyntaf cipiodd yr Adran Gymreig (38ain) Goed Mametz, ac enillodd y bardd Hedd Wyn gadair Eisteddfod 1917 bum wythnos wedi iddo syrthio yn Pilckem. Cedwir eu cof yn Yr Ysgwrn, ym Mametz ac yng nghofebion pob tref a phentref yng Nghymru.",
    "Yn yr Ail Ryfel Byd daeth yr awyrennau bomio am borthladdoedd Caerdydd, Abertawe a Doc Penfro, cafodd dau gan mil o faciwîs gartref yng Nghymru, glaniodd 2il Fataliwn Cyffinwyr De Cymru ar Draeth Gold ar Ddiwrnod D, y Gwarchodlu Cymreig oedd y cyntaf i mewn i Frwsel, ac enillodd yr Is-gapten Tasker Watkins Groes Fictoria yn Normandi."],
   people=["caratacus", "cadwallon", "owain-gwynedd", "gwenllian", "yr-arglwydd-rhys", "llywelyn-fawr", "llywelyn-ap-gruffudd", "madog-ap-llywelyn", "owain-lawgoch", "hywel-y-fwyall", "owain-glyndwr", "rhys-gwilym-ap-tudur", "harri-tudur", "rhys-ap-thomas", "jemima-nicholas", "hedd-wyn", "tasker-watkins", "alun-lewis", "simon-weston"],
   reads=["battles.html", "castles.html", "story-unconquered.html", "story-glyndwr.html", "story-longbow.html", "story-castles.html", "story-wales-at-war.html", "story-blitz-on-wales.html", "story-home-front-wales.html", "story-welsh-regiments-1944.html", "story-welsh-at-cassino.html", "story-researching-the-war.html", "story-civil-war.html", "story-kingdom-divided.html", "story-war-in-the-valleys.html", "story-second-war.html"],
   az=["hillfort", "offas-dyke", "teulu", "penteulu", "longbow", "motte", "welsh-castles", "iron-ring", "glyndwr-rising", "welsh-guards"],
   faq=["caradog", "normans", "so-many-castles", "gwenllian", "1282", "glyndwr", "lawgoch", "longbow", "fishguard", "hedd-wyn"],
   docs=["tacitus", "snowdon1282", "indenture"],
   battles=["mon60", "caradog", "catraeth", "crugmawr", "maesgwenllian", "crogen", "cymerau", "moelydon", "cilmeri", "hyddgen", "brynglas", "bosworth", "fishguard", "mametz", "pilckem"],
   places=["trerceiri", "cilmeri", "harlech", "conwy", "caernarfon", "fishguard", "epynt", "yrysgwrn"],
   ev=r"[Bb]attle|\bwar\b|\bWar\b|\bsiege\b|besieg|army|invasion|invade|campaign|rising\b", xev=r"History of the Britons"),

 T("industry", "Industry and work", "Diwydiant a gwaith", "industrial", "pit",
   "Copper, iron, slate and coal: the first industrial nation.", "Copr, haearn, llechi a glo: y genedl ddiwydiannol gyntaf.",
   ["Wales was the first industrial nation in the world, the first where more people worked in industry than on the land. Copper from Parys Mountain, iron from Merthyr and Blaenavon, slate from Dinorwig and Penrhyn, and coal from the valleys of the south powered the age of steam around the globe.",
    "Swansea became Copperopolis, Merthyr Tydfil the largest town in Wales and the iron capital of the world, and Cardiff the greatest coal port on earth. Welsh engineers built ironworks as far away as Ukraine, where John Hughes founded the town of Yuzovka.",
    "Working people stood up for a fair deal: the Merthyr Rising of 1831 and Dic Penderyn, the Chartists at Newport in 1839, the Rebecca Riots, and the miners’ Federation with its halls and libraries. From the valleys came Aneurin Bevan and the National Health Service, modelled on the medical aid society of Tredegar."],
   ["Cymru oedd cenedl ddiwydiannol gyntaf y byd, y gyntaf lle’r oedd mwy o bobl yn gweithio mewn diwydiant nag ar y tir. Gyrrodd copr o Fynydd Parys, haearn o Ferthyr a Blaenafon, llechi o Ddinorwig a’r Penrhyn, a glo o gymoedd y de oes y stêm o amgylch y byd.",
    "Daeth Abertawe’n Gopropolis, Merthyr Tudful yn dref fwyaf Cymru a phrifddinas haearn y byd, a Chaerdydd yn borthladd glo mwyaf y ddaear. Cododd peirianwyr o Gymru weithfeydd haearn mor bell ag Wcráin, lle sefydlodd John Hughes dref Yuzovka.",
    "Safodd y gweithwyr dros chwarae teg: Gwrthryfel Merthyr yn 1831 a Dic Penderyn, y Siartwyr yng Nghasnewydd yn 1839, Helyntion Beca, a Ffed y glowyr gyda’i neuaddau a’i llyfrgelloedd. O’r cymoedd daeth Aneurin Bevan a’r Gwasanaeth Iechyd Gwladol, ar batrwm cymdeithas cymorth meddygol Tredegar."],
   people=["william-edwards", "lucy-thomas", "david-thomas-iron", "john-hughes-yuzovka", "david-davies-llandinam", "pryce-pryce-jones", "robert-owen", "dic-penderyn", "john-frost", "twm-carnabwth", "elizabeth-andrews", "jim-griffiths", "aneurin-bevan"],
   reads=["story-industry.html", "story-coal.html", "story-copper-kingdom.html", "story-aberfan.html", "trail-coal.html", "story-protest.html"],
   az=["copperopolis", "ironworks", "slate", "coal", "the-fed", "miners-institute", "tredegar", "merthyr-rising", "chartists", "rebecca-riots", "tonypandy", "miners-strike", "aberfan"],
   faq=["first-industrial", "coal", "dic", "chartists", "red-flag", "nhs", "aberfan"],
   battles=["merthyr", "newport"],
   places=["parys", "blaenavon", "merthyr", "dinorwig", "pontcysyllte", "westgate", "tonypandy", "senghennydd", "aberfan"],
   ev=r"\bcoal|\biron|copper|\bslate|ironworks|miners|colliery|pit\b|\bstrike|Chartist|railway|steel|docks|quarr|canal|industr|tinplate|NHS", xev=r"sun-disc|strikes back|ring of iron|S4C|Epynt"),

 T("countryside", "Countryside and farming", "Cefn gwlad a ffermio", "tudor", "hare",
   "Hafod and hendre, drovers, fairs and the old customs of rural Wales.", "Hafod a hendre, porthmyn, ffeiriau a hen arferion cefn gwlad Cymru.",
   ["For most of its history Wales was a land of farms. Families took their flocks and herds up to the hafod, the summer dwelling on the hills, and back down to the hendre, the winter home, each year. The cattle and sheep of Wales were walked to the fairs of England by the drovers, who carried news and money across the border; the Black Ox bank of Llandovery began with them.",
    "Country life had its own rich customs: the noson lawen, the plygain carols, the Mari Lwyd and calennig at New Year, and lovespoons carved as tokens of love. When tolls and hardship pressed too hard in the 1840s, the farmers of the west rose as the Rebecca Riots, dressed in women’s clothes, and broke down the tollgates.",
    "In the twentieth century the countryside gave Wales the poets Hedd Wyn, Waldo Williams and R. S. Thomas, and its great causes: Epynt, cleared for the army in 1940, and Capel Celyn, drowned for Liverpool’s water in 1965. St Fagans keeps the farmhouses, chapels and mills of old Wales for everyone to walk through."],
   ["Am y rhan fwyaf o’i hanes gwlad o ffermydd oedd Cymru. Âi teuluoedd â’u preiddiau a’u gyrroedd i fyny i’r hafod ar y bryniau, ac yn ôl i lawr i’r hendre, cartref y gaeaf, bob blwyddyn. Cerddwyd gwartheg a defaid Cymru i ffeiriau Lloegr gan y porthmyn, a gariai newyddion ac arian dros y ffin; o’u plith hwy y cododd Banc yr Eidion Du yn Llanymddyfri.",
    "Roedd gan fywyd y wlad ei arferion cyfoethog ei hun: y noson lawen, carolau’r plygain, y Fari Lwyd a’r calennig adeg y Flwyddyn Newydd, a llwyau caru wedi’u cerfio’n arwydd o gariad. Pan bwysodd tollau a chaledi’n ormodol yn y 1840au, cododd ffermwyr y gorllewin yn Helyntion Beca, wedi’u gwisgo mewn dillad menywod, a chwalu’r tollbyrth.",
    "Yn yr ugeinfed ganrif rhoddodd cefn gwlad i Gymru’r beirdd Hedd Wyn, Waldo Williams ac R. S. Thomas, a’i hachosion mawr: Epynt, a gliriwyd i’r fyddin yn 1940, a Chapel Celyn, a foddwyd i roi dŵr i Lerpwl yn 1965. Mae Sain Ffagan yn cadw ffermdai, capeli a melinau’r hen Gymru i bawb gerdded drwyddynt."],
   people=["meddygon-myddfai", "twm-sion-cati", "thomas-pennant", "david-jones-llandovery", "twm-carnabwth", "hedd-wyn", "kate-roberts", "waldo-williams", "r-s-thomas", "kyffin-williams", "t-llew-jones"],
   reads=["story-long-drove.html", "story-end-of-the-drove.html", "story-drovers-roads.html", "story-welsh-longhouse.html", "story-traditional-welsh-food.html", "story-welsh-recipes.html", "towns.html", "symbols.html", "legend-llynyfan.html", "legend-twm.html", "welsh.html"],
   az=["hafod", "longhouse", "drovers", "maerdref", "uchelwyr", "noson-lawen", "plygain", "mari-lwyd", "calennig", "lovespoon", "welsh-costume", "ceffyl-pren", "rebecca-riots", "tryweryn"],
   faq=["tryweryn", "place-name"],
   places=["stfagans", "hafod", "epynt", "celyn", "yrysgwrn", "talacharn"],
   ev=r"\bfarm|drover|Rebecca|enclosure|Tryweryn|Epynt|Royal Welsh|\bwool|sheep|cattle|rural|harvest|tollgate|drovers|Black Ox|St Fagans|hafod", xev=r"[Bb]attle of St Fagans"),   # the 1648 battle is not farming (review list 7, no. 141)

 T("buildings", "Houses and buildings", "Tai ac adeiladau", "medieval", "castle",
   "Longhouses, gentry halls and mansions, cottages, churches, chapels and terraces: how the Welsh built.", "Tai hir, neuaddau a phlastai’r uchelwyr, bythynnod, eglwysi, capeli a thai teras: sut y cododd y Cymry.",
   ["The buildings of Wales tell the story of the people who lived in them. In the uplands the farmer and his cattle lived under one roof in the tŷ hir, the longhouse. After Owain Glyndŵr’s rising the uchelwyr, the Welsh gentry, built great open halls such as Llwyn Celyn, Bryndraenog and Tretower Court, where the poets came to sing.",
    "Most people lived in far smaller homes: the cottages of the quarrymen, shepherds and farmhands, with one room and a half-loft, walls of mountain boulders or clay, and sometimes a tŷ unnos raised on the common in a single night. Tree rings now date many of these houses to the very year their oak was felled.",
    "In the nineteenth century the Nonconformist chapels rose in every town and village, many of them built and paid for by their own congregations, and in the iron and coal valleys long terraces of stone and brick workers’ houses climbed the hillsides.",
    "You can walk into many of them today. St Fagans has rebuilt farmhouses, cottages, a chapel and a terrace from every part of Wales, Cadw cares for Tretower Court and the great castles, and the Landmark Trust lets you stay in Llwyn Celyn. This guide gathers every page on the site about Welsh houses and buildings."],
   ["Mae adeiladau Cymru’n adrodd hanes y bobl a fu’n byw ynddynt. Yn yr ucheldir roedd y ffermwr a’i wartheg yn byw dan yr un to yn y tŷ hir. Wedi gwrthryfel Owain Glyndŵr cododd yr uchelwyr neuaddau agored mawr megis Llwyn Celyn, Bryndraenog a Llys Tretŵr, lle deuai’r beirdd i ganu.",
    "Mewn cartrefi llawer llai y trigai’r rhan fwyaf o bobl: bythynnod y chwarelwyr, y bugeiliaid a’r gweision fferm, ag un ystafell a hanner llofft, waliau o gerrig mawr y mynydd neu o glai, ac weithiau dŷ unnos a godwyd ar y comin mewn un noson. Erbyn hyn mae cylchoedd coed yn dyddio llawer o’r tai hyn i’r union flwyddyn y cwympwyd eu derw.",
    "Yn y bedwaredd ganrif ar bymtheg cododd capeli’r Anghydffurfwyr ym mhob tref a phentref, llawer ohonynt wedi’u codi a’u talu gan eu cynulleidfaoedd eu hunain, ac yng nghymoedd yr haearn a’r glo dringai rhesi hir o dai gweithwyr o garreg a brics i fyny’r llethrau.",
    "Gallwch gerdded i mewn i lawer ohonynt heddiw. Mae Sain Ffagan wedi ailgodi ffermdai, bythynnod, capel a theras o bob rhan o Gymru, mae Cadw yn gofalu am Lys Tretŵr a’r cestyll mawr, ac mae Ymddiriedolaeth Landmark yn gadael i chi aros yn Llwyn Celyn. Mae’r canllaw hwn yn casglu pob tudalen ar y wefan am dai ac adeiladau Cymru."],
   people=["iorwerth-peate", "william-herbert", "lewys-glyn-cothi", "william-crawshay-ii", "william-wroth", "joseph-parry", "catrin-o-ferain", "melangell"],
   reads=["story-welsh-longhouse.html", "story-hall-houses.html", "story-cottages.html", "story-chapels.html", "story-terraces.html", "story-gentry-houses.html", "story-old-churches.html", "story-castles.html", "courts.html", "story-slate-roofing-the-world.html"],
   az=["longhouse", "hall-house", "cruck", "croglofft", "ty-unnos", "set-fawr", "catslide", "cross-passage", "beudy", "louvre", "crow-stepped-gable", "rood-screen", "nonconformity", "uchelwyr", "hafod"],
   places=["stfagans", "tretower", "llanthony", "plasmawr", "tymawr", "erddig", "penrhyn", "blaenavon", "sycharth", "llysrhosyr", "pennantmelangell"],
   ev=r"St Fagans|longhouse|hall-house|Tretower|Plas Mawr|cottage|chapel at Llanfaches|Cyfarthfa|Melangell at Pennant", xev=r"[Bb]attle of St Fagans"),   # no. 141

 T("women", "Women of Wales", "Menywod Cymru", "today", "lady",
   "Princesses, saints, poets, doctors, campaigners and champions.", "Tywysogesau, seintiau, beirdd, meddygon, ymgyrchwyr a phencampwyr.",
   ["Welsh history is full of women who led. Under the Laws of Hywel a wife had a right to her share of the household goods if a marriage ended, at a time when few women in Europe had any such right. Princess Gwenllian led an army against the Normans at Kidwelly in 1136, Siwan worked as a peacemaker between Gwynedd and England, and Catrin of Berain was remembered as Mam Cymru, the mother of Wales.",
    "In the age of the chapels Ann Griffiths wrote some of the greatest hymns in Welsh, and Mary Jones walked about 25 miles for a Bible. Cranogwen taught navigation to sailors and edited a magazine for women, Betsi Cadwaladr nursed in the Crimea, and Frances Hoggan became the first British woman to earn a doctorate in medicine, in Zurich in 1870.",
    "In 1923–24 the women of Wales sent a peace petition with 390,296 names to the women of America. Lady Rhondda fought for the vote, Megan Lloyd George became the first woman MP for a Welsh seat, and in 2003 the Senedd became the first parliament in the world with as many women members as men."],
   ["Mae hanes Cymru’n llawn menywod a arweiniodd. Dan Gyfreithiau Hywel roedd gan wraig hawl i’w chyfran o eiddo’r aelwyd os deuai priodas i ben, ar adeg pan nad oedd gan fawr ddim menywod yn Ewrop hawl o’r fath. Arweiniodd y Dywysoges Gwenllian fyddin yn erbyn y Normaniaid yng Nghydweli yn 1136, gweithiodd Siwan fel heddychwraig rhwng Gwynedd a Lloegr, a chofiwyd Catrin o Ferain fel Mam Cymru.",
    "Yn oes y capeli ysgrifennodd Ann Griffiths rai o’r emynau mwyaf yn y Gymraeg, a cherddodd Mary Jones tua phum milltir ar hugain am Feibl. Dysgodd Cranogwen fordwyo i forwyr a golygodd gylchgrawn i fenywod, bu Betsi Cadwaladr yn nyrsio yn y Crimea, a daeth Frances Hoggan y fenyw gyntaf o Brydain i ennill doethuriaeth mewn meddygaeth, yn Zurich yn 1870.",
    "Yn 1923–24 anfonodd menywod Cymru ddeiseb heddwch gyda 390,296 o enwau at fenywod America. Ymladdodd yr Arglwyddes Rhondda dros y bleidlais, daeth Megan Lloyd George yn AS benywaidd cyntaf dros sedd yng Nghymru, ac yn 2003 daeth y Senedd yn senedd gyntaf y byd gyda chymaint o aelodau benywaidd â gwrywaidd."],
   people=["elen-luyddog", "non", "dwynwen", "gwenfrewi", "melangell", "nest", "gwenllian", "siwan", "gwenllian-ferch-llywelyn", "catrin-glyndwr", "gwerful-mechain", "catrin-o-ferain", "jemima-nicholas", "ann-griffiths", "mary-jones", "lucy-thomas", "lady-llanover", "lady-charlotte-guest", "betsi-cadwaladr", "cranogwen", "frances-hoggan", "elizabeth-phillips-hughes", "gwen-john", "morfydd-owen", "annie-hughes-griffiths", "elizabeth-andrews", "lady-rhondda", "megan-lloyd-george", "kate-roberts", "grace-williams", "elaine-morgan", "betty-campbell", "shirley-bassey", "tanni-grey-thompson", "nicole-cooke", "jade-jones", "eluned-morgan"],
   reads=["trail-women.html", "story-firsts.html", "family-trees.html"],
   az=["amobr", "cyfraith-hywel"],
   faq=["women-rulers", "gwenllian", "women-vote"],
   battles=["maesgwenllian", "fishguard"],
   ev=r"\bwomen\b|\bWomen\b|\bwoman\b|\bLady\b|suffrag|Peace Petition|Gwenllian|Siwan|Ann Griffiths|Cranogwen|Betsi|Mary Jones|Greenham|Jemima", xev=r"Red Lady|Lord Rhys|Rebecca|Newport"),

 T("music", "Music and poetry", "Cerdd a barddoniaeth", "kings", "gorsedd",
   "Fourteen centuries of poets, harpers, hymns and choirs.", "Pedair canrif ar ddeg o feirdd, telynorion, emynau a chorau.",
   ["The poets of Wales have been at work for fourteen hundred years. Aneirin and Taliesin sang of the warriors of the Old North around 600, and the court poets of the princes praised their lords in verse of great craft. From them came cynghanedd, the strict music of sound within a line that Welsh poets still write today.",
    "In 1176 the Lord Rhys held the first recorded eisteddfod at Cardigan, with a chair for the best poet and another for the best musician. Dafydd ap Gwilym, Guto’r Glyn and Gwerful Mechain wrote cywyddau that are still read with joy, and the harp, the crwth and later the triple harp carried Welsh music from hall to hall.",
    "In the age of the chapels Wales became the Land of Song: hymns sung in four-part harmony, great choirs, the cymanfa ganu, and Hen Wlad fy Nhadau, written in Pontypridd in 1856. Welsh voices have since filled opera houses, concert halls and stadiums the world over, and the National Eisteddfod is the largest festival of competitive music and poetry in Europe."],
   ["Mae beirdd Cymru wedi bod wrth eu gwaith ers mil a phedwar cant o flynyddoedd. Canodd Aneirin a Thaliesin am ryfelwyr yr Hen Ogledd tua 600, a chanmolodd beirdd llys y tywysogion eu harglwyddi mewn cerddi o grefft fawr. Ohonynt hwy y daeth y gynghanedd, cerddoriaeth gaeth y seiniau o fewn llinell y mae beirdd Cymru’n dal i’w hysgrifennu heddiw.",
    "Yn 1176 cynhaliodd yr Arglwydd Rhys yr eisteddfod gyntaf a gofnodwyd yn Aberteifi, gyda chadair i’r bardd gorau ac un arall i’r cerddor gorau. Ysgrifennodd Dafydd ap Gwilym, Guto’r Glyn a Gwerful Mechain gywyddau a ddarllenir â llawenydd o hyd, a chariodd y delyn, y crwth ac yn ddiweddarach y delyn deires gerddoriaeth Cymru o neuadd i neuadd.",
    "Yn oes y capeli daeth Cymru’n Wlad y Gân: emynau mewn pedwar llais, corau mawr, y gymanfa ganu, a Hen Wlad fy Nhadau, a ysgrifennwyd ym Mhontypridd yn 1856. Ers hynny mae lleisiau Cymru wedi llenwi tai opera, neuaddau cyngerdd a stadia ledled y byd, a’r Eisteddfod Genedlaethol yw gŵyl gystadleuol fwyaf Ewrop i gerddoriaeth a barddoniaeth."],
   people=["aneirin", "taliesin", "meilyr-brydydd", "cynddelw", "dafydd-ap-gwilym", "iolo-goch", "guto-r-glyn", "gwerful-mechain", "lewys-glyn-cothi", "pantycelyn", "iolo-morganwg", "evan-james", "joseph-parry", "morfydd-owen", "hedd-wyn", "ivor-novello", "grace-williams", "dylan-thomas", "waldo-williams", "geraint-evans", "dafydd-iwan", "karl-jenkins", "bryn-terfel", "mererid-hopwood", "katherine-jenkins", "stuart-burrows", "gwyneth-jones", "spencer-davis", "aled-jones", "donna-lewis", "marina-diamandis"],
   reads=["literature.html", "books.html", "triads.html", "mabinogion.html", "trail-song.html", "story-iolo.html", "story-eisteddfod.html", "story-the-carol-at-caerwys.html"],
   az=["cynfeirdd", "gogynfeirdd", "cywyddwyr", "cynghanedd", "cywydd", "englyn", "awdl", "pencerdd", "bardd-teulu", "cyfarwydd", "four-ancient-books", "eisteddfod", "gorsedd", "chair-crown", "triple-harp", "crwth", "cerdd-dant", "cymanfa", "noson-lawen", "hen-wlad"],
   faq=["taliesin", "dafydd", "eisteddfod", "gorsedd", "land-of-song", "anthem", "hedd-wyn", "iolo"],
   docs=["marwnad", "anthem"],
   places=["cardigan", "talacharn", "yrysgwrn", "llangollen"],
   ev=r"[Ee]isteddfod|\bpoet|\bpoem|hymn|choir|\bharp|\bsong|music|anthem|Gorsedd|\bbard", xev=r"Lindisfarne|Arfderydd|^Cadwaladr|Tintern|Lord Rhys dies|is born|first Welsh earl|executed"),

 T("abroad", "The Welsh abroad", "Y Cymry ar wasgar", "industrial", "ship",
   "Brittany, Pennsylvania, Patagonia and beyond.", "Llydaw, Pennsylvania, Patagonia a thu hwnt.",
   ["The Welsh have carried their language and their faith around the world. In the 400s and 500s Britons crossed the sea to Armorica and gave it a new name, Brittany, and a language that is a sister of Welsh. Welsh tradition holds that Madog ab Owain Gwynedd sailed west and found a land beyond the ocean around 1170.",
    "From the 1680s Welsh Quakers settled the Welsh Tract in Pennsylvania, and in the 1800s thousands followed the coal and slate to Scranton, Utica and the mining towns of America. Welsh missionaries took the Bible to Madagascar and the Khasi Hills of India, and Welsh engineers built Yuzovka in Ukraine.",
    "In 1865 the Mimosa landed 153 settlers in Patagonia, where they built Y Wladfa, a Welsh-speaking colony, and made the desert bloom with irrigation. Welsh is still spoken in the Chubut valley today, and people of Welsh descent around the world, from Australia to Ohio, remember where they came from."],
   ["Mae’r Cymry wedi cario’u hiaith a’u ffydd o amgylch y byd. Yn y 400au a’r 500au croesodd Brythoniaid y môr i Armorica a rhoi enw newydd iddi, Llydaw, ac iaith sy’n chwaer i’r Gymraeg. Yn ôl traddodiad Cymru hwyliodd Madog ab Owain Gwynedd tua’r gorllewin a chanfod tir y tu hwnt i’r cefnfor tua 1170.",
    "O’r 1680au ymlaen ymsefydlodd Crynwyr o Gymru yn y Rhandir Cymreig ym Mhennsylvania, ac yn y 1800au dilynodd miloedd y glo a’r llechi i Scranton, Utica a threfi mwyngloddio America. Aeth cenhadon o Gymru â’r Beibl i Fadagasgar a Bryniau Khasia yn India, a chododd peirianwyr o Gymru Yuzovka yn Wcráin.",
    "Yn 1865 glaniodd y Mimosa 153 o ymsefydlwyr ym Mhatagonia, lle codasant y Wladfa, trefedigaeth Gymraeg ei hiaith, a gwneud i’r anialwch flodeuo drwy ddyfrhau. Siaredir Cymraeg yn nyffryn Camwy o hyd, ac mae pobl o dras Gymreig ledled y byd, o Awstralia i Ohio, yn cofio o ble y daethant."],
   people=["samson", "madog", "richard-amerike", "thomas-button", "elihu-yale", "morgan-john-rhys", "john-evans-waunfawr", "david-griffiths-missionary", "michael-d-jones", "lewis-jones-patagonia", "john-hughes-yuzovka", "henry-morton-stanley", "edgar-evans", "billy-hughes", "julia-gillard", "tori-james"],
   reads=["welsh-overseas.html", "event-y-wladfa.html", "story-madog.html", "story-world.html", "story-brittany.html", "trail-sea.html", "saints-llydaw.html", "family-history.html"],
   az=["llydaw", "welsh-tract", "y-wladfa"],
   faq=["patagonia", "abroad", "ancestors", "surname"],
   ev=r"Patagonia|America|Pennsylvania|emigra|Mimosa|Wladfa|Yuzovka|Brittany|Australia|Madagascar|India|Ohio|Canada|New Zealand|South Africa", xev=r"Illtud|Teilo|Tenby|Royal Charter|All Blacks"),

 T("science", "Science and invention", "Gwyddoniaeth a dyfeisio", "modern", "owl",
   "The equals sign, π, the fuel cell, the microphone and more.", "Yr arwydd hafal, π, y gell danwydd, y meicroffon a rhagor.",
   ["Wales has given the world far more inventions than its size would suggest. Robert Recorde of Tenby invented the equals sign in 1557, and William Jones of Anglesey was the first to use the Greek letter π for the ratio of a circle’s circumference to its diameter. The Physicians of Myddfai wrote down the medicine of Wales in the Middle Ages.",
    "In the age of steam and electricity William Grove built the first fuel cell, David Edward Hughes invented the carbon microphone, and Alfred Russel Wallace worked out natural selection at the same time as Darwin. Hugh Owen Thomas’s splint, brought to the Western Front by his nephew Robert Jones, saved the lives of thousands of soldiers.",
    "In the twentieth century Edward Bowen helped build airborne radar, Donald Davies of Treorchy invented packet switching, independently of the American Paul Baran, and named the ‘packets’ that carry every message on the internet, Brian Josephson won the Nobel Prize for physics, and Tom Parry Jones invented the electronic breathalyser."],
   ["Mae Cymru wedi rhoi llawer mwy o ddyfeisiadau i’r byd nag y byddai ei maint yn ei awgrymu. Dyfeisiodd Robert Recorde o Ddinbych-y-pysgod yr arwydd hafal yn 1557, a William Jones o Fôn oedd y cyntaf i ddefnyddio’r llythyren Roeg π am gymhareb cylchedd cylch i’w ddiamedr. Ysgrifennodd Meddygon Myddfai feddygaeth Cymru i lawr yn yr Oesoedd Canol.",
    "Yn oes y stêm a’r trydan adeiladodd William Grove y gell danwydd gyntaf, datblygodd David Edward Hughes feicroffon carbon cynnar, a gweithiodd Alfred Russel Wallace ddetholiad naturiol allan yr un pryd â Darwin. Achubodd sblint Hugh Owen Thomas, a ddygwyd i’r Ffrynt Gorllewinol gan ei nai Robert Jones, fywydau miloedd o filwyr.",
    "Yn yr ugeinfed ganrif helpodd Edward Bowen i greu radar awyr, dyfeisiodd Donald Davies o Dreorci switsio pecynnau, heb wybod am waith yr Americanwr Paul Baran, a rhoi’r enw ‘pecynnau’ i’r darnau sy’n cario pob neges ar y rhyngrwyd, enillodd Brian Josephson Wobr Nobel am ffiseg, a dyfeisiodd Tom Parry Jones yr anadliedydd electronig."],
   people=[s for s in ["meddygon-myddfai", "robert-recorde", "john-dee", "william-jones", "edward-lhuyd", "thomas-pennant", "richard-price", "william-grove", "alfred-russel-wallace", "john-jones-seryddwr", "isaac-roberts", "david-edward-hughes", "hugh-owen-thomas", "william-preece", "frances-hoggan", "robert-jones-surgeon", "ernest-jones", "thomas-lewis", "evan-james-williams", "edward-bowen", "donald-davies", "john-meurig-thomas", "tom-parry-jones", "brian-josephson", "martin-evans", "steve-jones"]],
   reads=["firsts.html", "story-firsts.html", "story-learning.html"],
   faq=["firsts"],
   ev=r"invent|discover|scien|equals sign|telescope|microphone|fuel cell|radar|medicine|Nobel|astronom|surgeon|physician|Nobel|breathalys|packet switching|natural selection|telegraph"),

 T("sport", "Sport", "Chwaraeon", "today", "dragons",
   "Rugby, football, boxing, and the champions of Wales.", "Rygbi, pêl-droed, bocsio, a phencampwyr Cymru.",
   ["Sport is where Wales sings loudest. Rugby became the national game in the industrial valleys, where miners, steelworkers, ministers and teachers played side by side. In 1905 Wales beat the All Blacks in Cardiff, and before that match the crowd sang Hen Wlad fy Nhadau: the first recorded time a national anthem was sung before an international sporting match.",
    "The golden era of the 1970s brought Gareth Edwards, Barry John, Phil Bennett and JPR Williams, and three Grand Slams; Wales won more in 2005, 2008, 2012 and 2019. In football Billy Meredith, John Charles, Ian Rush and Gareth Bale became legends, and Wales reached the semi-final of Euro 2016.",
    "Wales has had world champions in boxing from Jimmy Wilde to Joe Calzaghe, and Olympic and Paralympic champions such as Lynn Davies, Tanni Grey-Thompson, Nicole Cooke and Jade Jones. In 2018 Geraint Thomas became the first Welshman to win the Tour de France."],
   ["Mewn chwaraeon y mae Cymru’n canu uchaf. Daeth rygbi’n gêm genedlaethol yn y cymoedd diwydiannol, lle chwaraeai glowyr, gweithwyr dur, gweinidogion ac athrawon ochr yn ochr. Yn 1905 curodd Cymru’r Crysau Duon yng Nghaerdydd, a chyn y gêm honno canodd y dorf Hen Wlad fy Nhadau: y tro cyntaf a gofnodwyd i anthem genedlaethol gael ei chanu cyn gêm ryngwladol.",
    "Daeth oes aur y 1970au â Gareth Edwards, Barry John, Phil Bennett a JPR Williams, a thair Camp Lawn; enillodd Cymru ragor yn 2005, 2008, 2012 a 2019. Mewn pêl-droed daeth Billy Meredith, John Charles, Ian Rush a Gareth Bale yn arwyr, a chyrhaeddodd Cymru rownd gynderfynol Ewro 2016.",
    "Mae Cymru wedi cael pencampwyr byd mewn bocsio o Jimmy Wilde i Joe Calzaghe, a phencampwyr Olympaidd a Pharalympaidd fel Lynn Davies, Tanni Grey-Thompson, Nicole Cooke a Jade Jones. Yn 2018 daeth Geraint Thomas y Cymro cyntaf i ennill y Tour de France."],
   people=["billy-meredith", "freddie-welsh", "jimmy-wilde", "tommy-farr", "john-charles", "ray-reardon", "lynn-davies", "barry-john", "gareth-edwards", "phil-bennett", "jpr-williams", "ian-woosnam", "neville-southall", "ian-rush", "colin-jackson", "tanni-grey-thompson", "joe-calzaghe", "shane-williams", "nicole-cooke", "alun-wyn-jones", "geraint-thomas", "gareth-bale", "jess-fishlock", "jade-jones", "lauren-price"],
   reads=["event-wales-beat-the-all-blacks.html", "event-the-first-grand-slam.html", "person-gareth-edwards.html", "person-john-charles.html", "person-tommy-farr.html", "person-tanni-grey-thompson.html", "firsts.html"],
   faq=["rugby", "anthem"],
   docs=["anthem"],
   places=["stadiwm"],
   ev=r"rugby|Rugby|football|Football|Grand Slam|Olympic|Paralympic|World Cup|\bEuro\b|Tour de France|boxing|boxer|champion|cricket|snooker|golf", xev=r"Tinopolis"),
]

# More for the topic guides still under a three-minute read (Ifan, 18 November 2026: "all pages are meant to be at
# least a 3 minute read"): MORE[topic id] = dict(en, cy) in the rich-line format ("## heading", paragraphs with
# [[cite:key]]), shown after the guide's opening. The sources are ones already on the site (src/proper_*.py).
MORE = {}
MORE["science"] = dict(en=[
    "## How the inventions came about",
    "Robert Recorde of Tenby was teaching mathematics at Oxford by the age of twenty-one, and he wrote his books in English so that anyone could learn. His Whetstone of Witte of 1557 gave the world the equals sign, ‘a paire of paralleles’, and brought the plus and minus signs to English readers.[[cite:g26-ars-recorde,g68-ia-whetstone]]",
    "William Jones was born on a smallholding near Capel Coch on Anglesey and found his way from the charity school at Llanfechell to the coffee houses of London, where he taught mathematics. In his Synopsis Palmariorum Matheseos of 1706 he was the first to use π for the ratio of a circle’s circumference to its diameter, and he became vice-president of the Royal Society.[[cite:g61-guardian-pi,g61-mactutor-wjones]]",
    "William Grove of Swansea, a lawyer who helped found the Swansea Literary and Philosophical Society, turned to science on his honeymoon. In October 1842 he wrote to Michael Faraday about his gas voltaic battery, the first fuel cell.[[cite:g41-thomas-grove]] David Edward Hughes, who also invented the carbon microphone, walked up and down Great Portland Street in London in 1879 with a receiver at his ear, picking up signals sent through the air from his house.[[cite:g48-fahie-hughes]]",
    "When Alfred Russel Wallace of Usk sent Charles Darwin his essay on natural selection in 1858, Darwin wrote that he had never seen ‘a more striking coincidence’.[[cite:g32-darwin-2285]] A century later Donald Davies of Treorchy, who had worked with Alan Turing, thought of chopping messages into small ‘packets’ that find their own way and join up again at the end, and the network that became the internet was redesigned to use his idea.[[cite:g56-guardian-ddavies,g56-ihof-ddavies]]",
    "William Preece, born at Caernarfon in 1834, went to Michael Faraday’s lectures on electricity as a young man, and became the Post Office’s engineer-in-chief. He backed the young Guglielmo Marconi, and in May 1897 Marconi sent the first radio signal across open sea, between Lavernock Point and Flat Holm.[[cite:g21-graces-preece,g08-bbc-marconi]] The Royal Society still gives the Hughes Medal, first awarded in 1902, for great work in the field of energy, in memory of David Edward Hughes.[[cite:g33-rs-hughesmedal]]",
    "In 1967 the roadside breath test came in, and Tom Parry Jones set up Lion Laboratories in Cardiff. His portable electronic Alcolmeter, the size of a cigarette packet, gave police a more reliable test at the kerbside and won the Queen’s Award for Technological Achievement in 1980.[[cite:g57-tel-tpj]]",
], cy=[
    "## Sut y daeth y dyfeisiadau",
    "Roedd Robert Recorde o Ddinbych-y-pysgod yn dysgu mathemateg yn Rhydychen erbyn ei fod yn un ar hugain oed, ac ysgrifennodd ei lyfrau yn Saesneg fel y gallai unrhyw un ddysgu. Rhoddodd ei Whetstone of Witte yn 1557 yr arwydd hafal i’r byd, ‘pâr o linellau cyfochrog’, a chyflwyno’r arwyddion plws a minws i ddarllenwyr Saesneg.[[cite:g26-ars-recorde,g68-ia-whetstone]]",
    "Ganed William Jones ar dyddyn ger Capel Coch ym Môn, a chafodd ei ffordd o ysgol elusennol Llanfechell i dai coffi Llundain, lle bu’n dysgu mathemateg. Yn ei Synopsis Palmariorum Matheseos yn 1706 ef oedd y cyntaf i ddefnyddio π am gymhareb cylchedd cylch i’w ddiamedr, a daeth yn is-lywydd y Gymdeithas Frenhinol.[[cite:g61-guardian-pi,g61-mactutor-wjones]]",
    "Trodd William Grove o Abertawe, cyfreithiwr a helpodd i sefydlu Cymdeithas Lenyddol ac Athronyddol Abertawe, at wyddoniaeth ar ei fis mêl. Ym mis Hydref 1842 ysgrifennodd at Michael Faraday am ei fatri foltaidd nwy, y gell danwydd gyntaf.[[cite:g41-thomas-grove]] Cerddodd David Edward Hughes, a ddatblygodd feicroffon carbon cynnar hefyd, i fyny ac i lawr Great Portland Street yn Llundain yn 1879 â derbynnydd wrth ei glust, yn dal signalau a anfonwyd drwy’r awyr o’i dŷ.[[cite:g48-fahie-hughes]]",
    "Pan anfonodd Alfred Russel Wallace o Frynbuga ei draethawd ar ddetholiad naturiol at Charles Darwin yn 1858, ysgrifennodd Darwin na welodd erioed ‘gyd-ddigwyddiad mwy trawiadol’.[[cite:g32-darwin-2285]] Ganrif yn ddiweddarach meddyliodd Donald Davies o Dreorci, a fu’n gweithio gydag Alan Turing, am dorri negeseuon yn ‘becynnau’ bach sy’n canfod eu ffordd eu hunain ac yn ymuno eto ar y diwedd, ac ailgynlluniwyd y rhwydwaith a ddaeth yn rhyngrwyd i ddefnyddio ei syniad.[[cite:g56-guardian-ddavies,g56-ihof-ddavies]]",
    "Aeth William Preece, a aned yng Nghaernarfon yn 1834, i ddarlithoedd Michael Faraday ar drydan yn ŵr ifanc, a daeth yn brif beiriannydd Swyddfa’r Post. Cefnogodd y Guglielmo Marconi ifanc, ac ym mis Mai 1897 anfonodd Marconi y signal radio cyntaf ar draws y môr agored, rhwng Trwyn Larnog ac Ynys Echni.[[cite:g21-graces-preece,g08-bbc-marconi]] Mae’r Gymdeithas Frenhinol yn dal i roi Medal Hughes, a ddyfarnwyd gyntaf yn 1902, am waith mawr ym maes ynni, er cof am David Edward Hughes.[[cite:g33-rs-hughesmedal]]",
    "Yn 1967 daeth y prawf anadl ar ochr y ffordd i rym, a sefydlodd Tom Parry Jones Lion Laboratories yng Nghaerdydd. Rhoddodd ei Alcolmeter electronig cludadwy, maint paced sigaréts, brawf mwy dibynadwy i’r heddlu ar ymyl y ffordd, ac enillodd Wobr y Frenhines am Gyflawniad Technolegol yn 1980.[[cite:g57-tel-tpj]]",
])
from ref_topics_gsd import MORE_GSD as _MORE_GSD  # noqa: E402  five-minute top-ups, 25 Nov 2026 (src/ref_topics_gsd.py)
for _k, _v in _MORE_GSD.items():
    MORE[_k] = dict(en=list(MORE.get(_k, {}).get("en", [])) + _v["en"], cy=list(MORE.get(_k, {}).get("cy", [])) + _v["cy"])
# Ten-minute top-ups of topic guides (28 Nov 2026): each src/ref_topics_ten*.py holds MORE_TEN[topic id] = dict(en, cy)
import glob as _glob, importlib as _il, os as _os  # noqa: E402,E401
for _f in sorted(_glob.glob(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "ref_topics_ten*.py"))):
    for _k, _v in _il.import_module(_os.path.basename(_f)[:-3]).MORE_TEN.items():
        MORE[_k] = dict(en=list(MORE.get(_k, {}).get("en", [])) + _v["en"], cy=list(MORE.get(_k, {}).get("cy", [])) + _v["cy"])
