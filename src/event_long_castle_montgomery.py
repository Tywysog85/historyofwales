"""The Treaty of Montgomery at ten minutes, part of the Montgomery Castle set (Ifan, 23 November 2026): every big castle
gets a ten-minute main page and more pages on its sieges, builders and people. See src/event_long.py for the format.

event-treaty-of-montgomery.html: the peace of 25 and 29 September 1267, by which Henry III recognised Llywelyn ap
Gruffudd as Prince of Wales at Rhyd Chwima, the ford of Montgomery. It replaces the short write-up that was in
src/event_long_medieval.py and the extra lines in src/event_more_medieval.py (their CITES stay there). Told chiefly from
J. E. Lloyd's History of Wales, with Brut y Tywysogion, the Dictionary of Welsh Biography and Cadw. The other mg- sources
are in src/place_long_castle_montgomery.py. House rules (EDITORIAL.md): Llywelyn and his brother Dafydd told proudly;
Lloyd's hard words about Dafydd and his doubts about Llywelyn's foresight are left out."""
from refs2 import LLOYD, JBS, LITTERE, TURVEY
from event_long_glyndwr import fig
from person_long_common import src

LONG, CITES = {}, {}

_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_LLOYD_URL = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"


def _ll(key, pages, en, cy):
    CITES[key] = src("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales",
                     f"A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, {pages}",
                     "John Edward Lloyd (London: Longmans, Green, 1911); Internet Archive",
                     "John Edward Lloyd (Llundain: Longmans, Green, 1911); Internet Archive", en, cy, url=_LLOYD_URL)


_ll("mg-lloyd-pipton", "pp. 736–738, with notes 98–109",
    "Gilbert of Gloucester passed over to the marcher party, on 28 May 1265 Edward escaped from captivity at Hereford, and "
    "the odds were all against Earl Simon and his ‘puppet king’, the captive Henry III; Simon, cut off from the east, turned to Llywelyn and offered better terms than any yet suggested; the "
    "bargain was struck at Pipton, near Glasbury on the Wye, where on 19 June 1265 the prince of Wales was encamped with a "
    "great company of his vassals, including the two Gruffudds of Powys, Rhys Fychan of Dinefwr and Owain ap Bleddyn of "
    "Edeirnion; Simon promised in the king’s name the title of prince of Wales with the suzerainty of the other Welsh "
    "chieftains, the restoration of all lands taken from the first Llywelyn or his son Dafydd, including Montgomery, and "
    "the cession of Painscastle, Hawarden and Whittington, for 30,000 marks in ten yearly instalments; Simon then took "
    "Monmouth, Usk and Newport and ‘let Llywelyn loose upon the plains of Gwent’; the Welsh hill diet had an ‘abundance of "
    "milk and meat’ and ‘meagre supply of bread’; Evesham, 4 August 1265, closed the earl’s career; it was for Llywelyn "
    "‘the safer and surer course to keep to the limits of Wales, and in the next few years the policy of caution was fully "
    "justified’; ten days after Evesham Edward regained Chester; Llywelyn held his position ‘without difficulty, and even "
    "succeeded in breaking new ground’; a safe-conduct was issued on 14 December 1265 for Llywelyn’s messengers to the "
    "cardinal.",
    "Aeth Gilbert o Gaerloyw drosodd at blaid y Mers, ar 28 Mai 1265 dihangodd Edward o’i garchar yn Henffordd, ac roedd "
    "popeth yn erbyn yr Iarll Simon a’i frenin pyped, Harri III y carcharor; wedi’i dorri i ffwrdd o’r dwyrain, troes Simon de Montfort at Lywelyn a chynnig gwell telerau nag a gynigiwyd erioed; "
    "tarwyd y fargen ym Mhipton, ger y Clas-ar-Wy, lle roedd tywysog Cymru ar 19 Mehefin 1265 yn gwersyllu gyda chwmni mawr "
    "o’i ddeiliaid, gan gynnwys dau Ruffudd Powys, Rhys Fychan o Ddinefwr ac Owain ap Bleddyn o Edeirnion; addawodd Simon yn "
    "enw’r brenin y teitl tywysog Cymru gydag arglwyddiaeth ar benaethiaid eraill Cymru, adfer yr holl diroedd a gymerwyd "
    "oddi ar y Llywelyn cyntaf neu ei fab Dafydd, gan gynnwys Trefaldwyn, ac ildio Castell Paen, Penarlâg a "
    "Wittington, am 30,000 o farciau mewn deg rhandal blynyddol; yna cipiodd Simon Drefynwy, Brynbuga a Chasnewydd a "
    "gollwng Llywelyn ar wastadeddau Gwent; roedd digon o laeth a chig ym mwyd gwŷr y bryniau, a phrin o fara; caeodd "
    "Evesham, 4 Awst 1265, yrfa’r iarll; i Lywelyn y ffordd ddiogelaf oedd cadw o fewn terfynau Cymru, a chyfiawnhawyd y "
    "polisi gofalus yn llawn yn y blynyddoedd nesaf; ddeng niwrnod wedi Evesham adenillodd Edward Gaer; daliodd Llywelyn "
    "ei dir heb drafferth, a hyd yn oed torri tir newydd; rhoddwyd trwydded ddiogel ar 14 Rhagfyr 1265 i negeswyr Llywelyn "
    "at y cardinal.")
