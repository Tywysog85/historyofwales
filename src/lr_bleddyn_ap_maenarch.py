# Bleddyn ap Maenarch, Last King of Brycheiniog (story-bleddyn-ap-maenarch.html, /en/long-reads/bleddyn-ap-maenarch,
# /cy/erthyglau/bleddyn-ap-maenarch). A ten-minute long read, 7 December 2026: the fourth Welsh Journals Online page
# (/mnt/project-files/book-pages/welsh-journals-ideas-4dec.md, idea 4).
# Read for it (no Wikipedia):
#   Theophilus Jones, A History of the County of Brecknock (1805-09; Glanusk edition, Brecknock, 1909), vol. 1,
#     pp. 56-66 (Internet Archive historyofcountyo01jone, full text): Maenarch and Elinor of Cantref Selyf; Bleddyn's
#     marriage to Rhys ap Tewdwr's sister; Llechryd; Llywel given to Idio Wyllt; the battle near Brecon as Hugh Thomas
#     and other MSS tell it (Heol y Cymry, Cwmgwern y gad, Ffynnon Pen Rhys, Caerbannau); Bernard's castle and manors;
#     Gwrgan and Cradoc; the rising of 1094; Cadwgan ap Bleddyn slain 1098; the arms and descendants. Pre-1900:
#     quoted freely.
#   The Welsh chronicle (Brut y Tywysogion, as Jones quotes it from the Red Book of Hergest): Rhys ap Tewdwr slain by
#     the French who lived in Brycheiniog; the modern date is 1093.
#   Brycheiniog (the Brecknock Society's journal) and the site's own pages on Rhys ap Tewdwr, Brecon Priory and the
#     kingdom were the starting point (welsh-journals-ideas-4dec.md).
# Notes: the burial at Strata Florida is given as Jones records it (the abbey as we know it was founded later, in 1164);
#   Jones's harsh words about other Welsh rulers of the time are left out (EDITORIAL.md).
from person_long_common import src as _src

_B, _W = "b", "w"  # same as refs.B, W
_SA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_SA4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")
_TJ = "https://archive.org/details/historyofcountyo01jone"


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "bm-gaer": _f("Y Gaer Brecon HenSne 10 west gate.JPG", "PicturePrince", _SA4,
        "The west gate of Y Gaer, the old Roman fort above the Usk: Theophilus Jones believed it was Caerbannau, the stronghold of Bleddyn ap Maenarch",
        "Porth gorllewinol Y Gaer, yr hen gaer Rufeinig uwchben Wysg: credai Theophilus Jones mai hon oedd Caerbannau, cadarnle Bleddyn ap Maenarch", 1400, 1050),
    "bm-castle": _f("Brecon Castle (geograph 4250259).jpg", "Philip Pankhurst", _SA2,
        "Brecon Castle, raised by Bernard de Neufmarché where the Honddu meets the Usk, after Bleddyn fell",
        "Castell Aberhonddu, a godwyd gan Bernard de Neufmarché lle mae Honddu’n cwrdd ag Wysg, wedi i Bleddyn syrthio", 5600, 3670),
    "bm-cathedral": _f("Brecon Cathedral - geograph.org.uk - 4250699.jpg", "Philip Pankhurst", _SA2,
        "Brecon Cathedral, once the priory of St John that Bernard founded outside his castle walls",
        "Eglwys Gadeiriol Aberhonddu, gynt priordy Sant Ioan a sefydlodd Bernard y tu allan i furiau ei gastell", 1400, 895),
    "bm-strata": _f("Strata Florida Abbey - geograph.org.uk - 4934603.jpg", "Gareth James", _SA2,
        "Strata Florida, Ystrad Fflur, the abbey of the princes of Deheubarth: Theophilus Jones recorded that Bleddyn was laid to rest there",
        "Ystrad Fflur, abaty tywysogion Deheubarth: cofnododd Theophilus Jones i Bleddyn gael ei gladdu yno", 1400, 1050),
}

