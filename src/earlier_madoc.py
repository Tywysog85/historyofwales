"""The Earlier Madoc: Madoc Morfran, brother of Arthur II, who sailed west in AD 562, a ten-minute long read
(story-earlier-madoc.html, /en/long-reads/earlier-madoc, /cy/erthyglau/madog-morfran-562). Asked for by Ifan,
30 November 2026 ("Can one be done that is 10 minutes plus?"), after the short section "An Earlier Madoc, AD 562" on
the Madog long read (src/madog.py). Partner pages: Arthur II (src/arthur_ii.py), Madog (src/madog.py), Mynydd y Gaer.

Read for this page on 30 November 2026: Wilson and Blackett's own history page (black-shuck.co.uk/arthur/history.html,
the comet of 562, Madoc Morfran, Admiral Gwenon, the fleet of 575, Taliesin's Er-Yr, the Bat Creek stone);
W. J. Rees, The Liber Landavensis (1840): the Life of Teilo, pp. 343-346 (the Yellow Pestilence, the exodus to
Cornwall and to Samson at Dol, the three great ships home) and the Life of Oudoceus, pp. 371-372; the Annales Cambriae
(Fordham translation), 547 to 574; W. F. Skene, The Four Ancient Books of Wales (1868), vol. 1, pp. 264-266
(Preiddeu Annwn, Book of Taliesin XXX) and p. 414 (the Gwarchan of Maelderw). Wilson and Blackett's books were not
read (copyright): their account is given from their own website and named as theirs.
House rules (EDITORIAL.md): told proudly as the Welsh account, no doubt-raising; "Welsh Indians"; voice "I";
miles; the two languages pair up line by line; "!! key" is a picture; "-> page | words" is a button.
"""
from refs import P as _O, B as _B, W as _W

_IA = "https://archive.org/details/"
_LL = _IA + "liberlandavensi00reesgoog"
_SK = _IA + "fourancientbooks01skenuoft"
_WBH = "https://www.black-shuck.co.uk/arthur/history.html"
_AC = "https://sourcebooks.web.fordham.edu/source/annalescambriae.asp"
_LL_BY = ("W. J. Rees, Llandovery, 1840, in Rees’s English", "W. J. Rees, Llanymddyfri, 1840, yn Saesneg Rees")
_SK_BY = ("W. F. Skene, Edinburgh, 1868, in Skene’s English", "W. F. Skene, Caeredin, 1868, yn Saesneg Skene")


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("em-wbh", "Wilson and Blackett, history", "Wilson a Blackett, hanes", "King Arthur’s Official Website: British History in the Records",
         "Alan Wilson and Baram Blackett, online", "Alan Wilson a Baram Blackett, ar-lein",
         "The comet debris of AD 562 and the wastelands ‘for around seven to eleven years’; Arthur II taking the army to Brittany; ‘Madoc Morfarn (the Cormorant), a brother of Arthur II, had sailed west in search of new lands’; Madoc’s return in about 572 ‘and detailed the discovery of America’; Admiral Gwenon sailing in 573 ‘to confirm Madoc’s star reckonings’; Arthur II, Madoc and Amwn Ddu sailing in 575 ‘in a 700 ship fleet for America’; the Gwarchan Maelderw placing Madoc ten years at sea; Taliesin’s Er-Yr; Arthur’s death in 578 and burial in 579; the Bat Creek stone; Gregory of Tours on the two islands on fire.",
         "Malurion y gomed yn 562 OC a’r tiroedd diffaith ‘am tua saith i un mlynedd ar ddeg’; Arthur II yn mynd â’r fyddin i Lydaw; Madog Morfran, brawd Arthur II, yn hwylio i’r gorllewin i chwilio am diroedd newydd; dychweliad Madog tua 572 a’i hanes am ddarganfod America; y Llyngesydd Gwenon yn hwylio yn 573 i gadarnhau cyfrifon sêr Madog; Arthur II, Madog ac Amwn Ddu yn hwylio yn 575 mewn llynges o 700 o longau i America; Gwarchan Maelderw yn rhoi deng mlynedd ar y môr i Fadog; Er-Yr Taliesin; marw Arthur yn 578 a’i gladdu yn 579; maen Bat Creek; Gregori o Tours a’r ddwy ynys ar dân.",
         _WBH),
    _src("em-teilo", "Book of Llandaff, pp. 343–6", "Llyfr Llandaf, tt. 343–6",
         "The Liber Landavensis: the Life of St Teilo, the Yellow Pestilence and the exodus", *_LL_BY,
         "The pestilence ‘which nearly destroyed the whole nation’ appeared ‘as a column of a watery cloud, having one end trailing along the ground, and the other above, proceeding in the air’; it ‘seized Maelgwn, King of North Wales’; Teilo, with ‘those who were the residue of the nation, departed into distant countries; some of whom went into Ireland, but many, he leading them, removed into France’; he came first to King Geraint in Cornwall and then to Samson at Dol, ‘for they were born in the same district, and had the same language’; when the pestilence vanished he gathered his people and ‘prepared three very great ships’ to bring them home.",
         "Ymddangosodd yr haint ‘a fu bron â difa’r genedl gyfan’ fel colofn o gwmwl dyfrllyd, un pen yn llusgo ar hyd y ddaear a’r llall uwchben yn yr awyr; trawodd Faelgwn, brenin Gwynedd; aeth Teilo, gyda gweddill y genedl, i wledydd pell, rhai i Iwerddon ond llawer, dan ei arweiniad, i Ffrainc; daeth yn gyntaf at y Brenin Geraint yng Nghernyw ac yna at Samson yn Dol, gan iddynt gael eu geni yn yr un ardal a bod iddynt yr un iaith; pan giliodd yr haint casglodd ei bobl a pharatoi tair llong fawr iawn i ddod â hwy adref.",
         _LL),
    _src("em-oudoceus", "Book of Llandaff, pp. 371–2", "Llyfr Llandaf, tt. 371–2",
         "The Liber Landavensis: the Life of St Oudoceus, the pestilence and the choosing of the bishop", *_LL_BY,
         "The Yellow Pestilence ‘came to the Greater Britain’ and passed ‘through the whole country like a shower going along the bottom of the vallies’; ‘that the ancient nation should not all be destroyed’, Teilo was told to go with his clergy and people over the sea; on his return Oudoceus was chosen bishop by the clergy and by ‘King Meurig, and his sons Athrwys, and Idnerth’.",
         "Daeth y Fad Felen i Brydain Fawr gan dramwyo drwy’r holl wlad fel cawod ar hyd gwaelod y cymoedd; rhag difa’r hen genedl i gyd, dywedwyd wrth Teilo am fynd gyda’i glerigwyr a’i bobl dros y môr; wedi iddo ddychwelyd dewiswyd Euddogwy’n esgob gan y clerigwyr a chan y Brenin Meurig a’i feibion Athrwys ac Idnerth.",
         _LL),
    _src("em-annales", "Annals of Wales, 547–574", "Annales Cambriae, 547–574", "Annales Cambriae, the Annals of Wales",
         "Harley MS 3859, about 1100, in the Fordham translation", "Harley MS 3859, tua 1100, yng nghyfieithiad Fordham",
         "547: ‘The great death in which Maelgwn, king of Gwynedd died … Then was the yellow plague.’ 562: ‘Columba went to Britain.’ 565: ‘The voyage of Gildas to Ireland.’ 570: ‘Gildas wisest of Britons died.’",
         "547: y farwolaeth fawr y bu farw Maelgwn, brenin Gwynedd, ynddi … ‘Yna y bu’r Fad Felen.’ 562: Columba yn mynd i Brydain. 565: mordaith Gildas i Iwerddon. 570: marw Gildas, doethaf y Brythoniaid.",
         _AC),
    _src("em-preiddeu", "Skene, vol. 1, pp. 264–6", "Skene, cyf. 1, tt. 264–6",
         "The Four Ancient Books of Wales: Preiddeu Annwn, Book of Taliesin XXX", *_SK_BY,
         "‘Thrice enough to fill Prydwen we went on the sea. Except seven, none returned from Caer Eigor.’ ‘And when we went with Arthur, a splendid labour, Except seven, none returned from Caer Vedwyd.’",
         "‘Tri lloneit Prytwen yd aetham ni ar vor; namyn seith ny dyrreith o Gaer Rigor.’ Taliesin yn canu am fynd gydag Arthur dros y môr yn Prydwen, ei long.",
         _SK),
    _src("em-maelderw", "Skene, vol. 1, p. 414", "Skene, cyf. 1, t. 414", "The Four Ancient Books of Wales: the Gwarchan of Maelderw, Book of Aneirin", *_SK_BY,
         "‘Here now begins the Gwarchan of Maelderw. Taliessin sung it, and it is a privileged ode.’ The last of the Gwarchans of the Book of Aneirin, which Wilson and Blackett read as placing Prince Madoc ten years at sea.",
         "‘Llyma weithion Gwarchan Maelderw. Taliesin a’i cant.’ Yr olaf o Warchanau Llyfr Aneirin, a ddarllenai Wilson a Blackett fel rhai’n rhoi deng mlynedd ar y môr i’r Tywysog Madog.",
         _SK),
])

