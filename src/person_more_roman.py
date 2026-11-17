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
    "Tacitus gives the opening of the speech as well. Had his good fortune been matched by moderation, Caratacus said, he would have come to Rome as a friend and not as a captive, and the emperor would not have scorned a treaty with a man of famous ancestors who ruled many peoples.[[cite:pxr-cara]]",
    "## Caer Caradog",
    "His name is on the hills of the borderland. Two hill forts in Shropshire are called Caer Caradoc: one near Clun, above the village of Chapel Lawn, and another on the high hill near Church Stretton, sixteen miles to the north-east. In Wales the hill fort of Caer Caradog near Cerrigydrudion has also been put forward as the place of his last stand.[[cite:pxr-cara,pxr-cara-cy]]",
], cy=[
    "## Yn gyfaill, nid yn garcharor",
    "Mae Tacitus yn rhoi dechrau’r araith hefyd. Pe bai ei ffawd dda wedi’i pharu â chymedroldeb, meddai Caradog, byddai wedi dod i Rufain yn gyfaill ac nid yn garcharor, ac ni fyddai’r ymerawdwr wedi diystyru cytundeb â gŵr o hynafiaid enwog a lywodraethai lawer o bobloedd.[[cite:pxr-cara]]",
    "## Caer Caradog",
    "Mae ei enw ar fryniau’r gororau. Gelwir dwy fryngaer yn swydd Amwythig yn Gaer Caradog: un ger Colunwy, uwchben pentref Chapel Lawn, ac un arall ar y bryn uchel ger Church Stretton, un filltir ar bymtheg i’r gogledd-ddwyrain. Yng Nghymru cynigiwyd bryngaer Caer Caradog ger Cerrigydrudion hefyd fel man ei frwydr olaf.[[cite:pxr-cara,pxr-cara-cy]]",
])

# ---------------------------------------------------------------- Buddug
CITES["pxr-boud"] = wp("Boudica", "Boudica",
    "Tacitus wrote some years after the rising, but his father-in-law Agricola was an eyewitness, serving in Britain as a tribune under Suetonius Paulinus; the Iceni made some of the earliest known British coins, and had risen against Rome before, in 47, when the governor Ostorius Scapula planned to disarm the peoples under Roman control; Kenneth Jackson concluded that the name Boudica, from later Welsh Buddug and Irish Buaidheach, comes from a word for victory.",
    "Ysgrifennodd Tacitus rai blynyddoedd wedi’r gwrthryfel, ond roedd ei dad-yng-nghyfraith Agricola yn llygad-dyst, yn gwasanaethu ym Mhrydain fel tribwn dan Suetonius Paulinus; gwnaeth yr Iceni rai o’r darnau arian Prydeinig cynharaf sy’n hysbys, ac roeddent wedi codi yn erbyn Rhufain o’r blaen, yn 47, pan fwriadai’r llywodraethwr Ostorius Scapula ddiarfogi’r bobloedd dan reolaeth Rhufain; daeth Kenneth Jackson i’r casgliad fod yr enw Boudica, o’r Gymraeg ddiweddarach Buddug a’r Wyddeleg Buaidheach, yn dod o air am fuddugoliaeth.")
CITES["pxr-boud-cy"] = cyw("Buddug (Boudica)",
    "There is an especially interesting chapter on her in Drych y Prif Oesoedd (1716 and 1740), the popular and influential history by Theophilus Evans; in 1912 the industrialist and politician D. A. Thomas agreed to pay for a series of statues for the Marble Hall of the new City Hall in Cardiff; the Welsh were given the choice in a competition, and James Havard Thomas helped choose the people and sculptors; the scheme was unveiled by David Lloyd George in October 1916.",
    "Ceir pennod arbennig o ddiddorol amdani yn ‘Drych y Prif Oesoedd’ (1716 a 1740), llyfr hanes poblogaidd a dylanwadol Theophilus Evans; yn 1912 cytunodd y diwydiannwr a’r gwleidydd D. A. Thomas i ariannu cyfres o gerfluniau ar gyfer y Neuadd Farmor yn adeilad newydd Neuadd y Ddinas, Caerdydd; rhoddwyd y dewis i’r Cymry mewn cystadleuaeth, a bu James Havard Thomas yn cynorthwyo i ddewis y bobl a’r cerflunwyr; dadorchuddiwyd y cynllun gan David Lloyd George ym mis Hydref 1916.")
