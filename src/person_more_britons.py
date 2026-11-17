"""More for the Britons person pages (3-minute pages, Ifan, 17 November 2026). Loaded by src/person_long.py."""
from person_long_common import wp, src

CITES = {}
ADD = {}


def cyw(title, note_en, note_cy):
    """A chip for a Welsh Wikipedia article."""
    return src("Wicipedia", "Wicipedia", title, "Welsh Wikipedia", "Wicipedia Cymraeg", note_en, note_cy,
               url="https://cy.wikipedia.org/wiki/" + title.replace(" ", "_"), lang="cy")


def guest(tale, page, note_en, note_cy):
    """A chip for Lady Charlotte Guest's English translation of a tale, on maryjones.us."""
    return src("Guest’s Mabinogion", "Mabinogion Guest", tale, "Lady Charlotte Guest (translator), on maryjones.us",
               "Y Fonesig Charlotte Guest (cyfieithydd), ar maryjones.us", note_en, note_cy,
               url="https://maryjones.us/ctexts/" + page)


# ---------------------------------------------------------------- Caswallon
CITES["pxb-cas"] = wp("Cassivellaunus", "Cassivellaunus",
    "Cassivellaunus had brought down the king of the Trinovantes, whose son Mandubracius fled to Caesar in Gaul; the only ford of the Thames was defended with sharp stakes; five peoples, the Cenimagni, Segontiaci, Ancalites, Bibroci and Cassi, gave in to Caesar and showed him the stronghold; the terms were arranged through Commius, Caesar’s ally from Gaul; in the Third Branch Pryderi and Manawydan go to do homage to Caswallawn; Triad 38 names his horse Meinlas, one of the Three Bestowed Horses; Triad 35 says he left Britain with 21,000 men in pursuit of Caesar and never came back; Cynddelw Brydydd Mawr knew a version of the story of Fflur; Rachel Bromwich thought the Triads point to a lost tale of Caswallawn.",
    "Roedd Cassivellaunus wedi trechu brenin y Trinovantes, a ffodd ei fab Mandubracius at Gesar yng Ngâl; amddiffynnwyd yr unig ryd ar afon Tafwys â pholion miniog; ildiodd pump o bobloedd, y Cenimagni, y Segontiaci, yr Ancalites, y Bibroci a’r Cassi, i Gesar a dangos y gaer iddo; trefnwyd yr amodau drwy Commius, cynghreiriad Cesar o Âl; yn y Drydedd Gainc mae Pryderi a Manawydan yn mynd i wneud gwrogaeth i Gaswallawn; mae Triawd 38 yn enwi ei farch Meinlas, un o’r Tri Rhoddfarch; dywed Triawd 35 iddo adael Prydain gydag 21,000 o wŷr i ymlid Cesar ac na ddaethant yn ôl; roedd Cynddelw Brydydd Mawr yn gwybod am fersiwn o hanes Fflur; credai Rachel Bromwich fod y Trioedd yn cyfeirio at stori goll am Gaswallawn.")
ADD["caswallon"] = dict(en=[
    "## The ford of the Thames",
    "Before Caesar came, Cassivellaunus had brought down the king of the Trinovantes, and the king’s son Mandubracius had fled to Caesar in Gaul. When the legions marched inland, the only ford of the Thames was held against them and planted with sharp stakes. It took five British peoples, the Cenimagni, Segontiaci, Ancalites, Bibroci and Cassi, going over to Caesar and showing him the way to the stronghold, before the war could be ended. Commius, Caesar’s ally from Gaul, carried the terms between them.[[cite:pxb-cas]]",
    "## Meinlas and the twenty-one thousand",
    "The Welsh remembered more than the Romans wrote down. In the Third Branch Pryderi and Manawydan go to do homage to Caswallawn as king. One of the Triads names his horse, Meinlas, the Slender Grey, among the Three Bestowed Horses of the Island of Britain, and another says that he left the island with twenty-one thousand men in pursuit of Caesar, and that they never came back. The poet Cynddelw Brydydd Mawr knew the story of Fflur in the twelfth century, and Rachel Bromwich thought these short notes in the Triads point to a whole tale of Caswallawn now lost.[[cite:pxb-cas]]",
], cy=[
    "## Rhyd afon Tafwys",
    "Cyn i Gesar ddod, roedd Cassivellaunus wedi trechu brenin y Trinovantes, ac roedd mab y brenin, Mandubracius, wedi ffoi at Gesar yng Ngâl. Pan orymdeithiodd y llengoedd tua’r tir, daliwyd unig ryd afon Tafwys yn eu herbyn a’i phlannu â pholion miniog. Bu’n rhaid i bump o bobloedd y Brythoniaid, y Cenimagni, y Segontiaci, yr Ancalites, y Bibroci a’r Cassi, droi at Gesar a dangos y ffordd i’r gaer cyn y gellid dod â’r rhyfel i ben. Commius, cynghreiriad Cesar o Âl, a gludodd yr amodau rhyngddynt.[[cite:pxb-cas]]",
    "## Meinlas a’r un mil ar hugain",
    "Cofiodd y Cymry fwy nag a ysgrifennodd y Rhufeiniaid. Yn y Drydedd Gainc mae Pryderi a Manawydan yn mynd i wneud gwrogaeth i Gaswallawn yn frenin. Mae un o’r Trioedd yn enwi ei farch, Meinlas, ymhlith Tri Rhoddfarch Ynys Prydain, a dywed un arall iddo adael yr ynys gydag un mil ar hugain o wŷr i ymlid Cesar, ac na ddaethant byth yn ôl. Roedd y bardd Cynddelw Brydydd Mawr yn gwybod hanes Fflur yn y ddeuddegfed ganrif, a chredai Rachel Bromwich fod y nodiadau byr hyn yn y Trioedd yn cyfeirio at stori gyfan am Gaswallawn sydd bellach ar goll.[[cite:pxb-cas]]",
])

# ---------------------------------------------------------------- Beli Mawr
CITES["pxb-beli"] = wp("Beli Mawr", "Beli_Mawr",
    "The Mabinogi names Penarddun as a daughter of Beli Mawr; in the Triads Beli and Dôn are the parents of Arianrhod; Afallach is among his children; the Historia Brittonum (ch. 19) names Bellinus son of Minocannus, a name that came down through Suetonius (early second century: Adminius son of Cunobelinus) and Orosius (early fifth century, where the names run together as Minocynobellinum); Rachel Bromwich held Beli too rooted in Welsh tradition to be explained by Bellinus alone; Joseph Loth showed that Manogan is found as Monocan in the Cartulary of Redon, and the name is also in a Jesus College genealogy and the ogham inscription MINNACCANNI; Henry of Huntingdon (1129) names Belinus, brother of Cassibellaunus, sons of Minocannus; in the Welsh Brut Geoffrey’s Heli became Beli again and his father Manogan.",
    "Mae’r Mabinogi yn enwi Penarddun yn ferch i Feli Mawr; yn y Trioedd Beli a Dôn yw rhieni Arianrhod; mae Afallach ymhlith ei blant; mae Historia Brittonum (pen. 19) yn enwi Bellinus fab Minocannus, enw a ddaeth i lawr drwy Suetonius (dechrau’r ail ganrif: Adminius fab Cunobelinus) ac Orosius (dechrau’r bumed ganrif, lle mae’r enwau’n rhedeg i’w gilydd fel Minocynobellinum); credai Rachel Bromwich fod Beli wedi’i wreiddio’n rhy ddwfn yn nhraddodiad Cymru i’w esbonio drwy Bellinus yn unig; dangosodd Joseph Loth fod Manogan i’w gael fel Monocan yng Nghartwlari Redon, ac mae’r enw hefyd mewn ach yng Ngholeg Iesu ac yn yr arysgrif ogam MINNACCANNI; mae Henry o Huntingdon (1129) yn enwi Belinus, brawd Cassibellaunus, yn feibion i Minocannus; yn y Brut Cymraeg daeth Heli Sieffre yn Feli eto a’i dad yn Manogan.")
