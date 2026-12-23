"""The first eisteddfod, Cardigan, Christmas 1176, at ten minutes (Ifan, 23 November 2026: every big castle to a
ten-minute page, with more pages on its sieges, builders and people). Same format as src/event_long.py; it takes the
place of the old LONG and ADD entries in event_long_medieval.py and event_more_medieval.py (their CITES are kept).
The new sources (prefix ct-) are in src/place_long_castle_cardigan.py."""
from refs import BRUT_Y_TYWYSOGYON
from refs2 import LLOYD, TURVEY, ENCYC
from event_long_medieval import fig, CC0, BY4, SA2

LONG, CITES = {}, {}

LONG["The first eisteddfod"] = dict(
    top="g:place-cardigan",
    figs={
        "greig": fig("Cardigan Castle (1131029).jpg", "J. Greig", CC0,
                     "Cardigan Castle in an old engraving, from the collections of the National Library of Wales.",
                     "Castell Aberteifi mewn hen ysgythriad, o gasgliadau’r Llyfrgell Genedlaethol.", 1000, 728),
        "effigy": fig("Effigy of Lord Rhys Ap Gruffydd - geograph.org.uk - 7286032.jpg", "Eirian Evans", SA2,
                      "The effigy of the Lord Rhys in St Davids Cathedral.",
                      "Delw’r Arglwydd Rhys yn Eglwys Gadeiriol Tyddewi.", 3000, 4000),
        "puppet": fig("Pyped yr Arglwydd Rhys.jpg", "Els Pam Pels", BY4,
                      "The giant puppet of the Lord Rhys at the National Eisteddfod of 2026, 850 years after his eisteddfod.",
                      "Pyped anferth yr Arglwydd Rhys yn Eisteddfod Genedlaethol 2026, 850 mlynedd wedi ei eisteddfod ef.", 3456, 5184),
    },
    refs=[BRUT_Y_TYWYSOGYON, LLOYD, TURVEY, ENCYC],
    en=[
        "At Christmas 1176 the Lord Rhys held a great festival of poetry and music in his new castle at Cardigan. It had been "
        "proclaimed a year ahead across Wales and far beyond, and it ended with two chairs, one for the best poet and one for the "
        "best musician. It is the first eisteddfod of which there is trustworthy record, and the custom it began is alive in "
        "Wales today.[[cite:ct-brut-1176,ct-lloyd-1176]]",
        "|| When | Christmas 1176[[cite:ct-brut-1176]]",
        "|| Where | The castle of Aberteifi, Cardigan[[cite:ct-brut-1176,g02-cadw-cardigancastle]]",
        "|| Host | Rhys ap Gruffudd, the Lord Rhys, prince of Deheubarth[[cite:g07-dwb-rhys]]",
        "|| Prizes | A chair for poetry and a chair for music[[cite:ct-brut-1176]]",
        "## A prince and his new castle",
        "The man who called the poets to Cardigan was the greatest of the princes of Deheubarth. Rhys ap Gruffudd was the younger "
        "son of Gruffudd ap Rhys and Gwenllian, and he had ruled the whole of the south alone since 1155.[[cite:g07-dwb-rhys,ct-lloyd-sons]] "
        "In the great rising of 1164 and 1165 he won back Ceredigion and Emlyn, with the castles of Cardigan and Cilgerran, and "
        "he held them for the rest of his life.[[cite:g07-dwb-rhys]]",
        "Cardigan had been a Norman castle for seventy years when Rhys took it. About 1 November 1165 it was given up to him and "
        "razed to the ground.[[cite:b3f-lloyd-1165]] Six years later he rebuilt it. ‘In that summer’, the Brut says, ‘the lord "
        "Rhys built the castle of Aberteivi, with stone and mortar’.[[cite:ct-brut-1171]] Lloyd writes that Rhys had resolved to "
        "make Aberteifi the chief stronghold of his lands, and that the new castle was ‘a visible emblem of the power of a "
        "prince’.[[cite:ct-lloyd-1171]] The castle’s own historians believe it was the first stone castle ever built by a "
        "Welshman.[[cite:ct-cc-timeline]]",
        "!! greig",
        "## Years of peace",
        "The festival came in a time of peace. In 1171 Henry II made friends with Rhys, gave him Ceredigion, Ystrad Tywi, Ystlwyf "
        "and Efelffre, and the next year made him justice over the whole of South Wales.[[cite:g04-bj-1171]] For the rest of "
        "his life, Lloyd writes, Rhys held a position of unquestioned supremacy in the south.[[cite:ct-lloyd-1171]]",
        "In 1175 Rhys took all the princes of the south with him to the king’s court at Gloucester, and they came home in peace "
        "with him, the Brut says, ‘the most beloved friend of the king at that time’.[[cite:g04-bj-1171,b3f-brut-1175]] Rhys "
        "had won his country back with the sword, and now he could show what a Welsh court could do with peace.",
        "## A sad Christmas in Gwent",
        "The year before had not ended so well. At Christmas 1175 Seisyll ap Dyfnwal of Gwent Uwch Coed, the husband of Rhys’s "
        "sister Gwladus, was killed with his son Gruffudd and many of the leaders of Gwent in the castle of Abergavenny, through the "
        "treachery of the lord of Brycheiniog, though they had come home in peace with Rhys from Gloucester.[[cite:b3f-brut-1175]] "
        "The chronicler wrote that after that open treachery none of the Welsh dared trust the French.[[cite:b3f-brut-1175]]",
        "Lloyd passes from that scene straight to Cardigan, ‘with a rapid transition from grave to gay’.[[cite:ct-lloyd-1176]] A "
        "year after the dark Christmas at Abergavenny, Rhys answered with a Christmas of song, and opened his doors to poets and "
        "players from every land.[[cite:ct-lloyd-1176,ct-brut-1176]]",
        "## Proclaimed a year ahead",
        "The first mark of an eisteddfod is the notice given before it. Rhys’s festival, the Brut says, ‘was proclaimed a year "
        "before it was held, throughout Wales and England and Prydyn and Ireland, and many other countries’.[[cite:ct-brut-1176]] "
        "Prydyn was the old Welsh name for the land of the Picts, and Lloyd reads it as Scotland.[[cite:ct-lloyd-1176]]",
        "Lloyd points out that the year’s notice was given ‘in accordance with a custom which is still followed’.[[cite:ct-lloyd-1176]] "
        "Every eisteddfod proclaimed long before it meets stands in a line that begins with Rhys’s "
        "proclamation from Cardigan.[[cite:ct-lloyd-1176]]",
        "## Two contests",
        "The chronicler set down what happened in plain words.",
        "> And the lord Rhys held a grand festival at the castle of Aberteivi, wherein he appointed two sorts of contention; one between the bards and poets, and the other between the harpers, fiddlers, pipers, and various performers of instrumental music; and he assigned two chairs for the victors in the contentions, and these he enriched with vast gifts. | Brut y Tywysogion, the year 1176",
        "In the Cymraeg of the chronicle it was ‘gwled arbennic’, a special feast, held ‘yn castell Aber Teiui’.[[cite:ct-brut-1176]] "
        "One contest was for the bards and poets, and Lloyd thinks it was meant to test the bards of North and South Wales in "
        "their skill in the Welsh metres.[[cite:ct-lloyd-1176]] The other was for music. It was open, it seems, to minstrels of "
        "any nation and players of any instrument, for the harpers, the crowders with their crwth and the pipers are all named.[[cite:ct-lloyd-1176,ct-brut-1176]]",
        "Here, at the very start, are the two halves of the eisteddfod as we still know them: cerdd dafod, the craft of the "
        "tongue, and cerdd dant, the craft of the string.[[cite:ct-brut-1176,ct-lloyd-1176]]",
        "## Why a chair",
        "The prize in each contest was a chair. Lloyd explains where the idea came from. The chair was suggested, no doubt, by the "
        "chair won by the pencerdd, the chief poet, under the laws of Wales.[[cite:ct-lloyd-1176]]",
        "The laws knew two great poets in a kingdom. The bardd teulu was the chief poet of the court, one of its twenty-four "
        "officers, and one of his duties was to sing the old song called ‘The Monarchy of Britain’ before the household troops "
        "as they stood ready for battle.[[cite:ct-lloyd-pencerdd]] The pencerdd stood higher still. He held no office at court, "
        "but he was the head of all the poets of the kingdom, and even the bardd teulu gave way to him.[[cite:ct-lloyd-pencerdd]]",
        "The sign of the pencerdd’s authority was the chair in which he sat. He won it in a contest of poetry, and so he was "
        "sometimes called the chaired bard, ‘bardd cadeiriog’. The king gave him a harp as the gift of his office.[[cite:ct-lloyd-pencerdd]] "
        "Lloyd adds that, unlike his modern successor who wins a chair at the National Eisteddfod, the pencerdd kept his place for "
        "life.[[cite:ct-lloyd-pencerdd]]",
        "In those days a chair was itself a mark of honour, for most people sat on stools. The furniture historian Richard Bebb "
        "found that, while poets met in assemblies across medieval Europe, the giving of a chair was unique to Wales.[[cite:g07-bbc-chair]]",
        "## The winners",
        "When the contests were over, the chronicler recorded who had won. ‘A young man of his own court, son to Cibon the fiddler, "
        "obtained the victory in instrumental song, and the men of Gwynedd obtained the victory in vocal song.’[[cite:ct-brut-1176]] "
        "BBC Wales gives the musician’s father his Welsh name, Eilon the Crythwr, the crwth-player.[[cite:g07-bbc-1176]]",
        "Lloyd smiled at the result. ‘Thus early did the South prove its aptitude for music and the North its skill in the weaving "
        "of Welsh verse.’[[cite:ct-lloyd-1176]] The prince was generous to everyone else as well. ‘All the other minstrels obtained "
        "from the lord Rhys as much as they asked for, so that there was no one excluded.’[[cite:ct-brut-1176]]",
        "For Lloyd, the day belonged to Rhys. ‘North and South joined to do honour in this memorable gathering to the prince whose "
        "gifts of leadership had made him the first Welshman of his time.’[[cite:ct-lloyd-1176]]",
        "!! effigy",
        "## The court of the Lord Rhys",
        "The court that held the festival was still open-handed twelve years later. In 1188 Rhys entertained Archbishop Baldwin and "
        "Gerald of Wales handsomely at Cardigan, and on the green by the bridge, with Rhys and his sons Maelgwn and Gruffudd "
        "beside them, the archbishop preached the Crusade.[[cite:ct-gerald-1188,ct-lloyd-1188]] Rhys’s own fool, John Spang, "
        "teased his master that if Gerald had preached in Welsh, not one of his men would have been left at home.[[cite:ct-gerald-spang]]",
        "When Rhys died in April 1197, the chronicler called him ‘the head and shield and strength of the South and of all Wales, "
        "and the hope and defence of all the tribes of the Britons’. The verses on his tomb end with the words ‘Wallia jam viduata "
        "dolet’, Wales, now widowed, grieves.[[cite:g07-brut-1197]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "## How we know",
        "Everything we know of the day comes from one source, and it is a good one. Lloyd notes that the lost original of Brut y "
        "Tywysogion, the chronicle of the princes, was written at the time, and it is the authority for the event.[[cite:ct-lloyd-1176]] "
        "The festival is also told in the other versions of the chronicle, so the record has come down to us more than once.[[cite:b3f-brut-1175,g02-brut-cardigan]]",
        "The word eisteddfod is not used in the chronicle. It comes from eistedd, ‘to sit’, and bod, ‘to be’, and it came into "
        "common use only in the fifteenth century.[[cite:g07-bbc-chair,g07-bbc-1176]] But as Lloyd says, the name is missing and "
        "‘its features are unmistakable’: the year’s notice, the two contests and the chairs.[[cite:ct-lloyd-1176]]",
        "Samuel Lewis, in his Topographical Dictionary of 1849, told the day more fully. He wrote that many distinguished guests "
        "came from all four countries, that all the bards of Wales were present, and that after deeds of arms the bards were "
        "gathered in the great hall to be judged.[[cite:ct-lewis-1171]] The castle’s own historians believe that the Lord Rhys’s "
        "hall lies deep beneath the lawn inside the walls.[[cite:ct-cc-explore]]",
        "## Older gatherings in Welsh tradition",
        "Welsh tradition remembers gatherings of bards even before 1176. Samuel Lewis tells of a splendid Christmas feast that "
        "Cadwgan ap Bleddyn gave in his castle at Cardigan in 1107, with an eisteddfod, a grand assembly of the bards.[[cite:f1c-lewis-cardigan]] "
        "The Gwentian Brut, a later chronicle, speaks of eisteddfodau in 1107 and 1136, and it is the only chronicle that does.[[cite:ct-lloyd-1176]] "
        "So Lloyd keeps the title of the first eisteddfod of which there is trustworthy record for the Lord Rhys’s festival, the "
        "one told by a chronicle written at the time.[[cite:ct-lloyd-1176]]",
        "Either way, the honour stays at Cardigan. Whether the bards first gathered there under Cadwgan or under Rhys, it was in "
        "the castle above the Teifi that the custom took the shape it still has: a feast, a year’s notice, a contest in poetry "
        "and a contest in music, and a chair for each winner.[[cite:f1c-lewis-cardigan,ct-lloyd-1176]]",
        "## The eisteddfodau that followed",
        "Rhys’s festival was the first on record, but it was not the last. The next great eisteddfod we know of was held at "
        "Carmarthen about 1451, when Gruffudd ap Nicolas was judge over the poets. The chair went to Dafydd ab Edmwnd, and the "
        "gathering set in order the bardic metres.[[cite:g04-dwb-gapn]]",
        "-> event-the-carmarthen-eisteddfod.html | The Carmarthen eisteddfod",
        "Great eisteddfodau were held at Caerwys in Flintshire in 1523 and 1567, the second under a commission granted by "
        "Elizabeth I. They set the trained masters of the bardic crafts apart from the unskilled, and gave those found worthy a "
        "licence to follow their art.[[cite:tu-mostyn]]",
        "In 1819 an eisteddfod met at the Ivy Bush in Carmarthen, and there Iolo Morganwg joined the Gorsedd of the Bards to the "
        "eisteddfod, with a little circle of stones he took from his pocket. In the words of G. J. Williams, ‘Iolo gave the Welsh "
        "nation a national institution’.[[cite:in-1819-museum]] The first National Eisteddfod and Gorsedd met at Aberdare in "
        "1861.[[cite:in-1819-museum]]",
        "-> event-the-national-eisteddfod.html | The National Eisteddfod",
        "## Cardigan, town of the eisteddfod",
        "Cardigan has never forgotten. When the National Eisteddfod came to the town in 1976, the adjudicators favoured Dic Jones’s "
        "ode ‘Gwanwyn’, though it was ruled out because he had attended a meeting of the Eisteddfod’s Literary Committee; with his ‘Cynhaeaf’ of 1966, it is counted among the finest poems the competition has ever produced.[[cite:g02-dwb-dicjones]] "
        "Late in the 1950s Sir David James founded the Pantyfedwen eisteddfodau at Pontrhydfendigaid, Cardigan and Lampeter, to "
        "give competitors a step between the local eisteddfodau and the National.[[cite:g06-dwb-djjames]]",
        "When the restored castle opened in 2015, a remake of the first eisteddfod chair came home to it.[[cite:g02-bbc-cardigancastle]] "
        "A chair nine feet high, carved by Paul Clarke of Cardigan from local oak, slate and bronze, with a lion’s head from the "
        "arms of Dinefwr and two bronze horses for Rhys’s love of horses, was set on the East Tower.[[cite:g04-wo-chair]] In the "
        "garden stands the castle’s own Eisteddfod chair, which re-imagines the chair won by the poet on Christmas Day 1176.[[cite:ct-cc-chair]] Near it stand the Sword of Peace, a sculpture made to honour "
        "the eisteddfod of 1176 and the power of words over the sword, and a figure of the Lord Rhys himself, carved by Simon "
        "Hedger from the stump of an old oak.[[cite:ct-cc-explore]]",
        "!! puppet",
        "## 850 years on",
        "In 2026, 850 years after Rhys’s gathering, the National Eisteddfod, Eisteddfod y Garreg Las, was held at Llantood, less "
        "than four miles from the site of 1176.[[cite:g07-gov-850]] Small World Theatre built a puppet of the Lord Rhys five "
        "metres tall in Cardigan. It walked from his grave at St Davids through Pembrokeshire, Carmarthenshire and Ceredigion to "
        "Cardigan Castle, and took its last walk across the Eisteddfod field.[[cite:g07-lottery-puppet]]",
        "So the prince came home to his castle, and the poets and musicians of Wales gathered once more within sight of the Teifi. "
        "The chair that Rhys gave at Christmas 1176 is still being won.[[cite:g07-gov-850,ct-lloyd-1176]]",
        "## More on Cardigan",
        "-> place-cardigan.html | Cardigan Castle",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> event-the-lord-rhys.html | The age of the Lord Rhys",
        "-> battle-cardigan-and-cilgerran-taken.html | Cardigan and Cilgerran taken, 1165",
        "-> town-cardigan.html | The town of Cardigan",
    ],
    cy=[
        "Adeg Nadolig 1176 cynhaliodd yr Arglwydd Rhys ŵyl fawr o farddoniaeth a cherddoriaeth yn ei gastell newydd yn Aberteifi. "
        "Fe’i cyhoeddwyd flwyddyn ymlaen llaw drwy Gymru a thu hwnt, a daeth i ben â dwy gadair, un i’r bardd gorau ac un i’r "
        "cerddor gorau. Dyma’r eisteddfod gyntaf y mae cofnod dibynadwy ohoni, ac mae’r arfer a ddechreuodd yn fyw yng Nghymru "
        "heddiw.[[cite:ct-brut-1176,ct-lloyd-1176]]",
        "|| Pryd | Nadolig 1176[[cite:ct-brut-1176]]",
        "|| Ble | Castell Aberteifi[[cite:ct-brut-1176,g02-cadw-cardigancastle]]",
        "|| Gwesteiwr | Rhys ap Gruffudd, yr Arglwydd Rhys, tywysog Deheubarth[[cite:g07-dwb-rhys]]",
        "|| Gwobrau | Cadair i farddoniaeth a chadair i gerddoriaeth[[cite:ct-brut-1176]]",
        "## Tywysog a’i gastell newydd",
        "Y gŵr a alwodd y beirdd i Aberteifi oedd y mwyaf o dywysogion Deheubarth. Rhys ap Gruffudd oedd mab ieuengaf Gruffudd ap "
        "Rhys a Gwenllian, a bu’n rheoli’r de cyfan ar ei ben ei hun ers 1155.[[cite:g07-dwb-rhys,ct-lloyd-sons]] Yng nghodiad mawr "
        "1164 a 1165 adenillodd Geredigion ac Emlyn, gyda chestyll Aberteifi a Chilgerran, a’u dal am weddill ei oes.[[cite:g07-dwb-rhys]]",
        "Bu Aberteifi’n gastell Normanaidd am saith deg mlynedd pan gipiodd Rhys ef. Tua 1 Tachwedd 1165 fe’i hildiwyd iddo a’i chwalu "
        "i’r llawr.[[cite:b3f-lloyd-1165]] Chwe blynedd yn ddiweddarach fe’i hailgododd. ‘Yn yr haf hwnnw’, medd y Brut, ‘y cododd yr "
        "Arglwydd Rhys gastell Aberteifi â charreg a morter’.[[cite:ct-brut-1171]] Mae Lloyd yn ysgrifennu bod Rhys wedi penderfynu "
        "gwneud Aberteifi’n brif gadarnle ei diroedd, a bod y castell newydd yn arwydd gweladwy o rym tywysog.[[cite:ct-lloyd-1171]] "
        "Cred haneswyr y castell ei hun mai hwn oedd y castell carreg cyntaf erioed i’w godi gan Gymro.[[cite:ct-cc-timeline]]",
        "!! greig",
        "## Blynyddoedd o heddwch",
        "Daeth yr ŵyl mewn cyfnod o heddwch. Yn 1171 gwnaeth Harri II gyfeillgarwch â Rhys, rhoi iddo Geredigion, Ystrad Tywi, "
        "Ystlwyf ac Efelffre, a’r flwyddyn wedyn ei wneud yn ustus dros Ddeheudir Cymru gyfan.[[cite:g04-bj-1171]] Am weddill ei "
        "oes, medd Lloyd, daliai Rhys oruchafiaeth ddiamheuol yn y de.[[cite:ct-lloyd-1171]]",
        "Yn 1175 aeth Rhys â holl dywysogion y de gydag ef i lys y brenin yng Nghaerloyw, a daethant adref mewn heddwch gydag ef, "
        "medd y Brut, ‘cyfaill anwylaf y brenin yr amser hwnnw’.[[cite:g04-bj-1171,b3f-brut-1175]] Roedd Rhys wedi ennill ei wlad yn "
        "ôl â’r cleddyf, a nawr gallai ddangos beth y gallai llys Cymreig ei wneud â heddwch.",
        "## Nadolig trist yng Ngwent",
        "Nid oedd y flwyddyn cynt wedi gorffen cystal. Adeg Nadolig 1175 lladdwyd Seisyll ap Dyfnwal o Went Uwch Coed, gŵr Gwladus "
        "chwaer Rhys, gyda’i fab Gruffudd a llawer o arweinwyr Gwent yng nghastell y Fenni, drwy frad arglwydd Brycheiniog, er iddynt "
        "ddod adref mewn heddwch gyda Rhys o Gaerloyw.[[cite:b3f-brut-1175]] Ysgrifennodd y croniclwr na feiddiai neb o’r Cymry, wedi’r "
        "brad agored hwnnw, ymddiried yn y Ffrancod.[[cite:b3f-brut-1175]]",
        "Mae Lloyd yn symud o’r olygfa honno yn syth i Aberteifi, gan droi’n sydyn o’r prudd i’r llon.[[cite:ct-lloyd-1176]] Flwyddyn "
        "wedi’r Nadolig tywyll yn y Fenni, atebodd Rhys â Nadolig o gân, ac agor ei ddrysau i feirdd a cherddorion o bob gwlad.[[cite:ct-lloyd-1176,ct-brut-1176]]",
        "## Ei chyhoeddi flwyddyn ymlaen llaw",
        "Nod cyntaf eisteddfod yw’r rhybudd a roddir cyn ei chynnal. Cyhoeddwyd gŵyl Rhys, medd y Brut, flwyddyn cyn ei chynnal, "
        "‘drwy Gymru a Lloegr a Phrydyn ac Iwerddon a llawer gwlad arall’.[[cite:ct-brut-1176]] Prydyn oedd yr hen enw Cymraeg ar "
        "wlad y Pictiaid, ac mae Lloyd yn ei ddarllen fel yr Alban.[[cite:ct-lloyd-1176]]",
        "Mae Lloyd yn nodi i’r flwyddyn o rybudd gael ei rhoi yn ôl arfer a ddilynir o hyd.[[cite:ct-lloyd-1176]] Mae pob eisteddfod a gyhoeddir ymhell cyn ei "
        "chynnal yn sefyll mewn llinell sy’n dechrau â chyhoeddiad Rhys o Aberteifi.[[cite:ct-lloyd-1176]]",
        "## Dwy ymryson",
        "Cofnododd y croniclwr yr hyn a ddigwyddodd mewn geiriau plaen.",
        "> Ac yna y cynhaliodd yr Arglwydd Rhys wledd arbennig yng nghastell Aberteifi, ac y gosododd ddau fath o ymryson, un rhwng y beirdd a’r prydyddion, a’r llall rhwng y telynorion a’r crythorion a’r pibyddion ac amryfal gerdd arwest; a gosododd ddwy gadair i’r buddugwyr, a’u cyfoethogi â rhoddion mawr. | Brut y Tywysogion, y flwyddyn 1176",
        "Yng Nghymraeg y cronicl ‘gwled arbennic’ oedd hi, gwledd arbennig, a gynhaliwyd ‘yn castell Aber Teiui’.[[cite:ct-brut-1176]] "
        "Roedd un ymryson i’r beirdd a’r prydyddion, ac mae Lloyd o’r farn mai ei bwriad oedd profi beirdd y Gogledd a’r De yn eu "
        "meistrolaeth ar y mesurau Cymraeg.[[cite:ct-lloyd-1176]] Roedd y llall i gerddoriaeth. Roedd yn agored, mae’n debyg, i "
        "gerddorion o unrhyw genedl ac i chwaraewyr unrhyw offeryn, oherwydd enwir y telynorion, y crythorion â’u crwth a’r pibyddion "
        "i gyd.[[cite:ct-lloyd-1176,ct-brut-1176]]",
        "Dyma, ar y dechrau un, ddau hanner yr eisteddfod fel yr ydym yn eu hadnabod o hyd: cerdd dafod a cherdd dant.[[cite:ct-brut-1176,ct-lloyd-1176]]",
        "## Pam cadair",
        "Cadair oedd y wobr ym mhob ymryson. Mae Lloyd yn egluro o ble daeth y syniad. Y gadair a enillai’r pencerdd, y prif fardd, "
        "dan gyfreithiau Cymru a’i hawgrymodd, yn ddiau.[[cite:ct-lloyd-1176]]",
        "Roedd y cyfreithiau’n gwybod am ddau fardd mawr mewn teyrnas. Y bardd teulu oedd prif fardd y llys, un o’i bedwar swyddog ar "
        "hugain, ac un o’i ddyletswyddau oedd canu’r hen gân ‘Unbeiniaeth Prydain’ o flaen y teulu, gosgordd y brenin, wrth iddynt "
        "sefyll yn barod i’r frwydr.[[cite:ct-lloyd-pencerdd]] Safai’r pencerdd yn uwch eto. Nid oedd ganddo swydd yn y llys, ond ef "
        "oedd pennaeth holl feirdd y deyrnas, ac roedd hyd yn oed y bardd teulu’n ildio iddo.[[cite:ct-lloyd-pencerdd]]",
        "Arwydd awdurdod y pencerdd oedd y gadair yr eisteddai ynddi. Fe’i henillai mewn ymryson barddoniaeth, ac felly fe’i gelwid "
        "weithiau’n ‘fardd cadeiriog’. Rhoddai’r brenin delyn iddo’n rhodd ei swydd.[[cite:ct-lloyd-pencerdd]] Ychwanega Lloyd fod y "
        "pencerdd, yn wahanol i’w olynydd modern sy’n ennill cadair yn yr Eisteddfod Genedlaethol, yn cadw ei le am oes.[[cite:ct-lloyd-pencerdd]]",
        "Bryd hynny roedd cadair ei hun yn arwydd o anrhydedd, oherwydd eisteddai’r rhan fwyaf o bobl ar stolion. Canfu’r hanesydd "
        "dodrefn Richard Bebb, er bod beirdd yn cyfarfod mewn cynulliadau ar draws Ewrop yr Oesoedd Canol, mai yng Nghymru’n unig y "
        "rhoddid cadair.[[cite:g07-bbc-chair]]",
        "## Yr enillwyr",
        "Pan ddaeth yr ymrysonau i ben, cofnododd y croniclwr pwy a enillodd. Gŵr ieuanc o lys Rhys ei hun, mab Cibon y crythor, a "
        "orfu ar gerdd dant, a gwŷr Gwynedd a orfu ar gerdd dafod.[[cite:ct-brut-1176]] Mae BBC Cymru yn rhoi i dad y cerddor ei enw "
        "Cymraeg, Eilon y Crythwr.[[cite:g07-bbc-1176]]",
        "Gwenodd Lloyd ar y canlyniad: mor gynnar â hyn, meddai, profodd y De ei ddawn i gerddoriaeth a’r Gogledd ei fedr yn plethu "
        "cerdd Gymraeg.[[cite:ct-lloyd-1176]] Roedd y tywysog yn hael wrth bawb arall hefyd. Cafodd yr holl gerddorion eraill gan yr "
        "Arglwydd Rhys gymaint ag a ofynasant, ‘fel na wrthodwyd neb’.[[cite:ct-brut-1176]]",
        "I Lloyd, Rhys biau’r dydd. Yn y cynulliad cofiadwy hwn, meddai, unodd y Gogledd a’r De i anrhydeddu’r tywysog a oedd, drwy "
        "ei ddawn i arwain, yn Gymro cyntaf ei oes.[[cite:ct-lloyd-1176]]",
        "!! effigy",
        "## Llys yr Arglwydd Rhys",
        "Roedd y llys a gynhaliodd yr ŵyl yr un mor hael ddeuddeng mlynedd yn ddiweddarach. Yn 1188 croesawodd Rhys yr Archesgob "
        "Baldwin a Gerallt Gymro’n hael yn Aberteifi, ac ar y maes gwyrdd ger y bont, a Rhys a’i feibion Maelgwn a Gruffudd gyda hwy, "
        "pregethodd yr archesgob y Groesgad.[[cite:ct-gerald-1188,ct-lloyd-1188]] Tynnodd ffŵl Rhys ei hun, John Spang, goes ei feistr: "
        "pe bai Gerallt wedi pregethu yn Gymraeg, ni fyddai un o’i wŷr ar ôl gartref.[[cite:ct-gerald-spang]]",
        "Pan fu farw Rhys yn Ebrill 1197, galwodd y croniclwr ef yn ben a tharian a chadernid y De a holl Gymru, a gobaith ac "
        "amddiffyn holl genhedloedd y Brytaniaid. Mae’r penillion ar ei fedd yn gorffen â’r geiriau ‘Wallia jam viduata dolet’, mae "
        "Cymru, yn weddw yn awr, yn galaru.[[cite:g07-brut-1197]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "## Sut y gwyddom",
        "Daw popeth a wyddom am y dydd o un ffynhonnell, ac mae’n un dda. Mae Lloyd yn nodi mai cyfoes oedd gwreiddiol coll Brut y "
        "Tywysogion, cronicl y tywysogion, a dyna’r awdurdod am y digwyddiad.[[cite:ct-lloyd-1176]] Adroddir yr ŵyl hefyd yn "
        "fersiynau eraill y cronicl, felly mae’r cofnod wedi dod i lawr atom fwy nag unwaith.[[cite:b3f-brut-1175,g02-brut-cardigan]]",
        "Nid yw’r gair eisteddfod yn y cronicl. Daw o ‘eistedd’ a ‘bod’, a daeth i ddefnydd cyffredin yn y bymthegfed ganrif yn unig.[[cite:g07-bbc-chair,g07-bbc-1176]] "
        "Ond fel y dywed Lloyd, mae’r enw ar goll ond mae’r nodweddion yn ddigamsyniol: y flwyddyn o rybudd, y ddwy ymryson a’r "
        "cadeiriau.[[cite:ct-lloyd-1176]]",
        "Adroddodd Samuel Lewis, yn ei Topographical Dictionary yn 1849, y dydd yn llawnach. Ysgrifennodd i lawer o westeion nodedig "
        "ddod o’r pedair gwlad, fod holl feirdd Cymru yno, ac wedi campau arfau i’r beirdd gael eu casglu yn y neuadd fawr i’w "
        "beirniadu.[[cite:ct-lewis-1171]] Cred haneswyr y castell fod neuadd yr Arglwydd Rhys yn ddwfn dan y lawnt o fewn y muriau.[[cite:ct-cc-explore]]",
        "## Cynulliadau hŷn yn nhraddodiad Cymru",
        "Mae traddodiad Cymru’n cofio cynulliadau o feirdd hyd yn oed cyn 1176. Mae Samuel Lewis yn sôn am wledd Nadolig ysblennydd a "
        "roddodd Cadwgan ap Bleddyn yn ei gastell yn Aberteifi yn 1107, gydag eisteddfod, cynulliad mawr o’r beirdd.[[cite:f1c-lewis-cardigan]] "
        "Mae’r Brut Gwentaidd, cronicl diweddarach, yn sôn am eisteddfodau yn 1107 a 1136, a dyma’r unig gronicl sy’n gwneud hynny.[[cite:ct-lloyd-1176]] "
        "Felly mae Lloyd yn cadw teitl yr eisteddfod gyntaf y mae cofnod dibynadwy ohoni i ŵyl yr Arglwydd Rhys, yr un a adroddir "
        "gan gronicl a ysgrifennwyd ar y pryd.[[cite:ct-lloyd-1176]]",
        "Y naill ffordd neu’r llall, mae’r anrhydedd yn aros yn Aberteifi. Boed i’r beirdd ymgasglu yno gyntaf dan Gadwgan neu dan "
        "Rys, yn y castell uwchben y Teifi y cafodd yr arfer y ffurf sydd ganddo o hyd: gwledd, blwyddyn o rybudd, ymryson mewn "
        "barddoniaeth ac ymryson mewn cerddoriaeth, a chadair i bob enillydd.[[cite:f1c-lewis-cardigan,ct-lloyd-1176]]",
        "## Yr eisteddfodau a ddilynodd",
        "Gŵyl Rhys oedd y gyntaf ar glawr, ond nid yr olaf. Cynhaliwyd yr eisteddfod fawr nesaf y gwyddom amdani yng Nghaerfyrddin "
        "tua 1451, pan oedd Gruffudd ap Nicolas yn feirniad dros y beirdd. Aeth y gadair i Ddafydd ab Edmwnd, a gosododd y cynulliad "
        "y mesurau barddol mewn trefn.[[cite:g04-dwb-gapn]]",
        "-> event-the-carmarthen-eisteddfod.html | Eisteddfod Caerfyrddin",
        "Cynhaliwyd eisteddfodau mawr yng Nghaerwys yn Sir y Fflint yn 1523 a 1567, yr ail dan gomisiwn a roddwyd gan Elisabeth I. "
        "Gosodasant feistri hyfforddedig y crefftau barddol ar wahân i’r rhai di-grefft, a rhoi trwydded i’r rhai teilwng i ddilyn "
        "eu celfyddyd.[[cite:tu-mostyn]]",
        "Yn 1819 cyfarfu eisteddfod yn yr Ivy Bush yng Nghaerfyrddin, ac yno yr unodd Iolo Morganwg Orsedd y Beirdd â’r eisteddfod, "
        "gyda chylch bach o gerrig a dynnodd o’i boced. Yng ngeiriau G. J. Williams, rhoddodd Iolo sefydliad cenedlaethol i genedl "
        "y Cymry.[[cite:in-1819-museum]] Cyfarfu’r Eisteddfod Genedlaethol a’r Orsedd gyntaf yn Aberdâr yn 1861.[[cite:in-1819-museum]]",
        "-> event-the-national-eisteddfod.html | Yr Eisteddfod Genedlaethol",
        "## Aberteifi, tref yr eisteddfod",
        "Nid anghofiodd Aberteifi erioed. Pan ddaeth yr Eisteddfod Genedlaethol i’r dref yn 1976, ffafriodd y beirniaid awdl Dic Jones, "
        "‘Gwanwyn’, er iddi gael ei diarddel am iddo fod mewn cyfarfod o Bwyllgor Llên yr Eisteddfod; gyda’i ‘Cynhaeaf’ yn 1966, fe’i cyfrifir ymhlith y cerddi gorau a gynhyrchodd y gystadleuaeth erioed.[[cite:g02-dwb-dicjones]] "
        "Ddiwedd y 1950au sefydlodd Syr David James eisteddfodau Pantyfedwen ym Mhontrhydfendigaid, Aberteifi a Llanbedr Pont "
        "Steffan, i roi cam i gystadleuwyr rhwng yr eisteddfodau lleol a’r Genedlaethol.[[cite:g06-dwb-djjames]]",
        "Pan agorodd y castell wedi’i adfer yn 2015, daeth copi o gadair yr eisteddfod gyntaf adref iddo.[[cite:g02-bbc-cardigancastle]] "
        "Gosodwyd cadair naw troedfedd o uchder ar y Tŵr Dwyreiniol, a gerfiwyd gan Paul Clarke o Aberteifi o dderw, llechen ac efydd "
        "lleol, gyda phen llew o arfbais Dinefwr a dau farch efydd am gariad Rhys at feirch.[[cite:g04-wo-chair]] Yn yr ardd saif "
        "cadair eisteddfod y castell ei hun, sy’n ail-greu’r gadair a enillodd y bardd ar Ddydd Nadolig 1176.[[cite:ct-cc-chair]] Gerllaw saif Cleddyf Heddwch, cerflun a wnaed "
        "i anrhydeddu eisteddfod 1176 a grym geiriau dros y cleddyf, a delw o’r Arglwydd Rhys ei hun, a gerfiwyd gan Simon Hedger o "
        "fonyn hen dderwen.[[cite:ct-cc-explore]]",
        "!! puppet",
        "## 850 mlynedd yn ddiweddarach",
        "Yn 2026, 850 mlynedd wedi cynulliad Rhys, cynhaliwyd yr Eisteddfod Genedlaethol, Eisteddfod y Garreg Las, yn Llantwd, lai na "
        "phedair milltir o safle 1176.[[cite:g07-gov-850]] Gwnaeth Theatr Byd Bychan byped pum metr o’r Arglwydd Rhys yn Aberteifi. "
        "Cerddodd o’i fedd yn Nhyddewi drwy Sir Benfro, Sir Gaerfyrddin a Cheredigion i Gastell Aberteifi, a cherdded am y tro olaf "
        "ar draws maes yr Eisteddfod.[[cite:g07-lottery-puppet]]",
        "Felly daeth y tywysog adref i’w gastell, ac ymgasglodd beirdd a cherddorion Cymru unwaith eto o fewn golwg i’r Teifi. Mae’r "
        "gadair a roddodd Rhys adeg Nadolig 1176 yn dal i gael ei hennill.[[cite:g07-gov-850,ct-lloyd-1176]]",
        "## Rhagor am Aberteifi",
        "-> place-cardigan.html | Castell Aberteifi",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> event-the-lord-rhys.html | Oes yr Arglwydd Rhys",
        "-> battle-cardigan-and-cilgerran-taken.html | Cipio Aberteifi a Chilgerran, 1165",
        "-> town-cardigan.html | Tref Aberteifi",
    ],
)
