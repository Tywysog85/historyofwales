"""Garn Boduan, Llŷn: the great stone-walled hillfort on the hill above Nefyn, with about 170 round huts inside two
ramparts and a small late fort on the summit, held to be the dwelling of Buan, grandson of Llywarch Hen. One of the
ten-minute hillfort pages (Ifan said yes on 1 Dec 2026 to a 10+ minute page for each fort in the hillforts list).
Same format as src/place_long_hillfort_mynydd_y_gaer.py; the place id is "garn-boduan", so the page is
place-garn-boduan.html.

Sources read 14 Dec 2026 (prefix gbd-): Coflein (RCAHMW) records 95271 Garn Boduan/Bodfean Hillfort (2011), 95292
Tre'r Ceiri (T. Driver 2008, on the late citadels of Garn Boduan and Carn Fadrun) and 401157 Nefyn, read in the
browser on Ifan's PC (the cloud is blocked); the Royal Commission's Caernarvonshire Inventory vol. III (1964), nos.
1522-1527 (the church, Boduan Hall, the hillfort with Hogg's 1954 excavation, and the hut groups on the slopes), as
transcribed on crwydro.co.uk; Baring-Gould and Fisher, Lives of the British Saints vol. I (1907), S. Buan; Gerald of
Wales, Itinerary through Wales II.6 (Hoare's translation, Project Gutenberg); J. E. Lloyd, A History of Wales (1911),
vol. I pp. 236-7 and vol. II pp. 404-5; R. E. Swallow, Archaeologia Cambrensis 168 (2019), on Edward I's Round Table
at Nefyn in 1284. Not read: Hogg's own report (Archaeological Journal 117), so its findings are given as the Inventory
gives them. No figure for the area in acres was found, so only the length and breadth are given.
House rules (EDITORIAL.md): the Britons, never Celts; no doubt words; miles and feet; voice "I" with no feelings and
no visits."""
from person_long_common import src

LONG, CITES = {}, {}

_COF = "https://coflein.gov.uk/en/site/"
_INV = "http://crwydro.co.uk/boduan/?page_id="

CITES["gbd-coflein"] = src(
    "Coflein 95271", "Coflein 95271", "Garn Boduan/Bodfean Hillfort (NPRN 95271)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), August 2011",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), Awst 2011",
    "A titanic hill-top enclosure, about 512 m north to south by 384 m, defined by two successive and somewhat divergent "
    "stone-walled ramparts; within are about 170 circular stone-walled structures, generally 5.2-7.3 m across; on the "
    "highest, eastern edge a small stone-ramparted enclosure about 70 m by 30 m; both the greater and the smaller "
    "enclosures have two gates, one of each blocked in antiquity; a single sherd of pottery shows occupation in the second "
    "century AD; in 2005 the Hillfort Study Group noted damage to the inner citadel from stone shelters recently built on "
    "the summit. Sources: Hogg, Archaeological Journal 117; RCAHMW Caernarvonshire Inventory III (1964), 22-4.",
    "Lloc anferth ar ben bryn, tua 512 m o’r gogledd i’r de wrth 384 m, wedi’i ffinio gan ddau ragfur â muriau cerrig, y "
    "naill ar ôl y llall ac yn gwyro rywfaint oddi wrth ei gilydd; y tu mewn mae tua 170 o adeiladau crwn â muriau cerrig, "
    "fel arfer 5.2-7.3 m ar draws; ar yr ymyl uchaf, ddwyreiniol, lloc bach â rhagfur cerrig tua 70 m wrth 30 m; mae gan y "
    "lloc mawr a’r un bach ddau borth yr un, ac un o bob un wedi’i gau yn yr hen amser; mae un darn o grochenwaith yn dangos "
    "byw yno yn yr ail ganrif OC; yn 2005 nododd y Hillfort Study Group ddifrod i’r cadarnle mewnol gan gysgodfeydd cerrig "
    "newydd ar y copa. Ffynonellau: Hogg, Archaeological Journal 117; Rhestr Sir Gaernarfon III y Comisiwn (1964), 22-4.",
    url=_COF + "95271")

CITES["gbd-inv"] = src(
    "RCAHMW Inventory, no. 1524", "Rhestr y Comisiwn, rhif 1524", "(1524) Garn Boduan",
    "Royal Commission, An Inventory of the Ancient Monuments in Caernarvonshire, vol. III: West (1964), transcribed on crwydro.co.uk",
    "Y Comisiwn Brenhinol, Rhestr Henebion Sir Gaernarfon, cyf. III: Gorllewin (1964), wedi’i drawsgrifio ar crwydro.co.uk",
    "A rocky igneous hill nearly 920 ft high crowned by a large pre-Roman hillfort with defences of two periods enclosing "
    "about 170 huts, and a small late- or post-Roman fort on the summit; excavated in 1954 (Arch. Journ. CXVII). Springs "
    "apparently perpetual on the top. Period I rampart 9-10 ft thick; Period II 13-14 ft thick, standing 5 ft high, "
    "carried down the west side over a boss of rock; only six huts between the two walls. Gates on the south-east "
    "(the more important) and north-east (10 ft wide, blocked in antiquity). Four huts dug, with no finds; hut 90, 26 ft "
    "across, had a ring of six or seven posts; hut 150 built over hut 151, which was of Period I. The small fort: "
    "well-built battered wall with steps of long projecting stones, a south gate in use throughout and a west gate first "
    "narrowed and then blocked; a hut inside with very crude pottery like that of sites after Rome; beads and a mortarium "
    "rim of the 2nd century in the rampart ruins. ‘The name Boduan indicates the Residence of Buan’, said to be a grandson "
    "of Llywarch Hen, who should have lived about 600 or 650; the small fort may have been the actual residence of Buan.",
    "Bryn creigiog igneaidd bron 920 troedfedd o uchder â bryngaer fawr cyn-Rufeinig ar ei ben, ag amddiffynfeydd o ddau "
    "gyfnod yn amgáu tua 170 o gytiau, a chaer fach o ddiwedd cyfnod Rhufain neu wedi hynny ar y copa; cloddiwyd yn 1954 "
    "(Arch. Journ. CXVII). Ffynhonnau ar y copa nad ydynt fel petaent byth yn sychu. Rhagfur Cyfnod I 9-10 troedfedd o "
    "drwch; Cyfnod II 13-14 troedfedd, yn sefyll 5 troedfedd o uchder, wedi’i ddwyn i lawr yr ochr orllewinol dros "
    "glogwyn; dim ond chwe chwt rhwng y ddau fur. Pyrth ar y de-ddwyrain (y pwysicaf) a’r gogledd-ddwyrain (10 troedfedd o "
    "led, wedi’i gau yn yr hen amser). Cloddiwyd pedwar cwt, heb ddarganfyddiadau; roedd gan gwt 90, 26 troedfedd ar draws, "
    "gylch o chwech neu saith postyn; codwyd cwt 150 dros gwt 151, a oedd o Gyfnod I. Y gaer fach: mur gogwyddog wedi’i "
    "adeiladu’n dda â grisiau o gerrig hir yn ymwthio, porth deheuol a ddefnyddiwyd drwy’r amser a phorth gorllewinol a "
    "gulhawyd ac yna a gaewyd; cwt y tu mewn â chrochenwaith garw iawn fel safleoedd wedi Rhufain; gleiniau ac ymyl "
    "mortariwm o’r 2il ganrif yn adfeilion y rhagfur. Mae’r enw Boduan yn golygu cartref Buan, ŵyr i Lywarch Hen yn ôl yr "
    "hanes, a fyddai wedi byw tua 600 neu 650; efallai mai’r gaer fach oedd union gartref Buan.",
    url=_INV + "52")

