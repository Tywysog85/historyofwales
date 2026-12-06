"""Llys Nefyn, the royal court of the commote of Dinllaen in Llŷn: the ten-minute page (Ifan, 6 December 2026: "All the
homes and palaces of the Kings and princes need pages", then "Write 1 royal homes page, such as Llys Nefyn"). Same format as
src/place_long.py; the place id is "llys-nefyn" (src/places2.py), so the page is place-llys-nefyn.html.

New sources, prefix nfy-, each opened and read on 6 December 2026: J. E. Lloyd, A History of Wales (1911), vols. I and II,
the Internet Archive text (pp. 236, 312–314, 404–405, 613–614); Gerald of Wales, The Itinerary of Archbishop Baldwin
through Wales, Book II ch. 6, Sir Richard Colt Hoare's translation (Project Gutenberg); Simon Forder, The Castle Guide,
Nefyn Motte (SH307406); Archaeology magazine, 27 March 2015, on the medieval woman's grave found by CR Archaeology at
St Mary's. Older keys reused: b3e-hgc-8 (Gruffudd ap Cynan lands at Nefyn), f5a-swallow (the Round Table of 1284),
t3a-lewis-nevin (the Black Prince's borough), hf-coflein-boduan and hf-inv-boduan (Garn Boduan), f5a-cadw-nefyn-stmary
(the church and priory), g23-llyn-maritime (the museum).
Left out for want of a source that could be opened here: Coflein 308100 and the Gwynedd Archaeological Trust town survey
(both refused the fetch), and any charter of the princes dated at Nefyn.
House rules (EDITORIAL.md): proud of the princes of Gwynedd; the Cymry, Cymraeg; English place names on English pages;
miles, not km; evidence labels only "early chronicle", "archaeology", "recorded".
"""
from person_long_common import src

LONG, CITES = {}, {}

_LLOYD_T = "A History of Wales from the Earliest Times to the Edwardian Conquest"
_LLOYD_BY = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")


def _l(key, vol, pages, url, note_en, note_cy):
    CITES[key] = src("Lloyd, History of Wales", "Lloyd, History of Wales", f"{_LLOYD_T}, vol. {vol}, {pages}", _LLOYD_BY[0], _LLOYD_BY[1],
                     note_en, note_cy, url=url)


_V1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_V2 = "https://archive.org/details/historyofwalesfr02lloyuoft"

_l("nfy-lloyd-dinllaen", "I", "p. 236", _V1,
   "Three commotes made up the cantref of Llŷn; Dinllaen, named from the ‘dinas’ or cliff castle on the little peninsula of "
   "Porth Dinllaen, was the northernmost, stretching from the Rivals (Yr Eifl) to Carn Fadryn, and its royal manor was at Nefyn.",
   "Tri chwmwd oedd cantref Llŷn; Dinllaen, a enwyd ar ôl y ‘dinas’ neu’r gaer ar y clogwyn ar benrhyn bach Porth Dinllaen, "
   "oedd y mwyaf gogleddol, yn ymestyn o’r Eifl i Garn Fadryn, ac yn Nefyn yr oedd ei faenor frenhinol.")
_l("nfy-lloyd-llys", "I", "pp. 312–314", _V1,
   "The king’s household was kept by food renders twice a year from every tref of the cantref, the gwestfa of the free trefs; "
   "the llys or castell, also called the maenol, had the king’s pastures, the board land tilled by the villeins, and the "
   "maerdref, the hamlet at the castle gates ruled by the maer biswail; its buildings were of timber within a strong wall, "
   "with a gate watched by a porter whose house was just behind it and a watchman on guard all night from the evening horn "
   "until the gate opened in the morning; the hall rested on six wooden uprights, two at each end with the door between them.",
   "Cynhelid llys y brenin â thalu bwyd ddwywaith y flwyddyn gan bob tref yn y cantref, gwestfa’r trefi rhydd; roedd gan y "
   "llys neu’r castell, a elwid hefyd y faenol, borfeydd y brenin, y tir bwrdd a drinid gan y taeogion, a’r faerdref, y "
   "pentref wrth byrth y castell dan y maer biswail; o bren yr oedd ei adeiladau o fewn mur cryf, gyda phorth dan ofal "
   "porthor a’i dŷ yn union y tu ôl iddo, a gwyliwr ar ddyletswydd drwy’r nos o gorn yr hwyr hyd agor y porth yn y bore; "
   "safai’r neuadd ar chwe philer pren, dau ym mhob pen a’r drws rhyngddynt.")
_l("nfy-lloyd-1094", "II", "pp. 404–405", _V2,
   "Gruffudd ap Cynan first sought the help of Godred Crovan, king of Man, against the Norman garrison of Aber Lleiniog; when "
   "that failed he landed at Nefyn, gathered a great host of the men of Gwynedd and took the castle, killing its keeper and "
   "a hundred and twenty other knights, so that Gwynedd was free from attack for more than twelve months.",
   "Ceisiodd Gruffudd ap Cynan help Godred Crovan, brenin Manaw, yn gyntaf yn erbyn garsiwn Normanaidd Aber Lleiniog; pan "
   "fethodd hynny glaniodd yn Nefyn, casglodd lu mawr o wŷr Gwynedd a chipio’r castell, gan ladd ei geidwad a chant ac "
   "ugain o farchogion eraill, fel y bu Gwynedd yn rhydd rhag ymosodiad am fwy na deuddeng mis.")
_l("nfy-lloyd-haughmond", "II", "pp. 613–614, note 5", _V2,
   "In 1188 Llŷn belonged to the sons of Owain, that is to Rhodri; between then and 1200, probably in 1194 or 1195, it passed to "
   "Gruffudd ap Cynan ab Owain, as his grant of three acres and three tenants in Nefyn to the canons of Haughmond shows; "
   "Cadwaladr was the first to give Haughmond the church of Nefyn, and the gift was confirmed by Dafydd ab Owain, his wife "
   "Emma, and Llywelyn ab Iorwerth.",
   "Yn 1188 roedd Llŷn yn eiddo i feibion Owain, sef i Rodri; rhwng hynny a 1200, yn 1194 neu 1195 yn ôl pob tebyg, aeth i "
   "Ruffudd ap Cynan ab Owain, fel y dengys ei rodd o dair erw a thri thenant yn Nefyn i ganoniaid Haughmond; Cadwaladr "
   "oedd y cyntaf i roi eglwys Nefyn i Haughmond, a chadarnhawyd y rhodd gan Ddafydd ab Owain, ei wraig Emma, a Llywelyn "
   "ab Iorwerth.")

