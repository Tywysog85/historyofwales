"""Five-minute top-ups, batch b30a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


# ================================================================ events: Asser
ADD["event:Asser writes Alfred’s life"] = dict(
    en=[
        "## What Asser Saw of Wales",
        "Asser wrote for an English king, but he never forgot the land he came from, and his book is one of the best windows "
        "on the Wales of his day. Looking back on Alfred’s family, he tells how in 853 Burgred, king of the Mercians, "
        "begged Æthelwulf, Alfred’s father, to help him bring under his sway the people of Mid-Wales, who dwelt between Mercia "
        "and the western sea and who were struggling against him beyond measure. Æthelwulf moved his army and marched with "
        "Burgred against Wales.[[cite:b3b-asser-7]]",
        "He also tells of Offa, a valiant king of Mercia dreaded by all his neighbours, ‘and it was he who had the great dike "
        "made from sea to sea between Wales and Mercia’. His editor, Cook, notes that the dyke ran from the mouth of the Dee to "
        "that of the Severn.[[cite:b3b-asser-14]]",
        "## The Kings Who Turned to Alfred",
        "Those troubled borders explain the most important Welsh passage in the Life. Asser names one by one the kings who "
        "sought Alfred’s lordship. King Hyfaidd of Dyfed, pressed by the six sons of Rhodri, had submitted to him with all the "
        "people of his land. Hywel ap Rhys, king of Glywysing, and Brochwel and Ffernfael, sons of Meurig, kings of Gwent, "
        "were driven by the tyranny of Ealdorman Æthelred and the Mercians, and came of their own accord to seek protection "
        "against their enemies. Elise ap Tewdwr, king of Brycheiniog, came too, and at last Anarawd ap Rhodri left his "
        "friendship with the Northumbrians, which had brought him no good, and came into Alfred’s presence with his "
        "brothers.[[cite:b3b-asser-80]]",
        "These were real men whose names live on in other records. Hywel ap Rhys appears in the charters of the Book of "
        "Llandaf, one of which names his wife Lleucu, his sons Owain and Arthfael and his daughters Ermithridd and "
        "Nest.[[cite:b3b-wcd-hywelrhys]] A stone cross at Llanilltud Fawr still carries the words that Hywel had carved there "
        "for the soul of his father Rhys.[[cite:s3-wcd-hywel]]",
        "## Mynyw, a House of Learning",
        "Asser could serve Alfred so well because he came from one of the great schools of the west. Coflein, the national "
        "record of Wales, notes that St Davids was a monastery from at least the seventh century, that Latin annals were "
        "written there from the eighth, and that Alfred’s call to Asser shows how important St Davids was as a place of "
        "learning.[[cite:lp-stdavids-coflein]]",
        "The Welsh chronicle remembered him with pride. Brut y Tywysogion records the death of ‘Asser, archbishop of the isle "
        "of Britain’, a little after the fight at Dineirth, when Mynyw was laid waste.[[cite:b3c-brut-dinmeir]] So the scholar "
        "who had taught a king to read was honoured at home in words fit for the highest churchman in the island, and his "
        "Life of Alfred stands as a lasting witness to the learning of Mynyw.",
    ],
    cy=[
        "## Yr hyn a welodd Asser o Gymru",
        "Ysgrifennodd Asser i frenin o Sais, ond nid anghofiodd y wlad y daeth ohoni, ac mae ei lyfr yn un o’r ffenestri gorau ar "
        "Gymru ei ddydd. Wrth edrych yn ôl ar deulu Alffred, mae’n adrodd sut yr erfyniodd Burgred, brenin y "
        "Mersiaid, yn 853 ar Æthelwulf, tad Alffred, i’w helpu i ddarostwng pobl canolbarth Cymru, a drigai rhwng Mersia a’r môr "
        "gorllewinol ac a oedd yn ymladd yn ei erbyn y tu hwnt i bob mesur. Symudodd Æthelwulf ei fyddin a gorymdeithio gyda "
        "Burgred yn erbyn Cymru.[[cite:b3b-asser-7]]",
        "Mae hefyd yn sôn am Offa, brenin dewr ar Fersia yr oedd ei holl gymdogion yn ei ofni, ‘ac ef a barodd wneud y clawdd "
        "mawr o fôr i fôr rhwng Cymru a Mersia’. Mae Cook, ei olygydd, yn nodi i’r clawdd redeg o aber afon Dyfrdwy i aber "
        "Hafren.[[cite:b3b-asser-14]]",
        "## Y brenhinoedd a drodd at Alffred",
        "Mae’r ffiniau cythryblus hynny’n egluro’r darn Cymreig pwysicaf yn y Buchedd. Mae Asser yn enwi fesul un y brenhinoedd "
        "a geisiodd arglwyddiaeth Alffred. Roedd y Brenin Hyfaidd o Ddyfed, dan bwysau chwe mab Rhodri, wedi ymostwng iddo gyda "
        "holl bobl ei wlad. Gyrrwyd Hywel ap Rhys, brenin Glywysing, a Brochwel a Ffernfael, meibion Meurig, brenhinoedd Gwent, "
        "gan ormes yr Ealdorman Æthelred a’r Mersiaid, a daethant o’u gwirfodd i geisio nawdd rhag eu gelynion. Daeth Elise ap "
        "Tewdwr, brenin Brycheiniog, hefyd, ac yn y diwedd gadawodd Anarawd ap Rhodri ei gyfeillgarwch â’r Northumbriaid, na "
        "ddaeth ag unrhyw les iddo, a dod gerbron Alffred gyda’i frodyr.[[cite:b3b-asser-80]]",
        "Gwŷr go iawn oedd y rhain, ac mae eu henwau’n fyw mewn cofnodion eraill. Mae Hywel ap Rhys yn ymddangos yn siarteri "
        "Llyfr Llandaf, ac mae un ohonynt yn enwi ei wraig Lleucu, ei feibion Owain ac Arthfael a’i ferched Ermithridd a "
        "Nest.[[cite:b3b-wcd-hywelrhys]] Mae croes garreg yn Llanilltud Fawr yn dal i ddwyn y geiriau a barodd Hywel eu cerfio "
        "yno er enaid ei dad Rhys.[[cite:s3-wcd-hywel]]",
        "## Mynyw, tŷ dysg",
        "Gallai Asser wasanaethu Alffred mor dda am iddo ddod o un o ysgolion mawr y gorllewin. Mae Coflein, cofnod cenedlaethol "
        "Cymru, yn nodi bod Tyddewi’n fynachlog o’r seithfed ganrif o leiaf, bod cronicl Lladin yn cael ei ysgrifennu yno o’r "
        "wythfed ganrif, a bod galwad Alffred ar Asser yn dangos pa mor bwysig oedd Tyddewi fel canolfan dysg.[[cite:lp-stdavids-coflein]]",
        "Cofiodd y cronicl Cymraeg amdano gyda balchder. Mae Brut y Tywysogion yn cofnodi marwolaeth ‘Asser, archesgob ynys "
        "Prydain’, ychydig wedi’r ymladd yn Nineirth, pan ddiffeithiwyd Mynyw.[[cite:b3c-brut-dinmeir]] Felly anrhydeddwyd yr "
        "ysgolhaig a ddysgodd frenin i ddarllen yn ei wlad ei hun â geiriau a weddai i’r eglwyswr uchaf yn yr ynys, ac mae ei "
        "Fuchedd Alffred yn dyst parhaol i ddysg Mynyw.",
    ],
)

# ================================================================ places: Llanthony
ADD["place:llanthony"] = dict(
    en=[
        "## A Valley of Saints Before the Canons",
        "Gerald’s cloister of mountains was holy ground long before the canons came, and the Vale of Ewyas belongs to the "
        "oldest Christian story of Wales. The monasteries of Dyfrig, the great bishop of the south-east, and of his disciples "
        "lay in Ewyas and Erging.[[cite:g62-lbs-dyfrig]] Beuno, who studied at Caerwent, was given land in Ewyas by Ynyr Gwent, "
        "the place now called Llanfeuno near Longtown.[[cite:f24c-lbs1-beuno]]",
        "Gerald also explains the name with care. The stream is the Hodni, and the place was first called Lanhodeni, but its "
        "true Cymraeg (Welsh) name, he says, is Nanthodeni, for nant means a running stream, and the people of the valley still "
        "called it Landewi Nanthodeni, the church of St David upon the Hodni. The English, he adds, corruptly called it "
        "Lanthoni. He writes of frequent rains, strong winds and winter clouds, yet of air so healthy that canons worn out at "
        "the daughter house near Gloucester came home to their mother and soon grew well again. From the cloister they could "
        "see the mountain tops touching the sky and herds of wild deer feeding on them, and the sun did not rise above the "
        "heights until about the hour of prime.[[cite:f15b-gerald-nanthodeni]]",
        "## The Lands of the Priory",
        "Those mountains became a great estate. When the priory was founded, Hugh de Lacy granted it a number of manors in "
        "the lordship of Ewyas and beyond, the largest of them Cwmyoy, and at their height in 1135 the canons numbered about "
        "forty.[[cite:g82-ewyaslacy-llanthony]] Walter de Lacy, son of a later Hugh de Lacy, gave them ‘all the valley in which the said church is situated’, "
        "so that from an early date the priory held some 20,000 acres around it, and it held lands in County Meath in Ireland "
        "as well. Its own chronicler praised the ‘very fruitful pastures… and rich meadows for feeding cattle’. The priory sent "
        "cheese to the royal household, and in the sixteenth century it still paid 20 pounds of beeswax a year to St Davids "
        "Cathedral, a link with the house of Dewi whose chapel had stood here first. Within its partly walled precinct were "
        "gardens and orchards of 12 acres, three fishponds, a dovecote and a great barn, and the main gatehouse still stands "
        "as a barn today.[[cite:t3e-ewyas-llanthony]]",
        "During the rising of 1402 to 1406 the priory was held by followers of Owain Glyndŵr. In 1481 it became a cell of "
        "Llanthony Secunda, and after the Dissolution in 1538 it passed to Sir Nicholas Arnold.[[cite:t3e-ewyas-llanthony]]",
        "## Poets, Painters and a Proposal",
        "When the canons had gone, the ruins drew a new kind of pilgrim. Turner’s painting of 1794, with its cloud, rain and "
        "rushing water, showed the grandeur of the place, and Llanthony later inspired the poet Walter Savage Landor and the "
        "writer Bruce Chatwin.[[cite:fin2-db-llanthony]] John Sell Cotman painted Llanthony Abbey too, in 1801, and the Tate "
        "keeps both men’s pictures.[[cite:g78-tate-llanthony]] Landor planted trees and avenues and began a mansion at Siarpal "
        "that was never finished, writing to Southey in 1812 that from over the Hatterrall rocks he could see his trees and "
        "hear his flocks.[[cite:t3e-ewyas-llanthony]]",
        "In June 1941 the poet Alun Lewis, of Cwmaman, asked Gweno Ellis to marry him at Llanthony Abbey, and they were "
        "married in Gloucester that July.[[cite:f27b-cvhs-gweno]] So the church that began as the humble chapel of Dewi by the "
        "Hodni has gathered the hopes of hermits, canons, painters and poets across nine centuries.",
    ],
    cy=[
        "## Cwm y saint cyn y canoniaid",
        "Roedd clas mynyddoedd Gerallt yn dir sanctaidd ymhell cyn i’r canoniaid ddod, ac mae Dyffryn Ewias yn perthyn i "
        "hanes Cristnogol hynaf Cymru. Yn Ewias ac Erging yr oedd mynachlogydd Dyfrig, esgob mawr y de-ddwyrain, a rhai ei "
        "ddisgyblion.[[cite:g62-lbs-dyfrig]] Rhoddodd Ynyr Gwent dir yn Ewias i Beuno, a fu’n astudio yng Nghaer-went, sef y lle "
        "a elwir heddiw’n Llanfeuno ger Longtown.[[cite:f24c-lbs1-beuno]]",
        "Mae Gerallt hefyd yn egluro’r enw’n ofalus. Hodni yw’r nant, a Lanhodeni oedd enw cyntaf y lle, ond ei wir enw Cymraeg, "
        "meddai, yw Nanthodeni, gan fod nant yn golygu ffrwd redegog, a phobl y cwm yn dal i’w alw’n Landewi Nanthodeni, eglwys "
        "Dewi Sant ar yr Hodni. Mae’r Saeson, meddai, yn ei lygru’n Lanthoni. Mae’n sôn am law mynych, gwyntoedd cryfion a "
        "chymylau’r gaeaf, ac eto am awyr mor iach nes i ganoniaid a flinodd yn y tŷ merch ger Caerloyw ddod adref at eu mam a "
        "gwella’n fuan. O’r clas gallent weld copaon y mynyddoedd yn cyffwrdd â’r awyr a gyrroedd o geirw gwyllt yn pori "
        "arnynt, ac ni chodai’r haul uwch y llethrau tan tua awr y brif.[[cite:f15b-gerald-nanthodeni]]",
        "## Tiroedd y priordy",
        "Daeth y mynyddoedd hynny’n stad fawr. Pan sefydlwyd y priordy, rhoddodd Hugh de Lacy nifer o faenorau iddo yn "
        "arglwyddiaeth Ewias a thu hwnt, Cwm-iou y mwyaf ohonynt, ac ar eu hanterth yn 1135 roedd tua deugain o "
        "ganoniaid.[[cite:g82-ewyaslacy-llanthony]] Rhoddodd Walter de Lacy, mab i Hugh de Lacy arall o gyfnod diweddarach, iddynt ‘yr holl ddyffryn y saif yr eglwys honno "
        "ynddo’, fel bod y priordy o’r dechrau’n dal tua 20,000 erw o’i amgylch, ac roedd ganddo diroedd yn Swydd Meath yn "
        "Iwerddon hefyd. Canmolodd ei groniclydd ei hun y ‘porfeydd ffrwythlon iawn… a dolydd breision i borthi gwartheg’. "
        "Anfonai’r priordy gaws i’r llys brenhinol, ac yn yr unfed ganrif ar bymtheg roedd yn dal i dalu 20 pwys o gŵyr gwenyn "
        "bob blwyddyn i Eglwys Gadeiriol Tyddewi, cyswllt â thŷ Dewi y safodd ei gapel yma gyntaf. O fewn ei gylch, a oedd yn "
        "rhannol furiog, roedd gerddi a pherllannau o 12 erw, tri phwll pysgod, colomendy ac ysgubor fawr, ac mae’r prif borthdy "
        "yn dal i sefyll fel ysgubor heddiw.[[cite:t3e-ewyas-llanthony]]",
        "Yn ystod gwrthryfel 1402 i 1406 daliwyd y priordy gan ddilynwyr Owain Glyndŵr. Yn 1481 daeth yn gell i Lanthony "
        "Secunda, ac wedi’r Diddymu yn 1538 aeth i ddwylo Syr Nicholas Arnold.[[cite:t3e-ewyas-llanthony]]",
        "## Beirdd, arlunwyr a chais priodas",
        "Wedi i’r canoniaid fynd, denodd yr adfeilion bererinion o fath newydd. Dangosodd llun Turner o 1794, gyda’i gymylau, "
        "ei law a’i ddŵr rhuthrog, fawredd y lle, ac ysbrydolodd Llanddewi Nant Hodni y bardd Walter Savage Landor a’r awdur "
        "Bruce Chatwin yn ddiweddarach.[[cite:fin2-db-llanthony]] Peintiodd John Sell Cotman Abaty Llanddewi Nant Hodni hefyd, "
        "yn 1801, ac mae’r Tate yn cadw lluniau’r ddau.[[cite:g78-tate-llanthony]] Plannodd Landor goed a rhodfeydd a dechrau "
        "plasty yn Siarpal na orffennwyd mohono, gan ysgrifennu at Southey yn 1812 y gallai weld ei goed a chlywed ei braidd "
        "dros greigiau’r Hatterrall.[[cite:t3e-ewyas-llanthony]]",
        "Ym Mehefin 1941 gofynnodd y bardd Alun Lewis, o Gwmaman, i Gweno Ellis ei briodi yn Abaty Llanddewi Nant Hodni, a "
        "phriodwyd hwy yng Nghaerloyw y mis Gorffennaf hwnnw.[[cite:f27b-cvhs-gweno]] Felly mae’r eglwys a ddechreuodd yn gapel "
        "syml Dewi ar lan yr Hodni wedi casglu gobeithion meudwyon, canoniaid, arlunwyr a beirdd ar draws naw canrif.",
    ],
)

# ================================================================ people: Buddug
ADD["person:buddug"] = dict(
    en=[
        "## Why the Legions Were in Wales",
        "Buddug’s chance came because the strength of Rome had been drawn into Wales, and the story of her rising cannot be "
        "told without the hills of the west. Tacitus says that the governor Aulus Didius had done no more than hold the "
        "ground already won, and that his successor Veranius, after harrying the Silures in a few raids of no great account, "
        "died before he could carry the war further.[[cite:b3a-tac14-veranius]] J. E. Lloyd adds that Didius had given up "
        "trying to subdue the Silures, and that Suetonius Paulinus, coming after Veranius, left them alone for a time and "
        "turned north.[[cite:f28a-lloyd-didius]]",
        "So Paulinus prepared to attack Môn, which had a large people of its own and was a haven for refugees. The translator "
        "of Tacitus notes that his headquarters must have been at Chester, the fortress of Deva.[[cite:b3a-tac14-veranius]] "
        "Lloyd tells how he built flat-bottomed boats for the legionaries while the cavalry swam their horses across, and "
        "it was at that very moment that news came of the rising of the Iceni.[[cite:g43-lloyd-mona]]",
        "## The Lesson Rome Learnt",
        "Her rising changed the way Rome ruled. Among the young officers who lived through that year was Agricola, who served "
        "as a military tribune in the special confidence of Paulinus. Lloyd thought that the moderation and justice of his "
        "later rule as governor may have owed a good deal to what he saw then of ‘the fatal effects of rapine and "
        "oppression’.[[cite:f23c-lloyd1-agricola]] The cruelty done to the queen and her daughters had cost Rome three cities.",
        "## Remembered by the Historians of Wales",
        "The scholars of Wales never let her name fall. In 1585 David Powel, writing at the wish of Sir Henry Sidney, set out "
        "the Roman part of the British history and showed that it was confirmed by the best writers, naming Boudica among those "
        "known from Tacitus, Dio and Gildas.[[cite:dp-1585]] John Lewis, in his History of Great-Britain, printed in 1729, "
        "praised the noble British kings Caradog, Venutius and Prasutagus, and ‘the most manly and famous war like Quene, "
        "Voadina’, for their deeds done ‘to the great Honor of the Britains, and their immortal Fame’.[[cite:jl-caradog]]",
        "Lloyd noted that of all the forms of her name Boudica is most favoured, and that its root, boudi, victory, lives on in "
        "the Cymraeg words budd and buddugol.[[cite:g43-lloyd-mona]] Even Henry Rowlands of Môn, in his Mona Antiqua "
        "Restaurata of 1723, saw why Paulinus came west: he could not hold down the bold Ordovices while their island, ‘the "
        "very Fountain of their Life and Courage, remain’d untouch’d’.[[cite:hr-mona]]",
        "## A Name for Brave Women",
        "Her name became the measure of courage for later Welsh heroines. Cadw notes that some call Gwenllian, who led an army "
        "against Maurice de Londres near Cydweli in the twelfth century, the Welsh Boudicca.[[cite:g04-cadw-kidwelly-more]] "
        "Gwenllian fought for Deheubarth as Buddug had fought for the Iceni, and the Cymry remember both as women of the old "
        "British line who stood up for their people.",
    ],
    cy=[
        "## Pam roedd y llengoedd yng Nghymru",
        "Daeth cyfle Buddug am fod nerth Rhufain wedi’i dynnu i mewn i Gymru, ac ni ellir adrodd hanes ei gwrthryfel heb fryniau’r "
        "gorllewin. Dywed Tacitus nad oedd y llywodraethwr Aulus Didius wedi gwneud dim mwy na dal y tir a enillwyd eisoes, "
        "a bod ei olynydd Veranius, wedi aflonyddu ar y Silwriaid mewn ychydig gyrchoedd dibwys, wedi marw cyn y gallai ddwyn y "
        "rhyfel ymhellach.[[cite:b3a-tac14-veranius]] Ychwanega J. E. Lloyd fod Didius wedi rhoi’r gorau i geisio darostwng y "
        "Silwriaid, ac i Suetonius Paulinus, a ddaeth ar ôl Veranius, eu gadael yn llonydd am gyfnod a throi tua’r "
        "gogledd.[[cite:f28a-lloyd-didius]]",
        "Felly paratôdd Paulinus i ymosod ar Fôn, a oedd â phoblogaeth fawr ei hun ac a oedd yn hafan i ffoaduriaid. Mae "
        "cyfieithydd Tacitus yn nodi bod ei bencadlys yn rhaid ei fod yng Nghaer, caer Deva.[[cite:b3a-tac14-veranius]] Mae Lloyd "
        "yn adrodd sut yr adeiladodd gychod gwaelod gwastad i’r llengfilwyr tra nofiai’r marchoglu eu meirch ar draws, ac ar yr "
        "union adeg honno y daeth y newydd am wrthryfel yr Iceni.[[cite:g43-lloyd-mona]]",
        "## Y wers a ddysgodd Rhufain",
        "Newidiodd ei gwrthryfel y ffordd y llywodraethai Rhufain. Ymhlith y swyddogion ifainc a fu fyw drwy’r flwyddyn honno "
        "roedd Agricola, a wasanaethai fel tribiwn milwrol yn ymddiriedaeth arbennig Paulinus. Credai Lloyd y gallai cymedroldeb "
        "a chyfiawnder ei lywodraeth ddiweddarach fel llywodraethwr fod yn ddyledus i raddau helaeth i’r hyn a welodd bryd hynny "
        "o ‘effeithiau angheuol ysbeilio a gormes’.[[cite:f23c-lloyd1-agricola]] Roedd y creulondeb a wnaed i’r frenhines a’i "
        "merched wedi costio tair dinas i Rufain.",
        "## Ei chofio gan haneswyr Cymru",
        "Ni adawodd ysgolheigion Cymru i’w henw fynd yn angof. Yn 1585 aeth David Powel, ar gais Syr Henry Sidney, ati i osod "
        "allan ran Rufeinig hanes y Brythoniaid a dangos ei bod wedi’i chadarnhau gan yr awduron gorau, gan enwi Buddug ymhlith y "
        "rhai sy’n hysbys o Tacitus, Dio a Gildas.[[cite:dp-1585]] Canmolodd John Lewis, yn ei History of Great-Britain a "
        "argraffwyd yn 1729, frenhinoedd bonheddig y Brythoniaid, Caradog, Venutius a Prasutagus, a ‘the most manly and famous "
        "war like Quene, Voadina’, am eu gweithredoedd a wnaed ‘to the great Honor of the Britains, and their immortal "
        "Fame’.[[cite:jl-caradog]]",
        "Nododd Lloyd mai Boudica yw’r ffurf a ffefrir ar ei henw, a bod ei wreiddyn, boudi, buddugoliaeth, yn fyw yn y geiriau "
        "Cymraeg budd a buddugol.[[cite:g43-lloyd-mona]] Gwelodd hyd yn oed Henry Rowlands o Fôn, yn ei Mona Antiqua "
        "Restaurata yn 1723, pam y daeth Paulinus tua’r gorllewin: ni allai ddal yr Ordoficiaid dewr i lawr tra oedd eu hynys, "
        "‘the very Fountain of their Life and Courage’, heb ei chyffwrdd.[[cite:hr-mona]]",
        "## Enw i wragedd dewr",
        "Daeth ei henw’n fesur dewrder i arwresau Cymreig diweddarach. Mae Cadw yn nodi bod rhai’n galw Gwenllian, a arweiniodd "
        "fyddin yn erbyn Maurice de Londres ger Cydweli yn y ddeuddegfed ganrif, yn Fuddug Cymru.[[cite:g04-cadw-kidwelly-more]] "
        "Ymladdodd Gwenllian dros Ddeheubarth fel yr ymladdodd Buddug dros yr Iceni, ac mae’r Cymry’n cofio’r ddwy fel gwragedd "
        "o’r hen linach Frythonig a safodd dros eu pobl.",
    ],
)

# ================================================================ events: Llyn Cerrig Bach
ADD["event:Offerings at Llyn Cerrig Bach"] = dict(
    en=[
        "## The Groundsman and the Chain",
        "The quiet lake by the airfield kept its secret for two thousand years, and it was given up by a working man of Môn. "
        "William Owen Roberts was head groundsman at RAF Valley during the war, and when the runways were extended he had the "
        "boggy ground dredged for peat. One day a lorry stuck fast in the mud, and he used an old chain he had found to pull it "
        "free, two or three times in a day. The engineer of the Ministry sent a drawing of the chain to the National Museum, "
        "and Cyril Fox saw at once that it was a gang chain some 2,000 years old. The search that followed brought up about "
        "150 objects. His daughter later shared the story.[[cite:fin2-dp-cerrigbach]]",
        "The airfield itself was new. A German photograph of 1940 shows the base on the dunes of Tywyn Trewan, called for a "
        "short time RAF Rhosneigr. It played a key part in the Battle of the Atlantic, when some 500 airmen from Britain, "
        "Czechoslovakia, Poland, Australia and Belgium flew from it over the Irish Sea, and later it received great American "
        "bombers such as the B-17 Flying Fortress. Beside the lake runs Robert Stephenson’s railway of 1848.[[cite:t3d-past-valley]] "
        "So the gifts of the Britons came to light among the machines of a world war.",
        "## The Island Around the Lake",
        "Those who brought the offerings lived in a busy, well-peopled island. On Holyhead Mountain, a few miles away, "
        "Coflein records a settlement of round buildings that may once have numbered at least fifty, with walled yards and "
        "wide terraces; radiocarbon dates show people living there from the middle of the first millennium BC.[[cite:lp-tymawr-coflein]] "
        "Cadw describes it as a sizeable farming settlement used for many generations.[[cite:g72-cadw-holyheadvillage]] Above it, "
        "on the summit, the great stone wall of Caer y Tŵr crowns the mountain, in places 4.3 metres wide at the base and up "
        "to 3.3 metres high.[[cite:lp-caerytwr-coflein]] Môn was a land of farms and strongholds, and its holy lake lay among "
        "them.",
        "## Gold from Across Britain",
        "Môn drew rich things from far away, and a newer find shows it again. Between 2021 and 2022 fifteen gold staters of the "
        "Iron Age were found at Llangoed, in the east of the island, and in 2023 they were declared treasure, the first hoard "
        "of such coins ever found in Wales. They had been struck between about 60 and 20 BC by the Corieltavi, at mints in "
        "what is now Lincolnshire. The peoples of Wales did not make coins and seldom used them, so Amgueddfa Cymru suggests "
        "that these may have been gifts or offerings, and it links them with the druids, with Llyn Cerrig Bach and with the "
        "copper of Parys Mountain and the Great Orme.[[cite:cn-mw-llangoed]]",
        "Gold from the east, swords and chariots, cauldrons and chains: all of it tells the same story as the lake. Môn was "
        "a holy island to which the Britons brought their best, and when Sir Cyril Fox, the museum’s Director from 1926 to "
        "1948,[[cite:g31-nmw-fox]] laid out the finds of Llyn Cerrig Bach, he gave the people of the island their place at the "
        "heart of Iron Age Britain.",
    ],
    cy=[
        "## Y ceidwad tir a’r gadwyn",
        "Cadwodd y llyn tawel ger y maes awyr ei gyfrinach am ddwy fil o flynyddoedd, a gweithiwr o Fôn a’i datgelodd. William "
        "Owen Roberts oedd prif geidwad tir RAF y Fali yn ystod y rhyfel, a phan estynnwyd y rhedfeydd parodd garthu mawn o’r tir "
        "corsiog. Un diwrnod aeth lori’n sownd yn y llaid, a defnyddiodd hen gadwyn a gafodd i’w thynnu’n rhydd, ddwy neu dair "
        "gwaith mewn diwrnod. Anfonodd peiriannydd y Weinyddiaeth lun o’r gadwyn i’r Amgueddfa Genedlaethol, a gwelodd Cyril Fox "
        "ar unwaith mai cadwyn gaethion oedd hi, tua 2,000 o flynyddoedd oed. Daeth y chwilio a ddilynodd â thua 150 o wrthrychau i’r "
        "golwg. Yn ddiweddarach adroddodd ei ferch yr hanes.[[cite:fin2-dp-cerrigbach]]",
        "Roedd y maes awyr ei hun yn newydd. Mae llun Almaenig o 1940 yn dangos y gwersyll ar dwyni Tywyn Trewan, a elwid am "
        "gyfnod byr yn RAF Rhosneigr. Bu ganddo ran allweddol ym Mrwydr yr Iwerydd, pan hedfanai tua 500 o awyrenwyr o Brydain, "
        "Tsiecoslofacia, Gwlad Pwyl, Awstralia a Gwlad Belg ohono dros Fôr Iwerddon, ac yn ddiweddarach derbyniodd awyrennau "
        "bomio mawr America megis y B-17 Flying Fortress. Wrth ymyl y llyn rhed rheilffordd Robert Stephenson o 1848.[[cite:t3d-past-valley]] "
        "Felly daeth rhoddion y Brythoniaid i’r golwg ymhlith peiriannau rhyfel byd.",
        "## Yr ynys o amgylch y llyn",
        "Roedd y rhai a ddaeth â’r offrymau’n byw mewn ynys brysur, boblog. Ar Fynydd Caergybi, ychydig filltiroedd "
        "i ffwrdd, mae Coflein yn cofnodi anheddiad o adeiladau crwn a allai fod wedi cyfrif o leiaf hanner cant ar un adeg, "
        "gydag iardiau muriog a therasau llydan; mae dyddiadau radiocarbon yn dangos pobl yn byw yno o ganol y mileniwm cyntaf "
        "CC.[[cite:lp-tymawr-coflein]] Mae Cadw yn ei ddisgrifio fel anheddiad ffermio sylweddol a ddefnyddiwyd am lawer "
        "cenhedlaeth.[[cite:g72-cadw-holyheadvillage]] Uwch ei ben, ar y copa, mae mur cerrig mawr Caer y Tŵr yn coroni’r mynydd, "
        "mewn mannau’n 4.3 metr o led ar ei waelod a hyd at 3.3 metr o uchder.[[cite:lp-caerytwr-coflein]] Gwlad o ffermydd a "
        "chaerau oedd Môn, a’i llyn sanctaidd yn gorwedd yn eu plith.",
        "## Aur o bob cwr o Brydain",
        "Denai Môn bethau cyfoethog o bell, ac mae darganfyddiad mwy diweddar yn dangos hynny eto. Rhwng 2021 a 2022 cafwyd "
        "pymtheg stater aur o Oes yr Haearn yn Llangoed, yn nwyrain yr ynys, ac yn 2023 fe’u cyhoeddwyd yn drysor, y celc cyntaf "
        "o ddarnau arian o’r fath a gafwyd erioed yng Nghymru. Fe’u bathwyd rhwng tua 60 ac 20 CC gan y Corieltavi, mewn bathdai "
        "yn yr hyn sydd heddiw’n Swydd Lincoln. Ni wnâi pobloedd Cymru ddarnau arian ac anaml y defnyddient hwy, felly mae "
        "Amgueddfa Cymru’n awgrymu mai rhoddion neu offrymau oeddent, ac mae’n eu cysylltu â’r derwyddon, â Llyn Cerrig Bach ac "
        "â chopr Mynydd Parys a’r Gogarth.[[cite:cn-mw-llangoed]]",
        "Aur o’r dwyrain, cleddyfau a cherbydau, crochanau a chadwyni: mae’r cyfan yn adrodd yr un hanes â’r llyn. Ynys sanctaidd "
        "oedd Môn, y dygai’r Brythoniaid eu gorau iddi, a phan osododd Syr Cyril Fox, Cyfarwyddwr yr amgueddfa o 1926 i "
        "1948,[[cite:g31-nmw-fox]] ddarganfyddiadau Llyn Cerrig Bach allan, rhoddodd i bobl yr ynys eu lle yng nghalon Prydain "
        "Oes yr Haearn.",
    ],
)

# ================================================================ people: Gronw Pebr
ADD["person:gronw-pebr"] = dict(
    en=[
        "## Mur Castell, the Court Above the Valley",
        "Gronw’s whole story turns on one court and one river, and both can still be found on the map of Meirionnydd. Math "
        "had given Lleu the cantref of Dunoding, with his court at Mur Castell in Ardudwy.[[cite:lg3-wcd-lleu]] J. E. Lloyd "
        "showed that this was the Roman fort near Trawsfynydd, known in the Middle Ages as Mur y Castell and now called "
        "Castell Tomen y Mur. Its roads to north and south both bear the old name of Sarn Helen, Helen’s Causeway, the northern "
        "one running over the hills between Dolwyddelan and Ffestiniog.[[cite:g25-lloyd1-tomen]]",
        "The fort was already old when the Fourth Branch was written. It was probably built by the governor Agricola in about "
        "AD 78, rebuilt with a stone wall in about AD 120 under Hadrian, and given up in about AD 140, never to be held "
        "again.[[cite:g73-rb-tomenymur]] Yet its name lived on as a place of power. When William Rufus came against Gwynedd, the "
        "History of Gruffudd ap Cynan says, he pitched his tents first at Mur Castell, before Gruffudd’s men drove him back "
        "through the mountains with nothing gained.[[cite:b3e-hgc-9]]",
        "## A Hunt That Echoes the First Branch",
        "The hunt that brings Gronw to the gate of Mur Castell is no chance scene. In the notes to his translation of the "
        "Fourth Branch, Will Parker points out that the stag hunt of Gronw Pebyr, lord of Penllyn, has close parallels with "
        "the opening of the First Branch, where Pwyll’s hunt leads him to Arawn. Jeffrey Gantz was the first to bring those "
        "likenesses to light, in a study of the shape of the Four Branches.[[cite:g11-parker-math]] So the lord of Penllyn "
        "rides into his story along a path that the first lord of Dyfed had taken before him.",
        "## The Lake of the Maidens",
        "The Cynfal kept more than Gronw’s stone. When Gwydion came into the lands of Gronw, Blodeuwedd fled with her maidens "
        "through the river Cynfal towards the mountain, and they fell into a lake. P. C. Bartrum notes that this is supposed "
        "to be Llyn y Morynion, the Lake of the Maidens, near Ffestiniog, at the head of the Cynfal.[[cite:g69-wcd-blodeuedd]] "
        "The names of the story are written across the hills between the lake, the river and the old Roman fort.",
        "Later the same valley bred poets of its own. Huw Llwyd o Gynfal, soldier and bard, lived at Cynfal Fawr in the parish "
        "of Maentwrog and wrote in both the free and the strict metres.[[cite:g27-dwb-huwllwyd]] Morgan Llwyd, author of the "
        "classic Llyfr y Tri Aderyn, was born at Cynfal too.[[cite:pt-mllwyd-dwb]] In the twentieth century Saunders Lewis "
        "brought the story to the stage in his play Blodeuwedd, finished in 1948.[[cite:g69-dwb-saunders]] Gronw of Penllyn, "
        "the radiant lord who at the last stood up for himself, has never left the Cynfal.",
    ],
    cy=[
        "## Mur Castell, y llys uwch y dyffryn",
        "Mae holl hanes Gronw’n troi ar un llys ac un afon, a gellir dod o hyd i’r ddau ar fap Meirionnydd o hyd. Roedd Math "
        "wedi rhoi cantref Dunoding i Leu, a’i lys ym Mur Castell yn Ardudwy.[[cite:lg3-wcd-lleu]] Dangosodd J. E. Lloyd mai’r "
        "gaer Rufeinig ger Trawsfynydd oedd hon, a elwid yn yr Oesoedd Canol yn Fur y Castell ac a elwir heddiw’n Gastell Tomen "
        "y Mur. Mae ei ffyrdd i’r gogledd ac i’r de ill dwy’n dwyn yr hen enw Sarn Helen, a’r un ogleddol yn rhedeg dros y "
        "bryniau rhwng Dolwyddelan a Ffestiniog.[[cite:g25-lloyd1-tomen]]",
        "Roedd y gaer eisoes yn hen pan ysgrifennwyd y Bedwaredd Gainc. Mae’n debyg i’r llywodraethwr Agricola ei chodi tua 78 "
        "OC, iddi gael ei hailgodi â mur cerrig tua 120 OC dan Hadrian, a’i gadael tua 140 OC, heb ei dal byth "
        "wedyn.[[cite:g73-rb-tomenymur]] Eto i gyd parhaodd ei henw’n lle o rym. Pan ddaeth Gwilym Goch yn erbyn Gwynedd, medd "
        "Hanes Gruffudd ap Cynan, gosododd ei bebyll gyntaf ym Mur Castell, cyn i wŷr Gruffudd ei yrru’n ôl drwy’r mynyddoedd heb "
        "ennill dim.[[cite:b3e-hgc-9]]",
        "## Hela sy’n adleisio’r Gainc Gyntaf",
        "Nid golygfa ddamweiniol yw’r hela sy’n dod â Gronw at borth Mur Castell. Yn y nodiadau i’w gyfieithiad o’r Bedwaredd "
        "Gainc, mae Will Parker yn nodi bod hela hydd Gronw Pebyr, arglwydd Penllyn, yn debyg iawn i agoriad y Gainc Gyntaf, lle "
        "mae hela Pwyll yn ei arwain at Arawn. Jeffrey Gantz oedd y cyntaf i ddwyn y tebygrwydd hwnnw i’r golwg, mewn astudiaeth "
        "o adeiladwaith y Pedair Cainc.[[cite:g11-parker-math]] Felly mae arglwydd Penllyn yn marchogaeth i mewn i’w hanes ar hyd "
        "llwybr a gerddodd arglwydd cyntaf Dyfed o’i flaen.",
        "## Llyn y Morynion",
        "Cadwodd y Cynfal fwy na charreg Gronw. Pan ddaeth Gwydion i diroedd Gronw, ffodd Blodeuwedd gyda’i morynion drwy afon "
        "Cynfal tua’r mynydd, a syrthio i lyn. Mae P. C. Bartrum yn nodi y tybir mai Llyn y Morynion yw hwnnw, ger Ffestiniog, "
        "ym mhen uchaf y Cynfal.[[cite:g69-wcd-blodeuedd]] Mae enwau’r hanes wedi’u hysgrifennu ar draws y bryniau rhwng y llyn, "
        "yr afon a’r hen gaer Rufeinig.",
        "Yn ddiweddarach magodd yr un dyffryn feirdd ei hun. Roedd Huw Llwyd o Gynfal, milwr a bardd, yn byw yng Nghynfal Fawr ym "
        "mhlwyf Maentwrog, ac ysgrifennai yn y mesurau rhydd a’r mesurau caeth.[[cite:g27-dwb-huwllwyd]] Ganwyd Morgan Llwyd, "
        "awdur y clasur Llyfr y Tri Aderyn, yng Nghynfal hefyd.[[cite:pt-mllwyd-dwb]] Yn yr ugeinfed ganrif dygodd Saunders Lewis "
        "yr hanes i’r llwyfan yn ei ddrama Blodeuwedd, a orffennwyd yn 1948.[[cite:g69-dwb-saunders]] Nid yw Gronw o Benllyn, yr "
        "arglwydd disglair a safodd drosto’i hun yn y diwedd, erioed wedi gadael y Cynfal.",
    ],
)

# ================================================================ people: Llwchaiarn
ADD["person:llwchaiarn"] = dict(
    en=[
        "## The Saint’s Parish and the Flannel Town",
        "The ridge above the Severn where Siôn Ceri’s saint heard the bells became, in time, the parish around a busy Welsh "
        "town. The Ordnance Survey maps of 1898 to 1908 name it ‘Newtown (Llanfair-yn-Nghedewain)’, in the parish of "
        "Llanllwchaiarn.[[cite:g02-hpn-newtown]] Samuel Lewis, writing in 1849, counted about 7,000 people (from the census of 1841) in Newtown with its "
        "suburb in Llanllwchaiarn, and told how the town had risen through its flannel. The fineness of the Welsh wool, the "
        "softness of the Severn water and the skill of the masters in finishing made Newtown flannel of unrivalled excellence, "
        "and some thousands worked at it in the town and round about.[[cite:f26a-lewis-newtown]]",
        "One son of the parish carried that flannel round the world. Pryce Pryce-Jones was born at Llanllwchaiarn in 1834, "
        "and on 3 October 1859 he posted his first flannel samples to customers by the penny post, the beginning of his mail order "
        "business.[[cite:wl-ntc-ppj]] In 1890 he paid for All Saints Church, Llanllwchaiarn, and there he was buried.[[cite:k8-pryce-powys]] "
        "So the saint’s name went on standing over a new church many centuries after his own.",
        "## Cedewain, a Land of Princes",
        "Llwchaiarn’s Cedewain stayed a land of Welsh lords long after his day. Its lord Maredudd ap Rhobert, who died in 1244, "
        "founded the Cistercian abbey of Llanllugan, the only house of nuns in north Wales.[[cite:tc10-mw-llanllugan]] In "
        "1273 Llywelyn ap Gruffudd strengthened his hold on Cedewain by building, on a rock above the Severn, the castle of "
        "Dolforwyn, a challenge flung out to the royal walls of Montgomery, in the parish of Betws Cedewain, close to the "
        "saint’s own churches.[[cite:t3e-lloyd-dolforwyn]] The same parish later bred the herald and poet Lewys Dwnn, who "
        "gathered the pedigrees of the gentry of Wales and was made deputy herald for ‘the three provinces of "
        "Kymry’.[[cite:f10b-dwb-dwnn]]",
        "## His Church by the Sea",
        "Far from the Severn, the saint’s other Llanllwchaiarn looks out over Cardigan Bay. It is the parish of New Quay, and "
        "in 1849 Lewis found 1,475 people (from the census of 1841) there and a port that kept a regular trade with Bristol. The church of St Llwchaiarn "
        "stood a quarter of a mile from the town, with a nave and chancel parted by a pointed arch, a square font of great age "
        "with a human head at each corner, and a carved royal motto dated 1621. Its churchyard looked over the sea to the "
        "mountains of Caernarfonshire and held the remains of a stone cross.[[cite:f11a-lewis-llanllwch]]",
        "So the three brothers of iron, sons of a royal house of Powys who chose the church over the sword, are remembered "
        "from Guilsfield to Eifionydd, and Llwchaiarn himself on the banks of the Severn and on the shore of Ceredigion alike.",
    ],
    cy=[
        "## Plwyf y sant a thref y wlanen",
        "Daeth y grib uwchben Hafren lle clywodd sant Siôn Ceri’r clychau, ymhen amser, yn blwyf o amgylch tref Gymreig brysur. "
        "Mae mapiau’r Arolwg Ordnans o 1898 i 1908 yn ei henwi’n ‘Newtown (Llanfair-yn-Nghedewain)’, ym mhlwyf "
        "Llanllwchaearn.[[cite:g02-hpn-newtown]] Cyfrifodd Samuel Lewis, yn ysgrifennu yn 1849, tua 7,000 o bobl (yn ôl cyfrifiad 1841) yn y Drenewydd "
        "gyda’i maestref yn Llanllwchaearn, ac adroddodd sut y codasai’r dref drwy ei gwlanen. Gwnaeth mânder gwlân Cymru, "
        "meddalwch dŵr Hafren a medr y meistri wrth orffen y brethyn wlanen y Drenewydd yn ddigymar, a gweithiai rhai miloedd "
        "arni yn y dref a’r cylch.[[cite:f26a-lewis-newtown]]",
        "Cariodd un o feibion y plwyf y wlanen honno o amgylch y byd. Ganwyd Pryce Pryce-Jones yn Llanllwchaearn yn 1834, ac "
        "ar 3 Hydref 1859 postiodd ei samplau gwlanen cyntaf at gwsmeriaid drwy’r post ceiniog, dechrau ei fusnes archebu drwy’r "
        "post.[[cite:wl-ntc-ppj]] Yn 1890 talodd am Eglwys yr Holl Saint, Llanllwchaearn, ac yno y’i claddwyd.[[cite:k8-pryce-powys]] "
        "Felly parhaodd enw’r sant i sefyll uwchben eglwys newydd ganrifoedd lawer wedi ei oes ei hun.",
        "## Cedewain, gwlad tywysogion",
        "Arhosodd Cedewain Llwchaiarn yn wlad arglwyddi Cymreig ymhell wedi ei ddydd. Sefydlodd ei harglwydd Maredudd ap "
        "Rhobert, a fu farw yn 1244, abaty Sistersaidd Llanllugan, yr unig dŷ lleianod yng ngogledd Cymru.[[cite:tc10-mw-llanllugan]] "
        "Yn 1273 cryfhaodd Llywelyn ap Gruffudd ei afael ar Gedewain drwy godi, ar graig uwchben Hafren, gastell Dolforwyn, her "
        "a deflid at furiau brenhinol Trefaldwyn, ym mhlwyf Betws Cedewain, yn agos at eglwysi’r sant ei hun.[[cite:t3e-lloyd-dolforwyn]] "
        "Yn yr un plwyf yn ddiweddarach magwyd yr herodr a’r bardd Lewys Dwnn, a gasglodd achau bonedd Cymru ac a wnaed yn "
        "ddirprwy herodr dros ‘three provinces of Kymry’.[[cite:f10b-dwb-dwnn]]",
        "## Ei eglwys ger y môr",
        "Ymhell o Hafren, mae Llanllwchaearn arall y sant yn edrych allan dros Fae Ceredigion. Dyma blwyf Cei Newydd, ac yn 1849 "
        "cafodd Lewis 1,475 o bobl (yn ôl cyfrifiad 1841) yno a phorthladd a gadwai fasnach reolaidd â Bryste. Safai eglwys Sant Llwchaiarn chwarter "
        "milltir o’r dref, gyda chorff a changell wedi’u gwahanu gan fwa pigfain, bedyddfaen sgwâr hen iawn gyda phen dynol ar "
        "bob cornel, ac arwyddair brenhinol cerfiedig dyddiedig 1621. Edrychai ei mynwent dros y môr at fynyddoedd Sir "
        "Gaernarfon, ac ynddi weddillion croes garreg.[[cite:f11a-lewis-llanllwch]]",
        "Felly cofir y tri brawd haearn, meibion tŷ brenhinol Powys a ddewisodd yr eglwys yn lle’r cleddyf, o Gegidfa i "
        "Eifionydd, a Llwchaiarn ei hun ar lannau Hafren ac ar lan môr Ceredigion fel ei gilydd.",
    ],
)

# ================================================================ towns: Conwy
ADD["town:town-conwy"] = dict(
    en=[
        "## The Abbey’s Own Chronicle",
        "Long before the walls, the life of the place was the life of its abbey, and the monks kept their own record of it. The "
        "Register and Chronicle of the Abbey of Aberconwy says that the monastery was founded on 24 July 1186, and that "
        "Llywelyn ab Iorwerth was buried there before the high altar, to which he had given wide liberties and ample "
        "possessions.[[cite:cw-register]] Other princes chose it too. Brut y Tywysogion records that in 1200 Gruffudd ap Cynan ab "
        "Owain died at Aberconwy after taking the religious habit, ‘the man who was known by all in the isle of Britain for the "
        "extent of his gifts, and his kindness and goodness’, and that in 1230 young Llywelyn ap Maelgwn was honourably buried "
        "there.[[cite:cw-brut-aberconwy]]",
        "The abbey may also have helped to save the oldest poetry of Wales. The National Library of Wales notes that the Book "
        "of Aneirin, which keeps Y Gododdin, was written about 1250 to 1300 by two scribes, perhaps at Aberconwy.[[cite:nlw-aneirin]] "
        "Edward I moved the monks up the valley to Maenan to make room for his castle and town, a move the Pope confirmed in "
        "1289.[[cite:cw-register]] Thomas Pennant noted that Edward kept their church at Conwy as the parish church, provided "
        "that a third chaplain was found, ‘a Welshman, for the benefit of those who did not understand English’.[[cite:cw-pennant-conwy]]",
        "## Ragged Within, Beautiful Without",
        "Centuries later the travellers came. Pennant entered by the upper gate and wrote: ‘A more ragged town is scarcely to "
        "be seen, within; or a more beautiful one, without.’ He found the town nearly triangular, with lofty walls, and ‘a "
        "castle of matchless magnificence’ rising on its rock, where the great hall, 130 feet long, still had six of its eight "
        "noble arches standing.[[cite:cw-pennant-conwy]]",
        "Then came the bridges. In 1822 Thomas Telford was employed to rebuild the road from London to Holyhead, with ‘the two "
        "beautiful suspension bridges at Conway and the Menai’. Beside his bridge Robert Stephenson’s railway bridge rose close "
        "beneath the castle walls, its masonry designed to be in keeping with the castle: one span of 400 feet, its first tube "
        "floated on 6 March 1848 and carrying trains by 1 May.[[cite:cw-clark-bridge]]",
        "## Sons of Conwy",
        "The town has given Wales and the wider world some remarkable men. John Williams, born at Conwy on 22 March 1582, of "
        "the houses of Penrhyn and Gwydir, rose to be Dean of Westminster, Lord Keeper of the Great Seal and Archbishop of "
        "York.[[cite:cw-dwb-williams]] In the Civil War he repaired and strengthened Conwy Castle and the town walls entirely at "
        "his own expense, and Conwy became the gathering place of Royalist clergy from every part of Wales; in 1646 it was "
        "still holding out with Denbigh, Rhuddlan and Harlech.[[cite:lr2-phil-conwy]]",
        "The sculptor John Gibson, son of William and Jane Gibson of the parish of Gyffin, was christened at Conwy on 19 June "
        "1790. He went on to study in Rome under Canova and Thorvaldsen, and his Tinted Venus drew much attention at the Great "
        "Exhibition of 1862.[[cite:pi-gibson-dwb]] From the princes buried at Aberconwy to the craftsman of Gyffin, the old Caer "
        "Gyffin has always been more than its castle.",
    ],
    cy=[
        "## Cronicl yr abaty ei hun",
        "Ymhell cyn y muriau, bywyd yr abaty oedd bywyd y lle, a chadwodd y mynaich eu cofnod eu hunain ohono. Dywed Cofrestr a "
        "Chronicl Abaty Aberconwy i’r fynachlog gael ei sefydlu ar 24 Gorffennaf 1186, ac i Lywelyn ab Iorwerth gael ei gladdu "
        "yno o flaen yr allor fawr, y rhoddodd iddi ryddfreiniau eang a meddiannau helaeth.[[cite:cw-register]] Dewisodd "
        "tywysogion eraill hi hefyd. Mae Brut y Tywysogion yn adrodd i Ruffudd ap Cynan ab Owain farw yn Aberconwy yn 1200 wedi "
        "cymryd abid crefydd, ‘y gŵr a oedd yn adnabyddus i bawb yn ynys Prydain am helaethrwydd ei roddion, a’i garedigrwydd a’i "
        "ddaioni’, ac i Lywelyn ifanc ap Maelgwn gael ei gladdu’n anrhydeddus yno yn 1230.[[cite:cw-brut-aberconwy]]",
        "Efallai i’r abaty hefyd helpu i achub barddoniaeth hynaf Cymru. Mae Llyfrgell Genedlaethol Cymru yn nodi i Lyfr Aneirin, "
        "sy’n cadw’r Gododdin, gael ei ysgrifennu tua 1250 i 1300 gan ddau gopïydd, efallai yn Aberconwy.[[cite:nlw-aneirin]] "
        "Symudodd Edward I y mynaich i fyny’r dyffryn i Faenan i wneud lle i’w gastell a’i dref, symudiad a gadarnhaodd y Pab yn "
        "1289.[[cite:cw-register]] Nododd Thomas Pennant i Edward gadw eu heglwys yng Nghonwy yn eglwys y plwyf, ar yr amod y "
        "ceid trydydd caplan, ‘a Welshman, for the benefit of those who did not understand English’.[[cite:cw-pennant-conwy]]",
        "## Carpiog oddi mewn, hardd oddi allan",
        "Ganrifoedd yn ddiweddarach daeth y teithwyr. Aeth Pennant i mewn drwy’r porth uchaf ac ysgrifennu: ‘A more ragged town "
        "is scarcely to be seen, within; or a more beautiful one, without.’ Cafodd y dref bron yn drionglog, gyda muriau uchel, "
        "a ‘castle of matchless magnificence’ yn codi ar ei chraig, lle roedd chwech o wyth bwa ardderchog y neuadd fawr, 130 "
        "troedfedd o hyd, yn dal i sefyll.[[cite:cw-pennant-conwy]]",
        "Yna daeth y pontydd. Yn 1822 cyflogwyd Thomas Telford i ailadeiladu’r ffordd o Lundain i Gaergybi, gyda’r ‘two beautiful "
        "suspension bridges at Conway and the Menai’. Wrth ymyl ei bont ef cododd pont reilffordd Robert Stephenson yn union o "
        "dan furiau’r castell, a’i gwaith maen wedi’i gynllunio i gydweddu â’r castell: un rhychwant o 400 troedfedd, ei thiwb "
        "cyntaf wedi’i arnofio ar 6 Mawrth 1848 ac yn cario trenau erbyn 1 Mai.[[cite:cw-clark-bridge]]",
        "## Meibion Conwy",
        "Mae’r dref wedi rhoi gwŷr nodedig i Gymru ac i’r byd. Cododd John Williams, a anwyd yng Nghonwy ar 22 Mawrth 1582, o "
        "dai’r Penrhyn a Gwydir, i fod yn Ddeon Westminster, yn Arglwydd Geidwad y Sêl Fawr ac yn Archesgob Efrog.[[cite:cw-dwb-williams]] "
        "Yn y Rhyfel Cartref atgyweiriodd a chryfhaodd Gastell Conwy a muriau’r dref yn llwyr ar ei gost ei hun, a daeth Conwy’n "
        "fan ymgynnull i glerigwyr Brenhinol o bob rhan o Gymru; yn 1646 roedd yn dal i wrthsefyll gyda Dinbych, Rhuddlan a "
        "Harlech.[[cite:lr2-phil-conwy]]",
        "Bedyddiwyd y cerflunydd John Gibson, mab William a Jane Gibson o blwyf Gyffin, yng Nghonwy ar 19 Mehefin 1790. Aeth "
        "ymlaen i astudio yn Rhufain dan Canova a Thorvaldsen, a thynnodd ei Fenws Liw sylw mawr yn Arddangosfa Fawr "
        "1862.[[cite:pi-gibson-dwb]] O’r tywysogion a gladdwyd yn Aberconwy i grefftwr Gyffin, bu’r hen Gaer Gyffin erioed yn fwy "
        "na’i chastell.",
    ],
)

# ================================================================ people: Manawydan
ADD["person:manawydan"] = dict(
    en=[
        "## Manawydan and Cigfa",
        "His good sense shows most clearly in the hardest days of the Third Branch, when the enchanted land had left him "
        "alone with Cigfa, the wife of Pryderi. Cigfa grieved so much that she cared not whether she lived or died. Manawydan "
        "told her she was wrong to fear him, and she answered, in Lady Charlotte Guest’s English, ‘Heaven reward thee, and "
        "that is what I deemed of thee’, and took courage. She went gladly with him into Lloegr, but she told him that "
        "shoemaking did not become a man so nobly born. When the shoemakers of the town plotted against him he would not fight "
        "them, and they moved on again.[[cite:pxb-man-guest]]",
        "When he caught the mouse, Cigfa asked what kind of thief he could put in his glove, and said it was unseemly for a "
        "man of his dignity to hang such a creature. He held to his purpose. The scholar offered a pound he had received as "
        "alms, the priest three pounds, the bishop seven, then twenty-four pounds of ready money, then all the horses on the "
        "plain. Only then did Llwyd son of Cil Coed confess that he had cast the charm over the seven cantrefs of Dyfed. The "
        "white boar that had led Pryderi’s dogs to the castle, where his hands stuck to the bowl and his feet to the slab, gave "
        "the Branch another name: the Mabinogi of Mynnweir and Mynord, for that bondage.[[cite:pxb-man-guest]]",
        "## The Oldest Pages",
        "The story has come down to us through the great books of medieval Wales. The earliest full texts of the Four Branches "
        "are in the White Book of Rhydderch and the Red Book of Hergest, and Lady Charlotte Guest made the first complete "
        "English translation.[[cite:g34-mabinogi-net]] Older still is a fragment: Peniarth MS 6, of the second half of the "
        "thirteenth century, keeps the earliest pieces of Branwen and of Manawydan.[[cite:nlw-pen6]]",
        "## Profound in Counsel",
        "Yet Manawydan is older than the Four Branches themselves. In the Black Book of Carmarthen, the poem Pa gur yw y "
        "porthaur, ‘Who is the Porter?’, is a dialogue between Arthur, Glewlwyd Gafaelfawr and Cai, in which Arthur names the "
        "warriors of his company. Among them, Bartrum notes, is ‘Manawidan ab Llŷr, profound in counsel’, who brought "
        "shattered shields from Tryfrwyd.[[cite:g71-wcd-porter]] So the patient lord of Dyfed rode at the side of Arthur in "
        "the oldest Welsh verse of the king’s men.",
        "The Book of Taliesin knows him too. The poem Kerd Veib am Llyr is sung before the sons of Llŷr; in it the poet says "
        "that he was with Brân in Ireland, and he names Manawydan and Pryderi.[[cite:g43-taliesin-llyr]] In poem and in prose "
        "alike, then, Manawydan is the same man: a warrior who had seen the war in Ireland, a counsellor whose wisdom was "
        "remembered, and the friend who won back Dyfed with patience rather than the sword.",
    ],
    cy=[
        "## Manawydan a Chigfa",
        "Mae ei synnwyr yn dangos gliriaf yn nyddiau caletaf y Drydedd Gainc, pan oedd y wlad hudol wedi’i adael ar ei ben ei "
        "hun gyda Chigfa, gwraig Pryderi. Galarodd Cigfa gymaint fel nad oedd ots ganddi a fyddai fyw neu farw. Dywedodd "
        "Manawydan wrthi ei bod yn anghywir i’w ofni ef, ac atebodd hithau, yn Saesneg Lady Charlotte Guest, ‘Heaven reward "
        "thee, and that is what I deemed of thee’, a chymryd calon. Aeth gydag ef yn llawen i Loegr, ond dywedodd wrtho nad oedd "
        "gwneud esgidiau’n gweddu i ŵr mor fonheddig ei dras. Pan gynllwyniodd cryddion y dref yn ei erbyn ni fynnai ymladd â "
        "hwy, a symudasant ymlaen eto.[[cite:pxb-man-guest]]",
        "Pan ddaliodd y llygoden, gofynnodd Cigfa pa fath o leidr y gallai ei roi yn ei faneg, a dweud ei bod yn anweddus i ŵr "
        "o’i urddas grogi creadur o’r fath. Daliodd at ei fwriad. Cynigiodd yr ysgolhaig bunt a gafodd yn elusen, yr offeiriad "
        "dair punt, yr esgob saith, yna pedair punt ar hugain o arian parod, yna’r holl feirch ar y gwastad. Dim ond wedyn y "
        "cyfaddefodd Llwyd fab Cil Coed mai ef a fwriodd yr hud ar saith cantref Dyfed. Rhoddodd y baedd gwyn a arweiniodd gŵn "
        "Pryderi i’r gaer, lle glynodd ei ddwylo wrth y ffiol a’i draed wrth y llech, enw arall i’r Gainc: Mabinogi Mynweir a "
        "Mynord, oherwydd y caethiwed hwnnw.[[cite:pxb-man-guest]]",
        "## Y tudalennau hynaf",
        "Mae’r hanes wedi dod i lawr atom drwy lyfrau mawr Cymru’r Oesoedd Canol. Mae’r testunau llawn cynharaf o’r Pedair Cainc "
        "yn Llyfr Gwyn Rhydderch a Llyfr Coch Hergest, a Lady Charlotte Guest a wnaeth y cyfieithiad Saesneg cyflawn "
        "cyntaf.[[cite:g34-mabinogi-net]] Hŷn eto yw dryll: mae Peniarth MS 6, o ail hanner y drydedd ganrif ar ddeg, yn cadw’r "
        "darnau cynharaf o Branwen ac o Manawydan.[[cite:nlw-pen6]]",
        "## Doeth ei gyngor",
        "Eto mae Manawydan yn hŷn na’r Pedair Cainc eu hunain. Yn Llyfr Du Caerfyrddin, mae’r gerdd Pa gur yw y porthaur yn "
        "ymddiddan rhwng Arthur, Glewlwyd Gafaelfawr a Chai, lle mae Arthur yn enwi rhyfelwyr ei gwmni. Yn eu plith, medd "
        "Bartrum, mae ‘Manawidan ab Llŷr’, dwys ei gyngor, a ddug darianau drylliedig o Dryfrwyd.[[cite:g71-wcd-porter]] Felly "
        "marchogai arglwydd amyneddgar Dyfed wrth ochr Arthur yn y farddoniaeth Gymraeg hynaf am wŷr y brenin.",
        "Mae Llyfr Taliesin yn ei adnabod hefyd. Cenir y gerdd Kerd Veib am Llyr gerbron meibion Llŷr; ynddi dywed y bardd iddo "
        "fod gyda Brân yn Iwerddon, ac mae’n enwi Manawydan a Phryderi.[[cite:g43-taliesin-llyr]] Mewn cerdd ac mewn rhyddiaith "
        "fel ei gilydd, felly, yr un gŵr yw Manawydan: rhyfelwr a welodd y rhyfel yn Iwerddon, cynghorwr y cofid ei ddoethineb, "
        "a’r cyfaill a enillodd Ddyfed yn ôl drwy amynedd yn hytrach na’r cleddyf.",
    ],
)

# ================================================================ events: Welsh in the courts
ADD["event:Welsh in the courts"] = dict(
    en=[
        "## The Court of Great Sessions",
        "The clause of 1535 was felt most sharply in the great courts that the Tudors gave to Wales. The Court of Great "
        "Sessions began to sit in 1541 and was formally set up in 1542 by the Act later called the Second Act of Union, which "
        "divided Wales into thirteen shires. It sat twice a year in each county and gave English law, officially in English, "
        "though with wide use of interpreters, for a people most of whom spoke Cymraeg (Welsh). For almost three centuries it "
        "was the main court for serious crimes in Wales, until it was abolished in 1830.[[cite:g26-emw-greatsessions,g16-bbc-act1967]] For all "
        "that time, a Cymro in the dock might hear his own case only through another man’s mouth.",
        "## The Trial at Caernarfon",
        "The question came to a head in the 1930s. On 8 September 1936 Saunders Lewis, D. J. Williams and Lewis Valentine set "
        "fire to the workers’ huts on the site of the bombing school at Penrhos in Llŷn, and then went to the police station at "
        "Pwllheli to hand in a letter taking responsibility. At Caernarfon Assizes the jury failed to agree, and the second "
        "hearing was moved to the Old Bailey in London in January 1937.[[cite:mx-slewis-dwb]] The three were jailed for nine "
        "months, and on their release they were greeted as heroes by a crowd of 15,000 in Caernarfon.[[cite:g35-nation-penyberth]] "
        "Penyberth is ranked beside Tryweryn in the fight for the Cymraeg language.[[cite:mx-penyb-pc]]",
        "## The Petition and What It Won",
        "Then came the great petition, and the Act of 1942 was its fruit. Its own words begin by admitting "
        "that ‘doubt has been entertained’ whether the old clause unduly restricted the right of Cymraeg-speaking people to use "
        "their language in the courts, and it let the Lord Chancellor prescribe Cymraeg forms of oaths and affirmations that "
        "would have the same effect as the English ones.[[cite:g14-act-courts1942]] Yet many felt it was not enough: as an "
        "article for the Institute of Welsh Affairs later put it, the petition of the late 1930s brought only the Welsh Courts Act.[[cite:tm5-iwa-davies]] Under it, a speaker still had to show that he would be at a "
        "disadvantage in English.[[cite:g16-bbc-act1967]]",
        "## Hughes Parry and the Act of 1967",
        "The next step was taken by a lawyer from the slopes of Yr Eifl. Sir David Hughes Parry, born in 1893 at Llanaelhaearn, "
        "the son of a farmer, rose to be professor of English Law in the University of London. He chaired the government "
        "committee of 1963 to 1965 on the legal status of the Cymraeg language and was the chief architect of its report, which "
        "led to the Welsh Language Act of 1967.[[cite:g16-dwb-hughesparry]] That Act became law on 27 July 1967, after "
        "campaigning by Plaid Cymru and Cymdeithas yr Iaith Gymraeg, and it also ended the rule of 1746 that the word "
        "‘England’ in an Act must include Wales.[[cite:g17-bbc-blog-1967]]",
        "Young campaigners had already carried the fight into the courtroom. After Tynged yr Iaith in 1962, Gareth Miles "
        "refused to attend a court that summoned him in English, and was imprisoned.[[cite:tm5-iwa-davies]] From the "
        "interpreters of the Great Sessions to the murder trial heard in Cymraeg at Caernarfon, the long road to justice in "
        "the people’s own language was walked by the people of Wales themselves.",
    ],
    cy=[
        "## Llys y Sesiwn Fawr",
        "Teimlwyd cymal 1535 yn fwyaf llym yn y llysoedd mawr a roddodd y Tuduriaid i Gymru. Dechreuodd Llys y Sesiwn Fawr eistedd "
        "yn 1541 ac fe’i sefydlwyd yn ffurfiol yn 1542 gan y Ddeddf a elwid yn ddiweddarach yr Ail Ddeddf Uno, a rannodd Gymru’n "
        "dair sir ar ddeg. Eisteddai ddwywaith y flwyddyn ym mhob sir a gweinyddu cyfraith Lloegr, yn swyddogol yn Saesneg, er "
        "gyda defnydd helaeth o gyfieithwyr, i bobl yr oedd y rhan fwyaf ohonynt yn siarad Cymraeg. Am bron i dair canrif hwn oedd "
        "prif lys troseddau difrifol Cymru, nes ei ddiddymu yn 1830.[[cite:g26-emw-greatsessions,g16-bbc-act1967]] Drwy’r holl amser hwnnw, gallai "
        "Cymro yn y doc glywed ei achos ei hun drwy enau gŵr arall yn unig.",
        "## Yr achos yng Nghaernarfon",
        "Daeth y cwestiwn i’w benllanw yn y 1930au. Ar 8 Medi 1936 rhoddodd Saunders Lewis, D. J. Williams a Lewis Valentine "
        "gytiau’r gweithwyr ar safle’r ysgol fomio ym Mhenrhos yn Llŷn ar dân, ac yna mynd i orsaf yr heddlu ym Mhwllheli i "
        "gyflwyno llythyr yn derbyn cyfrifoldeb. Ym Mrawdlys Caernarfon methodd y rheithgor â chytuno, a symudwyd yr ail "
        "wrandawiad i’r Old Bailey yn Llundain ym mis Ionawr 1937.[[cite:mx-slewis-dwb]] Carcharwyd y tri am naw mis, ac ar eu "
        "rhyddhau fe’u croesawyd fel arwyr gan dorf o 15,000 yng Nghaernarfon.[[cite:g35-nation-penyberth]] Rhoddir Penyberth "
        "ochr yn ochr â Thryweryn yn y frwydr dros y Gymraeg.[[cite:mx-penyb-pc]]",
        "## Y ddeiseb a’r hyn a enillodd",
        "Yna daeth y ddeiseb fawr, a Deddf 1942 oedd ei ffrwyth. Mae ei geiriau ei hun yn dechrau drwy gyfaddef "
        "bod ‘amheuaeth wedi bod’ a oedd yr hen gymal yn cyfyngu’n ormodol ar hawl pobl Gymraeg eu hiaith i ddefnyddio’u hiaith yn "
        "y llysoedd, a rhoddodd hawl i’r Arglwydd Ganghellor bennu ffurfiau Cymraeg ar lwon a chadarnhadau a fyddai’n cael yr un "
        "effaith â’r rhai Saesneg.[[cite:g14-act-courts1942]] Eto teimlai llawer nad oedd yn ddigon: fel y dywedodd erthygl i’r "
        "Sefydliad Materion Cymreig yn ddiweddarach, ni ddaeth deiseb diwedd y 1930au â dim ond Deddf Llysoedd Cymru.[[cite:tm5-iwa-davies]] Dan honno, roedd yn rhaid i siaradwr "
        "ddangos o hyd y byddai dan anfantais yn Saesneg.[[cite:g16-bbc-act1967]]",
        "## Hughes Parry a Deddf 1967",
        "Cymerwyd y cam nesaf gan gyfreithiwr o lethrau’r Eifl. Cododd Syr David Hughes Parry, a anwyd yn 1893 yn Llanaelhaearn, "
        "yn fab i ffermwr, i fod yn athro Cyfraith Lloegr ym Mhrifysgol Llundain. Cadeiriodd bwyllgor y llywodraeth o 1963 i 1965 "
        "ar statws cyfreithiol y Gymraeg a bu’n brif bensaer ei adroddiad, a arweiniodd at Ddeddf yr Iaith Gymraeg 1967.[[cite:g16-dwb-hughesparry]] "
        "Daeth y Ddeddf honno’n gyfraith ar 27 Gorffennaf 1967, wedi ymgyrchu gan Blaid Cymru a Chymdeithas yr Iaith Gymraeg, a "
        "daeth hefyd â rheol 1746 i ben, fod y gair ‘England’ mewn Deddf yn gorfod cynnwys Cymru.[[cite:g17-bbc-blog-1967]]",
        "Roedd ymgyrchwyr ifainc eisoes wedi dwyn y frwydr i’r llys. Wedi Tynged yr Iaith yn 1962, gwrthododd Gareth Miles fynd i "
        "lys a’i gwysiodd yn Saesneg, a charcharwyd ef.[[cite:tm5-iwa-davies]] O gyfieithwyr y Sesiwn Fawr i’r achos llofruddiaeth "
        "a wrandawyd yn Gymraeg yng Nghaernarfon, cerddwyd y ffordd hir at gyfiawnder yn iaith y bobl eu hunain gan bobl Cymru eu "
        "hunain.",
    ],
)

# ================================================================ events: Cadfan, the wisest of kings
ADD["event:The wisest of kings"] = dict(
    en=[
        "## The Year of Chester",
        "Cadfan’s reign began in a year of loss for all the Britons, and that loss helps to explain why his stone speaks so "
        "proudly. The Annals of Wales record, in the year of his father’s death, ‘Gueith Cairlegion, et ibi cecidit Selim filius "
        "Cinan’, the battle of Chester, where Selyf son of Cynan fell. Selyf Sarffgadau, the Serpent of Battles, was probably "
        "the leader of the Welsh host, as the heir of the old kings of Powys and the natural defender of the valley of the "
        "Dee, and a triad counts him one of the Three Battle-Leaders of the Island of Britain.[[cite:b3a-wcd-selyf]] In the "
        "years after Chester, it was Cadfan of Gwynedd whose stone claimed the first place among the kings.",
        "## The Royal Seat by the Ffraw",
        "His power rested on Aberffraw. Coflein notes that it is traditionally the chief seat of the early kings of Gwynedd, "
        "and that its royal llys made it the centre of one of the three cantrefi of Môn; it was a busy sea port until the great "
        "storm of 1331 changed the coast.[[cite:g10-coflein-aberffraw]] In the twelfth century Gerald of Wales still "
        "counted it one of the three royal palaces of Wales, with Dinefwr in the south and Pengwern in Powys.[[cite:pgw-gerald]] "
        "Llangadwaladr, where the stone was set up, lies close by, near the court of the kings.",
        "## Cadwallon, His Son",
        "The wise king left a fighting son. Cadwallon ap Cadfan probably followed his father in about 625, as J. E. Lloyd "
        "judged. Edwin of Northumbria invaded north Wales and shut him up on Ynys Lannog, the little island off Môn, and "
        "Cadwallon escaped to Ireland. His war-band stayed faithful to him in exile, and so it is one of the Three Faithful "
        "War-Bands of the Island of Britain. A prophetic poem in the Book of Taliesin says that when Cadwallon came back across "
        "the Irish Sea he set up his court again, and he was home in Wales in or before 633.[[cite:b3a-wcd-cadwallon]]",
        "The old poem of mourning for him, Marwnad Cadwallawn vab Cadvan, remembers ‘fourteen chief battles for fair Britain, "
        "and sixty encounters’, and the camp of famous Cadwallon on the top of Digoll mountain, ‘seven months and seven "
        "battles every day’.[[cite:bt3-marwnad-cadwallon]]",
        "## Cadwaladr the Blessed",
        "The line ran on to the grandson whose name the church bears. Cadwaladr, son of Cadwallon, died in 664 in the great "
        "pestilence. He was remembered as Cadwaladr the Blessed, patron saint of Llangadwaladr in Môn and in Denbighshire and "
        "of Bishton in Gwent. His return to lead the Britons to victory became a common theme of the cywyddau brud, and in 1485 "
        "Henry VII, who claimed descent from him, offered the red dragon of Cadwaladr as one of his three standards at St "
        "Paul’s.[[cite:g2a-dwb-cadwaladr]] So the house that Cadfan’s stone praised as the wisest and most renowned of all kings "
        "gave its banner, in the end, to a king of England.",
    ],
    cy=[
        "## Blwyddyn Caer",
        "Dechreuodd teyrnasiad Cadfan mewn blwyddyn o golled i’r Brythoniaid i gyd, ac mae’r golled honno’n helpu i egluro pam y "
        "mae ei garreg yn llefaru mor falch. Mae Annales Cambriae yn cofnodi, ym mlwyddyn marw ei dad, ‘Gueith Cairlegion, et ibi "
        "cecidit Selim filius Cinan’, brwydr Caer, lle syrthiodd Selyf fab Cynan. Mae’n debyg mai Selyf Sarffgadau oedd arweinydd "
        "llu’r Cymry, fel etifedd hen frenhinoedd Powys ac amddiffynnydd naturiol dyffryn Dyfrdwy, ac mae triawd yn ei gyfrif yn "
        "un o Dri Arweinydd Cad Ynys Prydain.[[cite:b3a-wcd-selyf]] Yn y "
        "blynyddoedd wedi Caer, carreg Cadfan o Wynedd a hawliodd y lle cyntaf ymhlith y brenhinoedd.",
        "## Y llys brenhinol ger y Ffraw",
        "Ar Aberffraw y gorffwysai ei rym. Mae Coflein yn nodi mai hon, yn ôl traddodiad, oedd prif lys brenhinoedd cynnar Gwynedd, "
        "a bod ei llys brenhinol yn ei gwneud yn ganolfan un o dri chantref Môn; bu’n borthladd prysur nes i storm fawr 1331 newid "
        "yr arfordir.[[cite:g10-coflein-aberffraw]] Yn y ddeuddegfed ganrif roedd Gerallt Gymro yn dal i’w chyfrif yn un o dri "
        "llys brenhinol Cymru, gyda Dinefwr yn y de a Phengwern ym Mhowys.[[cite:pgw-gerald]] Saif Llangadwaladr, lle codwyd y "
        "garreg, gerllaw, yn agos at lys y brenhinoedd.",
        "## Cadwallon, ei fab",
        "Gadawodd y brenin doeth fab o ryfelwr. Mae’n debyg i Gadwallon ap Cadfan ddilyn ei dad tua 625, yn ôl barn J. E. Lloyd. "
        "Goresgynnodd Edwin o Northumbria Ogledd Cymru a’i gau i mewn ar Ynys Lannog, yr ynys fechan oddi ar Fôn, a dihangodd "
        "Cadwallon i Iwerddon. Arhosodd ei osgordd yn ffyddlon iddo yn ei alltudiaeth, ac felly mae’n un o Dair Gosgordd Ffyddlon "
        "Ynys Prydain. Dywed cerdd broffwydol yn Llyfr Taliesin i Gadwallon, pan ddaeth yn ôl dros Fôr Iwerddon, sefydlu ei lys "
        "eto, ac roedd gartref yng Nghymru yn 633 neu cyn hynny.[[cite:b3a-wcd-cadwallon]]",
        "Mae’r hen gerdd alar iddo, Marwnad Cadwallawn vab Cadvan, yn cofio’r ‘Pedair privgad ar ddeg / Am briv-deg Prydain / A "
        "thri-ugain cyvarvod’, a lluest Cadwallon glodrydd ar ben Digoll Fynydd, ‘Seith-mis a seith-gad beunydd’.[[cite:bt3-marwnad-cadwallon]]",
        "## Cadwaladr Fendigaid",
        "Rhedodd y llinach ymlaen at yr ŵyr y mae’r eglwys yn dwyn ei enw. Bu farw Cadwaladr, mab Cadwallon, yn 664 yn y pla "
        "mawr. Cofid ef fel Cadwaladr Fendigaid, nawddsant Llangadwaladr ym Môn ac yn Sir Ddinbych a Threfesgob yng Ngwent. Daeth "
        "ei ddychwelyd i arwain y Brythoniaid i fuddugoliaeth yn thema gyffredin yn y cywyddau brud, ac yn 1485 offrymodd Harri "
        "VII, a hawliai ei fod yn disgyn ohono, ddraig goch Cadwaladr yn un o’i dair baner yn Eglwys Sant Paul.[[cite:g2a-dwb-cadwaladr]] "
        "Felly rhoddodd y tŷ a ganmolwyd gan garreg Cadfan fel y doethaf a’r enwocaf o’r holl frenhinoedd ei faner, yn y diwedd, i "
        "frenin Lloegr.",
    ],
)

# ================================================================ events: Rebecca rides
ADD["event:Rebecca rides"] = dict(
    en=[
        "## Lime, Culm and Four New Gates",
        "Behind every gate that Rebecca broke lay a farmer’s cart of lime, and the first nights of the rising grew out of that "
        "plain need. H. Tobit Evans, in Rebecca and her Daughters of 1910, tells how four more gates were demanded on parish "
        "roads near Whitland and finished by March 1839, at Cefnbralam crossroads, Llanfallteg, Cwmfelinboeth and Pantycaws "
        "near Efailwen. Farmers now paid heavy tolls on hauling lime and culm, ‘the ordinary fuel in Wales’, over roads they had "
        "kept up themselves and that had been free until then. When their petitions went unheeded they formed a league, and "
        "one summer evening in 1839 a great number of farmers from around Efailwen and Llandysilio met at Whitland and "
        "destroyed all four gates that night. It was agreed that the riders should wear women’s dresses, with blackened faces "
        "and fern in their white caps, and that their leader, Rebecca, should always be mounted.[[cite:td2711a-evans-rebecca]]",
        "The cost was put plainly in the House of Commons in March 1844 by Colonel Thomas Wood, member for Brecknockshire. "
        "The poor farmers of Wales, he said, had no other manure but lime, and by the time a small cart of it reached the farm "
        "the farmer had paid 3 or 4 shillings in tolls. ‘The tolls were most irritating, and were the cause of the late "
        "outrages in Wales.’[[cite:rr-hansard]]",
        "## The Mermaid Gate and the Gates of Rhayader",
        "Rebecca was quick and hard to catch. At St Clears the turnpike trust set up a new gate near the Mermaid Tavern on 18 "
        "November 1842, and Rebecca pulled it down within hours; it was smashed again on 12 December by seventy to a hundred "
        "men, torn down once more on 20 December, and a fourth gate went the same way in April 1843. Police and soldiers "
        "guarded the gates, but Rebecca was usually one step ahead.[[cite:td2611h-stc-mermaid]]",
        "Her daughters rode far into mid Wales. On 22 September 1843 the Pen-y-pistyll gate on the road north from Rhayader "
        "was attacked, and two days later the Llangurig gates were destroyed. At about one in the morning on 29 September a "
        "band in women’s clothes broke the bridge gates at Cwmdeuddwr and threw the pieces into the river. Many people claimed "
        "to know who Rebecca was, but no one told.[[cite:t10t3-powys-rebecca]]",
        "## The Farmers’ Cause Heard",
        "The government answered first with rewards. A royal proclamation of 2 October 1843, printed by William Spurrell of "
        "Carmarthen, offered £500 for an instigator and £50 for a rioter.[[cite:rr-proclamation]] Yet the farmers held "
        "together. Of the convicted Rebeccaites whose work was recorded, most were farmers, labourers and farm servants, and "
        "most were young men in their early twenties. A few landlords lowered rents, and on 23 June 1843 the magistrates met "
        "the farmers at Newcastle Emlyn and promised to hear their grievances.[[cite:rr-rees-2011]] In London, Henry Richard "
        "of Tregaron wrote to the English press to explain the rising.[[cite:tc10-dwb-hrichard]]",
        "The Rebecca of Efail-wen lived on in peace. Thomas Rees, Twm Carnabwth of Mynachlog-ddu, who led the riders "
        "there,[[cite:g03-stdavids-twm]] became a member of Bethel Baptist church in his parish and died at his house, ‘Trial’, on 17 November 1876.[[cite:pi-twm-dwb]] By then the roads of Wales were "
        "run under the law of 1844, and the gates that had stood between the farm and the lime kiln were Rebecca’s no longer "
        "to break.",
    ],
    cy=[
        "## Calch, glo mân a phedair clwyd newydd",
        "Y tu ôl i bob clwyd a dorrodd Beca roedd trol o galch ffermwr, a thyfodd nosweithiau cyntaf y gwrthryfel o’r angen syml "
        "hwnnw. Mae H. Tobit Evans, yn Rebecca and her Daughters yn 1910, yn adrodd sut y mynnwyd pedair clwyd arall ar ffyrdd "
        "plwyf ger Hendy-gwyn a’u gorffen erbyn Mawrth 1839, yng nghroesffordd Cefnbralam, Llanfallteg, Cwmfelin-boeth a "
        "Phantycaws ger Efail-wen. Talai’r ffermwyr dollau trwm yn awr am gludo calch a glo mân, ‘tanwydd arferol Cymru’, ar hyd "
        "ffyrdd a gynhalient eu hunain ac a fu’n rhydd hyd hynny. Pan anwybyddwyd eu deisebau ffurfiasant gynghrair, ac un noson "
        "o haf yn 1839 daeth nifer fawr o ffermwyr o gylch Efail-wen a Llandysilio ynghyd yn Hendy-gwyn a dinistrio’r pedair "
        "clwyd y noson honno. Cytunwyd y gwisgai’r marchogion ffrogiau merched, gydag wynebau duon a rhedyn yn eu capiau gwyn, ac "
        "y byddai eu harweinydd, Beca, bob amser ar gefn ceffyl.[[cite:td2711a-evans-rebecca]]",
        "Gosodwyd y gost yn blaen yn Nhŷ’r Cyffredin ym Mawrth 1844 gan y Cyrnol Thomas Wood, aelod Sir Frycheiniog. Nid oedd gan "
        "ffermwyr tlawd Cymru, meddai, ddim gwrtaith ond calch, ac erbyn i drol fechan ohono gyrraedd y fferm roedd y ffermwr "
        "wedi talu 3 neu 4 swllt mewn tollau. ‘The tolls were most irritating, and were the cause of the late outrages in "
        "Wales.’[[cite:rr-hansard]]",
        "## Clwyd y Fôr-forwyn a chlwydi Rhaeadr",
        "Roedd Beca’n gyflym ac yn anodd ei dal. Yn Sanclêr gosododd yr ymddiriedolaeth dyrpeg glwyd newydd ger tafarn y Mermaid "
        "ar 18 Tachwedd 1842, a thynnodd Beca hi i lawr o fewn oriau; fe’i drylliwyd eto ar 12 Rhagfyr gan saith deg i gant o "
        "ddynion, ei rhwygo i lawr unwaith eto ar 20 Rhagfyr, ac aeth pedwaredd glwyd yr un ffordd ym mis Ebrill 1843. Gwarchodai "
        "heddlu a milwyr y clwydi, ond roedd Beca fel arfer gam o’u blaen.[[cite:td2611h-stc-mermaid]]",
        "Marchogodd ei merched ymhell i ganolbarth Cymru. Ar 22 Medi 1843 ymosodwyd ar glwyd Pen-y-pistyll ar y ffordd tua’r "
        "gogledd o Raeadr, a deuddydd yn ddiweddarach dinistriwyd clwydi Llangurig. Tua un o’r gloch y bore ar 29 Medi torrodd "
        "mintai mewn dillad merched glwydi’r bont yng Nghwmdeuddwr a thaflu’r darnau i’r afon. Honnai llawer eu bod yn gwybod pwy "
        "oedd Beca, ond ni ddywedodd neb.[[cite:t10t3-powys-rebecca]]",
        "## Clywed achos y ffermwyr",
        "Atebodd y llywodraeth yn gyntaf â gwobrau. Cynigiodd cyhoeddiad brenhinol o 2 Hydref 1843, a argraffwyd gan William "
        "Spurrell o Gaerfyrddin, £500 am symbylydd a £50 am derfysgwr.[[cite:rr-proclamation]] Eto daliodd y ffermwyr at ei "
        "gilydd. O’r Becawyr a gollfarnwyd y cofnodwyd eu gwaith, ffermwyr, llafurwyr a gweision fferm oedd y rhan fwyaf, a "
        "gwŷr ifainc yn eu hugeiniau cynnar oedd y mwyafrif. Gostyngodd ambell landlord ei renti, ac ar 23 Mehefin 1843 cyfarfu’r "
        "ynadon â’r ffermwyr yng Nghastellnewydd Emlyn ac addo gwrando ar eu cwynion.[[cite:rr-rees-2011]] Yn Llundain, ysgrifennodd "
        "Henry Richard o Dregaron at y wasg Saesneg i egluro’r gwrthryfel.[[cite:tc10-dwb-hrichard]]",
        "Bu Beca Efail-wen fyw mewn heddwch. Daeth Thomas Rees, Twm Carnabwth o Fynachlog-ddu, a arweiniodd y marchogion "
        "yno,[[cite:g03-stdavids-twm]] yn aelod o eglwys y Bedyddwyr ym Methel yn ei blwyf, a bu farw yn ei dŷ, ‘Trial’, ar 17 Tachwedd 1876.[[cite:pi-twm-dwb]] Erbyn hynny rhedid ffyrdd Cymru dan "
        "gyfraith 1844, ac nid oedd y clwydi a safai rhwng y fferm a’r odyn galch yno mwyach i Beca eu torri.",
    ],
)

# ================================================================ events: Welsh made official
ADD["event:Welsh made official"] = dict(
    en=[
        "## The Names on the Map",
        "One of the quieter tasks that passed to the new Commissioner was among the oldest in the language’s fight: the "
        "right spelling of the names of Wales. After the campaigns of the 1960s against English-only road signs came "
        "bilingual signs and an advisory committee for councils, the Royal Mail and the Ordnance Survey. That work passed "
        "to the Welsh Language Board and then, in 2012, to the Commissioner, whose panel builds on A Gazetteer of Welsh "
        "Place-Names of 1967 and advises the Ordnance Survey.[[cite:pn-wlc-standard]]",
        "The results can be seen on the hills. The Eryri National Park Authority, the School of Welsh at Cardiff University "
        "and the Commissioner drew up a standard list of the lake names of Eryri, the first of its kind, for many had been "
        "spelt wrongly on maps for years. The members voted for it unanimously, the waterfalls and peaks were to come next, "
        "and the Ordnance Survey was to add the agreed names.[[cite:pn-eryri-lakes]] In Torfaen, the council and the "
        "Commissioner agreed a list of 54 official place names in both languages, so that the Two Locks ward is Dwy-loc in "
        "Cymraeg.[[cite:g15-nation-torfaen-names]]",
        "## A Million Speakers",
        "Official status was a beginning, not an end, and the Welsh Government set itself a far larger goal. Cymraeg 2050: A "
        "Million Welsh Speakers was launched on 11 July 2017 by the First Minister, Carwyn Jones, and the minister for the "
        "language, Alun Davies. It aims for a million speakers by 2050, and for the share who speak Cymraeg every day to rise "
        "from 10 to 20 per cent. Welsh-medium education was to grow from 22 per cent of each year group to 30 per cent by 2031 "
        "and 40 per cent by 2050, with 150 more nursery groups over ten years.[[cite:tb-c2050-gov]] By 2050, too, at least 70 "
        "per cent of learners should be able to say that they can speak Cymraeg when they leave school.[[cite:tx-c2050b-gov]]",
        "## From the Nursery to the Classroom",
        "The children are carrying it forward. When Mudiad Meithrin was founded in 1971, the census showed that 11.3 per cent "
        "of children aged three and four in Wales could speak Cymraeg; the share rose in every decade after, and by 2011 it was "
        "23.3 per cent. The Mudiad credits the immersion of the very young in its cylchoedd meithrin, leading on to "
        "Welsh-medium schools.[[cite:g16-meithrin-effect]] In January 2025 Wales had 405 Welsh-medium schools, where 93,377 "
        "pupils were taught, and most schools in Anglesey, Gwynedd, Conwy, Ceredigion and Carmarthenshire were Welsh-medium "
        "or dual-language.[[cite:g16-gov-census2025]]",
        "The Annual Population Survey for July 2025 to June 2026 found that 27.4 per cent of people aged three and over said "
        "they could speak Cymraeg, and that children aged three to fifteen were the most likely of all, at 48.3 per cent, "
        "though the Government warns that the survey should not be compared directly with the census.[[cite:wr-aps]] The "
        "plain words of 2011, that the language has official status in Wales, now stand behind a generation growing up with it.",
    ],
    cy=[
        "## Yr enwau ar y map",
        "Un o’r gorchwylion tawelaf a drosglwyddwyd i’r Comisiynydd newydd oedd ymhlith yr hynaf ym mrwydr yr iaith: sillafu "
        "enwau Cymru’n gywir. Wedi ymgyrchoedd y 1960au yn erbyn arwyddion ffyrdd uniaith Saesneg daeth arwyddion dwyieithog a "
        "phwyllgor ymgynghorol i gynghorau, y Post Brenhinol a’r Arolwg Ordnans. Trosglwyddwyd y gwaith hwnnw i Fwrdd yr Iaith "
        "Gymraeg ac yna, yn 2012, i’r Comisiynydd, y mae ei banel yn adeiladu ar A Gazetteer of Welsh Place-Names o 1967 ac yn "
        "cynghori’r Arolwg Ordnans.[[cite:pn-wlc-standard]]",
        "Gellir gweld y canlyniadau ar y bryniau. Lluniodd Awdurdod Parc Cenedlaethol Eryri, Ysgol y Gymraeg Prifysgol Caerdydd "
        "a’r Comisiynydd restr safonol o enwau llynnoedd Eryri, y gyntaf o’i bath, gan fod llawer wedi’u camsillafu ar fapiau ers "
        "blynyddoedd. Pleidleisiodd yr aelodau drosti’n unfrydol, roedd y rhaeadrau a’r copaon i ddod nesaf, a’r Arolwg Ordnans i "
        "ychwanegu’r enwau a gytunwyd.[[cite:pn-eryri-lakes]] Yn Nhorfaen, cytunodd y cyngor a’r Comisiynydd ar restr o 54 o "
        "enwau lleoedd swyddogol yn y ddwy iaith, fel mai Dwy-loc yw ward Two Locks yn Gymraeg.[[cite:g15-nation-torfaen-names]]",
        "## Miliwn o siaradwyr",
        "Dechrau oedd statws swyddogol, nid diwedd, a gosododd Llywodraeth Cymru nod llawer mwy iddi’i hun. Lansiwyd Cymraeg 2050: "
        "Miliwn o Siaradwyr ar 11 Gorffennaf 2017 gan y Prif Weinidog, Carwyn Jones, a gweinidog yr iaith, Alun Davies. Mae’n "
        "anelu at filiwn o siaradwyr erbyn 2050, ac at godi cyfran y rhai sy’n siarad Cymraeg bob dydd o 10 i 20 y cant. Roedd "
        "addysg cyfrwng Cymraeg i dyfu o 22 y cant o bob grŵp blwyddyn i 30 y cant erbyn 2031 a 40 y cant erbyn 2050, gyda 150 o "
        "grwpiau meithrin ychwanegol dros ddeng mlynedd.[[cite:tb-c2050-gov]] Erbyn 2050, hefyd, dylai o leiaf 70 y cant o "
        "ddysgwyr allu dweud eu bod yn medru siarad Cymraeg pan fyddant yn gadael yr ysgol.[[cite:tx-c2050b-gov]]",
        "## O’r cylch meithrin i’r ystafell ddosbarth",
        "Y plant sy’n ei chario ymlaen. Pan sefydlwyd Mudiad Meithrin yn 1971, dangosodd y cyfrifiad fod 11.3 y cant o blant tair "
        "a phedair oed yng Nghymru’n medru siarad Cymraeg; cododd y gyfran ym mhob degawd wedyn, ac erbyn 2011 roedd yn 23.3 y "
        "cant. Mae’r Mudiad yn rhoi’r clod i drochi’r rhai bach iawn yn ei gylchoedd meithrin, sy’n arwain ymlaen at ysgolion "
        "cyfrwng Cymraeg.[[cite:g16-meithrin-effect]] Ym mis Ionawr 2025 roedd gan Gymru 405 o ysgolion cyfrwng Cymraeg, lle "
        "dysgid 93,377 o ddisgyblion, ac roedd y rhan fwyaf o ysgolion Môn, Gwynedd, Conwy, Ceredigion a Sir Gaerfyrddin yn rhai "
        "cyfrwng Cymraeg neu ddwy ffrwd.[[cite:g16-gov-census2025]]",
        "Canfu’r Arolwg Blynyddol o’r Boblogaeth ar gyfer Gorffennaf 2025 i Fehefin 2026 fod 27.4 y cant o bobl dair oed a hŷn yn "
        "dweud eu bod yn medru siarad Cymraeg, ac mai plant tair i bymtheg oed oedd y mwyaf tebygol o bawb, ar 48.3 y cant, er bod "
        "y Llywodraeth yn rhybuddio na ddylid cymharu’r arolwg yn uniongyrchol â’r cyfrifiad.[[cite:wr-aps]] Mae geiriau plaen "
        "2011, fod gan yr iaith statws swyddogol yng Nghymru, yn awr yn sefyll y tu ôl i genhedlaeth sy’n tyfu i fyny gyda hi.",
    ],
)

# ================================================================ battles: Mortimer's Cross
ADD["battle:mortimerscross"] = dict(
    en=[
        "## The Boy Born at Pembroke",
        "The cause that Jasper carried to Mortimer’s Cross was, above all, the cause of a little boy in Pembroke. Jasper’s "
        "elder brother Edmund Tudor, earl of Richmond, had married Lady Margaret Beaufort in 1455. He died at Carmarthen on 3 "
        "November 1456 and was buried among the Grey Friars there, and his son Henry was born after his death; Lewys Glyn "
        "Cothi and Dafydd Nanmor both made elegies for him.[[cite:g20-dwb-edmund]] Jasper took in Edmund’s young widow, and "
        "Henry was born in Pembroke Castle on 28 January 1457.[[cite:pb-trust-henry]] When Jasper marched out of Wales in "
        "1461, the child in his care was the hope of the house of Tudor.",
        "## The Poet Who Kept Faith",
        "Of all the Welsh poets, Lewys Glyn Cothi was Jasper’s most loyal voice. He sided with Lancaster in the Wars of the "
        "Roses, and Jasper Tudor was his hero; after Mortimer’s Cross he became an outlaw for his devotion to Jasper. His zeal "
        "for Jasper came back strongly towards the end of his life, and prophecy grew in his poems. About 230 of his poems "
        "survive, much of them in his own hand.[[cite:pg-lewys-dwb]] The defeat on the Lugg did not silence the poets; it gave "
        "them a cause to sing for through the long years of waiting.",
        "## Twt Hill and the Last Stand in Gwynedd",
        "The war in Wales did not end with the battle in Herefordshire. In September 1461 Lord Herbert turned first on "
        "Pembroke, the strongest castle and the greatest prize. It had been victualled and manned for a long siege by Sir John "
        "Skydmore, but on 30 September he handed it to Herbert without a fight.[[cite:pb-evans-1461]] Jasper and the "
        "Lancastrians of the north took to the mountains of Eryri, and on 16 October 1461 they made a last stand at Twt Hill, "
        "just outside the walls of Caernarfon. The Yorkists won again, but Jasper escaped to Ireland. H. T. Evans thought it "
        "curious that this fight had escaped the notice of every historian of the Wars of the Roses, and Harlech held out for "
        "seven years more.[[cite:b3h-evans-twthill]]",
        "## Herbert and Vaughan",
        "Among Edward’s captains at Mortimer’s Cross, Evans names Sir William Herbert, Sir Walter Devereux and Sir Roger Vaughan, "
        "and says that Herbert and Vaughan above all could call on the loyalty of the Cymry. In the end the war "
        "took Sir Roger Vaughan of Tretower too: he fell to Jasper Tudor at Chepstow in 1471.[[cite:g72-evans-vaughan]] Evans saw in Owain the spirit of adventure and "
        "chivalry that sent the men of Wales abroad to win fame.[[cite:g20-evans-1461]] The jest at Hereford was the last word "
        "of that spirit, and his grandson’s crown, won from Pembroke and Brittany, was its answer.",
    ],
    cy=[
        "## Y bachgen a anwyd ym Mhenfro",
        "Achos bachgen bach ym Mhenfro, yn anad dim, oedd yr achos a gariodd Siasbar i Groes Mortimer. Roedd brawd hŷn Siasbar, "
        "Edmwnd Tudur, iarll Richmond, wedi priodi’r Arglwyddes Margaret Beaufort yn 1455. Bu farw yng Nghaerfyrddin ar 3 "
        "Tachwedd 1456 a’i gladdu ymhlith y Brodyr Llwydion yno, a ganwyd ei fab Harri wedi ei farw; canodd Lewys Glyn Cothi a "
        "Dafydd Nanmor ill dau farwnadau iddo.[[cite:g20-dwb-edmund]] Cymerodd Siasbar weddw ifanc Edmwnd i mewn, a ganwyd Harri "
        "yng Nghastell Penfro ar 28 Ionawr 1457.[[cite:pb-trust-henry]] Pan orymdeithiodd Siasbar allan o Gymru yn "
        "1461, y plentyn yn ei ofal oedd gobaith tŷ Tudur.",
        "## Y bardd a gadwodd ffydd",
        "O holl feirdd Cymru, Lewys Glyn Cothi oedd llais ffyddlonaf Siasbar. Ochrodd gyda Lancaster yn Rhyfeloedd y Rhosynnau, a "
        "Siasbar Tudur oedd ei arwr; wedi Croes Mortimer aeth yn herwr oherwydd ei ymroddiad i Siasbar. Dychwelodd ei sêl dros "
        "Siasbar yn gryf tua diwedd ei oes, a thyfodd y brud yn ei gerddi. Mae tua 230 o’i gerddi wedi goroesi, llawer ohonynt yn "
        "ei law ei hun.[[cite:pg-lewys-dwb]] Ni thawelodd y gorchfygiad ar lan Llugwy y beirdd; rhoddodd achos iddynt ganu drosto "
        "drwy flynyddoedd hir yr aros.",
        "## Twt Hill a’r safiad olaf yng Ngwynedd",
        "Ni ddaeth y rhyfel yng Nghymru i ben gyda’r frwydr yn Swydd Henffordd. Ym Medi 1461 trodd yr Arglwydd Herbert yn gyntaf "
        "ar Benfro, y castell cryfaf a’r wobr fwyaf. Roedd Syr John Skydmore wedi’i lenwi â bwyd a gwŷr ar gyfer gwarchae hir, "
        "ond ar 30 Medi trosglwyddodd ef i Herbert heb ymladd.[[cite:pb-evans-1461]] Ciliodd Siasbar a Lancastriaid y gogledd i "
        "fynyddoedd Eryri, ac ar 16 Hydref 1461 safasant am y tro olaf ar Dwt Hill, ychydig y tu allan i furiau Caernarfon. "
        "Enillodd yr Iorciaid eto, ond dihangodd Siasbar i Iwerddon. Credai H. T. Evans ei bod yn rhyfedd fod yr ymladd hwn wedi "
        "dianc rhag sylw pob hanesydd o Ryfeloedd y Rhosynnau, a daliodd Harlech allan am saith mlynedd arall.[[cite:b3h-evans-twthill]]",
        "## Herbert a Fychan",
        "Ymhlith capteiniaid Edward yng Nghroes Mortimer, mae Evans yn enwi Syr William Herbert, Syr Walter Devereux a Syr Roger "
        "Fychan, ac yn dweud mai Herbert a Fychan yn anad neb a allai alw ar deyrngarwch y Cymry. Yn y diwedd "
        "cymerodd y rhyfel Syr Roger Fychan o Dretŵr hefyd: syrthiodd i Siasbar Tudur yng Nghas-gwent yn 1471.[[cite:g72-evans-vaughan]] Gwelai Evans yn Owain yr ysbryd "
        "anturus a sifalrïaidd a yrrai wŷr Cymru dramor i ennill bri.[[cite:g20-evans-1461]] Y cellwair yn Henffordd oedd gair olaf "
        "yr ysbryd hwnnw, a choron ei ŵyr, a enillwyd o Benfro a Llydaw, oedd ei ateb.",
    ],
)

# ================================================================ events: The History of the Britons
ADD["event:The History of the Britons"] = dict(
    en=[
        "## The Pupil of Elfoddw",
        "Whoever gathered the History, the book itself names the scholar he learned from. Nennius calls himself ‘Elvodugi "
        "discipulus’, the pupil of Elfoddw, and calls his master ‘episcopus sanctissimus’, a most holy bishop. Elfoddw is "
        "famous for bringing the Welsh Church to the Roman Easter in 768, and when he died in 809 the record called him chief "
        "bishop in the land of Gwynedd.[[cite:pk-elfoddw-dwb]] J. E. Lloyd saw the change of Easter as the victory of a "
        "scholar, and noted that Nennius shows his master to have been a student of the works of Bede.[[cite:bk3-lloyd-easter]] "
        "The History came out of a learned school in Gwynedd.",
        "## The Court of Merfyn Frych",
        "It was a new royal house that the book served. Merfyn Frych was the son of Gwriad, probably a lord of the Isle of Man, "
        "and of Ethyllt, a princess of Gwynedd. In 825 he became king in Anglesey, and later he seems to have won the cantrefs "
        "of the mainland, joining the inheritances of the last of the line of Cunedda in Gwynedd. He married Nest, daughter of "
        "Cadell ap Brochwel of Powys, and their son was Rhodri Mawr.[[cite:g3c-dwb-merfyn]] A king who joined old kingdoms "
        "together had good reason to value a book that told the whole story of the Britons.",
        "## Cunedda and the Kings of the North",
        "That story reaches back to the founder of Gwynedd. The History records that Maelgwn reigned among the Britons in "
        "Gwynedd because his great-great-grandfather Cunedda had come with his twelve sons from Manaw Gododdin, a hundred and "
        "forty-six years before, and driven out the Irish with great slaughter, so that they never came back. It adds that "
        "the sons of Liethali, who had held Dyfed, Gŵyr and Cydweli, were expelled by Cunedda and his sons.[[cite:b3a-hb-cunedda]]",
        "It remembers, too, the Britons of the north who fought the Angles. Against Hussa fought four kings, Urien, Rhydderch, "
        "Gwallawg and Morgant, and Urien once shut the enemy up for three days and three nights in the island of Metcaut. When "
        "Edwin of Northumbria was baptised with twelve thousand of his people, it says, it was Rhun son of Urien who baptised "
        "them.[[cite:g29-hb-urien]]",
        "## Dinas Emrys in the Ground",
        "The History’s place in Gwynedd can still be seen at Dinas Emrys, the hill above the Gwynant valley where it sets "
        "Vortigern’s tower. Coflein records a stone-walled fort on the rock, reached through three gates in three lines of "
        "walls, with a stone keep on the summit built by a prince of Gwynedd at the end of the twelfth century.[[cite:lp-dinasemrys-coflein]] "
        "When H. N. Savory dug there in 1954 to 1956, he found that some of the ramparts were raised about the middle of the "
        "fifth century, ‘in the time of Vortigern and Aurelius Ambrosianus’, with fine late Roman glass and a sherd stamped "
        "with the Chi-Rho, so far as is known unique in the British Isles.[[cite:hf-savory-dinasemrys]] The book of Merfyn’s "
        "fourth year had set its story on a hill where the Britons truly lived in the age it told of.",
    ],
    cy=[
        "## Disgybl Elfoddw",
        "Pwy bynnag a gasglodd yr Historia, mae’r llyfr ei hun yn enwi’r ysgolhaig y dysgodd ganddo. Mae Nennius yn ei alw’i hun yn "
        "‘Elvodugi discipulus’, disgybl Elfoddw, ac yn galw’i athro’n ‘episcopus sanctissimus’, esgob sancteiddiaf. Mae Elfoddw’n "
        "enwog am ddwyn yr Eglwys yng Nghymru at y Pasg Rhufeinig yn 768, a phan fu farw yn 809 galwodd y cofnod ef yn brif esgob "
        "gwlad Gwynedd.[[cite:pk-elfoddw-dwb]] Gwelai J. E. Lloyd newid y Pasg fel buddugoliaeth ysgolhaig, a nododd fod Nennius yn "
        "dangos bod ei athro’n fyfyriwr gweithiau Beda.[[cite:bk3-lloyd-easter]] O ysgol ddysgedig yng Ngwynedd y daeth yr Historia.",
        "## Llys Merfyn Frych",
        "Tŷ brenhinol newydd oedd yr un a wasanaethai’r llyfr. Roedd Merfyn Frych yn fab i Wriad, arglwydd o Ynys Manaw yn ôl pob "
        "tebyg, ac i Ethyllt, tywysoges o Wynedd. Yn 825 daeth yn frenin ym Môn, ac yn ddiweddarach mae’n ymddangos iddo ennill "
        "cantrefi’r tir mawr, gan uno etifeddiaethau’r olaf o linach Cunedda yng Ngwynedd. Priododd Nest, merch Cadell ap Brochwel "
        "o Bowys, a’u mab hwy oedd Rhodri Mawr.[[cite:g3c-dwb-merfyn]] Roedd gan frenin a unodd hen deyrnasoedd reswm da i "
        "drysori llyfr a adroddai holl hanes y Brythoniaid.",
        "## Cunedda a brenhinoedd y Gogledd",
        "Mae’r hanes hwnnw’n cyrraedd yn ôl at sylfaenydd Gwynedd. Dywed yr Historia i Faelgwn deyrnasu ymhlith y Brythoniaid yng "
        "Ngwynedd am fod ei hen hen daid Cunedda wedi dod gyda’i ddeuddeg mab o Fanaw Gododdin, gant pedwar deg a chwech o "
        "flynyddoedd ynghynt, a gyrru’r Gwyddelod allan â lladdfa fawr, fel na ddaethant byth yn ôl. Ychwanega i feibion Liethali, a "
        "ddaliasai Ddyfed, Gŵyr a Chydweli, gael eu gyrru allan gan Gunedda a’i feibion.[[cite:b3a-hb-cunedda]]",
        "Mae’n cofio hefyd Frythoniaid y Gogledd a ymladdodd yn erbyn yr Eingl. Yn erbyn Hussa ymladdodd pedwar brenin, Urien, "
        "Rhydderch, Gwallawg a Morgant, ac unwaith caeodd Urien y gelyn i mewn am dri diwrnod a thair noson ar ynys Metcaut. Pan "
        "fedyddiwyd Edwin o Northumbria gyda deuddeng mil o’i bobl, meddai, Rhun fab Urien a’u bedyddiodd.[[cite:g29-hb-urien]]",
        "## Dinas Emrys yn y ddaear",
        "Gellir gweld lle’r Historia yng Ngwynedd o hyd yn Ninas Emrys, y bryn uwchben dyffryn Gwynant lle mae’n gosod tŵr "
        "Gwrtheyrn. Mae Coflein yn cofnodi caer â muriau cerrig ar y graig, a gyrhaeddir drwy dri phorth mewn tair llinell o furiau, "
        "gyda gorthwr carreg ar y copa a godwyd gan un o dywysogion Gwynedd ar ddiwedd y ddeuddegfed ganrif.[[cite:lp-dinasemrys-coflein]] "
        "Pan gloddiodd H. N. Savory yno rhwng 1954 a 1956, cafodd fod rhai o’r rhagfuriau wedi’u codi tua chanol y bumed ganrif, ‘in "
        "the time of Vortigern and Aurelius Ambrosianus’, gyda gwydr Rhufeinig hwyr cain a darn o lestr wedi’i stampio â’r Chi-Rho, "
        "unigryw yn Ynysoedd Prydain hyd y gwyddys.[[cite:hf-savory-dinasemrys]] Roedd llyfr pedwaredd flwyddyn Merfyn wedi gosod ei "
        "hanes ar fryn lle bu’r Brythoniaid yn wir yn byw yn yr oes yr adroddai amdani.",
    ],
)

# ================================================================ events: The Annals of Wales
ADD["event:The Annals of Wales"] = dict(
    en=[
        "## The Chronicle of Mynyw",
        "Read closely, the Annals show again and again where they were kept, for the house of Dewi runs all through them. "
        "Under 458 they record that ‘St. David is born in the thirtieth year after Patrick left Menevia’, and under 601 the "
        "death of ‘bishop David of Moni Iudeorum’. In 645 came ‘the hammering of the region of Dyfed, when the monastery of "
        "David was burnt’, and in 810 ‘Mynyw burnt’. They note the death in 831 of Sadyrnfyw Hael of Mynyw, and in 840 that "
        "‘Nobis the bishop ruled Mynyw’.[[cite:b3b-ac-mynyw]] David Dumville describes the whole family of these chronicles as "
        "stemming from a text compiled from many sources at Mynyw, presumably St Davids, not later than the tenth "
        "century.[[cite:td2711c-dumville]]",
        "## The Battle That Is Not There",
        "A missing entry helps to date the work. Egerton Phillimore, who printed the oldest text in 1888, noticed that the "
        "years are written out as far as 977, but that the last event is the death of Rhodri ab Hywel Dda in 954. The battle "
        "of Llanrwst, fought in 954 between the sons of Idwal and the sons of Hywel Dda, is left out by an annalist who seems to "
        "have taken the side of Hywel’s family, and that silence, Phillimore argued, shows that the Annals were finished in 954 "
        "or 955. He printed the Annals and the pedigrees together because both are found only in this one manuscript, both "
        "were made at the same time and very probably by the same person, and both deal with the same people and "
        "events.[[cite:td2711c-phil-make]]",
        "## A Book That Travelled",
        "The manuscript that keeps them has had a long journey of its own. Lloyd notes that Harley 3859 once belonged to the "
        "abbey of Montauban in the south of France, and that it was copied from an older book in the Hiberno-Saxon hand of the "
        "end of the tenth century, with the Welsh names all in their Old Welsh form. He called it ‘a tenth-century "
        "contribution to the history of Wales’, its annals and pedigrees ‘of high value’.[[cite:f21c-lloyd1-annals]] Dumville "
        "adds that from the fourteenth century to the early eighteenth it was in "
        "Italy.[[cite:td2711c-dumville]]",
        "The later versions kept growing in Wales itself. Beside the death of Maelgwn in the great mortality of 547, the B "
        "text, of about 1300 and probably from Neath, adds words in Cymraeg: ‘hir hun wailgun en llis Ros’, the long sleep of "
        "Maelgwn in the court of Rhos, and ‘tunc fuit lallwelen’, then was the yellow plague.[[cite:dv-gough]] John Williams ab "
        "Ithel, editing the Annals in 1860, called them ‘perhaps, the oldest chronicle of Welsh affairs’.[[cite:ai-annales]] "
        "From the scribes of Mynyw in the reign of Owain ap Hywel Dda to the monks of Neath, the Cymry kept their own record of "
        "their own years.",
    ],
    cy=[
        "## Cronicl Mynyw",
        "O’u darllen yn ofalus, mae’r Annales yn dangos dro ar ôl tro ble y’u cadwyd, oherwydd mae tŷ Dewi’n rhedeg drwyddynt i gyd. "
        "Dan 458 maent yn cofnodi geni ‘St. David … in the thirtieth year after Patrick left Menevia’, a than 601 farw ‘bishop "
        "David of Moni Iudeorum’. Yn 645 daeth ‘morthwylio gwlad Dyfed, pan losgwyd mynachlog Dewi’, ac yn 810 ‘llosgi Mynyw’. "
        "Maent yn nodi marw Sadyrnfyw Hael o Fynyw yn 831, ac yn 840 mai ‘Nobis yr esgob a lywodraethai Fynyw’.[[cite:b3b-ac-mynyw]] "
        "Mae David Dumville yn disgrifio holl deulu’r croniclau hyn fel rhai sy’n tarddu o destun a gasglwyd o ffynonellau lawer ym "
        "Mynyw, Tyddewi yn ôl pob tebyg, heb fod yn hwyrach na’r ddegfed ganrif.[[cite:td2711c-dumville]]",
        "## Y frwydr nad yw yno",
        "Mae cofnod coll yn helpu i ddyddio’r gwaith. Sylwodd Egerton Phillimore, a argraffodd y testun hynaf yn 1888, fod y "
        "blynyddoedd wedi’u hysgrifennu cyn belled â 977, ond mai’r digwyddiad olaf yw marw Rhodri ab Hywel Dda yn 954. Gadewir "
        "brwydr Llanrwst, a ymladdwyd yn 954 rhwng meibion Idwal a meibion Hywel Dda, allan gan groniclydd sy’n ymddangos fel pe bai "
        "o blaid teulu Hywel, a dengys y tawelwch hwnnw, dadleuai Phillimore, i’r Annales gael eu gorffen yn 954 neu 955. Argraffodd "
        "yr Annales a’r achau gyda’i gilydd am mai yn yr un llawysgrif hon yn unig y ceir y ddau, am iddynt gael eu llunio yr un "
        "pryd a chan yr un person yn ôl pob tebyg, ac am fod y ddau’n ymdrin â’r un bobl a’r un digwyddiadau.[[cite:td2711c-phil-make]]",
        "## Llyfr a deithiodd",
        "Bu taith hir gan y llawysgrif sy’n eu cadw. Mae Lloyd yn nodi i Harley 3859 berthyn ar un adeg i abaty Montauban yn ne "
        "Ffrainc, a’i bod wedi’i chopïo o lyfr hŷn yn y llaw Hiberno-Sacsonaidd o ddiwedd y ddegfed ganrif, gyda’r enwau Cymraeg i "
        "gyd yn eu ffurf Hen Gymraeg. Galwodd hi’n ‘a tenth-century contribution to the history of Wales’, ei hannales a’i hachau’n "
        "‘of high value’.[[cite:f21c-lloyd1-annals]] Ychwanega Dumville iddi fod yn yr Eidal o’r bedwaredd ganrif ar ddeg hyd "
        "ddechrau’r ddeunawfed.[[cite:td2711c-dumville]]",
        "Parhâi’r fersiynau diweddarach i dyfu yng Nghymru ei hun. Wrth ymyl marw Maelgwn yn y farwolaeth fawr yn 547, mae testun B, "
        "o tua 1300 ac o Gastell-nedd yn ôl pob tebyg, yn ychwanegu geiriau Cymraeg: ‘hir hun wailgun en llis Ros’, a ‘tunc fuit "
        "lallwelen’, yna y bu’r fad felen.[[cite:dv-gough]] Galwodd John Williams ab Ithel, wrth olygu’r Annales yn 1860, hwy’n "
        "‘perhaps, the oldest chronicle of Welsh affairs’.[[cite:ai-annales]] O ysgrifwyr Mynyw yn nheyrnasiad Owain "
        "ap Hywel Dda i fynaich Castell-nedd, cadwodd y Cymry eu cofnod eu hunain o’u blynyddoedd eu hunain.",
    ],
)

# ================================================================ events: The hillfort tribes
ADD["event:The hillfort tribes"] = dict(
    en=[
        "## Older Roots on the Hills",
        "The forts of the four peoples did not spring up all at once, and on some hills the work began long before the Iron "
        "Age. Penycloddiau, high on the Clwydian Range at 440 metres, is the largest hillfort in Wales. The Liverpool field "
        "school dug there from 2012 to 2018 and found an oak palisade of the twelfth to tenth centuries BC, then a rampart of "
        "timber and stone that was burned in about 820 BC, and later stone ramparts, with a house platform of the second "
        "century BC.[[cite:e3-penycloddiau]] At Ffridd Faldwyn above Montgomery, digs in 1937 to 1939 found people living on "
        "the hill in the Neolithic, before the four phases of its Iron Age defences.[[cite:t3b-coflein-ffriddfaldwyn]]",
        "## Towns on the Mountain Tops",
        "Some of these places were true hill towns. On the easternmost ridge of Mynydd Preseli, Foel Drygarn holds at least "
        "227 levelled house platforms, and perhaps nearly 270; its three great Bronze Age cairns on the summit were never "
        "robbed for stone, even with hundreds of houses round them.[[cite:g03-coflein-foeldrygarn]] Y Gaer Fawr on Garn Goch, "
        "above the Tywi, is one of the largest hillforts in Wales, 720 metres long, with about 1,700 metres of rampart, two "
        "main gates and at least six small postern gates.[[cite:g73-coflein-garngoch]]",
        "In the north, Caer Seion crowns Conwy Mountain above the mouth of the Conwy. A single stone rampart, 3 to 4 metres "
        "thick, encloses about six acres and more than fifty round houses, and a later citadel at its west end has walls nearly "
        "5 metres thick. Its diggers in 1951 and 1952 found saddle querns for grinding corn, spindle whorls for spinning and "
        "a store of sling stones.[[cite:csn-her]]",
        "## Masterpieces and Cattle Folds",
        "The builders were skilled. Pen Dinas, on its coastal hill where the Rheidol and the Ystwyth meet at Aberystwyth, is "
        "the largest Iron Age hillfort in Ceredigion. Digs of 1933 to 1937 found a first fort on the north summit and then, "
        "perhaps around 400 to 300 BC, a new fort on the higher south summit, and Coflein calls it, at its height in the last "
        "decades before Christ, a masterpiece of Iron Age architecture and engineering.[[cite:g02-coflein-pendinas]]",
        "Their use was remembered long after. Above the Vale of Edeyrnion, the great stone-walled fort of Caer Drewyn looks "
        "down over the meeting of the valleys north of Corwen, with fine in-turned stone gateways. In the seventeenth century "
        "the scholar Edward Lhwyd called it the ‘place where they kept their cattle in war time’, and in the Middle Ages it "
        "served as a hafod, a summer farm.[[cite:lp-caerdrewyn-coflein]] From the Preseli to the Clwydian hills, these were the "
        "homes, the stores and the strongholds from which the Britons of Wales would meet the legions of Rome.",
    ],
    cy=[
        "## Gwreiddiau hŷn ar y bryniau",
        "Ni chododd caerau’r pedair cenedl i gyd ar unwaith, ac ar rai bryniau dechreuodd y gwaith ymhell cyn Oes yr Haearn. "
        "Penycloddiau, yn uchel ar Fryniau Clwyd ar 440 metr, yw’r fryngaer fwyaf yng Nghymru. Bu ysgol faes Lerpwl yn cloddio yno o "
        "2012 i 2018 a chafodd balis derw o’r ddeuddegfed i’r ddegfed ganrif CC, yna ragfur o goed a cherrig a losgwyd tua 820 CC, "
        "a rhagfuriau cerrig diweddarach, gyda llwyfan tŷ o’r ail ganrif CC.[[cite:e3-penycloddiau]] Yn Ffridd Faldwyn uwchben "
        "Trefaldwyn, cafodd cloddio rhwng 1937 a 1939 fod pobl yn byw ar y bryn yn Oes Newydd y Cerrig, cyn pedwar cyfnod ei "
        "amddiffynfeydd o Oes yr Haearn.[[cite:t3b-coflein-ffriddfaldwyn]]",
        "## Trefi ar bennau’r mynyddoedd",
        "Roedd rhai o’r lleoedd hyn yn drefi bryn go iawn. Ar gefnen fwyaf dwyreiniol Mynydd Preseli, mae Foel Drygarn yn dal o "
        "leiaf 227 o lwyfannau tai wedi’u lefelu, ac efallai bron i 270; ni ysbeiliwyd ei thair carnedd fawr o’r Oes Efydd ar y "
        "copa am gerrig erioed, er bod cannoedd o dai o’u cwmpas.[[cite:g03-coflein-foeldrygarn]] Mae Y Gaer Fawr ar Garn Goch, uwchben "
        "y Tywi, yn un o fryngaerau mwyaf Cymru, 720 metr o hyd, gyda thua 1,700 metr o ragfur, dau brif borth ac o leiaf chwe "
        "phorth bach cefn.[[cite:g73-coflein-garngoch]]",
        "Yn y gogledd, mae Caer Seion yn coroni Mynydd y Dref uwchben aber afon Conwy. Mae un rhagfur cerrig, 3 i 4 metr o drwch, yn "
        "amgáu tua chwe erw a mwy na hanner cant o dai crwn, ac mae gan gadarnle diweddarach yn ei phen gorllewinol furiau bron i 5 "
        "metr o drwch. Cafodd ei chloddwyr yn 1951 a 1952 freuanau cyfrwy i falu ŷd, troellau gwerthyd i nyddu a stôr o gerrig "
        "ffon dafl.[[cite:csn-her]]",
        "## Campweithiau a chorlannau gwartheg",
        "Roedd yr adeiladwyr yn fedrus. Pen Dinas, ar ei fryn ar y glannau lle mae’r Rheidol a’r Ystwyth yn cwrdd yn Aberystwyth, "
        "yw bryngaer fwyaf Oes yr Haearn yng Ngheredigion. Cafodd cloddio rhwng 1933 a 1937 gaer gyntaf ar y copa gogleddol ac yna, "
        "tua 400 i 300 CC efallai, gaer newydd ar y copa deheuol uwch, ac mae Coflein yn ei galw, ar ei hanterth yn y degawdau olaf "
        "cyn Crist, yn gampwaith o bensaernïaeth a pheirianneg Oes yr Haearn.[[cite:g02-coflein-pendinas]]",
        "Cofiwyd eu defnydd ymhell wedyn. Uwchben Dyffryn Edeirnion, mae caer fawr Caer Drewyn â’i muriau cerrig yn edrych i lawr "
        "dros gyfarfod y dyffrynnoedd i’r gogledd o Gorwen, gyda phyrth cerrig cain yn troi i mewn. Yn yr ail ganrif ar bymtheg "
        "galwodd yr ysgolhaig Edward Lhwyd hi’n ‘place where they kept their cattle in war time’, ac yn yr Oesoedd Canol "
        "gwasanaethai fel hafod.[[cite:lp-caerdrewyn-coflein]] O’r Preseli i Fryniau Clwyd, dyma’r cartrefi, y storfeydd a’r "
        "cadarnleoedd y byddai Brythoniaid Cymru’n wynebu llengoedd Rhufain ohonynt.",
    ],
)

# ================================================================ events: Victory at Hyddgen
ADD["event:Victory at Hyddgen"] = dict(
    en=[
        "## The Harsh Laws of 1401",
        "Hyddgen was fought in the shadow of new laws made against the Cymry that spring. Adam of Usk, one of the few lay "
        "chroniclers of the age, was himself at the Parliament of 1401 and heard ‘many harsh things’ to be put in force against "
        "the Cymry, among them that they should not marry with the English, nor gather wealth, nor dwell in England. The gifts "
        "gathered for the bards were forbidden, and no meetings of the Cymry were to be held without leave.[[cite:wi-brad-1401laws]] "
        "Owain’s answer came on the mountain that summer.",
        "## How the Story Came Down",
        "The Welsh account of the battle has its own history. The Annals of Owain Glyn Dŵr are kept in National Library of "
        "Wales MS 135, written between 1556 and 1564 by the poet Gruffudd Hiraethog and believed to rest on a manuscript of "
        "1422. In its English they say that Owain ‘rose with 120 reckless men’, and that 1,500 men of the lowlands of "
        "Ceredigion, Rhos and Penfro came to the mountain to seize him, and that ‘no sooner did the English troops turn their "
        "backs in flight than 200 of them were slain’.[[cite:b3h-ogs-hyddgen-annals]]",
        "A. G. Bradley, writing in 1901, told it with fire. Owain, he says, was camped on the summit of Mynydd Hyddgant, "
        "surrounded by three times his number, when he put himself at the head of his men and attacked with such fury that he "
        "and most of his band broke through, leaving two hundred of the enemy dead on the slope. ‘This personal feat of arms,’ "
        "Bradley wrote, ‘was worth five thousand men to Owen.’[[cite:b3h-brad-hyddgen]]",
        "## The Summer and Autumn After",
        "Victory carried Owain out of the hills. That summer, Bradley tells, he swept down the Severn valley, burning "
        "Montgomery, as far as Welshpool under the red castle of Powys.[[cite:b3h-brad-hyddgen]] In October Henry IV led a "
        "great army through Wales and made Strata Florida his headquarters, while Owain always drew back to the mountains and "
        "captured the horses and tents of the Prince of Wales.[[cite:b3h-wylie-1401]] Adam of Usk adds that by the autumn all "
        "North Wales, Cardigan and Powys were siding with Owain, and that the commons of Cardigan, when they were pardoned, were "
        "allowed to use the Cymraeg tongue. On 2 November, before Caernarfon, Owain unfurled his standard, a golden dragon on a "
        "white field.[[cite:b3h-usk-1401]]",
        "That year too he wrote to the king of Scotland as a prince to a kinsman, telling how the line of Camber ‘reigned "
        "royally down to Cadwalladar, who was the last crowned king of my people, and from whom I, your simple cousin, am "
        "descended in direct line’.[[cite:g29-usk-1401]] Only months after the fight on Pumlumon, the leader of a small band "
        "was speaking for the whole nation, and that was the true victory of Hyddgen.",
    ],
    cy=[
        "## Cyfreithiau caled 1401",
        "Ymladdwyd Hyddgen yng nghysgod cyfreithiau newydd a wnaed yn erbyn y Cymry y gwanwyn hwnnw. Roedd Adda o Frynbuga, un o’r "
        "ychydig groniclwyr lleyg yn yr oes, ei hun yn Senedd 1401 a chlywodd ‘many harsh things’ i’w gweithredu yn erbyn y Cymry, "
        "yn eu plith na chaent briodi â’r Saeson, na chasglu cyfoeth, na thrigo yn Lloegr. Gwaharddwyd y rhoddion a gesglid i’r "
        "beirdd, ac nid oedd cyfarfodydd i’w cynnal gan y Cymry heb ganiatâd.[[cite:wi-brad-1401laws]] Daeth ateb Owain ar y mynydd "
        "yr haf hwnnw.",
        "## Sut y daeth yr hanes i lawr",
        "Mae gan yr hanes Cymreig am y frwydr ei hanes ei hun. Cedwir Annales Owain Glyndŵr yn Llawysgrif 135 Llyfrgell Genedlaethol "
        "Cymru, a ysgrifennwyd rhwng 1556 a 1564 gan y bardd Gruffudd Hiraethog ac y credir ei bod yn seiliedig ar lawysgrif o "
        "1422. Yn ei geiriau Saesneg dywedant i Owain ‘rise with 120 reckless men’, ac i 1,500 o wŷr iseldir Ceredigion, Rhos a "
        "Phenfro ddod i’r mynydd i’w ddal, ac ‘no sooner did the English troops turn their backs in flight than 200 of them were "
        "slain’.[[cite:b3h-ogs-hyddgen-annals]]",
        "Adroddodd A. G. Bradley, yn ysgrifennu yn 1901, yr hanes gydag angerdd. Roedd Owain, meddai, yn gwersylla ar gopa Mynydd "
        "Hyddgant, wedi’i amgylchynu gan dair gwaith ei nifer, pan roddodd ei hun ar ben ei wŷr ac ymosod mor ffyrnig nes iddo ef a’r "
        "rhan fwyaf o’i fintai dorri drwodd, gan adael dau gant o’r gelyn yn farw ar y llethr. ‘This personal feat of arms,’ "
        "ysgrifennodd Bradley, ‘was worth five thousand men to Owen.’[[cite:b3h-brad-hyddgen]]",
        "## Yr haf a’r hydref wedyn",
        "Cariodd y fuddugoliaeth Owain allan o’r bryniau. Yr haf hwnnw, medd Bradley, ysgubodd i lawr dyffryn Hafren, gan losgi "
        "Trefaldwyn, cyn belled â’r Trallwng dan gastell coch Powys.[[cite:b3h-brad-hyddgen]] Ym mis Hydref arweiniodd Harri IV fyddin "
        "fawr drwy Gymru a gwneud Ystrad Fflur yn bencadlys iddo, tra ciliai Owain bob amser i’r mynyddoedd a chipio meirch a "
        "phebyll Tywysog Cymru.[[cite:b3h-wylie-1401]] Ychwanega Adda o Frynbuga fod holl Ogledd Cymru, Ceredigion a Phowys erbyn yr "
        "hydref yn ochri ag Owain, ac i werin Ceredigion, pan gawsant bardwn, gael caniatâd i ddefnyddio’r iaith Gymraeg. Ar 2 "
        "Tachwedd, gerbron Caernarfon, dadlennodd Owain ei faner, draig aur ar faes gwyn.[[cite:b3h-usk-1401]]",
        "Y flwyddyn honno hefyd ysgrifennodd at frenin yr Alban fel tywysog at gâr, gan adrodd sut y bu i linach Camber ‘reign "
        "royally down to Cadwalladar, who was the last crowned king of my people, and from whom I, your simple cousin, am "
        "descended in direct line’.[[cite:g29-usk-1401]] Ychydig fisoedd wedi’r ymladd ar Bumlumon, roedd arweinydd mintai fechan "
        "yn llefaru dros yr holl genedl, a dyna wir fuddugoliaeth Hyddgen.",
    ],
)

# ================================================================ events: The Book of Iorwerth
ADD["event:The Book of Iorwerth"] = dict(
    en=[
        "## The Law in Llywelyn’s Gwynedd",
        "Iorwerth’s book belongs to the years when Gwynedd was at its strongest, and its pages fit the Wales of the two "
        "Llywelyns. J. E. Lloyd wrote that while Llywelyn the Great bargained and fought with the king and the March, ‘the "
        "realms of Gwynedd and Powys lay in profoundest peace’, and ‘Welsh literature, law and religion quietly prospered’. "
        "When Llywelyn took the style of prince of Aberffraw and lord of Snowdon, he was claiming the first place among the "
        "rulers of Wales, for the law of Gwynedd held that gold was paid as sarhad to no one but the king of "
        "Aberffraw.[[cite:dw-lloyd-rule]] In this way the law of Gwynedd stood behind the claims of its princes.",
        "## When Books in Cymraeg Crowd In",
        "The Book of Iorwerth was written down at the very moment when books in Cymraeg began to multiply. Daniel Huws shows "
        "that for over three hundred years after the englynion added to the Cambridge Juvencus, the manuscripts offer little "
        "writing in Cymraeg of any length. Then, around the middle of the thirteenth century, books in Cymraeg ‘crowd in’: over fifty "
        "survive from about 1250 to 1350, better made than most later ones. The Black Book of Chirk, besides its law, carries "
        "early poetry added to its pages.[[cite:bk3-huws-five]] Beside it stands Llyfr Colan, Peniarth MS 30, of the middle "
        "of the century, a version of the law of Hywel Dda in Cymraeg written by a single scribe on ninety leaves of "
        "vellum.[[cite:fin3-nlw-colan]] A study in the journal of the National Library of Wales finds that the hand of the Chirk book is close to that of the first part "
        "of Peniarth 30.[[cite:grant-chirk]]",
        "## The Poets in the Law",
        "The law of Gwynedd found a place for the poets as well as for the judges. In the Venedotian Code, when a song is "
        "wanted in the hall, the chaired bard begins: his first song is of God, and his second of the king who owns the "
        "palace, and after him the bard of the household sings three songs. When the queen wishes for a song, the household "
        "bard sings to her in a low voice, so that the hall is not disturbed.[[cite:t29a-laws-bards]]",
        "Lloyd explains the two offices. The bardd teulu was one of the twenty-four officers of the court, and before the "
        "household troops arrayed for battle he sang ‘The Monarchy of Pictland’. The pencerdd, the chief poet, was head of the "
        "whole bardic community of the kingdom; the sign of his authority was the chair, won in a contest of poetry, and the "
        "king gave him a harp. Unlike the winner of a chair at the National Eisteddfod, Lloyd adds, the pencerdd held his place "
        "for life.[[cite:ct-lloyd-pencerdd]]",
        "## The Law After the Princes",
        "The law outlived the princes who had kept it. In Ceredigion, Rhydderch ab Ieuan Llwyd of Glyn Aeron served as "
        "dosbarthwr, a judge of Welsh law, between 1380 and 1392, and the poet Gruffudd Llwyd said that he gave the law ‘in "
        "every language’.[[cite:bk3b-dwb-rhydderch]] Long after Iorwerth, the law of Hywel was still being given "
        "by Welshmen in the courts of Wales.",
    ],
    cy=[
        "## Y gyfraith yng Ngwynedd Llywelyn",
        "Perthyn llyfr Iorwerth i’r blynyddoedd pan oedd Gwynedd ar ei chryfaf, ac mae ei dudalennau’n gweddu i Gymru’r ddau "
        "Lywelyn. Ysgrifennodd J. E. Lloyd, tra bargeiniai Llywelyn Fawr ac yr ymladdai â’r brenin a’r Mers, fod ‘the realms of "
        "Gwynedd and Powys lay in profoundest peace’, a bod ‘Welsh literature, law and religion quietly prospered’. Pan gymerodd "
        "Llywelyn y teitl tywysog Aberffraw ac arglwydd Eryri, roedd yn hawlio’r lle cyntaf ymhlith llywodraethwyr Cymru, oherwydd "
        "daliai cyfraith Gwynedd na thelid aur yn sarhad i neb ond brenin Aberffraw.[[cite:dw-lloyd-rule]] Fel hyn safai cyfraith "
        "Gwynedd y tu ôl i hawliau ei thywysogion.",
        "## Pan dyrr llyfrau Cymraeg i mewn",
        "Ysgrifennwyd Llyfr Iorwerth yr union adeg pan ddechreuodd llyfrau Cymraeg amlhau. Dengys Daniel Huws nad yw’r llawysgrifau, am "
        "dros dri chan mlynedd wedi’r englynion a ychwanegwyd at Juvencus Caergrawnt, yn cynnig fawr o ysgrifennu Cymraeg o unrhyw "
        "hyd. Yna, tua chanol y drydedd ganrif ar ddeg, mae llyfrau Cymraeg yn ‘crowd in’: mae dros hanner cant wedi goroesi o tua "
        "1250 i 1350, wedi’u gwneud yn well na’r rhan fwyaf o rai diweddarach. Mae Llyfr Du’r Waun, yn ogystal â’i gyfraith, yn "
        "cario barddoniaeth gynnar a ychwanegwyd at ei dudalennau.[[cite:bk3-huws-five]] Wrth ei ochr saif Llyfr Colan, Peniarth MS "
        "30, o ganol y ganrif, fersiwn o gyfraith Hywel Dda yn Gymraeg a ysgrifennwyd gan un copïydd ar naw deg o ddail "
        "memrwn.[[cite:fin3-nlw-colan]] Mae astudiaeth yng nghylchgrawn Llyfrgell Genedlaethol Cymru yn canfod bod llaw llyfr y Waun yn agos at law rhan gyntaf Peniarth "
        "30.[[cite:grant-chirk]]",
        "## Y beirdd yn y gyfraith",
        "Cafodd cyfraith Gwynedd le i’r beirdd yn ogystal ag i’r ynadon. Yng Nghod Gwynedd, pan ddymunir cân yn y neuadd, y bardd "
        "cadeiriog sy’n dechrau: ei gân gyntaf am Dduw, a’r ail am y brenin biau’r llys, ac ar ei ôl ef mae bardd teulu’n canu tair "
        "cân. Pan ddymuna’r frenhines gân, mae bardd teulu’n canu iddi’n isel, rhag aflonyddu ar y neuadd.[[cite:t29a-laws-bards]]",
        "Mae Lloyd yn egluro’r ddwy swydd. Roedd bardd teulu’n un o bedwar swyddog ar hugain y llys, a cherbron y teulu arfog yn "
        "barod i’r gad canai’r gân a eilw Lloyd yn ‘The Monarchy of Pictland’. Y pencerdd oedd pennaeth holl gymdeithas y beirdd yn y deyrnas; arwydd ei "
        "awdurdod oedd y gadair, a enillid mewn ymryson barddol, a rhoddai’r brenin delyn iddo. Yn wahanol i enillydd cadair yr "
        "Eisteddfod Genedlaethol, ychwanega Lloyd, daliai’r pencerdd ei le am ei oes.[[cite:ct-lloyd-pencerdd]]",
        "## Y gyfraith wedi’r tywysogion",
        "Goroesodd y gyfraith y tywysogion a’i cadwodd. Yng Ngheredigion, gwasanaethodd Rhydderch ab Ieuan Llwyd o Lyn Aeron fel "
        "dosbarthwr, ynad cyfraith Cymru, rhwng 1380 a 1392, a dywedodd y bardd Gruffudd Llwyd iddo roi’r gyfraith ‘ym mhob "
        "iaith’.[[cite:bk3b-dwb-rhydderch]] Ymhell wedi Iorwerth, roedd cyfraith Hywel yn dal i gael ei rhoi gan Gymry yn "
        "llysoedd Cymru.",
    ],
)

# ================================================================ people: Bleddyn ap Cynfyn
ADD["person:bleddyn-ap-cynfyn"] = dict(
    en=[
        "## The Chronicler of Llanbadarn",
        "The warm words that end Bleddyn’s story were not written by a stranger. J. E. Lloyd showed that the house of Bleddyn "
        "had a chronicler of its own: the cleric of Llanbadarn Fawr whose record now lies within Brut y Tywysogion, a man with "
        "a particular kindness for the family and a special pride in what it did. In Lloyd’s English, the chronicle calls "
        "Bleddyn ‘the mildest and most clement of kings’, who ‘did injury to none, save when insulted’, ‘the delight of all "
        "lands, open-handed to all, terrible in war, but in peace beloved’.[[cite:f21a-lloyd2-bleddyn]]",
        "Lloyd judged that Bleddyn had ruled for twelve years ‘not ingloriously’, holding his crown at Mechain in 1070 and "
        "working to check the power of the Normans in the west. He belonged, Lloyd wrote, to the gentle and high-minded kind "
        "of ruler seen in Hywel Dda, and the chronicle’s praise preserves, no doubt, a record kept at the time at "
        "Llanbadarn.[[cite:f15c-lloyd2-bleddyn]] It was fitting that a king who had amended the law of Hywel should be "
        "remembered in Hywel’s likeness.",
        "## Cadwgan, His Son",
        "Among the sons who carried on the fight was Cadwgan ap Bleddyn. In 1094 "
        "he beat the Normans at Coed Yspwys. In 1098 he stood with Gruffudd ap Cynan in the defence of Anglesey, and crossed "
        "with him to Ireland, and in 1099 he came back to receive his share of Powys and of Ceredigion. Even the English "
        "chronicle, writing of 1097, called him the ‘worthiest’ of the leaders of the Cymry.[[cite:d1r-cadwgan-dwb]] The Welsh "
        "chronicle records that in 1097 Cadwgan son of Bleddyn took Ceredigion and a part of Powys, while Gruffudd won "
        "Môn.[[cite:k3-brut-late11]]",
        "## The Last King of All Powys",
        "Bleddyn’s line reached its height in his grandson. Madog ap Maredudd, son of Maredudd ap Bleddyn, followed his father "
        "in 1132 and was the last of the house to rule as king over the whole of Powys, holding for a time even the lordship "
        "of Oswestry. He married Susanna, daughter of Gruffudd ap Cynan, so joining the houses of Mathrafal and Aberffraw. The "
        "leading poets of the day sang his praises, the prose romances of the time keep the memory of his power in central "
        "Wales, and he was buried in the mother church of Powys, St Tysilio’s at Meifod.[[cite:pm-madogm-dwb]]",
        "Mathrafal itself, beside the Banwy, was ranked with Aberffraw and Dinefwr as one of the three royal seats of Wales, "
        "and its banks and ditches may belong to the tenth or eleventh century, the very age of Bleddyn.[[cite:g06-castlewales-mathrafal]] "
        "From that court the line of the mildest of kings ruled Powys until the fourteenth century.",
    ],
    cy=[
        "## Croniclydd Llanbadarn",
        "Nid dieithryn a ysgrifennodd y geiriau cynnes sy’n cloi hanes Bleddyn. Dangosodd J. E. Lloyd fod gan dŷ Bleddyn groniclydd "
        "ei hun: clerigwr Llanbadarn Fawr y mae ei gofnod bellach o fewn Brut y Tywysogion, gŵr â charedigrwydd arbennig tuag at y "
        "teulu a balchder neilltuol yn ei gampau. Yng ngeiriau Saesneg Lloyd, mae’r cronicl yn galw Bleddyn yn ‘the mildest and most "
        "clement of kings’, a ‘did injury to none, save when insulted’, ‘the delight of all lands, open-handed to all, terrible in "
        "war, but in peace beloved’.[[cite:f21a-lloyd2-bleddyn]]",
        "Barnai Lloyd i Fleddyn deyrnasu am ddeuddeng mlynedd ‘not ingloriously’, gan ddal ei goron ym Mechain yn 1070 a gweithio i "
        "atal grym y Normaniaid yn y gorllewin. Perthynai, ysgrifennodd Lloyd, i’r math addfwyn ac uchelfrydig o lywodraethwr a "
        "welir yn Hywel Dda, ac mae canmoliaeth y cronicl yn cadw, heb os, gofnod a gadwyd ar y pryd yn Llanbadarn.[[cite:f15c-lloyd2-bleddyn]] "
        "Gweddus oedd cofio brenin a ddiwygiodd gyfraith Hywel ar lun Hywel ei hun.",
        "## Cadwgan, ei fab",
        "Ymhlith y meibion a barhaodd y frwydr roedd Cadwgan ap Bleddyn. Yn 1094 gorchfygodd "
        "y Normaniaid yng Nghoed Yspwys. Yn 1098 safodd gyda Gruffudd ap Cynan i amddiffyn Môn, a chroesi gydag ef i Iwerddon, ac yn "
        "1099 daeth yn ôl i dderbyn ei gyfran o Bowys ac o Geredigion. Galwodd hyd yn oed y cronicl Saesneg, wrth ysgrifennu am 1097, "
        "ef yn ‘worthiest’ o arweinwyr y Cymry.[[cite:d1r-cadwgan-dwb]] Mae’r cronicl Cymraeg yn cofnodi i Gadwgan fab Bleddyn "
        "gymryd Ceredigion a rhan o Bowys yn 1097, tra enillodd Gruffudd Fôn.[[cite:k3-brut-late11]]",
        "## Brenin olaf Powys gyfan",
        "Cyrhaeddodd llinach Bleddyn ei hanterth yn ei ŵyr. Dilynodd Madog ap Maredudd, mab Maredudd ap Bleddyn, ei dad yn 1132, ac "
        "ef oedd yr olaf o’r tŷ i deyrnasu’n frenin ar Bowys gyfan, gan ddal am gyfnod hyd yn oed arglwyddiaeth Croesoswallt. Priododd "
        "Susanna, merch Gruffudd ap Cynan, gan uno tai Mathrafal ac Aberffraw. Canodd prif feirdd y dydd ei glod, mae rhamantau "
        "rhyddiaith y cyfnod yn cadw cof am ei rym yng nghanolbarth Cymru, a chladdwyd ef ym mam-eglwys Powys, eglwys Sant Tysilio "
        "ym Meifod.[[cite:pm-madogm-dwb]]",
        "Rhestrid Mathrafal ei hun, ar lan y Banwy, gydag Aberffraw a Dinefwr yn un o dri llys brenhinol Cymru, a gall ei gloddiau a’i "
        "ffosydd berthyn i’r ddegfed neu’r unfed ganrif ar ddeg, union oes Bleddyn.[[cite:g06-castlewales-mathrafal]] O’r llys hwnnw "
        "bu llinach y mwynaf o frenhinoedd yn llywodraethu Powys hyd y bedwaredd ganrif ar ddeg.",
    ],
)

# ================================================================ events: Cadwaladr
ADD["event:Cadwaladr"] = dict(
    en=[
        "## The Years of Waiting",
        "Cadwaladr came to his crown late, and the years before it were years of great deeds by the Britons. J. E. Lloyd "
        "explains that after his father Cadwallon fell, Gwynedd was ruled by Cadafael son of Cynfedw, while Cadwaladr, "
        "probably still young, had to wait. In those years Penda of Mercia was the chief power in southern Britain, and, so far "
        "as can be judged, he had the support of the Cymry at every turn.[[cite:b3a-lloyd-winwaed]]",
        "In 655 the Welsh leaders marched with Penda on Bernicia. Oswy was shut up in the fortress of Iudeu, near the Firth of "
        "Forth, and forced to give up the treasures of his royal hoard, ‘the rich spoils of many a victory over the Britons’, "
        "which Penda shared out. ‘The delight of the Cymry at recovering their ancient possessions,’ Lloyd wrote, ‘made memorable "
        "for years to come the Restoration of Iudeu’, Atbret Iudeu, the old word atbret being the edfryd of modern "
        "Cymraeg.[[cite:b3a-lloyd-winwaed]] It was out of that age of pride that Cadwaladr’s reign began.",
        "## A Name to Conjure With",
        "Strangely, his own deeds are not written down. P. C. Bartrum notes that the History of the Britons is the first to "
        "name him, as Catgualart, reigning among the Britons after his father when the pestilence came. In Lloyd’s words, none "
        "of his deeds is recorded, yet the poets of later ages counted his name one to conjure with, and in days of national "
        "trouble foretold his return to lead the Cymry to victory. He probably spent the close of his life as a monk, for "
        "Llangadwaladr in Môn claims him as patron and founder. The pedigrees call him Bendigaid, Bonedd y Saint counts him a "
        "saint, his feast is on 12 November, and a triad makes him one of the three Gold-Fettered Men of the Island of "
        "Britain.[[cite:g64-wcd-cadwaladr]]",
        "The National Churches Trust tells the story of his church: Cadwaladr is thought to have retired to Eglwys Ael as a "
        "monk, and when he died his body was brought back there, and the church was renamed in his honour.[[cite:g29-nct-llangadwaladr]]",
        "## Owain the Deliverer",
        "The hope that gathered round Cadwaladr’s name passed from poet to poet down the centuries. Edward Owen showed that "
        "the bards’ prophecies of an Owain who was to deliver his nation had a powerful hold on the Cymry, and prepared the "
        "way for Owain Glyndŵr and for Henry VII, the grandson of Owain Tudur. After the death of Owain Lawgoch, one poet "
        "mourned ‘the son from Aberffraw’, yet said that another Owain was his heir, and the deliverer had not yet "
        "come.[[cite:g80-owen-lawgoch]]",
        "H. T. Evans found the same in the poems of the Wars of the Roses: after 1469 the poets set their hopes on Jasper "
        "Tudor and his young nephew Henry, sometimes calling the coming saviour ‘Owen the Deliverer’. ‘The cherished belief "
        "of the medieval Welsh sage,’ he wrote, ‘that a Welshman would one day ascend the throne of Britain, found its "
        "fulfilment in the person of Henry Tudor.’[[cite:g80-evans-prophecy]] So the red dragon of Cadwaladr flew at "
        "Bosworth, and the old hope of his return was answered in his descendant.",
    ],
    cy=[
        "## Y blynyddoedd o aros",
        "Daeth Cadwaladr i’w goron yn hwyr, a blynyddoedd o gampau mawr gan y Brythoniaid oedd y blynyddoedd cyn hynny. Mae J. E. "
        "Lloyd yn egluro i Wynedd, wedi i’w dad Cadwallon syrthio, gael ei llywodraethu gan Gadafael fab Cynfedw, tra bu’n rhaid i "
        "Gadwaladr, yn ifanc o hyd yn ôl pob tebyg, aros. Yn y blynyddoedd hynny Penda o Fersia oedd y prif rym yn ne Prydain, ac, "
        "hyd y gellir barnu, roedd ganddo gefnogaeth y Cymry bob cam.[[cite:b3a-lloyd-winwaed]]",
        "Yn 655 gorymdeithiodd arweinwyr Cymru gyda Phenda ar Fryneich. Caewyd Oswy i mewn yng nghaer Iudeu, ger Moryd Forth, a’i "
        "orfodi i ildio trysorau ei gelc brenhinol, ‘the rich spoils of many a victory over the Britons’, a rannodd Penda. ‘The "
        "delight of the Cymry at recovering their ancient possessions,’ ysgrifennodd Lloyd, ‘made memorable for years to come the "
        "Restoration of Iudeu’, Atbret Iudeu, a’r hen air atbret yw edfryd y Gymraeg ddiweddar.[[cite:b3a-lloyd-winwaed]] O’r oes "
        "falch honno y dechreuodd teyrnasiad Cadwaladr.",
        "## Enw i swyno ag ef",
        "Yn rhyfedd, ni chofnodwyd ei gampau ei hun. Mae P. C. Bartrum yn nodi mai’r Historia Brittonum yw’r cyntaf i’w enwi, fel "
        "Catgualart, yn teyrnasu ymhlith y Brythoniaid wedi ei dad pan ddaeth y pla. Yng ngeiriau Lloyd, ni chofnodwyd yr un o’i "
        "weithredoedd, ac eto cyfrifai beirdd yr oesoedd diweddarach ei enw’n un i swyno ag ef, ac yn nyddiau cyfyngder y genedl "
        "proffwydent ei ddychwelyd i arwain y Cymry i fuddugoliaeth. Mae’n debyg iddo dreulio diwedd ei oes yn fynach, oherwydd mae "
        "Llangadwaladr ym Môn yn ei hawlio’n nawddsant a sylfaenydd. Mae’r achau’n ei alw’n Fendigaid, mae Bonedd y Saint yn ei "
        "gyfrif yn sant, mae ei ŵyl ar 12 Tachwedd, ac mae triawd yn ei wneud yn un o Dri Eurgaddwynog Ynys Prydain.[[cite:g64-wcd-cadwaladr]]",
        "Mae Ymddiriedolaeth yr Eglwysi Cenedlaethol yn adrodd hanes ei eglwys: credir i Gadwaladr ymneilltuo i Eglwys Ael yn fynach, "
        "ac wedi iddo farw dygwyd ei gorff yn ôl yno, ac ailenwyd yr eglwys er anrhydedd iddo.[[cite:g29-nct-llangadwaladr]]",
        "## Owain y Gwaredwr",
        "Trosglwyddwyd y gobaith a gasglodd o gylch enw Cadwaladr o fardd i fardd i lawr y canrifoedd. Dangosodd Edward Owen fod "
        "proffwydoliaethau’r beirdd am Owain a fyddai’n gwaredu ei genedl wedi cael gafael gref ar y Cymry, ac wedi paratoi’r ffordd "
        "i Owain Glyndŵr ac i Harri VII, ŵyr Owain Tudur. Wedi marw Owain Lawgoch, galarodd un bardd am ‘y mab o Aberffraw’, ac eto "
        "dywedodd fod Owain arall yn etifedd iddo, ac nad oedd y gwaredwr wedi dod eto.[[cite:g80-owen-lawgoch]]",
        "Cafodd H. T. Evans yr un peth yng ngherddi Rhyfeloedd y Rhosynnau: wedi 1469 gosododd y beirdd eu gobeithion ar Siasbar "
        "Tudur a’i nai ifanc Harri, gan alw’r gwaredwr a oedd i ddod weithiau’n ‘Owain y Gwaredwr’. ‘The cherished belief of the "
        "medieval Welsh sage,’ ysgrifennodd, ‘that a Welshman would one day ascend the throne of Britain, found its fulfilment in "
        "the person of Henry Tudor.’[[cite:g80-evans-prophecy]] Felly chwifiodd draig goch Cadwaladr yn Bosworth, ac atebwyd yr hen "
        "obaith am ei ddychwelyd yn un o’i ddisgynyddion.",
    ],
)