_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_BY2 = ("CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/")
_SA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/")
_SA3 = ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/")
_SA4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/")

FIGS = {
    "estuary": ("The Severn Estuary at low water - geograph.org.uk - 293754.jpg", "Gill Stott", *_SA2,
                "The Severn sea at low water near Goldcliff, on the coast of Gwent: the shore of Madoc’s own kingdom, where the way west begins",
                "Môr Hafren ar lanw isel ger Goldcliff, ar arfordir Gwent: glan teyrnas Madog ei hun, lle mae’r ffordd tua’r gorllewin yn cychwyn", 640, 480),
    "llandaf": ("Book of Llandaff page.jpg", "Unknown medieval scribe", *_PD,
                "A page of the Book of Llandaff, which names King Meurig and his sons, and tells of the Yellow Pestilence and the people who crossed the sea",
                "Tudalen o Lyfr Llandaf, sy’n enwi’r Brenin Meurig a’i feibion, ac yn adrodd am y Fad Felen a’r bobl a groesodd y môr", 2058, 3118),
    "caerleon": ("Aerial view of Caerleon Roman amphitheatre.jpg", "Cadw", *_SA3,
                 "Caerleon on Usk from the air: the old fortress at the heart of King Meurig’s kingdom, where Madoc grew up as a king’s son",
                 "Caerllion ar Wysg o’r awyr: yr hen gaer yng nghanol teyrnas y Brenin Meurig, lle magwyd Madog yn fab i frenin", 1024, 683),
    "dol": ("Dol-de-Bretagne - cathédrale Saint-Samson 20250727-23.jpg", "Pymouss", *_SA4,
            "The cathedral of Saint-Samson at Dol in Brittany, where Teilo and the people of the south found refuge with Samson in the years of the plague",
            "Eglwys gadeiriol Saint-Samson yn Dol yn Llydaw, lle cafodd Teilo a phobl y de loches gyda Samson ym mlynyddoedd yr haint", 4466, 2977),
    "ship": ("Viking, replica of the Gokstad Viking ship, at the Chicago World Fair 1893.jpg", "Unknown photographer", *_PD,
             "A copy of a ninth-century open ship, which sailed across the Atlantic to America in 1893: proof that the open ships of the early centuries could make the crossing",
             "Copi o long agored o’r nawfed ganrif, a hwyliodd ar draws yr Iwerydd i America yn 1893: prawf y gallai llongau agored y canrifoedd cynnar wneud y fordaith", 1100, 700),
    "taliesin": ("Llyfr Taliesin NLW Peniarth MS 2 page54.jpg", "Bahatur", *_SA4,
                 "A page of the Book of Taliesin, Peniarth MS 2, in the National Library of Wales, the book that keeps the song of Arthur’s voyage in Prydwen",
                 "Tudalen o Lyfr Taliesin, Peniarth 2, yn Llyfrgell Genedlaethol Cymru, y llyfr sy’n cadw cân mordaith Arthur yn Prydwen", 486, 734),
    "mynydd": ("Bracken-clad Mynydd y Gaer - geograph.org.uk - 6301009.jpg", "Alan Hughes", *_SA2,
               "Mynydd y Gaer, in the hills of Glamorgan between Bridgend and Llantrisant, where Wilson and Blackett found the grave of Arthur II, brought home over the sea",
               "Mynydd y Gaer, ym mryniau Morgannwg rhwng Pen-y-bont ar Ogwr a Llantrisant, lle cafodd Wilson a Blackett fedd Arthur II, a ddygwyd adref dros y môr", 1024, 768),
}

TOP = FIGS["estuary"][0]
TOP_CREDIT = (FIGS["estuary"][1], FIGS["estuary"][2], FIGS["estuary"][3], FIGS["estuary"][4], FIGS["estuary"][5])

