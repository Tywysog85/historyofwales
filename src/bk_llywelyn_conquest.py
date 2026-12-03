"""Llywelyn ap Gruffudd and the Edwardian Conquest of Wales, 1258–1284: a ten-minute long read
(story-llywelyn-and-the-conquest.html, /en/long-reads/llywelyn-and-the-conquest, /cy/erthyglau/llywelyn-a-choncwest-edward).
From Ifan's pasted draft and checklist of 3 December 2026 (written with another AI tool), checked against the sources and
written again in my own words. It reads bk_*.py through src/kings_before_rome.py; the map is added in build.py (maps()).

Checked against the sources, 3 December 2026, and corrected where the record differs (Ifan was told):
 - Hawarden: not "21 March 1282 (Palm Sunday)". Julian Easter 1282 fell on 29 March, so Palm Sunday was 22 March; the Brut
   puts the attack on the feast of St Benedict (21 March), and J. E. Lloyd on the eve of Palm Sunday: the night of 21–22 March.
 - Statute of Rhuddlan: dated at Rhuddlan on the Sunday in Mid-Lent 1284 (Bowen), which was 19 March (Julian Easter 9 April);
   "3 March" is not used. It was the king's ordinance, not an Act of Parliament, and the Laws in Wales Acts did not repeal it:
   it stayed on the statute book until the Statute Law Revision Act 1887 (Bowen).
 - Shires: Anglesey, Caernarfon and Merioneth were new; Flint was put under the Justice of Chester; Cardigan and Carmarthen
   were older royal shires, put under the Justice of West Wales (Bowen).
 - Castles: not all "concentric": Harlech and Beaumaris are; Beaumaris was begun only in 1295, after Madog ap Llywelyn's rising.
 - Treaty of Aberconwy (agreed 7 November 1277, Lloyd): Llywelyn kept the title Prince of Wales and five homages; Dafydd was
   given two of the Four Cantrefs; the harsher terms, the great fine among them, were waived (Lloyd), so not "crippling fines".
 - Montgomery: agreed 25 September, homage at Rhyd Chwima on 29 September 1267 (Lloyd). The Brut gives 30,000 marks: 25,000
   for the peace and 5,000 more if Llywelyn took Maredudd ap Rhys's homage, so both figures are explained.
 - Dafydd "the first prominent victim" of hanging, drawing and quartering: not found in a source I can check, so left out.
 - Dafydd was taken in June 1283 near Bera above Abergwyngregyn "by the treachery of kinsmen" (Annales Cambriae, Coflein).
 - "First English Prince of Wales" in 1301: Edward of Caernarfon was made prince at the Lincoln parliament of 1301; the page
   says he was the first king's son to take the title, born at Caernarfon on 25 April 1284 (Cadw).
 - Cilmeri (Ifan, 3 Dec 2026): told as the betrayal at Aberedw and Builth (Hagnaby chronicle, Theophilus Jones, Peniarth 20),
   with the Aberedw cave and the smith who reversed the horseshoes as Welsh tradition; who struck the blow is not known
   (Guisborough names Stephen de Frankton, Jones Adam de Francton, Stow Roger Lestrange), so no one is named as the killer.
 - The draft's "Ring of Stone" is told as Cadw's "Iron Ring"; nothing negative about Dafydd (the 1274 quarrel is told plainly).
No Wikipedia: the site has older Wikipedia notes on these subjects (me-*-wiki); none is cited here.
"""
import json
import os

_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_BRUT = "https://archive.org/details/brutytywysogiono00cara"
_LLOYD = "https://archive.org/details/historyofwalesfr02lloyuoft"
_BOWEN = "https://archive.org/details/statuteswales01bowegoog"
_DWB = "https://biography.wales/article/s-LLYW-APG-1200"
_LIB = "https://historyofwales.cymru/en/library/brut-tywysogion-1241-1282"

_K = "bk-llywelyn-conquest-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_BY_BRUT = ("Brut y Tywysogion, ed. John Williams ab Ithel (Rolls Series, 1860)", "Brut y Tywysogion, gol. John Williams ab Ithel (Rolls Series, 1860)")
_BY_LLOYD = ("J. E. Lloyd, A History of Wales, vol. II (Longmans, 1911)", "J. E. Lloyd, A History of Wales, cyf. II (Longmans, 1911)")

CITES = dict([
    _src("brut1255", "Brut y Tywysogion, 1255", "Brut y Tywysogion, 1255", "Brut y Tywysogion, s.a. 1254 (true year 1255): Bryn Derwin",
         *_BY_BRUT,
         "Llywelyn and his men awaited ‘without fear, confiding in God, at Bryn Derwin’ the coming of his brothers with a vast army; ‘before the end of one hour’ Owain the Red was taken and Dafydd fled, and Llywelyn took possession of their lands without opposition.",
         "Arhosodd Llywelyn a’i wŷr ‘yn ddi-ofn, gan ymddiried yn Nuw, ym Mryn Derwin’ am ddyfodiad ei frodyr gyda byddin fawr; ‘cyn pen un awr’ daliwyd Owain Goch a ffodd Dafydd, a chymerodd Llywelyn eu tiroedd heb wrthwynebiad.",
         _BRUT),
    _src("brut1256", "Brut y Tywysogion, 1256", "Brut y Tywysogion, 1256", "Brut y Tywysogion, s.a. 1255 (true year 1256): the freeing of the Perfeddwlad",
         *_BY_BRUT,
         "After the Lord Edward had come to survey his castles and lands in Gwynedd, the nobles of Wales came to Llywelyn, ‘having been robbed of their liberty’, and declared that ‘they would rather be killed in war for their liberty, than suffer themselves to be trodden down by strangers in bondage’; Llywelyn, moved by their tears, took the Middle Country (the Perfeddwlad) before the end of the week, and gave the lands he won to others, ‘retaining nothing to himself of all the conquered lands, other than fame and reward’.",
         "Wedi i’r Arglwydd Edward ddod i edrych ar ei gestyll a’i diroedd yng Ngwynedd, daeth uchelwyr Cymru at Lywelyn, wedi eu hysbeilio o’u rhyddid, a dweud y byddai’n well ganddynt gael eu lladd mewn rhyfel dros eu rhyddid na’u sathru gan estroniaid mewn caethiwed; wedi ei gyffwrdd gan eu dagrau, enillodd Llywelyn y Berfeddwlad cyn diwedd yr wythnos, a rhoddodd y tiroedd a enillodd i eraill, heb gadw dim iddo’i hun ‘eithyr clod a gobrwy’.",
         _BRUT),
    _src("brut1258", "Brut y Tywysogion, 1258", "Brut y Tywysogion, 1258", "Brut y Tywysogion, s.a. 1258: the oath to Llywelyn",
         *_BY_BRUT,
         "In 1258 a body of the nobles of Wales made an oath of fidelity to Llywelyn son of Gruffudd, under pain of excommunication.",
         "Yn 1258 tyngodd uchelwyr Cymru lw o ffyddlondeb i Lywelyn ap Gruffudd, dan boen esgymuno.",
         _BRUT),
    _src("brut1267", "Brut y Tywysogion, 1267", "Brut y Tywysogion, 1267", "Brut y Tywysogion, s.a. 1267: the peace of Montgomery",
         *_BY_BRUT,
         "Peace was made between King Henry and Llywelyn son of Gruffudd by Ottobuono, the pope’s legate, at Montgomery; Llywelyn promised the king thirty thousand sterling marks, and the king granted that he should have the homage of all the barons of Wales, who should hold their lands under him for ever, ‘and they were thenceforth to be called princes of Wales’; the king confirmed his charter to Llywelyn and his heirs under his own seal and the legate’s, ‘established by the authority of the pope’.",
         "Gwnaed heddwch rhwng y Brenin Harri a Llywelyn ap Gruffudd gan Ottobuono, cennad y pab, yn Nhrefaldwyn; addawodd Llywelyn ddeng mil ar hugain o forciau sterling i’r brenin, a chaniataodd y brenin iddo wrogaeth holl farwniaid Cymru, i ddal eu tiroedd dano am byth, ‘ac eu galw yn dywysogion Cymru o hynny allan’; cadarnhaodd y brenin ei siarter i Lywelyn a’i etifeddion dan ei sêl ei hun a sêl y legad, ‘o awdurdod y pab’.",
         _BRUT),
    _src("lloyd1267", "Lloyd, vol. II, pp. 739–741", "Lloyd, cyf. II, tt. 739–741", "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 739–741: the Treaty of Montgomery",
         *_BY_LLOYD,
         "Henry III and the legate Ottobuono agreed on 25 September 1267 to terms which met Llywelyn’s wishes; on the 29th the prince of Wales did homage and swore fealty at Rhyd Chwima, the ford of Montgomery; the treaty was ‘a remarkable triumph for Llywelyn’: the crown acknowledged his right to the title prince of Wales, for himself and his heirs, with overlordship of the other Welsh chieftains except Maredudd ap Rhys; the Four Cantrefs of the Perfeddwlad were resigned to him, with Kerry, Cydewain, Builth, Gwerthrynion and Brycheiniog.",
         "Cytunodd Harri III a’r legad Ottobuono ar 25 Medi 1267 ar delerau a fodlonodd Lywelyn; ar y 29ain gwnaeth tywysog Cymru wrogaeth a thyngu llw yn Rhyd Chwima, rhyd Trefaldwyn; roedd y cytundeb yn ‘fuddugoliaeth ryfeddol i Lywelyn’: cydnabu’r goron ei hawl i deitl tywysog Cymru, iddo ef a’i etifeddion, gydag arglwyddiaeth ar benaethiaid eraill Cymru ond Maredudd ap Rhys; ildiwyd iddo Bedwar Cantref y Berfeddwlad, gyda Cheri, Cydewain, Buellt, Gwerthrynion a Brycheiniog.",
         _LLOYD),
    _src("lloyd1277", "Lloyd, vol. II, pp. 759–760", "Lloyd, cyf. II, tt. 759–760", "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 758–760: the war of 1277 and the Treaty of Conway",
         *_BY_LLOYD,
         "Edward treated Eryri as a natural fortress to be starved out by sea and land together; on 7 November 1277 Llywelyn agreed to the terms of the Treaty of Conway (Aberconwy); he lost his gains in the south and mid Wales and the Middle Country between the Conwy and the Dee, and all the homages of his barons save five; two of the Four Cantrefs, Rhufoniog and Dyffryn Clwyd, with Hope, went to Dafydd; some of the harsher conditions were matters of form and were waived, and ‘the prince was not deprived of his title’.",
         "Trinodd Edward Eryri fel caer naturiol i’w newynu o’r môr a’r tir ynghyd; ar 7 Tachwedd 1277 cytunodd Llywelyn i delerau Cytundeb Aberconwy; collodd ei enillion yn y de a’r canolbarth a’r Berfeddwlad rhwng Conwy a Dyfrdwy, a holl wrogaethau ei farwniaid ond pump; aeth dau o’r Pedwar Cantref, Rhufoniog a Dyffryn Clwyd, gyda’r Hob, i Ddafydd; ffurf yn unig oedd rhai o’r amodau llymaf, a hepgorwyd hwy, ac ‘ni ddygwyd ei deitl oddi ar y tywysog’.",
         _LLOYD),
    _src("tjones", "Theophilus Jones, History of Brecknock, vol. I, pp. 86–88", "Theophilus Jones, History of Brecknock, cyf. I, tt. 86–88",
         "A History of the County of Brecknock, vol. I: Llewelyn seeks assistance at Aberedwy; his betrayal and escape",
         "Theophilus Jones (1805; reprinted with additions)", "Theophilus Jones (1805; adargraffwyd gydag ychwanegiadau)",
         "Led by the promises and hopes of help held out by men of power in the hundred of Builth, Llywelyn marched to Aberedw on the Wye, where he expected a conference with friends, but found himself almost surrounded by a force under Edmund Mortimer and John Giffard; there being snow on the ground, he is said to have had his horse’s shoes reversed, a stratagem betrayed by a smith of Aberedw whose name, as tradition says, was Madoc goch min mawr, ‘red haired wide mouthed Madoc’; the people were afterwards called ‘Bradwyr Aberedwy, Bradwyr Buallt’, traitors of Aberedw, traitors of Builth; Stow says Sir Roger Lestrange cut off his head at Builth castle, which Jones rejects; Jones names the man who speared him at Cwm Llywelyn as one Adam de Francton.",
         "Wedi ei arwain gan addewidion a gobeithion o gymorth a gynigiwyd gan wŷr grymus yng nghantref Buellt, aeth Llywelyn i Aberedw ar lan Gwy, lle disgwyliai gynhadledd â chyfeillion, ond cafodd ei hun bron wedi ei amgylchynu gan lu dan Edmund Mortimer a John Giffard; gan fod eira ar y ddaear, dywedir iddo beri pedoli ei geffyl o chwith, ystryw a fradychwyd gan of yn Aberedw a’i enw, medd y traddodiad, oedd Madog Goch Min Mawr; galwyd y bobl wedyn yn ‘Bradwyr Aberedw, Bradwyr Buallt’; dywed Stow i Syr Roger Lestrange dorri ei ben yng nghastell Buellt, a gwrthyd Jones hynny; enwa Jones y gŵr a’i gwanodd yng Nghwm Llywelyn yn rhyw Adam de Francton.",
         "https://archive.org/details/historyofcountyo01jone"),
])

