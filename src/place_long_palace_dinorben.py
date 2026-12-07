"""Dinorben, the great hill fort of Parc y Meirch near Abergele and St George: the ten-minute page (royal homes series,
December 2026: "All the homes and palaces of the Kings and princes need pages"). Same format as
src/place_long_palace_llys_nefyn.py; the place id is "dinorben", so the page is place-dinorben.html.

New sources, prefix dnb-, each opened and read on 7 December 2026: G. Guilbert, 'Dinorben - Illusion of a "Bronze Age
hillfort"?', Internet Archaeology 48 (open access, CC BY), which sums up all the digging of 1912-1978 and the dates;
H. N. Savory, 'A Welsh Bronze Age hillfort', Antiquity 45 (1971), the Cambridge page (only its note on the 1964 book,
the emergency digs and the 1969 dates could be read); Amgueddfa Cymru, Collections Online, Late Bronze Age harness ring
40.368/4a from the Parc y Meirch hoard; Samuel Lewis, A Topographical Dictionary of Wales (1849), Kegidock or St George's
(British History Online); J. E. Lloyd, A History of Wales (1911), vol. I pp. 40-41, 63-64, 184, 239-240 and vol. II
pp. 497-499 (Internet Archive text).
Left out for want of a source that could be opened here: Gardner and Savory's book Dinorben (1964) itself (a lending-only
copy on the Internet Archive), Gardner's papers in Archaeologia Cambrensis, the Coflein and CPAT HER records (the fetch was
refused), and any early chronicle naming Dinorben as a royal seat; so the page says plainly that the link with the
rulers of Rhos is a belief of the excavators, not a record.
House rules (EDITORIAL.md): proud of the Britons and the princes; never "Celts"; the Cymry, Cymraeg; English place names on
English pages; miles, not km (metres for heights and small sizes); "AD" dates before 1000.
"""
from person_long_common import src

LONG, CITES = {}, {}

_LLOYD_T = "A History of Wales from the Earliest Times to the Edwardian Conquest"
_LLOYD_BY = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_V1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_V2 = "https://archive.org/details/historyofwalesfr02lloyuoft"


def _l(key, vol, pages, note_en, note_cy):
    CITES[key] = src("Lloyd, History of Wales", "Lloyd, History of Wales", f"{_LLOYD_T}, vol. {vol}, {pages}", _LLOYD_BY[0], _LLOYD_BY[1],
                     note_en, note_cy, url=_V1 if vol == "I" else _V2)


_l("dnb-lloyd-tribes", "I", "pp. 40–41",
   "The ‘Decangi’ of Tacitus, dwelling not far from ‘the sea which looks towards Ireland’, may be regarded as a third tribe "
   "of the north; if Sir John Rhys was right that the true form is ‘Deceangli’, they would belong to Tegeingl, northern "
   "Flintshire; a chronicler calls Degannwy ‘arx Decantorum’, the stronghold of the Decanti.",
   "Gellir ystyried ‘Decangi’ Tacitus, a drigai heb fod ymhell o’r ‘môr sy’n wynebu Iwerddon’, yn drydydd llwyth yn y "
   "gogledd; os oedd Syr John Rhys yn iawn mai ‘Deceangli’ yw’r gwir ffurf, perthynent i Degeingl, gogledd sir y Fflint; "
   "geilw cronicl Ddegannwy yn ‘arx Decantorum’, cadarnle’r Decanti.")
_l("dnb-lloyd-road", "I", "pp. 63–64",
   "The Itinerary of Antonine shows a western road leaving Deva (Chester), passing through the station of Varae, not yet "
   "identified, to Caerhun and Caernarfon; it probably branched off the Wroxeter road south of the fortress, since the "
   "sands and marshes of the Dee estuary blocked the direct way west.",
   "Dengys Itinerari Antoninus ffordd orllewinol yn gadael Deva (Caer), drwy orsaf Varae, nas lleolwyd eto, i Gaerhun a "
   "Chaernarfon; mae’n debyg iddi ganghennu oddi ar ffordd Wroxeter i’r de o’r gaer, gan fod tywod a chorsydd aber Dyfrdwy "
   "yn cau’r ffordd union tua’r gorllewin.")
_l("dnb-lloyd-belyn", "I", "pp. 184–185",
   "When Edwin of Northumbria invaded, tradition remembers Belyn of Llŷn, who fought him with his teulu or warband at ‘Bryn "
   "Edwin’ in Rhos and at Erethlyn near Eglwysfach; Rhos, between the Clwyd and the Conwy, was just the region in which to "
   "oppose any army making for Anglesey.",
   "Pan ymosododd Edwin o Northumbria, mae’r traddodiad yn cofio Belyn o Lŷn, a ymladdodd ag ef gyda’i deulu neu ei osgordd "
   "ym ‘Mryn Edwin’ yn Rhos ac yn Erethlyn ger Eglwys-fach; Rhos, rhwng Clwyd a Chonwy, oedd yr union ardal i wrthsefyll "
   "unrhyw fyddin a anelai am Fôn.")
_l("dnb-lloyd-rhos", "I", "pp. 239–240",
   "Rhos, one of the four cantrefs of the Middle Country, was bounded by the Clwyd, the Elwy, the Conwy and the sea, and was "
   "divided into the commotes of Uwch Dulas and Is Dulas, west and east of the little river Dulas; its churches included "
   "Abergele, ‘once the mother church of a wide district’, whose head in 856 was called ‘princeps’; no list survives of the "
   "princes of Rhos before the district was taken into Gwynedd.",
   "Roedd Rhos, un o bedwar cantref y Berfeddwlad, yn ffinio ag afonydd Clwyd, Elwy a Chonwy a’r môr, ac wedi’i rannu’n "
   "gymydau Uwch Dulas ac Is Dulas, i’r gorllewin ac i’r dwyrain o afon fach Dulas; ymhlith ei eglwysi roedd Abergele, "
   "‘mam-eglwys ardal eang gynt’, y gelwid ei phennaeth yn 856 yn ‘princeps’; ni chadwyd rhestr o dywysogion Rhos cyn i’r "
   "ardal gael ei llyncu i Wynedd.")
_l("dnb-lloyd-1157", "II", "pp. 497–499",
   "In 1157 Owain Gwynedd held Basingwerk against Henry II while his sons Dafydd and Cynan held the woods; Henry’s own "
   "company was ambushed, Eustace fitz John and Robert of Courcy were slain and the king was nearly lost; Owain then fell "
   "back to near St Asaph, and, as Henry reached Rhuddlan, further west to ‘Tal llwyn pina’, which Powel identified with "
   "Bryn y Pin above Kinmel, ‘a spot which certainly fits in well with the geography of the campaign’; Henry’s fleet, "
   "manned in Dyfed and sailed from Pembroke, meanwhile came to grief in Anglesey; Gerald of Wales tells of a greyhound "
   "that guarded for more than a week the body of its master, a young Welshman killed in the fighting.",
   "Yn 1157 daliodd Owain Gwynedd Ddinas Basing yn erbyn Harri II tra daliai ei feibion Dafydd a Chynan y coedydd; "
   "rhuthrwyd ar gwmni Harri ei hun, lladdwyd Eustace fitz John a Robert de Courcy a bu bron i’r brenin gael ei golli; "
   "yna enciliodd Owain i gyffiniau Llanelwy, a phan gyrhaeddodd Harri Ruddlan, ymhellach i’r gorllewin i ‘Dal llwyn "
   "pina’, a uniaethodd Powel â Bryn y Pin uwchben Cinmel, ‘lle sy’n sicr yn gweddu i ddaearyddiaeth yr ymgyrch’; yn y "
   "cyfamser aeth llynges Harri, a griwiwyd yn Nyfed ac a hwyliodd o Benfro, i drybini ym Môn; mae Gerallt Gymro’n adrodd am "
   "filgi a warchododd am fwy nag wythnos gorff ei feistr, Cymro ifanc a laddwyd yn yr ymladd.")

