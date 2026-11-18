"""More for the Roman-age person pages (3-minute pages, Ifan, 17 November 2026). Loaded by src/person_long.py."""
from person_long_common import wp, src

CITES = {}
ADD = {}


def cyw(title, note_en, note_cy):
    """A chip for a Welsh Wikipedia article."""
    return src("Wicipedia", "Wicipedia", title, "Welsh Wikipedia", "Wicipedia Cymraeg", note_en, note_cy,
               url="https://cy.wikipedia.org/wiki/" + title.replace(" ", "_"), lang="cy")


# ---------------------------------------------------------------- Caratacus
CITES["pxr-cara"] = wp("Caratacus", "Caratacus",
    "Tacitus gives the opening of his speech: if his nobility and fortune had been matched by moderation in success, he would have come to the City as a friend rather than a captive; two hills in Shropshire are called Caer Caradoc, fort of Caradoc: an Iron Age hill fort and Scheduled Monument near Clun overlooking Chapel Lawn, and a prominent hill with an Iron Age hill fort near Church Stretton, 16 miles to the north-east.",
    "Mae Tacitus yn rhoi dechrau ei araith: pe bai ei uchelwaed a’i ffawd wedi’u paru â chymedroldeb mewn llwyddiant, byddai wedi dod i’r Ddinas yn gyfaill yn hytrach nag yn garcharor; gelwir dau fryn yn swydd Amwythig yn Gaer Caradog: bryngaer o Oes yr Haearn a Heneb Gofrestredig ger Colunwy uwchben Chapel Lawn, a bryn amlwg â bryngaer o Oes yr Haearn ger Church Stretton, 16 milltir i’r gogledd-ddwyrain.")
CITES["pxr-cara-cy"] = cyw("Caradog",
    "The last battle was somewhere in the land of the Ordovices, but it is not known where; the hill fort of Caer Caradog near Cerrigydrudion is sometimes suggested.",
    "Roedd y frwydr olaf yn rhywle yn nhiriogaeth yr Ordoficiaid, ond ni wyddir ymhle; cynigir weithiau fryngaer Caer Caradog, ger Cerrigydrudion.")
ADD["caratacus"] = dict(en=[
    "## As a friend, not a captive",
    "Tacitus gives the opening of the speech as well. Had his good fortune been matched by moderation, Caratacus said, he would have come to Rome as a friend and not as a captive, and the emperor would not have scorned a treaty with a man of famous ancestors who ruled many peoples.[[cite:ro-speech]]",
    "## Caer Caradog",
    "His name is on the hills of the borderland. Lloyd thought that some faint tradition of his struggle may be kept in the name Caer Caradog, borne by more than one hill fort in southern Shropshire: there is a Caer Caradoc near Church Stretton and another near Clun, also known as Gaer Ditches, which has itself been put forward as the place of his last stand.[[cite:g43-lloyd-caratacus]]",
], cy=[
    "## Yn gyfaill, nid yn garcharor",
    "Mae Tacitus yn rhoi dechrau’r araith hefyd. Pe bai ei ffawd dda wedi’i pharu â chymedroldeb, meddai Caradog, byddai wedi dod i Rufain yn gyfaill ac nid yn garcharor, ac ni fyddai’r ymerawdwr wedi diystyru cytundeb â gŵr o hynafiaid enwog a lywodraethai lawer o bobloedd.[[cite:ro-speech]]",
    "## Caer Caradog",
    "Mae ei enw ar fryniau’r gororau. Credai Lloyd fod rhyw draddodiad gwan o’i frwydr ar gadw efallai yn yr enw Caer Caradog, a geir ar fwy nag un fryngaer yn ne Swydd Amwythig: mae Caer Caradoc ger Church Stretton ac un arall ger Colunwy, a elwir hefyd yn Gaer Ditches, a gynigiwyd hithau fel man ei frwydr olaf.[[cite:g43-lloyd-caratacus]]",
])

