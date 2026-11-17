"""Full pages for the Age of Kings people whose short text is in src/long.py or data.py (3-minute pages, Ifan,
17 November 2026: "Yes, write all 55"). GROW[person id] = the new text, added after the short text. Loaded by
src/person_long.py (grow())."""
from person_long_common import wp, dwb

CITES = {}
GROW = {}

# Already three minutes or more: written up as they stand, so that they read like the other person pages.
for _k in ("nennius", "rhodri-mawr", "hywel-dda", "gruffudd-ap-llywelyn", "gruffudd-ap-cynan"):
    GROW[_k] = dict(en=[], cy=[])

GROW["merfyn-frych"] = dict(en=[
    "## A kingdom in danger",
    "Merfyn came to power in hard times. Gwynedd had been torn by a bloody struggle between two rival kings, Cynan and Hywel. The Mercians had occupied Rhufoniog and laid waste the mountains of Eryri in 817, and in 823 they ravaged Powys and burned the fortress of Deganwy.[[cite:k3-merfyn-wiki]]",
    "Then the tide turned against the English. Two kings of Mercia were killed in two years, Beornwulf in 826 and Ludeca the year after, and in 829 Mercia itself was conquered by Ecgberht of Wessex. It threw off his rule a year later, but it was torn by quarrels of its own, and it never again held the power over Wales that it had held before Merfyn’s day.[[cite:k3-merfyn-wiki]]",
], cy=[
    "## Teyrnas mewn perygl",
    "Daeth Merfyn i rym mewn amser caled. Roedd Gwynedd wedi’i rhwygo gan frwydr waedlyd rhwng dau frenin a ymgiprys am yr orsedd, Cynan a Hywel. Roedd gwŷr Mersia wedi meddiannu Rhufoniog ac wedi difrodi mynyddoedd Eryri yn 817, ac yn 823 fe anrheithion nhw Bowys a llosgi caer Degannwy.[[cite:k3-merfyn-wiki]]",
    "Yna trodd y llanw yn erbyn y Saeson. Lladdwyd dau o frenhinoedd Mersia mewn dwy flynedd, Beornwulf yn 826 a Ludeca y flwyddyn wedyn, ac yn 829 gorchfygwyd Mersia ei hun gan Ecgberht o Wessex. Taflodd ei awdurdod ef i ffwrdd flwyddyn yn ddiweddarach, ond roedd ei chwerylon ei hun yn ei rhwygo, ac ni chafodd byth eto’r grym dros Gymru a fu ganddi cyn dyddiau Merfyn.[[cite:k3-merfyn-wiki]]",
])

GROW["asser"] = dict(en=[
    "## Caerwent and the king’s gifts",
    "Before he could keep his promise, Asser fell ill with a fever, and he lay for twelve months and a week in the monastery of Caerwent, in Gwent. When at last he came to Alfred’s court, he found himself among the best scholars the king could gather, Grimbald of Saint-Bertin and John the Old Saxon. On Christmas Eve 886 Alfred gave him a silk cloak and a load of incense, Asser says, as heavy as a stout man.[[cite:k3-asser-wiki]]",
    "## The book that survived the fire",
    "Only one manuscript of Asser’s Life was known, kept in the Cotton library. On 23 October 1731 it was destroyed in the fire at Ashburnham House. Scholars rebuilt the text from copies made before the fire and from the writers who had used it, and so the words of the scholar of St Davids still reach us.[[cite:ki-asser-wiki,k3-asser-wiki]]",
], cy=[
    "## Caer-went a rhoddion y brenin",
    "Cyn iddo allu cadw’i addewid, aeth Asser yn sâl gan dwymyn, a gorweddodd am ddeuddeng mis ac wythnos ym mynachlog Caer-went, yng Ngwent. Pan gyrhaeddodd lys Alffred o’r diwedd, cafodd ei hun ymhlith yr ysgolheigion gorau y gallai’r brenin eu casglu, Grimbald o Saint-Bertin ac Ioan yr Hen Sacson. Noswyl Nadolig 886 rhoddodd Alffred iddo fantell sidan a llwyth o thus, medd Asser, cyn drymed â dyn cydnerth.[[cite:k3-asser-wiki]]",
    "## Y llyfr a oroesodd y tân",
    "Dim ond un llawysgrif o Fuchedd Asser oedd yn hysbys, yn llyfrgell Cotton. Ar 23 Hydref 1731 fe’i dinistriwyd yn y tân yn Ashburnham House. Ailadeiladodd ysgolheigion y testun o gopïau a wnaed cyn y tân ac o waith yr awduron a fu’n ei ddefnyddio, ac felly mae geiriau ysgolhaig Tyddewi yn dal i’n cyrraedd.[[cite:ki-asser-wiki,k3-asser-wiki]]",
])

