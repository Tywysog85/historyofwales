"""Abaty Talyllychau, Talley Abbey: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026: "add all the
cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is "talley". This text takes
the place of the older LONG["talley"] (place_long_medieval_c.py), GROW["talley"] (place_grow_medieval_c.py) and
ADD["place:talley"] (five_b23c.py), which are folded in here; their CITES stay where they were.

New sources, prefix tly- (read 15 Dec 2026): Edward Owen, "A Contribution to the History of the Praemonstratensian Abbey
of Talley", Archaeologia Cambrensis, 5th series, vol. X (1893), on archive.org; the Monastic Wales database; Cadw's visitor
page; the Dictionary of Welsh Biography on Dafydd ap Gwilym; the Medieval Heritage site on Talley; the Antique Print
Map Room on Emanuel Bowen. House rules (EDITORIAL.md): the Lord Rhys and his line told proudly; never "Celts"."""
from person_long_common import src

LONG, CITES = {}, {}

_AC_BY = ("Edward Owen, Archaeologia Cambrensis, 5th series, vol. X (1893), Internet Archive",
          "Edward Owen, Archaeologia Cambrensis, 5ed gyfres, cyf. X (1893), Internet Archive")

CITES["tly-owen-order"] = src(
    "Owen, 1893", "Owen, 1893", "A Contribution to the History of the Praemonstratensian Abbey of Talley, part I, pp. 29–32",
    _AC_BY[0], _AC_BY[1],
    "Talley Abbey lies in the north-eastern part of Carmarthenshire, in a narrow valley joining the vales of the Cothi and "
    "the Towy; Leland called it a house of Premonstratensian canons, ‘a priory of White Chanons’, and Owen's inquiry settled "
    "that it was founded Premonstratensian and stayed so to its fall; the Cistercians were the popular order in Wales, at the "
    "height of their popularity between 1150 and 1250, and the best farmers of the Middle Ages; the Premonstratensians were a "
    "reformed branch of the Augustinian canons, canons in holy orders rather than monks; in 1120 St Norbert set up a reformed "
    "house at Prémontré, in the diocese of Laon, in Picardy.",
    "Saif Abaty Talyllychau yng ngogledd-ddwyrain sir Gaerfyrddin, mewn cwm cul sy’n uno dyffrynnoedd Cothi a Thywi; galwodd "
    "Leland ef yn dŷ i ganoniaid Premonstratensaidd, ‘a priory of White Chanons’, a sefydlodd ymchwil Owen mai fel tŷ "
    "Premonstratensaidd y sefydlwyd ef ac felly y bu hyd y diwedd; y Sistersiaid oedd yr urdd boblogaidd yng Nghymru, ar "
    "anterth eu poblogrwydd rhwng 1150 a 1250, a ffermwyr gorau’r Oesoedd Canol; cangen ddiwygiedig o’r canoniaid Awstinaidd "
    "oedd y Premonstratensiaid, canoniaid mewn urddau eglwysig yn hytrach na mynaich; yn 1120 sefydlodd Norbert Sant dŷ "
    "diwygiedig yn Prémontré, yn esgobaeth Laon, yn Picardi.",
    url="https://archive.org/details/sim_archaeologia-cambrensis_1893-01_10_37")

CITES["tly-owen-whitland"] = src(
    "Owen, 1893", "Owen, 1893", "A Contribution to the History of the Praemonstratensian Abbey of Talley, part II, pp. 120–128",
    _AC_BY[0], _AC_BY[1],
    "Gerald of Wales says nothing of Talley in his account of the journey of 1188, though he names every other house then "
    "standing; in his last work, the Speculum Ecclesiae, he tells how a young abbot of the mother house of the Cistercians in "
    "Wales (Whitland) drew the abbot of a poor Premonstratensian house a day's journey away, in a rough spot surrounded by "
    "woods, to take the monk's cowl, won over the patron, and had the canons driven out by night by an armed band, his monks "
    "singing the Salve Regina; the canons went on foot to Canterbury and laid their case before Archbishop Hubert, who had "
    "their house and lands restored; after appeals at the Roman court and before judges delegate in England the quarrel ended "
    "with Whitland keeping the rich grange of ‘Buthelan’, with many ploughs and countless sheep and cattle, and giving the "
    "canons other lands and a sum of money; Hubert Walter held Canterbury from 1193 to 1205; on 26 June 1208, at Hereford, "
    "King John confirmed to the abbot and convent of the order of Prémontré of Talley a carucate at Brunus given by Madog ap "
    "Ifor and quarter-carucates there given by Cadifor ap Caradog and Cynwrig Fychan, lands in the Towy valley in Llanegwad "
    "parish; in 1209 the abbot paid a fine of fifteen marks in place of three palfreys for the confirmation; in 1215 Abbot "
    "Gervase or Iorwerth was elected bishop of St Davids, the royal confirmation enrolled on 15 June 1215; Gerald called him "
    "the head of a poor house of canons of Prémontré; the earliest surviving statutes of St Davids Cathedral date from his "
    "time.",
    "Nid yw Gerallt Gymro’n sôn am Dalyllychau yn hanes taith 1188, er iddo enwi pob tŷ arall a safai bryd hynny; yn ei waith "
    "olaf, y Speculum Ecclesiae, mae’n adrodd sut y denodd abad ifanc mam-dŷ’r Sistersiaid yng Nghymru (Hendy-gwyn) abad tŷ "
    "Premonstratensaidd tlawd, daith diwrnod i ffwrdd, mewn lle garw ynghanol coedydd, i wisgo cwfl mynach, ennill y noddwr, "
    "a chael gyrru’r canoniaid allan liw nos gan fintai arfog, a’i fynaich yn canu’r Salve Regina; aeth y canoniaid ar droed i "
    "Gaergaint a gosod eu hachos gerbron yr Archesgob Hubert, a adferodd eu tŷ a’u tiroedd; wedi apeliadau yn llys Rhufain a "
    "gerbron barnwyr dirprwyedig yn Lloegr daeth y ffrae i ben â Hendy-gwyn yn cadw maenor gyfoethog ‘Buthelan’, â llawer o "
    "erydr a defaid a gwartheg dirifedi, gan roi tiroedd eraill a swm o arian i’r canoniaid; bu Hubert Walter yn archesgob "
    "Caergaint o 1193 hyd 1205; ar 26 Mehefin 1208, yn Henffordd, cadarnhaodd y Brenin John i abad a chwfaint urdd Prémontré "
    "yn Nhalyllychau garucad yn Brunus a roddwyd gan Fadog ab Ifor a chwarteri carucad yno a roddwyd gan Gadifor ap Caradog a "
    "Chynwrig Fychan, tiroedd yn nyffryn Tywi ym mhlwyf Llanegwad; yn 1209 talodd yr abad ddirwy o bymtheg marc yn lle tri "
    "phalffre am y cadarnhad; yn 1215 etholwyd yr Abad Gervase neu Iorwerth yn esgob Tyddewi, a chofrestrwyd cadarnhad y brenin "
    "ar 15 Mehefin 1215; galwodd Gerallt ef yn bennaeth tŷ tlawd o ganoniaid Prémontré; o’i gyfnod ef y daw ystatudau cynharaf "
    "Eglwys Gadeiriol Tyddewi sydd wedi goroesi.",
    url="https://archive.org/details/sim_archaeologia-cambrensis_1893-04_10_38")