# ---------------------------------------------------------------- Buddug
CITES["pxr-boud"] = wp("Boudica", "Boudica",
    "Tacitus wrote some years after the rising, but his father-in-law Agricola was an eyewitness, serving in Britain as a tribune under Suetonius Paulinus; the Iceni made some of the earliest known British coins, and had risen against Rome before, in 47, when the governor Ostorius Scapula planned to disarm the peoples under Roman control; Kenneth Jackson concluded that the name Boudica, from later Welsh Buddug and Irish Buaidheach, comes from a word for victory.",
    "Ysgrifennodd Tacitus rai blynyddoedd wedi’r gwrthryfel, ond roedd ei dad-yng-nghyfraith Agricola yn llygad-dyst, yn gwasanaethu ym Mhrydain fel tribwn dan Suetonius Paulinus; gwnaeth yr Iceni rai o’r darnau arian Prydeinig cynharaf sy’n hysbys, ac roeddent wedi codi yn erbyn Rhufain o’r blaen, yn 47, pan fwriadai’r llywodraethwr Ostorius Scapula ddiarfogi’r bobloedd dan reolaeth Rhufain; daeth Kenneth Jackson i’r casgliad fod yr enw Boudica, o’r Gymraeg ddiweddarach Buddug a’r Wyddeleg Buaidheach, yn dod o air am fuddugoliaeth.")
CITES["pxr-boud-cy"] = cyw("Buddug (Boudica)",
    "There is an especially interesting chapter on her in Drych y Prif Oesoedd (1716 and 1740), the popular and influential history by Theophilus Evans; in 1912 the industrialist and politician D. A. Thomas agreed to pay for a series of statues for the Marble Hall of the new City Hall in Cardiff; the Welsh were given the choice in a competition, and James Havard Thomas helped choose the people and sculptors; the scheme was unveiled by David Lloyd George in October 1916.",
    "Ceir pennod arbennig o ddiddorol amdani yn ‘Drych y Prif Oesoedd’ (1716 a 1740), llyfr hanes poblogaidd a dylanwadol Theophilus Evans; yn 1912 cytunodd y diwydiannwr a’r gwleidydd D. A. Thomas i ariannu cyfres o gerfluniau ar gyfer y Neuadd Farmor yn adeilad newydd Neuadd y Ddinas, Caerdydd; rhoddwyd y dewis i’r Cymry mewn cystadleuaeth, a bu James Havard Thomas yn cynorthwyo i ddewis y bobl a’r cerflunwyr; dadorchuddiwyd y cynllun gan David Lloyd George ym mis Hydref 1916.")
ADD["buddug"] = dict(en=[
    "## The general she faced",
    "The general who faced her, Suetonius Paulinus, first appears in AD 42, when he put down a revolt in Mauretania in north Africa and became the first Roman to cross the Atlas mountains. He was made governor of Britain in 58, and he was attacking the Druids of Anglesey at the start of the campaigning season of 61 when the rising of the Iceni broke out.[[cite:g43-bbc-suetonius,g43-lloyd-mona]]",
    "## Victory in two languages",
    "Her name comes from the old British word boudi, victory, and so in Welsh she is Buddug, the name Theophilus Evans gave her in his Drych y Prif Oesoedd of 1716.[[cite:g37-lloyd-conquest]]",
    "## Chosen by the people of Wales",
    "In the eighteenth century Theophilus Evans gave her a memorable chapter of Drych y Prif Oesoedd, the popular and influential history of the early Britons. The statues in Cardiff City Hall were paid for by D. A. Thomas from 1912, and the people of Wales were asked to choose the heroes in a public competition. Buddug was among those chosen, and David Lloyd George unveiled the statues in October 1916.[[cite:pxr-boud-cy]]",
], cy=[
    "## Y cadfridog a wynebodd",
    "Mae’r cadfridog a’i hwynebodd, Suetonius Paulinus, yn ymddangos gyntaf yn 42 OC, pan roddodd derfyn ar wrthryfel ym Mauretania yng ngogledd Affrica a dod y Rhufeiniwr cyntaf i groesi mynyddoedd Atlas. Fe’i gwnaed yn llywodraethwr Prydain yn 58, ac roedd yn ymosod ar dderwyddon Môn ar ddechrau tymor ymgyrchu 61 pan dorrodd gwrthryfel yr Iceni allan.[[cite:g43-bbc-suetonius,g43-lloyd-mona]]",
    "## Buddugoliaeth mewn dwy iaith",
    "Daw ei henw o’r hen air Brythoneg boudi, buddugoliaeth, ac felly Buddug yw hi yn Gymraeg, yr enw a roddodd Theophilus Evans iddi yn ei Drych y Prif Oesoedd yn 1716.[[cite:g37-lloyd-conquest]]",
    "## Wedi’i dewis gan bobl Cymru",
    "Yn y ddeunawfed ganrif rhoddodd Theophilus Evans bennod gofiadwy iddi yn Drych y Prif Oesoedd, hanes poblogaidd a dylanwadol y Brythoniaid cynnar. Talwyd am gerfluniau Neuadd y Ddinas Caerdydd gan D. A. Thomas o 1912, a gofynnwyd i bobl Cymru ddewis yr arwyr mewn cystadleuaeth gyhoeddus. Roedd Buddug ymhlith y rhai a ddewiswyd, a dadorchuddiodd David Lloyd George y cerfluniau ym mis Hydref 1916.[[cite:pxr-boud-cy]]",
])

