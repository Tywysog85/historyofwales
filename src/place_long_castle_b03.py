"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b03:
Castell Aberlleiniog (new place "aberlleiniog-castle"), Cilgerran Castle (new place "cilgerran-castle"), Deganwy Castle
(existing place "deganwy", place-deganwy.html, rewritten whole as the court of Maelgwn Gwynedd and then the castles) and
Grosmont Castle (new place "grosmont-castle"; the fight of 1233 has its own page, battle-grosmont.html, and is only told
in short here). Same format as src/place_long.py. The old Deganwy text was taken out of place_long_saints.py
(LONG), place_grow_saints.py (GROW) and five_ten_2811a.py (ADD["place:deganwy"]); its CITES stay where they were.

New sources, prefix cb03-, each opened and read on 30 November 2026: Thomas Pennant, Tours in Wales, vol. III (1883
edition); H. Longueville Jones, "Mona Mediaeva No. X", Archaeologia Cambrensis vol. III (1848); The History of Gruffydd
ap Cynan, ed. and trans. Arthur Jones (1910); Gerald of Wales, The Itinerary through Wales (Everyman, 1908); Ordericus
Vitalis, Ecclesiastical History, trans. T. Forester, vol. III (Bohn, 1854); J. E. Lloyd, A History of Wales (1911), vol.
II; Samuel Lewis, A Topographical Dictionary of Wales (1849, British History Online: Kilgerran); Richard Fenton, A
Historical Tour through Pembrokeshire (1811); G. T. Clark, Mediaeval Military Architecture in England (1884), vols. I
and II; William Coxe, An Historical Tour in Monmouthshire (1801); A. G. Bradley, Owen Glyndwr (1901). Older keys are
reused for what their notes say. Left out for want of a source that could be opened here: the recent digs and repairs
at Aberlleiniog, Cilgerran in the Glyndŵr war, and the date Cilgerran passed to the National Trust.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_LLOYD = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II (London: Longmans, Green, 1911); Internet Archive",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. II (Llundain: Longmans, Green, 1911); Internet Archive")
_LLU = _AO + "historyofwalesfr02lloyuoft"
_CLARK1 = ("G. T. Clark, Mediaeval Military Architecture in England, vol. I (London: Wyman, 1884); Internet Archive",
           "G. T. Clark, Mediaeval Military Architecture in England, cyf. I (Llundain: Wyman, 1884); Internet Archive")
_CLARK2 = ("G. T. Clark, Mediaeval Military Architecture in England, vol. II (London: Wyman, 1884); Internet Archive",
           "G. T. Clark, Mediaeval Military Architecture in England, cyf. II (Llundain: Wyman, 1884); Internet Archive")

# ---------- Aberlleiniog ----------
_s("cb03-pennant-lleiniog", "Pennant, Tours in Wales", "Pennant, Tours in Wales",
   "Tours in Wales, vol. III, pp. 34–35: Castell Aber Llienawg",
   "Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
   "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive",
   "Pennant found ‘a little farther’ from Llanfaes ‘Castell Aber Llienawg, a small square fort, with the remains of a little "
   "round tower at each corner’, a square tower once in the middle, a foss round the whole, and a hollow way carried to the "
   "shore ending in a large mound of earth to cover the landing; he says it was founded by Hugh Lupus, earl of Chester, and "
   "Hugh, earl of Shrewsbury, in 1098, who ill-treated the people, ‘especially one Kenred, a priest’; Magnus king of Norway "
   "came, the earls opposed his landing, and Magnus and a bowman shot at the earl of Shrewsbury, whose eye was pierced; the "
   "fort was garrisoned in the time of Charles I, kept for the parliament by Sir Thomas Cheadle, and taken by Colonel "
   "Robinson in 1645 or 1646; Penmon priory lies about a mile farther on.",
   "Cafodd Pennant ‘ychydig ymhellach’ o Lan-faes ‘Castell Aber Llienawg’, caer fechan sgwâr ag olion tŵr bach crwn ar bob "
   "cornel, tŵr sgwâr unwaith yn y canol, ffos o amgylch y cyfan, a ffordd bant yn rhedeg at y lan gan ddiweddu mewn twmpath "
   "mawr o bridd i warchod y glanio; dywed iddi gael ei sefydlu gan Huw Lupus, iarll Caer, a Huw, iarll Amwythig, yn 1098, a "
   "fu’n greulon wrth y bobl, ‘yn enwedig un Kenred, offeiriad’; daeth Magnus brenin Norwy, rhwystrodd yr ieirll ef rhag "
   "glanio, a saethodd Magnus a bwasaethwr at iarll Amwythig, a thrywanwyd ei lygad; yn amser Siarl I cadwyd y gaer dros y "
   "Senedd gan Syr Thomas Cheadle, a’i chipio gan y Cyrnol Robinson yn 1645 neu 1646; mae priordy Penmon tua milltir ymhellach.",
   _AO + "toursinwales03penn")
_s("cb03-hlj-lleiniog", "Archaeologia Cambrensis, 1848", "Archaeologia Cambrensis, 1848",
   "Mona Mediaeva, No. X: Castell Lleiniog, Penmon (vol. III, pp. 143–146)",
   "H. Longueville Jones, Archaeologia Cambrensis, vol. III (London: W. Pickering, 1848); Internet Archive",
   "H. Longueville Jones, Archaeologia Cambrensis, cyf. III (Llundain: W. Pickering, 1848); Internet Archive",
   "In Penmon parish, ‘one of the earliest specimens of military architecture extant in the island’: a small stream runs to "
   "the sea about half-way between Llanfaes and Penmon, and the tide may once have come up it; about a quarter of a mile from "
   "high water, on the north-east side of the valley, rises a conical mound about forty feet high and 150 feet across, ringed "
   "by a ditch twenty feet wide; on its summit a small square fort with a round tower at each corner, its walls about ten "
   "feet high, each tower pierced with three small loops, made for a very small garrison; a walk round the ramparts; "
   "buttresses perhaps added later; no arches, dressed stone or ornament, so it cannot be dated from the building itself; "
   "Henry Rowlands called the place ‘Lleinioc vel Porth Lleinioc, prope Penmon’; Pennant’s hollow way had gone, but the "
   "mound by the landing still stood; the mound was thick with trees, ‘one of the sweetest and most picturesque spots’ of the "
   "neighbourhood, with a well below noted for its cures.",
   "Ym mhlwyf Penmon, ‘un o’r enghreifftiau cynharaf o bensaernïaeth filwrol sy’n aros yn yr ynys’: rhed nant fechan i’r môr "
   "tua hanner ffordd rhwng Llan-faes a Phenmon, ac efallai i’r llanw ddod i fyny iddi unwaith; tua chwarter milltir o’r "
   "penllanw, ar ochr ogledd-ddwyreiniol y dyffryn, cyfyd twmpath conigol tua deugain troedfedd o uchder a 150 troedfedd ar "
   "draws, â ffos ugain troedfedd o led o’i amgylch; ar ei gopa caer fechan sgwâr â thŵr crwn ar bob cornel, ei muriau tua "
   "deg troedfedd o uchder, tair saethdwll fechan ym mhob tŵr, wedi’i gwneud i garsiwn bychan iawn; rhodfa o amgylch y "
   "rhagfuriau; efallai i’r bwtresi gael eu hychwanegu’n ddiweddarach; dim bwâu, cerrig nadd nac addurn, felly ni ellir ei "
   "dyddio o’r adeilad ei hun; galwodd Henry Rowlands y lle ‘Lleinioc vel Porth Lleinioc, prope Penmon’; roedd ffordd bant "
   "Pennant wedi mynd, ond safai’r twmpath wrth y man glanio o hyd; roedd y twmpath yn drwch o goed, ‘un o’r mannau "
   "harddaf’ yn y fro, a ffynnon islaw yn enwog am ei hiacháu.",
   _AO + "sim_archaeologia-cambrensis_1848-04_3_10")
_s("cb03-hgc-7", "The History of Gruffydd ap Cynan", "Hanes Gruffudd ap Cynan",
   "The History of Gruffydd ap Cynan, section 7, p. 133, with the editor’s notes (pp. 173–174)",
   "Arthur Jones, ed. and trans. (Manchester: University Press, 1910); Internet Archive",
   "Arthur Jones, gol. a chyf. (Manceinion: Gwasg y Brifysgol, 1910); Internet Archive",
   "After Gruffudd’s capture ‘Earl Hugh came to his domain in great force and built castles and strong places after the "
   "manner of the French’: one in Anglesey, another in Arfon in the old city of Constantine, another in Bangor and another in "
   "Meirionydd, and the cry of the people went up to the Lord; a young man of Edeirnion, Cynwrig Hir, carried Gruffudd off "
   "in his fetters from Chester while the burgesses were eating. The editor notes that the Anglesey castle was Aberlleiniog, "
   "whose ruins stand on the farm of Lleiniog in Penmon parish, about three miles from Beaumaris, on a small stream "
   "probably once reached by boat.",
   "Wedi dal Gruffudd ‘daeth Iarll Huw i’w gyfoeth â llu mawr a chodi cestyll a chaerau yn null y Ffrancod’: un ym Môn, un "
   "arall yn Arfon yn hen ddinas Cystennin, un arall ym Mangor ac un arall ym Meirionnydd, ac aeth llef y bobl i fyny at yr "
   "Arglwydd; cariodd gŵr ifanc o Edeirnion, Cynwrig Hir, Gruffudd ymaith yn ei hualau o Gaer tra oedd y bwrdeisiaid yn "
   "bwyta. Noda’r golygydd mai Aberlleiniog oedd castell Môn, a’i adfeilion ar fferm Lleiniog ym mhlwyf Penmon, tua thair "
   "milltir o Fiwmares, ar nant fechan y gellid ei chyrraedd mewn cwch unwaith yn ôl pob tebyg.",
   _AO + "cu31924028052482")
_s("cb03-hgc-8", "The History of Gruffydd ap Cynan", "Hanes Gruffudd ap Cynan",
   "The History of Gruffydd ap Cynan, section 8, pp. 137–139",
   "Arthur Jones, ed. and trans. (Manchester: University Press, 1910); Internet Archive",
   "Arthur Jones, gol. a chyf. (Manceinion: Gwasg y Brifysgol, 1910); Internet Archive",
   "Gruffudd came with sixty ships to attack ‘the castles of the French’, fought a battle from morning till afternoon in "
   "which he leapt forward with his double-edged axe ‘like King David amidst the Philistines’; he sailed to Nefyn, where "
   "the men of Llŷn, Eifionydd, Ardudwy, Arfon, Rhos and Dyffryn Clwyd came to him ‘as their rightful lord’; he surrounded "
   "the castle in Anglesey and fought with it for some days, the French shooting from their towers ‘shafts in showers and "
   "arrows and quarrels and with slings and with mangonels’, yet they were beaten in daily battle by the Cymry; their "
   "steward was killed with 124 soldiers; Gruffudd burned the castle, went against the other castles of his kingdom and "
   "‘delivered Gwynedd from castles’, and there was peace in Gwynedd for two years. The text also remembers that when "
   "Gruffudd fought with ‘the castle of Aberlleiniog in Môn’ he burned and plundered it and went back to his three ships, "
   "pursued all day, and on his side fell Gellan, ‘the chief harpist and musician in the fleet’.",
   "Daeth Gruffudd â thrigain llong i ymosod ar ‘gestyll y Ffrancod’, ymladdodd frwydr o’r bore hyd y prynhawn lle neidiodd "
   "ymlaen â’i fwyell ddeufin ‘fel Dafydd frenin ymhlith y Philistiaid’; hwyliodd i Nefyn, lle daeth gwŷr Llŷn, Eifionydd, "
   "Ardudwy, Arfon, Rhos a Dyffryn Clwyd ato ‘fel y dylent, yn arglwydd dyledog’; amgylchynodd y castell ym Môn ac ymladd ag "
   "ef am rai dyddiau, y Ffrancod yn saethu o’u tyrau ‘ergydion a saethau a chwarelau, ac â ffyn tafl ac â magnelau’n "
   "gawodydd’, ac eto fe’u trechwyd mewn brwydr feunyddiol gan y Cymry; lladdwyd eu hystiward gyda 124 o filwyr; llosgodd "
   "Gruffudd y castell, aeth yn erbyn cestyll eraill ei deyrnas a ‘rhyddhau Gwynedd o’i chestyll’, a bu heddwch yng Ngwynedd "
   "ddwy flynedd. Mae’r testun hefyd yn cofio, pan ymladdodd Gruffudd â ‘chastell Aber Llieniog ym Môn’, iddo ei losgi a’i "
   "anrheithio a mynd yn ôl at ei dair llong, dan ymlid drwy’r dydd, ac ar ei ochr ef y syrthiodd Gellan, ‘telynor penkerdd’ "
   "y llynges.",
   _AO + "cu31924028052482")
_s("cb03-gerald-mon", "Gerald of Wales, Itinerary", "Gerallt Gymro, Itinerary",
   "The Itinerary through Wales, book II, chapter 7 (pp. 121–122)",
   "Gerald of Wales, trans. Sir Richard Colt Hoare, Everyman’s Library, 1908; Internet Archive",
   "Gerallt Gymro, cyf. Syr Richard Colt Hoare, Everyman’s Library, 1908; Internet Archive",
   "In Anglesey is the church of St Tyfrydog (Llandyfrydog), into which Hugh, earl of Shrewsbury, who with the earl of "
   "Chester had forced his way into the island, put dogs one night, which were found mad next morning, and he died within a "
   "month: pirates from the Orkneys came into the island’s port in long ships, the earl rode boldly into the sea to meet "
   "them, and Magnus, standing on the prow of the foremost ship, shot an arrow that struck his right eye; he fell dead into "
   "the sea, and Magnus cried in the Danish tongue ‘Leit loup’, let him leap; ‘and from this time the power of the English "
   "ceased in Anglesey’.",
   "Ym Môn mae eglwys Sant Tyfrydog (Llandyfrydog), lle rhoddodd Huw, iarll Amwythig, a oedd gydag iarll Caer wedi gwthio i "
   "mewn i’r ynys, gŵn un noson, a chafwyd hwy’n wallgof fore trannoeth, a bu yntau farw o fewn mis: daeth môr-ladron o "
   "Orkney i borthladd yr ynys mewn llongau hirion, marchogodd yr iarll yn hy i’r môr i’w cwrdd, a saethodd Magnus, yn sefyll "
   "ar flaen y llong gyntaf, saeth a’i trawodd yn ei lygad de; syrthiodd yn farw i’r môr, a gwaeddodd Magnus yn yr iaith "
   "Ddaneg ‘Leit loup’, gad iddo neidio; ‘ac o’r amser hwn darfu grym y Saeson ym Môn’.",
   _AO + "itinerarythroug00girauoft")
_s("cb03-orderic-hugh", "Ordericus Vitalis", "Ordericus Vitalis",
   "The Ecclesiastical History of England and Normandy, book X, chapter 6 (vol. III, pp. 217–220)",
   "Ordericus Vitalis, trans. Thomas Forester (London: Henry G. Bohn, 1854); Internet Archive",
   "Ordericus Vitalis, cyf. Thomas Forester (Llundain: Henry G. Bohn, 1854); Internet Archive",
   "Two earls named Hugh, of Chester and of Shrewsbury, gathered men against the fleet of Magnus king of Norway; Hugh of "
   "Montgomery was shot by an arrow and fell from his horse ‘breathing his last in the flowing tide’; the translator quotes "
   "the saga of King Magnus, that the king and a man of Hålogaland shot together and the king’s arrow struck the earl’s eye, "
   "with a verse of the king’s poet; the Normans and English searched long for the body and found it only when the ebbing "
   "tide left the strand dry, and seventeen days after his death buried it in the abbey at Shrewsbury; he fell about the end "
   "of July.",
   "Casglodd dau iarll o’r enw Huw, o Gaer ac o Amwythig, wŷr yn erbyn llynges Magnus brenin Norwy; saethwyd Huw o "
   "Drefaldwyn gan saeth a syrthiodd oddi ar ei farch ‘gan dynnu ei anadl olaf yn y llanw’; mae’r cyfieithydd yn dyfynnu "
   "saga’r Brenin Magnus, i’r brenin a gŵr o Hålogaland saethu gyda’i gilydd ac i saeth y brenin daro llygad yr iarll, gyda "
   "phennill gan fardd y brenin; chwiliodd y Normaniaid a’r Saeson yn hir am y corff a’i gael dim ond pan adawodd y trai y "
   "traeth yn sych, a dau ddiwrnod ar bymtheg wedi ei farw ei gladdu yn abaty Amwythig; syrthiodd tua diwedd Gorffennaf.",
   _AO + "ecclesiasticalhi03orde")
_s("cb03-lloyd-hugh", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, pp. 391–392", *_LLOYD,
   "Earl Hugh of Chester stepped into the place of Robert of Rhuddlan and in the next few years was busy conquering Môn and "
   "Arfon; by the life of Gruffudd ap Cynan he built castles in Meirionydd, in Arfon (at Caernarfon and Bangor) and in "
   "Anglesey, ‘the last being, no doubt, the castle at Aber Lleiniog mentioned elsewhere in the life’; a Breton named Hervé "
   "was made bishop of Bangor in 1092, and in 1093 the earl gave the monks of St Werburgh’s at Chester two manors in "
   "Anglesey and the tithe of its fisheries.",
   "Camodd Iarll Huw o Gaer i le Robert o Ruddlan ac yn y blynyddoedd nesaf bu’n brysur yn goresgyn Môn ac Arfon; yn ôl buchedd "
   "Gruffudd ap Cynan cododd gestyll ym Meirionnydd, yn Arfon (yng Nghaernarfon a Bangor) ac ym Môn, ‘yr olaf, heb os, yw’r "
   "castell yn Aber Lleiniog a enwir mewn man arall yn y fuchedd’; gwnaed Llydäwr o’r enw Hervé yn esgob Bangor yn 1092, ac "
   "yn 1093 rhoddodd yr iarll ddwy faenor ym Môn a degwm ei physgodfeydd i fynaich Sant Werburgh yng Nghaer.",
   _LLU)
_s("cb03-lloyd-1098", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, pp. 408–410", *_LLOYD,
   "In summer 1098 Earl Hugh of Chester, with Earl Hugh of Shrewsbury and Owain and Uchdryd ab Edwin as guides, made for the "
   "Menai; Gruffudd ap Cynan and Cadwgan ap Bleddyn withdrew with their people into Anglesey to defend themselves ‘as in a "
   "fortress girt by the ocean’, with a hired fleet from across the Irish Sea; the earls camped on the coast of "
   "Arllechwedd, the fleet was bought, and the two leaders went to Ireland; a week or more of rapine followed, the Earl of "
   "Shrewsbury making the church of Llandyfrydog a kennel for his dogs and mutilating an aged priest who had counselled the "
   "Welsh; then the fleet of Magnus Barefoot appeared off Priestholm, and in the ‘battle of Anglesey Sound’ the earl, riding "
   "in the shallows in full armour, fell pierced through the eye by an arrow believed to be the king’s; the sea closed over "
   "him until the tide went out; Magnus sailed away; the Normans carried their captives across the Conwy but left no real "
   "garrison, and the attempt to make Anglesey a Norman settlement was abandoned; ‘Most truly is it said by Giraldus "
   "Cambrensis that the power of the English in Anglesey ceased from the hour of the death of Earl Hugh.’",
   "Yn haf 1098 aeth Iarll Huw o Gaer, gydag Iarll Huw o Amwythig, ac Owain ac Uchdryd ab Edwin yn dywyswyr, am y Fenai; "
   "ciliodd Gruffudd ap Cynan a Chadwgan ap Bleddyn gyda’u pobl i Fôn i’w hamddiffyn eu hunain ‘fel mewn caer a’r môr yn "
   "gylch amdani’, gyda llynges ar log o dros Fôr Iwerddon; gwersyllodd yr ieirll ar arfordir Arllechwedd, prynwyd y llynges, "
   "ac aeth y ddau arweinydd i Iwerddon; dilynodd wythnos neu fwy o ysbeilio, iarll Amwythig yn gwneud eglwys Llandyfrydog "
   "yn gynel i’w gŵn ac yn anafu hen offeiriad a roesai gyngor i’r Cymry; yna ymddangosodd llynges Magnus Droednoeth ger "
   "Ynys Seiriol, ac ym ‘mrwydr Swnt Môn’ syrthiodd yr iarll, a farchogai yn y bas yn ei arfwisg, â saeth drwy ei lygad y "
   "credid mai’r brenin a’i saethodd; caeodd y môr drosto nes i’r llanw fynd allan; hwyliodd Magnus ymaith; cludodd y "
   "Normaniaid eu caethion dros Gonwy ond ni adawsant garsiwn go iawn, a rhoddwyd y gorau i’r ymgais i wneud Môn yn "
   "wladfa Normanaidd; ‘Gwir iawn yw dywediad Gerallt Gymro i rym y Saeson ym Môn ddarfod o awr marw Iarll Huw.’",
   _LLU)

# ---------- Cilgerran ----------
_s("cb03-lewis-cilgerran", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Kîlgerran (Cîl-Garon)",
   "Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online",
   "Kilgerran, 2¼ miles from Cardigan, owes its origin to a castle of great strength, ascribed by some to Roger de Montgomery "
   "and by others to Gilbert, Earl of Clare; taken in 1164 by Rhys ap Gruffudd, who strengthened it; attacked in vain the "
   "next year; taken in 1199 by Gruffudd ap Rhys, wrested from him by William Marshal about 1204, taken by Llywelyn in 1215 "
   "and given next year to Maelgwn, retaken by the Earl of Pembroke, who began a new fortress and left the garrison to finish "
   "it when summoned to the king; afterwards annexed to the earldom of Pembroke until it passed to coheiresses; the town had "
   "corporate privileges and still chose a portreeve, with fairs on 21 August and 12 November; the church of St Llawddog has "
   "a stone in the churchyard with an old inscription; slate quarries in the parish sent slate down the Teifi, navigable as "
   "far as Llechryd bridge; the ruins ‘rank among the most striking, extensive, and picturesque remains of ancient "
   "fortresses in South Wales’, ‘the august ruins of the castle, on the summit of a projecting rock rising precipitously from the brink of the river’, on a rock rising sheer from the south bank of the Teifi, with two wards and bastions of "
   "different forms; held with Pembroke by grant of the crown (from James II) by Pryse Pryse of Gogerddan.",
   "Mae Cilgerran, 2¼ milltir o Aberteifi, yn ddyledus am ei bodolaeth i gastell cryf iawn, a briodolir gan rai i Roger de "
   "Montgomery a chan eraill i Gilbert, Iarll Clare; cipiwyd ef yn 1164 gan Rys ap Gruffudd, a’i cryfhaodd; ymosodwyd arno’n "
   "ofer y flwyddyn ganlynol; cipiwyd ef yn 1199 gan Ruffudd ap Rhys, ei ddwyn oddi arno gan William Marshal tua 1204, ei "
   "gipio gan Lywelyn yn 1215 a’i roi y flwyddyn wedyn i Faelgwn, ei adennill gan Iarll Penfro, a ddechreuodd gaer newydd a "
   "gadael y garsiwn i’w gorffen pan wysiwyd ef at y brenin; wedyn ynghlwm wrth iarllaeth Penfro nes iddo fynd i gyd-"
   "aeresau; roedd gan y dref freintiau corfforedig a dewisai bortreeve o hyd, gyda ffeiriau ar 21 Awst a 12 Tachwedd; mae "
   "carreg ag arysgrif hen ym mynwent eglwys Sant Llawddog; anfonai chwareli llechi’r plwyf lechi i lawr Teifi, a oedd yn "
   "fordwyol hyd bont Llechryd; mae’r adfeilion ‘ymhlith olion mwyaf trawiadol, helaeth a darluniadwy’ hen gaerau De Cymru, ‘adfeilion urddasol y castell, ar gopa craig sy’n ymwthio ac yn codi’n serth o fin yr afon’, "
   "ar graig sy’n codi’n syth o lan ddeheuol Teifi, gyda dwy ward a thyrau o wahanol ffurf; fe’u delid gyda Phenfro trwy "
   "rodd y Goron (o amser Iago II) gan Pryse Pryse o Gogerddan.",
   _BHO + "pp445-456")
_s("cb03-fenton-cilgerran", "Fenton, Pembrokeshire", "Fenton, Pembrokeshire",
   "A Historical Tour through Pembrokeshire, pp. 502–506: Cilgerran Castle",
   "Richard Fenton (London: Longman, Hurst, Rees, Orme, 1811); Internet Archive",
   "Richard Fenton (Llundain: Longman, Hurst, Rees, Orme, 1811); Internet Archive",
   "Fenton went down the Teifi by barge on the tide, between wooded hills with cottages, lime-kilns and coracles, until ‘the "
   "ruined pride of Cilgerran Castle’ opened ‘to one of the grandest scenes I ever beheld’; the castle stands on a point "
   "almost cut off by deep gullies, its bastions of different forms joined by curtains following the slaty rock, which rises "
   "almost sheer from the river; an outer ward with bastions could be traced by its foundations; the inner ward, with the "
   "keep and state rooms, was more entire than expected; the ways from the village to the castle were still called Pumporth, "
   "the five gates; the village stretched half a mile and still chose a portreeve; the church kept a fragment of a rood "
   "loft; in 1164 Rhys took the castle and added to its strength, and the next year the Normans and Flemings were driven off "
   "after two assaults; the Earl Marshal began to build a new castle and left his army to finish it; under Henry VII William "
   "Vaughan was constable, whose grandson Rhys Vaughan ‘of Cilgerran’ married a daughter of Thomas Phaer, doctor of physic, "
   "who lived at Forest by Cilgerran and translated Virgil’s Aeneid.",
   "Aeth Fenton i lawr Teifi mewn bad ar y llanw, rhwng bryniau coediog gyda bythynnod, odynau calch a chyryglau, nes i "
   "‘falchder adfeiliedig Castell Cilgerran’ agor ‘i un o’r golygfeydd mwyaf mawreddog a welais erioed’; saif y castell ar "
   "bentir a dorrir bron yn ynys gan geunentydd dyfnion, ei dyrau o wahanol ffurf wedi’u cysylltu gan lenfuriau sy’n dilyn y "
   "graig lechog, sy’n codi bron yn syth o’r afon; gellid olrhain ward allanol â thyrau wrth ei sylfeini; roedd y ward "
   "fewnol, gyda’r gorthwr a’r ystafelloedd mawr, yn fwy cyflawn na’r disgwyl; galwyd y ffyrdd o’r pentref at y castell yn "
   "Bumporth, y pum porth, o hyd; ymestynnai’r pentref hanner milltir a dewisai bortreeve o hyd; cadwai’r eglwys ddarn o "
   "groglofft; yn 1164 cipiodd Rhys y castell ac ychwanegu at ei gryfder, a’r flwyddyn wedyn gyrrwyd y Normaniaid a’r "
   "Fflemiaid ymaith wedi dau ymosodiad; dechreuodd yr Iarll Marshal godi castell newydd a gadael ei fyddin i’w orffen; dan "
   "Harri VII William Vaughan oedd y cwnstabl, a phriododd ei ŵyr Rhys Vaughan ‘o Gilgerran’ ferch i Thomas Phaer, meddyg, "
   "a drigai yn Forest ger Cilgerran ac a gyfieithodd Aeneid Fyrsil.",
   _AO + "b22013179")