CITES["tly-owen-churches"] = src(
    "Owen, 1893", "Owen, 1893", "A Contribution to the History of the Praemonstratensian Abbey of Talley, part III, pp. 226–229",
    _AC_BY[0], _AC_BY[1],
    "The grange of ‘Buthelan’ was Rhyddlan in the vale of the Teifi, in the parish of Lampeter, about equally far from Talley "
    "and Whitland; in the Valor of 1534–5 Whitland's ‘Grange of Rydlan Deyby’ was valued at £29 8s 2d, by far the largest item "
    "among its possessions; the canons held the churches of Llandeilo Fawr and Llanegwad, and in Easter week 1239, at Brecon, "
    "Abbot Gruffudd and the convent agreed with Bishop Anselm of St Davids to give up the disputed land and pay a yearly "
    "pension of six marks for the two churches, a pension still entered in the Custumal Book of St Davids; the Inspeximus "
    "charter of 1325 gives the gift of the churches to the founder, Rhys ap Gruffudd, or to his son Rhys Gryg; in 1222 Bishop "
    "Gervase and Rhys made an agreement over the commote of Llandeilo Fawr.",
    "Rhyddlan yn nyffryn Teifi, ym mhlwyf Llanbedr Pont Steffan, bron yr un pellter o Dalyllychau ac o Hendy-gwyn, oedd "
    "maenor ‘Buthelan’; yn y Valor o 1534–5 prisiwyd ‘Grange of Rydlan Deyby’ Hendy-gwyn yn £29 8s 2c, yr eitem fwyaf o "
    "ddigon ymhlith ei heiddo; daliai’r canoniaid eglwysi Llandeilo Fawr a Llanegwad, ac yn wythnos y Pasg 1239, yn "
    "Aberhonddu, cytunodd yr Abad Gruffudd a’r cwfaint â’r Esgob Anselm o Dyddewi i ildio’r tir dadleuol a thalu pensiwn "
    "blynyddol o chwe marc am y ddwy eglwys, pensiwn a gofnodir o hyd yn Llyfr Arferion Tyddewi; mae siarter Inspeximus 1325 "
    "yn priodoli rhodd yr eglwysi i’r sylfaenydd, Rhys ap Gruffudd, neu i’w fab Rhys Gryg; yn 1222 gwnaeth yr Esgob Gervase "
    "a Rhys gytundeb ynghylch cwmwd Llandeilo Fawr.",
    url="https://archive.org/details/sim_archaeologia-cambrensis_1893-07_10_39")

CITES["tly-owen-welbeck"] = src(
    "Owen, 1893", "Owen, 1893", "A Contribution to the History of the Praemonstratensian Abbey of Talley, part IV, pp. 315–319",
    _AC_BY[0], _AC_BY[1],
    "A charter of Edward I of 1285 placed Talley under the ‘paternal jurisdiction’ of the abbot of Welbeck; in 1291 William, "
    "abbot of Prémontré, and the general chapter wrote to Edward I asking him to help the abbots of Newhouse and Halesowen, "
    "sent to visit Talley, to scatter its canons among other houses of the order and put other men in their place, and to "
    "curb ‘the gainsayers and rebels’ with his secular power; early in the fifteenth century Welbeck and Halesowen disputed "
    "which of them had charge of Talley; Richard Redman, abbot of Shap, was Visitor-General of the order in England, and later "
    "bishop of St Asaph (1471), Exeter (1491) and Ely (1507).",
    "Gosododd siarter Edward I o 1285 Dalyllychau dan ‘awdurdod tadol’ abad Welbeck; yn 1291 ysgrifennodd William, abad "
    "Prémontré, a’r cabidwl cyffredinol at Edward I yn gofyn iddo helpu abadau Newhouse a Halesowen, a anfonwyd i ymweld â "
    "Thalyllychau, i wasgaru ei chanoniaid i dai eraill yr urdd a rhoi dynion eraill yn eu lle, ac i ffrwyno ‘y gwrthwynebwyr "
    "a’r gwrthryfelwyr’ â’i rym bydol; ddechrau’r bymthegfed ganrif bu Welbeck a Halesowen yn dadlau pa un ohonynt oedd â "
    "gofal am Dalyllychau; Richard Redman, abad Shap, oedd Ymwelydd Cyffredinol yr urdd yn Lloegr, ac wedyn yn esgob "
    "Llanelwy (1471), Caerwysg (1491) ac Ely (1507).",
    url="https://archive.org/details/sim_archaeologia-cambrensis_1893-10_10_40")

CITES["tly-mw"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Talley (Abbey)",
    "Monastic Wales database", "Cronfa ddata Monastic Wales",
    "The only house of Premonstratensian canons in Wales, founded c. 1185, between 1184 and 1189, by Rhys ap Gruffudd, the "
    "Lord Rhys, prince of Deheubarth; dedicated to the Virgin Mary and St John the Baptist; mother houses St Jean at Amiens "
    "and Welbeck, the paternity passing from Welbeck to Halesowen about 1414; 1193x1202 problems with neighbouring religious; "
    "1215 Abbot Iorwerth (Gervase) raised to St Davids; about 1222 Bishop Iorwerth confirmed the appropriation of Llandeilo "
    "Fawr and Llanegwad to Talley; 1271 Rhys Fychan ap Rhys Mechyll buried at Talley; about 1277 targeted by Edward I; 1278 "
    "taken into royal custody; 1285 made subject to Welbeck; Rhys ap Maredudd (died 1292) patron about 1291; 1410 described "
    "as ‘despoiled, burned and almost destroyed’ by armies, and a papal indult spared the canons journeys of more than eighty "
    "miles to meet the order's officers; 30 May 1430 Abbot Dafydd asked for royal custody; 31 August 1497 a visitation report "
    "survives in the registers of Richard Redman; the Valor of about 1535 gave a net income of £136; closed in 1536 in the "
    "first wave of suppression, its income being below £200; owned by Cadw.",
    "Yr unig dŷ i ganoniaid Premonstratensaidd yng Nghymru, a sefydlwyd tua 1185, rhwng 1184 a 1189, gan Rys ap Gruffudd, yr "
    "Arglwydd Rhys, tywysog Deheubarth; cysegrwyd i’r Forwyn Fair a Sant Ioan Fedyddiwr; mam-dai Saint-Jean yn Amiens a "
    "Welbeck, a’r dadogaeth yn symud o Welbeck i Halesowen tua 1414; 1193x1202 trafferthion â chrefyddwyr cyfagos; 1215 "
    "dyrchafu’r Abad Iorwerth (Gervase) i Dyddewi; tua 1222 cadarnhaodd yr Esgob Iorwerth roi Llandeilo Fawr a Llanegwad i "
    "Dalyllychau; 1271 claddu Rhys Fychan ap Rhys Mechyll yn Nhalyllychau; tua 1277 yn darged i Edward I; 1278 yng ngofal y "
    "brenin; 1285 dan awdurdod Welbeck; Rhys ap Maredudd (bu farw 1292) yn noddwr tua 1291; 1410 fe’i disgrifiwyd fel "
    "‘ysbeiliedig, llosgedig a bron wedi’i ddinistrio’ gan fyddinoedd, a rhyddhaodd indwlt y Pab y canoniaid rhag teithio mwy "
    "nag wyth deg milltir i gyfarfod â swyddogion yr urdd; 30 Mai 1430 gofynnodd yr Abad Dafydd am nawdd y brenin; 31 Awst "
    "1497 mae adroddiad ymweliad yng nghofrestrau Richard Redman; rhoddodd y Valor tua 1535 incwm clir o £136; caewyd yn 1536 "
    "yn y don gyntaf o ddiddymu, gan fod ei incwm dan £200; eiddo Cadw.",
    url="https://monasticwales.org/site/51")

