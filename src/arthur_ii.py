"""Arthur II: Athrwys son of Meurig, King of Gwent and Glamorgan, a ten-minute long read (story-arthur-ii.html,
/en/long-reads/arthur-ii, /cy/erthyglau/arthur-ii-athrwys-fab-meurig). Asked for by Ifan, 30 November 2026, as the
partner of Andragathius: Arthur I (src/andragathius.py), with The Two King Arthurs (src/two_arthurs.py) between them.
The site's main person page on Arthur (src/arthur.py, person-arthur.html) is also Athrwys; this page tells his life as
Arthur II, in the reading of Alan Wilson and Baram Blackett (src/wilson_blackett.py), and does not repeat the Triads,
poems and twelve battles told there.

Read for this page on 30 November 2026: W. J. Rees, The Liber Landavensis, Llyfr Teilo (1840), in Rees's English: the
Life of Oudoceus (pp. 372-373), the grant of Meurig and Onbrawst (pp. 381-382), the grant of Meurig son of Tewdrig and
the death of Tewdrig (pp. 383-385), the cells in Gower (pp. 386-387), the grant of King Athrwys (pp. 411-412), the grant
of King Ithael and its notes (p. 443) and the list of bishops; the Wilson and Blackett official website (home and
history pages); with the sources of src/two_arthurs.py and src/wilson_blackett.py. Wilson and Blackett's books were not
read in full (copyright): their account is given from their own website and from the pages already on this site, and
they are named as its authors.
House rules (EDITORIAL.md): proud, nothing negative; Arthur is never myth or legend; kings are kings; no Wikipedia;
miles; the two languages pair up line by line; "!! key" is a picture.
"""
from refs import P as _O, B as _B, W as _W

_IA = "https://archive.org/details/"
_LL = _IA + "liberlandavensi00reesgoog"
_WBH = "https://www.black-shuck.co.uk/arthur/history.html"
_LL_BY = ("W. J. Rees, Llandovery, 1840, in Rees’s English", "W. J. Rees, Llanymddyfri, 1840, yn Saesneg Rees")


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("a2-tewdrig", "Book of Llandaf, pp. 383–5", "Llyfr Llandaf, tt. 383–5",
         "The Liber Landavensis: the grant of King Meurig son of Tewdrig", *_LL_BY,
         "Tewdrig ‘gave up his kingdom to his son Meurig, and commenced leading a hermitical life among the rocks of Tintern’; when the Saxons invaded, an angel told him the enemy would flee and ‘for the space of thirty years they will not dare, in the time of thy son, to invade the country’; he stood in the battle ‘on the banks of the Wye, near the ford of Tintern’, the enemy fled, and he was wounded by a lance; he died near the Severn, and Meurig ‘built there an oratory and cemetery’ and granted the land to Llandaf.",
         "Rhoddodd Tewdrig ei deyrnas i’w fab Meurig a dechrau byw fel meudwy ymysg creigiau Tyndyrn; pan oresgynnodd y Saeson, dywedodd angel wrtho y ffoai’r gelyn ac na feiddient am dri deg mlynedd, yn amser ei fab, oresgyn y wlad; safodd yn y frwydr ar lan Gwy ger rhyd Tyndyrn, ffodd y gelyn, a chlwyfwyd ef â gwaywffon; bu farw ger Hafren, ac adeiladodd Meurig yno ‘areithfa a mynwent’ a rhoi’r tir i Landaf.",
         _LL),
    _src("a2-oudoceus", "Book of Llandaf, pp. 372–3, 381–2", "Llyfr Llandaf, tt. 372–3, 381–2",
         "The Liber Landavensis: the Life of Oudoceus, and the grant of Cilcinhinn, Conuoy and Llandeilo Talybont", *_LL_BY,
         "Oudoceus was chosen bishop by the clergy and by ‘King Meurig, and his sons Athrwys, and Idnerth’ and the princes of the diocese; ‘King Meurig, with his two sons, and his wife Onbrawst, daughter of Gwrgan the Great’ received him with joy, and went round the bounds ‘with the King holding the four Gospels in his hand’. In the grant that follows, Meurig and Onbrawst give land at Cilcinhinn, Conuoy and Llandeilo Talybont, witnessed by ‘King Meurig, Onbrawst his wife, his sons Athrwys and Idnerth’.",
         "Dewiswyd Euddogwy’n esgob gan y clerigwyr a chan y Brenin Meurig a’i feibion Athrwys ac Idnerth a thywysogion yr esgobaeth; derbyniodd y Brenin Meurig gyda’i ddau fab a’i wraig Onbrawst, merch Gwrgan Fawr, ef â llawenydd, a cherddasant o amgylch y terfynau â’r brenin yn dal y pedair Efengyl yn ei law. Yn y rhodd sy’n dilyn rhydd Meurig ac Onbrawst dir yng Nghilcinhinn, Conuoy a Llandeilo Tal-y-bont, a’r tystion yw’r Brenin Meurig, Onbrawst ei wraig, a’i feibion Athrwys ac Idnerth.",
         _LL),
    _src("a2-gower", "Book of Llandaf, pp. 386–7", "Llyfr Llandaf, tt. 386–7",
         "The Liber Landavensis: the lost property recovered, the cells in Gower", *_LL_BY,
         "The land of Saint Dubricius in Gower was lost ‘from the time of the mortality, that is of the yellow pestilence, until the time of Athrwys, son of Meurig’; then ‘St. Oudoceus received from the hand of Athrwys, the grandson of Gwrgan the Great, the aforesaid little cells in perpetual consecration’; among the witnesses, ‘King Meurig on behalf of his son Athrwys’.",
         "Collwyd tir Sant Dyfrig yng Ngŵyr ‘o amser y marwolaeth, sef y fad felen, hyd amser Athrwys fab Meurig’; yna derbyniodd Euddogwy ‘o law Athrwys, ŵyr Gwrgan Fawr’, y celloedd bychain yn gysegriad tragwyddol; ymhlith y tystion, ‘y Brenin Meurig ar ran ei fab Athrwys’.",
         _LL),
    _src("a2-cynfarch", "Book of Llandaf, pp. 411–12", "Llyfr Llandaf, tt. 411–12",
         "The Liber Landavensis: the grant of King Athrwys", *_LL_BY,
         "‘Athrwys, King of the region of Gwent, granted to God, and to St. Dubricius, and St. Teilo, and in the hand of Bishop Comereg, the church of Cynfarch the disciple of St. Dubricius’, with Lanndeui, Lann Junabui, Lann Guoruoe, the mansion of Mafurn, Lanncalcuch and Lann Cerniu; ‘King Athrwys went round the whole territory in its circuit … the holy cross being carried before … the King alone carried the Gospel on his back, and confirmed for ever the alms which had been given for the soul of his father Meurig’. Rees: Llancynfarch is St Kinemark near Chepstow, and Lanndeui is Dewstow.",
         "Rhoddodd ‘Athrwys, Brenin gwlad Gwent’, i Dduw, i Sant Dyfrig a Sant Teilo, ac yn llaw’r Esgob Comereg, eglwys Cynfarch disgybl Dyfrig, gyda Llanddewi, Llan Junabui, Llan Guoruoe, maenor Mafurn, Llancalcuch a Llangerniw; aeth y Brenin Athrwys o amgylch yr holl diriogaeth, a’r groes sanctaidd yn cael ei chario o’i flaen, a’r brenin ei hun a gariodd yr Efengyl ar ei gefn, gan gadarnhau am byth yr elusen a roddwyd er enaid ei dad Meurig. Rees: Llangynfarch yw St Kinemark ger Cas-gwent, a Llanddewi yw Dewstow.",
         _LL),
    _src("a2-ergyng", "Book of Llandaf, p. 443 and the bishops", "Llyfr Llandaf, t. 443 a’r esgobion", "The Liber Landavensis: the grant of King Ithael, its notes, and the list of bishops", *_LL_BY,
         "Rees’s notes: the mansion of Mafurn ‘granted by Kings Cynfyn, Athrwys, and Brithgon’; Llanwarow ‘granted first by King Gwrfodw, and afterwards by Athrwys’; Llandinabo ‘granted by Kings Pebiau and Athrwys’. In the list of bishops: ‘Comereg, Bishop in Ergyng in the time of Athrwys son of Meurig, King of Gwent’; and ‘Meurig son of Tewdrig, and his son Athrwys, and grandson Morgan, were Kings of Glamorgan’.",
         "Nodiadau Rees: maenor Mafurn ‘a roddwyd gan y Brenhinoedd Cynfyn, Athrwys a Brithgon’; Llanwarw ‘a roddwyd yn gyntaf gan y Brenin Gwrfoddw, ac wedyn gan Athrwys’; Llandinabo ‘a roddwyd gan y Brenhinoedd Pebiau ac Athrwys’. Yn rhestr yr esgobion: ‘Comereg, Esgob yn Ergyng yn amser Athrwys fab Meurig, Brenin Gwent’; a ‘Meurig fab Tewdrig, a’i fab Athrwys, a’i ŵyr Morgan, a fu’n Frenhinoedd Morgannwg’.",
         _LL),
    _src("a2-wbh", "Wilson and Blackett, history", "Wilson a Blackett, hanes", "King Arthur’s Official Website: British History in the Records",
         "Alan Wilson and Baram Blackett, online", "Alan Wilson a Baram Blackett, ar-lein",
         "‘Arthur I had a son Tathall (Theodore) whose son was Teithrin the Subtle … and he had a son King Teithfallt … and his son was King Tewdrig … and his son was King Meurig … and his eldest son was Arthur II, Arthmael meaning Iron Bear’; the comet of 562 and the army taken to Brittany; Madoc Morfran his brother sailing west; Arthur II’s death in 578 and burial in 579; the Ogmore stone naming Arthmael; the stones found at St Peter’s in 1990; Ithael and Morgan succeeding Arthur II, and his first cousin Illtud burying him.",
         "‘Roedd gan Arthur I fab, Tathal, a’i fab ef oedd Teithrin y Cyfrwys … a chanddo ef fab, y Brenin Teithfallt … a’i fab ef oedd y Brenin Tewdrig … a’i fab ef oedd y Brenin Meurig … a’i fab hynaf oedd Arthur II, Arthmael, sef Arth Haearn’; comed 562 a’r fyddin a aed â hi i Lydaw; Madog Morfran ei frawd yn hwylio i’r gorllewin; marwolaeth Arthur II yn 578 a’i gladdu yn 579; carreg Ogwr yn enwi Arthmael; y meini a gafwyd yn Sant Pedr yn 1990; Ithael a Morgan yn olynu Arthur II, a’i gefnder cyntaf Illtud yn ei gladdu.",
         _WBH),
])