_s("cb03-lloyd-emlyn", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, pp. 425–426", *_LLOYD,
   "Emlyn was probably seized by Gerald of Pembroke, whose heirs held the lordship later in the twelfth century; ‘The rock of "
   "Cilgerran, towering high above the wooded gorge of the Teifi, was the perch on which the lords of Emlyn fixed the keep "
   "designed by them to secure the humble obedience of their new subjects’; if Cilgerran was Cenarth Bychan, it may not have "
   "been reoccupied for some years after 1109, ‘and hence, it may be, the change of name’.",
   "Mae’n debyg i Emlyn gael ei chipio gan Gerallt o Benfro, a’i etifeddion a ddaliai’r arglwyddiaeth yn ail hanner y "
   "ddeuddegfed ganrif; ‘Craig Cilgerran, yn codi’n uchel uwchben ceunant coediog Teifi, oedd y glwyd lle gosododd arglwyddi "
   "Emlyn y gorthwr’ a fwriadwyd i gadw eu deiliaid newydd yn ufudd; os Cilgerran oedd Cenarth Bychan, efallai na chafodd ei "
   "ailfeddiannu am rai blynyddoedd wedi 1109, ‘ac felly, efallai, y newid enw’.",
   _LLU)
_s("cb03-lloyd-1199", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, pp. 617–620", *_LLOYD,
   "After the Lord Rhys died in 1197 his son Gruffudd won from his brother Maelgwn all Ceredigion except Cardigan and Ystrad "
   "Meurig, ‘and in 1199 he captured the castle of Cilgerran, commanding the cantref of Emlyn’; on Gruffudd’s death in 1201 "
   "Maelgwn recovered Cilgerran; in 1204 William Marshal, Earl of Pembroke, visited his lands in Dyfed ‘and vindicated his "
   "claim to the lordship of Emlyn by a successful assault upon Cilgerran’.",
   "Wedi marw’r Arglwydd Rhys yn 1197 enillodd ei fab Gruffudd oddi ar ei frawd Maelgwn holl Geredigion ond Aberteifi ac "
   "Ystrad Meurig, ‘ac yn 1199 cipiodd gastell Cilgerran, a reolai gantref Emlyn’; wedi marw Gruffudd yn 1201 adenillodd "
   "Maelgwn Gilgerran; yn 1204 ymwelodd William Marshal, Iarll Penfro, â’i diroedd yn Nyfed ‘a phrofi ei hawl i arglwyddiaeth "
   "Emlyn drwy ymosod yn llwyddiannus ar Gilgerran’.",
   _LLU)
_s("cb03-lloyd-1245", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, pp. 700 and 712", *_LLOYD,
   "Earl Gilbert Marshal died of injuries at a tournament in June 1241; the earl held at his death the castles of Chepstow, "
   "Usk, Caerleon, Pembroke, Cilgerran, Cardigan and Carmarthen (Cal. Pat. Rolls); when the Marshal lands were shared out "
   "among the heirs after 1245, ‘Emlyn, with the castle of Cilgerran, passed to William Cantilupe’.",
   "Bu farw’r Iarll Gilbert Marshal o anafiadau mewn twrnamaint ym Mehefin 1241; daliai ar ei farw gestyll Cas-gwent, "
   "Brynbuga, Caerllion, Penfro, Cilgerran, Aberteifi a Chaerfyrddin; pan rannwyd tiroedd y Marshal rhwng yr etifeddion wedi "
   "1245, ‘aeth Emlyn, gyda chastell Cilgerran, i William Cantilupe’.",
   _LLU)
_s("cb03-clark-henry3", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 155 and 157", *_CLARK1,
   "‘South Wales contains some castles which appear to have been altogether built, though possibly on old sites, in the "
   "reign of Henry III., as Cilgerran, Manorbeer, Grosmont, and Whitecastle’: enclosures of irregular plan within a strong "
   "curtain wall, with mural towers almost always round, entered between two such towers as a gatehouse; White Castle, "
   "Grosmont and Cilgerran are not concentric but single lines of wall strengthened by towers and gatehouses.",
   "‘Mae yn Ne Cymru rai cestyll yr ymddengys iddynt gael eu codi’n gyfan gwbl, er efallai ar hen safleoedd, yn nheyrnasiad "
   "Harri III, fel Cilgerran, Maenorbŷr, y Grysmwnt a’r Castell Gwyn’: clostiroedd o gynllun afreolaidd o fewn llenfur cryf, "
   "â thyrau mur bron bob amser yn grwn, a mynedfa rhwng dau dŵr o’r fath yn borthdy; nid cestyll consentrig mo’r Castell "
   "Gwyn, y Grysmwnt a Chilgerran ond un llinell o fur wedi’i chryfhau â thyrau a phorthdai.",
   _AO + "mediaevalmilitar01claruoft")

# ---------- Grosmont ----------
_s("cb03-clark-grosmont", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. II, pp. 51–53: Grosmont Castle, Monmouthshire", *_CLARK2,
   "Grosmont stands on the high concave side of a sharp bend of the Monnow, about a hundred yards from the river, about four "
   "miles above Skenfrith, beside the old cross church; a court of irregular, roughly rectangular plan, about 110 by 70 "
   "feet, with a larger and a smaller three-quarter round tower on the south, a gateway on the east and a hall on the north; "
   "the whole within a very deep ditch, the earthworks so formidable they are probably earlier than any masonry; the "
   "platform about 150 feet across; a large demi-lune with traces of a barbican covers the entrance; the gate has grooves "
   "for the portcullis and holes for the great wooden bar; the hall is 80 feet by 27, its timber floor six feet above the "
   "court over a store-room with a fireplace; the south-east tower was later raised to three or four storeys; buildings "
   "outside the west curtain had a fireplace whose flue rises as an octagonal chimney shaft crowned by the well-known "
   "lantern; nothing earlier than Henry III, with additions in the Decorated style; a de Braose castle, then Cantelupe, then "
   "the king’s, who granted it to Hubert de Burgh; besieged by Llywelyn in the war of Richard Marshal and relieved by the "
   "king, who made it his headquarters; then given to the Earl of Lancaster, and since held with Skenfrith and White Castle "
   "by the duchy; Henry, Crouchback’s grandson, was born here, ‘and hence styled Henry of Grosmont’, and was probably the "
   "author of the principal additions; the church has a late Norman font.",
   "Saif y Grysmwnt ar ochr uchel tro siarp yn afon Mynwy, tua chan llath o’r afon, tua phedair milltir uwchlaw Ynysgynwraidd, "
   "wrth yr hen eglwys groes; cwrt o gynllun afreolaidd, tua 110 wrth 70 troedfedd, gyda thŵr tri chwarter crwn mwy ac un llai "
   "ar y de, porth ar y dwyrain a neuadd ar y gogledd; y cyfan o fewn ffos ddofn iawn, a’r gwrthgloddiau mor gadarn fel eu "
   "bod yn ôl pob tebyg yn hŷn nag unrhyw waith maen; y llwyfan tua 150 troedfedd ar draws; mae llwyfan hanner lleuad mawr ag "
   "olion barbican yn gwarchod y fynedfa; mae rhigolau’r porthcwlis a thyllau’r bar pren mawr yn y porth; mae’r neuadd yn 80 "
   "troedfedd wrth 27, ei llawr pren chwe throedfedd uwchlaw’r cwrt dros storfa â lle tân; codwyd y tŵr de-ddwyreiniol yn "
   "ddiweddarach i dri neu bedwar llawr; roedd gan adeiladau y tu allan i’r llenfur gorllewinol le tân y cyfyd ei ffliw yn "
   "gorn simnai wythonglog â llusern adnabyddus ar ei ben; dim byd cynharach na Harri III, gydag ychwanegiadau yn y dull "
   "Addurnedig; castell de Braose, yna Cantelupe, yna’r brenin, a’i rhoes i Hubert de Burgh; gosododd Llywelyn warchae arno "
   "yn rhyfel Richard Marshal a’i ryddhau gan y brenin, a’i gwnaeth yn bencadlys; yna i Iarll Lancaster, ac fe’i daliwyd "
   "byth wedyn gydag Ynysgynwraidd a’r Castell Gwyn gan y ddugiaeth; ganwyd Harri, ŵyr Crouchback, yma, ‘ac felly fe’i "
   "gelwir yn Harri o’r Grysmwnt’, a’i waith ef yn ôl pob tebyg oedd y prif ychwanegiadau; mae bedyddfaen Normanaidd "
   "diweddar yn yr eglwys.",
   _AO + "mediaevalmilitar02clar")
_s("cb03-clark-churchyard", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. II, p. 468: Skenfrith, with Churchyard’s verse", *_CLARK2,
   "Skenfrith stands five miles below Grosmont on the Monnow and forms the south-eastern point of ‘the celebrated "
   "Monmouthshire trilateral, Grosmount and Whitecastle being the two others’; Clark quotes Thomas Churchyard: ‘Three "
   "castles fayre, are in a goodly ground, / Grosmont is one, on hill it builded was; / Skenfrith the next, in valley it is "
   "found … Whit-Castle is the third, of worthie fame’.",
   "Saif Ynysgynwraidd bum milltir islaw’r Grysmwnt ar afon Mynwy ac mae’n bwynt de-ddwyreiniol ‘triongl enwog Sir Fynwy, "
   "gyda’r Grysmwnt a’r Castell Gwyn yn ddau arall’; dyfynna Clark Thomas Churchyard: ‘Three castles fayre, are in a goodly "
   "ground, / Grosmont is one, on hill it builded was; / Skenfrith the next, in valley it is found … Whit-Castle is the "
   "third, of worthie fame’.",
   _AO + "mediaevalmilitar02clar")
_s("cb03-coxe-grosmont", "Coxe, Monmouthshire", "Coxe, Monmouthshire",
   "An Historical Tour in Monmouthshire, chapter 34, pp. 333–338: Grosmont",
   "William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive",
   "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive",
   "Coxe rode over the Graig to Grosmont; the castle stands south-east of the village on a height near the Monnow, with a "
   "dry moat and outworks to the south-east forming a barbican; the ruins enclose about 110 by 70 feet; on the right of the "
   "pointed south entrance the great hall, 80 by 27 feet; ruins of an apartment to the north with ‘a gothic chimney, which "
   "is high, tapering, and surmounted with a coronet’; it belonged to the Braoses and Cantilupes, was given by Henry III to "
   "Hubert de Burgh, seized again by the king and annexed to the duchy of Lancaster; when the king’s camp lay by the castle "
   "a large party of horse surprised his troops asleep and carried off five hundred horses, wagons, baggage, provisions and "
   "treasure; Grosmont seems to have been the favourite home of the earls of Lancaster, above all of Henry, grandson of "
   "Edmund Crouchback, named from his birth there; Leland: ‘It standeth strongly on a rocke of hill drye ditched … Most part "
   "of the castle walls yet stand’; under James I a jury presented it as in decay; the lawn is still called the Castle "
   "Green; the cross-shaped church has an octagon tower and spire; the village still had a mayor and burgesses and the people "
   "pointed out where streets of the old town had stood; Grosmont rang with the stories of John of Kent (Siôn Cent), said to "
   "have outwitted the devil, built the bridge over the Monnow to Kentchurch in a night, and been buried under the chancel "
   "wall, neither in nor out of the church; some held he was a bard of Owain Glyndŵr, and one old man of Kentchurch thought "
   "the wizard in a shepherd’s habit who haunted the place was Owain Glyndŵr himself, who took refuge with one of his "
   "daughters.",
   "Marchogodd Coxe dros y Graig i’r Grysmwnt; saif y castell i’r de-ddwyrain o’r pentref ar godiad tir ger afon Mynwy, gyda "
   "ffos sych a gwaith allanol i’r de-ddwyrain yn farbican; mae’r adfeilion yn amgáu tua 110 wrth 70 troedfedd; ar y dde i’r "
   "fynedfa bigfain ddeheuol y neuadd fawr, 80 wrth 27 troedfedd; adfeilion ystafell i’r gogledd â ‘simnai gothig, uchel, "
   "meinhau, a choronig ar ei phen’; bu’n eiddo i deuluoedd Braose a Chantilupe, fe’i rhoddwyd gan Harri III i Hubert de Burgh, "
   "ei gipio eto gan y brenin a’i uno â dugiaeth Lancaster; pan orweddai gwersyll y brenin wrth y castell daliodd mintai fawr "
   "o farchogion ei filwyr yn cysgu a chludo ymaith bum cant o geffylau, wagenni, paciau, bwyd a thrysor; ymddengys mai’r "
   "Grysmwnt oedd hoff gartref ieirll Lancaster, yn enwedig Harri, ŵyr Edmwnd Crouchback, a enwyd o’i eni yno; Leland: ‘It "
   "standeth strongly on a rocke of hill drye ditched … Most part of the castle walls yet stand’; dan Iago I cyflwynodd "
   "rheithgor ef yn adfail; gelwir y lawnt yn Castle Green o hyd; mae gan yr eglwys ar ffurf croes dŵr wythonglog a meindwr; "
   "roedd gan y pentref faer a bwrdeisiaid o hyd a dangosai’r bobl ble safai strydoedd yr hen dref; seiniai’r Grysmwnt gan "
   "chwedlau John of Kent (Siôn Cent), y dywedid iddo drechu’r diafol, codi’r bont dros Fynwy i Lan-gein mewn noson, a’i "
   "gladdu dan fur y gangell, nid yn yr eglwys nac allan ohoni; daliai rhai mai bardd i Owain Glyndŵr ydoedd, a thybiai un "
   "hen ŵr o Lan-gein mai Owain Glyndŵr ei hun oedd y dewin mewn gwisg bugail a grwydrai’r fro, wedi ffoi at un o’i ferched.",
   _AO + "historicaltourin00coxe")
_s("cb03-lloyd-1201", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, p. 644, note 163, and p. 672", *_LLOYD,
   "The three castles of Grosmont, White Castle (or Llantilio) and Skenfrith (from the Welsh ‘ynys gynwreid’) formed a "
   "triangle in Upper Gwent and nearly always went together; under Henry II they were royal castles, the sheriff of Hereford "
   "answering for them; John gave them on 26 July 1201 to Hubert de Burgh, but on 16 December 1205 transferred them to "
   "William de Breos; ‘there are considerable remains of all three’; Hubert had been ‘since the beginning of the reign’ of "
   "Henry III a Welsh marcher lord through the three castles, and added Montgomery in 1223; Lloyd ascribes the renewal of strife to the ill-will with which Llywelyn saw the justiciar attempt to build up for himself a mighty power in South Wales.",
   "Ffurfiai tri chastell y Grysmwnt, y Castell Gwyn (neu Landeilo Gresynni) ac Ynysgynwraidd (o’r Gymraeg ‘ynys gynwreid’) "
   "driongl yng Ngwent Uwch Coed ac aent gyda’i gilydd bron bob amser; dan Harri II cestyll brenhinol oeddynt, a siryf "
   "Henffordd yn atebol amdanynt; rhoddodd John hwy ar 26 Gorffennaf 1201 i Hubert de Burgh, ond ar 16 Rhagfyr 1205 eu "
   "trosglwyddo i William de Breos; ‘mae olion sylweddol o’r tri’; bu Hubert ‘er dechrau teyrnasiad’ Harri III yn arglwydd "
   "y Mers yng Nghymru drwy’r tri chastell, ac ychwanegodd Drefaldwyn yn 1223; priodola Lloyd adnewyddu’r ymryson i’r drwgdeimlad y gwyliai Llywelyn yr ustus yn ceisio codi iddo’i hun rym mawr yn Ne Cymru.",
   _LLU)
_s("cb03-lloyd-1254", "Lloyd, History of Wales", "Lloyd, History of Wales", "Vol. II, p. 714", *_LLOYD,
   "To provide for his son Edward, born in 1239, Henry III gave him Ireland, Gascony, Cheshire and Wales, the last including "
   "the Middle Country with Diserth and Degannwy, the lordships of Cardigan, Carmarthen, Montgomery and Builth, ‘and the three "
   "castles of the famous trilateral of Upper Gwent, Grosmont, Skenfrith, and White Castle’.",
   "I ddarparu ar gyfer ei fab Edward, a anwyd yn 1239, rhoddodd Harri III iddo Iwerddon, Gasgwyn, Swydd Gaer a Chymru, a’r "
   "olaf yn cynnwys y Berfeddwlad gyda Diserth a Degannwy, arglwyddiaethau Aberteifi, Caerfyrddin, Trefaldwyn a Llanfair-ym-"
   "Muallt, ‘a thri chastell triongl enwog Gwent Uwch Coed, y Grysmwnt, Ynysgynwraidd a’r Castell Gwyn’.",
   _LLU)
_s("cb03-brad-letter", "Bradley, Owen Glyndwr", "Bradley, Owen Glyndwr",
   "Owen Glyndwr and the Last Struggle for Welsh Independence, pp. 246–249 and 304",
   "A. G. Bradley (New York and London: G. P. Putnam’s Sons, 1901); Internet Archive",
   "A. G. Bradley (Efrog Newydd a Llundain: G. P. Putnam’s Sons, 1901); Internet Archive",
   "Prince Henry’s letter to his father, written at Hereford on Wednesday 11 March 1405: the men of Glamorgan, Morgannwg, "
   "Usk, Netherwent and Overwent, ‘to the number of eight thousand men, according to their own account’, burned part of the "
   "town of Grosmont that morning; Lord Talbot and the small body of the prince’s household, with William Newport and John "
   "Greindor, went out against them, ‘a small power in the whole’, and some say eight hundred, others a thousand of the "
   "Welsh were slain; only one prisoner was taken, ‘a great chief among them’; Bradley says Grosmont never recovered from "
   "the burning, describes the castle’s reddish stonework and the river three hundred feet below, and Owain at once sent his "
   "brother Tudur with fresh forces; at p. 304 he looks across from Kentchurch to Grosmont on its lofty ridge, ‘just in "
   "Wales, the Monnow being the boundary’.",
   "Llythyr y Tywysog Harri at ei dad, a ysgrifennwyd yn Henffordd ddydd Mercher 11 Mawrth 1405: llosgodd gwŷr Morgannwg, "
   "Brynbuga, Gwent Is Coed a Gwent Uwch Coed, ‘wyth mil o wŷr yn ôl eu cyfrif eu hunain’, ran o dref y Grysmwnt y bore "
   "hwnnw; aeth yr Arglwydd Talbot a mintai fechan teulu’r tywysog, gyda William Newport a John Greindor, allan yn eu "
   "herbyn, ‘llu bach at ei gilydd’, a dywed rhai i wyth cant, eraill i fil o’r Cymry gael eu lladd; un carcharor yn unig a "
   "ddaliwyd, ‘pennaeth mawr yn eu plith’; dywed Bradley na ddaeth y Grysmwnt dros y llosgi, disgrifia waith cerrig cochlyd y "
   "castell a’r afon dri chan troedfedd islaw, a danfonodd Owain ei frawd Tudur ar unwaith gyda lluoedd newydd; ar t. 304 "
   "edrycha o Lan-gein at y Grysmwnt ar ei grib uchel, ‘ychydig yng Nghymru, gan mai Mynwy yw’r ffin’.",
   _AO + "owenglyndwrlasts00brad")

_s("cb03-clark-morlais", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. II, pp. 316–317: Morlais Castle (the inquiry of 1291)", *_CLARK2,
   "For the king’s inquiry of 1291 into the war between the earls of Gloucester and Hereford, witnesses were summoned from "
   "the parts of Gower, Ewyas and Grosmont, and ‘Edmund the king’s brother’s bailiff of Grosmont’ was to help provide the "
   "jury; the king also summoned ‘his brother’s seneschals of Monmouth, Grosmont, Skenfrith, and Whitecastle’.",
   "Ar gyfer ymchwiliad y brenin yn 1291 i’r rhyfel rhwng ieirll Caerloyw a Henffordd, gwysiwyd tystion o barthau Gŵyr, "
   "Ewias a’r Grysmwnt, ac roedd ‘beili Edmwnd, brawd y brenin, yn y Grysmwnt’ i helpu darparu’r rheithgor; gwysiodd y "
   "brenin hefyd ‘seneschaliaid ei frawd ym Mynwy, y Grysmwnt, Ynysgynwraidd a’r Castell Gwyn’.",
   _AO + "mediaevalmilitar02clar")


PLACES = [
    ("aberlleiniog-castle", "Castell Aberlleiniog", "Castell Aberlleiniog", "kings", 53.2926, -4.0773, "c. 1088", "castle", "",
     "The Norman motte by the Lleiniog stream near Penmon, taken and burned by Gruffudd ap Cynan in 1094, where Earl Hugh of Shrewsbury landed in 1098 before he fell to the arrow of Magnus of Norway.",
     "Mwnt Normanaidd wrth nant Lleiniog ger Penmon, a gipiwyd ac a losgwyd gan Ruffudd ap Cynan yn 1094, lle glaniodd Iarll Huw o Amwythig yn 1098 cyn syrthio i saeth Magnus o Norwy."),
    ("cilgerran-castle", "Cilgerran Castle", "Castell Cilgerran", "medieval", 52.0571, -4.6343, "1223", "castle", "",
     "Two great round towers high over the Teifi gorge: taken by the Lord Rhys in 1164 and held against two attacks, won by Llywelyn ab Iorwerth in 1215, and rebuilt in stone by William Marshal the younger from 1223.",
     "Dau dŵr crwn mawr yn uchel uwchben ceunant Teifi: cipiwyd ef gan yr Arglwydd Rhys yn 1164 a’i ddal rhag dau ymosodiad, ei ennill gan Lywelyn ab Iorwerth yn 1215, a’i ailgodi mewn carreg gan William Marshal yr ieuengaf o 1223."),
    ("grosmont-castle", "Grosmont Castle", "Castell y Grysmwnt", "medieval", 51.9154, -2.866, "1200s", "castle", "",
     "One of the Three Castles of Gwent, on its ‘big hill’ above the Monnow: where the king’s camp was raided in 1233, where Henry of Grosmont was born, and where Owain Glyndŵr’s men burned the town in 1405.",
     "Un o Dri Chastell Gwent, ar ei ‘fryn mawr’ uwchben afon Mynwy: lle ysbeiliwyd gwersyll y brenin yn 1233, lle ganwyd Harri o’r Grysmwnt, a lle llosgodd gwŷr Owain Glyndŵr y dref yn 1405."),
]

PHOTOS = {
    "aberlleiniog-castle": ("The motte of Fat Hugh's Aberlleiniog Castle - geograph.org.uk - 1542361.jpg",
                            "The wooded motte of Castell Aberlleiniog near Penmon",
                            "Mwnt coediog Castell Aberlleiniog ger Penmon", "Eric Jones, CC BY-SA 2.0"),
    "cilgerran-castle": ("CilgerranCastleH4a.jpg", "The round towers of Cilgerran Castle above the Teifi gorge",
                         "Tyrau crwn Castell Cilgerran uwchben ceunant Teifi", "Helge Klaus Rieder, CC0"),
    "grosmont-castle": ("Grosmont_Castle_from_the_south,_2011.jpg", "Grosmont Castle from the south",
                        "Castell y Grysmwnt o’r de", "Robert Cutts, CC BY 2.0"),
}