TITLE = "Llywelyn ap Gruffudd and the Edwardian Conquest of Wales, 1258–1284"
TITLE_CY = "Llywelyn ap Gruffudd a Choncwest Edwardaidd Cymru, 1258–1284"

P_EN = [
    "For twenty-four years, from 1258 to 1282, Wales had a prince of its own whom even the king of England called Prince of Wales. His name was Llywelyn ap Gruffudd, and the Cymry (the Welsh) remember him as Llywelyn Ein Llyw Olaf, Llywelyn Our Last Leader. He gathered the lords of Wales under one rule, won the title Princeps Walliae from the English crown by treaty, and when that peace was broken he died fighting for the freedom of his country. This is his story, and the story of the conquest that followed his death, told from the side of Wales.",
    "I tell it from the Welsh chronicle of the princes, Brut y Tywysogion, from the letters the Welsh sent to the Archbishop of Canterbury in the last autumn of the war, from the poets who mourned him, and from the great historian of medieval Wales, J. E. Lloyd.",
    "|| Who | Llywelyn ap Gruffudd, Prince of Wales, died 11 December 1282",
    "|| Title won | Prince of Wales (Princeps Walliae), from 1258; recognised by Henry III at Montgomery in 1267",
    "|| Court | Garth Celyn at Abergwyngregyn, on the north coast of Gwynedd",
    "|| Fell | Near Cilmeri, by the River Irfon, west of Builth Wells",
    "|| After him | The Statute of Rhuddlan, 1284, and Edward I’s castles",
    "|| How we know | Recorded: Brut y Tywysogion, Annales Cambriae, the archbishop’s register, the king’s treaties",
    "!! person-llywelyn-ap-gruffudd",
    "## The Grandson of Llywelyn Fawr",
    "Llywelyn was the second son of Gruffudd ap Llywelyn and his wife Senena, and the grandson of Llywelyn ab Iorwerth, Llywelyn Fawr, the prince who had made Gwynedd the leader of Wales.[[cite:g05-dwb-llew2]] When the great prince died in 1240, and his son Dafydd after him in 1246, Gwynedd fell on hard days. The Treaty of Woodstock in 1247 shut Llywelyn and his elder brother Owain Goch, Owain the Red, into Gwynedd west of the Conwy, and the English crown held the rich lands to the east, between the Conwy and the Dee. The Welsh called those lands the Perfeddwlad, the Middle Country, and they were made up of four cantrefs: Rhos, Rhufoniog, Dyffryn Clwyd and Tegeingl.[[cite:g05-dwb-llew2]]",
    "In 1255 the brothers Owain and Dafydd came against Llywelyn with a great army. The Brut tells how Llywelyn and his men waited for them ‘without fear, confiding in God, at Bryn Derwin’, on the pass between Arfon and Eifionydd, and how ‘before the end of one hour’ Owain was taken and Dafydd fled.[[cite:" + _K + "brut1255]] From that day Llywelyn was master of Gwynedd.",
    "## Rather Die for Liberty",
    "The next year the Lord Edward, the king’s eldest son, came to look over his castles and lands in the Perfeddwlad. His officers ruled the Middle Country hard. When he had gone home, the Brut says, the nobles of Wales came to Llywelyn, ‘having been robbed of their liberty’, and told him through their tears that ‘they would rather be killed in war for their liberty, than suffer themselves to be trodden down by strangers in bondage’.[[cite:" + _K + "brut1256]]",
    "Llywelyn was moved, and he rode. Before the end of a week the whole of the Perfeddwlad was his. He went on into Meirionnydd and Ceredigion and Builth, and gave the lands he won to the Welsh lords who had lost them, ‘retaining nothing to himself of all the conquered lands’, says the Brut, ‘other than fame and reward’.[[cite:" + _K + "brut1256]] That is how the chronicler of the princes saw him: a leader who freed his people and asked only for honour in return.",
    "In 1258 the lords of Wales took an oath of fidelity to him, under pain of excommunication, and from that year he called himself Prince of Wales.[[cite:" + _K + "brut1258,g05-dwb-llew2]] No ruler before him had held that title by the free homage of the other Welsh lords. Between 1256 and 1267 he won back the whole of north Wales from the Dyfi to the Dee, and wide lands in the middle March as well.[[cite:g05-dwb-llew2]]",
    "## Pipton and the Barons’ War",
    "England was then torn by the war between Henry III and his barons, led by Simon de Montfort. In the summer of 1265, with the tide turning against him, Simon came to Llywelyn. At Pipton, near Glasbury on the Wye, on 19 June 1265, where the prince was camped among the lords of Powys and Deheubarth, Simon promised him in the king’s name the title of Prince of Wales and lordship over the other Welsh rulers.[[cite:mg-lloyd-pipton]] It was then that Llywelyn’s marriage to Simon’s daughter Eleanor was first agreed.[[cite:g05-dwb-eleanor]]",
    "Simon was killed at Evesham that August, but Llywelyn’s Wales did not fall with him. His power stood on its own feet, and the king’s government came to see that nothing less than a full peace would end the war.[[cite:" + _K + "lloyd1267]]",
    "## The Treaty of Montgomery, 1267",
    "In September 1267 Henry III and the pope’s legate, Cardinal Ottobuono, came to Shrewsbury. On 25 September they agreed to terms that met everything Llywelyn asked, and on the 29th, at Rhyd Chwima, the ford of the Severn below Montgomery, the Prince of Wales did homage to the king.[[cite:" + _K + "lloyd1267]]",
    "J. E. Lloyd called the Treaty of Montgomery ‘a remarkable triumph for Llywelyn’. The crown recognised his right to the title Prince of Wales, for himself and for his heirs after him. He was to have the homage of all the Welsh lords but one, Maredudd ap Rhys of Dryslwyn. The Four Cantrefs of the Perfeddwlad were given up to him, with Kerry, Cydewain, Builth, Gwerthrynion and Brycheiniog.[[cite:" + _K + "lloyd1267]] The Brut adds that the barons of Wales were to hold their lands under him for ever, ‘and they were thenceforth to be called princes of Wales’, and that the charter was sealed by the king and by the legate and confirmed by the authority of the pope.[[cite:" + _K + "brut1267]] For the peace Llywelyn promised 25,000 marks, and 5,000 more for the homage of Maredudd ap Rhys, the 30,000 marks of the Brut.[[cite:" + _K + "brut1267," + _K + "lloyd1267]]",
    "The Dictionary of Welsh Biography calls this ‘the first experiment in Welsh statehood’.[[cite:g05-dwb-llew2]] For the first and only time, a king of England put his seal to a treaty that named a Welshman Prince of Wales and gave him the lordship of his nation.",
    "!! maps",
    "## A Prince and His Country",
    "Llywelyn ruled from Gwynedd. His chief court stood at Garth Celyn, at Abergwyngregyn on the north coast, where the old road from Chester crossed to Anglesey over the Lafan Sands.[[cite:ct-coflein-aber]] He raised a new castle at Dolforwyn above the Severn, looking towards Montgomery, and founded a borough beside it.[[cite:g05-dwb-llew2]] His prince’s law was the law of Hywel Dda, Cyfraith Hywel, the law the Cymry had made for themselves, and his officers held its courts across the land.",
    "!! place-ybere",
    "## Edward I and the Homage Not Given",
    "Henry III died in 1272, and his son Edward I came to the throne, a hard and able king who meant to be master of all Britain. Llywelyn would not go to do homage to him. He had good reasons. His brother Dafydd had quarrelled with him in 1274 and gone to England, and so had Gruffudd ap Gwenwynwyn of Powys, and the king kept them at his court and let them raid Llywelyn’s lands from the March.[[cite:g05-dwb-llew2,g05-dwb-dafydd3]] The prince asked for a safe place and safe-conduct before he would come, and none was given.",
    "Then the king took his bride. Eleanor de Montfort had been married to Llywelyn by proxy in France, and in the winter of 1275 to 1276 she sailed for Wales. Her ship was seized at sea by sailors of Bristol, and she was taken to Windsor and held there for nearly three years.[[cite:g05-dwb-eleanor]] Llywelyn offered 6,000 marks for the release of ‘the Lady Eleanor his wife’. The king would not let her go.[[cite:g05-dwb-eleanor]]",
    "## The War of 1277 and the Treaty of Aberconwy",
    "In November 1276 Edward declared Llywelyn a rebel, and in 1277 he came with a great army. His men cut a road through the forests from Chester to Flint, Rhuddlan and the Conwy, and began new castles at Flint and Rhuddlan.[[cite:cw-morris-1277,cw-brut-1277]] Edward had learned how Gwynedd could be beaten: not by storming the mountains of Eryri, but by closing them in by land and sea until they starved. At harvest time his ships carried soldiers into Anglesey, the granary of Gwynedd, and they took the corn.[[cite:" + _K + "lloyd1277,cw-brut-1277]]",
    "On 7 November 1277 Llywelyn agreed to terms, in what is called the Treaty of Aberconwy. He lost the Perfeddwlad and all his gains in the south and the middle March, and the homage of his barons except five. Two of the Four Cantrefs, Rhufoniog and Dyffryn Clwyd, with Hope, went to Dafydd. But Llywelyn kept his title. Lloyd says that ‘the prince was not deprived of his title’, and that some of the harsher terms, the great fine among them, were set down for form and then let go.[[cite:" + _K + "lloyd1277]] At Christmas he went to London and did homage, and the king let Eleanor go free.[[cite:cw-brut-1277,g05-dwb-eleanor]]",
    "On 13 October 1278 Llywelyn and Eleanor were married at last, in Worcester Cathedral, with Edward and his queen and the king and queen of Scotland at the feast.[[cite:g05-dwb-eleanor]] As Princess of Wales Eleanor wrote to the king on her husband’s behalf, and five of her letters still survive.[[cite:g05-dwb-eleanor]]",
    "## The Rising of 1282",
    "Four quiet years followed, but they were hard years in the Perfeddwlad. In the lands taken from Llywelyn, the king’s officers ruled the Welsh by English ways. Lloyd wrote that the war of 1282 sprang from ‘the oppressive rule of the royal officials’, and that Llywelyn was drawn into it less by his own wrongs than by the wrongs done to his former people.[[cite:dw-lloyd-1282]]",
    "It was Dafydd, now at one with his brother, who struck first. On the night of 21 March 1282, the feast of St Benedict and the eve of Palm Sunday, he took the king’s castle of Hawarden and its lord, Roger Clifford.[[cite:b3g-brut-1282,dw-lloyd-1282]] Within days, by plan, the princes of the south rose too. Gruffudd ap Maredudd and Rhys ap Maelgwn, descendants of the Lord Rhys, took the town and castle of Aberystwyth, sparing the lives of the garrison because the days of the Passion were near, and others fell on Llandovery and Carreg Cennen. In Lloyd’s words, ‘the whole country was aflame’.[[cite:b3g-brut-1282,dw-lloyd-1282]] This was a rising of all Wales, a war for the country’s freedom, and Llywelyn, its prince, took the lead of it.",
    "The war went well for Wales. On 16 June the Welsh beat the Earl of Gloucester’s army near Llandeilo Fawr.[[cite:bt-irfon-lloyd]] Three days later, on 19 June, Llywelyn’s wife Eleanor died at Garth Celyn giving birth to their daughter Gwenllian, and was buried among the friars at Llanfaes in Anglesey.[[cite:bm-brut,ct-coflein-aber]]",
    "In the autumn Edward’s men built a bridge of boats from Anglesey across the Menai. On 6 November, at Moel-y-don, the knights who crossed it were caught on the mainland shore when the tide came in; some drowned trying to get back, and the rest were cut down by the Welsh. It was the greatest defeat the English suffered in the whole war.[[cite:t5-coflein-moelydon-battle,bt-irfon-lloyd]]",
    "## The Answer of the Men of Eryri",
    "That November John Pecham, Archbishop of Canterbury, came into the mountains to make peace. He brought the king’s offer: an estate in England worth £1,000 a year for Llywelyn if he would give up Wales, and the crusade for Dafydd. Both brothers refused.[[cite:dw-lloyd-1282,ct-hurlock]]",
    "The answers the Welsh sent back are kept in the archbishop’s own register. The prince’s council said that his lands had been held by his line ‘since the time of Camber, son of Brutus’. And the people of Eryri gave their own answer: even if their prince should wish to hand them over to the king, they themselves would not do homage to any stranger, ‘of whose language, customs and laws they are utterly ignorant’.[[cite:senedd-peckham-1282,ct-hurlock]] Llywelyn would not abandon the people his forefathers had protected since the days of Camber son of Brutus.[[cite:ct-hurlock]] It is one of the proudest statements of Welsh nationhood ever made: a people speaking for its own language, its own customs and its own laws.",
    "## Betrayed at Builth",
    "Edward was closing in on Eryri. So in late November Llywelyn led part of his army south into the middle March, to raise the men of mid Wales and draw the king’s strength away from Gwynedd. He came to the land of Builth, where he had friends, and where he had been promised more.[[cite:bt-irfon-lloyd]]",
    "Those promises were a trap. Welsh tradition holds that men of power in Builth and the country round held out the hope of help, and asked the prince to come to a meeting with them at Aberedw, on the Wye below Builth.[[cite:" + _K + "tjones]] An English chronicle kept at Hagnaby in Lincolnshire tells the same story from the other side: Roger Mortimer had asked Llywelyn to come and take the homage of himself and his men, and Mortimer and other English lords had arranged to take him and kill him by a trick.[[cite:g05-stephenson]] J. E. Morris, the historian of Edward’s Welsh wars, put it plainly: the Welsh account has the prince lured treacherously to a conference.[[cite:bt-morris-orewin]]",
    "At Aberedw, the tradition goes on, Llywelyn found not friends but enemies closing round him, under Edmund Mortimer and John Giffard. There was snow on the ground, and to throw them off his track he had the smith of Aberedw shoe his horse with the shoes turned backwards, so that its tracks would seem to lead the other way. But the smith, Madog Goch Min Mawr, red-haired, wide-mouthed Madog, as tradition names him, gave the secret away.[[cite:" + _K + "tjones]] Among the rocks above the Edw, by Aberedw church, a small cave about six feet square is still called Llywelyn’s Cave, and there, it is said, the prince took shelter in those last days.[[cite:f21a-lewis-aberedw]] The memory of what was done lived on in a saying: Bradwyr Aberedw, Bradwyr Buallt, the traitors of Aberedw, the traitors of Builth.[[cite:" + _K + "tjones]]",
    "## Cilmeri, 11 December 1282",
    "The Welsh chronicle in Peniarth MS 20 says that Llywelyn had sent his men and his steward on to take the homage of the men of Brycheiniog, so that only a few men were left with him, and that Roger Mortimer and Gruffudd ap Gwenwynwyn, with the king’s host, came upon him without warning. He and his foremost men were slain on the feast of Pope Damasus, Friday 11 December 1282, near Cilmeri by the River Irfon.[[cite:g05-coflein-irfon]] While the prince was away from his army, the English crossed the Irfon by a ford, which the English chronicler says a Welshman showed them, and fell on his men from behind; taken by surprise and without their prince, they stood their ground manfully.[[cite:bt-morris-orewin]] Most of the evidence puts Llywelyn’s death some way from that fight, with only a handful of men about him, and his poet speaks of the killing of the eighteen.[[cite:g05-stephenson,g05-coflein-irfon]]",
    "Who struck the blow is not known. The accounts do not agree. One chronicler, Walter of Guisborough, named a Shropshire soldier, Stephen de Frankton; Theophilus Jones, from the tradition of Brecknock, named an Adam de Francton; and the London chronicler John Stow had Sir Roger Lestrange cut off his head at Builth Castle.[[cite:bt-morris-orewin," + _K + "tjones]] What is clear is that the prince was cut down almost alone, far from the army that would have died for him, after he had been drawn there by false promises.[[cite:b3g-lloyd-1283,g05-stephenson]]",
    "Two things were taken from his body by Edmund Mortimer: the prince’s privy seal, and a letter written under false names, a letter of treason. When Archbishop Pecham heard of it, he warned the king’s chancellor that no one was to be harmed by it.[[cite:g05-stephenson]] Whose names lay hidden in that letter has never been known, but it shows that the prince had friends in places the king did not trust.",
    "When he was known, his head was cut off and sent to the king, and then on to London.[[cite:g81-lloyd-head]] There, in the words of the historian J. Beverley Smith, it was raised on the Tower on an iron spike and crowned with ivy, in mocking fulfilment of a prophecy that one of the Britons would be crowned in London.[[cite:fin1-nation-ivy]] His body was buried by the monks of Abbey Cwm Hir.[[cite:g81-lloyd-head,g05-cadw-cwmhir]] Today a great stone stands on a mound at Cilmeri, near the place where he fell.",
    "!! place-cilmeri",
    "-> battle-irfon-bridge-cilmeri.html | The fight at Irfon Bridge and how the prince fell",
    "## Is It Not the End of the World?",
    "His poet, Gruffudd ab yr Ynad Coch, made an elegy for him that is one of the great poems of the Welsh language.[[cite:me-elegy-dwb,g83-hunter-elegy]] It keeps one rhyme, -aw, from beginning to end, so that the whole poem seems to weep. In it the world itself breaks with grief:[[cite:me-elegy-hunter]]",
    "> Poni welwch chwi hynt y gwynt a’r glaw? Do you not see the way of the wind and the rain? | Gruffudd ab yr Ynad Coch",
    "> Poni welwch chwi’r sŷr wedi’r syrthiaw? Do you not see that the stars have fallen? | Gruffudd ab yr Ynad Coch",
    "The oak trees beat together, the sea eats into the land, and the poet asks why the sea does not come over it all. For the Cymry, the death of their prince was the end of a world.[[cite:me-elegy-hunter]]",
    "## Dafydd, the Last Prince",
    "The war did not end at Cilmeri. Dafydd took the title Prince of Wales and fought on through the winter in the mountains of Eryri. The last Welsh castle, Castell y Bere, fell in April 1283. In June, about the feast of St John the Baptist, Dafydd was taken with his wife and children near Bera, the mountain above Abergwyngregyn, ‘by the treachery of kinsmen’, says the Welsh chronicle.[[cite:dw-ac-1283,ct-coflein-aber]] At Shrewsbury, after Michaelmas, he was put to a traitor’s death, and his head was set on the Tower of London beside his brother’s.[[cite:dw-ac-1283,g05-dwb-dafydd3]]",
    "The children of the princes were taken away so that no heir could rise again. Llywelyn’s only child, Gwenllian, a baby of a year old, was sent to the priory of the Gilbertine nuns at Sempringham in Lincolnshire, and lived there all her life; she died in 1337.[[cite:g81-lloyd-head,gfl-vch-sempringham]] Dafydd’s sons were held in prison at Bristol.[[cite:dw-ac-1283]] Edward took the treasures of the house of Gwynedd too, among them the Croes Naid, the relic of the True Cross that the princes had kept.",
    "## The Statute of Rhuddlan, 1284",
    "At Rhuddlan Castle, on the Sunday in Mid-Lent 1284, which fell that year on 19 March, Edward issued the Statute of Wales, Statutum Walliae, the Statute of Rhuddlan.[[cite:g05-bowen-statutes]] It was not an Act of Parliament but the king’s own charter, addressed to ‘all his subjects of his land of Snowdon’, drawn up after the laws and customs of Wales had been ‘diligently heard and fully understood’ before him.[[cite:g19-bowen-statute]] It settled the government of the Principality for more than 250 years.",
    "The lands of the princes became shires on the English pattern. Anglesey, Caernarfon and Merioneth were new shires, under a Justice of Snowdon at Caernarfon. Flint, made from Tegeingl and the lands around Hope, was put under the Justice of Chester. Cardigan and Carmarthen, older royal shires, came under a Justice of West Wales at Carmarthen. Each shire had its sheriff, its coroners and its bailiffs.[[cite:g19-bowen-statute]] The rest of Wales, the lordships of the March, stayed with the Marcher lords.",
    "The Statute brought in English criminal law. But in disputes over land and personal actions, Cyfraith Hywel lived on: the Welsh were to be tried by their own laws, as they had always been, and land was still to be shared equally among sons, as it had been ‘from time out of mind’. Only two things changed in that: sons born outside marriage could no longer share, and where there were no sons, daughters could inherit.[[cite:g05-bowen-statutes]] The law of Hywel Dda, which had served Wales for three hundred years, was not swept away in 1284. It lasted until the Tudors.",
    "-> laws.html#after-1284 | The Laws of Hywel Dda, and the law after the conquest",
    "!! place-rhuddlan",
    "## The Iron Ring",
    "Edward held his conquest with stone. Flint and Rhuddlan had been begun in 1277, and Builth and Aberystwyth too; Cadw calls Flint the place where Edward’s ‘Iron Ring’ of fortresses across north Wales began.[[cite:g05-cadw-flint-more]] In 1283, while Dafydd was still free, the king began three great new castles, at Conwy, Caernarfon and Harlech, under his master mason from Savoy, Master James of St George.[[cite:mc-castles-unesco,g4d-cadw-conwy]]",
    "Each castle had a walled town beside it, a borough for English settlers, who alone had the right to trade there. At Conwy the castle was set on the very place where the abbey of Aberconwy had stood, the burial place of Llywelyn Fawr, and the monks were moved up the valley to Maenan. At Caernarfon, where the princes had prized the old Roman site, Edward built a fortress-palace with banded walls, and there, on 25 April 1284, his queen gave birth to a son, Edward of Caernarfon.[[cite:g05-cadw-caernarfon-more]] Conwy alone cost Edward about £15,000.[[cite:cw-cadw-chamber]]",
    "!! place-conwy",
    "The ring was not finished, because the Cymry did not give up. When Madog ap Llywelyn rose in 1294, the Welsh shut Edward himself up in Conwy over Christmas, with one barrel of wine in the cellar, and the castle could be fed only from the sea.[[cite:cw-cadw-chamber,cw-morris-1295]] Only after that rising was Beaumaris begun, in 1295, on the marsh beside the Menai, the last of the king’s castles in Wales and the most perfect of them, with its rings of walls one inside the other.[[cite:g05-cadw-beaumaris-visit,cw-morris-1295]] Today UNESCO counts the castles and town walls of Conwy, Caernarfon, Harlech and Beaumaris among the finest buildings of their age in Europe.[[cite:mc-castles-unesco]] I see them as the clearest witness there is to how hard Wales was to hold.",
    "!! place-harlech",
    "## A Prince of Wales Born in Wales",
    "In 1301 Edward made his son Edward of Caernarfon Prince of Wales, and the young prince came to Conwy that spring to take the homage of his Welsh subjects.[[cite:cw-cadw-chamber,e2-dwb-gllwyd]] Later tradition said that the king had promised the Welsh a prince born in Wales who could speak no word of English, and showed them his baby son.[[cite:g05-cadw-caernarfon-more]] From that day the title that Llywelyn had won by treaty from Henry III was given to the eldest sons of the kings of England.",
    "## The Memory of the Last Prince",
    "Llywelyn’s Wales did not die with him. The law of Hywel lived on in the courts. The language the men of Eryri had spoken for lived on in every home. And the hope of a free Wales lived on: in Madog ap Llywelyn’s rising of 1294, and above all in Owain Glyndŵr, who in 1400 took the title Prince of Wales again and fought for fifteen years for an independent Wales, with its own church and its own universities. Owain’s war was, in the words of the Dictionary of Welsh Biography, the greatest rising against alien rule since the fall of Llywelyn ap Gruffudd.[[cite:gl-owain-dwb]]",
    "-> story-glyndwr-war.html | Owain Glyndŵr’s War of Independence, 1400–1415",
    "The settlement of 1284 lasted until the Laws in Wales Acts of 1536 and 1543, which made the whole of Wales into shires, the March with the Principality, and swept away the law of Hywel in favour of the law of England. Even then the Statute of Rhuddlan was never repealed by them; it stayed on the statute book until 1887.[[cite:g19-bowen-statute]]",
    "-> story-laws-in-wales-acts.html | Law and union: the Laws in Wales Acts of 1536 and 1543",
    "## Reading More",
    "Brut y Tywysogion, the chronicle of the princes, tells the story year by year from the Welsh side, and the edition of John Williams ab Ithel (1860), with its English, is free to read online. J. E. Lloyd’s A History of Wales from the Earliest Times to the Edwardian Conquest (1911), volume II, tells Llywelyn’s life in full and is free to read too. The great modern life is J. Beverley Smith’s Llywelyn ap Gruffudd, Prince of Wales (1998). Ivor Bowen’s The Statutes of Wales (1908) prints the Statute of Rhuddlan in English. The elegy of Gruffudd ab yr Ynad Coch is in the Red Book of Hergest.",
    "For me, Llywelyn’s greatness is in that first story the Brut tells of him. When his people came to him in tears, saying they would rather die for their liberty than live in bondage, he did not count the cost. He rode for them, he won their land back, and he kept nothing for himself but honour. That is why the Cymry still gather at Cilmeri every December, and why, more than seven hundred years on, we still call him Ein Llyw Olaf.",
]