ADD["beli-mawr"] = dict(en=[
    "## A wide family",
    "The old books give Beli a large family. The Mabinogi names Penarddun, mother of Bendigeidfran and Branwen, as his daughter. One of the Triads makes him and Dôn the parents of Arianrhod, so that the children of Dôn of the Fourth Branch and the sons of Beli of the tale of Lludd belong to the same great house. Afallach is counted among his children too.[[cite:pxb-beli]]",
    "## A name carried across the centuries",
    "Beli’s other name came by a long road. The Roman writer Suetonius named Adminius, son of Cunobelinus, king of the Britons. Centuries later Orosius copied it, the names running together. By the ninth century the History of the Britons had Bellinus son of Minocannus, a king in the time of Julius Caesar, and the Welsh made him Beli son of Manogan. Henry of Huntingdon, writing his History of the English in 1129, still named Belinus as the brother of Cassibellaunus.[[cite:pxb-beli]]",
    "## Rooted in Wales",
    "Rachel Bromwich held that Beli was rooted far too firmly in Wales to be explained by that chain of copying alone. Joseph Loth showed that Manogan is a real name of the Britons: it is found as Monocan in the Cartulary of Redon in Brittany, in a pedigree kept at Jesus College, and in an ogham inscription that reads MINNACCANNI. When Geoffrey of Monmouth wrote of a king called Heli, the Welsh translators of his History put the old name back: Beli, son of Manogan.[[cite:pxb-beli]]",
], cy=[
    "## Teulu eang",
    "Mae’r hen lyfrau yn rhoi teulu mawr i Feli. Mae’r Mabinogi yn enwi Penarddun, mam Bendigeidfran a Branwen, yn ferch iddo. Mae un o’r Trioedd yn ei wneud ef a Dôn yn rhieni i Arianrhod, fel bod plant Dôn yn y Bedwaredd Gainc a meibion Beli yn hanes Lludd yn perthyn i’r un tŷ mawr. Cyfrifir Afallach ymhlith ei blant hefyd.[[cite:pxb-beli]]",
    "## Enw a gludwyd ar draws y canrifoedd",
    "Daeth enw arall Beli ar hyd ffordd hir. Enwodd yr awdur Rhufeinig Suetonius Adminius, mab Cunobelinus, brenin y Brythoniaid. Ganrifoedd yn ddiweddarach copïodd Orosius ef, a’r enwau’n rhedeg i’w gilydd. Erbyn y nawfed ganrif roedd gan Hanes y Brythoniaid Bellinus fab Minocannus, brenin yng nghyfnod Iŵl Cesar, a gwnaeth y Cymry ef yn Feli fab Manogan. Roedd Henry o Huntingdon, wrth ysgrifennu ei Hanes y Saeson yn 1129, yn dal i enwi Belinus yn frawd i Cassibellaunus.[[cite:pxb-beli]]",
    "## Wedi’i wreiddio yng Nghymru",
    "Credai Rachel Bromwich fod Beli wedi’i wreiddio’n llawer rhy gadarn yng Nghymru i’w esbonio drwy’r gadwyn gopïo honno yn unig. Dangosodd Joseph Loth fod Manogan yn enw go iawn ymhlith y Brythoniaid: mae i’w gael fel Monocan yng Nghartwlari Redon yn Llydaw, mewn ach a gedwir yng Ngholeg Iesu, ac mewn arysgrif ogam sy’n darllen MINNACCANNI. Pan ysgrifennodd Sieffre o Fynwy am frenin o’r enw Heli, rhoddodd cyfieithwyr Cymraeg ei Hanes yr hen enw yn ôl: Beli, fab Manogan.[[cite:pxb-beli]]",
])

# ---------------------------------------------------------------- Lludd
CITES["pxb-lludd"] = wp("Lludd Llaw Eraint", "Lludd_Llaw_Eraint",
    "Lludd Llaw Ereint, Lludd of the Silver Hand; as Nudd Llaw Ereint, the earlier form of the name, he is the father of Gwyn ap Nudd, and John Rhys and Joseph Vendryes suggested Nudd became Lludd through alliteration; the dragons fought first in the form of terrible beasts, then in the air as dragons, and fell exhausted into the pit in the form of pigs; the giant wore heavy armour and carried a hamper, and music and drowsy sounds lulled the court to sleep before he took the food.",
    "Lludd Llaw Ereint, Lludd y Llaw Arian; fel Nudd Llaw Ereint, y ffurf gynharach ar yr enw, ef yw tad Gwyn ap Nudd, ac awgrymodd John Rhys a Joseph Vendryes i Nudd droi’n Lludd drwy gyflythreniad; ymladdodd y dreigiau yn gyntaf ar ffurf bwystfilod ofnadwy, yna yn yr awyr fel dreigiau, a syrthio’n lluddedig i’r pydew ar ffurf moch; gwisgai’r cawr arfwisg drom a chariai gawell, a suai cerddoriaeth a synau cysglyd y llys cyn iddo gymryd y bwyd.")
ADD["lludd"] = dict(en=[
    "## Lludd of the Silver Hand",
    "His full name is Lludd Llaw Ereint, Lludd of the Silver Hand. An older form of it was Nudd Llaw Ereint, and under that name he is the father of Gwyn ap Nudd. John Rhys and Joseph Vendryes both thought that Nudd became Lludd through the pull of alliteration, the sound of Llaw drawing the name after it.[[cite:pxb-lludd]]",
    "The tale tells the fight of the dragons in three stages: first they fought beside the pit as terrible beasts, then in the air above it as dragons, and at last, worn out, they fell into it in the shape of two pigs. The giant came in heavy armour with a great hamper on his arm, and music and drowsy sounds sent the whole court to sleep before he filled it.[[cite:pxb-lludd]]",
], cy=[
    "## Lludd Llaw Ereint",
    "Ei enw llawn yw Lludd Llaw Ereint, Lludd y Llaw Arian. Ffurf hŷn arno oedd Nudd Llaw Ereint, a than yr enw hwnnw ef yw tad Gwyn ap Nudd. Credai John Rhys a Joseph Vendryes i Nudd droi’n Lludd drwy dynfa’r cyflythreniad, sŵn Llaw yn tynnu’r enw ar ei ôl.[[cite:pxb-lludd]]",
    "Mae’r stori’n adrodd ymladd y dreigiau mewn tri cham: yn gyntaf ymladdasant wrth y pydew fel bwystfilod ofnadwy, yna yn yr awyr uwch ei ben fel dreigiau, ac yn olaf, wedi blino’n lân, syrthiasant iddo ar ffurf dau fochyn. Daeth y cawr mewn arfwisg drom â chawell mawr ar ei fraich, a suodd cerddoriaeth a synau cysglyd y llys cyfan i gysgu cyn iddo ei lenwi.[[cite:pxb-lludd]]",
])

# ---------------------------------------------------------------- Llefelys
CITES["pxb-ll-tale"] = wp("Lludd and Llefelys", "Lludd_and_Llefelys",
    "The oldest surviving version of the tale is in the manuscript Llanstephan 1, written between about 1225 and 1250, set inside the Brut y Brenhinedd; early versions of the Brut are classed by whether they include it; John T. Koch suggests the first part of Llefelys’ name is Lleu, the name usually spelled Lleuelis in the Red and White Books; Sioned Davies notes the Coraniaid may stand for the Romans, and that other Triads name the three plagues as the Coraniaid, the Gwyddyl Ffichti and the Saxons; parts of the tale are like the Irish Cath Maige Tuired, where Nuada inherits Ireland and his kinsman Lugh saves the people by his wit.",
    "Mae’r fersiwn hynaf sydd wedi goroesi yn llawysgrif Llanstephan 1, a ysgrifennwyd rhwng tua 1225 a 1250, wedi’i gosod yng nghanol Brut y Brenhinedd; dosberthir fersiynau cynnar y Brut yn ôl a ydynt yn ei chynnwys; awgryma John T. Koch mai Lleu yw rhan gyntaf enw Llefelys, enw a sillefir fel arfer Lleuelis yn y Llyfr Coch a’r Llyfr Gwyn; noda Sioned Davies y gall y Coraniaid sefyll am y Rhufeiniaid, a bod Trioedd eraill yn enwi’r tair gormes fel y Coraniaid, y Gwyddyl Ffichti a’r Saeson; mae rhannau o’r stori yn debyg i’r Wyddeleg Cath Maige Tuired, lle mae Nuada yn etifeddu Iwerddon a’i berthynas Lugh yn achub y bobl drwy ei ddoethineb.")
ADD["llefelys"] = dict(en=[
    "## The oldest copy",
    "The oldest copy of the tale that survives is in the manuscript Llanstephan 1, written between about 1225 and 1250, where it sits inside the Welsh Brut. It mattered so much to that book that scholars sort the early copies of the Brut by whether they carry the story of the two brothers or not.[[cite:pxb-ll-tale]]",
    "## The name of a wise man",
    "In the Red Book and the White Book his name is usually spelled Lleuelis. John T. Koch has suggested that its first part is Lleu, the name of the hero of the Fourth Branch, so that the wise king of France shares his name with the boy of the skilful hand.[[cite:pxb-ll-tale]]",
    "## Three plagues in the Triads",
    "Sioned Davies notes that the Coraniaid may stand for the Romans, the Cesariaid, and that other Triads give the Three Oppressions of the Island of Britain as the Coraniaid, the Gwyddyl Ffichti and the Saxons. Scholars have also compared the tale with the Irish Battle of Mag Tuired, in which a king inherits a land in trouble and a clever kinsman saves the people by his wit. Both may grow from one old story told on both sides of the Irish Sea.[[cite:pxb-ll-tale]]",
], cy=[
    "## Y copi hynaf",
    "Mae’r copi hynaf o’r stori sydd wedi goroesi yn llawysgrif Llanstephan 1, a ysgrifennwyd rhwng tua 1225 a 1250, lle mae’n eistedd yng nghanol y Brut Cymraeg. Roedd mor bwysig i’r llyfr hwnnw nes bod ysgolheigion yn dosbarthu copïau cynnar y Brut yn ôl a ydynt yn cynnwys hanes y ddau frawd ai peidio.[[cite:pxb-ll-tale]]",
    "## Enw gŵr doeth",
    "Yn y Llyfr Coch a’r Llyfr Gwyn sillefir ei enw fel arfer yn Lleuelis. Awgrymodd John T. Koch mai Lleu yw ei ran gyntaf, enw arwr y Bedwaredd Gainc, fel bod brenin doeth Ffrainc yn rhannu ei enw â’r bachgen â’r llaw gyffes.[[cite:pxb-ll-tale]]",
    "## Tair gormes yn y Trioedd",
    "Noda Sioned Davies y gall y Coraniaid sefyll am y Rhufeiniaid, y Cesariaid, a bod Trioedd eraill yn rhoi Tair Gormes Ynys Prydain fel y Coraniaid, y Gwyddyl Ffichti a’r Saeson. Mae ysgolheigion hefyd wedi cymharu’r stori â Brwydr Mag Tuired yn Iwerddon, lle mae brenin yn etifeddu gwlad mewn trafferth a pherthynas clyfar yn achub y bobl drwy ei ddoethineb. Efallai fod y ddwy yn tyfu o un hen stori a adroddid ar ddwy ochr Môr Iwerddon.[[cite:pxb-ll-tale]]",
])