GROW["anarawd"] = dict(en=[
    "## Cymryd, and peace from the sea",
    "The battle of 881 was fought at Cymryd, near the mouth of the Conwy. It ended the hopes of Æthelred, the lord of the Mercians, of bringing Wales under his rule, it led him to submit to Alfred of Wessex, and it gave Anarawd safe borders. Once Anarawd and Æthelred both stood in Alfred’s friendship, the two very probably made an alliance of their own.[[cite:k3-anarawd-wiki,ki-anarawd-wiki]]",
    "His treaty with the Danes of York kept the Northmen from his shores: from 880 to 890 no Viking raid at all is recorded in his kingdom. When a Viking host came out of Chester in 892 and fell on Gwynedd, Anarawd drove it off, and it turned away to the south.[[cite:k3-anarawd-wiki]]",
], cy=[
    "## Cymryd, a heddwch o’r môr",
    "Ymladdwyd brwydr 881 yng Nghymryd, ger aber afon Conwy. Rhoddodd ben ar obeithion Æthelred, arglwydd Mersia, o ddod â Chymru dan ei awdurdod, arweiniodd ef i ymostwng i Alffred o Wessex, a rhoddodd ffiniau diogel i Anarawd. Unwaith yr oedd Anarawd ac Æthelred ill dau yng nghyfeillgarwch Alffred, mae’n debyg iawn iddyn nhw wneud cynghrair â’i gilydd.[[cite:k3-anarawd-wiki,ki-anarawd-wiki]]",
    "Cadwodd ei gytundeb â Daniaid Efrog y Llychlynwyr oddi ar ei lannau: o 880 hyd 890 ni chofnodir yr un cyrch Llychlynnaidd yn ei deyrnas. Pan ddaeth llu o Lychlynwyr allan o Gaer yn 892 ac ymosod ar Wynedd, gyrrodd Anarawd ef ymaith, a throdd tua’r de.[[cite:k3-anarawd-wiki]]",
])

