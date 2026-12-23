"""Abaty Dinas Basing, Basingwerk Abbey: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026: "add
all the cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is "basingwerk".
This text takes the place of the older LONG["basingwerk"] (place_long_medieval_c.py), GROW["basingwerk"]
(place_grow_medieval_c.py) and ADD["place:basingwerk"] (five_b25a.py), which are folded in here; their CITES stay where
they were.

New sources, prefix bsw-: Monastic Wales, the site record for Basingwerk and its people pages for Abbot Thomas Pennant
and Gutun Owain (read 14 Dec 2026). House rules (EDITORIAL.md): the princes' gifts told proudly; Owain Gwynedd's wars
told as the chronicle and Lewis give them; never "Celts"."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["bsw-mw-site"] = src(
    "Monastic Wales: Basingwerk", "Monastic Wales: Dinas Basing", "Site details: Basingwerk (Abbey)",
    "Monastic Wales (Bangor, Cardiff, Lampeter and Swansea universities)",
    "Monastic Wales (prifysgolion Bangor, Caerdydd, Llanbed ac Abertawe)",
    "Founded about 1131 (the community arrived in 1131, no later than 1132) by Earl Ranulf II of Chester as a Savigniac "
    "house, dedicated to the Virgin Mary, in the diocese of St Asaph; Cistercian from 1147; a dependency of Buildwas from "
    "1157, when it probably moved site; Gerald of Wales and Archbishop Baldwin stayed in 1188; Gelli given by Llywelyn ab "
    "Iorwerth before 1240; in 1240 Dafydd ap Llywelyn granted the church of Holywell and the shrine chapel of St Winifred, "
    "kept until the Dissolution; in 1253 the General Chapter allowed St Winifred’s feast (3 November) to be kept as a "
    "Feast of Twelve Lessons; damage in the wars of 1276–7 and 1282–3; about 1280 Edward I made a monk chaplain of Flint "
    "castle; £100 compensation in 1284; royal grants of a weekly market at Glossop (1290) and at Holywell (1292); Taxatio "
    "income about 1291 £68 8s 0d; in 1295 the abbot was summoned to parliament, one of four Welsh Cistercian abbots; about "
    "1346 the abbot complained of the cost of hospitality, the house standing near the road; about twenty monks in 1347; "
    "described as ruinous about 1355; about 1405 pilgrims were encouraged to the shrine to raise money for rebuilding; in "
    "1416 Henry V made a pilgrimage on foot from Shrewsbury to the shrine; Abbot Thomas Pennant (1481–1522) restored the "
    "house; about three monks under Abbot Nicholas, 1526–36; Valor Ecclesiasticus net income about 1535 £150 7s 3d; "
    "monastic life ended by spring 1537; site leased to Hugh Starkey on 10 May 1537; sold in 1540 to Henry ap Harry of "
    "Llansa and Peter Mutton of Meliden, later held by the Mostyns of Talacre; in State care from 1923; patrons and "
    "benefactors include Henry II, Llywelyn ab Iorwerth, Dafydd ap Llywelyn, Owain Brogyntyn and Edward I; poets Guto’r "
    "Glyn, Gutun Owain and Tudur Aled; the Black Book of Basingwerk is in the National Library of Wales.",
    "Sefydlwyd tua 1131 (cyrhaeddodd y gymuned yn 1131, ddim hwyrach na 1132) gan yr Iarll Ranulf II o Gaer yn dŷ "
    "Safinaidd, wedi’i gysegru i’r Forwyn Fair, yn esgobaeth Llanelwy; Sistersaidd o 1147; dibynnol ar Buildwas o 1157, "
    "pan symudodd safle mae’n debyg; arhosodd Gerallt Gymro a’r Archesgob Baldwin yn 1188; rhoddodd Llywelyn ab Iorwerth y "
    "Gelli cyn 1240; yn 1240 rhoddodd Dafydd ap Llywelyn eglwys Treffynnon a chapel creirfa Gwenfrewi, a gadwyd hyd y "
    "Diddymu; yn 1253 caniataodd y Cabidwl Cyffredinol gadw gŵyl Gwenfrewi (3 Tachwedd) yn Ŵyl Deuddeg Llith; difrod yn "
    "rhyfeloedd 1276–7 a 1282–3; tua 1280 gwnaeth Edward I fynach yn gaplan castell y Fflint; £100 o iawndal yn 1284; "
    "marchnad wythnosol yn Glossop (1290) ac yn Nhreffynnon (1292); incwm y Taxatio tua 1291 £68 8s 0c; yn 1295 gwysiwyd "
    "yr abad i’r senedd, un o bedwar abad Sistersaidd o Gymru; tua 1346 cwynodd yr abad am gost lletygarwch, a’r tŷ ger y "
    "ffordd; tua ugain mynach yn 1347; disgrifiwyd yn adfeiliedig tua 1355; tua 1405 anogwyd pererinion i’r greirfa i godi "
    "arian i ailgodi; yn 1416 cerddodd Harri V ar bererindod o Amwythig i’r greirfa; adferodd yr Abad Tomos Pennant "
    "(1481–1522) y tŷ; tua thri mynach dan yr Abad Niclas, 1526–36; incwm clir yn y Valor Ecclesiasticus tua 1535 "
    "£150 7s 3c; daeth y bywyd mynachaidd i ben erbyn gwanwyn 1537; prydleswyd y safle i Hugh Starkey ar 10 Mai 1537; "
    "gwerthwyd yn 1540 i Harri ap Harri o Lanasa a Peter Mutton o Allt Melyd, wedyn yn eiddo i Fostyniaid Talacre; yng ngofal "
    "y wladwriaeth o 1923; ymhlith y noddwyr mae Harri II, Llywelyn ab Iorwerth, Dafydd ap Llywelyn, Owain Brogyntyn ac "
    "Edward I; beirdd: Guto’r Glyn, Gutun Owain a Tudur Aled; mae Llyfr Du Basing yn Llyfrgell Genedlaethol Cymru.",
    url="https://monasticwales.org/site/24")

CITES["bsw-mw-pennant"] = src(
    "Monastic Wales: Thomas Pennant", "Monastic Wales: Tomos Pennant", "People: Thomas Pennant, abbot of Basingwerk",
    "Monastic Wales", "Monastic Wales",
    "Abbot of Basingwerk about 1481–1522, of a leading north Wales family; he made Basingwerk a centre of patronage of "
    "the Welsh bards and restored the fortunes of the house; a number of poems praise his hospitality, the building works "
    "he completed and his other achievements; Tudur Aled called him a godly man with a fine taste for minstrelsy and a "
    "generous patron of the bards, and wrote one of the finest poems for him, a cywydd; he was responsible for buildings "
    "at Holywell; the marginal notes in yellow ink in the Black Book of Basingwerk were probably added by him; his third "
    "son, Nicholas, was the last abbot of Basingwerk.",
    "Abad Dinas Basing tua 1481–1522, o un o brif deuluoedd gogledd Cymru; gwnaeth Ddinas Basing yn ganolfan nawdd i’r "
    "beirdd ac adfer ffyniant y tŷ; mae nifer o gerddi’n canmol ei letygarwch, y gwaith adeiladu a gwblhaodd a’i "
    "orchestion eraill; galwodd Tudur Aled ef yn ŵr duwiol â chwaeth gain at gerdd ac yn noddwr hael i’r beirdd, a chanu "
    "iddo un o’i gerddi gorau, cywydd; ef oedd yn gyfrifol am adeiladau yn Nhreffynnon; ef, mae’n debyg, a ychwanegodd y "
    "nodiadau ymyl mewn inc melyn yn Llyfr Du Basing; ei drydydd mab, Niclas, oedd abad olaf Dinas Basing.",
    url="https://monasticwales.org/person/71")

CITES["bsw-mw-gutun"] = src(
    "Monastic Wales: Gutun Owain", "Monastic Wales: Gutun Owain", "People: Gutun Owain (Gruffudd ap Huw ab Owain)",
    "Monastic Wales", "Monastic Wales",
    "Poet, active about 1451–1498, one of the most proficient Welsh bards of the late fifteenth century, with over sixty "
    "poems surviving; his chief patrons were the abbots of Valle Crucis; he frequented Basingwerk Abbey and composed a "
    "poem in honour of its abbot, Thomas Pennant, and wrote part of the Black Book of Basingwerk (National Library of "
    "Wales MS 7006D).",
    "Bardd, yn ei flodau tua 1451–1498, un o feirdd medrusaf diwedd y bymthegfed ganrif, gyda dros drigain o’i gerddi "
    "wedi goroesi; ei brif noddwyr oedd abadau Glyn-y-groes; mynychai Abaty Dinas Basing a chanodd gerdd i’w abad, Tomos "
    "Pennant, ac ysgrifennodd ran o Lyfr Du Basing (Llawysgrif Llyfrgell Genedlaethol Cymru 7006D).",
    url="https://monasticwales.org/person/72")

LONG["basingwerk"] = dict(
    en=[
        "Abaty Dinas Basing, Basingwerk Abbey, lies at Greenfield, a mile below Holywell and St Winefride’s Well, where the "
        "Greenfield Valley opens on to the shore of the Dee. Given gifts by the Welsh princes and keeper of the shrine of "
        "Gwenffrewi, it was a home of Welsh poetry and learning among the Cymry (the Welsh), linked with the Black Book of "
        "Basingwerk, and today it is the starting point of the North Wales Pilgrim’s Way.[[cite:g25-cadw-basingwerk,"
        "g04-dhi-basingwerk,g78-britexp-basingwerk,nlw-basingwerk]]",
        "|| Founded | 1131, by Ranulf, earl of Chester, for monks of Savigny; Cistercian from 1147[[cite:g04-dhi-basingwerk,"
        "g04-cadw-basingwerk-lb,bsw-mw-site]]",
        "|| Dedicated to | The Virgin Mary, in the diocese of St Asaph[[cite:bsw-mw-site]]",
        "|| Monks | Built for an abbot and twelve monks; about twenty in 1347[[cite:g04-dhi-basingwerk,bsw-mw-site]]",
        "|| Church | Early 13th century, with a seven-bay aisled nave[[cite:g04-cadw-basingwerk-lb]]",
        "|| Patrons | Owain Brogyntyn, Llywelyn the Great, Dafydd ap Llywelyn, Llywelyn ap Gruffudd[[cite:bsw-mw-site,"
        "bk3b-lloyd2-basing,g78-lloyd2-basingwerk]]",
        "|| Dissolved | 1536–7[[cite:g25-lb-basingwerk,bsw-mw-site]]",
        "|| Today | Grade I listed, in the care of Cadw[[cite:g25-lb-basingwerk,g25-cadw-basingwerk]]",
        "## Dinas Basing",
        "Long before the monks came, the Cymry called this place Dinas Basing. It was the old stronghold at the northern end "
        "of Wat’s Dyke, on the low ground where the hills of Tegeingl come down to the estuary of the Dee.[[cite:"
        "bk3b-lloyd2-basing]] Whoever held it held the coast road into Gwynedd, and that is why so much of the story of the "
        "abbey is a story of war as well as prayer.",
        "The abbey was founded about 1131 by Ranulf de Gernon, earl of Chester, as a house of the order of Savigny. The "
        "community had arrived by 1132 at the latest.[[cite:g04-dhi-basingwerk,bsw-mw-site]] The first monks "
        "lived at the nearby Norman fort of Hen Blas.[[cite:g78-britexp-basingwerk]] In 1147 the Savigniac houses were taken "
        "into the Cistercian order, and Basingwerk became Cistercian with them. In 1157 it was placed under the Cistercian "
        "abbey of Buildwas, and it was then that the monks moved to the site where the ruins stand.[[cite:"
        "g24-dhi-basingwerk,g25-lb-basingwerk,bsw-mw-site]] The house was built for an abbot and twelve monks, with lay "
        "brothers to work its lands until the fourteenth century, and its plan is the plan of a typical Cistercian house.[[cite:"
        "g04-dhi-basingwerk,g25-lb-basingwerk]]",
        "## Owain Gwynedd’s Country",
        "The country around the abbey was fought over again and again. An early castle at Basingwerk, raised by "
        "Richard, earl of Chester, to guard the abbey, had already been destroyed by the Cymry in the reign of Stephen.[[cite:"
        "f25a-lewis-holywell]] In 1150 Ranulph, earl of Chester, and Madog ap Maredudd, prince of Powys, came against Owain "
        "Gwynedd, and he met them at Coleshill, near Basingwerk. With his men eager for the fight, Samuel Lewis wrote, he "
        "gave battle and won ‘a brilliant victory’ over an enemy greater in number.[[cite:f25a-lewis-holywell]]",
        "In 1157 Henry II brought a great army to the plain of Chester to subdue Gwynedd. Owain Gwynedd camped his army at "
        "Basingwerk and raised dykes there, blocking the king’s road. The king split his army, sending earls and barons along "
        "the shore while he himself went through the wood. There Owain’s sons Dafydd and Cynan fell on the king’s men in the "
        "trackless wood, and the king, after losing many men, barely escaped to the open country.[[cite:g04-bj-1155]] Gerald "
        "of Wales placed the fight ‘in a narrow wooded pass near Coleshill’, and Coflein places it between Dinas "
        "Basing and Hawarden, near Ewloe.[[cite:g07-coflein-coleshill]]",
        "After the fighting in the woods, Henry II rebuilt the castle of Basingwerk and left it strongly held, and Samuel "
        "Lewis records that he also founded a house of Knights Templars near by, to guard the "
        "pilgrims going to the shrine of Gwenffrewi. The Cymry attacked the castle twice and were driven back both times. "
        "Then in 1165, under Owain Gwynedd, they beat its garrison and pulled down the castle so completely that not a trace "
        "of it was left, and the coast of Flintshire was won back.[[cite:f25a-lewis-holywell]]",
        "## Gerald’s Night at the Abbey",
        "The abbey welcomed travellers of a gentler kind as well. In 1188 Gerald of Wales lodged a night at Basingwerk with "
        "Archbishop Baldwin, as they journeyed round Wales preaching the crusade, and in his book he calls the house "
        "‘Cellula de Basingwerk’, the little cell of Basingwerk.[[cite:f25a-lewis-holywell,bsw-mw-site]] Standing beside the "
        "coast road, the abbey went on giving shelter for centuries: about 1346 its abbot told the king that the house bore "
        "a heavy cost in hospitality because it stood so near the road.[[cite:bsw-mw-site]]",
        "## Gifts of the Princes",
        "Welsh princes and English nobles alike gave the abbey lands.[[cite:g04-dhi-basingwerk]] Henry II is counted among "
        "its patrons, and Owain Brogyntyn, the son of Madog ap Maredudd of Powys, gave it Gwernhefin and Llyn Tegid in "
        "Penllyn, so that the monks of the Dee shore had lands far inland beside the lake at Bala.[[cite:bsw-mw-site,"
        "bk3b-lloyd2-basing]] Before 1240 Llywelyn ab Iorwerth, Llywelyn the Great, gave them Gelli.[[cite:bsw-mw-site]]",
        "-> person-owain-brogyntyn.html | Owain Brogyntyn, giver of Llyn Tegid",
        "The greatest gift came from his son. In 1240 Dafydd ap Llywelyn gave the abbey Holywell church, its pilgrimage "
        "chapel and the shrine of St Winefride, Ffynnon Gwenffrewi, and the abbey kept them until the Dissolution.[[cite:"
        "g78-britexp-basingwerk,bsw-mw-site]] Then, on 8 April 1247, Llywelyn ap Gruffudd granted Basingwerk a charter, which "
        "shows that Penllyn was among his lands in the years when he and his brother Owain shared Gwynedd.[[cite:"
        "g78-lloyd2-basingwerk,bk3b-lloyd2-basing]] So three generations of the princes of Gwynedd stood behind the abbey.",
        "The monks farmed what they were given. At one time the abbey had grazing for more than 2,000 sheep.[[cite:"
        "g78-britexp-basingwerk]] It held lands across the border too, and in 1290 the king allowed it a weekly market at "
        "Glossop, followed in 1292 by a weekly market at Holywell itself.[[cite:bsw-mw-site]] The stream that runs down the "
        "valley from the well turned the abbey’s corn mill, and among its mills was a corn mill in the Greenfield Valley.[[cite:"
        "g24-lewis-holywell,g24-cpat-holywell]]",
        "## The Well of Gwenffrewi",
        "Holywell takes its Welsh name, Treffynnon, ‘the town of the well’, from one of the most powerful springs in the "
        "island.[[cite:g24-lewis-holywell]] It springs where St Beuno brought his niece Gwenffrewi back to life, "
        "and it has been a place of pilgrimage since at least 1115.[[cite:g63-cadw-holywell,g24-cpat-holywell]] In 1253 the "
        "General Chapter of the Cistercians allowed the monks of Basingwerk to keep the feast of St Winefride, on 3 November, "
        "as a Feast of Twelve Lessons, one of the high days of their year.[[cite:bsw-mw-site]]",
        "Pilgrims of every rank came from all parts of the kingdom.[[cite:g24-lewis-holywell]] About 1405 they were "
        "encouraged to visit the shrine to raise money for rebuilding, and in 1416 King Henry V made a pilgrimage on foot all "
        "the way from Shrewsbury to the well.[[cite:bsw-mw-site]] In the reign of Henry V Pope Martin V granted the abbey "
        "indulgences for the pilgrims.[[cite:f25a-lewis-holywell]] The richly carved chapel over the well dates from the late "
        "fifteenth century, the water rising into a star-shaped basin under a vaulted ceiling and flowing into an outdoor pool "
        "where pilgrims still bathe.[[cite:g63-cadw-holywell]] It is the only shrine in Britain to have come through the "
        "Reformation, and Cadw counts it the oldest continually visited pilgrim site in Britain.[[cite:g24-cpat-holywell,"
        "g63-cadw-holywell]]",
        "## War and Recovery",
        "The wars of Edward I fell hard on a house that stood on the road into Gwynedd. The abbey was badly damaged in "
        "1276–7 and again in 1282–3, and in 1284 the king paid it £100 in compensation. About 1280 Edward I had made one of "
        "its monks chaplain of his new castle at Flint, a few miles along the shore.[[cite:bsw-mw-site]] About 1291 the "
        "abbey’s income was assessed at £68 8s 0d.[[cite:bsw-mw-site]]",
        "Its standing grew all the same. In the time of Edward I it was raised to the rank of a mitred abbey, and Samuel Lewis "
        "records that its abbot was summoned to five parliaments.[[cite:f25a-lewis-holywell]] In 1295 the abbot of "
        "Basingwerk was one of four Welsh Cistercian abbots summoned to the king’s parliament.[[cite:bsw-mw-site]] In 1347 "
        "there were about twenty monks, but hard years followed, and about 1355 the house was described as ruinous.[[cite:"
        "bsw-mw-site]]",
        "## Abbot Thomas Pennant",
        "The abbey’s great age came at the end of its life. In 1481 Thomas Pennant, of a leading north Wales family, became "
        "abbot, and he ruled until 1522. He restored the fortunes of the house and made Basingwerk a centre for the patronage "
        "of the Welsh bards.[[cite:bsw-mw-pennant,g78-britexp-basingwerk]] Much of what stands is his work, and a number of "
        "poems praise his hospitality, the building works he completed and his other achievements.[[cite:"
        "g78-britexp-basingwerk,bsw-mw-pennant]] He was responsible for buildings at Holywell as well.[[cite:bsw-mw-pennant]]",
        "Monastic Wales records that Tudur Aled called him a godly man with a fine taste for minstrelsy and a generous patron "
        "of the bards, and wrote for him one of his finest poems, a cywydd.[[cite:bsw-mw-pennant]] In the early sixteenth "
        "century the abbey built new guest quarters so attractive that visitors flocked there and had to be served in two "
        "sittings.[[cite:g04-dhi-basingwerk]] The marginal notes in yellow ink in the Black Book of Basingwerk were "
        "added by the abbot himself, and his third son, Nicholas, became the last abbot of Basingwerk.[[cite:bsw-mw-pennant]]",
        "## Gutun Owain and the Black Book",
        "Among the poets who came to the abbey the greatest scholar was Gutun Owain, or Gruffudd ap Huw ab Owain, a gentleman "
        "of Dudleston in the lordship of Oswestry, who flourished from about 1460 to about 1498. A bardic disciple of Dafydd "
        "ab Edmwnd, he became a pencerdd of great skill.[[cite:pg-gutun-dwb]] He frequented Basingwerk and composed a poem "
        "in honour of Abbot Thomas Pennant.[[cite:bsw-mw-gutun]]",
        "Gutun was a genealogist of repute, and his manuscripts hold, in his fine hand, the old Bruts, the lives and "
        "genealogies of the saints, the bardic grammars, religious prose, medical and astronomical works, Welsh proverbs and "
        "the pedigrees of noble families. His is the earliest copy of the Welsh Book of Heraldry, and of the Grammar with "
        "Dafydd ab Edmwnd’s rules, which formed the basis of the sixteenth-century treatises on Welsh prosody. Later "
        "genealogists took him as their authority on the pedigrees of Gwynedd, Powys and the March, and he was one of the "
        "main authorities used by the commission appointed to trace the Welsh descent of Henry VII.[[cite:pg-gutun-dwb]]",
        "The abbey gives its name to the Black Book of Basingwerk, now in the National Library of Wales as MS 7006D.[[cite:"
        "bsw-mw-gutun,nlw-basingwerk]] The National Library records that it was copied at Valle Crucis, with pages 89 to 308 "
        "in the hand of Gutun Owain, whose continuation of the chronicle runs to 1461. It holds Ystoria Dared, Brut y "
        "Brenhinedd, Brenhinedd y Saesson and Brut y Tywysogion, and its medieval wooden boards survive.[[cite:nlw-basingwerk]] "
        "Gutun’s biographer places him at Basingwerk, where he wrote his part of the book, with a large part of Brut "
        "Tysilio and the whole of Brut y Saeson down to 1461.[[cite:pg-gutun-dwb]]",
        "The University of Sheffield’s study of the Cistercians in Wales links the abbey with the writing of Brut y Tywysogion "
        "itself, the Chronicle of the Princes, and with the Book of Aneirin.[[cite:g04-dhi-basingwerk]] Monastic Wales also names Guto’r Glyn and Tudur "
        "Aled among the poets of the house.[[cite:bsw-mw-site]]",
        "## Tudur Aled",
        "Tudur Aled, who flourished from 1480 to 1526, was born in the parish of Llansannan, of gentle birth on his father’s "
        "side. He called Dafydd ab Edmwnd ‘an uncle by blood’ and his teacher, and he became a bard of great distinction and "
        "influence, one of the two bards behind the Caerwys eisteddfod, where he was made a chaired teacher.[[cite:"
        "g26-dwb-aled]]",
        "He sang to the saint of the well as well as to the abbot. The Lives of the British Saints records that Tudur Aled "
        "wrote a cywydd in honour of Gwenffrewi, setting out her story and the miracles at her well.[[cite:"
        "g79-lbs-gwenfrewi-aled]] He died at Carmarthen and was buried in the Friars’ graveyard there in the habit of a Grey "
        "Friar.[[cite:g26-dwb-aled]]",
        "## The Dissolution",
        "By the time of the Dissolution the community was small: about three monks lived there under Abbot Nicholas between "
        "1526 and 1536.[[cite:bsw-mw-site]] In 1535 the king’s valuers set its clear income at £150 7s 3d, and Samuel Lewis "
        "gave its yearly income as £157 15s. 2d.[[cite:bsw-mw-site,f25a-lewis-holywell]] It fell in the first phase of the "
        "Dissolution, in 1536, and monastic life there had ended by the spring of 1537.[[cite:g04-dhi-basingwerk,"
        "g25-lb-basingwerk,bsw-mw-site]]",
        "On 10 May 1537 the site was leased to Hugh Starkey, and in 1540 it was sold to Henry ap Harry of Llanasa and Peter "
        "Mutton of Meliden. Later it passed to the Mostyns of Talacre.[[cite:bsw-mw-site,f25a-lewis-holywell,g25-lb-basingwerk]] "
        "The choir stalls were carried off to the church of St Mary on the Hill in Chester, and the lead of the church roof "
        "was used to repair Holt Castle.[[cite:g78-britexp-basingwerk]]",
        "The monks were gone, but the well they had kept drew pilgrims still. King James II visited St Winefride’s shrine on "
        "29 August 1687, and Samuel Lewis noted that he was the last pilgrim of royal lineage to come there.[[cite:"
        "f25a-ku-winefride,g24-lewis-holywell]]",
        "## The Valley of Mills",
        "The abbey now stands within Greenfield Valley Heritage Park, 70 acres of woodland, lakes and old works. The water "
        "running down from the hills of Holywell to the Dee, the same stream that turned the abbey’s corn mill, once drove "
        "about twenty factories, copper and cotton the chief of them.[[cite:g25-greenfieldvalley,cx-greenfield-cadw,"
        "g73-lewis-holywell]]",
        "In 1777 Mr Smalley brought cotton spinning to Holywell, building a mill on the same plan as the one Sir Richard "
        "Arkwright had lately raised at Cromford, and soon a wealthy company from Lancashire joined him, bringing Arkwright’s "
        "improved machinery. The company built the Upper Mill in 1783, the Lower Mill in 1787 and the Crescent Mill in 1791. "
        "Between them they spun on average 26,096 pounds of cotton thread a week and gave work to nearly a thousand people.[[cite:"
        "g73-lewis-holywell]]",
        "The Parys Mine Company of Thomas Williams built a mill for rolling sheet copper here in 1781 and the Hammer Mill in "
        "1783, and the Meadow Mill of 1788 made copper rollers for printing cloth. At the Battery Works the noise of the "
        "hammers gave the place its name. The copper bolts used in shipbuilding were first made here under patent, and the "
        "royal dockyards had their copper sheathing from these works.[[cite:g73-lewis-holywell,g25-coflein-greenfieldmills,"
        "cx-greenfield-cadw]] Beside the abbey ruins the park keeps a farm and a museum of its collections, which tell of "
        "places such as Spring Gardens School and the Holywell Textile Mill.[[cite:g25-greenfieldvalley]]",
        "## Visiting Basingwerk",
        "The abbey passed into State care in 1923 and is looked after by Cadw, beside Greenfield Valley Heritage Park, a mile "
        "from St Winefride’s Chapel and Well.[[cite:bsw-mw-site,g25-cadw-basingwerk]] The oldest part is the chapter house of "
        "the 1100s, in the east range of the cloister; most of what stands, the church, cloister and monks’ buildings, dates "
        "from the thirteenth century.[[cite:g25-cadw-basingwerk,g24-dhi-basingwerk]] Walk the line of the church, with its "
        "seven-bay aisled nave, then cross the cloister to the monks’ dining hall of the mid-thirteenth century, the "
        "best-kept room of all.[[cite:g04-cadw-basingwerk-lb,g78-britexp-basingwerk]] The outline of the old precinct still "
        "shows in the turf.[[cite:bsw-mw-site]]",
        "From here the North Wales Pilgrim’s Way sets out for Bardsey, and a walk up the valley path, past the mill ponds and "
        "the ruins of the works, leads to the well of Gwenffrewi itself.[[cite:g25-cadw-basingwerk,g25-greenfieldvalley]]",
        "So the ruins at Greenfield hold many stories in one place. Here Owain Gwynedd camped against a king and later threw "
        "down the king’s castle; here Gerald slept on his journey through Wales; here three generations of the princes of "
        "Gwynedd gave their gifts, and the monks kept the well of Gwenffrewi for three hundred years. Here Abbot Thomas "
        "Pennant welcomed the poets, and Gutun Owain wrote the chronicle of the princes in his fine hand. And the stream that "
        "turned the monks’ mill went on to drive the copper and cotton works of a new age.[[cite:f25a-lewis-holywell,"
        "bsw-mw-site,bsw-mw-pennant,pg-gutun-dwb]]",
        "-> town-holywell.html | Holywell and St Winefride’s Well",
        "-> place-greenfield.html | The Greenfield Valley",
        "-> person-gutun-owain.html | Gutun Owain, poet and genealogist",
        "-> person-tudur-aled.html | Tudur Aled, poet",
        "-> book-basingwerk.html | The Black Book of Basingwerk",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Gorwedd Abaty Dinas Basing ym Maes-glas, filltir islaw Treffynnon a Ffynnon Gwenffrewi, lle mae Dyffryn Maes-glas "
        "yn agor ar lan aber Dyfrdwy. Cafodd roddion gan y tywysogion Cymreig a bu’n geidwad creirfa Gwenffrewi; bu’n gartref "
        "i farddoniaeth a dysg Gymraeg, yn gysylltiedig â Llyfr Du Basing, a heddiw dyma fan cychwyn Llwybr Pererinion "
        "Gogledd Cymru.[[cite:g25-cadw-basingwerk,g04-dhi-basingwerk,g78-britexp-basingwerk,nlw-basingwerk]]",
        "|| Sefydlwyd | 1131, gan Ranulf, iarll Caer, i fynaich Savigny; Sistersaidd o 1147[[cite:g04-dhi-basingwerk,"
        "g04-cadw-basingwerk-lb,bsw-mw-site]]",
        "|| Cysegrwyd i | Y Forwyn Fair, yn esgobaeth Llanelwy[[cite:bsw-mw-site]]",
        "|| Mynaich | Wedi’i godi i abad a deuddeg mynach; tua ugain yn 1347[[cite:g04-dhi-basingwerk,bsw-mw-site]]",
        "|| Eglwys | O ddechrau’r 13eg ganrif, â chorff saith cilfach ag eiliau[[cite:g04-cadw-basingwerk-lb]]",
        "|| Noddwyr | Owain Brogyntyn, Llywelyn Fawr, Dafydd ap Llywelyn, Llywelyn ap Gruffudd[[cite:bsw-mw-site,"
        "bk3b-lloyd2-basing,g78-lloyd2-basingwerk]]",
        "|| Diddymwyd | 1536–7[[cite:g25-lb-basingwerk,bsw-mw-site]]",
        "|| Heddiw | Rhestredig Gradd I, yng ngofal Cadw[[cite:g25-lb-basingwerk,g25-cadw-basingwerk]]",
        "## Dinas Basing",
        "Ymhell cyn i’r mynaich ddod, Dinas Basing oedd enw’r Cymry ar y lle hwn. Hon oedd yr hen gaer ym mhen gogleddol "
        "Clawdd Wat, ar y tir isel lle mae bryniau Tegeingl yn disgyn at aber Dyfrdwy.[[cite:bk3b-lloyd2-basing]] Pwy bynnag "
        "a’i daliai a ddaliai ffordd yr arfordir i mewn i Wynedd, a dyna pam y mae cymaint o hanes yr abaty yn hanes rhyfel "
        "yn ogystal â gweddi.",
        "Sefydlwyd yr abaty tua 1131 gan Ranulf de Gernon, iarll Caer, yn dŷ o urdd Savigny. Roedd y gymuned wedi "
        "cyrraedd erbyn 1132 fan bellaf.[[cite:g04-dhi-basingwerk,bsw-mw-site]] Bu’r mynaich cyntaf yn byw yn y gaer "
        "Normanaidd gerllaw yn Hen Blas.[[cite:g78-britexp-basingwerk]] Yn 1147 derbyniwyd tai Savigny i urdd y Sistersiaid, "
        "a daeth Dinas Basing yn Sistersaidd gyda hwy. Yn 1157 fe’i rhoddwyd dan abaty Sistersaidd Buildwas, a’r adeg honno "
        "y symudodd y mynaich i’r safle lle saif yr adfeilion.[[cite:g24-dhi-basingwerk,g25-lb-basingwerk,"
        "bsw-mw-site]] Codwyd y tŷ i abad a deuddeg mynach, gyda brodyr lleyg i weithio’r tiroedd hyd y bedwaredd ganrif ar "
        "ddeg, ac mae ei gynllun yn gynllun nodweddiadol o dŷ Sistersaidd.[[cite:g04-dhi-basingwerk,g25-lb-basingwerk]]",
        "## Gwlad Owain Gwynedd",
        "Ymladdwyd dros y wlad o gwmpas yr abaty dro ar ôl tro. Roedd castell cynnar yn Ninas Basing, a godwyd "
        "gan Richard, iarll Caer, i warchod yr abaty, eisoes wedi’i ddinistrio gan y Cymry yn nheyrnasiad Steffan.[[cite:"
        "f25a-lewis-holywell]] Yn 1150 daeth Ranulph, iarll Caer, a Madog ap Maredudd, tywysog Powys, yn erbyn Owain Gwynedd, "
        "a chyfarfu ef â hwy yng Nghwnsyllt, ger Dinas Basing. A’i wŷr yn awchus am y frwydr, meddai Samuel Lewis, ymladdodd "
        "ac ennill buddugoliaeth ddisglair ar elyn mwy niferus.[[cite:f25a-lewis-holywell]]",
        "Yn 1157 daeth Harri II â byddin fawr i wastadedd Caer i ddarostwng Gwynedd. Gwersyllodd Owain Gwynedd ei fyddin yn "
        "Ninas Basing a chodi cloddiau yno, gan gau ffordd y brenin. Rhannodd y brenin ei fyddin, gan anfon ieirll a barwniaid "
        "ar hyd y traeth tra âi ef ei hun drwy’r coed. Yno ymosododd meibion Owain, Dafydd a Chynan, ar wŷr y brenin yn y coed "
        "diffordd, ac wedi colli llawer o wŷr prin y dihangodd y brenin i’r tir agored.[[cite:g04-bj-1155]] Gosododd Gerallt "
        "Gymro’r ymladd ‘mewn bwlch cul coediog ger Cwnsyllt’, ac mae Coflein yn ei gosod rhwng Dinas Basing a Phenarlâg, "
        "ger Ewlo.[[cite:g07-coflein-coleshill]]",
        "Wedi’r ymladd yn y coed, ailgododd Harri II gastell Dinas Basing a’i adael yn gryf ei amddiffyn, ac mae Samuel Lewis "
        "yn cofnodi iddo hefyd sefydlu tŷ o Farchogion y Deml gerllaw, i warchod y pererinion a âi at "
        "greirfa Gwenffrewi. Ymosododd y Cymry ar y castell ddwywaith a’u gyrru’n ôl bob tro. Yna yn 1165, dan Owain Gwynedd, "
        "trechasant ei garsiwn a thynnu’r castell i lawr mor llwyr fel nad oedd ôl ohono ar ôl, ac adenillwyd glannau Sir y "
        "Fflint.[[cite:f25a-lewis-holywell]]",
        "## Noson Gerallt yn yr Abaty",
        "Croesawai’r abaty deithwyr o fath tawelach hefyd. Yn 1188 lletyodd Gerallt Gymro noson yn Ninas Basing gyda’r "
        "Archesgob Baldwin, ar eu taith o gwmpas Cymru yn pregethu’r groesgad, ac yn ei lyfr geilw’r tŷ yn ‘Cellula de "
        "Basingwerk’, cell fechan Dinas Basing.[[cite:f25a-lewis-holywell,bsw-mw-site]] A hithau ar fin ffordd yr arfordir, "
        "parhaodd yr abaty i roi lloches am ganrifoedd: tua 1346 dywedodd ei abad wrth y brenin fod y tŷ’n dwyn cost drom am "
        "letygarwch am ei fod mor agos at y ffordd.[[cite:bsw-mw-site]]",
        "## Rhoddion y Tywysogion",
        "Rhoddodd tywysogion Cymru ac uchelwyr Lloegr fel ei gilydd diroedd i’r abaty.[[cite:g04-dhi-basingwerk]] Cyfrifir "
        "Harri II ymhlith ei noddwyr, a rhoddodd Owain Brogyntyn, mab Madog ap Maredudd o Bowys, Wernhefin a Llyn Tegid ym "
        "Mhenllyn iddo, fel bod gan fynaich glan Dyfrdwy diroedd ymhell yn y mewndir ar lan y llyn yn y Bala.[[cite:"
        "bsw-mw-site,bk3b-lloyd2-basing]] Cyn 1240 rhoddodd Llywelyn ab Iorwerth, Llywelyn Fawr, y Gelli iddynt.[[cite:"
        "bsw-mw-site]]",
        "-> person-owain-brogyntyn.html | Owain Brogyntyn, rhoddwr Llyn Tegid",
        "Daeth y rhodd fwyaf gan ei fab. Yn 1240 rhoddodd Dafydd ap Llywelyn eglwys Treffynnon, ei chapel pererindod a "
        "chreirfa Gwenffrewi i’r abaty, a chadwodd yr abaty hwy hyd y Diddymu.[[cite:g78-britexp-basingwerk,bsw-mw-site]] "
        "Yna, ar 8 Ebrill 1247, rhoddodd Llywelyn ap Gruffudd siarter i Ddinas Basing, sy’n dangos bod Penllyn ymhlith ei "
        "diroedd yn y blynyddoedd pan rannai ef a’i frawd Owain Wynedd.[[cite:g78-lloyd2-basingwerk,bk3b-lloyd2-basing]] "
        "Felly safai tair cenhedlaeth o dywysogion Gwynedd y tu ôl i’r abaty.",
        "Ffermiai’r mynaich yr hyn a gawsant. Ar un adeg roedd gan yr abaty borfa i dros 2,000 o ddefaid.[[cite:"
        "g78-britexp-basingwerk]] Roedd ganddo diroedd dros y ffin hefyd, ac yn 1290 caniataodd y brenin farchnad wythnosol "
        "iddo yn Glossop, ac yn 1292 farchnad wythnosol yn Nhreffynnon ei hun.[[cite:bsw-mw-site]] Trôi’r nant sy’n rhedeg i "
        "lawr y dyffryn o’r ffynnon felin ŷd yr abaty, ac ymhlith ei felinau roedd melin ŷd yn Nyffryn Maes-glas.[[cite:"
        "g24-lewis-holywell,g24-cpat-holywell]]",
        "## Ffynnon Gwenffrewi",
        "Mae Treffynnon yn cael ei henw, ‘tref y ffynnon’, gan un o’r ffynhonnau cryfaf yn yr ynys.[[cite:g24-lewis-holywell]] "
        "Mae’n tarddu lle dygodd Beuno Sant ei nith Gwenffrewi yn ôl yn fyw, a bu’n fan pererindod er 1115 o leiaf.[[cite:"
        "g63-cadw-holywell,g24-cpat-holywell]] Yn 1253 caniataodd Cabidwl Cyffredinol y Sistersiaid i fynaich Dinas Basing "
        "gadw gŵyl Gwenffrewi, ar 3 Tachwedd, yn Ŵyl Deuddeg Llith, un o ddyddiau mawr eu blwyddyn.[[cite:bsw-mw-site]]",
        "Deuai pererinion o bob gradd o bob rhan o’r deyrnas.[[cite:g24-lewis-holywell]] Tua 1405 fe’u hanogwyd i ymweld â’r "
        "greirfa i godi arian i ailgodi, ac yn 1416 cerddodd y Brenin Harri V ar bererindod yr holl ffordd o Amwythig i’r "
        "ffynnon.[[cite:bsw-mw-site]] Yn nheyrnasiad Harri V rhoes y Pab Martin V faddeuebau i’r abaty ar gyfer y "
        "pererinion.[[cite:f25a-lewis-holywell]] Daw’r capel cerfiedig cyfoethog uwchben y ffynnon o ddiwedd y bymthegfed "
        "ganrif; cyfyd y dŵr i fasn ar ffurf seren dan nenfwd cromennog a llifo i bwll awyr agored lle mae pererinion yn "
        "ymdrochi o hyd.[[cite:g63-cadw-holywell]] Dyma’r unig greirfa ym Mhrydain a ddaeth drwy’r Diwygiad Protestannaidd, "
        "ac mae Cadw yn ei chyfrif y man pererindod hynaf ym Mhrydain y bu ymweld di-dor ag ef.[[cite:g24-cpat-holywell,"
        "g63-cadw-holywell]]",
        "## Rhyfel ac Adfer",
        "Syrthiodd rhyfeloedd Edward I yn drwm ar dŷ a safai ar y ffordd i mewn i Wynedd. Difrodwyd yr abaty’n ddrwg yn "
        "1276–7 ac eto yn 1282–3, ac yn 1284 talodd y brenin £100 o iawndal iddo. Tua 1280 roedd Edward I wedi gwneud un o’i "
        "fynaich yn gaplan ei gastell newydd yn y Fflint, ychydig filltiroedd ar hyd y traeth.[[cite:bsw-mw-site]] Tua 1291 "
        "aseswyd incwm yr abaty’n £68 8s 0c.[[cite:bsw-mw-site]]",
        "Tyfodd ei fri er hynny. Yn amser Edward I codwyd ef yn abaty meitrog, ac mae Samuel Lewis yn cofnodi i’w abad gael ei "
        "wysio i bum senedd.[[cite:f25a-lewis-holywell]] Yn 1295 roedd abad Dinas Basing yn un o bedwar abad Sistersaidd o "
        "Gymru a wysiwyd i senedd y brenin.[[cite:bsw-mw-site]] Yn 1347 roedd tua ugain o fynaich, ond dilynodd blynyddoedd "
        "caled, a thua 1355 disgrifiwyd y tŷ yn adfeiliedig.[[cite:bsw-mw-site]]",
        "## Yr Abad Tomos Pennant",
        "Daeth oes fawr yr abaty ar ddiwedd ei fywyd. Yn 1481 daeth Tomos Pennant, o un o brif deuluoedd gogledd Cymru, yn "
        "abad, a bu wrth y llyw hyd 1522. Adferodd ffyniant y tŷ a gwneud Dinas Basing yn ganolfan nawdd i’r beirdd.[[cite:"
        "bsw-mw-pennant,g78-britexp-basingwerk]] Ei waith ef yw llawer o’r hyn sy’n sefyll, ac mae nifer o gerddi’n canmol ei "
        "letygarwch, y gwaith adeiladu a gwblhaodd a’i orchestion eraill.[[cite:g78-britexp-basingwerk,bsw-mw-pennant]] Ef "
        "hefyd oedd yn gyfrifol am adeiladau yn Nhreffynnon.[[cite:bsw-mw-pennant]]",
        "Mae Monastic Wales yn cofnodi i Dudur Aled ei alw’n ŵr duwiol â chwaeth gain at gerdd ac yn noddwr hael i’r beirdd, "
        "ac iddo ganu iddo un o’i gerddi gorau, cywydd.[[cite:bsw-mw-pennant]] Yn gynnar yn yr unfed ganrif ar bymtheg codwyd "
        "llety newydd i westeion mor ddeniadol nes i ymwelwyr heidio yno a gorfod cael eu bwydo mewn dau eisteddiad.[[cite:"
        "g04-dhi-basingwerk]] Yr abad ei hun a ychwanegodd y nodiadau ymyl mewn inc melyn yn Llyfr Du Basing, "
        "a daeth ei drydydd mab, Niclas, yn abad olaf Dinas Basing.[[cite:bsw-mw-pennant]]",
        "## Gutun Owain a’r Llyfr Du",
        "O’r beirdd a ddeuai i’r abaty, yr ysgolhaig mwyaf oedd Gutun Owain, neu Ruffudd ap Huw ab Owain, gŵr bonheddig o "
        "Ddudlust yn arglwyddiaeth Croesoswallt, a oedd yn ei flodau o tua 1460 hyd tua 1498. Yn ddisgybl barddol i Ddafydd ab "
        "Edmwnd, daeth yn bencerdd medrus iawn.[[cite:pg-gutun-dwb]] Mynychai Ddinas Basing a chanodd gerdd i’r Abad Tomos "
        "Pennant.[[cite:bsw-mw-gutun]]",
        "Roedd Gutun yn achyddwr o fri, ac mae ei lawysgrifau’n cadw, yn ei law gain, yr hen Frutiau, bucheddau ac achau’r "
        "saint, gramadegau’r beirdd, rhyddiaith grefyddol, gweithiau meddygol a seryddol, diarhebion Cymraeg ac achau "
        "teuluoedd bonheddig. Ganddo ef mae’r copi cynharaf o Lyfr Arfau Cymraeg, ac o’r Gramadeg gyda rheolau Dafydd ab "
        "Edmwnd, a fu’n sail i draethodau cerdd dafod yr unfed ganrif ar bymtheg. Cymerai achyddwyr diweddarach ef yn awdurdod "
        "ar achau Gwynedd, Powys a’r Mers, ac roedd yn un o’r prif awdurdodau a ddefnyddiodd y comisiwn a benodwyd i olrhain "
        "tras Gymreig Harri VII.[[cite:pg-gutun-dwb]]",
        "Mae’r abaty’n rhoi ei enw i Lyfr Du Basing, sydd heddiw yn Llyfrgell Genedlaethol Cymru fel Llawysgrif 7006D.[[cite:"
        "bsw-mw-gutun,nlw-basingwerk]] Mae’r Llyfrgell Genedlaethol yn cofnodi iddo gael ei gopïo yng Nglyn-y-groes, gyda "
        "thudalennau 89 hyd 308 yn llaw Gutun Owain, y mae ei barhad o’r cronicl yn rhedeg hyd 1461. Ynddo mae Ystoria Dared, "
        "Brut y Brenhinedd, Brenhinedd y Saesson a Brut y Tywysogion, ac mae ei gloriau pren canoloesol wedi goroesi.[[cite:"
        "nlw-basingwerk]] Mae cofiannydd Gutun yn ei osod yn Ninas Basing, lle ysgrifennodd ei ran o’r llyfr, "
        "ynghyd â rhan fawr o Frut Tysilio a’r cyfan o Frut y Saeson hyd 1461.[[cite:pg-gutun-dwb]]",
        "Mae astudiaeth Prifysgol Sheffield o’r Sistersiaid yng Nghymru yn cysylltu’r abaty ag ysgrifennu Brut y Tywysogion ei hun, ac â Llyfr Aneirin.[[cite:"
        "g04-dhi-basingwerk]] Mae Monastic Wales hefyd yn enwi Guto’r Glyn a Thudur Aled ymhlith beirdd y tŷ.[[cite:"
        "bsw-mw-site]]",
        "## Tudur Aled",
        "Ganed Tudur Aled, a oedd yn ei flodau o 1480 hyd 1526, ym mhlwyf Llansannan, o dras fonheddig ar ochr ei dad. Galwai "
        "Ddafydd ab Edmwnd yn ‘f’ewythr o waed’ ac yn athro iddo, a daeth yn fardd o fri a dylanwad mawr, yn un o’r ddau fardd "
        "y tu ôl i eisteddfod Caerwys, lle’i gwnaed yn athro cadeiriog.[[cite:g26-dwb-aled]]",
        "Canodd i santes y ffynnon yn ogystal ag i’r abad. Mae The Lives of the British Saints yn cofnodi i Dudur Aled ganu "
        "cywydd er anrhydedd i Wenffrewi, yn adrodd ei hanes a’r gwyrthiau wrth ei ffynnon.[[cite:g79-lbs-gwenfrewi-aled]] "
        "Bu farw yng Nghaerfyrddin a’i gladdu ym mynwent y Brodyr yno yn abid Brawd Llwyd.[[cite:g26-dwb-aled]]",
        "## Y Diddymu",
        "Erbyn y Diddymu roedd y gymuned yn fach: tua thri mynach a drigai yno dan yr Abad Niclas rhwng 1526 a 1536.[[cite:"
        "bsw-mw-site]] Yn 1535 gosododd prisiwyr y brenin ei incwm clir yn £150 7s 3c, a rhoddodd Samuel Lewis ei incwm "
        "blynyddol yn £157 15s. 2c.[[cite:bsw-mw-site,f25a-lewis-holywell]] Syrthiodd yng nghyfnod cyntaf y Diddymu, yn 1536, "
        "ac roedd y bywyd mynachaidd yno wedi dod i ben erbyn gwanwyn 1537.[[cite:g04-dhi-basingwerk,g25-lb-basingwerk,"
        "bsw-mw-site]]",
        "Ar 10 Mai 1537 prydleswyd y safle i Hugh Starkey, ac yn 1540 fe’i gwerthwyd i Harri ap Harri o Lanasa a Peter Mutton "
        "o Allt Melyd. Wedyn aeth i Fostyniaid Talacre.[[cite:bsw-mw-site,f25a-lewis-holywell,g25-lb-basingwerk]] Cariwyd seddau’r "
        "côr i eglwys y Santes Fair ar y Bryn yng Nghaer, a defnyddiwyd plwm to’r eglwys i drwsio Castell Holt.[[cite:"
        "g78-britexp-basingwerk]]",
        "Aethai’r mynaich, ond tynnai’r ffynnon a gadwasent bererinion o hyd. Ymwelodd y Brenin Iago II â chreirfa Gwenffrewi "
        "ar 29 Awst 1687, a nododd Samuel Lewis mai ef oedd y pererin olaf o dras frenhinol i ddod yno.[[cite:"
        "f25a-ku-winefride,g24-lewis-holywell]]",
        "## Dyffryn y Melinau",
        "Saif yr abaty heddiw ym Mharc Treftadaeth Dyffryn Maes-glas, 70 erw o goed, llynnoedd a hen weithfeydd. Gyrrai’r dŵr "
        "sy’n rhedeg o fryniau Treffynnon i Ddyfrdwy, yr un nant ag a drôi felin ŷd yr abaty, tua ugain o ffatrïoedd ar un "
        "adeg, copr a chotwm yn bennaf yn eu plith.[[cite:g25-greenfieldvalley,cx-greenfield-cadw,g73-lewis-holywell]]",
        "Yn 1777 daeth Mr Smalley â nyddu cotwm i Dreffynnon, gan godi melin ar yr un cynllun â’r un yr oedd Syr Richard "
        "Arkwright newydd ei chodi yn Cromford, a chyn hir ymunodd cwmni cyfoethog o Swydd Gaerhirfryn ag ef, gan ddod â "
        "pheiriannau gwell Arkwright. Cododd y cwmni’r Felin Uchaf yn 1783, y Felin Isaf yn 1787 a Melin y Cilgant yn 1791. "
        "Rhyngddynt nyddent 26,096 pwys o edau gotwm yr wythnos ar gyfartaledd a rhoi gwaith i bron i fil o bobl.[[cite:"
        "g73-lewis-holywell]]",
        "Cododd Cwmni Mwyngloddio Parys Thomas Williams felin rolio llenni copr yma yn 1781 a’r Felin Forthwyl yn 1783, a gwnâi "
        "Melin y Ddôl, 1788, roleri copr i argraffu brethyn. Yn y Gwaith Batri sŵn y morthwylion a roddodd ei enw i’r lle. "
        "Gwnaed y bolltau copr a ddefnyddid i adeiladu llongau yma gyntaf dan batent, a châi’r iardiau llongau brenhinol eu "
        "gorchudd copr o’r gweithfeydd hyn.[[cite:g73-lewis-holywell,g25-coflein-greenfieldmills,cx-greenfield-cadw]] Wrth "
        "ymyl adfeilion yr abaty mae gan y parc fferm ac amgueddfa o’i gasgliadau, sy’n sôn am leoedd megis Ysgol Spring "
        "Gardens a Melin Decstilau Treffynnon.[[cite:g25-greenfieldvalley]]",
        "## Ymweld â Dinas Basing",
        "Daeth yr abaty i ofal y wladwriaeth yn 1923 ac mae yng ngofal Cadw, wrth ymyl Parc Treftadaeth Dyffryn Maes-glas, "
        "filltir o Gapel a Ffynnon Gwenffrewi.[[cite:bsw-mw-site,g25-cadw-basingwerk]] Y rhan hynaf yw’r cabidyldy o’r 1100au, "
        "yn rhes ddwyreiniol y clwysty; daw’r rhan fwyaf o’r hyn sy’n sefyll, yr eglwys, y clwysty ac adeiladau’r mynaich, o’r "
        "drydedd ganrif ar ddeg.[[cite:g25-cadw-basingwerk,g24-dhi-basingwerk]] Cerddwch linell yr eglwys, gyda’i chorff saith "
        "cilfach ag eiliau, yna croeswch y clwysty at ffreutur y mynaich o ganol y drydedd ganrif ar ddeg, yr ystafell orau "
        "sydd ar ôl.[[cite:g04-cadw-basingwerk-lb,g78-britexp-basingwerk]] Mae amlinell yr hen glos i’w gweld o hyd yn y "
        "glaswellt.[[cite:bsw-mw-site]]",
        "Oddi yma mae Llwybr Pererinion Gogledd Cymru yn cychwyn am Ynys Enlli, ac mae llwybr y dyffryn, heibio i byllau’r "
        "melinau ac adfeilion y gweithfeydd, yn arwain at ffynnon Gwenffrewi ei hun.[[cite:g25-cadw-basingwerk,"
        "g25-greenfieldvalley]]",
        "Felly mae’r adfeilion ym Maes-glas yn cadw llawer hanes mewn un lle. Yma y gwersyllodd Owain Gwynedd yn erbyn brenin "
        "ac wedyn dymchwel castell y brenin; yma y cysgodd Gerallt ar ei daith drwy Gymru; yma y rhoddodd tair cenhedlaeth o "
        "dywysogion Gwynedd eu rhoddion, a chadwodd y mynaich ffynnon Gwenffrewi am dri chan mlynedd. Yma y croesawodd yr Abad "
        "Tomos Pennant y beirdd, ac yr ysgrifennodd Gutun Owain gronicl y tywysogion yn ei law gain. A’r nant a drôi felin y "
        "mynaich a aeth ymlaen i yrru gweithfeydd copr a chotwm oes newydd.[[cite:f25a-lewis-holywell,bsw-mw-site,"
        "bsw-mw-pennant,pg-gutun-dwb]]",
        "-> town-holywell.html | Treffynnon a Ffynnon Gwenffrewi",
        "-> place-greenfield.html | Dyffryn Maes-glas",
        "-> person-gutun-owain.html | Gutun Owain, bardd ac achyddwr",
        "-> person-tudur-aled.html | Tudur Aled, bardd",
        "-> book-basingwerk.html | Llyfr Du Basing",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