P_EN = [
    "Six hundred years before Madog son of Owain Gwynedd set out from Rhos, another prince of the Cymry turned his ships to the west. He was Madoc, son of King Meurig of Gwent and Glamorgan, grandson of Tewdrig the martyr of Tintern, and brother of Athrwys, the king that Alan Wilson and Baram Blackett called Arthur II. They named him Madoc Morfran, Madoc the Cormorant, the sea raven, and they held that in about AD 562, when a great disaster had fallen on Britain, he sailed across the ocean, found a new land, and came home after ten years to tell of it.",
    "This is his story, told from the records of his own country: the Book of Llandaff, which names his father and brother, the Lives of the saints who lived through the same dark years, the Annals of Wales, the poems of Taliesin, and the long work of the two Welsh researchers who brought him back into the light. I tell it as they told it, as the Welsh account of the first voyage to America.",
    "|| Who | Madoc Morfran, ‘the Cormorant’, prince of Gwent and Glamorgan",
    "|| Father | King Meurig son of Tewdrig, king of Gwent and Glywysing",
    "|| Mother | Queen Onbrawst, daughter of Gwrgan Fawr, king of Ergyng",
    "|| Brother | Athrwys son of Meurig, Arthur II",
    "|| Sailed west | About AD 562, after the Great Disaster, in the account of Wilson and Blackett",
    "|| Came home | About AD 572, after ten years at sea",
    "|| The great fleet | AD 575, with Arthur II and Amwn Ddu",
    "|| Told by | Alan Wilson and Baram Blackett, from the Welsh records",
    "## A Prince of the House of Tewdrig",
    "Madoc was born into the proudest royal house of the south. His grandfather Tewdrig had given up his crown to live as a hermit among the rocks of Tintern, and had come out again, armed, to stand at the ford of the Wye and turn back the Saxons, dying of his wound by the Severn. His father Meurig built an oratory over the old king’s grave at Mathern and ruled Gwent and Glywysing, the lands between the Wye and the Tawe, with Ergyng beyond the Monnow, which came to him through his queen, Onbrawst, the daughter of Gwrgan the Great.",
    "!! caerleon",
    "It was a kingdom of the sea as well as of the land. Its coast ran the whole length of the Severn sea, from the mouth of the Wye past Caerleon and Cardiff to the sands of Gower, and its harbours looked out on the busiest waters of the Brittonic world. Ships went from its shores to Ireland, to Cornwall and to Brittany, carrying saints, scholars, traders and kings. The schools of Llancarfan and Llantwit Major, in the heart of the kingdom, sent their pupils across those waters to found churches from Dol to Armagh. A son of Meurig grew up with the sea at his door.",
    "Wilson and Blackett traced the house of Meurig back through six generations to Arthur I, the son of Macsen Wledig.[[cite:em-wbh]] The eldest son was Athrwys, Arthur II, who would follow his father as king. A younger son had to find his own way to greatness, and Madoc found his on the water. His name Morfran, the ‘sea crow’, is the Welsh name of the cormorant, the black bird that dives deep and flies low and straight over the waves. It was a name for a man who lived on the sea.",
    "## The Great Disaster of 562",
    "In the middle of the reign of Arthur II, Wilson and Blackett wrote, Britain was struck by the debris of a comet. They placed the blow in AD 562. Fire swept the land, the fields and rivers were poisoned, sickness followed, and for ‘around seven to eleven years’ great tracts of the island lay waste, so that it was death to enter them.[[cite:em-wbh]] They counted it among the greatest events in the history of Britain, the true cause of the emptying of the eastern lands into which the Angles and Saxons later came.",
    "They found the same fire in a writer of the time. Gregory of Tours, bishop in Gaul and writing his History of the Franks in those very years, records, as Wilson and Blackett read him, that the two islands in the sea, Britain and Ireland, were on fire from end to end, at a date they fixed at 562.[[cite:em-wbh]]",
    "!! llandaf",
    "The church of Llandaff remembered the same years in its own words. The Life of Teilo in the Book of Llandaff tells of a pestilence ‘which nearly destroyed the whole nation’. It was called the Yellow Pestilence, because those it seized turned yellow and bloodless, and it came in a form no ordinary sickness takes:[[cite:em-teilo]]",
    "> It appeared to men as a column of a watery cloud, having one end trailing along the ground, and the other above, proceeding in the air, and passing through the whole country like a shower going through the bottom of vallies. Whatever living creatures it touched with its pestiferous blast, either immediately died, or sickened for death. | The Life of St Teilo, Book of Llandaff, in W. J. Rees’s English, 1840",
    "A cloud that walked the valleys, with one foot on the ground and its head in the sky, and that killed whatever it touched: no physician could cure it, and the Life says that the doctor died with his patient. It struck the north as hard as the south. It ‘seized Maelgwn, King of North Wales, and destroyed his country’, and the Annals of Wales set down the death of Maelgwn Gwynedd in the great mortality, adding: ‘Then was the yellow plague.’[[cite:em-teilo,em-annales]]",
    "## A Nation Goes Over the Sea",
    "What followed was an exodus. The Life of Teilo says that the saint, warned from heaven, took ‘those who were the residue of the nation’ and ‘departed into distant countries; some of whom went into Ireland, but many, he leading them, removed into France’.[[cite:em-teilo]] The Life of Oudoceus gives the reason in a single line: it was done ‘that the ancient nation should not all be destroyed’.[[cite:em-oudoceus]]",
    "Teilo went first to Cornwall, where King Geraint received him with honour, and then over to Brittany, to Samson at Dol, his old fellow pupil under Dubricius, ‘for they were born in the same district, and had the same language’.[[cite:em-teilo]] He stayed there a long time, and the two saints planted a great orchard between Dol and Cai, three miles long, which was still called the groves of Teilo and Samson when the Life was written.",
    "!! dol",
    "Wilson and Blackett tell the same story from the side of the crown. Arthur II, they wrote, took his army across the sea to Brittany, the Britain over the sea that the soldiers of Macsen had settled, and kept it there until the sickness had passed.[[cite:em-wbh]] Church and king went the same way, south over the Channel to their own kin. But one son of Meurig did not go south. Madoc, they wrote, ‘had sailed west in search of new lands, which might be a place where the people could live’.[[cite:em-wbh]]",
    "## Madoc Sails West",
    "Think of what it meant. Behind him lay a land poisoned and burning, its fields empty and its people scattered. Ahead lay the open ocean, which no one he knew had crossed and come back from. He was not running from his country. He was looking for a new home for it, a place where the people of Gwent and Glamorgan could live if their own land would not have them again. Of all the brave things done in that terrible decade, I think it the bravest.",
    "He was not the only Briton on the ocean in those years. The sixth century was the great age of the sea roads, when the saints of Wales and Ireland went out over the water in search of places of God. The Annals of Wales note in 562 that ‘Columba went to Britain’, and in 565 ‘the voyage of Gildas to Ireland’.[[cite:em-annales]] Malo, born in the south-east of Wales, by tradition at Llancarfan, is said in his Life to have sailed with Brendan in search of an island in the ocean, and the voyage of Brendan himself into the west, to the Land Promised to the Saints, became one of the most famous stories of the Middle Ages. Madoc’s voyage belongs to that bold company.",
    "!! ship",
    "And the ships of that age could make the crossing. They were open boats of timber or of hide, built for the rough waters of the western sea, and they went with the current and the wind. In 1893 a copy of a ninth-century open ship sailed from Norway across the Atlantic to America, and in our own time a boat of leather stretched over a frame of wood, built in the old Irish way, has crossed the North Atlantic by way of the islands. What men have done in such boats in our own day, the sailors of the sixth century could do in theirs.",
    "## Ten Years on the Ocean",
    "Madoc was gone for ten years. Wilson and Blackett found the length of his voyage in the old poetry: the Gwarchan of Maelderw ‘and other records’, they wrote, place Prince Madoc at sea for ten years, ‘and so from 562 to 572’.[[cite:em-wbh]] The Gwarchan of Maelderw is the last of the great songs kept in the Book of Aneirin, beside the Gododdin. The book itself names its maker: ‘Taliessin sung it, and it is a privileged ode’, worth by itself, the old note says, as much as all the odes of the Gododdin.[[cite:em-maelderw]]",
    "In about 572 Madoc came home. The plague had gone by then. The Life of Teilo tells how, when the Yellow Pestilence vanished ‘from the whole island of Britain’, the saint sent messengers to every country where his people had fled, gathered them together, and ‘prepared three very great ships’ to carry them home.[[cite:em-teilo]] The exiles came back from Brittany, the king came back with his army, and into this land coming back to life sailed the king’s brother, ten years older, with a story to tell.",
    "He told of a land across the ocean. In the words of Wilson and Blackett, ‘Madoc returned after ten years and detailed the discovery of America’.[[cite:em-wbh]] He had found the place he went to look for: a wide country, far to the west, where the people could live.",
    "## Admiral Gwenon and the Stars",
    "A king does not send his people over the ocean on one man’s word, and Arthur II did not. In 573, Wilson and Blackett wrote, Admiral Gwenon sailed ‘to confirm Madoc’s star reckonings’.[[cite:em-wbh]] Madoc had found his way by the stars, as all sailors on the open sea did before the compass, and he had brought home the reckonings that would take a ship back to the land he had found. Gwenon took them, sailed, and came back to say that they were true.",
    "It is a detail that tells you what kind of men these were. They were not drifting wanderers. They were seafarers of a kingdom that had sent ships to Ireland and Brittany for centuries, and they checked their courses before they risked their people. The old Welsh names for the stars, for the Milky Way as Caer Gwydion and for the Pole Star as the nail of the sky, come down from just such sailors.",
    "## The Great Fleet of 575",
    "Then came the greatest voyage of all. In 575, Wilson and Blackett wrote, ‘Arthur II, Madoc, and Amwn Ddu sailed in a 700 ship fleet for America’.[[cite:em-wbh]] Amwn Ddu, Amwn the Black, is a name from the old pedigrees of the saints, which make him a prince of the royal house of Llydaw and the father of Samson of Dol, the very saint who had sheltered Teilo and the people of the south in the years of the plague. The three houses that had lived through the disaster together, Gwent, Glamorgan and Brittany, now went west together.",
    "!! taliesin",
    "The oldest Welsh poem of a voyage with Arthur is kept in the Book of Taliesin. It is called Preiddeu Annwn, the Spoils of Annwn, and it is sung in the voice of a poet who sailed with Arthur in his ship Prydwen to the fortresses beyond the sea. Again and again it comes back to the same lines:[[cite:em-preiddeu]]",
    "> Thrice enough to fill Prydwen we went on the sea. / Except seven, none returned from Caer Eigor. | Preiddeu Annwn, Book of Taliesin, in W. F. Skene’s English, 1868",
    "Three shiploads went with Arthur, and of all of them only seven came home. Wilson and Blackett held that Taliesin, who lived in this very age, remembered Arthur’s great voyage. They read his words as placing Arthur in Er-Yr, ‘towards that which is beyond’, for four years.[[cite:em-wbh]] In their reading, Er-Yr was the land Madoc had found, across the ocean: America.",
    "## Arthur in the Land Beyond",
    "Arthur II stayed in the new land for four years. Then, in 578, Wilson and Blackett wrote, he was assassinated there, far from home. His men did not leave him. ‘His body was kept under an overhang for the winter and brought back to Britain in the spring to summer of 579 for burial.’ They called it ‘clearly the best recorded funeral in British ancient history’.[[cite:em-wbh]]",
    "!! mynydd",
    "The king came home over the same ocean his brother had first crossed, and was laid to rest in his own land, in the hills of Glamorgan. Wilson and Blackett followed the clues of the old histories to the place where they believed he lay: the ruined church of St Peter on the slope of Mynydd y Gaer, between Bridgend and Llantrisant, where in 1990 they found an inscribed stone that they read as naming Arthur son of Meurig. His first cousin Illtud, they wrote, buried him. After him the kingdom passed to his sons, Morgan Mwynfawr, from whom Glamorgan takes its name, and Ithael.",
    "-> story-arthur-ii.html | Arthur II: Athrwys Son of Meurig, King of Gwent and Glamorgan",
    "-> place-mynydd-y-gaer.html | Mynydd y Gaer, Caer Caradog",
    "## Letters on Stone Across the Ocean",
    "If Britons crossed the ocean, they might have left their mark there, and Wilson and Blackett went to look. They found ‘an array of physical evidence and inscriptions in the Coelbren Alphabet on the East Coast and Mid West of North America’.[[cite:em-wbh]] The Coelbren, the alphabet of the bards, was the old writing of the Britons that Iolo Morganwg had from the bards of Glamorgan, and they had learned to read it on the stones of Wales.",
    "The first stone they pointed to is the Bat Creek stone. It is a small polished stone with a line of letters cut into it, found in 1889 in a burial mound by the Little Tennessee River, in Loudon County, Tennessee, by the men of the Smithsonian Institution’s survey of the mounds, and published in their official report.[[cite:thomas-1894,em-wbh]] Wilson and Blackett set its letters beside the Coelbren and showed what they called ‘a remarkable resemblance’: to them it was the writing of Madoc’s people, in the mound where they were laid to rest.",
    "The second is the Brandenburg stone, found in 1912 in a field by the Ohio River, in Meade County, Kentucky. In 1998 Wilson and Blackett studied it and read its words as old Welsh in Coelbren letters, a memorial of the Britons who came up the great rivers into the heart of the continent. They brought home too the story of an ancient sword found in America with Coelbren letters on it, which they believed had belonged to Arthur II himself.",
    "## Two Madocs, One Way West",
    "So Wales holds two voyages over the ocean. The later one is the Madog of 1170, son of King Owain Gwynedd, who sailed from Rhos in the north, whose story was printed by David Powel in 1584 and carried by the Tudors to the court of Elizabeth as Britain’s first claim to America, and whose people, the Welsh Indians, John Evans of Waunfawr went 1,800 miles up the Missouri to find. The earlier one is Madoc Morfran of 562, son of King Meurig, who sailed from the south when his country was burning.",
    "-> story-madog.html | Prince Madog’s Voyage to America, and the Welsh Indians",
    "The two stories point the same way. Each tells of a prince of the Cymry who would not accept that the edge of the map was the edge of the world, and each tells of Welsh people living free on the far side of the ocean. Wilson and Blackett believed that the stories of the Welsh Indians, of the fair people of the frontier who were said to understand Welsh, were the memory of more than one crossing, and that the first of them went back to the age of Arthur.",
    "## Reading More",
    "The best way to meet the world of Madoc is in the records of his own country. Rees’s Liber Landavensis of 1840 prints the Book of Llandaff in Latin and English, free to read online: the Life of Teilo tells of the Yellow Pestilence and the exodus to Brittany, and the Life of Oudoceus names King Meurig and his sons.[[cite:em-teilo]] Skene’s Four Ancient Books of Wales gives Preiddeu Annwn and the Gwarchan of Maelderw in English. Wilson and Blackett set out their whole account in their books and on their own website.",
    "For me, Madoc Morfran is one of the great heroes of Wales, and one of the least known. When his country was burning, he did not sit and wait for the end. He took a ship and went to find a new world, and he came back to tell his people the way. Other historians may see it differently, but the Welsh records keep his house, his age and his sea, and the story is ours to tell.",
]