STORY = dict(id="bleddyn-ap-maenarch", era="medieval", art="book", mins=11, figs=FIGS,
  people=["rhys-ap-tewdwr", "brychan"],
  places=["brecon-castle", "brecon-cathedral", "strataflorida", "llangorse-crannog"],
  links=[("person-rhys-ap-tewdwr.html", "Rhys ap Tewdwr", "Rhys ap Tewdwr"),
         ("event-rhys-ap-tewdwr-falls.html", "Rhys ap Tewdwr falls, 1093", "Cwymp Rhys ap Tewdwr, 1093"),
         ("battle-rhys-ap-tewdwrs-last-battle.html", "Rhys ap Tewdwr’s last battle", "Brwydr olaf Rhys ap Tewdwr"),
         ("kings-brycheiniog.html", "The kings of Brycheiniog", "Brenhinoedd Brycheiniog"),
         ("person-brychan.html", "Brychan", "Brychan"),
         ("place-llangorse-crannog.html", "Llangorse crannog", "Crannog Llan-gors"),
         ("place-brecon-castle.html", "Brecon Castle", "Castell Aberhonddu"),
         ("place-brecon-cathedral.html", "Brecon Cathedral", "Eglwys Gadeiriol Aberhonddu"),
         ("story-llywel-stone.html", "The Llywel Stone", "Carreg Llywel"),
         ("town-brecon.html", "Brecon", "Aberhonddu")],
  en="Bleddyn ap Maenarch, Last King of Brycheiniog",
  cy="Bleddyn ap Maenarch, Brenin Olaf Brycheiniog",
  sumEn="Six hundred years after Brychan, the whole of Brycheiniog was ruled again by one Welsh king. His name was Bleddyn ap Maenarch, brother-in-law to Rhys ap Tewdwr of Deheubarth, and in 1093 he fell defending his country against the Norman Bernard de Neufmarché, near the place where Brecon now stands. This is the story of the last king of Brycheiniog, his battle, his sons who would not give in, and the lane that still bears the name of his army.",
  sumCy="Chwe chan mlynedd wedi Brychan, roedd Brycheiniog i gyd dan un brenin Cymreig eto. Bleddyn ap Maenarch oedd ei enw, brawd-yng-nghyfraith i Rhys ap Tewdwr o Ddeheubarth, ac yn 1093 syrthiodd yn amddiffyn ei wlad rhag y Norman Bernard de Neufmarché, ger y fan lle saif Aberhonddu heddiw. Dyma hanes brenin olaf Brycheiniog, ei frwydr, ei feibion na ildient, a’r lôn sy’n dal i gario enw ei fyddin.",
  pEn=[
   "Just north of Brecon, a narrow lane climbs out of the town towards the hamlet of Battle. For more than two hundred years the people of Brycheiniog have called it Heol y Cymry, the lane of the Welsh. Beside it, on the common, there was once a spring called Ffynnon Pen Rhys, the well of Rhys’s head. Both names, as the old county historian Theophilus Jones recorded in 1805, remember the day the last king of Brycheiniog went out to fight for his country, and did not come home.[[cite:bm-tj-battle]]",
   "His name was Bleddyn ap Maenarch. He ruled a Welsh kingdom that had stood since the days of Brychan in the fifth century, and he was the last of its kings. In 1093, alongside his brother-in-law Rhys ap Tewdwr, king of Deheubarth, he fought the Norman baron Bernard de Neufmarché for the land of his fathers. This is his story, told from the old history of the county and the chronicles of Wales.",
   "|| Kingdom | Brycheiniog, the land of Brychan, between the Wye, the Usk and the Black Mountain",
   "|| Father | Maenarch, who united Brycheiniog and Cantref Selyf (recorded)[[cite:bm-tj-maenarch]]",
   "|| Wife | Elinor, sister of Rhys ap Tewdwr, king of Deheubarth (recorded)[[cite:bm-tj-battle]]",
   "|| Stronghold | Caerbannau, by the Ysgir and the Usk (recorded)[[cite:bm-tj-battle]]",
   "|| Fell | 1093, near Brecon, against Bernard de Neufmarché (early chronicle)[[cite:bm-tj-battle]]",
   "|| Arms | Black, a chevron between three silver spear-heads, their points stained with blood (recorded)[[cite:bm-tj-sons]]",
   "## The House of Brychan",
   "Brycheiniog takes its name from Brychan, the fifth-century king whose many sons and daughters became saints all over Wales, Cornwall and Brittany. After his death, so Theophilus Jones read in the old pedigrees, his kingdom was shared between two of his sons. One part kept the name Brycheiniog. The other, in the north-west along the Usk and the Wye, came to be called Cantref Selyf. The rulers of both called themselves kings, and their royal island stood in Llyn Syfaddan, the lake of Llangorse, where the crannog of the kings of Brycheiniog can still be seen near the northern shore.[[cite:bm-tj-maenarch]]",
   "The kingdom was small, but it was never easy prey. In 916, the English chronicle records, Æthelflæd, the Lady of the Mercians, sent an army into Wales that broke into the royal island at Llangorse and carried off the king’s wife with thirty-three others. Brycheiniog survived even that. Its kings went on ruling for nearly two hundred years more, between the great kingdoms of Deheubarth to the west and Gwent and Morgannwg to the south, keeping their own line and their own land while greater realms rose and fell around them.",
   "For six hundred years the two halves stayed apart. Then, in the eleventh century, Maenarch ap Dryffin came to rule Brycheiniog. Jones describes him as a peaceful king who kept out of the wars of his neighbours and spent his strength in improving the land he had inherited. He married Elinor, the only daughter and heiress of Einion ap Selyf, lord of Cantref Selyf, who was herself, Jones says, sixteenth in descent from Brychan. Through that marriage, ‘after an interval of near six hundred years’, the whole of the old kingdom of Brychan was united again under one man.[[cite:bm-tj-maenarch]]",
   "It was into this united kingdom that Bleddyn was born, and it was this kingdom that he inherited from his father. Through his mother he carried the blood of Brychan; through his father the blood of the kings of Brycheiniog. No house in Wales had a longer line.",
   "## Brother to the King of Deheubarth",
   "Soon after his father’s death, Bleddyn married Elinor, daughter of Tewdwr Mawr and sister of Rhys ap Tewdwr, who had been chosen king of Deheubarth. It was a wise marriage, and it tied the little kingdom of Brycheiniog to the greatest power in the south. Jones calls Rhys ‘an able, a brave, and an active prince’.[[cite:bm-tj-battle]]",
   "The two brothers-in-law fought side by side. When Rhys was driven from his kingdom by rivals and went to Ireland, he came back with a fleet of Irish and Scots and marched inland from the coast of Ceredigion. Bleddyn, Jones tells us, joined him ‘with all the force he could raise’. They met their enemies at Llechryd and won a great victory there, in 1088. Jones placed the battle by the Wye in the parish of Disserth, in Radnorshire, and recorded an old Welsh verse about three graves near Cwmdeuddwr where three chiefs from Brycheiniog were said to lie.[[cite:bm-tj-battle]]",
   "After the victory Rhys rewarded his Irish allies with land. One of them, Idio Wyllt, was given the lordship of Llywel, in the west of Brycheiniog, and Jones thought it must have been done with Bleddyn’s consent. Llywel is the parish where, eight hundred years later, the famous Llywel Stone, carved for a Briton of Brycheiniog, would be found by the roadside.[[cite:bm-tj-battle]]",
   "## The Normans at the Gate",
   "Twenty years after the Norman conquest of England, the barons of the border were pressing hard on Wales. Bernard de Neufmarché, a Norman lord with lands in Herefordshire and the west of England, had his eyes on the rich valleys of Brycheiniog: the Llynfi, the Usk and the Honddu, the lake of Llangorse and its fields. He was already pushing into the east of the kingdom, and his name appears on charters giving away churches that had belonged to the royal house of Brycheiniog for centuries.[[cite:bm-tj-bernard]]",
   "In 1093 the blow fell. The Welsh chronicle, as Jones quotes it from the Red Book of Hergest, says simply that in that year Rhys ap Tewdwr, king of Deheubarth, ‘was slain by the Frenchmen who inhabited Brecknockshire’, that is, by the Normans who had settled in Brycheiniog. An old Latin chronicle copied by John Leland says the same. Rhys had come to stand beside his brother-in-law, and the two kings faced the invaders together.[[cite:bm-tj-battle]]",
   "!! bm-gaer",
   "## The Battle on Heol y Cymry",
   "No chronicler wrote down the course of the battle, but the people of Brycheiniog remembered it, and the antiquary Hugh Thomas collected their tradition in the early 1700s. Theophilus Jones walked the ground himself and put the story together. Bleddyn’s stronghold was Caerbannau, the old fortress above the meeting of the Ysgir and the Usk, a place so strong by nature and by art that no enemy could hope to take it from the west. Jones believed the Normans made a feint: they marched away north along a ridge beside the Ysgir, as if they were heading for Mynydd Epynt and the land of Builth.[[cite:bm-tj-battle]]",
   "On the other side of the river the Welsh army shadowed them, moving along the lane that has carried the name Heol y Cymry ever since, hidden from the enemy by higher ground. When Bernard’s men tried to cross the Ysgir through a wood, the Welsh scouts saw them from the hill, and the whole army came pouring down the common between Battle and the river to fall on them. The place where they crossed was remembered as Cwmgwern y gad, the wood of the valley of the battle.[[cite:bm-tj-battle]]",
   "It was a fierce fight, and for a while the Welsh had the advantage. But the Normans held together, and the attackers were driven back. In the retreat, tradition says, Rhys ap Tewdwr was killed near a spring on the common, Ffynnon Pen Rhys. Still the battle did not end. The Normans pressed on to Caerbannau itself and attacked it from the east, where it was weakest. There, Jones writes, Bleddyn was slain ‘while gallantly defending his life, his liberty, and his country’.[[cite:bm-tj-battle]]",
   "‘Thus fell Bleddin ap Maenarch,’ Jones wrote, ‘and with him perished the independence of Brecheiniog as a British state.’[[cite:bm-tj-battle]] The two last kings of the south had fallen in the same battle. The chronicle of the princes mourned that with Rhys fell the kingdom of the Britons, and the Normans began to build their castles across Deheubarth.",
   "Jones was an honest historian, and he noted one thing more. The hamlet of Battle did not take its name from the fight. Its chapel belonged to the priory of St John in Brecon, which was a cell of Battle Abbey in Sussex, and the name came from there. But the well and the lane, he said, were ‘perfectly correct’: Ffynnon Pen Rhys and Heol y Cymry kept the memory of the day.[[cite:bm-tj-battle]]",
   "## Brecon Rises on the Ruins",
   "Bernard did not keep Bleddyn’s fortress. He had Caerbannau pulled down, followed the Usk three miles downstream, and built a new castle on a rise above the place where the Honddu meets the Usk. Whatever stone was worth carrying from the old site went into his walls and the houses of his followers. Around that castle grew the town of Brecon.[[cite:bm-tj-bernard]]",
   "!! bm-castle",
   "Then he shared out the kingdom like a cake. His knights were given the best manors of Brycheiniog: Slwch and Abercynrig, Crickhowell, Tregunter, Scethrog, Llanhamlach, Pontwilym, Hay, Aberysgir and many more. Bernard kept the lordship of the whole for himself. Many of these Norman families, Jones noticed, took Welsh names in time and became part of the country they had taken.[[cite:bm-tj-bernard]]",
   "Bernard also founded a priory of Benedictine monks, dedicated to St John the Evangelist, just outside his castle walls. Among the gifts he gave it were the churches of Talgarth and Llangorse, the two great holy places of Brychan’s royal house. The priory church is Brecon Cathedral today.[[cite:bm-tj-bernard]]",
   "!! bm-cathedral",
   "## The Sons Who Would Not Give In",
   "Bleddyn left sons, and Brycheiniog did not accept its new master quietly. Some manuscripts, Jones says, tell that Gwrgan, the eldest son, tried to win back his father’s kingdom. Bernard dared not let him go. Gwrgan was kept in Brecon almost as a prisoner of state, and was never allowed to ride out without two Norman knights beside him; but he was given the lands of Blaenllyfni, Aberllyfni and part of Llanfihangel Tal-y-llyn to live on. Cradoc, the second son, had lands in the hill country, and Drymbenog, Bleddyn’s brother, kept what was left of Cantref Selyf after the Norman knights had taken their share.[[cite:bm-tj-sons]]",
   "The country rose. In 1094, the year after the battle, the men of Brycheiniog joined the men of Gwent and Gower in a great rising against the invaders. Jones tells how they beat the Normans in several fights and drove them out of the open country. When the Normans came back with a great army from England, the Welsh met them at Celli Carnant and beat them; and when they tried to rally, the Welsh drew them on into the hills and fell on them again at Gelligaer. For a time, Jones writes, the Normans were safe nowhere but behind the stone walls of their castles.[[cite:bm-tj-sons]]",
   "It was one of the great Welsh victories of the age. The same years saw the men of Gwynedd and Powys drive the Normans out of much of the north, and the chronicles of Wales tell how the Britons threw off the rule of the French across the land. Brycheiniog, the youngest of the conquests, was among the first to rise, and the sons of its last king were at the heart of it.",
   "Bleddyn’s family paid for that courage. In 1098, in one of the raids that the Normans made out from Brecon Castle, Cadwgan, a son of Bleddyn, was killed by Bernard’s men.[[cite:bm-tj-sons]] The kingdom was not won back. But the Cymry of Brycheiniog never forgot whose land it had been, and for three hundred years more they would rise again and again against the lords of Brecon.",
   "## The Blood That Lived On",
   "Bleddyn’s line did not die. Gwrgan’s descendants, Jones wrote, included the Wogans of Pembrokeshire and several families of Brecknockshire, and the Welsh family of Aberllyfni near Glasbury lived on Gwrgan’s land for generations. In 1805 the Jones family of Fonmon in Glamorgan still bore the arms of their ancestor Bleddyn ap Maenarch: on black, a chevron between three silver spear-heads, their points stained with blood.[[cite:bm-tj-sons]]",
   "Two hundred years after the battle, a descendant of Bleddyn named Rhys ap Hywel was still a lord in Brycheiniog. He lost his lands in the troubles of 1322, and four years later helped to take King Edward II prisoner in Glamorgan. The blood of Brychan and of Maenarch was still in the land.",
   "Jones also recorded that Bleddyn was buried at Ystrad Fflur, Strata Florida, the abbey of the princes of Deheubarth in Ceredigion, linked with his brother-in-law Rhys ap Tewdwr. The abbey that stands in ruins there today was founded later, and was endowed in the 1160s by Rhys ap Gruffudd, Rhys ap Tewdwr’s grandson, but the old Brecknock tradition placed the last king of Brycheiniog among the princes of the south, and that is where his memory belongs.[[cite:bm-tj-battle]]",
   "!! bm-strata",
   "## Walking Bleddyn’s Country",
   "You can still walk Bleddyn’s country. Y Gaer, the old fort above the Usk at Aberysgir, stands on private farmland a few miles west of Brecon, its Roman walls still rising beside the fields; Jones believed the old stronghold of Caerbannau had stood at or near this place. Heol y Cymry still climbs out of Brecon towards Battle. Brecon Castle and the cathedral, once Bernard’s priory, stand at the heart of the town that grew from the conquest. A few miles east, the crannog of the kings of Brycheiniog still sits on the waters of Llangorse lake.",
   "Even the town’s own Welsh name keeps the story. Aberhonddu means the mouth of the Honddu, the very spot where Bernard chose to build after he had pulled down Caerbannau. Every road sign that reads Aberhonddu points to the place where the last king’s country passed into the hands of strangers, and where the Cymry of Brycheiniog went on living, speaking their own language and keeping their own names, for nine hundred years after.",
   "Most of all, the name lives on. The kingdom of Brycheiniog became the lordship of Brecon and then the county of Brecknock, but the old name never went away. Today the mountains are Bannau Brycheiniog, the Beacons of Brycheiniog, and the county society that keeps the history of the land calls its journal Brycheiniog. Every time the name is spoken, it carries the memory of Brychan, of Maenarch, and of Bleddyn, the last king, who fell defending his life, his liberty and his country.",
  ],
  pCy=[
   "Ychydig i’r gogledd o Aberhonddu, mae lôn gul yn dringo allan o’r dref tua phentrefan Battle. Ers dros ddau gan mlynedd mae pobl Brycheiniog wedi’i galw’n Heol y Cymry. Wrth ei hymyl, ar y comin, roedd ffynnon gynt o’r enw Ffynnon Pen Rhys. Mae’r ddau enw, fel y cofnododd hanesydd y sir Theophilus Jones yn 1805, yn cofio’r dydd yr aeth brenin olaf Brycheiniog allan i ymladd dros ei wlad, ac na ddaeth adref.[[cite:bm-tj-battle]]",
   "Bleddyn ap Maenarch oedd ei enw. Rheolai deyrnas Gymreig a safasai ers dyddiau Brychan yn y bumed ganrif, ac ef oedd yr olaf o’i brenhinoedd. Yn 1093, ochr yn ochr â’i frawd-yng-nghyfraith Rhys ap Tewdwr, brenin Deheubarth, ymladdodd yn erbyn y barwn Normanaidd Bernard de Neufmarché dros dir ei dadau. Dyma ei hanes, o hen hanes y sir a chroniclau Cymru.",
   "|| Teyrnas | Brycheiniog, gwlad Brychan, rhwng Gwy, Wysg a’r Mynydd Du",
   "|| Tad | Maenarch, a unodd Frycheiniog a Chantref Selyf (cofnodwyd)[[cite:bm-tj-maenarch]]",
   "|| Gwraig | Elinor, chwaer Rhys ap Tewdwr, brenin Deheubarth (cofnodwyd)[[cite:bm-tj-battle]]",
   "|| Cadarnle | Caerbannau, wrth Ysgir ac Wysg (cofnodwyd)[[cite:bm-tj-battle]]",
   "|| Syrthiodd | 1093, ger Aberhonddu, yn erbyn Bernard de Neufmarché (cronicl cynnar)[[cite:bm-tj-battle]]",
   "|| Arfau | Du, cwpl rhwng tri phen gwaywffon arian, a’u blaenau’n waedlyd (cofnodwyd)[[cite:bm-tj-sons]]",
   "## Tŷ Brychan",
   "Mae Brycheiniog yn cymryd ei henw oddi wrth Brychan, brenin y bumed ganrif y daeth ei feibion a’i ferched niferus yn seintiau ar draws Cymru, Cernyw a Llydaw. Wedi ei farw, felly y darllenodd Theophilus Jones yn yr hen achau, rhannwyd ei deyrnas rhwng dau o’i feibion. Cadwodd un rhan yr enw Brycheiniog. Galwyd y llall, yn y gogledd-orllewin ar hyd Wysg a Gwy, yn Gantref Selyf. Galwai rheolwyr y ddwy eu hunain yn frenhinoedd, a safai eu hynys frenhinol yn Llyn Syfaddan, lle gellir gweld crannog brenhinoedd Brycheiniog ger y lan ogleddol hyd heddiw.[[cite:bm-tj-maenarch]]",
   "Teyrnas fach oedd hi, ond nid prae hawdd erioed. Yn 916, medd y cronicl Saesneg, anfonodd Æthelflæd, Arglwyddes y Mersiaid, fyddin i Gymru a dorrodd i mewn i’r ynys frenhinol yn Llan-gors a dwyn ymaith wraig y brenin gyda thri ar ddeg ar hugain eraill. Goroesodd Brycheiniog hyd yn oed hynny. Aeth ei brenhinoedd ymlaen i reoli am bron ddau gan mlynedd arall, rhwng teyrnasoedd mawr Deheubarth i’r gorllewin a Gwent a Morgannwg i’r de, gan gadw eu llinach eu hunain a’u tir eu hunain tra codai a chwympai teyrnasoedd mwy o’u cwmpas.",
   "Am chwe chan mlynedd arhosodd y ddau hanner ar wahân. Yna, yn yr unfed ganrif ar ddeg, daeth Maenarch ap Dryffin i reoli Brycheiniog. Disgrifia Jones ef fel brenin heddychlon a gadwodd allan o ryfeloedd ei gymdogion a threulio’i nerth yn gwella’r tir a etifeddodd. Priododd Elinor, unig ferch ac aeres Einion ap Selyf, arglwydd Cantref Selyf, a oedd hithau, medd Jones, yn unfed ar bymtheg o ddisgynyddion Brychan. Trwy’r briodas honno, wedi bwlch o bron chwe chan mlynedd, unwyd holl hen deyrnas Brychan eto dan un dyn.[[cite:bm-tj-maenarch]]",
   "I’r deyrnas unedig hon y ganed Bleddyn, a’r deyrnas hon a etifeddodd gan ei dad. Trwy ei fam cariai waed Brychan; trwy ei dad waed brenhinoedd Brycheiniog. Nid oedd gan yr un tŷ yng Nghymru linach hwy.",
   "## Brawd i Frenin Deheubarth",
   "Yn fuan wedi marw ei dad, priododd Bleddyn Elinor, merch Tewdwr Mawr a chwaer Rhys ap Tewdwr, a ddewiswyd yn frenin Deheubarth. Priodas ddoeth oedd hi, a chlymodd deyrnas fach Brycheiniog wrth y grym mwyaf yn y de. Geilw Jones Rhys yn dywysog galluog, dewr a bywiog.[[cite:bm-tj-battle]]",
   "Ymladdodd y ddau frawd-yng-nghyfraith ochr yn ochr. Pan yrrwyd Rhys o’i deyrnas gan wrthwynebwyr ac yntau’n mynd i Iwerddon, daeth yn ôl gyda llynges o Wyddelod ac Albanwyr a gorymdeithio i’r tir o arfordir Ceredigion. Ymunodd Bleddyn ag ef, medd Jones, gyda’r holl lu y gallai ei godi. Cyfarfuant â’u gelynion yn Llechryd ac ennill buddugoliaeth fawr yno, yn 1088. Gosododd Jones y frwydr ar lan Gwy ym mhlwyf Diserth, yn Sir Faesyfed, a chofnododd hen bennill Cymraeg am dri bedd ger Cwmdeuddwr lle dywedid bod tri phennaeth o Frycheiniog yn gorwedd.[[cite:bm-tj-battle]]",
   "Wedi’r fuddugoliaeth gwobrwyodd Rhys ei gynghreiriaid Gwyddelig â thir. Rhoddwyd arglwyddiaeth Llywel, yng ngorllewin Brycheiniog, i un ohonynt, Idio Wyllt, a thybiai Jones fod hynny wedi’i wneud gyda chaniatâd Bleddyn. Llywel yw’r plwyf lle, wyth gan mlynedd yn ddiweddarach, y câi Carreg Llywel enwog, a naddwyd i Frython o Frycheiniog, ei darganfod ar fin y ffordd.[[cite:bm-tj-battle]]",
   "## Y Normaniaid wrth y Porth",
   "Ugain mlynedd wedi’r goncwest Normanaidd ar Loegr, roedd barwniaid y ffin yn pwyso’n drwm ar Gymru. Roedd Bernard de Neufmarché, arglwydd Normanaidd â thiroedd yn Swydd Henffordd a gorllewin Lloegr, wedi rhoi ei lygad ar ddyffrynnoedd cyfoethog Brycheiniog: Llynfi, Wysg a Honddu, Llyn Syfaddan a’i gaeau. Roedd eisoes yn gwthio i ddwyrain y deyrnas, ac mae ei enw ar siarteri yn rhoi ymaith eglwysi a berthynasai i dŷ brenhinol Brycheiniog ers canrifoedd.[[cite:bm-tj-bernard]]",
   "Yn 1093 disgynnodd yr ergyd. Dywed y cronicl Cymraeg, fel y dyfynna Jones ef o Lyfr Coch Hergest, mai ‘pan las Rhys ap Tewdwr Brenhin Deheubarth gan y Ffrancod a oedd yn preswylio Brecheiniog’, sef gan y Normaniaid a ymsefydlodd ym Mrycheiniog. Dywed hen gronicl Lladin a gopïwyd gan John Leland yr un peth. Roedd Rhys wedi dod i sefyll wrth ochr ei frawd-yng-nghyfraith, a wynebodd y ddau frenin y goresgynwyr gyda’i gilydd.[[cite:bm-tj-battle]]",
   "!! bm-gaer",
   "## Y Frwydr ar Heol y Cymry",
   "Ni chofnododd yr un croniclydd hynt y frwydr, ond cofiai pobl Brycheiniog hi, a chasglodd yr hynafiaethydd Hugh Thomas eu traddodiad yn nechrau’r ddeunawfed ganrif. Cerddodd Theophilus Jones y tir ei hun a rhoi’r hanes at ei gilydd. Cadarnle Bleddyn oedd Caerbannau, yr hen gaer uwchben cymer Ysgir ac Wysg, lle mor gryf o ran natur a chrefft na allai’r un gelyn obeithio ei chipio o’r gorllewin. Credai Jones i’r Normaniaid wneud ffug-symudiad: gorymdeithio i ffwrdd tua’r gogledd ar hyd crib wrth Ysgir, fel petaent yn anelu am Fynydd Epynt a gwlad Buellt.[[cite:bm-tj-battle]]",
   "Ar ochr arall yr afon dilynodd byddin y Cymry hwy, gan symud ar hyd y lôn sydd wedi cario’r enw Heol y Cymry byth ers hynny, ynghudd rhag y gelyn gan dir uwch. Pan geisiodd gwŷr Bernard groesi Ysgir trwy goedwig, gwelodd sgowtiaid y Cymry hwy o’r bryn, a daeth yr holl fyddin yn llifo i lawr y comin rhwng Battle a’r afon i ymosod arnynt. Cofiwyd y man lle croesasant fel Cwmgwern y gad.[[cite:bm-tj-battle]]",
   "Bu’n frwydr ffyrnig, ac am ysbaid roedd y llaw uchaf gan y Cymry. Ond daliodd y Normaniaid at ei gilydd, a gyrrwyd yr ymosodwyr yn ôl. Yn yr enciliad, medd y traddodiad, lladdwyd Rhys ap Tewdwr ger ffynnon ar y comin, Ffynnon Pen Rhys. Eto ni ddaeth y frwydr i ben. Pwysodd y Normaniaid ymlaen at Gaerbannau ei hun a’i tharo o’r dwyrain, lle’r oedd wannaf. Yno, medd Jones, lladdwyd Bleddyn ‘while gallantly defending his life, his liberty, and his country’, wrth amddiffyn yn ddewr ei fywyd, ei ryddid a’i wlad.[[cite:bm-tj-battle]]",
   "‘Felly y syrthiodd Bleddyn ap Maenarch,’ ysgrifennodd Jones, ‘a chydag ef y darfu annibyniaeth Brycheiniog fel gwladwriaeth Frythonig.’[[cite:bm-tj-battle]] Roedd dau frenin olaf y de wedi syrthio yn yr un frwydr. Galarodd brut y tywysogion mai gyda Rhys y syrthiodd teyrnas y Brytaniaid, a dechreuodd y Normaniaid godi eu cestyll ar draws Deheubarth.",
   "Hanesydd gonest oedd Jones, a nododd un peth arall. Nid o’r frwydr y cafodd pentrefan Battle ei enw. Perthynai ei gapel i briordy Sant Ioan yn Aberhonddu, a oedd yn gell i Abaty Battle yn Sussex, ac oddi yno y daeth yr enw. Ond roedd y ffynnon a’r lôn, meddai, yn hollol gywir: cadwai Ffynnon Pen Rhys a Heol y Cymry gof y dydd.[[cite:bm-tj-battle]]",
   "## Aberhonddu’n Codi ar yr Adfeilion",
   "Ni chadwodd Bernard gaer Bleddyn. Tynnodd Gaerbannau i lawr, dilyn Wysg dair milltir i lawr yr afon, a chodi castell newydd ar dir uchel uwchben y fan lle mae Honddu’n cwrdd ag Wysg. Aeth pa garreg bynnag a oedd yn werth ei chario o’r hen safle i’w furiau ac i dai ei ddilynwyr. O gwmpas y castell hwnnw tyfodd tref Aberhonddu.[[cite:bm-tj-bernard]]",
   "!! bm-castle",
   "Yna rhannodd y deyrnas fel teisen. Rhoddwyd maenorau gorau Brycheiniog i’w farchogion: Slwch ac Abercynrig, Crucywel, Tregunter, Sgethrog, Llanhamlach, Pontwilym, y Gelli, Aberysgir a llawer mwy. Cadwodd Bernard arglwyddiaeth y cyfan iddo’i hun. Sylwodd Jones i lawer o’r teuluoedd Normanaidd hyn gymryd enwau Cymraeg ymhen amser a dod yn rhan o’r wlad a gymerasant.[[cite:bm-tj-bernard]]",
   "Sefydlodd Bernard hefyd briordy o fynaich Benedictaidd, wedi’i gysegru i Sant Ioan yr Efengylydd, ychydig y tu allan i furiau ei gastell. Ymhlith y rhoddion a roddodd iddo roedd eglwysi Talgarth a Llan-gors, dau fan sanctaidd mawr tŷ brenhinol Brychan. Eglwys y priordy yw Eglwys Gadeiriol Aberhonddu heddiw.[[cite:bm-tj-bernard]]",
   "!! bm-cathedral",
   "## Y Meibion na Ildient",
   "Gadawodd Bleddyn feibion, ac ni dderbyniodd Brycheiniog ei meistr newydd yn dawel. Dywed rhai llawysgrifau, medd Jones, i Wrgan, y mab hynaf, geisio ennill teyrnas ei dad yn ôl. Ni feiddiai Bernard ei ollwng yn rhydd. Cadwyd Gwrgan yn Aberhonddu bron fel carcharor gwladol, ac ni chai byth farchogaeth allan heb ddau farchog Normanaidd wrth ei ochr; ond rhoddwyd iddo diroedd Blaenllyfni, Aberllyfni a rhan o Lanfihangel Tal-y-llyn i fyw arnynt. Roedd gan Gradog, yr ail fab, diroedd yn y fro fynyddig, a chadwodd Drymbenog, brawd Bleddyn, yr hyn a adawyd o Gantref Selyf wedi i’r marchogion Normanaidd gymryd eu cyfran.[[cite:bm-tj-sons]]",
   "Cododd y wlad. Yn 1094, y flwyddyn wedi’r frwydr, ymunodd gwŷr Brycheiniog â gwŷr Gwent a Gŵyr mewn gwrthryfel mawr yn erbyn y goresgynwyr. Adrodda Jones sut y curasant y Normaniaid mewn sawl ysgarmes a’u gyrru o’r wlad agored. Pan ddaeth y Normaniaid yn ôl gyda byddin fawr o Loegr, cyfarfu’r Cymry â hwy yng Nghelli Carnant a’u curo; a phan geisiasant ailymgynnull, denodd y Cymry hwy i’r bryniau a’u taro eto yng Ngelligaer. Am gyfnod, medd Jones, nid oedd y Normaniaid yn ddiogel yn unman ond y tu ôl i furiau cerrig eu cestyll.[[cite:bm-tj-sons]]",
   "Roedd yn un o fuddugoliaethau mawr y Cymry yn yr oes honno. Yn yr un blynyddoedd gyrrodd gwŷr Gwynedd a Phowys y Normaniaid o lawer o’r gogledd, ac adrodda croniclau Cymru sut y bwriodd y Brytaniaid ymaith lywodraeth y Ffrancod ar draws y wlad. Roedd Brycheiniog, yr ieuengaf o’r concwestau, ymhlith y cyntaf i godi, a meibion ei brenin olaf yng nghanol y cyfan.",
   "Talodd teulu Bleddyn am y dewrder hwnnw. Yn 1098, yn un o’r cyrchoedd a wnâi’r Normaniaid allan o Gastell Aberhonddu, lladdwyd Cadwgan, un o feibion Bleddyn, gan wŷr Bernard.[[cite:bm-tj-sons]] Ni enillwyd y deyrnas yn ôl. Ond nid anghofiodd Cymry Brycheiniog erioed eiddo pwy oedd y tir, ac am dri chan mlynedd arall codent dro ar ôl tro yn erbyn arglwyddi Aberhonddu.",
   "## Y Gwaed a Fu Fyw",
   "Ni ddarfu llinach Bleddyn. Ymhlith disgynyddion Gwrgan, medd Jones, roedd y Wogans o Sir Benfro a sawl teulu ym Mrycheiniog, a bu’r teulu Cymreig yn Aberllyfni ger y Clas-ar-Wy fyw ar dir Gwrgan am genedlaethau. Yn 1805 roedd teulu Jones o Ffwl-y-mwn ym Morgannwg yn dal i ddwyn arfau eu cyndad Bleddyn ap Maenarch: ar ddu, cwpl rhwng tri phen gwaywffon arian, a’u blaenau’n waedlyd.[[cite:bm-tj-sons]]",
   "Dau gan mlynedd wedi’r frwydr, roedd un o ddisgynyddion Bleddyn o’r enw Rhys ap Hywel yn dal yn arglwydd ym Mrycheiniog. Collodd ei diroedd yn helyntion 1322, a phedair blynedd yn ddiweddarach helpodd i ddal y Brenin Edward II ym Morgannwg. Roedd gwaed Brychan a Maenarch yn dal yn y tir.",
   "Cofnododd Jones hefyd i Bleddyn gael ei gladdu yn Ystrad Fflur, abaty tywysogion Deheubarth yng Ngheredigion, a gysylltir â’i frawd-yng-nghyfraith Rhys ap Tewdwr. Sefydlwyd yr abaty sy’n adfail yno heddiw yn ddiweddarach, a’i waddoli yn y 1160au gan Rys ap Gruffudd, ŵyr Rhys ap Tewdwr, ond gosodai hen draddodiad Brycheiniog frenin olaf Brycheiniog ymhlith tywysogion y de, a dyna lle mae ei gof yn perthyn.[[cite:bm-tj-battle]]",
   "!! bm-strata",
   "## Cerdded Gwlad Bleddyn",
   "Gallwch gerdded gwlad Bleddyn o hyd. Saif Y Gaer, yr hen gaer uwchben Wysg yn Aberysgir, ar dir fferm preifat ychydig filltiroedd i’r gorllewin o Aberhonddu, a’i muriau Rhufeinig yn dal i godi wrth ymyl y caeau; credai Jones fod hen gadarnle Caerbannau wedi sefyll yn y fan hon neu gerllaw. Mae Heol y Cymry yn dal i ddringo allan o Aberhonddu tua Battle. Saif Castell Aberhonddu a’r eglwys gadeiriol, gynt priordy Bernard, yng nghanol y dref a dyfodd o’r goncwest. Ychydig filltiroedd i’r dwyrain, mae crannog brenhinoedd Brycheiniog yn dal ar ddyfroedd Llyn Syfaddan.",
   "Mae hyd yn oed enw Cymraeg y dref yn cadw’r hanes. Ystyr Aberhonddu yw aber afon Honddu, yr union fan lle dewisodd Bernard godi wedi iddo dynnu Caerbannau i lawr. Mae pob arwydd ffordd sy’n dweud Aberhonddu yn pwyntio at y lle yr aeth gwlad y brenin olaf i ddwylo dieithriaid, a lle’r aeth Cymry Brycheiniog ymlaen i fyw, i siarad eu hiaith eu hunain ac i gadw eu henwau eu hunain, am naw can mlynedd wedyn.",
   "Yn fwy na dim, mae’r enw’n fyw. Daeth teyrnas Brycheiniog yn arglwyddiaeth Aberhonddu ac yna’n sir Frycheiniog, ond ni aeth yr hen enw ymaith erioed. Heddiw Bannau Brycheiniog yw’r mynyddoedd, a geilw cymdeithas y sir sy’n cadw hanes y tir ei chylchgrawn yn Brycheiniog. Bob tro y llefarir yr enw, mae’n cario cof Brychan, Maenarch a Bleddyn, y brenin olaf, a syrthiodd yn amddiffyn ei fywyd, ei ryddid a’i wlad.",
  ],
)

