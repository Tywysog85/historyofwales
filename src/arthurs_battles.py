"""Where Were King Arthur's Battles? A ten-minute long read (story-arthurs-battles.html, /en/long-reads/arthurs-battles,
/cy/erthyglau/brwydrau-arthur). Asked for by Ifan, 30 November 2026: where Alan Wilson and Baram Blackett place the battles
of Arthur II, Athrwys son of Meurig (src/arthur_ii.py), with their "thirty-three years" (Ifan, same evening): the old
British counting of years from the Passion, not the birth, of Christ.

Read for this page on 30 November 2026: the Wilson and Blackett official website (home, history and summaries pages:
the battle sites with their map references, the thirty-three years, Llongborth and Camlann); W. F. Skene, The Four
Ancient Books of Wales, vol. 1 (1868), pp. 52-58 (the twelve battles) and p. 267 (the elegy for Geraint, in Skene's
English); J. A. Giles, Six Old English Chronicles (1848): Nennius sections 4 and 31 (years counted from the Passion)
and Gildas section 26 (Bath-hill). Wilson and Blackett's books were not read (copyright): their case is told from their
own website and named as theirs. The coordinator's first answer (Badon at Mynydd Baedan, Camlann by Mallwyd) was right;
the other ten battles they set in the North, after Skene, not in south Wales.
House rules (EDITORIAL.md): proud, nothing negative; Arthur is never myth or legend; no Wikipedia; miles; the two
languages pair up line by line; "!! key" is a picture; "-> page | title" is a link box.
"""
from refs import P as _O, B as _B, W as _W

_WBS = "https://www.black-shuck.co.uk/arthur/summaries.html"
_WBI = "https://www.black-shuck.co.uk/arthur/index.html"
_SKENE = "https://archive.org/details/fourancientbooks01skenuoft"
_GILES = "https://historyofwales.cymru/en/library/giles-documents-nennius-1"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_WB_BY = ("Alan Wilson and Baram Blackett, official website", "Alan Wilson a Baram Blackett, gwefan swyddogol")

CITES = dict([
    _src("ab-wb-sites", "Wilson and Blackett, the battle sites", "Wilson a Blackett, safleoedd y brwydrau",
         "King Arthur’s Official Website: Summaries (the battle sites)", *_WB_BY,
         "The twelve battles of Nennius were ‘a Northern British campaign of King Arthur II’, their sites ‘first rough published by Skeene in AD 1868 and researched and more detailed published in 1986’; Badon was fought ‘at Mynydd Baedan at Maes Cad Lawr – Field of Battle Area’ in the Maesteg valley, about six miles inland, with Arthur’s gathering ground, the ‘road of the tumult’, huge grave mounds, the ‘dell of chastisement’, ‘the field of the white tents’ and ‘battle court’; the Saxons landed at Jersey Marine near Swansea and went inland to avoid the river Neath; a blacksmith wrote a book on the battle in the 1880s. Badon about AD 550; Camlann about AD 569. Map references for the gathering ground, the field and the grave mounds, Mynydd Camlann and Camlann valley, Llongborth beach and Bedd Geraint.",
         "Roedd deuddeg brwydr Nennius yn ‘ymgyrch Ogleddol gan y Brenin Arthur II’, a’u safleoedd wedi’u cyhoeddi’n fras gyntaf gan Skene yn 1868 ac yn fanylach yn 1986; ymladdwyd Baddon ‘ar Fynydd Baedan ym Maes Cad Lawr’ yng nghwm Maesteg, tua chwe milltir o’r môr, gyda man ymgynnull Arthur, ‘ffordd y terfysg’, twmpathau beddau mawr, ‘pant y gosb’, ‘maes y pebyll gwynion’ a ‘llys y gad’; glaniodd y Saeson yn Jersey Marine ger Abertawe a mynd i mewn i’r tir i osgoi afon Nedd; ysgrifennodd gof lyfr ar y frwydr yn yr 1880au. Baddon tua 550 OC; Camlan tua 569 OC. Cyfeirnodau map i’r man ymgynnull, y maes a’r beddau, Mynydd Camlan a chwm Camlan, traeth Llongborth a Bedd Geraint.",
         _WBS),
    _src("ab-wb-camlann", "Wilson and Blackett, Llongborth and Camlann", "Wilson a Blackett, Llongborth a Chamlan",
         "King Arthur’s Official Website: Summaries (Llongborth and Camlann)", *_WB_BY,
         "Arthur II landed at Llongborth beach around AD 569; the beach farm ‘was named as Llongborth until AD 1926’ when it became Llanborth; Geraint was mortally wounded in the battle in the surf and a coffin was sent from Brittany, as a saint’s Life records; Bedd Geraint farm, with its grave mound, lies three and a half miles inland, and the stone of Bledri close by; Medrawd son of Llew son of Cynfarch Oer ‘retreated north up through Camlann Valley on the west side of Camlann mountain’, a valley ‘dotted with grave mounds’, and ‘local tradition is that the Thermopylae like battle of Mynydd Camlann took three days’; Camlann Mountain and valley lie about ten miles south-east of Dolgellau.",
         "Glaniodd Arthur II ar draeth Llongborth tua 569 OC; galwyd fferm y traeth yn Llongborth hyd 1926, pan aeth yn Llanborth; clwyfwyd Geraint yn angheuol yn y frwydr yn yr ewyn ac anfonwyd arch o Lydaw, fel y cofnoda Buchedd sant; mae fferm Bedd Geraint, a’i thwmpath bedd, dair milltir a hanner i mewn i’r tir, a charreg Bledri gerllaw; enciliodd Medrawd fab Llew fab Cynfarch Oer i’r gogledd i fyny cwm Camlan ar ochr orllewinol mynydd Camlan, cwm ‘yn frith o dwmpathau beddau’, ac yn ôl y traddodiad lleol parhaodd brwydr Mynydd Camlan, fel Thermopylae, dri diwrnod; mae Mynydd Camlan a’i gwm tua deng milltir i’r de-ddwyrain o Ddolgellau.",
         _WBS),
    _src("ab-wb-33", "Wilson and Blackett, the thirty-three years", "Wilson a Blackett, y tair blynedd ar ddeg ar hugain",
         "King Arthur’s Official Website: home page and Summaries (the dates)", *_WB_BY,
         "The British believed ‘the Incarnation’ of Christ to be at his death, the Romans at his birth; the Bruts give Arthur’s death ‘546 years after the Incarnation of the Lord’, which ‘to the Khumric Welsh this would mean 546 + 33 = AD 579’; the Llandaff charters give AD 503 for his birth, and the romances make him 76 at his death; Maelgwn became king 146 years after Cunedda (434), in 580; the correction moves ‘the Battle of Baedan from an impossible AD 517 to a very credible 551, and the catastrophic Battle of Camlann is corrected to around AD 569’.",
         "Credai’r Brythoniaid mai adeg ei farw oedd ‘Ymgnawdoliad’ Crist, a’r Rhufeiniaid adeg ei eni; mae’r Brutiau’n rhoi marwolaeth Arthur ‘546 o flynyddoedd wedi Ymgnawdoliad yr Arglwydd’, sef i’r Cymry 546 + 33 = 579 OC; mae siarteri Llandaf yn rhoi 503 OC i’w eni, a’r rhamantau’n dweud ei fod yn 76 pan fu farw; daeth Maelgwn yn frenin 146 o flynyddoedd wedi Cunedda (434), yn 580; mae’r cywiriad yn symud ‘brwydr Baedan o 517 amhosibl i 551 credadwy iawn, a chywirir brwydr drychinebus Camlan i tua 569 OC’.",
         _WBI),
    _src("ab-skene", "Skene, 1868, pp. 52–8", "Skene, 1868, tt. 52–8",
         "The Four Ancient Books of Wales, vol. 1: the twelve battles of Arthur", "W. F. Skene, Edinburgh, 1868", "W. F. Skene, Caeredin, 1868",
         "Glein: the Glen in Ayrshire, which falls into the Irvine; Dubglas in Linnuis: the Upper and Lower Douglas falling into Loch Lomond, in the Lennox, with Ben Arthur above; Bassas: the Bonny water by Dunipace on the Carron; Coed Celyddon: the old forest of upper Tweeddale, Selkirk and Ettrick; Castellum Guinnion: Stow in Wedale, the ‘dale of woe’, with its church of St Mary; the City of the Legion: Dumbarton, called ‘Castrum Arthuri’ in a record of 1367; Tribruit: the shore of the Forth at Stirling; Agned: Edinburgh, with Arthur’s Seat; Badon: Bouden Hill by Linlithgow.",
         "Glein: afon Glen yn Ayrshire, sy’n llifo i’r Irvine; Dubglas yn Linnuis: y Douglas Uchaf a’r Isaf sy’n llifo i Loch Lomond, yn y Lennox, a Ben Arthur uwchben; Bassas: afon Bonny ger Dunipace ar y Carron; Coed Celyddon: hen goedwig blaenau Tweed, Selkirk ac Ettrick; Castellum Guinnion: Stow yn Wedale, ‘cwm y gwae’, a’i heglwys i Fair; Dinas y Lleng: Dumbarton, a elwir ‘Castrum Arthuri’ mewn cofnod o 1367; Tribruit: glan y Forth yn Stirling; Agned: Caeredin, ac Arthur’s Seat; Baddon: Bouden Hill ger Linlithgow.",
         _SKENE),
    _src("ab-skene-geraint", "Skene, 1868, p. 267", "Skene, 1868, t. 267",
         "The Four Ancient Books of Wales, vol. 1: Geraint son of Erbin, from the Black Book of Carmarthen", "W. F. Skene, Edinburgh, 1868, in Skene’s English", "W. F. Skene, Caeredin, 1868, yn Saesneg Skene",
         "‘In Llongborth I saw Arthur, And brave men who hewed down with steel, Emperor, and conductor of the toil. In Llongborth Geraint was slain, A brave man from the region of Dyvnaint’.",
         "‘Yn Llongborth gwelais Arthur, gwŷr dewr a gymynent â dur, ymherawdr, llywiawdr llafur. Yn Llongborth y llas Geraint, gŵr dewr o goed Dyfnaint’.",
         _SKENE),
    _src("ab-hb-passion", "Historia Brittonum 4 and 31", "Historia Brittonum 4 a 31",
         "History of the Britons (Historia Brittonum), sections 4 and 31 in Giles’s numbering", "Nennius, translated by J. A. Giles, 1848", "Nennius, cyfieithiad J. A. Giles, 1848",
         "Section 4: ‘From the passion of Christ are completed nine hundred and forty-six; from his incarnation, nine hundred and seventy-six’. Section 31: ‘The Saxons were received by Vortigern, four hundred and forty-seven years after the passion of Christ’.",
         "Adran 4: ‘O ddioddefaint Crist y mae naw cant a deugain a chwech wedi eu cwblhau; o’i ymgnawdoliad, naw cant saith deg a chwech’. Adran 31: ‘Derbyniwyd y Saeson gan Gwrtheyrn bedwar cant pedwar deg a saith o flynyddoedd wedi dioddefaint Crist’.",
         _GILES),
    _src("ab-gildas", "Gildas 26", "Gildas 26", "On the Ruin of Britain (De Excidio Britanniae), section 26",
         "Gildas, translated by J. A. Giles, 1848", "Gildas, cyfieithiad J. A. Giles, 1848",
         "‘until the year of the siege of Bath-hill, when took place also the last almost, though not the least slaughter of our cruel foes … and also the time of my own nativity’.",
         "‘hyd flwyddyn gwarchae Mynydd Baddon, pan fu hefyd y lladdfa olaf bron, er nad y lleiaf, ar ein gelynion creulon … a hefyd adeg fy ngeni i’.",
         "https://www.gutenberg.org/ebooks/1949"),
])