ADD["buddug"] = dict(en=[
    "## A people who had risen before",
    "The Iceni made some of the earliest coins struck in Britain, and they had stood up to Rome once already, in AD 47, when the governor Ostorius Scapula tried to disarm the peoples under his rule. The story of the great rising comes down to us through Tacitus, whose father-in-law Agricola was there to see it, serving as a tribune under Suetonius Paulinus.[[cite:pxr-boud]]",
    "## Victory in two languages",
    "The scholar Kenneth Jackson traced her name through its later forms, Buddug in Welsh and Buaidheach in Irish, to an old word for victory.[[cite:pxr-boud]]",
    "## Chosen by the people of Wales",
    "In the eighteenth century Theophilus Evans gave her a memorable chapter of Drych y Prif Oesoedd, the popular and influential history of the early Britons. The statues in Cardiff City Hall were paid for by D. A. Thomas from 1912, and the people of Wales were asked to choose the heroes in a public competition. Buddug was among those chosen, and David Lloyd George unveiled the statues in October 1916.[[cite:pxr-boud-cy]]",
], cy=[
    "## Pobl a gododd o’r blaen",
    "Gwnaeth yr Iceni rai o’r darnau arian cynharaf a drawyd ym Mhrydain, ac roeddent wedi sefyll yn erbyn Rhufain unwaith eisoes, yn 47 OC, pan geisiodd y llywodraethwr Ostorius Scapula ddiarfogi’r bobloedd dan ei reolaeth. Daw hanes y gwrthryfel mawr i lawr i ni drwy Tacitus, yr oedd ei dad-yng-nghyfraith Agricola yno i’w weld, yn gwasanaethu fel tribwn dan Suetonius Paulinus.[[cite:pxr-boud]]",
    "## Buddugoliaeth mewn dwy iaith",
    "Olrheiniodd yr ysgolhaig Kenneth Jackson ei henw drwy ei ffurfiau diweddarach, Buddug yn Gymraeg a Buaidheach yn Wyddeleg, at hen air am fuddugoliaeth.[[cite:pxr-boud]]",
    "## Wedi’i dewis gan bobl Cymru",
    "Yn y ddeunawfed ganrif rhoddodd Theophilus Evans bennod gofiadwy iddi yn Drych y Prif Oesoedd, hanes poblogaidd a dylanwadol y Brythoniaid cynnar. Talwyd am gerfluniau Neuadd y Ddinas Caerdydd gan D. A. Thomas o 1912, a gofynnwyd i bobl Cymru ddewis yr arwyr mewn cystadleuaeth gyhoeddus. Roedd Buddug ymhlith y rhai a ddewiswyd, a dadorchuddiodd David Lloyd George y cerfluniau ym mis Hydref 1916.[[cite:pxr-boud-cy]]",
])

# ---------------------------------------------------------------- Julius and Aaron
CITES["pxr-jul"] = wp("Julius and Aaron", "Julius_and_Aaron",
    "Jeremy K. Knight believed Gildas’ information on Julius and Aaron should be taken seriously, for he was ‘a muddled, but honest, witness’; the record of about 1113 tells how the Norman landowner Robert of Chandos gave land including the church of Julius and Aaron to Bec; both churches are named again in confirmations of Goldcliff’s endowment of about 1154–58 and of 1204 by Hubert Walter, Archbishop of Canterbury; a lease of 1728 lists fields including Cae’r Fynwent, the field of the graveyard; the site is now a sloping field beside houses called Mount St Alban.",
    "Credai Jeremy K. Knight y dylid cymryd gwybodaeth Gildas am Julius ac Aaron o ddifrif, oherwydd ei fod yn ‘dyst dryslyd, ond gonest’; mae cofnod o tua 1113 yn dweud sut y rhoddodd y tirfeddiannwr Normanaidd Robert de Chandos dir yn cynnwys eglwys Julius ac Aaron i Bec; enwir y ddwy eglwys eto mewn cadarnhadau o waddol Goldcliff tua 1154–58 ac yn 1204 gan Hubert Walter, Archesgob Caergaint; mae prydles o 1728 yn rhestru caeau gan gynnwys Cae’r Fynwent; mae’r safle bellach yn gae ar lethr ger tai o’r enw Mount St Alban.")