GROW["owain-ap-hywel"] = dict(en=[
    "## Dinefwr",
    "Owain’s chief seat stood on the ridge of Dinefwr, a hundred feet above the Tywi near Llandeilo. Tradition says his great-grandfather Rhodri Mawr first built there, and his father Hywel Dda made it his chief seat. From Dinefwr Owain ruled Deheubarth, and very probably Powys as well; his father’s lands had been shared among the three brothers as the law of Wales required.[[cite:lp-dinefwr-wiki,k3-owainhd-wiki]]",
    "His family is called the House of Dinefwr. It was founded about 900 by his grandfather Cadell ap Rhodri, and under Hywel Dda the old kingdoms of Dyfed and Seisyllwg were joined together as Deheubarth. The house ruled Deheubarth until the thirteenth century.[[cite:k3-dinefwr-house-wiki]]",
    "## Einion, the heir",
    "Owain’s eldest son Einion was very probably his edling, his chosen heir. In 966 Einion helped Iago, king of Gwynedd, drive out the Irish and their Danish allies, and the village of Port Eynon on Gower is sometimes said to carry his name. Einion did not live to rule, but his grandson Hywel ab Edwin won back the throne of Deheubarth around 1035, and Einion’s son Cadell was the grandfather of Rhys ap Tewdwr, king of Deheubarth.[[cite:k3-einion-wiki]]",
], cy=[
    "## Dinefwr",
    "Safai prif lys Owain ar gefnen Dinefwr, can troedfedd uwchben afon Tywi ger Llandeilo. Yn ôl traddodiad, ei hen daid Rhodri Mawr a gododd yno gyntaf, a gwnaeth ei dad Hywel Dda ef yn brif lys iddo. O Ddinefwr rheolodd Owain Ddeheubarth, a Phowys hefyd yn ôl pob tebyg; rhannwyd tiroedd ei dad rhwng y tri brawd fel yr oedd cyfraith Cymru’n ei ofyn.[[cite:lp-dinefwr-wiki,k3-owainhd-wiki]]",
    "Gelwir ei deulu yn llinach Dinefwr. Fe’i sefydlwyd tua 900 gan ei daid Cadell ap Rhodri, a than Hywel Dda unwyd hen deyrnasoedd Dyfed a Seisyllwg yn Ddeheubarth. Bu’r llinach yn rheoli Deheubarth hyd y drydedd ganrif ar ddeg.[[cite:k3-dinefwr-house-wiki]]",
    "## Einion, yr etifedd",
    "Mae’n debyg iawn mai Einion, mab hynaf Owain, oedd ei edling, yr etifedd a ddewiswyd ganddo. Yn 966 helpodd Einion Iago, brenin Gwynedd, i yrru allan y Gwyddelod a’u cynghreiriaid o Ddaniaid, a dywedir weithiau fod pentref Porth Einon ym Mro Gŵyr yn cario’i enw. Ni fu Einion fyw i deyrnasu, ond enillodd ei ŵyr Hywel ab Edwin orsedd Deheubarth yn ôl tua 1035, ac roedd Cadell, mab Einion, yn daid i Rys ap Tewdwr, brenin Deheubarth.[[cite:k3-einion-wiki]]",
])

CITES["pw-mar-cy"] = dict(short=("Wicipedia", "Wicipedia"), t="Maredudd ab Owain", by=("Welsh Wikipedia", "Wicipedia Cymraeg"),
    note=("Gwynedd had been part of the kingdom of his grandfather Hywel Dda, and the family probably still claimed it; in 986 he took it from Cadwallon ab Ieuaf; perhaps all of Wales apart from Gwent and Morgannwg was part of his kingdom; after his death in 999 the throne of Gwynedd was won back for the line of Idwal Foel by Cynan ap Hywel.",
          "Roedd Gwynedd wedi bod yn rhan o deyrnas ei daid Hywel Dda, ac mae’n debyg fod y teulu’n parhau i’w hawlio; yn 986 cipiodd hi o ddwylo Cadwallon ab Ieuaf; efallai fod y cyfan o Gymru heblaw Gwent a Morgannwg yn rhan o’i deyrnas; wedi ei farw yn 999 enillwyd gorsedd Gwynedd yn ôl i linach Idwal Foel gan Cynan ap Hywel."),
    url="https://cy.wikipedia.org/wiki/Maredudd_ab_Owain", lang="cy")
CITES["pw-mar-dwb"] = dwb("maredudd-ab-owain", "Maredudd ab Owain ap Hywel Dda (died 999), king of Deheubarth", "Thomas Jones Pierce",
    "In the same year as he became ruler of Deheubarth he repeated the achievement of his grandfather by reuniting Gwynedd and Deheubarth for the period of his reign; he impressed the people of his own time by his bold and aggressive leadership against Saxon and Dane.",
    "Ailadroddodd gamp ei daid drwy uno Gwynedd a Deheubarth dros gyfnod ei deyrnasiad; gwnaeth argraff ar bobl ei oes ei hun gan ei arweiniad beiddgar ac ymosodol yn erbyn y Sais a’r Daniad.")