_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")
_SA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/")

FIGS = {
    "baeden": ("Valley west of Mynydd Baeden - geograph.org.uk - 1019590.jpg", "Andrew Hill", *_SA2,
               "The steep valley of Nant Fadog under Mynydd Baeden, between Maesteg and Bridgend: the Mount Badon of Wilson and Blackett",
               "Cwm serth Nant Fadog dan Fynydd Baeden, rhwng Maesteg a Phen-y-bont ar Ogwr: Mynydd Baddon Wilson a Blackett", 640, 480),
    "track": ("Track above Baiden Farm - geograph.org.uk - 1019585.jpg", "Andrew Hill", *_SA2,
              "The old track above Baiden farm, skirting the slopes of Mynydd Baeden",
              "Yr hen lwybr uwchben fferm Baiden, ar lethrau Mynydd Baeden", 640, 480),
    "llynfi": ("Across the Llynfi Valley from the foot of Cefn Ydfa - geograph.org.uk - 1017243.jpg", "Mick Lobb", *_SA2,
               "Across the Llynfi valley from Cefn Ydfa, the valley of Maesteg where Wilson and Blackett found the Field of Battle",
               "Ar draws cwm Llynfi o Gefn Ydfa, cwm Maesteg lle cafodd Wilson a Blackett Faes y Gad", 640, 480),
    "llangynwyd": ("St Cynwyd's Church, Llangynwyd.jpg", "John Lord", *_SA2,
                   "St Cynwyd’s Church, Llangynwyd, the old mother church of the hills above Maesteg",
                   "Eglwys Sant Cynwyd, Llangynwyd, hen fam-eglwys y bryniau uwchben Maesteg", 640, 480),
    "jersey": ("Jersey Marine Tower - geograph.org.uk - 6179836.jpg", "Eirian Evans", *_SA2,
               "Jersey Marine, on the shore of Swansea Bay by the mouth of the Neath, where Wilson and Blackett have the Saxon host come ashore",
               "Jersey Marine, ar lan Bae Abertawe ger aber Nedd, lle mae Wilson a Blackett yn glanio llu’r Saeson", 3909, 2933),
    "penbryn": ("Penbryn Beach looking northeast - geograph.org.uk - 2679551.jpg", "Stuart Logan", *_SA2,
                "Penbryn beach on the Ceredigion coast, the long flat sands below Llanborth: Llongborth, the Harbour of Ships",
                "Traeth Penbryn ar arfordir Ceredigion, y tywod hir gwastad islaw Llanborth: Llongborth, porth y llongau", 3072, 2048),
    "llanborth": ("Llanborth - geograph.org.uk - 25371.jpg", "Cered", *_SA2,
                  "Llanborth farm at Penbryn, called Llongborth, Wilson and Blackett tell us, until 1926",
                  "Fferm Llanborth ym Mhenbryn, a elwid yn Llongborth, medd Wilson a Blackett, hyd 1926", 640, 480),
    "blackbook": ("Black Book of Carmarthen (f.29.v).jpg", "Unknown medieval scribe", *_CC0,
                  "A page of the Black Book of Carmarthen, the book that keeps the elegy for Geraint: ‘In Llongborth I saw Arthur’",
                  "Tudalen o Lyfr Du Caerfyrddin, y llyfr sy’n cadw marwnad Geraint: ‘Yn Llongborth gwelais Arthur’", 735, 900),
    "camlan": ("Maes-y-camlan - geograph.org.uk - 7149388.jpg", "Peter McDermott", *_SA2,
               "Maes-y-camlan, the Field of Camlan, in the hills of Mawddwy between Dolgellau and Mallwyd",
               "Maes-y-camlan yn y bryniau rhwng Dolgellau a Mallwyd, ym Mawddwy", 5509, 3673),
    "oerddrws": ("Bwlch Oerddrws - geograph.org.uk - 422853.jpg", "Dewi", *_SA2,
                 "Bwlch Oerddrws, the pass at the head of the Camlan country, on the road from Dinas Mawddwy to Dolgellau",
                 "Bwlch Oerddrws, y bwlch ym mhen gwlad Camlan, ar y ffordd o Ddinas Mawddwy i Ddolgellau", 640, 480),
    "skene": ("Four Ancient Books of Wales - cover vol I.jpg", "Scanned book cover", *_PD,
              "W. F. Skene’s The Four Ancient Books of Wales (1868), where Arthur’s twelve battles were first traced on the map",
              "The Four Ancient Books of Wales gan W. F. Skene (1868), lle olrheiniwyd deuddeg brwydr Arthur ar y map gyntaf", 297, 500),
    "harley": ("Urbgen, from Harley MS 3859 f. 188v.png", "Scribe of Harley MS 3859", *_PD,
               "The name of Urien, Urbgen, in Harley MS 3859, the manuscript that holds both the History of the Britons and the Welsh Annals",
               "Enw Urien, Urbgen, yn llawysgrif Harley 3859, sy’n cadw’r Historia Brittonum a’r Annales Cambriae", 815, 272),
    "cobbler": ("Ben Arthur, (The Cobbler) - geograph.org.uk - 940677.jpg", "Ronnie Leask", *_SA2,
                "Ben Arthur above Loch Long, which towers over the Douglas waters where Skene set four of Arthur’s battles",
                "Ben Arthur uwchben Loch Long, sy’n codi dros afonydd Douglas lle gosododd Skene bedair o frwydrau Arthur", 640, 426),
    "dumbarton": ("Dumbarton Rock - geograph.org.uk - 4500103.jpg", "Richard Sutcliffe", *_SA2,
                  "Dumbarton Rock, Alclud, the fortress of the Britons of Strathclyde: ‘Castrum Arthuri’ in a record of 1367",
                  "Craig Dumbarton, Alclud, caer Brythoniaid Ystrad Clud: ‘Castrum Arthuri’ mewn cofnod o 1367", 3384, 2062),
    "wedale": ("St Mary of Wedale Church, Stow - geograph.org.uk - 3062368.jpg", "G Laird", *_SA2,
               "St Mary of Wedale, Stow: Skene’s Castellum Guinnion, where Arthur carried the image of Mary",
               "Eglwys Fair Wedale, Stow: Castellum Guinnion Skene, lle cariodd Arthur ddelw Mair", 640, 480),
    "seat": ("Arthur's Seat 2023.jpg", "Kitjank", *_CC0,
             "Arthur’s Seat above Edinburgh, Mynydd Agned, the eleventh battle in Skene’s reading",
             "Arthur’s Seat uwchben Caeredin, Mynydd Agned, yr unfed frwydr ar ddeg yn narlleniad Skene", 4032, 3024),
}