P_CY = [
    "Am bedair blynedd ar hugain, o 1258 hyd 1282, roedd gan Gymru ei thywysog ei hun, un yr oedd hyd yn oed brenin Lloegr yn ei alw’n Dywysog Cymru. Llywelyn ap Gruffudd oedd ei enw, ac mae’r Cymry’n ei gofio fel Llywelyn Ein Llyw Olaf. Casglodd arglwyddi Cymru dan un llywodraeth, enillodd y teitl Princeps Walliae gan goron Lloegr drwy gytundeb, a phan dorrwyd yr heddwch hwnnw bu farw’n ymladd dros ryddid ei wlad. Dyma ei hanes, a hanes y goncwest a ddilynodd ei farwolaeth, wedi’i adrodd o ochr Cymru.",
    "Rwy’n ei adrodd o gronicl Cymraeg y tywysogion, Brut y Tywysogion, o’r llythyrau a anfonodd y Cymry at Archesgob Caergaint yn hydref olaf y rhyfel, o’r beirdd a alarodd amdano, ac o waith hanesydd mawr Cymru’r Oesoedd Canol, J. E. Lloyd.",
    "|| Pwy | Llywelyn ap Gruffudd, Tywysog Cymru, bu farw 11 Rhagfyr 1282",
    "|| Teitl a enillodd | Tywysog Cymru (Princeps Walliae), o 1258; cydnabuwyd gan Harri III yn Nhrefaldwyn yn 1267",
    "|| Llys | Garth Celyn yn Abergwyngregyn, ar arfordir gogleddol Gwynedd",
    "|| Syrthiodd | Ger Cilmeri, wrth afon Irfon, i’r gorllewin o Lanfair-ym-Muallt",
    "|| Ar ei ôl | Statud Rhuddlan, 1284, a chestyll Edward I",
    "|| Sut y gwyddom | Cofnodwyd: Brut y Tywysogion, Annales Cambriae, cofrestr yr archesgob, cytundebau’r brenin",
    "!! person-llywelyn-ap-gruffudd",
    "## Ŵyr Llywelyn Fawr",
    "Llywelyn oedd ail fab Gruffudd ap Llywelyn a’i wraig Senena, ac ŵyr i Lywelyn ab Iorwerth, Llywelyn Fawr, y tywysog a wnaeth Wynedd yn arweinydd Cymru.[[cite:g05-dwb-llew2]] Pan fu farw’r tywysog mawr yn 1240, a’i fab Dafydd ar ei ôl yn 1246, daeth dyddiau caled ar Wynedd. Caeodd Cytundeb Woodstock yn 1247 Lywelyn a’i frawd hŷn Owain Goch o fewn Gwynedd i’r gorllewin o Gonwy, a daliai coron Lloegr y tiroedd breision i’r dwyrain, rhwng Conwy a Dyfrdwy. Y Berfeddwlad oedd enw’r Cymry ar y tiroedd hynny, ac roedd ynddynt bedwar cantref: Rhos, Rhufoniog, Dyffryn Clwyd a Thegeingl.[[cite:g05-dwb-llew2]]",
    "Yn 1255 daeth ei frodyr Owain a Dafydd yn erbyn Llywelyn gyda byddin fawr. Mae’r Brut yn adrodd sut y bu i Lywelyn a’i wŷr eu haros yn ddi-ofn, gan ymddiried yn Nuw, ym Mryn Derwin, ar y bwlch rhwng Arfon ac Eifionydd, a sut, cyn pen un awr, y daliwyd Owain ac y ffodd Dafydd.[[cite:" + _K + "brut1255]] O’r dydd hwnnw, Llywelyn oedd meistr Gwynedd.",
    "## Gwell Marw dros Ryddid",
    "Y flwyddyn ganlynol daeth yr Arglwydd Edward, mab hynaf y brenin, i edrych ar ei gestyll a’i diroedd yn y Berfeddwlad. Roedd ei swyddogion yn rheoli’r wlad yn galed. Wedi iddo fynd adref, medd y Brut, daeth uchelwyr Cymru at Lywelyn, wedi eu hysbeilio o’u rhyddid, a dweud wrtho drwy eu dagrau y byddai’n well ganddynt gael eu lladd mewn rhyfel dros eu rhyddid na’u sathru gan estroniaid mewn caethiwed.[[cite:" + _K + "brut1256]]",
    "Cyffyrddwyd â Llywelyn, a marchogodd. Cyn diwedd wythnos roedd y Berfeddwlad gyfan yn eiddo iddo. Aeth ymlaen i Feirionnydd a Cheredigion a Buellt, a rhoddodd y tiroedd a enillodd i’r arglwyddi Cymreig a’u collasai, heb gadw dim o’r holl diroedd a orchfygwyd iddo’i hun, medd y Brut, ‘eithyr clod a gobrwy’.[[cite:" + _K + "brut1256]] Felly y gwelai cronicl y tywysogion ef: arweinydd a ryddhaodd ei bobl ac na ofynnodd ddim yn dâl ond anrhydedd.",
    "Yn 1258 tyngodd arglwyddi Cymru lw o ffyddlondeb iddo, dan boen esgymuno, ac o’r flwyddyn honno galwai ei hun yn Dywysog Cymru.[[cite:" + _K + "brut1258,g05-dwb-llew2]] Ni ddaliasai neb o’i flaen y teitl hwnnw drwy wrogaeth rydd arglwyddi eraill Cymru. Rhwng 1256 a 1267 enillodd yn ôl ogledd Cymru gyfan o Ddyfi i Ddyfrdwy, a thiroedd eang yn y Mers canol hefyd.[[cite:g05-dwb-llew2]]",
    "## Pipton a Rhyfel y Barwniaid",
    "Roedd Lloegr bryd hynny wedi ei rhwygo gan ryfel rhwng Harri III a’i farwniaid, dan arweiniad Simon de Montfort. Yn haf 1265, a’r llanw’n troi yn ei erbyn, daeth Simon at Lywelyn. Yn Pipton, ger y Clas-ar-Wy, ar 19 Mehefin 1265, lle’r oedd y tywysog yn gwersylla ymhlith arglwyddi Powys a Deheubarth, addawodd Simon iddo yn enw’r brenin deitl Tywysog Cymru ac arglwyddiaeth ar reolwyr eraill Cymru.[[cite:mg-lloyd-pipton]] Bryd hynny y cytunwyd gyntaf ar briodas Llywelyn ag Elinor, merch Simon.[[cite:g05-dwb-eleanor]]",
    "Lladdwyd Simon yn Evesham y mis Awst hwnnw, ond ni syrthiodd Cymru Llywelyn gydag ef. Safai ei rym ar ei draed ei hun, a daeth llywodraeth y brenin i weld na roddai dim llai na heddwch llawn ddiwedd ar y rhyfel.[[cite:" + _K + "lloyd1267]]",
    "## Cytundeb Trefaldwyn, 1267",
    "Ym mis Medi 1267 daeth Harri III a chennad y pab, y Cardinal Ottobuono, i’r Amwythig. Ar 25 Medi cytunwyd ar delerau a roddai i Lywelyn bopeth a ofynnodd, ac ar y 29ain, yn Rhyd Chwima, rhyd yr Hafren islaw Trefaldwyn, gwnaeth Tywysog Cymru wrogaeth i’r brenin.[[cite:" + _K + "lloyd1267]]",
    "Galwodd J. E. Lloyd Gytundeb Trefaldwyn yn fuddugoliaeth ryfeddol i Lywelyn. Cydnabu’r goron ei hawl i deitl Tywysog Cymru, iddo ef ac i’w etifeddion ar ei ôl. Câi wrogaeth holl arglwyddi Cymru ond un, Maredudd ap Rhys o Ddryslwyn. Ildiwyd iddo Bedwar Cantref y Berfeddwlad, gyda Cheri, Cydewain, Buellt, Gwerthrynion a Brycheiniog.[[cite:" + _K + "lloyd1267]] Ychwanega’r Brut fod barwniaid Cymru i ddal eu tiroedd dano am byth, ‘ac eu galw yn dywysogion Cymru o hynny allan’, ac i’r siarter gael ei selio gan y brenin a’r legad a’i chadarnhau o awdurdod y pab.[[cite:" + _K + "brut1267]] Am yr heddwch addawodd Llywelyn 25,000 o forciau, a 5,000 yn rhagor am wrogaeth Maredudd ap Rhys, sef deng mil ar hugain y Brut.[[cite:" + _K + "brut1267," + _K + "lloyd1267]]",
    "Mae’r Bywgraffiadur Cymreig yn galw hyn yn arbrawf cyntaf gwladwriaeth Gymreig.[[cite:g05-dwb-llew2]] Am y tro cyntaf a’r unig dro, rhoddodd brenin Lloegr ei sêl ar gytundeb a enwai Gymro’n Dywysog Cymru ac a roddai iddo arglwyddiaeth ar ei genedl.",
    "!! maps",
    "## Tywysog a’i Wlad",
    "O Wynedd y llywodraethai Llywelyn. Safai ei brif lys yng Ngarth Celyn, yn Abergwyngregyn ar yr arfordir gogleddol, lle croesai’r hen ffordd o Gaer i Fôn dros Draeth Lafan.[[cite:ct-coflein-aber]] Cododd gastell newydd yn Nolforwyn uwchben yr Hafren, yn edrych tua Threfaldwyn, a sefydlodd fwrdeistref wrth ei ymyl.[[cite:g05-dwb-llew2]] Cyfraith ei dywysogaeth oedd cyfraith Hywel Dda, Cyfraith Hywel, y gyfraith a wnaeth y Cymry iddynt eu hunain, a daliai ei swyddogion ei llysoedd ar draws y wlad.",
    "!! place-ybere",
    "## Edward I a’r Wrogaeth na Roddwyd",
    "Bu farw Harri III yn 1272, a daeth ei fab Edward I i’r orsedd, brenin caled a galluog a fynnai fod yn feistr ar Brydain gyfan. Ni âi Llywelyn i wneud gwrogaeth iddo. Roedd ganddo resymau da. Roedd ei frawd Dafydd wedi ffraeo ag ef yn 1274 ac wedi mynd i Loegr, a Gruffudd ap Gwenwynwyn o Bowys hefyd, a chadwai’r brenin hwy yn ei lys a gadael iddynt anrheithio tiroedd Llywelyn o’r Mers.[[cite:g05-dwb-llew2,g05-dwb-dafydd3]] Gofynnodd y tywysog am fan diogel a nawdd ar y ffordd cyn y deuai, ac ni roddwyd hynny.",
    "Yna cymerodd y brenin ei briodferch. Roedd Elinor de Montfort wedi ei phriodi â Llywelyn drwy ddirprwy yn Ffrainc, ac yng ngaeaf 1275 i 1276 hwyliodd am Gymru. Daliwyd ei llong ar y môr gan forwyr o Fryste, a dygwyd hi i Windsor a’i chadw yno am bron i dair blynedd.[[cite:g05-dwb-eleanor]] Cynigiodd Llywelyn 6,000 o forciau am ryddhau ‘yr Arglwyddes Elinor ei wraig’. Ni ollyngai’r brenin hi.[[cite:g05-dwb-eleanor]]",
    "## Rhyfel 1277 a Chytundeb Aberconwy",
    "Ym mis Tachwedd 1276 cyhoeddodd Edward Lywelyn yn wrthryfelwr, ac yn 1277 daeth gyda byddin fawr. Torrodd ei wŷr ffordd drwy’r coedwigoedd o Gaer i’r Fflint, Rhuddlan a Chonwy, a dechrau cestyll newydd yn y Fflint a Rhuddlan.[[cite:cw-morris-1277,cw-brut-1277]] Roedd Edward wedi dysgu sut y gellid trechu Gwynedd: nid drwy ymosod ar fynyddoedd Eryri, ond drwy eu cau i mewn o’r tir a’r môr nes eu newynu. Adeg y cynhaeaf cludodd ei longau filwyr i Fôn, ysgubor Gwynedd, a chymerasant yr ŷd.[[cite:" + _K + "lloyd1277,cw-brut-1277]]",
    "Ar 7 Tachwedd 1277 cytunodd Llywelyn i delerau, yn yr hyn a elwir Cytundeb Aberconwy. Collodd y Berfeddwlad a’i holl enillion yn y de a’r Mers canol, a gwrogaeth ei farwniaid ond pump. Aeth dau o’r Pedwar Cantref, Rhufoniog a Dyffryn Clwyd, gyda’r Hob, i Ddafydd. Ond cadwodd Llywelyn ei deitl. Dywed Lloyd na ddygwyd ei deitl oddi ar y tywysog, ac mai er ffurf yn unig y gosodwyd rhai o’r telerau llymaf, a’r ddirwy fawr yn eu plith, ac yna eu gollwng.[[cite:" + _K + "lloyd1277]] Adeg y Nadolig aeth i Lundain a gwneud gwrogaeth, a rhyddhaodd y brenin Elinor.[[cite:cw-brut-1277,g05-dwb-eleanor]]",
    "Ar 13 Hydref 1278 priodwyd Llywelyn ac Elinor o’r diwedd, yn Eglwys Gadeiriol Caerwrangon, gydag Edward a’i frenhines a brenin a brenhines yr Alban yn y wledd.[[cite:g05-dwb-eleanor]] Fel Tywysoges Cymru ysgrifennodd Elinor at y brenin ar ran ei gŵr, ac mae pump o’i llythyrau wedi goroesi.[[cite:g05-dwb-eleanor]]",
    "## Gwrthryfel 1282",
    "Dilynodd pedair blynedd dawel, ond blynyddoedd caled oeddent yn y Berfeddwlad. Yn y tiroedd a gymerwyd oddi ar Lywelyn, rheolai swyddogion y brenin y Cymry yn ôl ffyrdd Lloegr. Ysgrifennodd Lloyd mai o reolaeth ormesol swyddogion y brenin y tarddodd rhyfel 1282, ac i Lywelyn gael ei dynnu iddo’n llai gan ei gamweddau ei hun na chan y cam a wnaed â’i hen bobl.[[cite:dw-lloyd-1282]]",
    "Dafydd, a oedd bellach yn un â’i frawd, a drawodd gyntaf. Ar nos 21 Mawrth 1282, gŵyl Sant Benedict a noswyl Sul y Blodau, cipiodd gastell y brenin ym Mhenarlâg a’i arglwydd, Roger Clifford.[[cite:b3g-brut-1282,dw-lloyd-1282]] O fewn dyddiau, yn ôl y cynllun, cododd tywysogion y de hefyd. Cipiodd Gruffudd ap Maredudd a Rhys ap Maelgwn, disgynyddion yr Arglwydd Rhys, dref a chastell Aberystwyth, gan arbed bywydau’r gwarchodlu am fod dyddiau’r Dioddefaint yn agos, ac ymosododd eraill ar Lanymddyfri a Charreg Cennen. Yng ngeiriau Lloyd, roedd y wlad gyfan ar dân.[[cite:b3g-brut-1282,dw-lloyd-1282]] Gwrthryfel Cymru gyfan oedd hwn, rhyfel dros ryddid y wlad, a chymerodd Llywelyn, ei thywysog, ei arweiniad.",
    "Aeth y rhyfel yn dda i Gymru. Ar 16 Mehefin trechodd y Cymry fyddin Iarll Caerloyw ger Llandeilo Fawr.[[cite:bt-irfon-lloyd]] Dridiau’n ddiweddarach, ar 19 Mehefin, bu farw Elinor, gwraig Llywelyn, yng Ngarth Celyn wrth eni eu merch Gwenllian, a chladdwyd hi ymhlith y brodyr yn Llan-faes ym Môn.[[cite:bm-brut,ct-coflein-aber]]",
    "Yn yr hydref adeiladodd gwŷr Edward bont o gychod o Fôn ar draws y Fenai. Ar 6 Tachwedd, ym Moel-y-don, daliwyd y marchogion a’i croesodd ar lan y tir mawr pan ddaeth y llanw i mewn; boddodd rhai wrth geisio mynd yn ôl, a thorrwyd y gweddill i lawr gan y Cymry. Dyma’r golled fwyaf a gafodd y Saeson yn yr holl ryfel.[[cite:t5-coflein-moelydon-battle,bt-irfon-lloyd]]",
    "## Ateb Gwŷr Eryri",
    "Y mis Tachwedd hwnnw daeth John Pecham, Archesgob Caergaint, i’r mynyddoedd i wneud heddwch. Daeth â chynnig y brenin: ystad yn Lloegr gwerth £1,000 y flwyddyn i Lywelyn pe rhoddai Gymru i fyny, a’r groesgad i Ddafydd. Gwrthododd y ddau frawd.[[cite:dw-lloyd-1282,ct-hurlock]]",
    "Cedwir yr atebion a anfonodd y Cymry yn ôl yng nghofrestr yr archesgob ei hun. Dywedodd cyngor y tywysog fod ei diroedd wedi eu dal gan ei linach er amser Camber fab Brutus. A rhoddodd pobl Eryri eu hateb eu hunain: hyd yn oed pe mynnai eu tywysog eu trosglwyddo i’r brenin, ni wnaent hwy wrogaeth i unrhyw estron nad oeddent yn gwybod dim am ei iaith, ei arferion na’i gyfreithiau.[[cite:senedd-peckham-1282,ct-hurlock]] Ni chefnai Llywelyn ar y bobl a amddiffynnodd ei gyndadau er dyddiau Camber fab Brutus.[[cite:ct-hurlock]] Dyma un o’r datganiadau balchaf o genedligrwydd Cymreig a wnaed erioed: pobl yn sefyll dros eu hiaith eu hunain, eu harferion eu hunain a’u cyfreithiau eu hunain.",
    "## Bradychu ym Muellt",
    "Roedd Edward yn cau am Eryri. Felly ddiwedd Tachwedd arweiniodd Llywelyn ran o’i fyddin i’r de i’r Mers canol, i godi gwŷr canolbarth Cymru a thynnu nerth y brenin oddi wrth Wynedd. Daeth i wlad Buellt, lle’r oedd ganddo gyfeillion, a lle’r addawyd rhagor iddo.[[cite:bt-irfon-lloyd]]",
    "Magl oedd yr addewidion hynny. Yn ôl traddodiad Cymru, cynigiodd gwŷr grymus ym Muellt a’r wlad o gwmpas obaith o gymorth, a gofyn i’r tywysog ddod i gyfarfod â hwy yn Aberedw, ar lan Gwy islaw Buellt.[[cite:" + _K + "tjones]] Mae cronicl Saesneg a gadwyd yn Hagnaby yn Swydd Lincoln yn adrodd yr un stori o’r ochr arall: roedd Roger Mortimer wedi gofyn i Lywelyn ddod i dderbyn gwrogaeth ganddo ef a’i wŷr, ac roedd Mortimer ac arglwyddi Seisnig eraill wedi trefnu i’w ddal a’i ladd drwy dwyll.[[cite:g05-stephenson]] Dywedodd J. E. Morris, hanesydd rhyfeloedd Cymreig Edward, yn blaen: yn ôl yr hanes Cymreig, denwyd y tywysog yn fradwrus i gynhadledd.[[cite:bt-morris-orewin]]",
    "Yn Aberedw, medd y traddodiad, nid cyfeillion a gafodd Llywelyn ond gelynion yn cau amdano, dan Edmund Mortimer a John Giffard. Roedd eira ar y ddaear, ac i’w taflu oddi ar ei drywydd cafodd of Aberedw i bedoli ei geffyl â’r pedolau o chwith, fel yr ymddangosai fod ei olion yn arwain y ffordd arall. Ond bradychodd yr of, Madog Goch Min Mawr, fel y’i henwir gan y traddodiad, y gyfrinach.[[cite:" + _K + "tjones]] Ymysg y creigiau uwchben afon Edw, wrth eglwys Aberedw, gelwir ogof fechan tua chwe throedfedd sgwâr yn Ogof Llywelyn hyd heddiw, ac yno, meddir, y cysgododd y tywysog yn y dyddiau olaf hynny.[[cite:f21a-lewis-aberedw]] Arhosodd y cof am yr hyn a wnaed mewn dywediad: Bradwyr Aberedw, Bradwyr Buallt.[[cite:" + _K + "tjones]]",
    "## Cilmeri, 11 Rhagfyr 1282",
    "Dywed y cronicl Cymraeg yn Llawysgrif Peniarth 20 fod Llywelyn wedi anfon ei wŷr a’i ddistain ymlaen i dderbyn gwrogaeth gwŷr Brycheiniog, fel mai ychydig o wŷr yn unig a adawyd gydag ef, ac i Roger Mortimer a Gruffudd ap Gwenwynwyn, gyda llu’r brenin, ddod arno’n ddirybudd. Lladdwyd ef a’i wŷr blaenaf ar ŵyl y Pab Damasus, ddydd Gwener 11 Rhagfyr 1282, ger Cilmeri wrth afon Irfon.[[cite:g05-coflein-irfon]] Tra oedd y tywysog oddi wrth ei fyddin, croesodd y Saeson afon Irfon dros ryd, a ddangoswyd iddynt gan Gymro yn ôl y croniclwr Seisnig, ac ymosod ar ei wŷr o’r tu ôl; er eu dal yn ddiarwybod a heb eu tywysog, safasant eu tir yn wrol.[[cite:bt-morris-orewin]] Mae’r rhan fwyaf o’r dystiolaeth yn rhoi marwolaeth Llywelyn beth pellter o’r ymladd hwnnw, gyda dyrnaid o wŷr yn unig o’i gwmpas, ac mae ei fardd yn sôn am ladd y deunaw.[[cite:g05-stephenson,g05-coflein-irfon]]",
    "Ni wyddys pwy a drawodd yr ergyd. Nid yw’r hanesion yn cytuno. Enwodd un croniclwr, Walter o Guisborough, filwr o Swydd Amwythig, Stephen de Frankton; enwodd Theophilus Jones, o draddodiad Brycheiniog, ryw Adam de Francton; a dywedodd croniclwr Llundain John Stow i Syr Roger Lestrange dorri ei ben yng nghastell Buellt.[[cite:bt-morris-orewin," + _K + "tjones]] Yr hyn sy’n glir yw i’r tywysog gael ei dorri i lawr bron ar ei ben ei hun, ymhell o’r fyddin a fyddai wedi marw drosto, wedi iddo gael ei ddenu yno gan addewidion gau.[[cite:b3g-lloyd-1283,g05-stephenson]]",
    "Cymerodd Edmund Mortimer ddau beth oddi ar ei gorff: sêl gyfrin y tywysog, a llythyr wedi ei ysgrifennu dan enwau ffug, llythyr brad. Pan glywodd yr Archesgob Pecham am hynny, rhybuddiodd ganghellor y brenin nad oedd neb i’w niweidio o’i herwydd.[[cite:g05-stephenson]] Ni wyddys byth pa enwau a guddiwyd yn y llythyr hwnnw, ond mae’n dangos fod gan y tywysog gyfeillion mewn mannau nad oedd y brenin yn ymddiried ynddynt.",
    "Pan adnabuwyd ef, torrwyd ei ben a’i anfon at y brenin, ac yna ymlaen i Lundain.[[cite:g81-lloyd-head]] Yno, yng ngeiriau’r hanesydd J. Beverley Smith, codwyd ef ar y Tŵr ar bigyn haearn a’i goroni ag eiddew, i wawdio proffwydoliaeth y coronid un o’r Brythoniaid yn Llundain.[[cite:fin1-nation-ivy]] Claddwyd ei gorff gan fynaich Abaty Cwm-hir.[[cite:g81-lloyd-head,g05-cadw-cwmhir]] Heddiw saif maen mawr ar dwmpath yng Nghilmeri, ger y fan lle syrthiodd.",
    "!! place-cilmeri",
    "-> battle-irfon-bridge-cilmeri.html | Yr ymladd ym Mhont Irfon a sut y syrthiodd y tywysog",
    "## Poni Welwch Chwi Ddiwedd y Byd?",
    "Lluniodd ei fardd, Gruffudd ab yr Ynad Coch, farwnad iddo sy’n un o gerddi mawr yr iaith Gymraeg.[[cite:me-elegy-dwb,g83-hunter-elegy]] Mae’n cadw un odl, -aw, o’r dechrau i’r diwedd, fel bod y gerdd gyfan fel petai’n wylo. Ynddi mae’r byd ei hun yn torri gan alar:[[cite:me-elegy-hunter]]",
    "> Poni welwch chwi hynt y gwynt a’r glaw? | Gruffudd ab yr Ynad Coch",
    "> Poni welwch chwi’r sŷr wedi’r syrthiaw? | Gruffudd ab yr Ynad Coch",
    "Mae’r derw’n ymdaro, mae’r môr yn bwyta’r tir, ac mae’r bardd yn gofyn pam na ddaw’r môr dros y cyfan. I’r Cymry, marwolaeth eu tywysog oedd diwedd byd.[[cite:me-elegy-hunter]]",
    "## Dafydd, y Tywysog Olaf",
    "Ni ddaeth y rhyfel i ben yng Nghilmeri. Cymerodd Dafydd deitl Tywysog Cymru ac ymladd ymlaen drwy’r gaeaf ym mynyddoedd Eryri. Syrthiodd y castell Cymreig olaf, Castell y Bere, ym mis Ebrill 1283. Ym mis Mehefin, tua gŵyl Ioan Fedyddiwr, daliwyd Dafydd gyda’i wraig a’i blant ger Bera, y mynydd uwchben Abergwyngregyn, drwy frad ei geraint, medd y cronicl Cymreig.[[cite:dw-ac-1283,ct-coflein-aber]] Yn yr Amwythig, wedi Gŵyl Fihangel, rhoddwyd ef i farwolaeth bradwr, a gosodwyd ei ben ar Dŵr Llundain wrth ymyl pen ei frawd.[[cite:dw-ac-1283,g05-dwb-dafydd3]]",
    "Dygwyd plant y tywysogion ymaith fel na allai etifedd godi eto. Anfonwyd unig blentyn Llywelyn, Gwenllian, baban blwydd oed, i briordy lleianod Urdd Gilbert yn Sempringham yn Swydd Lincoln, a bu yno ar hyd ei hoes; bu farw yn 1337.[[cite:g81-lloyd-head,gfl-vch-sempringham]] Cadwyd meibion Dafydd yng ngharchar ym Mryste.[[cite:dw-ac-1283]] Cymerodd Edward drysorau tŷ Gwynedd hefyd, yn eu plith y Groes Naid, crair y Wir Groes a gadwasai’r tywysogion.",
    "## Statud Rhuddlan, 1284",
    "Yng nghastell Rhuddlan, ar Sul Canol y Grawys 1284, a ddisgynnai’r flwyddyn honno ar 19 Mawrth, cyhoeddodd Edward Statud Cymru, Statutum Walliae, Statud Rhuddlan.[[cite:g05-bowen-statutes]] Nid Deddf Seneddol mohoni ond siarter y brenin ei hun, wedi ei chyfeirio at ‘ei holl ddeiliaid yn ei wlad yn Eryri’, a luniwyd wedi i gyfreithiau ac arferion Cymru gael eu ‘clywed yn ddyfal a’u deall yn llawn’ ger ei fron.[[cite:g19-bowen-statute]] Gosododd drefn llywodraeth y Dywysogaeth am fwy na 250 o flynyddoedd.",
    "Trodd tiroedd y tywysogion yn siroedd ar batrwm Lloegr. Roedd Môn, Caernarfon a Meirionnydd yn siroedd newydd, dan Ustus Eryri yng Nghaernarfon. Rhoddwyd y Fflint, a wnaed o Degeingl a’r tiroedd o gwmpas yr Hob, dan Ustus Caer. Daeth Aberteifi a Chaerfyrddin, hen siroedd y brenin, dan Ustus Gorllewin Cymru yng Nghaerfyrddin. Roedd gan bob sir ei siryf, ei chrwneriaid a’i beilïaid.[[cite:g19-bowen-statute]] Arhosodd gweddill Cymru, arglwyddiaethau’r Mers, gydag arglwyddi’r Mers.",
    "Daeth y Statud â chyfraith droseddol Lloegr i mewn. Ond mewn achosion am dir ac achosion personol, parhaodd Cyfraith Hywel: roedd y Cymry i’w barnu yn ôl eu cyfreithiau eu hunain, fel erioed, a’r tir i’w rannu’n gyfartal rhwng meibion o hyd, fel y bu er cyn cof. Dim ond dau beth a newidiodd yn hynny: ni allai meibion a anwyd y tu allan i briodas rannu mwyach, a lle nad oedd meibion, gallai merched etifeddu.[[cite:g05-bowen-statutes]] Ni ysgubwyd ymaith gyfraith Hywel Dda, a wasanaethodd Gymru am dri chan mlynedd, yn 1284. Parhaodd hyd y Tuduriaid.",
    "-> laws.html#after-1284 | Cyfreithiau Hywel Dda, a’r gyfraith wedi’r goncwest",
    "!! place-rhuddlan",
    "## Y Cylch Haearn",
    "Daliodd Edward ei goncwest â cherrig. Dechreuwyd y Fflint a Rhuddlan yn 1277, a Buellt ac Aberystwyth hefyd; mae Cadw yn galw’r Fflint yn fan cychwyn ‘Cylch Haearn’ Edward o gaerau ar draws gogledd Cymru.[[cite:g05-cadw-flint-more]] Yn 1283, tra oedd Dafydd yn rhydd o hyd, dechreuodd y brenin dri chastell mawr newydd, yng Nghonwy, Caernarfon a Harlech, dan ei brif saer maen o Safwy, Meistr Siâms o San Siôr.[[cite:mc-castles-unesco,g4d-cadw-conwy]]",
    "Roedd gan bob castell dref gaerog wrth ei ymyl, bwrdeistref i ymsefydlwyr o Loegr, a hwy yn unig a gâi fasnachu yno. Yng Nghonwy codwyd y castell ar union safle abaty Aberconwy, man claddu Llywelyn Fawr, a symudwyd y mynaich i fyny’r dyffryn i Faenan. Yng Nghaernarfon, lle’r oedd y tywysogion wedi trysori’r hen safle Rhufeinig, cododd Edward gaer-balas â muriau rhesog, ac yno, ar 25 Ebrill 1284, ganwyd mab i’w frenhines, Edward o Gaernarfon.[[cite:g05-cadw-caernarfon-more]] Costiodd Conwy ar ei ben ei hun tua £15,000 i Edward.[[cite:cw-cadw-chamber]]",
    "!! place-conwy",
    "Ni orffennwyd y cylch, am na ildiodd y Cymry. Pan gododd Madog ap Llywelyn yn 1294, caeodd y Cymry Edward ei hun yng Nghonwy dros y Nadolig, gydag un gasgen o win yn y seler, ac ni ellid bwydo’r castell ond o’r môr.[[cite:cw-cadw-chamber,cw-morris-1295]] Dim ond wedi’r gwrthryfel hwnnw y dechreuwyd Biwmares, yn 1295, ar y gors wrth y Fenai, yr olaf o gestyll y brenin yng Nghymru a’r perffeithiaf ohonynt, â’i gylchoedd o furiau y naill y tu mewn i’r llall.[[cite:g05-cadw-beaumaris-visit,cw-morris-1295]] Heddiw mae UNESCO yn cyfrif cestyll a muriau trefi Conwy, Caernarfon, Harlech a Biwmares ymhlith adeiladau gorau eu hoes yn Ewrop.[[cite:mc-castles-unesco]] I mi, dyma’r tyst cliriaf sydd i ba mor anodd oedd dal Cymru.",
    "!! place-harlech",
    "## Tywysog Cymru a Anwyd yng Nghymru",
    "Yn 1301 gwnaeth Edward ei fab Edward o Gaernarfon yn Dywysog Cymru, a daeth y tywysog ifanc i Gonwy y gwanwyn hwnnw i dderbyn gwrogaeth ei ddeiliaid Cymreig.[[cite:cw-cadw-chamber,e2-dwb-gllwyd]] Dywedai traddodiad diweddarach i’r brenin addo i’r Cymry dywysog a anwyd yng Nghymru na allai siarad gair o Saesneg, a dangos iddynt ei fab bach.[[cite:g05-cadw-caernarfon-more]] O’r dydd hwnnw rhoddwyd y teitl a enillodd Llywelyn drwy gytundeb gan Harri III i feibion hynaf brenhinoedd Lloegr.",
    "## Cof am y Tywysog Olaf",
    "Ni fu farw Cymru Llywelyn gydag ef. Parhaodd cyfraith Hywel yn y llysoedd. Parhaodd yr iaith y safodd gwŷr Eryri drosti ym mhob cartref. A pharhaodd y gobaith am Gymru rydd: yng ngwrthryfel Madog ap Llywelyn yn 1294, ac yn anad dim yn Owain Glyndŵr, a gymerodd deitl Tywysog Cymru eto yn 1400 ac a ymladdodd am bymtheng mlynedd dros Gymru annibynnol, gyda’i heglwys ei hun a’i phrifysgolion ei hun. Rhyfel Owain, yng ngeiriau’r Bywgraffiadur Cymreig, oedd y gwrthryfel mwyaf yn erbyn llywodraeth estron er cwymp Llywelyn ap Gruffudd.[[cite:gl-owain-dwb]]",
    "-> story-glyndwr-war.html | Rhyfel Annibyniaeth Owain Glyndŵr, 1400–1415",
    "Parhaodd trefn 1284 hyd Ddeddfau Cyfreithiau yng Nghymru 1536 a 1543, a wnaeth Gymru gyfan yn siroedd, y Mers gyda’r Dywysogaeth, ac a ysgubodd gyfraith Hywel ymaith o blaid cyfraith Lloegr. Hyd yn oed wedyn, ni ddiddymwyd Statud Rhuddlan ganddynt; arhosodd ar lyfr y statudau hyd 1887.[[cite:g19-bowen-statute]]",
    "-> story-laws-in-wales-acts.html | Cyfraith ac uno: Deddfau Cyfreithiau yng Nghymru 1536 a 1543",
    "## Darllen Rhagor",
    "Mae Brut y Tywysogion, cronicl y tywysogion, yn adrodd yr hanes flwyddyn wrth flwyddyn o ochr Cymru, ac mae argraffiad John Williams ab Ithel (1860), gyda’i Saesneg, i’w ddarllen am ddim ar-lein. Mae A History of Wales from the Earliest Times to the Edwardian Conquest J. E. Lloyd (1911), cyfrol II, yn adrodd bywyd Llywelyn yn llawn ac mae hithau am ddim hefyd. Y cofiant modern mawr yw Llywelyn ap Gruffudd, Tywysog Cymru J. Beverley Smith (1986; Saesneg 1998). Mae The Statutes of Wales Ivor Bowen (1908) yn argraffu Statud Rhuddlan yn Saesneg. Mae marwnad Gruffudd ab yr Ynad Coch yn Llyfr Coch Hergest.",
    "I mi, mae mawredd Llywelyn yn y stori gyntaf honno y mae’r Brut yn ei hadrodd amdano. Pan ddaeth ei bobl ato yn eu dagrau, gan ddweud y byddai’n well ganddynt farw dros eu rhyddid na byw mewn caethiwed, ni chyfrifodd y gost. Marchogodd drostynt, enillodd eu tir yn ôl, ac ni chadwodd ddim iddo’i hun ond anrhydedd. Dyna pam y mae’r Cymry’n dal i ymgasglu yng Nghilmeri bob mis Rhagfyr, a pham, fwy na saith gan mlynedd yn ddiweddarach, yr ydym yn dal i’w alw’n Ein Llyw Olaf.",
]