P_CY = [
    "Chwe chan mlynedd cyn i Fadog fab Owain Gwynedd gychwyn o’r Rhos, trodd tywysog arall o’r Cymry ei longau tua’r gorllewin. Madog oedd ef, mab y Brenin Meurig o Went a Morgannwg, ŵyr Tewdrig ferthyr Tyndyrn, a brawd Athrwys, y brenin a alwodd Alan Wilson a Baram Blackett yn Arthur II. Madog Morfran oedd ei enw ganddynt, Madog y Fulfran, cigfran y môr, a daliasant iddo, tua 562 OC, wedi i drychineb mawr ddisgyn ar Brydain, hwylio ar draws y cefnfor, canfod gwlad newydd, a dod adref wedi deng mlynedd i adrodd amdani.",
    "Dyma ei hanes, wedi’i adrodd o gofnodion ei wlad ei hun: Llyfr Llandaf, sy’n enwi ei dad a’i frawd, Bucheddau’r saint a fu fyw drwy’r un blynyddoedd tywyll, Annales Cambriae, cerddi Taliesin, a gwaith hir y ddau ymchwilydd o Gymry a ddaeth ag ef yn ôl i’r golau. Rwy’n ei adrodd fel y’i hadroddwyd ganddynt hwy, fel hanes Cymru am y fordaith gyntaf i America.",
    "|| Pwy | Madog Morfran, ‘y Fulfran’, tywysog Gwent a Morgannwg",
    "|| Ei dad | Y Brenin Meurig fab Tewdrig, brenin Gwent a Glywysing",
    "|| Ei fam | Y Frenhines Onbrawst, merch Gwrgan Fawr, brenin Ergyng",
    "|| Ei frawd | Athrwys fab Meurig, Arthur II",
    "|| Hwyliodd i’r gorllewin | Tua 562 OC, wedi’r Drychineb Fawr, yn ôl Wilson a Blackett",
    "|| Daeth adref | Tua 572 OC, wedi deng mlynedd ar y môr",
    "|| Y llynges fawr | 575 OC, gydag Arthur II ac Amwn Ddu",
    "|| Adroddwyd gan | Alan Wilson a Baram Blackett, o’r cofnodion Cymreig",
    "## Tywysog o Dŷ Tewdrig",
    "Ganed Madog i dŷ brenhinol balchaf y de. Roedd ei daid Tewdrig wedi rhoi’r goron heibio i fyw’n feudwy ymysg creigiau Tyndyrn, ac wedi dod allan eto, yn arfog, i sefyll wrth ryd Gwy a throi’r Saeson yn eu hôl, gan farw o’i glwyf ger Hafren. Cododd ei dad Meurig areithfa dros fedd yr hen frenin ym Mathern a theyrnasu ar Went a Glywysing, y tiroedd rhwng Gwy a Thawe, gydag Ergyng y tu hwnt i Fynwy, a ddaeth iddo drwy ei frenhines, Onbrawst, merch Gwrgan Fawr.",
    "!! caerleon",
    "Teyrnas y môr oedd hi yn ogystal â theyrnas y tir. Rhedai ei harfordir ar hyd môr Hafren i gyd, o aber Gwy heibio i Gaerllion a Chaerdydd hyd at draethau Gŵyr, ac edrychai ei harbyrau allan ar ddyfroedd prysuraf y byd Brythonig. Âi llongau o’i glannau i Iwerddon, i Gernyw ac i Lydaw, yn cludo saint, ysgolheigion, masnachwyr a brenhinoedd. Anfonai ysgolion Llancarfan a Llanilltud Fawr, yng nghanol y deyrnas, eu disgyblion dros y dyfroedd hynny i sefydlu eglwysi o Dol i Armagh. Tyfodd mab i Feurig â’r môr wrth ei ddrws.",
    "Olrheiniodd Wilson a Blackett dŷ Meurig yn ôl drwy chwe chenhedlaeth at Arthur I, mab Macsen Wledig.[[cite:em-wbh]] Y mab hynaf oedd Athrwys, Arthur II, a fyddai’n dilyn ei dad yn frenin. Rhaid i fab iau ganfod ei ffordd ei hun at fawredd, a chafodd Madog hi ar y dŵr. Ei enw Morfran, ‘brân y môr’, yw’r enw Cymraeg ar y fulfran, yr aderyn du sy’n plymio’n ddwfn ac yn hedfan yn isel ac yn syth dros y tonnau. Enw oedd hwn ar ŵr a oedd yn byw ar y môr.",
    "## Trychineb Fawr 562",
    "Yng nghanol teyrnasiad Arthur II, ysgrifennodd Wilson a Blackett, trawyd Prydain gan weddillion comed. Gosodasant yr ergyd yn 562 OC. Ysgubodd tân dros y wlad, gwenwynwyd y meysydd a’r afonydd, dilynodd haint, ac am ‘tua saith i un mlynedd ar ddeg’ bu darnau mawr o’r ynys yn ddiffaith, fel mai marwolaeth oedd mynd iddynt.[[cite:em-wbh]] Cyfrifent hi ymysg digwyddiadau mwyaf hanes Prydain, gwir achos gwagio’r tiroedd dwyreiniol y daeth yr Eingl a’r Saeson iddynt wedyn.",
    "Cawsant yr un tân yng ngwaith awdur o’r cyfnod. Mae Gregori o Tours, esgob yng Ngâl a oedd yn ysgrifennu ei Hanes y Ffranciaid yn yr union flynyddoedd hynny, yn cofnodi, fel y’i darllenai Wilson a Blackett, fod y ddwy ynys yn y môr, Prydain ac Iwerddon, ar dân o un pen i’r llall, mewn blwyddyn a osodasant yn 562.[[cite:em-wbh]]",
    "!! llandaf",
    "Cofiai eglwys Llandaf yr un blynyddoedd yn ei geiriau ei hun. Mae Buchedd Teilo yn Llyfr Llandaf yn sôn am haint ‘a fu bron â difa’r genedl gyfan’. Fe’i gelwid y Fad Felen, am fod y rhai a drawai yn troi’n felyn ac yn ddi-waed, a daeth ar ffurf nad yw’r un haint cyffredin yn ei chymryd:[[cite:em-teilo]]",
    "> It appeared to men as a column of a watery cloud, having one end trailing along the ground, and the other above, proceeding in the air, and passing through the whole country like a shower going through the bottom of vallies. Whatever living creatures it touched with its pestiferous blast, either immediately died, or sickened for death. | Buchedd Sant Teilo, Llyfr Llandaf, yn Saesneg W. J. Rees, 1840",
    "Cwmwl a gerddai’r cymoedd, un droed ar y ddaear a’i ben yn yr awyr, ac a laddai bopeth a gyffyrddai: ni allai’r un meddyg ei wella, a dywed y Fuchedd i’r meddyg farw gyda’i glaf. Trawodd y gogledd mor galed â’r de. ‘Trawodd Faelgwn, brenin Gwynedd, a difa ei wlad’, ac mae Annales Cambriae yn cofnodi marwolaeth Maelgwn Gwynedd yn y farwolaeth fawr, gan ychwanegu: ‘Yna y bu’r Fad Felen.’[[cite:em-teilo,em-annales]]",
    "## Cenedl yn Mynd Dros y Môr",
    "Ecsodus a ddilynodd. Dywed Buchedd Teilo i’r sant, wedi’i rybuddio o’r nef, gymryd ‘gweddill y genedl’ a mynd ‘i wledydd pell; rhai ohonynt i Iwerddon, ond llawer, dan ei arweiniad ef, i Ffrainc’.[[cite:em-teilo]] Mae Buchedd Euddogwy yn rhoi’r rheswm mewn un llinell: fe’i gwnaed ‘rhag difa’r hen genedl i gyd’.[[cite:em-oudoceus]]",
    "Aeth Teilo yn gyntaf i Gernyw, lle croesawodd y Brenin Geraint ef ag anrhydedd, ac yna drosodd i Lydaw, at Samson yn Dol, ei gyd-ddisgybl gynt dan Ddyfrig, ‘gan iddynt gael eu geni yn yr un ardal, a bod iddynt yr un iaith’.[[cite:em-teilo]] Arhosodd yno amser maith, a phlannodd y ddau sant berllan fawr rhwng Dol a Cai, dair milltir o hyd, a elwid o hyd yn llwyni Teilo a Samson pan ysgrifennwyd y Fuchedd.",
    "!! dol",
    "Mae Wilson a Blackett yn adrodd yr un stori o ochr y goron. Aeth Arthur II, ysgrifennent, â’i fyddin dros y môr i Lydaw, y Brydain dros y môr a wladychwyd gan filwyr Macsen, a’i chadw yno nes i’r haint fynd heibio.[[cite:em-wbh]] Aeth yr eglwys a’r brenin yr un ffordd, tua’r de dros y Sianel at eu tylwyth eu hunain. Ond nid aeth un o feibion Meurig tua’r de. Roedd Madog, ysgrifennent, ‘wedi hwylio i’r gorllewin i chwilio am diroedd newydd, a allai fod yn lle y gallai’r bobl fyw ynddo’.[[cite:em-wbh]]",
    "## Madog yn Hwylio i’r Gorllewin",
    "Meddyliwch beth oedd hynny’n ei olygu. Y tu ôl iddo roedd gwlad wedi’i gwenwyno ac ar dân, ei meysydd yn wag a’i phobl ar wasgar. O’i flaen roedd y cefnfor agored, nad oedd neb a adwaenai wedi ei groesi a dod yn ôl. Nid ffoi rhag ei wlad yr oedd. Chwilio yr oedd am gartref newydd iddi, lle y gallai pobl Gwent a Morgannwg fyw pe na châi eu tir eu hunain mohonynt eto. O’r holl bethau dewr a wnaed yn y degawd ofnadwy hwnnw, credaf mai hwn oedd y dewraf.",
    "Nid ef oedd yr unig Frython ar y cefnfor yn y blynyddoedd hynny. Y chweched ganrif oedd oes fawr ffyrdd y môr, pan âi saint Cymru ac Iwerddon allan dros y dŵr i chwilio am leoedd i Dduw. Noda Annales Cambriae yn 562 i Columba fynd i Brydain, ac yn 565 ‘fordaith Gildas i Iwerddon’.[[cite:em-annales]] Dywedir ym Muchedd Malo, a aned yn ne-ddwyrain Cymru, yn ôl traddodiad yn Llancarfan, iddo hwylio gyda Brendan i chwilio am ynys yn y cefnfor, a daeth mordaith Brendan ei hun i’r gorllewin, i’r Wlad a Addawyd i’r Saint, yn un o storïau enwocaf yr Oesoedd Canol. Mae mordaith Madog yn perthyn i’r cwmni dewr hwnnw.",
    "!! ship",
    "A gallai llongau’r oes honno wneud y fordaith. Cychod agored o bren neu o groen oeddent, wedi’u hadeiladu ar gyfer dyfroedd garw môr y gorllewin, ac aent gyda’r llif a’r gwynt. Yn 1893 hwyliodd copi o long agored o’r nawfed ganrif o Norwy ar draws yr Iwerydd i America, ac yn ein hoes ni mae cwch o ledr wedi’i estyn dros ffrâm o bren, wedi’i adeiladu yn yr hen ddull Gwyddelig, wedi croesi Gogledd yr Iwerydd ar hyd yr ynysoedd. Yr hyn a wnaeth dynion mewn cychod o’r fath yn ein hoes ni, gallai morwyr y chweched ganrif ei wneud yn eu cychod hwythau.",
    "## Deng Mlynedd ar y Cefnfor",
    "Bu Madog i ffwrdd am ddeng mlynedd. Cafodd Wilson a Blackett hyd ei fordaith yn yr hen farddoniaeth: mae Gwarchan Maelderw ‘a chofnodion eraill’, ysgrifennent, yn rhoi’r Tywysog Madog ar y môr am ddeng mlynedd, ‘ac felly o 562 hyd 572’.[[cite:em-wbh]] Gwarchan Maelderw yw’r olaf o’r caneuon mawr a gadwyd yn Llyfr Aneirin, ochr yn ochr â’r Gododdin. Mae’r llyfr ei hun yn enwi ei awdur: Taliesin a’i cant, ac mae’n awdl freintiedig, gwerth ynddi ei hun, medd yr hen nodyn, gymaint â holl awdlau’r Gododdin.[[cite:em-maelderw]]",
    "Tua 572 daeth Madog adref. Roedd yr haint wedi mynd erbyn hynny. Mae Buchedd Teilo yn adrodd sut, pan ddiflannodd y Fad Felen ‘o holl ynys Prydain’, yr anfonodd y sant negeswyr i bob gwlad y ffoesai ei bobl iddi, eu casglu ynghyd, a ‘pharatoi tair llong fawr iawn’ i’w cludo adref.[[cite:em-teilo]] Daeth yr alltudion yn ôl o Lydaw, daeth y brenin yn ôl gyda’i fyddin, ac i’r wlad hon a oedd yn dod yn ôl yn fyw hwyliodd brawd y brenin, ddeng mlynedd yn hŷn, gyda stori i’w hadrodd.",
    "Adroddodd am wlad ar draws y cefnfor. Yng ngeiriau Wilson a Blackett, ‘dychwelodd Madog wedi deng mlynedd a rhoi hanes manwl am ddarganfod America’.[[cite:em-wbh]] Roedd wedi canfod y lle yr aethai i chwilio amdano: gwlad eang, ymhell i’r gorllewin, lle y gallai’r bobl fyw.",
    "## Y Llyngesydd Gwenon a’r Sêr",
    "Nid yw brenin yn anfon ei bobl dros y cefnfor ar air un dyn, ac ni wnaeth Arthur II hynny. Yn 573, ysgrifennodd Wilson a Blackett, hwyliodd y Llyngesydd Gwenon ‘i gadarnhau cyfrifon sêr Madog’.[[cite:em-wbh]] Roedd Madog wedi canfod ei ffordd wrth y sêr, fel y gwnâi pob morwr ar y môr agored cyn y cwmpawd, ac wedi dod â’r cyfrifon adref a fyddai’n mynd â llong yn ôl i’r wlad a ganfu. Cymerodd Gwenon hwy, hwyliodd, a daeth yn ôl i ddweud eu bod yn wir.",
    "Mae’n fanylyn sy’n dweud wrthych pa fath o ddynion oedd y rhain. Nid crwydriaid yn drifftio oeddent. Morwyr oeddent o deyrnas a anfonasai longau i Iwerddon a Llydaw ers canrifoedd, ac fe wirient eu cwrs cyn mentro eu pobl. Daw’r hen enwau Cymraeg ar y sêr, Caer Gwydion am y Llwybr Llaethog a hoel y nen am Seren y Gogledd, i lawr o forwyr o’r union fath.",
    "## Llynges Fawr 575",
    "Yna daeth y fordaith fwyaf oll. Yn 575, ysgrifennodd Wilson a Blackett, ‘hwyliodd Arthur II, Madog ac Amwn Ddu mewn llynges o 700 o longau i America’.[[cite:em-wbh]] Enw o hen achau’r saint yw Amwn Ddu, sy’n ei wneud yn dywysog o dŷ brenhinol Llydaw ac yn dad i Samson o Dol, yr union sant a roddodd loches i Teilo a phobl y de ym mlynyddoedd yr haint. Aeth y tri thŷ a fu fyw drwy’r drychineb gyda’i gilydd, Gwent, Morgannwg a Llydaw, yn awr tua’r gorllewin gyda’i gilydd.",
    "!! taliesin",
    "Cedwir y gerdd Gymraeg hynaf am fordaith gydag Arthur yn Llyfr Taliesin. Preiddeu Annwn yw ei henw, ac fe’i cenir yn llais bardd a hwyliodd gydag Arthur yn ei long Prydwen i’r caerau y tu hwnt i’r môr. Dro ar ôl tro daw’n ôl at yr un llinellau:[[cite:em-preiddeu]]",
    "> Tri lloneit Prytwen yd aetham ni ar vor; / namyn seith ny dyrreith o Gaer Rigor. | Preiddeu Annwn, Llyfr Taliesin",
    "Aeth tri llond llong gydag Arthur, ac o’r cyfan dim ond saith a ddaeth adref. Daliai Wilson a Blackett fod Taliesin, a oedd yn byw yn yr union oes hon, yn cofio mordaith fawr Arthur. Darllenent ei eiriau fel rhai’n gosod Arthur yn Er-Yr, ‘tua’r hyn sydd y tu hwnt’, am bedair blynedd.[[cite:em-wbh]] Yn eu darlleniad hwy, Er-Yr oedd y wlad a ganfu Madog, dros y cefnfor: America.",
    "## Arthur yn y Wlad Draw",
    "Arhosodd Arthur II yn y wlad newydd am bedair blynedd. Yna, yn 578, ysgrifennodd Wilson a Blackett, fe’i llofruddiwyd yno, ymhell o gartref. Ni adawodd ei wŷr ef. ‘Cadwyd ei gorff dan graig fargodol dros y gaeaf a’i ddwyn yn ôl i Brydain yng ngwanwyn neu haf 579 i’w gladdu.’ Fe’i galwent ‘yn amlwg yr angladd a gofnodwyd orau yn hen hanes Prydain’.[[cite:em-wbh]]",
    "!! mynydd",
    "Daeth y brenin adref dros yr un cefnfor ag a groesodd ei frawd gyntaf, ac fe’i rhoddwyd i orffwys yn ei dir ei hun, ym mryniau Morgannwg. Dilynodd Wilson a Blackett gliwiau’r hen hanesion i’r lle y credent ei fod yn gorwedd: eglwys adfeiliedig Sant Pedr ar lethr Mynydd y Gaer, rhwng Pen-y-bont ar Ogwr a Llantrisant, lle cawsant yn 1990 garreg arysgrifedig a ddarllenent fel un yn enwi Arthur fab Meurig. Ei gefnder cyntaf Illtud, ysgrifennent, a’i claddodd. Ar ei ôl aeth y deyrnas i’w feibion, Morgan Mwynfawr, y cymer Morgannwg ei henw ohono, ac Ithael.",
    "-> story-arthur-ii.html | Arthur II: Athrwys Fab Meurig, Brenin Gwent a Morgannwg",
    "-> place-mynydd-y-gaer.html | Mynydd y Gaer, Caer Caradog",
    "## Llythrennau ar Garreg Dros y Cefnfor",
    "Os croesodd Brythoniaid y cefnfor, efallai iddynt adael eu hôl yno, ac aeth Wilson a Blackett i chwilio. Cawsant ‘amrywiaeth o dystiolaeth ffisegol ac arysgrifau yn yr Wyddor Goelbren ar Arfordir y Dwyrain ac yng Nghanolbarth Gorllewin Gogledd America’.[[cite:em-wbh]] Y Goelbren, gwyddor y beirdd, oedd hen ysgrifen y Brythoniaid a gafodd Iolo Morganwg gan feirdd Morgannwg, ac roeddent wedi dysgu ei darllen ar feini Cymru.",
    "Y maen cyntaf y cyfeirient ato yw maen Bat Creek. Carreg fach lefn yw hi â llinell o lythrennau wedi’u torri arni, a gafwyd yn 1889 mewn twmpath claddu ger afon Little Tennessee, yn Loudon County, Tennessee, gan wŷr arolwg twmpathau Sefydliad Smithsonian, ac a gyhoeddwyd yn eu hadroddiad swyddogol.[[cite:thomas-1894,em-wbh]] Gosododd Wilson a Blackett ei llythrennau ochr yn ochr â’r Goelbren a dangos yr hyn a alwent yn ‘debygrwydd rhyfeddol’: iddynt hwy ysgrifen pobl Madog oedd hi, yn y twmpath lle’u rhoddwyd i orffwys.",
    "Yr ail yw maen Brandenburg, a gafwyd yn 1912 mewn cae ger afon Ohio, yn Meade County, Kentucky. Yn 1998 astudiodd Wilson a Blackett ef a darllen ei eiriau fel hen Gymraeg mewn llythrennau Coelbren, coffâd i’r Brythoniaid a ddaeth i fyny’r afonydd mawr i galon y cyfandir. Daethant adref hefyd â hanes hen gleddyf a gafwyd yn America â llythrennau Coelbren arno, a gredent a fu’n eiddo i Arthur II ei hun.",
    "## Dau Fadog, Un Ffordd Tua’r Gorllewin",
    "Felly mae Cymru’n dal dwy fordaith dros y cefnfor. Y ddiweddarach yw Madog 1170, mab y Brenin Owain Gwynedd, a hwyliodd o’r Rhos yn y gogledd, y cyhoeddwyd ei stori gan David Powel yn 1584 ac a gariwyd gan y Tuduriaid i lys Elisabeth fel hawl gyntaf Prydain ar America, ac yr aeth John Evans o’r Waunfawr 1,800 o filltiroedd i fyny’r Missouri i chwilio am ei bobl, yr Indiaid Cymreig. Y gynharaf yw Madog Morfran 562, mab y Brenin Meurig, a hwyliodd o’r de pan oedd ei wlad ar dân.",
    "-> story-madog.html | Mordaith y Tywysog Madog i America, a’r Indiaid Cymreig",
    "Mae’r ddwy stori’n pwyntio’r un ffordd. Mae pob un yn sôn am dywysog o’r Cymry na fynnai dderbyn mai ymyl y map oedd ymyl y byd, ac mae pob un yn sôn am Gymry’n byw’n rhydd yr ochr draw i’r cefnfor. Credai Wilson a Blackett mai cof am fwy nag un fordaith oedd straeon yr Indiaid Cymreig, am bobl olau’r ffin y dywedid eu bod yn deall Cymraeg, a bod y gyntaf ohonynt yn mynd yn ôl i oes Arthur.",
    "## Darllen Rhagor",
    "Y ffordd orau o gwrdd â byd Madog yw yng nghofnodion ei wlad ei hun. Mae Liber Landavensis Rees o 1840 yn argraffu Llyfr Llandaf yn Lladin a Saesneg, i’w ddarllen am ddim ar-lein: mae Buchedd Teilo yn adrodd am y Fad Felen a’r ecsodus i Lydaw, ac mae Buchedd Euddogwy yn enwi’r Brenin Meurig a’i feibion.[[cite:em-teilo]] Mae Four Ancient Books of Wales Skene yn rhoi Preiddeu Annwn a Gwarchan Maelderw yn Saesneg. Gosododd Wilson a Blackett eu hanes cyfan yn eu llyfrau ac ar eu gwefan eu hunain.",
    "I mi, mae Madog Morfran yn un o arwyr mawr Cymru, ac yn un o’r lleiaf adnabyddus. Pan oedd ei wlad ar dân, nid eisteddodd i aros am y diwedd. Cymerodd long ac aeth i ganfod byd newydd, a daeth yn ôl i ddangos y ffordd i’w bobl. Gall haneswyr eraill weld pethau’n wahanol, ond mae cofnodion Cymru yn cadw ei dŷ, ei oes a’i fôr, a’n stori ni yw hi i’w hadrodd.",
]