TOP = FIGS["baeden"][0]

P_EN = [
    "Ask where King Arthur fought and most books will shrug. The battles are lost, they say, the names too old to read, the fields long ploughed and built over. Alan Wilson and Baram Blackett never shrugged. They took the old Welsh records at their word, bought the Ordnance Survey maps, and went walking. What they found was a king of Gwent and Glamorgan whose wars can still be traced on the ground of Wales, with the farm names, the field names and the grave mounds to show for it.",
    "Their Arthur is Arthur II, Athrwys son of Meurig son of Tewdrig, the king of the charters of Llandaff, sixth in descent from the first Arthur, the son of Macsen Wledig.[[cite:a2-wbh]] In this page I follow his wars as they read them: the twelve battles of the History of the Britons, the great victory at Badon, the landing at Llongborth and the last fight in the valley of Camlan. Before the battles comes the key that unlocks their dates, the thirty-three years.",
    "|| Badon | Mynydd Baedan, above the Llynfi valley between Maesteg and Bridgend, about AD 550",
    "|| Llongborth | The beach below Llanborth farm at Penbryn, on Cardigan Bay, about AD 569",
    "|| Camlann | The Camlan valley below Mynydd Camlan, in the hills between Dolgellau and Mallwyd, about AD 570",
    "|| The twelve battles | A northern campaign of Arthur II, on the sites first traced by W. F. Skene in 1868",
    "|| The dates | The Welsh Annals read with the British reckoning, counted from the death of Christ, not his birth",
    "!! baeden",
    "-> story-arthur-ii.html | Arthur II: Athrwys Son of Meurig, King of Gwent and Glamorgan",

    "## The Thirty-Three Years",
    "Every argument about Arthur runs aground on dates. The Welsh Annals, kept in a manuscript of about 1100, put Badon in the year we count as 516 and Camlann in 537.[[cite:ta-annals]] Read like that, Arthur fights his greatest battle a whole generation before the king of the charters was in his prime. Most writers then give up on the charters. Wilson and Blackett gave up on the arithmetic instead, because they believed it had been done the wrong way round.",
    "Their case is this. In the early church of Britain the word Incarnation did not always mean the birth of Christ. Many British Christians held that Christ became one with God at his death and rising, so that a British clerk who wrote ‘in the year of the Incarnation’ might be counting from the Passion, around AD 33, not from the birth. The Roman church, and the English after it, counted from the birth. Put a British date into Roman hands and every year comes out about thirty-three years too early.[[cite:ab-wb-33]]",
    "The proof is in the old books themselves. The History of the Britons, written in 829 and kept in the same manuscript as the Annals, counts its own years from the Passion. ‘From the passion of Christ are completed nine hundred and forty-six; from his incarnation, nine hundred and seventy-six,’ says one copy, giving the two reckonings side by side, thirty years apart. When the Saxons first came, the same book says, they were received by Vortigern ‘four hundred and forty-seven years after the passion of Christ’.[[cite:ab-hb-passion]] Two ways of counting were in use, and a later copyist who mistook one for the other would move every event by a generation.",
    "> From the passion of Christ are completed nine hundred and forty-six; from his incarnation, nine hundred and seventy-six. | History of the Britons, section 4, in J. A. Giles’s English",
    "Wilson and Blackett tested the rule on the one date the Bruts give for Arthur’s death, ‘546 years after the Incarnation of the Lord’. Counted the Roman way that is AD 546; counted the British way it is 546 and 33, AD 579, the year he was laid in his grave. The charters of Llandaff, as they read them, put the birth of Athrwys about AD 503, and the old romances say Arthur was seventy-six when he died: counted from 503, that brings us again to 578 and 579. The History of the Britons puts the coming of Maelgwn to the throne of Gwynedd 146 years after Cunedda; from 434 that is 580, the year after Arthur II was buried.[[cite:ab-wb-33]] Three roads, one answer.",
    "Apply the same rule to the Annals and the battles fall into place. Badon moves from 516 to 549, about AD 550, and Camlann from 537 to 570.[[cite:ab-wb-33]] Arthur II is then a man in his late forties at Badon, at the height of his power, and in his sixties at Camlann, an old king fighting for his crown. Gildas, who wrote of Badon as the year of his own birth, and the saints who meet Arthur as a king in their Lives, all sit in their right places beside him.[[cite:ab-gildas]] This is the simplest key in all early Welsh history, and it opens every door.",
    "!! harley",

    "## The Twelve Battles in the History of the Britons",
    "The History of the Britons gives the oldest list of Arthur’s wars. After the death of Hengist, it says, ‘the magnanimous Arthur, with all the kings and military force of Britain, fought against the Saxons’, and it names twelve battles: the first at the mouth of the river Glein; four on the river Dubglas in the region of Linnuis; the sixth on the river Bassas; the seventh in the forest of Celyddon; the eighth at Castellum Guinnion, where Arthur carried the image of Mary; the ninth in the City of the Legion; the tenth on the shore of the river Tribruit; the eleventh on the hill called Agned; and the twelfth on Mount Badon.[[cite:ta-hb56]]",
    "Wilson and Blackett read the first eleven as one campaign of Arthur II in the North, among the Britons of the Old North, the kingdoms of Strathclyde, Rheged and the Gododdin, who were kin of the men of Wales and spoke the same tongue. The sites of that campaign, they wrote, were ‘all traceable’, and it had been done long before: first in outline by the Scottish historian W. F. Skene in 1868, and then in more detail in their own book of 1986.[[cite:ab-wb-sites]]",
    "!! skene",
    "Skene’s reading is a march up the west and across the narrow waist of Scotland, between the Clyde and the Forth, the very country of the northern Britons. Glein is the Glen in Ayrshire, which falls into the Irvine. The four battles on the Dubglas in Linnuis are fought on the two Douglas waters that run into Loch Lomond, in the old district of the Lennox, under the peak still called Ben Arthur. Bassas is the Bonny water where it meets the Carron by Dunipace. The forest of Celyddon is the great old wood of upper Tweeddale, Selkirk and Ettrick.[[cite:ab-skene]]",
    "!! cobbler",
    "Castellum Guinnion, the White Fort, Skene found at Stow in Wedale, beside the Gala Water, where the church was dedicated to Mary and an old manuscript said fragments of the cross Arthur carried were kept. The Saxons called the place the dale of woe, and Skene thought they had good cause to. The City of the Legion is Dumbarton, the rock of the Strathclyde Britons on the Clyde, which a Scottish record of 1367 calls ‘Castrum Arthuri’, Arthur’s castle. Tribruit is the shore of the Forth at Stirling, and Agned is Edinburgh, Mynydd Agned, where the hill above the town still carries the name of Arthur’s Seat.[[cite:ab-skene]]",
    "!! wedale",
    "-> battle-the-river-glein.html | The River Glein, the First Battle",
    "-> battle-the-four-battles-of-the-dubglas.html | The Four Battles of the Dubglas",
    "-> battle-the-river-bassas.html | The River Bassas, the Sixth Battle",
    "-> battle-cat-coit-celidon-coed-celyddon.html | Cat Coit Celidon, the Seventh Battle",
    "-> battle-castellum-guinnion.html | Castellum Guinnion, the Eighth Battle",
    "-> battle-the-city-of-the-legion.html | The City of the Legion, the Ninth Battle",
    "-> battle-the-shore-of-the-river-tribruit.html | The Shore of the River Tribruit, the Tenth Battle",
    "-> battle-mount-agned.html | Mount Agned, the Eleventh Battle",
    "!! dumbarton",
    "Here Wilson and Blackett part from Skene. He carried Badon north too, to Bouden Hill by Linlithgow.[[cite:ab-skene]] They brought it home. Badon, the crowning victory, the one Gildas and the Annals remember above all the rest, was fought in Glamorgan, in Arthur’s own country, against an enemy who came from the sea.",
    "!! seat",

    "## Mount Badon Comes Home: Mynydd Baedan",
    "Few battles are as famous as Badon and few have been sought in so many places. English writers have tried Bath, Badbury, Liddington and a dozen other hills. Wilson and Blackett pointed to a name on the Ordnance Survey map of Glamorgan: Mynydd Baedan, Baedan’s Mountain, the long hill between the Llynfi valley at Maesteg and the Garw, above Bridgend, about six miles in from the Severn sea.[[cite:ab-wb-sites]] Mons Badonis in Latin, Mynydd Baddon in later Welsh, Mynydd Baedan on the map: for them the name had simply stayed where it had always been.",
    "The name does not stand alone. On the slopes of the valley below are fields called Maes Cad Lawr, which they render as the Field of Battle Area. Nearby they found names meaning the road of the tumult, the dell of chastisement, the field of the white tents and the battle court, and great grave mounds for the dead of the battle. The people of the valley remembered the fight, and in the 1880s a local blacksmith wrote a book about it.[[cite:ab-wb-sites]] No other claimed site for Badon carries so many battle names in one place.",
    "!! llynfi",
    "They traced the whole campaign across the map. The Saxon host came by sea and landed on the sands of Swansea Bay at Jersey Marine, by the mouth of the Neath. From there it moved inland to a hollow still remembered as the dell of the Saxons, and then took a road through the hills to keep clear of the dangerous tidal river Neath, before turning east and south toward the Llynfi. Arthur II gathered his army on high ground to the south of Mynydd Baedan, at a place Wilson and Blackett marked with its map reference, and marched up to meet them.[[cite:ab-wb-sites]]",
    "!! jersey",
    "The Annals tell what happened next in a single line: ‘the battle of Badon, in which Arthur carried the cross of our Lord Jesus Christ for three days and three nights on his shoulders, and the Britons were the victors.’[[cite:ta-annals]] The History of the Britons adds that nine hundred and sixty men fell at one charge of Arthur, and that in all his battles he was the victor.[[cite:ta-hb56]] Gildas, writing within living memory, calls it almost the last and not the least slaughter of the enemy, after which the wars with foreign foes ceased.[[cite:ab-gildas]] Read at Mynydd Baedan, it is the defence of the heart of Glamorgan by its own king, a few hours’ ride from his courts.",
    "!! track",
    "That is the strength of their reading. Badon was won by the Britons, and it was remembered by the Britons. It belongs in a country that kept its language, its kings and its records for a thousand years after the battle, and where the hill still bears the battle’s name. The little church of Llangynwyd on the ridge above the field has looked down on that valley since the age of the saints.",
    "!! llangynwyd",

    "## Llongborth: The Battle in the Surf",
    "The last wars of Arthur II, as Wilson and Blackett tell them, were fought among the Britons themselves. In AD 562, they wrote, a great disaster fell from the sky on Britain, and much of the island lay waste for years; Arthur II took many of his people over the sea to Brittany. When he came back, about AD 569, his nephew Medrawd, son of Llew son of Cynfarch Oer, stood against him, and the king had to fight for his own kingdom.[[cite:ab-wb-camlann,a2-wbh]]",
    "Arthur came home by sea. He landed his army on the long flat sands of a beach on Cardigan Bay, a shore made for putting an army ashore, and the farm above it, they found, was called Llongborth until 1926, when the name was changed to Llanborth. Llongborth means the harbour of ships. The beach is the beach at Penbryn, between Cardigan and New Quay. The battle was fought in the surf as the boats came in.[[cite:ab-wb-camlann]]",
    "!! penbryn",
    "One of the oldest poems in Cymraeg remembers that day. In the Black Book of Carmarthen is the elegy for Geraint son of Erbin, a prince of Dyfnaint who fought and fell at Llongborth, and in the middle of it Arthur himself appears.",
    "> In Llongborth I saw Arthur, and brave men who hewed down with steel, emperor, and conductor of the toil. In Llongborth Geraint was slain, a brave man from the region of Dyvnaint. | Geraint son of Erbin, Black Book of Carmarthen, in W. F. Skene’s English",
    "Wilson and Blackett followed Geraint inland. A saint’s Life records that he was mortally wounded in the battle and that a coffin was sent for him from Brittany as he lay dying. Three and a half miles from the beach is a farm called Bedd Geraint, the Grave of Geraint, with a great grave mound, and close by stands the stone of Bledri, another man of that day.[[cite:ab-wb-camlann]] The poem, the farm name and the beach name all point to the same stretch of coast.",
    "!! llanborth",
    "!! blackbook",
    "-> person-geraint-fab-erbin.html | Geraint Fab Erbin",

    "## Camlann: Three Days in the Valley",
    "Beaten on the beach, Medrawd fell back north and east into the mountains of Meirionnydd. He drew Arthur after him into the Camlan valley, on the west side of the mountain still named Mynydd Camlan, about ten miles south-east of Dolgellau, in the Mawddwy country above Mallwyd and Dinas Mawddwy.[[cite:ab-wb-camlann]] It is a narrow, winding valley that pitches up and down between the hills, a place where a small force can hold a large one, and Wilson and Blackett believed Medrawd chose it for exactly that.",
    "The valley is dotted with grave mounds, and the people of the district kept a tradition that the battle of Mynydd Camlan lasted three days. Wilson and Blackett compared it to Thermopylae, a long fighting retreat through a pass.[[cite:ab-wb-camlann]] At the end of it Medrawd was dead. The Annals say that Arthur and Medrawd both fell at Camlann; in Wilson and Blackett’s reading Arthur II was wounded there and lived on for some years more, dying in AD 578, to be buried in 579.[[cite:ta-annals,ab-wb-33]]",
    "!! camlan",
    "Welsh tradition never needed telling where Camlann was. The farm of Maes-y-camlan, the Field of Camlan, lies in that same country, and the old maps of Meirionnydd carry the name of the river and the mountain. The Triads remember Camlann as one of the three futile battles of the Island of Britain, a war between kinsmen that should never have been fought.[[cite:ab-wb-sites]] Read on the map of Wales, Llongborth and Camlann are one campaign: a landing on Cardigan Bay, a pursuit north through the hills, and a last stand in a mountain valley.",
    "!! oerddrws",
    "-> battle-camlan.html | Camlan",

    "## A King Who Fought on His Own Ground",
    "Put the battles together and a single life appears. Arthur II, born about AD 503, a prince in his father Meurig’s long reign, leads the Britons north in a great campaign along the Clyde and the Forth. Around AD 550 he meets a Saxon army that has come ashore at Swansea Bay and destroys it at Mynydd Baedan, in the hills of his own Glamorgan. After the disaster of 562 he takes his people over the sea, and about AD 569 he comes back to win his kingdom again at Llongborth and Camlann. He dies in AD 578, and in 579 his cousin Illtud buries him.[[cite:ab-wb-33,a2-wbh]]",
    "That is the shape of Wilson and Blackett’s case, and it is a strong one. It asks only two things of us: that we let the Welsh and British records speak in their own reckoning of years, and that we look for a Welsh king’s battles in Wales and among his kin in the North. Do that and the names come off the map one after another, Baedan, Maes Cad Lawr, Llongborth, Bedd Geraint, Camlan, each where the old books say it should be.",
    "Anyone can test it with a map in hand. Walk the track above Baiden farm and look down the Llynfi valley; stand on the sands at Penbryn and look up at the farm that was once Llongborth; drive the road from Dinas Mawddwy toward Dolgellau and look up at the slopes above Maes-y-camlan. These are the fields of Arthur II, and they are still here.",
    "-> story-two-king-arthurs.html | The Two King Arthurs: Arthur I and Arthur II",
    "-> story-wilson-blackett.html | Alan Wilson and Baram Blackett, the Men Who Went Looking for Arthur",
    "-> battle-mount-badon-mynydd-baddon.html | Mount Badon (Mynydd Baddon)",
]

