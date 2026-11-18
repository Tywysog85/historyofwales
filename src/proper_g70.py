"""Proper sources replacing the old Wikipedia chips (Ifan, 17 Nov 2026), group g70: src/person_more_kings.py,
person_more_medieval.py, person_more_modern.py, person_more_revival.py, person_more_roman.py, person_more_saints.py,
person_more_saints_b.py, person_more_saints_c.py."""
CITES = {}

# ---------------------------------------------------------------- kings
CITES["g70-cadw-lb-vallecrucis"] = dict(short=("Cadw listed building 19693", "Adeilad rhestredig Cadw 19693"),
    t="Valle Crucis Abbey (listed building 19693, Grade I)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("Founded in 1201 by Madog ap Gruffudd, king of Powys Fadog, its monks coming from a daughter house of Whitland near Welshpool, and named from the Cross of Eliseg nearby; in the later fifteenth century famous bards, Guto’r Glyn, Lewys Môn and Gutun Owain among them, are linked with the house, Gutun praising its buildings and its table; the west front keeps an eight-light rose window high in the gable, and the chapter house survives in the east range; listed Grade I as one of the most important monastic remains in Wales.",
          "Sefydlwyd yn 1201 gan Fadog ap Gruffudd, brenin Powys Fadog, gyda mynaich o un o ferch-dai Hendy-gwyn ger y Trallwng, a’i enwi ar ôl Croes Eliseg gerllaw; yn niwedd y bymthegfed ganrif cysylltir beirdd enwog â’r tŷ, yn eu plith Guto’r Glyn, Lewys Môn a Gutun Owain, a ganmolodd ei adeiladau a’i fwrdd; mae ffenestr gron wyth golau yn uchel yn nhalcen y ffrynt gorllewinol, ac mae’r cabidyldy wedi goroesi yn y rhes ddwyreiniol; rhestrwyd yn Radd I fel un o weddillion mynachaidd pwysicaf Cymru."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=19693", lang="en")
CITES["g70-cadw-vallecrucis"] = dict(short=("Cadw: Valle Crucis Abbey", "Cadw: Abaty Glyn y Groes"),
    t="Valle Crucis Abbey",
    by=("Cadw, Places to visit", "Cadw, Lleoedd i ymweld â nhw"),
    note=("Founded in 1201 by Prince Madog ap Gruffydd and the Cistercian ‘white monks’, its Latin name taken from the nearby ninth-century Pillar of Eliseg; celebrated by the poets for its lavish hospitality; only Tintern was richer in Wales when it was dissolved in 1537; the majestic west front, the rib-vaulted chapter house and the only surviving monastic fishpond in Wales; in Cadw’s care, open all year.",
          "Sefydlwyd yn 1201 gan y Tywysog Madog ap Gruffudd a ‘mynaich gwyn’ yr urdd Sistersaidd, a daw ei enw Lladin o Biler Eliseg o’r nawfed ganrif gerllaw; canmolwyd ef gan y beirdd am ei letygarwch hael; dim ond Tyndyrn oedd yn gyfoethocach yng Nghymru pan ddiddymwyd ef yn 1537; y ffrynt gorllewinol mawreddog, y cabidyldy â’i gromen asennog a’r unig bwll pysgod mynachaidd sydd wedi goroesi yng Nghymru; yng ngofal Cadw, ar agor drwy’r flwyddyn."),
    url="https://cadw.gov.wales/visit/places-to-visit/valle-crucis-abbey")
CITES["g70-bbc-stcybi"] = dict(short=("BBC News", "BBC News"),
    t="St Cybi Church ‘pirate’ tower wins Lotto repairs cash",
    by=("BBC News", "BBC News"),
    note=("St Cybi’s Church, Holyhead, a Grade I listed building, is a thirteenth-century church that was established within a Roman fort late in the third century AD; its tower was built in 1625, and Cromwell’s troops added 17 ft to it in the 1650s as a lookout against pirates.",
          "Mae Eglwys Cybi, Caergybi, adeilad rhestredig Gradd I, yn eglwys o’r drydedd ganrif ar ddeg a sefydlwyd o fewn caer Rufeinig a godwyd yn niwedd y drydedd ganrif OC; codwyd ei thŵr yn 1625, ac ychwanegodd milwyr Cromwell 17 troedfedd ato yn y 1650au i wylio am fôr-ladron."),
    url="https://www.bbc.co.uk/news/uk-wales-north-east-wales-20668221", lang="en")
CITES["g70-hb-cities"] = dict(short=("Historia Brittonum, §7", "Historia Brittonum, §7"),
    t="Nennius: Historia Brittonum, chapter 7 (Internet Medieval Sourcebook)",
    by=("Nennius, tr. J. A. Giles, Internet Medieval Sourcebook, Fordham University", "Nennius, cyf. J. A. Giles, Internet Medieval Sourcebook, Prifysgol Fordham"),
    note=("Chapter 7 lists ‘the names of the ancient cities of the island of Britain’, among them Cair merdin (Carmarthen), Cair lion (Caerleon), Cair meguaid (Meifod), Cair guent and Cair Urnahc, which the translator takes to be Wroxeter.",
          "Mae pennod 7 yn rhestru ‘enwau hen ddinasoedd ynys Prydain’, yn eu plith Cair merdin (Caerfyrddin), Cair lion (Caerllion), Cair meguaid (Meifod), Cair guent a Cair Urnahc, a gymerir gan y cyfieithydd i fod yn Wroxeter."),
    url="https://sourcebooks.web.fordham.edu/basis/nennius-full.asp", lang="en")
CITES["g70-bbc-wroxeter"] = dict(short=("BBC News", "BBC News"),
    t="Reconstructed Roman villa unveiled at Wroxeter",
    by=("BBC News, Shropshire, February 2011", "BBC News, Swydd Amwythig, Chwefror 2011"),
    note=("Wroxeter, once the fourth largest Roman city in Britain, home to about 15,000 people at its peak; a Roman villa, designed by Professor Dai Morgan Evans on a building excavated there and built with traditional tools for the Channel 4 series Rome Wasn’t Built in a Day, was handed to English Heritage and opened to the public from 19 February.",
          "Wroxeter, a fu unwaith y bedwaredd ddinas Rufeinig fwyaf ym Mhrydain, yn gartref i tua 15,000 o bobl ar ei hanterth; rhoddwyd fila Rufeinig, a gynlluniwyd gan yr Athro Dai Morgan Evans ar sail adeilad a gloddiwyd yno ac a godwyd ag offer traddodiadol ar gyfer cyfres Channel 4 Rome Wasn’t Built in a Day, i English Heritage a’i hagor i’r cyhoedd o 19 Chwefror."),
    url="https://www.bbc.co.uk/news/uk-england-shropshire-12471007", lang="en")
CITES["g70-bbc-wroxeter-mosaic"] = dict(short=("BBC News", "BBC News"),
    t="Hidden mosaic discovered at Wroxeter Roman site",
    by=("Chloe Hughes and Emily Beament, BBC News, 13 August 2024", "Chloe Hughes ac Emily Beament, BBC News, 13 Awst 2024"),
    note=("Wroxeter, once known as Viroconium Cornoviorum, one of the largest cities of Roman Britain, had a civic bath house, market place, county hall and judicial centre and more than 200 houses; in 2024 a mosaic of dolphins and fish was found there; English Heritage cares for the remains.",
          "Roedd gan Wroxeter, a elwid unwaith yn Viroconium Cornoviorum, un o ddinasoedd mwyaf Prydain Rufeinig, faddondy dinesig, marchnadfa, neuadd sir a chanolfan farnwrol a thros 200 o dai; yn 2024 cafwyd yno fosaig o ddolffiniaid a physgod; English Heritage sy’n gofalu am yr olion."),
    url="https://www.bbc.com/news/articles/c4gv3e6p05do", lang="en")
CITES["g70-cadw-dinefwr"] = dict(short=("Cadw: Castell Dinefwr", "Cadw: Castell Dinefwr"),
    t="Castell Dinefwr",
    by=("Cadw, Places to visit", "Cadw, Lleoedd i ymweld â nhw"),
    note=("The ‘much fought-over seat of the kingdom of Deheubarth’, on a hilltop above the Tywi valley, held in the twelfth century by the Lord Rhys; it fell into English hands in 1287; the castle is owned by the National Trust and stands in the woodland of the Dinefwr estate, near Newton House, and Cadw looks after it.",
          "‘Prif sedd teyrnas Deheubarth y bu cymaint o ymladd drosti’, ar fryn uwchben dyffryn Tywi, a ddaliwyd yn y ddeuddegfed ganrif gan yr Arglwydd Rhys; syrthiodd i ddwylo’r Saeson yn 1287; yr Ymddiriedolaeth Genedlaethol biau’r castell, sy’n sefyll yng nghoed ystad Dinefwr ger Tŷ Newton, a Cadw sy’n gofalu amdano."),
    url="https://cadw.gov.wales/visit/places-to-visit/castell-dinefwr")
CITES["g70-coflein-aberffraw"] = dict(short=("Coflein: Aberffraw", "Coflein: Aberffraw"),
    t="Aberffraw (NPRN 32986)",
    by=("Coflein, Royal Commission on the Ancient and Historical Monuments of Wales, 2009", "Coflein, Comisiwn Brenhinol Henebion Cymru, 2009"),
    note=("A small coastal town on the banks of the Ffraw, traditionally the chief seat of the early Welsh kings of Gwynedd; its royal llys was the centre of one of the three cantrefs of Anglesey; the town grew in importance in the early Middle Ages, then declined after the great storm of 1331 changed the coast round its busy port; mats, brushes and ropes were made from the maram grass of its dunes.",
          "Tref fach ar yr arfordir ar lannau afon Ffraw, yn ôl traddodiad prif lys brenhinoedd cynnar Gwynedd; roedd ei llys brenhinol yn ganolfan i un o dri chantref Môn; tyfodd y dref mewn pwysigrwydd yn yr Oesoedd Canol cynnar, yna dirywiodd wedi i storm fawr 1331 newid yr arfordir o gwmpas ei phorthladd prysur; gwnaed matiau, brwsys a rhaffau o foresg ei thwyni."),
    url="https://coflein.gov.uk/en/site/32986")
CITES["g70-anderson-carham"] = dict(short=("Scottish Annals, pp. 81–82", "Scottish Annals, tt. 81–82"),
    t="Scottish Annals from English Chroniclers, A.D. 500 to 1286, pp. 81–82",
    by=("A. O. Anderson (ed. and tr.), London, 1908", "A. O. Anderson (gol. a chyf.), Llundain, 1908"),
    note=("Symeon of Durham: in 1018 ‘a comet appeared for thirty nights to the peoples of Northumbria’, and after thirty days, fighting at Carham against an endless host of Scots, the entire people from the Tees to the Tweed, with their nobility, almost wholly perished; the Annals of Durham call it ‘that famous battle’; Symeon’s History of the Kings: a great battle at Carham between the Scots and the Angles, and with Malcolm, king of Scots, was Owen the Bald, king of the men of Strathclyde.",
          "Symeon o Durham: yn 1018 ‘ymddangosodd seren gynffon am ddeg noson ar hugain i bobloedd Northumbria’, ac wedi deg diwrnod ar hugain, wrth ymladd yn Carham yn erbyn llu diddiwedd o Albanwyr, bu farw bron yr holl bobl o afon Tees i afon Tweed, gyda’u huchelwyr; geilw Annales Durham hi’n ‘y frwydr enwog honno’; Hanes y Brenhinoedd gan Symeon: brwydr fawr yn Carham rhwng yr Albanwyr a’r Eingl, a chyda Malcolm, brenin yr Albanwyr, roedd Owain Foel, brenin gwŷr Ystrad Clud."),
    url="https://archive.org/details/scottishannalsfr00andeuoft", lang="en")