CITES["gbd-inv-slopes"] = src(
    "RCAHMW Inventory, nos. 1525-7", "Rhestr y Comisiwn, rhifau 1525-7", "(1525-1527) Enclosed hut-groups on Garn Boduan",
    "Royal Commission, Caernarvonshire Inventory, vol. III (1964), transcribed on crwydro.co.uk",
    "Y Comisiwn Brenhinol, Rhestr Sir Gaernarfon, cyf. III (1964), wedi’i drawsgrifio ar crwydro.co.uk",
    "On the south slope at 500 ft, an oval enclosure about 65 ft by 55 ft with huts inside and against it; west-south-west "
    "of Capel Pisgah at about 420 ft, two enclosures with huts of 15-24 ft, and terraces nearby; on the east slope at about "
    "500 ft, a hut 27 ft across in a four-sided enclosure with walls of boulders.",
    "Ar y llethr deheuol ar 500 troedfedd, lloc hirgrwn tua 65 wrth 55 troedfedd â chytiau y tu mewn ac yn ei erbyn; i’r "
    "gorllewin-de-orllewin o Gapel Pisgah ar tua 420 troedfedd, dau loc â chytiau 15-24 troedfedd, a therasau gerllaw; ar y "
    "llethr dwyreiniol ar tua 500 troedfedd, cwt 27 troedfedd ar draws mewn lloc pedairochrog â muriau o glogfeini.",
    url=_INV + "56")

CITES["gbd-inv-parish"] = src(
    "RCAHMW Inventory, nos. 1522-3", "Rhestr y Comisiwn, rhifau 1522-3", "Boduan parish; (1522) the parish church; (1523) Boduan Hall",
    "Royal Commission, Caernarvonshire Inventory, vol. III (1964), transcribed on crwydro.co.uk",
    "Y Comisiwn Brenhinol, Rhestr Sir Gaernarfon, cyf. III (1964), wedi’i drawsgrifio ar crwydro.co.uk",
    "Boduan, until recently usually spelt Bodfean, a parish mostly taken up by the igneous outcrop of Garn Boduan, now "
    "afforested, and the park of Boduan Hall; the church wholly rebuilt in 1894 (architect Henry Kennedy), keeping bells of "
    "1754 and 1774, memorials of the Wynns of Bodvean and a chalice of 1623 inscribed ‘The Parish of Boduean’; Boduan Hall, "
    "home of a younger branch of the Wynn family from the sixteenth century, incorporates a house of 1736.",
    "Boduan, a sillefid tan yn ddiweddar yn Bodfean fel arfer, plwyf a gymerir gan mwyaf gan graig igneaidd Garn Boduan, "
    "sy’n goedwig heddiw, a pharc Plas Boduan; ailadeiladwyd yr eglwys yn llwyr yn 1894 (y pensaer Henry Kennedy), gan gadw "
    "clychau 1754 a 1774, cofebau Wyniaid Bodfean a charegl 1623 ag arno ‘The Parish of Boduean’; mae Plas Boduan, cartref "
    "cangen iau o deulu Wynn o’r unfed ganrif ar bymtheg, yn cynnwys tŷ 1736.",
    url=_INV + "38")

CITES["gbd-bg-buan"] = src(
    "Lives of the British Saints, I", "Lives of the British Saints, I", "The Lives of the British Saints, vol. I, p. 328: S. Buan, Confessor",
    "S. Baring-Gould and John Fisher, Honourable Society of Cymmrodorion, London, 1907; Internet Archive text",
    "S. Baring-Gould a John Fisher, Anrhydeddus Gymdeithas y Cymmrodorion, Llundain, 1907; testun yr Internet Archive",
    "Buan was the son of Ysgwn, son of Llywarch Hen, the sixth-century warrior-bard and prince of the Britons of the north, "
    "who came to Powys and found a refuge with Cynddylan; Buan is the patron of Bodvean, which means the ‘Dwelling or Abode "
    "of Buan’, the old form being Boduan, Bod Fuan; his festival used to be kept there on 4 August.",
    "Roedd Buan yn fab i Ysgwn, fab Llywarch Hen, rhyfelwr-fardd a thywysog Brythoniaid y gogledd yn y chweched ganrif, a "
    "ddaeth i Bowys a chael lloches gyda Chynddylan; Buan yw nawddsant Bodfean, sy’n golygu ‘Trigfan neu Gartref Buan’, a’r "
    "hen ffurf oedd Boduan, Bod Fuan; cedwid ei ŵyl yno ar 4 Awst.",
    url="https://archive.org/stream/livesofbritishsa01bariuoft/livesofbritishsa01bariuoft_djvu.txt")

CITES["gbd-coflein-ceiri"] = src(
    "Coflein 95292", "Coflein 95292", "Tre’r Ceiri Hillfort, Llanaelhaearn (NPRN 95292)",
    "RCAHMW, T. Driver, 2008, with an extract from Driver, The Hillforts of Iron Age Wales (2023)",
    "CBHC, T. Driver, 2008, gyda darn o Driver, The Hillforts of Iron Age Wales (2023)",
    "In the 1950s A. H. A. Hogg and the Royal Commission dug and surveyed the Caernarfonshire hillforts for the county "
    "Inventory; the other prominent stone-built hillforts of Llŷn, principally Garn Boduan and Carn Fadrun, have very late "
    "stone citadels on their highest summits which are thought to have been castles of medieval Welsh princes.",
    "Yn y 1950au bu A. H. A. Hogg a’r Comisiwn Brenhinol yn cloddio ac yn arolygu bryngaerau Sir Gaernarfon ar gyfer "
    "Rhestr y sir; mae gan fryngaerau cerrig amlwg eraill Llŷn, Garn Boduan a Charn Fadrun yn bennaf, gadarnleoedd cerrig "
    "diweddar iawn ar eu copaon uchaf y credir eu bod yn gestyll tywysogion Cymreig yr Oesoedd Canol.",
    url=_COF + "95292")

CITES["gbd-gerald"] = src(
    "Gerald of Wales, Itinerary II.6", "Gerallt Gymro, Hanes y Daith II.6", "The Itinerary of Archbishop Baldwin through Wales, book II, chapter 6",
    "Giraldus Cambrensis, 1191; translated by Sir Richard Colt Hoare; Project Gutenberg text",
    "Gerallt Gymro, 1191; cyfieithiad Syr Richard Colt Hoare; testun Project Gutenberg",
    "Crossing the Traeth Mawr and Traeth Bychan in 1188, Gerald notes two new stone castles, Deudraeth of the sons of Cynan "
    "and Carn Madryn of the sons of Owain, on the headland of Llŷn; ‘We slept that night at Nevyn, on the eve of Palm "
    "Sunday, where the archdeacon, after long inquiry and research, is said to have found Merlin Sylvestris’; Hoare’s note "
    "identifies this as the works of Myrddin Wyllt, son of Morfryn.",
    "Wrth groesi’r Traeth Mawr a’r Traeth Bychan yn 1188, noda Gerallt ddau gastell cerrig newydd, Deudraeth meibion Cynan "
    "a Charn Fadryn meibion Owain, ar benrhyn Llŷn; ‘Cysgasom y noson honno yn Nefyn, ar noswyl Sul y Blodau, lle y dywedir "
    "i’r archddiacon, wedi hir holi a chwilio, gael Myrddin Wyllt’; dywed nodyn Hoare mai gwaith Myrddin Wyllt fab Morfryn "
    "oedd hwn.",
    url="https://www.gutenberg.org/ebooks/1148")