CITES["nfy-gerald-nefyn"] = src(
    "Gerald, Itinerary", "Gerallt, Hynt",
    "The Itinerary of Archbishop Baldwin through Wales, Book II, chapter 6",
    "Gerald of Wales, translated by Sir Richard Colt Hoare (1806); Project Gutenberg",
    "Gerallt Gymro, cyfieithiad Syr Richard Colt Hoare (1806); Project Gutenberg",
    "After crossing Traeth Mawr and Traeth Bychan, where two new stone castles stood, Deudraeth of the sons of Cynan and Carn "
    "Fadryn of the sons of Owain on Llŷn, ‘we slept that night at Nevyn, on the eve of Palm Sunday, where the archdeacon, after "
    "long inquiry and research, is said to have found Merlin Sylvestris’; the archbishop preached the next day and persuaded "
    "many to take the cross, then they went on towards Bangor; Hoare’s note: Myrddin Wyllt, son of Morfryn, ranked with "
    "Myrddin Emrys and Taliesin as the three chief bards of the Isle of Britain.",
    "Ar ôl croesi’r Traeth Mawr a’r Traeth Bychan, lle safai dau gastell carreg newydd, Deudraeth meibion Cynan a Charn Fadryn "
    "meibion Owain yn Llŷn, ‘cysgasom y noson honno yn Nefyn, ar noswyl Sul y Blodau, lle y dywedir i’r archddiacon, ar ôl "
    "hir ymholi a chwilio, ddod o hyd i Fyrddin Wyllt’; pregethodd yr archesgob drannoeth a pherswadio llawer i gymryd y "
    "groes, yna aethant ymlaen tua Bangor; nodyn Hoare: rhestrid Myrddin Wyllt fab Morfryn gyda Myrddin Emrys a Thaliesin yn "
    "dri phrifardd Ynys Prydain.",
    url="https://www.gutenberg.org/ebooks/1148")
CITES["nfy-castleguide"] = src(
    "The Castle Guide", "The Castle Guide", "Nefyn Motte",
    "Simon Forder, The Castle Guide (thecastleguide.co.uk)", "Simon Forder, The Castle Guide (thecastleguide.co.uk)",
    "Grid reference SH307406; the mound was about 17 m across at the base, about 3 m high and about 12 m across the top, "
    "since cut away on the west and terraced on the north, with a 19th-century watch tower on top, probably for the herring "
    "fishery; Nefyn was a port in the 1090s, with a settlement and priory by the 1180s, and burgesses by 1212; it was one of "
    "the llysoedd of the princes of Gwynedd, and across Gwynedd llys and motte often stand together; in 1284 there were fifty "
    "households and a duty to ‘keep clean the precincts of the manor house’; 93 taxpayers in 1293; court buildings repaired in "
    "1306; land called ‘Gadlis’ (-lis standing for llys) recorded from 1566 to the 1840s; the town was burned in the Glyndŵr "
    "rising and then declined.",
    "Cyfeirnod grid SH307406; roedd y domen tua 17 m ar draws ei gwaelod, tua 3 m o uchder a thua 12 m ar draws ei phen, "
    "ond torrwyd ei hochr orllewinol a gwnaed teras ar ei hochr ogleddol, gyda thŵr gwylio o’r 19eg ganrif ar ei phen, ar "
    "gyfer y bysgodfa benwaig yn ôl pob tebyg; roedd Nefyn yn borthladd yn y 1090au, gyda threfedigaeth a phriordy erbyn y "
    "1180au, a bwrdeisiaid erbyn 1212; roedd yn un o lysoedd tywysogion Gwynedd, ac ar draws Gwynedd mae llys a thomen yn "
    "aml yn sefyll gyda’i gilydd; yn 1284 roedd hanner cant o aelwydydd a dyletswydd i ‘gadw clos y faenor yn lân’; 93 o "
    "drethdalwyr yn 1293; atgyweiriwyd adeiladau’r llys yn 1306; cofnodir tir o’r enw ‘Gadlis’ o 1566 hyd y 1840au; llosgwyd "
    "y dref yng ngwrthryfel Glyndŵr ac yna dirywiodd.",
    url="https://thecastleguide.co.uk/?p=9598")
CITES["nfy-grave"] = src(
    "Archaeology magazine", "Archaeology magazine", "Medieval Woman’s Remains Unearthed in Wales",
    "Archaeology magazine, News, 27 March 2015", "Archaeology magazine, Newyddion, 27 Mawrth 2015",
    "A cist grave under a great flat stone at the church in Nefyn held the skeleton of a woman in her sixties, with some "
    "arthritis, who died between 1180 and 1250; the site is thought to have been part of a medieval monastic settlement; "
    "Catherine Rees of CR Archaeology said she lived through turbulent times, perhaps during the rise of Llywelyn ap Iorwerth, "
    "and may have been alive when Gerald stayed at Nefyn in 1188; she may have been a local woman or a pilgrim on the way to "
    "Bardsey; such remains are rare in Wales because of the acid soil.",
    "Roedd bedd cist dan garreg wastad fawr yn yr eglwys yn Nefyn yn dal sgerbwd gwraig yn ei chwedegau, ag ychydig o "
    "arthritis, a fu farw rhwng 1180 a 1250; credir bod y safle’n rhan o anheddiad mynachaidd canoloesol; dywedodd "
    "Catherine Rees o CR Archaeology iddi fyw drwy gyfnod cythryblus, efallai yn ystod twf Llywelyn ap Iorwerth, ac efallai "
    "ei bod yn fyw pan arhosodd Gerallt yn Nefyn yn 1188; gallai fod yn wraig leol neu’n bererin ar y ffordd i Enlli; mae "
    "gweddillion fel hyn yn brin yng Nghymru oherwydd y pridd asid.",
    url="https://archaeology.org/?p=3774")