CITES["pw-mar-wiki"] = wp("Maredudd ab Owain", "Maredudd_ab_Owain",
    "The kingdom of Deheubarth was later restored to Maredudd’s family through Hywel ab Edwin, the grandson of his brother Einion; his daughter Angharad, wife of Llywelyn ap Seisyll and mother of Gruffudd ap Llywelyn, after Maredudd’s death and her second marriage became the mother of Bleddyn ap Cynfyn, founder of the House of Mathrafal.",
    "Adferwyd teyrnas Deheubarth i deulu Maredudd yn ddiweddarach drwy Hywel ab Edwin, ŵyr ei frawd Einion; daeth ei ferch Angharad, gwraig Llywelyn ap Seisyll a mam Gruffudd ap Llywelyn, wedi marw Maredudd a’i hail briodas, yn fam i Bleddyn ap Cynfyn, sylfaenydd llinach Mathrafal.")

GROW["maredudd-ab-owain"] = dict(en=[
    "## Lord of almost all Wales",
    "Maredudd’s own inheritance was Deheubarth, made of the old kingdoms of Dyfed and Seisyllwg. Gwynedd had been part of his grandfather Hywel Dda’s realm, and the family very likely still claimed it as their own, so in 986 Maredudd took it back from its king, Cadwallon ab Ieuaf. With Powys as well, he may have held all of Wales but Gwent and Morgannwg in the south-east.[[cite:k3-maredudd-wiki,pw-mar-cy]]",
    "In uniting Gwynedd and Deheubarth he did again what his grandfather had done. The historian Thomas Jones Pierce wrote that his bold and daring leadership against Saxon and Dane won the admiration of the people of his own time.[[cite:pw-mar-dwb]]",
    "## After Maredudd",
    "When he died, Gwynedd went back to the line of Idwal Foel, under Cynan ap Hywel. In time Deheubarth came back to Maredudd’s family, through Hywel ab Edwin, the grandson of his brother Einion. And his daughter Angharad, after her second marriage, became the mother of Bleddyn ap Cynfyn, who founded the royal house of Powys, the House of Mathrafal. Two great royal houses of Wales came from Maredudd’s daughter.[[cite:pw-mar-cy,pw-mar-wiki]]",
], cy=[
    "## Arglwydd bron y cyfan o Gymru",
    "Etifeddiaeth Maredudd ei hun oedd Deheubarth, a wnaed o hen deyrnasoedd Dyfed a Seisyllwg. Bu Gwynedd yn rhan o deyrnas ei daid Hywel Dda, ac mae’n debyg iawn fod y teulu’n dal i’w hawlio’n eiddo iddyn nhw, felly yn 986 cipiodd Maredudd hi’n ôl oddi wrth ei brenin, Cadwallon ab Ieuaf. Gyda Phowys hefyd, efallai fod y cyfan o Gymru yn ei law ond Gwent a Morgannwg yn y de-ddwyrain.[[cite:k3-maredudd-wiki,pw-mar-cy]]",
    "Wrth uno Gwynedd a Deheubarth gwnaeth eto yr hyn a wnaethai ei daid. Ysgrifennodd yr hanesydd Thomas Jones Pierce fod ei arweiniad beiddgar a mentrus yn erbyn y Sais a’r Daniad wedi ennill edmygedd pobl ei oes ei hun.[[cite:pw-mar-dwb]]",
    "## Wedi Maredudd",
    "Pan fu farw, aeth Gwynedd yn ôl i linach Idwal Foel, dan Cynan ap Hywel. Ymhen amser daeth Deheubarth yn ôl i deulu Maredudd, drwy Hywel ab Edwin, ŵyr ei frawd Einion. A daeth ei ferch Angharad, wedi ei hail briodas, yn fam i Bleddyn ap Cynfyn, a sefydlodd linach frenhinol Powys, llinach Mathrafal. Daeth dwy o linachau brenhinol mawr Cymru o ferch Maredudd.[[cite:pw-mar-cy,pw-mar-wiki]]",
])

