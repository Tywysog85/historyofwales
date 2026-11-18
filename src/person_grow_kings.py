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
    "Merfyn came to power in hard times. In Anglesey two sons of Rhodri Molwynog, Cynan and Hywel, had fought each other for the lordship of Môn, until Cynan’s death in 816 left the field to Hywel. The Mercians harried Rhufoniog and the mountains of Eryri in 816, and in 822 they destroyed the fortress of Deganwy and overran Powys.[[cite:g45-lloyd1-mercia,g10-ac]]",
    "Then the tide turned against the English. Two kings of Mercia were killed within a few years, Beornwulf at the hands of the East Angles and then Ludeca, and Ecgberht of Wessex conquered Mercia itself. Wiglaf won the Mercian kingdom back, but the supremacy of Britain had passed from Mercia to Wessex, the days of Mercian greatness were over, and the Welsh could breathe more freely.[[cite:g10-asc-avalon9,g45-lloyd1-mercia]]",
], cy=[
    "## Teyrnas mewn perygl",
    "Daeth Merfyn i rym mewn amser caled. Ym Môn bu dau fab Rhodri Molwynog, Cynan a Hywel, yn ymladd â’i gilydd am arglwyddiaeth yr ynys, nes i farw Cynan yn 816 adael y maes i Hywel. Anrheithiodd gwŷr Mersia Rufoniog a mynyddoedd Eryri yn 816, ac yn 822 dinistrion nhw gaer Degannwy a goresgyn Powys.[[cite:g45-lloyd1-mercia,g10-ac]]",
    "Yna trodd y llanw yn erbyn y Saeson. Lladdwyd dau o frenhinoedd Mersia o fewn ychydig flynyddoedd, Beornwulf gan wŷr Dwyrain Anglia ac yna Ludeca, a gorchfygodd Ecgberht o Wessex Fersia ei hun. Enillodd Wiglaf deyrnas Mersia yn ôl, ond roedd goruchafiaeth Prydain wedi symud o Fersia i Wessex, roedd dyddiau mawredd Mersia ar ben, a gallai’r Cymry anadlu’n rhwyddach.[[cite:g10-asc-avalon9,g45-lloyd1-mercia]]",
])

GROW["asser"] = dict(en=[
    "## Caerwent and the king’s gifts",
    "Before he could keep his promise, Asser fell ill with a fever in the city of Caerwent, in Gwent, and lay there for twelve months and a week. When at last he came to Alfred’s court, he found himself among the best scholars the king could gather: Grimbald, who had come from Gaul, probably from the monastery of Saint-Bertin, and John the Old Saxon. One Christmas Eve Alfred gave him the two monasteries of Congresbury and Banwell, a silk cloak of great value and, Asser says, a load of incense fit for a strong man.[[cite:g10-asser-cook,g10-dwb-asser]]",
    "## The book that survived the fire",
    "Only one old manuscript of Asser’s Life came down to modern times, and it was burned in 1731. Scholars rebuilt the text, and W. H. Stevenson established it in his edition of 1904, and so the words of the scholar of St Davids still reach us.[[cite:g10-dwb-asser,g10-asser-cook]]",
], cy=[
    "## Caer-went a rhoddion y brenin",
    "Cyn iddo allu cadw’i addewid, aeth Asser yn sâl gan dwymyn yn ninas Caer-went, yng Ngwent, a gorweddodd yno am ddeuddeng mis ac wythnos. Pan gyrhaeddodd lys Alffred o’r diwedd, cafodd ei hun ymhlith yr ysgolheigion gorau y gallai’r brenin eu casglu: Grimbald, a ddaethai o Gâl, o fynachlog Saint-Bertin yn ôl pob tebyg, ac Ioan yr Hen Sacson. Un Noswyl Nadolig rhoddodd Alffred iddo ddwy fynachlog Congresbury a Banwell, mantell sidan o werth mawr a, medd Asser, llwyth o thus digon i ddyn cryf.[[cite:g10-asser-cook,g10-dwb-asser]]",
    "## Y llyfr a oroesodd y tân",
    "Dim ond un hen lawysgrif o Fuchedd Asser a ddaeth i lawr hyd y cyfnod modern, a llosgwyd hi yn 1731. Ailadeiladodd ysgolheigion y testun, a sefydlodd W. H. Stevenson ef yn ei argraffiad yn 1904, ac felly mae geiriau ysgolhaig Tyddewi yn dal i’n cyrraedd.[[cite:g10-dwb-asser,g10-asser-cook]]",
])