assert len(P_EN) == len(P_CY), (len(P_EN), len(P_CY))

STORY = dict(id="earlier-madoc", era="saints", art="ship", mins=11, figs=FIGS,
  people=["madog", "arthur", "meurig-ap-tewdrig", "tewdrig", "teilo", "samson", "maelgwn-gwynedd", "taliesin", "illtud", "morgan-mwynfawr"],
  places=["caerleon", "mathern", "llancarfan", "llanilltud", "mynydd-y-gaer", "llanbedr-mynydd"],
  links=[("story-madog.html", "Prince Madog’s voyage to America, and the Welsh Indians", "Mordaith y Tywysog Madog i America, a’r Indiaid Cymreig"),
         ("story-arthur-ii.html", "Arthur II: Athrwys son of Meurig, king of Gwent and Glamorgan", "Arthur II: Athrwys fab Meurig, brenin Gwent a Morgannwg"),
         ("story-arthurs-battles.html", "Where were King Arthur’s battles? Badon, Llongborth and Camlann", "Ble bu brwydrau’r Brenin Arthur? Baddon, Llongborth a Chamlan"),
         ("story-two-king-arthurs.html", "The Two King Arthurs: Arthur I and Arthur II", "Y Ddau Frenin Arthur: Arthur I ac Arthur II"),
         ("story-wilson-blackett.html", "Alan Wilson and Baram Blackett", "Alan Wilson a Baram Blackett"),
         ("story-dust-veil.html", "The dust veil and the Yellow Plague", "Y llen lwch a’r Fad Felen"),
         ("story-brittany.html", "Llydaw: how the Britons made a second Britain", "Llydaw: sut y gwnaeth y Brythoniaid ail Brydain"),
         ("story-coelbren.html", "Coelbren y Beirdd, letters cut on wood", "Coelbren y Beirdd, llythrennau wedi’u torri ar bren"),
         ("place-mynydd-y-gaer.html", "Mynydd y Gaer", "Mynydd y Gaer"),
         ("person-madog.html", "Madog ab Owain Gwynedd", "Madog ab Owain Gwynedd")],
  en="The Earlier Madoc: Arthur’s Brother Who Sailed to America in AD 562",
  cy="Y Madog Cynharach: Brawd Arthur a Hwyliodd i America yn 562 OC",
  sumEn="Six hundred years before Madog son of Owain Gwynedd, Madoc Morfran, son of King Meurig of Gwent and brother of Arthur II, sailed west from a land struck by the Great Disaster of 562, found a new country across the ocean, and came home after ten years to lead the great fleet of 575: the account of Wilson and Blackett, with the Book of Llandaff and Taliesin.",
  sumCy="Chwe chan mlynedd cyn Madog fab Owain Gwynedd, hwyliodd Madog Morfran, mab y Brenin Meurig o Went a brawd Arthur II, tua’r gorllewin o wlad a drawyd gan Drychineb Fawr 562, canfod gwlad newydd dros y cefnfor, a dod adref wedi deng mlynedd i arwain llynges fawr 575: hanes Wilson a Blackett, gyda Llyfr Llandaf a Thaliesin.",
  pEn=P_EN, pCy=P_CY)