GROW["rhygyfarch"] = dict(en=[
    "## A church that owed nothing to Canterbury",
    "The Life was more than a story. Rhygyfarch wrote it in sixty-eight chapters, drawn, he says, from very old manuscripts found mostly at St Davids, and through it he argued that St Davids was the mother church of Wales and owed nothing to Canterbury. The journey to Jerusalem, where the patriarch anointed Dewi archbishop, belongs to that argument.[[cite:k3-rhyg2-dwb,ki-rhyg-dwb,k3-david2-wiki]]",
    "He drew Dewi’s monks as men of an iron rule: they ploughed without oxen or horses, ate only bread with salt and herbs, drank only water and owned nothing of their own.[[cite:k3-david2-wiki]]",
    "## His son Sulien",
    "His only teacher, it was said, was his own father. Rhygyfarch left a son, named Sulien after his grandfather, who was brought up by the clergy of Llanbadarn Fawr and became known there as a teacher in his own right. The younger Sulien died in 1146.[[cite:k3-rhyg2-dwb]]",
], cy=[
    "## Eglwys nad oedd yn ddyledus i Gaergaint",
    "Roedd y Fuchedd yn fwy na stori. Ysgrifennodd Rhygyfarch hi mewn chwe phennod a thrigain, wedi’u codi, meddai, o lawysgrifau hen iawn a gafwyd yn Nhyddewi gan mwyaf, a thrwyddi dadleuodd mai Tyddewi oedd mam-eglwys Cymru ac nad oedd yn ddyledus i Gaergaint mewn dim. Mae’r daith i Jerwsalem, lle’r eneiniodd y patriarch Ddewi’n archesgob, yn rhan o’r ddadl honno.[[cite:k3-rhyg2-dwb,ki-rhyg-dwb,k3-david2-wiki]]",
    "Darluniodd fynachod Dewi fel dynion dan reol haearn: aredig heb ychen na cheffylau, bwyta dim ond bara gyda halen a llysiau, yfed dim ond dŵr a pheidio â bod yn berchen ar ddim.[[cite:k3-david2-wiki]]",
    "## Ei fab Sulien",
    "Ei unig athro, meddid, oedd ei dad ei hun. Gadawodd Rhygyfarch fab, a enwyd yn Sulien ar ôl ei daid, a fagwyd gan glerigwyr Llanbadarn Fawr ac a ddaeth yn adnabyddus yno fel athro yn ei hawl ei hun. Bu farw’r Sulien iau yn 1146.[[cite:k3-rhyg2-dwb]]",
])