# ---------------------------------------------------------------- Julius and Aaron
CITES["pxr-jul"] = wp("Julius and Aaron", "Julius_and_Aaron",
    "Jeremy K. Knight believed Gildas’ information on Julius and Aaron should be taken seriously, for he was ‘a muddled, but honest, witness’; the record of about 1113 tells how the Norman landowner Robert of Chandos gave land including the church of Julius and Aaron to Bec; both churches are named again in confirmations of Goldcliff’s endowment of about 1154–58 and of 1204 by Hubert Walter, Archbishop of Canterbury; a lease of 1728 lists fields including Cae’r Fynwent, the field of the graveyard; the site is now a sloping field beside houses called Mount St Alban.",
    "Credai Jeremy K. Knight y dylid cymryd gwybodaeth Gildas am Julius ac Aaron o ddifrif, oherwydd ei fod yn ‘dyst dryslyd, ond gonest’; mae cofnod o tua 1113 yn dweud sut y rhoddodd y tirfeddiannwr Normanaidd Robert de Chandos dir yn cynnwys eglwys Julius ac Aaron i Bec; enwir y ddwy eglwys eto mewn cadarnhadau o waddol Goldcliff tua 1154–58 ac yn 1204 gan Hubert Walter, Archesgob Caergaint; mae prydles o 1728 yn rhestru caeau gan gynnwys Cae’r Fynwent; mae’r safle bellach yn gae ar lethr ger tai o’r enw Mount St Alban.")
ADD["julius-and-aaron"] = dict(en=[
    "## The city of the legions",
    "When Gerald of Wales passed through Caerleon, the city of the legions, he described its Roman palaces and great tower, its hot baths, temples and theatres within fine walls, and he recorded that Julius and Aaron were buried there.[[cite:g09-gerald-caerleon]]",
], cy=[
    "## Dinas y llengoedd",
    "Pan aeth Gerallt Gymro drwy Gaerllion, dinas y llengoedd, disgrifiodd ei phalasau Rhufeinig a’i thŵr mawr, ei baddonau poeth, ei themlau a’i theatrau o fewn muriau gwych, a chofnododd fod Julius ac Aaron wedi’u claddu yno.[[cite:g09-gerald-caerleon]]",
])

# ---------------------------------------------------------------- Cynan Meiriadog
CITES["pxr-conan"] = wp("Conan Meriadoc", "Conan_Meriadoc",
    "In The Dream, Conan and his brother Afaon (Adeon son of Eudaf in Guest’s translation) at once become Maxen’s loyal companions and later help him win back Rome; Conan appears in the prologue of the Latin Life of Saint Goeznovius; in the Cornish miracle play Beunans Meriasek Conan is a kinsman of Saint Meriasek; in the fifteenth century the Bretons used the Conan story, as told in the Life of Saint Meriadoc, to claim precedence for the Breton nobility over the kings of France, and its political weight declined after the union of Brittany and France in 1532; from the mid-eighteenth century Breton historians tried to establish his historical existence.",
    "Yn y Breuddwyd mae Cynan a’i frawd Adeon (Afaon) yn troi’n gymdeithion ffyddlon i Facsen ar unwaith ac yn ei helpu i adennill Rhufain yn ddiweddarach; mae Cynan yn ymddangos yn rhagair Buchedd Ladin Sant Goeznovius; yn y ddrama firagl Gernyweg Beunans Meriasek mae Cynan yn perthyn i Sant Meriasek; yn y bymthegfed ganrif defnyddiodd y Llydawiaid stori Cynan, fel y’i hadroddir ym Muchedd Sant Meriadoc, i hawlio blaenoriaeth i uchelwyr Llydaw dros frenhinoedd Ffrainc, a gwanhaodd ei phwysau gwleidyddol wedi uno Llydaw a Ffrainc yn 1532; o ganol y ddeunawfed ganrif ceisiodd haneswyr Llydaw sefydlu ei fodolaeth hanesyddol.")
