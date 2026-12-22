# -*- coding: utf-8 -*-
"""In Brief summaries, batch am6 (23 December 2026, Arthurian pages night 6): four of King Arthur's twelve battles, the
river Glein, the Dubglas, the river Bassas and Cat Coit Celidon (write-ups in src/battle_long_arthur_a.py). Every fact is
from the page's own text and its sources."""


def _b(en, cy, alt):
    return dict(en=en, cy=cy, about=dict(jobTitle=None, events=[], alternateName=alt, homeLocation=None))


BRIEF = {
    "battle-the-river-glein.html": _b(
        "The river Glein is the place of the first of King Arthur’s twelve battles in the History of the Britons, written about 829, which says the kings of the Britons chose Arthur as their commander twelve times ‘and was as often conqueror’. Welsh tradition holds that Arthur was Athrwys ap Meurig, and Wilson and Blackett read the first eleven battles as the northern campaign of Arthur II, born in AD 503, before Badon about AD 550. Following W. F. Skene (1868), they set the battle on the Glen in Ayrshire, where it falls into the river Irvine in the parish of Loudoun.",
        "Afon Glein yw lle’r gyntaf o ddeuddeg brwydr y Brenin Arthur yn yr Historia Brittonum, a ysgrifennwyd tua 829, sy’n dweud i frenhinoedd y Brythoniaid ddewis Arthur yn gadlywydd ddeuddeg gwaith, ‘a bu’n fuddugol bob tro’. Yn ôl traddodiad Cymru Athrwys ap Meurig oedd Arthur, ac mae Wilson a Blackett yn darllen yr un ar ddeg brwydr gyntaf fel ymgyrch ogleddol Arthur II, a aned yn 503 OC, cyn Baddon tua 550 OC. Gan ddilyn W. F. Skene (1868), gosodant y frwydr ar afon Glen yn Ayrshire, lle mae’n llifo i afon Irvine ym mhlwyf Loudoun.",
        ["Glein", "Gleni", "Arthur’s first battle"]),
    "battle-the-four-battles-of-the-dubglas.html": _b(
        "The History of the Britons sets King Arthur’s second, third, fourth and fifth battles on the river Dubglas in the region of Linnuis, the only river in the roll named for more than one battle. W. F. Skene found Linnuis in the Lennox and the Dubglas in the Upper and Lower Douglas, which fall into Loch Lomond through Glen Douglas and at Inveruglas, beneath Ben Arthur at the head of Loch Long. The Lennox lay by the northern wall, called Gwal in the History, in the lands of Octa’s Saxons, and the Bruts say Arthur gave the country to Urien of Rheged. Wilson and Blackett count the four battles in the northern campaign of Arthur II, Athrwys ap Meurig.",
        "Mae’r Historia Brittonum yn gosod ail, trydedd, pedwaredd a phumed frwydr y Brenin Arthur ar afon Dubglas yn ardal Linnuis, yr unig afon yn y rhestr a enwir am fwy nag un frwydr. Canfu W. F. Skene Linnuis yn y Lennox a’r Dubglas yn y Douglas Uchaf a’r Isaf, sy’n llifo i Loch Lomond drwy Glen Douglas ac yn Inveruglas, dan Ben Arthur ym mhen Loch Long. Gorweddai’r Lennox ger y mur gogleddol, Gwal yn yr Historia, yn nhiroedd Saeson Octa, a dywed y Brutiau i Arthur roi’r wlad i Urien Rheged. Mae Wilson a Blackett yn cyfrif y pedair brwydr yn ymgyrch ogleddol Arthur II, Athrwys ap Meurig.",
        ["Dubglas", "Duglas", "Linnuis", "the Douglas waters"]),
    "battle-the-river-bassas.html": _b(
        "The river Bassas is the place of King Arthur’s sixth battle in the History of the Britons. No river bears the name today, but W. F. Skene found it in Dunipais, the old form of Dunipace on the Carron, where two mounds of the kind called a bass stand by the river, and set the battle on the Bonny Water, which flows into the Carron opposite. A monument on the Carron was called Furnus Arthuri, Arthur’s Oven, as far back as 1293. Wilson and Blackett count the battle in the northern campaign of Arthur II, Athrwys ap Meurig, before Badon about AD 550.",
        "Afon Bassas yw lle chweched frwydr y Brenin Arthur yn yr Historia Brittonum. Nid oes afon o’r enw heddiw, ond canfu W. F. Skene ef yn Dunipais, hen ffurf Dunipace ar y Carron, lle saif dau dwmpath o’r math a elwir yn bass ger yr afon, a gosododd y frwydr ar afon Bonny, sy’n llifo i’r Carron gyferbyn. Galwyd heneb ar y Carron yn Furnus Arthuri, Popty Arthur, mor bell yn ôl â 1293. Mae Wilson a Blackett yn cyfrif y frwydr yn ymgyrch ogleddol Arthur II, Athrwys ap Meurig, cyn Baddon tua 550 OC.",
        ["Bassas", "Lussas", "Arthur’s sixth battle"]),
    "battle-cat-coit-celidon-coed-celyddon.html": _b(
        "Cat Coit Celidon, the Battle of Coed Celyddon, was the seventh of King Arthur’s twelve battles in the History of the Britons, which gives the British name beside its Latin ‘in silva Celidonis’. W. F. Skene found the forest in upper Tweeddale, in the old forests of Selkirk and Ettrick, and Wilson and Blackett count the battle in the northern campaign of Arthur II, Athrwys ap Meurig. The same Coed Celyddon is the forest where, in the Black Book of Carmarthen poems, Myrddin went after his lord Gwenddolau fell at Arfderydd in 573, and where the Afallennau set the apple tree of the Cymry’s hope.",
        "Cat Coit Celidon, Cad Coed Celyddon, oedd y seithfed o ddeuddeg brwydr y Brenin Arthur yn yr Historia Brittonum, sy’n rhoi’r enw Brythonig wrth ochr ei Ladin ‘in silva Celidonis’. Canfu W. F. Skene y goedwig ym mlaenau Dyffryn Tweed, yn hen fforestydd Selkirk ac Ettrick, ac mae Wilson a Blackett yn cyfrif y frwydr yn ymgyrch ogleddol Arthur II, Athrwys ap Meurig. Yr un Coed Celyddon yw’r goedwig yr aeth Myrddin iddi, yng ngherddi Llyfr Du Caerfyrddin, wedi i’w arglwydd Gwenddolau syrthio yn Arfderydd yn 573, a lle mae’r Afallennau yn gosod afallen gobaith y Cymry.",
        ["Cat Coit Celidon", "Coed Celyddon", "Silva Celidonis", "the Battle of the Caledonian Wood"]),
}
