"""Abaty Llandudoch, St Dogmaels Abbey: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026: "add all
the cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is "st-dogmaels-abbey".
This text takes the place of the older LONG["st-dogmaels-abbey"] (place_long_medieval_d.py), which is folded in here; its
CITES stay where they were.

New sources, prefix sdg- (read 15 Dec 2026): Samuel Lewis, A Topographical Dictionary of Wales (1849), "Dogmael's, St.",
on British History Online; the Monastic Wales database's timeline for St Dogmaels; Coflein's record of the Sagranus
stone (NPRN 423575). House rules (EDITORIAL.md): Rhys ap Tewdwr and the Lord Rhys told proudly; never "Celts"."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["sdg-lewis"] = src(
    "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales (1849): Dogmael's, St. (St. Dogfael)",
    "Samuel Lewis, A Topographical Dictionary of Wales, British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales, British History Online",
    "A parish in the hundred of Kemmes, Pembrokeshire, a mile west of Cardigan, of 5,900 acres; in 987 the Danes, landing on "
    "this coast, plundered and burnt the church; in the reign of William Rufus, Llywelyn and Einion, sons of Cadifor ap "
    "Collwyn, with their uncle Einion ap Collwyn and Gruffudd ap Maredudd, advanced on St Dogmaels, where Rhys ap Tewdwr then "
    "lived, hoping to take him by surprise, but Rhys was ready, and in a hard-fought battle near the village the "
    "confederates were wholly defeated, Llywelyn and Einion falling in the fight; a monastery of the order of Tiron was begun "
    "here by Martin of Tours, who won the district of Kemmes, and completed by his son Robert fitz Martin in the reign of "
    "Henry I, dedicated to St Mary; its revenue at the Dissolution was £96 0s 2d, and it was granted to John Bradshaw, buried "
    "beneath the chancel under a stone reading ‘Hic jacet Johannes Bradshaw, Armiger, qui obiit ultimo die Maii, A.D. "
    "1588’; the buildings, in the early English style, were substantial and on a considerable scale, and the remains were "
    "part of the choir and transept and the refectory, turned into a barn; a stone about five and a half feet long, "
    "inscribed ‘…CRANI FILI CVNOTAMI’, had served as a footbridge over the stream through the village before being set in a "
    "wall near the church; the view takes in the Teifi to the sea, with Cardigan and its ancient bridge; a salmon fishery "
    "was worked in summer and a herring fishery in autumn and winter; one of the Cardigan fairs was held here; the church "
    "is dedicated to St Thomas.",
    "Plwyf yng nghantref Cemais, Sir Benfro, filltir i’r gorllewin o Aberteifi, o 5,900 erw; yn 987 ysbeiliodd a llosgodd "
    "y Daniaid, wedi glanio ar yr arfordir hwn, yr eglwys; yn nheyrnasiad William Rufus daeth Llywelyn ac Einion, meibion "
    "Cadifor ap Collwyn, gyda’u hewythr Einion ap Collwyn a Gruffudd ap Maredudd, i Landudoch, lle trigai Rhys ap Tewdwr "
    "bryd hynny, gan obeithio ei ddal yn ddiarwybod, ond roedd Rhys yn barod, ac mewn brwydr galed ger y pentref gorchfygwyd "
    "y cynghreiriaid yn llwyr, a syrthiodd Llywelyn ac Einion yn yr ymladd; dechreuwyd mynachlog o urdd Tiron yma gan Martin "
    "o Tours, a enillodd ardal Cemais, a’i chwblhau gan ei fab Robert fitz Martin yn nheyrnasiad Harri I, a’i chysegru i’r "
    "Santes Fair; ei hincwm adeg y Diddymu oedd £96 0s 2c, a rhoddwyd hi i John Bradshaw, a gladdwyd dan y gangell dan "
    "garreg yn darllen ‘Hic jacet Johannes Bradshaw, Armiger, qui obiit ultimo die Maii, A.D. 1588’; roedd yr adeiladau, "
    "yn null Seisnig cynnar, yn gadarn ac ar raddfa fawr, a’r gweddillion oedd rhan o’r côr a’r transept a’r ffreutur, a "
    "drowyd yn ysgubor; bu carreg tua phum troedfedd a hanner o hyd, ag arni ‘…CRANI FILI CVNOTAMI’, yn bont droed dros y "
    "nant drwy’r pentref cyn ei gosod mewn mur ger yr eglwys; mae’r olygfa’n cynnwys y Teifi hyd y môr, gydag Aberteifi a’i "
    "hen bont; gweithid pysgodfa eogiaid yn yr haf a physgodfa benwaig yn yr hydref a’r gaeaf; cynhelid un o ffeiriau "
    "Aberteifi yma; cysegrwyd yr eglwys i Sant Tomos.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp304-317")

CITES["sdg-mw"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: St Dogmaels (Abbey), timeline",
    "Monastic Wales database", "Cronfa ddata Monastic Wales",
    "Tironensian, dedicated to the Virgin Mary, diocese of St Davids, lordship of Cemais; founded as a priory about 1113; "
    "1118 permission granted to raise it to an abbey; 1120 made an abbey; 1138 looted by mercenaries; 1150–1157 extensive "
    "building; 1188 Gerald of Wales and Archbishop Baldwin stayed; 1246 Henry III granted twenty marks for the fabric of the "
    "church; the Taxatio of about 1291 valued it at £58 11s 4d; 1296 the abbot and convent asked leave to receive rents in "
    "Cardigan; 1318 they complained of excessive clerical taxation; 1320 they asked the king to confirm the church of "
    "Maenclochog to them; about 1349 numbers fell through the Black Death; 1402 visitation by the bishop of St Davids; 16 "
    "July 1504 a visitation; the Valor Ecclesiasticus of about 1535 gave a net income of £87 8s 6d; abbots named include "
    "Walter of St Dogmaels and William Here.",
    "Tironaidd, wedi’i gysegru i’r Forwyn Fair, esgobaeth Tyddewi, arglwyddiaeth Cemais; sefydlwyd yn briordy tua 1113; 1118 "
    "caniatâd i’w ddyrchafu’n abaty; 1120 yn abaty; 1138 ysbeiliwyd gan hurfilwyr; 1150–1157 llawer o adeiladu; 1188 "
    "arhosodd Gerallt Gymro a’r Archesgob Baldwin; 1246 rhoddodd Harri III ugain marc at adeiladwaith yr eglwys; prisiodd y "
    "Taxatio tua 1291 ef yn £58 11s 4c; 1296 gofynnodd yr abad a’r cwfaint am ganiatâd i dderbyn rhenti yn Aberteifi; 1318 "
    "cwynasant am drethi clerigol gormodol; 1320 gofynasant i’r brenin gadarnhau eglwys Maenclochog iddynt; tua 1349 "
    "lleihaodd y nifer oherwydd y Pla Du; 1402 ymweliad gan esgob Tyddewi; 16 Gorffennaf 1504 ymweliad; rhoddodd y Valor "
    "Ecclesiasticus tua 1535 incwm clir o £87 8s 6c; ymhlith yr abadau a enwir mae Walter o Landudoch a William Here.",
    url="https://monasticwales.org/site/20")

CITES["sdg-coflein-sagranus"] = src(
    "Coflein", "Coflein", "Sagranus Stone, St Thomas’s Church, St Dogmaels (NPRN 423575)",
    "Royal Commission on the Ancient and Historical Monuments of Wales, Coflein",
    "Comisiwn Brenhinol Henebion Cymru, Coflein",
    "A fifth-century pillar stone inscribed in Latin and in ogham, now inside St Thomas’s church; first noted in 1693, when "
    "it stood in the ruins of the abbey; before 1858 it had served as a gatepost and as a footbridge over a nearby stream; "
    "in 1858 it was built into a wall beside the Vicarage, and it was moved to its present place before 1917; it bears the "
    "first ogam inscription to be read in Wales and helped to give the key to the ogam alphabet.",
    "Maen o’r bumed ganrif ag arysgrif yn Lladin ac mewn ogam, bellach y tu mewn i eglwys Sant Tomos; fe’i nodwyd gyntaf yn "
    "1693, pan safai yn adfeilion yr abaty; cyn 1858 bu’n bost llidiart ac yn bont droed dros nant gerllaw; yn 1858 fe’i "
    "codwyd i mewn i fur wrth y Ficerdy, a’i symud i’w le presennol cyn 1917; arni mae’r arysgrif ogam gyntaf i’w darllen yng "
    "Nghymru, a helpodd i roi’r allwedd i’r wyddor ogam.",
    url="https://coflein.gov.uk/en/site/423575")


CITES["sdg-cadw-visit"] = src(
    "Cadw", "Cadw", "St Dogmaels Abbey and Coach House: visiting",
    "Cadw, the Welsh Government's historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru",
    "Founded in 1120 on the site of an earlier pre-Norman church; parts of the church and cloister are 12th-century, the "
    "tall west and north walls of the nave 13th-century, the north doorway of 14th-century decoration, and the north "
    "transept of the Tudor period; the Coach House museum and visitor centre shows objects from several centuries of "
    "Christian life and a computer reconstruction of the abbey at its 15th-century height, with an audio tour, exhibition "
    "and video; open all year in reasonable daylight hours, free entry, free car park within 100 metres of the ruins, "
    "postcode SA43 3DX, reached from Cardigan by the B4546, with National Cycle Network Route 82 passing the site.",
    "Sefydlwyd yn 1120 ar safle eglwys gynharach cyn y Normaniaid; mae rhannau o’r eglwys a’r clwysty o’r 12fed ganrif, "
    "muriau uchel gorllewinol a gogleddol corff yr eglwys o’r 13eg, y drws gogleddol ag addurn o’r 14eg ganrif, a’r "
    "transept gogleddol o gyfnod y Tuduriaid; mae amgueddfa a chanolfan ymwelwyr y Tŷ Coets yn dangos gwrthrychau o sawl "
    "canrif o fywyd Cristnogol ac ail-greu cyfrifiadurol o’r abaty ar ei anterth yn y 15fed ganrif, gyda thaith sain, "
    "arddangosfa a fideo; ar agor drwy’r flwyddyn yng ngolau dydd ar adegau rhesymol, mynediad am ddim, maes parcio am ddim "
    "o fewn 100 metr i’r adfeilion, cod post SA43 3DX, o Aberteifi ar hyd y B4546, a Llwybr 82 y Rhwydwaith Beicio "
    "Cenedlaethol yn mynd heibio i’r safle.",
    url="https://cadw.gov.wales/visit/places-to-visit/st-dogmaels-abbey-and-coach-house")


LONG["st-dogmaels-abbey"] = dict(
    en=[
        "Abaty Llandudoch, St Dogmaels Abbey, stands just south of the last bend of the Teifi, about a mile before the river "
        "reaches the sea at Poppit Sands. Its ruins span four centuries of monastic life, and they stand on holy ground far "
        "older than the abbey itself: the church of Saint Dogfael, raided from the sea, fought over by kings, and home to the "
        "stone that helped scholars to read ogham.[[cite:d1s-coflein-stdog,d1s-cadw-stdog,sdg-coflein-sagranus]]",
        "|| Early church | Llandudoch, recorded in the 10th century[[cite:d1s-coflein-stdog]]",
        "|| Priory, then abbey | About 1113; an abbey from 1120[[cite:t3e-monasticwales-stdogmaels,d1s-cadw-stdog]]",
        "|| Order | Tiron, a reformed Benedictine order from France[[cite:d1s-coflein-stdog,g62-lbs-dogfael]]",
        "|| Dedicated | To St Mary[[cite:sdg-lewis,sdg-mw]]",
        "|| Closed | 24 February 1537[[cite:g11-mw-stdog]]",
        "|| National record | Coflein NPRN 94164[[cite:d1s-coflein-stdog]]",
        "## Dogfael’s Church",
        "The Welsh name, Llandudoch, is the name of the old church. St Dogmaels is the English form of Dogfael, the saint to "
        "whom it was dedicated.[[cite:b3e-morgan-stdogmaels]] The Welsh genealogies make Dogfael a son of Ithel ap Ceredig ap "
        "Cunedda Wledig, one of the three saintly families of Wales. No Life of him survives, but his churches show that his "
        "work lay almost all in Pembrokeshire: Llandudoch, Capel Degwel in the same parish, St Dogwells, Mynachlog-ddu and "
        "Meline, with Llanddogwel in Anglesey as the one exception.[[cite:ps-dogfael,g62-lbs-dogfael]]",
        "The saints’ Lives place Tydecho and Tegfan with Dogfael at Llandudoch, and his name travelled to Brittany too, where he "
        "is the patron of Saint-Domineuc and is called on to help little children to walk. His feast is kept on 31 October in "
        "many Welsh calendars. The Lives of the British Saints says that, though so little is known of him, he must have been "
        "a person of real importance in his day.[[cite:g62-lbs-dogfael,ps-dogfael]]",
        "## The Stones of Llandudoch",
        "Coflein, the national record of the historic environment of Wales, places the abbey ruins inside the "
        "early monastery of Llandudoch, which the abbey’s own foundation charter of the 12th century called the old "
        "church.[[cite:d1s-coflein-stdog]] Coflein reads the curving road and boundaries north of the abbey as the line of that older "
        "precinct, and a curving bank to the south has been found by geophysical survey. Coflein names Caerau Gaer as the "
        "first site of the early church, before it moved here.[[cite:d1s-coflein-stdog]]",
        "Five early medieval carved stones have been found in the abbey grounds, and two more at nearby Bryngwyn Farm. They "
        "mark a church here from the 6th century onwards.[[cite:d1s-coflein-stdog]]",
        "## The Key to Ogham",
        "The most famous is the Sagranus stone, of the 5th or 6th century, which now stands at the west end of St Thomas’s "
        "church beside the ruins.[[cite:g06-cadw-lb-stthomas,sdg-coflein-sagranus]] It carries the same name twice: in Latin, "
        "SAGRANI FILI CVNOTAMI, and in ogham, SAGRAGNI MAQI CUNATAMI, ‘of Sagranus son of Cunotamus’. Because the two could be "
        "read side by side, it helped scholars to read ogham, and Graves compared it to the Rosetta Stone.[[cite:st-sagranus]] "
        "Coflein records that it carries the first ogham inscription to be read in Wales, and that it helped give the key to "
        "the whole ogham alphabet.[[cite:sdg-coflein-sagranus]]",
        "The stone had a hard life before its fame. It was first noted in 1693, standing in the ruins of the abbey. Later it "
        "served as a gatepost, and then as a footbridge over the little stream that runs through the village; Samuel Lewis "
        "gave its length as about five and a half feet.[[cite:sdg-coflein-sagranus,sdg-lewis]] In 1858 it was built into a "
        "wall beside the Vicarage, the same year it was shown to the Cambrian Archaeological Association at Rhyl, and before "
        "1917 it was brought into the church, where it stands today.[[cite:sdg-coflein-sagranus,st-sagranus]]",
        "-> story-stones.html | The early stones of Wales",
        "## Raiders and Kings",
        "Llandudoch was a rich and famous church. In 987, Brut y Tywysogion tells, raiders from the sea laid waste Llanbadarn, "
        "Mynyw, Llanilltud, Llancarfan and Llandudoch.[[cite:t3e-brut-llandudoch]] Lewis wrote that the raiders landed on this "
        "coast and plundered and burnt the church; Coflein, which dates the attack to 988, reads it as a sign that the "
        "community here was a wealthy one.[[cite:sdg-lewis,d1s-coflein-stdog]]",
        "In 1091 Rhys ap Tewdwr, king of Deheubarth, fought Gruffudd ap Maredudd near Llandudoch and won the "
        "day.[[cite:bt5-brut-1093,t3e-brut-llandudoch]] Lewis tells the story more fully. Rhys was living at Llandudoch when "
        "Gruffudd, with Llywelyn and Einion, the sons of Cadifor ap Collwyn, and their uncle Einion ap Collwyn, marched on the "
        "place hoping to take him by surprise. Rhys was ready for them, and in a hard-fought battle near the village his "
        "enemies were wholly defeated, Llywelyn and Einion falling in the fight.[[cite:sdg-lewis]] Two years later Rhys fell "
        "in Brycheiniog, and the Brut mourned him with the words ‘then fell the kingdom of the Britons’. About the calends of "
        "July that year, it adds, the French came into Dyfed and Ceredigion and fortified the castles.[[cite:bt5-brut-1093]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, king of Deheubarth",
        "## Robert fitz Martin and the Monks of Tiron",
        "After the Normans came into north Pembrokeshire, Robert fitz Martin took the court of Cuhelyn at Nevern in 1108–10 "
        "and made it the head of his barony of Cemais.[[cite:g74-coflein-nevcastle]] About 1113 he gave the ancient church of "
        "Dogfael at Llandudoch to the abbey of Tiron in France, for a prior and twelve monks.[[cite:t3e-monasticwales-stdogmaels]] "
        "Coflein and Cadw’s listing give the founding of the abbey of St Mary as 1115, by the FitzMartin family, and Lewis "
        "recorded the older account that Robert’s father, Martin of Tours, began the work and Robert finished it in the reign "
        "of Henry I.[[cite:d1s-coflein-stdog,g06-cadw-lb-stdogabbey,sdg-lewis]]",
        "-> place-nanhyfer.html | Nevern, Nanhyfer",
        "Tiron was an order of reformed Benedictines.[[cite:g62-lbs-dogfael]] Its founder, Bernard, had been abbot of "
        "Saint-Cyprien at Poitiers before he became a hermit again and founded the monastery of Tiron, on land given by "
        "Rotrou, Count of Perche, becoming its first abbot. Tiron grew into the head of an order with eleven abbeys, four of "
        "them in Britain, and more than a hundred priories, and every year their heads met in a general chapter at "
        "Tiron.[[cite:n217-nce-bernard,n217-prit-stdog]] Permission to raise the house at Llandudoch to "
        "an abbey was given in 1118, and it became an abbey in 1120.[[cite:sdg-mw,t3e-monasticwales-stdogmaels]] The early "
        "years were not all peace: in 1138 the abbey was looted by mercenaries. Even so, there was a great deal of building in "
        "the 1150s.[[cite:sdg-mw,t3e-monasticwales-stdogmaels]] The abbey had daughter houses of its own: Caldey, Pill and "
        "Glascarreg in Wexford, across the sea in Ireland.[[cite:t3e-monasticwales-stdogmaels,d1s-coflein-stdog]]",
        "Caldey was a holy island long before the monks of Tiron came. The oldest Life of Samson, of the 7th century, links "
        "Saint Dyfrig with it, and a stone found there in 1810 carries an ogham inscription and a later Latin prayer for the "
        "soul of Catuoconus.[[cite:ps-dyfrig,st-caldey]] At Pill, at the head of Hubberston Pill on Milford Haven, the lord of "
        "Pill and Roch founded a Tironian priory in the late 12th century. Hubberston church and the old chapel of St Catherine, beneath "
        "modern Milford Haven, belonged to it, and at the Dissolution the priory passed to the Barlows of Slebech.[[cite:t3b-heneb-pill]]",
        "## Gerald and the Lord Rhys",
        "In 1188 Archbishop Baldwin and Gerald of Wales came this way, preaching the Crusade. Gerald wrote that they slept that "
        "night in the monastery of St Dogmael, where, as well as the next day at Cardigan, they were handsomely entertained by Prince "
        "Rhys.[[cite:g11-gerald-stdogmael]]",
        "On the Cemais side of the river, not far from the bridge, with the people gathered and the Lord Rhys and his sons "
        "Maelgwn and Gruffudd there, the archbishop and the archdeacon preached, and many took the cross. One was the only son "
        "of an aged mother, who thanked Christ for giving her a son worthy of his service.[[cite:t3b-gerald-cardigan]] The "
        "people marked out a site for a chapel on the green, its altar to stand where the archbishop had stood, and a field "
        "near the end of the bridge was still called Park y Cappel, the Chapel Field, in Colt Hoare’s day.[[cite:ct-gerald-1188]]",
        "Gerald also praised the Teifi, which he said had the finest salmon of any river in Wales.[[cite:t3b-gerald-cardigan]] "
        "It was, he added, the only river in Wales or England that still had beavers.[[cite:ct-gerald-1188]]",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "Three years later, in 1191, the Lord Rhys took back Cemais itself. In 1195 Hywel Sais destroyed the castle at Nevern "
        "to keep it from the Normans, and after Rhys died in 1197 William fitz Martin won the land again and built a new castle "
        "and town at Newport instead.[[cite:g03-heneb-newport,g74-coflein-nevcastle]] Nevern had changed hands several times "
        "between the Lord Rhys and William fitz Martin from 1155, and the princes of Gwynedd came to Cemais too: Llywelyn ab "
        "Iorwerth destroyed the castle at Newport in 1215, and Llywelyn ap Gruffudd razed it again in 1257. Through all these "
        "wars the monks of Llandudoch kept their house by the river.[[cite:g74-coflein-nevcastle,g03-heneb-newport,t3e-monasticwales-stdogmaels]]",
        "## The Abbey Church",
        "The church was begun in the early 1100s as an aisled church with a rounded east end and chapels off its transepts. In "
        "the 1200s it was given a longer east end over a small crypt, and in the early 1300s a new west "
        "end.[[cite:t3e-cadw-stdogmaels-detail]] Parts of the church and of the cloister still show that first 12th-century work.[[cite:sdg-cadw-visit]] In 1246 King Henry III gave twenty marks towards the fabric of the "
        "church.[[cite:sdg-mw]] The tall west and north walls of the nave still stand, with a fine north doorway of 14th-century "
        "decoration.[[cite:d1s-cadw-stdog]]",
        "Early in the 1500s the north transept was given a fan vault.[[cite:t3e-cadw-stdogmaels-detail,d1s-coflein-stdog]] South "
        "of the church lie the monastic buildings, and to the south-east a detached building of the late 1200s, taken for the "
        "infirmary or its chapel, still keeps three walls and part of its vault.[[cite:d1s-coflein-stdog,t3e-cadw-stdogmaels-detail]] "
        "Several incised stones are gathered in the ruins.[[cite:g06-cadw-lb-stdogabbey]]",
        "## Lands, Chapels and the Mill",
        "The abbey had its own dependent churches, chapelries and grange chapels, and two of them were pilgrimage "
        "chapels.[[cite:d1s-coflein-stdog]] Capel Degwel, in Cwm Degwel, was a pilgrimage chapel of Dogfael "
        "himself.[[cite:g62-lbs-dogfael]] The abbots held the manor of the whole parish, formally set up after about 1100, out to the cliffs of Cemaes Head and "
        "the sands of Poppit at the mouth of Cwm yr Esgyr.[[cite:g06-heneb-cippyn]] Lewis gave the parish 5,900 acres, and part "
        "of Cardigan itself, the hamlet of Bridge-End, lay inside it.[[cite:sdg-lewis]] In 1296 the abbot and convent asked leave to receive rents in Cardigan, and in 1320 they "
        "asked the king to confirm to them the church of Maenclochog.[[cite:sdg-mw]]",
        "Cadw’s listing links Y Felin, about a hundred metres from the ruins, with the site of the abbey mill. The present mill was rebuilt "
        "in 1825 and restored in 1981, with a sixteen-foot water wheel.[[cite:g06-cadw-lb-yfelin]]",
        "## The Silver Harp",
        "The abbey kept an honour from the old Welsh world. Richard Fenton wrote in 1811 that the lords of Cemais held the "
        "patronage of the bards and the gift of the silver harp, and that when the lord was away the harp was kept by his "
        "monastery of St Dogmaels, the abbot standing for him at the eisteddfod.[[cite:n217-fenton-stdog]] Fenton also saw two "
        "canopied recesses in the choir that had once held the effigies of the founder and his son, and he recorded that the "
        "first monastery stood in a field near the Caerau, a mile away, still called Yr Hen Fynachlog, the Old "
        "Monastery.[[cite:n217-fenton-stdog]]",
        "Emily Pritchard, the abbey’s historian, named its two pilgrimage chapels as Chappell Cranok and Chappell Degwel, and "
        "they served too for solemn processions on holy days.[[cite:n217-prit-stdog]]",
        "## Wealth and Hard Times",
        "The Taxatio of about 1291 valued the abbey at £58 11s 4d. In 1318 its monks complained that the clerical taxes laid on "
        "them were too heavy, and about 1349 the Black Death cut their numbers.[[cite:sdg-mw]] The bishops of St Davids kept "
        "watch over the house: one came on visitation in 1402, and another visitation was made on 16 July "
        "1504.[[cite:sdg-mw]] On the eve of the Dissolution the Valor Ecclesiasticus of about 1535 gave the abbey a net income of "
        "£87 8s 6d.[[cite:sdg-mw]]",
        "## The End of the Abbey",
        "In 1534 the community was the abbot, William Here, and eight monks, and they subscribed to the Act of Supremacy. The "
        "house was closed on 24 February 1537, under the Act of Suppression of 1536.[[cite:g11-mw-stdog]] The abbey was sold "
        "to John Bradshaw of Presteigne, whose descendants lived there for several generations.[[cite:n217-prit-stdog,n217-fenton-stdog]] He died on the last day of May 1588 and was buried beneath the chancel, "
        "under a stone that says so in Latin.[[cite:sdg-lewis]]",
        "Life went on around the ruins. When Lewis described the parish in 1849 the remains of the church were part of the "
        "choir and transept, and the monks’ refectory had been turned into a barn.[[cite:sdg-lewis]] The village lived by the "
        "river: a salmon fishery was worked in summer and a herring fishery in autumn and winter, and one of the Cardigan "
        "fairs was held here.[[cite:sdg-lewis]] In Elizabeth’s time St Dogmaels had been a corporation of 105 houses governed "
        "by a portreeve, a village chiefly of fishermen.[[cite:n217-fenton-stdog]] Pritchard saw them still at work, two men "
        "in coracles paddling down the river with a net spread between them, near where the Bryan meets the Teifi.[[cite:n217-prit-stdog]]",
        "St Thomas’s church was built just north of the ruins in 1848–52, and Cadw’s listing reads its brass lectern as the angel of "
        "Revelation who set one foot on the sea and one on the land, for the sea and river ways of the people of St "
        "Dogmaels.[[cite:g06-cadw-lb-stthomas,t3e-cadw-stdogmaels-detail]]",
        "## Visiting St Dogmaels",
        "The abbey ruins are in the care of Cadw. Beside them the restored Coach House is a museum and visitor centre, run "
        "independently, which tells the story of Christian life here and shows a computer reconstruction of the abbey at its "
        "height in the 15th century.[[cite:d1s-cadw-stdog,g11-mw-stdog]] Start at the tall west front and walk along the north "
        "wall of the nave to the 14th-century doorway, then on to the Tudor north transept, where the fan vault was "
        "put up, and the crypt walls at the east end.[[cite:d1s-cadw-stdog,d1s-coflein-stdog]] Then go next door into St Thomas’s "
        "church to see the Sagranus stone, and down the lane to Y Felin.[[cite:g06-cadw-lb-stthomas,g06-cadw-lb-yfelin]]",
        "Entry is free, the abbey is open at any reasonable time in daylight, and there is a free car park within 100 metres of "
        "the ruins; the Coach House also has an exhibition, a video and an audio tour, and National Cycle Network Route 82 "
        "passes the gate.[[cite:sdg-cadw-visit]] St Dogmaels is also where Jane Davidson, as environment minister, opened a "
        "half-mile path joining the Pembrokeshire and Ceredigion coast paths into one walk of 250 miles from Amroth to "
        "Ynyslas.[[cite:g06-bbc-coastlink]] From the abbey the view runs down the Teifi to the sea, with "
        "Cardigan and its old bridge upstream, the view Lewis praised in 1849.[[cite:sdg-lewis]]",
        "From Dogfael’s church and the stone of Sagranus, through the Danish raid and the victory of Rhys ap Tewdwr, to the "
        "monks of Tiron, the night Gerald spent here as the Lord Rhys’s guest and the fan vault of the last abbots, "
        "Llandudoch has been holy ground for some fifteen centuries. The walls of St Mary’s abbey still stand high above the "
        "last bend of the Teifi, with the old stone that helped unlock ogham beside them.[[cite:d1s-coflein-stdog,sdg-coflein-sagranus]]",
        "-> town-st-dogmaels.html | St Dogmaels, Llandudoch",
        "-> town-cardigan.html | Cardigan, Aberteifi",
        "-> person-dogfael.html | Saint Dogfael",
        "-> person-tydecho.html | Saint Tydecho",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Saif Abaty Llandudoch ychydig i’r de o dro olaf afon Teifi, tua milltir cyn i’r afon gyrraedd y môr ger Traeth "
        "Poppit. Mae ei adfeilion yn rhychwantu pedair canrif o fywyd mynachaidd, ac maent yn sefyll ar dir sanctaidd sy’n "
        "llawer hŷn na’r abaty ei hun: eglwys Dogfael Sant, a ysbeiliwyd o’r môr, yr ymladdodd brenhinoedd drosti, ac a fu’n "
        "gartref i’r garreg a helpodd ysgolheigion i ddarllen ogam.[[cite:d1s-coflein-stdog,d1s-cadw-stdog,sdg-coflein-sagranus]]",
        "|| Eglwys gynnar | Llandudoch, a gofnodwyd yn y 10fed ganrif[[cite:d1s-coflein-stdog]]",
        "|| Priordy, yna abaty | Tua 1113; yn abaty o 1120[[cite:t3e-monasticwales-stdogmaels,d1s-cadw-stdog]]",
        "|| Urdd | Tiron, urdd Fenedictaidd ddiwygiedig o Ffrainc[[cite:d1s-coflein-stdog,g62-lbs-dogfael]]",
        "|| Cysegrwyd | I’r Santes Fair[[cite:sdg-lewis,sdg-mw]]",
        "|| Cau | 24 Chwefror 1537[[cite:g11-mw-stdog]]",
        "|| Cofnod cenedlaethol | Coflein NPRN 94164[[cite:d1s-coflein-stdog]]",
        "## Eglwys Dogfael",
        "Enw’r hen eglwys yw’r enw Cymraeg, Llandudoch. Ffurf Saesneg ar enw Dogfael, y sant y cysegrwyd hi iddo, yw St "
        "Dogmaels.[[cite:b3e-morgan-stdogmaels]] Yn ôl yr achau Cymreig roedd Dogfael yn fab i Ithel ap Ceredig ap Cunedda "
        "Wledig, un o dri llwyth saint Cymru. Nid oes buchedd iddo wedi goroesi, ond mae ei eglwysi’n dangos mai yn Sir Benfro "
        "y bu bron y cyfan o’i waith: Llandudoch, Capel Degwel yn yr un plwyf, Llandogwel, Mynachlog-ddu a Meline, gyda "
        "Llanddogwel ym Môn yr unig eithriad.[[cite:ps-dogfael,g62-lbs-dogfael]]",
        "Mae bucheddau’r saint yn gosod Tydecho a Thegfan gyda Dogfael yn Llandudoch, a theithiodd ei enw i Lydaw hefyd, lle mae’n nawddsant "
        "Saint-Domineuc ac y gelwir arno i helpu plant bach i gerdded. Cedwir ei ŵyl ar 31 Hydref mewn llawer o galendrau "
        "Cymru. Medd The Lives of the British Saints, er mor brin yw’r hyn a wyddom amdano, fod yn rhaid ei fod yn ŵr o bwys "
        "mawr yn ei ddydd.[[cite:g62-lbs-dogfael,ps-dogfael]]",
        "## Meini Llandudoch",
        "Yn ôl Coflein, cofnod cenedlaethol amgylchedd hanesyddol Cymru, mae adfeilion yr abaty o fewn hen fynachlog "
        "Llandudoch, a alwyd yn hen eglwys yn siarter sefydlu’r abaty ei hun yn y 12fed ganrif.[[cite:d1s-coflein-stdog]] "
        "Mae Coflein yn darllen y ffordd grom a’r ffiniau i’r gogledd o’r abaty fel llinell yr hen glostir, a chafwyd clawdd crwm "
        "i’r de drwy arolwg geoffisegol. Mae Coflein yn enwi Caerau Gaer fel safle cyntaf yr eglwys gynnar, cyn iddi symud "
        "yma.[[cite:d1s-coflein-stdog]]",
        "Cafwyd pum carreg gerfiedig o’r oesoedd canol cynnar ar dir yr abaty, a dwy arall ar Fferm Bryngwyn gerllaw. Maent yn "
        "dangos bod eglwys yma o’r 6ed ganrif ymlaen.[[cite:d1s-coflein-stdog]]",
        "## Yr Allwedd i Ogam",
        "Yr enwocaf yw carreg Sagranus, o’r 5ed neu’r 6ed ganrif, sydd bellach yn sefyll ym mhen gorllewinol eglwys Sant Tomos "
        "wrth ymyl yr adfeilion.[[cite:g06-cadw-lb-stthomas,sdg-coflein-sagranus]] Mae’r un enw arni ddwywaith: yn Lladin, "
        "SAGRANI FILI CVNOTAMI, ac mewn ogam, SAGRAGNI MAQI CUNATAMI, ‘Sagranus fab Cunotamus’. Am fod modd darllen y ddau "
        "ochr yn ochr, helpodd ysgolheigion i ddarllen ogam, a chymharodd Graves hi â Charreg Rosetta.[[cite:st-sagranus]] "
        "Mae Coflein yn cofnodi mai arni hi y mae’r arysgrif ogam gyntaf i’w darllen yng Nghymru, a’i bod wedi helpu i roi’r "
        "allwedd i’r wyddor ogam gyfan.[[cite:sdg-coflein-sagranus]]",
        "Cafodd y garreg fywyd caled cyn ei bri. Fe’i nodwyd gyntaf yn 1693, yn sefyll yn adfeilion yr abaty. Yn ddiweddarach "
        "bu’n bost llidiart, ac yna’n bont droed dros y nant fach sy’n rhedeg drwy’r pentref; rhoddodd Samuel Lewis ei hyd yn "
        "tua phum troedfedd a hanner.[[cite:sdg-coflein-sagranus,sdg-lewis]] Yn 1858 fe’i codwyd i mewn i fur wrth y Ficerdy, "
        "yr un flwyddyn ag y’i dangoswyd i Gymdeithas Hynafiaethau Cymru yn y Rhyl, a chyn 1917 fe’i dygwyd i mewn i’r eglwys, "
        "lle saif heddiw.[[cite:sdg-coflein-sagranus,st-sagranus]]",
        "-> story-stones.html | Meini cynnar Cymru",
        "## Ysbeilwyr a Brenhinoedd",
        "Roedd Llandudoch yn eglwys gyfoethog ac enwog. Yn 987, medd Brut y Tywysogion, anrheithiodd ysbeilwyr o’r môr "
        "Lanbadarn, Mynyw, Llanilltud, Llancarfan a Llandudoch.[[cite:t3e-brut-llandudoch]] Ysgrifennodd Lewis i’r ysbeilwyr "
        "lanio ar yr arfordir hwn ac ysbeilio a llosgi’r eglwys; mae Coflein, sy’n dyddio’r ymosodiad i 988, yn ei weld yn "
        "arwydd bod y gymuned yma’n un gyfoethog.[[cite:sdg-lewis,d1s-coflein-stdog]]",
        "Yn 1091 ymladdodd Rhys ap Tewdwr, brenin y Deheubarth, â Gruffudd ap Maredudd ger Llandudoch ac ennill y "
        "dydd.[[cite:bt5-brut-1093,t3e-brut-llandudoch]] Mae Lewis yn adrodd yr hanes yn llawnach. Roedd Rhys yn byw yn "
        "Llandudoch pan ddaeth Gruffudd, gyda Llywelyn ac Einion, meibion Cadifor ap Collwyn, a’u hewythr Einion ap Collwyn, "
        "yn erbyn y lle gan obeithio ei ddal yn ddiarwybod. Roedd Rhys yn barod amdanynt, ac mewn brwydr galed ger y pentref "
        "gorchfygwyd ei elynion yn llwyr, a syrthiodd Llywelyn ac Einion yn yr ymladd.[[cite:sdg-lewis]] Ddwy flynedd wedyn "
        "syrthiodd Rhys ym Mrycheiniog, a galarodd y Brut amdano gyda’r geiriau ‘ac yna y syrthiodd teyrnas y "
        "Brytaniaid’. Tua chalan Gorffennaf y flwyddyn honno, ychwanega, daeth y Ffrancod i Ddyfed a Cheredigion a "
        "chadarnhau’r cestyll.[[cite:bt5-brut-1093]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, brenin y Deheubarth",
        "## Robert fitz Martin a Mynaich Tiron",
        "Wedi i’r Normaniaid ddod i ogledd Sir Benfro, cipiodd Robert fitz Martin lys Cuhelyn yn Nanhyfer yn 1108–10 a’i "
        "wneud yn ben ar ei farwniaeth yng Nghemais.[[cite:g74-coflein-nevcastle]] Tua 1113 rhoddodd hen eglwys Dogfael yn "
        "Llandudoch i abaty Tiron yn Ffrainc, i brior a deuddeg mynach.[[cite:t3e-monasticwales-stdogmaels]] Mae Coflein a "
        "rhestriad Cadw yn rhoi sefydlu abaty’r Santes Fair yn 1115, gan deulu FitzMartin, a chofnododd Lewis yr hanes hŷn "
        "mai tad Robert, Martin o Tours, a ddechreuodd y gwaith ac i Robert ei orffen yn nheyrnasiad Harri "
        "I.[[cite:d1s-coflein-stdog,g06-cadw-lb-stdogabbey,sdg-lewis]]",
        "-> place-nanhyfer.html | Nanhyfer",
        "Urdd o Fenedictiaid diwygiedig oedd Tiron.[[cite:g62-lbs-dogfael]] Bu ei sylfaenydd, Bernard, yn abad Saint-Cyprien "
        "yn Poitiers cyn mynd yn feudwy unwaith eto a sefydlu mynachlog Tiron, ar dir a roddwyd gan Rotrou, Iarll Perche, a "
        "dod yn abad cyntaf iddi. Tyfodd Tiron yn ben ar urdd ag un ar ddeg o abatai, pedwar ohonynt ym Mhrydain, a mwy na "
        "chant o briordai, a bob blwyddyn cyfarfyddai eu penaethiaid mewn cabidwl cyffredinol yn Tiron.[[cite:n217-nce-bernard,n217-prit-stdog]] Rhoddwyd caniatâd i ddyrchafu’r tŷ yn Llandudoch "
        "yn abaty yn 1118, a daeth yn abaty yn 1120.[[cite:sdg-mw,t3e-monasticwales-stdogmaels]] Nid heddwch i gyd oedd y "
        "blynyddoedd cynnar: yn 1138 ysbeiliwyd yr abaty gan hurfilwyr. Er hynny, bu llawer o adeiladu yn yr "
        "1150au.[[cite:sdg-mw,t3e-monasticwales-stdogmaels]] Roedd gan yr abaty ferch-dai ei hun: Ynys Bŷr, Pill a Glascarreg "
        "yn Wexford, dros y môr yn Iwerddon.[[cite:t3e-monasticwales-stdogmaels,d1s-coflein-stdog]]",
        "Roedd Ynys Bŷr yn ynys sanctaidd ymhell cyn i fynaich Tiron ddod. Mae Buchedd gynharaf Samson, o’r 7fed ganrif, yn "
        "cysylltu Dyfrig Sant â hi, ac ar garreg a gafwyd yno yn 1810 mae arysgrif ogam a gweddi Ladin ddiweddarach dros enaid "
        "Catuoconus.[[cite:ps-dyfrig,st-caldey]] Yn Pill, ym mhen Hubberston Pill ar Aberdaugleddau, sefydlodd arglwydd Pill a "
        "Roch briordy Tironaidd ddiwedd y 12fed ganrif. Perthynai eglwys Hubberston a hen gapel y Santes Catrin, dan "
        "Aberdaugleddau heddiw, iddo, ac adeg y Diddymu aeth y priordy i deulu Barlow o Slebets.[[cite:t3b-heneb-pill]]",
        "## Gerallt a’r Arglwydd Rhys",
        "Yn 1188 daeth yr Archesgob Baldwin a Gerallt Gymro y ffordd hon, yn pregethu’r Groesgad. Ysgrifennodd Gerallt iddynt "
        "gysgu’r noson honno ym mynachlog Llandudoch, lle cawsant groeso hael gan y Tywysog Rhys, "
        "fel y cawsant drannoeth yn Aberteifi.[[cite:g11-gerald-stdogmael]]",
        "Ar ochr Cemais i’r afon, heb fod ymhell o’r bont, a’r bobl wedi ymgasglu a’r Arglwydd Rhys a’i feibion Maelgwn a "
        "Gruffudd yno, pregethodd yr archesgob a’r archddiacon, a chymerodd llawer y groes. Un oedd unig fab hen fam, a "
        "ddiolchodd i Grist am roi iddi fab teilwng o’i wasanaeth.[[cite:t3b-gerald-cardigan]] Nododd y bobl safle i gapel ar y "
        "maes glas, a’i allor i sefyll lle safodd yr archesgob, ac yn nydd Colt Hoare gelwid cae ger pen y bont o hyd yn Parc y "
        "Capel.[[cite:ct-gerald-1188]]",
        "Canmolodd Gerallt afon Teifi hefyd, a chanddi, meddai, yr eogiaid gorau o holl afonydd Cymru.[[cite:t3b-gerald-cardigan]] "
        "Hi oedd, ychwanegodd, yr unig afon yng Nghymru neu Loegr a chanddi afancod o hyd.[[cite:ct-gerald-1188]]",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "Dair blynedd yn ddiweddarach, yn 1191, adenillodd yr Arglwydd Rhys Gemais ei hun. Yn 1195 dinistriodd Hywel Sais y "
        "castell yn Nanhyfer i’w gadw o afael y Normaniaid, ac wedi i Rhys farw yn 1197 enillodd William fitz Martin y tir yn "
        "ôl a chodi castell a thref newydd yn Nhrefdraeth yn lle hynny.[[cite:g03-heneb-newport,g74-coflein-nevcastle]] Bu "
        "Nanhyfer yn newid dwylo sawl tro rhwng yr Arglwydd Rhys a William fitz Martin o 1155 ymlaen, a daeth tywysogion "
        "Gwynedd i Gemais hefyd: dinistriodd Llywelyn ab Iorwerth y castell yn Nhrefdraeth yn 1215, a’i chwalu eto gan "
        "Lywelyn ap Gruffudd yn 1257. Drwy’r holl ryfeloedd hyn cadwodd mynaich Llandudoch eu tŷ ger yr afon.[[cite:g74-coflein-nevcastle,g03-heneb-newport,t3e-monasticwales-stdogmaels]]",
        "## Eglwys yr Abaty",
        "Dechreuwyd yr eglwys ddechrau’r 1100au yn eglwys ag eiliau, pen dwyreiniol crwn a chapeli oddi ar ei thranseptau. Yn "
        "y 1200au cafodd ben dwyreiniol hirach dros grypt bach, a dechrau’r 1300au ben gorllewinol "
        "newydd.[[cite:t3e-cadw-stdogmaels-detail]] Mae rhannau o’r eglwys a’r clwysty’n dangos y gwaith cyntaf hwnnw o’r 12fed ganrif o hyd.[[cite:sdg-cadw-visit]] Yn 1246 rhoddodd y Brenin Harri III ugain marc at adeiladwaith yr "
        "eglwys.[[cite:sdg-mw]] Mae muriau uchel gorllewinol a gogleddol corff yr eglwys yn dal i sefyll, gyda drws gogleddol "
        "cain ag addurn o’r 14eg ganrif.[[cite:d1s-cadw-stdog]]",
        "Ddechrau’r 1500au rhoddwyd cromen wyntyll i’r transept gogleddol.[[cite:t3e-cadw-stdogmaels-detail,d1s-coflein-stdog]] "
        "I’r de o’r eglwys mae’r adeiladau mynachaidd, ac i’r de-ddwyrain mae adeilad ar wahân o ddiwedd y 1200au, a gymerir yn glafdy neu "
        "ei gapel, sy’n dal i gadw tri mur a rhan o’i gromen.[[cite:d1s-coflein-stdog,t3e-cadw-stdogmaels-detail]] "
        "Casglwyd sawl carreg gerfiedig yn yr adfeilion.[[cite:g06-cadw-lb-stdogabbey]]",
        "## Tiroedd, Capeli a’r Felin",
        "Roedd gan yr abaty ei eglwysi, ei gapeliaethau a’i gapeli maenor ei hun, a dau ohonynt yn gapeli "
        "pererindod.[[cite:d1s-coflein-stdog]] Roedd Capel Degwel, yng Nghwm Degwel, yn gapel pererindod i Ddogfael ei "
        "hun.[[cite:g62-lbs-dogfael]] Yr abadau oedd yn dal maenor y plwyf cyfan, a sefydlwyd yn ffurfiol wedi tua 1100, hyd at glogwyni Pen Cemais a "
        "thywod Poppit wrth geg Cwm yr Esgyr.[[cite:g06-heneb-cippyn]] Rhoddodd Lewis 5,900 erw i’r plwyf, ac roedd rhan o "
        "Aberteifi ei hun, pentrefan Bridge-End, o’i fewn.[[cite:sdg-lewis]] Yn 1296 gofynnodd yr abad a’r cwfaint am ganiatâd i dderbyn rhenti yn Aberteifi, ac "
        "yn 1320 gofynasant i’r brenin gadarnhau iddynt eglwys Maenclochog.[[cite:sdg-mw]]",
        "Mae rhestriad Cadw yn cysylltu’r Felin, tua chan metr o’r adfeilion, â safle melin yr abaty. Ailgodwyd y felin bresennol yn 1825 a’i "
        "hadfer yn 1981, gydag olwyn ddŵr un droedfedd ar bymtheg.[[cite:g06-cadw-lb-yfelin]]",
        "## Y Delyn Arian",
        "Cadwodd yr abaty anrhydedd o’r hen fyd Cymreig. Ysgrifennodd Richard Fenton yn 1811 mai arglwyddi Cemais oedd yn dal "
        "nawdd y beirdd a rhoi’r delyn arian, a phan fyddai’r arglwydd i ffwrdd y cedwid y delyn gan ei fynachlog yn "
        "Llandudoch, a’r abad yn ei gynrychioli yn yr eisteddfod.[[cite:n217-fenton-stdog]] Gwelodd Fenton hefyd ddwy gilfach â "
        "chanopi yn y côr a fu unwaith yn dal delwau’r sylfaenydd a’i fab, a chofnododd mai mewn cae ger y Caerau, filltir i "
        "ffwrdd, y safai’r fynachlog gyntaf, a elwid o hyd yr Hen Fynachlog.[[cite:n217-fenton-stdog]]",
        "Enwodd Emily Pritchard, hanesydd yr abaty, ei ddau gapel pererindod yn Chappell Cranok a Chappell Degwel, a "
        "defnyddid hwy hefyd i orymdeithiau ar ddyddiau gŵyl.[[cite:n217-prit-stdog]]",
        "## Cyfoeth a Chyfnodau Caled",
        "Prisiodd y Taxatio tua 1291 yr abaty yn £58 11s 4c. Yn 1318 cwynodd y mynaich fod y trethi clerigol arnynt yn rhy "
        "drwm, a thua 1349 lleihaodd y Pla Du eu nifer.[[cite:sdg-mw]] Cadwai esgobion Tyddewi olwg ar y tŷ: daeth un ar "
        "ymweliad yn 1402, a gwnaed ymweliad arall ar 16 Gorffennaf 1504.[[cite:sdg-mw]] Ar drothwy’r Diddymu rhoddodd y Valor "
        "Ecclesiasticus tua 1535 incwm clir o £87 8s 6c i’r abaty.[[cite:sdg-mw]]",
        "## Diwedd yr Abaty",
        "Yn 1534 y gymuned oedd yr abad, William Here, ac wyth mynach, a thyngasant i Ddeddf Goruchafiaeth. Caewyd y tŷ ar 24 "
        "Chwefror 1537, dan Ddeddf Diddymu 1536.[[cite:g11-mw-stdog]] Gwerthwyd yr abaty i John Bradshaw o Lanandras, a’i ddisgynyddion yn byw yno am sawl cenhedlaeth.[[cite:n217-prit-stdog,n217-fenton-stdog]] "
        "Bu farw ar ddiwrnod olaf mis Mai 1588 a’i gladdu dan y gangell, dan garreg sy’n dweud hynny yn "
        "Lladin.[[cite:sdg-lewis]]",
        "Aeth bywyd yn ei flaen o gwmpas yr adfeilion. Pan ddisgrifiodd Lewis y plwyf yn 1849, gweddillion yr eglwys oedd rhan "
        "o’r côr a’r transept, ac roedd ffreutur y mynaich wedi’i throi’n ysgubor.[[cite:sdg-lewis]] Byw ar yr afon a wnâi’r "
        "pentref: gweithid pysgodfa eogiaid yn yr haf a physgodfa benwaig yn yr hydref a’r gaeaf, a chynhelid un o ffeiriau "
        "Aberteifi yma.[[cite:sdg-lewis]] Yn oes Elisabeth bu Llandudoch yn gorfforaeth o 105 o dai dan borthfaer, pentref o "
        "bysgotwyr yn bennaf.[[cite:n217-fenton-stdog]] Gwelodd Pritchard hwy wrth eu gwaith o hyd, dau ddyn mewn cwryglau’n "
        "rhwyfo i lawr yr afon a rhwyd rhyngddynt, ger y fan lle mae’r Bryan yn cwrdd â’r Teifi.[[cite:n217-prit-stdog]]",
        "Codwyd eglwys Sant Tomos ychydig i’r gogledd o’r adfeilion yn 1848–52, ac yn ôl rhestriad Cadw mae ei darllenfa bres yn dangos angel "
        "y Datguddiad a osododd un droed ar y môr a’r llall ar y tir, i gofio ffyrdd môr ac afon pobl "
        "Llandudoch.[[cite:g06-cadw-lb-stthomas,t3e-cadw-stdogmaels-detail]]",
        "## Ymweld â Llandudoch",
        "Mae adfeilion yr abaty yng ngofal Cadw. Wrth eu hymyl mae’r Tŷ Coets wedi’i adfer yn amgueddfa a chanolfan ymwelwyr, "
        "dan reolaeth annibynnol, sy’n adrodd hanes bywyd Cristnogol yma ac yn dangos ail-greu cyfrifiadurol o’r abaty ar ei "
        "anterth yn y 15fed ganrif.[[cite:d1s-cadw-stdog,g11-mw-stdog]] Dechreuwch wrth y talcen gorllewinol uchel a cherdded "
        "ar hyd mur gogleddol corff yr eglwys at y drws o’r 14eg ganrif, yna ymlaen at y transept gogleddol Tuduraidd, lle codwyd y "
        "gromen wyntyll, a muriau’r crypt yn y pen dwyreiniol.[[cite:d1s-cadw-stdog,d1s-coflein-stdog]] Yna ewch drws nesaf i "
        "eglwys Sant Tomos i weld carreg Sagranus, ac i lawr y lôn at Y Felin.[[cite:g06-cadw-lb-stthomas,g06-cadw-lb-yfelin]]",
        "Mae mynediad am ddim, mae’r abaty ar agor ar unrhyw adeg resymol yng ngolau dydd, ac mae maes parcio am ddim o fewn "
        "100 metr i’r adfeilion; mae gan y Tŷ Coets arddangosfa, fideo a thaith sain hefyd, ac mae Llwybr 82 y Rhwydwaith "
        "Beicio Cenedlaethol yn mynd heibio i’r porth.[[cite:sdg-cadw-visit]] Yn Llandudoch hefyd yr agorodd Jane Davidson, "
        "yn weinidog yr amgylchedd, lwybr hanner milltir yn uno llwybrau arfordir Penfro a Cheredigion yn un daith 250 "
        "milltir o Amroth i Ynys-las.[[cite:g06-bbc-coastlink]] O’r abaty mae’r olygfa’n rhedeg i lawr y Teifi i’r môr, gydag Aberteifi a’i hen "
        "bont i fyny’r afon, yr olygfa a ganmolodd Lewis yn 1849.[[cite:sdg-lewis]]",
        "O eglwys Dogfael a charreg Sagranus, drwy gyrch y Daniaid a buddugoliaeth Rhys ap Tewdwr, at fynaich Tiron, y noson "
        "a dreuliodd Gerallt yma’n westai i’r Arglwydd Rhys a chromen wyntyll yr abadau olaf, bu Llandudoch yn dir sanctaidd "
        "ers rhyw bymtheg canrif. Mae muriau abaty’r Santes Fair yn dal i sefyll yn uchel uwchben tro olaf afon Teifi, a’r hen "
        "garreg a helpodd i ddatgloi ogam wrth eu hymyl.[[cite:d1s-coflein-stdog,sdg-coflein-sagranus]]",
        "-> town-st-dogmaels.html | Llandudoch",
        "-> town-cardigan.html | Aberteifi",
        "-> person-dogfael.html | Sant Dogfael",
        "-> person-tydecho.html | Sant Tydecho",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