CITES["gbd-lloyd"] = src(
    "Lloyd, History of Wales, 1911", "Lloyd, History of Wales, 1911",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 236-7; vol. II, pp. 404-5",
    "J. E. Lloyd, Longmans, Green and Co., 1911; Internet Archive text",
    "J. E. Lloyd, Longmans, Green and Co., 1911; testun yr Internet Archive",
    "Llŷn, a fertile land that has always kept a considerable population, had three commotes; Dinllaen, named from the "
    "‘dinas’ or cliff castle on the little peninsula of Porthdinllaen, was the northernmost, stretching from Yr Eifl to "
    "Carn Fadryn, and its royal manor was at Nefyn. In the rising against the Normans in the 1090s Gruffudd ap Cynan landed "
    "at Nefyn, gathered a great host of the men of Gwynedd and took the castle of Aberlleiniog.",
    "Roedd gan Llŷn, gwlad ffrwythlon a gadwodd boblogaeth sylweddol erioed, dri chwmwd; Dinllaen, a enwyd ar ôl y ‘dinas’ "
    "neu gaer y clogwyn ar benrhyn bach Porthdinllaen, oedd y mwyaf gogleddol, yn ymestyn o’r Eifl i Garn Fadryn, ac yn "
    "Nefyn yr oedd ei faerdref frenhinol. Yn y codiad yn erbyn y Normaniaid yn y 1090au glaniodd Gruffudd ap Cynan yn "
    "Nefyn, casglu llu mawr o wŷr Gwynedd a chipio castell Aberlleiniog.",
    url="https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt")

CITES["gbd-swallow"] = src(
    "Swallow, Arch. Camb. 2019", "Swallow, Arch. Camb. 2019",
    "Living the dream: the legend, lady and landscape of Caernarfon Castle, Gwynedd, North Wales",
    "Rachel E. Swallow, Archaeologia Cambrensis 168 (2019), pp. 153-195 (Archaeology Data Service)",
    "Rachel E. Swallow, Archaeologia Cambrensis 168 (2019), tt. 153-195 (Archaeology Data Service)",
    "Edward I held a Round Table tournament at Nefyn in 1284, where knights took the parts of Arthur’s knights; Nefyn was a "
    "place with long Arthurian associations, where a book of Merlin’s prophecies had been found a century before.",
    "Cynhaliodd Edward I dwrnamaint y Ford Gron yn Nefyn yn 1284, lle y cymerodd marchogion rannau marchogion Arthur; roedd "
    "Nefyn yn lle â chysylltiadau hir ag Arthur, lle y cafwyd llyfr o broffwydoliaethau Myrddin ganrif ynghynt.",
    url="https://archaeologydataservice.ac.uk/catalogue/adsdata/arch-3493-1/dissemination/168-2019/07-Arch_Camb_168_Swallow_153-195.pdf")

CITES["gbd-coflein-nefyn"] = src(
    "Coflein 401157", "Coflein 401157", "Nefyn (NPRN 401157)",
    "RCAHMW, M. Lloyd Davies, 2009", "CBHC, M. Lloyd Davies, 2009",
    "A small town on the north-west coast of Llŷn with Cymraeg as its first language; its history runs back to the Iron "
    "Age hillfort of Garn Boduan above it; herring fishing was its main trade in the eighteenth and nineteenth centuries; "
    "the foundations of the old church of St Mary go back to the sixth century, the present building of 1827.",
    "Tref fach ar arfordir gogledd-orllewin Llŷn â’r Gymraeg yn iaith gyntaf; mae ei hanes yn mynd yn ôl at fryngaer Garn "
    "Boduan o Oes yr Haearn uwch ei phen; pysgota penwaig oedd ei phrif fasnach yn y ddeunawfed a’r bedwaredd ganrif ar "
    "bymtheg; mae sylfeini hen eglwys y Santes Fair yn mynd yn ôl i’r chweched ganrif, a’r adeilad presennol o 1827.",
    url=_COF + "401157")