CITES["dnb-guilbert"] = src(
    "Guilbert, Internet Archaeology 48", "Guilbert, Internet Archaeology 48",
    "Dinorben – Illusion of a ‘Bronze Age hillfort’?",
    "Graeme Guilbert, Internet Archaeology 48 (University of York; open access)", "Graeme Guilbert, Internet Archaeology 48 (Prifysgol Efrog; mynediad agored)",
    "Dinorben, Parc y Meirch, Pen y Parc and Pendinas are names for one great promontory fort just west of the mouth of the "
    "Vale of Clwyd (SH968757), a limestone headland that towered some 150 m over the coastal plain, destroyed by quarrying in "
    "the 20th century; its inner bank across the c. 200 m wide southern neck rose 7 m above the old ground and almost 12 m "
    "above its ditch, ‘on a par with the mighty Maiden Castle’; outer banks and ditches strengthened the south, crags guarded "
    "the west; over 2 ha inside, with at least 60 platforms; dug by Willoughby Gardner 1912–22, by Hubert Savory 1956–61 and "
    "1965–9, and by Guilbert 1977–8; the South-East Entrance began as a stone-lined passage and later had guard-chambers, "
    "like Moel Hiraddug barely 6 miles east; Savory’s claim of a ‘Bronze Age hillfort’ of the 9th or 8th century BC rested on "
    "dates from ‘mature oak’, building timber that can be far older than the rampart; Guilbert’s twigs from the timber-framed, stone-faced early rampart date it to about 550–400 BC; an earlier "
    "ditch and up to five palisades came before; the Parc y Meirch hoard of bronze horse-gear lay at the foot of the western "
    "crag, probably of about the 9th century BC; Romano-British four-post buildings were found; two iron arrowheads may mark "
    "1st-century Roman action; ‘affluence was focused upon the old hillfort for some time during the first half of the first "
    "millennium AD’, with abundant Roman-period finds and a sizeable list of 3rd–4th-century coins, which Savory took as the "
    "‘headquarters of an agricultural estate’, a native ‘nobleman’s residence’; refurbishment in late or post-Roman times has "
    "been suggested; animal bones from the outer ditch date to the 5th–7th centuries AD, suggesting settlement just outside; "
    "the local centre of medieval authority is said to have moved over half a mile south, near the present Dinorben farm.",
    "Enwau ar un bryngaer bentir fawr ychydig i’r gorllewin o geg Dyffryn Clwyd (SH968757) yw Dinorben, Parc y Meirch, Pen y "
    "Parc a Phendinas, pentir calchfaen a godai tua 150 m uwchlaw’r gwastadedd, a ddinistriwyd gan chwarela yn yr 20fed "
    "ganrif; codai ei chlawdd mewnol ar draws gwddf deheuol tua 200 m o led 7 m uwchlaw’r hen dir a bron 12 m uwchlaw ei "
    "ffos, ‘cyfuwch â Maiden Castle nerthol’; cryfheid y de gan gloddiau a ffosydd allanol, a’r gorllewin gan glogwyni; dros "
    "2 ha y tu mewn, gydag o leiaf 60 o lwyfannau; cloddiwyd gan Willoughby Gardner 1912–22, gan Hubert Savory 1956–61 a "
    "1965–9, a chan Guilbert 1977–8; dechreuodd y Fynedfa De-ddwyreiniol fel tramwyfa â muriau cerrig a chafodd gelloedd "
    "gwarchod wedyn, fel Moel Hiraddug ychydig filltiroedd i’r dwyrain; seiliwyd honiad Savory am ‘fryngaer o’r Oes Efydd’ ar "
    "ddyddiadau o ‘dderw aeddfed’, pren adeiladu a all fod yn llawer hŷn na’r rhagfur; mae brigau Guilbert o’r rhagfur cynnar â ffrâm bren a wyneb cerrig yn ei ddyddio i tua 550–400 CC; daeth "
    "ffos gynharach a hyd at bum palis o’i flaen; gorweddai celc Parc y Meirch o harnais ceffyl efydd wrth droed y clogwyn "
    "gorllewinol, o tua’r 9fed ganrif CC; cafwyd adeiladau pedwar-postyn Rhufeinig-Brydeinig; efallai fod dwy saethbwynt "
    "haearn yn arwydd o ymladd Rhufeinig yn y ganrif 1af; ‘canolbwyntiwyd cyfoeth ar yr hen fryngaer am beth amser yn ystod "
    "hanner cyntaf y mileniwm cyntaf OC’, gyda llawer o bethau o’r cyfnod Rhufeinig a rhestr sylweddol o ddarnau arian o’r "
    "3edd–4edd ganrif, a welai Savory fel ‘pencadlys ystad amaethyddol’, ‘preswylfa uchelwr’ brodorol; awgrymwyd ei hatgyweirio "
    "ar ddiwedd y cyfnod Rhufeinig neu wedyn; mae esgyrn anifeiliaid o’r ffos allanol yn dyddio o’r 5ed–7fed ganrif OC, gan "
    "awgrymu anheddiad ychydig y tu allan; dywedir i ganolfan awdurdod y canoloesoedd symud dros hanner milltir i’r de, ger fferm "
    "Dinorben heddiw.",
    url="https://intarch.ac.uk/journal/issue48/3/box2.html")
CITES["dnb-savory-1971"] = src(
    "Savory, Antiquity 1971", "Savory, Antiquity 1971", "A Welsh Bronze Age hillfort",
    "H. N. Savory, Antiquity 45, no. 180 (1971), pp. 251–261; Cambridge Core", "H. N. Savory, Antiquity 45, rhif 180 (1971), tt. 251–261; Cambridge Core",
    "The 1964 book Dinorben made available the late Dr Willoughby Gardner’s records of his extensive excavations; Savory "
    "carried out emergency excavations there for the Ministry of Public Building and Works, the site being ‘in the path of "
    "destruction by quarrying’; in 1969 he recut one of Gardner’s sections through the main southern rampart, and charcoal "
    "from its earlier phases gave dates between the 10th and 5th centuries BC.",
    "Rhoes llyfr 1964 Dinorben gofnodion y diweddar Dr Willoughby Gardner o’i gloddio helaeth ar gael; cloddiodd Savory yno ar "
    "frys i’r Weinyddiaeth Adeiladau a Gwaith Cyhoeddus, gan fod y safle ‘yn llwybr dinistr gan chwarela’; yn 1969 torrodd eto "
    "un o adrannau Gardner drwy’r prif ragfur deheuol, a rhoes golosg o’i gyfnodau cynharaf ddyddiadau rhwng y 10fed a’r 5ed "
    "ganrif CC.",
    url="https://www.cambridge.org/core/journals/antiquity/article/welsh-bronze-age-hillfort/59D5E93C98F1D654394F2E368A811145")