CITES["tly-mhe"] = src(
    "Medieval Heritage", "Medieval Heritage", "Talley – Premonstratensian Abbey",
    "Medieval Heritage (medievalheritage.eu)", "Medieval Heritage (medievalheritage.eu)",
    "Rhys ap Gruffydd brought the first canons from Amiens in north-eastern France; the planned church was a cruciform, "
    "aisled basilica of eight bays and 73 metres, but only the chancel, transepts and tower were built to the first plan, and "
    "a shorter church was finished in the early 13th century; the tower was first about 29 metres high and about 26 metres "
    "survive; gifts included lands and rents near Talley and in Ceredigion, Gwent and Gower, worked through granges; in the "
    "early 15th century the buildings were looted and burned by the English army; in 1427 the canon Mathew ap Llywelyn Ddu was "
    "hunted on charges of treason; the Black Death cut the numbers of canons and workers; the chancel served the parish until "
    "1772, and a large part of the church walls fell in 1845.",
    "Daeth Rhys ap Gruffudd â’r canoniaid cyntaf o Amiens yng ngogledd-ddwyrain Ffrainc; basilica groesffurf ag eiliau, wyth "
    "cilfach a 73 metr, oedd yr eglwys arfaethedig, ond dim ond y gangell, y transeptau a’r tŵr a godwyd yn ôl y cynllun "
    "cyntaf, a gorffennwyd eglwys fyrrach ddechrau’r 13eg ganrif; roedd y tŵr tua 29 metr o uchder ar y dechrau ac erys tua 26 "
    "metr; ymhlith y rhoddion roedd tiroedd a rhenti ger Talyllychau ac yng Ngheredigion, Gwent a Gŵyr, a weithid drwy "
    "faenorau; ddechrau’r 15fed ganrif ysbeiliwyd a llosgwyd yr adeiladau gan fyddin Lloegr; yn 1427 erlidiwyd y canon Mathew "
    "ap Llywelyn Ddu ar gyhuddiad o deyrnfradwriaeth; lleihaodd y Pla Du nifer y canoniaid a’r gweithwyr; bu’r gangell yn "
    "gwasanaethu’r plwyf hyd 1772, a syrthiodd rhan fawr o furiau’r eglwys yn 1845.",
    url="https://medievalheritage.eu/en/main-page/heritage/wales/talley-abbey/")

CITES["tly-cadw-visit"] = src(
    "Cadw", "Cadw", "Talley Abbey",
    "Cadw, the Welsh Government's historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru",
    "Founded in the 1180s by Rhys ap Gruffydd, the Lord Rhys, ruler of Deheubarth, the first and only Premonstratensian abbey "
    "in Wales, its canons called the White Canons from the colour of their habit; the church tower, standing almost to its "
    "full height, is the most striking feature, and the footings show how great the church was meant to be; the ruins lie "
    "beside Talley's twin lakes; open all year at reasonable times in daylight, entry free; on the B4302, 6 miles north of "
    "Llandeilo, postcode SA19 7YY; the nearest station is Llangadog.",
    "Sefydlwyd yn yr 1180au gan Rys ap Gruffudd, yr Arglwydd Rhys, rheolwr Deheubarth, yr abaty Premonstratensaidd cyntaf a’r "
    "unig un yng Nghymru, a’i ganoniaid yn cael eu galw’n Ganoniaid Gwynion o liw eu habid; tŵr yr eglwys, yn sefyll bron i’w "
    "lawn uchder, yw’r nodwedd fwyaf trawiadol, ac mae’r sylfeini’n dangos mor fawr y bwriadwyd i’r eglwys fod; saif yr "
    "adfeilion wrth ddau lyn Talyllychau; ar agor drwy’r flwyddyn ar adegau rhesymol yng ngolau dydd, mynediad am ddim; ar y "
    "B4302, 6 milltir i’r gogledd o Landeilo, cod post SA19 7YY; yr orsaf agosaf yw Llangadog.",
    url="https://cadw.gov.wales/visit/places-to-visit/talley-abbey")

CITES["tly-dwb-dafydd"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "DAFYDD AP GWILYM (c. 1315 – c. 1350), poet",
    "Dafydd Johnston, Dictionary of Welsh Biography, National Library of Wales",
    "Dafydd Johnston, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
    "There is a strong tradition that Dafydd ap Gwilym's grave is under one of the yew trees in the cemetery at Strata "
    "Florida, the main evidence being a poem by his fellow-bard Gruffudd Gryg addressed to the yew tree; Talley Abbey in "
    "Carmarthenshire also lays claim to Dafydd's grave, on much weaker grounds.",
    "Mae traddodiad cryf fod bedd Dafydd ap Gwilym dan un o’r ywennod ym mynwent Ystrad Fflur, a’r prif dystiolaeth yw cerdd "
    "gan ei gyd-fardd Gruffudd Gryg i’r ywen; mae Abaty Talyllychau yn sir Gaerfyrddin hefyd yn hawlio bedd Dafydd, ar seiliau "
    "llawer gwannach.",
    url="https://biography.wales/article/s12-DAFY-APG-1340")

CITES["tly-apmr-bowen"] = src(
    "Antique Print Map Room", "Antique Print Map Room", "Emanuel Bowen (1693–1767)",
    "The Antique Print Map Room, biographies of mapmakers", "The Antique Print Map Room, bywgraffiadau gwneuthurwyr mapiau",
    "Born around 1694 in Talley, Carmarthenshire; he went to London and was apprenticed to the globe maker Charles Price; "
    "Royal Mapmaker to King George II of Great Britain and to Louis XV of France.",
    "Ganed tua 1694 yn Nhalyllychau, sir Gaerfyrddin; aeth i Lundain a’i brentisio i’r gwneuthurwr globau Charles Price; "
    "Gwneuthurwr Mapiau Brenhinol i’r Brenin Siôr II o Brydain Fawr ac i Louis XV o Ffrainc.",
    url="https://antiqueprintmaproom.com/biographies/emanuel-bowen-1693-1767/")


