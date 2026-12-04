"""Llywelyn ap Gruffudd Fychan of Caeo (died 9 October 1401), rewritten as one connected story (Ifan, 4 December 2026:
"Llywelyn page needs more content ... have it flow and read like a book"). This replaces the old LONG entry in
src/person_long_glyndwr_b.py and the four top-ups (src/person_more_3min_b.py, src/person_more_glyndwr.py,
src/five_b20a.py, src/five_tenp2c.py), whose chips stay where they were and are reused here.
Same format as src/person_long.py. House rules (EDITORIAL.md): nothing negative about the figures of Welsh history; his
death is told with dignity.

New sources (prefix lf-), each read on 4 December 2026: Adam of Usk ed. Thompson (1904), Wylie's History of England
under Henry the Fourth vol. I (1884), Lloyd's History of Wales vol. II (1911), Bradley's Owen Glyndwr (1901) and Lewys
Dwnn's Heraldic Visitations vol. I (Llandovery, 1846), all on the Internet Archive.
Left out for want of a source: his birth year, his wife's name, the names of his two sons as such (Dwnn's pedigree names
a Gwilym of Caeo and a Morgan, abbot of Strata Florida, but the scan is too broken to show their father), how many days
the false trail lasted, and the motto at Neuadd Fawr, Cilycwm.
"""
from refs import ADAM_USK, JOHN_DAVIES
from refs2 import LLOYD, REVOLT
from person_long_common import src

CITES = {}
LONG = {}

_IA = "https://archive.org/details/"

CITES["lf-usk-1401"] = src(
    "Adam of Usk", "Adda o Frynbuga",
    "Chronicon Adae de Usk, A.D. 1377–1421, pp. 237–238 (translation, under 1401)",
    "Adam of Usk, ed. and trans. Sir Edward Maunde Thompson, second edition, London: Henry Frowde, 1904, Internet Archive",
    "Adda o Frynbuga, gol. a chyf. Syr Edward Maunde Thompson, ail argraffiad, Llundain: Henry Frowde, 1904, Internet Archive",
    "Adam tells the king’s march of autumn 1401 and then writes: ‘Among those slain by the above inroad of the English, "
    "Llewellyn ap Griffith Vaughan, of Cayo in the county of Cardigan, a man of gentle birth and bountiful, who yearly used "
    "sixteen tuns of wine in his household, because he was well disposed to the said Owen, was, on the feast of Saint Denis "
    "(9th October), at Llandovery, in the presence of the king and his eldest son, and by his command’ put to death; he adds "
    "that throughout all Wales the strongholds were repaired in walls and ditches.",
    "Mae Adda’n adrodd ymdaith y brenin yn hydref 1401 ac yna’n ysgrifennu: ‘Among those slain by the above inroad of the "
    "English’, ymhlith y rhai a laddwyd gan gyrch y Saeson, roedd Llywelyn ap Gruffudd Fychan o Gaeo, gŵr bonheddig a hael a "
    "ddefnyddiai un dunnell ar bymtheg o win y flwyddyn yn ei dŷ; am ei fod yn bleidiol i Owain, fe’i rhoddwyd i farwolaeth "
    "yn Llanymddyfri ar ŵyl Sant Denis (9 Hydref), ym mhresenoldeb y brenin a’i fab hynaf ac ar ei orchymyn; ychwanega i "
    "furiau a ffosydd yr amddiffynfeydd gael eu hatgyweirio drwy Gymru gyfan.",
    url=_IA + "chroniconadaedeu00adamuoft")

CITES["lf-wylie-1401"] = src(
    "Wylie, Henry the Fourth", "Wylie, Harri’r Pedwerydd",
    "History of England under Henry the Fourth, vol. I (1399–1404), pp. 242–245",
    "James Hamilton Wylie, London: Longmans, Green, and Co., 1884, Internet Archive",
    "James Hamilton Wylie, Llundain: Longmans, Green, and Co., 1884, Internet Archive",
    "After Henry Percy left, North Wales, Powys and Cardigan joined the rising and Lampeter was burnt; on 30 August 1401 the "
    "Prince of Wales was ordered to advance with the men of Gloucester, Hereford, Shropshire and Worcester, and on 18 "
    "September the sheriffs of 22 counties were told to bring all who owed service to meet the King at Worcester by 2 "
    "October; the abbey of Strata Florida was the King’s headquarters, horses were stalled in the choir, and the abbey lay "
    "desolate for six months until the King took it into his hands in spring 1402 to restore its services; Owen played a "
    "waiting game, ‘retiring always to the mountains’, and took the horses and tents of the Prince of Wales; ‘Llewellyn ap "
    "Gryffyth Vaughan of Cayo’, whose importance is measured by the sixteen casks of wine drunk in his house each year (Wylie "
    "quotes Chaucer’s Franklin, ‘a bettre envyned man was nowhere noon’), had two sons with Owen in the mountains, offered "
    "to bring the King’s army to where Owen was, ‘but wilfully misled them, and gloried in his success’, and was put to "
    "death; after a week the army withdrew, reached Mochdre on 13 October and Shrewsbury by the 15th; the men of Cardigan "
    "might buy back their lands and keep their Welsh language; the castles of Brecon, Llandovery and Carmarthen were "
    "strengthened as a second line; the Prince of Wales was then fourteen.",
    "Wedi i Henry Percy adael, ymunodd Gogledd Cymru, Powys a Cheredigion â’r gwrthryfel a llosgwyd Llanbedr Pont Steffan; ar "
    "30 Awst 1401 gorchmynnwyd i Dywysog Cymru symud ymlaen gyda gwŷr Caerloyw, Henffordd, Swydd Amwythig a Chaerwrangon, ac "
    "ar 18 Medi dywedwyd wrth siryfion 22 o siroedd am ddod â phawb a oedd mewn dyled gwasanaeth i gwrdd â’r brenin yng "
    "Nghaerwrangon erbyn 2 Hydref; abaty Ystrad Fflur oedd pencadlys y brenin, rhoddwyd ceffylau yn y côr, a bu’r abaty’n "
    "anghyfannedd am chwe mis nes i’r brenin ei gymryd i’w law yng ngwanwyn 1402 i adfer ei wasanaethau; chwaraeodd Owain "
    "gêm aros, gan gilio bob tro i’r mynyddoedd, a dwyn ceffylau a phebyll Tywysog Cymru; roedd gan Lywelyn ap Gruffudd "
    "Fychan o Gaeo, y mesurir ei bwysigrwydd gan yr un gasgen ar bymtheg o win a yfid yn ei dŷ bob blwyddyn (dyfynna Wylie "
    "Rydd-ddeiliad Chaucer), ddau fab gydag Owain yn y mynyddoedd; cynigiodd ddod â byddin y brenin at Owain, ond ei "
    "chamarwain yn fwriadol ac ymfalchïo yn hynny, a rhoddwyd ef i farwolaeth; wedi wythnos ciliodd y fyddin, cyrraedd "
    "Mochdre ar 13 Hydref ac Amwythig erbyn y 15fed; câi gwŷr Ceredigion brynu’u tiroedd yn ôl a chadw’u hiaith Gymraeg; "
    "cryfhawyd cestyll Aberhonddu, Llanymddyfri a Chaerfyrddin yn ail linell; pedair ar ddeg oed oedd Tywysog Cymru ar y pryd.",
    url=_IA + "historyofengland01wyliuoft")

CITES["lf-lloyd-caeo"] = src(
    "Lloyd, History of Wales II", "Lloyd, Hanes Cymru II",
    "A History of Wales, vol. II, pp. 429, 435 and 511: Cantref Mawr and the commote of Caeo",
    "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (Longmans, Green, 1911), Internet Archive",
    "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (Longmans, Green, 1911), Internet Archive",
    "P. 429: under Henry I, Cantref Mawr ‘enjoyed during this period a greater amount of freedom than any other portion of "
    "South Wales’; ‘its wooded glens and solitary moorlands alone gave scope ... for the development ... of a life moulded in "
    "accordance with Welsh ideals’. P. 435: Gruffudd ap Rhys made his home in ‘the commote of Caeo, which occupied the upper "
    "valley of the river Cothi’, with his wife Gwenllian, daughter of Gruffudd ap Cynan, and there were born their four sons, "
    "Maredudd, Rhys, Morgan and Maelgwn, ‘of whom the second lived long and gloriously’. P. 511: when five earls marched to "
    "hunt Rhys out of Cantref Mawr the attempt was ‘a notable fiasco’, which brought out ‘the high courage of the prince and "
    "the defensive strength of his position’.",
    "T. 429: dan Harri I cafodd y Cantref Mawr fwy o ryddid nag unrhyw ran arall o Dde Cymru; dim ond ei glynnoedd coediog a’i "
    "rhostiroedd unig a roddai le i fywyd a luniwyd yn ôl delfrydau Cymreig. T. 435: gwnaeth Gruffudd ap Rhys ei gartref yng "
    "nghwmwd Caeo, a lenwai ddyffryn uchaf afon Cothi, gyda’i wraig Gwenllian ferch Gruffudd ap Cynan, a ganwyd yno eu pedwar "
    "mab, Maredudd, Rhys, Morgan a Maelgwn, a’r ail ohonynt a fu fyw’n hir ac yn ogoneddus. T. 511: pan ymdeithiodd pum iarll "
    "i hela Rhys o’r Cantref Mawr, methiant amlwg fu’r cynnig, a ddangosodd ddewrder mawr y tywysog a chryfder ei safle.",
    url=_IA + "historyofwalesfr02lloyuoft")