CITES["dnb-museum-hoard"] = src(
    "Amgueddfa Cymru", "Amgueddfa Cymru", "Late Bronze Age harness ring, 40.368/4a (Dinorben, Parc-y-meirch)",
    "Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein",
    "An oval copper-alloy harness ring, part of a Late Bronze Age hoard; ‘found before 1868 with ?human bones in debris at "
    "the foot of a crag outside the NW corner of Dinorben hillfort on Parc y Meirch hill’; given to the museum on "
    "20 September 1940; classed with the Wilburton-related hoards.",
    "Modrwy harnais hirgrwn o aloi copr, rhan o gelc o ddiwedd yr Oes Efydd; ‘cafwyd cyn 1868 gydag esgyrn dynol (?) yn y "
    "rwbel wrth droed clogwyn y tu allan i gornel ogledd-orllewinol bryngaer Dinorben ar fryn Parc y Meirch’; rhoddwyd i’r "
    "amgueddfa ar 20 Medi 1940; fe’i dosberthir gyda chelciau tebyg i rai Wilburton.",
    url="https://museum.wales/collections/online/object/e9c375d6-9955-321a-a407-bdf8fa986dca")
CITES["dnb-lewis-kegidock"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "A Topographical Dictionary of Wales (1849): Kegidock, or St George’s",
    "Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online",
    "The parish of St George, 2 miles south-east of Abergele, was famous for a well of St George, to whom the rich used to "
    "give a horse to win his blessing on the rest of their stud; it is ‘memorable as the scene of the resistance which Owain "
    "Gwynedd opposed to Henry II’; on the hill called Pen-y-Parc is ‘the stronghold which Owain occupied on that occasion, "
    "still in an entire state’, defended on two sides by precipices and on the others by ‘a triple intrenchment nearly a "
    "mile in circuit’, with a fine green terrace on the east; nearby is Dinorben, ‘an ancient mansion-house’, from which Lord "
    "Dinorben of Kinmel took his title as baron in 1831; lead ores are found in the parish.",
    "Roedd plwyf Llan Sain Siôr, 2 filltir i’r de-ddwyrain o Abergele, yn enwog am ffynnon San Siôr, y byddai’r cyfoethog yn "
    "rhoi ceffyl iddo i ennill ei fendith ar weddill eu meirch; mae’n ‘nodedig fel man y gwrthsafiad a roes Owain Gwynedd i "
    "Harri II’; ar y bryn o’r enw Pen-y-Parc mae ‘y gadarnfa a ddaliodd Owain bryd hynny, yn gyfan o hyd’, wedi’i hamddiffyn "
    "ar ddwy ochr gan ddibyn ac ar y lleill gan ‘ffos driphlyg bron filltir o amgylch’, gyda theras glas hardd ar y dwyrain; "
    "gerllaw mae Dinorben, ‘hen blasty’, y cymerodd Arglwydd Dinorben o Ginmel ei deitl barwn ohono yn 1831; ceir mwyn plwm "
    "yn y plwyf.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp445-456")