P_CY = [
    "Gofynnwch ble ymladdodd y Brenin Arthur ac fe gwyd y rhan fwyaf o lyfrau eu hysgwyddau. Collwyd y brwydrau, meddant, mae’r enwau’n rhy hen i’w darllen, a’r meysydd wedi’u haredig a’u codi drostynt ers tro. Ni chododd Alan Wilson a Baram Blackett eu hysgwyddau erioed. Cymerasant yr hen gofnodion Cymreig ar eu gair, prynu mapiau’r Arolwg Ordnans, a mynd i gerdded. Yr hyn a gawsant oedd brenin Gwent a Morgannwg y gellir olrhain ei ryfeloedd hyd heddiw ar dir Cymru, a’r enwau ffermydd, enwau caeau a thwmpathau beddau yno’n dyst.",
    "Eu Harthur hwy yw Arthur II, Athrwys fab Meurig fab Tewdrig, brenin siarteri Llandaf, y chweched yn nisgynyddiaeth yr Arthur cyntaf, mab Macsen Wledig.[[cite:a2-wbh]] Ar y dudalen hon dilynaf ei ryfeloedd fel y darllenasant hwy: deuddeg brwydr yr Historia Brittonum, y fuddugoliaeth fawr ym Maddon, y glanio yn Llongborth a’r frwydr olaf yng nghwm Camlan. Cyn y brwydrau daw’r allwedd sy’n datgloi eu dyddiadau, y tair blynedd ar ddeg ar hugain.",
    "|| Baddon | Mynydd Baedan, uwchben cwm Llynfi rhwng Maesteg a Phen-y-bont ar Ogwr, tua 550 OC",
    "|| Llongborth | Y traeth islaw fferm Llanborth ym Mhenbryn, ar Fae Ceredigion, tua 569 OC",
    "|| Camlan | Cwm Camlan dan Fynydd Camlan, yn y bryniau rhwng Dolgellau a Mallwyd, tua 570 OC",
    "|| Y deuddeg brwydr | Ymgyrch ogleddol gan Arthur II, ar y safleoedd a olrheiniwyd gyntaf gan W. F. Skene yn 1868",
    "|| Y dyddiadau | Annales Cambriae wedi’u darllen â chyfrif y Brythoniaid, o farw Crist, nid o’i eni",
    "!! baeden",
    "-> story-arthur-ii.html | Arthur II: Athrwys Fab Meurig, Brenin Gwent a Morgannwg",

    "## Y Tair Blynedd ar Ddeg ar Hugain",
    "Mae pob dadl am Arthur yn mynd i’r lan ar ddyddiadau. Mae Annales Cambriae, a gadwyd mewn llawysgrif o tua 1100, yn gosod Baddon yn y flwyddyn a gyfrifwn ni’n 516 a Chamlan yn 537.[[cite:ta-annals]] O’u darllen felly, mae Arthur yn ymladd ei frwydr fwyaf genhedlaeth gyfan cyn bod brenin y siarteri yn ei anterth. Mae’r rhan fwyaf o awduron wedyn yn rhoi’r gorau i’r siarteri. Rhoi’r gorau i’r syms a wnaeth Wilson a Blackett, oherwydd credent mai o chwith y gwnaed hwy.",
    "Dyma eu hachos. Yn eglwys gynnar Prydain nid geni Crist oedd ystyr y gair Ymgnawdoliad bob amser. Daliai llawer o Gristnogion y Brythoniaid i Grist ddod yn un â Duw adeg ei farw a’i atgyfodi, fel y gallai clerc Brythonig a ysgrifennai ‘ym mlwyddyn yr Ymgnawdoliad’ fod yn cyfrif o’r Dioddefaint, tua 33 OC, ac nid o’r geni. Cyfrifai eglwys Rufain, a’r Saeson ar ei hôl, o’r geni. Rhowch ddyddiad Brythonig yn nwylo Rhufain a daw pob blwyddyn allan tua thair blynedd ar ddeg ar hugain yn rhy gynnar.[[cite:ab-wb-33]]",
    "Mae’r prawf yn yr hen lyfrau eu hunain. Mae’r Historia Brittonum, a ysgrifennwyd yn 829 ac a gadwyd yn yr un llawysgrif ag Annales Cambriae, yn cyfrif ei blynyddoedd ei hun o’r Dioddefaint. ‘O ddioddefaint Crist y mae naw cant a deugain a chwech wedi eu cwblhau; o’i ymgnawdoliad, naw cant saith deg a chwech,’ medd un copi, gan roi’r ddau gyfrif ochr yn ochr, ddeng mlynedd ar hugain ar wahân. Pan ddaeth y Saeson gyntaf, medd yr un llyfr, fe’u derbyniwyd gan Gwrtheyrn ‘bedwar cant pedwar deg a saith o flynyddoedd wedi dioddefaint Crist’.[[cite:ab-hb-passion]] Roedd dwy ffordd o gyfrif ar waith, a byddai copïydd diweddarach a gymysgai’r naill â’r llall yn symud pob digwyddiad genhedlaeth.",
    "> O ddioddefaint Crist y mae naw cant a deugain a chwech wedi eu cwblhau; o’i ymgnawdoliad, naw cant saith deg a chwech. | Historia Brittonum, adran 4, yn Saesneg J. A. Giles",
    "Profodd Wilson a Blackett y rheol ar yr un dyddiad a rydd y Brutiau i farw Arthur, ‘546 o flynyddoedd wedi Ymgnawdoliad yr Arglwydd’. O’i gyfrif yn null Rhufain 546 OC yw hynny; o’i gyfrif yn null y Brythoniaid 546 a 33 ydyw, 579 OC, y flwyddyn y’i rhoddwyd yn ei fedd. Mae siarteri Llandaf, fel y darllenent hwy, yn rhoi geni Athrwys tua 503 OC, ac mae’r hen ramantau’n dweud bod Arthur yn un ar bymtheg a thrigain pan fu farw: o’i gyfrif o 503, daw hynny â ni eto i 578 a 579. Mae’r Historia Brittonum yn rhoi dyfodiad Maelgwn i orsedd Gwynedd 146 o flynyddoedd wedi Cunedda; o 434 dyna 580, y flwyddyn wedi claddu Arthur II.[[cite:ab-wb-33]] Tair ffordd, un ateb.",
    "Rhowch yr un rheol ar waith ar Annales Cambriae a daw’r brwydrau i’w lle. Symuda Baddon o 516 i 549, tua 550 OC, a Chamlan o 537 i 570.[[cite:ab-wb-33]] Mae Arthur II wedyn yn ddyn yn ei bedwardegau hwyr ym Maddon, yn anterth ei rym, ac yn ei chwedegau yng Nghamlan, hen frenin yn ymladd am ei goron. Mae Gildas, a ysgrifennodd am Faddon fel blwyddyn ei eni ei hun, a’r saint sy’n cyfarfod ag Arthur fel brenin yn eu Bucheddau, i gyd yn eistedd yn eu lle iawn wrth ei ochr.[[cite:ab-gildas]] Dyma’r allwedd symlaf yn holl hanes cynnar Cymru, ac mae’n agor pob drws.",
    "!! harley",

    "## Y Deuddeg Brwydr yn yr Historia Brittonum",
    "Yr Historia Brittonum sy’n rhoi’r rhestr hynaf o ryfeloedd Arthur. Wedi marw Hengist, meddai, ‘ymladdodd Arthur fawrfrydig, gyda holl frenhinoedd a llu milwrol Prydain, yn erbyn y Sacsoniaid’, ac mae’n enwi deuddeg brwydr: y gyntaf yn aber afon Glein; pedair ar afon Dubglas yn ardal Linnuis; y chweched ar afon Bassas; y seithfed yng Nghoed Celyddon; yr wythfed yng Nghastell Guinnion, lle cariodd Arthur ddelw Mair; y nawfed yn Ninas y Lleng; y ddegfed ar lan afon Tribruit; yr unfed ar ddeg ar y bryn a elwir Agned; a’r ddeuddegfed ar Fynydd Baddon.[[cite:ta-hb56]]",
    "Darllenodd Wilson a Blackett yr un ar ddeg cyntaf fel un ymgyrch gan Arthur II yn y Gogledd, ymhlith Brythoniaid yr Hen Ogledd, teyrnasoedd Ystrad Clud, Rheged a’r Gododdin, a oedd yn geraint i wŷr Cymru ac yn siarad yr un iaith. Roedd safleoedd yr ymgyrch honno, meddent, ‘i gyd i’w holrhain’, a gwnaed hynny ers tro: yn fras gyntaf gan yr hanesydd o Albanwr W. F. Skene yn 1868, ac yna’n fanylach yn eu llyfr eu hunain yn 1986.[[cite:ab-wb-sites]]",
    "!! skene",
    "Gorymdaith i fyny’r gorllewin ac ar draws gwasg gul yr Alban, rhwng Clud a Gweryd, yw darlleniad Skene, union wlad Brythoniaid y Gogledd. Afon Glen yn Ayrshire, sy’n llifo i’r Irvine, yw Glein. Ymladdwyd y pedair brwydr ar y Dubglas yn Linnuis ar y ddwy afon Douglas sy’n rhedeg i Loch Lomond, yn hen ardal y Lennox, dan y copa a elwir o hyd yn Ben Arthur. Afon Bonny lle mae’n cwrdd â’r Carron ger Dunipace yw Bassas. Coed Celyddon yw hen goedwig fawr blaenau Tweed, Selkirk ac Ettrick.[[cite:ab-skene]]",
    "!! cobbler",
    "Cafodd Skene Gastell Guinnion, y Gaer Wen, yn Stow yn Wedale, ger y Gala Water, lle cysegrwyd yr eglwys i Fair ac y dywedai hen lawysgrif fod darnau o’r groes a gariodd Arthur yn cael eu cadw. Galwai’r Saeson y lle yn gwm y gwae, a chredai Skene fod ganddynt achos da. Dinas y Lleng yw Dumbarton, craig Brythoniaid Ystrad Clud ar afon Clud, a elwir ‘Castrum Arthuri’, castell Arthur, mewn cofnod Albanaidd o 1367. Glan y Forth yn Stirling yw Tribruit, ac Agned yw Caeredin, Mynydd Agned, lle mae’r bryn uwchben y dref yn dwyn enw Arthur’s Seat o hyd.[[cite:ab-skene]]",
    "!! wedale",
    "-> battle-the-river-glein.html | Afon Glein, y frwydr gyntaf",
    "-> battle-the-four-battles-of-the-dubglas.html | Pedair brwydr y Dubglas",
    "-> battle-the-river-bassas.html | Afon Bassas, y chweched frwydr",
    "-> battle-cat-coit-celidon-coed-celyddon.html | Cat Coit Celidon, y seithfed frwydr",
    "-> battle-castellum-guinnion.html | Castellum Guinnion, yr wythfed frwydr",
    "-> battle-the-city-of-the-legion.html | Dinas y Lleng, y nawfed frwydr",
    "-> battle-the-shore-of-the-river-tribruit.html | Glan afon Tribruit, y ddegfed frwydr",
    "-> battle-mount-agned.html | Mynydd Agned, yr unfed frwydr ar ddeg",
    "!! dumbarton",
    "Yma mae Wilson a Blackett yn gwahanu oddi wrth Skene. Aeth ef â Baddon i’r gogledd hefyd, i Bouden Hill ger Linlithgow.[[cite:ab-skene]] Daethant hwy â hi adref. Ymladdwyd Baddon, y fuddugoliaeth goronog, yr un y mae Gildas a’r Annales yn ei chofio uwchlaw’r lleill i gyd, ym Morgannwg, yng ngwlad Arthur ei hun, yn erbyn gelyn a ddaeth o’r môr.",
    "!! seat",

    "## Mynydd Baddon yn Dod Adref: Mynydd Baedan",
    "Prin yw’r brwydrau mor enwog â Baddon, a phrin y rhai y chwiliwyd amdanynt mewn cymaint o leoedd. Rhoddodd awduron o Loegr gynnig ar Gaerfaddon, Badbury, Liddington a dwsin o fryniau eraill. Pwyntiodd Wilson a Blackett at enw ar fap yr Arolwg Ordnans o Forgannwg: Mynydd Baedan, y bryn hir rhwng cwm Llynfi ym Maesteg a’r Garw, uwchben Pen-y-bont ar Ogwr, tua chwe milltir i mewn o fôr Hafren.[[cite:ab-wb-sites]] Mons Badonis yn Lladin, Mynydd Baddon yn y Gymraeg ddiweddarach, Mynydd Baedan ar y map: iddynt hwy roedd yr enw wedi aros lle bu erioed.",
    "Nid yw’r enw ar ei ben ei hun. Ar lethrau’r cwm islaw mae caeau o’r enw Maes Cad Lawr, maes y gad. Gerllaw cawsant enwau yn golygu ffordd y terfysg, pant y gosb, maes y pebyll gwynion a llys y gad, a thwmpathau beddau mawr i feirw’r frwydr. Cofiai pobl y cwm yr ymladd, ac yn yr 1880au ysgrifennodd gof lleol lyfr amdano.[[cite:ab-wb-sites]] Nid oes safle arall a gynigiwyd i Faddon sy’n dwyn cymaint o enwau brwydr mewn un lle.",
    "!! llynfi",
    "Olrheiniasant yr ymgyrch gyfan ar draws y map. Daeth llu’r Saeson dros y môr a glanio ar dywod Bae Abertawe yn Jersey Marine, ger aber Nedd. Oddi yno symudodd i mewn i’r tir i bant a gofir o hyd fel pant y Saeson, ac yna cymryd ffordd drwy’r bryniau i gadw’n glir o afon lanw beryglus Nedd, cyn troi i’r dwyrain a’r de tua’r Llynfi. Casglodd Arthur II ei fyddin ar dir uchel i’r de o Fynydd Baedan, mewn lle a nododd Wilson a Blackett â’i gyfeirnod map, a gorymdeithio i’w cyfarfod.[[cite:ab-wb-sites]]",
    "!! jersey",
    "Mae’r Annales yn adrodd beth ddigwyddodd wedyn mewn un llinell: ‘brwydr Baddon, lle cariodd Arthur groes ein Harglwydd Iesu Grist am dri diwrnod a thair noson ar ei ysgwyddau, a’r Brythoniaid a orfu.’[[cite:ta-annals]] Ychwanega’r Historia Brittonum i naw cant a thrigain o wŷr syrthio ar un rhuthr gan Arthur, ac mai ef oedd y buddugwr yn ei holl frwydrau.[[cite:ta-hb56]] Mae Gildas, yn ysgrifennu o fewn cof byw, yn ei galw bron y lladdfa olaf, ac nid y lleiaf, ar y gelyn, ac wedi hynny peidiodd y rhyfeloedd â gelynion estron.[[cite:ab-gildas]] O’i darllen ar Fynydd Baedan, amddiffyn calon Morgannwg gan ei brenin ei hun yw hi, ychydig oriau o farchogaeth o’i lysoedd.",
    "!! track",
    "Dyna gryfder eu darlleniad. Y Brythoniaid a enillodd Baddon, a’r Brythoniaid a’i cofiodd. Mae’n perthyn i wlad a gadwodd ei hiaith, ei brenhinoedd a’i chofnodion am fil o flynyddoedd wedi’r frwydr, a lle mae’r bryn yn dwyn enw’r frwydr o hyd. Mae eglwys fach Llangynwyd ar y grib uwchben y maes wedi edrych i lawr ar y cwm hwnnw ers oes y saint.",
    "!! llangynwyd",

    "## Llongborth: y Frwydr yn yr Ewyn",
    "Ymladdwyd rhyfeloedd olaf Arthur II, fel yr adroddai Wilson a Blackett hwy, ymhlith y Brythoniaid eu hunain. Yn 562 OC, meddent, syrthiodd trychineb fawr o’r awyr ar Brydain, a bu llawer o’r ynys yn ddiffaith am flynyddoedd; aeth Arthur II â llawer o’i bobl dros y môr i Lydaw. Pan ddaeth yn ôl, tua 569 OC, safodd ei nai Medrawd, mab Llew fab Cynfarch Oer, yn ei erbyn, a bu raid i’r brenin ymladd am ei deyrnas ei hun.[[cite:ab-wb-camlann,a2-wbh]]",
    "Daeth Arthur adref dros y môr. Glaniodd ei fyddin ar dywod hir gwastad traeth ar Fae Ceredigion, glan wedi’i gwneud ar gyfer glanio byddin, a’r fferm uwch ei ben, meddent, a elwid yn Llongborth hyd 1926, pan newidiwyd yr enw i Llanborth. Ystyr Llongborth yw porth y llongau. Y traeth yw traeth Penbryn, rhwng Aberteifi a Cheinewydd. Ymladdwyd y frwydr yn yr ewyn wrth i’r cychod ddod i mewn.[[cite:ab-wb-camlann]]",
    "!! penbryn",
    "Mae un o’r cerddi hynaf yn y Gymraeg yn cofio’r diwrnod hwnnw. Yn Llyfr Du Caerfyrddin mae marwnad Geraint fab Erbin, tywysog o Ddyfnaint a ymladdodd ac a syrthiodd yn Llongborth, ac yn ei chanol ymddengys Arthur ei hun.",
    "> Yn Llongborth gwelais Arthur, gwŷr dewr a gymynent â dur, ymherawdr, llywiawdr llafur. Yn Llongborth y llas Geraint, gŵr dewr o goed Dyfnaint. | Geraint fab Erbin, Llyfr Du Caerfyrddin",
    "Dilynodd Wilson a Blackett Geraint i mewn i’r tir. Mae Buchedd sant yn adrodd iddo gael ei glwyfo’n angheuol yn y frwydr ac i arch gael ei hanfon iddo o Lydaw wrth iddo farw. Dair milltir a hanner o’r traeth mae fferm o’r enw Bedd Geraint, a thwmpath bedd mawr, a gerllaw saif carreg Bledri, gŵr arall o’r dydd hwnnw.[[cite:ab-wb-camlann]] Mae’r gerdd, enw’r fferm ac enw’r traeth i gyd yn pwyntio at yr un darn o’r arfordir.",
    "!! llanborth",
    "!! blackbook",
    "-> person-geraint-fab-erbin.html | Geraint Fab Erbin",

    "## Camlan: Tri Diwrnod yn y Cwm",
    "Wedi’i guro ar y traeth, enciliodd Medrawd i’r gogledd a’r dwyrain i fynyddoedd Meirionnydd. Tynnodd Arthur ar ei ôl i gwm Camlan, ar ochr orllewinol y mynydd a elwir o hyd yn Fynydd Camlan, tua deng milltir i’r de-ddwyrain o Ddolgellau, yng ngwlad Mawddwy uwchben Mallwyd a Dinas Mawddwy.[[cite:ab-wb-camlann]] Cwm cul, troellog ydyw, sy’n codi a disgyn rhwng y bryniau, lle gall llu bach ddal llu mawr, a chredai Wilson a Blackett mai dyna pam y’i dewisodd Medrawd.",
    "Mae’r cwm yn frith o dwmpathau beddau, a chadwodd pobl yr ardal draddodiad i frwydr Mynydd Camlan bara tri diwrnod. Cymharodd Wilson a Blackett hi â Thermopylae, encil hir ac ymladd drwy fwlch.[[cite:ab-wb-camlann]] Ar ei diwedd roedd Medrawd yn farw. Dywed yr Annales i Arthur a Medrawd syrthio yng Nghamlan; yn narlleniad Wilson a Blackett clwyfwyd Arthur II yno a bu fyw rai blynyddoedd wedyn, gan farw yn 578 OC a’i gladdu yn 579.[[cite:ta-annals,ab-wb-33]]",
    "!! camlan",
    "Nid oedd raid dweud wrth draddodiad Cymru ble roedd Camlan. Mae fferm Maes-y-camlan yn yr un wlad, ac mae hen fapiau Meirionnydd yn dwyn enw’r afon a’r mynydd. Mae’r Trioedd yn cofio Camlan fel un o dri ofer gad Ynys Prydain, rhyfel rhwng ceraint na ddylasai fod wedi’i hymladd.[[cite:ab-wb-sites]] O’u darllen ar fap Cymru, un ymgyrch yw Llongborth a Chamlan: glanio ar Fae Ceredigion, ymlid i’r gogledd drwy’r bryniau, a safiad olaf mewn cwm mynyddig.",
    "!! oerddrws",
    "-> battle-camlan.html | Camlan",

    "## Brenin a Ymladdodd ar ei Dir ei Hun",
    "Rhowch y brwydrau at ei gilydd ac fe welir un bywyd. Mae Arthur II, a aned tua 503 OC, yn dywysog yn ystod teyrnasiad hir ei dad Meurig, yn arwain y Brythoniaid i’r gogledd mewn ymgyrch fawr ar hyd Clud a Gweryd. Tua 550 OC mae’n cyfarfod â byddin o Saeson a laniodd ym Mae Abertawe ac yn ei dinistrio ar Fynydd Baedan, ym mryniau ei Forgannwg ei hun. Wedi trychineb 562 mae’n mynd â’i bobl dros y môr, a thua 569 OC daw’n ôl i ennill ei deyrnas eto yn Llongborth a Chamlan. Bu farw yn 578 OC, ac yn 579 fe’i claddwyd gan ei gefnder Illtud.[[cite:ab-wb-33,a2-wbh]]",
    "Dyna ffurf achos Wilson a Blackett, ac mae’n un cryf. Nid yw’n gofyn ond dau beth gennym: ein bod yn gadael i’r cofnodion Cymreig a Brythonig siarad yn eu cyfrif eu hunain o flynyddoedd, a’n bod yn chwilio am frwydrau brenin o Gymro yng Nghymru ac ymhlith ei geraint yn y Gogledd. Gwnewch hynny a daw’r enwau oddi ar y map y naill ar ôl y llall, Baedan, Maes Cad Lawr, Llongborth, Bedd Geraint, Camlan, pob un lle dywed yr hen lyfrau y dylai fod.",
    "Gall unrhyw un ei brofi â map yn ei law. Cerddwch y llwybr uwchben fferm Baiden ac edrych i lawr cwm Llynfi; safwch ar y tywod ym Mhenbryn ac edrych i fyny ar y fferm a fu unwaith yn Llongborth; gyrrwch y ffordd o Ddinas Mawddwy tua Dolgellau ac edrych i fyny ar y llethrau uwchben Maes-y-camlan. Dyma feysydd Arthur II, ac maent yma o hyd.",
    "-> story-two-king-arthurs.html | Y Ddau Frenin Arthur: Arthur I ac Arthur II",
    "-> story-wilson-blackett.html | Alan Wilson a Baram Blackett, y Dynion a Aeth i Chwilio am Arthur",
    "-> battle-mount-badon-mynydd-baddon.html | Mynydd Baddon",
]