GROW["anarawd"] = dict(en=[
    "## Cymryd and the court of Alfred",
    "The battle of 881 was fought at Cymryd, at the mouth of the Conwy. Æthelred, the lord of the Mercians, had led a raid into Eryri, and there Anarawd stopped him and won the day with great slaughter of the foe; the Welsh called it the day of God’s vengeance for Rhodri. Later Anarawd paid Alfred of Wessex a ceremonious visit at his court, the first of its kind on record by a Welsh king to an English one, and Gwynedd under Anarawd came to stand to Alfred as Mercia under Æthelred did.[[cite:g45-lloyd1-anarawd,pk-anarawd-dwb,asser-giles]]",
    "To guard himself against Mercia he had first made an alliance with the Danish king of York, whose realm reached to the Mersey, but the Danes proved poor allies. When a great Viking host came west in 893, English and Welsh together beat it at Buttington, and early in 894 the same host, short of food after wintering in the ruined walls of Chester, raided North Wales; Anarawd very likely had English help to drive it back.[[cite:g45-lloyd1-anarawd,pk-anarawd-dwb]]",
], cy=[
    "## Cymryd a llys Alffred",
    "Ymladdwyd brwydr 881 yng Nghymryd, wrth aber afon Conwy. Roedd Æthelred, arglwydd Mersia, wedi arwain cyrch i Eryri, ac yno y rhwystrodd Anarawd ef ac ennill y dydd gyda lladdfa fawr ar y gelyn; galwodd y Cymry hi’n ddydd dial Duw am Rodri. Yn ddiweddarach talodd Anarawd ymweliad seremonïol â llys Alffred o Wessex, y cyntaf o’i fath a gofnodwyd gan frenin o Gymro at frenin o Sais, a daeth Gwynedd dan Anarawd i sefyll yn yr un berthynas ag Alffred ag y safai Mersia dan Æthelred.[[cite:g45-lloyd1-anarawd,pk-anarawd-dwb,asser-giles]]",
    "I’w warchod ei hun rhag Mersia roedd wedi gwneud cynghrair yn gyntaf â brenin Daniaid Efrog, yr oedd ei deyrnas yn cyrraedd hyd afon Merswy, ond cynghreiriaid gwael fu’r Daniaid. Pan ddaeth llu mawr o Lychlynwyr tua’r gorllewin yn 893, curwyd ef yn Buttington gan Saeson a Chymry ynghyd, ac yn gynnar yn 894 ymosododd yr un llu, yn brin o fwyd ar ôl gaeafu ym muriau adfeiliedig Caer, ar Ogledd Cymru; mae’n debyg iawn i Anarawd gael help y Saeson i’w yrru’n ôl.[[cite:g45-lloyd1-anarawd,pk-anarawd-dwb]]",
])