STORY = dict(id="llywelyn-and-the-conquest", era="medieval", art="book", mins=18, figs={},
  people=["llywelyn-ap-gruffudd", "dafydd-ap-gruffudd", "eleanor-de-montfort", "gwenllian-ferch-llywelyn", "gruffudd-ab-yr-ynad-coch", "llywelyn-fawr"],
  places=["cilmeri", "caernarfon", "conwy", "harlech", "beaumaris", "rhuddlan"],
  links=[("person-llywelyn-ap-gruffudd.html", "Llywelyn ap Gruffudd, Prince of Wales", "Llywelyn ap Gruffudd, Tywysog Cymru"),
         ("story-peniarth-28-and-the-four-ancient-books.html", "Peniarth 28 and the Four Ancient Books of Wales", "Peniarth 28 a Phedwar Llyfr Hynafol Cymru"),
         ("battle-irfon-bridge-cilmeri.html", "Irfon Bridge, 1282: how the prince fell", "Pont Irfon, 1282: sut y syrthiodd y tywysog"),
         ("event-statute-of-rhuddlan.html", "The Statute of Rhuddlan, 1284", "Statud Rhuddlan, 1284"),
         ("story-glyndwr-war.html", "Owain Glyndŵr’s War of Independence, 1400–1415", "Rhyfel Annibyniaeth Owain Glyndŵr, 1400–1415"),
         ("story-laws-in-wales-acts.html", "Law and union: the Laws in Wales Acts of 1536 and 1543", "Cyfraith ac uno: Deddfau Cyfreithiau yng Nghymru 1536 a 1543"),
         ("laws.html#after-1284", "The Laws of Hywel Dda (Cyfraith Hywel)", "Cyfreithiau Hywel Dda (Cyfraith Hywel)"),
         ("story-croes-naid.html", "The Croes Naid, the cross taken from Wales", "Y Groes Naid, y groes a ddygwyd o Gymru"),
         ("person-gwenllian-ferch-llywelyn.html", "Gwenllian ferch Llywelyn", "Gwenllian ferch Llywelyn"),
         ("story-bruts.html", "The Bruts: Brut y Brenhinedd and Brut y Tywysogion", "Y Brutiau: Brut y Brenhinedd a Brut y Tywysogion")],
  about=["Llywelyn ap Gruffudd", "Edwardian conquest of Wales", "Treaty of Montgomery", "Statute of Rhuddlan"],
  en=TITLE, cy=TITLE_CY,
  sumEn="Llywelyn ap Gruffudd’s Principality of Wales, the 1267 Treaty of Montgomery, the war of 1282, Cilmeri, and Edward I’s Statute of Rhuddlan and castles.",
  sumCy="Tywysogaeth Cymru Llywelyn ap Gruffudd, Cytundeb Trefaldwyn 1267, rhyfel 1282, Cilmeri, a Statud Rhuddlan a chestyll Edward I.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "llywelyn-and-the-conquest": dict(cy_slug="llywelyn-a-choncwest-edward", picture="g:person-llywelyn-ap-gruffudd",
        related=["glyndwr-war", "laws-in-wales-acts", "croes-naid", "glastonbury-grave-1191"],
        subjects=["kings", "war", "buildings"], dwb=[],
        refs=[(_O, "John Williams ab Ithel (ed.)", "Brut y Tywysogion, or The Chronicle of the Princes", "Rolls Series, 1860",
               "The Welsh chronicle of the princes, with an English translation: Bryn Derwin, the freeing of the Perfeddwlad, Montgomery and the rising of 1282. Free to read.",
               "Cronicl Cymraeg y tywysogion, gyda chyfieithiad Saesneg: Bryn Derwin, rhyddhau’r Berfeddwlad, Trefaldwyn a gwrthryfel 1282. I’w ddarllen am ddim.", _BRUT),
              (_O, "Ivor Bowen (ed.)", "The Statutes of Wales", "T. Fisher Unwin, 1908",
               "The Statute of Rhuddlan of 1284 in English, with an introduction on the government of the Principality. Free to read.",
               "Statud Rhuddlan 1284 yn Saesneg, gyda rhagymadrodd ar lywodraeth y Dywysogaeth. I’w ddarllen am ddim.", _BOWEN),
              (_B, "J. E. Lloyd", "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II", "Longmans, 1911",
               "The full story of Llywelyn ap Gruffudd, from Bryn Derwin to Cilmeri. Free to read.",
               "Hanes llawn Llywelyn ap Gruffudd, o Fryn Derwin i Gilmeri. I’w ddarllen am ddim.", _LLOYD),
              (_B, "J. Beverley Smith", "Llywelyn ap Gruffudd, Prince of Wales", "University of Wales Press, 1998 (in Welsh 1986)",
               "The great modern life of the prince.", "Cofiant modern mawr y tywysog.", ""),
              (_W, "Thomas Jones Pierce", "Llywelyn ap Gruffydd, Prince of Wales (died 1282)", "Dictionary of Welsh Biography",
               "The prince’s life in short, and ‘the first experiment in Welsh statehood’.", "Bywyd y tywysog yn fyr, ac ‘arbrawf cyntaf gwladwriaeth Gymreig’.", _DWB)]),
}