# =====================================================================================================================
LONG["aberlleiniog-castle"] = dict(
    en=[
        "Castell Aberlleiniog is a green mound in a wood near Penmon, at the eastern tip of Môn. A small stream, the Lleiniog, runs past it to the sea, and on top of the mound stand the low walls of a little square fort with a round tower at each corner.[[cite:cb03-hlj-lleiniog,cb03-pennant-lleiniog]] It is a quiet place now. Yet this mound saw two of the great turns in the story of Gwynedd. Here, in 1094, Gruffudd ap Cynan came home from exile and burned the castle of the Normans, and here, four years later, the Norman earls came back, only to lose their hold on Môn for good when an arrow flew from a ship of the king of Norway.[[cite:cb03-hgc-8,b3e-brut-1096,cb03-lloyd-1098]]",
        "|| Stands | On the Lleiniog stream between Llanfaes and Penmon, Môn[[cite:cb03-hlj-lleiniog]]",
        "|| Built | By Earl Hugh of Chester, after he took Môn and Arfon[[cite:cb03-hgc-7,cb03-lloyd-hugh]]",
        "|| Taken | By Gruffudd ap Cynan, 1094[[cite:cb03-hgc-8,mg-lloyd-1094]]",
        "|| Mound | About forty feet high and 150 feet across, ringed by a ditch[[cite:cb03-hlj-lleiniog]]",
        "## The Stream by Penmon",
        "The place was chosen for the sea. A small stream runs into the Menai Strait about half-way between Llanfaes and Penmon, through a sandy, marshy valley. In 1848 the antiquary Harry Longueville Jones thought that the tide had once come up that valley, so that boats could reach the foot of the castle.[[cite:cb03-hlj-lleiniog]] The old writer of Anglesey, Henry Rowlands, called the place ‘Lleinioc vel Porth Lleinioc, prope Penmon’, Lleiniog or the port of Lleiniog, near Penmon, and the word porth, a harbour, points the same way.[[cite:cb03-hlj-lleiniog]]",
        "When Thomas Pennant walked this shore in the 1770s, a hollow way ran from the castle down to the beach, and at its end stood a large mound of earth, made, he thought, to cover the landing.[[cite:cb03-pennant-lleiniog]] The editor of the life of Gruffudd ap Cynan, writing in 1910, placed the ruins on the farm of Lleiniog in the parish of Penmon, about three miles from Beaumaris, on a stream that was probably once reached by boat.[[cite:cb03-hgc-7]] So the castle looked across the water to the mainland. Whoever held it could bring men and stores in by sea, and could watch the eastern mouth of the Menai.",
        "A mile farther along the shore stands the priory of Penmon, a place of prayer far older than any castle.[[cite:cb03-pennant-lleiniog]] Brut y Tywysogion records that Penmon was laid waste in 968, and E. Tyrrell-Green found no building there that could be dated before the Normans came.[[cite:g79-tg-penmon]] The fort by the stream and the church on the shore were to share a story.",
        "## The Earls Come to Gwynedd",
        "In the years after 1066 the Normans pushed west along the coast of north Wales. Robert of Rhuddlan held the land up to the Conwy until he was slain below the Great Orme in 1093.[[cite:g24-lloyd-degannwy]] Earl Hugh of Chester then stepped into his place, and J. E. Lloyd wrote that in the next few years Hugh was busy with the conquest of Môn and Arfon.[[cite:cb03-lloyd-hugh]] The book of the life of Gruffudd ap Cynan tells what that meant. Earl Hugh, it says, ‘came to his domain in great force and built castles and strong places after the manner of the French’: one in Môn, another in Arfon in the old city of Constantine, another at Bangor and another in Meirionnydd.[[cite:cb03-hgc-7]] Lloyd had no doubt that the castle in Môn was the one at Aber Lleiniog.[[cite:cb03-lloyd-hugh]]",
        "The castles brought new masters with them. A Breton named Hervé was made bishop of Bangor in 1092, and in 1093 the earl gave the monks of St Werburgh’s at Chester two manors in Môn and the tithe of the island’s fisheries.[[cite:cb03-lloyd-hugh]] The life of Gruffudd says that the garrisons did such harm ‘as had not been done since the beginning of the world’, and that the cry of the people went up to the Lord.[[cite:cb03-hgc-7]]",
        "The rightful king of Gwynedd could not answer that cry. Gruffudd ap Cynan, who had won his throne at Mynydd Carn in 1081, had later been seized by the Normans at Rhug near Corwen, through the treachery of one of his own men, and was held prisoner at Chester.[[cite:k3-gcynan-dwb]]",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, king of Gwynedd",
        "## Gruffudd Comes Home",
        "His freedom came in a way that is still told with joy. A young man of Edeirnion, Cynwrig Hir, came to Chester with a few friends to buy what they needed. He saw Gruffudd in his fetters in the city square, took him up on his shoulders while the burgesses were at their dinner, and carried him out of the city.[[cite:cb03-hgc-7,f23b-lloyd2-1094]] Lloyd thought the story might have grown in the telling, but he trusted the account of what came next: Gruffudd’s wanderings in Ireland, Ceredigion, Ardudwy and Llŷn, ‘a homeless and hunted, but not friendless man’.[[cite:f23b-lloyd2-1094]]",
        "From the first, Gruffudd’s eye was on the castle by the Lleiniog stream. Lloyd found that he asked Godred Crovan, king of Man, for help against the Norman garrison of Aber Lleiniog.[[cite:f23b-lloyd2-1094]] The life of Gruffudd tells how he came with sixty ships to attack the castles of the French, and fought a hard battle from morning till afternoon, in which he leapt forward in the front rank and struck at the armoured Normans with his double-edged axe, ‘like King David amidst the Philistines’, until night parted the two sides.[[cite:cb03-hgc-8]]",
        "Then he sailed round to Nefyn in Llŷn, and the country rose for him. The men of Llŷn and Eifionydd, Ardudwy and Arfon, Rhos and Dyffryn Clwyd came to him, the book says, ‘as their rightful lord’.[[cite:cb03-hgc-8,b3e-hgc-8]]",
        "## The Siege of 1094",
        "With a great host behind him, Gruffudd crossed to Môn and surrounded the castle. For some days the French fought back from their walls and towers, shooting ‘shafts in showers and arrows and quarrels and with slings and with mangonels’. Yet, the book says, ‘they were defeated in daily battle by the Cymry’. The steward who held the castle was killed, and a hundred and twenty-four of his soldiers with him.[[cite:cb03-hgc-8]] Lloyd counted the dead as the castle’s keeper and a hundred and twenty knights.[[cite:mg-lloyd-1094]]",
        "Then Gruffudd burned the castle. The book remembers that he went back to his three ships with the spoil, and that the men of the castle followed him all day, fighting behind him; but the Cymry held them off and came away with their prisoners. One loss was remembered by name. On Gruffudd’s side there fell Gellan, ‘the chief harpist and musician in the fleet’.[[cite:cb03-hgc-8]] A king of Gwynedd went to war with his chief harpist beside him, and the harpist died for him at Aberlleiniog.",
        "From Môn Gruffudd turned on the other castles of his kingdom, ‘and fought with them, and burnt them, and wrecked them’. In the book’s own words, he ‘delivered Gwynedd from castles’, ‘and then there was peace in Gwynedd for two years’.[[cite:cb03-hgc-8]] Lloyd wrote that Gruffudd ‘played an honourable and strenuous part’ in the great rising of 1094, which gave Gwynedd freedom from attack for more than twelve months.[[cite:f17a-lloyd2-1094,mg-lloyd-1094]]",
        "All Wales rose that year. Every castle Earl Hugh had built west of the Conwy was carried by assault, Môn was won back, and Cadwgan ap Bleddyn beat a Norman army at Coed Yspwys.[[cite:f17a-lloyd2-1094]] In the autumn of 1095 William Rufus himself led an army as far as Mur y Castell, while the Cymry drove their cattle into Môn and Eryri and struck at his men from ambush, until he went back to Chester with nothing done.[[cite:g11-lloyd-struggle]] The Brut says of that year: ‘the Britons, happy and unintimidated, defended their country’.[[cite:g11-brut-rising]]",
        "-> battle-coed-yspwys.html | Coed Yspwys, 1094",
        "## The Earls Come Back, 1098",
        "The earls did not give up. In the summer of 1098 Earl Hugh of Chester and Earl Hugh of Shrewsbury came together against Gwynedd, with Owain and Uchdryd ab Edwin as their guides.[[cite:cb03-lloyd-1098]] Brut y Tywysogion calls it the third time the French came against Gwynedd. They camped against Môn at Aber Lleiniog, the chronicle says, and built a castle there.[[cite:b3e-brut-1096,g11-brut-rising]] Pennant, too, wrote that the castle was founded by the two earls in 1098.[[cite:cb03-pennant-lleiniog]] Perhaps the earls raised the burned castle of 1094 again; the old writers do not say.",
        "Gruffudd ap Cynan and Cadwgan ap Bleddyn took their people into Môn to defend themselves, in the words of Gruffudd’s life, ‘as in a fortress girt by the ocean’, and hired a fleet from across the Irish Sea to guard the strait.[[cite:cb03-lloyd-1098]] But the fleet took gifts from the French and turned against them. With no ships to hold the water, the two leaders crossed to Ireland to fight another day, and the Normans poured into the island.[[cite:b3e-brut-1096,cb03-lloyd-1098]]",
        "There followed a week or more of cruelty that was long remembered. The Earl of Shrewsbury made the church of St Tyfrydog at Llandyfrydog a kennel for his dogs, and he cruelly hurt an old priest who had given counsel to the Cymry.[[cite:cb03-lloyd-1098,cb03-gerald-mon]] Pennant named the priest as Kenred.[[cite:cb03-pennant-lleiniog]] Gerald of Wales wrote that the dogs were found mad the next morning, and that the earl was dead within a month.[[cite:cb03-gerald-mon]]",
        "## The Arrow from the Sea",
        "Then, from the open sea, came the long ships of Magnus Barefoot, king of Norway, on a great voyage round the islands of the west. His fleet appeared off Ynys Seiriol, the island just off Penmon.[[cite:cb03-lloyd-1098]] He had no quarrel with the Cymry. But the earls rode down to the shore to stop him landing, and the fight that the Norse poets called the battle of Anglesey Sound began.[[cite:cb03-lloyd-1098,cb03-pennant-lleiniog]]",
        "Earl Hugh of Shrewsbury rode up and down in the shallows in full armour, with only his eyes uncovered. Magnus stood on the prow of his ship and shot. Gerald of Wales wrote that the arrow struck the earl in the right eye and entered his brain, and he fell dead into the sea.[[cite:cb03-gerald-mon]] The saga of King Magnus says that the king and a man of Hålogaland loosed together, and that the arrow in the eye was found to be the king’s; his poet sang ‘Our Norse king took Earl Hugo’s life’.[[cite:cb03-orderic-hugh]] Gerald heard that Magnus cried out in his own tongue ‘Leit loup’, let him leap.[[cite:cb03-gerald-mon]]",
        "The sea closed over the earl. His men searched a long time for his body, and found it only when the ebbing tide left the strand dry. Seventeen days after his death they buried him in the abbey at Shrewsbury. Ordericus Vitalis says he fell about the end of July.[[cite:cb03-orderic-hugh]] Magnus sailed away as suddenly as he had come.[[cite:cb03-lloyd-1098]]",
        "That arrow changed the history of Môn. The Normans carried their captives back across the Conwy, but they left no real garrison behind, and the plan to make Môn a Norman land was given up.[[cite:cb03-lloyd-1098]] Gerald wrote, ‘from this time the power of the English ceased in Anglesey’, and Lloyd agreed: ‘Most truly is it said by Giraldus Cambrensis that the power of the English in Anglesey ceased from the hour of the death of Earl Hugh.’[[cite:cb03-gerald-mon,cb03-lloyd-1098]]",
        "-> battle-the-menai-1098.html | The Menai, 1098",
        "## Gruffudd Rules Môn",
        "Gruffudd ap Cynan and Cadwgan came back from Ireland and made peace, and Gruffudd took Môn as his own.[[cite:g11-brut-rising]] From the island he built up Gwynedd again, and in time he became lord of Gwynedd above the Conwy, ruling until his death in 1137. He was buried at Bangor, and his life is the only biography of a medieval Welsh prince to survive.[[cite:k3-gcynan-dwb]] The castle by the Lleiniog stream never again held a Norman garrison against him.",
        "The peace came to Penmon too. Tyrrell-Green thought that the Norman churches at Penmon were built in the settled years when Gruffudd held Aberlleiniog, and that Gruffudd made his own son Idwal prior of Penmon in 1130.[[cite:g79-tg-penmon]] So the shore where the earls had camped became, within a lifetime, the home of a great church of the princes of Gwynedd.",
        "-> event-gruffudd-ap-cynan-rebuilds-gwynedd.html | Gruffudd ap Cynan rebuilds Gwynedd",
        "-> place-penmon.html | Penmon Priory, a mile along the shore",
        "## The Fort on the Mound",
        "What is left today is a motte, a great mound of earth thrown up by the Normans. In 1848 Longueville Jones measured it: a cone about forty feet high and about one hundred and fifty feet across, ringed by a carefully made ditch twenty feet wide, rising on a bank about a quarter of a mile from high water.[[cite:cb03-hlj-lleiniog]]",
        "On top of the mound stands a small square fort of stone, with a round tower at each corner. Pennant saw the remains of a square tower in the middle as well, and a ditch round the whole.[[cite:cb03-pennant-lleiniog]] The walls are only about ten feet high. Each tower has three narrow loops for shooting, and a walk runs round the ramparts. It was built for a very small garrison. There are no arches, no carved or dressed stones, and no ornament anywhere, so the building itself gives no date. Longueville Jones noticed the buttresses along each wall and wondered whether they were later than the rest.[[cite:cb03-hlj-lleiniog]]",
        "Pennant believed that the stone fort was the earls’ work of 1098, and Longueville Jones thought it quite possible, and so ‘a valuable relic of that early age’.[[cite:cb03-pennant-lleiniog,cb03-hlj-lleiniog]] Whatever the date of the stone walls, the mound beneath them is the castle that Gruffudd ap Cynan took.",
        "## A Garrison for Parliament",
        "The little fort had one more war to see. In the time of Charles I, Pennant was told, it was garrisoned for the parliament by Sir Thomas Cheadle, and taken by Colonel Robinson in 1645 or 1646.[[cite:cb03-pennant-lleiniog]] Five and a half centuries after Gruffudd’s siege, soldiers were again keeping watch over the Menai from the mound by the Lleiniog stream.",
        "## The Family of Lleiniog",
        "The farm of Lleiniog gave its name to a family that did much for Môn. Hugh Hughes of Lleiniog, who lived from about 1705 to about 1773, was secretary and agent to Dr Edward Wynne of Bodewryd.[[cite:cx-hughes-dwb]] His son, the Reverend Edward Hughes, married Mary Lewis of Llys Dulas, and through her came into the western half of Parys Mountain and its rich copper. As chief owner of the Parys Mine he drew great profits, and he settled at Kinmel; his son became Baron Dinorben in 1831.[[cite:cx-hughes-dwb]]",
        "Hugh’s youngest son, Michael Hughes, was born on 13 May 1752. By 1780 he was general manager of the copper works at Stanley and Ravenhead in Lancashire, and later a partner of Thomas Williams and a shareholder in the Greenfield Copper and Brass Company. He had a hand in the ships that carried coal and ore to and from Amlwch, and he died in 1825.[[cite:cx-michael-dwb,f23a-dwb-mhughes]] From a quiet farm by a Norman mound came men who helped to make the copper of Môn known far beyond the island.",
        "## Castell Aberlleiniog Today",
        "The hollow way that Pennant saw has gone, but the great mound still stands. Already in 1848 it was thick with trees and underwood, and Longueville Jones called the mound and its ruined fort ‘one of the sweetest and most picturesque spots of this highly beautiful neighbourhood’. In the valley below was a well, known all round the country for its cures.[[cite:cb03-hlj-lleiniog]]",
        "To stand on the mound is to stand where the Cymry fought ‘in daily battle’ in 1094, and to look out over the water where the earl fell in 1098. From here the road runs on to Penmon, to the priory church that grew up in the peace that Gruffudd won, and to Ynys Seiriol beyond, where the long ships of Magnus first came into view.[[cite:cb03-hgc-8,cb03-lloyd-1098,g79-tg-penmon]]",
        "-> place-beaumaris.html | Beaumaris Castle, three miles away",
        "-> battle-mynydd-carn.html | Mynydd Carn, 1081, where Gruffudd won his throne",
    ],
    cy=[
        "Twmpath gwyrdd mewn coedwig ger Penmon, ym mhen dwyreiniol Môn, yw Castell Aberlleiniog. Rhed nant fechan, y Lleiniog, heibio iddo i’r môr, ac ar ben y twmpath saif muriau isel caer fechan sgwâr â thŵr crwn ar bob cornel.[[cite:cb03-hlj-lleiniog,cb03-pennant-lleiniog]] Mae’n lle tawel heddiw. Ac eto gwelodd y twmpath hwn ddau o droeon mawr hanes Gwynedd. Yma, yn 1094, daeth Gruffudd ap Cynan adref o’i alltudiaeth a llosgi castell y Normaniaid, ac yma, bedair blynedd yn ddiweddarach, daeth yr ieirll Normanaidd yn ôl, dim ond i golli eu gafael ar Fôn am byth pan hedodd saeth o long brenin Norwy.[[cite:cb03-hgc-8,b3e-brut-1096,cb03-lloyd-1098]]",
        "|| Saif | Ar nant Lleiniog rhwng Llan-faes a Phenmon, Môn[[cite:cb03-hlj-lleiniog]]",
        "|| Codwyd | Gan Iarll Huw o Gaer, wedi iddo gipio Môn ac Arfon[[cite:cb03-hgc-7,cb03-lloyd-hugh]]",
        "|| Cipiwyd | Gan Ruffudd ap Cynan, 1094[[cite:cb03-hgc-8,mg-lloyd-1094]]",
        "|| Twmpath | Tua deugain troedfedd o uchder a 150 troedfedd ar draws, â ffos o’i amgylch[[cite:cb03-hlj-lleiniog]]",
        "## Y Nant ger Penmon",
        "Er mwyn y môr y dewiswyd y lle. Rhed nant fechan i’r Fenai tua hanner ffordd rhwng Llan-faes a Phenmon, drwy ddyffryn tywodlyd, corsiog. Yn 1848 tybiai’r hynafiaethydd Harry Longueville Jones fod y llanw unwaith yn dod i fyny’r dyffryn hwnnw, fel y gallai cychod gyrraedd troed y castell.[[cite:cb03-hlj-lleiniog]] Galwodd hen hanesydd Môn, Henry Rowlands, y lle yn ‘Lleinioc vel Porth Lleinioc, prope Penmon’, Lleiniog neu borth Lleiniog, ger Penmon, ac mae’r gair porth, harbwr, yn pwyntio’r un ffordd.[[cite:cb03-hlj-lleiniog]]",
        "Pan gerddodd Thomas Pennant y lan hon yn y 1770au, rhedai ffordd bant o’r castell i lawr i’r traeth, ac ar ei phen safai twmpath mawr o bridd, wedi’i wneud, yn ei farn ef, i warchod y glanio.[[cite:cb03-pennant-lleiniog]] Gosododd golygydd buchedd Gruffudd ap Cynan, yn ysgrifennu yn 1910, yr adfeilion ar fferm Lleiniog ym mhlwyf Penmon, tua thair milltir o Fiwmares, ar nant y gellid ei chyrraedd mewn cwch unwaith yn ôl pob tebyg.[[cite:cb03-hgc-7]] Felly edrychai’r castell dros y dŵr at y tir mawr. Gallai pwy bynnag a’i daliai ddod â gwŷr a nwyddau i mewn ar y môr, a gwylio ceg ddwyreiniol y Fenai.",
        "Filltir ymhellach ar hyd y lan saif priordy Penmon, man gweddi hŷn o lawer nag unrhyw gastell.[[cite:cb03-pennant-lleiniog]] Cofnoda Brut y Tywysogion i Benmon gael ei anrheithio yn 968, ac ni chafodd E. Tyrrell-Green yr un adeilad yno y gellid ei ddyddio cyn dyfod y Normaniaid.[[cite:g79-tg-penmon]] Roedd y gaer wrth y nant a’r eglwys ar y lan i rannu stori.",
        "## Yr Ieirll yn Dod i Wynedd",
        "Yn y blynyddoedd wedi 1066 gwthiodd y Normaniaid tua’r gorllewin ar hyd arfordir gogledd Cymru. Daliai Robert o Ruddlan y tir hyd at Gonwy nes ei ladd islaw’r Gogarth yn 1093.[[cite:g24-lloyd-degannwy]] Yna camodd Iarll Huw o Gaer i’w le, ac ysgrifennodd J. E. Lloyd fod Huw yn y blynyddoedd nesaf yn brysur yn goresgyn Môn ac Arfon.[[cite:cb03-lloyd-hugh]] Mae llyfr buchedd Gruffudd ap Cynan yn dweud beth oedd ystyr hynny. Daeth Iarll Huw, meddai, ‘i’w gyfoeth â llu mawr a chodi cestyll a chaerau yn null y Ffrancod’: un ym Môn, un arall yn Arfon yn hen ddinas Cystennin, un arall ym Mangor ac un arall ym Meirionnydd.[[cite:cb03-hgc-7]] Nid oedd gan Lloyd amheuaeth mai castell Môn oedd yr un yn Aber Lleiniog.[[cite:cb03-lloyd-hugh]]",
        "Daeth meistri newydd gyda’r cestyll. Gwnaed Llydäwr o’r enw Hervé yn esgob Bangor yn 1092, ac yn 1093 rhoddodd yr iarll ddwy faenor ym Môn a degwm pysgodfeydd yr ynys i fynaich Sant Werburgh yng Nghaer.[[cite:cb03-lloyd-hugh]] Dywed buchedd Gruffudd i’r garsiynau wneud y fath ddrwg ‘na wnaed ei debyg er dechrau’r byd’, ac i lef y bobl esgyn at yr Arglwydd.[[cite:cb03-hgc-7]]",
        "Ni allai gwir frenin Gwynedd ateb y llef honno. Roedd Gruffudd ap Cynan, a enillodd ei orsedd ym Mynydd Carn yn 1081, wedi’i ddal wedyn gan y Normaniaid yn y Rhug ger Corwen, drwy frad un o’i wŷr ei hun, ac yn cael ei gadw’n garcharor yng Nghaer.[[cite:k3-gcynan-dwb]]",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, brenin Gwynedd",
        "## Gruffudd yn Dod Adref",
        "Daeth ei ryddid mewn ffordd a adroddir yn llawen o hyd. Daeth gŵr ifanc o Edeirnion, Cynwrig Hir, i Gaer gydag ychydig gyfeillion i brynu’r hyn oedd ei angen arnynt. Gwelodd Gruffudd yn ei hualau yn sgwâr y ddinas, ei godi ar ei ysgwyddau tra oedd y bwrdeisiaid wrth eu cinio, a’i gario allan o’r ddinas.[[cite:cb03-hgc-7,f23b-lloyd2-1094]] Tybiai Lloyd y gallai’r stori fod wedi tyfu wrth ei hadrodd, ond credai’r hanes am yr hyn a ddaeth wedyn: crwydriadau Gruffudd yn Iwerddon, Ceredigion, Ardudwy a Llŷn, ‘gŵr heb gartref ac ar ffo, ond nid heb gyfeillion’.[[cite:f23b-lloyd2-1094]]",
        "O’r cychwyn roedd llygad Gruffudd ar y castell wrth nant Lleiniog. Cafodd Lloyd iddo ofyn i Godred Crovan, brenin Manaw, am gymorth yn erbyn garsiwn Normanaidd Aber Lleiniog.[[cite:f23b-lloyd2-1094]] Mae buchedd Gruffudd yn adrodd sut y daeth â thrigain llong i ymosod ar gestyll y Ffrancod, ac ymladd brwydr galed o’r bore hyd y prynhawn, lle neidiodd ymlaen yn y rheng flaen a tharo’r Normaniaid arfog â’i fwyell ddeufin, ‘fel Dafydd frenin ymhlith y Philistiaid’, nes i’r nos wahanu’r ddwy ochr.[[cite:cb03-hgc-8]]",
        "Yna hwyliodd o amgylch i Nefyn yn Llŷn, a chododd y wlad drosto. Daeth gwŷr Llŷn ac Eifionydd, Ardudwy ac Arfon, Rhos a Dyffryn Clwyd ato, medd y llyfr, ‘yn arglwydd dyledog’.[[cite:cb03-hgc-8,b3e-hgc-8]]",
        "## Gwarchae 1094",
        "Â llu mawr y tu ôl iddo, croesodd Gruffudd i Fôn ac amgylchynu’r castell. Am rai dyddiau ymladdodd y Ffrancod yn ôl o’u muriau a’u tyrau, gan saethu ‘ergydion a saethau a chwarelau, ac â ffyn tafl ac â magnelau’n gawodydd’. Ac eto, medd y llyfr, ‘fe’u gorchfygwyd mewn brwydr feunyddiol gan y Cymry’. Lladdwyd yr ystiward a ddaliai’r castell, a chant a phedwar ar hugain o’i filwyr gydag ef.[[cite:cb03-hgc-8]] Cyfrifodd Lloyd y meirw yn geidwad y castell a chant ac ugain o farchogion.[[cite:mg-lloyd-1094]]",
        "Yna llosgodd Gruffudd y castell. Mae’r llyfr yn cofio iddo fynd yn ôl at ei dair llong gyda’r ysbail, ac i wŷr y castell ei ddilyn drwy’r dydd, gan ymladd y tu ôl iddo; ond daliodd y Cymry hwy draw a dod ymaith gyda’u carcharorion. Cofiwyd un golled wrth ei henw. Ar ochr Gruffudd syrthiodd Gellan, ‘telynor penkerdd’ y llynges.[[cite:cb03-hgc-8]] Âi brenin Gwynedd i ryfel â’i brif delynor wrth ei ochr, a bu’r telynor farw drosto yn Aberlleiniog.",
        "O Fôn trodd Gruffudd ar gestyll eraill ei deyrnas, ‘ac ymladd â hwy, a’u llosgi, a’u torri’. Yng ngeiriau’r llyfr ei hun, ‘rhyddhaodd Wynedd o’i chestyll’, ‘a bu heddwch yng Ngwynedd ddwy flynedd’.[[cite:cb03-hgc-8]] Ysgrifennodd Lloyd i Ruffudd ‘chwarae rhan anrhydeddus a dygn’ yng ngwrthryfel mawr 1094, a roddodd i Wynedd ryddid rhag ymosod am fwy na deuddeng mis.[[cite:f17a-lloyd2-1094,mg-lloyd-1094]]",
        "Cododd Cymru gyfan y flwyddyn honno. Cipiwyd pob castell a godasai Iarll Huw i’r gorllewin o Gonwy drwy ymosod, enillwyd Môn yn ôl, a threchodd Cadwgan ap Bleddyn fyddin Normanaidd yng Nghoed Yspwys.[[cite:f17a-lloyd2-1094]] Yn hydref 1095 arweiniodd Gwilym Goch ei hun fyddin hyd at Fur y Castell, tra gyrrai’r Cymry eu gwartheg i Fôn ac Eryri a tharo ar ei wŷr o guddfannau, nes iddo fynd yn ôl i Gaer heb wneud dim.[[cite:g11-lloyd-struggle]] Dywed y Brut am y flwyddyn honno: ‘amddiffynnodd y Brytaniaid, yn llawen a di-ofn, eu gwlad’.[[cite:g11-brut-rising]]",
        "-> battle-coed-yspwys.html | Coed Yspwys, 1094",
        "## Yr Ieirll yn Dod yn Ôl, 1098",
        "Ni roddodd yr ieirll y gorau iddi. Yn haf 1098 daeth Iarll Huw o Gaer ac Iarll Huw o Amwythig gyda’i gilydd yn erbyn Gwynedd, ac Owain ac Uchdryd ab Edwin yn dywyswyr iddynt.[[cite:cb03-lloyd-1098]] Mae Brut y Tywysogion yn ei alw’r drydedd waith i’r Ffrancod ddod yn erbyn Gwynedd. Gwersyllasant yn erbyn Môn yn Aber Lleiniog, medd y cronicl, a chodi castell yno.[[cite:b3e-brut-1096,g11-brut-rising]] Ysgrifennodd Pennant hefyd mai’r ddau iarll a sefydlodd y castell yn 1098.[[cite:cb03-pennant-lleiniog]] Efallai i’r ieirll ailgodi castell llosgedig 1094; nid yw’r hen awduron yn dweud.",
        "Aeth Gruffudd ap Cynan a Chadwgan ap Bleddyn â’u pobl i Fôn i’w hamddiffyn eu hunain, yng ngeiriau buchedd Gruffudd, ‘fel mewn caer a’r môr yn gylch amdani’, a llogi llynges o dros Fôr Iwerddon i warchod y culfor.[[cite:cb03-lloyd-1098]] Ond derbyniodd y llynges roddion gan y Ffrancod a throi yn eu herbyn. Heb longau i ddal y dŵr, croesodd y ddau arweinydd i Iwerddon i ymladd ddiwrnod arall, a llifodd y Normaniaid i mewn i’r ynys.[[cite:b3e-brut-1096,cb03-lloyd-1098]]",
        "Dilynodd wythnos neu fwy o greulondeb a gofiwyd yn hir. Gwnaeth iarll Amwythig eglwys Sant Tyfrydog yn Llandyfrydog yn gynel i’w gŵn, ac anafodd yn greulon hen offeiriad a roesai gyngor i’r Cymry.[[cite:cb03-lloyd-1098,cb03-gerald-mon]] Enwodd Pennant yr offeiriad yn Kenred.[[cite:cb03-pennant-lleiniog]] Ysgrifennodd Gerallt Gymro i’r cŵn gael eu canfod yn wallgof fore trannoeth, ac i’r iarll fod yn farw o fewn mis.[[cite:cb03-gerald-mon]]",
        "## Y Saeth o’r Môr",
        "Yna, o’r môr mawr, daeth llongau hirion Magnus Droednoeth, brenin Norwy, ar fordaith fawr o amgylch ynysoedd y gorllewin. Ymddangosodd ei lynges ger Ynys Seiriol, yr ynys gerllaw Penmon.[[cite:cb03-lloyd-1098]] Nid oedd ganddo gweryl â’r Cymry. Ond marchogodd yr ieirll i lawr i’r lan i’w rwystro rhag glanio, a dechreuodd yr ymladd a alwodd beirdd y Llychlynwyr yn frwydr Swnt Môn.[[cite:cb03-lloyd-1098,cb03-pennant-lleiniog]]",
        "Marchogai Iarll Huw o Amwythig yn ôl ac ymlaen yn y bas yn ei arfwisg lawn, a dim ond ei lygaid heb eu gorchuddio. Safodd Magnus ar flaen ei long a saethu. Ysgrifennodd Gerallt Gymro i’r saeth daro’r iarll yn ei lygad de a mynd i’w ymennydd, ac iddo syrthio’n farw i’r môr.[[cite:cb03-gerald-mon]] Dywed saga’r Brenin Magnus i’r brenin a gŵr o Hålogaland saethu gyda’i gilydd, ac mai saeth y brenin a gafwyd yn y llygad; canodd ei fardd i’r brenin o Norwy gymryd bywyd Iarll Hugo.[[cite:cb03-orderic-hugh]] Clywodd Gerallt i Fagnus weiddi yn ei iaith ei hun ‘Leit loup’, gad iddo neidio.[[cite:cb03-gerald-mon]]",
        "Caeodd y môr dros yr iarll. Chwiliodd ei wŷr yn hir am ei gorff, a’i gael dim ond pan adawodd y trai y traeth yn sych. Dau ddiwrnod ar bymtheg wedi ei farw claddwyd ef ganddynt yn abaty Amwythig. Dywed Ordericus Vitalis iddo syrthio tua diwedd Gorffennaf.[[cite:cb03-orderic-hugh]] Hwyliodd Magnus ymaith mor sydyn ag y daethai.[[cite:cb03-lloyd-1098]]",
        "Newidiodd y saeth honno hanes Môn. Cludodd y Normaniaid eu caethion yn ôl dros Gonwy, ond ni adawsant garsiwn go iawn ar eu hôl, a rhoddwyd y gorau i’r cynllun i wneud Môn yn dir Normanaidd.[[cite:cb03-lloyd-1098]] Ysgrifennodd Gerallt, ‘o’r amser hwn darfu grym y Saeson ym Môn’, a chytunodd Lloyd: ‘Gwir iawn yw dywediad Gerallt Gymro i rym y Saeson ym Môn ddarfod o awr marw Iarll Huw.’[[cite:cb03-gerald-mon,cb03-lloyd-1098]]",
        "-> battle-the-menai-1098.html | Y Fenai, 1098",
        "## Gruffudd yn Rheoli Môn",
        "Daeth Gruffudd ap Cynan a Chadwgan yn ôl o Iwerddon a gwneud heddwch, a chymerodd Gruffudd Fôn yn eiddo iddo’i hun.[[cite:g11-brut-rising]] O’r ynys ailgododd Wynedd, ac ymhen amser daeth yn arglwydd Gwynedd uwch Conwy, gan reoli hyd ei farw yn 1137. Fe’i claddwyd ym Mangor, a’i fuchedd ef yw’r unig gofiant i dywysog Cymreig o’r Oesoedd Canol sydd wedi goroesi.[[cite:k3-gcynan-dwb]] Ni ddaliodd y castell wrth nant Lleiniog garsiwn Normanaidd yn ei erbyn byth wedyn.",
        "Daeth yr heddwch i Benmon hefyd. Tybiai Tyrrell-Green i eglwysi Normanaidd Penmon gael eu codi yn y blynyddoedd tawel pan ddaliai Gruffudd Aberlleiniog, ac i Ruffudd wneud ei fab ei hun, Idwal, yn brior Penmon yn 1130.[[cite:g79-tg-penmon]] Felly daeth y lan lle gwersyllodd yr ieirll, o fewn oes, yn gartref i eglwys fawr gan dywysogion Gwynedd.",
        "-> event-gruffudd-ap-cynan-rebuilds-gwynedd.html | Gruffudd ap Cynan yn ailgodi Gwynedd",
        "-> place-penmon.html | Priordy Penmon, filltir ar hyd y lan",
        "## Y Gaer ar y Twmpath",
        "Yr hyn sydd ar ôl heddiw yw mwnt, twmpath mawr o bridd a godwyd gan y Normaniaid. Yn 1848 mesurodd Longueville Jones ef: côn tua deugain troedfedd o uchder a thua chant a hanner o droedfeddi ar draws, â ffos ugain troedfedd o led wedi’i gwneud yn ofalus o’i amgylch, yn codi ar lan tua chwarter milltir o’r penllanw.[[cite:cb03-hlj-lleiniog]]",
        "Ar ben y twmpath saif caer fechan sgwâr o gerrig, â thŵr crwn ar bob cornel. Gwelodd Pennant olion tŵr sgwâr yn y canol hefyd, a ffos o amgylch y cyfan.[[cite:cb03-pennant-lleiniog]] Dim ond tua deg troedfedd o uchder yw’r muriau. Mae tair saethdwll gul ym mhob tŵr, ac mae rhodfa o amgylch y rhagfuriau. Fe’i codwyd i garsiwn bychan iawn. Nid oes bwâu, na cherrig cerfiedig na nadd, nac addurn yn unman, felly nid yw’r adeilad ei hun yn rhoi dyddiad. Sylwodd Longueville Jones ar y bwtresi ar hyd pob mur a holi a oeddynt yn ddiweddarach na’r gweddill.[[cite:cb03-hlj-lleiniog]]",
        "Credai Pennant mai gwaith yr ieirll yn 1098 oedd y gaer gerrig, a thybiai Longueville Jones fod hynny’n ddigon posibl, ac felly’n ‘grair gwerthfawr o’r oes gynnar honno’.[[cite:cb03-pennant-lleiniog,cb03-hlj-lleiniog]] Beth bynnag am oed y muriau cerrig, y twmpath oddi tanynt yw’r castell a gipiodd Gruffudd ap Cynan.",
        "## Garsiwn dros y Senedd",
        "Roedd gan y gaer fach un rhyfel arall i’w weld. Yn amser Siarl I, clywodd Pennant, cadwyd garsiwn ynddi dros y Senedd gan Syr Thomas Cheadle, a chipiwyd hi gan y Cyrnol Robinson yn 1645 neu 1646.[[cite:cb03-pennant-lleiniog]] Bum canrif a hanner wedi gwarchae Gruffudd, roedd milwyr eto’n gwylio’r Fenai o’r twmpath wrth nant Lleiniog.",
        "## Teulu Lleiniog",
        "Rhoddodd fferm Lleiniog ei henw i deulu a wnaeth lawer dros Fôn. Roedd Hugh Hughes o Leiniog, a fu fyw o tua 1705 hyd tua 1773, yn ysgrifennydd ac yn asiant i Dr Edward Wynne o Fodewryd.[[cite:cx-hughes-dwb]] Priododd ei fab, y Parchedig Edward Hughes, Mary Lewis o Lys Dulas, a thrwyddi hi daeth hanner gorllewinol Mynydd Parys a’i gopr cyfoethog yn eiddo iddo. Fel prif berchennog Gwaith Parys cafodd elw mawr, ac ymsefydlodd yng Nghinmel; daeth ei fab yn Farwn Dinorben yn 1831.[[cite:cx-hughes-dwb]]",
        "Ganwyd mab ieuengaf Hugh, Michael Hughes, ar 13 Mai 1752. Erbyn 1780 ef oedd rheolwr cyffredinol gweithfeydd copr Stanley a Ravenhead yn Swydd Gaerhirfryn, ac yn ddiweddarach bu’n bartner i Thomas Williams ac yn gyfranddaliwr yng Nghwmni Copr a Phres Greenfield. Bu ganddo ran yn y llongau a gludai lo a mwyn i Amlwch ac oddi yno, a bu farw yn 1825.[[cite:cx-michael-dwb,f23a-dwb-mhughes]] O fferm dawel wrth fwnt Normanaidd daeth gwŷr a helpodd wneud copr Môn yn adnabyddus ymhell y tu hwnt i’r ynys.",
        "## Castell Aberlleiniog Heddiw",
        "Mae’r ffordd bant a welodd Pennant wedi mynd, ond mae’r twmpath mawr yn sefyll o hyd. Eisoes yn 1848 roedd yn drwch o goed a phrysgwydd, a galwodd Longueville Jones y twmpath a’i gaer adfeiliedig yn ‘un o fannau harddaf a mwyaf darluniadwy’r gymdogaeth hynod brydferth hon’. Yn y dyffryn islaw roedd ffynnon, yn enwog drwy’r wlad o amgylch am ei hiacháu.[[cite:cb03-hlj-lleiniog]]",
        "Sefyll ar y twmpath yw sefyll lle ymladdodd y Cymry ‘mewn brwydr feunyddiol’ yn 1094, ac edrych allan dros y dŵr lle syrthiodd yr iarll yn 1098. Oddi yma rhed y ffordd ymlaen i Benmon, at eglwys y priordy a dyfodd yn yr heddwch a enillodd Gruffudd, ac at Ynys Seiriol y tu hwnt, lle daeth llongau hirion Magnus i’r golwg gyntaf.[[cite:cb03-hgc-8,cb03-lloyd-1098,g79-tg-penmon]]",
        "-> place-beaumaris.html | Castell Biwmares, dair milltir i ffwrdd",
        "-> battle-mynydd-carn.html | Mynydd Carn, 1081, lle enillodd Gruffudd ei orsedd",
    ])