GROW["lifris"] = dict(en=[
    "## The book and its copy",
    "Lifris’s Life of Cadog is the longest and most important of the lives in the great book of saints known as Cotton Vespasian A. xiv. It was copied by at least nine scribes in the last third of the twelfth century, most likely in the Benedictine priory of Monmouth, and the Welsh scholar Sir John Price later wrote his notes in it.[[cite:ps-cadog,saints-vesp]]",
    "## The saint of the stags",
    "The story of Cadog tells how his uncle, King Pawl of Penychen, gave him a valley where a white boar had shown him the place. Two stags came out of the forest to help drag the timber for his church, and so the stream was called Nant Carfan, the stream of the stags. Before that, the name may have been Nant Carw-fan, from carw, a deer, as other streams were named after swift animals. There Cadog built a monastery, a college and a hospital.[[cite:ps-cadog-wiki,lp-llancarfan-cy]]",
    "As a boy he was sent to learn from Tathyw at Caerwent, and later he studied for three years in Ireland and with Bachan of Italy. Churches in Cornwall, Brittany, Dyfed and Scotland were founded in his name. In Brittany he settled on an island in the river Etel, still called L’Île de Cado, and some thirty Breton places carry his name.[[cite:sa-cadog-wiki,ps-cadog-wiki]]",
    "The Triads name him with Illtud and Peredur as one of the three keepers of the Grail, and as Cattwg Ddoeth, Cadog the Wise, his sayings were gathered into the Myvyrian Archaiology.[[cite:ps-cadog-wiki]]",
    "## Llancarfan",
    "Llancarfan, in the Vale of Glamorgan between Cowbridge and Barry, was a great centre of learning in early Wales. By tradition the gospel book of Gildas was kept there, and in the church is a stone with a Latin inscription of the eleventh or early twelfth century. Viking raiders plundered the clas in 988, and when the Normans took Morgannwg, Llancarfan was given to St Peter’s Abbey in Gloucester.[[cite:lp-llancarfan-cy]]",
    "In the twelfth century Caradog of Llancarfan, who lived in the time of Geoffrey of Monmouth, wrote another Life of Cadog, and in his too Arthur plays a great part. In the church today, wall paintings of the fifteenth century, found under the whitewash in 2008, include one of only three pictures of Saint George in the churches of Wales.[[cite:pm-caradog-wiki,pxs-ell-llc]]",
], cy=[
    "## Y llyfr a’i gopi",
    "Buchedd Cadog gan Lifris yw’r hwyaf a’r bwysicaf o’r bucheddau yn y llyfr mawr o saint a elwir Cotton Vespasian A. xiv. Fe’i copïwyd gan o leiaf naw ysgrifydd yn nhraean olaf y ddeuddegfed ganrif, ym mhriordy Benedictaidd Trefynwy yn ôl pob tebyg, ac ysgrifennodd yr ysgolhaig o Gymro Syr John Prys ei nodiadau ynddo wedyn.[[cite:ps-cadog,saints-vesp]]",
    "## Sant y ceirw",
    "Mae stori Cadog yn adrodd sut y rhoddodd ei ewythr, y Brenin Pawl o Benychen, ddyffryn iddo lle’r oedd baedd gwyn wedi dangos y fan iddo. Daeth dau garw allan o’r goedwig i helpu i lusgo’r coed ar gyfer ei eglwys, ac felly galwyd y nant yn Nant Carfan, nant y ceirw. Cyn hynny, efallai mai Nant Carw-fan oedd yr enw, o’r gair carw, fel yr enwyd nentydd eraill ar ôl anifeiliaid chwim. Yno cododd Cadog fynachlog, coleg ac ysbyty.[[cite:ps-cadog-wiki,lp-llancarfan-cy]]",
    "Yn fachgen fe’i hanfonwyd i ddysgu gan Tathyw yng Nghaer-went, ac yn ddiweddarach astudiodd am dair blynedd yn Iwerddon a chyda Bachan o’r Eidal. Sefydlwyd eglwysi yn ei enw yng Nghernyw, Llydaw, Dyfed a’r Alban. Yn Llydaw ymsefydlodd ar ynys yn afon Etel, a elwir o hyd yn L’Île de Cado, ac mae tua deg ar hugain o leoedd yn Llydaw yn cario’i enw.[[cite:sa-cadog-wiki,ps-cadog-wiki]]",
    "Mae’r Trioedd yn ei enwi gydag Illtud a Pheredur yn un o dri cheidwad y Greal, ac fel Cattwg Ddoeth casglwyd ei ddywediadau i’r Myvyrian Archaiology.[[cite:ps-cadog-wiki]]",
    "## Llancarfan",
    "Roedd Llancarfan, ym Mro Morgannwg rhwng y Bont-faen a’r Barri, yn ganolfan dysg fawr yng Nghymru gynnar. Yn ôl traddodiad cedwid llyfr efengylau Gildas yno, ac yn yr eglwys mae carreg ag arysgrif Ladin o’r unfed ganrif ar ddeg neu ddechrau’r ddeuddegfed. Anrheithiwyd y clas gan Lychlynwyr yn 988, a phan gipiodd y Normaniaid Forgannwg, rhoddwyd Llancarfan i Abaty Sant Pedr yng Nghaerloyw.[[cite:lp-llancarfan-cy]]",
    "Yn y ddeuddegfed ganrif ysgrifennodd Caradog o Lancarfan, a oedd yn byw yn oes Sieffre o Fynwy, Fuchedd arall i Gadog, ac yn honno hefyd mae gan Arthur ran fawr. Yn yr eglwys heddiw, mae’r paentiadau wal o’r bymthegfed ganrif, a ddarganfuwyd dan y gwyngalch yn 2008, yn cynnwys un o ddim ond tri llun o Sant Siôr yn eglwysi Cymru.[[cite:pm-caradog-wiki,pxs-ell-llc]]",
])