# ---------------------------------------------------------------- the two maps ('!! maps'): 1267 beside 1284
# Built on the outlines and helpers of the Laws in Wales Acts map (src/lawsacts.py), with the castles pinned from their
# latitude and longitude (src/geo/map.json, the same drawing as src/geo/la.json). Borders are approximate.
import lawsacts as _LW  # noqa: E402

PRINCIPALITY = [_LW.AN, _LW.CAE, _LW.MEI, _LW.CON, _LW.DEN, _LW.FLI, _LW.WRE, _LW.MON, _LW.RAD, _LW.BRE, _LW.CER]
MARCH_1267 = [_LW.PEM, _LW.CAR, _LW.SWA] + _LW.GLAM + _LW.GWENT
CROWN_1284 = [_LW.AN, _LW.CAE, _LW.CON, _LW.MEI, _LW.FLI, _LW.CER, _LW.CAR]
MARCH_1284 = [_LW.DEN, _LW.WRE, _LW.MON, _LW.RAD, _LW.BRE, _LW.PEM, _LW.SWA] + _LW.GLAM + _LW.GWENT
RED, GREY, BLUE = "#c8332c", "#5b6478", "#4f7fb8"
# (English, Cymraeg, latitude, longitude, label to the left?)
PINS_1267 = [("Garth Celyn", "Garth Celyn", 53.238, -4.018, False), ("Dolforwyn", "Dolforwyn", 52.546, -3.248, True),
             ("Montgomery", "Trefaldwyn", 52.562, -3.149, False)]