# =====================================================================================================================
LONG["cilgerran-castle"] = dict(
    en=[
        "Castell Cilgerran stands on a point of rock high above the wooded gorge of the Teifi, a little over two miles up the river from Cardigan. Its two great round towers look down on the water from a cliff that falls almost sheer to the river.[[cite:g04-cadw-cilgerran,cb03-lewis-cilgerran]] For a hundred and fifty years this rock was fought over by the princes of Deheubarth and the lords of Pembroke. The Lord Rhys took it and held it against all comers, and Llywelyn ab Iorwerth won it in the most famous winter campaign in Welsh history. Later its towers above the river drew painters, among them Turner.[[cite:ch2-brut-1165,f12c-brut-1215,g04-nt-cilgerran]]",
        "|| Stands | On a rock over the Teifi and the Plysog, 2¼ miles from Cardigan[[cite:g04-cadw-cilgerran,cb03-lewis-cilgerran]]",
        "|| First castle | Probably a ringwork of 1108, by Gerald of Windsor[[cite:g04-cadw-cilgerran]]",
        "|| Stone castle | Begun in 1223 by William Marshal the younger[[cite:f12c-brut-1223,g04-cadw-cilgerran]]",
        "|| Won by the Cymry | The Lord Rhys, 1164; Llywelyn ab Iorwerth, 1215[[cite:ch2-brut-1165,f12c-brut-1215]]",
        "## A Rock above the Teifi",
        "The site explains everything. Two deep valleys meet here, the gorge of the Teifi and the narrow cleft of the Plysog stream, and between them a tongue of hard, slaty rock juts out, almost cut off on every side.[[cite:g04-cadw-cilgerran,cb03-fenton-cilgerran]] J. E. Lloyd called it ‘the rock of Cilgerran, towering high above the wooded gorge of the Teifi’, the perch on which the lords of Emlyn set their castle to hold the land around.[[cite:cb03-lloyd-emlyn]] It stood on the Teifi close to Ceredigion, on the edge of the lands of the princes.[[cite:te2711c-lloyd-nest]]",
        "In 1811 Richard Fenton came to it the best way, down the river by barge on the tide. The hills on either side were thick with trees, broken by rocks and quarries, with cottages, lime-kilns and coracles along the banks. Then, round a bend, ‘the ruined pride of Cilgerran Castle’ rose into view and opened, he wrote, ‘to one of the grandest scenes I ever beheld’.[[cite:cb03-fenton-cilgerran]] Samuel Lewis, writing in 1849, ranked the ruins ‘among the most striking, extensive, and picturesque remains of ancient fortresses in South Wales’.[[cite:cb03-lewis-cilgerran]]",
        "The river was rich, too. When Gerald of Wales came this way in 1188, he wrote that the Teifi had the finest salmon of any river in Wales, with a fishery at Cilgerran, and that a little upstream, at Cenarth, the salmon leapt a waterfall as high as the longest spear.[[cite:ct-gerald-1188,f2c-gerald-beaver]] The Teifi, he added, was the only river in Wales or England that still had beavers.[[cite:f2c-gerald-beaver]]",
        "## Llawddog’s Church and the Old Stone",
        "Long before the castle there was a church here. The parish church of Cilgerran is dedicated to St Llawddog.[[cite:cb03-lewis-cilgerran]] In its churchyard stands an old stone carved in two alphabets. In Latin it reads TRENEGUSSI FILI MACUTRENI HIC IACIT, ‘of Trenegussus son of Macutrenus, here he lies’, and along its edge the same names are cut in ogham.[[cite:st-cilgerran]] Lewis in 1849 could no longer read it, and took it for a Roman gravestone.[[cite:cb03-lewis-cilgerran]] It shows that a family of standing was buried on this hill many centuries before the first castle.",
        "## Gerald of Windsor and Nest",
        "The first castle on the rock was probably a ringwork of earth and timber, raised about 1108 by the Norman Gerald of Windsor.[[cite:g04-cadw-cilgerran]] Gerald had married Nest, the daughter of Rhys ap Tewdwr, the last king of Deheubarth, and through her his family put down deep roots in Dyfed. Their sons William and Maurice took their father’s place, and their daughter Angharad was the mother of Gerald of Wales.[[cite:g04-lloyd-1100]]",
        "Gerald and Nest were staying at a new castle called Cenarth Bychan when, in 1109, Owain ap Cadwgan of Powys came with about fifteen companions by night. They burrowed in under the gate, set the buildings on fire and carried off Nest and her children, while Gerald escaped through a garderobe.[[cite:g04-lloyd-1100]] Lloyd called it ‘a story of passion and daring, which breathes the spirit of the early heroic age’, and noted that Nest later used her influence to have Gerald’s children sent home to their father.[[cite:g50-lloyd2-nest,te2711c-lloyd-nest]]",
        "Where was Cenarth Bychan? The name fell out of use soon afterwards, and Pembroke, Carew and Cilgerran have all been suggested. Lloyd thought the name was chosen in contrast to Cenarth Mawr on the Teifi, and that this favoured Cilgerran, on the same river, close to Ceredigion and later held by Gerald’s descendants.[[cite:te2711c-lloyd-nest]] If he was right, the castle may have stood empty for some years after the fire, ‘and hence, it may be, the change of name’.[[cite:cb03-lloyd-emlyn]]",
        "-> person-nest.html | Nest ferch Rhys ap Tewdwr",
        "## The Lord Rhys Takes Cilgerran",
        "Half a century later the grandson of Rhys ap Tewdwr came for the rock. Rhys ap Gruffudd, the Lord Rhys, prince of Deheubarth, rose in 1164 and won back Ceredigion and Emlyn.[[cite:g07-dwb-rhys]] The Brut says that he attacked the walls of Aberteifi and its castle, broke them down and burned them, ‘and he seized the castle of Cilgerran, and took Robert, son of Stephen, and imprisoned him’.[[cite:ch2-brut-1165,b3f-brut-1165]] Robert fitz Stephen was held prisoner for more than three years.[[cite:b3f-lloyd-1165]]",
        "The lords of Pembroke did not let it go quietly. In the next year, the Brut says, ‘the French from Pembroke and the Flemings came to make a powerful attack upon the castle of Cilgerran; and after many of their men had been killed, they returned home empty handed. And a second time they fought against Cilgerran in vain, without getting the castle.’[[cite:b3f-brut-1166]] Fenton, who knew the ground, wrote that they were driven off after two vigorous assaults ‘with great slaughter’, and that the prince, ‘too well aware of its importance’, made it stronger still.[[cite:cb03-fenton-cilgerran]]",
        "Rhys held Cilgerran for the rest of his life.[[cite:g07-dwb-rhys]] He even showed mercy to his prisoner. In 1168, the Brut says, Robert son of Stephen ‘was released from the prison of the lord Rhys, his friend’, and Diarmait son of Murchadh took him to Ireland.[[cite:g07-brut-1168]] With Cilgerran and Cardigan both in his hands, Rhys held the whole lower Teifi, and at Cardigan in 1176 he held the great gathering of poets and musicians that is remembered as the first eisteddfod.[[cite:g07-dwb-rhys]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, prince of Deheubarth",
        "-> battle-cardigan-and-cilgerran-taken.html | Cardigan and Cilgerran taken, 1165",
        "-> battle-cilgerran-held-twice.html | Cilgerran held twice, 1166",
        "## The Sons of Rhys",
        "When the Lord Rhys died in 1197 his sons fought over his lands. His son Gruffudd won from his brother Maelgwn nearly all Ceredigion, and in 1199 he took the castle of Cilgerran, which commanded the cantref of Emlyn.[[cite:cb03-lloyd-1199]] The Brut puts it simply: ‘Gruffudd, son of Rhys, possessed himself … of the castle of Cilgerran’.[[cite:f12c-brut-1199]] When Gruffudd died in 1201, Maelgwn took the castle back.[[cite:cb03-lloyd-1199]]",
        "The quarrel opened the door to the lords of Pembroke. In 1204, the Brut says, ‘William Marshall came with a vast army to fight against Cilgerran, which he subdued.’[[cite:f12c-brut-1204]] Lloyd wrote that the earl thus made good his claim to the lordship of Emlyn by a successful assault on the castle.[[cite:cb03-lloyd-1199]]",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "## Llywelyn’s Winter Campaign, 1215",
        "Eleven years later the Cymry came back in strength. In December 1215, in the year of Magna Carta, Llywelyn ab Iorwerth led the princes of every part of Wales into the south together, for the first time.[[cite:b3g-lloyd-1215,kw-lloyd-1215]] Carmarthen fell in five days. Kidwelly, Llansteffan, St Clears, Laugharne, Narberth and Newport followed, and the princes crossed into Ceredigion.[[cite:b3g-lloyd-1215]]",
        "At Cardigan the garrison saw that they could not hold the castle and gave it up to Llywelyn on the feast of St Stephen. ‘And the following day, the feast of St. John the Apostle, the castle of Cilgerran was delivered to him.’[[cite:f12c-brut-1215]] The Brut remembered the weather of that campaign as much as the victories: there was gentle peace and fair winter weather, it said, ‘such as had never been seen or heard of before’.[[cite:hw5-bj-1215]] The princes went home ‘happy and joyful with victory’, while the French, the chronicler said, ‘wandered hither and thither like birds in melancholy wise’.[[cite:ay-brut-1215,f23a-lloyd2-1215]]",
        "Early in 1216 Llywelyn called the princes to Aberdyfi and shared out the lands of the south among the heirs of the Lord Rhys, taking nothing for himself. Lloyd called the meeting ‘virtually a Welsh parliament, the first of its kind’. Maelgwn ap Rhys received Emlyn with Cilgerran.[[cite:td2611d-lloyd-aberdyfi,ch3-brut-1216]] Once again the rock above the Teifi was in the hands of a son of the Lord Rhys.",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "-> battle-llywelyns-march-on-the-south.html | Llywelyn’s march on the south, 1215",
        "## The Marshal’s Castle of Stone",
        "The castle we see today was born in 1223. In April of that year William Marshal the younger, Earl of Pembroke, landed near St Davids with an army from Ireland. He took Cardigan and Carmarthen without a fight, regained Emlyn and fortified Cilgerran.[[cite:b3g-lloyd-1223]] Llywelyn sent his son Gruffudd to stop him, and they fought for most of a day near Carmarthen.[[cite:b3g-brut-1223]] Then, the Brut says, ‘the earl repaired the castle of Caermarthen and began to build the castle of Cilgerran’. Soon letters came from the king and the archbishop summoning him to England, and he sailed with a small company, ‘leaving his army at Cilgerran, to carry on the work commenced’.[[cite:f12c-brut-1223]]",
        "So it was the earl’s soldiers who built the stone castle. Cadw describes it as ‘an ornate castle of mortar and stones’ raised on the site.[[cite:g04-cadw-cilgerran]] G. T. Clark counted Cilgerran among the castles of south Wales that seem to have been built all at once in the reign of Henry III, with Manorbier, Grosmont and White Castle. They are enclosures of irregular plan behind a strong curtain wall, with round towers along the wall and a gatehouse between two towers.[[cite:cb03-clark-henry3]]",
        "The plan follows the rock. Fenton saw bastions of different shapes joined by stretches of wall that bend to fit the cliff edge. The inner ward held the keep and the chief rooms, and was more complete than the battered outside led him to expect. An outer ward, with its own bastions, could still be traced by its foundations.[[cite:cb03-fenton-cilgerran,cb03-lewis-cilgerran]] Above them all rise the two great round towers, high over the gorge of the Teifi and the Plysog.[[cite:g04-cadw-cilgerran]] The ways leading from the village to the castle were still called Pumporth, the five gates, in Fenton’s day.[[cite:cb03-fenton-cilgerran]]",
        "-> battle-william-marshal-retakes-cardigan-and-carmarthen.html | William Marshal retakes Cardigan and Carmarthen, 1223",
        "## After the Marshals",
        "The Marshal earls kept Cilgerran with Pembroke. When Earl Gilbert Marshal died after a tournament in June 1241, he held the castles of Chepstow, Usk, Caerleon, Pembroke, Cilgerran, Cardigan and Carmarthen.[[cite:cb03-lloyd-1245]] When the last of the brothers died and their great estates were shared among the heirs, ‘Emlyn, with the castle of Cilgerran, passed to William Cantilupe’.[[cite:cb03-lloyd-1245,cb03-lewis-cilgerran]]",
        "The princes were still close at hand. Maredudd ap Rhys Gryg had built a new castle of Emlyn upstream at Newcastle Emlyn about 1240, and Lloyd showed that its name meant that it was new: the ‘old’ castle of Emlyn was Cilgerran.[[cite:f21a-lloyd2-newcastle]] In September 1258 the Cymry won a fine victory here. Dafydd ap Gruffudd, Maredudd ab Owain and Rhys Fychan were in Emlyn, and a meeting was to be held at Cilgerran with Maredudd ap Rhys and Patrick of Chaworth, lord of Kidwelly. Patrick broke faith and attacked them with all his host on the evening of 4 September. Though taken by surprise and fewer in number, the Cymry met the attack, routed his army, and Patrick of Chaworth was slain.[[cite:kw-lloyd-1258,t3b-lloyd-emlyn1258]]",
        "Thirty years later the castle served as a road for the king’s engineers. In the winter of 1287 to 1288, when Rhys ap Maredudd held Newcastle Emlyn, the great siege engine used at Dryslwyn was hauled to Cardigan by way of St Clears and Cilgerran, with forty oxen and four wagons.[[cite:f21a-morris-emlyn]]",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd",
        "## Tudors and Vaughans",
        "In the fifteenth century Cilgerran belonged to Jasper Tudor, Earl of Pembroke. When Edward IV took the throne, Jasper’s lands in south Wales, Pembroke, Tenby, Emlyn, Cilgerran and Llansteffan, were given in February 1462 to Sir William Herbert of Raglan.[[cite:rg-ev-herbert]] Twenty years later Richard III made Richard Williams constable of Pembroke, Tenby, Manorbier, Haverfordwest and Cilgerran, to hold the coast against Jasper’s nephew, Henry Tudor. It did not help him: on 7 August 1485 Henry came into Milford Haven and landed at Dale.[[cite:pb-evans-1485]]",
        "Under Henry VII, Fenton found, the constable of Cilgerran was William Vaughan, ‘a strenuous adherent of that monarch’. His grandson Rhys Vaughan, ‘styled of Cilgerran’, built a house at Glandyfan nearby and married a daughter of Thomas Phaer, a doctor who had settled at Forest beside Cilgerran. Phaer translated Virgil’s Aeneid into English, and George Owen called him ‘a man honoured for his learninge’.[[cite:cb03-fenton-cilgerran]] Much later the castle, with Pembroke, was held by grant of the crown by the Pryses of Gogerddan.[[cite:cb03-lewis-cilgerran]]",
        "## The Town, the Slate and the River",
        "A little town grew up beside the castle, a single long street running half a mile from the church at one end. It was an old borough, and long after the castle fell into ruin it kept its portreeve, its burgesses and its courts, with fairs on 21 August and 12 November.[[cite:cb03-lewis-cilgerran,cb03-fenton-cilgerran]]",
        "The rock that held up the castle gave the village its living. There were large slate quarries in the parish, worked hard in Lewis’s day, and the Teifi carried the slate down to the sea, for the river was navigable as far as Llechryd bridge.[[cite:cb03-lewis-cilgerran]] When the emigrant ship Albion left Cardigan for the Americas, her ballast was Cilgerran slate from the quarries in the gorge.[[cite:tc10-albion-leaflet]] And on the river below were coracles, the little round boats of the Teifi, which Fenton saw as he came down on the tide.[[cite:cb03-fenton-cilgerran]]",
        "## Turner and the Painters",
        "The gorge, the river and the towers made one of the great views of Wales. The National Trust says the castle has inspired many artists, among them J. M. W. Turner.[[cite:g04-nt-cilgerran]] Fenton wrote of ‘the ruined pride of Cilgerran Castle’, and Lewis of ‘the august ruins of the castle, on the summit of a projecting rock rising precipitously from the brink of the river’.[[cite:cb03-fenton-cilgerran,cb03-lewis-cilgerran]] Fenton’s own account shows why: seen from the river, the castle comes into sight bit by bit, until the whole scene opens at once.[[cite:cb03-fenton-cilgerran]]",
        "## Castell Cilgerran Today",
        "Today the castle is in the care of Cadw, which uses its Welsh name, Castell Cilgerran, in English too.[[cite:g04-cadw-names,g04-cadw-cilgerran]] It is open and unstaffed, with no charge to go in.[[cite:g04-cadw-cilgerran,g04-nt-cilgerran]] A visitor can walk from the village street through the outer ward, cross to the inner ward beneath the great towers, and look down into the gorge where the Teifi still winds towards Cardigan and the sea.[[cite:g04-cadw-cilgerran,cb03-lewis-cilgerran]]",
        "Standing there, it is easy to see why the rock was so fought over: by the Lord Rhys, who won it and held it twice against the lords of Pembroke; by Llywelyn ab Iorwerth, who took it on the feast of St John in that wonderful winter of 1215; and by the princes who beat Patrick of Chaworth below its walls in 1258.[[cite:b3f-brut-1166,f12c-brut-1215,kw-lloyd-1258]]",
        "-> place-cardigan.html | Cardigan Castle, two miles down the river",
        "-> event-the-lord-rhys.html | The Lord Rhys",
    ],
    cy=[
        "Saif Castell Cilgerran ar bentir o graig yn uchel uwchben ceunant coediog Teifi, ychydig dros ddwy filltir i fyny’r afon o Aberteifi. Mae ei ddau dŵr crwn mawr yn edrych i lawr ar y dŵr o glogwyn sy’n disgyn bron yn syth i’r afon.[[cite:g04-cadw-cilgerran,cb03-lewis-cilgerran]] Am gant a hanner o flynyddoedd bu tywysogion Deheubarth ac arglwyddi Penfro yn ymladd am y graig hon. Cipiodd yr Arglwydd Rhys hi a’i dal yn erbyn pawb, ac enillodd Llywelyn ab Iorwerth hi yn ymgyrch aeaf enwocaf hanes Cymru. Yn ddiweddarach denodd ei dyrau uwchben yr afon arlunwyr, Turner yn eu plith.[[cite:ch2-brut-1165,f12c-brut-1215,g04-nt-cilgerran]]",
        "|| Saif | Ar graig uwchben Teifi a’r Plysog, 2¼ milltir o Aberteifi[[cite:g04-cadw-cilgerran,cb03-lewis-cilgerran]]",
        "|| Castell cyntaf | Cylchgaer o 1108 yn ôl pob tebyg, gan Gerallt o Windsor[[cite:g04-cadw-cilgerran]]",
        "|| Castell carreg | Fe’i dechreuwyd yn 1223 gan William Marshal yr ieuengaf[[cite:f12c-brut-1223,g04-cadw-cilgerran]]",
        "|| Enillwyd gan y Cymry | Yr Arglwydd Rhys, 1164; Llywelyn ab Iorwerth, 1215[[cite:ch2-brut-1165,f12c-brut-1215]]",
        "## Craig uwchben Teifi",
        "Mae’r safle’n egluro’r cyfan. Cyferfydd dau ddyffryn dwfn yma, ceunant Teifi a hollt gul nant Plysog, a rhyngddynt ymwthia tafod o graig galed, lechog, bron wedi’i thorri i ffwrdd ar bob ochr.[[cite:g04-cadw-cilgerran,cb03-fenton-cilgerran]] Galwodd J. E. Lloyd hi’n ‘graig Cilgerran, yn codi’n uchel uwchben ceunant coediog Teifi’, y glwyd lle gosododd arglwyddi Emlyn eu castell i ddal y tir o amgylch.[[cite:cb03-lloyd-emlyn]] Safai ar Deifi yn ymyl Ceredigion, ar gyrion tiroedd y tywysogion.[[cite:te2711c-lloyd-nest]]",
        "Yn 1811 daeth Richard Fenton ati yn y ffordd orau, i lawr yr afon mewn bad ar y llanw. Roedd y bryniau o boptu’n drwch o goed, wedi’u torri gan greigiau a chwareli, gyda bythynnod, odynau calch a chyryglau ar hyd y glannau. Yna, rownd tro, cododd ‘balchder adfeiliedig Castell Cilgerran’ i’r golwg ac agor, meddai, ‘i un o’r golygfeydd mwyaf mawreddog a welais erioed’.[[cite:cb03-fenton-cilgerran]] Rhoddodd Samuel Lewis, yn ysgrifennu yn 1849, yr adfeilion ‘ymhlith olion mwyaf trawiadol, helaeth a darluniadwy hen gaerau De Cymru’.[[cite:cb03-lewis-cilgerran]]",
        "Roedd yr afon yn gyfoethog hefyd. Pan ddaeth Gerallt Gymro y ffordd hon yn 1188, ysgrifennodd mai gan Deifi yr oedd yr eogiaid gorau o holl afonydd Cymru, gyda physgodfa yng Nghilgerran, ac y neidiai’r eogiaid, ychydig i fyny’r afon yng Nghenarth, raeadr cyn uched â’r waywffon hiraf.[[cite:ct-gerald-1188,f2c-gerald-beaver]] Teifi, ychwanegodd, oedd yr unig afon yng Nghymru neu Loegr a chanddi afancod o hyd.[[cite:f2c-gerald-beaver]]",
        "## Eglwys Llawddog a’r Hen Garreg",
        "Ymhell cyn y castell roedd eglwys yma. Cysegrwyd eglwys blwyf Cilgerran i Sant Llawddog.[[cite:cb03-lewis-cilgerran]] Yn ei mynwent saif hen garreg wedi’i cherfio mewn dwy wyddor. Yn Lladin darllenir TRENEGUSSI FILI MACUTRENI HIC IACIT, ‘eiddo Trenegussus fab Macutrenus, yma y gorwedd’, ac ar hyd ei hymyl torrwyd yr un enwau mewn ogam.[[cite:st-cilgerran]] Ni allai Lewis ei darllen erbyn 1849, a thybiodd mai carreg fedd Rufeinig oedd hi.[[cite:cb03-lewis-cilgerran]] Mae’n dangos i deulu o bwys gael ei gladdu ar y bryn hwn ganrifoedd lawer cyn y castell cyntaf.",
        "## Gerallt o Windsor a Nest",
        "Cylchgaer o bridd a phren oedd y castell cyntaf ar y graig yn ôl pob tebyg, a godwyd tua 1108 gan y Norman Gerallt o Windsor.[[cite:g04-cadw-cilgerran]] Roedd Gerallt wedi priodi Nest, merch Rhys ap Tewdwr, brenin olaf Deheubarth, a thrwyddi hi gwreiddiodd ei deulu’n ddwfn yn Nyfed. Cymerodd eu meibion William a Maurice le eu tad, a’u merch Angharad oedd mam Gerallt Gymro.[[cite:g04-lloyd-1100]]",
        "Roedd Gerallt a Nest yn aros mewn castell newydd o’r enw Cenarth Bychan pan ddaeth Owain ap Cadwgan o Bowys, yn 1109, gyda thua phymtheg o gyfeillion liw nos. Turiasant i mewn dan y porth, rhoi’r adeiladau ar dân a chludo Nest a’i phlant ymaith, tra dihangodd Gerallt drwy dŷ bach.[[cite:g04-lloyd-1100]] Galwodd Lloyd hi’n ‘stori o angerdd a beiddgarwch, sy’n anadlu ysbryd yr oes arwrol gynnar’, a nododd i Nest ddefnyddio’i dylanwad wedyn i sicrhau bod plant Gerallt yn cael eu hanfon adref at eu tad.[[cite:g50-lloyd2-nest,te2711c-lloyd-nest]]",
        "Ble roedd Cenarth Bychan? Aeth yr enw o arfer yn fuan wedyn, ac awgrymwyd Penfro, Caeriw a Chilgerran. Tybiai Lloyd i’r enw gael ei ddewis mewn cyferbyniad â Chenarth Mawr ar Deifi, a bod hynny’n ffafrio Cilgerran, ar yr un afon, yn ymyl Ceredigion ac yn eiddo i ddisgynyddion Gerallt yn ddiweddarach.[[cite:te2711c-lloyd-nest]] Os oedd yn iawn, efallai i’r castell sefyll yn wag am rai blynyddoedd wedi’r tân, ‘ac felly, efallai, y newid enw’.[[cite:cb03-lloyd-emlyn]]",
        "-> person-nest.html | Nest ferch Rhys ap Tewdwr",
        "## Yr Arglwydd Rhys yn Cipio Cilgerran",
        "Hanner canrif yn ddiweddarach daeth ŵyr Rhys ap Tewdwr am y graig. Cododd Rhys ap Gruffudd, yr Arglwydd Rhys, tywysog Deheubarth, yn 1164 ac adennill Ceredigion ac Emlyn.[[cite:g07-dwb-rhys]] Dywed y Brut iddo ymosod ar furiau Aberteifi a’i chastell, eu torri a’u llosgi, ‘ac achub castell Kil Gerran a orug, a dala Robert vab Ystefyn a’i garcharu’.[[cite:ch2-brut-1165,b3f-brut-1165]] Cadwyd Robert fitz Stephen yn garcharor am fwy na thair blynedd.[[cite:b3f-lloyd-1165]]",
        "Ni adawodd arglwyddi Penfro iddo fynd yn dawel. Y flwyddyn ganlynol, medd y Brut, daeth ‘y Ffrancod o Benfro a’r Fflemiaid i ymosod yn nerthol ar gastell Cilgerran; ac wedi lladd llawer o’u gwŷr, aethant adref yn waglaw. Ac eilwaith yr ymladdasant yn erbyn Cilgerran yn ofer, heb gael y castell.’[[cite:b3f-brut-1166]] Ysgrifennodd Fenton, a adwaenai’r tir, iddynt gael eu gyrru ymaith wedi dau ymosodiad egnïol ‘gyda lladdfa fawr’, ac i’r tywysog, ‘yn rhy ymwybodol o’i bwysigrwydd’, ei wneud yn gryfach fyth.[[cite:cb03-fenton-cilgerran]]",
        "Daliodd Rhys Gilgerran am weddill ei oes.[[cite:g07-dwb-rhys]] Dangosodd drugaredd hyd yn oed i’w garcharor. Yn 1168, medd y Brut, ‘rhyddhawyd Robert fab Ystyffan o garchar yr arglwydd Rhys, ei gyfaill’, ac aeth Diarmait fab Murchadh ag ef gydag ef i Iwerddon.[[cite:g07-brut-1168]] Â Chilgerran ac Aberteifi ill dau yn ei ddwylo, daliai Rhys holl Deifi isaf, ac yn Aberteifi yn 1176 cynhaliodd yr ŵyl fawr o feirdd a cherddorion a gofir fel yr eisteddfod gyntaf.[[cite:g07-dwb-rhys]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, tywysog Deheubarth",
        "-> battle-cardigan-and-cilgerran-taken.html | Cipio Aberteifi a Chilgerran, 1165",
        "-> battle-cilgerran-held-twice.html | Dal Cilgerran ddwywaith, 1166",
        "## Meibion Rhys",
        "Pan fu farw’r Arglwydd Rhys yn 1197 ymladdodd ei feibion am ei diroedd. Enillodd ei fab Gruffudd bron holl Geredigion oddi ar ei frawd Maelgwn, ac yn 1199 cipiodd gastell Cilgerran, a reolai gantref Emlyn.[[cite:cb03-lloyd-1199]] Mae’r Brut yn ei ddweud yn syml: ‘Ac yna y goresgynnawd Gruffud ab Rys … gastell Kil Gerran’.[[cite:f12c-brut-1199]] Pan fu farw Gruffudd yn 1201, cymerodd Maelgwn y castell yn ôl.[[cite:cb03-lloyd-1199]]",
        "Agorodd y ffrae y drws i arglwyddi Penfro. Yn 1204, medd y Brut, ‘daeth William Marshal â llu dirfawr i ymladd yn erbyn Cilgerran, a’i ddarostwng’.[[cite:f12c-brut-1204]] Ysgrifennodd Lloyd i’r iarll felly brofi ei hawl i arglwyddiaeth Emlyn drwy ymosod yn llwyddiannus ar y castell.[[cite:cb03-lloyd-1199]]",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "## Ymgyrch Aeaf Llywelyn, 1215",
        "Un mlynedd ar ddeg yn ddiweddarach daeth y Cymry yn ôl yn gryf. Ym mis Rhagfyr 1215, blwyddyn y Magna Carta, arweiniodd Llywelyn ab Iorwerth dywysogion pob rhan o Gymru i’r de gyda’i gilydd, am y tro cyntaf.[[cite:b3g-lloyd-1215,kw-lloyd-1215]] Syrthiodd Caerfyrddin mewn pum niwrnod. Dilynodd Cydweli, Llansteffan, Sanclêr, Talacharn, Arberth a Threfdraeth, a chroesodd y tywysogion i Geredigion.[[cite:b3g-lloyd-1215]]",
        "Yn Aberteifi gwelodd y garsiwn na allent ddal y castell a’i ildio i Lywelyn ar ŵyl San Steffan. ‘A thrannoeth duw gwyl Ieuan ebostol y rodet castell Kil Gerran idaw.’[[cite:f12c-brut-1215]] Cofiai’r Brut dywydd yr ymgyrch honno gymaint â’r buddugoliaethau: bu ‘araf hedwch, a thegwch hinon y gayaf’, meddai, y fath na welwyd ac na chlywyd erioed o’r blaen.[[cite:hw5-bj-1215]] Aeth y tywysogion adref ‘yn llawen a hyfryd o fuddugoliaeth’, tra crwydrai’r Ffrancod, medd y croniclwr, ‘yma a thraw fel adar mewn tristwch’.[[cite:ay-brut-1215,f23a-lloyd2-1215]]",
        "Yn gynnar yn 1216 galwodd Llywelyn y tywysogion i Aberdyfi a rhannu tiroedd y de rhwng etifeddion yr Arglwydd Rhys, heb gymryd dim iddo’i hun. Galwodd Lloyd y cyfarfod ‘bron yn senedd Gymreig, y gyntaf o’i bath’. Cafodd Maelgwn ap Rhys Emlyn gyda Chilgerran.[[cite:td2611d-lloyd-aberdyfi,ch3-brut-1216]] Unwaith eto roedd y graig uwchben Teifi yn nwylo un o feibion yr Arglwydd Rhys.",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "-> battle-llywelyns-march-on-the-south.html | Ymdaith Llywelyn ar y de, 1215",
        "## Castell Carreg y Marshal",
        "Ganwyd y castell a welwn heddiw yn 1223. Ym mis Ebrill y flwyddyn honno glaniodd William Marshal yr ieuengaf, Iarll Penfro, ger Tyddewi gyda byddin o Iwerddon. Cipiodd Aberteifi a Chaerfyrddin heb frwydr, adennill Emlyn a chadarnhau Cilgerran.[[cite:b3g-lloyd-1223]] Anfonodd Llywelyn ei fab Gruffudd i’w atal, a buont yn ymladd am y rhan fwyaf o ddiwrnod ger Caerfyrddin.[[cite:b3g-brut-1223]] Yna, medd y Brut, ‘atgyweiriodd yr iarll gastell Caerfyrddin a dechrau codi castell Cilgerran’. Cyn hir daeth llythyrau oddi wrth y brenin a’r archesgob yn ei wysio i Loegr, a hwyliodd gyda mintai fechan, ‘gan adael ei fyddin yng Nghilgerran i barhau’r gwaith a ddechreuwyd’.[[cite:f12c-brut-1223]]",
        "Felly milwyr yr iarll a gododd y castell carreg. Mae Cadw yn ei ddisgrifio fel ‘castell addurnedig o forter a cherrig’ a godwyd ar y safle.[[cite:g04-cadw-cilgerran]] Rhoddodd G. T. Clark Gilgerran ymhlith cestyll de Cymru yr ymddengys iddynt gael eu codi ar unwaith yn nheyrnasiad Harri III, gyda Maenorbŷr, y Grysmwnt a’r Castell Gwyn. Clostiroedd o gynllun afreolaidd ydynt y tu ôl i lenfur cryf, â thyrau crwn ar hyd y mur a phorthdy rhwng dau dŵr.[[cite:cb03-clark-henry3]]",
        "Mae’r cynllun yn dilyn y graig. Gwelodd Fenton dyrau o wahanol siapiau wedi’u cysylltu gan ddarnau o fur sy’n plygu i ffitio ymyl y clogwyn. Daliai’r ward fewnol y gorthwr a’r prif ystafelloedd, ac roedd yn fwy cyflawn nag y disgwyliai o’r tu allan drylliedig. Gellid olrhain ward allanol, â’i thyrau ei hun, wrth ei sylfeini o hyd.[[cite:cb03-fenton-cilgerran,cb03-lewis-cilgerran]] Uwchlaw’r cyfan cyfyd y ddau dŵr crwn mawr, yn uchel dros geunant Teifi a’r Plysog.[[cite:g04-cadw-cilgerran]] Gelwid y ffyrdd o’r pentref at y castell yn Bumporth, y pum porth, yn nyddiau Fenton o hyd.[[cite:cb03-fenton-cilgerran]]",
        "-> battle-william-marshal-retakes-cardigan-and-carmarthen.html | William Marshal yn adennill Aberteifi a Chaerfyrddin, 1223",
        "## Wedi’r Marshaliaid",
        "Cadwodd ieirll y Marshal Gilgerran gyda Phenfro. Pan fu farw’r Iarll Gilbert Marshal wedi twrnamaint ym Mehefin 1241, daliai gestyll Cas-gwent, Brynbuga, Caerllion, Penfro, Cilgerran, Aberteifi a Chaerfyrddin.[[cite:cb03-lloyd-1245]] Pan fu farw’r olaf o’r brodyr a rhannu eu stadau mawr rhwng yr etifeddion, ‘aeth Emlyn, gyda chastell Cilgerran, i William Cantilupe’.[[cite:cb03-lloyd-1245,cb03-lewis-cilgerran]]",
        "Roedd y tywysogion yn agos o hyd. Roedd Maredudd ap Rhys Gryg wedi codi castell newydd Emlyn i fyny’r afon yng Nghastellnewydd Emlyn tua 1240, a dangosodd Lloyd fod ei enw’n golygu ei fod yn newydd: Cilgerran oedd ‘hen’ gastell Emlyn.[[cite:f21a-lloyd2-newcastle]] Ym mis Medi 1258 enillodd y Cymry fuddugoliaeth wych yma. Roedd Dafydd ap Gruffudd, Maredudd ab Owain a Rhys Fychan yn Emlyn, ac roedd cyfarfod i’w gynnal yng Nghilgerran gyda Maredudd ap Rhys a Patrick o Chaworth, arglwydd Cydweli. Torrodd Patrick ei air ac ymosod arnynt â’i holl lu ar noswaith 4 Medi. Er eu dal yn ddirybudd a hwythau’n llai o nifer, wynebodd y Cymry’r ymosodiad, chwalu ei fyddin, a lladdwyd Patrick o Chaworth.[[cite:kw-lloyd-1258,t3b-lloyd-emlyn1258]]",
        "Ddeng mlynedd ar hugain yn ddiweddarach bu’r castell yn ffordd i beirianwyr y brenin. Yng ngaeaf 1287 i 1288, pan ddaliai Rhys ap Maredudd Gastellnewydd Emlyn, llusgwyd y peiriant gwarchae mawr a ddefnyddiwyd yn Nryslwyn i Aberteifi drwy Sanclêr a Chilgerran, gyda deugain o ychen a phedair wagen.[[cite:f21a-morris-emlyn]]",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd",
        "## Tuduriaid a Fychaniaid",
        "Yn y bymthegfed ganrif roedd Cilgerran yn eiddo i Siasbar Tudur, Iarll Penfro. Pan gipiodd Edward IV yr orsedd, rhoddwyd tiroedd Siasbar yn ne Cymru, Penfro, Dinbych-y-pysgod, Emlyn, Cilgerran a Llansteffan, ym mis Chwefror 1462 i Syr William Herbert o Raglan.[[cite:rg-ev-herbert]] Ugain mlynedd yn ddiweddarach gwnaeth Rhisiart III Richard Williams yn gwnstabl Penfro, Dinbych-y-pysgod, Maenorbŷr, Hwlffordd a Chilgerran, i ddal yr arfordir yn erbyn nai Siasbar, Harri Tudur. Ni fu o help iddo: ar 7 Awst 1485 daeth Harri i mewn i Aberdaugleddau a glanio yn Dale.[[cite:pb-evans-1485]]",
        "Dan Harri VII, cafodd Fenton, cwnstabl Cilgerran oedd William Vaughan, ‘cefnogwr dygn i’r brenin hwnnw’. Cododd ei ŵyr Rhys Vaughan, ‘o Gilgerran’, dŷ yng Nglandyfan gerllaw a phriodi merch i Thomas Phaer, meddyg a ymsefydlodd yn Forest wrth ymyl Cilgerran. Cyfieithodd Phaer Aeneid Fyrsil i’r Saesneg, a galwodd George Owen ef yn ‘ŵr a anrhydeddwyd am ei ddysg’.[[cite:cb03-fenton-cilgerran]] Yn llawer diweddarach daliwyd y castell, gyda Phenfro, trwy rodd y Goron gan deulu Pryse Gogerddan.[[cite:cb03-lewis-cilgerran]]",
        "## Y Dref, y Llechi a’r Afon",
        "Tyfodd tref fach wrth ymyl y castell, un stryd hir yn rhedeg hanner milltir o’r eglwys ar un pen. Hen fwrdeistref oedd hi, ac ymhell wedi i’r castell fynd yn adfail cadwodd ei phortreeve, ei bwrdeisiaid a’i llysoedd, gyda ffeiriau ar 21 Awst a 12 Tachwedd.[[cite:cb03-lewis-cilgerran,cb03-fenton-cilgerran]]",
        "Rhoddodd y graig a gynhaliai’r castell fywoliaeth i’r pentref. Roedd chwareli llechi mawr yn y plwyf, a weithid yn galed yn nyddiau Lewis, a chludai Teifi y llechi i lawr i’r môr, gan fod yr afon yn fordwyol hyd bont Llechryd.[[cite:cb03-lewis-cilgerran]] Pan adawodd y llong ymfudwyr Albion Aberteifi am yr Amerig, llechi Cilgerran o’r chwareli yn y ceunant oedd ei balast.[[cite:tc10-albion-leaflet]] Ac ar yr afon islaw roedd cyryglau, cychod bach crwn Teifi, a welodd Fenton wrth ddod i lawr ar y llanw.[[cite:cb03-fenton-cilgerran]]",
        "## Turner a’r Arlunwyr",
        "Gwnâi’r ceunant, yr afon a’r tyrau un o olygfeydd mawr Cymru. Dywed yr Ymddiriedolaeth Genedlaethol i’r castell ysbrydoli llawer o arlunwyr, yn eu plith J. M. W. Turner.[[cite:g04-nt-cilgerran]] Ysgrifennodd Fenton am ‘falchder adfeiliedig Castell Cilgerran’, a Lewis am ‘adfeilion urddasol y castell, ar gopa craig sy’n ymwthio ac yn codi’n serth o fin yr afon’.[[cite:cb03-fenton-cilgerran,cb03-lewis-cilgerran]] Mae hanes Fenton ei hun yn dangos pam: o’r afon daw’r castell i’r golwg fesul tipyn, nes i’r olygfa gyfan agor ar unwaith.[[cite:cb03-fenton-cilgerran]]",
        "## Castell Cilgerran Heddiw",
        "Heddiw mae’r castell yng ngofal Cadw, sy’n defnyddio’i enw Cymraeg, Castell Cilgerran, yn Saesneg hefyd.[[cite:g04-cadw-names,g04-cadw-cilgerran]] Mae ar agor heb staff, a dim tâl i fynd i mewn.[[cite:g04-cadw-cilgerran,g04-nt-cilgerran]] Gall ymwelydd gerdded o stryd y pentref drwy’r ward allanol, croesi i’r ward fewnol dan y tyrau mawr, ac edrych i lawr i’r ceunant lle mae Teifi’n dal i ddolennu tuag Aberteifi a’r môr.[[cite:g04-cadw-cilgerran,cb03-lewis-cilgerran]]",
        "O sefyll yno, hawdd gweld pam yr ymladdwyd cymaint am y graig: gan yr Arglwydd Rhys, a’i henillodd a’i dal ddwywaith yn erbyn arglwyddi Penfro; gan Lywelyn ab Iorwerth, a’i cipiodd ar ŵyl Sant Ioan yn y gaeaf rhyfeddol hwnnw yn 1215; a chan y tywysogion a drechodd Patrick o Chaworth islaw ei muriau yn 1258.[[cite:b3f-brut-1166,f12c-brut-1215,kw-lloyd-1258]]",
        "-> place-cardigan.html | Castell Aberteifi, ddwy filltir i lawr yr afon",
        "-> event-the-lord-rhys.html | Yr Arglwydd Rhys",
    ])