_ll("mg-lloyd-1267d", "pp. 739–742, with notes 111–124",
    "After the victory over the Montfort party the royalists were divided, Roger Mortimer holding out against any "
    "compromise and the Earl of Gloucester working to save his former friends; these differences aided Llywelyn in "
    "keeping his ground and were another reason for agreeing to his demands; by Brut y Tywysogion Llywelyn and Earl "
    "Gilbert were allies at the start of 1267; Henry was at Shrewsbury by 28 August and deep in the Welsh negotiations by "
    "6 September; the peace itself names the 25th as the day it was accepted by Henry and Edward and the Welsh envoys "
    "Einion ap Caradog and Dafydd ab Einion; the Brut’s date, the feast of Pope Calixtus (14 October), perhaps comes from a "
    "confusion of two Latin dates; ‘In the extent of its concessions it did not fall far short of the Treaty of Pipton, so "
    "that almost as much was obtained from the restored king of a united England as had been wrung from the leader of a "
    "discredited party tottering to its fall’; Maredudd ap Rhys was allowed to stay a direct vassal of the king; Gruffudd "
    "ap Gwenwynwyn was to keep the land he held as the king’s ally but give up later conquests; Llywelyn kept Elfael and, "
    "it seems, Mold; Kerry and Cydewain had come to him about 1262; Builth ‘was essential to the maintenance of the "
    "prince’s position in Mid Wales’; Llywelyn was to provide for Dafydd either with what he had in 1263 or a larger grant "
    "approved by the two Gruffudds of Powys, Hywel ap Madog, Owain ap Bleddyn and Tudur ab Ednyfed; Dafydd was settled on "
    "land of his own in 1269 through the bishops of Bangor and St Asaph, and was with his brother at the siege of "
    "Caerphilly in November 1271.",
    "Wedi’r fuddugoliaeth dros blaid Montfort roedd y brenhinwyr yn rhanedig, Roger Mortimer yn gwrthod pob cyfaddawd ac "
    "Iarll Caerloyw’n gweithio i achub ei hen gyfeillion; helpodd y rhwygiadau hyn Lywelyn i ddal ei dir ac roeddent yn "
    "rheswm arall dros dderbyn ei ofynion; yn ôl Brut y Tywysogion roedd Llywelyn a’r Iarll Gilbert yn gynghreiriaid ar "
    "ddechrau 1267; roedd Harri yn Amwythig erbyn 28 Awst ac yn ddwfn yn y trafodaethau Cymreig erbyn 6 Medi; mae’r "
    "cytundeb ei hun yn enwi’r 25ain fel y dydd y’i derbyniwyd gan Harri ac Edward a chenhadon Cymru, Einion ap Caradog a "
    "Dafydd ab Einion; efallai fod dyddiad y Brut, gŵyl y Pab Calixtus (14 Hydref), yn deillio o gymysgu dau ddyddiad "
    "Lladin; ni syrthiai ei gonsesiynau ymhell yn brin o rai Cytundeb Pipton, fel y cafwyd bron cymaint gan frenin "
    "adferedig Lloegr unedig ag a wasgwyd gan arweinydd plaid ar fin syrthio; caniatawyd i Faredudd ap Rhys aros yn "
    "ddeiliad uniongyrchol i’r brenin; roedd Gruffudd ap Gwenwynwyn i gadw’r tir a ddaliai fel cynghreiriad y brenin ond "
    "ildio concwestau diweddarach; cadwodd Llywelyn Elfael ac, mae’n debyg, yr Wyddgrug; daethai Ceri a Chedewain iddo tua "
    "1262; roedd Buellt yn hanfodol i safle’r tywysog yng nghanolbarth Cymru; roedd Llywelyn i ddarparu i Ddafydd naill ai "
    "yr hyn oedd ganddo yn 1263 neu rodd fwy a gymeradwyid gan ddau Ruffudd Powys, Hywel ap Madog, Owain ap Bleddyn a "
    "Thudur ab Ednyfed; rhoddwyd tir ei hun i Ddafydd yn 1269 drwy esgobion Bangor a Llanelwy, a bu gyda’i frawd yng "
    "ngwarchae Caerffili ym mis Tachwedd 1271.")