# ---------------------------------------------------------------- Arawn
CITES["pxb-arawn"] = wp("Arawn", "Arawn",
    "Arawn’s memory is kept in a traditional saying from a Cardiganshire tale: ‘Hir yw’r dydd a hir yw’r nos, a hir yw aros Arawn’, long is the day and long is the night, and long is the waiting of Arawn; a cleric of the Old Welsh name Araun witnessed two charters of 860 preserved in the Book of Llandaf; in the Brut y Brenhinedd Arawn son of Cynfarch is king of Scotland, made king by Uther Pendragon, at Arthur’s court at Caerleon and sending troops on his campaigns; scholars have compared the meeting of Pwyll and Arawn with Sir Gawain and the Green Knight, where the guest stays loyal to his host and is rewarded.",
    "Cedwir cof am Arawn mewn dywediad traddodiadol o stori yng Ngheredigion: ‘Hir yw’r dydd a hir yw’r nos, a hir yw aros Arawn’; tystiodd clerigwr â’r enw Hen Gymraeg Araun ddwy siarter o 860 a gadwyd yn Llyfr Llandaf; ym Mrut y Brenhinedd mae Arawn fab Cynfarch yn frenin yr Alban, a wnaed yn frenin gan Uthr Bendragon, yn llys Arthur yng Nghaerllion ac yn anfon milwyr ar ei ymgyrchoedd; mae ysgolheigion wedi cymharu cyfarfod Pwyll ac Arawn â Sir Gawain and the Green Knight, lle mae’r gwestai yn aros yn ffyddlon i’w letywr ac yn cael ei wobrwyo.")
CITES["pxb-arawn-cy"] = cyw("Arawn",
    "After his year in Annwn, Pwyll is called Pwyll Pen Annwfn, Pwyll Head of Annwn; Arawn calls himself a crowned king in his own land; he rides a dapple-grey horse in a hunting dress of grey cloth.",
    "Ar ôl ei flwyddyn yn Annwn, gelwir Pwyll yn Pwyll Pen Annwfn; mae Arawn yn ei alw ei hun yn frenin coronog yn ei wlad ei hun; mae’n marchogaeth march brychlas mewn gwisg hela o frethyn llwyd.")
ADD["arawn"] = dict(en=[
    "## Pwyll Head of Annwn",
    "Arawn calls himself a crowned king in his own land, and his friendship was an honour that Pwyll carried for the rest of his life. After the year in Annwn, the tale no longer calls Pwyll simply lord of Dyfed: he is Pwyll Pen Annwfn, Pwyll Head of Annwn.[[cite:pxb-arawn-cy]]",
    "## The waiting of Arawn",
    "His name lived on in the speech of west Wales. An old tale from Ceredigion keeps the saying ‘Hir yw’r dydd a hir yw’r nos, a hir yw aros Arawn’: long is the day and long is the night, and long is the waiting of Arawn. It was a real name too: a cleric called Araun witnessed two charters of the year 860 that are kept in the Book of Llandaf.[[cite:pxb-arawn]]",
    "## A friend of Arthur",
    "In the Welsh Brut, Arawn son of Cynfarch is king of Scotland, made king by Uthr Bendragon, a guest at Arthur’s court at Caerllion who sends his men to fight in Arthur’s wars. Scholars have also seen the meeting of Pwyll and Arawn behind the English poem Sir Gawain and the Green Knight, where a guest stays true to his host and is rewarded for it.[[cite:pxb-arawn]]",
], cy=[
    "## Pwyll Pen Annwfn",
    "Mae Arawn yn ei alw ei hun yn frenin coronog yn ei wlad ei hun, ac roedd ei gyfeillgarwch yn anrhydedd a gariodd Pwyll am weddill ei oes. Ar ôl y flwyddyn yn Annwn, nid yw’r stori’n galw Pwyll yn bendefig Dyfed yn unig mwyach: ef yw Pwyll Pen Annwfn.[[cite:pxb-arawn-cy]]",
    "## Aros Arawn",
    "Bu ei enw fyw yn iaith gorllewin Cymru. Mae hen stori o Geredigion yn cadw’r dywediad ‘Hir yw’r dydd a hir yw’r nos, a hir yw aros Arawn’. Roedd yn enw go iawn hefyd: tystiodd clerigwr o’r enw Araun ddwy siarter o’r flwyddyn 860 a gedwir yn Llyfr Llandaf.[[cite:pxb-arawn]]",
    "## Cyfaill i Arthur",
    "Yn y Brut Cymraeg, Arawn fab Cynfarch yw brenin yr Alban, a wnaed yn frenin gan Uthr Bendragon, yn westai yn llys Arthur yng Nghaerllion sy’n anfon ei wŷr i ymladd yn rhyfeloedd Arthur. Mae ysgolheigion hefyd wedi gweld cyfarfod Pwyll ac Arawn y tu ôl i’r gerdd Saesneg Sir Gawain and the Green Knight, lle mae gwestai yn aros yn ffyddlon i’w letywr ac yn cael ei wobrwyo am hynny.[[cite:pxb-arawn]]",
])

# ---------------------------------------------------------------- Teyrnon
CITES["pxb-pwyll-guest"] = guest("Pwyll Pendeuc Dyfed", "pwyll.html",
    "Teirnyon’s wife said the boy’s satin mantle showed he was of gentle birth, and told her women she had been with child; the boy walked before he was a year old, was as big as a six-year-old at two, and before the end of his fourth year bribed the grooms to let him take the horses to water; Teirnyon’s wife saw three gains in sending him home: thanks and gifts for freeing Rhiannon, thanks from Pwyll, and a foster-son who would do them all the good he could; Teirnyon would not be carried on Rhiannon’s back; he said it was his wife who nursed the boy and none was so grieved to part with him; Pwyll promised to uphold him and his lands, and made him and Pendaran Dyfed the boy’s foster-fathers; Teirnyon was offered the fairest jewels, horses and dogs, and would take none of them.",
    "Dywedodd gwraig Teyrnon fod mantell sidan y bachgen yn dangos ei fod o waed bonheddig, a dywedodd wrth ei gwragedd ei bod wedi bod yn feichiog; cerddodd y bachgen cyn ei fod yn flwydd, roedd mor fawr â phlentyn chwech oed yn ddwy, a chyn diwedd ei bedwaredd flwyddyn llwgrwobrwyodd y gweision i gael mynd â’r meirch i’r dŵr; gwelodd gwraig Teyrnon dri pheth i’w hennill o’i anfon adref: diolch a rhoddion am ryddhau Rhiannon, diolch gan Bwyll, a mab maeth a wnâi bob daioni iddynt; ni fynnai Teyrnon gael ei gario ar gefn Rhiannon; dywedodd mai ei wraig a fagodd y bachgen ac nad oedd neb mor drist o’i golli; addawodd Pwyll gynnal Teyrnon a’i diroedd, a’i wneud ef a Phendaran Dyfed yn dadau maeth i’r bachgen; cynigiwyd i Deyrnon y tlysau, y meirch a’r cŵn gorau, ac ni chymerai yr un ohonynt.")
ADD["teyrnon"] = dict(en=[
    "## A boy of gentle birth",
    "It was Teyrnon’s wife who first saw what the child was. The mantle of satin round him, she said, showed he was of gentle birth, and she told her women she had been with child so that he could be raised as her own. He walked before he was a year old, at two he was as big as a child of six, and before the end of his fourth year he was bribing the grooms to let him take the horses down to water.[[cite:pxb-pwyll-guest]]",
    "## Three gains",
    "When Teyrnon said they must give the boy back, his wife agreed at once, and saw three good things in it: thanks and gifts for freeing Rhiannon, thanks from Pwyll for raising his son, and a foster-son who would do them all the good he could. At Arberth Rhiannon offered to carry him on her back, as her penance demanded, and Teyrnon would not let her. At the feast he gave the praise to his wife: it was she who had nursed the boy, he said, and no one in the world grieved more to part with him.[[cite:pxb-pwyll-guest]]",
    "Pwyll promised to uphold Teyrnon and his lands for as long as he lived, and made him and Pendaran Dyfed foster-fathers to the boy together. Teyrnon was offered the finest jewels, horses and hounds of the court before he rode home, and he would take none of them.[[cite:pxb-pwyll-guest]]",
], cy=[
    "## Bachgen o waed bonheddig",
    "Gwraig Teyrnon a welodd gyntaf beth oedd y plentyn. Roedd y fantell sidan amdano, meddai hi, yn dangos ei fod o waed bonheddig, a dywedodd wrth ei gwragedd ei bod wedi bod yn feichiog fel y gellid ei fagu’n fab iddi hi. Cerddodd cyn ei fod yn flwydd oed, yn ddwy roedd mor fawr â phlentyn chwech oed, a chyn diwedd ei bedwaredd flwyddyn roedd yn llwgrwobrwyo’r gweision i gael mynd â’r meirch i lawr i’r dŵr.[[cite:pxb-pwyll-guest]]",
    "## Tri pheth i’w hennill",
    "Pan ddywedodd Teyrnon fod rhaid rhoi’r bachgen yn ôl, cytunodd ei wraig ar unwaith, a gwelodd dri pheth da yn hynny: diolch a rhoddion am ryddhau Rhiannon, diolch gan Bwyll am fagu ei fab, a mab maeth a wnâi bob daioni a allai iddynt. Yn Arberth cynigiodd Rhiannon ei gario ar ei chefn, fel y mynnai ei phenyd, ac ni adawai Teyrnon iddi. Yn y wledd rhoddodd y clod i’w wraig: hi a fagodd y bachgen, meddai, ac nid oedd neb yn y byd yn fwy trist o’i golli.[[cite:pxb-pwyll-guest]]",
    "Addawodd Pwyll gynnal Teyrnon a’i diroedd tra byddai byw, a’i wneud ef a Phendaran Dyfed yn dadau maeth i’r bachgen gyda’i gilydd. Cynigiwyd i Deyrnon dlysau, meirch a chŵn gorau’r llys cyn iddo farchogaeth adref, ac ni chymerai yr un ohonynt.[[cite:pxb-pwyll-guest]]",
])