# =====================================================================================================================
LONG["deganwy"] = dict(
    en=[
        "Degannwy is a rock with two peaks at the mouth of the Conwy, looking across the estuary to Conwy town and out to the open sea. On these twin hills Maelgwn Gwynedd, king of Gwynedd, held his court in the sixth century, and from his day to the days of Llywelyn ap Gruffudd the rock was a stronghold of the rulers of Gwynedd.[[cite:lp-deganwy-coflein,g05-coflein-deganwy,ps-maelgwn,g05-cadw-deganwy]] Norman lords, King John and Henry III all tried to make it their own, and each time the Cymry took it back. The last to win it was Llywelyn ap Gruffudd, Prince of Wales, in 1263.[[cite:b3g-lloyd-1263,b3g-brut-1263]]",
        "|| Royal seat | Of Maelgwn Gwynedd, 6th century[[cite:lp-deganwy-coflein,ps-maelgwn]]",
        "|| Site | Two steep hills over the Conwy estuary[[cite:g05-cadw-deganwy]]",
        "|| Built in stone | By Llywelyn ab Iorwerth from about 1213; by Henry III, 1245–54[[cite:g05-cadw-deganwy]]",
        "|| Last taken | By Llywelyn ap Gruffudd, 28 September 1263[[cite:b3g-lloyd-1263]]",
        "|| Listed | Grade II*[[cite:lp-deganwy-coflein,g05-cadw-deganwy]]",
        "## Two Hills by the Conwy",
        "The rock stands on the Creuddyn peninsula, between the Great Orme and the river. Its two steep summits give a wide view over the Conwy estuary, and Samuel Lewis wrote in 1849 that the heights commanded one of the chief passes into Eryri.[[cite:g05-cadw-deganwy,f16b-lewis-eglwysrhos]] Whoever held Degannwy could watch every ship that came into the river and every army that came along the coast. That is why the rock was fought over for more than seven hundred years.",
        "The name is old. The fortress on the twin peaks was Arx Decantorum, the stronghold of the Decantae.[[cite:g05-coflein-deganwy]] Later writers called the castle Castrum de Gannoc, and in Welsh it is Degannwy.[[cite:g05-coflein-deganwy]] Even the name of the land below, Y Fardre, points, the Royal Commission thinks, to a settlement of bondmen tied to a royal court.[[cite:lp-deganwy-coflein]]",
        "## The Oldest Stronghold",
        "From 1961 to 1966 the archaeologist Leslie Alcock dug on the two hills. He found signs of a stronghold of later prehistoric times on the western peak, and Roman things of the first to the third centuries, so people lived on the rock long before any castle stood there.[[cite:g05-coflein-deganwy,lp-deganwy-coflein]] The Gwynedd Archaeological Trust adds that some of the Roman pottery may show people on the hill in the very last Roman years and after them, from the fourth century into the fifth, and that Alcock found traces of early medieval buildings beneath the later castle, above all on the western hill.[[cite:hf-gat-deganwy]]",
        "The most telling finds were among the smallest. On the western summit, the very spot that tradition gives to the court of Maelgwn, Alcock picked up about a dozen sherds of pottery brought by sea from the Mediterranean in the 400s and 500s.[[cite:dv-alcock-deg]] So the oldest finds and the oldest tradition meet on the same summit.",
        "## Maelgwn Gwynedd, King of Gwynedd",
        "Maelgwn ruled Gwynedd in the second quarter of the sixth century. He was the son of Cadwallon Lawhir and the great-grandson of Cunedda, and his kingdom took in most of north-west Wales with Môn. Tradition gives him a favourite stronghold at Degannwy.[[cite:ps-maelgwn]] Lewis heard it said that Caswallon Lawhir built the place about AD 550 and left his son Maelgwn there.[[cite:f16b-lewis-eglwysrhos]]",
        "Maelgwn was tall, and was remembered as Maelgwn Hir. He was a strong leader and generous by nature, and he excelled most of the rulers of his day in power.[[cite:ps-maelgwn]] Even Gildas, who wrote sternly of the kings of Britain, called him ‘the island dragon’, ‘superior to almost all the kings of Britain’ and ‘more liberal in giving’.[[cite:sa-gildas-kings]] For a time Maelgwn became a monk and studied under ‘the refined teacher of almost the whole of Britain’, generally taken to be Illtud.[[cite:ps-maelgwn,sa-gildas-kings]] The lives of the saints tell of the privileges he gave to their churches, among them lands at Llangurig, granted free of rent to King or Bishop for ever.[[cite:ps-maelgwn,g62-lbs-curig-grant]]",
        "Gildas also says that Maelgwn’s praises were sung by minstrels at his court, and this, the Dictionary of Welsh Biography notes, points to his court bards and his care for the native song of the Cymry.[[cite:ps-maelgwn]] The hall on the western summit of Degannwy was a place of poetry.",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd, king of Gwynedd",
        "## Taliesin at Maelgwn’s Court",
        "The most famous story of Degannwy is told in Hanes Taliesin. Elffin son of Gwyddno came to the Christmas court of his uncle Maelgwn Gwynedd in the castle of Dyganwy, and boasted that his own bard was wiser than all the king’s bards. For that he was thrown into a tower of the castle.[[cite:g24-mj-taliesin]]",
        "Then the young poet Taliesin came to set him free. He sang that Elffin was ‘secured by thirteen locks’, and that he himself would seek ‘the Chair of the fortress of Teganwy’. He silenced the king’s bards, and as he sang a mighty storm arose, until the king had Elffin brought out of his dungeon and set before Taliesin.[[cite:g24-mj-taliesin]] Elffin son of Gwyddno is named in Bonedd Gwŷr y Gogledd, the descent of the men of the North, and one version sets the weir where Elffin found the baby Taliesin on the Conwy near the sea.[[cite:g65-wcd-elffin]]",
        "-> legend-taliesin.html | Hanes Taliesin",
        "-> person-taliesin.html | Taliesin",
        "-> person-elffin.html | Elffin ap Gwyddno",
        "## The King’s Long Sleep",
        "Maelgwn died in a great plague about 547.[[cite:ps-maelgwn]] By an old Welsh saying he fell into his ‘long sleep in the court of Rhos’, the land just below Degannwy.[[cite:ps-maelgwn]] Another tradition gives his resting place as Ynys Seiriol, off the eastern tip of Môn, the island of his friend Seiriol.[[cite:g62-lbs-seiriol]] His son Rhun, remembered as Rhun Hir, tall and huge of frame, ruled north-west Wales after him and once led an army as far as the river Forth.[[cite:ps-rhun]]",
        "-> event-maelgwn-and-the-yellow-plague.html | Maelgwn and the yellow plague",
        "-> person-rhun-ap-maelgwn.html | Rhun ap Maelgwn",
        "## The Royal Manor of Creuddyn",
        "The rock stayed at the heart of the kingdom. J. E. Lloyd put Degannwy first among all the places of the cantref of Rhos: it was the royal manor of Creuddyn, bound by tradition to the rule of Maelgwn, known to have been a stronghold in the ninth century, and it kept that rank until Edward I built Conwy across the river.[[cite:b3b-lloyd-gwynedd]] Lewis wrote that the kings after Maelgwn lived either at Degannwy or at Caer Seiont by Caernarfon.[[cite:f16b-lewis-eglwysrhos]]",
        "In AD 812 the old fortress was burned when lightning struck it.[[cite:lp-deganwy-coflein]] Ten years later, in AD 822, the Annals of Wales record that ‘the fortress of Degannwy is destroyed by the Saxons’.[[cite:b3b-ac-mercia]] But the rock was never forgotten, and its story goes on.",
        "-> battle-the-fall-of-degannwy.html | The fall of Degannwy, AD 822",
        "## Robert of Rhuddlan under the Great Orme",
        "The Normans saw the worth of the rock as soon as they reached the Conwy. Robert of Rhuddlan seized Rhos and Rhufoniog, and at Degannwy, on the site of the ancient British fortress, he raised a new castle that was meant, in Lloyd’s words, to be the starting-point of the conquest of Gwynedd.[[cite:g24-lloyd-degannwy]]",
        "It became instead the place of his fall. On 3 July 1093 Robert was taking his midday sleep in the castle when ships of the Cymry were beached below the Great Orme. He hurried down to the shore and was slain there.[[cite:g24-lloyd-degannwy]] Lewis tells it as the deed of Gruffudd ap Cynan, who came into the Conwy with three ships, and says that Robert came down to meet them with a single soldier and was overwhelmed.[[cite:f16b-lewis-eglwysrhos]] In the great rising of the next year, every castle the Normans had built west of the Conwy was taken.[[cite:g11-lloyd-struggle,f17a-lloyd2-1094]]",
        "A century later the rock looked down on one of the great journeys of Welsh history. In 1188 Gerald of Wales, riding round Wales to preach the crusade, crossed the Conwy ‘under Deganwy’ and went on to Rhuddlan, where Dafydd, the eldest son of Owain Gwynedd, entertained the travellers handsomely that night.[[cite:rh-gerald-1188]]",
        "## Llywelyn ab Iorwerth Holds the Rock",
        "In the time of Llywelyn ab Iorwerth the rock became the prize between the prince and the king of England. In 1211 King John marched into Gwynedd and came with his army to the castle of Degannwy, but Llywelyn had moved his people and their goods into the mountains of Eryri. The Brut says the English army was in such want that an egg was sold for a penny halfpenny and horse flesh was a feast to them, and about Whitsun the king went back to England ‘with his errand imperfect’.[[cite:b3f-brut-1211]] He came again that August, crossed the Conwy and forced a hard peace, but the castles he left in Gwynedd did not stay his for long.[[cite:b3f-brut-1211,tb26-lloyd-1211]]",
        "In 1212 Llywelyn and the princes of Wales rose together and won back every castle the king had made in Gwynedd except Degannwy and Rhuddlan.[[cite:b3f-brut-1212]] Early in 1213 those two fell as well, and Lloyd wrote that their capture ‘filled to the full Llywelyn’s cup of triumph’.[[cite:tb26-lloyd-1213]]",
        "Then the prince built at Degannwy in stone. The oldest masonry still standing, the revetment on the north side, is his work of about 1213.[[cite:g05-cadw-deganwy]] In 1965 the diggers found in a pile of rubble a carved crowned head from this time. It once adorned the hall or the chapel of the castle, and it may show Llywelyn himself.[[cite:g05-museum-deganwyhead]] It is now in the collections of National Museum Wales, a face from the court of a Welsh prince.[[cite:g05-museum-deganwyhead]]",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "## Dafydd Razes the Castle, 1241",
        "Llywelyn’s son Dafydd ap Llywelyn faced Henry III in 1241. The king led his army by Chester into Tegeingl, and to meet him Dafydd made ready, among other things by razing Degannwy to the ground, so that the king could not use it.[[cite:g79-lloyd-degannwy1241]] Better a bare rock than a royal fortress on the threshold of Gwynedd.",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn",
        "## Henry III’s Castle and Borough",
        "Four years later Henry III came back to the same rock to build a great fortress. He came to Chester on 13 August 1245 and camped at Degannwy on the 26th, and he stayed two months building, under constant attack from the Cymry. A letter from his camp, kept by the chronicler Matthew Paris, says his men lived ‘in houses of linen’ and had no winter clothes.[[cite:b3g-lloyd-1245]]",
        "The defenders of Gwynedd had their own victories in that siege. An Irish ship bringing sixty casks of wine to the king’s camp ran aground on the Welsh side of the estuary, and for a whole day the two sides fought over her; in the end most of the wine was carried off by the Cymry.[[cite:b3g-lloyd-1245]] A band of the king’s men crossed the river and plundered the abbey of Aberconwy, and the Cymry came down from the mountains and fell on them as they went away laden with spoil, driving many into the river.[[cite:g23-lewis-conwy]] On 26 October the king went home. The Brut says he left knights in the castle and a great number of his army dead and unburied.[[cite:b3g-lloyd-1245,b3g-brut-1244]]",
        "Yet the castle and the little borough beside it, built between 1245 and 1250, were strong.[[cite:lp-deganwy-coflein]] The ruins we see today are mostly this work: the main court on the western crag, about 60 metres across, with at least one great round tower; Mansel’s Tower on the eastern crag; and between them ramparts and a gatehouse with twin towers.[[cite:lp-deganwy-coflein]] When Henry gave his son Edward an estate fit for an heir, it included Wales, the Middle Country with Diserth and Degannwy, and much more besides.[[cite:cb03-lloyd-1254]]",
        "-> battle-degannwy.html | Degannwy, 1245",
        "## Llywelyn ap Gruffudd and the Four Cantrefs",
        "In the summer of 1256 Edward, the king’s son, came to see his castles of Diserth and Degannwy. When he had gone, the men of the Four Cantrefs rose and called on Llywelyn ap Gruffudd. The prince crossed the Conwy and within one week had brought Gwynedd back to its old bounds, leaving the two castles like islands in purely Welsh country.[[cite:f16a-lloyd2-1257]]",
        "When Henry came the next year, the Cymry moved their women, children and cattle into the safety of Eryri, ploughed up the meadows, destroyed the mills, broke the bridges and dug holes in the fords. On 19 August 1257 the king set out from Chester and relieved the two castles with ships of the Cinque Ports, but went no further, with Llywelyn hanging on the skirts of his army. Lloyd called it ‘the king’s last invasion of Wales and the most unprofitable’.[[cite:f16a-lloyd2-1257]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## The Fall of 1263",
        "The end came in the summer of the barons’ war. In April 1263 Edward led a force into north Wales but could do no more than bring a little relief to the hard-pressed garrisons of Diserth and Degannwy. When the barons rose against the king, Llywelyn drew close to them. He besieged Diserth from about the start of July and took it by storm on 4 August.[[cite:b3g-lloyd-1263]]",
        "A truce to save Degannwy was agreed but never kept. On 28 September 1263 the garrison, starved to the last, threw open its gates, ‘and not a foot of land remained to Edward any longer in North Wales’.[[cite:b3g-lloyd-1263]] The Brut says simply that Llywelyn then destroyed the castles in Gwynedd within his lands, ‘Deganwy a Chaer Faelan’.[[cite:b3g-brut-1263]] The Royal Commission says the castle was systematically destroyed.[[cite:g05-coflein-deganwy]] It was never rebuilt.",
        "## The Castle across the Water",
        "Twenty years later Edward came back as king, and he chose the other bank. In 1283 he moved the monks of Aberconwy up the valley to Maenan, ‘wishing to make Wales more secure than before’, as their own chronicle says, and built his castle and town on their ground.[[cite:cw-register,g23-lewis-conwy]] He chose not to rebuild Degannwy.[[cite:g05-cadw-deganwy]] Conwy was built between 1283 and 1287 and, like all his great castles in Wales, stood on the shore so that it could be supplied by boat.[[cite:g16-coflein-conwy]] Only then, Lloyd wrote, was the old rock eclipsed.[[cite:b3b-lloyd-gwynedd]]",
        "The story of the estuary went on. In 1401 the castle and town of Conwy were taken by the followers of Owain Glyndŵr.[[cite:g16-coflein-conwy]] From the eighteenth century the river drew artists such as Paul Sandby, and Telford’s bridge and the railway from Chester to Holyhead brought ever more visitors along the shore beneath the old rock.[[cite:g16-coflein-conwy]]",
        "-> place-conwy.html | Conwy Castle, across the river",
        "-> place-hendre-waelod-and-llety-r-filiast.html | The burial chambers of Hendre Waelod and Llety’r Filiast",
        "## Degannwy Today",
        "Today shattered walls crown the two crags, Mansel’s Tower on the eastern one and the main court on the western, and the castle is listed Grade II*.[[cite:lp-deganwy-coflein,g05-cadw-deganwy]] The oldest stonework still standing is Llywelyn ab Iorwerth’s, on the north side.[[cite:g05-cadw-deganwy]] Lewis praised the view from nearby Gloddaeth, a hall of the Mostyns built in Elizabeth’s reign, over Conwy, Moel Siabod, the Carneddau, the Great Orme and Penmaen-mawr.[[cite:f16b-lewis-eglwysrhos]]",
        "Paths from the town still lead up to the twin summits. From there a visitor sees what Maelgwn saw: the river mouth, the mountains of Eryri, and the sea where the ships of the Cymry once came in under the Great Orme.[[cite:g05-cadw-deganwy,g24-lloyd-degannwy]] For seven hundred years it was a place of kings, poets and princes.",
        "-> place-rhuddlan.html | Rhuddlan Castle",
        "-> place-penmon.html | Penmon and Ynys Seiriol",
    ],
    cy=[
        "Craig â dau gopa yw Degannwy wrth aber Conwy, yn edrych dros yr aber at dref Conwy ac allan i’r môr mawr. Ar y ddau fryn hyn cadwai Maelgwn Gwynedd, brenin Gwynedd, ei lys yn y chweched ganrif, ac o’i ddydd ef hyd ddyddiau Llywelyn ap Gruffudd bu’r graig yn gadarnle i reolwyr Gwynedd.[[cite:lp-deganwy-coflein,g05-coflein-deganwy,ps-maelgwn,g05-cadw-deganwy]] Ceisiodd arglwyddi Normanaidd, y Brenin John a Harri III i gyd ei gwneud yn eiddo iddynt, a phob tro cymerodd y Cymry hi’n ôl. Yr olaf i’w hennill oedd Llywelyn ap Gruffudd, Tywysog Cymru, yn 1263.[[cite:b3g-lloyd-1263,b3g-brut-1263]]",
        "|| Llys brenhinol | Maelgwn Gwynedd, 6ed ganrif[[cite:lp-deganwy-coflein,ps-maelgwn]]",
        "|| Safle | Dau fryn serth uwchben aber Conwy[[cite:g05-cadw-deganwy]]",
        "|| Codwyd mewn carreg | Gan Lywelyn ab Iorwerth o tua 1213; gan Harri III, 1245–54[[cite:g05-cadw-deganwy]]",
        "|| Cipiwyd olaf | Gan Lywelyn ap Gruffudd, 28 Medi 1263[[cite:b3g-lloyd-1263]]",
        "|| Rhestredig | Gradd II*[[cite:lp-deganwy-coflein,g05-cadw-deganwy]]",
        "## Dau Fryn wrth Gonwy",
        "Saif y graig ar benrhyn Creuddyn, rhwng y Gogarth a’r afon. Mae ei dau gopa serth yn rhoi golygfa eang dros aber Conwy, ac ysgrifennodd Samuel Lewis yn 1849 fod yr uchelderau’n rheoli un o’r prif fylchau i Eryri.[[cite:g05-cadw-deganwy,f16b-lewis-eglwysrhos]] Gallai pwy bynnag a ddaliai Ddegannwy wylio pob llong a ddeuai i’r afon a phob byddin a ddeuai ar hyd yr arfordir. Dyna pam yr ymladdwyd am y graig am fwy na saith can mlynedd.",
        "Mae’r enw’n hen. Arx Decantorum, cadarnle’r Decantae, oedd y gaer ar y ddau gopa.[[cite:g05-coflein-deganwy]] Galwodd awduron diweddarach y castell yn Castrum de Gannoc, ac yn Gymraeg Degannwy ydyw.[[cite:g05-coflein-deganwy]] Mae hyd yn oed enw’r tir islaw, Y Fardre, yn awgrymu, ym marn y Comisiwn Brenhinol, anheddiad o daeogion ynghlwm wrth lys brenhinol.[[cite:lp-deganwy-coflein]]",
        "## Y Cadarnle Hynaf",
        "O 1961 hyd 1966 bu’r archaeolegydd Leslie Alcock yn cloddio ar y ddau fryn. Cafodd olion cadarnle o’r cyfnod cynhanesyddol diweddar ar y copa gorllewinol, a phethau Rhufeinig o’r ganrif gyntaf hyd y drydedd, felly roedd pobl yn byw ar y graig ymhell cyn i’r un castell sefyll yno.[[cite:g05-coflein-deganwy,lp-deganwy-coflein]] Ychwanega Ymddiriedolaeth Archaeolegol Gwynedd y gall peth o’r crochenwaith Rhufeinig ddangos pobl ar y bryn ym mlynyddoedd olaf un y Rhufeiniaid ac wedi hynny, o’r bedwaredd ganrif i’r bumed, ac i Alcock gael olion adeiladau o’r Oesoedd Canol cynnar dan y castell diweddarach, yn enwedig ar y bryn gorllewinol.[[cite:hf-gat-deganwy]]",
        "Ymhlith y lleiaf o’r darganfyddiadau yr oedd y rhai mwyaf trawiadol. Ar y copa gorllewinol, yr union fan y mae traddodiad yn ei roi i lys Maelgwn, cafodd Alcock tua dwsin o ddarnau o grochenwaith a ddaeth dros y môr o Fôr y Canoldir yn y 400au a’r 500au.[[cite:dv-alcock-deg]] Felly mae’r darganfyddiadau hynaf a’r traddodiad hynaf yn cwrdd ar yr un copa.",
        "## Maelgwn Gwynedd, Brenin Gwynedd",
        "Bu Maelgwn yn rheoli Gwynedd yn ail chwarter y chweched ganrif. Roedd yn fab i Gadwallon Lawhir ac yn or-ŵyr i Gunedda, ac roedd ei deyrnas yn cynnwys y rhan fwyaf o ogledd-orllewin Cymru gyda Môn. Mae traddodiad yn rhoi iddo hoff gadarnle yn Negannwy.[[cite:ps-maelgwn]] Clywodd Lewis ddweud i Gaswallon Lawhir godi’r lle tua 550 OC a gadael ei fab Maelgwn yno.[[cite:f16b-lewis-eglwysrhos]]",
        "Roedd Maelgwn yn dal, a chofid ef fel Maelgwn Hir. Roedd yn arweinydd cryf ac yn hael ei natur, a rhagorai ar y rhan fwyaf o reolwyr ei ddydd mewn grym.[[cite:ps-maelgwn]] Galwodd hyd yn oed Gildas, a ysgrifennodd yn llym am frenhinoedd Prydain, ef yn ‘ddraig yr ynys’, ‘uwch na bron holl frenhinoedd Prydain’ ac ‘yn haelach ei rodd’.[[cite:sa-gildas-kings]] Am gyfnod aeth Maelgwn yn fynach ac astudio dan ‘athro coeth bron holl Brydain’, Illtud yn ôl y farn gyffredin.[[cite:ps-maelgwn,sa-gildas-kings]] Mae bucheddau’r saint yn sôn am y breintiau a roddodd i’w heglwysi, yn eu plith diroedd yn Llangurig, a roddwyd yn rhydd o rent i Frenin neu Esgob am byth.[[cite:ps-maelgwn,g62-lbs-curig-grant]]",
        "Dywed Gildas hefyd fod clodydd Maelgwn yn cael eu canu gan gerddorion yn ei lys, ac mae hyn, medd y Bywgraffiadur Cymreig, yn cyfeirio at feirdd ei lys a’i ofal am gân frodorol y Cymry.[[cite:ps-maelgwn]] Lle barddoniaeth oedd y neuadd ar gopa gorllewinol Degannwy.",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd, brenin Gwynedd",
        "## Taliesin yn Llys Maelgwn",
        "Adroddir stori enwocaf Degannwy yn Hanes Taliesin. Daeth Elffin fab Gwyddno i lys Nadolig ei ewythr Maelgwn Gwynedd yng nghastell Dyganwy, ac ymffrostio bod ei fardd ei hun yn ddoethach na holl feirdd y brenin. Am hynny taflwyd ef i dŵr yn y castell.[[cite:g24-mj-taliesin]]",
        "Yna daeth y bardd ifanc Taliesin i’w ryddhau. Canodd fod Elffin ‘dan dri ar ddeg clo’, ac y byddai ef ei hun yn ceisio ‘Cadair caer Deganwy’. Tawelodd feirdd y brenin, ac wrth iddo ganu cododd storm fawr, nes i’r brenin beri dod ag Elffin allan o’i garchar a’i osod gerbron Taliesin.[[cite:g24-mj-taliesin]] Enwir Elffin fab Gwyddno ym Monedd Gwŷr y Gogledd, ac mae un fersiwn yn gosod y gored lle cafodd Elffin y baban Taliesin ar afon Conwy ger y môr.[[cite:g65-wcd-elffin]]",
        "-> legend-taliesin.html | Hanes Taliesin",
        "-> person-taliesin.html | Taliesin",
        "-> person-elffin.html | Elffin ap Gwyddno",
        "## Hir Hun y Brenin",
        "Bu farw Maelgwn mewn haint mawr tua 547.[[cite:ps-maelgwn]] Yn ôl hen ddywediad Cymraeg syrthiodd i’w ‘hir hun yn llys Rhos’, y tir ychydig islaw Degannwy.[[cite:ps-maelgwn]] Mae traddodiad arall yn rhoi ei fan gorffwys ar Ynys Seiriol, oddi ar ben dwyreiniol Môn, ynys ei gyfaill Seiriol.[[cite:g62-lbs-seiriol]] Teyrnasodd ei fab Rhun, a gofir fel Rhun Hir, tal a mawr o gorff, dros ogledd-orllewin Cymru ar ei ôl, ac unwaith arweiniodd fyddin hyd at afon Forth.[[cite:ps-rhun]]",
        "-> event-maelgwn-and-the-yellow-plague.html | Maelgwn a’r Fad Felen",
        "-> person-rhun-ap-maelgwn.html | Rhun ap Maelgwn",
        "## Maenor Frenhinol Creuddyn",
        "Arhosodd y graig yng nghanol y deyrnas. Rhoddodd J. E. Lloyd Ddegannwy yn gyntaf o holl leoedd cantref Rhos: maenor frenhinol Creuddyn ydoedd, ynghlwm wrth deyrnasiad Maelgwn yn ôl traddodiad, y gwyddys ei bod yn gadarnle yn y nawfed ganrif, a chadwodd ei bri nes i Edward I godi Conwy dros yr afon.[[cite:b3b-lloyd-gwynedd]] Ysgrifennodd Lewis i’r brenhinoedd ar ôl Maelgwn fyw naill ai yn Negannwy neu yng Nghaer Seiont ger Caernarfon.[[cite:f16b-lewis-eglwysrhos]]",
        "Yn 812 OC llosgwyd yr hen gaer pan drawodd mellten hi.[[cite:lp-deganwy-coflein]] Ddeng mlynedd yn ddiweddarach, yn 822 OC, cofnoda Annales Cambriae i ‘gaer Degannwy gael ei dinistrio gan y Saeson’.[[cite:b3b-ac-mercia]] Ond nid anghofiwyd y graig erioed, ac aeth ei stori yn ei blaen.",
        "-> battle-the-fall-of-degannwy.html | Cwymp Degannwy, 822 OC",
        "## Robert o Ruddlan dan y Gogarth",
        "Gwelodd y Normaniaid werth y graig cyn gynted ag y cyrhaeddon nhw Gonwy. Cipiodd Robert o Ruddlan Ros a Rhufoniog, ac yn Negannwy, ar safle’r hen gaer Frythonig, cododd gastell newydd a oedd i fod, yng ngeiriau Lloyd, yn fan cychwyn goresgyn Gwynedd.[[cite:g24-lloyd-degannwy]]",
        "Yn hytrach daeth yn fan ei gwymp. Ar 3 Gorffennaf 1093 roedd Robert yn cysgu ganol dydd yn y castell pan dynnwyd llongau’r Cymry i’r lan islaw’r Gogarth. Brysiodd i lawr i’r traeth a’i ladd yno.[[cite:g24-lloyd-degannwy]] Mae Lewis yn ei adrodd fel gwaith Gruffudd ap Cynan, a ddaeth i mewn i Gonwy â thair llong, ac yn dweud i Robert ddod i lawr i’w cwrdd ag un milwr yn unig a’i drechu.[[cite:f16b-lewis-eglwysrhos]] Yng ngwrthryfel mawr y flwyddyn ganlynol cipiwyd pob castell a godasai’r Normaniaid i’r gorllewin o Gonwy.[[cite:g11-lloyd-struggle,f17a-lloyd2-1094]]",
        "Ganrif yn ddiweddarach edrychai’r graig i lawr ar un o deithiau mawr hanes Cymru. Yn 1188 croesodd Gerallt Gymro, a farchogai o amgylch Cymru i bregethu’r groesgad, afon Conwy ‘dan Ddeganwy’ a mynd ymlaen i Ruddlan, lle croesawodd Dafydd, mab hynaf Owain Gwynedd, y teithwyr yn hael y noson honno.[[cite:rh-gerald-1188]]",
        "## Llywelyn ab Iorwerth yn Dal y Graig",
        "Yn oes Llywelyn ab Iorwerth daeth y graig yn wobr rhwng y tywysog a brenin Lloegr. Yn 1211 gorymdeithiodd y Brenin John i Wynedd a dod â’i lu hyd at gastell Degannwy, ond roedd Llywelyn wedi symud ei bobl a’u da i fynyddoedd Eryri. Dywed y Brut fod cymaint o eisiau ar y llu Seisnig nes y gwerthid wy am geiniog a dimai a bod cig y meirch yn wledd iddynt, a thua’r Sulgwyn aeth y brenin yn ôl i Loegr ‘a’i neges yn amherffaith’.[[cite:b3f-brut-1211]] Daeth eto’r mis Awst hwnnw, croesi Conwy a gorfodi heddwch caled, ond ni fu’r cestyll a adawodd yng Ngwynedd yn eiddo iddo yn hir.[[cite:b3f-brut-1211,tb26-lloyd-1211]]",
        "Yn 1212 cododd Llywelyn a thywysogion Cymru gyda’i gilydd ac adennill pob castell a godasai’r brenin yng Ngwynedd ond Degannwy a Rhuddlan.[[cite:b3f-brut-1212]] Yn gynnar yn 1213 syrthiodd y ddau hynny hefyd, ac ysgrifennodd Lloyd i’w cipio lenwi cwpan buddugoliaeth Llywelyn i’r ymylon.[[cite:tb26-lloyd-1213]]",
        "Yna cododd y tywysog yn Negannwy mewn carreg. Y gwaith maen hynaf sy’n sefyll, y wal gynnal ar yr ochr ogleddol, yw ei waith ef o tua 1213.[[cite:g05-cadw-deganwy]] Yn 1965 cafodd y cloddwyr mewn pentwr o rwbel ben coronog cerfiedig o’r cyfnod hwn. Harddai unwaith neuadd neu gapel y castell, ac efallai ei fod yn dangos Llywelyn ei hun.[[cite:g05-museum-deganwyhead]] Mae bellach yng nghasgliadau Amgueddfa Cymru, wyneb o lys tywysog Cymreig.[[cite:g05-museum-deganwyhead]]",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "## Dafydd yn Chwalu’r Castell, 1241",
        "Wynebodd mab Llywelyn, Dafydd ap Llywelyn, Harri III yn 1241. Arweiniodd y brenin ei fyddin drwy Gaer i Degeingl, ac i’w wynebu paratôdd Dafydd, ymhlith pethau eraill drwy chwalu Degannwy i’r llawr, fel na allai’r brenin ei ddefnyddio.[[cite:g79-lloyd-degannwy1241]] Gwell craig noeth na chaer frenhinol ar drothwy Gwynedd.",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn",
        "## Castell a Bwrdeistref Harri III",
        "Bedair blynedd yn ddiweddarach daeth Harri III yn ôl i’r un graig i godi caer fawr. Daeth i Gaer ar 13 Awst 1245 a gwersyllu yn Negannwy ar y 26ain, ac arhosodd ddeufis yn codi, dan ymosod cyson gan y Cymry. Dywed llythyr o’i wersyll, a gadwodd y croniclwr Matthew Paris, fod ei wŷr yn byw ‘mewn tai lliain’ heb ddillad gaeaf.[[cite:b3g-lloyd-1245]]",
        "Cafodd amddiffynwyr Gwynedd eu buddugoliaethau eu hunain yn y gwarchae hwnnw. Aeth llong o Iwerddon a oedd yn dwyn trigain casgen o win i wersyll y brenin yn sownd ar ochr y Cymry i’r aber, a bu’r ddwy ochr yn ymladd amdani am ddiwrnod cyfan; yn y diwedd cludwyd y rhan fwyaf o’r gwin ymaith gan y Cymry.[[cite:b3g-lloyd-1245]] Croesodd mintai o wŷr y brenin yr afon ac ysbeilio abaty Aberconwy, a daeth y Cymry i lawr o’r mynyddoedd a disgyn arnynt wrth iddynt fynd yn llwythog o ysbail, gan yrru llawer i’r afon.[[cite:g23-lewis-conwy]] Ar 26 Hydref aeth y brenin adref. Dywed y Brut iddo adael marchogion yn y castell a nifer fawr o’i lu yn gelanedd heb eu claddu.[[cite:b3g-lloyd-1245,b3g-brut-1244]]",
        "Ac eto roedd y castell a’r fwrdeistref fechan wrth ei ymyl, a godwyd rhwng 1245 a 1250, yn gryf.[[cite:lp-deganwy-coflein]] Y gwaith hwn yw’r rhan fwyaf o’r adfeilion a welwn heddiw: y prif gwrt ar y graig orllewinol, tua 60 metr ar draws, ag o leiaf un tŵr crwn mawr; Tŵr Mansel ar y graig ddwyreiniol; a rhyngddynt ragfuriau a phorthdy â dau dŵr.[[cite:lp-deganwy-coflein]] Pan roddodd Harri stad deilwng o etifedd i’w fab Edward, roedd yn cynnwys Cymru, y Berfeddwlad gyda Diserth a Degannwy, a llawer mwy.[[cite:cb03-lloyd-1254]]",
        "-> battle-degannwy.html | Degannwy, 1245",
        "## Llywelyn ap Gruffudd a’r Pedwar Cantref",
        "Yn haf 1256 daeth Edward, mab y brenin, i weld ei gestyll yn Niserth a Degannwy. Wedi iddo fynd cododd gwŷr y Pedwar Cantref a galw ar Lywelyn ap Gruffudd. Croesodd y tywysog Gonwy ac o fewn wythnos roedd wedi dwyn Gwynedd yn ôl i’w hen derfynau, gan adael y ddau gastell fel ynysoedd mewn gwlad gwbl Gymreig.[[cite:f16a-lloyd2-1257]]",
        "Pan ddaeth Harri y flwyddyn ganlynol, symudodd y Cymry eu gwragedd, eu plant a’u gwartheg i ddiogelwch Eryri, aredig y dolydd, dinistrio’r melinau, torri’r pontydd a thyllu’r rhydau. Ar 19 Awst 1257 cychwynnodd y brenin o Gaer a rhyddhau’r ddau gastell â llongau’r Pum Porthladd, ond nid aeth ymhellach, a Llywelyn yn hongian ar odre’i fyddin. Galwodd Lloyd hi’n ‘ymgyrch olaf y brenin i Gymru a’r fwyaf di-fudd’.[[cite:f16a-lloyd2-1257]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Cwymp 1263",
        "Daeth y diwedd yn haf rhyfel y barwniaid. Ym mis Ebrill 1263 arweiniodd Edward lu i ogledd Cymru ond ni allai wneud mwy na rhoi ychydig o ryddhad i warchodluoedd caeth Diserth a Degannwy. Pan gododd y barwniaid yn erbyn y brenin closiodd Llywelyn atynt. Gwarchaeodd ar Ddiserth o tua dechrau Gorffennaf a’i chipio drwy ymosod ar 4 Awst.[[cite:b3g-lloyd-1263]]",
        "Cytunwyd ar gadoediad i achub Degannwy ond ni chadwyd ef. Ar 28 Medi 1263 agorodd y gwarchodlu, wedi newynu i’r eithaf, ei byrth, ‘ac nid arhosodd troedfedd o dir i Edward yng Ngogledd Cymru mwyach’.[[cite:b3g-lloyd-1263]] Dywed y Brut yn syml i Lywelyn wedyn ddistrywio’r cestyll yng Ngwynedd yn ei gyfoeth, ‘Deganwy a Chaer Faelan’.[[cite:b3g-brut-1263]] Dywed y Comisiwn Brenhinol i’r castell gael ei ddinistrio’n drefnus.[[cite:g05-coflein-deganwy]] Ni chafodd ei ailgodi byth.",
        "## Y Castell dros y Dŵr",
        "Ugain mlynedd yn ddiweddarach daeth Edward yn ôl yn frenin, a dewisodd y lan arall. Yn 1283 symudodd fynaich Aberconwy i fyny’r dyffryn i Faenan, ‘gan ddymuno gwneud Cymru’n ddiogelach nag o’r blaen’, fel y dywed eu cronicl eu hunain, a chodi ei gastell a’i dref ar eu tir.[[cite:cw-register,g23-lewis-conwy]] Dewisodd beidio ag ailgodi Degannwy.[[cite:g05-cadw-deganwy]] Codwyd Conwy rhwng 1283 a 1287 ac, fel ei holl gestyll mawr yng Nghymru, safai ar y lan fel y gellid ei gyflenwi mewn cychod.[[cite:g16-coflein-conwy]] Dim ond bryd hynny, meddai Lloyd, y collodd yr hen graig ei lle.[[cite:b3b-lloyd-gwynedd]]",
        "Aeth hanes yr aber yn ei flaen. Yn 1401 cipiwyd castell a thref Conwy gan ddilynwyr Owain Glyndŵr.[[cite:g16-coflein-conwy]] O’r ddeunawfed ganrif denodd yr afon arlunwyr fel Paul Sandby, a daeth pont Telford a’r rheilffordd o Gaer i Gaergybi â mwy a mwy o ymwelwyr ar hyd y lan islaw’r hen graig.[[cite:g16-coflein-conwy]]",
        "-> place-conwy.html | Castell Conwy, dros yr afon",
        "-> place-hendre-waelod-and-llety-r-filiast.html | Siambrau claddu Hendre Waelod a Llety’r Filiast",
        "## Degannwy Heddiw",
        "Heddiw mae muriau drylliedig ar y ddwy graig, Tŵr Mansel ar y ddwyreiniol a’r prif gwrt ar yr orllewinol, ac mae’r castell yn rhestredig Gradd II*.[[cite:lp-deganwy-coflein,g05-cadw-deganwy]] Gwaith Llywelyn ab Iorwerth ar yr ochr ogleddol yw’r gwaith cerrig hynaf sy’n sefyll.[[cite:g05-cadw-deganwy]] Canmolodd Lewis yr olygfa o Gloddaeth gerllaw, un o neuaddau’r Mostyniaid a godwyd yn oes Elisabeth, dros Gonwy, Moel Siabod, y Carneddau, y Gogarth a Phenmaen-mawr.[[cite:f16b-lewis-eglwysrhos]]",
        "Mae llwybrau o’r dref yn dal i arwain i fyny i’r ddau gopa. Oddi yno gwêl ymwelydd yr hyn a welai Maelgwn: ceg yr afon, mynyddoedd Eryri, a’r môr lle daeth llongau’r Cymry i mewn dan y Gogarth unwaith.[[cite:g05-cadw-deganwy,g24-lloyd-degannwy]] Am saith can mlynedd bu’n lle i frenhinoedd, beirdd a thywysogion.",
        "-> place-rhuddlan.html | Castell Rhuddlan",
        "-> place-penmon.html | Penmon ac Ynys Seiriol",
    ])