PINS_1284 = [("Beaumaris", "Biwmares", 53.265, -4.090, True), ("Conwy", "Conwy", 53.280, -3.826, False),
             ("Rhuddlan", "Rhuddlan", 53.289, -3.464, False), ("Flint", "Fflint", 53.250, -3.131, False),
             ("Caernarfon", "Caernarfon", 53.139, -4.277, True), ("Harlech", "Harlech", 52.860, -4.109, True),
             ("Aberystwyth", "Aberystwyth", 52.413, -4.090, True), ("Builth", "Buellt", 52.150, -3.400, False)]
CILMERI = (52.150, -3.456)


def _xy(lat, lon):
    here = os.path.dirname(os.path.abspath(__file__))
    g = json.load(open(os.path.join(here, "geo", "map.json"), encoding="utf-8"))
    return (lon - g["minx"]) * g["k"] * g["sc"], (g["maxy"] - lat) * g["sc"]


def _pins(pins, e, star=None):
    out = ""
    for en, cy, lat, lon, left in pins:
        x, y = _xy(lat, lon)
        tx, anc = (x - 9, "end") if left else (x + 9, "start")
        out += (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="#fff" stroke="#111" stroke-width="2"/>'
                f'<text class="llc-p l-en" x="{tx:.0f}" y="{y:.0f}" text-anchor="{anc}">{e(en)}</text>'
                f'<text class="llc-p l-cy" x="{tx:.0f}" y="{y:.0f}" text-anchor="{anc}">{e(cy)}</text>')
    if star:
        x, y = _xy(*star)
        out += (f'<path d="M{x:.0f} {y - 9:.0f}L{x + 3:.0f} {y - 3:.0f}L{x + 9:.0f} {y - 3:.0f}L{x + 4:.0f} {y + 2:.0f}L{x + 6:.0f} {y + 9:.0f}L{x:.0f} {y + 5:.0f}L{x - 6:.0f} {y + 9:.0f}L{x - 4:.0f} {y + 2:.0f}L{x - 9:.0f} {y - 3:.0f}L{x - 3:.0f} {y - 3:.0f}Z" fill="#e8c65a" stroke="#111" stroke-width="1.5"/>'
                f'<text class="llc-p l-en" x="{x - 12:.0f}" y="{y + 16:.0f}" text-anchor="end">Cilmeri, 1282</text>'
                f'<text class="llc-p l-cy" x="{x - 12:.0f}" y="{y + 16:.0f}" text-anchor="end">Cilmeri, 1282</text>')
    return out