GROW["owain-ap-hywel"] = dict(en=[
    "## Dinefwr",
    "Owain’s chief seat was Dinefwr, an ancient stronghold on a little hill above the north bank of the Tywi, near the great church of Llandeilo Fawr. Whoever held it held the first place among the rulers of South Wales, and it is remembered as the seat of the kingdom of Deheubarth. Owain’s brothers Rhodri and Edwin died in 953 and 954, and from then until his death in 988 he was the undisputed ruler of Deheubarth.[[cite:g45-lloyd1-owain,g04-cadw-dinefwr,g04-coflein-dinefwr]]",
    "His family is called the House of Dinefwr. It came from his grandfather Cadell, son of Rhodri Mawr, whose share of his father’s lands was Seisyllwg; Hywel Dda added Dyfed, which came to him through his wife Elen, and so Owain was the heir both of Cadell and of the old royal line of Dyfed. His house still held the ancient royal seat of Dinefwr in the thirteenth century, when it was given in 1216 to Rhys Gryg, son of the Lord Rhys.[[cite:pk-rhodri-dwb,k3-hywel-dwb,g45-lloyd1-owain,g05-cadw-dryslwyn]]",
    "## Einion, the heir",
    "Owain’s son Einion fought at his father’s side. In 970 and again in 977 he laid waste the plains of Gower, and in 983 he beat back an attack by Ælfhere of Mercia and Hywel ab Ieuaf of Gwynedd with great slaughter. Einion did not live to rule, for the uchelwyr of Gwent killed him in 984. But his grandsons Hywel and Maredudd, the sons of Edwin, ruled Deheubarth together from 1033, and the great cross at Carew is believed to remember Maredudd; and Einion’s son Cadell was the grandfather of Rhys ap Tewdwr, king of Deheubarth.[[cite:g45-lloyd1-owain,g04-cadw-carewcross,g11-dwb-rhys1959]]",
], cy=[
    "## Dinefwr",
    "Prif lys Owain oedd Dinefwr, hen amddiffynfa ar fryncyn uwchben glan ogleddol afon Tywi, ger eglwys fawr Llandeilo Fawr. Pwy bynnag a’i daliai oedd yn dal y lle blaenaf ymhlith rheolwyr De Cymru, a chofir amdano fel llys teyrnas Deheubarth. Bu farw brodyr Owain, Rhodri ac Edwin, yn 953 a 954, ac o hynny hyd ei farw yn 988 ef oedd rheolwr diamheuol Deheubarth.[[cite:g45-lloyd1-owain,g04-cadw-dinefwr,g04-coflein-dinefwr]]",
    "Gelwir ei deulu yn llinach Dinefwr. Daeth o’i daid Cadell, mab Rhodri Mawr, a gafodd Seisyllwg yn gyfran o diroedd ei dad; ychwanegodd Hywel Dda Ddyfed, a ddaeth iddo drwy ei wraig Elen, ac felly Owain oedd etifedd Cadell a hen linach frenhinol Dyfed ill dau. Roedd ei linach yn dal hen lys brenhinol Dinefwr yn y drydedd ganrif ar ddeg, pan roddwyd ef yn 1216 i Rys Gryg, mab yr Arglwydd Rhys.[[cite:pk-rhodri-dwb,k3-hywel-dwb,g45-lloyd1-owain,g05-cadw-dryslwyn]]",
    "## Einion, yr etifedd",
    "Ymladdodd Einion, mab Owain, wrth ochr ei dad. Yn 970 ac eto yn 977 anrheithiodd wastadeddau Gŵyr, ac yn 983 gyrrodd ymosodiad gan Ælfhere o Fersia a Hywel ab Ieuaf o Wynedd yn ôl gyda lladdfa fawr. Ni fu Einion fyw i deyrnasu, oherwydd lladdwyd ef gan uchelwyr Gwent yn 984. Ond bu ei wyrion Hywel a Maredudd, meibion Edwin, yn rheoli Deheubarth ar y cyd o 1033, a chredir bod croes fawr Caeriw yn coffáu Maredudd; ac roedd Cadell, mab Einion, yn daid i Rys ap Tewdwr, brenin Deheubarth.[[cite:g45-lloyd1-owain,g04-cadw-carewcross,g11-dwb-rhys1959]]",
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
    "Maredudd’s own inheritance was Deheubarth, made of the old kingdoms of Dyfed and Seisyllwg. Gwynedd had been part of his grandfather Hywel Dda’s realm, and his father Owain held himself to be the one lawful heir of the ancient royal lines of North and South Wales alike; in 986 Maredudd made that claim good in Gwynedd, taking it from its king, Cadwallon ab Ieuaf. For thirteen years, from 986 to 999, he held both North and South Wales.[[cite:g45-lloyd1-owain,g34-lloyd-sea2,k3-hywel-dwb,pw-mar-dwb]]",
    "In uniting Gwynedd and Deheubarth he did again what his grandfather had done. The historian Thomas Jones Pierce wrote that his bold and daring leadership against Saxon and Dane won the admiration of the people of his own time.[[cite:pw-mar-dwb]]",
    "## After Maredudd",
    "When he died, Gwynedd went back to the line of Idwal Foel, under Cynan ap Hywel ab Ieuaf, who ruled from 999 to 1005. In time Deheubarth came back to Maredudd’s family, when Hywel and Maredudd, the sons of his nephew Edwin ab Einion, ruled it together from 1033. And his daughter Angharad married Llywelyn ap Seisyll and was the mother of Gruffudd ap Llywelyn; and as Llywelyn’s widow she became, by Cynfyn ap Gwerstan, the mother of Bleddyn ap Cynfyn, the ancestor of all the later princes of Powys. Two great royal lines of Wales came from Maredudd’s daughter.[[cite:g45-lloyd1-owain,g04-cadw-carewcross,pk-llseisyll-dwb,g11-dwb-bleddyn]]",
], cy=[
    "## Arglwydd bron y cyfan o Gymru",
    "Etifeddiaeth Maredudd ei hun oedd Deheubarth, a wnaed o hen deyrnasoedd Dyfed a Seisyllwg. Bu Gwynedd yn rhan o deyrnas ei daid Hywel Dda, a mynnai ei dad Owain mai ef oedd unig etifedd cyfreithlon hen linachau brenhinol y Gogledd a’r De fel ei gilydd; yn 986 gwireddodd Maredudd yr hawl honno yng Ngwynedd, gan ei chipio oddi ar ei brenin, Cadwallon ab Ieuaf. Am dair blynedd ar ddeg, o 986 hyd 999, daliodd Ogledd a De Cymru ill dau.[[cite:g45-lloyd1-owain,g34-lloyd-sea2,k3-hywel-dwb,pw-mar-dwb]]",
    "Wrth uno Gwynedd a Deheubarth gwnaeth eto yr hyn a wnaethai ei daid. Ysgrifennodd yr hanesydd Thomas Jones Pierce fod ei arweiniad beiddgar a mentrus yn erbyn y Sais a’r Daniad wedi ennill edmygedd pobl ei oes ei hun.[[cite:pw-mar-dwb]]",
    "## Wedi Maredudd",
    "Pan fu farw, aeth Gwynedd yn ôl i linach Idwal Foel, dan Cynan ap Hywel ab Ieuaf, a deyrnasodd o 999 hyd 1005. Ymhen amser daeth Deheubarth yn ôl i deulu Maredudd, pan fu Hywel a Maredudd, meibion ei nai Edwin ab Einion, yn ei rheoli ar y cyd o 1033. A phriododd ei ferch Angharad â Llywelyn ap Seisyll a bu’n fam i Ruffudd ap Llywelyn; ac yn weddw i Lywelyn daeth, drwy Gynfyn ap Gwerstan, yn fam i Bleddyn ap Cynfyn, cyndad holl dywysogion diweddarach Powys. Daeth dwy o linachau brenhinol mawr Cymru o ferch Maredudd.[[cite:g45-lloyd1-owain,g04-cadw-carewcross,pk-llseisyll-dwb,g11-dwb-bleddyn]]",
])

