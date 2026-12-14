"""Abaty Glyn y Groes, Valle Crucis Abbey: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026: "add
all the cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is "vallecrucis".
This text takes the place of the older LONG["vallecrucis"] (place_long_medieval_c.py), GROW["vallecrucis"]
(place_grow_medieval_c.py) and ADD["place:vallecrucis"] (five_b30c.py), which are folded in here; their CITES stay
where they were.

New sources, prefix vcx- (read 14 Dec 2026): Samuel Lewis's Llantysilio entry (British History Online pp98-111); the
Guto'r Glyn edition at gutorglyn.net (poems 112 and 116, Gutun Owain's elegy 126, and the note on Abbot Dafydd ab
Ieuan); Cadw's visitor page. House rules (EDITORIAL.md): Madog ap Gruffudd Maelor, the princes of Powys Fadog, the
abbots and the poets told proudly; Owain Glyndŵr's meeting with the abbot told as Bradley gives the Mostyn manuscript;
never "Celts"."""
from person_long_common import src

LONG, CITES = {}, {}

_GG_BY = ("Guto'r Glyn.net, the online edition of Guto'r Glyn's poetry (Aberystwyth and Swansea universities)",
          "Guto'r Glyn.net, golygiad ar-lein o farddoniaeth Guto’r Glyn (prifysgolion Aberystwyth ac Abertawe)")

CITES["vcx-lewis-llantysilio"] = src(
    "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Llantysilio",
    "Samuel Lewis, A Topographical Dictionary of Wales, British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales, British History Online",
    "About a mile north-east of Llantysilio village, in the Vale of Eglwyseg, are the ruins of the abbey of Llan-Egwest, "
    "or Valle Crucis, founded about 1200 for Cistercian monks and dedicated to the Blessed Virgin by Madog ap Gruffudd "
    "Maelor, lord of Bromfield and of Castell Dinas Brân; a Welsh poet of the fifteenth century described the abbot "
    "living in the most sumptuous style; at the Dissolution its revenue was £214 3s 5d, and it stayed with the Crown until "
    "James I granted it to the Wotton family; the west front has a finely arched entrance, a decorated window of flowing "
    "tracery and above it a marigold window of still finer work; the east end keeps its narrow lancet windows; the "
    "pillars have carved capitals; part of the abbey had long been a farmhouse and part a cow-shed; the dormitory rests on "
    "three rows of groined arches on round pillars; the walls are of the local schist, but the doorways and windows of "
    "freestone brought from a distance; the founder, his son Gruffudd ap Madog and several abbots were buried in the abbey, "
    "though their tombs could no longer be told apart; the Pillar of Eliseg, thrown down in the Civil War, has an "
    "inscription copied by Edward Llwyd while it could still be read.",
    "Tua milltir i’r gogledd-ddwyrain o bentref Llantysilio, yng nghwm Eglwyseg, mae adfeilion abaty Llanegwestl, neu "
    "Lyn y Groes, a sefydlwyd tua 1200 i fynaich Sistersaidd a’i gysegru i’r Forwyn Fair gan Fadog ap Gruffudd Maelor, "
    "arglwydd Maelor Gymraeg a Chastell Dinas Brân; disgrifiodd bardd Cymraeg o’r bymthegfed ganrif yr abad yn byw yn y "
    "modd mwyaf moethus; adeg y Diddymu ei incwm oedd £214 3s 5c, ac arhosodd gyda’r Goron nes i Iago I ei roi i "
    "deulu Wotton; mae gan y talcen gorllewinol fynedfa fwaog gain, ffenestr addurnedig â rhwyllwaith llifeiriol ac uwch "
    "ei phen ffenestr gron o grefft gainach fyth; mae’r pen dwyreiniol yn cadw ei ffenestri lansed cul; mae gan y pileri "
    "bennau cerfiedig; bu rhan o’r abaty’n ffermdy ers tro a rhan yn feudy; gorwedd y ddortur ar dair rhes o fwâu "
    "croes ar bileri crwn; mae’r muriau o’r sist lleol, ond y drysau a’r ffenestri o garreg rydd a ddygwyd o bell; "
    "claddwyd y sylfaenydd, ei fab Gruffudd ap Madog a sawl abad yn yr abaty, er na ellid gwahaniaethu rhwng eu beddau "
    "mwyach; copïwyd arysgrif Colofn Eliseg, a fwriwyd i lawr yn y Rhyfel Cartref, gan Edward Llwyd tra gellid ei darllen.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp98-111")

CITES["vcx-guto112"] = src(
    "Guto'r Glyn, poem 112", "Guto’r Glyn, cerdd 112", "Poem 112: In praise of Abbot Dafydd ab Ieuan of Valle Crucis",
    _GG_BY[0], _GG_BY[1],
    "Guto calls the abbey Llynegwestl and Pant-y-groes in the land of Yale, and the abbot a black-haired chieftain with a "
    "golden crozier and ‘a second St Asaph for Eglwyseg’; through his work the monastery, its learning and its good books "
    "were made better; Dafydd made a beautiful roof with timber from Hyrddin and scattered acorns so that trees were growing "
    "for him; he kept corn in store for three years and two kinds of mead; ‘No hour for us was without a roast, there was "
    "no dinner without the presence of a hundred’; twelve craftsmen worked every day with fair gold; he renewed the house "
    "and roof, built a large carved hall and widened the roof of the court; the poem ends ‘house of the healthy malt "
    "liquor, house of the white bread, house of the bragget with the white-topped tower, house of the fat weaklings over "
    "dinner, house of the poets, and long may it remain that way!’",
    "Mae Guto’n galw’r abaty’n Llynegwestl a Phant-y-groes yn nhir Iâl, a’r abad yn bendefig du ei wallt â’r fagl aur ac "
    "‘ail Asa i Eglwyseg’; drwy ei waith gwellwyd y fynachlog, ei dysg a’i llyfrau da; gwnaeth Dafydd do hardd o goed "
    "Hyrddin a gwasgaru mes fel bod coed yn tyfu iddo; cadwai ŷd mewn stôr am dair blynedd a dau fath o fedd; ‘Ni bu heb "
    "rost bob awr ynn, / Ni bu ginio heb gannyn’; gweithiai deuddeg crefftwr bob dydd ag aur teg; adnewyddodd y tŷ a’r to, "
    "codi neuadd fawr gerfiedig a lledu to’r llys; mae’r gerdd yn cloi ‘Tŷ’r brag iach, tŷ’r bara gwyn, / Tŷ’r bragod a’r "
    "tŵr brigwyn, / Tŷ’r gweiniaid tew ar ginio, / Tŷ’r beirdd, a phoed hir y bo!’",
    url="https://www.gutorglyn.net/gutorglyn/poem/?poem-selection=112&first-line=&lang=eng")