CITES["lf-brad-1401"] = src(
    "Bradley, Owen Glyndwr", "Bradley, Owen Glyndwr",
    "Owen Glyndwr and the Last Struggle for Welsh Independence, pp. 142–145 and 150 (1401)",
    "A. G. Bradley, New York and London: Putnam, 1901, Internet Archive",
    "A. G. Bradley, Efrog Newydd a Llundain: Putnam, 1901, Internet Archive",
    "In 1401 Owain crossed the Dovey and raised his standard on Plinlimmon, ‘midway between North and South Wales, within "
    "sight of the sea’ and within striking distance of Carmarthen and Brecknock; South Wales had shown little sign of moving "
    "until then, but now ‘there was no lack of response’ and the common people rose on every side; at Mynydd Hyddgant some "
    "fifteen hundred Flemings surprised Owain with fewer than five hundred men, and he attacked them so fiercely that he and "
    "most of his band broke out, leaving two hundred of the enemy on the mountain, a feat ‘worth five thousand men to Owen’. "
    "P. 150: Llywelyn’s ‘position, we are told, was so considerable that he consumed in his house no less than sixteen casks "
    "of wine a year; but his patriotism rose superior to his rank and comforts’; he ‘bared his neck to the inevitable axe of "
    "the executioner, and proved himself thereby to be a hero, whose name, one is glad to think, has been rescued from "
    "oblivion’.",
    "Yn 1401 croesodd Owain afon Dyfi a chodi’i faner ar Bumlumon, hanner ffordd rhwng y Gogledd a’r De, o fewn golwg y môr "
    "ac o fewn cyrraedd Caerfyrddin a Brycheiniog; ychydig o arwydd symud a fu yn y De cyn hynny, ond yn awr cododd y werin ar "
    "bob llaw; ym Mynydd Hyddgen daeth tua mil a hanner o Fflemiaid ar warthaf Owain a llai na phum cant gydag ef, ac "
    "ymosododd mor ffyrnig nes iddo ef a’r rhan fwyaf o’i wŷr dorri allan, gan adael dau gant o’r gelyn ar y mynydd, camp a "
    "oedd ‘worth five thousand men to Owen’. T. 150: roedd safle Llywelyn mor fawr nes yfed un gasgen ar bymtheg o win y "
    "flwyddyn yn ei dŷ, ond roedd ei wladgarwch yn uwch na’i safle a’i gysuron; wynebodd y dienyddiwr a phrofi’i hun yn arwr, "
    "y mae’n dda meddwl bod ei enw wedi’i achub rhag angof.",
    url=_IA + "owenglyndwrlasts00brad")

CITES["lf-dwnn-caeo"] = src(
    "Dwnn, Heraldic Visitations", "Dwnn, Heraldic Visitations",
    "Heraldic Visitations of Wales and Part of the Marches, 1586–1613, vol. I, p. 230: the lords of Caeo and Cilycwm",
    "Lewys Dwnn, deputy herald, ed. Sir Samuel Rush Meyrick, Llandovery: William Rees, for the Welsh MSS. Society, 1846, Internet Archive",
    "Lewys Dwnn, dirprwy herodr, gol. Syr Samuel Rush Meyrick, Llanymddyfri: William Rees, dros Gymdeithas y Llawysgrifau Cymreig, 1846, Internet Archive",
    "A Carmarthenshire pedigree that begins with ‘Sulyf King of Dyved’ and comes down through ‘Kyfidvor L. of Kaio and Kil y "
    "kwm’, ‘Gruffydd L. of Kaio and Kil y kwm’ and ‘Meurig koch L. of Kaio’; lower down it names ‘Gwilym of Kaio Esq’ and a "
    "Morgan, of whom it says ‘Y Morgan yma yn niwedd ei oes aeth yn Abad Ystradflur’, this Morgan at the end of his life "
    "became abbot of Strata Florida (index: ‘Morgan, abbot of Ystrad flur, 230’). The book was printed and published at "
    "Llandovery by William Rees in 1846.",
    "Ach o Sir Gaerfyrddin sy’n dechrau gyda ‘Sulyf King of Dyved’ ac yn dod i lawr drwy ‘Kyfidvor L. of Kaio and Kil y "
    "kwm’, ‘Gruffydd L. of Kaio and Kil y kwm’ a ‘Meurig koch L. of Kaio’; yn is i lawr enwa ‘Gwilym of Kaio Esq’ a Morgan, y "
    "dywed amdano ‘Y Morgan yma yn niwedd ei oes aeth yn Abad Ystradflur’ (mynegai: ‘Morgan, abbot of Ystrad flur, 230’). "
    "Argraffwyd a chyhoeddwyd y llyfr yn Llanymddyfri gan William Rees yn 1846.",
    url=_IA + "heraldicvisitati_01dwnn")