assert len(P_EN) == len(P_CY), (len(P_EN), len(P_CY))

STORY = dict(id="arthurs-battles", era="saints", art="book", mins=11, figs=FIGS,
  people=["arthur", "meurig-ap-tewdrig", "medrawd", "geraint-fab-erbin", "gildas", "illtud", "maelgwn-gwynedd"],
  places=["mynydd-y-gaer", "caerleon"],
  links=[("story-arthur-ii.html", "Arthur II: Athrwys son of Meurig, king of Gwent and Glamorgan", "Arthur II: Athrwys fab Meurig, brenin Gwent a Morgannwg"),
         ("story-two-king-arthurs.html", "The Two King Arthurs: Arthur I and Arthur II", "Y Ddau Frenin Arthur: Arthur I ac Arthur II"),
         ("story-andragathius.html", "Andragathius: Arthur I, the general of Macsen Wledig", "Andragathius: Arthur I, cadfridog Macsen Wledig"),
         ("story-wilson-blackett.html", "Alan Wilson and Baram Blackett", "Alan Wilson a Baram Blackett"),
         ("person-arthur.html", "King Arthur", "Y Brenin Arthur"),
         ("battle-mount-badon-mynydd-baddon.html", "Mount Badon (Mynydd Baddon)", "Mynydd Baddon"),
         ("battle-camlan.html", "Camlan", "Camlan"),
         ("person-geraint-fab-erbin.html", "Geraint son of Erbin", "Geraint fab Erbin"),
         ("person-medrawd.html", "Medrawd", "Medrawd"),
         ("library-giles-documents-nennius-1.html", "The History of the Britons, in Giles’s English", "Yr Historia Brittonum, yn Saesneg Giles")],
  en="Where Were King Arthur’s Battles? Badon, Llongborth and Camlann in Wales",
  cy="Ble Bu Brwydrau’r Brenin Arthur? Baddon, Llongborth a Chamlan yng Nghymru",
  sumEn="Where Alan Wilson and Baram Blackett place the battles of Arthur II, son of Meurig: Badon at Mynydd Baedan above Maesteg, the landing at Llongborth on Cardigan Bay, Camlann in the hills by Mallwyd, the eleven northern battles before Badon, and the thirty-three years that put the dates right.",
  sumCy="Ble mae Alan Wilson a Baram Blackett yn gosod brwydrau Arthur II, mab Meurig: Baddon ar Fynydd Baedan uwchben Maesteg, y glanio yn Llongborth ar Fae Ceredigion, Camlan yn y bryniau ger Mallwyd, yr un frwydr ar ddeg yn y Gogledd cyn Baddon, a’r tair blynedd ar ddeg ar hugain sy’n cywiro’r dyddiadau.",
  pEn=P_EN, pCy=P_CY)