_TJ_EN = "Theophilus Jones, A History of the County of Brecknock (1805–09; Glanusk edition, Brecknock, 1909), vol. 1"
_TJ_CY = "Theophilus Jones, A History of the County of Brecknock (1805–09; argraffiad Glanusk, Aberhonddu, 1909), cyf. 1"

CITES = {
    "bm-tj-maenarch": _src("Theophilus Jones, 1805", "Theophilus Jones, 1805",
        "The History of the County of Brecknock: Maenarch, and the kingdom made whole",
        _TJ_EN + ", pp. 45–57, Internet Archive", _TJ_CY + ", tt. 45–57, Internet Archive",
        "Brychan’s kingdom shared between two sons (Brycheiniog and the Cwmwd, later Cantref Selyf); Maenarch son of Dryffin, a peaceful ruler who improved his lands, married Elinor daughter and sole heiress of Einion ap Selyf, lord of Cantref Selyf, sixteenth from Brychan, so that the whole county ‘after an interval of near six hundred years, became at length united’.",
        "Rhannu teyrnas Brychan rhwng dau fab; Maenarch ap Dryffin, rheolwr heddychlon, yn priodi Elinor, unig aeres Einion ap Selyf, arglwydd Cantref Selyf, fel yr unwyd y sir gyfan wedi bron chwe chan mlynedd.",
        _TJ),
    "bm-tj-battle": _src("Theophilus Jones, 1805", "Theophilus Jones, 1805",
        "The History of the County of Brecknock: Bleddin ap Maenarch and his fight with Bernard Newmarch",
        _TJ_EN + ", pp. 57–60, Internet Archive", _TJ_CY + ", tt. 57–60, Internet Archive",
        "Bleddin married Elinor, daughter of Tewdwr Mawr and sister of Rhys ap Tewdwr; joined Rhys ‘with all the force he could raise’ at Llechryd (Disserth, Radnorshire), with the verse of the three graves at Abernant y beddau in Cwmytoiddwr; Llywel given to Idio Wyllt; the Red Book chronicle: Rhys slain by the Frenchmen who inhabited Brecknockshire (also Leland’s chronicle); Hugh Thomas’s tradition of the battle near Brecon, Heol y Cymry, Ffynnon Pen Rhys; Caerbannau; the feint along the Escir towards Epynt; Cwmgwern y gad; Bleddin slain ‘while gallantly defending his life, his liberty, and his country’; ‘Thus fell Bleddin ap Maenarch, and with him perished the independence of Brecheiniog as a British state’; Battle chapel named from Battle Abbey; buried at Ystradfflur.",
        "Priododd Bleddyn Elinor, chwaer Rhys ap Tewdwr; Llechryd; Llywel i Idio Wyllt; y cronicl: lladd Rhys gan y Ffrancod a oedd yn preswylio Brycheiniog; traddodiad Hugh Thomas am y frwydr ger Aberhonddu, Heol y Cymry, Ffynnon Pen Rhys; Caerbannau; Cwmgwern y gad; lladd Bleddyn wrth amddiffyn ei fywyd, ei ryddid a’i wlad; claddu yn Ystrad Fflur.",
        _TJ),
    "bm-tj-bernard": _src("Theophilus Jones, 1805", "Theophilus Jones, 1805",
        "The History of the County of Brecknock: Bernard Newmarch, Brecknock Castle and the manors",
        _TJ_EN + ", pp. 60–62, Internet Archive", _TJ_CY + ", tt. 60–62, Internet Archive",
        "Bernard Newmarch with the barons in 1088; Caerbannau razed; a new castle built three miles down the Usk; manors given to his knights (Slwch and Abercynrig, Crickhowell, Tregunter, Scethrog, Llanhamlach, Pontwylym, Hay, Aberescir and others); the Benedictine priory of St John outside the castle, with the churches of Talgarth and Llangorse.",
        "Bernard gyda’r barwniaid yn 1088; dymchwel Caerbannau; castell newydd dair milltir i lawr Wysg; maenorau i’w farchogion; priordy Sant Ioan y tu allan i’r castell, gydag eglwysi Talgarth a Llan-gors.",
        _TJ),
    "bm-tj-sons": _src("Theophilus Jones, 1805", "Theophilus Jones, 1805",
        "The History of the County of Brecknock: Gwrgan, the rising of 1094 and Bleddin’s descendants",
        _TJ_EN + ", pp. 62–66, Internet Archive", _TJ_CY + ", tt. 62–66, Internet Archive",
        "Gwrgan, eldest son of Bleddin, watched by two Norman knights, given Blaenllyfni, Aberllyfni and part of Llanvihangel tal y llyn; Cradoc lands in the hills; Drymbenog kept part of Cantref Selyf; the rising of 1094 with Gwent and Gower, the victories at Celli Carnawc and Gelligaer; Cadwgan son of Bleddin slain in 1098; Gwrgan’s descendants the Wogans and others; Jones of Fonmon bearing the arms of Bleddin ap Maenarch, sable a chevron between three spears’ heads argent, their points imbrued with blood proper.",
        "Gwrgan dan wyliadwriaeth dau farchog, gyda Blaenllyfni, Aberllyfni a rhan o Lanfihangel Tal-y-llyn; Cradog yn y bryniau; Drymbenog yng Nghantref Selyf; gwrthryfel 1094 a buddugoliaethau Celli Carnant a Gelligaer; lladd Cadwgan ap Bleddyn yn 1098; disgynyddion; arfau Bleddyn ap Maenarch.",
        _TJ),
}

WIRE = {
 "bleddyn-ap-maenarch": dict(cy_slug="bleddyn-ap-maenarch", picture="c:Brecon Castle (geograph 4250259).jpg",
   related=["llywel-stone", "epynt", "radnorshire-cymraeg"], subjects=["kings", "war"], dwb=[],
   refs=[
   (_B, "Theophilus Jones", "A History of the County of Brecknock", "1805–09; Glanusk edition, 1909, volume 1 (Internet Archive)",
    "The great history of the county, with the story of Maenarch, Bleddyn and the coming of the Normans.",
    "Hanes mawr y sir, gyda hanes Maenarch, Bleddyn a dyfodiad y Normaniaid.",
    _TJ),
   (_W, "Brycheiniog", "The journal of the Brecknock Society", "Brycheiniog, from 1955 (Welsh Journals Online)",
    "The county society’s journal, named after the old kingdom.",
    "Cylchgrawn cymdeithas y sir, a enwyd ar ôl yr hen deyrnas.",
    "https://journals.library.wales/browse/1380216"),
 ]),
}