ADD["julius-and-aaron"] = dict(en=[
    "## An honest witness",
    "Jeremy K. Knight thought that Gildas should be taken seriously on Julius and Aaron, calling him ‘a muddled, but honest, witness’ to what he had been told. It was the Norman lord Robert of Chandos who gave their church to Bec, and the gift was confirmed again in about 1154 and in 1204, by Hubert Walter, Archbishop of Canterbury. A lease of 1728 still named one of the fields there Cae’r Fynwent, the field of the graveyard. The place is now a sloping field beside the houses of Mount St Alban.[[cite:pxr-jul]]",
], cy=[
    "## Tyst gonest",
    "Credai Jeremy K. Knight y dylid cymryd Gildas o ddifrif am Julius ac Aaron, gan ei alw’n ‘dyst dryslyd, ond gonest’ i’r hyn a ddywedwyd wrtho. Yr arglwydd Normanaidd Robert de Chandos a roddodd eu heglwys i Bec, a chadarnhawyd y rhodd eto tua 1154 ac yn 1204, gan Hubert Walter, Archesgob Caergaint. Roedd prydles o 1728 yn dal i enwi un o’r caeau yno yn Gae’r Fynwent. Mae’r lle bellach yn gae ar lethr ger tai Mount St Alban.[[cite:pxr-jul]]",
])

# ---------------------------------------------------------------- Cynan Meiriadog
CITES["pxr-conan"] = wp("Conan Meriadoc", "Conan_Meriadoc",
    "In The Dream, Conan and his brother Afaon (Adeon son of Eudaf in Guest’s translation) at once become Maxen’s loyal companions and later help him win back Rome; Conan appears in the prologue of the Latin Life of Saint Goeznovius; in the Cornish miracle play Beunans Meriasek Conan is a kinsman of Saint Meriasek; in the fifteenth century the Bretons used the Conan story, as told in the Life of Saint Meriadoc, to claim precedence for the Breton nobility over the kings of France, and its political weight declined after the union of Brittany and France in 1532; from the mid-eighteenth century Breton historians tried to establish his historical existence.",
    "Yn y Breuddwyd mae Cynan a’i frawd Adeon (Afaon) yn troi’n gymdeithion ffyddlon i Facsen ar unwaith ac yn ei helpu i adennill Rhufain yn ddiweddarach; mae Cynan yn ymddangos yn rhagair Buchedd Ladin Sant Goeznovius; yn y ddrama firagl Gernyweg Beunans Meriasek mae Cynan yn perthyn i Sant Meriasek; yn y bymthegfed ganrif defnyddiodd y Llydawiaid stori Cynan, fel y’i hadroddir ym Muchedd Sant Meriadoc, i hawlio blaenoriaeth i uchelwyr Llydaw dros frenhinoedd Ffrainc, a gwanhaodd ei phwysau gwleidyddol wedi uno Llydaw a Ffrainc yn 1532; o ganol y ddeunawfed ganrif ceisiodd haneswyr Llydaw sefydlu ei fodolaeth hanesyddol.")
ADD["cynan-meiriadog"] = dict(en=[
    "## Brothers in arms",
    "In the Dream, Cynan does not go alone. He and his brother Adeon become Macsen’s loyal companions at once, and fight beside him until Rome is his again.[[cite:pxr-conan]]",
    "## Pride of a nation",
    "Cynan’s name was carried far beyond the Dream. He is named in the opening of the Latin Life of Saint Goeznovius, and in the Cornish play Beunans Meriasek he is a kinsman of the saint. In the fifteenth century the Bretons used his story to claim that their nobility stood above the kings of France themselves, and it kept that weight until Brittany was joined to France in 1532. From the eighteenth century the historians of Brittany set out to prove that their first king had truly lived.[[cite:pxr-conan]]",
], cy=[
    "## Brodyr mewn arfau",
    "Yn y Breuddwyd, nid yw Cynan yn mynd ar ei ben ei hun. Mae ef a’i frawd Adeon yn troi’n gymdeithion ffyddlon i Facsen ar unwaith, ac yn ymladd wrth ei ochr nes bod Rhufain yn eiddo iddo eto.[[cite:pxr-conan]]",
    "## Balchder cenedl",
    "Cludwyd enw Cynan ymhell y tu hwnt i’r Breuddwyd. Fe’i henwir yn nechrau Buchedd Ladin Sant Goeznovius, ac yn y ddrama Gernyweg Beunans Meriasek mae’n perthyn i’r sant. Yn y bymthegfed ganrif defnyddiodd y Llydawiaid ei hanes i hawlio bod eu huchelwyr yn uwch na brenhinoedd Ffrainc eu hunain, a chadwodd y pwysau hwnnw nes uno Llydaw â Ffrainc yn 1532. O’r ddeunawfed ganrif aeth haneswyr Llydaw ati i brofi bod eu brenin cyntaf wedi byw go iawn.[[cite:pxr-conan]]",
])