# ---------------------------------------------------------------- Cigfa
CITES["pxb-man-guest"] = guest("Manawyddan the son of Llyr", "manawyddan.html",
    "Rhiannon and Kicva prepared the feast at Narberth; when Kicva was left alone she sorrowed so that she cared not whether she lived or died, Manawyddan told her she was wrong to grieve through fear of him, and she answered ‘Heaven reward thee, and that is what I deemed of thee’, took courage and was glad; she agreed gladly to go to Lloegyr; she asked him to take up a craft that was seemly, and said shoemaking did not become a man so nobly born; when the other cordwainers plotted against him she asked why this should be borne from them, and Manawyddan would not fight them but they went on to another town; on catching the mouse she asked what kind of thief he could put into his glove and said it would be unseemly for a man of his dignity to hang it; Llwyd said ‘I am Llwyd the son of Kilcoed, and I cast the charm over the seven Cantrevs of Dyved’, to avenge Gwawl from the friendship he had towards him; on the third night his wife and the ladies of the court besought him to transform them; the scholar offered a pound he had received as alms, the priest three pounds, the bishop seven pounds, then four-and-twenty pounds of ready money, then all the horses on the plain; a wild boar of pure white led Pryderi’s dogs to the castle, where his hands stuck to the bowl and his feet to the slab; the tale is called the Mabinogi of Mynnweir and Mynord because of that bondage.",
    "Rhiannon a Chigfa a baratôdd y wledd yn Arberth; pan adawyd Cigfa ar ei phen ei hun roedd mor drist fel nad oedd ots ganddi a fyddai byw neu farw, dywedodd Manawydan wrthi ei bod ar fai i alaru rhag ei ofn ef, ac atebodd hithau ‘Duw a dalo i ti, a dyna a dybiais i amdanat’, cymerodd galon a llawenhau; cytunodd yn llawen i fynd i Loegr; gofynnodd iddo ddewis crefft weddus, a dweud nad oedd cryddiaeth yn gweddu i ŵr mor fonheddig; pan gynllwyniodd y cryddion eraill yn ei erbyn gofynnodd pam y dylid goddef hyn ganddynt, ac ni fynnai Manawydan ymladd â hwy ond aethant ymlaen i dref arall; wedi dal y llygoden gofynnodd pa fath o leidr y gallai ei roi yn ei faneg a dweud y byddai’n anweddus i ŵr o’i urddas ef ei chrogi; dywedodd Llwyd ‘Myfi yw Llwyd fab Cil Coed, a myfi a fwriodd yr hud ar seith cantref Dyfed’, i ddial am Wawl o’r cyfeillgarwch oedd ganddo tuag ato; ar y drydedd nos daeth ei wraig a gwragedd y llys i erfyn arno eu rhithio; cynigiodd yr ysgolhaig bunt a gafodd yn gardod, yr offeiriad dair punt, yr esgob saith punt, yna pedair punt ar hugain o arian parod, yna’r holl feirch ar y maes; arweiniodd baedd gwyn disglair gŵn Pryderi at y gaer, lle glynodd ei ddwylo wrth y ffiol a’i draed wrth y llech; gelwir y stori yn Fabinogi Mynweir a Mynordd oherwydd y caethiwed hwnnw.")
ADD["cigfa"] = dict(en=[
    "## Lady of the feast",
    "It was Rhiannon and Cigfa together who made ready the great feast at Arberth that begins the Third Branch. When she was left alone, the tale says, she grieved until she did not care whether she lived or died; and when Manawydan promised to be her truest friend, she answered him, ‘Heaven reward you, and that is what I believed of you’, and took courage and was glad.[[cite:pxb-man-guest]]",
    "## A craft that was seemly",
    "In England she was proud for him. ‘Take up a craft that is seemly,’ she said when he chose to work with his hands, and when he became a shoemaker she told him that such work did not become a man so nobly born. When the other shoemakers of the town turned against him, she was ready to stand and face them, and it was Manawydan who led them both away in peace. Through every hard year she kept her dignity, and his.[[cite:pxb-man-guest]]",
], cy=[
    "## Arglwyddes y wledd",
    "Rhiannon a Chigfa gyda’i gilydd a baratôdd y wledd fawr yn Arberth sy’n dechrau’r Drydedd Gainc. Pan adawyd hi ar ei phen ei hun, medd y stori, galarodd nes nad oedd ots ganddi a fyddai byw neu farw; a phan addawodd Manawydan fod yn gyfaill cywiraf iddi, atebodd hi, ‘Duw a dalo i ti, a dyna a dybiais i amdanat’, a chymerodd galon a llawenhau.[[cite:pxb-man-guest]]",
    "## Crefft weddus",
    "Yn Lloegr roedd hi’n falch drosto. ‘Dewis grefft sy’n weddus,’ meddai pan ddewisodd weithio â’i ddwylo, a phan aeth yn grydd dywedodd wrtho nad oedd y fath waith yn gweddu i ŵr mor fonheddig. Pan drodd cryddion eraill y dref yn ei erbyn, roedd hi’n barod i sefyll a’u hwynebu, a Manawydan a’u harweiniodd ill dau ymaith mewn heddwch. Drwy bob blwyddyn galed cadwodd ei hurddas, a’i urddas yntau.[[cite:pxb-man-guest]]",
])

# ---------------------------------------------------------------- Matholwch
CITES["pxb-mat-cy"] = cyw("Matholwch",
    "In the Life of Collen (Buchedd Collen) Matholwch is called Lord of Ireland and Lord of Cŵl in Ireland, and grandfather of Collen; a late medieval text says Matholwch Wyddel was one of the chief poets who gave counsel in shaping the Twenty-four Measures; he is named several times by the Poets of the Princes and the Poets of the Nobility; the form Mallolwch is found in the early fragment of the Second Branch in Peniarth 6.",
    "Ym Muchedd Collen gelwir Matholwch yn Arglwydd Iwerddon ac Arglwydd Cŵl yn Iwerddon, a thaid i Gollen; dywed testun o ddiwedd yr Oesoedd Canol fod Matholwch Wyddel yn un o’r penceirddiaid a roes gyngor wrth lunio’r Pedwar Mesur ar Hugain; enwir ef sawl gwaith gan Feirdd y Tywysogion a Beirdd yr Uchelwyr; ceir y ffurf Mallolwch yn y dryll cynnar o’r Ail Gainc yn Peniarth 6.")
ADD["matholwch"] = dict(en=[
    "## Grandfather of a saint",
    "Matholwch was remembered in Wales long after the Second Branch was written. The Life of Saint Collen calls him Lord of Ireland and makes him the saint’s grandfather. A text from the end of the Middle Ages names Matholwch Wyddel, Matholwch the Irishman, among the master poets who gave their counsel when the Twenty-four Measures of Welsh verse were set down.[[cite:pxb-mat-cy]]",
    "The Poets of the Princes and the Poets of the Nobility both name him in their verse. In the oldest fragment of the Second Branch, in the manuscript Peniarth 6, his name is spelled Mallolwch.[[cite:pxb-mat-cy]]",
], cy=[
    "## Taid i sant",
    "Cofiwyd Matholwch yng Nghymru ymhell wedi ysgrifennu’r Ail Gainc. Mae Buchedd Collen yn ei alw’n Arglwydd Iwerddon ac yn ei wneud yn daid i’r sant. Mae testun o ddiwedd yr Oesoedd Canol yn enwi Matholwch Wyddel ymhlith y penceirddiaid a roes eu cyngor pan osodwyd Pedwar Mesur ar Hugain cerdd dafod.[[cite:pxb-mat-cy]]",
    "Mae Beirdd y Tywysogion a Beirdd yr Uchelwyr ill dau yn ei enwi yn eu cerddi. Yn y dryll hynaf o’r Ail Gainc, yn llawysgrif Peniarth 6, sillefir ei enw yn Mallolwch.[[cite:pxb-mat-cy]]",
])

# ---------------------------------------------------------------- Efnysien
CITES["pxb-efn"] = wp("Efnysien", "Efnysien",
    "The Triads call Llŷr one of the Three Exalted Prisoners of Britain for his captivity at the hands of Euroswydd, likely a lost tale of the birth of Penarddun’s younger sons; Nikolai Tolstoy describes Efnisien as the gallant Briton who selflessly sacrifices himself for his comrades; in 2006 the Welsh singer Elin Fflur released an EP called Ysbryd Efnisien (Efnisien’s Ghost).",
    "Mae’r Trioedd yn galw Llŷr yn un o Dri Goruchel Garcharor Ynys Prydain am ei garchar gan Euroswydd, stori goll am eni meibion iau Penarddun yn ôl pob tebyg; mae Nikolai Tolstoy yn disgrifio Efnysien fel y Brython dewr sy’n aberthu ei hun yn anhunanol dros ei gymrodyr; yn 2006 cyhoeddodd y gantores Elin Fflur EP o’r enw Ysbryd Efnisien.")
