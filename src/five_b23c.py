"""Five-minute top-ups, batch b23c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


L1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
L2 = "https://archive.org/details/historyofwalesfr02lloyuoft"
LBY = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, 1911",
       "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, 1911")
LS = ("Lloyd, History of Wales", "Lloyd, History of Wales")
WCD = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"
WBY = ("P. C. Bartrum, A Welsh Classical Dictionary, National Library of Wales, 1993",
       "P. C. Bartrum, A Welsh Classical Dictionary, Llyfrgell Genedlaethol Cymru, 1993")
WS = ("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary")
BRAD = "https://archive.org/stream/owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt"
BBY = ("A. G. Bradley, Owen Glyndwr and the Last Struggle for Welsh Independence, 1901",
       "A. G. Bradley, Owen Glyndwr and the Last Struggle for Welsh Independence, 1901")
BS = ("Bradley, Owen Glyndwr", "Bradley, Owen Glyndwr")
LEWBY = ("Samuel Lewis, A Topographical Dictionary of Wales, 1849, British History Online",
         "Samuel Lewis, A Topographical Dictionary of Wales, 1849, British History Online")
LEWS = ("Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary")

# ================================================================ battles/gwynedd-takes-meirionnydd
_c("f23c-lloyd1-meirion", LS, "A History of Wales, vol. I, chapter VII, pp. 250–252", LBY,
   ("The cantref of Meirionydd’s ancient name was Cantref Orddwy; it took its later name from Meirion, alleged grandson of "
    "Cunedda, and was ruled by its own dynasty, represented about 870 by Cynan ap Brochwel; Idris of that line, who fell in battle "
    "on the banks of the Severn in 632, gave his name to Cader Idris; the realm ran from the Dovey estuary to the Mawddach and "
    "took in the Wnion valley; Giraldus called it ‘shaggy and fearsome’, where shepherds on two peaks might quarrel in the morning "
    "and not meet in the valley till late in the day; St Cadfan founded a notable church at Tywyn, mother church of Ystum Anner, "
    "with an abbot in the twelfth century; Llywelyn Fardd sang of the ‘Lofty fane of Cadfan by the margin of the blue sea’, prayed "
    "‘Prosper may its turf and its corn and its seed’, and praised its ‘Peace and mead borne in vessels, And easy converse "
    "exchanged with a bard’; the Disynni divided the commotes of Talybont and Ystum Anner; castles at Cynfael near Towyn and "
    "Cymer near Dolgelly.",
    "Hen enw cantref Meirionydd oedd Cantref Orddwy; cafodd ei enw diweddarach gan Meirion, ŵyr honedig i Gunedda, ac fe’i "
    "rheolwyd gan ei linach ei hun, a gynrychiolwyd tua 870 gan Gynan ap Brochwel; rhoes Idris o’r llinach honno, a gwympodd mewn "
    "brwydr ar lan Hafren yn 632, ei enw i Gadair Idris; ymestynnai’r deyrnas o aber Dyfi i’r Fawddach gan gynnwys dyffryn "
    "Wnion; galwodd Gerallt hi’n wlad arw ac arswydus; sefydlodd Sant Cadfan eglwys nodedig yn Nhywyn, mam-eglwys Ystumanner, "
    "gydag abad yn y ddeuddegfed ganrif; canodd Llywelyn Fardd i eglwys Cadfan ar lan y môr glas, i’w thywarchen a’i hŷd, ac "
    "i’w hedd a’i medd a’i sgwrs rwydd â bardd; rhannai Dysynni gymydau Talybont ac Ystumanner; cestyll yng Nghynfael ger Tywyn "
    "ac yn y Cymer ger Dolgellau."),
   L1)
_c("f23c-lloyd2-peace", LS, "A History of Wales, vol. II, chapter XIII, pp. 468–469", LBY,
   ("The author of the Life of Gruffydd ap Cynan tells of the prosperity of Gwynedd: men no longer built and sowed for a single "
    "year in fear of raiders; they planted orchards, laid out gardens, set up fences, dug ditches, built in stone and raised stone "
    "churches in place of timber, many an ‘Eglwys Wen’ gleaming in limewash, until Gwynedd was bespangled with them as the "
    "firmament with stars; Gruffydd built great churches in the principal royal manors; his example possibly stirred the renewal "
    "producing the Norman churches of Penmon, Aberdaron and Towyn; Llywelyn Fardd describes Towyn as ‘Eglwys wenn wyngalch "
    "wynhaed’. Gruffydd died in 1137 leaving his sons a wider and more prosperous realm; old, decrepit and blind, he had no "
    "personal share in the upheaval of his last two years, but the successes of Owain and Cadwaladr rested on his labours; he "
    "made a pious and peaceful end with Bishop David of Bangor, the archdeacon, Simeon of Clynnog and the Prior of St Werburgh’s, "
    "Chester, left money to many churches, including Christ Church, Dublin, where he had worshipped as a boy, and was buried in "
    "the presbytery of Bangor Cathedral, to the left of the high altar.",
    "Mae awdur Buchedd Gruffudd ap Cynan yn sôn am lwyddiant Gwynedd: ni chodai ac nid heuai dynion mwyach am un flwyddyn yn unig "
    "rhag ofn ysbeilwyr; plannwyd perllannau a gerddi, codwyd cloddiau, torrwyd ffosydd, adeiladwyd mewn carreg a chodi eglwysi "
    "cerrig yn lle rhai pren, llawer ‘Eglwys Wen’ yn disgleirio mewn calch, nes bod Gwynedd yn frith ohonynt fel y ffurfafen o "
    "sêr; adeiladodd Gruffudd eglwysi mawr ym mhrif faenorau’r brenin; efallai i’w esiampl ysgogi eglwysi Normanaidd Penmon, "
    "Aberdaron a Thywyn; geilw Llywelyn Fardd Dywyn yn ‘Eglwys wenn wyngalch wynhaed’. Bu farw Gruffudd yn 1137 gan adael i’w "
    "feibion deyrnas ehangach a llewyrchusach; yn hen a dall ni chafodd ran yn ymgyrchoedd ei ddwy flynedd olaf, ond ar ei "
    "lafur ef y safai llwyddiant Owain a Chadwaladr; cafodd ddiwedd tangnefeddus gydag Esgob Dafydd o Fangor, yr archddiacon, "
    "Simeon o Glynnog a Phrior Sant Werburgh, Caer, gadawodd arian i lawer eglwys, gan gynnwys Christ Church, Dulyn, lle’r "
    "addolai’n fachgen, a chladdwyd ef ym mhresbyteri Eglwys Gadeiriol Bangor, i’r chwith o’r brif allor."),
   L2)
_c("f23c-lloyd2-cynfael", LS, "A History of Wales, vol. II, chapter XIV, p. 490 and notes 13–14", LBY,
   ("The attack on Meirionydd in 1147 had the aspect of a private adventure by Owain’s sons Hywel, from his lands in Ceredigion, "
    "and Cynan, from the north, who swept the cantref from end to end; Cadwaladr had built a castle at Cynfael and entrusted it "
    "to Morfran, abbot of the neighbouring clas of Towyn; its works were strong and the keeper insensible to menaces and bribes; "
    "at last it was carried by storm, and Cadwaladr ceased to rule in Meirionydd; remains of entrenchments are still to be seen "
    "behind the farm of Bryn Castell, not far from the Cynfal of today.",
    "Roedd golwg antur breifat ar ymosodiad 1147 ar Feirionydd gan Hywel, o’i diroedd yng Ngheredigion, a Chynan, o’r gogledd, "
    "meibion Owain, a ysgubodd y cantref o un pen i’r llall; roedd Cadwaladr wedi codi castell yng Nghynfael a’i ymddiried i "
    "Forfran, abad clas Tywyn gerllaw; cryf oedd ei waith ac ni thyciai bygythion na breibion gyda’i geidwad; o’r diwedd fe’i "
    "cymerwyd drwy ymosod, a pheidiodd Cadwaladr â llywodraethu ym Meirionydd; gwelir olion gwrthgloddiau o hyd y tu ôl i fferm "
    "Bryn Castell, heb fod ymhell o Gynfal heddiw."),
   L2)

ADD["battle:meirionnydd1121"] = dict(
    en=[
        "## The Old Cantref of Meirionnydd",
        "The land that Hywel praised had a long story of its own. Lloyd writes that its old name was Cantref Orddwy, the cantref of "
        "the Ordovices, and that it took its later name from Meirion, said to be a grandson of Cunedda. For many generations it was "
        "ruled by its own line of kings, and about AD 870 a certain Cynan ap Brochwel stood for that line.[[cite:f23c-lloyd1-meirion]]",
        "One of that line was Idris, a brave descendant of Meirion who fell in battle on the banks of the Severn in AD 632, and his "
        "name lives on in Cadair Idris, the highest of the heights of Meirionnydd. His kingdom reached from the estuary of the Dyfi to "
        "that of the Mawddach and took in the valley of the Wnion. Gerald of Wales thought it the roughest land in all Wales, so steep "
        "that two shepherds could quarrel from two peaks in the morning and not meet in the valley until the day was far gone.[[cite:f23c-lloyd1-meirion]]",
        "## Tywyn and Its Poet",
        "Yet Meirionnydd had good land too. Where the Dysynni spreads out before it reaches Cardigan Bay lay Tywyn Meirionnydd, the "
        "sandy plain of Meirionnydd, where Saint Cadfan founded a notable church in the sixth century. Tywyn was the mother church of "
        "the whole commote of Ystumanner, and in the twelfth century it had an abbot.[[cite:f23c-lloyd1-meirion]]",
        "It had its poet as well. In the twelfth century Llywelyn Fardd sang of the ‘lofty fane of Cadfan by the margin of the blue "
        "sea’, and prayed that its turf, its corn and its seed would prosper. Nor did he leave out its abbot, a generous friend of "
        "poets, for at Tywyn there was ‘peace and mead borne in vessels, and easy converse exchanged with a bard’. The river Dysynni "
        "divided the cantref into two commotes, Talybont and Ystumanner, and there were castles at Cynfael near Tywyn and at Cymer "
        "near Dolgellau.[[cite:f23c-lloyd1-meirion]]",
        "## White Churches Across Gwynedd",
        "Once it was joined to Gwynedd, Meirionnydd shared in the peace that followed. The writer of the Life of Gruffudd ap Cynan, at "
        "the close of his story, tells of the good years of Gwynedd. Men no longer built and sowed for a single year, in fear of the "
        "raider from across the hills. They planted orchards and laid out gardens, set up fences and dug ditches, and they built in "
        "stone, raising stone churches in place of the old wooden ones.[[cite:f23c-lloyd2-peace]]",
        "So arose many an Eglwys Wen, a white church shining in its coat of limewash, until, in the writer’s words, Gwynedd was "
        "spangled with them as the sky is with stars. Gruffudd himself built great churches in his chief royal manors, and Lloyd "
        "thinks his example may have stirred the old church communities to renew their sanctuaries, among them the Norman churches "
        "that still largely stand at Penmon, Aberdaron and Tywyn. Llywelyn Fardd called Tywyn a white church, white with lime.[[cite:f23c-lloyd2-peace]]",
        "## The Death of Gruffudd ap Cynan",
        "When Gruffudd died in 1137, Lloyd writes, he left his sons a wider and more prosperous realm than any he had ruled in his "
        "earlier years. Old and blind, he took no part himself in the great struggles of his last two years, but he knew that the "
        "victories of Owain and young Cadwaladr rested on his own work in the days of small things.[[cite:f23c-lloyd2-peace]]",
        "He made a peaceful end, with Bishop David of Bangor, Simeon of Clynnog and the Prior of St Werburgh’s, Chester, at his bed, "
        "and he left gifts to many churches, among them Christ Church in Dublin, where he had worshipped as a boy. He was laid in a "
        "tomb in the presbytery of Bangor Cathedral, to the left of the high altar.[[cite:f23c-lloyd2-peace]]",
        "## Cynfael and the Abbot of Tywyn",
        "In 1147 Meirionnydd changed hands once more, this time within the house of Gwynedd itself. Cadwaladr had built a castle at "
        "Cynfael and given it into the keeping of Morfran, abbot of the clas of Tywyn. That year Owain’s sons swept the cantref from "
        "end to end, Hywel coming from his lands in Ceredigion and Cynan from the north. The castle was hard to win, for its works were "
        "strong and its keeper would yield to neither threats nor bribes, but at last it was taken by storm.[[cite:f23c-lloyd2-cynfael]]",
        "Lloyd adds that remains of its earthworks could still be seen in his day behind the farm of Bryn Castell, not far from the "
        "Cynfal of today. So the land that Cadwallon and Owain first carried off in the 1120s stayed with the line of Gruffudd ap "
        "Cynan, and it was Owain’s own son Hywel who sang of its sea-strand.[[cite:f23c-lloyd2-cynfael]]",
    ],
    cy=[
        "## Hen gantref Meirionnydd",
        "Roedd gan y wlad a ganmolodd Hywel hanes hir ei hun. Mae Lloyd yn ysgrifennu mai ei hen enw oedd Cantref Orddwy, cantref yr "
        "Ordovices, ac iddi gael ei henw diweddarach gan Meirion, ŵyr i Gunedda yn ôl y sôn. Am genedlaethau lawer fe’i rheolwyd gan ei "
        "llinach ei hun o frenhinoedd, a thua 870 OC roedd rhyw Gynan ap Brochwel yn cynrychioli’r llinach honno.[[cite:f23c-lloyd1-meirion]]",
        "Un o’r llinach honno oedd Idris, disgynnydd dewr i Feirion a gwympodd mewn brwydr ar lannau Hafren yn 632 OC, ac mae ei enw’n "
        "fyw yng Nghadair Idris, yr uchaf o fynyddoedd Meirionnydd. Ymestynnai ei deyrnas o aber Dyfi i aber Mawddach, gan gynnwys "
        "dyffryn Wnion. Barnai Gerallt Gymro mai hi oedd y wlad arwaf yng Nghymru gyfan, mor serth fel y gallai dau fugail ffraeo o "
        "ddau gopa yn y bore a heb gyfarfod yn y dyffryn nes bod y dydd ymhell wedi mynd.[[cite:f23c-lloyd1-meirion]]",
        "## Tywyn a’i fardd",
        "Eto roedd tir da ym Meirionnydd hefyd. Lle mae Dysynni’n ymledu cyn cyrraedd Bae Ceredigion roedd Tywyn Meirionnydd, gwastad "
        "tywodlyd Meirionnydd, lle sefydlodd Sant Cadfan eglwys nodedig yn y chweched ganrif. Tywyn oedd mam-eglwys cwmwd Ystumanner "
        "i gyd, ac yn y ddeuddegfed ganrif roedd ganddi abad.[[cite:f23c-lloyd1-meirion]]",
        "Roedd ganddi ei bardd hefyd. Yn y ddeuddegfed ganrif canodd Llywelyn Fardd i eglwys uchel Cadfan ar lan y môr glas, a "
        "gweddïo am lwyddiant i’w thywarchen, ei hŷd a’i had. Ni anghofiodd ei habad chwaith, cyfaill hael i feirdd, oherwydd yn "
        "Nhywyn, meddai, roedd hedd a medd mewn llestri, a sgwrs rwydd â bardd. Rhannai afon Dysynni’r cantref yn ddau gwmwd, Talybont "
        "ac Ystumanner, ac roedd cestyll yng Nghynfael ger Tywyn ac yn y Cymer ger Dolgellau.[[cite:f23c-lloyd1-meirion]]",
        "## Eglwysi gwynion ar draws Gwynedd",
        "Wedi ei huno â Gwynedd, cafodd Meirionnydd ran yn yr heddwch a ddilynodd. Mae awdur Buchedd Gruffudd ap Cynan, ar ddiwedd ei "
        "hanes, yn sôn am flynyddoedd da Gwynedd. Ni chodai ac nid heuai dynion mwyach am un flwyddyn yn unig, rhag ofn yr ysbeiliwr "
        "dros y bryniau. Plannent berllannau a gerddi, codent gloddiau a thorri ffosydd, ac adeiladent mewn carreg, gan godi eglwysi "
        "cerrig yn lle’r hen rai pren.[[cite:f23c-lloyd2-peace]]",
        "Felly y cododd llawer Eglwys Wen, yn disgleirio yn ei chôt o galch, nes bod Gwynedd, yng ngeiriau’r awdur, yn frith ohonynt "
        "fel y mae’r ffurfafen o sêr. Adeiladodd Gruffudd ei hun eglwysi mawr yn ei brif faenorau, ac mae Lloyd yn tybio i’w esiampl "
        "ysgogi’r hen gymunedau eglwysig i adnewyddu eu llannau, yn eu plith yr eglwysi Normanaidd sy’n dal i sefyll i raddau helaeth "
        "ym Mhenmon, Aberdaron a Thywyn. Galwodd Llywelyn Fardd Dywyn yn ‘Eglwys wenn wyngalch wynhaed’.[[cite:f23c-lloyd2-peace]]",
        "## Marw Gruffudd ap Cynan",
        "Pan fu farw Gruffudd yn 1137, medd Lloyd, gadawodd i’w feibion deyrnas ehangach a llewyrchusach nag unrhyw un a reolodd yn ei "
        "flynyddoedd cynnar. Yn hen a dall, ni chymerodd ran ei hun yn y brwydrau mawr yn ei ddwy flynedd olaf, ond gwyddai fod "
        "buddugoliaethau Owain a’r Cadwaladr ifanc yn sefyll ar ei waith ef yn nyddiau’r pethau bychain.[[cite:f23c-lloyd2-peace]]",
        "Cafodd ddiwedd tangnefeddus, gydag Esgob Dafydd o Fangor, Simeon o Glynnog a Phrior Sant Werburgh, Caer, wrth ei wely, a "
        "gadawodd roddion i lawer eglwys, yn eu plith Christ Church yn Nulyn, lle bu’n addoli’n fachgen. Fe’i rhoddwyd mewn bedd ym "
        "mhresbyteri Eglwys Gadeiriol Bangor, i’r chwith o’r brif allor.[[cite:f23c-lloyd2-peace]]",
        "## Cynfael ac abad Tywyn",
        "Yn 1147 newidiodd Meirionnydd ddwylo unwaith eto, y tro hwn o fewn tŷ Gwynedd ei hun. Roedd Cadwaladr wedi codi castell yng "
        "Nghynfael a’i roi yng ngofal Morfran, abad clas Tywyn. Y flwyddyn honno ysgubodd meibion Owain y cantref o un pen i’r llall, "
        "Hywel yn dod o’i diroedd yng Ngheredigion a Chynan o’r gogledd. Anodd oedd ennill y castell, oherwydd cryf oedd ei waith ac ni "
        "ildiai ei geidwad i fygythion na breibion, ond o’r diwedd fe’i cymerwyd drwy ymosod arno.[[cite:f23c-lloyd2-cynfael]]",
        "Ychwanega Lloyd fod olion ei wrthgloddiau i’w gweld o hyd yn ei ddydd ef y tu ôl i fferm Bryn Castell, heb fod ymhell o "
        "Gynfal heddiw. Felly arhosodd y wlad a gludodd Cadwallon ac Owain ymaith gyntaf yn y 1120au gyda llinach Gruffudd ap Cynan, "
        "a mab Owain ei hun, Hywel, a ganodd i’w thraeth.[[cite:f23c-lloyd2-cynfael]]",
    ],
)

# ================================================================ people/elaine-morgan
_c("f23c-cvm-statue", ("Cynon Valley Museum", "Amgueddfa Cwm Cynon"), "Elaine Morgan Statue Unveiled in Mountain Ash",
   ("Cynon Valley Museum, 28 March 2022", "Amgueddfa Cwm Cynon, 28 Mawrth 2022"),
   ("On Friday 18 March hundreds of people gathered outside the Tŷ Calon Lân Medical Centre, Mountain Ash, for the unveiling of the "
    "bronze statue by Emma Rodgers, who aimed for ‘a voyage of discovery’ joining the art and science of Elaine’s career; speakers "
    "included Felicity Evans of BBC Wales, Jane Hutt MS, Councillor Andrew Morgan and family members including Gareth Morgan; "
    "Elaine Morgan began writing after winning a New Statesman competition and joined the BBC drama department; she won two "
    "BAFTAs, two Writers’ Guild awards, the Prix Italia and the Writer of the Year Award (1979), and in 2011 was named Columnist of "
    "the Year for her weekly Western Mail column; her most debated work was in evolutionary anthropology, especially the aquatic "
    "ape idea; the Hidden Heroines campaign of Monumental Welsh Women set out to raise five statues to five Welsh women: Betty "
    "Campbell, Elaine Morgan, Lady Rhondda, Sarah Jane Rees and Elizabeth Andrews; hers was the second, after Betty Campbell, "
    "Wales’s first Black female headteacher.",
    "Ddydd Gwener 18 Mawrth daeth cannoedd ynghyd y tu allan i Ganolfan Feddygol Tŷ Calon Lân, Aberpennar, i weld dadorchuddio’r "
    "cerflun efydd gan Emma Rodgers, a fynnai iddo fod yn ‘daith o ddarganfod’ yn uno celfyddyd a gwyddoniaeth gyrfa Elaine; "
    "ymhlith y siaradwyr roedd Felicity Evans o BBC Cymru, Jane Hutt AS, y Cynghorydd Andrew Morgan ac aelodau’r teulu gan gynnwys "
    "Gareth Morgan; dechreuodd Elaine Morgan ysgrifennu ar ôl ennill cystadleuaeth y New Statesman ac ymuno ag adran ddrama’r BBC; "
    "enillodd ddwy BAFTA, dwy wobr Urdd yr Awduron, y Prix Italia a gwobr Awdur y Flwyddyn (1979), ac yn 2011 fe’i henwyd yn "
    "Golofnydd y Flwyddyn am ei cholofn wythnosol yn y Western Mail; ym maes anthropoleg esblygiadol yr oedd ei gwaith a drafodwyd "
    "fwyaf, yn enwedig syniad yr epa ddyfrol; nod ymgyrch Merched Mawreddog Monumental Welsh Women oedd codi pum cerflun i bum "
    "Cymraes: Betty Campbell, Elaine Morgan, yr Arglwyddes Rhondda, Sarah Jane Rees ac Elizabeth Andrews; ei hun hi oedd yr ail, ar "
    "ôl Betty Campbell, y brifathrawes groenddu gyntaf yng Nghymru."),
   "https://cynonvalleymuseum.wales/2022/03/28/elaine-morgan-statue-unveiled-in-mountain-ash/")

ADD["person:elaine-morgan"] = dict(
    en=[
        "## Beyond the Valleys",
        "That honour crowned a life that had always reached out beyond the valleys. In the years after the war, before she came home "
        "to Pontypridd, she worked as an educator of adults in Lancashire, and she was a founder member of the Burnley branch of the "
        "United Nations Association.[[cite:pm-emor-dwb]]",
        "Her road into writing began, the Cynon Valley Museum notes, when she won a competition in the New Statesman, and from there "
        "she went on to join the drama department of the BBC.[[cite:f23c-cvm-statue]] Her television work carried on well into the "
        "1980s. After her life of Lloyd George she wrote Fame is the Spur in 1982 and The Burston Rebellion in 1985.[[cite:pm-emor-dwb]] "
        "Besides her two BAFTAs and the Prix Italia, she won two Writers’ Guild awards and, in 1979, the Writer of the Year Award.[[cite:f23c-cvm-statue]]",
        "## A Voice in the Western Mail",
        "In the last part of her life she spoke to Wales every week. She wrote a weekly column for the Western Mail until early in 2013, "
        "the year she died, and when the BBC reported her death it called her one of the leading writers and feminists of Wales: "
        "author, television writer, lecturer and scientific rebel.[[cite:g08-bbc-elainemorgan]] In 2011 her column won her the title "
        "of Columnist of the Year.[[cite:f23c-cvm-statue]]",
        "When the fifty greatest Welsh men and women of all time were chosen in 2016, she was described as ‘not just an important "
        "feminist voice but a brilliant and poignant chronicler of living and ageing in Wales’.[[cite:g55-wo-50greatest]] The work "
        "of hers that stirred the most debate lay in evolutionary anthropology, above all in the idea of the aquatic ape, which she "
        "argued for in book after book.[[cite:f23c-cvm-statue]]",
        "## The Statue in Mountain Ash",
        "On Friday 18 March 2022 hundreds of people gathered outside the Tŷ Calon Lân Medical Centre in Mountain Ash, the town where "
        "she had lived for most of her life, to see a bronze statue of her unveiled. It was made by the sculptor Emma Rodgers, who "
        "wanted it to be ‘a voyage of discovery’, bringing together the art and the science of Elaine Morgan’s career. Among those who "
        "spoke that day were Felicity Evans of BBC Wales, Jane Hutt MS and members of her family, her son Gareth among them.[[cite:f23c-cvm-statue]]",
        "The statue came from the Hidden Heroines campaign of Monumental Welsh Women, which set out to raise five statues to five "
        "Welsh women across Wales: Betty Campbell, Elaine Morgan, Lady Rhondda, Sarah Jane Rees and Elizabeth Andrews. Hers was the "
        "second to be raised, after the statue of Betty Campbell, the first Black woman to be a head teacher in Wales.[[cite:f23c-cvm-statue]]",
        "## From Telelkebir Road to Bronze",
        "So the pumpsman’s daughter from Telelkebir Road, who published her first story at eleven and was the first girl from her "
        "school to go to Oxford, now sits in bronze in the valley town that she made her home.[[cite:pm-emor-dwb,f23c-cvm-statue]] "
        "Her plays, her books and her weekly words to the people of Wales are what she left behind, and the statue in Mountain Ash "
        "makes sure that the children of the Cynon valley will know her name.",
    ],
    cy=[
        "## Y tu hwnt i’r cymoedd",
        "Coronodd yr anrhydedd honno fywyd a fu erioed yn estyn y tu hwnt i’r cymoedd. Yn y blynyddoedd wedi’r rhyfel, cyn iddi ddod "
        "adref i Bontypridd, bu’n addysgu oedolion yn Swydd Gaerhirfryn, ac roedd yn un o sefydlwyr cangen Burnley o Gymdeithas y "
        "Cenhedloedd Unedig.[[cite:pm-emor-dwb]]",
        "Dechreuodd ei llwybr i fyd ysgrifennu, medd Amgueddfa Cwm Cynon, pan enillodd gystadleuaeth yn y New Statesman, ac oddi yno "
        "aeth ymlaen i ymuno ag adran ddrama’r BBC.[[cite:f23c-cvm-statue]] Parhaodd ei gwaith teledu ymhell i’r 1980au. Ar ôl ei "
        "bywyd o Lloyd George ysgrifennodd Fame is the Spur yn 1982 a The Burston Rebellion yn 1985.[[cite:pm-emor-dwb]] Yn ogystal â’i "
        "dwy BAFTA a’r Prix Italia, enillodd ddwy wobr Urdd yr Awduron ac, yn 1979, wobr Awdur y Flwyddyn.[[cite:f23c-cvm-statue]]",
        "## Llais yn y Western Mail",
        "Yn rhan olaf ei bywyd siaradai â Chymru bob wythnos. Ysgrifennodd golofn wythnosol i’r Western Mail hyd ddechrau 2013, y "
        "flwyddyn y bu farw, a phan adroddodd y BBC am ei marw galwodd hi’n un o brif awduron a ffeministiaid Cymru: awdur, sgriptiwr "
        "teledu, darlithydd a gwrthryfelwr gwyddonol.[[cite:g08-bbc-elainemorgan]] Yn 2011 enillodd ei cholofn iddi deitl Colofnydd "
        "y Flwyddyn.[[cite:f23c-cvm-statue]]",
        "Pan ddewiswyd hanner cant o Gymry mwyaf erioed yn 2016, fe’i disgrifiwyd nid yn unig fel llais ffeministaidd pwysig ond fel "
        "croniclydd disglair a theimladwy o fyw a heneiddio yng Nghymru.[[cite:g55-wo-50greatest]] Ym maes anthropoleg esblygiadol yr "
        "oedd y gwaith o’i heiddo a gododd fwyaf o drafod, yn anad dim syniad yr epa ddyfrol, a ddadleuodd mewn llyfr ar ôl "
        "llyfr.[[cite:f23c-cvm-statue]]",
        "## Y cerflun yn Aberpennar",
        "Ddydd Gwener 18 Mawrth 2022 daeth cannoedd o bobl ynghyd y tu allan i Ganolfan Feddygol Tŷ Calon Lân yn Aberpennar, y dref "
        "lle bu’n byw am y rhan fwyaf o’i hoes, i weld dadorchuddio cerflun efydd ohoni. Fe’i gwnaed gan y cerflunydd Emma Rodgers, a "
        "fynnai iddo fod yn ‘daith o ddarganfod’, gan uno celfyddyd a gwyddoniaeth gyrfa Elaine Morgan. Ymhlith y rhai a siaradodd y "
        "diwrnod hwnnw roedd Felicity Evans o BBC Cymru, Jane Hutt AS ac aelodau o’i theulu, ei mab Gareth yn eu plith.[[cite:f23c-cvm-statue]]",
        "Daeth y cerflun o ymgyrch Merched Mawreddog Monumental Welsh Women, a geisiai godi pum cerflun i bum Cymraes ar draws Cymru: "
        "Betty Campbell, Elaine Morgan, yr Arglwyddes Rhondda, Sarah Jane Rees ac Elizabeth Andrews. Ei hun hi oedd yr ail i’w godi, "
        "ar ôl cerflun Betty Campbell, y fenyw groenddu gyntaf i fod yn brifathrawes yng Nghymru.[[cite:f23c-cvm-statue]]",
        "## O Telelkebir Road i’r efydd",
        "Felly mae merch y pwmpiwr o Telelkebir Road, a gyhoeddodd ei stori gyntaf yn un ar ddeg oed ac a oedd y ferch gyntaf o’i "
        "hysgol i fynd i Rydychen, bellach yn eistedd mewn efydd yn y dref yn y cwm a wnaeth yn gartref iddi.[[cite:pm-emor-dwb,f23c-cvm-statue]] "
        "Ei dramâu, ei llyfrau a’i geiriau wythnosol i bobl Cymru yw’r hyn a adawodd ar ei hôl, ac mae’r cerflun yn Aberpennar yn "
        "sicrhau y bydd plant Cwm Cynon yn gwybod ei henw.",
    ],
)

# ================================================================ events/llywelyn-strikes-back
_c("f23c-lloyd2-1212", LS, "A History of Wales, vol. II, chapter XVII, pp. 637–641 and notes", LBY,
   ("Llywelyn, no doubt with Joan, spent Easter 1212 with John; the visit showed the crazy foundations of the king’s power amid "
    "his barons’ resentment, so Llywelyn had no reason to fear a second invasion and in the summer joined the new league for the "
    "destruction of the recently built castles: Llywelyn, Maelgwn, Rhys Gryg and Gwenwynwyn, who was being edged out by Robert of "
    "Vieuxpont, the king’s lieutenant in Powys; the revolt broke out at the end of June while John was in the north helping King "
    "William of Scotland; the pope released the insurgents from their allegiance, encouraged them to resist and freed their "
    "country from the burden of the interdict; Llywelyn recovered the Perfeddwlad except Rhuddlan and Degannwy and captured Robert "
    "the Wolf, long a thorn in the side of the Welsh; Gwenwynwyn besieged Vieuxpont at Mathrafal; Llywelyn shook himself free of "
    "the isolation of the previous year and regained his natural position as leader of the Welsh people. John gave up his French "
    "plans for a Welsh expedition to muster at Chester on 19 August; at Nottingham he wreaked his wrath on certain of the Welsh "
    "hostages (Gruffydd ap Llywelyn was spared); letters, one from Joan, disclosed a baronial conspiracy and on 16 August he "
    "countermanded the muster, ordering only the fleet at Chester to sail round the North Welsh coast; later he granted Rhos, "
    "Rhufoniog and Dyffryn Clwyd to Owain ap Dafydd and Gruffydd ap Rhodri, promising Arfon, Arllechwedd and Lleyn, without effect, "
    "for ‘Llywelyn, as the champion of Welsh liberty, was too firmly fixed in the affections of his people to be thus dislodged’; "
    "early in 1213 he took Rhuddlan and Degannwy; Gwenwynwyn kept Vieuxpont at bay at Carreghofa on the Tanat.",
    "Treuliodd Llywelyn, gyda Siwan mae’n siŵr, Basg 1212 gyda John; dangosodd yr ymweliad mor sigledig oedd grym y brenin ynghanol "
    "dicter ei farwniaid, felly nid oedd gan Lywelyn le i ofni ail ymosodiad ac yn yr haf ymunodd â’r cynghrair newydd i ddinistrio’r "
    "cestyll newydd: Llywelyn, Maelgwn, Rhys Gryg a Gwenwynwyn, a oedd yn cael ei wthio o’i diroedd gan Robert o Vieuxpont, "
    "rhaglaw’r brenin ym Mhowys; torrodd y gwrthryfel allan ddiwedd Mehefin tra oedd John yn y gogledd yn helpu’r Brenin Wiliam o’r "
    "Alban; rhyddhaodd y pab y tywysogion o’u teyrngarwch, eu hannog i wrthsefyll a rhyddhau eu gwlad o faich yr interdict; adferodd "
    "Llywelyn y Berfeddwlad ond Rhuddlan a Degannwy a dal Robert y Blaidd, draenen hir yn ystlys y Cymry; gwarchaeodd Gwenwynwyn ar "
    "Vieuxpont ym Mathrafal; ymryddhaodd Llywelyn o unigrwydd y flwyddyn cynt ac adennill ei le naturiol yn arweinydd y Cymry. "
    "Rhoes John heibio ei gynlluniau Ffrengig am ymgyrch i Gymru i ymgynnull yng Nghaer ar 19 Awst; yn Nottingham dialodd ar rai o’r "
    "gwystlon Cymreig (arbedwyd Gruffudd ap Llywelyn); datgelodd llythyrau, un gan Siwan, gynllwyn y barwniaid ac ar 16 Awst "
    "galwodd yr ymgynnull yn ôl, gan orchymyn i’r llynges yng Nghaer hwylio o amgylch arfordir y gogledd yn unig; wedyn rhoes Ros, "
    "Rhufoniog a Dyffryn Clwyd i Owain ap Dafydd a Gruffudd ap Rhodri, gan addo Arfon, Arllechwedd a Llŷn, heb effaith, oherwydd "
    "roedd Llywelyn, yn hyrwyddwr rhyddid Cymru, wedi ei wreiddio’n rhy ddwfn yn serch ei bobl; yn gynnar yn 1213 cymerodd Ruddlan a "
    "Degannwy; cadwodd Gwenwynwyn Vieuxpont draw yng Ngharreghwfa ar Danad."),
   L2)

ADD["event:Llywelyn strikes back"] = dict(
    en=[
        "## The League of 1212",
        "Rhys Gryg’s road to Llywelyn’s side began in the summer of 1212. At Easter that year Llywelyn, with Joan no doubt beside him, "
        "had kept the feast with King John, but the visit only showed him how shaky the king’s power was, for John’s own barons were "
        "full of anger against him. Llywelyn saw that he had no need to fear a second invasion, and that summer he joined, without "
        "a moment’s doubt, a new league formed in Wales to destroy the king’s new castles.[[cite:f23c-lloyd2-1212]]",
        "The league took in Llywelyn, Maelgwn and Rhys Gryg, and with them Gwenwynwyn of Powys, who was being pushed out of his lands "
        "by Robert of Vieuxpont, the king’s man in Powys. It broke out in sudden revolt at the end of June, while John was away in the "
        "north helping King William of Scotland. Gwenwynwyn laid siege to Vieuxpont in his new castle at Mathrafal, and Llywelyn "
        "captured a royal officer, Robert the Wolf, who had long been a thorn in the side of the Cymry.[[cite:f23c-lloyd2-1212]]",
        "## The Pope and the Interdict",
        "The pope added fuel to the flame. In his struggle to bring John to heel, he released the princes from their allegiance, urged "
        "them to resist with all their power, and rewarded them by freeing their country from the burden of the interdict. With such "
        "backing the rising went well. Lloyd judged that Llywelyn won something greater than land that year: he shook himself free of "
        "the dangerous isolation of 1211 and took back his natural place as the leader of the Welsh people.[[cite:f23c-lloyd2-1212]]",
        "## The King’s Answer",
        "John had meant to invade France that summer. Instead he resolved on a Welsh war that would crush Llywelyn once and for all, "
        "and through July and into August he gathered a great host, to meet at Chester on 19 August. A few days before, at Nottingham, "
        "he took out his anger on some of the Welsh hostages, who were put to death; Llywelyn’s son Gruffudd was spared.[[cite:f23c-lloyd2-1212]]",
        "Then letters reached him, one of them from his own daughter Joan, warning him of a plot among his barons to betray him or "
        "take him prisoner during the Welsh campaign. On 16 August he called off the muster. All that was left of the great attack "
        "was an order to the fleet at Chester to sail round the coast of north Wales and do what damage it could.[[cite:f23c-lloyd2-1212]]",
        "## Rivals Who Found No Footing",
        "Later that year John tried another way. He took up two of Llywelyn’s cousins, Owain ap Dafydd, who lived in England with his "
        "mother, and Gruffudd ap Rhodri, and granted them Rhos, Rhufoniog and Dyffryn Clwyd, promising them Arfon, Arllechwedd and "
        "Llŷn as well if they could win them. The grant came to nothing. Llywelyn, Lloyd writes, ‘as the champion of Welsh liberty, "
        "was too firmly fixed in the affections of his people to be thus dislodged’.[[cite:f23c-lloyd2-1212]]",
        "The year closed with Llywelyn more firmly set than ever. Early in 1213 he took Rhuddlan and Deganwy, the last two castles held "
        "for the king in Gwynedd, while his ally Gwenwynwyn held Robert of Vieuxpont at bay at Carreghofa on the Tanat. The prince "
        "whom John had meant to strip of his dominion in 1211 now stood at the head of the princes of Wales.[[cite:f23c-lloyd2-1212]]",
    ],
    cy=[
        "## Cynghrair 1212",
        "Dechreuodd llwybr Rhys Gryg at ochr Llywelyn yn haf 1212. Y Pasg hwnnw roedd Llywelyn, gyda Siwan wrth ei ochr mae’n siŵr, "
        "wedi cadw’r ŵyl gyda’r Brenin John, ond y cyfan a wnaeth yr ymweliad oedd dangos iddo mor sigledig oedd grym y brenin, "
        "oherwydd roedd barwniaid John ei hun yn llawn dicter tuag ato. Gwelodd Llywelyn nad oedd angen iddo ofni ail ymosodiad, a’r "
        "haf hwnnw ymunodd, heb eiliad o amheuaeth, â chynghrair newydd a ffurfiwyd yng Nghymru i ddinistrio cestyll newydd y "
        "brenin.[[cite:f23c-lloyd2-1212]]",
        "Roedd Llywelyn, Maelgwn a Rhys Gryg yn y cynghrair, a chyda hwy Gwenwynwyn o Bowys, a oedd yn cael ei wthio o’i diroedd gan "
        "Robert o Vieuxpont, dyn y brenin ym Mhowys. Torrodd allan yn wrthryfel sydyn ddiwedd Mehefin, tra oedd John i ffwrdd yn y "
        "gogledd yn helpu’r Brenin Wiliam o’r Alban. Gwarchaeodd Gwenwynwyn ar Vieuxpont yn ei gastell newydd ym Mathrafal, a daliodd "
        "Llywelyn swyddog brenhinol, Robert y Blaidd, a fu’n ddraenen hir yn ystlys y Cymry.[[cite:f23c-lloyd2-1212]]",
        "## Y pab a’r interdict",
        "Ychwanegodd y pab danwydd at y fflam. Yn ei frwydr i ddarostwng John, rhyddhaodd y tywysogion o’u teyrngarwch, eu hannog i "
        "wrthsefyll â’u holl nerth, a’u gwobrwyo drwy ryddhau eu gwlad o faich yr interdict. Gyda’r fath gefnogaeth aeth y codiad yn "
        "dda. Barnai Lloyd i Lywelyn ennill rhywbeth mwy na thir y flwyddyn honno: ymryddhaodd o unigrwydd peryglus 1211 ac adennill "
        "ei le naturiol yn arweinydd y Cymry.[[cite:f23c-lloyd2-1212]]",
        "## Ateb y brenin",
        "Bwriadai John oresgyn Ffrainc yr haf hwnnw. Yn lle hynny penderfynodd ar ryfel yng Nghymru a fyddai’n mathru Llywelyn unwaith "
        "ac am byth, a thrwy Orffennaf ac i mewn i Awst casglodd lu mawr, i ymgynnull yng Nghaer ar 19 Awst. Ychydig ddyddiau cynt, yn "
        "Nottingham, dialodd ei ddicter ar rai o’r gwystlon Cymreig, a rhoddwyd hwy i farwolaeth; arbedwyd Gruffudd, mab "
        "Llywelyn.[[cite:f23c-lloyd2-1212]]",
        "Yna cyrhaeddodd llythyrau, un ohonynt gan ei ferch ei hun, Siwan, yn ei rybuddio am gynllwyn ymhlith ei farwniaid i’w fradychu "
        "neu ei ddal yn garcharor yn ystod yr ymgyrch yng Nghymru. Ar 16 Awst galwodd yr ymgynnull yn ôl. Y cyfan a oedd ar ôl o’r "
        "ymosodiad mawr oedd gorchymyn i’r llynges yng Nghaer hwylio o amgylch arfordir y gogledd a gwneud pa niwed bynnag a "
        "allai.[[cite:f23c-lloyd2-1212]]",
        "## Cystadleuwyr heb droedle",
        "Yn ddiweddarach y flwyddyn honno rhoes John gynnig ar ffordd arall. Cododd ddau o gefndryd Llywelyn, Owain ap Dafydd, a oedd "
        "yn byw yn Lloegr gyda’i fam, a Gruffudd ap Rhodri, a rhoi iddynt Ros, Rhufoniog a Dyffryn Clwyd, gan addo Arfon, Arllechwedd a "
        "Llŷn hefyd pe gallent eu hennill. Ni ddaeth dim o’r rhodd. Roedd Llywelyn, medd Lloyd, fel hyrwyddwr rhyddid Cymru, wedi ei "
        "wreiddio’n rhy ddwfn yn serch ei bobl i’w symud felly.[[cite:f23c-lloyd2-1212]]",
        "Daeth y flwyddyn i ben gyda Llywelyn yn gadarnach nag erioed. Yn gynnar yn 1213 cymerodd Ruddlan a Deganwy, y ddau gastell olaf "
        "a ddelid dros y brenin yng Ngwynedd, tra cadwai ei gynghreiriad Gwenwynwyn Robert o Vieuxpont draw yng Ngharreghwfa ar Danad. "
        "Roedd y tywysog y bwriadai John ei ddiosg o’i dir yn 1211 bellach yn sefyll ar ben tywysogion Cymru.[[cite:f23c-lloyd2-1212]]",
    ],
)

# ================================================================ battles/korea
_c("f23c-nam-korea", ("National Army Museum", "Amgueddfa Genedlaethol y Fyddin"), "Korean War",
   ("National Army Museum, London, Explore", "Amgueddfa Genedlaethol y Fyddin, Llundain"),
   ("At 4.00am on 25 June 1950 the North Korean Army launched an all-out offensive against the South; the UN Security Council "
    "called on its members to support the Republic of Korea; American forces were sent quickly and troops of other nations, "
    "Britain among them, joined later; the 27th Commonwealth Brigade advanced rapidly north; the line at Imjin was held chiefly "
    "by the British 29th Brigade; from July 1951 British forces formed part of the 1st Commonwealth Division under Major-General "
    "James Cassels; two years of static fighting followed, often in extreme cold and heat; in October 1951 the division took part "
    "in Operation Commando, centred on a ridge overlooking the Imjin; at the Hook the Black Watch repulsed a Chinese attack in "
    "November 1952 and the Duke of Wellington’s held it in May 1953; the Armistice was signed at Panmunjom on 27 July 1953; about "
    "60,000 of the British armed forces served, many of them National Servicemen (National Service came into force in 1949 for "
    "all able-bodied men aged 17 to 21); over 1,100 killed and 2,600 wounded.",
    "Am 4 y bore ar 25 Mehefin 1950 lansiodd byddin Gogledd Corea ymosodiad llawn ar y De; galwodd Cyngor Diogelwch y CU ar ei "
    "aelodau i gefnogi Gweriniaeth Corea; anfonwyd lluoedd America’n gyflym ac ymunodd milwyr gwledydd eraill, Prydain yn eu plith, "
    "yn ddiweddarach; aeth 27ain Brigâd y Gymanwlad yn gyflym tua’r gogledd; daliwyd llinell yr Imjin yn bennaf gan 29ain Brigâd "
    "Prydain; o Orffennaf 1951 roedd lluoedd Prydain yn rhan o Adran 1af y Gymanwlad dan yr Uwchfrigadydd James Cassels; dilynodd "
    "dwy flynedd o ymladd llonydd, yn aml mewn oerfel a gwres eithafol; ym mis Hydref 1951 bu’r adran yn Ymgyrch Commando ar grib "
    "uwchben yr Imjin; ar yr Hook gyrrodd y Black Watch ymosodiad Tsieineaidd yn ôl ym mis Tachwedd 1952 a daliodd y Duke of "
    "Wellington’s hi ym mis Mai 1953; arwyddwyd y Cadoediad yn Panmunjom ar 27 Gorffennaf 1953; gwasanaethodd tua 60,000 o luoedd "
    "Prydain, llawer yn filwyr gwasanaeth cenedlaethol (daeth Gwasanaeth Cenedlaethol i rym yn 1949 i bob dyn abl 17 i 21 oed); "
    "dros 1,100 wedi eu lladd a 2,600 wedi eu clwyfo."),
   "https://www.nam.ac.uk/explore/korean-war")
_c("f23c-gov-kwmemorial", ("GOV.UK", "GOV.UK"), "Memorial to the Korean War unveiled in London",
   ("Ministry of Defence and Foreign and Commonwealth Office press release, 3 December 2014",
    "Datganiad i’r wasg y Weinyddiaeth Amddiffyn a’r Swyddfa Dramor, 3 Rhagfyr 2014"),
   ("A memorial to the Korean War, a gift from the Republic of Korea, was unveiled in central London on 3 December 2014, at a "
    "ceremony led by the Duke of Gloucester with the Defence Secretary and the South Korean Foreign Minister; a bronze statue of "
    "a British soldier by Philip Jackson stands before a carved obelisk of Portland stone on a base of Welsh slate; the north face "
    "reads that the Korean War was ‘the first UN action against aggression’, with forces from 21 countries and Britain the second-largest contributor after the United States; the south face records "
    "that 81,084 British servicemen served in the theatre of operations and 1,106 were killed in action, with 1,060 held as prisoners of war.",
    "Dadorchuddiwyd cofeb i Ryfel Corea, rhodd gan Weriniaeth Corea, yng nghanol Llundain ar 3 Rhagfyr 2014, mewn seremoni dan "
    "arweiniad Dug Caerloyw gyda’r Ysgrifennydd Amddiffyn a Gweinidog Tramor De Corea; saif cerflun efydd o filwr Prydeinig gan "
    "Philip Jackson o flaen obelisg cerfiedig o garreg Portland ar sylfaen o lechen Gymreig; mae’r wyneb gogleddol yn dweud mai "
    "Rhyfel Corea oedd gweithred gyntaf y CU yn erbyn ymosodedd, gyda lluoedd o 21 o wledydd a Phrydain yn ail gyfrannwr mwyaf ar ôl yr Unol Daleithiau; mae’r wyneb deheuol yn cofnodi i "
    "81,084 o filwyr Prydain wasanaethu yno ac i 1,106 gael eu lladd mewn brwydr, a 1,060 yn garcharorion rhyfel."),
   "https://www.gov.uk/government/news/memorial-to-the-korean-war-unveiled-in-london")

ADD["battle:korea1951"] = dict(
    en=[
        "## A War That Began in June 1950",
        "The country whose rise Tudor Price admired had been torn in two by a war that began at four in the morning on 25 June 1950, "
        "when the North Korean army launched an all-out offensive against the South. The Security Council of the United Nations "
        "called on its members to support the Republic of Korea. American forces were sent quickly, and troops from other nations, "
        "Britain among them, came after.[[cite:f23c-nam-korea]]",
        "The first British troops fought in the 27th Commonwealth Brigade, which advanced rapidly north, and in the 29th Brigade, which "
        "held the line on the Imjin. From July 1951 the British forces formed part of the 1st Commonwealth Division under "
        "Major-General James Cassels.[[cite:f23c-nam-korea]] It was in the 29th Brigade of that division that the Welch took their place "
        "in September 1951.[[cite:b3m-kwm-maindy]]",
        "## Two Years in the Line",
        "Two years of static fighting followed, often in extreme cold and heat. In October 1951 the division took part in Operation "
        "Commando, which centred on a ridge overlooking the Imjin River. At the Hook, in November 1952, the month the Welch handed over "
        "their positions, the Black Watch drove off a Chinese attack, and in May 1953 the Hook was held again by the Duke of "
        "Wellington’s Regiment, the battalion that had taken over from the Welch.[[cite:f23c-nam-korea,b3m-kwm-maindy]]",
        "Many of the men who served were young national servicemen like Emerest Moore. National Service had come into force in 1949 for "
        "every able-bodied man between seventeen and twenty-one, and of the 60,000 or so members of the British forces who served in "
        "Korea, many were national servicemen.[[cite:f23c-nam-korea]]",
        "## The Armistice",
        "The fighting ended with an armistice signed at Panmunjom on 27 July 1953. The British forces had lost over 1,100 killed and "
        "2,600 wounded.[[cite:f23c-nam-korea]]",
        "## A Memorial on Welsh Slate",
        "On 3 December 2014 a national memorial to the British who served in Korea was unveiled in central London, a gift from the "
        "Republic of Korea. The Duke of Gloucester led the commemoration with the Defence Secretary and the Foreign Minister of South "
        "Korea. The memorial is a bronze statue of a British soldier by the sculptor Philip Jackson, standing before a carved obelisk "
        "of Portland stone, and it rests on a base of Welsh slate.[[cite:f23c-gov-kwmemorial]]",
        "On its north face it calls the Korean War ‘the first UN action against aggression’, fought by forces from twenty-one countries, with Britain the second largest contributor after the United States. "
        "On its south face it records that 81,084 British servicemen served in the theatre of war and that 1,106 were killed in "
        "action, while 1,060 were held as prisoners of war.[[cite:f23c-gov-kwmemorial]] In Cardiff the old soldiers of the Welch remember their own thirty-two at Maindy Barracks, "
        "where the Kohima words are read for the young men from Wales who gave their today on the hills of Korea.[[cite:b3m-kwm-maindy]]",
    ],
    cy=[
        "## Rhyfel a ddechreuodd ym Mehefin 1950",
        "Roedd y wlad yr edmygai Tudor Price ei chodiad wedi ei rhwygo’n ddwy gan ryfel a ddechreuodd am bedwar y bore ar 25 Mehefin "
        "1950, pan lansiodd byddin Gogledd Corea ymosodiad llawn ar y De. Galwodd Cyngor Diogelwch y Cenhedloedd Unedig ar ei aelodau i "
        "gefnogi Gweriniaeth Corea. Anfonwyd lluoedd America’n gyflym, a daeth milwyr o wledydd eraill, Prydain yn eu plith, ar eu "
        "hôl.[[cite:f23c-nam-korea]]",
        "Ymladdodd y milwyr Prydeinig cyntaf yn 27ain Brigâd y Gymanwlad, a aeth yn gyflym tua’r gogledd, ac yn y 29ain Frigâd, a "
        "ddaliodd y llinell ar yr Imjin. O Orffennaf 1951 roedd lluoedd Prydain yn rhan o Adran 1af y Gymanwlad dan yr Uwchfrigadydd "
        "James Cassels.[[cite:f23c-nam-korea]] Yn 29ain Brigâd yr adran honno y cymerodd y Gatrawd Gymreig ei lle ym mis Medi "
        "1951.[[cite:b3m-kwm-maindy]]",
        "## Dwy flynedd yn y llinell",
        "Dilynodd dwy flynedd o ymladd llonydd, yn aml mewn oerfel a gwres eithafol. Ym mis Hydref 1951 bu’r adran yn Ymgyrch Commando, "
        "a oedd yn canoli ar grib uwchben afon Imjin. Ar yr Hook, ym mis Tachwedd 1952, y mis y trosglwyddodd y Gatrawd Gymreig ei "
        "safleoedd, gyrrodd y Black Watch ymosodiad Tsieineaidd yn ôl, ac ym mis Mai 1953 daliwyd yr Hook eto gan Gatrawd y Duke of "
        "Wellington, y bataliwn a gymerodd le’r Gatrawd Gymreig.[[cite:f23c-nam-korea,b3m-kwm-maindy]]",
        "Roedd llawer o’r dynion a wasanaethodd yn filwyr gwasanaeth cenedlaethol ifanc fel Emerest Moore. Roedd Gwasanaeth "
        "Cenedlaethol wedi dod i rym yn 1949 i bob dyn abl rhwng dwy ar bymtheg ac un ar hugain oed, ac o’r tua 60,000 o aelodau "
        "lluoedd Prydain a wasanaethodd yng Nghorea, roedd llawer yn filwyr gwasanaeth cenedlaethol.[[cite:f23c-nam-korea]]",
        "## Y cadoediad",
        "Daeth yr ymladd i ben gyda chadoediad a arwyddwyd yn Panmunjom ar 27 Gorffennaf 1953. Roedd lluoedd Prydain wedi colli dros "
        "1,100 wedi eu lladd a 2,600 wedi eu clwyfo.[[cite:f23c-nam-korea]]",
        "## Cofeb ar lechen Gymreig",
        "Ar 3 Rhagfyr 2014 dadorchuddiwyd cofeb genedlaethol i’r Prydeinwyr a wasanaethodd yng Nghorea yng nghanol Llundain, rhodd gan "
        "Weriniaeth Corea. Arweiniodd Dug Caerloyw y coffáu gyda’r Ysgrifennydd Amddiffyn a Gweinidog Tramor De Corea. Cerflun efydd o "
        "filwr Prydeinig gan y cerflunydd Philip Jackson yw’r gofeb, yn sefyll o flaen obelisg cerfiedig o garreg Portland, ac mae’n "
        "gorffwys ar sylfaen o lechen Gymreig.[[cite:f23c-gov-kwmemorial]]",
        "Ar ei hwyneb gogleddol mae’n galw Rhyfel Corea yn weithred gyntaf y Cenhedloedd Unedig yn erbyn ymosodedd, a ymladdwyd gan "
        "luoedd o un ar hugain o wledydd, a Phrydain yn cyfrannu fwyaf ond yr Unol Daleithiau. Ar ei hwyneb deheuol mae’n cofnodi i 81,084 o filwyr Prydain wasanaethu ym maes y rhyfel ac i "
        "1,106 gael eu lladd mewn brwydr, tra daliwyd 1,060 yn garcharorion rhyfel.[[cite:f23c-gov-kwmemorial]] Yng Nghaerdydd mae hen filwyr y Gatrawd Gymreig yn cofio eu "
        "dau ddeg dau eu hunain ym Marics Maindy, lle darllenir geiriau Kohima dros y dynion ifanc o Gymru a roddodd eu heddiw ar "
        "fryniau Corea.[[cite:b3m-kwm-maindy]]",
    ],
)

# ================================================================ people/doged
_c("f23c-wcd-doged", WS, "A Welsh Classical Dictionary: Doged ap Cedig ap Ceredig", WBY,
   ("The saint of Llanddoged, on the Conwy about two miles north of Llanrwst; by the ode of Ieuan Llwyd Brydydd he was son of Cedig "
    "ap Ceredig and is called Doged Frenin; a late version of Bonedd y Saint (§95) has ‘Doget vrenhin ap Cedic ap Cunedha wledic’, "
    "and Achau’r Saint (§30) the same without ‘vrenhin’; the omission of Ceredig is clearly a mistake; in Culhwch and Olwen Cilydd "
    "was advised to take the wife of Doget Vrenhin, slew the king and brought home his wife and daughter.",
    "Sant Llanddoged, ar y Conwy tua dwy filltir i’r gogledd o Lanrwst; yn ôl awdl Ieuan Llwyd Brydydd roedd yn fab i Gedig ap "
    "Ceredig a’i alw’n Doged Frenin; mae fersiwn diweddar o Fonedd y Saint (§95) yn rhoi ‘Doget vrenhin ap Cedic ap Cunedha "
    "wledic’, ac Achau’r Saint (§30) yr un peth heb ‘vrenhin’; camgymeriad amlwg yw gollwng Ceredig; yn Culhwch ac Olwen cynghorwyd "
    "Cilydd i gymryd gwraig Doged Frenin, lladdodd y brenin a dod â’i wraig a’i ferch adref."),
   WCD)
_c("f23c-wcd-afan", WS, "A Welsh Classical Dictionary: Afan Buellt, St", WBY,
   ("Son of Cedig Draws ap Ceredig ap Cunedda Wledig, from the genealogies; his mother was Tegfedd ferch Tegid Foel of Penllyn; "
    "saint of Llanafan Trawsgoed in Ceredigion and Llanafan Fawr in Buellt, where his tomb is shown with the inscription ‘HIC "
    "IACET SANCTUS AVANUS EPISCOPUS’; one of the three saints of Llantrisant in Anglesey; commemorated on 16 November.",
    "Mab Cedig Draws ap Ceredig ap Cunedda Wledig, o’r achau; ei fam oedd Tegfedd ferch Tegid Foel o Benllyn; sant Llanafan "
    "Trawsgoed yng Ngheredigion a Llanafan Fawr ym Muellt, lle dangosir ei fedd gyda’r arysgrif ‘HIC IACET SANCTUS AVANUS "
    "EPISCOPUS’; un o dri sant Llantrisant ym Môn; ei ŵyl ar 16 Tachwedd."),
   WCD)
_c("f23c-lbs-cedig", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. II, p. 287 (S. David)",
   ("S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. II, 1908",
    "S. Baring-Gould a J. Fisher, The Lives of the British Saints, cyf. II, 1908"),
   ("The manuscripts differ as to the father of Sant, Dewi’s father: some give him as son of Ceredig ab Cunedda Wledig, others as son "
    "of Cedig ab Ceredig; more of the authorities of the thirteenth to fifteenth centuries give Ceredig, and Peniarth MSS. 16 and 45 "
    "and Llanstephan MS. 28 give Cedig; ‘Of Cedig nothing is known save that he was the father of SS. Afan Buellt and Doged.’",
    "Mae’r llawysgrifau’n anghytuno am dad Sant, tad Dewi: rhai’n ei roi’n fab i Geredig ab Cunedda Wledig, eraill yn fab i Gedig "
    "ab Ceredig; rhydd mwy o awdurdodau’r drydedd ganrif ar ddeg hyd y bymthegfed Geredig, a rhydd Peniarth 16 a 45 a Llansteffan 28 "
    "Gedig; ni wyddys dim am Gedig ond mai ef oedd tad y seintiau Afan Buellt a Doged."),
   "https://archive.org/details/livesofbritishsa02bariuoft")
_c("f23c-cadw-llanddoged", ("Cadw", "Cadw"), "Church of St Ddoged, Llanddoged (listed building 91)",
   ("Cadw, Full Report for Listed Buildings, record 91, designated 23 June 1967", "Cadw, Adroddiad Llawn Adeiladau Rhestredig, cofnod 91, dynodwyd 23 Mehefin 1967"),
   ("Grade II*; prominently sited in the centre of the village within a raised, circular churchyard with rubble walls, which Cadw "
    "takes to imply an early site; a late medieval double-naved church substantially remodelled in 1838–9 by the Rev. Thomas "
    "Davies with the help of his friend the Rev. David Owen of Eglwysbach; a plaque over the south door reads ‘Rebuilt AD 1839 by "
    "T. Davies, Rector’; some sixteenth-century arched-light windows survive; inside are box pews, tiered seating at the west end "
    "inscribed ‘Boys’ and ‘Girls’, a medieval octagonal font, a central pulpit on the north aisle and, behind it, paintings of "
    "Jesus and the Royal Arms with Welsh inscriptions, one to ‘honour the king’; ‘a fine North-Walian example of a pre-Oxford "
    "Movement Church’; listed for its medieval origins and its rare interior.",
    "Gradd II*; yn amlwg yng nghanol y pentref mewn mynwent gron uchel â waliau rwbel, sydd yn ôl Cadw’n awgrymu safle cynnar; eglwys "
    "ddau gorff o ddiwedd yr Oesoedd Canol a ailwampiwyd yn helaeth yn 1838–9 gan y Parch. Thomas Davies gyda help ei gyfaill y "
    "Parch. David Owen o Eglwys-bach; mae llechen uwchben y drws deheuol yn dweud ‘Rebuilt AD 1839 by T. Davies, Rector’; erys rhai "
    "ffenestri o’r unfed ganrif ar bymtheg; y tu mewn mae corau caeedig, seddau grisiog yn y pen gorllewinol a ‘Boys’ a ‘Girls’ "
    "arnynt, bedyddfaen wythonglog canoloesol, pulpud canolog ac, y tu ôl iddo, lluniau o Iesu a’r Arfbais Frenhinol gydag "
    "arysgrifau Cymraeg, un i ‘anrhydeddu’r brenin’; enghraifft gain o eglwys yn y gogledd cyn Mudiad Rhydychen; fe’i rhestrwyd am "
    "ei gwreiddiau canoloesol a’i thu mewn prin."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=91")

ADD["person:doged"] = dict(
    en=[
        "## Kin of the Saints of Ceredigion",
        "The Cedig of the Red Book shares his name with Doged’s own father, and the old pedigrees keep Doged firmly among the "
        "descendants of Cunedda. A late version of Bonedd y Saint, the Descent of the Saints, writes ‘Doget vrenhin ap Cedic ap "
        "Cunedha wledic’, Doged the King son of Cedig son of Cunedda Wledig, and Achau’r Saint gives the same line without the word "
        "for king. The scholar Peter Bartrum judged that the dropping of Ceredig between Cedig and Cunedda was plainly a "
        "mistake.[[cite:f23c-wcd-doged]]",
        "Of Cedig himself, the Lives of the British Saints says, nothing is known except that he was the father of two saints, Afan "
        "Buellt and Doged. Some of the old manuscripts make Sant, the father of Dewi Sant, a son of Cedig ab Ceredig too, though more "
        "of them give Sant as a son of Ceredig. Either way, Doged belonged to the same royal house of Ceredigion as the patron saint "
        "of Wales.[[cite:f23c-lbs-cedig]]",
        "## Afan Buellt, His Brother",
        "Doged’s brother is better remembered in mid Wales. Afan Buellt is the saint of Llanafan Trawsgoed in Ceredigion and of "
        "Llanafan Fawr in Buellt, and at Llanafan Fawr his tomb is shown with an inscription that calls him a bishop: HIC IACET "
        "SANCTUS AVANUS EPISCOPUS, here lies Saint Afan the bishop. He is also one of the three saints of Llantrisant in Anglesey, and "
        "his feast falls on 16 November. The pedigrees name his mother as Tegfedd, daughter of Tegid Foel of Penllyn.[[cite:f23c-wcd-afan]]",
        "So the two brothers stand in two parts of Wales, Afan among the hills of Buellt and Doged above the Conwy, each the patron of "
        "a church that still bears his name.[[cite:f23c-wcd-afan,f23c-wcd-doged]]",
        "## The Church on the Hill",
        "Doged’s own church still stands in the middle of Llanddoged, high in a raised, circular churchyard with walls of rubble stone, "
        "which Cadw takes as the mark of a very early church site. It is listed at Grade II*. The church is late medieval, with two "
        "naves side by side under slate roofs, and some of its sixteenth-century stone windows still survive.[[cite:f23c-cadw-llanddoged]]",
        "In 1838 and 1839 the rector, the Rev. Thomas Davies, remodelled it with the help of his friend the Rev. David Owen of "
        "Eglwysbach, and a sandstone plaque above the south door still reads ‘Rebuilt AD 1839 by T. Davies, Rector’. Inside are a "
        "medieval eight-sided font, box pews, tiered seats at the west end marked ‘Boys’ and ‘Girls’, and a pulpit set in the middle "
        "of the north nave.[[cite:f23c-cadw-llanddoged]]",
        "Behind the pulpit hang a painting of Jesus and the Royal Arms, with inscriptions in Cymraeg, one of them bidding the people "
        "to honour the king. Cadw calls the whole arrangement a fine North Walian example of a church from before the Oxford Movement, "
        "and it was listed for its medieval origins and its rare interior.[[cite:f23c-cadw-llanddoged]] In the church that grew, it "
        "may be, over the place where King Doged fell, and where the poet came to be healed, the people of the parish still gather.",
    ],
    cy=[
        "## Câr i seintiau Ceredigion",
        "Mae Cedig y Llyfr Coch yn rhannu ei enw â thad Doged ei hun, ac mae’r hen achau’n cadw Doged yn gadarn ymhlith disgynyddion "
        "Cunedda. Mae fersiwn diweddar o Fonedd y Saint yn ysgrifennu ‘Doget vrenhin ap Cedic ap Cunedha wledic’, Doged Frenin fab "
        "Cedig fab Cunedda Wledig, ac mae Achau’r Saint yn rhoi’r un llinach heb y gair brenin. Barnai’r ysgolhaig Peter Bartrum mai "
        "camgymeriad amlwg oedd gollwng Ceredig rhwng Cedig a Chunedda.[[cite:f23c-wcd-doged]]",
        "Am Gedig ei hun, medd y Lives of the British Saints, ni wyddys dim ond mai ef oedd tad dau sant, Afan Buellt a Doged. Mae rhai "
        "o’r hen lawysgrifau’n gwneud Sant, tad Dewi Sant, yn fab i Gedig ab Ceredig hefyd, er bod mwy ohonynt yn rhoi Sant yn fab i "
        "Geredig. Y naill ffordd neu’r llall, roedd Doged yn perthyn i’r un tŷ brenhinol yng Ngheredigion â nawddsant Cymru.[[cite:f23c-lbs-cedig]]",
        "## Afan Buellt, ei frawd",
        "Cofir brawd Doged yn well yng nghanolbarth Cymru. Afan Buellt yw sant Llanafan Trawsgoed yng Ngheredigion a Llanafan Fawr ym "
        "Muellt, ac yn Llanafan Fawr dangosir ei fedd gydag arysgrif sy’n ei alw’n esgob: HIC IACET SANCTUS AVANUS EPISCOPUS, yma y "
        "gorwedd Sant Afan yr esgob. Mae hefyd yn un o dri sant Llantrisant ym Môn, a’i ŵyl yw 16 Tachwedd. Mae’r achau’n enwi ei fam "
        "yn Degfedd, merch Tegid Foel o Benllyn.[[cite:f23c-wcd-afan]]",
        "Felly saif y ddau frawd mewn dwy ran o Gymru, Afan ymhlith bryniau Buellt a Doged uwchben y Conwy, y naill a’r llall yn nawddsant "
        "eglwys sy’n dal i ddwyn ei enw.[[cite:f23c-wcd-afan,f23c-wcd-doged]]",
        "## Yr eglwys ar y bryn",
        "Mae eglwys Doged ei hun yn dal i sefyll yng nghanol Llanddoged, yn uchel mewn mynwent gron wedi ei chodi, â waliau o gerrig "
        "rwbel, sydd yn ôl Cadw’n arwydd o safle eglwys gynnar iawn. Mae wedi ei rhestru’n Radd II*. Eglwys o ddiwedd yr Oesoedd Canol "
        "yw hi, â dau gorff ochr yn ochr dan doeau llechi, ac erys rhai o’i ffenestri carreg o’r unfed ganrif ar bymtheg.[[cite:f23c-cadw-llanddoged]]",
        "Yn 1838 a 1839 ailwampiodd y rheithor, y Parch. Thomas Davies, hi gyda help ei gyfaill y Parch. David Owen o Eglwys-bach, ac "
        "mae llechen dywodfaen uwchben y drws deheuol yn dal i ddweud ‘Rebuilt AD 1839 by T. Davies, Rector’. Y tu mewn mae bedyddfaen "
        "wythonglog canoloesol, corau caeedig, seddau grisiog yn y pen gorllewinol a ‘Boys’ a ‘Girls’ arnynt, a phulpud wedi ei osod "
        "yng nghanol y corff gogleddol.[[cite:f23c-cadw-llanddoged]]",
        "Y tu ôl i’r pulpud mae llun o Iesu a’r Arfbais Frenhinol, gydag arysgrifau Cymraeg, un ohonynt yn galw’r bobl i anrhydeddu’r "
        "brenin. Geilw Cadw’r cyfan yn enghraifft gain o eglwys yn y gogledd o’r cyfnod cyn Mudiad Rhydychen, ac fe’i rhestrwyd am ei "
        "gwreiddiau canoloesol a’i thu mewn prin.[[cite:f23c-cadw-llanddoged]] Yn yr eglwys a dyfodd, efallai, dros y fan lle syrthiodd "
        "y Brenin Doged, a lle daeth y bardd i gael iachâd, mae pobl y plwyf yn dal i ymgynnull.",
    ],
)

# ================================================================ battles/bunker-hill
_c("f23c-cary-1776", ("Cary and McCance, Regimental Records", "Cary a McCance, Regimental Records"),
   "Regimental Records of the Royal Welch Fusiliers, vol. I, pp. 157–162 (1775–1776)",
   ("A. D. L. Cary and S. McCance, Regimental Records of the Royal Welch Fusiliers (late the 23rd Foot), vol. I, 1921",
    "A. D. L. Cary a S. McCance, Regimental Records of the Royal Welch Fusiliers (late the 23rd Foot), cyf. I, 1921"),
   ("Through the winter of 1775–6 Washington, commander-in-chief since June, kept the blockade so close that the garrison, on short "
    "rations, suffered greatly; on 2 March a battery opened on the west of the town and on the 5th another from the eastern shore, "
    "firing for fourteen days, borne unflinchingly; the Americans had seized Dorchester Hill on 4 March, with hogsheads of stones "
    "chained together to be let loose on attackers; Howe evacuated, and by 17 March the garrison and about 2,000 loyal inhabitants "
    "sailed for Halifax, reached on 2 April; the 23rd embarked 26 officers, 27 sergeants, 11 drummers and 297 privates; an April "
    "return gives a total of 388; forty of 404 German recruits were assigned to the 23rd; with the 44th and 64th it formed the 6th "
    "Brigade under Brigadier-General Agnew; sailed from Halifax on 11 June in the Elinor and Hudson, reached Sandy Hook on 29 June "
    "and landed unopposed on Staten Island on 3 July; on 22 August the army landed at Gravesend Bay, Long Island; Clinton’s march by "
    "Bedford turned the American left and the Americans lost quite 2,000 killed, drowned or taken; the 23rd lost a sergeant and six "
    "rank and file killed, and Captain Grey Grove, a sergeant and 26 rank and file wounded; two days later Washington made ‘a "
    "masterly retreat’ across a mile of water to New York without losing a man; on 22 October Agnew’s 6th went to Mamaroneck; on 16 "
    "November four columns converged on Fort Washington, the 23rd in the southern one under Lord Percy, which carried the outer "
    "works, with one sergeant wounded; 2,818 Americans were taken; the British wintered between the Hackensack and the Delaware.",
    "Drwy aeaf 1775–6 cadwodd Washington, pencadlywydd ers Mehefin, y gwarchae mor dynn nes i’r garsiwn, ar ddognau byr, ddioddef yn "
    "fawr; ar 2 Mawrth agorodd batri ar orllewin y dref ac ar y 5ed un arall o’r lan ddwyreiniol, yn tanio am bythefnos, a’r garsiwn "
    "yn dal yn ddiysgog; roedd yr Americanwyr wedi cipio Bryn Dorchester ar 4 Mawrth, gyda chasgenni o gerrig wedi eu cadwyno ynghyd "
    "i’w gollwng ar ymosodwyr; gadawodd Howe, ac erbyn 17 Mawrth hwyliodd y garsiwn a thua 2,000 o drigolion teyrngar am Halifax, a "
    "gyrhaeddwyd ar 2 Ebrill; aeth 26 swyddog, 27 rhingyll, 11 drymiwr a 297 milwr o’r 23ain ar fwrdd llong; mae rhestr Ebrill yn "
    "rhoi 388 i gyd; rhoddwyd deugain o 404 o recriwtiaid Almaenig i’r 23ain; gyda’r 44ain a’r 64ain ffurfiodd y 6ed Frigâd dan y "
    "Brigadydd Agnew; hwyliodd o Halifax ar 11 Mehefin yn yr Elinor a’r Hudson, cyrraedd Sandy Hook ar 29 Mehefin a glanio’n ddiwrthwynebiad "
    "ar Ynys Staten ar 3 Gorffennaf; ar 22 Awst glaniodd y fyddin ym Mae Gravesend, Long Island; trodd ymdaith Clinton heibio Bedford "
    "ystlys chwith America a chollodd yr Americanwyr tua 2,000 wedi eu lladd, eu boddi neu eu dal; collodd y 23ain ringyll a chwech "
    "o filwyr wedi eu lladd, a chlwyfwyd y Capten Grey Grove, rhingyll a 26 o filwyr; ddeuddydd wedyn enciliodd Washington yn "
    "feistrolgar dros filltir o ddŵr i Efrog Newydd heb golli dyn; ar 22 Hydref aeth 6ed Agnew i Mamaroneck; ar 16 Tachwedd cydgyfarfu "
    "pedair colofn ar Fort Washington, y 23ain yn yr un ddeheuol dan yr Arglwydd Percy, a gipiodd y gwaith allanol, gydag un rhingyll "
    "wedi ei glwyfo; daliwyd 2,818 o Americanwyr; gaeafodd y Prydeinwyr rhwng afonydd Hackensack a Delaware."),
   "https://archive.org/download/royalwelchfusiliers-v1/RoyalWelchFusiliersV1_djvu.txt")

ADD["battle:bunkerhill1775"] = dict(
    en=[
        "## The Last Weeks in Boston",
        "Those last months of the blockade were hard. Through the winter of 1775–76 George Washington, made commander-in-chief of the "
        "American armies that June, kept Boston so closely shut in that the garrison, living on short rations, suffered greatly from "
        "hunger and weariness. On 2 March an American battery opened fire on the west side of the town, and on 5 March another on the "
        "eastern shore. For fourteen days both kept up their fire, and the garrison bore it unflinchingly.[[cite:f23c-cary-1776]]",
        "On 4 March the Americans had seized Dorchester Hill and made their works there almost impregnable, with hogsheads full of "
        "stones chained together, ready to be let loose on any attackers. Howe saw that the hill could not be carried, and by 17 March "
        "the garrison, with about two thousand loyal townspeople, was on board ship for Halifax in Nova Scotia, which they reached on "
        "2 April. The 23rd embarked 26 officers, 27 sergeants, 11 drummers and 297 privates.[[cite:f23c-cary-1776]]",
        "## From Halifax to Staten Island",
        "At Halifax the regiment was built up again. A return made in April gives its strength as 388 of all ranks, and in May forty "
        "German recruits sent out from home were given to the 23rd. With the 44th and 64th Regiments it formed the 6th Brigade under "
        "Brigadier-General Agnew. It sailed from Halifax on 11 June in the transports Elinor and Hudson, reached Sandy Hook at the mouth "
        "of the Hudson on 29 June, and landed unopposed on Staten Island on 3 July.[[cite:f23c-cary-1776]]",
        "## Long Island",
        "On 22 August the army began landing at Gravesend Bay on Long Island. In the battle that followed, Clinton’s march round by "
        "Bedford turned the American left, and the Americans lost some two thousand men killed, drowned or taken. The 23rd lost a "
        "sergeant and six rank and file killed, and Captain Grey Grove, a sergeant and twenty-six rank and file wounded.[[cite:f23c-cary-1776]]",
        "Two days later Washington, judging his position on Long Island untenable, made what the regiment’s own historians call a "
        "masterly retreat across a mile of water to New York, without the loss of a man.[[cite:f23c-cary-1776]]",
        "## Fort Washington",
        "In the autumn the Fusiliers moved north with Howe’s army, and on 22 October Agnew’s brigade was sent to hold a post at "
        "Mamaroneck. On 16 November four columns closed in on Fort Washington, on the Hudson. The 23rd marched in the southern column "
        "under Lord Percy, which overcame great difficulties and carried the outer works in front of it, at the cost of one sergeant "
        "wounded.[[cite:f23c-cary-1776]]",
        "The fort surrendered with 2,818 men. As winter set in the armies went into winter quarters, the British between the "
        "Hackensack and the Delaware rivers.[[cite:f23c-cary-1776]] So the regiment that had left most of its grenadiers on the hill "
        "above Boston, and had led its goat round the table on St David’s Day there, fought on through the whole of the next "
        "year’s campaign.",
    ],
    cy=[
        "## Wythnosau olaf Boston",
        "Bu misoedd olaf y gwarchae’n galed. Drwy aeaf 1775–76 cadwodd George Washington, a wnaed yn bencadlywydd byddinoedd America y "
        "Mehefin hwnnw, Boston dan warchae mor dynn nes i’r garsiwn, yn byw ar ddognau byr, ddioddef yn fawr o newyn a blinder. Ar 2 "
        "Mawrth agorodd batri Americanaidd dân ar ochr orllewinol y dref, ac ar 5 Mawrth un arall ar y lan ddwyreiniol. Am bedwar "
        "diwrnod ar ddeg daliodd y ddau i danio, a goddefodd y garsiwn y cyfan yn ddiysgog.[[cite:f23c-cary-1776]]",
        "Ar 4 Mawrth roedd yr Americanwyr wedi cipio Bryn Dorchester a gwneud eu gwaith yno bron yn anorchfygol, gyda chasgenni’n llawn "
        "cerrig wedi eu cadwyno ynghyd, yn barod i’w gollwng ar unrhyw ymosodwyr. Gwelodd Howe na ellid cipio’r bryn, ac erbyn 17 Mawrth "
        "roedd y garsiwn, gyda thua dwy fil o drigolion teyrngar, ar fwrdd llongau am Halifax yn Nova Scotia, a gyrhaeddwyd ar 2 Ebrill. "
        "Aeth 26 swyddog, 27 rhingyll, 11 drymiwr a 297 milwr cyffredin o’r 23ain ar fwrdd llong.[[cite:f23c-cary-1776]]",
        "## O Halifax i Ynys Staten",
        "Yn Halifax adeiladwyd y gatrawd eto. Mae rhestr a wnaed ym mis Ebrill yn rhoi ei nerth yn 388 o bob gradd, ac ym mis Mai "
        "rhoddwyd i’r 23ain ddeugain o recriwtiaid Almaenig a anfonwyd o gartref. Gyda’r 44ain a’r 64ain Gatrawd ffurfiodd y 6ed Frigâd "
        "dan y Brigadydd Agnew. Hwyliodd o Halifax ar 11 Mehefin yn y llongau cludo Elinor a Hudson, cyrraedd Sandy Hook yng ngheg afon "
        "Hudson ar 29 Mehefin, a glanio heb wrthwynebiad ar Ynys Staten ar 3 Gorffennaf.[[cite:f23c-cary-1776]]",
        "## Long Island",
        "Ar 22 Awst dechreuodd y fyddin lanio ym Mae Gravesend ar Long Island. Yn y frwydr a ddilynodd, trodd ymdaith Clinton heibio "
        "Bedford ystlys chwith America, a chollodd yr Americanwyr tua dwy fil o ddynion wedi eu lladd, eu boddi neu eu dal. Collodd y "
        "23ain ringyll a chwech o filwyr wedi eu lladd, a chlwyfwyd y Capten Grey Grove, rhingyll a chwech ar hugain o "
        "filwyr.[[cite:f23c-cary-1776]]",
        "Ddeuddydd wedyn barnodd Washington na ellid dal ei safle ar Long Island, a gwnaeth yr hyn a eilw haneswyr y gatrawd ei hun yn "
        "enciliad meistrolgar dros filltir o ddŵr i Efrog Newydd, heb golli’r un dyn.[[cite:f23c-cary-1776]]",
        "## Fort Washington",
        "Yn yr hydref symudodd y Ffiwsilwyr tua’r gogledd gyda byddin Howe, ac ar 22 Hydref anfonwyd brigâd Agnew i ddal safle ym "
        "Mamaroneck. Ar 16 Tachwedd caeodd pedair colofn am Fort Washington, ar afon Hudson. Gorymdeithiodd y 23ain yn y golofn ddeheuol "
        "dan yr Arglwydd Percy, a orchfygodd anawsterau mawr a chipio’r gwaith allanol o’i blaen, ar gost un rhingyll wedi ei "
        "glwyfo.[[cite:f23c-cary-1776]]",
        "Ildiodd y gaer gyda 2,818 o ddynion. Wrth i’r gaeaf gau aeth y byddinoedd i’w llety gaeaf, y Prydeinwyr rhwng afonydd "
        "Hackensack a Delaware.[[cite:f23c-cary-1776]] Felly ymladdodd y gatrawd a adawodd y rhan fwyaf o’i grenadwyr ar y bryn uwchben "
        "Boston, ac a arweiniodd ei gafr o amgylch y bwrdd ar Ddydd Gŵyl Dewi yno, ymlaen drwy holl ymgyrch y flwyddyn ddilynol.",
    ],
)

# ================================================================ events/the-welsh-not
ADD["event:The Welsh Not"] = dict(
    en=[
        "## The Blue Books",
        "The Welsh Not belongs to the age of the Blue Books. After a speech in 1846 by William Williams, a Welsh MP for Coventry, "
        "Parliament commissioned a report on education in Wales. When it was published in 1847 it found education there extremely "
        "poor, saw Cymraeg as a drawback, and held that the people’s lot would only improve through English.[[cite:g32-bbc-langedu]]",
        "One of the commissioners, J. C. Symons, wrote that ‘the Welsh language is a vast drawback to Wales, and a manifold barrier "
        "to the moral progress and commercial prosperity of the people’.[[cite:wn-symons]] The three commissioners, Lingen, Symons "
        "and Johnson, were Anglicans who spoke no Welsh. The anger that followed gave the reports the name Brad y Llyfrau Gleision, "
        "the Treachery of the Blue Books, and the historian Kenneth O. Morgan later called them ‘the Glencoe and the Amritsar of Welsh "
        "history’.[[cite:wn-nlw-bluebooks]]",
        "## Three Million Bilingual Cymry",
        "The tide began to turn a generation later. At the National Eisteddfod in Aberdare in 1885 a society was founded to win a "
        "place for Cymraeg in the schools. Dan Isaac Davies, a pioneer of the teaching of Welsh in schools, set out its hope in the "
        "title of his book Tair Miliwn o Gymry Dwyieithawg, three million bilingual Cymry. In 1886 Cymraeg became a subject that "
        "could earn a school its grant, and in 1888 the royal commission on education took up his ideas.[[cite:wn-did]]",
        "In 1889 came the Welsh Intermediate Education Act, which made new provision for the intermediate and technical education of "
        "the people of Wales and Monmouthshire, with a joint education committee for each county and county borough.[[cite:bb-act1889]] "
        "Within a few years Cymraeg could be taught as a class subject, and the children who had once dreaded the Not began to learn "
        "their own language in school.",
        "## The Fate of the Language",
        "Yet the struggle for Cymraeg went on beyond the schoolroom. In February 1962 Saunders Lewis warned, in his radio lecture "
        "Tynged yr Iaith, the fate of the language, that if the trend went on, Welsh would end as a living language about the "
        "beginning of the twenty-first century. He held up Mr and Mrs Trefor Beasley as the example to follow.[[cite:g82-nlw-tynged]] "
        "From 1952 to 1960 Trefor and Eileen Beasley of Llangennech had refused to pay rate demands written only in English, even "
        "when the bailiffs took their furniture, their piano and their food.[[cite:wn-beasley]]",
        "## A Language With Official Status",
        "Five years later the Welsh Language Act of 1967 gave anyone in a court in Wales the right to speak Welsh, and it let ministers "
        "provide Welsh versions of official forms.[[cite:g16-leg-act1967-enacted]] In 2011 a Measure passed by the National Assembly "
        "declared in law that ‘the Welsh language has official status in Wales’, and set up a Welsh Language Commissioner.[[cite:g17-leg-measure2011]]",
        "Martin Johnes showed that the Welsh Not was real, but often used in ways different from those commonly imagined, and that "
        "shutting Cymraeg out of school only held children back.[[cite:g42-uwp-johnes]] The wooden token that hung round a child’s "
        "neck in Pontgarreg in 1852 now lies in a museum, and the language it was meant to silence is the official language of the "
        "land.",
    ],
    cy=[
        "## Y Llyfrau Gleision",
        "Mae’r Welsh Not yn perthyn i oes y Llyfrau Gleision. Wedi araith yn 1846 gan William Williams, Aelod Seneddol Cymreig dros "
        "Coventry, comisiynodd y Senedd adroddiad ar addysg yng Nghymru. Pan gyhoeddwyd ef yn 1847 barnai fod addysg yno’n druenus, "
        "gwelai’r Gymraeg yn rhwystr, a daliai mai drwy’r Saesneg yn unig y gwellai cyflwr y bobl.[[cite:g32-bbc-langedu]]",
        "Ysgrifennodd un o’r comisiynwyr, J. C. Symons, fod yr iaith Gymraeg yn anfantais enfawr i Gymru ac yn rhwystr lluosog i "
        "gynnydd moesol a llwyddiant masnachol y bobl.[[cite:wn-symons]] Anglicaniaid heb air o Gymraeg oedd y tri chomisiynydd, "
        "Lingen, Symons a Johnson. Rhoes y dicter a ddilynodd i’r adroddiadau yr enw Brad y Llyfrau Gleision, ac yn ddiweddarach galwodd "
        "yr hanesydd Kenneth O. Morgan hwy’n Glencoe ac Amritsar hanes Cymru.[[cite:wn-nlw-bluebooks]]",
        "## Tair miliwn o Gymry dwyieithog",
        "Dechreuodd y llanw droi genhedlaeth yn ddiweddarach. Yn Eisteddfod Genedlaethol Aberdâr yn 1885 sefydlwyd cymdeithas i ennill "
        "lle i’r Gymraeg yn yr ysgolion. Gosododd Dan Isaac Davies, arloeswr dysgu’r Gymraeg mewn ysgolion, ei gobaith yn nheitl ei lyfr "
        "Tair Miliwn o Gymry Dwyieithawg. Yn 1886 daeth y Gymraeg yn bwnc a allai ennill grant i ysgol, ac yn 1888 mabwysiadodd y "
        "comisiwn brenhinol ar addysg ei syniadau.[[cite:wn-did]]",
        "Yn 1889 daeth Deddf Addysg Ganolradd Cymru, a wnaeth ddarpariaeth newydd ar gyfer addysg ganolradd a thechnegol pobl Cymru a "
        "Sir Fynwy, gyda chyd-bwyllgor addysg i bob sir a bwrdeistref sirol.[[cite:bb-act1889]] O fewn ychydig flynyddoedd gellid dysgu’r "
        "Gymraeg fel pwnc dosbarth, a dechreuodd y plant a fu unwaith yn ofni’r Not ddysgu eu hiaith eu hunain yn yr ysgol.",
        "## Tynged yr iaith",
        "Eto aeth y frwydr dros y Gymraeg yn ei blaen y tu hwnt i’r ystafell ddosbarth. Ym mis Chwefror 1962 rhybuddiodd Saunders Lewis, "
        "yn ei ddarlith radio Tynged yr Iaith, y byddai’r Gymraeg, o barhau’r tueddiad, yn darfod fel iaith fyw tua dechrau’r unfed "
        "ganrif ar hugain. Daliodd Mr a Mrs Trefor Beasley i fyny fel yr esiampl i’w dilyn.[[cite:g82-nlw-tynged]] O 1952 hyd 1960 roedd "
        "Trefor ac Eileen Beasley o Langennech wedi gwrthod talu biliau trethi uniaith Saesneg, hyd yn oed pan aeth y beilïaid â’u "
        "dodrefn, eu piano a’u bwyd.[[cite:wn-beasley]]",
        "## Iaith â statws swyddogol",
        "Bum mlynedd yn ddiweddarach rhoddodd Deddf yr Iaith Gymraeg 1967 hawl i unrhyw un mewn llys yng Nghymru siarad Cymraeg, a "
        "chaniatáu i weinidogion ddarparu fersiynau Cymraeg o ffurflenni swyddogol.[[cite:g16-leg-act1967-enacted]] Yn 2011 datganodd "
        "Mesur a basiwyd gan y Cynulliad Cenedlaethol mewn cyfraith fod i’r Gymraeg statws swyddogol yng Nghymru, a sefydlu Comisiynydd "
        "y Gymraeg.[[cite:g17-leg-measure2011]]",
        "Dangosodd Martin Johnes fod y Welsh Not yn real, ond yn aml yn cael ei ddefnyddio mewn ffyrdd gwahanol i’r hyn a dybir yn "
        "gyffredin, ac mai dal plant yn ôl yn unig a wnâi cau’r Gymraeg allan o’r ysgol.[[cite:g42-uwp-johnes]] Mae’r darn pren a hongiai "
        "am wddf plentyn ym Mhontgarreg yn 1852 bellach mewn amgueddfa, a’r iaith y bwriadwyd iddo’i thewi yn iaith swyddogol y wlad.",
    ],
)

# ================================================================ people/rhun-ap-maelgwn
_c("f23c-wcd-rhun", WS, "A Welsh Classical Dictionary: Rhun ap Maelgwn Gwynedd", WBY,
   ("In nearly all the pedigrees of the line of Gwynedd as father of Beli; the tallness of Rhun, called Rhun Hir, as in the poetry "
    "of Meilyr Brydydd, was characteristic of his family (see Maelgwn Gwynedd, Cadwallon Lawhir, Cadwaladr Fendigaid); by the "
    "expanded Hanesyn Hen tract the wife of Rhun and mother of Beli was Perweur ferch Rhun Ryfeddfawr, and his mother was Gwallwen "
    "ferch Afallach; in the Life of St Cadog, Rhun set out from Gwynedd with a band to raid the south, Maelgwn having strictly "
    "bidden them do no injury to Cadog; Rhun invaded Gwrinydd and drove plunder to his camp, but some of his men went into "
    "Penychen, Cadog’s land, and set fire to a barn; the smoke blinded Rhun and his men; he sent for Cadog, apologised, and they "
    "received their sight; he ratified Cadog’s privileges and gave him presents, including a sword, which Cadog later gave to "
    "Gwrgan Frych, a king in Glamorgan, in exchange for fishing rights in the river Neath; by the Chirk Codex the men of Gwynedd "
    "came to the bank of the Gwerydd and long disputed who should lead through the river; Rhun sent a messenger to Gwynedd; some "
    "say Maeldaf Hynaf, lord of Penardd, adjudged it to the men of Arfon, Iorwerth ap Madog that Idno Hen gave it to ‘the men of "
    "the black-headed shafts’; the men of Arfon went in the van ‘and were good there’, and Taliesin sang: ‘I heard the clash of "
    "their blades, with Rhun in the rush of armies, the men of Arfon of red spears.’",
    "Ym mron pob ach o linach Gwynedd yn dad i Feli; roedd taldra Rhun, a elwir Rhun Hir, megis ym marddoniaeth Meilyr Brydydd, yn "
    "nodwedd ar ei deulu (gw. Maelgwn Gwynedd, Cadwallon Lawhir, Cadwaladr Fendigaid); yn ôl tract estynedig Hanesyn Hen gwraig "
    "Rhun a mam Beli oedd Perweur ferch Rhun Ryfeddfawr, a’i fam oedd Gwallwen ferch Afallach; ym Muchedd Sant Cadog aeth Rhun o "
    "Wynedd gyda mintai i anrheithio’r de, a Maelgwn wedi gorchymyn yn llym na wnaent niwed i Gadog; goresgynnodd Rhun Wrinydd a "
    "gyrru ysbail i’w wersyll, ond aeth rhai o’i wŷr i Benychen, tir Cadog, a rhoi ysgubor ar dân; dallodd y mwg Rhun a’i wŷr; "
    "anfonodd am Gadog, ymddiheuro, a chawsant eu golwg; cadarnhaodd freintiau Cadog a rhoi rhoddion iddo, gan gynnwys cleddyf, a "
    "roes Cadog wedyn i Wrgan Frych, brenin ym Morgannwg, am hawliau pysgota yn afon Nedd; yn ôl Llyfr Du’r Waun daeth gwŷr Gwynedd "
    "at lan y Gwerydd a dadlau’n hir pwy a arweiniai drwy’r afon; anfonodd Rhun negesydd i Wynedd; medd rhai i Faeldaf Hynaf, "
    "arglwydd Penardd, ei dyfarnu i wŷr Arfon, medd Iorwerth ap Madog i Idno Hen ei rhoi i wŷr y gwaywffyn penddu; aeth gwŷr Arfon "
    "ar y blaen a bod yn dda yno, a chanodd Taliesin am glywed tincian eu llafnau gyda Rhun yng nghyrch y byddinoedd, gwŷr Arfon â "
    "gwaywffyn coch."),
   WCD)
_c("f23c-wcd-iago", WS, "A Welsh Classical Dictionary: Iago ap Beli", WBY,
   ("His death is recorded in Annales Cambriae under 613, ‘Gueith Cairlegion … et Iacob filii Beli dormitatio’; the battle of "
    "Chester probably belongs to 616; he was in the direct line of the princes of Gwynedd, great-grandson of Maelgwn Gwynedd and "
    "father of Cadfan; nothing is known of his reign; he was reputed a benefactor of the cathedral church of Bangor.",
    "Cofnodir ei farw yn Annales Cambriae dan 613, ‘Gueith Cairlegion … et Iacob filii Beli dormitatio’; mae’n debyg mai i 616 y "
    "perthyn brwydr Caer; roedd yn llinach union tywysogion Gwynedd, gor-ŵyr i Faelgwn Gwynedd a thad Cadfan; ni wyddys dim am ei "
    "deyrnasiad; dywedid iddo fod yn gymwynaswr i eglwys gadeiriol Bangor."),
   WCD)

ADD["person:rhun-ap-maelgwn"] = dict(
    en=[
        "## The Men of the Black-Headed Shafts",
        "From Canovium the old road ran on west into Arfon, and it was the men of Arfon whom Rhun’s war in the North made famous. The "
        "law book of Chirk tells the story more fully. When Rhun and the men of Gwynedd came to the bank of the Gwerydd in the North, "
        "they argued long over who should lead the way across the river, and Rhun sent a messenger back to Gwynedd to learn who had "
        "the right.[[cite:f23c-wcd-rhun]]",
        "Some said that Maeldaf Hynaf, lord of Penardd, gave the honour to the men of Arfon; the lawyer Iorwerth ap Madog held that "
        "it was Idno Hen who gave it to ‘the men of the black-headed shafts’. So the men of Arfon went in the van, ‘and were good "
        "there’. The law book keeps the lines that Taliesin sang of them: ‘I heard the clash of their blades, with Rhun in the rush "
        "of armies, the men of Arfon of red spears.’[[cite:f23c-wcd-rhun]]",
        "## Rhun and Saint Cadog",
        "The Life of Saint Cadog remembers Rhun in the south. Maelgwn had already made his peace with Cadog and granted him privileges, "
        "and when Rhun later led a band of men out of Gwynedd on a raid into the south, his father strictly bade them do no harm to "
        "Cadog or his people. Rhun drove off rich plunder from Gwrinydd, but some of his men strayed into Penychen, which was Cadog’s "
        "land, and set fire to a barn.[[cite:f23c-wcd-rhun]]",
        "The Life records that the smoke drifted over Rhun’s camp and blinded him and his men. When he learned the cause, Rhun sent for "
        "Cadog and asked his pardon, and they received their sight again. Rhun confirmed the saint’s privileges and gave him gifts, "
        "among them a sword, and Cadog later gave that sword to Gwrgan Frych, a king in Glamorgan, in return for fishing rights in the "
        "river Neath. The king who led his men to the Forth was remembered in the south as a prince who kept his father’s word to a "
        "saint.[[cite:f23c-wcd-rhun]]",
        "## His Family and His Line",
        "By the old pedigrees his mother was Gwallwen daughter of Afallach, and his wife, the mother of his son Beli, was Perweur "
        "daughter of Rhun Ryfeddfawr. Rhun stands in nearly all the pedigrees of the royal line of Gwynedd as the father of Beli, and "
        "the poets of the princes’ age still called him Rhun Hir, as Meilyr Brydydd did. Bartrum notes that this tallness ran in his "
        "family, and points to Maelgwn Gwynedd, Cadwallon Lawhir and Cadwaladr Fendigaid.[[cite:f23c-wcd-rhun]]",
        "Beli’s son Iago, Rhun’s grandson, died, by the Annales Cambriae, in the year of the battle of Chester, entered under AD 613. "
        "He stood in the direct line of the princes of Gwynedd as the father of Cadfan, and he was remembered as a benefactor of the "
        "cathedral church of Bangor.[[cite:f23c-wcd-iago]] Through Beli and Iago the line of Rhun the Tall ran on, and the kings of "
        "Gwynedd for centuries to come were his descendants.",
    ],
    cy=[
        "## Gwŷr y gwaywffyn penddu",
        "O Ganovium âi’r hen ffordd ymlaen tua’r gorllewin i Arfon, a gwŷr Arfon a wnaed yn enwog gan ryfel Rhun yn y Gogledd. Mae "
        "llyfr cyfraith y Waun yn adrodd yr hanes yn llawnach. Pan ddaeth Rhun a gwŷr Gwynedd at lan y Gwerydd yn y Gogledd, buont yn "
        "dadlau’n hir pwy a ddylai arwain y ffordd dros yr afon, ac anfonodd Rhun negesydd yn ôl i Wynedd i gael gwybod pwy oedd â’r "
        "hawl.[[cite:f23c-wcd-rhun]]",
        "Dywedai rhai mai Maeldaf Hynaf, arglwydd Penardd, a roes yr anrhydedd i wŷr Arfon; daliai’r cyfreithiwr Iorwerth ap Madog mai "
        "Idno Hen a’i rhoes i wŷr y gwaywffyn penddu. Felly aeth gwŷr Arfon ar y blaen, a buont dda yno. Ceir yn y llyfr cyfraith y "
        "llinellau a ganodd Taliesin amdanynt, am glywed tincian eu llafnau gyda Rhun yng nghyrch y byddinoedd, gwŷr Arfon â’u "
        "gwaywffyn coch.[[cite:f23c-wcd-rhun]]",
        "## Rhun a Sant Cadog",
        "Mae Buchedd Sant Cadog yn cofio Rhun yn y de. Roedd Maelgwn eisoes wedi cymodi â Chadog a rhoi breintiau iddo, a phan arweiniodd "
        "Rhun fintai o Wynedd yn ddiweddarach ar gyrch i’r de, gorchmynnodd ei dad yn llym iddynt beidio â gwneud niwed i Gadog na’i "
        "bobl. Gyrrodd Rhun ysbail fawr o Wrinydd, ond crwydrodd rhai o’i wŷr i Benychen, tir Cadog, a rhoi ysgubor ar dân.[[cite:f23c-wcd-rhun]]",
        "Mae’r Fuchedd yn adrodd i’r mwg ddrifftio dros wersyll Rhun a’i ddallu ef a’i wŷr. Pan ddeallodd yr achos, anfonodd Rhun am "
        "Gadog a gofyn ei faddeuant, a chawsant eu golwg yn ôl. Cadarnhaodd Rhun freintiau’r sant a rhoi rhoddion iddo, yn eu plith "
        "gleddyf, a rhoes Cadog y cleddyf hwnnw wedyn i Wrgan Frych, brenin ym Morgannwg, yn gyfnewid am hawliau pysgota yn afon Nedd. "
        "Cofid y brenin a arweiniodd ei wŷr i’r Gwerydd yn y de fel tywysog a gadwodd air ei dad i sant.[[cite:f23c-wcd-rhun]]",
        "## Ei deulu a’i linach",
        "Yn ôl yr hen achau ei fam oedd Gwallwen ferch Afallach, a’i wraig, mam ei fab Beli, oedd Perweur ferch Rhun Ryfeddfawr. Saif "
        "Rhun ym mron pob ach o linach frenhinol Gwynedd yn dad i Feli, ac roedd beirdd oes y tywysogion yn dal i’w alw’n Rhun Hir, fel "
        "y gwnaeth Meilyr Brydydd. Noda Bartrum fod y taldra hwn yn rhedeg yn ei deulu, gan gyfeirio at Faelgwn Gwynedd, Cadwallon "
        "Lawhir a Chadwaladr Fendigaid.[[cite:f23c-wcd-rhun]]",
        "Bu farw Iago fab Beli, ŵyr Rhun, yn ôl Annales Cambriae, ym mlwyddyn brwydr Caer, a gofnodir dan 613 OC. Safai yn llinach "
        "union tywysogion Gwynedd yn dad i Gadfan, a chofid ef fel cymwynaswr i eglwys gadeiriol Bangor.[[cite:f23c-wcd-iago]] Drwy Feli "
        "ac Iago aeth llinach Rhun Hir yn ei blaen, a disgynyddion iddo oedd brenhinoedd Gwynedd am ganrifoedd i ddod.",
    ],
)

# ================================================================ places/talley
_c("f23c-lewis-talley", LEWS, "Talley, otherwise Tàl-y-llychau, in A Topographical Dictionary of Wales (Tach – Lleuan)", LEWBY,
   ("1,068 inhabitants, 418 in the Lower and 650 in the Upper division; two small villages, Talley and Cwmdû; a small fair on 6 "
    "August; the church of St Michael, fallen into decay, was rebuilt in the Grecian style in 1773 at the inhabitants’ expense, "
    "chiefly from the ruins of the abbey, whose nave had formed the old church; there were formerly five chapels of ease, two "
    "remembered as Mynwent Capel Llanvihangel and Mynwent Capel Crist; places of worship for Baptists and Calvinistic Methodists; "
    "the abbey was founded by Rhŷs ab Grufydd for Præmonstratensian canons and dedicated to the Blessed Virgin and St John the "
    "Baptist; Edward III gave a charter confirming a prior grant by the princes of South Wales in the time of Henry III; at the "
    "Dissolution it had eight canons and a revenue of £153. 1. 4.; the large bell sold to help rebuild the church in 1773 is now in "
    "Exeter cathedral; the situation, in a luxuriant vale among lofty hills, was peculiarly adapted for devotional retirement; from "
    "the richness of the endowment the abbots were little inferior in power to the bishops of the diocese; to the influence of one, "
    "confessor and secretary to Rhŷs ab Thomas, has been attributed the active part that Rhys took for the Earl of Richmond, "
    "afterwards Henry VII.",
    "1,068 o drigolion, 418 yn yr isaf a 650 yn yr uchaf; dau bentref bach, Talyllychau a Chwm-du; ffair fach ar 6 Awst; ailadeiladwyd "
    "eglwys Sant Mihangel, a aethai’n adfail, yn null Groeg yn 1773 ar draul y trigolion, yn bennaf o adfeilion yr abaty, y bu ei "
    "gorff yn hen eglwys; bu gynt bum capel anwes, a chofir dau fel Mynwent Capel Llanfihangel a Mynwent Capel Crist; addoldai i’r "
    "Bedyddwyr a’r Methodistiaid Calfinaidd; sefydlwyd yr abaty gan Rys ap Gruffudd i ganoniaid Premonstratensaidd a’i gysegru i’r "
    "Forwyn Fair a Sant Ioan Fedyddiwr; rhoes Edward III siarter yn cadarnhau rhodd gynharach gan dywysogion y De yn amser Harri III; "
    "adeg y Diddymiad roedd ganddo wyth canon ac incwm o £153 1s 4c; mae’r gloch fawr a werthwyd i helpu ailadeiladu’r eglwys yn 1773 "
    "bellach yn eglwys gadeiriol Caerwysg; roedd y safle, mewn dyffryn bras ynghanol bryniau uchel, yn arbennig o addas i encil "
    "defosiynol; oherwydd cyfoeth y gwaddol nid oedd yr abadau fawr llai eu grym nag esgobion yr esgobaeth; i ddylanwad un, "
    "cyffeswr ac ysgrifennydd Rhys ap Thomas, y priodolwyd y rhan a gymerodd Rhys dros Iarll Richmond, Harri VII wedyn."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp384-396")
_c("f23c-lloyd2-iorwerth", LS, "A History of Wales, vol. II, chapter XVII, pp. 652 and 688", LBY,
   ("In 1217, having forded the Western Cleddau, Llywelyn was preparing to assault Haverford when ‘Iorwerth, the canon of Talley who "
    "had been made bishop of St. David’s, intervened in the interests of peace’ and induced him to retire on receiving twenty-four "
    "hostages from the burgesses as a pledge of submission or a fine of 1,000 marks. Geoffrey of St David’s died in 1214; John was "
    "forced, a few days after accepting the Great Charter, to agree to the elevation of Iorwerth, abbot of Talley, unanimously "
    "chosen by the chapter, no doubt with Llywelyn’s concurrence; he was a good, simple man and filled his office well, mediating "
    "between Welsh and English in time of strife, reforming the services of his cathedral and probably continuing the building "
    "work of Bishop Peter.",
    "Yn 1217, wedi croesi’r Cleddau Wen, roedd Llywelyn ar fin ymosod ar Hwlffordd pan ymyrrodd Iorwerth, canon Talyllychau a wnaed "
    "yn esgob Tyddewi, er mwyn heddwch a’i berswadio i encilio ar dderbyn pedwar gwystl ar hugain gan y bwrdeisiaid yn wystl o "
    "ymostyngiad neu ddirwy o 1,000 marc. Bu farw Geoffrey o Dyddewi yn 1214; gorfodwyd John, ychydig ddyddiau wedi derbyn y Siarter "
    "Fawr, i gytuno i ddyrchafu Iorwerth, abad Talyllychau, a ddewiswyd yn unfrydol gan y cabidwl, gyda chydsyniad Llywelyn mae’n "
    "siŵr; roedd yn ddyn da a syml a llanwodd ei swydd yn dda, gan gymodi rhwng Cymry a Saeson yn amser cynnen, diwygio "
    "gwasanaethau ei eglwys gadeiriol a pharhau, mae’n debyg, waith adeiladu’r Esgob Peter."),
   L2)

ADD["place:talley"] = dict(
    en=[
        "## Iorwerth, the Abbot Who Became Bishop",
        "The princes of Deheubarth were not the only great men linked with Talyllychau. Of all its abbots the best remembered is "
        "Iorwerth. When Bishop Geoffrey of St Davids died in 1214, the chapter chose Iorwerth, abbot of Talley, without a voice against "
        "him, no doubt with Llywelyn’s goodwill, and King John, a few days after he had accepted the Great Charter, was forced to "
        "agree.[[cite:f23c-lloyd2-iorwerth]]",
        "Lloyd writes that Iorwerth was a good, simple man who filled his office well. He made peace between Welsh and English in time "
        "of strife, reformed the services of his cathedral and probably carried on the building work of Bishop Peter. In 1217, when "
        "Llywelyn was about to attack Haverford, it was Iorwerth, ‘the canon of Talley who had been made bishop of St. David’s’, who "
        "stepped in for peace, and Llywelyn drew back on receiving twenty-four hostages from the townsmen.[[cite:f23c-lloyd2-iorwerth]]",
        "## Charters and Abbots",
        "The abbey was dedicated to the Blessed Virgin and Saint John the Baptist. Its first lands came from the princes of the South, "
        "and Edward III later gave it a charter confirming a grant that they had made in the time of Henry III. Samuel Lewis wrote that "
        "the abbey was so richly endowed that its abbots were little less powerful than the bishops of the diocese.[[cite:f23c-lewis-talley]]",
        "One of them, Lewis adds, was confessor and secretary to Sir Rhys ap Thomas, and his influence was said to lie behind the part "
        "that Rhys took for Henry Tudor, Earl of Richmond, who in 1485 became Henry VII. So the abbey of the Lord Rhys had a hand, by "
        "tradition, in setting a king of Welsh blood on the throne.[[cite:f23c-lewis-talley]]",
        "## Eight Canons at the End",
        "The abbey lasted until the Dissolution, when it had eight canons and an income reckoned at £153 1s 4d. In 1773 the old "
        "church of St Michael had fallen into decay, and the parishioners rebuilt it in the Grecian style at their own cost, taking "
        "the stone mostly from the abbey ruins. The abbey’s great bell was sold to help pay for the work, and in Lewis’s day it hung "
        "in Exeter Cathedral.[[cite:f23c-lewis-talley]]",
        "## The Parish by the Lakes",
        "In 1849 the parish had 1,068 people, living in two small villages, Talley and Cwmdu, and it held a small fair on 6 August. "
        "There had once been five chapels of ease. Two of them were remembered only in the names of small fields, Mynwent Capel "
        "Llanfihangel and Mynwent Capel Crist, the churchyards of St Michael’s and of Christ’s chapel, and the parish had chapels of "
        "the Baptists and the Calvinistic Methodists.[[cite:f23c-lewis-talley]]",
        "Lewis thought the abbey’s setting, in a rich vale among high hills, was peculiarly suited to devotion and quiet thought. The "
        "tower of the Lord Rhys’s abbey still rises in that vale today, at the head of the two lakes that gave Talyllychau its "
        "name.[[cite:f23c-lewis-talley]]",
    ],
    cy=[
        "## Iorwerth, yr abad a ddaeth yn esgob",
        "Nid tywysogion Deheubarth oedd yr unig wŷr mawr a gysylltid â Thalyllychau. O’i holl abadau, Iorwerth a gofir orau. Pan fu "
        "farw’r Esgob Geoffrey o Dyddewi yn 1214, dewisodd y cabidwl Iorwerth, abad Talyllychau, heb un llais yn ei erbyn, gyda "
        "ewyllys da Llywelyn mae’n siŵr, a gorfodwyd y Brenin John, ychydig ddyddiau wedi iddo dderbyn y Siarter Fawr, i "
        "gytuno.[[cite:f23c-lloyd2-iorwerth]]",
        "Mae Lloyd yn ysgrifennu bod Iorwerth yn ddyn da a syml a lanwodd ei swydd yn dda. Gwnâi heddwch rhwng Cymry a Saeson yn amser "
        "cynnen, diwygiodd wasanaethau ei eglwys gadeiriol a pharhaodd, mae’n debyg, waith adeiladu’r Esgob Peter. Yn 1217, pan oedd "
        "Llywelyn ar fin ymosod ar Hwlffordd, Iorwerth, canon Talyllychau a wnaed yn esgob Tyddewi, a gamodd i mewn er mwyn heddwch, a "
        "thynnodd Llywelyn yn ôl ar dderbyn pedwar gwystl ar hugain gan wŷr y dref.[[cite:f23c-lloyd2-iorwerth]]",
        "## Siarteri ac abadau",
        "Cysegrwyd yr abaty i’r Forwyn Fair a Sant Ioan Fedyddiwr. Daeth ei diroedd cyntaf gan dywysogion y De, ac yn ddiweddarach rhoes "
        "Edward III siarter iddo yn cadarnhau rhodd a wnaethant yn amser Harri III. Ysgrifennodd Samuel Lewis fod yr abaty wedi ei "
        "waddoli mor gyfoethog fel nad oedd ei abadau fawr llai eu grym nag esgobion yr esgobaeth.[[cite:f23c-lewis-talley]]",
        "Roedd un ohonynt, ychwanega Lewis, yn gyffeswr ac ysgrifennydd i Syr Rhys ap Thomas, a dywedid mai ei ddylanwad ef oedd y tu ôl "
        "i’r rhan a gymerodd Rhys dros Harri Tudur, Iarll Richmond, a ddaeth yn 1485 yn Harri VII. Felly bu gan abaty’r Arglwydd Rhys "
        "law, yn ôl traddodiad, mewn gosod brenin o waed Cymreig ar yr orsedd.[[cite:f23c-lewis-talley]]",
        "## Wyth canon ar y diwedd",
        "Parhaodd yr abaty hyd y Diddymiad, pan oedd ganddo wyth canon ac incwm a gyfrifid yn £153 1s 4c. Yn 1773 roedd hen eglwys Sant "
        "Mihangel wedi mynd yn adfail, ac ailadeiladodd y plwyfolion hi yn null Groeg ar eu traul eu hunain, gan gymryd y cerrig yn "
        "bennaf o adfeilion yr abaty. Gwerthwyd cloch fawr yr abaty i helpu talu am y gwaith, ac yn nydd Lewis roedd yn hongian yn "
        "Eglwys Gadeiriol Caerwysg.[[cite:f23c-lewis-talley]]",
        "## Y plwyf wrth y llynnoedd",
        "Yn 1849 roedd 1,068 o bobl yn y plwyf, yn byw mewn dau bentref bach, Talyllychau a Chwm-du, a chynhelid ffair fach yno ar 6 "
        "Awst. Bu yno unwaith bum capel anwes. Cofid dau ohonynt yn unig yn enwau caeau bach, Mynwent Capel Llanfihangel a Mynwent Capel "
        "Crist, ac roedd gan y plwyf gapeli’r Bedyddwyr a’r Methodistiaid Calfinaidd.[[cite:f23c-lewis-talley]]",
        "Tybiai Lewis fod safle’r abaty, mewn dyffryn bras ynghanol bryniau uchel, yn arbennig o addas i ddefosiwn a myfyrdod tawel. Mae "
        "tŵr abaty’r Arglwydd Rhys yn dal i godi yn y dyffryn hwnnw heddiw, ym mhen y ddau lyn a roes i Dalyllychau ei enw.[[cite:f23c-lewis-talley]]",
    ],
)

# ================================================================ towns/st-davids
_c("f23c-lewis-stdavids", LEWS, "David’s (St.), city and parish, in A Topographical Dictionary of Wales (Dale – St. David’s)", LEWBY,
   ("In the fifth century the place appears to have been called by the Welsh Mynyw, also written Menyw and Manyw, probably from mân "
    "and yw, ‘small yew-trees’, once plentiful nearby; its Latin form Menevia is kept in the style of its bishops, Episcopi "
    "Menevenses; afterwards called Tŷ Ddewi, ‘the House of David’; at the synod of Llandewy-Brefi David was preferred to the "
    "archbishopric and moved the see from Caerleon; the bishops kept the power of consecrating the bishops of Llandaf, St Asaph and "
    "Bangor until the reign of Henry I; Giraldus Cambrensis was elected by the chapter but his election was not confirmed, and "
    "after Peter de Leia’s death the chapter again placed him at the head of a list of four, the see remaining vacant six years "
    "while he sought his consecration; two visits to the shrine were deemed as meritorious as one pilgrimage to Rome, and the "
    "offerings were divided among the clergy by measures, to save counting; William the Conqueror advanced to the city and offered "
    "his devotions at the shrine; Henry II made his offering and was entertained by the bishop; in 1284 Edward I and Queen Eleanor "
    "came on pilgrimage; Bishop Adam Houghton built St Mary’s College by the north side of the cathedral for a master and seven "
    "fellows, with a house for each, John of Gaunt and Blanch his wife being reckoned joint founders; Bishop Edward Vaughan built "
    "the chapel of the Holy Trinity between St Mary’s chapel and the choir, and is said to have built St Justinian’s chapel about a "
    "mile from the city; the islands off the headland gave it its ancient name Octopitarum: seven rocks called ‘The Bishop and his "
    "Clerks’ and Ramsey Island, about a mile from the mainland and three miles long; the cliffs were the resort of eligugs, "
    "razor-bills and puffins and were once noted for their falcons.",
    "Yn y bumed ganrif mae’n ymddangos mai Mynyw oedd enw’r Cymry ar y lle, a ysgrifennir hefyd Menyw a Manyw, yn ôl pob tebyg o "
    "mân ac yw, coed yw bychain a fu unwaith yn niferus gerllaw; cedwir y ffurf Ladin Menevia yn nheitl yr esgobion, Episcopi "
    "Menevenses; galwyd ef wedyn yn Dŷ Ddewi; yn synod Llanddewi Brefi dyrchafwyd Dewi’n archesgob a symudodd y sedd o Gaerllion; "
    "cadwodd yr esgobion yr hawl i gysegru esgobion Llandaf, Llanelwy a Bangor hyd deyrnasiad Harri I; etholwyd Gerallt Gymro gan y "
    "cabidwl ond ni chadarnhawyd ei ethol, ac wedi marw Peter de Leia gosododd y cabidwl ef eto ar ben rhestr o bedwar, a bu’r sedd "
    "yn wag am chwe blynedd tra ceisiai ei gysegru; cyfrifid dwy daith i’r gysegrfa’n gyfwerth ag un bererindod i Rufain, a rhennid "
    "yr offrymau rhwng y clerigwyr wrth fesur, i arbed eu cyfrif; daeth Gwilym Goncwerwr i’r ddinas ac offrymu ei ddefosiwn wrth y "
    "gysegrfa; gwnaeth Harri II ei offrwm a chael croeso gan yr esgob; yn 1284 daeth Edward I a’r Frenhines Eleanor ar bererindod; "
    "adeiladodd yr Esgob Adam Houghton Goleg y Santes Fair wrth ochr ogleddol yr eglwys gadeiriol i feistr a saith cymrawd, gyda "
    "thŷ i bob un, a chyfrifid John o Gaunt a’i wraig Blanche yn gyd-sefydlwyr; adeiladodd yr Esgob Edward Vaughan gapel y Drindod "
    "rhwng capel Mair a’r côr, a dywedir iddo godi capel Sant Stinan tua milltir o’r ddinas; rhoes yr ynysoedd oddi ar y penrhyn ei "
    "hen enw Octopitarum iddo: saith craig a elwir ‘The Bishop and his Clerks’ ac Ynys Dewi, tua milltir o’r tir mawr a thair "
    "milltir o hyd; cyrchai’r eligod, yr adar hyll a’r pâl i’r clogwyni, a buont unwaith yn enwog am eu hebogiaid."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp278-288")

ADD["town:town-st-davids"] = dict(
    en=[
        "## Mynyw, the Small Yews",
        "The city that received those letters had been called Mynyw by the Cymry, Samuel Lewis wrote, since at least the fifth "
        "century, a name also written Menyw and Manyw. He thought it most likely came from mân and yw, small yew trees, which once grew "
        "in plenty round about, though other meanings had been put forward. From it came the Latin Menevia, kept in the title of the "
        "bishops, Episcopi Menevenses.[[cite:f23c-lewis-stdavids]]",
        "In time the place took the name Tŷ Ddewi, the House of David, in memory of its saint. Lewis also tells the old account that "
        "at the great synod of Llanddewi Brefi Dewi was raised to be archbishop, and that he moved the chief see of Wales from "
        "Caerleon to Mynyw.[[cite:f23c-lewis-stdavids]]",
        "## The Bishops of Wales",
        "For centuries St Davids stood at the head of the Church in Wales. Gerald of Wales wrote that until Henry I subdued Wales, the "
        "Welsh bishops were always consecrated by the bishop of St Davids.[[cite:g02-gerald-menevia]] Lewis adds that its bishops kept "
        "the power of consecrating the bishops of Llandaf, St Asaph and Bangor until that reign.[[cite:f23c-lewis-stdavids]]",
        "Gerald himself was later chosen by the chapter to be bishop, and after the death of Peter de Leia they placed him at the head "
        "of a list of four, but the choice was never confirmed. The see stayed empty for six years while Gerald strove to win his "
        "consecration.[[cite:f23c-lewis-stdavids]]",
        "## Royal Pilgrims",
        "The shrine of Dewi drew kings. William the Conqueror came to the city and offered his devotions at the shrine; Henry II made "
        "his offering there and was entertained by the bishop; and in 1284 Edward I and Queen Eleanor came on pilgrimage. So rich were "
        "the gifts at the shrine, Lewis heard, that the clergy shared them out by measure, to save the trouble of counting them.[[cite:f23c-lewis-stdavids]]",
        "## Colleges and Chapels",
        "Later bishops went on building round the cathedral. Bishop Adam Houghton built St Mary’s College beside its north side, for a "
        "master and seven fellows, with a house for each, and John of Gaunt and his wife Blanche gave so much that they were counted "
        "its founders with him. Bishop Edward Vaughan built the chapel of the Holy Trinity between St Mary’s chapel and the choir, and "
        "he is said to have built St Justinian’s chapel too, about a mile from the city.[[cite:f23c-lewis-stdavids]]",
        "## The Bishop and His Clerks",
        "Off the headland lie the islands that once gave it its old name, Octopitarum. There are eight of them: seven are bare rocks "
        "called the Bishop and his Clerks, and the eighth is Ramsey, Ynys Dewi, about a mile from the shore and three miles long. Their "
        "cliffs, Lewis wrote, drew huge numbers of sea birds, eligugs, razorbills and puffins, and were once famous for their "
        "falcons.[[cite:f23c-lewis-stdavids]] Saint, bishop and clerks together, the smallest city in Britain carries its long story in "
        "its very names.",
    ],
    cy=[
        "## Mynyw, yr yw bychain",
        "Mynyw oedd enw’r Cymry ar y ddinas a dderbyniodd y llythyrau hynny, medd Samuel Lewis, ers y bumed ganrif o leiaf, enw a "
        "ysgrifennir hefyd Menyw a Manyw. Tybiai ei fod yn fwyaf tebyg yn dod o mân ac yw, coed yw bychain a dyfai’n niferus o "
        "gwmpas unwaith, er i ystyron eraill gael eu cynnig. Ohono y daeth y Lladin Menevia, a gedwir yn nheitl yr esgobion, "
        "Episcopi Menevenses.[[cite:f23c-lewis-stdavids]]",
        "Ymhen amser cafodd y lle’r enw Tŷ Ddewi, er cof am ei sant. Mae Lewis hefyd yn adrodd yr hen hanes i Ddewi, yn synod fawr "
        "Llanddewi Brefi, gael ei ddyrchafu’n archesgob, ac iddo symud prif sedd Cymru o Gaerllion i Fynyw.[[cite:f23c-lewis-stdavids]]",
        "## Esgobion Cymru",
        "Am ganrifoedd safai Tyddewi ar ben yr Eglwys yng Nghymru. Ysgrifennodd Gerallt Gymro mai esgob Tyddewi a gysegrai esgobion "
        "Cymru bob amser nes i Harri I ddarostwng Cymru.[[cite:g02-gerald-menevia]] Ychwanega Lewis i’w hesgobion gadw’r hawl i gysegru "
        "esgobion Llandaf, Llanelwy a Bangor hyd y teyrnasiad hwnnw.[[cite:f23c-lewis-stdavids]]",
        "Yn ddiweddarach dewiswyd Gerallt ei hun yn esgob gan y cabidwl, ac wedi marw Peter de Leia gosodasant ef ar ben rhestr o "
        "bedwar, ond ni chadarnhawyd y dewis erioed. Bu’r sedd yn wag am chwe blynedd tra ymdrechai Gerallt i ennill ei "
        "gysegru.[[cite:f23c-lewis-stdavids]]",
        "## Pererinion brenhinol",
        "Denai cysegrfa Dewi frenhinoedd. Daeth Gwilym Goncwerwr i’r ddinas ac offrymu ei ddefosiwn wrth y gysegrfa; gwnaeth Harri II "
        "ei offrwm yno a chael croeso gan yr esgob; ac yn 1284 daeth Edward I a’r Frenhines Eleanor ar bererindod. Mor gyfoethog oedd y "
        "rhoddion wrth y gysegrfa, clywodd Lewis, nes i’r clerigwyr eu rhannu wrth fesur, i arbed y drafferth o’u "
        "cyfrif.[[cite:f23c-lewis-stdavids]]",
        "## Colegau a chapeli",
        "Daliodd esgobion diweddarach i adeiladu o amgylch yr eglwys gadeiriol. Adeiladodd yr Esgob Adam Houghton Goleg y Santes Fair "
        "wrth ei hochr ogleddol, i feistr a saith cymrawd, gyda thŷ i bob un, a rhoes John o Gaunt a’i wraig Blanche gymaint nes eu "
        "cyfrif yn sefydlwyr gydag ef. Adeiladodd yr Esgob Edward Vaughan gapel y Drindod rhwng capel Mair a’r côr, a dywedir iddo godi "
        "capel Sant Stinan hefyd, tua milltir o’r ddinas.[[cite:f23c-lewis-stdavids]]",
        "## Yr Esgob a’i Glerigwyr",
        "Oddi ar y penrhyn mae’r ynysoedd a roes iddo unwaith ei hen enw, Octopitarum. Mae wyth ohonynt: saith yn greigiau moel a elwir "
        "yr Esgob a’i Glerigwyr, a’r wythfed yw Ynys Dewi, tua milltir o’r lan a thair milltir o hyd. Denai eu clogwyni, medd Lewis, "
        "heidiau enfawr o adar y môr, eligod, adar hyll a phalod, a buont unwaith yn enwog am eu hebogiaid.[[cite:f23c-lewis-stdavids]] "
        "Yn sant, esgob a chlerigwyr, mae dinas leiaf Prydain yn cario ei hanes hir yn ei henwau ei hun.",
    ],
)

# ================================================================ battles/mynydd-hyddgen
_c("f23c-brad-conwy", BS, "Owen Glyndwr, chapter IV: Owen and the Percys, 1401 (pp. 138–140)", BBY,
   ("In the early spring a royal garrison in Conway castle was beset by William and Rhys ap Tudor of Penmynydd in Anglesey, both "
    "excluded with Glyndwr from the king’s pardon; while the garrison were at church a partisan disguised as a carpenter was "
    "brought into the castle and William ap Tudor and some forty men got in; Rhys kept the main body in the hills above the town; "
    "Hotspur came with five hundred archers and men-at-arms and great engines, but William and his forty ‘laughed at their "
    "efforts’; at Carnarvon Hotspur proclaimed a pardon to all who would give up their arms and wrote that the north was coming "
    "back to its allegiance, a declaration Bradley calls ‘sanguine and premature’; by the end of April the garrison offered to "
    "surrender if a full pardon were granted to all inside.",
    "Yn gynnar yn y gwanwyn roedd garsiwn brenhinol yng nghastell Conwy dan warchae gan Wilym a Rhys ap Tudur o Benmynydd ym Môn, y "
    "ddau wedi eu cau allan gyda Glyndŵr o bardwn y brenin; tra oedd y garsiwn yn yr eglwys daethpwyd â chefnogwr wedi ei wisgo fel "
    "saer i’r castell a daeth Gwilym ap Tudur a rhyw ddeugain o wŷr i mewn; cadwodd Rhys y prif lu yn y bryniau uwchben y dref; daeth "
    "Hotspur gyda phum cant o saethwyr bwa hir a gwŷr arfog a pheiriannau mawr, ond chwarddodd Gwilym a’i ddeugain am ben eu hymdrech; "
    "yng Nghaernarfon cyhoeddodd Hotspur bardwn i bawb a ildiai eu harfau ac ysgrifennu bod y gogledd yn dychwelyd at ei "
    "deyrngarwch, datganiad y geilw Bradley’n rhy obeithiol a chynamserol; erbyn diwedd Ebrill cynigiai’r garsiwn ildio pe rhoddid "
    "pardwn llawn i bawb y tu mewn."),
   BRAD)
_c("f23c-brad-pumlumon", BS, "Owen Glyndwr, chapter IV: Owen and the Percys, 1401 (pp. 142–147)", BBY,
   ("Crossing the Dovey, Glyndwr sought the mountain range dividing Cardigan from Melenydd and raised his standard on the rounded "
    "summit of Plinlimmon, ‘a fine position, lying midway between North and South Wales, within sight of the sea and at the same "
    "time within striking distance of the fertile districts of the Centre and the South’; behind him the seaboard of Ceredigion "
    "with its string of royal castles; before him Radnor, Carmarthen and the lordships of Brycheiniog; South Wales had shown no "
    "great disposition to move, but with the Dragon Standard floating on Plinlimmon there was no lack of response; the bards had "
    "prepared the way south as well as north of the Dovey; the common people rose on every side; a battle at the opening of this "
    "campaign on the summit of Mynydd Hyddgant did more, perhaps, to rouse enthusiasm for him than anything else; Mid and South Wales bristled with feudal castles whose garrisons were mostly of less than a hundred men, scattered handfuls unable to leave their posts and act in unison.",
    "Gan groesi Dyfi ceisiodd Glyndŵr y mynyddoedd sy’n rhannu Ceredigion a Maelienydd a chodi ei faner ar gopa crwn Pumlumon, safle "
    "da hanner ffordd rhwng y Gogledd a’r De, o fewn golwg y môr ac o fewn cyrraedd ardaloedd bras y canolbarth a’r de; y tu ôl iddo "
    "arfordir Ceredigion â’i res o gestyll brenhinol; o’i flaen Maesyfed, Caerfyrddin ac arglwyddiaethau Brycheiniog; ni fu’r De yn "
    "awyddus i symud, ond gyda baner y Ddraig ar Bumlumon nid oedd prinder ymateb; roedd y beirdd wedi paratoi’r ffordd i’r de yn "
    "ogystal ag i’r gogledd o Ddyfi; cododd y werin ar bob llaw; gwnaeth brwydr ar ddechrau’r ymgyrch hon ar gopa Mynydd Hyddgant fwy, "
    "efallai, na dim arall i ennyn brwdfrydedd drosto; roedd y canolbarth a’r de yn frith o gestyll â garsiynau o lai na chant o ddynion gan amlaf, dyrneidiau gwasgaredig na allent adael eu pyst a chydweithredu."),
   BRAD)

ADD["battle:hyddgen"] = dict(
    en=[
        "## The Spring of 1401",
        "The monument by the dam remembers one summer’s fight, but the battle came at the end of a hard spring. In February 1401 "
        "Parliament heard that the Welsh were ‘in a dangerous mood’, and in March penal laws were passed against them. On 1 April Rhys "
        "and Gwilym ap Tudur took Conwy Castle. On 31 May Hotspur was at Dolgellau for the battle of Cadair Idris, and about then John "
        "Charleton, lord of Powys, attacked Owain’s men near Dinas Mawddwy.[[cite:b3h-ogs-1401]]",
        "## The Tudors at Conwy",
        "Conwy had fallen by a bold stroke. Bradley writes that Gwilym and Rhys ap Tudur, of the house of Penmynydd in Anglesey, had been "
        "left out of the king’s pardon along with Owain himself. While the garrison was at church, a man of Owain’s side was brought "
        "into the castle disguised as a carpenter, and Gwilym ap Tudur and some forty men got in. Rhys kept the main body in the hills "
        "above the town.[[cite:f23c-brad-conwy]]",
        "Hotspur hurried there with five hundred longbowmen and men-at-arms and great engines of war, but Gwilym and his forty, in "
        "Bradley’s words, ‘laughed at their efforts’. At Caernarfon Hotspur proclaimed a pardon to all who would give up their arms and "
        "wrote that the north was coming back to its allegiance, a claim Bradley calls ‘sanguine and premature’. Only at the end of "
        "April, when their food ran low, did the men in Conwy offer to give up the castle if all inside were pardoned.[[cite:f23c-brad-conwy]]",
        "## The Standard on Pumlumon",
        "Owain meanwhile had crossed the Dyfi and raised his standard on the rounded summit of Pumlumon. Bradley saw it as a fine "
        "position, ‘midway between North and South Wales, within sight of the sea and at the same time within striking distance of "
        "the fertile districts of the Centre and the South’. Along the coast behind him stood the king’s castles of Ceredigion; before "
        "him lay Radnor, Carmarthen and the lordships of Brycheiniog.[[cite:f23c-brad-pumlumon]]",
        "The south had been slow to move, but now, with the Dragon Standard flying on Pumlumon, it answered. The bards had prepared "
        "the way south of the Dyfi as well as north of it, and the common people rose on every side and joined Owain’s men. It was "
        "on Mynydd Hyddgen, at the very start of this campaign, that the battle was fought which did more than anything, perhaps, to "
        "rouse the country for Owain.[[cite:f23c-brad-pumlumon]]",
        "The king’s castles could do little to stop him. Mid and South Wales bristled with them, Bradley writes, but most held garrisons of fewer than a hundred men, scattered handfuls who could not leave their walls or act together.[[cite:f23c-brad-pumlumon]]",
        "So the spring that began with penal laws ended with the Tudors holding Conwy and the Dragon flying over Pumlumon, and the "
        "victory on the slopes of Hyddgen turned a hard-pressed rising into the cause of all Wales.[[cite:b3h-ogs-1401,f23c-brad-pumlumon]]",
    ],
    cy=[
        "## Gwanwyn 1401",
        "Mae’r gofeb wrth yr argae yn cofio ymladd un diwrnod o haf, ond daeth y frwydr ar ddiwedd gwanwyn caled. Ym mis Chwefror 1401 "
        "clywodd y Senedd fod y Cymry mewn hwyl beryglus, ac ym mis Mawrth pasiwyd deddfau penyd yn eu herbyn. Ar 1 Ebrill cipiodd Rhys "
        "a Gwilym ap Tudur Gastell Conwy. Ar 31 Mai roedd Hotspur yn Nolgellau ar gyfer brwydr Cadair Idris, a thua’r un pryd ymosododd "
        "John Charleton, arglwydd Powys, ar wŷr Owain ger Dinas Mawddwy.[[cite:b3h-ogs-1401]]",
        "## Y Tuduriaid yng Nghonwy",
        "Roedd Conwy wedi syrthio drwy ergyd feiddgar. Mae Bradley’n adrodd bod Gwilym a Rhys ap Tudur, o dŷ Penmynydd ym Môn, wedi eu "
        "gadael allan o bardwn y brenin ynghyd ag Owain ei hun. Tra oedd y garsiwn yn yr eglwys, daethpwyd â gŵr o blaid Owain i’r "
        "castell wedi ei wisgo fel saer, a daeth Gwilym ap Tudur a rhyw ddeugain o wŷr i mewn. Cadwodd Rhys y prif lu yn y bryniau "
        "uwchben y dref.[[cite:f23c-brad-conwy]]",
        "Brysiodd Hotspur yno gyda phum cant o saethwyr bwa hir a gwŷr arfog a pheiriannau rhyfel mawr, ond chwerthin am ben eu hymdrech "
        "a wnaeth Gwilym a’i ddeugain, medd Bradley. Yng Nghaernarfon cyhoeddodd Hotspur bardwn i bawb a ildiai eu harfau ac ysgrifennu "
        "bod y gogledd yn dychwelyd at ei deyrngarwch, honiad y geilw Bradley’n rhy obeithiol a chynamserol. Dim ond ddiwedd Ebrill, "
        "pan aeth eu bwyd yn brin, y cynigiodd y gwŷr yng Nghonwy ildio’r castell pe rhoddid pardwn i bawb y tu mewn.[[cite:f23c-brad-conwy]]",
        "## Y faner ar Bumlumon",
        "Yn y cyfamser roedd Owain wedi croesi Dyfi a chodi ei faner ar gopa crwn Pumlumon. Gwelai Bradley ef yn safle da, hanner ffordd "
        "rhwng y Gogledd a’r De, o fewn golwg y môr ac ar yr un pryd o fewn cyrraedd ardaloedd bras y canolbarth a’r de. Ar hyd yr "
        "arfordir y tu ôl iddo safai cestyll y brenin yng Ngheredigion; o’i flaen roedd Maesyfed, Caerfyrddin ac arglwyddiaethau "
        "Brycheiniog.[[cite:f23c-brad-pumlumon]]",
        "Bu’r de yn araf i symud, ond nawr, gyda baner y Ddraig yn chwifio ar Bumlumon, atebodd. Roedd y beirdd wedi paratoi’r ffordd i’r "
        "de o Ddyfi yn ogystal ag i’r gogledd ohoni, a chododd y werin ar bob llaw ac ymuno â gwŷr Owain. Ar Fynydd Hyddgen, ar union "
        "ddechrau’r ymgyrch hon, yr ymladdwyd y frwydr a wnaeth fwy na dim, efallai, i ddeffro’r wlad dros Owain.[[cite:f23c-brad-pumlumon]]",
        "Ni allai cestyll y brenin wneud fawr i’w atal. Roedd y canolbarth a’r de yn frith ohonynt, medd Bradley, ond llai na chant o ddynion oedd yn y rhan fwyaf, dyrneidiau gwasgaredig na allent adael eu muriau na chydweithredu.[[cite:f23c-brad-pumlumon]]",
        "Felly daeth y gwanwyn a ddechreuodd â deddfau penyd i ben gyda’r Tuduriaid yn dal Conwy a’r Ddraig yn chwifio dros Bumlumon, a "
        "throdd y fuddugoliaeth ar lethrau Hyddgen godiad dan bwysau yn achos Cymru gyfan.[[cite:b3h-ogs-1401,f23c-brad-pumlumon]]",
    ],
)

# ================================================================ people/dylan-ail-don
_c("f23c-wcd-dylan", WS, "A Welsh Classical Dictionary: Dylan Ail Ton", WBY,
   ("Sir John Rhys thought his father was Gwydion; another version (ByA §26) makes his father Math ap Mathonwy; the story leading "
    "to his death is lost, but the Book of Taliesin refers to it: Marwnad Dylan ail Ton asks ‘Who held the heated iron? Who shaped "
    "it … to be a three-pointed spear for the hand?’; Mab Gyfreu Taliessin asks ‘Whence is the angry noise of the waves on the "
    "shore avenging Dylan?’; in Kat Godeu Taliesin says ‘I have been in a fortress with Dylan Eil Môr’ (translations of W. J. "
    "Gruffydd, Math vab Mathonwy, 1928); Gruffydd took eil to mean ‘like’, eil môr ‘like-the-sea’, and suggested that Dylan had "
    "‘the nature of the sea’, was assistant to a smith who made a poisoned spear and killed him with it, that the smith was his "
    "uncle Gofannon, that the locale was Llanfeuno or Clynnog, and that ‘the moan of the waves is their mourning for Dylan’.",
    "Tybiai Syr John Rhŷs mai Gwydion oedd ei dad; mae fersiwn arall (ByA §26) yn gwneud Math fab Mathonwy’n dad iddo; collwyd yr "
    "hanes a arweiniodd at ei farw, ond mae Llyfr Taliesin yn cyfeirio ato: mae Marwnad Dylan Eil Ton yn gofyn pwy a ddaliodd yr "
    "haearn poeth a’i lunio’n waywffon dri phig; mae Mab Gyfreu Taliessin yn gofyn o ble daw sŵn dig y tonnau ar y lan yn dial "
    "Dylan; yn Cad Goddau dywed Taliesin iddo fod mewn caer gyda Dylan Eil Môr (cyfieithiadau W. J. Gruffydd, Math vab Mathonwy, "
    "1928); cymerai Gruffydd eil i olygu ‘fel’, ac awgrymodd fod gan Dylan anian y môr, ei fod yn was i of a wnaeth waywffon "
    "wenwynig a’i ladd â hi, mai ei ewythr Gofannon oedd y gof, mai Llanfeuno neu Glynnog oedd y fan, ac mai cwyn y tonnau yw eu "
    "galar am Ddylan."),
   WCD)
_c("f23c-wcd-gofannon", WS, "A Welsh Classical Dictionary: Gofannon ap Dôn", WBY,
   ("Named in the Fourth Branch as the uncle of Dylan ail Ton, whom he slew; Dylan was the son of Arianrhod and (probably) Gwydion, "
    "both children of Dôn, so Gofannon was the son of Dôn, as Culhwch and Olwen confirms, where Ysbaddaden Pencawr tells Culhwch he "
    "will never get Gofannon ap Dôn to come and set certain irons for ploughing, for he will only work for a king; Welsh gof, "
    "‘smith’, gofaniaeth, ‘smith’s craft’; the name appears again in Culhwch and Olwen as Gofynion Hen.",
    "Enwir ef yn y Bedwaredd Gainc yn ewythr i Ddylan Eil Ton, a’i lladdodd; roedd Dylan yn fab i Arianrhod a Gwydion (mae’n debyg), "
    "y ddau’n blant Dôn, felly roedd Gofannon yn fab Dôn, fel y cadarnha Culhwch ac Olwen, lle dywed Ysbaddaden Bencawr wrth Gulhwch "
    "na chaiff fyth Ofannon fab Dôn i ddod i osod heyrn i’w aredig, gan na weithia ond i frenin; gof, gofaniaeth; ymddengys yr enw eto yn Culhwch ac Olwen fel Gofynion Hen."),
   WCD)
_c("f23c-wcd-caer", WS, "A Welsh Classical Dictionary: Caer Arianrhod", WBY,
   ("In the Fourth Branch the residence of Arianrhod, by the story in the neighbourhood of Dinas Dinlle, in Llandwrog, Arfon; "
    "Humphrey Llwyd apparently identified it as a shoal about half a mile off the coast in Clynnog; he supplied the name for the "
    "first printed map of Wales, Cambriae Typus, completed in manuscript in 1568 and printed in 1573 in the Supplement to the "
    "atlas of Abraham Ortelius; it reappeared as Caer Arianrhod on the Ordnance Survey map of Carnarvonshire in 1841; F. G. Wynne "
    "examined it at an exceptionally low tide and described it in Arch. Camb. 1913; by the folklore of the district it was "
    "inundated by the sea, but three sisters, Gwennan, Elan and Maelan, escaped because they had come ashore for food or water, "
    "and their names remain in Bedd Gwennan, Tyddyn Elan and Rhos Maelan nearby; F. J. North saw no reason to think the site on the maps correct; in Edward Lhuyd’s Parochialia the place is called Caer Anrhad, said to be named after Anrhad son of Dôn.",
    "Yn y Bedwaredd Gainc, llys Arianrhod, yn ôl yr hanes yng nghyffiniau Dinas Dinlle, yn Llandwrog, Arfon; mae’n debyg mai Humphrey "
    "Llwyd a’i nododd yn fanc tua hanner milltir o’r lan yng Nghlynnog; ef a roes yr enw ar fap printiedig cyntaf Cymru, Cambriae "
    "Typus, a gwblhawyd mewn llawysgrif yn 1568 a’i argraffu yn 1573 yn Atodiad atlas Abraham Ortelius; ailymddangosodd fel Caer "
    "Arianrhod ar fap yr Arolwg Ordnans o Sir Gaernarfon yn 1841; archwiliodd F. G. Wynne ef ar drai eithriadol o isel a’i "
    "ddisgrifio yn Arch. Camb. 1913; yn ôl llên gwerin yr ardal boddwyd ef gan y môr, ond dihangodd tair chwaer, Gwennan, Elan a "
    "Maelan, am iddynt ddod i’r lan i nôl bwyd neu ddŵr, ac erys eu henwau ym Medd Gwennan, Tyddyn Elan a Rhos Maelan gerllaw; ni welai F. J. North reswm dros gredu bod y safle ar y mapiau’n gywir; ym Mharochialia Edward Lhuyd gelwir y lle’n Gaer Anrhad, ar ôl Anrhad fab Dôn, meddir."),
   WCD)

ADD["person:dylan-ail-don"] = dict(
    en=[
        "## The Waves That Mourn Him",
        "The sound of the sea at Clynnog runs all through the old poems. In the Book of Taliesin, besides the Death-song, the poem "
        "Mab Gyfreu Taliessin asks among its hard questions, in W. J. Gruffydd’s English: ‘Whence is the angry noise of the waves on "
        "the shore avenging Dylan?’ In Kat Godeu, the Battle of the Trees, the poet says: ‘I have been in a fortress with Dylan Eil "
        "Môr.’ The Death-song itself asks who held the heated iron and shaped it into a three-pointed spear.[[cite:f23c-wcd-dylan]]",
        "The full story that led to Dylan’s death has not come down. Gruffydd, who read eil as ‘like’, so that eil môr is "
        "like-the-sea, drew the pieces together. Dylan, he thought, had the nature of the sea; he was helper to a smith who made a "
        "poisoned spear and killed him with it; the smith was his uncle Gofannon; the story belonged to Llanfeuno, which is Clynnog; "
        "and ‘the moan of the waves is their mourning for Dylan’.[[cite:f23c-wcd-dylan]]",
        "## Gofannon the Smith",
        "Gofannon was a son of Dôn, as Dylan’s mother Arianrhod was, and so he was the boy’s uncle. His very name is the smith’s, from "
        "the Cymraeg gof, a smith, and gofaniaeth, the smith’s craft. In Culhwch and Olwen the giant Ysbaddaden tells Culhwch that he "
        "will never get Gofannon son of Dôn to come and set the irons for his ploughing, for Gofannon works only for a king. The same text names a Gofynion Hen as well.[[cite:f23c-wcd-gofannon]]",
        "## His Father",
        "Who Dylan’s father was, the Fourth Branch does not say outright. Sir John Rhŷs thought it was Gwydion, Arianrhod’s brother, "
        "and another old account makes it Math son of Mathonwy himself, the king who named the boy.[[cite:f23c-wcd-dylan]]",
        "## Caer Arianrhod",
        "His mother’s own court, Caer Arianrhod, lay by the same shore. The Fourth Branch places it near Dinas Dinlle in Llandwrog. "
        "Humphrey Llwyd marked it on the first printed map of Wales, finished in 1568 and printed in 1573 in the atlas of Abraham "
        "Ortelius, as a shoal about half a mile off the coast of Clynnog, and it came back as Caer Arianrhod on the Ordnance Survey "
        "map of 1841. F. G. Wynne went out to it at an exceptionally low tide and described it in 1913. F. J. North saw no reason to think that the place marked on the maps was the right one, and Edward Lhuyd’s Parochialia calls it Caer Anrhad, after Anrhad son of Dôn.[[cite:f23c-wcd-caer]]",
        "The people of the district told that the caer was drowned by the sea, and that three sisters, Gwennan, Elan and Maelan, "
        "escaped because they had gone ashore to fetch food or water. Their names live on nearby at Bedd Gwennan, Tyddyn Elan and "
        "Rhos Maelan.[[cite:f23c-wcd-caer]] So mother and son are both remembered on the shore of Arfon, Arianrhod in the rocks "
        "beneath the tide and Dylan in the sound of the waves at Clynnog.",
    ],
    cy=[
        "## Y tonnau sy’n ei alaru",
        "Mae sŵn y môr yng Nghlynnog yn rhedeg drwy’r hen gerddi i gyd. Yn Llyfr Taliesin, yn ogystal â’r Farwnad, mae’r gerdd Mab "
        "Gyfreu Taliessin yn gofyn ymhlith ei chwestiynau anodd o ble daw sŵn dig y tonnau ar y lan yn dial Dylan. Yn Cad Goddau, mae’r "
        "bardd yn dweud iddo fod mewn caer gyda Dylan Eil Môr. Mae’r Farwnad ei hun yn gofyn pwy a ddaliodd yr haearn poeth a’i lunio’n "
        "waywffon dri phig.[[cite:f23c-wcd-dylan]]",
        "Ni ddaeth yr hanes llawn a arweiniodd at farw Dylan i lawr atom. Tynnodd Gruffydd, a ddarllenai eil fel ‘fel’, fel mai fel-y-môr "
        "yw eil môr, y darnau ynghyd. Roedd gan Dylan, tybiai, anian y môr; roedd yn was i of a wnaeth waywffon wenwynig a’i ladd â hi; "
        "ei ewythr Gofannon oedd y gof; i Lanfeuno, sef Clynnog, y perthynai’r hanes; a chwyn y tonnau yw eu galar am Ddylan.[[cite:f23c-wcd-dylan]]",
        "## Gofannon y gof",
        "Roedd Gofannon yn fab i Ddôn, fel yr oedd Arianrhod, mam Dylan, ac felly ef oedd ewythr y bachgen. Enw’r gof yw ei enw ei hun, "
        "o’r gair gof a gofaniaeth, crefft y gof. Yn Culhwch ac Olwen mae’r cawr Ysbaddaden yn dweud wrth Gulhwch na chaiff fyth "
        "Ofannon fab Dôn i ddod i osod yr heyrn i’w aredig, oherwydd ni weithia Gofannon ond i frenin. Mae’r un testun yn enwi rhyw Gofynion Hen hefyd.[[cite:f23c-wcd-gofannon]]",
        "## Ei dad",
        "Pwy oedd tad Dylan, nid yw’r Bedwaredd Gainc yn ei ddweud yn blaen. Tybiai Syr John Rhŷs mai Gwydion, brawd Arianrhod, ydoedd, "
        "ac mae hen hanes arall yn ei wneud yn Fath fab Mathonwy ei hun, y brenin a roes ei enw i’r bachgen.[[cite:f23c-wcd-dylan]]",
        "## Caer Arianrhod",
        "Roedd llys ei fam ei hun, Caer Arianrhod, ar yr un lan. Mae’r Bedwaredd Gainc yn ei gosod ger Dinas Dinlle yn Llandwrog. Nododd "
        "Humphrey Llwyd hi ar fap printiedig cyntaf Cymru, a gwblhawyd yn 1568 a’i argraffu yn 1573 yn atlas Abraham Ortelius, fel banc "
        "tua hanner milltir o arfordir Clynnog, a daeth yn ôl fel Caer Arianrhod ar fap yr Arolwg Ordnans yn 1841. Aeth F. G. Wynne allan "
        "ati ar drai eithriadol o isel a’i disgrifio yn 1913. Ni welai F. J. North reswm dros gredu mai’r fan a nodwyd ar y mapiau oedd yr un iawn, ac mae Parochialia Edward Lhuyd yn ei galw’n Gaer Anrhad, ar ôl Anrhad fab Dôn.[[cite:f23c-wcd-caer]]",
        "Adroddai pobl yr ardal i’r gaer gael ei boddi gan y môr, ac i dair chwaer, Gwennan, Elan a Maelan, ddianc am eu bod wedi mynd i’r "
        "lan i nôl bwyd neu ddŵr. Mae eu henwau’n fyw gerllaw ym Medd Gwennan, Tyddyn Elan a Rhos Maelan.[[cite:f23c-wcd-caer]] Felly "
        "cofir y fam a’r mab ill dau ar lan Arfon, Arianrhod yn y creigiau dan y llanw a Dylan yn sŵn y tonnau yng Nghlynnog.",
    ],
)

# ================================================================ battles/the-silures-defeat-a-legion
_c("f23c-lloyd1-silures", LS, "A History of Wales, vol. I, chapter I, pp. 15–16 and note 48", LBY,
   ("Tacitus long ago recorded the observation (doubtless) of Agricola that the swarthy visages and twisted locks of the "
    "South-Welsh tribe of Silures pointed to their Iberian origin: ‘Silurum colorati vultus torti plerumque crines et posita contra "
    "Hispania Hiberos veteres traiecisse easque sedes occupasse fidem faciunt’ (Agricola, xi).",
    "Cofnododd Tacitus sylw Agricola (yn ddiau) fod wynebau tywyll a gwallt cyrliog llwyth y Silwriaid yn ne Cymru yn awgrymu eu bod "
    "o dras Iberaidd: ‘Silurum colorati vultus torti plerumque crines et posita contra Hispania Hiberos veteres traiecisse easque "
    "sedes occupasse fidem faciunt’ (Agricola, xi)."),
   L1)
_c("f23c-lloyd1-frontinus", LS, "A History of Wales, vol. I, chapter III, p. 57", LBY,
   ("In AD 74 Vespasian sent Sextus Julius Frontinus, author of works on the art of war and on aqueducts, ‘a man who happily "
    "combined literary with practical ability’ and of ‘a noble simplicity of character’, who declined a monument: ‘The expense is "
    "unnecessary; our memory will endure if we have deserved it by our life’; he grappled successfully with the conquest of the "
    "Silures; ‘two or three lines in the Agricola … are the sole record handed down of what must have been a very important series "
    "of campaigns, ending about A.D. 78 in the complete occupation of our South Wales. Of the work of Frontinus all that can be "
    "said is that it was never necessary to repeat it.’",
    "Yn 74 OC anfonodd Vespasian Sextus Julius Frontinus, awdur llyfrau ar gelfyddyd rhyfel ac ar draphontydd dŵr, gŵr a unai "
    "ddawn lenyddol ac ymarferol ac o symlrwydd cymeriad urddasol, a wrthododd gofeb gan ddweud bod y gost yn ddiangen, oherwydd y "
    "parhâi ei gof os haeddai hynny drwy ei fywyd; llwyddodd i oresgyn y Silwriaid; dwy neu dair llinell yn yr Agricola yw’r unig "
    "gofnod o gyfres bwysig iawn o ymgyrchoedd a ddaeth i ben tua 78 OC â meddiannu de Cymru’n llwyr; y cyfan y gellir ei ddweud "
    "am waith Frontinus yw na fu raid ei ailwneud."),
   L1)
_c("f23c-lloyd1-caerwent", LS, "A History of Wales, vol. I, chapter III, p. 80 and note 106", LBY,
   ("West and north of Caerleon military necessities were everywhere recognised, to the all but absolute exclusion of Roman civil "
    "life; a few miles east was a different atmosphere: Caerwent, from its name Venta Silurum, was a tribal centre before Rome, "
    "proof of which was afforded by the discovery of an inscription (Athenaeum, 26 September 1903); its ruins have furnished no "
    "evidence of a garrison, and suggest a place of peaceful resort and habitation ‘where luxury was not unknown’; its massive walls "
    "round 40 acres, within 10 miles of Caerleon, were no doubt raised late in the Roman occupation, when each city had to transform "
    "itself into a camp of refuge; from Caerwent it was no long journey to Bath, Aquae Sulis, famous for its medicinal waters and visited from all parts of the province, and Gloucester, one of the few British towns with Roman civic rights, was not far off.",
    "I’r gorllewin ac i’r gogledd o Gaerllion rheolai anghenion milwrol bopeth, bron heb ddim bywyd sifil Rhufeinig; ychydig filltiroedd "
    "i’r dwyrain roedd naws wahanol: roedd Caer-went, o’i henw Venta Silurum, yn ganolfan lwythol cyn Rhufain, fel y profodd arysgrif a "
    "gafwyd (Athenaeum, 26 Medi 1903); ni roes ei hadfeilion dystiolaeth o garsiwn, ac awgrymant fan o fyw heddychlon lle nad oedd moeth "
    "yn anhysbys; codwyd ei muriau enfawr am 40 erw, o fewn 10 milltir i Gaerllion, yn ddiau yn hwyr yn y cyfnod Rhufeinig, pan fu raid i "
    "bob dinas droi’n wersyll noddfa; nid oedd yn daith hir o Gaer-went i Gaerfaddon, Aquae Sulis, enwog am ei dyfroedd iachusol, ac nid oedd Caerloyw, un o’r ychydig drefi â hawliau dinesig Rhufeinig, ymhell."),
   L1)

ADD["battle:silures52"] = dict(
    en=[
        "## The People Tacitus Saw",
        "Who were these people who held out for so long? Tacitus, writing the life of his father-in-law Agricola, set down what was "
        "very likely Agricola’s own observation. The dark faces and the curly hair of the Silures, and the way their land faced Spain, "
        "made him think that Iberians had crossed over in ancient times and settled there. J. E. Lloyd quotes the passage in its Latin: "
        "‘Silurum colorati vultus, torti plerumque crines’.[[cite:f23c-lloyd1-silures]]",
        "Whatever their beginnings, the Roman writers knew the Silures as a people of their own, unlike their neighbours, and Tacitus "
        "never tired of their stubbornness. It took Rome a quarter of a century and some of its best generals to bring them down.",
        "## Frontinus",
        "The man who at last broke their resistance was Sextus Julius Frontinus, sent to Britain by the emperor Vespasian in AD 74. "
        "Lloyd describes him as a writer as well as a soldier, the author of books on the art of war and on aqueducts, and a man of "
        "noble simplicity. He refused the honour of a monument, saying that the cost was needless, for his memory would last if his "
        "life had earned it.[[cite:f23c-lloyd1-frontinus]]",
        "Tacitus gives the whole war only a few words: Frontinus ‘subdued by his arms the powerful and warlike tribe of the Silures’, "
        "overcoming the difficulties of the country as well as the courage of the enemy.[[cite:ro-agricola]] Lloyd regretted that two or "
        "three lines were all the record left of what must have been a very important series of campaigns, ending about AD 78 with "
        "the full occupation of south Wales, and he said of the work of Frontinus only that it never had to be done again.[[cite:f23c-lloyd1-frontinus]]",
        "## Venta Silurum",
        "West and north of the legion’s fortress at Caerleon, Lloyd found, the needs of the army shaped everything, with almost no "
        "Roman town life at all. But a few miles to the east lay a different world. Caerwent had been a centre of the Silures before "
        "Rome came, as its name Venta Silurum suggests, and an inscription found in 1903 gave proof of it.[[cite:f23c-lloyd1-caerwent]]",
        "Its ruins have shown no sign of a Roman garrison. They speak instead of a place of peaceful living, where comfort was not "
        "unknown. Its great walls round forty acres were raised, Lloyd argued, late in the Roman age, when every town had to make "
        "itself a refuge, for there was little need of a fortress ten miles from the legion at Caerleon. From Caerwent it was no long journey to Bath, Aquae Sulis, famous then as now for its healing waters, and Gloucester, one of the few towns of Britain with Roman civic rights, was not far off.[[cite:f23c-lloyd1-caerwent]] "
        "So the people whose very name Ostorius had wanted to blot out lived on in their own walled town, with their own council, "
        "under the name of the Silures.",
    ],
    cy=[
        "## Y bobl a welodd Tacitus",
        "Pwy oedd y bobl hyn a ddaliodd allan cyhyd? Cofnododd Tacitus, wrth ysgrifennu hanes bywyd ei dad-yng-nghyfraith Agricola, yr "
        "hyn a oedd yn fwyaf tebyg yn sylw Agricola ei hun. Gwnâi wynebau tywyll a gwallt cyrliog y Silwriaid, a’r ffordd yr wynebai eu "
        "gwlad Sbaen, iddo dybio bod Iberiaid wedi croesi drosodd yn yr hen amser ac ymgartrefu yno. Mae J. E. Lloyd yn dyfynnu’r darn yn "
        "ei Ladin: ‘Silurum colorati vultus, torti plerumque crines’.[[cite:f23c-lloyd1-silures]]",
        "Beth bynnag eu dechreuad, adwaenai’r awduron Rhufeinig y Silwriaid fel pobl ar wahân, yn wahanol i’w cymdogion, ac ni flinodd "
        "Tacitus ar eu hystyfnigrwydd. Cymerodd chwarter canrif a rhai o gadfridogion gorau Rhufain i’w darostwng.",
        "## Frontinus",
        "Y gŵr a dorrodd eu gwrthwynebiad o’r diwedd oedd Sextus Julius Frontinus, a anfonwyd i Brydain gan yr ymerawdwr Vespasian yn 74 "
        "OC. Mae Lloyd yn ei ddisgrifio fel awdur yn ogystal â milwr, awdur llyfrau ar gelfyddyd rhyfel ac ar draphontydd dŵr, a gŵr o "
        "symlrwydd urddasol. Gwrthododd yr anrhydedd o gofeb, gan ddweud bod y gost yn ddiangen, oherwydd y parhâi ei gof pe bai ei fywyd "
        "wedi ei ennill.[[cite:f23c-lloyd1-frontinus]]",
        "Ychydig eiriau’n unig a rydd Tacitus i’r holl ryfel: darostyngodd Frontinus â’i arfau lwyth nerthol a rhyfelgar y Silwriaid, gan "
        "orchfygu anawsterau’r wlad yn ogystal â dewrder y gelyn.[[cite:ro-agricola]] Gofidiai Lloyd mai dwy neu dair llinell oedd yr unig "
        "gofnod a adawyd o’r hyn a fu, rhaid, yn gyfres bwysig iawn o ymgyrchoedd, a ddaeth i ben tua 78 OC â meddiannu de Cymru’n llwyr, "
        "a’r cyfan a ddywedodd am waith Frontinus oedd na fu raid ei ailwneud.[[cite:f23c-lloyd1-frontinus]]",
        "## Venta Silurum",
        "I’r gorllewin ac i’r gogledd o gaer y lleng yng Nghaerllion, canfu Lloyd, anghenion y fyddin a lywiai bopeth, heb fawr ddim "
        "bywyd tref Rhufeinig. Ond ychydig filltiroedd i’r dwyrain roedd byd gwahanol. Bu Caer-went yn ganolfan i’r Silwriaid cyn dyfod "
        "Rhufain, fel yr awgryma’i henw Venta Silurum, a rhoes arysgrif a gafwyd yn 1903 brawf o hynny.[[cite:f23c-lloyd1-caerwent]]",
        "Ni ddangosodd ei hadfeilion yr un arwydd o garsiwn Rhufeinig. Yn hytrach maent yn sôn am le o fyw heddychlon, lle nad oedd "
        "cysur yn anhysbys. Codwyd ei muriau mawr am ddeugain erw, dadleuai Lloyd, yn hwyr yn yr oes Rufeinig, pan fu raid i bob tref "
        "droi’n noddfa, oherwydd nid oedd fawr angen caer ddeng milltir o’r lleng yng Nghaerllion. Nid oedd yn daith hir o Gaer-went i Gaerfaddon, Aquae Sulis, enwog bryd hynny fel heddiw am ei dyfroedd iachusol, ac nid oedd Caerloyw, un o’r ychydig drefi ym Mhrydain â hawliau dinesig Rhufeinig, ymhell.[[cite:f23c-lloyd1-caerwent]] Felly bu’r "
        "bobl y mynnai Ostorius ddileu eu henw byw ymlaen yn eu tref gaerog eu hunain, gyda’u cyngor eu hunain, dan enw’r Silwriaid.",
    ],
)

# ================================================================ events/agricola-completes-the-conquest
_c("f23c-lloyd1-agricola", LS, "A History of Wales, vol. I, chapter III, pp. 57–58 and notes 26–27", LBY,
   ("Agricola had served in Britain as a military tribune in the special confidence of Suetonius Paulinus and had gone through the "
    "great rebellion; the moderation and justice of his rule may be due in no small degree to his experience that year ‘of the "
    "fatal effects of rapine and oppression’; after the usual offices in Rome he commanded the Twentieth Legion at Deva, then "
    "governed Aquitaine and was named consul; in AD 78 he was chosen to complete the conquest of southern Britain; with picked men from the legions he breasted the hills round the Upper Severn and the Dee and utterly defeated in their mountain fastnesses a race not to be tempted into the open country; at the "
    "beginning of 79 the whole of Wales had been reduced, and he turned to the North for the remaining six years of his rule; he "
    "probably wintered 78–79 at Deva, and lead piping found in 1899 on the north side of Eastgate Street, Chester, now in the "
    "Grosvenor Museum, bears his name as ‘Legatus Augusti pro praetore’ and a date equal to AD 79, perhaps a concrete memorial of his activity there; Pennant held that he passed "
    "through a gap in the Clwydian range he called ‘Bwlch Agricla’, locally ‘Bwlch criglas’; the name Agricola could not have come "
    "down unaltered: it yields Aircol in Old Welsh and would have changed further in modern Welsh.",
    "Bu Agricola ym Mhrydain yn dribiwn milwrol yn ymddiriedaeth arbennig Suetonius Paulinus a mynd drwy’r gwrthryfel mawr; efallai "
    "fod cymedroldeb a chyfiawnder ei lywodraeth yn ddyledus i’w brofiad y flwyddyn honno o effeithiau angheuol ysbail a gormes; wedi’r "
    "swyddi arferol yn Rhufain bu’n arwain yr Ugeinfed Lleng yn Deva, yna’n llywodraethu Aquitania a’i enwi’n gonswl; yn 78 OC fe’i "
    "dewiswyd i gwblhau goresgyn de Prydain; gyda gwŷr dethol o’r llengoedd dringodd y bryniau o amgylch Hafren Uchaf a Dyfrdwy a gorchfygu’n llwyr yn eu cadarnleoedd mynyddig bobl na ellid eu denu i’r tir agored; ar ddechrau 79 roedd Cymru gyfan wedi ei darostwng, a throes at y Gogledd am chwe "
    "blynedd olaf ei lywodraeth; mae’n debyg iddo aeafu 78–79 yn Deva, ac mae pibell blwm a gafwyd yn 1899 ar ochr ogleddol Eastgate "
    "Street, Caer, sydd bellach yn Amgueddfa Grosvenor, yn dwyn ei enw fel llywodraethwr a dyddiad cyfwerth â 79 OC, cofeb gadarn efallai i’w waith yno; daliai Pennant "
    "iddo fynd drwy fwlch ym Mryniau Clwyd a alwai’n ‘Bwlch Agricla’, ‘Bwlch criglas’ yn lleol; ni allai’r enw Agricola ddod i lawr "
    "heb ei newid: Aircol a roddai yn yr Hen Gymraeg, a newidiai ymhellach yn y Gymraeg ddiweddar."),
   L1)
_c("f23c-lloyd1-garrison", LS, "A History of Wales, vol. I, chapter III, pp. 59–60", LBY,
   ("‘After an obstinate struggle of rather more than thirty years, the Western tribes thus came under the direct rule of Rome’; "
    "in Britain ‘the fierce and stubborn valour of the conquered peoples’ and the unconquered barbarians of Caledonia and Hibernia "
    "made a large force necessary: four legions in the period of conquest, three after Agricola, with many auxiliaries, so that the "
    "army of occupation rarely fell below a tenth of the whole Roman force; one legion at York, one at Deva and one at Isca.",
    "Wedi brwydr ystyfnig o ychydig dros ddeng mlynedd ar hugain daeth llwythau’r Gorllewin dan lywodraeth union Rhufain; ym Mhrydain "
    "gwnâi dewrder ffyrnig ac ystyfnig y bobloedd a orchfygwyd, a barbariaid anorchfygol Caledonia a Hibernia, lu mawr yn angenrheidiol: "
    "pedair lleng yng nghyfnod y goresgyn, tair wedi Agricola, gyda llawer o filwyr cynorthwyol, fel mai anaml y syrthiai’r fyddin "
    "feddiannu’n is na degfed ran o holl lu Rhufain; un lleng yn Efrog, un yn Deva ac un yn Isca."),
   L1)

ADD["event:Agricola completes the conquest"] = dict(
    en=[
        "## Bwlch Agricla",
        "If the Ordovices are remembered on the map of Arfon, Agricola too was once thought to have left his name on the map of "
        "Wales. Thomas Pennant believed that the general passed westward through a gap in the Clwydian hills which he called Bwlch "
        "Agricla. Lloyd found that the place is known locally as Bwlch Criglas, and he showed that the name Agricola could not have "
        "come down unchanged: in Old Welsh it became Aircol, and in modern Welsh it would have changed further still.[[cite:f23c-lloyd1-agricola]]",
        "## The Road to Command",
        "Agricola had climbed to command step by step. After his years under Suetonius Paulinus, in which he lived through the great "
        "rising in Britain, he held the usual offices in Rome, then came back to lead the Twentieth Legion at Deva, Chester. Later he "
        "governed Aquitaine and was named consul, and in AD 78, by Lloyd’s reckoning, he was chosen to complete the conquest of "
        "southern Britain.[[cite:f23c-lloyd1-agricola]]",
        "Lloyd thought that the moderation and justice for which Agricola’s rule was praised owed much to what he had seen, in that "
        "year of rising, of ‘the fatal effects of rapine and oppression’.[[cite:f23c-lloyd1-agricola]]",
        "## A Name in Lead at Chester",
        "Agricola probably spent the winter of AD 78–79 at Deva. Lead piping found in 1899 on the north side of Eastgate Street in "
        "Chester, and kept in the Grosvenor Museum, bears his name as governor of the province, Legatus Augusti pro praetore, and a "
        "date in AD 79. Lloyd saw in it, perhaps, a solid memorial of his work there.[[cite:f23c-lloyd1-agricola]]",
        "His march that first autumn had been hard won. With picked men from the legions, Lloyd writes, he climbed the hills round the upper Severn and the Dee and utterly defeated in their mountain strongholds a people who would not be drawn into the open country.[[cite:f23c-lloyd1-agricola]]",
        "By the beginning of that year, Lloyd writes, the whole of Wales had been brought under Rome, and Agricola was free to turn to "
        "his wars in the North, which filled the remaining six years of his rule.[[cite:f23c-lloyd1-agricola]]",
        "## The Garrison of the West",
        "In Lloyd’s words, ‘after an obstinate struggle of rather more than thirty years, the Western tribes thus came under the "
        "direct rule of Rome’. Holding them took a great army. ‘The fierce and stubborn valour of the conquered peoples’, together with "
        "the unconquered peoples beyond, made Britain one of the most heavily garrisoned provinces of the empire.[[cite:f23c-lloyd1-garrison]]",
        "There were four legions in the years of conquest and three after Agricola, with many auxiliaries besides, so that the army "
        "of occupation seldom fell below a tenth of the whole Roman army. One legion stood at York, one at Deva and one at Isca, "
        "Caerleon.[[cite:f23c-lloyd1-garrison]] Two of the three stood on the borders of Wales, at Chester and Caerleon, "
        "a sign of how hard the peoples of Wales had fought.",
    ],
    cy=[
        "## Bwlch Agricla",
        "Os cofir yr Ordovices ar fap Arfon, credid unwaith i Agricola yntau adael ei enw ar fap Cymru. Credai Thomas Pennant i’r "
        "cadfridog fynd tua’r gorllewin drwy fwlch ym Mryniau Clwyd a alwai’n Fwlch Agricla. Canfu Lloyd mai Bwlch Criglas yw’r enw "
        "lleol, a dangosodd na allai’r enw Agricola fod wedi dod i lawr heb ei newid: Aircol a ddaeth ohono yn yr Hen Gymraeg, ac yn y "
        "Gymraeg ddiweddar byddai wedi newid ymhellach eto.[[cite:f23c-lloyd1-agricola]]",
        "## Y ffordd i’r awenau",
        "Dringodd Agricola i’r awenau gam wrth gam. Wedi ei flynyddoedd dan Suetonius Paulinus, pan aeth drwy’r gwrthryfel mawr ym "
        "Mhrydain, daliodd y swyddi arferol yn Rhufain, yna dychwelyd i arwain yr Ugeinfed Lleng yn Deva, Caer. Yn ddiweddarach "
        "llywodraethodd Aquitania a’i enwi’n gonswl, ac yn 78 OC, yn ôl cyfrif Lloyd, fe’i dewiswyd i gwblhau goresgyn de "
        "Prydain.[[cite:f23c-lloyd1-agricola]]",
        "Tybiai Lloyd fod y cymedroldeb a’r cyfiawnder y canmolid llywodraeth Agricola amdanynt yn ddyledus iawn i’r hyn a welsai, ym "
        "mlwyddyn y gwrthryfel, o effeithiau angheuol ysbail a gormes.[[cite:f23c-lloyd1-agricola]]",
        "## Enw mewn plwm yng Nghaer",
        "Mae’n debyg i Agricola dreulio gaeaf 78–79 OC yn Deva. Mae pibell blwm a gafwyd yn 1899 ar ochr ogleddol Eastgate Street yng "
        "Nghaer, ac a gedwir yn Amgueddfa Grosvenor, yn dwyn ei enw fel llywodraethwr y dalaith, Legatus Augusti pro praetore, a "
        "dyddiad yn 79 OC. Gwelai Lloyd ynddi, efallai, gofeb gadarn i’w waith yno.[[cite:f23c-lloyd1-agricola]]",
        "Bu’r ymdaith yr hydref cyntaf hwnnw’n un galed. Gyda gwŷr dethol o’r llengoedd, medd Lloyd, dringodd y bryniau o amgylch Hafren uchaf a Dyfrdwy a gorchfygu’n llwyr yn eu cadarnleoedd mynyddig bobl na fynnent gael eu denu i’r tir agored.[[cite:f23c-lloyd1-agricola]]",
        "Erbyn dechrau’r flwyddyn honno, medd Lloyd, roedd Cymru gyfan wedi ei dwyn dan Rufain, ac roedd Agricola’n rhydd i droi at ei "
        "ryfeloedd yn y Gogledd, a lanwodd chwe blynedd olaf ei lywodraeth.[[cite:f23c-lloyd1-agricola]]",
        "## Garsiwn y gorllewin",
        "Yng ngeiriau Lloyd, wedi brwydr ystyfnig o ychydig dros ddeng mlynedd ar hugain y daeth llwythau’r Gorllewin dan lywodraeth "
        "union Rhufain. Roedd eu dal yn galw am fyddin fawr. Gwnâi dewrder ffyrnig ac ystyfnig y bobloedd a orchfygwyd, ynghyd â’r "
        "bobloedd anorchfygol y tu hwnt, Brydain yn un o daleithiau trymaf eu garsiwn yn yr ymerodraeth.[[cite:f23c-lloyd1-garrison]]",
        "Roedd pedair lleng yno ym mlynyddoedd y goresgyn a thair wedi Agricola, gyda llawer o filwyr cynorthwyol yn ogystal, fel mai "
        "anaml y syrthiai’r fyddin feddiannu’n is na degfed ran o holl fyddin Rhufain. Safai un lleng yn Efrog, un yn Deva ac un yn "
        "Isca, Caerllion.[[cite:f23c-lloyd1-garrison]] Safai dwy o’r tair ar ffiniau Cymru, yng Nghaer ac yng Nghaerllion, "
        "arwydd o mor galed yr ymladdodd pobloedd Cymru.",
    ],
)

# ================================================================ events/the-curriculum-for-wales
_c("f23c-hwb-humanities", ("Hwb, Welsh Government", "Hwb, Llywodraeth Cymru"),
   "Curriculum for Wales: Humanities, statements of what matters",
   ("Welsh Government, Hwb, Curriculum for Wales guidance", "Llywodraeth Cymru, Hwb, canllawiau Cwricwlwm i Gymru"),
   ("The five statements of what matters for Humanities: ‘Enquiry, exploration and investigation inspire curiosity about the world, "
    "its past, present and future’; ‘Events and human experiences are complex, and are perceived, interpreted and represented in "
    "different ways’; ‘Our natural world is diverse and dynamic, influenced by processes and human actions’; ‘Human societies are "
    "complex and diverse, and shaped by human actions and beliefs’; ‘Informed, self-aware citizens engage with the challenges and "
    "opportunities that face humanity’; learning about their locality and Wales can help cultivate in learners ‘a sense of place "
    "and sense of belonging, as embodied in the Welsh word cynefin’; it speaks of ‘consistent exposure to the story of their "
    "locality and the story of Wales’, and of an appreciation of identity, heritage and cynefin, including the history of Wales and "
    "the world.",
    "Pum datganiad yr hyn sy’n bwysig yn y Dyniaethau: mae ymholi, archwilio ac ymchwilio’n ennyn chwilfrydedd am y byd, ei "
    "orffennol, ei bresennol a’i ddyfodol; mae digwyddiadau a phrofiadau dynol yn gymhleth, ac yn cael eu canfod, eu dehongli a’u "
    "cynrychioli mewn ffyrdd gwahanol; mae ein byd naturiol yn amrywiol ac yn ddeinamig; mae cymdeithasau dynol yn gymhleth ac "
    "amrywiol, ac wedi eu llunio gan weithredoedd a chredoau pobl; mae dinasyddion gwybodus a hunanymwybodol yn ymwneud â’r heriau "
    "a’r cyfleoedd sy’n wynebu dynoliaeth; gall dysgu am eu cynefin a Chymru feithrin ymdeimlad o le a pherthyn, fel yn y gair "
    "cynefin; mae’n sôn am ddod i gysylltiad cyson â stori eu hardal a stori Cymru, a gwerthfawrogi hunaniaeth, treftadaeth a "
    "chynefin, gan gynnwys hanes Cymru a’r byd."),
   "https://hwb.gov.wales/curriculum-for-wales/humanities/statements-of-what-matters/")
_c("f23c-estyn-2021", ("Estyn", "Estyn"),
   "Stronger focus needed in schools to improve the teaching of Welsh and ethnic minority history and culture",
   ("Estyn, His Majesty’s Inspectorate for Education and Training in Wales, news release, 7 October 2021",
    "Estyn, Arolygiaeth Ei Fawrhydi dros Addysg a Hyfforddiant yng Nghymru, datganiad, 7 Hydref 2021"),
   ("Schools need to give ‘more opportunities for pupils to learn about local, Welsh, and Black, Asian, and Minority Ethnic history "
    "and culture’; ‘the majority of pupils have little knowledge of the historical events that have shaped their local area’; they "
    "do not connect individuals and events in Welsh history to global history; ‘teachers need more support and professional "
    "learning’; ‘pupils enjoy learning about local and Welsh history, identity and culture’; at Pillgwenlly Primary School local "
    "area projects help pupils recognise the diverse society they live in; Chief Inspector Claire Morgan said more needs to be done "
    "so that teaching represents all of Wales’s communities; support should help schools ‘create a curriculum that reflects the "
    "culture, environment and history of Wales’.",
    "Mae angen i ysgolion roi mwy o gyfleoedd i ddisgyblion ddysgu am hanes a diwylliant lleol, Cymreig a phobl Ddu, Asiaidd ac "
    "Ethnig Leiafrifol; ychydig o wybodaeth sydd gan y rhan fwyaf o ddisgyblion am y digwyddiadau a luniodd eu hardal; nid ydynt yn "
    "cysylltu pobl a digwyddiadau hanes Cymru â hanes y byd; mae angen mwy o gefnogaeth a dysgu proffesiynol ar athrawon; mae "
    "disgyblion yn mwynhau dysgu am hanes, hunaniaeth a diwylliant lleol a Chymreig; yn Ysgol Gynradd Pillgwenlly mae prosiectau "
    "ardal yn helpu disgyblion i adnabod y gymdeithas amrywiol y maent yn byw ynddi; dywedodd y Prif Arolygydd Claire Morgan fod "
    "angen gwneud mwy fel bod yr addysgu’n cynrychioli holl gymunedau Cymru; dylai cefnogaeth helpu ysgolion i greu cwricwlwm sy’n "
    "adlewyrchu diwylliant, amgylchedd a hanes Cymru."),
   "https://estyn.gov.wales/news/stronger-focus-needed-in-schools-to-improve-the-teaching-of-welsh-and-ethnic-minority-history-and-culture/")

ADD["event:The Curriculum for Wales"] = dict(
    en=[
        "## Humanities and Cynefin",
        "Those many stories are taught above all in one of the six Areas, the Humanities. Its work is set out in five statements of what matters. "
        "The first says that ‘enquiry, exploration and investigation inspire curiosity about the world, its past, present and "
        "future’, and the second that ‘events and human experiences are complex, and are perceived, interpreted and represented in "
        "different ways’.[[cite:f23c-hwb-humanities]]",
        "The others speak of a natural world ‘diverse and dynamic, influenced by processes and human actions’, of human societies "
        "‘shaped by human actions and beliefs’, and of informed, self-aware citizens who meet the challenges and chances that face "
        "humanity.[[cite:f23c-hwb-humanities]]",
        "At the heart of it is a Welsh word. The guidance says that learning about their own place can grow in children ‘a sense of "
        "place and sense of belonging, as embodied in the Welsh word cynefin’. Through ‘consistent exposure to the story of their "
        "locality and the story of Wales’, children are to come to value their identity, their heritage and their cynefin, including "
        "the history of Wales and of the world.[[cite:f23c-hwb-humanities]]",
        "## What the Inspectors Found",
        "As the new curriculum was being made ready, the schools inspectorate, Estyn, looked at how Welsh history was being taught. "
        "Its report, published on 7 October 2021, found that the majority of pupils had little knowledge of the historical events "
        "that had shaped their own area, and that they did not link the people and events of Welsh history to the history of the "
        "wider world. The Chief Inspector, Claire Morgan, said that more needed to be done so that teaching and learning represent all of Wales’s communities.[[cite:f23c-estyn-2021]]",
        "It also found that pupils enjoy learning about local and Welsh history, identity and culture. At Pillgwenlly Primary School "
        "projects on the local area helped pupils to see the diverse society they live in. Estyn called for more support, "
        "training and resources for teachers, so that schools could ‘create a curriculum that reflects the culture, environment and "
        "history of Wales’.[[cite:f23c-estyn-2021]]",
        "## Wales’s Story at the Heart",
        "The new curriculum makes the history of Wales a part of every child’s learning that no school may leave out, "
        "together with the stories of Black, Asian and minority ethnic people.[[cite:tb-cfw-gov]] One of its mandatory statements, "
        "‘Human societies are complex and diverse, and shaped by human actions and beliefs’, asks learners to understand the many "
        "sides of societies past and present.[[cite:tx-cfw-bame]]",
        "And it looks forward as well as back. In 2015 Wales passed a law in the interests of future "
        "generations, the first law of its kind in the world, and that Well-being of Future Generations Act lies at the core of the new curriculum. As one United "
        "Nations official said of it, ‘What Wales is doing today, the world will do tomorrow.’[[cite:tb-fg-commissioner]] From the age of three to sixteen, the children of Wales now learn their own country’s story as of right, in their own cynefin.",
    ],
    cy=[
        "## Y Dyniaethau a chynefin",
        "Dysgir y straeon niferus hynny’n bennaf yn un o’r chwe Maes, y Dyniaethau. Gosodir ei waith mewn pum datganiad o’r hyn sy’n "
        "bwysig. Dywed y cyntaf fod ymholi, archwilio ac ymchwilio’n ennyn chwilfrydedd am y byd, ei orffennol, ei bresennol a’i "
        "ddyfodol, a’r ail fod digwyddiadau a phrofiadau dynol yn gymhleth, ac yn cael eu canfod, eu dehongli a’u cynrychioli mewn "
        "ffyrdd gwahanol.[[cite:f23c-hwb-humanities]]",
        "Mae’r lleill yn sôn am fyd naturiol amrywiol a deinamig, wedi ei lunio gan brosesau a gweithredoedd dynol, am gymdeithasau "
        "dynol wedi eu llunio gan weithredoedd a chredoau pobl, ac am ddinasyddion gwybodus a hunanymwybodol sy’n wynebu heriau a "
        "chyfleoedd dynoliaeth.[[cite:f23c-hwb-humanities]]",
        "Wrth ei galon mae gair Cymraeg. Dywed y canllawiau y gall dysgu am eu lle eu hunain dyfu mewn plant ymdeimlad o le a "
        "pherthyn, fel a geir yn y gair cynefin. Drwy ddod i gysylltiad cyson â stori eu hardal a stori Cymru, mae plant i ddod i "
        "werthfawrogi eu hunaniaeth, eu treftadaeth a’u cynefin, gan gynnwys hanes Cymru a’r byd.[[cite:f23c-hwb-humanities]]",
        "## Yr hyn a ganfu’r arolygwyr",
        "Wrth i’r cwricwlwm newydd gael ei baratoi, edrychodd Estyn, arolygiaeth yr ysgolion, ar sut y dysgid hanes Cymru. Canfu ei "
        "adroddiad, a gyhoeddwyd ar 7 Hydref 2021, mai ychydig o wybodaeth oedd gan y rhan fwyaf o ddisgyblion am y digwyddiadau "
        "hanesyddol a luniodd eu hardal eu hunain, ac nad oeddent yn cysylltu pobl a digwyddiadau hanes Cymru â hanes y byd "
        "ehangach. Dywedodd y Prif Arolygydd, Claire Morgan, fod angen gwneud mwy fel bod yr addysgu a’r dysgu’n cynrychioli holl gymunedau Cymru.[[cite:f23c-estyn-2021]]",
        "Canfu hefyd fod disgyblion yn mwynhau dysgu am hanes, hunaniaeth a diwylliant lleol a Chymreig. Yn Ysgol Gynradd Pillgwenlly "
        "helpai prosiectau ar yr ardal leol ddisgyblion i weld y gymdeithas amrywiol y maent yn byw ynddi. Galwodd "
        "Estyn am fwy o gefnogaeth, hyfforddiant ac adnoddau i athrawon, fel y gallai ysgolion greu cwricwlwm sy’n adlewyrchu "
        "diwylliant, amgylchedd a hanes Cymru.[[cite:f23c-estyn-2021]]",
        "## Stori Cymru wrth y galon",
        "Mae’r cwricwlwm newydd yn gwneud hanes Cymru’n rhan o ddysgu pob plentyn na chaiff yr un ysgol ei hepgor, ynghyd â "
        "straeon pobl Ddu, Asiaidd ac ethnig leiafrifol.[[cite:tb-cfw-gov]] Mae un o’i ddatganiadau gorfodol, bod cymdeithasau dynol "
        "yn gymhleth ac amrywiol ac wedi eu llunio gan weithredoedd a chredoau pobl, yn gofyn i ddysgwyr ddeall sawl wyneb cymdeithasau’r "
        "gorffennol a’r presennol.[[cite:tx-cfw-bame]]",
        "Ac mae’n edrych ymlaen yn ogystal ag yn ôl. Yn 2015 pasiodd Cymru ddeddf er lles cenedlaethau’r dyfodol, y ddeddf "
        "gyntaf o’i bath yn y byd, ac mae Deddf Llesiant Cenedlaethau’r Dyfodol wrth graidd y cwricwlwm newydd. Fel y dywedodd un o swyddogion y "
        "Cenhedloedd Unedig amdani, ‘What Wales is doing today, the world will do tomorrow.’[[cite:tb-fg-commissioner]] O dair oed hyd un ar bymtheg, "
        "mae plant Cymru bellach yn dysgu stori eu gwlad eu hunain fel hawl, yn eu cynefin eu hunain.",
    ],
)