LONG["dinorben"] = dict(
    en=[
        "Drive along the A55 past Abergele and look south, and you will see a great grey scar in the hillside above the "
        "village of St George. That is Parc y Meirch quarry. Where the quarry is now, there once stood one of the mightiest "
        "hill forts in Wales: Dinorben. Its rampart was as tall as those of Maiden Castle in Dorset, and people used and lived on this "
        "hill for well over a thousand years, from the age of bronze, through the years of Rome, and on into the age of "
        "the first Welsh kings.[[cite:dnb-guilbert]] The man who published it believed it became the seat of a native "
        "nobleman, and it may have been a home of the rulers of this corner of Rhos.[[cite:dnb-guilbert]] Then, in the twentieth century, the whole "
        "hill was quarried away.",
        "|| Names | Dinorben, Parc y Meirch, Pen y Parc, Pendinas[[cite:dnb-guilbert]]",
        "|| The rampart | Up to 12 metres high from the floor of its ditch[[cite:dnb-guilbert]]",
        "|| Lived in | From before 400 BC to the Roman years and after[[cite:dnb-guilbert]]",
        "|| Today | Destroyed by quarrying in the 20th century[[cite:dnb-guilbert,dnb-savory-1971]]",
        "## A Headland Above the Sea",
        "Dinorben stood just west of the mouth of the Vale of Clwyd, on a limestone headland that towered about 150 metres "
        "above the flat coastal land below.[[cite:dnb-guilbert]] To the north lay the sea, to the east the wide, rich vale "
        "running inland to St Asaph and Denbigh, and to the west the coast of Rhos stretching away towards the Conwy. Anyone "
        "who held this hill could watch every boat in the bay and every traveller on the coast.",
        "The hill has had many names. The archaeologists called it Dinorben. Local people also knew it as Parc y Meirch, "
        "‘the park of the horses’, as Pen y Parc, and as Pendinas, ‘the head of the fortress’.[[cite:dnb-guilbert]] It lay "
        "in the parish of St George, Llan Sain Siôr, which was once famous for its holy well of Saint George. The rich used to "
        "give a horse to the saint there, so that he would bless the rest of their herd.[[cite:dnb-lewis-kegidock]] Horses "
        "run all through the story of this hill.",
        "In the age of the princes this was the cantref of Rhos, one of the four cantrefs of the Middle Country between "
        "Gwynedd and Powys. Rhos ran from the River Clwyd to the River Conwy, and was split by the little River Dulas into "
        "two commotes, Uwch Dulas to the west and Is Dulas to the east.[[cite:dnb-lloyd-rhos]] Dinorben stood near the "
        "eastern edge of Rhos, looking across the Clwyd to Tegeingl.",
        "-> place-rhuddlan.html | Rhuddlan, the gate of the Vale of Clwyd",
        "-> place-llanelwy.html | St Asaph Cathedral, up the Vale of Clwyd",
        "## The Great Rampart",
        "The western side of the hill fell away in sheer crags that needed no wall. The north tip and the east side, where the "
        "crags were more broken, had a single, lighter bank. But on the south, where a neck of land about 200 metres wide joined "
        "the headland to the high ground behind, the builders raised a huge rampart.[[cite:dnb-guilbert]]",
        "At its tallest, this inner bank stood a full 7 metres above the old ground surface, and almost 12 metres above the "
        "floor of the ditch in front of it. Graeme Guilbert, the last archaeologist to dig there, put it ‘on a par with the "
        "mighty Maiden Castle in Dorset, a prodigious feat’.[[cite:dnb-guilbert]] Beyond it lay more banks and ditches. "
        "Whoever came up the easy way from the south faced a wall of earth and stone like a cliff, built to keep out enemies, "
        "to impress neighbours, and to show the power of whoever lived within.[[cite:dnb-guilbert]]",
        "Inside, the hilltop gave rather more than 2 hectares, about five acres, of usable space. At least sixty flat "
        "platforms had been cut into its slopes.[[cite:dnb-guilbert]] Lewis, writing in the 1840s, when the fort was still "
        "whole, described ‘a triple intrenchment nearly a mile in circuit’ and ‘a fine verdant terrace’ on the east side, "
        "with wide views over the country around.[[cite:dnb-lewis-kegidock]]",
        "## Bronze Horse-Gear on Parc y Meirch",
        "People came to this hill very early. Some time before 1868, a hoard of bronze objects was found in the rubble at the "
        "foot of a crag outside the north-west corner of the fort, perhaps with human bones beside it.[[cite:dnb-museum-hoard]] "
        "It was the gear of horses: rings, discs and slides from harness, made in the Late Bronze Age, probably around the "
        "ninth century BC.[[cite:dnb-museum-hoard,dnb-guilbert]] Some of the pieces are now in Amgueddfa Cymru, the national "
        "museum of Wales, given in 1940.[[cite:dnb-museum-hoard]]",
        "Whoever owned this harness was rich. Horses and their fittings were the wealth of great families in the Bronze Age, "
        "and to leave them at the foot of the crag was a gift fit for the gods or for an honoured dead. Long before any "
        "rampart was raised, the hill of the horses was already a special place.",
        "## Who Built the Fort?",
        "The first rampart was not the first fence. Guilbert found that the hilltop had been closed off several times before "
        "the great bank was built: first by a ditch, and by as many as five lines of wooden palisade, each a fence of posts "
        "set in a trench.[[cite:dnb-guilbert]] Some of these may go back beyond 800 BC, the end of the Bronze Age, though no "
        "one can now be sure.[[cite:dnb-guilbert]]",
        "Then came the first true rampart. It was framed with timber set in post-holes and faced with stone on both sides. "
        "Inside its core, charred young branches were sealed in as it was built. Guilbert dated four of them in 1978, and they "
        "show that the rampart was raised between about 550 and 400 BC, in the Iron Age.[[cite:dnb-guilbert]] Later the "
        "builders made it bigger, again with stone faces front and back and stepped tiers on the inside, and added the outer "
        "banks and ditches.[[cite:dnb-guilbert]]",
        "The gate grew grander too. Gardner found that the South-East Entrance began as a plain passage lined with stone. "
        "Later it was rebuilt with a pair of guard-chambers just behind the gate, where sentries could stand. Moel Hiraddug, "
        "the hill fort across the Vale of Clwyd about six miles to the east, had a gate that changed in the same way.[[cite:dnb-guilbert]]",
        "In the Iron Age these hills belonged to the Britons, the people who later became the Cymry. Tacitus, the Roman "
        "writer, names a tribe called the Decangi or Deceangli in the north, living near ‘the sea which looks towards "
        "Ireland’, and J. E. Lloyd placed them in Tegeingl, just across the Clwyd from Dinorben.[[cite:dnb-lloyd-tribes]] "
        "Whether the lords of Dinorben belonged to them or to their neighbours, they were among the most powerful people of "
        "the north coast.",
        "## Rome Comes to the North",
        "Dinorben is one of the few hill forts in Wales where there are signs that the Romans may have fought. Two iron "
        "arrowheads of the first century AD have been taken as hints of an attack when the legions came into north "
        "Wales.[[cite:dnb-guilbert]] The Britons of the north fought Rome hard, and the hill would have been an obvious "
        "place to make a stand.",
        "But the people of Dinorben did not leave. Under Roman rule they went on living on the hilltop. Guilbert found the "
        "post-holes of a row of four-post buildings of the Roman period behind the rampart.[[cite:dnb-guilbert]] A Roman road "
        "ran west from the great fortress of Chester to Caerhun on the Conwy and on to Caernarfon, crossing north Wales not "
        "far from the hill.[[cite:dnb-lloyd-road]] Trade and money came along it.",
        "## The Rich House on the Hill",
        "In the later Roman years, Dinorben grew wealthy. Willoughby Gardner, who dug here between 1912 and 1922, found plenty "
        "to show that people were living on the hill in the third and fourth centuries AD.[[cite:dnb-guilbert]] There were great numbers of Roman-period objects, showing wealth "
        "and craft, and a long list of coins of the third and fourth centuries. As Guilbert sums it up, ‘affluence was focused "
        "upon the old hillfort for some time during the first half of the first millennium AD’.[[cite:dnb-guilbert]]",
        "Hubert Savory of the National Museum of Wales, who brought Gardner’s work to print in 1964 in the book Dinorben: A "
        "Hill-fort Occupied in Early Iron Age and Roman Times, was sure what this meant. To him, Dinorben had become ‘the "
        "headquarters of an agricultural estate’, a native ‘nobleman’s residence’: the seat of a great family of the Britons "
        "who farmed the rich lands around and lived on the old hill in comfort and in pride.[[cite:dnb-guilbert,dnb-savory-1971]] "
        "He believed that large round houses and a great hall stood there into the fifth century.[[cite:dnb-guilbert]]",
        "Not every archaeologist agrees about the houses, because the remains are hard to read.[[cite:dnb-guilbert]] But "
        "the wealth is not in doubt. While Roman power in Britain weakened and then ended, a family of the Britons held "
        "this hill and grew rich here. It was families like this who became the first kings of Wales.",
        "## Into the Age of the Kings",
        "When the Roman years ended, Dinorben was not abandoned. Some of the old earthworks may have been repaired late in "
        "Roman times or soon after, and a few objects suggest that life went on at the fort after the fourth "
        "century.[[cite:dnb-guilbert]] In the 1970s, animal bones from the outer ditch were dated by radiocarbon. They "
        "belong mostly to the fifth, sixth and seventh centuries AD, which shows that people were still living by the hill, "
        "probably just outside the old ramparts, in the age of the first Welsh kings.[[cite:dnb-guilbert]]",
        "That was the age of Maelgwn Gwynedd and of Cynlas, king of Rhos, whose fortress of Din Eirth stood on Bryn Euryn, "
        "only about eight miles to the west. Archaeologists have long asked whether Dinorben was one of the defended, perhaps "
        "high-status, places scattered around Wales just after Rome.[[cite:dnb-guilbert]] Deganwy, Maelgwn’s court of Rhos, "
        "was one such place. No "
        "chronicle names the lord of Dinorben in those centuries, and no list of the kings of Rhos has come down to "
        "us.[[cite:dnb-lloyd-rhos]] But a rich family of the Britons living on a great fortified hill in Rhos, from the "
        "Roman years into the sixth century, is exactly what a royal seat of Rhos would look like.",
        "Rhos was the gateway to the west, and Dinorben stood at its eastern door. When Edwin of Northumbria marched on "
        "Gwynedd in the seventh century, tradition remembers Belyn of Llŷn and his warband fighting him in Rhos, at ‘Bryn "
        "Edwin’ and at Erethlyn near Eglwysfach.[[cite:dnb-lloyd-belyn]] Abergele, just below the hill, was the mother "
        "church of a wide district, and its head in 856 bore the proud title princeps, ‘chief’.[[cite:dnb-lloyd-rhos]]",
        "-> place-bryn-euryn.html | Bryn Euryn, the fortress of the bear in Rhos",
        "-> place-deganwy.html | Deganwy, Maelgwn’s court of Rhos",
        "-> place-dinaspowys-fort.html | Dinas Powys, a court of the age of the early kings",
        "## Owain Gwynedd on Pen y Parc",
        "The hill was remembered as a place of resistance long after its last houses had fallen. In 1157 Henry II of England "
        "marched into north Wales with a great army. Owain Gwynedd met him at Basingwerk, and Owain’s sons Dafydd and Cynan "
        "ambushed the king in the woods. Two of Henry’s barons were killed, and for a moment, Lloyd wrote, ‘the fate of king "
        "and kingdom trembled in the balance’.[[cite:dnb-lloyd-1157]]",
        "Owain then drew back westward, first to near St Asaph and then, as Henry reached Rhuddlan, to a place the chronicle "
        "calls Tal Llwyn Pina. David Powel, the Tudor historian, placed it at Bryn y Pin above Kinmel, in this very parish, "
        "and Lloyd agreed that it ‘certainly fits in well with the geography of the campaign’.[[cite:dnb-lloyd-1157]] While "
        "Owain held the high ground, Henry’s fleet met disaster in Anglesey.[[cite:dnb-lloyd-1157]]",
        "Local memory kept the story on the old fort itself. Samuel Lewis wrote that the parish of St George was ‘memorable "
        "as the scene of the resistance which Owain Gwynedd opposed to Henry II’, and that on Pen-y-Parc stood ‘the "
        "stronghold which Owain occupied on that occasion, still in an entire state’.[[cite:dnb-lewis-kegidock]] Whether "
        "Owain camped inside the old ramparts or on the next hill, the people of St George were proud that their great fort "
        "had sheltered the prince of Gwynedd against the king of England.",
        "The fighting was hard on both sides. Gerald of Wales told a story from this campaign that Lloyd called touching: a "
        "greyhound stood guard for more than a week over the body of its master, a young Welshman killed in the battle, "
        "and kept the beasts and birds of the forest away from him.[[cite:dnb-lloyd-1157]] Henry had sent a fleet from "
        "Pembroke to meet him on the coast, but it came to grief in Anglesey instead.[[cite:dnb-lloyd-1157]] The king "
        "never reached the heart of Gwynedd.",
        "-> person-owain-gwynedd.html | Owain Gwynedd, king of Gwynedd",
        "-> place-basingwerk.html | Basingwerk, where Owain met Henry II",
        "## Dinorben in Later Times",
        "In the Middle Ages, the local centre of power is said to have moved down from the exposed hilltop to the plateau a "
        "little over half a mile to the south, near the farm that still bears the name Dinorben.[[cite:dnb-guilbert]] By the "
        "1840s Lewis knew Dinorben as ‘an ancient mansion-house’.[[cite:dnb-lewis-kegidock]] The name was still grand enough "
        "that when the son of the Rev. Edward Hughes, the builder of Kinmel, was made a baron in 1831, he took the title Lord "
        "Dinorben from it.[[cite:dnb-lewis-kegidock]]",
        "## The Diggers and the Quarry",
        "Dinorben is famous among archaeologists because it was dug so often. Willoughby Gardner worked there from 1912 to "
        "1922. Hubert Savory followed from 1956 to 1961 and again from 1965 to 1969, and Graeme Guilbert made the last digs "
        "in 1977 and 1978.[[cite:dnb-guilbert]]",
        "They were racing the quarry. Through the twentieth century the limestone of Parc y Meirch was blasted away. Savory’s "
        "later work was an emergency dig for the government, because the fort lay ‘in the path of destruction by "
        "quarrying’.[[cite:dnb-savory-1971]] In 1969 he cut back one of Gardner’s old trenches through the southern rampart "
        "and dated charcoal from it, and he announced that Dinorben was a hill fort of the Bronze Age.[[cite:dnb-savory-1971]] "
        "Others doubted it, and it was to settle the question that Guilbert dug in 1977 and 1978, on the one stretch of "
        "rampart that the quarry had not yet reached. His photographs show the quarry face advancing just beyond his "
        "trenches.[[cite:dnb-guilbert]]",
        "How could the dates differ so much? Radiocarbon tells when a piece of wood stopped growing, not when it was "
        "used. Savory had dated charcoal from ‘mature oak’, building timber whose inner rings could be far older than the "
        "rampart itself. Guilbert chose young twigs and branches, sealed in the core of the rampart as it was built, so his "
        "dates tell much more truly when the work was done. He also showed that the bank was not built in one go, but grew "
        "over centuries.[[cite:dnb-guilbert]]",
        "Even the area outside the ramparts, where the bones of the fifth to seventh centuries were found, has since gone into "
        "the quarry without being fully explored.[[cite:dnb-guilbert]] Today the headland where the lords of Dinorben lived "
        "for a thousand years is an empty hollow in the hill.",
        "## What Remains",
        "Nothing of the great fort can be seen now. What survives is in museums, archives and books: the bronze harness of "
        "Parc y Meirch in Amgueddfa Cymru, the finds and plans of Gardner and Savory, the photographs of the diggers, and the "
        "careful record that Guilbert has published for everyone to read.[[cite:dnb-museum-hoard,dnb-guilbert]] From them it is "
        "still possible to see the hill as it was: the crags on the west, the towering bank across the south, the guarded gate, the "
        "platforms crowded inside, and the smoke of a rich household rising above the Vale of Clwyd.",
        "Dinorben tells a proud story. It shows that the Britons of the north coast could build ramparts as mighty as any in "
        "Britain. It shows a great family of the Britons living in wealth on their own hill right through the years of Rome. "
        "And it shows life going on here into the age when the kingdoms of Wales were born. When you pass the quarry at St "
        "George, remember that it was once one of the great seats of Rhos.",
        "## Read More",
        "-> royal-palaces.html | The royal palaces and courts of Wales",
        "-> place-bryn-euryn.html | Bryn Euryn and Llys Euryn",
        "-> place-deganwy.html | Deganwy",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> place-rhuddlan.html | Rhuddlan Castle",
    ],
    cy=[
        "Gyrrwch ar hyd yr A55 heibio i Abergele ac edrych tua’r de, ac fe welwch graith lwyd fawr yn y llethr uwchben pentref "
        "Llan Sain Siôr. Dyna chwarel Parc y Meirch. Lle mae’r chwarel heddiw, safai unwaith un o fryngaerau cryfaf Cymru: "
        "Dinorben. Roedd ei rhagfur cyn daled â rhai Maiden Castle yn Dorset, a bu pobl yn defnyddio’r bryn ac yn byw arno am ymhell dros fil o "
        "flynyddoedd, o oes yr efydd, drwy flynyddoedd Rhufain, ac ymlaen i oes brenhinoedd cyntaf Cymru.[[cite:dnb-guilbert]] "
        "Credai’r gŵr a’i cyhoeddodd iddi ddod yn sedd uchelwr brodorol, ac efallai iddi fod yn gartref i reolwyr y gornel hon o "
        "Rhos.[[cite:dnb-guilbert]] Yna, yn yr ugeinfed ganrif, chwarelwyd y bryn cyfan.",
        "|| Enwau | Dinorben, Parc y Meirch, Pen y Parc, Pendinas[[cite:dnb-guilbert]]",
        "|| Y rhagfur | Hyd at 12 metr o uchder o waelod ei ffos[[cite:dnb-guilbert]]",
        "|| Bu byw yno | O cyn 400 CC hyd flynyddoedd Rhufain ac wedyn[[cite:dnb-guilbert]]",
        "|| Heddiw | Wedi’i dinistrio gan chwarela yn yr 20fed ganrif[[cite:dnb-guilbert,dnb-savory-1971]]",
        "## Pentir Uwchben y Môr",
        "Safai Dinorben ychydig i’r gorllewin o geg Dyffryn Clwyd, ar bentir calchfaen a godai tua 150 metr uwchlaw’r tir "
        "gwastad ar lan y môr.[[cite:dnb-guilbert]] I’r gogledd roedd y môr, i’r dwyrain y dyffryn llydan cyfoethog yn rhedeg "
        "i mewn i’r tir at Lanelwy a Dinbych, ac i’r gorllewin arfordir Rhos yn ymestyn tua Chonwy. Gallai pwy bynnag a "
        "ddaliai’r bryn hwn wylio pob cwch yn y bae a phob teithiwr ar yr arfordir.",
        "Bu sawl enw ar y bryn. Dinorben oedd enw’r archaeolegwyr arno. Roedd pobl leol hefyd yn ei adnabod fel Parc y Meirch, "
        "fel Pen y Parc, ac fel Pendinas.[[cite:dnb-guilbert]] Roedd ym mhlwyf Llan Sain Siôr, a fu unwaith yn enwog am ffynnon "
        "sanctaidd San Siôr. Byddai’r cyfoethog yn rhoi ceffyl i’r sant yno, er mwyn iddo fendithio gweddill eu "
        "meirch.[[cite:dnb-lewis-kegidock]] Mae ceffylau’n rhedeg drwy holl hanes y bryn hwn.",
        "Yn oes y tywysogion hwn oedd cantref Rhos, un o bedwar cantref y Berfeddwlad rhwng Gwynedd a Phowys. Ymestynnai Rhos "
        "o afon Clwyd i afon Conwy, ac fe’i rhennid gan afon fach Dulas yn ddau gwmwd, Uwch Dulas i’r gorllewin ac Is Dulas i’r "
        "dwyrain.[[cite:dnb-lloyd-rhos]] Safai Dinorben ger ffin ddwyreiniol Rhos, yn edrych dros afon Clwyd at Degeingl.",
        "-> place-rhuddlan.html | Rhuddlan, porth Dyffryn Clwyd",
        "-> place-llanelwy.html | Eglwys Gadeiriol Llanelwy, i fyny Dyffryn Clwyd",
        "## Y Rhagfur Mawr",
        "Disgynnai ochr orllewinol y bryn yn glogwyni serth nad oedd angen mur arnynt. Roedd gan y pen gogleddol a’r ochr "
        "ddwyreiniol, lle’r oedd y creigiau’n fwy toredig, un clawdd ysgafnach. Ond ar y de, lle’r oedd gwddf o dir tua 200 "
        "metr o led yn cysylltu’r pentir â’r tir uchel y tu ôl, cododd yr adeiladwyr ragfur anferth.[[cite:dnb-guilbert]]",
        "Yn ei fan uchaf, safai’r clawdd mewnol hwn 7 metr llawn uwchlaw’r hen dir, a bron 12 metr uwchlaw gwaelod y ffos o’i "
        "flaen. Dywedodd Graeme Guilbert, yr archaeolegydd olaf i gloddio yno, ei fod ‘cyfuwch â Maiden Castle nerthol yn "
        "Dorset, camp ryfeddol’.[[cite:dnb-guilbert]] Y tu hwnt iddo roedd rhagor o gloddiau a ffosydd. Byddai pwy bynnag a "
        "ddeuai i fyny’r ffordd hawdd o’r de yn wynebu mur o bridd a cherrig fel clogwyn, a godwyd i gadw gelynion allan, i "
        "greu argraff ar gymdogion, ac i ddangos grym pwy bynnag a drigai oddi mewn.[[cite:dnb-guilbert]]",
        "Y tu mewn, roedd ychydig dros 2 hectar, tua phum erw, o dir y gellid ei ddefnyddio ar ben y bryn. Roedd o leiaf "
        "trigain o lwyfannau gwastad wedi’u torri i’w lethrau.[[cite:dnb-guilbert]] Disgrifiodd Lewis, yn ysgrifennu yn y "
        "1840au pan oedd y gaer yn gyfan o hyd, ‘ffos driphlyg bron filltir o amgylch’ a ‘theras glas hardd’ ar yr ochr "
        "ddwyreiniol, gyda golygfeydd eang dros y wlad o gwmpas.[[cite:dnb-lewis-kegidock]]",
        "## Harnais Efydd ar Barc y Meirch",
        "Daeth pobl i’r bryn hwn yn gynnar iawn. Rywbryd cyn 1868, cafwyd celc o bethau efydd yn y rwbel wrth droed clogwyn y "
        "tu allan i gornel ogledd-orllewinol y gaer, efallai gydag esgyrn dynol yn ei ymyl.[[cite:dnb-museum-hoard]] Offer "
        "ceffylau oedd ef: modrwyau, disgiau a llithrennau o harnais, a wnaed ar ddiwedd yr Oes Efydd, tua’r nawfed ganrif CC "
        "yn ôl pob tebyg.[[cite:dnb-museum-hoard,dnb-guilbert]] Mae rhai o’r darnau yn Amgueddfa Cymru heddiw, wedi’u rhoi yn "
        "1940.[[cite:dnb-museum-hoard]]",
        "Roedd perchennog yr harnais hwn yn gyfoethog. Ceffylau a’u gêr oedd cyfoeth teuluoedd mawr yr Oes Efydd, ac roedd eu "
        "gadael wrth droed y clogwyn yn rhodd deilwng o’r duwiau neu o farw anrhydeddus. Ymhell cyn codi unrhyw ragfur, roedd "
        "bryn y meirch eisoes yn lle arbennig.",
        "## Pwy a Gododd y Gaer?",
        "Nid y rhagfur cyntaf oedd y ffens gyntaf. Canfu Guilbert fod pen y bryn wedi’i gau sawl gwaith cyn codi’r clawdd "
        "mawr: yn gyntaf gan ffos, a chan hyd at bum llinell o balis pren, pob un yn ffens o byst mewn ffos.[[cite:dnb-guilbert]] "
        "Gall rhai o’r rhain fynd yn ôl y tu hwnt i 800 CC, diwedd yr Oes Efydd, er na all neb fod yn sicr bellach.[[cite:dnb-guilbert]]",
        "Yna daeth y rhagfur go iawn cyntaf. Roedd ganddo ffrâm o bren mewn tyllau pyst a wyneb o gerrig ar y ddwy ochr. Yn "
        "ei graidd, seliwyd brigau ifanc llosg wrth ei godi. Dyddiodd Guilbert bedwar ohonynt yn 1978, ac maent yn dangos i’r "
        "rhagfur gael ei godi rhwng tua 550 a 400 CC, yn Oes yr Haearn.[[cite:dnb-guilbert]] Yn ddiweddarach gwnaeth yr "
        "adeiladwyr ef yn fwy, eto gydag wyneb cerrig o’i flaen a’r tu ôl a grisiau ar yr ochr fewnol, ac ychwanegu’r cloddiau "
        "a’r ffosydd allanol.[[cite:dnb-guilbert]]",
        "Aeth y porth yn fwy mawreddog hefyd. Canfu Gardner mai tramwyfa blaen â muriau cerrig oedd y Fynedfa De-ddwyreiniol "
        "i ddechrau. Wedyn fe’i hailgodwyd gyda phâr o gelloedd gwarchod yn union y tu ôl i’r porth, lle gallai gwylwyr sefyll. "
        "Roedd gan Foel Hiraddug, y fryngaer ar draws Dyffryn Clwyd tua chwe milltir i’r dwyrain, borth a newidiodd yn yr un "
        "modd.[[cite:dnb-guilbert]]",
        "Yn Oes yr Haearn perthynai’r bryniau hyn i’r Brythoniaid, y bobl a ddaeth wedyn yn Gymry. Mae Tacitus, yr awdur "
        "Rhufeinig, yn enwi llwyth o’r enw Decangi neu Deceangli yn y gogledd, yn byw ger ‘y môr sy’n wynebu Iwerddon’, a "
        "gosododd J. E. Lloyd hwy yn Nhegeingl, dros afon Clwyd o Ddinorben.[[cite:dnb-lloyd-tribes]] Pa un ai iddynt hwy neu "
        "i’w cymdogion y perthynai arglwyddi Dinorben, roeddent ymhlith pobl gryfaf arfordir y gogledd.",
        "## Rhufain yn Dod i’r Gogledd",
        "Mae Dinorben yn un o’r ychydig fryngaerau yng Nghymru lle mae arwyddion i’r Rhufeiniaid ymladd efallai. Cymerwyd dwy "
        "saethbwynt haearn o’r ganrif gyntaf OC yn awgrym o ymosodiad pan ddaeth y llengoedd i ogledd Cymru.[[cite:dnb-guilbert]] "
        "Ymladdodd Brythoniaid y gogledd yn galed yn erbyn Rhufain, a byddai’r bryn wedi bod yn lle amlwg i sefyll.",
        "Ond nid ymadawodd pobl Dinorben. Dan reolaeth Rhufain aethant ymlaen i fyw ar ben y bryn. Canfu Guilbert dyllau pyst "
        "rhes o adeiladau pedwar-postyn o’r cyfnod Rhufeinig y tu ôl i’r rhagfur.[[cite:dnb-guilbert]] Rhedai ffordd "
        "Rufeinig i’r gorllewin o gaer fawr Caer i Gaerhun ar afon Conwy ac ymlaen i Gaernarfon, gan groesi’r gogledd heb "
        "fod ymhell o’r bryn.[[cite:dnb-lloyd-road]] Deuai masnach ac arian ar ei hyd.",
        "## Y Tŷ Cyfoethog ar y Bryn",
        "Ym mlynyddoedd diweddarach Rhufain, aeth Dinorben yn gyfoethog. Cafodd Willoughby Gardner, a gloddiodd yma rhwng 1912 "
        "a 1922, ddigon i ddangos bod pobl yn byw ar y bryn yn y drydedd a’r bedwaredd ganrif OC.[[cite:dnb-guilbert]] Roedd llu o bethau o’r cyfnod Rhufeinig, "
        "yn dangos cyfoeth a chrefft, a rhestr hir o ddarnau arian o’r drydedd a’r bedwaredd ganrif. Fel y dywed Guilbert, "
        "‘canolbwyntiwyd cyfoeth ar yr hen fryngaer am beth amser yn ystod hanner cyntaf y mileniwm cyntaf OC’.[[cite:dnb-guilbert]]",
        "Roedd Hubert Savory o Amgueddfa Genedlaethol Cymru, a gyhoeddodd waith Gardner yn 1964 yn y llyfr Dinorben: A "
        "Hill-fort Occupied in Early Iron Age and Roman Times, yn sicr beth oedd ystyr hyn. Iddo ef, roedd Dinorben wedi dod yn "
        "‘bencadlys ystad amaethyddol’, yn ‘breswylfa uchelwr’ brodorol: sedd teulu mawr o’r Brythoniaid a ffermiai’r "
        "tiroedd cyfoethog o gwmpas ac a drigai ar yr hen fryn mewn cysur a balchder.[[cite:dnb-guilbert,dnb-savory-1971]] "
        "Credai fod tai crwn mawr a neuadd fawr yn sefyll yno hyd y bumed ganrif.[[cite:dnb-guilbert]]",
        "Nid yw pob archaeolegydd yn cytuno am y tai, gan fod yr olion yn anodd eu darllen.[[cite:dnb-guilbert]] Ond nid oes "
        "amheuaeth am y cyfoeth. Tra gwanhaodd grym Rhufain ym Mhrydain ac yna darfod, daliodd teulu o’r Brythoniaid y bryn "
        "hwn a ffynnu yma. Teuluoedd fel hwn a ddaeth yn frenhinoedd cyntaf Cymru.",
        "## I Oes y Brenhinoedd",
        "Pan ddaeth blynyddoedd Rhufain i ben, ni adawyd Dinorben. Efallai i rai o’r hen gloddiau gael eu trwsio ar ddiwedd y "
        "cyfnod Rhufeinig neu’n fuan wedyn, ac mae ambell beth yn awgrymu bod bywyd wedi parhau yn y gaer ar ôl y bedwaredd "
        "ganrif.[[cite:dnb-guilbert]] Yn y 1970au, dyddiwyd esgyrn anifeiliaid o’r ffos allanol â radiocarbon. Perthynant gan "
        "mwyaf i’r bumed, y chweched a’r seithfed ganrif OC, sy’n dangos bod pobl yn dal i fyw wrth y bryn, ychydig y tu allan "
        "i’r hen ragfuriau yn ôl pob tebyg, yn oes brenhinoedd cyntaf Cymru.[[cite:dnb-guilbert]]",
        "Dyna oes Maelgwn Gwynedd a Chynlas, brenin Rhos, yr oedd ei gaer Din Eirth ar Fryn Euryn, dim ond tua wyth milltir "
        "i’r gorllewin. Mae archaeolegwyr wedi gofyn ers tro a oedd Dinorben yn un o’r lleoedd caerog, statws uchel efallai, a "
        "oedd ar wasgar drwy Gymru yn union wedi Rhufain.[[cite:dnb-guilbert]] Roedd Degannwy, llys Rhos Maelgwn, yn un "
        "o’r lleoedd hynny. Nid oes cronicl yn enwi "
        "arglwydd Dinorben yn y canrifoedd hynny, ac ni ddaeth rhestr o frenhinoedd Rhos i lawr atom.[[cite:dnb-lloyd-rhos]] "
        "Ond teulu cyfoethog o’r Brythoniaid yn byw ar fryn caerog mawr yn Rhos, o flynyddoedd Rhufain i’r chweched ganrif, "
        "yw union olwg sedd frenhinol yn Rhos.",
        "Rhos oedd y porth i’r gorllewin, a safai Dinorben wrth ei drws dwyreiniol. Pan orymdeithiodd Edwin o Northumbria ar "
        "Wynedd yn y seithfed ganrif, mae’r traddodiad yn cofio Belyn o Lŷn a’i osgordd yn ymladd ag ef yn Rhos, ym ‘Mryn "
        "Edwin’ ac yn Erethlyn ger Eglwys-fach.[[cite:dnb-lloyd-belyn]] Roedd Abergele, ychydig islaw’r bryn, yn fam-eglwys "
        "ardal eang, ac yn 856 dygai ei phennaeth y teitl balch princeps, ‘pennaeth’.[[cite:dnb-lloyd-rhos]]",
        "-> place-bryn-euryn.html | Bryn Euryn, caer yr arth yn Rhos",
        "-> place-deganwy.html | Degannwy, llys Rhos Maelgwn",
        "-> place-dinaspowys-fort.html | Dinas Powys, llys o oes y brenhinoedd cynnar",
        "## Owain Gwynedd ar Ben y Parc",
        "Cofid y bryn fel lle i wrthsefyll ymhell ar ôl i’w dai olaf syrthio. Yn 1157 gorymdeithiodd Harri II o Loegr i ogledd "
        "Cymru gyda byddin fawr. Cyfarfu Owain Gwynedd ag ef yn Ninas Basing, a rhuthrodd meibion Owain, Dafydd a Chynan, ar "
        "y brenin yn y coed. Lladdwyd dau o farwniaid Harri, ac am ennyd, ysgrifennodd Lloyd, ‘crynai tynged brenin a "
        "theyrnas yn y fantol’.[[cite:dnb-lloyd-1157]]",
        "Yna enciliodd Owain tua’r gorllewin, yn gyntaf i gyffiniau Llanelwy ac yna, pan gyrhaeddodd Harri Ruddlan, i le a "
        "eilw’r cronicl yn Dal Llwyn Pina. Gosododd David Powel, yr hanesydd Tuduraidd, ef ym Mryn y Pin uwchben Cinmel, yn y "
        "plwyf hwn, a chytunodd Lloyd ei fod ‘yn sicr yn gweddu i ddaearyddiaeth yr ymgyrch’.[[cite:dnb-lloyd-1157]] Tra "
        "daliai Owain y tir uchel, aeth llynges Harri i drybini ym Môn.[[cite:dnb-lloyd-1157]]",
        "Cadwodd y cof lleol y stori ar yr hen gaer ei hun. Ysgrifennodd Samuel Lewis fod plwyf Llan Sain Siôr yn ‘nodedig fel "
        "man y gwrthsafiad a roes Owain Gwynedd i Harri II’, a bod ar Ben-y-Parc ‘y gadarnfa a ddaliodd Owain bryd hynny, yn "
        "gyfan o hyd’.[[cite:dnb-lewis-kegidock]] Pa un ai y tu mewn i’r hen ragfuriau neu ar y bryn nesaf y gwersyllodd "
        "Owain, roedd pobl Llan Sain Siôr yn falch fod eu caer fawr wedi cysgodi tywysog Gwynedd rhag brenin Lloegr.",
        "Bu’r ymladd yn galed ar y ddwy ochr. Adroddodd Gerallt Gymro stori o’r ymgyrch hon a alwodd Lloyd yn un dyner: "
        "safodd milgi’n warchodwr am fwy nag wythnos dros gorff ei feistr, Cymro ifanc a laddwyd yn y frwydr, gan gadw "
        "bwystfilod ac adar y goedwig draw.[[cite:dnb-lloyd-1157]] Roedd Harri wedi anfon llynges o Benfro i’w gyfarfod ar "
        "yr arfordir, ond aeth honno i drybini ym Môn yn lle hynny.[[cite:dnb-lloyd-1157]] Ni chyrhaeddodd y brenin galon "
        "Gwynedd erioed.",
        "-> person-owain-gwynedd.html | Owain Gwynedd, brenin Gwynedd",
        "-> place-basingwerk.html | Dinas Basing, lle cyfarfu Owain â Harri II",
        "## Dinorben yn y Cyfnod Diweddarach",
        "Yn yr Oesoedd Canol, dywedir i ganolfan grym yr ardal symud i lawr o ben agored y bryn i’r llwyfandir ychydig dros "
        "hanner milltir i’r de, ger y fferm sy’n dal i ddwyn yr enw Dinorben.[[cite:dnb-guilbert]] Erbyn y 1840au roedd Lewis "
        "yn adnabod Dinorben fel ‘hen blasty’.[[cite:dnb-lewis-kegidock]] Roedd yr enw’n dal yn ddigon mawreddog fel y "
        "cymerodd mab y Parch. Edward Hughes, adeiladydd Cinmel, y teitl Arglwydd Dinorben ohono pan wnaed ef yn farwn yn "
        "1831.[[cite:dnb-lewis-kegidock]]",
        "## Y Cloddwyr a’r Chwarel",
        "Mae Dinorben yn enwog ymhlith archaeolegwyr am iddi gael ei chloddio mor aml. Bu Willoughby Gardner wrthi o 1912 hyd "
        "1922. Dilynodd Hubert Savory o 1956 hyd 1961 ac eto o 1965 hyd 1969, a gwnaeth Graeme Guilbert y cloddio olaf yn 1977 "
        "a 1978.[[cite:dnb-guilbert]]",
        "Roeddent yn rasio’r chwarel. Drwy’r ugeinfed ganrif chwythwyd calchfaen Parc y Meirch ymaith. Cloddio brys i’r "
        "llywodraeth oedd gwaith diweddarach Savory, gan fod y gaer ‘yn llwybr dinistr gan chwarela’.[[cite:dnb-savory-1971]] "
        "Yn 1969 torrodd yn ôl un o hen ffosydd Gardner drwy’r rhagfur deheuol a dyddio golosg ohoni, a chyhoeddodd fod Dinorben "
        "yn fryngaer o’r Oes Efydd.[[cite:dnb-savory-1971]] Roedd eraill yn amau, ac i setlo’r cwestiwn y cloddiodd Guilbert "
        "yn 1977 a 1978, ar yr unig ddarn o ragfur nad oedd y chwarel wedi’i gyrraedd eto. Mae ei ffotograffau’n dangos wyneb "
        "y chwarel yn symud ymlaen yn union y tu hwnt i’w ffosydd.[[cite:dnb-guilbert]]",
        "Sut y gallai’r dyddiadau amrywio cymaint? Mae radiocarbon yn dweud pryd y peidiodd darn o bren â thyfu, nid pryd y "
        "cafodd ei ddefnyddio. Roedd Savory wedi dyddio golosg o ‘dderw aeddfed’, pren adeiladu y gallai ei gylchoedd mewnol "
        "fod yn llawer hŷn na’r rhagfur ei hun. Dewisodd Guilbert frigau a changhennau ifanc, wedi’u selio yng nghraidd y "
        "rhagfur wrth ei godi, felly mae ei ddyddiadau’n dweud yn llawer cywirach pryd y gwnaed y gwaith. Dangosodd hefyd na "
        "chodwyd y clawdd ar unwaith, ond iddo dyfu dros ganrifoedd.[[cite:dnb-guilbert]]",
        "Mae hyd yn oed y tir y tu allan i’r rhagfuriau, lle cafwyd esgyrn y bumed i’r seithfed ganrif, wedi mynd i’r chwarel "
        "heb ei archwilio’n llawn.[[cite:dnb-guilbert]] Heddiw mae’r pentir lle bu arglwyddi Dinorben yn byw am fil o "
        "flynyddoedd yn bant gwag yn y bryn.",
        "## Yr Hyn sy’n Aros",
        "Ni ellir gweld dim o’r gaer fawr bellach. Mae’r hyn sy’n goroesi mewn amgueddfeydd, archifau a llyfrau: harnais efydd "
        "Parc y Meirch yn Amgueddfa Cymru, darganfyddiadau a chynlluniau Gardner a Savory, ffotograffau’r cloddwyr, a’r cofnod "
        "gofalus a gyhoeddodd Guilbert i bawb ei ddarllen.[[cite:dnb-museum-hoard,dnb-guilbert]] Ohonynt mae modd gweld y bryn fel "
        "yr oedd o hyd: y clogwyni ar y gorllewin, y clawdd uchel ar draws y de, y porth a’i wylwyr, y llwyfannau llawn y tu "
        "mewn, a mwg aelwyd gyfoethog yn codi uwchben Dyffryn Clwyd.",
        "Mae Dinorben yn adrodd stori falch. Mae’n dangos y gallai Brythoniaid arfordir y gogledd godi rhagfuriau mor nerthol "
        "ag unrhyw rai ym Mhrydain. Mae’n dangos teulu mawr o’r Brythoniaid yn byw mewn cyfoeth ar eu bryn eu hunain drwy "
        "flynyddoedd Rhufain i gyd. Ac mae’n dangos bywyd yn parhau yma i’r oes pan anwyd teyrnasoedd Cymru. Pan ewch heibio "
        "i’r chwarel yn Llan Sain Siôr, cofiwch mai un o seddau mawr Rhos oedd hon unwaith.",
        "## Rhagor i’w Ddarllen",
        "-> royal-palaces.html | Palasau a llysoedd brenhinol Cymru",
        "-> place-bryn-euryn.html | Bryn Euryn a Llys Euryn",
        "-> place-deganwy.html | Degannwy",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> place-rhuddlan.html | Castell Rhuddlan",
    ],
)