CITES["vcx-guto116"] = src(
    "Guto'r Glyn, poem 116", "Guto’r Glyn, cerdd 116", "Poem 116: Guto’r Glyn defends his place in Valle Crucis",
    _GG_BY[0], _GG_BY[1],
    "Other poets envied Guto his place at the abbot's court and sought a share of it; he asks God to support the abbey, "
    "Plas-y-groes, ‘the St Paul’s of Christendom’, to whose abbot every country goes at every feast; he calls himself a "
    "blind and decrepit old man whose home is hard to steal, and will not leave the palace for three rival poets.",
    "Cenfigennai beirdd eraill wrth le Guto yn llys yr abad a cheisio cyfran ohono; mae’n gofyn i Dduw gynnal yr abaty, "
    "Plas-y-groes, ‘Pawl y Gred’, at ei abad yr â pob gwlad ar bob gŵyl; mae’n galw ei hun yn hen ŵr dall a musgrell "
    "nad hawdd dwyn ei gartref, ac ni fyn adael y plas er tri bardd cystadleuol.",
    url="https://www.gutorglyn.net/gutorglyn/poem/?poem-selection=116&first-line=&lang=eng")

CITES["vcx-gutun126"] = src(
    "Gutun Owain, elegy for Guto'r Glyn", "Gutun Owain, marwnad Guto’r Glyn", "Poem 126: Elegy for Guto’r Glyn by Gutun Owain",
    _GG_BY[0], _GG_BY[1],
    "It opens ‘Farewell, poetic inspiration and cywydd!’; Guto was chief of poets, the man who ‘formerly formed Iolo’s "
    "poem’, which the editor explains as praise poetry, the fourteenth-century Iolo Goch being counted the master of that "
    "art; he wore King Edward’s collar; his lips were silent since Maundy Thursday; Lord Dafydd’s poet enjoyed frequent "
    "feasts here, and the feast at his laying out was generous, with white bread, roast and honey; his coffin lies "
    "before blessed Mary; Dafydd’s free court in Yale was open to him in his lifetime.",
    "Mae’n agor ‘Yn iach, awen na chywydd!’; Guto oedd pennaeth y prydyddion, y gŵr ‘a eiliai gerdd Iolo gynt’, a "
    "esbonnir gan y golygydd fel canu mawl, gan y cyfrifid Iolo Goch o’r bedwaredd ganrif ar ddeg yn feistr ar y grefft "
    "honno; gwisgai goler y Brenin Edward; bu ei wefusau’n fud er dydd Iau Cablyd; cafodd bardd yr Arglwydd Dafydd wleddoedd "
    "mynych yma, a hael oedd y wledd pan osodwyd ei gorff allan, â bara gwyn, rhost a mêl; mae ei arch gerbron Mair "
    "fendigaid; roedd llys rhydd Dafydd yn Iâl yn agored iddo yn ei oes.",
    url="https://www.gutorglyn.net/gutorglyn/poem/?poem-selection=126&first-line=&lang=eng")

CITES["vcx-gg-dafydd"] = src(
    "Guto'r Glyn.net", "Guto’r Glyn.net", "Abbot Dafydd ab Ieuan of Valle Crucis, fl. c. 1480 – d. 1503",
    _GG_BY[0], _GG_BY[1],
    "Eleven poems by Guto to or about Abbot Dafydd survive, and Gutun Owain wrote nine for him; Dafydd was probably born at "
    "Trefor in Llangollen parish; in 1480 he succeeded Abbot Siôn ap Rhisiart; in 1485 he was made deputy to the "
    "Cistercian abbots of Fountains and Woburn in reforming the order in Wales and England, and in the same year Henry VII "
    "set him at the head of a group, Gutun Owain among them, to trace the king's Welsh lineage; by 1496 he was also warden "
    "of St Peter's, Ruthin; he was made bishop of St Asaph on 8 January 1500, keeping his abbacy, and died towards the end "
    "of 1503; Guto asked Trahaearn ab Ieuan of Pen-rhos to lend the Book of the Grail on Dafydd's behalf.",
    "Erys un ar ddeg o gerddi gan Guto i’r Abad Dafydd neu amdano, a chanodd Gutun Owain naw iddo; ganed Dafydd yn Nhrefor "
    "ym mhlwyf Llangollen, mae’n debyg; yn 1480 olynodd yr Abad Siôn ap Rhisiart; yn 1485 fe’i gwnaed yn ddirprwy i abadau "
    "Sistersaidd Fountains a Woburn i ddiwygio’r urdd yng Nghymru a Lloegr, a’r un flwyddyn gosododd Harri VII ef ar ben "
    "criw, Gutun Owain yn eu plith, i olrhain ach Gymreig y brenin; erbyn 1496 roedd hefyd yn warden eglwys San Pedr, "
    "Rhuthun; fe’i gwnaed yn esgob Llanelwy ar 8 Ionawr 1500, gan gadw ei abadaeth, a bu farw tua diwedd 1503; gofynnodd "
    "Guto i Drahaearn ab Ieuan o Ben-rhos fenthyg Llyfr y Greal ar ran Dafydd.",
    url="https://www.gutorglyn.net/gutorglyn/name/?n=na01&lang=eng")

CITES["vcx-cadw-visit"] = src(
    "Cadw", "Cadw", "Valle Crucis Abbey (visitor page)", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "Valle Crucis was truly Welsh from the moment it was founded in 1201 by Prince Madog ap Gruffydd; its monks had names "
    "like Tudur and Hywel, and such home-grown sympathies might well explain the damage it suffered in the wars of Edward "
    "I and the rising of Owain Glyndŵr; it began in austerity but was later celebrated by the poets for its hospitality; "
    "the ruins were painted by Turner; the site shows the rib-vaulted chapter house, the monks' dormitory, the grave slab "
    "of Madog ap Gruffudd and the only surviving monastic fishpond in Wales; entry is free.",
    "Roedd Glyn y Groes yn Gymreig i’r carn o’r funud y’i sefydlwyd yn 1201 gan y Tywysog Madog ap Gruffudd; roedd gan ei "
    "fynaich enwau fel Tudur a Hywel, a gall y cydymdeimlad cartref hwnnw esbonio’r difrod a gafodd yn rhyfeloedd Edward I "
    "a gwrthryfel Owain Glyndŵr; dechreuodd mewn llymder ond fe’i molwyd wedyn gan y beirdd am ei groeso; peintiwyd yr "
    "adfeilion gan Turner; mae’r safle’n dangos y cabidyldy â’i gromen asennog, dortur y mynaich, carreg fedd Madog ap "
    "Gruffudd a’r unig bysgodlyn mynachaidd sydd wedi goroesi yng Nghymru; mae mynediad am ddim.",
    url="https://cadw.gov.wales/visit/places-to-visit/valle-crucis-abbey")

