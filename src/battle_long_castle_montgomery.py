"""The Montgomery battles at ten minutes, part of the Montgomery Castle set (Ifan, 23 November 2026):
battle-montgomery-castle-taken.html (id montgomery1095, the Welsh take Roger of Montgomery's castle in 1095) and
battle-montgomery.html (id montgomery1644, the battle below the castle on 18 September 1644), ids as in ref_battles.py.
Same format as src/battle_long.py. They replace the shorter write-ups that were in src/battle_long_3min_e.py and
src/battle_long_d.py (their CITES stay there and are reused).

The new sources (prefix mg-) are in src/place_long_castle_montgomery.py, chiefly the Anglo-Saxon Chronicle (Thorpe), J. E.
Lloyd's History of Wales, Orderic Vitalis, the Hendomen pages of Powys Heritage Online, the letters of 1644 printed by
J. R. Phillips and the articles of surrender printed in Sidney Lee's edition of Lord Herbert's Autobiography. House rules
(EDITORIAL.md): the Welsh of 1095 told proudly; in 1644 both sides told plainly, and Lord Herbert for what he did. Left
out: Ernle's and Lee's hard words for Lord Herbert, and Arthur Trevor's sneers at Byron's men."""
from refs import P
from refs2 import LLOYD
from battle_long_chron1 import BRUT
from person_long_common import src

CITES, LONG = {}, {}

CITES["mg-orderic-roger"] = src("Ordericus Vitalis", "Ordericus Vitalis",
    "The Ecclesiastical History of England and Normandy, Book IV, chapters V and VII, with the translator’s notes",
    "Ordericus Vitalis, trans. Thomas Forester (Bohn, 1853–1856); melocki.org.uk",
    "Ordericus Vitalis, cyf. Thomas Forester (Bohn, 1853–1856); melocki.org.uk",
    "King William gave Roger de Montgomery first the castle of Arundel and the city of Chichester, and afterwards the "
    "earldom of Shrewsbury, ‘which town is situated on a hill by the river Severn’; ‘This earl was wise, moderate, and a "
    "lover of justice’; he gave his niece and the command of Shrewsbury to Warin the Bald, and commands to William "
    "Pantoul, Picot de Say and Corbet; Shrewsbury was a frontier garrison; the translator gives Roger’s dates as earl as "
    "1070 to 27 July 1094.",
    "Rhoddodd y Brenin Gwilym gastell Arundel a dinas Chichester i Roger de Montgomery yn gyntaf, ac wedyn iarllaeth "
    "Amwythig, ‘which town is situated on a hill by the river Severn’; roedd yr iarll hwn yn ddoeth, yn gymedrol ac yn caru "
    "cyfiawnder; rhoddodd ei nith a gofal Amwythig i Warin Foel, a swyddi i William Pantoul, Picot de Say a Corbet; caer y "
    "ffin oedd Amwythig; rhydd y cyfieithydd ddyddiadau Roger fel iarll o 1070 hyd 27 Gorffennaf 1094.",
    url="https://www.melocki.org.uk/ordericus/Book4.html")