_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_BY2 = ("CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/")
_SA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/")
_SA3 = ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/")
_SA4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/")

FIGS = {
    "llandaf": ("Book of Llandaff page.jpg", "Unknown medieval scribe", *_PD,
                "A page of the Book of Llandaf, the book of the church of Teilo, whose charters name King Athrwys son of Meurig, Arthur II",
                "Tudalen o Lyfr Llandaf, llyfr eglwys Teilo, y mae ei siarteri’n enwi’r Brenin Athrwys fab Meurig, Arthur II", 2058, 3118),
    "death": ("Death.of.Tewdric.jpg", "Unknown engraver, after J. Evan Thomas", *_PD,
              "The Death of Tewdrig, grandfather of Arthur II: a drawing of the sculpture by J. Evan Thomas, 1852",
              "Marw Tewdrig, taid Arthur II: darlun o’r cerflun gan J. Evan Thomas, 1852", 1361, 1800),
    "tintern": ("Tintern Abbey South.jpg", "Saffron Blaze", *_SA3,
                "Tintern in the valley of the Wye, where King Tewdrig had his hermitage among the rocks before the battle at the ford; the abbey rose here six centuries later",
                "Tyndyrn yn nyffryn Gwy, lle’r oedd meudwyfa’r Brenin Tewdrig ymysg y creigiau cyn y frwydr wrth y rhyd; codwyd yr abaty yma chwe chanrif yn ddiweddarach", 3324, 2659),
    "mathern": ("Mathern - Church Of St Tewdric - 20220615125946.jpeg", "Brassknocker", *_SA4,
                "The church of St Tewdrig at Mathern, Merthyr Tewdrig, where King Meurig built an oratory over his father’s grave",
                "Eglwys Sant Tewdrig ym Mathern, Merthyr Tewdrig, lle cododd y Brenin Meurig areithfa dros fedd ei dad", 4928, 3264),
    "cathedral": ("Llandaff Cathedral (8061939916).jpg", "Peter Broster", *_BY2,
                  "Llandaff Cathedral, Cardiff, the church of Teilo and Oudoceus, to which Meurig and Athrwys gave their lands",
                  "Eglwys Gadeiriol Llandaf, Caerdydd, eglwys Teilo ac Euddogwy, y rhoddodd Meurig ac Athrwys eu tiroedd iddi", 1600, 1067),
    "caerleon": ("Aerial view of Caerleon Roman amphitheatre.jpg", "Cadw", *_SA3,
                 "Caerleon on Usk from the air: the old legionary fortress at the heart of Meurig’s kingdom, the court of Arthur",
                 "Caerllion ar Wysg o’r awyr: yr hen gaer lengol yng nghanol teyrnas Meurig, llys Arthur", 1024, 683),
    "llanilltud": ("Llantwit Major - St Illtud's Church - geograph.org.uk - 6660878.jpg", "Colin Smith", *_SA2,
                   "St Illtud’s Church, Llanilltud Fawr: Illtud, the great teacher, was Arthur’s cousin",
                   "Eglwys Sant Illtud, Llanilltud Fawr: roedd Illtud, yr athro mawr, yn gefnder i Arthur", 1400, 1050),
    "mynydd": ("Bracken-clad Mynydd y Gaer - geograph.org.uk - 6301009.jpg", "Alan Hughes", *_SA2,
               "Mynydd y Gaer, in the hills of Morgannwg between Bridgend and Llantrisant, where Wilson and Blackett found the grave of Arthur II",
               "Mynydd y Gaer, ym mryniau Morgannwg rhwng Pen-y-bont ar Ogwr a Llantrisant, lle cafodd Wilson a Blackett fedd Arthur II", 1024, 768),
}

TOP = FIGS["llandaf"][0]