ADD["cynan-meiriadog"] = dict(en=[
    "## Brothers in arms",
    "In the Dream, Cynan does not go alone. When Macsen must win back Rome, he and his brother Adeon lead the men of Britain, and it is they who take the city for him.[[cite:g37-macsen-guest]]",
    "## Pride of a nation",
    "Cynan’s name was carried far beyond the Dream. The first writer to name him is the biographer of Saint Gouzenou, in 1019, who calls Conan Meriadoc a good Catholic and a warlike man who crossed the sea with a great multitude and made his first home at Castel Meriadoc near Morlaix. The historians of Brittany made him the ancestor of its kings: the duke who held Armorica after Maximus fell, and from 409 ruled it as sovereign until his death about 421.[[cite:g62-lbs-cynan]]",
], cy=[
    "## Brodyr mewn arfau",
    "Yn y Breuddwyd, nid yw Cynan yn mynd ar ei ben ei hun. Pan fo rhaid i Facsen ennill Rhufain yn ôl, ef a’i frawd Adeon sy’n arwain gwŷr Prydain, a hwy sy’n cipio’r ddinas iddo.[[cite:g37-macsen-guest]]",
    "## Balchder cenedl",
    "Cludwyd enw Cynan ymhell y tu hwnt i’r Breuddwyd. Yr awdur cyntaf i’w enwi yw cofiannydd Sant Gouzenou, yn 1019, sy’n galw Conan Meriadoc yn Gatholig da ac yn ŵr rhyfelgar a groesodd y môr gyda thyrfa fawr a gwneud ei gartref cyntaf yng Nghastel Meriadoc ger Morlaix. Gwnaeth haneswyr Llydaw ef yn gyndad i’w brenhinoedd: y dug a ddaliodd Armorica wedi cwymp Macsen, ac o 409 a’i llywodraethodd yn sofran hyd ei farw tua 421.[[cite:g62-lbs-cynan]]",
])

# ---------------------------------------------------------------- Pelagius
CITES["pxr-pel"] = wp("Pelagius", "Pelagius",
    "Bishop John of Jerusalem, a personal friend of Pelagius, called a council in July 415; the theologian Carol Harrison says Pelagius presented ‘a radically different alternative to Western understandings of the human person, human responsibility and freedom, ethics and the nature of salvation’, and that Pelagianism was an attempt to safeguard God’s justice and to preserve the integrity of human nature as created by God; modern scholarship suggests Pelagius did not take the more extreme positions later associated with his followers.",
    "Galwodd yr Esgob Ioan o Jerwsalem, cyfaill personol i Pelagius, gyngor ym mis Gorffennaf 415; dywed y diwinydd Carol Harrison i Pelagius gyflwyno ‘dewis radical wahanol i ddealltwriaeth y Gorllewin o’r person dynol, cyfrifoldeb a rhyddid dynol, moeseg a natur iachawdwriaeth’, a bod Pelagiaeth yn ymgais i ddiogelu cyfiawnder Duw a chadw cyfanrwydd y natur ddynol fel y’i crëwyd gan Dduw; awgryma ysgolheictod modern na chymerodd Pelagius y safbwyntiau mwy eithafol a gysylltwyd wedyn â’i ddilynwyr.")