CITES["pxb-efn-cy"] = cyw("Efnysien",
    "The englyn Efnysien sang over the bags begins ‘Yssit yn y boly hwnn amryw ulawt’, there is in this bag a different kind of flour; his last deed is called a selfless act in complete contrast with his part in the tale until then.",
    "Mae’r englyn a ganodd Efnysien dros y sachau yn dechrau ‘Yssit yn y boly hwnn amryw ulawt’; gelwir ei weithred olaf yn weithred anhunanol sydd mewn gwrthgyferbyniaeth lwyr i’w ran yn yr hanes hyd hynny.")
ADD["efnysien"] = dict(en=[
    "## A lost tale of his birth",
    "The Triads call Llŷr, father of Bendigeidfran and Branwen, one of the Three Exalted Prisoners of the Island of Britain, held captive by Euroswydd. Scholars think this points to a lost tale of how Penarddun’s twin sons were born. The englyn Efnysien sang over the bags in Ireland still survives in its Middle Welsh: ‘Yssit yn y boly hwnn amryw ulawt’, there is in this bag a different kind of flour.[[cite:pxb-efn,pxb-efn-cy]]",
    "Nikolai Tolstoy called him the gallant Briton who gave his life for his comrades, and in 2006 the singer Elin Fflur named a record after him: Ysbryd Efnisien, Efnisien’s Ghost.[[cite:pxb-efn]]",
], cy=[
    "## Stori goll am ei eni",
    "Mae’r Trioedd yn galw Llŷr, tad Bendigeidfran a Branwen, yn un o Dri Goruchel Garcharor Ynys Prydain, a gadwyd yn garcharor gan Euroswydd. Cred ysgolheigion fod hyn yn cyfeirio at stori goll am sut y ganwyd meibion gefeilliaid Penarddun. Mae’r englyn a ganodd Efnysien dros y sachau yn Iwerddon yn dal ar glawr yn ei Gymraeg Canol: ‘Yssit yn y boly hwnn amryw ulawt’, mae yn y sach hon amryw flawd.[[cite:pxb-efn,pxb-efn-cy]]",
    "Galwodd Nikolai Tolstoy ef yn Frython dewr a roes ei fywyd dros ei gymrodyr, ac yn 2006 enwodd y gantores Elin Fflur record ar ei ôl: Ysbryd Efnisien.[[cite:pxb-efn]]",
])

# ---------------------------------------------------------------- Math
CITES["pxb-math-guest"] = guest("Math the son of Mathonwy", "math.html",
    "Math was lord over Gwynedd, and Pryderi son of Pwyll lord over the one-and-twenty cantrefs of the South: the seven cantrefs of Dyfed, the seven of Morgannwg, the four of Ceredigion and the three of Ystrad Tywi; when Goewin told him, Math said: first I will cause thee to have compensation, and then will I have amends made unto myself; I will take thee to be my wife, and the possession of my dominions will I give unto thy hands; of the fine yellow-haired boy Math said ‘I will cause this one to be baptized, and Dylan is the name I will give him’; Goewin said she had not held her peace and there was no one in the court who did not know of it, and that the wrong was done to her and dishonour to him.",
    "Math oedd arglwydd Gwynedd, a Phryderi fab Pwyll yn arglwydd ar un cantref ar hugain y De: saith cantref Dyfed, saith Morgannwg, pedwar Ceredigion a thri Ystrad Tywi; pan ddywedodd Goewin wrtho, meddai Math: yn gyntaf mi a baraf i ti gael iawn, ac yna y caf i iawn fy hun; mi a’th gymeraf yn wraig i mi, ac a roddaf feddiant fy nheyrnas yn dy law; am y bachgen penfelyn hardd dywedodd Math ‘Mi a baraf fedyddio hwn, a Dylan yw’r enw a roddaf arno’; dywedodd Goewin na thawodd hi ac nad oedd neb yn y llys na wyddai amdano, ac mai cam iddi hi a gwarth iddo ef a wnaed.")
CITES["pxb-math"] = wp("Math fab Mathonwy", "Math_fab_Mathonwy",
    "The name Math is thought to come from a word meaning ‘good’ or ‘fortunate’; the Welsh article notes the earliest mention of Mathonwy is in a poem in the Book of Taliesin, which speaks of the magic wand of Mathonwy, and W. J. Gruffydd wrote the study Math vab Mathonwy (Cardiff, 1928).",
    "Credir bod yr enw Math yn dod o air sy’n golygu ‘da’ neu ‘ffodus’; noda’r erthygl Gymraeg fod y cyfeiriad cynharaf at Fathonwy mewn cerdd yn Llyfr Taliesin, sy’n sôn am hudlath Mathonwy, ac ysgrifennodd W. J. Gruffydd yr astudiaeth Math vab Mathonwy (Caerdydd, 1928).")
ADD["math"] = dict(en=[
    "## North and south",
    "The Fourth Branch opens with Wales divided between two lords. Math ruled Gwynedd, and Pryderi son of Pwyll ruled the twenty-one cantrefs of the south: the seven of Dyfed, the seven of Morgannwg, the four of Ceredigion and the three of Ystrad Tywi.[[cite:pxb-math-guest]]",
    "His name is thought to come from a word meaning good or fortunate. The oldest mention of his father’s name is in a poem in the Book of Taliesin, which speaks of the magic wand of Mathonwy, and in 1928 W. J. Gruffydd gave a whole book to the king and his tale, Math vab Mathonwy.[[cite:pxb-math]]",
], cy=[
    "## Gogledd a de",
    "Mae’r Bedwaredd Gainc yn agor â Chymru wedi’i rhannu rhwng dau arglwydd. Math a lywodraethai Wynedd, a Phryderi fab Pwyll a lywodraethai un cantref ar hugain y de: saith Dyfed, saith Morgannwg, pedwar Ceredigion a thri Ystrad Tywi.[[cite:pxb-math-guest]]",
    "Credir bod ei enw’n dod o air sy’n golygu da neu ffodus. Mae’r sôn hynaf am enw ei dad mewn cerdd yn Llyfr Taliesin, sy’n sôn am hudlath Mathonwy, ac yn 1928 rhoddodd W. J. Gruffydd lyfr cyfan i’r brenin a’i stori, Math vab Mathonwy.[[cite:pxb-math]]",
])

# ---------------------------------------------------------------- Gilfaethwy
CITES["pxb-gil"] = wp("Gilfaethwy", "Gilfaethwy",
    "Gilfaethwy may have given rise to Sir Griflet of Arthurian romance, who first appears as Girflet (or Giflet) fils Do in Erec et Enide by Chrétien de Troyes in the twelfth century, and is the hero of Jaufre, the only surviving romance in the Occitan language; R. S. Loomis wrote that by Chrétien’s time Dôn had been taken for a man, the castellan of Carlisle.",
    "Efallai mai Gilfaethwy a roes fod i Syr Griflet y rhamantau Arthuraidd, sy’n ymddangos gyntaf fel Girflet (neu Giflet) fils Do yn Erec et Enide gan Chrétien de Troyes yn y ddeuddegfed ganrif, ac sy’n arwr Jaufre, yr unig ramant sydd wedi goroesi yn yr iaith Ocsitaneg; ysgrifennodd R. S. Loomis fod Dôn erbyn cyfnod Chrétien wedi’i gymryd am ddyn, ceidwad castell Caerliwelydd.")
CITES["pxb-gil-cy"] = cyw("Gilfaethwy fab Dôn",
    "Math struck Gilfaethwy with his wand until he was a great hind and Gwydion until he was a stag, saying that since they were bound together he would make them go together, of the same nature as the wild beasts whose form they had; at the end he said ‘Wŷr, os gwnaethoch gam â mi, digon y buoch o dan fy nghosb’.",
    "Trawodd Math Gilfaethwy â’i hudlath hyd onid oedd yn ewig mawr a Gwydion hyd onid oedd yn garw, gan ddweud, gan eu bod wedi eu cydrwymo, y gwnâi iddynt gydgerdded, o’r un natur â’r anifeiliaid gwyllt yr oeddent yn eu ffurf; ar y diwedd dywedodd ‘Wŷr, os gwnaethoch gam â mi, digon y buoch o dan fy nghosb’.")