# ---------------------------------------------------------------- Pelagius
CITES["pxr-pel"] = wp("Pelagius", "Pelagius",
    "Bishop John of Jerusalem, a personal friend of Pelagius, called a council in July 415; the theologian Carol Harrison says Pelagius presented ‘a radically different alternative to Western understandings of the human person, human responsibility and freedom, ethics and the nature of salvation’, and that Pelagianism was an attempt to safeguard God’s justice and to preserve the integrity of human nature as created by God; modern scholarship suggests Pelagius did not take the more extreme positions later associated with his followers.",
    "Galwodd yr Esgob Ioan o Jerwsalem, cyfaill personol i Pelagius, gyngor ym mis Gorffennaf 415; dywed y diwinydd Carol Harrison i Pelagius gyflwyno ‘dewis radical wahanol i ddealltwriaeth y Gorllewin o’r person dynol, cyfrifoldeb a rhyddid dynol, moeseg a natur iachawdwriaeth’, a bod Pelagiaeth yn ymgais i ddiogelu cyfiawnder Duw a chadw cyfanrwydd y natur ddynol fel y’i crëwyd gan Dduw; awgryma ysgolheictod modern na chymerodd Pelagius y safbwyntiau mwy eithafol a gysylltwyd wedyn â’i ddilynwyr.")
ADD["pelagius"] = dict(en=[
    "## A friend in Jerusalem",
    "In Palestine Pelagius had friends as well as critics. Bishop John of Jerusalem, a personal friend, called a council to hear him in July 415, months before the synod at Diospolis. Modern scholars think he never held the harsher views that were later laid at his door by others. The theologian Carol Harrison wrote that he offered ‘a radically different alternative to Western understandings of the human person, human responsibility and freedom’, an attempt to defend the justice of God and the goodness of human nature as God made it.[[cite:pxr-pel]]",
], cy=[
    "## Cyfaill yn Jerwsalem",
    "Ym Mhalesteina roedd gan Pelagius gyfeillion yn ogystal â beirniaid. Galwodd yr Esgob Ioan o Jerwsalem, cyfaill personol, gyngor i’w glywed ym mis Gorffennaf 415, fisoedd cyn y synod yn Diospolis. Cred ysgolheigion modern na ddaliodd erioed y safbwyntiau llymach a osodwyd wrth ei ddrws wedyn gan eraill. Ysgrifennodd y diwinydd Carol Harrison iddo gynnig ‘dewis radical wahanol i ddealltwriaeth y Gorllewin o’r person dynol, cyfrifoldeb a rhyddid dynol’, ymgais i amddiffyn cyfiawnder Duw a daioni’r natur ddynol fel y’i gwnaeth Duw.[[cite:pxr-pel]]",
])

# ---------------------------------------------------------------- Coel Hen
CITES["pxr-coel"] = wp("Coel Hen", "Coel_Hen",
    "The Prosopography of the Later Roman Empire says his name seems likely to have been Latin in origin, Coel(ius) or perhaps Coel(estius); some of the Harleian genealogies give Godebog as the name of Coel’s father; Geoffrey of Monmouth wrote the name as both Coel and Coillus; as a forefather of kings he compares with Dyfnwal Hen, who likewise founded royal lines in the Old North; in Colchester a public conduit in the High Street was named King Coel’s Pump, and the remains of the Temple of Claudius under Colchester Castle were called King Coel’s Palace.",
    "Dywed Prosopography of the Later Roman Empire ei bod yn debygol fod ei enw o darddiad Lladin, Coel(ius) neu efallai Coel(estius); mae rhai o’r achau Harleiaidd yn rhoi Godebog yn enw ar dad Coel; ysgrifennodd Sieffre o Fynwy yr enw fel Coel a Coillus; fel cyndad brenhinoedd mae’n debyg i Ddyfnwal Hen, a sefydlodd linachau brenhinol yn yr Hen Ogledd yn yr un modd; yng Ngholchester enwyd pistyll cyhoeddus yn y Stryd Fawr yn King Coel’s Pump, a gelwid olion Teml Claudius o dan Gastell Colchester yn King Coel’s Palace.")