ADD["pelagius"] = dict(en=[
    "## A friend in Jerusalem",
    "In Palestine Pelagius had friends as well as critics. Bishop John of Jerusalem dearly loved him and called a diocesan council in July 415, months before the synod at Diospolis, where Pelagius defended himself in Greek and the matter was left to Pope Innocent I. Pelagius held that mankind was not by nature depraved, and in Rome he had been revered for his learning and his ascetic life; after him his teaching lived on most of all in Gaul and in Britain, and in Ireland his Commentary on Saint Paul was long in use.[[cite:g28-ce-pelagius,g38-bbc-pelagius]]",
], cy=[
    "## Cyfaill yn Jerwsalem",
    "Ym Mhalesteina roedd gan Pelagius gyfeillion yn ogystal â beirniaid. Roedd yr Esgob Ioan o Jerwsalem yn ei garu’n fawr a galwodd gyngor esgobaethol ym mis Gorffennaf 415, fisoedd cyn y synod yn Diospolis, lle amddiffynnodd Pelagius ei hun mewn Groeg a gadawyd y mater i’r Pab Innocent I. Daliai Pelagius nad oedd dynolryw yn llygredig o’i natur, ac yn Rhufain fe’i parchwyd am ei ddysg a’i fuchedd lem; ar ei ôl bu ei ddysgeidiaeth fyw yn bennaf yng Ngâl ac ym Mhrydain, ac yn Iwerddon bu ei Esboniad ar Sant Paul mewn bri am amser maith.[[cite:g28-ce-pelagius,g38-bbc-pelagius]]",
])

# ---------------------------------------------------------------- Coel Hen
CITES["pxr-coel"] = wp("Coel Hen", "Coel_Hen",
    "The Prosopography of the Later Roman Empire says his name seems likely to have been Latin in origin, Coel(ius) or perhaps Coel(estius); some of the Harleian genealogies give Godebog as the name of Coel’s father; Geoffrey of Monmouth wrote the name as both Coel and Coillus; as a forefather of kings he compares with Dyfnwal Hen, who likewise founded royal lines in the Old North; in Colchester a public conduit in the High Street was named King Coel’s Pump, and the remains of the Temple of Claudius under Colchester Castle were called King Coel’s Palace.",
    "Dywed Prosopography of the Later Roman Empire ei bod yn debygol fod ei enw o darddiad Lladin, Coel(ius) neu efallai Coel(estius); mae rhai o’r achau Harleiaidd yn rhoi Godebog yn enw ar dad Coel; ysgrifennodd Sieffre o Fynwy yr enw fel Coel a Coillus; fel cyndad brenhinoedd mae’n debyg i Ddyfnwal Hen, a sefydlodd linachau brenhinol yn yr Hen Ogledd yn yr un modd; yng Ngholchester enwyd pistyll cyhoeddus yn y Stryd Fawr yn King Coel’s Pump, a gelwid olion Teml Claudius o dan Gastell Colchester yn King Coel’s Palace.")
ADD["coel-hen"] = dict(en=[
    "## Godebog, the protector",
    "The three earliest versions of his pedigree have Coel Hen ap Godebog, making Godebog his father, while later ones make Godebog his own byname. Ifor Williams showed that Godebog, earlier Guotepauc, is a British epithet, which Idris Foster translated as shelterer, protector, defender, and the Gododdin speaks of men who defended their land against the sons of Godebawc.[[cite:g62-wcd-coel]]",
    "His name stayed on the land of the North: he seems to have given it to Kyle in Ayrshire, and local tradition points to a mound at Coilsfield, in Tarbolton parish, as his tomb, with Coylton the next parish. Later writers joined him to another Coel, the king of Colchester, and Old King Cole of the nursery rhyme has been linked with that Coel of Colchester.[[cite:g62-wcd-coel]]",
], cy=[
    "## Godebog, yr amddiffynnydd",
    "Mae gan y tri fersiwn cynharaf o’i ach Coel Hen ap Godebog, gan wneud Godebog yn dad iddo, tra bo’r rhai diweddarach yn gwneud Godebog yn llysenw iddo ef ei hun. Dangosodd Ifor Williams mai epithet Brythoneg yw Godebog, Guotepauc gynt, a gyfieithodd Idris Foster yn gysgodwr, nodded, amddiffynnydd, ac mae’r Gododdin yn sôn am wŷr a amddiffynnodd eu tir rhag meibion Godebawc.[[cite:g62-wcd-coel]]",
    "Arhosodd ei enw ar dir y Gogledd: mae’n debyg mai ef a roddodd ei enw i Kyle yn Ayrshire, ac mae traddodiad lleol yn dangos twmpath yn Coilsfield, ym mhlwyf Tarbolton, fel ei fedd, a Coylton yw’r plwyf nesaf. Unodd awduron diweddarach ef â Choel arall, brenin Colchester, a chysylltwyd Old King Cole yr hwiangerdd â’r Coel hwnnw o Colchester.[[cite:g62-wcd-coel]]",
])