ADD["gilfaethwy"] = dict(en=[
    "## Bound together",
    "Math’s words when he struck the brothers with his wand are kept in the tale: since they had bound themselves together in the wrong, he would make them go together, and be of one nature with the wild beasts whose shape they wore. His words when he forgave them are as plain: ‘Men, if you did me wrong, you have been long enough under my punishment.’[[cite:pxb-gil-cy]]",
    "## Sir Griflet",
    "Gilfaethwy travelled further than his own tale. Scholars believe he is the source of Sir Griflet of the Arthurian romances, who first appears as Girflet son of Do in Erec and Enide by Chrétien de Troyes in the twelfth century, and is the hero of Jaufre, the only romance that survives in the Occitan language of southern France. R. S. Loomis noted that by then Dôn, the great mother of the family, had been mistaken for a man, the keeper of the castle of Carlisle.[[cite:pxb-gil]]",
], cy=[
    "## Wedi’u cydrwymo",
    "Cedwir geiriau Math pan drawodd y brodyr â’i hudlath yn y stori: gan eu bod wedi’u cydrwymo yn y cam, fe wnâi iddynt gydgerdded, a bod o’r un natur â’r anifeiliaid gwyllt yr oeddent yn gwisgo eu ffurf. Mae ei eiriau pan faddeuodd iddynt yr un mor blaen: ‘Wŷr, os gwnaethoch gam â mi, digon y buoch o dan fy nghosb.’[[cite:pxb-gil-cy]]",
    "## Syr Griflet",
    "Teithiodd Gilfaethwy ymhellach na’i stori ei hun. Cred ysgolheigion mai ef yw tarddiad Syr Griflet y rhamantau Arthuraidd, sy’n ymddangos gyntaf fel Girflet fab Do yn Erec et Enide gan Chrétien de Troyes yn y ddeuddegfed ganrif, ac sy’n arwr Jaufre, yr unig ramant sydd wedi goroesi yn iaith Ocsitaneg de Ffrainc. Nododd R. S. Loomis fod Dôn, mam fawr y teulu, erbyn hynny wedi’i chamgymryd am ddyn, ceidwad castell Caerliwelydd.[[cite:pxb-gil]]",
])

# ---------------------------------------------------------------- Goewin
CITES["pxb-goe-cy"] = cyw("Goewin",
    "Her words in the Middle Welsh: ‘Arglwydd, cais forwyn a fo is dy draed weithion. Gwraig wyf fi.’; some, following W. J. Gruffydd in Math vab Mathonwy, think Goewin was originally Math’s wife; the poet Lewys Môn (fl. 1485–1527), learned in the old tales, makes Arianrhod, not Goewin, the maiden who held Math’s feet, which suggests he knew another version of the tale now lost.",
    "Ei geiriau yn y Gymraeg Canol: ‘Arglwydd, cais forwyn a fo is dy draed weithion. Gwraig wyf fi.’; mae rhai, yn dilyn W. J. Gruffydd yn Math vab Mathonwy, yn credu mai gwraig Math oedd Goewin yn wreiddiol; mae’r bardd Lewys Môn (fl. 1485–1527), oedd yn hyddysg yn yr hen straeon, yn gwneud Arianrhod, nid Goewin, yn forwyn a ddaliai draed Math, sy’n awgrymu ei fod yn gwybod am fersiwn arall o’r stori sydd bellach ar goll.")
ADD["goewin"] = dict(en=[
    "## First her, then himself",
    "Goewin told the king plainly that she had not kept silent: she had cried out, and there was no one in the court who did not know of it. The wrong had been done to her, she said, and the dishonour to him. Math’s answer put her first. ‘First I will see that you have amends,’ he said, ‘and then I will have amends made to myself.’ Only after her wrong had been put right did he turn to his own.[[cite:pxb-math-guest]]",
    "## In her own words",
    "Her words to the king survive in the Middle Welsh of the tale: ‘Arglwydd, cais forwyn a fo is dy draed weithion. Gwraig wyf fi.’ Lord, seek a maiden to be under your feet now. I am a woman.[[cite:pxb-goe-cy]]",
    "## Another telling",
    "W. J. Gruffydd, in his study of the Fourth Branch, thought that Goewin may have been Math’s wife from the very start of the tale in an older telling. The poet Lewys Môn, who flourished between about 1485 and 1527 and knew the old stories well, made Arianrhod and not Goewin the maiden who held Math’s feet, and so it seems the poets of Wales knew another version of her story, which has since been lost.[[cite:pxb-goe-cy]]",
], cy=[
    "## Hi yn gyntaf, yna ef ei hun",
    "Dywedodd Goewin yn blaen wrth y brenin na thawodd hi: gwaeddodd, ac nid oedd neb yn y llys na wyddai amdano. I hi y gwnaed y cam, meddai, ac iddo ef y gwarth. Rhoddodd ateb Math hi yn gyntaf. ‘Yn gyntaf mi a wnaf i ti gael iawn,’ meddai, ‘ac yna y caf i iawn fy hun.’ Dim ond wedi i’w cham hi gael ei unioni y trodd at ei gam ei hun.[[cite:pxb-math-guest]]",
    "## Yn ei geiriau ei hun",
    "Mae ei geiriau wrth y brenin wedi goroesi yng Nghymraeg Canol y stori: ‘Arglwydd, cais forwyn a fo is dy draed weithion. Gwraig wyf fi.’[[cite:pxb-goe-cy]]",
    "## Fersiwn arall",
    "Credai W. J. Gruffydd, yn ei astudiaeth o’r Bedwaredd Gainc, efallai mai gwraig Math oedd Goewin o ddechrau’r stori mewn fersiwn hŷn. Gwnaeth y bardd Lewys Môn, a flodeuai rhwng tua 1485 a 1527 ac a adwaenai’r hen straeon yn dda, Arianrhod ac nid Goewin yn forwyn a ddaliai draed Math, ac felly ymddengys fod beirdd Cymru yn gwybod am fersiwn arall o’i hanes, sydd wedi mynd ar goll ers hynny.[[cite:pxb-goe-cy]]",
])

# ---------------------------------------------------------------- Arianrhod
CITES["pxb-ari-cy"] = cyw("Arianrhod",
    "Her name has two forms, Arianrhod (Middle Welsh Aryanrot) and Aranrhod (Aranrot); Aranrhod seems to be the earliest form but Arianrhod is more common; the girl’s name Ariannell is found in Middle Welsh, as in Pentre Ariannell on Anglesey; W. J. Gruffydd drew attention to Argentoratum, the old name of Strasbourg.",
    "Mae dwy ffurf ar ei henw, Arianrhod (Cymraeg Canol Aryanrot) ac Aranrhod (Aranrot); ymddengys mai Aranrhod yw’r ffurf gynharaf ond Arianrhod sydd fwyaf cyffredin; ceir yr enw merch Ariannell yn y Gymraeg Canol, fel ym Mhentre Ariannell ym Môn; tynnodd W. J. Gruffydd sylw at Argentoratum, hen enw Strasbourg.")
CITES["pxb-ari"] = wp("Arianrhod", "Arianrhod",
    "W. J. Gruffydd noted that poets of the fifteenth and sixteenth centuries apparently knew another tradition in which Arianrhod herself became Math’s footholder; the rock formation called Caer Arianrhod can be seen at low tide westward of Llandwrog, one of several landmarks that place the Fourth Branch in that country.",
    "Nododd W. J. Gruffydd ei bod yn ymddangos fod beirdd y bymthegfed a’r unfed ganrif ar bymtheg yn gwybod am draddodiad arall lle daeth Arianrhod ei hun yn forwyn draed i Fath; gellir gweld y graig a elwir Caer Arianrhod ar drai i’r gorllewin o Landwrog, un o sawl nod tir sy’n gosod y Bedwaredd Gainc yn y wlad honno.")
ADD["arianrhod"] = dict(en=[
    "## Silver wheel",
    "Her name has two old forms, Arianrhod and Aranrhod, and Aranrhod seems to be the earlier, though Arianrhod is the one most often used. A girl’s name from the same root, Ariannell, is found in Middle Welsh, and lives on in Pentre Ariannell on Anglesey. W. J. Gruffydd drew attention to the old name of Strasbourg, Argentoratum.[[cite:pxb-ari-cy]]",
    "Gruffydd also noticed that Welsh poets of the fifteenth and sixteenth centuries seem to have known another telling, in which Arianrhod herself became Math’s footholder. The reef that bears her name can still be seen at low tide to the west of Llandwrog.[[cite:pxb-ari]]",
], cy=[
    "## Olwyn arian",
    "Mae dwy hen ffurf ar ei henw, Arianrhod ac Aranrhod, ac ymddengys mai Aranrhod yw’r gynharaf, er mai Arianrhod a ddefnyddir amlaf. Ceir enw merch o’r un gwreiddyn, Ariannell, yn y Gymraeg Canol, ac mae’n fyw o hyd ym Mhentre Ariannell ym Môn. Tynnodd W. J. Gruffydd sylw at hen enw Strasbourg, Argentoratum.[[cite:pxb-ari-cy]]",
    "Sylwodd Gruffydd hefyd ei bod yn ymddangos fod beirdd Cymru yn y bymthegfed a’r unfed ganrif ar bymtheg yn gwybod am fersiwn arall, lle daeth Arianrhod ei hun yn forwyn draed i Fath. Gellir gweld y reff sy’n dwyn ei henw o hyd ar drai i’r gorllewin o Landwrog.[[cite:pxb-ari]]",
])

# ---------------------------------------------------------------- Dylan Eil Ton
CITES["pxb-dyl-cy"] = cyw("Dylan Ail Don",
    "In the Englynion y Beddau, in the Black Book of Carmarthen, Dylan’s grave is said to be in the district of Clynnog Fawr in Arfon; Trwyn Maen Dylan is near Aberdesach in the community of Clynnog, and in the sea nearby is Maen Dylan, a huge stone at the foot of the headland; one of the meanings of ‘ail’ (Old and Middle Welsh ‘eil’) is son or heir; several poems in the Book of Taliesin refer to Dylan, and the manuscript holds an elegy for him.",
    "Yn Englynion y Beddau, yn Llyfr Du Caerfyrddin, dywedir fod bedd Dylan yn ardal Clynnog Fawr yn Arfon; mae Trwyn Maen Dylan ger Aberdesach yng nghymuned Clynnog, ac yn y môr gerllaw mae Maen Dylan, carreg anferth wrth droed y Trwyn; un o ystyron ‘ail’ (‘eil’ yn Hen Gymraeg a Chymraeg Canol) yw mab neu etifedd; mae sawl cerdd yn Llyfr Taliesin yn cyfeirio at Dylan, ac mae marwnad iddo yn y llawysgrif.")