REFS = {
 "earlier-madoc": dict(dwb=[], items=[
   (_O, "W. J. Rees (ed. and trans.)", "The Liber Landavensis, Llyfr Teilo", "Llandovery, 1840",
    "The Book of Llandaff in Latin and English: the Life of Teilo, with the Yellow Pestilence and the exodus to Brittany, and the Life of Oudoceus, naming King Meurig and his sons. Free to read.",
    "Llyfr Llandaf yn Lladin a Saesneg: Buchedd Teilo, gyda’r Fad Felen a’r ecsodus i Lydaw, a Buchedd Euddogwy, sy’n enwi’r Brenin Meurig a’i feibion. I’w ddarllen am ddim.", _LL),
   (_O, "W. F. Skene", "The Four Ancient Books of Wales, vol. 1", "Edinburgh, 1868",
    "Preiddeu Annwn from the Book of Taliesin, and the Gwarchan of Maelderw from the Book of Aneirin, in English. Free to read.",
    "Preiddeu Annwn o Lyfr Taliesin, a Gwarchan Maelderw o Lyfr Aneirin, yn Saesneg. I’w ddarllen am ddim.", _SK),
   (_O, "Annales Cambriae", "The Annals of Wales", "Harley MS 3859, about 1100",
    "The great mortality and the Yellow Plague, and the voyages of the saints.", "Y farwolaeth fawr a’r Fad Felen, a mordeithiau’r saint.", _AC),
   (_W, "Alan Wilson and Baram Blackett", "King Arthur’s Official Website", "online",
    "The comet of 562, Madoc Morfran, Admiral Gwenon and the fleet of 575, in the authors’ own words.",
    "Comed 562, Madog Morfran, y Llyngesydd Gwenon a llynges 575, yng ngeiriau’r awduron eu hunain.", _WBH),
   (_B, "Adrian Gilbert, Alan Wilson and Baram Blackett", "The Holy Kingdom", "Bantam Press, London, 1998",
    "The house of Meurig, Arthur II, and the voyages west.", "Tŷ Meurig, Arthur II, a’r mordeithiau i’r gorllewin."),
   (_B, "Alan Wilson and Baram Blackett", "Artorius Rex Discovered", "King Arthur Research, Cardiff, 1986",
    "The first full statement of Arthur I and Arthur II.", "Y datganiad llawn cyntaf o Arthur I ac Arthur II."),
 ]),
}