# ---------------------------------------------------------------- Elen Luyddog
CITES["pxr-elen"] = wp("Saint Elen", "Saint_Elen",
    "Elen is patron of Llanelan in west Gower and of the church at Penisa’r-waun near Caernarfon; her feast day is 22 May; there are over twenty holy wells in Britain dedicated to a ‘Saint Helen’, often taken as honouring Helena; she is often confused with Helena of Constantinople, mother of Constantine, who lived about sixty years earlier, and so is sometimes called Saint Helen of Caernarfon; she is held to be patron of the builders of roads and protectress of travellers, and the roads Sarn Helen and Llwybr Elen bear her name; Sulpicius Severus and Gregory of Tours record that Maximus and his wife met Martin of Tours in Gaul.",
    "Elen yw nawddsant Llanelan yng ngorllewin Gŵyr ac eglwys Penisa’r-waun ger Caernarfon; ei gŵyl yw 22 Mai; mae dros ugain o ffynhonnau sanctaidd ym Mhrydain wedi’u cysegru i ‘Sant Helen’, a gymerir yn aml i anrhydeddu Helena; fe’i drysir yn aml â Helena o Gaergystennin, mam Cystennin, a fu fyw tua thrigain mlynedd ynghynt, ac felly fe’i gelwir weithiau yn Elen o Gaernarfon; ystyrir hi’n nawddsant adeiladwyr ffyrdd ac amddiffynnydd teithwyr, ac mae’r ffyrdd Sarn Helen a Llwybr Elen yn dwyn ei henw; mae Sulpicius Severus a Gregory o Tours yn cofnodi i Facsen a’i wraig gyfarfod â Martin o Tours yng Ngâl.")
ADD["elen-luyddog"] = dict(en=[
    "## Saint of the roads",
    "Wales keeps her as a saint as well as an empress. After her husband’s death in 388 she seems to have gone back to Arfon, where she was honoured as a saint: there was a Capel Elen and a Ffynnon Elen at Caernarfon, and Roman roads and old mountain tracks in Wales are still called Sarn Elen, Ffordd Elen or Llwybr Elen. Sulpicius Severus tells how the empress of Maximus, whom he does not name, hung upon the words of Saint Martin of Tours by day and by night.[[cite:g62-wcd-elen]]",
    "Her story has often been tangled with that of Helena, mother of the emperor Constantine, for Henry of Huntingdon first made Helena the daughter of a Coel, king of Colchester, and Geoffrey of Monmouth followed him. The Welsh tradition remembers Elen’s own children: Bonedd y Saint makes her the mother of Saint Peblig by Macsen, and the tract of the Twenty-four Mightiest Kings gives them three sons, Peblig, Custennin and Owain Finddu.[[cite:g62-wcd-coel,g62-wcd-elen]]",
], cy=[
    "## Santes y ffyrdd",
    "Mae Cymru’n ei chadw’n santes yn ogystal ag ymerodres. Wedi marw ei gŵr yn 388 mae’n debyg iddi fynd yn ôl i Arfon, lle’i hanrhydeddwyd yn santes: roedd Capel Elen a Ffynnon Elen yng Nghaernarfon, a gelwir ffyrdd Rhufeinig a hen lwybrau mynydd yng Nghymru o hyd yn Sarn Elen, Ffordd Elen neu Lwybr Elen. Mae Sulpicius Severus yn adrodd sut y gwrandawai ymerodres Macsen, nas enwir ganddo, ar eiriau Sant Martin o Tours ddydd a nos.[[cite:g62-wcd-elen]]",
    "Clymwyd ei hanes yn aml wrth hanes Helena, mam yr ymerawdwr Cystennin, oherwydd Henry o Huntingdon a wnaeth Helena gyntaf yn ferch i ryw Goel, brenin Colchester, a dilynodd Sieffre o Fynwy ef. Mae’r traddodiad Cymreig yn cofio plant Elen ei hun: mae Bonedd y Saint yn ei gwneud yn fam i Sant Peblig gan Facsen, ac mae traethawd y Pedwar Brenin ar Hugain Cadarnaf yn rhoi iddynt dri mab, Peblig, Custennin ac Owain Finddu.[[cite:g62-wcd-coel,g62-wcd-elen]]",
])