CITES["pxb-dyl"] = wp("Dylan ail Don", "Dylan_ail_Don",
    "The element dylanw- in dylanwad, ‘influence’, appears to be a compound of the prefix dy- and llanw, ‘tidal flow’, from a word meaning flood or filling; it was Math, his great-uncle, who acknowledged the boy and gave him the name Dylan.",
    "Ymddengys fod yr elfen dylanw- yn dylanwad yn gyfansawdd o’r rhagddodiad dy- a llanw, o air sy’n golygu llif neu lenwi; Math, ei hen ewythr, a gydnabu’r bachgen a rhoi’r enw Dylan iddo.")
ADD["dylan-ail-don"] = dict(en=[
    "## Named by Math",
    "It was Math, his great-uncle, who took the boy as his own and gave him his name. ‘I will cause this one to be baptised,’ the king said of the fine yellow-haired child, ‘and Dylan is the name I will give him.’ The word eil in his title is old Welsh for a son or heir, so that Dylan Eil Ton is truly the heir of the wave.[[cite:pxb-math-guest,pxb-dyl-cy]]",
    "## A word of the tide",
    "His name has left its mark on the language itself. The same root is found in the Welsh word dylanwad, influence, made from the prefix dy- and llanw, the flowing tide: the pull of the sea, turned into a word for the pull that one person has on another.[[cite:pxb-dyl]]",
    "## Maen Dylan",
    "Wales also remembered where he lies. The Stanzas of the Graves in the Black Book of Carmarthen place Dylan’s grave in the country of Clynnog Fawr in Arfon. Near Aberdesach, in the parish of Clynnog, the headland of Trwyn Maen Dylan runs into the sea, and at its foot, out in the water, stands Maen Dylan, a huge boulder.[[cite:pxb-dyl-cy]]",
], cy=[
    "## Wedi’i enwi gan Math",
    "Math, ei hen ewythr, a gymerodd y bachgen yn eiddo iddo a rhoi ei enw iddo. ‘Mi a baraf fedyddio hwn,’ meddai’r brenin am y plentyn penfelyn hardd, ‘a Dylan yw’r enw a roddaf arno.’ Mae’r gair eil yn ei deitl yn hen Gymraeg am fab neu etifedd, fel mai Dylan Eil Ton yw etifedd y don mewn gwirionedd.[[cite:pxb-math-guest,pxb-dyl-cy]]",
    "## Gair o’r llanw",
    "Mae ei enw wedi gadael ei ôl ar yr iaith ei hun. Ceir yr un gwreiddyn yn y gair Cymraeg dylanwad, a luniwyd o’r rhagddodiad dy- a llanw: tynfa’r môr, wedi’i throi’n air am y dynfa sydd gan un person ar un arall.[[cite:pxb-dyl]]",
    "## Maen Dylan",
    "Cofiodd Cymru hefyd ble mae’n gorwedd. Mae Englynion y Beddau yn Llyfr Du Caerfyrddin yn gosod bedd Dylan yng nghyffiniau Clynnog Fawr yn Arfon. Ger Aberdesach, ym mhlwyf Clynnog, mae penrhyn Trwyn Maen Dylan yn rhedeg i’r môr, ac wrth ei droed, allan yn y dŵr, saif Maen Dylan, clogfaen anferth.[[cite:pxb-dyl-cy]]",
])

# ---------------------------------------------------------------- Blodeuwedd
CITES["pxb-blo-cy"] = cyw("Blodeuwedd",
    "Blodeuwedd went to live with Lleu at Tomen y Mur, the site of a Roman fort near Trawsfynydd today; she was caught by Llyn y Morynion; a stone with a hole in it on the bank of the river bears the name Llech Gronw.",
    "Aeth Blodeuwedd i fyw gyda Lleu Llaw Gyffes yn Nhomen y Mur (safle caer Rufeinig ger Trawsfynydd heddiw); daliwyd hi wrth Lyn y Morynion; mae carreg a thwll ynddi ar lan yr afon yn dwyn yr enw Llech Gronw.")
CITES["pxb-blo"] = wp("Blodeuwedd", "Blodeuwedd",
    "Her creation is described in the poem ‘The Wife of Llew’ by the Irish poet Francis Ledwidge; she appears in John Cowper Powys’s novel Porius (1951), where Myrddin frees her from her shape of beak and feathers; the Welsh poet Matthew Francis reimagines her story in a cycle of poems in The Mabinogi; the story is referred to in the novel and film Tylluan Wen; the owl in Welsh is tylluan or gwdihŵ.",
    "Disgrifir ei chreu yn y gerdd ‘The Wife of Llew’ gan y bardd Gwyddelig Francis Ledwidge; mae’n ymddangos yn nofel John Cowper Powys Porius (1951), lle mae Myrddin yn ei rhyddhau o’i ffurf o big a phlu; mae’r bardd Cymreig Matthew Francis yn ail-greu ei hanes mewn cylch o gerddi yn The Mabinogi; cyfeirir at y stori yn y nofel a’r ffilm Tylluan Wen; y dylluan yn Gymraeg yw tylluan neu gwdihŵ.")
ADD["blodeuwedd"] = dict(en=[
    "## Tomen y Mur",
    "Lleu’s court of Mur Castell is placed at Tomen y Mur, near Trawsfynydd, the site of a Roman fort. From there her story runs down to the river Cynfal and over the moor to Llyn y Morwynion, a whole tale laid out on the map of Ardudwy.[[cite:pxb-blo-cy]]",
    "## Poets and novelists",
    "The Irish poet Francis Ledwidge told of her making in ‘The Wife of Llew’. John Cowper Powys brought her into his novel Porius in 1951, where Myrddin frees her from her prison of beak and feathers. The novel and film Tylluan Wen draw on her story, and the Welsh poet Matthew Francis gave her a cycle of poems of her own in his retelling, The Mabinogi.[[cite:pxb-blo]]",
], cy=[
    "## Tomen y Mur",
    "Gosodir llys Lleu, Mur Castell, yn Nhomen y Mur, ger Trawsfynydd, safle caer Rufeinig. Oddi yno mae ei hanes yn rhedeg i lawr at afon Cynfal a thros y waun i Lyn y Morwynion, stori gyfan wedi’i gosod ar fap Ardudwy.[[cite:pxb-blo-cy]]",
    "## Beirdd a nofelwyr",
    "Adroddodd y bardd Gwyddelig Francis Ledwidge am ei chreu yn ‘The Wife of Llew’. Daeth John Cowper Powys â hi i’w nofel Porius yn 1951, lle mae Myrddin yn ei rhyddhau o’i charchar o big a phlu. Mae’r nofel a’r ffilm Tylluan Wen yn tynnu ar ei hanes, a rhoddodd y bardd Cymreig Matthew Francis gylch o gerddi iddi hi ei hun yn ei aileni o’r stori, The Mabinogi.[[cite:pxb-blo]]",
])

# ---------------------------------------------------------------- Gronw Pebr
CITES["pxb-gro-cy"] = cyw("Gronw Pebr",
    "Gronw Pebr, Middle Welsh Gronw Pebyr; Gronw is an early form of the personal name G(o)ronwy; the text varies between Pybyr, Pebyr and Pef(y)r: pybyr means strong, steadfast, and pefr means bright, fair, shining, perhaps the fittest for Gronw; Lleu told Blodeuwedd he must first bathe in a tub with a roof over it on a river bank; the three were on the bank of the Cynfal, near Ffestiniog today; soon afterwards Gronw and Blodeuwedd were married.",
    "Gronw Pebr, Cymraeg Canol Gronw Pebyr; mae Gronw yn ffurf gynnar ar yr enw personol G(o)ronwy; mae’r testun yn amrywio rhwng Pybyr, Pebyr a Pef(y)r: ystyr pybyr yw cryf, darbodus, ac ystyr pefr yw disglair, hardd, golau, efallai’r mwyaf addas i Ronw; dywedodd Lleu wrth Flodeuwedd fod rhaid iddo yn gyntaf ymolchi mewn cafn â tho arno ar lan afon; roedd y tri ar lan Afon Cynfal, ger Ffestiniog heddiw; yn fuan wedyn priodwyd Gronw a Blodeuwedd.")