GROW["rhygyfarch"] = dict(en=[
    "## A church that owed nothing to Canterbury",
    "The Life was more than a story. Rhygyfarch wrote it in sixty-eight chapters, drawn, he says, from very old manuscripts found mostly at St Davids, and through it he argued that St Davids was the mother church of Wales and owed nothing to Canterbury. The journey to Jerusalem, where the patriarch raised Dewi to be archbishop, belongs to that argument.[[cite:k3-rhyg2-dwb,ki-rhyg-dwb,g45-rees-dewi]]",
    "He drew Dewi’s monks as men of an iron rule: they worked with their own hands and used no oxen for ploughing, ate only bread and herbs seasoned with salt, drank only a moderate drink and refused all possessions.[[cite:g45-rees-dewi,g11-wade-dewi]]",
    "## His son Sulien",
    "His only teacher, it was said, was his own father. Rhygyfarch left a son, named Sulien after his grandfather, who was brought up by the clergy of Llanbadarn Fawr and became known there as a teacher in his own right. The younger Sulien died in 1146.[[cite:k3-rhyg2-dwb]]",
], cy=[
    "## Eglwys nad oedd yn ddyledus i Gaergaint",
    "Roedd y Fuchedd yn fwy na stori. Ysgrifennodd Rhygyfarch hi mewn chwe phennod a thrigain, wedi’u codi, meddai, o lawysgrifau hen iawn a gafwyd yn Nhyddewi gan mwyaf, a thrwyddi dadleuodd mai Tyddewi oedd mam-eglwys Cymru ac nad oedd yn ddyledus i Gaergaint mewn dim. Mae’r daith i Jerwsalem, lle dyrchafodd y patriarch Ddewi’n archesgob, yn rhan o’r ddadl honno.[[cite:k3-rhyg2-dwb,ki-rhyg-dwb,g45-rees-dewi]]",
    "Darluniodd fynachod Dewi fel dynion dan reol haearn: gweithio â’u dwylo eu hunain heb ddefnyddio ychen i aredig, bwyta dim ond bara a llysiau wedi’u blasu â halen, yfed dim ond diod gymedrol a gwrthod pob meddiant.[[cite:g45-rees-dewi,g11-wade-dewi]]",
    "## Ei fab Sulien",
    "Ei unig athro, meddid, oedd ei dad ei hun. Gadawodd Rhygyfarch fab, a enwyd yn Sulien ar ôl ei daid, a fagwyd gan glerigwyr Llanbadarn Fawr ac a ddaeth yn adnabyddus yno fel athro yn ei hawl ei hun. Bu farw’r Sulien iau yn 1146.[[cite:k3-rhyg2-dwb]]",
])