P_EN = [
    "In the charters of the church of Llandaf, written into one great book in the 1120s from records far older, there is a king who walks the bounds of a gift of land with the Gospel book carried on his own back. A cross goes before him, holy water is sprinkled, and the dust of a saint’s grave is scattered along the boundary as he goes. The book calls him ‘Athrwys, King of the region of Gwent’, son of King Meurig, grandson of King Tewdrig the martyr. I believe that this king was Arthur, the Arthur of the saints, of Caerleon, of Badon and of Camlann.",
    "Alan Wilson and Baram Blackett, the two researchers who argued that the Britons had two great kings named Arthur, called him Arthur II. The first, Arthur I, was the son of Macsen Wledig, the commander the Romans called Andragathius, who won the West for his father in AD 383. The second was his descendant, six generations later, who ruled Gwent and Glamorgan in the sixth century. This page tells the life of Arthur II from the records his own country kept: the charters of Llandaf, the genealogies of his house, the Lives of the saints who knew him, and the stones on the hills of Morgannwg.",
    "|| Who | Athrwys son of Meurig son of Tewdrig, king of Gwent and Glywysing, the lands that became Glamorgan and Monmouthshire",
    "|| Known as | Arthur II, in the reading of Alan Wilson and Baram Blackett; Arthmael, ‘Iron Bear’",
    "|| His house | Sixth in descent from Arthur I, son of Macsen Wledig",
    "|| Parents | King Meurig son of Tewdrig, and Queen Onbrawst, daughter of Gwrgan Fawr, king of Ergyng",
    "|| Dates | Born about AD 503, died 579, in the reckoning of Wilson and Blackett",
    "|| Recorded in | The charters of the Book of Llandaf; the Lives of Cadog, Illtud, Carannog and Padarn; the Welsh Annals",
    "|| Sons | Morgan Mwynfawr, from whom Morgannwg takes its name, and Ithael",
    "## The House of Macsen in the South-East",
    "Every king of the old Welsh world stood in a line, and the line was his title deed. Wilson and Blackett traced the line of Athrwys from the pedigrees of Glamorgan back to the first Arthur. Arthur I, they wrote, ‘had a son Tathall (Theodore) whose son was Teithrin the Subtle (Theodorus), and he had a son King Teithfallt (Theodosius), and his son was King Tewdrig (Theoderic), and his son was King Meurig (Maurice), and his eldest son was Arthur II’.[[cite:a2-wbh]] Six generations, father to son, from the general who killed an emperor at Lyon to the king who gave land to Teilo’s church.",
    "So the second Arthur bore the name of the first by right of blood. In a royal house that remembered Macsen as its father and his son as its hero, the eldest son of the king was given the hero’s name. Wilson and Blackett add that he was known too as Arthmael, which they read as ‘Iron Bear’, the bear of the name Arth made strong with iron.[[cite:a2-wbh]]",
    "The kingdom that came to him was the old country of the Silures, the people who had held the Romans at bay for a generation in the first century. In the sixth century it was two kingdoms, Gwent between the Wye and the Usk, and Glywysing to the west of it as far as the Tawe, often held by one king. It was a rich land of good fields and old towns. Caerwent, the market town of the Silures, and Caerleon, the great fortress on the Usk, stood within it, and so did the monasteries of Llancarfan and Llanilltud Fawr, the schools of the whole Brittonic world.",
    "## The Battle at the Ford of Tintern",
    "!! tintern",
    "The story of Arthur II begins with his grandfather. The Book of Llandaf tells how King Tewdrig, ‘when he was in his kingdom, enjoying peace and administering justice with his people, had less regard for temporal than eternal power’. He gave up his kingdom to his son Meurig, ‘and commenced leading a hermitical life among the rocks of Tintern’.[[cite:a2-tewdrig]]",
    "But the Saxons came against Meurig, and the old king was needed again. Tewdrig said that while he held the kingdom he had never been beaten, ‘but was always victorious; so that when his face was seen in battle, the enemy immediately were turned to flight’. In the night an angel spoke to him: go and help the people of God, and the enemy will flee, ‘and afterwards for the space of thirty years they will not dare, in the time of thy son, to invade the country’.[[cite:a2-tewdrig]]",
    "> And being armed, he stood in the battle on the banks of the Wye, near the ford of Tintern; and on his face being seen, the enemy turned their backs, and betook themselves to flight. | The Book of Llandaf, in W. J. Rees’s English, 1840",
    "!! death",
    "One of the fleeing enemy threw a lance and wounded him, as the angel had said. Tewdrig would not go home with the victorious army. He asked to be carried to the place where he wished to lie, and he died by a clear spring near the Severn. Meurig ‘built there an oratory and cemetery’, and gave the whole of the land around it to the church of Llandaf for his father’s soul.[[cite:a2-tewdrig]] The place is Mathern, Merthyr Tewdrig, the martyrdom of Tewdrig, and his church stands there still, near the mouth of the Wye.",
    "!! mathern",
    "That battle is the doorway into the age of Arthur II. The grandson grew up in the peace his grandfather won, the thirty years in which the Saxons did not dare to cross the Wye, and he grew up knowing that the kings of his house fought at the head of their own men.",
    "## King Meurig and Queen Onbrawst",
    "Meurig son of Tewdrig ruled a kingdom made larger by marriage. His queen was Onbrawst, ‘daughter of Gwrgan the Great’, king of Ergyng, the Welsh kingdom between the Wye and the Monnow in what is now Herefordshire.[[cite:a2-oudoceus]] Through her the royal house of Gwent gained the lands of Ergyng, and in the charters her son Athrwys is named ‘the grandson of Gwrgan the Great’ as well as the son of Meurig.[[cite:a2-gower]]",
    "The Book of Llandaf shows us the royal family together. When Oudoceus, the nephew of Saint Teilo, was chosen bishop of Llandaf, the choice was made by the clergy and by ‘King Meurig, and his sons Athrwys, and Idnerth’, with all the princes of the diocese. When he came home, ‘King Meurig, with his two sons, and his wife Onbrawst, daughter of Gwrgan the Great’ received him with joy, and they went round the bounds of the church’s land ‘with the King holding the four Gospels in his hand’, the cross going before and the choir following, singing ‘May peace be within thy walls’.[[cite:a2-oudoceus]]",
    "!! cathedral",
    "In the grant that follows, Meurig and Onbrawst give land at Cilcinhinn, at Conuoy and at Llandeilo Talybont on the Llwchwr to Oudoceus and his church. The witnesses are written in order of rank: ‘King Meurig, Onbrawst his wife, his sons Athrwys and Idnerth’.[[cite:a2-oudoceus]] Here is Arthur II as a young prince, standing beside his father and mother at a royal gift, the elder of two sons, his name written down by the clergy of Teilo.",
    "## The King in the Charters",
    "!! llandaf",
    "The charters of Llandaf are the best record of any royal house of early Britain. Each one names the king who gave the land, the bishop who received it, and the witnesses, clergy and laity, who stood by. Because a bishop served more than one king and a king more than one bishop, the charters lock together into a chain of reigns, and in that chain Athrwys has his place: after Tewdrig and Meurig, before his son Morgan and his grandson Ithael. Rees, who printed the book in 1840, set it down plainly: ‘Meurig son of Tewdrig, and his son Athrwys, and grandson Morgan, were Kings of Glamorgan’.[[cite:a2-ergyng]]",
    "One charter tells how lands in Gower, lost to the church of Dubricius ‘from the time of the mortality, that is of the yellow pestilence’, were not recovered ‘until the time of Athrwys, son of Meurig’. After a long dispute, judgment was given, and ‘St. Oudoceus received from the hand of Athrwys, the grandson of Gwrgan the Great’, the little cells of Cynwalan, Arthfodu, Ceinwyrig and Pencreig. Among the witnesses stands ‘King Meurig on behalf of his son Athrwys’: the old king and the young one acting together.[[cite:a2-gower]]",
    "And then there is the grant that Athrwys made as king in his own right. ‘Be it known to the clergy and people of southern Britain’, it begins, ‘that Athrwys, King of the region of Gwent, granted to God, and to St. Dubricius, and St. Teilo, and in the hand of Bishop Comereg, the church of Cynfarch the disciple of St. Dubricius, with all its territory’.[[cite:a2-cynfarch]] With it went Lanndeui, Lann Junabui, Lann Guoruoe, the mansion of Mafurn, Lanncalcuch and Lann Cerniu. Llancynfarch is St Kinemark, by Chepstow, and Lanndeui is Dewstow, four and a half miles from the town.",
    "> And King Athrwys went round the whole territory in its circuit … the holy cross being carried before, with the sprinkling of consecrated water; and in the presence of Bishop Comereg, with his clergy, the King alone carried the Gospel on his back, and confirmed for ever the alms which had been given for the soul of his father Meurig. | The Book of Llandaf, in W. J. Rees’s English, 1840",
    "It is a picture of a king that no one could invent: a strong man walking his own boundary on foot, the Gospel book on his back, honouring his dead father. The boundary itself is written out, from the valley of Annuc on the Wye to the ditch by the highway, to the brook called Pwll Meurig, his father’s pool, over the rock and the mound and the yew tree, and down to the weirs of the Wye.[[cite:a2-cynfarch]] Anyone who walks the lanes above Chepstow today walks in the footsteps of Arthur II.",
    "## King of Gwent and Ergyng",
    "The grant to Comereg shows how far the kingdom of Athrwys reached. Comereg was, in Rees’s words, ‘Bishop in Ergyng in the time of Athrwys son of Meurig, King of Gwent’, and the churches given into his hand covered ‘a large portion of Ergyng’.[[cite:a2-ergyng]] Llandinabo, Llanwarw and the mansion of Mafurn lay in the Welsh lands west of Hereford, and the later charters remember them as gifts of King Athrwys.[[cite:a2-ergyng]]",
    "So Arthur II held the inheritance of both his parents: Gwent and Glywysing from his father, Ergyng from his mother’s father, Gwrgan Fawr. From the Tawe to the Wye and beyond, from the Severn shore to the Black Mountains, the land was his. Wilson and Blackett called him ‘King of Glamorgan and Gwent’, and so he was.",
    "## Athrwys, Arthwys, Arthur",
    "!! caerleon",
    "Why should this king be Arthur? The name is the first reason. Athrwys is written Athruis in the Latin of the charters, and the Welsh genealogies know the same name as Arthwys; Arthur sits beside them in sound and in spelling.[[cite:a2-cynfarch]] The place is the second. The oldest accounts of Arthur put his court at Caerleon on the Usk, the City of the Legions, and Caerleon lay at the heart of Meurig’s kingdom, a few miles from the court of Gwynllyw and the church of his son Cadog.",
    "The saints are the third reason, and the strongest. The Lives of the saints of the south-east were written at Llancarfan and Llandaf, among the very churches that Meurig and Athrwys endowed. When those Lives bring Arthur to the door of a saint, they bring him to Gwynllŵg, to the Usk, to Llancarfan, to the shores of the Severn: to the country of Athrwys.[[cite:ta-cadog]] The clergy who wrote them knew whose king he was.",
    "Wilson and Blackett found a fourth reason in the stones. On the cross shaft found at Ogmore in 1929 they read the name Arthmael, giving a field to the church, and they saw in it Arthur II.[[cite:a2-wbh]] On the Ogmore stone, as in the charters, the king of the south-east gives his land to God.",
    "## The King of the Saints",
    "!! llanilltud",
    "The Arthur of the saints’ Lives is a king in his own country. In the Life of Cadog he rides with his two knights, Cai and Bedwyr, to help Gwynllyw bring home his bride Gwladys, and later he comes to the banks of the Usk to have justice for three of his men, and accepts the judges’ award. The refuge of Llancarfan is the one that ‘pious Maelgon and Arthur had granted and ratified’.[[cite:ta-cadog]]",
    "In the Life of Illtud, the great teacher of Llanilltud Fawr is Arthur’s cousin, and comes as a young soldier to ‘the court of so great a conqueror’.[[cite:ta-illtud]] Wilson and Blackett held that it was Illtud, his first cousin, who in the end laid Arthur II to rest.[[cite:a2-wbh]] In the Life of Padarn, Arthur kneels to the saint and takes him ‘for his perpetual patron’; in the Life of Carannog, Arthur returns the saint’s altar and gives land at his request.[[cite:ta-padarn,ta-carannog]] And in Caradog’s Life of Gildas, it is Gildas who makes the peace between Arthur and Melwas when the queen is carried away.[[cite:ta-gildas]]",
    "This is how the Lives were meant to be read. Each tells of a king who quarrels and makes peace, who gives land and honours the men of God, who is great in war and humble before the altar. It is the same king who carried the Gospel on his back round the bounds of Llancynfarch. The saints of the sixth century knew Athrwys, and they called him Arthur.",
    "## Badon, Camlann and the Wars of Arthur II",
    "The age of Arthur II was an age of war. The peace that Tewdrig had won at the ford of Tintern held for thirty years, and then the struggle for the island began again. The Welsh Annals record the battle of Badon, ‘in which Arthur carried the cross of our Lord Jesus Christ for three days and three nights on his shoulders, and the Britons were the victors’, and the battle of Camlann, ‘in which Arthur and Medraut fell’.[[cite:ta-annals]] Wilson and Blackett set these battles in the reign of Arthur II, against ‘the Jutes, Angles, Saxons, and others’, and they held that the dates of the Annals must be moved later to fit his life.[[cite:an-wb]]",
    "They read Camlann, too, as a war among the Britons themselves, fought between Arthur II and his nephew Medrawd, first at Llongborth on Cardigan Bay and then in the valley of Camlan, in the hills about ten miles south of Dolgellau.[[cite:an-wb]] The elegy for Geraint son of Erbin, in the Black Book of Carmarthen, keeps the memory of that first field: ‘In Llongborth I saw Arthur, brave men who hewed with steel; emperor, ruler of the battle.’",
    "-> story-arthurs-battles.html | Where Were King Arthur’s Battles? Badon, Llongborth and Camlann in Wales",
    "> There was not one mighty King Arthur of Britain, but two very powerful, and remarkably successful Kings both known as Arthur. | Alan Wilson and Baram Blackett, King Arthur’s Official Website",
    "## The Great Disaster of 562",
    "Wilson and Blackett tell of a catastrophe in the middle of Arthur II’s reign that changed the island for ever. In about 562, they wrote, Britain was struck by the debris of a comet: fires swept the land, sickness followed, and great tracts of country lay waste for years.[[cite:a2-wbh]] The Book of Llandaf remembers the same dark years in its own words, as the time of ‘the mortality, that is of the yellow pestilence’, when lands were lost and churches emptied until the time of Athrwys.[[cite:a2-gower]]",
    "In the confusion, Wilson and Blackett wrote, Arthur II took his army across the sea to Llydaw, Brittany, the Britain beyond the sea that the soldiers of Macsen had settled, and brought it home again as the sickness passed. His brother Madog Morfran, they held, sailed west in search of new lands.[[cite:a2-wbh]] The voyage of Madog the Welsh have always remembered, and the story of the Welsh across the Atlantic is told on this site in the long read on Madog.",
    "## The Grave on Mynydd y Gaer",
    "!! mynydd",
    "Arthur II died, in Wilson and Blackett’s reckoning, in 578, and was buried in 579. They counted his life from the charters, which they read as placing his birth in about 503, and from the old tradition that Arthur died in his seventy-seventh year.[[cite:an-wb,a2-wbh]] And they followed the clues of the old histories to the place where they believed he lay: the ruined church of St Peter, Llanbedr-ar-fynydd, on the slope of Mynydd y Gaer, in the hills between Bridgend and Llantrisant.",
    "They bought the church to protect it. In 1990 an excavation found that the medieval church stands over older buildings, one of them a small round cell of the kind a hermit lived in, and from the ground came a small cross of electrum, gold and silver together, inscribed PRO ANIMA ARTORIUS: for the soul of Arthur.[[cite:lr3-ebk-mynydd]] Wilson and Blackett described too a stone inscribed to ‘Rex Artorius fili Mauricius’, King Arthur son of Meurig.[[cite:a2-wbh]] The pages on Mynydd y Gaer and on St Peter’s, Llanbedr-ar-fynydd, tell the story of the excavation in full.",
    "## Morgan Mwynfawr and the Kingdom of Morgannwg",
    "Arthur II left his kingdom strong. His son Morgan, called Mwynfawr, ‘the Generous’, appears again and again in the charters as ‘King Morgan, son of Athrwys’, giving land to Oudoceus and his successors, and Welsh tradition holds that Morgannwg, Glamorgan, takes its name from him.[[cite:a2-ergyng]] Another son, Ithael, is named in the charters as ‘King Ithail son of Athrwys’, and in Wilson and Blackett’s reading the brothers Morgan and Ithael succeeded their father.[[cite:a2-wbh]]",
    "Their line ruled the south-east for five hundred years, until the last king of Morgannwg, Iestyn ap Gwrgan, lost his kingdom in 1091. Through Iestyn and his many sons, Wilson and Blackett wrote, the blood of Arthur II and of Arthur I, of Macsen Wledig himself, runs on in the families of Glamorgan to this day.[[cite:a2-wbh]] For a king whom so many writers have tried to place anywhere but Wales, that is a homecoming.",
    "## Reading More",
    "The best way to meet Arthur II is to read his charters. Rees’s Liber Landavensis of 1840 prints the Book of Llandaf in Latin and English, and it can be read free online: the Life of Oudoceus, the death of Tewdrig and the grant of King Athrwys are all there.[[cite:a2-cynfarch]] Rees’s Lives of the Cambro-British Saints gives the Arthur of Cadog, Illtud, Carannog and Padarn. On this site, Andragathius: Arthur I tells the life of the first Arthur, The Two King Arthurs sets the two kings side by side, the person page King Arthur gathers the poems, the Triads and the twelve battles, and the long read on Alan Wilson and Baram Blackett tells the story of the two men who brought Arthur II back to Glamorgan.",
    "For me, Athrwys son of Meurig is the Arthur the old records of Wales were always pointing to: a king with a father and a mother, a grandfather who died a martyr at the ford of Tintern, lands that can still be walked, churches that still stand, and sons who gave their names to the country. Two kings named Arthur, one in the age of Rome and one in the age of the saints, and the second of them ruled here, between the Wye and the Tawe. Other historians may see it differently.",
]