ADD["gronw-pebr"] = dict(en=[
    "## Strong or shining",
    "Gronw is an early form of the name Goronwy. His second name is harder. The old copies spell it Pybyr, Pebyr and Pefyr: pybyr means strong and steadfast, while pefr means bright, fair and shining. The shining one may fit him best, and so he is Gronw the Radiant.[[cite:pxb-gro-cy]]",
    "## Lord of Penllyn",
    "He came from the country around Bala, and the tale takes him west across the mountains to the Cynfal, near Ffestiniog. There, on the bank of the river, a tub was set with a roof over it, as Lleu himself had described. After the spear was thrown, Gronw and Blodeuwedd were married and he held Lleu’s lands, until Gwynedd rose to restore its lord.[[cite:pxb-gro-cy]]",
], cy=[
    "## Cryf neu ddisglair",
    "Mae Gronw yn ffurf gynnar ar yr enw Goronwy. Mae ei ail enw’n anos. Mae’r hen gopïau’n ei sillafu’n Pybyr, Pebyr a Pefyr: ystyr pybyr yw cryf a darbodus, tra mai ystyr pefr yw disglair, hardd a golau. Efallai mai’r un disglair sy’n gweddu orau iddo, ac felly ef yw Gronw Pebr.[[cite:pxb-gro-cy]]",
    "## Arglwydd Penllyn",
    "Daeth o’r wlad o gwmpas y Bala, ac mae’r stori’n mynd ag ef tua’r gorllewin dros y mynyddoedd at y Cynfal, ger Ffestiniog. Yno, ar lan yr afon, gosodwyd cafn â tho arno, fel y disgrifiodd Lleu ei hun. Wedi taflu’r waywffon, priodwyd Gronw a Blodeuwedd a daliodd ef diroedd Lleu, nes i Wynedd godi i adfer ei harglwydd.[[cite:pxb-gro-cy]]",
])

# ---------------------------------------------------------------- Llwyd son of Cil Coed
ADD["llwyd-fab-cil-coed"] = dict(en=[
    "## The white boar",
    "The fort that caught Pryderi and Rhiannon was found by a hunt. A wild boar of pure white rose from a thicket, Pryderi’s hounds chased it, and it led them to the walls. When Pryderi went in and touched the golden bowl, his hands stuck to the bowl and his feet to the slab it stood on.[[cite:pxb-man-guest]]",
    "## The price of a mouse",
    "The bargain over the mouse rose step by step. The scholar offered a pound he had been given as alms. The priest offered three pounds. The bishop offered seven, then twenty-four pounds in ready money, and then all the horses on the plain. Then Llwyd named himself: ‘I am Llwyd son of Cil Coed, and I cast the enchantment over the seven cantrefs of Dyfed,’ done for the love he bore his friend Gwawl. On the third night, he said, his wife and the ladies of his court had begged him to change them into mice too.[[cite:pxb-man-guest]]",
    "The bondage of Pryderi and Rhiannon gave the tale an old name: the Mabinogi of Mynweir and Mynordd, the collar and the hammer.[[cite:pxb-man-guest]]",
], cy=[
    "## Y baedd gwyn",
    "Drwy helfa y daethpwyd o hyd i’r gaer a ddaliodd Bryderi a Rhiannon. Cododd baedd gwyllt claerwyn o ddrysni, ymlidiodd cŵn Pryderi ef, ac fe’u harweiniodd at y muriau. Pan aeth Pryderi i mewn a chyffwrdd â’r ffiol aur, glynodd ei ddwylo wrth y ffiol a’i draed wrth y llech yr oedd yn sefyll arni.[[cite:pxb-man-guest]]",
    "## Pris llygoden",
    "Cododd y fargen dros y llygoden gam wrth gam. Cynigiodd yr ysgolhaig bunt a gafodd yn gardod. Cynigiodd yr offeiriad dair punt. Cynigiodd yr esgob saith, yna pedair punt ar hugain o arian parod, ac yna’r holl feirch ar y maes. Yna enwodd Llwyd ei hun: ‘Myfi yw Llwyd fab Cil Coed, a myfi a fwriodd yr hud ar seith cantref Dyfed,’ wedi’i wneud o gariad at ei gyfaill Gwawl. Ar y drydedd nos, meddai, roedd ei wraig a gwragedd ei lys wedi erfyn arno i’w troi hwythau’n llygod.[[cite:pxb-man-guest]]",
    "Rhoddodd caethiwed Pryderi a Rhiannon hen enw i’r stori: Mabinogi Mynweir a Mynordd, y coler a’r morthwyl.[[cite:pxb-man-guest]]",
])

# ---------------------------------------------------------------- Cynfelyn
CITES["pxb-cun"] = wp("Cunobelinus", "Cunobelinus",
    "Strabo says he was probably one of the British kings who sent embassies to Augustus; Epaticcus took the Atrebatan capital Calleva (Silchester) by about AD 25; Suetonius says that about AD 40 Adminius was banished by his father and fled to Caligula, who treated it as the submission of the whole island and prepared an invasion, then abandoned it, ordering his soldiers to gather seashells; Dio Cassius says the ‘Bodunni’, probably the Dobunni of Gloucestershire, were tributary to the Catuvellauni, showing his power reached beyond the south-east; Sallustius Lucullus, Roman governor of Britain in the late first century, may have been his grandson; the Harleian genealogy containing Caratauc map Cinbelin map Teuhant also names Guidgen (Gwydion) and Lou (Lleu); in Geoffrey’s History Kymbelinus has two sons, Guiderius and Arvirargus, who fight Claudius.",
    "Dywed Strabo ei fod yn ôl pob tebyg yn un o frenhinoedd Prydain a anfonodd lysgenhadon at Augustus; cymerodd Epaticcus brifddinas yr Atrebates, Calleva (Silchester), erbyn tua 25 OC; dywed Suetonius i Adminius gael ei alltudio gan ei dad tua 40 OC a ffoi at Caligula, a gymerodd hynny fel ymostyngiad yr ynys gyfan a pharatoi goresgyniad, yna rhoi’r gorau iddo gan orchymyn i’w filwyr gasglu cregyn; dywed Dio Cassius fod y ‘Bodunni’, y Dobunni yn swydd Gaerloyw yn ôl pob tebyg, yn talu teyrnged i’r Catuvellauni, gan ddangos bod ei rym yn ymestyn y tu hwnt i’r de-ddwyrain; efallai mai ŵyr iddo oedd Sallustius Lucullus, llywodraethwr Rhufeinig Prydain yn niwedd y ganrif gyntaf; mae’r ach Harleiaidd sy’n cynnwys Caratauc map Cinbelin map Teuhant hefyd yn enwi Guidgen (Gwydion) a Lou (Lleu); yn Hanes Sieffre mae gan Kymbelinus ddau fab, Guiderius ac Arvirargus, sy’n ymladd yn erbyn Claudius.")
ADD["cynfelyn"] = dict(en=[
    "## Embassies to Augustus",
    "Cunobelinus kept close ties with Rome. The Greek geographer Strabo wrote that British kings sent embassies to the emperor Augustus, and Cunobelinus was very likely one of them. His power reached far beyond his own capitals: his brother Epaticcus took Calleva, the Atrebates’ town at Silchester, by about AD 25, and Dio Cassius later wrote that the Dobunni of Gloucestershire paid tribute to his people.[[cite:pxb-cun]]",
    "## The emperor and the seashells",
    "About AD 40 his son Adminius was sent out of Britain and fled to the emperor Caligula. Caligula boasted as if the whole island had submitted to him and marched an army to the shore of Gaul, then gave the invasion up and ordered his soldiers to gather seashells from the beach as the spoils of victory.  It may even be that his line lived on in Roman Britain: Sallustius Lucullus, governor of the province late in the first century, may have been his grandson.[[cite:pxb-cun]]",
    "## Gwydion and Lleu in the pedigree",
    "The old Welsh pedigree that names Caradog son of Cynfelyn goes on to name Gwydion and Lleu, the heroes of the Fourth Branch, among his forefathers, as if the king of the Britons and the enchanters of Gwynedd belonged to one great family tree. In Geoffrey of Monmouth’s History, Kymbelinus has two sons, Guiderius and Arviragus, who fight for their country when Claudius comes.[[cite:pxb-cun]]",
], cy=[
    "## Llysgenhadon at Augustus",
    "Cadwodd Cunobelinus gysylltiad agos â Rhufain. Ysgrifennodd y daearyddwr Groegaidd Strabo fod brenhinoedd Prydain wedi anfon llysgenhadon at yr ymerawdwr Augustus, ac roedd Cunobelinus yn debyg iawn o fod yn un ohonynt. Ymestynnodd ei rym ymhell y tu hwnt i’w brifddinasoedd ei hun: cymerodd ei frawd Epaticcus Calleva, tref yr Atrebates yn Silchester, erbyn tua 25 OC, ac ysgrifennodd Dio Cassius yn ddiweddarach fod Dobunni swydd Gaerloyw yn talu teyrnged i’w bobl.[[cite:pxb-cun]]",
    "## Yr ymerawdwr a’r cregyn",
    "Tua 40 OC anfonwyd ei fab Adminius allan o Brydain a ffodd at yr ymerawdwr Caligula. Ymffrostiodd Caligula fel petai’r ynys gyfan wedi ymostwng iddo a gorymdeithio byddin at draeth Gâl, yna rhoi’r gorau i’r goresgyniad a gorchymyn i’w filwyr gasglu cregyn o’r traeth yn ysbail buddugoliaeth.  Efallai hyd yn oed i’w linach fyw ymlaen ym Mhrydain Rufeinig: efallai mai ŵyr iddo oedd Sallustius Lucullus, llywodraethwr y dalaith yn niwedd y ganrif gyntaf.[[cite:pxb-cun]]",
    "## Gwydion a Lleu yn yr ach",
    "Mae’r hen ach Gymraeg sy’n enwi Caradog fab Cynfelyn yn mynd ymlaen i enwi Gwydion a Lleu, arwyr y Bedwaredd Gainc, ymhlith ei hynafiaid, fel petai brenin y Brythoniaid a dewiniaid Gwynedd yn perthyn i un goeden deulu fawr. Yn Hanes Sieffre o Fynwy, mae gan Kymbelinus ddau fab, Guiderius ac Arviragus, sy’n ymladd dros eu gwlad pan ddaw Claudius.[[cite:pxb-cun]]",
])