def maps(bi, e):
    """'!! maps': Llywelyn's principality under the Treaty of Montgomery (1267) beside the Crown shires, the March and
    Edward I's castles after the Statute of Rhuddlan (1284)."""
    left = _LW._svg([(RED, PRINCIPALITY), (GREY, MARCH_1267)],
                    [("Principality of Wales", "Tywysogaeth Cymru", [_LW.MEI, _LW.MON], True), ("March and Crown", "Mers a Choron", _LW.GLAM, True)],
                    "Wales in 1267: Llywelyn’s Principality of Wales across the north, the middle and Ceredigion; the March and the Crown lands in the south‖Cymru yn 1267: Tywysogaeth Cymru Llywelyn ar draws y gogledd, y canolbarth a Cheredigion; y Mers a thiroedd y Goron yn y de", e)
    right = _LW._svg([(BLUE, CROWN_1284), (GREY, MARCH_1284)],
                     [("Crown shires", "Siroedd y Goron", [_LW.MEI], True), ("March", "Mers", [_LW.MON], True), ("March", "Mers", _LW.GLAM, True)],
                     "Wales in 1284: the Crown shires of the Statute of Rhuddlan in the north-west and west, the Marcher lordships elsewhere, with Edward I’s castles and Cilmeri marked‖Cymru yn 1284: siroedd y Goron dan Statud Rhuddlan yn y gogledd-orllewin a’r gorllewin, arglwyddiaethau’r Mers ym mhobman arall, gyda chestyll Edward I a Chilmeri", e)
    left = left.replace("</svg>", _pins(PINS_1267, e) + "</svg>")
    right = right.replace("</svg>", _pins(PINS_1284, e, CILMERI) + "</svg>")
    k1 = f'<ul class="lwm-key"><li><i style="background:{RED}"></i>{bi("Llywelyn’s Principality of Wales", "Tywysogaeth Cymru Llywelyn")}</li><li><i style="background:{GREY}"></i>{bi("Marcher lords and the Crown", "Arglwyddi’r Mers a’r Goron")}</li></ul>'
    k2 = f'<ul class="lwm-key"><li><i style="background:{BLUE}"></i>{bi("The Crown shires of 1284", "Siroedd y Goron, 1284")}</li><li><i style="background:{GREY}"></i>{bi("The lordships of the March", "Arglwyddiaethau’r Mers")}</li><li><i style="background:#fff;border:2px solid #111;border-radius:50%"></i>{bi("Edward I’s castles", "Cestyll Edward I")}</li></ul>'
    return (f'<figure class="lr-fig lwm llc">'
            f'<div class="lwm-two"><div><p class="lwm-h">{bi("1267: the Treaty of Montgomery", "1267: Cytundeb Trefaldwyn")}</p>{left}{k1}</div>'
            f'<div><p class="lwm-h">{bi("1284: the Statute of Rhuddlan", "1284: Statud Rhuddlan")}</p>{right}{k2}</div></div>'
            f'<figcaption>{bi("Before and after the conquest. Left: Llywelyn’s Principality of Wales at its greatest, under the Treaty of Montgomery, with his court at Garth Celyn and his castle at Dolforwyn. Right: the Crown shires made by the Statute of Rhuddlan, the lordships of the March, Edward I’s castles and Cilmeri, where Llywelyn fell. Borders are drawn from today’s council areas and the old shire lines, so they are approximate.", "Cyn ac wedi’r goncwest. Ar y chwith: Tywysogaeth Cymru Llywelyn ar ei mwyaf, dan Gytundeb Trefaldwyn, gyda’i lys yng Ngarth Celyn a’i gastell yn Nolforwyn. Ar y dde: siroedd y Goron a wnaed gan Statud Rhuddlan, arglwyddiaethau’r Mers, cestyll Edward I a Chilmeri, lle syrthiodd Llywelyn. Tynnwyd y ffiniau o ardaloedd cynghorau heddiw a hen linellau’r siroedd, felly bras ydynt.")} · {bi("Map: History of Wales", "Map: Hanes Cymru")}</figcaption></figure>')


CSS = (".llc-p { font: 600 12px/1 var(--sans, system-ui), sans-serif; fill: #fff; dominant-baseline: middle; paint-order: stroke; stroke: rgba(0,0,0,.7); stroke-width: 3px }")