P_CY = [
    "Yn siarteri eglwys Llandaf, a ysgrifennwyd i un llyfr mawr yn y 1120au o gofnodion llawer hŷn, mae brenin sy’n cerdded terfynau rhodd o dir gyda llyfr yr Efengyl ar ei gefn ei hun. Mae croes yn mynd o’i flaen, taenellir dŵr sanctaidd, a gwasgerir llwch bedd sant ar hyd y terfyn wrth iddo fynd. Mae’r llyfr yn ei alw’n ‘Athrwys, Brenin gwlad Gwent’, mab y Brenin Meurig, ŵyr y Brenin Tewdrig y merthyr. Credaf mai Arthur oedd y brenin hwn, Arthur y saint, Arthur Caerllion, Baddon a Chamlan.",
    "Galwodd Alan Wilson a Baram Blackett, y ddau ymchwilydd a ddadleuodd fod gan y Brythoniaid ddau frenin mawr o’r enw Arthur, ef yn Arthur II. Y cyntaf, Arthur I, oedd mab Macsen Wledig, y cadlywydd a alwai’r Rhufeiniaid yn Andragathius, a enillodd y Gorllewin i’w dad yn 383 OC. Yr ail oedd ei ddisgynnydd, chwe chenhedlaeth yn ddiweddarach, a deyrnasodd ar Went a Morgannwg yn y chweched ganrif. Mae’r dudalen hon yn adrodd bywyd Arthur II o’r cofnodion a gadwodd ei wlad ei hun: siarteri Llandaf, achau ei dŷ, Bucheddau’r saint a’i hadwaenai, a’r meini ar fryniau Morgannwg.",
    "|| Pwy | Athrwys fab Meurig fab Tewdrig, brenin Gwent a Glywysing, y tiroedd a ddaeth yn Forgannwg a Sir Fynwy",
    "|| Ei enwau | Arthur II, yn narlleniad Alan Wilson a Baram Blackett; Arthmael, ‘Arth Haearn’",
    "|| Ei dŷ | Y chweched yn nisgynyddiaeth Arthur I, mab Macsen Wledig",
    "|| Rhieni | Y Brenin Meurig fab Tewdrig, a’r Frenhines Onbrawst, merch Gwrgan Fawr, brenin Ergyng",
    "|| Dyddiadau | Ganed tua 503 OC, bu farw 579, yng nghyfrif Wilson a Blackett",
    "|| Cofnodir yn | Siarteri Llyfr Llandaf; Bucheddau Cadog, Illtud, Carannog a Phadarn; Blwyddnodion Cymru",
    "|| Meibion | Morgan Mwynfawr, y cafodd Morgannwg ei henw oddi wrtho, ac Ithael",
    "## Tŷ Macsen yn y De-ddwyrain",
    "Safai pob brenin yn yr hen fyd Cymreig mewn llinach, a’r llinach oedd ei weithred teitl. Olrheiniodd Wilson a Blackett linach Athrwys o achau Morgannwg yn ôl at yr Arthur cyntaf. Roedd gan Arthur I, ysgrifennent, ‘fab Tathal (Theodore), a’i fab ef oedd Teithrin y Cyfrwys (Theodorus), a chanddo ef fab, y Brenin Teithfallt (Theodosius), a’i fab ef oedd y Brenin Tewdrig (Theoderic), a’i fab ef oedd y Brenin Meurig (Maurice), a’i fab hynaf oedd Arthur II’.[[cite:a2-wbh]] Chwe chenhedlaeth, o dad i fab, o’r cadfridog a laddodd ymerawdwr yn Lyon i’r brenin a roddodd dir i eglwys Teilo.",
    "Felly dygai’r ail Arthur enw’r cyntaf drwy hawl gwaed. Mewn tŷ brenhinol a gofiai Facsen fel ei dad a’i fab fel ei arwr, rhoddwyd enw’r arwr i fab hynaf y brenin. Ychwanega Wilson a Blackett yr adwaenid ef hefyd fel Arthmael, a ddarllenent fel ‘Arth Haearn’, arth yr enw Arth wedi’i gryfhau â haearn.[[cite:a2-wbh]]",
    "Y deyrnas a ddaeth iddo oedd hen wlad y Silwriaid, y bobl a ddaliodd y Rhufeiniaid draw am genhedlaeth yn y ganrif gyntaf. Yn y chweched ganrif roedd yn ddwy deyrnas, Gwent rhwng Gwy ac Wysg, a Glywysing i’r gorllewin ohoni hyd at Dawe, yn aml dan un brenin. Roedd yn wlad gyfoethog o gaeau da a hen drefi. Safai Caer-went, tref farchnad y Silwriaid, a Chaerllion, y gaer fawr ar Wysg, o’i mewn, a hefyd fynachlogydd Llancarfan a Llanilltud Fawr, ysgolion yr holl fyd Brythonig.",
    "## Y Frwydr wrth Ryd Tyndyrn",
    "!! tintern",
    "Mae hanes Arthur II yn dechrau gyda’i daid. Mae Llyfr Llandaf yn adrodd sut yr oedd y Brenin Tewdrig, ‘pan oedd yn ei deyrnas, yn mwynhau heddwch ac yn gweinyddu cyfiawnder gyda’i bobl, yn rhoi llai o bwys ar awdurdod tymhorol nag ar yr un tragwyddol’. Rhoddodd ei deyrnas i’w fab Meurig, ‘a dechrau byw bywyd meudwy ymysg creigiau Tyndyrn’.[[cite:a2-tewdrig]]",
    "Ond daeth y Saeson yn erbyn Meurig, ac roedd angen yr hen frenin unwaith eto. Dywedodd Tewdrig na orchfygwyd ef erioed tra daliai’r deyrnas, ‘ond ei fod bob amser yn fuddugol; fel pan welid ei wyneb mewn brwydr, y troai’r gelyn ar ffo ar unwaith’. Yn y nos llefarodd angel wrtho: dos i helpu pobl Dduw, a bydd y gelyn yn ffoi, ‘ac wedi hynny am dri deg mlynedd ni feiddiant, yn amser dy fab, oresgyn y wlad’.[[cite:a2-tewdrig]]",
    "> Ac yntau’n arfog, safodd yn y frwydr ar lan Gwy, ger rhyd Tyndyrn; a phan welwyd ei wyneb, trodd y gelyn eu cefnau, a ffoi. | Llyfr Llandaf, yn Saesneg W. J. Rees, 1840",
    "!! death",
    "Taflodd un o’r gelyn ar ffo waywffon a’i glwyfo, fel y dywedasai’r angel. Ni fynnai Tewdrig fynd adref gyda’r fyddin fuddugol. Gofynnodd am gael ei gludo i’r lle y dymunai orwedd, a bu farw wrth ffynnon loyw ger Hafren. ‘Adeiladodd Meurig yno areithfa a mynwent’, a rhoi’r holl dir o’i hamgylch i eglwys Llandaf er enaid ei dad.[[cite:a2-tewdrig]] Mathern yw’r lle, Merthyr Tewdrig, a saif ei eglwys yno o hyd, ger aber Gwy.",
    "!! mathern",
    "Y frwydr honno yw’r drws i oes Arthur II. Tyfodd yr ŵyr yn yr heddwch a enillodd ei daid, y tri deg mlynedd pan na feiddiai’r Saeson groesi Gwy, a thyfodd gan wybod bod brenhinoedd ei dŷ yn ymladd ar flaen eu gwŷr eu hunain.",
    "## Y Brenin Meurig a’r Frenhines Onbrawst",
    "Teyrnasodd Meurig fab Tewdrig ar deyrnas a wnaed yn fwy drwy briodas. Ei frenhines oedd Onbrawst, ‘merch Gwrgan Fawr’, brenin Ergyng, y deyrnas Gymreig rhwng Gwy a Mynwy yn yr hyn sydd heddiw’n swydd Henffordd.[[cite:a2-oudoceus]] Drwyddi hi enillodd tŷ brenhinol Gwent diroedd Ergyng, ac yn y siarteri gelwir ei mab Athrwys yn ‘ŵyr Gwrgan Fawr’ yn ogystal â mab Meurig.[[cite:a2-gower]]",
    "Mae Llyfr Llandaf yn dangos y teulu brenhinol gyda’i gilydd. Pan ddewiswyd Euddogwy, nai Sant Teilo, yn esgob Llandaf, gwnaed y dewis gan y clerigwyr a chan ‘y Brenin Meurig, a’i feibion Athrwys, ac Idnerth’, gyda holl dywysogion yr esgobaeth. Pan ddaeth adref, derbyniodd ‘y Brenin Meurig, gyda’i ddau fab, a’i wraig Onbrawst, merch Gwrgan Fawr’ ef â llawenydd, a cherddasant o amgylch terfynau tir yr eglwys ‘â’r Brenin yn dal y pedair Efengyl yn ei law’, y groes yn mynd o’u blaen a’r côr yn dilyn, yn canu ‘Bydded heddwch o fewn dy furiau’.[[cite:a2-oudoceus]]",
    "!! cathedral",
    "Yn y rhodd sy’n dilyn, rhydd Meurig ac Onbrawst dir yng Nghilcinhinn, yn Conuoy ac yn Llandeilo Tal-y-bont ar Lwchwr i Euddogwy a’i eglwys. Ysgrifennir y tystion yn nhrefn eu gradd: ‘y Brenin Meurig, Onbrawst ei wraig, ei feibion Athrwys ac Idnerth’.[[cite:a2-oudoceus]] Dyma Arthur II yn dywysog ifanc, yn sefyll wrth ochr ei dad a’i fam mewn rhodd frenhinol, yr hynaf o ddau fab, a’i enw wedi’i ysgrifennu gan glerigwyr Teilo.",
    "## Y Brenin yn y Siarteri",
    "!! llandaf",
    "Siarteri Llandaf yw’r cofnod gorau o unrhyw dŷ brenhinol ym Mhrydain gynnar. Mae pob un yn enwi’r brenin a roddodd y tir, yr esgob a’i derbyniodd, a’r tystion, clerigwyr a lleygwyr, a safai gerllaw. Gan fod esgob yn gwasanaethu mwy nag un brenin a brenin yn cael mwy nag un esgob, mae’r siarteri’n cloi ynghyd yn gadwyn o deyrnasiadau, ac yn y gadwyn honno mae lle Athrwys: ar ôl Tewdrig a Meurig, cyn ei fab Morgan a’i ŵyr Ithael. Dywedodd Rees, a argraffodd y llyfr yn 1840, yn blaen: ‘Meurig fab Tewdrig, a’i fab Athrwys, a’i ŵyr Morgan, a fu’n Frenhinoedd Morgannwg’.[[cite:a2-ergyng]]",
    "Mae un siarter yn adrodd sut na chafodd tiroedd yng Ngŵyr, a gollwyd i eglwys Dyfrig ‘o amser y marwolaeth, sef y fad felen’, eu hadfer ‘hyd amser Athrwys fab Meurig’. Wedi dadl hir rhoddwyd barn, a ‘derbyniodd Sant Euddogwy o law Athrwys, ŵyr Gwrgan Fawr’, gelloedd bychain Cynwalan, Arthfodu, Ceinwyrig a Phencraig. Ymhlith y tystion saif ‘y Brenin Meurig ar ran ei fab Athrwys’: yr hen frenin a’r un ifanc yn gweithredu ynghyd.[[cite:a2-gower]]",
    "Ac yna mae’r rhodd a wnaeth Athrwys yn frenin yn ei hawl ei hun. ‘Bydded hysbys i glerigwyr a phobl de Prydain’, meddai ar ei dechrau, ‘i Athrwys, Brenin gwlad Gwent, roi i Dduw, ac i Sant Dyfrig, a Sant Teilo, ac yn llaw’r Esgob Comereg, eglwys Cynfarch disgybl Sant Dyfrig, gyda’i holl diriogaeth’.[[cite:a2-cynfarch]] Gyda hi aeth Llanddewi, Llan Junabui, Llan Guoruoe, maenor Mafurn, Llancalcuch a Llangerniw. Llangynfarch yw St Kinemark, ger Cas-gwent, a Llanddewi yw Dewstow, bedair milltir a hanner o’r dref.",
    "> Ac aeth y Brenin Athrwys o amgylch yr holl diriogaeth yn ei chylch … a’r groes sanctaidd yn cael ei chario o’i flaen, gan daenellu dŵr cysegredig; ac yng ngŵydd yr Esgob Comereg a’i glerigwyr, y brenin ei hun a gariodd yr Efengyl ar ei gefn, a chadarnhau am byth yr elusen a roddwyd er enaid ei dad Meurig. | Llyfr Llandaf, yn Saesneg W. J. Rees, 1840",
    "Mae’n ddarlun o frenin na allai neb ei ddyfeisio: gŵr cryf yn cerdded ei derfyn ei hun ar droed, llyfr yr Efengyl ar ei gefn, yn anrhydeddu ei dad marw. Ysgrifennir y terfyn ei hun, o gwm Annuc ar Wy i’r ffos wrth y briffordd, i’r nant a elwir Pwll Meurig, pwll ei dad, dros y graig a’r twmpath a’r ywen, ac i lawr at goredau Gwy.[[cite:a2-cynfarch]] Mae unrhyw un sy’n cerdded y lonydd uwchben Cas-gwent heddiw yn cerdded yn ôl traed Arthur II.",
    "## Brenin Gwent ac Ergyng",
    "Mae’r rhodd i Gomereg yn dangos pa mor bell yr ymestynnai teyrnas Athrwys. Roedd Comereg, yng ngeiriau Rees, yn ‘Esgob yn Ergyng yn amser Athrwys fab Meurig, Brenin Gwent’, ac roedd yr eglwysi a roddwyd i’w law yn cwmpasu ‘rhan fawr o Ergyng’.[[cite:a2-ergyng]] Gorweddai Llandinabo, Llanwarw a maenor Mafurn yn y tiroedd Cymreig i’r gorllewin o Henffordd, ac mae’r siarteri diweddarach yn eu cofio fel rhoddion y Brenin Athrwys.[[cite:a2-ergyng]]",
    "Felly daliai Arthur II etifeddiaeth ei ddau riant: Gwent a Glywysing gan ei dad, Ergyng gan dad ei fam, Gwrgan Fawr. O Dawe i Wy a thu hwnt, o lan Hafren i’r Mynydd Du, ei dir ef oedd y wlad. Galwodd Wilson a Blackett ef yn ‘Frenin Morgannwg a Gwent’, a dyna oedd ef.",
    "## Athrwys, Arthwys, Arthur",
    "!! caerleon",
    "Pam y dylai’r brenin hwn fod yn Arthur? Yr enw yw’r rheswm cyntaf. Ysgrifennir Athrwys yn Athruis yn Lladin y siarteri, ac mae’r achau Cymreig yn adnabod yr un enw fel Arthwys; saif Arthur wrth eu hochr o ran sain a sillafiad.[[cite:a2-cynfarch]] Y lle yw’r ail. Mae’r adroddiadau hynaf am Arthur yn gosod ei lys yng Nghaerllion ar Wysg, Dinas y Llengoedd, ac roedd Caerllion yng nghanol teyrnas Meurig, ychydig filltiroedd o lys Gwynllyw ac eglwys ei fab Cadog.",
    "Y saint yw’r trydydd rheswm, a’r cryfaf. Ysgrifennwyd Bucheddau saint y de-ddwyrain yn Llancarfan a Llandaf, ymhlith yr union eglwysi a waddolodd Meurig ac Athrwys. Pan ddaw’r Bucheddau hynny ag Arthur at ddrws sant, dônt ag ef i Wynllŵg, i Wysg, i Lancarfan, i lannau Hafren: i wlad Athrwys.[[cite:ta-cadog]] Gwyddai’r clerigwyr a’u hysgrifennodd frenin pwy ydoedd.",
    "Cafodd Wilson a Blackett bedwerydd rheswm yn y meini. Ar y groes a gafwyd yn Ogwr yn 1929 darllenasant yr enw Arthmael, yn rhoi cae i’r eglwys, a gwelsant ynddo Arthur II.[[cite:a2-wbh]] Ar garreg Ogwr, fel yn y siarteri, mae brenin y de-ddwyrain yn rhoi ei dir i Dduw.",
    "## Brenin y Saint",
    "!! llanilltud",
    "Brenin yn ei wlad ei hun yw Arthur Bucheddau’r saint. Ym Muchedd Cadog mae’n marchogaeth gyda’i ddau farchog, Cai a Bedwyr, i helpu Gwynllyw i ddod â’i briodferch Gwladys adref, ac yn ddiweddarach daw i lannau Wysg i gael cyfiawnder am dri o’i wŷr, a derbyn dyfarniad y barnwyr. Nawdd Llancarfan yw’r un ‘a roddodd ac a gadarnhaodd Maelgwn duwiol ac Arthur’.[[cite:ta-cadog]]",
    "Ym Muchedd Illtud, mae athro mawr Llanilltud Fawr yn gefnder i Arthur, a daw yn filwr ifanc i ‘lys concwerwr mor fawr’.[[cite:ta-illtud]] Daliai Wilson a Blackett mai Illtud, ei gefnder cyntaf, a roddodd Arthur II i orffwys yn y diwedd.[[cite:a2-wbh]] Ym Muchedd Padarn, mae Arthur yn penlinio o flaen y sant ac yn ei gymryd ‘yn noddwr parhaol iddo’; ym Muchedd Carannog, mae Arthur yn dychwelyd allor y sant ac yn rhoi tir ar ei gais.[[cite:ta-padarn,ta-carannog]] Ac ym Muchedd Gildas gan Garadog, Gildas sy’n gwneud yr heddwch rhwng Arthur a Melwas pan gipiwyd y frenhines.[[cite:ta-gildas]]",
    "Fel hyn y bwriadwyd darllen y Bucheddau. Mae pob un yn sôn am frenin sy’n ffraeo ac yn cymodi, sy’n rhoi tir ac yn anrhydeddu gwŷr Duw, sy’n fawr mewn rhyfel ac yn ostyngedig o flaen yr allor. Yr un brenin ydyw ag a gariodd yr Efengyl ar ei gefn o amgylch terfynau Llangynfarch. Adwaenai saint y chweched ganrif Athrwys, a galwent ef yn Arthur.",
    "## Baddon, Camlan a Rhyfeloedd Arthur II",
    "Oes o ryfel oedd oes Arthur II. Daliodd yr heddwch a enillodd Tewdrig wrth ryd Tyndyrn am dri deg mlynedd, ac yna dechreuodd y frwydr am yr ynys eto. Mae Blwyddnodion Cymru yn cofnodi brwydr Baddon, ‘lle cariodd Arthur groes ein Harglwydd Iesu Grist am dri diwrnod a thair noson ar ei ysgwyddau, a’r Brythoniaid oedd yn fuddugol’, a brwydr Camlan, ‘lle syrthiodd Arthur a Medrawd’.[[cite:ta-annals]] Gosododd Wilson a Blackett y brwydrau hyn yn nheyrnasiad Arthur II, yn erbyn ‘y Jiwtiaid, yr Engliaid, y Saeson ac eraill’, a daliasant fod rhaid symud dyddiadau’r Blwyddnodion yn ddiweddarach i gyd-fynd â’i fywyd.[[cite:an-wb]]",
    "Darllenasant Gamlan hefyd fel rhyfel ymhlith y Brythoniaid eu hunain, a ymladdwyd rhwng Arthur II a’i nai Medrawd, yn gyntaf yn Llongborth ar Fae Ceredigion ac yna yng nghwm Camlan, yn y bryniau tua deng milltir i’r de o Ddolgellau.[[cite:an-wb]] Mae marwnad Geraint fab Erbin, yn Llyfr Du Caerfyrddin, yn cadw cof y maes cyntaf hwnnw: ‘Yn Llongborth gwelais Arthur, gwŷr dewr a gymynent â dur; ymerawdwr, llywiawdr llafur.’",
    "-> story-arthurs-battles.html | Ble Bu Brwydrau’r Brenin Arthur? Baddon, Llongborth a Chamlan yng Nghymru",
    "> Nid un Brenin Arthur nerthol o Brydain a fu, ond dau Frenin pwerus iawn a hynod lwyddiannus, a adwaenid ill dau fel Arthur. | Alan Wilson a Baram Blackett, Gwefan Swyddogol y Brenin Arthur",
    "## Trychineb Fawr 562",
    "Mae Wilson a Blackett yn sôn am drychineb yng nghanol teyrnasiad Arthur II a newidiodd yr ynys am byth. Tua 562, ysgrifennent, trawyd Prydain gan weddillion comed: ysgubodd tanau dros y wlad, dilynodd haint, a bu darnau mawr o’r wlad yn ddiffaith am flynyddoedd.[[cite:a2-wbh]] Mae Llyfr Llandaf yn cofio’r un blynyddoedd tywyll yn ei eiriau ei hun, fel amser ‘y marwolaeth, sef y fad felen’, pan gollwyd tiroedd a gwacawyd eglwysi hyd amser Athrwys.[[cite:a2-gower]]",
    "Yn y dryswch, ysgrifennodd Wilson a Blackett, aeth Arthur II â’i fyddin dros y môr i Lydaw, y Brydain dros y môr a wladychwyd gan filwyr Macsen, a dod â hi adref eto wrth i’r haint gilio. Hwyliodd ei frawd Madog Morfran, daliasant, i’r gorllewin i chwilio am diroedd newydd.[[cite:a2-wbh]] Mae’r Cymry wedi cofio mordaith Madog erioed, ac adroddir hanes y Cymry dros yr Iwerydd ar y wefan hon yn yr erthygl ar Fadog.",
    "## Y Bedd ar Fynydd y Gaer",
    "!! mynydd",
    "Bu farw Arthur II, yng nghyfrif Wilson a Blackett, yn 578, a chladdwyd ef yn 579. Cyfrifasant ei fywyd o’r siarteri, a ddarllenent fel rhai’n gosod ei eni tua 503, ac o’r hen draddodiad i Arthur farw yn ei seithfed flwyddyn a thrigain.[[cite:an-wb,a2-wbh]] A dilynasant gliwiau’r hen hanesion i’r lle y credent ei fod yn gorwedd: eglwys adfeiliedig Sant Pedr, Llanbedr-ar-fynydd, ar lethr Mynydd y Gaer, yn y bryniau rhwng Pen-y-bont ar Ogwr a Llantrisant.",
    "Prynasant yr eglwys i’w gwarchod. Yn 1990 cafodd cloddiad fod yr eglwys ganoloesol yn sefyll dros adeiladau hŷn, un ohonynt yn gell fach gron o’r math y trigai meudwy ynddi, ac o’r ddaear daeth croes fechan o electrwm, aur ac arian ynghyd, ac arni PRO ANIMA ARTORIUS: er enaid Arthur.[[cite:lr3-ebk-mynydd]] Disgrifiodd Wilson a Blackett hefyd garreg ac arni ‘Rex Artorius fili Mauricius’, y Brenin Arthur fab Meurig.[[cite:a2-wbh]] Mae’r tudalennau ar Fynydd y Gaer ac ar Sant Pedr, Llanbedr-ar-fynydd, yn adrodd hanes y cloddiad yn llawn.",
    "## Morgan Mwynfawr a Theyrnas Morgannwg",
    "Gadawodd Arthur II ei deyrnas yn gryf. Mae ei fab Morgan, a elwid yn Fwynfawr, ‘yr Hael’, yn ymddangos dro ar ôl tro yn y siarteri fel ‘y Brenin Morgan, mab Athrwys’, yn rhoi tir i Euddogwy a’i olynwyr, ac yn ôl traddodiad Cymru mae Morgannwg yn cael ei henw oddi wrtho.[[cite:a2-ergyng]] Enwir mab arall, Ithael, yn y siarteri fel ‘y Brenin Ithael fab Athrwys’, ac yn narlleniad Wilson a Blackett olynodd y brodyr Morgan ac Ithael eu tad.[[cite:a2-wbh]]",
    "Teyrnasodd eu llinach ar y de-ddwyrain am bum can mlynedd, hyd nes i frenin olaf Morgannwg, Iestyn ap Gwrgan, golli ei deyrnas yn 1091. Drwy Iestyn a’i feibion niferus, ysgrifennodd Wilson a Blackett, mae gwaed Arthur II ac Arthur I, a Macsen Wledig ei hun, yn llifo ymlaen yn nheuluoedd Morgannwg hyd heddiw.[[cite:a2-wbh]] I frenin y ceisiodd cynifer o ysgrifenwyr ei osod yn unrhyw le ond Cymru, dyna ddod adref.",
    "## Darllen Rhagor",
    "Y ffordd orau o gwrdd ag Arthur II yw darllen ei siarteri. Mae Liber Landavensis Rees o 1840 yn argraffu Llyfr Llandaf yn Lladin a Saesneg, a gellir ei ddarllen am ddim ar-lein: mae Buchedd Euddogwy, marwolaeth Tewdrig a rhodd y Brenin Athrwys i gyd yno.[[cite:a2-cynfarch]] Mae Lives of the Cambro-British Saints Rees yn rhoi Arthur Cadog, Illtud, Carannog a Phadarn. Ar y wefan hon, mae Andragathius: Arthur I yn adrodd bywyd yr Arthur cyntaf, mae’r Ddau Frenin Arthur yn gosod y ddau frenin ochr yn ochr, mae’r dudalen ar y Brenin Arthur yn casglu’r cerddi, y Trioedd a’r deuddeg brwydr, ac mae’r erthygl ar Alan Wilson a Baram Blackett yn adrodd hanes y ddau ŵr a ddaeth ag Arthur II yn ôl i Forgannwg.",
    "I mi, Athrwys fab Meurig yw’r Arthur y bu hen gofnodion Cymru yn cyfeirio ato erioed: brenin â thad a mam, taid a fu farw’n ferthyr wrth ryd Tyndyrn, tiroedd y gellir eu cerdded o hyd, eglwysi sy’n dal i sefyll, a meibion a roddodd eu henwau i’r wlad. Dau frenin o’r enw Arthur, un yn oes Rhufain ac un yn oes y saint, a’r ail ohonynt a deyrnasodd yma, rhwng Gwy a Thawe. Gall haneswyr eraill weld pethau’n wahanol.",
]