LONG["garn-boduan"] = dict(
    en=[
        "Garn Boduan is the rocky hill that rises behind Nefyn on the northern coast of Llŷn, nearly 920 feet high, its "
        "lower slopes now clothed in forest. Its broad summit is closed in by two great stone walls, and inside them lie "
        "the remains of about 170 round huts, the houses of a hill town of the Britons.[[cite:gbd-inv,gbd-coflein]] On the "
        "very top stands a small, strongly walled fort, far later than the rest, and the name of the hill tells whose it "
        "was believed to be: Boduan is Bod Fuan, the dwelling of Buan, grandson of Llywarch Hen.[[cite:gbd-inv,gbd-bg-buan]] "
        "On this page I set out what the walls, the huts and the old books say about one of the great stone forts of "
        "north Wales.",
        "|| Where | The hill above Nefyn, Llŷn, Gwynedd (Caernarfonshire)[[cite:gbd-coflein]]",
        "|| Height | Nearly 920 feet above the sea[[cite:gbd-inv]]",
        "|| The fort | About 1,680 feet by 1,260 feet inside two stone ramparts[[cite:gbd-coflein]]",
        "|| Houses | About 170 round huts, most 17 to 24 feet across[[cite:gbd-coflein,gbd-inv]]",
        "|| On the summit | A small late fort, about 230 feet by 100 feet[[cite:gbd-coflein]]",
        "|| Dug | By A. H. A. Hogg for the Royal Commission, 1954[[cite:gbd-inv,gbd-coflein-ceiri]]",
        "|| The name | Bod Fuan, the dwelling of Buan[[cite:gbd-bg-buan,gbd-inv]]",
        "## The Hill Above Nefyn",
        "Garn Boduan is a hill of hard igneous rock pushed up through the softer ground of Llŷn. On the north and west it "
        "falls very steeply, in places as a sheer drop, to about 200 feet; on the east a cliff below the summit drops to a "
        "broad shelf at about 750 feet, and below that a gentler slope leads down to a saddle at about 450 feet. The top "
        "itself rises in a series of rough shelves from about 750 feet on the west to a blunt summit nearly 920 feet "
        "high.[[cite:gbd-inv]]",
        "What made it a place to live as well as a place to defend was water. The Royal Commission found springs on the "
        "hilltop that seem never to run dry, and shelter from most winds among the rocks; another spring breaks out below "
        "the lower shelf on the east.[[cite:gbd-inv]] A people who could hold this summit had water, shelter and a view "
        "over the whole northern coast of Llŷn and the sea beyond.",
        "Today the parish of Boduan, which until lately was usually spelt Bodfean, is mostly taken up by the hill itself, "
        "now planted with forest, and by the farmland and park of Boduan Hall.[[cite:gbd-inv-parish]] The fort is still "
        "the greatest monument in the parish, as it was when the Royal Commission described it in 1964.",
        "## How Big Is Garn Boduan?",
        "The Royal Commission calls it a titanic hill-top enclosure. From north to south it runs about 512 metres, some "
        "1,680 feet, close to a third of a mile, and from east to west about 384 metres, some 1,260 feet. Two stone-walled "
        "ramparts close it in, one built after the other, and their lines do not quite agree.[[cite:gbd-coflein]] Inside "
        "them stood a whole town of round stone houses.",
        "Across the bay rise the three peaks of Yr Eifl, and on the eastern one stands Tre’r Ceiri, with some 158 huts and "
        "other buildings inside its wall.[[cite:gbd-coflein-ceiri]] Garn Boduan, with about 170, is larger still. Between "
        "them and Carn Fadryn in the heart of the peninsula, the stone forts of Llŷn watched over the same coast and the "
        "same sea.",
        "## Two Walls, Two Ages",
        "The Royal Commission found that the great fort had been walled twice. The first rampart, of Period I, is badly "
        "damaged and survives only in pieces. Where it is best kept, on the north-east, it was 9 to 10 feet thick, a fill "
        "of rubble between faces of rough walling, sometimes built up on a bed of rubble to level the steep hillside. No "
        "gateway that belongs to it survives. One large round hut, number 151, 24 feet across, seems to have stood at the "
        "same time as this first wall.[[cite:gbd-inv]]",
        "The second rampart, of Period II, is built in the same way but far more massive, 13 to 14 feet thick, and better "
        "kept, still standing 5 feet high in places. On the south-east it mostly follows the line of the first wall. On "
        "the west, though, it comes down the hillside to take in a jutting boss of rock, from which most of that face of "
        "the hill can be watched. Only six huts stand in the strip between the older wall and the newer one.[[cite:gbd-inv]] "
        "The builders of the second wall knew exactly what they wanted: a stronger wall, and a lookout over the steepest "
        "approach.",
        "## The Gates",
        "Two gateways pass through the second rampart. The one on the south-east seems to have been the more important, "
        "though it is badly ruined; it was reached by a track built up with a revetment on its lower side, which seems to "
        "be as old as the defences. The other, on the north-east, is well kept, because it was blocked in ancient times. "
        "It was a simple gap about 10 feet wide, the ends of the wall turning slightly inwards, and it too was approached "
        "by a revetted track, shorter and steeper than the other. A third gap, about 500 feet to the north-west, is a "
        "modern breach.[[cite:gbd-inv]]",
        "On the shelf to the east of the fort the Commission found stretches of slight walling, not built for defence. "
        "They look ancient, but nothing found with them dates them, and no trace of ploughing goes with them.[[cite:gbd-inv]]",
        "## The 170 Huts",
        "About 170 huts stood inside the ramparts, all round or nearly so.[[cite:gbd-inv]] Most are between 17 and 24 "
        "feet across, and each was a home with a stone wall, a roof of timber and "
        "thatch, and a hearth.[[cite:gbd-coflein]] Some of their walls are faced mainly with upright stones and others "
        "with laid masonry, and many mix the two, so that the style of a wall tells nothing of its age.[[cite:gbd-inv]]",
        "Four huts were dug in 1954. They gave up no finds at all, but they showed how the houses were built and rebuilt. "
        "In hut 90, 26 feet across, holes in the floor showed that the roof had rested on a ring of six or seven slender "
        "posts set about 6 feet in from the wall. Hut 151, which belonged with the first rampart, had fallen into ruin, and "
        "hut 150, 19 feet across, had then been built on top of it. About 100 feet to the east a smaller hut, number 148, "
        "had been built inside a larger one, number 149.[[cite:gbd-inv]] House on house, the hill town was lived in long "
        "enough to be rebuilt more than once.",
        "The people did not all live inside the walls. On the slopes below lie farmsteads of the same kind of round stone "
        "huts: on the south side, at about 500 feet, an oval yard about 65 feet by 55 with huts inside it and against its "
        "wall; on the east slope, at about 500 feet, a hut 27 feet across in a four-sided yard walled with boulders; and "
        "west-south-west of Capel Pisgah, at about 420 feet, two yards with huts of 15 to 24 feet and terraces "
        "nearby.[[cite:gbd-inv-slopes]] The fort on the summit was the heart of a whole countryside of farms.",
        "As for its age, a single piece of pottery shows that people were living on the hill in the second century AD, in "
        "the years when Rome held the fort at Segontium across the water in Arfon.[[cite:gbd-coflein]]",
        "## The Small Fort on the Summit",
        "On the highest, eastern edge of the hill stands the small fort, about 230 feet from north to south and 100 feet "
        "across.[[cite:gbd-coflein]] Its wall is different from the walls of the great fort. Both its faces are well built "
        "and lean inwards as they rise, the stones are smaller, and the outer face is the better finished. At the northern "
        "end the wall grows much thicker. The way up to the wall-walk was by flights of steps made of long stones set "
        "into the inner face so that they jut out like a stair.[[cite:gbd-inv]]",
        "The small fort was built with two gates. The southern one stayed in use all the time the fort was lived in. It "
        "commanded a shelf that climbs into the fort at an even slope, with sheer crags above and below it, so that "
        "nobody could come at the gate except along that one narrow way. The western gate began as a simple gap; then it "
        "was narrowed by building piers at its outer corners, with signs of corbelling over the passage; and at last it was "
        "blocked by a well-built wall that filled the whole opening, with steps on its inner face like those elsewhere "
        "on the rampart.[[cite:gbd-inv]]",
        "Two hut foundations show inside the small fort. Hogg dug the one beside the western gate. It was like the huts of "
        "the great fort, but of lighter build, and it was no older than the rampart and probably of the same date. On its "
        "floor lay small pieces of very crude pottery. Among the fallen stones of the rampart at the northern end were "
        "several beads and part of the rim of a mortarium, a Roman mixing bowl, probably of the second century AD.[[cite:gbd-inv]]",
        "The Commission weighed this evidence with care. The beads could belong to any time from the first century to the "
        "seventh. The crude pottery in the hut is like that found on sites of the centuries after Rome in the district, "
        "such as Pant-y-saer on Anglesey, and it was unlikely to have come into use until Roman pottery could no longer "
        "be had. The wall of the small fort, they concluded, is of late Roman or post-Roman date.[[cite:gbd-inv]] In "
        "2005 the Hillfort Study Group found that walkers had begun to damage this inner citadel by building stone "
        "shelters on the summit.[[cite:gbd-coflein]]",
        "## Bod Fuan, the Dwelling of Buan",
        "Here the name of the hill speaks. Boduan means the dwelling of Buan, and the Royal Commission pointed out that "
        "Buan was held to be a grandson of Llywarch Hen, so that he would have lived about 600 or 650. They went on: the "
        "small fort may therefore have been the actual residence of Buan, and the scanty dating evidence does not stand "
        "against it.[[cite:gbd-inv]] The archaeology and the old name meet on the summit of Garn Boduan.",
        "The Lives of the British Saints tell us more of Buan. He was the son of Ysgwn, son of Llywarch Hen, the "
        "sixth-century warrior-poet and prince of the Britons of the north, who came to Powys and found a refuge with "
        "Cynddylan. Buan is the patron saint of Boduan, whose name is ‘the Dwelling or Abode of Buan’, an unusual name "
        "for a church; the old form was Boduan, Bod Fuan, and his festival used to be kept there on 4 August.[[cite:gbd-bg-buan]] "
        "So the family of one of the great poets of early Wales is tied by name to this hill, with a prince’s small "
        "fort on its summit and a saint’s church at its foot.",
        "The church of Boduan was wholly rebuilt in 1894 to the design of Henry Kennedy, but it keeps bells of 1754 and "
        "1774, the memorials of the Wynns of Bodvean, and a silver chalice of 1623 inscribed ‘The Parish of "
        "Boduean’.[[cite:gbd-inv-parish]] Boduan Hall below the hill was the home of a younger branch of the Wynn family "
        "from the sixteenth century, and a beam in its roof is carved with the date 1736.[[cite:gbd-inv-parish]]",
        "## Castles of the Princes",
        "Garn Boduan is not the only stone fort of Llŷn with a small late fort on its crown. Toby Driver of the Royal "
        "Commission writes that the prominent stone hillforts of Llŷn, principally Garn Boduan and Carn Fadryn, have very "
        "late stone citadels on their highest summits which are thought to have been castles of medieval Welsh princes.[[cite:gbd-coflein-ceiri]] "
        "Of Carn Fadryn we have a witness. When Gerald of Wales crossed into Llŷn in 1188 with Archbishop Baldwin, he "
        "noted two stone castles newly built: Deudraeth, belonging to the sons of Cynan, and Carn Madryn, the property of "
        "the sons of Owain, on the headland of Llŷn.[[cite:gbd-gerald]] The sons of Owain Gwynedd were raising castles on "
        "the old hill forts of their land.",
        "The princes had their own seat close by. In the Middle Ages Llŷn was a cantref of three commotes, and the "
        "northernmost, Dinllaen, named from the fort on the little peninsula of Porthdinllaen, ran from Yr Eifl to Carn "
        "Fadryn. Its royal manor, the prince’s own court and farm, was at Nefyn, at the foot of Garn Boduan.[[cite:gbd-lloyd]] "
        "In the war against the Normans in the 1090s, Gruffudd ap Cynan landed at Nefyn, gathered a great host of the men "
        "of Gwynedd and went on to take the Norman castle at Aberlleiniog on Anglesey.[[cite:gbd-lloyd]]",
        "## Nefyn and the Book of Myrddin",
        "On the eve of Palm Sunday in 1188, Gerald and the archbishop slept at Nefyn. There, Gerald writes, the archdeacon, "
        "meaning himself, after long inquiry and searching, found the book of Merlin Sylvestris, the Myrddin Wyllt of the "
        "Welsh, whose prophecies he had long sought.[[cite:gbd-gerald]] The town under Garn Boduan was a place where "
        "the oldest writings of the Cymry were kept.",
        "Nearly a century later that fame drew a king. In 1284, after the fall of Llywelyn ap Gruffudd, Edward I held a "
        "great tournament at Nefyn which he called a Round Table, where knights took the parts of the knights of Arthur. "
        "Rachel Swallow notes that Nefyn was a place with long Arthurian associations, where a book of Merlin’s prophecies "
        "had been found a century before.[[cite:gbd-swallow]] The court of the princes of Gwynedd was the place Edward chose "
        "to wear the mantle of Arthur, king of the Britons.",
        "Nefyn grew into a little town of the sea. Herring fishing was its main trade through the eighteenth and "
        "nineteenth centuries, and the old church of St Mary stands on foundations that go back, the Royal Commission "
        "records, to the sixth century, though the present building dates from 1827. The Commission begins the town’s "
        "history with Garn Boduan, whose huts and ramparts still stand above it.[[cite:gbd-coflein-nefyn]]",
        "## Garn Boduan Today",
        "Paths climb from the forest at the foot of the hill to the open summit. The Royal Commission in 1964 found the "
        "fort ruined but not much disturbed, and so it remains: the second rampart still stands to shoulder height in "
        "places, the blocked north-east gate is plain to see, the circles of the huts lie scattered over the shelves of "
        "the summit, and the steps of the small fort still climb its wall.[[cite:gbd-inv]] From the top the whole northern "
        "coast of Llŷn lies open, from Porthdinllaen to Yr Eifl and Tre’r Ceiri, with Carn Fadryn inland.[[cite:gbd-lloyd,gbd-coflein-ceiri]]",
        "Garn Boduan holds a long story in one hill. The Britons of Llŷn walled it twice and filled it with a town of 170 "
        "houses; they were living there when Rome held Segontium; and when Rome was gone, a lord built his small fort on "
        "the summit, the dwelling that gave the hill its name, Bod Fuan, the home of Buan of the line of Llywarch Hen. "
        "Below it the princes of Gwynedd kept their court at Nefyn, and there the book of Myrddin was found. Few hills "
        "in Wales carry so much of its history so plainly.",
        "-> place-trerceiri.html | Tre’r Ceiri, the town of the fortresses on Yr Eifl",
        "-> town-nefyn.html | Nefyn, the town below the hill",
        "-> person-llywarch-hen.html | Llywarch Hen, Buan’s grandfather",
        "-> person-gerallt-gymro.html | Gerald of Wales, who slept at Nefyn in 1188",
        "-> person-myrddin.html | Myrddin, whose book was found at Nefyn",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, who landed at Nefyn",
        "-> person-mared-ferch-gruffudd.html | Mared, sister of Llywelyn the Last, who held Boduan",
        "-> story-hillforts.html | The hill forts of Wales",
    ],
    cy=[
        "Garn Boduan yw’r bryn creigiog sy’n codi y tu ôl i Nefyn ar arfordir gogleddol Llŷn, bron 920 troedfedd o uchder, a’i "
        "lethrau isaf heddiw dan goedwig. Mae dau fur cerrig mawr yn cau ei gopa llydan, a’r tu mewn iddynt mae olion tua 170 "
        "o gytiau crwn, tai tref fryn y Brythoniaid.[[cite:gbd-inv,gbd-coflein]] Ar y copa ei hun saif caer fach â mur cryf, "
        "llawer diweddarach na’r gweddill, ac mae enw’r bryn yn dweud i bwy y credid ei bod yn perthyn: Boduan yw Bod Fuan, "
        "trigfan Buan, ŵyr Llywarch Hen.[[cite:gbd-inv,gbd-bg-buan]] Ar y dudalen hon rwy’n gosod allan yr hyn y mae’r muriau, "
        "y cytiau a’r hen lyfrau yn ei ddweud am un o gaerau cerrig mawr gogledd Cymru.",
        "|| Ble | Y bryn uwchben Nefyn, Llŷn, Gwynedd (Sir Gaernarfon)[[cite:gbd-coflein]]",
        "|| Uchder | Bron 920 troedfedd uwchben y môr[[cite:gbd-inv]]",
        "|| Y gaer | Tua 1,680 troedfedd wrth 1,260 troedfedd o fewn dau ragfur cerrig[[cite:gbd-coflein]]",
        "|| Tai | Tua 170 o gytiau crwn, y rhan fwyaf 17 i 24 troedfedd ar draws[[cite:gbd-coflein,gbd-inv]]",
        "|| Ar y copa | Caer fach ddiweddar, tua 230 troedfedd wrth 100 troedfedd[[cite:gbd-coflein]]",
        "|| Cloddio | Gan A. H. A. Hogg i’r Comisiwn Brenhinol, 1954[[cite:gbd-inv,gbd-coflein-ceiri]]",
        "|| Yr enw | Bod Fuan, trigfan Buan[[cite:gbd-bg-buan,gbd-inv]]",
        "## Y Bryn Uwchben Nefyn",
        "Bryn o graig igneaidd galed yw Garn Boduan a wthiwyd i fyny drwy dir meddalach Llŷn. Ar y gogledd a’r gorllewin mae’n "
        "disgyn yn serth iawn, mewn mannau’n syth i lawr, i tua 200 troedfedd; ar y dwyrain mae clogwyn o dan y copa’n disgyn "
        "at silff lydan ar tua 750 troedfedd, ac oddi tani mae llethr mwynach yn arwain i lawr at fwlch ar tua 450 troedfedd. "
        "Mae’r copa ei hun yn codi’n gyfres o silffoedd garw o tua 750 troedfedd ar y gorllewin at gopa pŵl bron 920 "
        "troedfedd o uchder.[[cite:gbd-inv]]",
        "Yr hyn a’i gwnâi’n lle i fyw yn ogystal â lle i’w amddiffyn oedd dŵr. Cafodd y Comisiwn Brenhinol ffynhonnau ar y "
        "copa nad ydynt fel petaent byth yn sychu, a chysgod rhag y rhan fwyaf o wyntoedd ymhlith y creigiau; mae ffynnon arall "
        "yn tarddu o dan y silff isaf ar y dwyrain.[[cite:gbd-inv]] Roedd gan bobl a allai ddal y copa hwn ddŵr, cysgod a "
        "golygfa dros holl arfordir gogleddol Llŷn a’r môr y tu hwnt.",
        "Heddiw cymerir plwyf Boduan, a sillefid tan yn ddiweddar yn Bodfean fel arfer, gan mwyaf gan y bryn ei hun, sydd "
        "wedi’i blannu’n goedwig, a chan dir fferm a pharc Plas Boduan.[[cite:gbd-inv-parish]] Y gaer yw heneb fwyaf y plwyf o "
        "hyd, fel yr oedd pan ddisgrifiodd y Comisiwn Brenhinol hi yn 1964.",
        "## Pa Mor Fawr Yw Garn Boduan?",
        "Lloc anferth ar ben bryn, medd y Comisiwn Brenhinol. O’r gogledd i’r de mae’n rhedeg tua 512 metr, rhyw 1,680 "
        "troedfedd, bron traean milltir, ac o’r dwyrain i’r gorllewin tua 384 metr, rhyw 1,260 troedfedd. Mae dau ragfur â "
        "muriau cerrig yn ei gau, y naill wedi’i godi ar ôl y llall, ac nid yw eu llinellau’n cytuno’n llwyr.[[cite:gbd-coflein]] "
        "O’u mewn safai tref gyfan o dai cerrig crwn.",
        "Ar draws y bae cyfyd tri chopa’r Eifl, ac ar yr un dwyreiniol saif Tre’r Ceiri, â rhyw 158 o gytiau ac adeiladau "
        "eraill o fewn ei mur.[[cite:gbd-coflein-ceiri]] Mae Garn Boduan, â thua 170, yn fwy byth. Rhyngddynt a Charn Fadryn "
        "yng nghanol y penrhyn, roedd caerau cerrig Llŷn yn gwylio dros yr un arfordir a’r un môr.",
        "## Dau Fur, Dwy Oes",
        "Cafodd y Comisiwn Brenhinol fod y gaer fawr wedi’i chau â mur ddwywaith. Mae’r rhagfur cyntaf, o Gyfnod I, wedi’i "
        "ddifrodi’n ddrwg ac yn goroesi’n ddarnau yn unig. Lle mae orau, ar y gogledd-ddwyrain, roedd yn 9 i 10 troedfedd o "
        "drwch, llenwad o rwbel rhwng wynebau o furio garw, weithiau wedi’i godi ar wely o rwbel i lefelu’r llethr serth. Nid "
        "oes porth sy’n perthyn iddo’n goroesi. Ymddengys i un cwt crwn mawr, rhif 151, 24 troedfedd ar draws, sefyll yr un "
        "pryd â’r mur cyntaf hwn.[[cite:gbd-inv]]",
        "Mae’r ail ragfur, o Gyfnod II, wedi’i adeiladu yn yr un ffordd ond yn llawer mwy anferth, 13 i 14 troedfedd o drwch, "
        "ac mewn cyflwr gwell, yn dal i sefyll 5 troedfedd o uchder mewn mannau. Ar y de-ddwyrain mae’n dilyn llinell y mur "
        "cyntaf gan mwyaf. Ar y gorllewin, fodd bynnag, mae’n dod i lawr y llethr i gynnwys clogwyn sy’n ymwthio allan, y gellir "
        "gwylio’r rhan fwyaf o’r ochr honno i’r bryn ohono. Dim ond chwe chwt sydd yn y llain rhwng yr hen fur a’r un newydd.[[cite:gbd-inv]] "
        "Gwyddai adeiladwyr yr ail fur yn union beth yr oeddent ei eisiau: mur cryfach, a gwylfa dros y ffordd fwyaf serth "
        "ati.",
        "## Y Pyrth",
        "Mae dau borth yn mynd drwy’r ail ragfur. Ymddengys mai’r un ar y de-ddwyrain oedd y pwysicaf, er ei fod wedi’i "
        "ddifetha’n ddrwg; cyrhaeddid ef ar hyd llwybr wedi’i gynnal â wal ar ei ochr isaf, a ymddengys mor hen â’r "
        "amddiffynfeydd. Mae’r llall, ar y gogledd-ddwyrain, mewn cyflwr da, oherwydd iddo gael ei gau yn yr hen amser. Bwlch "
        "syml tua 10 troedfedd o led oedd, a phennau’r mur yn troi ychydig i mewn, a chyrhaeddid yntau hefyd ar hyd llwybr "
        "wedi’i gynnal â wal, yn fyrrach ac yn fwy serth na’r llall. Bwlch modern yw trydydd bwlch, tua 500 troedfedd i’r "
        "gogledd-orllewin.[[cite:gbd-inv]]",
        "Ar y silff i’r dwyrain o’r gaer cafodd y Comisiwn ddarnau o furio ysgafn, nas codwyd i amddiffyn. Maent yn edrych yn "
        "hynafol, ond nid oes dim a gafwyd gyda hwy yn eu dyddio, ac nid oes ôl aredig yn perthyn iddynt.[[cite:gbd-inv]]",
        "## Y 170 o Gytiau",
        "Safai tua 170 o gytiau o fewn y rhagfuriau, pob un yn grwn neu bron yn grwn.[[cite:gbd-inv]] Mae’r rhan fwyaf rhwng "
        "17 a 24 troedfedd ar draws, a bu pob un yn gartref â mur cerrig, to o goed a gwellt, "
        "ac aelwyd.[[cite:gbd-coflein]] Mae rhai o’u muriau wedi’u hwynebu’n bennaf â cherrig ar eu sefyll ac eraill â gwaith "
        "maen wedi’i osod, ac mae llawer yn cymysgu’r ddau, fel nad yw arddull mur yn dweud dim am ei oed.[[cite:gbd-inv]]",
        "Cloddiwyd pedwar cwt yn 1954. Ni roesant unrhyw ddarganfyddiadau o gwbl, ond dangosasant sut y codwyd ac yr ailgodwyd "
        "y tai. Yng nghwt 90, 26 troedfedd ar draws, dangosai tyllau yn y llawr fod y to wedi gorffwys ar gylch o chwech neu "
        "saith postyn main wedi’u gosod tua 6 troedfedd i mewn o’r mur. Roedd cwt 151, a berthynai i’r rhagfur cyntaf, wedi "
        "mynd yn adfail, ac yna codwyd cwt 150, 19 troedfedd ar draws, ar ei ben. Tua 100 troedfedd i’r dwyrain roedd cwt llai, "
        "rhif 148, wedi’i godi y tu mewn i un mwy, rhif 149.[[cite:gbd-inv]] Tŷ ar dŷ, bu pobl yn byw yn y dref fryn yn ddigon "
        "hir iddi gael ei hailgodi fwy nag unwaith.",
        "Nid oedd y bobl i gyd yn byw o fewn y muriau. Ar y llethrau oddi tani mae ffermydd o’r un math o gytiau cerrig crwn: "
        "ar yr ochr ddeheuol, ar tua 500 troedfedd, buarth hirgrwn tua 65 wrth 55 troedfedd â chytiau y tu mewn ac yn erbyn ei "
        "fur; ar y llethr dwyreiniol, ar tua 500 troedfedd, cwt 27 troedfedd ar draws mewn buarth pedairochrog â muriau o "
        "glogfeini; ac i’r gorllewin-de-orllewin o Gapel Pisgah, ar tua 420 troedfedd, dau fuarth â chytiau 15 i 24 troedfedd a "
        "therasau gerllaw.[[cite:gbd-inv-slopes]] Calon cefn gwlad cyfan o ffermydd oedd y gaer ar y copa.",
        "O ran ei hoed, mae un darn o grochenwaith yn dangos bod pobl yn byw ar y bryn yn yr ail ganrif OC, yn y blynyddoedd "
        "pan ddaliai Rhufain y gaer yn Segontium ar draws y dŵr yn Arfon.[[cite:gbd-coflein]]",
        "## Y Gaer Fach ar y Copa",
        "Ar ymyl uchaf, ddwyreiniol y bryn saif y gaer fach, tua 230 troedfedd o’r gogledd i’r de a 100 troedfedd ar "
        "draws.[[cite:gbd-coflein]] Mae ei mur yn wahanol i furiau’r gaer fawr. Mae ei dau wyneb wedi’u hadeiladu’n dda ac yn "
        "gwyro i mewn wrth godi, mae’r cerrig yn llai, a’r wyneb allanol sydd wedi’i orffen orau. Ar y pen gogleddol mae’r mur "
        "yn tewhau’n fawr. Y ffordd i fyny at rodfa’r mur oedd grisiau o gerrig hir wedi’u gosod yn yr wyneb mewnol fel eu bod "
        "yn ymwthio allan fel stâr.[[cite:gbd-inv]]",
        "Codwyd y gaer fach â dau borth. Arhosodd yr un deheuol mewn defnydd yr holl amser y bu pobl yn byw yn y gaer. "
        "Rheolai silff sy’n dringo i mewn i’r gaer ar oledd gyson, â chreigiau serth uwch ei phen ac oddi tani, fel na allai neb "
        "ddod at y porth ond ar hyd yr un ffordd gul honno. Dechreuodd y porth gorllewinol fel bwlch syml; yna fe’i culhawyd "
        "drwy godi pileri ar ei gorneli allanol, ag arwyddion o fwa o gerrig dros y fynedfa; ac o’r diwedd fe’i caewyd gan fur "
        "wedi’i adeiladu’n dda a lenwai’r holl agoriad, â grisiau ar ei wyneb mewnol fel y rhai mewn mannau eraill ar y "
        "rhagfur.[[cite:gbd-inv]]",
        "Mae dau sylfaen cwt i’w gweld y tu mewn i’r gaer fach. Cloddiodd Hogg yr un wrth y porth gorllewinol. Roedd fel "
        "cytiau’r gaer fawr, ond yn ysgafnach ei adeiladwaith, ac nid oedd yn hŷn na’r rhagfur ac roedd o’r un oed mae’n debyg. "
        "Ar ei lawr roedd darnau bach o grochenwaith garw iawn. Ymhlith cerrig syrthiedig y rhagfur ar y pen gogleddol roedd "
        "sawl glain a rhan o ymyl mortariwm, powlen gymysgu Rufeinig, o’r ail ganrif OC mae’n debyg.[[cite:gbd-inv]]",
        "Pwysodd y Comisiwn y dystiolaeth hon yn ofalus. Gallai’r gleiniau berthyn i unrhyw adeg o’r ganrif gyntaf i’r "
        "seithfed. Mae’r crochenwaith garw yn y cwt fel yr hyn a gafwyd ar safleoedd y canrifoedd wedi Rhufain yn yr ardal, "
        "megis Pant-y-saer ym Môn, ac nid oedd yn debyg o ddod i ddefnydd nes na ellid cael crochenwaith Rhufeinig mwyach. Mae "
        "mur y gaer fach, meddent, o ddiwedd cyfnod Rhufain neu wedi hynny.[[cite:gbd-inv]] Yn 2005 cafodd y Hillfort Study "
        "Group fod cerddwyr wedi dechrau difrodi’r cadarnle mewnol hwn drwy godi cysgodfeydd cerrig ar y copa.[[cite:gbd-coflein]]",
        "## Bod Fuan, Trigfan Buan",
        "Yma mae enw’r bryn yn llefaru. Ystyr Boduan yw trigfan Buan, a nododd y Comisiwn Brenhinol y credid bod Buan yn ŵyr i "
        "Lywarch Hen, fel y byddai wedi byw tua 600 neu 650. Aethant ymlaen: efallai felly mai’r gaer fach oedd union gartref "
        "Buan, ac nid yw’r dystiolaeth brin am ei dyddiad yn sefyll yn ei erbyn.[[cite:gbd-inv]] Mae’r archaeoleg a’r hen enw’n "
        "cwrdd ar gopa Garn Boduan.",
        "Mae Lives of the British Saints yn dweud mwy wrthym am Fuan. Roedd yn fab i Ysgwn, fab Llywarch Hen, rhyfelwr-fardd a "
        "thywysog Brythoniaid y gogledd yn y chweched ganrif, a ddaeth i Bowys a chael lloches gyda Chynddylan. Buan yw "
        "nawddsant Boduan, a’i enw’n golygu ‘Trigfan neu Gartref Buan’, enw anghyffredin ar eglwys; yr hen ffurf oedd Boduan, "
        "Bod Fuan, a chedwid ei ŵyl yno ar 4 Awst.[[cite:gbd-bg-buan]] Felly mae teulu un o feirdd mawr Cymru gynnar wedi’i "
        "glymu wrth ei enw i’r bryn hwn, â chaer fach tywysog ar ei gopa ac eglwys sant wrth ei droed.",
        "Ailadeiladwyd eglwys Boduan yn llwyr yn 1894 i gynllun Henry Kennedy, ond mae’n cadw clychau 1754 a 1774, cofebau "
        "Wyniaid Bodfean, a charegl arian 1623 ag arno ‘The Parish of Boduean’.[[cite:gbd-inv-parish]] Plas Boduan o dan y "
        "bryn oedd cartref cangen iau o deulu Wynn o’r unfed ganrif ar bymtheg, ac mae trawst yn ei do wedi’i gerfio â’r "
        "dyddiad 1736.[[cite:gbd-inv-parish]]",
        "## Cestyll y Tywysogion",
        "Nid Garn Boduan yw’r unig gaer gerrig yn Llŷn â chaer fach ddiweddar ar ei chopa. Ysgrifenna Toby Driver o’r Comisiwn "
        "Brenhinol fod gan fryngaerau cerrig amlwg Llŷn, Garn Boduan a Charn Fadryn yn bennaf, gadarnleoedd cerrig diweddar "
        "iawn ar eu copaon uchaf y credir eu bod yn gestyll tywysogion Cymreig yr Oesoedd Canol.[[cite:gbd-coflein-ceiri]] Mae "
        "gennym dyst am Garn Fadryn. Pan groesodd Gerallt Gymro i Lŷn yn 1188 gyda’r Archesgob Baldwin, nododd ddau gastell "
        "cerrig newydd eu codi: Deudraeth, eiddo meibion Cynan, a Charn Fadryn, eiddo meibion Owain, ar benrhyn Llŷn.[[cite:gbd-gerald]] "
        "Roedd meibion Owain Gwynedd yn codi cestyll ar hen fryngaerau eu gwlad.",
        "Roedd gan y tywysogion eu sedd eu hunain gerllaw. Yn yr Oesoedd Canol roedd Llŷn yn gantref o dri chwmwd, a’r mwyaf "
        "gogleddol, Dinllaen, a enwyd ar ôl y gaer ar benrhyn bach Porthdinllaen, yn rhedeg o’r Eifl i Garn Fadryn. Yn Nefyn, "
        "wrth droed Garn Boduan, yr oedd ei faerdref frenhinol, llys a fferm y tywysog ei hun.[[cite:gbd-lloyd]] Yn y rhyfel yn "
        "erbyn y Normaniaid yn y 1090au, glaniodd Gruffudd ap Cynan yn Nefyn, casglu llu mawr o wŷr Gwynedd a mynd ymlaen i "
        "gipio castell y Normaniaid yn Aberlleiniog ym Môn.[[cite:gbd-lloyd]]",
        "## Nefyn a Llyfr Myrddin",
        "Ar noswyl Sul y Blodau yn 1188, cysgodd Gerallt a’r archesgob yn Nefyn. Yno, ysgrifenna Gerallt, cafodd yr "
        "archddiacon, sef ef ei hun, wedi hir holi a chwilio, lyfr Merlin Sylvestris, Myrddin Wyllt y Cymry, y bu’n chwilio am "
        "ei broffwydoliaethau ers amser maith.[[cite:gbd-gerald]] Roedd y dref o dan Garn Boduan yn lle y cedwid ysgrifeniadau "
        "hynaf y Cymry.",
        "Bron ganrif yn ddiweddarach denodd y bri hwnnw frenin. Yn 1284, wedi cwymp Llywelyn ap Gruffudd, cynhaliodd Edward I "
        "dwrnamaint mawr yn Nefyn a alwodd yn Ford Gron, lle y cymerodd marchogion rannau marchogion Arthur. Noda Rachel Swallow "
        "fod Nefyn yn lle â chysylltiadau hir ag Arthur, lle y cafwyd llyfr o broffwydoliaethau Myrddin ganrif ynghynt.[[cite:gbd-swallow]] "
        "Llys tywysogion Gwynedd oedd y lle a ddewisodd Edward i wisgo mantell Arthur, brenin y Brythoniaid.",
        "Tyfodd Nefyn yn dref fach y môr. Pysgota penwaig oedd ei phrif fasnach drwy’r ddeunawfed a’r bedwaredd ganrif ar "
        "bymtheg, ac mae hen eglwys y Santes Fair yn sefyll ar sylfeini sy’n mynd yn ôl, medd y Comisiwn Brenhinol, i’r chweched "
        "ganrif, er bod yr adeilad presennol o 1827. Mae’r Comisiwn yn dechrau hanes y dref â Garn Boduan, y mae ei chytiau a’i "
        "rhagfuriau’n dal i sefyll uwch ei phen.[[cite:gbd-coflein-nefyn]]",
        "## Garn Boduan Heddiw",
        "Mae llwybrau’n dringo o’r goedwig wrth droed y bryn i’r copa agored. Yn 1964 cafodd y Comisiwn Brenhinol y gaer yn "
        "adfail ond heb ei haflonyddu’n fawr, ac felly y mae: mae’r ail ragfur yn dal i sefyll at uchder ysgwydd mewn mannau, mae "
        "porth caeedig y gogledd-ddwyrain yn amlwg, mae cylchoedd y cytiau ar wasgar dros silffoedd y copa, ac mae grisiau’r gaer "
        "fach yn dal i ddringo ei mur.[[cite:gbd-inv]] O’r copa mae holl arfordir gogleddol Llŷn yn agored, o Borthdinllaen i’r "
        "Eifl a Thre’r Ceiri, a Charn Fadryn yn y tir.[[cite:gbd-lloyd,gbd-coflein-ceiri]]",
        "Mae Garn Boduan yn dal stori hir mewn un bryn. Caeodd Brythoniaid Llŷn hi â mur ddwywaith a’i llenwi â thref o 170 o "
        "dai; roeddent yn byw yno pan ddaliai Rhufain Segontium; a phan oedd Rhufain wedi mynd, cododd arglwydd ei gaer fach ar y "
        "copa, y drigfan a roddodd i’r bryn ei enw, Bod Fuan, cartref Buan o linach Llywarch Hen. Oddi tano cadwai tywysogion "
        "Gwynedd eu llys yn Nefyn, ac yno y cafwyd llyfr Myrddin. Ychydig o fryniau yng Nghymru sy’n cario cymaint o’i hanes mor "
        "eglur.",
        "-> place-trerceiri.html | Tre’r Ceiri, tref y caerau ar yr Eifl",
        "-> town-nefyn.html | Nefyn, y dref o dan y bryn",
        "-> person-llywarch-hen.html | Llywarch Hen, taid Buan",
        "-> person-gerallt-gymro.html | Gerallt Gymro, a gysgodd yn Nefyn yn 1188",
        "-> person-myrddin.html | Myrddin, y cafwyd ei lyfr yn Nefyn",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, a laniodd yn Nefyn",
        "-> person-mared-ferch-gruffudd.html | Mared, chwaer Llywelyn ein Llyw Olaf, a ddaliai Foduan",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