LONG["talley"] = dict(
    en=[
        "Abaty Talyllychau, Talley Abbey, stands among quiet wooded hills five and a half miles north of Llandeilo, at the head "
        "of two lakes. The Lord Rhys founded it in the 1180s, and it was the only house of the White Canons ever founded in "
        "Wales. Its canons were Welshmen, one of its abbots became bishop of St Davids, and the princes of the Lord Rhys’s line "
        "stood by it, one of them choosing it for his grave.[[cite:g06-castlewales-talley,g04-coflein-talley,g78-lloyd2-talley,tly-mw]]",
        "|| Founded | Between 1184 and 1189, by the Lord Rhys[[cite:g04-cadw-talley,g04-coflein-talley,tly-mw]]",
        "|| Order | Premonstratensian, the White Canons[[cite:g04-coflein-talley,g04-cadw-talley]]",
        "|| Dedicated | To the Virgin Mary and St John the Baptist[[cite:f23c-lewis-talley,tly-mw]]",
        "|| Church | Planned as a Latin cross 73 metres long[[cite:g04-cadw-talley]]",
        "|| Closed | 1536, with eight canons[[cite:g06-coflein-talley,f23c-lewis-talley]]",
        "|| In state care | Since 1933; now Cadw[[cite:g06-cadw-lb-talley,tly-cadw-visit]]",
        "## The Head of the Lakes",
        "The village takes its name, Tal-y-llychau, the head of the lakes, from the two lakes that lie side by side in the "
        "valley. Samuel Lewis wrote that the name came from two large pools near the church, together about fifty acres. The "
        "ruined tower of the abbey rises above the southern end of them.[[cite:g06-castlewales-talley,g04-coflein-talley,f23c-lewis-talley]]",
        "The place sits in a narrow valley that joins the vales of the Cothi and the Towy, in the north-east of "
        "Carmarthenshire. Gerald of Wales, writing of the canons’ house, called it a rough spot, surrounded by woods on every "
        "side and hard to reach, a full day’s journey from Whitland.[[cite:tly-owen-order,tly-owen-whitland]] Lewis saw the same "
        "valley differently: a rich vale among high hills, which he thought peculiarly suited to devotion and quiet "
        "thought.[[cite:f23c-lewis-talley]]",
        "## The White Canons",
        "The White Canons came from a reform begun in 1120, when St Norbert set up a house at Prémontré, in the diocese of Laon "
        "in Picardy, and from it they took the name Premonstratensian. They were a reformed branch of the Augustinian canons, "
        "standing to them much as the Cistercians stood to the Benedictines. Canons were priests in holy orders, not lay "
        "monks, and they lived by a rule on Cistercian lines and wore the same white habit.[[cite:tly-owen-order,g04-cadw-talley,tly-cadw-visit]]",
        "The Cistercians were the popular order in Wales, at the height of their favour between 1150 and 1250, and the best "
        "farmers of their age. The Lord Rhys was the great patron of the Cistercians of Strata Florida, but he chose to "
        "bring the White Canons into his own lands as well, and Talyllychau became their only house in Wales.[[cite:tly-owen-order,g78-lloyd2-talley,g06-castlewales-talley]]",
        "## The Lord Rhys Founds the Abbey",
        "Rhys ap Gruffudd founded the abbey between 1184 and 1189, not far from his royal seat of Dinefwr, in a time of peace "
        "with the English crown. Monastic Wales gives its mother houses as St Jean at Amiens, in the north-east of France, and "
        "Welbeck, and the Medieval Heritage record says that Rhys brought his first canons from Amiens.[[cite:g04-cadw-talley,g78-lloyd2-talley,tly-mw,tly-mhe]] "
        "The abbey was dedicated to the Virgin Mary and St John the Baptist, and its first lands came from the princes of the "
        "South. Coflein records that the Lord Rhys gave it the chapelry of Llanwrda and Llansadwrn.[[cite:f23c-lewis-talley,g04-coflein-talley]]",
        "Later gifts reached far beyond the valley: lands and rents near Talley and in Ceredigion, Gwent and Gower, worked "
        "through granges.[[cite:tly-mhe]] The canons also held the churches of Llandeilo Fawr and Llanegwad. A royal "
        "Inspeximus charter of 1325 gives the gift of them to the founder himself or to his son Rhys Gryg, and about 1222 "
        "Bishop Iorwerth confirmed them to the abbey.[[cite:tly-owen-churches,tly-mw]] On 26 June 1208, at Hereford, King John "
        "confirmed to the abbot and convent a carucate of land at Brunus, in Llanegwad parish, given by Madog ab Ifor, with "
        "smaller gifts there from Cadifor ap Caradog and Cynwrig Fychan. The next year the abbot paid the king fifteen "
        "marks, in place of three palfreys, for that confirmation.[[cite:tly-owen-whitland]]",
        "## Driven Out by Night",
        "In 1188 Gerald of Wales rode through the lands of the Lord Rhys with Archbishop Baldwin, and in his account of the "
        "journey he named every religious house then standing, but not Talley. From that silence Edward Owen judged that the "
        "canons came after 1188, and that their troubles followed within a very few years.[[cite:tly-owen-whitland]]",
        "The young abbey soon had to fight for its life. Gerald of Wales, who wrote sharply against greed among monks, told the story in his last "
        "book, the Mirror of the Church. A newly made abbot of Whitland, the mother of nearly all the Cistercian houses of "
        "Wales, drew the abbot of the poor house of Prémontré and some of his canons to Whitland and talked them into taking "
        "the monk’s cowl. He then won over the patron, and the canons, with their brothers and servants, were driven from "
        "their home by night by an armed band, while the monks sang the Salve Regina in triumph.[[cite:tly-owen-whitland]]",
        "The canons would not give up. They walked to Canterbury, poor and on foot, and laid their case before Archbishop "
        "Hubert Walter, who held the see from 1193 to 1205, and he had their house and lands restored to them. Appeals "
        "followed at the papal court in Rome and before judges in England. In the end Whitland kept the rich grange it had "
        "seized, a wheat-growing farm with many ploughs and countless sheep and cattle, and gave the canons other lands and a "
        "sum of money instead.[[cite:tly-owen-whitland]] Edward Owen placed that grange at Rhyddlan, in the Teifi valley near "
        "Lampeter. By 1535 it was worth £29 8s 2d a year, the largest single item in Whitland’s whole estate.[[cite:tly-owen-churches]]",
        "The quarrels with the Cistercians of Whitland and Strata Florida cost the canons dearly, and with short funds they cut "
        "back their great church.[[cite:g04-cadw-talley,g06-castlewales-talley]] But the house of the White Canons stood, and "
        "Owen judged that the abbot who led them through the struggle was Iorwerth himself.[[cite:tly-owen-whitland]]",
        "## Iorwerth, the Abbot Who Became Bishop",
        "When Bishop Geoffrey of St Davids died in 1214, the chapter chose Iorwerth, abbot of Talley, without a voice against "
        "him, no doubt with the goodwill of Llywelyn ab Iorwerth. King John, a few days after he had accepted the Great "
        "Charter, was forced to agree, and the royal confirmation was enrolled on the Patent Rolls in June 1215.[[cite:f23c-lloyd2-iorwerth,tly-owen-whitland]] "
        "J. E. Lloyd wrote that there could be no doubt that the canons of Talley were Welshmen, and that Iorwerth’s pure "
        "Welsh blood was a main argument for his election.[[cite:g78-lloyd2-talley]]",
        "Lloyd calls Iorwerth a good, simple man who filled his office well. He made peace between Welsh and English in time "
        "of strife, reformed the services of his cathedral and carried on the building work of Bishop Peter. The "
        "earliest statutes of St Davids Cathedral that survive come from his time.[[cite:f23c-lloyd2-iorwerth,tly-owen-whitland]] "
        "In 1217, when Llywelyn had forded the Western Cleddau and was about to attack Haverford, it was Iorwerth, ‘the canon "
        "of Talley who had been made bishop of St. David’s’, who stepped in for peace, and Llywelyn drew back on receiving "
        "twenty-four hostages from the townsmen.[[cite:f23c-lloyd2-iorwerth]]",
        "## An Ambitious Church",
        "The great church was planned as a Latin cross 73 metres long, an aisled church of eight bays, with three chapels on "
        "the east side of each transept, a crossing tower and a square-ended presbytery. Only the chancel, transepts and tower "
        "were built to that plan. A shorter church was finished early in the thirteenth century.[[cite:g06-cadw-lb-talley,g04-cadw-talley,tly-mhe,g04-coflein-talley]] "
        "The tower was first about 29 metres high. Half of it still stands, its north and east walls rising 24 metres. Today the church "
        "and part of the cloister remain, and the "
        "footings of the rest show how great the church was meant to be.[[cite:tly-mhe,g06-cadw-lb-talley,g04-coflein-talley,tly-cadw-visit]]",
        "## The Princes’ Abbey",
        "The princes descended from the Lord Rhys went on supporting the abbey, and his great-grandson Rhys Fychan ap Rhys "
        "Mechyll was buried here in 1271.[[cite:g06-castlewales-talley,tly-mw]] About 1291 its patron was Rhys ap Maredudd of "
        "the same line.[[cite:tly-mw]] About 1277 the abbey suffered in Edward I’s war, and in 1278 the English Crown took "
        "the abbey into its own hands.[[cite:tly-mw,g06-cadw-lb-talley]]",
        "Royal charters followed. In 1285 Edward I placed Talley under the authority of the English abbey of Welbeck. In 1291 "
        "the abbot of Prémontré wrote to the king asking him to help the abbots of Newhouse and Halesowen scatter the canons of "
        "Talley among other houses and put other men in their place, and to curb ‘the gainsayers and rebels’ with his secular "
        "power.[[cite:tly-owen-welbeck]] The house of the White Canons lived on all the same. Edward III later gave the abbey a "
        "charter confirming a grant that the princes of the South had made in the time of Henry III.[[cite:f23c-lewis-talley]]",
        "## War, Plague and Loyalty",
        "The Black Death of the fourteenth century cut the numbers of canons and of the workers on their lands.[[cite:tly-mhe]] "
        "In the wars at the start of the next century the abbey was ‘despoiled, burned and almost destroyed’, as it was "
        "described in 1410, and a papal indult that year spared its canons journeys of more than eighty miles to meet "
        "the officers of their order.[[cite:tly-mw,tly-mhe]] In 1427 one of its canons, Mathew ap Llywelyn Ddu, was hunted on "
        "charges of treason, and on 30 May 1430 Abbot Dafydd asked, for the third time in the abbey’s "
        "story, that the king take the house into his keeping.[[cite:tly-mhe,tly-mw]]",
        "About 1414 the charge of Talley passed from Welbeck to the abbey of Halesowen, and the two English houses argued over "
        "which of them had the right to it. Richard Redman, abbot of Shap and Visitor-General of the order in England, came "
        "to Talley, and the report of his visitation of 31 August 1497 survives in his registers.[[cite:tly-mw,tly-owen-welbeck]]",
        "## Charters and Abbots",
        "Samuel Lewis wrote that the abbey was so richly endowed that its abbots were little less powerful than the bishops "
        "of the diocese.[[cite:f23c-lewis-talley]] In Easter week 1239, at Brecon, Abbot Gruffudd and his canons settled a long "
        "dispute with Bishop Anselm of St Davids by paying a yearly pension of six marks for the churches of Llandeilo Fawr "
        "and Llanegwad, and the pension was still entered in the Custumal Book of St Davids.[[cite:tly-owen-churches]]",
        "One later abbot, Lewis adds, was confessor and secretary to Sir Rhys ap Thomas, and Lewis records that his influence lay "
        "behind the part that Rhys took for Henry Tudor, Earl of Richmond, who in 1485 became Henry VII. So the abbey of the "
        "Lord Rhys had a hand in setting a king of Welsh blood on the throne.[[cite:f23c-lewis-talley]]",
        "## The Poets",
        "Talyllychau has its own place in the story of Wales’s greatest poet. The Dictionary of Welsh Biography records that "
        "Dafydd ap Gwilym’s grave lies under a yew tree at Strata Florida, and that Talley Abbey also claims his grave. "
        "The Strata Florida yew is the one to which his fellow-poet Gruffudd Gryg addressed a poem.[[cite:tly-dwb-dafydd]] So the two "
        "abbeys of the Lord Rhys, the Cistercian and the Premonstratensian, are both named as the resting place of the poet.",
        "## Eight Canons at the End",
        "The abbey lasted until the Dissolution. The Valor Ecclesiasticus of about 1535 gave it a net income of £136, below "
        "the £200 that marked the smaller houses, and it was closed in 1536, in the first wave of the suppression, with eight "
        "canons. Lewis reckoned its revenue at £153 1s 4d.[[cite:tly-mw,g06-coflein-talley,f23c-lewis-talley]]",
        "## The Parish Church",
        "After the abbey was dissolved its presbytery and choir served as the parish church.[[cite:g06-cadw-lb-talley,g06-coflein-talley]] "
        "By 1773 the old church of St Michael had fallen into decay, and the parishioners rebuilt it in the Grecian style at "
        "their own cost, taking the stone mostly from the abbey. Coflein dates the new church to "
        "1772–3. The abbey’s great bell was sold to help pay for the work, and in Lewis’s day it hung in Exeter "
        "Cathedral.[[cite:f23c-lewis-talley,g06-coflein-talley]]",
        "From then on the ruins became a quarry for the builders of the district, and in 1845 a large part of the church walls "
        "fell.[[cite:g06-cadw-lb-talley,tly-mhe]] In 1933 the ruins were placed in the care of the Commissioners of H.M. Works, "
        "and clearing and strengthening of the remains began.[[cite:g06-cadw-lb-talley,g06-coflein-talley,g04-cadw-talley]]",
        "## The Parish by the Lakes",
        "In 1841 the parish had 1,068 people, living in two small villages, Talley and Cwmdu, and it held a small fair on 6 "
        "August. There had once been five chapels of ease. Two of them were remembered only in the names of small fields, "
        "Mynwent Capel Llanfihangel and Mynwent Capel Crist, the churchyards of St Michael’s and of Christ’s chapel, and the "
        "parish had chapels of the Baptists and the Calvinistic Methodists.[[cite:f23c-lewis-talley]]",
        "## Emanuel Bowen, the Mapmaker",
        "The parish also gave Britain one of its great mapmakers. Emanuel Bowen was born around 1694 in Talley, and went to "
        "London, where he was apprenticed to the globe and instrument maker Charles Price.[[cite:tly-apmr-bowen,g73-gac-bowen]] "
        "In 1729 he brought out his own New and Accurate Map of South Wales, with five views of Welsh towns. About 1747 he "
        "became geographer to King George II, and he was named mapmaker to Louis XV of France as well. He liked to fill his "
        "maps with notes on the history, soil, trade and towns of the places they showed.[[cite:g73-gac-bowen,tly-apmr-bowen]]",
        "He drew seventy maps for his Complete System of Geography of 1744–47, and with Thomas Kitchin he made county maps "
        "for the Large English Atlas of 1760. He died in 1767, and his son Thomas was an engraver and mapmaker "
        "too.[[cite:g73-gac-bowen]]",
        "## Visiting Talley",
        "The abbey is in Cadw’s care and open free of charge at any reasonable time in daylight, beside the B4302 six miles "
        "north of Llandeilo; there is room for two cars, and the nearest railway station is Llangadog.[[cite:tly-cadw-visit]] "
        "Walk first to the crossing, where the tall fragment of the tower still rises almost to its full height, and look up "
        "at its north and east walls. Then follow the footings of the nave westward to see how far the "
        "church was meant to run, and what remains of the cloister beside it.[[cite:tly-cadw-visit,g06-cadw-lb-talley,g04-coflein-talley]] "
        "St Michael’s church of 1772–3 stands close by, built from the abbey’s own stone, and the lakes lie just beyond, "
        "as they did in the canons’ day.[[cite:g06-coflein-talley,f23c-lewis-talley]]",
        "From the Lord Rhys and the canons of Amiens to Bishop Iorwerth at St Davids, from the long walk to Canterbury to the "
        "abbot who counselled Sir Rhys ap Thomas, the White Canons of Talyllychau kept their only house in Wales for three and "
        "a half centuries. The tower of the Lord Rhys’s abbey still rises in its quiet vale today, at the head of the two "
        "lakes that gave Talyllychau its name.[[cite:f23c-lewis-talley,g06-castlewales-talley]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, founder of the abbey",
        "-> place-dinefwr.html | Dinefwr, the Lord Rhys’s royal seat",
        "-> place-whitland-abbey.html | Whitland Abbey",
        "-> place-strataflorida.html | Strata Florida, the Lord Rhys’s Cistercian abbey",
        "-> person-dafydd-ap-gwilym.html | Dafydd ap Gwilym",
        "-> person-rhys-ap-thomas.html | Sir Rhys ap Thomas",
        "-> town-talley.html | Talley village and its lakes",
        "-> town-llandeilo.html | Llandeilo",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Saif Abaty Talyllychau ymhlith bryniau coediog tawel bum milltir a hanner i’r gogledd o Landeilo, ym mhen dau lyn. "
        "Fe’i sefydlwyd gan yr Arglwydd Rhys yn yr 1180au, a dyma’r unig dŷ i’r Canoniaid Gwynion a sefydlwyd erioed yng "
        "Nghymru. Cymry oedd ei ganoniaid, daeth un o’i abadau’n esgob Tyddewi, a safodd tywysogion llinach yr Arglwydd Rhys "
        "gydag ef, ac un ohonynt yn ei ddewis yn fedd iddo.[[cite:g06-castlewales-talley,g04-coflein-talley,g78-lloyd2-talley,tly-mw]]",
        "|| Sefydlwyd | Rhwng 1184 a 1189, gan yr Arglwydd Rhys[[cite:g04-cadw-talley,g04-coflein-talley,tly-mw]]",
        "|| Urdd | Premonstratensaidd, y Canoniaid Gwynion[[cite:g04-coflein-talley,g04-cadw-talley]]",
        "|| Cysegrwyd | I’r Forwyn Fair a Sant Ioan Fedyddiwr[[cite:f23c-lewis-talley,tly-mw]]",
        "|| Eglwys | Wedi’i chynllunio’n groes Ladin 73 metr o hyd[[cite:g04-cadw-talley]]",
        "|| Caewyd | 1536, gydag wyth canon[[cite:g06-coflein-talley,f23c-lewis-talley]]",
        "|| Yng ngofal y wladwriaeth | Er 1933; Cadw heddiw[[cite:g06-cadw-lb-talley,tly-cadw-visit]]",
        "## Pen y Llynnoedd",
        "Mae’r pentref yn cymryd ei enw, Tal-y-llychau, pen y llynnoedd, o’r ddau lyn sy’n gorwedd ochr yn ochr yn y cwm. "
        "Ysgrifennodd Samuel Lewis fod yr enw’n dod o ddau bwll mawr ger yr eglwys, tua hanner can erw rhyngddynt. Mae tŵr "
        "adfeiliedig yr abaty’n codi uwchben eu pen deheuol.[[cite:g06-castlewales-talley,g04-coflein-talley,f23c-lewis-talley]]",
        "Saif y lle mewn cwm cul sy’n uno dyffrynnoedd Cothi a Thywi, yng ngogledd-ddwyrain sir Gaerfyrddin. Galwodd Gerallt "
        "Gymro, wrth sôn am dŷ’r canoniaid, ef yn lle garw, a choedydd o bob tu iddo ac yn anodd ei gyrraedd, daith diwrnod "
        "cyfan o Hendy-gwyn.[[cite:tly-owen-order,tly-owen-whitland]] Gwelai Lewis yr un cwm yn wahanol: dyffryn bras ynghanol "
        "bryniau uchel, a dybiai ef yn arbennig o addas i ddefosiwn a myfyrdod tawel.[[cite:f23c-lewis-talley]]",
        "## Y Canoniaid Gwynion",
        "Daeth y Canoniaid Gwynion o ddiwygiad a ddechreuodd yn 1120, pan sefydlodd Norbert Sant dŷ yn Prémontré, yn "
        "esgobaeth Laon yn Picardi, ac oddi yno y cawsant yr enw Premonstratensiaid. Cangen ddiwygiedig o’r canoniaid "
        "Awstinaidd oeddent, yn sefyll iddynt hwy fel y safai’r Sistersiaid i’r Benedictiaid. Offeiriaid mewn urddau eglwysig "
        "oedd canoniaid, nid mynaich lleyg, a byw a wnaent yn ôl rheol ar linellau Sistersaidd, gan wisgo’r un abid "
        "gwyn.[[cite:tly-owen-order,g04-cadw-talley,tly-cadw-visit]]",
        "Y Sistersiaid oedd yr urdd boblogaidd yng Nghymru, ar anterth eu bri rhwng 1150 a 1250, a ffermwyr gorau eu hoes. Yr "
        "Arglwydd Rhys oedd noddwr mawr Sistersiaid Ystrad Fflur, ond dewisodd ddod â’r Canoniaid Gwynion i’w "
        "diroedd hefyd, a daeth Talyllychau yn unig dŷ iddynt yng Nghymru.[[cite:tly-owen-order,g78-lloyd2-talley,g06-castlewales-talley]]",
        "## Yr Arglwydd Rhys yn Sefydlu’r Abaty",
        "Sefydlodd Rhys ap Gruffudd yr abaty rhwng 1184 a 1189, nid nepell o’i brif lys yn Ninefwr, mewn cyfnod o heddwch â "
        "choron Lloegr. Mae Monastic Wales yn enwi ei fam-dai fel Saint-Jean yn Amiens, yng ngogledd-ddwyrain Ffrainc, a "
        "Welbeck, ac yn ôl cofnod Medieval Heritage daeth Rhys â’i ganoniaid cyntaf o Amiens.[[cite:g04-cadw-talley,g78-lloyd2-talley,tly-mw,tly-mhe]] "
        "Cysegrwyd yr abaty i’r Forwyn Fair a Sant Ioan Fedyddiwr, a daeth ei diroedd cyntaf gan dywysogion y De. Mae Coflein "
        "yn cofnodi i’r Arglwydd Rhys roi iddo gapelwriaeth Llanwrda a Llansadwrn.[[cite:f23c-lewis-talley,g04-coflein-talley]]",
        "Cyrhaeddai rhoddion diweddarach ymhell y tu hwnt i’r cwm: tiroedd a rhenti ger Talyllychau ac yng Ngheredigion, Gwent "
        "a Gŵyr, a weithid drwy faenorau.[[cite:tly-mhe]] Daliai’r canoniaid hefyd eglwysi Llandeilo Fawr a Llanegwad. Mae "
        "siarter Inspeximus frenhinol o 1325 yn priodoli’r rhodd i’r sylfaenydd ei hun neu i’w fab Rhys Gryg, a thua 1222 "
        "cadarnhaodd yr Esgob Iorwerth hwy i’r abaty.[[cite:tly-owen-churches,tly-mw]] Ar 26 Mehefin 1208, yn Henffordd, "
        "cadarnhaodd y Brenin John i’r abad a’r cwfaint garucad o dir yn Brunus, ym mhlwyf Llanegwad, rhodd Madog ab Ifor, "
        "gyda rhoddion llai yno gan Gadifor ap Caradog a Chynwrig Fychan. Y flwyddyn ganlynol talodd yr abad bymtheg marc "
        "i’r brenin, yn lle tri phalffre, am y cadarnhad hwnnw.[[cite:tly-owen-whitland]]",
        "## Eu Gyrru Allan Liw Nos",
        "Yn 1188 marchogodd Gerallt Gymro drwy diroedd yr Arglwydd Rhys gyda’r Archesgob Baldwin, ac yn ei hanes am y daith "
        "enwodd bob tŷ crefydd a safai bryd hynny, ond nid Talyllychau. O’r tawelwch hwnnw barnodd Edward Owen mai wedi 1188 "
        "y daeth y canoniaid, ac i’w trafferthion ddilyn o fewn ychydig flynyddoedd.[[cite:tly-owen-whitland]]",
        "Cyn hir bu’n rhaid i’r abaty ifanc ymladd am ei einioes. Adroddodd Gerallt Gymro, a ysgrifennai’n llym yn erbyn trachwant mynaich, yr "
        "hanes yn ei lyfr olaf, Drych yr Eglwys. Denodd abad newydd Hendy-gwyn, mam bron holl dai Sistersaidd Cymru, abad tŷ "
        "tlawd Prémontré a rhai o’i ganoniaid i Hendy-gwyn a’u perswadio i wisgo cwfl y mynach. Yna enillodd y noddwr, a "
        "gyrrwyd y canoniaid, gyda’u brodyr a’u gweision, o’u cartref liw nos gan fintai arfog, a’r mynaich yn canu’r Salve "
        "Regina mewn buddugoliaeth.[[cite:tly-owen-whitland]]",
        "Ni roddodd y canoniaid y gorau iddi. Cerddasant i Gaergaint, yn dlawd ac ar droed, a gosod eu hachos gerbron yr "
        "Archesgob Hubert Walter, a fu’n dal yr archesgobaeth o 1193 hyd 1205, a pharodd ef adfer eu tŷ a’u tiroedd iddynt. "
        "Dilynodd apeliadau yn llys y Pab yn Rhufain a gerbron barnwyr yn Lloegr. Yn y diwedd cadwodd Hendy-gwyn y faenor "
        "gyfoethog a gipiodd, fferm wenith â llawer o erydr a defaid a gwartheg dirifedi, a rhoi tiroedd eraill a swm o arian "
        "i’r canoniaid yn ei lle.[[cite:tly-owen-whitland]] Lleolodd Edward Owen y faenor honno yn Rhyddlan, yn nyffryn Teifi "
        "ger Llanbedr Pont Steffan. Erbyn 1535 roedd yn werth £29 8s 2c y flwyddyn, yr eitem unigol fwyaf yn holl ystad "
        "Hendy-gwyn.[[cite:tly-owen-churches]]",
        "Costiodd y ffraeo â Sistersiaid Hendy-gwyn ac Ystrad Fflur yn ddrud i’r canoniaid, a chyda phrinder arian bu’n rhaid "
        "cwtogi ar eu heglwys fawr.[[cite:g04-cadw-talley,g06-castlewales-talley]] Ond safodd tŷ’r Canoniaid Gwynion, a barnai "
        "Owen mai Iorwerth ei hun oedd yr abad a’u harweiniodd drwy’r frwydr.[[cite:tly-owen-whitland]]",
        "## Iorwerth, yr Abad a Ddaeth yn Esgob",
        "Pan fu farw’r Esgob Geoffrey o Dyddewi yn 1214, dewisodd y cabidwl Iorwerth, abad Talyllychau, heb un llais yn ei "
        "erbyn, gydag ewyllys da Llywelyn ab Iorwerth mae’n siŵr. Gorfodwyd y Brenin John, ychydig ddyddiau wedi iddo dderbyn "
        "y Siarter Fawr, i gytuno, a chofrestrwyd cadarnhad y brenin ar Roliau’r Patent ym Mehefin 1215.[[cite:f23c-lloyd2-iorwerth,tly-owen-whitland]] "
        "Ysgrifennodd J. E. Lloyd nad oedd amheuaeth nad Cymry oedd canoniaid Talyllychau, a bod gwaed Cymreig pur Iorwerth yn "
        "un o’r prif ddadleuon dros ei ethol.[[cite:g78-lloyd2-talley]]",
        "Mae Lloyd yn galw Iorwerth yn ddyn da a syml a lanwodd ei swydd yn dda. Gwnâi heddwch rhwng Cymry a Saeson yn amser "
        "cynnen, diwygiodd wasanaethau ei eglwys gadeiriol a pharhaodd waith adeiladu’r Esgob Peter. O’i gyfnod "
        "ef y daw’r ystatudau cynharaf o Eglwys Gadeiriol Tyddewi sydd wedi goroesi.[[cite:f23c-lloyd2-iorwerth,tly-owen-whitland]] "
        "Yn 1217, pan oedd Llywelyn wedi croesi’r Cleddau Wen ac ar fin ymosod ar Hwlffordd, Iorwerth, canon Talyllychau a "
        "wnaed yn esgob Tyddewi, a gamodd i mewn er mwyn heddwch, a thynnodd Llywelyn yn ôl ar dderbyn pedwar gwystl ar hugain "
        "gan wŷr y dref.[[cite:f23c-lloyd2-iorwerth]]",
        "## Eglwys Uchelgeisiol",
        "Cynlluniwyd yr eglwys fawr yn groes Ladin 73 metr o hyd, eglwys ag eiliau ac wyth cilfach, â thri chapel ar ochr "
        "ddwyreiniol pob transept, tŵr canol a phresbyteri sgwâr. Dim ond y gangell, y transeptau a’r tŵr a godwyd yn ôl y "
        "cynllun hwnnw. Gorffennwyd eglwys fyrrach yn gynnar yn y drydedd ganrif ar ddeg.[[cite:g06-cadw-lb-talley,g04-cadw-talley,tly-mhe,g04-coflein-talley]] "
        "Roedd y tŵr tua 29 metr o uchder ar y dechrau. Mae hanner ohono’n dal i sefyll, a’i furiau gogleddol a dwyreiniol yn "
        "codi 24 metr. Heddiw mae’r eglwys a rhan o’r clwysty’n aros, ac mae sylfeini’r gweddill yn dangos mor fawr y bwriadwyd i’r eglwys fod.[[cite:tly-mhe,g06-cadw-lb-talley,g04-coflein-talley,tly-cadw-visit]]",
        "## Abaty’r Tywysogion",
        "Parhaodd y tywysogion o linach yr Arglwydd Rhys i gefnogi’r abaty, a chladdwyd ei orŵyr Rhys Fychan ap Rhys Mechyll "
        "yma yn 1271.[[cite:g06-castlewales-talley,tly-mw]] Tua 1291 ei noddwr oedd Rhys ap Maredudd o’r un llinach.[[cite:tly-mw]] "
        "Tua 1277 dioddefodd yr abaty yn rhyfel Edward I, ac yn 1278 cymerodd Coron Lloegr yr abaty i’w dwylo ei "
        "hun.[[cite:tly-mw,g06-cadw-lb-talley]]",
        "Dilynodd siarteri brenhinol. Yn 1285 gosododd Edward I Dalyllychau dan awdurdod abaty Seisnig Welbeck. Yn 1291 "
        "ysgrifennodd abad Prémontré at y brenin yn gofyn iddo helpu abadau Newhouse a Halesowen i wasgaru canoniaid "
        "Talyllychau i dai eraill a rhoi dynion eraill yn eu lle, ac i ffrwyno ‘y gwrthwynebwyr a’r gwrthryfelwyr’ â’i rym "
        "bydol.[[cite:tly-owen-welbeck]] Er hynny, parhaodd tŷ’r Canoniaid Gwynion. Yn ddiweddarach rhoes Edward III "
        "siarter i’r abaty yn cadarnhau rhodd a wnaeth tywysogion y De yn amser Harri III.[[cite:f23c-lewis-talley]]",
        "## Rhyfel, Pla a Theyrngarwch",
        "Lleihaodd Pla Du y bedwaredd ganrif ar ddeg nifer y canoniaid a’r gweithwyr ar eu tiroedd.[[cite:tly-mhe]] Yn "
        "rhyfeloedd dechrau’r ganrif nesaf bu’r abaty’n ‘ysbeiliedig, llosgedig a bron wedi’i ddinistrio’, fel y’i "
        "disgrifiwyd yn 1410, a’r flwyddyn honno rhyddhaodd indwlt y Pab ei ganoniaid rhag teithio mwy nag wyth deg milltir i "
        "gyfarfod â swyddogion eu hurdd.[[cite:tly-mw,tly-mhe]] Yn 1427 erlidiwyd un o’i ganoniaid, Mathew ap Llywelyn Ddu, ar "
        "gyhuddiad o deyrnfradwriaeth, ac ar 30 Mai 1430 gofynnodd yr Abad Dafydd, am y trydydd tro yn hanes yr "
        "abaty, i’r brenin gymryd y tŷ i’w ofal.[[cite:tly-mhe,tly-mw]]",
        "Tua 1414 symudodd y gofal am Dalyllychau o Welbeck i abaty Halesowen, a bu’r ddau dŷ Seisnig yn dadlau pa un oedd "
        "â’r hawl iddo. Daeth Richard Redman, abad Shap ac Ymwelydd Cyffredinol yr urdd yn Lloegr, i Dalyllychau, ac mae "
        "adroddiad ei ymweliad ar 31 Awst 1497 wedi goroesi yn ei gofrestrau.[[cite:tly-mw,tly-owen-welbeck]]",
        "## Siarteri ac Abadau",
        "Ysgrifennodd Samuel Lewis fod yr abaty wedi ei waddoli mor gyfoethog fel nad oedd ei abadau fawr llai eu grym nag "
        "esgobion yr esgobaeth.[[cite:f23c-lewis-talley]] Yn wythnos y Pasg 1239, yn Aberhonddu, setlodd yr Abad Gruffudd a’i "
        "ganoniaid ddadl hir â’r Esgob Anselm o Dyddewi drwy dalu pensiwn blynyddol o chwe marc am eglwysi Llandeilo Fawr a "
        "Llanegwad, a chofnodid y pensiwn o hyd yn Llyfr Arferion Tyddewi.[[cite:tly-owen-churches]]",
        "Roedd un abad diweddarach, ychwanega Lewis, yn gyffeswr ac ysgrifennydd i Syr Rhys ap Thomas, a chofnodir gan Lewis mai ei "
        "ddylanwad ef oedd y tu ôl i’r rhan a gymerodd Rhys dros Harri Tudur, Iarll Richmond, a ddaeth yn 1485 yn Harri VII. "
        "Felly bu gan abaty’r Arglwydd Rhys law mewn gosod brenin o waed Cymreig ar yr "
        "orsedd.[[cite:f23c-lewis-talley]]",
        "## Y Beirdd",
        "Mae gan Dalyllychau ei le ei hun yn hanes bardd mwyaf Cymru. Mae’r Bywgraffiadur Cymreig yn cofnodi bod bedd "
        "Dafydd ap Gwilym dan ywen yn Ystrad Fflur, a bod Abaty Talyllychau hefyd yn hawlio ei fedd. Ywen Ystrad Fflur yw’r ywen "
        "y canodd ei gyd-fardd Gruffudd Gryg gerdd iddi.[[cite:tly-dwb-dafydd]] Felly mae dau abaty’r Arglwydd Rhys, yr un "
        "Sistersaidd a’r un Premonstratensaidd, ill dau’n cael eu henwi’n orweddfan y bardd.",
        "## Wyth Canon ar y Diwedd",
        "Parhaodd yr abaty hyd y Diddymiad. Rhoddodd y Valor Ecclesiasticus tua 1535 incwm clir o £136 iddo, dan y £200 a "
        "nodai’r tai llai, a chaewyd ef yn 1536, yn y don gyntaf o ddiddymu, gydag wyth canon. Cyfrifodd Lewis ei incwm yn "
        "£153 1s 4c.[[cite:tly-mw,g06-coflein-talley,f23c-lewis-talley]]",
        "## Eglwys y Plwyf",
        "Wedi diddymu’r abaty bu ei bresbyteri a’i gôr yn eglwys y plwyf.[[cite:g06-cadw-lb-talley,g06-coflein-talley]] Erbyn "
        "1773 roedd hen eglwys Sant Mihangel wedi mynd yn adfail, ac ailadeiladodd y plwyfolion hi yn null Groeg ar eu traul "
        "eu hunain, gan gymryd y cerrig yn bennaf o’r abaty. Mae Coflein yn dyddio’r "
        "eglwys newydd i 1772–3. Gwerthwyd cloch fawr yr abaty i helpu talu am y gwaith, ac yn nydd Lewis roedd yn hongian yn "
        "Eglwys Gadeiriol Caerwysg.[[cite:f23c-lewis-talley,g06-coflein-talley]]",
        "O hynny ymlaen aeth yr adfeilion yn chwarel i adeiladwyr yr ardal, ac yn 1845 syrthiodd rhan fawr o furiau’r "
        "eglwys.[[cite:g06-cadw-lb-talley,tly-mhe]] Yn 1933 rhoddwyd yr adfeilion yng ngofal Comisiynwyr Gweithfeydd Ei "
        "Fawrhydi, a dechreuwyd clirio a chryfhau’r olion.[[cite:g06-cadw-lb-talley,g06-coflein-talley,g04-cadw-talley]]",
        "## Y Plwyf wrth y Llynnoedd",
        "Yn 1841 roedd 1,068 o bobl yn y plwyf, yn byw mewn dau bentref bach, Talyllychau a Chwm-du, a chynhelid ffair fach "
        "yno ar 6 Awst. Bu yno unwaith bum capel anwes. Cofid dau ohonynt yn unig yn enwau caeau bach, Mynwent Capel "
        "Llanfihangel a Mynwent Capel Crist, ac roedd gan y plwyf gapeli’r Bedyddwyr a’r Methodistiaid "
        "Calfinaidd.[[cite:f23c-lewis-talley]]",
        "## Emanuel Bowen, y Gwneuthurwr Mapiau",
        "Rhoddodd y plwyf hefyd un o wneuthurwyr mapiau mawr Prydain. Ganed Emanuel Bowen tua 1694 yn Nhalyllychau, ac aeth i "
        "Lundain, lle cafodd ei brentisio i’r gwneuthurwr globau ac offerynnau Charles Price.[[cite:tly-apmr-bowen,g73-gac-bowen]] "
        "Yn 1729 cyhoeddodd ei New and Accurate Map of South Wales ei hun, gyda phum golygfa o drefi Cymru. Tua 1747 daeth yn "
        "ddaearyddwr i’r Brenin Siôr II, a’i enwi’n wneuthurwr mapiau i Louis XV o Ffrainc hefyd. Hoffai lenwi ei fapiau â "
        "nodiadau am hanes, pridd, masnach a threfi’r lleoedd a ddangosent.[[cite:g73-gac-bowen,tly-apmr-bowen]]",
        "Lluniodd saith deg o fapiau ar gyfer ei Complete System of Geography yn 1744–47, a chyda Thomas Kitchin gwnaeth fapiau "
        "sirol ar gyfer y Large English Atlas yn 1760. Bu farw yn 1767, ac roedd ei fab Thomas yn ysgythrwr ac yn wneuthurwr "
        "mapiau hefyd.[[cite:g73-gac-bowen]]",
        "## Ymweld â Thalyllychau",
        "Mae’r abaty yng ngofal Cadw ac ar agor am ddim ar unrhyw adeg resymol yng ngolau dydd, wrth y B4302 chwe milltir i’r "
        "gogledd o Landeilo; mae lle i ddau gar, a’r orsaf reilffordd agosaf yw Llangadog.[[cite:tly-cadw-visit]] Cerddwch yn "
        "gyntaf at y groesfa, lle mae darn uchel y tŵr yn dal i godi bron i’w lawn uchder, ac edrychwch i fyny ar ei furiau "
        "gogleddol a dwyreiniol. Yna dilynwch sylfeini corff yr eglwys tua’r gorllewin i weld pa mor bell y "
        "bwriadwyd i’r eglwys ymestyn, a’r hyn sy’n aros o’r clwysty wrth ei ymyl.[[cite:tly-cadw-visit,g06-cadw-lb-talley,g04-coflein-talley]] "
        "Saif eglwys Sant Mihangel o 1772–3 gerllaw, wedi’i chodi o gerrig yr abaty ei hun, ac mae’r llynnoedd gerllaw, "
        "fel yr oeddent yn nydd y canoniaid.[[cite:g06-coflein-talley,f23c-lewis-talley]]",
        "O’r Arglwydd Rhys a chanoniaid Amiens i’r Esgob Iorwerth yn Nhyddewi, o’r daith hir ar droed i Gaergaint i’r abad a "
        "gynghorai Syr Rhys ap Thomas, cadwodd Canoniaid Gwynion Talyllychau eu hunig dŷ yng Nghymru am dair canrif a hanner. "
        "Mae tŵr abaty’r Arglwydd Rhys yn dal i godi yn ei ddyffryn tawel heddiw, ym mhen y ddau lyn a roes i Dalyllychau ei "
        "enw.[[cite:f23c-lewis-talley,g06-castlewales-talley]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, sylfaenydd yr abaty",
        "-> place-dinefwr.html | Dinefwr, prif lys yr Arglwydd Rhys",
        "-> place-whitland-abbey.html | Abaty Hendy-gwyn",
        "-> place-strataflorida.html | Ystrad Fflur, abaty Sistersaidd yr Arglwydd Rhys",
        "-> person-dafydd-ap-gwilym.html | Dafydd ap Gwilym",
        "-> person-rhys-ap-thomas.html | Syr Rhys ap Thomas",
        "-> town-talley.html | Pentref Talyllychau a’i lynnoedd",
        "-> town-llandeilo.html | Llandeilo",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