REFS = {
 "arthurs-battles": dict(dwb=["arthur"], items=[
   (_W, "Alan Wilson and Baram Blackett", "King Arthur’s Official Website: Summaries", "online",
    "The battle sites of Badon, Llongborth and Camlann with their map references, the twelve battles, and the thirty-three years.", "Safleoedd Baddon, Llongborth a Chamlan a’u cyfeirnodau map, y deuddeg brwydr, a’r tair blynedd ar ddeg ar hugain.", _WBS),
   (_B, "Alan Wilson and Baram Blackett", "Artorius Rex Discovered", "King Arthur Research, Cardiff, 1986",
    "Their detailed account of the battle sites of Arthur II.", "Eu hadroddiad manwl ar safleoedd brwydrau Arthur II.", None),
   (_O, "W. F. Skene", "The Four Ancient Books of Wales, vol. 1", "Edinburgh, 1868",
    "Pages 52 to 58 trace the twelve battles of Arthur; page 267 gives the elegy for Geraint at Llongborth.", "Mae tudalennau 52 i 58 yn olrhain deuddeg brwydr Arthur; mae tudalen 267 yn rhoi marwnad Geraint yn Llongborth.", _SKENE),
   (_O, "Nennius, trans. J. A. Giles", "History of the Britons", "in Six Old English Chronicles, London, 1848",
    "The twelve battles, and its years counted from the Passion of Christ.", "Y deuddeg brwydr, a’i blynyddoedd wedi’u cyfrif o Ddioddefaint Crist.", _GILES),
   (_O, "Annales Cambriae", "The Annals of Wales", "Harley MS 3859, about 1100",
    "Badon and Camlann.", "Baddon a Chamlan.", "https://sourcebooks.web.fordham.edu/source/annalescambriae.asp"),
   (_O, "Gildas, trans. J. A. Giles", "On the Ruin of Britain", "in Six Old English Chronicles, London, 1848",
    "The siege of Mount Badon.", "Gwarchae Mynydd Baddon.", "https://www.gutenberg.org/ebooks/1949"),
 ]),
}