GROW["lifris"] = dict(en=[
    "## The book and its copy",
    "Lifris’s Life of Cadog is the longest and most important of the lives in the great book of saints known as Cotton Vespasian A. xiv. It was copied by at least nine scribes in the last third of the twelfth century, most likely in the Benedictine priory of Monmouth, and the Welsh scholar Sir John Price later wrote his notes in it.[[cite:ps-cadog,saints-vesp]]",
    "## The saint of the stags",
    "The story of Cadog tells how his uncle, King Pawl of Penychen, gave him a marshy valley. An old grey boar had its lair there, and where the boar turned three times to watch him, Cadog marked the places for his church, his refectory and his dormitory: this was the beginning of the famous monastery of Llancarfan. Later, when his monks were dragging timber from the woods to rebuild it, two stags came out of the forest to help them, which is said to be why the stream is called Nant Carfan, the Stag Brook.[[cite:g28-bg-cadog,g28-gray-cadog]]",
    "As a boy he was sent to learn from Tathyw at Caerwent, and later he studied for three years in Ireland and with Bachan, a master who had come from Italy. Churches bear his name in Cornwall, Brittany, Anglesey and Scotland, as far as Cambuslang on the Clyde. In Brittany he settled on an island in the lagoon behind the Passage of Etel, where his chapel still keeps the ‘Lit de S. Cadou’ and a granite causeway, said to be his work, joins it to the shore.[[cite:g38-bg-cadog,g28-bg-cadog,ps-cadog]]",
    "The later Welsh Triads name him with Illtud and Peredur as one of the three knights of Arthur’s court who kept the Grail, and as Catwg Ddoeth, Cadog the Wise, his sayings were gathered into the Myvyrian Archaiology.[[cite:g45-lbs-cadog,g28-bg-cadog]]",
    "## Llancarfan",
    "Llancarfan, near Barry in the Vale of Glamorgan, was the chief clas of Saint Cadog, a match in wealth and dignity for Llanilltud Fawr; its abbot ruled a community of thirty-six canons, with a priest, a teacher, a sexton and three keepers of holy relics. In his Life of Gildas, Caradog of Llancarfan tells that the gospel book Gildas had copied there was still kept, about 1150, in the church of St Cadog, covered all over with gold and silver, and that the Welsh swore their oaths on it. Viking raiders plundered Llancarfan in 988, and when the Normans took Morgannwg, Robert fitz Hamon kept its lands in his own hands.[[cite:g45-lloyd1-carfan,g45-lbs-cadog,g28-gray-cadog,g45-lloyd2-fitzhamon]]",
    "In the twelfth century Caradog of Llancarfan, a Welsh man of letters of Geoffrey of Monmouth’s day, wrote a Life of Gildas and another Life of Cadog. In the church today are rare wall paintings of the fifteenth century, found when experts looked into a thin red line of paint on the wall; among them are a huge Saint George and the Dragon and the Seven Deadly Sins, and they were unveiled to the public in 2013.[[cite:pm-caradog-dwb,g38-bbc-llancarfan]]",
], cy=[
    "## Y llyfr a’i gopi",
    "Buchedd Cadog gan Lifris yw’r hwyaf a’r bwysicaf o’r bucheddau yn y llyfr mawr o saint a elwir Cotton Vespasian A. xiv. Fe’i copïwyd gan o leiaf naw ysgrifydd yn nhraean olaf y ddeuddegfed ganrif, ym mhriordy Benedictaidd Trefynwy yn ôl pob tebyg, ac ysgrifennodd yr ysgolhaig o Gymro Syr John Prys ei nodiadau ynddo wedyn.[[cite:ps-cadog,saints-vesp]]",
    "## Sant y ceirw",
    "Mae stori Cadog yn adrodd sut y rhoddodd ei ewythr, y Brenin Pawl o Benychen, ddyffryn corsiog iddo. Roedd gwâl hen faedd llwyd yno, a lle trodd y baedd dair gwaith i edrych arno, nododd Cadog fannau ei eglwys, ei ffreutur a’i hundy: dyna ddechrau mynachlog enwog Llancarfan. Yn ddiweddarach, pan oedd ei fynachod yn llusgo coed o’r goedwig i’w hailadeiladu, daeth dau garw allan o’r goedwig i’w helpu, a dyna pam, meddir, y gelwir y nant yn Nant Carfan, nant y ceirw.[[cite:g28-bg-cadog,g28-gray-cadog]]",
    "Yn fachgen fe’i hanfonwyd i ddysgu gan Tathyw yng Nghaer-went, ac yn ddiweddarach astudiodd am dair blynedd yn Iwerddon a chyda Bachan, athro a ddaethai o’r Eidal. Mae eglwysi yn dwyn ei enw yng Nghernyw, Llydaw, Môn a’r Alban, hyd at Cambuslang ar lan afon Clud. Yn Llydaw ymsefydlodd ar ynys yn y morlyn y tu ôl i Fwlch Etel, lle mae ei gapel yn dal i gadw’r ‘Lit de S. Cadou’, a sarn o wenithfaen, a briodolir iddo ef, yn ei chysylltu â’r lan.[[cite:g38-bg-cadog,g28-bg-cadog,ps-cadog]]",
    "Mae’r Trioedd Cymreig diweddarach yn ei enwi gydag Illtud a Pheredur yn un o dri marchog llys Arthur a gadwai’r Greal, ac fel Catwg Ddoeth casglwyd ei ddywediadau i’r Myvyrian Archaiology.[[cite:g45-lbs-cadog,g28-bg-cadog]]",
    "## Llancarfan",
    "Llancarfan, ger y Barri ym Mro Morgannwg, oedd prif glas Sant Cadog, yn gyfartal o ran cyfoeth ac urddas â Llanilltud Fawr; roedd ei abad yn rheoli cymuned o 36 o ganoniaid, gydag offeiriad, athro, sacristan a thri cheidwad creiriau sanctaidd. Yn ei Fuchedd Gildas mae Caradog o Lancarfan yn dweud bod y llyfr efengylau a gopïodd Gildas yno yn dal i gael ei gadw, tua 1150, yn eglwys Sant Cadog, wedi’i orchuddio drosto ag aur ac arian, a bod y Cymry’n tyngu eu llwon arno. Anrheithiodd Llychlynwyr Lancarfan yn 988, a phan gipiodd y Normaniaid Forgannwg, cadwodd Robert fitz Hamon ei thiroedd yn ei law ei hun.[[cite:g45-lloyd1-carfan,g45-lbs-cadog,g28-gray-cadog,g45-lloyd2-fitzhamon]]",
    "Yn y ddeuddegfed ganrif ysgrifennodd Caradog o Lancarfan, llenor o Gymro yn oes Sieffre o Fynwy, Fuchedd Gildas a Buchedd arall i Gadog. Yn yr eglwys heddiw mae paentiadau wal prin o’r bymthegfed ganrif, a ddarganfuwyd pan aeth arbenigwyr i ymchwilio i linell denau goch o baent ar y wal; yn eu plith mae llun anferth o Sant Siôr a’r Ddraig a llun o’r Saith Pechod Marwol, a dadorchuddiwyd hwy i’r cyhoedd yn 2013.[[cite:pm-caradog-dwb,g38-bbc-llancarfan]]",
])