LONG["Treaty of Montgomery"] = dict(
    top="treaty",
    figs={
        "treaty": fig("Cytundeb Trefaldwyn, 25 Medi 1267.jpg", "Royal chancery clerk", _PD,
                      "The earliest surviving copy of the Treaty of Montgomery, in the National Archives.",
                      "Y copi cynharaf sydd ar glawr o Gytundeb Trefaldwyn, yn yr Archifau Gwladol.", 4045, 4961),
        "ford": fig("Rhyd Chwima 677427.jpg", "John Davies", _SA2,
                    "Rhyd Chwima, the old ford on the Severn near Montgomery.",
                    "Rhyd Chwima, yr hen ryd ar afon Hafren ger Trefaldwyn.", 640, 480),
    },
    refs=[LLOYD, JBS, LITTERE, TURVEY],
    en=[
        "On 29 September 1267, at Rhyd Chwima, the ford of the Severn below Montgomery, Llywelyn ap Gruffudd did homage to Henry III, and the king of England recognised him as Prince of Wales. J. E. Lloyd called the Treaty of Montgomery ‘a remarkable triumph for Llywelyn, in the completeness with which it recognised his claims’. Since the coming of the Normans, he wrote, ‘no Welsh prince had attained to such a height of authority and landed influence’.[[cite:g07-lloyd-montgomery,mg-lloyd-1267b]]",
        "|| When | Agreed 25 September 1267; homage at the ford 29 September[[cite:g05-lloyd-1267,mg-lloyd-1267b]]",
        "|| Where | Shrewsbury, and Rhyd Chwima, the ford of Montgomery[[cite:g05-lloyd-1267]]",
        "|| Who | Llywelyn ap Gruffudd, Prince of Wales; Henry III; the papal legate Ottobon[[cite:g05-lloyd-1267]]",
        "|| Won | The title Prince of Wales for Llywelyn and his heirs, and the homage of the Welsh lords[[cite:mg-lloyd-1267c,mg-brut-1267]]",
        "|| The price | 25,000 marks, paid year by year[[cite:g72-lloyd-montgomery]]",
        "## The ford of Montgomery",
        "Just north of Montgomery the Severn runs shallow, and from the oldest days of the castle men crossed it at Rhydwyman, the ford the first Norman tower at Hen Domen was built to watch.[[cite:mg-powys-hendomen]] The Welsh called the crossing Rhyd Chwima. It was on the border between the king’s land and the prince’s, and so it became the place where the two met to talk.[[cite:mg-lloyd-1259]]",
        "Lloyd called Rhyd Chwima ‘the ford of Montgomery, which witnessed so many compacts of the kind’. A truce was agreed there on 25 June 1259. On 22 August 1260 the prince’s men, the bishop of Bangor and the abbot of Aberconwy, met the king’s at the ford again and renewed the truce for two years.[[cite:mg-lloyd-1259]] Those two years, Lloyd wrote, were ‘among the quietest in Welsh history’.[[cite:b3g-lloyd-1260]]",
        "!! ford",
        "## Eleven years of war",
        "The peace of 1267 closed what Lloyd called ‘the eleven years’ war’.[[cite:mg-lloyd-1267b]] It began in 1256, when Llywelyn set out to win back all North Wales from the Dyfi to the Dee. The last of that year’s conquests was Gwerthrynion, taken from Roger Mortimer.[[cite:g05-lloyd-1256,g02-dwb-llywelyn2]]",
        "In 1257 Henry III came into Wales himself. He got no further than Degannwy, waited there in vain for help from Ireland, and went back to Chester, with Llywelyn hanging on the skirts of his army. It was the last time Henry invaded Wales.[[cite:g05-lloyd-1256]]",
        "In 1258, at a gathering of the great men of all Wales, the lesser princes did homage to Llywelyn, and he began to call himself Prince of Wales. The oldest use of the title that Lloyd could date is in a pact made on 18 March 1258 with the national party of Scotland, who promised to make no separate peace with England.[[cite:g05-lloyd-1256]] The Dictionary of Welsh Biography calls the new title ‘a tour de force of great constitutional significance’.[[cite:g07-dwb-llywg]]",
        "The years that followed were years of victory. In 1260 Llywelyn took Builth, and its castle was razed to the foundations. At the end of 1262 the men of Maelienydd took Mortimer’s new castle at Cefnllys, and Llywelyn went on to take Bleddfa, Knucklas, Knighton, Norton and Presteigne, and the whole lordship of Brycheiniog. In August 1263 he stormed Diserth. On 12 December 1263 Gruffudd ap Gwenwynwyn of Powys, the last Welsh prince who held out against him, came to him and did homage.[[cite:g05-lloyd-1260]]",
        "Montgomery was always in the fight. Before Easter 1263 John Lestrange, bailiff of the castle, made a night raid on Ceri and Cydewain. The Welsh went after him, and the Brut says that more than twelve hundred of the English fell, in the fields and in the barn of Aber Miwl.[[cite:mg-brut-1263]] In the summer of 1264 Llywelyn joined Simon de Montfort in a campaign that ended with the lords of the March giving in at Montgomery.[[cite:mg-lloyd-1259]]",
        "## Pipton, 1265",
        "England was now at war with itself. In 1264 Simon de Montfort beat the king at Lewes, and from then on Henry III was his captive.[[cite:g05-lloyd-1260,mg-lloyd-pipton]] By the summer of 1265 the Earl of Gloucester had gone over to the lords of the March, Edward had escaped, and the odds were all against Simon. He turned to Llywelyn, offering better terms than anyone in England had offered before.[[cite:mg-lloyd-pipton]]",
        "They met at Pipton, near Glasbury on the Wye. On 19 June 1265 the Prince of Wales was in camp there with a great company of the lords who now owed him homage: the two Gruffudds of Powys, Rhys Fychan of Dinefwr and Owain ap Bleddyn of Edeirnion.[[cite:mg-lloyd-pipton]]",
        "In the king’s name Simon promised everything Llywelyn asked: the title of Prince of Wales, with lordship over the other Welsh princes; the return of every land ever taken from Llywelyn the Great or his son Dafydd, Montgomery among them; and Painscastle, Hawarden and Whittington besides. For this Llywelyn was to pay 30,000 marks in ten yearly instalments.[[cite:mg-lloyd-pipton,g05-lloyd-1260]]",
        "Simon then marched south, took Monmouth, Usk and Newport, and, in Lloyd’s words, ‘let Llywelyn loose upon the plains of Gwent’.[[cite:mg-lloyd-pipton]] When Simon’s army sheltered in the Welsh hills, the knights of the lowlands found the food of the hill people hard to live on: plenty of milk and meat, and very little bread.[[cite:mg-lloyd-pipton]]",
        "## After Evesham",
        "On 4 August 1265 Simon de Montfort was killed at Evesham. Llywelyn had kept to the limits of Wales, and Lloyd judged that for him this was ‘the safer and surer course’, a ‘policy of caution’ that the next few years ‘fully justified’.[[cite:mg-lloyd-pipton]]",
        "Many thought the prince would now have a hard struggle. Instead he held his ground ‘without difficulty, and even succeeded in breaking new ground’.[[cite:mg-lloyd-pipton]] In September 1265 he took the castle of Hawarden and destroyed it, to guard the valley of Mold, and the army sent against him under Hamo Lestrange and Maurice fitz Gerald was scattered in flight.[[cite:b3g-lloyd-1265]]",
        "On 15 May 1266 Roger Mortimer, the most dangerous of the lords of the middle March, tried to take Brycheiniog and was beaten so badly that he barely escaped with his life. Llywelyn, Lloyd wrote, ‘had built up for himself a power which could stand alone’.[[cite:mg-lloyd-1267b,g05-lloyd-1260]]",
        "## The cardinal and the king",
        "Cardinal Ottobon, the pope’s legate, landed in England on 29 October 1265. He hoped that, as an outsider speaking for the highest power in Christendom, he could make peace between ‘the two peoples’. Llywelyn’s messengers were given a safe-conduct to come to him that December.[[cite:mg-lloyd-1267b,mg-lloyd-pipton]]",
        "The king’s side was divided. Roger Mortimer would not hear of any compromise, while the Earl of Gloucester worked to save his old friends. By the Brut’s account, Llywelyn and Earl Gilbert were allies at the start of 1267. Those quarrels, Lloyd wrote, helped Llywelyn to hold his ground and were one more reason to grant what he asked.[[cite:mg-lloyd-1267d]]",
        "## A month at Shrewsbury",
        "In the late summer of 1267 Henry III and the cardinal settled at Shrewsbury. The king was there by 28 August, and by 6 September he was deep in the Welsh talks. On 21 September Ottobon was given the power to make a peace.[[cite:mg-lloyd-1267d,mg-lloyd-1267b]]",
        "After a month of talks, on 25 September 1267, terms were agreed ‘which met the wishes of Llywelyn’.[[cite:mg-lloyd-1267b]] They were accepted that day by Henry, by his son Edward, and by Llywelyn’s two envoys, Einion ap Caradog and Dafydd ab Einion.[[cite:g05-lloyd-1267,mg-lloyd-1267d]]",
        "## Homage at the ford, 29 September 1267",
        "Four days later the king came down to the Severn. At Rhyd Chwima, the ford of Montgomery, the Prince of Wales did homage and swore fealty to him.[[cite:mg-lloyd-1267b]] It was Michaelmas, the feast of St Michael.",
        "Ottobon, ‘greatly rejoicing’ to see the king reconciled with this ‘great and puissant member of the English realm’, issued a document setting out the whole agreement.[[cite:mg-lloyd-1267b]] Years later Archbishop Peckham still spoke of the peace as made at ‘Rhydchwima’.[[cite:mg-lloyd-1267b]]",
        "!! treaty",
        "## What the treaty gave",
        "The first and greatest gain was the title. The crown acknowledged Llywelyn’s right to be called Prince of Wales, and confirmed it to him and to his heirs. With the title came lordship over all the other princes of the Welsh, save only Maredudd ap Rhys, who was allowed to stay the king’s own man.[[cite:mg-lloyd-1267c,mg-lloyd-1267d]]",
        "The land was hardly less important. The four cantrefs of the Middle Country, between the Conwy and the Dee, were given up to him by the crown.[[cite:mg-lloyd-1267c]] Hawarden was to go back to Robert of Montalt, but he was to build no castle there for thirty years.[[cite:b3g-lloyd-1265]]",
        "Llywelyn was to have Whittington, Ceri, Cydewain, Builth, Gwerthrynion and Brycheiniog, and even Maelienydd, if he could show his right to it. Builth, Lloyd wrote, was ‘essential to the maintenance of the prince’s position in Mid Wales’. He kept Elfael too, and it seems Mold.[[cite:g05-lloyd-1267,mg-lloyd-1267d]] Gruffudd ap Gwenwynwyn kept the land he had held as the king’s ally.[[cite:mg-lloyd-1267c]]",
        "## The price",
        "Llywelyn was to pay ‘the substantial sum of 25,000 marks’, 5,000 less than he had promised at Pipton, in yearly instalments until the whole was paid.[[cite:g72-lloyd-montgomery]] Lloyd thought the treaty ‘did not fall far short of the Treaty of Pipton’. Almost as much was won from the restored king of a united England as had been won from a party on the edge of ruin.[[cite:mg-lloyd-1267d]]",
        "The prince was also to provide for his brother Dafydd, either with the lands Dafydd had held in 1263 or with a larger grant approved by five great men of Wales: the two Gruffudds of Powys, Hywel ap Madog, Owain ap Bleddyn and Tudur ab Ednyfed.[[cite:mg-lloyd-1267d,g05-lloyd-1267]] In 1269 Dafydd was settled on land of his own, through the bishops of Bangor and St Asaph, and in November 1271 he stood beside his brother at the siege of Caerphilly.[[cite:mg-lloyd-1267d]]",
        "## How the Welsh chronicle tells it",
        "Brut y Tywysogion remembers the peace in its own way. Under the year 1267 it says that peace was confirmed between King Henry and Llywelyn ap Gruffudd by Octobonus, the pope’s legate, ‘at Castle Baldwin’, the Welsh name for Montgomery.[[cite:mg-brut-1267,mg-lloyd-baldwin]]",
        "The Brut puts the price at thirty thousand marks. Then it gives what mattered most: the king granted that Llywelyn should have the homage of all the barons of Wales, who should hold under him for ever, ‘and they were thenceforth to be called princes of Wales’. The king confirmed his charter to Llywelyn and his heirs under his own seal and the legate’s, ‘and that was established by the authority of the pope’.[[cite:mg-brut-1267]]",
        "The Brut dates it to the feast of Pope Calixtus, in October. Lloyd thought the chronicler had mixed up two Latin dates that look alike.[[cite:mg-lloyd-1267d]]",
        "## Higher than any since the Normans",
        "Llywelyn the Great had held some places that were not in the grant of 1267, Cardigan and Montgomery among them. But he had never held the southern March ‘from Kerry to Crickhowel’, as his grandson now did, able to face Roger Mortimer at every point of the border. And the crown had never formally recognised his lordship in the south.[[cite:mg-lloyd-1267c,g07-lloyd-montgomery]]",
        "The son of Gruffudd, Lloyd wrote, ‘might well be pardoned for thinking that he had raised his country to a state of security and well-being unknown before’.[[cite:mg-lloyd-1267c]] The Dictionary of Welsh Biography says the treaty ‘raises Llywelyn to a unique place among the great figures of Welsh history as the sponsor of the first experiment in Welsh statehood’.[[cite:g02-dwb-llywelyn2,g07-dwb-llywg]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## The men who made the peace",
        "Llywelyn did not do it alone. His seneschal, Goronwy ab Ednyfed, son of the great Ednyfed Fychan, was with him at every step, and his name is on the Scottish pact, the Treaty of Pipton and the Peace of Montgomery. When he died on 17 October 1268 the poets Bleddyn Fardd and the Little Poet mourned him as ‘the buttress of Gwynedd’.[[cite:mg-lloyd-peace]]",
        "His brother Tudur followed him as steward of Wales, and was one of the five named in the treaty to approve Dafydd’s lands.[[cite:mg-lloyd-peace,mg-lloyd-1267d]] Einion ap Caradog, one of the two envoys at Shrewsbury, was often in the prince’s business.[[cite:mg-lloyd-peace]] From Goronwy ab Ednyfed came the Tudors of Penmynydd, and so Owain Tudur and Henry VII.[[cite:pm-ednyfed-dwb]]",
        "-> person-ednyfed-fychan.html | Ednyfed Fychan and his sons",
        "## Nine years of peace",
        "‘From the coming of the Normans to the Peace of Montgomery,’ Lloyd wrote, ‘Wales had never been under the rule of a single prince.’ The nine years of Llywelyn’s unchallenged power that followed were, he said, ‘a picture of what might have been the history of the country for generations had the fates looked with a kindlier eye upon Welsh independence’.[[cite:mg-lloyd-peace]]",
        "The ford stayed the meeting place. On 14 September 1268 royal commissioners led by the Bishop of Exeter met at Montgomery, and on the 27th, at Gwenddwr in Cantref Selyf, Llywelyn and the Earl of Gloucester agreed to put their claims in Glamorgan to four Welsh and four English arbiters.[[cite:cp-lloyd-753]] In February 1272 Henry III, writing to ‘his beloved and faithful Llywelyn son of Gruffudd, prince of Wales’, called him to the ford of Montgomery to settle the quarrel over Caerphilly.[[cite:cp-henry-1272]]",
        "## Dolforwyn",
        "In 1273 Llywelyn built a castle of his own up the Severn from Montgomery, on a rock above the river in Cydewain, near Abermule. Lloyd called Dolforwyn ‘a challenge flung out to the royal walls of Montgomery’.[[cite:b3g-lloyd-1273]] When Edward I forbade him to go on building, Llywelyn answered that he did not need the king’s leave to build on his own land.[[cite:g02-cadw-dolforwyn]] Lloyd wrote that the principality never looked so flourishing as in the year or two before 1277.[[cite:t3e-lloyd-dolforwyn]]",
        "-> place-dolforwyn.html | Dolforwyn, Llywelyn’s castle on the Severn",
        "## The road to Aberconwy",
        "In 1276 the new king, Edward I, set three armies against Wales, one of them ‘for Castle Baldwin’, led by the Earl of Lincoln and Roger Mortimer.[[cite:mg-brut-1276]] Mortimer took Dolforwyn in 1277 after a siege of two weeks.[[cite:g02-cadw-dolforwyn]] By the Treaty of Aberconwy that November Llywelyn lost the Middle Country, but he kept his title of Prince of Wales.[[cite:g05-lloyd-1277,g07-dwb-llywg]]",
        "## The treaty today",
        "The earliest copy of the Treaty of Montgomery to survive is kept in the National Archives, and the treaties and letters between the princes and the English crown were printed by J. Goronwy Edwards in Littere Wallie. The title the treaty gave, Prince of Wales, was won by a Welshman, at a ford on a Welsh river, and recognised by a king.",
        "-> documents.html#doc-montgomery | The Treaty of Montgomery among the great documents of Wales",
        "-> place-montgomery-castle.html | Montgomery Castle, the whole story",
        "-> battle-montgomery-castle-taken.html | The Welsh take Montgomery, 1095",
        "-> battle-montgomery.html | The battle of Montgomery, 1644",
    ],
    cy=[
        "Ar 29 Medi 1267, yn Rhyd Chwima, y rhyd ar afon Hafren islaw Trefaldwyn, talodd Llywelyn ap Gruffudd wrogaeth i Harri III, a chydnabu brenin Lloegr ef yn Dywysog Cymru. Galwodd J. E. Lloyd Gytundeb Trefaldwyn yn ‘fuddugoliaeth ryfeddol i Lywelyn’, yng nghyflawnder ei gydnabod o’i hawliau. Ers dyfodiad y Normaniaid, meddai, ‘nid oedd yr un tywysog Cymreig wedi cyrraedd y fath uchder o awdurdod a dylanwad tiriogaethol’.[[cite:g07-lloyd-montgomery,mg-lloyd-1267b]]",
        "|| Pryd | Cytunwyd 25 Medi 1267; gwrogaeth wrth y rhyd 29 Medi[[cite:g05-lloyd-1267,mg-lloyd-1267b]]",
        "|| Ble | Amwythig, a Rhyd Chwima, rhyd Trefaldwyn[[cite:g05-lloyd-1267]]",
        "|| Pwy | Llywelyn ap Gruffudd, Tywysog Cymru; Harri III; Ottobon, llysgennad y pab[[cite:g05-lloyd-1267]]",
        "|| Enillwyd | Y teitl Tywysog Cymru i Lywelyn a’i etifeddion, a gwrogaeth arglwyddi Cymru[[cite:mg-lloyd-1267c,mg-brut-1267]]",
        "|| Y pris | 25,000 o farciau, i’w talu bob blwyddyn[[cite:g72-lloyd-montgomery]]",
        "## Rhyd Trefaldwyn",
        "Ychydig i’r gogledd o Drefaldwyn mae Hafren yn rhedeg yn fas, ac o ddyddiau cynharaf y castell croesai pobl yno yn Rhydwyman, y rhyd y codwyd y tŵr Normanaidd cyntaf yn Hen Domen i’w gwylio.[[cite:mg-powys-hendomen]] Rhyd Chwima y galwai’r Cymry’r groesfan. Safai ar y ffin rhwng tir y brenin a thir y tywysog, ac felly daeth yn fan lle cyfarfyddai’r ddau i drafod.[[cite:mg-lloyd-1259]]",
        "Galwodd Lloyd Rhyd Chwima yn ‘rhyd Trefaldwyn, a welodd gymaint o gytundebau o’r fath’. Cytunwyd cadoediad yno ar 25 Mehefin 1259. Ar 22 Awst 1260 cyfarfu gwŷr y tywysog, esgob Bangor ac abad Aberconwy, â gwŷr y brenin wrth y rhyd eto ac adnewyddu’r cadoediad am ddwy flynedd.[[cite:mg-lloyd-1259]] Roedd y ddwy flynedd hynny, ysgrifennodd Lloyd, ‘ymhlith y tawelaf yn hanes Cymru’.[[cite:b3g-lloyd-1260]]",
        "!! ford",
        "## Un mlynedd ar ddeg o ryfel",
        "Caeodd heddwch 1267 yr hyn a alwodd Lloyd yn ‘rhyfel yr un mlynedd ar ddeg’.[[cite:mg-lloyd-1267b]] Dechreuodd yn 1256, pan aeth Llywelyn ati i ennill yn ôl holl Ogledd Cymru o Ddyfi i Ddyfrdwy. Yr olaf o goncwestau’r flwyddyn honno oedd Gwerthrynion, a gymerwyd oddi ar Roger Mortimer.[[cite:g05-lloyd-1256,g02-dwb-llywelyn2]]",
        "Yn 1257 daeth Harri III i Gymru ei hun. Ni chyrhaeddodd ymhellach na Degannwy, arhosodd yno’n ofer am gymorth o Iwerddon, a dychwelodd i Gaer, gyda Llywelyn yn dynn wrth sodlau ei fyddin. Dyna’r tro olaf i Harri ymosod ar Gymru.[[cite:g05-lloyd-1256]]",
        "Yn 1258, mewn cynulliad o wŷr mawr Cymru gyfan, talodd y mân dywysogion wrogaeth i Lywelyn, a dechreuodd alw ei hun yn Dywysog Cymru. Y defnydd hynaf o’r teitl y gallai Lloyd ei ddyddio yw mewn cytundeb a wnaed ar 18 Mawrth 1258 â phlaid genedlaethol yr Alban, a addawodd beidio â gwneud heddwch ar wahân â Lloegr.[[cite:g05-lloyd-1256]] Geilw’r Bywgraffiadur y teitl newydd yn gamp gyfansoddiadol o bwys mawr.[[cite:g07-dwb-llywg]]",
        "Blynyddoedd o fuddugoliaeth a ddilynodd. Yn 1260 cipiodd Llywelyn Fuellt, a chwalwyd ei gastell i’w sylfeini. Ar ddiwedd 1262 cipiodd gwŷr Maelienydd gastell newydd Mortimer yng Nghefnllys, ac aeth Llywelyn ymlaen i gipio Bleddfa, Cnwclas, Trefyclo, Norton a Llanandras, a holl arglwyddiaeth Brycheiniog. Ym mis Awst 1263 cymerodd Ddiserth drwy ymosod. Ar 12 Rhagfyr 1263 daeth Gruffudd ap Gwenwynwyn o Bowys, y tywysog Cymreig olaf a ddaliai allan yn ei erbyn, ato a thalu gwrogaeth.[[cite:g05-lloyd-1260]]",
        "Roedd Trefaldwyn yn y frwydr bob amser. Cyn y Pasg 1263 gwnaeth John Lestrange, beili’r castell, gyrch nos ar Geri a Chedewain. Aeth y Cymry ar ei ôl, a dywed y Brut i fwy na deuddeg cant o’r Saeson syrthio, yn y caeau ac yn ysgubor Aber Miwl.[[cite:mg-brut-1263]] Yn haf 1264 ymunodd Llywelyn â Simon de Montfort mewn ymgyrch a ddaeth i ben ag arglwyddi’r Mers yn ildio yn Nhrefaldwyn.[[cite:mg-lloyd-1259]]",
        "## Pipton, 1265",
        "Roedd Lloegr bellach yn rhyfela yn ei herbyn ei hun. Yn 1264 trechodd Simon de Montfort y brenin yn Lewes, ac o hynny ymlaen bu Harri III yn garcharor iddo.[[cite:g05-lloyd-1260,mg-lloyd-pipton]] Erbyn haf 1265 roedd Iarll Caerloyw wedi mynd drosodd at arglwyddi’r Mers, roedd Edward wedi dianc, ac roedd popeth yn erbyn Simon. Troes at Lywelyn, gan gynnig gwell telerau nag a gynigiodd neb yn Lloegr erioed o’r blaen.[[cite:mg-lloyd-pipton]]",
        "Cyfarfuant ym Mhipton, ger y Clas-ar-Wy. Ar 19 Mehefin 1265 roedd Tywysog Cymru yn gwersyllu yno gyda chwmni mawr o’r arglwyddi a oedd bellach yn ddyledus iddo am wrogaeth: dau Ruffudd Powys, Rhys Fychan o Ddinefwr ac Owain ap Bleddyn o Edeirnion.[[cite:mg-lloyd-pipton]]",
        "Yn enw’r brenin addawodd Simon bopeth a ofynnai Llywelyn: y teitl Tywysog Cymru, gydag arglwyddiaeth ar dywysogion eraill Cymru; adfer pob tir a gymerwyd erioed oddi ar Lywelyn Fawr neu ei fab Dafydd, Trefaldwyn yn eu plith; a Chastell Paen, Penarlâg a Wittington yn ogystal. Am hyn roedd Llywelyn i dalu 30,000 o farciau mewn deg rhandal blynyddol.[[cite:mg-lloyd-pipton,g05-lloyd-1260]]",
        "Yna ymdeithiodd Simon tua’r de, cipio Trefynwy, Brynbuga a Chasnewydd, ac, yng ngeiriau Lloyd, ‘gollwng Llywelyn yn rhydd ar wastadeddau Gwent’.[[cite:mg-lloyd-pipton]] Pan lochesodd byddin Simon ym mryniau Cymru, cafodd marchogion y gwastadeddau fwyd gwŷr y bryniau’n anodd byw arno: digonedd o laeth a chig, ac ychydig iawn o fara.[[cite:mg-lloyd-pipton]]",
        "## Wedi Evesham",
        "Ar 4 Awst 1265 lladdwyd Simon de Montfort yn Evesham. Roedd Llywelyn wedi cadw o fewn terfynau Cymru, a barnai Lloyd mai dyma iddo ‘y ffordd ddiogelaf a sicraf’, polisi gofalus a gyfiawnhawyd yn llawn yn y blynyddoedd nesaf.[[cite:mg-lloyd-pipton]]",
        "Tybiai llawer y câi’r tywysog frwydr galed yn awr. Yn hytrach daliodd ei dir ‘heb drafferth, a hyd yn oed llwyddo i dorri tir newydd’.[[cite:mg-lloyd-pipton]] Ym mis Medi 1265 cipiodd gastell Penarlâg a’i ddinistrio, i warchod dyffryn yr Wyddgrug, a chwalwyd ar ffo y fyddin a anfonwyd yn ei erbyn dan Hamo Lestrange a Maurice fitz Gerald.[[cite:b3g-lloyd-1265]]",
        "Ar 15 Mai 1266 ceisiodd Roger Mortimer, y peryclaf o arglwyddi’r Mers canol, gipio Brycheiniog, a chafodd ei drechu mor drwm nes prin y dihangodd â’i fywyd. Roedd Llywelyn, ysgrifennodd Lloyd, ‘wedi codi iddo’i hun rym a allai sefyll ar ei ben ei hun’.[[cite:mg-lloyd-1267b,g05-lloyd-1260]]",
        "## Y cardinal a’r brenin",
        "Glaniodd y Cardinal Ottobon, llysgennad y pab, yn Lloegr ar 29 Hydref 1265. Gobeithiai, fel un o’r tu allan a siaradai dros y grym uchaf yn y byd Cristnogol, y gallai wneud heddwch rhwng ‘y ddwy bobl’. Rhoddwyd trwydded ddiogel i negeswyr Llywelyn i ddod ato y mis Rhagfyr hwnnw.[[cite:mg-lloyd-1267b,mg-lloyd-pipton]]",
        "Roedd ochr y brenin yn rhanedig. Ni fynnai Roger Mortimer glywed am unrhyw gyfaddawd, tra gweithiai Iarll Caerloyw i achub ei hen gyfeillion. Yn ôl y Brut, roedd Llywelyn a’r Iarll Gilbert yn gynghreiriaid ar ddechrau 1267. Helpodd y cwerylon hynny, ysgrifennodd Lloyd, Lywelyn i ddal ei dir, ac roeddent yn un rheswm arall dros roi iddo’r hyn a ofynnai.[[cite:mg-lloyd-1267d]]",
        "## Mis yn Amwythig",
        "Yn niwedd haf 1267 ymsefydlodd Harri III a’r cardinal yn Amwythig. Roedd y brenin yno erbyn 28 Awst, ac erbyn 6 Medi roedd yn ddwfn yn y trafodaethau Cymreig. Ar 21 Medi rhoddwyd yr hawl i Ottobon wneud heddwch.[[cite:mg-lloyd-1267d,mg-lloyd-1267b]]",
        "Wedi mis o drafod, ar 25 Medi 1267, cytunwyd ar delerau ‘a gyfarfu â dymuniadau Llywelyn’.[[cite:mg-lloyd-1267b]] Fe’u derbyniwyd y dydd hwnnw gan Harri, gan ei fab Edward, a chan ddau gennad Llywelyn, Einion ap Caradog a Dafydd ab Einion.[[cite:g05-lloyd-1267,mg-lloyd-1267d]]",
        "## Gwrogaeth wrth y rhyd, 29 Medi 1267",
        "Bedwar diwrnod yn ddiweddarach daeth y brenin i lawr at Hafren. Yn Rhyd Chwima, rhyd Trefaldwyn, talodd Tywysog Cymru wrogaeth iddo a thyngu llw o ffyddlondeb.[[cite:mg-lloyd-1267b]] Gŵyl Fihangel oedd hi, gŵyl Sant Mihangel.",
        "Cyhoeddodd Ottobon, ‘yn llawenhau’n fawr’ o weld y brenin wedi’i gymodi â’r ‘aelod mawr a nerthol hwn o deyrnas Lloegr’, ddogfen yn gosod allan yr holl gytundeb.[[cite:mg-lloyd-1267b]] Flynyddoedd wedyn soniai’r Archesgob Peckham o hyd am yr heddwch fel un a wnaed yn ‘Rhydchwima’.[[cite:mg-lloyd-1267b]]",
        "!! treaty",
        "## Yr hyn a roddodd y cytundeb",
        "Y teitl oedd yr ennill cyntaf a mwyaf. Cydnabu’r goron hawl Llywelyn i’w alw’n Dywysog Cymru, a’i gadarnhau iddo ef ac i’w etifeddion. Gyda’r teitl daeth arglwyddiaeth ar holl dywysogion eraill y Cymry, ac eithrio Maredudd ap Rhys yn unig, a gafodd aros yn ŵr i’r brenin ei hun.[[cite:mg-lloyd-1267c,mg-lloyd-1267d]]",
        "Nid llai pwysig oedd y tir. Ildiodd y goron iddo bedwar cantref y Berfeddwlad, rhwng Conwy a Dyfrdwy.[[cite:mg-lloyd-1267c]] Roedd Penarlâg i fynd yn ôl i Robert o Montalt, ond nid oedd i godi castell yno am ddeng mlynedd ar hugain.[[cite:b3g-lloyd-1265]]",
        "Roedd Llywelyn i gael Wittington, Ceri, Cedewain, Buellt, Gwerthrynion a Brycheiniog, a hyd yn oed Maelienydd, pe gallai ddangos ei hawl iddo. Roedd Buellt, ysgrifennodd Lloyd, ‘yn hanfodol i gynnal safle’r tywysog yng nghanolbarth Cymru’. Cadwodd Elfael hefyd, ac mae’n debyg yr Wyddgrug.[[cite:g05-lloyd-1267,mg-lloyd-1267d]] Cadwodd Gruffudd ap Gwenwynwyn y tir a ddaliai fel cynghreiriad y brenin.[[cite:mg-lloyd-1267c]]",
        "## Y pris",
        "Roedd Llywelyn i dalu ‘y swm sylweddol o 25,000 o farciau’, 5,000 yn llai nag a addawsai ym Mhipton, mewn rhandaliadau blynyddol nes talu’r cyfan.[[cite:g72-lloyd-montgomery]] Credai Lloyd nad oedd y cytundeb ‘ymhell yn brin o Gytundeb Pipton’. Enillwyd bron cymaint gan frenin adferedig Lloegr unedig ag a enillwyd gan blaid ar fin ei dinistr.[[cite:mg-lloyd-1267d]]",
        "Roedd y tywysog hefyd i ddarparu i’w frawd Dafydd, naill ai â’r tiroedd a ddaliai Dafydd yn 1263 neu â rhodd fwy a gymeradwyid gan bump o wŷr mawr Cymru: dau Ruffudd Powys, Hywel ap Madog, Owain ap Bleddyn a Thudur ab Ednyfed.[[cite:mg-lloyd-1267d,g05-lloyd-1267]] Yn 1269 rhoddwyd tir ei hun i Ddafydd, drwy esgobion Bangor a Llanelwy, ac ym mis Tachwedd 1271 safodd wrth ochr ei frawd yng ngwarchae Caerffili.[[cite:mg-lloyd-1267d]]",
        "## Fel yr adrodda’r cronicl Cymraeg",
        "Mae Brut y Tywysogion yn cofio’r heddwch yn ei ffordd ei hun. Dan y flwyddyn 1267 dywed i heddwch gael ei gadarnhau rhwng y Brenin Harri a Llywelyn ap Gruffudd gan Octobonus, llysgennad y pab, ‘yng Nghastell Baldwin’, yr enw Cymraeg ar Drefaldwyn.[[cite:mg-brut-1267,mg-lloyd-baldwin]]",
        "Rhydd y Brut y pris yn ddeng mil ar hugain o farciau. Yna rhydd yr hyn oedd bwysicaf: caniataodd y brenin y câi Llywelyn wrogaeth holl farwniaid Cymru, i ddal dano am byth, ‘ac i’w galw o hynny allan yn dywysogion Cymru’. Cadarnhaodd y brenin ei siarter i Lywelyn a’i etifeddion dan ei sêl ei hun a sêl y llysgennad, ‘a sefydlwyd hynny drwy awdurdod y pab’.[[cite:mg-brut-1267]]",
        "Dyddia’r Brut ef i ŵyl y Pab Calixtus, ym mis Hydref. Credai Lloyd fod y croniclydd wedi cymysgu dau ddyddiad Lladin sy’n debyg i’w gilydd.[[cite:mg-lloyd-1267d]]",
        "## Uwch nag undyn ers y Normaniaid",
        "Bu gan Lywelyn Fawr rai lleoedd nad oeddent yn rhodd 1267, Aberteifi a Threfaldwyn yn eu plith. Ond ni ddaliodd erioed y Mers deheuol ‘o Geri i Grucywel’, fel y gwnâi ei ŵyr yn awr, yn gallu wynebu Roger Mortimer ar bob pwynt o’r ffin. Ac ni chydnabu’r goron erioed yn ffurfiol ei arglwyddiaeth yn y de.[[cite:mg-lloyd-1267c,g07-lloyd-montgomery]]",
        "Gellid maddau i fab Gruffudd, ysgrifennodd Lloyd, ‘am feddwl iddo godi ei wlad i gyflwr o ddiogelwch a ffyniant nas adnabuwyd o’r blaen’.[[cite:mg-lloyd-1267c]] Dywed y Bywgraffiadur fod y cytundeb yn codi Llywelyn i le unigryw ymhlith mawrion hanes Cymru fel noddwr yr arbrawf cyntaf mewn gwladwriaeth Gymreig.[[cite:g02-dwb-llywelyn2,g07-dwb-llywg]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Y gwŷr a wnaeth yr heddwch",
        "Nid ar ei ben ei hun y gwnaeth Llywelyn hyn. Bu ei ddistain, Goronwy ab Ednyfed, mab yr Ednyfed Fychan mawr, gydag ef bob cam, ac mae ei enw ar gytundeb yr Alban, Cytundeb Pipton a Heddwch Trefaldwyn. Pan fu farw ar 17 Hydref 1268 galarodd y beirdd Bleddyn Fardd a’r Prydydd Bychan amdano fel ‘ateg Gwynedd’.[[cite:mg-lloyd-peace]]",
        "Dilynodd ei frawd Tudur ef yn ddistain Cymru, ac roedd yn un o’r pump a enwyd yn y cytundeb i gymeradwyo tiroedd Dafydd.[[cite:mg-lloyd-peace,mg-lloyd-1267d]] Byddai Einion ap Caradog, un o’r ddau gennad yn Amwythig, yn aml ar fusnes y tywysog.[[cite:mg-lloyd-peace]] O Oronwy ab Ednyfed y daeth Tuduriaid Penmynydd, ac felly Owain Tudur a Harri VII.[[cite:pm-ednyfed-dwb]]",
        "-> person-ednyfed-fychan.html | Ednyfed Fychan a’i feibion",
        "## Naw mlynedd o heddwch",
        "‘O ddyfodiad y Normaniaid hyd Heddwch Trefaldwyn,’ ysgrifennodd Lloyd, ‘ni fu Cymru erioed dan reolaeth un tywysog.’ Roedd y naw mlynedd o rym diwrthwynebiad Llywelyn a ddilynodd, meddai, yn ‘ddarlun o’r hyn a allai fod wedi bod yn hanes y wlad am genedlaethau pe bai’r tynghedau wedi edrych â llygad caredicach ar annibyniaeth Cymru’.[[cite:mg-lloyd-peace]]",
        "Arhosodd y rhyd yn fan cyfarfod. Ar 14 Medi 1268 cyfarfu comisiynwyr y brenin dan Esgob Caerwysg yn Nhrefaldwyn, ac ar y 27ain, yng Ngwenddwr yng Nghantref Selyf, cytunodd Llywelyn ac Iarll Caerloyw i roi eu hawliau ym Morgannwg gerbron pedwar canolwr Cymreig a phedwar Seisnig.[[cite:cp-lloyd-753]] Ym mis Chwefror 1272 galwodd Harri III, gan ysgrifennu at ‘ei annwyl a’i ffyddlon Lywelyn fab Gruffudd, tywysog Cymru’, ef i ryd Trefaldwyn i setlo’r cweryl am Gaerffili.[[cite:cp-henry-1272]]",
        "## Dolforwyn",
        "Yn 1273 cododd Llywelyn gastell ei hun i fyny Hafren o Drefaldwyn, ar graig uwchben yr afon yng Nghedewain, ger Aber-miwl. Galwodd Lloyd Ddolforwyn yn ‘her a daflwyd at furiau brenhinol Trefaldwyn’.[[cite:b3g-lloyd-1273]] Pan waharddodd Edward I ef rhag dal ati i adeiladu, atebodd Llywelyn nad oedd arno angen caniatâd y brenin i adeiladu ar ei dir ei hun.[[cite:g02-cadw-dolforwyn]] Ysgrifennodd Lloyd na fu golwg mor llewyrchus ar y dywysogaeth erioed ag yn y flwyddyn neu ddwy cyn 1277.[[cite:t3e-lloyd-dolforwyn]]",
        "-> place-dolforwyn.html | Dolforwyn, castell Llywelyn ar Hafren",
        "## Y ffordd i Aberconwy",
        "Yn 1276 gosododd y brenin newydd, Edward I, dair byddin yn erbyn Cymru, un ohonynt ‘ar gyfer Castell Baldwin’, dan Iarll Lincoln a Roger Mortimer.[[cite:mg-brut-1276]] Cipiodd Mortimer Ddolforwyn yn 1277 wedi gwarchae o bythefnos.[[cite:g02-cadw-dolforwyn]] Drwy Gytundeb Aberconwy y mis Tachwedd hwnnw collodd Llywelyn y Berfeddwlad, ond cadwodd ei deitl Tywysog Cymru.[[cite:g05-lloyd-1277,g07-dwb-llywg]]",
        "## Y cytundeb heddiw",
        "Cedwir y copi cynharaf sydd ar glawr o Gytundeb Trefaldwyn yn yr Archifau Gwladol, ac argraffwyd y cytundebau a’r llythyrau rhwng y tywysogion a choron Lloegr gan J. Goronwy Edwards yn Littere Wallie. Enillwyd y teitl a roddodd y cytundeb, Tywysog Cymru, gan Gymro, wrth ryd ar afon Gymreig, a’i gydnabod gan frenin.",
        "-> documents.html#doc-montgomery | Cytundeb Trefaldwyn ymhlith dogfennau mawr Cymru",
        "-> place-montgomery-castle.html | Castell Trefaldwyn, yr hanes i gyd",
        "-> battle-montgomery-castle-taken.html | Y Cymry’n cipio Trefaldwyn, 1095",
        "-> battle-montgomery.html | Brwydr Trefaldwyn, 1644",
    ],
)