LONG["llywelyn-ap-gruffudd-fychan"] = dict(
    en=[
        "Llywelyn ap Gruffudd Fychan of Caeo was a wealthy and open-handed gentleman of the Carmarthenshire hills who gave his "
        "life for Owain Glyndŵr. In October 1401, when Henry IV came into Wales with a great army to hunt Owain down, Llywelyn "
        "offered to guide the king’s men to him, and led them astray instead. For that he was put to death at Llandovery on 9 "
        "October 1401, before the king himself, and Adam of Usk wrote his name into his chronicle as ‘a man of gentle birth and "
        "bountiful’.[[cite:g46-usk-caeo,f20a-bradley-1401,g31-natgeo-caeo]]",
        "|| Died | 9 October 1401, Llandovery",
        "|| Home | Caeo, Carmarthenshire",
        "|| Remembered | A statue on the castle mound at Llandovery",
        "His whole story is told in only a few lines of the old records, but every one of those lines is worth reading slowly. "
        "To understand what he gave, it is best to begin where he began: in the upland parish of Caeo, where the Cothi and the "
        "Twrch meet, in the heart of the old Welsh country of Cantref Mawr, a country that had bred princes and kept its own "
        "ways long before Owain’s banner was raised.[[cite:t2c-lewis-cayo,lf-lloyd-caeo]]",

        "## Caeo in the Great Cantref",
        "Cantref Mawr, the Great Cantref, was the wide hill country that lies north and west of the River Tywi. J. E. Lloyd, "
        "the great historian of medieval Wales, wrote that in the twelfth century it ‘enjoyed a greater amount of freedom than "
        "any other portion of South Wales’. Its wooded glens and lonely moorlands, he said, gave room for ‘a life moulded in "
        "accordance with Welsh ideals’, while the lowlands round about were held by Norman lords and their "
        "castles.[[cite:lf-lloyd-caeo]]",
        "Caeo was one of the commotes, the small lordships, of the Great Cantref, and it took in the upper valley of the Cothi. "
        "In the closing years of Henry I’s reign Gruffudd ap Rhys, heir of the old kings of Deheubarth, made his home there with "
        "his wife Gwenllian, daughter of Gruffudd ap Cynan of Gwynedd. Four sons were born to them in Caeo: Maredudd, Rhys, "
        "Morgan and Maelgwn. The second of them, Lloyd wrote, ‘lived long and gloriously’. He was Rhys ap Gruffudd, the Lord "
        "Rhys, the greatest prince the south ever had, and so the country of Llywelyn’s fathers was also the cradle of the "
        "Lord Rhys.[[cite:lf-lloyd-caeo]]",
        "The hills of Caeo were also a fortress. When, in the reign of Henry II, five English earls marched together into "
        "Cantref Mawr to hunt the Lord Rhys out of his stronghold, the attempt was, in Lloyd’s words, ‘a notable fiasco’, which "
        "only brought out ‘the high courage of the prince and the defensive strength of his position’. Two and a half centuries "
        "later another king’s army would come into these same hills looking for another Welsh prince, and would find that the "
        "people of Cantref Mawr still knew how to keep a secret.[[cite:lf-lloyd-caeo,f20a-bradley-1401]]",

        "## The Parish of Cynwyl Gaio",
        "Samuel Lewis described Llywelyn’s parish in 1849 under its other name, Cynwyl Gaio. It lies about eight miles "
        "north-west of Llandovery, on the road from Llandovery to Lampeter, where the rivers Cothi and Twrch meet. Lewis thought "
        "the place had once been greater than it was in his own day. In ancient writings it was called Caer Gaio, and an old "
        "tradition held that the Romans had built a town of brick there, remembered in Cymraeg as Y Dref Goch yn Neheubarth, "
        "the Red Town in South Wales.[[cite:t2c-lewis-cayo]]",
        "The parish church is dedicated to St Cynwyl. It is a spacious building with a square embattled tower, so large that "
        "some believed a monastery had once stood beside it. In the Middle Ages there were chapels of ease as well, at "
        "Cwrt-y-cadno, Henllan, Llandre and Pumsaint, though none of them was left by Lewis’s time. Three fairs a year were held "
        "in the parish, on 30 May, 21 August and 6 October, the Cothi was an excellent trout stream, and Pumsaint, with its inn, "
        "was counted the best fishing-station in that part of Wales.[[cite:t2c-lewis-cayo]]",
        "The faith of this country was very old. Two ancient stones once stood at Pant-y-polion in the parish, and they were "
        "carried to Dolaucothi to keep them safe. One bears two lines of Latin verse in memory of a man named Paulinus, which "
        "begin ‘Servator fidei, patriaeque semper amator’, keeper of the faith and ever a lover of his country. In 1919 it was "
        "given to the Carmarthenshire Museum.[[cite:t2c-lewis-cayo,st-paulinus]] Those words, cut in stone in Caeo centuries "
        "before Llywelyn was born, might have been written for him.",
        "Caeo holds a treasure found nowhere else in Britain: Dolaucothi, near Pumsaint, the only known Roman gold mine in the "
        "island. The Romans set up a fort where Pumsaint now stands about AD 70, and between AD 70 and 80 they began the first "
        "great workings, open pits and tunnels cut with picks and hammers, with water brought in by leats and tanks to scour "
        "away the soil and wash the crushed ore. Their pick-marks can still be seen.[[cite:g43-nt-dolaucothi,g03-imperial-dolau]]",
        "A Roman road ran south from the settlement at Pumsaint towards Llandovery, the town where Llywelyn would give his "
        "life.[[cite:g43-coflein-pumsaint]] Men came back to the gold of Caeo again and again: in 1797 a farmer ploughing near "
        "the mines turned up a hoard of gold ornaments, among them part of a Roman bracelet with serpent heads, now in the "
        "British Museum, and the last mining ended in October 1938. In 1940 the mines were given to the National Trust, which "
        "shows visitors the old workings today.[[cite:g43-nt-dolaucothi,g03-imperial-dolau]]",
        "This was Llywelyn’s country: an old church and older stones, gold-bearing hills, fairs and trout streams, and a road "
        "running down through the valley to Llandovery. It was a good country for a generous man to keep house in, and that is "
        "exactly how the records remember him.[[cite:t2c-lewis-cayo,g46-usk-caeo]]",

        "## A House of the Lords of Caeo",
        "Llywelyn came of a family that had held land in Caeo for generations. The pedigrees of the Welsh gentry were taken down "
        "between 1586 and 1613 by Lewys Dwnn, deputy herald for Wales, and his pedigree of the lords of Caeo and Cilycwm begins "
        "with ‘Sulyf King of Dyved’, Selyf, King of Dyfed. It comes down through Cydifor, ‘Lord of Caeo and Cilycwm’, and "
        "Gruffudd, ‘Lord of Caeo and Cilycwm’, to Meurig Goch, ‘Lord of Caeo’.[[cite:lf-dwnn-caeo]]",
        "Lower down the same pedigree are a Gwilym ‘of Caeo, esquire’, and a Morgan, of whom Dwnn wrote in Cymraeg: ‘Y Morgan "
        "yma yn niwedd ei oes aeth yn Abad Ystradflur’, this Morgan at the end of his life became abbot of Strata Florida. The "
        "house of Caeo, in other words, gave the Welsh Church one of its abbots at the very abbey where the princes of the south "
        "lay buried.[[cite:lf-dwnn-caeo,f20a-bradley-1401]]",
        "There is a quiet link between that book and the town where Llywelyn died. When Dwnn’s pedigrees were at last printed, "
        "in 1846, edited by Sir Samuel Rush Meyrick for the Welsh MSS. Society, they were printed and published at Llandovery "
        "by William Rees. The record of the house of Caeo came off the press a short walk from the castle where Llywelyn gave "
        "his life.[[cite:lf-dwnn-caeo]]",
        "Men of this rank were the uchelwyr, the Welsh gentry of Deheubarth: landowners who held the old lordships under the "
        "English crown after 1282, who kept the laws and customs of their people, and whose halls were the homes of Welsh "
        "poetry and Welsh hospitality. Adam of Usk, writing in Latin, gave Llywelyn the words that fit that rank exactly: ‘vir "
        "multum nobilis et dapsilis’, a man of very gentle birth and very generous.[[cite:t2c-usk-1401,adam-usk]]",
        "Adam placed Llywelyn’s home at Cayo ‘in the county of Cardigan’, though Caeo lies in Carmarthenshire, on the hills that "
        "look over towards Cardiganshire. To a chronicler writing far away in Usk, the whole upland between the Tywi and the "
        "Teifi was one country, and the slip shows how far Llywelyn’s name had travelled.[[cite:t2c-usk-1401,t2c-lewis-cayo]]",

        "## Sixteen Tuns of Wine",
        "Of all the details Adam wrote down, one has stayed in every telling since. Llywelyn, he says, ‘yearly used sixteen "
        "tuns of wine in his household’. In Adam’s Latin it is ‘sexdecem dolia vini’, sixteen great casks of wine a "
        "year.[[cite:g46-usk-caeo,t2c-usk-1401]]",
        "That was not the wine of a quiet household. It was the wine of a great hall, where the door stood open to kinsmen, "
        "neighbours, travellers and poets, and where a guest was never sent away thirsty. A. G. Bradley, who wrote the life of "
        "Owain Glyndŵr in 1901, put it well: Llywelyn’s ‘position, we are told, was so considerable that he consumed in his "
        "house no less than sixteen casks of wine a year; but his patriotism rose superior to his rank and comforts’.[[cite:lf-brad-1401]]",
        "James Hamilton Wylie, the historian of Henry IV’s reign, thought of Chaucer when he read Adam’s words. Llywelyn’s "
        "importance, he wrote, could be measured by the wine drunk in his house every year, so that, like the Franklin in the "
        "Canterbury Tales, ‘a bettre envyned man was nowhere noon’: there was no better-wined man anywhere.[[cite:lf-wylie-1401]]",
        "For the Cymry (the Welsh) an open table was a matter of honour. The poets measured a lord by his generosity, and a "
        "gentleman who kept such a house was a pillar of his whole district. That is the picture Adam leaves of Llywelyn: not a "
        "soldier or a rebel captain, but a generous and settled gentleman with everything to lose.[[cite:g46-usk-caeo,t2c-usk-1401]]",
        "That is what makes the rest of his story so moving. When Owain’s rising came to the south, Llywelyn had a hall, lands, "
        "wine, sons and a good name. He put all of them in the scales for Owain, and he did not take them out again.[[cite:f20a-bradley-1401]]",

        "## Owain’s Rising Comes South",
        "Owain Glyndŵr’s rising had begun in the north-east. On 16 September 1400 he was proclaimed Prince of Wales at "
        "Glyndyfrdwy, and two days later he and his men struck their first blow, at Ruthin, the town of his neighbour and "
        "enemy Reginald de Grey.[[cite:g31-ogs-1400]]",
        "In the summer of 1401 Owain carried the rising south. He crossed the Dovey and raised his standard on Pumlumon, a "
        "position, Bradley wrote, ‘midway between North and South Wales, within sight of the sea’, and within striking distance "
        "of Carmarthen and Brecknock. South Wales had shown little sign of moving until then, but now ‘there was no lack of "
        "response’, and the common people rose on every side.[[cite:lf-brad-1401]]",
        "On Mynydd Hyddgen, among the Pumlumon hills, some fifteen hundred men from the Flemish settlements of the south-west "
        "came upon Owain with fewer than five hundred around him. Surrounded by three times his own number, Owain put himself at "
        "the head of his men and attacked with such fury that he and most of his band broke out, leaving two hundred of the "
        "enemy on the mountain. That one feat of arms, Bradley wrote, was ‘worth five thousand men to Owen’.[[cite:lf-brad-1401]]",
        "By the autumn, Adam of Usk wrote, ‘all North Wales and Cardigan and Powis’ were siding with Owain. Wylie adds that "
        "Lampeter was burnt and that everywhere the English were attacked in their towns and castles. Lampeter lies at the far "
        "end of the very road that runs through Caeo from Llandovery: the rising had reached Llywelyn’s "
        "door.[[cite:f20a-usk-1401,lf-wylie-1401,t2c-lewis-cayo]]",
        "In Ystrad Tywi, the old heartland of the princes of Deheubarth, men now had to choose. Llywelyn chose without "
        "hesitation, and so did his family: two of his sons went to serve in Owain’s army, out in the mountains with their "
        "prince.[[cite:f20a-bradley-1401,lf-wylie-1401]]",

        "## The King Comes West",
        "The news brought Henry IV west once more. On 30 August 1401 the Prince of Wales was "
        "ordered to march at once with the men of Gloucester, Hereford, Shropshire and Worcester, and on 18 September "
        "proclamations went out to the sheriffs of twenty-two counties, calling every knight, esquire and longbowman who owed "
        "service to meet the king at Worcester by 2 October. On the first day of October the king rode into Worcester, and "
        "with his son beside him he led a very large army into Wales.[[cite:lf-wylie-1401,f20a-bradley-1401]]",
        "The prince who rode with him, the future Henry V, was then fourteen years old. The army found a land already stripped: "
        "the grain-fields bare and the pastures empty of cattle and sheep."
        "[[cite:lf-wylie-1401,f20a-bradley-1401]]",
        "The army swept round the western edge of the mountains and down into Cardiganshire, and the king halted at the abbey "
        "of Strata Florida. Adam of Usk tells what his men did there. The king was lodged in the abbey, and his soldiers used its "
        "church and choir, right up to the high altar, as a stable, and took even the patens. More than a thousand children of "
        "both sexes, Adam says, were carried off into England to be servants.[[cite:f20a-bradley-1401,f20a-usk-1401]]",
        "Strata Florida was no ordinary house. It had shared in making and keeping the records of the princes of Wales, and "
        "under its forty yew trees lay the bones of eleven Welsh princes of the twelfth and thirteenth centuries, and perhaps "
        "those of Dafydd ap Gwilym, the greatest poet of his age. Wylie adds that the abbey lay desolate for six months, its "
        "charities stopped, until in the spring of 1402 the king took it into his own hands to restore its "
        "services.[[cite:f20a-bradley-1401,lf-wylie-1401]]",
        "Yet for all the harm the army did, it could not do the one thing it had come for. Everywhere the ruin went on "
        "unopposed, Wylie wrote, ‘and Owen was nowhere to be found’.[[cite:lf-wylie-1401]]",

        "## The Wrong Road",
        "Owain would not fight on the king’s terms. Like the Scots the year before, Wylie wrote, ‘he played a waiting game, "
        "retiring always to the mountains’, falling on stragglers. Bradley tells how Owain’s men harried the flanks, the rear and "
        "the outposts of the royal army and cut off its supplies, leaving hunger to do the rest, for hunger would win for him "
        "within a few days what no battle could.[[cite:lf-wylie-1401,f20a-bradley-1401]]",
        "It was then that Llywelyn ap Gruffudd Fychan of Caeo came forward. He offered to guide the king’s troops to a place "
        "where they might hope to take Owain. Instead, Bradley wrote, he ‘deliberately misled them, to their great "
        "cost’.[[cite:f20a-bradley-1401,lf-wylie-1401]]",
        "In the hills of Cantref Mawr the stranger has no road but the one he is shown. Llywelyn knew every valley and every "
        "pass, and he used that knowledge for Owain. When the English troops came into the district looking for Owain’s army, "
        "he led them the wrong way, and so bought time for Owain to get clear.[[cite:g31-natgeo-caeo,g03-tel-caeo]]",
        "How long the false trail ran no record says. Wylie reckoned that the whole expedition was ‘nothing but a demonstration "
        "of force’, and that after about a week of wasted effort the army turned for home, beaten by weather and weariness in a "
        "bleak and empty country. Every day that Llywelyn kept the king’s men looking the wrong way was a day in which Owain "
        "could move.[[cite:lf-wylie-1401]]",
        "Then Llywelyn did something braver still. He did not slip away or plead that he had lost the road. He declared "
        "openly that he had two sons serving with Owain, and that his heart was with them and with their leader. Wylie, reading "
        "the same old records, says simply that he ‘gloried in his success’.[[cite:f20a-bradley-1401,lf-wylie-1401]]",
        "He knew what it would cost him. He could have taken the king’s side, as some of the gentry did that year, and kept his "
        "hall, his lands and his sixteen tuns of wine. He chose Owain, and he chose him in front of the king’s own "
        "captains.[[cite:lf-brad-1401,f20a-bradley-1401]]",

        "## Llandovery, 9 October 1401",
        "The king brought Llywelyn to Llandovery. The town takes its Welsh name from its setting: its first castle stood near "
        "the meeting of many streams, not far from the church of St Dingad, and so the place was called Llanamddyfri, the "
        "church amid the waters. The castle stands on a natural rock above the river, and Henry IV had been there once "
        "before, in 1400.[[cite:f22b-lloyd2-llandovery,lp-llanymddyfri-cadw]]",
        "Llywelyn was not the first Cymro to give his strength at Llandovery. In 1116 Gruffudd ap Rhys, the father of the Lord "
        "Rhys, came against the castle, burned its outer ward and broke part of its garrison. In 1158 the Lord Rhys himself won "
        "it, and in the next century it passed again and again between the princes of his house. The town where Llywelyn would "
        "die for Owain had been fought over by the princes of Deheubarth for nearly three hundred years.[[cite:f29a-lewis-llandovery,f22b-lloyd2-llandovery]]",
        "There, on 9 October 1401, the feast of St Denis, Llywelyn was put to death, ‘in the presence of the king and his eldest "
        "son, and by his command’. Adam of Usk gives the reason in a few plain words: it was ‘because he was well disposed to the "
        "said Owen’.[[cite:g46-usk-caeo,lf-usk-1401]]",
        "He suffered the full penalty that the law of the time kept for treason, before the king’s eyes. He did not save "
        "himself by giving up his prince. Bradley, writing five hundred years later, said that he met the executioner bravely "
        "and ‘proved himself thereby to be a hero’.[[cite:g03-tel-caeo,lf-brad-1401]]",
        "Adam himself counted Llywelyn ‘among those slain by the above inroad of the English’, among the people who fell to the "
        "king’s march through Wales that autumn. To the chronicler from Usk, he was not a criminal brought to justice but one of "
        "the war’s noble dead.[[cite:lf-usk-1401]]",
        "One small question hangs over Adam’s Latin. He wrote that the sentence was carried out ‘cum filio suo primogenito’, "
        "with his eldest son. Edward Maunde Thompson, who edited the chronicle in 1904, noted that the words might more strictly "
        "mean the eldest son of the man who suffered, but he thought Adam meant the king’s own eldest son, the Prince of Wales, "
        "who was with his father in Wales that October.[[cite:t2c-usk-1401]]",
        "Adam wrote the name of the town as Lanamthryvry, a Latin spelling of Llanymddyfri, and Thompson’s edition prints the "
        "Latin and an English translation side by side, so that anyone can still read the chronicler’s own words about "
        "Llywelyn.[[cite:t2c-usk-1401]]",

        "## The Sons Who Rode With Owain",
        "Llywelyn’s two sons were not at Llandovery that day. They were in the mountains with Owain, and it was for them, and "
        "for the prince they served, that their father had led the king’s army astray.[[cite:lf-wylie-1401,f20a-bradley-1401]]",
        "The old records do not give their names in the story of 1401. Dwnn’s pedigree of the lords of Caeo, taken down nearly "
        "two centuries later, names a Gwilym of Caeo, esquire, and a Morgan who, at the end of his life, became abbot of Strata "
        "Florida.[[cite:lf-dwnn-caeo]]",
        "If that Morgan was of Llywelyn’s own blood, there is a fine justice in it. The abbey where the king had stabled his "
        "horses in 1401 came, in time, to be ruled by a son of the house of Caeo. The pedigree does not tell his deeds, but it "
        "shows that the house Llywelyn died for went on.[[cite:lf-dwnn-caeo,f20a-usk-1401]]",
        "What the sons owed their father is plain enough. By naming them openly before the king’s captains, he set his whole "
        "family on Owain’s side for all to see, and by dying without betraying their leader, he gave them a name to be proud "
        "of.[[cite:f20a-bradley-1401]]",

        "## What Followed in the Rising",
        "Llywelyn’s sacrifice was not in vain. Adam of Usk records that Owain did the English no small hurt that autumn, slaying "
        "many of them and carrying off the arms, horses and tents of the king’s eldest son, the Prince of Wales, and of other "
        "lords, which he bore away to his mountain strongholds in Eryri.[[cite:f20a-usk-1401]]",
        "The king could not stay. Winter was coming, and no English army could winter in the mountains of Wales. The army "
        "struck across to the upper Severn, reached Mochdre in Montgomeryshire on 13 October, and by the 15th the king was back "
        "in Shrewsbury, less than a week after Llywelyn’s death.[[cite:lf-wylie-1401]]",
        "Before he went home the king had to make terms with the country he had failed to crush. The men of Cardiganshire who "
        "had risen were allowed to buy back their lands, and as a sign of the king’s favour they were allowed to keep their own "
        "Welsh language. Throughout Wales, Adam wrote, the strongholds were repaired in their walls and ditches, and the castles "
        "of Brecon, Llandovery and Carmarthen were strengthened as a second line of defence.[[cite:lf-wylie-1401,t2c-usk-1401]]",
        "Owain was not cowed at all. On 2 November, the day after All Hallows, he came before Caernarfon with a great host and "
        "unfurled his standard there: a golden dragon on a white field.[[cite:t2c-usk-1401]] Within a month of Llywelyn’s "
        "death, the prince he had died to save was flying the dragon of Wales.",
        "Nor did Llandovery stay in the king’s hands for long. By the opening of 1403, Bradley wrote, Llandovery in the Vale of "
        "Tywi had been taken, and the great castle of Dinefwr, the old royal seat of the princes of the south, was in "
        "difficulties.[[cite:t2c-brad-1403b]]",
        "That July, John Faireford, the king’s receiver at Brecon, wrote in alarm that Owain was at Llandovery, that the men of "
        "the castle were his, and that his soldiers lay all around it at their ease. All the gentry of Carmarthenshire, he said, "
        "had risen for Owain.[[cite:t2c-brad-1403]] Less than two years after Llywelyn led the king’s army the wrong way, "
        "Owain’s men were camped beneath the castle where he had died, and the gentry of his own county had followed where he "
        "led.",
        "When the king came back to the south that September, he had to order food to be shipped from Bristol to his "
        "hard-pressed castles, Llandovery among them, and in 1404 Lord Audley was holding it for him.[[cite:t2c-brad-1403b]] "
        "The war that Llywelyn had helped to keep alive in 1401 was now being fought at the gates of his own town.",

        "## Remembering Llywelyn",
        "For centuries Llywelyn was remembered chiefly through Adam’s few lines of Latin. When Bradley wrote his life of Owain "
        "in 1901 he called Llywelyn ‘this gallant old patriot’, ‘a hero, whose name, one is glad to think, has been rescued from "
        "oblivion’.[[cite:f20a-bradley-1401,lf-brad-1401]]",
        "Llandovery did more than rescue his name. In 1998 a campaign began to give Llywelyn ap Gruffudd Fychan, ‘one of "
        "Llandovery’s greatest heroes’, a fitting memorial, and the Arts Council of Wales paid for the statue. When it was "
        "unveiled on the castle mound on 6 October 2001, more than two thousand people came to see "
        "it.[[cite:g03-bbc-caeo-memorial]]",
        "The statue was designed and made by the brothers Toby and Gideon Petersen and raised for the six hundredth anniversary "
        "of his death. It is a helmeted figure in stainless steel, standing on a seventeen-ton boulder on the castle mound, "
        "looking out over the place where he died for Owain.[[cite:g03-tel-caeo,g31-natgeo-caeo]]",
        "The castle behind him still stands on its rock: a great D-shaped tower and part of a twin-towered gatehouse of the late "
        "thirteenth century, listed Grade II*. The same castle that the Lord Rhys won, and that Owain’s men camped beneath in "
        "1403, is now Llywelyn’s own.[[cite:lp-llanymddyfri-cadw,lp-llanymddyfri-coflein]]",
        "When the statue went up, The Telegraph greeted it under the headline ‘Welsh Braveheart walks tall again’, setting "
        "Llywelyn beside William Wallace of Scotland. It is a comparison people still make, and it is a fair one: each was a man "
        "who would not abandon his own country’s cause, and each was put to death by an English king for it.[[cite:g03-tel-caeo]]",
        "So the story that Adam of Usk set down in a few lines has come full circle. The gentleman of Caeo who kept an open "
        "door, led a king astray for his prince and named his sons without fear now stands in steel above the town that once "
        "held his name only in the records of his enemies. Every year people stop beneath him, read his name, and remember "
        "what he gave.[[cite:g03-bbc-caeo-memorial,g03-tel-caeo]]",
    ],
    cy=[
        "Roedd Llywelyn ap Gruffudd Fychan o Gaeo yn uchelwr cyfoethog a hael o fryniau Sir Gaerfyrddin a roddodd ei fywyd "
        "dros Owain Glyndŵr. Ym mis Hydref 1401, pan ddaeth Harri IV i Gymru â byddin fawr i hela Owain, cynigiodd Llywelyn "
        "dywys gwŷr y brenin ato, ac yn lle hynny eu harwain ar gyfeiliorn. Am hynny fe’i rhoddwyd i farwolaeth yn Llanymddyfri "
        "ar 9 Hydref 1401, gerbron y brenin ei hun, ac ysgrifennodd Adda o Frynbuga ei enw yn ei gronicl fel ‘gŵr bonheddig a "
        "hael’.[[cite:g46-usk-caeo,f20a-bradley-1401,g31-natgeo-caeo]]",
        "|| Bu farw | 9 Hydref 1401, Llanymddyfri",
        "|| Cartref | Caeo, Sir Gaerfyrddin",
        "|| Ei gofio | Cerflun ar domen y castell yn Llanymddyfri",
        "Dim ond mewn ychydig linellau o’r hen gofnodion yr adroddir ei hanes cyfan, ond mae pob un o’r llinellau hynny’n werth "
        "eu darllen yn araf. I ddeall yr hyn a roddodd, mae’n well dechrau lle dechreuodd yntau: ym mhlwyf mynyddig Caeo, lle mae "
        "Cothi a Thwrch yn cwrdd, yng nghanol hen wlad Gymreig y Cantref Mawr, gwlad a fagodd dywysogion ac a gadwodd ei "
        "ffyrdd ei hun ymhell cyn codi baner Owain.[[cite:t2c-lewis-cayo,lf-lloyd-caeo]]",

        "## Caeo yn y Cantref Mawr",
        "Y Cantref Mawr oedd y wlad fryniog eang sy’n gorwedd i’r gogledd ac i’r gorllewin o afon Tywi. Ysgrifennodd J. E. "
        "Lloyd, hanesydd mawr Cymru’r Oesoedd Canol, i’r Cantref Mawr gael mwy o ryddid yn y ddeuddegfed ganrif nag unrhyw ran "
        "arall o Dde Cymru. Rhoddai ei glynnoedd coediog a’i rhostiroedd unig le, meddai, i fywyd a luniwyd yn ôl delfrydau "
        "Cymreig, tra oedd y tiroedd isel o’i gwmpas yn nwylo arglwyddi Normanaidd a’u cestyll.[[cite:lf-lloyd-caeo]]",
        "Roedd Caeo yn un o gymydau, neu arglwyddiaethau bychain, y Cantref Mawr, ac roedd yn cynnwys dyffryn uchaf afon Cothi. "
        "Ym mlynyddoedd olaf teyrnasiad Harri I gwnaeth Gruffudd ap Rhys, etifedd hen frenhinoedd Deheubarth, ei gartref yno "
        "gyda’i wraig Gwenllian, merch Gruffudd ap Cynan o Wynedd. Ganwyd pedwar mab iddynt yng Nghaeo: Maredudd, Rhys, Morgan a "
        "Maelgwn. Bu’r ail ohonynt, meddai Lloyd, fyw’n hir ac yn ogoneddus. Ef oedd Rhys ap Gruffudd, yr Arglwydd Rhys, y "
        "tywysog mwyaf a fu gan y De erioed, ac felly roedd gwlad tadau Llywelyn hefyd yn grud i’r Arglwydd "
        "Rhys.[[cite:lf-lloyd-caeo]]",
        "Roedd bryniau Caeo yn gaer hefyd. Pan ymdeithiodd pum iarll o Loegr gyda’i gilydd i’r Cantref Mawr yn nheyrnasiad "
        "Harri II i hela’r Arglwydd Rhys o’i gadarnle, methiant amlwg fu’r cynnig, yng ngeiriau Lloyd, ac ni wnaeth ond dangos "
        "dewrder mawr y tywysog a chryfder ei safle. Ddwy ganrif a hanner yn ddiweddarach byddai byddin brenin arall yn dod i’r "
        "un bryniau yn chwilio am dywysog Cymreig arall, ac yn darganfod bod pobl y Cantref Mawr yn dal i wybod sut i gadw "
        "cyfrinach.[[cite:lf-lloyd-caeo,f20a-bradley-1401]]",

        "## Plwyf Cynwyl Gaio",
        "Disgrifiodd Samuel Lewis blwyf Llywelyn yn 1849 dan ei enw arall, Cynwyl Gaio. Mae tua wyth milltir i’r "
        "gogledd-orllewin o Lanymddyfri, ar y ffordd o Lanymddyfri i Lanbedr Pont Steffan, lle mae afonydd Cothi a Thwrch yn "
        "cwrdd. Tybiai Lewis fod y lle unwaith yn bwysicach nag ydoedd yn ei ddydd ef. Mewn hen ysgrifau fe’i gelwid yn Gaer "
        "Gaio, ac yn ôl hen draddodiad codasai’r Rhufeiniaid dref o frics yno, a gofir yn Gymraeg fel Y Dref Goch yn "
        "Neheubarth.[[cite:t2c-lewis-cayo]]",
        "Cysegrwyd eglwys y plwyf i Sant Cynwyl. Mae’n adeilad eang â thŵr sgwâr bylchog, mor fawr nes i rai gredu i fynachlog "
        "sefyll wrth ei hochr unwaith. Yn yr Oesoedd Canol roedd capeli anwes hefyd, yng Nghwrt-y-cadno, Henllan, Llandre a "
        "Phumsaint, er nad oedd yr un ohonynt ar ôl erbyn amser Lewis. Cynhelid tair ffair y flwyddyn yn y plwyf, ar 30 Mai, 21 "
        "Awst a 6 Hydref, roedd Cothi’n afon frithyll ragorol, a Phumsaint, gyda’i thafarn, a gyfrifid y man pysgota gorau yn y "
        "rhan honno o Gymru.[[cite:t2c-lewis-cayo]]",
        "Roedd ffydd y fro hon yn hen iawn. Safai dau faen hynafol unwaith ym Mhant-y-polion yn y plwyf, a chludwyd hwy i "
        "Ddolaucothi i’w cadw’n ddiogel. Mae un yn dwyn dwy linell o bennill Lladin er cof am ŵr o’r enw Paulinus, sy’n dechrau "
        "‘Servator fidei, patriaeque semper amator’, ceidwad y ffydd a charwr ei wlad bob amser. Yn 1919 fe’i rhoddwyd i "
        "Amgueddfa Sir Gaerfyrddin.[[cite:t2c-lewis-cayo,st-paulinus]] Gallai’r geiriau hynny, a naddwyd mewn carreg yng Nghaeo "
        "ganrifoedd cyn geni Llywelyn, fod wedi’u hysgrifennu amdano ef.",
        "Mae Caeo yn dal trysor na cheir mo’i debyg yn unman arall ym Mhrydain: Dolaucothi, ger Pumsaint, yr unig fwynglawdd aur "
        "Rhufeinig y gwyddys amdano yn yr ynys. Cododd y Rhufeiniaid gaer lle saif Pumsaint heddiw tua 70 OC, a rhwng 70 ac 80 "
        "OC dechreuasant y gweithfeydd mawr cyntaf, pyllau agored a thwneli a naddwyd â chaib a morthwyl, gyda dŵr yn dod drwy "
        "ffosydd a thanciau i sgwrio’r pridd ymaith a golchi’r mwyn mâl. Gellir gweld ôl eu ceibiau o "
        "hyd.[[cite:g43-nt-dolaucothi,g03-imperial-dolau]]",
        "Rhedai ffordd Rufeinig tua’r de o’r anheddiad ym Mhumsaint i gyfeiriad Llanymddyfri, y dref lle byddai Llywelyn yn "
        "rhoi ei fywyd.[[cite:g43-coflein-pumsaint]] Daeth pobl yn ôl at aur Caeo dro ar ôl tro: yn 1797 trodd ffermwr a oedd "
        "yn aredig ger y mwynfeydd gelc o dlysau aur i’r golwg, yn eu plith ran o freichled Rufeinig â phennau seirff, sydd "
        "bellach yn yr Amgueddfa Brydeinig, a daeth y cloddio olaf i ben ym mis Hydref 1938. Yn 1940 rhoddwyd y mwynfeydd i’r "
        "Ymddiriedolaeth Genedlaethol, sy’n dangos yr hen weithfeydd i ymwelwyr heddiw.[[cite:g43-nt-dolaucothi,g03-imperial-dolau]]",
        "Dyma wlad Llywelyn: hen eglwys a meini hŷn, bryniau a’u haur, ffeiriau ac afonydd brithyll, a ffordd yn rhedeg i lawr "
        "drwy’r dyffryn i Lanymddyfri. Roedd yn wlad dda i ŵr hael gadw tŷ ynddi, a dyna’n union sut mae’r cofnodion yn ei "
        "gofio.[[cite:t2c-lewis-cayo,g46-usk-caeo]]",

        "## Tŷ o arglwyddi Caeo",
        "Daeth Llywelyn o deulu a fu’n dal tir yng Nghaeo ers cenedlaethau. Cofnodwyd achau uchelwyr Cymru rhwng 1586 a 1613 "
        "gan Lewys Dwnn, dirprwy herodr Cymru, ac mae ei ach i arglwyddi Caeo a Chilycwm yn dechrau gyda ‘Sulyf King of "
        "Dyved’, Selyf, Brenin Dyfed. Daw i lawr drwy Gydifor, ‘arglwydd Caeo a Chilycwm’, a Gruffudd, ‘arglwydd Caeo a "
        "Chilycwm’, at Feurig Goch, ‘arglwydd Caeo’.[[cite:lf-dwnn-caeo]]",
        "Yn is i lawr yn yr un ach mae Gwilym ‘o Gaeo, yswain’, a Morgan, yr ysgrifennodd Dwnn amdano yn Gymraeg: ‘Y Morgan "
        "yma yn niwedd ei oes aeth yn Abad Ystradflur’. Rhoddodd tŷ Caeo, mewn geiriau eraill, un o’i habadau i’r Eglwys yng "
        "Nghymru, yn yr union abaty lle gorweddai tywysogion y De.[[cite:lf-dwnn-caeo,f20a-bradley-1401]]",
        "Mae cysylltiad tawel rhwng y llyfr hwnnw a’r dref lle bu farw Llywelyn. Pan argraffwyd achau Dwnn o’r diwedd, yn 1846, "
        "wedi’u golygu gan Syr Samuel Rush Meyrick dros Gymdeithas y Llawysgrifau Cymreig, fe’u hargraffwyd a’u cyhoeddi yn "
        "Llanymddyfri gan William Rees. Daeth cofnod tŷ Caeo o’r wasg dafliad carreg o’r castell lle rhoddodd Llywelyn ei "
        "fywyd.[[cite:lf-dwnn-caeo]]",
        "Gwŷr o’r radd hon oedd yr uchelwyr, bonedd Cymreig Deheubarth: tirfeddianwyr a ddaliai’r hen arglwyddiaethau dan "
        "goron Lloegr wedi 1282, a gadwai gyfreithiau ac arferion eu pobl, ac yr oedd eu neuaddau’n gartref i farddoniaeth "
        "Gymraeg ac i letygarwch Cymreig. Rhoddodd Adda o Frynbuga, gan ysgrifennu yn Lladin, i Lywelyn y geiriau sy’n gweddu’n "
        "union i’r radd honno: ‘vir multum nobilis et dapsilis’, gŵr o dras fonheddig iawn a hael iawn.[[cite:t2c-usk-1401,adam-usk]]",
        "Rhoddodd Adda gartref Llywelyn yng Nghaeo ‘yn sir Aberteifi’, er bod Caeo yn Sir Gaerfyrddin, ar y bryniau sy’n edrych "
        "draw tuag at Geredigion. I groniclydd a ysgrifennai ymhell i ffwrdd ym Mrynbuga, un wlad oedd yr ucheldir cyfan rhwng "
        "Tywi a Theifi, ac mae’r llithriad yn dangos pa mor bell yr oedd enw Llywelyn wedi teithio.[[cite:t2c-usk-1401,t2c-lewis-cayo]]",

        "## Un dunnell ar bymtheg o win",
        "O’r holl fanylion a gofnododd Adda, mae un wedi aros ym mhob adroddiad ers hynny. Defnyddiai Llywelyn, meddai, un "
        "dunnell ar bymtheg o win bob blwyddyn ar ei aelwyd. Yn Lladin Adda mae’n ‘sexdecem dolia vini’, un gasgen fawr ar "
        "bymtheg o win y flwyddyn.[[cite:g46-usk-caeo,t2c-usk-1401]]",
        "Nid gwin tŷ tawel oedd hwnnw. Gwin neuadd fawr ydoedd, lle safai’r drws yn agored i geraint, cymdogion, teithwyr a "
        "beirdd, ac na throid gwestai byth ymaith yn sychedig. Dywedodd A. G. Bradley, a ysgrifennodd hanes Owain Glyndŵr yn "
        "1901, yn dda: roedd safle Llywelyn mor fawr nes yfed un gasgen ar bymtheg o win y flwyddyn yn ei dŷ, ond roedd ei "
        "wladgarwch yn uwch na’i safle a’i gysuron.[[cite:lf-brad-1401]]",
        "Meddyliodd James Hamilton Wylie, hanesydd teyrnasiad Harri IV, am Chaucer pan ddarllenodd eiriau Adda. Gellid mesur "
        "pwysigrwydd Llywelyn, meddai, wrth y gwin a yfid yn ei dŷ bob blwyddyn, fel mai amdano ef, fel am y Rhydd-ddeiliad yn "
        "y Canterbury Tales, y gellid dweud ‘a bettre envyned man was nowhere noon’: nid oedd gŵr â gwell gwin yn unman.[[cite:lf-wylie-1401]]",
        "I’r Cymry roedd bwrdd agored yn fater o anrhydedd. Mesurai’r beirdd arglwydd wrth ei haelioni, ac roedd uchelwr a "
        "gadwai dŷ felly yn golofn i’w fro gyfan. Dyna’r darlun o Lywelyn a adawodd Adda: nid milwr na chapten gwrthryfel, ond "
        "uchelwr hael a sefydlog a chanddo bopeth i’w golli.[[cite:g46-usk-caeo,t2c-usk-1401]]",
        "Dyna sy’n gwneud gweddill ei hanes mor deimladwy. Pan ddaeth gwrthryfel Owain i’r De, roedd gan Lywelyn neuadd, "
        "tiroedd, gwin, meibion ac enw da. Rhoddodd y cyfan yn y glorian dros Owain, ac ni thynnodd mohonynt yn ôl.[[cite:f20a-bradley-1401]]",

        "## Gwrthryfel Owain yn dod i’r De",
        "Yn y gogledd-ddwyrain y dechreuodd gwrthryfel Owain Glyndŵr. Ar 16 Medi 1400 cyhoeddwyd ef yn Dywysog Cymru yng "
        "Nglyndyfrdwy, a deuddydd yn ddiweddarach trawodd ef a’i wŷr eu hergyd gyntaf, yn Rhuthun, tref ei gymydog a’i elyn "
        "Reginald de Grey.[[cite:g31-ogs-1400]]",
        "Yn haf 1401 dygodd Owain y gwrthryfel i’r De. Croesodd afon Dyfi a chodi’i faner ar Bumlumon, safle, meddai Bradley, "
        "hanner ffordd rhwng y Gogledd a’r De, o fewn golwg y môr, ac o fewn cyrraedd Caerfyrddin a Brycheiniog. Ychydig o "
        "arwydd symud a fu yn y De cyn hynny, ond yn awr nid oedd prinder ymateb, a chododd y werin ar bob llaw.[[cite:lf-brad-1401]]",
        "Ar Fynydd Hyddgen, ymhlith bryniau Pumlumon, daeth tua mil a hanner o wŷr o drefedigaethau Fflemaidd y de-orllewin ar "
        "warthaf Owain a llai na phum cant o’i gwmpas. Ac yntau wedi’i amgylchynu gan dair gwaith ei nifer ei hun, rhoddodd "
        "Owain ei hun ar flaen ei wŷr ac ymosod mor ffyrnig nes iddo ef a’r rhan fwyaf o’i fintai dorri allan, gan adael dau "
        "gant o’r gelyn ar y mynydd. Roedd y gamp honno, meddai Bradley, yn werth pum mil o wŷr i Owain.[[cite:lf-brad-1401]]",
        "Erbyn yr hydref, ysgrifennodd Adda o Frynbuga, roedd Gogledd Cymru gyfan, Ceredigion a Phowys o blaid Owain. Ychwanega "
        "Wylie i Lanbedr Pont Steffan gael ei llosgi ac i’r Saeson gael eu taro ym mhobman yn eu trefi a’u cestyll. Mae "
        "Llanbedr ym mhen draw’r union ffordd sy’n rhedeg drwy Gaeo o Lanymddyfri: roedd y gwrthryfel wedi cyrraedd drws "
        "Llywelyn.[[cite:f20a-usk-1401,lf-wylie-1401,t2c-lewis-cayo]]",
        "Yn Ystrad Tywi, hen berfeddwlad tywysogion Deheubarth, roedd rhaid i ddynion ddewis yn awr. Dewisodd Llywelyn heb "
        "betruso, a’i deulu hefyd: aeth dau o’i feibion i wasanaethu ym myddin Owain, allan yn y mynyddoedd gyda’u "
        "tywysog.[[cite:f20a-bradley-1401,lf-wylie-1401]]",

        "## Y brenin yn dod i’r gorllewin",
        "Daeth y newyddion â Harri IV tua’r gorllewin unwaith eto. Ar 30 Awst 1401 gorchmynnwyd i Dywysog "
        "Cymru ymdeithio ar unwaith gyda gwŷr Caerloyw, Henffordd, Swydd Amwythig a Chaerwrangon, ac ar 18 Medi aeth "
        "cyhoeddiadau at siryfion dwy sir ar hugain, yn galw pob marchog, yswain a saethwr bwa hir a oedd mewn dyled gwasanaeth "
        "i gwrdd â’r brenin yng Nghaerwrangon erbyn 2 Hydref. Ar ddiwrnod cyntaf Hydref marchogodd y brenin i Gaerwrangon, a "
        "chyda’i fab wrth ei ochr arweiniodd fyddin fawr iawn i Gymru.[[cite:lf-wylie-1401,f20a-bradley-1401]]",
        "Pedair ar ddeg oed oedd y tywysog a farchogai gydag ef, Harri V yn y dyfodol. Cafodd y fyddin wlad wedi’i hysbeilio "
        "eisoes: y caeau ŷd yn llwm a’r porfeydd heb wartheg na defaid."
        "[[cite:lf-wylie-1401,f20a-bradley-1401]]",
        "Aeth y fyddin o gwmpas ymyl orllewinol y mynyddoedd ac i lawr i Geredigion, a gorffwysodd y brenin yn abaty Ystrad "
        "Fflur. Mae Adda o Frynbuga yn adrodd beth a wnaeth ei wŷr yno. Lletyai’r brenin yn yr abaty, a defnyddiodd ei filwyr yr "
        "eglwys a’r côr, hyd at yr allor fawr, yn stabl, a dwyn hyd yn oed y patenau. Cludwyd dros fil o blant, yn fechgyn a "
        "merched, i Loegr i fod yn weision, medd Adda.[[cite:f20a-bradley-1401,f20a-usk-1401]]",
        "Nid tŷ cyffredin oedd Ystrad Fflur. Bu ganddo ran mewn llunio a chadw cofnodion tywysogion Cymru, a than ei ddeugain "
        "ywen gorweddai esgyrn un ar ddeg o dywysogion Cymru’r ddeuddegfed a’r drydedd ganrif ar ddeg, ac efallai esgyrn Dafydd "
        "ap Gwilym, bardd mwyaf ei oes. Ychwanega Wylie i’r abaty fod yn anghyfannedd am chwe mis, a’i elusennau wedi peidio, "
        "nes i’r brenin, yng ngwanwyn 1402, ei gymryd i’w law ei hun i adfer ei wasanaethau.[[cite:f20a-bradley-1401,lf-wylie-1401]]",
        "Ac eto, er yr holl niwed a wnaeth y fyddin, ni allai wneud yr un peth y daethai i’w wneud. Ym mhobman âi’r difrod "
        "rhagddo heb neb i’w wrthsefyll, meddai Wylie, ‘and Owen was nowhere to be found’.[[cite:lf-wylie-1401]]",

        "## Y ffordd anghywir",
        "Ni fynnai Owain ymladd ar delerau’r brenin. Fel yr Albanwyr y flwyddyn cynt, meddai Wylie, chwaraeodd gêm aros, gan "
        "gilio bob tro i’r mynyddoedd a disgyn ar y rhai a lusgai ar ôl. Mae Bradley yn adrodd sut yr ymosododd gwŷr Owain ar "
        "ystlysau, cefn a gwylwyr y fyddin frenhinol a thorri ei chyflenwad, gan adael i newyn wneud y gweddill, oherwydd "
        "byddai newyn yn ennill iddo o fewn ychydig ddyddiau yr hyn na allai unrhyw frwydr.[[cite:lf-wylie-1401,f20a-bradley-1401]]",
        "Bryd hynny y daeth Llywelyn ap Gruffudd Fychan o Gaeo ymlaen. Cynigiodd dywys milwyr y brenin i le y gallent obeithio "
        "dal Owain ynddo. Yn lle hynny, meddai Bradley, fe’u camarweiniodd yn fwriadol, er mawr gost "
        "iddynt.[[cite:f20a-bradley-1401,lf-wylie-1401]]",
        "Ym mryniau’r Cantref Mawr nid oes gan y dieithryn ffordd ond yr un a ddangosir iddo. Adwaenai Llywelyn bob dyffryn a "
        "phob bwlch, a defnyddiodd yr wybodaeth honno dros Owain. Pan ddaeth milwyr Lloegr i’r fro yn chwilio am fyddin Owain, "
        "arweiniodd hwy i’r cyfeiriad anghywir, a thrwy hynny ennill amser i Owain ddianc.[[cite:g31-natgeo-caeo,g03-tel-caeo]]",
        "Ni ddywed yr un cofnod am ba hyd y parhaodd y trywydd ffug. Barnai Wylie nad oedd yr holl ymgyrch yn ddim ond arddangos "
        "grym, ac wedi tua wythnos o ymdrech ofer i’r fyddin droi am adref, wedi’i threchu gan dywydd a blinder mewn gwlad "
        "lom a gwag. Roedd pob diwrnod y cadwai Llywelyn wŷr y brenin yn edrych i’r cyfeiriad anghywir yn ddiwrnod y gallai "
        "Owain symud.[[cite:lf-wylie-1401]]",
        "Yna gwnaeth Llywelyn rywbeth dewrach fyth. Ni sleifiodd ymaith na phledio iddo golli’r ffordd. Datganodd yn agored fod "
        "ganddo ddau fab yn gwasanaethu Owain, a bod ei galon gyda hwy a chyda’u harweinydd. Dywed Wylie, wrth ddarllen yr un "
        "hen gofnodion, yn syml iddo ymfalchïo yn ei lwyddiant.[[cite:f20a-bradley-1401,lf-wylie-1401]]",
        "Gwyddai beth a gostiai hynny iddo. Gallasai fod wedi ochri â’r brenin, fel y gwnaeth rhai o’r uchelwyr y flwyddyn "
        "honno, a chadw’i neuadd, ei diroedd a’i un dunnell ar bymtheg o win. Dewisodd Owain, a’i ddewis gerbron capteiniaid y "
        "brenin ei hun.[[cite:lf-brad-1401,f20a-bradley-1401]]",

        "## Llanymddyfri, 9 Hydref 1401",
        "Dygodd y brenin Llywelyn i Lanymddyfri. Mae’r dref yn cael ei henw o’i safle: safai ei chastell cyntaf ger cymer llawer "
        "o nentydd, heb fod ymhell o eglwys Sant Dingad, ac felly gelwid y lle yn Llanamddyfri, yr eglwys rhwng y dyfroedd. "
        "Saif y castell ar graig naturiol uwchben yr afon, a bu Harri IV yno unwaith o’r blaen, yn "
        "1400.[[cite:f22b-lloyd2-llandovery,lp-llanymddyfri-cadw]]",
        "Nid Llywelyn oedd y Cymro cyntaf i roi ei nerth yn Llanymddyfri. Yn 1116 daeth Gruffudd ap Rhys, tad yr Arglwydd Rhys, "
        "yn erbyn y castell, llosgi ei feili allanol a thorri rhan o’i garsiwn. Yn 1158 enillodd yr Arglwydd Rhys ei hun ef, ac "
        "yn y ganrif ddilynol aeth o law i law dro ar ôl tro rhwng tywysogion ei dŷ. Bu tywysogion Deheubarth yn ymladd am y "
        "dref lle byddai Llywelyn yn marw dros Owain am bron i dri chan mlynedd.[[cite:f29a-lewis-llandovery,f22b-lloyd2-llandovery]]",
        "Yno, ar 9 Hydref 1401, gŵyl Sant Denis, rhoddwyd Llywelyn i farwolaeth, ym mhresenoldeb y brenin a’i fab hynaf, ac ar "
        "ei orchymyn. Mae Adda o Frynbuga yn rhoi’r rheswm mewn ychydig eiriau plaen: am ei fod yn bleidiol i’r Owain "
        "hwnnw.[[cite:g46-usk-caeo,lf-usk-1401]]",
        "Dioddefodd y gosb lawn a gadwai cyfraith yr oes i frad, gerbron llygaid y brenin. Nid achubodd ei hun drwy ildio’i "
        "dywysog. Dywedodd Bradley, gan ysgrifennu bum can mlynedd yn ddiweddarach, iddo wynebu’r dienyddiwr yn ddewr a "
        "phrofi’i hun drwy hynny’n arwr.[[cite:g03-tel-caeo,lf-brad-1401]]",
        "Cyfrifai Adda ei hun Lywelyn ymhlith y rhai a laddwyd gan gyrch y Saeson, ymysg y bobl a gwympodd yn ymdaith y brenin "
        "drwy Gymru’r hydref hwnnw. I’r croniclydd o Frynbuga, nid troseddwr a ddygwyd i gyfiawnder ydoedd, ond un o "
        "feirw bonheddig y rhyfel.[[cite:lf-usk-1401]]",
        "Mae un cwestiwn bach yn hongian dros Ladin Adda. Ysgrifennodd i’r ddedfryd gael ei chyflawni ‘cum filio suo "
        "primogenito’, gyda’i fab hynaf. Nododd Edward Maunde Thompson, a olygodd y cronicl yn 1904, y gallai’r geiriau olygu’n "
        "fwy manwl fab hynaf y gŵr a ddioddefodd, ond tybiai mai mab hynaf y brenin ei hun a olygai Adda, Tywysog Cymru, a "
        "oedd gyda’i dad yng Nghymru’r mis Hydref hwnnw.[[cite:t2c-usk-1401]]",
        "Ysgrifennodd Adda enw’r dref fel Lanamthryvry, ffurf Ladin ar Lanymddyfri, ac mae argraffiad Thompson yn argraffu’r "
        "Lladin a chyfieithiad Saesneg ochr yn ochr, fel y gall unrhyw un ddarllen geiriau’r croniclydd ei hun am Lywelyn o "
        "hyd.[[cite:t2c-usk-1401]]",

        "## Y meibion a farchogodd gydag Owain",
        "Nid oedd dau fab Llywelyn yn Llanymddyfri y diwrnod hwnnw. Roeddent yn y mynyddoedd gydag Owain, ac er eu mwyn hwy, ac "
        "er mwyn y tywysog a wasanaethent, yr arweiniodd eu tad fyddin y brenin ar gyfeiliorn.[[cite:lf-wylie-1401,f20a-bradley-1401]]",
        "Nid yw’r hen gofnodion yn rhoi eu henwau yn hanes 1401. Mae ach Dwnn i arglwyddi Caeo, a gofnodwyd bron i ddwy ganrif "
        "yn ddiweddarach, yn enwi Gwilym o Gaeo, yswain, a Morgan a ddaeth, yn niwedd ei oes, yn abad Ystrad "
        "Fflur.[[cite:lf-dwnn-caeo]]",
        "Os oedd y Morgan hwnnw o waed Llywelyn ei hun, mae cyfiawnder hardd yn hynny. Daeth yr abaty lle stablodd y brenin ei "
        "geffylau yn 1401, ymhen amser, dan reolaeth un o feibion tŷ Caeo. Nid yw’r ach yn adrodd ei weithredoedd, ond mae’n "
        "dangos i’r tŷ y bu farw Llywelyn drosto fyw ymlaen.[[cite:lf-dwnn-caeo,f20a-usk-1401]]",
        "Mae’r hyn oedd yn ddyledus gan y meibion i’w tad yn ddigon eglur. Drwy eu henwi’n agored gerbron capteiniaid y brenin, "
        "rhoddodd ei deulu cyfan ar ochr Owain i bawb ei weld, a thrwy farw heb fradychu eu harweinydd, rhoddodd iddynt enw i "
        "ymfalchïo ynddo.[[cite:f20a-bradley-1401]]",

        "## Yr hyn a ddilynodd yn y gwrthryfel",
        "Nid ofer fu aberth Llywelyn. Cofnoda Adda o Frynbuga i Owain wneud niwed mawr i’r Saeson yr hydref hwnnw, gan ladd "
        "llawer ohonynt a dwyn arfau, meirch a phebyll mab hynaf y brenin, Tywysog Cymru, ac arglwyddi eraill, a’u cludo i’w "
        "gadarnleoedd mynyddig yn Eryri.[[cite:f20a-usk-1401]]",
        "Ni allai’r brenin aros. Roedd y gaeaf yn dod, ac ni allai’r un fyddin Seisnig aeafu ym mynyddoedd Cymru. Croesodd y "
        "fyddin i ddyffryn uchaf Hafren, cyrraedd Mochdre yn Sir Drefaldwyn ar 13 Hydref, ac erbyn y 15fed roedd y brenin yn ôl "
        "yn Amwythig, lai nag wythnos wedi marwolaeth Llywelyn.[[cite:lf-wylie-1401]]",
        "Cyn mynd adref bu rhaid i’r brenin wneud telerau â’r wlad y methodd ei threchu. Cafodd gwŷr Ceredigion a oedd wedi codi "
        "ganiatâd i brynu’u tiroedd yn ôl, ac yn arwydd o ffafr y brenin cawsant gadw’u hiaith Gymraeg eu hunain. Drwy Gymru "
        "gyfan, ysgrifennodd Adda, atgyweiriwyd muriau a ffosydd yr amddiffynfeydd, a chryfhawyd cestyll Aberhonddu, "
        "Llanymddyfri a Chaerfyrddin yn ail linell amddiffyn.[[cite:lf-wylie-1401,t2c-usk-1401]]",
        "Nid oedd Owain wedi’i ddychryn o gwbl. Ar 2 Tachwedd, y diwrnod wedi Gŵyl yr Holl Saint, daeth o flaen Caernarfon "
        "gyda llu mawr a dadorchuddio’i faner yno: draig aur ar faes gwyn.[[cite:t2c-usk-1401]] O fewn mis i farwolaeth "
        "Llywelyn, roedd y tywysog y bu farw i’w achub yn chwifio draig Cymru.",
        "Ac nid arhosodd Llanymddyfri yn nwylo’r brenin yn hir. Erbyn dechrau 1403, meddai Bradley, roedd Llanymddyfri yn "
        "Nyffryn Tywi wedi’i chipio, ac roedd castell mawr Dinefwr, hen brif lys tywysogion y De, mewn "
        "trafferthion.[[cite:t2c-brad-1403b]]",
        "Y mis Gorffennaf hwnnw, ysgrifennodd John Faireford, derbynnydd y brenin yn Aberhonddu, mewn braw fod Owain yn "
        "Llanymddyfri, fod gwŷr y castell o’i blaid, a bod ei filwyr yn gorwedd o’i gwmpas yn gwbl esmwyth. Roedd holl "
        "uchelwyr Sir Gaerfyrddin, meddai, wedi codi dros Owain.[[cite:t2c-brad-1403]] Lai na dwy flynedd wedi i Lywelyn "
        "arwain byddin y brenin ar gyfeiliorn, roedd gwŷr Owain yn gwersylla dan y castell lle bu farw, ac roedd uchelwyr ei "
        "sir ei hun wedi dilyn lle yr arweiniodd ef.",
        "Pan ddaeth y brenin yn ôl i’r De y mis Medi hwnnw, bu rhaid iddo orchymyn anfon bwyd ar long o Fryste i’w gestyll a "
        "oedd dan bwysau, Llanymddyfri yn eu plith, ac yn 1404 yr Arglwydd Audley a’i daliai drosto.[[cite:t2c-brad-1403b]] "
        "Roedd y rhyfel y bu Llywelyn yn gymorth i’w gadw’n fyw yn 1401 bellach yn cael ei ymladd wrth byrth ei dref ei hun.",

        "## Cofio Llywelyn",
        "Am ganrifoedd cofid Llywelyn yn bennaf drwy ychydig linellau Lladin Adda. Pan ysgrifennodd Bradley ei hanes Owain yn "
        "1901, galwodd Llywelyn yn ‘this gallant old patriot’, arwr y bu’n dda ganddo feddwl bod ei enw wedi’i achub rhag "
        "angof.[[cite:f20a-bradley-1401,lf-brad-1401]]",
        "Gwnaeth Llanymddyfri fwy nag achub ei enw. Yn 1998 dechreuodd ymgyrch i roi cofeb deilwng i Lywelyn ap Gruffudd "
        "Fychan, ‘un o arwyr mwyaf Llanymddyfri’, a Chyngor Celfyddydau Cymru a dalodd am y cerflun. Pan gafodd ei ddadorchuddio "
        "ar domen y castell ar 6 Hydref 2001, daeth dros ddwy fil o bobl i’w weld.[[cite:g03-bbc-caeo-memorial]]",
        "Cynlluniwyd a gwnaed y cerflun gan y brodyr Toby a Gideon Petersen, a’i godi ar chwe chanmlwyddiant ei farwolaeth. "
        "Ffigur mewn helm o ddur gwrthstaen ydyw, yn sefyll ar faen dwy dunnell ar bymtheg ar domen y castell, yn edrych dros y "
        "fan lle bu farw dros Owain.[[cite:g03-tel-caeo,g31-natgeo-caeo]]",
        "Saif y castell y tu ôl iddo ar ei graig o hyd: tŵr mawr siâp D a rhan o borthdy dau dŵr o ddiwedd y drydedd ganrif ar "
        "ddeg, wedi’u rhestru’n Radd II*. Mae’r un castell ag a enillodd yr Arglwydd Rhys, ac y gwersyllodd gwŷr Owain oddi "
        "tano yn 1403, bellach yn eiddo i Lywelyn.[[cite:lp-llanymddyfri-cadw,lp-llanymddyfri-coflein]]",
        "Pan godwyd y cerflun, croesawodd The Telegraph ef dan y pennawd ‘Welsh Braveheart walks tall again’, gan osod Llywelyn "
        "wrth ochr William Wallace o’r Alban. Mae’n gymhariaeth y mae pobl yn dal i’w gwneud, ac mae’n un deg: roedd y naill a’r "
        "llall yn ŵr na fynnai gefnu ar achos ei wlad ei hun, a rhoddwyd y naill a’r llall i farwolaeth gan frenin o Sais am "
        "hynny.[[cite:g03-tel-caeo]]",
        "Felly mae’r stori a gofnododd Adda o Frynbuga mewn ychydig linellau wedi dod yn gylch cyflawn. Mae gŵr bonheddig Caeo a "
        "gadwai ddrws agored, a arweiniodd frenin ar gyfeiliorn er mwyn ei dywysog ac a enwodd ei feibion yn ddi-ofn, bellach "
        "yn sefyll mewn dur uwchben y dref na chadwai ei enw unwaith ond yng nghofnodion ei elynion. Bob blwyddyn mae pobl yn "
        "aros oddi tano, yn darllen ei enw, ac yn cofio’r hyn a roddodd.[[cite:g03-bbc-caeo-memorial,g03-tel-caeo]]",
    ],
    refs=[ADAM_USK, REVOLT, LLOYD, JOHN_DAVIES],
)
