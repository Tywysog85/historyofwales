"""Pictures through the stories of pages of any kind: long reads, towns, ages, battles, people, places, the Mabinogion
(Ifan, 14 December 2026: "as many pages to have pictures as possible"). The person pages have their own files
(src/person_pics_n<NN>.py); this one works on the finished page, so the page's own text file is never touched.

Night 4 of the "pictures in the text" run (25 Dec 2026): 15 of the pages readers were visiting on 20 December.

PICS[page] = [(phrase from the English paragraph, phrase from the Cymraeg paragraph, fig(...)), ...]
Each picture goes straight after the paragraph that holds its phrase, in each language (Ifan, 15 Dec 2026: pictures sit
beside the paragraph about their subject). The build stops if a phrase is missing or stands in more than one paragraph.
Add to PICS for later nights; place(pages, lit_fig) is called in build.py just before the pages are split into languages.
"""
import html
import re

from person_pics_sport import fig, PD, CC0, BY4, SA2, SA3, SA4

PICS = {
    "story-caradog.html": [
        ("It is one of the great speeches of the ancient world.", "Dyma un o areithiau mawr yr hen fyd.",
         fig('Caractacus before the Emperor Claudius at Rome.jpg', 'Unknown engraver', PD,
             'Caradog, called Caractacus by the Romans, before the Emperor Claudius at Rome, in an engraving of about 1800',
             'Caradog, Caractacus i’r Rhufeiniaid, gerbron yr Ymerawdwr Clawdiws yn Rhufain, mewn engrafiad o tua 1800', 2214, 3258)),
        ("Tacitus did not name the hill.", "Ni enwodd Tacitus y bryn.",
         fig('Llanymynech Hill - geograph.org.uk - 3296936.jpg', 'Rude Health', SA2,
             'Llanymynech Hill on the border, one of the hills that have been put forward as the place of Caradog’s last battle',
             'Bryn Llanymynech ar y ffin, un o’r bryniau a gynigiwyd fel safle brwydr olaf Caradog', 960, 720)),
    ],
    "story-joseph.html": [
        ("On Wearyall Hill, it is said, Joseph and his companions rested", "Ar Wearyall Hill, meddir, gorffwysodd Joseff",
         fig('Glastonbury Thorn and Tor.jpg', 'Ken Grainger', SA2,
             'The Holy Thorn on Wearyall Hill, with Glastonbury and its Tor beyond, photographed 2008',
             'Y Ddraenen Sanctaidd ar Wearyall Hill, gyda Glastonbury a’i Thor y tu hwnt, tynnwyd 2008', 640, 480)),
        ("At Nanteos, a mansion near Aberystwyth", "Yn Nanteos, plasty ger Aberystwyth",
         fig('The Nanteos Mansion, old Nanteos Estate, Aberystwyth, Ceredigion.jpg', 'Rosser1954', SA4,
             'Nanteos, the mansion near Aberystwyth where the Powell family kept the cup, photographed 2022',
             'Nanteos, y plasty ger Aberystwyth lle cadwodd teulu’r Powelliaid y cwpan, tynnwyd 2022', 3347, 2858)),
    ],
    "story-wallace.html": [
        ("Its fortress stood on the great rock at Dumbarton", "Safai ei chaer ar y graig fawr yn Dumbarton",
         fig('Dumbarton Rock - geograph.org.uk - 4500103.jpg', 'Richard Sutcliffe', SA2,
             'Dumbarton Rock above the Clyde, Alclud, the fortress of the Britons of Strathclyde, photographed 2007',
             'Craig Dumbarton uwchben afon Clud, Alclud, caer Brythoniaid Ystrad Clud, tynnwyd 2007', 3384, 2062)),
        ("In 1401 Owain Glyndŵr wrote to King Robert III of Scotland.", "Yn 1401 ysgrifennodd Owain Glyndŵr at y Brenin Robert III o’r Alban.",
         fig('Seal impression - Owain Glyndŵr Great Seal (Horseback).jpg', 'Hogyncymru', SA4,
             'An impression of the great seal of Owain Glyndŵr, who wrote to Robert III of Scotland in 1401, showing him on horseback',
             'Argraff o sêl fawr Owain Glyndŵr, a ysgrifennodd at Robert III o’r Alban yn 1401, yn ei ddangos ar gefn ceffyl', 1724, 1800)),
    ],
    "town-builth-wells.html": [
        ("The place was first marked in 1902", "Nodwyd y fan gyntaf yn 1902",
         fig('Prince Llywelyn ap Gruffydd Memorial Stone and site, Cilmeri, Wales.jpg', 'Rosser1954', SA4,
             'The granite memorial to Llywelyn ap Gruffudd at Cilmeri, raised in 1956, photographed 2022',
             'Y gofeb wenithfaen i Lywelyn ap Gruffudd yng Nghilmeri, a godwyd yn 1956, tynnwyd 2022', 4896, 2752)),
        ("Philip de Braose raised a timber motte and bailey here", "Cododd Philip de Braose fwnt a beili pren yma",
         fig('Builth Wells Castle - geograph.org.uk - 1566860.jpg', 'Eirian Evans', SA2,
             'The great mound of Builth Castle, where the keep once stood, photographed 2009',
             'Twmpath mawr Castell Llanfair-ym-Muallt, lle safai’r gorthwr gynt, tynnwyd 2009', 640, 480)),
    ],
    "story-aberfan.html": [
        ("By 1966 there were seven tips on the slope above the village.", "Erbyn 1966 roedd saith tomen ar y llethr uwchben y pentref.",
         fig('Aberfan spoil heaps pre disaster.jpg', 'Unknown government photographer', PD,
             'The tips on the mountain above Aberfan from the air, before the disaster',
             'Y tomenni ar y mynydd uwchben Aberfan o’r awyr, cyn y trychineb', 2100, 1301)),
        ("Two long rows of white arches", "Mae dwy res hir o fwâu gwyn",
         fig('Aberfan Cemetery 3377910 20634800 geograph.jpg', 'Stephen McKay', SA2,
             'The white arches at the head of the children’s graves in Aberfan Cemetery, photographed 2013',
             'Y bwâu gwyn wrth ben beddau’r plant ym Mynwent Aberfan, tynnwyd 2013', 1280, 856)),
    ],
    "person-cayo-evans.html": [
        ("In 1957 Liverpool Corporation took a private bill through Parliament", "Yn 1957 aeth Corfforaeth Lerpwl â mesur preifat",
         fig('Capel Celyn (1536312).jpg', 'Geoff Charles', SA4,
             'Capel Celyn before the valley was drowned, with cars lining the road by the chapel, photographed by Geoff Charles',
             'Capel Celyn cyn boddi’r cwm, gyda cheir ar hyd y ffordd ger y capel, tynnwyd gan Geoff Charles', 1828, 1200)),
        ("The Free Wales Army first showed itself to the world on the day the reservoir was opened", "Dangosodd Byddin Rhyddid Cymru ei hun i’r byd",
         fig('Protest during the official opening ceremony of Llyn Celyn, Tryweryn (1460023).jpg', 'Geoff Charles', SA4,
             'Protest at the opening of Llyn Celyn in October 1965, under a placard that reads “Liverpool hands off Wales”',
             'Protest yn agoriad Llyn Celyn ym mis Hydref 1965, dan blacard â’r geiriau “Liverpool hands off Wales”', 1848, 1196)),
    ],
    "person-red-lady-of-paviland.html": [
        ("In the summer of 1822 the surgeon and the curate of Port Eynon", "Yn haf 1822 aeth meddyg a churad Porth Einon",
         fig('Section of Paviland Cave, Gower. Wellcome M0016521.jpg', 'Thomas Webster and George Scharf, after William Buckland; Wellcome Collection', BY4,
             'Goat’s Hole cut open to show the cave in the cliff, drawn by Thomas Webster from a sketch by William Buckland, with the skeleton marked on the plan at the right',
             'Twll yr Afr wedi’i dorri ar agor i ddangos yr ogof yn y clogwyn, llun gan Thomas Webster o fraslun gan William Buckland, gyda’r ysgerbwd wedi’i nodi ar y cynllun ar y dde', 3704, 3000)),
        ("the cave stood on a cliff above a wide grassy plain", "safai’r ogof ar glogwyn uwchben gwastadedd",
         fig('Looking out from the entrance of Paviland Cave - geograph.org.uk - 5497574.jpg', 'David Tyers', SA2,
             'Looking out to sea from the mouth of Paviland Cave, where a wide plain lay when the young man was buried, photographed 2017',
             'Edrych allan i’r môr o geg Ogof Paviland, lle’r oedd gwastadedd eang pan gladdwyd y gŵr ifanc, tynnwyd 2017', 4000, 3000)),
    ],
    "place-harlech.html": [
        ("Harlech returns at the end of the Branch.", "Daw Harlech yn ôl ar ddiwedd y Gainc.",
         fig('Two Kings Equestrian Statue, Harlech Castle - geograph.org.uk - 7838952.jpg', 'Brian Deegan', SA2,
             'The Two Kings by Ivor Roberts-Jones beside Harlech Castle: Bendigeidfran on horseback, carrying the body of his nephew Gwern, photographed 2024',
             'Y Ddau Frenin gan Ivor Roberts-Jones ger Castell Harlech: Bendigeidfran ar gefn ceffyl yn cario corff ei nai Gwern, tynnwyd 2024', 2000, 1334)),
        ("The inner ward is a square court with a round tower at each corner", "Mae Harlech yn gastell consentrig clasurol, muriau o fewn muriau",
         fig('Harlech Castle Gatehouse Tower, Merionethshire, Wales - 25-07-2017.jpg', 'Cmao20', SA4,
             'Looking up at a tower of the great gatehouse of Harlech Castle, photographed 2017',
             'Edrych i fyny ar un o dyrau porthdy mawr Castell Harlech, tynnwyd 2017', 3632, 5456)),
        ("When the castle was begun the sea reached the foot of the cliffs", "Pan ddechreuwyd y castell cyrhaeddai’r môr droed y clogwyni",
         fig('Castell a Morfa Harlech, Gwynedd, Mai 2024 - Parc Cenedlaethol Eryri National Park 02.jpg', 'Llywelyn2000', SA4,
             'Harlech Castle from the air, with the flat land of Morfa Harlech and the sea beyond, photographed 2024',
             'Castell Harlech o’r awyr, gyda thir gwastad Morfa Harlech a’r môr y tu hwnt, tynnwyd 2024', 4032, 3024)),
    ],
    "mabinogi-macsen.html": [
        ("Magnus Maximus was a Roman general in Britain", "Cadfridog Rhufeinig ym Mhrydain oedd Magnus Maximus",
         fig('Gold Solidus of Magnus Maximus.jpg', 'American Numismatic Society', CC0,
             'A gold solidus of Magnus Maximus, Macsen Wledig, struck at Trier between 383 and 388',
             'Solidus aur Magnus Maximus, Macsen Wledig, a fathwyd yn Trier rhwng 383 a 388', 2681, 2574)),
        ("The roads that Elen built from fort to fort", "Y ffyrdd a gododd Elen o gaer i gaer yw, yng",
         fig('A section of Sarn Helen Roman road near Betws-y-Coed - geograph.org.uk - 2299120.jpg', 'Jeremy Bolwell', SA2,
             'A stretch of Sarn Helen, the Roman road that bears Elen’s name, near Betws-y-Coed, photographed 2011',
             'Darn o Sarn Helen, y ffordd Rufeinig sy’n dwyn enw Elen, ger Betws-y-Coed, tynnwyd 2011', 640, 480)),
    ],
    "era-ancient.html": [
        ("When Tinkinswood in the Vale of Glamorgan was dug in 1914", "Pan gloddiwyd Tinkinswood ym Mro Morgannwg yn 1914 roedd ynddo tua",
         fig('The interior of Tinkinswood burial chamber (geograph 2426689).jpg', 'Jeremy Bolwell', SA2,
             'The chamber of Tinkinswood in the Vale of Glamorgan under its huge capstone, photographed 2011',
             'Siambr Tinkinswood ym Mro Morgannwg dan ei chapfaen enfawr, tynnwyd 2011', 640, 480)),
        ("the farmers looked across the Irish Sea", "Ar Ynys Môn edrychai’r ffermwyr dros Fôr Iwerddon, priffordd brysur ar",
         fig('Bryn Celli Ddu Burial Chamber 20171019 west side with replica of pattern stone.jpg', 'Otter', SA4,
             'The passage tomb of Bryn Celli Ddu on Anglesey, with the copy of its patterned stone, photographed 2017',
             'Beddrod cyntedd Bryn Celli Ddu ar Ynys Môn, gyda’r copi o’i garreg batrymog, tynnwyd 2017', 1506, 1000)),
        ("Carn Goedog lies almost 180 miles from Stonehenge", "Mae Carn Goedog bron 180 milltir o Gôr y Cewri",
         fig('Carn Goedog - geograph.org.uk - 1448585.jpg', 'ceridwen', SA2,
             'Carn Goedog in the Preseli Hills, a source of the spotted dolerite of Stonehenge, photographed 2009',
             'Carn Goedog ym Mynyddoedd y Preseli, un o ffynonellau dolerit brith Côr y Cewri, tynnwyd 2009', 640, 480)),
    ],
    "era-britons.html": [
        ("Around 2500 BC people in Wales learned to work copper and gold", "Tua 2500 CC dysgodd pobl yng Nghymru weithio copr ac aur",
         fig('Mold cape British Museum img01.jpg', 'Andreas Praefcke', PD,
             'The gold cape of Mold, found in Flintshire and now in the British Museum, photographed 2011',
             'Clogyn aur yr Wyddgrug, a gafwyd yn Sir y Fflint ac sydd heddiw yn yr Amgueddfa Brydeinig, tynnwyd 2011', 3235, 2249)),
        ("From about 700 BC iron came into use", "O tua 700 CC daeth haearn i’w ddefnyddio",
         fig("Walls of Tre'r Ceiri, looking towards Nefyn.jpg", 'Ellievking1', SA4,
             'The stone walls of Tre’r Ceiri on Yr Eifl, looking towards Nefyn, photographed 2023',
             'Muriau cerrig Tre’r Ceiri ar yr Eifl, gan edrych tua Nefyn, tynnwyd 2023', 6000, 4000)),
    ],
    "battle-the-vyrnwy.html": [
        ("though Edward Charlton and his garrison held the castle", "Gwelodd y Trallwng ef eto yr haf hwnnw.",
         fig('Powis Castle, Welshpool - geograph.org.uk - 5814481.jpg', 'Brian Deegan', SA2,
             'Powis Castle at Welshpool, the castle Edward Charlton held in 1401, photographed 2018',
             'Castell Powys yn y Trallwng, y castell a ddaliodd Edward Charlton yn 1401, tynnwyd 2018', 1500, 1000)),
        ("Sycharth, the more imposing of the two houses", "Roedd y tiroedd a roddodd Harri IV ymaith ym mis Tachwedd",
         fig('Sycharth, Llansilin 01.JPG', 'Tyssil', SA3,
             'The mound at Sycharth, near Llansilin, where Owain Glyndŵr’s house stood, photographed 2014',
             'Y twmpath yn Sycharth, ger Llansilin, lle safai tŷ Owain Glyndŵr, tynnwyd 2014', 1600, 1200)),
    ],
    "town-buckley.html": [
        ("The ambush shook a king.", "Ysgydwodd y cyrch frenin.",
         fig("Edward Frank Gillett - Henry's army trapped in a Welsh defile (Battle of Ewloe, 1157).jpg", 'Edward Frank Gillett', PD,
             'Henry II’s army trapped in the ambush at Coed Eulo in 1157, painted by Edward Frank Gillett about 1922',
             'Byddin Harri II wedi’i dal yn y rhagod yng Nghoed Eulo yn 1157, darlun gan Edward Frank Gillett tua 1922', 738, 1024)),
        ("In a hollow amid deep woodland stand the ruins of Ewloe Castle", "Ganrif yn ddiweddarach daeth tywysogion Gwynedd yn ôl i’r coedydd hyn",
         fig('Ewloe Castle.JPG', 'Clint Heacock', SA3,
             'The ruins of Ewloe Castle, the castle of the princes of Gwynedd in the woods, photographed 2006',
             'Adfeilion Castell Ewloe, castell tywysogion Gwynedd yn y coed, tynnwyd 2006', 1984, 1488)),
        ("After the New Cut the trade passed to Connah’s Quay", "Ar ôl y Toriad Newydd symudodd y fasnach i Gei Connah",
         fig('Doc Cei Connah - geograph.org.uk - 2933090.jpg', 'John Haynes', SA2,
             'The dock at Connah’s Quay on the Dee, the port for Buckley’s coal and pottery, photographed 2012',
             'Y doc yng Nghei Connah ar afon Dyfrdwy, porthladd glo a chrochenwaith Bwcle, tynnwyd 2012', 1600, 1200)),
    ],
    "town-kenfig.html": [
        ("By 1470 the town was all but abandoned to the sand", "Erbyn 1470 roedd y dref bron wedi’i gadael i’r tywod, a’r",
         fig('Kenfig Castle - geograph.org.uk - 316550.jpg', 'Hywel Williams', SA2,
             'What still shows of Kenfig Castle above the dunes, photographed 2007',
             'Yr hyn sydd i’w weld o hyd o Gastell Cynffig uwchben y twyni, tynnwyd 2007', 640, 480)),
        ("Kenfig takes its name from the River Cynffig", "Daw enw Cynffig o Afon Cynffig",
         fig('Kenfig Pool - geograph.org.uk - 3141848.jpg', 'David Lewis', SA2,
             'Kenfig Pool, what is left of the estuary that once ran almost to the castle walls, photographed 2012',
             'Pwll Cynffig, yr hyn sy’n weddill o’r aber a redai gynt bron at furiau’r castell, tynnwyd 2012', 640, 376)),
    ],
    "place-oxwich-castle.html": [
        ("At the east end rose a tower of six storeys", "Yn y pen dwyreiniol codai tŵr o chwe llawr, wedi’i oleuo",
         fig('Oxwich Castle 2.jpg', 'Joy Williams', SA2,
             'The tall ruined range of Sir Edward Mansel at Oxwich Castle, photographed 2005',
             'Rhes uchel adfeiliedig Syr Edward Mansel yng Nghastell Oxwich, tynnwyd 2005', 600, 448)),
        ("Just north of the great range stands the round shell of a dovecote", "Ychydig i’r gogledd o’r rhes fawr saif cragen gron colomendy, o",
         fig('Oxwich Castle Dovecote.jpg', 'Dave.Dunford', SA4,
             'The round shell of the dovecote at Oxwich Castle, photographed 2012',
             'Cragen gron y colomendy yng Nghastell Oxwich, tynnwyd 2012', 3456, 2304)),
    ],
    # Night 5 (28 Dec 2026): the last page of the DO FIRST list
    "event-the-silures-defeat-a-legion.html": [
        ("The hillfort of Llanmelin, a mile north of Caerwent", "Roedd pobl yn byw ym mryngaer Llanmelin",
         fig('Inside Llanmelin hillfort - geograph.org.uk - 3311300.jpg', 'Jeremy Bolwell', SA2,
             'Inside Llanmelin hillfort, above Caerwent, in the land of the Silures',
             'Y tu mewn i fryngaer Llanmelin, uwchben Caer-went, yng ngwlad y Silwriaid', 640, 480)),
        ("The stone stands today in the church of St Stephen and St Tathan", "Mae’r garreg heddiw yn eglwys Sant Steffan a Sant Tathan",
         fig('The "Civitas Silurum Stone" - geograph.org.uk - 1160178.jpg', 'Nick Smith', SA2,
             'The stone of the council of the Silures, honouring Tiberius Claudius Paulinus, in the church at Caerwent',
             'Carreg cyngor y Silwriaid, sy’n anrhydeddu Tiberius Claudius Paulinus, yn yr eglwys yng Nghaer-went', 480, 640)),
    ],
}


BAD = []   # every phrase that fails, so one build lists them all


def _spot(doc, phrase, page):
    """The end of the one paragraph of the page's story that holds the phrase (tags inside the paragraph ignored)."""
    hits = [m.end() for m in re.finditer(r"<p\b[^>]*>(.*?)</p>", doc, re.S)
            if phrase in html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))]
    if len(hits) != 1:
        BAD.append(f"{page}: {len(hits)} paragraphs hold '{phrase}' (one is needed)")
    return hits[0] if hits else 0


def place(pages, lit_fig):
    for page, pics in PICS.items():
        if page not in pages:
            raise SystemExit(f"src/page_pics.py: there is no page {page}")
        doc = pages[page]
        spots = [(_spot(doc, phrase, page), f) for en, cy, f in pics for phrase in (en, cy)]
        for at, f in sorted(spots, key=lambda s: -s[0]):
            doc = doc[:at] + lit_fig(f, "lr-fig") + doc[at:]
        pages[page] = doc
    if BAD:
        raise SystemExit("src/page_pics.py: " + "; ".join(BAD))
    return pages