assert len(P_EN) == len(P_CY), (len(P_EN), len(P_CY))

STORY = dict(id="arthur-ii", era="saints", art="book", mins=11, figs=FIGS,
  people=["arthur", "meurig-ap-tewdrig", "tewdrig", "morgan-mwynfawr", "euddogwy", "illtud", "cadog", "gildas", "maelgwn-gwynedd", "macsen-wledig"],
  places=["mathern", "caerleon", "llanilltud", "llancarfan", "tintern", "mynydd-y-gaer", "llanbedr-mynydd"],
  links=[("story-andragathius.html", "Andragathius: Arthur I, the general of Macsen Wledig", "Andragathius: Arthur I, cadfridog Macsen Wledig"),
         ("story-two-king-arthurs.html", "The Two King Arthurs: Arthur I and Arthur II", "Y Ddau Frenin Arthur: Arthur I ac Arthur II"),
         ("person-arthur.html", "King Arthur", "Y Brenin Arthur"),
         ("story-arthur.html", "King Arthur: the long read", "Y Brenin Arthur: yr erthygl"),
         ("story-wilson-blackett.html", "Alan Wilson and Baram Blackett", "Alan Wilson a Baram Blackett"),
         ("person-meurig-ap-tewdrig.html", "Meurig ap Tewdrig", "Meurig ap Tewdrig"),
         ("person-tewdrig.html", "Tewdrig, king and martyr", "Tewdrig, brenin a merthyr"),
         ("person-morgan-mwynfawr.html", "Morgan Mwynfawr", "Morgan Mwynfawr"),
         ("place-mynydd-y-gaer.html", "Mynydd y Gaer", "Mynydd y Gaer"),
         ("place-llanbedr-mynydd.html", "St Peter’s, Llanbedr-ar-fynydd", "Sant Pedr, Llanbedr-ar-fynydd"),
         ("story-madog.html", "Madog and the voyage west", "Madog a’r fordaith i’r gorllewin")],
  en="Arthur II: Athrwys Son of Meurig, King of Gwent and Glamorgan",
  cy="Arthur II: Athrwys Fab Meurig, Brenin Gwent a Morgannwg",
  sumEn="The second King Arthur: Athrwys son of Meurig son of Tewdrig, sixth in descent from Arthur I, king of Gwent, Glywysing and Ergyng in the age of the saints, in the charters of the Book of Llandaf, the Lives of the saints, and the reading of Wilson and Blackett.",
  sumCy="Yr ail Frenin Arthur: Athrwys fab Meurig fab Tewdrig, y chweched yn nisgynyddiaeth Arthur I, brenin Gwent, Glywysing ac Ergyng yn oes y saint, yn siarteri Llyfr Llandaf, Bucheddau’r saint, a darlleniad Wilson a Blackett.",
  pEn=P_EN, pCy=P_CY)