LONG["llys-nefyn"] = dict(
    en=[
        "On the north coast of Llŷn, where the land drops to a long curve of sand under the hills of Yr Eifl, stands the little "
        "town of Nefyn. In the middle of it, beside the road, is a low green mound with an old stone tower on top. Most people "
        "drive past it without a second look. Yet this was one of the royal courts of the princes of Gwynedd, the llys of the "
        "commote of Dinllaen, where the rulers of north Wales came with their household, held their court and gathered the "
        "dues of the land.[[cite:nfy-lloyd-dinllaen,nfy-castleguide]] A king landed here to win back his kingdom, an "
        "archbishop slept here on his way round Wales, and here the wise men of Llŷn kept the prophecies of Myrddin.",
        "|| The court | The llys of the commote of Dinllaen in the cantref of Llŷn[[cite:nfy-lloyd-dinllaen]]",
        "|| The mound | About 17 metres across and 3 metres high, with a watch tower on top[[cite:nfy-castleguide]]",
        "|| Landing | Gruffudd ap Cynan came ashore here in 1094 to free Gwynedd[[cite:b3e-hgc-8,nfy-lloyd-1094]]",
        "|| Visitors | Gerald of Wales and Archbishop Baldwin, 1188[[cite:nfy-gerald-nefyn]]",
        "## The Court of Dinllaen",
        "Every kingdom of Wales was made of cantrefs, and every cantref of commotes. Llŷn, the long arm of land that "
        "Eryri throws out into the sea, was one cantref of Gwynedd, and it held three commotes. The northernmost was "
        "Dinllaen, which ran from Yr Eifl to Carn Fadryn. It took its name from the dinas, the old fort on the cliffs of the "
        "little headland of Porth Dinllaen, and its royal manor was at Nefyn.[[cite:nfy-lloyd-dinllaen]]",
        "That royal manor was the llys, the prince’s court. In the laws of Wales the court and the land around it were the "
        "heart of the commote. Here the prince stayed when he came on his rounds, here his officers did justice and took in "
        "his rents, and here the people of Dinllaen brought what they owed. Nefyn was one of a whole chain of such courts "
        "across Gwynedd, from Aberffraw and Rhosyr in Anglesey to Abergwyngregyn on the coast below the mountains, and it "
        "was among the most westerly of them all.[[cite:nfy-castleguide,nfy-lloyd-dinllaen]]",
        "-> place-aberffraw.html | Aberffraw, the chief court of Gwynedd",
        "-> place-llysrhosyr.html | Llys Rhosyr, the court in Anglesey you can walk through",
        "## How a Royal Court Worked",
        "The old lawbooks of Wales tell us how a court like Nefyn was run, and J. E. Lloyd drew the picture together in his "
        "great History of Wales. The prince did not live on money but on food. Twice a year every tref of the cantref had to "
        "bring a set amount of food and fodder to the royal court. The free trefs paid the gwestfa, the feast due to their "
        "lord; the bond trefs brought their food gifts, mutton in summer and pork in winter, cheese, butter and loaves of "
        "bread. So the whole country round about worked together to keep the court that stood at its centre.[[cite:nfy-lloyd-llys]]",
        "Around the court lay the prince’s own land. There were summer pastures for his great herds of cattle, and there "
        "was the tir bwrdd, the board land, ploughed to feed his table. The men who worked it lived together in a hamlet at "
        "the gates, the maerdref, under an officer with the homely title of maer biswail, the dung reeve, who was set apart "
        "from the great maer of the cantref.[[cite:nfy-lloyd-llys]] The name maerdref is the clue that historians still use to "
        "find the old courts of Wales on the map.",
        "The court itself was a group of timber buildings inside a strong wall. A porter kept the gate and lived in a house "
        "just behind it. Every night, from the blast of the evening horn until the gate was opened in the morning, a "
        "watchman stood guard, a free man of the country who had no work by day. The chief building was the neuadd, the "
        "hall, a long building resting on six great wooden posts, two at each end with the door between them, where the "
        "prince and his household ate, drank and listened to the poets.[[cite:nfy-lloyd-llys]] Nefyn’s hall would have "
        "been just such a building, warm with the fire on its hearth, with the sea wind beating on its walls.",
        "## Garn Boduan, the Hill Above the Town",
        "Long before there was a prince at Nefyn, there were people on the hill behind it. Garn Boduan rises steeply over "
        "the town, and its top is ringed by two walls of stone, one inside the other, with a small citadel on the very "
        "summit. Inside the walls lie the stone footings of about 170 round huts, the homes of a whole community of the "
        "Britons.[[cite:hf-coflein-boduan,hf-inv-boduan]]",
        "The little fort on the very top is the youngest part. When it was dug in 1954 its wall was dated to the end of the "
        "Roman age or just after it, the very time when the kingdoms of the Britons were taking shape and the house of "
        "Cunedda was making Gwynedd.[[cite:hf-inv-boduan]] From that summit a ruler could see the whole sweep of the bay, "
        "from Porth Dinllaen to Yr Eifl. When the court came down from the hill to the shore below, it kept the same "
        "country and the same view of the sea.",
        "-> place-trerceiri.html | Tre’r Ceiri, the town of the giants on Yr Eifl",
        "## Gruffudd ap Cynan Comes Ashore",
        "In the 1090s Nefyn was already a port, the harbour of Llŷn on the northern sea.[[cite:nfy-castleguide]] It was here "
        "that one of the greatest of all the kings of Gwynedd came home to fight for his land.",
        "After the Normans had seized Gwynedd and built their castles in it, Gruffudd ap Cynan, the rightful heir of "
        "Aberffraw, gathered help in Ireland and the isles. In 1094 he crossed the sea with sixty ships and came ashore at "
        "Nefyn. The men of Llŷn, of Eifionydd, Ardudwy and Arfon, of Rhos and Dyffryn Clwyd came to him there ‘as their "
        "rightful lord’.[[cite:b3e-hgc-8]] With that host behind him he marched on the Norman castle of Aber Lleiniog in "
        "Anglesey, took it and killed its keeper and his knights. Gwynedd was free of attack for more than a year, and from "
        "that rising Gruffudd went on to rule the whole kingdom.[[cite:nfy-lloyd-1094,b3e-hgc-8]]",
        "So the shore below the court of Dinllaen saw the start of the great recovery of Gwynedd. Gruffudd’s son was Owain "
        "Gwynedd, and his great-grandson was Llywelyn the Great. Their whole line came back into its own through the "
        "beach at Nefyn.",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, king of Gwynedd",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "## A Church Given by the Princes",
        "Beside the court stood the church of St Mary, Llanfair-yn-Nefyn, on the site of a church said to have been founded "
        "long before by Nefyn, a daughter of Brychan. In the twelfth century it belonged to the Augustinian canons of "
        "Haughmond, and in the thirteenth a small priory stood beside it.[[cite:f5a-cadw-nefyn-stmary]]",
        "It was the princes themselves who gave it. The first to grant the church of Nefyn to Haughmond was Cadwaladr ap "
        "Gruffudd, the brother of Owain Gwynedd. His gift was confirmed by Dafydd ab Owain and his wife Emma, and later by "
        "Llywelyn ab Iorwerth. A younger Gruffudd ap Cynan, a grandson of Owain Gwynedd who held Llŷn in the 1190s, added "
        "three acres of land and three tenants in Nefyn.[[cite:nfy-lloyd-haughmond]] Those charters are some of the best "
        "proof we have that Nefyn was a royal place. Only the lord of the land could give away its church, its acres and the "
        "men who worked them, and here, one after another, it was the princes of Gwynedd who did so.",
        "In 1188 Llŷn belonged to the sons of Owain Gwynedd, and above all to Rhodri ab Owain.[[cite:nfy-lloyd-haughmond]] "
        "The sons of Owain had just built a new stone castle at Carn Fadryn, the great hill in the middle of Llŷn, on the "
        "very edge of the commote of Dinllaen.[[cite:nfy-gerald-nefyn]] This was a country that its princes kept well.",
        "## Gerald of Wales Finds the Book of Myrddin",
        "In the spring of 1188 Archbishop Baldwin of Canterbury rode round Wales to preach the crusade, and with him rode "
        "Gerald of Wales, the archdeacon of Brecon, who wrote down all that he saw. They came north along the coast from "
        "Tywyn, crossed the sands of Traeth Mawr and Traeth Bychan, and came into Llŷn.[[cite:nfy-gerald-nefyn]]",
        "‘We slept that night at Nefyn, on the eve of Palm Sunday,’ Gerald wrote, ‘where the archdeacon, after long inquiry "
        "and research, is said to have found Merlin Sylvestris.’ The archdeacon was Gerald himself, and what he found was a "
        "book of the prophecies of Myrddin Wyllt, Myrddin of the wilds, which he had long been looking for. The next "
        "morning the archbishop preached, many people of Llŷn took the cross, and the travellers went on towards Bangor.[[cite:nfy-gerald-nefyn]]",
        "It is worth stopping on that sentence. In the 1180s, at the court of Dinllaen at the far end of Wales, there was "
        "a book of the prophecies of Myrddin, kept and valued, which the most learned man in Wales had searched the country "
        "for. Myrddin Wyllt was held to be one of the three chief bards of the Isle of Britain, with Myrddin Emrys and "
        "Taliesin.[[cite:nfy-gerald-nefyn]] Nefyn was not a backwater. It was a place where the learning of the Cymry was "
        "kept.",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "## The Woman in the Stone Grave",
        "In 2013 archaeologists from CR Archaeology were digging at St Mary’s, the old church of Nefyn, when they lifted a "
        "great flat stone and found beneath it a grave lined with stone slabs. Inside lay the skeleton of a woman in her "
        "sixties, with a little arthritis in her bones.[[cite:nfy-grave]] Bones seldom last in the acid soil of Wales, so "
        "she was a rare find.",
        "The radiocarbon dates put her death between 1180 and 1250. She lived through the time of the princes, perhaps "
        "through the rise of Llywelyn the Great, and she may well have been alive on the night that Gerald and the "
        "archbishop slept at Nefyn.[[cite:nfy-grave]] Perhaps she was a woman of the maerdref, perhaps a pilgrim on her way "
        "to Bardsey, the island of the saints at the tip of Llŷn. Either way, she is one of the people of the court’s own "
        "world, and her grave lies within sight of the mound.",
        "-> place-enlli.html | Bardsey, the island of twenty thousand saints",
        "## A Town at the Prince’s Gate",
        "Round the court a little town grew up. By the 1180s there was a settlement and a priory here, and by 1212 Nefyn had "
        "burgesses, townsmen who traded through its port.[[cite:nfy-castleguide]] This is just what happened at the busiest "
        "courts of Gwynedd. The princes encouraged trade at their maerdrefi, and towns such as Nefyn and Llan-faes in "
        "Anglesey grew rich long before the English built a single borough in the north.",
        "The court itself has never been found by digging. The best guess is that it stood on or beside the mound in the "
        "middle of the town. Across Gwynedd, the llys and the mound so often stand together that the one is a good guide "
        "to the other.[[cite:nfy-castleguide]] The mound was once about 17 metres across at its base and about 3 metres high, "
        "with a flat top about 12 metres wide.[[cite:nfy-castleguide]] It may have been raised by the Normans in their short "
        "years in Gwynedd, and then taken over by the princes, as happened at other courts.",
        "The land itself remembered. A field near the mound was known as ‘Gadlis’ in deeds from 1566 right down to the "
        "1840s, and the end of that name stands for llys.[[cite:nfy-castleguide]] Long after the last prince had gone, the "
        "people of Nefyn still knew where their court had been.",
        "## Edward’s Round Table, 1284",
        "After the death of Llywelyn ap Gruffudd in 1282 and the fall of Dafydd in 1283, Edward I of England took the courts "
        "of the princes for his own. In the summer of 1284 he held a great tournament at Nefyn, a ‘Round Table’ at which the "
        "knights took the parts of the knights of King Arthur.[[cite:f5a-swallow]]",
        "Why Nefyn? The historian Rachel Swallow points to its long Arthurian links, and to the book of Myrddin’s prophecies "
        "that Gerald had found there a century before.[[cite:f5a-swallow]] Edward knew how the Cymry looked to Arthur and to "
        "the prophecies of Myrddin, which promised that the Britons would win back their island. By playing Arthur at a "
        "Welsh royal court, he was trying to take that hope for himself. It tells us how great the name of Arthur still was "
        "in Wales, that a conquering king felt he had to borrow it.",
        "The records of that year give a glimpse of the court itself. There were fifty households in Nefyn in 1284, and the "
        "people had a duty to ‘keep clean the precincts of the manor house’, the old llys of the princes, which still stood "
        "and was still in use.[[cite:nfy-castleguide]]",
        "-> place-caernarfon.html | Caernarfon, where Edward built his great castle",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## The Court After the Princes",
        "Nefyn went on growing. By 1293 there were 93 taxpayers in the town, and in 1306 the old court buildings were "
        "repaired, more than twenty years after the last prince had been killed.[[cite:nfy-castleguide]] The hall where "
        "Rhodri ab Owain and the Gruffudds had sat was still worth mending.",
        "Edward the Black Prince, after the battle of Poitiers in 1356, gave Nefyn to Nigel de Lohareyn, and by a charter "
        "dated at Caernarfon made it a free borough, with a guild of merchants, a market, two fairs and the same liberties as "
        "Newborough in Anglesey. The town was ruled by a mayor who held office for life and by two bailiffs chosen each "
        "year.[[cite:t3a-lewis-nevin]]",
        "Then came the war of Owain Glyndŵr. When the Cymry rose again for their own prince in 1400, Nefyn was burned, and "
        "after that the town declined.[[cite:nfy-castleguide]] The timber halls of the old court did not survive the "
        "fire, and the mound alone was left to mark the place.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "## The Mound and the Tower Today",
        "Nefyn found a new life on the sea. Its fishermen were famous for their herring, and in the nineteenth century a "
        "small stone tower was built on top of the old mound, probably to watch for the shoals coming into the bay.[[cite:nfy-castleguide]] "
        "The mound has been cut back on its west side and terraced on its north, but it still stands in the middle of the "
        "town, and the tower on its top is one of Nefyn’s landmarks.[[cite:nfy-castleguide]]",
        "The church of St Mary, where the woman in the stone grave was found, was rebuilt in the 1820s. Since 1979 it has "
        "been the Llŷn Maritime Museum, which tells the story of the ships and sailors of this coast, and the weather vane "
        "on its tower is a sailing ship.[[cite:f5a-cadw-nefyn-stmary,g23-llyn-maritime]]",
        "When you stand on the mound and look out over the bay to Porth Dinllaen and the hills of Yr Eifl, you are looking "
        "at the country that fed the court: the fields of the maerdref, the harbour, the hill fort above, and the beach "
        "where Gruffudd ap Cynan came home. The halls have gone, but the court of Dinllaen is still there in the shape of "
        "the town, in the name of the land, and in the story of the princes who held it.",
        "## Read More",
        "-> royal-palaces.html | The royal palaces and courts of Wales",
        "-> town-nefyn.html | Nefyn, the town",
        "-> place-garthcelyn.html | Garth Celyn, the court at Abergwyngregyn",
        "-> place-nant-gwrtheyrn.html | Nant Gwrtheyrn, Vortigern’s valley near Nefyn",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
    ],
    cy=[
        "Ar arfordir gogleddol Llŷn, lle mae’r tir yn disgyn at draeth hir dan fryniau’r Eifl, saif tref fach Nefyn. Yn ei "
        "chanol, wrth ymyl y ffordd, mae tomen werdd isel â hen dŵr carreg ar ei phen. Mae’r rhan fwyaf o bobl yn gyrru "
        "heibio heb edrych ddwywaith. Ond dyma un o lysoedd brenhinol tywysogion Gwynedd, llys cwmwd Dinllaen, lle deuai "
        "rheolwyr y gogledd â’u llys, i gynnal eu cwrt ac i gasglu dyledion y wlad.[[cite:nfy-lloyd-dinllaen,nfy-castleguide]] "
        "Glaniodd brenin yma i ennill ei deyrnas yn ôl, cysgodd archesgob yma ar ei daith o amgylch Cymru, ac yma y cadwai "
        "doethion Llŷn broffwydoliaethau Myrddin.",
        "|| Y llys | Llys cwmwd Dinllaen yng nghantref Llŷn[[cite:nfy-lloyd-dinllaen]]",
        "|| Y domen | Tua 17 metr ar draws a 3 metr o uchder, â thŵr gwylio ar ei phen[[cite:nfy-castleguide]]",
        "|| Glaniad | Daeth Gruffudd ap Cynan i’r lan yma yn 1094 i ryddhau Gwynedd[[cite:b3e-hgc-8,nfy-lloyd-1094]]",
        "|| Ymwelwyr | Gerallt Gymro a’r Archesgob Baldwin, 1188[[cite:nfy-gerald-nefyn]]",
        "## Llys Dinllaen",
        "Roedd pob teyrnas yng Nghymru wedi’i rhannu’n gantrefi, a phob cantref yn gymydau. Roedd Llŷn, y fraich hir o dir y "
        "mae Eryri’n ei hestyn i’r môr, yn un o gantrefi Gwynedd, ac roedd tri chwmwd ynddo. Y mwyaf gogleddol oedd "
        "Dinllaen, a ymestynnai o’r Eifl i Garn Fadryn. Cafodd ei enw o’r ddinas, yr hen gaer ar glogwyni penrhyn bach "
        "Porth Dinllaen, ac yn Nefyn yr oedd ei faenor frenhinol.[[cite:nfy-lloyd-dinllaen]]",
        "Y faenor frenhinol honno oedd y llys, cwrt y tywysog. Yng nghyfraith Cymru, y llys a’r tir o’i amgylch oedd calon y "
        "cwmwd. Yma yr arhosai’r tywysog pan ddeuai ar ei gylch, yma y gwnâi ei swyddogion gyfiawnder ac y derbynient ei "
        "renti, ac yma y dygai pobl Dinllaen yr hyn oedd yn ddyledus ganddynt. Roedd Nefyn yn un o gadwyn gyfan o lysoedd o’r "
        "fath ar draws Gwynedd, o Aberffraw a Rhosyr ym Môn i Abergwyngregyn ar yr arfordir dan y mynyddoedd, ac roedd ymhlith "
        "y mwyaf gorllewinol ohonynt i gyd.[[cite:nfy-castleguide,nfy-lloyd-dinllaen]]",
        "-> place-aberffraw.html | Aberffraw, prif lys Gwynedd",
        "-> place-llysrhosyr.html | Llys Rhosyr, y llys ym Môn y gallwch gerdded drwyddo",
        "## Sut y Gweithiai Llys Brenhinol",
        "Mae hen lyfrau cyfraith Cymru yn dweud wrthym sut y rhedid llys fel Nefyn, a thynnodd J. E. Lloyd y darlun ynghyd "
        "yn ei History of Wales fawr. Nid ar arian y byddai’r tywysog yn byw ond ar fwyd. Ddwywaith y flwyddyn roedd yn rhaid i bob tref "
        "yn y cantref ddod â swm penodol o fwyd a phorthiant i’r llys brenhinol. Talai’r trefi rhydd y westfa, y wledd oedd "
        "yn ddyledus i’w harglwydd; dygai’r trefi caeth eu rhoddion bwyd, cig dafad yn yr haf a chig moch yn y gaeaf, caws, "
        "menyn a thorthau o fara. Felly roedd yr holl wlad o amgylch yn cydweithio i gynnal y llys a safai yn ei chanol.[[cite:nfy-lloyd-llys]]",
        "O amgylch y llys gorweddai tir y tywysog ei hun. Roedd porfeydd haf i’w yrroedd mawr o wartheg, ac roedd y tir "
        "bwrdd, a erddid i fwydo ei fwrdd. Roedd y dynion a’i gweithiai yn byw gyda’i gilydd mewn pentref wrth y pyrth, y "
        "faerdref, dan swyddog â’r teitl cartrefol maer biswail, a oedd ar wahân i faer mawr y cantref.[[cite:nfy-lloyd-llys]] "
        "Yr enw maerdref yw’r cliw y mae haneswyr yn dal i’w ddefnyddio i ddod o hyd i hen lysoedd Cymru ar y map.",
        "Grŵp o adeiladau pren o fewn mur cryf oedd y llys ei hun. Cadwai porthor y porth a byw mewn tŷ yn union y tu ôl "
        "iddo. Bob nos, o ganiad corn yr hwyr hyd agor y porth yn y bore, safai gwyliwr ar ddyletswydd, gŵr rhydd o’r wlad nad "
        "oedd ganddo waith yn ystod y dydd. Y prif adeilad oedd y neuadd, adeilad hir yn gorffwys ar chwe philer pren mawr, dau "
        "ym mhob pen a’r drws rhyngddynt, lle y bwytâi ac yr yfai’r tywysog a’i lys ac y gwrandawent ar y beirdd.[[cite:nfy-lloyd-llys]] "
        "Byddai neuadd Nefyn wedi bod yn adeilad felly yn union, yn gynnes gan y tân ar ei haelwyd, a gwynt y môr yn curo ar "
        "ei muriau.",
        "## Garn Boduan, y Bryn uwchben y Dref",
        "Ymhell cyn bod tywysog yn Nefyn, roedd pobl ar y bryn y tu ôl iddi. Mae Garn Boduan yn codi’n serth uwchben y dref, ac "
        "mae dwy wal o gerrig, y naill o fewn y llall, yn amgylchynu ei chopa, gyda chaer fach ar y pen uchaf. O fewn y waliau "
        "gorwedd sylfeini carreg tua 170 o gytiau crwn, cartrefi cymuned gyfan o’r Brythoniaid.[[cite:hf-coflein-boduan,hf-inv-boduan]]",
        "Y gaer fach ar y copa yw’r rhan ieuengaf. Pan gloddiwyd hi yn 1954 dyddiwyd ei wal i ddiwedd oes y Rhufeiniaid neu’n "
        "union wedyn, yr union adeg pan oedd teyrnasoedd y Brythoniaid yn ffurfio a thŷ Cunedda yn creu Gwynedd.[[cite:hf-inv-boduan]] "
        "O’r copa hwnnw gallai rheolwr weld holl gromlin y bae, o Borth Dinllaen i’r Eifl. Pan ddaeth y llys i lawr o’r bryn at "
        "y lan islaw, cadwodd yr un wlad a’r un olwg ar y môr.",
        "-> place-trerceiri.html | Tre’r Ceiri, tref y cewri ar yr Eifl",
        "## Gruffudd ap Cynan yn Dod i’r Lan",
        "Yn y 1090au roedd Nefyn eisoes yn borthladd, harbwr Llŷn ar y môr gogleddol.[[cite:nfy-castleguide]] Yma y daeth un "
        "o frenhinoedd mwyaf Gwynedd adref i ymladd dros ei wlad.",
        "Wedi i’r Normaniaid gipio Gwynedd a chodi eu cestyll ynddi, casglodd Gruffudd ap Cynan, gwir etifedd Aberffraw, help "
        "yn Iwerddon a’r ynysoedd. Yn 1094 croesodd y môr gyda thrigain llong a dod i’r lan yn Nefyn. Daeth gwŷr Llŷn, "
        "Eifionydd, Ardudwy ac Arfon, Rhos a Dyffryn Clwyd ato yno ‘fel eu harglwydd priodol’.[[cite:b3e-hgc-8]] Gyda’r llu "
        "hwnnw y tu ôl iddo, aeth yn erbyn castell Normanaidd Aber Lleiniog ym Môn, ei gipio a lladd ei geidwad a’i farchogion. "
        "Bu Gwynedd yn rhydd rhag ymosodiad am fwy na blwyddyn, ac o’r gwrthryfel hwnnw aeth Gruffudd ymlaen i reoli’r deyrnas "
        "gyfan.[[cite:nfy-lloyd-1094,b3e-hgc-8]]",
        "Felly gwelodd y traeth islaw llys Dinllaen ddechrau adferiad mawr Gwynedd. Mab Gruffudd oedd Owain Gwynedd, a’i "
        "orŵyr oedd Llywelyn Fawr. Daeth eu llinach gyfan yn ôl i’w hetifeddiaeth drwy draeth Nefyn.",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, brenin Gwynedd",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "## Eglwys a Roddwyd gan y Tywysogion",
        "Wrth ymyl y llys safai eglwys Fair, Llanfair-yn-Nefyn, ar safle eglwys y dywedir iddi gael ei sefydlu ymhell cyn hynny "
        "gan Nefyn, un o ferched Brychan. Yn y ddeuddegfed ganrif roedd yn eiddo i ganoniaid Awstinaidd Haughmond, ac yn y "
        "drydedd ganrif ar ddeg safai priordy bach wrth ei hochr.[[cite:f5a-cadw-nefyn-stmary]]",
        "Y tywysogion eu hunain a’i rhoddodd. Y cyntaf i roi eglwys Nefyn i Haughmond oedd Cadwaladr ap Gruffudd, brawd Owain "
        "Gwynedd. Cadarnhawyd ei rodd gan Ddafydd ab Owain a’i wraig Emma, ac yn ddiweddarach gan Lywelyn ab Iorwerth. "
        "Ychwanegodd Gruffudd ap Cynan iau, ŵyr i Owain Gwynedd a ddaliai Lŷn yn y 1190au, dair erw o dir a thri thenant yn "
        "Nefyn.[[cite:nfy-lloyd-haughmond]] Mae’r siarteri hynny ymhlith y prawf gorau sydd gennym fod Nefyn yn lle brenhinol. "
        "Dim ond arglwydd y tir a allai roi ei eglwys, ei erwau a’r dynion a’u gweithiai, ac yma, y naill ar ôl y llall, "
        "tywysogion Gwynedd a wnaeth hynny.",
        "Yn 1188 roedd Llŷn yn eiddo i feibion Owain Gwynedd, ac yn anad neb i Rodri ab Owain.[[cite:nfy-lloyd-haughmond]] "
        "Roedd meibion Owain newydd godi castell carreg newydd ar Garn Fadryn, y bryn mawr yng nghanol Llŷn, ar union ffin "
        "cwmwd Dinllaen.[[cite:nfy-gerald-nefyn]] Dyma wlad yr oedd ei thywysogion yn gofalu amdani’n dda.",
        "## Gerallt Gymro’n Dod o Hyd i Lyfr Myrddin",
        "Yng ngwanwyn 1188 marchogodd yr Archesgob Baldwin o Gaergaint o amgylch Cymru i bregethu’r groesgad, a chydag ef "
        "marchogai Gerallt Gymro, archddiacon Brycheiniog, a ysgrifennodd y cyfan a welodd. Daethant i’r gogledd ar hyd yr "
        "arfordir o Dywyn, croesi tywod y Traeth Mawr a’r Traeth Bychan, a dod i Lŷn.[[cite:nfy-gerald-nefyn]]",
        "‘Cysgasom y noson honno yn Nefyn, ar noswyl Sul y Blodau,’ ysgrifennodd Gerallt, ‘lle y dywedir i’r archddiacon, ar ôl "
        "hir ymholi a chwilio, ddod o hyd i Fyrddin Wyllt.’ Gerallt ei hun oedd yr archddiacon, a’r hyn a gafodd oedd llyfr o "
        "broffwydoliaethau Myrddin Wyllt, y bu’n chwilio amdano ers tro. Fore trannoeth pregethodd yr archesgob, cymerodd "
        "llawer o bobl Llŷn y groes, ac aeth y teithwyr ymlaen tua Bangor.[[cite:nfy-gerald-nefyn]]",
        "Mae’n werth oedi gyda’r frawddeg honno. Yn y 1180au, yn llys Dinllaen ym mhen draw Cymru, roedd llyfr o "
        "broffwydoliaethau Myrddin, wedi’i gadw a’i drysori, y bu’r gŵr mwyaf dysgedig yng Nghymru’n chwilio’r wlad amdano. "
        "Cyfrifid Myrddin Wyllt yn un o dri phrifardd Ynys Prydain, gyda Myrddin Emrys a Thaliesin.[[cite:nfy-gerald-nefyn]] "
        "Nid lle diarffordd oedd Nefyn. Roedd yn lle y cedwid dysg y Cymry.",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "## Y Wraig yn y Bedd Carreg",
        "Yn 2013 roedd archaeolegwyr CR Archaeology yn cloddio yn eglwys Fair, hen eglwys Nefyn, pan godasant garreg wastad fawr "
        "a chael oddi tani fedd wedi’i leinio â slabiau carreg. Ynddo gorweddai sgerbwd gwraig yn ei chwedegau, ag ychydig o "
        "arthritis yn ei hesgyrn.[[cite:nfy-grave]] Anaml y para esgyrn ym mhridd asid Cymru, felly roedd hi’n ddarganfyddiad "
        "prin.",
        "Mae’r dyddiadau radiocarbon yn rhoi ei marwolaeth rhwng 1180 a 1250. Bu fyw drwy oes y tywysogion, efallai drwy dwf "
        "Llywelyn Fawr, ac efallai ei bod yn fyw y noson y cysgodd Gerallt a’r archesgob yn Nefyn.[[cite:nfy-grave]] Efallai mai "
        "gwraig o’r faerdref oedd hi, efallai bererin ar ei ffordd i Enlli, ynys y saint ym mhen draw Llŷn. Y naill ffordd neu’r "
        "llall, mae hi’n un o bobl byd y llys ei hun, a’i bedd o fewn golwg i’r domen.",
        "-> place-enlli.html | Enlli, ynys yr ugain mil o saint",
        "## Tref wrth Borth y Tywysog",
        "O amgylch y llys tyfodd tref fach. Erbyn y 1180au roedd trefedigaeth a phriordy yma, ac erbyn 1212 roedd gan Nefyn "
        "fwrdeisiaid, trefwyr a fasnachai drwy ei phorthladd.[[cite:nfy-castleguide]] Dyma’n union a ddigwyddodd yn llysoedd "
        "prysuraf Gwynedd. Anogai’r tywysogion fasnach yn eu maerdrefi, a thyfodd trefi fel Nefyn a Llan-faes ym Môn yn "
        "gyfoethog ymhell cyn i’r Saeson godi un fwrdeistref yn y gogledd.",
        "Ni chafwyd hyd i’r llys ei hun drwy gloddio erioed. Y dyfaliad gorau yw ei fod yn sefyll ar y domen yng nghanol y dref "
        "neu wrth ei hymyl. Ar draws Gwynedd, mae’r llys a’r domen yn sefyll gyda’i gilydd mor aml fel bod y naill yn arweiniad "
        "da i’r llall.[[cite:nfy-castleguide]] Roedd y domen unwaith tua 17 metr ar draws ei gwaelod a thua 3 metr o uchder, "
        "â phen gwastad tua 12 metr o led.[[cite:nfy-castleguide]] Efallai i’r Normaniaid ei chodi yn eu blynyddoedd byr yng "
        "Ngwynedd, ac i’r tywysogion ei chymryd drosodd wedyn, fel y digwyddodd mewn llysoedd eraill.",
        "Roedd y tir ei hun yn cofio. Galwyd cae ger y domen yn ‘Gadlis’ mewn gweithredoedd o 1566 hyd at y 1840au, ac mae "
        "diwedd yr enw hwnnw’n sefyll am llys.[[cite:nfy-castleguide]] Ymhell wedi i’r tywysog olaf fynd, roedd pobl Nefyn yn "
        "dal i wybod lle bu eu llys.",
        "## Bord Gron Edward, 1284",
        "Wedi marwolaeth Llywelyn ap Gruffudd yn 1282 a chwymp Dafydd yn 1283, cymerodd Edward I o Loegr lysoedd y tywysogion "
        "iddo’i hun. Yn haf 1284 cynhaliodd dwrnamaint mawr yn Nefyn, ‘Bord Gron’ lle chwaraeai’r marchogion ran marchogion y "
        "Brenin Arthur.[[cite:f5a-swallow]]",
        "Pam Nefyn? Mae’r hanesydd Rachel Swallow yn cyfeirio at ei chysylltiadau hir ag Arthur, ac at y llyfr o "
        "broffwydoliaethau Myrddin a gafodd Gerallt yno ganrif ynghynt.[[cite:f5a-swallow]] Gwyddai Edward fel yr edrychai’r "
        "Cymry at Arthur ac at broffwydoliaethau Myrddin, a addawai y câi’r Brythoniaid eu hynys yn ôl. Drwy chwarae Arthur "
        "mewn llys brenhinol Cymreig, roedd yn ceisio cymryd y gobaith hwnnw iddo’i hun. Mae’n dweud wrthym mor fawr oedd enw "
        "Arthur yng Nghymru o hyd, fod brenin buddugol yn teimlo bod rhaid iddo ei fenthyg.",
        "Mae cofnodion y flwyddyn honno’n rhoi cip ar y llys ei hun. Roedd hanner cant o aelwydydd yn Nefyn yn 1284, ac roedd "
        "dyletswydd ar y bobl i ‘gadw clos y faenor yn lân’, hen lys y tywysogion, a oedd yn dal i sefyll ac yn dal i gael ei "
        "ddefnyddio.[[cite:nfy-castleguide]]",
        "-> place-caernarfon.html | Caernarfon, lle cododd Edward ei gastell mawr",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Y Llys wedi’r Tywysogion",
        "Daliodd Nefyn i dyfu. Erbyn 1293 roedd 93 o drethdalwyr yn y dref, ac yn 1306 atgyweiriwyd hen adeiladau’r llys, fwy "
        "nag ugain mlynedd wedi lladd y tywysog olaf.[[cite:nfy-castleguide]] Roedd y neuadd lle bu Rhodri ab Owain a’r ddau "
        "Ruffudd yn eistedd yn dal yn werth ei thrwsio.",
        "Wedi brwydr Poitiers yn 1356, rhoddodd Edward y Tywysog Du Nefyn i Nigel de Lohareyn, a thrwy siarter a ddyddiwyd yng "
        "Nghaernarfon fe’i gwnaeth yn fwrdeistref rydd, gyda gild masnach, marchnad, dwy ffair a’r un rhyddfreiniau â Niwbwrch "
        "ym Môn. Rheolid y dref gan faer a ddaliai ei swydd am oes a chan ddau feili a etholid bob blwyddyn.[[cite:t3a-lewis-nevin]]",
        "Yna daeth rhyfel Owain Glyndŵr. Pan gododd y Cymry eto dros eu tywysog eu hunain yn 1400, llosgwyd Nefyn, ac wedi "
        "hynny dirywiodd y dref.[[cite:nfy-castleguide]] Ni oroesodd neuaddau pren yr hen lys y tân, a dim ond y domen a "
        "adawyd i nodi’r fan.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "## Y Domen a’r Tŵr Heddiw",
        "Cafodd Nefyn fywyd newydd ar y môr. Roedd ei physgotwyr yn enwog am eu penwaig, ac yn y bedwaredd ganrif ar bymtheg "
        "codwyd tŵr carreg bach ar ben yr hen domen, i wylio am yr heigiau’n dod i’r bae yn ôl pob tebyg.[[cite:nfy-castleguide]] "
        "Torrwyd ochr orllewinol y domen a gwnaed teras ar ei hochr ogleddol, ond mae’n dal i sefyll yng nghanol y dref, ac "
        "mae’r tŵr ar ei phen yn un o nodweddion amlycaf Nefyn.[[cite:nfy-castleguide]]",
        "Ailadeiladwyd eglwys Fair, lle cafwyd y wraig yn y bedd carreg, yn y 1820au. Er 1979 bu’n Amgueddfa Forwrol Llŷn, sy’n "
        "adrodd hanes llongau a morwyr yr arfordir hwn, a llong hwyliau yw’r ceiliog gwynt ar ei thŵr.[[cite:f5a-cadw-nefyn-stmary,g23-llyn-maritime]]",
        "Pan safwch ar y domen ac edrych dros y bae at Borth Dinllaen a bryniau’r Eifl, rydych yn edrych ar y wlad a fwydai’r "
        "llys: caeau’r faerdref, yr harbwr, y gaer ar y bryn uwchben, a’r traeth lle daeth Gruffudd ap Cynan adref. Mae’r "
        "neuaddau wedi mynd, ond mae llys Dinllaen yno o hyd yn siâp y dref, yn enw’r tir, ac yn hanes y tywysogion a’i daliai.",
        "## Rhagor i’w Ddarllen",
        "-> royal-palaces.html | Palasau a llysoedd brenhinol Cymru",
        "-> town-nefyn.html | Nefyn, y dref",
        "-> place-garthcelyn.html | Garth Celyn, y llys yn Abergwyngregyn",
        "-> place-nant-gwrtheyrn.html | Nant Gwrtheyrn, cwm Gwrtheyrn ger Nefyn",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
    ],
)