ADD["coel-hen"] = dict(en=[
    "## Coelius of the north",
    "The great reference work on the people of the late empire suggests that his name may be Latin in origin, Coelius or perhaps Coelestius, the name of a Roman officer carried on in British speech. Some of the Harleian pedigrees make Godebog the name of his father rather than his own, and Geoffrey of Monmouth wrote it both as Coel and as Coillus. As a forefather of the kings of the north, he is matched by Dyfnwal Hen.[[cite:pxr-coel]]",
    "In Colchester his name was given to more than the Roman gate: a public pump in the High Street was called King Coel’s Pump, and the ruins of the Temple of Claudius beneath the Norman castle were known as King Coel’s Palace.[[cite:pxr-coel]]",
], cy=[
    "## Coelius y gogledd",
    "Mae’r gwaith cyfeirio mawr ar bobl yr ymerodraeth ddiweddar yn awgrymu y gall ei enw fod o darddiad Lladin, Coelius neu efallai Coelestius, enw swyddog Rhufeinig a gariwyd ymlaen yn iaith y Brythoniaid. Mae rhai o’r achau Harleiaidd yn gwneud Godebog yn enw ar ei dad yn hytrach nag arno ef ei hun, ac ysgrifennodd Sieffre o Fynwy ef fel Coel ac fel Coillus. Fel cyndad brenhinoedd y gogledd, mae Dyfnwal Hen yn debyg iddo.[[cite:pxr-coel]]",
    "Yng Ngholchester rhoddwyd ei enw ar fwy na’r porth Rhufeinig: gelwid pistyll cyhoeddus yn y Stryd Fawr yn King Coel’s Pump, ac adwaenid adfeilion Teml Claudius o dan y castell Normanaidd fel King Coel’s Palace.[[cite:pxr-coel]]",
])

# ---------------------------------------------------------------- Elen Luyddog
CITES["pxr-elen"] = wp("Saint Elen", "Saint_Elen",
    "Elen is patron of Llanelan in west Gower and of the church at Penisa’r-waun near Caernarfon; her feast day is 22 May; there are over twenty holy wells in Britain dedicated to a ‘Saint Helen’, often taken as honouring Helena; she is often confused with Helena of Constantinople, mother of Constantine, who lived about sixty years earlier, and so is sometimes called Saint Helen of Caernarfon; she is held to be patron of the builders of roads and protectress of travellers, and the roads Sarn Helen and Llwybr Elen bear her name; Sulpicius Severus and Gregory of Tours record that Maximus and his wife met Martin of Tours in Gaul.",
    "Elen yw nawddsant Llanelan yng ngorllewin Gŵyr ac eglwys Penisa’r-waun ger Caernarfon; ei gŵyl yw 22 Mai; mae dros ugain o ffynhonnau sanctaidd ym Mhrydain wedi’u cysegru i ‘Sant Helen’, a gymerir yn aml i anrhydeddu Helena; fe’i drysir yn aml â Helena o Gaergystennin, mam Cystennin, a fu fyw tua thrigain mlynedd ynghynt, ac felly fe’i gelwir weithiau yn Elen o Gaernarfon; ystyrir hi’n nawddsant adeiladwyr ffyrdd ac amddiffynnydd teithwyr, ac mae’r ffyrdd Sarn Helen a Llwybr Elen yn dwyn ei henw; mae Sulpicius Severus a Gregory o Tours yn cofnodi i Facsen a’i wraig gyfarfod â Martin o Tours yng Ngâl.")
ADD["elen-luyddog"] = dict(en=[
    "## Saint of the roads",
    "Wales keeps her as a saint as well as an empress. Her feast is kept on 22 May, and she is patron of the church of Llanelan in west Gower and of the church at Penisa’r-waun near Caernarfon. As the lady who made the roads, she became the patron of road-builders and the guardian of travellers, and her name is on Llwybr Elen as well as Sarn Helen.[[cite:pxr-elen]]",
    "She is often confused with Helena, mother of the emperor Constantine, who lived some sixty years before her, and so she is sometimes called Saint Elen of Caernarfon to tell the two apart. More than twenty holy wells in Britain are dedicated to a Saint Helen.[[cite:pxr-elen]]",
], cy=[
    "## Santes y ffyrdd",
    "Mae Cymru yn ei chadw’n santes yn ogystal ag yn ymerodres. Cedwir ei gŵyl ar 22 Mai, a hi yw nawddsant eglwys Llanelan yng ngorllewin Gŵyr ac eglwys Penisa’r-waun ger Caernarfon. Fel yr arglwyddes a wnaeth y ffyrdd, daeth yn nawddsant adeiladwyr ffyrdd ac yn warchodwraig teithwyr, ac mae ei henw ar Lwybr Elen yn ogystal â Sarn Helen.[[cite:pxr-elen]]",
    "Fe’i drysir yn aml â Helena, mam yr ymerawdwr Cystennin, a fu fyw tua thrigain mlynedd o’i blaen, ac felly fe’i gelwir weithiau yn Santes Elen o Gaernarfon i wahaniaethu rhwng y ddwy. Mae mwy nag ugain o ffynhonnau sanctaidd ym Mhrydain wedi’u cysegru i Sant Helen.[[cite:pxr-elen]]",
])