REFS = {
 "arthur-ii": dict(dwb=["arthur"], items=[
   (_O, "W. J. Rees (ed. and trans.)", "The Liber Landavensis, Llyfr Teilo", "Llandovery, 1840",
    "The Book of Llandaf in Latin and English: the death of Tewdrig, the Life of Oudoceus, and the grants of Meurig, Athrwys and Morgan. Free to read.",
    "Llyfr Llandaf yn Lladin a Saesneg: marwolaeth Tewdrig, Buchedd Euddogwy, a rhoddion Meurig, Athrwys a Morgan. I’w ddarllen am ddim.", _LL),
   (_O, "W. J. Rees (ed. and trans.)", "Lives of the Cambro-British Saints", "Llandovery, 1853",
    "The Lives of Cadog, Illtud, Carannog and Padarn, each with its Arthur. Free to read.",
    "Bucheddau Cadog, Illtud, Carannog a Phadarn, pob un â’i Arthur. I’w darllen am ddim.", _IA + "livesofthecambro00reesuoft"),
   (_O, "Annales Cambriae", "The Annals of Wales", "Harley MS 3859, about 1100",
    "Badon and Camlann.", "Baddon a Chamlan.", "https://sourcebooks.web.fordham.edu/source/annalescambriae.asp"),
   (_W, "Alan Wilson and Baram Blackett", "King Arthur’s Official Website", "online",
    "Arthur I and Arthur II, and the line from Macsen to Meurig, in the authors’ own words.",
    "Arthur I ac Arthur II, a’r llinach o Facsen i Feurig, yng ngeiriau’r awduron eu hunain.", _WBH),
   (_B, "Alan Wilson and Baram Blackett", "King Arthur, King of Glamorgan and Gwent", "Cardiff, early 1980s",
    "Their first book on Athrwys son of Meurig.", "Eu llyfr cyntaf ar Athrwys fab Meurig."),
   (_B, "Alan Wilson and Baram Blackett", "Artorius Rex Discovered", "King Arthur Research, Cardiff, 1986",
    "The first full statement of Arthur I and Arthur II.", "Y datganiad llawn cyntaf o Arthur I ac Arthur II."),
 ]),
}