# =====================================================================================================================
LONG["grosmont-castle"] = dict(
    en=[
        "Grosmont Castle stands on a high ridge above a sharp bend of the Monnow, in the north-east corner of Gwent, where the river is the border between Wales and England. With Skenfrith and White Castle it is one of the Three Castles of Gwent.[[cite:f21c-cadw-gros,cb03-clark-grosmont,cb03-brad-letter]] It saw a king’s army robbed in the night in 1233, it was the birthplace and favourite home of Henry of Grosmont, grandson of Edmund Crouchback, and in 1405 the men of Glamorgan and Gwent came to it in their thousands for Owain Glyndŵr.[[cite:mm-wend-1233,cb03-coxe-grosmont,cb03-brad-letter]]",
        "|| Stands | On a ridge by the Monnow, about four miles above Skenfrith[[cite:cb03-clark-grosmont]]",
        "|| Name | Gros mont, French for ‘big hill’[[cite:f21c-cadw-gros]]",
        "|| Stone castle | 13th century, with a gatehouse and round towers; remodelled a century later[[cite:f21c-cadw-gros,cb03-clark-grosmont]]",
        "|| Group | One of the Three Castles of Gwent, with Skenfrith and White Castle[[cite:f21c-cadw-gros,b3h-lloyd-3castles]]",
        "|| Visit | In the care of Cadw, free entry[[cite:mm-cadw-grosmont]]",
        "## The Big Hill above the Monnow",
        "The castle takes its name from its hill. The first castle of earth and timber was built on a gros mont, which is French for ‘big hill’, and the name stayed when stone took the place of timber.[[cite:f21c-cadw-gros]] G. T. Clark described the site: the castle stands on the high side of a sharp bend of the Monnow, about a hundred yards from the water, about four miles above Skenfrith and five below Oldcastle.[[cite:cb03-clark-grosmont]]",
        "A. G. Bradley stood on the bridge over the Monnow, ‘midway between England and Wales’, and saw the ruins of the castle crowning the hill beyond. Grosmont, he wrote, is ‘just in Wales, the Monnow being the boundary’.[[cite:cb03-brad-letter]] Above the castle the river runs over its rocks three hundred feet below, and the village crowns the ridge with a glorious view of the vale of the Monnow.[[cite:cb03-brad-letter,f21c-brad-gethin]]",
        "William Coxe, who rode here in about 1800, came over the Graig, the only big hill in that corner of Monmouthshire, from whose top he thought the view as good as any in the county. He found the castle south-east of the village, with a dry moat and the remains of outworks that had formed a barbican.[[cite:cb03-coxe-grosmont]]",
        "## The Three Castles of Gwent",
        "Grosmont never stood alone. The three castles of Grosmont, White Castle and Skenfrith formed a triangle in Upper Gwent, and J. E. Lloyd found that they nearly always went together.[[cite:cb03-lloyd-1201,b3h-lloyd-3castles]] Lloyd noted that the name Skenfrith comes from the Cymraeg ‘ynys gynwreid’.[[cite:cb03-lloyd-1201]] Cadw says the Normans built them to control a key stretch of border country.[[cite:f21c-cadw-gros]]",
        "In the reign of Henry II the three were royal castles, and the sheriff of Hereford answered for them.[[cite:cb03-lloyd-1201]] In Elizabeth’s day the poet Thomas Churchyard praised them together: ‘Three castles fayre, are in a goodly ground, / Grosmont is one, on hill it builded was; / Skenfrith the next, in valley it is found’, and White Castle the third, ‘of worthie fame’.[[cite:cb03-clark-churchyard]]",
        "## Hubert de Burgh",
        "On 26 July 1201 King John gave the three castles to Hubert de Burgh. On 16 December 1205 he took them back and gave them to William de Breos.[[cite:cb03-lloyd-1201]] Clark traced the castle from the de Breos family to the Cantelupes and then to the king, who gave it again to Hubert.[[cite:cb03-clark-grosmont]] From the beginning of the reign of Henry III, Hubert was a Welsh marcher lord through his three castles in Upper Gwent. In 1223 he added the castle and honour of Montgomery, and in 1228 the king granted it to him outright.[[cite:cb03-lloyd-1201,mg-lloyd-hubert,tf2711-lloyd-1223]]",
        "Hubert was the king’s justiciar, and Lloyd thought that Llywelyn ab Iorwerth watched with ill will as he tried to build up a mighty power in south Wales.[[cite:cb03-lloyd-1201]] Most of the stone castle we see dates from this age. Clark found nothing in the building earlier than the reign of Henry III, and he counted Grosmont among the castles of south Wales built in that reign as an enclosure of irregular plan within a strong wall, with round towers and a gatehouse.[[cite:cb03-clark-grosmont,cb03-clark-henry3]] Cadw says the thirteenth-century rebuilding gave Grosmont its gatehouse and round towers.[[cite:f21c-cadw-gros]]",
        "## The Night Raid of 1233",
        "In 1233 Richard Marshal, Earl of Pembroke, ‘a gallant and high-minded knight’, broke with the foreign party at the court of Henry III. Llywelyn ab Iorwerth sided with him, and in the war that followed ‘the Welsh acted with the Marshall interest’.[[cite:f21c-lloyd2-1233]] In November the king came to Grosmont with his army, and Lloyd found that he was there on the 11th, 12th and 13th.[[cite:f21c-lloyd2-1233]]",
        "The king’s men camped in tents outside the castle. Roger of Wendover tells what happened: a little after dusk on Martinmas day the earl’s friends, ‘with the Welsh chiefs and a large army’, fell on the king’s troops as they slept, and carried off more than five hundred horses, with the wagons, money, food and arms. ‘The conquerors however did not wish to wound or make prisoners of any of them, and there were only two knights slain.’[[cite:mm-wend-1233]] Coxe, telling the same story, said the king’s troops were caught ‘asleep in the trenches’.[[cite:cb03-coxe-grosmont]] The king had to retire, and on 26 December the earl beat John of Monmouth near Monmouth.[[cite:f21c-lloyd2-1233]] Clark records that in this war the castle was also besieged by Llywelyn.[[cite:cb03-clark-grosmont]]",
        "-> battle-grosmont.html | Grosmont, 1233: the raid on the king’s camp",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "## The Lord Edward and the House of Lancaster",
        "After Hubert’s fall the castles went back to the crown. In 1254 Henry III gave his son Edward an estate fit for the heir to the throne, and it included ‘the three castles of the famous trilateral of Upper Gwent, Grosmont, Skenfrith, and White Castle’.[[cite:cb03-lloyd-1254,g4d-cadw-whitecastle]] Then the king gave them to his younger son, Edmund, Earl of Lancaster, called Crouchback, and from then on the three castles stayed with the earls and later the dukes of Lancaster.[[cite:cb03-clark-grosmont,cb03-coxe-grosmont]]",
        "The Lancaster lords ruled the castles through their own officers. In 1291, when Edward I held an inquiry into a private war in the March, he summoned ‘his brother’s seneschals of Monmouth, Grosmont, Skenfrith, and Whitecastle’, and Edmund’s bailiff of Grosmont was to help find the jury.[[cite:cb03-clark-morlais]]"
        "White Castle, the best kept of the three, may take its name from the white render once on its walls, and Cadw calls it the Lord Edward’s first Welsh castle. Grosmont, on its high hill, was the one that the lords of Lancaster chose to live in.[[cite:g4d-cadw-whitecastle,cb03-coxe-grosmont]]",
        "## Henry of Grosmont",
        "Edmund’s grandson Henry was born at Grosmont, and so he was called Henry of Grosmont.[[cite:cb03-clark-grosmont,cb03-coxe-grosmont]] Coxe thought that Grosmont seems to have been the favourite home of the earls of Lancaster, and above all of Henry.[[cite:cb03-coxe-grosmont]] He also held Monmouth Castle, where he altered the great tower with large decorated windows whose outline can still be seen.[[cite:mm-cadw-visit]]",
        "Henry was probably the man who made the castle a fine house. Clark thought him the author of the main additions, which are in the Decorated style of the fourteenth century.[[cite:cb03-clark-grosmont]] Cadw says that the remodelling a century after the first stone castle gave Grosmont apartments fit for a noble household.[[cite:f21c-cadw-gros]] The south-east tower was raised to three or perhaps four storeys, and new buildings were set against the outside of the west wall, jutting out boldly over the moat.[[cite:cb03-clark-grosmont]]",
        "## The Hall and the Chimney",
        "The great hall lies on the right as one comes in. It is eighty feet long and twenty-seven feet wide, very large for so small a castle. Its timber floor was raised six feet above the court to give room for a spacious storeroom beneath, which had its own fireplace, and windows lit the hall at each end and along both sides.[[cite:cb03-clark-grosmont,cb03-coxe-grosmont]]",
        "The most famous feature of Grosmont is a chimney. In the buildings outside the west wall a fireplace sent its smoke up a flue cut through the wall, which rises above it as a slender eight-sided chimney. On top sits a little lantern, which Clark called elegant and much drawn, and Coxe described as ‘high, tapering, and surmounted with a coronet’.[[cite:cb03-clark-grosmont,cb03-coxe-grosmont]]",
        "The castle is small, the court about 110 feet by 70, but its defences are strong. The whole stands within a very deep ditch, and the earthworks are so bold that Clark thought them older than any of the stonework. Outside the ditch, a great half-moon platform of earth covered the entrance, with traces of a barbican. At the gate the grooves for the portcullis and the holes for the great wooden bar can still be seen.[[cite:cb03-clark-grosmont]]",
        "## Owain Glyndŵr’s War",
        "In the rising of Owain Glyndŵr the war came to the Monnow. In August 1404, after fighting at Campstone Hill near Grosmont, Owain’s men won at Craig y Dorth near Monmouth.[[cite:f9b-ogs-1404]] The next spring a great army gathered for Owain in the south. Rhys Gethin led it, ‘the victor of Pilleth and the terror of the South Wales Marches’, who had beaten Mortimer’s army in the valley of the Lugg in 1402.[[cite:f21c-brad-gethin,b3h-brad-grosmont]]",
        "On the morning of Wednesday 11 March 1405, the men of Glamorgan, Morgannwg, Usk, Netherwent and Overwent, eight thousand of them by their own count, came to Grosmont and burned part of the town.[[cite:cb03-brad-letter,bt-wylie2-usk]] The young Prince Henry, the future Henry V, was at Hereford. Out of the castle rode Lord Talbot with the small company of the prince’s household, joined by Sir William Newport and Sir John Greindor. That evening the prince wrote to his father that by God’s help ‘your people gained the field’. He put the Welsh dead at eight hundred or a thousand, and said that only one prisoner was taken, ‘a great chief among them’.[[cite:cb03-brad-letter]] Cadw records that the castle was besieged in the rising.[[cite:f21c-cadw-gros]]",
        "It was a hard blow, but Owain did not give up. He sent his brother Tudur at once with fresh forces, and the fighting went on at Pwll Melyn near Usk on 5 May.[[cite:cb03-brad-letter,b3h-ogs-1405]] That summer a French army landed at Milford Haven to fight beside the Cymry.[[cite:b3h-ogs-1405]]",
        "-> battle-grosmont-1405.html | Grosmont, 1405",
        "-> battle-craig-y-dorth.html | Craig y Dorth, 1404",
        "-> battle-pwll-melyn.html | Pwll Melyn, 1405",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "## The Town That Was",
        "Grosmont had been a busy little town. Bradley wrote that it never recovered from the burning of 1405, and that in Camden’s time the remains of its streets and causeways could still be traced beneath the turf.[[cite:b3h-brad-grosmont,cb03-brad-letter]] When Coxe came, the people still pointed out where streets of the old town had run, and he found old causeways, raised several feet high and up to twelve feet broad, running for a mile towards the Graig and towards Skenfrith. Grosmont was still governed by a mayor and burgesses.[[cite:cb03-coxe-grosmont]]",
        "The church shared the glory of the castle. It is built like a small cathedral, in the shape of a cross, with an eight-sided tower and a spire.[[cite:cb03-coxe-grosmont,b3h-brad-grosmont]] Clark noted its late Norman font and the pointed Norman arches under the central tower, and thought that some of its Decorated work might be by the same hand as the castle chimney.[[cite:cb03-clark-grosmont]] Bradley also saw the old town hall, which ‘speaks eloquently of its departed importance’.[[cite:cb03-brad-letter]]",
        "## Siôn Cent and Owain’s Last Years",
        "Across the Monnow from Grosmont lies Kentchurch Court, the home of the Scudamores. Owain Glyndŵr’s daughter Alice married into that family, and Kentchurch is one of the places that claims to have sheltered Owain in his last years. Bradley wrote that a tower there ‘is even yet cherished as the lodging of the fallen chieftain’.[[cite:cc-bradley-alice]]",
        "Grosmont, Coxe found, ‘rings with the achievements of John of Kent’, the wise man whom Welsh tradition calls Siôn Cent. Old and young told how he outwitted the devil, and how one of his spirits built the bridge over the Monnow to Kentchurch in a single night. His grave was shown under the east wall of the chancel, so that he lay neither inside the church nor out of it.[[cite:cb03-coxe-grosmont]] Some held that he was a bard of Owain Glyndŵr, who made his home with the family at Kentchurch after Owain’s war. And one old man of Kentchurch told Coxe that the wise old man in a shepherd’s cloak, who once walked these hills and was buried quietly at Grosmont, may have been Owain Glyndŵr himself.[[cite:cb03-coxe-grosmont]]",
        "-> person-sion-cent.html | Siôn Cent, poet",
        "## Decay and Ruin",
        "After the wars the castle was no longer needed. When the antiquary John Leland came he found that ‘it standeth strongly on a rocke of hill drye ditched’, and that ‘most part of the castle walls yet stand’. In the reign of James I a jury reported it as falling into decay.[[cite:cb03-coxe-grosmont]] By Coxe’s day the lawn on the north and east of the ruins was called the Castle Green, and the slope above the Monnow was clothed in spreading oaks.[[cite:cb03-coxe-grosmont]] Bradley found the walls of reddish stone half hidden in ivy, the moat full of leaves, the ramparts green with turf.[[cite:cb03-brad-letter]]",
        "## Grosmont Castle Today",
        "Today Grosmont Castle is in the care of Cadw, and it is free to visit. A short walk over grass from the village brings you to the castle bridge.[[cite:mm-cadw-grosmont]] Inside are the shell of the great hall, the two round towers on the south, the later buildings on the west, and above them, still, the famous chimney with its little crown. The earthworks are large, bold and clear.[[cite:cb03-clark-grosmont]]",
        "Stand by the hall and look east over the Monnow to Kentchurch and Garway Hill. Here a king’s camp was robbed by the Cymry and their friends in a single night, here Henry of Grosmont was born, and here the men of Gwent and Glamorgan came for Owain Glyndŵr in 1405.[[cite:mm-wend-1233,cb03-clark-grosmont,cb03-brad-letter,cc-bradley-alice]]",
        "-> place-monmouth-castle.html | Monmouth Castle",
        "-> person-henry-v.html | Henry V, born at Monmouth",
    ],
    cy=[
        "Saif Castell y Grysmwnt ar grib uchel uwchben tro siarp yn afon Mynwy, yng nghornel ogledd-ddwyreiniol Gwent, lle mae’r afon yn ffin rhwng Cymru a Lloegr. Gydag Ynysgynwraidd a’r Castell Gwyn mae’n un o Dri Chastell Gwent.[[cite:f21c-cadw-gros,cb03-clark-grosmont,cb03-brad-letter]] Gwelodd ysbeilio byddin brenin liw nos yn 1233, bu’n fan geni ac yn hoff gartref i Harri o’r Grysmwnt, ŵyr Edmwnd Crouchback, ac yn 1405 daeth gwŷr Morgannwg a Gwent ato yn eu miloedd dros Owain Glyndŵr.[[cite:mm-wend-1233,cb03-coxe-grosmont,cb03-brad-letter]]",
        "|| Saif | Ar grib wrth afon Mynwy, tua phedair milltir uwchlaw Ynysgynwraidd[[cite:cb03-clark-grosmont]]",
        "|| Enw | Gros mont, Ffrangeg am ‘fryn mawr’[[cite:f21c-cadw-gros]]",
        "|| Castell carreg | 13eg ganrif, gyda phorthdy a thyrau crwn; ei ailwampio ganrif yn ddiweddarach[[cite:f21c-cadw-gros,cb03-clark-grosmont]]",
        "|| Grŵp | Un o Dri Chastell Gwent, gydag Ynysgynwraidd a’r Castell Gwyn[[cite:f21c-cadw-gros,b3h-lloyd-3castles]]",
        "|| Ymweld | Yng ngofal Cadw, mynediad am ddim[[cite:mm-cadw-grosmont]]",
        "## Y Bryn Mawr uwchben Mynwy",
        "O’i fryn y cafodd y castell ei enw. Codwyd y castell cyntaf o bridd a phren ar gros mont, sef Ffrangeg am ‘fryn mawr’, ac arhosodd yr enw pan gymerodd carreg le’r pren.[[cite:f21c-cadw-gros]] Disgrifiodd G. T. Clark y safle: saif y castell ar ochr uchel tro siarp yn afon Mynwy, tua chan llath o’r dŵr, tua phedair milltir uwchlaw Ynysgynwraidd a phump islaw Oldcastle.[[cite:cb03-clark-grosmont]]",
        "Safodd A. G. Bradley ar y bont dros Fynwy, ‘hanner ffordd rhwng Lloegr a Chymru’, a gweld adfeilion y castell yn coroni’r bryn y tu hwnt. Mae’r Grysmwnt, ysgrifennodd, ‘ychydig yng Nghymru, gan mai Mynwy yw’r ffin’.[[cite:cb03-brad-letter]] Islaw’r castell rhed yr afon dros ei chreigiau dri chan troedfedd islaw, ac mae’r pentref yn coroni’r grib gyda golygfa ogoneddus o ddyffryn Mynwy.[[cite:cb03-brad-letter,f21c-brad-gethin]]",
        "Daeth William Coxe, a farchogodd yma tua 1800, dros y Graig, yr unig fryn mawr yn y gornel honno o Sir Fynwy, a thybiai fod yr olygfa o’i chopa cystal ag unrhyw un yn y sir. Cafodd y castell i’r de-ddwyrain o’r pentref, gyda ffos sych ac olion gwaith allanol a fu’n farbican.[[cite:cb03-coxe-grosmont]]",
        "## Tri Chastell Gwent",
        "Ni safai’r Grysmwnt ar ei ben ei hun erioed. Ffurfiai tri chastell y Grysmwnt, y Castell Gwyn ac Ynysgynwraidd driongl yng Ngwent Uwch Coed, a chafodd J. E. Lloyd eu bod yn mynd gyda’i gilydd bron bob amser.[[cite:cb03-lloyd-1201,b3h-lloyd-3castles]] Nododd Lloyd fod yr enw Ynysgynwraidd yn dod o’r Gymraeg ‘ynys gynwreid’.[[cite:cb03-lloyd-1201]] Dywed Cadw i’r Normaniaid eu codi i reoli darn allweddol o wlad y ffin.[[cite:f21c-cadw-gros]]",
        "Yn nheyrnasiad Harri II cestyll brenhinol oedd y tri, a siryf Henffordd yn atebol amdanynt.[[cite:cb03-lloyd-1201]] Yn oes Elisabeth canmolodd y bardd Thomas Churchyard hwy gyda’i gilydd: ‘Three castles fayre, are in a goodly ground, / Grosmont is one, on hill it builded was; / Skenfrith the next, in valley it is found’, a’r Castell Gwyn yn drydydd, ‘of worthie fame’.[[cite:cb03-clark-churchyard]]",
        "## Hubert de Burgh",
        "Ar 26 Gorffennaf 1201 rhoddodd y Brenin John y tri chastell i Hubert de Burgh. Ar 16 Rhagfyr 1205 cymerodd hwy’n ôl a’u rhoi i William de Breos.[[cite:cb03-lloyd-1201]] Olrheiniodd Clark y castell o deulu de Breos i’r Cantelupiaid ac yna i’r brenin, a’i rhoddodd eto i Hubert.[[cite:cb03-clark-grosmont]] O ddechrau teyrnasiad Harri III roedd Hubert yn arglwydd y Mers yng Nghymru drwy ei dri chastell yng Ngwent Uwch Coed. Yn 1223 ychwanegodd gastell ac anrhydedd Trefaldwyn, ac yn 1228 rhoddodd y brenin hwnnw iddo’n llwyr.[[cite:cb03-lloyd-1201,mg-lloyd-hubert,tf2711-lloyd-1223]]",
        "Hubert oedd ustus y brenin, a thybiai Lloyd i Lywelyn ab Iorwerth wylio’n ddrwgdybus wrth iddo geisio codi grym mawr yn ne Cymru.[[cite:cb03-lloyd-1201]] O’r oes hon y daw’r rhan fwyaf o’r castell carreg a welwn. Ni chafodd Clark ddim yn yr adeilad cynharach na theyrnasiad Harri III, a rhoddodd y Grysmwnt ymhlith cestyll de Cymru a godwyd yn y teyrnasiad hwnnw yn glostir o gynllun afreolaidd o fewn mur cryf, gyda thyrau crwn a phorthdy.[[cite:cb03-clark-grosmont,cb03-clark-henry3]] Dywed Cadw i ailgodi’r drydedd ganrif ar ddeg roi i’r Grysmwnt ei borthdy a’i dyrau crwn.[[cite:f21c-cadw-gros]]",
        "## Cyrch Nos 1233",
        "Yn 1233 torrodd Richard Marshal, Iarll Penfro, ‘marchog dewr ac uchelfrydig’, â’r blaid estron yn llys Harri III. Ochrodd Llywelyn ab Iorwerth ag ef, ac yn y rhyfel a ddilynodd ‘gweithredai’r Cymry gyda phlaid y Marshal’.[[cite:f21c-lloyd2-1233]] Ym mis Tachwedd daeth y brenin i’r Grysmwnt gyda’i fyddin, a chafodd Lloyd ei fod yno ar yr 11eg, y 12fed a’r 13eg.[[cite:f21c-lloyd2-1233]]",
        "Gwersyllodd gwŷr y brenin mewn pebyll y tu allan i’r castell. Mae Roger o Wendover yn adrodd beth a ddigwyddodd: ychydig wedi’r cyfnos ar ddydd Gŵyl Martin syrthiodd cyfeillion yr iarll, ‘gyda phenaethiaid Cymru a llu mawr’, ar filwyr y brenin wrth iddynt gysgu, a chludo ymaith fwy na phum cant o geffylau, gyda’r wagenni, yr arian, y bwyd a’r arfau. ‘Ond ni fynnai’r gorchfygwyr glwyfo na chymryd yr un ohonynt yn garcharor, a dim ond dau farchog a laddwyd.’[[cite:mm-wend-1233]] Dywedodd Coxe, wrth adrodd yr un stori, i filwyr y brenin gael eu dal ‘yn cysgu yn y ffosydd’.[[cite:cb03-coxe-grosmont]] Bu’n rhaid i’r brenin gilio, ac ar 26 Rhagfyr trechodd yr iarll John o Fynwy ger Trefynwy.[[cite:f21c-lloyd2-1233]] Cofnoda Clark i Lywelyn hefyd warchae ar y castell yn y rhyfel hwn.[[cite:cb03-clark-grosmont]]",
        "-> battle-grosmont.html | Y Grysmwnt, 1233: y cyrch ar wersyll y brenin",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "## Yr Arglwydd Edward a Thŷ Lancaster",
        "Wedi cwymp Hubert aeth y cestyll yn ôl i’r Goron. Yn 1254 rhoddodd Harri III stad deilwng o etifedd yr orsedd i’w fab Edward, ac roedd yn cynnwys ‘tri chastell triongl enwog Gwent Uwch Coed, y Grysmwnt, Ynysgynwraidd a’r Castell Gwyn’.[[cite:cb03-lloyd-1254,g4d-cadw-whitecastle]] Yna rhoddodd y brenin hwy i’w fab iau, Edmwnd, Iarll Lancaster, a elwid Crouchback, ac o hynny ymlaen arhosodd y tri chastell gydag ieirll ac yn ddiweddarach ddugiaid Lancaster.[[cite:cb03-clark-grosmont,cb03-coxe-grosmont]]",
        "Rheolai arglwyddi Lancaster y cestyll drwy eu swyddogion eu hunain. Yn 1291, pan gynhaliodd Edward I ymchwiliad i ryfel preifat yn y Mers, gwysiodd ‘seneschaliaid ei frawd ym Mynwy, y Grysmwnt, Ynysgynwraidd a’r Castell Gwyn’, ac roedd beili Edmwnd yn y Grysmwnt i helpu cael y rheithgor.[[cite:cb03-clark-morlais]]"
        "Efallai fod y Castell Gwyn, y gorau ei gyflwr o’r tri, yn cael ei enw o’r rendrad gwyn a fu unwaith ar ei furiau, ac mae Cadw yn ei alw’n gastell Cymreig cyntaf yr Arglwydd Edward. Y Grysmwnt, ar ei fryn uchel, oedd yr un a ddewisodd arglwyddi Lancaster i fyw ynddo.[[cite:g4d-cadw-whitecastle,cb03-coxe-grosmont]]",
        "## Harri o’r Grysmwnt",
        "Ganwyd ŵyr Edmwnd, Harri, yn y Grysmwnt, ac felly fe’i gelwid yn Harri o’r Grysmwnt.[[cite:cb03-clark-grosmont,cb03-coxe-grosmont]] Tybiai Coxe mai’r Grysmwnt oedd hoff gartref ieirll Lancaster, yn enwedig Harri.[[cite:cb03-coxe-grosmont]] Daliai hefyd Gastell Trefynwy, lle newidiodd y tŵr mawr â ffenestri addurnedig mawr y gellir gweld eu hamlinell o hyd.[[cite:mm-cadw-visit]]",
        "Harri, yn ôl pob tebyg, a wnaeth y castell yn dŷ gwych. Tybiai Clark mai ef oedd awdur y prif ychwanegiadau, sydd yn null Addurnedig y bedwaredd ganrif ar ddeg.[[cite:cb03-clark-grosmont]] Dywed Cadw i’r ailwampio ganrif wedi’r castell carreg cyntaf roi i’r Grysmwnt ystafelloedd teilwng o deulu bonheddig.[[cite:f21c-cadw-gros]] Codwyd y tŵr de-ddwyreiniol i dri neu efallai bedwar llawr, a gosodwyd adeiladau newydd yn erbyn tu allan y mur gorllewinol, yn ymwthio’n hy dros y ffos.[[cite:cb03-clark-grosmont]]",
        "## Y Neuadd a’r Simnai",
        "Mae’r neuadd fawr ar y dde wrth ddod i mewn. Mae’n wyth deg troedfedd o hyd a saith troedfedd ar hugain o led, mawr iawn i gastell mor fach. Codwyd ei llawr pren chwe throedfedd uwchlaw’r cwrt i roi lle i storfa eang oddi tani, a chanddi ei lle tân ei hun, a goleuid y neuadd gan ffenestri ym mhob pen ac ar hyd y ddwy ochr.[[cite:cb03-clark-grosmont,cb03-coxe-grosmont]]",
        "Simnai yw nodwedd enwocaf y Grysmwnt. Yn yr adeiladau y tu allan i’r mur gorllewinol anfonai lle tân ei fwg i fyny ffliw a dorrwyd drwy’r mur, sy’n codi uwch ei ben yn simnai wythochrog fain. Ar ei phen eistedd llusern fach, a alwodd Clark yn gain ac a dynnwyd yn aml, ac a ddisgrifiodd Coxe fel un ‘uchel, meinhau, a choronig ar ei phen’.[[cite:cb03-clark-grosmont,cb03-coxe-grosmont]]",
        "Mae’r castell yn fach, y cwrt tua 110 troedfedd wrth 70, ond mae ei amddiffynfeydd yn gryf. Saif y cyfan o fewn ffos ddofn iawn, ac mae’r gwrthgloddiau mor hy fel y tybiai Clark eu bod yn hŷn na dim o’r gwaith carreg. Y tu allan i’r ffos gwarchodai llwyfan mawr hanner lleuad o bridd y fynedfa, gydag olion barbican. Wrth y porth gellir gweld o hyd rigolau’r porthcwlis a’r tyllau i’r bar pren mawr.[[cite:cb03-clark-grosmont]]",
        "## Rhyfel Owain Glyndŵr",
        "Yng ngwrthryfel Owain Glyndŵr daeth y rhyfel i lannau Mynwy. Ym mis Awst 1404, wedi ymladd ar Fryn Campstone ger y Grysmwnt, enillodd gwŷr Owain yng Nghraig y Dorth ger Trefynwy.[[cite:f9b-ogs-1404]] Y gwanwyn wedyn ymgasglodd byddin fawr dros Owain yn y de. Rhys Gethin a’i harweiniai, ‘buddugwr Pilleth a dychryn Gororau De Cymru’, a drechodd fyddin Mortimer yn nyffryn Llugwy yn 1402.[[cite:f21c-brad-gethin,b3h-brad-grosmont]]",
        "Ar fore dydd Mercher 11 Mawrth 1405 daeth gwŷr Morgannwg, Brynbuga, Gwent Is Coed a Gwent Uwch Coed, wyth mil ohonynt yn ôl eu cyfrif eu hunain, i’r Grysmwnt a llosgi rhan o’r dref.[[cite:cb03-brad-letter,bt-wylie2-usk]] Roedd y Tywysog Harri ifanc, Harri V wedi hynny, yn Henffordd. Allan o’r castell marchogodd yr Arglwydd Talbot gyda mintai fechan teulu’r tywysog, a Syr William Newport a Syr John Greindor gydag ef. Y noson honno ysgrifennodd y tywysog at ei dad i’w bobl, drwy gymorth Duw, ‘ennill y maes’. Rhoddodd feirw’r Cymry yn wyth cant neu fil, a dywedodd mai un carcharor yn unig a ddaliwyd, ‘pennaeth mawr yn eu plith’.[[cite:cb03-brad-letter]] Cofnoda Cadw i’r castell fod dan warchae yn y gwrthryfel.[[cite:f21c-cadw-gros]]",
        "Roedd yn ergyd galed, ond ni roddodd Owain y gorau iddi. Anfonodd ei frawd Tudur ar unwaith gyda lluoedd newydd, ac aeth yr ymladd ymlaen ym Mhwll Melyn ger Brynbuga ar 5 Mai.[[cite:cb03-brad-letter,b3h-ogs-1405]] Yr haf hwnnw glaniodd byddin Ffrengig yn Aberdaugleddau i ymladd ochr yn ochr â’r Cymry.[[cite:b3h-ogs-1405]]",
        "-> battle-grosmont-1405.html | Y Grysmwnt, 1405",
        "-> battle-craig-y-dorth.html | Craig y Dorth, 1404",
        "-> battle-pwll-melyn.html | Pwll Melyn, 1405",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "## Y Dref a Fu",
        "Bu’r Grysmwnt yn dref fach brysur. Ysgrifennodd Bradley na ddaeth hi byth dros losgi 1405, ac y gellid olrhain olion ei strydoedd a’i sarnau dan y dywarchen o hyd yn amser Camden.[[cite:b3h-brad-grosmont,cb03-brad-letter]] Pan ddaeth Coxe, dangosai’r bobl o hyd ble rhedai strydoedd yr hen dref, a chafodd hen sarnau, wedi’u codi sawl troedfedd o uchder a hyd at ddeuddeg troedfedd o led, yn rhedeg am filltir tua’r Graig a thua Ynysgynwraidd. Llywodraethid y Grysmwnt gan faer a bwrdeisiaid o hyd.[[cite:cb03-coxe-grosmont]]",
        "Rhannai’r eglwys ogoniant y castell. Fe’i codwyd fel eglwys gadeiriol fach, ar ffurf croes, gyda thŵr wythochrog a meindwr.[[cite:cb03-coxe-grosmont,b3h-brad-grosmont]] Nododd Clark ei bedyddfaen Normanaidd diweddar a’r bwâu Normanaidd pigfain dan y tŵr canol, a thybiai y gallai peth o’i gwaith Addurnedig fod gan yr un llaw â simnai’r castell.[[cite:cb03-clark-grosmont]] Gwelodd Bradley hefyd yr hen neuadd y dref, sy’n ‘llefaru’n huawdl am ei phwysigrwydd a fu’.[[cite:cb03-brad-letter]]",
        "## Siôn Cent a Blynyddoedd Olaf Owain",
        "Dros afon Mynwy o’r Grysmwnt mae Llys Llan-gain, cartref y Scudamoriaid. Priododd Alys, merch Owain Glyndŵr, i’r teulu hwnnw, ac mae Llan-gain yn un o’r lleoedd sy’n honni iddo gysgodi Owain yn ei flynyddoedd olaf. Ysgrifennodd Bradley fod tŵr yno ‘yn cael ei drysori o hyd fel llety’r pennaeth syrthiedig’.[[cite:cc-bradley-alice]]",
        "Seiniai’r Grysmwnt, cafodd Coxe, gan ‘orchestion John of Kent’, y gŵr doeth a eilw traddodiad Cymru yn Siôn Cent. Adroddai hen ac ifanc sut y trechodd y diafol, a sut y cododd un o’i ysbrydion y bont dros Fynwy i Lan-gain mewn un noson. Dangosid ei fedd dan fur dwyreiniol y gangell, fel na orweddai na thu mewn i’r eglwys na thu allan iddi.[[cite:cb03-coxe-grosmont]] Daliai rhai mai bardd i Owain Glyndŵr ydoedd, a wnaeth ei gartref gyda’r teulu yn Llan-gain wedi rhyfel Owain. A dywedodd un hen ŵr o Lan-gain wrth Coxe y gallai’r hen ŵr doeth mewn mantell bugail, a gerddai’r bryniau hyn unwaith ac a gladdwyd yn dawel yn y Grysmwnt, fod yn Owain Glyndŵr ei hun.[[cite:cb03-coxe-grosmont]]",
        "-> person-sion-cent.html | Siôn Cent, bardd",
        "## Dirywiad ac Adfail",
        "Wedi’r rhyfeloedd nid oedd angen y castell mwyach. Pan ddaeth yr hynafiaethydd John Leland cafodd ei fod ‘yn sefyll yn gadarn ar graig o fryn â ffos sych’, a bod ‘rhan fwyaf muriau’r castell yn sefyll o hyd’. Yn nheyrnasiad Iago I adroddodd rheithgor ei fod yn dadfeilio.[[cite:cb03-coxe-grosmont]] Erbyn dyddiau Coxe gelwid y lawnt i’r gogledd a’r dwyrain o’r adfeilion yn Castle Green, ac roedd y llethr uwchben Mynwy wedi’i wisgo â derw llydan.[[cite:cb03-coxe-grosmont]] Cafodd Bradley y muriau o gerrig cochlyd yn hanner cudd mewn eiddew, y ffos yn llawn dail, y rhagfuriau’n wyrdd gan dywarch.[[cite:cb03-brad-letter]]",
        "## Castell y Grysmwnt Heddiw",
        "Heddiw mae Castell y Grysmwnt yng ngofal Cadw, ac mae’n rhad ac am ddim i ymweld ag ef. Daw taith fer dros laswellt o’r pentref â chi at bont y castell.[[cite:mm-cadw-grosmont]] Y tu mewn mae cragen y neuadd fawr, y ddau dŵr crwn ar y de, yr adeiladau diweddarach ar y gorllewin, ac uwch eu pennau, o hyd, y simnai enwog â’i choron fach. Mae’r gwrthgloddiau’n fawr, yn hy ac yn eglur.[[cite:cb03-clark-grosmont]]",
        "Safwch wrth y neuadd ac edrychwch tua’r dwyrain dros Fynwy at Lan-gain a Bryn Garway. Yma ysbeiliwyd gwersyll brenin gan y Cymry a’u cyfeillion mewn un noson, yma ganwyd Harri o’r Grysmwnt, ac yma daeth gwŷr Gwent a Morgannwg dros Owain Glyndŵr yn 1405.[[cite:mm-wend-1233,cb03-clark-grosmont,cb03-brad-letter,cc-bradley-alice]]",
        "-> place-monmouth-castle.html | Castell Trefynwy",
        "-> person-henry-v.html | Harri V, a anwyd yn Nhrefynwy",
    ])