LONG["vallecrucis"] = dict(
    en=[
        "Abaty Glyn y Groes, Valle Crucis Abbey, lies in a quiet valley a mile north of Llangollen, under the Eglwyseg rocks. "
        "It was founded in 1201 by Madog ap Gruffudd Maelor, Prince of Powys Fadog, and Cadw calls it truly Welsh from the "
        "moment it was founded. In the fifteenth century it became famous for its learning, its welcome to the poets and its "
        "library of Welsh manuscripts, and here Guto’r Glyn, one of the greatest poets of the Cymry (the Welsh), spent his last "
        "years.[[cite:lp-vallecrucis-coflein,g70-cadw-lb-vallecrucis,vcx-cadw-visit,pg-gutorglyn-dwb]]",
        "|| Founded | 28 January 1201, by Madog ap Gruffudd Maelor[[cite:g50-lloyd2-madoggm,lp-vallecrucis-coflein]]",
        "|| Name | The Valley of the Cross, after the Pillar of Eliseg[[cite:g50-lloyd2-madoggm,g70-cadw-vallecrucis]]",
        "|| Monks | Cistercians, the white monks, from Strata Marcella[[cite:g70-cadw-vallecrucis,g04-dwb-madoggm]]",
        "|| Dedicated | To the Blessed Virgin Mary[[cite:vcx-lewis-llantysilio]]",
        "|| Closed | 1537; in Wales only Tintern was richer[[cite:g70-cadw-vallecrucis]]",
        "## The Valley of the Cross",
        "The abbey takes its name from the Pillar of Eliseg, which stands on its mound a short walk up the valley. It was raised "
        "in the ninth century by Cyngen ap Cadell, King of Powys, in memory of his great-grandfather Elisedd ap Gwylog, who had "
        "won back this part of Powys from the English. Cyngen ruled long and ended his life on pilgrimage to Rome, where he "
        "died in or about 854, the last king of Powys of the line of Cadell.[[cite:g10-ucl-eliseg,g10-cadw-eliseg,f28a-lloyd-eliseg]]",
        "The pillar was once a tall round-shafted cross. Its long Latin text of 31 lines, meant to be read aloud, was copied by "
        "Edward Llwyd in 1696 while it could still be read, and the cross was thrown down in the Civil War. It stands on a "
        "burial cairn of the Early Bronze Age, and the place was a meeting place of the rulers of Powys and their people.[[cite:g10-cadw-eliseg,g10-ucl-eliseg,vcx-lewis-llantysilio]] "
        "Thomas Pennant found that the field was called Llwyn-y-groes, the Grove of the Cross, and that the township of "
        "Eglwyseg and the rocks above took their name from Eliseg himself.[[cite:f30c-pen2-eliseg]] So when the monks came, the "
        "valley was already royal ground, and they called it Glyn y Groes, Valle Crucis, the Valley of the Cross.",
        "Pennant measured what was left. Whole, the pillar was said to have stood twelve feet high; in his day it was six feet eight inches, set in a square pedestal still lying in the mound, and when the mound was opened a few years before, bones were found laid between flat stones. He judged that the princes of Powys who raised it had a seat in this country, at Dinas Brân at the head of the vale.[[cite:f30c-pen2-eliseg]]",
        "## Madog ap Gruffudd Maelor",
        "The founder came of the best blood of Wales. Madog was the elder son of Gruffudd Maelor and of Angharad, daughter of "
        "Owain Gwynedd. With his brother Owain he succeeded his father in 1191, and on Owain’s death in 1197 he became sole "
        "ruler of Powys north of the Rhaeadr and the Tanat, the land that took his name as Powys Fadog.[[cite:g04-dwb-madoggm]] "
        "His lands stretched from the Tanat to the outskirts of Chester, and he was lord of Overton castle; Samuel Lewis calls him lord of Bromfield and of the fortress of Castell Dinas Brân above Llangollen.[[cite:vcx-lewis-llantysilio]] From 1215 he stood "
        "by Llywelyn ap Iorwerth to the end; as J. E. Lloyd wrote, ‘Madog was unswervingly faithful to his great chief’.[[cite:g50-lloyd2-madoggm,g04-dwb-madoggm]]",
        "On 28 January 1201, at the urging of the abbots of Whitland, Strata Florida, Strata Marcella and Cwm Hir, Madog settled "
        "Cistercian monks at Llyn Egwestl in the commote of Iâl, ‘in a valley known from the ancient pillar of King Elisedd as "
        "Glyn y Groes’. The monks came from Strata Marcella near Welshpool, itself a daughter of Whitland. He gave them lands in "
        "Iâl and Glyndyfrdwy and near Wrexham and Chirk. Valle Crucis was the last Cistercian abbey founded in Wales.[[cite:g50-lloyd2-madoggm,g70-cadw-lb-vallecrucis,g04-dwb-madoggm]] "
        "The freemen of Llangollen later gave the monks a fishery in the Dee near their town, and because they had no seal of "
        "their own they used the seal of Madog, who confirmed the gift in 1234.[[cite:f30c-pen2-valle]]",
        "Madog died in 1236 and was laid to rest in the abbey he had founded. His five sons shared Powys Fadog after him, and "
        "one of them, Gruffudd ap Madog, was buried beside his father, with several of the abbots.[[cite:g04-dwb-madoggm,g50-lloyd2-madoggm,vcx-lewis-llantysilio]] "
        "A carved grave slab of Madog ap Gruffudd is still kept at the abbey.[[cite:vcx-cadw-visit]]",
        "## The White Monks of Glyn y Groes",
        "The Cistercians wore plain habits of undyed wool, which is why they were called the white monks, and their rule bade "
        "them build far from towns and castles. They were no allies of the conqueror; they sought the quiet places of Wales, "
        "and the Welsh came to love them.[[cite:g78-lloyd2-cistercians,f26a-lloyd2-cistercian]] At Glyn y Groes the brothers "
        "had names like Tudur and Hywel. Cadw links these home-grown loyalties with the damage the abbey "
        "suffered in the wars of Edward I and in the years of Owain Glyndŵr’s rising.[[cite:vcx-cadw-visit]]",
        "There was a fire in 1236, the year of the founder’s death, and the church was mended and enlarged over the next "
        "century. An inscription high above the west window records that this part of the church was finished by Abbot "
        "Adda, between 1330 and 1344.[[cite:lp-vallecrucis-coflein,g70-cadw-lb-vallecrucis]] Pennant read it as ‘AD. ADAM. "
        "DMS. Fecit hoc opus. Pace beata quiescat. Amen.’: Lord Adam made this work; may he rest in blessed peace.[[cite:f30c-pen2-valle]]",
        "## Gifts of the Bishops",
        "An abbey that fed the poets so well needed a firm living, and Pennant traced where it came from. Reyner, bishop of St "
        "Asaph, who died in 1224, gave the monks half the tithes of Wrexham, and his successor, Bishop Abraham, gave the other "
        "half in 1227. The next bishop, Hywel ab Ednyfed, gave them the church of Llangollen.[[cite:f30c-pen2-valle]] The monks "
        "also held the patronage of Wrexham, Ruabon, Chirk, Llansantffraid and Llandegla. When Bishop Anian of St Asaph "
        "questioned their right, the case went before the pope’s delegates, and in place of Llandegla the abbey was given a "
        "third of the tithes of Bryneglwys.[[cite:f30c-pen2-valle]]",
        "## Granges, Cows and a Fishery",
        "In 1291 the abbot had near the monastery a grange of three ploughlands and a mill, with other granges let out, the "
        "dairy farm of Nant and thirty cows, the whole valued at £14 14s 8d.[[cite:f30c-pen2-valle]] The fishery on the Dee "
        "added to the table, and the abbey’s own fishpond still lies beside the ruins, the only monastic fishpond left in "
        "Wales.[[cite:f30c-pen2-valle,vcx-cadw-visit]] By the time the abbey was closed its income had grown to £188 a year by "
        "Dugdale’s count, or £214 3s 5d by Speed’s.[[cite:f30c-pen2-valle,vcx-lewis-llantysilio]]",
        "## Home of the Poets",
        "In the fifteenth century Glyn y Groes flourished, and the poets praised its food and its welcome, with meals served in "
        "silver and ale ‘flowing like a river’. Guto’r Glyn, Lewys Môn and Gutun Owain are all linked with the abbey, and "
        "Gutun Owain praised its buildings and its table.[[cite:g70-cadw-lb-vallecrucis,g70-cadw-vallecrucis]] Its greatest "
        "abbot was Dafydd ab Ieuan, born at Trefor in Llangollen parish, who became abbot in 1480. In 1485 he was made "
        "deputy to the Cistercian abbots of Fountains and Woburn in the work of reforming the order in Wales and England, and "
        "that same year Henry VII set him at the head of the men who traced the king’s Welsh descent, Gutun Owain among them. "
        "By 1496 he was warden of St Peter’s, Ruthin, and on 8 January 1500 he was made bishop of St Asaph, keeping his "
        "abbey, until his death at the end of 1503.[[cite:vcx-gg-dafydd,pg-gutun-dwb]]",
        "Guto’r Glyn left a picture of Abbot Dafydd’s house. He called it Llynegwestl and Pant-y-groes, ‘the chief house of the "
        "men of Yale’, and the abbot ‘a second St Asaph for Eglwyseg’. Dafydd made a fine roof of timber from Hyrddin and "
        "planted acorns so that new trees grew; he kept corn in store for three years; ‘no hour for us was without a roast, "
        "there was no dinner without the presence of a hundred’, and twelve craftsmen worked every day with fair gold. Guto "
        "ended: ‘house of the healthy malt liquor, house of the white bread, … house of the poets, and long may it remain that "
        "way!’[[cite:vcx-guto112]] Guto also asked Trahaearn ab Ieuan of Pen-rhos to lend the Book of the Grail to the "
        "abbot.[[cite:vcx-gg-dafydd]] In the next generation Tudur Aled sang to Abbot Siôn ap Dafydd, setting him "
        "beside St Trillo: ‘A Thrillo wrth yr allawr’.[[cite:sp-trillo-lbs]]",
        "## Guto’r Glyn",
        "Guto’r Glyn, whose poems run from the 1430s to the 1490s, was judged by Tudur Aled the best of all poets at praising "
        "men, and he said of himself, ‘ac erioed prydydd gŵr wyf’. He was brought up in Glyn Ceiriog, near Llangollen.[[cite:pg-gutorglyn-dwb,g46-fulton-guto]] "
        "His name, Gitto Glyn, stands on a muster roll for the army that Richard, duke of York, took to Normandy in 1441, and "
        "all his life he thought of himself as a soldier-poet. A Yorkist in the Wars of the Roses, he sang to King Edward IV and "
        "to William Herbert, earl of Pembroke, and he travelled between the houses of the gentry and the abbeys by way of towns "
        "such as Oswestry.[[cite:g46-guto-swansea,pg-gutorglyn-dwb,g46-fulton-guto]] He called Strata Marcella, the mother "
        "house of Valle Crucis, ‘ein tŷ’, our house, and at heart he was more Welshman than Yorkist.[[cite:pg-gutorglyn-dwb]]",
        "## His Last Years",
        "In his old age and blindness Guto was tenderly cared for here by Abbot Dafydd ab Ieuan, his chief patron in those "
        "years; eleven of his poems to or about the abbot survive, and in old age he thanked him for the gift of a buckler.[[cite:pg-gutorglyn-dwb,vcx-gg-dafydd,g46-guto-swansea]] "
        "Other poets envied him his place, and he answered them in verse: he would not leave the abbey, Plas-y-groes, ‘the St "
        "Paul’s of Christendom’, for any three rivals, for it was hard to steal the home of a blind old man.[[cite:vcx-guto116]]",
        "Guto died at Glyn y Groes about 1493, and the abbot saw to his funeral and his funeral feast.[[cite:pg-gutorglyn-dwb]] "
        "Gutun Owain sang his elegy. It opens ‘Farewell, poetic inspiration and cywydd!’ and tells that Guto’s lips had been "
        "silent since Maundy Thursday, that the feast at his laying out was rich with white bread, roast and honey, and that "
        "his coffin lay before blessed Mary. Gutun called him the man who ‘formerly formed Iolo’s poem’, that is, a maker of "
        "praise poetry in the line of Iolo Goch, the fourteenth-century master of that art.[[cite:vcx-gutun126,g46-gutorglyn-titles]] Guto’s "
        "work was gathered in Gwaith Guto’r Glyn in 1939.[[cite:pg-gutorglyn-dwb]]",
        "## Gutun Owain and the Black Book",
        "His fellow poet Gutun Owain, a gentleman of Dudleston in the lordship of Oswestry and a pupil of the master poet "
        "Dafydd ab Edmwnd, wrote many poems to Dafydd ab Ieuan, abbot of Glyn y Groes. Gutun was both poet and scribe, and "
        "later genealogists took him as their authority on the pedigrees of Gwynedd, Powys and the March.[[cite:pg-gutun-dwb]] "
        "The Black Book of Basingwerk was copied here at Glyn y Groes. Pages 89 to 308 are in Gutun Owain’s own hand, and his "
        "part of the chronicle runs on to 1461. It holds Ystoria Dared, the story of Troy, Brut y Brenhinedd, the Kings of the "
        "English and Brut y Tywysogion, and its medieval wooden boards still survive.[[cite:nlw-basingwerk]]",
        "## Owain Glyndŵr and the Abbot",
        "The abbey keeps a place in the story of Owain Glyndŵr too. A manuscript of the Mostyn collection tells that the abbot "
        "of Valle Crucis, walking alone early one morning on the Berwyn, met Owain, and told him that he had risen a hundred "
        "years too soon.[[cite:lg3-bradley-wander]] Before the century was out, men of Welsh blood had come to the throne, and "
        "an abbot of Glyn y Groes was tracing the Welsh descent of Henry VII.[[cite:vcx-gg-dafydd]]",
        "## The End of the Abbey",
        "The abbey was closed in 1537; in Wales only Tintern was richer.[[cite:g70-cadw-vallecrucis]] The last abbot, John Herne, "
        "was given a pension of £23. The abbey stayed with the Crown until James I granted it to Edward Wotton.[[cite:f30c-pen2-valle]] "
        "Part of the buildings became a farmhouse, and another part a cow-shed.[[cite:vcx-lewis-llantysilio]]",
        "Pennant found the church built in the form of a cross, its oldest part the east end with its long narrow pointed "
        "windows. The great west window was divided by stone tracery, with an elegant round window above. Inside, the capitals "
        "of the pillars were finished with fine carved leaves, and the lower part of the abbey was vaulted over rows of low "
        "pillars.[[cite:f30c-pen2-valle]] Samuel Lewis added that the walls were built of the local stone, but the doorways and "
        "windows of freestone brought from far away, and that the old dormitory rested on three rows of groined arches.[[cite:vcx-lewis-llantysilio]] "
        "The stones they drew are the same that stand in the valley of the cross today.",
        "## What Survives",
        "The west front still stands with its eight-light rose window, repaired by Sir George Gilbert Scott in 1872, together "
        "with the chancel walls, the chapter house and the sacristy. Above the chapter house is the monks’ dormitory, and over "
        "the sacristy the abbot’s lodging of the late fifteenth century.[[cite:g70-cadw-lb-vallecrucis,g70-cadw-vallecrucis]] "
        "Cadw lists the abbey at Grade I as one of the most important monastic remains in Wales.[[cite:g70-cadw-lb-vallecrucis]] "
        "J. M. W. Turner painted the ruins.[[cite:vcx-cadw-visit]]",
        "## Visiting",
        "Excavations began in the 1850s, and the abbey is now in Cadw’s care, open all year and free to enter.[[cite:lp-vallecrucis-coflein,g70-cadw-vallecrucis,vcx-cadw-visit]] "
        "Start at the west front and read Abbot Adda’s words high in the gable, then walk up the nave to the lancets of the east "
        "end. In the east range are the rib-vaulted chapter house and, up the stair, the dormitory where the monks slept, and the "
        "grave slab of Madog ap Gruffudd is shown at the abbey. Outside, the fishpond still holds water. Then walk a short way along "
        "the valley to the Pillar of Eliseg that gave the abbey its name.[[cite:vcx-cadw-visit,g70-cadw-vallecrucis,g70-cadw-lb-vallecrucis]]",
        "From Cyngen’s cross to Madog’s abbey, from Abbot Adda’s gable to Abbot Dafydd’s table, Glyn y Groes has kept faith with "
        "the princes and poets of Powys for eight hundred years. Here a prince of Powys Fadog lies with his son, here Guto’r Glyn "
        "found his last home, and here, in Gutun Owain’s hand, the chronicles of the Welsh princes were copied for those who "
        "came after.",
        "-> place-eliseg.html | The Pillar of Eliseg, which gave the abbey its name",
        "-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, founder of Valle Crucis",
        "-> person-guto-r-glyn.html | Guto’r Glyn, who spent his last years at the abbey",
        "-> person-gutun-owain.html | Gutun Owain, poet and scribe of Glyn y Groes",
        "-> person-iolo-goch.html | Iolo Goch, master of praise poetry",
        "-> place-dinasbran.html | Castell Dinas Brân, above the valley",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Gorwedd Abaty Glyn y Groes mewn cwm tawel filltir i’r gogledd o Langollen, dan greigiau Eglwyseg. Fe’i sefydlwyd yn "
        "1201 gan Fadog ap Gruffudd Maelor, Tywysog Powys Fadog, ac mae Cadw’n ei alw’n Gymreig i’r carn o’r funud y’i "
        "sefydlwyd. Yn y bymthegfed ganrif daeth i fri am ei ddysg, ei groeso i’r beirdd a’i lyfrgell o lawysgrifau Cymraeg, ac "
        "yma y treuliodd Guto’r Glyn, un o feirdd mwyaf Cymru, ei flynyddoedd olaf.[[cite:lp-vallecrucis-coflein,g70-cadw-lb-vallecrucis,vcx-cadw-visit,pg-gutorglyn-dwb]]",
        "|| Sefydlwyd | 28 Ionawr 1201, gan Fadog ap Gruffudd Maelor[[cite:g50-lloyd2-madoggm,lp-vallecrucis-coflein]]",
        "|| Enw | Glyn y Groes, ar ôl Colofn Eliseg[[cite:g50-lloyd2-madoggm,g70-cadw-vallecrucis]]",
        "|| Mynaich | Sistersiaid, y mynaich gwynion, o Ystrad Marchell[[cite:g70-cadw-vallecrucis,g04-dwb-madoggm]]",
        "|| Cysegrwyd | I’r Forwyn Fair[[cite:vcx-lewis-llantysilio]]",
        "|| Caewyd | 1537; yng Nghymru dim ond Tyndyrn oedd yn gyfoethocach[[cite:g70-cadw-vallecrucis]]",
        "## Glyn y Groes",
        "Mae’r abaty’n cymryd ei enw o Golofn Eliseg, sy’n sefyll ar ei thwmpath ychydig i fyny’r cwm. Fe’i codwyd yn y nawfed "
        "ganrif gan Gyngen ap Cadell, Brenin Powys, er cof am ei hen daid Elisedd ap Gwylog, a enillasai’r rhan hon o Bowys yn "
        "ôl oddi ar y Saeson. Teyrnasodd Cyngen yn hir a diweddu ei oes ar bererindod i Rufain, lle bu farw yn 854 neu tua hynny, "
        "brenin olaf Powys o linach Cadell.[[cite:g10-ucl-eliseg,g10-cadw-eliseg,f28a-lloyd-eliseg]]",
        "Croes dal â choes gron oedd y golofn gynt. Copïwyd ei thestun Lladin hir o 31 llinell, a fwriadwyd i’w ddarllen yn "
        "uchel, gan Edward Llwyd yn 1696 tra gellid ei ddarllen, a bwriwyd y groes i lawr yn y Rhyfel Cartref. Saif ar garnedd "
        "gladdu o’r Oes Efydd Gynnar, a dyma fan cyfarfod rheolwyr Powys â’u pobl.[[cite:g10-cadw-eliseg,g10-ucl-eliseg,vcx-lewis-llantysilio]] "
        "Cafodd Thomas Pennant mai Llwyn-y-groes oedd enw’r cae, ac mai o enw Eliseg ei hun y daeth enw trefgordd Eglwyseg a’r "
        "creigiau uwchben.[[cite:f30c-pen2-eliseg]] Felly pan ddaeth y mynaich, roedd y cwm eisoes yn dir brenhinol, a galwasant "
        "ef yn Lyn y Groes, Valle Crucis.",
        "Mesurodd Pennant yr hyn oedd ar ôl. Dywedid i’r golofn sefyll yn ddeuddeg troedfedd o uchder pan oedd yn gyfan; yn ei ddydd ef roedd yn chwe throedfedd ac wyth modfedd, wedi’i gosod mewn sylfaen sgwâr a orweddai o hyd yn y twmpath, a phan agorwyd y twmpath ychydig flynyddoedd ynghynt cafwyd esgyrn wedi’u gosod rhwng cerrig gwastad. Barnodd fod gan dywysogion Powys a’i cododd lys yn y wlad hon, yn Ninas Brân ym mhen y dyffryn.[[cite:f30c-pen2-eliseg]]",
        "## Madog ap Gruffudd Maelor",
        "Roedd y sylfaenydd o waed gorau Cymru. Madog oedd mab hynaf Gruffudd Maelor ac Angharad, merch Owain Gwynedd. Gyda’i "
        "frawd Owain olynodd ei dad yn 1191, ac ar farw Owain yn 1197 daeth yn unig reolwr Powys i’r gogledd o’r Rhaeadr a "
        "Thanat, y wlad a gymerodd ei enw fel Powys Fadog.[[cite:g04-dwb-madoggm]] Ymestynnai ei diroedd o Danat hyd gyrion "
        "Caer, ac ef oedd arglwydd castell Overton; mae Samuel Lewis yn ei alw’n arglwydd Maelor Gymraeg a chaer Castell Dinas Brân uwchlaw Llangollen.[[cite:vcx-lewis-llantysilio]] O 1215 safodd gyda Llywelyn ap Iorwerth hyd y diwedd; fel yr ysgrifennodd "
        "J. E. Lloyd, ‘Madog was unswervingly faithful to his great chief’.[[cite:g50-lloyd2-madoggm,g04-dwb-madoggm]]",
        "Ar 28 Ionawr 1201, ar anogaeth abadau Hendy-gwyn, Ystrad Fflur, Ystrad Marchell a Chwm-hir, gosododd Madog fynaich "
        "Sistersaidd yn Llyn Egwestl yng nghwmwd Iâl, mewn cwm a elwid Glyn y Groes ar ôl hen golofn y Brenin Elisedd. Daeth y "
        "mynaich o Ystrad Marchell ger y Trallwng, merch i Hendy-gwyn ei hun. Rhoddodd iddynt diroedd yn Iâl a Glyndyfrdwy a ger "
        "Wrecsam a’r Waun. Glyn y Groes oedd yr abaty Sistersaidd olaf a sefydlwyd yng Nghymru.[[cite:g50-lloyd2-madoggm,g70-cadw-lb-vallecrucis,g04-dwb-madoggm]] "
        "Rhoddodd rhyddfreinwyr Llangollen bysgodfa yn Nyfrdwy ger eu tref i’r mynaich wedyn, a chan nad oedd ganddynt sêl eu "
        "hunain defnyddiasant sêl Madog, a gadarnhaodd y rhodd yn 1234.[[cite:f30c-pen2-valle]]",
        "Bu farw Madog yn 1236 a rhoddwyd ef i orffwys yn yr abaty a sefydlodd. Rhannodd ei bum mab Bowys Fadog ar ei ôl, a "
        "chladdwyd un ohonynt, Gruffudd ap Madog, wrth ochr ei dad, gyda sawl un o’r abadau.[[cite:g04-dwb-madoggm,g50-lloyd2-madoggm,vcx-lewis-llantysilio]] "
        "Cedwir carreg fedd gerfiedig Madog ap Gruffudd yn yr abaty o hyd.[[cite:vcx-cadw-visit]]",
        "## Mynaich Gwynion Glyn y Groes",
        "Gwisgai’r Sistersiaid abidau plaen o wlân heb ei liwio, a dyna pam y’u gelwid yn fynaich gwynion, ac roedd eu rheol yn "
        "eu siarsio i adeiladu ymhell o drefi a chestyll. Nid cynghreiriaid i’r gorchfygwr oeddent; ceisient fannau tawel "
        "Cymru, a daeth y Cymry i’w caru.[[cite:g78-lloyd2-cistercians,f26a-lloyd2-cistercian]] Yng Nglyn y Groes roedd gan y "
        "brodyr enwau fel Tudur a Hywel. Mae Cadw’n cysylltu’r teyrngarwch cartref hwnnw â’r difrod a gafodd yr abaty "
        "yn rhyfeloedd Edward I ac ym mlynyddoedd gwrthryfel Owain Glyndŵr.[[cite:vcx-cadw-visit]]",
        "Bu tân yn 1236, blwyddyn marw’r sylfaenydd, a thrwsiwyd ac ehangwyd yr eglwys dros y ganrif nesaf. Mae arysgrif yn uchel "
        "uwchben y ffenestr orllewinol yn nodi i’r rhan hon o’r eglwys gael ei chwblhau gan yr Abad Adda, rhwng 1330 a 1344.[[cite:lp-vallecrucis-coflein,g70-cadw-lb-vallecrucis]] "
        "Darllenodd Pennant hi fel ‘AD. ADAM. DMS. Fecit hoc opus. Pace beata quiescat. Amen.’: yr Arglwydd Adda a wnaeth y "
        "gwaith hwn; gorffwysed mewn hedd bendigaid.[[cite:f30c-pen2-valle]]",
        "## Rhoddion yr Esgobion",
        "Roedd angen bywoliaeth gadarn ar abaty a borthai’r beirdd mor dda, ac olrheiniodd Pennant o ble y daeth. Rhoddodd "
        "Reyner, esgob Llanelwy, a fu farw yn 1224, hanner degwm Wrecsam i’r mynaich, a rhoddodd ei olynydd, yr Esgob Abraham, "
        "yr hanner arall yn 1227. Rhoddodd yr esgob nesaf, Hywel ab Ednyfed, eglwys Llangollen iddynt.[[cite:f30c-pen2-valle]] "
        "Daliai’r mynaich hefyd nawddogaeth Wrecsam, Rhiwabon, y Waun, Llansanffraid a Llandegla. Pan holodd yr Esgob Anian o "
        "Lanelwy eu hawl, aeth yr achos gerbron cynrychiolwyr y pab, ac yn lle Llandegla rhoddwyd i’r abaty draean degwm "
        "Bryneglwys.[[cite:f30c-pen2-valle]]",
        "## Maenorau, Gwartheg a Physgodfa",
        "Yn 1291 roedd gan yr abad ger y fynachlog faenor o dri aradr o dir a melin, gyda maenorau eraill ar osod, fferm laeth "
        "Nant a deg ar hugain o wartheg, y cyfan gwerth £14 14s 8c.[[cite:f30c-pen2-valle]] Ychwanegai’r bysgodfa ar Ddyfrdwy at "
        "y bwrdd, ac mae pysgodlyn yr abaty ei hun yn gorwedd o hyd wrth yr adfeilion, yr unig bysgodlyn mynachaidd sydd ar ôl "
        "yng Nghymru.[[cite:f30c-pen2-valle,vcx-cadw-visit]] Erbyn cau’r abaty roedd ei incwm wedi tyfu i £188 y flwyddyn yn ôl "
        "cyfrif Dugdale, neu £214 3s 5c yn ôl Speed.[[cite:f30c-pen2-valle,vcx-lewis-llantysilio]]",
        "## Cartref y Beirdd",
        "Yn y bymthegfed ganrif ffynnai Glyn y Groes, a chanmolai’r beirdd ei fwyd a’i groeso, â phrydau mewn llestri arian a "
        "chwrw’n ‘llifo fel afon’. Cysylltir Guto’r Glyn, Lewys Môn a Gutun Owain i gyd â’r abaty, a chanmolodd Gutun Owain ei "
        "adeiladau a’i fwrdd.[[cite:g70-cadw-lb-vallecrucis,g70-cadw-vallecrucis]] Ei abad mwyaf oedd Dafydd ab Ieuan, a aned yn "
        "Nhrefor ym mhlwyf Llangollen, a ddaeth yn abad yn 1480. Yn 1485 fe’i gwnaed yn ddirprwy i abadau Sistersaidd "
        "Fountains a Woburn i ddiwygio’r urdd yng Nghymru a Lloegr, a’r un flwyddyn gosododd Harri VII ef ar ben y gwŷr a "
        "olrheiniodd ach Gymreig y brenin, Gutun Owain yn eu plith. Erbyn 1496 roedd yn warden eglwys San Pedr, Rhuthun, ac ar "
        "8 Ionawr 1500 fe’i gwnaed yn esgob Llanelwy, gan gadw ei abaty, hyd ei farw ddiwedd 1503.[[cite:vcx-gg-dafydd,pg-gutun-dwb]]",
        "Gadawodd Guto’r Glyn ddarlun o dŷ’r Abad Dafydd. Galwodd ef yn Llynegwestl a Phant-y-groes, ‘Penty gwŷr Iâl’, a’r abad "
        "yn ‘ail Asa i Eglwyseg’. Gwnaeth Dafydd do hardd o goed Hyrddin a phlannu mes fel y tyfai coed newydd; cadwai ŷd mewn "
        "stôr am dair blynedd; ‘Ni bu heb rost bob awr ynn, / Ni bu ginio heb gannyn’, a gweithiai deuddeg crefftwr bob dydd ag "
        "aur teg. Clodd Guto: ‘Tŷ’r brag iach, tŷ’r bara gwyn, / Tŷ’r bragod a’r tŵr brigwyn, / Tŷ’r gweiniaid tew ar ginio, / "
        "Tŷ’r beirdd, a phoed hir y bo!’[[cite:vcx-guto112]] Gofynnodd Guto hefyd i Drahaearn ab Ieuan o Ben-rhos fenthyg Llyfr y "
        "Greal i’r abad.[[cite:vcx-gg-dafydd]] Yn y genhedlaeth nesaf canodd Tudur Aled i’r Abad Siôn ap Dafydd, "
        "gan ei osod wrth ochr Sant Trillo: ‘A Thrillo wrth yr allawr’.[[cite:sp-trillo-lbs]]",
        "## Guto’r Glyn",
        "Barnodd Tudur Aled mai Guto’r Glyn, y mae ei gerddi’n rhedeg o’r 1430au hyd y 1490au, oedd y gorau o’r holl feirdd am "
        "ganu i wŷr, a dywedodd ef ei hun, ‘ac erioed prydydd gŵr wyf’. Fe’i magwyd yng Nglyn Ceiriog, ger Llangollen.[[cite:pg-gutorglyn-dwb,g46-fulton-guto]] Mae "
        "ei enw, Gitto Glyn, ar restr mwstwr y fyddin a aeth Richard, dug Iorc, i Normandi yn 1441, a thrwy gydol ei oes "
        "ystyriai ei hun yn fardd-filwr. Yn Iorciad yn Rhyfeloedd y Rhosynnau, canodd i’r Brenin Edward IV ac i William Herbert, "
        "iarll Penfro, a theithiai rhwng tai’r uchelwyr a’r abatai drwy drefi megis Croesoswallt.[[cite:g46-guto-swansea,pg-gutorglyn-dwb,g46-fulton-guto]] "
        "Galwai Ystrad Marchell, mam-dŷ Glyn y Groes, yn ‘ein tŷ’, ac yn ei galon roedd yn fwy o Gymro nag o Iorciad.[[cite:pg-gutorglyn-dwb]]",
        "## Ei Flynyddoedd Olaf",
        "Yn ei henaint a’i ddallineb gofalodd yr Abad Dafydd ab Ieuan, ei brif noddwr yn y blynyddoedd hynny, amdano’n dyner "
        "yma; erys un ar ddeg o’i gerddi i’r abad neu amdano, ac yn ei henaint diolchodd iddo am rodd o darian.[[cite:pg-gutorglyn-dwb,vcx-gg-dafydd,g46-guto-swansea]] "
        "Cenfigennai beirdd eraill wrth ei le, ac atebodd hwy ar gân: ni adawai’r abaty, Plas-y-groes, ‘Pawl y Gred’, er unrhyw "
        "dri chystadleuydd, gan nad hawdd dwyn cartref hen ŵr dall.[[cite:vcx-guto116]]",
        "Bu farw Guto yng Nglyn y Groes tua 1493, a threfnodd yr abad ei angladd a’i wledd angladd.[[cite:pg-gutorglyn-dwb]] Canodd "
        "Gutun Owain ei farwnad. Mae’n agor ‘Yn iach, awen na chywydd!’ ac yn adrodd i wefusau Guto fod yn fud er dydd Iau "
        "Cablyd, i’r wledd pan osodwyd ei gorff allan fod yn llawn bara gwyn, rhost a mêl, ac i’w arch orwedd gerbron Mair "
        "fendigaid. Galwodd Gutun ef y gŵr ‘a eiliai gerdd Iolo gynt’, hynny yw, gŵr a ganai fawl yn llinach Iolo Goch, meistr y "
        "grefft honno yn y bedwaredd ganrif ar ddeg.[[cite:vcx-gutun126,g46-gutorglyn-titles]] Casglwyd gwaith Guto yn Gwaith Guto’r Glyn yn 1939.[[cite:pg-gutorglyn-dwb]]",
        "## Gutun Owain a’r Llyfr Du",
        "Canodd ei gyd-fardd Gutun Owain, uchelwr o Dudleston yn arglwyddiaeth Croesoswallt a disgybl i’r pencerdd Dafydd ab "
        "Edmwnd, lawer o gerddi i Ddafydd ab Ieuan, abad Glyn y Groes. Roedd Gutun yn fardd ac yn gopïydd, a derbyniai "
        "achyddion diweddarach ef yn awdurdod ar achau Gwynedd, Powys a’r Mers.[[cite:pg-gutun-dwb]] Copïwyd Llyfr Du Basing yma "
        "yng Nglyn y Groes. Mae tudalennau 89 hyd 308 yn llaw Gutun Owain ei hun, ac mae ei ran ef o’r cronicl yn rhedeg hyd "
        "1461. Ynddo mae Ystoria Dared, hanes Troea, Brut y Brenhinedd, Brenhinedd y Saeson a Brut y Tywysogion, ac mae ei "
        "fyrddau pren canoloesol yn dal i oroesi.[[cite:nlw-basingwerk]]",
        "## Owain Glyndŵr a’r Abad",
        "Mae gan yr abaty le yn hanes Owain Glyndŵr hefyd. Mae llawysgrif o gasgliad Mostyn yn adrodd i abad Glyn y Groes, wrth "
        "gerdded ar ei ben ei hun yn fore ar y Berwyn, gyfarfod ag Owain, a dweud wrtho iddo godi gan mlynedd yn rhy gynnar.[[cite:lg3-bradley-wander]] "
        "Cyn diwedd y ganrif roedd gwŷr o waed Cymreig wedi dod i’r orsedd, ac roedd abad Glyn y Groes yn olrhain ach Gymreig "
        "Harri VII.[[cite:vcx-gg-dafydd]]",
        "## Diwedd yr Abaty",
        "Caewyd yr abaty yn 1537; yng Nghymru dim ond Tyndyrn oedd yn gyfoethocach.[[cite:g70-cadw-vallecrucis]] Cafodd yr abad olaf, "
        "John Herne, bensiwn o £23. Arhosodd yr abaty gyda’r Goron nes i Iago I ei roi i Edward Wotton.[[cite:f30c-pen2-valle]] "
        "Trodd rhan o’r adeiladau’n ffermdy, a rhan arall yn feudy.[[cite:vcx-lewis-llantysilio]]",
        "Cafodd Pennant yr eglwys wedi’i chodi ar ffurf croes, a’i rhan hynaf oedd y pen dwyreiniol â’i ffenestri hir cul "
        "pigfain. Rhennid y ffenestr orllewinol fawr gan rwyllwaith carreg, a ffenestr gron gain uwchben. Y tu mewn, gorffennwyd "
        "pennau’r pileri â dail cerfiedig cain, a chromennwyd rhan isaf yr abaty dros resi o bileri isel.[[cite:f30c-pen2-valle]] "
        "Ychwanegodd Samuel Lewis fod y muriau o’r garreg leol, ond y drysau a’r ffenestri o garreg rydd a ddygwyd o bell, a bod "
        "yr hen ddortur yn gorffwys ar dair rhes o fwâu croes.[[cite:vcx-lewis-llantysilio]] Y meini a luniasant yw’r un rhai sy’n "
        "sefyll yng nghwm y groes heddiw.",
        "## Yr Hyn Sydd Wedi Goroesi",
        "Mae’r talcen gorllewinol yn sefyll o hyd gyda’i ffenestr gron wyth golau, a atgyweiriwyd gan Syr George Gilbert Scott yn "
        "1872, ynghyd â muriau’r gangell, y cabidyldy a’r festri. Uwchben y cabidyldy mae dortur y mynaich, a thros y festri lety’r "
        "abad o ddiwedd y bymthegfed ganrif.[[cite:g70-cadw-lb-vallecrucis,g70-cadw-vallecrucis]] Mae Cadw’n rhestru’r abaty’n "
        "Radd I fel un o’r gweddillion mynachaidd pwysicaf yng Nghymru.[[cite:g70-cadw-lb-vallecrucis]] Peintiodd J. M. W. Turner "
        "yr adfeilion.[[cite:vcx-cadw-visit]]",
        "## Ymweld",
        "Dechreuwyd cloddio yn y 1850au, ac mae’r abaty yng ngofal Cadw yn awr, ar agor drwy’r flwyddyn ac am ddim.[[cite:lp-vallecrucis-coflein,g70-cadw-vallecrucis,vcx-cadw-visit]] "
        "Dechreuwch wrth y talcen gorllewinol a darllen geiriau’r Abad Adda’n uchel yn y talcen, yna cerddwch ar hyd corff yr "
        "eglwys at lanseti’r pen dwyreiniol. Yn y rhes ddwyreiniol mae’r cabidyldy â’i gromen asennog ac, i fyny’r grisiau, y "
        "ddortur lle cysgai’r mynaich, a dangosir carreg fedd Madog ap Gruffudd yn yr abaty. Y tu allan, mae dŵr yn y pysgodlyn o hyd. Yna "
        "cerddwch ychydig ar hyd y cwm at Golofn Eliseg a roddodd i’r abaty ei enw.[[cite:vcx-cadw-visit,g70-cadw-vallecrucis,g70-cadw-lb-vallecrucis]]",
        "O groes Cyngen i abaty Madog, o dalcen yr Abad Adda i fwrdd yr Abad Dafydd, mae Glyn y Groes wedi cadw ffydd â "
        "thywysogion a beirdd Powys ers wyth can mlynedd. Yma y gorwedd tywysog Powys Fadog gyda’i fab, yma y cafodd Guto’r Glyn "
        "ei gartref olaf, ac yma, yn llaw Gutun Owain, y copïwyd croniclau tywysogion Cymru i’r rhai a ddaeth ar eu hôl.",
        "-> place-eliseg.html | Colofn Eliseg, a roddodd i’r abaty ei enw",
        "-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, sylfaenydd Glyn y Groes",
        "-> person-guto-r-glyn.html | Guto’r Glyn, a dreuliodd ei flynyddoedd olaf yn yr abaty",
        "-> person-gutun-owain.html | Gutun Owain, bardd a chopïydd Glyn y Groes",
        "-> person-iolo-goch.html | Iolo Goch, meistr canu mawl",
        "-> place-dinasbran.html | Castell Dinas Brân, uwchlaw’r cwm",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