CITES["mg-lloyd-1095n"] = src("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 404–408, with notes 23–35",
    "John Edward Lloyd (London: Longmans, Green, 1911); Internet Archive",
    "John Edward Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
    "Rufus fined Earl Hugh of Shrewsbury £3,000 for his part in the revolt of 1095 (Orderic); the details of the king’s "
    "campaign come from the Anglo-Saxon Chronicle and the History of Gruffudd ap Cynan; throughout 1096 ‘the tide of "
    "revolt ran high’: on the death of William fitz Baldwin the garrison abandoned Rhydygors; the men of Gwent beat an army "
    "at Celli Carnant, and the men of Brycheiniog, led by Gruffudd and Ifor, sons of Idnerth ap Cadwgan, routed another "
    "at Aber Llech, about three miles north-east of Ystradgynlais; Uchtryd ab Edwin and Hywel ap Gronw, with the war-band "
    "of Cadwgan ap Bleddyn, closely beset Pembroke, ‘stoutly as it was defended by Gerald’; in 1097 Rufus came again, and "
    "the Welsh and English chroniclers agree that the expedition was as barren as that of 1095.",
    "Dirwyodd Gwilym Goch yr Iarll Hugh o Amwythig £3,000 am ei ran yng ngwrthryfel 1095 (Orderic); daw manylion ymgyrch "
    "y brenin o Gronicl yr Eingl-Sacsoniaid a Hanes Gruffudd ap Cynan; drwy gydol 1096 roedd llanw’r gwrthryfel yn uchel: "
    "wedi marw William fitz Baldwin gadawodd y gwarchodlu Ryd-y-gors; trechodd gwŷr Gwent fyddin yng Ngelli Carnant, a "
    "chwalodd gwŷr Brycheiniog, dan Ruffudd ac Ifor, meibion Idnerth ap Cadwgan, un arall yn Aber Llech, tua thair milltir "
    "i’r gogledd-ddwyrain o Ystradgynlais; gwarchaeodd Uchdryd ab Edwin a Hywel ap Goronwy, gyda theulu Cadwgan ap Bleddyn, "
    "yn dynn ar Benfro, er mor gadarn yr amddiffynnai Gerallt hi; yn 1097 daeth Gwilym Goch eto, ac mae croniclwyr Cymru a "
    "Lloegr yn cytuno fod yr ymgyrch mor ddiffrwyth ag un 1095.",
    url="https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

CITES["mg-lloyd-1094"] = src("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 403–406 and 411–412, with notes 17–26",
    "John Edward Lloyd (London: Longmans, Green, 1911); Internet Archive",
    "John Edward Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
    "The Earl of Chester was busy abroad, so the defence of the northern march fell to Earl Hugh of Shrewsbury, Roger’s "
    "second son; his victory over one body of the Welsh was ‘small amends for the loss of Gwynedd and the ravaging of many "
    "villages on the Cheshire and Shropshire border’; of the Welsh leaders Cadwgan was ‘certainly the most prominent and "
    "perhaps did most to animate his countrymen to resistance’ (the A.S. Chronicle, 1097, calls him the worthiest of the "
    "Welsh elders); Gruffudd ap Cynan reappears this year: the story of his escape carried in his fetters from Chester "
    "market-place by Cynwrig the Tall of Edeirnion, and his wanderings in Ireland, Ceredigion, Ardudwy and Llŷn, ‘a homeless "
    "and hunted, but not friendless man’; he landed at Nefyn, gathered a great host of Gwynedd and took Aber Lleiniog with "
    "the slaughter of its custodian and 120 knights, playing ‘an honourable and strenuous part’, and Gwynedd was free of "
    "attack until Michaelmas 1095; Glamorgan and Brecknock were still held and attacks went from them on Gower, Kidwelly and "
    "Ystrad Tywi, ‘but the ardour of the insurgents was in no way abated’; Rufus returned to Chester without checking the "
    "storm; the History of Gruffudd ap Cynan says Gruffudd spared Rufus as David spared Saul; Robert of Bellême, earl from "
    "1098, built a castle at Carreghofa to command the Tanat and Vyrnwy, gave Ceredigion to Cadwgan, and in 1102 won the "
    "help of Cadwgan, Iorwerth and Maredudd, sons of Bleddyn.",
    "Roedd Iarll Caer yn brysur dramor, felly syrthiodd amddiffyn y gororau gogleddol ar yr Iarll Hugh o Amwythig, ail fab "
    "Roger; iawn bychan oedd ei fuddugoliaeth dros un fintai o’r Cymry am golli Gwynedd ac anrheithio llawer pentref ar ffin "
    "Swydd Gaer a Swydd Amwythig; o arweinwyr y Cymry, Cadwgan yn sicr oedd yr amlycaf, a efallai a wnaeth fwyaf i ysbrydoli "
    "ei gydwladwyr i wrthsefyll (geilw Cronicl yr Eingl-Sacsoniaid, 1097, ef y teilyngaf o henuriaid Cymru); daw Gruffudd ap "
    "Cynan yn ôl eleni: stori ei ddianc yn ei hualau o farchnad Caer ar ysgwyddau Cynwrig Hir o Edeirnion, a’i grwydro yn "
    "Iwerddon, Ceredigion, Ardudwy a Llŷn, yn ddigartref ac wedi’i hela ond nid heb gyfeillion; glaniodd yn Nefyn, casglodd "
    "lu mawr o Wynedd a chipio Aber Lleiniog gan ladd ei geidwad a 120 o farchogion, gan chwarae rhan anrhydeddus ac egnïol, "
    "a bu Gwynedd yn rhydd rhag ymosod hyd Ŵyl Fihangel 1095; daliwyd Morgannwg a Brycheiniog o hyd ac ymosodwyd ohonynt ar "
    "Ŵyr, Cydweli ac Ystrad Tywi, ond nid oerodd sêl y gwrthryfelwyr o gwbl; dychwelodd Gwilym Goch i Gaer heb atal y storm; "
    "dywed Hanes Gruffudd ap Cynan i Ruffudd arbed Gwilym fel yr arbedodd Dafydd Saul; cododd Robert o Bellême, iarll o 1098, "
    "gastell yng Ngharreghwfa i reoli Tanat ac Efyrnwy, rhoddodd Geredigion i Gadwgan, ac yn 1102 cafodd gymorth Cadwgan, "
    "Iorwerth a Maredudd, meibion Bleddyn.",
    url="https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")
CITES["mg-phil-powis"] = src("Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
    "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 251–253, 264–265 and 275–276",
    "John Roland Phillips (London: Longmans, Green, 1874); Internet Archive",
    "John Roland Phillips (Llundain: Longmans, Green, 1874); Internet Archive",
    "Parliament’s greatest losses were Sir William Fairfax and Major Fitz Simons; the victory weakened and dispersed the part "
    "of the northern army under Langdale on its way to the king; the exultation of the victors, ‘though deep, was not "
    "boisterous’, the victory being put down to the Providence of God; some Salopians urged an advance on Shrewsbury, which "
    "Meldrum meant to make until he learnt that Colonel Hunckes had reached it with his horse; Meldrum went to the siege of "
    "Liverpool, Brereton to Cheshire, hoping to besiege Chester, Mytton to Oswestry as governor; Red Castle, Lord Powis’s "
    "strong fortress above Welshpool, held the valuables of the country round and gentry who had left their houses; Lord "
    "Powis refused Meldrum’s summons and harassed the scouts from Montgomery; it blocked the way from Oswestry to Montgomery; "
    "on Monday 30 September Myddelton marched with about 300 horse and 100 foot to Welshpool, stayed there Monday night and "
    "Tuesday, drew near by moonlight on Wednesday night and waited till about two o’clock for the moon to set; the "
    "master-gunner John Arundel fired a petard against the gate, which burst open; after a sharp struggle Lord Powis, his "
    "brother, two sons and many officers and men were taken, and the castle was found well stored; on 2 November a party of "
    "Myddelton’s men was at Lampeter, and Parliament was now ‘decidedly in the ascendancy in these parts’, with Sir John Price "
    "of Newtown, whose influence was considerable, a powerful ally; nearly all the Royalist horse escaped, Byron’s to "
    "Chester and Hunckes’s to Shrewsbury; the prisoners were brought back to Montgomery; Colonel Broughton had landed from "
    "Ireland in the winter and Sir Thomas Tilsley had been sent down by the king from Oxford.",
    "Colledion mwyaf y Senedd oedd Syr William Fairfax a’r Uwchgapten Fitz Simons; gwanhaodd a chwalodd y fuddugoliaeth y "
    "rhan o fyddin y gogledd dan Langdale oedd ar ei ffordd at y brenin; roedd gorfoledd y buddugwyr yn ddwfn ond nid yn "
    "swnllyd, a rhoddwyd y fuddugoliaeth i Ragluniaeth Duw; anogodd rhai o wŷr Amwythig ymdaith ar y dref, a bwriadai "
    "Meldrum fynd nes clywed i’r Cyrnol Hunckes ei chyrraedd gyda’i wŷr meirch; aeth Meldrum i warchae Lerpwl, Brereton i "
    "Swydd Gaer, gan obeithio gwarchae ar Gaer, a Mytton i Groesoswallt yn llywodraethwr; yn y Castell Coch, caer gref yr "
    "Arglwydd Powys uwchben y Trallwng, roedd trysorau’r wlad o amgylch a bonedd a adawsai eu tai; gwrthododd yr Arglwydd "
    "Powys wŷs Meldrum a phoeni sgowtiaid Trefaldwyn; safai ar y ffordd rhwng Croesoswallt a Threfaldwyn; ddydd Llun 30 Medi "
    "aeth Myddelton gyda thua 300 o wŷr meirch a 100 o wŷr traed i’r Trallwng, aros yno nos Lun a dydd Mawrth, nesáu yng "
    "ngolau’r lleuad nos Fercher ac aros tan tua dau o’r gloch i’r lleuad fachlud; taniodd y prif ynnwr John Arundel betar "
    "yn erbyn y porth, a ffrwydrodd ar agor; wedi brwydr lem daliwyd yr Arglwydd Powys, ei frawd, dau fab a llawer o "
    "swyddogion a milwyr, a chafwyd y castell yn llawn bwyd; ar 2 Tachwedd roedd mintai o wŷr Myddelton yn Llanbedr Pont "
    "Steffan, ac roedd y Senedd bellach yn bendant ar y blaen yn y parthau hyn, gyda Syr John Price o’r Drenewydd, dyn o "
    "ddylanwad mawr, yn gynghreiriad cryf; dihangodd bron holl wŷr meirch y brenin, rhai Byron i Gaer a rhai Hunckes i "
    "Amwythig; dygwyd y carcharorion yn ôl i Drefaldwyn; glaniasai’r Cyrnol Broughton o Iwerddon yn y gaeaf, ac anfonasid "
    "Syr Thomas Tilsley gan y brenin o Rydychen.",
    url="https://archive.org/details/memoirsofcivilwa01philiala")

_PHIL = (P, "John Roland Phillips", "Memoirs of the Civil War in Wales and the Marches, 1642–1649", "Longmans, Green, London, 1874",
         "The history of the war in Wales, with the letters written from the field printed in full.",
         "Hanes y rhyfel yng Nghymru, gyda’r llythyrau a ysgrifennwyd o faes y gad yn llawn.",
         "https://archive.org/details/memoirsofcivilwa01philiala")
_LEE = (P, "Edward, Lord Herbert of Cherbury; ed. Sidney L. Lee", "The Autobiography of Edward, Lord Herbert of Cherbury",
        "John C. Nimmo, London, 1886",
        "Lord Herbert’s own life, with a continuation that prints the terms on which Montgomery Castle was given up in 1644.",
        "Hunangofiant yr Arglwydd Herbert, gyda pharhad sy’n argraffu’r telerau yr ildiwyd Castell Trefaldwyn arnynt yn 1644.",
        "https://archive.org/details/autobiographyof00herb")
_ASC = (P, "Benjamin Thorpe (ed. and trans.)", "The Anglo-Saxon Chronicle, according to the several original authorities",
        "Rolls Series, London, 1861",
        "The English chronicle that records the Welsh taking of Montgomery in 1095.",
        "Y cronicl Saesneg sy’n cofnodi’r Cymry’n cipio Trefaldwyn yn 1095.",
        "https://archive.org/details/anglosaxonchron02thor")

# ---------------------------------------------------------------- Montgomery taken, 1095
LONG["montgomery1095"] = dict(
    people=[],
    refs=[BRUT, LLOYD, _ASC],
    top="pearse",
    figs={"pearse": ("Alfred Pearseː The Welsh attack on Montgomery Castle in 1095 (Hutchinson's Story of the British Nation, 1922).jpg",
                     "Alfred Pearse", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
                     "The Welsh attack Montgomery Castle in 1095, as Alfred Pearse drew it in 1922",
                     "Y Cymry’n ymosod ar Gastell Trefaldwyn yn 1095, yn llun Alfred Pearse yn 1922", 1024, 697)},
    en=[
        "In 1095, in the second year of the great Welsh rising, the Welsh broke into the Norman castle of Montgomery on the border of Powys and killed the men who held it. It was the castle of the most powerful Norman family on the border, and its fall brought the king of England himself into Wales. J. E. Lloyd called it ‘the deed of daring which convinced Rufus that he must throw the power of the crown into the quivering balance’.[[cite:mg-asc-1095,b3e-lloyd-403]]",
        "|| When | 1095, before Michaelmas[[cite:mg-asc-1095]]",
        "|| Where | The first Montgomery, the timber castle now called Hen Domen[[cite:g05-coflein-hendomen,mg-powys-hendomen]]",
        "|| Who | The Welsh, in the rising that began in 1094[[cite:b3e-lloyd-403]]",
        "|| The garrison | The men of Earl Hugh of Shrewsbury[[cite:mg-asc-1095]]",
        "|| After | William Rufus led an army into Wales and went home with nothing[[cite:mg-asc-1095,b3e-brut-1093]]",
        "## A castle in the border forest",
        "The story of Montgomery begins with one of the Conqueror’s closest friends. Roger of Montgomery was a great lord of Normandy, and when he crossed to England in December 1067 King William gave him Arundel and Chichester, and then the earldom of Shrewsbury.[[cite:g02-powys-hendomen,mg-orderic-roger]] The monk Orderic Vitalis, whose own father served the earl, wrote that he was ‘wise, moderate, and a lover of justice’.[[cite:mg-orderic-roger]]",
        "Roger ruled Shropshire almost as a king rules his kingdom, and nearly all the leading men of the shire were his vassals.[[cite:mg-lloyd-roger]] West of Shrewsbury the land was then ‘a hunting ground in the wilderness’, held by three English thegns, Sennar, Oslac and Azor.[[cite:mg-powys-hendomen]] There, in the border forest the thegns had used as a great chase, Roger built a castle, and gave it the name of his family’s home in Normandy.[[cite:mg-lloyd-roger]] The place in Calvados was Montgommery, and the name stayed on this side of the sea for good.[[cite:g02-powys-hendomen]]",
        "It was one of a chain. Between Shrewsbury and Montgomery there are still the remains of about a dozen smaller mottes, quickly thrown up in earth and timber as outposts in the vale.[[cite:mg-powys-hendomen]]",
        "## The first Montgomery",
        "Roger’s castle is not the stone castle that stands on the rock above the town today. That was begun for Henry III about 1223.[[cite:g02-cadw-montgomery]] The first Montgomery is the great earthwork now called Hen Domen, ‘the old mound’, a mile or so to the north.[[cite:g05-coflein-hendomen,g02-powys-hendomen]]",
        "Its motte is about 8 metres high and 40 metres across, with a bailey beside it.[[cite:g05-coflein-hendomen]] On top stood a timber tower. Nobody knows how tall it was, but it was high enough to watch over Rhydwyman, the shallow crossing of the Severn just to the north, a ford that mattered in the history of this border for centuries.[[cite:g02-powys-hendomen]]",
        "We know Hen Domen better than any other castle of its kind. Philip Barker and Robert Higham dug there for some thirty years from 1960, one of the longest excavations in the country.[[cite:mg-powys-hendomen]] It is the most fully excavated timber castle in Britain.[[cite:g05-coflein-hendomen]]",
        "## The road into Wales",
        "From the first, Lloyd wrote, the new Montgomery was ‘the starting-point of organised attacks upon Welsh territory’. Ceri and Cydewain lay at the earl’s mercy, and in time Arwystli too.[[cite:mg-lloyd-roger]]",
        "Then in 1093 Rhys ap Tewdwr, king of Deheubarth, was killed, and the house of Montgomery struck deep into the south. At the start of July Earl Roger took Ceredigion and built the first Norman castle at the mouth of the Teifi, where Cardigan stands. Dyfed was given to his son Arnulf, who made his seat at Pembroke.[[cite:g11-lloyd-struggle,b3e-lloyd-400]] For a short time it seemed that half of Wales might belong to one Norman family.",
        "Roger did not live to see what followed. He died on 27 July 1094, and was buried in the abbey he had founded at Shrewsbury. His son Hugh became Earl of Shrewsbury and lord of Montgomery.[[cite:mg-orderic-roger,mg-powys-hendomen]]",
        "## The Welsh rise, 1094",
        "In the spring of 1094, while King William Rufus was in Normandy, the Welsh rose. The Brut says they could not bear the cruelty of the French any longer. The rising began in Gwynedd, where every castle west of the Conwy was taken by storm, Môn was won back, and a Norman army sent to recover them was beaten at Coed Yspwys by Cadwgan ap Bleddyn.[[cite:b3e-lloyd-403,b3e-brut-1092]]",
        "The south followed. Before the year was out the Welsh had thrown down every castle in Ceredigion and Dyfed but two, Pembroke and Rhyd-y-gors.[[cite:b3e-brut-1092,b3e-lloyd-403]] Lloyd called the years from 1093 to 1099 ‘the crisis of the Norman attempt to subjugate Wales’. The Welsh, he wrote, were ‘fully alive to the danger which threatened their existence as a nation’, and they resisted as the hour demanded.[[cite:g11-lloyd-struggle,b3e-lloyd-400]]",
        "-> battle-coed-yspwys.html | Coed Yspwys, 1094",
        "## The leaders of the rising",
        "Of all the Welsh leaders, Lloyd thought Cadwgan ap Bleddyn the most prominent, the man who perhaps did most to stir his countrymen to resist. Even the English chronicle, under the year 1097, called him the worthiest of the Welsh elders.[[cite:mg-lloyd-1094]]",
        "The same year Gruffudd ap Cynan came back. The story told of him is that young Cynwrig the Tall of Edeirnion carried him off in his fetters from Chester market-place while the burgesses were at dinner, and bore him on his shoulders to safety. Lloyd trusted the account of his wanderings after that, in Ireland, in Ceredigion, in Ardudwy and in Llŷn: ‘a homeless and hunted, but not friendless man’.[[cite:mg-lloyd-1094]]",
        "Gruffudd landed at Nefyn, gathered a great host of the men of Gwynedd, and took the castle of Aber Lleiniog in Môn, killing its keeper and a hundred and twenty knights. Lloyd says he played ‘an honourable and strenuous part’ in the war, and Gwynedd was left free of attack until Michaelmas 1095.[[cite:mg-lloyd-1094]]",
        "Earl Hugh of Shrewsbury, the new lord of Montgomery, was left to defend the whole northern March, for the Earl of Chester was busy abroad. He won a victory over one band of the Welsh, but Lloyd called it ‘small amends for the loss of Gwynedd’ and of many villages on the Cheshire and Shropshire border.[[cite:mg-lloyd-1094]]",
        "In the south the Norman lords of Glamorgan and Brycheiniog still held firm, and from there they struck at Gower, Cydweli and Ystrad Tywi. It did them little good. ‘The ardour of the insurgents,’ Lloyd wrote, ‘was in no way abated.’[[cite:mg-lloyd-1094]]",
        "## The fall of Montgomery, 1095",
        "The king came back to England at the end of 1094, but he could do nothing for the March. Most of 1095 went in putting down a rising of his own barons under Earl Robert of Northumberland, and the Norman lords on the border did little.[[cite:b3e-lloyd-403]] Earl Hugh of Shrewsbury was himself caught up in that rising, and Rufus later fined him £3,000 for his part in it.[[cite:mg-lloyd-1095n]]",
        "The Welsh did not wait. While the king was laying siege to Earl Robert at Bamburgh, far away in the north, word came to him from the border.[[cite:mg-asc-1095]]",
        "> It became known to the king that the Welshmen in Wales had demolished a castle called Montgomery, and slain earl Hugh’s men who had to hold it. | The Anglo-Saxon Chronicle, the year 1095",
        "Lloyd took the news from this chronicle, in the manuscript known as E.[[cite:b3e-lloyd-403]] The capture of the border castle, he wrote, was ‘to the imminent danger of South-western Shropshire’.[[cite:b3e-lloyd-403]] Montgomery was the gate of Shropshire as well as the gate into Wales, and now it was in Welsh hands.",
        "Samuel Lewis, writing his Topographical Dictionary of Wales in the nineteenth century, gives a fuller story. He says the castle was at that time ‘considered the strongest and best fortified of any in the Marches’. The Welsh, he says, made breaches in its walls by digging beneath them, then carried it by storm.[[cite:mg-lewis-1095]]",
        "## What the sources say",
        "The Welsh chronicle does not name Montgomery. It speaks of the year as a whole, and of the Welsh standing firm against every army sent against them.[[cite:b3e-lloyd-403,b3e-brut-1093]] It is the English chronicle that records the castle, and it records the men killed in it as Earl Hugh’s own.[[cite:mg-asc-1095]]",
        "Hen Domen tells the same story from the ground. The family of Montgomery held the motte for only about thirty years, and in 1095, in the time of Roger’s son Hugh, the Welsh attacked and the garrison was killed.[[cite:mg-powys-hendomen]]",
        "## The king comes",
        "The fall of Montgomery brought William Rufus into Wales. He ordered a second army to be raised in haste, and after Michaelmas he marched in.[[cite:mg-asc-1095]] The army entered north Wales in October in great strength, divided into columns that were to meet in Eryri. Woodcutters went ahead to clear the thickets that gave the Welsh cover.[[cite:b3e-lloyd-403]]",
        "About 1 November the whole army gathered at Mur y Castell in northern Ardudwy, the Roman fort of Tomen y Mur.[[cite:b3e-lloyd-403,g01-heneb-tomen]] The History of Gruffudd ap Cynan says the king meant to leave not so much as a dog alive. Gruffudd gathered the host of the whole kingdom to meet him in the narrow places, and was ‘now before, now behind, now on the right, now on the left of them’.[[cite:b3e-hgc-9]]",
        "The Welsh had carried their cattle and goods to Môn and Eryri, and they wore the invaders down with one ambush after another.[[cite:b3e-lloyd-403]] The English chronicle says ‘the Welsh went constantly before into mountains and moors, so that it was impossible to come at them’.[[cite:mg-asc-1095]] The Brut puts it more proudly: the Britons ‘had taken to their fastnesses in the woods and glens’, and William ‘returned home empty, without having gained anything’.[[cite:b3e-brut-1093]]",
        "Rufus was content with the show of strength he had made, and went back to Chester without having checked the storm at all.[[cite:b3e-lloyd-403]] The History of Gruffudd ap Cynan goes further, in its pride. It says that only the greatness of Gruffudd’s heart spared the king’s life, as David once spared Saul.[[cite:mg-lloyd-1094]]",
        "## The rising goes on, 1096",
        "Montgomery was the spark, but the fire kept burning. Throughout 1096, Lloyd wrote, ‘the tide of revolt ran high’. The garrison of Rhyd-y-gors abandoned its castle. The men of Gwent beat an army at Celli Carnant, and the men of Brycheiniog, led by Gruffudd and Ifor, sons of Idnerth, routed another at Aber Llech.[[cite:mg-lloyd-1095n]]",
        "Uchtryd ab Edwin and Hywel ap Gronw, with the war-band of Cadwgan ap Bleddyn, laid siege to Pembroke itself, and only the cunning of its castellan, Gerald of Windsor, saved it.[[cite:mg-lloyd-1095n,b3e-gerald-pembroke]] When the king came again in 1097, the Welsh and English chroniclers agree that he gained no more than in 1095.[[cite:mg-lloyd-1095n]] The Brut says the Britons, ‘happy and unintimidated, defended their country’.[[cite:b3e-brut-1095]]",
        "-> battle-gelli-carnant.html | Gelli Carnant, 1096",
        "-> battle-aberllech.html | Aberllech, 1096",
        "-> battle-the-siege-of-pembroke.html | The siege of Pembroke, 1096",
        "## The end of Earl Hugh",
        "In 1098 the two earls named Hugh, of Chester and of Shrewsbury, came against Gwynedd and crossed into Môn. Then the fleet of Magnus, king of Norway, came into the strait. As the two sides shot at one another from sea and land, the Brut says, Earl Hugh of Shrewsbury was wounded in the face ‘by the hand of the king himself’.[[cite:b3e-brut-1096,b3e-hgc-9]] The lord of Montgomery died there. His body was found when the tide went out, and he was buried in his father’s abbey at Shrewsbury.[[cite:g11-orderic-x]]",
        "-> battle-the-menai-1098.html | The Menai, 1098",
        "## Castell Baldwin",
        "The house of Montgomery did not last much longer. Hugh’s brother Robert of Bellême became earl in 1098, and in 1102 he rose against Henry I and lost everything. The fall of the family, ‘in the height of its power and glory’, gave Powys some years of advantage.[[cite:mg-lloyd-1102,mg-powys-hendomen]]",
        "Henry I gave the castle of Montgomery to Baldwin de Bollers before 1121, and so it came to be called in Welsh Castell Baldwin.[[cite:mg-lloyd-baldwin]] His family held the old motte until 1207, and Baldwin’s name, Maldwyn in Welsh, passed in time to the town and to the whole county.[[cite:mg-powys-hendomen]]",
        "The Welsh did not leave Castell Baldwin in peace. Samuel Lewis says that in 1114 Owain, brother of Gruffudd ap Rhys, was held prisoner there, and escaped to the court of Gruffudd ap Cynan.[[cite:mg-lewis-1095]] In 1152 Llywelyn, son of Madog ap Maredudd, king of Powys, killed Stephen, son of Baldwin, the lord of Montgomery.[[cite:mg-lloyd-baldwin]]",
        "Robert of Bellême ruled the border for four years. The one work against the Welsh that is recorded of him is a new castle at Carreghwfa, to command the valleys of the Tanat and the Efyrnwy. He gave Ceredigion to Cadwgan, and in 1102, when he rose against the king, Cadwgan, Iorwerth and Maredudd, the sons of Bleddyn, took his side.[[cite:mg-lloyd-1094]]",
        "## Montgomery after 1095",
        "The old castle stayed on the front line of the wars of Wales for more than a century. In 1223 Henry III began a new castle of stone on the rock a mile to the south, in answer to the power of Llywelyn the Great, and the royal rolls of that autumn speak of New Montgomery.[[cite:g02-cadw-montgomery,mg-lloyd-newmont]] That castle was attacked by Llywelyn in 1228 and 1231, and by his son Dafydd in 1245.[[cite:g02-cadw-montgomery]]",
        "The mound of Hen Domen still stands beside a narrow lane outside the town, with Offa’s Dyke a little to the east of it.[[cite:mg-powys-hendomen]] It is the place where, in 1095, the Welsh took back the gate of their own country.",
        "-> place-montgomery-castle.html | Montgomery Castle, the whole story",
        "-> battle-montgomery.html | The battle of Montgomery, 1644",
    ],
    cy=[
        "Yn 1095, yn ail flwyddyn gwrthryfel mawr y Cymry, torrodd y Cymry i mewn i gastell Normanaidd Trefaldwyn ar ffin Powys a lladd y gwŷr a’i daliai. Castell y teulu Normanaidd cryfaf ar y ffin ydoedd, a daeth ei gwymp â brenin Lloegr ei hun i Gymru. Galwodd J. E. Lloyd hi’n weithred feiddgar a argyhoeddodd Gwilym Goch fod rhaid iddo daflu grym y goron i’r glorian sigledig.[[cite:mg-asc-1095,b3e-lloyd-403]]",
        "|| Pryd | 1095, cyn gŵyl Fihangel[[cite:mg-asc-1095]]",
        "|| Ble | Y Drefaldwyn gyntaf, y castell pren a elwir heddiw Hen Domen[[cite:g05-coflein-hendomen,mg-powys-hendomen]]",
        "|| Pwy | Y Cymry, yn y gwrthryfel a ddechreuodd yn 1094[[cite:b3e-lloyd-403]]",
        "|| Y gwarchodlu | Gwŷr yr Iarll Hugh o Amwythig[[cite:mg-asc-1095]]",
        "|| Wedyn | Arweiniodd Gwilym Goch fyddin i Gymru ac aeth adref heb ddim[[cite:mg-asc-1095,b3e-brut-1093]]",
        "## Castell yn fforest y ffin",
        "Mae hanes Trefaldwyn yn dechrau gydag un o gyfeillion agosaf y Concwerwr. Arglwydd mawr yn Normandi oedd Roger de Montgomery, a phan groesodd i Loegr ym mis Rhagfyr 1067 rhoddodd y Brenin Gwilym Arundel a Chichester iddo, ac wedyn iarllaeth Amwythig.[[cite:g02-powys-hendomen,mg-orderic-roger]] Ysgrifennodd y mynach Orderic Vitalis, y bu ei dad ei hun yng ngwasanaeth yr iarll, ei fod yn ddoeth, yn gymedrol ac yn caru cyfiawnder.[[cite:mg-orderic-roger]]",
        "Rheolai Roger Swydd Amwythig bron fel y rheola brenin ei deyrnas, ac roedd bron pob un o brif wŷr y sir yn ddeiliaid iddo.[[cite:mg-lloyd-roger]] I’r gorllewin o Amwythig ‘tir hela yn yr anialwch’ oedd y wlad bryd hynny, yn nwylo tri thegn Seisnig, Sennar, Oslac ac Azor.[[cite:mg-powys-hendomen]] Yno, yn fforest y ffin a fu’n helfa fawr i’r thegniaid, cododd Roger gastell, a rhoi iddo enw cartref ei deulu yn Normandi.[[cite:mg-lloyd-roger]] Montgommery oedd y lle yn Calvados, ac arhosodd yr enw ar yr ochr hon i’r môr am byth.[[cite:g02-powys-hendomen]]",
        "Un mewn cadwyn ydoedd. Rhwng Amwythig a Threfaldwyn mae olion rhyw ddwsin o fwntiau llai o hyd, a godwyd ar frys o bridd a phren fel gwylfeydd yn y dyffryn.[[cite:mg-powys-hendomen]]",
        "## Y Drefaldwyn gyntaf",
        "Nid castell Roger yw’r castell carreg sy’n sefyll ar y graig uwchben y dref heddiw. Dechreuwyd hwnnw i Harri III tua 1223.[[cite:g02-cadw-montgomery]] Y Drefaldwyn gyntaf yw’r gwrthglawdd mawr a elwir heddiw Hen Domen, filltir neu fwy i’r gogledd.[[cite:g05-coflein-hendomen,g02-powys-hendomen]]",
        "Mae’r mwnt tua 8 metr o uchder a 40 metr ar draws, gyda beili wrth ei ochr.[[cite:g05-coflein-hendomen]] Ar ei ben safai tŵr pren. Ni ŵyr neb pa mor uchel ydoedd, ond roedd yn ddigon uchel i wylio dros Rydwyman, y groesfan fas ar afon Hafren ychydig i’r gogledd, rhyd a fu’n bwysig yn hanes y ffin hon am ganrifoedd.[[cite:g02-powys-hendomen]]",
        "Rydym yn adnabod Hen Domen yn well nag unrhyw gastell arall o’i fath. Bu Philip Barker a Robert Higham yn cloddio yno am ryw ddeng mlynedd ar hugain o 1960, un o’r cloddiadau hiraf yn y wlad.[[cite:mg-powys-hendomen]] Dyma’r castell pren a gloddiwyd fwyaf trylwyr ym Mhrydain.[[cite:g05-coflein-hendomen]]",
        "## Y ffordd i mewn i Gymru",
        "O’r dechrau, ysgrifennodd Lloyd, y Drefaldwyn newydd oedd man cychwyn ymosodiadau trefnus ar dir Cymru. Roedd Ceri a Chedewain ar drugaredd yr iarll, ac Arwystli hefyd ymhen amser.[[cite:mg-lloyd-roger]]",
        "Yna yn 1093 lladdwyd Rhys ap Tewdwr, brenin Deheubarth, a thrawodd tŷ Montgomery yn ddwfn i’r de. Ddechrau Gorffennaf cipiodd yr Iarll Roger Geredigion a chodi’r castell Normanaidd cyntaf wrth aber Teifi, lle saif Aberteifi. Rhoddwyd Dyfed i’w fab Arnulf, a wnaeth ei gartref ym Mhenfro.[[cite:g11-lloyd-struggle,b3e-lloyd-400]] Am ychydig, ymddangosai y gallai hanner Cymru berthyn i un teulu Normanaidd.",
        "Ni fu Roger fyw i weld yr hyn a ddilynodd. Bu farw ar 27 Gorffennaf 1094, a’i gladdu yn yr abaty a sefydlodd yn Amwythig. Daeth ei fab Hugh yn Iarll Amwythig ac yn arglwydd Trefaldwyn.[[cite:mg-orderic-roger,mg-powys-hendomen]]",
        "## Y Cymry’n codi, 1094",
        "Yng ngwanwyn 1094, tra oedd y Brenin Gwilym Goch yn Normandi, cododd y Cymry. Dywed y Brut na allent oddef creulondeb y Ffrancod mwyach. Dechreuodd y gwrthryfel yng Ngwynedd, lle cymerwyd pob castell i’r gorllewin o Gonwy drwy ruthr, adenillwyd Môn, a threchwyd byddin Normanaidd a anfonwyd i’w hadfer yng Nghoed Yspwys gan Gadwgan ap Bleddyn.[[cite:b3e-lloyd-403,b3e-brut-1092]]",
        "Dilynodd y de. Cyn diwedd y flwyddyn roedd y Cymry wedi bwrw i lawr bob castell yng Ngheredigion a Dyfed ond dau, Penfro a Rhyd-y-gors.[[cite:b3e-brut-1092,b3e-lloyd-403]] Galwodd Lloyd y blynyddoedd o 1093 hyd 1099 yn argyfwng ymgais y Normaniaid i ddarostwng Cymru. Roedd y Cymry, meddai, yn gwbl effro i’r perygl a fygythiai eu bodolaeth fel cenedl, a gwrthsafasant fel y mynnai’r awr.[[cite:g11-lloyd-struggle,b3e-lloyd-400]]",
        "-> battle-coed-yspwys.html | Coed Yspwys, 1094",
        "## Arweinwyr y gwrthryfel",
        "O holl arweinwyr y Cymry, Cadwgan ap Bleddyn oedd yr amlycaf ym marn Lloyd, y gŵr a wnaeth fwyaf efallai i ysbrydoli ei gydwladwyr i wrthsefyll. Galwodd hyd yn oed y cronicl Saesneg ef, dan y flwyddyn 1097, yn deilyngaf o henuriaid Cymru.[[cite:mg-lloyd-1094]]",
        "Yr un flwyddyn daeth Gruffudd ap Cynan yn ôl. Yn ôl y stori amdano, cariodd y llanc Cynwrig Hir o Edeirnion ef yn ei hualau o farchnad Caer tra oedd y bwrdeisiaid wrth eu cinio, a’i ddwyn ar ei ysgwyddau i ddiogelwch. Ymddiriedai Lloyd yn hanes ei grwydro wedi hynny, yn Iwerddon, yng Ngheredigion, yn Ardudwy ac yn Llŷn: yn ddigartref ac wedi’i hela, ond nid heb gyfeillion.[[cite:mg-lloyd-1094]]",
        "Glaniodd Gruffudd yn Nefyn, casglodd lu mawr o wŷr Gwynedd, a chipio castell Aber Lleiniog ym Môn, gan ladd ei geidwad a chant ac ugain o farchogion. Dywed Lloyd iddo chwarae rhan ‘anrhydeddus ac egnïol’ yn y rhyfel, a gadawyd Gwynedd yn rhydd rhag ymosod hyd Ŵyl Fihangel 1095.[[cite:mg-lloyd-1094]]",
        "Gadawyd yr Iarll Hugh o Amwythig, arglwydd newydd Trefaldwyn, i amddiffyn holl ororau’r gogledd, gan fod Iarll Caer yn brysur dramor. Enillodd fuddugoliaeth dros un fintai o’r Cymry, ond galwodd Lloyd hi’n iawn bychan am golli Gwynedd a llawer pentref ar ffin Swydd Gaer a Swydd Amwythig.[[cite:mg-lloyd-1094]]",
        "Yn y de daliai arglwyddi Normanaidd Morgannwg a Brycheiniog eu tir o hyd, ac oddi yno trawsant ar Ŵyr, Cydweli ac Ystrad Tywi. Ni thyciodd fawr iddynt. ‘Nid oerodd sêl y gwrthryfelwyr,’ ysgrifennodd Lloyd, ‘o gwbl.’[[cite:mg-lloyd-1094]]",
        "## Cwymp Trefaldwyn, 1095",
        "Daeth y brenin yn ôl i Loegr ddiwedd 1094, ond ni allai wneud dim dros y Mers. Aeth y rhan fwyaf o 1095 i roi taw ar wrthryfel ei farwniaid ei hun dan yr Iarll Robert o Northumberland, ac ychydig a wnaeth arglwyddi Normanaidd y ffin.[[cite:b3e-lloyd-403]] Roedd yr Iarll Hugh o Amwythig ei hun yn rhan o’r gwrthryfel hwnnw, a dirwyodd Gwilym Goch ef wedyn £3,000 am ei ran ynddo.[[cite:mg-lloyd-1095n]]",
        "Ni arhosodd y Cymry. Tra oedd y brenin yn gwarchae ar yr Iarll Robert yn Bamburgh, ymhell yn y gogledd, daeth gair iddo o’r ffin.[[cite:mg-asc-1095]]",
        "> Daeth yn hysbys i’r brenin fod y Cymry yng Nghymru wedi chwalu castell o’r enw Montgomery, a lladd gwŷr yr iarll Hugh a oedd i’w ddal. | Cronicl yr Eingl-Sacsoniaid, y flwyddyn 1095",
        "O’r cronicl hwn, yn y llawysgrif a elwir E, y cafodd Lloyd yr hanes.[[cite:b3e-lloyd-403]] Roedd cipio castell y ffin, meddai, yn berygl enbyd i dde-orllewin Swydd Amwythig.[[cite:b3e-lloyd-403]] Roedd Trefaldwyn yn borth i Swydd Amwythig yn ogystal ag yn borth i Gymru, ac yn awr roedd yn nwylo’r Cymry.",
        "Mae Samuel Lewis, wrth ysgrifennu ei Topographical Dictionary of Wales yn y bedwaredd ganrif ar bymtheg, yn rhoi hanes llawnach. Dywed mai’r castell bryd hynny oedd y cryfaf a’r gorau ei amddiffynfeydd yn y Mers. Gwnaeth y Cymry, meddai, fylchau yn ei furiau drwy gloddio odanynt, ac yna ei gymryd drwy ruthr.[[cite:mg-lewis-1095]]",
        "## Yr hyn a ddywed y ffynonellau",
        "Nid yw’r cronicl Cymraeg yn enwi Trefaldwyn. Sôn am y flwyddyn yn ei chrynswth a wna, ac am y Cymry’n sefyll yn gadarn yn erbyn pob byddin a ddaeth yn eu herbyn.[[cite:b3e-lloyd-403,b3e-brut-1093]] Y cronicl Saesneg sy’n cofnodi’r castell, ac mae’n cofnodi mai gwŷr yr Iarll Hugh ei hun oedd y rhai a laddwyd ynddo.[[cite:mg-asc-1095]]",
        "Mae Hen Domen yn adrodd yr un hanes o’r ddaear. Am ryw ddeng mlynedd ar hugain yn unig y daliodd teulu Montgomery y mwnt, ac yn 1095, yn amser Hugh fab Roger, ymosododd y Cymry a lladdwyd y gwarchodlu.[[cite:mg-powys-hendomen]]",
        "## Y brenin yn dod",
        "Daeth cwymp Trefaldwyn â Gwilym Goch i Gymru. Gorchmynnodd godi ail fyddin ar frys, ac wedi gŵyl Fihangel gorymdeithiodd i mewn.[[cite:mg-asc-1095]] Daeth y fyddin i ogledd Cymru ym mis Hydref yn gryf iawn, wedi’i rhannu’n golofnau a oedd i gyfarfod yn Eryri. Aeth torwyr coed o’u blaen i glirio’r prysgwydd a roddai gysgod i’r Cymry.[[cite:b3e-lloyd-403]]",
        "Tua 1 Tachwedd ymgasglodd yr holl fyddin ym Mur y Castell yng ngogledd Ardudwy, y gaer Rufeinig yn Nhomen y Mur.[[cite:b3e-lloyd-403,g01-heneb-tomen]] Dywed Hanes Gruffudd ap Cynan fod y brenin yn bwriadu peidio â gadael cymaint â chi yn fyw. Casglodd Gruffudd lu’r deyrnas gyfan i’w gyfarfod yn y mannau cyfyng, a bu ‘weithiau o’u blaen, weithiau o’u hôl, weithiau ar y dde, weithiau ar y chwith iddynt’.[[cite:b3e-hgc-9]]",
        "Roedd y Cymry wedi cludo eu gwartheg a’u heiddo i Fôn ac Eryri, a blinasant y goresgynwyr ag un cuddrod ar ôl y llall.[[cite:b3e-lloyd-403]] Dywed y cronicl Saesneg fod y Cymry’n mynd o hyd o’u blaen i’r mynyddoedd a’r rhosydd, fel nad oedd modd dod atynt.[[cite:mg-asc-1095]] Mae’r Brut yn ei ddweud yn falchach: roedd y Brytaniaid wedi cilio i’w cadarnleoedd yn y coedydd a’r glynnoedd, ac aeth Gwilym adref yn waglaw heb ennill dim.[[cite:b3e-brut-1093]]",
        "Bodlonodd Gwilym Goch ar y sioe o nerth a wnaeth, a dychwelodd i Gaer heb atal y storm o gwbl.[[cite:b3e-lloyd-403]] Mae Hanes Gruffudd ap Cynan yn mynd ymhellach, yn ei falchder. Dywed mai mawredd calon Gruffudd yn unig a arbedodd fywyd y brenin, fel yr arbedodd Dafydd Saul gynt.[[cite:mg-lloyd-1094]]",
        "## Y gwrthryfel yn parhau, 1096",
        "Trefaldwyn oedd y wreichionen, ond daliodd y tân i losgi. Drwy gydol 1096, ysgrifennodd Lloyd, roedd llanw’r gwrthryfel yn uchel. Gadawodd gwarchodlu Rhyd-y-gors ei gastell. Trechodd gwŷr Gwent fyddin yng Ngelli Carnant, a chwalodd gwŷr Brycheiniog, dan Ruffudd ac Ifor, meibion Idnerth, un arall yn Aber Llech.[[cite:mg-lloyd-1095n]]",
        "Gwarchaeodd Uchdryd ab Edwin a Hywel ap Goronwy, gyda theulu Cadwgan ap Bleddyn, ar Benfro ei hun, a dim ond cyfrwystra ei chastellydd, Gerallt de Windsor, a’i hachubodd.[[cite:mg-lloyd-1095n,b3e-gerald-pembroke]] Pan ddaeth y brenin eto yn 1097, mae croniclwyr Cymru a Lloegr yn cytuno nad enillodd fwy nag yn 1095.[[cite:mg-lloyd-1095n]] Dywed y Brut i’r Brytaniaid, yn llawen a di-ofn, amddiffyn eu gwlad.[[cite:b3e-brut-1095]]",
        "-> battle-gelli-carnant.html | Gelli Carnant, 1096",
        "-> battle-aberllech.html | Aberllech, 1096",
        "-> battle-the-siege-of-pembroke.html | Gwarchae Penfro, 1096",
        "## Diwedd yr Iarll Hugh",
        "Yn 1098 daeth y ddau iarll o’r enw Hugh, o Gaer ac o Amwythig, yn erbyn Gwynedd a chroesi i Fôn. Yna daeth llynges Magnus, brenin Norwy, i’r culfor. Wrth i’r ddwy ochr saethu at ei gilydd o’r môr ac o’r tir, medd y Brut, clwyfwyd yr Iarll Hugh o Amwythig yn ei wyneb gan law’r brenin ei hun.[[cite:b3e-brut-1096,b3e-hgc-9]] Bu farw arglwydd Trefaldwyn yno. Cafwyd ei gorff pan aeth y llanw allan, a’i gladdu yn abaty ei dad yn Amwythig.[[cite:g11-orderic-x]]",
        "-> battle-the-menai-1098.html | Y Fenai, 1098",
        "## Castell Baldwin",
        "Ni pharhaodd tŷ Montgomery lawer yn hwy. Daeth Robert de Bellême, brawd Hugh, yn iarll yn 1098, ac yn 1102 cododd yn erbyn Harri I a cholli’r cyfan. Rhoddodd cwymp y teulu, ar anterth ei rym a’i ogoniant, rai blynyddoedd o fantais i Bowys.[[cite:mg-lloyd-1102,mg-powys-hendomen]]",
        "Rhoddodd Harri I gastell Trefaldwyn i Baldwin de Bollers cyn 1121, ac felly y daeth i’w alw’n Gastell Baldwin yn Gymraeg.[[cite:mg-lloyd-baldwin]] Daliodd ei deulu yr hen fwnt hyd 1207, ac aeth enw Baldwin, Maldwyn yn Gymraeg, ymhen amser i’r dref ac i’r sir gyfan.[[cite:mg-powys-hendomen]]",
        "Ni adawodd y Cymry lonydd i Gastell Baldwin. Dywed Samuel Lewis i Owain, brawd Gruffudd ap Rhys, gael ei garcharu yno yn 1114, ac iddo ddianc at lys Gruffudd ap Cynan.[[cite:mg-lewis-1095]] Yn 1152 lladdodd Llywelyn, mab Madog ap Maredudd, brenin Powys, Stephen fab Baldwin, arglwydd Trefaldwyn.[[cite:mg-lloyd-baldwin]]",
        "Rheolodd Robert o Bellême y ffin am bedair blynedd. Yr unig waith yn erbyn y Cymry a gofnodir amdano yw castell newydd yng Ngharreghwfa, i reoli dyffrynnoedd Tanat ac Efyrnwy. Rhoddodd Geredigion i Gadwgan, ac yn 1102, pan gododd yn erbyn y brenin, ochrodd Cadwgan, Iorwerth a Maredudd, meibion Bleddyn, gydag ef.[[cite:mg-lloyd-1094]]",
        "## Trefaldwyn wedi 1095",
        "Arhosodd yr hen gastell ar reng flaen rhyfeloedd Cymru am fwy na chanrif. Yn 1223 dechreuodd Harri III gastell newydd o gerrig ar y graig filltir i’r de, mewn ymateb i rym Llywelyn Fawr, ac mae rholiau’r brenin yr hydref hwnnw’n sôn am Drefaldwyn Newydd.[[cite:g02-cadw-montgomery,mg-lloyd-newmont]] Ymosododd Llywelyn ar y castell hwnnw yn 1228 a 1231, a’i fab Dafydd yn 1245.[[cite:g02-cadw-montgomery]]",
        "Saif twmpath Hen Domen o hyd wrth lôn gul y tu allan i’r dref, a Chlawdd Offa ychydig i’r dwyrain ohono.[[cite:mg-powys-hendomen]] Dyma’r lle, yn 1095, yr adenillodd y Cymry borth eu gwlad eu hunain.",
        "-> place-montgomery-castle.html | Castell Trefaldwyn, yr hanes i gyd",
        "-> battle-montgomery.html | Brwydr Trefaldwyn, 1644",
    ],
)

# ---------------------------------------------------------------- Montgomery, 1644
LONG["montgomery1644"] = dict(
    people=["george-herbert"],
    refs=[_PHIL, _LEE],
    figs={"pano": ("Montgomery_Castle,_Wales,_Panorama_I.jpg", "Gregg M. Erickson", "CC BY 3.0", "https://creativecommons.org/licenses/by/3.0",
                   "The ruins of Montgomery Castle on their ridge today",
                   "Adfeilion Castell Trefaldwyn ar eu crib heddiw", 1280, 244)},
    en=[
        "On 18 September 1644, in the fields below Montgomery Castle, two armies of the Civil War met in battle. Some four or five thousand of the king’s men had laid siege to the castle, and about three thousand of Parliament’s came to relieve it. After an hour’s hard fighting the Royalists broke and fled, and in the words of the historian of the war in Wales, ‘the power of the Royalists in North Wales was destroyed’.[[cite:bt4-phillips1,bt4-phillips2,mg-phil-letters]]",
        "|| When | 18 September 1644[[cite:bt4-phillips2]]",
        "|| Where | Below Montgomery Castle, by the bridge over the Severn[[cite:bt4-phillips1,mg-phil-letters]]",
        "|| For the king | Lord Byron, with Sir Michael Ernle: four to five thousand[[cite:bt4-phillips1]]",
        "|| For Parliament | Sir John Meldrum, Sir William Brereton, Sir Thomas Myddelton: about 3,000[[cite:bt4-phillips1,bt4-phillips2]]",
        "|| The cost | About 500 Royalists killed and some 1,400 taken; Parliament lost fewer than 40 killed[[cite:bt4-phillips2,mg-phil-letters]]",
        "## Lord Herbert’s castle",
        "In 1644 Montgomery Castle was the home of Edward, Lord Herbert of Chirbury, a Montgomeryshire man who had been ambassador to France, a philosopher and a historian, and who spoke Welsh.[[cite:g02-dwb-eherbert,mg-herbert-welsh]] His family had lived at Montgomery for three generations. His brother George, the poet, was born there.[[cite:mg-herbert-welsh,g02-dwb-gherbert]]",
        "When the war began Lord Herbert took no active part. He kept to his castle, and when Prince Rupert asked him to come to Shrewsbury he excused himself, saying he had entered upon ‘a course of physic’.[[cite:bt4-phillips1]] That summer only he and his daughter Beatrice of the family were living in the castle, with his library about him.[[cite:mg-lee-1644]]",
        "The castle on its rock was one of the strongest places in the March. Sir John Meldrum, a soldier who had seen many, called it ‘one of the goodliest and strongest places that ever I looked upon’.[[cite:mg-phil-letters]]",
        "## The powder from Bristol",
        "In the summer of 1644 the king’s garrisons in the north were short of powder. Chester was running low, and at Liverpool the Royalists were besieged by Meldrum for Parliament. A store of powder was sent from Bristol through Wales to supply them.[[cite:bt4-phillips1]]",
        "Parliament ordered Sir Thomas Myddelton of Chirk, who was at Oswestry with Colonel Thomas Mytton, to march into Montgomeryshire, scatter the Royalists there and seize the powder.[[cite:bt4-phillips1]] He left Oswestry on 3 September and marched all night. Early next morning he surprised the small Royalist garrison at Newtown under Sir Thomas Gardiner, and took Gardiner, about forty soldiers, some thirty-six barrels of the Bristol powder, a great deal of match and twelve barrels of brimstone.[[cite:bt4-phillips1]]",
        "The same day he went on to Montgomery, though, as he reported, the roads were foul and the enemy had broken the bridges.[[cite:mg-lee-1644,bt4-phillips1]]",
        "## Terms at midnight",
        "Myddelton summoned the castle. Lord Herbert knew that if he refused, his goods would be taken, and in London his books, which he valued above everything, were already ordered to be sold. He took a little time, and then made terms.[[cite:mg-lee-1644]]",
        "The articles were dated ‘halfe an houre past twelue of the clocke at midnight on Thursday the fifth day of September, Anno D’ni 1644’, and signed for Myddelton by Lieutenant-Colonel James Till.[[cite:mg-lee-1644]] No violence was to be offered to Lord Herbert or his goods. The castle, his books and his arms were to be given back to him when peace came. No more than twenty soldiers were to be quartered there while he and his daughter stayed, and no one was to enter his library, his study or the two rooms next to it.[[cite:mg-lee-1644]]",
        "One suite of hangings was to be left ‘in the dyneing roome of the new castle’, the house the Herberts had built within the old walls.[[cite:mg-lee-1644]] Lord Herbert signed below: ‘I am content to stand to all the above specified agreements in every point. Edward Herbert.’[[cite:mg-lee-1644]]",
        "His servant James Heath went to London to tell Parliament what had happened. The castle, he said, was ‘of very great consequence and the key of Wales’.[[cite:mg-lee-1644]] Myddelton put his captured powder into it.[[cite:bt4-phillips1]]",
        "## Besieged",
        "The Royalists knew what they had lost. Sir Michael Ernle, who commanded at Shrewsbury, gathered all the horse and foot he could spare from Shrewsbury and the garrisons around it and came on Montgomery at speed.[[cite:bt4-phillips1,mg-phil-letters]]",
        "Myddelton had not yet brought in food for a siege. He fell back with his horse to Oswestry, losing a few stragglers, and left all his foot in the castle under Mytton, nearly five hundred men.[[cite:mg-phil-letters,bt4-phillips2]] Then he rode on into Cheshire and Lancashire to find help.[[cite:mg-phil-letters]]",
        "Ernle’s men threw up earthworks and dug trenches all round the town and castle.[[cite:bt4-phillips1]] Lord Byron came from Chester and Colonel Woodhouse from Ludlow, until the whole strength of the king’s party in north Wales and the border was gathered at Montgomery under Byron: between four and five thousand men.[[cite:bt4-phillips1]] For ten days the garrison was shut in.[[cite:mg-phil-letters,mg-lee-1644]]",
        "## The relief",
        "Meldrum could spare men from the siege of Liverpool, and he came. Sir William Fairfax brought horse from Yorkshire, and Sir William Brereton brought all the Cheshire foot. With Myddelton’s horse they made ‘a goodly army of some 3,000’, about 1,500 foot and 1,500 horse, from Yorkshire, Lancashire, Cheshire and Staffordshire.[[cite:bt4-phillips1,bt4-phillips2,mg-phil-letters]]",
        "They came in sight of Montgomery on 17 September. Byron drew his army up the hill above the castle, ‘a place of great advantage’, leaving men in the trenches to guard his works, and the Parliament army camped on the ground he had left.[[cite:bt4-phillips1,mg-phil-letters]] That night its leaders took a bridge, and at a council they agreed not to attack, but to try first to get food into the castle.[[cite:mg-phil-letters,bt4-phillips1]]",
        "!! pano",
        "## The battle, 18 September",
        "Next morning nearly a third of the Parliament horse rode out to bring in food and forage. Byron saw them go, and took his chance. His horse and foot came down from the heights together, about 5,000 by Myddelton’s count, meaning to seize the bridge and cut off the enemy’s only way back.[[cite:bt4-phillips1,mg-phil-letters]]",
        "At first everything went the king’s way. Meldrum’s horse were driven back again and again, though each time they rallied. When the foot met, the Royalists had more pikes, and the push of pike went against Parliament.[[cite:bt4-phillips1,bt4-phillips2]]",
        "> It came to push of pike, wherein they were much too hard for us, having many more pikes. Our horse also at the beginning of the battle were worsted and retreated, but there was, I do believe, an unanimous resolution, both in horse and foot, to fight it out to the last man. | Sir William Brereton, writing from Montgomery on the day of the battle",
        "Brereton knew there was no way out for them if they lost. Every pass, he wrote, was in the enemy’s power.[[cite:bt4-phillips2]] The Cheshire foot held. Meldrum wrote that they ‘carried themselves more like lions than men’, and Myddelton that they ‘did beat the best foot in England’, as even the enemy confessed.[[cite:mg-phil-letters]]",
        "Then ‘with a fresh valiant charge’ the Parliament army broke the Royalists and drove them from the field.[[cite:bt4-phillips2]] At the same moment Mytton’s men came out of the castle and ‘fell upon the enemies in their trenches’, taking officers and soldiers who had been left to keep the works.[[cite:mg-phil-letters]] The fight had lasted about an hour, and the chase went on for three miles and more, into the hills.[[cite:mg-phil-letters,bt4-phillips2]]",
        "## Counting the cost",
        "The letters written from Montgomery give the numbers. Brereton thought about 500 of the enemy were killed and nearly 1,500 taken, with all their carriages, about 20 barrels of powder and 1,500 or 2,000 arms. Myddelton counted 1,400 prisoners and 400 dead, Meldrum 500 dead and 1,200 prisoners.[[cite:bt4-phillips2,mg-phil-letters]] Parliament lost fewer than forty killed and perhaps sixty wounded.[[cite:bt4-phillips2]]",
        "Among the prisoners were Colonel Broughton and Sir Thomas Tilsley, with more than twenty lieutenant-colonels, majors and captains.[[cite:bt4-phillips2,mg-phil-letters]] The list of prisoners printed by Phillips is full of Welsh names: Lloyd, Griffith, Lewis, Bowen, Morgan, Price, Prichard, Jones and Williams. Welshmen fought for both sides that day.[[cite:mg-phil-letters]]",
        "Colonel Broughton had landed from Ireland only the winter before, and Sir Thomas Tilsley had been sent down by the king himself from Oxford. All the prisoners were brought back to Montgomery, to the castle they had come to take.[[cite:mg-phil-powis]]",
        "On the king’s side the blame fell hard. Arthur Trevor wrote to the Marquis of Ormond that the Royalists had had 1,500 horse and 2,000 foot, and that ‘not 100 foot come off’.[[cite:mg-phil-letters]] Most of the Royalist horse got away, Byron’s to Chester and the rest to Shrewsbury.[[cite:bt4-phillips2,bt4-phillips1]]",
        "## Sir William Fairfax",
        "Parliament’s greatest loss was Sir William Fairfax, who led the horse. He charged so far into the Royalist horse that he was taken prisoner, but his men fetched him off at once. He was badly wounded, and Myddelton added a line to his letter of the next day: ‘Since the writing of this letter it hath pleased God to take to His mercy Sir William Fairfax, who is even now dead.’[[cite:mg-phil-letters]]",
        "Major Fitz Simons fell too. He and Fairfax were the two losses Parliament counted dearest.[[cite:mg-phil-powis]]",
        "## After Montgomery",
        "‘The importance of this victory could not be over-rated,’ wrote John Roland Phillips. ‘The power of the Royalists in North Wales was destroyed; Chester, Shrewsbury, and Ludlow greatly endangered.’[[cite:bt4-phillips1]] Meldrum wrote that north Wales, ‘which formerly hath been the nursery for the King’s armies’, would follow ‘the example of Montgomery Castle’.[[cite:mg-phil-letters]]",
        "Myddelton was left in the castle, and the gentlemen of the county began to come in to him. Sir John Price of Newtown came first.[[cite:bt4-phillips2]] Ernle himself wrote to Prince Rupert three days later that since ‘the disaster at Montgomery’ the gentry were turning.[[cite:mg-phil-after]] Myddelton went on to take Powis Castle, and made Sir John Price governor of Montgomery.[[cite:mg-phil-after]]",
        "Phillips adds that the part of the king’s northern army under Langdale, then on its way to join the king, was weakened and scattered.[[cite:mg-phil-powis]] The winners did not crow. Their joy, he wrote, ‘though deep, was not boisterous’: the Puritans put the victory down not to the skill of men but to the Providence of God.[[cite:mg-phil-powis]]",
        "## Shrewsbury spared",
        "Some men of Shropshire urged the generals to march straight on Shrewsbury. Inside the town, they said, was a large party that only wanted a chance to show its goodwill to Parliament. Meldrum meant to go, and gave the plan up only when he heard that Colonel Hunckes had reached the town safely with his horse.[[cite:mg-phil-powis]]",
        "Hunckes had led part of the king’s horse from the field at Montgomery to Shrewsbury, and once his men were safe inside its walls the chance had gone. The generals turned to other work.[[cite:mg-phil-powis]]",
        "So the army broke up. Meldrum went back to the siege of Liverpool, and Brereton to Cheshire, hoping to lay siege to Chester. Mytton went to Oswestry, of which he had been made governor, and Myddelton stayed at Montgomery with a garrison.[[cite:mg-phil-powis,mg-phil-after]]",
        "## The night attack on Powis Castle",
        "North of Montgomery, above Welshpool, stood Red Castle, the seat of Lord Powis, a strong fortress. The gentry of the country round had carried their wealth into it for safe keeping, and many had left their own houses to shelter inside its walls.[[cite:mg-phil-powis]]",
        "Meldrum summoned Lord Powis as he left Montgomery, and was refused. Lord Powis then began to harry the scouts sent out from Montgomery to bring in food. His castle stood across the road between Oswestry and Montgomery, and Myddelton resolved to take it.[[cite:mg-phil-powis]]",
        "On Monday 30 September he marched out of Montgomery with about 300 horse and 100 foot, and stayed that night and all of Tuesday at Welshpool. On the Wednesday night the moon was up, and by its light they crept close to the castle, then waited until about two in the morning for the moon to set.[[cite:mg-phil-powis]]",
        "Myddelton’s master-gunner, John Arundel, set a petard against the gate. It was fired, and the gate burst open. Those inside fought hard, but the attackers broke in, and Lord Powis, with his brother, his two sons and many officers and men, was taken prisoner. The castle was found stored with food enough for a long siege.[[cite:mg-phil-powis]]",
        "Until the fall of Montgomery and the taking of Red Castle, Montgomeryshire and its neighbours had been wholly in the king’s hands.[[cite:mg-phil-after]] Now, Phillips wrote, Parliament was ‘decidedly in the ascendancy in these parts’, with Sir John Price of Newtown, a man of great standing in the county, as its strong ally. By the start of November a party of Myddelton’s men was as far off as Lampeter.[[cite:mg-phil-powis]]",
        "Lord Herbert left with Brereton for Oswestry, and from there went to London, where Parliament granted him twenty pounds a week. He never lived at Montgomery again.[[cite:bt4-phillips2,mg-lee-1644]]",
        "## The end of the castle",
        "Lord Herbert died in 1648. His will asked that two old soldiers should stand guard with halberds ‘at the gate of my castle of Montgomery’.[[cite:mg-lee-1644]] It was not to be. Under an order of Parliament of 16 June 1649 his son Richard had to agree to the demolition of the castle, and in the months that followed it was levelled to the ground.[[cite:mg-lee-1649]] Cadw cares for what is left: the crumbling towers and low walls on the rock above the field where the battle was fought.[[cite:mg-cadw-visit]]",
        "-> place-montgomery-castle.html | Montgomery Castle, the whole story",
        "-> battle-montgomery-castle-taken.html | The Welsh take Montgomery, 1095",
        "-> person-george-herbert.html | George Herbert, the poet of Montgomery",
    ],
    cy=[
        "Ar 18 Medi 1644, yn y caeau islaw Castell Trefaldwyn, cyfarfu dwy fyddin y Rhyfel Cartref mewn brwydr. Roedd rhyw bedair neu bum mil o wŷr y brenin wedi gwarchae ar y castell, a daeth tua thair mil o wŷr y Senedd i’w achub. Wedi awr o ymladd caled torrodd y Brenhinwyr a ffoi, ac yng ngeiriau hanesydd y rhyfel yng Nghymru, dinistriwyd grym y Brenhinwyr yng Ngogledd Cymru.[[cite:bt4-phillips1,bt4-phillips2,mg-phil-letters]]",
        "|| Pryd | 18 Medi 1644[[cite:bt4-phillips2]]",
        "|| Ble | Islaw Castell Trefaldwyn, wrth y bont dros afon Hafren[[cite:bt4-phillips1,mg-phil-letters]]",
        "|| Dros y brenin | Yr Arglwydd Byron, gyda Syr Michael Ernle: pedair i bum mil[[cite:bt4-phillips1]]",
        "|| Dros y Senedd | Syr John Meldrum, Syr William Brereton, Syr Thomas Myddelton: tua 3,000[[cite:bt4-phillips1,bt4-phillips2]]",
        "|| Y gost | Tua 500 o Frenhinwyr wedi’u lladd a rhyw 1,400 wedi’u dal; collodd y Senedd lai na 40 wedi’u lladd[[cite:bt4-phillips2,mg-phil-letters]]",
        "## Castell yr Arglwydd Herbert",
        "Yn 1644 Castell Trefaldwyn oedd cartref Edward, Arglwydd Herbert o Chirbury, gŵr o Sir Drefaldwyn a fu’n llysgennad yn Ffrainc, yn athronydd ac yn hanesydd, ac a siaradai Gymraeg.[[cite:g02-dwb-eherbert,mg-herbert-welsh]] Bu ei deulu’n byw yn Nhrefaldwyn ers tair cenhedlaeth. Yno y ganwyd ei frawd George, y bardd.[[cite:mg-herbert-welsh,g02-dwb-gherbert]]",
        "Pan ddechreuodd y rhyfel ni chymerodd yr Arglwydd Herbert ran ynddo. Arhosodd yn ei gastell, a phan ofynnodd y Tywysog Rupert iddo ddod i Amwythig ymesgusododd, gan ddweud ei fod wedi dechrau cwrs o feddyginiaeth.[[cite:bt4-phillips1]] Yr haf hwnnw dim ond ef a’i ferch Beatrice o’r teulu oedd yn byw yn y castell, a’i lyfrgell o’i gwmpas.[[cite:mg-lee-1644]]",
        "Roedd y castell ar ei graig yn un o’r lleoedd cryfaf yn y Mers. Galwodd Syr John Meldrum, milwr a welsai lawer, ef yn un o’r lleoedd harddaf a chryfaf a welodd erioed.[[cite:mg-phil-letters]]",
        "## Y powdr o Fryste",
        "Yn haf 1644 roedd garsiynau’r brenin yn y gogledd yn brin o bowdr. Roedd Caer yn mynd yn brin, ac yn Lerpwl roedd y Brenhinwyr dan warchae gan Meldrum dros y Senedd. Anfonwyd stôr o bowdr o Fryste drwy Gymru i’w cyflenwi.[[cite:bt4-phillips1]]",
        "Gorchmynnodd y Senedd i Syr Thomas Myddelton o’r Waun, a oedd yng Nghroesoswallt gyda’r Cyrnol Thomas Mytton, orymdeithio i Sir Drefaldwyn, chwalu’r Brenhinwyr yno a chipio’r powdr.[[cite:bt4-phillips1]] Gadawodd Groesoswallt ar 3 Medi a gorymdeithio drwy’r nos. Yn gynnar fore trannoeth synnodd warchodlu bychan y Brenhinwyr yn y Drenewydd dan Syr Thomas Gardiner, a dal Gardiner, tua deugain o filwyr, rhyw dri deg chwech o gasgenni o bowdr Bryste, llawer o fatsis a deuddeg casgen o frwmstan.[[cite:bt4-phillips1]]",
        "Yr un diwrnod aeth ymlaen i Drefaldwyn, er bod y ffyrdd yn fudr, fel yr adroddodd, a’r gelyn wedi torri’r pontydd.[[cite:mg-lee-1644,bt4-phillips1]]",
        "## Telerau ganol nos",
        "Galwodd Myddelton ar y castell i ildio. Gwyddai’r Arglwydd Herbert, pe gwrthodai, y cymerid ei eiddo, ac yn Llundain roedd gorchymyn eisoes i werthu ei lyfrau, a werthfawrogai’n fwy na dim. Cymerodd ychydig amser, ac yna gwnaeth delerau.[[cite:mg-lee-1644]]",
        "Dyddiwyd yr erthyglau am hanner awr wedi deuddeg ganol nos ddydd Iau, y pumed dydd o Fedi 1644, a’u llofnodi dros Myddelton gan yr Is-gyrnol James Till.[[cite:mg-lee-1644]] Nid oedd trais i’w wneud i’r Arglwydd Herbert na’i eiddo. Roedd y castell, ei lyfrau a’i arfau i’w rhoi’n ôl iddo pan ddeuai heddwch. Dim mwy nag ugain o filwyr oedd i aros yno tra arhosai ef a’i ferch, ac nid oedd neb i fynd i’w lyfrgell, ei stydi na’r ddwy ystafell nesaf ati.[[cite:mg-lee-1644]]",
        "Roedd un set o lenni i’w gadael yn ystafell fwyta’r castell newydd, y tŷ a gododd teulu Herbert o fewn yr hen furiau.[[cite:mg-lee-1644]] Llofnododd yr Arglwydd Herbert oddi tano: ‘I am content to stand to all the above specified agreements in every point. Edward Herbert.’[[cite:mg-lee-1644]]",
        "Aeth ei was James Heath i Lundain i ddweud wrth y Senedd beth a ddigwyddodd. Roedd y castell, meddai, o bwys mawr iawn ac yn allwedd Cymru.[[cite:mg-lee-1644]] Rhoddodd Myddelton ei bowdr i gadw ynddo.[[cite:bt4-phillips1]]",
        "## Dan warchae",
        "Gwyddai’r Brenhinwyr beth a gollwyd. Casglodd Syr Michael Ernle, a oedd yn ben yn Amwythig, yr holl wŷr meirch a thraed y gallai eu hepgor o Amwythig a’r garsiynau o’i chwmpas a dod ar Drefaldwyn ar frys.[[cite:bt4-phillips1,mg-phil-letters]]",
        "Nid oedd Myddelton eto wedi dod â bwyd i mewn ar gyfer gwarchae. Enciliodd gyda’i wŷr meirch i Groesoswallt, gan golli ychydig o rai a lusgai ar ôl, a gadael ei holl wŷr traed yn y castell dan Mytton, bron i bum cant o wŷr.[[cite:mg-phil-letters,bt4-phillips2]] Yna marchogodd ymlaen i Swydd Gaer a Swydd Gaerhirfryn i chwilio am help.[[cite:mg-phil-letters]]",
        "Cododd gwŷr Ernle wrthgloddiau a thorri ffosydd o gwmpas y dref a’r castell.[[cite:bt4-phillips1]] Daeth yr Arglwydd Byron o Gaer a’r Cyrnol Woodhouse o Lwydlo, nes bod holl nerth plaid y brenin yng ngogledd Cymru a’r ffin wedi’i gasglu yn Nhrefaldwyn dan Byron: rhwng pedair a phum mil o wŷr.[[cite:bt4-phillips1]] Am ddeg diwrnod roedd y gwarchodlu wedi’i gau i mewn.[[cite:mg-phil-letters,mg-lee-1644]]",
        "## Yr achubiaeth",
        "Gallai Meldrum hepgor gwŷr o warchae Lerpwl, a daeth. Daeth Syr William Fairfax â gwŷr meirch o Swydd Efrog, a daeth Syr William Brereton â holl wŷr traed Swydd Gaer. Gyda gwŷr meirch Myddelton gwnaethant fyddin dda o ryw 3,000, tua 1,500 o wŷr traed a 1,500 o wŷr meirch, o Swydd Efrog, Swydd Gaerhirfryn, Swydd Gaer a Swydd Stafford.[[cite:bt4-phillips1,bt4-phillips2,mg-phil-letters]]",
        "Daethant i olwg Trefaldwyn ar 17 Medi. Tynnodd Byron ei fyddin i fyny’r bryn uwchben y castell, lle manteisiol iawn, gan adael gwŷr yn y ffosydd i warchod ei waith, a gwersyllodd byddin y Senedd ar y tir a adawodd.[[cite:bt4-phillips1,mg-phil-letters]] Y noson honno cipiodd ei harweinwyr bont, ac mewn cyngor cytunasant beidio ag ymosod, ond ceisio yn gyntaf gael bwyd i mewn i’r castell.[[cite:mg-phil-letters,bt4-phillips1]]",
        "!! pano",
        "## Y frwydr, 18 Medi",
        "Fore trannoeth marchogodd bron i draean o wŷr meirch y Senedd allan i gasglu bwyd a phorthiant. Gwelodd Byron hwy’n mynd, a manteisiodd ar ei gyfle. Daeth ei wŷr meirch a’i wŷr traed i lawr o’r uchelderau gyda’i gilydd, tua 5,000 yn ôl cyfrif Myddelton, gan fwriadu cipio’r bont a thorri unig ffordd y gelyn yn ôl.[[cite:bt4-phillips1,mg-phil-letters]]",
        "Ar y dechrau aeth popeth o blaid y brenin. Gyrrwyd gwŷr meirch Meldrum yn ôl dro ar ôl tro, er iddynt ailymgynnull bob tro. Pan gyfarfu’r gwŷr traed, roedd gan y Brenhinwyr fwy o bicellau, ac aeth gwthio’r picellau yn erbyn y Senedd.[[cite:bt4-phillips1,bt4-phillips2]]",
        "> Daeth yn wthio picell, a hwythau’n llawer rhy gryf i ni, gyda llawer mwy o bicellau. Cafodd ein gwŷr meirch hefyd y gwaethaf ar ddechrau’r frwydr ac enciliasant, ond roedd, rwy’n credu, benderfyniad unfryd, ymhlith gwŷr meirch a thraed, i ymladd hyd y dyn olaf. | Syr William Brereton, yn ysgrifennu o Drefaldwyn ar ddiwrnod y frwydr",
        "Gwyddai Brereton nad oedd ffordd allan iddynt pe collent. Roedd pob bwlch, ysgrifennodd, yng ngafael y gelyn.[[cite:bt4-phillips2]] Daliodd gwŷr traed Swydd Gaer. Ysgrifennodd Meldrum iddynt ymddwyn yn debycach i lewod nag i ddynion, a Myddelton iddynt guro gwŷr traed gorau Lloegr, fel y cyfaddefai hyd yn oed y gelyn.[[cite:mg-phil-letters]]",
        "Yna, gyda rhuthr newydd dewr, torrodd byddin y Senedd y Brenhinwyr a’u gyrru o’r maes.[[cite:bt4-phillips2]] Yr un pryd daeth gwŷr Mytton allan o’r castell ac ymosod ar y gelyn yn eu ffosydd, gan ddal swyddogion a milwyr a adawyd i warchod y gwaith.[[cite:mg-phil-letters]] Roedd yr ymladd wedi para tua awr, ac aeth yr ymlid ymlaen am dair milltir a mwy, i’r bryniau.[[cite:mg-phil-letters,bt4-phillips2]]",
        "## Cyfrif y gost",
        "Mae’r llythyrau a ysgrifennwyd o Drefaldwyn yn rhoi’r niferoedd. Credai Brereton i tua 500 o’r gelyn gael eu lladd a bron i 1,500 eu dal, gyda’u holl gerbydau, tua 20 casgen o bowdr a 1,500 neu 2,000 o arfau. Cyfrifodd Myddelton 1,400 o garcharorion a 400 o feirw, a Meldrum 500 o feirw a 1,200 o garcharorion.[[cite:bt4-phillips2,mg-phil-letters]] Collodd y Senedd lai na deugain wedi’u lladd a rhyw drigain wedi’u clwyfo efallai.[[cite:bt4-phillips2]]",
        "Ymhlith y carcharorion roedd y Cyrnol Broughton a Syr Thomas Tilsley, gyda mwy nag ugain o is-gyrnoliaid, uwchgapteiniaid a chapteiniaid.[[cite:bt4-phillips2,mg-phil-letters]] Mae rhestr y carcharorion a argraffodd Phillips yn llawn o enwau Cymreig: Lloyd, Griffith, Lewis, Bowen, Morgan, Price, Prichard, Jones a Williams. Ymladdodd Cymry dros y ddwy ochr y diwrnod hwnnw.[[cite:mg-phil-letters]]",
        "Roedd y Cyrnol Broughton wedi glanio o Iwerddon y gaeaf cynt yn unig, ac anfonasid Syr Thomas Tilsley i lawr gan y brenin ei hun o Rydychen. Dygwyd yr holl garcharorion yn ôl i Drefaldwyn, i’r castell y daethent i’w gipio.[[cite:mg-phil-powis]]",
        "Ar ochr y brenin syrthiodd y bai yn drwm. Ysgrifennodd Arthur Trevor at Ardalydd Ormond fod gan y Brenhinwyr 1,500 o wŷr meirch a 2,000 o wŷr traed, ac na ddihangodd cant o’r gwŷr traed.[[cite:mg-phil-letters]] Dihangodd y rhan fwyaf o wŷr meirch y Brenhinwyr, rhai Byron i Gaer a’r gweddill i Amwythig.[[cite:bt4-phillips2,bt4-phillips1]]",
        "## Syr William Fairfax",
        "Colled fwyaf y Senedd oedd Syr William Fairfax, a arweiniai’r gwŷr meirch. Rhuthrodd mor bell i blith gwŷr meirch y Brenhinwyr nes ei ddal yn garcharor, ond achubodd ei ddynion ef ar unwaith. Clwyfwyd ef yn ddrwg, ac ychwanegodd Myddelton linell at ei lythyr drannoeth: ‘Since the writing of this letter it hath pleased God to take to His mercy Sir William Fairfax, who is even now dead.’[[cite:mg-phil-letters]]",
        "Syrthiodd yr Uwchgapten Fitz Simons hefyd. Ef a Fairfax oedd y ddwy golled a gyfrifai’r Senedd ddrutaf.[[cite:mg-phil-powis]]",
        "## Wedi Trefaldwyn",
        "Ni ellid gorbwysleisio pwysigrwydd y fuddugoliaeth hon, ysgrifennodd John Roland Phillips. Dinistriwyd grym y Brenhinwyr yng Ngogledd Cymru, a rhoddwyd Caer, Amwythig a Llwydlo mewn perygl mawr.[[cite:bt4-phillips1]] Ysgrifennodd Meldrum y byddai gogledd Cymru, a fu’n fagwrfa i fyddinoedd y brenin, yn dilyn esiampl Castell Trefaldwyn.[[cite:mg-phil-letters]]",
        "Gadawyd Myddelton yn y castell, a dechreuodd boneddigion y sir ddod ato. Syr John Price o’r Drenewydd a ddaeth gyntaf.[[cite:bt4-phillips2]] Ysgrifennodd Ernle ei hun at y Tywysog Rupert dridiau’n ddiweddarach fod y bonedd yn troi ers trychineb Trefaldwyn.[[cite:mg-phil-after]] Aeth Myddelton ymlaen i gipio Castell Powys, a gwneud Syr John Price yn llywodraethwr Trefaldwyn.[[cite:mg-phil-after]]",
        "Ychwanega Phillips i’r rhan o fyddin ogleddol y brenin dan Langdale, oedd ar ei ffordd i ymuno â’r brenin, gael ei gwanhau a’i chwalu.[[cite:mg-phil-powis]] Ni fu’r buddugwyr yn brolio. Roedd eu llawenydd, meddai, yn ddwfn ond nid yn swnllyd: rhoddodd y Piwritaniaid y fuddugoliaeth nid i fedr dynion ond i Ragluniaeth Duw.[[cite:mg-phil-powis]]",
        "## Arbed Amwythig",
        "Anogodd rhai o wŷr Swydd Amwythig y cadfridogion i ymdeithio’n syth ar Amwythig. Y tu mewn i’r dref, meddent, roedd plaid fawr nad oedd ond eisiau cyfle i ddangos ei hewyllys da i’r Senedd. Bwriadai Meldrum fynd, a rhoddodd y cynllun heibio dim ond pan glywodd fod y Cyrnol Hunckes wedi cyrraedd y dref yn ddiogel gyda’i wŷr meirch.[[cite:mg-phil-powis]]",
        "Hunckes oedd wedi arwain rhan o wŷr meirch y brenin o’r maes yn Nhrefaldwyn i Amwythig, ac unwaith roedd ei wŷr yn ddiogel o fewn ei muriau roedd y cyfle wedi mynd. Troes y cadfridogion at waith arall.[[cite:mg-phil-powis]]",
        "Felly chwalodd y fyddin. Aeth Meldrum yn ôl i warchae Lerpwl, a Brereton i Swydd Gaer, gan obeithio gwarchae ar Gaer. Aeth Mytton i Groesoswallt, lle gwnaed ef yn llywodraethwr, ac arhosodd Myddelton yn Nhrefaldwyn gyda gwarchodlu.[[cite:mg-phil-powis,mg-phil-after]]",
        "## Yr ymosodiad nos ar Gastell Powys",
        "I’r gogledd o Drefaldwyn, uwchben y Trallwng, safai’r Castell Coch, cartref yr Arglwydd Powys, caer gref. Roedd bonedd y wlad o amgylch wedi cario eu cyfoeth iddo i’w gadw’n ddiogel, a llawer wedi gadael eu tai eu hunain i lochesu o fewn ei furiau.[[cite:mg-phil-powis]]",
        "Gwysiodd Meldrum yr Arglwydd Powys wrth adael Trefaldwyn, a chafodd ei wrthod. Yna dechreuodd yr Arglwydd Powys boeni’r sgowtiaid a anfonid o Drefaldwyn i ddod â bwyd i mewn. Safai ei gastell ar draws y ffordd rhwng Croesoswallt a Threfaldwyn, a phenderfynodd Myddelton ei gipio.[[cite:mg-phil-powis]]",
        "Ddydd Llun 30 Medi ymdeithiodd o Drefaldwyn gyda thua 300 o wŷr meirch a 100 o wŷr traed, ac aros y noson honno a thrwy ddydd Mawrth yn y Trallwng. Nos Fercher roedd y lleuad i fyny, ac yn ei golau sleifiasant yn agos at y castell, yna aros tan tua dau o’r gloch y bore i’r lleuad fachlud.[[cite:mg-phil-powis]]",
        "Gosododd prif ynnwr Myddelton, John Arundel, betar yn erbyn y porth. Fe’i taniwyd, a ffrwydrodd y porth ar agor. Ymladdodd y rhai oddi mewn yn galed, ond torrodd yr ymosodwyr i mewn, a daliwyd yr Arglwydd Powys, gyda’i frawd, ei ddau fab a llawer o swyddogion a milwyr. Cafwyd y castell yn llawn digon o fwyd ar gyfer gwarchae hir.[[cite:mg-phil-powis]]",
        "Hyd gwymp Trefaldwyn a chipio’r Castell Coch, bu Sir Drefaldwyn a’i chymdogion yn llwyr yn nwylo’r brenin.[[cite:mg-phil-after]] Yn awr, ysgrifennodd Phillips, roedd y Senedd yn bendant ar y blaen yn y parthau hyn, gyda Syr John Price o’r Drenewydd, gŵr o fri mawr yn y sir, yn gynghreiriad cryf iddi. Erbyn dechrau Tachwedd roedd mintai o wŷr Myddelton cyn belled â Llanbedr Pont Steffan.[[cite:mg-phil-powis]]",
        "Gadawodd yr Arglwydd Herbert gyda Brereton am Groesoswallt, ac oddi yno aeth i Lundain, lle rhoddodd y Senedd ugain punt yr wythnos iddo. Ni fu’n byw yn Nhrefaldwyn byth wedyn.[[cite:bt4-phillips2,mg-lee-1644]]",
        "## Diwedd y castell",
        "Bu farw’r Arglwydd Herbert yn 1648. Gofynnodd ei ewyllys i ddau hen filwr sefyll ar wyliadwriaeth â halbardau wrth borth ei gastell yn Nhrefaldwyn.[[cite:mg-lee-1644]] Ni fu hynny. Dan orchymyn gan y Senedd ar 16 Mehefin 1649 bu’n rhaid i’w fab Richard gytuno i ddymchwel y castell, ac yn y misoedd wedyn fe’i lefelwyd i’r llawr.[[cite:mg-lee-1649]] Cadw sy’n gofalu am yr hyn sydd ar ôl: y tyrau adfeiliedig a’r muriau isel ar y graig uwchben y maes lle ymladdwyd y frwydr.[[cite:mg-cadw-visit]]",
        "-> place-montgomery-castle.html | Castell Trefaldwyn, yr hanes i gyd",
        "-> battle-montgomery-castle-taken.html | Y Cymry’n cipio Trefaldwyn, 1095",
        "-> person-george-herbert.html | George Herbert, bardd Trefaldwyn",
    ],
)
